#!/usr/bin/env python3
import json
import os
import re
from collections import Counter, defaultdict
from pathlib import Path
from datetime import datetime, timezone

WORK = Path(os.getenv('OPENCLAW_WORKSPACE', str(Path.home() / '.openclaw' / 'workspace')))
JOURNAL_DIR = WORK / 'trading' / 'journal'
OUT_DIR = WORK / 'trading' / 'learning'
OUT_DIR.mkdir(parents=True, exist_ok=True)

# Expected optional tags in journal lines:
# SETUP: <name>
# RESULT: WIN|LOSS|BREAKEVEN
# R_MULTIPLE: <float>
# ERROR: <short label>

setup_stats = defaultdict(lambda: {'n': 0, 'wins': 0, 'losses': 0, 'breakeven': 0, 'r_sum': 0.0, 'r_count': 0})
errors = Counter()
results = Counter()
files = sorted(JOURNAL_DIR.glob('*.md'))

for f in files:
    text = f.read_text(encoding='utf-8', errors='ignore')
    setup = None
    for ln in text.splitlines():
        m = re.match(r'\s*SETUP:\s*(.+)$', ln, re.I)
        if m:
            setup = m.group(1).strip()
        m = re.match(r'\s*RESULT:\s*(WIN|LOSS|BREAKEVEN)\s*$', ln, re.I)
        if m:
            res = m.group(1).upper()
            results[res] += 1
            s = setup or 'UNKNOWN'
            st = setup_stats[s]
            st['n'] += 1
            if res == 'WIN': st['wins'] += 1
            elif res == 'LOSS': st['losses'] += 1
            else: st['breakeven'] += 1
        m = re.match(r'\s*R_MULTIPLE:\s*([-+]?\d+(?:\.\d+)?)\s*$', ln, re.I)
        if m:
            s = setup or 'UNKNOWN'
            st = setup_stats[s]
            st['r_sum'] += float(m.group(1))
            st['r_count'] += 1
        m = re.match(r'\s*ERROR:\s*(.+)$', ln, re.I)
        if m:
            errors[m.group(1).strip()] += 1

summary = {
    'generated_at': datetime.now(timezone.utc).isoformat(),
    'journal_files': len(files),
    'results': dict(results),
    'top_errors': errors.most_common(10),
    'setups': {}
}

for k, v in setup_stats.items():
    wr = (v['wins'] / v['n']) if v['n'] else 0.0
    avg_r = (v['r_sum'] / v['r_count']) if v['r_count'] else None
    summary['setups'][k] = {
        **v,
        'win_rate': wr,
        'avg_r_multiple': avg_r,
    }

(Path(OUT_DIR / 'latest-summary.json')).write_text(json.dumps(summary, indent=2), encoding='utf-8')

lines = []
lines.append('# Self Improvement Summary')
lines.append('')
lines.append(f"Generated: {summary['generated_at']}")
lines.append(f"Journal files analyzed: {summary['journal_files']}")
lines.append('')
lines.append('## Results')
for k in ('WIN', 'LOSS', 'BREAKEVEN'):
    lines.append(f"- {k}: {summary['results'].get(k, 0)}")
lines.append('')
lines.append('## Setup Performance')
for s, v in sorted(summary['setups'].items(), key=lambda x: x[1]['n'], reverse=True):
    lines.append(f"- {s}: n={v['n']}, win_rate={v['win_rate']:.2f}, avg_R={v['avg_r_multiple']}")
lines.append('')
lines.append('## Top Errors')
for e, n in summary['top_errors']:
    lines.append(f"- {e}: {n}")
lines.append('')
lines.append('## Recommendations')
if summary['results'].get('LOSS', 0) > summary['results'].get('WIN', 0):
    lines.append('- Tighten quality gate and reduce size one step until win/loss stabilizes.')
if summary['top_errors']:
    lines.append(f"- Primary process error to eliminate next: {summary['top_errors'][0][0]}")
else:
    lines.append('- Add structured journal tags (SETUP/RESULT/R_MULTIPLE/ERROR) to enable better learning.')

(Path(OUT_DIR / 'latest-summary.md')).write_text('\n'.join(lines) + '\n', encoding='utf-8')
print(json.dumps({'ok': True, 'out_json': str(OUT_DIR / 'latest-summary.json'), 'out_md': str(OUT_DIR / 'latest-summary.md')}, indent=2))
