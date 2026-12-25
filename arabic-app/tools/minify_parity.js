#!/usr/bin/env node
/**
 * minify_parity.js SITE_A SITE_B [--out report.json] (v372-SEC) — two builds of the hosted site (e.g. QISSA_MINIFY=0 and =1 of
 * tools/build_site.sh) served over http and driven in headless Chromium side by side; every engine output is hashed and compared.
 *
 *   NODE_PATH=<node_modules> CHROMIUM_PATH=<chrome> node tools/minify_parity.js DIR_PLAIN DIR_MIN
 *
 * Compared, each as the rendered HTML (FNV hash + length):
 *   shelf     N corpus sentences (default 240; every k-th of the shelf, 3–16 words; even ones bare, odd ones vowelled; tr/en
 *             alternating) through the Jumla lab's renderJumlaOut — the calls tools/jumla_equal.js uses
 *   typed     M sentences of tools/typed_battery.txt (default 60), bare, through the same lab, and DabtEngine.vowel(text, endings|full)
 *   story     the first chapter of S stories (default 12) as #story renders it
 *   word      a word sheet (openWord) and a sentence's iʿrāb sheet (openIrabSheet) for W tokens (default 40)
 *   labs      every Atölye lab tab (LAB_TOOLS) as opened, and each one's first text field fed 4 inputs
 *   notes     G grammar notes (default 15) as openRef renders them
 * plus each page's console errors and page errors. SITE_A is loaded twice (the control): a key that differs between its two loads
 * depends on timing (idle work done or not) and is reported as unstable; a key differs only when B differs from both loads of A.
 * Exit 0 when no key differs and neither page logged an error.
 */
const { chromium } = require('playwright-core');
const http = require('http'), fs = require('fs'), path = require('path');

const args = process.argv.slice(2), opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const [A, B] = args.filter((a, i) => !a.startsWith('--') && !(i > 0 && args[i - 1].startsWith('--')));
if (!A || !B) { console.error('usage: minify_parity.js SITE_A SITE_B [--out report.json]'); process.exit(2); }
const N = +opt('--shelf', 240), M = +opt('--typed', 60), S = +opt('--stories', 12), W = +opt('--words', 40), G = +opt('--notes', 15);
const typed = fs.readFileSync(path.join(__dirname, 'typed_battery.txt'), 'utf8').split('\n').map(l => l.trim())
  .filter(l => l && !l.startsWith('#')).map(l => l.replace(/~/g, '').replace(/[\u064B-\u0652\u0670\u0640]/g, '').replace(/\s+/g, ' ').trim())
  .filter(l => /[\u0621-\u064A]/.test(l));
const TYPES = { html: 'text/html; charset=utf-8', js: 'text/javascript; charset=utf-8', json: 'application/json', webmanifest: 'application/manifest+json', png: 'image/png', m4a: 'audio/mp4' };

function serve(root) {
  return new Promise(res => {
    const s = http.createServer((q, r) => {
      const rel = decodeURIComponent(q.url.split('?')[0]).replace(/^\/+/, '') || 'index.html', f = path.join(root, rel);
      if (!f.startsWith(root) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); }
      r.writeHead(200, { 'Content-Type': TYPES[path.extname(f).slice(1)] || 'application/octet-stream', 'Cache-Control': 'no-store' });
      fs.createReadStream(f).pipe(r);
    });
    s.listen(0, '127.0.0.1', () => res(s));
  });
}

async function run(browser, root) {
  const srv = await serve(path.resolve(root)), port = srv.address().port;
  const ctx = await browser.newContext({ serviceWorkers: 'block', viewport: { width: 390, height: 844 } });
  await ctx.addInitScript(() => { window.__QISSA_RENDER_SYNC = true; window.__QISSA_QUIET_OFF = true;
    { let s = 0x9e3779b9; Math.random = () => { s ^= s << 13; s ^= s >>> 17; s ^= s << 5; return (s >>> 0) / 4294967296; }; }   // one seeded sequence on both sites
    try { localStorage.setItem('qissa-welcomed', '1'); localStorage.setItem('qissa-atolye-seen', '1'); } catch (e) {} });
  const p = await ctx.newPage(), errs = [];
  p.on('pageerror', e => errs.push('pageerror: ' + String(e && e.message || e).slice(0, 300)));
  p.on('console', m => { if (m.type() === 'error') errs.push('console: ' + m.text().slice(0, 300)); });
  await p.goto(`http://127.0.0.1:${port}/reader.html`, { waitUntil: 'load', timeout: 300000 });
  await p.waitForFunction(() => typeof STORIES !== 'undefined' && STORIES.length > 10 && (!window.BODY341 || BODY341.ready()), null, { timeout: 300000 });
  await p.waitForTimeout(1500);
  const t0 = Date.now();
  const rows = await p.evaluate(async ({ N, M, S, W, G, typed }) => {
    const H = x => { x = String(x); let a = 2166136261 >>> 0, c = 0; for (let j = 0; j < x.length; j++) { a ^= x.charCodeAt(j); a = Math.imul(a, 16777619) >>> 0; c = (c * 31 + x.charCodeAt(j)) >>> 0; } return a.toString(16) + c.toString(16) + ':' + x.length; };
    const out = {}, put = (k, v) => { out[k] = H(v); }, wait = ms => new Promise(r => setTimeout(r, ms));
    const strip = t => t.replace(/[\u064B-\u0652\u0670\u0640]/g, '');
    const sOf = t => typeof t.s === 'string' ? t.s : (t.s && (t.s.full || t.s.smart || t.s.bare)) || '';   // a token's surface: {full, smart, bare}
    const safe = async (k, fn) => { try { put(k, await fn()); } catch (e) { out[k] = 'THREW ' + String(e && e.message || e).slice(0, 120); } };
    // the tokens for the word sheets, gathered before any story is opened (a story's opening may release what it does not show)
    const toks = []; for (const st of STORIES) for (const c of (st.chapters || [])) for (const sen of (c.sentences || [])) (sen.tokens || []).forEach((t, ti) => { if (/[\u0621-\u064A]/.test(sOf(t))) toks.push({ sen, t, ti }); });
    out['tokens on the shelf'] = String(toks.length);
    // shelf + typed sentences through the Jumla lab (one-shot render, as tools/jumla_equal.js)
    const all = []; for (const st of STORIES) for (const c of (st.chapters || [])) for (const s of (c.sentences || [])) { const w = (s.tokens || []).map(sOf).filter(Boolean); if (w.length >= 3 && w.length <= 16) all.push(w.join(' ')); }
    const k = Math.max(1, Math.floor(all.length / N)), pick = []; for (let i = 0; i < all.length && pick.length < N; i += k) pick.push(pick.length % 2 ? all[i] : strip(all[i]));
    const host = document.createElement('div'); host.id = 'jumlaOut'; document.body.appendChild(host);
    for (let i = 0; i < pick.length; i++) await safe('shelf ' + i + ' ' + pick[i].slice(0, 40), () => { state.uiLang = i % 2 ? 'en' : 'tr'; conjState.jumla = pick[i]; renderJumlaOut(); return host.innerHTML; });
    const ty = typed.slice(0, M);
    for (let i = 0; i < ty.length; i++) {
      await safe('typed ' + i + ' ' + ty[i].slice(0, 40), () => { state.uiLang = i % 2 ? 'en' : 'tr'; conjState.jumla = ty[i]; renderJumlaOut(); return host.innerHTML; });
      if (typeof DabtEngine !== 'undefined' && DabtEngine.vowel) for (const mode of ['endings', 'full']) await safe('dabt ' + mode + ' ' + i, () => JSON.stringify(DabtEngine.vowel(ty[i], mode)));
    }
    host.remove(); state.uiLang = 'tr';
    // stories: the first chapter as #story renders it
    const sts = STORIES.filter(s => s.chapters && s.chapters.length), sk = Math.max(1, Math.floor(sts.length / S));
    for (let i = 0; i < sts.length && i / sk < S; i += sk) await safe('story ' + sts[i].id, async () => { openStory(sts[i]); await wait(250); return document.getElementById('story').innerHTML; });
    // word sheets and iʿrāb sheets
    const wk = Math.max(1, Math.floor(toks.length / W));
    for (let i = 0, n = 0; i < toks.length && n < W; i += wk, n++) {
      const { sen, t, ti } = toks[i];
      await safe('word ' + n + ' ' + sOf(t), async () => { closeSheet(); openWord(t, null, 'word', { sen, ti }); await wait(60); return sheetInner.innerHTML; });
      if (n % 4 === 0) await safe('irab ' + n, async () => { closeSheet(); openIrabSheet(sen); await wait(60); return sheetInner.innerHTML; });
    }
    closeSheet();
    // the Atölye page and every lab tab, opened, then its first text field fed four inputs
    await safe('atolye', async () => { openAtolye(); await wait(300); return sheetInner.innerHTML; }); closeSheet();
    RootFinder.corpusIndex();   // the labs' example chips read it once it exists (idle work): built here on both sites alike
    const inputs = ['كتب', 'ذَهَبَ الرَّجُلُ إِلَى السُّوقِ', 'مستشفى', 'إن الله غفور رحيم'];
    for (const tool of [{ id: 'home' }].concat(LAB_TOOLS)) {
      await safe('lab ' + tool.id, async () => { conjState.lab = tool.id; openConjugator(); await wait(250); return sheetInner.innerHTML; });
      const f = sheetInner.querySelector('#labBody input[type="text"], #labBody input:not([type]), #labBody textarea, #labBody input[type="search"]');
      if (f) for (let j = 0; j < inputs.length; j++) await safe('lab ' + tool.id + ' in' + j, async () => {
        f.value = inputs[j]; f.dispatchEvent(new Event('input', { bubbles: true })); f.dispatchEvent(new Event('change', { bubbles: true }));
        await wait(350); return (document.getElementById('labBody') || sheetInner).innerHTML; });
      closeSheet();
    }
    // grammar notes
    const gids = Object.keys(GRAMMAR), gk = Math.max(1, Math.floor(gids.length / G));
    for (let i = 0, n = 0; i < gids.length && n < G; i += gk, n++) await safe('note ' + gids[i], async () => { closeSheet(); openRef(gids[i]); await wait(120); return sheetInner.innerHTML; });
    closeSheet();
    return out;
  }, { N, M, S, W, G, typed });
  const ms = Date.now() - t0;
  await ctx.close(); srv.close();
  return { rows, errs, ms };
}

(async () => {
  const browser = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH });
  const a = await run(browser, A), b = await run(browser, B), a2 = await run(browser, A);   // A twice: the control
  await browser.close();
  const keys = [...new Set([...Object.keys(a.rows), ...Object.keys(b.rows)])];
  // a key whose output differs between two loads of the SAME site depends on timing (idle work done or not), not on the build:
  // it is reported as unstable, and it counts as a difference only if B differs from both loads of A
  const unstable = keys.filter(k => a.rows[k] !== a2.rows[k]), diff = keys.filter(k => a.rows[k] !== b.rows[k] && a2.rows[k] !== b.rows[k]);
  const threw = keys.filter(k => /^THREW/.test(a.rows[k] || '') || /^THREW/.test(b.rows[k] || ''));
  const cnt = p => keys.filter(k => k.startsWith(p)).length;
  const rep = { a: A, b: B, keys: keys.length, by: Object.fromEntries(['shelf', 'typed', 'dabt', 'story', 'word', 'irab', 'atolye', 'lab', 'note'].map(p => [p, cnt(p)])),
    differ: diff.map(k => [k, a.rows[k], b.rows[k]]), unstable, sameAfterControl: keys.length - diff.length, threwBoth: threw.filter(k => a.rows[k] === b.rows[k]), errsA: a.errs, errsB: b.errs, msA: a.ms, msB: b.ms };
  if (opt('--out')) fs.writeFileSync(opt('--out'), JSON.stringify({ ...rep, rowsA: a.rows, rowsB: b.rows }, null, 1));
  console.log(JSON.stringify({ keys: rep.keys, by: rep.by, differ: rep.differ.length, unstable: unstable.length, unstableKeys: unstable.slice(0, 10), equalAB: keys.filter(k => a.rows[k] === b.rows[k]).length, firstDiffer: rep.differ.slice(0, 5), threwBoth: rep.threwBoth.length, errsA: a.errs.length, errsB: b.errs.length, msA: a.ms, msB: b.ms }, null, 1));
  if (a.errs.length || b.errs.length) console.log('errors:', JSON.stringify({ A: a.errs.slice(0, 5), B: b.errs.slice(0, 5) }));
  process.exit(diff.length || a.errs.length || b.errs.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
