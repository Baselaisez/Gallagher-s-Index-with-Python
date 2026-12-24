// (v379-BAL) what the reader's own engines and the figure model say of labelled examples and of plain story sentences.
//   node tools/balagha/engines379.js OUT.json QURAN_BARE.jsonl [reader.html] [--dev DEV.json]
// Without --dev: the HELD examples (content/eval/balagha379_held.json), in a browser (NODE_PATH, CHROMIUM_PATH). It is read rarely: every reading is written into CLAUDE.md.
// With --dev: examples of the TRAINING books (measure379.py --dev), in node's vm without a browser, with other plain sentences than the held measure's — for work in between.
// A frame an engine calls `faint` is drawn on no sentence and is not counted. No fitting: it writes every claim (engine, kind, sure) and measure379_read.py counts them.
const fs = require('fs'), path = require('path');
const A = process.argv.slice(2), dv = A.indexOf('--dev'), DEV = dv < 0 ? null : A.splice(dv, 2)[1];
const FILE = path.resolve(A[2] || path.join(__dirname, '../../prototype/reader.html'));
const H = JSON.parse(fs.readFileSync(DEV || path.join(__dirname, '../../content/eval/balagha379_held.json'), 'utf8'));
const Q = {}; for (const l of fs.readFileSync(A[1], 'utf8').split('\n')) if (l) { const r = JSON.parse(l); Q[r.s + ':' + r.a] = r.t.split(' '); }
const qtext = ref => { const [a, b] = ref.split('-').map(x => x.split(':').map(Number)); const o = []; for (let y = a[1]; y <= b[1]; y++) (Q[a[0] + ':' + y] || []).forEach((w, i) => { if ((y > a[1] || i >= a[2]) && (y < b[1] || i <= b[2])) o.push(w); }); return o.join(' '); };
const items = H.items.map(r => ({ id: r.id, text: r.form === 'quran' ? qtext(r.text) : r.text.split(' / ').slice(0, 2).map(l => l.replace(' … ', ' * ')).join(' . ') }));
// the page's scripts in a vm: the engines read text and need no drawing, so a stub of the document is enough
const vmPage = () => { const vm = require('vm'), B = fs.readFileSync(FILE);
  const any = () => new Proxy(function(){}, { get: (t, k) => k === Symbol.toPrimitive ? () => '' : k === Symbol.iterator ? function*(){} : k === 'length' ? 0 : k === 'then' ? undefined : any(), apply: () => any(), construct: () => any(), set: () => true, has: () => false });
  const no = () => {}, store = { getItem: () => null, setItem: no, removeItem: no };
  const c = { console, setTimeout: () => 0, clearTimeout: no, setInterval: () => 0, clearInterval: no, requestAnimationFrame: () => 0, requestIdleCallback: () => 0, performance, document: any(), navigator: { userAgent: '', language: 'en', languages: ['en'] }, location: { hash: '', search: '', href: '', protocol: 'file:' },
    localStorage: store, sessionStorage: store, addEventListener: no, matchMedia: () => ({ matches: false, addEventListener: no, addListener: no }), getComputedStyle: any, history: any(), MutationObserver: any(), IntersectionObserver: any(), ResizeObserver: any(), speechSynthesis: any(), TextDecoder, TextEncoder, URL, Blob, atob, btoa,
    fetch: () => new Promise(no), DOMParser: any(), Image: any(), Audio: any(), innerWidth: 400, innerHeight: 800, crypto: globalThis.crypto, CSS: { supports: () => false, escape: x => x } };
  c.HTMLCanvasElement = function(){}; c.HTMLCanvasElement.prototype.toBlob = null; c.HTMLElement = c.Node = c.Element = function(){}; c.window = c.self = c.globalThis = c; vm.createContext(c);
  const run = t => { try { vm.runInContext(t, c, { timeout: 120000 }); } catch (x) { console.error('script stopped:', String(x.stack).slice(0, 300)); } };
  for (let q = 0; ;) { const a = B.indexOf('<script', q); if (a < 0) break; const g = B.indexOf('>', a), e = B.indexOf('</script>', g); q = e; if (B.toString('utf8', a, g + 1) !== '<script>') continue;
    // the shelf's 68 MB line goes in story by story, so that its text is never held whole (peak under 800 MB)
    const S = B.indexOf('\nconst STORIES = [', g), v = S + 18; if (S < 0 || S > e) { run(B.toString('utf8', g + 1, e)); continue; }
    c.__S = []; run('__S = []'); let d = 0, str = false, from = v, end = v;
    for (let k = v; ; k++) { const ch = B[k]; if (str) { if (ch === 92) k++; else if (ch === 34) str = false; continue; } if (ch === 34) str = true; else if (ch === 123 || ch === 91) d++; else if (ch === 125 || ch === 93) { if (!d) { run('__S.push(' + B.toString('utf8', from, k) + ')'); end = k + 1; break; } d--; } else if (ch === 44 && !d) { run('__S.push(' + B.toString('utf8', from, k) + ')'); from = k + 1; } }
    run(B.toString('utf8', g + 1, S + 1) + 'const STORIES = __S' + B.toString('utf8', end, e)); }
  // one analysis per text (ten engines ask for it): each asker gets its own copies of the rows
  vm.runInContext(`{ const an = SentenceAnalyzer.analyze, M = new Map(); SentenceAnalyzer.analyze = function(t){ if (typeof t !== 'string') return an.call(this, t); const k = t.replace(/ +/g, ' ').trim(); if (!M.has(k)) { if (M.size > 60) M.clear(); M.set(k, an.call(this, t)); } const r = M.get(k); return Array.isArray(r) ? r.map(x => ({ ...x })) : r; }; }`, c);
  return { evaluate: async (f, arg) => JSON.parse(vm.runInContext('JSON.stringify((' + f + ')(' + (arg === undefined ? '' : JSON.stringify(arg)) + '))', c)) }; };
(async () => {
  const b = DEV ? null : await require('playwright-core').chromium.launch({ executablePath: process.env.CHROMIUM_PATH }); let p = null; const t0 = Date.now();
  const fresh = async () => { if (DEV) { p = p || vmPage(); return; } if (p) await p.close().catch(() => {}); p = await b.newPage(); await p.goto('file://' + FILE, { timeout: 200000 }); await p.waitForSelector('.lib-card', { timeout: 200000 }); };
  await fresh();
  const ctl = await p.evaluate(() => { const o = []; for (const st of STORIES) { const lv = +(st.level || 9); if (lv > 3) continue; for (const ch of st.chapters) for (const s of ch.sentences) { const n = s.tokens.length; if (n >= 4 && n <= 20) o.push({ id: st.id + '/' + ch.n + '/' + s.id, lv, text: s.tokens.map(t => t.s.full).join(' ') }); } } return o; });
  let seed = 379; const rnd = () => (seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648; const C = ctl.map(x => [rnd(), x]).sort((a, b) => a[0] - b[0]).slice(...(DEV ? [400, 1000] : [0, 400])).map(x => x[1]);
  console.error('controls', ctl.length, 'taken', C.length); const all = items.map(x => ({ ...x, set: 'held' })).concat(C.map(x => ({ ...x, set: 'control' }))).map(x => ({ ...x, dbg: !!DEV, only: process.env.ONLY ? process.env.ONLY.split(',') : null })), out = [];
  if (process.env.RESUME && fs.existsSync(A[0])) { const was = JSON.parse(fs.readFileSync(A[0], 'utf-8')), k = x => x.set + '|' + x.id, had = new Set(was.map(k)); out.push(...was); for (let i = all.length - 1; i >= 0; i--) if (had.has(k(all[i]))) all.splice(i, 1); console.error('resumed', was.length, 'left', all.length); }   // a dev reading that ran out of its ten minutes goes on in its next turn
  const one = xs => xs.map(x => {
    const RW = x.text.replace(/[*.]/g, ' ').trim().split(/\s+/), E = { TashbihEngine, MajazEngine, KinayaEngine, BadiEngine, RaddEngine, JinasEngine, SajEngine, TashtirEngine, MuwazanaEngine, QalbEngine }, R = { TaqdimEngine, QasrEngine, InshaEngine, WaslEngine, IstifhamEngine, HadhfEngine }, c = [];
    const put = (e, fs) => { for (const f of fs || []) if (!f.faint || (x.dbg && f.weigh)) c.push([e, (f.kind || '') + (f.faint ? '~faint' : ''), f.faint ? f.weigh : f.sub || f.kind2 || f.type || '', f.sure === true ? 1 : f.sure === false ? 0 : (f.certain === true || f.cert === 'certain' || f.level === 'certain') ? 1 : null].concat(x.dbg ? [(() => { try { return (f.pair || f.words || (f.bihi ? [f.adatText || '0', '[', ...(f.mushabbah || []), '|', ...f.bihi, ']'] : f.at != null ? [f.at] : [])).map(q => typeof q === 'number' ? RW[q] : q).join(' ~ '); } catch (e) { return ''; } })()] : [])); };
    if (x.only) for (const k of [...Object.keys(E), ...Object.keys(R)]) if (!x.only.includes(k)) { delete E[k]; delete R[k]; }
    for (const k in E) try { put(k, E[k].readText(x.text).frames); } catch (e) { c.push([k, 'ERR', String(e.message).slice(0, 60), null]); }
    let rows = []; try { rows = SentenceAnalyzer.analyze(x.text.replace(/[*.]/g, ' ').replace(/ +/g, ' ').trim()) || []; } catch (e) {}
    for (const k in R) try { const r = R[k].read(rows); put(k, Array.isArray(r) ? r : (r && r.frames) || (r ? [r] : [])); } catch (e) { c.push([k, 'ERR', String(e.message).slice(0, 60), null]); }
    let pr = null; if (!x.only) try { if (typeof FIG379W !== 'undefined') FigurePredictor._m379 = FIG379W; pr = FigurePredictor.predict(rows); } catch (e) {} let sh = null; try { sh = !!FigurePredictor.badge(rows); } catch (e) {}
    return { id: x.id, set: x.set, lv: x.lv, text: x.dbg ? x.text : undefined, n: rows.length, claims: c, model: pr, shown: sh };
  });
  for (let i = 0; i < all.length; i += 20) {
    if (i && i % 300 === 0) await fresh();
    if (Date.now() - t0 > 540000) { console.error('TIME: stopped at', i, 'of', all.length); break; }
    try { out.push(...await p.evaluate(one, all.slice(i, i + 20))); } catch (e) { console.error('RETRY', i, e.message.split('\n')[0]); await fresh(); }
    if (i % 100 === 0) console.error(i, Math.round((Date.now() - t0) / 1000) + 's');
  }
  fs.writeFileSync(A[0], JSON.stringify(out)); if (b) await b.close();
})();
