---
name: macro-cross-market
description: Build premarket cross-market context (indices, commodities, rates, FX, crypto) before US open.
metadata: {"openclaw":{"emoji":"🌍","requires":{"bins":["python3"]}}}
---

# Macro Cross-Market Premarket

Run:
```bash
python3 ${OPENCLAW_HOME:-$HOME/.openclaw}/workspace/tools/research/premarket_cross_market.py --out ${OPENCLAW_HOME:-$HOME/.openclaw}/workspace/trading/research/premarket-latest.md
```

Use output to identify:
- risk-on vs risk-off tone
- commodities/rates/volatility pressure
- premarket leadership and weakness

Then perform deep research using OpenRouter (`market-research`) to explain key moves before trading starts.
