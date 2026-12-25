// v373-RULE — the page's record of SaghirNasab373 (the diminutive and the nisba by the Alfiyya's chapters) for its Python twin.
//   node tools/saghir_page373.js OUT.json [--every N]     N = 1: every noun of the glossaries, vowelled and bare (the whole agreement run:
//     python3 -m unittest qissa_core.tests.test_saghir_nasab, SAGHIR373=OUT.json); the default writes the fixture (every 9th word + the books' own).
const { chromium } = require('playwright-core'); const fs = require('fs'); const path = require('path');
const BOOK = 'مُنْطَلِق مُغْتَلِم مُضَارِب مُقَدِّم زَعْفَرَان عَبْقَرِيّ مُسْلِمَات مُسْلِمِين حُبَارَى قَرْقَرَى لُغَّيْزَى قِيمَة مُوقِن نَاب عِيد حَمْرَاء سَكْرَان أَجْمَال سِنّ مَسَاجِد قُصَيّ أُمَيَّة عَدِيّ طَوِيلَة جَلِيلَة جُهَيْنَة قُلَيْلَة طَيِّب نَمِر إِبِل دُئِل شَجٍ قَاضٍ مُعْتَدٍ مُسْتَعْلٍ مُصْطَفًى حُبْلَى مَلْهًى جَمَزَى شَافِعِيّ مَرْمِيّ كِسَاء قُرَّاء بِنْت أُخْت عِدَة صِفَة حَيّ طَيّ الدُّنْيَا النَّصَارَى الْتِقَاء رَجُلٍ عَنْكَبُوت مُسْتَعَان مَحَلِّيّ كُرْسِيّ إِجْرَاء كِتَاب عُصْفُور مَدِينَة'.split(' ');
(async () => {
  const out = process.argv[2], every = process.argv.includes('--every') ? +process.argv[process.argv.indexOf('--every') + 1] : 9;
  require('./page_ready')(process.env.SMOKE_READER);   // (v380-SIZE) the page on disk is this tree's
  const b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH }); const p = await b.newPage();
  await p.addInitScript(() => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} });
  await p.goto('file://' + path.resolve(process.env.SMOKE_READER || path.join(__dirname, '../prototype/reader.html')), { waitUntil: 'load', timeout: 600000 });
  await p.waitForFunction(() => typeof STORIES !== 'undefined' && STORIES.length > 10, null, { timeout: 600000, polling: 1000 });
  const R = await p.evaluate(([BOOK, every]) => {
    const seen = new Set(), ws = []; for (const st of STORIES) for (const e of Object.values(st.glossary || {})) { if (!e || !/noun/.test(e.pos || '')) continue; const l = String(e.lemma || '').normalize('NFC').split(/[(\s]/)[0]; if (l && !seen.has(l)) { seen.add(l); ws.push(l); } }
    const all = ws.concat(ws.map(w => stripAr(w)).filter(w => !seen.has(w) && seen.add(w))).sort().filter((w, i) => i % every === 0);
    const book = BOOK.concat(BOOK.map(w => stripAr(w))).map(w => w.normalize('NFC')); const list = [...new Set(book.concat(all))];
    const f = r => !r ? null : r.refuse ? { refuse: r.id } : { out: r.out, rule: r.id, ...(r.alt ? { alt: r.alt } : {}) };
    const facts = {}, rows = [];
    for (const w of list) { const x = SaghirNasab373.fact(w); if (x) facts[w] = { ...x, gloss: SaghirNasab373.gloss(w) }; rows.push([w, f(SaghirNasab373.tasgir(w)), f(SaghirNasab373.nisba(w))]); }
    return { rules: Object.fromEntries(Object.entries(SaghirNasab373.RULES).map(([k, v]) => [k, [v.ar, v.cite]])), heard: Object.keys(IsmEngine.SEMAI_NISBA), feminine: [...IsmEngine.SEMAI_FEM], facts, rows };
  }, [BOOK, every]);
  fs.writeFileSync(out, JSON.stringify(R, null, 0).replace(/\],\[/g, '],\n[') + '\n'); await b.close(); console.log('words', R.rows.length, 'answered', R.rows.filter(r => r[1] || r[2]).length);
})();
