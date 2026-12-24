// tools/eval_locked_vowel.js — the LOCKED vowelling test (v369-T1) and its DEV-side twin, run through the Zabt lab's own entry path.
//   node tools/eval_locked_vowel.js                    → content/eval/locked_vowel.jsonl: AGGREGATES ONLY (by genre, by error class)
//   node tools/eval_locked_vowel.js --set devside      → content/eval/devside_vowel.jsonl (the calibration side; --rows FILE writes every row)
//   --json FILE  the aggregate numbers · --limit n · --every k (each k-th sentence: the smoke check runs --every 8) · --genre g · --no-jumla (skip the Jumla lab's crash / empty pass) · --floor (exit 1
//   below the pinned floors in content/eval/locked_vowel_floor.json) · READER=<file> another build of the page
// THE LOCKED SET IS NEVER DISPLAYED: this tool prints counts and rates, never a sentence, a word or a miss of it, and `--rows` is refused
// for it. No rule or weight is fitted to it (tools/eval/build_locked_vowel.py says what it is made of).
// Each sentence is typed two ways, as tools/eval_typed_ml.js does: BARE (no vowel) into full mode, and WITH THE SOURCE'S VOWELS less the
// endings into endings mode; then once as printed (the lab must answer). Gold = the source's own vowels; a record's `code` says per word
// what the source wrote (2 the whole word, 1 the stem only, 0 partly): «whole word» and «ending» count code-2 words, «stem» code ≥ 1.
// The four numbers of the v369 target, never blended:
//   (a) crashes, empty answers            (b) of the words the app marks «certain» (word.tier === "certain"), the share that is right —
//   and how many it dares to mark         (c) the right reading is the first choice or among word.alts      (d) the first choice alone.
// The comparison reads a print as a reader does (the v368 rules and four more, all stated in norm below): tatweel dropped, the hamza's
// seat folded, a vowel written ON its long letter moved before it, the dagger alif a fatḥa, the sukūn optional, ى / ي one letter at the
// end; an unmarked «إ» carries its kasra (the Shamela prints), a waṣl alif's dress is no vowel (وَاَلَّذِينَ), the fatḥa before an alif is
// implied where the print leaves it out (دَعاكَ), the muṣḥaf's idghām shadda on a word's FIRST letter is no part of the word (مِن رَّبِّهِمْ).
const fs = require('node:fs');
const path = require('node:path');
const ROOT = path.resolve(__dirname, '..');
const SETS = { locked: 'content/eval/locked_vowel.jsonl', devside: 'content/eval/devside_vowel.jsonl' };
const FLOOR = path.join(ROOT, 'content/eval/locked_vowel_floor.json');

// ---- runs IN THE PAGE --------------------------------------------------------------------------------------------------------------
function pageLib() {
  const norm = w => { let s = String(w || '').normalize('NFC').replace(/ـ/g, '').replace(/[«»،.:!؟؛"()\[\]{}]/g, '').replace(/[ۖ-ۭٓ]/g, '');
    s = s.replace(/إ(?![ً-ِ])/g, 'إِ');
    s = s.replace(/اً/g, 'ًا').replace(/ىً/g, 'ًى');
    s = s.replace(/([ء-ي])اَ/g, '$1َا').replace(/([ء-ي])[ىي]ِ(?![ء-ي])/g, '$1ِي').replace(/([ء-ي])وُ(?![ء-يً-ّ])/g, '$1ُو');
    s = s.replace(/([ء-ي])ا/g, (m, c, i, all) => (c === 'و' && i + 2 === all.length) || c === 'ا' ? m : c + 'َا');
    s = s.replace(/([ً-ْ])ا[َُِ]/g, '$1ا').replace(/^ا[َُِ](?=[ء-ي](?:[ً-ِ]?ّ|ْ|(?![ً-ْ])))/, 'ا');
    s = s.replace(/ٱ/g, 'ا').replace(/[أإآ]/g, 'ا').replace(/ْ/g, '');
    s = s.replace(/ىٰ/g, 'ى').replace(/َ?ٰ/g, 'َ').replace(/ََ/g, 'َ').replace(/ى/g, 'ي');
    s = s.replace(/^([ء-ي])([ً-ِ]?)ّ/, '$1$2');
    return s.normalize('NFC'); };
  /* the ending = the last short vowel or tanwīn on the last letter (under its shadda; a tanwīn's alif / yāʾ after it). A long vowel is no ending. */
  const endA = /(ً)(ّ?)([اي]?)$/, endB = /([ٌ-ِ])(ّ?)$/;
  const ending = w => { const n = norm(w), m = n.match(endA) || n.match(endB); return m ? m[1] : ''; };
  const stem = w => { const n = norm(w); return endA.test(n) ? n.replace(endA, '$2$3') : n.replace(endB, '$2'); };
  const letters = w => norm(w).replace(/[ً-ْٰ]/g, '');
  /* (comparator v2, 2026-12-03, from the DEV-side rows) two prints of one reading:
     liaison — before a word that opens with a waṣl alif one print keeps the sukūn (مِنْ الْ — the Shamela prints), another writes the
     helping vowel (مِنَ الْ، عَنِ الْ، لَهُمُ الْ — the muṣḥaf, the app): the same word. Only the helping vowel itself is forgiven: a kasra,
     the fatḥa of «مِنَ», the ḍamma of ـهُمُ / ـكُمُ / ـتُمُ.
     lightEnd — a gold word that ends in an unmarked letter + alif (إِلا، رَجُلا) left its shadda / tanwīn out: it is not counted. */
  const raw = w => String(w || '').normalize('NFC').replace(/[«»،.:!؟؛"()\[\]{}ـ]/g, '');
  const noEnd = w => /(?:ْ|[ء-ي])$/.test(raw(w));
  const liaison = (g, o, next) => { if (!/^[اٱ]/.test(raw(next))) return false; const G = raw(g), O = raw(o); const v = noEnd(G) && !noEnd(O) ? O : noEnd(O) && !noEnd(G) ? G : ''; if (!v) return false;
    const m = v.match(/([َُِ])$/); if (!m) return false; const bl = v.replace(/[ً-ْٰ]/g, '');
    if (m[1] === 'َ' && !/^[وف]?من$/.test(bl)) return false; if (m[1] === 'ُ' && !/(?:هم|كم|تم)$/.test(bl)) return false;
    return norm(G).replace(/[َُِ]$/, '') === norm(O).replace(/[َُِ]$/, ''); };
  const lightEnd = g => /[ء-هي]ا$/.test(raw(g));
  const bareOf = t => String(t).normalize('NFC').replace(/[ً-ْٰـ]/g, '');
  const lessEndings = t => String(t).normalize('NFC').split(/\s+/).map(w => w.replace(/[ً-ِْ](ّ?)([«»،.:!؟؛]*)$/, '$1$2').replace(/ً(ّ?)(?=[اى][«»،.:!؟؛]*$)/, '$1')).join(' ');   /* the final letter keeps its shadda */
  const words = t => String(t).normalize('NFC').replace(/[«»،.:!؟؛]/g, ' ').trim().split(/\s+/).filter(Boolean);
  const open = lab => { if (conjState.lab !== lab || !document.getElementById(lab === 'dabt' ? 'dabtOut' : 'jumlaOut')) { conjState.lab = lab; openConjugator(); } };
  const zabt = (text, mode) => { open('dabt'); conjState.dabt = text; conjState.dabtMode = mode; conjState.dabtPick = -1; const out = document.getElementById('dabtOut'); out.__v = null; const t0 = performance.now(); let err = null;
    try { renderDabtOut(); } catch (e) { err = String(e && e.message).slice(0, 120); }
    const v = out.__v; return { ms: performance.now() - t0, err, W: v && v.words ? v.words.map(x => ({ o: String(x.out || x.w || ''), t: x.tier || '', a: Array.isArray(x.alts) ? x.alts.map(String) : [], src: String(x.src || ''), rule: String(x.rule || ''), by: x.why369 || '', c: x.c369 || null, was: x.was369 || '' })) : null, emptyMsg: !!out.querySelector('p.empty') }; };
  const jumla = text => { open('jumla'); conjState.jumla = text; const out = document.getElementById('jumlaOut'); const t0 = performance.now(); let err = null;
    try { renderJumlaOut(); } catch (e) { err = String(e && e.message).slice(0, 120); }
    return { ms: performance.now() - t0, err, rows: out.querySelectorAll('.vlist > li').length, emptyMsg: !!out.querySelector('p.empty') }; };
  return { norm, ending, stem, letters, bareOf, lessEndings, words, zabt, jumla, liaison, lightEnd };
}
function pageRun(arg) {
  const L = window.__LV || (window.__LV = (new Function('return (' + window.__LV_SRC + ')()'))());
  window.__QISSA_RENDER_SYNC = true;
  const out = [];
  for (const r of arg.rows) { const o = { id: r.id, g: r.genre, crash: 0, empty: 0, ms: 0, msBare: 0, w: [] };
    const gold = L.words(r.text), code = String(r.code || ''), n = gold.length; o.n = n;
    const note = x => { o.ms += x.ms; if (x.err) o.crash++; };
    { const z = L.zabt(L.bareOf(r.text), 'full'); note(z); o.msBare = z.ms; if (!z.err && (!z.W || !z.W.length)) o.empty++;
      if (z.W && z.W.length === n) z.W.forEach((x, i) => { let c = +code[i] || 0; const g = gold[i], a = L.norm(x.o), b = L.norm(g);
          if (L.lightEnd(g)) c = 0;   /* «إِلا»، «رَجُلا»: the print left the last mark out */
          const lia = !(a === b) && i + 1 < n && L.liaison(g, x.o, gold[i + 1]);
          const ok = a === b || lia, sOk = L.stem(x.o) === L.stem(g), eg = L.ending(g), eOk = eg ? (lia || L.ending(x.o) === eg) : null;
          const cls = ok ? '' : !/[ً-ْ]/.test(x.o) ? 'left bare' : L.letters(x.o) !== L.letters(g) ? 'letters' : sOk ? 'ending only' : (eOk === false ? 'stem and ending' : 'stem');
          const off = ok || x.a.some(y => L.norm(y) === b);
          const row = { c, ok, sOk, e: eg ? (eOk ? 1 : 0) : -1, t: x.t, off, cls, src: x.src, rule: x.rule, by: x.by, na: x.a.length };
          if (arg.keep) { row.g = g; row.o = x.o; row.a = x.a; row.cx = x.c; row.was = x.was; if (x.c) { const q = y => y ? (L.norm(y) === b ? 1 : 0) : -1; row.cok = q(x.c.C); row.emok = q(x.c.EM); row.ceok = q(x.c.CE); row.csok = L.stem(x.c.C) === L.stem(g); row.ce = eg ? (L.ending(x.c.C) === eg ? 1 : 0) : -1; row.coff = row.cok === 1 || (x.c.alts || []).some(y => L.norm(y) === b); } }
          o.w.push(row); });
      else if (z.W) o.unaligned = 1; }
    { const z = L.zabt(L.lessEndings(r.text), 'endings'); note(z); if (!z.err && (!z.W || !z.W.length)) o.empty++;
      if (z.W && z.W.length === n) { o.pe = [0, 0]; if (arg.keep) o.pw = [];
        z.W.forEach((x, i) => { if ((+code[i] || 0) < 2 || L.lightEnd(gold[i])) return; const eg = L.ending(gold[i]); const lia = y => i + 1 < n && L.liaison(gold[i], y, gold[i + 1]);
          if (eg) { o.pe[1]++; const ok = L.ending(x.o) === eg || lia(x.o); if (ok) o.pe[0]++; if (arg.keep && x.c && x.c.keys) o.pw.push({ keys: x.c.keys, rel: x.c.rel, eok: ok ? 1 : 0, cok: (L.ending(x.c.C) === eg || lia(x.c.C)) ? 1 : 0, g: gold[i], o: x.o, C: x.c.C }); } }); } }
    { const z = L.zabt(r.text, 'endings'); note(z); if (!z.err && (!z.W || !z.W.length)) o.empty++; }
    if (arg.jumla) for (const t of [L.bareOf(r.text), r.text]) { const j = L.jumla(t); note(j); if (!j.err && (!j.rows || j.emptyMsg)) o.empty++; }
    out.push(o); }
  return out;
}

async function openPage(file) {
  const { chromium } = require('playwright-core');
  const c = [process.env.CHROMIUM_PATH, '/opt/pw-browsers/chromium-1194/chrome-linux/chrome', '/usr/bin/chromium', '/usr/bin/google-chrome'].find(p => p && fs.existsSync(p));
  const browser = await chromium.launch({ executablePath: c }); const page = await browser.newPage(); const errs = [];
  page.on('pageerror', e => errs.push(String(e)));
  await page.addInitScript(() => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} });
  await page.goto('file://' + file, { timeout: 300000 }); await page.waitForFunction(() => typeof window.__qissaBootedAt === 'number' && typeof STORIES !== 'undefined' && STORIES.length > 10, null, { timeout: 300000 }); page.setDefaultTimeout(0);
  return { browser, page, errs };
}
function loadSet(name, genre, file) { return fs.readFileSync(file || path.join(ROOT, SETS[name]), 'utf8').split('\n').filter(l => l.trim()).map(l => JSON.parse(l)).filter(r => !genre || r.genre === genre); }
const Z = () => ({ sentences: 0, unaligned: 0, crashes: 0, empties: 0, words: 0, whole: [0, 0], stem: [0, 0], ending: [0, 0], pEnding: [0, 0], offered: [0, 0], tier: { certain: [0, 0], likely: [0, 0], open: [0, 0], none: [0, 0] }, cls: {}, ms: 0, msBare: 0 });
function summarise(res) {
  const S = Z(); S.byGenre = {}; S.bySrc = {};
  for (const o of res) { const G = S.byGenre[o.g] || (S.byGenre[o.g] = Z());
    for (const T of [S, G]) { T.sentences++; T.crashes += o.crash; T.empties += o.empty; T.ms += o.ms; T.msBare += o.msBare; if (o.unaligned) T.unaligned++; if (o.pe) { T.pEnding[0] += o.pe[0]; T.pEnding[1] += o.pe[1]; }
      for (const w of o.w) { T.words++; if (w.c >= 1) { T.stem[1]++; if (w.sOk) T.stem[0]++; }
        if (w.c < 2) continue; T.whole[1]++; if (w.ok) T.whole[0]++; if (w.e >= 0) { T.ending[1]++; T.ending[0] += w.e; } T.offered[1]++; if (w.off) T.offered[0]++;
        const t = T.tier[w.t || 'none'] || T.tier.none; t[1]++; if (w.ok) t[0]++; if (!w.ok) T.cls[w.cls] = (T.cls[w.cls] || 0) + 1; } }
    for (const w of o.w) { if (w.c < 2) continue; const k = (w.by ? w.by + ' ← ' : '') + w.src + ':' + w.rule; const B = S.bySrc[k] || (S.bySrc[k] = [0, 0]); B[1]++; if (w.ok) B[0]++; } }
  return S;
}
const pct = a => a[1] ? (100 * a[0] / a[1]).toFixed(2) + ' %' : '—';
const frac = a => `${a[0]} / ${a[1]} = ${pct(a)}`;
function report(S, name) {
  const L = []; const line = (T, pad) => {
    L.push(`${pad}(a) crashes ${T.crashes}, empty answers ${T.empties}; sentences the lab re-split ${T.unaligned} of ${T.sentences}`);
    L.push(`${pad}(b) marked «certain»: right ${frac(T.tier.certain)}; coverage ${T.whole[1] ? (100 * T.tier.certain[1] / T.whole[1]).toFixed(2) : '—'} % of ${T.whole[1]} words` + (T.tier.none[1] === T.whole[1] ? '  [this build marks no tier: everything is shown with one confidence]' : `;  «likely» ${frac(T.tier.likely)};  «open» ${frac(T.tier.open)}`));
    L.push(`${pad}(c) right reading is the first choice or among those offered: ${frac(T.offered)}`);
    L.push(`${pad}(d) first choice, typed bare: whole word ${frac(T.whole)};  stem ${frac(T.stem)};  ending ${frac(T.ending)}`);
    L.push(`${pad}    typed with the source's vowels less the endings: ending ${frac(T.pEnding)}`);
    const c = Object.entries(T.cls).sort((a, b) => b[1] - a[1]); L.push(`${pad}    misses by class: ${c.map(([k, v]) => k + ' ' + v).join(' · ') || '—'}`); };
  L.push(`${name} vowelling test — ${S.sentences} sentences, ${S.words} words (${S.whole[1]} with whole-word gold)`);
  line(S, '  ');
  for (const [g, T] of Object.entries(S.byGenre)) { L.push(`  ${g} — ${T.sentences} sentences, ${T.whole[1]} words`); line(T, '      '); }
  L.push(`  time: ${(S.msBare / Math.max(1, S.sentences)).toFixed(1)} ms per bare sentence (full mode); ${(S.ms / Math.max(1, S.sentences)).toFixed(1)} ms over all its renders`);
  return L.join('\n');
}
async function evalLocked(page, rows, opt) {
  await page.evaluate(src => { window.__LV_SRC = src; window.__LV = null; }, pageLib.toString());
  /* QISSA_T369=observe | off | on: the trained pass only watches (the calibration's tap), is switched off (the engine alone), or decides */
  await page.evaluate(m => { if (typeof Tashkil369 !== 'undefined' && m) { Tashkil369.MODE = m === 'off' ? 'on' : m; Tashkil369.OFF = m === 'off'; } }, process.env.QISSA_T369 || '');
  const res = []; for (let i = 0; i < rows.length; i += 40) res.push(...await page.evaluate(pageRun, { rows: rows.slice(i, i + 40), jumla: !!(opt && opt.jumla), keep: !!(opt && opt.keep) }));
  return res;
}
/* (v380) the whole set has no pinned floor today: the one it had was the old GPL prior's (now «floor_v369_gpl_prior», history). Asked for, a floor that is not there is a failure, never a pass. */
function pinned() {
  const F = fs.existsSync(FLOOR) ? JSON.parse(fs.readFileSync(FLOOR, 'utf8')) : {};
  return F.floor && Object.keys(F.floor).length ? F.floor : null;
}
const NOFLOOR = 'no floor is pinned for the whole set (content/eval/locked_vowel_floor.json has no «floor»): it is pinned from the next planned read of the whole set; the suite judges the every-8th subsets (locked8, devside8)';
function floors(S) {
  const F = { floor: pinned() }; if (!F.floor) return [NOFLOOR];
  const bad = [], r = a => a[1] ? 100 * a[0] / a[1] : 0;
  const got = { whole: r(S.whole), stem: r(S.stem), ending: r(S.ending), pEnding: r(S.pEnding), offered: r(S.offered), certain: r(S.tier.certain), coverage: S.whole[1] ? 100 * S.tier.certain[1] / S.whole[1] : 0 };
  for (const k of Object.keys(F.floor)) if (got[k] + 1e-9 < F.floor[k]) bad.push(`${k} ${got[k].toFixed(2)} % is below the pinned floor ${F.floor[k]} %`);
  if (S.crashes || S.empties) bad.push(`crashes ${S.crashes}, empty answers ${S.empties}`);
  return bad;
}
module.exports = { evalLocked, loadSet, summarise, report, floors, pinned, pct };

if (require.main === module) (async () => {
  const arg = k => { const i = process.argv.indexOf(k); return i > 0 ? process.argv[i + 1] : null; };
  const name = arg('--file') ? 'file' : (arg('--set') || 'locked');   /* --file <jsonl>: any set in the same record shape (the calibration side) */
  if (name !== 'file' && !SETS[name]) { console.error('unknown set'); process.exit(2); }
  if (arg('--file') && path.resolve(arg('--file')) === path.join(ROOT, SETS.locked)) { console.error('the locked set is run by its name only'); process.exit(2); }
  if (name === 'locked' && arg('--rows')) { console.error('the locked set is never displayed: --rows is refused for it'); process.exit(2); }
  if (name === 'locked' && process.argv.includes('--floor') && !pinned()) { console.error('FLOOR:', NOFLOOR); process.exit(1); }   /* said BEFORE the set is read: no read is spent on a floor that is not there */
  const file = process.env.READER ? path.resolve(process.env.READER) : path.join(ROOT, 'prototype/reader.html');
  let rows = loadSet(name, arg('--genre'), arg('--file')); if (arg('--every')) rows = rows.filter((x, i) => i % +arg('--every') === 0); if (arg('--limit')) rows = rows.slice(0, +arg('--limit'));   /* --every 8: the smoke check's subset */
  const { browser, page, errs } = await openPage(file);
  const res = await evalLocked(page, rows, { jumla: !process.argv.includes('--no-jumla'), keep: name !== 'locked' && !!arg('--rows') }); await browser.close();
  const S = summarise(res);
  if (arg('--rows')) fs.writeFileSync(arg('--rows'), JSON.stringify(res));
  if (arg('--json')) fs.writeFileSync(arg('--json'), JSON.stringify(S, null, 1));
  console.log(report(S, name === 'locked' ? 'LOCKED' : name === 'file' ? path.basename(arg('--file')) : 'DEV-side'));
  if (process.argv.includes('--src')) Object.entries(S.bySrc).sort((a, b) => b[1][1] - a[1][1]).slice(0, 60).forEach(([k, v]) => console.log('   ', k.padEnd(40), frac(v)));
  if (errs.length) console.error('page errors:', errs.length);
  const bad = process.argv.includes('--floor') && name === 'locked' ? floors(S) : [];
  bad.forEach(b => console.error('FLOOR:', b));
  process.exit(S.crashes || S.empties || bad.length ? 1 : 0);
})().catch(e => { console.error(String(e && e.message || e).slice(0, 300)); process.exit(1); });
