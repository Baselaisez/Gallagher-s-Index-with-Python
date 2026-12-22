/* cert_flags.js — (v374, the combined certainty rule) bake an OLDER table's «certain» decisions into a NEWER one, so that one table ships.
     node tools/ml/cert_flags.js --page prototype/reader.html --old OLD.json --new NEW.json --out OUT.json
   The rule: a word is «certain» only where the new table AND the old one both say certain with the same vowelled word. Every certain key of
   the old table is one of a SINGLE frame with a SINGLE slot mark (…|11…, or …|1 of a built word): no context weight enters, so the old
   decision is a property of the word and its rule. For every line of the new table the page's own class asks the old table; the answer is
   four bits (lexicon|mabni 1 · cell|mazi 2 · bina|jarrPron 4 · any other bina 8), written as one letter after «~» at the head of the line's
   frames. Words whose own line only the old table holds, and which the new one reads another way, are listed in calib.sureX. */
const fs = require("fs"), vm = require("vm"); const arg = k => { const i = process.argv.indexOf(k); return i < 0 ? "" : process.argv[i + 1]; };
const src = fs.readFileSync(arg("--page"), "utf8"), a = src.indexOf("class Tashkil369 {"), z = src.indexOf("\n}\n", a); if (a < 0 || z < 0) throw new Error("no Tashkil369 in the page");
const cls = src.slice(a, z + 2);
const load = m => { const box = {}; vm.createContext(box); const meta = Object.assign({}, m); delete meta.table;
  vm.runInContext("const TASHKIL369_T=" + JSON.stringify(m.table) + ",TASHKIL369_F='',TASHKIL369_E='';" + cls + ";Tashkil369._meta=" + JSON.stringify({ calib: m.calib }) + ";this.T=Tashkil369;", box); return box.T; };
const FAM = [["lexicon", "mabni", 1], ["cell", "mazi", 2], ["bina", "jarrPron", 4], ["bina", "\u0000", 8]];
const slots = (T, f) => /[_=]/.test(f.pat) ? T.SL.filter((k, j) => (f.mask >> j) & 1) : [];
/* the old table's answer to the word b read on its own: the certain families, and the reading */
function old(T, b){ const C = T.cands(b, null); if (!C || C.f.length !== 1) return { bits: 0, eq: "" };   /* several frames: context decides, and no such word is flagged */
  const f = C.f[0], sl = slots(T, f); if (sl.length > 1) return { bits: 0, eq: "" };
  const L = C.how === "sp" && C.key.length === b.length ? C.key : b, fmB = C.f.rare ? "p" : "1", qB = f.q >= 28 ? "f" : f.q >= 16 ? "m" : "r", hw = C.how || "-"; let bits = 0;
  const cert = T._meta.calib.tiers[0];
  for (const [s, r, bit] of FAM) { const keys = ["same|" + s + "|" + r + "|" + fmB + "1|" + hw + qB, "same|" + s + "|" + r + "|" + fmB + "1", "same|" + s + "|" + r + "|1", "same|" + s + "|1", "same|1", "same"];
    const d = T.policy({ keys }, T._meta.calib.full); if (d.opt === "E" && d.p >= cert) bits |= bit; }
  return { bits, eq: T.eq(T.dress(L, f.pat, sl[0] || "")) }; }
const O = JSON.parse(fs.readFileSync(arg("--old"), "utf8")), N = JSON.parse(fs.readFileSync(arg("--new"), "utf8")), TO = load(O), TN = load(N);
const same = (b, r, C) => { if (!r.bits) return 0; const L = C.how === "sp" && C.key.length === b.length ? C.key : b; return C.f.some(f => { const sl = slots(TN, f); return (sl.length ? sl : [""]).some(k => TN.eq(TN.dress(L, f.pat, k)) === r.eq); }) ? r.bits : 0; };
const letter = n => String.fromCharCode(96 + n); let flagged = 0; const F = new Map(), out = [];
for (const l of N.table.split("\n")) { if (!l) { out.push(l); continue; } const i = l.indexOf("\t"), b = l.slice(0, i), n = same(b, old(TO, b), TN.cands(b, null)); if (n) { flagged++; F.set(b, n); } out.push(n ? b + "\t~" + letter(n) + l.slice(i + 1) : l); }
const ex = {}; let exn = 0;
for (const l of O.table.split("\n")) { if (!l) continue; const b = l.slice(0, l.indexOf("\t")), C = TN.cands(b, null); if (!C || C.key === b) continue; const n = same(b, old(TO, b), C); if (n !== (F.get(C.key) || 0)) { ex[b] = n ? letter(n) : ""; exn++; } }
N.table = out.join("\n"); N.calib.sureX = ex; fs.writeFileSync(arg("--out"), JSON.stringify(N)); console.log("lines", out.length, "flagged", flagged, "exceptions", exn);
