#!/usr/bin/env python3
import argparse
import json
import os
import requests


def latest_quote(symbol: str):
    key = os.getenv('APCA_API_KEY_ID')
    sec = os.getenv('APCA_API_SECRET_KEY')
    if not key or not sec:
        raise RuntimeError('APCA_API_KEY_ID/APCA_API_SECRET_KEY missing')
    url = f'https://data.alpaca.markets/v2/stocks/{symbol.upper()}/quotes/latest'
    r = requests.get(url, headers={'APCA-API-KEY-ID': key, 'APCA-API-SECRET-KEY': sec}, timeout=15)
    r.raise_for_status()
    q = r.json()['quote']
    return float(q['bp']), float(q['ap'])


def main():
    ap = argparse.ArgumentParser(description='Estimate execution frictions and net R')
    ap.add_argument('--symbol', required=True)
    ap.add_argument('--side', required=True, choices=['buy', 'sell'])
    ap.add_argument('--qty', required=True, type=float)
    ap.add_argument('--stop', required=True, type=float)
    ap.add_argument('--target', required=True, type=float)
    ap.add_argument('--entry', type=float, help='Optional manual entry price')
    ap.add_argument('--slippage-bps', type=float, default=5.0)
    ap.add_argument('--fees-per-share', type=float, default=0.0)
    args = ap.parse_args()

    bid, ask = latest_quote(args.symbol)
    mid = (bid + ask) / 2.0
    spread = ask - bid
    slip = args.slippage_bps / 10000.0

    raw_entry = args.entry if args.entry is not None else (ask if args.side == 'buy' else bid)
    entry_exec = raw_entry * (1 + slip if args.side == 'buy' else 1 - slip)

    if args.side == 'buy':
        stop_exec = args.stop * (1 - slip)
        target_exec = args.target * (1 - slip)
        gross_risk_ps = max(entry_exec - stop_exec, 0.0)
        gross_reward_ps = max(target_exec - entry_exec, 0.0)
    else:
        stop_exec = args.stop * (1 + slip)
        target_exec = args.target * (1 + slip)
        gross_risk_ps = max(stop_exec - entry_exec, 0.0)
        gross_reward_ps = max(entry_exec - target_exec, 0.0)

    fees_total = args.qty * args.fees_per_share * 2
    spread_cost_total = args.qty * (spread / 2.0) * 2
    slippage_cost_total = args.qty * raw_entry * slip * 2
    friction_total = fees_total + spread_cost_total + slippage_cost_total

    gross_risk = gross_risk_ps * args.qty
    gross_reward = gross_reward_ps * args.qty

    net_reward = gross_reward - friction_total
    net_r = (net_reward / gross_risk) if gross_risk > 0 else None

    out = {
        'symbol': args.symbol.upper(),
        'side': args.side,
        'qty': args.qty,
        'quote': {'bid': bid, 'ask': ask, 'mid': mid, 'spread': spread},
        'assumptions': {'slippage_bps_each_leg': args.slippage_bps, 'fees_per_share_each_leg': args.fees_per_share},
        'plan': {'entry_exec': entry_exec, 'stop_exec': stop_exec, 'target_exec': target_exec},
        'gross': {'risk_dollars': gross_risk, 'reward_dollars': gross_reward},
        'friction': {
            'fees_total': fees_total,
            'spread_cost_total': spread_cost_total,
            'slippage_cost_total': slippage_cost_total,
            'friction_total': friction_total,
        },
        'net': {'reward_dollars': net_reward, 'net_expected_R': net_r},
    }
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
