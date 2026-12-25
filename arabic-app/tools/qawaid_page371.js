// v371-Q — the page side of «the Qawāʿid checker's twins agree» (tools/qawaid_agree.py; qissa_core/core_grammar/nahw/qawaid/).
// For every authored sentence of the shelf, every seeded wrong sentence (QawaidEngine.SEEDS) and every book control (Qawaid368.CONTROLS,
// Qawaid371.CONTROLS): SentenceAnalyzer.analyze's rows, the page's QawaidEngine.audit (the base audit, Qawaid368's five extra checks and
// its review with the v370 excuses, Qawaid371's four checks), and what the audit CONSULTED while it ran — the answers of the engines that
// have no Python twin, recorded call by call (only the checker's own calls: a call made inside another engine is not logged), plus the
// token oracle of the case twin (the same fields as tools/case_page371.js — keep the two in step; the agreement tool re-checks the twin's
// claims against the page's on these rows, so a drift shows at once). One JSON line per sentence; the first line is the head: the closed
// lists and the page's rule tables (compared with qissa_core/core_grammar/nahw/qawaid/page_tables.py).
//   dump(page, outPath, {limit, shelf, seeds, perturb, story})   — used by the smoke check
//   node tools/qawaid_page371.js OUT.jsonl [--seeds-only] [--no-seeds] [--no-probes] [--perturb] [--no-shelf]   (LIMIT=n, STORY=id)   — standalone
//   The probes are tools/qawaid_probes.json: wrong and odd sentences written for the branches the shelf never reaches (no expected verdict).
//   --perturb adds, for every shelf sentence (PERTURB_EVERY=n: every n-th), a WRONG sentence made from it (one mark turned): the alarms
//   and the excuses at work. dump()'s `perturb` is true / 1 (all) or n (every n-th).
const fs = require('fs'), path = require('path');

const HEAD = () => { const src = x => (x instanceof RegExp ? x.source : x);
  return JSON.stringify({ head: true, MABNI: IrabSign.MABNI, JARR: [...TaalluqEngine.JARR],
    tables: { RULES: QawaidEngine.RULES, EXCUSES: Qawaid368.RULES, EXTRA: Qawaid368.EXTRA, CHECKS371: Qawaid371.CHECKS,
      SEEDS: QawaidEngine.SEEDS, CONTROLS368: Qawaid368.CONTROLS, CONTROLS371: Qawaid371.CONTROLS, ZARF: [...QawaidEngine.ZARF],
      SAY334: src(Murib.SAY334), META: src(Qawaid368.META), ADJ_ART: src(Qawaid368.ADJ_ART), META_VERB: src(Qawaid368.META_VERB),
      TOOL: src(Qawaid368.TOOL), COMPOUND: src(Qawaid368.COMPOUND) } }); };

const KEYS = (story) => { const k = []; STORIES.forEach((st, a) => { if (story && st.id !== story) return; if (/^kanal/i.test(st.id)) return;
  st.chapters.forEach((ch, c) => ch.sentences.forEach((s, d) => k.push([a, c, d]))); }); return k; };

// one batch of sentences: items are [a, c, d] (a story sentence) or {id, text, seed} (a seed or a control)
const BATCH = (items) => {
  const Q = QawaidEngine, FLAGS = ['__kindNoun', '__tplCited151', '__kafVerb151', '__verbRescue', '__hikVerb25', '__citedV135', '__quotedVerb47', '__termCase131', '__termOf131', '__natOfQuoted46'];
  let LOG = null, ROWS = null, DEPTH = 0, MV = null; const saved = [];
  const T = (f) => { try { return f(); } catch (e) { return { err: String(e && e.message || e).slice(0, 80) }; } };
  // a wrapper that records the checker's own calls (DEPTH 0) by key; a call made inside another wrapped engine is not the checker's
  const wrap = (obj, name, label, key, val) => { const f0 = obj[name], own = Object.prototype.hasOwnProperty.call(obj, name); saved.push([obj, name, f0, own]);
    obj[name] = function (...a) { const top = !!LOG && DEPTH === 0; let k = null; if (top && label) { try { k = key(...a); } catch (e) { k = null; } }
      DEPTH++; let r; try { r = f0.apply(this, a); } catch (e) { DEPTH--; if (top && k !== null) (LOG[label] = LOG[label] || {})[k] = { err: 1 }; throw e; }
      DEPTH--; if (top && k !== null) { let v; try { v = val(r, ...a); } catch (e) { v = null; } (LOG[label] = LOG[label] || {})[k] = { v: v === undefined ? null : v }; } return r; }; };
  const mine = rs => (rs === ROWS ? '' : null), at = (rs, i) => (rs === ROWS ? String(i) : null);
  const frames = r => (r || []).map(f => ({ key: f.key, shart: f.shart, jawab: f.jawab }));
  wrap(CaseEngine, 'claim', null);
  wrap(RootFinder, 'nounFromCorpus', 'nn', s => String(s || ''), e => (e ? { pos: e.pos || '', lemma: e.lemma || '' } : null));
  wrap(DabtEngine, 'lex', 'lex', s => String(s), r => !!r);
  wrap(DabtEngine, 'articleOn', 'art', s => (typeof s === 'string' ? s : null), r => !!r);
  wrap(IdafaEngine, 'chain', 'chain', mine, r => (r || []).map(c => ({ from: c.from, to: c.to })));
  wrap(IdafaEngine, 'notChain334', 'notChain', at, r => !!r);
  wrap(TaalluqEngine, 'zarfBase328', 'zarf', r => { const j = ROWS.indexOf(r); return j < 0 ? null : String(j); }, z => (z ? { hasPron: !!z.hasPron, time: !!z.time } : null));
  wrap(ShartEngine, 'read', 'shart', mine, frames);
  wrap(Murib, '_shart', 'mshart', mine, frames);
  wrap(TaqdimEngine, 'read', 'taqdim', mine, r => (r || []).map(f => ({ kind: f.kind, ism: f.ism })));
  wrap(NidaEngine, 'read', 'nida', s => String(s), v => (v ? { ok: !!v.ok, reason: v.reason === undefined ? null : v.reason, ruling: v.ruling === undefined ? null : v.ruling } : null));
  wrap(NasikhGate, 'read', 'nasikh', at, g => !!(g && g.nasikh));
  wrap(LazimEngine, 'lazim', 'lazim', (l, ex, root) => (ex == null ? String(l) + '|' + (root == null ? '' : String(root)) : null), r => !!r);
  wrap(Murib, 'doerSlot334', 'doer', (rs, v, j) => (rs === ROWS ? v + ',' + j : null), r => !!r);
  wrap(Murib, '_decidePure', 'pure', mine, d => ({ rule: ROWS.map((_, i) => (d && d.out && d.out[i] ? d.out[i].rule || '' : '')),
    flags: ROWS.map((_, i) => { const x = (d && d.__rows164 && d.__rows164[i]) || ROWS[i] || {}; return FLAGS.filter(f => x[f]); }) }));
  wrap(Qawaid368, 'aloneVerb', 'alone', w => String(w || ''), r => !!r);
  /* (v373-TWIN) what the READING GATES consult while the audit runs them — the four outside questions their Python twins put (nahw/oracle.py:
     the tense of a corpus cell, the adjective's shape, the wish of لَوْ, the fused jarr letter; the lexicon has its own twin now), keyed as
     tools/gates_page372.js keys them, recorded under log.gate. A gate is any of the eight below, at any depth; a question is recorded when a
     gate asks it directly (not from inside another of the four). qawaid_agree.py --gates audits with qawaid.GateEngines on these answers. */
  let GATE = 0, GIN = 0;
  const gmark = (obj, name) => { if (!obj || typeof obj[name] !== 'function') return; const f0 = obj[name], own = Object.prototype.hasOwnProperty.call(obj, name); saved.push([obj, name, f0, own]);
    obj[name] = function (...a) { GATE++; try { return f0.apply(this, a); } finally { GATE--; } }; };
  const grec = (obj, name, label, key, val) => { if (!obj || typeof obj[name] !== 'function') return; const f0 = obj[name], own = Object.prototype.hasOwnProperty.call(obj, name); saved.push([obj, name, f0, own]);
    obj[name] = function (...a) { const top = !!LOG && GATE > 0 && GIN === 0; let k = null; if (top) { try { k = key(...a); } catch (e) { k = null; } }
      const G = top && k !== null ? ((LOG.gate = LOG.gate || {})[label] = (LOG.gate[label] || {})) : null;
      GIN++; let r; try { r = f0.apply(this, a); } catch (e) { GIN--; if (G) G[k] = { err: 1 }; throw e; }
      GIN--; if (G) { let v; try { v = val(r, ...a); } catch (e) { v = null; } G[k] = { v: v === undefined ? null : v }; } return r; }; };
  const gri = r => { const j = ROWS ? ROWS.indexOf(r) : -1; return j < 0 ? null : String(j); };
  grec(RootFinder, 'fromCorpus', 'fc', (w, p) => (p == null ? String(w == null ? '' : w) : null), c => (c && c.cell ? { tense: String(c.cell.tense || '') } : (c ? { tense: null } : null)));
  grec(DabtEngine, 'sifaShape', 'sifa', (r, w) => { const j = gri(r); return j === null ? null : j + '|' + String(w == null ? '' : w); }, v => !!v);
  if (typeof InshaEngine !== 'undefined') grec(InshaEngine, 'lawTamanni', 'tam', (rs, i) => (rs === ROWS ? String(i) : null), v => !!v);
  grec(SentenceAnalyzer, 'fusedJarr', 'fj', s => String(s == null ? '' : s), v => !!v);
  for (const [o9, n9] of [[IdafaEngine, 'chain'], [IdafaEngine, 'notChain334'], [ShartEngine, 'read'], [Murib, '_shart'], [TaqdimEngine, 'read'], [NidaEngine, 'read'], [NasikhGate, 'read'], [TaalluqEngine, 'zarfBase328']]) gmark(o9, n9);
  // the sign class: the page's answer and MamnuEngine.verdict's answers under it (the twin classifies with them)
  { const C0 = SignEngine.classify, MV0 = MamnuEngine.verdict; saved.push([SignEngine, 'classify', C0, Object.prototype.hasOwnProperty.call(SignEngine, 'classify')], [MamnuEngine, 'verdict', MV0, Object.prototype.hasOwnProperty.call(MamnuEngine, 'verdict')]);
    MamnuEngine.verdict = function (g, o) { const v = MV0.apply(this, arguments); if (MV) MV[String(g) + '|' + !!(o && o.propn)] = v ? { sure: !!v.sure, barred: !!v.barred, mabni: !!v.mabni, causes: v.causes || [] } : null; return v; };
    SignEngine.classify = function (w, o) { const top = !!LOG && DEPTH === 0 && !MV; if (!top) return C0.apply(this, arguments);
      const k = String(w) + '|' + JSON.stringify(o || {}); MV = {}; DEPTH++; let c;
      try { c = C0.apply(this, arguments); } catch (e) { DEPTH--; MV = null; (LOG.sign = LOG.sign || {})[k] = { err: 1 }; throw e; }
      DEPTH--; const mv = MV; MV = null; (LOG.sign = LOG.sign || {})[k] = { v: { w: String(w), opt: o || {}, c: c ? { cls: c.cls, why: c.why, word: c.word, viaTag: c.viaTag, mamnu: c.mamnu } : null, mv } }; return c; }; }
  const pick = r => ({ w: r.w, kind: r.kind, pk: r.pk, cell: r.cell ? { tense: r.cell.tense, form: r.cell.form, gov: r.cell.gov, i: r.cell.i, person: r.cell.person } : null,
    cell2: r.__cell ? { tense: r.__cell.tense, i: r.__cell.i, person: r.__cell.person } : null, lemma: r.lemma, root: r.root, enc: r.enc, seg: r.seg,
    afterJarr: !!r.afterJarr, fusedJarr: !!r.fusedJarr, construct: r.construct ? { letter: r.construct.letter, num: r.construct.num, enc: r.construct.enc } : null, notes: (r.notes || []).map(z => z.en || ''),
    tawkid326: r.tawkid326 ? { bina: r.tawkid326.bina, gov: r.tawkid326.gov } : null, adad330: r.adad330 ? { part: r.adad330.part } : null, sure: r.sure === undefined ? null : r.sure, alam: !!r.alam,
    punct: r.punct || null, kindNoun: !!r.__kindNoun, ya163: !!r.__ya163, ya187: !!r.__ya187, nahy: !!r.nahy, wazn: r.wazn, realize: r.realize ? { cases: r.realize.cases, manner: r.realize.manner, by: r.realize.by } : null,
    flags: FLAGS.filter(f => r[f]) });
  const nounOf = s => T(() => { const e = RootFinder.nounFromCorpus(s); return e ? { pos: e.pos || '', lemma: e.lemma || '', gloss: e.gloss ? { en: e.gloss.en || '', tr: e.gloss.tr || '' } : null, plural: e.plural || '' } : null; });
  // the case twin's token oracle — the same as tools/case_page371.js
  const caseOracle = rows => rows.map((r, i) => { const o = {}, kind = String(r.kind || '');
    let w = (r.w || '').normalize('NFC').replace(/[«»،.:!؟\s]/g, ''); const segs = r.seg || [], lastSeg = stripAr(segs[segs.length - 1] || '').replace(/[^ء-ي]/g, '');
    if (segs.length >= 2 && /^(هم|كم)$/.test(lastSeg) && !kind.startsWith('verb')) w = w.replace(/([هك][ُِ]م)ُ$/, '$1ْ');
    if (!kind.startsWith('verb')) o.ismFil = T(() => !!IsmFilEngine.read(rows, i));
    if (i > 0 && kind.startsWith('noun')) o.laMudaf = T(() => !!CaseEngine.laMudaf330(rows, i));
    if (r.adad330) o.adad = T(() => AdadEngine.claim330(rows, i) || null);
    if (kind === 'particle') return o;
    o.zarf = T(() => TaalluqEngine.zarfBase328(r)); o.endV = T(() => TaalluqEngine.endVowel328(r));
    o.alifSeat = (() => { try { return !!DabtEngine.alifSeat(r); } catch (e) { return false; } })();
    o.office = T(() => Murib.officeCase(rows, i)); o.pure = T(() => { const q = (Murib._decidePure(rows).out || [])[i]; return q ? { k: q.k || null, rule: q.rule || null } : null; });
    const pv = i > 0 ? rows[i - 1] : null, pw = pv ? String(pv.w || '').normalize('NFC').replace(/[«»،.:!؟\s]/g, '') : '';
    o.nn = {}; for (const s of [w, w.replace(/^[وف]َ/, ''), pw]) if (s && !(s in o.nn)) o.nn[s] = nounOf(s);
    o.dip = T(() => { const n0 = RootFinder.nounFromCorpus(w); return !!DabtEngine.diptote(w, n0 ? String(n0.lemma || '').split(/[()\s]/)[0] : '', r.root, !!(n0 && /propn/.test(n0.pos || ''))); });
    o.mamnu = T(() => { const mv = MamnuEngine.verdict(w.replace(/^[وف]َ/, ''), {}); return mv ? { sure: !!mv.sure, barred: !!mv.barred, mabni: !!mv.mabni } : null; });
    return o; });
  const one = (it) => { let id, text, seed = null;
    if (Array.isArray(it)) { const st = STORIES[it[0]], ch = st.chapters[it[1]], sen = ch.sentences[it[2]]; id = st.id + ' ' + ch.n + ':' + sen.id; text = sen.tokens.map(t => t.s.full).join(' ');
      /* a WRONG sentence made from the authored one (the fourth member 'p'): the last mark of one word turned — ُ → َ → ِ → ُ, ٌ → ٍ → ً → ٌ, ْ → ُ —
         the word and the turn chosen by the text itself, so the set is the same on every run. It makes the checker raise alarms and try its
         excuses on thousands of sentences the shelf (correct Arabic) never gives it; the story is never touched. */
      if (it[3] === 'p') { const ws = text.split(' '); let h = 7; for (const ch1 of text) h = (Math.imul(h, 31) + ch1.codePointAt(0)) >>> 0;
        const j = h % ws.length, w = ws[j], m = /[ًٌٍَُِْ](?=[^ًٌٍَُِْ]*$)/.exec(w); if (!m) return JSON.stringify({ id: id + ' ~', skip: true });
        const rot = { 'ُ': 'َ', 'َ': 'ِ', 'ِ': 'ُ', 'ٌ': 'ٍ', 'ٍ': 'ً', 'ً': 'ٌ', 'ْ': 'ُ' }; let v = rot[m[0]]; if ((h >>> 8) % 2) v = rot[v] || v;
        ws[j] = w.slice(0, m.index) + v + w.slice(m.index + 1); text = ws.join(' '); id += ' ~'; } }
    else { id = it.id; text = it.text; seed = it.seed || null; }
    let rows = []; try { rows = SentenceAnalyzer.analyze(text) || []; } catch (e) { return JSON.stringify({ id, text, seed, err: String(e.message || e) }); }
    /* one audit of the rows as they stand, with what it consulted. An engine the audit consults may REWRITE a row while the audit reads the
       rows (DabtEngine.decide, reached through CaseEngine.claim → AdadEngine.claim330 → Murib.ruleOf → Murib._decide): then the rows are
       audited again until they stand still — the twin reads the settled rows — and the first ledger is kept beside the settled one. */
    const chk = c => { const o = {}; for (const k of ['rule', 'i', 'w', 'ok', 'said', 'want', 'by', 'head', 'soft', 'letter', 'num', 'mudafIlayh', 'excused', 'extra368', 'extra371']) if (c[k] !== undefined) o[k] = c[k]; return o; };
    const ledger = a => (a ? { checks: (a.checks || []).map(chk), violations: (a.violations || []).length, excused: a.excused === undefined ? null : a.excused } : null);
    const pass = () => { const before = JSON.stringify(rows.map(pick)), log = {}; ROWS = rows; LOG = log; DEPTH = 0;
      // the checker's own word test, row by row (its lexicon lookups are recorded here: the page remembers «fused» by row, so the audit may not ask again)
      const fused = rows.map(r => T(() => !!Q.fused0(r))), fusedPage = rows.map(r => T(() => !!Q.fused(r)));
      let a = null, aerr = null; try { a = Q.audit(rows); } catch (e) { aerr = String(e && e.message || e).slice(0, 120); }
      LOG = null; return { before, log, fused, fusedPage, audit: ledger(a), aerr, still: before === JSON.stringify(rows.map(pick)) }; };
    /* (v372-ENG) ONE pass: the audit rewrites no row (the number's seat asks the decision on a copy now). Should a row still move under an
       audit, the rows are audited again as before and `rewritten` records it — the check fails on any such sentence. */
    let P = pass(), first = null, passes = 1;
    if (!P.still) { first = P; while (!P.still && passes < 4) { P = pass(); passes++; } }
    const nidx = {}; rows.forEach(r => { const b9 = Q.core(String(r.w || '').normalize('NFC')); if (!(b9 in nidx)) nidx[b9] = T(() => !!RootFinder.nounIndex().has(b9)); });
    const claims = rows.map((_, i) => { try { return CaseEngine.claim(rows, i); } catch (e) { return { err: String(e.message || e) }; } });
    const out = { id, text, seed, rows: rows.map(pick), claims, o: caseOracle(rows), log: P.log, fused: P.fused, fusedPage: P.fusedPage, nidx, audit: P.audit, aerr: P.aerr };
    if (first) { const b = JSON.parse(first.before); out.rewritten = { passes, still: P.still, rows: b.map((r, i) => (JSON.stringify(r) !== JSON.stringify(out.rows[i]) ? i : -1)).filter(i => i >= 0),
      was: b.filter((r, i) => JSON.stringify(r) !== JSON.stringify(out.rows[i])).map(r => ({ w: r.w, kind: r.kind, cell: r.cell })), firstAudit: first.audit, firstErr: first.aerr }; }
    ROWS = null; return JSON.stringify(out); };
  try { return items.map(one); }
  finally { LOG = null; for (const [obj, name, f0, own] of saved.reverse()) { if (own) obj[name] = f0; else delete obj[name]; } }
};

async function dump(page, out, opt = {}) {
  const fd = fs.openSync(out, 'w'); let n = { shelf: 0, seeds: 0, controls: 0, probes: 0, perturbed: 0 };
  const head = JSON.parse(await page.evaluate(HEAD)); fs.writeSync(fd, JSON.stringify(head) + '\n');
  const run = async (items) => { for (let x = 0; x < items.length; x += 100) { const lines = await page.evaluate(BATCH, items.slice(x, x + 100)); fs.writeSync(fd, lines.join('\n') + '\n'); } };
  if (opt.seeds !== false) {
    const T = head.tables, seeds = T.SEEDS.map((s, i) => ({ id: 'seed ' + i, text: s.ar, seed: s.rule }));
    const ctl = T.CONTROLS368.map((s, i) => ({ id: 'control368 ' + i, text: s })).concat(T.CONTROLS371.map((s, i) => ({ id: 'control371 ' + i, text: s })));
    await run(seeds); await run(ctl); n.seeds = seeds.length; n.controls = ctl.length; }
  if (opt.probes && opt.probes.length) { await run(opt.probes.map((x, i) => ({ id: 'probe ' + i, text: typeof x === 'string' ? x : x.ar }))); n.probes = opt.probes.length; }
  let ks = (opt.shelf !== false || opt.perturb) ? await page.evaluate(KEYS, opt.story || null) : []; if (opt.limit) ks = ks.slice(0, opt.limit);
  if (opt.shelf !== false) { await run(ks); n.shelf = ks.length; }
  if (opt.perturb) { const every = opt.perturb === true ? 1 : +opt.perturb, kp = ks.filter((_, x) => x % every === 0); await run(kp.map(k => [...k, 'p'])); n.perturbed = kp.length; }
  fs.closeSync(fd); return n;
}
const PROBES = () => JSON.parse(fs.readFileSync(path.join(__dirname, 'qawaid_probes.json'), 'utf8')).sentences;
module.exports = { dump, PROBES };
if (require.main === module) (async () => {
  const { chromium } = require('playwright-core'), APP = path.resolve(__dirname, '..');
  require('./page_ready')();   // (v380-SIZE) the page on disk is this tree's
  const b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH }), p = await b.newPage();
  await p.addInitScript(() => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} });
  await p.goto('file://' + path.join(APP, 'prototype/reader.html'), { waitUntil: 'load', timeout: 600000 });
  await p.waitForFunction(() => typeof QawaidEngine !== 'undefined' && typeof Qawaid371 !== 'undefined' && typeof STORIES !== 'undefined' && STORIES.length > 10, null, { timeout: 600000, polling: 1000 });
  const t0 = Date.now(), n = await dump(p, process.argv[2], { limit: +(process.env.LIMIT || 0), story: process.env.STORY || null, probes: process.argv.includes('--no-probes') ? [] : PROBES(),
    shelf: !process.argv.includes('--seeds-only') && !process.argv.includes('--no-shelf'), seeds: !process.argv.includes('--no-seeds'), perturb: process.argv.includes('--perturb') ? +(process.env.PERTURB_EVERY || 1) : 0 });
  console.log(JSON.stringify(n), 'in', Math.round((Date.now() - t0) / 1000), 's'); await b.close();
})();
