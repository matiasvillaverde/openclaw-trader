---
name: trading-wiki
description: Load compact trading highlights as default context for any trade decision.
metadata: {"openclaw":{"emoji":"📚"}}
---

# Trading Wiki (Lite)

Always load these before scoring a trade. They are intentionally small and
should be loaded in full — never excerpt.

- `${OPENCLAW_HOME:-$HOME/.openclaw}/workspace/trading/knowledge/wiki-highlights/INDEX.md`
- `${OPENCLAW_HOME:-$HOME/.openclaw}/workspace/trading/knowledge/wiki-highlights/RISK.md`
- `${OPENCLAW_HOME:-$HOME/.openclaw}/workspace/trading/knowledge/wiki-highlights/PROCESS.md`
- `${OPENCLAW_HOME:-$HOME/.openclaw}/workspace/trading/knowledge/wiki-highlights/STOP_MANAGEMENT.md`
- `${OPENCLAW_HOME:-$HOME/.openclaw}/workspace/trading/knowledge/wiki-highlights/NEWS.md`
- `${OPENCLAW_HOME:-$HOME/.openclaw}/workspace/trading/knowledge/wiki-highlights/PERSONAS.md`

Required output when invoked:
- `Wiki grounding` — which principles applied
- `source files used`
- `how this changed the trade decision`
