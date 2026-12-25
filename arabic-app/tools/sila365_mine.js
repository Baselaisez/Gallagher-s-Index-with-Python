// (v365-M · sila365) node tools/sila365_mine.js prototype/reader.html <out.json> — for every token whose authored line names it a jārr:
// the line's own reading (GrammarAudit339.taalluqRead) and TaalluqEngine's attachment over SentenceAnalyzer's rows → tools/sila365.py
const { chromium } = require('playwright-core'); const fs = require('fs');
const MINE = String.raw`
(async () => {
  if (typeof BODY341 !== "undefined" && BODY341.ready && !BODY341.ready()) { for (let k = 0; k < 600 && !BODY341.ready(); k++) await new Promise(r => setTimeout(r, 200)); }
  const out = []; const flat = x => stripAr(x || "").replace(/[^ء-ي]/g, "");
  const JR = /حرف جر|حرف تشبيه وجر|حرف قسم وجر|مجرور ب/;
  let ns = 0, bad = 0;
  for (const st of STORIES) for (const ch of (st.chapters || [])) for (const sen of ch.sentences) {
    ns++;
    let rows; try { rows = SentenceAnalyzer.analyze(sen.tokens.map(t => t.s.full).join(" ")); } catch (e) { bad++; continue; }
    if (rows.length !== sen.tokens.length) { bad++; continue; }
    sen.tokens.forEach((t, i) => {
      const a = stripAr((t.irab || {}).ar || "");
      if (!/حرف (جر|تشبيه وجر|قسم وجر)/.test(a)) return;
      let R = null; try { R = GrammarAudit339.taalluqRead((t.irab || {}).ar); } catch (e) {}
      let got = null; try { got = TaalluqEngine.of(rows, i); } catch (e) {}
      out.push([st.id, ch.n, sen.id, i, R ? { md: !!R.md, want: R.want || "", vb: !!R.verbBefore, same: R.sameAs || "" } : null,
        got ? { k: got.kind, at: got.at, w: got.word } : null]);
    });
  }
  return { ns, bad, out };
})()
`;
(async () => {
  require('./page_ready')(process.argv[2]);   // (v380-SIZE) the page on disk is this tree's
  const b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH });
  const p = await b.newPage();
  p.on('pageerror', e => console.error('pageerror', String(e).slice(0, 300)));
  await p.addInitScript(() => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} });
  await p.goto('file://' + process.argv[2], { waitUntil: 'load', timeout: 600000 });
  await p.waitForFunction(() => typeof STORIES !== 'undefined' && STORIES.length > 10, null, { timeout: 600000 });
  const r = await p.evaluate(MINE);
  fs.writeFileSync(process.argv[3], JSON.stringify(r));
  console.log('ok', String(JSON.stringify(r)).length);
  await b.close();
})();
