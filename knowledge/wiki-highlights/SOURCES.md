# Sources

Primary sources for the principles in this directory. Every numeric or
behavioral claim in the highlights files should trace back to one of
these. Secondary sources (broker blogs, prop-firm education, YouTube)
are *excluded* — they were used during initial drafting but are not
authoritative and should not be cited.

If a future edit cannot find an anchor here for a claim it adds, the
claim is industry folklore and should be marked as such.

## Position sizing, Kelly, expectancy → `SIZING.md`, `RISK.md`

- **Kelly, J. L. Jr. (1956).** "A New Interpretation of Information
  Rate." *Bell System Technical Journal*, 35(4), 917–926.
  doi:10.1002/j.1538-7305.1956.tb03809.x — original derivation of the
  log-optimal betting fraction. Verified directly: Kelly derives
  `(1+ℓ)=2q, (1−ℓ)=2p` for the binary even-money case (p.920), which
  is equivalent to the modern `f* = W − (1−W)/R`. Two findings the
  practitioner literature usually omits: (a) Kelly explicitly says
  his criterion has "nothing to do with the value function which he
  attached to his money, but merely with the fact that it is the
  logarithm which is additive in repeated bets" (p.926) — i.e. *not*
  a drawdown-tolerance argument; (b) in the multi-outcome track-take
  case, Kelly notes the criterion can take individually
  negative-expectation bets as part of a portfolio, "which violates
  the criterion of the classical gambler" (p.925). Kelly does *not*
  propose fractional Kelly anywhere — that is Thorp 1969.
- **Thorp, E. O. (1969).** "Optimal Gambling Systems for Favorable
  Games." *Review of the International Statistical Institute*, 37(3),
  273–293 — and Thorp's later writings on fractional Kelly for noisy
  edge estimates.
- **Vince, R. (1990).** *Portfolio Management Formulas*. Wiley —
  fixed-fractional sizing, optimal-f.
- **Tharp, V. K. (2007).** *Definitive Guide to Position Sizing
  Strategies*. IITM — R-multiples, expectancy, System Quality Number
  (SQN). The R-multiple framing is Tharp's, not academic; cite him.

## Volatility, ATR, vol-targeted sizing → `STOP_MANAGEMENT.md`, `SIZING.md`

- **Wilder, J. W. Jr. (1978).** *New Concepts in Technical Trading
  Systems*. Trend Research — original definition of True Range and
  ATR(14) with Wilder smoothing. ADX is also from this book.
- **Moreira, A. & Muir, T. (2017).** "Volatility-Managed Portfolios."
  *Journal of Finance*, 72(4), 1611–1644. doi:10.1111/jofi.12513 —
  the foundational result: scaling exposure inversely to recent
  realized variance produces alpha across the market, value,
  momentum, profitability, and carry — a *static* mean-variance
  investor benefits.
- **Moreira, A. & Muir (2019).** "Should Long-Term Investors Time
  Volatility?" *Journal of Financial Economics*, 131(3), 507–527.
  doi:10.1016/j.jfineco.2018.09.011 — full paper read directly.
  Sample: US market portfolio, monthly data 1926–2015 (90 years),
  univariate (single risky asset). Investor model: Epstein-Zin
  preferences, baseline 20-year horizon, risk aversion = 5.

  **Headline result (abstract; replicated p.518, p.526):** "A
  long-term investor who ignores variation in volatility gives up
  the equivalent of 2.4% of wealth per year." This benefit is
  *larger* than the gain from timing expected returns and is robust
  to parameter uncertainty.

  **The two conditions** under which long-horizon investors would
  NOT need to time volatility (abstract): (1) the amount of mean
  reversion in returns disproportionately increases with volatility,
  AND (2) mean reversion happens quickly. The paper finds *neither*
  condition holds in the data → vol-timing is valuable even for an
  infinite-horizon investor.

  **Volatility composition channel (Section 4):** the paper introduces
  a new mechanism — when the share of "discount-rate" vs "cash-flow"
  shocks in volatility varies, this changes the optimal response.
  But the data still rule out parameters that would eliminate the
  vol-timing benefit (p.522).

  **Scope honesty for the wiki:** this paper studies *portfolio
  allocation* (one risky asset, one bond) over 20-year horizons. It
  is not directly about per-trade swing-trading sizing. The mechanism
  — scale exposure inversely to recent variance — generalizes to
  per-trade sizing, but the *magnitude* (2.4%/year) is for portfolio
  allocation. Use this paper as the academic anchor that "high vol →
  smaller exposure" *survives* even when the strawman objection
  ("but mean reversion makes vol timing pointless for long-horizon
  investors") is taken seriously. Do not cite the 2.4% number as if
  it applies to a swing trader's R-multiples.
- **Harvey, C. R., Hoyle, E., Korgaonkar, R., Rattray, S., Sargaison,
  M., & Van Hemert, O. (2018).** "The Impact of Volatility Targeting."
  *Journal of Portfolio Management*, 45(1), 14–33 — confirms Sharpe
  improvements concentrated in risk assets (equities, credit).
- **Engle, R. F. (1982).** ARCH, *Econometrica* 50(4) — volatility
  clustering; the empirical fact that justifies vol-based sizing.

## Earnings, PEAD, IV crush → `NEWS.md`

- **Ball, R. & Brown, P. (1968).** "An Empirical Evaluation of
  Accounting Income Numbers." *Journal of Accounting Research*, 6(2),
  159–178 — first documentation of post-earnings drift.
- **Bernard, V. L. & Thomas, J. K. (1989).** "Post-Earnings-
  Announcement Drift: Delayed Price Response or Risk Premium?"
  *Journal of Accounting Research*, 27 (Supplement), 1–36 — the
  canonical PEAD paper. **NOT yet verified at primary level.** I
  attempted three sources for the actual paper text and could not
  obtain it (JSTOR-paywalled; the UCLA `drift503` PDF I fetched does
  not cite the exact figures; the NYU archive PDF is image-only and
  not OCR'd in this environment).

  Two different secondary sources I consulted give *different*
  magnitudes: one perplexity deep-research summary cites "~6.31%
  abnormal return over 60 trading days for the top SUE decile
  (~25% annualized)"; another cites "~4.2% over 60 days" for the
  same paper. **I cannot tell which is correct without primary
  access.** The wiki should treat the *existence* and *direction*
  of PEAD as well-established (it is — every survey of market
  anomalies covers it) but should not cite a specific magnitude
  attributable to Bernard-Thomas without verification.

  What is reliably attributable to the paper from multiple
  consistent secondary sources: introduction of standardized
  unexpected earnings (SUE) as the surprise measure; comparison
  of an earnings-based model (EBM) and a security-return model
  (SRM); the finding that drift is concentrated in small firms and
  in the first three months post-announcement; the conclusion that
  underreaction (delayed price response) is more consistent with
  the data than a risk-premium explanation.

  Outstanding work: get a primary copy and verify the magnitude
  before any specific number is propagated into `NEWS.md`.
- **Bernard, V. L. & Thomas, J. K. (1990).** "Evidence That Stock
  Prices Do Not Fully Reflect the Implications of Current Earnings
  for Future Earnings." *Journal of Accounting and Economics*, 13(4),
  305–340 — the underreaction mechanism.
- **Patell, J. M. & Wolfson, M. A. (1979).** "Anticipated Information
  Releases Reflected in Call Option Prices." *Journal of Accounting
  and Economics*, 1(2), 117–140 — first formal model of pre-earnings
  IV rise and post-announcement IV crush.
- **Patell, J. M. & Wolfson, M. A. (1981).** "The Ex Ante and Ex Post
  Price Effects of Quarterly Earnings Announcements Reflected in
  Option and Stock Prices." *Journal of Accounting Research*, 19(2),
  434–458 — the "ex ante / ex post" decomposition still used today.

## Trading psychology, tilt, behavioral risk → `PSYCHOLOGY.md`

- **Kahneman, D. & Tversky, A. (1979).** "Prospect Theory: An Analysis
  of Decision under Risk." *Econometrica*, 47(2), 263–291 — loss
  aversion. This is the academic anchor for "negative compounding is
  asymmetric" and for tilt-as-loss-response.
- **Coval, J. D. & Shumway, T. (2005).** "Do Behavioral Biases Affect
  Prices?" *Journal of Finance*, 60(1), 1–34 — full paper read
  directly. Sample (p.2, p.9): CBOT T-Bond futures pit, *all* of
  1998, audit-trail data, 5+ million transactions, 1,082 traders of
  whom 426 are "locals" trading their own account on ≥100 days. Each
  trader trades ~$200M/day notional (p.2). Headline numbers (p.3–4):
  morning-loss traders have a **31.2%** chance of above-average
  afternoon risk vs **27.0%** for morning-gain traders (regression-
  based: 31.3% vs 26.9%, p.20). Losing traders are 17.4% more likely
  to place above-average numbers of afternoon trades, 9.5% more
  likely to trade at above-average sizes (p.4). Losing traders place
  38% of all afternoon price-setting trades despite losing only 32.9%
  of the time (p.4).

  **Critical scope caveats** (often dropped in second-hand summaries
  and which the wiki must respect):

  1. **Intraday only.** Section III.E (p.24): "no detectable
     relationship exists between profit and risk across trading days
     ... loss aversion is only pronounced at the daily horizon."
     Multi-day circuit breakers are not directly supported by this
     paper.

  2. **27% reversal applies only to position-expanding trades.** Table
     VII and surrounding text (p.28-29): for position-*contracting*
     price-setting trades, the difference between morning-loss and
     morning-gain traders is statistically insignificant. The 27%
     figure is specifically for traders *adding* risk to recover
     losses.

  3. **Volatility result is weak.** Section IV.C (p.32): "the results
     are far from conclusive. Since our tests employ only a single
     observation per day, our regressions have limited power." The
     wiki should not lean on the loss → afternoon volatility link.

  4. **The paper distinguishes loss aversion from other biases.**
     Self-attribution, representativeness, and house-money effect all
     predict a *positive* relationship between morning profits and
     afternoon risk-taking; loss aversion (Kahneman-Tversky risk-
     seeking in losses) is the only one that predicts the *negative*
     relationship the paper finds (Section I.A-C, p.5-9). So the
     finding identifies loss aversion *specifically*, not "behavioral
     biases" generically.

  5. **The price impact is rapidly arbitraged away.** p.29: "Other
     traders in the pit appear to regard them as noise trades, and
     trade aggressively against them. Any impact of the traders'
     behavioral biases on prices appears to be rapidly eliminated by
     other market participants." So tilt is *expensive to the
     individual* but not durably to prices.
- **Lo, A. W. & Repin, D. V. (2002).** "The Psychophysiology of
  Real-Time Financial Risk Processing." *Journal of Cognitive
  Neuroscience*, 14(3), 323–339 — full paper read directly. Sample
  (Table 5, p.334): 10 professional traders at the FX / interest-
  rate-derivatives unit of a major global bank in Boston. Experience
  breakdown is **5 high / 2 moderate / 3 low** (not 5/5 as
  loosely written elsewhere). Six sensors per trader: skin
  conductance, blood volume pulse, body temperature, respiration,
  facial EMG, forearm EMG. Heart rate is *derived* from BVP, not
  separately sensed.

  Findings (p.323 abstract, p.328-329): statistically significant
  electrodermal differences during transient market events vs
  no-event control; significant cardiovascular changes during
  volatility periods. Less-experienced traders show *more*
  significant responses across more event types (13 vs 5 t-stats
  significant at 5%); both groups respond to volatility events.

  **Crucial:** the 2002 paper does *not* link physiology to trading
  performance. The Discussion (p.332) explicitly says correlating
  autonomic responses to performance is *future work*, requiring
  a larger sample. Lo himself flags the paper (p.332): "results
  are, at best, suggestive and promising, not conclusive." That
  caveat is consistent with how Lo summarizes his own paper in the
  2004 AMH (p.23: "preliminary evidence"). Treat this paper as
  *the existence of the autonomic-response signal*, not as a
  performance result.

- **Lo, A. W., Repin, D. V. & Steenbarger, B. N. (2005).** "Fear and
  Greed in Financial Markets: A Clinical Study of Day-Traders."
  *American Economic Review (Papers & Proceedings)*, 95(2), 352–359 —
  full paper read directly. **This is the paper with the
  performance-link finding** that I had earlier misattributed to
  Lo & Repin 2002. The correction has been propagated through the
  wiki.

  Sample (p.354-355): 80 volunteer day-traders recruited from Linda
  Bradford Raschke's 5-week online training program (July-August
  2002). 33 completed all final questionnaires; 69 produced 755
  daily emotion + P&L records. Demographics: 57 male, 7 female, ages
  24-70 (median 45), median account $35K (range $200 to $1.8M),
  median experience 3 years. Methodology: **self-report**, not
  physiological — UWIST Mood Adjective Checklist (42 adjectives →
  8-category affect circumplex), IPIP NEO five-factor personality
  inventory, daily self-reported P&L.

  Headline finding (Table 4, p.356): all-trader correlations between
  Pleasant mood and normalized P&L = +37.5% (p < 0.0001), Unpleasant
  vs P&L = −31.7% (expected — pros feel better on profitable days).
  **The actual insight** is the tercile split: top-tercile traders
  show Pleasant ↔ P&L ≈ +32.4% / Unpleasant ↔ P&L ≈ −39.3%; bottom-
  tercile traders show +52.0% / −46.2%. The *worst* traders' moods
  track their daily P&L *more* tightly. Direct quote (p.357):
  "subjects whose emotional states exhibited higher correlations
  with their normalized daily profits-and-losses ... do tend to have
  worse overall profits-and-losses records."

  Personality result (p.355): NO statistically significant
  correlation between any of the Big Five personality dimensions
  (IPIP NEO) and trading performance — i.e., **no "trader
  personality type" emerged.** This is a useful corrective to the
  common claim that successful traders share specific traits.

  **The paper's own caveats — must be respected by the wiki:**
  - p.356: "the differences are not large enough to render this
    conjecture conclusive."
  - p.357: "lack of power because of our small sample size and the
    heterogeneity of our subject pool."
  - p.355: the study ran during a 20%+ S&P 500 drawdown (1006 to
    797 over the 5 weeks). Findings may not generalize to bull
    markets.
  - The subjects are *day-traders trading personal accounts* in a
    single 25-day window. Generalizing to swing or position trading
    is a stretch.

  Use this paper as a *directional* anchor for "tight mood-P&L
  coupling correlates with worse performance"; do not over-claim it.
- **Lo, A. W. (2004).** "The Adaptive Markets Hypothesis: Market
  Efficiency from an Evolutionary Perspective." *Journal of Portfolio
  Management*, 30(5), 15–29 — full paper read directly. Lo's own
  numbered "Practical Implications" (p.24-25):
  1. Risk-reward relations are unlikely to be stable over time; the
     equity risk premium is time-varying and path-dependent.
  2. Market dynamics are complex (cycles, panics, manias, bubbles,
     crashes) — these are not anomalies, they are the steady state.
  3. **"Investment strategies will also wax and wane, performing
     well in certain environments and performing poorly in others
     ... such strategies may decline for a time, and then return to
     profitability when environmental conditions become more
     conducive"** (p.24). This is the direct primary-source anchor
     for "edges decay → review and refine".
  4. "Innovation is the key to survival" — fixed strategies cannot
     deliver consistent returns; adaptation does (p.25).
  5. **"Survival is the only objective that matters"** (p.25, closing
     of practical implications). This is the direct primary-source
     anchor for `RISK.md`'s "Survival first" rule — and the wiki
     should quote Lo verbatim.

  Lo also explicitly frames behavioral biases as *adaptations to
  non-financial contexts*, not irrationalities (p.23): "behavioral
  biases abound. The origins of such biases are heuristics that are
  adapted to non-financial contexts, and their impact is determined
  by the size of the population with such biases versus the size of
  competing populations with more effective heuristics."
- **Steenbarger, B. N. (2015).** *Trading Psychology 2.0*. Wiley —
  Plan/Act/Review/Refine performance loop. Practitioner book, not
  academic, but the loop has empirical analogues in deliberate-practice
  literature (Ericsson).
- **Ericsson, K. A., Krampe, R. T. & Tesch-Römer, C. (1993).** "The
  Role of Deliberate Practice in the Acquisition of Expert
  Performance." *Psychological Review*, 100(3), 363–406 — academic
  anchor for the "review and refine one specific skill" cadence in
  `JOURNAL.md`.

## Buffett → `BUFFETT.md` and `BUFFETT_QUOTES.md`

All Buffett material in this directory was extracted from primary
sources read in full during the Buffett-letters synthesis pass. Files
are at `data/buffett-letters/` (gitignored — fetched fresh from
`berkshirehathaway.com/letters/`).

- **Buffett, W. E. (1957–1970).** *Buffett Partnership Ltd. Letters*,
  152-page combined compilation, mirrored at brianlangis.wordpress.com
  and buysidedigest.com. Read in full. The richest single sources are:
  - **January 1962 letter** (covering 1961) — Generals/Workouts/
    Controls taxonomy, the down-15-vs-down-25 drawdown framework
    ("not only in your cerebral regions, but also down in the pit
    of your stomach"), the 25%-borrowing cap, the case for
    relative-loss preservation in bad years.
  - **January 1966 letter** (covering 1965) — Ground Rule 7 (the
    40% concentration cap), the formal expectancy-and-spread sizing
    framework, the Noah School and Billy Rose anti-diworsification
    quotes.
  - **October 9, 1967 letter** — the strategic turning point. Four
    numbered reasons for lowering performance objectives, the "out
    of step" diagnosis, and the verbatim commitment "I will not
    abandon a previous approach whose logic I understand even
    though it may mean foregoing large and apparently easy profits."
  - **May 29, 1969 letter** — partnership wind-down. "The only way
    to slow down is to stop." Definitive text on knowing when an
    edge is gone.
- **Buffett, W. E. (1977–2024).** *Berkshire Hathaway Annual
  Shareholder Letters*. All 48 letters at berkshirehathaway.com/letters/.
  Read in full via four parallel agent passes (the gap-fill agent
  also picked up the 1998-2003 letters that were initially served as
  HTML stub-redirects). Highest-density letters for the wiki:
  - **1987** — full Mr. Market allegory (Graham via Buffett); the
    "patsy" maxim; "in the short run a voting machine; in the long
    run a weighing machine."
  - **1993** — the Beta-rejection passage; risk = permanent loss of
    purchasing power; the volatility-as-opportunity framing; the
    "approximately right vs precisely wrong" line; the 5-factor risk
    framework.
  - **2000** — Aesop's bird-in-hand essay (verified verbatim); "speculation
    is most dangerous when it looks easiest"; "dancing in a room in
    which the clocks have no hands."
  - **2002** — the verbatim "financial weapons of mass destruction"
    derivatives passage; "history teaches us that a crisis often
    causes problems to correlate in a manner undreamed of in more
    tranquil times"; the corporate-governance self-criticism
    ("collegiality trumped independence").
  - **2005** — the Gotrocks/Helpers parable ("How to Minimize
    Investment Returns"); Newton's South Sea Bubble loss; "for
    investors as a whole, returns decrease as motion increases."
  - **2008** — capital preservation under stress; "price is what
    you pay, value is what you get"; pessimism-friend-euphoria-enemy.
  - **2010** — "What We Don't Do" section; "never depend on the
    kindness of strangers"; supplier-of-liquidity vs supplicant.
  - **2014** — the 50-year retrospective. **Both** Buffett's "Past,
    Present and Future" *and* Munger's separate "Vice Chairman's
    Thoughts." Single most theme-rich Berkshire letter ever written.
  - **2017** — Protégé bet retrospective; "performance comes,
    performance goes; fees never falter"; "stick with big easy
    decisions and eschew activity"; the Kipling's *If* passage.
  - **2024** — Buffett's late-Buffett retrospective; the
    "thumb-sucking" framing of delayed mistake-correction;
    "mistakes fade away; winners can forever blossom."
- **Buffett, W. E. (1996, expanded).** *An Owner's Manual: Owner-Related
  Business Principles*. 6-page PDF, copyright 1996, 13 original
  principles + 2 added. Verified directly from
  `berkshirehathaway.com/ownman.pdf`. The full text is *not* vendored
  in the wiki repo (it is copyright Berkshire Hathaway); a local copy
  lives at `data/buffett-letters/owners-manual.pdf` (gitignored).
  Principles 7, 11, 12, and 14 are the most directly relevant to a
  trading workspace. Cited verbatim in `BUFFETT_QUOTES.md`.

## Munger → `MUNGER.md` and `BUFFETT_QUOTES.md`

- **Munger, C. T. (2005).** "The Psychology of Human Misjudgment."
  In *Poor Charlie's Almanack*, ed. Peter Kaufman. The 2005 expanded
  version is a near-complete rewrite from memory by Munger at age 81,
  done specifically for the book. **Read in full** (27 pages) from
  the value-investing-journey.com mirror, which is the canonical
  free-text version. Local copy at `data/munger/psychology-full.pdf`
  (gitignored — copyright Charlie Munger / Peter Kaufman). The
  shorter FS.blog "great-talks" PDF is only the preface; the
  full-text version is the value-investing-journey mirror.

  This essay is the *single most important* Munger primary text for
  trading. It enumerates 25 psychological tendencies with verbatim
  names, describes each in detail, gives Munger's antidotes, and
  ends with a worked example of *seven* tendencies acting together
  (the McDonnell Douglas evacuation-test failure, p.25-26). It is
  also the source of the personal Belridge Oil example (p.19), in
  which Munger walks through a $5.4M error of omission caused by
  Deprival Superreaction Tendency on himself.

  All 25 tendencies are listed verbatim in `MUNGER.md`; the
  trading-relevant subset (12 of the 25) gets one-line treatments
  there as well. Verbatim quotes with page references are in
  `BUFFETT_QUOTES.md`.

- **Munger, C. T. (2014).** "Vice Chairman's Thoughts — Past and
  Future." Section of the 2014 Berkshire Hathaway annual letter
  (the 50-year retrospective). Read in full as part of the
  Buffett-letters synthesis pass. The other major Munger primary
  text alongside the 2005 essay; covers the Berkshire system from
  Munger's perspective (concentration of decision-making, radical
  delegation, no acquisitions department, "inhuman patience" as the
  signature edge, errors of omission > errors of commission).

## Personas → `PERSONAS.md`

All quotes trace to **Jack Schwager's** *Market Wizards* series:
- *Market Wizards* (1989)
- *The New Market Wizards* (1992)
- *Stock Market Wizards* (2001)
- *Hedge Fund Market Wizards* (2012)
- *Unknown Market Wizards* (2020)

Page numbers in `PERSONAS.md` come from these books. They are
practitioner interviews, not academic research — `PERSONAS.md` is
explicit that these are behavioral templates, not strategies.

## What is *not* sourced and should be treated as folklore

The following appear in industry literature but I have not found a
peer-reviewed primary source for them. They are kept in the highlights
as conventions, not laws:

- "Risk 1–2% per trade" — convention; the academic literature on
  fractional Kelly supports a *range*, not this specific number.
- "2–3× ATR for stop placement" — Wilder did not prescribe a multiplier;
  this is later trader convention.
- "30–40% IV crush" — Patell & Wolfson document the *direction* and
  significance; the magnitude varies by name and is not a constant.
- "VIX < 15 / 15–25 / > 25" regime bands — convention from
  practitioner literature, not from a peer-reviewed regime-detection
  paper. Treat as a heuristic.
- "Stop after 3 consecutive losses" — convention; Coval & Shumway show
  the *underlying tilt effect* is real, but the exact threshold is not
  measured.

If you tighten any of these into a hard rule, do it in `PLAYBOOK.md`
based on your own measured expectancy, not based on a blog post.
