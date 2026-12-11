#!/usr/bin/env node
// tools/eval_typed.js — the held-out TYPED-sentence test (v368; the owner, 2026-12-03: the sentence that is in no story, typed by a user).
//
// Reads content/eval/typed_sentences.jsonl (one JSON object per line; the grammar books' own example sentences, none of them in a story):
//   { id, text, vowelled, source: { book, ledger|file, entry, line }, verse, by,
//     expect: { role: { word, re, not? } | { any },      — the stated role: what the word's iʿrāb line must say (harakāt-free regex)
//               vowelled: "<the book's vowelled form>",   — optional (the vowelling half; agent «ml»)
//               verb: { word, root, bab, form } } }       — optional (the taṣrīf half; agent «ml»)
// and runs each sentence through the path a user's input takes, in the built page:
//   · the Jumla lab: conjState.jumla = <text>; Gen334.drain(null, null, () => jumlaGen367()) — what renderJumlaOut() calls — and reads the
//     rendered cards (each word, its «.murib» line); the role is graded on that printed line, never on an inner function's return;
//   · every sentence twice: BARE of vowels, and as the file holds it (when it carries vowels).
// Reports: crashes and empty answers (must be 0), the stated role right / offered / wrong / silent, time per sentence; then the ROBUSTNESS
// inputs a story never contains (no vowels, partial vowels, digits and punctuation, tatweel, alif forms, ى/ي and ة/ه, one word, 40+ words,
// two sentences, a question mark, Latin words, spaces, Qurʾānic marks): each must give a defined answer — no exception, no empty screen.
// Sections for the vowelling and the taṣrīf halves run only on records that carry expect.vowelled / expect.verb.
//
// usage: node tools/eval_typed.js [--reader FILE] [--json OUT] [--by nahw|ml] [--tasrif]        (CHROMIUM_PATH, NODE_PATH as for the smoke test)
const fs = require('node:fs'), path = require('node:path');
const { chromium } = require('playwright-core');
const ROOT = path.resolve(__dirname, '..');
const arg = k => { const i = process.argv.indexOf(k); return i > 0 ? process.argv[i + 1] : null; };
const READER = path.resolve(arg('--reader') || path.join(ROOT, 'prototype', 'reader.html'));
const recs = fs.readFileSync(path.join(ROOT, 'content', 'eval', 'typed_sentences.jsonl'), 'utf8').split('\n').filter(Boolean).map(l => JSON.parse(l)).filter(r => !arg('--by') || r.by === arg('--by'));
const CHROME = [process.env.CHROMIUM_PATH, '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome', '/usr/bin/chromium'].find(c => c && fs.existsSync(c));
(async () => {
  const b = await chromium.launch({ executablePath: CHROME }); const p = await b.newPage();
  await p.addInitScript(() => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} });
  await p.goto('file://' + READER, { waitUntil: 'load', timeout: 300000 }); await p.waitForFunction(() => typeof STORIES !== 'undefined' && STORIES.length > 10, null, { timeout: 300000 });
  if (process.argv.includes('--prevowel')) await p.evaluate(() => { window.__PREVOWEL = true; });   // an experiment: the Zabt engine vowels the bare sentence first
  const out = await p.evaluate((recs) => {
    const strip = x => String(x || '').normalize('NFC').replace(/[ً-ْٰـۖ-ۭ]/g, '');
    const H = x => strip(x).replace(/[أإآٱ]/g, 'ا').replace(/ى/g, 'ي');
    const lab = text => { const t0 = performance.now(); let h = null, err = null; try { conjState.jumla = text; h = Gen334.drain(null, null, () => jumlaGen367()); } catch (e) { err = String(e && e.message || e).slice(0, 160); }
      const ms = performance.now() - t0; const cards = []; if (h) { const d = new DOMParser().parseFromString('<div>' + h + '</div>', 'text/html'); d.querySelectorAll('li').forEach(li => { const w = li.querySelector('.vw'), m = li.querySelector('.murib'); if (w) cards.push({ w: w.textContent, line: m ? m.textContent : '', tier: li.getAttribute('data-tier') || '', alts: li.getAttribute('data-alts') || '' }); }); }
      return { err, empty: !err && (!h || !cards.length || cards.every(c => !c.line.trim())), cards, ms }; };
    const ROLE = /مبتدا|خبر|فاعل|مفعول|مضاف اليه|مجرور|نعت|صفه|معطوف|بدل|حال|تمييز|ظرف|توكيد|منادي|مستثني|اسم (كان|ان|لا)|محكي|في محل/;
    const grade = (r, cards) => { const E = r.expect && r.expect.role; if (!E) return null; const re = new RegExp(H(E.re || E.any)); const not = E.not ? new RegExp(H(E.not)) : null;
      let lines = cards.map(c => H(c.line)); grade.tier = ''; if (E.word) { const wb = H(E.word).replace(/[^ء-ي]/g, ''); const k = cards.findIndex(c => H(c.w).replace(/[^ء-ي]/g, '') === wb); if (k < 0) return 'silent'; lines = [lines[k]]; grade.tier = cards[k].tier || ''; }   // (v369) the tier of the word the book speaks about (Yaqin369: certain / likely / open)
      const hit = lines.find(l => re.test(l) && !(not && not.test(l))); if (hit) return /(^|[ ،])او |يحتمل|وقيل|ويجوز/.test(hit) ? 'offered' : 'right';
      return lines.some(l => ROLE.test(l)) ? 'wrong' : 'silent'; };
    const R = { n: recs.length, runs: {}, crashes: [], empties: [], rows: [] };
    for (const mode of (window.__PREVOWEL ? ['bare', 'bareThenVowelled', 'asHeld'] : ['bare', 'asHeld'])) { const S = { n: 0, right: 0, offered: 0, wrong: 0, silent: 0, ms: 0, worst: 0, graded: 0, certain: 0, certainRight: 0, certainWrong: 0 };
      for (const r of recs) { if (mode === 'asHeld' && !r.vowelled) continue; let text = mode === 'asHeld' ? r.text : strip(r.text); if (mode === 'bareThenVowelled') { try { const v = DabtEngine.vowel(text, 'full'); text = v.words.map(x => x.out || x.w || '').join(' '); } catch (e) {} } const a = lab(text); S.n++; S.ms += a.ms; if (a.ms > S.worst) S.worst = a.ms;
        if (a.err) { R.crashes.push(r.id + ' [' + mode + '] ' + a.err); continue; } if (a.empty) { R.empties.push(r.id + ' [' + mode + '] ' + text.slice(0, 60)); continue; }
        const g = grade(r, a.cards); if (g) { S[g]++; S.graded++; if (grade.tier === 'certain') { S.certain++; if (g === 'right') S.certainRight++; if (g === 'wrong') S.certainWrong++; } R.rows.push([r.id, mode, g, grade.tier]); } }
      S.msPer = S.n ? Math.round(10 * S.ms / S.n) / 10 : 0; S.ms = Math.round(S.ms); S.worst = Math.round(S.worst); S.pct = S.graded ? Math.round(1000 * (S.right + S.offered) / S.graded) / 10 : 0; S.pctFirst = S.graded ? Math.round(1000 * S.right / S.graded) / 10 : 0; R.runs[mode] = S; }   // (v369) of the records that state a role (the vowel-only records are not this half's)
    // ── robustness: input a story never holds — mechanical transforms of the file's own sentences (nothing composed)
    const vow = recs.filter(r => r.vowelled && r.text.split(/\s+/).length >= 4).slice(0, 40).map(r => r.text); const one = vow[0] || 'قَامَ زَيْدٌ';
    const long = vow.slice(0, 12).join(' ').split(/\s+/).slice(0, 48).join(' ');
    const CASES = { noVowels: strip(vow[1] || one), partialVowels: (vow[2] || one).replace(/[ً-ْ](?=[^ً-ْ]*[ً-ْ][^ً-ْ]*$)/, ''), halfVowels: (vow[3] || one).split(/\s+/).map((w, i) => i % 2 ? strip(w) : w).join(' '),
      latinDigitsPunct: (vow[4] || one) + ' 123, (45) - 6.', arabicDigits: (vow[5] || one) + ' ١٢٣', tatweel: (vow[6] || one).replace(/([بتثجحخسشصضطظعغفقكلمنهي])(?=[ً-ْ]?[ء-ي])/, '$1ـ'), alifPlain: strip(vow[7] || one).replace(/[أإآٱ]/g, 'ا'), alifWasla: (vow[8] || one).replace(/(^|\s)ال/g, '$1ٱل'),
      yaMaqsura: strip(vow[9] || one).replace(/ي(\s|$)/g, 'ى$1'), taMarbutaHa: strip(vow[10] || one).replace(/ة(\s|$)/g, 'ه$1'), singleWord: (vow[11] || one).split(/\s+/)[0], singleBare: strip((vow[12] || one).split(/\s+/)[0]), fortyEightWords: long, longBare: strip(long),
      twoSentences: (vow[13] || one) + '. ' + (vow[14] || one) + '.', questionMark: (vow[15] || one) + '؟', latinWords: 'hello ' + (vow[16] || one) + ' merhaba dünya', leadingTrailingSpaces: '   ' + (vow[17] || one) + '  \n ', quranicMarks: (vow[18] || one).replace(/\s/, ' ۖ ') + ' ۚ', newlines: (vow[19] || one).replace(/\s/, '\n'),
      empty: '', spacesOnly: '    ', punctuationOnly: '؟ . ،', latinOnly: 'hello world', quotes: '«' + (vow[20] || one) + '»' };
    R.robust = {}; for (const [k, text] of Object.entries(CASES)) { const a = lab(text); const defined = !a.err && (a.cards.length > 0 || !/[ء-ي]/.test(text)); R.robust[k] = { ok: defined, err: a.err, cards: a.cards.length, words: text.trim() ? text.trim().split(/\s+/).length : 0, ms: Math.round(a.ms) }; }
    return R;
  }, recs);
  const bad = Object.entries(out.robust).filter(([k, v]) => !v.ok);
  console.log('typed sentences: ' + out.n + ' records (' + recs.filter(r => r.vowelled).length + ' carry vowels)');
  for (const [m, S] of Object.entries(out.runs)) console.log('  ' + m.padEnd(7) + ' n ' + S.n + ' · role right ' + S.right + ' · offered ' + S.offered + ' · wrong ' + S.wrong + ' · silent ' + S.silent + ' · of ' + S.graded + ' records with a stated role: first choice ' + S.pctFirst + ' %, right or offered ' + S.pct + ' % · the stated word shown as CERTAIN ' + S.certain + ' (right ' + S.certainRight + ', wrong ' + S.certainWrong + ') · ' + S.msPer + ' ms / sentence (worst ' + S.worst + ')');
  console.log('  crashes ' + out.crashes.length + ' · empty answers ' + out.empties.length + (out.crashes.length ? ' — ' + out.crashes.slice(0, 5).join(' | ') : '') + (out.empties.length ? ' — ' + out.empties.slice(0, 5).join(' | ') : ''));
  console.log('  robustness: ' + (Object.keys(out.robust).length - bad.length) + ' of ' + Object.keys(out.robust).length + ' inputs give a defined answer' + (bad.length ? ' — FAILED: ' + bad.map(([k, v]) => k + (v.err ? ' (' + v.err + ')' : ' (no cards)')).join(', ') : '') + ' · slowest ' + Math.max(...Object.values(out.robust).map(v => v.ms)) + ' ms');
  // ── (agent «ml») the vowelling and the taṣrīf halves — the records that carry expect.vowelled / expect.verb, through the Zabt and Sarf labs' entry paths
  //    (tools/eval_typed_ml.js, on this same page); `--tasrif` adds the conjugation lab against the ṣarf books' printed verb forms
  let mlBad = 0; { const ML = require('./eval_typed_ml.js'); const rows = ML.pick(recs);
    if (rows.length) { const R2 = await ML.evalTyped(p, rows); console.log(ML.report(R2.summary)); out.ml = R2.summary; mlBad = R2.summary.crashes + R2.summary.empties + R2.summary.odd.bad.length; }
    if (process.argv.includes('--tasrif')) { const tz = await p.evaluate(ML.pageTasrif, ['tasrif-al-izzi', 'marah-al-arwah', 'min-muqaddimat-al-maqsud']); out.tasrif = { n: tz.n, exact: tz.exact, mood: tz.mood, miss: tz.miss, threw: tz.threw.length, by: tz.by };
      console.log('  taṣrīf — the conjugation lab against the ṣarf books\' printed verb forms: ' + (tz.exact + tz.mood) + ' of ' + tz.n + ' drawn (' + ML.pct(tz.exact + tz.mood, tz.n) + '); threw ' + tz.threw.length); mlBad += tz.threw.length; } }
  if (arg('--json')) fs.writeFileSync(path.resolve(arg('--json')), JSON.stringify(out));
  await b.close(); process.exit(out.crashes.length || out.empties.length || bad.length || mlBad ? 1 : 0);
})().catch(e => { console.error('FAIL', e.message); process.exit(2); });
