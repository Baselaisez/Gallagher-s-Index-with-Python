// v374-QWD — the page's record of Saghir374 (more of al-Raḍī's and Ibn ʿAqīl's diminutive and nisba) for its Python twin.
//   node tools/saghir_page374.js OUT.json [--every N]     N = 1: every noun of the glossaries, vowelled and bare (SAGHIR374=OUT.json python3 -m unittest
//   qissa_core.tests.test_saghir374); the default writes the fixture (every 12th word + the books' own).
const { chromium } = require('playwright-core'); const fs = require('fs'); const path = require('path');
const BOOK = 'صِلِّيَان عَبَوْثَرَان قَرَعْبَلَانَة مَاء سِقَايَة تَرْقُوَة عَفَنْجَج مَنْجَنِين عَطَوَّد حَبَنْطَى أجمال عبقري سَمَاء كِسَاء عَطَاء قَضَاء إِدَاوَة قَلَنْسُوَة مُقْشَعِرّ مُحْرَنْجِم اِحْرِنْجَام اِفْتِقَار اِنْطِلَاق اِسْتِخْرَاج اِضْطِرَاب قَمَحْدُوَة سُلَحْفَاة طُمَأْنِينَة قُشَعْرِيرَة عَنْتَرِيس مَنْجَنِيق خَنْشَلِيل عَيْضَمُوز جَحَنْفَل عَجَنَّس عَنْكَبُوت إِبْرَاهِيم إِسْمَاعِيل مُدَحْرِج مُقَوَّم مُقَدِّم مُنْطَلِق مُسْتَنْكَر اِتِّفَاق الْتِقَاء تَأَوُّل رَايَة آيَة غَايَة شَاء اِثْنَان شَقَاوَة بَعْلَبَكّ الْفَرَائِض مَسَاجِد أَنْصَار كِتَاب عُصْفُور رَجُل مُرْتَضَى'.split(' ')
  .concat(['تَأَبَّطَ شَرًّا', 'ابْنُ الزُّبَيْرِ', 'أَبُو بَكْرٍ', 'عَبْدُ الْأَشْهَلِ', 'عَبْدُ الْقَيْسِ', 'امْرُؤُ الْقَيْسِ', 'غُلَامُ زَيْدٍ', 'رجل صالح']);
(async () => {
  const out = process.argv[2], every = process.argv.includes('--every') ? +process.argv[process.argv.indexOf('--every') + 1] : 12;
  require('./page_ready')(process.env.SMOKE_READER);   // (v380-SIZE) the page on disk is this tree's
  const b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH }); const p = await b.newPage();
  await p.addInitScript(() => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} });
  await p.goto('file://' + path.resolve(process.env.SMOKE_READER || path.join(__dirname, '../prototype/reader.html')), { waitUntil: 'load', timeout: 600000 });
  await p.waitForFunction(() => typeof STORIES !== 'undefined' && STORIES.length > 10, null, { timeout: 600000, polling: 1000 });
  const R = await p.evaluate(([BOOK, every]) => {
    const seen = new Set(), ws = []; for (const st of STORIES) for (const e of Object.values(st.glossary || {})) { if (!e || !/noun/.test(e.pos || '')) continue; const l = String(e.lemma || '').normalize('NFC').split(/[(\s]/)[0]; if (l && !seen.has(l)) { seen.add(l); ws.push(l); } }
    const all = ws.concat(ws.map(w => stripAr(w)).filter(w => !seen.has(w) && seen.add(w))).sort().filter((w, i) => i % every === 0);
    const book = BOOK.concat(BOOK.map(w => stripAr(w))).map(w => w.normalize('NFC')), list = [...new Set(book.concat(all))], nisba = {}, facts = {}, rows = [];
    const f = r => !r ? null : r.refuse ? { refuse: r.id } : { out: r.out, rule: r.id, cite: r.cite, ...(r.alt ? { alt: r.alt } : {}), ...(r.also ? { also: r.also } : {}), ...(r.who ? { who: r.who } : {}) };
    // what the two rules that end in the whole nisba engine ask it
    const n2 = IsmEngine.nisba2; IsmEngine.nisba2 = function(x){ const r = n2.call(IsmEngine, x); if (IsmEngine._rec) nisba[x] = r && r.out ? [r.out, r.alt || null] : null; return r; };
    for (const w of list) { for (const k of [w, ...w.split(' ').map(x => x.replace(/[ًٌٍَُِْ]$/, ''))]) { const x = SaghirNasab373.fact(k); if (x) facts[k] = { ...x, gloss: SaghirNasab373.gloss(k) }; } IsmEngine._rec = true; const n = f(Saghir374.nisba(w)); IsmEngine._rec = false; rows.push([w, f(Saghir374.tasgir(w)), n]); }
    IsmEngine.nisba2 = n2; delete IsmEngine._rec;
    return { cites: Object.fromEntries([...Saghir374.TASGIR, ...Saghir374.NISBA, Saghir374.MURAKKAB].map(r => [r.id, r.cite])), nisba, facts, rows };
  }, [BOOK, every]);
  fs.writeFileSync(out, JSON.stringify(R, null, 0).replace(/\],\[/g, '],\n[') + '\n'); await b.close(); console.log('words', R.rows.length, 'answered', R.rows.filter(r => r[1] || r[2]).length);
})();
