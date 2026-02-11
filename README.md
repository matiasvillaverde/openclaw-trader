# OpenClaw Trader

This is a proof of concept for an AI-powered hedge fund. The goal of this project is to explore the use of AI to make trading decisions. This project is for educational purposes only and is not intended for real trading or investment.

This OpenClaw trading workspace pack includes:

- Trading-focused `AGENTS`/`SOUL`/`HEARTBEAT` profiles
- Skills for Alpaca, Financial Datasets, ai-hedge-fund, risk controls
- Tools for execution, stop management, wake signals, reviews
- Heartbeat + stream automation templates for market-hours operation

This repository contains **templates and reusable tooling**.
It does **not** include private keys, personal Telegram IDs, or private journals.

## What is included

- `skills/`: reusable trading skills (`SKILL.md`)
- `tools/`: Python/shell tools used by skills
- `profiles/templates/`: starter workspace profile files
- `trading/templates/`: starter playbook/autotrade/discovery files
- `knowledge/wiki-highlights/`: distilled trading principles
- `systemd/`: service templates for stream wake + market monitor
- `scripts/`: install + doctor scripts

## Requirements

- Linux host (Ubuntu/Debian recommended)
- Python 3.10+
- `openclaw` CLI installed and configured
- Optional: `poetry` + local clone of `virattt/ai-hedge-fund`

## Quick setup

1. Clone this repo.
2. Copy `.env.example` to `~/.openclaw-trader.env` and fill values.
3. Run installer:

```bash
bash scripts/install.sh --repo-root "$(pwd)"
```

4. Validate setup:

```bash
set -a; source ~/.openclaw-trader.env; set +a
bash scripts/doctor.sh
```

5. If using systemd automation:

Use the exact service install commands in `docs/SETUP.md` (it fills `__USER__` and `__HOME__` placeholders).

## Environment variables

Required for full functionality:

- `OPENROUTER_API_KEY`
- `FAL_KEY`
- `FINANCIAL_DATASETS_API_KEY`
- `APCA_API_KEY_ID`
- `APCA_API_SECRET_KEY`
- `APCA_API_BASE_URL` (`https://paper-api.alpaca.markets` for paper)

Optional:

- `AIHF_DIR` (default: `$HOME/ai-hedge-fund`)
- `AIHF_MODEL` (default: `z-ai/glm-4.5-air`)
- `OPENCLAW_HOME` (default: `$HOME/.openclaw`)
- `OPENCLAW_WORKSPACE` (default: `$OPENCLAW_HOME/workspace`)
- `OPENCLAW_TOOLS` (default: `$OPENCLAW_HOME/tools`)

## Security model

- Never commit `.env`, `openclaw.json`, or token/key markdown files.
- Keep runtime journals/traces local.
- Publish only templates, skills, and generic docs.

## Suggested workflow

1. Run discovery (`financial-datasets`, `market-research`, `ai-hedge-fund`).
2. Build risk-defined plans (`execution-cost`, `portfolio-risk`).
3. Execute with `alpaca-paper`.
4. Immediately manage risk with `stop-defense`:
   - `move-stop-entry`
   - `protect-profit`
5. Review with `wakeup-review`, `self-improvement`, `eod-review`.

## Disclaimer

This project is for educational and research purposes only.

- Not intended for real trading or investment
- No investment advice or guarantees provided
- Creator assumes no liability for financial losses
- Consult a financial advisor for investment decisions
- Past performance does not indicate future results
