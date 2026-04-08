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

echo "[python deps]"
for mod in requests websockets yfinance pandas; do
  if python3 -c "import ${mod}" >/dev/null 2>&1; then
    echo "ok: ${mod}"
  else
    echo "missing: python module ${mod} (install via: pip install -r requirements.txt)"
    missing=1
  fi
done

echo "[alpaca connectivity]"
if [ -n "${APCA_API_KEY_ID:-}" ] && [ -n "${APCA_API_SECRET_KEY:-}" ] && [ -n "${APCA_API_BASE_URL:-}" ]; then
  code=$(curl -s -o /dev/null -w "%{http_code}" \
    -H "APCA-API-KEY-ID: ${APCA_API_KEY_ID}" \
    -H "APCA-API-SECRET-KEY: ${APCA_API_SECRET_KEY}" \
    "${APCA_API_BASE_URL%/}/v2/account" || echo "000")
  if [ "$code" = "200" ]; then
    echo "ok: alpaca /v2/account ($code)"
  else
    echo "fail: alpaca /v2/account returned HTTP $code"
    missing=1
  fi
else
  echo "skip: alpaca creds not in env"
fi

echo "[files]"
for f in \
  "$WORKSPACE/AGENTS.md" \
  "$WORKSPACE/skills/alpaca-paper/SKILL.md" \
  "$TOOLS_HOME/alpaca/stop_manager.py" \
  "$TOOLS_HOME/alpaca/stream_wake.py" \
  "$TOOLS_HOME/ops/market_open_monitor.sh"; do
  [ -f "$f" ] && echo "ok: $f" || { echo "missing: $f"; missing=1; }
done

if [ "$missing" -ne 0 ]; then
  echo "doctor: FAIL"
  exit 1
fi

echo "doctor: OK"
