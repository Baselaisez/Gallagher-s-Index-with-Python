// v372-OOP — the page side of «the reading gates' twins agree» (tools/gates_agree372.py; qissa_core/core_grammar/nahw/{idafa,shart,taqdim,
// nasikh,nida,zarf}.py). For every authored sentence of the shelf (the kanal* stories left out), the Qawāʿid checker's seeds and controls,
// the probe sentences of tools/qawaid_probes.json and wrong sentences made from the shelf (one mark turned, as tools/qawaid_page371.js
// turns it): SentenceAnalyzer.analyze's rows, then EVERY answer of the six reading gates on those rows — not only the ones the checker
// happens to ask:
//   IdafaEngine.chain(rows), IdafaEngine.notChain334(rows, i) for every i, hasAl / isDefinite of every word;
//   ShartEngine.read(rows) and Murib._shart(rows) (its memo with the catch);
//   TaqdimEngine.read(rows);
//   NasikhGate.family(rows[i]) and NasikhGate.read(rows, i) for every i;
//   NidaEngine.read on the sentence, on the three words from every row (the checker's own call), and on «يَا» + the words from every noun
//   (a vocative made from the shelf, so every branch of the reader meets real words); NidaEngine.ending / tarkhim / nadb of every word;
//   TaalluqEngine.zarfBase328 / endVowel328 / timeZarf328 of every row.
// What those gates consult from engines that have no twin is recorded call by call while they run (only their own calls: a call made inside
// another engine is not logged) and handed to the twins as an ORACLE: RootFinder.nounFromCorpus (the lexicon), RootFinder.fromCorpus (the
// tense of a corpus cell), DabtEngine.sifaShape, InshaEngine.lawTamanni, SentenceAnalyzer.fusedJarr. The twins may ask nothing else.
// One JSON line per sentence; the first line is the head: the gates' own tables (compared with qissa_core/core_grammar/nahw/gate_tables.py).
//   dump(page, outPath, {limit, shelf, seeds, probes, perturb, story})   — used by the smoke check
//   node tools/gates_page372.js OUT.jsonl [--no-seeds] [--no-probes] [--perturb] [--no-shelf]   (LIMIT=n, STORY=id, PERTURB_EVERY=n)
const fs = require('fs'), path = require('path');

const HEAD = () => { const src = x => (x instanceof RegExp ? x.source : x);
  return JSON.stringify({ head: true, tables: {
    IDAFA_FIVE: IdafaEngine.FIVE, FIVE_NOUNS: RootFinder.FIVE_NOUNS || {},
    SHART_ADAT: ShartEngine.ADAT, SHART_DOC: ShartEngine.DOC, TAQDIM_DOC: TaqdimEngine.DOC,
    NASIKH_LEMMA: NasikhGate.LEMMA, NASIKH_COND: NasikhGate.COND, KANA_FORMS: [...(DabtEngine.KANA_FORMS || [])],
    NIDA_PARTICLES: NidaEngine.PARTICLES, NIDA_KIND: NidaEngine.KIND, NIDA_SIGN: NidaEngine.SIGN, NIDA_WHY: NidaEngine.WHY, NIDA_MARKS: NidaEngine.MARKS,
    IRAB_MABNI: IrabSign.MABNI,
    ZARF328: [...TaalluqEngine.ZARF328], TAALLUQ_JARR: [...TaalluqEngine.JARR], PRON328: src(TaalluqEngine.PRON328), TIME328: src(TaalluqEngine.TIME328),
    /* (v373-TWIN) SentenceAnalyzer.fusedJarr's tables (nahw/fused.py): the closed-class spellings, the enclitics, the jarr heads, the ẓarf heads */
    FUSED_PARTICLES: Object.keys(SentenceAnalyzer.PARTICLES).filter(k => !!SentenceAnalyzer.PARTICLES[k]).sort(), FUSED_ENCLITICS: [...SentenceAnalyzer.ENCLITICS],
    FUSED_JARR_HEAD: SentenceAnalyzer.JARR_HEAD, FUSED_ZARF_HEAD: [...SentenceAnalyzer.ZARF_HEAD] } }); };

const KEYS = (story) => { const k = []; STORIES.forEach((st, a) => { if (story && st.id !== story) return; if (/^kanal/i.test(st.id)) return;
  st.chapters.forEach((ch, c) => ch.sentences.forEach((s, d) => k.push([a, c, d]))); }); return k; };

const BATCH = (items) => {
  // ---- the oracle: the gates' own calls into engines with no twin, by key
  let OR = null, IN = 0, ROWS = null; const saved = [];
  const rec = (obj, name, label, key, val) => { const f0 = obj[name], own = Object.prototype.hasOwnProperty.call(obj, name); saved.push([obj, name, f0, own]);
    obj[name] = function (...a) { const top = !!OR && IN === 1; let k = null; if (top) { try { k = key(...a); } catch (e) { k = null; } }
      IN++; let r; try { r = f0.apply(this, a); } catch (e) { IN--; if (top && k !== null) (OR[label] = OR[label] || {})[k] = { err: 1 }; throw e; }
      IN--; if (top && k !== null) { let v; try { v = val(r, ...a); } catch (e) { v = null; } (OR[label] = OR[label] || {})[k] = { v: v === undefined ? null : v }; } return r; }; };
  const ri = r => { const j = ROWS ? ROWS.indexOf(r) : -1; return j < 0 ? null : String(j); };
  rec(RootFinder, 'nounFromCorpus', 'nn', s => String(s == null ? '' : s), e => (e ? { pos: e.pos || '' } : null));
  rec(RootFinder, 'fromCorpus', 'fc', (w, p) => (p == null ? String(w == null ? '' : w) : null), c => (c && c.cell ? { tense: String(c.cell.tense || '') } : (c ? { tense: null } : null)));
  rec(DabtEngine, 'sifaShape', 'sifa', (r, w) => { const j = ri(r); return j === null ? null : j + '|' + String(w == null ? '' : w); }, v => !!v);
  if (typeof InshaEngine !== 'undefined') rec(InshaEngine, 'lawTamanni', 'tam', (rs, i) => (rs === ROWS ? String(i) : null), v => !!v);
  rec(SentenceAnalyzer, 'fusedJarr', 'fj', s => String(s == null ? '' : s), v => !!v);
  // a gate is entered at IN 0 → 1; what it calls directly runs at IN 1
  const gate = f => { IN = 1; try { return { v: f() }; } catch (e) { return { err: String(e && e.message || e).slice(0, 80) }; } finally { IN = 0; } };
  const docKey = (T, o) => (o == null ? null : (Object.keys(T).find(k => T[k] === o) || '?'));
  const pick = r => ({ w: r.w, kind: r.kind, pk: r.pk, cell: r.cell ? { tense: r.cell.tense, form: r.cell.form, i: r.cell.i, person: r.cell.person } : null,
    lemma: r.lemma, root: r.root, enc: r.enc, seg: r.seg, fusedJarr: !!r.fusedJarr, construct: !!r.construct, alam: !!r.alam,
    notes: (r.notes || []).map(z => (z && z.en) || ''), punct: r.punct || null, kindNoun: !!r.__kindNoun });
  const frames = fs0 => (fs0 || []).map(f => ({ key: f.key, ar: f.ar, doc: docKey(ShartEngine.DOC, f.doctrine), i: f.i, shart: f.shart, jawab: f.jawab, mark: f.mark,
    nukta: f.nukta ? (/^a MUDARI/.test(f.nukta.en) ? 'law-mudari' : /^a MAZI/.test(f.nukta.en) ? 'in-mazi' : '?') : null }));
  const fronts = fs0 => (fs0 || []).map(f => { const o = {}; for (const k of Object.keys(f)) { const v = f[k];
      o[k] = (k === 'doctrine' || k === 'order') ? docKey(TaqdimEngine.DOC, v) : k === 'wujuh' ? v.map(x => docKey(TaqdimEngine.DOC, x)) : v; } return o; });
  const nida = v => { if (!v) return v; const o = {}; for (const k of Object.keys(v)) { const x = v[k];
      if (k === 'particle') o[k] = x ? x.flat : x; else if (k === 'kindLabel') o[k] = x === undefined ? '-' : docKey(NidaEngine.KIND, x); else if (k === 'signLabel') o[k] = x === undefined ? '-' : docKey(NidaEngine.SIGN, x);
      else o[k] = x === undefined ? '-' : x; } return o; };
  const run1 = (rows, text) => { const words = rows.map(r => String(r.w || '')), out = {};
    out.chain = gate(() => (IdafaEngine.chain(rows) || []).map(c => ({ from: c.from, to: c.to, words: c.words })));
    out.notChain = rows.map((_, i) => gate(() => !!IdafaEngine.notChain334(rows, i)));
    out.hasAl = words.map(w => gate(() => !!IdafaEngine.hasAl(w))); out.isDef = words.map(w => gate(() => !!IdafaEngine.isDefinite(w)));
    out.shart = gate(() => frames(ShartEngine.read(rows)));
    out.mshart = gate(() => { if (Murib._sm) Murib._sm.delete(rows); return frames(Murib._shart(rows)); });
    out.taqdim = gate(() => fronts(TaqdimEngine.read(rows)));
    out.fam = rows.map(r => gate(() => NasikhGate.family(r)));
    out.nasikh = rows.map((_, i) => gate(() => { const g = NasikhGate.read(rows, i); return g ? { fam: g.fam, nasikh: g.nasikh, by: g.by, ...(g.at === undefined ? {} : { at: g.at }) } : null; }));   // the page's object as JSON writes it
    const nd = {}, ask = s => { if (!(s in nd)) nd[s] = gate(() => nida(NidaEngine.read(s))); };
    ask(text); rows.forEach((r, i) => { if (rows[i + 1]) ask(r.w + ' ' + rows[i + 1].w + (rows[i + 2] ? ' ' + rows[i + 2].w : ''));
      if ((r.kind || '').startsWith('noun')) ask('يَا ' + words.slice(i, i + 3).join(' ')); });
    out.nida = nd;
    out.ending = words.map(w => gate(() => NidaEngine.ending(w)));
    out.tarkhim = rows.map(r => ((r.kind || '').startsWith('noun') ? gate(() => NidaEngine.tarkhim(r.w)) : null));
    out.nadb = rows.map(r => ((r.kind || '').startsWith('noun') ? gate(() => NidaEngine.nadb(r.w)) : null));
    out.zarf = rows.map(r => gate(() => { const z = TaalluqEngine.zarfBase328(r); return z ? { base: z.base, hasPron: z.hasPron, time: z.time === undefined ? '-' : z.time } : null; }));
    out.endV = rows.map(r => gate(() => TaalluqEngine.endVowel328(r)));
    out.timeZ = rows.map(r => gate(() => !!TaalluqEngine.timeZarf328(r)));
    return out; };
  const one = (it) => { let id, text, kind = 'shelf';
    if (Array.isArray(it)) { const st = STORIES[it[0]], ch = st.chapters[it[1]], sen = ch.sentences[it[2]]; id = st.id + ' ' + ch.n + ':' + sen.id; text = sen.tokens.map(t => t.s.full).join(' ');
      if (it[3] === 'p') { kind = 'perturbed'; const ws = text.split(' '); let h = 7; for (const ch1 of text) h = (Math.imul(h, 31) + ch1.codePointAt(0)) >>> 0;
        const j = h % ws.length, w = ws[j], m = /[ًٌٍَُِْ](?=[^ًٌٍَُِْ]*$)/.exec(w); if (!m) return JSON.stringify({ id: id + ' ~', skip: true });
        const rot = { 'ُ': 'َ', 'َ': 'ِ', 'ِ': 'ُ', 'ٌ': 'ٍ', 'ٍ': 'ً', 'ً': 'ٌ', 'ْ': 'ُ' }; let v = rot[m[0]]; if ((h >>> 8) % 2) v = rot[v] || v;
        ws[j] = w.slice(0, m.index) + v + w.slice(m.index + 1); text = ws.join(' '); id += ' ~'; } }
    else { id = it.id; text = it.text; kind = it.kind; }
    let rows = []; try { rows = SentenceAnalyzer.analyze(text) || []; } catch (e) { return JSON.stringify({ id, kind, text, err: String(e.message || e) }); }
    if (kind === 'shelf' || kind === 'perturbed') { const L = window.__LZ372 || (window.__LZ372 = new Map());   // the verbs met, for LAZIM below
      rows.forEach(r => { if ((r.kind || '').startsWith('verb') && r.lemma) { const k = r.lemma + '\u0001' + (r.root || ''); if (!L.has(k)) L.set(k, [r.lemma, r.root || '', kind === 'shelf' ? text : null]); } }); }
    const before = JSON.stringify(rows.map(pick)); ROWS = rows; OR = {}; let out;
    try { out = run1(rows, text); } finally { ROWS = null; }
    const or = OR; OR = null;
    return JSON.stringify({ id, kind, text, rows: rows.map(pick), still: before === JSON.stringify(rows.map(pick)), out, oracle: or }); };
  try { return items.map(one); }
  finally { OR = null; ROWS = null; for (const [obj, name, f0, own] of saved.reverse()) { if (own) obj[name] = f0; else delete obj[name]; } }
};

// LazimEngine — the ledger of transitivity the page mines from the shelf's own iʿrāb lines (every verb token: did the text seat an object,
// a noun doer, two objects after it), and its verdicts on every verb the analyzer met (lemma, root): lāzim by the pattern prior or by the
// ledger, transitive, takes / seats an object, ditransitive — the ledger whole and the sentence held out. Its one outside question,
// RootFinder.fromCorpus(lemma).root where the analyzer gave no root, is recorded as the oracle «fcr».
const LAZIM = () => { const L = LazimEngine.ledger(), out = { ledger: {}, why: {}, verdicts: {}, held: {}, oracle: { fcr: {} } };
  for (const [k, e] of L) out.ledger[k] = e.map(x => [x.s, x.obj, x.doer, x.dit, x.both || 0]);
  const f0 = RootFinder.fromCorpus; let IN = 0;
  RootFinder.fromCorpus = function (w, p) { const top = IN === 1 && p == null; IN++; let c; try { c = f0.apply(this, arguments); } catch (e) { IN--; if (top) out.oracle.fcr[String(w)] = { err: 1 }; throw e; }
    IN--; if (top) out.oracle.fcr[String(w)] = { v: c && c.root ? String(c.root) : null }; return c; };
  try { for (const [lemma, root, text] of (window.__LZ372 || new Map()).values()) { const k = lemma + '\u0001' + root;
      IN = 1; let w; try { w = { v: LazimEngine.lazimWhy(lemma, null, root) }; } catch (e) { w = { err: 1 }; } finally { IN = 0; } out.why[k] = w;
      out.verdicts[lemma] = { key: LazimEngine.key(lemma), of: LazimEngine.of(lemma), transitive: LazimEngine.transitive(lemma), takesObject: LazimEngine.takesObject(lemma),
        seatsObject: LazimEngine.seatsObject(lemma), ditransitive: LazimEngine.ditransitive(lemma) };
      if (text) out.held[lemma + '\u0001' + text] = LazimEngine.of(lemma, text); } }
  finally { RootFinder.fromCorpus = f0; window.__LZ372 = null; }
  return JSON.stringify({ lazim: true, ...out }); };

async function dump(page, out, opt = {}) {
  const fd = fs.openSync(out, 'w'); const n = { shelf: 0, seeds: 0, controls: 0, probes: 0, perturbed: 0 };
  fs.writeSync(fd, (await page.evaluate(HEAD)) + '\n');
  const run = async (items) => { for (let x = 0; x < items.length; x += 100) { const lines = await page.evaluate(BATCH, items.slice(x, x + 100)); fs.writeSync(fd, lines.join('\n') + '\n'); } };
  if (opt.seeds !== false) {
    const S = await page.evaluate(() => ({ seeds: QawaidEngine.SEEDS.map(s => s.ar), c368: Qawaid368.CONTROLS, c371: Qawaid371.CONTROLS }));
    const seeds = S.seeds.map((t, i) => ({ id: 'seed ' + i, text: t, kind: 'seed' }));
    const ctl = S.c368.map((t, i) => ({ id: 'control368 ' + i, text: t, kind: 'control' })).concat(S.c371.map((t, i) => ({ id: 'control371 ' + i, text: t, kind: 'control' })));
    await run(seeds); await run(ctl); n.seeds = seeds.length; n.controls = ctl.length; }
  if (opt.probes && opt.probes.length) { await run(opt.probes.map((x, i) => ({ id: 'probe ' + i, text: typeof x === 'string' ? x : x.ar, kind: 'probe' }))); n.probes = opt.probes.length; }
  let ks = (opt.shelf !== false || opt.perturb) ? await page.evaluate(KEYS, opt.story || null) : []; if (opt.limit) ks = ks.slice(0, opt.limit);
  if (opt.shelf !== false) { await run(ks); n.shelf = ks.length; }
  if (opt.perturb) { const every = opt.perturb === true ? 1 : +opt.perturb, kp = ks.filter((_, x) => x % every === 0); await run(kp.map(k => [...k, 'p'])); n.perturbed = kp.length; }
  if (opt.lazim !== false) { const line = await page.evaluate(LAZIM); fs.writeSync(fd, line + '\n'); n.lazim = 1; }
  fs.closeSync(fd); return n;
}
const PROBES = () => JSON.parse(fs.readFileSync(path.join(__dirname, 'qawaid_probes.json'), 'utf8')).sentences;
module.exports = { dump, PROBES };
if (require.main === module) (async () => {
  const { chromium } = require('playwright-core'), APP = path.resolve(__dirname, '..');
  require('./page_ready')(process.env.SMOKE_READER && path.join(APP, process.env.SMOKE_READER));   // (v380-SIZE) the page on disk is this tree's
  const b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH }), p = await b.newPage();
  await p.addInitScript(() => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} });
  await p.goto('file://' + path.join(APP, process.env.SMOKE_READER || 'prototype/reader.html'), { waitUntil: 'load', timeout: 600000 });
  await p.waitForFunction(() => typeof NidaEngine !== 'undefined' && typeof QawaidEngine !== 'undefined' && typeof Qawaid371 !== 'undefined' && typeof STORIES !== 'undefined' && STORIES.length > 10, null, { timeout: 600000, polling: 1000 });
  const t0 = Date.now(), n = await dump(p, process.argv[2], { limit: +(process.env.LIMIT || 0), story: process.env.STORY || null, probes: process.argv.includes('--no-probes') ? [] : PROBES(),
    shelf: !process.argv.includes('--no-shelf'), seeds: !process.argv.includes('--no-seeds'), perturb: process.argv.includes('--perturb') ? +(process.env.PERTURB_EVERY || 1) : 0 });
  console.log(JSON.stringify(n), 'in', Math.round((Date.now() - t0) / 1000), 's'); await b.close();
})();
