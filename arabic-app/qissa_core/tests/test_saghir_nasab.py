"""The diminutive and the nisba by the Alfiyya's chapters (v373-RULE): the page's record, word for word; every cited line in its book."""

import json
import os
import unittest
from pathlib import Path

from qissa_core.core_grammar.sarf.saghir_nasab import RULES, Form, GivenLexicon, Refusal, SaghirNasab

ROOT = Path(__file__).resolve().parents[2]
FIX = Path(os.environ.get("SAGHIR373") or Path(__file__).parent / "fixtures/saghir_page.json")
BOOKS = {"ibn_aqil": "sharh-ibn-aqil-src.txt", "radi": "sharh-al-shafiya-radi-src.txt"}


def as_page(a):
    if a is None:
        return None
    if isinstance(a, Refusal):
        return {"refuse": a.rule}
    return {"out": a.out, "rule": a.rule, **({"alt": a.alt} if a.alt else {})}


class SaghirNasabTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = json.loads(FIX.read_text(encoding="utf-8"))
        cls.e = SaghirNasab(GivenLexicon(cls.d["facts"]), tuple(cls.d["heard"]), tuple(cls.d["feminine"]))

    def test_rules_alike(self):
        self.assertEqual({k: tuple(v) for k, v in self.d["rules"].items()}, RULES)

    def test_every_word_as_the_page(self):
        bad = [(w, "t", as_page(self.e.tasgir(w)), t) for w, t, n in self.d["rows"] if as_page(self.e.tasgir(w)) != t]
        bad += [(w, "n", as_page(self.e.nisba(w)), n) for w, t, n in self.d["rows"] if as_page(self.e.nisba(w)) != n]
        self.assertEqual(bad[:5], [], "%d of %d" % (len(bad), 2 * len(self.d["rows"])))
        self.assertGreater(len(self.d["rows"]), 1000)

    def test_every_line_in_its_book(self):
        lines = {b: (ROOT / "research/sources" / f).read_text(encoding="utf-8").split("\n") for b, f in BOOKS.items()}
        for k, (ar, cite) in RULES.items():
            b, n = cite.split(":")
            self.assertIn(ar, lines[b][int(n) - 1], k)

    def test_the_books_words(self):
        """The books' own pairs, vowelled by us; and the words each rule must leave alone."""
        e = SaghirNasab()
        for w, want in (("زَعْفَرَان", "زُعَيْفِرَان"), ("قَرْقَرَى", "قُرَيْقِر"), ("لُغَّيْزَى", "لُغَيْغِيز"), ("حُبَارَى", "حُبَيْرَى"), ("مُوقِن", "مُيَيْقِن"), ("حَمْرَاء", "حُمَيْرَاء")):
            self.assertEqual(e.tasgir(w).out, want)
        for w, want in (("قُصَيّ", "قُصَوِيّ"), ("أُمَيَّة", "أُمَوِيّ"), ("طَوِيلَة", "طَوِيلِيّ"), ("جَلِيلَة", "جَلِيلِيّ"), ("جُهَيْنَة", "جُهَنِيّ"), ("طَيِّب", "طَيْبِيّ"), ("إِبِل", "إِبَلِيّ"), ("دُئِل", "دُؤَلِيّ"),
                        ("مُصْطَفًى", "مُصْطَفِيّ"), ("حُبْلَى", "حُبْلِيّ"), ("مُعْتَدٍ", "مُعْتَدِيّ"), ("بِنْت", "بَنَوِيّ")):
            self.assertEqual(e.nisba(w).out, want)
        for w in ("كِتَاب", "عُصْفُور", "دِرْهَم", "رَجُل"):
            self.assertIsNone(e.tasgir(w), w)
        for w in ("كِتَاب", "دِمَشْق", "قَبِيلَة", "عَقِيل", "عُقَيْل"):
            self.assertIsNone(e.nisba(w), w)
        self.assertIsInstance(e.tasgir("مَسَاجِد"), Refusal)
        self.assertIsInstance(e.nisba("قَاضٍ"), (Form, type(None)))


if __name__ == "__main__":
    unittest.main()
