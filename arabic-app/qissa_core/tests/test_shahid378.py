# -*- coding: utf-8 -*-
"""(v377-QWD) The witness: a count without a mask is refused, the ending is never counted, the grammar's own words are never asked about."""
import unittest

from qissa_core.core_grammar.shahid378 import SLOTS, Shahid378, count, frame, level, pack, slot, stem

ROWS = [("علم", "عِلم", "zarf", 40, ["1", "2"]), ("علم", "عِلم", "o", 60, ["1", "3"]), ("علم", "عَلِم", "o", 50, ["1", "2"]), ("علم", "عَلِم", "qad", 90, ["2", "3"]),
        ("علم", "عُلِم", "o", 5, ["9"]), ("كتب", "كَتَب", "o", 2, ["1", "2"]), ("من", "مِن", "o", 900, ["1", "2"])]


class TestShahid378(unittest.TestCase):
    def setUp(self):
        self.w = Shahid378(pack(ROWS)); self.w.RATIO = 3      # the invented counts are small

    def test_the_stem(self):
        self.assertEqual(stem("كِتَابٌ"), stem("كِتَابًا").rstrip("ا")); self.assertEqual(stem("عِلْمُ"), stem("عِلْمِ")); self.assertEqual(stem("عِلمُ"), "")   # an unwritten mark is unknown, no sukun
        self.assertEqual(stem("السَّمَاءُ"), stem("السَّمَاءَ")); self.assertNotEqual(stem("السَّمَاءُ"), "")

    def test_the_ending_is_the_nahws(self):
        self.assertEqual(frame(stem("قَوْلُهُ")), frame(stem("قَوْلِهِ"))); self.assertNotEqual(frame(stem("عَلِمَ")), frame(stem("عُلِمَ")))

    def test_the_slot(self):
        self.assertEqual([slot("", ""), slot("في", "الدار"), slot("فقد", "x"), slot("الرجل", ""), slot("زيد", "")], ["start", "jarr+", "qad", "al", "o"]); self.assertEqual(len(set(SLOTS.values())), len(SLOTS))

    def test_the_table(self):
        self.assertEqual(self.w.ask("من"), {}); self.assertEqual(self.w.ask("كتب"), {})                       # a closed word; seen too seldom
        self.assertEqual(set(self.w.ask("علم")), {frame(stem("عِلْمٌ")), frame(stem("عَلِمَ"))})                # one book alone is no witness
        self.assertTrue(all(abs(count(level(n)) / n - 1) < 0.2 for n in range(1, 5000)))

    def test_it_ranks_or_keeps_silent(self):
        L = ["عِلْمَ", "عَلِمَ", "عَلَّمَ"]
        self.assertEqual(self.w.pick("علم", "qad", L), 1); self.assertEqual(self.w.pick("علم", "o", L), 0)       # after «قد» the books show the verb; elsewhere they do not decide
        self.assertEqual(self.w.pick("علم", "qad", L[:1]), 0); self.assertEqual(self.w.pick("من", "o", ["مَنْ", "مِنْ"]), 0)
        self.assertEqual(self.w.pick("وعلم", "qad", ["وَعِلْمَ", "وَعَلِمَ"]), 1)                                # the joined waw is taken off


if __name__ == "__main__":
    unittest.main()
