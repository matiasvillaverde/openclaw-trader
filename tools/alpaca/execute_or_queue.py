#!/usr/bin/env python3
import argparse, json, os, time, requests
from pathlib import Path


def env(name):
    v = os.getenv(name)
    if not v:
        raise SystemExit(f'{name} missing')
    return v


def queue(order, reason):
    workspace = Path(os.getenv('OPENCLAW_WORKSPACE', str(Path.home() / '.openclaw' / 'workspace')))
    p = workspace / 'trading' / 'orders' / 'pending'
    p.mkdir(parents=True, exist_ok=True)
    f = p / f"{int(time.time())}_{order['symbol']}_{order['side']}.json"
    payload = {'order': order, 'reason': reason, 'queued_at': int(time.time())}
    f.write_text(json.dumps(payload, indent=2))
    print(json.dumps({'status': 'queued', 'file': str(f), 'reason': reason}, indent=2))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--symbol', required=True)
    ap.add_argument('--side', required=True, choices=['buy','sell'])
    ap.add_argument('--qty', required=True, type=float)
    ap.add_argument('--type', default='market', choices=['market','limit'])
    ap.add_argument('--limit-price', type=float)
    ap.add_argument('--time-in-force', default='day')
    args = ap.parse_args()

    base = env('APCA_API_BASE_URL').replace('/v2','').rstrip('/')
    key = env('APCA_API_KEY_ID')
    sec = env('APCA_API_SECRET_KEY')

    order = {
        'symbol': args.symbol.upper(),
        'side': args.side,
        'qty': str(args.qty),
        'type': args.type,
        'time_in_force': args.time_in_force,
    }
    if args.type == 'limit':
        if not args.limit_price:
            raise SystemExit('--limit-price required for limit orders')
        order['limit_price'] = str(args.limit_price)

    try:
        r = requests.post(
            f'{base}/v2/orders',
            headers={'APCA-API-KEY-ID': key, 'APCA-API-SECRET-KEY': sec, 'Content-Type': 'application/json'},
            data=json.dumps(order),
            timeout=12,
        )
    except Exception as e:
        # Network-level failure: queue for retry, exit non-zero so callers notice.
        queue(order, f'network: {e}')
        raise SystemExit(2)

    if 200 <= r.status_code < 300:
        print(json.dumps({'status': 'submitted', 'response': r.json()}, indent=2))
        return

    # Auth/permission/validation errors must NOT be silently queued — they will
    # never succeed on retry and the operator needs to see them now.
    if r.status_code in (401, 403, 422):
        print(json.dumps({
            'status': 'rejected',
            'http_status': r.status_code,
            'body': r.text[:1000],
            'order': order,
        }, indent=2))
        raise SystemExit(1)

    # 429 / 5xx / other transient — queue with full body so the reason is visible.
    queue(order, f'HTTP {r.status_code}: {r.text[:1000]}')
    raise SystemExit(2)


if __name__ == '__main__':
    main()
