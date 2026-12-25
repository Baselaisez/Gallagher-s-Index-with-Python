#!/usr/bin/env node
/* NEW STORIES DO NOT MOVE OLD READINGS (v378-FIX).

The engines keep no dictionary of their own: they read the glossaries and the lines of the shelf. So a new story can change how a sentence of an OLD story is read — a verb gets another
sense, a noun another vowel, a transitive verb loses its object — while every engine is unchanged and every story is right in itself. This tool measures exactly that and nothing else: ONE
page, its engines as they are, reads the sentences of the older shelf (content/eval/shelf_old.json) with no mark, once with the older shelf's stories only and once with all of them, and
compares word by word: the written form with its vowels, the lemma, the sense.

    node tools/old_readings378.js [--reader prototype/reader.html] [--sample N] [--part I/N] [--json OUT] [--judged content/eval/old_readings_judged.json]

--sample N    one sentence in N, by the hash of its key (the suite's short form); --part I/N: the I-th of N equal parts, for the whole shelf in the shared gate
A changed word is judged by the story's own text: «better» (the new answer is the text's, the old one was not), «worse» (the other way round), «both wrong», or «sense» (the same written
word, another sense). «better» and «both wrong» need no hand. A «worse» one, and a «sense» one whose new lemma is not the text's, must stand in the judged list with its verdict and reason;
one that does not is printed and the exit code is 1. A worse word is judged at its
place («story:chapter:sentence:word form»); a changed sense once for the pair («lemma: old sense → new sense», or «old lemma → new lemma»), wherever it occurs. The same file keeps the KNOWN MISSES («known»: words the round's lexicon lost and left lost, by place or as a typed sentence, with the right form). They are read on every run; one
that is read right again must be taken off, and the list may not grow past «known_max»: it can only become shorter. No browser: the page's scripts run in a vm. One child process a shelf, one after the other, under 2 GB each. */
'use strict';
const fs = require('fs'), path = require('path'), vm = require('vm'), cp = require('child_process');
const APP = path.dirname(__dirname), arg = (k, d) => { const i = process.argv.indexOf('--' + k); return i > 0 ? process.argv[i + 1] : d; };
const READER = path.resolve(arg('reader', path.join(APP, 'prototype', 'reader.html'))), OLD = JSON.parse(fs.readFileSync(path.join(APP, 'content', 'eval', 'shelf_old.json'), 'utf8'));

function load() {   /* the page's scripts with no document behind them: the engines are plain classes */
  const h = fs.readFileSync(READER, 'utf8');
  const any = () => new Proxy(function () {}, { get: (t, k) => k === Symbol.toPrimitive ? () => '' : k === Symbol.iterator ? function* () {} : k === 'length' ? 0 : k === 'then' ? undefined : any(), apply: () => any(), construct: () => any(), set: () => true, has: () => false });
  const no = () => 0, store = { getItem: () => null, setItem() {}, removeItem() {} };
  const c = { console, setTimeout: no, clearTimeout: no, setInterval: no, clearInterval: no, requestAnimationFrame: no, requestIdleCallback: no, performance, document: any(), navigator: { userAgent: '', language: 'en', languages: ['en'] },
    location: { hash: '', search: '', href: '', protocol: 'file:' }, localStorage: store, sessionStorage: store, addEventListener() {}, matchMedia: () => ({ matches: false, addEventListener() {}, addListener() {} }), getComputedStyle: () => any(), history: any(),
    MutationObserver: any(), IntersectionObserver: any(), ResizeObserver: any(), speechSynthesis: any(), TextDecoder, TextEncoder, URL, Blob, atob, btoa, fetch: () => new Promise(() => {}), DOMParser: any(), Image: any(), Audio: any(), innerWidth: 400, innerHeight: 800,
    crypto: globalThis.crypto, DecompressionStream: globalThis.DecompressionStream, Response: globalThis.Response, CSS: { supports: () => false, escape: x => x } };
  c.HTMLCanvasElement = function () {}; c.HTMLCanvasElement.prototype.toBlob = null; c.HTMLElement = function () {}; c.Node = function () {}; c.Element = function () {}; c.window = c.self = c.globalThis = c;
  vm.createContext(c);
  for (let q = 0; ;) { const a = h.indexOf('<script>', q); if (a < 0) break; const b = h.indexOf('</script>', a); try { vm.runInContext(h.slice(a + 8, b), c, { timeout: 120000 }); } catch (e) { /* the shell's own drawing stops here; the classes stand */ } q = b; }
  return c;
}
function child(which, sample, part) {
  const c = load(), IN = { old: OLD.stories, which, sample: +sample, i: +part.split('/')[0], n: +part.split('/')[1], known: which === 'all' && fs.existsSync(arg('judged', '')) ? (JSON.parse(fs.readFileSync(arg('judged'), 'utf8')).known || []).map(x => x.at || 'typed:' + x.typed + ':' + x.i) : [] };
  c.__in378 = JSON.stringify(IN);
  const f = function () { const I = JSON.parse(__in378), S = new Set(I.old), nf = x => String(x || '').normalize('NFC'), H = s => { let h = 2166136261; for (const ch of s) h = Math.imul(h ^ ch.codePointAt(0), 16777619); return h >>> 0; };
    if (I.which === 'old') { const keep = STORIES.filter(s => S.has(s.id)); STORIES.splice(0, STORIES.length, ...keep); }   /* before any index is built */
    const out = [], known = {}, n = STORIES.length; let k = 0; const KN = new Set(I.known.map(x => x.replace(/:\d+$/, '')));
    for (const st of STORIES) { if (!S.has(st.id)) continue; for (const ch of st.chapters) for (const s of ch.sentences) { if (Lahn491.any(s)) continue; const key = st.id + ':' + ch.n + ':' + s.id;
      if (KN.has(key)) { let w = []; try { w = DabtEngine.vowel(s.tokens.map(t => stripAr(nf(t.s.full)) + (t.punctAfter || '')).join(' '), 'full').words || []; } catch (e) {} for (const a of I.known) if (a.replace(/:\d+$/, '') === key) known[a] = [nf((w[+a.split(':').pop()] || {}).out), nf((s.tokens[+a.split(':').pop()] || { s: {} }).s.full)]; }
      if (I.sample > 1 ? H(key) % I.sample : k++ % I.n !== I.i) continue;
      const T = s.tokens.map(t => stripAr(nf(t.s.full)) + (t.punctAfter || '')).join(' '); let R = [], V = [];
      try { V = DabtEngine.vowel(T, 'full').words || []; R = SentenceAnalyzer.analyze(T); } catch (e) {}
      const g = st.glossary || {}, same = R.length === s.tokens.length;
      out.push([key, V.map(w => nf(w.out)), R.map(r => nf(r.lemma)), R.map(r => String((r.gloss || {}).en || '')), s.tokens.map(t => nf(t.s.full)), same ? s.tokens.map(t => nf((g[t.lex] || {}).lemma)) : null]); } }
    for (const a of I.known) if (a.startsWith('typed:')) { const [, x, i] = a.split(':'); let w = []; try { w = DabtEngine.vowel(x, 'full').words || []; } catch (e) {} known[a] = [nf((w[+i] || {}).out), null]; }
    return JSON.stringify({ n, known, out }); };
  fs.writeSync(1, vm.runInContext('(' + f.toString() + ')()', c));
}
if (arg('child')) { child(arg('child'), arg('sample', 1), arg('part', '0/1')); process.exit(0); }

const J = path.resolve(arg('judged', path.join(APP, 'content', 'eval', 'old_readings_judged.json'))), JF = fs.existsSync(J) ? JSON.parse(fs.readFileSync(J, 'utf8')) : {}, KNOWN = JF.known || [];
const run = w => { const r = cp.spawnSync(process.execPath, ['--max-old-space-size=1700', __filename, '--child', w, '--reader', READER, '--sample', arg('sample', '1'), '--part', arg('part', '0/1'), '--judged', J], { encoding: 'utf8', maxBuffer: 1 << 29 });
  if (r.status !== 0) throw new Error(w + ': ' + String(r.stderr).slice(-600)); return JSON.parse(r.stdout.slice(r.stdout.indexOf('{"n"'))); };
const A = run('old'), B = run('all'), judged = JF.records || {};
const M = new Map(B.out.map(x => [x[0], x])), rows = [], num = { better: 0, worse: 0, 'both wrong': 0, 'both right': 0, sense: 0 }; let words = 0, okOld = 0, okNew = 0;
const plain = x => x.replace(/[^ء-ي\u064B-\u0652]/g, '').replace(/(ا)\u0652|\u064E(?=ا)|\u0652$/g, '$1');   /* spelling of the text and of the engine: the sukūn of a pause and the fatḥa before an alif are not compared */
for (const a of A.out) { const b = M.get(a[0]); if (!b) throw new Error('sentence missing: ' + a[0]); a[4].forEach((t, i) => { words++; const p = plain(t), x = plain(a[1][i] || ''), y = plain(b[1][i] || ''); if (x === p) okOld++; if (y === p) okNew++;
    if (a[1][i] === b[1][i] && a[2][i] === b[2][i] && a[3][i] === b[3][i]) return;
    const v = x !== y ? (y === p ? 'better' : x === p ? 'worse' : 'both wrong') : 'sense', lem = a[5] ? a[5][i] : '';
    const key = a[0] + ':' + i, r = { key, verdict: v, word: t, old: [a[1][i], a[2][i], a[3][i]], new: [b[1][i], b[2][i], b[3][i]], lemma: lem };
    if (v === 'sense' && lem && b[2][i] === lem) r.verdict = a[2][i] === lem ? 'sense' : 'better';
    num[r.verdict]++; const ask = r.verdict === 'worse' || r.verdict === 'sense' && !(lem && b[2][i] === lem && a[2][i] !== lem); r.id = r.verdict === 'worse' ? key + ' ' + b[1][i] : a[2][i] === b[2][i] ? b[2][i] + ': ' + a[3][i] + ' → ' + b[3][i] : a[2][i] + ' → ' + b[2][i]; if (ask) r.judged = judged[r.id] || null; r.ask = ask; rows.push(r); }); }
const open = [...new Map(rows.filter(r => r.ask && !r.judged).map(r => [r.id, r])).values()], res = { shelf: OLD.release, stories: [A.n, B.n], sentences: A.out.length, words, right: [okOld, okNew], changed: rows.length, verdicts: num, unjudged: open.length, known: KNOWN.length };
const kbad = []; for (const k of KNOWN) { const at = k.at || 'typed:' + k.typed + ':' + k.i, g = (B.known || {})[at]; if (!g || g[1] !== null && plain(g[1]) !== plain(k.word)) kbad.push('known miss not found at its place: ' + at + ' «' + k.word + '»' + (g ? ' (there: ' + g[1] + ')' : '')); else if (plain(g[0]) === plain(k.word)) kbad.push('known miss read right again, take it off the list: ' + at + ' «' + k.word + '»'); }
if (KNOWN.length > (JF.known_max || 0)) kbad.push('the list of known misses has grown: ' + KNOWN.length + ' above ' + JF.known_max);
if (arg('json')) fs.writeFileSync(arg('json'), JSON.stringify({ ...res, rows }, null, 1));
console.log(JSON.stringify(res)); for (const r of open.slice(0, 40)) console.log('unjudged [' + r.id + '] ' + r.key + ' ' + r.verdict + ' «' + r.word + '» ' + r.old.join(' / ') + ' → ' + r.new.join(' / '));
kbad.forEach(x => console.log(x)); process.exit(open.length || kbad.length ? 1 : 0);
