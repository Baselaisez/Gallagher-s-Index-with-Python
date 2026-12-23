#!/usr/bin/env node
/* pack_bodies.js (v375-WEB) — the hosted copy's story bodies as packs of columns (Pack375 in prototype/reader.html is the reader's side). Only
   pubsplit.py calls it, under QISSA_PACK (build_site.sh sets it); the repository reader, the APK and the smoke suite never use this form.

     node tools/pack_bodies.js build IN.json OUTDIR        → OUTDIR/data/s1-….bin (the base) p<k>-….bin (the packs) o<k>-….bin (one story each); names on stdout
     node tools/pack_bodies.js rebase IN.json [--append]   → tools/pack375/base.gz + plan.json made anew (or: new shared lines added at the end)
     node tools/pack_bodies.js vars IN.json OUTDIR PREFIX  → a file of tables ([[NAME, value], …]) as data/PREFIX-….bin

   IN.json: { "id": {chapters, morph, glossary, about, course351}, … } in the shelf's order, as pubsplit cuts them (chapters and morph are JSON strings).

   WHY A FROZEN BASE. A story used to change its slice of ~2.5 MB; strings shared by the whole shelf would be worse (every pack would depend on every
   story). So the lines that more than one pack uses stand in one base, most used first, kept in the repository (tools/pack375/base.gz) with the plan —
   which story is in which pack. A build only READS them: a changed story changes its own pack, a new one goes to a pack behind the planned ones, the
   base stays the file every returning visitor already has. An old base costs bytes, never correctness: a line it lacks is written in the pack. «rebase»
   renews both, on purpose — a build says when that would save more than 5 %. (v375, 149 stories, gzip: base 0.59 MB, 30 packs 5.90 MB; v485 → v486,
   four new stories and a changed one, 0.30 MB instead of 1.98.)

   Every file is unpacked again with the reader's own code, cut out of prototype/reader.html, and every field of every story compared with what came in;
   the first difference stops the build. A story the columns cannot say goes in as it is. A name is the hash of the TEXT, so another zlib's bytes keep it. */
const fs = require('fs'), path = require('path'), zlib = require('zlib'), crypto = require('crypto'), J = JSON.stringify;
const DIR = path.join(__dirname, 'pack375'), BASE = path.join(DIR, 'base.gz'), PLAN = path.join(DIR, 'plan.json'), READER = path.join(__dirname, '..', 'prototype', 'reader.html');
const LIM = 1.2e6;   // about so many bytes of body JSON … in a pack behind the plan
const die = m => { console.error('pack_bodies: ' + m); process.exit(1); };

function reader(){ const s = fs.readFileSync(READER, 'utf8'), a = s.indexOf('/* <pack375>'), b = s.indexOf('/* </pack375> */'); if (a < 0 || b < a) die('Pack375 is not in reader.html'); return new Function(s.slice(a, b) + ';return Pack375;')(); }
const P5 = reader(), T = P5.T, bare = P5.bare, K = ['punctAfter', 'quoteBefore', 'quoteAfter', 'phrase'];

/* one token → its lines: F the written form, I the iʿrāb (ar, en, tr), G the grammar notes, X the segments, L the rest with its key order */
function token(t){ const f = t.s, std = f && Object.keys(f).join() === 'full,smart,bare' && f.full === f.smart && bare(f.full) === f.bare && Object.values(f).every(v => typeof v === 'string'), i = t.irab;
  const tri = i && Object.keys(i).join() === 'ar,en,tr'; let L = '{', p = []; for (const k in t) { const c = k === 's' ? '\u0010' : k === 'irab' ? '\u0011' : k === 'grammar' ? '\u0012' : k === 'segments' ? '\u0013' : K.includes(k) ? (p.push(J(t[k])), '\u0014') : J(t[k]); L += (L.length > 1 ? ',' : '') + J(k) + ':' + c; }
  return { F: std ? J(f.full) : J(f) ?? '_', I: tri ? [J(i.ar), J(i.en), J(i.tr), ''] : ['', '', '', J(i) ?? '_'], G: J(t.grammar) ?? '_', X: J(t.segments) ?? '_', L: L + '}', p: p.join('\u0005') }; }
function coded(b){   // the fields the columns say exactly
  const c = [-1, -1, -1], o = {}; try { const ch = typeof b.chapters === 'string' && JSON.parse(b.chapters); if (Array.isArray(ch) && J(ch) === b.chapters && ch.every(x => Array.isArray(x.sentences) && x.sentences.every(s => Array.isArray(s.tokens)))) { c[0] = ch.length; o.ch = ch; } } catch (e) {}
  try { const m = typeof b.morph === 'string' && JSON.parse(b.morph); if (m && typeof m === 'object' && !Array.isArray(m) && J(m) === b.morph) { c[1] = Object.keys(m).length; o.M = m; } } catch (e) {}
  if (b.glossary && typeof b.glossary === 'object' && !Array.isArray(b.glossary)) { c[2] = Object.keys(b.glossary).length; o.O = b.glossary; } return { c, o }; }
function lines(b, cb){ const { o } = coded(b); for (const ch of o.ch || []) for (const s of ch.sentences) for (const t of s.tokens) { const x = token(t); cb('F', x.F); cb('I', x.I.join('\n')); cb('G', x.G); cb('X', x.X); cb('L', x.L); } for (const [k, q] of [['M', o.M], ['O', o.O]]) for (const e in q || {}) cb(k, J(e) + ':' + J(q[e])); }
const KIND = ['F', 'I', 'G', 'X', 'L', 'M', 'O'];
const columns = (k, v) => k === 'I' ? [0, 1, 2, 3].map(i => v.map(x => x.split('\n')[i]).join('\n')) : [v.join('\n')];
const tail = B => KIND.flatMap(k => columns(k, B[k]));

function baseText(B){ return ['Q375', ...tail(B), '.'].join('\u0002'); }
function readBase(){ const t = zlib.gunzipSync(fs.readFileSync(BASE)).toString('utf8'); if (!P5.whole(t)) die('tools/pack375/base.gz is not whole'); const b = P5.base(t), B = { text: t, F: b.F, I: b.Ia.map((x, i) => [x, b.Ie[i], b.It[i], b.Ix[i]].join('\n')), G: b.G, X: b.X, L: b.L, M: b.M, O: b.O };
  B.at = {}; for (const k of KIND) B.at[k] = new Map(B[k].map((x, i) => [x, i])); return B; }
const NONE = { at: Object.fromEntries(KIND.map(k => [k, new Map()])) };

function pack(S, ids, B){ const H = [], ex = [], cl = [], cn = [], sl = [], sn = [], en = [], tr = [], pu = [], st = {}; for (const k of KIND) st[k] = { m: new Map(), v: [], r: [], last: new Map(), used: new Set() };
  const ref = (k, x, pk) => { const s = st[k], b = B.at[k].get(x); let i, c; if (b !== undefined) { i = -1 - b; s.used.add(b); c = 3 + 2 * b; } else { i = s.m.get(x); if (i === undefined) { i = s.v.length; s.m.set(x, i); s.v.push(x); c = 0; } else c = 2 * (s.v.length - i); }
    if (c && pk !== undefined && s.last.get(pk) === i) c = 1; if (pk !== undefined) s.last.set(pk, i); s.r.push(c); return i; };
  for (const id of ids) { const b = S[id], { c, o } = coded(b); H.push(J([id, Object.keys(b), c])); for (const k in b) if (!(k === 'chapters' && c[0] >= 0 || k === 'morph' && c[1] >= 0 || k === 'glossary' && c[2] >= 0)) ex.push(J(b[k]));
    for (const ch of o.ch || []) { let h = '{'; for (const k in ch) h += (h.length > 1 ? ',' : '') + J(k) + ':' + (k === 'sentences' ? '[\u0001]' : J(ch[k])); cl.push(h + '}'); cn.push(ch.sentences.length); let q = 0;
      for (const s of ch.sentences) { q++; let l = '{'; for (const k in s) { let v = J(s[k]); if (k === 'tokens') v = '[\u0001]'; else if (k === 'id' && s.id === 's' + q) v = '\u0003'; else if (k === 'translation' && Object.keys(s.translation).join() === 'en,tr') { v = '\u0004'; en.push(J(s.translation.en)); tr.push(J(s.translation.tr)); } l += (l.length > 1 ? ',' : '') + J(k) + ':' + v; } l += '}';
        sl.push(l === '{"id":\u0003,"translation":\u0004,"tokens":[\u0001]}' ? '' : l); sn.push(s.tokens.length);
        for (const t of s.tokens) { const x = token(t), f = ref('F', x.F), i = ref('I', x.I.join('\n'), f); ref('G', x.G, i); ref('X', x.X, f); ref('L', x.L, f); pu.push(x.p); } } }
    for (const [k, q] of [['M', o.M], ['O', o.O]]) for (const e in q || {}) ref(k, J(e) + ':' + J(q[e])); }
  const v = {}; for (const k of KIND) v[k] = st[k].v; return { used: st, text: ['Q375', H.join('\n'), ex.join('\n'), cl.join('\n'), cn.join(), sl.join('\n'), sn.join(), en.join('\n'), tr.join('\n'), pu.join('\n'), ...KIND.map(k => st[k].r.join()), ...tail(v), '.'].join('\u0002') }; }

function check(S, ids, text, base){ const p = P5.open(text, base), got = p.stories.map(s => s[0]); if (J(got) !== J(ids)) die('the pack lost a story');
  p.stories.forEach(([id, keys]) => { if (J(keys) !== J(Object.keys(S[id]))) die(id + ': other fields'); for (const k of keys) { const want = S[id][k], t = p.text(id, k), raw = typeof want === 'string' && k !== 'about' && t !== J(want) ? want : J(want); if (t !== raw) die(id + ' ' + k + ' differs at ' + [...t].findIndex((c, i) => c !== raw[i])); } }); }
const gz = t => zlib.gzipSync(Buffer.from(t, 'utf8'), { level: 9 });
function put(out, pre, text){ if (!P5.whole(text)) die(pre + ' is not whole'); const z = gz(text), n = `data/${pre}-${crypto.createHash('sha256').update(text, 'utf8').digest('hex').slice(0, 10)}.bin`; fs.writeFileSync(path.join(out, n), z); return [n, z.length]; }
function chunks(S, ids){ const o = []; let c = [], n = 0; for (const id of ids) { const w = Buffer.byteLength(J(S[id])); if (c.length && n + w > LIM) { o.push(c); c = []; n = 0; } c.push(id); n += w; } if (c.length) o.push(c); return o; }
function shared(S, packs){ const seen = {}; for (const k of KIND) seen[k] = new Map(); packs.forEach((ids, p) => { for (const id of ids) lines(S[id], (k, x) => { let e = seen[k].get(x); if (!e) seen[k].set(x, e = { n: 0, p: new Set() }); e.n++; e.p.add(p); }); });
  const B = {}; for (const k of KIND) B[k] = [...seen[k]].filter(([, e]) => e.p.size > 1).sort((a, b) => b[1].n - a[1].n).map(x => x[0]); return B; }

const [cmd, IN, OUT, PRE] = process.argv.slice(2); if (!cmd || !IN) die('build | rebase | vars — see the head of the file'); const S = JSON.parse(fs.readFileSync(IN, 'utf8'));
if (cmd === 'vars') { const [n] = put(OUT, PRE, ['Q375', ...S.map(([k, v]) => k + ' ' + J(v)), '.'].join('\u0002')); console.log(J({ name: n })); }
else if (cmd === 'rebase') { const ids = Object.keys(S), app = process.argv.includes('--append') && fs.existsSync(BASE); let plan = app ? JSON.parse(fs.readFileSync(PLAN, 'utf8')).packs.map(p => p.filter(id => S[id])) : [];
  if (app) plan = plan.concat(chunks(S, ids.filter(id => !plan.some(p => p.includes(id))))); else { const N = 30, w = ids.map(id => (S[id].chapters || '').length), all = w.reduce((a, x) => a + x, 0); let c = [], n = 0; ids.forEach((id, i) => { c.push(id); n += w[i]; if (n >= all / N * (plan.length + 1) && plan.length < N - 1) { plan.push(c); c = []; } }); if (c.length) plan.push(c); }
  plan = plan.filter(p => p.length); const B = shared(S, plan); if (app) { const old = readBase(); for (const k of KIND) B[k] = old[k].concat(B[k].filter(x => !old.at[k].has(x))); }
  fs.mkdirSync(DIR, { recursive: true }); fs.writeFileSync(BASE, gz(baseText(B))); fs.writeFileSync(PLAN, '{"note":"which story is in which pack of the hosted copy (tools/pack_bodies.js): only read by a build, renewed by its «rebase»","packs":[\n' + plan.map(p => J(p)).join(',\n') + '\n]}\n'); console.log(`base ${fs.statSync(BASE).size} bytes, ${plan.length} packs`); }
else if (cmd === 'build') { if (!fs.existsSync(BASE)) die('no tools/pack375/base.gz: run «rebase» first'); const B = readBase(), b0 = P5.base(B.text), ids = Object.keys(S), plan = JSON.parse(fs.readFileSync(PLAN, 'utf8')).packs.map(p => p.filter(id => S[id])).filter(p => p.length), had = new Set(plan.flat()), packs = plan.concat(chunks(S, ids.filter(id => !had.has(id)))), used = {}; for (const k of KIND) used[k] = new Set();
  const res = { base: null, packs: [], one: {} }; let sum = 0, big = 0; const add = r => { sum += r[1]; return r[0]; }; res.base = add(put(OUT, 's1', B.text));
  packs.forEach((p, i) => { const r = pack(S, p, B); check(S, p, r.text, b0); for (const k of KIND) r.used[k].used.forEach(x => used[k].add(x)); res.packs.push([add(put(OUT, 'p' + (i + 1), r.text)), p]); });
  ids.forEach((id, i) => { const r = pack(S, [id], NONE); check(S, [id], r.text, null); const [n, z] = put(OUT, 'o' + (i + 1), r.text); res.one[id] = n; big = Math.max(big, z); });
  const F = shared(S, packs), fb = Object.assign({ at: {} }, F); for (const k of KIND) fb.at[k] = new Map(F[k].map((x, i) => [x, i])); const fresh = gz(baseText(F)).length + packs.reduce((a, p) => a + gz(pack(S, p, fb).text).length, 0), idle = KIND.reduce((a, k) => a + B[k].length - used[k].size, 0), over = 100 * (sum / fresh - 1);
  console.error(`pack_bodies: ${ids.length} stories, base + ${packs.length} packs ${sum} bytes gzip (${over.toFixed(1)} % over a fresh base; ${idle} of its lines unused); a story alone at most ${big}` + (over > 5 ? '\npack_bodies: NOTE node tools/pack_bodies.js rebase would save more than 5 % (every visitor then fetches the shelf again once)' : '')); console.log(J(res)); }
else die('unknown: ' + cmd);
