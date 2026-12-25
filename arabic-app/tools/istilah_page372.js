#!/usr/bin/env node
// tools/istilah_page372.js — (v372-QWD) the page's own record of the grammarians' vocabulary (Istilah372), for its Python twin.
//
//   node tools/istilah_page372.js [OUT.json] [OUT2.json]   (defaults: qissa_core/tests/fixtures/istilah_page.json, …/qawaid372_page.json — Qawaid372's record)
//
// Written: every head as the page builds it (citation, root, wazn — by rule or the books' scale — and what the rule computed, the forms, noIndex),
// the keys the noun index took from it, the peel and the answer for a fixed list of probe words, and three shelf facts the twin cannot compute
// itself: which head keys a glossary already owns (must be none), which heads are a verb the shelf conjugates (must be exactly the noIndex ones),
// and, for every word of the 218 terms, whether the shelf or this table owns it (every one must be owned).
// qissa_core/tests/test_istilah.py reads the file; «v372-QWD» in the smoke suite runs the same facts live.
const fs = require('node:fs'), path = require('node:path');
const ROOT = path.resolve(__dirname, '..');
const MAIN = require.main === module;
const OUT = path.resolve((MAIN && process.argv[2]) || path.join(ROOT, 'qissa_core/tests/fixtures/istilah_page.json'));
const OUT2 = path.resolve((MAIN && process.argv[3]) || path.join(ROOT, 'qissa_core/tests/fixtures/qawaid372_page.json'));
// (v372-QWD) Qawaid372's record: sentences typed bare, the analyzer's rows (the fields the rules read), decide's out before and after the rules
const QSENT = ['قالوا سبحانك لا علم لنا', 'سبحانه وتعالى عما يشركون', 'سبحان الله والحمد لله', 'فسبحان الذي بيده ملكوت كل شيء', 'ومن يغفر الذنوب إلا الله', 'فمن حج البيت أو اعتمر',
  'ومن الناس من يقول آمنا بالله', 'من يعمل سوءا يجز به', 'من جاء بالحسنة فله عشر أمثالها', 'يسجد له من في السماوات', 'إلا من اتخذ عند الرحمن عهدا', 'ومن معه من المؤمنين',
  'زيد قائم', 'رجل في الدار', 'سلام هي حتى مطلع الفجر', 'من أنت', 'خرج من بيته', 'من كان يريد العزة فلله العزة'];
const PROBES = ['محذوف', 'بمحذوف', 'محذوفة', 'المحذوفة', 'لمحذوف', 'محذوفا', 'والمحذوف', 'مبتدأ', 'للمبتدأ', 'ومبتدأ', 'منصوبا', 'منصوبة', 'المنصوبات', 'ماض', 'الماضي',
  'ثان', 'الثاني', 'ثانية', 'مستأنفة', 'فالمستأنفة', 'معترضة', 'الفعلية', 'ملغى', 'ملغاة', 'مستثنى', 'تبرئة', 'جحد', 'الجحد', 'نسخة', 'نسخته', 'نسخ', 'تشديده', 'بإسقاط',
  'التنازع', 'مزحلقة', 'زائدة', 'كتاب', 'المبتدأ', 'تفسيرية', 'الاعتراضية', 'بالاستئنافية', 'مناب', 'منابه', 'قسمية', 'ضمنية'];
/* the record, written from an open page (the smoke check «v372-QWD» hands its own) */
async function dumpOn(page, OUT, OUT2, errs) {
  errs = errs || [];
  const rec = await page.evaluate(PROBES => {
    const m = RootFinder.nounIndex(), I = Istilah372;
    const heads = I.entries().map(e => ({ cit: e.cit, lemma: e.lemma, root: e.root, pos: e.pos, kind: e.kind, verbal: e.verbal, wazn: e.wazn, waznBy: e.waznBy, computed: e.computed, noIndex: e.noIndex, hold: e.hold, forms: e.forms,
      shelfOwns: (() => { const x = m.get(I.bare(e.cit)); return !!x && x.via !== 'istilah372'; })(),   // the head itself: never a glossary's word
      shelfKeys: e.forms.filter(f => (f[1] === 'masc' || f[1] === 'pl') && (() => { const x = m.get(f[0]); return !!x && x.via !== 'istilah372'; })()).map(f => f[0]),   // a definite twin or a plural the shelf already owns
      verbOnShelf: (() => { try { const c = RootFinder.fromCorpus(I.bare(e.cit)); return !!(c && c.cell); } catch (er) { return false; } })() }));
    const indexed = []; for (const [k, v] of m) if (v && v.via === 'istilah372') indexed.push([k, v.viaPlural ? 'pl' : 'masc']);
    const probes = PROBES.map(w => { const h = I.lookup(w); return { w, cands: I.candidates(w), hit: h ? { cit: h.e.cit, form: h.form, key: h.key } : null }; });
    const closed = new Set(['من', 'ما', 'لم', 'لا', 'له', 'به', 'فيه', 'معه', 'عليه', 'منه', 'إليه', 'لأجله', 'أجله', 'يسم', 'فاعله', 'و']);
    const termWords = (I.data().terms || []).map(t => ({ term: t.term, words: String(t.term).normalize('NFC').split(/\s+/).map(x => I.bare(x)).filter(x => x && !closed.has(x)).map(x => /^ال/.test(x) && x.length > 3 ? x.slice(2) : x) }))
      .map(t => ({ term: t.term, words: t.words.map(x => { const a = m.get(x); let by = a ? (a.via === 'istilah372' ? 'table' : 'shelf') : '';
        if (!by && I.lookup(x)) by = 'table'; if (!by) { try { const c = RootFinder.fromCorpus(x); if (c && c.cell) by = 'verb'; } catch (e) {} }
        if (!by) { try { const n = DabtEngine.lex(x, true); if (n) by = 'shelf'; } catch (e) {} } return [x, by]; }) }));
    /* (v379-QWD) a head a story owns too: in the grammarians' prose the term's sense, in a story the glossary's */
    const prose = ['والجملة معترضة لا محل لها من الإعراب', 'الجملة المعترضة بين المبتدأ والخبر', 'والتنازع أن يتوجه عاملان إلى معمول واحد', 'رأيت الفجر المعترض في الأفق', 'وقع التنازع بين الشريكين', 'هذا باب التنازع في العمل'].map(t => {
      I.off379 = true; const rows = SentenceAnalyzer.analyze(t); I.off379 = false; return { text: t, rows: rows.map(r => ({ w: r.w, kind: r.kind || '', pk: r.pk || '', enc: r.enc || '', lemma: r.lemma || '' })), at: I.prose379(rows).map(([i, e]) => [i, e.cit]) }; });
    return { fed: I.fed, heads, prose, indexed: indexed.sort((a, c) => a[0] < c[0] ? -1 : 1), probes, termWords };
  }, PROBES);
  const dev = fs.readFileSync(path.join(ROOT, 'content/eval/iarab372_quran_dev.jsonl'), 'utf8').split('\n').filter(Boolean).map(l => JSON.parse(l)).filter(r => r.n >= 4 && r.n <= 25).slice(0, 60).map(r => r.text);
  const q = await page.evaluate(S => { const strip = x => String(x || '').normalize('NFC').replace(/[ً-ْٰـۖ-ۭ]/g, ''); const F = ['w', 'kind', 'pk', 'al', 'enc', 'alam', 'pos', 'afterJarr', 'fusedJarr'];
    return S.map(t0 => { const t = strip(t0); const rows = SentenceAnalyzer.analyze(t); let d = null; try { d = DabtEngine.decide(rows); } catch (e) { d = { out: [] }; }
      const pick = o => ({ rule: (o && o.rule) || null, k: (o && o.k) || null }); const before = (d.out || []).map(pick); Qawaid372.apply(rows, d);
      /* Q2 is asked of the rows the walk gives BEFORE the re-read (Qawaid372 off for that one call), with the lexicon's facts of every word */
      const on0 = Qawaid372.on; Qawaid372.on = false; let raw = null; try { raw = SentenceAnalyzer.analyze(t); } finally { Qawaid372.on = on0; }
      const facts = raw.map(r => Qawaid372.facts(r.w)); const q3 = Qawaid372.manAt(raw, w => Qawaid372.facts(w));
      return { text: t, rows: rows.map(r => Object.fromEntries(F.map(k => [k, r[k] === undefined ? null : r[k]]))), before, after: (d.out || []).map(o => Object.assign(pick(o), o && o.q372 ? { q372: o.q372 } : {})),
        raw: raw.map(r => Object.fromEntries(F.map(k => [k, r[k] === undefined ? null : r[k]]))), facts, q3, reread: rows.map(r => r.q372 || null) }; }); }, QSENT.concat(dev));
  fs.mkdirSync(path.dirname(OUT2), { recursive: true }); fs.writeFileSync(OUT2, JSON.stringify({ made: 'tools/istilah_page372.js', sentences: q }, null, 0) + '\n');
  console.log(`qawaid372: ${q.length} sentences, ${q.reduce((a, x) => a + x.after.filter(o => o.q372).length, 0)} words renamed → ${OUT2}`);
  rec.made = 'tools/istilah_page372.js'; rec.pageErrors = errs.length;
  fs.mkdirSync(path.dirname(OUT), { recursive: true }); fs.writeFileSync(OUT, JSON.stringify(rec, null, 1) + '\n');
  const unowned = rec.termWords.flatMap(t => t.words.filter(w => !w[1]).map(w => t.term + ':' + w[0]));
  const line = `istilah372: ${rec.heads.length} heads, ${rec.fed} keys fed, ${rec.probes.length} probes, ${rec.termWords.length} terms (${unowned.length} words unowned${unowned.length ? ': ' + unowned.join(' ') : ''}) · page errors ${errs.length} → ${OUT}`;
  return { rec, q, line };
}
async function main() {
  const { chromium } = require('playwright-core');
  const exe = [process.env.CHROMIUM_PATH, '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome', '/usr/bin/chromium'].find(p => p && fs.existsSync(p));
  require('./page_ready')();   // (v380-SIZE) the page on disk is this tree's
  const b = await chromium.launch({ executablePath: exe, args: ['--no-sandbox'] }); const page = await b.newPage(); const errs = [];
  page.on('pageerror', e => errs.push(String(e).slice(0, 200)));
  await page.addInitScript(() => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} });
  await page.goto('file://' + path.join(ROOT, 'prototype/reader.html'), { timeout: 300000 });
  await page.waitForFunction(() => typeof window.__qissaBootedAt === 'number' && typeof STORIES !== 'undefined' && STORIES.length > 10, null, { timeout: 300000 });
  const D = await dumpOn(page, OUT, OUT2, errs); console.log(D.line);
  await b.close(); process.exit(errs.length ? 1 : 0);
}
module.exports = { dumpOn };
if (require.main === module) main().catch(e => { console.error('FAIL', e); process.exit(2); });
