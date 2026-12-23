"""More of the diminutive and the nisba (v374-QWD): the page's record word for word, every cited line in its book, the books' own forms, the controls."""

import json
import os
import re
import unittest
from pathlib import Path

from qissa_core.core_grammar.sarf.saghir374 import Saghir374, Unsaid
from qissa_core.core_grammar.sarf.saghir_nasab import GivenLexicon

ROOT = Path(__file__).resolve().parents[2]
FIX = Path(os.environ.get("SAGHIR374") or Path(__file__).parent / "fixtures/saghir374_page.json")
BOOKS = {"ibn_aqil": "sharh-ibn-aqil-src.txt", "radi": "sharh-al-shafiya-radi-src.txt"}


def as_page(a):
    if a is None:
        return None
    if isinstance(a, Unsaid):
        return {"refuse": a.rule}
    d = {"out": a.out, "rule": a.rule, "cite": a.cite, "alt": a.alt, "also": list(a.also), "who": list(a.who)}
    return {k: v for k, v in d.items() if v}


class Saghir374Test(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = json.loads(FIX.read_text(encoding="utf-8"))
        cls.e = Saghir374(GivenLexicon(cls.d["facts"]), lambda w: cls.d["nisba"].get(w))

    def test_every_word_as_the_page(self):
        bad = [(w, a, b) for w, t, n in self.d["rows"] for a, b in ((as_page(self.e.tasgir(w)), t), (as_page(self.e.nisba(w)), n)) if a != b]
        self.assertEqual(bad[:5], [], "%d of %d" % (len(bad), 2 * len(self.d["rows"])))
        self.assertGreater(len(self.d["rows"]), 1000)

    def test_every_line_in_its_book(self):
        self.assertEqual({k: tuple(v) for k, v in self.d["cites"].items()}, self.e.cites())
        lines = {b: (ROOT / "research/sources" / f).read_text(encoding="utf-8").split("\n") for b, f in BOOKS.items()}
        for k, (ar, cite) in self.e.cites().items():
            b, n = cite.split(":")
            self.assertIn(ar, re.sub(r"\s*\([٠-٩]+\)", "", " ".join(lines[b][int(n) - 1:int(n) + 1])), k)   # less the edition's footnote numbers

    def test_the_books_words(self):
        e = Saghir374()
        for w, want in (("صِلِّيَان", "صُلَيْلِيَان"), ("عَبَوْثَرَان", "عُبَيْثِرَان"), ("تَرْقُوَة", "تُرَيْقِيَة"), ("اِفْتِقَار", "فُتَيْقِير"), ("اِضْطِرَاب", "ضُتَيْرِيب"), ("مُقْشَعِرّ", "قُشَيْعِر"),
                        ("سُلَحْفَاة", "سُلَيْحِفَة"), ("سِقَايَة", "سُقَيَّة"), ("عَنْتَرِيس", "عُتَيْرِيس"), ("أجمال", "أُجَيْمَال")):
            self.assertEqual(e.tasgir(w).out, want)
        two = e.tasgir("عَطَوَّد")
        self.assertEqual((two.out, two.alt, two.who), ("عُطَيِّد", "عُطَيِّيد", ("سيبويه", "المبرد")))
        self.assertEqual((e.nisba("رَايَة").out, e.nisba("رَايَة").alt, e.nisba("رَايَة").also), ("رَايِيّ", "رَائِيّ", ("رَاوِيّ",)))
        for w in ("مُسْتَنْكَر", "اِتِّفَاق", "الْتِقَاء", "مُعَلِّم", "مُنْطَلِق", "كِتَاب", "عُصْفُور", "تَأَوُّل"):
            self.assertIsNone(e.tasgir(w), w)
        for w in ("كِتَاب", "قِرَاءَة", "مَدِينَة"):
            self.assertIsNone(e.nisba(w), w)

    def test_off(self):
        e = Saghir374()
        next(r for r in e.TASGIR if r.id == "t-wasl").on = False
        self.assertIsNone(e.tasgir("اِفْتِقَار"))
        e.on = False
        self.assertIsNone(e.tasgir("صِلِّيَان"))


if __name__ == "__main__":
    unittest.main()
