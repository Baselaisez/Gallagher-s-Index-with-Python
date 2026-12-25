# Qissa'yı kendi alan adınızda yayınlamak · Launching Qissa on your own host

v372-OPS, 2026-12-21. The kit: `tools/web_release.py` (the bundle), `tools/build_site.sh` (the site — the same one GitHub Pages
publishes), `tools/deploy_upload.sh` + `.github/workflows/qissa-deploy.yml` (the upload), `tools/web_launch_test.js` (the proof).
Measured on build qissa-v483 (2026-12-21).

---

## Türkçe

### 1. Ne satın almalı

| | Ne | Neden / ölçü |
|---|---|---|
| **Alan adı** | `qissa.app`, `qissa.com.tr`, `okuqissa.com` … — yıllık | Uygulamanın kalıcı adresi; yükleme (Ana ekrana ekle) bu adrese bağlanır. Sonradan değiştirmek, yüklenmiş uygulamaları ve çevrimdışı önbelleği yeni adrese taşımaz — bir kere seçin. |
| **Barındırma** | HTTPS veren (Let's Encrypt / AutoSSL) ve **SFTP (SSH)** erişimi olan bir paket | Service worker (çevrimdışı çalışma) ve yükleme yalnız HTTPS'te çalışır. SFTP, otomatik yüklemeyi (GitHub'dan tek tık) mümkün kılar; yalnız FTP veren paketlerde FTPS (TLS) gerekir — düz FTP kullanılmaz. |
| **Disk** | en az **1 GB** (rahat: 5 GB) | Bir sürüm sunucuda yaklaşık 200 dosya, **24 MB** (v375; Brotli biçimi de konursa 8 MB daha). Bir önceki sürümün özet adlı dosyaları bir sonraki yüklemeye kadar durur; «symlink» yönteminde son 3 sürüm: ~100 MB. |
| **Trafik** | sınırsız ya da ayda ≥ 100 GB | Yeni bir okuyucunun ilk ziyareti **~11 MB**, sunucu Brotli dosyalarını olduğu gibi veriyorsa **~8 MB** indirir (hesap: sunucunun 22 Aralık günlüğündeki sıkıştırma oranıyla) — bir kere; sonra her şey cihazda. Bir güncelleme yalnız değişen dosyaları indirir. 1.000 yeni okuyucu ≈ 8–11 GB. |
| **Sunucu türü** | Paylaşımlı (cPanel, Apache) **ya da** VPS (Nginx) | İkisi için de yapılandırma hazır: `.htaccess` (paketin içinde) ve `qissa-web-v<N>.nginx.conf`. Sunucu tarafında program, veritabanı, PHP gerekmez — uygulama tamamen statik. |

### 2. Alan adını sunucuya yönlendirmek
- Barındırma firması size bir **IP adresi** (ya da ad sunucuları) verir.
- Alan adı panelinde: `A` kaydı `@` → sunucunun IPv4'ü; varsa `AAAA` → IPv6; `www` için `CNAME` → alan adının kendisi.
  Ya da alan adının **ad sunucularını** (nameserver) barındırma firmasınınkilerle değiştirin (cPanel firmalarında en kolayı bu).
- Yayılması birkaç dakika – 24 saat. Kontrol: `ping alanadiniz.com` sunucunun IP'sini göstermeli.

### 3. HTTPS
- **cPanel:** «SSL/TLS Status» → «Run AutoSSL» (ya da «Let's Encrypt SSL») — alan adı ve `www` için. Ücretsiz, kendini yeniler.
- **VPS (Nginx):** `sudo apt install certbot python3-certbot-nginx && sudo certbot --nginx -d alanadiniz.com -d www.alanadiniz.com`.
- `.htaccess` ve Nginx dosyası **http → https** yönlendirmesini zaten yapar; HTTPS çalışınca HSTS başlığı da gönderilir.

### 4. Yükleme — üç yol
**a) cPanel Dosya Yöneticisi (ilk deneme için en kolayı).** `python3 tools/web_release.py` → `dist/qissa-web-v<N>.zip` (~50 MB).
cPanel → Dosya Yöneticisi → `public_html` → Yükle → zip'i seçin → zip'e sağ tık → **Extract**. Gizli dosyaları göster
(Ayarlar → «Show Hidden Files») ile `.htaccess`'in geldiğini görün. Eski bir sürümün üstüne açmak güvenlidir; eski `app-*.js` ve
`data/*-*.js` dosyaları zararsızdır (sonra silinebilir).
*(v372-SEC)* Kod (`app-*.js`) küçültülmüş (minified) olarak paketlenir; bunun için bilgisayarda **node** ve **terser** gerekir:
bir kez `npm i --prefix ~/qissa-tools terser@5.51.4`, sonra `QISSA_TERSER=~/qissa-tools python3 tools/web_release.py`. terser yoksa
paket kurulmaz (okunur kod sessizce yayına çıkmaz). GitHub'daki yayın iş akışları terser'i kendileri kurar.

**b) SFTP programı (FileZilla, WinSCP).** `dist/qissa-web-v<N>/` klasörünün **içindekileri** sunucudaki kök klasöre (`public_html`)
yükleyin. Sıra önemli: önce `app-*.js` ve `data/`, en son `sw.js`.

**c) GitHub'dan tek tık (önerilen; her güncelleme için).** Bir kere, depo ayarlarında **gizli değerleri** (secrets) girin:
GitHub → depo → **Settings → Secrets and variables → Actions → New repository secret**, her biri ayrı:
`DEPLOY_HOST` (sunucu adı), `DEPLOY_USER` (SFTP kullanıcısı), `DEPLOY_PATH` (ör. `/home/kullanici/public_html`), `DEPLOY_KEY`
(SSH özel anahtarı — tercih edilen) **ya da** `DEPLOY_PASSWORD`; isteğe bağlı `DEPLOY_PORT`, `DEPLOY_KNOWN_HOSTS`
(sunucunun anahtar satırı: `ssh-keyscan -p 22 sunucu`). Sonra **Actions → «Qissa Deploy (own host)» → Run workflow**: `protocol`
sftp/ftps, `switch` ordered (paylaşımlı) / symlink (VPS). Önce `dry_run` ile bağlantıyı deneyin.
> **Şifreleri, anahtarları, kullanıcı adlarını sohbete ya da e-postaya yazmayın.** Yalnız GitHub'ın Secrets ekranına girin;
> biz değerleri hiç görmeyiz, iş akışı da onları kayıtlara yazmaz.

SSH anahtarı üretmek (bilgisayarınızda): `ssh-keygen -t ed25519 -f qissa_deploy -N ""` → `qissa_deploy.pub` içeriğini cPanel →
«SSH Access» → «Manage SSH Keys» → Import (ve **Authorize**) ile sunucuya ekleyin; `qissa_deploy` (özel) dosyanın içeriğini
`DEPLOY_KEY` secret'ına yapıştırın.

### 5. Güncellemeler okuyuculara nasıl ulaşır
- Uygulama çevrimdışı önce çalışır (service worker). Yeni sürümü tarayıcıya bildiren şey **`sw.js`'teki damgadır**
  (`const CACHE = 'qissa-v483'`). Damga değişmezse okuyucular eski sürümde kalır.
- Bu yüzden **her yayın `python3 tools/release.py` ile yapılır** — bütün kapıları çalıştırır ve damgayı bir artırır; sonra commit,
  sonra yükleme. Elle `sw.js`'e dokunmayın.
- v372'den beri kod dosyası içeriğinin özetiyle adlandırılır (`app-<özet>.js`): yeni sayfa ile eski kodun karışması imkânsız; yeni
  service worker, devralmadan önce yeni sayfanın adını verdiği her dosyayı indirir, böylece güncellemeden sonraki ilk çevrimdışı
  açılış da eksiksizdir.
- Okuyucu güncellemeyi en geç ikinci açılışta görür (ilk açılış önbellekten anında açılır, arka planda yeniyi alır).
- **Yükleme iki biçimden birini seçer (v375).** Önce sunucuya iki küçük deneme dosyası konur ve bir tarayıcının istediği gibi geri
  istenir. İkisi de bayt bayt aynı ve doğru başlıkla gelirse Brotli biçimi yüklenir, en küçük şüphede bugünkü düz biçim. Günlükte tek
  satır bunu söyler: `== FORM: stored …` ya da `== FORM: plain … — <neden>`. Yapmanız gereken bir şey yok.
- Bir önceki sürümün özet adlı dosyaları bir yükleme boyunca durur: o sırada açık duran bir sayfa, hâlâ kendi dosyalarını bulur.
- **Güncelleme yalnız değişen yerleri indirir (v491).** Yükleme, sitedeki sürümle yenisini kendisi karşılaştırır ve farkları `delta/`
  klasörüne koyar; okuyucunun cihazı yeni dosyayı eskisinden kurar ve doğruluğunu denetler. Bir şey uymazsa dosyanın tamamı iner.
  Yapmanız gereken bir şey yok. Günlükteki satır: `== deltas: …`.

### 5a. İsteğe bağlı deneme: ilk indirme biraz daha küçük olsun (`stored_form`)
Dosyalar en iyi sıkıştırılmış hâlleriyle yüklenirse yeni bir okuyucu yaklaşık dörtte bir daha az indirir (~11 yerine ~8 MB). Bunun için sunucunun küçük bir
başlığı doğru göndermesi gerekir; bunu ancak sizin sunucunuzda deneyerek öğrenebiliriz. Deneme şöyle:
1. GitHub → depo → **Actions → «Qissa Deploy (own host)» → Run workflow**.
2. «Use workflow from» satırında `claude/arabic-app-research-ozd58s` dalını seçin (kutu yalnız orada görünür).
3. Her zamanki değerleri bırakın, **`stored_form`** kutusunu işaretleyin, **Run workflow**'a basın.
4. Bitince günlükte `== FORM:` ile başlayan satıra bakın. `FORM: stored`: sunucu sınavı geçti, küçük dosyalar yayında.
   `FORM: plain — …`: sunucu geçemedi, site her zamanki gibi yayında; hiçbir okuyucu bir şey fark etmez. Bu satırı bize gönderin.
5. `stored` ise siteyi bir telefonda gizli sekmede açın, bir hikâye açın, uçak modunda bir kez daha açın.

Geri dönmek için aynı işi kutuyu işaretlemeden bir kez daha çalıştırın. İki yönde de okuyucuların ilerlemesi ve desteleri yerinde kalır.

### 6. Yayına açmadan önce kontrol listesi
- [ ] `python3 tools/release.py` yeşil, damga artırıldı, commit edildi.
- [ ] `python3 tools/web_release.py` + `node tools/web_launch_test.js` yeşil (kendi bilgisayarda/sunucuda).
- [ ] Alan adı HTTPS ile açılıyor; `http://` adresi `https://`'e gidiyor.
- [ ] Telefonda: giriş sayfası açılıyor, «Aç» uygulamayı açıyor, bir hikâye açılıyor; uçak modunda yeniden açılıyor.
- [ ] **Gizlilik sayfası** (`privacy.html`): web uygulamasının **mikrofonu** yalnız «kayıt» düğmesine basınca kullandığını ve kaydın
      cihazda kaldığını söylemeli (şu an yalnız Android için «mikrofon kullanılmaz» diyor); **iletişim** için mağaza sayfası yerine bir
      e-posta adresi. Bu ikisi sizin kararınız/metninizdir.
- [ ] Telif notu uygulamada var (© 2026 Mehmet Beyazıt Mete). Kaynak metinlerin «akademik inceleme bekliyor» notları duruyor.
- [ ] Alan adını `manifest.webmanifest`'teki ada (Qissa) ve mağaza sayfasındaki web adresine yazın.

### 7. Bize göndermeniz gerekenler
1. **Sunucu türü:** paylaşımlı (cPanel/Apache, hangi firma) mı, VPS (Nginx/Apache) mı?
2. **Erişim türü:** SFTP/SSH var mı, yoksa yalnız FTP/FTPS mi? Sunucuda alan adının kök klasörü (ör. `/home/<kullanıcı>/public_html`).
3. **Alan adı** (seçtiyseniz).
4. Bağlantı bilgileri: **sohbete değil**, yukarıdaki gibi GitHub **Secrets** ekranına. Girdiğinizi bize söylemeniz yeterli;
   `dry_run` ile birlikte deneriz.

---

## English

### 1. What to buy
| | What | Why / how much |
|---|---|---|
| **Domain** | yearly | The app's permanent address; installs and the offline cache belong to it — moving later does not carry them. Choose once. |
| **Hosting** | HTTPS (Let's Encrypt / AutoSSL) and **SFTP (SSH)** | The service worker (offline) and the install work on HTTPS only. SFTP lets GitHub upload with one click; an FTP-only plan needs FTPS (TLS) — plain FTP is refused. |
| **Disk** | ≥ **1 GB** (comfortable: 5 GB) | One build on the server: about 200 files, **24 MB** (v375; 8 MB more with the Brotli form). The previous build's hashed files stay until the next upload; the «symlink» method keeps 3 builds: ~100 MB. |
| **Bandwidth** | unmetered or ≥ 100 GB/month | A new reader's first visit downloads **~11 MB**, or **~8 MB** where the host hands the stored Brotli files over untouched (computed with the ratio in the host's log of 22 Dec), once; then everything is on the device. An update downloads only what changed. 1,000 new readers ≈ 8–11 GB. |
| **Server kind** | shared (cPanel, Apache) **or** a VPS (Nginx) | Both are configured: `.htaccess` (inside the bundle) and `qissa-web-v<N>.nginx.conf`. No PHP, database or server program — the app is static. |

### 2. Pointing the domain
At the domain's registrar: an `A` record `@` → the server's IPv4 (and `AAAA` → IPv6 if given), `www` `CNAME` → the domain; or
switch the domain's **nameservers** to the host's (simplest with cPanel hosts). Minutes to 24 hours; `ping yourdomain` shows the IP.

### 3. HTTPS
cPanel: «SSL/TLS Status» → «Run AutoSSL» (or «Let's Encrypt SSL») for the domain and `www`. VPS:
`sudo certbot --nginx -d yourdomain -d www.yourdomain`. The `.htaccess` / Nginx file already redirect http → https and send HSTS
once HTTPS works.

### 4. Uploading — three ways
- **cPanel File Manager:** `python3 tools/web_release.py` → `dist/qissa-web-v<N>.zip` (~50 MB) → upload into `public_html` →
  right-click → **Extract** (turn on «Show Hidden Files» to see `.htaccess`).
- **An SFTP program** (FileZilla, WinSCP): upload the **contents** of `dist/qissa-web-v<N>/` to the web root — `app-*.js` and
  `data/` first, `sw.js` last.
- *(v372-SEC)* The code (`app-*.js`) ships minified, so a local build needs **node** and **terser**: once
  `npm i --prefix ~/qissa-tools terser@5.51.4`, then `QISSA_TERSER=~/qissa-tools python3 tools/web_release.py`. Without terser the
  build stops (the readable code is never shipped silently); `QISSA_MINIFY=0` builds a readable copy on purpose, for debugging only.
  The GitHub workflows install terser themselves.
- **One click from GitHub** (recommended for every update): once, add the **repository secrets** — GitHub → the repository →
  **Settings → Secrets and variables → Actions → New repository secret**: `DEPLOY_HOST`, `DEPLOY_USER`, `DEPLOY_PATH` (e.g.
  `/home/<user>/public_html`), `DEPLOY_KEY` (an SSH private key, preferred) **or** `DEPLOY_PASSWORD`; optional `DEPLOY_PORT`,
  `DEPLOY_KNOWN_HOSTS` (the host's key line from `ssh-keyscan`). Then **Actions → «Qissa Deploy (own host)» → Run workflow**
  (`protocol` sftp/ftps; `switch` **ordered** for shared hosting — hashed files first, `sw.js` last, old builds' files removed — or
  **symlink** for a VPS — a new release folder, then `current` switched in one rename; the server's root must be `DEPLOY_PATH/current`).
  Try `dry_run` first. **Never send passwords, keys or user names in chat or e-mail** — only into GitHub's Secrets screen.
- SSH key: `ssh-keygen -t ed25519 -f qissa_deploy -N ""`; the `.pub` half into cPanel → «SSH Access» → Import → Authorize; the
  private file's text into the `DEPLOY_KEY` secret.

### 5. How updates reach readers
The app is offline-first. What tells a browser a new build exists is the **stamp in `sw.js`** (`const CACHE = 'qissa-v483'`):
no new stamp, no update. So **every release goes through `python3 tools/release.py`** (every gate, then the stamp +1), then a
commit, then the upload. Since v372 the code is named by its content hash (`app-<hash>.js`), so a page can never run with
another build's code, and the new worker stores every file the new page names before it takes over — the first offline launch
after an update is whole. A reader sees the new build on the second launch at the latest (the first opens from the cache at once
and fetches the new one behind it).

**If the app is closed in the middle of an update (v488).** From v488 on, the old build stays whole until the new one is complete, so the
next start works without internet. One step is an exception, the update FROM v487 or older: a reader who closes the app while it is still
loading and then opens it without internet sees one line («the app is not fully downloaded yet») instead of the app. Once there is internet
again it opens by itself. Nothing is lost: progress is kept apart from the app's files.

**The upload picks one of two forms (v375).** It first puts two small probe files on the host and asks for them back the way a browser
does. If both come back byte for byte under the right header, the Brotli form goes up; on any doubt, today's plain form. One line of
the log says which: `== FORM: stored …` or `== FORM: plain … — <why>`. There is nothing to set. The previous build's hashed files stay for
one upload, so a page that was open during the switch still finds its own files.

### 5a. A try of your own: a smaller first download (`stored_form`)
**An update sends only what changed (v491).** The upload compares the live build with the new one by itself and puts the differences into `delta/`;
the reader's device builds the new file from the old one and checks it, and fetches the whole file if anything does not fit. Nothing to do; the log line is `== deltas: …`.

If the files go up in their best-compressed form, a new reader downloads about a quarter less (~8 instead of ~11 MB). The host must then send one small header right, and only a
try on your host can tell:
1. GitHub → the repository → **Actions → «Qissa Deploy (own host)» → Run workflow**.
2. In «Use workflow from» choose the branch `claude/arabic-app-research-ozd58s` (the box is only there).
3. Leave the usual values, tick **`stored_form`**, press **Run workflow**.
4. When it is done, find the line that begins with `== FORM:` in the log. `FORM: stored`: the host passed, the small files are live.
   `FORM: plain — …`: the host did not pass; the site is up as always and no reader notices anything. Send us that line.
5. If it says `stored`: open the site on a phone in a private tab, open a story, then open it once more in flight mode.

To go back, run the same job once more without the tick. Progress and decks stay where they are both ways.

### 6. The checklist before going public
- [ ] `tools/release.py` green, stamp bumped, committed; `tools/web_release.py` + `node tools/web_launch_test.js` green.
- [ ] The domain opens on HTTPS; `http://` goes to `https://`.
- [ ] On a phone: the entrance page, «Open», a story; again in airplane mode.
- [ ] **Privacy page** (`privacy.html`): say that the web app's recording tool uses the **microphone** only when its record button
      is pressed and keeps the recording on the device (today it says, for Android, that the microphone is not used); a **contact**
      e-mail instead of «the address on the store listing». Your wording, your decision.
- [ ] The copyright notice is already in the app (© 2026 Mehmet Beyazıt Mete); the sources' «pending scholarly review» notes stay.

### 7. What to send us
1. **Host kind:** shared (cPanel/Apache — which company) or a VPS (Nginx/Apache)?
2. **Access:** SFTP/SSH, or FTP/FTPS only? The domain's root folder on the server (e.g. `/home/<user>/public_html`).
3. **The domain**, once chosen.
4. The connection details go **into GitHub Secrets, not into chat** — tell us they are in, and we run the workflow with `dry_run` together.

---

### For developers (what the kit does, and the proof)
- `python3 tools/web_release.py` → `dist/qissa-web-v<N>/` (+ `.zip`, `.nginx.conf`, `.headers.json`). The site is
  `tools/build_site.sh`, which the Pages workflow also calls — one definition. Added for an own host: `.htaccess`, `.br`/`.gz` copies.
- **Two forms (v375).** PLAIN: `app-<hash>.js` and `data/d1-<hash>.js` as text (the host compresses them), the stories and tables as
  `data/*-<hash>.bin` (columns, gzip inside, `application/octet-stream`; tools/pack_bodies.js). STORED (`qissa-web-v<N>.b/`,
  tools/stored_br.js): the same files at Brotli 11 under names of their own, `*.b.js` / `*.b.bin`, sent with one `Content-Encoding: br`. The
  plain files are always there; the page, the worker and the entrance page take them when a stored one does not arrive or arrives
  wrong. `tools/deploy_upload.sh` probes, chooses, checks the live page afterwards and puts the plain page back if the check
  fails; `tools/deploy_test.sh` proves it on a local SFTP server and Apache 2.4.58, with six kinds of host.
- **Headers:** MIME (incl. `.webmanifest`, `.wasm`, `.onnx`, `.json`, fonts, `.m4a`); precompressed Brotli → gzip → on-the-fly
  (mod_brotli / mod_deflate; Nginx `brotli_static`/`gzip_static`); `Cache-Control`: `public, max-age=31536000, immutable` for
  `app-<hash>.js` and `data/*-<hash>.js|.bin`, `no-cache` for `sw.js`, every `.html` (the entrance page, the reader, privacy) and the
  manifest, a week for icons and narration, an hour otherwise; HTTPS redirect (localhost exempt) + HSTS; `Options -Indexes`;
  dot-files denied; the worker's scope is its own folder (no `Service-Worker-Allowed`).
- **CSP:** `default-src 'self'; script-src 'self' 'sha256-…'` (the build's five inline scripts by hash — no `unsafe-inline`, no
  eval) `; style-src 'self' 'unsafe-inline'` (the app writes `style=""` attributes) `; img-src/media-src 'self' data: blob:;
  connect-src 'self'; worker-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self'; frame-ancestors 'none'`, plus
  nosniff, `Referrer-Policy`, `Permissions-Policy` (microphone for the page only), `X-Frame-Options`, `COOP`. Re-made per bundle.
- **Proof** (`node tools/web_launch_test.js`, its own server with the bundle's rules, or `--base` a real server): entrance page,
  worker installed and controlling, offline cache warmed, shelf, a story; offline reload and a story; a new build (new code name,
  next stamp) replaces the old — the new code runs, the old cache is gone, the new build works offline; no CSP violation, no
  console error, no failed request. Also run against Apache 2.4.58 with the generated `.htaccess` and Nginx 1.24 with the snippet.
