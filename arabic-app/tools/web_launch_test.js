/**
 * (v491-SPD) … (10) a metered line (thin), will the browser keep the data (keep), and with --stored the switch DEPLOY_STORED turned on and off on a live site,
 * on hosts that keep their word and hosts that do not (ways; --prev DIR with DIR.b beside it: from the build before, both forms).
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
 * works offline. (8, v374-WEB; the test's own server only) the code in two parts: with the late files refused the door and a story
 * work on the core alone (no late name read, the core's size within its budget), a tap that needs the rest is held, says so and offers
 * a retry, and after the retry the held tap and the word's full sheet open; one complete visit straight to the reader is then enough
 * for a story, a word and a lab offline; (9) with --prev DIR (the bundle that is live now) a reader who has that build cached gets this
 * one whole: its core, its late files, no file of the old build left. (10, v491-FST) what a door asks for, counted: a new reader's first question on a few
 * small files (--first runs this step alone). Throughout: no CSP violation, no console error, no page error, no failed request.
 */
const { chromium } = require('playwright-core');
const http = require('http'), fs = require('fs'), path = require('path'), os = require('os'), crypto = require('crypto'), cp = require('child_process');

const arg = (k, d) => { const i = process.argv.indexOf(k); return i > 0 ? process.argv[i + 1] : d; };
const DIST = path.resolve(__dirname, '..', 'dist');
const newest = () => !fs.existsSync(DIST) ? null : fs.readdirSync(DIST).filter(f => /^qissa-web-v\d+$/.test(f)).sort((a, b) => +b.slice(11) - +a.slice(11))[0];
let SITE = path.resolve(arg('--site', newest() ? path.join(DIST, newest()) : ''));
if (!SITE || !fs.existsSync(path.join(SITE, 'reader.html'))) { console.error('no bundle: run python3 tools/web_release.py first'); process.exit(2); }
// --stored: the bundle in its stored form (v375-WEB, tools/stored_br.js) — a copy with <site>.b laid over it, as deploy_upload.sh leaves it on a host that passed the probe
const STORED = process.argv.includes('--stored'), PLAIN = SITE; if (STORED) { if (!fs.existsSync(path.join(SITE + '.b', 'reader.html'))) { console.error('no ' + SITE + '.b'); process.exit(2); } SITE = fs.mkdtempSync(path.join(path.dirname(SITE), path.basename(SITE) + '-stored-')); for (const d of [PLAIN, PLAIN + '.b']) cp.execFileSync('cp', ['-a', d + '/.', SITE + '/']); process.on('exit', () => fs.rmSync(SITE, { recursive: true, force: true })); }
const RULES = JSON.parse(fs.readFileSync(PLAIN + '.headers.json', 'utf8'));
const isB = n => /\.b\.(js|bin)$/.test(n), zl = require('zlib'), rdf = f => isB(f) ? zl.brotliDecompressSync(fs.readFileSync(f)).toString('utf8') : fs.readFileSync(f, 'utf8'), wrf = (f, t) => fs.writeFileSync(f, isB(f) ? zl.brotliCompressSync(Buffer.from(t, 'utf8'), { params: { [zl.constants.BROTLI_PARAM_QUALITY]: 5 } }) : t);
const BASE_ARG = arg('--base', null), SWITCH = arg('--switch', null);

let failed = 0; const T = {};
function ok(name, cond, detail) { console.log((cond ? 'PASS ' : 'FAIL ') + name + (cond ? '' : ' — ' + detail)); if (!cond) failed++; }

// ---- the second build: the same site with different code (so a new app-<hash>.js) and the next sw.js stamp
function makeNextBuild(src) {
  const dst = fs.mkdtempSync(path.join(path.dirname(src), path.basename(src) + '-next-'));
  cp.execFileSync('cp', ['-a', src + '/.', dst + '/']);
  const page = path.join(dst, 'reader.html'); let html = fs.readFileSync(page, 'utf8');
  const old = html.match(/<script src="(app(?:-[0-9a-f]{10})?(?:\.b)?\.js)"><\/script>/)[1];   // app.js: a bundle from before v372-OPS
  const remark = (t, a, b) => t.split(JSON.stringify(a)).join(JSON.stringify(b));   // (a stored script says its own name in its last line)
  const code = rdf(path.join(dst, old)) + '\nwindow.__qissaBuild372 = "next";\n';
  const name = old === 'app.js' ? old : 'app-' + crypto.createHash('sha256').update(code, 'utf8').digest('hex').slice(0, 10) + (isB(old) ? '.b.js' : '.js');
  for (const f of [old, old + '.br', old + '.gz']) fs.rmSync(path.join(dst, f), { force: true });
  wrf(path.join(dst, name), remark(code, old, name));
  html = html.split(old).join(name);
  const late = JSON.parse((html.match(/\bcode:(\[[^\]]*\])/) || [0, '[]'])[1]);   // (v374-WEB) the late code changes too: a mixed build would show
  if (late.length) { const f = late[late.length - 1], c = rdf(path.join(dst, f)) + '\nwindow.__qissaLate374 = "next";\n', g = 'app-' + crypto.createHash('sha256').update(c, 'utf8').digest('hex').slice(0, 10) + (isB(f) ? '.b.js' : '.js');
    fs.rmSync(path.join(dst, f)); wrf(path.join(dst, g), remark(c, f, g)); html = html.split(f).join(g); }
  // the loader's own inline script names that file: the policy of the next build carries its hash, as web_release.py would write it
  const inline = t => [...t.matchAll(/<script(?![^>]*\bsrc=)[^>]*>([\s\S]*?)<\/script>/g)].map(m => `'sha256-${crypto.createHash('sha256').update(m[1], 'utf8').digest('base64')}'`);
  const had = new Set(inline(fs.readFileSync(page, 'utf8'))), more = inline(html).filter(h => !had.has(h)), add = t => more.length ? t.split("script-src 'self'").join("script-src 'self' " + more.join(' ')) : t;
  const rules = JSON.parse(add(JSON.stringify(RULES))), ht = path.join(dst, '.htaccess'); if (fs.existsSync(ht)) fs.writeFileSync(ht, add(fs.readFileSync(ht, 'utf8')));
  fs.writeFileSync(page, html);
  for (const f of ['reader.html.br', 'reader.html.gz', 'sw.js.br', 'sw.js.gz']) fs.rmSync(path.join(dst, f), { force: true });   // stale copies of edited files
  const sw = path.join(dst, 'sw.js'), s = fs.readFileSync(sw, 'utf8'), v = +s.match(/const CACHE = 'qissa-v(\d+)'/)[1];
  fs.writeFileSync(sw, s.replace(/const CACHE = 'qissa-v\d+'/, `const CACHE = 'qissa-v${v + 1}'`));
  return { dir: dst, rules, app: name, cache: 'qissa-v' + (v + 1), oldCache: 'qissa-v' + v };
}

// ---- the local server: the bundle's rules (headers.json), the same classes the .htaccess writes
function startServer() {
  let root = SITE, refuse = null, rules = RULES, mangle = null, lie = null; const log = [];
  const cacheFor = rel => { for (const [re, v] of RULES.cache) if (new RegExp(re).test(rel)) return v; return null; };
  const srv = http.createServer((q, r) => {
    let rel = decodeURIComponent(q.url.split('?')[0]).replace(/^\/+/, '');
    log.push(rel); if (refuse && refuse(rel)) { r.writeHead(503); return r.end(); }
    if (rel.split('/').some(s => s.startsWith('.'))) { r.writeHead(403); return r.end(); }
    let file = path.join(root, rel); if (/^pictures\/launch-test-/.test(rel)) file = path.join(root, 'icons/icon-192.png');   // (v375-WEB) a picture, whatever the bundle has
    if (fs.existsSync(file) && fs.statSync(file).isDirectory()) {
      if (!fs.existsSync(path.join(file, 'index.html'))) { r.writeHead(403); return r.end('no listing'); }
      file = path.join(file, 'index.html'); rel = path.posix.join(rel, 'index.html').replace(/^\//, '');
    }
    if (!file.startsWith(root) || !fs.existsSync(file)) { r.writeHead(404, rules.common); return r.end('not found'); }
    const ext = path.extname(file).slice(1), h = Object.assign({}, rules.common, { 'Content-Type': RULES.mime[ext] || 'application/octet-stream' });
    const cc = cacheFor(rel); if (cc) h['Cache-Control'] = cc;
    const ae = String(q.headers['accept-encoding'] || ''); let body = file;
    if (RULES.precompressed.includes(ext)) {
      h['Vary'] = 'Accept-Encoding';
      if (/\bbr\b/.test(ae) && fs.existsSync(file + '.br')) { body = file + '.br'; h['Content-Encoding'] = 'br'; }
      else if (/\bgzip\b/.test(ae) && fs.existsSync(file + '.gz')) { body = file + '.gz'; h['Content-Encoding'] = 'gzip'; }
    }
    if (RULES.stored && new RegExp(RULES.stored).test(rel)) { h['Vary'] = 'Accept-Encoding'; if (lie !== 'missing') h['Content-Encoding'] = lie === 'wrong' ? 'gzip' : 'br'; if (!/\bbr\b/.test(ae)) { body = file.replace('.b.', '.'); delete h['Content-Encoding']; } else if (lie === 'double') { const b = zl.brotliCompressSync(fs.readFileSync(body), { params: { [zl.constants.BROTLI_PARAM_QUALITY]: 0 } }); h['Content-Length'] = b.length; r.writeHead(200, h); return r.end(q.method === 'HEAD' ? undefined : b); } }
    h['Content-Length'] = fs.statSync(body).size; const mg = mangle && q.method === 'GET' && mangle(rel);   // (v375-WEB) a file that arrives wrong: 'cut' short but answered as whole, 'drop' the connection breaks, 'page' an HTML page in its place
    if (mg) { const all = fs.readFileSync(body); if (mg === 'drop') { r.writeHead(200, h); r.write(all.subarray(0, all.length >> 1)); return setTimeout(() => r.destroy(), 50); } const b = mg === 'cut' ? all.subarray(0, all.length >> 1) : Buffer.from('<!doctype html><p>busy'); h['Content-Length'] = b.length; r.writeHead(200, h); return r.end(b); }
    r.writeHead(200, h); if (q.method === 'HEAD') return r.end(); fs.createReadStream(body).pipe(r);
  });
  return { srv, log, setRoot: (d, ru) => { root = d; rules = ru || RULES; }, setRefuse: f => { refuse = f; }, setMangle: f => { mangle = f; }, setLie: f => { lie = f; } };
}

// ---- (v374-WEB) the code in two parts
const CORE_KB = 260, DOOR_KB = 400;   // gzip: the core code; everything before the first card (page + core + core slice). v374: 199 and 366; v491: 233 and 475; v492: 371, nothing sent twice
async function visitor(browser, base, sw, line, more) {   // line: what the browser says of the connection ({ effectiveType: '3g' }); more: localStorage
  const c = await browser.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, locale: 'tr-TR', serviceWorkers: sw ? 'allow' : 'block' });
  await c.addInitScript(() => { window.__csp372 = []; document.addEventListener('securitypolicyviolation', e => window.__csp372.push(e.violatedDirective + ' ' + e.blockedURI)); try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} });
  if (more) await c.addInitScript(o => { try { for (const k in o) if (localStorage.getItem(k) === null) localStorage.setItem(k, o[k]); } catch (e) {} }, more);
  if (line) await c.addInitScript(o => { const n = Object.assign(new EventTarget(), { saveData: false, effectiveType: '4g' }, o); window.__line491 = n; Object.defineProperty(navigator, 'connection', { configurable: true, get: () => n }); }, line);
  const p = await c.newPage(); p.errs = []; p.on('pageerror', e => p.errs.push(String(e).slice(0, 200)));
  p.pend = new Map(); p.on('request', q => p.pend.set(q, q.url().replace(base, ''))); for (const ev of ['requestfinished', 'requestfailed']) p.on(ev, q => p.pend.delete(q));   /* what a page that never loads still waits for */
  await p.goto(base + 'reader.html', { waitUntil: 'commit' }); await p.waitForSelector('.lib-card:not(.skel)', { timeout: 120000 }); return { c, p };
}
const lateIn = p => p.waitForFunction(() => window.BODY341 && BODY341.ready() && Late374.ran, null, { timeout: 180000 });
const fullWord = async p => { await p.locator('#story .word').nth(1).click(); await p.waitForFunction(() => document.querySelectorAll('#sheetInner [role=tab]').length >= 3, null, { timeout: 60000 }); };
async function indexCheck(browser, server, base) {   // the code is in, the shelf is not: the Atölye's index opens, a tool waits and opens by itself
  server.setRefuse(rel => /^data\/(g1|v1|s1|[bpo]\d+)-/.test(rel)); const { c, p } = await visitor(browser, base, false);
  try {
    await p.waitForFunction(() => Late374.ran, null, { timeout: 60000 }); await p.locator('#tabbar [data-nav=atolye]').click(); await p.waitForSelector('#labSearch', { timeout: 15000 });
    await p.evaluate(() => sheetInner.querySelector('#labHits [data-tool=qawaid]').click()); await p.waitForTimeout(400);
    const r = await p.evaluate(() => ({ early: !!document.getElementById('qawaidIn'), says: document.getElementById('labBody').textContent.trim(), miss: (window.__bodyMiss341 || []).length }));
    server.setRefuse(null); await p.waitForSelector('#qawaidIn', { timeout: 120000 }); ok('split: the Atölye\'s index opens on the code alone; a tool says it is loading and opens when the shelf is in', !r.early && r.says && !r.miss && !p.errs.length, JSON.stringify(r) + p.errs.slice(0, 3).join(' | '));
  } finally { server.setRefuse(null); await c.close(); }
  await tableLabs(browser, server, base); await smallChecks(browser, server, base);
}
/* (v375-WEB) the tables are in, the stories are not: a tool opens on what it has. The pages are compared with those of a visitor who has everything. */
/* (v495-HIZ) THE SMALL TABLES FIRST (data/g0). With the grammar slice, the labs' tables and the stories refused a word's card and a lesson open; what the card cannot say yet is held behind its
   waiting line and no late name is read. Then the two table files are let in: the open card fills itself and is, letter for letter, the card a new tap draws. Last, on a free line, the order. */
async function smallChecks(browser, server, base) {
  const S = fs.readFileSync(path.join(SITE, 'reader.html'), 'utf8'), g0 = (S.match(/small:"(data\/g0-[0-9a-f]{10}\.bin)"/) || [])[1]; if (!g0) return ok('small: the build has the file of small tables', !/"data\/v1-/.test(S), 'no g0');
  const cut = h => h.replace(/(id="qwait374"[^>]*>)[^<]*</g, '$1<'), log = () => server.log.filter(x => /^data\/(g0|g1|v1|p\d+|b\d+)-/.test(x));
  server.setRefuse(rel => /^data\/(g1|v1|s1|[bp]\d+)-/.test(rel)); const { c, p } = await visitor(browser, base, false), at = f => p.evaluate(f);
  try { await p.waitForFunction(() => Late374.ran && !BODY341.small495(), null, { timeout: 90000 });
    await at(() => { const d = document.querySelector('.lib-card:not(.skel)'); d.click(); }); await p.waitForSelector('#story .sentence .word', { timeout: 60000 }); const seen = [];
    for (const i of [1, 4, 7]) { await p.locator('#story .sentence .word').nth(i).click(); await p.waitForFunction(() => /show/.test(sheet.className) && !sheetInner.querySelector('.qw374') && sheetInner.innerText.length > 40, null, { timeout: 15000 }).catch(() => {}); seen.push(await at(() => [!sheetInner.querySelector('.qw374'), Part493.held.size, !!document.getElementById('qwait374')])); await at(() => closeSheet()); }
    await p.locator('#story .sentence .word').nth(1).click(); await p.waitForSelector('#sheetInner .ws-tabs [data-tab="grammar"]', { timeout: 15000 }); await p.locator('#sheetInner .ws-tabs [data-tab="grammar"]').click(); await p.waitForTimeout(300);
    const a = await at(() => [[...Part493.held].join(), !!document.getElementById('qwait374'), Lab375.tables(), sheetInner.innerText.length, [...new Set(window.__lateMiss374)].join(), (window.__bodyMiss341 || []).length]);
    ok('small: on the small tables alone a word\'s card opens on its own story; the note\'s text is held behind the waiting line, and no late name and no other story is read', seen.every(x => x[0] && (!x[1] || x[2])) && /note:/.test(a[0]) && a[1] && !a[2] && !a[4] && !a[5] && !p.errs.length, JSON.stringify({ seen, a, errs: p.errs.slice(0, 3) }));
    server.setRefuse(rel => /^data\/(s1|[bp]\d+)-/.test(rel)); await at(() => BODY341.pump()); await p.waitForFunction(() => Lab375.tables(), null, { timeout: 60000 }); await p.waitForFunction(n => sheetInner.innerText.length > n + 40, a[3], { timeout: 15000 }).catch(() => {}); await p.waitForTimeout(400);
    const own = cut(await at(() => sheetInner.innerHTML)), y = await at(() => BODY341.ready()); await at(() => closeSheet()); await p.locator('#story .sentence .word').nth(1).click(); await p.waitForSelector('#sheetInner .ws-tabs [data-tab="grammar"]', { timeout: 15000 }); await p.locator('#sheetInner .ws-tabs [data-tab="grammar"]').click(); await p.waitForTimeout(300); const now = cut(await at(() => sheetInner.innerHTML));
    ok('small: … the tables come in, the stories do not: the open card fills itself, letter for letter as a new tap draws it', !y && own === now && own.length > 2000, JSON.stringify({ y, own: own.length, now: now.length }) + p.errs.slice(0, 2).join(' | '));
  } finally { await c.close(); }
  server.setRefuse(rel => /^data\/(g1|v1|s1|[bp]\d+)-/.test(rel)); const l = await visitor(browser, base, false); try { await l.p.waitForFunction(() => Late374.ran && !BODY341.small495(), null, { timeout: 90000 });
    const r = await l.p.evaluate(async () => { const Z = ms => new Promise(r => setTimeout(r, ms)), out = []; for (const u of LESSIDX491) for (const s of u.sittings) { Ders491.play(s.id, 'lesson'); for (let k = 0; k < 60 && !Ders491.G; k++) await Z(50); await Z(60); out.push([s.id, !!Ders491.G, sheetInner.innerText.length]); closeSheet(); await Z(30); } return [out, [...new Set(window.__lateMiss374)].join(), (window.__bodyMiss341 || []).length]; });
    ok(`small: every sitting of the lessons (${r[0].length}) opens on the small tables alone, and no late name is read`, r[0].length > 4 && r[0].every(x => x[1] && x[2] > 40) && !r[1] && !r[2] && !l.p.errs.length, JSON.stringify([r[0].filter(x => !x[1] || x[2] <= 40), r[1], r[2], l.p.errs.slice(0, 3)]));
  } finally { server.setRefuse(null); await l.c.close(); }
  server.log.length = 0; const f = await visitor(browser, base, false); try { await lateIn(f.p); const L = log(), i = x => L.findIndex(y => y.startsWith('data/' + x)); ok('small: the order on a free line: the small tables, the grammar slice, the labs\' tables, the stories; each file once', i('g0-') === 0 && i('g1-') === 1 && i('v1-') > 1 && L.length === new Set(L).size, L.slice(0, 6).join(' ')); } finally { await f.c.close(); }
}
async function tableLabs(browser, server, base) {
  const A = 'إِنَّ الْعِلْمَ نُورٌ', open = (p, t) => p.evaluate(t => { conjState.lab = t; openConjugator(); }, t), body = p => p.evaluate(() => document.getElementById('labBody').innerHTML), tag = p => p.evaluate(() => { Math.random = () => 0.5; });
  const FREE = ['adad', 'maqsud', 'nida', 'ilal', 'arud', 'khilaf', 'alfiyya', 'huruf', 'sila365', 'jana', 'qatr'];
  server.setRefuse(rel => /^data\/(s1|[bpo]\d+)-/.test(rel)); const { c, p } = await visitor(browser, base, false), full = await visitor(browser, base, false).catch(() => null);
  try {
    await p.waitForFunction(() => Late374.ran && Lab375.tables(), null, { timeout: 90000 }); await tag(p); const held = {};
    for (const t of FREE) { await open(p, t); await p.waitForTimeout(900); held[t] = await body(p); }
    await open(p, 'inna'); await p.waitForSelector('#innaIn', { timeout: 15000 }); await p.waitForTimeout(300);
    const i0 = await p.evaluate(() => document.getElementById('innaTally').textContent); await p.locator('#innaIn').fill(A); await p.waitForTimeout(900);
    const i1 = await p.evaluate(() => ({ wait: !!document.querySelector('#innaOut .qwl375'), says: (document.querySelector('#innaOut .qwl375') || {}).textContent }));
    await open(p, 'mizan'); await p.waitForTimeout(500); const m = await p.evaluate(() => ({ field: !!document.querySelector('#labBody input, #labBody textarea'), wait: !!document.querySelector('#mizanOut .qwl375') }));
    await open(p, 'sarf'); await p.waitForTimeout(500); const w = await p.evaluate(() => !!document.getElementById('qwait374') && !document.getElementById('qwait374').closest('[hidden]'));
    const miss = await p.evaluate(() => (window.__bodyMiss341 || []).length);
    ok('labs: before the stories the tools that read only tables answer, the others open and say that they wait, and no story is read', FREE.every(t => held[t].length > 400 && !/qwl375|id="qwait374"/.test(held[t])) && /^(Bu sayım|This count)/.test(i0) && i1.wait && i1.says && m.field && m.wait && w && !miss && !p.errs.length, JSON.stringify({ short: FREE.filter(t => held[t].length <= 400), i0, i1, m, w, miss, errs: p.errs.slice(0, 3) }));
    await open(p, 'inna'); await p.waitForTimeout(500); await p.locator('#innaIn').fill(A); await p.waitForTimeout(600); server.setRefuse(null); await p.evaluate(() => BODY341.pump());
    await p.waitForFunction(() => window.BODY341 && BODY341.ready() && !document.querySelector('.qwl375, .qwc375') && !/^…?$|^(Bu sayım|This count)/.test((document.getElementById('innaTally') || { textContent: '' }).textContent), null, { timeout: 180000 });
    const got = await p.evaluate(() => { const d = document.getElementById('innaOut').cloneNode(true), y = d.querySelector('#innaTally'), n = y.textContent; y.textContent = ''; return [d.innerHTML, n]; });
    const f = full || await visitor(browser, base, false); await f.p.reload({ waitUntil: 'commit' }); await lateIn(f.p); await tag(f.p); const diff = [];
    for (const t of FREE) { await open(f.p, t); await f.p.waitForTimeout(900); if (await body(f.p) !== held[t]) diff.push(t); }
    // KNOWN FAULT, in the page since before v486 (v489 mends it): inna, hadhf and wujuh write a count that is already known BEFORE they draw their page, so every drawing
    // after the first shows «…». The full shelf's count is therefore read at the first drawing, and the two answers are compared without the count's line.
    const shown = p => p.evaluate(() => { const d = document.getElementById('innaOut').cloneNode(true), y = d.querySelector('#innaTally'); if (y) y.textContent = ''; return d.innerHTML; });
    await open(f.p, 'inna'); await f.p.waitForFunction(() => !/^…?$|^(Bu sayım|This count)/.test((document.getElementById('innaTally') || { textContent: '' }).textContent), null, { timeout: 60000 });
    const count = await f.p.evaluate(() => document.getElementById('innaTally').textContent); await f.p.locator('#innaIn').fill(A); await f.p.waitForFunction(() => document.querySelector('#innaOut .shop-floor') && !document.querySelector('.qwl375'), null, { timeout: 60000 }); await f.p.waitForTimeout(900);
    const want = [await shown(f.p), count];
    ok('labs: the pages drawn before the stories, and the answer and the count that came after them, are those of a full shelf, byte for byte', !diff.length && got[0] === want[0] && got[1] === want[1], JSON.stringify({ diff, tally: [got[1], want[1]], same: got[0] === want[0] }));
    await f.c.close();
  } finally { server.setRefuse(null); await c.close(); }
}
/* (v491-FST) WHAT A DOOR ASKS FOR, counted and not timed (a machine's load changes milliseconds, never these): with the packs of the stories, their base and
   the labs' tables refused, a new reader's tap on Games opens the hub and a game asks its first question out of a few small files, at most 5 % of the
   packs' weight; the deck, the progress page and the search field ask for nothing at all. A door that waits for the last story again turns this red. */
async function firstChecks(browser, server, base) {
  const size = f => fs.statSync(path.join(SITE, 'data', f)).size, D = fs.readdirSync(path.join(SITE, 'data')).filter(f => /\.bin$/.test(f)), whole = D.filter(f => /^(s1|p\d+)-/.test(f)).reduce((a, f) => a + size(f), 0);
  server.setRefuse(rel => /^data\/(s1|v1|p\d+)-/.test(rel)); const { c, p } = await visitor(browser, base, false);
  try {
    await p.waitForFunction(() => Late374.ran && !BODY341.g350, null, { timeout: 90000 }); await p.waitForTimeout(500); const asked = () => [...new Set(server.log.filter(x => /^data\/o\d+-/.test(x)))], before = asked().length;
    const show = () => p.waitForFunction(() => sheet.classList.contains('show') && sheetInner.innerText.length > 40, null, { timeout: 15000 }).then(() => true, () => false), doors = {};
    for (const [n, f] of [['deck', 'openDeck()'], ['progress', 'openStats()'], ['search', "openSearch('')"]]) { await p.evaluate(f => { closeSheet(); sheetInner.innerHTML = ''; (0, eval)(f); }, f); doors[n] = await show(); } const none = asked().length - before;
    await p.evaluate(() => { closeSheet(); Yol491.put('tab', 'games'); }); await p.waitForTimeout(400); await p.locator('#navGames:visible, #gamesOpen:visible, #tabbar [data-nav=games]:visible').first().click(); const hub = await p.waitForSelector('#gCase', { timeout: 30000 }).then(() => true, () => false);
    const q = {}; if (hub) for (const g of ['gCase', 'gHarakat', 'gMatch', 'gSarf']) { await p.evaluate(g => { openGames(); document.getElementById(g).click(); }, g); q[g] = await p.waitForFunction(() => document.getElementById('gBack') && sheetInner.querySelectorAll('.opts button, .match-grid button').length > 1, null, { timeout: 8000 }).then(() => true, () => false); }
    const few = asked().slice(before), kb = few.reduce((a, f) => a + size(path.basename(f)), 0), miss = await p.evaluate(() => (window.__bodyMiss341 || []).slice(0, 4));
    ok(`first: with every pack refused the deck, the progress page and the search field open and ask for no story; Games opens and four games ask on ${few.length} small files, ${(100 * kb / whole).toFixed(1)} % of the packs' weight (≤ 5 %)`, Object.values(doors).every(Boolean) && !none && hub && Object.values(q).every(Boolean) && few.length <= 12 && kb <= whole * .05 && !miss.length && !p.errs.length, JSON.stringify({ doors, none, hub, q, few: few.length, kb: Math.round(kb / 1024), miss, errs: p.errs.slice(0, 3) }));
    await p.evaluate(() => { openGames(); document.getElementById('gTartib').click(); }); const wait = await p.evaluate(() => document.getElementById('gTartib') && document.getElementById('gTartib').getAttribute('aria-busy') === 'true'); server.setRefuse(null); await p.evaluate(() => BODY341.pump());
    const began = await p.waitForFunction(() => BODY341.ready() && !document.querySelector('.game-pick') && document.getElementById('gBack'), null, { timeout: 180000 }).then(() => true, () => false);
    ok('first: a game that asks the whole shelf says so on its card and starts by itself when the last story is in', wait && began && !p.errs.length, JSON.stringify({ wait, began, errs: p.errs.slice(0, 3) }));
  } finally { server.setRefuse(null); await c.close(); }
}
/* (v491) A DEVICE THAT HAS BEEN USED FOR WEEKS (tools/used_device.json: words, notes, questions and verbs in the deck, all due; stories read, half read; the day's
   books), the late code and the grammar tables held back: the reader opens on the core alone, keeps every card, reads no late name and throws nothing. From v374
   to v490 two due cards were enough for an empty page: the deck's order asked a name of the late code, and every check here had a new or nearly new device. */
async function wornChecks(browser, server, base, late) {
  const store = JSON.parse(fs.readFileSync(path.join(__dirname, 'used_device.json'), 'utf8')), n = JSON.parse(store['qissa-deck']).length, ids = Object.keys(JSON.parse(store['qissa-progress'])), bad = [];
  server.setRefuse(rel => late.includes(rel) || late.some(f => f.replace(".b.", ".") === rel) || /^data\/g[01]-/.test(rel));
  try { for (const [name, more] of [['as it is', {}], ['list, English', { 'qissa-libview': 'list', 'qissa-lang': 'en' }], ['every aid on, medium', { 'qissa-mode': 'medium', 'qissa-roles': '1', 'qissa-taqdir': '1', 'qissa-deep': '1', 'qissa-libsort': 'level' }]]) {
    const { c, p } = await visitor(browser, base, false, null, { ...store, ...more });
    try {
      await p.waitForSelector('.lib-card:not(.skel)', { timeout: 30000 }).catch(() => bad.push(name + ': no card on the shelf')); await p.waitForTimeout(800);
      const seen = async at => { const m = await p.evaluate(() => [...new Set((window.__lateMiss374 || []).splice(0))]), e = p.errs.splice(0); if (m.length || e.length) bad.push(name + ', ' + at + ': ' + m.join(' ') + ' ' + e.slice(0, 2).join(' | ')); }; await seen('the door');
      const kept = await p.evaluate(() => [state.deck.length, JSON.parse(localStorage.getItem('qissa-deck')).length, Late374.ran]); if (kept[0] !== n || kept[1] !== n || kept[2]) bad.push(name + ': cards ' + JSON.stringify(kept) + ' of ' + n);
      for (const id of ids) { const e = await p.evaluate(async id => { const Z = ms => new Promise(r => setTimeout(r, ms)), s = STORIES.find(x => x.id === id); if (!s) return ''; try { openStory(s); for (let j = 0; j < 100 && !document.querySelector('#story .word'); j++) await Z(50); const c = document.querySelectorAll('.ch-nav .ch-pill'); if (c.length) { c[c.length - 1].click(); await Z(80); } window.scrollTo(0, document.body.scrollHeight); await Z(80); const w = document.querySelectorAll('#story .word')[1]; if (!w) return 'no word'; w.click(); await Z(120); closeSheet(); } catch (x) { return x.message; } return ''; }, id); if (e) bad.push(name + ', ' + id + ': ' + e); await seen(id); if (bad.length > 5) break; }
      await p.evaluate(() => document.getElementById('backLib').click()); await p.waitForTimeout(300); await seen('back');
    } finally { await c.close(); } }
    ok(`worn: a device used for weeks (${n} cards due, ${ids.length} stories begun or read) opens on the core alone in three settings; its stories, their last chapters and a word in each open; no card is lost`, !bad.length, bad.slice(0, 6).join(' || '));
  } finally { server.setRefuse(null); }
}
/* (v492-HIZ) THE FIRST LATE FILE IS ENOUGH FOR THE FIVE PLACES, with the other two refused: Lessons, Games, Atölye, the deck and the progress page open, on a new device and on a
   used one, and no late name is read. Then: a late file that arrives but does not run says so, with a button; a story and a word's short card go on. */
async function hubChecks(browser, server, base, late) {
  for (const w of [390, 1440]) { const c = await browser.newContext({ viewport: { width: w, height: w === 390 ? 844 : 900 }, serviceWorkers: 'block', locale: 'tr-TR' }), p = await c.newPage(); try {   // what stands does not jump (v491: 0.27 and 0.99)
      await c.addInitScript(() => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} window.__cls = []; new PerformanceObserver(l => l.getEntries().forEach(e => { if (!e.hadRecentInput) __cls.push([+e.value.toFixed(3), ...e.sources.slice(0, 3).map(s => s.node && (s.node.id || s.node.className || s.node.nodeName))]); })).observe({ type: 'layout-shift', buffered: true }); });
      const s = await c.newCDPSession(p); await s.send('Network.enable'); await s.send('Network.emulateNetworkConditions', { offline: false, latency: 60, downloadThroughput: 1000000, uploadThroughput: 1000000 });
      await p.goto(base + 'reader.html', { waitUntil: 'commit' }); await p.waitForSelector('.lib-card:not(.skel)', { timeout: 60000 }); await p.waitForTimeout(3000); const r = await p.evaluate(() => __cls), sum = r.reduce((a, x) => a + x[0], 0); ok(`hub: from the first paint to three seconds after the shelf the page at ${w} px moves by ${sum.toFixed(3)} (< 0.1)`, sum < .1, JSON.stringify(r.slice(0, 5)));
    } finally { await c.close(); } }
  const off = f => f.replace('.b.', '.'), rest = late.slice(1).map(off), used = JSON.parse(fs.readFileSync(path.join(__dirname, 'used_device.json'), 'utf8')), bad = [];
  /* the packs are held back in BOTH passes: a story that arrives in one and not in the other puts his sentences on the progress page there only, and the two were never the same page */
  const packs492 = /^data\/(g[01]|v1|s1|[bp]\d+)-/;
  /* (v493-EMS) and the stories fetched alone (o…), which the games ask for by lot: the progress page is therefore looked at on a visit of its own, with those held back too. Before, it stood after
     the games and the deck, and one run in some showed his sentences in one pass and not in the other (278 / 299) */
  const visits493 = [['games', 'atolye', 'deck'], ['progress']], hold493 = D => rel => packs492.test(rel) || (D[0] === 'progress' && /^data\/o\d+-/.test(rel));
  /* how a page stands: every element's place, face, size and colour, and its words — the same with one late file as with all three (the first photographs showed Atölye without its style sheet) */
  const look = p => p.evaluate(async () => { document.getAnimations().forEach(a => { try { a.finish(); } catch (e) {} }); await new Promise(r => setTimeout(r, 300)); return [...document.querySelectorAll('#sheetInner *')].filter(e => e.offsetWidth && !e.closest('svg')).map(e => { const c = getComputedStyle(e), r = e.getBoundingClientRect(); return [e.tagName, String(e.className).slice(0, 30), r.width | 0, r.height | 0, c.display, c.fontFamily.slice(0, 12), c.fontSize, c.fontWeight, c.color, e.children.length ? '' : e.textContent.slice(0, 40)].join('·'); }); }), seen = {};
  try { for (const [name, more] of [['new', null], ['used', used]]) for (const D of visits493) { const held = hold493(D); server.setRefuse(rel => rest.includes(off(rel)) || held(rel)); const { c, p } = await visitor(browser, base, false, null, more);
      try { await p.waitForFunction(() => Late374.at === 1, null, { timeout: 60000 }).catch(() => bad.push(name + ': the first file did not run by itself'));
        for (const d of D) { await p.click(`#tabbar [data-nav="${d}"]`); await p.waitForFunction(() => /show/.test(document.getElementById('sheet').className) && document.getElementById('sheetInner').innerText.length > 100, null, { timeout: 15000 }).catch(() => bad.push(name + ', ' + d + ': no page')); await p.waitForTimeout(400); seen[name + ' ' + d] = await look(p);
          if (d === 'games') { const g = p.locator('.dr-tabs [data-dt=games]'); if (await g.count()) await g.click({ timeout: 5000 }).catch(() => bad.push(name + ': no Games tab')); await p.waitForSelector('#gCase', { timeout: 30000 }).catch(() => bad.push(name + ': no games')); } }
        const m = await p.evaluate(() => [Late374.ran, [...new Set(window.__lateMiss374)].join(' '), (window.__bodyMiss341 || []).length]); if (m[0] || m[1] || m[2] || p.errs.length) bad.push(name + ': ' + JSON.stringify(m) + p.errs.slice(0, 2).join(' | '));
      } finally { await c.close(); } }
    ok('hub: with the second and third late files refused Lessons, Games, Atölye, the deck and the progress page open, new device and used, and no late name is read', !bad.length, bad.slice(0, 5).join(' || '));
  } finally { server.setRefuse(null); }
  { const diff = []; for (const [name, more] of [['new', null], ['used', used]]) for (const D of visits493) { server.setRefuse(hold493(D)); const { c, p } = await visitor(browser, base, false, null, more); try { await p.waitForFunction(() => Late374.ran, null, { timeout: 60000 });
        for (const d of D) { await p.click(`#tabbar [data-nav="${d}"]`); await p.waitForFunction(() => /show/.test(document.getElementById('sheet').className) && document.getElementById('sheetInner').innerText.length > 100, null, { timeout: 15000 }).catch(() => {}); await p.waitForTimeout(400); const a = await look(p), b = seen[name + ' ' + d] || [], i = a.findIndex((x, j) => x !== b[j]); if (!a.length || i >= 0 || a.length !== b.length) diff.push(name + ', ' + d + ' (' + b.length + ' / ' + a.length + '): ' + b[i] + ' for ' + a[i]); if (d === 'games') { const g = p.locator('.dr-tabs [data-dt=games]'); if (await g.count()) await g.click(); await p.waitForTimeout(500); } }
      } finally { server.setRefuse(null); await c.close(); } }
    ok('hub: … and each of these pages stands on the first late file as it stands on all three, element for element (place, face, size, colour, words)', !diff.length, diff.slice(0, 4).join(' || ')); }
  server.setMangle(rel => off(rel) === rest[0] ? 'page' : null); const { c, p } = await visitor(browser, base, false);
  try { await p.evaluate(() => { const b = document.createElement('button'); b.id = 'probe492'; document.body.appendChild(b); }); await p.locator('.lib-card:not(.skel)').first().click(); await p.waitForSelector('#story .word', { timeout: 60000 });
    await p.locator('#refOpen').evaluate(b => b.click());   /* (v495-HIZ) the search field needs the first file alone now */  await p.waitForFunction(() => { const w = document.getElementById('wait374'), b = w && w.querySelector('button'); return w && w.classList.contains('show') && w.classList.contains('bad') && b && !b.hidden && Late374.dead; }, null, { timeout: 60000 });
    const says = await p.evaluate(() => document.getElementById('wait374').innerText), asked = server.log.filter(x => off(x) === rest[0]).length; await p.waitForTimeout(1500); const again = server.log.filter(x => off(x) === rest[0]).length;
    await p.locator('#story .word').nth(1).click(); await p.waitForSelector('#sheetInner .qw374 .w-g1', { timeout: 15000 }); const other = p.errs.filter(e => !/SyntaxError/.test(e));
    ok('hub: a late file that arrives and does not run is asked for a second time and no more; the pill says so with a button; the story and a word\'s short card go on', /açılamadı|could not start/.test(says) && again === asked && !other.length, JSON.stringify({ says, asked, again }) + other.slice(0, 2).join(' | '));
  } finally { server.setMangle(null); await c.close(); }
  { const { c, p, } = await visitor(browser, base, false, null, null); try {   // the pill, on a slow line: bytes, forwards only
      const s = await c.newCDPSession(p); await s.send('Network.enable'); await s.send('Network.emulateNetworkConditions', { offline: false, latency: 100, downloadThroughput: 250000, uploadThroughput: 250000 }); await p.reload({ waitUntil: 'commit' }); await p.waitForSelector('.lib-card:not(.skel)', { timeout: 60000 });
      await p.evaluate(() => { window.__pc = []; const f = () => { const t = document.getElementById('wait374'), m = t && t.classList.contains('show') && /(\d+)/.exec(t.innerText); if (m && +m[1] !== __pc[__pc.length - 1]) __pc.push(+m[1]); requestAnimationFrame(f); }; f(); document.getElementById('refOpen').click(); });
      await p.waitForFunction(() => /show/.test(document.getElementById('sheet').className), null, { timeout: 90000 }); const pc = await p.evaluate(() => __pc);
      ok('hub: the pill counts bytes and only forwards', pc.length > 5 && pc.every((x, i) => !i || x >= pc[i - 1]), pc.join()); } finally { await c.close(); } }
}
async function splitChecks(browser, server, base, late) {
  const gz = f => zl.gzipSync(Buffer.from(rdf(path.join(SITE, f))), { level: 6 }).length / 1024, html = fs.readFileSync(path.join(SITE, 'reader.html'), 'utf8');
  const core = html.match(/<script src="(app-[0-9a-f]{10}(?:\.b)?\.js)"/)[1], slice = fs.readdirSync(path.join(SITE, 'data')).find(f => /^d1-/.test(f) && isB(f) === STORED), a = gz(core), b = a + gz('reader.html') + gz('data/' + slice);
  ok(`split: the core code is ${a.toFixed(0)} KB (≤ ${CORE_KB}), all before the first card ${b.toFixed(0)} KB (≤ ${DOOR_KB})`, a <= CORE_KB && b <= DOOR_KB, 'measure the list again: node tools/split_measure.js');
  server.setRefuse(rel => late.includes(rel) || late.some(f => f.replace(".b.", ".") === rel) || /^data\/g[01]-/.test(rel));
  const { c, p } = await visitor(browser, base, true);
  try {
    // every control the core keeps for itself answers without the late code
    const own = ['#uiLangSeg [data-ui=en]', '#uiLangSeg [data-ui=tr]', 'button[data-lvf]', 'button[data-all368]', '#lb368'];
    for (const s of own) if (await p.locator(s).first().isVisible().catch(() => false)) { await p.locator(s).first().click(); await p.waitForTimeout(150); }
    await p.reload({ waitUntil: 'commit' }); await p.waitForSelector('.lib-card:not(.skel)');
    await p.locator('.lib-card:not(.skel)').first().click();   // a tap, with its pointerdown: a name of the late code read on the way stops the story here (v377-ART's Fx376), so the name is said and not «timeout»
    await p.waitForSelector('#story .word', { timeout: 60000 }).catch(async () => { throw new Error('a story does not open without the late code: ' + JSON.stringify(await p.evaluate(() => ({ late: [...new Set(window.__lateMiss374)] }))) + ' ' + p.errs.slice(0, 2).join(' | ')); });
    for (const s of ['#modeSeg [data-mode=medium]', '#modeSeg [data-mode=hard]', '#modeSeg [data-mode=easy]', '.ch-pill']) { await p.locator(s).first().click(); await p.waitForTimeout(200); }
    await p.locator('#story .word').nth(1).click(); await p.waitForSelector('#sheetInner .qw374 .w-g1');
    const q = await p.evaluate(() => ({ miss: [...new Set(window.__lateMiss374)], ran: Late374.ran, gloss: document.querySelector('#sheetInner .w-g1').textContent, line: document.getElementById('qwait374').textContent }));
    ok('split: with the late code refused the door, a story, its reading modes and a word\'s first sheet work on the core alone', !q.ran && !q.miss.length && q.gloss && q.line && !p.errs.length, JSON.stringify(q) + p.errs.slice(0, 3).join(' | '));
    await p.locator('#sheetClose').click(); await p.waitForTimeout(400);
    // (v380-WEB) the late code still refused: back to the shelf, then one story of every shape its header, its words or its end can have (the six levels, every family of three or more, free and premium, the course, the fiqh chapters with a map), a word tapped in each, one of them read to its end
    const walk = await p.evaluate(async () => { const Z = ms => new Promise(r => setTimeout(r, ms)), bad = [], seen = new Set(), pick = [], fam = s => s.id.split('-')[0], many = f => STORIES.filter(x => fam(x) === f).length > 2 && f !== 'al' ? f : '', K = s => [s.level, many(fam(s)), s.access, 'course351' in s, typeof MASALA_IDS378 !== 'undefined' && MASALA_IDS378.has(s.id)].map((x, i) => i + ':' + x);
      const hits = () => window.__lateMiss374.splice(0); hits(); for (const s of STORIES) { const k = K(s).filter(x => !seen.has(x)); if (k.length) { k.forEach(x => seen.add(x)); pick.push(s); } }
      for (const [i, s] of pick.entries()) { const go = async (n, f) => { try { await f(); } catch (e) { bad.push(s.id + ', ' + n + ': ' + e.message); } const h = hits(); if (h.length) bad.push(s.id + ', ' + n + ': ' + [...new Set(h)].join(' ')); };
        await go('open', async () => { openStory(s); for (let j = 0; j < 100 && !document.querySelector('#story .word'); j++) await Z(100); if (!document.querySelector('#story .word')) throw new Error('no word on the page'); window.scrollTo(0, 1500); await Z(120); window.scrollTo(0, document.body.scrollHeight); await Z(120); });
        await go('word', async () => { document.querySelectorAll('#story .word')[1].click(); await Z(250); if (!document.querySelector('#sheetInner .w-g1')) throw new Error('no meaning on the sheet'); closeSheet(); await Z(60); });
        await go('back', async () => { if (i === 0) { const P = state.progress[s.id] = state.progress[s.id] || {}; for (const c of s.chapters) for (const x of c.sentences) P[progKey(x, c)] = 1; } document.getElementById('backLib').click(); for (let j = 0; j < 50 && !document.querySelector('.lib-card:not(.skel)'); j++) await Z(60); if (!document.querySelector('.lib-card:not(.skel)')) throw new Error('no shelf'); await Z(120); }); }
      return { n: pick.length, bad }; });
    ok(`split: … and so do ${walk.n} stories of different shapes, each opened, read, a word tapped, and back to the shelf`, walk.n > 5 && !walk.bad.length && !p.errs.length, walk.bad.slice(0, 6).join(' | ') + ' ' + p.errs.slice(0, 3).join(' | '));
    await p.locator('#tabbar [data-nav=atolye], #navAtolye').first().click();
    await p.waitForFunction(() => { const w = document.getElementById('wait374'); return w && w.classList.contains('show') && w.classList.contains('bad') && !w.querySelector('button').hidden; }, null, { timeout: 60000 });
    const sheet = await p.evaluate(() => /show/.test(document.getElementById('sheet').className)); ok('split: a tap that needs the late code is held, the pill says so and offers a retry', !sheet, 'a sheet opened without its code');
    server.setRefuse(null); await p.waitForTimeout(500); if (await p.locator('#wait374 button').isVisible()) await p.locator('#wait374 button').click({ timeout: 5000 }).catch(() => {});
    await p.waitForFunction(() => Late374.ran && /show/.test(document.getElementById('sheet').className) && document.querySelector('#sheetInner input'), null, { timeout: 120000 });
    ok('split: after the retry the late code is in and the held tap opens its page', true);
    await lateIn(p); await p.waitForFunction(() => !document.getElementById('wait374').classList.contains('show'));
    ok('split: no trap is left on the page once everything is in', await p.evaluate(() => { const d = Object.getOwnPropertyDescriptors(window); return !Object.keys(d).some(k => d[k].get && /__lateMiss374|M\.push|\.push\(/.test(String(d[k].get))); }));
    // one complete visit, straight to the reader: offline
    await p.waitForFunction(() => window.__kept374, null, { timeout: 120000 }); await c.setOffline(true); p.errs.length = 0;
    await p.goto(base + 'reader.html', { waitUntil: 'load' }); await p.waitForSelector('.lib-card:not(.skel)'); await p.locator('.lib-card:not(.skel)').nth(1).click(); await p.waitForSelector('#story .word');
    await lateIn(p); await fullWord(p); await p.evaluate(() => closeSheet()); await p.waitForTimeout(400);
    await p.evaluate(() => { conjState.lab = 'qawaid'; openConjugator(); }); await p.waitForSelector('#qawaidIn', { timeout: 60000 });
    ok('split: after one complete visit straight to the reader a story, a word\'s full sheet and a lab open offline', !p.errs.length, p.errs.slice(0, 3).join(' | '));
    const v = await p.evaluate(() => window.__csp372); ok('split: nothing blocked by the policy', !v.length, v.slice(0, 3).join(' | '));
  } finally { server.setRefuse(null); await c.close(); }
}
// ---- (v375-WEB) the packed stories (data/*.bin: tools/pack_bodies.js, Pack375)
PACKED = /^data\/[a-z]\d+-[0-9a-f]{10}\.bin$/;
let SHELF = null;   // every story of the repository reader: its keys in the hosted order and the hash of its JSON
function shelfHashes(){ if (SHELF) return SHELF; const src = fs.readFileSync(path.join(__dirname, '../prototype/reader.html'), 'utf8'), a = src.indexOf('const STORIES = ', src.indexOf('// __DATA_START__')) + 16, t = src.slice(a, src.indexOf('\nconst GRAMMAR', a)).trim().replace(/;$/, ''), late = ['chapters', 'morph', 'glossary', 'course351', 'about'];
  const all = t.startsWith('JSON.parse(') ? JSON.parse(JSON.parse(t.slice(11, -1))) : JSON.parse(t); SHELF = {};
  for (const s of all) { const o = {}; for (const k in s) if (!late.includes(k)) o[k] = s[k]; for (const k of late) if (k in s) o[k] = (k === 'chapters' || k === 'morph') && typeof s[k] === 'string' ? JSON.parse(s[k]) : s[k]; SHELF[s.id] = [Object.keys(o), crypto.createHash('sha256').update(JSON.stringify(o), 'utf8').digest('hex')]; } return SHELF; }
const shelfEqual = p => p.evaluate(async want => { const bad = []; for (const st of STORIES) { const w = want[st.id]; if (!w) { bad.push('+' + st.id); continue; } const o = {}, own = Object.keys(st).filter(k => w[0].includes(k)); for (const k of own) o[k] = st[k]; if (own.join() !== w[0].join()) { bad.push(st.id + ' keys'); continue; }
    const h = [...new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(JSON.stringify(o))))].map(x => x.toString(16).padStart(2, '0')).join(''); if (h !== w[1]) bad.push(st.id); } return { n: STORIES.length, bad }; }, shelfHashes());
// the covers below the first screen (Cov375, data/c1-….bin): the first screen's are in the code; the others change a colour into a picture and move nothing
async function coverChecks(browser, server, base) {
  const f = fs.readdirSync(path.join(SITE, 'data')).find(x => /^c1-/.test(x) && isB(x) === STORED); if (!f) return console.log('  (covers: this bundle has them all in its code)'); const C = x => /^data\/c1-/.test(x);
  const look = p => p.evaluate(() => [...document.querySelectorAll('#story .lib-card:not(.ph368) > .cover, #story .cc-art')].map(e => { const r = e.getBoundingClientRect(), q = getComputedStyle(e), row = e.closest('.row368'), i = row ? [...row.querySelectorAll('.lib-card')].indexOf(e.parentElement) : -1;
    return { id: (e.parentElement.dataset.storyId || 'hero'), i, lv: +(e.closest('.lv368') || { dataset: {} }).dataset.lv || 0, pic: q.backgroundImage !== 'none', bg: q.backgroundColor, box: [r.left, r.top + scrollY, r.width, r.height].map(x => Math.round(x * 10) / 10).join(), seen: r.top < innerHeight && r.bottom > 0 && r.left < innerWidth && r.right > 0 }; }));
  for (const [who, w, store] of [['a new visitor', 390, {}], ['a visitor of level 4 with a story in hand', 390, { 'qissa-mylevel': '4', 'qissa-lastread': 'ashab-al-kahf', 'qissa-progress': '{"ashab-al-kahf":{"1:s1":1}}' }], ['a wide screen', 1280, {}]]) {
    server.setRefuse(C); const c = await browser.newContext({ viewport: { width: w, height: 844 }, serviceWorkers: 'block' }); await c.addInitScript(o => { try { for (const k in o) localStorage.setItem(k, o[k]); } catch (e) {} }, { 'qissa-welcomed': '1', ...store }); const p = await c.newPage(), errs = []; p.on('pageerror', e => errs.push(String(e).slice(0, 200)));
    try { await p.goto(base + 'reader.html', { waitUntil: 'commit' }); await p.waitForSelector('.lib-card:not(.skel)'); await p.waitForTimeout(400); const a = await look(p); server.setRefuse(null); await p.evaluate(() => { Cov375.busy = false; Cov375.get(); }); await p.waitForFunction(() => window.__cov375, null, { timeout: 60000 });
      const b = new Map((await look(p)).map(x => [x.id + x.lv, x])), row = a.filter(x => x.i >= 0 && x.i < 4 && w < 860), bare = a.filter(x => !x.pic), empty = bare.filter(x => /rgba\(0, 0, 0, 0\)|transparent/.test(x.bg)), moved = a.filter(x => !b.has(x.id + x.lv) || b.get(x.id + x.lv).box !== x.box), still = [...b.values()].filter(x => !x.pic);
      ok(`covers: ${who}: without their file every level's first four cards have their pictures (${row.length}), the others (${bare.length} of ${a.length}, ${bare.filter(x => x.seen).length} of them in view) the tile's colour; with it all have, and no card moves`,
        row.every(x => x.pic) && !empty.length && !moved.length && !still.length && !errs.length, JSON.stringify({ row: row.filter(x => !x.pic).map(x => x.id), empty: empty.slice(0, 3), moved: moved.slice(0, 2), still: still.slice(0, 3).map(x => x.id), errs }));
    } catch (e) { ok(`covers: ${who}`, false, String(e).slice(0, 300)); } finally { server.setRefuse(null); await c.close(); } }
  // no cache yet, a story in hand whose picture is not in the code: the file is asked for while the skeleton is up, before the first card's data is used
  for (const [who, store, want] of [['a new visitor', {}, false], ['a reader whose last story has its picture in the file', null, true], ['a reader who chose the newest first', { 'qissa-libsort': 'new' }, true]]) { const c = await browser.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' }); let st = store;
    if (!st) { const q = await visitor(browser, base, false); st = { 'qissa-lastread': await q.p.evaluate(() => { const had = new Set([...document.querySelectorAll('#story .cover')].map(e => (e.className.match(/ m-(\S+)/) || [])[1])); return STORIES.find(s => { const m = (COVERS369.st[s.id] || '').split(' ')[0]; return m && !had.has(m); }).id; }) }; await q.c.close(); }
    await c.addInitScript(o => { try { for (const k in o) localStorage.setItem(k, o[k]); } catch (e) {} const seen = window.__cov = {}; new PerformanceObserver(l => l.getEntries().forEach(e => { if (/\/data\/c1-/.test(e.name)) seen.at = e.startTime; })).observe({ type: 'resource', buffered: true }); }, { 'qissa-welcomed': '1', ...st }); const p = await c.newPage();
    try { await p.goto(base + 'reader.html', { waitUntil: 'commit' }); await p.waitForFunction(() => window.__cov375 && window.__cov.at && window.__qissaBootedAt, null, { timeout: 60000 }); const r = await p.evaluate(() => [Math.round(__cov.at), Math.round(__qissaBootedAt)]); ok(`covers: ${who}: asked for at ${r[0]} ms, the first card's data in use at ${r[1]} ms`, (r[0] < r[1]) === want, r.join());
    } catch (e) { ok(`covers: ${who}`, false, String(e).slice(0, 300)); } finally { await c.close(); } }
  // 360 px on a slow line (1.4 Mbit/s, 560 ms), the reader already two rows down when the file arrives: no card shifts, and no picture that was there goes away for a frame
  { const c = await browser.newContext({ viewport: { width: 360, height: 780 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true, serviceWorkers: 'block' }); await c.addInitScript(() => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} });
    const p = await c.newPage(), errs = []; p.on('pageerror', e => errs.push(String(e).slice(0, 200))); try { const d = await c.newCDPSession(p); await d.send('Network.emulateNetworkConditions', { offline: false, latency: 560, downloadThroughput: 1474 * 128, uploadThroughput: 700 * 128 }); await p.goto(base + 'reader.html', { waitUntil: 'commit' }); await p.waitForSelector('.lib-card:not(.skel)', { timeout: 120000 });
      const early = await p.evaluate(() => { scrollTo(0, 700); document.querySelectorAll('#story .row368').forEach(e => { e.scrollLeft = (getComputedStyle(e).direction === 'rtl' ? -1 : 1) * 260; }); const w = window.__w = { late: !window.__cov375, bare: 0, lost: [], moved: [], shift: [], n: 0, end: 0 }, seen = new Map(), at = new Map();
        return new Promise(res => setTimeout(() => { new PerformanceObserver(l => l.getEntries().forEach(e => w.shift.push([Math.round(e.startTime), +e.value.toFixed(4), (e.sources || []).map(x => x.node && x.node.className).join('|').slice(0, 120)]))).observe({ type: 'layout-shift' });
          const f = () => { w.n++; for (const e of document.querySelectorAll('#story .lib-card:not(.ph368) > .cover')) { const k = e.parentElement.dataset.storyId + '/' + ((e.closest('.lv368') || { dataset: {} }).dataset.lv || ''), q = getComputedStyle(e).backgroundImage !== 'none', b = [e.offsetLeft, e.offsetTop, e.offsetWidth, e.offsetHeight].join(); if (!q) w.bare++; if (seen.get(k) && !q) w.lost.push(k); if (at.has(k) && at.get(k) !== b) w.moved.push(k); seen.set(k, q); at.set(k, b); } if (window.__cov375 && !w.end) w.end = performance.now() + 1500; if (!w.end || performance.now() < w.end) requestAnimationFrame(f); else w.done = 1; }; f(); res(!window.__cov375); }, 400)); });
      await p.waitForFunction(() => window.__w.done, null, { timeout: 120000 }); const w = await p.evaluate(() => { const at = window.__cov375; return { ...__w, shift: __w.shift.filter(x => Math.abs(x[0] - at) < 1200) }; });
      ok(`covers: 360 px, a slow line: the file arrives ${early ? 'after' : 'BEFORE'} the reader has scrolled; over ${w.n} frames no card moves, no layout shift, no picture is lost for a frame`, early && w.bare > 0 && !w.lost.length && !w.moved.length && !w.shift.length && !errs.length, JSON.stringify({ early, bare: w.bare, lost: w.lost.slice(0, 3), moved: w.moved.slice(0, 3), shift: w.shift.slice(0, 4), errs }));
    } catch (e) { ok('covers: 360 px, a slow line', false, String(e).slice(0, 300)); } finally { await c.close(); } }
  // refused for a whole visit: the ground colour, nothing said to the reader; asked for again on the next visit, which has them all
  { server.setRefuse(C); const { c, p } = await visitor(browser, base, true); try { await lateIn(p); await p.waitForTimeout(1500); const a = await look(p), says = await p.evaluate(() => [...document.querySelectorAll('#wait374, #toast, .toast, [role="alert"], [role="status"]')].filter(e => { const r = e.getBoundingClientRect(), q = getComputedStyle(e); return r.width && r.height && q.visibility !== 'hidden' && +q.opacity > 0.01 && e.textContent.trim(); }).map(e => e.textContent.trim().slice(0, 80)));
      const bare = a.filter(x => !x.pic); ok(`covers: the file refused for a whole visit: ${bare.length} cards keep the tile's colour, the reader is told nothing, no page error`, bare.length > 0 && !bare.some(x => /rgba\(0, 0, 0, 0\)|transparent/.test(x.bg)) && !says.length && !p.errs.length, JSON.stringify({ n: bare.length, says, errs: p.errs }));
      server.setRefuse(null); server.log.length = 0; await p.goto(base + 'reader.html', { waitUntil: 'load' }); await p.waitForFunction(() => window.__cov375, null, { timeout: 60000 }); await p.waitForTimeout(300); const b = await look(p); ok('covers: the next visit asks for it again and every card has its picture', server.log.some(C) && b.every(x => x.pic) && !p.errs.length, JSON.stringify({ asked: server.log.filter(C), bare: b.filter(x => !x.pic).slice(0, 3).map(x => x.id) }));
    } catch (e) { ok('covers: the file refused for a whole visit', false, String(e).slice(0, 300)); } finally { server.setRefuse(null); await c.close(); } }
  // kept offline: the next opening takes them from the cache while the skeleton is up
  const { c, p } = await visitor(browser, base, true); try { await lateIn(p); await p.waitForFunction(() => window.__kept374, null, { timeout: 120000 }); server.log.length = 0; await p.goto(base + 'reader.html', { waitUntil: 'load' }); await p.waitForFunction(() => window.__cov375 && window.__qissaBootedAt, null, { timeout: 60000 });
    const r = await p.evaluate(() => [Math.round(__cov375), Math.round(__qissaBootedAt)]); ok(`covers: the second opening takes them from the offline cache (${r[0]} ms; the stories' core ${r[1]} ms)`, !server.log.some(C), server.log.filter(C).join());
  } catch (e) { ok('covers: the second opening', false, String(e).slice(0, 300)); } finally { await c.close(); }
}
async function packChecks(browser, server, base) {
  const bins = fs.readdirSync(path.join(SITE, 'data')).filter(f => /\.bin$/.test(f) && (/^o/.test(f) || isB(f) === STORED)), pk = n => 'data/' + bins.find(f => f.startsWith(n + '-')), size = f => fs.statSync(path.join(SITE, f)).size;
  const said = +(fs.readFileSync(path.join(SITE, 'index.html'), 'utf8').match(/\(~(\d+) MB\)/) || [])[1], real = JSON.parse(cp.execFileSync(process.execPath, [path.join(__dirname, 'site_size.js'), SITE, '--json'], { encoding: 'utf8' })).sum;
  ok(`packs: the entrance page states the real size (${said} MB; ${(real / 1e6).toFixed(2)} MB on the host)`, said === Math.round(real / 1e6), said + ' ' + real);
  // the shelf, through both ways of unpacking; a tapped story's own file before any pack
  for (const own of [false, true]) { const c = await browser.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' }); await c.addInitScript(own => { try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {} if (own) delete window.DecompressionStream; }, own);
    const p = await c.newPage(), errs = []; p.on('pageerror', e => errs.push(String(e).slice(0, 200))); server.log.length = 0; try { await p.goto(base + 'reader.html', { waitUntil: 'commit' }); await p.waitForSelector('.lib-card:not(.skel)'); await lateIn(p);
      const r = await shelfEqual(p), i1 = server.log.findIndex(x => /^data\/o\d/.test(x)), i2 = server.log.findIndex(x => /^data\/p\d/.test(x)); ok(`packs: all ${r.n} stories on the page equal the repository reader's, key order too (${own ? 'the reader\'s own unpacker' : 'DecompressionStream'})`, !r.bad.length && r.n === Object.keys(shelfHashes()).length && !errs.length && await p.evaluate(o => (typeof DecompressionStream === 'undefined') === o, own), r.bad.slice(0, 5).join(' ') + errs.join(' | ') + (r.n === Object.keys(shelfHashes()).length ? '' : ` the bundle has ${r.n} stories, the source tree beside this test ${Object.keys(shelfHashes()).length}: run it from the tree the bundle was built from`));
      if (!own) ok('packs: the first story comes from its own small file, before the packs', i1 >= 0 && i1 < i2, i1 + ' ' + i2);
      if (!own) { const g = await p.evaluate(() => { const o = {}; for (const k of ['IRAB_MODEL', 'INSAF', 'ILAL', 'ISTILAH372', 'USUL', 'BAB_MODEL', 'FIGURE_MODEL', 'ISHTIQAQ_LAW', 'ALFIYYA_JSON', 'AMTHAL', 'ALFCOURSE358', 'ALFTEXT371', 'IZTEXT371', 'IBARI365', 'SILA365', 'JANA365', 'HURUF371', 'QATR368', 'TASHKIL369', 'TASHKIL369_T', 'TASHKIL369_F', 'TASHKIL369_E', 'GRAMMAR', 'CATECHISM']) o[k] = JSON.stringify((0, eval)(k)); return o; }), src = fs.readFileSync(path.join(__dirname, '../prototype/reader.html'), 'utf8'), no = Object.keys(g).filter(k => { const a = src.indexOf('\nconst ' + k + ' = '); if (a < 0) return true; const e = src.indexOf('\n', a + 1), t = src.slice(a + k.length + 10, e).replace(/;$/, ''); return JSON.stringify(t.startsWith('JSON.parse(') ? JSON.parse(JSON.parse(t.slice(11, -1))) : JSON.parse(t)) !== g[k]; }); ok('packs: the grammar and the engines\' tables equal the repository reader\'s (24 tables)', !no.length, no.join(' ')); }
    } finally { await c.close(); } }
  // files that arrive wrong, with the offline cache in between (the stored form takes the plain file instead: storedChecks)
  if (!STORED) { const wrong = { [pk('p3')]: 'cut', [pk('s1')]: 'page', [pk('p5')]: 'drop', [pk('g1')]: 'cut', [pk('v1')]: 'drop' }, had = []; server.setMangle(rel => { const w = wrong[rel]; if (w) { delete wrong[rel]; had.push(w); } return w; }); const { c, p } = await visitor(browser, base, true);
    try { await lateIn(p); const r = await shelfEqual(p); ok(`packs: a cut-off file, a broken connection and a page in a file's place (${had.length}) are fetched again; the shelf is whole`, had.length === 5 && !r.bad.length, JSON.stringify({ had, bad: r.bad.slice(0, 4) })); server.setMangle(null);
      await p.waitForFunction(() => window.__kept374, null, { timeout: 120000 }); const sizes = () => p.evaluate(async () => { const o = {}, c = await caches.open('qissa-data'); for (const q of await c.keys()) if (/\.bin$/.test(q.url)) o['data/' + q.url.split('/').pop()] = (await (await c.match(q)).arrayBuffer()).byteLength; return o; });
      let z = await sizes(); const need = bins.filter(f => !/^o/.test(f)).map(f => 'data/' + f); ok('packs: what the offline cache holds is whole, and no story\'s own file stays in it', need.every(f => z[f] === size(f)) && Object.keys(z).length === need.length, JSON.stringify(need.filter(f => z[f] !== size(f))) + ' ' + Object.keys(z).filter(f => !need.includes(f)).join(' '));
      // a copy in the offline cache that is not whole: offline it is said, online it is healed
      const victim = pk('p7'); await p.evaluate(async u => { const c = await caches.open('qissa-data'), b = await (await c.match(u)).arrayBuffer(); await c.put(u, new Response(b.slice(0, b.byteLength >> 1), { headers: { 'Content-Type': 'application/octet-stream' } })); }, victim);
      await c.setOffline(true); await p.goto(base + 'reader.html', { waitUntil: 'load' }); await p.waitForSelector('.lib-card:not(.skel)'); await p.waitForFunction(() => window.__broken375 && BODY341.state.filter(x => x === 2).length === BODY341.slices.length - 1, null, { timeout: 60000 }); const id = await p.evaluate(u => { const st = STORIES.find(s => BODY341.ready(s.id)); openStory(st); return st.id; }); await p.waitForSelector('#story .word');
      const half = await p.evaluate(() => BODY341.ready()); await c.setOffline(false); await lateIn(p); const r2 = await shelfEqual(p); z = await sizes(); ok('packs: a damaged copy in the offline cache does not stop the other stories offline, and is replaced when the network is back', !half && !!id && !r2.bad.length && z[victim] === size(victim), JSON.stringify({ half, bad: r2.bad.slice(0, 3), z: z[victim] }));
      ok('packs: no page error on the way', !p.errs.length, p.errs.slice(0, 3).join(' | ')); const v = await p.evaluate(() => window.__csp372); ok('packs: nothing blocked by the policy', !v.length, v.slice(0, 3).join(' | '));
    } finally { server.setMangle(null); await c.close(); } }
}
// ---- (v375-WEB) the stored form (.b. names) on a host that keeps its word, and on hosts that do not
async function storedChecks(browser, server, base) {
  for (const [lie, what] of [[null, 'as sent'], ['double', 'packed twice'], ['missing', 'without its label'], ['wrong', 'labelled gzip']]) { server.setLie(lie); server.log.length = 0; const { c, p } = await visitor(browser, base, true); p.errs.length = 0;
    try { await lateIn(p); const r = await shelfEqual(p); await p.evaluate(() => { try { closeSheet(); } catch (e) {} }); await p.locator('.lib-card:not(.skel)').first().click(); await p.waitForSelector('#story .word'); await fullWord(p); const noise = p.errs.filter(e => !/SyntaxError|Invalid or unexpected token/.test(e)), asked = server.log.filter(x => /^(app-|data\/).*-?[0-9a-f]{10}(\.b)?\.(js|bin)$/.test(x) && !/^data\/o/.test(x)), pl = asked.filter(x => !isB(x)).length;
      ok(`stored: files ${what} — the shelf, the late code and a word's full sheet are whole, ${lie ? 'by the plain files (' + pl + ')' : 'no plain file asked for'}`, !r.bad.length && !noise.length && (lie ? pl > 30 : pl === 0), JSON.stringify({ bad: r.bad.slice(0, 3), noise: noise.slice(0, 2), pl, plain: asked.filter(x => !isB(x)).slice(0, 3), n: asked.length }));
      await p.waitForFunction(() => window.__kept374, null, { timeout: 120000 }); server.setRefuse(() => true); await c.setOffline(true); await p.goto(base + 'reader.html', { waitUntil: 'load' }); await p.waitForSelector('.lib-card:not(.skel)', { timeout: 60000 }); await lateIn(p); const o = await shelfEqual(p); ok(`stored: files ${what} — the next visit is whole offline`, !o.bad.length, o.bad.slice(0, 3).join(' '));
    } catch (e) { const at = await p.evaluate(() => ({ ready: BODY341.ready(), code: Late374.code(), g: BODY341.g350, t: BODY341.tab375, st: BODY341.state.join(''), fly: BODY341.inflight, busy: Late374.busy, got: Late374.got, pre: Late374.pre, noB: Pack375.noB })).catch(x => String(x).slice(0, 80)); ok(`stored: files ${what}`, false, String(e).slice(0, 200) + ' ' + JSON.stringify({ at, errs: p.errs.slice(0, 3), last: server.log.slice(-4) })); } finally { server.setLie(null); server.setRefuse(null); await c.close(); } }
}
// ---- (v380-WEB) an update that is disturbed: tools/sw_test.js in a real browser, with this bundle's own files
async function midChecks(browser, server, base, prev) {
  const next = makeNextBuild(SITE), swState = p => p.evaluate(async () => { const g = await navigator.serviceWorker.getRegistration(), s = w => w ? w.state : '-'; return { active: s(g.active), waiting: s(g.waiting), installing: s(g.installing), caches: await caches.keys() }; });
  const settled = async (root, ru) => { server.setRoot(root, ru); const v = await visitor(browser, base, true); await v.p.waitForFunction(() => window.BODY341 && BODY341.ready(), null, { timeout: 180000 }); await v.p.reload({ waitUntil: 'load' }); await v.p.waitForFunction(() => navigator.serviceWorker.controller && window.BODY341 && BODY341.ready(), null, { timeout: 180000 }); await v.p.waitForTimeout(1500); return v; };
  const newFile = rel => /^(app-|data\/)/.test(rel);
  { // the old page clears its cache ten times a second, from before the new build is asked for until it has taken over
    const { c, p } = await settled(SITE, RULES);
    try { server.setRoot(next.dir, next.rules); await p.evaluate(async () => { window.__pr380 = setInterval(() => BODY341.prune(), 100); (await navigator.serviceWorker.getRegistration()).update().catch(() => {}); });
      const t = Date.now(); let k = []; for (; Date.now() - t < 90000;) { k = (await swState(p)).caches; if (k.includes(next.cache) && !k.includes(next.oldCache)) break; await p.waitForTimeout(250); }
      await p.waitForTimeout(1500); await p.evaluate(() => clearInterval(window.__pr380)); console.log('  the new worker took over after ' + (Date.now() - t - 1500) + ' ms: ' + JSON.stringify(await swState(p)));
      p.errs.length = 0; await c.setOffline(true); await p.goto(base + 'reader.html', { waitUntil: 'load' }); await p.waitForSelector('.lib-card:not(.skel)', { timeout: 60000 }); await p.locator('.lib-card:not(.skel)').first().click(); await p.waitForSelector('#story .word', { timeout: 60000 }); await lateIn(p);
      ok('disturbed update: an old page that clears its cache all the while does not take a file from the new build (offline: the new code, a story, the late code)', await p.evaluate(() => window.__qissaBuild372 === 'next') && !p.errs.length, p.errs.slice(0, 3).join(' | '));
    } catch (e) { ok('disturbed update: the old page clears its cache', false, String(e).slice(0, 300) + ' ' + JSON.stringify(await swState(p).catch(() => null))); } finally { await c.close(); } }
  { // the update never gets its files, then there is no network: the old build opens whole
    const { c, p } = await settled(SITE, RULES);
    try { server.setRoot(next.dir, next.rules); server.setRefuse(newFile); await p.goto(base + 'reader.html', { waitUntil: 'load' }); await p.waitForSelector('.lib-card:not(.skel)'); await p.waitForTimeout(4000); p.errs.length = 0; await c.setOffline(true);
      await p.goto(base + 'reader.html', { waitUntil: 'load' }); await p.waitForSelector('.lib-card:not(.skel)', { timeout: 60000 }); await lateIn(p);
      ok('disturbed update: an update that never got its files leaves the old build whole offline', await p.evaluate(() => window.__qissaBuild372 !== 'next' && !document.getElementById('lost380')) && !p.errs.length, p.errs.slice(0, 3).join(' | '));
    } catch (e) { ok('disturbed update: the files never come', false, String(e).slice(0, 300)); } finally { server.setRefuse(null); await c.close(); } }
  if (prev) { // the same from a build whose worker stored the page ahead of its files (v487 and before): the page says so, and opens when the network is back
    const ru = fs.existsSync(prev + '.headers.json') ? JSON.parse(fs.readFileSync(prev + '.headers.json', 'utf8')) : Object.assign({}, RULES, { common: {} }), { c, p } = await settled(prev, ru);
    try { server.setRoot(next.dir, next.rules); server.setRefuse(newFile); await p.goto(base + 'reader.html', { waitUntil: 'load' }); await p.waitForTimeout(4000); await c.setOffline(true); await p.goto(base + 'reader.html', { waitUntil: 'load' }).catch(() => {});
      // v488 and later keep the old page with its old files until the new ones are all in: there is nothing to tell, the old build opens whole without a network
      if (+fs.readFileSync(path.join(prev, 'sw.js'), 'utf8').match(/const CACHE = 'qissa-v(\d+)'/)[1] >= 488) { await p.waitForSelector('.lib-card:not(.skel)', { timeout: 60000 }); await lateIn(p); ok('disturbed update from ' + path.basename(prev) + ': without the new files the old build stays whole, offline too', await p.evaluate(() => window.__qissaBuild372 !== 'next' && !document.getElementById('lost380')) && !p.errs.length, p.errs.slice(0, 3).join(' | ')); }
      else {
      await p.waitForSelector('#lost380', { state: 'visible', timeout: 20000 }); const m = await p.evaluate(() => ({ t: [...document.querySelectorAll('#lost380 p')].map(x => x.lang + ': ' + x.textContent), b: document.querySelector('#lost380 button').getBoundingClientRect().height, over: document.documentElement.scrollWidth > innerWidth, csp: window.__csp372 })); console.log('  ' + JSON.stringify(m)); if (arg('--shot', null)) await p.screenshot({ path: arg('--shot') });
      server.setRefuse(null); p.errs.length = 0; await c.setOffline(false); await p.waitForSelector('.lib-card:not(.skel)', { timeout: 60000 }); await lateIn(p);
      ok('disturbed update from ' + path.basename(prev) + ': without its files the page says that the update is not complete (EN, TR), and opens by itself when the network is back', m.t.length === 2 && /^en: .+/.test(m.t[0]) && /^tr: .+/.test(m.t[1]) && m.b >= 44 && !m.over && !m.csp.length && await p.evaluate(() => window.__qissaBuild372 === 'next' && !document.getElementById('lost380')) && !p.errs.length, JSON.stringify(m) + p.errs.slice(0, 3).join(' | '));
      }
    } catch (e) { ok('disturbed update from ' + path.basename(prev), false, String(e).slice(0, 300) + ' ' + p.errs.slice(0, 3).join(' | ')); } finally { server.setRefuse(null); await c.close(); } }
  server.setRoot(SITE, RULES); fs.rmSync(next.dir, { recursive: true, force: true });
}
// ---- (v491-SPD) a metered line: the story in hand, the next one and the late code; the rest after a yes. --was DIR: a bundle without this, for the files of a normal line
async function thinChecks(browser, server, base) {
  const kind = f => f.replace(/-[0-9a-f]{10}.*/, ''), asked = () => server.log.filter(x => /^(app-|data\/)/.test(x)), data = () => [...new Set(asked().filter(x => /^data\/[^dc]/.test(x)))], shot = async (p, n) => { const d = arg('--shots', null); if (d) await p.screenshot({ path: path.join(d, n + '.png') }); };
  const still = async p => { await p.waitForFunction(() => Late374.ran && !BODY341.inflight, null, { timeout: 120000 }); let n = -1; while (n !== server.log.length) { n = server.log.length; await p.waitForTimeout(1200); } }, G3 = { effectiveType: '3g' }, only2 = x => x.length <= 2 && x.every(f => /^data\/o\d/.test(f));
  { server.log.length = 0; const { c, p } = await visitor(browser, base, true, G3, { 'qissa-lang': 'tr' }); try { await still(p); const a = data(), l = await p.evaluate(() => { const e = document.getElementById('rest491'), b = e && e.querySelector('button'), q = e && e.getBoundingClientRect(); return e && { t: e.textContent, shown: q.height > 0 && getComputedStyle(e).display !== 'none', b: b.getBoundingClientRect().height, over: document.documentElement.scrollWidth > innerWidth, pill: !!document.querySelector('#wait374.show') }; });
      ok(`metered: before a tap the page asks for the code, the core and ${a.length} story file(s), no pack, no table (${asked().length} files in all); one line offers the rest`, a.length >= 1 && only2(a) && l && l.shown && l.b >= 44 && !l.over && !l.pill && !p.errs.length, JSON.stringify({ a, l, errs: p.errs.slice(0, 2) })); await shot(p, 'door');
      await p.waitForFunction(() => window.__kept374 === 'few', null, { timeout: 60000 }); server.log.length = 0; const id = await p.evaluate(() => { const x = [...document.querySelectorAll('.lib-card:not(.skel)')].find(e => !BODY341.ready(e.dataset.storyId)); x.scrollIntoView(); x.click(); return x.dataset.storyId; }); await p.waitForSelector('#story .word', { timeout: 60000 }); await still(p); const b = data(); await p.locator('#story .word').nth(1).click(); await p.waitForSelector('#qwait374 [data-rest491]', { timeout: 15000 }); await p.waitForTimeout(1500);
      const w = await p.evaluate(() => { const b = document.querySelector('#qwait374 [data-rest491]').getBoundingClientRect(); return { h: b.height, gloss: sheetInner.querySelector('.w-gl').textContent.trim().length, line: getComputedStyle(document.getElementById('rest491')).display }; }); ok(`metered: a tapped story opens on its own file (and brings the next one: ${b.length} files); a word opens at once on what its story says, and offers the rest`, only2(b) && data().length === b.length && w.h >= 44 && w.gloss > 0 && w.line === 'none' && !p.errs.length, JSON.stringify({ id, b, w, errs: p.errs.slice(0, 2) })); await shot(p, 'word');
      server.setRefuse(() => true); await c.setOffline(true); p.errs.length = 0; await p.goto(base + 'reader.html', { waitUntil: 'load' }); await p.waitForSelector('.lib-card:not(.skel)', { timeout: 60000 }); await p.waitForFunction(() => Late374.ran, null, { timeout: 60000 }); await p.evaluate(id => document.querySelector(`.lib-card[data-story-id="${id}"], [data-story-id="${id}"]`).click(), id); await p.waitForSelector('#story .word', { timeout: 60000 });
      ok('metered: … and without a network the app starts and the story read before opens', !p.errs.length, p.errs.slice(0, 3).join(' | ')); server.setRefuse(null); await c.setOffline(false); await p.goto(base + 'reader.html', { waitUntil: 'load' }); await p.waitForSelector('.lib-card:not(.skel)'); await still(p); server.log.length = 0;
      await p.locator('.lib-card:not(.skel)').first().click(); await p.waitForSelector('#story .word'); await p.locator('#story .word').nth(1).click(); await p.locator('#qwait374 [data-rest491]').click(); await p.waitForFunction(() => document.querySelectorAll('#sheetInner [role=tab]').length >= 3, null, { timeout: 180000 }); await lateIn(p); const r = await shelfEqual(p);
      ok('metered: the yes on a word\'s sheet brings the whole shelf, and the sheet becomes the full one', !r.bad.length && !p.errs.length && await p.evaluate(() => document.getElementById('rest491').hidden), JSON.stringify({ bad: r.bad.slice(0, 3), errs: p.errs.slice(0, 2) })); await p.waitForFunction(() => window.__kept374 === true, null, { timeout: 120000 });
      server.log.length = 0; await p.goto(base + 'reader.html', { waitUntil: 'load' }); await p.waitForSelector('.lib-card:not(.skel)'); await lateIn(p); ok('metered: a device that has the whole shelf already is asked nothing and fetches nothing', !data().length && await p.evaluate(() => { const e = document.getElementById('rest491'); return !e || e.hidden; }) && !p.errs.length, data().join(' '));
      const v = await p.evaluate(() => window.__csp372); ok('metered: nothing blocked by the policy', !v.length, v.slice(0, 3).join(' | '));
    } catch (e) { ok('metered: the visit completed', false, String(e).slice(0, 400) + ' ' + p.errs.slice(0, 2).join(' | ')); } finally { server.setRefuse(null); await c.close(); } }
  { const { c, p } = await visitor(browser, base, false, { saveData: true }); try { await still(p); server.log.length = 0; await p.locator('#rest491 button').click(); await p.waitForTimeout(150); const t = await p.evaluate(() => document.getElementById('rest491').textContent); await lateIn(p); ok('metered (data saver): the button on the shelf brings everything; the line says how far it is, then goes', /\d/.test(t) && data().length > 20 && await p.evaluate(() => document.getElementById('rest491').hidden) && !p.errs.length, t + ' ' + data().length); } catch (e) { ok('metered: the button on the shelf', false, String(e).slice(0, 300)); } finally { await c.close(); } }
  { const { c, p } = await visitor(browser, base, false, G3); try { await still(p); server.log.length = 0; await p.evaluate(() => { conjState.lab = 'adad'; openConjugator(); }); await p.waitForFunction(() => Lab375.tables() && document.getElementById('labBody').textContent.length > 400, null, { timeout: 60000 }); await still(p); const a = data().map(kind); await p.evaluate(() => { conjState.lab = 'sarf'; openConjugator(); }); await lateIn(p); await p.waitForTimeout(500);
      ok('metered: a tool that reads only tables brings the tables and no story; a tool that needs the shelf is a yes', a.length > 0 && a.every(x => /^data\/[gv]\d/.test(x)) && data().length > 20 && !p.errs.length, JSON.stringify({ a, n: data().length, errs: p.errs.slice(0, 2) })); } catch (e) { ok('metered: a tap on a lab', false, String(e).slice(0, 300)); } finally { await c.close(); } }
  { const { c, p } = await visitor(browser, base, false, G3); try { await still(p); server.log.length = 0; await p.evaluate(() => { __line491.effectiveType = '4g'; __line491.dispatchEvent(new Event('change')); }); await lateIn(p); ok('metered: a line that becomes a normal one is taken as one, without a tap', data().length > 20 && await p.evaluate(() => document.getElementById('rest491').hidden), String(data().length)); } catch (e) { ok('metered: the line changes', false, String(e).slice(0, 300)); } finally { await c.close(); } }
  // a normal line: the same files in the same order as the bundle without this change
  const row = async () => { server.log.length = 0; const { c, p } = await visitor(browser, base, false); try { await lateIn(p); await p.waitForTimeout(1500); return [asked().map(x => x.split('/').pop().replace(/^app-.*/, 'app')), await p.evaluate(() => !!document.getElementById('rest491')), p.errs.slice()]; } finally { await c.close(); } }, [n, line, errs] = await row(), was = arg('--was', null);
  ok(`a normal line: no offer, every file without a tap (${n.length})`, !line && !errs.length && n.length > 40, String(n.length)); if (was) { server.setRoot(path.resolve(was), JSON.parse(fs.readFileSync(path.resolve(was) + '.headers.json', 'utf8'))); const [m] = await row(); server.setRoot(SITE, RULES); const cut = x => x.replace(/-[0-9a-f]{10}/, ''), head = x => x.map(cut).slice(0, 12).join(), set = x => x.map(cut).sort().join();
    ok(`a normal line: the same ${m.length} files as ${path.basename(was)}, the first twelve in the same order`, set(n) === set(m) && head(n) === head(m), n.map(cut).join(' ') + ' // ' + m.map(cut).join(' ')); } }
// ---- (v491-SPD) will the browser keep the data (Keep491): asked once, after the first finished story; Settings says what it answered
async function keepChecks(browser, server, base) {
  for (const [yes, lang] of [[true, 'en'], [false, 'tr']]) { const c = await browser.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, serviceWorkers: 'block' }); await c.addInitScript(([yes, lang]) => { try { localStorage.setItem('qissa-welcomed', '1'); localStorage.setItem('qissa-lang', lang); } catch (e) {} window.__asked = 0; let on = false; navigator.storage.persist = async () => { window.__asked++; return on = yes; }; navigator.storage.persisted = async () => on; }, [yes, lang]);
    const p = await c.newPage(), errs = []; p.on('pageerror', e => errs.push(String(e).slice(0, 200))); try { await p.goto(base + 'reader.html', { waitUntil: 'commit' }); await p.waitForSelector('.lib-card:not(.skel)'); await lateIn(p); if (lang === 'en') await p.evaluate(() => { const b = document.querySelector('#uiLangSeg [data-ui=en]'); if (b) b.click(); }); const n0 = await p.evaluate(() => __asked);
      const look = () => p.evaluate(async () => { openDoorSettings340(); await new Promise(r => setTimeout(r, 300)); const e = document.getElementById('keep491'); e.scrollIntoView({ block: 'center' }); const v = [...e.querySelectorAll('button')].filter(b => b.offsetHeight); return { t: document.getElementById('keep491Line').textContent, b: v.map(b => b.textContent.trim()), h: Math.min(...v.map(b => b.offsetHeight)), over: document.documentElement.scrollWidth > innerWidth }; });
      const a = await look(); if (arg('--shots', null)) await p.screenshot({ path: path.join(arg('--shots'), 'settings-' + lang + '.png') }); await p.evaluate(() => { closeSheet(); const L = STORIES.filter(s => !storyLocked(s) && s.stats && s.stats.chapters === 1).slice(0, 2); for (const s of L) { openStory(s); Read380.story(s); closeSheet(); } }); const n1 = await p.evaluate(() => __asked), b = await look(), said = await p.evaluate(() => { const U = ui(); return [U.k491Yes, U.k491No]; });
      ok(`the data: the browser is asked once, after the first of two finished stories, and Settings says that it ${yes ? 'promised' : 'did not promise'} (${lang})`, n0 === 0 && n1 === 1 && a.t === said[1] && b.t === said[yes ? 0 : 1] && b.b.length === (yes ? 1 : 2) && a.h >= 44 && !a.over && !errs.length, JSON.stringify({ n0, n1, a, b, errs })); if (arg('--shots', null)) await p.screenshot({ path: path.join(arg('--shots'), 'settings-after-' + lang + '.png') });
      await p.evaluate(() => document.querySelector('#keep491 [data-k491=backup]').click()); ok('the data: … its button opens the backup', await p.evaluate(() => !!document.getElementById('backupBox')), ''); } catch (e) { ok('the data: ' + lang, false, String(e).slice(0, 300) + errs.join(' ')); } finally { await c.close(); } } }
// ---- (v491-SPD) the stored form comes and goes on a live site: the switch DEPLOY_STORED turned on, and off again, with the same build and with a new one
async function waysChecks(browser, server, base, prev) {
  if (!fs.existsSync(path.join(PLAIN + '.b', 'reader.html'))) return ok('both ways: the bundle has its stored form', false, 'no ' + PLAIN + '.b'); const made = [], merged = d => { const t = fs.mkdtempSync(path.join(path.dirname(PLAIN), 'ways-')); made.push(t); for (const x of [d, d + '.b']) cp.execFileSync('cp', ['-a', x + '/.', t + '/']); return t; };
  const ru = d => fs.existsSync(d + '.headers.json') ? JSON.parse(fs.readFileSync(d + '.headers.json', 'utf8')) : RULES, bump = (d, v) => { const f = path.join(d, 'sw.js'); fs.writeFileSync(f, fs.readFileSync(f, 'utf8').replace(/const CACHE = 'qissa-v\d+'/, `const CACHE = 'qissa-v${v}'`)); return d; }, copy = d => { const t = fs.mkdtempSync(path.join(path.dirname(PLAIN), 'ways-')); made.push(t); cp.execFileSync('cp', ['-a', d + '/.', t + '/']); return t; };
  const page0 = d => fs.readFileSync(path.join(d, 'reader.html'), 'utf8').match(/<script src="(app-[0-9a-f]{10}(?:\.b)?\.js)"/)[1];
  const go = async (name, from, ruF, to, ruT, lie) => { if (arg('--way', null) && !new RegExp(arg('--way')).test(name)) return; let at = 'the first visit'; server.setRoot(from, ruF); server.setLie(null); const { c, p } = await visitor(browser, base, true); try { await p.waitForFunction(() => window.BODY341 && BODY341.ready(), null, { timeout: 180000 }); await p.reload({ waitUntil: 'load' }); await p.waitForFunction(() => navigator.serviceWorker.controller && window.BODY341 && BODY341.ready(), null, { timeout: 180000 }); await p.waitForFunction(() => window.__kept374, null, { timeout: 120000 });
      server.setRoot(to, ruT); server.setLie(lie || null); server.log.length = 0; const want = page0(to); let on = ''; for (let i = 0; i < 10 && on !== want; i++) { at = 'start ' + (i + 1) + ' after the change'; await p.goto(base + 'reader.html', { waitUntil: 'load' }); await p.waitForSelector('.lib-card:not(.skel)', { timeout: 60000 }); on = await p.evaluate(() => [...document.scripts].map(s => s.getAttribute('src')).filter(s => /^app-/.test(s || ''))[0]); await p.waitForTimeout(i < 2 ? 900 : 13000); }
      await lateIn(p); const r = await shelfEqual(p), files = [...new Set(server.log.filter(x => /^(app-|data\/|delta\/)/.test(x)))], bytes = files.reduce((a, f) => a + (fs.existsSync(path.join(to, f)) ? fs.statSync(path.join(to, f)).size : 0), 0); await p.waitForFunction(() => window.__kept374, null, { timeout: 120000 }); await p.waitForTimeout(1500);
      server.setRefuse(() => true); await c.setOffline(true); p.errs.length = 0; at = 'the start without a network'; await p.goto(base + 'reader.html', { waitUntil: 'load' }); await p.waitForSelector('.lib-card:not(.skel)', { timeout: 60000 }); await lateIn(p); await p.locator('.lib-card:not(.skel)').first().click(); await p.waitForSelector('#story .word'); await fullWord(p); const off = await p.evaluate(() => [...document.scripts].map(s => s.getAttribute('src')).filter(s => /^app-/.test(s || ''))[0]);
      ok(`both ways: ${name}: the page is the new one with its whole shelf, and opens without a network with a word's full sheet (${files.length} files asked for, ${bytes} bytes as they lie on the host)`, on === want && off === want && !r.bad.length && !p.errs.length /* (the start without a network: no noise may have been kept) */, JSON.stringify({ on, off, want, bad: r.bad.slice(0, 3), errs: p.errs.slice(0, 3) }));
    } catch (e) { const wait = [...p.pend.values()].slice(0, 6).join(' '), again = await p.goto(base + 'reader.html', { waitUntil: 'load', timeout: 30000 }).then(() => 'opens', x => 'does not open either'); ok('both ways: ' + name, false, 'at ' + at + ', waiting for ' + (wait || 'nothing') + ' (a second try ' + again + '): ' + String(e).slice(0, 200) + ' ' + p.errs.slice(0, 2).join(' | ')); } finally { server.setRefuse(null); server.setLie(null); await c.close(); server.setRoot(SITE, RULES); } };
  try { const v = +fs.readFileSync(path.join(PLAIN, 'sw.js'), 'utf8').match(/const CACHE = 'qissa-v(\d+)'/)[1], stored = merged(PLAIN);
    await go('the switch is turned on (the same build, plain to stored)', PLAIN, RULES, stored, RULES); await go('the switch is turned off again (stored to plain)', stored, RULES, PLAIN, RULES);
    for (const [lie, what] of [['missing', 'the label is lost'], ['double', 'the host packs it again'], ['wrong', 'the label says gzip']]) await go('the switch is turned on and ' + what, PLAIN, RULES, stored, RULES, lie);
    if (prev) { const up = Math.max(v, 1 + +fs.readFileSync(path.join(prev, 'sw.js'), 'utf8').match(/const CACHE = 'qissa-v(\d+)'/)[1]), nP = bump(copy(PLAIN), up), nS = bump(copy(stored), up), n = path.basename(prev); await go(`from ${n}, plain, to this build, stored`, prev, ru(prev), nS, RULES); await go(`from ${n}, plain, to this build, stored, and the label is lost`, prev, ru(prev), nS, RULES, 'missing');
      if (fs.existsSync(path.join(prev + '.b', 'reader.html'))) { const oS = merged(prev); await go(`from ${n}, stored, to this build, plain`, oS, ru(prev), nP, RULES); await go(`from ${n}, stored, to this build, stored`, oS, ru(prev), nS, RULES); } }
  } finally { for (const d of made) fs.rmSync(d, { recursive: true, force: true }); } }
// ---- (v374-WEB) from the build that is live now to this one
const prevOne = async (browser, server, base, pv) => { try { await prevChecks(browser, server, base, pv); } catch (e) { ok('update from ' + path.basename(pv) + ': the run completed', false, String(e).slice(0, 400)); } };   // one previous build failing does not hide the next
async function prevChecks(browser, server, base, prev) {
  // a release always moves the worker's stamp (release.py); a bundle built between two releases still carries the live one: this copy gets the next
  const stamp = d => +fs.readFileSync(path.join(d, 'sw.js'), 'utf8').match(/const CACHE = 'qissa-v(\d+)'/)[1], v = stamp(prev); let site = SITE, tmp = null;
  if (stamp(SITE) <= v) { site = tmp = fs.mkdtempSync(path.join(path.dirname(SITE), path.basename(SITE) + '-stamped-')); cp.execFileSync('cp', ['-a', SITE + '/.', tmp + '/']); const f = path.join(tmp, 'sw.js'); fs.writeFileSync(f, fs.readFileSync(f, 'utf8').replace(/const CACHE = 'qissa-v\d+'/, `const CACHE = 'qissa-v${v + 1}'`)); }
  const ru = fs.existsSync(prev + '.headers.json') ? JSON.parse(fs.readFileSync(prev + '.headers.json', 'utf8')) : Object.assign({}, RULES, { common: {} });
  server.setRoot(prev, ru); const { c, p } = await visitor(browser, base, true);
  try {
    await p.waitForFunction(() => window.BODY341 && BODY341.ready(), null, { timeout: 180000 }); await p.reload({ waitUntil: 'load' }); await p.waitForFunction(() => navigator.serviceWorker.controller && window.BODY341 && BODY341.ready(), null, { timeout: 180000 });
    await p.evaluate(() => { state.progress['x374'] = { a: 1 }; localStorage.setItem('qissa-progress', JSON.stringify(state.progress)); });
    server.setRoot(site, RULES); server.log.length = 0; const core = fs.readFileSync(path.join(SITE, 'reader.html'), 'utf8').match(/<script src="(app-[0-9a-f]{10}(?:\.b)?\.js)"/)[1]; let on = '', runs = 0;
    for (let i = 0; i < 8 && on !== core; i++) { await p.goto(base + 'reader.html', { waitUntil: 'load' }); await p.waitForSelector('.lib-card:not(.skel)'); on = await p.evaluate(() => [...document.scripts].map(s => s.getAttribute('src')).filter(s => /^app-/.test(s || ''))[0]); runs = i + 1; await p.waitForTimeout(i < 2 ? 500 : 13000); }   // (v491-SPD) this browser looks for a new worker ten seconds after a start (seen in the server's log), and each start puts that off: eight starts half a second apart never got to it
    console.log('  the new build stands at start ' + runs + ' after it went up, ' + server.log.filter(x => x === 'sw.js').length + ' looks at sw.js');
    await p.waitForFunction(() => window.BODY341 && BODY341.ready(), null, { timeout: 180000 }); await p.locator('.lib-card:not(.skel)').first().click(); await p.waitForSelector('#story .word'); await fullWord(p);
    ok('update: a reader of the previous build gets this one whole (core, late code, a word\'s full sheet), the progress kept', on === core && !p.errs.length && await p.evaluate(() => !!state.progress.x374), on + ' ' + p.errs.slice(0, 3).join(' | '));
    { const got = [...new Set(server.log.filter(x => /^(data\/|app-)/.test(x) && fs.existsSync(path.join(SITE, x))))], n = got.reduce((a, f) => a + fs.statSync(path.join(SITE, f)).size, 0); console.log(`  update from ${path.basename(path.dirname(prev))}/${path.basename(prev)}: ${got.length} hashed files asked for, ${n} bytes on disk`);
      // (v491-SPD) the deltas of this bundle (tools/delta.js), when they are from that build: each is asked for, its file is not, and what lies in the offline cache is the build's own file
      const map = JSON.parse((fs.readFileSync(path.join(site, 'sw.js'), 'utf8').match(/^const DELTA = (\{.*\});/m) || [0, '{}'])[1]), due = Object.keys(map).filter(k => fs.existsSync(path.join(prev, map[k])));
      if (due.length) { const dl = [...new Set(server.log.filter(x => /^delta\//.test(x)))], db = dl.reduce((a, f) => a + fs.statSync(path.join(site, f)).size, 0), sha = b => crypto.createHash('sha256').update(b[0] === 31 && b[1] === 139 ? zl.gunzipSync(b) : b).digest('hex'), kept = await p.evaluate(async L => { const c = await caches.open('qissa-data'), o = {}; for (const n of L) { const r = await c.match(n) || await c.match(n.replace(/\.(js|bin)$/, '.b.$1')); if (!r) continue; let b = new Uint8Array(await r.clone().arrayBuffer()); if (/^\/\*b375\*\//.test(new TextDecoder().decode(b.subarray(0, 8)))) { let e = b.length - 2; while (e > 0 && b[e] !== 10) e--; b = b.subarray(8, e); /* the stored form of a script: without its mark and its last line */ } if (b[0] === 31 && b[1] === 139) b = new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()); o[n] = [[...new Uint8Array(await crypto.subtle.digest('SHA-256', b))].map(x => x.toString(16).padStart(2, '0')).join(''), r.headers.get('X-Qissa-Delta') === '1']; } return o; }, due);
        const whole = due.filter(k => got.includes(k)), wrong = due.filter(k => !kept[k] || !kept[k][1] || kept[k][0] !== sha(fs.readFileSync(path.join(PLAIN, k)))); ok(`update: ${due.length} files put together from ${dl.length} deltas (${db} bytes), each equal to the build's by sha256, none fetched whole`, !whole.length && !wrong.length && dl.length === due.length, JSON.stringify({ whole, wrong, dl: dl.length })); } const s = await shelfEqual(p); if (PACKED.test('data/' + fs.readdirSync(path.join(SITE, 'data')).find(f => /\.bin$/.test(f)))) ok('update: every story is the new build\'s', !s.bad.length, s.bad.slice(0, 4).join(' ')); }
    const own = new Set([...fs.readdirSync(SITE), ...fs.readdirSync(path.join(SITE, 'data'))]); let left = [];
    for (let i = 0; i < 40; i++) { left = (await p.evaluate(async () => (await (await caches.open('qissa-data')).keys()).map(r => r.url.split('/').pop()))).filter(f => !own.has(f)); if (!left.length) break; await p.waitForTimeout(500); }
    ok('update: no file of the previous build stays in the offline cache', !left.length, left.join(' '));
    console.log('  before the offline reload: ' + JSON.stringify(await p.evaluate(async () => { const r = await navigator.serviceWorker.getRegistration(); const s = w => w && w.scriptURL.split('/').pop() + ':' + w.state; return { ctrl: s(navigator.serviceWorker.controller), active: s(r && r.active), waiting: s(r && r.waiting), installing: s(r && r.installing), caches: await caches.keys() }; })));
    await c.setOffline(true); let late = '';
    try { await p.goto(base + 'reader.html', { waitUntil: 'load' }); await p.waitForSelector('.lib-card:not(.skel)'); await p.waitForFunction(() => window.BODY341 && BODY341.ready(), null, { timeout: 120000 }); }
    catch (e) { late = String(e).split('\n')[0].slice(0, 160) + ' — still waiting for: ' + ([...p.pend.values()].slice(0, 8).join(' ') || 'nothing');
      try { const ws = c.serviceWorkers(); late += ' — workers: ' + ws.length + ' ' + JSON.stringify(await Promise.race([Promise.all(ws.map(w => w.evaluate(async () => ({ url: self.location.href, state: self.serviceWorker && self.serviceWorker.state, reg: ['installing', 'waiting', 'active'].map(k => k + ':' + (self.registration[k] ? self.registration[k].state : '-')).join(' '), keys: Object.fromEntries(await Promise.all((await caches.keys()).map(async k => { const ks = await (await caches.open(k)).keys(); return [k, ks.length + ' ' + ks.map(q => q.url.split('/').pop()).filter(n => !/^[bpo]\d+-/.test(n)).slice(0, 12).join(',')]; }))), caches: await caches.keys(), shell: await Promise.all((await caches.keys()).filter(k => /^qissa-v/.test(k)).map(async k => k + ':' + (await (await caches.open(k)).keys()).length + ':' + !!(await (await caches.open(k)).match('./reader.html')))) })))), new Promise(r => setTimeout(() => r('worker did not answer in 5 s'), 5000))])); } catch (e2) { late += ' — workers: ' + String(e2).slice(0, 120); }
      await p.waitForTimeout(10000); try { await p.goto(base + 'reader.html', { waitUntil: 'load', timeout: 30000 }); await p.waitForSelector('.lib-card:not(.skel)', { timeout: 30000 }); late += ' — a second offline reload 10 s later: opens'; } catch (e3) { late += ' — a second offline reload 10 s later: ' + String(e3).split('\n')[0].slice(0, 100) + ', waiting for ' + ([...p.pend.values()].slice(0, 6).join(' ') || 'nothing'); } }
    ok('update: and it works offline', !late && !p.errs.length, late || p.errs.slice(0, 3).join(' | '));
  } finally { await c.close(); server.setRoot(SITE, RULES); if (tmp) fs.rmSync(tmp, { recursive: true, force: true }); }
}

(async () => {
  let server = null, base = BASE_ARG;
  if (!base) { server = startServer(); await new Promise(r => server.srv.listen(0, '127.0.0.1', r)); base = 'http://127.0.0.1:' + server.srv.address().port + '/'; }
  if (!base.endsWith('/')) base += '/';
  console.log('site ' + SITE + '\nbase ' + base + (server ? ' (the test\'s own server, the bundle\'s header rules)' : ' (an external server)'));
  const browser = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH });
  if (process.argv.includes('--first')) { try { await firstChecks(browser, server, base); } catch (e) { ok('the run completed', false, String(e).slice(0, 400)); } await browser.close(); process.exit(failed ? 1 : 0); }   // (v491-FST) only what the doors ask for
  const ctx = await browser.newContext({ viewport: { width: 412, height: 860 } });
  await ctx.addInitScript(() => {
    window.__csp372 = [];
    document.addEventListener('securitypolicyviolation', e => window.__csp372.push(e.violatedDirective + ' ' + e.blockedURI + ' ' + (e.sourceFile || '') + ':' + (e.lineNumber || '')));
    try { localStorage.setItem('qissa-welcomed', '1'); } catch (e) {}
  });
  // (v488) a story's scene (v377-ART) that was never seen cannot come while the network is off: the page goes on without it. That, and only while it is off, is no failure
  // (nor is a story's OWN file, data/o<k>-…: a tap before the packs are in asks for it first, and offline the story comes from the stored packs — that it opens is checked by itself)
  const lostPic = u => off && /\/(?:pictures\/[a-z0-9-]+-[0-9a-f]{10}\.(?:webp|avif)|data\/o\d+-[0-9a-f]{10}(?:\.b)?\.bin)$/.test(u || '');
  const errs = [], csp = [], badReq = [], UNSEEN = 'pictures/launch-test-0000000002.png'; let unseen = false, off = false;   // the one request this test makes in order to see it fail; `unseen` is true during that step alone (offline, a picture never seen): the same address failing at any other moment counts
  const watch = p => {
    p.on('pageerror', e => errs.push('pageerror ' + String(e).slice(0, 300)));
    p.on('console', m => { if (m.type() === 'error' && !(unseen && ((m.location() || {}).url || '').endsWith('/' + UNSEEN)) && !lostPic((m.location() || {}).url)) errs.push('console ' + m.text().slice(0, 300)); if (/Content Security Policy/i.test(m.text())) csp.push(m.text().slice(0, 300)); });
    p.on('requestfailed', q => { const f = q.failure() && q.failure().errorText; if (!/ERR_INTERNET_DISCONNECTED|ERR_ABORTED/.test(f || '') && !(unseen && q.url().endsWith('/' + UNSEEN)) && !lostPic(q.url())) badReq.push(q.url() + ' ' + f); });
    p.on('response', r => { if (r.status() >= 400) badReq.push(r.url() + ' ' + r.status()); });
  };
  const page = await ctx.newPage(); watch(page);
  const ms = async (k, fn) => { const t = Date.now(); const v = await fn(); T[k] = Date.now() - t; return v; };
  const readCsp = async () => { try { return await page.evaluate(() => window.__csp372.slice()); } catch (e) { return []; } };
  let next = null; const LATE = JSON.parse((fs.readFileSync(path.join(SITE, 'reader.html'), 'utf8').match(/\bcode:(\[[^\]]*\])/) || [0, '[]'])[1]);
  const only = process.argv.includes('--only') ? process.argv[process.argv.indexOf('--only') + 1].split(',') : null;   // (v375-WEB) --only split,worn,hub,index,covers,packs,stored,thin,keep,ways,mid,prev: those steps alone, while one of them is being worked on; never the proof of a release
  if (only) { const D = { split: () => splitChecks(browser, server, base, LATE), small: () => smallChecks(browser, server, base), worn: () => wornChecks(browser, server, base, LATE), hub: () => hubChecks(browser, server, base, LATE), index: () => indexCheck(browser, server, base), covers: () => coverChecks(browser, server, base), packs: () => packChecks(browser, server, base), stored: () => storedChecks(browser, server, base), thin: () => thinChecks(browser, server, base), keep: () => keepChecks(browser, server, base), ways: () => waysChecks(browser, server, base, arg('--prev', null) && path.resolve(arg('--prev'))), mid: () => midChecks(browser, server, base, arg('--prev', null) && path.resolve(arg('--prev'))),
      prev: async () => { for (let i = 2; i < process.argv.length; i++) if (process.argv[i] === '--prev') await prevOne(browser, server, base, path.resolve(process.argv[i + 1])); } };
    try { for (const k of only) await D[k](); } catch (e) { ok('the steps «' + only + '»', false, String(e).slice(0, 500)); } await browser.close(); if (server) server.srv.close(); console.log('\nONLY ' + only.join() + ': ' + failed + ' failure(s)'); process.exit(failed ? 1 : 0); }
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
    const PIC = n => page.evaluate(n => fetch(`pictures/launch-test-000000000${n}.png`).then(r => r.ok && /^image/.test(r.headers.get('content-type')), () => false), n), pic = [server ? await PIC(1) : true];
    off = true; await ctx.setOffline(true);
    await ms('offline: reader reload to shelf', async () => { await page.goto(base + 'reader.html', { waitUntil: 'load' }); await page.waitForSelector('.lib-card', { timeout: 120000 }); });
    await ms('offline: a story opens', async () => { await page.locator('.lib-card').nth(1).click(); await page.waitForSelector('.sentence .word', { timeout: 120000 }); });
    ok('with the network off the reader reloads and a story opens', await page.locator('.sentence .word').count() > 0);
    await page.waitForTimeout(600); ok('… and a scene that could not come leaves no broken picture behind', await page.evaluate(() => [...document.querySelectorAll('#scn377 img')].every(i => i.naturalWidth > 0)));
    await ms('offline: entrance page reload', () => page.goto(base, { waitUntil: 'load' }));
    ok('with the network off the entrance page opens', (await page.title()).length > 0);
    await ctx.setOffline(false); off = false;
    // (7) a new build replaces the old one
    next = makeNextBuild(SITE);
    if (server) server.setRoot(next.dir, next.rules); else if (SWITCH) cp.execSync(SWITCH, { env: Object.assign({}, process.env, { NEW: next.dir }), stdio: 'inherit' });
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
    // (v380-WEB, v488) the stored page gives way only when the new build is whole, so the quick starts above may all have been the old one's: the start AFTER the
    // new worker took over must be the new build's — one start, no second try
    if (!(await page.evaluate(() => window.__qissaBuild372 === 'next'))) { await page.goto(base + 'reader.html', { waitUntil: 'load' }); await page.waitForSelector('.lib-card', { timeout: 120000 }); }
    const after = await page.evaluate(async () => ({ build: window.__qissaBuild372 || null, keys: await caches.keys(), app: [...document.scripts].map(s => s.getAttribute('src')).filter(s => /^app[-.]/.test(s || '')) }));
    ok('after the update the page runs the NEW code (its own app-<hash>.js)', after.build === 'next' && (after.app[0] === next.app || next.app === 'app.js'), JSON.stringify(after));
    ok('the old build\'s cache is gone, the new one is in place', after.keys.includes(next.cache) && !after.keys.includes(next.oldCache), JSON.stringify(after.keys));
    // (v380-WEB) named and by itself: after an update the first start without a network has hung now and then on a loaded machine (v487 too); what the
    // worker was doing is written down, and the steps after it still run
    const wst = () => page.evaluate(async () => { const g = await navigator.serviceWorker.getRegistration(), s = w => w ? w.state : '-'; return 'active ' + s(g.active) + ', waiting ' + s(g.waiting) + ', installing ' + s(g.installing) + ', ' + (await caches.keys()).join(); }).catch(e => 'the page does not answer');
    const before = await wst(), t0 = Date.now();
    try {
      off = true; await ctx.setOffline(true);
      await page.goto(base + 'reader.html', { waitUntil: 'load' }); await page.waitForSelector('.lib-card', { timeout: 120000 });
      await page.locator('.lib-card').first().click(); await page.waitForSelector('.sentence .word', { timeout: 120000 });
      if (server) { const one = await PIC(1); unseen = true; const two = !(await PIC(2)); await page.waitForTimeout(400); unseen = false; pic.push(one, two, await page.evaluate(() => caches.match('pictures/launch-test-0000000001.png', { cacheName: 'qissa-pictures' }).then(r => !!r)));
        ok('a picture seen once stays, offline and after an update; one never seen fails quietly (the page keeps its drawn cover)', pic.every(x => x), JSON.stringify(pic)); }
      ok('the new build works offline, with its own code', await page.evaluate(() => window.__qissaBuild372 === 'next'));
      if (LATE.length) { await page.waitForFunction(() => window.BODY341 && BODY341.ready(), null, { timeout: 120000 }); ok('its late code is the new build\'s too, offline', await page.evaluate(() => window.__qissaLate374 === 'next')); }
    } catch (e) { const at = Date.now() - t0; await page.waitForTimeout(5000); let again = 'opens'; try { await page.goto(base + 'reader.html', { waitUntil: 'load', timeout: 30000 }); await page.waitForSelector('.lib-card', { timeout: 30000 }); } catch (e2) { again = 'hangs too'; }
      ok('THE FIRST START WITHOUT A NETWORK AFTER AN UPDATE opens', false, `no page after ${at} ms (${String(e).split('\n')[0].slice(0, 90)}); the workers before it: ${before}; after it: ${await wst()}; a second start 5 s later: ${again}`); }
    await ctx.setOffline(false); off = false;
    csp.push(...await readCsp());
    if (server) server.setRoot(SITE, RULES);
    if (server && LATE.length) { await splitChecks(browser, server, base, LATE); await wornChecks(browser, server, base, LATE); await hubChecks(browser, server, base, LATE); await indexCheck(browser, server, base); if (fs.readdirSync(path.join(SITE, 'data')).some(f => /^o\d+-/.test(f))) await firstChecks(browser, server, base); }
    if (server && fs.readdirSync(path.join(SITE, 'data')).some(f => /\.bin$/.test(f))) { await coverChecks(browser, server, base); await packChecks(browser, server, base); }
    if (server && STORED) await storedChecks(browser, server, base);
    if (server && !STORED) { await thinChecks(browser, server, base); await keepChecks(browser, server, base); }
    if (server && STORED) await waysChecks(browser, server, base, arg('--prev', null) && path.resolve(arg('--prev')));
    if (server) await midChecks(browser, server, base, arg('--prev', null) && path.resolve(arg('--prev')));
    if (server) for (let i = 2; i < process.argv.length; i++) if (process.argv[i] === '--prev') await prevOne(browser, server, base, path.resolve(process.argv[i + 1]));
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
