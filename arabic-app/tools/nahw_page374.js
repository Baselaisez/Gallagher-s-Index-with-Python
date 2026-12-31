// v374-QWD — the page's record of Nahw374 (the rules of the finished line) and Kalima374 (what a bare word is) for their Python twins
// (qissa_core/core_grammar/nahw/nahw374.py, kalima374.py):
//   node tools/nahw_page374.js qissa_core/tests/fixtures/nahw374_page.json     the probes and every fifth shelf sentence, with its marks and without: each one a rule speaks in, and some it is silent in.
// The facts of a word are written once, less those that are empty; `at` holds what the rules said of it.
const { chromium } = require('playwright-core'); const fs = require('fs'); const path = require('path');
const PROBES = fs.readFileSync(path.join(__dirname, 'nahw_probes374.txt'), 'utf8').split('\n').map(x => x.trim()).filter(x => x && !x.startsWith('#'));
/* (v490) the twelve rules of Nahw376 stand in the same list on the page; they have their own twin and record (tools/rul_page376.js), so they rest while this one is made; so do the causes of Nahw495 (tools/burhan_page495.js) */
const RUN = `((PROBES, step) => { const REST = [...Nahw376.RULES, ...Nahw495.RULES].filter(q => q.on); REST.forEach(q => { q.on = false; }); try { const A = SentenceAnalyzer.analyze, list = PROBES.map(s => ['probe', s]); let k = 0;
  for (const st of STORIES) for (const c of st.chapters || []) for (const s of c.sentences || []) { if (k++ % step) continue; const x = (s.tokens || []).map(t => ((t.s && t.s.full) || '') + (t.p || '')).join(' ').normalize('NFC'); list.push([st.id + ' ' + c.n + ':' + s.id, x]); list.push([st.id + ' ' + c.n + ':' + s.id + ' bare', stripAr(x)]); }
  const lean = o => { const r = {}; for (const f in o) if (o[f] !== false && o[f] !== '' && o[f] !== null) r[f] = o[f]; return r; };
  const out = [], hits = {}, words = {}; let silent = 0;
  for (const [id, x] of list) { Kalima374.off = true; const raw = A.call(SentenceAnalyzer, x), W0 = x.trim().split(/\\s+/), W = W0.length === raw.length ? W0 : null; Kalima374.off = false; const K = [];
    raw.forEach((r, i) => { if (!r || !r.w || r.kind === 'particle' && !/^[وف]?من$/.test(Kalima374.b(r))) return; const y = Kalima374.fact(raw, i, A, W), a = Kalima374.decide(y); if (a) { const f = lean(y); if (Kalima374.take(r, a, y, A)) { words[a.rule] = (words[a.rule] || 0) + 1; K.push([f, a]); } } else if (id === 'probe') K.push([lean(y), null]); });
    const rows = A.call(SentenceAnalyzer, x), at = []; Nahw374.off = true; const R = Nahw374.facts(rows, j => Murib.line(rows, j)).map(r => Object.assign({}, r)); Nahw374.off = false;
    R.forEach((r, i) => { const a = Nahw374.decide(R, i); if (a) { hits[a.rule] = (hits[a.rule] || 0) + 1; at.push([i, a]); } });
    if (at.length || K.length || id === 'probe' || silent++ < 60) out.push({ id, rows: R.map(lean), at, words: K }); }
  const cite = {}; for (const q of Nahw374.RULES) if (!Nahw376.RULES.includes(q) && !Nahw495.RULES.includes(q)) cite[q.id] = [q.cite, q.src]; const src = {}; for (const q of Kalima374.RULES) src[q.id] = q.src;
  return { cite, src, sentences: list.length, hits, words, err: Nahw374.err || Kalima374.err || '', out }; } finally { REST.forEach(q => { q.on = true; }); } })`;
module.exports = { RUN, PROBES };
if (require.main === module) (async () => {
  require('./page_ready')(process.env.SMOKE_READER);   // (v380-SIZE) the page on disk is this tree's
  const b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH }); const p = await b.newPage();
  await p.addInitScript(() => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} });
  await p.goto('file://' + path.resolve(process.env.SMOKE_READER || path.join(__dirname, '../prototype/reader.html')), { waitUntil: 'load', timeout: 600000 });
  await p.waitForFunction(() => typeof STORIES !== 'undefined' && STORIES.length > 10, null, { timeout: 600000, polling: 1000 });
  const R = await p.evaluate(([f, a, s]) => (0, eval)(f)(a, s), [RUN, PROBES, +(process.env.STEP || 5)]); await b.close();
  fs.writeFileSync(process.argv[2], JSON.stringify(R).replace(/\},\{"id"/g, '},\n{"id"') + '\n'); console.log('sentences', R.sentences, 'kept', R.out.length, JSON.stringify(R.hits), JSON.stringify(R.words), R.err);
})();
