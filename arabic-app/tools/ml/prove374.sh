#!/bin/bash
# (v374-ML) before the second table is wired into a page: is that page's certain set untouched, and what do the filter and the guard fire on there?
#   flock LOCK bash tools/ml/prove374.sh PAGE.html OUTDIR SETS_DIR MODEL.json LISTS.txt     (NODE_PATH, CHROMIUM_PATH set)
# → OUTDIR/{page,twin}/*.rows.json, certain.txt («IDENTICAL» or every word that differs; exit 3), fired.txt. Reported, never tuned on.
set -e
here=$(cd "$(dirname "$0")" && pwd); page=$(realpath "$1"); mkdir -p "$2/page" "$2/twin"; out=$(realpath "$2"); sets=$(realpath "$3"); model=$(realpath "$4"); lists=$(realpath "$5"); cd "$here/../.."
python3 tools/ml/two_tables374.py build --page "$page" --model "$model" --lists "$lists" --out "$out/twin.html"
for s in trainside devquran shelf_holdA; do x="--file $sets/$s.jsonl"; [[ $s == devquran ]] && x="--set devside --genre quran"
  QISSA_T369=on READER=$page node tools/eval_locked_vowel.js $x --no-jumla --rows "$out/page/$s.rows.json" --json "$out/page/$s.json" > "$out/page/$s.txt" 2>&1
  QISSA_T369=on READER=$out/twin.html node tools/eval_locked_vowel.js $x --no-jumla --rows "$out/twin/$s.rows.json" --json "$out/twin/$s.json" > "$out/twin/$s.txt" 2>&1; done
rc=0; python3 tools/ml/two_tables374.py certain --a "$out/page" --b "$out/twin" trainside devquran shelf_holdA > "$out/certain.txt" || rc=$?
tail -1 "$out/certain.txt"
node tools/ml/fired374.js "$out/twin.html" devside=content/eval/devside_vowel.jsonl typed_dev="$sets/typed_dev.jsonl" owner_dev="$sets/owner_dev.jsonl" owner_train="$sets/owner_train.jsonl" shelf_holdB="$sets/shelf_holdB.jsonl" > "$out/fired.txt" 2>&1
cat "$out/fired.txt"; exit $rc
