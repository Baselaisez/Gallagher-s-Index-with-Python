// v371-S — the Ḥurūf al-Maʿānī course: the shelf read particle by particle, at BUILD time only (tools/huruf_course.py runs this):
//   node tools/huruf_course_probe.js <targets.json> <out.json>
// targets.json: {lessons: [{m: "M97", how: "clitic" | "word", forms: [bare forms], letter?: "و", shadda?: true|false, vowel?: "َ"|"ِ", irab?: regex}]}
// For every story sentence (all stories, chapters, sentences — the order the page holds), every token that IS the particle (a whole word, a
// clitic letter the AUTHORED line names, or the word with a pronoun after it) gives one record:
//   {k: "story:ch:sen:ti(1-based)", m, w (the token), a (its authored line), e (the ENGINE's line on that token — SentenceAnalyzer + Murib.line on
//    the sentence as the story writes it; "" when the analyzer does not split the sentence into the story's tokens), f (WujuhEngine's face, when the
//    word is one of its keys: the story path for the words, the typed path — WawEngine — for the wāw), fa (the faces the authored line names)}
// plus the sentence once per key: {ar, en, tr, n (tokens)}. Nothing is decided here: tools/huruf_course.py reads the concepts off both lines.
const { chromium } = require('playwright-core'); const fs = require('fs'); const path = require('path');
(async () => {
  const [tf, out] = process.argv.slice(2); const T = JSON.parse(fs.readFileSync(tf, 'utf8')); if (process.env.HURUF_LAZY === '1') T.lazy = true;
  require('./page_ready')(process.env.SMOKE_READER);   // (v380-SIZE) the page on disk is this tree's
  const b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH }); const p = await b.newPage();
  p.on('pageerror', e => console.error('PAGEERR', e.message.slice(0, 200)));
  await p.addInitScript(() => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} });
  await p.goto('file://' + path.resolve(process.env.SMOKE_READER || path.join(__dirname, '../prototype/reader.html')), { waitUntil: 'load', timeout: 600000 });
  await p.waitForFunction(() => typeof WujuhEngine !== 'undefined' && typeof STORIES !== 'undefined' && STORIES.length > 10, null, { timeout: 600000, polling: 1000 });
  const n = await p.evaluate(() => { window.__S = []; for (const st of STORIES) { let chs; try { chs = st.chapters; } catch (e) { continue; } if (!Array.isArray(chs)) continue;
    for (const ch of chs) (ch.sentences || []).forEach(s => { if ((s.tokens || []).length && s.tokens.every(t => t && t.s && t.s.full)) window.__S.push([st.id, ch, s]); }); } return window.__S.length; });
  console.error('sentences', n);
  const R = { recs: [], sens: {}, n, aligned: 0 };
  const step = 300;
  for (let a = 0; a < n; a += step) {
    const r = await p.evaluate(([a, z, T]) => {
      const NFC = s => String(s || '').normalize('NFC'), H = s => NFC(s).replace(/[ً-ْٰـ]/g, '').replace(/[أإآٱ]/g, 'ا').replace(/ى/g, 'ي').replace(/ة/g, 'ه');
      const PRON = /(هما|هم|هن|ها|كما|كم|كن|نا|ني|ه|ك|ي)$/;
      const out = { recs: [], sens: {}, aligned: 0 };
      let prevCh = null, prev = null;
      for (const [sid, ch, sen] of window.__S.slice(a, z)) {
        if (ch !== prevCh) { prev = null; prevCh = ch; }
        const toks = sen.tokens, key = sid + ':' + ch.n + ':' + sen.id;
        // which lessons each token carries
        const cand = [];
        toks.forEach((t, i) => { const f = NFC(t.s.full), b = H(f).replace(/[^ء-ي]/g, ''), ia = H((t.irab || {}).ar || '');
          for (const L of T.lessons) {
            if (L.how === 'none') continue;   // (v371-X) an entry that is a letter INSIDE a word (the nūn, the hāʾ, the alif, the yāʾ): no token is the particle
            if (L.how === 'clitic') { const lt = L.letter; let bb = b; if (lt !== 'و' && lt !== 'ف' && /^[وف]/.test(bb) && /^ال(واو|فاء)/.test(ia.replace(/^[«(]/, ''))) bb = bb.slice(1);
              if (lt === 'ا' ? /^ا(?=[^ل])/.test(b) || /^ا(لم|ليس|لا|ما|ف|و)/.test(b) : bb[0] === lt) { if (b.length > 1 && new RegExp(L.irab).test(ia)) cand.push([i, L.m]); else if (b === lt) cand.push([i, L.m]); } continue; }
            if (L.how === 'al') { const bb = b.replace(/^[وف]/, '').replace(/^(ب|ل|ك)/, ''); if (/^ال/.test(bb) && bb.length > 3 && !/^(الذي|التي|اللذ|اللت|الذين|اللاتي|اللائي|الا|الي|الله)$/.test(bb) || /^لل/.test(b.replace(/^[وف]/, '')) && b.length > 4) cand.push([i, L.m]); continue; }
            // a whole word: the bare core (a leading و / ف joined to it set aside; a pronoun after a preposition / a sister of إنّ set aside)
            const strip1 = x => /^[وف]/.test(x) && x.length > 2 ? x.slice(1) : x, opts = [b, strip1(b)];
            if (L.pron) for (const x of [b, strip1(b)]) { const y = x.replace(PRON, ''); if (y !== x && y.length >= 1) opts.push(y); }
            const hit = opts.find(x => L.forms.includes(x));
            if (!hit) continue;
            // the vowels that tell the homographs apart (إِنْ / إِنَّ, أَنْ / أَنَّ, مِنْ / مَنْ, لٰكِنْ / لٰكِنَّ)
            const fa = f.replace(/^[وف][َ]?/, '');
            if (L.shadda === true && !/ّ/.test(fa)) continue;
            // (v371-X) NFC puts the vowel BEFORE the shadda (إِنَّ = إ ِ ن َ ّ): «the first four» never saw it and إِنَّ / أَنَّ / لٰكِنَّ were counted under the light
            // particle too — the whole word is read now (the first five marks where a pronoun, which may carry its own shadda, is set aside)
            if (L.shadda === false && /ّ/.test(L.pron ? fa.slice(0, 5) : fa)) continue;
            if (L.vowel && fa[1] !== L.vowel && !(fa[1] === 'ّ' && fa[2] === L.vowel)) continue;
            if (L.hamza && !fa.startsWith(L.hamza)) continue;
            if (L.irab && !new RegExp(L.irab).test(ia)) continue;   // (v371-X) a homograph only the authored line tells apart (أَجَلْ the answer / أَجَل the term)
            cand.push([i, L.m]); } });
        let T1 = null;
        // (v371-X) HURUF_LAZY=1 (T.lazy): the faces' table only for a sentence that holds one of the asked particles, read ALONE (no «prev» — as
        // the smoke check re-proves a face: a first cut passed the sentence before it and نَعَمْ's face moved, tasdiq / iʿlām) — two minutes
        // instead of the whole shelf's hour, for a run of rare particles (the full run reads every sentence in a chain)
        if (T.lazy) { if (cand.length) { try { T1 = WujuhEngine.table(sen, { prev: null }); } catch (e) { T1 = null; } } }
        else { try { T1 = WujuhEngine.table(sen, { prev }); } catch (e) { T1 = null; } prev = T1 ? T1.rows : null; }
        if (!cand.length) continue;
        const text = toks.map(t => t.s.full + (t.punctAfter || '')).join(' ');
        let rows = null; try { rows = SentenceAnalyzer.analyze(text); } catch (e) { rows = null; }
        const ok = rows && rows.length === toks.length; if (ok) out.aligned++;
        let rowsW = null;
        out.sens[key] = { ar: text, en: (sen.translation || {}).en || '', tr: (sen.translation || {}).tr || '', n: toks.length };
        for (const [i, m] of cand) {
          let e = ''; if (ok) { try { e = (Murib.line(rows, i) || {}).ar || ''; } catch (x) { e = ''; } }
          let f = null, fa = null;
          const it = T1 && T1.items.find(v => v.i === i); if (it && it.key !== 'waw') { f = it.key + ':' + it.face; fa = it.authored || null; }
          if (m === 'M97' && /^و/.test(H(toks[i].s.full))) { try { rowsW = rowsW || WujuhEngine.rows(text); const v = WujuhEngine.waw334(rowsW, i); if (v) f = 'waw:' + v.face; } catch (x) {} }
          out.recs.push({ k: key + ':' + (i + 1), m, w: toks[i].s.full, a: (toks[i].irab || {}).ar || '', e: e.slice(0, 400), f, fa });
        }
      }
      return out; }, [a, Math.min(n, a + step), T]);
    R.recs.push(...r.recs); Object.assign(R.sens, r.sens); R.aligned += r.aligned;
    if ((a / step) % 5 === 0) console.error('at', a, 'recs', R.recs.length);
  }
  fs.writeFileSync(out, JSON.stringify(R));
  console.error('done: records', R.recs.length, 'sentences with a particle', Object.keys(R.sens).length, 'aligned', R.aligned);
  await b.close();
})();
