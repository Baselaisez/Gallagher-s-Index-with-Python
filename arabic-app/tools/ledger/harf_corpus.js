// v368-M (tag mughni368) — the particle rules against the CORPUS, before / after, in ONE page session:
//   node tools/ledger/harf_corpus.js <out.json> [--time]
// Every story sentence is read as a typed sentence would be (its words joined, SentenceAnalyzer.analyze + Murib.line); for every
// particle word the line WITHOUT the v368-M rules (Mughni368.off = true) and WITH them is set against the AUTHORED iʿrāb line of the
// same token (only sentences the analyzer splits into the authored tokens). A changed line is counted:
//   agrees      — the authored line says what the rule says (the rule's own words, letters, harakāt folded: table SAY);
//   silent      — the authored line does not speak of it;
//   contradicts — the authored line names a rival of it (SAY's second pattern).
// --time: the A/B reading time of 200 corpus sentences (every word's line; rules off / on swapped sentence by sentence), median of 5 rounds.
const { chromium } = require('playwright-core'); const fs = require('fs'); const path = require('path');
(async () => {
  require('../page_ready')(process.env.SMOKE_READER);   // (v380-SIZE) the page on disk is this tree's
  const b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH }); const p = await b.newPage();
  await p.addInitScript(() => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} });
  await p.goto('file://' + path.resolve(process.env.SMOKE_READER || path.join(__dirname, '../../prototype/reader.html')), { waitUntil: 'load', timeout: 600000 });
  await p.waitForFunction(() => typeof SentenceAnalyzer !== 'undefined' && typeof STORIES !== 'undefined' && STORIES.length > 10, null, { timeout: 600000, polling: 1000 });
  const n = await p.evaluate(() => { window.__S = []; for (const st of STORIES) { let chs; try { chs = st.chapters; } catch (e) { continue; } if (!Array.isArray(chs)) continue;
    chs.forEach((ch, ci) => (ch.sentences || []).forEach((s, si) => { const t = (s.tokens || []).filter(x => x && x.s && x.s.full); if (t.length >= 2 && t.length <= 40) window.__S.push({ id: st.id + ':' + ci + ':' + si, t }); })); }
    return window.__S.length; });
  const out = { sentences: n, aligned: 0, particles: 0, fallback_before: 0, fallback_after: 0, changed: 0, agrees: 0, silent: 0, contradicts: 0, byRule: {}, samples: [], fallbackWords: {} };
  const step = 400;
  for (let a = 0; a < n; a += step) {
    const r = await p.evaluate(([a, z]) => {
      const H = x => String(x || '').normalize('NFC').replace(/[ً-ْٰـ]/g, '').replace(/[أإآٱ]/g, 'ا').replace(/ى/g, 'ي').replace(/ة/g, 'ه');
            const FB = /^حَرْفٌ لَا مَحَلَّ/; const o = { aligned: 0, particles: 0, fb0: 0, fb1: 0, changed: [], fbw: {} };
      const has = typeof Mughni368 !== 'undefined';
      for (const s of window.__S.slice(a, z)) {
        const text = s.t.map(x => x.s.full + (x.punctAfter || '')).join(' ');
        let rows; try { rows = SentenceAnalyzer.analyze(text); } catch (e) { continue; }
        if (rows.length !== s.t.length) continue; o.aligned++;
        for (let i = 0; i < rows.length; i++) { if ((rows[i].kind || '') !== 'particle') continue; o.particles++;
          let l0 = '', l1 = '';
          if (has) Mughni368.off = true; try { l0 = (Murib.term(rows[i], rows, i) || {}).ar || ''; } catch (e) {} if (has) Mughni368.off = false;
          try { l1 = (Murib.term(rows[i], rows, i) || {}).ar || ''; } catch (e) {}
          if (FB.test(l0)) { o.fb0++; const k = H(rows[i].w); o.fbw[k] = (o.fbw[k] || 0) + 1; } if (FB.test(l1)) o.fb1++;
          if (l0 !== l1) { const au = H((s.t[i].irab || {}).ar || ''), A = H(l0), B = H(l1);
            const added = B.split(/[^ء-ي]+/).filter(w => w.length > 2 && !A.includes(w)); const rule = (Murib.term(rows[i], rows, i) || {}).m368 || '?';
            // what the rule asserts (letters), and what in an authored line would speak against it
            const SAY = { harfDamirJarr: [/حرف جر|جار|في محل جر/, /حرف (نصب|عطف|شرط)/], harfDamirInna: [/اسمها|اسمه|اسم (ان|ليت|لعل|لكن|كان)|نصب/, /حرف جر/], qadMadi: [/تحقيق/, /تقليل/],
              lawlaTahdid: [/تحضيض|عرض/, /امتناع/], lawlaTawbikh: [/توبيخ|تنديم|تحضيض|عرض/, /امتناع/], alaArd: [/عرض|تحضيض|استفهام/, /استفتاح|تنبيه/], alaTanbih: [/استفتاح|تنبيه/, /عرض|تحضيض/],
              awNasb: [/بمعني الا|بمعني الي|الا ان|الي ان|مضمره/, /تخيير|شك|تنويع|اباحه|تقسيم/], anTafsir: [/تفسير|مفسره|مصدري/, /زائده/], immaTafsil: [/تفصيل|تخيير|شك|ابهام|اباحه/, /شرط/],
              amMuttasila: [/عطف|متصله|منقطعه|معادله/, /زائده/], idhaHal: [/للحال|ظرف/, /فجائيه|مفاج/] }[rule];
            let v = 'silent';
            if (au && SAY) v = SAY[0].test(au) ? 'agrees' : SAY[1].test(au) ? 'contradicts' : 'silent';
            if (au && rule === 'qadMadi' && /تقليل/.test(au)) v = 'contradicts';
            if (au && rule === 'immaTafsil' && /شرط/.test(au)) v = 'contradicts';
            if (au && rule === 'awNasb' && SAY[1].test(au) && !/الا ان|الي ان|مضمره/.test(au)) v = 'contradicts';
            o.changed.push({ id: s.id + ':' + i, w: rows[i].w, rule, v, s: text.slice(0, 220), before: l0.slice(0, 90), after: l1.slice(0, 160), authored: ((s.t[i].irab || {}).ar || '').slice(0, 140) }); } } }
      return o; }, [a, Math.min(n, a + step)]);
    out.aligned += r.aligned; out.particles += r.particles; out.fallback_before += r.fb0; out.fallback_after += r.fb1;
    for (const [k, v] of Object.entries(r.fbw)) out.fallbackWords[k] = (out.fallbackWords[k] || 0) + v;
    for (const c of r.changed) { out.changed++; out[c.v]++; const R = out.byRule[c.rule] = out.byRule[c.rule] || { n: 0, agrees: 0, silent: 0, contradicts: 0 }; R.n++; R[c.v]++;
      if (c.v === 'contradicts' || out.samples.filter(x => x.rule === c.rule && x.v === c.v).length < 4) out.samples.push(c); }
  }
  out.fallbackWords = Object.fromEntries(Object.entries(out.fallbackWords).sort((x, y) => y[1] - x[1]).slice(0, 80));
  if (process.argv.includes('--time')) {
    // the LINE phase alone (analyze is the same code either way and ten times dearer): each sentence analysed twice (fresh rows, untimed),
    // then every word's line timed with the rules off and on, the order swapped from sentence to sentence — machine load cancels out
    out.time = await p.evaluate(() => { const S = []; const step = Math.max(1, Math.floor(window.__S.length / 200)); for (let i = 0; i < window.__S.length && S.length < 200; i += step) S.push(window.__S[i].t.map(x => x.s.full + (x.punctAfter || '')).join(' '));
      const lines = (rows, off) => { Mughni368.off = off; const t0 = performance.now(); for (let i = 0; i < rows.length; i++) Murib.line(rows, i); return performance.now() - t0; };
      const A = [], B = []; let an = 0;
      for (let k = 0; k < 6; k++) { let a = 0, b = 0; S.forEach((s, n) => { const t0 = performance.now(); const r1 = SentenceAnalyzer.analyze(s), r2 = SentenceAnalyzer.analyze(s); if (k) an += (performance.now() - t0) / 2;
          if ((n + k) % 2) { a += lines(r1, true); b += lines(r2, false); } else { b += lines(r1, false); a += lines(r2, true); } }); if (k) { A.push(a); B.push(b); } }
      Mughni368.off = false; const med = x => x.slice().sort((p, q) => p - q)[2];
      return { sentences: S.length, rounds: 5, lines_off_ms: A.map(x => Math.round(x)), lines_on_ms: B.map(x => Math.round(x)), median_off: Math.round(med(A)), median_on: Math.round(med(B)), analyze_ms_per_round: Math.round(an / 5) }; });
  }
  fs.writeFileSync(process.argv[2], JSON.stringify(out, null, 1)); await b.close();
  console.log(JSON.stringify({ sentences: out.sentences, aligned: out.aligned, particles: out.particles, fallback_before: out.fallback_before, fallback_after: out.fallback_after, changed: out.changed, agrees: out.agrees, silent: out.silent, contradicts: out.contradicts, byRule: out.byRule, time: out.time }));
})();
