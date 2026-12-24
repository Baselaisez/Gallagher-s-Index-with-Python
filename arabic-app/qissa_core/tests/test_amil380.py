"""The word's governor (v380-AMIL): the page's own answers on 150 sentences of the shelf, word for word, and the book's line on the abstract governor."""

import json
import unittest
from pathlib import Path

from qissa_core.core_grammar.nahw import amil

HERE = Path(__file__).parent
VERB = "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ."


class Amil380(unittest.TestCase):
    def test_page(self):
        n = verbs = 0
        for ln in (HERE / "fixtures/amil380_page.jsonl").read_text(encoding="utf-8").splitlines():
            r = json.loads(ln)
            toks = [tuple(t) for t in r["t"]]
            mine = amil.solve(toks)
            self.assertEqual([None if a is None else [a["kind"], a["amil"], a.get("rel") or None, a.get("via") or ""] for a in mine], r["a"], r["id"])
            self.assertEqual([list(p) for p in amil.pairs(toks)], r["p"], r["id"])
            isv = [x["kind"] in ("verb", "naqis") for x in amil.read(toks)]
            for i, a in enumerate(mine):
                n += 1
                verbs += isv[i]
                self.assertFalse(isv[i] and a and a["kind"] == "amil" and isv[a["amil"]], (r["id"], i))
        self.assertGreater(n, 1000)
        self.assertGreater(verbs, 200)

    def test_pronoun_is_not_the_verb(self):
        t = [("جَاءَ", VERB), ("فَحَضَرَهُ", "الْفَاءُ عَاطِفَةٌ، وَحَضَرَ فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ."), ("زَيْدٌ", "فَاعِلٌ مَرْفُوعٌ بِالضَّمَّةِ.")]
        self.assertEqual([x["kind"] for x in amil.solve(t)], ["mebni", "mebni", "amil"])
        self.assertEqual(amil.pairs(t), [(1, 2, "verb", "fail")])

    def test_not_clear(self):
        doer, when = "فَاعِلٌ مَرْفُوعٌ بِالضَّمَّةِ.", "ظَرْفُ زَمَانٍ مَنْصُوبٌ بِالْفَتْحَةِ."
        one = [("جَاءَ", VERB), ("زَيْدٌ", doer), ("يَوْمًا", when)]
        two = one[:2] + [("وَذَهَبَ", VERB), ("عَمْرٌو", doer), ("يَوْمًا", when)]
        self.assertEqual((amil.word(one, 2)["kind"], amil.word(two, 4)["kind"]), ("amil", "unclear"))

    def test_book(self):
        src = (HERE.parents[1] / "research/sources/izhar-al-asrar-matn-lithograph.txt").read_text(encoding="utf-8")
        line = src.splitlines()[54]
        for part in ("رافع المبتدأ والخبر", "رافع الفعل المضارع"):
            self.assertIn(part, line)


if __name__ == "__main__":
    unittest.main()
