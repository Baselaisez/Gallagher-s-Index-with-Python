// v371-S — the Lāmiyya ledger's probes, run INSIDE the page (tools/ledger/lamiyya_prove.js and the smoke check «v371-S — the ledger of the
// Lāmiyya» both pass this source to page.evaluate). A probe runs the book's own example through an engine and answers {v, got}:
//   v = "pass" (the engine says what the book says) · "contra" (the engine says something else — a ⚠ for the hoca) · "silent" (nothing to say:
//   the shelf does not recite the root). The vowels of a probe are OURS (the e-text prints few), for the test only, never shown.
//   bab   {root, bab | babs}          the shelf's own Form I bāb of the root (IlalEngine.babOf) is the book's (one of `babs`)
//   door  {w}                         the 35-door table names the verb (Bab35Engine doors / models); silent when it does not
//   mqr   {root, key, w}              MaqsudEngine's recitation of that door (key I1…I6, II…XIII, R1…R17) holds the word
//   cells {root, form, bab, w}        sarfDerive builds the word (+ the passive and the emphatic) — tools/ledger/sarf_probe_eval.js
//   zm    {root, kasra, w}            IsmEngine.zamanMakan builds the noun of time / place
//   alat  {root, w}                   IsmEngine's heard tool nouns (SEMAI_ALAT) give it
//   q     {root, mazi, lazim, bab}    the Lāmiyya's own qiyās of the muḍāriʿ (Lamiyya371.qiyas, v371-S) gives the bāb first
//   ms    {mazi, lazim, shape}        the Lāmiyya's maṣdar qiyās (Lamiyya371.masdar, v371-S) gives the shape
//   mj    {cell, w}                   Lamiyya371.majhul builds the past passive of the māḍī cell (R4, v371-S)
//   mf    {root, w}                   Lamiyya371.mafala builds the مَفْعَلَة of abundance
//   isht  {w, root, pat}              IshtiqaqEngine.read0 reads the word on that root and pattern
module.exports = (sarf) => `(() => {
  const SP = (0, eval)(${JSON.stringify(sarf)});
  const NFC = s => String(s == null ? '' : s).normalize('NFC');
  const F = s => NFC(s).replace(/[ًٌٍ]/g, '').replace(/[ٱأإآ]/g, 'ا').trim();
  const run = p => { try {
    if (p.t === 'bab') { const k = (IlalEngine.babOf(p.root.replace(/\\s+/g, '')) || []).map(x => x.bab), want = p.babs || [p.bab]; return { v: !k.length ? 'silent' : k.some(b => want.includes(b)) ? 'pass' : 'contra', got: k.join(',') }; }
    if (p.t === 'door') { const set = new Set(); const add = t => String(t || '').split(/[\\s،·]+/).forEach(x => x && set.add(F(x).replace(/[ًٌٍ]/g, '')));
      (Bab35Engine.DOORS || []).forEach(d => { add(d.ar); add(d.model); }); Object.values(Bab35Engine.MODELS || {}).forEach(add);
      return { v: set.has(F(p.w)) ? 'pass' : 'silent', got: null }; }
    if (p.t === 'mqr') { const r = SP.run({ t: 'mqr', root: p.root, key: p.key, w: p.w }); return { v: r.ok ? 'pass' : 'contra', got: r.got }; }
    if (p.t === 'cells') { const r = SP.run({ t: 'cells', root: p.root, form: p.form, bab: p.bab || 1, w: p.w }); return { v: r.ok ? 'pass' : 'contra', got: r.got }; }
    if (p.t === 'zm') { const d = IsmEngine.zamanMakan(p.root.split(/\\s+/), p.kasra); const o = d ? d.out : null; return { v: o && F(o) === F(p.w) ? 'pass' : 'contra', got: o }; }
    if (p.t === 'alat') { const h = IsmEngine.SEMAI_ALAT[p.root.replace(/\\s+/g, '')]; return { v: !h ? 'silent' : F(h) === F(p.w) ? 'pass' : 'contra', got: h || null }; }
    if (p.t === 'q') { const q = Lamiyya371.qiyas(p.root, { mazi: p.mazi, lazim: p.lazim }); return { v: q && q.babs.includes(p.bab) ? 'pass' : 'contra', got: q ? q.babs.join(',') + (q.also.length ? '/' + q.also.join(',') : '') + ' ' + q.rule : null }; }
    if (p.t === 'ms') { const q = Lamiyya371.masdar({ mazi: p.mazi, lazim: p.lazim }); return { v: q && q.shapes.some(x => F(x) === F(p.shape)) ? 'pass' : 'contra', got: q ? q.shapes.join('/') : null }; }
    if (p.t === 'mj') { const o = Lamiyya371.majhul(p.cell, true); return { v: o && F(o) === F(p.w) ? 'pass' : 'contra', got: o }; }
    if (p.t === 'mf') { const d = Lamiyya371.mafala(p.root); if (p.w === null) return { v: d ? 'contra' : 'pass', got: d ? d.out : null }; return { v: d && F(d.out) === F(p.w) ? 'pass' : 'contra', got: d ? d.out : null }; }
    if (p.t === 'isht') { const r = SP.run({ t: 'isht', w: p.w, root: p.root, pat: p.pat }); return { v: r.ok ? 'pass' : 'contra', got: r.got }; }
    return { v: 'contra', got: 'unknown probe ' + p.t };
  } catch (e) { return { v: 'contra', got: 'ERR ' + e.message }; } };
  return { run };
})()`;
