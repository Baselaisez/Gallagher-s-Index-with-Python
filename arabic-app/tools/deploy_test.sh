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
mkdir -p "$T/v3/pictures" "$T/v3/narration/s1/a" "$T/v3/model"; echo net > "$T/v3/model/net-0123456789.bin"; echo one > "$T/v3/pictures/cat-0123456789.webp"; echo two > "$T/v3/narration/s1/a/ch1-abcdef0123.m4a"; echo '{}' > "$T/v3/narration/s1/index.json"; up v3 web ordered
in1="$(stat -c %i.%Y "$T/web/pictures/cat-0123456789.webp" "$T/web/narration/s1/a/ch1-abcdef0123.m4a" "$T/web/model/net-0123456789.bin" | tr '\n' ' ')"; sleep 1.1; find "$T/v3" -type f -exec touch {} +; echo '{"n":2}' > "$T/v3/narration/s1/index.json"; echo new > "$T/v3/pictures/dog-9876543210.webp"; printf half > "$T/web/narration/s1/a/ch1-abcdef0123.m4a.tmp"; mv "$T/web/narration/s1/a/ch1-abcdef0123.m4a.tmp" "$T/web/narration/s1/a/ch2-abcdef0124.m4a"; echo whole > "$T/v3/narration/s1/a/ch2-abcdef0124.m4a"; up v3 web ordered
in2="$(stat -c %i.%Y "$T/web/pictures/cat-0123456789.webp" "$T/web/narration/s1/a/ch1-abcdef0123.m4a" "$T/web/model/net-0123456789.bin" | tr '\n' ' ')"
ok "ordered: pictures, recordings and model files named by content are not sent again; new ones, a half-sent one and their lists are" '[ "$in1" = "$in2" ] && has web/pictures/dog-9876543210.webp && grep -q whole "$T/web/narration/s1/a/ch2-abcdef0124.m4a" && grep -q "\"n\":2" "$T/web/narration/s1/index.json"'
# a corrected recording has another name: it goes up, the list names it, the old one stays for a page opened before, and no list goes up before what it names
rm "$T/v3/narration/s1/a/ch1-abcdef0123.m4a"; echo better > "$T/v3/narration/s1/a/ch1-abcdef0999.m4a"; echo '{"n":3,"file":"ch1-abcdef0999.m4a"}' > "$T/v3/narration/s1/index.json"; DEPLOY_SHOW_PLAN=1 up v3 web ordered
ok "ordered: a corrected recording takes the old one's place in the list, the old file stays, recordings go before their lists" 'grep -q better "$T/web/narration/s1/a/ch1-abcdef0999.m4a" && has web/narration/s1/a/ch1-abcdef0123.m4a && grep -q ch1-abcdef0999 "$T/web/narration/s1/index.json" && [ "$(grep -n "ignore-time.*narration" "$T/out" | head -1 | cut -d: -f1)" -lt "$(grep -n "exclude-glob data/" "$T/out" | head -1 | cut -d: -f1)" ]'
rm -r "$T/v3/pictures" "$T/v3/narration" "$T/v3/model"
up v1 vps symlink; up v2 vps symlink; ok "symlink: the second release serves the first one's files too" 'has vps/current/app-2222222222.js && has vps/current/app-1111111111.js && has vps/current/data/b1-1111111111.js && grep -q qissa-v2 "$T/vps/current/sw.js"'
up v3 vps symlink; ok "symlink: the third release keeps the second one's, not the first one's" 'has vps/current/data/p1-3333333333.bin && has vps/current/data/p1-2222222222.bin && ! has vps/current/app-1111111111.js'

# ---- (v375-WEB) the two forms: the real rules (web_release.py) and stored copies (stored_br.js) of a small bundle, a real Apache behind them, and
# hosts that do not do what the rule asks
if command -v apache2 >/dev/null && command -v node >/dev/null; then M=/usr/lib/apache2/modules; HP=$((PORT + 1)); AP=""
  mini() {   # NAME WORDS [TAIL: a word put in a few places]: a bundle with a code file, a core slice and a pack, its rules and its stored form
    node - "$T/$1" "$2" "$HERE/../prototype/sw.js" "${3:-}" <<'JS'
const fs=require('fs'),z=require('zlib'),c=require('crypto'),[d,w,swsrc,tail='']=process.argv.slice(2),h=b=>c.createHash('sha256').update(b).digest('hex').slice(0,10);fs.mkdirSync(d+'/data',{recursive:true});
const js='/*! code */\n'+Array.from({length:4000},(_,i)=>`var a${i}="${w} ${i*7919%9973}${i%900==5?tail:''}";`).join('\n')+'\n',core='const STORIES = ['+Array.from({length:900},(_,i)=>`"${w}${i}"`)+'];\n',pk='Q375\u0002'+Array.from({length:9000},(_,i)=>w+i*31%977+(i%2000==5?tail:'')).join('\n')+'\u0002.';
const A='app-'+h(js)+'.js',D='data/d1-'+h(core)+'.js',S='data/s1-'+h(pk)+'.bin';fs.writeFileSync(d+'/'+A,js);fs.writeFileSync(d+'/'+D,core);fs.writeFileSync(d+'/'+S,z.gzipSync(pk,{level:9}));
fs.writeFileSync(d+'/reader.html',`<!doctype html><title>${w}</title><script src="${A}"></script><script>var L=["${D}"],b="${S}";</script>`);fs.writeFileSync(d+'/index.html',`<p>${w} (~11 MB)</p>`);fs.writeFileSync(d+'/sw.js',fs.readFileSync(swsrc,'utf8').replace(/const CACHE = 'qissa-v\d+'/,`const CACHE = 'qissa-${w}${tail}'`));fs.writeFileSync(d+'/manifest.webmanifest','{}');fs.writeFileSync(d+'/privacy.html','p');
JS
    node "$HERE/stored_br.js" "$T/$1" "$T/$1.b" >/dev/null; python3 - "$HERE" "$T/$1" <<'PY'
import sys; sys.path.insert(0, sys.argv[1]); sys.argv = sys.argv[:1] + sys.argv[2:]
from pathlib import Path; import web_release as w
s = Path(sys.argv[1]); w.write_htaccess(s, w.csp([]), 1); w.write_probe(Path(str(s) + ".b")); w.write_nginx(Path(str(s) + ".nginx"), w.csp([]), 1)
PY
  }
  host() {   # NAME «modules left out» «extra lines»: Apache on $T/$NAME
    [ -z "$AP" ] || { kill "$AP" 2>/dev/null; wait "$AP" 2>/dev/null || true; }; mkdir -p "$T/$1"; { echo "ServerRoot $T"; echo "Listen 127.0.0.1:$HP"; echo "ServerName localhost"; echo "PidFile $T/ap.pid"; echo "ErrorLog $T/ap.err"
      for m in mpm_event authz_core mime dir env setenvif headers filter brotli deflate rewrite; do [[ " $2 " == *" $m "* ]] || echo "LoadModule ${m}_module $M/mod_$m.so"; done
      echo "TypesConfig /etc/mime.types"; [[ " $2 " == *" brotli "* ]] || echo "BrotliCompressionQuality 0"; echo "DocumentRoot $T/$1"; echo "<Directory $T/$1>"; echo "AllowOverride All"; echo "Require all granted"; echo "</Directory>"; echo "${3:-}"; } > "$T/ap.conf"
    apache2 -X -f "$T/ap.conf" >/dev/null 2>&1 & AP=$!; sleep 0.8; }
  trap '[ -n "$PID" ] && kill "$PID" 2>/dev/null; [ -n "$AP" ] && kill "$AP" 2>/dev/null; rm -rf "$T"' EXIT; chmod 755 "$T"
  upf() { DEPLOY_HOST=127.0.0.1 DEPLOY_PORT=$PORT DEPLOY_USER="$(id -un)" DEPLOY_PATH="$T/$2" DEPLOY_KEY="$(cat "$T/id")" DEPLOY_KNOWN_HOSTS="[127.0.0.1]:$PORT $(cut -d' ' -f1,2 "$T/host.pub")" DEPLOY_SITE_URL="http://127.0.0.1:$HP" bash "$HERE/deploy_upload.sh" "$T/$1" > "$T/out" 2>&1 || { echo "FAIL upload $1"; tail -20 "$T/out"; FAIL=1; }; grep "FORM:" "$T/out" | sed 's/^/     /'; }
  mini m1 kitab; mini m2 qalam; page() { curl -s "http://127.0.0.1:$HP/reader.html" --compressed; }
  mkdir -p "$T/m1/narration/s1/app"; echo '{}' > "$T/m1/narration/s1/app/index.json"; echo x > "$T/m1/narration/s1/app/ch1-abcdef0123.m4a"
  host h1 ""; upf m1 h1; cc() { curl -sI "http://127.0.0.1:$HP/$1" | tr -d '\r' | sed -n 's/^cache-control: //Ip'; }
  ok "the list of recordings is asked for afresh (no-cache), a recording named by its content is kept a year" '[ "$(cc narration/s1/app/index.json)" = no-cache ] && cc narration/s1/app/ch1-abcdef0123.m4a | grep -q "31536000, immutable"'
  ok "said nothing: the plain form goes up, no probe" 'grep -q "FORM: plain.*switched off" "$T/out" && ! page | grep -q "\.b\.js"'; export DEPLOY_STORED=1
  upf m1 h1; ok "a right host: the stored form goes up, the probe folder is gone, every file as sent" 'grep -q "FORM: stored" "$T/out" && page | grep -q "\.b\.js" && ! ls "$T/h1" | grep -q probe && [ "$(grep -c "the file as sent" "$T/out")" = 4 ]'
  upf m2 h1; ok "the next stored build keeps the last one's stored and plain files" '[ "$(ls "$T/h1" | grep -c "^app-.*\.b\.js$")" = 2 ] && [ "$(ls "$T/h1" | grep -c "^app-[0-9a-f]*\.js$")" = 2 ]'
  n="$(cd "$T/m2.b" && ls app-*.b.js)"; ok "a client without Brotli gets the plain file" 'curl -s -H "Accept-Encoding: gzip" "http://127.0.0.1:$HP/$n" --compressed | cmp -s - "$T/m2/${n/.b./.}"'
  export DEPLOY_STORED=0; upf m2 h1; ok "switched off on that same host (DEPLOY_STORED=0): the plain page, no probe, and every file it names is there" 'grep -q "FORM: plain.*switched off" "$T/out" && ! page | grep -q "\.b\.js" && ! ls "$T/h1" | grep -q probe && f="$(page | grep -o "app-[0-9a-f]*\.js" | head -1)" && [ -n "$f" ] && curl -sf "http://127.0.0.1:$HP/$f" -o /dev/null'; export DEPLOY_STORED=1
  host h2 "headers"; upf m1 h2; ok "a host that drops the header: the plain form, and the log says why" 'grep -q "FORM: plain" "$T/out" && ! page | grep -q "\.b\.js" && ! ls "$T/h2" | grep -q "\.b\.\|probe"'
  host h3 "env"; upf m1 h3; ok "a host that packs it twice: the plain form" 'grep -q "FORM: plain" "$T/out" && ! page | grep -q "\.b\.js"'
  host h4 "" "Header always set Content-Encoding gzip \"expr=%{REQUEST_URI} =~ /\\.b\\./\""; upf m1 h4; ok "a host that adds another label: the plain form" 'grep -q "FORM: plain" "$T/out" && ! page | grep -q "\.b\.js"'
  host h5 "rewrite"; upf m1 h5; ok "a host that cannot serve a client without Brotli: the plain form" 'grep -q "FORM: plain" "$T/out" && ! page | grep -q "\.b\.js"'
  host h6 "" "<LocationMatch \"^/(app-|data/).*[.]b[.]\">
Header unset Content-Encoding
</LocationMatch>"; upf m1 h6; ok "a host that is right for the probe and wrong for the real place: the plain page takes the stored one's place at once" 'grep -q "FORM: stored" "$T/out" && grep -q "FORM: plain — the stored form was up" "$T/out" && ! page | grep -q "\.b\.js"'
  # (v380) one list of types to compress, in the site's rules, the probe's and nginx's; and a host that forces its own type on .js
  lst() { sed -nE "s/.*$2 +([a-z][^;]*);?\$/\1/p" "$1" | tr ' ' '\n' | grep . | sort | tr '\n' ' '; }; L0="$(lst "$T/m1/.htaccess" DEFLATE)"
  ok "one list of types: Brotli and deflate, the site and the probe, nginx (which names no text/html)" '[ "$(wc -w <<<"$L0")" -gt 8 ] && [ "$L0" = "$(lst "$T/m1/.htaccess" BROTLI_COMPRESS)" ] && [ "$L0" = "$(lst "$T/m1.b/probe.htaccess" DEFLATE)" ] && [ "$L0" = "$(lst "$T/m1.b/probe.htaccess" BROTLI_COMPRESS)" ] && [ "${L0/text\/html /}" = "$(lst "$T/m1.nginx" "min_length 1024; gzip_vary on; gzip_types")" ] && [ "${L0/text\/html /}" = "$(lst "$T/m1.nginx" brotli_types)" ]'
  for ty in application/javascript application/x-javascript; do host h7 "" "<Files \"*.js\">
ForceType $ty
</Files>"; rm -rf "$T/h7"; mkdir "$T/h7"; upf m1 h7; n="$(cd "$T/m1" && ls app-*.js)"; h() { curl -s -D - -o "$T/got" -H "Accept-Encoding: $1" "http://127.0.0.1:$HP/$n" | tr -d '\r' | tr 'A-Z' 'a-z'; }; hb="$(h br)"; zb="$(stat -c %s "$T/got")"; hg="$(h gzip)"; zg="$(stat -c %s "$T/got")"; z0="$(stat -c %s "$T/m1/$n")"
    ok "a host that forces $ty on .js: still compressed ($z0 bytes → br $zb, gzip $zg), the stored form still labelled once" 'grep -q "^content-type: $ty" <<<"$hb" && grep -q "^content-encoding: br$" <<<"$hb" && grep -q "^content-encoding: gzip$" <<<"$hg" && [ "$zb" -lt $((z0 / 2)) ] && [ "$zg" -lt $((z0 / 2)) ] && grep -q "FORM: stored" "$T/out"'; done
  # (v491-SPD) deltas: made from what is live, on the host before the page, gone with the next build but one
  mini m4 kitab jadid; host h8 ""; rm -rf "$T/h8"; mkdir "$T/h8"; D0=$DEPLOY_STORED; export DEPLOY_STORED=0; dls() { ls "$T/h8/delta" 2>/dev/null | wc -l; }; swd() { sed -n 's/^const DELTA = //p' "$T/h8/sw.js"; }
  upf m1 h8; ok "a first upload has no deltas" '[ "$(dls)" = 0 ] && [ "$(swd)" = "{};" ]'
  upf m4 h8; n4="$(cd "$T/m4" && ls app-*.js)"; n1="$(cd "$T/m1" && ls app-*.js)"; ok "the next build brings the deltas from the live one, and its worker their list" '[ "$(dls)" = 2 ] && swd | grep -q "\"$n4\":\"$n1\"" && has "h8/delta/$(sed "s/app-//;s/.js//" <<<"$n1")-$(sed "s/app-//;s/.js//" <<<"$n4").bin"'
  s4="$(swd)"; upf m4 h8; ok "the same bundle again keeps them" '[ "$(dls)" = 2 ] && [ "$(swd)" = "$s4" ]'
  upf m2 h8; ok "the build after it: the old deltas are gone" '[ -z "$(comm -12 <(ls "$T/m4/delta") <(ls "$T/h8/delta" 2>/dev/null))" ] && [ "$(swd)" != "$s4" ]'
  rm -rf "$T/h8"/data/*; rm -rf "$T/m4/delta"; upf m4 h8; ok "a live build whose files cannot be read back stops nothing" 'grep -q "deltas:" "$T/out" && page | grep -q "$n4"'; export DEPLOY_STORED=$D0
  mv "$T/m1.b" "$T/m1.away"; host h2 "headers"; upf m1 h2; ok "a bundle without its stored form: the plain form, as before" 'grep -q "FORM: plain" "$T/out" && grep -q "no stored form" "$T/out"'
else echo "SKIP the two forms: apache2 and node are needed"; fi
[ "$FAIL" = 0 ] && echo "deploy_test: all passed"; exit "$FAIL"
