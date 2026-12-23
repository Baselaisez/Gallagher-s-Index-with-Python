"""Imla377 (v377-QWD): the owner's four spelling rules, as the page writes them."""

import json
import unittest
from pathlib import Path

from qissa_core.core_grammar.imla377 import RULES, text, word

PAGE = json.loads((Path(__file__).parent / "fixtures/imla377_page.json").read_text(encoding="utf-8"))


class Imla377Test(unittest.TestCase):
    def test_as_the_page(self):
        for given, page in PAGE["pairs"]:
            self.assertEqual(word(given), page, given)

    def test_once_is_enough(self):
        for _, page in PAGE["pairs"]:
            self.assertEqual(word(page), page)

    def test_the_owner_s_examples(self):
        for given, want in (("هٰذَا", "هَذَا"), ("هٰذِهِ", "هَذِهِ"), ("لٰكِنَّهَا", "لَكِنَّهَا"), ("اِسْمٌ", "اسْمٌ"), ("كِتَاباً", "كِتَابًا"), ("شَيْئاً", "شَيْئًا"), ("مُسْتَشْفىً", "مُسْتَشْفًى"), ("الْشَّمْسُ", "الشَّمْسُ")):
            self.assertEqual(word(given), want, [q.id for q in RULES if q.put(given) != given])

    def test_what_is_right_stays(self):
        for w in ("ضَوْءًا", "رُكْنًا", "الْقَمَرُ", "بَيْتٌ", "يَوْمٌ", "أَلْقَى", "الْتَقَى", "أَكَلَ", "إِيمَانٌ", "لِلَّهِ"):
            self.assertEqual(word(w), w)

    def test_a_line_keeps_its_spaces_and_bare_words(self):
        self.assertEqual(text("ذهب  هٰذَا\nالولد"), "ذهب  هَذَا\nالولد")


if __name__ == "__main__":
    unittest.main()
