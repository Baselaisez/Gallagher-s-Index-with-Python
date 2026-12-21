/**
 * The web launch, proved in a real browser (v372-OPS): the bundle tools/web_release.py builds, served with the headers its
 * .htaccess sets, through the first visit, offline, and an update to a new build.
 *
 *   NODE_PATH=<node_modules> CHROMIUM_PATH=<chrome> node tools/web_launch_test.js [--site DIR] [--base URL --switch "CMD"]
 *
 * Without --base it serves --site (default: the newest dist/qissa-web-v*) itself, applying the bundle's rules
 * (dist/qissa-web-v<N>.headers.json — written by the same code as the .htaccess and the Nginx snippet: MIME, the cache classes,
 * the security headers with the Content-Security-Policy, the precompressed .br/.gz copies). With --base it drives a real server
 * (Apache with the .htaccess, Nginx with the snippet) and runs --switch to move that server to the second build (the deploy's
 * atomic switch: `ln -sfn NEW current`); the switch command gets the new build's folder as $NEW.
 *
 * Steps, each timed: (1) the entrance page loads, (2) the service worker installs and controls it, (3) the entrance page warms
 * the offline cache, (4) the reader opens and shows the shelf, (5) a story opens; (6) with the network OFF the reader reloads
 * and a story opens; (7) a NEW build (a copy whose code differs, so its app-<hash>.js has another name, and whose sw.js has the
 * next stamp) replaces the old one on the server: the browser runs the new code and the old cache is gone, and the new build
 * works offline. Throughout: no CSP violation, no console error, no page error, no failed request.
 */
const { chromium } = require('playwright-core');
const http = require('http'), fs = require('fs'), path = require('path'), os = require('os'), crypto = require('crypto'), cp = require('child_process');

const arg = (k, d) => { const i = process.argv.indexOf(k); return i > 0 ? process.argv[i + 1] : d; };
const DIST = path.resolve(__dirname, '..', 'dist');
const newest = () => !fs.existsSync(DIST) ? null : fs.readdirSync(DIST).filter(f => /^qissa-web-v\d+$/.test(f)).sort((a, b) => +b.slice(11) - +a.slice(11))[0];
const SITE = path.resolve(arg('--site', newest() ? path.join(DIST, newest()) : ''));
if (!SITE || !fs.existsSync(path.join(SITE, 'reader.html'))) { console.error('no bundle: run python3 tools/web_release.py first'); process.exit(2); }
const RULES = JSON.parse(fs.readFileSync(SITE + '.headers.json', 'utf8'));
const BASE_ARG = arg('--base', null), SWITCH = arg('--switch', null);

let failed = 0; const T = {};
function ok(name, cond, detail) { console.log((cond ? 'PASS ' : 'FAIL ') + name + (cond ? '' : ' — ' + detail)); if (!cond) failed++; }

// ---- the second build: the same site with different code (so a new app-<hash>.js) and the next sw.js stamp
function makeNextBuild(src) {
  const dst = fs.mkdtempSync(path.join(path.dirname(src), path.basename(src) + '-next-'));
  cp.execFileSync('cp', ['-a', src + '/.', dst + '/']);
  const page = path.join(dst, 'reader.html'); let html = fs.readFileSync(page, 'utf8');
  const old = html.match(/<script src="(app(?:-[0-9a-f]{10})?\.js)"><\/script>/)[1];   // app.js: a bundle from before v372-OPS
  const code = fs.readFileSync(path.join(dst, old), 'utf8') + '\nwindow.__qissaBuild372 = "next";\n';
  const name = old === 'app.js' ? old : 'app-' + crypto.createHash('sha256').update(code, 'utf8').digest('hex').slice(0, 10) + '.js';
  for (const f of [old, old + '.br', old + '.gz']) fs.rmSync(path.join(dst, f), { force: true });
  fs.writeFileSync(path.join(dst, name), code);
  html = html.split(old).join(name); fs.writeFileSync(page, html);
  for (const f of ['reader.html.br', 'reader.html.gz', 'sw.js.br', 'sw.js.gz']) fs.rmSync(path.join(dst, f), { force: true });   // stale copies of edited files
  const sw = path.join(dst, 'sw.js'), s = fs.readFileSync(sw, 'utf8'), v = +s.match(/const CACHE = 'qissa-v(\d+)'/)[1];
  fs.writeFileSync(sw, s.replace(/const CACHE = 'qissa-v\d+'/, `const CACHE = 'qissa-v${v + 1}'`));
  return { dir: dst, app: name, cache: 'qissa-v' + (v + 1), oldCache: 'qissa-v' + v };
}

// ---- the local server: the bundle's rules (headers.json), the same classes the .htaccess writes
function startServer() {
  let root = SITE; const log = [];
  const cacheFor = rel => { for (const [re, v] of RULES.cache) if (new RegExp(re).test(rel)) return v; return null; };
  const srv = http.createServer((q, r) => {
    let rel = decodeURIComponent(q.url.split('?')[0]).replace(/^\/+/, '');
    log.push(rel);
    if (rel.split('/').some(s => s.startsWith('.'))) { r.writeHead(403); return r.end(); }
    let file = path.join(root, rel);
    if (fs.existsSync(file) && fs.statSync(file).isDirectory()) {
      if (!fs.existsSync(path.join(file, 'index.html'))) { r.writeHead(403); return r.end('no listing'); }
      file = path.join(file, 'index.html'); rel = path.posix.join(rel, 'index.html').replace(/^\//, '');
    }
    if (!file.startsWith(root) || !fs.existsSync(file)) { r.writeHead(404, RULES.common); return r.end('not found'); }
    const ext = path.extname(file).slice(1), h = Object.assign({}, RULES.common, { 'Content-Type': RULES.mime[ext] || 'application/octet-stream' });
    const cc = cacheFor(rel); if (cc) h['Cache-Control'] = cc;
    const ae = String(q.headers['accept-encoding'] || ''); let body = file;
    if (RULES.precompressed.includes(ext)) {
      h['Vary'] = 'Accept-Encoding';
      if (/\bbr\b/.test(ae) && fs.existsSync(file + '.br')) { body = file + '.br'; h['Content-Encoding'] = 'br'; }
      else if (/\bgzip\b/.test(ae) && fs.existsSync(file + '.gz')) { body = file + '.gz'; h['Content-Encoding'] = 'gzip'; }
    }
    h['Content-Length'] = fs.statSync(body).size;
    r.writeHead(200, h); if (q.method === 'HEAD') return r.end(); fs.createReadStream(body).pipe(r);
  });
  return { srv, log, setRoot: d => { root = d; } };
}

(async () => {
  let server = null, base = BASE_ARG;
  if (!base) { server = startServer(); await new Promise(r => server.srv.listen(0, '127.0.0.1', r)); base = 'http://127.0.0.1:' + server.srv.address().port + '/'; }
  if (!base.endsWith('/')) base += '/';
  console.log('site ' + SITE + '\nbase ' + base + (server ? ' (the test\'s own server, the bundle\'s header rules)' : ' (an external server)'));
  const browser = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH });
  const ctx = await browser.newContext({ viewport: { width: 412, height: 860 } });
  await ctx.addInitScript(() => {
    window.__csp372 = [];
    document.addEventListener('securitypolicyviolation', e => window.__csp372.push(e.violatedDirective + ' ' + e.blockedURI + ' ' + (e.sourceFile || '') + ':' + (e.lineNumber || '')));
    try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {}
  });
  const errs = [], csp = [], badReq = [];
  const watch = p => {
    p.on('pageerror', e => errs.push('pageerror ' + String(e).slice(0, 300)));
    p.on('console', m => { if (m.type() === 'error') errs.push('console ' + m.text().slice(0, 300)); if (/Content Security Policy/i.test(m.text())) csp.push(m.text().slice(0, 300)); });
    p.on('requestfailed', q => { const f = q.failure() && q.failure().errorText; if (!/ERR_INTERNET_DISCONNECTED|ERR_ABORTED/.test(f || '')) badReq.push(q.url() + ' ' + f); });
    p.on('response', r => { if (r.status() >= 400) badReq.push(r.url() + ' ' + r.status()); });
  };
  const page = await ctx.newPage(); watch(page);
  const ms = async (k, fn) => { const t = Date.now(); const v = await fn(); T[k] = Date.now() - t; return v; };
  const readCsp = async () => { try { return await page.evaluate(() => window.__csp372.slice()); } catch (e) { return []; } };
  let next = null;
  try {
    // (1) the entrance page
    const resp = await ms('entrance load', () => page.goto(base, { waitUntil: 'load' }));
    const hdr = resp.headers();
    ok('the entrance page loads with the security headers', resp.status() === 200 && /script-src 'self' 'sha256-/.test(hdr['content-security-policy'] || '') && hdr['x-content-type-options'] === 'nosniff' && /no-cache/.test(hdr['cache-control'] || ''),
      JSON.stringify({ s: resp.status(), csp: (hdr['content-security-policy'] || '').slice(0, 60), cc: hdr['cache-control'] }));
    // (2) the worker installs and controls the page
    await ms('service worker active + controlling', () => page.waitForFunction(() => navigator.serviceWorker && navigator.serviceWorker.controller, null, { timeout: 30000 }));
    ok('the service worker installs and controls the entrance page', await page.evaluate(() => !!navigator.serviceWorker.controller));
    const scope = await page.evaluate(async () => (await navigator.serviceWorker.getRegistration()).scope);
    ok('its scope is the app\'s folder', scope === base, scope);
    // (3) the entrance page warms the offline cache
    await ms('entrance warms the offline cache', () => page.waitForFunction(() => !!localStorage.getItem('qissa-entrance-ready'), null, { timeout: 300000 }));
    const cached = await page.evaluate(async () => { const o = {}; for (const k of await caches.keys()) o[k] = (await (await caches.open(k)).keys()).length; return o; });
    ok('the app\'s files are cached (the shell + the hashed data)', Object.keys(cached).some(k => /^qissa-v\d+$/.test(k)) && (cached['qissa-data'] || 0) >= 10, JSON.stringify(cached));
    // (4) the reader: «Open» on the entrance page
    await ms('reader: the shelf on screen', async () => { await page.click('#open'); await page.waitForSelector('.lib-card', { timeout: 120000 }); });
    const cards = await page.locator('.lib-card').count();
    ok('the reader shows the shelf', cards > 0, 'cards=' + cards);
    // (5) a story opens
    await ms('a story opens', async () => { await page.locator('.lib-card').first().click(); await page.waitForSelector('.sentence .word', { timeout: 120000 }); });
    ok('a story opens', await page.locator('.sentence .word').count() > 0);
    // (6) offline
    await ctx.setOffline(true);
    await ms('offline: reader reload to shelf', async () => { await page.goto(base + 'reader.html', { waitUntil: 'load' }); await page.waitForSelector('.lib-card', { timeout: 120000 }); });
    await ms('offline: a story opens', async () => { await page.locator('.lib-card').nth(1).click(); await page.waitForSelector('.sentence .word', { timeout: 120000 }); });
    ok('with the network off the reader reloads and a story opens', await page.locator('.sentence .word').count() > 0);
    await ms('offline: entrance page reload', () => page.goto(base, { waitUntil: 'load' }));
    ok('with the network off the entrance page opens', (await page.title()).length > 0);
    await ctx.setOffline(false);
    // (7) a new build replaces the old one
    next = makeNextBuild(SITE);
    if (server) server.setRoot(next.dir); else if (SWITCH) cp.execSync(SWITCH, { env: Object.assign({}, process.env, { NEW: next.dir }), stdio: 'inherit' });
    else throw new Error('--base needs --switch to move the server to the next build');
    await ms('update: the new build runs', async () => {
      for (let i = 0; i < 6; i++) {   // a returning reader opens the app; the worker's stamp moved, so the next launch is the new build
        await page.goto(base + 'reader.html', { waitUntil: 'load' });
        await page.waitForSelector('.lib-card', { timeout: 120000 });
        if (await page.evaluate(() => window.__qissaBuild372 === 'next')) return;
        await page.waitForTimeout(500);
      }
    });
    // the new worker (the next stamp) installs beside the page and, on activate, deletes every other versioned cache
    await ms('update: the old cache dropped', async () => {
      for (let i = 0; i < 120; i++) {
        const k = await page.evaluate(async () => caches.keys());
        if (k.includes(next.cache) && !k.includes(next.oldCache)) return;
        if (i === 20) console.log('  (after 10 s) worker: ' + JSON.stringify(await page.evaluate(async () => { const r = await navigator.serviceWorker.getRegistration(); const s = w => w && (w.scriptURL + ' ' + w.state); return { active: s(r.active), waiting: s(r.waiting), installing: s(r.installing), keys: await caches.keys() }; })));
        await page.waitForTimeout(500);
      }
    });
    const after = await page.evaluate(async () => ({ build: window.__qissaBuild372 || null, keys: await caches.keys(), app: [...document.scripts].map(s => s.getAttribute('src')).filter(s => /^app[-.]/.test(s || '')) }));
    ok('after the update the page runs the NEW code (its own app-<hash>.js)', after.build === 'next' && (after.app[0] === next.app || next.app === 'app.js'), JSON.stringify(after));
    ok('the old build\'s cache is gone, the new one is in place', after.keys.includes(next.cache) && !after.keys.includes(next.oldCache), JSON.stringify(after.keys));
    await ctx.setOffline(true);
    await page.goto(base + 'reader.html', { waitUntil: 'load' }); await page.waitForSelector('.lib-card', { timeout: 120000 });
    await page.locator('.lib-card').first().click(); await page.waitForSelector('.sentence .word', { timeout: 120000 });
    ok('the new build works offline, with its own code', await page.evaluate(() => window.__qissaBuild372 === 'next'));
    await ctx.setOffline(false);
    csp.push(...await readCsp());
  } catch (e) {
    ok('the launch run completed', false, String(e).slice(0, 500));
    csp.push(...await readCsp());
  } finally {
    ok('nothing blocked by the Content-Security-Policy', csp.length === 0, csp.slice(0, 5).join(' | '));
    ok('no console error, no page error', errs.length === 0, errs.slice(0, 5).join(' | '));
    ok('no failed request', badReq.length === 0, badReq.slice(0, 5).join(' | '));
    console.log('timings (ms): ' + JSON.stringify(T));
    await browser.close();
    if (server) server.srv.close();
    if (next && !SWITCH) fs.rmSync(next.dir, { recursive: true, force: true });
    if (next && SWITCH) console.log('next build left at ' + next.dir + ' (the server points at it)');
  }
  console.log(failed ? `\n${failed} failure(s)` : '\nall web launch checks passed');
  process.exit(failed ? 1 : 0);
})();
