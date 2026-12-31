// v495-MOT — the page's record of Burhan495 (the proofs of certainty) and of Nahw495 (the causes the older rules left open) for their Python twins
// (qissa_core/core_grammar/nahw/burhan495.py, nahw/rul376/asbab495.py):
//   node tools/burhan_page495.js qissa_core/tests/fixtures/burhan495_page.json [reader.html]     each object's own sentence and every STEP-th shelf sentence, with its marks and without
// `rows` are the plain facts the causes read (the line below them), `L` the finished lines the proofs read where they differ; `at` is what a cause said, `proof` what the proofs said of each noun.
const { chromium } = require('playwright-core'); const fs = require('fs'); const path = require('path');
/* sentences a second reader broke the proofs with: [sentence, the word, the proof that must stay silent on it] */
const HELD = [['إِنَّ الَّذِي نَجَحَ الْوَلَدُ', 3, 'fail'], ['إِنَّ مَنْ سَرَقَ جَارُكَ', 3, 'fail'], ['كُلُّ مَنْ حَضَرَ طُلَّابٌ', 3, 'fail'], ['أَوَّلُ مَنْ دَخَلَ الْمُعَلِّمُ', 3, 'fail'], ['نَعَمْ الْوَلَدُ مَرِيضٌ', 1, 'fail'], ['نَعَمْ، زَيْدٌ مَرِيضٌ', 1, 'fail'],
  ['كَانَ الْوَلَدُ يَوْمًا فِي السُّوقِ', 2, 'kana2'], ['كَانَ الطَّالِبُ أَحْيَانًا يَنَامُ', 2, 'kana2'], ['كَانَ الرَّجُلُ أَيْضًا مَرِيضًا', 2, 'kana2'], ['كَانَ الْوَلَدُ صَبَاحًا فِي الْبَيْتِ', 2, 'kana2'], ['كَانَ الْمُعَلِّمُ دَائِمًا مُبْتَسِمًا', 2, 'kana2'], ['كَانَ التَّاجِرُ مَرَّةً فِي السُّوقِ', 2, 'kana2'], ['أَصْبَحَ الرَّجُلُ يَوْمًا مَرِيضًا', 2, 'kana2'],
  ['دَفَعَ الرَّجُلُ نَقْدًا', 2, 'maful'], ['كَسَرَ الرَّجُلُ الْبَابَ عَمْدًا', 3, 'maful'], ['قَرَأَ الْإِمَامُ جَهْرًا', 2, 'maful'], ['حَفِظَ الطَّالِبُ غَيْبًا', 2, 'maful'], ['أَكَلَ الرَّجُلُ أَكْلًا كَثِيرًا', 2, 'maful'], ['صَامَ الرَّجُلُ رَمَضَانَ', 2, 'maful'], ['فَهِمَتْ هِيَ الدَّرْسَ', 1, 'maful'],
  ['كُلٌّ رَاجِعٌ إِلَى بَيْتِهِ', 1, 'nat'], ['كُلٌّ مَسْؤُولٌ عَنْ عَمَلِهِ', 1, 'nat'], ['كُنْتُ يَوْمًا جَالِسًا فِي الْبَيْتِ', 2, 'nat'], ['وَلَمَّا كَانَ الْيَوْمُ الثَّالِثُ جَاءَ الرَّجُلُ', 2, 'kana1'], ['لَمَّا كَانَ اللَّيْلُ نَامَ الْوَلَدُ', 2, 'kana1'], ['رَجَعَ الرَّجُلُ بَعْدَ سِنِينَ قَلِيلَةٍ', 4, 'idafa']];
/* and those the causes must read well */
const MORE = ['شَعْرُ الْخَيْلِ وَعَظْمُهَا طَاهِرٌ', 'الَّذِي يَقُولُ الْمُعَلِّمُ حَقٌّ', 'كُلُّ أُمَّتِي يَدْخُلُونَ الْجَنَّةَ', 'مَنْ زَرَعَ حَصَدَ', 'مَنْ وَجَدَ بَعِيرِي فَهُوَ لَهُ', 'مَنْ رَاقَبَ النَّاسَ لَمْ يَظْفَرْ بِحَاجَتِهِ', 'مَنْ فَعَلَ هٰذَا بِالْبَابِ', 'مَنْ يَشْتَرِي هٰذَا الْكِتَابَ'];
const RUN = `((step) => { const B = Burhan495, N = Nahw495, list = [], seen = new Set(), add = (id, x) => { const k = id === 'bare' ? 'b ' + x : x; if (!seen.has(k)) { seen.add(k); list.push([id, x]); } };
  for (const q of N.RULES) add('ex ' + q.id, q.ex); for (const q of B.PROOFS) add('proof ' + q.id, q.ex[0]); for (const h in B.HOLD) add('hold ' + h, B.HOLD[h].ex[0]); for (const [x] of ${JSON.stringify(HELD)}) add('held', x); for (const x of ${JSON.stringify(MORE)}) add('held', x);
  let k = 0; for (const st of STORIES) for (const c of st.chapters || []) for (const s of c.sentences || []) { if (k++ % step) continue; const x = (s.tokens || []).map(t => ((t.s && t.s.full) || '') + (t.p || '')).join(' ').normalize('NFC'); add(st.id + ' ' + c.n + ':' + s.id, x); add('bare', stripAr(x)); }
  const lean = o => { const r = {}; for (const f in o) if (o[f] !== false && o[f] !== '' && o[f] !== null) r[f] = o[f]; return r; }, out = [], hits = {}, count = id => { hits[id] = (hits[id] || 0) + 1; }; let quiet = 0, err = '';
  for (const [id, x] of list) { let rows = SentenceAnalyzer.analyze(x); if (id === 'bare') Nahw369.eng.add(rows);
    Nahw374.off = true; let R; try { R = Nahw374.facts(rows, j => Murib.line(rows, j)).map(r => Object.assign({}, r)); } finally { Nahw374.off = false; }
    const at = []; R.forEach((r, i) => { for (const q of N.RULES) { const a = q.may(R) && q.read(R, i, Nahw374); if (a) { at.push([i, Object.assign({ rule: q.id }, a)]); count(q.id); break; } } });
    rows = SentenceAnalyzer.analyze(x); if (id === 'bare') Nahw369.eng.add(rows); const F = B.sent(rows).R, L = [], proof = [], letters = []; F.forEach((r, i) => { const a = lean(r), b = lean(R[i]), d = {}; for (const f of new Set([...Object.keys(a), ...Object.keys(b)])) if (JSON.stringify(a[f]) !== JSON.stringify(b[f])) d[f] = a[f] === undefined ? null : a[f]; if (Object.keys(d).length) L.push([i, d]);
      if (B.letter(F, i)) letters.push(i); if (!r.noun) return; const mb = B.line(rows, i), y = Yaqin369.read(mb.ar || ''), role = y.cls === 'noun' && !y.offered.length ? y.role || null : null, p = B.decide(F, i), q = role && B.of(rows, i, mb, role), c = B.cases(r); if (p) count(p.rule); if (p || q || c) proof.push([i, role, p, q ? q.rule.id : null, c]); });
    if (at.length || proof.some(z => z[2]) || /^(?:ex |proof |hold |held$)/.test(id) || quiet++ < 40) out.push({ id, x, rows: R.map(lean), L, at, proof, letters }); }
  const cite = {}; for (const q of [...B.PROOFS, ...N.RULES]) cite[q.id] = [q.cite, q.src]; if (B.err || Nahw374.err) err = B.err || Nahw374.err;
  return { cite, order: { proofs: B.PROOFS.map(q => [q.id, q.office, q.tier, !!q.bare, q.needs || '', q.silent, q.ex]), causes: N.RULES.map(q => [q.id, q.ex]), holds: Object.fromEntries(Object.entries(B.HOLD).map(([k, h]) => [k, h.ex])), brakes: B.BRAKES.map(q => q.id) }, need: Tutarli492.NEED, sentences: list.length, hits, err, out }; })`;
module.exports = { RUN, HELD };
if (require.main === module) (async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH }); const p = await b.newPage();
  await p.addInitScript(() => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} });
  await p.goto('file://' + path.resolve(process.argv[3] || process.env.SMOKE_READER || path.join(__dirname, '../prototype/reader.html')), { waitUntil: 'load', timeout: 600000 });
  await p.waitForFunction(() => typeof STORIES !== 'undefined' && STORIES.length > 10 && (!window.BODY341 || BODY341.ready()), null, { timeout: 600000, polling: 1000 });
  const R = await p.evaluate(([f, s]) => (0, eval)(f)(s), [RUN, +(process.env.STEP || 29)]); await b.close();
  fs.writeFileSync(process.argv[2], JSON.stringify(R).replace(/\},\{"id"/g, '},\n{"id"') + '\n'); console.log('sentences', R.sentences, 'kept', R.out.length, JSON.stringify(R.hits), R.err);
})();
