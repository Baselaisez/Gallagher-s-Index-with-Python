#!/usr/bin/env python3
"""The OOP core's twins, read on the page's own inputs (v371-P, 2026-12-10) — the sibling of tools/sarf_agree.py.

The smoke check «v371-P — the OOP core's twins agree» reads, in the page, the shelf's inputs and the page's answers:
  r1   [root, mazi, lazim] for every three-letter root of the shelf × the three māḍī vowels × lāzim true / false / unknown
       → Lamiyya371.qiyas            vs qissa_core …/sarf/lamiyya.py MudariQiyas      (R1, the muḍāriʿ's ʿayn)
  r2   [mazi, lazim] (all nine)     → Lamiyya371.masdar           vs MasdarQiyas                                 (R2)
  r3   root (every root of the shelf, three letters or not) → Lamiyya371.mafala vs MafalaBuilder               (R3)
  r4   every past cell of the shelf's paradigms → Lamiyya371.majhul(cell, true) vs HollowPassive               (R4)
  pv   every present cell of the shelf's paradigms → sjMajhul(cell, false)       vs PassiveVowelRule           (the vowel rule)
  bab  every root of the shelf      → IlalEngine.babOf            vs qissa_core …/sarf/bab.py BabLookup          (the bāb lookup)
and hands them here on stdin as one JSON object of lists; this prints the Python answers in the same shape, plus the shelf
against R1 (Lamiyya.shelf_r1: n, agree, the roots that do not agree), which the check compares with Lamiyya371.shelf().

    python3 tools/lamiyya_agree.py < inputs.json      → JSON {r1, r2, r3, r4, pv, bab, shelf}
    python3 tools/lamiyya_agree.py --shelf            → the shelf against R1, counted here alone (no page)
"""
import json, os, sys

APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, APP)
from pathlib import Path  # noqa: E402
from qissa_core.core_grammar.sarf.bab import BabLookup, ShelfIndex  # noqa: E402
from qissa_core.core_grammar.sarf.lamiyya import Lamiyya, PassiveVowelRule  # noqa: E402


def q1(a):
    return None if a is None else ",".join(map(str, a.babs)) + "|" + ",".join(map(str, a.also)) + "|" + a.cite.id + "|" + a.rule + "|" + ",".join(a.unless)


def q2(a):
    return None if a is None else "/".join(a.shapes) + "|" + a.cite.id + "|" + ",".join(a.unless)


def answer(inp):
    idx = ShelfIndex.from_content(Path(APP) / "content")
    L, B = Lamiyya(idx), BabLookup(idx)
    out = {
        "r1": [q1(L.qiyas.answer(r, m or "a", lz)) for r, m, lz in inp.get("r1", [])],
        "r2": [q2(L.masdar.answer(m or "a", lz)) for m, lz in inp.get("r2", [])],
        "r3": [(lambda b: b.out if b else None)(L.mafala.build(r)) for r in inp.get("r3", [])],
        "r4": [L.majhul.build(c, True) for c in inp.get("r4", [])],
        "pv": [PassiveVowelRule().build(c, False) for c in inp.get("pv", [])],   # the page's sjMajhul as it is (recognition), not the builder's spelling
        "bab": [[[e.bab, e.mazi, e.mudari] for e in B.of(r)] for r in inp.get("bab", [])],
    }
    s = L.shelf_r1()
    out["shelf"] = {"n": s.n, "agree": s.agree, "contra": sorted(c["root"] + "|" + str(c["bab"]) for c in s.contra)}
    return out


def main():
    if "--shelf" in sys.argv:
        s = Lamiyya(ShelfIndex.from_content(Path(APP) / "content")).shelf_r1()
        print(f"R1 on the shelf: {s.agree} of {s.n} Form I verbs agree; the others: " + "، ".join(c["root"] for c in s.contra))
        return
    json.dump(answer(json.load(sys.stdin)), sys.stdout, ensure_ascii=False)


if __name__ == "__main__":
    main()
