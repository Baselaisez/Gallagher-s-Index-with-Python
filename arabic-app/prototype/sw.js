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
const CACHE = 'qissa-v492';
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
// an answer that is a web page is no file of ours, whatever its name: a host's «please wait» page with status 200 must not stay in the cache under a hashed name
const isPage = r => /text\/html/.test(r.headers.get('content-type') || '');
const addFile = (d, n) => fetch(n).then(r => { if (!r.ok || isPage(r)) throw new TypeError('not a file ' + n); return d.put(n, r); });
// one file of an install, whole. A stored one must read as what it is (its first bytes: /*b375*/ or Q375), else its plain copy is kept beside it
const reads = r => r.clone().arrayBuffer().then(b => b.byteLength > 8 && /^(\/\*b375\*|Q375)/.test(String.fromCharCode(...new Uint8Array(b, 0, 8))));
const whole = (d, n) => (n === plain(n) ? addFile(d, n) : fetch(n).then(r => r.ok ? reads(r).then(ok => { if (!ok) throw 0; return d.put(n, r); }) : Promise.reject(0)).catch(() => d.match(plain(n)).then(had => had || addFile(d, plain(n)))));
/* (v491-SPD) AN UPDATE SENDS ONLY WHAT CHANGED. tools/delta.js, at release time, writes here which file of the build before each new one comes from
   ({} : it has not run, every file is fetched whole), and puts delta/<old hash>-<new hash>.bin on the host: the runs both share, and the text that is new. A
   delta is gzip INSIDE the file, so no header of the host's is needed. The old file is taken from the offline cache, the new one is put together from the two,
   and only when its sha256 is the one the build wrote down is it stored — under the new name, in the form the page reads: code as text, a pack as gzip. The
   old file not there, no delta on the host, a cut one, another file's, a browser that cannot unpack: the whole file is fetched, as before. */
const DELTA = {};
/* <delta491> (tools/delta.js proves every delta with this very function) */
const patch491 = (old, d) => { let p = d.indexOf(10) + 1, h = null; const line = p && p < 300 ? new TextDecoder().decode(d.subarray(0, p)) : ''; if (!line.startsWith('QD491 ')) throw new Error('no delta'); h = JSON.parse(line.slice(6));
  const num = () => { let x = 0, f = 1; for (;;) { const b = d[p++]; if (b === undefined) throw new Error('cut short'); x += (b & 127) * f; if (b < 128) return x; f *= 128; } };
  const ops = new Float64Array(h.runs * 3); for (let i = 0; i < ops.length; i++) ops[i] = num();
  const out = new Uint8Array(h.size); let q = 0, at = 0; for (let i = 0; i < ops.length; i += 3) { const lit = ops[i], run = ops[i + 1], z = ops[i + 2];   // new text, then a run of the old one, its place counted from the end of the last run
    if (p + lit > d.length || q + lit + run > h.size) throw new Error('cut short'); out.set(d.subarray(p, p + lit), q); p += lit; q += lit; if (!run) continue;
    at += z % 2 ? -(z + 1) / 2 : z / 2; if (at < 0 || at + run > old.length) throw new Error('not of this file'); out.set(old.subarray(at, at + run), q); q += run; at += run; }
  if (q !== h.size || p !== d.length) throw new Error('not whole'); return { out, sha: h.sha }; };
/* </delta491> */
const through = async (b, T) => new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new T('gzip'))).arrayBuffer());
const opened = async r => { const b = new Uint8Array(await r.arrayBuffer()); return b[0] === 31 && b[1] === 139 ? through(b, DecompressionStream) : b; };
const hash10 = n => plain(n).match(/-([0-9a-f]{10})\./)[1], stored = n => n.replace(/\.(js|bin)$/, '.b.$1');
let line491 = Promise.resolve();   // one file at a time is put together: a phone holds one pack open, not forty
const rebuilt = async (d, n) => { const to = plain(n), twin = n === to ? stored(n) : to, mate = await d.match(twin), from = mate ? to : DELTA[to]; if (!from || typeof DecompressionStream !== 'function' || typeof CompressionStream !== 'function') throw new Error('no delta');
  const had = mate || await d.match(from) || await d.match(stored(from)); if (!had) throw new Error('the old file is not here');
  let z = null; if (!mate) { const res = await fetch('delta/' + hash10(from) + '-' + hash10(to) + '.bin'); if (!res.ok || isPage(res)) throw new Error('no delta on the host'); z = new Uint8Array(await res.arrayBuffer()); }   // (mate: the very same file, kept in the host's other form: nothing to fetch)
  const mine = line491.catch(() => {}).then(async () => { let old = await opened(had); const say = new TextDecoder().decode(old.subarray(0, 8)) === '/*b375*/'; if (say) { let e = old.length - 2; while (e > 0 && old[e] !== 10) e--; old = old.subarray(8, e); }   // (the stored form of a script: its first mark and its last line are not the file's)
    const { out, sha } = mate ? { out: old } : patch491(old, z[0] === 31 ? await through(z, DecompressionStream) : z), got = [...new Uint8Array(await crypto.subtle.digest('SHA-256', out))].map(x => x.toString(16).padStart(2, '0')).join('');
    if ((sha && got !== sha) || !got.startsWith(hash10(to))) throw new Error('not the file');
    const js = /\.js$/.test(to), body = js ? n === to ? [out] : ['/*b375*/', out, '\n;(window.__b375=window.__b375||{})[' + JSON.stringify(n) + ']=1;\n'] : [n === to ? await through(out, CompressionStream) : out];
    await d.put(n, new Response(new Blob(body), { headers: { 'Content-Type': js ? 'text/javascript; charset=utf-8' : 'application/octet-stream', 'X-Qissa-Delta': '1' } })); });
  line491 = mine; return mine; };
const store = (d, n) => d.match(n).then(hit => hit || rebuilt(d, n).catch(() => whole(d, n)));
// which of the files a page names are not in the cache (neither as named nor as the plain copy)
const lacks = async (d, html, list) => { const out = []; for (const n of list || named(html)) if (!(await d.match(n)) && (n === plain(n) || !(await d.match(plain(n))))) out.push(n); return out; };
// (v491-SPD) what an update brings. On a metered line the page may have loaded only a few stories (BODY341.thin): the update then brings the code, the core
// slice, and the new form of the files the device has; the page offers the rest, as before. On a normal line, or where the browser says nothing: every file.
const metered491 = () => { const c = self.navigator && self.navigator.connection; return !!(c && (c.saveData || /cellular/.test(c.type || '') || /(^|-)[23]g$/.test(c.effectiveType || ''))); };
const due491 = async (d, html) => { const all = named(html); if (!metered491()) return all; const part = u => (/data\/[a-z]\d+(?=-)/.exec(u) || [''])[0], had = new Set((await d.keys()).map(r => part(r.url))); return all.filter(n => /^(?:app-|data\/d)/.test(n) || had.has(part(n))); };
// (v380-WEB) THE REFRESHED PAGE WAITS FOR ITS FILES. The background refresh used to put a new build's reader.html into this build's cache at once; on a
// slow line, or when the app was closed then, the next start without a network opened a page whose code was not there. Now a page is stored only when
// every file it names is stored. If some are missing, a new build is out: its own worker brings them, page and files together. Only when the stamp on
// the server is still this worker's (the same build put up again with other content) are they fetched here, before the page.
// · the same page again (the usual start): nothing to do. Its files are the page's own business, a half-loaded shelf is not fetched twice;
// · a page that names no file where the stored one does is not the app (a host's «checking your browser»);
// · the page is held back only while the STORED one is whole: after a first visit that was cut off the new page is taken at once, as before v488.
const keepPage = async (c, req, res) => { const html = await res.clone().text(), had = await c.match(req).then(r => r ? r.text() : '');
  if (html === had || (named(had).length && !named(html).length)) return;
  const d = await caches.open(DATA), gone = await lacks(d, html);
  if (gone.length && !(await lacks(d, had)).length) { const w = await fetch('./sw.js', { cache: 'no-cache' }).then(r => r.ok ? r.text() : ''); if (!w.includes("const CACHE = '" + CACHE + "'")) return;
    await Promise.all(gone.map(n => store(d, n))); if ((await lacks(d, html)).length) return; }
  await c.put(req, res); };
// (v347) a narration file heard once stays offline: the page keeps it in qissa-narration (Narr347.prime) and plays it from
// a blob; a version bump must not delete that cache, and the worker leaves /narration/ requests to the page.
const NARR = 'qissa-narration';
// (v375-WEB) pictures/<name>-<10 hex>.webp: named by content too, and never part of an install or of the entrance page's download — one is fetched when
// the screen that shows it opens, then kept here over every update. At most PICS_MAX of them: the oldest goes first. Offline and never seen: the
// request fails and the page keeps what it draws by itself.
// (v377-ML) model/: the page fetches these itself (Files377 in reader.html: after the shelf, or when the learner asks; never on data-saver) and keeps them
// here; a version bump leaves them, and the worker only hands out what is kept — it stores nothing of its own accord.
const MODEL = 'qissa-model';
const PICS = 'qissa-pictures', PICS_MAX = 140, PICTURE = /\/pictures\/[a-z0-9-]+-[0-9a-f]{10}\.(?:webp|avif|jpg|png)$/;
const ASSETS = [
  './reader.html',
  './manifest.webmanifest',
  './icons/icon-192.png',
  './icons/icon-512.png',
  './icons/icon-maskable-512.png',
  './icons/apple-touch-icon.png',
  './icons/favicon.svg',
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
        .then(html => caches.open(DATA).then(async d => {
          const due = await due491(d, html); await Promise.all(due.map(n => store(d, n)));
          // (v380-WEB) a page of v487 or before that is still open clears every name it does not know: its own prune, once, when its last story is in.
          // So the list is gone through again, and what has vanished is fetched; while such a page is open the looks lie 8 s apart, 24 s at most, and end
          // as soon as the clearing has been seen. (From v488 on a page keeps the new build's files: one look.) Never in activate: a start would wait there.
          const blind = keys.some(k => /^qissa-v\d+$/.test(k) && k !== CACHE && +k.slice(7) < 488), pause = ms => new Promise(r => setTimeout(r, ms));
          for (let i = 0, seen = false; i < 4; i++) { const gone = await lacks(d, html, due);
            if (gone.length) { seen = true; await Promise.all(gone.map(n => store(d, n))); await pause(1000); continue; }
            if (seen || !blind || i === 3 || !(await self.clients.matchAll({ type: 'window', includeUncontrolled: true })).length) break;
            await pause(8000); }
        }));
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
    // (v491-SPD) a stored form whose plain copy lies here is made from it, not fetched; and one that arrives as noise (a host that lost its label) is
    // handed to the page, which then asks for the plain name — but it is never kept: every start after it would have met the noise again
    const n = req.url.slice(new URL('./', self.location.href).href.length), b = n !== plain(n);
    event.respondWith(caches.open(DATA).then(c => c.match(req).then(async hit => { if (hit) return hit;
      if (b && await c.match(plain(n))) { try { await rebuilt(c, n); const made = await c.match(req); if (made) return made; } catch (e) {} }
      const res = await fetch(req); if (res && res.ok && !isPage(res)) { const copy = res.clone(); if (!b) c.put(req, copy); else event.waitUntil(reads(copy).then(ok => ok && c.put(req, copy)).catch(() => {})); }
      return res; })));
    return;
  }
  event.respondWith(
    caches.open(CACHE).then(c => c.match(req).then(hit => {
      const refresh = fetch(req).then(res => {
        if (res && res.ok) { const copy = res.clone(); if (hit && isPage(res)) keepPage(c, req, copy).catch(() => {}); else c.put(req, copy); }
        return res;
      });
      if (hit) { refresh.catch(() => {}); return hit; }          // served from the cache; the refresh is for next time
      return refresh.catch(() => c.match('./reader.html'));      // nothing cached yet: the network, or the shell
    }))
  );
});
