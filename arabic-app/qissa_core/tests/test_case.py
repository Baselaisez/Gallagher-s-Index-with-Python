"""The first naḥw twin (v371-P, round 3): CaseEngine.claim and SignEngine.classify on the page's own rows and the book examples.

The rows are the page's analyzer rows (SentenceAnalyzer.analyze) for shelf sentences, cut to the fields the claim reads; the expected answers
are the page's. The whole shelf is compared by the smoke check «v371-P — the case engine's twins agree» (tools/case_agree.py).
"""
import unittest

from qissa_core.core_grammar.nahw.case import CaseEngine, Claim, Laws, Row
from qissa_core.core_grammar.nahw.sign import SignClassifier

MABNI = frozenset(["هو", "هي", "هم", "هن", "انا", "نحن", "انت", "هذا", "هذه", "ذلك", "الذي", "التي", "الذين", "ما", "من"])
JARR = frozenset(["من", "الى", "إلى", "عن", "على", "في", "ب", "ل", "ك"])
ENG = CaseEngine(Laws(MABNI, JARR))
RZ = lambda c, by="haraka": {"cases": [c], "manner": "lafzi", "by": by}   # noqa: E731


def claims(rows, oracles=None):
    R = [Row(r) for r in rows]
    oracles = oracles or [{} for _ in rows]
    out = []
    for i in range(len(R)):
        c = ENG.claim(R, i, oracles[i], oracles)
        out.append(c.as_page() if c else None)
    return out


class TestClaim(unittest.TestCase):
    def test_jarr_letter_and_the_naat(self):
        # al-asad-wa-al-far 3:s2 «فَصَاحَ الْأَسَدُ بِصَوْتٍ شَدِيدٍ»: built past, rafʿ, the jarr letter fused, its naʿt
        rows = [{"w": "فَصَاحَ", "kind": "verb", "cell": {"tense": "mazi", "form": "صَاحَ"}, "lemma": "صَاحَ", "seg": ["فصاح"], "realize": RZ("mansub")},
                {"w": "الْأَسَدُ", "kind": "noun", "lemma": "أَسَد", "seg": ["الأسد"], "realize": RZ("marfu")},
                {"w": "بِصَوْتٍ", "kind": "noun", "lemma": "صَوْت", "seg": ["بصوت"], "realize": RZ("majrur")},
                {"w": "شَدِيدٍ", "kind": "noun", "lemma": "شَدِيد", "seg": ["شديد"], "realize": RZ("majrur")}]
        self.assertEqual(claims(rows), [{"k": "mabni"}, {"k": "raf"}, {"k": "jarr"}, {"k": "jarr"}])

    def test_particles_the_demonstrative_and_the_mood(self):
        # abu-hanifa-wa-al-safina 2:s6 «أَيَجُوزُ هٰذَا فِي الْعَقْلِ»
        rows = [{"w": "أَيَجُوزُ", "kind": "verb", "cell": {"tense": "mudari", "form": "يَجُوزُ"}, "lemma": "جَازَ", "seg": ["أ", "يجوز"], "realize": RZ("marfu")},
                {"w": "هٰذَا", "kind": "noun", "pk": "ishara", "seg": ["هذا"], "sure": True},
                {"w": "فِي", "kind": "particle", "pk": "jarr", "sure": True},
                {"w": "الْعَقْلِ", "kind": "noun", "lemma": "عَقْل", "seg": ["العقل"], "afterJarr": True, "realize": RZ("majrur")}]
        self.assertEqual(claims(rows), [{"k": "raf"}, {"k": "mabni"}, {"k": "harf"}, {"k": "jarr"}])

    def test_conditional_letter_built_verbs_and_the_zarf(self):
        # al-asad-wa-al-far 2:s2 «وَإِنْ تَرَكْتَنِي خَدَمْتُكَ يَوْمًا»
        rows = [{"w": "وَإِنْ", "kind": "particle", "pk": "shart", "sure": True},
                {"w": "تَرَكْتَنِي", "kind": "verb", "cell": {"tense": "mazi", "form": "تَرَكْتَ"}, "lemma": "تَرَكَ", "enc": "ني", "seg": ["تركت", "ني"], "realize": RZ("majrur")},
                {"w": "خَدَمْتُكَ", "kind": "verb", "cell": {"tense": "mazi", "form": "خَدَمْتُ"}, "lemma": "خَدَمَ", "enc": "ك", "seg": ["خدمت", "ك"], "realize": RZ("marfu")},
                {"w": "يَوْمًا", "kind": "noun", "lemma": "يَوْم", "seg": ["يوما"], "realize": RZ("mansub")}]
        self.assertEqual(claims(rows), [{"k": "harf"}, {"k": "mabni"}, {"k": "mabni"}, {"k": "nasb"}])

    def test_the_compound_number_reads_the_adad_engine(self):
        # al-kafiya 6:s11 «إِلَّا اثْنَيْ عَشَرَ»: the first part's naṣb is the AdadEngine's answer (an oracle), the second is built
        rows = [{"w": "إِلَّا", "kind": "particle", "pk": "istithna", "sure": True},
                {"w": "اثْنَيْ", "kind": "noun", "seg": ["اثني"], "adad330": {"part": 1}, "realize": RZ("majzum", "hadhf")},
                {"w": "عَشَرَ", "kind": "noun", "lemma": "عَشَرَ", "seg": ["عشر"], "adad330": {"part": 2}, "sure": True, "realize": RZ("mansub")}]
        o = [{}, {"adad": {"k": "nasb", "by": "huruf"}}, {}]
        self.assertEqual(claims(rows, o), [{"k": "harf"}, {"k": "nasb", "by": "huruf"}, {"k": "mabni"}])
        self.assertIsNone(claims(rows)[1])   # without the number engine's answer the twin stays silent, as the page would

    def test_the_seat_of_ma_after_maa(self):
        # Shudhūr 62:s6 «إِلَّا مَعَ مَا اتَّصَلَ بِهِ»: after «مَعَ» the «مَا» the claim read as a letter is the built noun (Nahw368.maSeat, v370)
        rows = [{"w": "مَعَ", "kind": "noun"}, {"w": "مَا", "kind": "particle", "pk": "ma", "sure": True},
                {"w": "اتَّصَلَ", "kind": "verb", "cell": {"tense": "mazi"}}]
        got = ENG.SEAT.seat([Row(r) for r in rows], 1, Claim("harf"))
        self.assertEqual(got, Claim("mabni", "maMaa370"))
        self.assertIsNone(ENG.SEAT.seat([Row(r) for r in rows], 1, Claim("mabni")))   # it re-reads only a letter

    def test_the_decade_after_a_verb(self):
        # Qaṭr «فَاجْلِدُوهُمْ ثَمَانِينَ جَلْدَةً»: where the claim is silent, a decade in ـِينَ right after a verb is naṣb
        rows = [Row({"w": "فَاجْلِدُوهُمْ", "kind": "verb"}), Row({"w": "ثَمَانِينَ", "kind": "noun"})]
        self.assertEqual(ENG.DECADE.decide(rows, 1), Claim("nasb", why="decade"))
        self.assertEqual(Claim("nasb", why="decade").as_page(), {"k": "nasb", "why370": "decade"})
        self.assertIsNone(ENG.DECADE.decide([Row({"w": "فِي", "kind": "particle"}), Row({"w": "ثَمَانِينَ", "kind": "noun"})], 1))

    def test_the_ma_that_answers_law(self):
        # Mughnī «لَوْ كَانَ عِنْدِي طَعَامٌ مَا تَرَكْتُهُمْ يَبْكُونَ»: the «مَا» + past verb answering «لَوْ» is the negating letter
        rows = [Row(r) for r in ({"w": "لَوْ", "kind": "particle"}, {"w": "كَانَ", "kind": "verb"}, {"w": "عِنْدِي", "kind": "noun"},
                                 {"w": "طَعَامٌ", "kind": "noun"}, {"w": "مَا", "kind": "noun"}, {"w": "تَرَكْتُهُمْ", "kind": "verb"},
                                 {"w": "يَبْكُونَ", "kind": "verb"})]
        self.assertEqual(ENG.NEG.decide(rows, 4, Claim("mabni"), lambda k: None), Claim("harf", "maLau371"))
        self.assertEqual(ENG.NEG.decide(rows, 4, Claim("raf"), lambda k: None), Claim("raf"))   # it re-reads only a built «مَا»


C = SignClassifier(MABNI).classify


class TestSign(unittest.TestCase):
    def cls(self, w, **opt):
        return (C(w, opt) or {}).get("cls")

    def test_the_lexicon_letter_signs(self):
        # the page's own probes (smoke «v345 — SignEngine reads the letter signs from the lexicon»; Shudhūr src l. 30–54)
        want = {
            ("اثْنَا", "muthanna"): dict(pos="noun", lemma="اِثْنَانِ", tags=["al-muthanna"], kase="raf", next={"w": "عَشَرَ", "pos": "noun"}),
            ("يَدَيْهِ", "muthanna"): dict(pos="noun", lemma="يَد", kase="jarr"),
            ("الزَّيْدُونَ", "jamMudhakkar"): dict(pos="propn", lemma="زَيْد", tags=["jam-mudhakkar-salim"], kase="raf"),
            ("يَغْزُوَا", "khamsaVerbs"): dict(pos="verb", lemma="غَزَا", tags=["afal-khamsa"], kase="jazm"),
            ("تَغْزِي", "khamsaVerbs"): dict(pos="verb", lemma="غَزَا", tags=["afal-khamsa"], kase="jazm"),
            ("فَلْيُصَلُّوا", "khamsaVerbs"): dict(pos="verb", lemma="صَلَّى", kase="jazm"),
            ("نَدِينَا", "mudariSahih"): dict(pos="verb", lemma="دَانَ", kase="nasb", rhyme=True),
            ("تَرَاهُ", "mudariMutall"): dict(pos="verb", lemma="رَأَى", kase="nasb"),
            ("هَمٍّ", "sahih"): dict(pos="noun", lemma="هَمّ", kase="jarr"),
            ("عَمْرُو", "sahih"): dict(pos="noun", lemma="عَمْرو", kase="raf"),
            ("بِقَارُونَ", "mamnu"): dict(pos="prep", tags=["mamnu-min-sarf"], kase="jarr"),
            ("كَالرَّحْمٰنِ", "sahih"): dict(pos="propn", kase="jarr"),
            ("لِلُقْمَانَ", "mamnu"): dict(pos="prep", tags=["mamnu-min-sarf"], kase="jarr"),
            ("أَيَّمَا", "sahih"): dict(pos="noun", lemma="أَيّ", kase="nasb"),
            ("قَنَاتَنَا", "sahih"): dict(pos="noun", lemma="قَنَاة", kase="nasb"),
            ("الزَّيْدَانِ", "muthanna"): dict(pos="noun", kase="raf"),
            ("مُسْلِمُونَ", "jamMudhakkar"): dict(pos="noun", kase="raf"),
            ("هُمْ", "mabni"): dict(pos="pron"),
            ("يَرْمِي", "mudariMutall"): dict(pos="verb", lemma="رَمَى", kase="raf"),
        }
        for (w, cls), opt in want.items():
            self.assertEqual(self.cls(w, **opt), cls, w)
        self.assertNotEqual(self.cls("بِرَبِّي", pos="prep", lemma="بِ", kase="jarr"), "mabni")   # a noun behind a fused letter
        self.assertNotEqual(self.cls("وَاللهِ", pos="part", lemma="وَ", kase="jarr"), "mabni")

    def test_the_joined_alif(self):
        # (v361-N) a final alif that is a joined pronoun's or «مَا»'s is not a maqṣūr's; the real maqṣūr unchanged
        n = lambda w, lemma: self.cls(w, pos="noun", lemma=lemma)   # noqa: E731
        self.assertEqual(n("بَيْنَمَا", "بَيْنَمَا"), "sahih")
        self.assertEqual(n("بَعْدَمَا", "عَدَم"), "sahih")
        self.assertEqual(n("سَعْيَهَا", "سَعْي"), "sahih")
        self.assertEqual(n("أَرْضِنَا", "أَرْض"), "sahih")
        self.assertEqual(n("وَثَانِيهَا", "ثَانِي"), "manqus")
        self.assertNotEqual(n("كَلَإٍ", "كَلَأ"), "maqsur")
        self.assertEqual(n("الدُّنْيَا", "دُنْيَا"), "maqsur")
        self.assertEqual(n("الْفَتَى", "فَتًى"), "maqsur")
        self.assertEqual(n("كِلَاهُمَا", "كِلَا"), "muthanna")

    def test_the_diptote_reads_the_mamnu_engine(self):
        # a diptote by its causes is the MamnuEngine's verdict (an oracle); annexed or behind a kasra it is fully declined
        mv = {"مَسَاجِدَ|false": {"sure": True, "barred": True, "mabni": False, "causes": ["jam-muntaha"]}}
        c = C("مَسَاجِدَ", {"pos": "noun", "kase": "nasb"}, mv)
        self.assertEqual((c["cls"], c["why"]), ("mamnu", "diptote: jam-muntaha"))
        self.assertEqual(C("مَسَاجِدَ", {"pos": "noun", "kase": "nasb"}, {})["cls"], "sahih")


if __name__ == "__main__":
    unittest.main()
