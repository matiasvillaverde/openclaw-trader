#!/usr/bin/env python3
import json
import os
import re
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

WORK = Path(os.getenv('OPENCLAW_WORKSPACE', str(Path.home() / '.openclaw' / 'workspace')))
JOURNAL_DIR = WORK / 'trading' / 'journal'
OUT_DIR = WORK / 'trading' / 'learning'
STATE = OUT_DIR / 'eod-state.json'
OUT_DIR.mkdir(parents=True, exist_ok=True)

TZ = timezone(timedelta(hours=-5))  # America/New_York baseline for winter; acceptable for review windows
now_utc = datetime.now(timezone.utc)
now_et = now_utc.astimezone(TZ)
today = now_et.date().isoformat()


def parse_journal(files):
    results = Counter()
    errors = Counter()
    setups = defaultdict(lambda: {'n': 0, 'wins': 0, 'losses': 0, 'breakeven': 0, 'r_sum': 0.0, 'r_count': 0})

    for f in files:
        txt = f.read_text(encoding='utf-8', errors='ignore')
        setup = 'UNKNOWN'
        for ln in txt.splitlines():
            m = re.match(r'\s*SETUP:\s*(.+)$', ln, re.I)
            if m:
                setup = m.group(1).strip()
            m = re.match(r'\s*RESULT:\s*(WIN|LOSS|BREAKEVEN)\s*$', ln, re.I)
            if m:
                r = m.group(1).upper()
                results[r] += 1
                s = setups[setup]
                s['n'] += 1
                if r == 'WIN': s['wins'] += 1
                elif r == 'LOSS': s['losses'] += 1
                else: s['breakeven'] += 1
            m = re.match(r'\s*R_MULTIPLE:\s*([-+]?\d+(?:\.\d+)?)\s*$', ln, re.I)
            if m:
                s = setups[setup]
                s['r_sum'] += float(m.group(1))
                s['r_count'] += 1
            m = re.match(r'\s*ERROR:\s*(.+)$', ln, re.I)
            if m:
                errors[m.group(1).strip()] += 1

    out_setups = {}
    for k, v in setups.items():
        wr = (v['wins'] / v['n']) if v['n'] else 0.0
        avg_r = (v['r_sum'] / v['r_count']) if v['r_count'] else None
        out_setups[k] = {**v, 'win_rate': wr, 'avg_r_multiple': avg_r}

    return {'results': dict(results), 'errors': errors.most_common(10), 'setups': out_setups}

# once-per-day guard
state = {'last_eod_date': None}
if STATE.exists():
    try:
        state = json.loads(STATE.read_text())
    except Exception:
        pass

if state.get('last_eod_date') == today:
    print(json.dumps({'ok': True, 'skipped': True, 'reason': 'already_ran_today', 'date': today}, indent=2))
    raise SystemExit(0)

files = sorted(JOURNAL_DIR.glob('*.md'))
last5_dates = {(now_et.date() - timedelta(days=i)).isoformat() for i in range(5)}
last5_files = [f for f in files if f.stem in last5_dates]
today_files = [f for f in files if f.stem == today]

all_stats = parse_journal(files)
last5_stats = parse_journal(last5_files)
today_stats = parse_journal(today_files)

summary = {
    'generated_at_utc': now_utc.isoformat(),
    'date_et': today,
    'scope': {'all_files': len(files), 'last5_files': len(last5_files), 'today_files': len(today_files)},
    'today': today_stats,
    'last5': last5_stats,
    'all_time': all_stats,
}

(OUT_DIR / 'eod-summary.json').write_text(json.dumps(summary, indent=2), encoding='utf-8')

lines = [
    '# End of Day Review',
    '',
    f"Date (ET): {today}",
    f"Generated (UTC): {summary['generated_at_utc']}",
    '',
    '## Today',
    f"- WIN: {summary['today']['results'].get('WIN',0)}",
    f"- LOSS: {summary['today']['results'].get('LOSS',0)}",
    f"- BREAKEVEN: {summary['today']['results'].get('BREAKEVEN',0)}",
    '',
    '## Last 5 Days',
    f"- WIN: {summary['last5']['results'].get('WIN',0)}",
    f"- LOSS: {summary['last5']['results'].get('LOSS',0)}",
    f"- BREAKEVEN: {summary['last5']['results'].get('BREAKEVEN',0)}",
    '',
    '## Top Process Errors (All Time)',
]
for e, n in summary['all_time']['errors']:
    lines.append(f"- {e}: {n}")
if not summary['all_time']['errors']:
    lines.append('- No tagged errors yet (add ERROR tags).')

lines += ['', '## Skill/Rule Update Suggestions']
if summary['last5']['results'].get('LOSS',0) > summary['last5']['results'].get('WIN',0):
    lines.append('- Reduce size one step and tighten quality gate until win/loss recovers.')
if summary['today']['results'].get('LOSS',0) >= 3:
    lines.append('- Add intraday hard stop: pause new trades after 3 losses in a day.')
if not summary['all_time']['errors']:
    lines.append('- Enforce journal tags: SETUP, RESULT, R_MULTIPLE, ERROR for every trade.')

(OUT_DIR / 'eod-summary.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')

state['last_eod_date'] = today
STATE.write_text(json.dumps(state, indent=2), encoding='utf-8')

print(json.dumps({'ok': True, 'skipped': False, 'eod_json': str(OUT_DIR/'eod-summary.json'), 'eod_md': str(OUT_DIR/'eod-summary.md')}, indent=2))
