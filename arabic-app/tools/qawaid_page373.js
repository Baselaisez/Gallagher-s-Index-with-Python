// v373-TWIN — the page side of «Qawaid373's twin agrees» (qissa_core/core_grammar/nahw/qawaid373.py; tools/qawaid_agree373.py).
// For every authored sentence of the shelf (as written and typed bare; the kanal* stories left out), every verse of the open Qurʾān and ḥadīth
// iʿrāb sets (content/eval/iarab372_quran_{train,dev}, iarab372_hadith_{train,dev}, roles_dev, roles_retired369, roles371_open — the locked
// sets are never read), the rule's controls, and sentences TURNED from the shelf (every relative word of a shelf sentence put after «فَأَمَّا»,
// «أَمَا» and «إِمَّا», as written and bare): SentenceAnalyzer.analyze's rows (the fields the rules read), decide's out where the card reads it
// (Murib._decidePure) with Qawaid373 off — `before` — and after Qawaid373.apply — `after`. One JSON line per sentence; the first line is the head.
//   dump(page, outPath, {limit, shelfEvery, turnEvery, openBare})   — the smoke check: every 8th shelf sentence, every 3rd turn, the open sets as written;
//   node tools/qawaid_page373.js OUT.jsonl   — everything (LIMIT=n)
const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '..');
const OPEN = ['iarab372_quran_train.jsonl', 'iarab372_quran_dev.jsonl', 'iarab372_hadith_train.jsonl', 'iarab372_hadith_dev.jsonl', 'roles_dev.jsonl', 'roles_retired369.jsonl', 'roles371_open.jsonl'];
const CONTROLS = ['فَأَمَّا الَّذِينَ آمَنُوا فَيَعْلَمُونَ أَنَّهُ الْحَقُّ', 'فَأَمَّا مَنْ أَعْطَى وَاتَّقَى', 'وَأَمَّا مَنْ خَافَ مَقَامَ رَبِّهِ', 'وَأَمَّا مَا يَنْفَعُ النَّاسَ فَيَمْكُثُ فِي الْأَرْضِ', 'قَالَ أَمَّا مَنْ ظَلَمَ فَسَوْفَ نُعَذِّبُهُ',
  'أَمَا الَّذِي جَاءَ فَصَادِقٌ', 'إِمَّا الَّذِي جَاءَ وَإِمَّا الَّذِي ذَهَبَ', 'فَأَمَّا الْيَتِيمَ فَلَا تَقْهَرْ', 'أَمَّا بَعْدُ فَإِنَّ الْحَدِيثَ طَوِيلٌ', 'فَأَمَّا مِنْ بَعْدِهِ فَلَا'];

const SHELF = (o) => { const out = []; const strip = x => stripAr(String(x || '')); let n = 0, t = 0;
  STORIES.forEach(st => { if (/^kanal/i.test(st.id)) return; st.chapters.forEach(ch => ch.sentences.forEach(s => { const ws = (s.tokens || []).map(t => (t.s && t.s.full) || ''); const text = ws.join(' ');
    if (n++ % o.shelfEvery === 0) out.push(text, strip(text));
    ws.forEach((w, i) => { const b = strip(w).replace(/[^ء-ي]/g, ''); if (!/^(من|ما|الذي|التي|الذين|اللذان|اللذين|اللتان|اللتين|اللاتي|اللائي|اللواتي)$/.test(b) || i > ws.length - 2) return;
      if (t++ % o.turnEvery) return; const rest = ws.slice(i, i + 8).join(' '); for (const a of ['فَأَمَّا ', 'أَمَا ', 'إِمَّا ']) { out.push(a + rest, strip(a + rest)); } }); })); });
  return o.limit ? out.slice(0, o.limit) : out; };

const BATCH = (texts) => texts.map(text => { let rows = null; try { rows = SentenceAnalyzer.analyze(text); } catch (e) { return JSON.stringify({ text, err: String(e.message || e).slice(0, 80) }); }
  const on0 = Qawaid373.on; Qawaid373.on = false; let d = null;
  try { d = Murib._decidePure(rows); } catch (e) { d = null; } finally { Qawaid373.on = on0; }
  if (!d || !Array.isArray(d.out)) return JSON.stringify({ text, err: 'no reading' });
  const cp = d.__rows164 || rows, pick = r => ({ w: r.w, kind: r.kind || null, pk: r.pk || null, afterJarr: !!r.afterJarr, fusedJarr: !!r.fusedJarr });
  const before = d.out.map(o => (o && o.rule) || null);
  /* what the rule asks of ShartIsmEngine (no twin): frameAt at every relative right after «amma» */
  const framed = {}; cp.forEach((r, i) => { const p = cp[i - 1]; if (p && String(p.pk || '') === 'amma' && /^(man|mawsul)$/.test(String(r.pk || ''))) { let f = null; try { f = ShartIsmEngine.frameAt(cp, i); } catch (e) { f = null; } framed[i] = !!f; } });
  Qawaid373.apply(cp, d);
  return JSON.stringify({ text, rows: cp.map(pick), before, framed, after: d.out.map(o => (o && o.q373 ? { rule: o.rule, q373: o.q373 } : ((o && o.rule) || null))) }); });

async function dump(page, out, opt = {}) {
  const open = []; for (const f of OPEN) { for (const l of fs.readFileSync(path.join(ROOT, 'content', 'eval', f), 'utf8').split('\n')) { if (!l.trim()) continue; const r = JSON.parse(l); if (r.text) open.push(r.text); } }
  const shelf = await page.evaluate(SHELF, { limit: opt.limit || 0, shelfEvery: opt.shelfEvery || 1, turnEvery: opt.turnEvery || 1 });
  const strip = s => s.normalize('NFC').replace(/[\u064B-\u0652\u0670\u06D6-\u06ED]/g, '');
  const all = [...new Set(CONTROLS.concat(open, opt.openBare === false ? [] : open.map(strip), shelf))];
  const fd = fs.openSync(out, 'w'); fs.writeSync(fd, JSON.stringify({ head: true, controls: CONTROLS, open: open.length, shelf: shelf.length, sentences: all.length }) + '\n');
  for (let x = 0; x < all.length; x += 200) { const lines = await page.evaluate(BATCH, all.slice(x, x + 200)); fs.writeSync(fd, lines.join('\n') + '\n'); }
  fs.closeSync(fd); return { sentences: all.length, open: open.length, shelf: shelf.length };
}
module.exports = { dump, CONTROLS };
if (require.main === module) (async () => {
  const { chromium } = require('playwright-core');
  require('./page_ready')(process.env.SMOKE_READER && path.join(ROOT, process.env.SMOKE_READER));   // (v380-SIZE) the page on disk is this tree's
  const b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH }), p = await b.newPage();
  await p.addInitScript(() => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} });
  await p.goto('file://' + path.join(ROOT, process.env.SMOKE_READER || 'prototype/reader.html'), { waitUntil: 'load', timeout: 600000 });
  await p.waitForFunction(() => typeof Qawaid373 !== 'undefined' && typeof STORIES !== 'undefined' && STORIES.length > 10, null, { timeout: 600000, polling: 1000 });
  const t0 = Date.now(), n = await dump(p, process.argv[2], { limit: +(process.env.LIMIT || 0) });
  console.log(JSON.stringify(n), 'in', Math.round((Date.now() - t0) / 1000), 's'); await b.close();
})();
