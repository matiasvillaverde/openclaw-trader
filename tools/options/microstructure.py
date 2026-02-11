#!/usr/bin/env python3
import argparse
import datetime as dt
import json
import yfinance as yf
import pandas as pd


def atm_row(df: pd.DataFrame, spot: float):
    if df is None or df.empty:
        return None
    d = (df['strike'] - spot).abs()
    i = d.idxmin()
    return df.loc[i]


def summarize_chain(ticker: str, expiry: str | None):
    t = yf.Ticker(ticker)
    spot = t.fast_info.get('lastPrice') or t.history(period='1d')['Close'].iloc[-1]
    expiries = list(t.options)
    if not expiries:
        raise RuntimeError('No options expiries returned')
    ex = expiry or expiries[0]
    chain = t.option_chain(ex)
    calls = chain.calls.copy()
    puts = chain.puts.copy()

    c_atm = atm_row(calls, float(spot))
    p_atm = atm_row(puts, float(spot))

    put_oi = float(puts['openInterest'].fillna(0).sum())
    call_oi = float(calls['openInterest'].fillna(0).sum())
    pc_oi = (put_oi / call_oi) if call_oi > 0 else None

    expiry_date = dt.datetime.strptime(ex, '%Y-%m-%d').date()
    dte = (expiry_date - dt.date.today()).days

    top_calls = calls[['strike', 'openInterest', 'volume', 'impliedVolatility']].sort_values('openInterest', ascending=False).head(8)
    top_puts = puts[['strike', 'openInterest', 'volume', 'impliedVolatility']].sort_values('openInterest', ascending=False).head(8)

    term = []
    for e in expiries[:6]:
        ch = t.option_chain(e)
        ca = atm_row(ch.calls, float(spot))
        pa = atm_row(ch.puts, float(spot))
        term.append({
            'expiry': e,
            'call_atm_iv': None if ca is None else float(ca.get('impliedVolatility', 0)),
            'put_atm_iv': None if pa is None else float(pa.get('impliedVolatility', 0)),
        })

    out = {
        'ticker': ticker.upper(),
        'spot': float(spot),
        'selected_expiry': ex,
        'dte': dte,
        'atm': {
            'call_strike': None if c_atm is None else float(c_atm['strike']),
            'call_iv': None if c_atm is None else float(c_atm.get('impliedVolatility', 0)),
            'put_strike': None if p_atm is None else float(p_atm['strike']),
            'put_iv': None if p_atm is None else float(p_atm.get('impliedVolatility', 0)),
        },
        'put_call_oi_ratio': pc_oi,
        'top_open_interest_calls': top_calls.to_dict(orient='records'),
        'top_open_interest_puts': top_puts.to_dict(orient='records'),
        'iv_term_structure': term,
    }
    return out


def main():
    ap = argparse.ArgumentParser(description='Options microstructure snapshot')
    ap.add_argument('--ticker', required=True)
    ap.add_argument('--expiry', help='YYYY-MM-DD; defaults to nearest expiry')
    args = ap.parse_args()
    data = summarize_chain(args.ticker, args.expiry)
    print(json.dumps(data, indent=2))


if __name__ == '__main__':
    main()
