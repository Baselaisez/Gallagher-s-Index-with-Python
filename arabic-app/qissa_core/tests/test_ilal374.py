"""The hamza's rules and the typed origin's chapter (v374-QWD): the page's record, word for word; every cited line in its book; every switch."""

import json
import os
import unittest
from pathlib import Path

from qissa_core.core_grammar.sarf.ilal374 import Ilal374

ROOT = Path(__file__).resolve().parents[2]
FIX = Path(os.environ.get("ILAL374") or Path(__file__).parent / "fixtures/ilal374_page.json")
BOOKS = {"ibn_aqil": "sharh-ibn-aqil-src.txt", "marah": "marah-al-arwah-src.txt"}


def row(e, w):
    a, b = e.step(w, "pre"), e.step(w, "post")
    return [w, list(a) if a else None, list(b) if b else None, [[o.rule, o.out] + ([o.also] if o.also else []) for o in e.offers(w)]]


class Ilal374Test(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = json.loads(FIX.read_text(encoding="utf-8"))

    def test_rules_alike(self):
        self.assertEqual({k: tuple(v) for k, v in self.d["cites"].items()}, Ilal374().cites())

    def test_every_word_as_the_page(self):
        e = Ilal374()
        bad = [(row(e, r[0]), r) for r in self.d["rows"] if row(e, r[0]) != r]
        self.assertEqual(bad[:5], [], "%d of %d" % (len(bad), len(self.d["rows"])))
        self.assertGreater(len(self.d["rows"]), 500)

    def test_every_line_in_its_book(self):
        lines = {b: (ROOT / "research/sources" / f).read_text(encoding="utf-8").split("\n") for b, f in BOOKS.items()}
        for k, (ar, cite) in Ilal374().cites().items():
            b, n = cite.split(":")
            self.assertIn(ar, lines[b][int(n) - 1], k)

    def test_every_rule_acts_and_has_its_switch(self):
        words = {"damma-ya": "أَظْبُيٌ", "hamzatayn": "أَأْدَمُ", "hamzat-afal": "أُأَكْرِمُ", "hamzat-yara": "يَرْأَى", "takhfif-naql": "مَسْأَلَةٌ",
                 "takhfif-idgham": "خَطِيئَةٌ", "takhfif-sakin": "رَأْسٌ", "takhfif-fath": "مِئَرٌ", "idgham-ta": "تَطَهَّرَ", "idgham-ta-iftial": "يَخْتَصِمُ"}
        self.assertEqual(set(words), {r.id for r in Ilal374().rules})
        for rid, w in words.items():
            for on in (True, False):
                e = Ilal374()
                e.rule(rid).on = on
                got = {x[0] for x in (e.step(w, "pre"), e.step(w, "post")) if x} | {o.rule for o in e.offers(w)}
                self.assertEqual(rid in got, on, rid)

    def test_required_only_where_the_book_says(self):
        """«واجب في يرى دون أخواته»: يَنْأَى and يَسْأَلُ are offered the lightening and never derived with it."""
        e = Ilal374()
        for w in ("يَنْأَى", "يَسْأَلُ", "مَلْأَكٌ", "تَطَهَّرَ", "يُؤَكِّدُ", "يُؤْمِنُ"):
            self.assertIsNone(e.step(w, "pre"), w)
            self.assertIsNone(e.step(w, "post"), w)
            self.assertTrue(e.offers(w), w)
        for w in ("تَقَدَّمَ", "تَشَاءُ", "يَسْتَطِيعُ", "بِأَنَّهُ", "وَالْأَرْضُ", "تَصَارِيفُ", "يَجِيءُ"):
            self.assertEqual(e.offers(w), [], w)


if __name__ == "__main__":
    unittest.main()
