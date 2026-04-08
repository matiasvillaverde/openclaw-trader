# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

OpenClaw Trader is a **template + tooling pack** for an AI-powered paper-trading workspace built on top of the `openclaw` CLI. It is a proof of concept for educational use only — no real-money trading. This repo contains **only reusable templates, skills, and tools**; runtime state (private keys, journals, workspace profiles with personal IDs, `openclaw.json`, `.env`) must never be committed.

## Setup / common commands

```bash
# Install (wires templates into ~/.openclaw)
bash scripts/install.sh --repo-root "$(pwd)"

# Validate environment + dependencies
set -a; source ~/.openclaw-trader.env; set +a
bash scripts/doctor.sh
```

There is no build step, no test suite, and no linter configured. Tools are standalone Python/shell scripts invoked by skills at runtime via the `openclaw` CLI.

Required env vars (see `.env.example`): `OPENROUTER_API_KEY`, `FAL_KEY`, `FINANCIAL_DATASETS_API_KEY`, `APCA_API_KEY_ID`, `APCA_API_SECRET_KEY`, `APCA_API_BASE_URL` (use `https://paper-api.alpaca.markets`).

## Architecture

The system is organized as four cooperating layers:

1. **`skills/`** — each subdirectory is a discrete capability defined by a `SKILL.md` (the contract the LLM reads). Skills are grouped by purpose: discovery (`financial-datasets`, `market-research`, `ai-hedge-fund`, `macro-cross-market`, `options-microstructure`), risk/sizing (`execution-cost`, `portfolio-risk`), execution (`alpaca-paper`), risk management (`stop-defense` with `move-stop-entry` / `protect-profit`), and review loops (`wakeup-review`, `eod-review`, `self-improvement`, `trading-wiki`). Skills delegate the actual work to scripts in `tools/`.

2. **`tools/`** — the executable layer, grouped by domain (`alpaca`, `execution`, `financialdatasets`, `options`, `research`, `risk`, `ops`). Skills shell out to these; they are the only place real I/O happens.

3. **`profiles/templates/`** and **`trading/templates/`** — starter `AGENTS` / `SOUL` / `HEARTBEAT` profiles and playbook/autotrade/discovery files. The installer copies these into the user's `$OPENCLAW_HOME` workspace; the originals here stay generic.

4. **`systemd/`** — service unit templates (with `__USER__` / `__HOME__` placeholders) for market-hours automation: stream wake + market monitor. Install commands live in `docs/SETUP.md`.

`knowledge/wiki-highlights/` holds distilled trading principles surfaced by the `trading-wiki` skill.

## Intended workflow (informs how skills compose)

Discovery → risk-defined planning → paper execution via `alpaca-paper` → immediate stop placement via `stop-defense` (`move-stop-entry`, then `protect-profit`) → end-of-day and self-improvement reviews. New skills/tools should slot into one of these stages rather than crossing layers.

## Boundaries

- Edits to `skills/*/SKILL.md` change LLM behavior at runtime — treat them as the public interface.
- `tools/` scripts are the only layer that touches Alpaca, Financial Datasets, or filesystem state.
- Never add personal identifiers, API keys, account IDs, or filled-in profiles to this repo. Templates only.
