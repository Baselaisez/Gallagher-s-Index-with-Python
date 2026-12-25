// v371-F — node tools/ledger/fawaid_prove.js <in.json> <out.json>: run Jāmī's examples (and the hand probes) in ONE page
const fs = require('fs'), path = require('path'); const { chromium } = require('playwright-core');
(async () => {
  const [inf, out] = process.argv.slice(2); const I = JSON.parse(fs.readFileSync(inf, 'utf8')); const src = require('./fawaid_probe_eval.js');
  require('../page_ready')(process.env.SMOKE_READER);   // (v380-SIZE) the page on disk is this tree's
  const b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH }); const p = await b.newPage();
  await p.addInitScript(() => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} });
  await p.goto('file://' + path.resolve(process.env.SMOKE_READER || path.join(__dirname, '../../prototype/reader.html')), { waitUntil: 'load', timeout: 600000 });
  await p.waitForFunction(() => typeof SentenceAnalyzer !== 'undefined' && typeof STORIES !== 'undefined' && STORIES.length > 10, null, { timeout: 600000, polling: 1000 });
  const R = await p.evaluate(([src, I]) => { const L = (0, eval)(src); const o = { probes: {}, hand: {} };
    for (const x of I.probes) o.probes[x.id] = L.run(x); for (const x of I.hand) o.hand[x.id] = L.run(x); return o; }, [src, I]);
  fs.writeFileSync(out, JSON.stringify(R)); const n = Object.values(R.probes).filter(x => x.ok).length;
  console.log('probes', n, '/', Object.keys(R.probes).length, 'hand', Object.values(R.hand).filter(x => x.ok).length, '/', Object.keys(R.hand).length); await b.close();
})();
