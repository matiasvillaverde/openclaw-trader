#!/usr/bin/env python3
import json
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path

W = Path(os.getenv('OPENCLAW_WORKSPACE', str(Path.home() / '.openclaw' / 'workspace')))
J = W / 'trading' / 'journal'
L = W / 'trading' / 'learning'
R = W / 'trading' / 'research'
O = W / 'trading' / 'orders' / 'pending'
OUT_MD = L / 'wakeup-brief.md'
OUT_JSON = L / 'wakeup-brief.json'

now = datetime.now(timezone.utc)
today = now.date()
yday = today - timedelta(days=1)

def read(p):
    try:
        return p.read_text(encoding='utf-8', errors='ignore')
    except Exception:
        return ''

summary = {
    'generated_at_utc': now.isoformat(),
    'today_journal_exists': (J / f'{today}.md').exists(),
    'yesterday_journal_exists': (J / f'{yday}.md').exists(),
    'pending_orders': sorted([x.name for x in O.glob('*.json')])[:20],
    'has_eod_summary': (L / 'eod-summary.md').exists(),
    'has_self_summary': (L / 'latest-summary.md').exists(),
    'has_premarket': (R / 'premarket-latest.md').exists(),
}

OUT_JSON.write_text(json.dumps(summary, indent=2), encoding='utf-8')

lines = []
lines.append('# Wakeup Brief')
lines.append('')
lines.append(f"Generated UTC: {summary['generated_at_utc']}")
lines.append('')
lines.append('## State Before Action')
lines.append(f"- Today journal: {'yes' if summary['today_journal_exists'] else 'no'}")
lines.append(f"- Yesterday journal: {'yes' if summary['yesterday_journal_exists'] else 'no'}")
lines.append(f"- Pending orders: {len(summary['pending_orders'])}")
lines.append(f"- EOD summary present: {'yes' if summary['has_eod_summary'] else 'no'}")
lines.append(f"- Self-improvement summary present: {'yes' if summary['has_self_summary'] else 'no'}")
lines.append(f"- Premarket snapshot present: {'yes' if summary['has_premarket'] else 'no'}")

if summary['pending_orders']:
    lines.append('')
    lines.append('## Pending Orders (first 20)')
    for o in summary['pending_orders']:
        lines.append(f'- {o}')

# Include short extracts to force continuity
for title, path in [
    ('EOD Summary', L / 'eod-summary.md'),
    ('Self-Improvement Summary', L / 'latest-summary.md'),
    ('Premarket Snapshot', R / 'premarket-latest.md'),
]:
    txt = read(path).strip()
    if txt:
        lines.append('')
        lines.append(f'## {title} (excerpt)')
        for ln in txt.splitlines()[:20]:
            lines.append(ln)

lines.append('')
lines.append('## Required Next Step')
lines.append('- Use this brief before any new trade decision or new heartbeat cycle.')

OUT_MD.write_text('\n'.join(lines) + '\n', encoding='utf-8')
print(json.dumps({'ok': True, 'out_md': str(OUT_MD), 'out_json': str(OUT_JSON)}, indent=2))
