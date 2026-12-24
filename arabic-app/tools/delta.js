#!/usr/bin/env node
/* delta.js (v491-SPD) — an update sends only what changed. For every content-named file of a new web bundle (app-<h>.js, data/<x><k>-<h>.js|bin; not the
   stories' own small files, which no install asks for) that has a forerunner in the build before it:
     delta/<oldhash>-<newhash>.bin   the runs both files share, as places in the old one, and the text that is new; gzip inside, no header of the host needed
   and in the bundle's sw.js the line «const DELTA = {};» becomes { new name: old name }. The new build's worker, while it installs itself, looks for the old
   file in the offline cache, fetches the small file, puts the new one together, holds its sha256 against the one the build wrote down, and stores it; at the
   first doubt it fetches the whole file as before (store() in prototype/sw.js). A bundle without all this works as it always did.

     node tools/delta.js PREV BUNDLE     PREV: the bundle that is live now (a folder with its reader.html), or the address of the live site (https://…)
     node tools/delta.js --size PREV BUNDLE   … what an update sends, whole and by deltas; writes nothing
     node tools/delta.js --selftest      a second

   Everything is counted on the UNPACKED bytes: two gzip files of nearly the same text share nothing. Each delta is put together again with the worker's own
   code, cut out of the bundle's sw.js, before it is written; one that is not worth it (over 60 % of the whole file on the host) is left out. */
'use strict';
const fs = require('fs'), path = require('path'), zlib = require('zlib'), crypto = require('crypto');
const sha = b => crypto.createHash('sha256').update(b).digest('hex'), plain = n => n.replace('.b.', '.'), hashOf = n => plain(n).match(/-([0-9a-f]{10})\.(?:js|bin)$/)[1], kind = n => plain(n).replace(/-[0-9a-f]{10}(?=\.)/, '');
const names = html => [...new Set([...html.matchAll(/["']((?:data\/[a-np-z]\d+|app)-[0-9a-f]{10}(?:\.b)?\.(?:js|bin))["']/g)].map(m => plain(m[1])))];
const raw = b => b[0] === 31 && b[1] === 139 ? zlib.gunzipSync(b) : b;
const LINE = /^const DELTA = \{.*\};/m;

// the worker's own way back (prototype/sw.js, between the two marks)
function worker(src){ const a = src.indexOf('/* <delta491>'), b = src.indexOf('/* </delta491> */'); if (a < 0 || b < a) throw new Error('no delta491 in sw.js'); return new Function(src.slice(a, b) + ';return patch491;')(); }

/* the runs. Every STEP-th place of the old text is noted under the 16 bytes that begin there; the new text is walked, the longest of a few candidates is taken
   and grown to both sides. A run that goes on where the last one ended costs a byte, so that place is tried first. */
const WIN = 16, STEP = 4, MIN = 24, BITS = 20;
function runs(o, n){
  const M = (1 << BITS) - 1, head = new Int32Array(1 << BITS).fill(-1), next = new Int32Array(Math.ceil(o.length / STEP)).fill(-1), out = [];
  const h = (b, p) => { let x = 0; for (let i = 0; i < WIN; i += 4) x = Math.imul(x ^ b.readUInt32LE(p + i), 0x9E3779B1) ^ x >>> 15; return (x ^ x >>> 13) & M; };
  for (let p = Math.floor((o.length - WIN) / STEP) * STEP; p >= 0; p -= STEP) { const k = h(o, p); next[p / STEP] = head[k]; head[k] = p; }
  const len = (p, q) => { let l = 0; const e = Math.min(o.length - p, n.length - q); while (l < e && o[p + l] === n[q + l]) l++; return l; };
  let q = 0, from = 0, at = 0;   // q: here in the new text; from: what is not yet said; at: where the last run ended in the old one
  while (q < n.length) { let best = 0, bp = 0;
    const g = at + (q - from); if (g < o.length) { const l = len(g, q); if (l >= 8) { best = l + 8; bp = g; } }   // the same place again, after a small change
    if (q + WIN <= n.length && best < 256) for (let p = head[h(n, q)], c = 0; p >= 0 && c < 48; p = next[p / STEP], c++) { if (best && (p + best >= o.length || o[p + best] !== n[q + best])) continue; const l = len(p, q); if (l > best) { best = l; bp = p; } }
    let l = len(bp, q); if (!best || l < (bp === g ? 8 : MIN)) { q++; continue; }
    while (q > from && bp > 0 && o[bp - 1] === n[q - 1]) { q--; bp--; l++; }
    out.push([q - from, l, bp - at]); q += l; from = q; at = bp + l; }
  out.push([n.length - from, 0, 0]); return out; }

function make(o, n){ const R = runs(o, n), ops = [], lit = []; let q = 0; const v = x => { while (x > 127) { ops.push(x % 128 + 128); x = Math.floor(x / 128); } ops.push(x); };
  for (const [l, c, d] of R) { v(l); v(c); v(d < 0 ? -2 * d - 1 : 2 * d); lit.push(n.subarray(q, q + l)); q += l + c; }
  const headLine = Buffer.from('QD491 ' + JSON.stringify({ size: n.length, sha: sha(n), runs: R.length }) + '\n');
  return zlib.gzipSync(Buffer.concat([headLine, Buffer.from(ops), ...lit]), { level: 9 }); }

/* which old file a new one comes from: the one of its own name (data/p3-…), else — the code files carry no number — the one that shares most with it */
function pairs(N, O, get){ const out = new Map(), left = new Set(O.filter(x => !N.includes(x))), fresh = N.filter(x => !O.includes(x));
  for (const n of fresh) { const same = [...left].filter(o => kind(o) === kind(n)); if (/^data\//.test(n) && same.length === 1) out.set(n, same[0]); }
  const code = fresh.filter(n => /^app-/.test(n)), old = [...left].filter(o => /^app-/.test(o)), marks = b => { const s = new Set(); for (const x of b.toString('latin1').split(/[;{}]/)) if (x.length > 20) s.add(x); return s; }, mo = old.map(o => [o, marks(get('old', o))]), cand = [];
  for (const n of code) { const m = marks(get('new', n)); for (const [o, s] of mo) { let k = 0; for (const x of m) if (s.has(x)) k++; cand.push([k, n, o]); } }
  for (const [k, n, o] of cand.sort((a, b) => b[0] - a[0])) if (k && !out.has(n)) out.set(n, o);   // (two new files may come from one old file)
  return out; }

async function fetched(url, dir){ const base = url.replace(/\/*$/, '/'); const get = async n => { for (let i = 0; ; i++) try { const r = await fetch(base + n, { signal: AbortSignal.timeout(60000) }); if (!r.ok) throw new Error(n + ' ' + r.status); return Buffer.from(await r.arrayBuffer()); } catch (e) { if (i >= 2) throw e; } };
  const html = (await get('reader.html')).toString('utf8'), L = names(html); if (!L.length) throw new Error('the page at ' + base + ' names no file of the app'); fs.mkdirSync(path.join(dir, 'data'), { recursive: true }); fs.writeFileSync(path.join(dir, 'reader.html'), html);
  for (const n of L) fs.writeFileSync(path.join(dir, n), await get(n)); return dir; }

async function release(prev, site, dry){ const tmp = /^https?:/.test(prev) ? fs.mkdtempSync(path.join(require('os').tmpdir(), 'qissa-live-')) : null;
  try { if (tmp) prev = await fetched(prev, tmp);
    const page = d => names(fs.readFileSync(path.join(d, 'reader.html'), 'utf8')), N = page(site), O = page(prev).filter(n => fs.existsSync(path.join(prev, n))), C = {}, get = (w, n) => C[w + n] || (C[w + n] = raw(fs.readFileSync(path.join(w === 'old' ? prev : site, n))));
    const sw = path.join(site, 'sw.js'), src = fs.readFileSync(sw, 'utf8'), back = worker(src), { host } = require('./site_size.js'); if (!LINE.test(src)) throw new Error('no line «const DELTA = {};» in sw.js');
    if (!O.length) throw new Error('none of the files of the build before are in ' + prev); if (N.every(n => O.includes(n))) return { rows: [], whole: 0, sent: 0, html: 0, files: N.length, kept: N.length, deltas: 0 };   // the same build again: what it has stays
    // (a precompressed copy beside sw.js, web_release.py --precompressed, must say the same)
    const put = m => { const t = Buffer.from(src.replace(LINE, () => 'const DELTA = ' + JSON.stringify(m) + ';')); fs.writeFileSync(sw, t); if (fs.existsSync(sw + '.gz')) fs.writeFileSync(sw + '.gz', zlib.gzipSync(t, { level: 9 })); if (fs.existsSync(sw + '.br')) fs.writeFileSync(sw + '.br', zlib.brotliCompressSync(t)); };
    const P = pairs(N, O, get), map = {}, rows = []; if (!dry) { fs.rmSync(path.join(site, 'delta'), { recursive: true, force: true }); put({}); }
    for (const n of N) { if (O.includes(n)) continue; const file = fs.readFileSync(path.join(site, n)), whole = /\.bin$/.test(n) ? file.length : await host(file), o = P.get(n); let sent = whole, z = null;
      if (o && sha(get('new', n)).startsWith(hashOf(n))) { z = make(get('old', o), get('new', n)); const r = back(get('old', o), zlib.gunzipSync(z)); if (sha(Buffer.from(r.out)) !== sha(get('new', n)) || r.sha !== sha(get('new', n))) throw new Error(n + ': the worker\'s own code does not give the file back');
        if (z.length < whole * .6) { sent = z.length; map[n] = o; if (!dry) { fs.mkdirSync(path.join(site, 'delta'), { recursive: true }); fs.writeFileSync(path.join(site, 'delta', hashOf(o) + '-' + hashOf(n) + '.bin'), z); } } }
      rows.push([n, map[n] || '', whole, sent]); }
    if (!dry && Object.keys(map).length) put(map);
    const sum = k => rows.reduce((a, r) => a + r[k], 0), html = await host(fs.readFileSync(path.join(site, 'reader.html')));
    return { rows, whole: sum(2), sent: sum(3), html, files: N.length, kept: N.length - rows.length, deltas: Object.keys(map).length };
  } finally { if (tmp) fs.rmSync(tmp, { recursive: true, force: true }); } }

function selftest(){ const back = worker(fs.readFileSync(path.join(__dirname, '../prototype/sw.js'), 'utf8')); let seed = 7, bad = 0; const rnd = k => (seed = Math.imul(seed, 1103515245) + 12345 >>> 0) % k, say = (n, ok, m) => { console.log((ok ? 'PASS ' : 'FAIL ') + 'delta: ' + n + (ok ? '' : ' — ' + m)); if (!ok) bad++; };
  const words = Array.from({ length: 400 }, (_, i) => 'كَلِمَة' + i * 7 + 'word'.repeat(1 + i % 3)), text = k => Buffer.from(Array.from({ length: k }, () => words[rnd(400)]).join(' ')), A = text(20000), cat = (...x) => Buffer.concat(x);
  for (const [n, o, w, most] of [['the same text', A, A, 200], ['a word put in', A, cat(A.subarray(0, 90001), Buffer.from('جَدِيد'), A.subarray(90001)), 220], ['two halves changed places', A, cat(A.subarray(100000), A.subarray(0, 100000)), 260], ['a piece gone, one doubled', A, cat(A.subarray(0, 5000), A.subarray(70000), A.subarray(0, 3000)), 260],
    ['nothing in common', A, crypto.createHash('sha512').update('x').digest(), 400], ['from an empty file', Buffer.alloc(0), text(50), 1e4], ['to an empty file', A, Buffer.alloc(0), 200], ['shorter than a window', Buffer.from('abc'), Buffer.from('abcd'), 200]]) { const z = make(o, w), r = back(o, zlib.gunzipSync(z)); say(n + ' (' + z.length + ' bytes)', Buffer.from(r.out).equals(w) && r.sha === sha(w) && z.length <= most, z.length + ' bytes'); }
  const z = zlib.gunzipSync(make(A, cat(A, A.subarray(0, 999)))), no = (n, f) => { let e = null; try { const r = f(); e = sha(Buffer.from(r.out)) === r.sha ? null : 'hash'; } catch (x) { e = x; } say(n + ' is refused', !!e, 'it gave a file'); };
  no('a delta cut short', () => back(A, z.subarray(0, z.length - 1))); no('a delta for another file', () => back(A.subarray(1), z)); no('a page in its place', () => back(A, Buffer.from('<!doctype html>'))); no('a run past the end of the old file', () => back(A.subarray(0, 5000), z)); return bad ? 1 : 0; }

module.exports = { make, names, raw, sha, hashOf, release };
if (require.main === module) (async () => { const a = process.argv.slice(2), dry = a[0] === '--size'; if (a[0] === '--selftest') return selftest(); if (dry) a.shift(); if (a.length !== 2 || a[0].startsWith('-')) { console.error('usage: delta.js [--size] PREV BUNDLE | --selftest'); return 2; }
  const t0 = Date.now(), r = await release(a[0], path.resolve(a[1]), dry); if (dry) for (const [n, o, w, s] of r.rows) console.log(`${n}  ${w}  ${o ? 'delta ' + s : 'whole'}`);
  console.log(`${r.deltas} of ${r.rows.length} changed files as deltas (${r.kept} of ${r.files} unchanged): an update sends ${r.sent + r.html} bytes, ${r.html} of them reader.html; without deltas ${r.whole + r.html}; ${((Date.now() - t0) / 1000).toFixed(1)} s`); return 0; })().then(c => process.exit(c), e => { console.error('delta.js: ' + (e.stack || e)); process.exit(1); });
