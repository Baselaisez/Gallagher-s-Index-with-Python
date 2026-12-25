// v368-Q (tag qatr368) — two measures of class Qatr368 in the built page, ONE page session:
//   node tools/ledger/qatr_measure.js <out.json>
// (1) corpus: every token of every story through SentenceAnalyzer + Murib.line; where a Qatr368 rule shaped the line (`qatr368`), the line
//     WITHOUT the rule (Qatr368.off) and the AUTHORED line are read: `agree` = the authored line names what the rule says (KEY),
//     `against` = the authored line names what the rule replaced (X) and not what it says — a new contradiction (an OFFERED rule, which
//     keeps the engine's own word beside its own, has no X);
// (2) speed, A/B interleaved: analyze + every word's line over the same 200 corpus sentences, 5 rounds each way, medians (ms).
// (3) probes off: with QATR_PROBES=<in.json> the ledger's probes are also answered with the rules OFF (the «before» of the ledger).
const { chromium } = require('playwright-core'); const fs = require('fs'); const path = require('path');
const fn = () => {
  const S = x => String(x || '').normalize('NFC').replace(/[ً-ْٰـ]/g, '').replace(/[أإآٱ]/g, 'ا').replace(/ى/g, 'ي').replace(/ة/g, 'ه');
  const KEY = { taTanith: /تانيث/, khamsaHadhf: /حذف النون/, nunNiswa: /نون النسوه|مبني علي السكون/, mubKhabar2: /خبر/, khabarThani: /خبر/, lawlaDamir: /مبتدا/,
    kanaZaida: /زائد|تعجب/, inKhayran: /خبر.*كان/, lamIbtida: /لام الابتداء|المزحلقه|لام التوكيد|لام توكيد/, zannaThani: /مفعول به ثان/, taliqAyy: /مبتدا|خبر/, bisaTamyiz: /تمييز/,
    mustaghath: /مستغاث/, nudba: /ندب/, ammaMaful: /مفعول به/, faTartib: /عطف|عاطف|ترتيب|تعقيب/, lakinAtf: /عطف|عاطف|معطوف/ };
  const X = { mubKhabar2: /بدل/, bisaTamyiz: /مفعول به/, lakinAtf: /مبتدا|ابتداء|استئناف/, ammaMaful: /مبتدا/, faTartib: /رابط|تفريع|تفصيل|استئناف|تعليل|سببي|جواب/, nunNiswa: /ثبوت النون/, khamsaHadhf: /ثبوت النون/ };
  const out = {}; let n = 0, sents = 0; const sample = []; let c = 0;
  for (const st of STORIES) for (const ch of (st.chapters || [])) for (const sn of (ch.sentences || [])) { const T = sn.tokens || []; if (!T.length) continue;
    const text = T.map(t => t.s.full).join(' '); if (T.length >= 4 && (c++ % 37) === 0 && sample.length < 200) sample.push(text);
    let rows; try { Qatr368.off = false; rows = SentenceAnalyzer.analyze(text); } catch (e) { continue; } if (rows.length !== T.length) continue; sents++;
    for (let i = 0; i < T.length; i++) { let L; try { L = Murib.line(rows, i); } catch (e) { continue; } n++;
      if (!L || !L.qatr368) continue; const k = L.qatr368, o = out[k] || (out[k] = { n: 0, authored: 0, agree: 0, against: 0, L: [] }); o.n++;
      Qatr368.off = true; let B = null; try { if (typeof Nahw342Engine !== 'undefined') Nahw342Engine._lo = null; B = Murib.line(SentenceAnalyzer.analyze(text), i); } catch (e) {} Qatr368.off = false;
      const A = S((T[i].irab || {}).ar); if (A.trim()) o.authored++;
      const ag = !!A && KEY[k].test(A), con = !!A && !ag && !!X[k] && X[k].test(A); if (ag) o.agree++; if (con) o.against++;
      if (!ag && o.L.length < 25) o.L.push((con ? 'AGAINST ' : '') + st.id + ':' + ch.n + ':' + sn.id + ':' + (i + 1) + ' ' + T[i].s.full + ' | A: ' + A.slice(0, 140) + ' | E: ' + S(L.ar).slice(0, 140) + ' | B: ' + S((B || {}).ar).slice(0, 90)); } }
  const run = off => { Qatr368.off = off; const t0 = performance.now(); let k = 0;
    for (const s of sample) { const rows = SentenceAnalyzer.analyze(s); for (let i = 0; i < rows.length; i++) { const L = Murib.line(rows, i); if (L) k++; } } Qatr368.off = false; return performance.now() - t0; };
  run(true); run(false);   // warm both ways
  const off = [], on = []; for (let r = 0; r < 5; r++) { if (r % 2) { on.push(run(false)); off.push(run(true)); } else { off.push(run(true)); on.push(run(false)); } }
  const med = a => a.slice().sort((x, y) => x - y)[2];
  return { tokens: n, sents, out, speed: { sentences: sample.length, words: sample.reduce((a, s) => a + s.split(' ').length, 0), off_ms: off.map(x => +x.toFixed(1)), on_ms: on.map(x => +x.toFixed(1)), off_median: +med(off).toFixed(1), on_median: +med(on).toFixed(1) } };
};
(async () => {
  require('../page_ready')(process.env.SMOKE_READER);   // (v380-SIZE) the page on disk is this tree's
  const b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH }); const p = await b.newPage();
  await p.addInitScript(() => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} });
  await p.goto('file://' + path.resolve(process.env.SMOKE_READER || path.join(__dirname, '../../prototype/reader.html')), { waitUntil: 'load', timeout: 600000 });
  await p.waitForFunction(() => typeof SentenceAnalyzer !== 'undefined' && typeof Murib !== 'undefined' && typeof Qatr368 !== 'undefined' && typeof STORIES !== 'undefined' && STORIES.length > 10, null, { timeout: 600000, polling: 1000 });
  const res = await p.evaluate(fn);
  if (process.env.QATR_PROBES) { const src = fs.readFileSync(path.join(__dirname, 'jana_probe.js'), 'utf8'); const f = src.slice(src.indexOf('(probes)'));
    res.probes_off = await p.evaluate(([f, ps]) => { Qatr368.off = true; try { return (0, eval)('(' + f + ')')(ps); } finally { Qatr368.off = false; } }, [f, JSON.parse(fs.readFileSync(process.env.QATR_PROBES, 'utf8'))]); }
  fs.writeFileSync(process.argv[2], JSON.stringify(res, null, 1)); await b.close();
  const o = res.out; console.log(res.tokens, 'tokens', res.sents, 'sentences |', Object.keys(o).map(k => `${k} ${o[k].n} (agree ${o[k].agree}, against ${o[k].against})`).join(' · '), '| speed', JSON.stringify(res.speed));
})();
