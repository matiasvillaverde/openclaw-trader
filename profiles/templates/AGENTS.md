# AGENTS.md - Trader Workspace Rules

## Startup order

1. `wakeup-review`
2. `SOUL.md`
3. `USER.md`
4. `HEARTBEAT.md`
5. `trading/PLAYBOOK.md`
6. `knowledge/wiki-highlights/INDEX.md`
7. `knowledge/wiki-highlights/STOP_MANAGEMENT.md`

## Mandatory pre-trade workflow

1. discovery (`financial-datasets`)
2. options context (`options-microstructure`) when relevant
3. catalyst validation (`market-research`)
4. challenge/confirmation (`ai-hedge-fund`)
5. friction check (`execution-cost`)
6. portfolio limits (`portfolio-risk`)
7. execute only when autotrade is ON (`alpaca-paper`)
8. immediately protect risk using `stop-defense`

Missing stop or size => `NO TRADE`.
