# Trading Process Highlights

A repeatable loop. Run it every session, in this order. Skipping a step
is the bug, not the trade that came out of it.

## The 6-step loop

1. **Regime check** — macro, volatility, trend/range context.
2. **Universe scan** — liquidity + catalyst + relative strength/weakness.
3. **Setup scoring** — only A-grade ideas pass (see `JOURNAL.md`).
4. **Plan** — entry, stop, target, size, max hold time, in writing.
5. **Execute** — limit/market discipline; no impulse edits to the plan.
6. **Review** — process errors first, PnL second; rule updates weekly.

## Step 1 expanded — regime detection

Regime is a *permission filter*, not a forecast. It tells you which
setups are allowed today, not which way the market goes.

- **Volatility band** (e.g., VIX-style):
  - Calm → trend-following allowed; tighten stops, normal size.
  - Normal → full playbook available.
  - Elevated → widen stops to match noise *and* shrink size; favor
    shorter holds and mean-reversion.
- **Trend strength** (e.g., ADX):
  - Choppy → stand aside on breakouts; only mean-reversion.
  - Trending → breakouts and pullbacks both valid; let winners run.
  - Strong trend → trail wider, position-trade allowed.
- **Breadth** (advancers vs decliners, % above 50DMA):
  - Broad participation → momentum quality is high.
  - Narrow / leadership-only → fragile; reduce gross, watch divergences
    as exit signals.

If volatility, trend, and breadth disagree, the most cautious of the
three wins. Never the most optimistic.

## Step 3 expanded — what "A-grade" means

A trade is A-grade only if *all* of these are true:

- It matches a setup defined in `PLAYBOOK.md` (no improvisation).
- The current regime permits that setup.
- Invalidation is structural and stateable in one sentence.
- Reward / risk after friction (`net_expected_R`) clears the playbook bar.
- You can size it within the per-trade cap *and* within portfolio heat.
- You are not on tilt and not inside a circuit-breaker window
  (see `PSYCHOLOGY.md`).

Anything less is B-grade or worse and should be passed on, not shrunk.
Smaller size on a bad setup is still a bad setup.

## Buffett's process tests

Two tests to apply *before* any trade enters the plan:

- *Circle of competence* (1989): "We concentrated on identifying
  one-foot hurdles that we could step over rather than because we
  acquired any ability to clear seven-footers." If the setup requires
  jumping a seven-footer, pass.
- *Aesop's bird-in-hand* (2000): valuation reduces to three questions
  — how certain are the birds in the bush, when will they emerge, and
  what is the risk-free rate? If you cannot answer all three, you
  cannot value the position, and you should not take it.

Buffett (1981, the Noah principle): "Predicting rain doesn't count,
building arks does." Process is *what you do before the storm*, not
what you say about the storm afterwards.

See `BUFFETT.md` for the full Buffett process framework.

## Discipline

- The plan is written *before* the order, not narrated after.
- "Impulse edits" includes widening stops, moving targets out, and
  adding to losers — all three are the same mistake in different clothes.
- A skipped step is logged as a process error in the journal even if
  the trade was a winner.
