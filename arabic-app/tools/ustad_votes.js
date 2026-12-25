#!/usr/bin/env node
/* (v491-UST) content/rules/ustad_votes.json — what the engine says of the endings of levels 1 to 3, asked once here so that a tap on a word asks no engine.
     node tools/ustad_votes.js            write the table again (after a change of the engines, of a story of levels 1-3 or of its iʿrāb), then python3 tools/build_prototype.py
     node tools/ustad_votes.js --check    compare it with the engine of today; exit 1 and the list where they differ
   «s6 1c0 2l0»: in sentence s6 word 1 is c (certain, the same office as the note), l (the same office, not certain) or o (another office); then the place of its governor
   (-1 none spoken, -2 a jarr letter joined to the word). The reading of the note itself stays in the page (Olgu491.note): only the engine's answer is kept. */
"use strict";
const fs = require("fs"), path = require("path"), { chromium } = require("playwright-core"), ROOT = path.join(__dirname, ".."), OUT = path.join(ROOT, "content/rules/ustad_votes.json");
(async () => { const check = process.argv.includes("--check"), b = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH }), p = await b.newPage();
  await p.goto("file://" + path.join(ROOT, "prototype/reader.html"), { waitUntil: "load", timeout: 600000 }); await p.waitForFunction(() => typeof Ustad491 !== "undefined" && typeof STORIES !== "undefined" && STORIES.length > 10, null, { timeout: 600000 });
  const st = {}; for (const id of await p.evaluate(() => STORIES.filter(s => s.level <= 3).map(s => s.id))) st[id] = await p.evaluate(id => { const s = STORIES.find(x => x.id === id), o = {}; for (const ch of s.chapters || []) { const L = []; for (const sen of ch.sentences || []) { if (Olgu491.quiet(s, ch, sen)) continue; const e = Olgu491.engine(sen, s), k = Object.keys(e); if (k.length) L.push(sen.id + " " + k.map(i => i + e[i].v + e[i].g).join(" ")); } if (L.length) o[chN(ch)] = L.join(";"); } return o; }, id);
  await b.close(); const n = {}; for (const id in st) for (const c in st[id]) for (const m of st[id][c].matchAll(/ \d+([clo])/g)) n[m[1]] = (n[m[1]] || 0) + 1;
  if (!check) { fs.writeFileSync(OUT, JSON.stringify({ v: 1, by: "tools/ustad_votes.js", st }) + "\n"); console.log("wrote " + OUT + ": " + Object.keys(st).length + " stories, " + JSON.stringify(n)); return; }
  const was = JSON.parse(fs.readFileSync(OUT, "utf8")).st, bad = [...new Set([...Object.keys(st), ...Object.keys(was)])].filter(id => JSON.stringify(st[id]) !== JSON.stringify(was[id]));
  console.log("ustad_votes: " + JSON.stringify(n) + (bad.length ? " · DIFFERS in " + bad.join(", ") + " — run node tools/ustad_votes.js" : " · ok")); process.exit(bad.length ? 1 : 0); })().catch(e => { console.error(e); process.exit(1); });
