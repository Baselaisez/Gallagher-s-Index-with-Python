/* (v377-ML) THE LATE FILES OF THE MODELS (tools/ml/web/pack_web.py writes this list; --check proves it). They belong to the hosted copy only: the
   one-file reader, the APK and the test suite never ask for one. Each is named by its content and kept by the page in the cache «qissa-model»,
   which no update empties; a file of an older name goes when its successor is in. */
const MODEL377 = {};
const Files377 = {
  can(){ return Late374.on && /^https?:$/.test(location.protocol) && typeof DecompressionStream === "function"; },
  saver(){ const c = navigator.connection; return !!(c && (c.saveData || /(^|-)[23]g$/.test(c.effectiveType || ""))); },
  async cache(){ try { return window.caches ? await caches.open("qissa-model") : null; } catch (e) { return null; } },
  async has(...ks){ const c = await this.cache(); if (!c) return false; for (const k of ks) if (!(await c.match(MODEL377[k][0]).catch(() => null))) return false; return true; },
  // the bytes of one file: from the device, else from the site (told as they come), and then kept
  async get(k, on, signal){ const [n, size] = MODEL377[k], c = await this.cache(), hit = c && await c.match(n).catch(() => null); if (hit) { const b = await hit.arrayBuffer(); if (b.byteLength === size) { if (on) on(size); return b; } }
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
  mb(){ return (this.KEYS.reduce((a, k) => a + MODEL377[k][1], 0) / 1e6).toFixed(0); },
  can(){ return !!(MODEL377.net && MODEL377.books) && Files377.can() && typeof Worker === "function" && typeof WebAssembly === "object"; },
  bare(v){ return v.words.map(x => String(x && x.w || "").normalize("NFC").replace(/[ً-ْٰـ]/g, "")); },
  async open(){ if (this.w || this.st === "get" || this.st === "prep") return; const C = this.ctl = new AbortController(); this.st = "get"; this.got = 0; this.paint();
    try { const at = {}, on = k => n => { at[k] = n; const g = Object.values(at).reduce((a, b) => a + b, 0); if (g - this.got > 2e5) { this.got = g; this.paint(); } }, B = {}; for (const k of this.KEYS) B[k] = await Files377.get(k, on(k), C.signal);
      this.st = "prep"; this.paint(); await Kutub377.take(B.books); await new Promise((ok, no) => { const w = this.w = new Worker(MODEL377.worker[0], { type: "module" }); w.onerror = e => no(new Error(e.message || "worker"));
        w.onmessage = e => { const m = e.data; if (m.k === "ready") { this.ms = m.ms; ok(); } else if (m.k === "read") { this.memo.set(m.id, m); if (this.memo.size > 60) this.memo.delete(this.memo.keys().next().value); this.busy = null; this.paint(); } else if (m.id) { this.busy = null; this.memo.set(m.id, { f: [], why: m.why }); this.paint(); } else no(new Error(m.why)); };
        w.postMessage({ k: "open", net: B.net, rt: B.rt }, [B.net, B.rt]); });
      this.st = "on"; }
    catch (e) { this.close(); this.st = C.signal.aborted ? "off" : "bad"; this.why = String(e && e.message || e); }
    this.ctl = null; this.kept = undefined; this.paint(); },
  close(){ if (this.w) this.w.terminate(); this.w = null; this.busy = null; this.st = "off"; },
  // the readings the page itself has for each open word, its own first: the model chooses among them when its own is close (CLOSE nats: sinav.py)
  offers(v){ return v.words.map(x => x && x.tier === "open" ? [x.out || x.w, ...(x.alts || [])].map(String) : null); }, CLOSE: 3.5,
  ask(v){ const W = this.bare(v), O = this.offers(v), id = W.join(" ") + "|" + O.map(x => x ? x.join() : "").join("|"); if (this.memo.has(id)) return this.memo.get(id); if (this.busy !== id) { this.busy = id; this.w.postMessage({ k: "read", id, words: W, offers: O, t: this.CLOSE, counts: Kutub377.counts(W, O), raw: this.raw }); clearTimeout(this.idle); this.idle = setTimeout(() => { this.close(); this.paint(); }, 6e5); } return null; },
  // the words shown: the page's own, and the model's where the page leaves the word open
  // a mark the learner typed is not contradicted: where the model reads the letter another way, the page's word stays
  fits(w, s){ const L = t => Imla377.text(String(t || "").normalize("NFC")).match(/[^\u064B-\u0652\u0670][\u064B-\u0652\u0670]*/g) || [], a = L(w), b = L(s); return a.length === b.length && a.every((x, i) => [...x.slice(1)].every(c => b[i].includes(c))); },
  mix(v, m){ return v.words.map((x, i) => x && x.tier === "open" && m.f[i] && this.fits(x.w, m.s[i]) ? { o: m.f[i], s: Imla377.text(m.s[i]), by: "model" } : { o: x ? x.out || x.w : "", by: "page" }); },
  async forget(){ this.close(); try { const c = await Files377.cache(); for (const k of this.KEYS) await c.delete(MODEL377[k][0]); } catch (e) {} this.kept = false; this.paint(); },
  paint(){ const out = document.getElementById("dabtOut"), v = out && out.__v; if (!out || !v || conjState.dabtMode !== "full" || !out.querySelector(".dabt-line") || !this.can()) return; const U = ui(), E = escapeAttr, n = v.words.filter(x => x && x.tier === "open").length;
    let el = document.getElementById("hk377"); if (!el) { el = document.createElement("div"); el.id = "hk377"; el.className = "hk377"; const at = out.querySelector(".dabt-legend"); if (at) at.before(el); else out.appendChild(el);
      el.addEventListener("click", e => { const b = e.target.closest("[data-hk]"); if (!b) return; const k = b.dataset.hk; if (k === "go") this.open(); else if (k === "x" && this.ctl) this.ctl.abort(); else if (k === "del") this.forget(); }); }
    if (this.kept === undefined) { this.kept = false; Files377.has(...this.KEYS).then(x => { if (x) { this.kept = true; this.paint(); } }); }
    const b = (k, t) => `<button type="button" class="btn" data-hk="${k}">${E(t)}</button>`, del = this.kept ? b("del", U.h377Del.replace("{mb}", this.mb())) : ""; let h = "", m = null;
    if (this.st === "on") { m = n ? this.ask(v) : null; h = !n ? `<p>${E(U.h377None)}</p>` : !m ? `<p>${E(U.h377Read)}</p>` : m.why ? `<p>${E(U.h377Bad)}</p>` : `<p><b>${E(U.h377Done.replace("{n}", this.mix(v, m).filter(y => y.by === "model").length))}</b> ${E(U.h377Note)}</p>`; h += del; }
    else if (this.st === "get") h = `<p>${E(U.h377Get.replace("{a}", (this.got / 1e6).toFixed(0)).replace("{mb}", this.mb()))}</p><progress max="100" value="${Math.round(100 * this.got / (this.mb() * 1e6))}"></progress>` + b("x", U.o349Cancel);
    else if (this.st === "prep") h = `<p>${E(U.h377Prep)}</p>`;
    else { const no = !this.kept && Files377.saver(); h = (this.st === "bad" ? `<p>${E(U.h377Bad)}</p>` : "") + `<p>${E((n ? U.h377Ask : U.h377None).replace("{n}", n))}</p>` + (!n ? "" : no ? `<p>${E(U.h377Saver)}</p>` : `<p><small>${E(this.kept ? U.h377Kept : U.h377Size.replace("{mb}", this.mb()))}</small></p>` + b("go", this.kept ? U.h377Use : U.h377Load.replace("{mb}", this.mb())) + del); }
    if (this.st === "get" && el.dataset.st === "get") { el.querySelector("p").textContent = U.h377Get.replace("{a}", (this.got / 1e6).toFixed(0)).replace("{mb}", this.mb()); el.querySelector("progress").value = 100 * this.got / (this.mb() * 1e6); }   /* in place: the button keeps the focus */
    else if (el.__h !== h) { el.innerHTML = el.__h = h; const p = el.querySelector("p"); if (p && this.st !== "off") p.setAttribute("role", "status"); }
    el.dataset.st = this.st;
    const M = m && !m.why ? this.mix(v, m) : null; out.querySelectorAll(".dabt-w").forEach(b => { const i = +b.dataset.i, y = M && M[i]; if (y && y.by === "model") { b.classList.add("hk377w"); b.firstChild.nodeValue = y.s; b.title = U.h377Word; b.setAttribute("aria-label", y.s + " — " + U.h377Word); } });
    if (M) { const d = out.querySelector(".dabt-detail .dd-w"), i = conjState.dabtPick; if (d && M[i] && M[i].by === "model" && !d.nextElementSibling?.classList.contains("hk377d")) d.insertAdjacentHTML("afterend", `<div class="hk377d">${E(U.h377Word)}: <span lang="ar" dir="rtl">${E(M[i].s)}</span></div>`); } },
};
Object.assign(L.en, { h377Ask: "{n} words here are still open. A small language model can suggest their vowels. It works on this device; your text is not sent anywhere.", h377Size: "One download of {mb} MB; it stays on this device and then works offline.", h377Load: "Download the model — {mb} MB", h377Kept: "The model is already on this device.", h377Use: "Suggest with the model",
  h377Saver: "Data-saver is on, so the model is not downloaded.", h377Get: "Downloading the model… {a} of {mb} MB", h377Prep: "Preparing the model…", h377Read: "The model is reading the sentence…", h377Done: "The model suggests the vowels of {n} open words.", h377Note: "They are underlined with dots: a suggestion, not a ruling. The rules' own words are unchanged.",
  h377None: "No word here is open: the model is not needed.", h377Bad: "The model could not be started here. The page works without it.", h377Del: "Remove the model ({mb} MB)", h377Word: "the model's suggestion, not certain" });
Object.assign(L.tr, { h377Ask: "Burada {n} kelime hâlâ açık. Küçük bir dil modeli harekelerini önerebilir. Model bu cihazda çalışır; yazdığınız metin hiçbir yere gönderilmez.", h377Size: "Bir kez {mb} MB indirilir; bu cihazda kalır, sonra internetsiz çalışır.", h377Load: "Modeli indir — {mb} MB", h377Kept: "Model bu cihazda hazır.", h377Use: "Modelle öner",
  h377Saver: "Veri tasarrufu açık, bu yüzden model indirilmez.", h377Get: "Model indiriliyor… {a} / {mb} MB", h377Prep: "Model hazırlanıyor…", h377Read: "Model cümleyi okuyor…", h377Done: "Model, {n} açık kelimenin harekelerini öneriyor.", h377Note: "Altı noktalı kelimeler öneridir, hüküm değildir. Kaidelerin kendi kelimeleri değişmedi.",
  h377None: "Burada açık kelime yok: modele gerek kalmadı.", h377Bad: "Model burada başlatılamadı. Sayfa onsuz da çalışır.", h377Del: "Modeli sil ({mb} MB)", h377Word: "modelin önerisi, kesin değil" });
{ const D377 = renderDabtOut; renderDabtOut = function () { D377.apply(this, arguments); try { Harekele377.paint(); } catch (e) {} }; }
