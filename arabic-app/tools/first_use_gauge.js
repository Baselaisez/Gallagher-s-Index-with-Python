#!/usr/bin/env node
/* first_use_gauge.js (v491-ACL) — how long is the way from an empty profile to the first right answer?
 *   CHROMIUM_PATH=<chrome> NODE_PATH=<node_modules> node tools/first_use_gauge.js [--root DIR]      DIR = prototype/ (default) or a built site
 * A new reader who knows no Arabic, 390 px, in Turkish and in English, taps the way the screens offer until the first step is finished. Printed: taps to the
 * first right answer and to the end of the first step, controls and words on every screen on the way, words read before the first Arabic question, and where
 * the browser's back key leads from a word card. It knows the old welcome (three steps, up to v490) and the one of v491, so that both can be measured.
 */
const { chromium } = require('playwright-core'), http = require('http'), fs = require('fs'), path = require('path');
const at = process.argv.indexOf('--root'), ROOT = path.resolve(at > 0 ? process.argv[at + 1] : path.join(__dirname, '..', 'prototype'));
const TY = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.avif': 'image/avif', '.webp': 'image/webp', '.woff2': 'font/woff2', '.webmanifest': 'application/manifest+json' };
const WAY = ['#op491.asking [data-pic="asad"]:not([disabled])', '#op491.asking [data-ac="on"]', '#op491.asking [data-w="0"]', '.sheet.show [data-pick-level="1"]', '.sheet.show #onbAdim', '.sheet.show #onbNext', '.sheet.show #il379Go', '.sheet.show #il379Next', 'ANSWER'];
const look = () => { const seen = e => { const r = e.getBoundingClientRect(); if (r.width < 4 || r.height < 4 || r.bottom <= 0 || r.top >= innerHeight || r.right <= 0 || r.left >= innerWidth) return false; const x = Math.min(innerWidth - 1, Math.max(1, (r.left + r.right) / 2)), y = Math.min(innerHeight - 1, Math.max(1, (Math.max(0, r.top) + Math.min(innerHeight, r.bottom)) / 2)), t = document.elementFromPoint(x, y); return !!t && (e.contains(t) || t.contains(e)); };
  const top = document.querySelector('#op491.asking .o-ask') || document.querySelector('.sheet.show') || document.body, w = (top.innerText || '').split(/\s+/).filter(x => /[A-Za-zÇĞİÖŞÜçğıöşü]/.test(x)).length;
  return { controls: [...document.querySelectorAll('button, a[href], input, select, [role=button]')].filter(e => seen(e) && !e.matches('.word')).length, words: w, on: top === document.body ? 'shelf' : top.matches('.o-ask') ? 'welcome' : 'sheet' }; };
(async () => {
  const srv = http.createServer((q, s) => { if (q.url === '/before') { s.writeHead(200, { 'content-type': 'text/html' }); return s.end('<title>before</title>'); } const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (!f.startsWith(ROOT) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { s.writeHead(404); return s.end(); } s.writeHead(200, { 'content-type': TY[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(s); });
  await new Promise(ok => srv.listen(0, '127.0.0.1', ok)); const base = `http://127.0.0.1:${srv.address().port}`, b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH }), out = [];
  try { for (const lang of ['tr', 'en']) {
    const c = await b.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, serviceWorkers: 'block', locale: lang === 'tr' ? 'tr-TR' : 'en-US' }), p = await c.newPage(), errs = []; p.on('pageerror', e => errs.push(e.message)); const Z = ms => p.waitForTimeout(ms);
    await p.goto(base + '/before'); await p.goto(base + '/reader.html', { timeout: 180000 }); await p.waitForFunction(() => window.__qissaBootedAt && typeof Ilk379 !== 'undefined', null, { timeout: 180000 }); await p.waitForSelector('#op491.asking [data-w], .sheet.show [data-pick-level]', { timeout: 30000 }); await Z(900);
    const r = { lang, first: 0, step: 0, before: 0, screens: [], dead: null }; let taps = 0, read = 0;
    for (let i = 0; i < 60; i++) {
      if (await p.locator('.sheet.show #il379Enough').count()) { r.step = taps; break; }
      const s = await p.evaluate(look), n = await p.evaluate(W => { const ok = e => { if (!e) return false; const q = getComputedStyle(e), b = e.getBoundingClientRect(); return b.width > 0 && q.visibility !== 'hidden'; }; for (const w of W) { if (w !== 'ANSWER') { if (ok(document.querySelector(w))) return w; continue; } const G = typeof Ilk379 !== 'undefined' && Ilk379.G, k = G && G.o ? G.o.findIndex(y => y.ok) : -1; if (k >= 0 && document.querySelector(`.sheet.show [data-o="${k}"]`)) return `.sheet.show [data-o="${k}"]`; } return null; }, WAY);
      if (!r.first) { r.screens.push(`${s.on} ${s.controls} controls, ${s.words} words`); read += s.words; } if (!n) { r.dead = r.screens[r.screens.length - 1] || 'step'; break; }
      await p.locator(n).first().click(); taps++; if (!r.first && /asad|data-o/.test(n)) { r.first = taps; r.before = read; } await Z(n.includes('data-w') || n.includes('onb') || n.includes('on"') ? 900 : 260);
    }
    // the back key from a word card inside a story
    await p.evaluate(() => { try { closeSheet(); } catch (e) {} const t = document.querySelector('#t351Skip'); if (t) t.click(); openStory(STORIES.find(s => s.level === 1)); }); await Z(900); await p.evaluate(() => { const t = document.querySelector('#t351Skip'); if (t) t.click(); document.querySelector('#story .word').click(); }); await Z(700); const where = () => p.evaluate(() => location.pathname === '/before' ? 'out of the app' : document.querySelector('.sheet.show') ? 'sheet' : document.body.classList.contains('lib-mode') ? 'shelf' : 'story'); r.back = [await where()];
    for (let i = 0; i < 4 && r.back[r.back.length - 1] !== 'out of the app'; i++) { await p.evaluate(() => { history.back(); }).catch(() => {}); await Z(1100); r.back.push(await where().catch(() => 'out of the app')); }
    out.push(r); console.log(`${lang}: first right answer after ${r.first} taps, first step finished after ${r.step} taps${r.dead ? ', DEAD END at ' + r.dead : ''}; ${r.before} words read before it; screens: ${r.screens.join(' → ')}; back key: ${r.back.join(' → ')}${errs.length ? '; ERRORS ' + errs.join(' | ').slice(0, 300) : ''}`); await c.close(); }
  } finally { await b.close(); srv.close(); }
})().catch(e => { console.error(e); process.exit(1); });
