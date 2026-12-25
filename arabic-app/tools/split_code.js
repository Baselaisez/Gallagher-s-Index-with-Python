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

/* (v492-HIZ) THE FLOOR: Safari 15.4 (March 2022: .at()). A lookbehind, in a pattern or in a string that becomes one, and a class's static block came with 16.4; one of them
   anywhere, and an older iPhone gets nothing of the file it stands in. Read from the syntax tree, so a comment may speak of them. The places found. */
function floor492(src){
  const bad = [], say = n => bad.push(src.slice(n.start, n.start + 60).replace(/\s+/g, ' '));
  (function go(n){ if (!n || typeof n !== 'object') return; if (Array.isArray(n)) return n.forEach(go);
    if (n.type === 'StaticBlock' || (n.type === 'Literal' && (n.regex ? /\(\?<[=!]/.test(n.regex.pattern) : typeof n.value === 'string' && /\(\?<[=!]/.test(n.value))) || (n.type === 'TemplateElement' && /\(\?<[=!]/.test(n.value.raw))) say(n);
    for (const k in n) if (k !== 'type') go(n[k]); })(loadAcorn().parse(src, { ecmaVersion: 'latest', sourceType: 'script' }).body);
  return bad;
}
/* does this statement put a style sheet on the page while it loads? Nobody reads its name, so no measurement finds it: such a sheet dresses pages of the first late file, and goes with them */
function styles492(n){ let r = false; (function go(n){ if (r || !n || typeof n !== 'object') return; if (Array.isArray(n)) return n.forEach(go); if (/Function/.test(n.type)) return;
  if (n.type === 'CallExpression') { const c = n.callee; if (/Function/.test(c.type)) { go(c.body); return n.arguments.forEach(go); } if (c.property && c.property.name === 'createElement' && n.arguments[0] && n.arguments[0].value === 'style') { r = true; return; } }
  for (const k in n) if (k !== 'type') go(n[k]); })(n); return r; }
/* split(src, manifest, parts): { core, late: [text…], names, promoted }. Statement order is kept inside each side; the late side's function declarations
   go first (a file's own functions are hoisted, and one late file may call another's), then the rest in order, cut into «parts» files of about equal size. */
function split(src, manifest, parts){
  const old = floor492(src); if (old.length) throw new Error('syntax that Safari before 16.4 cannot read (the whole file would not run there): ' + old.join(' | '));
  const S = loadAcorn().parse(src, { ecmaVersion: 'latest', sourceType: 'script' }).body, tops = new Map(); S.forEach((n, i) => declared(n).forEach(d => tops.set(d, i)));
  const eager = S.map(n => { const s = new Set(); walkRefs(n, tops, (name, pos, fn) => { if (fn === null) s.add(name); }); if (!declared(n).length) spelled(n, tops).forEach(x => s.add(x)); return s; }), listed = new Set(manifest.late), late = new Set(), promoted = [];
  S.forEach((n, i) => { const d = declared(n); if (d.length && d.every(x => listed.has(x))) late.add(i); });
  /* a statement that names nothing (a patch, a listener, a call) goes late when the code it runs at load needs a late name; the core keeps the rest */
  for (let again = true; again;) { again = false; S.forEach((n, i) => { if (late.has(i) || declared(n).length) return; if ([...eager[i]].some(x => late.has(tops.get(x)))) { late.add(i); again = true; } }); }
  /* a named core statement that needs a late name at load keeps it in the core (the list was measured on older code) */
  for (let again = true; again;) { again = false; S.forEach((n, i) => { if (late.has(i)) return; for (const x of eager[i]) if (late.has(tops.get(x))) { late.delete(tops.get(x)); promoted.push(x); again = true; } }); }
  const closed = i => /^(Function|Class)Declaration$|^(Block|If|Try|For|While)/.test(S[i].type) || src[S[i].end - 1] === ';' ? '' : ';', at = i => src.slice(S[i].start, S[i].end) + closed(i), cut = new Set(manifest.strings || []), moved = [], edits = new Map();
  for (const t of stringTables(S)) { const go = t.props.filter(p => cut.has(p.key)); if (!go.length || late.has(t.i)) continue; moved.push({ lang: t.lang, go });
    const keep = t.props.filter(p => !cut.has(p.key)); if (!edits.has(t.i)) edits.set(t.i, []); edits.get(t.i).push([t.o.start, t.o.end, `{ ${keep.map(p => src.slice(p.start, p.end)).join(',\n')} }`]); }
  const text = i => { let s = at(i); for (const [a, b, r] of (edits.get(i) || []).sort((x, y) => y[0] - x[0])) s = s.slice(0, a - S[i].start) + r + s.slice(b - S[i].start); return s; };
  const ids = S.map((n, i) => i), lateIds = ids.filter(i => late.has(i)), names = lateIds.flatMap(i => declared(S[i])).sort();
  /* (v492-HIZ) THE FIRST LATE FILE OPENS THE FIVE PLACES. manifest.first (measured: tools/split_measure.js opens Lessons, Games, Atölye, the deck and the progress page on the
     code alone) names what those pages read; the file holds these statements, what they need while they load, and the strings they spell or read, so the page can stand
     before the other two files are in (Late374.hub). A statement that names nothing (a patch) goes with them when all it reads at load is there; one that must wait holds back
     every later one that touches a name it touches: two patches of one thing keep their order. */
  const one = new Set(), want = new Set(manifest.first || []), lateRefs = i => [...eager[i]].filter(x => late.has(tops.get(x)));
  if (want.size) { lateIds.forEach(i => { if (declared(S[i]).some(x => want.has(x)) || styles492(S[i])) one.add(i); });
    for (let again = true; again;) { again = false; for (const i of [...one]) for (const x of lateRefs(i)) if (!one.has(tops.get(x))) { one.add(tops.get(x)); again = true; } }
    const held = new Set(); for (const i of lateIds) if (!declared(S[i]).length) { const r = lateRefs(i); if (r.length && r.every(x => one.has(tops.get(x)) && !held.has(x))) one.add(i); else r.forEach(x => held.add(x)); } }
  const fns = lateIds.filter(i => !one.has(i) && S[i].type === 'FunctionDeclaration'), rest = lateIds.filter(i => !one.has(i) && S[i].type !== 'FunctionDeclaration');
  const oneIds = [...one].sort((a, b) => a - b), head = [...oneIds.filter(i => S[i].type === 'FunctionDeclaration'), ...oneIds.filter(i => S[i].type !== 'FunctionDeclaration')].map(at), words = new Set(manifest.firstStrings || []); if (one.size) for (const x of head) for (const m of x.matchAll(/[A-Za-z_$][\w$]*/g)) words.add(m[0]);
  const near = moved.map(m => m.go.filter(p => words.has(p.key))), put = (m, go) => go.length ? [`Object.assign(L.${m.lang}, { ${go.map(p => src.slice(p.start, p.end)).join(', ')} });`] : [];
  const list = [...moved.flatMap((m, k) => put(m, m.go.filter(p => !near[k].includes(p)))), ...fns.map(at), ...rest.map(at)], files = []; let cur = [], size = 0;
  if (one.size) { files.push([...moved.flatMap((m, k) => put(m, near[k])), ...head]); parts--; } const base = files.length, total = list.reduce((a, x) => a + x.length, 0);
  for (const x of list) { cur.push(x); size += x.length; if (files.length - base < parts - 1 && size >= total / parts) { files.push(cur); cur = []; size = 0; } } if (cur.length) files.push(cur);
  /* the late names stand on window until their code is in: a read is written down (Late374.miss) and answers undefined, as «typeof» would */
  const trap = `(N => { const M = window.__lateMiss374 = []; for (const k of N) Object.defineProperty(window, k, { configurable: true, get(){ M.push(k); return undefined; }, set(v){ Object.defineProperty(window, k, { value: v, writable: true, configurable: true, enumerable: true }); } });\n` +
    `window.__lateOpen374 = () => { for (const k of N) { const d = Object.getOwnPropertyDescriptor(window, k); if (d && d.get) delete window[k]; } }; })(${JSON.stringify(names)});\n`;
  return { core: trap + ids.filter(i => !late.has(i)).map(text).join('\n') + '\n', late: files.map((f, k) => f.join('\n') + (k === files.length - 1 ? '\nwindow.__lateOpen374();' : '') + `\nwindow.__late492 = ${k + 1};\n`), names, promoted, stats: { statements: S.length, core: S.length - late.size, late: late.size, strings: cut.size, first: one.size } };
}
/* (v492-HIZ) every name and every string of one word the core code spells, comments not counted: pubsplit.py leaves a table it does not find here out of the core slice.
   BODY341.arriveG350 is not counted: it puts the grammar slice's parts into tables, and that slice is asked for after the late code. */
function words492(src){
  const tree = loadAcorn().parse(src, { ecmaVersion: 'latest', sourceType: 'script' }).body, out = new Set();
  (function go(n){ if (!n || typeof n !== 'object') return; if (Array.isArray(n)) return n.forEach(go); if (n.type === 'Property' && n.key && n.key.name === 'arriveG350') return;
    if (n.type === 'Identifier') out.add(n.name); else if (n.type === 'Literal' && typeof n.value === 'string' && /^[\w$]+$/.test(n.value)) out.add(n.value); for (const k in n) if (k !== 'type') go(n[k]); })(tree);
  return [...out].sort();
}
module.exports = { walkRefs, declared, loadAcorn, stringTables, spelled, split, floor492 };

if (require.main === module) {
  const [inp, out, list, parts] = process.argv.slice(2);
  if (!inp || !out) { console.error('usage: split_code.js IN OUTDIR [tools/code_split.json] [parts]'); process.exit(2); }
  const r = split(fs.readFileSync(inp, 'utf8'), JSON.parse(fs.readFileSync(list || path.join(__dirname, 'code_split.json'), 'utf8')), +(parts || 3));
  fs.writeFileSync(path.join(out, 'core.js'), r.core); fs.writeFileSync(path.join(out, 'core_words.json'), JSON.stringify(words492(r.core))); r.late.forEach((t, k) => fs.writeFileSync(path.join(out, `late${k + 1}.js`), t));
  console.error(`split_code: ${r.stats.statements} statements → core ${r.stats.core}, late ${r.stats.late} in ${r.late.length} files; ${r.names.length} late names, ${r.stats.strings} late strings` + (r.stats.first ? `; the first late file: ${r.stats.first} statements, ${Math.round(r.late[0].length / 1024)} KB of text` : '') + (r.promoted.length ? `; kept in the core, needed at load: ${[...new Set(r.promoted)].join(', ')} — run tools/split_measure.js` : ''));
}
