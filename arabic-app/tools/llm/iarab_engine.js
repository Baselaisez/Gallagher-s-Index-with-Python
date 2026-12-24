#!/usr/bin/env node
// tools/llm/iarab_engine.js — (v372-LLM) the engines' analysis of every word of the shelf, as the OPTIONAL input of the iʿrāb-line model.
//
// For every authored sentence (STORIES of the built page): SentenceAnalyzer.analyze on the sentence as written (its vowels — what an author
// has at authoring time), then per word what the engines decided BEFORE any iʿrāb line exists: the analyzer's class and particle kind, the
// verb's tense / form / voice, the lemma and the root, the case the case engine claims (CaseEngine.claim: only where the surface settles it)
// and the rule the decision engine names (Murib._decidePure). The muʿrib's composed LINE is deliberately not given: the model is to write the
// line, and the engines' own line is a separate comparison. Nothing authored is read here except the sentence's words.
//
//   node tools/llm/iarab_engine.js --out FILE.jsonl [--limit n]      one JSON line per sentence: {id, w: [{kind, pk, tense, form, voice, lemma, root, claim, rule}]}
// Resumable: sentences already in FILE are skipped. NODE_PATH / CHROMIUM_PATH as for the smoke test.
const fs = require('node:fs'), path = require('node:path');
const ROOT = path.resolve(__dirname, '..', '..');
const arg = k => { const i = process.argv.indexOf(k); return i > 0 ? process.argv[i + 1] : null; };

const SENT = keys => keys.map(([a, c, d]) => {
  const st = STORIES[a], ch = st.chapters[c], sen = ch.sentences[d], id = st.id + ':' + ch.n + ':' + sen.id;
  const text = sen.tokens.map(t => t.s.full).join(' ');
  let rows = []; try { rows = SentenceAnalyzer.analyze(text); } catch (e) { return JSON.stringify({ id, err: String(e && e.message || e).slice(0, 120) }); }
  let pure = null; try { pure = Murib._decidePure(rows).out || []; } catch (e) { pure = []; }
  const W = rows.map((r, i) => { let cl = null; try { const q = CaseEngine.claim(rows, i); cl = q && q.k ? q.k : null; } catch (e) { cl = null; }
    const cell = r.cell || {}; const q = pure[i] || {};
    return { w: r.w || '', kind: r.kind || '', pk: r.pk || '', tense: cell.tense || '', form: cell.form || '', voice: cell.voice || (cell.passive ? 'passive' : ''),
             lemma: r.lemma || '', root: r.root || '', claim: cl, rule: q.rule || null }; });
  return JSON.stringify({ id, n: sen.tokens.length, w: W });
});

(async () => {
  const out = arg('--out'); if (!out) { console.error('usage: iarab_engine.js --out FILE.jsonl [--limit n]'); process.exit(2); }
  const have = new Set(); if (fs.existsSync(out)) for (const l of fs.readFileSync(out, 'utf8').split('\n')) if (l.trim()) { try { have.add(JSON.parse(l).id); } catch (e) {} }
  const { chromium } = require('playwright-core');
  const c = [process.env.CHROMIUM_PATH, '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome', '/usr/bin/chromium'].find(p => p && fs.existsSync(p));
  require('../page_ready')();   // (v380-SIZE) the page on disk is this tree's
  const browser = await chromium.launch({ executablePath: c, args: ['--no-sandbox'] }); const page = await browser.newPage();
  await page.addInitScript(() => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} });
  await page.goto('file://' + path.join(ROOT, 'prototype/reader.html'), { timeout: 600000 });
  await page.waitForFunction(() => typeof window.__qissaBootedAt === 'number' && typeof STORIES !== 'undefined' && STORIES.length > 10, null, { timeout: 600000 });
  page.setDefaultTimeout(0);
  let keys = await page.evaluate(() => { const k = []; STORIES.forEach((st, a) => st.chapters.forEach((ch, c) => ch.sentences.forEach((s, d) => k.push([a, c, d, st.id + ':' + ch.n + ':' + s.id])))); return k; });
  keys = keys.filter(k => !have.has(k[3])); if (arg('--limit')) keys = keys.slice(0, +arg('--limit'));
  console.log(`iarab_engine: ${keys.length} sentences to run (${have.size} already in ${out})`); const t0 = Date.now();
  for (let x = 0; x < keys.length; x += 100) { const lines = await page.evaluate(SENT, keys.slice(x, x + 100).map(k => k.slice(0, 3)));
    fs.appendFileSync(out, lines.join('\n') + '\n'); if ((x / 100) % 10 === 0) console.log(`  ${Math.min(x + 100, keys.length)} / ${keys.length} · ${((Date.now() - t0) / 1000).toFixed(0)} s`); }
  await browser.close(); console.log(`done in ${((Date.now() - t0) / 1000).toFixed(0)} s`);
})().catch(e => { console.error('FAIL', e); process.exit(2); });
