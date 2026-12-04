// v368-M (tag mughni368) — the probe of the two particle ledgers and of Mughnī's Bāb 2, evaluated INSIDE the built page (by
// tools/ledger/mughni_prove.js and by the smoke check «v368-M»). probes: [{s, w?, at?}] — s through SentenceAnalyzer + Murib.line.
// With w: the line of the word whose letters are w's (harakāt folded). With at: the word at that index, plus JumlaMahallEngine's
// verdicts for the sentence (rule, seat, maḥall, the clause's span).
(probes) => {
  const H = x => String(x || '').normalize('NFC').replace(/[ً-ْٰـ]/g, '').replace(/[أإآٱ]/g, 'ا').replace(/ى/g, 'ي').replace(/ة/g, 'ه');
  return probes.map(p => {
    try {
      const rows = SentenceAnalyzer.analyze(p.s);
      const lines = rows.map((r, i) => H((Murib.line(rows, i) || {}).ar));
      const k = p.at != null ? (p.at < rows.length ? p.at : -1) : rows.findIndex(r => H(r.w).replace(/[^ء-ي]/g, '') === H(p.w).replace(/[^ء-ي]/g, ''));
      const o = { k, line: k < 0 ? '' : lines[k], n: rows.length };
      if (p.at != null) {
        let vs = []; try { vs = JumlaMahallEngine.all(rows).map(v => ({ i: v.i, lo: v.lo, hi: v.hi, rule: v.rule, seat: v.seat, mahall: v.mahall || null, alt: v.alt || null })); } catch (e) { vs = [{ err: e.message }]; }
        o.jm = vs; let jl = ''; try { jl = H((JumlaMahallEngine.line(rows, k) || {}).ar || ''); } catch (e) {} o.jline = jl.slice(0, 200);
        o.all = rows.map((r, i) => H(r.w) + ': ' + lines[i]).join(' | ').slice(0, 700);
      }
      return o;
    } catch (e) { return { k: -1, line: '', err: e.message }; }
  });
}
