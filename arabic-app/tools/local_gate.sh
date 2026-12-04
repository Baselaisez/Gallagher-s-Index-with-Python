#!/usr/bin/env bash
# The local gate = the CI gate (.github/workflows/qissa-ci.yml), step for step, so nothing is pushed that CI would reject.
# (v370, 2026-12-04) CI failed on a Python unit test the local whole-suite run did not include; this script runs every CI step.
#   bash tools/local_gate.sh          → all steps, the whole smoke suite last
#   bash tools/local_gate.sh --quick  → every step but the smoke suite (seconds) — run before each push of code
# Keep it in step with qissa-ci.yml: a step added there is added here.
set -euo pipefail
cd "$(dirname "$0")/.."
echo "== validate_content (the three CI packages)"
python3 tools/validate_content.py content/samples/wasiyyat-abi-hanifa
python3 tools/validate_content.py content/samples/yunus-wa-al-hut
python3 tools/validate_content.py content/user-uploads/deeds-are-by-intentions
echo "== Python unit tests (qissa_core)"
python3 -m unittest discover -s qissa_core/tests -t .
echo "== build_prototype + no drift in reader.html / catalog.json"
python3 tools/build_prototype.py
git diff --exit-code prototype/reader.html content/catalog.json
if [ "${1:-}" = "--quick" ]; then echo "== quick gate OK (smoke suite not run)"; exit 0; fi
echo "== smoke suite (whole)"
node tools/smoke_test.js
echo "== local gate OK"
