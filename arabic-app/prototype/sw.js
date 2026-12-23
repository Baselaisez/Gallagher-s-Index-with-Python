/**
 * Offline for Qissa.
 *
 * The whole app — shell, stories, grammar, glossaries — is one HTML file (or, in the hosted and Android builds, one page
 * plus a few data/*.js files), so "works offline" is a very short list: those files, the manifest, and the icons. There is
 * no API to fall back to and no runtime data to stale.
 *
 * Bump CACHE whenever reader.html is rebuilt (tools/release.py does). The old cache is deleted on activate, so a stale
 * build cannot outlive a deploy — which matters here more than usual, because the content is baked into the file.
 *
 * (wave 127) CACHE FIRST, refreshed in the background. The reader used to be network-first: every online visit
 * re-downloaded 37 MB before anything painted, and a slow connection meant a slow app. Now a cached copy answers at once
 * and the network copy, when it arrives, is stored for the NEXT launch; a new deploy is therefore one launch late, which
 * the CACHE bump turns into a clean install. A reader who has nothing cached still gets the network.
 */
const CACHE = 'qissa-v487';
// (v341-S) the hosted copy's data slices are named by a hash of their content (data/d1-…js, data/b<k>-…js): one name, one
// content, forever. They live in their own cache that a version bump does not delete, and are answered from it without a
// refresh — so an update re-downloads only the slices whose stories changed. The page prunes the names its build no longer
// lists once every body is in.
const DATA = 'qissa-data';
// (v372-OPS) the code too: pubsplit names it by its hash (app-<10 hex>.js), so it is one of these — answered from DATA, never refreshed
// (v375-WEB) .bin: the packed stories and tables (tools/pack_bodies.js); data/o<k>-….bin is ONE story's own file, for a first tap — kept when fetched,
// never asked for by an install (the packs carry every story), dropped by the page once every pack is in
// .b.js / .b.bin: the same files as stored Brotli, on a host that carries their header (tools/stored_br.js)
const HASHED = /\/(?:data\/[a-z]\d+|app)-[0-9a-f]{10}(?:\.b)?\.(?:js|bin)$/, plain = u => u.replace('.b.', '.');
// the hashed files a page names (its <script src="app-…">, the loader's data/… list)
const named = html => [...new Set([...html.matchAll(/["']((?:data\/[a-np-z]\d+|app)-[0-9a-f]{10}(?:\.b)?\.(?:js|bin))["']/g)].map(m => m[1]))];
// one file of an install. A stored one must read as what it is (its first bytes: /*b375*/ or Q375), else its plain copy is kept beside it
const store = (d, n) => d.match(n).then(hit => hit || (n === plain(n) ? d.add(n) : fetch(n).then(r => r.ok ? r.clone().arrayBuffer().then(b => { const h = String.fromCharCode(...new Uint8Array(b, 0, 8)); if (!/^(\/\*b375\*|Q375)/.test(h)) throw 0; return d.put(n, r); }) : Promise.reject(0)).catch(() => d.match(plain(n)).then(had => had || d.add(plain(n))))));
// (v347) a narration file heard once stays offline: the page keeps it in qissa-narration (Narr347.prime) and plays it from
// a blob; a version bump must not delete that cache, and the worker leaves /narration/ requests to the page.
const NARR = 'qissa-narration';
// (v375-WEB) pictures/<name>-<10 hex>.webp: named by content too, and never part of an install or of the entrance page's download — one is fetched when
// the screen that shows it opens, then kept here over every update. At most PICS_MAX of them: the oldest goes first. Offline and never seen: the
// request fails and the page keeps what it draws by itself.
// (v377-ML) model/: the page fetches these itself (Files377 in reader.html: after the shelf, or when the learner asks; never on data-saver) and keeps them
// here; a version bump leaves them, and the worker only hands out what is kept — it stores nothing of its own accord.
const MODEL = 'qissa-model';
const PICS = 'qissa-pictures', PICS_MAX = 80, PICTURE = /\/pictures\/[a-z0-9-]+-[0-9a-f]{10}\.(?:webp|avif|jpg|png)$/;
const ASSETS = [
  './reader.html',
  './manifest.webmanifest',
  './icons/icon-192.png',
  './icons/icon-512.png',
  './icons/icon-maskable-512.png',
  './icons/apple-touch-icon.png',
];

self.addEventListener('install', event => {
  event.waitUntil(
    caches.keys().then(keys => {
      // (v372-OPS) AN UPDATE IS INSTALLED WHOLE. Activating deletes the old versioned cache, and with it what the old worker had
      // fetched there; a new page whose code was not yet stored then opened offline as a broken page (tools/web_launch_test.js:
      // «Refused to execute script … its MIME type ('text/html')»). So when an older build is cached (an update — a first visit
      // is warmed by the page and the entrance page as before), every hashed file the new page names (its app-<hash>.js, its
      // data slices) is stored before this worker may take over; most are in DATA already, only the changed ones download.
      const update = keys.some(k => /^qissa-v\d+$/.test(k) && k !== CACHE);
      return caches.open(CACHE)
        // addAll is atomic: one 404 and nothing is cached, which is the behaviour
        // we want — a half-cached app is worse than none.
        .then(c => c.addAll(ASSETS).then(() => update ? c.match('./reader.html') : null))
        .then(r => r ? r.text() : '')
        .then(html => caches.open(DATA).then(d => Promise.all(named(html).map(n => store(d, n)))));
    }).then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', event => {
  event.waitUntil(
    caches.keys()
      .then(keys => Promise.all(keys.filter(k => k !== CACHE && k !== DATA && k !== NARR && k !== PICS && k !== MODEL).map(k => caches.delete(k))))
      // (v372-OPS) the code files of older builds leave DATA (the page prunes old data slices itself, not the code)
      .then(() => caches.open(CACHE).then(c => c.match('./reader.html')).then(r => r ? r.text() : ''))
      .then(html => { const keep = named(html).filter(n => /^app-/.test(n)); if (!keep.length) return;
        return caches.open(DATA).then(d => d.keys().then(ks => Promise.all(ks.filter(q => /\/app-[0-9a-f]{10}(?:\.b)?\.js$/.test(q.url) && !keep.some(n => plain(q.url).endsWith('/' + plain(n)))).map(q => d.delete(q))))); })
      .then(() => self.clients.claim())
  );
});

// Cache first; the network refreshes the cache in the background for the next launch.
self.addEventListener('fetch', event => {
  const req = event.request;
  if (req.method !== 'GET' || new URL(req.url).origin !== self.location.origin) return;
  if (new URL(req.url).pathname.includes('/narration/')) return;
  if (/\/model\/[a-z]+-[0-9a-f]{10}\.(?:js|bin)$/.test(new URL(req.url).pathname)) { event.respondWith(caches.open(MODEL).then(c => c.match(req)).then(hit => hit || fetch(req))); return; }
  if (PICTURE.test(new URL(req.url).pathname)) {
    event.respondWith(caches.open(PICS).then(c => c.match(req).then(hit => hit || fetch(req).then(res => {
      if (res && res.ok && /^image\//.test(res.headers.get('content-type') || '')) { const copy = res.clone();
        event.waitUntil(c.put(req, copy).then(() => c.keys()).then(ks => Promise.all(ks.slice(0, Math.max(0, ks.length - PICS_MAX)).map(q => c.delete(q)))).catch(() => {})); }
      return res;
    }))));
    return;
  }
  if (HASHED.test(new URL(req.url).pathname)) {
    event.respondWith(caches.open(DATA).then(c => c.match(req).then(hit => hit || fetch(req).then(res => {
      if (res && res.ok) c.put(req, res.clone());
      return res;
    }))));
    return;
  }
  event.respondWith(
    caches.open(CACHE).then(c => c.match(req).then(hit => {
      const refresh = fetch(req).then(res => {
        if (res && res.ok) c.put(req, res.clone());
        return res;
      });
      if (hit) { refresh.catch(() => {}); return hit; }          // served from the cache; the refresh is for next time
      return refresh.catch(() => c.match('./reader.html'));      // nothing cached yet: the network, or the shell
    }))
  );
});
