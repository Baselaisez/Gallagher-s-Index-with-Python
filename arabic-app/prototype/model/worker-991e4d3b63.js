import * as ort from "./ort-559822fa5b.js";
// tools/ml/web/ft_web.js — (v372-FT) the model's input in JavaScript, EXACTLY as tools/ml/ft_train.py builds it in Python (Pieces:
// BERT WordPiece on each bare word, at most MAXP pieces a word; the letter → piece map of the diacritic head; windows of whole words
// that overlap by a third; each word read from the window where it stands deepest), and the reading of an onnxruntime(-web) session.
// No dependency: the page (index.html) and Node (tools/ml/tests, web_trial.js) load the same file.
(function (root) {
  'use strict';

  function loadVocab(text) {   // vocab.txt: one piece a line, its id = the line number
    const v = new Map(); const L = text.split('\n');
    for (let i = 0; i < L.length; i++) { const t = L[i].replace(/\r$/, ''); if (t.length && !v.has(t)) v.set(t, i); }
    return v;
  }

  function wordpiece(word, vocab, unk, maxChars) {   // ft_train.wordpiece
    unk = unk || '[UNK]'; maxChars = maxChars || 100;
    const ch = Array.from(word);
    if (ch.length > maxChars) return [unk];
    const out = []; let a = 0;
    while (a < ch.length) {
      let b = ch.length, cur = null;
      while (a < b) { const s = (a === 0 ? '' : '##') + ch.slice(a, b).join(''); if (vocab.has(s)) { cur = s; break; } b--; }
      if (cur === null) return [unk];
      out.push(cur); a = b;
    }
    return out;
  }

  function charMap(pieces, w, unk) {   // ft_train.char_map
    unk = unk || '[UNK]';
    const txt = pieces.map(p => p.startsWith('##') ? p.slice(2) : p); const W = Array.from(w);
    if (!txt.length || (pieces.length === 1 && pieces[0] === unk) || !w.startsWith(txt.join(''))) return W.map(() => 0);
    const m = []; txt.forEach((t, k) => { for (let i = 0; i < Array.from(t).length; i++) m.push(k); });
    while (m.length < W.length) m.push(txt.length - 1);
    return m;
  }

  class Pieces {
    constructor(vocab, meta) {
      this.vocab = vocab; this.meta = meta; this.max = meta.max_len - 2; this.cache = new Map();
      this.charId = new Map(); Array.from(meta.chars).forEach((c, i) => this.charId.set(c, i + 2));
    }
    word(w) {
      let v = this.cache.get(w);
      if (!v) {
        const ps = wordpiece(w, this.vocab).slice(0, this.meta.maxp);
        let ids = ps.map(p => this.vocab.has(p) ? this.vocab.get(p) : this.meta.unk); if (!ids.length) ids = [this.meta.unk];
        const W = Array.from(w);
        v = [ids, charMap(ps, w).slice(0, this.meta.maxc), W.slice(0, this.meta.maxc).map(c => this.charId.get(c) || 1)]; this.cache.set(w, v);
      }
      return v;
    }
    windows(words) {
      const L = words.map(w => this.word(w)[0].length), n = words.length, out = []; let a = 0;
      while (a < n) {
        let b = a, s = 0;
        while (b < n && s + L[b] <= this.max) { s += L[b]; b++; }
        if (b === a) b = a + 1;
        out.push([a, b]);
        if (b >= n) break;
        a = Math.max(a + 1, b - Math.max(1, Math.floor((b - a) / 3)));
      }
      return out;
    }
    ownerWindow(spans, n) {
      const best = new Array(n).fill(0), depth = new Array(n).fill(-1);
      spans.forEach(([a, b], k) => { for (let i = a; i < b; i++) { const d = Math.min(a > 0 ? i - a : 1e6, b < n ? b - 1 - i : 1e6); if (d > depth[i]) { depth[i] = d; best[i] = k; } } });
      return best;
    }
    encode(words) {
      const ids = [this.meta.cls], first = [], last = [], chars = [], ctok = [];
      for (const w of words) { const [p, cmap, cid] = this.word(w); first.push(ids.length); ctok.push(cmap.map(k => ids.length + k)); chars.push(cid); ids.push(...p); last.push(ids.length - 1); }
      ids.push(this.meta.sep);
      return { ids, first, last, chars, ctok };
    }
    samples(words) {   // the windows of one row (ft_train.make_samples, train=False)
      const spans = this.windows(words), own = this.ownerWindow(spans, words.length);
      return spans.map(([a, b], k) => Object.assign(this.encode(words.slice(a, b)), { span: [a, b], take: words.slice(a, b).map((_, i) => own[a + i] === k) }));
    }
  }

  function feeds(ort, s, withChars) {   // ft_export.feeds: one window, batch of 1
    const big = a => BigInt64Array.from(a.map(x => BigInt(x)));
    const T = s.ids.length, W = s.first.length, C = Math.max(1, ...s.chars.map(c => c.length));
    const f = { input_ids: new ort.Tensor('int64', big(s.ids), [1, T]), attention_mask: new ort.Tensor('int64', big(s.ids.map(() => 1)), [1, T]),
      first: new ort.Tensor('int64', big(s.first), [1, W]), last: new ort.Tensor('int64', big(s.last), [1, W]) };
    if (withChars) {
      const ch = new Array(W * C).fill(0), ct = new Array(W * C).fill(0);
      s.chars.forEach((c, j) => c.forEach((x, k) => { ch[j * C + k] = x; ct[j * C + k] = s.ctok[j][k]; }));
      f.chars = new ort.Tensor('int64', big(ch), [1, W, C]); f.ctok = new ort.Tensor('int64', big(ct), [1, W, C]);
    }
    return f;
  }

  function softmax(v) { let m = -Infinity; for (const x of v) if (x > m) m = x; const e = v.map(x => Math.exp(x - m)); const s = e.reduce((a, b) => a + b, 0); return e.map(x => x / s); }
  function argmax(v) { let k = 0; for (let i = 1; i < v.length; i++) if (v[i] > v[k]) k = i; return k; }

  async function readRow(session, ort, P, words, meta) {   // ft_export.ort_rows for one row → {head: per word: probabilities (diac: per letter)}
    const tasks = meta.tasks, withChars = tasks.includes('diac'), out = {}; tasks.forEach(h => out[h] = new Array(words.length).fill(null));
    const S = P.samples(words);
    for (const s of S) {
      const o = await session.run(feeds(ort, s, withChars));
      for (const h of tasks) {
        const t = o[h], d = t.dims, data = t.data;
        s.take.forEach((tk, j) => {
          if (!tk) return;
          if (h === 'diac') { const C = d[2], K = d[3], n = s.chars[j].length, L = [];
            for (let c = 0; c < n; c++) { const off = (j * C + c) * K; L.push(softmax(Array.from(data.slice(off, off + K)))); } out[h][s.span[0] + j] = L; }
          else { const K = d[2], off = j * K; out[h][s.span[0] + j] = softmax(Array.from(data.slice(off, off + K))); }
        });
      }
    }
    return { probs: out, samples: S };
  }

  // (v377-ML) the vowels of the words: tools/ml/sinav.py model_forms, letter for letter — each letter's probabilities scaled by the head's temperature
  // (ft_calib.scale), summed in key space (ft_final_test.DKEY: a sukūn is no mark, a dagger alif a fatḥa), the first of the highest taken, its mark
  // set after the bare letter. p = the lowest of the letters' probabilities, 0 when a letter had none (a word of more than maxc letters).
  const MARK = { '-': '', a: '\u064E', u: '\u064F', i: '\u0650', o: '\u0652', an: '\u064B', un: '\u064C', in: '\u064D', e: '\u0670', ae: '\u064E\u0670' }, KEY = { o: '-', e: 'a', ae: 'a', Sae: 'Sa' };
  // «the page's list» (sinav.py listed, step for step): offers[i] = the readings the page itself has for an open word, its own first. The stem among them
  // that the model likes best is taken when it lies within t nats of the model's free one; the last letter's mark stays the model's. t was chosen on other sets than it was judged on.
  const SGN = { '\u064E': 'a', '\u064F': 'u', '\u0650': 'i', '\u064B': 'an', '\u064C': 'un', '\u064D': 'in', '\u0652': 'o', '\u0670': 'e' };
  function stem(v) { const L = [], C = []; for (const ch of v.normalize('NFC')) { if (ch >= '\u0621' && ch <= '\u064A' && ch !== '\u0640') { L.push(ch); C.push(['', '']); } else if (!C.length) continue; else if (ch === '\u0651') C[C.length - 1][0] = 'S'; else if (SGN[ch] && !(SGN[ch] === 'e' && C[C.length - 1][1])) C[C.length - 1][1] = SGN[ch]; }
    const c = C.map(([s, m]) => (s + m) || '-').map(x => KEY[x] || x).map(x => x === 'Se' ? 'Sa' : x), n = c.length; return { w: L.join(''), c: c.slice(0, n > 2 && /[\u0627\u0649]/.test(L[n - 1]) && c[n - 1] === '-' && /^S?an$/.test(c[n - 2]) ? -2 : -1) }; }
  // «the books' count» (sinav.py counted, step for step): E = [[frame, times in this slot, times anywhere], …] of the bare word (the page's Shahid378.ask). It chooses the inside of
  // the word only: the last letter's mark, the fatḥatān before a closing alif and the vowel before an attached pronoun stay as they are.
  const FRAME = { '-': '-', a: 'a', u: 'u', i: 'i', '=': 'S', A: 'Sa', U: 'Su', I: 'Si' }, PRON = /(?:هما|كما|هم|هن|كم|كن|ها|نا|ه|ك)$/, WEIGHT = 2, SLOTW = 10;
  function counted(W, S, K, free, E, labels) {
    const n = W.length, m = n > 3 ? PRON.exec(W.join('')) : null, tan = n > 2 && 'اى'.includes(W[n - 1]) && /^S?an$/.test(labels[K[n - 2]]), pos = W.map((_, j) => j).filter(j => j !== n - 1 && !(m && j === m.index - 1) && !(tan && j === n - 2));
    const inside = k => pos.map(j => k[j]), lp = s => s.reduce((a, x, i) => a + Math.log(Math.max(S[pos[i]][x], 1e-9)), 0), H = new Map(); let N = 0, NS = 0;
    for (const [f, a, b] of E) { const c = Array.from(f); if (c.length !== n || !c.every(x => x in FRAME)) continue; const s = inside(c.map(x => labels.indexOf(FRAME[x]))), k = s.join(), h = H.get(k) || { s, a: 0, b: 0 }; h.a += a; h.b += b; H.set(k, h); N += b; NS += a; }
    if (!H.size) return K;
    const a = inside(K), ka = a.join(), at = h => WEIGHT * Math.log(((h ? h.a : 0) + SLOTW * ((h ? h.b : 0) + .5) / (N + 1)) / (NS + SLOTW)); let best = a, top = Math.max(lp(a), lp(inside(free))) + at(H.get(ka));
    for (const [k, h] of H) if (k !== ka) { const v = lp(h.s) + at(h); if (v > top) { top = v; best = h.s; } }
    const R = K.slice(); pos.forEach((j, i) => { R[j] = best[i]; }); return R; }
  function forms(words, diac, labels, T, offers, t, counts) {
    const to = labels.map(c => labels.indexOf(KEY[c] || c)), mk = labels.map(c => c[0] === 'S' ? '\u0651' + MARK[c.slice(1) || '-'] : MARK[c]);
    return words.map((w, i) => { const L = diac[i], W = Array.from(w), S = [], K = []; let lo = 1;
      W.forEach((ch, j) => { const q = L && L[j]; if (!q) { lo = 0; K.push(-1); return; } const g = q.map(x => Math.log(Math.max(x, 1e-6)) / T), m = Math.max(...g), r = g.map(x => Math.exp(x - m)), z = r.reduce((a, b) => a + b, 0), s = labels.map(() => 0); r.forEach((x, k) => { s[to[k]] += x / z; });
        const k = argmax(s); lo = Math.min(lo, s[k]); K.push(k); S.push(s); }); const free = K.slice();
      if (offers && offers[i] && W.length > 1 && S.length === W.length) { const lp = c => c.reduce((a, k, j) => a + Math.log(Math.max(S[j][k], 1e-9)), 0); let best = null, top = -Infinity;
        for (const v of offers[i]) { if (!/[\u064B-\u0652\u0670]/.test(v)) continue; const { w: b, c } = stem(v), k = c.map(x => labels.indexOf(x)); if (b !== w || k.includes(-1)) continue; const x = lp(k); if (x > top) { top = x; best = k; } }
        if (best && lp(K.slice(0, best.length)) - top <= t) best.forEach((k, j) => { K[j] = k; }); }
      if (counts && counts[i] && W.length > 1 && S.length === W.length) counted(W, S, K.slice(), free, counts[i], labels).forEach((k, j) => { K[j] = k; });
      return { f: W.map((ch, j) => ch + (K[j] < 0 ? '' : mk[K[j]])).join('').normalize('NFC'), p: lo }; });
  }

  // (v491) the likeliest class of a head's word and its probability scaled by the head's temperature (ft_calib.scale); null when the word had none
  function best(q, labels, T) { if (!q) return null; const g = q.map(x => Math.log(Math.max(x, 1e-6)) / T), m = Math.max(...g), r = g.map(x => Math.exp(x - m)), k = argmax(r); return [labels[k], r[k] / r.reduce((a, b) => a + b, 0)]; }

  // as a reader writes it: the head has one class for «sukūn» and «no mark», so the sukūn is written back (tashkil_silver.dress, letter for letter)
  function dress(v) { const L = []; for (const ch of v.normalize('NFC')) if (/[\u064B-\u0652\u0670]/.test(ch) && L.length) L[L.length - 1][1] += ch; else L.push([ch, '']);
    const n = L.length, out = []; L.forEach(([c, m], i) => { if (!m && i && !'اآٱىإة'.includes(c)) { const pm = L[i - 1][1], nx = L[i + 1]; if (nx && nx[0] === 'ى' && !nx[1]) { out.push(c); return; }
        const long = (c === 'و' && pm.includes('\u064F')) || (c === 'ي' && pm.includes('\u0650')) || (c === 'و' && i + 1 === n && /[\u064B-\u064D]/.test(pm));
        if (!long && !(nx && nx[0] === 'ا' && !nx[1] && !(c === 'و' && i + 2 === n)) && !(c === 'ل' && 'اٱل'.includes(L[i - 1][0]) && nx && nx[1].includes('\u0651'))) m = '\u0652'; }
      out.push(c + m); }); return out.join('').normalize('NFC'); }

  const API = { loadVocab, wordpiece, charMap, Pieces, feeds, softmax, argmax, readRow, best, forms, counted, stem, dress };
  if (typeof module !== 'undefined' && module.exports) module.exports = API; else root.FtWeb = API;
})(typeof self !== 'undefined' ? self : this);
const FtWeb = self.FtWeb;
/* (v377-ML) the vowelling model on the learner's own device, off the page's main thread. The page (Harekele377 in reader.html) fetches and keeps the
   files and hands their bytes over; nothing is fetched here but the runtime's own module, and nothing leaves the device.
   in:  { k: "open", net, rt }  → { k: "ready", ms } · { k: "read", id, words: [bare words], offers: [the page's own readings of an open word, or null], t, counts: [the books' counts of an open word, or null] }
   → { k: "read", id, f: [forms], s: [the same with their sukūns, to be shown], p: [lowest letter's probability], r: [[the word's likeliest office, its probability] …] or null when the net has no such head, ms }  (raw: true adds d, the letters' probabilities, for harekele_equal.py)
   any fault → { k: "fail", id?, why } */
let W377 = null;
const unzip377 = async b => new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream("gzip"))).arrayBuffer());
async function open377(m) {
  const t0 = performance.now(), rt = await unzip377(m.rt); m.rt = null; let u = await unzip377(m.net); m.net = null;
  if (String.fromCharCode(...u.subarray(0, 4)) !== "Q377") throw new Error("not the model"); const n = new DataView(u.buffer).getUint32(4, true), h = JSON.parse(new TextDecoder().decode(u.subarray(8, 8 + n))), a = 8 + n, b = a + h.vocab;
  if (u.length !== b + h.onnx) throw new Error("not whole");
  ort.env.wasm.numThreads = 1; ort.env.wasm.wasmBinary = rt; ort.env.logLevel = "error";
  const P = new FtWeb.Pieces(FtWeb.loadVocab(new TextDecoder().decode(u.subarray(a, b))), h.meta), s = await ort.InferenceSession.create(u.subarray(b), { executionProviders: ["wasm"], graphOptimizationLevel: "all" });
  ort.env.wasm.wasmBinary = undefined; u = null; W377 = { P, s, meta: h.meta }; return Math.round(performance.now() - t0); }
let line377 = Promise.resolve();   // one at a time, in the order asked
onmessage = e => { const m = e.data; line377 = line377.then(async () => { try {
  if (m.k === "open") postMessage({ k: "ready", ms: await open377(m) });
  else if (m.k === "read" && m.words) { const t0 = performance.now(), { probs } = await FtWeb.readRow(W377.s, ort, W377.P, m.words, W377.meta), r = FtWeb.forms(m.words, probs.diac, W377.meta.labels.diac, W377.meta.calibration_T.diac, m.offers, m.t, m.counts);
    postMessage({ k: "read", id: m.id, f: r.map(x => x.f), s: r.map(x => FtWeb.dress(x.f).replace(/^\u0628(?=\u0646)/, '\u0628\u0652')), p: r.map(x => x.p), r: probs.role ? probs.role.map(q => FtWeb.best(q, W377.meta.labels.role, W377.meta.calibration_T.role)) : null, ms: Math.round(performance.now() - t0), d: m.raw ? probs.diac : undefined }); }
} catch (x) { postMessage({ k: "fail", id: m.id, why: String(x && x.message || x) }); } }); };
