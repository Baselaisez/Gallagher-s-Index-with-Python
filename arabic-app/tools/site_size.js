#!/usr/bin/env node
/* site_size.js SITE [--stamp index.html] [--json] (v375-WEB) — what a full visit costs on the owner's host: every file the page names (without the stories'
   own small files), .bin and stored copies as they are, text at Brotli quality 0 in pieces of 16,384 bytes — the setting whose sizes fit the 22 Dec
   deploy log within 1 % (app 1,988,815 for 1,975,860; reader.html 147,964 for 148,357). --stamp writes the figure into the page's «(~N MB)». */
const fs = require('fs'), path = require('path'), zlib = require('zlib'), c = zlib.constants;
const host = b => new Promise((ok, no) => { let n = 0; const e = zlib.createBrotliCompress({ params: { [c.BROTLI_PARAM_QUALITY]: 0, [c.BROTLI_PARAM_LGWIN]: 18 } }); e.on('data', d => { n += d.length; }); e.on('end', () => ok(n)); e.on('error', no);
  (async () => { for (let i = 0; i < b.length; i += 16384) { e.write(b.subarray(i, i + 16384)); await new Promise(r => e.flush(c.BROTLI_OPERATION_FLUSH, r)); } e.end(); })(); });
module.exports = { host };
if (require.main === module) (async () => { const site = process.argv[2], html = fs.readFileSync(path.join(site, 'reader.html'), 'utf8'), at = process.argv.indexOf('--stamp');
  const names = ['reader.html', ...new Set([...html.matchAll(/["']((?:data\/(?!o\d)[a-z]\d+|app)-[0-9a-f]{10}(?:\.b)?\.(?:js|bin)|fonts\/[a-z0-9-]+\.woff2)["']/g)].map(m => m[1]))], o = {}; let sum = 0;
  for (const n of names) { const b = fs.readFileSync(path.join(site, n)); o[n] = /\.bin$|\.b\.js$|\.woff2$/.test(n) ? b.length : await host(b); sum += o[n]; }
  const mb = Math.round(sum / 1e6); if (at > 0) { const f = process.argv[at + 1], t = fs.readFileSync(f, 'utf8'); if (!/\(~\d+ MB\)/.test(t)) { console.error('site_size: no «(~N MB)» in ' + f); process.exit(1); } fs.writeFileSync(f, t.replace(/\(~\d+ MB\)/g, `(~${mb} MB)`)); }
  console.log(process.argv.includes('--json') ? JSON.stringify({ sum, files: o }) : `full visit ${sum} bytes on the host (~${mb} MB), ${names.length} files`); })();
