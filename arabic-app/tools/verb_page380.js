// v380-OOP — the page side of «the verb index's twin agrees» (tools/verb_agree380.py; qissa_core/core_grammar/sarf/corpus_index.py).
// RootFinder.fromCorpus — which verb of the shelf, and which cell of its paradigm, a written word is. The QUESTIONS are the Python side's
// (tools/verb_agree380.py --questions Q: every written word of the shelf, with and without its marks, the paradigms' own cells, the words
// turned), one a line: the word, the tense the sentence expects («» | mazi | mudari | amr) and 1 where a pronoun was already taken off it,
// divided by tabs. The answer to each is one line «A» + JSON:
//   [n, cell, ref378]   n = the place of the verb in the page's own index, the cell as the page returns it; null = no verb; "err" = it threw
// Beside them, once: H (which rules of v378-FIX the page has), I (the index, a line an entry, with the count and the hash of its bare skeletons), F and L
// (the shelf's weights by lexeme and by lemma), D (the verbs of two objects), C (the candidate spellings of every 7th word), S
// (builtShadow168 of every 11th).
//   node tools/verb_page380.js Q OUT                         in Chromium
//   D=1 R=prototype/reader.html node vmt.js Q tools/verb_page380.js > OUT     in a bare vm (vmt.js puts Q's text in `__in`)
const VERB380 = (input) => {
  const out = [], J = JSON.stringify, h = s => { let x = 2166136261; for (let i = 0; i < s.length; i++) { x ^= s.charCodeAt(i); x = Math.imul(x, 16777619) >>> 0; } return x; };
  const idx = RootFinder.corpusIndex(), at = new Map(); idx.forEach((v, i) => { const k = v.lemma + '|' + v.root; const a = at.get(k); if (a) a.push(i); else at.set(k, [i]); });
  out.push('H' + J({ verbs: idx.length, order378: typeof RootFinder.order378 === 'function' && RootFinder.sense378 !== false, cells378: !!RootFinder.cells378, gloss378: !!RootFinder.gloss378, noun378: !!RootFinder.noun378 }));
  idx.forEach(v => { const b = [...paradigmBares136(v.m)]; out.push('I' + J([v.lex, v.root, v.lemma, v.form, v.bab, v.gloss || null, b.length, h(b.join('|'))])); });
  out.push('F' + J([...RootFinder.lexFreq333()])); out.push('L' + J([...RootFinder.lemFreq335()]));
  out.push('D' + J(idx.map((v, i) => RootFinder.passObj378(v, 'x', { tense: 'majhulMazi' }) ? -1 : i).filter(i => i >= 0)));
  const place = r => (at.get(r.lemma + '|' + r.root) || []).find(i => idx[i].gloss === r.gloss && idx[i].bab === r.bab && idx[i].form === r.form);
  const say = r => r ? [place(r), r.cell, r.ref378 ? 1 : 0].concat(r.via === 'corpus' ? [] : [r.via]) : null;
  const seen = new Set(); let n = 0;
  for (const line of input.split('\n')) { if (!line) continue; const [w, prefer, pron] = line.split('\t'); let r;
    try { r = say(RootFinder.fromCorpus(w, prefer || null, pron === '1')); } catch (e) { r = 'err'; } out.push('A' + J(r));
    if (!seen.has(w)) { seen.add(w); n++; if (n % 7 === 0) out.push('C' + J([w, formCandidates(w)])); if (n % 11 === 0) { let s; try { s = say(RootFinder.builtShadow168(w)); } catch (e) { s = 'err'; } out.push('S' + J([w, s])); } } }
  return out.join('\n');
};
if (typeof module !== 'undefined' && typeof require === 'function') {
  module.exports = { VERB380 };
  if (require.main === module) (async () => {
    const fs = require('fs'), path = require('path'), { chromium } = require('playwright-core');
    const b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH }), p = await b.newPage();
    await p.addInitScript(() => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} });
    await p.goto('file://' + path.resolve(process.env.SMOKE_READER || path.join(__dirname, '../prototype/reader.html')), { waitUntil: 'load', timeout: 600000 });
    await p.waitForFunction(() => typeof RootFinder !== 'undefined' && typeof STORIES !== 'undefined' && STORIES.length > 10, null, { timeout: 600000, polling: 1000 });
    const text = await p.evaluate(([f, q]) => (0, eval)('(' + f + ')')(q), [VERB380.toString(), fs.readFileSync(process.argv[2], 'utf8')]);
    fs.writeFileSync(process.argv[3], text + '\n'); await b.close();
  })();
}
typeof __in === 'string' ? VERB380(__in) : '';
