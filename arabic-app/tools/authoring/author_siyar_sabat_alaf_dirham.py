"""Author content/samples/siyar-sabat-alaf-dirham — «سَبْعَةُ آلَافِ دِرْهَمٍ», on the shelf «الْأَخْبَار وَالتَّرَاجِم» (v371-A).

RECEIVED TEXT, VERBATIM: al-Dhahabī, Siyar aʿlām al-nubalāʾ (the Risāla edition as Shamela 10906 carries it), the entry on ʿAbd Allāh ibn
al-Mubārak (no. 112), vol. 8 p. 386: ONE contiguous run of al-Dhahabī's lines — Salama ibn Sulaymān's report of the debt and the steward,
«عَلِيُّ بنُ خَشْرَمٍ: حَدَّثَنِي سَلَمَةُ بنُ سُلَيْمَانَ» … «مَا سَبَقَ بِهِ قَلمِي». Imported verbatim in v371-I:
research/sources/siyar-sabat-alaf-dirham-src.txt; the witness (Dār al-Ḥadīth, Shamela 22669, 7/369) in -witness.txt. The print's vowels are kept
(siyar_layers proves it and lists the vowels we add); the footnote mark «(٢)» is dropped. (siyar-ibn-al-mubarak, v333, left this report out as
«the debt of seven hundred dirhams with the letter to his steward»; it is shelved here on its own.)
Run: python3 tools/authoring/author_siyar_sabat_alaf_dirham.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from imports371_common import *

SLUG = "siyar-sabat-alaf-dirham"
IM = ("ابْنِ الْمُبَارَكِ", "Ibn al-Mubārak", "İbnü'l-Mübârek")
RJ = ("الرَّجُلِ", "the man", "adam")
WK = ("الْوَكِيلِ", "the steward", "vekil")
SL = ("سَلَمَةَ", "Salama", "Seleme")
GH = ("الْغَلَّاتِ", "the yields", "gelirler")
TITLES = [{"ar": "سَبْعَةُ آلَافِ دِرْهَمٍ", "en": "Seven thousand dirhams", "tr": "Yedi bin dirhem"}]
S1 = [
 SEN(1, "ʿAlī ibn Khashram: Salama ibn Sulaymān told me; he said:",
     "Ali b. Haşrem: Bana Seleme b. Süleyman anlattı; dedi ki:",
 [NAME("عَلِيُّ", "ali", "fail", note=tuple(a + b for a, b in zip(HEAD_DH, NT))), BN("raf", ("عَلِيُّ", "ʿAlī", "Ali")), NAME("خَشْرَمٍ", "khashram", "mi", p=":"),
  NOTE(HADDATHANI(), " — وَالْجُمْلَةُ مَقُولُ الْقَوْلِ الْمَحْذُوفِ", "; the clause is what the unsaid «said» says", "; cümle mahzûf «dedi»nin mekūlü"),
  NAME("سَلَمَةُ", "salama-name", "fail", note=NT), BN("raf", ("سَلَمَةُ", "Salama", "Seleme")), NAME("سُلَيْمَانَ", "sulayman", "mi", dipt="nun", p="،"),
  QALA_HID(SL)]),
 SEN(2, "A man came to Ibn al-Mubārak and asked him to pay off a debt he owed;",
     "Bir adam İbnü'l-Mübârek'e geldi ve üzerindeki bir borcu ödemesini istedi;",
 [VERB("جَاءَ", "jaa", "m", g=["hollow-verbs", "mahmuz-verbs"], doer_after=True), NOUN("رَجُلٌ", "rajul", "fail"),
  PREPT("إِلَى", "ila", H("بِـ«جَاءَ»", "«came»", "«câe»ye")), NOUN("ابْنِ", "ibn", "majr", mudaf=True, by="إِلَى"), NAME("الْمُبَارَكِ", "mubarak-name", "mi", p="،"),
  VERB("فَسَأَلَهُ", "saala", "m", g=["mahmuz-verbs"], enc="هُ", encref=IM, hid="هُوَ", ref=RJ, pre=("fa",), note=(" — يَتَعَدَّى إِلَى مَفْعُولَيْنِ، وَهٰذَا أَوَّلُهُمَا", " — it takes two objects; this is the first", " — iki mef'ûl alır; bu birincisidir")),
  PART("أَنْ", "an-masdariyya", "حَرْفٌ مَصْدَرِيٌّ وَنَصْبٍ — وَالْمَصْدَرُ الْمُؤَوَّلُ (قَضَاءَ دَيْنٍ) فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ ثَانٍ لِـ«سَأَلَ».",
       "أَنْ, which makes a maṣdar and puts the verb in nasb — the maṣdar («paying a debt») is the second object of «asked».", "«En» masdar ve nasb harfi — masdar («borç ödeme») «seele»nin ikinci mef'ûlü.", ["an-masdariyya", "mafulayn"]),
  VERB("يَقْضِيَ", "qada-verb", "us", g=["naqis-verbs"], hid="هُوَ", ref=IM, note=(" — وَظَهَرَتِ الْفَتْحَةُ عَلَى الْيَاءِ لِخِفَّتِهَا", " — the fatḥa shows on the ya, being light", " — fetha hafif olduğu için yâ üzerinde görünür")),
  NOUN("دَيْنًا", "dayn", "maful"),
  PRON_J("عَلَيْهِ", "ala", "هِ", H("بِمَحْذُوفٍ نَعْتٍ لِـ«دَيْنًا»", "an omitted adjective of «a debt»", "«deynen»in mahzûf na'tına"), ref=RJ, p="،")]),
 SEN(3, "and he wrote for him to a steward of his.",
     "O da onun için kendi vekillerinden birine yazdı.",
 [VERB("فَكَتَبَ", "kataba", "m", hid="هُوَ", ref=IM, pre=("fa",)),
  PRON_J("لَهُ", "li", "هُ", H("بِـ«كَتَبَ»", "«wrote»", "«ketebe»ye"), ref=RJ),
  PREPT("إِلَى", "ila", H("بِـ«كَتَبَ»", "«wrote»", "«ketebe»ye")), NOUN("وَكِيلٍ", "wakil", "majr", by="إِلَى"),
  PRON_J("لَهُ", "li", "هُ", H("بِمَحْذُوفٍ نَعْتٍ لِـ«وَكِيلٍ»", "an omitted adjective of «a steward»", "«vekîlin»in mahzûf na'tına"), ref=IM, p=".")]),
 SEN(4, "When the letter reached him, the steward said to him: How much is the debt you asked him to pay?",
     "Mektup ona ulaşınca vekil adama: Ödemesini istediğin borç ne kadar? dedi.",
 [PART("فَلَمَّا", "lamma", "الْفَاءُ عَاطِفَةٌ، وَلَمَّا ظَرْفٌ بِمَعْنَى «حِينَ» مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ مُتَعَلِّقٌ بِجَوَابِهِ، مُضَافٌ إِلَى الْجُمْلَةِ بَعْدَهُ.",
       "The fa conjoins; لَمَّا «when», an adverb built on sukūn in the seat of nasb, hanging on its answer, annexed to the clause after it.",
       "Fâ atıf; «lemmâ» «-ınca» anlamında zarf, mahallen mansûb; cevabına müteallik, sonraki cümleye muzâf.", ["maful-fih"], pre=("fa",)),
  VERB("وَرَدَ", "warada", "m", g=["mithal-verbs"], doer_after=True, cl=LAMMA_SHART),
  PRON_J("عَلَيْهِ", "ala", "هِ", H("بِـ«وَرَدَ»", "«reached»", "«varada»ya"), ref=WK),
  NOUN("الْكِتَابُ", "kitab", "fail", p="،"),
  VERB("قَالَ", "qala", "m", g=["hollow-verbs"], doer_after=True, cl=JAWAB_LAMMA),
  PRON_J("لَهُ", "li", "هُ", H("بِـ«قَالَ»", "«said»", "«kâle»ye"), ref=RJ),
  NOUN("الْوَكِيلُ", "wakil", "fail", p=":"),
  PART("كَمِ", "kam", "اسْمُ اسْتِفْهَامٍ عَنِ الْعَدَدِ مَبْنِيٌّ عَلَى السُّكُونِ، وَحُرِّكَ بِالْكَسْرِ لِالْتِقَاءِ السَّاكِنَيْنِ، فِي مَحَلِّ رَفْعٍ خَبَرٌ مُقَدَّمٌ — وَتَمْيِيزُهُ مَحْذُوفٌ: كَمْ دِرْهَمًا.",
       "«How many?», a question noun about number, built on sukūn and moved with kasra before the following sukūn, the fronted khabar in the seat of raf' — its specifier is left out («how many dirhams»).",
       "Sayı soran soru ismi «kem», sükûn üzere mebnî; iki sâkin karşılaştığı için kesre ile harekelendi; mahallen merfû, öne alınmış haber — temyîzi mahzûf: «kaç dirhem».", ["al-istifham", "mubtada-khabar"], pos="pron"),
  NOUN("الدَّيْنُ", "dayn", "mubtm"),
  PART("الَّذِي", "alladhi", "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ نَعْتٌ لِـ«الدَّيْنُ».", "A relative noun «which», built on sukūn, an adjective of «the debt» in the seat of raf'.",
       "İsm-i mevsûl «ellezî», sükûn üzere mebnî, «ed-deyn»in na'tı, mahallen merfû.", ["ism-mawsul", "naat-sifa"], pos="pron"),
  VERB("سَأَلْتَهُ", "saala", "mta", g=["mahmuz-verbs"], enc="هُ", encref=IM, cl=SILA_),
  NOUN("قَضَاءَهُ", "qada-fulfil", "maful2", enc="هُ", ref=("الدَّيْنِ — وَهُوَ الْعَائِدُ", "the debt — the pronoun that returns to «which»", "borç — mevsûle dönen âid"),
       g=["masdar"], p="؟")]),
 SEN(5, "He said: Seven hundred dirhams.",
     "Dedi ki: Yedi yüz dirhem.",
 [QALA_HID(RJ),
  NOUN("سَبْعُ", "sab-seven", "khmh", mudaf=True, g=["asma-al-adad-fil-kafiya"], note=(" — تَقْدِيرُهُ: هُوَ سَبْعُ مِائَةِ دِرْهَمٍ", " — understood: «it is seven hundred dirhams»", " — takdiri: «o, yedi yüz dirhemdir»")),
  NOUN("مِائَةِ", "mia", "mi", mudaf=True, g=["asma-al-adad-fil-kafiya"]),
  NOUN("دِرْهَمٍ", "dirham", "mi", note=(" — وَهُوَ تَمْيِيزُ الْمِائَةِ مَجْرُورٌ بِإِضَافَتِهَا إِلَيْهِ", " — the specifier of «hundred», in jarr by the iḍāfa", " — «mie»nin temyîzi, izâfetle mecrûr"), p=".")]),
 SEN(6, "And behold, ʿAbd Allāh had written to him to give him seven thousand dirhams;",
     "Bir de ne görsün, Abdullah ona yedi bin dirhem vermesini yazmış;",
 [PART("وَإِذَا", "idha-fujaiyya", "الْوَاوُ اسْتِئْنَافِيَّةٌ، وَإِذَا لِلْمُفَاجَأَةِ — ظَرْفُ مَكَانٍ عِنْدَ قَوْمٍ، حَرْفٌ عِنْدَ آخَرِينَ.",
       "The waw resumes; إِذَا of surprise — «and behold» (an adverb of place for some grammarians, a particle for others).",
       "Vâv isti'nâf içindir; «izâ» müfâcee içindir — bazılarına göre mekân zarfı, bazılarına göre harf.", ["idha-shartiyya"], pre=("wa",)),
  NOUN("عَبْدُ", "abd", "mubt", mudaf=True), ALLAH_MI(),
  QAD(), VERB("كَتَبَ", "kataba", "m", hid="هُوَ", ref=("عَبْدِ اللهِ", "ʿAbd Allāh", "Abdullah"), cl=KH_MUB_CL),
  PRON_J("لَهُ", "li", "هُ", H("بِـ«كَتَبَ»", "«wrote»", "«ketebe»ye"), ref=WK),
  PART("أَنْ", "an-masdariyya", "حَرْفٌ مَصْدَرِيٌّ وَنَصْبٍ — وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«كَتَبَ».",
       "أَنْ, which makes a maṣdar and puts the verb in nasb — the maṣdar is the object of «wrote».", "«En» masdar ve nasb harfi — masdar «ketebe»nin mef'ûlü.", ["an-masdariyya"]),
  VERB("يُعْطِيَهُ", "aata", "us", form="form-iv-verbs", g=["naqis-verbs"], enc="هُ", encref=RJ, hid="هُوَ", ref=WK,
       note=(" — وَظَهَرَتِ الْفَتْحَةُ عَلَى الْيَاءِ؛ يَتَعَدَّى إِلَى مَفْعُولَيْنِ، وَالْهَاءُ أَوَّلُهُمَا", " — the fatḥa shows on the ya; it takes two objects, the hāʾ the first", " — fetha yâ üzerinde görünür; iki mef'ûl alır, hâ birincisidir")),
  NOUN("سَبْعَةَ", "saba-seven", "maful2", mudaf=True, g=["asma-al-adad-fil-kafiya"]),
  NOUN("آلَافِ", "alf", "mi", mudaf=True, note=(" — جَمْعُ أَلْفٍ", " — plural of أَلْف", " — elf'in çoğulu")),
  NOUN("دِرْهَمٍ", "dirham", "mi", p="؛")]),
 SEN(7, "so the steward went back to him and said: The yields are used up.",
     "Vekil ona tekrar başvurdu ve: Gelirler tükendi, dedi.",
 [VERB("فَرَاجَعَهُ", "rajaa-iii", "m", form="form-iii-verbs", enc="هُ", encref=("عَبْدِ اللهِ", "ʿAbd Allāh", "Abdullah"), doer_after=True, pre=("fa",)),
  NOUN("الْوَكِيلُ", "wakil", "fail", p="،"),
  QALA_HID(WK, pre=("wa",)),
  PART("إِنَّ", "inna", "حَرْفُ تَوْكِيدٍ وَنَصْبٍ مُشَبَّهٌ بِالْفِعْلِ مَبْنِيٌّ عَلَى الْفَتْحِ.", "إِنَّ «indeed», which puts its noun in nasb.", "«İnne» te'kîd ve nasb harfi.", ["inna-wa-akhawatuha"]),
  NOUN("الْغَلَّاتِ", "ghalla-yield", "isminna", sign="sfp", note=(" — جَمْعُ غَلَّةٍ", " — plural of غَلَّة", " — galle'nin çoğulu")),
  QAD(), VERB("فَنِيَتْ", "faniya", "mt", g=["naqis-verbs"], hid="هِيَ", ref=GH, cl=KH_INNA_CL, p=".")]),
 SEN(8, "ʿAbd Allāh wrote to him: If the yields are used up, then life too is used up; so pay out to him what my pen has gone ahead with.",
     "Abdullah ona şöyle yazdı: Eğer gelirler tükendiyse, ömür de tükendi; o hâlde kalemimin önceden yazdığını ona ver.",
 [VERB("فَكَتَبَ", "kataba", "m", doer_after=True, pre=("fa",)),
  PRON_J("إِلَيْهِ", "ila", "هِ", H("بِـ«كَتَبَ»", "«wrote»", "«ketebe»ye"), ref=WK),
  NOUN("عَبْدُ", "abd", "fail", mudaf=True), ALLAH_MI(p=":"),
  PART("إِنْ", "in-shartiyya", "حَرْفُ شَرْطٍ جَازِمٌ مَبْنِيٌّ عَلَى السُّكُونِ — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«كَتَبَ» عَلَى الْحِكَايَةِ.",
       "إِنْ «if», the conditional particle that puts verbs in jazm — the sentence is what he wrote, the object of «wrote» as quoted.", "«İn» câzim şart harfi — cümle hikâye yoluyla «ketebe»nin mef'ûlü.", ["in-shartiyya"]),
  VERB("كَانَتِ", "kana", "mt", form="kana-wa-akhawatuha", g=["hollow-verbs"], doer_after=False,
       note=(" — نَاقِصٌ، وَحُرِّكَتِ التَّاءُ بِالْكَسْرِ لِالْتِقَاءِ السَّاكِنَيْنِ، وَهُوَ فِي مَحَلِّ جَزْمٍ فِعْلُ الشَّرْطِ", " — defective, its ta moved with kasra before the following sukūn; in the seat of jazm as the condition",
             " — nâkıs; tâ iki sâkin karşılaştığı için kesre ile harekelendi; şart fiili olarak mahallen meczûm")),
  NOUN("الْغَلَّاتُ", "ghalla-yield", "ismk"),
  QAD(), VERB("فَنِيَتْ", "faniya", "mt", g=["naqis-verbs"], hid="هِيَ", ref=GH, cl=KH_KANA, p="،"),
  PART("فَإِنَّ", "inna", "الْفَاءُ رَابِطَةٌ لِجَوَابِ الشَّرْطِ، وَإِنَّ حَرْفُ تَوْكِيدٍ وَنَصْبٍ — وَالْجُمْلَةُ فِي مَحَلِّ جَزْمٍ جَوَابُ الشَّرْطِ.",
       "The fa ties the answer to the condition; إِنَّ «indeed» puts its noun in nasb — the clause is the condition's answer, in the seat of jazm.",
       "Fâ şartın cevabını bağlar; «inne» te'kîd ve nasb harfi — cümle şartın cevabı, mahallen meczûm.", ["inna-wa-akhawatuha", "al-fa-fi-jawab-al-shart"], pre=("fa",)),
  NOUN("الْعُمْرَ", "umr", "isminna"),
  NOUN("أَيْضًا", "aydan", "mm", note=(" — لِفِعْلٍ مَحْذُوفٍ تَقْدِيرُهُ: آضَ أَيْضًا، أَيْ: رَجَعَ", " — of an omitted verb, آضَ «to return»: «likewise»", " — mahzûf «âde» fiilinin: «yine, aynı şekilde»")),
  QAD(), VERB("فَنِيَ", "faniya", "m", g=["naqis-verbs"], hid="هُوَ", ref=("الْعُمْرِ", "life", "ömür"), cl=KH_INNA_CL, p="؛"),
  VERB("فَأَجِزْ", "ajaza-permit", "amr", form="form-iv-verbs", g=["hollow-verbs"], pre=("fa-isti",),
       note=(" — وَحُذِفَتْ عَيْنُهُ لِالْتِقَاءِ السَّاكِنَيْنِ؛ أَجَازَ لَهُ الْمَالَ: أَمْضَاهُ لَهُ وَأَعْطَاهُ", " — its middle radical dropped where two quiescent letters meet; أَجَازَ لَهُ: to pass a sum for someone, to pay it out",
             " — ayn'ül-fiili iki sâkin karşılaştığı için düştü; أَجَازَ لَهُ: birine bir parayı onaylayıp vermek")),
  PRON_J("لَهُ", "li", "هُ", H("بِـ«أَجِزْ»", "«pay out»", "«ecez»e"), ref=RJ),
  PART("مَا", "ma-mawsula", "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«أَجِزْ».", "A relative noun «what», built on sukūn, in the seat of nasb as the object of «pay out».",
       "İsm-i mevsûl «mâ», sükûn üzere mebnî, «ecez»in mef'ûlü olarak mahallen mansûb.", ["ism-mawsul", "maful-bihi"], pos="pron"),
  VERB("سَبَقَ", "sabaqa", "m", doer_after=True, cl=SILA_),
  PRON_J("بِهِ", "bi", "هِ", H("بِـ«سَبَقَ»", "«went ahead»", "«sebeka»ya"), ref=("«مَا» — وَهُوَ الْعَائِدُ", "the «what» — the pronoun that returns to it", "«mâ» — âid")),
  NOUN("قَلَمِي", "qalam", "fail", sign="ya", enc="ي", ref=("عَبْدِ اللهِ", "ʿAbd Allāh", "Abdullah"), p=".")]),
]
CHAPS = [S1]
NEW_GLOSS = {
 "khashram": NP("خَشْرَم", "Khashram — a man's name (ʿAlī ibn Khashram al-Marwazī's father)", "Haşrem — erkek adı (Ali b. Haşrem el-Mervezî'nin babası)", level=5),
 "ghalla-yield": NN("غَلَّة", "غ ل ل", "the yield, the revenue of land or property (pl. غَلَّات)", "gelir, mahsul (çoğ. gallât)", level=5),
 "rajaa-iii": NV("رَاجَعَ", "ر ج ع", "III", "to go back to someone (about a matter), to query him again", "birine (bir iş için) tekrar başvurmak"),
}
V_NEW = {"rajaa-iii": SG.derived(SG.B3, SG.W3, "ُ", "رَاجَع", "رَاجِع", "رَاجِع", "مُرَاجَعَة", "مُرَاجِع", "مُرَاجَع", "رُوجِعَ", "يُرَاجَعُ",
                                 "مِنْ بَابِ الْمُفَاعَلَةِ: رَاجَعَهُ فِي الْأَمْرِ يُرَاجِعُهُ مُرَاجَعَةً: عَاوَدَهُ فِيهِ.")}
GLOSS_HERE = {"ali": ("ʿAlī — here ʿAlī ibn Khashram al-Marwazī (d. 257 AH)", "Ali — burada Ali b. Haşrem el-Mervezî (ö. 257)"),
              "salama-name": ("Salama — here Salama ibn Sulaymān al-Marwazī, Ibn al-Mubārak's pupil", "Seleme — burada İbnü'l-Mübârek'in talebesi Seleme b. Süleyman el-Mervezî"),
              "sulayman": ("Sulaymān — here Salama's father", "Süleyman — burada Seleme'nin babası")}
_bad, OURS = siyar_layers(SLUG, CHAPS)
assert not _bad, ("a printed vowel changed", _bad)
WDIFF = witness_diff(SLUG)
HOCA = [("«كَمِ الدَّيْنُ» — «كَمْ» taken as the fronted khabar before a definite noun, its specifier left out", "«kemi'd-deyn» — belirli isimden önce «kem» öne alınmış haber, temyîzi mahzûf sayıldı"),
        ("«سَبْعُ مِائَةِ دِرْهَمٍ» parsed as the khabar of an omitted mubtadaʾ; the print writes «مائة» with its alif, kept", "«seb'u mieti dirhemin» mahzûf mübtedânın haberi; baskı «مائة»yı elifle yazar, korundu"),
        ("«فَأَجِزْ لَهُ» read from أَجَازَ «to pass, pay out (a sum)»; the shared entry «ajaza-permit» glosses «to permit»", "«fe-ecez lehû» أَجَازَ «(bir parayı) onaylayıp vermek»ten okundu; ortak kayıt «ajaza-permit» «izin vermek» der"),
        ("«إِنْ كَانَتِ … فَإِنَّ الْعُمْرَ أَيْضًا قَدْ فَنِيَ» — the answer's fa before إِنَّ, the clause in the seat of jazm", "«in kâneti … fe-inne'l-umra eydan kad feniye» — cevap fâsı «inne»den önce, cümle mahallen meczûm")]
MANIFEST = manifest_siyar(SLUG, 4, {"ar": "سَبْعَةُ آلَافِ دِرْهَمٍ", "en": "Seven Thousand Dirhams", "tr": "Yedi Bin Dirhem"},
  {"ar": "ابْنُ الْمُبَارَكِ يَقْضِي دَيْنَ رَجُلٍ", "en": "Ibn al-Mubārak pays a man's debt", "tr": "İbnü'l-Mübârek bir adamın borcunu öder"},
  "the entry on ʿAbd Allāh ibn al-Mubārak (no. 112)", "Abdullah b. el-Mübârek maddesi (no. 112)", "تَرْجَمَةُ عَبْدِ اللهِ بْنِ الْمُبَارَكِ (رَقْمُ ١١٢)", 8, "386", "vol. 7, p. 369",
  "from «عَلِيُّ بنُ خَشْرَمٍ: حَدَّثَنِي سَلَمَةُ بنُ سُلَيْمَانَ» to «مَا سَبَقَ بِهِ قَلمِي» — Salama ibn Sulaymān's report, whole",
  "«عَلِيُّ بنُ خَشْرَمٍ: حَدَّثَنِي سَلَمَةُ بنُ سُلَيْمَانَ»den «مَا سَبَقَ بِهِ قَلمِي»ye kadar — Seleme b. Süleyman'ın rivayeti, tam olarak",
  "مِنْ «عَلِيُّ بْنُ خَشْرَمٍ: حَدَّثَنِي سَلَمَةُ بْنُ سُلَيْمَانَ» إِلَى «مَا سَبَقَ بِهِ قَلَمِي»", OURS, WDIFF, hoca=HOCA)
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW_GLOSS, MANIFEST, GLOSS_HERE, V_NEW=V_NEW)
