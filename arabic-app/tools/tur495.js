// (v495-HIZ) writes content/rules/tur495.json: the questions that five games find by walking the whole shelf (gSign, gHadhf, gWujuh, gTartib, gAdab), and the first
// questions of gShop (up to 40 for each story level) and gWajh; and for every story alone the questions of gShop (up to 16), gHadhf and gWujuh (`o`; gWajh's are its rows above). The page reads them (Tur495) instead of walking on the phone. Run it on a BUILT page after the last change of a
// story or an engine, then build again:
//   python3 tools/build_prototype.py && node tools/tur495.js && python3 tools/build_prototype.py
//   node tools/tur495.js --check     exit 1 when the page's own walks find something else than the file says
const fs = require("fs"), path = require("path");
const OUT = path.join(__dirname, "../content/rules/tur495.json");
// runs in the page; the smoke check runs the same with { five: true }
const make = o => { const KEEP = [CUR, GAME_SCOPE_FALLBACK]; CUR = null; GAME_SCOPE_FALLBACK = false; Tur495.off = true;
  const reset = () => { SIGN_ITEMS = null; TARTIB_ITEMS = null; ADAB_CACHE = null; HADHF_CACHE = { scope: null, items: null }; WUJUH_CACHE = { scope: null, items: null }; };
  try { reset(); const s = STORIES.map(st => st.id), at = new Map(), q = {}, x = [], xi = new Map(); for (const st of STORIES) for (const ch of st.chapters) for (const sen of ch.sentences) if (!at.has(sen)) at.set(sen, [st, ch]);
    const row = (sen, ti, ...x) => { const [st, ch] = at.get(sen); let i = s.indexOf(st.id); if (i < 0) i = s.push(st.id) - 1; return [i, ch.n !== undefined ? ch.n : ch.chapter, sen.id, ti, sen.tokens[ti].s.full, ...x]; };
    // what an engine said of a word, written once (without the word's place, and without the word when it is the text's own)
    const reading = (sen, ti, v) => { const { i, w, ...e } = v, k = JSON.stringify(e); if (i !== ti) throw new Error("a reading of another word: " + sen.id + ":" + ti); if (!xi.has(k)) xi.set(k, x.push(e) - 1); return w === sen.tokens[ti].s.full ? [xi.get(k)] : [xi.get(k), w]; };
    // the table's short form: the stories' own rows as columns, and what the readings repeat (a face, an explanation) written once
    const pack = r => { for (const k in r.o) { const V = {}; r.o[k].forEach((z, i) => { if (z[6] !== undefined) V[i] = z[6]; }); r.o[k] = [0, 1, 2, 3, 4, 5].map(c => r.o[k].map(z => c === 2 && /^s\d+$/.test(z[2]) && "s" + +z[2].slice(1) === z[2] ? +z[2].slice(1) : c === 4 ? z[4].length : z[c])).concat([V]); }
      r.y = []; const yi = new Map(), ref = v => { const k = JSON.stringify(v); if (!yi.has(k)) yi.set(k, r.y.push(v) - 1); return yi.get(k); };
      r.x = r.x.map(e => { const o = {}; for (const [k, v] of Object.entries(e)) if (Array.isArray(v) && v.length && v.every(f => f && typeof f === "object" && typeof f.on === "boolean")) o[k + "*"] = v.map(({ on, ...f }) => ref(f) * 2 + (on ? 1 : 0)); else if (v && typeof v === "object" && !Array.isArray(v)) o[k + "*"] = ref(v); else o[k] = v; return o; }); return r; };
    const mine = f => STORIES.flatMap(st => Gen334.drain(null, "", () => f([st], false))).map(y => row(y.sen, y.ti, ...reading(y.sen, y.ti, y.v))), own = { hadhf: mine(hadhfItemsWalk334), wujuh: mine(wujuhItemsWalk334) };
    q.sign = signItems().map(x => row(x.sen, x.ti, x.w, x.kase, x.sign, x.cls)); q.hadhf = hadhfItems().map(x => row(x.sen, x.ti, x.v)); q.wujuh = wujuhItems().map(x => row(x.sen, x.ti, x.v));
    q.tartib = tartibItems().filter(x => x.sen).map(x => row(x.sen, x.ti, x.text, x.rule)); q.adab = adabItems().filter(x => x.sen).map(x => row(x.sen, x.ti, x.w, x.line, x.rule));
    if (o && o.five) return pack({ s, q, o: own, x });
    // the shop: each level's sentences in an order that is the same every time, the short ones first; at most two questions of a sentence, three of a story and eight of a sign while others are left
    const h = x => { let v = 2166136261; for (let i = 0; i < x.length; i++) v = Math.imul(v ^ x.charCodeAt(i), 16777619); return v >>> 0; }, all = SHOPC_POOL.full(), said = {};
    for (let l = 1; l <= 6; l++) { const cs = all.filter(c => c.st.level === l).map(c => [c, h(c.st.id + "/" + c.ch.n + ":" + c.sen.id)]).sort((a, b) => a[1] - b[1]).map(x => x[0]), got = [], per = {}, sg = {}, rest = []; let read = 0;
      for (const c of shortFirst142(cs.slice(0, 900))) { if (got.length >= 40 || read >= (o && o.max || 700)) break; read++; const C = { seen: new Set(), items: [] }; shopReadSentence(c, C); let n = 0;
        for (const it of Lahn491.sift(C.items)) { if (n < 2 && (per[c.st.id] || 0) < 3 && (sg[it.sign] || 0) < 10) { got.push(it); n++; per[c.st.id] = (per[c.st.id] || 0) + 1; sg[it.sign] = (sg[it.sign] || 0) + 1; } else rest.push(it); } }
      const xs = got.concat(rest).slice(0, 40); said["shop" + l] = xs.length + " of " + read + " sentences read (" + cs.length + " there)"; if (xs.length) q["shop" + l] = xs.map(y => row(y.sen, y.ti, ...reading(y.sen, y.ti, y.e))); }
    // the shop in one story: sixteen, the short sentences first, at most two of a sentence and five of a sign while others are left; fewer than sixteen = all it has
    const by = new Map(); for (const c of all) { if (!by.has(c.st)) by.set(c.st, []); by.get(c.st).push(c); }
    own.shop = STORIES.flatMap(st => { const got = [], rest = [], sg = {}, cs = (by.get(st) || []).map(c => [c, h(c.st.id + "/" + c.ch.n + ":" + c.sen.id)]).sort((a, b) => a[1] - b[1]).map(z => z[0]);
      for (const c of shortFirst142(cs)) { if (got.length >= 16) break; const C = { seen: new Set(), items: [] }; shopReadSentence(c, C); let n = 0; for (const it of Lahn491.sift(C.items)) if (n < 2 && (sg[it.sign] || 0) < 5) { got.push(it); n++; sg[it.sign] = (sg[it.sign] || 0) + 1; } else rest.push(it); }
      return got.concat(rest).slice(0, 16).map(y => row(y.sen, y.ti, ...reading(y.sen, y.ti, y.e))); });
    const w = []; for (const x of wajhTaggedRefs()) { let it = null; try { it = wajhItemOf(x.sen, x.note); } catch (e) {} if (it) w.push([it, x]); }
    q.wajh = w.map(([it, x]) => row(x.sen, 0, it.key, it.eng, it.note)); said.wajh = w.length + " of " + wajhTaggedRefs().length + " tagged";
    return pack({ s, q, o: own, x, said });
  } finally { reset(); Tur495.off = false; CUR = KEEP[0]; GAME_SCOPE_FALLBACK = KEEP[1]; } };
module.exports = { make, OUT };
if (require.main === module) (async () => {
  const { chromium } = require("playwright-core"), t0 = Date.now(), b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH || undefined }), p = await b.newPage();
  await p.addInitScript(() => { localStorage.setItem("qissa-welcomed", "1"); window.__QISSA_QUIET_OFF = true; });
  await p.goto("file://" + path.join(__dirname, "../prototype/reader.html"), { waitUntil: "load", timeout: 300000 }); await p.waitForFunction(() => typeof STORIES !== "undefined" && STORIES.length > 10 && window.__qissaBootedAt, null, { timeout: 300000 });
  const r = await p.evaluate(make, {}); await b.close(); const said = r.said; delete r.said;
  const list = v => "[\n" + v.map(z => JSON.stringify(z)).join(",\n") + "\n]", lists = o => "{\n" + Object.entries(o).map(([k, v]) => JSON.stringify(k) + ":" + list(v)).join(",\n") + "\n}";
  const text = '{"note":"written by tools/tur495.js from the page itself; run it again after the last change of a story or an engine","s":' + JSON.stringify(r.s) + ',"q":' + lists(r.q) + ',"o":' + lists(r.o) + ',"x":' + list(r.x) + ',"y":' + list(r.y) + "}\n";
  console.log(Object.entries(r.q).map(([k, v]) => k + " " + v.length).join(" · "), "· one story:", Object.entries(r.o).map(([k, v]) => k + " " + v[0].length).join(" · "), "· readings", r.x.length, "·", JSON.stringify(said), "·", text.length, "characters ·", Math.round((Date.now() - t0) / 1000), "s");
  if (process.argv.includes("--check")) { const old = fs.existsSync(OUT) ? fs.readFileSync(OUT, "utf8") : ""; if (old === text) return console.log("tur495: true"); const a = old.split("\n"), z = text.split("\n"), i = z.findIndex((x, k) => x !== a[k]); console.error("tur495: STALE from line " + (i + 1) + "\n  file " + String(a[i]).slice(0, 200) + "\n  page " + String(z[i]).slice(0, 200) + "\n  run: node tools/tur495.js, then python3 tools/build_prototype.py"); process.exit(1); }
  fs.writeFileSync(OUT, text); })().catch(e => { console.error(e); process.exit(1); });
