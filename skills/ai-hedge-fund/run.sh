#!/usr/bin/env bash
set -euo pipefail
AIHF_DIR="${AIHF_DIR:-$HOME/ai-hedge-fund}"
POETRY_BIN="${POETRY_BIN:-$HOME/.local/bin/poetry}"
cd "$AIHF_DIR"
export PATH="$PATH:$HOME/.local/bin"
# Default to OpenRouter model to reduce Anthropic rate-limit failures.
MODEL="${AIHF_MODEL:-z-ai/glm-4.5-air}"
"$POETRY_BIN" run python src/main.py --analysts-all --model "$MODEL" "$@"
