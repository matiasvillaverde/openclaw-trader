# Position Sizing Highlights

Sizing is where edge meets survival. The goal is *consistent dollar risk*,
not consistent share count.

## Fixed fractional (the default)

- Risk a fixed fraction `f` of current equity on every trade.
- Shares = `(equity × f) / (entry − stop)`.
- Scales naturally: bigger after wins, smaller after losses, automatic
  drawdown protection.
- Typical discretionary range: `f ≈ 0.25%–1%`. The exact number lives in
  `trading/templates/PLAYBOOK.md`, not here.

## Volatility-normalized sizing

- Use ATR (or realized vol) so a noisy name and a quiet name carry the
  same dollar risk: `shares = risk$ / (k × ATR)`.
- High-vol regime → smaller size; low-vol regime → larger size.
- Prevents a single regime change from rerating every position at once.
- See `STOP_MANAGEMENT.md` for the matching ATR-based stop placement.

## Kelly — useful as a ceiling, dangerous as a target

- Kelly (1956) showed that betting a fraction `f* = W − (1 − W) / R`
  (where `W` is win rate and `R` is avg win / avg loss) maximizes the
  *log* of capital. With probability one, this strategy eventually
  overtakes any other constant fraction in a non-terminating game.
- Kelly's justification is law-of-large-numbers and log-additivity, not
  utility theory and *not* drawdown control. The paper explicitly
  brackets "the value function which he attached to his money" out of
  the derivation.
- Practical consequence (not in Kelly, added by Thorp 1969 and later):
  full Kelly assumes you *know* `W` and `R` exactly. Real edge
  estimates are noisy, so pros use **fractional Kelly** — typically
  ¼ Kelly — and treat full Kelly as an upper bound, never a target.
- If your edge estimate is noisy, halve the fraction again.
- Kelly also notes a counterintuitive consequence in the multi-outcome
  case: log-optimal sizing can take *individually negative-expectation*
  bets as part of a larger position. Edge is a portfolio property, not
  a per-trade property.

## R-multiples and expectancy (Van Tharp)

- Express every outcome in **R**: `R = (exit − entry) / (entry − stop)`.
  A 2R win is a win equal to twice the original risk.
- Expectancy = `mean(R)` across all trades. Positive expectancy is the
  whole game. Win rate alone tells you nothing.
- Track the *distribution* of R, not just the average — fat left tails
  invalidate any expectancy claim.
- System Quality Number (SQN) = `(mean(R) / std(R)) × √N` is a quick
  read on whether the edge survives variance at the sample size you have.

## Concentration: Buffett's Ground Rule 7

Buffett's most explicit sizing rule (Buffett Partnership, January 1966
letter, Ground Rule 7 added November 1965):

> "We diversify substantially less than most investment operations.
> We might invest up to 40% of our net worth in a single security
> under conditions coupling an extremely high probability that our
> facts and reasoning are correct with a very low probability that
> anything could drastically change the underlying value of the
> investment."

Two things to note:
- The 40% cap is the *exception*, not the rule. Default state
  (1961 letter): 5–6 generals at 5–10% each, smaller positions in
  10-15 others, 10-15 simultaneous workouts.
- Concentration is permitted *only when both* conditions hold —
  high confidence in the analysis AND structural durability of the
  underlying value. Either condition alone is not enough.

See `BUFFETT.md` for the Generals/Workouts/Controls categorical
framework that organized partnership-era sizing.

## Sizing discipline checks

- Never size up to "make back" a loss — that is the entry point of tilt.
- Never size up because conviction feels high; conviction is uncalibrated.
- If the stop is wider than usual, the position must be *smaller*, not the
  same shares with "more room".
- If you cannot compute size in your head from `risk$ / stop_distance`,
  the trade is not ready.
