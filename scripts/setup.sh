#!/usr/bin/env bash
# Creates the virtual environment (.venv) and installs the exact versions.
# Usage: bash scripts/setup.sh
set -euo pipefail          # stop at the first error instead of hiding it
cd "$(dirname "$0")/.."    # always work from the root of the project

# "ensurepip" is the part of Python that puts pip in a new environment.
# Some computers have Python 3.12 without it, so we test it first.
if python3.12 -c "import ensurepip" 2> /dev/null; then
    python3.12 -m venv --clear .venv
elif python3 -c "import ensurepip" 2> /dev/null; then
    # Python 3.12 is missing or incomplete: a small tool called uv downloads it.
    echo "Python 3.12 is missing or incomplete, installing it with uv..."
    python3 -m venv --clear /tmp/uv-tool
    /tmp/uv-tool/bin/pip install --quiet uv
    /tmp/uv-tool/bin/uv venv --quiet --managed-python --python 3.12 --seed --clear .venv
else
    # Last solution on Ubuntu and Debian: install the missing part.
    echo "Installing the missing part of Python 3.12..."
    sudo apt-get update -qq
    sudo apt-get install -y -qq python3.12-venv
    python3.12 -m venv --clear .venv
fi

.venv/bin/python -m pip install --quiet --upgrade pip
.venv/bin/python -m pip install --quiet -r requirements.txt
echo "OK: $(.venv/bin/python --version) is ready in .venv"