#!/usr/bin/env python3
"""
Financial Datasets CLI - Comprehensive market data tool.
Endpoints: prices, snapshot, income, balance, cashflow, news, insider-trades, institutional
"""
import argparse
import datetime as dt
import json
import os
import requests

BASE = 'https://api.financialdatasets.ai'


def request(path, params):
    key = os.getenv('FINANCIAL_DATASETS_API_KEY')
    if not key:
        raise SystemExit('FINANCIAL_DATASETS_API_KEY missing')
    headers = {'X-API-KEY': key}
    r = requests.get(f'{BASE}{path}', params=params, headers=headers, timeout=30)
    r.raise_for_status()
    return r.json()


def cmd_prices(args):
    """Historical OHLCV prices."""
    end = args.end_date or dt.date.today().isoformat()
    if args.start_date:
        start = args.start_date
    else:
        days_back = int(args.limit * 1.5) + 10 if args.interval == 'day' else args.limit * 31
        start = (dt.date.today() - dt.timedelta(days=days_back)).isoformat()
    
    data = request('/prices/', {
        'ticker': args.ticker,
        'interval': args.interval,
        'interval_multiplier': args.interval_multiplier,
        'start_date': start,
        'end_date': end,
        'limit': 5000,
    })
    if 'prices' in data and len(data['prices']) > args.limit:
        data['prices'] = data['prices'][-args.limit:]
    print(json.dumps(data, indent=2))


def cmd_snapshot(args):
    """Real-time price snapshot."""
    data = request('/prices/snapshot/', {'ticker': args.ticker})
    print(json.dumps(data, indent=2))


def cmd_income(args):
    """Income statements."""
    data = request('/financials/income-statements/', {
        'ticker': args.ticker,
        'period': args.period,
        'limit': args.limit,
    })
    print(json.dumps(data, indent=2))


def cmd_balance(args):
    """Balance sheets."""
    data = request('/financials/balance-sheets/', {
        'ticker': args.ticker,
        'period': args.period,
        'limit': args.limit,
    })
    print(json.dumps(data, indent=2))


def cmd_cashflow(args):
    """Cash flow statements."""
    data = request('/financials/cash-flow-statements/', {
        'ticker': args.ticker,
        'period': args.period,
        'limit': args.limit,
    })
    print(json.dumps(data, indent=2))


def cmd_news(args):
    """Company news."""
    params = {'ticker': args.ticker, 'limit': args.limit}
    if args.start_date:
        params['start_date'] = args.start_date
    if args.end_date:
        params['end_date'] = args.end_date
    data = request('/news/', params)
    print(json.dumps(data, indent=2))


def cmd_insider(args):
    """Insider trades."""
    params = {'ticker': args.ticker, 'limit': args.limit}
    data = request('/insider-trades/', params)
    print(json.dumps(data, indent=2))


def cmd_institutional(args):
    """Institutional ownership by investor or ticker."""
    params = {'limit': args.limit}
    if args.investor:
        params['investor'] = args.investor
    if args.ticker:
        params['ticker'] = args.ticker
    data = request('/institutional-ownership/', params)
    print(json.dumps(data, indent=2))


def main():
    p = argparse.ArgumentParser(description='Financial Datasets CLI')
    sp = p.add_subparsers(dest='cmd', required=True)

    # prices
    p1 = sp.add_parser('prices', help='Historical OHLCV prices')
    p1.add_argument('--ticker', required=True)
    p1.add_argument('--interval', default='day', choices=['day', 'week', 'month', 'year'])
    p1.add_argument('--interval-multiplier', type=int, default=1)
    p1.add_argument('--start-date')
    p1.add_argument('--end-date')
    p1.add_argument('--limit', type=int, default=30)

    # snapshot
    p2 = sp.add_parser('snapshot', help='Real-time price snapshot')
    p2.add_argument('--ticker', required=True)

    # income
    p3 = sp.add_parser('income', help='Income statements')
    p3.add_argument('--ticker', required=True)
    p3.add_argument('--period', default='quarterly', choices=['annual', 'quarterly', 'ttm'])
    p3.add_argument('--limit', type=int, default=8)

    # balance
    p4 = sp.add_parser('balance', help='Balance sheets')
    p4.add_argument('--ticker', required=True)
    p4.add_argument('--period', default='quarterly', choices=['annual', 'quarterly', 'ttm'])
    p4.add_argument('--limit', type=int, default=8)

    # cashflow
    p5 = sp.add_parser('cashflow', help='Cash flow statements')
    p5.add_argument('--ticker', required=True)
    p5.add_argument('--period', default='quarterly', choices=['annual', 'quarterly', 'ttm'])
    p5.add_argument('--limit', type=int, default=8)

    # news
    p6 = sp.add_parser('news', help='Company news')
    p6.add_argument('--ticker', required=True)
    p6.add_argument('--start-date')
    p6.add_argument('--end-date')
    p6.add_argument('--limit', type=int, default=20)

    # insider
    p7 = sp.add_parser('insider', help='Insider trades')
    p7.add_argument('--ticker', required=True)
    p7.add_argument('--limit', type=int, default=20)

    # institutional
    p8 = sp.add_parser('institutional', help='Institutional ownership')
    p8.add_argument('--investor', help='Investor name (e.g., BERKSHIRE_HATHAWAY_INC)')
    p8.add_argument('--ticker', help='Ticker symbol')
    p8.add_argument('--limit', type=int, default=20)

    args = p.parse_args()
    
    cmds = {
        'prices': cmd_prices,
        'snapshot': cmd_snapshot,
        'income': cmd_income,
        'balance': cmd_balance,
        'cashflow': cmd_cashflow,
        'news': cmd_news,
        'insider': cmd_insider,
        'institutional': cmd_institutional,
    }
    cmds[args.cmd](args)


if __name__ == '__main__':
    main()
