#!/usr/bin/env node
// model_fits.js [READER] — does the i'rab model in the page belong to the stories in the page? (v379-WEB)
// The page uses the shipped weights only when their signature is its own (IrabModel.shipped); otherwise it trains the model itself, in one task
// of 5 to 12 s on a computer: no page error, no failed check, only a frozen app. web_release.py refuses such a bundle; release.py goes further
// and refits (gen_irab_model.js --check), but it needs a browser and does not stand before a deploy. Here: Node, a few seconds. The signature is
// computed by the page's own corpusSig(), cut out of the page, so the two cannot drift apart. No other shipped model has a fallback in the page.
//   node tools/model_fits.js              exit 0 it fits, 1 it does not (or cannot be read)
//   node tools/model_fits.js --selftest   the page as it is, then with planted faults: a story more, a word less, no model, no signature
const fs = require('fs'), path = require('path'), vm = require('vm');
const REFIT = 'python3 tools/build_prototype.py && node tools/gen_irab_model.js && python3 tools/build_prototype.py';
const read = html => {
  const line = k => { const m = html.match(new RegExp('^const ' + k + ' = (.*);\\s*$', 'm')); if (!m) throw new Error('the page has no line «const ' + k + ' = …;»'); return JSON.parse(m[1]); };
  const at = html.indexOf('  static corpusSig(){'), end = html.indexOf('\n  }\n', at); if (at < 0 || end < 0) throw new Error('the page has no IrabModel.corpusSig()');
  const S = line('STORIES'); for (const st of S) if (typeof st.chapters === 'string') st.chapters = JSON.parse(st.chapters);   // the page parses a story's body on its first use
  if (!S.some(st => (st.chapters || []).some(ch => (ch.sentences || []).some(sen => (sen.tokens || []).length)))) throw new Error('no word found in the stories: the page\'s form has changed, this check must follow it');
  return { S, M: line('IRAB_MODEL'), fn: html.slice(at, end + 4) };
};
const verdict = ({ S, M, fn }) => { const want = vm.runInNewContext('(class {' + fn + '}).corpusSig()', { STORIES: S }), has = M && M.w && M.total && M.corpus ? M.corpus.sig : null; return { ok: !!has && has === want, has, want }; };
const say = v => v.ok ? 'the i\'rab model fits the page (' + v.want.split(':').slice(0, 2).join(' stories, ') + ' words)'
  : 'STALE: the i\'rab model was fitted on ' + v.has + ', the page holds ' + v.want + ': it would train the model itself, in one long task. Refit: ' + REFIT;
if (require.main === module) {
  const self = process.argv.includes('--selftest'), file = process.argv.slice(2).find(a => !a.startsWith('--')) || path.join(__dirname, '..', 'prototype/reader.html');
  try {
    const page = read(fs.readFileSync(file, 'utf8'));
    if (!self) { const v = verdict(page); (v.ok ? console.log : console.error)(say(v)); process.exit(v.ok ? 0 : 1); }
    const own = verdict(page).want, M = Object.assign({}, page.M, { corpus: Object.assign({}, page.M.corpus, { sig: own }) }), st = page.S[1], ch = st.chapters[0], sen = ch.sentences[0];
    const less = page.S.slice(); less[1] = Object.assign({}, st, { chapters: [Object.assign({}, ch, { sentences: [Object.assign({}, sen, { tokens: sen.tokens.slice(1) })].concat(ch.sentences.slice(1)) })].concat(st.chapters.slice(1)) });
    const cases = [['a model fitted on this page', page.S, M, true], ['one story more than the model knows', page.S.slice(0, 2).concat(page.S.slice(1)), M, false], ['one word less', less, M, false], ['no model', page.S, null, false], ['a model without its signature', page.S, Object.assign({}, M, { corpus: null }), false]];
    let bad = 0; for (const [what, S, m, want] of cases) { const ok = verdict({ S, M: m, fn: page.fn }).ok === want; if (!ok) bad++; console.log((ok ? 'PASS ' : 'FAIL ') + what + ': ' + (want ? 'accepted' : 'refused')); } process.exit(bad ? 1 : 0);
  } catch (e) { console.error('model_fits.js: ' + e.message); process.exit(1); }
}
module.exports = { read, verdict, say };
