#!/usr/bin/env node
/**
 * minify_app.js IN OUT | --check — the hosted copy's code (app-<hash>.js) minified with terser (v372-SEC). Called by tools/pubsplit.py when
 * QISSA_MINIFY=1 (tools/build_site.sh sets it by default, so the Pages site and tools/web_release.py's bundle ship it minified),
 * BEFORE the file's content hash is taken — the name stays one name, one content.
 *
 * terser (BSD-2-Clause) is a build tool only; nothing of it reaches the site. It is found, in order, at
 *   $QISSA_TERSER            the folder `npm i --prefix DIR terser@5` made (DIR), or the terser package folder itself
 *   arabic-app/node_modules  (`npm i --no-save terser@5` in arabic-app), then NODE_PATH
 * and the build FAILS when it is not found: a build that asked for minified code never ships the readable one silently.
 *
 * The settings are the safe ones for this code base (see OPTIONS): comments out (one /*! rights line kept), local names mangled,
 * NO top-level mangling or dropping (the page's classes and functions are globals that the page's inline scripts, the data files,
 * the event wiring and the tests call by name: DabtEngine, openStory, __qissaBodies341 …), class and function names kept (the code
 * may read .name), no `unsafe` option, no source map. After the minify this script proves the top-level names of the output equal
 * the input's, and fails otherwise.
 */
const fs = require('fs'), path = require('path');

const PREAMBLE = '/*! Qissa — Copyright © 2026 Mehmet Beyazıt Mete. All rights reserved. No licence is granted to copy, modify, ' +
  'distribute or use this code except as the owner permits in writing. */';

const OPTIONS = {
  ecma: 2020,                 // terser's highest output level; the code is ES2022 (static class fields), which terser passes through as written
  module: false,              // a classic script sharing one global scope with the page and the data files
  toplevel: false,            // never rename or drop a top-level name
  keep_classnames: true,
  keep_fnames: true,
  sourceMap: false,
  compress: {
    ecma: 2020, module: false, toplevel: false, keep_classnames: true, keep_fnames: true,
    keep_fargs: true,         // a function's .length stays what it was
    unsafe: false, unsafe_arrows: false, unsafe_comps: false, unsafe_Function: false, unsafe_math: false, unsafe_symbols: false,
    unsafe_methods: false, unsafe_proto: false, unsafe_regexp: false, unsafe_undefined: false,
    drop_console: false, passes: 1,
  },
  mangle: { toplevel: false, keep_classnames: true, keep_fnames: true, eval: false, properties: false },
  format: { comments: false, preamble: PREAMBLE, ecma: 2020, ascii_only: false },
};

function findTerser() {
  const tried = [], env = process.env.QISSA_TERSER;
  const cand = [];
  if (env) cand.push(path.join(env, 'node_modules', 'terser'), env);
  cand.push(path.join(__dirname, '..', 'node_modules', 'terser'));
  for (const p of (process.env.NODE_PATH || '').split(path.delimiter).filter(Boolean)) cand.push(path.join(p, 'terser'));
  for (const c of cand) {
    tried.push(c);
    if (!fs.existsSync(path.join(c, 'package.json'))) continue;
    const pkg = JSON.parse(fs.readFileSync(path.join(c, 'package.json'), 'utf8'));
    if (pkg.name !== 'terser') continue;
    if (!/^5\./.test(pkg.version)) throw new Error('terser 5 is needed, found ' + pkg.version + ' at ' + c);
    return { terser: require(c), version: pkg.version, dir: c };
  }
  throw new Error('terser not found (QISSA_MINIFY=1 asks for the minified code). Install it outside the repository, e.g.\n' +
    '  npm i --prefix /some/dir terser@5   and set QISSA_TERSER=/some/dir\n' +
    'or build unminified on purpose with QISSA_MINIFY=0. Looked in:\n  ' + tried.join('\n  '));
}

// the names a classic script declares at its top level (function, class, var/let/const — destructuring included)
function topNames(acorn, code) {
  const ast = acorn.parse(code, { ecmaVersion: 'latest', sourceType: 'script' }), out = new Set();
  const pat = p => {
    if (!p) return;
    if (p.type === 'Identifier') out.add(p.name);
    else if (p.type === 'ObjectPattern') p.properties.forEach(q => pat(q.type === 'RestElement' ? q.argument : q.value));
    else if (p.type === 'ArrayPattern') p.elements.forEach(pat);
    else if (p.type === 'AssignmentPattern') pat(p.left);
    else if (p.type === 'RestElement') pat(p.argument);
  };
  for (const n of ast.body) {
    if ((n.type === 'FunctionDeclaration' || n.type === 'ClassDeclaration') && n.id) out.add(n.id.name);
    else if (n.type === 'VariableDeclaration') n.declarations.forEach(d => pat(d.id));
  }
  return out;
}

async function main() {
  const [inp, outp] = process.argv.slice(2);
  if (inp === '--check') { const f = findTerser(); console.log('terser ' + f.version + ' at ' + f.dir); return; }   // pubsplit asks first, before any work
  if (!inp || !outp) { console.error('usage: minify_app.js IN OUT | --check'); process.exit(2); }
  const { terser, version, dir } = findTerser();
  const src = fs.readFileSync(inp, 'utf8');
  const t0 = Date.now();
  const r = await terser.minify(src, OPTIONS);
  if (!r || typeof r.code !== 'string' || !r.code.length) throw new Error('terser returned no code');
  if (/sourceMappingURL/.test(r.code)) throw new Error('a source-map reference survived the minify');
  const acorn = require(require.resolve('acorn', { paths: [dir] }));
  const a = topNames(acorn, src), b = topNames(acorn, r.code);
  const lost = [...a].filter(x => !b.has(x)), extra = [...b].filter(x => !a.has(x));
  if (lost.length || extra.length) throw new Error('top-level names changed: lost ' + lost.slice(0, 20).join(',') + ' / new ' + extra.slice(0, 20).join(','));
  fs.writeFileSync(outp, r.code, 'utf8');
  console.error(`minify_app: terser ${version}, ${src.length} → ${r.code.length} chars, ${a.size} top-level names kept, ${((Date.now() - t0) / 1000).toFixed(1)} s`);
}

if (require.main === module) main().catch(e => { console.error('minify_app: FAILED — ' + (e && e.message || e)); process.exit(1); });
module.exports = { OPTIONS, PREAMBLE, topNames, findTerser };
