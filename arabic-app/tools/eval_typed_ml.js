// tools/eval_typed_ml.js — the VOWELLING and the TAṢRĪF halves of the typed-sentence test (agent «ml», v368). tools/eval_typed.js (agent «nahw»: the
// roles through the Jumla lab) calls this for the records of content/eval/typed_sentences.jsonl that carry expect.vowelled or expect.verb, on the
// page it has open; it also runs alone:
//   node tools/eval_typed_ml.js                 → the report; --json prints the numbers; --out <file> every row's result; --by ml; --limit n
//   node tools/eval_typed_ml.js --tasrif        → the conjugation lab against the ṣarf books' printed verb forms
// The paths are the labs' own, as their input handlers call them:
//   the Zabt lab   (conjState.dabt / dabtMode → renderDabtOut → DabtEngine.vowel; the answer is read off #dabtOut.__v)
//   the Jumla lab  (conjState.jumla → renderJumlaOut; crashes and emptiness only — the roles are graded by tools/eval_typed.js)
//   the Sarf labs  (conjState.jadhr → renderJadhrOut → RootFinder.lab — the root finder; conjState.root / form / bab → renderConjOut — the generator)
// Reported: crashes and empty answers (must be 0); full-vowel and ending accuracy against the book's vowelled form (typed bare; typed with the
// book's vowels less the endings); a verb cell's root and form right / wrong; 25 kinds of input a story never holds × 4 entry paths (each a
// defined answer, no exception); time per sentence. `--tasrif`: every verb token the ṣarf books print (ʿIzzī, Marāḥ, Maqṣūd) should be a cell the
// conjugation lab DRAWS for its root, form and bāb (renderConjOut — the generator classes; no stored paradigm is read).
// The comparison reads the book's spelling as a reader does: tatweel dropped, the hamza's seat folded (أ إ آ ٱ → ا; the Ottoman prints write
// «اَ» for «أَ»), a vowel written ON its long letter moved before it (لاَ → لَا, فىِ → فِي), the dagger alif a fatḥa, the sukūn optional,
// the closing ى / ي one letter. Nothing else is forgiven.
const fs = require('node:fs');
const path = require('node:path');
const ROOT = path.resolve(__dirname, '..');
const SET = path.join(ROOT, 'content/eval/typed_sentences.jsonl');

// ---- runs IN THE PAGE --------------------------------------------------------------------------------------------------------------
function pageLib() {
  const M = /[ً-ْٰ]/;
  const norm = w => { let s = String(w || '').normalize('NFC').replace(/ـ/g, '').replace(/[«»،.:!؟؛"()\[\]{}]/g, '').replace(/[ۖ-ۭٓ]/g, '');
    s = s.replace(/ٱ/g, 'ا').replace(/[أإآ]/g, 'ا').replace(/ْ/g, '');
    s = s.replace(/([ء-ي])اَ/g, '$1َا').replace(/([ء-ي])[ىي]ِ(?![ء-ي])/g, '$1ِي').replace(/([ء-ي])وُ(?![ء-يً-ّ])/g, '$1ُو');
    s = s.replace(/اً/g, 'ًا').replace(/َ?ٰ/g, 'َ').replace(/ََ/g, 'َ').replace(/ى/g, 'ي');
    s = s.replace(/^ا[َُِ](?=[ء-ي](?![ً-ّ]))/, 'ا');   /* a marked alif of waṣl = the bare one */
    return s.normalize('NFC'); };
  const ending = w => { const m = norm(w).match(/([ً-ِ])(?:[اى]?)$/); return m ? m[1] : ''; };
  const bareOf = t => String(t).normalize('NFC').replace(/[ً-ْٰ]/g, '');
  const lessEndings = t => String(t).normalize('NFC').split(/\s+/).map(w => w.replace(/[ً-ْ]+([«»،.:!؟؛]*)$/, '$1').replace(/ً(?=[اى][«»،.:!؟؛]*$)/, '')).join(' ');
  const words = t => String(t).normalize('NFC').replace(/[«»،.:!؟؛]/g, ' ').trim().split(/\s+/).filter(Boolean);
  const open = lab => { if (conjState.lab !== lab || !document.getElementById(lab === 'dabt' ? 'dabtOut' : lab === 'jumla' ? 'jumlaOut' : lab === 'jadhr' ? 'jadhrOut' : 'conjOut')) { conjState.lab = lab; openConjugator(); } };
  const zabt = (text, mode) => { open('dabt'); conjState.dabt = text; conjState.dabtMode = mode; conjState.dabtPick = -1; const out = document.getElementById('dabtOut'); out.__v = null; const t0 = performance.now(); let err = null;
    try { renderDabtOut(); } catch (e) { err = String(e && e.message).slice(0, 120); }
    const v = out.__v; return { ms: performance.now() - t0, err, words: v && v.words ? v.words.map(x => String(x.out || x.w || '')) : null, tiers: v && v.words ? v.words.map(x => x.tier || '') : null, alts: v && v.words ? v.words.map(x => Array.isArray(x.alts) ? x.alts.map(String) : []) : null, html: out.innerHTML.length, emptyMsg: !!out.querySelector('p.empty') }; };   /* (v369) tier / alts: the certainty a typed word carries */
  const jumla = text => { open('jumla'); conjState.jumla = text; const out = document.getElementById('jumlaOut'); const t0 = performance.now(); let err = null;
    try { renderJumlaOut(); } catch (e) { err = String(e && e.message).slice(0, 120); }
    return { ms: performance.now() - t0, err, rows: out.querySelectorAll('.vlist > li').length, html: out.innerHTML.length, emptyMsg: !!out.querySelector('p.empty') }; };
  const jadhr = w => { open('jadhr'); conjState.jadhr = w; const out = document.getElementById('jadhrOut'); const t0 = performance.now(); let err = null, r = null;
    try { renderJadhrOut(); } catch (e) { err = String(e && e.message).slice(0, 120); }
    try { const ws = labWords(w); if (ws.length === 1) { const L = RootFinder.lab(ws[0]); r = L && L.r ? { root: L.r.root || '', form: L.r.form || '', bab: L.r.bab || '', via: L.r.via || '' } : null; } } catch (e) { err = err || String(e && e.message).slice(0, 120); }
    return { ms: performance.now() - t0, err, r, html: out.innerHTML.length }; };
  return { norm, ending, bareOf, lessEndings, words, zabt, jumla, jadhr, M };
}
function pageRun(rows) {
  const L = window.__EV || (window.__EV = (new Function('return (' + window.__EV_SRC + ')()'))());
  window.__QISSA_RENDER_SYNC = true;
  const out = [];
  for (const r of rows) { const o = { id: r.id, kind: r.kind, by: r.by, crash: [], empty: [], ms: 0 };
    const note = (lab, x) => { o.ms += x.ms; if (x.err) o.crash.push(lab + ': ' + x.err); };
    if (r.expect && r.expect.verb) { o.kind = 'verb';
      for (const [tag, w] of [['v', r.text], ['b', L.bareOf(r.text)]]) { const j = L.jadhr(w); note('jadhr-' + tag, j); if (!j.err && !j.html) o.empty.push('jadhr-' + tag);
        const want = r.expect.verb || {}; const root = j.r ? String(j.r.root).replace(/\s+/g, ' ').trim() : '';
        o['root_' + tag] = !j.r ? 'silent' : root === want.root ? 'right' : 'wrong'; o['form_' + tag] = !j.r ? 'silent' : !want.form ? 'n/a' : (j.r.form || 'I') === want.form ? 'right' : 'wrong'; o['got_' + tag] = j.r ? root + ' ' + (j.r.form || '') : ''; }
      out.push(o); continue; }
    const want = L.words((r.expect && r.expect.vowelled) || r.text); const n = want.length; o.n = n;
    // typed bare → full mode
    { const z = L.zabt(L.bareOf(r.text), 'full'); note('zabt-full', z); if (!z.err && (!z.words || !z.words.length)) o.empty.push('zabt-full');
      if (z.words && z.words.length === n) { o.fullOk = 0; o.endOk = 0; o.endN = 0; o.miss = []; o.cert = [0, 0]; o.offered = 0; o.tiered = 0;
        z.words.forEach((w, i) => { const a = L.norm(w), b = L.norm(want[i]); if (a === b) o.fullOk++; else if (o.miss.length < 6) o.miss.push(want[i] + '→' + w);
          const t = z.tiers ? z.tiers[i] : ''; if (t) o.tiered++; if (t === 'certain') { o.cert[1]++; if (a === b) o.cert[0]++; } if (a === b || (z.alts && z.alts[i].some(y => L.norm(y) === b))) o.offered++;   /* (v369) the four numbers: (b) certain right / marked, (c) first choice or offered */ const eb = L.ending(want[i]); if (eb) { o.endN++; if (L.ending(w) === eb) o.endOk++; } }); }
      else if (z.words) o.unaligned = [z.words.length, n]; }
    // typed with the book's vowels less the endings → endings mode
    { const z = L.zabt(L.lessEndings(r.text), 'endings'); note('zabt-endings', z); if (!z.err && (!z.words || !z.words.length)) o.empty.push('zabt-endings');
      if (z.words && z.words.length === n) { o.pEndOk = 0; o.pEndN = 0; z.words.forEach((w, i) => { const eb = L.ending(want[i]); if (eb) { o.pEndN++; if (L.ending(w) === eb) o.pEndOk++; } }); } }
    // as the book prints it (every vowel on): the lab must answer, whatever it thinks of the endings
    { const z = L.zabt(r.text, 'endings'); note('zabt-vowelled', z); if (!z.err && (!z.words || !z.words.length)) o.empty.push('zabt-vowelled'); }
    for (const [tag, t] of [['bare', L.bareOf(r.text)], ['vowelled', r.text]]) { const j = L.jumla(t); note('jumla-' + tag, j); if (!j.err && (!j.rows || j.emptyMsg)) o.empty.push('jumla-' + tag); if (tag === 'bare') o.jumlaRows = j.rows; }
    out.push(o); }
  return out;
}
// the input a story never holds: each through the three labs — a defined answer (some HTML, no exception), in bounded time
const ODD = [
  ['no vowels at all', 'ذهب الولد الى المدرسة'], ['partial vowels', 'ذهبَ الولد إلى المدرسةِ'], ['Latin digits and punctuation', 'اشتريت 3 كتب، ثم (رجعت) الى البيت!'],
  ['Arabic digits', 'في الصف ٢٥ طالبا'], ['tatweel', 'الحمـــد لله رب العالميـــن'], ['alif forms', 'أكل إبراهيم آخر ٱلتمر'], ['final ى for ي', 'ذهب على الى القاضى فى المدينة'],
  ['final ه for ة', 'ذهبت فاطمه الى المدرسه'], ['a single word', 'استغفر'], ['a single letter', 'و'], ['40+ words', Array(9).fill('ذهب الولد الى المدرسة ثم رجع').join(' ')],
  ['two sentences in one input', 'جاء زيد. ذهب عمرو.'], ['a question mark', 'هل جاء زيد؟'], ['an English word inside', 'قال الاستاذ hello للطلاب'], ['a Turkish word inside', 'كتاب güzel جدا'],
  ['leading and trailing spaces', '   جاء زيد   '], ['Qurʾānic marks', 'ٱلْحَمْدُ لِلَّهِ رَبِّ ٱلْعَٰلَمِينَ ۝ مَٰلِكِ يَوْمِ ٱلدِّينِ ۚ'], ['only Latin', 'hello world'], ['only punctuation', '؟!…'], ['empty', ''], ['a line break inside', 'جاء زيد\nوذهب عمرو'],
  ['a tab and double spaces', 'جاء\tزيد  اليوم'], ['zero-width and directional marks', 'جاء‏ زيد‌ اليوم‎'], ['diacritics only', 'َُِ'], ['a very long word', 'ا'.repeat(80)],
];
function pageOdd(ODD) {
  const L = window.__EV || (window.__EV = (new Function('return (' + window.__EV_SRC + ')()'))()); window.__QISSA_RENDER_SYNC = true; const out = [];
  for (const [name, text] of ODD) { const o = { name, bad: [], ms: 0 };
    for (const [lab, f] of [['zabt-full', () => L.zabt(text, 'full')], ['zabt-endings', () => L.zabt(text, 'endings')], ['jumla', () => L.jumla(text)], ['jadhr', () => L.jadhr(text)]]) {
      let x; try { x = f(); } catch (e) { o.bad.push(lab + ' threw outside its render: ' + String(e.message).slice(0, 80)); continue; }
      o.ms = Math.max(o.ms, x.ms); if (x.err) o.bad.push(lab + ': ' + x.err); else if (!x.html) o.bad.push(lab + ': nothing drawn'); if (x.ms > 3000) o.bad.push(lab + ': ' + Math.round(x.ms) + ' ms'); }
    out.push(o); }
  return out;
}
// the generator against the ṣarf books' printed verb forms
function pageTasrif(PK) {
  const B = s => String(s || '').normalize('NFC'); const bare = s => B(s).replace(/[ً-ْٰ]/g, '');
  const FORM = [[/^فَع[َُِ]لَ /, 'I'], [/^فَعَّلَ/, 'II'], [/^فَاعَلَ/, 'III'], [/^أَفْعَلَ/, 'IV'], [/^تَفَعَّلَ/, 'V'], [/^تَفَاعَلَ/, 'VI'], [/^[اٱ]ِ?نْفَعَلَ/, 'VII'], [/^[اٱ]ِ?فْتَعَلَ/, 'VIII'], [/^[اٱ]ِ?فْعَلَّ/, 'IX'], [/^[اٱ]ِ?سْتَفْعَلَ/, 'X']];
  const BAB = { 'فَعَلَ يَفْعُلُ': 1, 'فَعَلَ يَفْعِلُ': 2, 'فَعَلَ يَفْعَلُ': 3, 'فَعِلَ يَفْعَلُ': 4, 'فَعُلَ يَفْعُلُ': 5, 'فَعِلَ يَفْعِلُ': 6 };
  const norm = w => B(w).replace(/ـ/g, '').replace(/[أإآٱ]/g, 'ا').replace(/ْ/g, '').replace(/َ?ٰ/g, 'َ').replace(/ى/g, 'ي').normalize('NFC');
  const kf = c => c.replace(/^ا[َُِ]/, 'ا');   /* the first alif's own vowel is a convention of the print (اِسْتَخْرَجَ ~ اسْتَخْرَجَ) */
  const all = o => { const s = new Set(); const walk = x => { if (typeof x === 'string') x.split(/[\s\/،,—-]+/).forEach(y => { if (/[ً-ْ]/.test(y)) s.add(norm(y)); }); else if (Array.isArray(x)) x.forEach(walk); else if (x && typeof x === 'object') Object.values(x).forEach(walk); }; walk(o); return s; };
  const moods = c => { const o = [c]; if (/ُ$/.test(c)) { o.push(c.replace(/ُ$/, 'َ'), c.replace(/ُ$/, '')); } if (/ُونَ$/.test(c)) o.push(c.replace(/ُونَ$/, 'ُوا')); if (/َوْنَ$|َونَ$/.test(c)) o.push(c.replace(/نَ$/, 'ا')); if (/َانِ$/.test(c)) o.push(c.replace(/َانِ$/, 'َا')); if (/ِينَ$/.test(c)) o.push(c.replace(/ِينَ$/, 'ِي')); if (/َيْنَ$|َينَ$/.test(c)) o.push(c.replace(/نَ$/, '')); return o; };
  const res = { n: 0, exact: 0, mood: 0, miss: 0, skipped: 0, by: {}, misses: [], threw: [] }; const seen = new Set(); const cache = new Map();
  for (const id of PK) { const st = STORIES.find(s => s.id === id); if (!st) continue; const G = st.glossary || {}, Mo = st.morph || {};
    st.chapters.forEach(ch => ch.sentences.forEach(sn => sn.tokens.forEach(t => { if (t.pos !== 'verb' || !t.lex) return; const m = Mo[t.lex], g = G[t.lex]; if (!m || !g || !g.root) return;
      const surf = norm(String(t.s.full).replace(/[«»،.:!؟؛*"]/g, '')); const key = t.lex + '|' + surf; if (seen.has(key)) return; seen.add(key);
      const wz = B(m.wazn || ''); const form = (FORM.find(x => x[0].test(wz)) || [])[1]; const letters = String(g.root).replace(/[^ء-ي]/g, '');
      if (!form || letters.length !== 3) { res.skipped++; return; }
      const bab = form === 'I' ? (BAB[wz.split(/\s+/).slice(0, 2).join(' ')] || 0) : 1; if (form === 'I' && !bab) { res.skipped++; return; }
      const ck = letters + '|' + form + '|' + bab; let P = cache.get(ck);
      if (P === undefined) { P = null; try { if (conjState.lab !== 'sarf' || !document.getElementById('conjOut')) { conjState.lab = 'sarf'; openConjugator(); }
          conjState.root = letters; conjState.form = form; conjState.bab = bab; conjState.mulhaq = null; conjState.known = null; const cls = conjClass(); const out = document.getElementById('conjOut');
          if (cls.err) P = { no: 'class:' + cls.err, type: '?' };
          else { out.innerHTML = ''; renderConjOut(); const s = new Set(); out.querySelectorAll('td, .ts-chip, [lang=ar], b').forEach(el => String(el.textContent || '').split(/[\s\/،,:—-]+/).forEach(y => { if (/[ً-ْ]/.test(y)) s.add(kf(norm(y))); }));
            const type = cls.type || (cls.x ? 'x' : '?'); if (out.querySelector('p.empty') || s.size < 20) P = { no: 'not conjugated', type }; else { const s2 = new Set(); s.forEach(c => moods(c).forEach(x => s2.add(kf(norm(x))))); P = { s, s2, type }; } }
          } catch (e) { res.threw.push(ck + ': ' + String(e.message).slice(0, 80)); P = { no: 'threw', type: '?' }; } cache.set(ck, P); }
      // the printed form less what is no part of the cell: a joined وَ / فَ / لَ / سَ, an object pronoun
      const cands = [surf]; const p1 = surf.replace(/^[وف]َ/, ''); if (p1 !== surf) cands.push(p1); for (const c of [...cands]) { const c2 = c.replace(/^(?:لَ|لِ|سَ)/, ''); if (c2 !== c) cands.push(c2); }
      for (const c of [...cands]) { const c3 = c.replace(/(?:هُ|هَا|هُمْ?|هُمَا|هُنَّ|كَ|كِ|كُمْ?|كُمَا|نِي|نَا|هِ|هِمْ?)$/, ''); if (c3 !== c && c3.length >= 4) cands.push(c3); }
      res.n++; const k = (P.type || '?') + ' · ' + form; const by = res.by[k] || (res.by[k] = { n: 0, exact: 0, mood: 0, miss: 0 }); by.n++;
      const K = cands.map(kf);
      if (P.s && K.some(c => P.s.has(c))) { res.exact++; by.exact++; }
      else if (P.s2 && K.some(c => P.s2.has(c) || P.s2.has(c.replace(/[َُِ]$/, '')))) { res.mood++; by.mood++; }
      else { res.miss++; by.miss++; if (res.misses.length < 400) res.misses.push([id, t.lex, letters, form, bab, B(t.s.full), P.no || '']); } }))); }
  return res;
}

async function openPage(file) {
  const { chromium } = require('playwright-core');
  const c = [process.env.CHROMIUM_PATH, '/opt/pw-browsers/chromium-1194/chrome-linux/chrome', '/usr/bin/chromium', '/usr/bin/google-chrome'].find(p => p && fs.existsSync(p));
  const browser = await chromium.launch({ executablePath: c }); const page = await browser.newPage(); const errs = [];
  page.on('pageerror', e => errs.push(String(e)));
  await page.addInitScript(() => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} });
  await page.goto('file://' + file); await page.waitForFunction(() => typeof window.__qissaBootedAt === 'number' && typeof STORIES !== 'undefined' && STORIES.length > 10, null, { timeout: 300000 }); page.setDefaultTimeout(0);
  return { browser, page, errs };
}
const pick = recs => recs.filter(r => r.expect && (r.expect.vowelled || r.expect.verb));   // the vowelling and the taṣrīf halves: the records that carry them
function loadSet(by) { return pick(fs.readFileSync(SET, 'utf8').split('\n').filter(l => l.trim()).map(l => JSON.parse(l)).filter(r => !by || r.by === by)); }
// the whole evaluation on a page that is already open (the smoke suite calls this with its own page)
async function evalTyped(page, rows) {
  await page.evaluate(src => { window.__EV_SRC = src; window.__EV = null; }, pageLib.toString());
  const res = []; for (let i = 0; i < rows.length; i += 40) res.push(...await page.evaluate(pageRun, rows.slice(i, i + 40)));
  const odd = await page.evaluate(pageOdd, ODD);
  const S = { sentences: 0, words: 0, fullOk: 0, endOk: 0, endN: 0, pEndOk: 0, pEndN: 0, certOk: 0, certN: 0, offered: 0, tiered: 0, unaligned: 0, crashes: 0, empties: 0, ms: 0, verbs: 0, root_v: 0, form_v: 0, root_b: 0, form_b: 0, silent_v: 0, silent_b: 0, byKind: {}, slowest: 0 };
  for (const o of res) { S.crashes += o.crash.length; S.empties += o.empty.length; S.ms += o.ms; S.slowest = Math.max(S.slowest, o.ms);
    if (o.kind === 'verb') { S.verbs++; for (const t of ['v', 'b']) { if (o['root_' + t] === 'right') S['root_' + t]++; if (o['form_' + t] === 'right') S['form_' + t]++; if (o['root_' + t] === 'silent') S['silent_' + t]++; } continue; }
    S.sentences++; const K = S.byKind[o.kind] || (S.byKind[o.kind] = { sentences: 0, words: 0, fullOk: 0, endOk: 0, endN: 0, pEndOk: 0, pEndN: 0 }); K.sentences++;
    if (o.unaligned) { S.unaligned++; continue; }
    if (typeof o.fullOk === 'number') { S.words += o.n; S.fullOk += o.fullOk; S.endOk += o.endOk; S.endN += o.endN; K.words += o.n; K.fullOk += o.fullOk; K.endOk += o.endOk; K.endN += o.endN; }
    if (o.cert) { S.certOk += o.cert[0]; S.certN += o.cert[1]; S.offered += o.offered; S.tiered += o.tiered; }
    if (typeof o.pEndOk === 'number') { S.pEndOk += o.pEndOk; S.pEndN += o.pEndN; K.pEndOk += o.pEndOk; K.pEndN += o.pEndN; } }
  S.odd = { cases: odd.length, bad: odd.filter(o => o.bad.length).map(o => [o.name, o.bad]), slowest: Math.round(Math.max(...odd.map(o => o.ms))) };
  S.msPerSentence = Math.round(10 * S.ms / Math.max(1, res.length)) / 10; S.ms = Math.round(S.ms); S.slowest = Math.round(S.slowest);
  return { summary: S, rows: res, odd };
}
const pct = (a, b) => b ? (100 * a / b).toFixed(2) + ' %' : '—';
function report(S) {
  const L = [];
  L.push(`typed sentences: ${S.sentences} (+${S.verbs} verb cells) — crashes ${S.crashes}, empty answers ${S.empties}, sentences the lab re-split ${S.unaligned}`);
  L.push(`  typed bare → full vowels:   words right ${S.fullOk} / ${S.words} = ${pct(S.fullOk, S.words)};  endings right ${S.endOk} / ${S.endN} = ${pct(S.endOk, S.endN)}`);
  L.push(S.tiered ? `  (v369) marked «certain»: right ${S.certOk} / ${S.certN} = ${pct(S.certOk, S.certN)}, coverage ${pct(S.certN, S.words)} of the words;  right as first choice or among those offered ${S.offered} / ${S.words} = ${pct(S.offered, S.words)}` : `  (v369) no certainty tier on this build: every word is shown with one confidence`);
  L.push(`  typed with the book's vowels less the endings → endings right ${S.pEndOk} / ${S.pEndN} = ${pct(S.pEndOk, S.pEndN)}`);
  for (const [k, v] of Object.entries(S.byKind)) L.push(`    ${k}: ${v.sentences} sentences — full ${pct(v.fullOk, v.words)}, endings (bare) ${pct(v.endOk, v.endN)}, endings (partial) ${pct(v.pEndOk, v.pEndN)}`);
  L.push(`  verb cells (root finder): vowelled — root ${S.root_v} / ${S.verbs}, form ${S.form_v} / ${S.verbs}, silent ${S.silent_v};  bare — root ${S.root_b} / ${S.verbs}, form ${S.form_b} / ${S.verbs}, silent ${S.silent_b}`);
  L.push(`  input a story never holds: ${S.odd.cases} cases × 4 entry paths — ${S.odd.bad.length} without a defined answer${S.odd.bad.length ? ': ' + JSON.stringify(S.odd.bad.slice(0, 6)) : ''} (slowest ${S.odd.slowest} ms)`);
  L.push(`  time: ${S.msPerSentence} ms per sentence over its five renders (slowest ${S.slowest} ms; total ${S.ms} ms)`);
  return L.join('\n');
}
module.exports = { evalTyped, loadSet, pick, report, pageTasrif, ODD, pct };

if (require.main === module) (async () => {
  const arg = k => { const i = process.argv.indexOf(k); return i > 0 ? process.argv[i + 1] : null; };
  const file = process.env.READER ? path.resolve(process.env.READER) : path.join(ROOT, 'prototype/reader.html');
  const { browser, page, errs } = await openPage(file);
  if (process.argv.includes('--tasrif')) {
    const r = await page.evaluate(pageTasrif, ['tasrif-al-izzi', 'marah-al-arwah', 'min-muqaddimat-al-maqsud']);
    if (process.argv.includes('--json')) console.log(JSON.stringify(r)); else {
      console.log(`the generator against the ṣarf books' printed verb forms (ʿIzzī, Marāḥ, Maqṣūd; root + bāb only): ${r.n} distinct forms — a cell as printed ${r.exact}, a cell in another mood ${r.mood}, NOT derived ${r.miss} (${pct(r.exact + r.mood, r.n)} derived); no form/bāb known ${r.skipped}; threw ${r.threw.length}`);
      Object.entries(r.by).sort().forEach(([k, v]) => console.log(`   ${k.padEnd(14)} ${String(v.exact + v.mood).padStart(4)} / ${String(v.n).padEnd(4)} ${v.miss ? '  missed ' + v.miss : ''}`));
      r.misses.slice(0, +(arg('--show') || 30)).forEach(m => console.log('   MISS', m.join(' | '))); r.threw.slice(0, 10).forEach(t => console.log('   THREW', t)); }
    await browser.close(); process.exit(r.threw.length ? 1 : 0); }
  let rows = loadSet(arg('--by')); if (arg('--limit')) rows = rows.slice(0, +arg('--limit'));
  const R = await evalTyped(page, rows); await browser.close();
  if (arg('--out')) fs.writeFileSync(arg('--out'), JSON.stringify(R, null, 1));
  if (process.argv.includes('--json')) console.log(JSON.stringify(R.summary)); else console.log(report(R.summary));
  if (errs.length) console.error('page errors:', errs.slice(0, 5));
  process.exit(R.summary.crashes || R.summary.empties || R.summary.odd.bad.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
