// v373-RULE — the page's record of Nahw373 (two rules of Ibn ʿAqīl's on the finished line) for its Python twin (qissa_core/core_grammar/nahw/nahw373.py):
//   node tools/nahw_page373.js qissa_core/tests/fixtures/nahw373_page.json     the probes and every shelf sentence that holds one of the rules' openers.
const { chromium } = require('playwright-core'); const fs = require('fs'); const path = require('path');
const PROBES = ['لَيْسَ قَائِمٌ الزَّيْدَانِ', 'غَيْرُ قَائِمٍ الزَّيْدَانِ', 'كَيْفَ جَالِسٌ الْعَمْرَانِ', 'مَتَى مَضْرُوبٌ الزَّيْدُونَ', 'لَيْسَ قَائِمٌ زَيْدٌ', 'لَيْسَ الزَّيْدَانِ قَائِمَيْنِ', 'كَيْفَ حَالُ الرَّجُلَيْنِ', 'وَإِنْ أَحَدٌ مِنَ الْمُشْرِكِينَ اسْتَجَارَكَ',
  'إِنِ امْرُؤٌ هَلَكَ لَيْسَ لَهُ وَلَدٌ', 'وَإِنِ امْرَأَةٌ خَافَتْ مِنْ بَعْلِهَا', 'إِنْ زَيْدٌ إِلَّا قَائِمٌ', 'إِنْ هُوَ إِلَّا ذِكْرٌ', 'إِنْ زَيْدٌ قَائِمٌ', 'إِنَّ زَيْدًا قَامَ', 'إِنْ رَجُلٌ جَاءَ أَبُوهُ', 'الِاسْمُ بَعْدَ إِنْ فَاعِلٌ يُفَسِّرُهُ الْفِعْلُ', 'جَاءَ غَيْرُ قَائِمٍ', 'لَيْسَ عَالِمَانِ الزَّيْدَانِ'];
const RUN = `(PROBES => { const N = Nahw342Engine, rows0 = [], list = PROBES.map(s => ['probe', s]);
  for (const st of STORIES) for (const c of st.chapters || []) for (const s of c.sentences || []) { const x = (s.tokens || []).map(t => (t.s && t.s.full) || '').join(' ').normalize('NFC'); if (/(?:^| )[وف]?َ?(?:إِن[ِْ] |لَيْسَ |غَيْرُ |كَيْفَ |مَتَى |أَيْنَ )/.test(x)) list.push([st.id + ' ' + c.n + ':' + s.id, x]); }
  let hits = 0; const out = []; for (const [id, x] of list) { const rows = SentenceAnalyzer.analyze(x), R = rows.map(r => Nahw373.row(r)), hid = {}, A = [];
    R.forEach((r, i) => { const h = j => { const vl = N.lineOf(rows, j); return hid[j] = /ضمير مستتر|مستتر جوازا|الفاعل ضمير/.test(vl) && !/وفاعله «|ونائب فاعله «/.test(vl); }; const w = Nahw373.wasfAt(R, i), n = Nahw373.inAt(R, i, h); if (w || n) { hits++; A.push([i, w, n]); } });
    if (A.length || id === 'probe' || out.length < 400) out.push({ id, rows: R.map(r => [r.w, +r.noun, +r.verb, +r.jarr, r.part, +r.stop]), hidden: hid, at: A }); }
  return { cite: Nahw373.CITE, sentences: list.length, hits, out }; })`;
module.exports = { RUN, PROBES };
if (require.main === module) (async () => {
  require('./page_ready')(process.env.SMOKE_READER);   // (v380-SIZE) the page on disk is this tree's
  const b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH }); const p = await b.newPage();
  await p.addInitScript(() => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} });
  await p.goto('file://' + path.resolve(process.env.SMOKE_READER || path.join(__dirname, '../prototype/reader.html')), { waitUntil: 'load', timeout: 600000 });
  await p.waitForFunction(() => typeof STORIES !== 'undefined' && STORIES.length > 10, null, { timeout: 600000, polling: 1000 });
  const R = await p.evaluate(([f, a]) => (0, eval)(f)(a), [RUN, PROBES]); await b.close();
  fs.writeFileSync(process.argv[2], JSON.stringify(R).replace(/\},\{"id"/g, '},\n{"id"') + '\n'); console.log('sentences', R.sentences, 'hits', R.hits, 'kept', R.out.length);
})();
