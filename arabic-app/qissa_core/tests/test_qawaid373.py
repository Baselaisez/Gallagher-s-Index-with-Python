"""Qawaid373 (v373-TWIN): the relative after «أَمَّا» is the mubtadaʾ — on the page's record and on typed examples.

``fixtures/qawaid373_page.json`` is the page's record (tools/qawaid_page373.js → tools/qawaid_agree373.py --fixture): the analyzer's rows,
decide's out with Qawaid373 off and after it. Remake: ``node tools/qawaid_page373.js F && python3 tools/qawaid_agree373.py F --fixture
qissa_core/tests/fixtures/qawaid373_page.json``. The whole set is replayed by the smoke check «v373-TWIN — Qawaid373».
"""
import json
import os
import unittest

from qissa_core.core_grammar.nahw.qawaid373 import Qawaid373, Renaming

FIX = os.path.join(os.path.dirname(__file__), "fixtures", "qawaid373_page.json")


def P(w, pk):
    return {"w": w, "kind": "particle", "pk": pk}


def N(w, pk="", **k):
    return dict({"w": w, "kind": "noun", "pk": pk}, **k)


def V(w):
    return {"w": w, "kind": "verb"}


def run(rows, rules, q=None):
    out = [{"rule": r} for r in rules]
    (q or Qawaid373()).apply(rows, out)
    return [o.get("rule") for o in out]


class TestOnThePagesRecord(unittest.TestCase):
    def test_every_sentence_of_the_record(self):
        with open(FIX, encoding="utf-8") as fh:
            F = json.load(fh)
        renamed = 0
        for d in F["sentences"]:
            out = [{"rule": b} for b in d["before"]]
            Qawaid373().apply(d["rows"], out, lambda i, f=d.get("framed") or {}: bool(f[str(i)]))
            mine = [({"rule": o["rule"], "q373": o["q373"]} if o.get("q373") else o.get("rule")) for o in out]
            self.assertEqual(mine, d["after"], d["text"])
            renamed += sum(1 for x in d["after"] if isinstance(x, dict))
        self.assertGreater(renamed, 60)
        self.assertEqual(len([d for d in F["sentences"] if d["text"] in F["controls"]]), len(F["controls"]))


class TestTheRule(unittest.TestCase):
    def test_the_relative_after_amma(self):
        for rel, pk in (("مَنْ", "man"), ("الَّذِينَ", "mawsul"), ("ٱلَّذِي", "mawsul")):
            self.assertEqual(run([P("فَأَمَّا", "amma"), N(rel, pk), V("آمَنُوا")], ["mabni", "mabni", "mazi"])[1], "mubtada", rel)
        self.assertEqual(run([P("فاما", "amma"), N("من", "man"), V("اعطى")], ["mabni", "", "mazi"])[1], "mubtada")   # bare: no mark to tell أَمَا

    def test_the_controls(self):
        self.assertEqual(run([P("أَمَا", "amma"), N("الَّذِي", "mawsul"), V("جَاءَ")], ["mabni", "mabni", "mazi"])[1], "mabni")     # أَمَا the opener
        self.assertEqual(run([P("إِمَّا", "imma"), N("الَّذِي", "mawsul"), V("جَاءَ")], ["mabni", "mabni", "mazi"])[1], "mabni")    # إِمَّا
        self.assertEqual(run([P("فَأَمَّا", "amma"), N("الْيَتِيمَ"), P("فَلَا", "nafy")], ["mabni", "mabni", "mabni"])[1], "mabni")  # no relative
        self.assertEqual(run([P("فَأَمَّا", "amma"), N("الَّذِينَ", "mawsul"), V("آمَنُوا")], ["mabni", "khabar", "mazi"])[1], "khabar")  # an office named stays
        self.assertEqual(run([P("فَأَمَّا", "amma"), N("مَنْ", "man", afterJarr=True)], ["mabni", "mabni"])[1], "mabni")
        self.assertEqual(run([P("وَأَمَّا", "amma"), N("مَا", "ma"), V("زَادَ")], ["mabni", "mabni", "mazi"])[1], "mabni")   # مَا: MaEngine's line names it
        rows, out = [P("أَمَّا", "amma"), N("مَنْ", "man"), V("ظَلَمَ")], [{"rule": "mabni"}, {"rule": "mabni"}, {"rule": "mazi"}]
        Qawaid373().apply(rows, out, lambda i: i == 1)                                                                        # the conditional noun's frame
        self.assertEqual(out[1]["rule"], "mabni")

    def test_the_switches(self):
        rows, rules = [P("فَأَمَّا", "amma"), N("مَنْ", "man"), V("أَعْطَى")], ["mabni", "mabni", "mazi"]
        self.assertEqual(run(rows, rules, Qawaid373(on=False))[1], "mabni")
        self.assertEqual(run(rows, rules, Qawaid373(a1=False))[1], "mabni")
        q = Qawaid373()
        run(rows, rules, q)
        self.assertEqual(q.renamed, [Renaming(1, "mubtada", "A1")])


if __name__ == "__main__":
    unittest.main()
