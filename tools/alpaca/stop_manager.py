#!/usr/bin/env python3
import argparse
import json
import os
import sys
import uuid
from decimal import Decimal, ROUND_HALF_UP
from urllib import error, parse, request


def d(value: str) -> Decimal:
    return Decimal(str(value))


def q2(value: Decimal) -> str:
    return str(value.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))


class AlpacaClient:
    def __init__(self) -> None:
        self.key = os.getenv('APCA_API_KEY_ID', '').strip()
        self.secret = os.getenv('APCA_API_SECRET_KEY', '').strip()
        self.base = os.getenv('APCA_API_BASE_URL', 'https://paper-api.alpaca.markets').rstrip('/')
        if not self.key or not self.secret:
            raise RuntimeError('Missing APCA_API_KEY_ID / APCA_API_SECRET_KEY')

    def _req(self, method: str, path: str, data=None):
        url = f'{self.base}{path}'
        payload = None if data is None else json.dumps(data).encode('utf-8')
        headers = {
            'APCA-API-KEY-ID': self.key,
            'APCA-API-SECRET-KEY': self.secret,
            'Content-Type': 'application/json',
            'Accept': 'application/json',
        }
        req = request.Request(url=url, method=method, data=payload, headers=headers)
        try:
            with request.urlopen(req, timeout=20) as resp:
                raw = resp.read().decode('utf-8')
                return json.loads(raw) if raw else {}
        except error.HTTPError as exc:
            body = exc.read().decode('utf-8', errors='replace')
            raise RuntimeError(f'Alpaca {method} {path} failed: {exc.code} {body}') from exc

    def get_position(self, symbol: str):
        try:
            return self._req('GET', f'/v2/positions/{symbol}')
        except RuntimeError as exc:
            if 'failed: 404' in str(exc):
                raise RuntimeError(f'No open position for {symbol}') from exc
            raise

    def get_open_orders(self, symbol: str):
        q = parse.urlencode({'status': 'open', 'symbols': symbol, 'direction': 'desc', 'nested': 'true'})
        return self._req('GET', f'/v2/orders?{q}')

    def cancel_order(self, order_id: str):
        return self._req('DELETE', f'/v2/orders/{order_id}')

    def place_stop(self, *, symbol: str, side: str, qty: str, tif: str, stop_price: str, client_tag: str):
        return self._req(
            'POST',
            '/v2/orders',
            {
                'symbol': symbol,
                'side': side,
                'qty': qty,
                'type': 'stop',
                'time_in_force': tif,
                'stop_price': stop_price,
                'client_order_id': f'larch-stop-{client_tag}-{uuid.uuid4().hex[:8]}',
            },
        )


def load_position(client: AlpacaClient, symbol: str):
    pos = client.get_position(symbol)
    qty = d(pos['qty'])
    avg = d(pos['avg_entry_price'])
    current = d(pos.get('current_price') or pos.get('lastday_price') or pos['avg_entry_price'])
    if qty == 0:
        raise RuntimeError(f'No open position for {symbol}')
    is_long = qty > 0
    close_side = 'sell' if is_long else 'buy'
    return {
        'symbol': symbol,
        'qty': abs(qty),
        'avg': avg,
        'current': current,
        'is_long': is_long,
        'close_side': close_side,
    }


def derive_stop_breakeven(position, offset_bps: Decimal) -> Decimal:
    avg = position['avg']
    if position['is_long']:
        mult = Decimal('1') + (offset_bps / Decimal('10000'))
    else:
        mult = Decimal('1') - (offset_bps / Decimal('10000'))
    return avg * mult


def derive_stop_protect(position, protect_pct: Decimal, min_gain_pct: Decimal) -> Decimal:
    if protect_pct <= 0 or protect_pct > 100:
        raise RuntimeError('protect-pct must be within (0,100]')
    avg = position['avg']
    cur = position['current']
    if position['is_long']:
        gain = cur - avg
    else:
        gain = avg - cur
    if avg <= 0:
        raise RuntimeError('Invalid avg entry price')
    gain_pct = (gain / avg) * Decimal('100')
    if gain_pct < min_gain_pct:
        raise RuntimeError(f'Gain {gain_pct:.2f}% < min gain {min_gain_pct:.2f}%')
    lock = gain * (protect_pct / Decimal('100'))
    if position['is_long']:
        stop = avg + lock
    else:
        stop = avg - lock
    return stop


def maybe_cancel_existing_stops(client: AlpacaClient, symbol: str, replace: bool):
    orders = client.get_open_orders(symbol)
    stop_ids = []
    for order in orders:
        if order.get('type') in {'stop', 'stop_limit', 'trailing_stop'}:
            stop_ids.append(order.get('id'))
    canceled = []
    if replace:
        for oid in stop_ids:
            if oid:
                client.cancel_order(oid)
                canceled.append(oid)
    return {'existing_stop_order_ids': stop_ids, 'canceled_stop_order_ids': canceled}


def main() -> int:
    parser = argparse.ArgumentParser(description='Move stop to breakeven or protect % of profits on Alpaca paper/live account')
    parser.add_argument('command', choices=['move-stop-entry', 'protect-profit'], help='Stop management action')
    parser.add_argument('--symbol', required=True, help='Ticker symbol')
    parser.add_argument('--offset-bps', type=Decimal, default=Decimal('5'), help='Breakeven offset in bps (default 5)')
    parser.add_argument('--protect-pct', type=Decimal, default=Decimal('50'), help='%% of unrealized gain to lock (default 50)')
    parser.add_argument('--min-gain-pct', type=Decimal, default=Decimal('0.20'), help='Minimum gain %% required for protect-profit (default 0.20)')
    parser.add_argument('--time-in-force', default='gtc', choices=['day', 'gtc'], help='Stop order TIF')
    parser.add_argument('--replace', action='store_true', help='Cancel existing open stop orders before placing new one')
    parser.add_argument('--dry-run', action='store_true', help='Calculate and print action without sending order')
    args = parser.parse_args()

    symbol = args.symbol.upper().strip()
    try:
        client = AlpacaClient()
        pos = load_position(client, symbol)
        if args.command == 'move-stop-entry':
            stop = derive_stop_breakeven(pos, args.offset_bps)
            reason = f'Move stop to breakeven with {args.offset_bps} bps buffer'
            tag = 'entry'
        else:
            stop = derive_stop_protect(pos, args.protect_pct, args.min_gain_pct)
            reason = f'Protect {args.protect_pct}% of unrealized gain'
            tag = 'protect'

        if pos['is_long'] and stop >= pos['current']:
            stop = pos['current'] * Decimal('0.999')
        if (not pos['is_long']) and stop <= pos['current']:
            stop = pos['current'] * Decimal('1.001')

        order_ctx = maybe_cancel_existing_stops(client, symbol, args.replace)
        result = {
            'symbol': symbol,
            'command': args.command,
            'reason': reason,
            'is_long': pos['is_long'],
            'position_qty': str(pos['qty']),
            'avg_entry_price': q2(pos['avg']),
            'current_price': q2(pos['current']),
            'new_stop_price': q2(stop),
            'close_side': pos['close_side'],
            'time_in_force': args.time_in_force,
            'dry_run': args.dry_run,
            **order_ctx,
        }

        if not args.dry_run:
            order = client.place_stop(
                symbol=symbol,
                side=pos['close_side'],
                qty=str(pos['qty']),
                tif=args.time_in_force,
                stop_price=q2(stop),
                client_tag=tag,
            )
            result['placed_order_id'] = order.get('id')
            result['placed_client_order_id'] = order.get('client_order_id')
            result['placed_order_status'] = order.get('status')

        print(json.dumps(result, indent=2))
        return 0
    except Exception as exc:
        print(json.dumps({'error': str(exc), 'symbol': symbol, 'command': args.command}, indent=2), file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
