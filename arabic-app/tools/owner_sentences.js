#!/usr/bin/env node
// tools/owner_sentences.js — (v371-O) the OWNER'S SENTENCES through the engines and the models, word by word, for his review.
// The owner, 2026-12-10: «Before adding stories try the sentences with models and engines look where the errors occuring fix the
// engines ML's and start the fine-tuning in this way.»  This is the first half of the loop; tools/owner_sentences_score.py is the second.
//
//   node tools/owner_sentences.js SENTENCES.txt --out DIR          → DIR/owner_analysis.json + DIR/owner_review.xlsx (the review sheet)
//        SENTENCES may be the owner's records as .jsonl / .csv ({id, split, foy, ibare, kaynak, arabic}); [--sheet FILE.xlsx] names the sheet
//        [--as-given]   run the labs on the text as typed (default: every sentence BARE of vowels — the hardest case, and the owner's own
//                       vowels, where he wrote them, are kept as his answer for the vowelling)
//        [--limit n] [--pages k (parallel pages, default 1)] [--no-sheet] [--reader FILE]
//        [--focus [tiers|open]]  (v372-RUL) the FOCUSED sheet: only the words the engines are unsure of, the verbs the finder is unsure of and a
//                       seeded ~8 % sample of the certain; the rest one grey «certain» line a sentence (not gold unless he writes there).
//                       From an existing analysis: python3 tools/owner_sentences_sheet.py A.json OUT.xlsx --focus [tiers|open]
//
// Input: a plain text file, one sentence per line, bare or vowelled; numbering («12.», «(3)», «١٢ -»), punctuation, tatweel, Qurʾānic
// marks and Latin are tolerated (stripped for the run, the line kept as received). Blank lines and lines starting with # are skipped.
// A record (a line, or a .jsonl / .csv record) is cut at its punctuation and brackets (، . : ؛ ( ) [ ] { } « » -, at most 40 words a piece) for
// the engines; the pieces are put back in order, so the sheet keeps one row per word under the record (its id and split carried through).
//
// Each sentence goes through the entry paths a user's typed sentence takes in the built page (as tools/eval_typed.js / eval_typed_ml.js):
//   · Zabt lab   (conjState.dabt / dabtMode «full» → renderDabtOut → DabtEngine.vowel; read off #dabtOut.__v): each word's vowelling, its
//                tier (certain / likely / open — Yaqin369.vowelTier) and the other vowellings it OFFERS; the engine's rule and source;
//   · Jumla lab  (conjState.jumla → Gen334.drain(jumlaGen367) — what renderJumlaOut calls; the rendered cards are read): each word's iʿrāb
//                line (Arabic + Turkish), its role (Yaqin369.read of that line), case/mood and sign, the tier and the other readings
//                (Yaqin369.card), the «Neden?» reason chain (Illa346), the IrabModel's top choices (the row's .ml — a HINT);
//   · Sarf labs  for every verb: the root finder (conjState.jadhr → renderJadhrOut → RootFinder.lab: root, form, bāb, its tier) and the
//                conjugation lab (conjState.root/form/bab → renderConjOut: is the verb's own form a cell the generator DRAWS, and the
//                bāb's tier); the Jumla row's cell gives tense, mood, voice and ṣīgha; BabModel's guess where Form I (a HINT).
// Every value carries the engine or model that produced it («by»). Nothing in the page or in any package is changed.
const fs = require('node:fs'), path = require('node:path'), { spawnSync } = require('node:child_process');
const ROOT = path.resolve(__dirname, '..');
const arg = k => { const i = process.argv.indexOf(k); return i > 0 ? process.argv[i + 1] : null; };

// ---- the input ------------------------------------------------------------------------------------------------------------------
const MARKS = /[ً-ْٰ]/g;
const SEP = /[،.:؛؟!?;,()\[\]{}«»"“”—–\-]|\.\.\./g;   // where a long record is cut for the engines (the sheet keeps the record whole)
function tokens(raw, numbered) {
  let s = String(raw).normalize('NFC').replace(/^﻿/, '').replace(/[​-‏‪-‮⁦-⁩]/g, ' ').replace(/ـ/g, '').replace(/[ۖ-ۭ۝]/g, ' ');
  if (numbered) s = s.replace(/^\s*[\(\[]?\s*[0-9٠-٩۰-۹]+\s*[\)\].\-–—:،,/]*\s*/, '');            // «12.», «(3)», «١٢ -»
  s = s.replace(/ٱ/g, 'ا').replace(SEP, ' ¦ ');
  const out = []; let seg = 0, pend = false;
  for (const t0 of s.split(/\s+/)) { if (t0 === '¦') { pend = true; continue; } const t = t0.replace(/[^ء-يً-ْٰ]/g, ''); if (!/[ء-ي]/.test(t)) continue;   // Arabic words only (letters + their marks); ﷺ and digits are not words of the run
    if (pend && out.length) seg++; pend = false; out.push({ w: t, seg }); }
  return out;
}
function cleanLine(raw) { return tokens(raw, true).map(x => x.w); }
const MAXSEG = 40;
function mkItem(n, raw, toks, extra) {
  const words = toks.map(x => x.w); const segs = []; let a = 0;
  for (let i = 1; i <= toks.length; i++) if (i === toks.length || toks[i].seg !== toks[i - 1].seg || i - a >= MAXSEG) { segs.push([a, i]); a = i; }
  return Object.assign({ n, raw: String(raw).trim(), words, bare: words.map(t => t.replace(MARKS, '')), vowelled: words.some(t => /[ً-ْ]/.test(t)), segs }, extra || {});
}
function parseCsv(text) {   // RFC 4180: quoted fields, doubled quotes, newlines inside quotes
  const rows = []; let row = [], f = '', q = false;
  for (let i = 0; i < text.length; i++) { const c = text[i];
    if (q) { if (c === '"') { if (text[i + 1] === '"') { f += '"'; i++; } else q = false; } else f += c; continue; }
    if (c === '"') q = true; else if (c === ',') { row.push(f); f = ''; } else if (c === '\n' || c === '\r') { if (c === '\r' && text[i + 1] === '\n') i++; row.push(f); rows.push(row); row = []; f = ''; } else f += c; }
  if (f || row.length) { row.push(f); rows.push(row); }
  const head = (rows.shift() || []).map(h => h.replace(/^﻿/, '').trim());
  return rows.filter(r => r.some(x => x.trim())).map(r => Object.fromEntries(head.map((h, j) => [h, r[j] === undefined ? '' : r[j]])));
}
/* The input: a plain text file (one sentence per line), or the owner's records as .jsonl / .csv — {id, split, foy, ibare, kaynak, arabic}
   (the text field may also be called text / sentence). A record is ONE unit of the sheet; the engines get it cut at its punctuation. */
function readSentences(file) {
  const txt = fs.readFileSync(file, 'utf8'); const out = [];
  let recs = null;
  if (/\.jsonl$/i.test(file)) recs = txt.split(/\r?\n/).filter(l => l.trim()).map(l => JSON.parse(l));
  else if (/\.csv$/i.test(file)) recs = parseCsv(txt);
  if (recs) { recs.forEach((r, k) => { const raw = r.arabic || r.text || r.sentence || ''; const toks = tokens(raw, false); if (!toks.length) return;
      out.push(mkItem(out.length + 1, raw, toks, { line: k + 1, id: String(r.id || ''), split: String(r.split || ''), foy: r.foy === undefined ? '' : r.foy, ibare: r.ibare === undefined ? '' : r.ibare, kaynak: String(r.kaynak || '') })); });
    return out; }
  txt.split(/\r?\n/).forEach((line, k) => { if (!line.trim() || /^\s*#/.test(line)) return; const toks = tokens(line, true); if (!toks.length) return; out.push(mkItem(out.length + 1, line, toks, { line: k + 1 })); });
  return out;
}
/* the engines' results for a record's pieces, put back together: one entry per word of the record, in its order */
function regroup(items, segRes) {
  let k = 0;
  return items.map(it => { const parts = segRes.slice(k, k + it.segs.length); k += it.segs.length; let i = 0;
    const words = parts.flatMap((p, j) => p.words.map(w => Object.assign({}, w, { i: ++i, seg: j + 1 })));
    const ms = {}; parts.forEach(p => Object.entries(p.ms || {}).forEach(([a, v]) => { ms[a] = (ms[a] || 0) + v; }));
    const meta = {}; for (const f of ['id', 'split', 'foy', 'ibare', 'kaynak']) if (it[f] !== undefined) meta[f] = it[f];
    return Object.assign({ n: it.n, line: it.line, raw: it.raw, typedVowelled: it.vowelled, input: parts.map(p => p.input).join(' | '), segments: parts.length,
      err: parts.flatMap(p => p.err), ms, aligned: parts.every(p => p.aligned), nRows: parts.reduce((a, p) => a + p.nRows, 0), nZabt: parts.reduce((a, p) => a + p.nZabt, 0),
      sentenceType: [...new Set(parts.map(p => p.sentenceType).filter(Boolean))].join(' | '), vowelled: parts.map(p => p.vowelled).join(' '), words }, meta); });
}

// ---- runs IN THE PAGE: one sentence through the labs -------------------------------------------------------------------------------
function pageOwner(items, asGiven) {
  const strip = x => String(x || '').normalize('NFC').replace(/[ً-ْٰ]/g, '');
  const H = x => strip(x).replace(/[أإآٱ]/g, 'ا').replace(/ى/g, 'ي');
  const open = lab => { if (conjState.lab !== lab || !document.getElementById(lab === 'dabt' ? 'dabtOut' : lab === 'jumla' ? 'jumlaOut' : lab === 'jadhr' ? 'jadhrOut' : 'conjOut')) { conjState.lab = lab; openConjugator(); } };
  const resetCarry = () => { try { DabtEngine._lex24 = null; DabtEngine._pos24 = null; DabtEngine._orig24 = null; DabtEngine._lastGraded26 = null; DabtEngine._carry26 = null; } catch (e) {} };
  const BABNO = [['نصر', 1], ['ضرب', 2], ['فتح', 3], ['سمع', 4], ['كرم', 5], ['حسب', 6]];
  const HEADBAB = { 'فعل يفعل': 0, 'فَعَلَ يَفْعُلُ': 1, 'فَعَلَ يَفْعِلُ': 2, 'فَعَلَ يَفْعَلُ': 3, 'فَعِلَ يَفْعَلُ': 4, 'فَعُلَ يَفْعُلُ': 5, 'فَعِلَ يَفْعِلُ': 6 };
  const FORM = [[/^فَعَّلَ/, 'II'], [/^فَاعَلَ/, 'III'], [/^أَفْعَلَ/, 'IV'], [/^تَفَعَّلَ/, 'V'], [/^تَفَاعَلَ/, 'VI'], [/^[اٱ]ِ?نْفَعَلَ/, 'VII'], [/^[اٱ]ِ?فْتَعَلَ/, 'VIII'], [/^[اٱ]ِ?فْعَلَّ/, 'IX'], [/^[اٱ]ِ?سْتَفْعَلَ/, 'X'], [/^فَع[َُِ]لَ/, 'I']];
  const babNoOf = (s, head) => { const b = H(s); for (const [k, n] of BABNO) if (b.includes(k)) return n; const hw = String(head || '').normalize('NFC').split(/\s+/).slice(0, 2).join(' '); return HEADBAB[hw] || 0; };
  const normV = w => String(w || '').normalize('NFC').replace(/ـ/g, '').replace(/ٱ/g, 'ا').replace(/ْ/g, '').replace(/َ?ٰ/g, 'َ').normalize('NFC');
  const CASES = [['مرفوع', 'marfu'], ['منصوب', 'mansub'], ['مجرور', 'majrur'], ['مجزوم', 'majzum'], ['مبني', 'mabni']];
  const caseOf = ar => { const b = H(ar).replace(/مبني (لل|ل)(مجهول|معلوم)/g, '');   /* (v371-E) «مَبْنِيٌّ لِلْمَجْهُولِ» names the voice, not a binā */ let best = null, at = 1e9; for (const [k, v] of CASES) { const i = b.indexOf(k); if (i >= 0 && i < at) { at = i; best = v; } } if (best === 'mabni' && /في محل (رفع|نصب|جر|جزم)/.test(b)) best = 'mabni:' + { 'رفع': 'marfu', 'نصب': 'mansub', 'جر': 'majrur', 'جزم': 'majzum' }[b.match(/في محل (رفع|نصب|جر|جزم)/)[1]];
    else { const m = b.match(/مبني(?: عل[ىي] [^ ،.]+| لا يتغير اخره)?،? في محل (رفع|نصب|جر|جزم)/);   /* (v371-E4) H() folds ى → ي: «عَلَى السُّكُونِ» reaches here as «علي» — the pattern never matched, and إِذَا kept the «مَنْصُوبٌ بِجَوَابِهِ» before it */ if (m && best !== 'mabni' && !/ضمير[^،]*$/.test(b.slice(0, m.index)) && !/(الهاء|الكاف|الياء|الواو|الالف|النون|التاء)[^،]*$/.test(b.slice(0, m.index))) best = 'mabni:' + { 'رفع': 'marfu', 'نصب': 'mansub', 'جر': 'majrur', 'جزم': 'majzum' }[m[1]]; }   /* (v371-E) the word's own place, stated after «مبني», outranks an earlier case word that describes it: إذا «… مَنْصُوبٌ بِجَوَابِهِ، مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ» */
    return best; };
  /* a verb's own clause: the line goes on to its attached subject pronoun («…، وَالتَّاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ فِي مَحَلِّ رَفْعٍ فَاعِلٌ») and its sentence
     («وَالْجُمْلَةُ … فِي مَحَلِّ جَرٍّ»), whose seats are not the verb's (the sheet's «hal» cell showed «mebnî · mahallen merfû» for قُلْتُ — v371-R) */
  const ownClause = ar => { const segs = String(ar || '').normalize('NFC').split(/[،.]/).map(x => x.trim()); const keep = []; for (let k = 0; k < segs.length; k++) { if (k && /^و/.test(strip(segs[k]))) break; keep.push(segs[k]); } return keep.join('، '); };   /* up to the first item that opens with «وَ» (وَالتَّاءُ…، وَالْجُمْلَةُ…) */
  const signOf = ar => { const s = String(ar || '').normalize('NFC'); let m = s.match(/وَ?عَلَامَةُ (?:رَفْعِهِ|نَصْبِهِ|جَرِّهِ|جَزْمِهِ) ([^،.]+)/); if (m) return m[1].trim(); m = s.match(/مَبْنِيٌّ عَلَى ([^،.]+)/); return m ? 'مَبْنِيٌّ عَلَى ' + m[1].trim() : ''; };
  const out = [];
  state.uiLang = 'tr'; window.__QISSA_RENDER_SYNC = true;
  for (const it of items) {
    const text = asGiven ? it.words.join(' ') : it.bare.join(' ');
    const R = { n: it.n, input: text, err: [], ms: {} };
    // ── the Zabt lab, «full» mode
    resetCarry(); let t0 = performance.now(); let zw = null;
    try { open('dabt'); conjState.dabt = text; conjState.dabtMode = 'full'; conjState.dabtPick = -1; const o = document.getElementById('dabtOut'); o.__v = null; renderDabtOut(); const v = o.__v;
      zw = v && v.words ? v.words.map(x => ({ by: 'DabtEngine · Zabt lab (full)', w: String(x.w || ''), out: String(x.out || x.w || ''), tier: Yaqin369.vowelTier(x) || '', alts: Array.isArray(x.alts) ? x.alts.map(String) : [], rule: String(x.rule || ''), src: String(x.src || ''), k: String(x.k || ''), p: typeof x.p === 'number' ? Math.round(x.p * 100) / 100 : null })) : [];
    } catch (e) { R.err.push('zabt: ' + String(e && e.message).slice(0, 160)); zw = []; }
    R.ms.zabt = Math.round(performance.now() - t0);
    // ── the Jumla lab (what renderJumlaOut calls), with the analyzer's rows and the certainty cards captured as they are made
    // (the rows are the ones the cards are made from: the first rows Yaqin369.card is handed; other analyses run inside the lab — the bare
    //  pre-pass, the vowelling's own — so a later SentenceAnalyzer.analyze call is not the reading shown)
    resetCarry(); t0 = performance.now(); let rows = null; const calls = []; const yq = {}; let html = '';
    const A0 = SentenceAnalyzer.analyze, C0 = Yaqin369.card;
    SentenceAnalyzer.analyze = function () { const r = A0.apply(this, arguments); calls.push(r); return r; };
    Yaqin369.card = function (rs, i) { const y = C0.apply(this, arguments); if (!rows) rows = rs; if (rs === rows) yq[i] = y; return y; };
    try { conjState.jumla = text; html = Gen334.drain(null, null, () => jumlaGen367()) || ''; } catch (e) { R.err.push('jumla: ' + String(e && e.message).slice(0, 160)); }
    finally { SentenceAnalyzer.analyze = A0; Yaqin369.card = C0; }
    R.ms.jumla = Math.round(performance.now() - t0);
    const d = new DOMParser().parseFromString('<div>' + html + '</div>', 'text/html');
    const ck = d.querySelector('p.conj-known'); R.sentenceType = ck ? ck.textContent.replace(/\s+/g, ' ').trim() : '';
    const tn = d.querySelector('.typed368, .t368, p.typed-note'); R.typedNote = tn ? tn.textContent.trim().slice(0, 200) : '';
    const cards = [...d.querySelectorAll('ul.vlist > li')].map(li => { const q = s => li.querySelector(s); const ill = q('details.illa');
      return { w: (q('.vw') || {}).textContent || '', ar: q('.murib') ? q('.murib').textContent.trim() : '', tr: q('.murib-x') ? q('.murib-x').textContent.replace(/\s+/g, ' ').trim() : '',
        tier: li.getAttribute('data-tier') || '', alts: (li.getAttribute('data-alts') || '').split(',').filter(Boolean),
        neden: ill ? { one: (ill.querySelector('.illa-one') || {}).textContent || '', steps: [...ill.querySelectorAll('.illa-s .illa-t')].map(x => { const c = x.cloneNode(true); c.querySelectorAll('.illa-cite, button, .chip').forEach(y => y.remove()); return c.textContent.replace(/\s+/g, ' ').trim(); }), cites: [...ill.querySelectorAll('.illa-cite small')].map(x => x.textContent.replace(/^[\s—-]+/, '').trim()) } : null,
        caseChip: q('.vchip.case') ? q('.vchip.case').textContent.trim() : '', lemma: q('.vlex b') ? q('.vlex b').textContent : '', gloss: q('.vlex') ? q('.vlex').textContent.replace(/^[^—]*—\s*/, '').trim() : '' }; });
    if (!rows) rows = calls.filter(r => Array.isArray(r) && r.length === cards.length && (!cards.length || r[0].w === cards[0].w)).pop() || [];
    // align: one entry per input word; the rows / cards follow the input word whose letters they carry (by index when they agree)
    const N = it.bare.length; const rowAt = []; { let j = 0; for (let i = 0; i < N; i++) { const b = H(it.bare[i]); if (rows.length === N) { rowAt.push(i); continue; }
      let k = -1; for (let q = j; q < rows.length; q++) if (H(rows[q].w).replace(/[^ء-ي]/g, '') === b) { k = q; break; } if (k >= 0) { rowAt.push(k); j = k + 1; } else rowAt.push(-1); } }
    R.aligned = rows.length === N && zw.length === N; R.nRows = rows.length; R.nZabt = zw.length;
    R.words = [];
    for (let i = 0; i < N; i++) { const W = { i: i + 1, typed: it.words[i], bare: it.bare[i] }; const z = zw.length === N ? zw[i] : (zw.find(x => H(x.w) === H(it.bare[i])) || null); W.zabt = z;
      const k = rowAt[i]; const r = k >= 0 ? rows[k] : null; const c = k >= 0 ? cards[k] : null;
      if (r && c) { const rd = Yaqin369.read(c.ar); const y = yq[k];
        W.irab = { by: 'SentenceAnalyzer + Murib · Jumla lab', shown: c.w, ar: c.ar, tr: c.tr, cls: rd.cls, role: rd.cls === 'noun' ? (rd.role === 'ismKana' && /النافيه للجنس/.test(H(c.ar).replace(/ة/g, 'ه')) ? 'ismInna' : (rd.role || '')) : rd.cls,   /* Yaqin369.read lists «لا» among kāna's sisters before «اسم لا النافية للجنس» */ roleAr: rd.role && Yaqin369.ROLE_LBL[rd.role] ? Yaqin369.ROLE_LBL[rd.role][0] : '', roleTr: rd.role && Yaqin369.ROLE_LBL[rd.role] ? Yaqin369.ROLE_LBL[rd.role][2] : '', hedged: !!rd.hedged, offered: rd.offered,
          case: caseOf(rd.cls === 'verb' ? ownClause(c.ar) : c.ar) || '', sign: signOf(c.ar), caseChip: c.caseChip,
          tierBy: 'Yaqin369 (certainty, calibrated)', tier: (y && y.tier) || c.tier, alts: y ? y.alts.map(a => ({ role: a.role, pct: a.pct })) : c.alts.map(a => ({ role: a, pct: 0 })),
          neden: c.neden ? Object.assign({ by: 'Illa346 · «Neden?»' }, c.neden) : null, sure: !!r.sure, kind: r.kind || '', seg: r.seg || [], enc: r.enc || '', pk: r.pk || '', lemma: r.lemma || c.lemma || '', gloss: r.gloss ? (r.gloss.tr || r.gloss.en || '') : c.gloss, root: r.root || '', wazn: r.wazn || '' };
        if (Array.isArray(r.ml) && r.ml.length) W.ml = { irab: { by: 'IrabModel (hint)', top: r.ml.slice(0, 3).map(m => ({ r: m.r, pct: m.pct })) } };
        // ── a verb: the row's cell, the root finder (Sarf lab), the conjugation lab
        if ((r.kind || '').startsWith('verb')) { const cell = r.cell || r.__cell || null; const t = cell ? String(cell.tense || '') : '';
          const V = { by: 'SentenceAnalyzer row (Jumla lab)', root: r.root || '', wazn: r.wazn || '', tenseRaw: t,
            tense: /majhulMazi|mazi/.test(t) ? 'mazi' : /amr/.test(t) ? 'amr' : t ? 'mudari' : '', voice: /majhul/.test(t) ? 'majhul' : t ? 'maruf' : '',
            mood: /mansub/.test(t) ? 'mansub' : /majzum/.test(t) ? 'majzum' : /mudari/i.test(t) ? '' : '',
            sigha: null, sighaTr: '', sighaAr: '' };
          if (cell) { try { const lb = formCellLabel(cell); V.sighaTr = lb.tr; V.sighaAr = lb.ar; } catch (e) {}
            const pi = cell.person !== undefined ? cell.person : cell.i; V.sigha = typeof pi === 'number' ? (t === 'amr' && pi < 6 ? pi + 7 : ['mansub', 'majzum', 'majzum2'].includes(t) && cell.person === undefined ? 1 : pi + 1) : null; }
          if (V.tense === 'mudari' && !V.mood) { const cs = W.irab.case; V.mood = cs === 'marfu' ? 'marfu' : cs === 'mansub' ? 'mansub' : cs === 'majzum' ? 'majzum' : cs; }
          // the root finder — the Jadhr lab's own path, on the word as the Jumla lab shows it
          let t1 = performance.now();
          try { open('jadhr'); conjState.jadhr = r.w; renderJadhrOut(); const L = RootFinder.lab(r.w); if (L && L.r) { const rr = L.r;
              V.finder = { by: 'RootFinder · Sarf lab (root finder)', root: String(rr.root || '').replace(/\s+/g, ' ').trim(), form: rr.form || '', bab: rr.bab || '', babNo: babNoOf(rr.bab, L.headWazn), headWazn: L.headWazn || '', via: rr.via || '', weak: !!rr.weak, tier: Yaqin369.rootTier(L) || '', alts: (L.alts || []).slice(0, 3).map(a => typeof a === 'string' ? a : a.root || '') }; }
            else V.finder = { by: 'RootFinder · Sarf lab (root finder)', root: '', silent: true }; } catch (e) { R.err.push('jadhr ' + r.w + ': ' + String(e && e.message).slice(0, 120)); }
          /* (v371-E) a verb the Jumla row gives no cell (kāna and its sisters): the root finder's own cell for the word stands in — the page shows it */
          try { if (!cell) { const L2 = RootFinder.lab(r.w); const c2 = L2 && L2.r && L2.r.cell; if (c2 && c2.tense) { const t2 = String(c2.tense); V.tense = /majhulMazi|mazi/.test(t2) ? 'mazi' : /amr/.test(t2) ? 'amr' : 'mudari'; V.voice = /majhul/.test(t2) ? 'majhul' : 'maruf';
              const pi = c2.person !== undefined ? c2.person : c2.i; if (typeof pi === 'number' && !/mansub|majzum/.test(t2)) V.sigha = t2 === 'amr' && pi < 6 ? pi + 7 : pi + 1; V.cellBy = 'RootFinder (the word\'s own cell)'; } } } catch (e) {}
          const jamid = /جَامِد|جامد/.test(String((V.finder || {}).bab || ''));   /* (v371-E) a FROZEN verb (لَيْسَ، عَسَى، نِعْمَ، بِئْسَ — the finder says «جَامِدٌ») has no muḍāriʿ and no bāb */
          const F = V.finder || {}; V.root = F.root || V.root; V.form = F.form || ((FORM.find(x => x[0].test(String(V.wazn).normalize('NFC'))) || [])[1] || ''); V.babNo = F.babNo || 0; V.bab = F.bab || '';
          V.babBy = F.bab ? 'RootFinder (the shelf)' : '';
          // BabModel — a hint, Form I only
          const letters = String(V.root).replace(/[^ء-ي]/g, '');
          if ((V.form === 'I' || !V.form) && letters.length === 3) { try { const P = BabModel.predict(letters.split('')); if (P) { W.ml = W.ml || {}; W.ml.bab = { by: 'BabModel (hint)', top: P.probs.slice(0, 3).map(x => ({ bab: x.bab, no: ({ nasara: 1, daraba: 2, fataha: 3, samia: 4, karuma: 5, hasiba: 6 })[x.bab], p: Math.round(x.p * 100) })) }; } } catch (e) {} }
          // the conjugation lab: does the generator DRAW this verb's own form for its root, form and bāb? and how sure is it of the bāb?
          if (letters.length === 3 && V.form) { try { open('sarf'); conjState.root = letters; conjState.mulhaq = null; conjAutoPick(); const kn = conjState.known;
              conjState.form = V.form; let babSrc = '';
              if (V.form === 'I' && jamid) { babSrc = 'none — a frozen verb (جَامِدٌ)'; }
              else if (V.form === 'I') { if (V.babNo) { conjState.bab = V.babNo; babSrc = V.babBy; } else if (kn && kn.bab) { conjState.bab = kn.bab; babSrc = 'conjugation lab (the shelf)'; } else if (W.ml && W.ml.bab) { conjState.bab = W.ml.bab.top[0].no; babSrc = 'BabModel (hint) — the shelf is silent'; } }
              if (V.form === 'I' && !V.babNo && !jamid) { V.babNo = conjState.bab || 0; V.babBy = babSrc; }
              const o = document.getElementById('conjOut'); o.innerHTML = ''; renderConjOut();
              const cells = new Set(); o.querySelectorAll('td, .ts-chip, [lang=ar], b').forEach(el => String(el.textContent || '').split(/[\s\/،,:—-]+/).forEach(y => { if (/[ً-ْ]/.test(y)) cells.add(normV(y).replace(/^ا[َُِ]/, 'ا')); }));
              const surf = normV(r.w).replace(/[«»،.:!؟؛]/g, ''); const cands = [surf, surf.replace(/^[وف]َ/, '')]; for (const c0 of [...cands]) { cands.push(c0.replace(/^(?:لَ|لِ|سَ)/, '')); }
              for (const c0 of [...cands]) { const c3 = c0.replace(/(?:هُ|هَا|هُمْ?|هُمَا|هُنَّ|كَ|كِ|كُمْ?|كُمَا|نِي|نَا|هِ|هِمْ?)$/, ''); if (c3 !== c0 && c3.length >= 4) cands.push(c3); }
              const K = cands.map(c0 => c0.replace(/^ا[َُِ]/, 'ا'));
              /* the moods of a drawn muḍāriʿ cell, as tools/eval_typed_ml.js (pageTasrif) reads them: the table prints the indicative */
              const moods = c => { const o2 = [c]; if (/ُ$/.test(c)) o2.push(c.replace(/ُ$/, 'َ'), c.replace(/ُ$/, '')); if (/ُونَ$/.test(c)) o2.push(c.replace(/ُونَ$/, 'ُوا')); if (/َونَ$/.test(c)) o2.push(c.replace(/نَ$/, 'ا')); if (/َانِ$/.test(c)) o2.push(c.replace(/َانِ$/, 'َا')); if (/ِينَ$/.test(c)) o2.push(c.replace(/ِينَ$/, 'ِي')); if (/َينَ$/.test(c)) o2.push(c.replace(/نَ$/, '')); return o2; };
              const cells2 = new Set(); cells.forEach(c => moods(c).forEach(x => cells2.add(x)));
              V.conj = { by: 'Sarf lab (conjugation generator)', tier: o.getAttribute('data-tier') || (o.querySelector('p.empty') ? 'none' : 'certain'), drawn: K.some(c0 => cells.has(c0)) ? 'exact' : K.some(c0 => cells2.has(c0) || cells2.has(c0.replace(/[َُِ]$/, ''))) ? 'mood' : 'no',
                empty: !!o.querySelector('p.empty'), known: kn && kn.mazi ? { mazi: kn.mazi, form: kn.form, bab: kn.bab || 0 } : null, bab: conjState.bab || 0, babSrc, cells: cells.size, drawnForms: [...cells2].filter(x => /[ء-ي]/.test(x)).slice(0, 600) }; }
            catch (e) { R.err.push('conj ' + r.w + ': ' + String(e && e.message).slice(0, 120)); } }
          V.ms = Math.round(performance.now() - t1);
          W.verb = V; } }
      else W.irab = null;
      R.words.push(W); }
    R.vowelled = (zw.length ? zw.map(x => x.out) : it.bare).join(' ');
    out.push(R); }
  return out;
}

// ---- the page --------------------------------------------------------------------------------------------------------------------
async function openPage(file) {
  const { chromium } = require('playwright-core');
  const c = [process.env.CHROMIUM_PATH, '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome', '/usr/bin/chromium'].find(p => p && fs.existsSync(p));
  const browser = await chromium.launch({ executablePath: c, args: ['--no-sandbox'] }); return browser;
}
async function newPage(browser, file) {
  const page = await browser.newPage(); const errs = []; page.on('pageerror', e => errs.push(String(e).slice(0, 200)));
  await page.addInitScript(() => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} });
  await page.goto('file://' + file, { timeout: 300000 }); await page.waitForFunction(() => typeof window.__qissaBootedAt === 'number' && typeof STORIES !== 'undefined' && STORIES.length > 10, null, { timeout: 300000 });
  page.setDefaultTimeout(0); return { page, errs };
}

async function analyse(sents, opt) {
  const file = path.resolve(opt.reader || process.env.READER || path.join(ROOT, 'prototype/reader.html'));
  const browser = await openPage(file); const K = Math.max(1, Math.min(+opt.pages || 1, 4));
  const pages = await Promise.all(Array.from({ length: K }, () => newPage(browser, file)));
  const res = new Array(sents.length); let next = 0, done = 0; const t0 = Date.now();
  await Promise.all(pages.map(async ({ page }) => { for (;;) { const k = next; next += 5; if (k >= sents.length) break; const batch = sents.slice(k, k + 5);
    const r = await page.evaluate(([items, asGiven, src]) => (new Function('return (' + src + ')')())(items, asGiven), [batch, !!opt.asGiven, pageOwner.toString()]);
    r.forEach((x, j) => { res[k + j] = x; }); done += batch.length;
    if (!opt.quiet) process.stderr.write(`\r  ${done} / ${sents.length} sentences · ${((Date.now() - t0) / 1000).toFixed(0)} s`); } }));
  if (!opt.quiet) process.stderr.write('\n');
  const pageErrors = pages.flatMap(p => p.errs); await browser.close();
  return { results: res, pageErrors, seconds: Math.round((Date.now() - t0) / 100) / 10 };
}

module.exports = { readSentences, cleanLine, tokens, regroup, analyse, pageOwner };

if (require.main === module) (async () => {
  const file = process.argv[2]; if (!file || file.startsWith('--')) { console.error('usage: node tools/owner_sentences.js SENTENCES.txt|RECORDS.jsonl|RECORDS.csv --out DIR [--sheet FILE.xlsx] [--as-given] [--limit n] [--pages k] [--no-sheet]'); process.exit(2); }
  const outDir = path.resolve(arg('--out') || path.join(path.dirname(path.resolve(file)), 'owner_review'));
  fs.mkdirSync(outDir, { recursive: true });
  let sents = readSentences(file); if (arg('--limit')) sents = sents.slice(0, +arg('--limit'));
  console.log(`owner sentences: ${sents.length} read from ${file} (${sents.filter(s => s.vowelled).length} carry vowels) — through the Zabt, Jumla and Sarf labs ${process.argv.includes('--as-given') ? 'as typed' : 'BARE of vowels'}`);
  const pieces = sents.flatMap(it => it.segs.map(([a, b]) => ({ n: it.n, words: it.words.slice(a, b), bare: it.bare.slice(a, b) })));
  const A = await analyse(pieces, { asGiven: process.argv.includes('--as-given'), pages: arg('--pages'), reader: arg('--reader'), quiet: process.argv.includes('--quiet') || !process.stderr.isTTY });
  const segTimes = A.results.map(r => (r.ms.zabt || 0) + (r.ms.jumla || 0)); A.results = regroup(sents, A.results);
  const words = A.results.reduce((a, r) => a + r.words.length, 0), verbs = A.results.reduce((a, r) => a + r.words.filter(w => w.verb).length, 0);
  const errs = A.results.flatMap(r => r.err.map(e => r.n + ': ' + e)), unal = A.results.filter(r => !r.aligned).map(r => r.n);
  const doc = { tool: 'tools/owner_sentences.js', made: new Date().toISOString(), input: path.resolve(file), mode: process.argv.includes('--as-given') ? 'as-given' : 'bare', reader: 'prototype/reader.html', seconds: A.seconds, pieces: pieces.length, msPerPiece: Math.round(segTimes.reduce((a, b) => a + b, 0) / Math.max(1, segTimes.length)), msWorstPiece: Math.max(0, ...segTimes), sentences: A.results, pageErrors: A.pageErrors.slice(0, 20) };
  const jf = path.join(outDir, 'owner_analysis.json'); fs.writeFileSync(jf, JSON.stringify(doc));
  console.log(`  ${words} words, ${verbs} verbs, ${pieces.length} pieces cut at the punctuation, in ${A.seconds} s (${(A.seconds / Math.max(1, sents.length)).toFixed(2)} s / record; ${doc.msPerPiece} ms / piece in the labs, worst ${doc.msWorstPiece}) · lab errors ${errs.length}${errs.length ? ': ' + errs.slice(0, 5).join(' | ') : ''} · sentences the labs split differently ${unal.length}${unal.length ? ' (' + unal.slice(0, 10).join(', ') + ')' : ''} · page errors ${A.pageErrors.length}`);
  console.log('  → ' + jf);
  if (!process.argv.includes('--no-sheet')) { const xf = path.resolve(arg('--sheet') || path.join(outDir, 'owner_review.xlsx'));
    // (v372-RUL) --focus [tiers|open]: the FOCUSED sheet — only what needs his eye; the certain rest one grey line a sentence (tools/owner_sentences_sheet.py focus_plan)
    const fi = process.argv.indexOf('--focus'), fm = fi > 0 && ['tiers', 'open'].includes(process.argv[fi + 1]) ? process.argv[fi + 1] : 'tiers';
    const p = spawnSync('python3', [path.join(__dirname, 'owner_sentences_sheet.py'), jf, xf].concat(fi > 0 ? ['--focus', fm] : []), { stdio: 'inherit' }); if (p.status) process.exit(p.status || 1); }
  process.exit(errs.length ? 1 : 0);
})().catch(e => { console.error('FAIL', e); process.exit(2); });
