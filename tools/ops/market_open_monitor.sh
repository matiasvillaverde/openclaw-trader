#!/usr/bin/env bash
set -euo pipefail
OPENCLAW_HOME="${OPENCLAW_HOME:-$HOME/.openclaw}"
BASE="${OPENCLAW_WORKSPACE:-$OPENCLAW_HOME/workspace}"
TOOLS_HOME="${OPENCLAW_TOOLS:-$OPENCLAW_HOME/tools}"
cd "$HOME"
LOG="$BASE/trading/monitor/monitor.log"
PIDFILE="$BASE/trading/monitor/monitor.pid"
mkdir -p "$(dirname "$LOG")"

echo $$ > "$PIDFILE"
echo "[$(date -u +%FT%TZ)] monitor started" >> "$LOG"

OPEN_HM="09:20"
CLOSE_HM="16:10"
FINAL_HM="18:30"

now_et_epoch(){ TZ=America/New_York date +%s; }
epoch_today(){ TZ=America/New_York date -d "$(TZ=America/New_York date +%F) $1" +%s; }
sleep_until(){ n=$(now_et_epoch); [ "$1" -gt "$n" ] && sleep $(( $1 - $n )); }

while true; do
  now=$(now_et_epoch)
  open=$(epoch_today "$OPEN_HM")
  close=$(epoch_today "$CLOSE_HM")
  final=$(epoch_today "$FINAL_HM")
  dow=$(TZ=America/New_York date +%u)

  if [ "$dow" -ge 6 ]; then
    target=$(TZ=America/New_York date -d "tomorrow 06:00" +%s)
    echo "[$(date -u +%FT%TZ)] weekend idle" >> "$LOG"
    sleep_until "$target"; continue
  fi

  if [ "$now" -lt "$open" ]; then
    echo "[$(date -u +%FT%TZ)] pre-open wait" >> "$LOG"
    sleep_until "$open"; continue
  fi

  if [ "$now" -le "$final" ]; then
    out=$(bash "$TOOLS_HOME/ops/trace_snapshot.sh" || true)
    echo "[$(date -u +%FT%TZ)] snapshot: $out" >> "$LOG"

    bash "$TOOLS_HOME/ops/process_wake_queue.sh" || true

    python3 "$TOOLS_HOME/risk/wakeup_review.py" >/dev/null 2>&1 || true

    if [ "$now" -ge "$close" ]; then
      python3 "$TOOLS_HOME/risk/self_improve.py" >/dev/null 2>&1 || true
      python3 "$TOOLS_HOME/risk/eod_review.py" >/dev/null 2>&1 || true
      echo "[$(date -u +%FT%TZ)] after-close review tick" >> "$LOG"
    fi

    sleep 300; continue
  fi

  target=$(TZ=America/New_York date -d "tomorrow 06:00" +%s)
  echo "[$(date -u +%FT%TZ)] outside window" >> "$LOG"
  sleep_until "$target"
done
