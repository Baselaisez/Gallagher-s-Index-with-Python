// (v495-HIZ) writes content/rules/tur495.json: the questions that five games find by walking the whole shelf (gSign, gHadhf, gWujuh, gTartib, gAdab), and the first
// questions of gShop (up to 40 for each story level) and gWajh. The page reads them (Tur495) instead of walking on the phone. Run it on a BUILT page after the last change of a
// story or an engine, then build again:
//   python3 tools/build_prototype.py && node tools/tur495.js && python3 tools/build_prototype.py
//   node tools/tur495.js --check     exit 1 when the page's own walks find something else than the file says
const fs = require("fs"), path = require("path");
const OUT = path.join(__dirname, "../content/rules/tur495.json");
// runs in the page; the smoke check runs the same with { five: true }
const make = o => { const KEEP = [CUR, GAME_SCOPE_FALLBACK]; CUR = null; GAME_SCOPE_FALLBACK = false; Tur495.off = true;
  const reset = () => { SIGN_ITEMS = null; TARTIB_ITEMS = null; ADAB_CACHE = null; HADHF_CACHE = { scope: null, items: null }; WUJUH_CACHE = { scope: null, items: null }; };
  try { reset(); const s = [], at = new Map(), q = {}; for (const st of STORIES) for (const ch of st.chapters) for (const sen of ch.sentences) if (!at.has(sen)) at.set(sen, [st, ch]);
    const row = (sen, ti, ...x) => { const [st, ch] = at.get(sen); let i = s.indexOf(st.id); if (i < 0) i = s.push(st.id) - 1; return [i, ch.n !== undefined ? ch.n : ch.chapter, sen.id, ti, sen.tokens[ti].s.full, ...x]; };
    q.sign = signItems().map(x => row(x.sen, x.ti, x.w, x.kase, x.sign, x.cls)); q.hadhf = hadhfItems().map(x => row(x.sen, x.ti, x.v)); q.wujuh = wujuhItems().map(x => row(x.sen, x.ti, x.v));
    q.tartib = tartibItems().filter(x => x.sen).map(x => row(x.sen, x.ti, x.text, x.rule)); q.adab = adabItems().filter(x => x.sen).map(x => row(x.sen, x.ti, x.w, x.line, x.rule));
    if (o && o.five) return { s, q };
    // the shop: each level's sentences in an order that is the same every time, the short ones first; at most two questions of a sentence, three of a story and eight of a sign while others are left
    const h = x => { let v = 2166136261; for (let i = 0; i < x.length; i++) v = Math.imul(v ^ x.charCodeAt(i), 16777619); return v >>> 0; }, all = SHOPC_POOL.full(), said = {};
    for (let l = 1; l <= 6; l++) { const cs = all.filter(c => c.st.level === l).map(c => [c, h(c.st.id + "/" + c.ch.n + ":" + c.sen.id)]).sort((a, b) => a[1] - b[1]).map(x => x[0]), got = [], per = {}, sg = {}, rest = []; let read = 0;
      for (const c of shortFirst142(cs.slice(0, 900))) { if (got.length >= 40 || read >= (o && o.max || 700)) break; read++; const C = { seen: new Set(), items: [] }; shopReadSentence(c, C); let n = 0;
        for (const it of Lahn491.sift(C.items)) { if (n < 2 && (per[c.st.id] || 0) < 3 && (sg[it.sign] || 0) < 10) { got.push(it); n++; per[c.st.id] = (per[c.st.id] || 0) + 1; sg[it.sign] = (sg[it.sign] || 0) + 1; } else rest.push(it); } }
      const xs = got.concat(rest).slice(0, 40); said["shop" + l] = xs.length + " of " + read + " sentences read (" + cs.length + " there)"; if (xs.length) q["shop" + l] = xs.map(x => row(x.sen, x.ti, x.e, x.sign, x.k)); }
    const w = []; for (const x of wajhTaggedRefs()) { let it = null; try { it = wajhItemOf(x.sen, x.note); } catch (e) {} if (it) w.push([it, x]); }
    q.wajh = w.map(([it, x]) => row(x.sen, 0, it.key, it.eng, it.note)); said.wajh = w.length + " of " + wajhTaggedRefs().length + " tagged";
    return { s, q, said };
  } finally { reset(); Tur495.off = false; CUR = KEEP[0]; GAME_SCOPE_FALLBACK = KEEP[1]; } };
module.exports = { make, OUT };
if (require.main === module) (async () => {
  const { chromium } = require("playwright-core"), t0 = Date.now(), b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH || undefined }), p = await b.newPage();
  await p.addInitScript(() => { localStorage.setItem("qissa-welcomed", "1"); window.__QISSA_QUIET_OFF = true; });
  await p.goto("file://" + path.join(__dirname, "../prototype/reader.html"), { waitUntil: "load", timeout: 300000 }); await p.waitForFunction(() => typeof STORIES !== "undefined" && STORIES.length > 10 && window.__qissaBootedAt, null, { timeout: 300000 });
  const r = await p.evaluate(make, {}); await b.close(); const said = r.said; delete r.said;
  const text = '{"note":"written by tools/tur495.js from the page itself; run it again after the last change of a story or an engine","s":' + JSON.stringify(r.s) + ',"q":{\n' + Object.entries(r.q).map(([k, v]) => JSON.stringify(k) + ":[\n" + v.map(x => JSON.stringify(x)).join(",\n") + "\n]").join(",\n") + "\n}}\n";
  console.log(Object.entries(r.q).map(([k, v]) => k + " " + v.length).join(" · "), "·", JSON.stringify(said), "·", text.length, "characters ·", Math.round((Date.now() - t0) / 1000), "s");
  if (process.argv.includes("--check")) { const old = fs.existsSync(OUT) ? fs.readFileSync(OUT, "utf8") : ""; if (old === text) return console.log("tur495: true"); const a = old.split("\n"), z = text.split("\n"), i = z.findIndex((x, k) => x !== a[k]); console.error("tur495: STALE from line " + (i + 1) + "\n  file " + String(a[i]).slice(0, 200) + "\n  page " + String(z[i]).slice(0, 200) + "\n  run: node tools/tur495.js, then python3 tools/build_prototype.py"); process.exit(1); }
  fs.writeFileSync(OUT, text); })().catch(e => { console.error(e); process.exit(1); });
