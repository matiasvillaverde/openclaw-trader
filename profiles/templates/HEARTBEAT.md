# HEARTBEAT.md

Active window: 06:00-18:30 America/New_York.

Premarket:

1. cross-market context (`macro-cross-market`)
2. scan leaders/laggards (`financial-datasets`)
3. deep catalyst research (`market-research`)

Regular session:

1. consume wake signals (`trading/monitor/wake_queue.jsonl`)
2. discovery -> risk checks -> execute
3. on fill/partial fill: `stop-defense move-stop-entry`
4. on expansion: `stop-defense protect-profit`

After close:

1. `self-improvement`
2. `eod-review`
3. update one rule from findings
