#!/usr/bin/env node
// tools/ml/ft_engine.js — (v371-M) what the fine-tuning data needs FROM THE PAGE, read with the page's own readers (no second copy
// of a reader in Python, so nothing can drift):
//
//   node tools/ml/ft_engine.js --read-lines LINES.json --out OUT.json
//        LINES.json = ["an authored iʿrāb line", …]  →  OUT.json = [{cls, role, hedged, offered, case}, …] in the same order:
//        Yaqin369.read (the reader of the measure — the app's role inventory) and the case / mood the line names
//        (the same reading tools/owner_sentences.js makes of a card: marfu | mansub | majrur | majzum | mabni[:x]).
//
//   node tools/ml/ft_engine.js --run RECORDS.jsonl --out OUT.jsonl [--pages k] [--chunk 200]
//        RECORDS.jsonl = {id, arabic}  →  one line per record: {id, words: [{bare, out, tier, alts, rule, src, p,
//        case, role, roleTier, roleAlts}]} — each record BARE through the Zabt and Jumla labs, exactly as tools/owner_sentences.js
//        runs the owner's sentences (its `readSentences` / `analyse` / `regroup` are used as they are; a record is cut at its
//        punctuation, ≤ 40 words a piece). The ENGINE'S CANDIDATES of a word = `out` (its first choice) then `alts` (the other
//        vowellings it offers); `tier` certain | likely | open. Resumable: records already in OUT.jsonl are skipped.
//
// The page is prototype/reader.html of THIS tree (or --reader FILE): a baseline is pinned to the commit the tool is run on.
// NODE_PATH / CHROMIUM_PATH as for the smoke test.
const fs = require('node:fs'), path = require('node:path');
const ROOT = path.resolve(__dirname, '..', '..');
const O = require(path.join(ROOT, 'tools', 'owner_sentences.js'));
const arg = k => { const i = process.argv.indexOf(k); return i > 0 ? process.argv[i + 1] : null; };

function pageRead(lines) {
  const H = x => String(x || '').normalize('NFC').replace(/[ً-ْٰ]/g, '').replace(/[أإآٱ]/g, 'ا').replace(/ى/g, 'ي');
  const CASES = [['مرفوع', 'marfu'], ['منصوب', 'mansub'], ['مجرور', 'majrur'], ['مجزوم', 'majzum'], ['مبني', 'mabni']];
  const caseOf = ar => { const b = H(ar); let best = null, at = 1e9; for (const [k, v] of CASES) { const i = b.indexOf(k); if (i >= 0 && i < at) { at = i; best = v; } }
    if (best === 'mabni' && /في محل (رفع|نصب|جر|جزم)/.test(b)) best = 'mabni:' + { 'رفع': 'marfu', 'نصب': 'mansub', 'جر': 'majrur', 'جزم': 'majzum' }[b.match(/في محل (رفع|نصب|جر|جزم)/)[1]]; return best; };
  return lines.map(ar => { const r = Yaqin369.read(ar); return { cls: r.cls, role: r.cls === 'noun' ? (r.role || '') : r.cls, hedged: !!r.hedged, offered: r.offered || [], case: caseOf(ar) || '' }; });
}

async function openPage() {
  const { chromium } = require('playwright-core');
  const file = path.resolve(arg('--reader') || process.env.READER || path.join(ROOT, 'prototype/reader.html'));
  const c = [process.env.CHROMIUM_PATH, '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome', '/usr/bin/chromium'].find(p => p && fs.existsSync(p));
  require('../page_ready')(file);   // (v380-SIZE) the page on disk is this tree's
  const browser = await chromium.launch({ executablePath: c, args: ['--no-sandbox'] });
  const page = await browser.newPage();
  await page.addInitScript(() => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} });
  await page.goto('file://' + file, { timeout: 300000 });
  await page.waitForFunction(() => typeof window.__qissaBootedAt === 'number' && typeof STORIES !== 'undefined' && STORIES.length > 10, null, { timeout: 300000 });
  page.setDefaultTimeout(0); return { browser, page };
}

(async () => {
  const out = arg('--out'); if (!out) { console.error('usage: ft_engine.js --read-lines LINES.json --out OUT.json | --run RECORDS.jsonl --out OUT.jsonl [--pages k] [--chunk n]'); process.exit(2); }
  if (arg('--read-lines')) {
    const lines = JSON.parse(fs.readFileSync(arg('--read-lines'), 'utf8')); const { browser, page } = await openPage(); const res = [];
    for (let k = 0; k < lines.length; k += 5000) res.push(...await page.evaluate(([ls, src]) => (new Function('return (' + src + ')')())(ls), [lines.slice(k, k + 5000), pageRead.toString()]));
    await browser.close(); fs.writeFileSync(out, JSON.stringify(res)); console.log(`read ${res.length} lines → ${out}`); return;
  }
  const inF = arg('--run'); const CH = +(arg('--chunk') || 200);
  let sents = O.readSentences(inF); const have = new Set();
  if (fs.existsSync(out)) for (const l of fs.readFileSync(out, 'utf8').split('\n')) if (l.trim()) { try { have.add(JSON.parse(l).id); } catch (e) {} }
  sents = sents.filter(s => !have.has(s.id)); console.log(`ft_engine: ${sents.length} records to run (${have.size} already in ${out})`);
  const t0 = Date.now(); let words = 0, errs = 0;
  for (let k = 0; k < sents.length; k += CH) { const part = sents.slice(k, k + CH);
    const pieces = part.flatMap(it => it.segs.map(([a, b]) => ({ n: it.n, words: it.words.slice(a, b), bare: it.bare.slice(a, b) })));
    const A = await O.analyse(pieces, { asGiven: false, pages: arg('--pages'), reader: arg('--reader'), quiet: true });
    const R = O.regroup(part, A.results); let buf = '';
    for (const r of R) { errs += r.err.length; words += r.words.length;
      buf += JSON.stringify({ id: r.id, aligned: r.aligned, err: r.err.length, words: r.words.map(w => { const z = w.zabt || {}, ir = w.irab || {};
        return { bare: w.bare, out: z.out || '', tier: z.tier || '', alts: z.alts || [], rule: z.rule || '', src: z.src || '', p: z.p === undefined ? null : z.p,
          case: ir.case || '', role: ir.role || '', hedged: !!ir.hedged, roleTier: ir.tier || '', roleAlts: (ir.alts || []).map(a => a.role), ml: w.ml && w.ml.irab ? w.ml.irab.top.map(m => m.r) : [] }; }) }) + '\n'; }
    fs.appendFileSync(out, buf);
    console.log(`  ${Math.min(k + CH, sents.length)} / ${sents.length} records · ${words} words · ${((Date.now() - t0) / 1000).toFixed(0)} s · lab errors ${errs}`); }
  process.exit(0);
})().catch(e => { console.error('FAIL', e); process.exit(2); });
