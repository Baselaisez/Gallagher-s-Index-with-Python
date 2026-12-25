"""v380-LEX — the store of the classical lexica and its reader (core_grammar/sarf/mujam380.py).

The facts below were read on the pages themselves (al-Miṣbāḥ, Mukhtār al-Ṣiḥāḥ, Iṣlāḥ al-manṭiq), not taken from the store."""
import dataclasses
import json
import unittest
from pathlib import Path

from qissa_core.core_grammar.sarf import mujam380 as M

ROOT = Path(__file__).resolve().parents[2]
STORE = ROOT / "content/rules/mujam380.json"


def pages(answer, value):
    """(book, volume, page) of everyone who says this value"""
    return {(w.source.code, w.vol, w.page) for f in answer if f.value == value for w in f.witnesses}


class StoreTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(STORE.read_text(encoding="utf-8"))
        cls.m = M.Mujam(cls.data)

    # ---- read on the page

    def test_bab_with_its_page(self):
        a = self.m.bab("ن ز ع", "نَزَعَ")            # Mukhtār 308 «(نَزَعَ) … مِنْ بَابِ ضَرَبَ»
        self.assertEqual(a.values, ("2",))
        self.assertIn(("R", None, 308), pages(a, "2"))
        self.assertTrue(a.facts[0].confirmed)
        self.assertFalse(a.khilaf)
        self.assertIn(("M", 1, 165), pages(self.m.bab("خ د م", "خَدَمَ"), "1"))   # «خَدَمَهُ يَخْدُمُهُ خِدْمَةً»
        self.assertIn(("M", 1, 158), pages(self.m.bab("ح ي ر", "حَارَ"), "4"))    # «يَحَارُ حَيَرًا مِنْ بَابِ تَعِبَ»

    def test_the_vowels_asked_choose_the_verb(self):
        self.assertEqual(self.m.bab("ص ل ح", "صَلُحَ").values, ("5",))            # Miṣbāḥ 1:345 «وَصَلُحَ بِالضَّمِّ لُغَةٌ»
        self.assertEqual(set(self.m.bab("ص ل ح", "صَلَحَ").values), {"1", "3"})   # «مِنْ بَابِ قَعَدَ … وَصَلَحَ يَصْلَحُ»
        self.assertEqual(set(self.m.bab("ص ل ح", "صلح").values), {"1", "3", "5"})

    def test_masdar(self):
        self.assertIn(("M", 1, 165), pages(self.m.masdars("خ د م", "خَدَمَ"), "خِدْمَة"))
        by_bab = [w for f in self.m.masdars("ص و ن", "صَانَ") if f.value == "صَوْن" for w in f.witnesses if w.source.code == "R"]
        self.assertEqual([w.note for w in by_bab], ["by bab"])                    # Mukhtār 181 names the model verb only

    def test_plurals_of_a_whole_list(self):
        a = self.m.plurals("نَصِيب")                  # Miṣbāḥ 2:606 «أَنْصِبَةٌ وَأَنْصِبَاءُ وَنُصُبٌ»
        self.assertLessEqual({"أَنْصِبَة", "أَنْصِبَاء", "نُصُب"}, set(a.values))
        self.assertFalse(a.khilaf)                    # several plurals exclude nothing
        self.assertIn(("M", 1, 291), pages(self.m.plurals("سَنَام"), "أَسْنِمَة"))

    def test_a_plural_of_the_word_s_other_form_is_only_inferred(self):
        # Miṣbāḥ 2:627 «وَالنَّهْرُ بِفَتْحَتَيْنِ لُغَةٌ وَالْجَمْعُ أَنْهَارٌ مِثْلُ سَبَبٍ وَأَسْبَابٍ»: said of نَهَر, printed under نَهْر
        f = [f for e in self.m.words("noun", "نَهْر") for f in e.of("plural", inferred=True) if f.value == "أَنْهَار"]
        self.assertTrue(f)
        self.assertTrue(all(w.how == "inferred" for x in f for w in x.witnesses if (w.source.code, w.page) == ("M", 627)))

    def test_gender_disagreement_keeps_both(self):
        a = self.m.gender("رُوح")
        self.assertTrue(a.khilaf)
        self.assertLessEqual({"m", "both"}, set(a.values))
        self.assertTrue(all(w.quote for f in a for w in f.witnesses))             # a khilāf carries its quotes

    def test_lahn(self):
        hit = self.m.lahn("القَلْعَةِ")               # Iṣlāḥ 131 «مَرْجُ القَلَعَةِ، ولا تقل: القَلْعَةِ»
        self.assertEqual([(r.witness.source.code, r.witness.page) for r in hit], [("S", 131)])
        self.assertEqual(self.m.lahn("القَلَعَةِ"), ())
        self.assertEqual(self.m.lahn("القلعة"), ())    # unvowelled, it may be the right form

    # ---- silence

    def test_nothing_where_nothing_is_said(self):
        for a in (self.m.bab("ظ ظ ظ"), self.m.masdars("ظ ظ ظ"), self.m.governs("ظَظَظَ"), self.m.gender("ظَظْظ"), self.m.plurals("ظَظْظ")):
            self.assertEqual((len(a), a.values, a.khilaf), (0, (), False))
        self.assertEqual(self.m.lahn("ظَظْظ"), ())
        self.assertEqual(self.m.pairs("ظ ظ ظ"), ())
        self.assertEqual(len(self.m.bab("ن ز ع", "نَزُعَ")), 0)                    # the root is there, that verb is not

    def test_inferred_only_on_request(self):
        said, more = self.m.governs("قَصَدَ"), self.m.governs("قَصَدَ", inferred=True)
        self.assertTrue(all(f.attested for f in said))
        self.assertGreater(len(more), len(said))      # «مُتَعَدٍّ», read off an object that follows it
        self.assertNotIn("لِ", more.values)           # (v490) a preposition that only stands behind the verb is no word on its government

    # ---- what the reading of the twelve books found wrong in the extraction (v490)

    def test_no_inferred_preposition_and_no_plural_across_a_gap(self):
        self.assertEqual([e.lemma for e in self.m.entries for f in e.facts if f.kind == "prep" and not f.attested], [])
        for noun, other in (("خَلّ", "أَخِلَّاء"), ("سُور", "سُوَر"), ("دَارَة", "دَوَائِر"), ("آل", "آلَات"), ("سَاج", "سَاجَات")):
            self.assertNotIn(other, self.m.plurals(noun).values)      # of خَلِيل، سُورَة، دَائِرَة، آلَة، سَاجَة

    def test_the_verb_that_keeps_its_waw_stands_apart(self):
        self.assertEqual(self.m.bab("ع و ج", "عَوِجَ").values, ("4",))   # Miṣbāḥ 2:435 «عَوِجَ الْعُودُ … مِنْ بَابِ تَعِبَ»
        self.assertNotIn("4", self.m.bab("ع و ج", "عَاجَ").values)
        self.assertNotIn("4", self.m.bab("م ي ل", "مَالَ").values)
        self.assertIn("4", self.m.bab("خ و ف", "خَافَ").values)          # the hollow verbs that are of that bāb keep it
        self.assertIn("4", self.m.bab("ن و م", "نَامَ").values)

    def test_no_verb_out_of_prose(self):
        for root, verb in (("ه ذ ن", "هَذَنَ"), ("ه ذ ه", "هَذِهَ"), ("ذ ل ك", "ذَلَكَ"), ("و ل م", "وَلَمَ"), ("ن ح ن", "نَحَنَ")):
            self.assertEqual(len(self.m.bab(root, verb)), 0, verb)
        third = [f for f in self.m.bab("ز ع م", "زَعَمَ") if f.value == "3"]
        self.assertEqual([f.confirmed for f in third], [False])          # Miṣbāḥ 1:253 alone; the Dīwān's witness was a line of verse

    def test_a_unit_noun_ends_in_ta(self):
        units = [(e.lemma, f.value) for e in self.m.entries for f in e.facts if f.kind == "unit_noun"]
        self.assertGreater(len(units), 150)
        self.assertEqual([u for u in units if not M.bare(u[0]).endswith("ة")], [])

    # ---- the file

    def test_store_holds(self):
        self.assertLess(STORE.stat().st_size, 1_500_000)
        found = [[e.pos, e.root, e.lemma, k] for e in self.m.entries for k in sorted(M.EXCLUSIVE) if e.khilaf(k)]
        self.assertEqual(found, self.data["khilaf"])
        for e in self.m.entries:
            for f in e.facts:
                self.assertTrue(f.witnesses, (e.lemma, f.kind))

    def test_the_table_the_page_reads(self):
        """(v490) root → bābs with one place a voice; every row says what the store says, and only what an author states or vowels"""
        table = self.m.bab_table()
        self.assertGreater(len(table), 3200)
        self.assertEqual(table["عوج"].split(";")[0][:7], "4M2:435")
        rows = M.BabRow.read(table["قشر"])                     # Miṣbāḥ 2:503 «مِنْ بَابَيْ ضَرَبَ وَقَتَلَ»
        self.assertEqual({r.bab for r in rows[:2]}, {1, 2})
        self.assertEqual(rows[0].places[0], ("M", 2, 503))
        self.assertTrue(rows[0].agreed)
        for root, text in table.items():
            said = {f.value: {(w.source.code, w.vol, w.page) for w in f.witnesses if w.how != "inferred"} for e in self.m.verbs(root) for f in e.of("bab")}
            for r in M.BabRow.read(text):
                everywhere = set().union(*({(w.source.code, w.vol, w.page) for w in f.witnesses if w.how != "inferred"} for e in self.m.verbs(root) for f in e.of("bab") if f.value == str(r.bab)))
                self.assertLessEqual(set(r.places), everywhere, root)
                self.assertIn(str(r.bab), said, root)


class RulesTest(unittest.TestCase):
    """the reader's judgement, on made witnesses"""

    def setUp(self):
        self.src = {c: M.Source(c, c, c, 0, 0, v) for c, v in (("M", "M"), ("R", "R"), ("F", "F"), ("H", "F"))}

    def fact(self, kind, value, *refs):
        return M.Fact("", "x", kind, value, tuple(M.Witness.read(r, self.src) for r in refs))

    def test_a_text_and_its_commentary_are_one_voice(self):
        self.assertFalse(self.fact("bab", "1", "F10", "H1:20").confirmed)
        self.assertTrue(self.fact("bab", "1", "F10", "M1:20").confirmed)

    def test_inferred_confirms_and_contradicts_nothing(self):
        self.assertFalse(self.fact("bab", "1", "R10", "M1:20i").confirmed)
        self.assertFalse(M.disagree([self.fact("gender", "m", "R10"), self.fact("gender", "f", "M1:20i")]))

    def test_disagree(self):
        self.assertTrue(M.disagree([self.fact("bab", "1", "R10"), self.fact("bab", "2", "M1:2")]))
        self.assertFalse(M.disagree([self.fact("bab", "1", "R10", "M1:2"), self.fact("bab", "2", "M1:2")]))   # one adds a bāb
        self.assertFalse(M.disagree([self.fact("plural", "a", "R10"), self.fact("plural", "b", "M1:2")]))

    def test_witness(self):
        w = M.Witness.read("M2:606-607v~¦note¦quote", self.src)
        self.assertEqual((w.vol, w.page, w.page_to, w.how, w.unvowelled, w.note, w.quote), (2, 606, 607, "vowels", True, "note", "quote"))
        with self.assertRaises(ValueError):
            M.Witness.read("606", self.src)
        with self.assertRaises(dataclasses.FrozenInstanceError):
            w.page = 1

    def test_compatible(self):
        self.assertTrue(M.compatible("كتب", "كَتَبَ"))
        self.assertFalse(M.compatible("كُتِبَ", "كَتَبَ"))
        self.assertFalse(M.compatible("الصَّبْر", "الصَّبِر"))
        self.assertTrue(M.compatible("مُوْسَى", "مُوسَى"))


if __name__ == "__main__":
    unittest.main()
