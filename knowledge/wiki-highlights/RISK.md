# Risk Highlights

> "Survival is the only objective that matters."
> — Andrew Lo, *The Adaptive Markets Hypothesis* (2004), p.25

Everything else is optimization.

## First principles

- Preserve capital and avoid ruin before optimizing return.
- Predefine invalidation before entry; no stop means no trade.
- Size by risk per trade, not by conviction or "feel".
- Journal every trade and grade process quality, not only PnL.
- Never average down a thesis that has been invalidated.

## Per-trade risk

- Cap risk per trade as a fixed fraction of equity (typical pro range:
  ~0.25–1% for discretionary swing; numbers live in `PLAYBOOK.md`).
- Risk = `entry − stop` × shares; if you cannot state it in dollars, do not
  send the order.
- Quality of setup can scale size *within* the cap, never above it.
- Asymmetry first: target reward must justify the risk before friction
  (`net_expected_R` after spread, slippage, fees).

## Portfolio heat (sum of open risk)

- Total open risk across all positions is the real exposure — track it.
- Keep portfolio heat well below the sum of per-trade caps; one regime flip
  can hit every position at once.
- Treat correlated positions as one position for heat purposes
  (same sector, same factor, same catalyst, same beta cluster).
- Cap simultaneous risk in any single theme; diversification across
  *correlated* names is an illusion.

## Drawdown trip-wires

- Define daily, weekly, and monthly loss limits *before* the session.
- On daily limit: flatten new risk, manage existing only.
- On weekly limit: stand down, run review, return at reduced size.
- Negative compounding is asymmetric: a 50% loss requires a 100% gain
  (Greenblatt). Protect the denominator.
- Buffett (Jan 1962, partnership letter): aim to lose *relatively* less
  in down markets, not to avoid losses entirely. "I would consider a
  year in which we were down 15% and the Dow declined 25% to be much
  superior to a year when both the partnership and the Dow advanced
  20%." Bad-year protection is the test of an edge.
- Buffett (2005): "A long string of impressive numbers multiplied by
  a single zero always equals zero." See `BUFFETT.md` for the full
  framework and `BUFFETT_QUOTES.md` for verbatim sources.

## What "risk" actually includes

- Market risk (price moves against you).
- Gap risk (overnight / weekend / halt — stops do not always fire).
- Liquidity risk (spread widens, exit costs more than the stop implied).
- Event risk (earnings, Fed, CPI, guidance — see `NEWS.md`).
- Correlation risk (your "5 trades" are one trade in disguise).
- Behavioral risk (tilt, revenge, fatigue — see `PSYCHOLOGY.md`).
