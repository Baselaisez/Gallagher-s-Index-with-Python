#!/usr/bin/env node
// tools/eval_roles.js — the ROLE test of the typed sentence on text that is in no story (v369-T; the owner, 2026-12-03: «our success rate in
// random sentences that can be given in the future by users has to be %100 … Do not sabotage the trace»).
//
// Gold: content/eval/roles_{train,dev}.jsonl and content/eval/roles_retired369.jsonl — verses of the Qurʾān with the role of each word as an iʿrāb
// book states it («إعراب القرآن الكريم», Dār al-Ṣaḥāba 2006, Shamela 86), parsed into the app's own role classes by tools/eval/roles_parse.py and
// split BY SŪRA by tools/eval/roles_split.py (seed 369). The third tier was LOCKED until 2026-12-11 (locked_roles.jsonl); the owner retired it to a
// development set that day (v371-R: read four times by the whole suite in 24 hours with fixes in between) — `--split retired`, rows allowed.
// The FRESH locked role set is content/eval/locked_roles371.jsonl (v371-R: al-Būṣīrī's Burda, the bayts drawn by seed 371 — tools/eval/roles371_split.py —
// with the roles of «البردة شرحا وإعرابا وبلاغة», Shamela 9779, built once by tools/eval/roles371_build.py): `--split locked`, the same record shape, sums only —
// and only the whole-suite run reads it (the check «v371-R roles»); its open twin is content/eval/roles371_open.jsonl, `--split open371` (a development set). Each verse of 4–25 words is typed into the Jumla lab the way a user's input goes
// (conjState.jumla = text; Gen334.drain(null, null, () => jumlaGen367()) — what renderJumlaOut() calls), BARE of vowels and AS VOWELLED by the
// edition, and every word's printed «.murib» line is read with the reader the story-corpus measure uses.
//
// The four numbers of the target (never blended):
//   (a) crashes, empty answers;
//   (b) of the roles the app shows as CERTAIN (data-tier="certain" on the card), the share that is right — and how many it dares to mark;
//   (c) the right role is the first choice OR among the alternatives offered (the card's data-alts, or «أو …» in the line);
//   (d) the first choice alone. «right» = the book's role; «book-alt» = a role the book itself lists as its «[أو …]» (counted apart).
// Also: word class (noun / verb / particle), the verb's tense, mood and voice, wrong-shown-as-certain, the confusions by class.
//
// THE LOCKED SPLIT IS NEVER DISPLAYED: with --split locked this prints aggregate numbers only (no word, no verse, no id), and --rows is refused.
//
// usage: node tools/eval_roles.js --split dev|retired|train|open371|locked [--reader FILE] [--json OUT] [--rows OUT.jsonl] [--keys] [--with-inapp] [--max N] [--min 4] [--maxw 25] [--modes bare,vowelled]
const fs = require('node:fs'), path = require('node:path');
let chromium = null; try { chromium = require('playwright-core').chromium; } catch (e) {}
const ROOT = path.resolve(__dirname, '..');
const arg = k => { const i = process.argv.indexOf(k); return i > 0 ? process.argv[i + 1] : null; };
const FILES = { train: 'roles_train.jsonl', dev: 'roles_dev.jsonl', retired: 'roles_retired369.jsonl', locked: 'locked_roles371.jsonl', open371: 'roles371_open.jsonl',
  // (v372-DATA) the ḥadīth iʿrāb corpus — four classical books, tools/eval/hadith372_build.py: PARTIAL gold (only the words the author analyses carry a label; the others are typed, not graded).
  // `hadith372` is the LOCKED PROSE TEST (content/eval/locked_hadith372.jsonl): sums only, like `locked`. `hadith372dev` / `hadith372train` may be read.
  hadith372: 'locked_hadith372.jsonl', hadith372dev: 'iarab372_hadith_dev.jsonl', hadith372train: 'iarab372_hadith_train.jsonl',
  // (v372-QWD) the Qurʾān iʿrāb corpus of the same round — the office four classical books state (Ibn Khālawayh, Makkī, the Tibyān, al-Naḥḥās), on the role corpus' verse text:
  // the file lists only the words a book labels; load() spreads each verse to all its words, the unlabelled ones typed, not graded.
  iarab372q: 'iarab372_quran_train.jsonl', iarab372qdev: 'iarab372_quran_dev.jsonl' };
const LOCKED_SPLITS = new Set(['locked', 'hadith372']);
const SOURCE = { hadith372: 'ḥadīth as four classical iʿrāb books quote and analyse it — tools/eval/hadith372_build.py (LOCKED: sums only)', hadith372dev: 'ḥadīth iʿrāb, the DEV draw — tools/eval/hadith372_build.py', hadith372train: 'ḥadīth iʿrāb, the TRAIN draw — tools/eval/hadith372_build.py', iarab372q: 'the Qurʾān as four classical iʿrāb books state the offices — the TRAIN sūras (v372-DATA)', iarab372qdev: 'the Qurʾān as four classical iʿrāb books state the offices — the DEV sūras (v372-DATA)', locked: 'the Burda — Shamela 9779, built by tools/eval/roles371_build.py (LOCKED: sums only)', open371: 'the Burda — Shamela 9779, built by tools/eval/roles371_build.py (the open bayts)' };   // every other split: Shamela 86
// a verse the app already holds (a story, a grammar book's example, the DEV set) is no «sentence in no story»: tools/eval/roles_dedupe.py marks it `inapp`
function load(split, o = {}) { const min = o.min || 4, maxw = o.maxw || 25;
  let recs = fs.readFileSync(path.join(ROOT, 'content', 'eval', FILES[split]), 'utf8').split('\n').filter(Boolean).map(l => JSON.parse(l)).map(r => /^iarab372q/.test(split) ? spread372(r) : r).filter(r => r.n >= min && r.n <= maxw && (!r.inapp || o.withInapp));
  if (o.max && recs.length > o.max) { const step = recs.length / o.max; recs = Array.from({ length: o.max }, (_, i) => recs[Math.floor(i * step)]); }   // an even draw, in the file's order
  return recs; }
/* (v372-QWD) a Qurʾān record of iarab372 lists its labelled words only: every word of the verse gets its place (i = its index in the text), the label where one is stated */
function spread372(r) { const toks = String(r.text || '').split(/\s+/).filter(Boolean); const by = new Map((r.words || []).map(w => [w.i, w]));
  return Object.assign({}, r, { n: toks.length, words: toks.map((t, i) => { const g = by.get(i); return g && g.role ? { i, w: t, cls: g.cls, role: g.role, case: g.case, alt: g.alt } : g && g.cls && g.cls !== 'noun' ? { i, w: t, cls: g.cls } : { i, w: t }; }) }); }
const MAIN = require.main === module;
const SPLIT = MAIN ? (arg('--split') || 'dev') : 'dev';
if (MAIN && !FILES[SPLIT]) { console.error('--split train|dev|retired|open371|locked|hadith372dev|hadith372train|hadith372|iarab372q|iarab372qdev'); process.exit(2); }
if (MAIN && LOCKED_SPLITS.has(SPLIT) && (arg('--rows') || process.argv.includes('--keys'))) { console.error('the locked split is never displayed: --rows / --keys are refused'); process.exit(2); }
const READER = path.resolve((MAIN && arg('--reader')) || path.join(ROOT, 'prototype', 'reader.html'));
const MIN = +((MAIN && arg('--min')) || 4), MAXW = +((MAIN && arg('--maxw')) || 25);
const MODES = ((MAIN && arg('--modes')) || 'bare,vowelled').split(',');
const recs = MAIN ? load(SPLIT, { min: MIN, maxw: MAXW, max: +(arg('--max') || 0), withInapp: process.argv.includes('--with-inapp') }) : [];
const CHROME = [process.env.CHROMIUM_PATH, '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome', '/usr/bin/chromium'].find(c => c && fs.existsSync(c));

// runs in the page: one batch of verses → per-word verdicts (compact)
function pageRun({ recs, modes }) {
  const strip = x => String(x || '').normalize('NFC').replace(/[ً-ْٰـۖ-ۭ]/g, '');
  const H = x => strip(x).replace(/[أإآٱ]/g, 'ا').replace(/ى/g, 'ي');
  const L = x => H(x).replace(/ة/g, 'ه').replace(/[^ء-ي]/g, '');
  const ROLE = [
    ['naib', /نائب (عن )?(ال)?فاعل/], ['mutlaq', /مفعول مطلق|نائب عن المفعول المطلق|نائب عن المصدر/], ['lah', /مفعول (لاجله|له)(?![ا-ي])/], ['maah', /مفعول معه/],
    ['maful', /مفعول (به|اول|ثان)/], ['zarf', /ظرف|مفعول فيه/],
    ['ismKana', /اسم «?(كان|ليس|صار|يكون|تكون|كانت|كانوا|اصبح|امسي|اضحي|ظل|بات|ما زال|لا يزال|ما دام|زال|يزال|دام|ما|لا)»?(?![ا-ي])/],
    ['ismInna', /اسم «?(ان|لكن|كان|لعل|ليت)»?(?![ا-ي])|اسم «?لا»? النافيه للجنس/],
    ['khabarKana', /خبر «?(كان|ليس|صار|يكون|تكون|كانت|كانوا|اصبح|امسي|اضحي|ظل|بات|ما زال|لا يزال|ما دام|زال|يزال|دام|ما)»?(?![ا-ي])/],
    ['khabarInna', /خبر «?(ان|لكن|لعل|ليت|لا)»?(?![ا-ي])/],
    ['mubtada', /(^|[^ال])مبتدا|^مبتدا/], ['khabar', /(^|[ ،؛«])خبر(?![ا-ي])/], ['fail', /(^|[ ،؛«])فاعل(?![ا-ي])/],
    ['mudafIlayh', /مضاف اليه/], ['nat', /(^|[ ،؛])(نعت|صفه)(?![ا-ي])/], ['atf', /معطوف(?!ه)/], ['badal', /(^|[ ،؛])بدل(?![ا-ي])/],
    ['hal', /(^|[ ،؛])حال(?![ا-ي])/], ['tamyiz', /تمييز/], ['tawkid', /(^|[ ،؛])توكيد(?![ا-ي])/], ['munada', /(^|[ ،؛])منادي/], ['mustathna', /(^|[ ،؛])مستثني(?! منه)/],
    ['majrur', /(^|[ ،؛])(اسم )?مجرور/],
  ];
  // the reader of a printed line — the one the story-corpus measure uses (CLAUDE.md «v368-N»), with ONE addition: a hedged office («وَالظَّاهِرُ أَنَّهُ …») is read as the line's first choice
  const read = ar => {
    const b = H(ar).replace(/[.]/g, ' ').replace(/\s+/g, ' ').trim(); const o = { cls: null, sub: null, role: null, mahki: /محكي|مقصود لفظه/.test(b), bare: b };
    let body = b; const pre = b.match(/^(ال)?(واو|فاء|باء|لام|كاف|همزه|سين|تاء)( [^،]*)?،\s*(و)?/); if (pre && b.length > pre[0].length + 3) body = b.slice(pre[0].length);
    const head = body.split(' ').slice(0, 4).join(' ');
    if (/(^| |و)(ال)?فعل( |$)/.test(head) && !/اسم فعل/.test(head)) { o.cls = 'verb'; o.sub = /ماض/.test(body.slice(0, 40)) ? 'madi' : /مضارع/.test(body.slice(0, 40)) ? 'mudari' : /امر/.test(body.slice(0, 40)) ? 'amr' : null; if (/مبني للمجهول|للمفعول|لما لم يسم/.test(body)) o.voice = 'majhul';
      if (o.sub === 'mudari') o.mood = /مجزوم|في محل جزم/.test(body) ? 'jazm' : /منصوب/.test(body) ? 'nasb' : /مرفوع/.test(body) ? 'raf' : null; }
    else if (/(^| |و)(حرف|ادا[هة]|نافي[هة]|ناهي[هة]|جار ومجرور|عاطف[هة]|زائد[هة]|مصدري[هة])( |،|$)/.test(head) && !/^«?[^ ]+»? (اسم|ضمير)/.test(head)) o.cls = 'particle';
    else o.cls = 'noun';
    if (o.cls === 'noun') { const segs = body.split(/[،؛—:]/).map(x => x.trim()).filter(Boolean); let best = null, fb = null;
      for (let si = 0; si < segs.length && !best; si++) { let sg = segs[si].replace(/^«[^»]*»\s*/, ''); if (/^والظاهر انه /.test(sg)) { sg = sg.replace(/^والظاهر انه /, ''); o.hedged = true; }   // «وَالظَّاهِرُ أَنَّهُ فَاعِلٌ»: the line's first choice, said with reserve (the story-corpus reader skips it and counts the word silent)
        if (si > 0 && /^و/.test(sg) && !(o.mahki && /^و(انا|هو|هي|انت|نحن|هم|هما|«)/.test(sg))) continue; let at = 1e9;
        for (const [k, re] of ROLE) { const m = re.exec(sg); if (!m) continue; if (k === 'majrur') { if (!fb) fb = k; continue; } if (m.index < at) { at = m.index; best = k; } }
        if (!best && !fb && /في محل جر ب(?!الاضافه)|في محل جر$/.test(sg)) fb = 'majrur'; if (!best && /بالاضافه/.test(sg)) best = 'mudafIlayh'; }
      o.role = best || fb; }
    // what the line OFFERS beside its first choice: the roles named after «أو» / «يحتمل» / «ويجوز» / «وقيل»
    o.offered = []; const cut = body.search(/(^|[ ،])او |يحتمل|وقيل|ويجوز/); if (cut >= 0) { const tail = body.slice(cut); for (const [k, re] of ROLE) if (re.test(tail) && k !== o.role) o.offered.push(k); }
    return o;
  };
  const SAME = { khabarKana: 'khabar', khabarInna: 'khabar' };
  const eq = (a, e) => a === e || (SAME[a] || a) === (SAME[e] || e);
  const lab = text => { const t0 = performance.now(); let h = null, err = null; try { conjState.jumla = text; h = Gen334.drain(null, null, () => jumlaGen367()); } catch (e) { err = String(e && e.message || e).slice(0, 160); }
    const ms = performance.now() - t0; const cards = []; if (h) { const d = new DOMParser().parseFromString('<div>' + h + '</div>', 'text/html'); d.querySelectorAll('li').forEach(li => { const w = li.querySelector('.vw'), m = li.querySelector('.murib'); if (w) cards.push({ w: w.textContent, line: m ? m.textContent : '', tier: li.getAttribute('data-tier') || (m && m.getAttribute('data-tier')) || null, alts: (li.getAttribute('data-alts') || '').split(',').filter(Boolean), yk: li.getAttribute('data-yk') || '', sk: li.getAttribute('data-sk') || '', guess: li.classList.contains('guess') }); }); }
    return { err, empty: !err && (!h || !cards.length || cards.every(c => !c.line.trim())), cards, ms }; };
  const out = [];
  for (const r of recs) for (const mode of modes) {
    const text = mode === 'bare' ? strip(r.text) : r.text; const a = lab(text); const o = { id: r.id, mode, ms: Math.round(a.ms), n: r.n, err: a.err || null, empty: a.empty, w: [] };
    if (!a.err && !a.empty) {
      // align the cards to the verse's words by their letters (the lab may split or drop a token)
      const G = r.words, C = a.cards; let c = 0; const exact = C.length === G.length;
      for (let g = 0; g < G.length; g++) { const gw = G[g]; let k = -1; if (exact) k = g; else for (let q = c; q < Math.min(C.length, c + 3); q++) if (L(C[q].w) === L(gw.w)) { k = q; break; }
        if (k < 0) { if (gw.cls) o.w.push({ i: gw.i, v: 'unaligned', g: gw.cls === 'noun' ? gw.role : gw.cls }); continue; } c = k + 1;
        if (!gw.cls) continue; const card = C[k], rd = read(card.line); const tier = card.tier || 'none';
        const row = { i: gw.i, gc: gw.cls, ac: rd.cls, tier, guess: card.guess ? 1 : 0 }; if (card.yk) { row.yk = card.yk; row.sk = card.sk; }
        if (gw.cls === 'noun') { row.g = gw.role; row.a = rd.role || null; const offered = rd.offered.concat(card.alts);
          const fusedOk = gw.jm && /جر/.test(rd.bare);      // «جار ومجرور» in one word: a ḥarf jarr with its pronoun, or a majrūr noun
          row.v = (rd.role && eq(rd.role, gw.role)) || (gw.role === 'majrur' && fusedOk) ? 'right' : (rd.role && (gw.alt || []).some(x => eq(rd.role, x))) ? 'bookalt' : offered.some(x => eq(x, gw.role)) ? 'offered' : (!rd.role ? 'silent' : 'wrong'); }
        else if (gw.cls === 'verb') { row.v = rd.cls === 'verb' ? 'right' : 'wrong'; if (rd.cls === 'verb') { if (gw.sub) row.sub = rd.sub === gw.sub ? 1 : 0; if (gw.mood) row.mood = rd.mood === gw.mood ? 1 : rd.mood ? 0 : -1; row.voice = (gw.voice || 'malum') === (rd.voice || 'malum') ? 1 : 0; row.gv = gw.voice || 'malum'; } }
        else row.v = rd.cls === 'particle' ? 'right' : 'wrong';
        o.w.push(row); }
    }
    out.push(o);
  }
  return out;
}

// the sums of a run: per mode — crashes, empties, the roles (first / the book's alternative / offered / wrong / silent), by tier, by role, the confusions
function summarize(all, modes) { const M = {};
  for (const mode of modes) {
    const S = { n: 0, crash: 0, empty: 0, ms: 0, worst: 0, unaligned: 0, cls: { n: 0, right: 0 }, noun: { n: 0, right: 0, bookalt: 0, offered: 0, wrong: 0, silent: 0, clsWrong: 0 }, verb: { n: 0, right: 0, subN: 0, sub: 0, moodN: 0, mood: 0, moodSilent: 0, voiceN: 0, voice: 0, passN: 0, pass: 0 }, particle: { n: 0, right: 0 },
      tier: {}, byRole: {}, confusion: {}, certRole: { n: 0, right: 0 }, certWord: { n: 0, right: 0 }, certOther: 0 };
    for (const o of all) { if (o.mode !== mode) continue; S.n++; S.ms += o.ms; if (o.ms > S.worst) S.worst = o.ms; if (o.err) { S.crash++; continue; } if (o.empty) { S.empty++; continue; }
      for (const w of o.w) { if (w.v === 'unaligned') { S.unaligned++; continue; } S.cls.n++; if (w.gc === w.ac) S.cls.right++;
        if (w.tier === 'certain') { const ok = w.gc === 'noun' ? (w.v === 'right' || w.v === 'bookalt') : w.gc === w.ac && (w.gc !== 'verb' || (w.sub !== 0 && (w.mood == null || w.mood === 1))); S.certWord.n++; if (ok) S.certWord.right++;   // every graded word shown as certain: its reading (class; a noun's office; a verb's tense / voice and mood) right
          if (w.gc === 'noun') { if (w.ac === 'noun' && w.a) { S.certRole.n++; if (ok) S.certRole.right++; } else S.certOther++; } }   // an OFFICE named and shown as certain · a noun shown, as certain, as a verb / a particle / with no office
        if (w.gc === 'noun') { const N = S.noun; N.n++; N[w.v]++; if (w.ac !== 'noun' && !(w.v === 'right')) N.clsWrong++;
          const T = S.tier[w.tier] = S.tier[w.tier] || { n: 0, right: 0, bookalt: 0, offered: 0, wrong: 0, silent: 0 }; T.n++; T[w.v]++;
          const BR = S.byRole[w.g] = S.byRole[w.g] || { n: 0, right: 0, bookalt: 0, offered: 0, wrong: 0, silent: 0 }; BR.n++; BR[w.v]++;
          if (w.v === 'wrong' || w.v === 'offered') { const k = w.g + ' → ' + (w.ac !== 'noun' ? '(' + w.ac + ')' : w.a); S.confusion[k] = (S.confusion[k] || 0) + 1; } }
        else if (w.gc === 'verb') { const V = S.verb; V.n++; if (w.v === 'right') V.right++; if (w.sub != null) { V.subN++; V.sub += w.sub; } if (w.mood != null) { V.moodN++; if (w.mood === 1) V.mood++; if (w.mood === -1) V.moodSilent++; } if (w.voice != null) { V.voiceN++; V.voice += w.voice; if (w.gv === 'majhul') { V.passN++; V.pass += w.voice; } } }
        else { S.particle.n++; if (w.v === 'right') S.particle.right++; } } }
    S.msPer = S.n ? Math.round(S.ms / S.n) : 0;
    const C = S.tier.certain || { n: 0, right: 0, bookalt: 0, wrong: 0, offered: 0, silent: 0 }, N = S.noun;
    S.four = { certRoleN: S.certRole.n, certRoleRight: S.certRole.right, certWordN: S.certWord.n, certWordRight: S.certWord.right, certOther: S.certOther, graded: S.cls.n, crash: S.crash, empty: S.empty, n: N.n, first: N.right, firstOrBook: N.right + N.bookalt, rightOrOffered: N.right + N.bookalt + N.offered, wrong: N.wrong, silent: N.silent, certainN: C.n, certainRight: C.right + C.bookalt, wrongCertain: C.wrong + C.offered, silentCertain: C.silent };
    M[mode] = S; }
  return M; }

if (MAIN) (async () => {
  const b = await chromium.launch({ executablePath: CHROME }); const p = await b.newPage();
  await p.addInitScript(() => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} });
  await p.goto('file://' + READER, { waitUntil: 'load', timeout: 300000 }); await p.waitForFunction(() => typeof STORIES !== 'undefined' && STORIES.length > 10, null, { timeout: 300000 });
  if (process.argv.includes('--keys')) await p.evaluate(() => { window.__QISSA_YQ_KEYS = 1; });   // the calibration cell of each word (data-yk / data-sk), for tools/eval/roles_calibrate.py — train / dev only
  const all = []; const B = 40;
  for (let i = 0; i < recs.length; i += B) { const part = await p.evaluate(pageRun, { recs: recs.slice(i, i + B), modes: MODES }); all.push(...part); }
  await b.close();
  const pct = (a, n) => n ? (Math.round(1000 * a / n) / 10).toFixed(1) + ' %' : '—';
  const R = { split: SPLIT, verses: recs.length, words: recs.reduce((s, r) => s + r.n, 0), modes: summarize(all, MODES) };

  console.log('roles · split ' + SPLIT + ' · ' + R.verses + ' verses of ' + MIN + '–' + MAXW + ' words (' + R.words + ' words) · source: ' + (SOURCE[SPLIT] || 'Shamela 86, parsed by tools/eval/roles_parse.py'));
  for (const [mode, S] of Object.entries(R.modes)) { const N = S.noun, V = S.verb;
    console.log('  [' + mode + '] (a) crashes ' + S.crash + ' · empty ' + S.empty + ' · ' + S.msPer + ' ms / verse (worst ' + S.worst + ') · gold words not found in the answer ' + S.unaligned);
    console.log('    roles (nouns with a stated office) n ' + N.n + ' · (d) first choice right ' + N.right + ' = ' + pct(N.right, N.n) + ' (+ the book\'s own alternative ' + N.bookalt + ' → ' + pct(N.right + N.bookalt, N.n) + ') · (c) right or offered ' + (N.right + N.bookalt + N.offered) + ' = ' + pct(N.right + N.bookalt + N.offered, N.n) + ' · wrong ' + N.wrong + ' · silent ' + N.silent);
    const tiers = Object.entries(S.tier).map(([t, T]) => t + ': n ' + T.n + ' right ' + (T.right + T.bookalt) + ' = ' + pct(T.right + T.bookalt, T.n) + ' wrong ' + T.wrong + ' silent ' + T.silent + ' offered ' + T.offered).join(' | ');
    console.log('    (b) by tier — ' + tiers); { const C = S.tier.certain || { n: 0, right: 0, bookalt: 0, wrong: 0, offered: 0, silent: 0 };
      console.log('    (b) CERTAIN, strict — every word that has an office in the book and is shown as certain: ' + (C.right + C.bookalt) + ' of ' + C.n + ' right = ' + pct(C.right + C.bookalt, C.n) + ' · coverage ' + pct(C.n, N.n) + ' of the roles · WRONG SHOWN AS CERTAIN ' + (C.n - C.right - C.bookalt) + ' (another office ' + (C.wrong + C.offered) + ', no office / read as a verb or a particle ' + C.silent + ')'); }
    console.log('    (b) CERTAIN — every graded word shown as certain (class; a noun\'s office; a verb\'s tense, voice, mood): ' + S.certWord.right + ' of ' + S.certWord.n + ' right = ' + pct(S.certWord.right, S.certWord.n) + ' · coverage ' + pct(S.certWord.n, S.cls.n) + ' of the words');
    console.log('    word class right ' + S.cls.right + ' of ' + S.cls.n + ' = ' + pct(S.cls.right, S.cls.n) + ' · verbs read as verbs ' + V.right + ' of ' + V.n + ' = ' + pct(V.right, V.n) + ' · tense ' + pct(V.sub, V.subN) + ' · mood ' + V.mood + ' of ' + V.moodN + ' = ' + pct(V.mood, V.moodN) + ' (silent ' + V.moodSilent + ') · voice ' + pct(V.voice, V.voiceN) + ' (passives ' + V.pass + ' of ' + V.passN + ') · particles ' + S.particle.right + ' of ' + S.particle.n + ' = ' + pct(S.particle.right, S.particle.n));
    console.log('    by role: ' + Object.entries(S.byRole).sort((a, b) => b[1].n - a[1].n).map(([k, x]) => k + ' ' + (x.right + x.bookalt) + '/' + x.n).join(' · '));
    console.log('    largest confusions (gold → shown): ' + Object.entries(S.confusion).sort((a, b) => b[1] - a[1]).slice(0, 14).map(([k, n]) => k + ' ' + n).join(' · ')); }
  if (arg('--json')) fs.writeFileSync(path.resolve(arg('--json')), JSON.stringify(R));
  if (arg('--rows')) fs.writeFileSync(path.resolve(arg('--rows')), all.map(o => JSON.stringify(o)).join('\n') + '\n');
  const bad = Object.values(R.modes).reduce((s, S) => s + S.crash + S.empty, 0); process.exit(bad ? 1 : 0);
})().catch(e => { console.error('FAIL', e.message); process.exit(2); });
module.exports = { load, pageRun, summarize };
