# -*- coding: utf-8 -*-
"""(v374-ML) THE SECOND TABLE ON ANY PAGE: build it, prove it, size it. Nothing here is wired into the site.

  python3 tools/ml/two_tables374.py build --page reader.html --model L.json --lists names374.txt --out G.html
        the page with the second table inside (rule 5 + the form filter + the guard); it stops when a hook does not fit the page exactly once
  bash    tools/ml/prove374.sh PAGE OUTDIR SETS_DIR L.json names374.txt
        under the caller's lock: PAGE and its built twin on the three calibration sets, the certain set compared, the guard's firings counted
  python3 tools/ml/two_tables374.py certain --a LIVE_DIR --b TWIN_DIR SET…
  python3 tools/ml/two_tables374.py late --model L.json --lists names374.txt --out second374.json
        the one late file (table + lists), to be sized by node (gzip 9, Brotli 11, Brotli 0)
"""
import argparse, hashlib, json, pathlib, sys
ML = pathlib.Path(__file__).resolve().parent; rd = lambda p: pathlib.Path(p).read_text(encoding="utf-8")

HOOKS = [
 ('const E = String(x.out || x.w || ""); const skip = x.rasm368 !== undefined;', 'const E = String(x.out || x.w || ""), f1 = this.first ? this.first[i] : null, held1 = !!f1 && f1.tier === "certain"; const skip = x.rasm368 !== undefined;'),
 ('else if (T && !skip) { x.tier = d0.p >= TH[0] ? "certain" :', 'else if (T && !skip && !held1) { x.tier = d0.p >= TH[0] && !this.first ? "certain" :'),
 ('      const d = this.policy(a, T); let out = E, opt = d.opt;', '''      if (held1) { c2 = c1; if (a.ef >= 0) { c1 = a.ecls || "x"; pp = o.fr[a.ef].x.pat; } else { c1 = this.endOf(E) || null; pp = null; } continue; }   /* the first table's certain word: fixed, and what the next word sees */
      const d = this.policy(a, T); let out = E, opt = d.opt;'''),
 ('      if (opt !== "E" && out && out !== E) { x.was369 = x.out;', '''      { const why = !this.first || !f1 ? null : !Lafz374.legal(out) ? "form" : Asma374.refuse(f1.out, out, i ? B[i - 1] : "", B[i + 1] || ""); if (why) { Lafz374.fired.push([out, f1.out, why]); for (const k of Object.keys(x)) delete x[k]; Object.assign(x, f1); const e1 = String(f1.out || ""), a1 = this.atoms(o, f1, B[i + 1]); c2 = c1; if (a1.ef >= 0) { c1 = a1.ecls || "x"; pp = o.fr[a1.ef].x.pat; } else { c1 = this.endOf(e1) || null; pp = null; } tally[x.tier] = (tally[x.tier] || 0) + 1; continue; } }
      if (opt !== "E" && out && out !== E) { x.was369 = x.out;'''),
 ('x.tier = held ? "open" : d.p >= TH[0] ? "certain" :', 'x.tier = held ? "open" : d.p >= TH[0] && !this.first ? "certain" :'),
 ('x.alts = x.tier === "certain" ? [] : al.slice(0, 3);', 'x.alts = x.tier === "certain" ? [] : (this.first ? al.filter(y => Lafz374.legal(y) && !(Asma374.RASM && Asma374.loose(y))) : al).slice(0, 3); if (this.first && x.p > 0.99) x.p = 0.99;'),
 ('  static MODE = "on";   /* "observe"', '  static first = null;   /* the second table\'s pass (New374): the first pass\'s words */\n  static MODE = "on";   /* "observe"'),
 ('if (mode === "full") Tashkil369.pass(v,', 'if (mode === "full") New374.both(v,')]


def data(model):
    m = json.loads(rd(model)); meta = {k: v for k, v in m.items() if k != "table"}
    for k in ("frame", "ending"): meta[k] = {a: b for a, b in m[k].items() if a != "w"}
    return {"meta": meta, "table": m["table"], "f": m["frame"]["w"], "e": m["ending"]["w"]}


def build(page, model, lists, out):
    s = rd(page)
    def r(a, b):
        nonlocal s
        if s.count(a) != 1: sys.exit("!! this hook fits the page %d times, not once: %s" % (s.count(a), a[:90]))
        s = s.replace(a, b)
    for a, b in HOOKS: r(a, b)
    r("{ const vowel369 = DabtEngine.vowel;", rd(ML / "second_prior374.js").replace("/*DATA*/", rd(lists)) + "{ const vowel369 = DabtEngine.vowel;")
    js = json.dumps(data(model), ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    r("static D = null;", "static D = " + js + ";"); pathlib.Path(out).write_text(s, encoding="utf-8"); print("built", out, hashlib.sha256(s.encode()).hexdigest())


def certain(a, b, sets):
    bad = []; n = c = 0; L = lambda d, s: {r["id"]: r for r in json.loads(rd(pathlib.Path(d) / (s + ".rows.json")))}
    for s in sets:
        A, B = L(a, s), L(b, s)
        if A.keys() != B.keys(): sys.exit("!! %s: not the same sentences" % s)
        for i in A:
            if len(A[i]["w"]) != len(B[i]["w"]): sys.exit("!! %s %s: not the same words" % (s, i))
            for k, (x, y) in enumerate(zip(A[i]["w"], B[i]["w"])):
                if not x: continue
                n += 1; p, q = x.get("t") == "certain", (y or {}).get("t") == "certain"; c += p
                if p != q or (p and x["o"] != y["o"]): bad.append((s, i, k, x["o"], (y or {}).get("o"), x.get("t"), (y or {}).get("t"), x.get("g")))
    for x in bad: print(*x)
    print("IDENTICAL" if c and not bad else "DIFFERS", ": words", n, ", certain", c, ", differing", len(bad)); return 0 if c and not bad else 3


if __name__ == "__main__":
    p = argparse.ArgumentParser(); sub = p.add_subparsers(dest="cmd", required=True)
    for n in ("build", "late"):
        q = sub.add_parser(n); q.add_argument("--model", required=True); q.add_argument("--lists", required=True); q.add_argument("--out", required=True)
        if n == "build": q.add_argument("--page", required=True)
    q = sub.add_parser("certain"); q.add_argument("--a", required=True); q.add_argument("--b", required=True); q.add_argument("sets", nargs="+"); A = p.parse_args()
    if A.cmd == "build": build(A.page, A.model, A.lists, A.out)
    elif A.cmd == "certain": sys.exit(certain(A.a, A.b, A.sets))
    else:
        N, F = (x.split('"')[1] for x in rd(A.lists).split("; ")); d = data(A.model); d["names"] = N; d["fixed"] = F
        pathlib.Path(A.out).write_text(json.dumps(d, ensure_ascii=False, separators=(",", ":")), encoding="utf-8"); print(A.out, pathlib.Path(A.out).stat().st_size, "bytes")
