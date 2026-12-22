#!/usr/bin/env node
/* split_code.js (v374-WEB) — the hosted copy's code in two parts: the CORE (what the door, the onboarding and a story's reading run) and the LATE
   files (the grammar engines, the labs, the games), which the reader fetches after the first story. Only pubsplit.py calls it, under QISSA_CODESPLIT
   (build_site.sh sets it); prototype/reader.html stays one file, and the APK is built from the whole code.

     node tools/split_code.js IN.js OUTDIR [tools/code_split.json] [parts=3]      → core.js, late1.js …

   Nothing is rewritten: whole top-level statements are moved, in their order. tools/code_split.json lists the names that may be late — measured, not
   guessed: tools/split_measure.js runs the first pages under V8's coverage and closes the used set over every name a used function reads. A name the
   list does not know (code newer than the measurement) stays in the core, so an old list costs bytes, never correctness; what the core needs while it
   loads is kept there whatever the list says (printed as «kept in the core»). Measure again when the core has grown: tools/web_launch_test.js holds
   its size to a budget and taps the core's own controls with the late files held back.

   In the core every late name stands on window as a trap: reading it answers undefined and writes the name into __lateMiss374, so a hole is seen by
   the tests; the late files define the names over the traps, and the last one takes the leftovers away (__lateOpen374).
   The interface strings no core page shows ride at the top of the first late file. */
const fs = require('fs'), path = require('path');

/* ---------- a small scope resolver: for one top-level statement, the TOP-LEVEL names it reads or writes, each with its position and whether it runs
   when the statement runs (eager) or only when a function in it is called (lazy). A name declared in an inner scope is not reported. */
function walkRefs(node, tops, emit){
  const KEYS = new Map();
  const kids = n => { let k = KEYS.get(n.type); if (!k) { k = Object.keys(n).filter(x => x !== 'type' && x !== 'start' && x !== 'end'); KEYS.set(n.type, k); } return Object.keys(n).filter(x => x !== 'type' && x !== 'start' && x !== 'end'); };
  const pat = (p, out) => { if (!p) return; if (p.type === 'Identifier') out.add(p.name); else if (p.type === 'ObjectPattern') p.properties.forEach(q => pat(q.type === 'RestElement' ? q.argument : q.value, out)); else if (p.type === 'ArrayPattern') p.elements.forEach(e => pat(e, out)); else if (p.type === 'AssignmentPattern') pat(p.left, out); else if (p.type === 'RestElement') pat(p.argument, out); };
  const FN = /^(FunctionDeclaration|FunctionExpression|ArrowFunctionExpression)$/;
  const hoist = (n, out) => { if (!n || typeof n !== 'object') return; if (Array.isArray(n)) { n.forEach(x => hoist(x, out)); return; } if (!n.type) return;
    if (FN.test(n.type) || n.type === 'ClassDeclaration' || n.type === 'ClassExpression') return; if (n.type === 'VariableDeclaration' && n.kind === 'var') n.declarations.forEach(d => pat(d.id, out)); for (const k of kids(n)) hoist(n[k], out); };
  const lexical = (body, out) => { for (const s of body) { if (s.type === 'VariableDeclaration' && s.kind !== 'var') s.declarations.forEach(d => pat(d.id, out)); else if ((s.type === 'FunctionDeclaration' || s.type === 'ClassDeclaration') && s.id) out.add(s.id.name); } };
  const bound = (name, sc) => { for (let s = sc; s; s = s.up) if (s.names.has(name)) return true; return false; };
  const ref = (n, sc, fn, w) => { if (tops.has(n.name) && !bound(n.name, sc)) emit(n.name, n.start, fn, w); };
  const fnode = (n, sc, fn, inv) => { const names = new Set(); n.params.forEach(p => pat(p, names)); if (n.type !== 'ArrowFunctionExpression') names.add('arguments'); if (n.type === 'FunctionExpression' && n.id) names.add(n.id.name);
    if (n.body.type === 'BlockStatement') { hoist(n.body.body, names); lexical(n.body.body, names); } const s2 = { names, up: sc }, f2 = inv ? fn : n; n.params.forEach(p => go(p, s2, f2, 'pat')); if (n.body.type === 'BlockStatement') n.body.body.forEach(x => go(x, s2, f2)); else go(n.body, s2, f2); };
  const go = (n, sc, fn, mode) => { if (!n || typeof n !== 'object') return; if (Array.isArray(n)) { n.forEach(x => go(x, sc, fn, mode)); return; } if (!n.type) return;
    switch (n.type) {
      case 'Identifier': if (mode !== 'pat') ref(n, sc, fn, false); return;
      case 'MemberExpression': go(n.object, sc, fn); if (n.computed) go(n.property, sc, fn); return;
      case 'Property': if (n.computed) go(n.key, sc, fn); if (n.method || (n.kind && n.kind !== 'init')) n.value.m0 = n.start; go(n.value, sc, fn, mode); return;
      case 'PropertyDefinition': if (n.computed) go(n.key, sc, fn); go(n.value, sc, n.static ? fn : n); return;
      case 'MethodDefinition': if (n.computed) go(n.key, sc, fn); n.value.m0 = n.start;   /* a method's range in V8's coverage starts at its name, acorn's function at its «(» */
        go(n.value, sc, fn); return;
      case 'StaticBlock': { const names = new Set(); hoist(n.body, names); lexical(n.body, names); const s2 = { names, up: sc }; n.body.forEach(x => go(x, s2, fn)); return; }
      case 'LabeledStatement': go(n.body, sc, fn); return;
      case 'BreakStatement': case 'ContinueStatement': return;
      case 'AssignmentPattern': go(n.left, sc, fn, mode); go(n.right, sc, fn); return;
      case 'AssignmentExpression': case 'UpdateExpression': { const t = n.left || n.argument; if (t.type === 'Identifier') ref(t, sc, fn, true); else if (/Pattern$/.test(t.type)) { const o = new Set(); pat(t, o); o.forEach(x => ref({ name: x, start: t.start }, sc, fn, true)); go(t, sc, fn, 'pat'); } else go(t, sc, fn); if (n.right) go(n.right, sc, fn); return; }
      case 'FunctionDeclaration': case 'FunctionExpression': case 'ArrowFunctionExpression': fnode(n, sc, fn, false); return;
      case 'CallExpression': case 'NewExpression': { let c = n.callee; if (FN.test(c.type)) fnode(c, sc, fn, true); else if (c.type === 'MemberExpression' && /^(call|apply)$/.test(c.property.name || '') && FN.test(c.object.type)) fnode(c.object, sc, fn, true); else go(c, sc, fn);
        /* a function handed to a call that runs at load runs at load too (forEach, map, Object.assign's factories) — unless the callee only keeps it for later */
        const LATER = /^(addEventListener|setTimeout|setInterval|requestAnimationFrame|requestIdleCallback|then|catch|finally|add|observe|MutationObserver|IntersectionObserver|ResizeObserver)$/, cn = c.type === 'Identifier' ? c.name : c.type === 'MemberExpression' ? c.property.name || '' : '';
        n.arguments.forEach(a => FN.test(a.type) && fn === null && !LATER.test(cn) ? fnode(a, sc, fn, true) : go(a, sc, fn)); return; }
      case 'ClassDeclaration': case 'ClassExpression': { const s2 = { names: new Set(n.type === 'ClassExpression' && n.id ? [n.id.name] : []), up: sc }; go(n.superClass, sc, fn); n.body.body.forEach(x => go(x, s2, fn)); return; }
      case 'BlockStatement': { const names = new Set(); lexical(n.body, names); const s2 = { names, up: sc }; n.body.forEach(x => go(x, s2, fn)); return; }
      case 'ForStatement': case 'ForInStatement': case 'ForOfStatement': { const names = new Set(), d = n.init || n.left; if (d && d.type === 'VariableDeclaration' && d.kind !== 'var') d.declarations.forEach(x => pat(x.id, names)); const s2 = { names, up: sc };
        if (n.left) { if (n.left.type === 'Identifier') ref(n.left, s2, fn, true); else go(n.left, s2, fn, 'decl'); } for (const k of ['init', 'test', 'update', 'right', 'body']) go(n[k], s2, fn); return; }
      case 'SwitchStatement': { const names = new Set(); n.cases.forEach(c => lexical(c.consequent, names)); const s2 = { names, up: sc }; go(n.discriminant, sc, fn); n.cases.forEach(c => { go(c.test, s2, fn); c.consequent.forEach(x => go(x, s2, fn)); }); return; }
      case 'CatchClause': { const names = new Set(); pat(n.param, names); go(n.body, { names, up: sc }, fn); return; }
      case 'VariableDeclarator': go(n.id, sc, fn, 'pat'); go(n.init, sc, fn); return;
      default: for (const k of kids(n)) go(n[k], sc, fn, mode === 'pat' ? 'pat' : undefined); } };
  go(node, null, null);
}
const declared = n => { const out = new Set(), pat = p => { if (!p) return; if (p.type === 'Identifier') out.add(p.name); else if (p.type === 'ObjectPattern') p.properties.forEach(q => pat(q.type === 'RestElement' ? q.argument : q.value)); else if (p.type === 'ArrayPattern') p.elements.forEach(pat); else if (p.type === 'AssignmentPattern') pat(p.left); else if (p.type === 'RestElement') pat(p.argument); };
  if ((n.type === 'FunctionDeclaration' || n.type === 'ClassDeclaration') && n.id) out.add(n.id.name); else if (n.type === 'VariableDeclaration') n.declarations.forEach(d => pat(d.id)); return [...out]; };
const loadAcorn = () => { const { findTerser } = require('./minify_app.js'); return require(require.resolve('acorn', { paths: [findTerser().dir] })); };

/* the interface's string tables: «const L = { en: {…}, tr: {…} }» and every «Object.assign(L.en | L.tr, {…})» statement: { i (statement), lang, props: [{ key, start, end }] } */
function stringTables(S){
  const out = [], take = (i, lang, o) => out.push({ i, lang, o, props: o.properties.map(p => ({ key: p.key && (p.key.name || p.key.value), start: p.start, end: p.end })) });
  S.forEach((n, i) => {
    if (n.type === 'VariableDeclaration' && n.declarations[0].id.name === 'L' && n.declarations[0].init.type === 'ObjectExpression') n.declarations[0].init.properties.forEach(p => { if (p.value.type === 'ObjectExpression') take(i, p.key.name, p.value); });
    const c = n.type === 'ExpressionStatement' && n.expression.type === 'CallExpression' ? n.expression : null, a = c && c.arguments;
    if (c && c.callee.type === 'MemberExpression' && c.callee.object.name === 'Object' && c.callee.property.name === 'assign' && a.length === 2 && a[0].type === 'MemberExpression' && a[0].object.name === 'L' && a[1].type === 'ObjectExpression') take(i, a[0].property.name, a[1]);
  });
  return out;
}

/* a statement that reaches the globals by name («["openWord", …].forEach(fn => { window[fn] = … })») uses every top-level name it spells: those are eager too */
function spelled(n, tops){
  const lits = new Set(); let byName = false;
  (function go(x){ if (!x || typeof x !== 'object') return; if (Array.isArray(x)) return x.forEach(go); if (!x.type) return;
    if (x.type === 'MemberExpression' && x.computed && x.object.type === 'Identifier' && x.object.name === 'window') byName = true;
    if (x.type === 'Literal' && typeof x.value === 'string' && tops.has(x.value)) lits.add(x.value);
    for (const k in x) if (k !== 'type') go(x[k]); })(n);
  return byName ? [...lits] : [];
}

/* split(src, manifest, parts): { core, late: [text…], names, promoted }. Statement order is kept inside each side; the late side's function declarations
   go first (a file's own functions are hoisted, and one late file may call another's), then the rest in order, cut into «parts» files of about equal size. */
function split(src, manifest, parts){
  const S = loadAcorn().parse(src, { ecmaVersion: 'latest', sourceType: 'script' }).body, tops = new Map(); S.forEach((n, i) => declared(n).forEach(d => tops.set(d, i)));
  const eager = S.map(n => { const s = new Set(); walkRefs(n, tops, (name, pos, fn) => { if (fn === null) s.add(name); }); if (!declared(n).length) spelled(n, tops).forEach(x => s.add(x)); return s; }), listed = new Set(manifest.late), late = new Set(), promoted = [];
  S.forEach((n, i) => { const d = declared(n); if (d.length && d.every(x => listed.has(x))) late.add(i); });
  /* a statement that names nothing (a patch, a listener, a call) goes late when the code it runs at load needs a late name; the core keeps the rest */
  for (let again = true; again;) { again = false; S.forEach((n, i) => { if (late.has(i) || declared(n).length) return; if ([...eager[i]].some(x => late.has(tops.get(x)))) { late.add(i); again = true; } }); }
  /* a named core statement that needs a late name at load keeps it in the core (the list was measured on older code) */
  for (let again = true; again;) { again = false; S.forEach((n, i) => { if (late.has(i)) return; for (const x of eager[i]) if (late.has(tops.get(x))) { late.delete(tops.get(x)); promoted.push(x); again = true; } }); }
  const closed = i => /^(Function|Class)Declaration$|^(Block|If|Try|For|While)/.test(S[i].type) || src[S[i].end - 1] === ';' ? '' : ';', at = i => src.slice(S[i].start, S[i].end) + closed(i), cut = new Set(manifest.strings || []), moved = [], edits = new Map();
  for (const t of stringTables(S)) { const go = t.props.filter(p => cut.has(p.key)); if (!go.length || late.has(t.i)) continue; moved.push(`Object.assign(L.${t.lang}, { ${go.map(p => src.slice(p.start, p.end)).join(', ')} });`);
    const keep = t.props.filter(p => !cut.has(p.key)); if (!edits.has(t.i)) edits.set(t.i, []); edits.get(t.i).push([t.o.start, t.o.end, `{ ${keep.map(p => src.slice(p.start, p.end)).join(',\n')} }`]); }
  const text = i => { let s = at(i); for (const [a, b, r] of (edits.get(i) || []).sort((x, y) => y[0] - x[0])) s = s.slice(0, a - S[i].start) + r + s.slice(b - S[i].start); return s; };
  const ids = S.map((n, i) => i), lateIds = ids.filter(i => late.has(i)), names = lateIds.flatMap(i => declared(S[i])).sort();
  const fns = lateIds.filter(i => S[i].type === 'FunctionDeclaration'), rest = lateIds.filter(i => S[i].type !== 'FunctionDeclaration');
  const list = [...moved, ...fns.map(at), ...rest.map(at)], total = list.reduce((a, x) => a + x.length, 0), files = []; let cur = [], size = 0;
  for (const x of list) { cur.push(x); size += x.length; if (files.length < parts - 1 && size >= total / parts) { files.push(cur); cur = []; size = 0; } } if (cur.length) files.push(cur);
  /* the late names stand on window until their code is in: a read is written down (Late374.miss) and answers undefined, as «typeof» would */
  const trap = `(N => { const M = window.__lateMiss374 = []; for (const k of N) Object.defineProperty(window, k, { configurable: true, get(){ M.push(k); return undefined; }, set(v){ Object.defineProperty(window, k, { value: v, writable: true, configurable: true, enumerable: true }); } });\n` +
    `window.__lateOpen374 = () => { for (const k of N) { const d = Object.getOwnPropertyDescriptor(window, k); if (d && d.get) delete window[k]; } }; })(${JSON.stringify(names)});\n`;
  return { core: trap + ids.filter(i => !late.has(i)).map(text).join('\n') + '\n', late: files.map((f, k) => f.join('\n') + (k === files.length - 1 ? '\nwindow.__lateOpen374();' : '') + '\n'), names, promoted, stats: { statements: S.length, core: S.length - late.size, late: late.size, strings: cut.size } };
}
module.exports = { walkRefs, declared, loadAcorn, stringTables, spelled, split };

if (require.main === module) {
  const [inp, out, list, parts] = process.argv.slice(2);
  if (!inp || !out) { console.error('usage: split_code.js IN OUTDIR [tools/code_split.json] [parts]'); process.exit(2); }
  const r = split(fs.readFileSync(inp, 'utf8'), JSON.parse(fs.readFileSync(list || path.join(__dirname, 'code_split.json'), 'utf8')), +(parts || 3));
  fs.writeFileSync(path.join(out, 'core.js'), r.core); r.late.forEach((t, k) => fs.writeFileSync(path.join(out, `late${k + 1}.js`), t));
  console.error(`split_code: ${r.stats.statements} statements → core ${r.stats.core}, late ${r.stats.late} in ${r.late.length} files; ${r.names.length} late names, ${r.stats.strings} late strings` + (r.promoted.length ? `; kept in the core, needed at load: ${[...new Set(r.promoted)].join(', ')} — run tools/split_measure.js` : ''));
}
