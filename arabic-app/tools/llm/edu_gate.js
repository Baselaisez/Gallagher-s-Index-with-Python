#!/usr/bin/env node
// tools/llm/edu_gate.js — (v376-LLM) what the engines say of ANY vowelled sentence, for the gate (tools/llm/edu_gate.py): no authored line is read.
//   node tools/llm/edu_gate.js --in SENTENCES.jsonl --out FACTS.jsonl        {id, w: ["الْوَلَدُ", …]} → {id, al, t: [{claim, kind, pk, role, tier, alts, line, gov}]}
//   claim = CaseEngine.claim (the state it reads from the ending and its governor) · role / tier = Murib.line read by Yaqin369 (certain | likely | open)
const fs = require('node:fs'), path = require('node:path'); const ROOT = path.resolve(__dirname, '..', '..');
const arg = k => { const i = process.argv.indexOf(k); return i > 0 ? process.argv[i + 1] : null; };
const RUN = S => S.map(s => { let rows = []; try { rows = SentenceAnalyzer.analyze(s.w.join(' ')); } catch (e) { rows = []; } if (rows.length !== s.w.length) return JSON.stringify({ id: s.id, al: 0, t: [] });
  return JSON.stringify({ id: s.id, al: 1, t: rows.map((r, i) => { const o = { kind: r.kind || '', pk: r.pk || '' }; try { o.claim = (CaseEngine.claim(rows, i) || {}).k || ''; } catch (e) { o.claim = ''; }
    try { const m = Murib.line(rows, i); if (m) { const y = Yaqin369.card(rows, i, m, null); o.line = m.ar; o.role = y.role || ''; o.tier = y.tier; o.alts = y.alts.map(a => a.role); } } catch (e) {} return o; }) }); });
(async () => { const { chromium } = require('playwright-core'); const c = [process.env.CHROMIUM_PATH, '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome', '/usr/bin/chromium'].find(p => p && fs.existsSync(p));
  const S = fs.readFileSync(arg('--in'), 'utf8').split('\n').filter(Boolean).map(l => JSON.parse(l)); require('../page_ready')(); const browser = await chromium.launch({ executablePath: c, args: ['--no-sandbox'] }); const page = await browser.newPage();
  await page.addInitScript(() => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} }); await page.goto('file://' + path.join(ROOT, 'prototype/reader.html'), { timeout: 600000 });
  await page.waitForFunction(() => typeof window.__qissaBootedAt === 'number' && typeof STORIES !== 'undefined' && STORIES.length > 10, null, { timeout: 600000 }); page.setDefaultTimeout(0); fs.writeFileSync(arg('--out'), '');
  for (let k = 0; k < S.length; k += 50) fs.appendFileSync(arg('--out'), (await page.evaluate(RUN, S.slice(k, k + 50))).join('\n') + '\n'); await browser.close(); console.log(`gate facts: ${S.length} sentences → ${arg('--out')}`); })().catch(e => { console.error('FAIL', e); process.exit(2); });
