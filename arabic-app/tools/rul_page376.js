// v376-RUL — the page's record of its v376-RUL block (Rasm376, Harf376, Kalima376, Nahw376, Isnad376, Dabt376, Shakl376) for the Python twins of
// qissa_core/core_grammar/nahw/rul376/:
//   node tools/rul_page376.js qissa_core/tests/fixtures/rul376_page.json [reader.html]     the probes and every STEP-th shelf sentence, with its marks and without
// Each class is caught at its own door: what went in, what came out, and what it asked of the lexicon meanwhile (`oracle`).
const { chromium } = require('playwright-core'); const fs = require('fs'); const path = require('path');
const PROBES = fs.readFileSync(path.join(__dirname, 'rul_probes376.txt'), 'utf8').split('\n').map(x => x.trim()).filter(x => x && !x.startsWith('#'));
const RUN = `((PROBES, step) => {
  const Q = {}, out = { rasm: [], harf: [], kalima: [], nahw: [], word: [], asl: [], ends: [] }, seen = {}, quiet = {}; let sec = null, probe = false;
  const say = (n, k, v) => { if (sec) (Q[n] = Q[n] || {})[k] = v === undefined ? null : v; return v; };
  const keep = (k, input, rec, changed) => { const h = JSON.stringify(input); if ((seen[k] = seen[k] || new Set()).has(h)) return; if (!changed && !probe) { quiet[k] = (quiet[k] || 0) + 1; if (quiet[k] > 25) return; } seen[k].add(h); out[k].push(rec); };
  const undo = [], rest = Nahw495.RULES.filter(q => q.on), wrap = (o, f, w) => { const a = o[f]; o[f] = function () { return w.call(this, a, [].slice.call(arguments)); }; undo.push(() => { o[f] = a; }); };
  rest.forEach(q => { q.on = false; }); undo.push(() => rest.forEach(q => { q.on = true; }));   /* (v495) the causes asked before these have their own twin and record (tools/burhan_page495.js) */
  const at = (name, f) => { const s = sec; sec = name; try { return f(); } finally { sec = s; } };
  const cellOf = c => c ? Object.assign({ tense: c.tense || '', i: c.i === undefined ? null : c.i, form: String(c.form || '') }, c.shape138 ? { shape138: true } : {}) : null;
  const noun = n => n ? { lemma: n.lemma || null, pos: String(n.pos || ''), gloss: !!n.gloss, root: n.root || null, masdar: !!n.verbal || /ma[sṣ]dar|verbal noun|\\badverb|in truth|\\b\\w+ing\\b/i.test(String((n.gloss || {}).en || '')), plural: /plural/i.test(String((n.gloss || {}).en || '')) } : null;
  wrap(RootFinder, 'fromCorpus', function (a, g) { const f = a.apply(this, g); if (sec === 'harf') say('tense', g[0], f && f.cell ? String(f.cell.tense || '') : ''); if (sec === 'kalima') say('fromCorpus', g[0], f && f.cell ? cellOf(f.cell) : null); return f; });
  wrap(RootFinder, 'nounFromCorpus', function (a, g) { const n = a.apply(this, g); if (sec === 'kalima') say('nounFromCorpus', g[0], noun(n)); return n; });
  wrap(RootFinder, 'cellsAll', function (a, g) { const r = a.apply(this, g); if (sec === 'dabt') { let c = null; try { c = (r || []).map(c => String((c.cell || c).form || '')).find(f => /\\u064F\\u0651?$/.test(f.normalize('NFC'))); } catch (e) {} say('rafForm', g[0], c || null); } return r; });
  wrap(DabtEngine, 'lex', function (a, g) { const l = a.apply(this, g); if (sec === 'harf') say('pos', g[0], String((l || {}).pos || '')); if (sec === 'kalima') say('lex', g[0], noun(l)); if (sec === 'dabt') say('lexLemma', g[0], l ? { pos: String(l.pos || ''), lemma: String(l.lemma || '') } : null); return l; });
  wrap(Dabt376, 'two', function (a, g) { const c = a.apply(this, g); if (sec === 'dabt') say('two', g[0], !!c); return c; });
  wrap(Isnad376, 'nameLex', function (a, g) { const c = a.apply(this, g); if (sec === 'dabt') say('nameLex', g[0], !!c); return c; });
  wrap(DabtEngine, 'closedClass', function (a, g) { const c = a.apply(this, g); if (sec === 'harf' || sec === 'dabt') say('closed', g[0], !!c); return c; });
  wrap(Fil371, 'verbLike', function (a, g) { const v = at(null, () => a.apply(this, g)); if (sec === 'harf') say('verbLike', g[0], !!v); return v; });
  wrap(Fil371, 'nounLex', function (a, g) { const v = at(null, () => a.apply(this, g)); if (sec === 'harf') say('nounLex', g[0], !!v); return v; });
  wrap(Fil371, 'derive', function (a, g) { const v = at(null, () => a.apply(this, g)); if (sec === 'harf') say('derive', g[0], [...new Set((v || []).map(c => String(c.tense || '')))]); return v; });
  wrap(Isnad376, 'verdict', function (a, g) { const v = at(null, () => a.apply(this, g)); say('verdict', String(g[0]), { sure: !!v.sure, barred: !!v.barred, propn: v.propn === true }); return v; });
  wrap(Kalima376, 'one', function (a, g) { const v = at(null, () => a.apply(this, g)); say('one', g[0], v ? { cell: cellOf(v.cell), enc: v.enc || null, lemma: v.lemma || null } : null); return v; });
  const text = a => typeof a === 'string' ? a : String((a && a.out) || a), word = x => ({ w: x.w, out: x.out === undefined ? null : x.out, k: x.k || null, rule: x.rule || null, alts: Array.isArray(x.alts) ? x.alts.map(text) : null });
  const said = r => (Array.isArray(r.notes) ? r.notes : []).map(z => String((z || {}).en || '')), noted = r => said(r).some(z => Kalima376.NOTE.test(z)), own = r => r.asl378 ? (r.__naat376 ? 'naat' : 'own') : null;
  const shown = v => v.words.map(x => [x.out === undefined ? null : x.out, x.k || null, x.rule || null]), row = r => r && r.w ? { w: r.w, kind: String(r.kind || '').split(' ')[0], cell: cellOf(r.cell), enc: r.enc ? String(r.enc) : null, gloss: !!r.gloss, lemma: r.lemma || null, root: r.root || null, pk: r.pk || null, al: !!r.al, ...(r.enc || noted(r) ? { alam: !!r.alam, seg: Array.isArray(r.seg) ? r.seg.map(String) : null, notes: said(r) } : {}) } : { w: '' };
  const after = r => r && r.w ? [String(r.kind || '').replace(/^(verb|particle).*/, '$1').split(' ')[0], cellOf(r.cell), r.enc ? String(r.enc) : null, r.by376 || null, own(r)] : null;
  wrap(Rasm376, 'text', function (a, g) { const o = a.apply(this, g); keep('rasm', g[0], [g[0], o], o !== g[0]); return o; });
  wrap(Harf376, 'pre', function (a, g) { const o = at('harf', () => a.apply(this, g)); keep('harf', g, [g[0], g[1], o], o !== g[1]); return o; });
  wrap(Kalima376, 'asl', function (a, g) { const b = row(g[0]), w = [b, g[1].k, g[1].b, g[1].bare, g[1].w], o = a.apply(this, g), r = g[0]; if (b.notes) keep('asl', w, { at: w, out: [!!o, r.enc ? String(r.enc) : null, r.root || null, r.lemma || null, (r.seg || []).length, said(r)] }, o || said(r).length !== b.notes.length); return o; });
  wrap(Kalima376, 'zarfJumla', function (a, g) { const o = a.apply(this, g); if (o) { const z = o.z; say('zarf', o.v, { kind: String(z.kind || '').split(' ')[0], cell: cellOf(z.cell), enc: z.enc ? String(z.enc) : null }); } return o; });
  wrap(Kalima376, 'pass', function (a, g) { const b = g[0].map(row), o = at('kalima', () => a.apply(this, g)); keep('kalima', b, { rows: b, out: g[0].map(after) }, g[0].some(r => r && (r.by376 || r.asl378))); return o; });
  let W = null; wrap(Isnad376, 'apply', function (a, g) { const v = g[0]; W = { words: v.words.map(word), rows: thin(v) }; const o = at('isnad', () => a.apply(this, g)); W.isnad = shown(v); return o; });
  wrap(Dabt376, 'apply', function (a, g) { const o = at('dabt', () => a.apply(this, g)); W.text = g[1]; W.dabt = shown(g[0]); return o; });
  wrap(Shakl376, 'apply', function (a, g) { const o = a.apply(this, g); W.shakl = shown(g[0]); const b = JSON.stringify(W.words.map(x => [x.out, x.k, x.rule])); keep('word', W.words, W, b !== JSON.stringify(W.shakl)); return o; });
  const thin = v => (v.rows || []).map(r => ({ kind: String((r || {}).kind || ''), cell: r && r.cell ? { tense: r.cell.tense || '' } : null, enc: r && r.enc ? String(r.enc) : null, ...(r && r.by376 ? { by376: r.by376 } : {}), ...(r && r.alam ? { alam: true } : {}), ...(r && r.root && /^[وفبلك]/.test(String(r.root)) ? { root: String(r.root) } : {}) }));
  wrap(Dabt376, 'endings', function (a, g) { const E = { words: g[0].words.map(word), rows: thin(g[0]) }, b = JSON.stringify(shown(g[0])); const o = at('dabt', () => a.apply(this, g)); E.out = shown(g[0]); keep('ends', E.words, E, b !== JSON.stringify(E.out)); return o; });
  const list = PROBES.flatMap(s => /[\\u064B-\\u0652]/.test(s) ? [['probe', s]] : [['probe', s], ['typed', s]]); let k = 0; for (const st of STORIES) for (const c of st.chapters || []) for (const s of c.sentences || []) { if (k++ % step) continue; const x = (s.tokens || []).map(t => ((t.s && t.s.full) || '') + (t.p || '')).join(' ').normalize('NFC'); list.push([st.id + ' ' + c.n + ':' + s.id, x]); list.push(['bare', stripAr(x)]); }
  const lean = o => { const r = {}; for (const f in o) if (o[f] !== false && o[f] !== '' && o[f] !== null) r[f] = o[f]; return r; }, hits = {}, once = new Set() /* (v495) a sentence that stands twice in the list is kept once, so it is counted once */, mine = new Set(Nahw376.RULES.map(q => q.id));
  for (const [id, x] of list) { probe = id !== 'bare' && !/ \d/.test(id); let tv = null; if (id === 'typed') { try { tv = Typed368.pre(x); } catch (e) {} if (!tv) continue; } const rows = SentenceAnalyzer.analyze(tv ? tv.text : x); if (tv) Nahw369.eng.add(rows); /* the learner's bare sentence as the page reads it: vowelled by the lab, its endings guesses */ Nahw374.off = true; let R; try { R = Nahw374.facts(rows, j => Murib.line(rows, j)).map(r => Object.assign({}, r)); } finally { Nahw374.off = false; } const say = [], key = id === 'typed' ? 'typed ' + x : x;
    R.forEach((r, i) => { const a = Nahw374.decide(R, i); if (a) { say.push([i, a]); if (mine.has(a.rule) && !once.has(key)) hits[a.rule] = (hits[a.rule] || 0) + 1; } }); once.add(key); keep('nahw', key, { id, rows: R.map(lean), at: say }, say.some(a => mine.has(a[1].rule))); if (!/[\\u064B-\\u0652]/.test(x) || probe) { DabtEngine.vowel(stripAr(x), 'full'); DabtEngine.vowel(stripAr(x), 'endings'); } }
  for (const f of undo.reverse()) f(); const cite = {}; for (const q of Nahw376.RULES) cite[q.id] = [q.cite, q.src]; const src = {}; for (const q of Kalima376.RULES) src[q.id] = q.src;
  return { cite, src, on: { nahw: Nahw376.RULES.filter(q => q.on).map(q => q.id), kalima: Kalima376.RULES.filter(q => q.on).map(q => q.id) }, sentences: list.length, hits, err: [Harf376.err, Kalima376.err, Isnad376.err, Nahw374.err].filter(Boolean).join(' '), oracle: Q, out }; })`;
module.exports = { RUN, PROBES };
if (require.main === module) (async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH }); const p = await b.newPage();
  await p.addInitScript(() => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} });
  await p.goto('file://' + path.resolve(process.argv[3] || process.env.SMOKE_READER || path.join(__dirname, '../prototype/reader.html')), { waitUntil: 'load', timeout: 600000 });
  await p.waitForFunction(() => typeof STORIES !== 'undefined' && STORIES.length > 10, null, { timeout: 600000, polling: 1000 });
  const R = await p.evaluate(([f, a, s]) => (0, eval)(f)(a, s), [RUN, PROBES, +(process.env.STEP || 29)]); await b.close();
  fs.writeFileSync(process.argv[2], JSON.stringify(R).replace(/\},\{"/g, '},\n{"').replace(/\],\[\[/g, '],\n[[') + '\n'); console.log('sentences', R.sentences, Object.entries(R.out).map(([k, v]) => k + ' ' + v.length).join(' · '), JSON.stringify(R.hits), R.err);
})();
