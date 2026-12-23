#!/usr/bin/env bash
# deploy_test.sh — tools/deploy_upload.sh against a real SFTP server on this machine (a throwaway sshd on 127.0.0.1, its own keys, a temporary
# folder; nothing leaves the machine). Needs lftp and openssh-server. (v375-WEB) What it proves: the files of the build that was live until now
# stay through an upload, those of the build before it go, the same bundle twice removes nothing, a first upload into an empty folder works;
# for both switches (ordered, symlink).
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"; T="$(mktemp -d)"; PORT="${DEPLOY_TEST_PORT:-2291}"; PID=""
trap '[ -n "$PID" ] && kill "$PID" 2>/dev/null; rm -rf "$T"' EXIT
command -v lftp >/dev/null && command -v sshd >/dev/null || { echo "SKIP: lftp and sshd are needed"; exit 0; }
chmod 700 "$T"; ssh-keygen -q -t ed25519 -N "" -f "$T/host"; ssh-keygen -q -t ed25519 -N "" -f "$T/id"; cp "$T/id.pub" "$T/auth"; chmod 600 "$T/auth"; mkdir -p /run/sshd
cat > "$T/sshd.conf" <<CONF
Port $PORT
ListenAddress 127.0.0.1
HostKey $T/host
AuthorizedKeysFile $T/auth
PasswordAuthentication no
StrictModes no
PidFile $T/pid
Subsystem sftp internal-sftp
CONF
"$(command -v sshd)" -D -f "$T/sshd.conf" -E "$T/sshd.log" & PID=$!; sleep 0.7
FAIL=0; ok() { if eval "$2"; then echo "PASS $1"; else echo "FAIL $1"; FAIL=1; fi; }
bundle() {   # NAME APPHASHES DATAHASHES
  local d="$T/$1" n; mkdir -p "$d/data" "$d/icons"; : > "$d/names"
  for n in $2; do echo "code $n" > "$d/app-$n.js"; echo "\"app-$n.js\"" >> "$d/names"; done
  for n in $3; do echo "data $n" > "$d/data/$n"; echo "\"data/$n\"" >> "$d/names"; done
  { echo "<!doctype html>"; cat "$d/names"; } > "$d/reader.html"; rm "$d/names"; echo "<p>$1" > "$d/index.html"; echo "const CACHE = 'qissa-$1';" > "$d/sw.js"; echo "{}" > "$d/manifest.webmanifest"; echo "# $1" > "$d/.htaccess"; echo p > "$d/privacy.html"; echo i > "$d/icons/i.png"
  find "$d" -type f -exec touch -d "2026-01-0${1#v} 10:00" {} +; }   # (each build its own time, as real builds have: mirror compares size and time)
bundle v1 "1111111111 aaaaaaaaaa" "d1-1111111111.js b1-1111111111.js b2-cccccccccc.js"
bundle v2 "2222222222 aaaaaaaaaa" "d1-2222222222.js p1-2222222222.bin b2-cccccccccc.js"
bundle v3 "3333333333" "d1-3333333333.js p1-3333333333.bin"
up() { DEPLOY_HOST=127.0.0.1 DEPLOY_PORT=$PORT DEPLOY_USER="$(id -un)" DEPLOY_PATH="$T/$2" DEPLOY_KEY="$(cat "$T/id")" DEPLOY_KNOWN_HOSTS="[127.0.0.1]:$PORT $(cut -d' ' -f1,2 "$T/host.pub")" DEPLOY_SWITCH="$3" DEPLOY_SITE_URL=none bash "$HERE/deploy_upload.sh" "$T/$1" > "$T/out" 2>&1 || { echo "FAIL upload $1 ($3)"; tail -20 "$T/out"; FAIL=1; }; }
has() { [ -f "$T/$1" ]; }
mkdir -p "$T/web" "$T/vps"
up v1 web ordered; ok "ordered: a first upload into an empty folder" 'has web/reader.html && has web/app-1111111111.js && has web/data/b1-1111111111.js && has web/.htaccess'
touch "$T/web/reader.html.br" "$T/web/data/keepme.txt"
up v2 web ordered; ok "ordered: the second build is up, the first one's code and stories are still there" 'has web/app-2222222222.js && has web/data/p1-2222222222.bin && has web/app-1111111111.js && has web/data/b1-1111111111.js && has web/data/d1-1111111111.js && grep -q qissa-v2 "$T/web/sw.js"'
ok "ordered: a stale precompressed page is gone, a file that is not ours stays" '! has web/reader.html.br && has web/data/keepme.txt'
up v2 web ordered; ok "ordered: the same bundle again removes nothing" 'has web/app-1111111111.js && has web/data/b1-1111111111.js'
up v3 web ordered; ok "ordered: the third build: the second one's files stay, the first one's are gone" 'has web/app-3333333333.js && has web/app-2222222222.js && has web/app-aaaaaaaaaa.js && has web/data/p1-2222222222.bin && has web/data/b2-cccccccccc.js && ! has web/app-1111111111.js && ! has web/data/b1-1111111111.js && ! has web/data/d1-1111111111.js'
up v1 vps symlink; up v2 vps symlink; ok "symlink: the second release serves the first one's files too" 'has vps/current/app-2222222222.js && has vps/current/app-1111111111.js && has vps/current/data/b1-1111111111.js && grep -q qissa-v2 "$T/vps/current/sw.js"'
up v3 vps symlink; ok "symlink: the third release keeps the second one's, not the first one's" 'has vps/current/data/p1-3333333333.bin && has vps/current/data/p1-2222222222.bin && ! has vps/current/app-1111111111.js'
[ "$FAIL" = 0 ] && echo "deploy_test: all passed"; exit "$FAIL"
