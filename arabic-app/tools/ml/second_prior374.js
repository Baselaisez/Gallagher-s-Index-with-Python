/* A FORM NO WORD OF ARABIC HAS (v374): what a table may not put on the screen, whatever its numbers say. Letters and marks only:
   a vowelless letter may not open a word (but the waṣl alif), two vowelless letters may not meet inside it, a bare opening alif is a waṣl alif
   and is followed by a sukūn or a shadda (or by the article's lām moved before another waṣl alif: الِاسْم), tanwīn closes the word, and a
   sukūn does not sit on a shadda. */
class Lafz374 {
  static fired = [];
  static legal(w){ const L = []; for (const ch of String(w || "").normalize("NFC").replace(/ـ/g, "")) { if (/[ً-ْٰ]/.test(ch)) { if (L.length) L[L.length - 1].m += ch; } else if (/[ء-غف-يٱ]/.test(ch)) L.push({ c: ch, m: "" }); }
    const n = L.length; if (!n || L.every(x => !x.m)) return true; const su = x => x.m.includes("ْ"), sh = x => x.m.includes("ّ"), vo = x => /[ً-ِٰ]/.test(x.m);
    if (su(L[0]) && !/[اٱ]/.test(L[0].c)) { if (!/^[بم]$/.test(L[0].c) || !/^(?:بن|بنة|مرؤ|مرأ|مرئ)/.test(L.map(x => x.c).join(""))) return false; }   /* بْنُ: the waṣl alif of ابْن is not written between two names */
    for (let i = 0; i < n; i++) { const x = L[i]; if (su(x) && sh(x)) return false; if (/[ً-ٍ]/.test(x.m) && i < n - 1 && !(i === n - 2 && /[اىو]/.test(L[n - 1].c) && /^ّ?$/.test(L[n - 1].m))) return false;
      if (su(x) && i + 1 < n - 1 && su(L[i + 1])) return false; }
    const a = L[0], b = L[1], c = L[2];
    if (a && a.c === "ا" && !a.m && b && vo(b) && !sh(b) && !(b.c === "ل" && c && /[اٱ]/.test(c.c) && !c.m)) return false;
    return true; }
}
/* WHAT THE SECOND TABLE MAY NOT UNDO (v374), each rule with its own switch. RASM: a shadda with no vowel is refused unless an unmarked alif follows.
   FIXED: a fixed word keeps the one form the shelf writes. NAMES: a name the shelf or a glossary writes keeps its stem, and a proven diptote its
   ending (no tanwīn, no kasra without the article); a spelling that is also a common word is a name only in a nasab. */
class Asma374 {
  static RASM = true; static FIXED = true; static NAMES = true; static fired = [];
  static N = ""; static F = "";   /* the lists: New374.take */
  static bare(w){ return String(w || "").normalize("NFC").replace(/[ً-ْٰـ]/g, ""); }
  static norm(w){ let s = String(w || "").normalize("NFC").replace(/[«»،.:!؟؛"()\[\]{}ـ]/g, "").replace(/[ۖ-ۭٓ]/g, "").replace(/إ(?![ً-ِ])/g, "إِ").replace(/اً/g, "ًا").replace(/ىً/g, "ًى");
    s = s.replace(/([ء-ي])اَ/g, "$1َا").replace(/([ء-ي])[ىي]ِ(?![ء-ي])/g, "$1ِي").replace(/([ء-ي])وُ(?![ء-يً-ّ])/g, "$1ُو");
    s = s.replace(/([ء-ي])ا/g, (m, c, at, all) => (c === "و" && at + 2 === all.length) || c === "ا" ? m : c + "َا").replace(/([ً-ْ])ا[َُِ]/g, "$1ا").replace(/^ا[َُِ](?=[ء-ي](?:[ً-ِ]?ّ|ْ|(?![ً-ْ])))/, "ا");
    s = s.replace(/ٱ/g, "ا").replace(/[أإآ]/g, "ا").replace(/ْ/g, "").replace(/ىٰ/g, "ى").replace(/َ?ٰ/g, "َ").replace(/ََ/g, "َ").replace(/ى/g, "ي");
    return s.replace(/^([ء-ي])([ً-ِ]?)ّ/, "$1$2").normalize("NFC"); }
  static split(w){ let n = this.norm(w), pre = ""; const len = x => x.replace(/[^ء-ي]/g, "").length;
    for (let r = 0; r < 2; r++) for (const p of ["وَ", "فَ", "بِ", "لِ", "كَ"]) if (n.startsWith(p) && len(n) > 3) { n = n.slice(2); pre += p[0]; break; }
    const m = /^اَ?ل/.exec(n); if (m && len(n) > 4) { n = n.slice(m[0].length).replace(/^([ء-ي])ّ/, "$1"); pre += "ال"; } return [pre, n]; }
  static stem(n){ if (this.bare(n) === "عمرو") return n.replace(/ر[ً-ْ]?(و)[ً-ْ]?$/, "ر$1"); let m = /(ً)(ّ?)([اي]?)$/.exec(n); if (m) return n.slice(0, m.index) + m[2] + m[3]; m = /([ٌ-ِ])(ّ?)$/.exec(n); return m ? n.slice(0, m.index) + m[2] : n; }
  static lists(){ if (this._l) return this._l; const names = new Map(), fixed = new Map(); for (const e of this.N.split("|")) { const [s, f] = e.split(" "); names.set(s, f || ""); } for (const f of this.F.split("|")) fixed.set(this.bare(f), this.norm(f)); return (this._l = { names, fixed }); }
  static letters(w){ return String(w || "").normalize("NFC").match(/[ء-يٱ][ً-ْٰ]*/g) || []; }
  static full(w){ return this.letters(w).slice(0, -1).every(c => /[ً-ِْٰ]/.test(c) || /^[اىويآ]/.test(c)); }
  static loose(w){ const L = this.letters(w); return L.some((c, i) => c.includes("ّ") && !/[ً-ِْٰ]/.test(c) && !(i + 1 < L.length && /^[اٱىوي]$/.test(L[i + 1]))); }
  static nasab(pv, nx){ return /^(?:ابن|بن|بنت|ام|و?اب[اوي]|وابن)$/.test(this.bare(pv)) || /^(?:بن|ابن|بنت)$/.test(this.bare(nx)); }
  /* why the first word stands; null: the second may have it */
  static refuse(p1, out, pv, nx){ const a = this.norm(p1), b = this.norm(out); if (a === b) return null; if (this.RASM && this.loose(out)) return "shadda";
    const { names, fixed } = this.lists(); if (this.FIXED) { const f = fixed.get(this.bare(out)); if (f && b !== f && a === f) return "fixed"; } if (!this.NAMES) return null;
    const [q, n1] = this.split(p1), s1 = this.stem(n1), fl = names.get(s1); if (fl === undefined || !this.full(p1) || (fl.includes("a") && !this.nasab(pv, nx))) return null;
    const [r, n2] = this.split(out); if (this.stem(n2) !== s1 || r !== q) return "stem"; return fl.includes("d") && !q.includes("ال") && /[ًٌٍِ]ّ?ا?$/.test(n2) ? "diptote" : null; }
}
/* THE SECOND TABLE (v374): the larger prior, fetched after the first. Pass 1 is today's, whole sentence, first table only; pass 2 starts again
   from the engine's words with pass 1's certain words fixed as context and answers the others. The first table alone says «certain». */
class New374 extends Tashkil369 {
  static _cache = new Map(); static _cc = new Map(); static _meta = undefined; static SHOW1 = false; static D = null;
  static take(d){ this.D = d; Asma374.N = d.names; Asma374.F = d.fixed; Asma374._l = null; this._meta = undefined; this._cache.clear(); this._cc.clear(); }   /* the late file: the table and the guard's two lists */
  static ready(){ if (this._meta === undefined) this._meta = this.D ? this.D.meta : null; return !!this._meta; }
  static line(key){ const T = this.D.table; let lo = 0, hi = T.length; while (lo < hi) { const mid = (lo + hi) >> 1, s = T.lastIndexOf("\n", mid - 1) + 1, e = T.indexOf("\t", s), k = T.slice(s, e); if (k === key) { const z = T.indexOf("\n", e); return T.slice(e + 1, z < 0 ? T.length : z); } if (k < key) { const z = T.indexOf("\n", mid); if (z < 0) break; lo = z + 1; } else hi = s; } return null; }
  static rankFrames(F, c){ const M = this._meta, mask = (1 << M.frame.bits) - 1, W = this.D.f; let tot = 0; for (const x of F) tot += Math.pow(2, x.q / 4);
    const out = F.map(x => { let s = 4 * (x.q / 4 - Math.log2(tot)) / M.frame.scale; if (F.length > 1) for (const f of this.frameFeats(c, x.pat)) s += W.charCodeAt(this.crc(f) & mask) - 79; return { x, s }; }); out.sort((a, b) => b.s - a.s); return out; }
  static rankSlots(c, pat, mk){ const M = this._meta, mask = (1 << M.ending.bits) - 1, W = this.D.e, sc = [0, 0, 0, 0, 0, 0, 0];
    for (const f of this.endFeats(c, pat)) { const r = (this.crc(f) & mask) * 7; for (let k = 0; k < 7; k++) sc[k] += W.charCodeAt(r + k) - 79; }
    const out = []; for (let k = 0; k < 7; k++) if (!mk || (mk >> k) & 1) out.push({ cls: this.SL[k], s: sc[k] }); out.sort((a, b) => b.s - a.s); return out; }
  static both(v, text){ if (Tashkil369.MODE !== "on" || !this.ready()) return Tashkil369.pass(v, text);
    const W0 = v.words.map(x => x && Object.assign({}, x)); Tashkil369.pass(v, text); if (!v.tier369) return;
    const one = v.words.map(x => x && Object.assign({}, x)), v2 = Object.assign({}, v, { words: W0.map((x, i) => x && one[i].tier === "certain" ? Object.assign({}, one[i]) : x) });
    this.first = one; try { this.pass(v2, text); } finally { this.first = null; } if (this.SHOW1) return;
    const t = { certain: 0, likely: 0, open: 0 }; for (let i = 0; i < v.words.length; i++) { const x = v.words[i], y = v2.words[i]; if (!x) continue; if (x.tier !== "certain" && y && y.tier) { for (const k of Object.keys(x)) delete x[k]; Object.assign(x, y); } if (x.tier) t[x.tier]++; } v.tier369 = t; }
}
