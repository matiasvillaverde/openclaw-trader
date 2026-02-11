#!/usr/bin/env python3
import argparse
import json
from datetime import datetime, timezone
import yfinance as yf
import pandas as pd

WATCH = {
    'equity_index_futures': ['ES=F','NQ=F','YM=F','RTY=F'],
    'rates_vol_dollar': ['ZN=F','^VIX','DX-Y.NYB'],
    'commodities': ['CL=F','GC=F','SI=F','NG=F','HG=F'],
    'fx': ['EURUSD=X','JPY=X','GBPUSD=X'],
    'crypto': ['BTC-USD','ETH-USD'],
    'premarket_us_etfs': ['SPY','QQQ','IWM','XLE','XLF','XLK']
}


def fetch_symbol(sym: str):
    t = yf.Ticker(sym)
    # 5d history for prev close and current context
    h = t.history(period='5d', interval='1d', auto_adjust=False)
    if h.empty:
        return {'symbol': sym, 'error': 'no_data'}
    last = float(h['Close'].iloc[-1])
    prev = float(h['Close'].iloc[-2]) if len(h) > 1 else last
    d1 = ((last / prev) - 1.0) * 100 if prev else None

    intr = t.history(period='1d', interval='5m', prepost=True, auto_adjust=False)
    pm_move = None
    if not intr.empty:
        first = float(intr['Close'].iloc[0])
        now = float(intr['Close'].iloc[-1])
        if first:
            pm_move = ((now / first) - 1.0) * 100

    return {
        'symbol': sym,
        'last': last,
        'prev_close': prev,
        'd1_pct': d1,
        'premarket_intraday_pct': pm_move,
    }


def main():
    ap = argparse.ArgumentParser(description='Cross-market premarket snapshot')
    ap.add_argument('--out', help='optional output markdown path')
    args = ap.parse_args()

    out = {
        'generated_at_utc': datetime.now(timezone.utc).isoformat(),
        'sections': {}
    }

    for sec, symbols in WATCH.items():
        out['sections'][sec] = [fetch_symbol(s) for s in symbols]

    print(json.dumps(out, indent=2))

    if args.out:
        lines = []
        lines.append('# Premarket Cross-Market Snapshot')
        lines.append('')
        lines.append(f"Generated UTC: {out['generated_at_utc']}")
        for sec, rows in out['sections'].items():
            lines.append('')
            lines.append(f'## {sec}')
            for r in rows:
                if 'error' in r:
                    lines.append(f"- {r['symbol']}: ERROR {r['error']}")
                    continue
                lines.append(
                    f"- {r['symbol']}: last={r['last']:.4f}, d1={r['d1_pct']:.2f}%, premarket_intraday={None if r['premarket_intraday_pct'] is None else round(r['premarket_intraday_pct'],2)}%"
                )
        with open(args.out, 'w', encoding='utf-8') as f:
            f.write('\n'.join(lines) + '\n')


if __name__ == '__main__':
    main()
