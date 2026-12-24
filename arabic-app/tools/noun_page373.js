// v373-TWIN — the page side of «the noun lexicon's twin agrees» (tools/noun_agree373.py; qissa_core/core_grammar/nahw/noun_lexicon.py).
// RootFinder.nounFromCorpus — the lexicon every naḥw and ṣarf engine of the page asks what a written word is — on every written word of the
// shelf (the kanal* stories left out of the QUESTIONS; the index itself is the page's, built from every story as the page builds it), the
// forms of its segments, every glossary lemma, its parts and its plurals, and the words turned the ways a learner types or the text writes
// them (the bare letters, the ending dropped, a joiner or a jarr letter in front, a pronoun behind). One JSON line per question:
//   {"q": word, "r": n}   n = the record's number (-1: no noun; "err": the page threw)
// and one line per distinct record: {"rec": n, "v": {lemma, gloss, root, pos, verbal, via, viaPlural, plural, viaDual, wazn, alts, twin}}.
// The first line is the head: {"head": true, "index": the index's size, "keys": its keys' sha-ish digest, "questions": n}.
//   dump(page, outPath, {turn: every n-th word turned (0 = none), story, limit})   — used by the smoke check
//   node tools/noun_page373.js OUT.jsonl [--no-turn] [TURN_EVERY=n] [STORY=id] [LIMIT=n]
const fs = require('fs'), path = require('path');

const QUESTIONS = (opt) => {
  const S = new Set(), add = x => { if (typeof x === 'string' && x) S.add(x); };
  const W = new Set();
  STORIES.forEach(st => { if (opt.story && st.id !== opt.story) return; if (/^kanal/i.test(st.id)) return;
    st.chapters.forEach(ch => ch.sentences.forEach(s => (s.tokens || []).forEach(t => { const x = t.s || {}; if (typeof x === 'string') W.add(x); else { W.add(x.full); W.add(x.smart); W.add(x.bare); } (t.segments || []).forEach(g => W.add(g.form)); })));
    const gl = st.glossary || {}; Object.keys(gl).forEach(k => { const e = gl[k]; if (!e) return; add(e.lemma); String(e.lemma || '').split(/[()\s،]+/).forEach(add);
      if (e.plural) String(e.plural).split(/[\/،,]/).forEach(p => add(p.trim())); }); });
  let words = [...W].filter(x => typeof x === 'string' && x); if (opt.limit) words = words.slice(0, opt.limit);
  const tail = /[\u064B-\u0652]+$/;
  words.forEach((w, i) => { add(w); const b = stripAr(w); add(b); add(w.replace(tail, ''));
    if (opt.turn && i % opt.turn === 0) {
      ['وَ', 'فَ', 'بِ', 'لِ', 'كَ', 'وَبِ', 'فَلِ'].forEach(p => add(p + w));
      ['و', 'ب', 'ل', 'ف'].forEach(p => add(p + b));
      add(w.replace(tail, '') + 'هُ'); add(b + 'ها'); add(b + 'كم'); add(w.replace(tail, '') + 'ِي');
      add(w.replace(tail, '') + 'ًا'); add(w.replace(tail, '') + 'ٍ'); add(w.replace(tail, '') + 'َّ');
      add(b.replace(/^ال/, '')); add('ال' + b); add(b + 'ان'); add(b + 'ين'); add(b + 'تا');
    } });
  return [...S];
};

const ASK = ({ qs, first }) => {
  if (first) window.__NN373 = { seen: new Map(), recs: [] };
  const Z = window.__NN373, out = [];
  const P = e => { const o = {}; for (const k of ['lemma', 'gloss', 'root', 'pos']) if (e[k] !== undefined && e[k] !== null) o[k] = e[k];
    o.verbal = !!e.verbal; o.via = e.via; if (e.viaPlural) o.viaPlural = true; if (e.plural !== undefined && e.plural !== null) o.plural = e.plural;
    if (e.viaDual) o.viaDual = true; if (e.wazn !== undefined && e.wazn !== null) o.wazn = e.wazn;
    if (e.alts && e.alts.length) o.alts = e.alts.map(a => String((a && a.lemma) || '')); if (e.twin337) o.twin = String(e.twin337.lemma || ''); return o; };
  for (const q of qs) { let r;
    try { const e = RootFinder.nounFromCorpus(q); if (!e) r = -1; else { const v = P(e), j = JSON.stringify(v); r = Z.seen.get(j);
      if (r === undefined) { r = Z.recs.length; Z.seen.set(j, r); Z.recs.push(v); out.push(JSON.stringify({ rec: r, v })); } } }
    catch (e) { r = 'err'; }
    out.push(JSON.stringify({ q, r })); }
  return out;
};

async function dump(page, out, opt = {}) {
  const qs = await page.evaluate(QUESTIONS, { turn: opt.turn === undefined ? 1 : opt.turn, story: opt.story || null, limit: opt.limit || 0 });
  const head = await page.evaluate(n => { const m = RootFinder.nounIndex(); return { head: true, index: m.size, questions: n }; }, qs.length);
  const fd = fs.openSync(out, 'w'); fs.writeSync(fd, JSON.stringify(head) + '\n');
  for (let x = 0; x < qs.length; x += 20000) { const lines = await page.evaluate(ASK, { qs: qs.slice(x, x + 20000), first: x === 0 }); fs.writeSync(fd, lines.join('\n') + '\n'); }
  fs.closeSync(fd); return { questions: qs.length, index: head.index };
}
module.exports = { dump };
if (require.main === module) (async () => {
  const { chromium } = require('playwright-core'), APP = path.resolve(__dirname, '..');
  require('./page_ready')(process.env.SMOKE_READER && path.join(APP, process.env.SMOKE_READER));   // (v380-SIZE) the page on disk is this tree's
  const b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH }), p = await b.newPage();
  await p.addInitScript(() => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} });
  await p.goto('file://' + path.join(APP, process.env.SMOKE_READER || 'prototype/reader.html'), { waitUntil: 'load', timeout: 600000 });
  await p.waitForFunction(() => typeof RootFinder !== 'undefined' && typeof STORIES !== 'undefined' && STORIES.length > 10, null, { timeout: 600000, polling: 1000 });
  const t0 = Date.now(), n = await dump(p, process.argv[2], { turn: process.argv.includes('--no-turn') ? 0 : +(process.env.TURN_EVERY || 1),
    story: process.env.STORY || null, limit: +(process.env.LIMIT || 0) });
  console.log(JSON.stringify(n), 'in', Math.round((Date.now() - t0) / 1000), 's'); await b.close();
})();
