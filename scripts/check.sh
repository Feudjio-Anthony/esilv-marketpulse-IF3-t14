#!/usr/bin/env bash
# Runs the same checks as GitHub Actions, before you push.
# Usage: bash scripts/check.sh
set -euo pipefail
cd "$(dirname "$0")/.."

echo "1/3 ruff check"
.venv/bin/ruff check .
echo "2/3 ruff format"
.venv/bin/ruff format --check .
echo "3/3 pytest"
.venv/bin/python -m pytest -q
echo "ALL CHECKS PASSED"
