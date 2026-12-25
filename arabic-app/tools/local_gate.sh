#!/usr/bin/env bash
# The local gate = the CI gate (.github/workflows/qissa-ci.yml), step for step, so nothing is pushed that CI would reject.
# (v370, 2026-12-04) CI failed on a Python unit test the local whole-suite run did not include; this script runs every CI step.
#   bash tools/local_gate.sh          → all steps, the whole smoke suite last — in parallel blocks, then its speed checks alone
#                                       (v371-T: tools/smoke_shards.py; the union of the shards = a serial run, check for check)
#   bash tools/local_gate.sh --quick  → every step but the smoke suite (seconds) — run before each push of code
# Keep it in step with qissa-ci.yml: a step added there is added here.
set -euo pipefail
cd "$(dirname "$0")/.."
echo "== validate_content (EVERY package: content/samples/* and content/user-uploads/*, as tools/release.py does)"
# (v372-OPS) CI validated 3 of 136 packages, so the Shudhūr package's 25 errors passed for weeks. Now every package; one line each,
# the full report of a package that fails, and the gate fails after all of them have been read.
vfail=0; vn=0
for p in content/samples/*/ content/user-uploads/*/; do
  vn=$((vn+1))
  if out=$(python3 tools/validate_content.py "${p%/}" 2>&1); then :; else echo "$out"; echo "FAIL ${p%/}"; vfail=$((vfail+1)); fi
done
echo "validated $vn packages, $vfail failed"
[ "$vfail" -eq 0 ]
echo "== Python unit tests (qissa_core)"
python3 -m unittest discover -s qissa_core/tests -t .
echo "== the first Emsile and Binâ sittings against the engine and the tales (v491-EMB: content/lessons491.json)"
python3 tools/lessons491.py --check
echo "== the model tools' unit tests (tools/ml/tests: no torch; the web tokenizer against Python's)"
python3 -m unittest discover -s tools/ml/tests
echo "== the deltas and the offline cache (v491-SPD: no browser, some seconds)"
node tools/delta.js --selftest
node tools/sw_test.js
echo "== build_prototype + no drift in reader.html / catalog.json / page_data.lock.json (v380-SIZE: the lock names the story that moved)"
python3 tools/build_prototype.py
git diff --exit-code prototype/reader.html content/catalog.json content/page_data.lock.json
echo "== the size of what git stores (v380-SIZE: GitHub refuses a push with a file above 104,857,600 bytes in any of its commits)"
python3 tools/page_data.py sizes
if [ "${1:-}" = "--quick" ]; then echo "== quick gate OK (smoke suite not run)"; exit 0; fi
echo "== smoke suite (whole: thirteen blocks, as many at once as the memory holds, then the speed pass alone — tools/smoke_shards.py)"
python3 tools/smoke_shards.py
echo "== local gate OK"
