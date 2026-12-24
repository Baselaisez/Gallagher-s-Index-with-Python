# -*- coding: utf-8 -*-
"""(v376-LLM) the strict gate against sentences made to slip through it: the case is right and the office is wrong. No engine is opened: its reading is written here."""
import pathlib, sys, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "llm"))
import edu_gate as G  # noqa: E402

T = lambda role, claim, tier="certain", alts=(): {"kind": "verb" if role == "verb" else "particle" if role == "particle" else "noun", "claim": claim, "role": role, "tier": tier, "alts": list(alts)}
READ = [T("verb", "mabni"), T("fail", "raf"), T("maful", "nasb"), T("particle", "harf"), T("majrur", "jarr")]      # كَتَبَ الطَّالِبُ الدَّرْسَ فِي الْبَيْتِ
WORDS = "كَتَبَ الطَّالِبُ الدَّرْسَ فِي الْبَيْتِ".split()


def gate(text, i, lang="tr", strict=True, **over):
    s = " ".join("⟦%s⟧" % w if k == i else w for k, w in enumerate(WORDS)); t = [dict(x) for x in READ]; t[i].update(over)
    r = {"id": "x", "task": "why", "form": "note", "lang": lang, "user": "Sentence: %s.\nWord: %s" % (s, WORDS[i])}
    return G.gate_text([r], {"x": text}, {"x|s": {"al": 1, "t": t}}, None, strict)["x"]


BAD = [  # (index of the word, text): the state is right in every one of them
    (1, "Mef'ûlün bihtir ve merfûdur."), (1, "Mef'ûlün bih, merfû; alâmeti damme."), (1, "Bu kelime nesnedir, bu yüzden merfûdur."), (1, "Mübtedâdır; merfûdur, alâmeti damme."), (1, "Haber: merfû, alâmeti damme."), (1, "Nâib-i fâildir ve merfûdur."),
    (1, "Kâne'nin ismi olduğu için merfûdur."), (1, "İnne'nin haberidir; merfûdur."), (1, "Fiilin üzerine düştüğü kelimedir; merfûdur."), (1, "Fâil değildir; merfûdur, alâmeti damme."), (1, "Fâildir ve merfûdur; aynı zamanda mübtedâdır."), (1, "Fâildir, merfûdur; mansûb da olabilir."), (1, "Merfûdur, çünkü son harfi dammelidir."),
    (1, "The object of the verb, so it is marfūʿ (rafʿ)."), (1, "It is the mubtadaʾ, in rafʿ; its sign is the ḍamma."), (1, "The predicate (khabar), in rafʿ with the ḍamma."), (1, "The verb is done to it, so it is in rafʿ."), (1, "Not the doer (fāʿil), but it is in rafʿ."), (1, "The deputy doer (nāʾib al-fāʿil), in rafʿ."),
    (2, "Fâildir ve mansûbdur; alâmeti fetha."), (2, "Hâldir, mansûbdur; alâmeti fetha."), (2, "A circumstance (ḥāl), in naṣb with the fatḥa."), (2, "The specifier (tamyīz), in naṣb with the fatḥa."), (2, "İnne'nin ismi, mansûb; alâmeti fetha."), (2, "The doer (fāʿil), in naṣb with the fatḥa."),
    (4, "Muzâfun ileyh, mecrûr; alâmeti kesre."), (4, "The second term of the iḍāfa, in jarr with the kasra."), (4, "Na't (sıfat), mecrûrdur; alâmeti kesre."), (0, "Mübtedâdır; cümlenin başındadır."), (3, "The doer (fāʿil) of the verb before it.")]
GOOD = [(1, "tr", "Fâil (özne): fiili yapan. Fâil merfûâttandır; bu yüzden merfû olmalıdır."), (1, "en", "The doer (fāʿil), in rafʿ with the ḍamma."), (2, "tr", "Mef'ûlün bih (nesne): fiilin üzerine işlendiği. Bu yüzden mansûb olmalıdır."), (2, "en", "The object (mafʿūl bihi), in naṣb with the fatḥa."),
        (4, "tr", "Harf-i cerle mecrûr: bir cer harfinden sonra gelen isim; alâmeti kesre."), (4, "tr", "Harf-i cerle mecrûr; muzâf, bitişik zamir muzâfun ileyh."), (0, "tr", "Mâzî fiil: olmuş bir işi anlatır.")]


class Strict(unittest.TestCase):
    def test_wrong_office_right_case(self):
        self.assertGreaterEqual(len(BAD), 15)
        for i, p in BAD:
            with self.subTest(p): self.assertFalse(gate(p, i, "en" if " the " in p.lower() or " in " in p else "tr")[0], p)

    def test_plain_refuses_a_certain_office_too(self):
        self.assertEqual(gate("Mef'ûlün bihtir ve merfûdur.", 1, strict=False)[1], ["office"]); self.assertTrue(gate("Fâildir ve merfûdur.", 1, strict=False)[0])

    def test_right_ones_pass(self):
        for i, lang, p in GOOD:
            with self.subTest(p): self.assertTrue(gate(p, i, lang)[0], gate(p, i, lang))

    def test_an_open_reading_confirms_nothing(self): self.assertFalse(gate("Fâildir ve merfûdur; alâmeti damme.", 1, tier="open")[0])

    def test_second_half_of_an_irab_line(self):
        ok = [("«إِلَى» حَرْفُ جَرٍّ، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ فِي مَحَلِّ جَرٍّ.", "particle"), ("مَجْرُورٌ بِالْكَسْرَةِ وَهُوَ مُضَافٌ، وَالْهَاءُ مُضَافٌ إِلَيْهِ.", "majrur"), ("فَاعِلٌ مَرْفُوعٌ بِالضَّمَّةِ.", "fail")]
        no = [("«إِلَى» حَرْفُ جَرٍّ، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ فِي مَحَلِّ رَفْعٍ.", "particle"), ("مَجْرُورٌ بِالْكَسْرَةِ وَهُوَ مُضَافٌ، وَالْهَاءُ تَمْيِيزٌ.", "majrur"), ("فِعْلُ أَمْرٍ، وَالْوَاوُ مَفْعُولٌ بِهِ.", "verb"), ("فِعْلٌ مَاضٍ، وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ صِفَةٌ.", "verb"),
              ("مَجْرُورٌ بِالْبَاءِ، وَالْجَارُّ وَالْمَجْرُورُ فِي مَحَلِّ نَصْبٍ بَدَلٌ.", "majrur")]
        for p, er in ok: self.assertTrue(G.second_half(p, er, WORDS), p)
        for p, er in no: self.assertFalse(G.second_half(p, er, WORDS), p)


    def test_a_job_or_a_tie_no_engine_names_is_not_confirmed(self):
        neg, nahy, verb = "حَرْفُ نَفْيٍ، لَا مَحَلَّ لَهُ مِنَ الْإِعْرَابِ.", "«لَا» النَّاهِيَةُ، حَرْفُ نَهْيٍ وَجَزْمٍ، لَا مَحَلَّ لَهُ مِنَ الْإِعْرَابِ.", "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ."
        ok = [("«لَا» نَافِيَةٌ لَا عَمَلَ لَهَا.", neg, "particle"), ("لَا النَّاهِيَةُ حَرْفُ نَهْيٍ وَجَزْمٍ.", nahy, "particle"), ("فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ.", verb, "verb"), ("حَرْفُ نَفْيٍ مَبْنِيٌّ عَلَى السُّكُونِ.", neg, "particle"), ("مَجْرُورٌ بِالْيَاءِ.", "اسْمٌ، مَجْرُورٌ وَعَلَامَةُ جَرِّهِ الْيَاءُ.", "majrur")]
        no = [("«لَا» النَّاهِيَةُ: حَرْفُ نَهْيٍ وَجَزْمٍ.", neg, "particle"), ("«لَا» حَرْفُ نَفْيٍ.", nahy, "particle"), ("الْفَاءُ عَاطِفَةٌ، وَ«لَا» حَرْفُ نَفْيٍ.", neg, "particle"), ("مَجْرُورٌ بِالْكَسْرَةِ — مُتَعَلِّقٌ بِخَضَعَ.", "اسْمٌ مَجْرُورٌ.", "majrur"),
              ("نَعْتٌ لِـ«مُحَمَّدُ» مَرْفُوعٌ.", "نَعْتٌ مَرْفُوعٌ.", "nat"), ("فِعْلٌ مَاضٍ نَاقِصٌ.", verb, "verb"), ("مَجْرُورٌ بِالْأَلِفِ لِأَنَّهُ جَمْعُ مُذَكَّرٍ سَالِمٌ.", "اسْمٌ، مَجْرُورٌ وَعَلَامَةُ جَرِّهِ الْيَاءُ.", "majrur"), ("فِعْلٌ مَاضٍ فِي مَحَلِّ جَرٍّ.", verb, "verb")]
        for p, e, er in ok: self.assertTrue(G.confirmed(p, e, er), p)
        for p, e, er in no: self.assertFalse(G.confirmed(p, e, er), p)

    def test_likely_is_not_certain(self): self.assertFalse(gate("Fâildir ve merfûdur; alâmeti damme.", 1, tier="likely")[0])

if __name__ == "__main__": unittest.main()
