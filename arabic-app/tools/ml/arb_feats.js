// Dump the noun-or-verb arbiter's training table — every corpus sentence read from bare letters with the author's hints withheld,
// the candidates Arb368.cands() names (a bare word read noun or verb whose letters are BOTH on the shelf), the features Arb368.feats()
// computes (one feature function, no copy) and the author's part of speech. tools/ml/train_arb.py trains on it.
//   NODE_PATH=… CHROMIUM_PATH=… node tools/ml/arb_feats.js [reader.html] > /tmp/arb_feats.json
const { chromium } = require('playwright-core');
const path = require('path');
const FILE = process.argv[2] || path.resolve(__dirname, '../../prototype/reader.html');
(async () => {
  require('../page_ready')(FILE);   // (v380-SIZE) the page on disk is this tree's
  const b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH || '/opt/pw-browsers/chromium-1194/chrome-linux/chrome' });
  const p = await b.newPage(); p.on('pageerror', e => console.error('PAGEERR', e.message)); p.setDefaultTimeout(0);
  await p.goto('file://' + FILE); await p.waitForFunction(() => typeof window.__qissaBootedAt === 'number', null, { timeout: 300000 });
  const plan = await p.evaluate(() => STORIES.map(st => st.id));
  const rows = [];
  for (const id of plan) {
    const part = await p.evaluate(id => { const out = []; const st = STORIES.find(s => s.id === id);
      const wasH = DabtEngine._noHints365, wasT = Arb368._tap; DabtEngine._noHints365 = true; Arb368._tap = [];
      try { st.chapters.forEach(ch => ch.sentences.forEach(sn => { const toks = sn.tokens; Arb368._tap.length = 0;
        try { DabtEngine.vowel(toks.map(t => t.s.full).join(' '), 'full'); } catch (e) { return; }
        const T = Arb368._tap.find(x => x.n === toks.length); if (!T) return;
        T.C.forEach(c => { const pos = toks[c.i].pos || ''; if (/^(noun|verb|propn|adj)$/.test(pos)) out.push([st.id, pos === 'verb' ? 'V' : 'N', c.e, c.f]); }); })); }
      finally { DabtEngine._noHints365 = wasH; Arb368._tap = wasT; }
      return out; }, id);
    rows.push(...part); console.error(id, rows.length);
  }
  process.stdout.write(JSON.stringify(rows));
  await b.close();
})();
