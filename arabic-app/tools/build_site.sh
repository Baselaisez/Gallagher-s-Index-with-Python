#!/usr/bin/env bash
# build_site.sh OUTDIR [--app-voice] — the hosted copy of the reader, exactly as it is published: the split page + its code and data
# files (tools/pubsplit.py), the PWA shell (manifest, sw.js, icons), the privacy page, recorded narration, and the entrance page as
# index.html. ONE definition, used by the GitHub Pages workflow (.github/workflows/qissa-pages.yml), the owner's-host deploy
# workflow (qissa-deploy.yml) and tools/web_release.py — so the three can never publish different sites (v372-OPS).
#   --app-voice   keep whatever generated voice is there (narration/*/app, narration/app-voice.json) unasked: the Pages workflow's app_voice input,
#                 which renders one itself. Without it (the owner's host) only the approved voice stays: tools/voice_gate.py decides (v375-WEB)
# Run from anywhere; OUTDIR is created (it must not exist or must be empty).
# (v372-SEC) the code (app-<hash>.js) is minified by default: QISSA_MINIFY=1 unless the caller set it (QISSA_MINIFY=0 for a readable
# debugging build). It needs node and terser 5 (found through QISSA_TERSER, arabic-app/node_modules or NODE_PATH — tools/minify_app.js);
# without them the build FAILS. The data files, the page's inline scripts, sw.js and the repository reader are never minified.
set -euo pipefail
OUT="${1:?usage: build_site.sh OUTDIR [--app-voice]}"; VOICE="${2:-}"
APP="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"
[ -z "$(ls -A "$OUT")" ] || { echo "build_site.sh: $OUT is not empty"; exit 2; }
cd "$APP"
# (v379-WEB) a page whose i'rab model was fitted on other stories trains it itself, in one task of many seconds: no site is made of it
node tools/model_fits.js >&2 || exit 4
export QISSA_MINIFY="${QISSA_MINIFY:-1}"
export QISSA_CODESPLIT="${QISSA_CODESPLIT:-1}"   # (v374-WEB) the code in two parts, the engines after the first story (tools/split_code.js); 0 = whole
export QISSA_PACK="${QISSA_PACK:-1}"   # (v375-WEB) the stories and the tables as packed columns (tools/pack_bodies.js); 0 = the .js slices
# (v375-WEB) the app's own voice goes into the site only if tools/voice_gate.py says yes (the approved voice and revision, every clip whole and from
# today's text) and names the stories; on any other answer, a crash of the gate too, it is left out below and the build goes on. The gate's line stands
# in the log. The page is told the same names (pubsplit.py: VOICE377), so it never offers a voice the site does not have.
VOICED=""; if [ "$VOICE" != "--app-voice" ]; then VOICED="$(python3 tools/voice_gate.py prototype/narration)" || VOICED=""; export QISSA_VOICE377="$VOICED"; fi
python3 tools/pubsplit.py prototype/reader.html "$OUT" >/dev/null
cp prototype/manifest.webmanifest prototype/sw.js prototype/privacy.html "$OUT/"
cp -r prototype/icons "$OUT/icons"
# (v349) recorded narration (narration/<story>/audio/): plain files beside the page, fetched only on a story's first listen
if [ -d prototype/narration ]; then cp -r prototype/narration "$OUT/narration"; fi
# (v375-WEB) pictures/<name>-<10 hex>.webp (tools/picture.py names and checks them): fetched only when a screen shows one
if [ -d prototype/pictures ]; then python3 tools/picture.py --check >/dev/null || { python3 tools/picture.py --check >&2; exit 3; }; python3 tools/scene_cards.py --check >&2 || exit 3; mkdir "$OUT/pictures"; find prototype/pictures -maxdepth 1 -type f ! -name '*.json' -exec cp {} "$OUT/pictures/" \;; fi
# (v491-DSA) fonts/: pubsplit wrote the reader's files from the page itself; the entrance page names the same ones. The licence goes with them.
python3 tools/ar_font.py --check >&2 || exit 3; face="$(python3 -c 'import sys; sys.path.insert(0, "tools"); import ar_font; print(ar_font.FACE)')"
cp "prototype/fonts/OFL-$face.txt" "$OUT/fonts/"
if [ -f prototype/welcome.html ]; then for f in $(grep -oE 'fonts/[a-z0-9-]+\.woff2' prototype/welcome.html | sort -u); do [ -f "$OUT/$f" ] || { echo "build_site.sh: the entrance page names $f, which the split did not write" >&2; exit 3; }; done; fi
# (v377-ML) model/: the second vowelling table and the model on the device — fetched by the page alone, after the shelf / when the learner asks
if [ -d prototype/model ]; then python3 tools/ml/web/pack_web.py --check >&2 || exit 3; cp -r prototype/model "$OUT/model"; fi
# the front door is the entrance page (it warms the offline cache); without it, the app itself
if [ -f prototype/welcome.html ]; then cp prototype/welcome.html "$OUT/index.html"; else cp "$OUT/reader.html" "$OUT/index.html"; fi
# (v375-WEB) the entrance page says how much «download now» is: the real size of this build, as the host sends it — the packed files as they are, the
# rest at the host's own light compression (Brotli 0 in 16-KB pieces: within 1 % of the 22 Dec deploy log), without each story's own small file
if [ -f prototype/welcome.html ]; then node tools/site_size.js "$OUT" --stamp "$OUT/index.html"; fi
if [ "$VOICE" != "--app-voice" ] && [ -z "$VOICED" ]; then rm -rf "$OUT"/narration/*/app "$OUT/narration/app-voice.json"; fi
# a story left out by the gate (its text changed after it was spoken) goes out alone, from the files and from the list
if [ "$VOICE" != "--app-voice" ] && [ -n "$VOICED" ]; then python3 tools/voice_gate.py --prune "$OUT/narration" "$VOICED"; fi
# (v372-SEC) only the app: no source map, no dev file (tools, research, tests, eval data, notes) — the site is listed and checked here
find "$OUT" -depth -type d -empty -delete; mkdir -p "$OUT"
bad="$(python3 - "$OUT" <<'PY'
import os, re, sys
ok = re.compile(r"(index|reader|privacy)\.html|sw\.js|manifest\.webmanifest|app(-[0-9a-f]{10})?\.js|data/[a-z][0-9]*-[0-9a-f]{10}\.(js|bin)"
                r"|model/(second|net|rt|ort|worker|books)-[0-9a-f]{10}\.(js|bin)|icons/(?:[a-z0-9-]+\.png|favicon\.svg)|pictures/[a-z0-9-]+-[0-9a-f]{10}\.(webp|avif|jpg|png)|narration/.+\.(m4a|aac|mp3|ogg|opus|json)"
                r"|fonts/(?:[a-z0-9-]+-[0-9a-f]{10}\.woff2|OFL-[a-z0-9-]+\.txt)")
for d, _, fs in os.walk(sys.argv[1]):
    for f in fs:
        rel = os.path.relpath(os.path.join(d, f), sys.argv[1]).replace(os.sep, "/")
        if not ok.fullmatch(rel): print(rel)
PY
)"
# (a file the app needs and this list lacks: add its pattern here, never a folder of tools, notes, tests, eval data or maps)
[ -z "$bad" ] || { echo "build_site.sh: files that are not the app's in $OUT:" >&2; echo "$bad" >&2; exit 3; }
if [ "$QISSA_MINIFY" = "1" ]; then for f in "$OUT"/app-*.js; do [ "$(head -c 3 "$f")" = '/*!' ] || { echo "build_site.sh: $f is not the minified code" >&2; exit 3; }; done; fi
echo "site: $OUT ($(find "$OUT" -type f | wc -l) files, $(du -sh "$OUT" | cut -f1))"
