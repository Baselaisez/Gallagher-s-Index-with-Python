#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
if [ ! -d ".venv" ]; then
  echo "[1/2] Creating Python virtual environment (.venv)..."
  python3 -m venv .venv
  .venv/bin/pip install -e .
fi
echo "[2/2] Starting Muwajjahat / Muveccehat Machine at http://127.0.0.1:8000"
.venv/bin/python -m muwajjahat_machine serve --host 127.0.0.1 --port 8000
