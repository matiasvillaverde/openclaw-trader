#!/usr/bin/env python3
"""
Alpaca Market Data CLI - Real-time and historical market data.
Uses IEX feed (free tier compatible).
"""
import argparse
import json
import os
import requests
from datetime import datetime, timedelta


def get_headers():
    key = os.getenv('APCA_API_KEY_ID')
    secret = os.getenv('APCA_API_SECRET_KEY')
    if not key or not secret:
        raise SystemExit('APCA_API_KEY_ID and APCA_API_SECRET_KEY required')
    return {'APCA-API-KEY-ID': key, 'APCA-API-SECRET-KEY': secret}


def api_get(url, params=None):
    r = requests.get(url, headers=get_headers(), params=params, timeout=20)
    r.raise_for_status()
    return r.json()


def cmd_bars(args):
    """Get historical OHLCV bars."""
    end = args.end or datetime.now().strftime('%Y-%m-%d')
    start = args.start or (datetime.now() - timedelta(days=args.limit * 2)).strftime('%Y-%m-%d')
    
    data = api_get('https://data.alpaca.markets/v2/stocks/bars', {
        'symbols': args.symbols,
        'timeframe': args.timeframe,
        'start': start,
        'end': end,
        'limit': args.limit,
        'feed': 'iex',
    })
    print(json.dumps(data, indent=2))


def cmd_snapshot(args):
    """Get real-time snapshot for a symbol."""
    data = api_get(f'https://data.alpaca.markets/v2/stocks/{args.symbol}/snapshot', {
        'feed': 'iex',
    })
    print(json.dumps(data, indent=2))


def cmd_movers(args):
    """Get top gainers and losers."""
    data = api_get('https://data.alpaca.markets/v1beta1/screener/stocks/movers', {
        'top': args.top,
    })
    print(json.dumps(data, indent=2))


def cmd_actives(args):
    """Get most active stocks by volume or trade count."""
    data = api_get('https://data.alpaca.markets/v1beta1/screener/stocks/most-actives', {
        'by': args.by,
        'top': args.top,
    })
    print(json.dumps(data, indent=2))


def cmd_quotes(args):
    """Get latest quotes for symbols."""
    data = api_get('https://data.alpaca.markets/v2/stocks/quotes/latest', {
        'symbols': args.symbols,
        'feed': 'iex',
    })
    print(json.dumps(data, indent=2))


def cmd_trades(args):
    """Get latest trades for symbols."""
    data = api_get('https://data.alpaca.markets/v2/stocks/trades/latest', {
        'symbols': args.symbols,
        'feed': 'iex',
    })
    print(json.dumps(data, indent=2))


def main():
    p = argparse.ArgumentParser(description='Alpaca Market Data CLI')
    sp = p.add_subparsers(dest='cmd', required=True)

    # bars
    p1 = sp.add_parser('bars', help='Historical OHLCV bars')
    p1.add_argument('--symbols', required=True, help='Comma-separated symbols')
    p1.add_argument('--timeframe', default='1Day', choices=['1Min', '5Min', '15Min', '1Hour', '1Day'])
    p1.add_argument('--start', help='Start date YYYY-MM-DD')
    p1.add_argument('--end', help='End date YYYY-MM-DD')
    p1.add_argument('--limit', type=int, default=30)

    # snapshot
    p2 = sp.add_parser('snapshot', help='Real-time snapshot')
    p2.add_argument('--symbol', required=True)

    # movers
    p3 = sp.add_parser('movers', help='Top gainers and losers')
    p3.add_argument('--top', type=int, default=10)

    # actives
    p4 = sp.add_parser('actives', help='Most active stocks')
    p4.add_argument('--by', default='volume', choices=['volume', 'trades'])
    p4.add_argument('--top', type=int, default=10)

    # quotes
    p5 = sp.add_parser('quotes', help='Latest quotes')
    p5.add_argument('--symbols', required=True)

    # trades
    p6 = sp.add_parser('trades', help='Latest trades')
    p6.add_argument('--symbols', required=True)

    args = p.parse_args()
    
    cmds = {
        'bars': cmd_bars,
        'snapshot': cmd_snapshot,
        'movers': cmd_movers,
        'actives': cmd_actives,
        'quotes': cmd_quotes,
        'trades': cmd_trades,
    }
    cmds[args.cmd](args)


if __name__ == '__main__':
    main()
