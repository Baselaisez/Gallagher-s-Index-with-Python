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
HASHED_RE='^(app|[a-z]+[0-9]*)-[0-9a-f]{10}\.(js|bin)(\.br|\.gz)?$'
hashed_names() { grep -oE '(data/[a-z]+[0-9]*|app)-[0-9a-f]{10}\.(js|bin)' "$1" | sort -u; }   # those a page names
HASHED_GLOBS="--include-glob app-*.js --include-glob app-*.js.br --include-glob app-*.js.gz --include-glob data/*-*.js --include-glob data/*-*.js.br --include-glob data/*-*.js.gz --include-glob data/*-*.bin"
ENTRY_GLOBS="--exclude-glob index.html* --exclude-glob reader.html* --exclude-glob manifest.webmanifest* --exclude-glob .htaccess --exclude-glob sw.js*"
PAR="--parallel=4"

echo "== $PROTO://$DEPLOY_USER@$DEPLOY_HOST:$PORT $DEPLOY_PATH ($SWITCH switch) — bundle $(basename "$B"): $(find "$B" -type f | wc -l) files, $(du -sh "$B" | cut -f1)"
if [ "${DEPLOY_DRY_RUN:-0}" = 1 ]; then printf 'cd "%s"\ncls -la\n' "$DEPLOY_PATH" | lf; echo "== dry run: nothing changed"; exit 0; fi

if [ "$SWITCH" = symlink ]; then
  R="$DEPLOY_PATH/releases/$NAME"; hashed_names "$B/reader.html" > "$W/new.txt"
  # the live release copied on the server first, so the upload sends only what changed; --delete makes the copy exact
  ssh $SSH_OPTS "$DEPLOY_USER@$DEPLOY_HOST" bash -s -- "$DEPLOY_PATH" "$NAME" <<'COPY'
set -e; mkdir -p "$1/releases/$2"; if [ -d "$1/current/" ]; then cp -a "$1/current/." "$1/releases/$2/"; fi
COPY
  printf 'mirror -R %s --no-perms --delete "%s" "%s"\n' "$PAR" "$B" "$R" | lf
  # (v375-WEB) the hashed files the page live until now names stay reachable in the new release (never those of a build before it)
  ssh $SSH_OPTS "$DEPLOY_USER@$DEPLOY_HOST" bash -s -- "$DEPLOY_PATH" "$NAME" <<'KEEP'
set -e; cd "$1"; if [ -f current/reader.html ]; then
  grep -oE '(data/[a-z]+[0-9]*|app)-[0-9a-f]{10}\.(js|bin)' current/reader.html | sort -u | while IFS= read -r f; do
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
  hashed_names "$B/reader.html" > "$W/new.txt"
  if [ -s "$W/live.txt" ] && cmp -s "$W/live.txt" "$W/new.txt"; then KEEP_ALL=1; fi
  printf 'mkdir -p -f "%s/data"\n' "$DEPLOY_PATH" > "$W/a.lftp"
  # 1. the content-hashed files (new names; nothing live changes)
  printf 'mirror -R %s --no-perms %s "%s" "%s"\n' "$PAR" "$HASHED_GLOBS" "$B" "$DEPLOY_PATH" >> "$W/a.lftp"
  # 2. everything else but the entry files (icons, the privacy page, narration)
  printf 'mirror -R %s --no-perms %s "%s" "%s"\n' "$PAR" "$ENTRY_GLOBS --exclude-glob app-*.js* --exclude-glob data/" "$B" "$DEPLOY_PATH" >> "$W/a.lftp"
  # 3. the entry files, sw.js last of all
  for f in .htaccess manifest.webmanifest manifest.webmanifest.br manifest.webmanifest.gz reader.html.br reader.html.gz reader.html index.html.br index.html.gz index.html sw.js.br sw.js.gz sw.js; do
    [ -f "$B/$f" ] && printf 'put "%s" -o "%s/%s"\n' "$B/$f" "$DEPLOY_PATH" "$f" >> "$W/a.lftp"; done
  [ "${DEPLOY_SHOW_PLAN:-0}" = 1 ] && sed "s#$B#<bundle>#g" "$W/a.lftp"
  lf < "$W/a.lftp"
  # 4. the hashed files named neither by this build nor by the one that was live until now (step 0), and the old precompressed copies
  if [ "$KEEP_ALL" = 1 ]; then echo "== older builds' files: none removed (the live page is this build, or could not be read)"
  else
    printf 'cls -1 "%s/"\n' "$DEPLOY_PATH" | lf > "$W/root.txt"; printf 'cls -1 "%s/data/"\n' "$DEPLOY_PATH" | lf > "$W/data.txt"
    : > "$W/del.lftp"
    gone() {   # NAME relative to the site: a hashed file of an older build?
      [[ "${1#data/}" =~ $HASHED_RE ]] && [ ! -f "$B/$1" ] && ! grep -qxF "$1" "$W/live.txt" && echo "rm \"$DEPLOY_PATH/$1\"" >> "$W/del.lftp"; return 0; }
    while IFS= read -r f; do f="${f%/}"; f="${f##*/}"; case "$f" in app-*) gone "$f";; esac
      [[ "$f" =~ ^((reader|index|privacy)\.html\.(br|gz)|(sw\.js|manifest\.webmanifest)\.(br|gz))$ ]] && [ ! -f "$B/$f" ] && echo "rm \"$DEPLOY_PATH/$f\"" >> "$W/del.lftp"; done < "$W/root.txt"
    while IFS= read -r f; do f="${f%/}"; gone "data/${f##*/}"; done < "$W/data.txt"
    echo "== kept from the build live until now: $(comm -23 "$W/live.txt" "$W/new.txt" | wc -l) file(s)"
  fi
  if [ -s "$W/del.lftp" ]; then echo "== removing $(wc -l < "$W/del.lftp") file(s) of older builds"; lf < "$W/del.lftp"; fi
  echo "== live: $DEPLOY_PATH (sw.js stamp $(grep -o "qissa-v[0-9]*" "$B/sw.js" | head -1))"
  # 5. what a BROWSER gets (2026-12-22: the first launch answered 200 with the right type, and the body was raw Brotli bytes): the pages and the
  # code are asked for as a browser asks, and the decoded body must be the file that was sent
  SITE="${DEPLOY_SITE_URL:-https://${DEPLOY_USER##*@}}"
  if [[ "$SITE" =~ ^https?://[^/]+\. ]]; then BADS=0
    for f in index.html reader.html "$(basename "$(ls "$B"/app-*.js | head -1)")"; do
      h="$(curl -sS -m 90 -H 'Accept-Encoding: br, gzip, deflate' -D - -o "$W/raw" "$SITE/$f" | tr -d '\r' | grep -iE '^(HTTP/|server:|content-type:|content-encoding:|vary:|cache-control:)' | tr '\n' ' ')" || true
      curl -sS -m 90 --compressed -o "$W/body" "$SITE/$f" || true
      if cmp -s "$W/body" "$B/$f"; then r="the file as sent"; else r="NOT THE FILE AS SENT"; BADS=1; fi
      echo "browser: $f — $r; on the wire $(stat -c %s "$W/raw" 2>/dev/null || echo 0) of $(stat -c %s "$B/$f") bytes; $h"; done
    [ "$BADS" = 0 ] || { echo "::error::the site is uploaded but a browser does not get the files as they were sent (the lines above)"; exit 1; }
  fi
fi
