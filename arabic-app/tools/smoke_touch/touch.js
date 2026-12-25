// touch.js (v377-SUI) — which files of the repository each check of the smoke suite reads. Preloaded (NODE_OPTIONS=--require), it changes nothing
// in the suite: it notes the paths given to fs in the suite's process and, through SMOKE_TOUCH_KIDS, in the node and python processes a check
// starts (python: sitecustomize.py in this folder). One line of JSON a check in SMOKE_TOUCH/<shard>.jsonl. tools/smoke_affected.py --record runs it.
const fs = require('fs'), path = require('path'), ROOT = path.resolve(__dirname, '..', '..');
const suite = /smoke_test\.js$/.test(process.argv[1] || ''), dir = process.env.SMOKE_TOUCH, seen = new Set(), raw = { app: fs.appendFileSync, read: fs.readFileSync, write: fs.writeFileSync };
const rel = p => { try { if (p && p.href) p = require('url').fileURLToPath(p); if (typeof p !== 'string') return null; const r = path.relative(ROOT, path.resolve(p)); return !r || r.startsWith('..') || r.startsWith('node_modules') ? null : r; } catch (e) { return null; } };
const note = (p, d) => { const r = rel(p); if (r) seen.add(d ? r + '/' : r); };
for (const k of ['readFileSync', 'openSync', 'createReadStream', 'readFile', 'open', 'existsSync', 'statSync', 'copyFileSync', 'cpSync']) { const o = fs[k]; if (o) fs[k] = function (p) { note(p); return o.apply(this, arguments); }; }
for (const k of ['readdirSync', 'readdir', 'opendirSync']) { const o = fs[k]; if (o) fs[k] = function (p) { note(p, true); return o.apply(this, arguments); }; }
{ const M = require('module'), o = M._extensions['.js']; M._extensions['.js'] = function (m, f) { note(f); return o.apply(this, arguments); }; const j = M._extensions['.json']; M._extensions['.json'] = function (m, f) { note(f); return j.apply(this, arguments); }; }
if (suite && dir) {
  const id = process.env.SMOKE_SPEED === 'only' ? 'speed' : (process.env.SMOKE_SHARD || 'all').split('/')[0], out = path.join(dir, id + '.jsonl'), kids = path.join(dir, id + '.kids');
  raw.write(out, ''); raw.write(kids, ''); process.env.SMOKE_TOUCH_KIDS = kids; process.env.PYTHONPATH = __dirname + (process.env.PYTHONPATH ? path.delimiter + process.env.PYTHONPATH : '');
  { const cp = require('child_process'); for (const k of ['execSync', 'execFileSync', 'spawnSync', 'spawn', 'exec', 'execFile']) { const o = cp[k]; cp[k] = function (c, a) {   // a child without this process's environment, or git (its answer is the history's): told by name
    const s = String(c) + ' ' + (Array.isArray(a) ? a.join(' ') : ''), op = [...arguments].find(x => x && typeof x === 'object' && !Array.isArray(x)); if (/^git\b/.test(s)) seen.add('<git>'); if (op && op.env && !op.env.SMOKE_TOUCH_KIDS) seen.add('<unseen child>'); return o.apply(this, arguments); }; } }
  const log = console.log; console.log = (...a) => { if (a[0] === 'PASS' || a[0] === 'FAIL') { for (const l of raw.read(kids, 'utf8').split('\n')) if (l) { const d = l.endsWith('/'), r = rel(l); if (r) seen.add(d ? r + '/' : r); } raw.write(kids, '');
    raw.app(out, JSON.stringify({ name: a[1], files: [...seen].sort() }) + '\n'); seen.clear(); } return log.apply(console, a); };
} else if (process.env.SMOKE_TOUCH_KIDS) process.on('exit', () => { try { raw.app(process.env.SMOKE_TOUCH_KIDS, [...seen].map(r => path.join(ROOT, r) + (r.endsWith('/') ? '/' : '')).join('\n') + '\n'); } catch (e) {} });
