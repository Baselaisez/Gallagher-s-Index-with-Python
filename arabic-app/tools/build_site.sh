#!/usr/bin/env bash
# build_site.sh OUTDIR [--app-voice] — the hosted copy of the reader, exactly as it is published: the split page + its code and data
# files (tools/pubsplit.py), the PWA shell (manifest, sw.js, icons), the privacy page, recorded narration, and the entrance page as
# index.html. ONE definition, used by the GitHub Pages workflow (.github/workflows/qissa-pages.yml), the owner's-host deploy
# workflow (qissa-deploy.yml) and tools/web_release.py — so the three can never publish different sites (v372-OPS).
#   --app-voice   keep the app's own generated voice (narration/*/app, narration/app-voice.json); without it they are removed, as the
#                 Pages workflow does when its app_voice input is not 'true' (the voice is rendered at deploy time, never in git)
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
export QISSA_MINIFY="${QISSA_MINIFY:-1}"
python3 tools/pubsplit.py prototype/reader.html "$OUT" >/dev/null
cp prototype/manifest.webmanifest prototype/sw.js prototype/privacy.html "$OUT/"
cp -r prototype/icons "$OUT/icons"
# (v349) recorded narration (narration/<story>/audio/): plain files beside the page, fetched only on a story's first listen
if [ -d prototype/narration ]; then cp -r prototype/narration "$OUT/narration"; fi
# the front door is the entrance page (it warms the offline cache); without it, the app itself
if [ -f prototype/welcome.html ]; then cp prototype/welcome.html "$OUT/index.html"; else cp "$OUT/reader.html" "$OUT/index.html"; fi
if [ "$VOICE" != "--app-voice" ]; then rm -rf "$OUT"/narration/*/app "$OUT/narration/app-voice.json"; fi
# (v372-SEC) only the app: no source map, no dev file (tools, research, tests, eval data, notes) — the site is listed and checked here
find "$OUT" -depth -type d -empty -delete; mkdir -p "$OUT"
bad="$(cd "$OUT" && find . -type f ! -regex '\./\(index\|reader\|privacy\)\.html' ! -regex '\./\(sw\.js\|manifest\.webmanifest\)' \
  ! -regex '\./app-[0-9a-f]\{10\}\.js' ! -regex '\./app\.js' ! -regex '\./data/[a-z][0-9]*-[0-9a-f]\{10\}\.js' ! -regex '\./icons/[a-z0-9-]*\.png' \
  ! -regex '\./narration/.*\.\(m4a\|aac\|mp3\|ogg\|opus\|json\)' | head -20)"
[ -z "$bad" ] || { echo "build_site.sh: files that are not the app's in $OUT:"; echo "$bad"; exit 3; }
if [ "$QISSA_MINIFY" = "1" ]; then head -c 3 "$OUT"/app-*.js | grep -q '/\*!' || { echo "build_site.sh: app-*.js is not the minified code"; exit 3; }; fi
echo "site: $OUT ($(find "$OUT" -type f | wc -l) files, $(du -sh "$OUT" | cut -f1))"
