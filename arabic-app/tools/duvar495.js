#!/usr/bin/env node
/* (v495-OYN) Which of the notes' «classic mistakes», of the books' own examples and of the catechism's questions quote the Qurʾān. The stories' verses are known by
   content/rules/verse_sentences.json; these texts stand in the notes and the banks, with no id there. A mistake whose right side is a verse is not asked at all
   (its wrong side would be an altered verse); a catechism question that quotes one is answered quietly. The rule is verse_sentences.py's own: three words in a
   row, letter for letter without vowels, in one sūra, or a text of two words that both stand so. Only fingerprints are kept, no text.

     . env; node tools/duvar495.js --quran quran_bare.jsonl     read every text again and write Duvar495.AY into prototype/reader.html
   It writes Duvar495.SH too: the chapters that hold a conditional which one particle alone can fill (gShart), so that the tap need not read the shelf.
   A new note, bank or story: run it again (after verse_sentences.py). tools/smoke_test.js («v495-OYN») compares with the verses the shelf itself holds. */
const fs = require('fs'), path = require('path'); let pw; try { pw = require('playwright-core'); } catch (e) { pw = require('playwright'); }
const PAGE = path.resolve(__dirname, '..', 'prototype', 'reader.html'), q = process.argv[process.argv.indexOf('--quran') + 1];
if (!process.argv.includes('--quran') || !q) { console.error('usage: duvar495.js --quran quran_bare.jsonl'); process.exit(2); }
const words = s => String(s).normalize('NFC').split(/\s+/).map(w => w.replace(/[\u0670\u064B-\u065F\u0640\u06D6-\u06ED]/g, '').replace(/[أإآٱ]/g, 'ا').replace(/ى/g, 'ي').replace(/ؤ/g, 'و').replace(/ئ/g, 'ي').replace(/ة/g, 'ه').replace(/[^\u0621-\u064A]/g, '')).filter(Boolean);
const G = { 2: new Set(), 3: new Set() }, sura = {};
for (const l of fs.readFileSync(q, 'utf8').split('\n')) if (l.trim()) { const r = JSON.parse(l); (sura[r.s] = sura[r.s] || []).push(...words(r.t)); }
for (const w of Object.values(sura)) for (const n of [2, 3]) for (let i = 0; i + n <= w.length; i++) G[n].add(w.slice(i, i + n).join(' '));
const verse = t => { const w = words(t); for (let i = 0; i + 3 <= w.length; i++) if (G[3].has(w.slice(i, i + 3).join(' '))) return w.slice(i, i + 3).join(' '); return w.length === 2 && G[2].has(w.join(' ')) ? w.join(' ') : ''; };
// (v495-AD) a received ḥadīth is no exercise either: four words in a row of one the shelf holds (the stories of KUTSI495's ḥadīth), or a quotation of two or three words that stands in it whole
const H = { 2: new Set(), 3: new Set(), 4: new Set() }, plain = s => words(String(s).replace(/[^\u0600-\u06FF\s]+/g, ' ').replace(/[؟،؛«»]/g, ' '));
const hadith = (t, spot) => { const w = plain(t); for (let i = 0; i + 4 <= w.length; i++) if (H[4].has(w.slice(i, i + 4).join(' '))) return w.slice(i, i + 4).join(' '); if (!spot) return ''; for (const q of [t, ...(String(t).match(/«[^«»]+»/g) || [])]) { const x = plain(q); if (H[x.length] && H[x.length].has(x.join(' '))) return x.join(' '); } return ''; };
(async () => {
  const b = await pw.chromium.launch({ executablePath: process.env.CHROMIUM_PATH, args: ['--no-sandbox'] }), p = await b.newPage();
  await p.goto('file://' + PAGE, { timeout: 300000 }); await p.waitForFunction(() => typeof Duvar495 !== 'undefined' && STORIES.length > 10 && (!window.BODY341 || BODY341.ready()), null, { timeout: 300000 });
  const X = await p.evaluate(() => { const D = Duvar495, had = D.on; D.on = false; ADAB_CACHE = TARTIB_ITEMS = ILAL_ITEMS = KHILAF_ITEMS = null; const xs = D.quoted().map(x => ({ ...x, h: D.mark(x.key) })); D.on = had; return xs; });
  for (const t of await p.evaluate(() => STORIES.filter(st => /hadith|deeds-are/.test(st.id)).flatMap(st => st.chapters.flatMap(ch => ch.sentences.map(s => s.tokens.map(x => x.s.full).join(' ')))))) { const w = plain(t); for (const n of [2, 3, 4]) for (let i = 0; i + n <= w.length; i++) H[n].add(w.slice(i, i + n).join(' ')); }
  const SH = await p.evaluate(() => Duvar495.shRead()); await b.close();
  const hit = X.map(x => ({ ...x, v: x.texts.map(verse).find(Boolean) || x.texts.map(t => hadith(t, x.from === 'spot')).find(Boolean) })).filter(x => x.v), ay = [...new Set(hit.map(x => x.h))].sort().join(''), src = fs.readFileSync(PAGE, 'utf8'), out = src.replace(/AY: "[0-9a-f]*", AYN: \d+/, `AY: "${ay}", AYN: ${X.length}`).replace(/SH: "[^"]*"/, `SH: "${SH}"`);
  const n = {}; for (const x of hit) (n[x.from] = n[x.from] || []).push(x); for (const k in n) { console.log(k, n[k].length, 'of', X.filter(x => x.from === k).length); if (process.argv.includes('--list')) n[k].forEach(x => console.log('   ', x.key.slice(0, 90), '|', x.v)); }
  fs.writeFileSync(PAGE, out); console.log('AY', ay.length / 6, out === src ? '(unchanged)' : 'written'); console.log('SH', SH.split(' ').length, 'chapters with a conditional that only one particle can fill');
})().catch(e => { console.error(e); process.exit(1); });
