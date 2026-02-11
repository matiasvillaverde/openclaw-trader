---
name: wakeup-review
description: On every wakeup, load what happened before (journals, pending orders, EOD/self summaries, premarket snapshot).
metadata: {"openclaw":{"emoji":"⏪","requires":{"bins":["python3"]}}}
---

# Wakeup Review

Run first on each new wakeup/session:

```bash
python3 ${OPENCLAW_HOME:-$HOME/.openclaw}/workspace/tools/risk/wakeup_review.py
```

Reads continuity inputs:
- `trading/journal/today.md` and yesterday
- `trading/orders/pending/`
- `trading/learning/eod-summary.md`
- `trading/learning/latest-summary.md`
- `trading/research/premarket-latest.md`

Outputs:
- `trading/learning/wakeup-brief.md`
- `trading/learning/wakeup-brief.json`

Must be executed before any new trade planning.
