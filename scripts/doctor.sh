#!/usr/bin/env bash
set -euo pipefail

OPENCLAW_HOME="${OPENCLAW_HOME:-$HOME/.openclaw}"
WORKSPACE="${OPENCLAW_WORKSPACE:-$OPENCLAW_HOME/workspace}"
TOOLS_HOME="${OPENCLAW_TOOLS:-$OPENCLAW_HOME/tools}"

required_env=(OPENROUTER_API_KEY FAL_KEY FINANCIAL_DATASETS_API_KEY APCA_API_KEY_ID APCA_API_SECRET_KEY APCA_API_BASE_URL)
missing=0

echo "[paths]"
echo "WORKSPACE=$WORKSPACE"
echo "TOOLS_HOME=$TOOLS_HOME"

echo "[env]"
for k in "${required_env[@]}"; do
  if [ -z "${!k:-}" ]; then
    echo "missing: $k"
    missing=1
  else
    echo "ok: $k"
  fi
done

echo "[binaries]"
command -v openclaw >/dev/null 2>&1 && echo "ok: openclaw" || { echo "missing: openclaw"; missing=1; }
command -v python3 >/dev/null 2>&1 && echo "ok: python3" || { echo "missing: python3"; missing=1; }

echo "[files]"
for f in \
  "$WORKSPACE/AGENTS.md" \
  "$WORKSPACE/skills/alpaca-paper/SKILL.md" \
  "$TOOLS_HOME/alpaca/stop_manager.py" \
  "$WORKSPACE/tools/ops/market_open_monitor.sh"; do
  [ -f "$f" ] && echo "ok: $f" || { echo "missing: $f"; missing=1; }
done

if [ "$missing" -ne 0 ]; then
  echo "doctor: FAIL"
  exit 1
fi

echo "doctor: OK"
