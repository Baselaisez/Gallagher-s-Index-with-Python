#!/usr/bin/env node
// tools/ml/web/web_trial.js — (v372-FT) runs tools/ml/web/index.html in headless Chromium against a trial folder (ft_export.py --web)
// and reports what the web app would face: equality with Python (windows, top class per head and word, the largest probability gap),
// load time, download size (and gzip), ms per sentence (WASM, one thread), renderer memory.
//
//   node tools/ml/web/web_trial.js --trial DIR --ort DIST [--out report.json] [--cpu 4]
//     --cpu N (v374): the page's main thread slowed N× (CDP Emulation.setCPUThrottlingRate) — the phone figure; the default is this machine's own speed
//     DIR  = model.onnx, vocab.txt, meta.json, vectors.json      DIST = node_modules/onnxruntime-web/dist of the PINNED version (1.31.1)
// Everything is served from a local http server (WASM needs http, not file://); nothing leaves the machine.
// NODE_PATH / CHROMIUM_PATH as for the smoke test.
const fs = require('node:fs'), path = require('node:path'), http = require('node:http'), zlib = require('node:zlib'), { execFileSync } = require('node:child_process');
const arg = k => { const i = process.argv.indexOf(k); return i > 0 ? process.argv[i + 1] : null; };
const TRIAL = path.resolve(arg('--trial') || ''), ORT = path.resolve(arg('--ort') || ''), WEB = __dirname;
if (!fs.existsSync(path.join(TRIAL, 'model.onnx')) || !fs.existsSync(path.join(ORT, 'ort.wasm.min.js'))) { console.error('usage: web_trial.js --trial DIR --ort DIST [--out F]'); process.exit(2); }
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.wasm': 'application/wasm', '.json': 'application/json', '.txt': 'text/plain', '.onnx': 'application/octet-stream' };
const served = {};
const server = http.createServer((req, res) => {
  const u = decodeURIComponent(req.url.split('?')[0]); let f = null;
  const inside = (b, x) => { const r = path.resolve(b, x); return r.startsWith(b + path.sep) ? r : null; };   // nothing outside the three folders
  if (u.startsWith('/trial/')) f = inside(TRIAL, u.slice(7)); else if (u.startsWith('/ort/')) f = inside(ORT, u.slice(5)); else f = inside(WEB, u === '/' ? 'index.html' : u.slice(1));
  if (!f || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); res.end(); return; }
  const b = fs.readFileSync(f); served[u] = b.length; res.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream', 'Content-Length': b.length }); res.end(b);
});
const rendererRss = pid => { try { const out = execFileSync('ps', ['-eo', 'pid,ppid,rss,args'], { encoding: 'utf8' }).split('\n'); let s = 0;
  const kids = new Set([String(pid)]); for (let k = 0; k < 4; k++) for (const l of out) { const m = l.trim().split(/\s+/); if (kids.has(m[1])) kids.add(m[0]); }
  for (const l of out) { const m = l.trim().split(/\s+/); if (kids.has(m[0]) && /--type=renderer/.test(l)) s += (+m[2]) * 1024; } return s; } catch (e) { return null; } };

server.listen(0, '127.0.0.1', async () => {
  const port = server.address().port; let browser;
  try {
    const { chromium } = require('playwright-core');
    const exe = [process.env.CHROMIUM_PATH, '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome', '/usr/bin/chromium'].find(p => p && fs.existsSync(p));
    const tag = 'qissa-trial-' + process.pid + '-' + Date.now();   // finds this browser's processes for the memory figure
    browser = await chromium.launch({ executablePath: exe, args: ['--no-sandbox', '--qissa-trial-tag=' + tag] });
    const bpid = (() => { try { const l = execFileSync('ps', ['-eo', 'pid,args'], { encoding: 'utf8' }).split('\n').find(x => x.includes('--qissa-trial-tag=' + tag) && !/--type=/.test(x)); return l ? l.trim().split(/\s+/)[0] : null; } catch (e) { return null; } })();
    const page = await browser.newPage(); const errs = []; page.on('pageerror', e => errs.push(String(e))); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    const slow = +(arg('--cpu') || 1); if (slow > 1) { const cdp = await page.context().newCDPSession(page); await cdp.send('Emulation.setCPUThrottlingRate', { rate: slow }); }
    await page.goto(`http://127.0.0.1:${port}/index.html?model=/trial/&ort=/ort/`); await page.waitForTimeout(300);
    const before = { renderer_rss: bpid ? rendererRss(bpid) : null, served: Object.assign({}, served) };
    await page.evaluate(() => { location.search = '?model=/trial/&ort=/ort/&auto=1'; });
    await page.waitForFunction(() => window.__ftTrial && window.__ftTrial.done, null, { timeout: 30 * 60 * 1000 });
    const R = await page.evaluate(() => window.__ftTrial); const after = { renderer_rss: bpid ? rendererRss(bpid) : null };
    const gz = f => { try { return zlib.gzipSync(fs.readFileSync(f), { level: 6 }).length; } catch (e) { return null; } };
    const dl = Object.entries(served).filter(([u]) => /\/(trial|ort)\//.test(u)).map(([u, b]) => ({ url: u, bytes: b, gzip: gz(u.startsWith('/trial/') ? path.join(TRIAL, u.slice(7)) : path.join(ORT, u.slice(5))) }));
    const rep = { when: new Date().toISOString(), chromium: browser.version(), page_error: R.error, errors: errs, load: R.load, compare: R.compare,
      download: { files: dl, bytes: dl.reduce((a, x) => a + x.bytes, 0), gzip: dl.reduce((a, x) => a + (x.gzip || 0), 0), before_load_bytes: Object.entries(before.served).filter(([u]) => /\/(trial|ort)\//.test(u)).length },
      memory: { renderer_rss_before_load: before.renderer_rss, renderer_rss_after_200: after.renderer_rss, js_heap_after: R.compare ? R.compare.heap_bytes_after : null } };
    const o = arg('--out'); if (o) fs.writeFileSync(o, JSON.stringify(rep, null, 1));
    console.log(JSON.stringify(rep, null, 1));
    process.exitCode = R.error ? 1 : (R.compare && R.compare.equal ? 0 : 3);
  } catch (e) { console.error('FAIL', e); process.exitCode = 2; }
  finally { if (browser) await browser.close(); server.close(); }
});
