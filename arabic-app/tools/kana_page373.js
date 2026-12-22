// v373-TWIN — the page side of «the decision's passes: kanaGate327» (tools/kana_agree373.py; qissa_core/core_grammar/nahw/kana_gate.py).
// DabtEngine.kanaGate327 is wrapped (not changed) while the decision reads the shelf's sentences — as written and typed bare (the kanal*
// stories left out; every STEP-th) — and the open Qurʾān and ḥadīth iʿrāb sets (as written and bare; the locked sets are never read). Every call
// in which NasikhGate names a sister is written whole: the rows (the fields the pass and the gate read), the decision's own copy of the written
// words (_orig24) and its stops (_punctAt), `out` before the pass and after it (rule, k, head, gate327), and whether the pass threw.
//   dump(page, outPath, {step, openBare})   — the smoke check: every 16th shelf sentence, the open sets as written;   node tools/kana_page373.js OUT.jsonl   (STEP=n, default 1)
const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '..');
const OPEN = ['iarab372_quran_train.jsonl', 'iarab372_quran_dev.jsonl', 'iarab372_hadith_train.jsonl', 'iarab372_hadith_dev.jsonl', 'roles_dev.jsonl', 'roles_retired369.jsonl', 'roles371_open.jsonl'];
const SHELF = (step) => { const out = []; let n = 0; STORIES.forEach(st => { if (/^kanal/i.test(st.id)) return; st.chapters.forEach(ch => ch.sentences.forEach(s => {
  if (n++ % step) return; const t = (s.tokens || []).map(x => (x.s && x.s.full) || '').join(' '); out.push(t, stripAr(t)); })); }); return out; };
const BATCH = (texts) => {
  const f0 = DabtEngine.kanaGate327, own = Object.prototype.hasOwnProperty.call(DabtEngine, 'kanaGate327'), recs = []; let calls = 0;
  const pick = r => r ? { w: r.w, kind: r.kind || null, __kindNoun: !!r.__kindNoun, afterJarr: !!r.afterJarr, pk: r.pk || null, enc: r.enc || null, lemma: r.lemma || null,
    punct: r.punct || null, seg: Array.isArray(r.seg) ? r.seg.slice() : null, cell: r.cell ? { tense: r.cell.tense, form: r.cell.form, i: r.cell.i, person: r.cell.person } : null } : null;
  const po = o => (o ? { rule: o.rule === undefined ? null : o.rule, k: o.k === undefined ? null : o.k, head: o.head === undefined ? null : o.head, gate327: o.gate327 === undefined ? null : o.gate327 } : null);
  DabtEngine.kanaGate327 = function (rows, out) { calls++;
    const fam = (rows || []).some(r => { try { return !!NasikhGate.family(r); } catch (e) { return false; } });
    const rec = fam ? { rows: rows.map(pick), orig: Array.isArray(this._orig24) ? this._orig24.slice() : null, punct: this._punctAt && this._punctAt.has ? [...this._punctAt] : null, before: out.map(po) } : null;
    try { return f0.call(this, rows, out); }
    catch (e) { if (rec) rec.threw = String(e && e.message || e).slice(0, 60); throw e; }
    finally { if (rec) { rec.after = out.map(po); rec.len = out.length; recs.push(rec); } } };
  try { for (const text of texts) { try { const rows = SentenceAnalyzer.analyze(text); Murib._decidePure(rows); } catch (e) {} } }
  finally { if (own) DabtEngine.kanaGate327 = f0; else delete DabtEngine.kanaGate327; }
  return { calls, lines: recs.map(r => JSON.stringify(r)) };
};
async function dump(page, out, opt = {}) {
  const open = []; for (const f of OPEN) for (const l of fs.readFileSync(path.join(ROOT, 'content', 'eval', f), 'utf8').split('\n')) { if (!l.trim()) continue; const r = JSON.parse(l); if (r.text) open.push(r.text); }
  const strip = s => s.normalize('NFC').replace(/[\u064B-\u0652\u0670\u06D6-\u06ED]/g, '');
  const shelf = await page.evaluate(SHELF, opt.step || 1), all = [...new Set(open.concat(opt.openBare === false ? [] : open.map(strip), shelf))];
  const fd = fs.openSync(out, 'w'); let calls = 0, recs = 0;
  for (let x = 0; x < all.length; x += 200) { const r = await page.evaluate(BATCH, all.slice(x, x + 200)); calls += r.calls; recs += r.lines.length; if (r.lines.length) fs.writeSync(fd, r.lines.join('\n') + '\n'); }
  fs.writeSync(fd, JSON.stringify({ tail: true, sentences: all.length, calls, records: recs }) + '\n'); fs.closeSync(fd); return { sentences: all.length, calls, records: recs };
}
module.exports = { dump };
if (require.main === module) (async () => {
  const { chromium } = require('playwright');
  const b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH }), p = await b.newPage();
  await p.addInitScript(() => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} });
  await p.goto('file://' + path.join(ROOT, process.env.SMOKE_READER || 'prototype/reader.html'), { waitUntil: 'load', timeout: 600000 });
  await p.waitForFunction(() => typeof DabtEngine !== 'undefined' && typeof STORIES !== 'undefined' && STORIES.length > 10, null, { timeout: 600000, polling: 1000 });
  const t0 = Date.now(), n = await dump(p, process.argv[2], { step: +(process.env.STEP || 1) });
  console.log(JSON.stringify(n), 'in', Math.round((Date.now() - t0) / 1000), 's'); await b.close();
})();
