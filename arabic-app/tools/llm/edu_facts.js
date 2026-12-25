#!/usr/bin/env node
// tools/llm/edu_facts.js — (v376-LLM) everything the educational rows need FROM THE PAGE, in one pass, read with the page's own engines (no second
// copy of a reader or a rule in Python). One JSON line per authored sentence of the shelf:
//   {id: "<package>:<chapter>:<sentence>", t: [ per word:
//      e: {kind, pk, tense, form, voice, lemma, root, claim, rule}   the engines BEFORE any iʿrāb line (as tools/llm/iarab_engine.js gave them)
//      m: {ar, en, tr, tier, role, alts}                             the muʿrib's own composed line on the sentence as vowelled, and Yaqin369's tier of it
//      r: {role, verb, part, kase, sign, manner, niyaba, mahall, built, head, conf}      what Illa346.read reads in the AUTHORED line
//      s: [{k, en, tr, t, tn, c}]                                    the «Neden?» ladder of the authored line (Illa346.chain): kind, sentence EN / TR, term, cited book line
//      g: {k, w, i}                                                  the governor AmilEngine reads (kind, word, index)
//      n: [note ids]  R: {en, tr}                                    the role's grammar notes and its two names
//      x: {raf, nasb, jarr | jazm}                                   the word written in each case by AlamaEngine (nouns) / by its last vowel (a sound muḍāriʿ);
//                                                                    given ONLY when the engine writes the AUTHORED case exactly as the author did (the control)
//   ]}
//   node tools/llm/edu_facts.js --out FILE.jsonl [--limit n]     resumable; NODE_PATH / CHROMIUM_PATH as for the smoke test
const fs = require('node:fs'), path = require('node:path');
const ROOT = path.resolve(__dirname, '..', '..');
const arg = k => { const i = process.argv.indexOf(k); return i > 0 ? process.argv[i + 1] : null; };

const SENT = keys => keys.map(([a, c, d]) => {
  const st = STORIES[a], ch = st.chapters[c], sen = ch.sentences[d], id = st.id + ':' + ch.n + ':' + sen.id, text = sen.tokens.map(t => t.s.full).join(' ');
  const nfc = x => String(x || '').normalize('NFC'), plain = h => String(h || '').replace(/<button[^>]*>[\s\S]*?<\/button>/g, '').replace(/<[^>]+>/g, '').replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim();
  let rows = [], pure = []; try { rows = SentenceAnalyzer.analyze(text); } catch (e) { rows = []; } if (rows.length !== sen.tokens.length) rows = [];
  try { pure = rows.length ? Murib._decidePure(rows).out || [] : []; } catch (e) { pure = []; }
  const T = sen.tokens.map((t, i) => { const o = {}, r = rows[i], w = nfc(t.s.full);
    if (r) { let cl = null; try { const q = CaseEngine.claim(rows, i); cl = q && q.k ? q.k : null; } catch (e) {}
      const ce = r.cell || {}; o.e = { kind: r.kind || '', pk: r.pk || '', tense: ce.tense || '', form: ce.form || '', voice: ce.voice || (ce.passive ? 'passive' : ''), lemma: r.lemma || '', root: r.root || '', claim: cl, rule: (pure[i] || {}).rule || null };
      try { const m = Murib.line(rows, i); if (m) { let y = null; try { y = Yaqin369.card(rows, i, m, null); } catch (e) {} o.m = { ar: m.ar, en: plain(m.en), tr: plain(m.tr), tier: y ? y.tier : '', role: y ? y.role || '' : '', alts: y ? y.alts.map(z => z.role) : [] }; } } catch (e) { o.err = String(e && e.message || e).slice(0, 80); } }
    if (!t.irab || !t.irab.ar) return o;
    let cn = null; try { cn = Illa346.chain(t, { sen, ti: i, st }); } catch (e) { cn = null; }
    if (cn && cn.r) { const q = cn.r;
      o.r = q.cited ? { cited: true } : { role: q.role ? q.role.id : '', verb: q.verb || '', part: q.part ? q.part.k : '', kase: q.kase || '', sign: q.sign || '', manner: q.manner || '', niyaba: !!q.niyaba, mahall: q.mahall || '', built: !!q.built, head: q.head || '', tabi: !!(q.role && q.role.tabi), conf: !!(q.famConflict || q.review357) };
      if (q.role) { o.n = q.role.notes; o.R = { en: q.role.en.t, tr: q.role.tr.t }; }
      o.s = cn.steps.map(s => ({ k: s.kind, en: plain(s.en), tr: plain(s.tr), t: s.term ? s.term.ar || '' : '', tn: s.term ? [s.term.en || '', s.term.tr || ''] : null, c: s.cite && s.cite.ar ? [s.cite.ar, s.cite.book || ''] : null, d: s.ded || s.dc || s.df || s.fded ? 1 : 0 })); }
    try { const g = AmilEngine.word(sen, i); if (g) o.g = { k: g.kind, i: g.amil == null ? null : g.amil, w: g.amil != null && sen.tokens[g.amil] ? sen.tokens[g.amil].s.full : '' }; } catch (e) {}
    // the word in the other cases, as the engine writes it — offered only when the engine's own writing of the authored case IS the author's word
    const k = o.r && o.r.kase, seg = t.segments || [], enc = seg.length > 1 && seg[seg.length - 1].pos === 'pron';
    if (k && !o.r.mahall && !o.r.built && !enc && o.r.manner !== 'taqdiri') {
      if (o.r.verb === 'mudari' && /[ُْ]$|[^ّ]َ$|َّ?$/.test(w) && /[ء-ي]ّ?[ًٌٍَُِْ]$/.test(w) && !/[ونيا][ًٌٍَُِْ]?$/.test(w)) { const L = { raf: 'ُ', nasb: 'َ', jazm: 'ْ' }; if (L[k] && w.endsWith(L[k])) { o.x = {}; for (const z of Object.keys(L)) o.x[z] = w.slice(0, -1) + L[z]; if (/ّ.$/.test(w)) delete o.x.jazm; } }
      else if (o.r.role && k !== 'jazm') { const ge = (st.glossary && st.glossary[t.lex]) || {}; const mud = /مضاف(?!\s*إليه)(\s|$|[،.])/.test(nfc(t.irab.ar).replace(/[ً-ْٰ]/g, '').split(/ — |؛/)[0]);
        const wr = z => { try { const q = AlamaEngine.write(w, z, { mudaf: mud, propn: t.pos === 'propn', root: ge.root }); return q && q.ok !== false ? nfc(q.out || q.w || q.word || '') : ''; } catch (e) { return ''; } };
        if (wr(k) === w) { const X = {}; for (const z of ['raf', 'nasb', 'jarr']) { const q = wr(z); if (q) X[z] = q; } o.x = X; } else o.xno = wr(k) || '-'; } }
    return o; });
  return JSON.stringify({ id, al: rows.length ? 1 : 0, t: T });
});

(async () => {
  const out = arg('--out'); if (!out) { console.error('usage: edu_facts.js --out FILE.jsonl [--limit n]'); process.exit(2); }
  const have = new Set(); if (fs.existsSync(out)) for (const l of fs.readFileSync(out, 'utf8').split('\n')) if (l.trim()) { try { have.add(JSON.parse(l).id); } catch (e) {} }
  const { chromium } = require('playwright-core');
  const c = [process.env.CHROMIUM_PATH, '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome', '/usr/bin/chromium'].find(p => p && fs.existsSync(p));
  require('../page_ready')();   // (v380-SIZE) the page on disk is this tree's
  const browser = await chromium.launch({ executablePath: c, args: ['--no-sandbox'] }); const page = await browser.newPage();
  await page.addInitScript(() => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} });
  await page.goto('file://' + path.join(ROOT, 'prototype/reader.html'), { timeout: 600000 });
  await page.waitForFunction(() => typeof window.__qissaBootedAt === 'number' && typeof STORIES !== 'undefined' && STORIES.length > 10, null, { timeout: 600000 });
  page.setDefaultTimeout(0);
  if (arg('--alama')) { console.log(await page.evaluate(() => JSON.stringify(AlamaEngine.write('كِتَابٌ', 'nasb', {})))); await browser.close(); return; }
  let keys = await page.evaluate(() => { const k = []; STORIES.forEach((st, a) => st.chapters.forEach((ch, c) => ch.sentences.forEach((s, d) => { if (!Lahn491.any(s)) k.push([a, c, d, st.id + ':' + ch.n + ':' + s.id]); }))); return k; });
  keys = keys.filter(k => !have.has(k[3])); if (arg('--limit')) { const n = +arg('--limit'), step = Math.max(1, Math.floor(keys.length / n)); keys = keys.filter((_, i) => i % step === 0).slice(0, n); }
  console.log(`edu_facts: ${keys.length} sentences to run (${have.size} already in ${out})`); const t0 = Date.now();
  for (let x = 0; x < keys.length; x += 50) { const lines = await page.evaluate(SENT, keys.slice(x, x + 50).map(k => k.slice(0, 3)));
    fs.appendFileSync(out, lines.join('\n') + '\n'); if ((x / 50) % 20 === 0) console.log(`  ${Math.min(x + 50, keys.length)} / ${keys.length} · ${((Date.now() - t0) / 1000).toFixed(0)} s`); }
  await browser.close(); console.log(`done in ${((Date.now() - t0) / 1000).toFixed(0)} s`);
})().catch(e => { console.error('FAIL', e); process.exit(2); });
