#!/usr/bin/env node
// tools/llm/iarab_read.js — (v372-LLM) the app's OWN iʿrāb-line readers, for the evaluator of the iʿrāb-line model.
//
// Nothing here is a new reader. The four readers the app already uses on an authored line are taken out of the built page
// (prototype/reader.html) by their own source text (Function.prototype.toString) and written into one standalone module,
// tools/llm/line_readers.js, so the evaluator runs in plain Node — here, or on Colab, where the 97 MB page is not uploaded:
//   · Yaqin369.read(ar)        the word's class and the OFFICE the line names (the reader of the roles measure)   → role
//   · CaseEngine.humanCase(ar) the case the line names, by its earliest keyword (raf / nasb / jarr / jazm / mabni / harf) → case
//   · SignEngine.authored(ar)  the sign statement «… مَرْفُوعٌ وَعَلَامَةُ رَفْعِهِ الضَّمَّةُ …»                       → sign
//   · AmilEngine.word(sen, i)  the word's governor, read off the lines of its sentence (amil / self / tabi / manevi / hidden / mebni / none) → governor
// The two closure helpers of the AmilEngine patch (`line`, `bare`) are copied from the page's text, verbatim, and the copy is
// checked by `--parity`: the module and the page must give the SAME answer on every authored line of the shelf.
//
//   node tools/llm/iarab_read.js --extract            → tools/llm/line_readers.js (+ the page's sha256 inside)
//   node tools/llm/iarab_read.js --parity [--limit n] → every authored line and every token's governor, page vs module: must be 100 %
//   node tools/llm/iarab_read.js --read IN.json --out OUT.json
//        IN.json = [{line, sentence: [{full, ar}], i}] (sentence optional) → [{cls, role, hedged, offered, case, sign, gov}] (module only, no browser)
// NODE_PATH / CHROMIUM_PATH as for the smoke test (only --extract and --parity open the page).
const fs = require('node:fs'), path = require('node:path'), crypto = require('node:crypto');
const ROOT = path.resolve(__dirname, '..', '..');
const PAGE = path.join(ROOT, 'prototype', 'reader.html');
const MOD = path.join(__dirname, 'line_readers.js');
const arg = k => { const i = process.argv.indexOf(k); return i > 0 ? process.argv[i + 1] : null; };

async function openPage() {
  const { chromium } = require('playwright-core');
  const c = [process.env.CHROMIUM_PATH, '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome', '/usr/bin/chromium'].find(p => p && fs.existsSync(p));
  require('../page_ready')();   // (v380-SIZE) the page on disk is this tree's
  const browser = await chromium.launch({ executablePath: c, args: ['--no-sandbox'] });
  const page = await browser.newPage();
  await page.addInitScript(() => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} });
  await page.goto('file://' + PAGE, { timeout: 300000 });
  await page.waitForFunction(() => typeof window.__qissaBootedAt === 'number' && typeof STORIES !== 'undefined' && STORIES.length > 10, null, { timeout: 300000 });
  page.setDefaultTimeout(0); return { browser, page };
}

// the closure helpers of the AmilEngine patch, read from the page's TEXT (they are not reachable from outside the IIFE)
function amilHelpers(src) {
  const at = src.indexOf('// design wave D-5 · 12 — AmilEngine'); if (at < 0) throw new Error('the AmilEngine patch was not found in the page');
  const seg = src.slice(at, at + 4000);
  const line = seg.match(/^\s*const line = t => .*;$/m), bare = seg.match(/^\s*const bare = s => .*;$/m);
  if (!line || !bare) throw new Error('the AmilEngine patch helpers were not found');
  return [line[0].trim(), bare[0].trim()];
}

// runs IN the page: the readers' own source text and their tables, as one module body
function pageSource() {
  const re = r => `new RegExp(${JSON.stringify(r.source)}, ${JSON.stringify(r.flags)})`;
  const val = v => v instanceof RegExp ? re(v) : Array.isArray(v) ? `[${v.map(val).join(', ')}]`
    : v && typeof v === 'object' ? `{${Object.entries(v).map(([k, x]) => `${JSON.stringify(k)}: ${val(x)}`).join(', ')}}` : JSON.stringify(v);
  const P = [];
  P.push('const _stripMemo24 = new Map();', `const _RASM368 = ${re(_RASM368)};`, rasm368.toString(), stripAr.toString());
  P.push(`const Yaqin369 = { ROLE: ${val(Yaqin369.ROLE)},\n  ${Yaqin369.read.toString()} };`);
  P.push(`const CaseEngine = {\n  ${CaseEngine.humanCase.toString()} };`);
  P.push(`const SignEngine = { SIGN_WORD: ${val(SignEngine.SIGN_WORD)}, CASE_WORD: ${val(SignEngine.CASE_WORD)},\n  ${SignEngine.authored.toString()} };`);
  P.push(`const AmilEngine = { GOV: ${val(AmilEngine.GOV)}, MAM: ${val(AmilEngine.MAM)}, TABI: ${re(AmilEngine.TABI)}, NAMED: ${re(AmilEngine.NAMED)}, BY: ${re(AmilEngine.BY)},\n  ${AmilEngine.govOf.toString()},\n  ${AmilEngine.mamOf.toString()} };`);
  P.push('/*HELPERS*/');
  // (v380-AMIL) the page now reads the clause about the word only; the runs and their gold were measured with the reading before it, and a ruler is not changed under a run
  const amil = typeof AmilEngine380 !== 'undefined' ? AmilEngine380.before : AmilEngine;
  P.push(`AmilEngine.pairs = ${amil.pairs.toString()};`, `AmilEngine.word = ${amil.word.toString()};`);
  return P.join('\n');
}

function writeModule(body, sha) {
  const head = `// tools/llm/line_readers.js — GENERATED by \`node tools/llm/iarab_read.js --extract\` (v372-LLM); do not edit by hand.
// The app's own iʿrāb-line readers (Yaqin369.read, CaseEngine.humanCase, SignEngine.authored, AmilEngine.word), copied by their source
// text out of prototype/reader.html sha256 ${sha}. Proven equal to the page on every authored line by \`--parity\`.
'use strict';
`;
  const tail = `
const PAGE_SHA256 = ${JSON.stringify(sha)};
// one line → the claims the app's readers make of it (the composition below is the SAME function the page runs in --parity)
const compose = ${compose.toString()};
function readLine(ar, sen, i) { return compose(ar, sen, i, Yaqin369, CaseEngine, SignEngine, AmilEngine); }
module.exports = { readLine, Yaqin369, CaseEngine, SignEngine, AmilEngine, stripAr, PAGE_SHA256 };
`;
  fs.writeFileSync(MOD, head + body + tail);
}

// THE composition of the four readers (no reading of its own): the word's class, office, case, sign and governor, and the same readers
// applied to each of the line's clauses («وَالْوَاوُ ضَمِيرٌ … فَاعِلٌ», «وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ نَعْتٌ»), keyed by the clause's subject.
// Runs in Node (line_readers.js) and in the page (--parity), from this one source text.
function compose(ar, sen, i, Y, CE, SE, AE) {
  const y = Y.read(ar), s = SE.authored(ar); let gov = null;
  if (sen && i >= 0) { const toks = sen.map((t, j) => ({ s: { full: t.full }, irab: { ar: j === i ? ar : t.ar } })); try { gov = AE.word({ tokens: toks }, i); } catch (e) { gov = { kind: 'err' }; } }
  const K = w => String(w || '').normalize('NFC').replace(/[\u064B-\u065F\u0670«»]/g, '').replace(/^و/, '').replace(/^ال/, '');
  /* the place of a built word, «فِي مَحَلِّ رَفْعٍ …» — read as tools/ml/ft_engine.js (and tools/owner_sentences.js) read it: the first such phrase */
  const M = t => { const m = String(t || '').normalize('NFC').replace(/[\u064B-\u0652\u0670]/g, '').match(/في محل (رفع|نصب|جر|جزم)/); return m ? { 'رفع': 'raf', 'نصب': 'nasb', 'جر': 'jarr', 'جزم': 'jazm' }[m[1]] : ''; };
  const cl = String(ar || '').normalize('NFC').split(/[،؛]|—/).map(x => x.trim()).filter(Boolean).map(c => {
    const yc = Y.read(c), sc = SE.authored(c); return { k: K(c.split(' ')[0]), role: (yc.cls === 'noun' ? yc.role : '') || yc.cls || '', case: CE.humanCase(c) || '', mahall: M(c), sign: sc ? sc.sign || '' : '' }; });
  const hc = CE.humanCase(ar) || '';
  return { cls: y.cls, role: y.cls === 'noun' ? (y.role || '') : y.cls, hedged: !!y.hedged, offered: y.offered || [], case: hc, mahall: hc === 'mabni' ? M(ar) : '',
    sign: s ? { kase: s.kase || '', sign: s.sign || '', manner: s.manner || '', niyaba: !!s.niyaba } : null,
    gov: gov ? { kind: gov.kind, amil: gov.amil === undefined ? null : gov.amil } : null, clauses: cl };
}

// runs IN the page: the same composition over the page's own objects
function pageReadAll(items, csrc) {
  const compose = (new Function('return (' + csrc + ')'))();
  const amil = typeof AmilEngine380 !== 'undefined' ? Object.assign(Object.create(AmilEngine), AmilEngine380.before) : AmilEngine;
  return items.map(({ line, sentence, i }) => compose(line, sentence, i, Yaqin369, CaseEngine, SignEngine, amil));
}

// every authored token of the shelf (content/samples), with its sentence
function shelfItems(limit) {
  const out = [], dir = path.join(ROOT, 'content', 'samples');
  for (const p of fs.readdirSync(dir).sort()) {
    const cd = path.join(dir, p, 'chapters'); if (!fs.existsSync(cd)) continue;
    for (const f of fs.readdirSync(cd).filter(x => x.endsWith('.json')).sort()) {
      const ch = JSON.parse(fs.readFileSync(path.join(cd, f), 'utf8'));
      for (const s of ch.sentences || []) { const sen = (s.tokens || []).map(t => ({ full: (t.surface || {}).full || '', ar: t.lahn ? '' : (t.irab || {}).ar || '' }));   // (v491-STA) the line of a quoted mistake reads no word
        sen.forEach((t, i) => { if (t.ar) out.push({ line: t.ar, sentence: sen, i }); }); if (limit && out.length >= limit) return out; }
    }
  }
  return out;
}

(async () => {
  if (process.argv.includes('--extract')) {
    const src = fs.readFileSync(PAGE, 'utf8'), sha = crypto.createHash('sha256').update(src).digest('hex');
    const [hl, hb] = amilHelpers(src); const { browser, page } = await openPage();
    const body = (await page.evaluate(`(${pageSource.toString()})()`)).replace('/*HELPERS*/', hl + '\n' + hb);
    await browser.close(); writeModule(body, sha); console.log(`extracted the readers from reader.html (${sha.slice(0, 12)}) → ${path.relative(ROOT, MOD)} (${fs.statSync(MOD).size} bytes)`); return;
  }
  if (process.argv.includes('--parity')) {
    const M = require(MOD); const items = shelfItems(+(arg('--limit') || 0)); const { browser, page } = await openPage(); const P = [];
    for (let k = 0; k < items.length; k += 4000) {
      // the sentence travels once per item: chunks keep the evaluate payload small
      P.push(...await page.evaluate(([its, fsrc, csrc]) => (new Function('return (' + fsrc + ')')())(its, csrc), [items.slice(k, k + 4000), pageReadAll.toString(), compose.toString()]));
    }
    await browser.close();
    let same = 0, diff = 0; const first = [], byField = {};
    items.forEach((it, j) => { const m = M.readLine(it.line, it.sentence, it.i), p = P[j]; const a = JSON.stringify(m), b = JSON.stringify(p);
      if (a === b) same++; else { diff++; for (const k of Object.keys(p)) if (JSON.stringify(m[k]) !== JSON.stringify(p[k])) byField[k] = (byField[k] || 0) + 1; if (first.length < 5) first.push({ line: it.line, module: m, page: p }); } });
    const sha = crypto.createHash('sha256').update(fs.readFileSync(PAGE)).digest('hex');
    const res = { lines: items.length, same, diff, byField, page_sha256: sha, module_sha256: M.PAGE_SHA256, first };
    console.log(JSON.stringify(res, null, 1)); if (arg('--out')) fs.writeFileSync(arg('--out'), JSON.stringify(res, null, 1));
    process.exit(diff || sha !== M.PAGE_SHA256 ? 1 : 0);
  }
  if (arg('--read')) {
    const M = require(MOD); const items = JSON.parse(fs.readFileSync(arg('--read'), 'utf8'));
    const res = items.map(it => M.readLine(it.line || '', it.sentence || null, it.sentence ? it.i : -1));
    fs.writeFileSync(arg('--out'), JSON.stringify(res)); console.log(`read ${res.length} lines → ${arg('--out')}`); return;
  }
  if (arg('--read-sentences')) {   // IN.jsonl: {id, sentence: [{full, ar}]} → OUT.jsonl: {id, claims: [readLine of every token's own line]}
    const M = require(MOD); const out = []; let n = 0;
    for (const l of fs.readFileSync(arg('--read-sentences'), 'utf8').split('\n')) { if (!l.trim()) continue; const d = JSON.parse(l);
      out.push(JSON.stringify({ id: d.id, claims: d.sentence.map((t, i) => t.ar ? M.readLine(t.ar, d.sentence, i) : null) })); n++; }
    fs.writeFileSync(arg('--out'), out.join('\n') + '\n'); console.log(`read ${n} sentences → ${arg('--out')}`); return;
  }
  console.error('usage: iarab_read.js --extract | --parity [--limit n] [--out F] | --read IN.json --out OUT.json | --read-sentences IN.jsonl --out OUT.jsonl'); process.exit(2);
})().catch(e => { console.error('FAIL', e); process.exit(2); });
