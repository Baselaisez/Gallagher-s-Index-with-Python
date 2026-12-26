#!/usr/bin/env node
/* tools/ustad_exam.js — the Ustadh's own exam (v494-SIN): one command, every witness, honest intervals.
     node tools/ustad_exam.js --list class,unseen,judge-right,judge-wrong [--with guess,rules,slip,zabt,net,pair,tanik,FILE.jsonl] [--mode vowelled|bare]
     … --list FILE.jsonl --closed       totals only: no word, no id, no example; the reading is written into the run log and a second one of the same list by the same page is refused
   LISTS  a name of content/eval/ustad494/ or a path; a row = { id, sentence, words, office?: [an office, "a|b" where both stand, or null] , slip: null | { word, also: [], kind, right? }, cluster? }
   WITNESSES  rules  the engine's card, silent where its tier is «open»           guess  the same card, its guess on open words too
              zabt   Zabt492 (written endings)       slip  Slip494 (closed rules)       tanik  Tanik494 (two witnesses)      «not built» where the page has none
              net    the page's own model: office with its probability; an ending is blamed where the written one has under .05
              pair   card and net name the same office; Zabt492 and the net object to the same word
              FILE   answers of any later model, one a line: { id, word: place from 0, office, p }; office "slip" = «this word is wrong»; what is absent = «cannot say»
              NAME@.8  only what is said with p ≥ .8 (net, pair, FILE)
   COLUMNS  office: right / wrong / cannot say, of the words that carry an office · faulty sentences: the right WORD named / only another word / nothing · right sentences: blamed
   INTERVALS  95 %, bootstrap by sentence (by `cluster` where a row has one), 10,000 draws, seed 494; where every draw is the same (0 or all), the exact binomial bound instead: 0 of 60 is not «0 %».
   --shuffle  the mutation: gold offices change places, the slip falls on a random word; the shares must fall to the chance printed beside them.
   --json FILE  the counts (open lists only) · --keep DIR  the raw answers (open lists only) · --page PAGE · --log FILE
   Every list of ours is «seen by us, development»: no figure from it goes to the owner without those words. */
const fs = require("fs"), path = require("path"), http = require("http"), crypto = require("crypto");
const APP = path.resolve(__dirname, ".."), DIR = path.join(APP, "content/eval/ustad494"), ARABIC = /[\u0600-\u06FF\u0750-\u077F\uFB50-\uFDFF\uFE70-\uFEFF]/;
const strip = x => String(x || "").normalize("NFC").replace(/[\u064B-\u0652\u0670\u0640\u06D6-\u06ED]/g, "");
const sha = b => crypto.createHash("sha256").update(b).digest("hex");

// ── numbers
const rng = seed => { let a = seed >>> 0; return () => { a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; };
const FEW = 5;
/* P = [[hits, of], …] one pair a cluster → { k, n, share, lo, hi } in per cent */
function interval(P, { draws = 10000, seed = 494 } = {}) {
  P = P.filter(x => x[1] > 0); const k = P.reduce((a, x) => a + x[0], 0), n = P.reduce((a, x) => a + x[1], 0), m = P.length; if (!n) return { k: 0, n: 0, share: null, lo: null, hi: null };
  if (m < FEW) return { k, n, share: 100 * k / n, lo: null, hi: null, few: m };   // three stories are no sample: the share stands alone, without an interval
  const one = 1 - Math.pow(.025, 1 / m); if (P.every(x => x[0] === 0)) return { k, n, share: 0, lo: 0, hi: 100 * one, exact: true }; if (P.every(x => x[0] === x[1])) return { k, n, share: 100, lo: 100 * (1 - one), hi: 100, exact: true };
  const r = rng(seed), o = new Float64Array(draws); for (let d = 0; d < draws; d++) { let a = 0, b = 0; for (let i = 0; i < m; i++) { const x = P[Math.floor(r() * m)]; a += x[0]; b += x[1]; } o[d] = 100 * a / b; } o.sort();
  return { k, n, share: 100 * k / n, lo: o[Math.floor(.025 * draws)], hi: o[Math.ceil(.975 * draws) - 1] }; }
const show = c => !c || !c.n ? "–" : `${c.k}/${c.n} ${c.share.toFixed(1)} % ${c.few ? `[only ${c.few}: no interval]` : `[${c.lo.toFixed(1)}, ${c.hi.toFixed(1)}]`}`;

// ── the gold against an answer
const KIN = { khabarKana: "khabar", khabarInna: "khabar", ismInna: "mubtada" }, kin = r => KIN[r] || r;   // the judge's rule of comparison
const same = (gold, said) => !!said && String(gold).split("|").some(g => g === said || kin(g) === kin(said));
/* one sentence, one witness → counts. an answer = { office: { place: [office, p] }, blame: [{ word, out }], left } or null (no answer from the witness) */
function score(row, a) { const c = { on: 0, or: 0, ow: 0, os: 0, sn: 0, sw: 0, so: 0, sm: 0, extra: 0, tn: 0, tr: 0, rn: 0, rb: 0, none: a ? 0 : 1 }, O = (a && a.office) || {}, B = (a && a.blame) || [];
  (row.office || []).forEach((g, i) => { if (!g) return; c.on++; const x = O[i]; if (!x || !x[0]) c.os++; else if (same(g, x[0])) c.or++; else c.ow++; });
  if (row.slip) { c.sn++; const T = [row.slip.word, ...(row.slip.also || [])], at = B.filter(b => T.includes(b.word)); if (at.length) c.sw++; else if (B.length) c.so++; else c.sm++; c.extra += B.length - at.length;
    if (row.slip.right) { c.tn++; if (at.some(b => b.out && endCase(b.out) && endCase(b.out) === endCase(row.slip.right))) c.tr++; } }
  else { c.rn++; if (B.length) c.rb++; } return c; }
const endCase = w => { const m = /([\u064B-\u0650])\u0651?ا?$/.exec(String(w).normalize("NFC")); return m ? { "\u064C": 1, "\u064F": 1, "\u064B": 2, "\u064E": 2, "\u064D": 3, "\u0650": 3 }[m[1]] : 0; };
function table(rows, C, opt) { const P = (a, b) => { const by = new Map(); rows.forEach((r, i) => { const k = r.cluster || "#" + i, x = by.get(k) || [0, 0]; x[0] += C[i][a]; x[1] += C[i][b]; by.set(k, x); }); return interval([...by.values()], opt); };
  return { office_right: P("or", "on"), office_wrong: P("ow", "on"), office_silent: P("os", "on"), slip_word: P("sw", "sn"), slip_other: P("so", "sn"), slip_missed: P("sm", "sn"), slip_named: P("tr", "tn"), blamed: P("rb", "rn"), extra: C.reduce((a, c) => a + c.extra, 0), none: C.reduce((a, c) => a + c.none, 0) }; }
/* the mutation: offices change places over the whole list; the slip falls on any word of its sentence. chance = what blind luck gives this witness */
function shuffled(rows, seed = 494) { const r = rng(seed), G = []; rows.forEach((x, i) => (x.office || []).forEach((g, j) => { if (g) G.push(g); })); for (let i = G.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [G[i], G[j]] = [G[j], G[i]]; } let k = 0;
  return rows.map(x => ({ ...x, office: x.office && x.office.map(g => g ? G[k++] : null), slip: x.slip && { kind: x.slip.kind, word: Math.floor(r() * x.words.length), also: [] } })); }
function chance(rows, A) { let n = 0, e = 0, sn = 0, se = 0; const G = []; rows.forEach(x => (x.office || []).forEach(g => { if (g) G.push(g); }));
  rows.forEach((x, i) => { const a = A[i]; (x.office || []).forEach((g, j) => { if (!g) return; n++; const s = a && a.office && a.office[j]; if (s && s[0]) e += G.filter(y => same(y, s[0])).length / G.length; }); if (x.slip) { sn++; se += a && a.blame ? new Set(a.blame.map(b => b.word)).size / x.words.length : 0; } });
  return { office: n ? 100 * e / n : null, slip: sn ? 100 * se / sn : null }; }

// ── lists
function readList(name) { const f = /[\\/]|\.jsonl$/.test(name) ? path.resolve(name) : path.join(DIR, name + ".jsonl"); if (!fs.existsSync(f)) throw new Error("no such list: " + path.basename(f)); const b = fs.readFileSync(f); return { name: path.basename(f, ".jsonl"), file: f, sha: sha(b), bytes: b }; }
function parseList(L) { const R = L.bytes.toString("utf8").split("\n").filter(Boolean).map((l, i) => { let r; try { r = JSON.parse(l); } catch (e) { throw new Error("line " + (i + 1) + " is no JSON"); } const w = r.words || String(r.sentence).trim().split(/\s+/); if (r.office && r.office.length !== w.length) throw new Error("line " + (i + 1) + ": offices and words differ in number");
    const s = r.slip || null; if (s && ![s.word, ...(s.also || [])].every(k => Number.isInteger(k) && k >= 0 && k < w.length)) throw new Error("line " + (i + 1) + ": the marked word is not in the sentence"); return { id: r.id || String(i + 1), words: w, office: r.office || null, slip: s, cluster: r.cluster, seen: r.seen !== false }; }); if (new Set(R.map(r => r.id)).size !== R.length) throw new Error("two rows with one id"); return R; }

// ── the page: card, Zabt492, Slip494, Tanik494
async function openPage(file) { const { chromium } = require("playwright-core"), b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH }), p = await b.newPage(); await p.addInitScript(() => { try { localStorage.setItem("qissa-welcomed", "1"); localStorage.setItem("qissa-lang", "tr"); } catch (e) {} });
  await p.goto("file://" + path.resolve(file), { waitUntil: "load", timeout: 300000 }); await p.waitForFunction(() => typeof STORIES !== "undefined" && STORIES.length > 10 && window.__qissaBootedAt, null, { timeout: 300000 }); return { p, close: () => b.close() }; }
function zabtProbe(T) { return T.map(t => { if (typeof Zabt492 === "undefined") return { nb: 1 }; try { const v = DabtEngine.vowel(t, "endings"), g = Zabt492.ask(v, t); while (!g.next().done) {} return { n: v.words.length, w: v.words.map((x, i) => [i, x.out, x.ok === undefined ? null : x.ok]), left: (v.left492 || []).map(x => v.words.indexOf(x)) }; } catch (e) { return { err: String(e && e.message || e).slice(0, 80) }; } }); }
/* Slip494 and Tanik494 are asked as `X.ask(sentence)`; the answer is a list (or runs out as one) of { i | word | at: place from 0, out? }. Another shape is an error here, never a silent zero */
function askProbe([name, T]) { const X = name === "slip" ? (typeof Slip494 === "undefined" ? null : Slip494) : (typeof Tanik494 === "undefined" ? null : Tanik494); if (!X) return T.map(() => ({ nb: 1 }));
  return T.map(t => { try { if (typeof X.ask !== "function") return { err: "no ask()" }; let r = X.ask(t); if (r && typeof r.next === "function") { const o = []; let s; while (!(s = r.next()).done) if (s.value) o.push(s.value); r = o.length ? o : s.value || []; } if (r && !Array.isArray(r)) r = r.slips || r.found || (("i" in r || "word" in r || "at" in r) ? [r] : null); if (r === null || r === undefined) r = [];
      const o = r.map(x => ({ word: [x.i, x.word, x.at].find(k => Number.isInteger(k)), out: typeof x.out === "string" ? x.out : null, office: x.office || null, p: x.p })); return o.some(x => x.word === undefined) ? { err: "an answer without a place" } : { slips: o }; } catch (e) { return { err: String(e && e.message || e).slice(0, 80) }; } }); }

// ── the net: the page's own worker, with the whole distribution of the offices handed out beside the letters' (one line of the served text, never of the file)
async function openNet(page) { const F = JSON.parse(fs.readFileSync(path.resolve(page), "utf8").match(/^const MODEL377 = (\{.*\});/m)[1]), ROOT = path.dirname(path.resolve(page)), W0 = fs.readFileSync(path.join(ROOT, F.worker[0]), "utf8"), W1 = W0.replace("d: m.raw ? probs.diac : undefined", "d: m.raw ? probs.diac : undefined, q: m.raw ? probs.role : undefined, L: m.raw ? W377.meta.labels : undefined, T: m.raw ? W377.meta.calibration_T : undefined"); if (W1 === W0) throw new Error("the worker's text has changed: the net cannot be asked");
  const { chromium } = require("playwright-core"), srv = http.createServer((q, r) => { const u = decodeURIComponent(q.url.split("?")[0]); if (u === "/") { r.writeHead(200, { "content-type": "text/html" }); r.end("<!doctype html><title>net</title>"); return; } const f = path.resolve(ROOT, u.slice(1)); if (!f.startsWith(ROOT + path.sep + "model") || !fs.existsSync(f)) { r.writeHead(404); r.end(); return; }
    r.writeHead(200, { "content-type": f.endsWith(".js") ? "text/javascript" : "application/octet-stream" }); r.end(u.slice(1) === F.worker[0] ? W1 : fs.readFileSync(f)); });
  await new Promise(ok => srv.listen(0, "127.0.0.1", ok)); const b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH, args: ["--no-sandbox"] }), p = await b.newPage(); await p.goto(`http://127.0.0.1:${srv.address().port}/`);
  await p.evaluate(async F => { const g = async k => (await fetch(F[k][0])).arrayBuffer(), net = await g("net"), rt = await g("rt"), w = window.W = new Worker(F.worker[0], { type: "module" }); window.R = new Map(); return new Promise((ok, no) => { w.onerror = e => no(new Error("worker " + e.message)); w.onmessage = e => { const m = e.data; if (m.k === "ready") ok(1); else if (m.k === "fail" && !m.id) no(new Error("the net did not open")); else { const f = window.R.get(m.id); window.R.delete(m.id); if (f) f(m); } }; w.postMessage({ k: "open", net, rt }, [net, rt]); }); }, F);
  const read = async words => { const o = []; for (let i = 0; i < words.length; i += 25) o.push(...await p.evaluate(async L => { const o = []; for (const w of L) { const id = "x" + (window.N = (window.N || 0) + 1), m = await new Promise(f => { window.R.set(id, f); window.W.postMessage({ k: "read", id, words: w, t: 3.5, raw: true }); }); o.push(m.k === "read" ? { d: m.d, q: m.q, r: m.r, L: m.L, T: m.T } : null); } return o; }, words.slice(i, i + 25).map(W => W.map(strip)))); return o; };
  return { read, close: async () => { await b.close(); srv.close(); } }; }
const soften = (q, T) => { const g = q.map(x => Math.log(Math.max(x, 1e-6)) / T), m = Math.max(...g), e = g.map(x => Math.exp(x - m)), s = e.reduce((a, b) => a + b, 0); return e.map(x => x / s); };
const HAR = { "\u064E": "a", "\u064F": "u", "\u0650": "i", "\u064B": "an", "\u064C": "un", "\u064D": "in", "\u0652": "o" }, KEYS = { o: "-", e: "a", ae: "a", Sae: "Sa" };
/* the written last vowel's probability by the net, or null where the net is not asked: under three letters, no vowel written on the last letter, a sukūn or «ـًا» (the judge's rule, ust494/ml_ends.py) */
function endings(words, m) { return words.map((w, i) => { const S = []; for (const c of w.normalize("NFC")) if (/[\u064B-\u0652\u0670]/.test(c)) { if (S.length) S[S.length - 1][1] += c; } else if (c !== "\u0640") S.push([c, ""]); const q = m && m.d && m.d[i]; if (S.length < 3 || !q || q.length < S.length) return null; const mk = [...S[S.length - 1][1]].filter(c => HAR[c]).map(c => HAR[c]); if (!mk.length || !/^(?:a|u|i|un|in)$/.test(mk[0])) return null;
  const c = {}; soften(q[S.length - 1], m.T.diac).forEach((x, k) => { let y = KEYS[m.L.diac[k]] || m.L.diac[k]; if (y[0] === "S") y = y.slice(1) || "-"; c[y] = (c[y] || 0) + x; }); return [c[mk[0]] || 0, Object.keys(c).reduce((a, b) => c[b] > c[a] ? b : a)]; }); }

// ── every witness's answers to a list, in the one form that score() reads
async function answers(rows, names, S, mode) { const text = rows.map(r => mode === "bare" ? r.words.map(strip).join(" ") : r.words.join(" ")), has = n => names.some(x => x.split("@")[0] === n), raw = {}; const many = async (f, T, wrap) => { const o = []; for (let i = 0; i < T.length; i += 20) o.push(...await S.page.p.evaluate(f, wrap ? wrap(T.slice(i, i + 20)) : T.slice(i, i + 20))); return o; };
  if (has("rules") || has("guess") || has("pair")) raw.card = await many(require("./coherence492.js").pageProbe, text); if (has("zabt") || has("pair")) raw.zabt = await many(zabtProbe, text); for (const n of ["slip", "tanik"]) if (has(n)) raw[n] = await many(askProbe, text, T => [n, T]);
  if (has("net") || has("pair")) raw.net = await S.net.read(rows.map(r => r.words));
  const card = (i, open) => { const o = raw.card[i], r = rows[i]; if (!o || o.err || o.w.length !== r.words.length) return null; const F = {}; o.w.forEach((w, j) => { if (w.role && (open || w.tier !== "open")) F[j] = [w.role, 1]; }); return { office: F, tier: o.w.map(w => w.tier) }; };
  const zabt = i => { const z = raw.zabt[i]; if (!z || z.err || z.n !== rows[i].words.length) return null; return { blame: z.w.filter(x => x[2] === false).map(x => ({ word: x[0], out: x[1] })), left: z.left }; };
  const net = i => { const m = raw.net[i]; if (!m || !m.r) return null; const F = {}; m.r.forEach((x, j) => { F[j] = x; }); const E = mode === "bare" ? [] : endings(rows[i].words, m); return { office: F, blame: E.map((x, j) => x && x[0] < .05 ? { word: j, p: 1 - x[0] } : null).filter(Boolean) }; };
  const pair = i => { const g = card(i, true), n = net(i), z = zabt(i), F = {}; if (!g || !n) return null; for (const j of Object.keys(g.office)) if (n.office[j] && same(g.office[j][0], n.office[j][0])) F[j] = [g.office[j][0], n.office[j][1]]; return { office: F, blame: z ? z.blame.filter(b => n.blame.some(x => x.word === b.word)).map(b => ({ ...b, p: n.blame.find(x => x.word === b.word).p })) : [] }; };
  const out = {}; for (const full of names) { const [n, lim] = full.split(/@(?=[\d.]+$)/); let A;
    if (n === "rules" || n === "guess") A = { cols: "o", a: rows.map((r, i) => card(i, n === "guess")) }; else if (n === "zabt") A = raw.zabt.some(z => z.nb) ? { nb: 1 } : { cols: mode === "bare" ? "" : "s", a: rows.map((r, i) => zabt(i)) }; else if (n === "net") A = { cols: mode === "bare" ? "o" : "os", a: rows.map((r, i) => net(i)) }; else if (n === "pair") A = { cols: mode === "bare" ? "o" : "os", a: rows.map((r, i) => pair(i)) };
    else if (n === "slip" || n === "tanik") { const R = raw[n]; if (R.some(x => x.nb)) A = { nb: 1 }; else { const e = R.find(x => x.err); if (e && R.every(x => x.err)) throw new Error(n + ": " + e.err); A = { cols: n === "slip" ? "s" : "os", a: R.map(x => x.err ? null : { office: Object.fromEntries(x.slips.filter(y => y.office).map(y => [y.word, [y.office, y.p === undefined ? 1 : y.p]])), blame: x.slips.filter(y => !y.office) }) }; } }
    else A = { cols: "os", a: S.files[n].answers(rows) };
    if (A.a && lim) A.a = A.a.map(a => a && { ...a, office: Object.fromEntries(Object.entries(a.office || {}).filter(([, x]) => x[1] >= +lim)), blame: (a.blame || []).filter(b => b.p === undefined || b.p >= +lim) }); out[full] = A; }
  return { out, raw }; }
function answerFile(f) { const by = new Map(); fs.readFileSync(f, "utf8").split("\n").filter(Boolean).forEach((l, i) => { const x = JSON.parse(l); if (x.id === undefined || !Number.isInteger(x.word) || typeof x.office !== "string") throw new Error(path.basename(f) + " line " + (i + 1) + ": { id, word, office, p } expected"); if (!by.has(x.id)) by.set(x.id, []); by.get(x.id).push(x); });
  return { answers: rows => rows.map(r => { const L = by.get(r.id); if (!L) return null; return { office: Object.fromEntries(L.filter(x => x.office !== "slip").map(x => [x.word, [x.office, x.p === undefined ? 1 : x.p]])), blame: L.filter(x => x.office === "slip").map(x => ({ word: x.word, out: x.out, p: x.p })) }; }) }; }

// ── the run log of closed lists
const logged = (log, list, page) => fs.existsSync(log) && fs.readFileSync(log, "utf8").split("\n").filter(Boolean).some(l => { try { const r = JSON.parse(l); return r.list_sha256 === list && r.page_sha256 === page; } catch (e) { return false; } });
const stamp = () => new Date().toISOString().replace(/\.\d+Z/, "Z");

function print(say, L, rows, res, mode, extra) { const f = rows.filter(r => r.slip).length, w = rows.reduce((a, r) => a + (r.office || []).filter(Boolean).length, 0); say(`\n== ${L.name} (${mode})${L.closed ? "" : rows.every(r => !r.seen) ? " · not seen before by those who write the rules" : " · SEEN BY US, development"} · ${rows.length} sentences: ${rows.length - f} right, ${f} faulty · ${w} words with an office`);
  const T = [["witness"].concat(w ? ["office right", "wrong", "cannot say"] : [], f ? ["slip: the right WORD", "another word only", "not found"] : [], f && rows.some(r => r.slip && r.slip.right) ? ["right ending named"] : [], rows.length - f ? ["right sentences blamed"] : [], ["other"])]; const named = f && rows.some(r => r.slip && r.slip.right);
  for (const [n, t] of Object.entries(res)) { if (t.nb) { T.push([n, "not built"]); continue; } const o = /o/.test(t.cols), s = /s/.test(t.cols); T.push([n].concat(w ? ["office_right", "office_wrong", "office_silent"].map(k => o ? show(t[k]) : "–") : [], f ? ["slip_word", "slip_other", "slip_missed"].map(k => s ? show(t[k]) : "–") : [], named ? [s && t.names ? show(t.slip_named) : "–"] : [], rows.length - f ? [s ? show(t.blamed) : "–"] : [], [[t.extra ? `${t.extra} further words blamed` : "", t.none ? `no answer in ${t.none}` : "", t.chance ? `chance: ${t.chance.office === null || !o ? "" : "office " + t.chance.office.toFixed(1) + " % "}${t.chance.slip === null || !s ? "" : "slip " + t.chance.slip.toFixed(1) + " %"}` : ""].filter(Boolean).join("; ")])); }
  const W = T[0].map((_, i) => Math.max(...T.map(r => (r[i] || "").length))); for (const r of T) say("  " + r.map((x, i) => x.padEnd(W[i])).join("  ").trimEnd()); if (extra) say("  " + extra); }

async function main(argv) { const arg = (k, d) => { const i = argv.indexOf(k); return i >= 0 ? argv[i + 1] : d; }, on = k => argv.includes(k), closed = on("--closed"), mode = arg("--mode", "vowelled"), page = path.resolve(arg("--page", path.join(APP, "prototype/reader.html"))), log = path.resolve(arg("--log", path.join(DIR, "RUNS.jsonl")));
  const say = s => { if (closed && ARABIC.test(s)) throw new Error("a closed list: text was about to be printed"); console.log(s); }; const names = arg("--with", "guess,rules,slip,zabt,net,pair,pair@.8,tanik").split(",").filter(Boolean), lists = arg("--list", "class,unseen,judge-right,judge-wrong").split(",");
  if (!/^(vowelled|bare)$/.test(mode)) throw new Error("--mode vowelled|bare"); if (closed && ["--shuffle", "--json", "--keep"].some(on)) throw new Error("with --closed there is no --shuffle, --json or --keep"); if (closed && lists.length !== 1) throw new Error("one closed list at a time");
  for (const l of lists) if (!closed && /(^|[\\/])locked_|\.locked\.|closed/i.test(l)) throw new Error("this list is closed: only with --closed");
  const known = /^(?:guess|rules|slip|zabt|net|pair|tanik)$/, files = {}; for (const n of names) { const b = n.split(/@(?=[\d.]+$)/)[0]; if (known.test(b)) continue; if (!fs.existsSync(b)) throw new Error("no witness of the name " + path.basename(b)); files[b] = answerFile(b); }
  const LS = lists.map(readList), need = k => names.some(n => k.includes(n.split("@")[0])), pageSha = need(["guess", "rules", "slip", "zabt", "net", "pair", "tanik"]) || closed ? sha(fs.readFileSync(page)) : null;
  if (closed && logged(log, LS[0].sha, pageSha)) throw new Error("REFUSED: the run log holds a reading of this closed list by this page; a second reading is no exam");
  const S = { files }, all = {}; let begun = false; try { if (need(["guess", "rules", "slip", "zabt", "pair", "tanik"])) S.page = await openPage(page); if (need(["net", "pair"])) S.net = await openNet(page);
    say(`v494-SIN · ${stamp()} · page ${pageSha ? pageSha.slice(0, 12) : "none"} · intervals 95 %, by sentence, 10,000 draws, seed 494${on("--shuffle") ? " · GOLD SHUFFLED (mutation)" : ""}`);
    for (const L of LS) { let rows = parseList(L); if (closed) { fs.appendFileSync(log, JSON.stringify({ k: "START", at: stamp(), list_sha256: L.sha, page_sha256: pageSha, sentences: rows.length, with: names.map(n => path.basename(n)), mode }) + "\n"); begun = true; }
      const { out, raw } = await answers(rows, names, S, mode); if (on("--shuffle")) rows = shuffled(rows); const res = {}; for (const n of names) { const A = out[n], nm = path.basename(n); if (A.nb) { res[nm] = { nb: 1 }; continue; } res[nm] = { cols: A.cols, names: A.a.some(a => a && (a.blame || []).some(b => b.out)), ...table(rows, rows.map((r, i) => score(r, A.a[i]))) }; if (on("--shuffle")) res[nm].chance = chance(rows, A.a); }
      print(say, closed ? { name: "closed list " + L.sha.slice(0, 12), closed: true } : L, rows, res, mode); all[L.name] = { sha256: L.sha, mode, res };
      if (closed) fs.appendFileSync(log, JSON.stringify({ k: "DONE", at: stamp(), list_sha256: L.sha, page_sha256: pageSha, totals: res }) + "\n");
      if (arg("--keep")) { fs.mkdirSync(arg("--keep"), { recursive: true }); fs.writeFileSync(path.join(arg("--keep"), L.name + "." + mode + ".json"), JSON.stringify({ rows, out, card: raw.card, zabt: raw.zabt })); } }
  } finally { if (S.page) await S.page.close(); if (S.net) await S.net.close(); if (closed && begun) say("written into the run log"); }
  if (arg("--json")) fs.writeFileSync(arg("--json"), JSON.stringify(all, null, 1)); return all; }

module.exports = { interval, show, same, kin, score, table, shuffled, chance, rng, endings, soften, endCase, strip, sha, readList, parseList, openPage, openNet, answers, answerFile, logged, print, main, ARABIC, DIR };
if (require.main === module) main(process.argv.slice(2)).catch(e => { const c = process.argv.includes("--closed"), m = String(e && e.message || e).split("\n")[0].slice(0, 300); console.error("FAIL " + (c ? m.replace(new RegExp(ARABIC.source, "g"), "") : m)); process.exit(1); });
