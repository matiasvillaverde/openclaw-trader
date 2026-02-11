---
name: trading-wiki
description: Use compact trading highlights/personas as default context; full corpus only as fallback.
metadata: {"openclaw":{"emoji":"📚","requires":{"bins":["python3"]}}}
---

# Trading Wiki (Lite First)

Default context:
- `{baseDir}/../../trading/wiki-highlights/INDEX.md`
- `{baseDir}/../../trading/wiki-highlights/RISK.md`
- `{baseDir}/../../trading/wiki-highlights/PROCESS.md`
- `{baseDir}/../../trading/wiki-highlights/NEWS.md`
- `{baseDir}/../../trading/wiki-highlights/PERSONAS.md`

Fallback only:
- `{baseDir}/../../trading/wiki-summaries/`
- `{baseDir}/../../trading/wiki-source/`

Required output:
- `Wiki grounding`
- `source files used`
- `how this changed the trade decision`
