#!/usr/bin/env bash
set -euo pipefail
OPENCLAW_HOME="${OPENCLAW_HOME:-$HOME/.openclaw}"
BASE="${OPENCLAW_WORKSPACE:-$OPENCLAW_HOME/workspace}"
cd "$HOME"
TS=$(date -u +%Y%m%dT%H%M%SZ)
DAY=$(TZ=America/New_York date +%F)
OUTDIR="$BASE/trading/traces/$DAY"
mkdir -p "$OUTDIR"
OUT="$OUTDIR/${TS}_snapshot.md"

{
  echo "# Trace Snapshot"
  echo ""
  echo "- UTC: $(date -u +%FT%TZ)"
  echo "- ET: $(TZ=America/New_York date +%FT%T%z)"
  echo ""
  echo "## Service"
  echo "- openclaw.service: $(systemctl is-active openclaw.service || true)"
  echo "- gateway listener:"
  ss -ltnp 2>/dev/null | grep 18789 || true
  echo ""
  echo "## Channel Probe"
  openclaw channels status --probe 2>/dev/null | sed -n "1,80p" || true
  echo ""
  echo "## Pending Orders"
  find "$BASE/trading/orders/pending" -maxdepth 1 -type f -name '*.json' | wc -l | awk '{print "- count:",$1}'
  find "$BASE/trading/orders/pending" -maxdepth 1 -type f -name '*.json' | head -n 10 | sed 's/^/- /'
  echo ""
  echo "## Journal Tail"
  J="$BASE/trading/journal/$(TZ=America/New_York date +%F).md"
  if [ -f "$J" ]; then
    tail -n 60 "$J"
  else
    echo "No journal for today yet: $J"
  fi
  echo ""
  echo "## Gateway Log Tail"
  L=$(ls -1t /tmp/openclaw/openclaw-*.log 2>/dev/null | head -n 1 || true)
  if [ -n "$L" ]; then
    echo "- file: $L"
    tail -n 120 "$L"
  else
    echo "No gateway log found under /tmp/openclaw"
  fi
} > "$OUT"

echo "$OUT"
