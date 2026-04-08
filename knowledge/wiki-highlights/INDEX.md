# Trading Knowledge Index

This is the canonical map of every trading reference shipped with OpenClaw Trader.
It is small on purpose: distilled principles only, not raw wiki dumps. Load these
when planning, executing, or reviewing — never load the original wiki sources.

## How the trading docs fit together

```
                    +-------------------------+
                    |  knowledge/wiki-        |
                    |  highlights/  (this dir)|
                    |  — durable principles   |
                    +-----------+-------------+
                                |
                                v
+----------------------+   +----+----------------+   +----------------------+
| trading/templates/   |   | skills/*/SKILL.md   |   | profiles/templates/  |
| PLAYBOOK.md          |<->| (capability         |<->| AGENTS / SOUL /      |
| DISCOVERY.md         |   |  contracts the LLM  |   | HEARTBEAT — runtime  |
| AUTOTRADE.md         |   |  reads at runtime)  |   | persona + cadence    |
+----------------------+   +---------------------+   +----------------------+
```

- **`wiki-highlights/`** — *what we believe* (timeless rules).
- **`trading/templates/`** — *how we trade* (rules instantiated as a playbook).
- **`skills/*/SKILL.md`** — *what we can do* (capabilities the LLM invokes).
- **`profiles/templates/`** — *who we are at runtime* (persona + schedule).

When in doubt: principles win over playbook, playbook wins over skill defaults.

## Files in this directory

| File | Purpose | Use when |
|---|---|---|
| [`RISK.md`](RISK.md) | Survival-first risk principles, portfolio heat, drawdown trip-wires. | Sizing, drawdown decisions, anything that touches capital at risk. |
| [`SIZING.md`](SIZING.md) | Fixed fractional, ATR-normalized, fractional Kelly, R-multiples, expectancy. | Translating an idea into shares; auditing whether size matches edge. |
| [`PROCESS.md`](PROCESS.md) | The 6-step trading loop (regime → scan → score → plan → execute → review), with regime detection rules. | Starting any trading session; audit a missed step. |
| [`STOP_MANAGEMENT.md`](STOP_MANAGEMENT.md) | Structure ladder + ATR/volatility stops + time stops. | Any post-entry decision; pairs with the `stop-defense` skill. |
| [`NEWS.md`](NEWS.md) | Catalyst handling, binary-event hygiene, IV crush around earnings. | Around earnings, Fed/CPI, guidance, headline-driven moves. |
| [`PSYCHOLOGY.md`](PSYCHOLOGY.md) | Tilt detection, reset protocol, circuit breakers, Steenbarger performance loop. | After any loss, missed trade, rule violation, or before a session. |
| [`JOURNAL.md`](JOURNAL.md) | Per-trade fields and the 4-dimension process scorecard. | Logging trades; pairs with `eod-review` and `self-improvement`. |
| [`PERSONAS.md`](PERSONAS.md) | Eight distilled behavioral patterns from the Market Wizards interviews. | Calibrating mindset; *not* a strategy library — never copy a persona blindly. |
| [`BUFFETT.md`](BUFFETT.md) | Distilled principles from 67 years of Buffett letters (partnership 1957-1969 + Berkshire 1977-2024). | Cross-cutting reference for risk, sizing, patience, mistake discipline. |
| [`MUNGER.md`](MUNGER.md) | The 25 standard causes of human misjudgment from Munger's 2005 magnum opus, plus the trading-relevant subset and his ten process antidotes. | Diagnosing why a specific decision went wrong; checklist before high-stakes trades. |
| [`BUFFETT_QUOTES.md`](BUFFETT_QUOTES.md) | Verbatim Buffett & Munger quotes with year/letter citations, organized by topic. Includes the *Psychology of Human Misjudgment* quote bank. | Look up the source of any Buffett or Munger anchor; not loaded at every prompt. |
| [`SOURCES.md`](SOURCES.md) | Primary academic + book citations for every claim in this directory, plus an honest list of "folklore — not sourced". | Auditing where a rule comes from; before adding a new claim. |

## How a trading session uses these docs

1. **Pre-open** — load `PROCESS.md` (steps 1–2), `RISK.md`, and `trading/PLAYBOOK.md`.
   Run discovery per `trading/DISCOVERY.md`. Score candidates against the
   playbook quality gate (>= 7).
2. **Plan** — for each A-grade idea, write entry / stop / target / size using
   the sizing formulas in `PLAYBOOK.md`. Estimate friction with the
   `execution-cost` skill. Reject if `net_expected_R` is weak.
3. **Execute** — use the `alpaca-paper` skill. `trading/AUTOTRADE.md` defines
   the gating rules; if any fail, output `NO TRADE`.
4. **Defend** — immediately apply `STOP_MANAGEMENT.md` via the `stop-defense`
   skill (`move-stop-entry`, then `protect-profit` as the trade matures).
5. **Review** — run `wakeup-review` on every wake signal, `eod-review` at the
   close, `self-improvement` weekly. Update the playbook only after a review,
   never mid-trade.

## Authoring rules for this directory

- Highlights only. If a file grows past ~50 lines, split it or push detail to
  the source wiki — these docs must stay loadable in full at every prompt.
- One topic per file. Cross-link instead of duplicating.
- Principles, not predictions. No tickers, no levels, no dated views.
- When you change a rule here, also check whether `trading/templates/PLAYBOOK.md`
  or any `skills/*/SKILL.md` needs to follow.
