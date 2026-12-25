#!/usr/bin/env node
/* stored_br.js SITE OUT (v375-WEB, step B) — the STORED FORM of a finished bundle: OUT gets, for every hashed file reader.html names (not the stories'
   own small ones), the same content at Brotli 11 under a name of its own, app-<h>.b.js / data/x-<h>.b.js / data/x-<h>.b.bin, and a reader.html and an
   index.html that name those (index.html: the smaller «~N MB»). SITE is not touched: it is whole without OUT. tools/deploy_upload.sh sends OUT only when
   the host has proved on two of these files that it gives them back byte for byte under one «Content-Encoding: br» (the rule is in .htaccess, on
   the .b. names only); otherwise SITE goes up alone. The host compresses at Brotli's lowest setting (the 22 Dec log); these are 40 % smaller.
   A stored script begins with the comment b375 and ends with a line that says it ran; a stored .bin is the packs' text itself (Q375 …), Brotli instead of gzip: by
   these marks the page and the worker see a header lost or doubled on the way, and take the plain name (Pack375, sw.js). */
const fs = require('fs'), path = require('path'), zlib = require('zlib'), c = zlib.constants, br = require('util').promisify(zlib.brotliCompress), { host } = require('./site_size.js');
const [SITE, OUT] = process.argv.slice(2); if (!SITE || !OUT) { console.error('usage: stored_br.js SITE OUT'); process.exit(2); }
(async () => { const t0 = Date.now(), html = fs.readFileSync(path.join(SITE, 'reader.html'), 'utf8'), RE = /(["'])((?:data\/(?!o\d)[a-z]\d+|app)-[0-9a-f]{10})\.(js|bin)\1/g, names = [...new Set([...html.matchAll(RE)].map(m => m[2] + '.' + m[3]))];
  if (!names.some(n => n.endsWith('.bin'))) { console.error('stored_br: the bundle has no packed files (QISSA_PACK=0)'); process.exit(3); }
  fs.mkdirSync(path.join(OUT, 'data'), { recursive: true }); let sum = 0, was = 0;
  await Promise.all(names.map(async n => { let b = fs.readFileSync(path.join(SITE, n)); const m = n.replace(/\.(js|bin)$/, '.b.$1'); const h = /\.bin$/.test(n) ? b.length : await host(b); was += h;
    if (/\.bin$/.test(n)) b = zlib.gunzipSync(b); else b = Buffer.concat([Buffer.from('/*b375*/'), b, Buffer.from(`\n;(window.__b375=window.__b375||{})[${JSON.stringify(m)}]=1;\n`)]);
    const z = await br(b, { params: { [c.BROTLI_PARAM_QUALITY]: 11, [c.BROTLI_PARAM_LGWIN]: 22, [c.BROTLI_PARAM_SIZE_HINT]: b.length } }); if (!zlib.brotliDecompressSync(z).equals(b)) throw new Error(n); sum += z.length; fs.writeFileSync(path.join(OUT, m), z); }));
  const page = html.replace(RE, '$1$2.b.$3$1'); fs.writeFileSync(path.join(OUT, 'reader.html'), page); const mb = Math.round((sum + await host(Buffer.from(page))) / 1e6);
  fs.writeFileSync(path.join(OUT, 'index.html'), fs.readFileSync(path.join(SITE, 'index.html'), 'utf8').replace(/\(~\d+ MB\)/g, `(~${mb} MB)`));
  console.log(`stored form: ${names.length} files, ${sum} bytes (plain on the host: ${was}); full visit ~${mb} MB; ${((Date.now() - t0) / 1000).toFixed(1)} s`); })().catch(e => { console.error('stored_br: ' + e); process.exit(1); });
