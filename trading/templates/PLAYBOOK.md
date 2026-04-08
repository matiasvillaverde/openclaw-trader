# Trading Playbook

This file is the *instantiation* of the principles in
`knowledge/wiki-highlights/`. Principles win when they conflict with
this file. Update this file only after a weekly review, never mid-trade.

Anchors:
- Survival rules → `knowledge/wiki-highlights/RISK.md`
- Sizing math → `knowledge/wiki-highlights/SIZING.md`
- Stop ladder + ATR/time stops → `knowledge/wiki-highlights/STOP_MANAGEMENT.md`
- Session loop & regime filter → `knowledge/wiki-highlights/PROCESS.md`
- Catalyst & IV crush rules → `knowledge/wiki-highlights/NEWS.md`
- Tilt & circuit breakers → `knowledge/wiki-highlights/PSYCHOLOGY.md`
- Trade grading scorecard → `knowledge/wiki-highlights/JOURNAL.md`

## Primary goal

- Increase equity while minimizing losses and deep drawdowns.

## Allowed instruments (paper)

- Long equity
- Short equity
- Long calls / long puts
- Defined-risk option spreads

## Hard risk limits

- Per-trade risk target: 0.5% equity (hard cap 1.0%)
- Daily loss cap: 2.0% equity
- Weekly loss cap: 4.0% equity
- Monthly open+realized risk cap: 6.0% equity
- Correlated-theme cap: treat correlated positions as one bucket
- Minimum expected reward/risk: 2.0R (net of friction)

## Sizing

Equities:
- `risk_dollars = equity * risk_pct`
- `qty = floor(risk_dollars / abs(entry - stop))`

Options:
- Risk = premium paid (long options) or max spread loss (defined-risk spread)
- `contracts = floor(risk_dollars / max_loss_per_contract)`

## Execution frictions (required)

Before every trade, estimate:
- Spread cost
- Slippage (entry and exit)
- Fees/commissions/regulatory costs (if applicable)

Trade decision uses expected net edge:
- `net_expected_R = gross_expected_R - friction_R`
- If `net_expected_R` is weak or negative => `NO TRADE`.

## Discovery and tactics

Continuously run discovery for:
- unusual volume and relative strength/weakness
- earnings/macro/catalyst dislocations
- momentum continuation and exhaustion setups
- mean-reversion opportunities with clear invalidation

## Quality gate (0-10)

- Regime alignment
- Signal clarity
- Location/value
- Catalyst/news confirmation
- Clean risk definition

Trade only if score >= 7.
