# Stop Management Highlights

Source distilled from `trading/wiki-summaries/` and `trading/wiki-source/` to avoid loading massive files.

## Core principles

- Predefine invalidation before entry; no trade without stop.
- Initial risk per trade remains capped by playbook.
- Move stop to breakeven after first meaningful favorable move.
- Scale out partially to reduce emotional pressure and lock certainty.
- Protect open profits progressively; do not wait only for final target.

## Practical ladder

1. Entry + initial stop at invalidation.
2. At +0.3% to +0.5% or first structure confirmation: move stop to entry (+ small buffer).
3. At +1R: protect ~40-60% of unrealized gains.
4. At trend maturity / resistance proximity / momentum fade: protect ~60-75%.
5. On invalidation or regime flip: exit without hesitation.

## Long vs short

- Long: sell stop below market.
- Short: buy stop above market.
- Keep stop increments valid (stock >= $1 use 2 decimals).

## Discipline checks

- Never widen stop to avoid taking a planned loss.
- Replace stale stop orders when upgrading protection.
- Account for slippage and spread when deciding protection distance.
