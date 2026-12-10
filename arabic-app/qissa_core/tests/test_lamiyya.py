"""Unit tests of the Lāmiyya's four rules and the bāb lookup (v371-P), from the ledger's own probes.

The probes (tools/ledger/lamiyya_probes.json) are the book's examples typed with our vowels, each with the verdict the page
gave and the ledger stores (content/rules/coverage_lamiyya.json): a probe of R1–R4 or of the bāb lookup run here must give the
stored verdict.  The controls are the page check's («v371-S — the Lāmiyya's rules in the engines»): an answer the rule must
NOT change.
"""

from __future__ import annotations

import json
import unittest
from pathlib import Path
from typing import Any, Dict, Iterator, List

from qissa_core.core_grammar.sarf.bab import BabLookup, ShelfIndex, attested, root_key
from qissa_core.core_grammar.sarf.lamiyya import (CITES, HollowPassive, Lamiyya, MafalaBuilder, MasdarQiyas, MudariQiyas,
                                                  PassiveVowelRule, letters3)

APP = Path(__file__).resolve().parents[2]
CONTENT = APP / "content"


def _probes() -> Iterator[Dict[str, Any]]:
    data = json.loads((APP / "tools" / "ledger" / "lamiyya_probes.json").read_text(encoding="utf-8"))["probes"]
    for ps in data.values():
        yield from ps


def _stored() -> Dict[str, str]:
    led = json.loads((CONTENT / "rules" / "coverage_lamiyya.json").read_text(encoding="utf-8"))
    return {c["probe"]: c["v"] for e in led["entries"] for c in e["carried_by"]}


def _fold(s: Any) -> str:
    """The probe evaluator's comparison: tanwīn off, the alif's seats one alif."""
    import unicodedata
    t = unicodedata.normalize("NFC", s or "")
    for ch in "ًٌٍ":
        t = t.replace(ch, "")
    for ch in "ٱأإآ":
        t = t.replace(ch, "ا")
    return t.strip()


class LedgerProbes(unittest.TestCase):
    """Every probe of the rules and of the bāb lookup gives the verdict the ledger stores."""

    stored: Dict[str, str]
    lam: Lamiyya
    babs: BabLookup

    @classmethod
    def setUpClass(cls) -> None:
        cls.stored = _stored()
        idx = ShelfIndex.from_content(CONTENT)
        cls.lam = Lamiyya(idx)
        cls.babs = BabLookup(idx)

    def verdict(self, p: Dict[str, Any]) -> str:
        L, t = self.lam, p["t"]
        if t == "q":
            a = L.qiyas.answer(p["root"], p.get("mazi") or "a", p.get("lazim"))
            return "pass" if a and p["bab"] in a.babs else "contra"
        if t == "ms":
            a = L.masdar.answer(p.get("mazi") or "a", p.get("lazim"))
            return "pass" if a and any(_fold(x) == _fold(p["shape"]) for x in a.shapes) else "contra"
        if t == "mj":
            o = L.majhul.build(p["cell"], True)
            return "pass" if o and _fold(o) == _fold(p["w"]) else "contra"
        if t == "mf":
            d = L.mafala.build(p["root"])
            if p["w"] is None:
                return "contra" if d else "pass"
            return "pass" if d and _fold(d.out) == _fold(p["w"]) else "contra"
        if t == "bab":
            k = [e.bab for e in self.babs.of(p["root"])]
            want = p.get("babs") or [p["bab"]]
            return "silent" if not k else "pass" if any(b in want for b in k) else "contra"
        raise KeyError(t)

    def test_every_rule_probe(self) -> None:
        kinds: Dict[str, int] = {}
        for p in _probes():
            if p["t"] not in ("q", "ms", "mj", "mf", "bab"):
                continue
            kinds[p["t"]] = kinds.get(p["t"], 0) + 1
            with self.subTest(probe=p["id"]):
                self.assertEqual(self.verdict(p), self.stored[p["id"]])
        # measured 2026-12-10: R1 20 probes, R2 6, R4 4, R3 3, the bāb lookup 44
        self.assertGreaterEqual(kinds.get("q", 0), 20)
        self.assertGreaterEqual(kinds.get("ms", 0), 6)
        self.assertGreaterEqual(kinds.get("mj", 0), 4)
        self.assertGreaterEqual(kinds.get("mf", 0), 3)
        self.assertGreaterEqual(kinds.get("bab", 0), 44)


class R1MudariQiyas(unittest.TestCase):
    """The book's examples, class by class, and the controls (the page check's lists, answer for answer)."""

    def q(self, root: str, mazi: str = "a", lazim: Any = None) -> Any:
        a = MudariQiyas().answer(root, mazi, lazim)  # type: ignore[arg-type]
        return None if a is None else ",".join(map(str, a.babs)) + "|" + ",".join(map(str, a.also)) + "|" + a.cite.id

    def test_book_examples(self) -> None:
        got = [self.q("كرم", "u"), self.q("فرح", "i"), self.q("ورث", "i"), self.q("حسب", "i"), self.q("وعد"), self.q("بيع"),
               self.q("رمي"), self.q("روي"), self.q("حنن", lazim=True), self.q("مدد", lazim=False), self.q("قول"), self.q("دعو"),
               self.q("سأل"), self.q("نصر"), self.q("كتب")]
        self.assertEqual(got, ["5||lam:L178", "4||lam:L178", "6||lam:L189", "4,6||lam:L183", "2|3|lam:L211", "2|3|lam:L211",
                               "2||lam:L211", "2||lam:L211", "2||lam:L211", "1||lam:L270", "1||lam:L388", "1||lam:L388",
                               "3|1,2|lam:L426", "1,2||lam:L488", "1,2||lam:L488"])

    def test_controls(self) -> None:
        # the transitive doubled is ḍamm; عَلِمَ is يَعْلَمُ; ضَرَبَ has no throat letter → «either»; four letters → none
        self.assertEqual([self.q("حنن", lazim=False), self.q("علم", "i"), self.q("ضرب"), self.q("دحرج")],
                         ["1||lam:L270", "4||lam:L178", "1,2||lam:L488", None])

    def test_the_meaning_is_named_never_applied(self) -> None:
        a = MudariQiyas().answer("ض ر ب")
        assert a is not None
        self.assertIn("mughalaba", a.unless)
        self.assertEqual(a.babs, (1, 2))

    def test_root_letters(self) -> None:
        self.assertEqual(letters3("س أ ل"), ("س", "ء", "ل"))
        self.assertEqual(letters3(["ر", "م", "ى"]), ("ر", "م", "ي"))
        self.assertIsNone(letters3("د ح ر ج"))


class R2MasdarQiyas(unittest.TestCase):
    def test_shapes(self) -> None:
        M = MasdarQiyas()
        got = [M.answer("a", False), M.answer("a", True), M.answer("i", True), M.answer("u"), M.answer("a", None)]
        self.assertEqual([(x.shapes, x.cite.id) if x else None for x in got],
                         [(("فَعْل",), "lam:L959"), (("فُعُول",), "lam:L959"), (("فَعَل",), "lam:L977"),
                          (("فَعَالَة", "فُعُولَة"), "lam:L983"), None])

    def test_the_meanings_that_move_it(self) -> None:
        a = MasdarQiyas().answer("a", True)
        assert a is not None
        self.assertEqual(a.unless, ("voice", "illness", "flight", "craft"))


class R3Mafala(unittest.TestCase):
    def test_book_and_controls(self) -> None:
        B = MafalaBuilder()
        self.assertEqual([(b.out if b else None) for b in map(B.build, ["سبع", "أسد", "ضفدع", "وعد"])],
                         ["مَسْبَعَةٌ", "مَأْسَدَةٌ", None, None])
        b = B.build("سبع")
        assert b is not None
        self.assertEqual((b.cite.id, b.cite.page), ("lam:L1186", 216))


class R4HollowPassive(unittest.TestCase):
    def test_book_forms(self) -> None:
        H = HollowPassive()
        self.assertEqual([H.build(w, True) for w in ["بَاعَ", "قَالَ", "اِخْتَارَ", "اِنْقَادَ", "قَاتَلَ", "نَصَرَ", "اِسْتَخْرَجَ", "تَقَاتَلَ"]],
                         ["بِيعَ", "قِيلَ", "اُخْتِيرَ", "اُنْقِيدَ", "قُوتِلَ", "نُصِرَ", "اُسْتُخْرِجَ", "تُقُوتِلَ"])

    def test_the_vowel_rule_is_kept_apart(self) -> None:
        # the vowel rule alone writes the impossible pair (recognition reads it, as in the page); R4 is built beside it
        V = PassiveVowelRule()
        self.assertEqual([V.build("بَاعَ", True), V.build("قَاتَلَ", True)], ["بِاعَ", "قُاتِلَ"])
        self.assertEqual(V.build("يَنْصُرُ", False), "يُنْصَرُ")
        self.assertEqual(V.build("كَتَبْتُ", True), "كُتِبْتُ")
        self.assertEqual(V.build("يُسَمِّي", False), "يُسَمَّى")

    def test_the_present_in_the_books_spelling(self) -> None:
        # (v371-E3) R4 leaves the present alone; the builder writes the vowel rule in the books' spelling (Maqṣūd L865, L902),
        # while the vowel rule as recognition reads it keeps the page's old form
        H = HollowPassive()
        self.assertEqual([H.build("يَبِيعُ", False), H.build("يَقُولُ", False), H.build("يُقِيمُ", False), H.build("يَنْصُرُ", False), H.build("رَمَى", True)],
                         ["يُبَاعُ", "يُقَالُ", "يُقَامُ", "يُنْصَرُ", "رُمِيَ"])
        self.assertEqual(PassiveVowelRule().build("يَبِيعُ", False), "يُبِيَعُ")

    def test_mafala_of_a_doubled_root(self) -> None:   # (v371-E3) lam:L1129 مَذَمَّة، مَضَنَّة (p. 204)
        self.assertEqual([MafalaBuilder().build(r).out for r in ["حبب", "ذمم", "ضنن"]], ["مَحَبَّةٌ", "مَذَمَّةٌ", "مَضَنَّةٌ"])


class BabLookupTests(unittest.TestCase):
    babs: BabLookup

    @classmethod
    def setUpClass(cls) -> None:
        cls.babs = BabLookup(ShelfIndex.from_content(CONTENT))

    def test_recited(self) -> None:
        self.assertEqual([e.bab for e in self.babs.of("ق و ل")], [1])
        self.assertEqual([e.bab for e in self.babs.of("ك ر م")][:1], [5])

    def test_attested(self) -> None:
        a = attested({"wazn": "فَعَلَ يَفْعُلُ", "bab": "مِنْ بَابِ نَصَرَ يَنْصُرُ"})
        self.assertEqual((a.form, a.bab) if a else None, ("I", 1))
        a = attested({"wazn": "فَعِلَ يَفْعَلُ", "bab": "مِنْ بَابِ عَلِمَ يَعْلَمُ"})   # wave 129: read off the two vowels
        self.assertEqual((a.form, a.bab) if a else None, ("I", 4))
        a = attested({"wazn": "اِسْتَفْعَلَ يَسْتَفْعِلُ", "bab": ""})
        self.assertEqual((a.form, a.bab) if a else None, ("X", None))
        self.assertIsNone(attested({"wazn": "فَوْعَلَ يُفَوْعِلُ", "bab": ""}))

    def test_root_key(self) -> None:
        self.assertEqual(root_key("أ خ ذ"), "ءخذ")
        self.assertEqual(root_key("ر م ى"), "رمي")

    def test_shelf_against_r1(self) -> None:
        s = Lamiyya(self.babs.index).shelf_r1()
        # measured 2026-12-10, the page's Lamiyya371.shelf() gives the same: 824 of 835 (98.68 %)
        self.assertGreaterEqual(s.n, 835)
        self.assertGreaterEqual(s.agree * 1000, s.n * 986)

    def test_cites_cover_the_page_table(self) -> None:
        self.assertEqual(len(CITES), 21)
        self.assertTrue(all(c.id.startswith("lam:L") and c.page > 0 for c in CITES.values()))


if __name__ == "__main__":
    unittest.main()
