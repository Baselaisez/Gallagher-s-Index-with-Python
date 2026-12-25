#!/usr/bin/env node
/**
 * split_measure.js [--out tools/code_split.json] [--steps] — which of the reader's top-level names the door and the first story really run (v374-WEB).
 * Makes a readable, unsplit copy of the site (pubsplit) in a temporary folder, drives it in headless Chromium in the CORE WORLD (the grammar slice is
 * held, as the late code will be), and records V8's block coverage of app.js: a new visitor (the onboarding, the tour's start), a returning one, every
 * story opened and scrolled, in Turkish and English, at 390 and 1280 px, every reading mode and layer, the controls a visitor may touch at once.
 * From it: a static closure (tools/split_code.js's scope resolver) — a name is CORE when a covered block, or code that runs at load in a core statement,
 * reads it. Every other class, function and table is LATE, and is listed in tools/code_split.json; tools/split_code.js cuts the hosted code by that list.
 * A name the list does not know is core (safe: the cost is bytes), so run this again when the door or the story view gains or loses much code.
 */
const fs = require('fs'), os = require('os'), path = require('path'), http = require('http'), { execFileSync } = require('child_process');
const { walkRefs, declared, loadAcorn, stringTables, spelled } = require('./split_code.js');
const APP = path.join(__dirname, '..'), arg = (n, d) => { const i = process.argv.indexOf(n); return i > 0 ? process.argv[i + 1] : d; };
const OUT = arg('--out', path.join(__dirname, 'code_split.json')), COV = arg('--cov', null), ONLY = arg('--only', null);

async function drive(dir){
  const { chromium } = require('playwright-core');
  let core = true;                                                        /* hold the core slice until the load phase is recorded */
  const srv = http.createServer((q, s) => { const p = decodeURIComponent(q.url.split('?')[0]), f = path.join(dir, p); if (/\/data\/g1-/.test(p)) return;   /* the grammar slice never arrives */
    const go = () => { if (!fs.existsSync(f)) { s.writeHead(404); return s.end(); } s.writeHead(200, { 'content-type': /\.js$/.test(p) ? 'text/javascript; charset=utf-8' : /\.html$/.test(p) ? 'text/html; charset=utf-8' : 'application/octet-stream' }); s.end(fs.readFileSync(f)); };
    if (/\/data\/d1-/.test(p)) { const t = setInterval(() => { if (!core) { clearInterval(t); go(); } }, 20); } else go(); });
  await new Promise(r => srv.listen(0, r)); const base = `http://localhost:${srv.address().port}/reader.html`;
  const b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH || undefined }), phases = [], strings = new Set(), hubStrings = new Set();
  const run = async (name, { w = 390, lang = 'tr', store = {}, dark = false, hub = false }, steps) => {
    if (ONLY && !name.match(ONLY)) return;
    const ctx = await b.newContext({ viewport: { width: w, height: w < 860 ? 844 : 860 }, isMobile: w < 860, hasTouch: w < 860, locale: lang === 'tr' ? 'tr-TR' : 'en-US', colorScheme: dark ? 'dark' : 'light', serviceWorkers: 'block' });
    await ctx.addInitScript(() => { window.__lateMiss374 = []; });   /* Late374 on, its late code never coming: the core world, with the code still there to be measured */
    await ctx.addInitScript(s => { try { if (!sessionStorage.getItem('sm')) { sessionStorage.setItem('sm', '1'); for (const k of Object.keys(s)) localStorage.setItem(k, s[k]); } } catch (e) {} }, store);
    const p = await ctx.newPage(), c = await ctx.newCDPSession(p); const errs = []; p.on('pageerror', e => errs.push(e.message));
    await c.send('Profiler.enable'); await c.send('Profiler.startPreciseCoverage', { callCount: true, detailed: true });
    const snap = async n => { const r = await c.send('Profiler.takePreciseCoverage'), a = r.result.find(x => /\/app-[0-9a-f]+\.js$/.test(x.url)); if (!a) return;
      phases.push({ ctx: name, step: n, fns: a.functions.filter(f => f.ranges[0].count > 0 && f.ranges[0].startOffset > 0).map(f => [f.functionName, f.ranges[0].startOffset, f.ranges[0].endOffset, f.ranges.slice(1).filter(x => !x.count).map(x => [x.startOffset, x.endOffset])]) }); };
    core = true; await p.goto(base, { waitUntil: 'commit' }); await p.waitForFunction(() => typeof window.__qissaDataReady === 'function' && document.body.classList.contains('data-pending')); await p.waitForTimeout(700); await snap('load');
    await p.evaluate(() => { const S = window.__strRead374 = new Set(); for (const k of ['en', 'tr']) L[k] = new Proxy(L[k], { get(o, p) { if (typeof p === 'string') S.add(p); return o[p]; } }); });
    core = false; if (hub) await p.waitForFunction(() => window.__qissaBootedAt); else await p.waitForFunction(() => { if (!window.__qissaBootedAt || !BODY341.missing) return false; for (let i = 0; i < BODY341.slices.length && BODY341.inflight < 4; i++) if (!BODY341.state[i]) BODY341.load(i); return BODY341.missing.size === 0; }, null, { timeout: 120000 }); await p.waitForTimeout(400);
    await p.waitForTimeout(900); await snap('door'); if (hub) await p.evaluate(() => { Late374.ran = true; Late374.fetch = () => {}; window.__hub492 = 1; });
    for (const [n, fn, a] of steps) { try { await p.evaluate(fn, a); } catch (e) { errs.push(n + ': ' + e.message.split('\n')[0]); } await p.waitForTimeout(250); await snap(n); }
    for (const k of await p.evaluate(() => [...window.__strRead374]).catch(() => [])) (hub ? hubStrings : strings).add(k);
    console.error(`  ${name}: ${steps.length} steps` + (errs.length ? '  errors: ' + [...new Set(errs)].slice(0, 5).join(' | ') : '')); await ctx.close(); };
  const Z = ms => `new Promise(r => setTimeout(r, ${ms}))`;
  const click = sel => ['click ' + sel, async s => { const e = document.querySelector(s); if (!e) throw new Error('no ' + s); e.click(); await new Promise(r => setTimeout(r, 200)); }, sel];
  const stories = ['stories', async () => { for (const st of STORIES) { openStory(st); await new Promise(r => setTimeout(r, 60)); window.scrollTo(0, document.body.scrollHeight); await new Promise(r => setTimeout(r, 60)); window.scrollTo(0, 0); } renderLibrary(); await new Promise(r => setTimeout(r, 300)); }];
  const one = ['one story', async () => { document.querySelector('.lib-card:not(.skel)').click(); await new Promise(r => setTimeout(r, 400)); for (let i = 0; i < 12; i++) { window.scrollBy(0, 700); await new Promise(r => setTimeout(r, 40)); } }];
  const word = ['word', async () => { document.querySelectorAll('#story .word')[2].click(); await new Promise(r => setTimeout(r, 300)); closeSheet(); }];
  const chap = ['chapters', async () => { for (const c of [...document.querySelectorAll('.ch-nav .ch-pill')].slice(0, 6)) { c.click(); await new Promise(r => setTimeout(r, 150)); } window.scrollTo(0, 0); }];
  const cont = ['continue', async () => { document.getElementById('navLibrary').click(); await new Promise(r => setTimeout(r, 300)); const st = STORIES.find(s => s.id === 'adam-wa-iblis'); openStory(st, true); await new Promise(r => setTimeout(r, 400)); }];
  const back = ['back', async () => { document.getElementById('backLib').click(); await new Promise(r => setTimeout(r, 300)); }];
  const door = ['door scroll', async () => { for (let i = 0; i < 14; i++) { window.scrollBy(0, 700); await new Promise(r => setTimeout(r, 60)); } document.querySelectorAll('.row368').forEach(r => { r.scrollLeft = 400; r.dispatchEvent(new Event('scroll')); }); await new Promise(r => setTimeout(r, 300)); window.scrollTo(0, 0); }];
  const W = { 'qissa-welcomed': '1' }, today = new Date().toISOString().slice(0, 10), yday = new Date(Date.now() - 864e5).toISOString().slice(0, 10);
  const deck = JSON.stringify([{ type: 'word', id: 'word:asad', lex: 'asad', due: 0, ar: 'أَسَد', gloss: { en: 'lion', tr: 'aslan' } }]);
  const back1 = { ...W, 'qissa-mylevel': '2', 'qissa-lastread': 'al-asad-wa-al-far', 'qissa-progress': '{"al-asad-wa-al-far":{"1:s1":1,"1:s2":1,"1:s3":1}}', 'qissa-streak': JSON.stringify({ days: 3, last: yday }), 'qissa-deck': deck, 'qissa-guide351': 'done', 'qissa-xp': JSON.stringify({ total: 120 }) };
  await run('new-tr', {}, [['no Arabic', async () => { document.querySelector('#op491 [data-w="0"]').click(); }], ['lion', async () => { document.querySelector('#op491 [data-pic="asad"]').click(); }], ['to the stories', async () => { document.querySelector('#op491 [data-ac="lib"]').click(); await new Promise(r => setTimeout(r, 900)); }],
    one, back, door]);
  await run('new-en-skip', { lang: 'en', dark: true }, [['skip', async () => { document.querySelector('#op491 .o-skip').click(); await new Promise(r => setTimeout(r, 400)); }], one, back]);
  await run('plain-tr', { store: W }, [door, one, word, chap, back, cont, back, stories]);
  await run('plain-en', { lang: 'en', store: W }, [door, one, word, chap, back, cont, back, stories]);
  await run('back-tr', { store: back1 }, [door, one, word, chap, back, cont, back]);
  const used = JSON.parse(fs.readFileSync(path.join(__dirname, 'used_device.json'), 'utf8')), read = ['the read stories', async () => { for (const id of Object.keys(JSON.parse(localStorage.getItem('qissa-progress')))) { const s = STORIES.find(x => x.id === id); if (!s) continue; openStory(s); await new Promise(r => setTimeout(r, 80)); const c = document.querySelectorAll('.ch-nav .ch-pill'); if (c.length) c[c.length - 1].click(); window.scrollTo(0, document.body.scrollHeight); await new Promise(r => setTimeout(r, 80)); } }];
  await run('used-tr', { store: used }, [door, one, word, back, read, back]);   /* (v491) weeks of use: many due cards of every type, finished stories (tools/web_launch_test.js opens the hosted copy on the same storage) */
  await run('back-en-wide', { w: 1280, lang: 'en', store: back1 }, [door, one, word, chap, back, cont]);
  for (const [n, s] of [['medium', { 'qissa-mode': 'medium' }], ['hard', { 'qissa-mode': 'hard' }], ['bare', { 'qissa-layer': 'bare' }], ['smart', { 'qissa-layer': 'smart' }], ['roles', { 'qissa-roles': '1' }], ['taqdir', { 'qissa-taqdir': '1' }], ['deep', { 'qissa-deep': '1' }], ['list', { 'qissa-libview': 'list' }], ['foryou', { 'qissa-libsort': 'foryou' }], ['new', { 'qissa-libsort': 'new' }], ['src', { 'qissa-libsource': 'qisas' }], ['lv', { 'qissa-liblevel': '2' }], ['theme', { 'qissa-theme': 'night', 'qissa-readtheme': 'sepia' }], ['review', { 'qissa-review': '1' }], ['premium', { 'qissa-premium': '1' }]])
    await run('s-' + n, { store: { ...back1, ...s } }, [one, back]);
  await run('wide-stories', { w: 1280, store: { ...W, 'qissa-mode': 'medium' } }, [stories]);
  await run('controls', { store: { ...W, 'qissa-mylevel': '1' } }, [click('[data-lvf="2"]'), click('[data-lvf=""]'), ['see all', async () => { document.querySelector('[data-all368]').click(); await new Promise(r => setTimeout(r, 300)); document.getElementById('lb368').click(); await new Promise(r => setTimeout(r, 300)); }], ['lang en', async () => { document.querySelector('#uiLangSeg [data-ui="en"]').click(); await new Promise(r => setTimeout(r, 300)); }], ['lang tr', async () => { document.querySelector('#uiLangSeg [data-ui="tr"]').click(); await new Promise(r => setTimeout(r, 300)); }], one,
    ['mode', async () => { for (const m of ['medium', 'hard', 'easy']) { document.querySelector(`#modeSeg [data-mode="${m}"]`).click(); await new Promise(r => setTimeout(r, 200)); } }], ['aa', async () => { document.getElementById('readCtrlBtn').click(); await new Promise(r => setTimeout(r, 200)); sheetInner.querySelectorAll('button').forEach(b => b.click()); closeSheet(); }], ['vocab', async () => { document.getElementById('vocabChip').click(); await new Promise(r => setTimeout(r, 200)); closeSheet(); }], back]);
  /* (v492-HIZ) THE FIVE PLACES, on the code alone (no story, no grammar table; Games on its few): what they run beyond the above is the first late file */
  const doors = [['lessons', async () => { document.getElementById('navGames').click(); await new Promise(r => setTimeout(r, 700)); if (!document.querySelector('.dr-tabs')) throw new Error('no lessons'); }],
    ['games', async () => { document.querySelector('.dr-tabs [data-dt="games"]').click(); for (let i = 0; i < 100 && !document.querySelector('.play491'); i++) await new Promise(r => setTimeout(r, 100)); if (!document.querySelector('.play491')) throw new Error('no games'); await new Promise(r => setTimeout(r, 500)); }],
    ['lessons again', async () => { document.querySelector('.dr-tabs [data-dt="lessons"]').click(); await new Promise(r => setTimeout(r, 400)); }],
    ['atolye', async () => { document.getElementById('navAtolye').click(); await new Promise(r => setTimeout(r, 700)); if (!document.querySelector('[data-tool]')) throw new Error('no atolye'); }],
    ['deck', async () => { document.getElementById('navDeck').click(); await new Promise(r => setTimeout(r, 500)); }], ['progress', async () => { document.getElementById('navProgress').click(); await new Promise(r => setTimeout(r, 500)); }],
    ['shelf', async () => { document.getElementById('navLibrary').click(); await new Promise(r => setTimeout(r, 400)); }]];
  await run('hub-new-tr', { hub: true, store: { ...W, 'qissa-mylevel': '1' } }, doors); await run('hub-new-en-wide', { hub: true, w: 1280, lang: 'en', store: W }, doors);
  await run('hub-back-tr', { hub: true, store: back1 }, doors); await run('hub-used-tr', { hub: true, store: used }, doors); await run('hub-used-en-wide', { hub: true, w: 1280, lang: 'en', store: used }, doors);
  await b.close(); srv.close(); srv.closeAllConnections && srv.closeAllConnections(); phases.push({ ctx: 'strings', step: 'load', fns: [], strings: [...strings] }, { ctx: 'hub-strings', step: 'load', fns: [], hub: [...hubStrings] }); return phases;
}

function closure(src, phases, skip){
  const acorn = loadAcorn(), S = acorn.parse(src, { ecmaVersion: 'latest', sourceType: 'script' }).body, tops = new Map(); S.forEach((n, i) => declared(n).forEach(d => tops.set(d, i)));
  const R = S.map(n => { const r = []; walkRefs(n, tops, (name, pos, fn, w) => r.push({ name, pos, fn, w })); if (!declared(n).length) spelled(n, tops).forEach(name => r.push({ name, pos: n.start, fn: null })); return r; });
  const ran = new Map(), atLoad = new Map(); for (const ph of phases) { if (skip && skip(ph)) continue; const M = ph.step === 'load' ? atLoad : ran; for (const [n, s, e, un] of ph.fns) { const k = s + '-' + e; if (!M.has(k)) M.set(k, { n, un: [] }); M.get(k).un.push(un); } }
  const ends = new Map(), find = (M, fn) => { const k = fn.start + '-' + fn.end; if (fn.m0 === undefined) return M.get(k); if (!ends.has(M)) { const E = new Map(); for (const x of M.keys()) { const [a, b] = x.split('-').map(Number); if (!E.has(b)) E.set(b, []); E.get(b).push([a, x]); } ends.set(M, E); }
    const h = (ends.get(M).get(fn.end) || []).find(([a]) => a >= fn.m0 && a <= fn.start); return h && M.get(h[1]); };
  const covered = (f, pos) => f.un.some(un => !un.some(([s, e]) => pos >= s && pos < e)), starts = S.map(n => n.start), at = p => { let lo = 0, hi = S.length - 1; while (lo < hi) { const m = (lo + hi + 1) >> 1; if (starts[m] <= p) lo = m; else hi = m - 1; } return lo; };
  /* the shelf's skeleton is drawn while the code loads; the copy measured here has no packs, the hosted one does (v375-WEB: Pack375 opens them) */ const SEED = ['renderLibrarySkeleton', 'Late374', 'Pack375'];
  const core = new Map(), q = [], add = (i, w) => { if (!core.has(i)) { core.set(i, w); q.push(i); } }, nm = i => declared(S[i])[0] || '@' + src.slice(S[i].start, S[i].start + 50).replace(/\s+/g, ' ');
  for (const [k, f] of ran) { const [s, e] = k.split('-').map(Number), i = at(s); if (e <= S[i].end) add(i, 'ran ' + (f.n || '(anonymous)')); }
  SEED.forEach(n => tops.has(n) && add(tops.get(n), 'the skeleton'));
  while (q.length) { const i = q.pop(); for (const r of R[i]) { let need = ''; if (r.fn === null) need = 'at load'; else { const f = find(ran, r.fn), g = find(atLoad, r.fn); if ((f && covered(f, r.pos)) || (g && covered(g, r.pos))) need = 'read'; } if (need) add(tops.get(r.name), need + ' in ' + nm(i)); } }
  return { S, R, tops, core, nm, ran, atLoad, covered };
}
module.exports = { closure };
if (require.main === module) (async () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'split374-')); 
  try { execFileSync('python3', [path.join(__dirname, 'pubsplit.py'), path.join(APP, 'prototype', 'reader.html'), tmp], { stdio: ['ignore', 'ignore', 'inherit'], env: { ...process.env, QISSA_MINIFY: '0', QISSA_CODESPLIT: '0' } });
    let src = fs.readFileSync(path.join(tmp, fs.readdirSync(tmp).find(f => /^app-/.test(f))), 'utf8'); if (COV) { if (fs.existsSync(COV)) src = fs.readFileSync(COV + '.js', 'utf8'); else fs.writeFileSync(COV + '.js', src); }   /* the coverage's offsets are this text's */
    const phases = COV && fs.existsSync(COV) ? JSON.parse(fs.readFileSync(COV, 'utf8')) : await drive(tmp); if (COV && !fs.existsSync(COV)) fs.writeFileSync(COV, JSON.stringify(phases));
    const isHub = ph => /^hub-/.test(ph.ctx), { S, core, nm } = closure(src, phases, isHub), all492 = closure(src, phases), late = [], first = []; S.forEach((n, i) => { if (!core.has(i) && all492.core.has(i)) first.push(...declared(n)); }); S.forEach((n, i) => { if (!core.has(i)) late.push(...declared(n)); });
    /* the interface's strings: a key that no scenario read and whose name stands nowhere in the core code goes with the late code */
    const read = new Set((phases.find(p => p.strings) || { strings: [] }).strings), tables = stringTables(S), all = new Set(tables.flatMap(t => t.props.map(p => p.key))), inTable = new Set(tables.map(t => t.i));
    const text = new Set(); for (const i of core.keys()) if (!inTable.has(i)) for (const m of src.slice(S[i].start, S[i].end).matchAll(/[A-Za-z_$][\w$]*/g)) text.add(m[0]);
    const strings = [...all].filter(k => !read.has(k) && !text.has(k)).sort();
    fs.writeFileSync(OUT, JSON.stringify({ note: 'GENERATED by tools/split_measure.js — the top-level names of the reader\'s code that neither the door nor a story\'s first reading runs; tools/split_code.js puts them in the hosted copy\'s late code. A name not here is core.', late: late.sort(), strings, first: first.sort(), firstStrings: (phases.find(p => p.hub) || { hub: [] }).hub.filter(k => strings.includes(k)).sort() }, null, 0).replace('"late":[', '"late":[\n').replace(/"(strings|first|firstStrings)":\[/g, '\n"$1":[\n').replace(/","/g, '",\n"') + '\n');
    console.log(`core ${core.size} statements, late ${late.length} names (${first.length} of them in the first file), ${strings.length} of ${all.size} strings → ${path.relative(process.cwd(), OUT)}`);
  } finally { fs.rmSync(tmp, { recursive: true, force: true }); } process.exit(0);
})().catch(e => { console.error(e); process.exit(1); });
