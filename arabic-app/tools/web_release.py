#!/usr/bin/env python3
"""web_release.py — the web app for the owner's own host, as one folder and one zip (v372-OPS).

    python3 tools/web_release.py                 # → dist/qissa-web-v<N>/ + dist/qissa-web-v<N>.zip (+ .nginx.conf, .headers.json)
    python3 tools/web_release.py --no-zip        # the folder only
    python3 tools/web_release.py --precompress      # .gz / .br copies beside the text files + the rules that serve them (OFF by default since
                                                    # 2026-12-22: the owner's host took the rewrite to «reader.html.br» but not the <FilesMatch> that names its
                                                    # Content-Encoding, and visitors saw raw Brotli bytes; only for a host where that was tried and works)
    python3 tools/web_release.py --app-voice     # keep the app's generated voice (rendered at deploy time; see qissa-pages.yml)
    python3 tools/web_release.py --out DIR       # another dist folder
    python3 tools/web_release.py --prev OLD      # (v491-SPD) the build that is live now, a bundle's folder or the site's address: delta/ is made from it, so an
                                                    # update sends what changed (tools/delta.js). tools/deploy_upload.sh does this by itself with what lies on the host

The SITE is exactly what the GitHub Pages workflow publishes: both call tools/build_site.sh (the split page + app-<hash>.js +
data/*.js, the PWA shell, the privacy page, narration, the entrance page as index.html); nothing of that logic lives here. <N> is the
service worker's stamp (prototype/sw.js CACHE 'qissa-v<N>'), so a bundle names the build its users will run — release.py bumps it.
On top of the site this adds only what a host other than GitHub Pages needs:
  .htaccess                       Apache / shared hosting (cPanel): MIME types, precompressed .br/.gz, gzip/Brotli fallback, cache
                                  classes, HTTPS redirect, security headers with the Content-Security-Policy, no directory listing
  ../qissa-web-v<N>.nginx.conf    the same rules for Nginx (a VPS) — include it inside the server { } block (not in the web root)
  ../qissa-web-v<N>.headers.json  the same rules as data: tools/web_launch_test.js's local server applies them
  *.br / *.gz                     precompressed copies of every text file over 1 KB (Brotli by node's zlib when node is present)
The Content-Security-Policy allows exactly this build's inline scripts by their sha256 (computed here from the built pages), so it is
re-made with every bundle — never copy a .htaccess from an older bundle onto a newer site.
"""
import base64, gzip, hashlib, json, os, re, shutil, subprocess, sys, time, zipfile
from pathlib import Path

APP = Path(__file__).resolve().parents[1]
HASHED = r"(?:app|[a-z]\d+|second|net|rt|ort|worker|books)-[0-9a-f]{10}(?:\.b)?\.(?:js|bin)"     # pubsplit's content-named files (app-<h>.js, data/d1-<h>.js; packed (v375-WEB): g1- v1- s1- p<k>- o<k>-<h>.bin); (v377-ML) model/second- net- rt- ort- worker- (tools/ml/web/pack_web.py)
DELTA = r"[0-9a-f]{10}-[0-9a-f]{10}\.bin"    # (v491-SPD) delta/<old hash>-<new hash>.bin (tools/delta.js): gzip inside, like every .bin never labelled so
STORED = r"-[0-9a-f]{10}\.b\.(?:js|bin)$"   # (v375-WEB) the stored form: Brotli 11 bytes under their own name (tools/stored_br.js), in the bundle's sibling folder <name>.b
TEXT_EXT = ("html", "js", "json", "webmanifest", "css", "svg", "txt", "xml", "map")
MIME = {  # extension → Content-Type (the host's own list may lack the newer ones: .webmanifest, .wasm, .onnx, woff2)
    "html": "text/html; charset=utf-8", "js": "text/javascript; charset=utf-8", "mjs": "text/javascript; charset=utf-8",
    "json": "application/json; charset=utf-8", "webmanifest": "application/manifest+json; charset=utf-8",
    "css": "text/css; charset=utf-8", "svg": "image/svg+xml; charset=utf-8", "txt": "text/plain; charset=utf-8",
    "xml": "application/xml; charset=utf-8", "map": "application/json; charset=utf-8",
    "wasm": "application/wasm", "onnx": "application/octet-stream", "bin": "application/octet-stream",   # .bin: the packed stories — gzip inside, never labelled so (the page unpacks them)
    "png": "image/png", "jpg": "image/jpeg", "jpeg": "image/jpeg", "webp": "image/webp", "avif": "image/avif", "ico": "image/x-icon", "gif": "image/gif",
    "woff2": "font/woff2", "woff": "font/woff", "ttf": "font/ttf", "otf": "font/otf",
    "m4a": "audio/mp4", "aac": "audio/aac", "mp3": "audio/mpeg", "ogg": "audio/ogg", "opus": "audio/ogg", "wav": "audio/wav",
}
# (v380) what the host compresses on the fly: ONE list, for .htaccess, for the deploy's probe and for nginx — a second copy would let the probe test other
# rules than the site's. The two older names of JavaScript are for a host that forces its own type on .js; no .wasm ships, so its type is not here.
COMP_TYPES = sorted({MIME[e].split(";")[0] for e in TEXT_EXT} | {"application/javascript", "application/x-javascript"})
# cache classes, first match wins (the path is relative to the app's folder)
LONG, NOCACHE = "public, max-age=31536000, immutable", "no-cache"
CACHE = [
    (r"^sw\.js$", NOCACHE),                                   # the worker: the browser must see a new stamp at once
    (r"^(?:.*/)?[^/]*\.html$|^$", NOCACHE),                    # the entrance page, the reader, the privacy page (revalidated)
    (r"^manifest\.webmanifest$", NOCACHE),
    (rf"^(?:data/|model/)?{HASHED}$", LONG),                          # one name, one content, forever
    (rf"^delta/{DELTA}$", LONG),                               # (v491-SPD) old hash and new hash: what changed between them
    (r"^pictures/[a-z0-9-]+-[0-9a-f]{10}\.(?:webp|avif|jpg|png)$", LONG),   # (v375-WEB) named by content (tools/picture.py)
    (r"^fonts/[a-z0-9-]+-[0-9a-f]{10}\.woff2$", LONG),   # (v491-DSA) the Arabic face, named by content (tools/ar_font.py)
    (r"^narration/.*-[0-9a-f]{10}\.(?:m4a|aac|mp3|ogg|opus)$", LONG),
    (r"^narration/.*\.json$", NOCACHE),                        # the lists of recordings: they name the files, so a corrected clip is heard at the next listen
    (r"^icons/", "public, max-age=604800"),
    (r"^narration/", "public, max-age=604800"),
    (r"", "public, max-age=3600"),
]


def sw_version():
    m = re.search(r"const CACHE = 'qissa-v(\d+)';", (APP / "prototype/sw.js").read_text(encoding="utf-8"))
    if not m: sys.exit("cannot find CACHE version in prototype/sw.js")
    return int(m.group(1))


def inline_script_hashes(site):
    """sha256 of every inline <script> of every page of the site (what a browser hashes: the text between the tags, as written)."""
    hs = []
    for f in sorted(site.rglob("*.html")):
        t = f.read_text(encoding="utf-8")
        for m in re.finditer(r"<script(\s[^>]*)?>(.*?)</script>", t, re.S | re.I):
            if m.group(1) and re.search(r"\bsrc\s*=", m.group(1)): continue
            h = "'sha256-" + base64.b64encode(hashlib.sha256(m.group(2).encode("utf-8")).digest()).decode() + "'"
            if h not in hs: hs.append(h)
    return hs


def csp(hashes):
    return "; ".join([
        "default-src 'self'",
        "script-src 'self' " + " ".join(hashes) + " 'wasm-unsafe-eval'",   # (v377-ML) WebAssembly may be compiled (the model's runtime, in its worker); no 'unsafe-inline', no eval: the app's inline scripts by hash
        "style-src 'self' 'unsafe-inline'",                      # the app builds its markup with style="" attributes
        "img-src 'self' data: blob:", "media-src 'self' data: blob:", "font-src 'self' data:",
        "connect-src 'self'", "worker-src 'self'", "manifest-src 'self'",
        "object-src 'none'", "base-uri 'self'", "form-action 'self'", "frame-ancestors 'none'",
        "upgrade-insecure-requests",
    ])


def headers_common(policy):
    return {
        "Content-Security-Policy": policy,
        "X-Content-Type-Options": "nosniff",
        "Referrer-Policy": "strict-origin-when-cross-origin",
        "Permissions-Policy": "camera=(), geolocation=(), payment=(), usb=(), microphone=(self)",   # the reading practice records
        "X-Frame-Options": "DENY",
        "Cross-Origin-Opener-Policy": "same-origin",
    }


PRE = "--precompress" in sys.argv   # see the module docstring


PLAIN_RULE = [r"  RewriteCond %{HTTP:Accept-Encoding} !\bbr\b", r"  RewriteRule ^(.+-[0-9a-f]{10})\.b\.(js|bin)$ $1.$2 [L]"]


def stored_rules():
    """the .htaccess rule of the stored form (v375-WEB): on the file's OWN name — a rewritten name escaped its FilesMatch on 22 Dec and visitors got raw
    bytes — and with the host's compression off, or it would pack them twice. deploy_upload.sh proves it on the host before any page names such a file."""
    return ["# ---- (v375-WEB) stored Brotli copies: sent as they are, labelled once",
            f'<FilesMatch "{STORED}">', "  <IfModule mod_env.c>", "    SetEnv no-gzip 1", "    SetEnv no-brotli 1", "  </IfModule>",
            "  <IfModule mod_headers.c>", "    Header set Content-Encoding br", "    Header append Vary Accept-Encoding", "  </IfModule>", "</FilesMatch>", ""]


def write_probe(stored):
    """what deploy_upload.sh puts beside two of the files when it asks the host: the site's own rules for a stored name and its plain file, nothing else"""
    (stored / "probe.htaccess").write_text("\n".join(["# tools/deploy_upload.sh: the stored form's rules in a folder of their own (tools/web_release.py)", "<IfModule mod_mime.c>",
        "  AddType text/javascript .js", "  AddType application/octet-stream .bin", "</IfModule>", "<IfModule mod_rewrite.c>", "  RewriteEngine On"] + PLAIN_RULE + ["</IfModule>",
        "<IfModule mod_brotli.c>", "  AddOutputFilterByType BROTLI_COMPRESS " + " ".join(COMP_TYPES), "</IfModule>", "<IfModule mod_deflate.c>", "  AddOutputFilterByType DEFLATE " + " ".join(COMP_TYPES), "</IfModule>",
        "<IfModule mod_env.c>", '  <FilesMatch "\\.bin$">', "    SetEnv no-gzip 1", "    SetEnv no-brotli 1", "  </FilesMatch>", "</IfModule>"] + stored_rules()), encoding="utf-8")


def write_htaccess(site, policy, version):
    H = headers_common(policy)
    L = [f"# Qissa web app — build qissa-v{version}, written by tools/web_release.py (v372-OPS). Apache 2.4 (shared hosting, cPanel).",
         "# Re-made with every bundle: the Content-Security-Policy names THIS build's inline scripts by hash.",
         "# Needs AllowOverride FileInfo Indexes Options (most hosts allow it); every block is guarded by <IfModule>.",
         "", "Options -Indexes -MultiViews", "DirectoryIndex index.html", "AddDefaultCharset utf-8", "",
         "# ---- MIME types (the host's own list may lack .webmanifest, .wasm, .onnx, woff2)", "<IfModule mod_mime.c>"]
    for ext, ty in MIME.items(): L.append(f"  AddType {ty.split(';')[0]} .{ext}")
    L += ["  AddCharset utf-8 " + " ".join("." + e for e in TEXT_EXT + ("mjs",)), "  RemoveType .br .gz", "</IfModule>", "",
          "<IfModule mod_rewrite.c>", "  RewriteEngine On",
          "  # ---- HTTPS: every request on http:// goes to https:// (the service worker and the install need it)",
          "  RewriteCond %{HTTPS} !=on", "  RewriteCond %{HTTP:X-Forwarded-Proto} !=https",
          r"  RewriteCond %{HTTP_HOST} !^(localhost|127\.0\.0\.1)(:\d+)?$ [NC]",
          "  RewriteRule ^ https://%{HTTP_HOST}%{REQUEST_URI} [R=301,L]"]
    if PRE:
        L += [
          "  # ---- precompressed copies (written by web_release.py): Brotli, then gzip, when the browser takes it and the file exists",
          r"  RewriteCond %{HTTP:Accept-Encoding} \bbr\b", r"  RewriteCond %{REQUEST_FILENAME}\.br -s",
          r"  RewriteRule ^(.+)\.(" + "|".join(TEXT_EXT) + r")$ $1.$2.br [L]",
          r"  RewriteCond %{HTTP:Accept-Encoding} \bgzip\b", r"  RewriteCond %{REQUEST_FILENAME}\.gz -s",
          r"  RewriteRule ^(.+)\.(" + "|".join(TEXT_EXT) + r")$ $1.$2.gz [L]"]
        for ext in TEXT_EXT:
            L.append(f"  RewriteRule \\.{ext}\\.(br|gz)$ - [T={MIME[ext].replace('; ', ';')},E=no-gzip:1,E=no-brotli:1]")
    L += ["  # ---- (v375-WEB) a stored copy (.b.js, .b.bin: Brotli bytes) for a browser that does not take Brotli: its plain file"] + PLAIN_RULE
    L += ["</IfModule>"]
    if PRE:
        L += ["<IfModule mod_headers.c>",
          '  <FilesMatch "\\.br$">', "    Header set Content-Encoding br", "    Header append Vary Accept-Encoding", "  </FilesMatch>",
          '  <FilesMatch "\\.gz$">', "    Header set Content-Encoding gzip", "    Header append Vary Accept-Encoding", "  </FilesMatch>",
              "</IfModule>"]
    L += ["",
          "# ---- compression on the fly, for what has no precompressed copy (the host may have only one of the two)",
          "<IfModule mod_brotli.c>", "  AddOutputFilterByType BROTLI_COMPRESS " + " ".join(COMP_TYPES), "</IfModule>",
          "<IfModule mod_deflate.c>", "  AddOutputFilterByType DEFLATE " + " ".join(COMP_TYPES), "</IfModule>", "",
          "# ---- (v375-WEB) the packed stories are small already: no compression on top", "<IfModule mod_env.c>",
          '  <FilesMatch "\\.bin$">', "    SetEnv no-gzip 1", "    SetEnv no-brotli 1", "  </FilesMatch>", "</IfModule>", "",
          ] + stored_rules() + ["<IfModule mod_headers.c>", "  # ---- security headers, every response"]
    for k, v in H.items(): L.append(f'  Header always set {k} "{v}"')
    L += ['  Header always set Strict-Transport-Security "max-age=31536000" "expr=%{HTTPS} == \'on\'"',
          "  # ---- cache classes (FilesMatch sees the file's name; .br/.gz copies are the same class as their file)",
          '  <FilesMatch "\\.(html)(\\.br|\\.gz)?$|^manifest\\.webmanifest(\\.br|\\.gz)?$|^sw\\.js(\\.br|\\.gz)?$|\\.json$">',   # .json: only narration/ has any (the lists of recordings)
          f'    Header set Cache-Control "{NOCACHE}"', "  </FilesMatch>",
          f'  <FilesMatch "^(?:{HASHED}|{DELTA})(\\.br|\\.gz)?$">', f'    Header set Cache-Control "{LONG}"', "  </FilesMatch>",
          '  <FilesMatch "\\.(png|ico|m4a|aac|mp3|ogg|opus|wav|woff2?|ttf|otf|webp|jpe?g)$">', '    Header set Cache-Control "public, max-age=604800"', "  </FilesMatch>",
          '  <FilesMatch "-[0-9a-f]{10}\\.(webp|avif|jpg|png|m4a|aac|mp3|ogg|opus|woff2)$">', f'    Header set Cache-Control "{LONG}"', "  </FilesMatch>",
          "  # the service worker's scope is the folder sw.js is in (the app's folder): no Service-Worker-Allowed header, so it can",
          "  # never claim more of the domain than the app", "</IfModule>", "",
          "# ---- nothing but the app is served from here", '<FilesMatch "^\\.">', "  Require all denied", "</FilesMatch>", ""]
    (site / ".htaccess").write_text("\n".join(L), encoding="utf-8")


def write_nginx(path, policy, version):
    H = headers_common(policy)
    add = lambda ind: "".join(f'{ind}add_header {k} "{v}" always;\n' for k, v in H.items()) + f'{ind}add_header Strict-Transport-Security "max-age=31536000" always;\n'
    types = "".join(f"        {MIME[e].split(';')[0]} {e};\n" for e in ("webmanifest", "onnx"))   # the others are in the stock list (wasm, woff2, m4a, json, js)
    gz = " ".join(t for t in COMP_TYPES if t != "text/html")   # nginx compresses text/html always and warns when it is named
    t = f"""# Qissa web app — build qissa-v{version}, written by tools/web_release.py (v372-OPS). Nginx (a VPS).
# Re-made with every bundle: the Content-Security-Policy names THIS build's inline scripts by hash.
# Use: put the bundle's files in the web root (e.g. /var/www/qissa/current — the deploy workflow switches that link), then
#   server {{ listen 443 ssl http2; server_name qissa.example; root /var/www/qissa/current;
#            ssl_certificate …; ssl_certificate_key …;          # certbot --nginx writes these two
#            include /etc/nginx/snippets/qissa.conf; }}
#   server {{ listen 80; server_name qissa.example; return 301 https://$host$request_uri; }}   # the HTTPS redirect
# Brotli: the two brotli lines need the ngx_brotli modules (Debian/Ubuntu: libnginx-mod-http-brotli-static / -filter); delete
# them if `nginx -t` says «unknown directive». gzip works everywhere.

index index.html;
autoindex off;
charset utf-8;
charset_types text/css text/plain text/javascript application/javascript application/json application/manifest+json image/svg+xml;
# a types {{ }} block here would REPLACE the server's whole list, so the server's own list is read first and the two it lacks added
include /etc/nginx/mime.types;
types {{
{types}}}
gzip_static on;
gzip on; gzip_comp_level 6; gzip_min_length 1024; gzip_vary on; gzip_types {gz};
brotli_static on;
brotli on; brotli_comp_level 5; brotli_min_length 1024; brotli_types {gz};

# (v375-WEB) stored Brotli copies (.b.js, .b.bin): as they are, labelled once
location ~ "{STORED}" {{
    gzip off; brotli off;   # (delete «brotli off;» without the module)
    default_type application/octet-stream;
    add_header Content-Encoding br always;
    add_header Vary Accept-Encoding always;
    add_header Cache-Control "{LONG}" always;
{add('    ')}}}
location ~ /\\. {{ deny all; }}
location = /sw.js {{
    add_header Cache-Control "{NOCACHE}" always;
{add('    ')}}}
location ~ "^/(?:(?:data/|model/)?{HASHED}|delta/{DELTA})$" {{   # quoted: nginx reads a bare {{10}} as a block
    add_header Cache-Control "{LONG}" always;
{add('    ')}}}
location ~ \\.(?:html|webmanifest)$ {{
    add_header Cache-Control "{NOCACHE}" always;
{add('    ')}}}
location ~ ^/narration/.*\\.json$ {{   # the lists of recordings
    add_header Cache-Control "{NOCACHE}" always;
{add('    ')}}}
location = / {{
    add_header Cache-Control "{NOCACHE}" always;
{add('    ')}}}
location ~ ^/(?:pictures/|fonts/.*\\.woff2$|narration/.*-[0-9a-f]+\\.(?:m4a|aac|mp3|ogg|opus)$) {{
    add_header Cache-Control "{LONG}" always;
{add('    ')}}}
location ~ ^/(?:icons|narration)/ {{
    add_header Cache-Control "public, max-age=604800" always;
{add('    ')}}}
location / {{
    try_files $uri $uri/ =404;
    add_header Cache-Control "public, max-age=3600" always;
{add('    ')}}}
"""
    path.write_text(t, encoding="utf-8")


def write_headers_json(path, policy, version):
    path.write_text(json.dumps({"version": version, "common": headers_common(policy), "mime": MIME, "cache": CACHE,
                                "precompressed": list(TEXT_EXT) if PRE else [], "stored": STORED}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def precompress(site):
    files = [f for f in site.rglob("*") if f.is_file() and f.suffix.lstrip(".") in TEXT_EXT and f.stat().st_size > 1024]
    for f in files:
        with open(f, "rb") as a, open(str(f) + ".gz", "wb") as b:
            b.write(gzip.compress(a.read(), compresslevel=9, mtime=0))
    br = 0
    if shutil.which("node"):
        js = ("const z=require('zlib'),fs=require('fs');for(const f of JSON.parse(fs.readFileSync(0,'utf8'))){const d=fs.readFileSync(f);"
              "fs.writeFileSync(f+'.br',z.brotliCompressSync(d,{params:{[z.constants.BROTLI_PARAM_QUALITY]:d.length<1e6?11:9,"
              "[z.constants.BROTLI_PARAM_SIZE_HINT]:d.length}}));}")
        r = subprocess.run(["node", "-e", js], input=json.dumps([str(f) for f in files]), text=True)
        if r.returncode == 0: br = len(files)
    return len(files), br


def main():
    a = sys.argv[1:]
    out = Path(a[a.index("--out") + 1]).resolve() if "--out" in a else APP / "dist"
    v = sw_version(); name = f"qissa-web-v{v}"; site = out / name
    t0 = time.time()
    # (v380-SIZE) git keeps the page without its generated data; a fresh checkout (the deploy workflow, which stands on main and calls only this
    # tool) has to put it in first. Without this line the first deploy after v489 stopped here (24 Dec 2026): «the page has no line const STORIES».
    sys.path.insert(0, str(APP / "tools")); import page_data
    if page_data.is_stub((APP / "prototype/reader.html").read_bytes()):
        print("the page has no data yet (a fresh checkout): build_prototype.py", flush=True)
        if subprocess.run([sys.executable, str(APP / "tools/build_prototype.py")], stdout=subprocess.DEVNULL).returncode: sys.exit("web_release.py: the page could not be built")
    # (v379-WEB) a page whose i'rab model was fitted on other stories trains it itself, in one task of many seconds: no bundle is made of it
    if subprocess.run(["node", str(APP / "tools/model_fits.js")]).returncode: sys.exit("web_release.py: no bundle made, the page's model is stale")
    if site.exists(): shutil.rmtree(site)
    old = out / f"{name}.b"
    if old.exists(): shutil.rmtree(old)
    out.mkdir(parents=True, exist_ok=True)
    cmd = ["bash", str(APP / "tools/build_site.sh"), str(site)] + (["--app-voice"] if "--app-voice" in a else [])
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL)
    raw_files = [f for f in site.rglob("*") if f.is_file()]
    raw = sum(f.stat().st_size for f in raw_files)
    # (v375-WEB) the stored form beside the bundle, for deploy_upload.sh to offer the host: SITE is whole and unchanged without it
    stored = out / f"{name}.b"
    if stored.exists(): shutil.rmtree(stored)
    note = "none"
    if "--no-stored" not in a and any(site.glob("data/*.bin")):
        r = subprocess.run(["node", str(APP / "tools/stored_br.js"), str(site), str(stored)], capture_output=True, text=True)
        if r.returncode: shutil.rmtree(stored, ignore_errors=True); note = "FAILED, the deploy uses the plain form: " + (r.stderr or "")[-200:].strip()
        else: note = r.stdout.strip(); write_probe(stored)
    hashes = inline_script_hashes(site) + [h for h in (inline_script_hashes(stored) if stored.exists() else [])]; hashes = list(dict.fromkeys(hashes)); policy = csp(hashes)
    write_htaccess(site, policy, v)
    write_nginx(out / f"{name}.nginx.conf", policy, v)
    write_headers_json(out / f"{name}.headers.json", policy, v)
    # (v491-SPD) before the count and the zip, after the policy: a delta changes no page, only a line of sw.js. A failure costs bytes, never the bundle
    delta = "none (--prev OLD makes them; the deploy makes its own from the live build)"
    if "--prev" in a:
        r = subprocess.run(["node", str(APP / "tools/delta.js"), a[a.index("--prev") + 1], str(site)], capture_output=True, text=True)
        delta = r.stdout.strip() if r.returncode == 0 else "NONE MADE, updates fetch whole files: " + (r.stderr or "")[-300:].strip()
    npc, nbr = precompress(site) if PRE else (0, 0)
    files = [f for f in site.rglob("*") if f.is_file()]
    total = sum(f.stat().st_size for f in files)
    gz = sum((Path(str(f) + ".gz").stat().st_size if Path(str(f) + ".gz").exists() else f.stat().st_size) for f in raw_files)
    br = sum((Path(str(f) + ".br").stat().st_size if Path(str(f) + ".br").exists() else f.stat().st_size) for f in raw_files)
    z = None
    if "--no-zip" not in a:
        z = out / f"{name}.zip"
        if z.exists(): z.unlink()
        with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as zf:   # the .br / .gz copies are stored as they are
            for f in sorted(files):
                zf.write(f, f.relative_to(site).as_posix(), compress_type=zipfile.ZIP_STORED if f.suffix in (".br", ".gz", ".png", ".m4a") else None)
    big = max(raw_files, key=lambda f: f.stat().st_size)
    mb = lambda n: f"{n / 1e6:.1f} MB"
    print(f"bundle   {site}")
    print(f"site     {len(raw_files)} files, {mb(raw)} (what Pages publishes); largest {big.relative_to(site)} {mb(big.stat().st_size)}")
    print(f"on disk  {len(files)} files, {mb(total)} with {npc} .gz and {nbr} .br copies")
    sz = subprocess.run(["node", str(APP / "tools/site_size.js"), str(site)], capture_output=True, text=True).stdout.strip() if not PRE else ""
    print(f"transfer {sz or f'a first visit downloads about {mb(br)} with Brotli, {mb(gz)} with gzip'} (every file once; the service worker keeps them)")
    if z: print(f"zip      {z} {mb(z.stat().st_size)}")
    print(f"stored   {note}")
    print(f"delta    {delta}")
    print(f"nginx    {out / (name + '.nginx.conf')}")
    print(f"csp      {len(hashes)} inline script hash(es); {len(policy)} chars")
    print(f"time     {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()
