#!/usr/bin/env bash
set -euo pipefail
OPENCLAW_HOME="${OPENCLAW_HOME:-$HOME/.openclaw}"
TOOLS_HOME="${OPENCLAW_TOOLS:-$OPENCLAW_HOME/tools}"
python3 "$TOOLS_HOME/alpaca/execute_or_queue.py" "$@"
