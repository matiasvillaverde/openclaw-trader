#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="${1:-}"
if [ -z "$REPO_ROOT" ]; then
  REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
fi

OPENCLAW_HOME="${OPENCLAW_HOME:-$HOME/.openclaw}"
WORKSPACE="${OPENCLAW_WORKSPACE:-$OPENCLAW_HOME/workspace}"
TOOLS_HOME="${OPENCLAW_TOOLS:-$OPENCLAW_HOME/tools}"

mkdir -p "$WORKSPACE" "$TOOLS_HOME" "$WORKSPACE/trading" "$WORKSPACE/trading/monitor"

cp -R "$REPO_ROOT/skills" "$WORKSPACE/"
# Tools live in a single canonical location ($TOOLS_HOME). Skills and systemd
# units must reference $TOOLS_HOME (default ~/.openclaw/tools), not $WORKSPACE/tools.
cp -R "$REPO_ROOT/tools"/* "$TOOLS_HOME/"
cp -R "$REPO_ROOT/knowledge" "$WORKSPACE/trading/"
cp "$REPO_ROOT/trading/templates/PLAYBOOK.md" "$WORKSPACE/trading/PLAYBOOK.md"
cp "$REPO_ROOT/trading/templates/DISCOVERY.md" "$WORKSPACE/trading/DISCOVERY.md"
cp "$REPO_ROOT/trading/templates/AUTOTRADE.md" "$WORKSPACE/trading/AUTOTRADE.md"

mkdir -p "$WORKSPACE"
cp "$REPO_ROOT/profiles/templates/AGENTS.md" "$WORKSPACE/AGENTS.md"
cp "$REPO_ROOT/profiles/templates/SOUL.md" "$WORKSPACE/SOUL.md"
cp "$REPO_ROOT/profiles/templates/HEARTBEAT.md" "$WORKSPACE/HEARTBEAT.md"
cp "$REPO_ROOT/profiles/templates/USER.md" "$WORKSPACE/USER.md"
cp "$REPO_ROOT/profiles/templates/TOOLS.md" "$WORKSPACE/TOOLS.md"
cp "$REPO_ROOT/profiles/templates/IDENTITY.md" "$WORKSPACE/IDENTITY.md"

chmod +x "$TOOLS_HOME"/alpaca/*.sh
chmod +x "$WORKSPACE"/skills/ai-hedge-fund/run.sh
chmod +x "$TOOLS_HOME"/ops/*.sh

echo "Installed OpenClaw Trader assets to:"
echo "- Workspace: $WORKSPACE"
echo "- Tools:     $TOOLS_HOME"
echo
echo "Next steps:"
echo "  1. cp $REPO_ROOT/.env.example \$HOME/.openclaw-trader.env  # then fill in values"
echo "  2. python3 -m pip install -r $REPO_ROOT/requirements.txt"
echo "  3. set -a; source \$HOME/.openclaw-trader.env; set +a"
echo "  4. bash $REPO_ROOT/scripts/doctor.sh"
