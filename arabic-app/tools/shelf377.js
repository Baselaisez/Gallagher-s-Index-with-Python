// v377-SUI — the shelf read ONCE per process, for the checks that read it over and over (tools/smoke_test.js; CLAUDE.md «v377-SUI»).
// 27 checks ask SentenceAnalyzer.analyze + Murib.line about the same 8,000 sentences. Shelf377 runs in the suite's main page (never in the
// app): Shelf377.rows(text) stands for SentenceAnalyzer.analyze(text), Shelf377.line(rows, i).ar for Murib.line(rows, i).ar, and a check that
// uses them ends its page code with `return Shelf377.done(result)`.
//   · a check gets its OWN copy of the rows (every own field, the nested objects by reference: an engine may compare them by identity);
//     the lines are read once, on a reading no check can touch, and kept as text;
//   · a nested object changed since the reading → that sentence is read again (`healed`), as every check did before;
//   · every 40th reuse is read again from nothing, rows and lines; a difference fails the check in done(). So does a switch a check left on;
//   · only for a check that sets no switch, table or counter first. v345's «roles against the authored lines» always reads fresh.
// (v491-SPD) Nothing is shared unless SMOKE_SHARE=1: the calls go straight to the engine in the check's own order (SMOKE_FRESH=1 says the same and wins). SMOKE_SHELF_SUM=1: `SUM377` per check — a
// checksum over every row and every line it was given; the two runs must print the same sums (tools/shelf377.js --test: the helper's own test).
// SMOKE_SHELF_SAMPLE=k, with the sums: every k-th sentence only, for a proof in minutes — the checks' floors then fail and only the sums count.
const install = ({ fresh, sample }) => {
  const EVERY = 40, E = new Map(), OWN = new WeakMap(), n = { made: 0, used: 0, audited: 0, healed: 0, lined: 0 }; let bad = [], sum = 0, count = 0;
  const analyze = t => SentenceAnalyzer.analyze(t), text = L => L && L.ar;
  const print = r => JSON.stringify(r, (k, v) => typeof v === 'function' ? 'ƒ' : v === undefined ? '∅' : v);
  const copy = rows => { const o = rows.map(r => r && typeof r === 'object' ? Object.create(Object.getPrototypeOf(r), Object.getOwnPropertyDescriptors(r)) : r);
    for (const k of Reflect.ownKeys(rows)) if (k !== 'length' && !/^\d+$/.test(String(k))) Object.defineProperty(o, k, Object.getOwnPropertyDescriptor(rows, k)); return o; };
  const lines = rows => rows.map((_, i) => { try { return { ar: text(Murib.line(rows, i)) }; } catch (e) { return { err: e }; } });
  const read = t => { const rows = analyze(t); n.made++; let p = null; try { p = Array.isArray(rows) ? print(rows) : null; } catch (e) { p = null; } return { rows, p, L: null }; };
  const add = s => { if (Shelf377.sums) { count++; for (let i = 0; i < s.length; i++) sum = (Math.imul(sum, 31) + s.charCodeAt(i)) | 0; } };
  const audit = (t, e) => { n.audited++; const f = analyze(t); let what = print(f) !== e.p ? 'the rows' : ''; if (!what && e.L) { const g = lines(f), k = g.findIndex((x, i) => x.ar !== e.L[i].ar || !x.err !== !e.L[i].err); if (k >= 0) what = 'the line of word ' + (k + 1); }
    if (what) bad.push('«' + t + '»: ' + what); };
  const Shelf377 = window.Shelf377 = { n, sums: false,
    rows(t){ if (sample > 1) { let h = 7; for (let i = 0; i < t.length; i++) h = (h * 31 + t.charCodeAt(i)) >>> 0; if (h % sample) return []; }
      if (fresh) { const e = read(t); add(t + e.p); return e.rows; }
      let e = E.get(t); if (e && e.p !== null) { n.used++; if (print(e.rows) !== e.p) { n.healed++; e = null; } else if (n.used % EVERY === 0) audit(t, e); }
      if (!e || e.p === null) E.set(t, e = read(t)); if (e.p === null) { add(t + e.p); return e.rows; }   // a reading that cannot be told apart is never shared
      const own = copy(e.rows); OWN.set(own, { t, e }); add(t + e.p); return own; },
    line(rows, i){ const o = fresh ? null : OWN.get(rows); let L;
      if (!o || !(i in o.e.rows)) L = { ar: text(Murib.line(rows, i)) };
      else { if (!o.e.L) { n.lined++; o.e.L = lines(copy(o.e.rows)); } L = o.e.L[i]; if (L.err) throw L.err; }
      add(i + String(L.ar)); return { ar: L.ar, get en(){ throw new Error('Shelf377 keeps the Arabic line only'); }, get tr(){ throw new Error('Shelf377 keeps the Arabic line only'); } }; },
    done(x){ const b = bad; bad = []; if (b.length) throw new Error('(v377-SUI) the shared reading is not what a fresh reading says — ' + b.length + ': ' + b.slice(0, 3).join(' · ')); return x; },
    take(){ const o = { sum: (sum >>> 0).toString(16), count, ...n }; sum = 0; count = 0; return o; } };
};
module.exports = { install };

if (require.main === module && process.argv.includes('--test')) {
  const assert = require('assert'); const T = ['a b', 'c d e', 'f'], table = { x: 1 };
  const world = () => { const w = { calls: 0, lines: 0, off: false, shift: 0 }; global.window = {};
    global.SentenceAnalyzer = { analyze: t => { w.calls++; const r = t.split(' ').map(x => ({ w: x, cell: table, u: undefined, tag: w.off ? 'off' : 'on' })); r.extra = 7; return r; } };
    global.Murib = { line: (r, i) => { w.lines++; if (r[i].w === 'e') throw new Error('no line'); r[i].read = 1; return { ar: r[i].w + r[i].tag + w.shift, en: 'x' }; } }; return w; };
  const walk = S => { const o = []; for (const t of T) { const r = S.rows(t); r.forEach((x, i) => { let l; try { l = S.line(r, i).ar; } catch (e) { l = 'E'; } o.push(x.w + l); }); } return o.join('|'); };
  let w = world(); install({}); let S = window.Shelf377; S.sums = true; const a = walk(S), sa = S.take(), b = walk(S), sb = S.take(); assert.equal(a, b); assert.equal(sa.sum, sb.sum); assert.equal(w.calls, 3); assert.equal(w.lines, 6);
  const r = S.rows('a b'); assert(r.extra === 7 && r[0].cell === table && 'u' in r[0]); r[0].w = 'zz'; r.push(1); assert.equal(S.rows('a b')[0].w, 'a'); assert.equal(S.rows('a b').length, 2); assert.throws(() => S.line(r, 0).en);
  w = world(); install({ fresh: true }); S = window.Shelf377; S.sums = true; assert.equal(walk(S), a); assert.equal(S.take().sum, sa.sum); walk(S); assert.equal(w.calls, 6);   // unshared: the same answers, the same sum
  for (const fault of [w => { w.off = true; }, w => { w.shift = 1; }]) { w = world(); install({}); S = window.Shelf377; walk(S); fault(w); let f = 0; for (let k = 0; k < 41; k++) { walk(S); try { S.done(1); } catch (e) { f++; } } assert(f >= 3, 'a leftover switch goes unseen'); }
  w = world(); install({}); S = window.Shelf377; walk(S); table.x = 2; assert.equal(S.rows('a b')[0].cell.x, 2); assert.equal(S.n.healed, 1); table.x = 1;
  console.log('shelf377: shared and fresh say the same; own copies; a switch left on, a changed line and a changed table are seen');
}
