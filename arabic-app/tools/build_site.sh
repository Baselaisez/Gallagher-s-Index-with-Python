#!/usr/bin/env bash
# build_site.sh OUTDIR [--app-voice] — the hosted copy of the reader, exactly as it is published: the split page + its code and data
# files (tools/pubsplit.py), the PWA shell (manifest, sw.js, icons), the privacy page, recorded narration, and the entrance page as
# index.html. ONE definition, used by the GitHub Pages workflow (.github/workflows/qissa-pages.yml), the owner's-host deploy
# workflow (qissa-deploy.yml) and tools/web_release.py — so the three can never publish different sites (v372-OPS).
#   --app-voice   keep the app's own generated voice (narration/*/app, narration/app-voice.json); without it they are removed, as the
#                 Pages workflow does when its app_voice input is not 'true' (the voice is rendered at deploy time, never in git)
# Run from anywhere; OUTDIR is created (it must not exist or must be empty).
set -euo pipefail
OUT="${1:?usage: build_site.sh OUTDIR [--app-voice]}"; VOICE="${2:-}"
APP="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"
[ -z "$(ls -A "$OUT")" ] || { echo "build_site.sh: $OUT is not empty"; exit 2; }
cd "$APP"
python3 tools/pubsplit.py prototype/reader.html "$OUT" >/dev/null
cp prototype/manifest.webmanifest prototype/sw.js prototype/privacy.html "$OUT/"
cp -r prototype/icons "$OUT/icons"
# (v349) recorded narration (narration/<story>/audio/): plain files beside the page, fetched only on a story's first listen
if [ -d prototype/narration ]; then cp -r prototype/narration "$OUT/narration"; fi
# the front door is the entrance page (it warms the offline cache); without it, the app itself
if [ -f prototype/welcome.html ]; then cp prototype/welcome.html "$OUT/index.html"; else cp "$OUT/reader.html" "$OUT/index.html"; fi
if [ "$VOICE" != "--app-voice" ]; then rm -rf "$OUT"/narration/*/app "$OUT/narration/app-voice.json"; fi
echo "site: $OUT ($(find "$OUT" -type f | wc -l) files, $(du -sh "$OUT" | cut -f1))"
