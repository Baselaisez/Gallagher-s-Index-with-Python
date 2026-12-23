"""Unit tests of the conjugator's twin (v371-P, round 2): the books' paradigms, class by class, and the shelf's stored paradigms.

The book examples are the ʿIzzī's, the Marāḥ's and the Maqṣūd's model verbs (each test names its line); the shelf test regenerates every
paradigm the story packages store and requires the cells to be the stored ones, up to the two spellings the page's own audit tolerates
(the hamza's seat, the final alif behind a yāʾ — research/tasrif-hoca-v371.md row 6).
"""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

from qissa_core.core_grammar.sarf.bab import ShelfIndex, attested, nfc
from qissa_core.core_grammar.sarf.lamiyya import MafalaBuilder, PassiveVowelRule
from qissa_core.core_grammar.sarf.tasrif import Conjugator, Endings, FormIPassive, RootClassifier

CONTENT = Path(__file__).resolve().parents[2] / "content"


class Cells(unittest.TestCase):
    def test_seam_idgham(self) -> None:
        # only a sākin first twin contracts: كُنْنَ ← كُنَّ ; مَرَرْنَ keeps its fakk
        self.assertEqual(Endings.idgham("كُنْنَ"), nfc("كُنَّ"))
        self.assertEqual(Endings.idgham("مَرَرْنَ"), "مَرَرْنَ")

    def test_fourteen(self) -> None:
        self.assertEqual(len(Endings.mazi14("نَصَر")), 14)
        self.assertEqual(Endings.mudari14("َ", "نْصُر")[12], "أَنْصُرُ")


class Classes(unittest.TestCase):
    def test_classify(self) -> None:
        C = RootClassifier()
        self.assertEqual(C.classify("ق و ل").type, "ajwaf")
        self.assertEqual(C.classify("ر م ى").type, "naqis")
        self.assertEqual(C.classify("و ق ي").base, "lafif-mafruq")
        self.assertEqual(C.classify("أ خ ذ").type, "mahmuz")
        self.assertEqual(C.classify("و ي ل").refuse, "lafif-fa-ayn")
        self.assertIsNone(C.classify("د ح ر ج"))


class BookParadigms(unittest.TestCase):
    """The model verbs as the books recite them."""

    C = Conjugator()

    def cell(self, root: str, form: str, bab: int, key: str, i: int = 0) -> str:
        d = self.C.conjugate(root, form, bab)
        v = d[key]
        return v[i] if isinstance(v, list) else v

    def test_sound_babs(self) -> None:   # ʿIzzī L12–L16
        self.assertEqual(self.cell("ن ص ر", "I", 1, "mudari"), "يَنْصُرُ")
        self.assertEqual(self.cell("ض ر ب", "I", 2, "amr"), "اِضْرِبْ")
        self.assertEqual(self.cell("ح س ن", "I", 5, "fail"), None)   # فَعُلَ: no ism fāʿil by rule (ʿIzzī L44)

    def test_hollow(self) -> None:       # قَالَ يَقُولُ قُلْ، بَاعَ يَبِيعُ بِعْ، خَافَ يَخَافُ خَفْ
        self.assertEqual([self.cell("ق و ل", "I", 1, "mazi", 6), self.cell("ق و ل", "I", 1, "mudari"), self.cell("ق و ل", "I", 1, "amr")], ["قُلْتَ", "يَقُولُ", "قُلْ"])
        self.assertEqual(self.cell("ب ي ع", "I", 2, "mazi", 5), "بِعْنَ")
        self.assertEqual(self.cell("خ و ف", "I", 4, "mudari"), "يَخَافُ")
        self.assertEqual(self.cell("ق و م", "IV", 1, "masdar"), "إِقَامَة")

    def test_defective(self) -> None:    # رَمَى يَرْمِي اِرْمِ، دَعَا يَدْعُو اُدْعُ، رَضِيَ يَرْضَى
        self.assertEqual([self.cell("ر م ي", "I", 2, "mazi"), self.cell("ر م ي", "I", 2, "amr")], ["رَمَى", "اِرْمِ"])
        self.assertEqual(self.cell("د ع و", "I", 1, "mudari"), "يَدْعُو")
        self.assertEqual(self.cell("ر ض ي", "I", 4, "mudari"), "يَرْضَى")
        self.assertEqual(self.cell("ع ط و", "IV", 1, "maful"), "مُعْطًى")   # ʿIzzī L222 «كَالْمُعْطَى»

    def test_mithal_and_doubled(self) -> None:
        self.assertEqual([self.cell("و ع د", "I", 2, "mudari"), self.cell("و ع د", "I", 2, "amr")], ["يَعِدُ", "عِدْ"])
        self.assertEqual(self.cell("و ج ل", "I", 4, "amr"), "اِيجَلْ")
        self.assertEqual(self.cell("م د د", "I", 1, "mudari"), "يَمُدُّ")
        d = self.C.conjugate("م د د", "I", 1)
        self.assertIn("يَمْدُدْ", d["majzumAlt"])   # the fakk (ʿIzzī L146–L152)
        self.assertEqual(self.C.conjugate("ف ر ر", "I", 2)["amrRefused"]["w"], "فِرُّ")   # Marāḥ L531 «لَا يَجُوزُ فِرُّ»

    def test_hamzated_and_lafif(self) -> None:
        self.assertEqual(self.cell("أ خ ذ", "I", 1, "amr"), "خُذْ")      # ʿIzzī L293
        self.assertEqual(self.cell("و ق ي", "I", 2, "amr"), "قِ")         # ʿIzzī L278
        self.assertEqual(self.C.conjugate("و ق ي", "I", 2)["amrWaqf"], "قِهْ")
        self.assertEqual(self.cell("ر أ ي", "I", 3, "mudari"), "يَرَى")    # ʿIzzī L312

    def test_ifta(self) -> None:         # the tāʾ of اِفْتَعَلَ: اِصْطَبَرَ، اِزْدَادَ، اِتَّعَدَ
        self.assertEqual(self.cell("ص ب ر", "VIII", 1, "mazi"), "اِصْطَبَرَ")
        self.assertEqual(self.cell("و ع د", "VIII", 1, "mazi"), "اِتَّعَدَ")


class Passive(unittest.TestCase):
    def test_lab_form_i(self) -> None:   # the Maqṣūd's recitation: قِيلَ يُقَالُ (L862, L865)
        C = Conjugator()
        cls = C.classifier.classify("ق و ل")
        pm, pu = C.passive(cls, "I", C.derive(cls, "I", 1))
        self.assertEqual((pm[0], pu[0]), ("قِيلَ", "يُقَالُ"))

    @staticmethod
    def tables(C: Conjugator, root: str):
        """What the lab draws for the passive of Form I, for every bāb it builds."""
        cls = C.classifier.classify(root)
        built = [C.derive(cls, "I", bab) for bab in range(1, 7)]
        return cls, [C.passive(cls, "I", d) for d in built if d.get("ok")]

    def test_lab_majhul380(self) -> None:   # the cells written from the books before the code: 24 roots × 2 tenses × 14 persons
        X = json.loads((Path(__file__).parent / "majhul380.json").read_text(encoding="utf-8"))
        C = Conjugator()
        self.assertGreaterEqual(len(X["rows"]), 24)
        for row in X["rows"]:
            want = tuple([nfc(w) for w in row[k].split()] for k in ("mazi", "mudari"))
            self.assertEqual([len(w) for w in want], [14, 14])
            _, got = self.tables(C, row["root"])
            self.assertTrue(got, row["root"])
            for p in got:
                self.assertEqual(tuple(p or ()), want, row["root"])
        for root in X["none"]["roots"]:
            _, got = self.tables(C, root)
            self.assertTrue(got and not any(got), root)

    def test_lab_majhul380_leaves_the_rest(self) -> None:   # sound, doubled, hollow, defective, joined lafīf; hamza first or middle in a sound root
        C, old = Conjugator(), FormIPassive()
        for root in ("ن ص ر", "م د د", "ق و ل", "ب ي ع", "غ ز و", "ر م ى", "ر و ي", "ح ي ي", "أ خ ذ", "أ ك ل", "س أ ل", "ر أ س"):
            cls, got = self.tables(C, root)
            for p in got:
                self.assertEqual(p, old.cells(" ".join(cls.rs), cls.type), root)

    def test_book_forms_behind_the_flag(self) -> None:
        page, book = PassiveVowelRule(), PassiveVowelRule(page_compat=False)
        self.assertEqual((page.build("يَبِيعُ", False), book.build("يَبِيعُ", False)), ("يُبِيَعُ", "يُبَاعُ"))
        self.assertEqual((page.build("رَمَى", True), book.build("رَمَى", True)), ("رُمِى", "رُمِيَ"))
        self.assertEqual(book.build("يَنْصُرُ", False), "يُنْصَرُ")   # a sound verb: the flag changes nothing
        self.assertEqual((MafalaBuilder(page_compat=True).build("حبب").out, MafalaBuilder().build("حبب").out), ("مَحْبَبَةٌ", "مَحَبَّةٌ"))   # (v371-E3) the page now builds the book's


class Shelf(unittest.TestCase):
    """Every paradigm the stories store, rebuilt: equal cell for cell up to the tolerated spellings."""

    @staticmethod
    def fold(s: str) -> str:
        s = nfc(s)
        s = re.sub("^ا([ُِ])[ؤئأ]ْ", lambda m: "ا" + m.group(1) + ("و" if m.group(1) == "ُ" else "ي"), s)
        s = re.sub("^أُؤْ", "أُو", re.sub("^إِئْ", "إِي", s))
        s = re.sub("يَ(ّ?)ى$", r"يَ\1ا", s).replace("آ", "ءَا")
        return nfc(re.sub("[أإؤئ]", "ء", s))

    def test_stored_paradigms(self) -> None:
        C, n, exact, other = Conjugator(), 0, 0, []
        for v in ShelfIndex.from_content(CONTENT):
            at = attested(v.morph) if not (v.jamid or v.morph.get("samai")) else None
            cls = C.classifier.classify(v.root) if at else None
            if not cls:
                continue
            d = C.derive(cls, at.form, at.bab or 1)
            if not d.get("ok"):
                continue
            n += 1
            diffs = [(g, w) for k in ("mazi", "mudari", "amr") for g, w in zip(d.get(k) or [], v.morph.get(k) or []) if w and nfc(g) != nfc(w)]
            if not diffs:
                exact += 1
            elif any(self.fold(g) != self.fold(w) for g, w in diffs):
                other.append((v.root, at.form))
        # measured 2026-12-10: 2,025 paradigms, 1,968 exact; the one other is ذ خ ر VIII (اِدَّخَرَ in the text, اِذَّخَرَ built — both in Marāḥ L549)
        self.assertGreaterEqual(n, 2025)
        self.assertGreaterEqual(exact, 1968)
        self.assertLessEqual(len(other), 1, other)


if __name__ == "__main__":
    unittest.main()
