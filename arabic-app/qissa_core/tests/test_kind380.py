"""Kind380 (v380-QWD): the page's record judgement for judgement, and the books' own words."""

import json
import unittest
from pathlib import Path

from qissa_core.core_grammar.nahw.kind380 import refuse, sign

RECORD = json.loads((Path(__file__).parent / "fixtures/kind380_page.json").read_text(encoding="utf-8"))
JARR = "اسْمٌ، مَجْرُورٌ وَعَلَامَةُ جَرِّهِ الْكَسْرَةُ الظَّاهِرَةُ."


def _q(w, ar=JARR, noun=True, al=False, enc=""):
    return {"w": w, "ar": ar, "noun": noun, "al": al, "enc": enc}


class Kind380Test(unittest.TestCase):
    def test_the_pages_record(self):
        self.assertGreater(len(RECORD), 100)
        for kind, q, a in RECORD:
            if kind == "sign":
                self.assertEqual(sign(q), (a["to"], a["ar"]), q["w"])
            else:
                self.assertEqual(refuse(q), a, q["f"])

    def test_a_diptote_a_dual_and_a_word_that_wears_its_sign(self):
        self.assertEqual(sign(_q("مِصْرَ"))[0], "diptote")
        self.assertEqual(sign(_q("يَدَيِ"))[0], "dual")
        self.assertEqual(sign(_q("زَيْدٍ")), ("", JARR))
        self.assertEqual(sign(_q("حَيِّ")), ("", JARR))
        self.assertEqual(sign(_q("الْبَيْتَ", al=True))[0], "open")
        self.assertEqual(sign(_q("مصر")), ("", JARR))

    def test_a_class_is_kept_where_the_word_speaks_for_it(self):
        q = {"f": "عَلِمَهَا", "x": "V", "y": "N", "k": "", "rule": "", "verb": True, "noun": False, "letter": False, "nV": 40, "nN": 0}
        self.assertTrue(refuse(q))
        self.assertFalse(refuse({**q, "f": "علمها"}))
        self.assertTrue(refuse({**q, "noun": True, "nN": 5}))
        self.assertFalse(refuse({**q, "noun": True, "nN": 30}))
        self.assertTrue(refuse({**q, "f": "كَتَبَ", "noun": True, "nN": 30, "k": "jarr"}))


if __name__ == "__main__":
    unittest.main()
