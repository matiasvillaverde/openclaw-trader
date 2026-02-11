---
name: self-improvement
description: Learn from executed trades and research notes to improve future decisions.
metadata: {"openclaw":{"emoji":"📉","requires":{"bins":["python3"]}}}
---

# Self Improvement Loop

Run after trading sessions and at end of day:

```bash
python3 ${OPENCLAW_HOME:-$HOME/.openclaw}/workspace/tools/risk/self_improve.py
```

Reads journal tags:
- `SETUP:`
- `RESULT:` WIN/LOSS/BREAKEVEN
- `R_MULTIPLE:`
- `ERROR:`

Writes:
- `trading/learning/latest-summary.json`
- `trading/learning/latest-summary.md`

Use output to update sizing, setup selection, and process rules.
