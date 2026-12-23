#!/usr/bin/env bash
# Starts the dashboard on http://127.0.0.1:8050 (Ctrl+C to stop).
# Usage: bash scripts/run.sh
set -euo pipefail
cd "$(dirname "$0")/.."

if [ ! -x .venv/bin/python ]; then
    echo "The environment is missing. Run first: bash scripts/setup.sh"
    exit 1
fi
.venv/bin/python -m src.app.main
