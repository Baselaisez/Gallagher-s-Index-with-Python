#!/usr/bin/env python3
"""v365-A (alf365) — APPEND the chapters built from src_bina.txt to content/samples/shudhur-al-dhahab, touching nothing that exists.
    python3 tools/authoring/shudhur/merge_bina.py <built-pkg-dir> <chapter n> [<n> …]
The built package comes from engine_author.js (src_bina.txt) + pkg_from_engine.py with lex.json+lex_bina.json, trans_bina.json, fixes_bina.json.
Chapters 1–7, every existing glossary entry and every existing paradigm are kept byte-for-byte; only NEW keys / verbs / chapters are added."""
import json, sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
PKG = os.path.join(ROOT, "content/samples/shudhur-al-dhahab")
TITLES = {8: {"en": "Bināʾ: built on sukūn or what stands in for it", "tr": "Binâ: sükûn veya onun yerine geçen üzere mebnî"},
          9: {"en": "Built on fatḥa", "tr": "Fetha üzere mebnî"},
          10: {"en": "The noun of «lā» that denies the genus", "tr": "Cinsi nefyeden «lâ»nın ismi"},
          11: {"en": "Built on kasra", "tr": "Kesre üzere mebnî"}}   # (alf365, agent 3) chapter 9
src, ns = sys.argv[1], [int(x) for x in sys.argv[2:]]
J = lambda p: json.load(open(p, encoding="utf-8"))
def W(p, d): open(p, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
man, bman = J(f"{PKG}/manifest.json"), J(f"{src}/manifest.json")
have = {c["n"] for c in man["chapters"]}
for n in ns:
    if n in have: print("chapter", n, "already in the package — left"); continue
    assert n == max(have) + 1, f"chapter {n} would leave a gap"
    c = next(c for c in bman["chapters"] if c["n"] == n); c = {"n": n, "title": {"ar": c["title"]["ar"], **TITLES[n]}}
    man["chapters"].append(c); have.add(n)
    os.system(f"cp {src}/chapters/{n}.json {PKG}/chapters/{n}.json")
W(f"{PKG}/manifest.json", man)
g, bg = J(f"{PKG}/glossary.json"), J(f"{src}/glossary.json")
used = {t.get("lex") for n in ns for s in J(f"{PKG}/chapters/{n}.json")["sentences"] for t in s["tokens"]}
add = [k for k in bg["entries"] if k not in g["entries"] and k in used]
GL = J(os.path.join(os.path.dirname(os.path.abspath(__file__)), "gloss_bina.json")) if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "gloss_bina.json")) else {}
for k in add: g["entries"][k] = dict(bg["entries"][k], **GL.get(k, {}))   # (alf365, agent 3) a NEW entry whose shelf gloss names another story's sense («man; (here) sons») takes the kit's plain gloss
W(f"{PKG}/glossary.json", g)
m, bm = J(f"{PKG}/morphology.json"), J(f"{src}/morphology.json")
addv = [k for k in bm["verbs"] if k not in m["verbs"] and k in used]
for k in addv: m["verbs"][k] = bm["verbs"][k]
W(f"{PKG}/morphology.json", m)
print("glossary +", add, "| paradigms +", addv)
