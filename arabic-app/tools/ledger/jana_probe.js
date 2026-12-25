// v365-N (tag jana365) — the Janā ledger's probe, evaluated INSIDE the built page (by tools/ledger/jana_prove.js and by the smoke
// check «v365-N — al-Janā al-dānī»). probes: [{s, w}] — s through SentenceAnalyzer + Murib.line; returns for each the line of the
// word whose letters are w's (harakāt folded), or of the word that carries w as a proclitic host, plus every word's line.
(probes) => {
  const H = x => String(x || '').normalize('NFC').replace(/[ً-ْٰـ]/g, '').replace(/[أإآٱ]/g, 'ا').replace(/ى/g, 'ي').replace(/ة/g, 'ه');
  return probes.map(p => {
    try {
      const rows = SentenceAnalyzer.analyze(p.s);
      const lines = rows.map((r, i) => H((Murib.line(rows, i) || {}).ar));
      const k = rows.findIndex(r => H(r.w) === H(p.w));
      return { k, line: k < 0 ? '' : lines[k], all: rows.map((r, i) => H(r.w) + ': ' + lines[i]).join(' | ').slice(0, 900) };
    } catch (e) { return { k: -1, line: '', all: 'ERR ' + e.message }; }
  });
}
