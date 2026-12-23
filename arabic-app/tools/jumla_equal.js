#!/usr/bin/env node
/* (v367-S) The Jumla lab's typed-sentence output, proved equal before and after a speed change.
   node tools/jumla_equal.js <reader.html> <out.json> [N=200]
   Takes N corpus sentences (every k-th sentence of every story, 3–16 words; even ones typed bare — no vowels —, odd ones
   with the story's vowels; even in Turkish, odd in English) and records the #jumlaOut innerHTML of the one-shot
   renderJumlaOut() for each, hashed. When the page has the stepped path (Jumla367), each sentence is FIRST read by the
   stepped path (a slice per step — window.__QISSA_JUMLA367_B —, its skeleton painted between, other tasks free to run) and only then by the one-shot render: the two
   strings must be identical (the stepped reading is awaited to its own end — Jumla367's `after` hook, v373-HAD). Compare the out.json of two readers with:  node tools/jumla_equal.js --diff a.json b.json */
const fs = require('fs'), path = require('path'), crypto = require('crypto');
if (process.argv[2] === '--diff') {
  const a = JSON.parse(fs.readFileSync(process.argv[3])), b = JSON.parse(fs.readFileSync(process.argv[4]));
  const d = a.rows.filter((r, i) => !b.rows[i] || b.rows[i].s !== r.s || b.rows[i].h !== r.h);
  console.log(`${a.rows.length} vs ${b.rows.length} sentences; ${d.length} differ` + (d.length ? ': ' + d.slice(0, 5).map(r => r.s).join(' | ') : ''));
  process.exit(d.length || a.rows.length !== b.rows.length ? 1 : 0);
}
const { chromium } = require('playwright-core');
(async () => {
  const file = path.resolve(process.argv[2]), out = process.argv[3], N = +(process.argv[4] || 200);
  const b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH });
  const p = await b.newPage(); await p.addInitScript(() => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} });
  await p.goto('file://' + file, { waitUntil: 'load', timeout: 300000 });
  await p.waitForFunction(() => typeof STORIES !== 'undefined' && STORIES.length > 10 && (!window.BODY341 || BODY341.ready()), null, { timeout: 300000 });
  const r = await p.evaluate(async (N) => {
    const sample372 = () => { const a = []; for (const st of STORIES) for (const c of (st.chapters || [])) for (const s of (c.sentences || [])) for (const t of (s.tokens || [])) { a.push(t.s && typeof t.s === 'object' ? t.s.full : t.s); if (a.length > 50) return a; } return a; };
    if (!sample372().some(x => typeof x === 'string' && /[ء-ي]/.test(x))) throw new Error('jumla_equal: the shelf gave no Arabic word — the sample is empty');
    const strip = t => t.replace(/[ً-ْٰـ]/g, '');
    const all = []; for (const st of STORIES) for (const c of (st.chapters || [])) for (const s of (c.sentences || [])) { const w = (s.tokens || []).map(t => t.s && typeof t.s === 'object' ? t.s.full : t.s).filter(x => x && typeof x === 'string');   /* (v372-ENG) a token's `s` is an object now: the tool had been typing «[object Object]» */ if (w.length >= 3 && w.length <= 16) all.push(w.join(' ')); }
    const k = Math.max(1, Math.floor(all.length / N)), pick = []; for (let i = 0; i < all.length && pick.length < N; i += k) pick.push(pick.length % 2 ? all[i] : strip(all[i]));
    window.__QISSA_JUMLA367_B = 0.01;   /* every yield its own task: the skeleton paints between every step */
    const host = document.createElement('div'); host.id = 'jumlaOut'; document.body.appendChild(host);
    const stepped = typeof Jumla367 === 'object'; const rows = []; let diff = 0, sk = 0; const t0 = performance.now();
    for (let i = 0; i < pick.length; i++) {
      state.uiLang = i % 2 ? 'en' : 'tr'; conjState.jumla = pick[i]; let hs = null;
      /* (v373-HAD) wait for the stepped reading's OWN end (Jumla367.done → `after`): the old poll stopped at the first moment the host held no skeleton —
         right after run(), while it still held the PREVIOUS sentence's finished reading — and compared that with this sentence's one-shot render
         (299 of 600 «differ» on every page). A skeleton seen on the way is counted as before; a reading that never ends fails the tool. */
      if (stepped) { const end = new Promise(res => { Jumla367.after = res; }); let fin = false; end.then(() => { fin = true; }); Jumla367.run();
        for (let n = 0; n < 12000 && !fin; n++) { if (host.querySelector('.w367')) sk++; await new Promise(r => setTimeout(r, 5)); }
        if (!fin) throw new Error('jumla_equal: the stepped reading of sentence ' + i + ' never ended'); hs = host.innerHTML; }
      renderJumlaOut(); const h = host.innerHTML; if (stepped && hs !== h) diff++;
      rows.push({ s: pick[i], h: require_hash(h) });
    }
    function require_hash(x) { let a = 2166136261 >>> 0, c = 0; for (let j = 0; j < x.length; j++) { a ^= x.charCodeAt(j); a = Math.imul(a, 16777619) >>> 0; c = (c * 31 + x.charCodeAt(j)) >>> 0; } return a.toString(16) + c.toString(16) + ':' + x.length; }
    return { n: pick.length, stepped, steppedDiffer: diff, skeletonsSeen: sk, ms: Math.round(performance.now() - t0), rows };
  }, N);
  r.reader = file; r.sha = crypto.createHash('sha1').update(JSON.stringify(r.rows)).digest('hex');
  fs.writeFileSync(out, JSON.stringify(r)); console.log(JSON.stringify({ n: r.n, stepped: r.stepped, steppedDiffer: r.steppedDiffer, skeletonsSeen: r.skeletonsSeen, ms: r.ms, sha: r.sha }));
  await b.close(); process.exit(r.steppedDiffer ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
