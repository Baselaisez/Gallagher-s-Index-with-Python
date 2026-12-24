// v368-M — runs probes in the built page once: node tools/ledger/mughni_prove.js <in.json> <out.json>   (in: {name: [probes], …})
const { chromium } = require('playwright-core'); const fs = require('fs'); const path = require('path');
(async () => {
  require('../page_ready')(process.env.SMOKE_READER);   // (v380-SIZE) the page on disk is this tree's
  const b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH }); const p = await b.newPage();
  await p.addInitScript(() => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} });
  await p.goto('file://' + path.resolve(process.env.SMOKE_READER || path.join(__dirname, '../../prototype/reader.html')), { waitUntil: 'load', timeout: 600000 });
  await p.waitForFunction(() => typeof SentenceAnalyzer !== 'undefined' && typeof Murib !== 'undefined' && typeof STORIES !== 'undefined' && STORIES.length > 10, null, { timeout: 600000, polling: 1000 });
  const src = fs.readFileSync(path.join(__dirname, 'mughni_probe.js'), 'utf8'); const fn = src.slice(src.indexOf('(probes)'));
  const sets = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')); const out = {};
  for (const k of Object.keys(sets)) {
    out[k] = [];
    for (let i = 0; i < sets[k].length; i += 60) out[k].push(...await p.evaluate(([f, ps]) => (0, eval)('(' + f + ')')(ps), [fn, sets[k].slice(i, i + 60)]));
  }
  fs.writeFileSync(process.argv[3], JSON.stringify(out)); await b.close();
})();
