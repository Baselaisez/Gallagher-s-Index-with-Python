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

  const API = { loadVocab, wordpiece, charMap, Pieces, feeds, softmax, argmax, readRow };
  if (typeof module !== 'undefined' && module.exports) module.exports = API; else root.FtWeb = API;
})(typeof self !== 'undefined' ? self : this);
