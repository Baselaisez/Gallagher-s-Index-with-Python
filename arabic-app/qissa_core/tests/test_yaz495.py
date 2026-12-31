"""(v495-KLV) The judge of a typed word answers as the page does, and its law holds over the stored verb tables."""
import json
import unittest
from pathlib import Path

from qissa_core import yaz495 as Y

FIX = json.loads((Path(__file__).parent / "fixtures/yaz495.json").read_text(encoding="utf-8"))
P, CASES = FIX["tables"], [dict(zip(FIX["fields"], c)) for c in FIX["cases"]]


class Yaz495(unittest.TestCase):
    def test_same_answer_as_the_page(self):
        self.assertGreaterEqual(len(CASES), 700)
        for c in CASES:
            F = P[c["p"]][c["t"]]
            self.assertEqual(Y.line(Y.judge(F[c["k"]], c["x"], list(enumerate(F)), c["loose"])), c["out"], c)
        self.assertEqual({c["out"].split("|")[0] for c in CASES}, {"ok", "ok miss", "letter", "mark", "need"})

    def test_the_law_over_the_tables(self):
        self.assertGreaterEqual(len(P), 100)
        for p in P:
            for F in (p["m"], p["z"]):
                C = list(enumerate(F))
                for k, f in C:
                    self.assertEqual(Y.judge(f, f, C), ("ok", False), f)
                    self.assertIn(Y.judge(f, Y._MARK.sub("", f), C)[0], ("ok", "need"), f)
                    for j, g in C:
                        if g != f:
                            r = Y.judge(f, g, C)
                            self.assertTrue(r[0] != "ok" and j in r[4], (f, g, r))
                    a = Y.cut(f)
                    for i, (_, v, _s) in enumerate(a):
                        if v:
                            h = "\u0650" if v == "\u064F" else "\u064F"
                            w = "".join(c + (h if j == i else x) + (Y.SHADDA if s else "") for j, (c, x, s) in enumerate(a))
                            self.assertEqual(Y.judge(f, w, C)[:4], ("mark", i, v, h), (f, w))

    def test_what_is_no_fault_and_what_is(self):
        J = lambda w, g, **k: Y.judge(w, g, **k)[:2]
        self.assertEqual(J("كِتَابًا", "كِتَاباً"), ("ok", False))      # the tanwin on its alif
        self.assertEqual(J("نَصَرُوا", "نَصَرُوْا"), ("ok", False))     # a sukun on a long vowel
        self.assertEqual(J("الْفَأْرُ", "اَلْفَأْرُ"), ("ok", False))   # the alif of the article with its fatha
        self.assertEqual(J("الْفَأْرُ", "اُلْفَأْرُ"), ("mark", 0))
        self.assertEqual(J("اُنْصُرْ", "انْصُرْ"), ("ok", False))       # leaving that vowel out is right ...
        self.assertEqual(J("اُنْصُرْ", "اِنْصُرْ"), ("mark", 0))        # ... a wrong one typed is not
        self.assertEqual(J("النَّاقَةَ", "الناقةُ"), ("mark", 5))
        self.assertEqual(J("يَنْصُرُ", "\u06CCَنْصُرُ"), ("ok", False))   # the ye of a Persian keyboard ...
        self.assertEqual(J("كَتَبُوا", "\u06A9تبوا"), ("ok", True))     # ... and its kaf
        self.assertEqual(Y.judge("نَصَرُوا", "نَصَرَ\u067E", [(0, "نَصَرَ")]), ("letter", 3, "و", "\u067E", [], []))   # another letter is never dropped
        self.assertEqual(J("اُنْصُرْ", "أُنصر"), ("letter", 0))
        self.assertEqual(J("اُنْصُرْ", "أُنصر", loose=True), ("ok", True))


if __name__ == "__main__":
    unittest.main()
