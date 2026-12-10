// v371-F — Jāmī's examples through the engines, INSIDE the page (tools/ledger/fawaid_prove.js and the smoke check «v371-F — …» share it).
//   {s, re}       the example as printed (or, for a hand probe, vowelled by us): SentenceAnalyzer + Murib.line; ok when SOME word's line names re
//   {s, w, re}    … the line of the word w (letters only) names re
// Lines are compared on letters (harakāt stripped, أإآٱ → ا, ى → ي, ة → ه, ؤ ئ → ء) — re is written in the same folding.
module.exports = `(() => {
  const H = x => String(x || '').normalize('NFC').replace(/[ً-ْٰـ]/g, '').replace(/[أإآٱ]/g, 'ا').replace(/ى/g, 'ي').replace(/ة/g, 'ه').replace(/[ؤئ]/g, 'ء');
  const memo = new Map();
  const run = p => { try {
    let rows = memo.get(p.s); if (!rows) { rows = SentenceAnalyzer.analyze(p.s); memo.set(p.s, rows); }
    const re = new RegExp(p.re); const lines = rows.map((r, i) => { let l = ''; try { l = H((Murib.line(rows, i) || {}).ar); } catch (e) {} return l; });
    if (p.w) { const i = rows.findIndex(r => H(r.w).replace(/[^ء-ي]/g, '') === H(p.w).replace(/[^ء-ي]/g, '')); if (i < 0) return { ok: false, got: 'no word' };
      return { ok: re.test(lines[i]), got: lines[i].slice(0, 200) }; }
    const k = lines.findIndex(l => re.test(l)); return { ok: k >= 0, got: (k >= 0 ? rows[k].w + ': ' + lines[k] : lines.join(' | ')).slice(0, 240) };
  } catch (e) { return { ok: false, got: 'ERR ' + e.message }; } };
  return { run };
})()`;
