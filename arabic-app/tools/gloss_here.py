#!/usr/bin/env python3
"""gloss_here.py (v491-ANL) — the asides a shared gloss carries for one story only: «adam; (burada) erkek çocuklar».

  python3 tools/gloss_here.py            the check: every aside with «burada» / «here» that two or more packages share word for word stands in
                                         content/rules/gloss_here.json with the packages where it is true; every package and sentence named there exists and has
                                         the word; the aside is written exactly so in the glossary. Exit 1 with the list. Run it after packages are added.
  python3 tools/gloss_here.py --table    the words, the count of packages, and where each aside is true
build_prototype.py calls cut(); no glossary file is changed. Standard library only.
"""
import json, re, sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILE = ROOT / "content/rules/gloss_here.json"
ASIDE = re.compile(r"\b(?:burada|burada:|here)\b|amel defterleri")
_T = None

def table():
    global _T
    if _T is None: _T = json.loads(FILE.read_text(encoding="utf-8"))["lexes"]
    return _T

def cut(pid, glossary):
    """the glossary of one package as the page shows it: the aside goes where it is not true of the whole package (a new object; the entries that change are copies)"""
    out = dict(glossary)
    for lex, r in table().items():
        e = out.get(lex)
        if not e or r["at"].get(pid) is True or not e.get("gloss"): continue
        g = {k: (v.replace(r[k], "", 1) if k in ("tr", "en") and isinstance(v, str) else v) for k, v in e["gloss"].items()}
        if g != e["gloss"]: out[lex] = {**e, "gloss": g}
    return out

def packages():
    for f in sorted((ROOT / "content/samples").glob("*/glossary.json")):
        yield f.parent, json.loads(f.read_text(encoding="utf-8"))["entries"]

def check():
    EV = set(json.loads(FILE.read_text(encoding="utf-8"))["everywhere"])
    bad, seen, have = [], defaultdict(list), defaultdict(dict)
    for p, G in packages():
        for lex, e in G.items():
            g = e.get("gloss") or {}; have[p.name][lex] = g
            if ASIDE.search(g.get("tr") or "") or ASIDE.search(g.get("en") or ""): seen[(lex, g.get("tr"), g.get("en"))].append(p.name)
    for (lex, tr, en), ps in seen.items():
        if len(ps) < 2: continue
        r = table().get(lex)
        if not r:
            if lex not in EV: bad.append(f"{lex}: {len(ps)} packages share «{tr}» and it is not in gloss_here.json: " + ", ".join(ps[:6]))
            continue
        if (r["tr"] not in tr or r["en"] not in en) and lex not in EV: bad.append(f"{lex}: the aside is written otherwise in the glossary: «{tr}» «{en}»")
    for lex, r in table().items():
        for pid, w in r["at"].items():
            if r["tr"] not in (have.get(pid, {}).get(lex, {}).get("tr") or ""): bad.append(f"{lex}: {pid} has no such gloss"); continue
            for at in ([] if w is True else w):
                ch, sid = at.split(":"); s = next((s for f in (ROOT / "content/samples" / pid / "chapters").glob("*.json") for c in [json.loads(f.read_text(encoding="utf-8"))] if f.stem == ch for s in c["sentences"] if s["id"] == sid), None)
                if not s or not any(t.get("lex") == lex or lex in [x.get("lex") for x in t.get("segments") or []] for t in s["tokens"]): bad.append(f"{lex}: {pid} {at} does not hold the word")
    left = sum(1 for p, G in packages() for lex, e in cut(p.name, G).items() if lex in table() and table()[lex]["at"].get(p.name) is not True and table()[lex]["tr"] in ((e.get("gloss") or {}).get("tr") or ""))
    return bad + ([f"{left} asides are left after the cut"] if left else []), seen

if __name__ == "__main__":
    bad, seen = check()
    if "--table" in sys.argv:
        for (lex, tr, en), ps in sorted(seen.items(), key=lambda x: -len(x[1])):
            if lex in table() and table()[lex]["tr"] in (tr or ""): print(f"{lex}\t{len(ps)}\t{table()[lex]['tr'].strip(' ;')}\t" + "; ".join(k if v is True else k + " " + ",".join(v) for k, v in table()[lex]["at"].items()))
    n = sum(len(ps) for (lex, tr, _), ps in seen.items() if lex in table() and table()[lex]["tr"] in (tr or ""))
    print("\n".join(bad) or f"gloss_here: {len(table())} words, {n} records, each aside only where it is true: ok"); sys.exit(1 if bad else 0)
