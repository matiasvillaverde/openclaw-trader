---
name: eod-review
description: End-of-day and rolling review of trade outcomes to improve rules and skills.
metadata: {"openclaw":{"emoji":"📘","requires":{"bins":["python3"]}}}
---

# End Of Day Review

Run once after market close:

```bash
python3 ${OPENCLAW_HOME:-$HOME/.openclaw}/workspace/tools/risk/eod_review.py
```

Outputs:
- `trading/learning/eod-summary.json`
- `trading/learning/eod-summary.md`

Behavior:
- reviews today, last 5 days, and all-time tagged journal data
- generates rule/skill update suggestions
- one-run-per-day guard via `trading/learning/eod-state.json`
