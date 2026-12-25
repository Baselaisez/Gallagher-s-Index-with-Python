// v372-ENG — the page side of «the decision's twins agree» (tools/decide_agree.py; qissa_core/core_grammar/nahw/decision.py, nasikh.py).
// One JSON line per item; the first line is {head, KANA} (DabtEngine.KANA_FORMS).
//   {g: 1, id, rows, gate}       — every authored sentence of the shelf: the analyzer's rows (the fields NasikhGate reads) and NasikhGate.read on every row;
//   {d: 1, id, mode, tbl, rows0, passes, calls, final, stat}
//                                 — every STEP-th sentence (default 8; bare and vowelled in turn): the plain decide's readings on a twin set of rows
//                                   (rows before → answer → rows after: three readings, then two more after a foreign note), and what the page's
//                                   DabtEngine.decide answers when asked, asked again, asked on a copy, asked a third time, asked after the note, asked once more — with the
//                                   rows it leaves and its counts. A row is recorded as the page compares it (field → a hash of «typeof:value» / its JSON).
//   dump(page, outPath, {step, limit}) — used by the smoke check;   node tools/decide_page372.js OUT.jsonl  (STEP=n LIMIT=n) — standalone.
const fs = require('fs'), path = require('path');
const SENT = ([keys, step]) => { const D = DabtEngine, J = JSON.stringify, out = [];
  const T = f => { try { return f(); } catch (e) { return { err: String(e && e.message || e).slice(0, 80) }; } };
  const h32 = s => { let a = 2166136261 >>> 0; for (let j = 0; j < s.length; j++) { a ^= s.charCodeAt(j); a = Math.imul(a, 16777619) >>> 0; } return a.toString(36); };
  const val = v => v === null || typeof v !== 'object' ? typeof v + ':' + String(v) : J(v);
  for (const [a, c, d, n] of keys) { const st = STORIES[a], sen = st.chapters[c].sentences[d], id = st.id + ' ' + st.chapters[c].n + ':' + sen.id, text = sen.tokens.map(t => t.s.full).join(' ');
    let rows = []; try { rows = SentenceAnalyzer.analyze(text) || []; } catch (e) { out.push(J({ g: 1, id, err: String(e.message || e) })); continue; }
    const pick = r => ({ w: r.w, kind: r.kind, pk: r.pk, cell: r.cell ? { tense: r.cell.tense, form: r.cell.form } : null, lemma: r.lemma, enc: r.enc, afterJarr: !!r.afterJarr, punct: r.punct || null, kindNoun: !!r.__kindNoun });
    out.push(J({ g: 1, id, rows: rows.map(pick), gate: rows.map((_, i) => T(() => NasikhGate.read(rows, i) || null)) }));
    if (n % step) continue;
    const mode = (n / step) % 2 ? 'bare' : 'vowelled', tx = mode === 'bare' ? text.replace(/[ً-ْ]/g, '') : text;
    let A, B; try { A = SentenceAnalyzer.analyze(tx); B = SentenceAnalyzer.analyze(tx); } catch (e) { continue; } if (!A || !A.length || A === B || A.some(r => !r || typeof r !== 'object')) continue;
    const tbl = [], ix = new Map(), snapRow = r => { const o = {}; for (const k of Object.keys(r)) o[k] = h32(val(r[k])); const s = J(o); let i = ix.get(s); if (i === undefined) { i = tbl.length; tbl.push(o); ix.set(s, i); } return i; }, snap = R => R.map(snapRow);
    const passes = [], read = k => { for (let q = 0; q < k; q++) { const prev = snap(B), ans = J(D.decide0371.call(D, B)); passes.push([prev, ans, snap(B)]); } };
    const rows0 = snap(B); read(3); B[0].__foreign372 = 1; read(2);   /* the plain decide on the twin: three readings, the foreign note, two more */
    const s0 = D.decide.stat372(), c0 = [s0.kept, s0.fresh, s0.redo, s0.passes], calls = [];
    calls.push(J(D.decide(A))); calls.push(J(D.decide(A))); calls.push(J(D.decide(A.map(r => ({ ...r }))))); calls.push(J(D.decide(A))); A[0].__foreign372 = 1; calls.push(J(D.decide(A))); calls.push(J(D.decide(A)));
    const s1 = D.decide.stat372(), stat = [s1.kept, s1.fresh, s1.redo, s1.passes].map((x, i) => x - c0[i]);
    out.push(J({ d: 1, id, mode, tbl, rows0, passes, calls, final: snap(A), stat })); }
  return out; };
async function dump(page, out, opt = {}) {
  const step = opt.step || 8;
  const keys = await page.evaluate(() => { const k = []; let n = 0; STORIES.forEach((st, a) => st.chapters.forEach((ch, c) => ch.sentences.forEach((s, d) => k.push([a, c, d, n++])))); return k; });
  const ks = keys.slice(0, opt.limit || keys.length), fd = fs.openSync(out, 'w');
  fs.writeSync(fd, await page.evaluate(() => JSON.stringify({ head: true, KANA: [...DabtEngine.KANA_FORMS] })) + '\n');
  let n = 0;
  for (let x = 0; x < ks.length; x += 200) { const lines = await page.evaluate(SENT, [ks.slice(x, x + 200), step]); fs.writeSync(fd, lines.join('\n') + '\n'); n += lines.length; }
  fs.closeSync(fd); return n;
}
module.exports = { dump };
if (require.main === module) (async () => {
  const { chromium } = require('playwright-core'), APP = path.resolve(__dirname, '..');
  require('./page_ready')(process.env.READER);   // (v380-SIZE) the page on disk is this tree's
  const b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH }), p = await b.newPage();
  await p.addInitScript(() => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} });
  await p.goto('file://' + path.resolve(process.env.READER || path.join(APP, 'prototype/reader.html')), { waitUntil: 'load', timeout: 600000 });
  await p.waitForFunction(() => typeof DabtEngine !== 'undefined' && typeof STORIES !== 'undefined' && STORIES.length > 10 && (!window.BODY341 || BODY341.ready()), null, { timeout: 600000, polling: 1000 });
  const t0 = Date.now(), n = await dump(p, process.argv[2], { limit: +(process.env.LIMIT || 0), step: +(process.env.STEP || 8) });
  console.log('lines', n, 'in', Math.round((Date.now() - t0) / 1000), 's'); await b.close();
})().catch(e => { console.error(e); process.exit(2); });
