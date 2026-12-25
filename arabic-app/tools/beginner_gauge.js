#!/usr/bin/env node
/* v379-BEG · the beginners' gauge: is the practice a level 1 or level 2 learner is given within his reach?
   Two halves. CAPTURE walks the page (every hub game, three rounds each; every chapter check of levels 1-2; from v379 the first steps) with a seeded
   Math.random and writes each question as it would be drawn, one JSON line a question. SCORE reads only that file and content/, so a change of the page
   cannot change the ruler. Five counts a question, fixed on 2026-12-23 before anything was built:
     words   Arabic words in the question or its options whose lexeme is in no text the learner has read and that carry no gloss or picture on the screen
     terms   grammar terms in the ask, the question or the options that were never explained (in brackets there, or in an earlier step)
     new     words + terms + things newly shown on this very screen: more than one is «more than one new thing at once»
     two     a wrong option that can also be defended (same text, a meaning that shares a word with the right one, or a blank with nothing on the
             screen that rules the option out); sentence readings that no script can judge are read by hand (--sample)
     blind   answerable without reading the Arabic (the right option's words stand in the translation shown, or the right form stands in the question),
             and per game the score of a player who sees only option lengths, places and labels (fitted on half the rounds, scored on the other half)
   Learners: A = level 1, nothing read · B = level 1, the five shortest level 1 tales read · C = level 2, all of level 1 read.
   node tools/beginner_gauge.js capture OUT.jsonl [--reader page.html] [--only steps] [--seed 1] [--lang tr]      node tools/beginner_gauge.js score OUT.jsonl [--sample N] */
"use strict";
const fs = require("fs"), path = require("path"), ROOT = path.join(__dirname, ".."), A = process.argv.slice(2), opt = (k, d) => { const i = A.indexOf("--" + k); return i < 0 ? d : A[i + 1]; };
const bare = s => String(s || "").normalize("NFC").replace(/[\u064B-\u065F\u0670\u0640\u06D6-\u06ED]/g, "").replace(/[أإآٱ]/g, "ا").replace(/ى/g, "ي");
const ST = fs.readdirSync(path.join(ROOT, "content/samples")).filter(d => fs.existsSync(path.join(ROOT, "content/samples", d, "manifest.json"))).map(d => { const D = path.join(ROOT, "content/samples", d), m = JSON.parse(fs.readFileSync(D + "/manifest.json")); return { id: d, D, lv: m.level }; });
function sens(st) { if (st.s) return st.s; st.s = []; const walk = d => fs.readdirSync(d, { withFileTypes: true }).forEach(f => { const p = path.join(d, f.name); if (f.isDirectory()) return walk(p); if (!/\.json$/.test(f.name) || /manifest|glossary|morph/.test(f.name)) return; let j; try { j = JSON.parse(fs.readFileSync(p)); } catch (e) { return; }
  (j.sentences || []).forEach(s => st.s.push(s)); }); walk(st.D); return st.s; }
const surf = t => { const x = t.surface || t.s || t.form || ""; return typeof x === "string" ? x : x.full || ""; };
function readers() { const l1 = ST.filter(s => s.lv === 1), n = s => sens(s).length, B = l1.filter(s => !/^qisas|^musa|^nuh|^hud|^salih|^sulayman/.test(s.id)).sort((a, b) => n(a) - n(b) || a.id.localeCompare(b.id)).slice(0, 5).map(s => s.id); return { A: { lv: 1, read: [] }, B: { lv: 1, read: B }, C: { lv: 2, read: l1.map(s => s.id) } }; }

async function capture(out) {
  const { chromium } = require("playwright-core"), R = readers(), LANG = opt("lang", "tr"), only = opt("only", ""), who = opt("who", "A,C").split(",");
  const b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH }), fd = fs.openSync(out, "w");
  for (const w of who) {
    const c = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 1, isMobile: true, hasTouch: true });
    await c.addInitScript(o => { if (!localStorage.getItem("qissa-lang")) { localStorage.setItem("qissa-welcomed", "1"); localStorage.setItem("qissa-lang", o.LANG); localStorage.setItem("qissa-mylevel", String(o.lv)); } }, { LANG, lv: R[w].lv });
    const p = await c.newPage(); p.on("pageerror", e => console.error("page:", e.message.slice(0, 200)));
    await p.goto("file://" + path.resolve(opt("reader", path.join(ROOT, "prototype/reader.html"))), { timeout: 180000 });
    await p.waitForFunction(() => window.__qissaBootedAt && document.querySelector(".lib-card"), null, { timeout: 180000 });
    const rows = await p.evaluate(async ({ w, r, only, seed }) => {
      let s = seed; Math.random = () => { s = (s * 1103515245 + 12345) % 2147483648; return s / 2147483648; };
      const out = [], tx = h => { const d = document.createElement("div"); d.innerHTML = String(h == null ? "" : h); d.querySelectorAll("br,div,p,li").forEach(x => x.append(" ")); return d.textContent.replace(/\s+/g, " ").trim(); };
      if (state.myLevel !== r.lv) throw new Error("the learner has no level"); if (r.read.length) { STORIES.forEach(st => { if (!r.read.includes(st.id)) return; (st.chapters || []).forEach(ch => ch.sentences.forEach(sn => { (state.progress[st.id] || (state.progress[st.id] = {}))[progKey(sn, ch, st)] = 1; })); }); }
      let CAP = null; const real = runQuiz;
      const grab = cfg => (cfg.items || []).slice(0, 8).map(it => { try { const os = cfg.options(it), bad = os.find(o => !o.ok); let nt = "", wy = ""; try { nt = cfg.whyNot ? tx(cfg.whyNot(it, bad)) : ""; } catch (e) {} try { wy = tx(cfg.why(it)); } catch (e) {}
          return { ask: tx(cfg.ask), q: tx(cfg.question(it)), pic: /cv369|<svg|<img/.test(cfg.question(it)) ? 1 : 0, o: os.map(o => ({ t: tx(o.html), ok: o.ok ? 1 : 0 })), no: nt, why: wy, kind: it.kind || "", tr0: it.easy ? 1 : 0 /* the translation stands under the gap */, st: (it.st && it.st.id) || (it.sen && Pick376.story(it.sen) || {}).id || "", tr: it.sen && it.sen.translation ? T(it.sen.translation) : "", sen: it.sen ? it.sen.tokens.map(t => t.s.full).join(" ") : "" }; } catch (e) { return { err: String(e.message).slice(0, 120) }; } });
      runQuiz = cfg => { CAP = grab(cfg); };
      const put = (sf, id, xs) => xs.forEach((x, i) => out.push(Object.assign({ w, sf, id, i }, x)));
      if (!only || only === "games") {
        await new Promise(r => setTimeout(r, 500)); openGames(); const reco = hubRecoPick().gid; out.push({ w, sf: "lead", id: reco });
        for (const g of GameFactory.CATALOGUE) for (let k = 0; k < 3; k++) { CAP = null; openGames(); const c = document.getElementById(g.id); if (!c) { out.push({ w, sf: "none", id: g.id, x: "no card" }); break; } if (c.disabled) { out.push({ w, sf: "none", id: g.id, x: "closed" }); break; }
          try { c.click(); } catch (e) { out.push({ w, sf: "none", id: g.id, x: e.message.slice(0, 100) }); break; } await new Promise(r => setTimeout(r, 5));
          if (CAP) put("game", g.id, CAP.map(x => (x.k = k, x)));
          else if (g.id === "gMatch" && M && M.cards) { const gl = M.cards.filter(c => c.kind !== "ar"); put("game", g.id, M.cards.filter(c => c.kind === "ar").map(c => ({ k, ask: "", q: tx(c.label), o: gl.map(x => ({ t: tx(x.label), ok: x.pair === c.pair ? 1 : 0 })), no: "", why: "", kind: "match" }))); }
          else { out.push({ w, sf: "none", id: g.id, x: "closed: " + sheetInner.innerText.replace(/\s+/g, " ").slice(0, 120) }); break; } }
        for (const st of STORIES.filter(s => s.level === r.lv)) for (const ch of st.chapters || []) { CAP = null; try { startChapterCheck(st, ch); } catch (e) {} if (CAP) put("check", st.id + "|" + chN(ch), CAP); }
      }
      if ((!only || only === "steps") && typeof Ilk379 !== "undefined") for (let k = 0; k < (Ilk379.data() || { steps: [] }).steps.length; k++) for (const x of Ilk379.gauge(k)) out.push(Object.assign({ w, sf: "steps", k }, x));
      runQuiz = real; return out;
    }, { w, r: R[w], only, seed: +opt("seed", 1) + w.charCodeAt(0) });
    rows.forEach(r => fs.writeSync(fd, JSON.stringify(r) + "\n")); console.log(w, rows.length, "rows,", rows.filter(r => r.o).length, "questions"); await c.close();
  }
  await b.close();
}

/* ---- the score: reads the captured lines and content/ only ---- */
const F = s => String(s).replace(/ئ/g, "ي").replace(/ؤ/g, "و").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/ı/g, "i").replace(/[’'ʿʾ‘`]/g, "");
// a term counts when it is a word of the grammarians, not of an ordinary school book: isim, fiil, tekil, çoğul, eril, dişil, hareke, noun, verb, plural … stay out
const TERMS = { fail: /\bfail(?:i|dir|in)?\b|\bfaʿil|الفاعل|فاعل(?!ه)/, mubteda: /\bmubteda|\bmubtada|مبتدا/, khabar: /\bhaber(?:i|dir|idir)?\b|\bkhabar|خبر/, meful: /\bmef ?ul|\bmaf ?ul|مفعول/, naib: /\bnaib|نايب/, muzaf: /\bmuzaf|\bmudaf|\bizafet|\bidafa|مضاف/, sifat: /\bsifat\b|\bnat\b|\bnaat\b|نعت|صفه/, hal: /\bhal\b|\bhal \(|\bhaldir|حال(?!ه)/, temyiz: /\btemyiz|\btamyiz|تمييز/, bedel: /\bbedel|\bbadal|بدل/, atif: /\bmatuf|\batif|معطوف/,
  tekid: /\btekid|\btawkid|توكيد|تاكيد/, ref: /\bref\b|\brefi\b|\braf\b|رفع/, nasb: /\bnasb|نصب/, cer: /\bcer\b|\bcerr|\bjarr\b|(?:^|\s)جر(?:$|\s)/, cezm: /\bcezm|\bjazm|جزم/, merfu: /\bmerfu|\bmarfu|مرفوع/, mansub: /\bmansub|منصوب/, mecrur: /\bmecrur|\bmajrur|مجرور/, meczum: /\bmeczum|\bmajzum|مجزوم/, mebni: /\bmebni|\bmabni|مبني/, murab: /\bmurab|\bi ?rab|معرب|اعراب/, amil: /\bamil|\bmamul|عامل|معمول/,
  siga: /\bsiga|\bsigha|صيغه/, bab: /\bbab(?:i|dan)?\b|باب/, vezin: /\bvezn|\bvezin|\bwazn|وزن/, mazi: /\bmazi|\bmadi|ماضي/, muzari: /\bmuzari|\bmudari|مضارع/, emir: /\bemr[- ]i\b|\bamr\b/, masdar: /\bmasdar|مصدر/, ismfail: /\bism-i fail|\bism fail|اسم الفاعل|اسم فاعل/, ismmeful: /\bism-i meful|\bism maful|اسم المفعول|اسم مفعول/, nefy: /\bnefy|\bcahd|\bnehy|\bjahd|\bnafy|\bnahy/, munada: /\bmunada|منادي|\bnida\b/, tenvin: /\btenvin|\btanwin|تنوين/, nekre: /\bnekre|\bnekire|\bnakira|نكره/, marife: /\bmarife|\bmarifa|معرفه/, zamir: /ضمير/, sila: /\bsila\b|\bmevsul|\bmawsul|موصول/, zarf: /\bzarf|ظرف/, istisna: /\bmustesna|\bmustathna|مستثني/, inne: /\binne|\binna\b/, kane: /\bnakis|ناقص/, harf: /\bharf-i|\bharf al/, isaret: /\bism-i isaret|\bishara\b/, muennes: /\bmuennes|\bmuzekker|\bmuannath|\bmudhakkar|مونث|مذكر/, tesniye: /\btesniye|\bmusenna|\bmuthanna|\bdual\b/, mufred: /\bmufred|\bcem\b|\bmufrad|مفرد/, gaib: /\bgaib|\bmuhatab|\bmutekellim|\bghaib|غايب|مخاطب|متكلم/, malum: /\bmalum|\bmechul|\bmajhul|مجهول/, alamet: /\balamet|\balama\b|علامه/, vakif: /\bvakif|\bvakf|\bwaqf|وقف/, idgam: /\bidgam|\bidgham|ادغام/, ilal: /\bilal\b|\bilal |اعلال/, kaide: /\bmahzuf|\bhazif|محذوف/, sart: /\bsart|\bcevab|\bceza\b|شرط/, isti: /\btesbih|\bmecaz|\bistiare|\bkinaye|\balaka|\bcinas|\btibak|\bseci\b|\btakdir|\btakdiri|\bmahall|\blafz/, kursi: /\bkursu/ };
function terms(line) { const f = F(bare(line)), got = new Set(); for (const k in TERMS) { const m = f.match(TERMS[k]); if (!m) continue; const after = f.slice(m.index + m[0].length, m.index + m[0].length + 6), before = f.slice(Math.max(0, m.index - 2), m.index); if (/^\S{0,4}\s*\(/.test(after) || /\($/.test(before)) continue; got.add(k); } return got; }
const PRE = /^(?:و|ف)?(?:ب|ل|ك|س)?(?:ال)?/, SUF = /(?:هما|كما|هم|هن|كم|نا|ها|ه|ك|ي)$/;
function metOf(ids, lex) { const m = new Set(); for (const st of ST) if (ids.includes(st.id)) for (const s of sens(st)) for (const t of s.tokens || []) { m.add(bare(surf(t))); if (t.lex) m.add("#" + t.lex); } return m; }
// a chapter's own check comes after the chapter was read with its translation: the chapter's words are met there
const CM = {}; function chapMet(r, met) { if (CM.k !== r.w + r.id) { const [id, n] = r.id.split("|"), st = ST.find(x => x.id === id), m = new Set(met); let j; try { j = JSON.parse(fs.readFileSync(path.join(st.D, "chapters", n + ".json"))); } catch (e) { return met; } for (const s of j.sentences || []) for (const t of s.tokens || []) { m.add(bare(surf(t))); if (t.lex) m.add("#" + t.lex); } CM.k = r.w + r.id; CM.m = m; } return CM.m; }
let F2L = null; function f2l() { if (F2L) return F2L; F2L = new Map(); for (const st of ST) for (const s of sens(st)) for (const t of s.tokens || []) { const b = bare(surf(t)); if (!b || !t.lex) continue; if (!F2L.has(b)) F2L.set(b, new Set()); F2L.get(b).add(t.lex); } return F2L; }
function knows(w, met) { const b = bare(w).replace(/[^\u0621-\u064A]/g, ""); if (b.length < 2) return true; if (met.has(b)) return true; const c = b.replace(PRE, ""), d = c.replace(SUF, ""); for (const x of [c, d, "ال" + c]) if (x.length > 1 && met.has(x)) return true; const L = f2l().get(b); if (L) for (const l of L) if (met.has("#" + l)) return true; return false; }
const arw = s => (String(s).match(/[\u0621-\u0652\u0670\u0671]+/g) || []);
const ltw = s => F(s).replace(/\([^)]*\)/g, " ").split(/[^a-z]+/).filter(x => x.length >= 4);
const stem = x => x.slice(0, 5), pct = (a, b) => b ? Math.round(1000 * a / b) / 10 : 0;
function scoreQ(r, met, taught) {
  const q = {}; const shown = new Set((r.glossed || []).map(bare)), right = r.o.find(o => o.ok) || { t: "" }, wrong = r.o.filter(o => !o.ok);
  const known = t => String(t).replace(/[\u0621-\u0652\u0670\u0671]+/g, w => shown.has(bare(w)) || (taught && taught.has(bare(w))) ? " " : w);   // «باب» taught as «a door» is a word, not the grammarians' bab
  const T0 = terms(known(r.ask + " · " + r.q)); r.o.forEach(o => terms(known(o.t)).forEach(k => T0.add(k))); (r.now || []).forEach(k => T0.delete(k)); if (taught) taught.t.forEach(k => T0.delete(k));
  const isTerm = w => [...terms(w)].length > 0, un = new Set(); arw(r.q + " " + r.o.filter(o => !/ · /.test(o.t) || !terms(o.t).size).map(o => o.t).join(" ")) /* «مفعول به · mefulün bih» is one term, not two words */.forEach(w => { const b = bare(w); if (shown.has(b) || (taught && taught.has(b)) || knows(w, met) || isTerm(w)) return; un.add(b); });
  q.words = un.size; q.terms = T0.size; q.fresh = (r.fresh || []).length; q.news = q.words + q.terms + q.fresh + (r.now || []).length;
  const rw = new Set(ltw(right.t).map(stem)), same = wrong.some(o => o.t === right.t || (o.t[0] !== "[" /* a picture: another only if it is the same picture */ && /[a-z]/i.test(o.t) && !/[\u0621-\u064A]/.test(o.t) && ltw(o.t).some(x => rw.has(stem(x)))));
  const cloze = (r.id === "gCloze" || r.kind === "cloze") && !r.tr0; q.two = same ? "same" : cloze ? "blank" : "";
  const shownTr = r.tr && F(r.q).includes(F(r.tr).slice(0, 25)) ? ltw(r.tr).map(stem) : []; const hit = o => { const x = ltw(o.t).map(stem); return x.length && x.every(y => shownTr.includes(y)); };
  q.blind = (shownTr.length && hit(right) && !wrong.some(hit)) || (arw(right.t).length && !/[a-z]/i.test(right.t) && (" " + arw(r.q).join(" ") + " ").includes(" " + arw(right.t).join(" ") + " ") && !wrong.some(o => (" " + arw(r.q).join(" ") + " ").includes(" " + arw(o.t).join(" ") + " "))) ? 1 : 0;
  q.len = arw(r.q).length; q.clean = q.words === 0 && q.terms === 0 && q.news <= 1 && !q.two && !q.blind; return q; }
// the blind player: longest / shortest / each place / the label most often right, the best on the first rounds, scored on the last
function blindGame(rs) { const a = rs.filter((_, i) => i % 2 === 0), b = rs.filter((_, i) => i % 2), lab = {}; a.forEach(r => r.o.forEach(o => { const l = lab[o.t] = lab[o.t] || [0, 0]; l[0] += o.ok; l[1]++; })); const val = o => { const l = lab[o.t]; return l ? (l[0] + .25) / (l[1] + 1) : .25; }, best = (r, f) => r.o.reduce((x, o) => f(o) > f(x) ? o : x);
  const P = { longest: r => best(r, o => o.t.length), shortest: r => best(r, o => -o.t.length), label: r => best(r, val), odd: r => { const m = r.o.reduce((s, o) => s + o.t.length, 0) / r.o.length; return best(r, o => Math.abs(o.t.length - m)); } }; let k = "", v = -1; for (const n in P) { const h = a.filter(r => P[n](r).ok).length / Math.max(1, a.length); if (h > v) { v = h; k = n; } }
  return { how: k, hit: pct(b.filter(r => P[k](r).ok).length, b.length), chance: Math.round(b.reduce((s, r) => s + 100 / r.o.length, 0) / Math.max(1, b.length)) }; }
function score(file) {
  const rows = fs.readFileSync(file, "utf8").trim().split("\n").map(l => JSON.parse(l)), R = readers(), byW = {}; rows.forEach(r => (byW[r.w] = byW[r.w] || []).push(r));
  const sum = xs => { const n = xs.length, c = f => pct(xs.filter(f).length, n); return { n, "word not met %": c(q => q.words > 0), "words (median)": xs.map(q => q.words).sort((a, b) => a - b)[n >> 1], "term not explained %": c(q => q.terms > 0), "more than one new %": c(q => q.news > 1), "two answers %": c(q => q.two), "without Arabic %": c(q => q.blind), "clean %": c(q => q.clean) }; };
  const all = {}; for (const w in byW) { const met = metOf(R[w].read), lead = (byW[w].find(r => r.sf === "lead") || {}).id, S = {}, G = {}; const qs = byW[w].filter(r => r.o); let taught = null, K = -1;
    qs.forEach(r => { if (r.sf === "steps") { if (K < 0 || r.k < K) { taught = new Set(); taught.t = new Set(); } K = r.k; /* the steps are a ladder: what step 1 taught is known in step 2; a new round (k falls back) starts from nothing */ r.q0 = scoreQ(r, met, taught); (r.fresh || []).concat(r.glossed || []).forEach(x => taught.add(bare(x))); (r.now || []).forEach(k => taught.t.add(k)); } else r.q0 = scoreQ(r, r.sf === "check" ? chapMet(r, met) : met, null); const k = r.sf; (S[k] = S[k] || []).push(r.q0); if (r.sf === "game" && r.id === lead) (S.lead = S.lead || []).push(r.q0); (G[k === "check" ? "check:" + (r.kind || "?") : r.id] = G[k === "check" ? "check:" + (r.kind || "?") : r.id] || []).push(r); });
    all[w] = S; console.log(`\n== learner ${w} · level ${R[w].lv} · ${R[w].read.length} texts read · led to ${lead || "-"} · closed: ${byW[w].filter(r => r.sf === "none").map(r => r.id).join(" ")}`); console.table(Object.fromEntries(Object.entries(S).map(([k, v]) => [k, sum(v)])));
    if (A.includes("--games")) console.table(Object.fromEntries(Object.entries(G).map(([k, v]) => { const b = blindGame(v); return [k, { n: v.length, words: pct(v.filter(r => r.q0.words).length, v.length), terms: pct(v.filter(r => r.q0.terms).length, v.length), many: pct(v.filter(r => r.q0.news > 1).length, v.length), two: pct(v.filter(r => r.q0.two).length, v.length), noAr: pct(v.filter(r => r.q0.blind).length, v.length), clean: pct(v.filter(r => r.q0.clean).length, v.length), blind: `${b.hit} (${b.how}; chance ${b.chance})` }]; }))); }
  const n = +opt("sample", 0); if (n) { let s = +opt("seed", 7); const rnd = () => (s = (s * 1103515245 + 12345) % 2147483648) / 2147483648, xs = rows.filter(r => r.o && (!opt("w") || r.w === opt("w")) && (!opt("sf") || r.sf === opt("sf"))).map(r => [rnd(), r]).sort((a, b) => a[0] - b[0]).slice(0, n); xs.forEach(([, r], i) => console.log(`\n#${i + 1} ${r.w} ${r.sf} ${r.id} ${r.kind || ""} lv ${(ST.find(x => x.id === r.st) || {}).lv || "?"} · ${r.ask}\n   ${r.q}\n   ${r.o.map(o => (o.ok ? "[*] " : "[ ] ") + o.t).join("   ")}`)); }
  return all; }
if (require.main === module) { if (A[0] === "capture") capture(A[1]).catch(e => { console.error(e); process.exit(1); }); else score(A[1]); }
module.exports = { scoreQ, terms, metOf, readers, knows, bare };
