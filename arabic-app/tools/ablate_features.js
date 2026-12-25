// Feature ablation for IrabModel. NOTE: `base` is the SHIPPED feature set, so
// every variant here ADDS to it — never re-add a feature that already ships,
// or the row scores a double count and reads as a regression.
// Run it BEFORE adding a feature and keep
// only what measurably helps — the length bucket earned its place this way,
// and a mim-initial flag and a shadda flag were dropped by the same run.
//   NODE_PATH=... CHROMIUM_PATH=... node tools/ablate_features.js
// Edit the `variants` map to try something new; `base` is always the
// shipped feature set, so every row is read against it.
// (v365-F fix365) every variant is graded HELD-OUT — IrabModel.crossVal(), the leave-one-story-out the smoke suite floors and the
// lab paints — not by training resubstitution (the old run() predicted the very tokens the model had been fitted on, so a
// feature that memorised won), and the variants forward ctx (prevFull / nextFull / the hood) to BASE: without it every
// neighbourhood feature the model ships was silently off in all rows, the base included.
const { chromium } = require('playwright-core');
const { pathToFileURL } = require('url'); const path = require('path');
(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH });
  const p = await b.newPage();
  await p.goto(pathToFileURL(path.resolve('prototype/reader.html')).href);
  const r = await p.evaluate(() => {
    const BASE = IrabModel.features.bind(IrabModel);
    const variants = {
      base: BASE,
      len:  (w,i,n,pv,ctx) => { const f = BASE(w,i,n,pv,ctx); const L = stripAr(w).replace(/[^ء-ي]/g,'').length;
             f.push('len-' + (L <= 3 ? L : L <= 5 ? '45' : '6')); return f; },
      mim:  (w,i,n,pv,ctx) => { const f = BASE(w,i,n,pv,ctx); const bare = stripAr(w).replace(/[^ء-ي]/g,'');
             if (/^م/.test(bare) && bare.length > 3) f.push('mim'); return f; },
      shad: (w,i,n,pv,ctx) => { const f = BASE(w,i,n,pv,ctx); if (/ّ/.test(w)) f.push('shadda'); return f; },
      all:  (w,i,n,pv,ctx) => { const f = BASE(w,i,n,pv,ctx); const bare = stripAr(w).replace(/[^ء-ي]/g,'');
             const L = bare.length; f.push('len-' + (L <= 3 ? L : L <= 5 ? '45' : '6'));
             if (/^م/.test(bare) && L > 3) f.push('mim');
             if (/ّ/.test(w)) f.push('shadda'); return f; },
    };
    // the held-out score: rows() re-featurised under the variant (its memo dropped), the cached validation dropped, crossVal() run
    const run = () => { IrabModel._model = null; IrabModel._rows = null; IrabModel._cv = null;
      const cv = IrabModel.crossVal(); const out = { top1: Math.round(cv.top1 * 1000) / 10, top2: Math.round(cv.top2 * 1000) / 10, n: cv.n };
      IrabModel._rows = null; IrabModel._cv = null; return out; };
    const out = {};
    for (const k of Object.keys(variants)) { IrabModel.features = variants[k]; out[k] = run(); }
    IrabModel.features = BASE;
    return out;
  });
  console.log(JSON.stringify(r, null, 1));
  await b.close();
})();
