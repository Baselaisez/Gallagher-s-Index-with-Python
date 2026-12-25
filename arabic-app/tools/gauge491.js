#!/usr/bin/env node
/* gauge491.js (v491-ANL) — what the word card shows a beginner: 60 words drawn at random (fixed seed) from ten level 1 stories, the meaning tab and the iʿrāb tab as they open.
     node tools/gauge491.js [PAGE.html] [tr|en]
   Prints: words a card shows (Arabic and Latin), distinct terms of content/i18n/plain_terms.json that stand in it, those that cannot be tapped for a plain sentence, asides of
   gloss_here.json that stand where they are not true, cards that show the other language's gloss, cards that show a line about the workshop, cards without the author's mark. */
const { chromium } = require("playwright-core"), fs = require("fs"), path = require("path"), R = path.join(__dirname, "..");
const page0 = path.resolve(process.argv[2] || path.join(R, "prototype/reader.html")), lang = process.argv[3] || "tr";
const P = JSON.parse(fs.readFileSync(path.join(R, "content/i18n/plain_terms.json"), "utf8")).terms, H = JSON.parse(fs.readFileSync(path.join(R, "content/rules/gloss_here.json"), "utf8")).lexes;
(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH || undefined }), pg = await (await b.newContext({ viewport: { width: 390, height: 844 } })).newPage();
  await pg.addInitScript(l => { localStorage.setItem("qissa-welcomed", "1"); localStorage.setItem("qissa-lang", l); }, lang);
  await pg.goto("file://" + page0); await pg.waitForFunction(() => typeof Illa346 !== "undefined" && typeof STORIES !== "undefined" && STORIES.length > 10);
  const r = await pg.evaluate(async ({ P, H, lang }) => {
    let z = 491; const rnd = n => { z = (z * 1103515245 + 12345) % 2147483648; return Math.floor(z / 2147483648 * n); }, w = ms => new Promise(r => setTimeout(r, ms));
    const L1 = STORIES.filter(s => s.level === 1).sort((a, b) => a.id < b.id ? -1 : 1), pick = []; while (pick.length < 10 && L1.length) pick.push(L1.splice(rnd(L1.length), 1)[0]);
    const E = f => f.replace(/^=/, "").replace(/[.*+?^${}()|[\]\\]/g, "\\$&"), re = P.map(t => [t.id, new RegExp("(?<![\\p{L}'’-])(" + t["forms_" + lang].filter(f => f[0] !== "=").map(E).join("|") + ")(?![\\p{L}])", "iu")]).filter((x, i) => P[i]["forms_" + lang].some(f => f[0] !== "="));
    const o = { stories: pick.map(s => s.id), cards: 0, words: 0, wordsM: 0, wordsI: 0, terms: 0, bare: 0, asides: 0, other: 0, shop: 0, noMark: 0, bareIds: {} };
    for (const st of pick) { openStory(st); await w(50); const T = []; CUR.chapters.forEach(ch => ch.sentences.forEach(sen => sen.tokens.forEach((t, ti) => T.push([t, sen, ti])))); 
      for (let i = 0; i < 6; i++) { const [t, sen, ti] = T[rnd(T.length)]; o.cards++; let all = "", n = 0;
        for (const tab of ["word", "irab"]) { openWord(t, document.body, tab, { sen, ti }); await w(30); const tx = document.getElementById("sheetInner").innerText, k = tx.split(/\s+/).filter(x => /\p{L}/u.test(x)).length; o[tab === "word" ? "wordsM" : "wordsI"] += k; o.words += k; all += "\n" + tx;
          if (tab === "word") { const g2 = document.querySelector("#sheetInner .w-g2"); if (g2 && g2.checkVisibility()) o.other++; }
          else { if (/ML modeli|Zabt motoru|ML model|Ḍabṭ engine/i.test(tx)) o.shop++; if (!document.querySelector("#sheetInner .vm-row .vmark") || !document.querySelector("#sheetInner .vm-row .vmark").checkVisibility()) o.noMark++;
            const has = new Set([...document.querySelectorAll("#sheetInner .tr491")].map(x => x.dataset.term)), root = [...document.querySelectorAll("#sheetInner .irab-en, #sheetInner .n492-l > li, #sheetInner .illa-one, #sheetInner .gov-card > p")].map(x => x.innerText.replace(/«[^»]*»/g, "«»")).join("\n");
            re.forEach(([id, x]) => { if (x.test(root)) { o.terms++; if (!has.has(id)) { o.bare++; o.bareIds[id] = (o.bareIds[id] || 0) + 1; } } }); } }
        const r = H[t.lex], at = r && r.at[st.id]; if (r && at === undefined && all.includes(r[lang].replace(/^[;\s]+/, ""))) o.asides++; } }
    return o; }, { P, H, lang });
  const m = k => (r[k] / r.cards).toFixed(1); console.log(`${path.basename(page0)} ${lang}: ${r.cards} words from ${r.stories.length} stories; a card shows ${m("wordsM")} words in the meaning tab, ${m("wordsI")} in the iʿrāb tab; terms ${r.terms}, without a plain sentence ${r.bare}; asides out of place ${r.asides}; other language shown ${r.other}; workshop lines ${r.shop}; mark not visible ${r.noMark}`);
  if (r.bare) console.log("  " + JSON.stringify(r.bareIds)); console.log("  " + r.stories.join(", ")); await b.close();
})().catch(e => { console.error(e); process.exit(1); });
