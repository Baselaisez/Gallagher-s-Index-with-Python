// v371-P (round 3) — the page side of «the case engine's twins agree» (tools/case_agree.py; qissa_core/core_grammar/nahw/case.py, sign.py).
// For every authored sentence of the shelf: SentenceAnalyzer.analyze's rows (the fields CaseEngine.claim reads), CaseEngine.claim on every
// row, the other engines' answers the claim consults (the oracle, not twinned yet), the case the AUTHORED iʿrāb line names (CaseEngine.humanCase,
// aligned as engineCheck aligns it), and SignEngine.classify on every token with the options SignEngine.audit builds (MamnuEngine.verdict's
// answers logged). One JSON line per sentence; the first line is {head, MABNI, JARR}.
//   dump(page, outPath, {limit, withAr}) — used by the smoke check;   node tools/case_page371.js OUT.jsonl [--ar]  (LIMIT=n) — standalone.
const fs = require('fs'), path = require('path');
const SENTENCE = ([fs0, withAr]) => fs0.map(([a, c, d]) => { const st = STORIES[a], sen = st.chapters[c].sentences[d], text = sen.tokens.map(t => t.s.full).join(' ');
      let rows = []; try { rows = SentenceAnalyzer.analyze(text); } catch (e) { return JSON.stringify({ id: st.id + ' ' + st.chapters[c].n + ':' + sen.id, err: String(e.message || e) }); }
      /* (v372-ENG) the claims are read ONCE: CaseEngine.claim rewrites no row. Until v372 an engine the claim consults did (DabtEngine.decide,
         reached through AdadEngine.claim330 → Murib.ruleOf → Murib._decide: al-sira-al-nabawiyya-nadwi 116:s2, «أَبْعَدَ» verb → noun) and this
         tool read the claims again until the rows stood still (v371-Q); the number's seat now asks the decision on a copy. `rw` marks a
         sentence whose rows moved under the one read — the check fails on any. */
      const sig = () => rows.map(r => [r.kind, r.pk, r.cell ? r.cell.tense : '', r.lemma, !!r.__kindNoun].join('|')).join('\n');
      const read = () => rows.map((_, i) => { try { return CaseEngine.claim(rows, i); } catch (e) { return { err: String(e.message || e) }; } });
      const s0 = sig(), claims = read(), rw = sig() !== s0 ? 1 : 0;
      const T = (f) => { try { return f(); } catch (e) { return { err: String(e && e.message || e).slice(0, 80) }; } };
      const pick = r => ({ w: r.w, kind: r.kind, pk: r.pk, cell: r.cell ? { tense: r.cell.tense, form: r.cell.form, gov: r.cell.gov, i: r.cell.i, person: r.cell.person } : null, lemma: r.lemma, root: r.root, enc: r.enc, seg: r.seg,
        afterJarr: !!r.afterJarr, fusedJarr: !!r.fusedJarr, construct: r.construct ? { letter: r.construct.letter } : null, notes: (r.notes || []).map(z => z.en || ''),
        tawkid326: r.tawkid326 ? { bina: r.tawkid326.bina, gov: r.tawkid326.gov } : null, adad330: r.adad330 ? { part: r.adad330.part } : null, sure: !!r.sure,
        punct: r.punct || null, kindNoun: !!r.__kindNoun, ya163: !!r.__ya163, ya187: !!r.__ya187, nahy: !!r.nahy, wazn: r.wazn, realize: r.realize ? { cases: r.realize.cases, manner: r.realize.manner, by: r.realize.by } : null });
      const R = rows.map(pick);
      const nounOf = s => T(() => { const e = RootFinder.nounFromCorpus(s); return e ? { pos: e.pos || '', lemma: e.lemma || '', gloss: e.gloss ? { en: e.gloss.en || '', tr: e.gloss.tr || '' } : null, plural: e.plural || '' } : null; });
      const O = rows.map((r, i) => { const o = {}, kind = String(r.kind || '');
        let w = (r.w || '').normalize('NFC').replace(/[«»،.:!؟\s]/g, ''); const segs = r.seg || [], lastSeg = stripAr(segs[segs.length - 1] || '').replace(/[^ء-ي]/g, '');
        if (segs.length >= 2 && /^(هم|كم)$/.test(lastSeg) && !kind.startsWith('verb')) w = w.replace(/([هك][ُِ]م)ُ$/, '$1ْ');
        if (!kind.startsWith('verb')) o.ismFil = T(() => !!IsmFilEngine.read(rows, i));
        if (i > 0 && kind.startsWith('noun')) o.laMudaf = T(() => !!CaseEngine.laMudaf330(rows, i));
        if (r.adad330) o.adad = T(() => AdadEngine.claim330(rows, i) || null);
        if (kind === 'particle') return o;
        o.zarf = T(() => TaalluqEngine.zarfBase328(r)); o.endV = T(() => TaalluqEngine.endVowel328(r));
        o.alifSeat = (() => { try { return !!DabtEngine.alifSeat(r); } catch (e) { return false; } })();
        o.office = T(() => Murib.officeCase(rows, i)); o.pure = T(() => { const q = (Murib._decidePure(rows).out || [])[i]; return q ? { k: q.k || null, rule: q.rule || null } : null; });
        const pv = i > 0 ? rows[i - 1] : null, pw = pv ? String(pv.w || '').normalize('NFC').replace(/[«»،.:!؟\s]/g, '') : '';
        o.nn = {}; for (const s of [w, w.replace(/^[وف]َ/, ''), pw]) if (s && !(s in o.nn)) o.nn[s] = nounOf(s);
        o.dip = T(() => { const n0 = RootFinder.nounFromCorpus(w); return !!DabtEngine.diptote(w, n0 ? String(n0.lemma || '').split(/[()\s]/)[0] : '', r.root, !!(n0 && /propn/.test(n0.pos || ''))); });
        o.mamnu = T(() => { const mv = MamnuEngine.verdict(w.replace(/^[وف]َ/, ''), {}); return mv ? { sure: !!mv.sure, barred: !!mv.barred, mabni: !!mv.mabni } : null; });
        return o; });
      /* the second gauge: the case the authored iʿrāb line names (the page's own reader, CaseEngine.humanCase, as engineCheck aligns it) */
      const toks = sen.tokens || [];
      const G = toks.map((t, i) => { const r = rows[i] || {}; const al = !!r.w && !Lahn491.tok(t) /* (v491-STA) a quoted mistake is judged by nobody */ && stripAr(r.w).replace(/[^ء-ي]/g, '') === stripAr(t.s.full).replace(/[^ء-ي]/g, '');
        let h = null; try { h = CaseEngine.humanCase((t.irab || {}).ar); } catch (e) { h = null; }
        return { al, h: h || null, ar: withAr && h ? String((t.irab || {}).ar || '').slice(0, 220) : undefined }; });
      /* the sign classes: SignEngine.classify on every token, the options as SignEngine.audit builds them; MamnuEngine.verdict's answers logged */
      const MV0 = MamnuEngine.verdict; let LOG = null;
      MamnuEngine.verdict = function (g, o) { const v = MV0.apply(this, arguments); if (LOG) LOG[String(g) + '|' + (o && o.propn !== undefined ? !!o.propn : 'u')] = v ? { sure: !!v.sure, barred: !!v.barred, mabni: !!v.mabni, causes: v.causes || [], propn: !!v.propn } : null;   /* (v371-G) «u»: asked with no pos (behind a fused jarr letter); propn: the pos the verdict judged by */ return v; };
      const SG = toks.map((t, i) => { const ar = Lahn491.tok(t) ? '' : String((t.irab || {}).ar || '').normalize('NFC'); let a = null; try { a = ar ? SignEngine.authored(ar) : null; } catch (e) { a = null; }
        const w = (t.s || t.surface || {}).full || '', nx = toks[i + 1], ge = (st.glossary || {})[t.lex] || {};
        const opt = { pos: t.pos, manqusHint: a ? a.why : undefined, lex: t.lex, lemma: ge.lemma, plural: ge.plural, cell: t.cell, kase: a ? a.kase : undefined, tags: t.grammar,
          next: nx ? { w: (nx.s || nx.surface || {}).full || '', pos: nx.pos } : null, rhyme: !nx && toks.some(x => x.punctAfter === '•') };
        LOG = {}; let c; try { c = SignEngine.classify(w, opt); c = c ? { cls: c.cls, why: c.why, word: c.word, viaTag: c.viaTag, mamnu: c.mamnu } : null; } catch (e) { c = { err: String(e && e.message || e).slice(0, 80) }; }
        const mv = LOG; LOG = null;
        const o2 = Object.assign({}, opt, { cell: opt.cell ? { tense: opt.cell.tense } : opt.cell }); for (const k of Object.keys(o2)) if (o2[k] === undefined) delete o2[k];
        return { w, opt: o2, c, mv }; });
      MamnuEngine.verdict = MV0;
      return JSON.stringify({ id: st.id + ' ' + st.chapters[c].n + ':' + sen.id, rows: R, claims, o: O, g: G, sg: SG, rw: rw || undefined }); });
async function dump(page, out, opt = {}) {
  const keys = await page.evaluate(() => { const k = []; STORIES.forEach((st, a) => st.chapters.forEach((ch, c) => ch.sentences.forEach((s, d) => k.push([a, c, d])))); return k; });
  const ks = keys.slice(0, opt.limit || keys.length), fd = fs.openSync(out, 'w');
  fs.writeSync(fd, await page.evaluate(() => JSON.stringify({ head: true, MABNI: IrabSign.MABNI, JARR: [...TaalluqEngine.JARR] })) + '\n');
  let n = 0;
  for (let x = 0; x < ks.length; x += 200) { const lines = await page.evaluate(SENTENCE, [ks.slice(x, x + 200), !!opt.withAr]); fs.writeSync(fd, lines.join('\n') + '\n'); n += lines.length; }
  fs.closeSync(fd); return n;
}
module.exports = { dump };
if (require.main === module) (async () => {
  const { chromium } = require('playwright-core'), APP = path.resolve(__dirname, '..');
  require('./page_ready')();   // (v380-SIZE) the page on disk is this tree's
  const b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH }), p = await b.newPage();
  await p.addInitScript(() => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} });
  await p.goto('file://' + path.join(APP, 'prototype/reader.html'), { waitUntil: 'load', timeout: 600000 });
  await p.waitForFunction(() => typeof CaseEngine !== 'undefined' && typeof STORIES !== 'undefined' && STORIES.length > 10, null, { timeout: 600000, polling: 1000 });
  const t0 = Date.now(), n = await dump(p, process.argv[2], { limit: +(process.env.LIMIT || 0), withAr: process.argv.includes('--ar') });
  console.log('sentences', n, 'in', Math.round((Date.now() - t0) / 1000), 's'); await b.close();
})();
