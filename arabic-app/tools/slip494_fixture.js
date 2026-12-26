// (v494-CUM) writes qissa_core/tests/fixtures/slip494.json: the sentences both twins of «Cümleme bak» must answer alike (Slip494 in the page, qissa_core/slip494.py), with what the page's analyzer says of each word.
//   node tools/slip494_fixture.js          answer the sentences of the fixture anew from the page and write them back
//   node tools/slip494_fixture.js LIST     take the sentences from LIST: [{x: text, g: group, at: [indices of the wrong word]}]
const fs = require("fs"), path = require("path"), { chromium } = require("playwright-core");
const OUT = path.join(__dirname, "../qissa_core/tests/fixtures/slip494.json"), FIELDS = ["k", "pk", "al", "enc", "s", "l", "t", "i", "fj", "seg", "nl", "np", "vp", "lz", "tr", "dt"];
// what the page answers for one text, in the form of the fixture; the smoke check asks the same
const answer = () => { window.__slip494 = x => { const q = Slip494.read(x); if (!q.F) return null; const F = q.F; return { rows: q.R.map(r => { const y = Slip494.row(r), n = y.n || {}, c = y.c || []; return [y.k, y.pk, y.al, y.enc, y.s, y.l, c[0], c[1], y.fj, (y.seg || []).join("+"), n.l, n.p, n.vp, y.lz, y.tr, y.dt].map(v => v === null || v === undefined || v === 0 || v === false ? "" : v); }), w: q.W, cut: q.cut.map(Number).join(""), ask: +q.ask,
  m: Slip494.find(F, { ask: q.ask }).map(m => [m.r, m.i, m.j, m.kind === "remark" ? 1 : 0, m.x ? m.x.to : null]), d: F.map((f, i) => +Slip494.defend(F, i)).join(""), st: F.map(f => Slip494.state(f)).join(","), wr: F.map(f => f.k === "n" ? ["raf", "nasb", "jarr"].map(k => Slip494.write(f, k)).join(",") : "") }; }; };
module.exports = { answer, FIELDS };
if (require.main === module) (async () => {
  const src = process.argv[2] ? JSON.parse(fs.readFileSync(process.argv[2], "utf8")) : JSON.parse(fs.readFileSync(OUT, "utf8")).cases;
  const b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH || undefined }), p = await b.newPage(); await p.addInitScript(() => localStorage.setItem("qissa-welcomed", "1"));
  await p.goto("file://" + path.join(__dirname, "../prototype/reader.html"), { waitUntil: "load", timeout: 300000 }); await p.waitForFunction(() => typeof STORIES !== "undefined" && STORIES.length > 10 && window.__qissaBootedAt, null, { timeout: 300000 });
  await p.evaluate(answer); const cases = []; for (const c of src) { const a = await p.evaluate(x => window.__slip494(x), c.x); if (!a) { console.error("no reading:", c.x); continue; } cases.push(Object.assign({ x: c.x, g: c.g }, c.at ? { at: c.at } : {}, a)); }
  fs.writeFileSync(OUT, '{"note":"written by tools/slip494_fixture.js; both twins answer these alike","review":"pending-scholarly-review","fields":' + JSON.stringify(FIELDS) + ',"cases":[\n' + cases.map(c => JSON.stringify(c)).join(",\n") + "\n]}\n"); console.log("cases", cases.length); await b.close(); })();
