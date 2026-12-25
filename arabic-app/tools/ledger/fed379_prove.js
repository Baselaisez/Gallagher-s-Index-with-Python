#!/usr/bin/env node
// (v379-FED) tools/ledger/fed379_prove.js — the books' own examples of content/rules/fed379_rules.json through the engines of the built page.
// Two questions a word: OFFICE — does the line of the muʿrib (SentenceAnalyzer + Murib.line, on the letters alone, as the books print them) name
// the office the rule gives it (offices), and does it with the book's vowels before it (officesVowelled: what is left there is no matter of
// letters that can be read two ways); ENDING — does the ḍabṭ engine (DabtEngine.vowel(…, "endings"), again on the letters alone) write the ending. It
// writes `engine` into every example and prints the disagreements; an ending the engine leaves bare (it writes none on built words) is counted as silent, not as wrong. The engines are not touched.
//   node tools/ledger/fed379_prove.js [--write] [--reader FILE]        CHROMIUM_PATH / NODE_PATH as for the smoke test
const fs = require('node:fs'), path = require('node:path'); const { chromium } = require('playwright-core');
const ROOT = path.resolve(__dirname, '../..'), FILE = path.join(ROOT, 'content/rules/fed379_rules.json'), arg = k => { const i = process.argv.indexOf(k); return i > 0 ? process.argv[i + 1] : null; };
const RUN = L => { const H = x => String(x || '').normalize('NFC').replace(/[\u064b-\u0652\u0670\u0640]/g, '').replace(/[أإآٱ]/g, 'ا').replace(/ى/g, 'ي').replace(/ة/g, 'ه');
  return L.map(s => { const t = s.normalize('NFC').replace(/[\u064b-\u0652\u0670]/g, '').replace(/ٱ/g, 'ا'); let lines = [], out = [], full = [];
    try { const rows = SentenceAnalyzer.analyze(s); full = rows.map((r, i) => String((Murib.line(rows, i) || {}).ar || '')); } catch (e) { full = ['ERR ' + e.message]; }
    try { const rows = SentenceAnalyzer.analyze(t); lines = rows.map((r, i) => String((Murib.line(rows, i) || {}).ar || '')); } catch (e) { lines = ['ERR ' + e.message]; }
    for (const k of ['_lex24', '_pos24', '_orig24', '_lastGraded26', '_carry26']) DabtEngine[k] = null;
    try { out = (DabtEngine.vowel(t, 'endings').words || []).map(w => [String(w.out || ''), String(w.rule || '')]); } catch (e) { out = [['ERR ' + e.message, '']]; }
    return { lines, plain: lines.map(H), full, fplain: full.map(H), out }; }); };
const marks = w => (String(w).normalize('NFC').replace(/[اى]$/, '').match(/[\u064b-\u0652]+$/) || [''])[0].replace(/\u0651/g, ''); // the vowel alone: a shadda the engine leaves out is no wrong ending
(async () => {
  const D = JSON.parse(fs.readFileSync(FILE, 'utf8')), E = D.rules.flatMap(r => r.examples.map(e => [r, e])), all = [...E.map(x => x[1].s), ...D.ours.map(x => x.s)];
  const b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH, args: ['--no-sandbox'] }), p = await b.newPage();
  await p.addInitScript(() => { window.__QISSA_QUIET_OFF = true; try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} });
  await p.goto('file://' + path.resolve(arg('--reader') || path.join(ROOT, 'prototype/reader.html')), { timeout: 600000 });
  await p.waitForFunction(() => typeof STORIES !== 'undefined' && STORIES.length > 10 && typeof DabtEngine !== 'undefined', null, { timeout: 600000, polling: 1000 });
  p.setDefaultTimeout(0); const got = []; for (let i = 0; i < all.length; i += 40) got.push(...await p.evaluate(RUN, all.slice(i, i + 40))); await b.close();
  let n = 0, ok = 0, okV = 0, w = 0, e2 = 0, sil = 0; const miss = [];
  const ends = (s, g) => s.split(/\s+/).map((x, i) => ({ i, want: x, got: (g.out[i] || ['', ''])[0], rule: (g.out[i] || ['', ''])[1] })).filter(x => marks(x.want) && marks(x.want) !== marks(x.got));
  const wrong = L => L.filter(x => marks(x.got)), silent = L => L.length - wrong(L).length;
  E.forEach(([r, e], k) => { const g = got[k], all = ends(e.s, g); e.engine = { offices: [], officesVowelled: [], endings: wrong(all) }; sil += silent(all); w += e.s.split(/\s+/).filter(marks).length; e2 += e.engine.endings.length;
    for (const x of e.words) { n++; const good = new RegExp(x.office).test(g.plain[x.i] || ''); if (good) ok++; else { e.engine.offices.push({ i: x.i, w: x.w, want: x.office, got: g.lines[x.i] || '' }); }
      if (new RegExp(x.office).test(g.fplain[x.i] || '')) okV++; else e.engine.officesVowelled.push({ i: x.i, w: x.w, want: x.office, got: g.full[x.i] || '' }); }
    if (e.engine.endings.length || e.engine.offices.length || e.engine.officesVowelled.length) miss.push([r.id, e]); });
  let ow = 0, oe = 0, os = 0; D.ours.forEach((x, k) => { const all = ends(x.s, got[E.length + k]); x.engine = wrong(all); os += silent(all); ow += x.s.split(/\s+/).filter(marks).length; oe += x.engine.length; });
  console.log(`books' examples ${E.length}: offices ${ok} of ${n} on the letters, ${okV} of ${n} with the vowels; endings right ${w - e2 - sil}, wrong ${e2}, left bare ${sil} of ${w}; right forms of our notes ${D.ours.length}: endings right ${ow - oe - os}, wrong ${oe}, left bare ${os} of ${ow}`);
  for (const [id, e] of miss) console.log(`  ${id} · ${e.s} [${e.source.split('/').pop()} · ${e.page}]` + e.engine.offices.map(o => `\n      office ${o.w}: want ${o.want}, line «${o.got.slice(0, 150)}»`).join('') + e.engine.officesVowelled.map(o => `\n      with vowels ${o.w}: want ${o.want}, line «${o.got.slice(0, 150)}»`).join('') + e.engine.endings.map(o => `\n      ending want ${o.want}, got ${o.got} (${o.rule})`).join(''));
  if (process.argv.includes('--ours')) for (const x of D.ours) for (const o of x.engine) console.log(`  ours ${x.note} · ${x.s} · want ${o.want} got ${o.got} (${o.rule})`);
  if (process.argv.includes('--write')) { D.counts = { rules: D.rules.length, examples: E.length, officesOnLetters: [ok, n], officesWithVowels: [okV, n], endings: { right: w - e2 - sil, wrong: e2, bare: sil }, ours: { forms: D.ours.length, right: ow - oe - os, wrong: oe, bare: os } }; fs.writeFileSync(FILE, JSON.stringify(D, null, 1) + '\n'); }
})().catch(e => { console.error('FAIL', e); process.exit(2); });
