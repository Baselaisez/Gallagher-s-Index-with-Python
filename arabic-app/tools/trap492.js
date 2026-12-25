#!/usr/bin/env node
// tools/trap492.js — the offices the sentence lab gives, against the gold of tools/thl492_class.txt (v492-THL). Reads what tools/coherence492.js --json wrote.
//   node tools/coherence492.js --set class --json /tmp/c.json; node tools/trap492.js /tmp/c.json [--list class|unseen] [--rows]
// «trap» = the 26 sentences of the audit of 25 December (lines marked «#trap» … «#/trap» in the list), passives left out: 36 nouns.
const fs = require("fs"), path = require("path");
function gold(set) { const G = new Map(); let trap = false; for (const l of fs.readFileSync(path.join(__dirname, "thl492_" + set + ".txt"), "utf8").split("\n").map(x => x.trim())) { if (/^#trap/.test(l)) trap = true; else if (/^#\/trap/.test(l)) trap = false;
  if (!l || l[0] === "#") continue; const w = l.split(/\s+/).map(x => x.split("=")); G.set(w.map(x => x[0]).join(" "), { w, trap }); } return G; }
function score(rows, G, onlyTrap) { const R = {}; for (const o of rows) { const g = G.get(o.id) || G.get(o.text) || G.get(o.k); if (!g || onlyTrap && (!g.trap || g.w.some(x => x[1] === "naib"))) continue; const r = R[o.mode] = R[o.mode] || { n: 0, ok: 0, open: 0, wrong: [], offered: 0 };
  g.w.forEach(([w, want], i) => { if (/^[vpx]$/.test(want)) return; r.n++; const c = o.w[i]; if (c && want.split("|").includes(c.role)) { r.ok++; return; } if (c && c.cls === "noun" && !c.role) r.open++; r.wrong.push([g.w.map(x => x[0]).join(" "), w, want, c ? c.cls + ":" + c.role : "none"]); }); } return R; }
module.exports = { gold, score };
if (require.main === module) { const a = process.argv, set = a.includes("--list") ? a[a.indexOf("--list") + 1] : "class", G = gold(set), rows = JSON.parse(fs.readFileSync(a[2], "utf8")); const keys = [...G.keys()];
  const seen = {}; rows.forEach(o => { const i = seen[o.mode] = (seen[o.mode] ?? -1) + 1; o.k = keys[i]; });
  for (const t of [false, true]) { const R = score(rows, G, t); for (const m in R) { const r = R[m]; if (!r.n) continue; console.log(`${t ? "trap" : set} · ${m}: ${r.ok} of ${r.n} right, ${r.open} left open, ${r.n - r.ok - r.open} wrong`); if (a.includes("--rows") && !t) r.wrong.forEach(x => console.log("   " + x.join(" ¦ "))); } } }
