/* (v377-ML) THE LATE FILES OF THE MODELS (tools/ml/web/pack_web.py writes this list; --check proves it). They belong to the hosted copy only: the
   one-file reader, the APK and the test suite never ask for one. Each is named by its content and kept by the page in the cache «qissa-model»,
   which no update empties; a file of an older name goes when its successor is in. */
const MODEL377 = {};
const Files377 = {
  can(){ return Late374.on && /^https?:$/.test(location.protocol) && typeof DecompressionStream === "function"; },
  saver(){ const c = navigator.connection; return !!(c && (c.saveData || /(^|-)[23]g$/.test(c.effectiveType || ""))); },
  async cache(){ try { return window.caches ? await caches.open("qissa-model") : null; } catch (e) { return null; } },
  at(k){ return k.startsWith("was.") ? (MODEL377.was || {})[k.slice(4)] : MODEL377[k]; },   // (v491) «was.net»: the file of the release before, which a device may still hold
  async has(...ks){ const c = await this.cache(); if (!c) return false; for (const k of ks) if (!this.at(k) || !(await c.match(this.at(k)[0]).catch(() => null))) return false; return true; },
  // the bytes of one file: from the device, else from the site (told as they come), and then kept
  async get(k, on, signal){ const [n, size] = this.at(k), c = await this.cache(), hit = c && await c.match(n).catch(() => null); if (hit) { const b = await hit.arrayBuffer(); if (b.byteLength === size) { if (on) on(size); return b; } }
    const r = await fetch(n, { signal }); if (!r.ok || !r.body) throw new Error(n + " " + r.status); const u = new Uint8Array(size), rd = r.body.getReader(); let at = 0;
    for (;;) { const { done, value } = await rd.read(); if (done) break; if (at + value.length > size) throw new Error("not the file " + n); u.set(value, at); at += value.length; if (on) on(at); } if (at !== size) throw new Error("cut off " + n);
    if (c) { try { await c.put(n, new Response(u, { headers: { "content-type": /\.js$/.test(n) ? "text/javascript" : "application/octet-stream" } })); const stem = "/model/" + k + "-"; for (const q of await c.keys()) if (q.url.includes(stem) && !q.url.endsWith(n)) await c.delete(q); } catch (e) {} }
    return u.buffer; },
};
/* the second table: asked for once the whole shelf is in, never on data-saver. Until it is there, and wherever it cannot be, the first table answers alone. */
New374.late = async function(){ if (this.D || this.asked || !MODEL377.second || !Files377.can() || (Files377.saver() && !(await Files377.has("second")))) return; this.asked = true;
  try { const b = await Files377.get("second"); this.take(JSON.parse(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream("gzip"))).text())); window.__second377 = performance.now(); } catch (e) { this.asked = false; addEventListener("online", () => this.late(), { once: true }); } };
if (Late374.on) { const go = () => setTimeout(() => New374.late(), 1500); if (BODY341.ready()) go(); else BODY341.wait(go, undefined, "count:second377"); }
/* ONE LIST of the books' counts (tools/ml/books377.py), for harekele and for the witness Shahid378: how the classical books write a bare word. Fetched with the model's files, on the learner's
   word only, never at the start. Its text has four runs (words · frames · levels · slots); take() writes Shahid378's own lines, a few thousand words at a time so that the page stays free
   (twin of books377.unsqueeze), and ask() reads them without lending them to the engines: what is measured with the model is a page whose own answers are the same with and without the list. */
const Kutub377 = {
  t: null,
  async take(b){ if (this.t !== null) return; const z = await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream("gzip"))).text(), [w, f, q, s] = z.split("\x01").map(x => x.split("\n")), out = []; let last = "", t = performance.now();
    for (let y = 0; y < w.length; y++) { if (y % 100 === 99 && performance.now() - t > 8) { await new Promise(r => setTimeout(r)); t = performance.now(); } last = last.slice(0, w[y].charCodeAt(0) - 48) + w[y].slice(1); out.push(this.line(last, f[y], q[y], s[y])); }
    this.t = out.join("\n"); },
  // one word's line: in a run of silent letters (ا ى آ and the last one) the marks are written, after «'», only when one of them has a vowel
  line(w, f, q, s){ const n = w.length - 1, R = [], S = s ? s.split("|") : null; for (let i = 0; i <= n; i++) { const d = i === n || "اىآ".includes(w[i]), r = R[R.length - 1]; if (r && r[1] === d) r[0]++; else R.push([1, d]); }
    return w + "\t" + f.split(" ").map((x, i) => { let g = "", j = 0; for (const [m, d] of R) { if (d && x[j] !== "'") { g += "-".repeat(m); continue; } if (d) j++; g += x.slice(j, j + m); j += m; } return g + "." + q[i] + (S ? S[i] : ""); }).join(" "); },
  ask(b, k){ if (this.t === null) return {}; const T = Shahid378.T; Shahid378.T = this.t; try { return Shahid378.ask(b, k); } finally { Shahid378.T = T; } },
  // for each open word of a sentence (bare words W): [[frame, times in this slot, times anywhere], …], or null
  counts(W, open){ return W.map((w, i) => { if (!open[i] || !w || Shahid378.bare(w) !== w) return null; const e = Object.entries(this.ask(w, Shahid378.slot(Shahid378.bare(W[i - 1]), Shahid378.bare(W[i + 1])))); return e.length ? e.map(([f, [a, b]]) => [f, a, b]) : null; }); },
};
/* THE MODEL ON THE LEARNER'S OWN DEVICE (v377-ML). In the vowelling lab, «every vowel»: the words the page itself leaves open may be read by the small
   model — only when the learner asks, its size said first, in a worker of its own. What it writes is a SUGGESTION and drawn as one: it is not put into
   the engines' answer (v.words), so no rule, role or certainty rests on it, and the page's certain and likely words stand. The combination is
   tools/ml/sinav.py's: H2 over listed() with the books' counts. A story's own text never comes here. */
const Harekele377 = {
  w: null, st: "off", got: 0, ctl: null, memo: new Map(), want: null, idle: 0, KEYS: ["net", "rt", "books", "ort", "worker"],
  // (v491) a device that holds the files of the release before goes on with them: they give the vowels, not the office. The new ones come only when the learner asks; then the old ones go (Files377.get).
  old: false, need: null, keys(old = this.old){ return this.KEYS.map(k => old && MODEL377.was && MODEL377.was[k] ? "was." + k : k); },
  mb(ks = this.keys()){ return (ks.reduce((a, k) => a + Files377.at(k)[1], 0) / 1e6).toFixed(0); },
  // what is on the device: the whole new set, the whole old one, or neither; need = the new files that would have to be fetched
  async look(){ this.kept = false; this.need = null; const N = this.keys(false), miss = []; for (const k of N) if (!(await Files377.has(k))) miss.push(k); this.need = miss.length ? miss : null;
    if (!miss.length) { this.old = false; this.kept = true; } else if (MODEL377.was && await Files377.has(...this.keys(true))) this.old = this.kept = true; else this.old = false; this.paint(); },
  can(){ return !!(MODEL377.net && MODEL377.books) && Files377.can() && typeof Worker === "function" && typeof WebAssembly === "object"; },
  bare(v){ return v.words.map(x => String(x && x.w || "").normalize("NFC").replace(/[ً-ْٰـ]/g, "")); },
  async open(){ if (this.w || this.st === "get" || this.st === "prep") return; const C = this.ctl = new AbortController(); this.st = "get"; this.got = 0; this.paint();
    try { const at = {}, on = k => n => { at[k] = n; const g = Object.values(at).reduce((a, b) => a + b, 0); if (g - this.got > 2e5) { this.got = g; this.paint(); } }, B = {}; for (const k of this.keys()) B[k.replace("was.", "")] = await Files377.get(k, on(k), C.signal);
      this.st = "prep"; this.paint(); await Kutub377.take(B.books); await new Promise((ok, no) => { const w = this.w = new Worker(Files377.at(this.keys()[4])[0], { type: "module" }); w.onerror = e => no(new Error(e.message || "worker"));
        w.onmessage = e => { const m = e.data; if (m.k === "ready") { this.ms = m.ms; ok(); } else if (m.k === "read") { this.memo.set(m.id, m); if (this.memo.size > 60) this.memo.delete(this.memo.keys().next().value); this.busy = null; this.paint(); } else if (m.id) { this.busy = null; this.memo.set(m.id, { f: [], why: m.why }); this.paint(); } else no(new Error(m.why)); };
        w.postMessage({ k: "open", net: B.net, rt: B.rt }, [B.net, B.rt]); });
      this.st = "on"; }
    catch (e) { this.close(); this.st = C.signal.aborted ? "off" : "bad"; this.why = String(e && e.message || e); }
    this.ctl = null; this.kept = undefined; this.paint(); },
  close(){ if (this.w) this.w.terminate(); this.w = null; this.busy = null; this.st = "off"; },
  // the readings the page itself has for each open word, its own first: the model chooses among them when its own is close (CLOSE nats: sinav.py)
  offers(v){ return v.words.map(x => x && x.tier === "open" ? [x.out || x.w, ...(x.alts || [])].map(String) : null); }, CLOSE: 3.5,
  send(id, m){ if (this.memo.has(id)) return this.memo.get(id); if (this.busy !== id) { this.busy = id; this.w.postMessage(Object.assign({ k: "read", id }, m())); clearTimeout(this.idle); this.idle = setTimeout(() => { this.close(); this.paint(); }, 6e5); } return null; },
  ask(v){ const W = this.bare(v), O = this.offers(v); return this.send(W.join(" ") + "|" + O.map(x => x ? x.join() : "").join("|"), () => ({ words: W, offers: O, t: this.CLOSE, counts: Kutub377.counts(W, O), raw: this.raw })); },
  // (v491) how sure the model is of a word: p, the lowest of its letters' probabilities. Cut on half of the open sets' sentences and read on the other half (9,770 open words, after the page's offers and the
  // books' counts): from .9 on 96 in 100 are right, from .7 on 85, below that 71. The page's own word would be right 37 times in 100 there, so the model's still stands, but it says that it is not sure.
  CUT: [.9, .7], OF: [96, 85, 71], sure(p){ return p >= this.CUT[0] ? 0 : p >= this.CUT[1] ? 1 : 2; },
  // the words shown: the page's own, and the model's where the page leaves the word open
  // a mark the learner typed is not contradicted: where the model reads the letter another way, the page's word stays
  fits(w, s){ const L = t => Imla377.text(String(t || "").normalize("NFC")).match(/[^\u064B-\u0652\u0670][\u064B-\u0652\u0670]*/g) || [], a = L(w), b = L(s); return a.length === b.length && a.every((x, i) => [...x.slice(1)].every(c => b[i].includes(c))); },
  mix(v, m){ return v.words.map((x, i) => x && x.tier === "open" && m.f[i] && this.fits(x.w, m.s[i]) ? { o: m.f[i], s: Imla377.text(m.s[i]), by: "model", c: this.sure(m.p[i]) } : { o: x ? x.out || x.w : "", by: "page" }); },
  async forget(){ this.close(); try { const c = await Files377.cache(); for (const k of new Set([...this.keys(true), ...this.keys(false)])) await c.delete(Files377.at(k)[0]); } catch (e) {} this.kept = undefined; this.old = false; this.paint(); },
  /* the box of the model in a lab: T = { ask, on } (what the lab says before, and once the model is open). It says the size before anything is fetched. */
  box(el, n, T){ const U = ui(), E = escapeAttr, b = (k, t) => `<button type="button" class="btn" data-hk="${k}">${E(t)}</button>`, del = this.kept ? b("del", U.h377Del.replace("{mb}", this.mb())) : "", no = Files377.saver(); let h = "";
    if (!el.__hk) { el.__hk = true; el.className = "hk377"; el.addEventListener("click", e => { const q = e.target.closest("[data-hk]"); if (!q) return; const k = q.dataset.hk; if (k === "go") this.open(); else if (k === "new") { this.close(); this.old = this.kept = false; this.open(); } else if (k === "x" && this.ctl) this.ctl.abort(); else if (k === "del") this.forget(); }); }
    if (this.kept === undefined) this.look();
    const next = this.old && this.need && !no ? `<p><small>${E(U.h491New.replace("{mb}", this.mb(this.need)))}</small></p>` + b("new", U.h377Load.replace("{mb}", this.mb(this.need))) : "";
    if (this.st === "on") h = T.on + next + del;
    else if (this.st === "get") h = `<p>${E(U.h377Get.replace("{a}", (this.got / 1e6).toFixed(0)).replace("{mb}", this.mb()))}</p><progress max="100" value="${Math.round(100 * this.got / (this.mb() * 1e6))}"></progress>` + b("x", U.o349Cancel);
    else if (this.st === "prep") h = `<p>${E(U.h377Prep)}</p>`;
    else { const mb = this.need ? this.mb(this.need) : this.mb(); h = (this.st === "bad" ? `<p>${E(U.h377Bad)}</p>` : "") + `<p>${E((n ? T.ask : U.h377None).replace("{n}", n))}</p>` + (!n ? "" : !this.kept && no ? `<p>${E(U.h377Saver)}</p>` : `<p><small>${E(this.kept ? U.h377Kept : U.h377Size.replace("{mb}", mb))}</small></p>` + (T.use === false ? "" : b("go", this.kept ? U.h377Use : U.h377Load.replace("{mb}", mb))) + next + del); }
    if (this.st === "get" && el.dataset.st === "get") { el.querySelector("p").textContent = U.h377Get.replace("{a}", (this.got / 1e6).toFixed(0)).replace("{mb}", this.mb()); el.querySelector("progress").value = 100 * this.got / (this.mb() * 1e6); }   /* in place: the button keeps the focus */
    else if (el.__h !== h) { el.innerHTML = el.__h = h; const p = el.querySelector("p"); if (p && this.st !== "off") p.setAttribute("role", "status"); }
    el.dataset.st = this.st; },
  paint(){ try { Office491.paint(); } catch (e) {} try { Cumle494.paint(); } catch (e) {} const out = document.getElementById("dabtOut"), v = out && out.__v; if (!out || !v || conjState.dabtMode !== "full" || !out.querySelector(".dabt-line") || !this.can()) return; const U = ui(), E = escapeAttr, n = v.words.filter(x => x && x.tier === "open").length;
    let el = document.getElementById("hk377"); if (!el) { el = document.createElement("div"); el.id = "hk377"; const at = out.querySelector(".dabt-legend"); if (at) at.before(el); else out.appendChild(el); }
    const m = this.st === "on" && n ? this.ask(v) : null, M = m && !m.why ? this.mix(v, m) : null, C = [0, 0, 0]; if (M) for (const y of M) if (y.by === "model") C[y.c]++;
    this.box(el, n, { ask: U.h377Ask, on: !n ? `<p>${E(U.h377None)}</p>` : !m ? `<p>${E(U.h377Read)}</p>` : m.why ? `<p>${E(U.h377Bad)}</p>`
      : `<p><b>${E(U.h377Done.replace("{n}", C[0] + C[1] + C[2]))}</b> ${E(U.h377Note)}</p><p class="hk491l">${C.map((c, k) => c ? `<span class="hk-${"sdn"[k]}">${E(U.h491Sure[k])}: ${c}</span>` : "").join("")}</p>` });
    if (!M) return; const pick = conjState.dabtPick; out.querySelectorAll(".dabt-w").forEach(b => { const y = M[+b.dataset.i]; if (!y || y.by !== "model") return; const t = U.h377Word + ": " + U.h491Sure[y.c]; b.classList.add("hk377w", "hk-" + "sdn"[y.c]); b.firstChild.nodeValue = y.s; b.title = t; b.setAttribute("aria-label", y.s + " — " + t);
      if (y.c === 2 && !b.querySelector(".hk-q")) b.insertAdjacentHTML("beforeend", `<span class="hk-q" aria-hidden="true">${"؟"}</span>`); });
    const d = out.querySelector(".dabt-detail .dd-w"), y = M[pick]; if (!d || !y || y.by !== "model" || d.nextElementSibling?.classList.contains("hk377d")) return; const own = v.words[pick], o = Imla377.out(own);
    d.insertAdjacentHTML("afterend", `<div class="hk377d">${E(U.h377Word)}: <span lang="ar" dir="rtl">${E(y.s)}</span> <b>${E(U.h491Sure[y.c])}</b><small>${E(U.h491Of.replace("{n}", this.OF[y.c]))}${y.c === 2 && o ? ` ${E(U.h491Own)} <span lang="ar" dir="rtl">${E(o)}</span>` : ""}</small></div>`); },
};
Object.assign(L.en, { h377Ask: "{n} words here are still open. A small language model can suggest their vowels. It works on this device; your text is not sent anywhere.", h377Size: "One download of {mb} MB; it stays on this device and then works offline.", h377Load: "Download the model — {mb} MB", h377Kept: "The model is already on this device.", h377Use: "Suggest with the model",
  h377Saver: "Data-saver is on, so the model is not downloaded.", h377Get: "Downloading the model… {a} of {mb} MB", h377Prep: "Preparing the model…", h377Read: "The model is reading the sentence…", h377Done: "The model suggests the vowels of {n} open words.", h377Note: "They are underlined: a suggestion, not a ruling. The line shows how sure the model is. The rules' own words are unchanged.",
  h377None: "No word here is open: the model is not needed.", h377Bad: "The model could not be started here. The page works without it.", h377Del: "Remove the model ({mb} MB)", h377Word: "the model's suggestion",
  h491Sure: ["sure", "fairly sure", "not sure"], h491Of: "In our test, about {n} of 100 such words were right.", h491Own: "The page's own guess:", h491New: "This device has the earlier model. The new one also reads a word's office in the sentence lab: {mb} MB to download; the earlier one is then removed." });
Object.assign(L.tr, { h377Ask: "Burada {n} kelime hâlâ açık. Küçük bir dil modeli harekelerini önerebilir. Model bu cihazda çalışır; yazdığınız metin hiçbir yere gönderilmez.", h377Size: "Bir kez {mb} MB indirilir; bu cihazda kalır, sonra internetsiz çalışır.", h377Load: "Modeli indir — {mb} MB", h377Kept: "Model bu cihazda hazır.", h377Use: "Modelle öner",
  h377Saver: "Veri tasarrufu açık, bu yüzden model indirilmez.", h377Get: "Model indiriliyor… {a} / {mb} MB", h377Prep: "Model hazırlanıyor…", h377Read: "Model cümleyi okuyor…", h377Done: "Model, {n} açık kelimenin harekelerini öneriyor.", h377Note: "Altı çizili kelimeler öneridir, hüküm değildir. Çizgi, modelin ne kadar emin olduğunu gösterir. Kaidelerin kendi kelimeleri değişmedi.",
  h377None: "Burada açık kelime yok: modele gerek kalmadı.", h377Bad: "Model burada başlatılamadı. Sayfa onsuz da çalışır.", h377Del: "Modeli sil ({mb} MB)", h377Word: "modelin önerisi",
  h491Sure: ["emin", "oldukça emin", "emin değil"], h491Of: "Denememizde böyle 100 kelimeden yaklaşık {n} tanesi doğruydu.", h491Own: "Sayfanın kendi tahmini:", h491New: "Bu cihazda önceki model var. Yenisi, cümle laboratuvarında kelimenin görevini de okur: {mb} MB indirilir, önceki o zaman silinir." });
{ const D377 = renderDabtOut; renderDabtOut = function () { D377.apply(this, arguments); try { Harekele377.paint(); } catch (e) {} }; }
/* THE WORD'S OFFICE FROM THE SAME MODEL (v491). In the sentence lab, once the learner has opened the model: a word whose office the rules leave open may get ONE more offer,
   under the engine's own answer and named as the model's. Only at .9 or more (the head's own temperature), only an office the card does not offer yet, never one of the three bare classes.
   Certain and likely words are not touched, the cards' text is the engines' alone, and a verse or a ḥadīth that is recognised gets nothing. What taught the office head: research/ft-model/role-rights-v491.txt. */
const Office491 = {
  MIN: .9, NOT: /^(?:noun|verb|particle)$/, at: null,
  kin(r){ return /^khabar/.test(r || "") ? "khabar" : r; },   // the khabar of kāna or inna is a khabar: no second office
  // where the learner wrote the vowels, the case they show (CaseEngine) is not contradicted: the model reads bare words and cannot see it
  CASE: { mubtada: "raf", khabar: "raf", fail: "raf", naib: "raf", ismKana: "raf", khabarInna: "raf", maful: "nasb", mutlaq: "nasb", lah: "nasb", maah: "nasb", zarf: "nasb", khabarKana: "nasb", ismInna: "nasb", hal: "nasb", tamyiz: "nasb", mudafIlayh: "jarr", majrur: "jarr" },
  fits(role, c){ const k = this.CASE[role]; return !k || !/^(raf|nasb|jarr)$/.test(c || "") || c === k; },
  written(a, i){ if (!a.r) return null; try { return (CaseEngine.claim(a.r, i) || {}).k || null; } catch (e) { return null; } },
  offer(y, r, c){ if (!y || y.tier !== "open" || !r || !(r[1] >= this.MIN) || this.NOT.test(r[0]) || !Yaqin369.ROLE_LBL[r[0]] || !this.fits(r[0], c)) return null; if (this.kin(r[0]) === this.kin(y.role)) return { role: r[0], same: true };
    return y.alts.some(a => this.kin(a.role) === this.kin(r[0])) ? null : { role: r[0], same: false }; },
  // the received text: its marks and the words that bring it in, the pieces the rhetoric lab holds, and every sentence of the shelf that carries a verse or belongs to a ḥadīth
  b(t){ return Joy376.bare(t).replace(/[أإآ]/g, "ا").replace(/ى/g, "ي").replace(/[^\u0621-\u064A ]/g, " ").replace(/\s+/g, " ").trim(); }, _q: null,
  known(){ if (!this._q) for (const x of this.walk()) {} return this._q || []; },
  // (v494-CUM) the walk over the shelf, a story at a time for a caller that must leave the page free
  *walk(){ const V = Verse379.data(), Q = []; if (!V) return; for (const st of STORIES) { yield; const all = /quran|hadith|deeds-are|tafsir/i.test(st.id); for (const ch of st.chapters || []) { const x = all ? null : Verse379.ids(st, ch); if (all || (x && x.size)) for (const s of ch.sentences || []) if (all || x.has(s.id)) Q.push(" " + this.b(s.tokens.map(t => t.s.full).join(" ")) + " "); } }
    for (const r of IqtibasEngine.RECEIVED) if (/quran|hadith/.test(r.sub || "")) Q.push(" " + this.b(r.text) + " "); this._q = Q; },
  quiet(t){ if (Joy376.sacred(t) || /[\u06D6-\u06ED]/.test(t)) return true; const x = " " + this.b(t) + " "; if (x.trim().split(" ").length < 3) return this.known().includes(x); return this.known().some(q => q.includes(x) || (x.includes(q) && q.trim().split(" ").length > 2)); },
  paint(){ const out = document.getElementById("jumlaOut"), a = this.at, H = Harekele377; if (!out || !a || a.s !== conjState.jumla || !H.can()) return; const L = [...out.querySelectorAll("li[data-yq]")], sum = out.querySelector(".yq-sum"); if (!sum || L.length !== a.y.filter(Boolean).length) return;
    const n = a.y.filter(y => y && y.tier === "open").length; if (!n) { try { Tanik494.alone(out, a, L, sum); } catch (e) {} return; } if (a.q === undefined) { if (!BODY341.ready()) { BODY341.wait(() => this.paint(), undefined, "office491"); return; } a.q = this.quiet(a.s); } if (a.q) return;
    const U = ui(), E = escapeAttr, tr = state.uiLang === "tr" ? 2 : 1; let el = document.getElementById("of491"); if (!el) { el = document.createElement("div"); el.id = "of491"; sum.after(el); }
    const m = H.st === "on" && !H.old ? H.send("o|" + a.w.join(" "), () => ({ words: a.w })) : null; let k = 0; const O = m && m.r ? a.y.map((y, i) => this.offer(y, m.r[i], this.written(a, i))) : []; for (const o of O) if (o && !o.same) k++;
    H.box(el, n, { ask: H.old && Files377.saver() ? U.o491Old : U.o491Ask, use: !H.old, on: H.old ? (Files377.saver() ? `<p>${E(U.o491Old)}</p>` : "") : !m ? `<p>${E(U.h377Read)}</p>` : !m.r ? `<p>${E(U.h377Bad)}</p>` : `<p><b>${E((k ? U.o491Done : U.o491None).replace("{n}", k))}</b> ${E(k ? U.o491Note : "")}</p>` });
    try { Tanik494.paint(out, a, m, L, sum); } catch (e) {}   // (v494-CUM) two witnesses
    let j = 0; a.y.forEach((y, i) => { if (!y) return; const li = L[j++], o = O[i]; if (!o || li.querySelector(".yq-m491,.yq-m494")) return; const R = Yaqin369.ROLE_LBL[o.role], at = li.querySelector(".yq-alts");
      if (o.same) { if (at) at.insertAdjacentHTML("beforeend", `<div class="yq-m491">${E(U.o491Same)}</div>`); return; }
      (at || li.querySelector(".murib-x")).insertAdjacentHTML("afterend", `<p class="yq-m491"><span lang="ar" dir="rtl">${E(R[0])}</span> ${E(U.o491May.replace("{r}", R[tr]))}</p>`); }); },
};
Object.assign(L.en, { o491Ask: "The office of {n} words here is still open. A small language model can add one more offer where it is sure. It works on this device; your text is not sent anywhere.", o491Old: "The model on this device reads vowels only. The new one also reads a word's office.",
  o491Done: "The model adds an office to {n} open words.", o491Note: "In our test, about 9 of 10 such offers were right. The engine's own answers are unchanged.", o491None: "The model has no office to add here.", o491May: "may be {r} (language model)", o491Same: "The language model names the same office." });
Object.assign(L.tr, { o491Ask: "Burada {n} kelimenin görevi hâlâ açık. Küçük bir dil modeli, emin olduğu yerde bir görev daha önerebilir. Model bu cihazda çalışır; yazdığınız metin hiçbir yere gönderilmez.", o491Old: "Bu cihazdaki model yalnız harekeleri okur. Yenisi kelimenin görevini de okur.",
  o491Done: "Model, {n} açık kelimeye bir görev daha önerdi.", o491Note: "Denememizde böyle 10 öneriden yaklaşık 9'u doğruydu. Motorun kendi cevapları değişmedi.", o491None: "Modelin burada ekleyeceği bir görev yok.", o491May: "{r} olabilir (dil modeli)", o491Same: "Dil modeli de aynı görevi söylüyor." });
{ const J491 = renderJumlaOut; renderJumlaOut = Object.assign(function () { J491.apply(this, arguments); try { Office491.paint(); } catch (e) {} }, { inner365: J491.inner365 || J491 }); }
