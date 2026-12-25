// v371-S — run every probe of tools/ledger/lamiyya_probes.json in ONE page and write tools/ledger/.lamiyya-proof-cache.json
//   node tools/ledger/lamiyya_prove.js            (CHROMIUM_PATH, NODE_PATH as for the smoke suite)
const fs = require('fs'), path = require('path'); const { chromium } = require('playwright-core');
(async () => {
  const P = JSON.parse(fs.readFileSync(path.join(__dirname, 'lamiyya_probes.json'), 'utf8')).probes;
  const src = require('./lamiyya_probe_eval.js')(require('./sarf_probe_eval.js'));
  require('../page_ready')(process.env.SMOKE_READER);   // (v380-SIZE) the page on disk is this tree's
  const b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH }); const p = await b.newPage();
  await p.addInitScript(() => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} });
  await p.goto('file://' + path.resolve(process.env.SMOKE_READER || path.join(__dirname, '../../prototype/reader.html')), { waitUntil: 'load', timeout: 600000 });
  await p.waitForFunction(() => typeof Lamiyya371 !== 'undefined' && typeof STORIES !== 'undefined' && STORIES.length > 10, null, { timeout: 600000, polling: 1000 });
  const R = await p.evaluate(([src, P]) => { const L = (0, eval)(src); const out = {};
    for (const [id, ps] of Object.entries(P)) out[id] = ps.map(x => ({ ...x, ...L.run(x) }));
    let sh = null; try { const S = Lamiyya371.shelf(); sh = { r1: { n: S.r1.n, agree: S.r1.agree, contra: S.r1.contra }, r2: { n: S.r2.n, agree: S.r2.agree, other: S.r2.other, contra: S.r2.contra } }; } catch (e) {}
    return { out, shelf: sh }; }, [src, P]);
  fs.writeFileSync(path.join(__dirname, '.lamiyya-proof-cache.json'), JSON.stringify(R, null, 0));
  const c = {}; Object.values(R.out).flat().forEach(x => { c[x.v] = (c[x.v] || 0) + 1; });
  console.log('probes', JSON.stringify(c), 'shelf r1', R.shelf && R.shelf.r1.agree + '/' + R.shelf.r1.n, 'r2', R.shelf && R.shelf.r2.agree + '/' + R.shelf.r2.n);
  await b.close();
})();
