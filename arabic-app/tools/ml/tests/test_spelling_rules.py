# -*- coding: utf-8 -*-
"""(v374-ML) the owner's four spelling rules: each break is found, rewritten his way, and the scorer reads both spellings as the same word."""
import pathlib, sys, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import sinav as X, spelling_rules as S   # noqa: E402

PAIRS = [("اِسْمٌ", "اسْمٌ", ["1"]), ("اَلْكِتَابُ", "الْكِتَابُ", ["1"]), ("وَاَلشَّمْسُ", "وَالشَّمْسُ", ["1"]), ("اَنَا", "اَنَا", ["1h"]), ("فِيْ", "فِي", ["2"]), ("يَدْعُوْ", "يَدْعُو", ["2"]),
         ("الْشَّمْسُ", "الشَّمْسُ", ["2l"]), ("لِلْنَّاسِ", "لِلنَّاسِ", ["2l"]), ("الْتَقَى", "الْتَقَى", []), ("يَوْمٌ", "يَوْمٌ", []), ("كِتَاباً", "كِتَابًا", ["3"]), ("هُدىً", "هُدًى", ["3"]),
         ("هٰذَا", "هَذَا", ["4"]), ("هَٰذَا", "هَذَا", ["4"]), ("مُوسَىٰ", "مُوسَى", ["4"]), ("اللّٰهِ", "اللَّهِ", ["4"])]
GAPS = [("الصَّٰبِرُ", "الصَّبِرُ", ["4"]), ("كَتَبُواْ", "كَتَبُوا", ["2"])]   # the scorer (and tools/eval_locked_vowel.js, its original) still reads these as two words


class Rules(unittest.TestCase):
    def test_each_rule(self):
        for a, b, r in PAIRS:
            with self.subTest(a): self.assertEqual((S.breaks(a), S.owner_form(a)), (r, S.order(b))); self.assertEqual((X.norm(a), X.ending(a)), (X.norm(b), X.ending(b)))

    def test_the_scorers_two_known_gaps(self):
        """both are spellings of the muṣḥaf: they stand in a few gold words, never in the page's answers or in the owner's spelling. When the scorer is mended, move them up."""
        for a, b, r in GAPS:
            with self.subTest(a): self.assertEqual((S.breaks(a), S.owner_form(a)), (r, S.order(b))); self.assertNotEqual(X.norm(a), X.norm(b))


if __name__ == "__main__": unittest.main()
