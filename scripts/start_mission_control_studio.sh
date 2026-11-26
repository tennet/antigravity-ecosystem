#!/usr/bin/env bash
# ==============================================================================
# start_mission_control_studio.sh — Alias Unificato verso start_mission_control.sh
# Unico Progetto • Singola Porta (8787)
# ==============================================================================

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"

echo "=================================================================="
echo " 🚀 Antigravity Mission Control — Progetto Unico (Porta 8787)"
echo "=================================================================="
echo " [INFO] Unificazione completata: Mission Control e Studio sono integrati"
echo "        in un unico dashboard su http://127.0.0.1:8787."
echo "=================================================================="

exec "${SCRIPT_DIR}/start_mission_control.sh" "$@"
