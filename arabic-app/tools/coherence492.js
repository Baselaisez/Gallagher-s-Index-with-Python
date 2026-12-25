#!/usr/bin/env node
// tools/coherence492.js — does the sentence lab contradict itself? (v492-THL). One word has one office and one case. This reads what is PRINTED for a
// typed sentence, panel by panel, and counts the words of which two panels say different things, or a panel names an office with a case it cannot have:
//   line   the word's card («.murib»)               chip   the case chip of the card        why    the note of the word before («the next word must be majrūr»)
//   map    the arrows of the iʿrāb map              led    the rule ledger                  doer   the verb's line («وَفَاعِلُهُ «X»») naming its doer
//   quest  the question before the word (hoca line) old    the old model's chip             gloss  the rough translation / the dictionary line of another word class
// A word whose card names no office (shown open) contradicts nobody, unless a panel still names one for it.
//   node tools/coherence492.js [--page PAGE] [--set class|shelf|roles|battery] [--modes bare,vowelled] [--step N] [--part i/n] [--json FILE] [--list N]
// Development data only: the shelf, tools/typed_battery.txt, tools/thl492_class.txt, roles_retired369 (retired) — never a locked file.
const fs = require("fs"), path = require("path");
const strip = x => String(x || "").normalize("NFC").replace(/[ً-ْٰـۖ-ۭ]/g, "");

// ── runs inside the page: the printed answer of one sentence, as claims
function pageProbe(texts) {
  const S = x => String(x || "").normalize("NFC").replace(/[ً-ْٰـۖ-ۭ]/g, ""), B = x => S(x).replace(/[أإآٱ]/g, "ا").replace(/ى/g, "ي").replace(/[^ء-ي]/g, ""), tx = e => e ? e.textContent.replace(/\s+/g, " ").trim() : "";
  const kase = ar => { if (/لفظا|محلا/.test(S(ar))) return null; const b = S(ar).split(/،/).map(x => x.trim()).filter((x, i) => i === 0 || !/^و(?!علام)/.test(x) || /^والظاهر/.test(x)).join("، "); if (/لفظا|محلا/.test(b)) return null; const m = b.match(/في محل (رفع|نصب|جر)/) || b.match(/(?:^|[ ،])(مرفوع|منصوب|مجرور)(?![ا-ي])/); return m ? { "رفع": "raf", "نصب": "nasb", "جر": "jarr", "مرفوع": "raf", "منصوب": "nasb", "مجرور": "jarr" }[m[1]] : null; };
  const OLD = { "fâil": "fail", "mef'ûl": "maful", "mübteda": "mubtada", "haber": "khabar", "mecrur": "majrur", "hâl": "hal", "fa'il": "fail", "maf'ul": "maful", mubtada: "mubtada", khabar: "khabar", majrur: "majrur", hal: "hal" };
  const LED = { fail: "fail", maful: "maful", mudafIlayh: "mudafIlayh", innaIsm: "ismInna", kanaIsm: "ismKana", kanaKhabar: "khabarKana", munadaMudaf: "munada", munada: "munada", laJins: "ismInna", tamyizAdad: "tamyiz", jarr: "majrur" };
  const RULE = Object.entries(QawaidEngine.RULES).map(([k, v]) => [v.ar, k]);
  const Q = { [ROLE_Q.maful.tr]: "maful", [ROLE_Q.maful.en]: "maful", [ROLE_Q.khabar.tr]: "khabar", [ROLE_Q.khabar.en]: "khabar", [ROLE_Q.mubtada.tr]: "mubtada", [ROLE_Q.mubtada.en]: "mubtada", [ROLE_Q.hal.tr]: "hal", [ROLE_Q.hal.en]: "hal", [ROLE_Q.fail.tr]: "fail", [ROLE_Q.fail.en]: "fail" };
  return texts.map(s => { const o = { s, w: [] }; let h = null; const t0 = performance.now();
    try { conjState.jumla = s; h = Gen334.drain(null, null, () => jumlaGen367()); } catch (e) { o.err = String(e && e.message || e).slice(0, 120); return o; }
    o.ms = Math.round(performance.now() - t0); if (!h) { o.err = "empty"; return o; }
    const d = new DOMParser().parseFromString("<div>" + h + "</div>", "text/html"), cards = [...d.querySelectorAll("li.vrow")];
    // «خبر لا / ما / لات / إن» in naṣb is a khabar like that of kāna; «اسم كأنّ» belongs to the sisters of inna (the reader of the lines has one name for each pair)
    const truth = (r, line) => { const t = S(line); return kase(line) === "nasb" && (r === "khabar" && /خبر/.test(t) && !/خبر (?:ال)?مبتدا/.test(t) || r === "khabarInna" && /خبر «?(?:لا زال|لات|ما)|عمل «?ليس/.test(t)) ? "khabarKana" : /^(?:ism|khabar)Kana$/.test(r) && /(?:اسم|خبر) «?كأن/.test(t) ? r.replace("Kana", "Inna") : r; };
    const W = o.w = cards.map(li => { const line = tx(li.querySelector(".murib")), rd = Yaqin369.read(line), c = tx(li.querySelector(".vchip.case")); const w = { w: tx(li.querySelector(".vw")), line, tier: li.dataset.tier || "", cls: rd.cls, role: rd.cls === "noun" ? truth(rd.role, line) : null, k: rd.cls === "noun" ? kase(line) : null, c: [] };
      const ck = c ? { "مرفوع": "raf", "منصوب": "nasb", "مجرور": "jarr" }[S(c)] : null; if (ck) w.c.push(["chip", null, ck]);
      const ml = li.querySelector(".vtags .vchip.ml"); if (ml) { const m = tx(ml).replace(/^[^:]*:\s*/, "").match(/^(\S+) %/); if (m && OLD[m[1]]) w.c.push(["old", OLD[m[1]], null]); }
      const lx = li.querySelector(".vlex"); if (lx && rd.cls === "noun" && rd.role && li.dataset.lexpos === "verb") w.c.push(["gloss", null, null, "verb"]);
      return w; });
    const doerOf = (li, i) => { const m = S(tx(li.querySelector(".murib"))).match(/و(فاعله|نائب فاعله|اسمها|اسمه) «([^»]+)»/); if (!m) return; const full = (tx(li.querySelector(".murib")).normalize("NFC").match(/(?:فَاعِلُهُ|فَاعِلِهِ|اسْمُهَا|اسْمُهُ) «([^»]+)»/) || [])[1]; const all = W.map((w, k) => k).filter(k => k !== i && B(W[k].w) === B(m[2]).trim()), like = all.filter(k => W[k].w.normalize("NFC") === full), near = L => { const n = L.find(k => k > i); return n === undefined ? L.length ? L[L.length - 1] : -1 : n; }; const j = near(like.length ? like : all);   /* two words of the same letters: the one written as the line writes it */ if (j >= 0) W[j].c.push(["doer", m[1] === "فاعله" ? "fail" : /نائب/.test(m[1]) ? "naib" : "ismKana", null]); };
    cards.forEach((li, i) => { doerOf(li, i); const n = [...li.querySelectorAll(".vnote")].map(tx).join(" "); if (/MECRÛR olmak zorundadır|must be MAJRUR|MUST be MAJRUR/i.test(n) && W[i + 1]) W[i + 1].c.push(["why", null, "jarr"]); });
    // the map: the arrows carry their ends since v492; the older page is asked for the graph it draws
    const map = (from, to, kind) => { const x = W[to]; if (!x) return; const f = S(W[from] && W[from].w).replace(/^[وف](?=..)/, ""); const inna = /^[لب]?(ا|أ|إ)ن|^كأن|^لكن|^لعل|^ليت/.test(f) && !(W[from] && W[from].cls === "verb"); const r = { jarr: "majrur", idafa: "mudafIlayh", fail: "fail", maful: "maful", nida: "munada", lajins: "ismInna", khabar: W[from] && W[from].cls === "verb" ? "khabarKana" : inna ? "khabarInna" : "khabar", ism: inna ? "ismInna" : "ismKana" }[kind]; if (r) x.c.push(["map", r, null]); };
    const arcs = [...d.querySelectorAll("[data-sj]")]; if (arcs.length || window.Tutarli492) arcs.forEach(a => { const m = a.dataset.sj.split(","); map(+m[0], +m[1], m[2]); });
    else if (d.querySelector(".shajara")) { let rows = null; try { const tv = Typed368.pre(s); rows = SentenceAnalyzer.analyze(tv ? tv.text : s); } catch (e) {} if (rows) Shajara.build(rows).edges.forEach(e => map(e.from, e.to, e.kind)); }
    d.querySelectorAll(".qw-ledger .qw-row").forEach(q => { const i = +(tx(q.querySelector(".qw-w small")).replace("#", "")) - 1, ar = tx(q.querySelector(".qw-rule .ar")), R = RULE.find(x => x[0] === ar); if (R && LED[R[1]] && W[i]) W[i].c.push(["led", LED[R[1]], null]); });
    d.querySelectorAll(".hoca-line").forEach((l, i) => { const q = tx(l.querySelector(".hoca-q")); if (!/🧠/.test(q) || !W[i + 1]) return; const k = Object.keys(Q).find(k => q.includes(k)); if (k) W[i + 1].c.push(["quest", Q[k], null]); });
    return o; });
}

// ── what clashes in one word (both here and in the suite)
const NEED = { mubtada: "raf", khabar: "raf", fail: "raf", naib: "raf", ismKana: "raf", khabarInna: "raf", maful: "nasb", mutlaq: "nasb", lah: "nasb", maah: "nasb", zarf: "nasb", khabarKana: "nasb", ismInna: "nasb", hal: "nasb", mudafIlayh: "jarr", majrur: "jarr" };
const kin = r => /^khabar/.test(r || "") ? "khabar" : r;
function clashes(w, i, W) { const out = [];
  const said = [["line", w.role, w.k], ...w.c.filter(x => x[0] !== "gloss")];
  if (w.cls !== "noun") { for (const [p, r] of w.c) if (r && p !== "old" && p !== "quest") out.push(p + ":" + r + "≠" + w.cls); else if (r && w.cls === "verb") out.push(p + ":" + r + "≠" + w.cls); return out; }
  const ok = (r, k) => !r || !k || !NEED[r] || NEED[r] === k || (r === "zarf" && k === "jarr");
  for (const [p, r, k] of said) if (!ok(r, k)) out.push(p + ":" + r + "+" + k);
  for (let a = 0; a < said.length; a++) for (let b = a + 1; b < said.length; b++) { const [p, r, k] = said[a], [q, r2, k2] = said[b];
    if (r && r2 && kin(r) !== kin(r2)) out.push(p + ":" + r + "≠" + q + ":" + r2); if (k && k2 && k !== k2) out.push(p + ":" + k + "≠" + q + ":" + k2); if (!(r && k) || !ok(r, k)) { if (!ok(r, k2)) out.push(p + ":" + r + "≠" + q + ":" + k2); if (!ok(r2, k)) out.push(q + ":" + r2 + "≠" + p + ":" + k); } }
  if (!w.role) for (const [p, r] of w.c) if (r && /map|led|doer/.test(p)) out.push("line:none≠" + p + ":" + r);   // the card asserts no office, another panel does
  if (w.c.some(x => x[0] === "gloss")) out.push("gloss:verb≠noun");
  return [...new Set(out)]; }

function sentences(set, root) { const F = f => path.join(root, f);
  if (set === "battery" || set === "class" || set === "unseen") { const f = F(set === "class" ? "tools/thl492_class.txt" : set === "unseen" ? "tools/thl492_unseen.txt" : "tools/typed_battery.txt"); return fs.readFileSync(f, "utf8").split("\n").map(x => x.trim()).filter(x => x && !x.startsWith("#")).map((x, i) => ({ id: set + ":" + (i + 1), text: x.replace(/=\S+/g, "").replace(/~/g, "").replace(/\s+/g, " ").trim() })); }
  if (set === "roles") return fs.readFileSync(F("content/eval/roles_retired369.jsonl"), "utf8").split("\n").filter(Boolean).map(x => JSON.parse(x)).map(r => ({ id: r.id, text: r.text }));
  const out = [], D = F("content/samples"); for (const id of fs.readdirSync(D).sort()) { const C = path.join(D, id, "chapters"); if (!fs.existsSync(C)) continue; for (const c of fs.readdirSync(C).filter(x => /\.json$/.test(x)).sort()) { const ch = JSON.parse(fs.readFileSync(path.join(C, c), "utf8")); for (const sn of ch.sentences || []) { const t = (sn.tokens || []).map(t => (t.surface && (t.surface.full || t.surface.ar)) || (typeof t.surface === "string" ? t.surface : "")).join(" ").replace(/[«»،.:!؟؛()]/g, " ").replace(/\s+/g, " ").trim(), n = t.split(" ").length; if (n >= 2 && n <= 25) out.push({ id: id + " " + c.replace(".json", "") + ":" + sn.id, text: t }); } } } return out; }

module.exports = { pageProbe, clashes, sentences, strip };
if (require.main === module) (async () => {
  const arg = (k, d) => { const i = process.argv.indexOf(k); return i > 0 ? process.argv[i + 1] : d; }, root = path.resolve(__dirname, "..");
  const set = arg("--set", "class"), modes = arg("--modes", "bare,vowelled").split(","), step = +arg("--step", 1), [pi, pn] = arg("--part", "0/1").split("/").map(Number), list = +arg("--list", 12);
  const { chromium } = require("playwright-core"); const b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH }), p = await b.newPage();
  await p.addInitScript(() => { try { localStorage.setItem("qissa-welcomed", "1"); localStorage.setItem("qissa-lang", "tr"); } catch (e) {} });
  await p.goto("file://" + path.resolve(arg("--page", path.join(root, "prototype/reader.html"))), { waitUntil: "load", timeout: 300000 }); await p.waitForFunction(() => typeof STORIES !== "undefined" && STORIES.length > 10 && window.__qissaBootedAt, null, { timeout: 300000 });
  const again = arg("--again") ? new Set(JSON.parse(fs.readFileSync(arg("--again"), "utf8")).filter(o => o.w.some((w, j) => clashes(w, j, o.w).length)).map(o => o.id)) : null;   // --again FILE: only the sentences that an earlier --json of this tool found contradicting
  const all = sentences(set, root).filter(x => !again || again.has(x.id)).filter((x, i) => i % step === 0).filter((x, i) => i % pn === pi), OUT = [];
  for (const mode of modes) { const T = { s: 0, err: 0, words: 0, clash: 0, core: 0, bad: 0, badCore: 0, open: 0, named: 0, nouns: 0 }, kinds = {}, ex = [];
    for (let i = 0; i < all.length; i += 40) { const part = all.slice(i, i + 40), R = await p.evaluate(pageProbe, part.map(x => mode === "bare" ? strip(x.text) : x.text));
      R.forEach((o, k) => { T.s++; if (o.err) { T.err++; return; } let bad = 0, core = 0; o.w.forEach((w, j) => { T.words++; if (w.tier === "open") T.open++; if (w.cls === "noun") { T.nouns++; if (w.role) T.named++; } const c = clashes(w, j, o.w); if (!c.length) return; bad++; T.clash++; const cc = c.filter(x => !/old|quest/.test(x)); if (cc.length) { core++; T.core++; } for (const x of c) { const t = x.replace(/[^:≠+]+/g, m => m); kinds[t] = (kinds[t] || 0) + 1; } if (cc.length) ex.push([part[k].id, w.w, cc.join(" "), w.line.slice(0, 90), o.s.slice(0, 90)]); });
        if (bad) T.bad++; if (core) T.badCore++; OUT.push({ id: part[k].id, mode, ms: o.ms, w: o.w }); }); }
    const per = n => (100 * n / Math.max(1, T.s)).toFixed(1);
    console.log(`[${set} · ${mode}] sentences ${T.s} (no answer ${T.err}) · words ${T.words}, nouns ${T.nouns}, with an office ${T.named}, open ${T.open} · words with a contradiction ${T.clash} (${per(T.clash)} per 100 sentences), in ${T.bad} sentences · without the old model's chip and question: ${T.core} (${per(T.core)} per 100), in ${T.badCore} sentences`);
    console.log("  " + Object.entries(kinds).sort((a, b) => b[1] - a[1]).slice(0, 40).map(x => x.join(" ")).join(" · ")); for (const e of ex.filter((x, i) => i % Math.max(1, Math.floor(ex.length / list)) === 0).slice(0, list)) console.log("   " + e.join(" ¦ ")); }
  if (arg("--json")) fs.writeFileSync(arg("--json"), JSON.stringify(OUT)); await b.close();
})().catch(e => { console.error("FAIL", e.message); process.exit(2); });
