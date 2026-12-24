// v374-QWD — the page's record of Ilal374 (the hamza's rules and the rest of the typed origin's chapter) for its Python twin
// (qissa_core/core_grammar/sarf/ilal374.py): every word → its first `pre` step, its first `post` step and its offers.
//   node tools/ilal_page374.js OUT.json [--every N]     N = 1: every spelling of the shelf (the whole agreement run: ILAL374=OUT.json
//     python3 -m unittest qissa_core.tests.test_ilal374); the default writes the fixture (every 40th word + the books' own).
const fs = require('fs'), path = require('path');
const BOOK = ('أَيْدُيٌ أَظْبُيٌ أَظْبُيًا أَدْلُوٌ يَرْأَى يَرْأَيْنَ تَرْأَوْنَ يُرْئِي أَرْأَى يُؤَرْئِيُ يَنْأَى يَسْأَلُ مَلْأَكٌ مَسْأَلَةٌ أُأَكْرِمُ يُؤَوْعِدُ تُؤَكْرِمُ يُؤَقْوِمُ يُؤَكِّدُ يُؤَاخِذُ يُؤْمِنُ أَأْدَمُ أَأْجَرَ أُأْجِرَ اِئْسِرْ إِئْمَانٌ رَأْسٌ لُؤْمٌ بِئْرٌ مِئَرٌ ' +
  'جُؤَنٌ خَطِيئَةٌ مَقْرُوءَةٌ أُفَيْئِسٌ مَجِيءٌ يَجِيءُ بَرِيءٌ تَطَهَّرَ تَثَاقَلَ يَتَطَهَّرُ مُتَطَهِّرٌ تَقَدَّمَ يَقْتَتِلُ يَبْتَدِلُ يَعْتَذِرُ يَنْتَزِعُ يَبْتَسِمُ يَخْتَصِمُ يَنْتَضِلُ يَنْتَظِمُ يَسْتَطْعِمُ يَسْتَدِينُ يَسْتَطِيعُ تَدَلَّى تَتَابَعَ تَشَاءُ تَظَلُّونَ تَصَارِيفُ الْأَحْمَرُ وَالْأَرْضُ مَرْأَةٌ شَيْءٌ شَيْئَانِ جَيْأَلٌ سُؤَالٌ بِأَنَّهُ').split(' ');
const RUN = `(([BOOK, every]) => {
  const E = IlalEngine, ws = new Set(); for (const st of STORIES) for (const c of st.chapters || []) for (const s of c.sentences || []) for (const t of s.tokens || []) { const w = ((t.s && t.s.full) || t.w || '').normalize('NFC'); if (/^[ء-ٱ\\u064b-\\u0652\\u0670]+$/.test(w)) ws.add(w); }
  const list = [...new Set(BOOK.map(w => w.normalize('NFC')).concat([...ws].sort().filter((w, i) => i % every === 0)))];
  const st = (w, at) => { const x = Ilal374.fired(E.parse(w), at); return x ? [x.r.id, E.join(x.u)] : null; };
  return { cites: Object.fromEntries(Ilal374.RULES.map(r => [r.id, r.cite])), rows: list.map(w => [w, st(w, 'pre'), st(w, 'post'), Ilal374.offers(w).map(o => o.also ? [o.id, o.out, o.also] : [o.id, o.out])]) };
})`;
module.exports = { RUN, BOOK };
if (require.main === module) (async () => {
  const { chromium } = require('playwright-core'); const every = process.argv.includes('--every') ? +process.argv[process.argv.indexOf('--every') + 1] : 40;
  require('./page_ready')(process.env.SMOKE_READER);   // (v380-SIZE) the page on disk is this tree's
  const b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH }); const p = await b.newPage();
  await p.addInitScript(() => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} });
  await p.goto('file://' + path.resolve(process.env.SMOKE_READER || path.join(__dirname, '../prototype/reader.html')), { waitUntil: 'load', timeout: 600000 });
  await p.waitForFunction(() => typeof STORIES !== 'undefined' && STORIES.length > 10, null, { timeout: 600000, polling: 1000 });
  const R = await p.evaluate(([run, a]) => (0, eval)(run)(a), [RUN, [BOOK, every]]);
  fs.writeFileSync(process.argv[2], '{"cites":' + JSON.stringify(R.cites) + ',\n"rows":[\n' + R.rows.map(r => JSON.stringify(r)).join(',\n') + '\n]}\n'); await b.close(); console.log('words', R.rows.length, 'acted on', R.rows.filter(r => r[1] || r[2] || r[3].length).length);
})();
