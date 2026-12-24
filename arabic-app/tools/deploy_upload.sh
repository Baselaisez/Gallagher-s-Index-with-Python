#!/usr/bin/env bash
# deploy_upload.sh BUNDLE_DIR — upload a web bundle (tools/web_release.py) to the owner's host over SFTP or FTPS (v372-OPS).
# Run by .github/workflows/qissa-deploy.yml; runs the same from a terminal. Everything comes from the environment (the workflow
# fills it from repository secrets — never put these in a file or in chat):
#   DEPLOY_HOST, DEPLOY_PORT (default 22 for sftp, 21 for ftps), DEPLOY_USER, DEPLOY_PATH (the folder the domain serves, or for
#   the symlink switch the folder that holds releases/ and current), and DEPLOY_KEY (an SSH private key, sftp) or DEPLOY_PASSWORD
#   DEPLOY_KNOWN_HOSTS  optional: the host's `ssh-keyscan` line(s); without it the host key is taken on first use and printed
#   DEPLOY_PROTOCOL     sftp (default) | ftps (explicit TLS on 21; plain FTP is refused)
#   DEPLOY_SWITCH       ordered (default) | symlink
#     ordered  — for shared hosting (a fixed document root, no shell): the files go straight into DEPLOY_PATH in an order that keeps
#                the site whole at every moment: first the content-hashed files (app-<hash>.js, data/*-<hash>.js and their .br/.gz
#                — new names, nothing live is touched), then the rest, then the entry files (index.html, reader.html, the manifest,
#                .htaccess) and LAST sw.js — the stamp that tells browsers to update; finally the hashed files of older builds are
#                deleted — but not those of the build that was live until now (v375-WEB): a page opened a minute ago still fetches its
#                late code and its stories by the old names, and has no offline copy of them yet
#     symlink  — for a VPS with SSH: the bundle goes to DEPLOY_PATH/releases/<name>/, then DEPLOY_PATH/current is switched to it
#                in one atomic rename (the web server's root must be DEPLOY_PATH/current); DEPLOY_KEEP (default 3) releases kept
#   DEPLOY_DRY_RUN=1    connect and list, change nothing
set -euo pipefail
B="${1:?usage: deploy_upload.sh BUNDLE_DIR}"; B="$(cd "$B" && pwd)"
[ -f "$B/reader.html" ] && [ -f "$B/sw.js" ] || { echo "not a web bundle: $B"; exit 2; }
: "${DEPLOY_HOST:?DEPLOY_HOST is not set}" "${DEPLOY_USER:?DEPLOY_USER is not set}" "${DEPLOY_PATH:?DEPLOY_PATH is not set}"
# (v373) a secret pasted with a newline or spaces around it («21⏎») broke the URL and lftp retried until it gave up («cd: Fatal error:
# max-retries exceeded»): the host, port, user and path are trimmed (a password is taken as it is)
trim() { printf '%s' "$1" | tr -d '\r\n' | sed -e 's/^[[:space:]]*//' -e 's/[[:space:]]*$//'; }
DEPLOY_HOST="$(trim "$DEPLOY_HOST")"; DEPLOY_USER="$(trim "$DEPLOY_USER")"; DEPLOY_PATH="$(trim "$DEPLOY_PATH")"; DEPLOY_PORT="$(trim "${DEPLOY_PORT:-}")"
DEPLOY_HOST="${DEPLOY_HOST#ftp://}"; DEPLOY_HOST="${DEPLOY_HOST#ftps://}"; DEPLOY_HOST="${DEPLOY_HOST#sftp://}"; DEPLOY_HOST="${DEPLOY_HOST%/}"
STORED="${DEPLOY_STORED:-0}"   # (v375-WEB) 0 until the browser proof of the stored form is complete. 1: offer the host the Brotli 11 form (it goes up only when the probe comes back right); 0: never — the plain form, no probe
PROTO="${DEPLOY_PROTOCOL:-sftp}"; SWITCH="${DEPLOY_SWITCH:-ordered}"; KEEP="${DEPLOY_KEEP:-3}"
case "$PROTO" in sftp) PORT="${DEPLOY_PORT:-22}";; ftps) PORT="${DEPLOY_PORT:-21}";; *) echo "DEPLOY_PROTOCOL must be sftp or ftps"; exit 2;; esac
[ "$SWITCH" = ordered ] || [ "$SWITCH" = symlink ] || { echo "DEPLOY_SWITCH must be ordered or symlink"; exit 2; }
[ "$SWITCH" = ordered ] || [ "$PROTO" = sftp ] || { echo "the symlink switch needs SSH (sftp)"; exit 2; }
command -v lftp >/dev/null || { echo "lftp is needed (apt-get install lftp)"; exit 2; }
NAME="$(date -u +%Y%m%d-%H%M%S)-$(basename "$B")"   # the time first: the releases sort by name, oldest first
W="$(mktemp -d)"; trap 'rm -rf "$W"' EXIT; chmod 700 "$W"

# ---- the connection (the secrets go to files with mode 600 and to lftp's environment, never onto a command line)
SSH_OPTS="-o BatchMode=yes -o ConnectTimeout=30"
if [ "$PROTO" = sftp ]; then
  if [ -n "${DEPLOY_KNOWN_HOSTS:-}" ]; then printf '%s\n' "$DEPLOY_KNOWN_HOSTS" > "$W/known_hosts"
  else ssh-keyscan -p "$PORT" -T 20 "$DEPLOY_HOST" > "$W/known_hosts" 2>/dev/null || true
       echo "host key taken on first use (set DEPLOY_KNOWN_HOSTS to pin it):"; ssh-keygen -lf "$W/known_hosts" || true; fi
  SSH_OPTS="$SSH_OPTS -o StrictHostKeyChecking=yes -o UserKnownHostsFile=$W/known_hosts -p $PORT"
  if [ -n "${DEPLOY_KEY:-}" ]; then printf '%s\n' "$DEPLOY_KEY" > "$W/key"; chmod 600 "$W/key"; SSH_OPTS="$SSH_OPTS -i $W/key -o IdentitiesOnly=yes"
  elif [ -z "${DEPLOY_PASSWORD:-}" ]; then echo "set DEPLOY_KEY (preferred) or DEPLOY_PASSWORD"; exit 2; fi
fi
[ "$PROTO" = sftp ] || [ -n "${DEPLOY_PASSWORD:-}" ] || { echo "ftps needs DEPLOY_PASSWORD"; exit 2; }
export LFTP_PASSWORD="${DEPLOY_PASSWORD:-}"
lf() {   # run an lftp script on the host
  { echo "set cmd:fail-exit yes; set net:max-retries 3; set net:timeout 30; set xfer:clobber yes"
    if [ "$PROTO" = sftp ]; then echo "set sftp:auto-confirm no; set sftp:connect-program 'ssh -a -x $SSH_OPTS'"
         if [ -n "${DEPLOY_PASSWORD:-}" ] && [ -z "${DEPLOY_KEY:-}" ]; then echo "open --env-password -u $DEPLOY_USER sftp://$DEPLOY_HOST:$PORT"
         else echo "open -u $DEPLOY_USER, sftp://$DEPLOY_HOST:$PORT"; fi
    else echo "set ftp:ssl-force true; set ftp:ssl-protect-data true; set ssl:verify-certificate yes"
         # (v373) shared hosting: the FTP server's certificate names the SERVER (e.g. srvNN.host.com), not ftp.<domain>. Best: DEPLOY_HOST =
         # the name the certificate carries. Else pin THAT certificate: for ftps, DEPLOY_KNOWN_HOSTS may hold its SHA-1 fingerprint
         # (AA:BB:…, from the failed run's log) — only that certificate is accepted under another name; a renewed certificate needs a new pin.
         PIN="$(printf '%s' "${DEPLOY_KNOWN_HOSTS:-}" | tr -d '[:space:]' | tr 'a-f' 'A-F')"
         if [[ "$PIN" =~ ^([0-9A-F]{2}:){19,31}[0-9A-F]{2}$ ]]; then echo "set ssl:verify-certificate/$PIN no"; fi
         echo "open --env-password -u $DEPLOY_USER ftp://$DEPLOY_HOST:$PORT"; fi
    cat; } > "$W/script.lftp"
  if lftp -f "$W/script.lftp"; then return 0; fi
  echo "!! the connection or a command failed — the same script once more with lftp's own log (the password is never printed):" >&2
  { echo "debug 3"; cat "$W/script.lftp"; } > "$W/script.dbg.lftp"
  lftp -f "$W/script.dbg.lftp" 2>&1 | grep -viE 'pass|password' | tail -40 >&2 || true
  return 1
}
# a content-hashed file: app-<hash>.js, data/<letters><n>-<hash>.js or .bin (and the old .br / .gz copies)
HASHED_RE='^(app|[a-z]+[0-9]*)-[0-9a-f]{10}(\.b)?\.(js|bin)(\.br|\.gz)?$'
NAME_RE='(data/[a-z]+[0-9]*|app)-[0-9a-f]{10}(\.b)?\.(js|bin)'
hashed_names() { { grep -oE "$NAME_RE" "$1"; grep -oE "$NAME_RE" "$1" | sed 's/\.b\././'; } | sort -u; }   # those a page names, and the plain file behind each stored one (.b.)
SITE="${DEPLOY_SITE_URL:-https://${DEPLOY_USER##*@}}"   # where a browser finds it (the FTP user of this host is name@domain)
[[ "$SITE" =~ ^https?://[^/]+\. ]] || SITE=""

# ---- (v375-WEB) TWO FORMS. The plain form is the bundle itself: the host compresses the code, lightly. The stored form (the sibling folder BUNDLE.b,
# tools/stored_br.js) names Brotli-11 copies app-<h>.b.js / data/x-<h>.b.*, which need the host to send them as they are under ONE «Content-Encoding: br».
# On 22 Dec such a header did not arrive and visitors saw raw bytes; so the host is ASKED FIRST: a folder of its own with the same rule and two of the
# real files (one app-*, one data name), fetched as browsers do. Byte for byte, one header, the right type, and a client without Brotli gets the plain
# file — or the plain form goes up. Nothing the live page uses is touched.
FORM=plain; WHY=""
probe() {   # PATH_ON_HOST_OF_THE_SITE: sets WHY when in doubt
  local at="$1" d="probe375-$(od -An -N6 -tx1 /dev/urandom | tr -d ' \n')" c x p n ty bad=""
  [ "$STORED" = 1 ] || { WHY="the stored form is switched off (DEPLOY_STORED)"; return 1; }
  [ -d "$B.b/data" ] || { WHY="this bundle has no stored form beside it"; return 1; }
  [ -n "$SITE" ] || { WHY="the site's address is not known (DEPLOY_SITE_URL), so nothing can be fetched back"; return 1; }
  c="$(cd "$B.b" && ls app-*.b.js | head -1)"; x="$(cd "$B.b" && ls data/s*.b.bin data/p*.b.bin 2>/dev/null | head -1)"; [ -n "$c" ] && [ -n "$x" ] || { WHY="the stored form is not complete"; return 1; }
  mkdir -p "$W/$d/data"; cp "$B.b/probe.htaccess" "$W/$d/.htaccess"
  for n in "$c" "$x"; do p="${n/.b./.}"; cp "$B.b/$n" "$W/$d/$n"; cp "$B/$p" "$W/$d/$p"; done
  if ! printf 'mirror -R --no-perms "%s" "%s/%s"\n' "$W/$d" "$at" "$d" | lf; then WHY="the probe could not be uploaded"; return 1; fi
  for n in "$c" "$x"; do p="${n/.b./.}"; ty="octet-stream"; [[ "$n" == *.js ]] && ty="javascript"; [ -z "$bad" ] || break
    if ! curl -sS -m 90 -H 'Accept-Encoding: gzip, deflate, br, zstd' -D "$W/ph" -o "$W/pb" "$SITE/$d/$n"; then bad="$n could not be fetched"; break; fi
    tr -d '\r' < "$W/ph" | tr 'A-Z' 'a-z' > "$W/pl"
    if ! grep -qE '^http/[0-9.]+ 200' "$W/pl"; then bad="$n answered «$(head -1 "$W/pl")»"
    elif ! cmp -s "$W/pb" "$B.b/$n"; then bad="$n came back as other bytes ($(stat -c %s "$W/pb") for $(stat -c %s "$B.b/$n")): the host changed or packed it again"
    elif [ "$(grep -c '^content-encoding:' "$W/pl")" != 1 ] || ! grep -qE '^content-encoding: *br *$' "$W/pl"; then bad="$n carried «$(grep '^content-encoding:' "$W/pl" | tr '\n' ' ')» instead of one «content-encoding: br»"
    elif ! grep -qE "^content-type:.*$ty" "$W/pl"; then bad="$n carried «$(grep '^content-type:' "$W/pl")»"
    elif ! curl -sS -m 90 -H 'Accept-Encoding: gzip' -D "$W/ph" -o "$W/pb" "$SITE/$d/$n" || ! tr -d '\r' < "$W/ph" | tr 'A-Z' 'a-z' > "$W/pl"; then bad="$n could not be fetched without Brotli"
    else if grep -q '^content-encoding: *gzip' "$W/pl"; then gzip -dc "$W/pb" > "$W/pc" 2>/dev/null || true; else cp "$W/pb" "$W/pc"; fi
      if grep -q '^content-encoding: *br' "$W/pl" || ! cmp -s "$W/pc" "$B/$p"; then bad="a client without Brotli did not get the plain file for $n"; fi; fi
  done
  printf 'rm -r -f "%s/%s"\n' "$at" "$d" | lf || echo "(the probe folder $d could not be removed)"
  [ -z "$bad" ] || { WHY="$bad"; return 1; }; return 0; }
choose_form() { if probe "$1"; then FORM=stored; echo "== FORM: stored (Brotli 11) — the host gave the probe's two files back byte for byte under one «Content-Encoding: br»"
  else echo "== FORM: plain (the host compresses the code) — $WHY"; fi
  P="$B"; [ "$FORM" = plain ] || P="$B.b"; }   # where reader.html and index.html come from
HASHED_GLOBS="--include-glob app-*.js --include-glob app-*.js.br --include-glob app-*.js.gz --include-glob data/*-*.js --include-glob data/*-*.js.br --include-glob data/*-*.js.gz --include-glob data/*-*.bin"   # (*.js and *.bin take the .b. copies in too)
ENTRY_GLOBS="--exclude-glob index.html* --exclude-glob reader.html* --exclude-glob manifest.webmanifest* --exclude-glob .htaccess --exclude-glob sw.js*"
PAR="--parallel=4"; MEDIA="(webp|avif|jpg|png|m4a|aac|mp3|ogg|opus)"

echo "== $PROTO://$DEPLOY_USER@$DEPLOY_HOST:$PORT $DEPLOY_PATH ($SWITCH switch) — bundle $(basename "$B"): $(find "$B" -type f | wc -l) files, $(du -sh "$B" | cut -f1)"
if [ "${DEPLOY_DRY_RUN:-0}" = 1 ]; then printf 'cd "%s"\ncls -la\n' "$DEPLOY_PATH" | lf; echo "== dry run: nothing changed"; exit 0; fi

if [ "$SWITCH" = symlink ]; then
  R="$DEPLOY_PATH/releases/$NAME"
  if ssh $SSH_OPTS "$DEPLOY_USER@$DEPLOY_HOST" test -d "$DEPLOY_PATH/current"; then choose_form "$DEPLOY_PATH/current"; else FORM=plain; P="$B"; echo "== FORM: plain — a first upload: there is no live folder to ask the host in"; fi
  # the live release copied on the server first, so the upload sends only what changed; --delete makes the copy exact
  ssh $SSH_OPTS "$DEPLOY_USER@$DEPLOY_HOST" bash -s -- "$DEPLOY_PATH" "$NAME" <<'COPY'
set -e; mkdir -p "$1/releases/$2"; if [ -d "$1/current/" ]; then cp -a "$1/current/." "$1/releases/$2/"; fi
COPY
  printf 'mirror -R %s --no-perms --delete "%s" "%s"\n' "$PAR" "$B" "$R" | lf
  if [ "$FORM" = stored ]; then printf 'mirror -R %s --no-perms --exclude-glob probe.htaccess "%s" "%s"\n' "$PAR" "$B.b" "$R" | lf; fi
  # (v375-WEB) the hashed files the page live until now names stay reachable in the new release (never those of a build before it)
  ssh $SSH_OPTS "$DEPLOY_USER@$DEPLOY_HOST" bash -s -- "$DEPLOY_PATH" "$NAME" <<'KEEP'
set -e; cd "$1"; if [ -f current/reader.html ]; then
  { grep -oE '(data/[a-z]+[0-9]*|app)-[0-9a-f]{10}(\.b)?\.(js|bin)' current/reader.html; grep -oE '(data/[a-z]+[0-9]*|app)-[0-9a-f]{10}\.b\.(js|bin)' current/reader.html | sed 's/\.b\././'; } | sort -u | while IFS= read -r f; do
    if [ -f "current/$f" ] && [ ! -e "releases/$2/$f" ]; then cp -p "current/$f" "releases/$2/$f"; fi; done; fi
KEEP
  # one atomic step: a new link, renamed over the old one (mv -T is rename(2))
  ssh $SSH_OPTS "$DEPLOY_USER@$DEPLOY_HOST" bash -s -- "$DEPLOY_PATH" "$NAME" "$KEEP" <<'SWITCH'
set -e; cd "$1"
ln -sfn "releases/$2" current.new && mv -Tf current.new current && readlink current
# the oldest go, by name (the time is first in it; cp -a carried the old mtime), never the live one
ls -1d releases/*/ | sed 's#/$##' | sort | grep -vxF "releases/$2" | head -n -$(($3 - 1)) | xargs -r rm -rf
SWITCH
  echo "== live: $DEPLOY_PATH/current -> releases/$NAME"
else
  # 0. (v375-WEB) which hashed files does the page that is live NOW name? They stay through this upload; those of the builds before it go.
  # KEEP_ALL: the live page could not be read, or it is this very build (the same bundle again) — then nothing is deleted this time.
  KEEP_ALL=0; : > "$W/live.txt"
  printf 'cls -1 "%s/"\n' "$DEPLOY_PATH" | lf > "$W/root0.txt" || KEEP_ALL=1
  if grep -qE '(^|/)reader\.html$' "$W/root0.txt"; then
    if printf 'get "%s/reader.html" -o "%s"\n' "$DEPLOY_PATH" "$W/live.html" | lf && [ -s "$W/live.html" ]; then hashed_names "$W/live.html" > "$W/live.txt"; [ -s "$W/live.txt" ] || KEEP_ALL=1
    else KEEP_ALL=1; fi; fi
  choose_form "$DEPLOY_PATH"
  hashed_names "$P/reader.html" > "$W/new.txt"
  # 0b. (v491-SPD) AN UPDATE SENDS WHAT CHANGED: the live build's files are read back and compared with this one's (tools/delta.js), which puts delta/ into
  # the bundle and their list into its sw.js. A bundle that has its deltas already (web_release.py --prev) keeps them, unless they are from another build.
  # Nothing here can stop a deploy: without deltas a browser fetches the whole files, as it always did.
  if [ "$KEEP_ALL" = 0 ] && [ -s "$W/live.txt" ] && [ "${DEPLOY_DELTA:-1}" = 1 ] && command -v node >/dev/null; then
    mkdir -p "$W/prev/data"; cp "$W/live.html" "$W/prev/reader.html"
    { echo "set cmd:fail-exit no"; grep -vE '\.b\.|^data/o[0-9]' "$W/live.txt" | while IFS= read -r f; do printf 'get "%s/%s" -o "%s/prev/%s"\n' "$DEPLOY_PATH" "$f" "$W" "$f"; done; echo "set cmd:fail-exit yes"; } > "$W/prev.lftp"
    lf < "$W/prev.lftp" >/dev/null 2>&1 || true
    if D="$(node "$(dirname "${BASH_SOURCE[0]}")/delta.js" "$W/prev" "$B" 2>"$W/delta.err")"; then echo "== deltas: $D"
    else echo "== deltas: none ($(tail -c 300 "$W/delta.err" | tr '\n' ' ')); updates fetch whole files"; fi; rm -rf "$W/prev"; fi
  if [ -s "$W/live.txt" ] && cmp -s "$W/live.txt" "$W/new.txt"; then KEEP_ALL=1; fi
  printf 'mkdir -p -f "%s/data"\n' "$DEPLOY_PATH" > "$W/a.lftp"
  # 1. the content-hashed files (new names; nothing live changes)
  printf 'mirror -R %s --no-perms %s "%s" "%s"\n' "$PAR" "$HASHED_GLOBS" "$B" "$DEPLOY_PATH" >> "$W/a.lftp"
  [ "$FORM" = plain ] || printf 'mirror -R %s --no-perms %s "%s" "%s"\n' "$PAR" "$HASHED_GLOBS" "$P" "$DEPLOY_PATH" >> "$W/a.lftp"
  # 1b. (v375-WEB) pictures and recordings named by their content (NAME-<10 hex>.webp|avif|jpg|png|m4a…): a runner's checkout gives every file the time
  # of the run, so a mirror by time would send them all again with every deploy; the name says what is in them, so the same name and size stay
  for d in pictures narration; do [ -d "$B/$d" ] && [ -n "$(find "$B/$d" -type f -regextype posix-extended -regex ".*-[0-9a-f]{10}\.$MEDIA" | head -1)" ] || continue
    printf 'mirror -R %s --no-perms --no-empty-dirs --ignore-time --include "-[0-9a-f]{10}\\.%s$" "%s" "%s"\n' "$PAR" "$MEDIA" "$B/$d" "$DEPLOY_PATH/$d" >> "$W/a.lftp"; done
  # 1c. (v377-ML) model/: named by content too (30 MB) — sent when they are new, before the code that names them; an older one stays
  if [ -d "$B/delta" ]; then printf 'mirror -R %s --no-perms --ignore-time "%s" "%s"\n' "$PAR" "$B/delta" "$DEPLOY_PATH/delta" >> "$W/a.lftp"; fi
  if [ -d "$B/model" ]; then printf 'mirror -R %s --no-perms --ignore-time "%s" "%s"\n' "$PAR" "$B/model" "$DEPLOY_PATH/model" >> "$W/a.lftp"; fi
  # 2. everything else but the entry files (icons, the privacy page, narration)
  printf 'mirror -R %s --no-perms %s "%s" "%s"\n' "$PAR" "$ENTRY_GLOBS --exclude-glob app-*.js* --exclude-glob data/ --exclude-glob model/ --exclude-glob delta/ --exclude \"-[0-9a-f]{10}\\.$MEDIA\$\"" "$B" "$DEPLOY_PATH" >> "$W/a.lftp"
  # 3. the entry files, sw.js last of all
  for f in .htaccess manifest.webmanifest manifest.webmanifest.br manifest.webmanifest.gz reader.html.br reader.html.gz reader.html index.html.br index.html.gz index.html sw.js.br sw.js.gz sw.js; do
    s="$B"; case "$f" in reader.html|index.html) s="$P";; esac
    [ -f "$s/$f" ] && printf 'put "%s" -o "%s/%s"\n' "$s/$f" "$DEPLOY_PATH" "$f" >> "$W/a.lftp"; done
  [ "${DEPLOY_SHOW_PLAN:-0}" = 1 ] && sed "s#$B#<bundle>#g" "$W/a.lftp"
  lf < "$W/a.lftp"
  # 4. the hashed files named neither by this build nor by the one that was live until now (step 0), and the old precompressed copies
  if [ "$KEEP_ALL" = 1 ]; then echo "== older builds' files: none removed (the live page is this build, or could not be read)"
  else
    printf 'cls -1 "%s/"\n' "$DEPLOY_PATH" | lf > "$W/root.txt"; printf 'cls -1 "%s/data/"\n' "$DEPLOY_PATH" | lf > "$W/data.txt"
    : > "$W/del.lftp"
    gone() {   # NAME relative to the site: a hashed file of an older build?
      [[ "${1#data/}" =~ $HASHED_RE ]] && [ ! -f "$B/$1" ] && [ ! -f "$P/$1" ] && ! grep -qxF "$1" "$W/live.txt" && echo "rm \"$DEPLOY_PATH/$1\"" >> "$W/del.lftp"; return 0; }
    while IFS= read -r f; do f="${f%/}"; f="${f##*/}"; case "$f" in app-*) gone "$f";; esac
      [[ "$f" =~ ^((reader|index|privacy)\.html\.(br|gz)|(sw\.js|manifest\.webmanifest)\.(br|gz))$ ]] && [ ! -f "$B/$f" ] && echo "rm \"$DEPLOY_PATH/$f\"" >> "$W/del.lftp"; done < "$W/root.txt"
    while IFS= read -r f; do f="${f%/}"; gone "data/${f##*/}"; done < "$W/data.txt"
    # (v491-SPD) a delta is of use to one build's worker only, the one that is live now
    if grep -qE '(^|/)delta/?$' "$W/root.txt"; then printf 'cls -1 "%s/delta/"\n' "$DEPLOY_PATH" | lf > "$W/deltas.txt" || : > "$W/deltas.txt"
      while IFS= read -r f; do f="${f##*/}"; [[ "$f" =~ ^[0-9a-f]{10}-[0-9a-f]{10}\.bin$ ]] && [ ! -f "$B/delta/$f" ] && echo "rm \"$DEPLOY_PATH/delta/$f\"" >> "$W/del.lftp"; done < "$W/deltas.txt"; fi
    echo "== kept from the build live until now: $(comm -23 "$W/live.txt" "$W/new.txt" | wc -l) file(s)"
  fi
  if [ -s "$W/del.lftp" ]; then echo "== removing $(wc -l < "$W/del.lftp") file(s) of older builds"; lf < "$W/del.lftp"; fi
  echo "== live: $DEPLOY_PATH (sw.js stamp $(grep -o "qissa-v[0-9]*" "$B/sw.js" | head -1))"
  # 5. what a BROWSER gets (2026-12-22: the first launch answered 200 with the right type, and the body was raw Brotli bytes): the pages and the
  # code are asked for as a browser asks, and the decoded body must be the file that was sent
  # (v375-WEB) with the stored form up, a doubt here takes it back at once: the plain page and entrance page go over the stored ones (their files are there)
  look() { local f s r h BADS=0
    for f in index.html reader.html "$(grep -oE 'app-[0-9a-f]{10}(\.b)?\.js' "$P/reader.html" | head -1)" "$(grep -oE 'data/[sgp][0-9]+-[0-9a-f]{10}(\.b)?\.(js|bin)' "$P/reader.html" | head -1)"; do
      [ -n "$f" ] || continue; s="$P/$f"; [ -f "$s" ] || s="$B/$f"
      h="$(curl -sS -m 90 -H 'Accept-Encoding: br, gzip, deflate' -D - -o "$W/raw" "$SITE/$f" | tr -d '\r' | grep -iE '^(HTTP/|server:|content-type:|content-encoding:|vary:|cache-control:)' | tr '\n' ' ')"
      if [[ "$f" == *.b.* ]]; then cp "$W/raw" "$W/body" 2>/dev/null || true; [ "$(printf '%s' "$h" | grep -oiE 'content-encoding: *br( |$)' | wc -l)" = 1 ] || : > "$W/body"
      else curl -sS -m 90 --compressed -o "$W/body" "$SITE/$f" || true; fi
      if cmp -s "$W/body" "$s"; then r="the file as sent"; else r="NOT THE FILE AS SENT"; BADS=1; fi
      echo "browser: $f — $r; on the wire $(stat -c %s "$W/raw" 2>/dev/null || echo 0) of $(stat -c %s "$s") bytes; $h"; done; return $BADS; }
  if [ -n "$SITE" ]; then
    if ! look; then
      if [ "$FORM" = stored ]; then P="$B"; FORM=plain; printf 'put "%s" -o "%s/reader.html"\nput "%s" -o "%s/index.html"\n' "$B/reader.html" "$DEPLOY_PATH" "$B/index.html" "$DEPLOY_PATH" | lf
        echo "== FORM: plain — the stored form was up, but the lines above are not the files as they were sent; the plain page is in its place"; look && exit 0; fi
      echo "::error::the site is uploaded but a browser does not get the files as they were sent (the lines above)"; exit 1; fi
  fi
fi
