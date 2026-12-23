#!/usr/bin/env node
/* sw_test.js [DIR [OLDDIR]] — the offline cache while a new build arrives (v380-WEB): the real prototype/sw.js and the real BODY341.prune() of the reader run in
 * Node against caches and a server held in memory; no browser, about a second. DIR = another prototype folder (an older build, to see it fail).
 * OLDDIR = the build the learner still has: its own worker and its own prune() are the old side (e.g. the last release's prototype folder).
 *   1  an open page of the old build clears its cache while the new worker is installing, or after it took over: no file of the new build is lost
 *   2  the same with an old page that does not know the guard (v487 and before): the new worker's second look brings back what was cleared
 *   3  the app is closed in the middle of an update: what opens without a network is a page all of whose files are there
 *   4  the same stamp put up again with other content: the page still arrives, after its files
 *   5  the same page again, its files not all there yet (a second visit on a slow line): the worker fetches nothing on its own
 * exit 0 all right, 1 a file missing, 2 the test itself could not run */
'use strict';
const fs = require('fs'), vm = require('vm'), path = require('path');
const DIR = process.argv[2] || path.join(__dirname, '../prototype'), OLD = process.argv[3], B = 'https://x/', T = (f, d) => fs.readFileSync(path.join(d || DIR, f), 'utf8');
const tick = (ms = 0) => new Promise(r => setTimeout(r, ms)), abs = u => new URL(typeof u === 'string' ? u : u.url, B).href;
class Res { constructor(t, o = {}) { this.t = t; this.ok = o.ok !== false; this.status = this.ok ? 200 : 404; this.h = o.type || 'text/javascript'; this.headers = { get: () => this.h }; } clone() { return new Res(this.t, { ok: this.ok, type: this.h }); } async text() { return this.t; } async arrayBuffer() { return new TextEncoder().encode(this.t).buffer; } }
class World { constructor() { this.stores = new Map(); this.net = new Map(); this.online = true; this.slow = null;
    this.caches = { keys: async () => [...this.stores.keys()], delete: async k => this.stores.delete(k), open: async k => { if (!this.stores.has(k)) this.stores.set(k, new Map()); const m = this.stores.get(k);
      const c = { match: async u => { const r = m.get(abs(u)); return r && r.clone(); }, put: async (u, r) => { m.set(abs(u), r); }, keys: async () => [...m.keys()].map(url => ({ url })), delete: async u => m.delete(abs(u)),
        add: async u => { const r = await this.fetch(u); if (!r.ok) throw new TypeError('add ' + abs(u)); m.set(abs(u), r); }, addAll: async us => { const rs = await Promise.all(us.map(u => this.fetch(u))); if (rs.some(r => !r.ok)) throw new TypeError('addAll'); us.forEach((u, i) => m.set(abs(u), rs[i])); } }; return c; } }; }
  async fetch(u) { const k = abs(u); await tick(); if (this.slow) await this.slow(k); if (!this.online) throw new TypeError('offline'); const t = this.net.get(k); return t === undefined ? new Res('', { ok: false }) : new Res(t, { type: /\.html$/.test(k) ? 'text/html' : 'text/javascript' }); }
  worker(src) { const on = {}, self = { location: { origin: 'https://x', href: B + 'sw.js' }, addEventListener: (n, f) => { on[n] = f; }, skipWaiting: async () => {}, clients: { claim: async () => {} } };
    vm.runInNewContext(src, { self, caches: this.caches, fetch: (u, o) => this.fetch(u, o), URL, Set, Promise, console, Uint8Array, String, Response: Res, setTimeout });
    const life = n => { let p; on[n]({ waitUntil: x => { p = x; } }); return p; };
    return { install: () => life('install'), activate: () => life('activate'), get: async u => { let p; on.fetch({ request: { method: 'GET', url: abs(u), mode: 'navigate' }, respondWith: x => { p = x; }, waitUntil: () => {} }); return p; } }; } }
const H = c => c.repeat(10), page = (c, x) => `<script src="app-${H(c)}.js"></script><script>var L=["data/d1-${H(c)}.js"],S={code:["app-2${H(c).slice(1)}.js"],grammar:"data/g1-${H(c)}.${x}",bodies:[["data/${x === 'bin' ? 'p' : 'b'}1-${H(c)}.${x}",["a"]]]}</script>`;
const files = html => [...html.matchAll(/"((?:data|app)[^"]+\.(?:js|bin))"/g)].map(m => m[1]);
const publish = (w, c, v, x, src) => { const html = page(c, x); w.net.set(B + 'reader.html', html); w.net.set(B + 'sw.js', src.replace(/const CACHE = 'qissa-v\d+'/, `const CACHE = 'qissa-v${v}'`)); for (const f of files(html)) w.net.set(B + f, /\.bin$/.test(f) ? 'Q375' : '/*b375*/' + f); for (const m of ['manifest.webmanifest', 'icons/icon-192.png', 'icons/icon-512.png', 'icons/icon-maskable-512.png', 'icons/apple-touch-icon.png']) w.net.set(B + m, '-'); return html; };
const prune = async (w, reader, c, x) => { const i = reader.indexOf('\n  prune(') + 1, e = reader.indexOf('catch (e) {} },\n', i); if (!i || e < 0) throw new Error('no prune() in the reader'); const S = { core: [`data/d1-${H(c)}.js`], grammar: `data/g1-${H(c)}.${x}`, code: [`app-2${H(c).slice(1)}.js`], bodies: [[`data/${x === 'bin' ? 'p' : 'b'}1-${H(c)}.${x}`, ['a']]] };
  const g = { location: { protocol: 'https:', href: B + 'reader.html' }, URL, Set, console, caches: w.caches, document: { scripts: [{ getAttribute: () => `app-${H(c)}.js` }] }, Pack375: { plain: u => u.replace('.b.', '.') } }; g.window = g; g.__qissaSlices341 = S; vm.createContext(g);
  vm.runInContext('({slices:' + JSON.stringify(S.bodies) + ',\n' + reader.slice(i, e) + 'catch (e) {} }}).prune()', g); await tick(20); };
// what a start without a network shows: the stored page, and which of its files are not there
const offline = async (w, wk) => { w.online = false; const r = await wk.get('reader.html').catch(() => null), html = r ? await r.text() : '', miss = []; for (const f of files(html)) { const a = await wk.get(f).catch(() => null); if (!a || !a.ok) miss.push(f); } w.online = true; return html ? { html, miss } : { html, miss: ['reader.html'] }; };
let bad = 0; const say = (n, ok, more) => { console.log((ok ? 'PASS ' : 'FAIL ') + n + (ok || !more ? '' : ' — ' + more)); if (!ok) bad++; };
const begin = async (sw0, x) => { const sw = OLD ? T('sw.js', OLD) : sw0, w = new World(), html = publish(w, 'a', 1, x, sw), v1 = w.worker(w.net.get(B + 'sw.js')); await v1.install(); await v1.activate(); for (const f of files(html)) await v1.get(f); await tick(5); return { w, v1, html }; };
(async () => { const sw = T('sw.js'), reader = T('reader.html', OLD), OLDPRUNE = `\n  prune(){ try { const keep = new Set(this.slices.map(x => new URL(x[0], location.href).href)); for (const x of window.__qissaSlices341.core.concat(window.__qissaSlices341.grammar)) keep.add(new URL(x, location.href).href);\n    caches.open("qissa-data").then(c => c.keys().then(ks => ks.forEach(r => { if (/\\/data\\//.test(r.url) && !keep.has(r.url)) c.delete(r); }))).catch(() => {}); } catch (e) {} },\n`;
  for (const [n, rd, when] of [['1a the old page clears while the new build is being installed', reader, 'half'], ['1b … after the new worker took over', reader, 'after'], ['2 … the old page is v487\'s, which clears everything it does not know', OLDPRUNE, 'half']]) {
    const { w } = await begin(sw, 'js'), html = publish(w, 'b', 2, 'bin', sw), v2 = w.worker(w.net.get(B + 'sw.js')); let held = true, last = files(html).length - 1, seen = 0;
    if (when === 'half') w.slow = async k => { if (/bbbb/.test(k) && held && seen++ === last) { while (held) await tick(2); } };
    const inst = v2.install(); await tick(60); if (when === 'half') { await prune(w, rd, 'a', 'js'); held = false; } await inst; await v2.activate(); if (when !== 'half') await prune(w, rd, 'a', 'js');
    const r = await offline(w, v2); say(n + ': the new build is whole without a network', r.html === html && !r.miss.length, 'missing ' + r.miss.join(' ')); }
  { const { w, v1, html } = await begin(sw, 'js'), next = publish(w, 'b', 2, 'bin', sw); w.slow = async k => { if (/bbbb/.test(k)) await tick(1e6); }; const v2 = w.worker(w.net.get(B + 'sw.js')); v2.install().catch(() => {}); await v1.get('reader.html'); await tick(60); w.slow = null;
    const r = await offline(w, v1); say('3 the app closed in the middle of an update: the next start without a network opens a whole page (' + (r.html === html ? 'the old build' : r.html === next ? 'the new build' : 'none') + ')', !r.miss.length, 'missing ' + r.miss.join(' ')); }
  { const { w, v1 } = await begin(sw, 'js'), html = publish(w, 'c', 1, 'js', sw); await v1.get('reader.html'); await tick(80); const r = await offline(w, v1); say('4 the same stamp with other content: the new page has arrived, with its files', r.html === html && !r.miss.length, 'missing ' + (r.miss.join(' ') || 'the page itself')); }
  { const w = new World(); publish(w, 'a', 1, 'bin', sw); const v1 = w.worker(w.net.get(B + 'sw.js')); await v1.install(); await v1.activate(); w.asked = []; w.slow = async k => { w.asked.push(k.slice(B.length)); }; await v1.get('reader.html'); await tick(60);
    say('5 a second visit while the stories are still loading: the worker asks for the page and nothing beside it', w.asked.join() === 'reader.html', w.asked.join(' ')); }
  console.log(bad ? bad + ' failure(s)' : 'the offline cache stays whole while a new build arrives'); process.exit(bad ? 1 : 0);
})().catch(e => { console.log('sw_test could not run: ' + (e.stack || e)); process.exit(2); });
