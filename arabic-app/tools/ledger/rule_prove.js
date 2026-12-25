// v373-RULE — runs the extractor's probes in the built page once: node tools/ledger/rule_prove.js <in.json> <out.json>
// The naḥw probes go through tools/ledger/aqil_probe.js and the iʿlāl ones through tools/ledger/sarf_probe_eval.js as they are; added here
// are two questions no runner asked: IsmEngine's diminutive and nisba of a word. in: [{t, s, w, want}], out: [{ok, got, silent?, offered?}].
//   office {s, w, want}  the line of word w of s gives the office · bab {s, want} some word's line gives it
//   ilal   {s: aṣl, w}   IlalEngine.derive(aṣl) spells w
//   tasgir / nisba {w, want}  the engine builds the book's form (letters, and the vowels where both write them); `silent` = it refuses
const { chromium } = require('playwright-core'); const fs = require('fs'); const path = require('path');
const RUN = `(([aq, sarf, ps]) => {
  const A = (0, eval)('(' + aq + ')'), S = (0, eval)(sarf);
  const L = x => String(x || '').normalize('NFC').replace(/[\\u064b-\\u0652\\u0670\\u0640]/g, '').replace(/[أإآؤئٱ]/g, c => c === 'ٱ' ? 'ا' : 'ء').replace(/ى/g, 'ي').replace(/^ال(?=..)/, '');
  const M = x => { const o = []; for (const ch of String(x || '').normalize('NFC')) { if (/[\\u064b-\\u0652]/.test(ch)) { if (o.length) o[o.length - 1] += ch; } else if (/[ء-ي]/.test(ch)) o.push(''); } return o; };
  // the vowels the book writes, on all but the last letter, must not contradict the engine's
  const same = (a, b) => { const x = M(a), y = M(b); if (x.length !== y.length) return true; for (let i = 0; i < x.length - 1; i++) { const p = (x[i].match(/[\\u064e-\\u0650\\u0652]/) || [])[0], q = (y[i].match(/[\\u064e-\\u0650\\u0652]/) || [])[0]; if (p && q && p !== q) return false; } return true; };
  return ps.map(p => { try {
    if (p.t === 'office') return A([{ s: p.s, w: p.w.replace(/[^ء-يٱ\\u064b-\\u0652\\u0670]/g, ''), re: p.want }])[0];
    if (p.t === 'bab') return A([{ s: p.s, any: p.want }])[0];
    if (p.t === 'ilal') { const j = typeof Ilal374 === 'undefined' ? null : (a => { const d = IlalEngine.derive(a), o = d && Ilal374.offers(IlalEngine.spell(d.out, d.asl)).flatMap(x => [x.out, x.also]).filter(Boolean).find(x => S.W(x) === S.W(p.w)); return o ? { ok: true, offered: true, got: o } : null; })(S.IN(p.s.replace(/[^ء-يٱ\\u064b-\\u0652\\u0670]/g, '')));   // (v374-QWD) a permitted form is an offer beside the derivation
      const r0 = (() => { const r = S.run({ t: 'ilal', asl: p.s.replace(/[^ء-يٱ\\u064b-\\u0652\\u0670]/g, ''), w: p.w }); return r.ok ? r : (q => q.ok ? { ...q, raw: true } : r)(S.run({ t: 'ilal', asl: p.s, w: p.w, raw: true })); })(); return r0.ok || !j ? r0 : j; }
    const r = p.t === 'tasgir' ? IsmEngine.tasgir2(p.w) : IsmEngine.nisba2(p.w);
    if (!r || r.refuse || !r.out) return { ok: false, silent: true, got: r && r.refuse ? r.refuse.en.slice(0, 160) : 'nothing' };
    const hit = [r.out, r.alt].concat(r.also || []).filter(Boolean).find(o => L(o) === L(p.want) && same(o, p.want));
    return { ok: !!hit, offered: !!hit && hit !== r.out, got: r.out + (r.alt ? ' / ' + r.alt : '') };
  } catch (e) { return { ok: false, got: 'ERR ' + e.message }; } });
})`;
module.exports = RUN;
if (require.main === module) (async () => {
  require('../page_ready')(process.env.SMOKE_READER);   // (v380-SIZE) the page on disk is this tree's
  const b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH }); const p = await b.newPage();
  await p.addInitScript(() => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} });
  await p.goto('file://' + path.resolve(process.env.SMOKE_READER || path.join(__dirname, '../../prototype/reader.html')), { waitUntil: 'load', timeout: 600000 });
  await p.waitForFunction(() => typeof STORIES !== 'undefined' && STORIES.length > 10, null, { timeout: 600000, polling: 1000 });
  const src = fs.readFileSync(path.join(__dirname, 'aqil_probe.js'), 'utf8'), aq = src.slice(src.indexOf('(probes)'));
  const ps = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const out = await p.evaluate(([run, a]) => (0, eval)(run)(a), [RUN, [aq, require('./sarf_probe_eval.js'), ps]]);
  fs.writeFileSync(process.argv[3], JSON.stringify(out)); await b.close();
  console.log('probes', out.length, 'pass', out.filter(x => x.ok).length, 'silent', out.filter(x => x.silent).length);
})();
