// (v379-BAL) what the reader's own engines and the figure model say of the held examples (content/eval/balagha379_held.json) and of plain story sentences.
//   NODE_PATH=… CHROMIUM_PATH=… node tools/balagha/engines379.js OUT.json QURAN_BARE.jsonl [reader.html]
// One run, no fitting: it writes every claim (engine, kind, sure) and measure379_read.py counts them.
const { chromium } = require('playwright-core'), fs = require('fs'), path = require('path');
const FILE = path.resolve(process.argv[4] || path.join(__dirname, '../../prototype/reader.html'));
const H = JSON.parse(fs.readFileSync(path.join(__dirname, '../../content/eval/balagha379_held.json'), 'utf8'));
const Q = {}; for (const l of fs.readFileSync(process.argv[3], 'utf8').split('\n')) if (l) { const r = JSON.parse(l); Q[r.s + ':' + r.a] = r.t.split(' '); }
const qtext = ref => { const [a, b] = ref.split('-').map(x => x.split(':').map(Number)); const o = []; for (let y = a[1]; y <= b[1]; y++) (Q[a[0] + ':' + y] || []).forEach((w, i) => { if ((y > a[1] || i >= a[2]) && (y < b[1] || i <= b[2])) o.push(w); }); return o.join(' '); };
const items = H.items.map(r => ({ id: r.id, text: r.form === 'quran' ? qtext(r.text) : r.text.split(' / ').slice(0, 2).map(l => l.replace(' … ', ' * ')).join(' . ') }));
(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH }); let p = null; const t0 = Date.now();
  const fresh = async () => { if (p) await p.close().catch(() => {}); p = await b.newPage(); await p.goto('file://' + FILE); await p.waitForSelector('.lib-card', { timeout: 60000 }); };
  await fresh();
  const ctl = await p.evaluate(() => { const o = []; for (const st of STORIES) { const lv = +(st.level || 9); if (lv > 3) continue; for (const ch of st.chapters) for (const s of ch.sentences) { const n = s.tokens.length; if (n >= 4 && n <= 20) o.push({ id: st.id + '/' + ch.n + '/' + s.id, lv, text: s.tokens.map(t => t.s.full).join(' ') }); } } return o; });
  let seed = 379; const rnd = () => (seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648; const C = ctl.map(x => [rnd(), x]).sort((a, b) => a[0] - b[0]).slice(0, 400).map(x => x[1]);
  console.error('controls', ctl.length, 'taken', C.length); const all = items.map(x => ({ ...x, set: 'held' })).concat(C.map(x => ({ ...x, set: 'control' }))), out = [];
  const one = xs => xs.map(x => {
    const E = { TashbihEngine, MajazEngine, KinayaEngine, BadiEngine, RaddEngine, JinasEngine, SajEngine, TashtirEngine, MuwazanaEngine, QalbEngine }, R = { TaqdimEngine, QasrEngine, InshaEngine, WaslEngine, IstifhamEngine, HadhfEngine }, c = [];
    const put = (e, fs) => { for (const f of fs || []) c.push([e, f.kind || '', f.sub || f.kind2 || f.type || '', f.sure === true ? 1 : f.sure === false ? 0 : (f.certain === true || f.cert === 'certain' || f.level === 'certain') ? 1 : null]); };
    for (const k in E) try { put(k, E[k].readText(x.text).frames); } catch (e) { c.push([k, 'ERR', String(e.message).slice(0, 60), null]); }
    let rows = []; try { rows = SentenceAnalyzer.analyze(x.text.replace(/[*.]/g, ' ').replace(/ +/g, ' ').trim()) || []; } catch (e) {}
    for (const k in R) try { const r = R[k].read(rows); put(k, Array.isArray(r) ? r : (r && r.frames) || (r ? [r] : [])); } catch (e) { c.push([k, 'ERR', String(e.message).slice(0, 60), null]); }
    let pr = null; try { pr = FigurePredictor.predict(rows); } catch (e) {} let sh = null; try { sh = !!FigurePredictor.badge(rows); } catch (e) {}
    return { id: x.id, set: x.set, lv: x.lv, n: rows.length, claims: c, model: pr, shown: sh };
  });
  for (let i = 0; i < all.length; i += 20) {
    if (i && i % 300 === 0) await fresh();
    if (Date.now() - t0 > 540000) { console.error('TIME: stopped at', i, 'of', all.length); break; }
    try { out.push(...await p.evaluate(one, all.slice(i, i + 20))); } catch (e) { console.error('RETRY', i, e.message.split('\n')[0]); await fresh(); }
    if (i % 100 === 0) console.error(i, Math.round((Date.now() - t0) / 1000) + 's');
  }
  fs.writeFileSync(process.argv[2], JSON.stringify(out)); await b.close();
})();
