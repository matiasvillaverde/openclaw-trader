#!/usr/bin/env bash
set -euo pipefail
OPENCLAW_HOME="${OPENCLAW_HOME:-$HOME/.openclaw}"
BASE="${OPENCLAW_WORKSPACE:-$OPENCLAW_HOME/workspace}"
TOOLS_HOME="${OPENCLAW_TOOLS:-$OPENCLAW_HOME/tools}"
Q="$BASE/trading/monitor/wake_queue.jsonl"
DONE="$BASE/trading/monitor/wake_queue.processed.jsonl"
LOG="$BASE/trading/monitor/wake_processor.log"
mkdir -p "$BASE/trading/monitor"
[ -f "$Q" ] || exit 0

tail -n 20 "$Q" | while IFS= read -r line; do
  [ -n "$line" ] || continue
  echo "[$(date -u +%FT%TZ)] wake: $line" >> "$LOG"
  python3 "$TOOLS_HOME/risk/wakeup_review.py" >/dev/null 2>&1 || true
done
cat "$Q" >> "$DONE"
: > "$Q"
