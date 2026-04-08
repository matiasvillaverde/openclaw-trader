# Stop Management Highlights

Stops protect capital and protect *you* from yourself. They are not
suggestions and they are not negotiable mid-trade.

## Core principles

- Predefine invalidation before entry; no trade without stop.
- Initial risk per trade is capped by `RISK.md` / `PLAYBOOK.md`.
- Move stop to breakeven only after a meaningful favorable move, not on
  hope.
- Scale out partially to reduce emotional pressure and lock certainty.
- Protect open profits progressively; do not wait only for final target.
- Never widen a stop to avoid taking a planned loss. Ever.

## Practical ladder (structure-based)

1. Entry + initial stop at invalidation.
2. At first structure confirmation (e.g. +0.3%–0.5% or higher-low form):
   stop to entry + small buffer.
3. At +1R: protect ~40–60% of unrealized gains.
4. At trend maturity / resistance / momentum fade: protect ~60–75%.
5. On invalidation or regime flip: exit without hesitation.

## Volatility-based stops (ATR)

- Use ATR(14) so the stop matches the asset's normal noise. A stop tighter
  than 1×ATR is usually a donation to the spread.
- Initial stop ≈ entry − `k × ATR` (typical `k` ≈ 1.5–3 for swing).
- Trailing stop = `highest_high_since_entry − k × ATR` once in profit.
- ATR's true range already includes overnight gaps — but stops do not
  fire inside a gap, so size for the gap, do not assume the stop catches
  it.
- High-vol regime widens stops *and* shrinks size; low-vol does the
  opposite. Dollar risk stays constant.

## Time stops

- Define a max-hold horizon at entry. If the thesis has not played out
  by then, exit — unrealized opportunity cost is real cost.
- Common form: "exit at close on day N if not at +0.5R".
- Time stops kill zombie trades that drain attention and capital cap.

## Long vs short mechanics

- Long: sell stop below market.
- Short: buy stop above market.
- Stocks ≥ $1: 2 decimal increments. Sub-dollar names: 4 decimals.

## Thesis stops vs price stops (Buffett)

Buffett's analog to a stop is *thesis invalidation*, not price level.
The structural and ATR ladders above remain the discipline for size,
slippage, and volatility-driven exits. Thesis stops are a *separate*
discipline that operates on top of them.

Two Buffett anchors that frame this:

> "Of Wall Street maxims the most foolish may be 'You can't go broke
> taking a profit.'" — 1987 letter

A profit taken because the price moved is not the same as a profit
taken because the *thesis* completed. Cutting a winner with a thesis
intact is the same mistake as widening a stop on a loser with a
thesis broken — both let price drive process.

> "Charlie would have moved swiftly to close down Gen Re Securities —
> no question about that. I, however, dithered." — 2003 letter

The opposite failure mode: known-bad position, no price stop fired,
and the thesis-stop sat unenforced for months. Munger's anti-
thumb-sucking rule (see `PSYCHOLOGY.md` and `MUNGER.md`) applies here
— once the thesis is broken, exit immediately. The cost of
procrastinating on a known-bad book compounds.

**Practical implication:** every position needs *two* exit triggers
defined at entry — a structural/ATR stop (price-driven, mechanical)
and a thesis stop (information-driven, manual). Neither replaces
the other. The structural stop protects you from being wrong about
the size; the thesis stop protects you from being wrong about the
direction.

## Discipline checks

- Replace stale stop orders when upgrading protection — leftover working
  orders cause double-fills and wrong-direction exits.
- Account for spread and slippage when placing protection: the fill is
  not the trigger.
- After any stop move, re-state the new risk in dollars and R out loud
  (or in the journal). If you cannot, you do not actually know it.
