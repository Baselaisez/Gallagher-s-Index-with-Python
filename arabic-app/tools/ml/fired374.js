/* (v374-ML) how often the second table's filter and guard fire, by rule, on a page built by two_tables374.py. Counts and forms only.
   node tools/ml/fired374.js PAGE.html NAME=FILE.jsonl …   (NODE_PATH and CHROMIUM_PATH set; the caller holds the lock) */
const { chromium } = require("playwright-core"), fs = require("fs"), path = require("path"); const [page, ...sets] = process.argv.slice(2);
(async () => { const b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH, args: ["--no-sandbox"] }), p = await b.newPage();
  await p.goto("file://" + path.resolve(page)); await p.waitForFunction(() => typeof window.__qissaBootedAt === "number", null, { timeout: 120000 });
  for (const s of sets) { const [name, file] = s.split("="), T = fs.readFileSync(file, "utf8").split("\n").filter(Boolean).map(l => JSON.parse(l).text.replace(/[\u064b-\u0652\u0670]/g, "")), o = { words: 0, fired: 0, why: {}, forms: {} };
    for (let i = 0; i < T.length; i += 100) { const r = await p.evaluate(T => { const o = { words: 0, why: {}, forms: {} }; for (const s of T) { Tashkil369._cache.clear(); New374._cache.clear(); Lafz374.fired = []; const v = DabtEngine.vowel(s, "full"); o.words += v.words.filter(Boolean).length;
        for (const [a, z, y] of Lafz374.fired) { o.why[y] = (o.why[y] || 0) + 1; const k = a + " → " + z + " (" + y + ")"; o.forms[k] = (o.forms[k] || 0) + 1; } } return o; }, T.slice(i, i + 100));
      o.words += r.words; for (const g of ["why", "forms"]) for (const k in r[g]) o[g][k] = (o[g][k] || 0) + r[g][k]; }
    o.fired = Object.values(o.why).reduce((a, x) => a + x, 0); console.log(name, JSON.stringify({ words: o.words, fired: o.fired, why: o.why }), "|", Object.entries(o.forms).sort((a, z) => z[1] - a[1]).slice(0, 12).map(x => x[0] + " ×" + x[1]).join(" · ")); }
  await b.close(); })().catch(e => { console.error(String(e).slice(0, 300)); process.exit(1); });
