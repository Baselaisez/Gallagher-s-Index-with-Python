"""Author content/samples/iqd-al-shabi-wa-al-hajjaj — al-Shaʿbī errs because the governor erred (v491-STA).

RECEIVED TEXT, VERBATIM: Ibn ʿAbd Rabbih, al-ʿIqd al-farīd 2:6 (Shamela 23789, p. 365): research/sources/iqd-al-shabi-wa-al-hajjaj-src.txt
«عطاءك» and the answer «ألفين» are quoted mistakes (the tokens carry «lahn»); «عطاؤك» and «ألفان» after them are right.
Run: python3 tools/authoring/author_iqd_al_shabi_wa_al_hajjaj.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from nukat491_common import *

SLUG = "iqd-al-shabi-wa-al-hajjaj"
SB = ("الشَّعْبِيِّ", "al-Shaʿbī", "Şa'bî"); HJ = ("الْحَجَّاجِ", "al-Ḥajjāj", "Haccâc"); ANS = ("هَذَا الْجَوَابِ", "this answer", "bu cevap")
TITLES = [{"ar": "الشَّعْبِيُّ وَالْحَجَّاجُ", "en": "Al-Shaʿbī and al-Ḥajjāj", "tr": "Şa'bî ve Haccâc"}]
def KAM(): return PART("كَمْ", "kam", "اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ خَبَرٌ مُقَدَّمٌ، وَتَمْيِيزُهُ مَحْذُوفٌ: كَمْ دِرْهَمًا.", "كَمْ «how much?», a question noun built on sukūn, in the seat of raf' as the khabar, placed first; what it counts is left out: «how many dirhams».", "«Kem» (ne kadar?) soru ismi, sükûn üzere mebnî, haber-i mukaddem olarak mahallen merfû; temyîzi mahzûf: kaç dirhem.", ["al-istifham", "al-kinayat-wal-zuruf-al-mabniyya"], pos="noun")
S1 = [
 SEN(1, "Al-Shaʿbī came in to al-Ḥajjāj, who said to him: «How much is your pay?» (and he gave «pay» the wrong ending)", "Şa'bî, Haccâc'ın yanına girdi. Haccâc ona: «Maaşın ne kadar?» dedi (ve «maaş» kelimesinin sonunu yanlış söyledi).",
 [VERB("وَدَخَلَ", "dakhala", "m", doer_after=True, pre=("wa-isti",)), NAME("الشَّعْبِيُّ", "shabi", "fail"), PREPT("عَلَى", "ala", hg("دَخَلَ", "came in", "«dehale»ye")), NAME("الْحَجَّاجِ", "hajjaj-ibn-yusuf", "majr", by="عَلَى", p="،"),
  QALA_HID(HJ, pre=("fa",), p=None), PRON_J("لَهُ", "li", "هُ", hg("قَالَ", "said", "«kâle»ye"), ref=SB, p=":"), KAM(),
  LAHN(NOUN("عَطَاءَكَ", "ata-gift", "mubtm", enc="كَ", p="؟"), "عَطَاؤُكَ", "al-Ḥajjāj gives the subject the vowel of an object", "Haccâc özneye mef'ûl harekesi verir", ("، بِالضَّمَّةِ لِأَنَّهُ الْمَسْؤُولُ عَنْهُ", ", with the ḍamma: it is the thing asked about", ", damme ile: sorulan şey odur"), g=["mubtada-khabar"])]),
 SEN(2, "He said: «Two thousand.» (with the ending of an object)", "Şa'bî: «İki bin» dedi (mef'ûl hâlinde).",
 [QALA_HID(SB), LAHN(NOUN("أَلْفَيْنِ", "alf", "khmh", sign="du", p="."), "أَلْفَانِ", "al-Shaʿbī answers in the governor's own way", "Şa'bî, valinin konuştuğu gibi cevap verir", ("، بِالْأَلِفِ", ", with the alif", ", elif ile"), g=["al-muthanna"])]),
 SEN(3, "He said: «Woe to you! How much is your pay?»", "Haccâc: «Yazık sana! Maaşın ne kadar?» dedi.",
 [QALA_HID(HJ), NOUN("وَيْحَكَ", "wayh", "mm", enc="كَ", ref=SB, note=(" — بِفِعْلٍ مَحْذُوفٍ وُجُوبًا، وَهِيَ كَلِمَةُ تَرَحُّمٍ وَعِتَابٍ", " — of a verb always left out: a word of pity and reproach", " — fiili vücûben mahzûf; acıma ve sitem sözü"), p="!"),
  KAM(), NOUN("عَطَاؤُكَ", "ata-gift", "mubtm", enc="كَ", ref=SB, p="؟")]),
 SEN(4, "He said: «Two thousand.»", "Şa'bî: «İki bin» dedi.",
 [QALA_HID(SB), LINK(NOUN("أَلْفَانِ", "alf", "khmh", sign="du", note=(" — تَقْدِيرُهُ: عَطَائِي أَلْفَانِ", "; that is: «my pay is two thousand»", " — takdîri: maaşım iki bindir"), p="."), "al-muthanna")]),
 SEN(5, "He said: «Then why did you make a mistake that a man like you does not make?»", "Haccâc: «Öyleyse senin gibi birinin hata yapmayacağı bir şeyde niçin hata yaptın?» dedi.",
 [QALA_HID(HJ), PART("فَلِمَ", "lima", "اللَّامُ حَرْفُ جَرٍّ، وَ«مَ» اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ فِي مَحَلِّ جَرٍّ، حُذِفَتْ أَلِفُهُ لِدُخُولِ حَرْفِ الْجَرِّ عَلَيْهِ.", "«why?» — the lam is a jarr letter, and «مَ» the question noun مَا in the seat of jarr, its alif dropped because a jarr letter comes before it.",
                       "«niçin?» — lâm cer harfi; «me» soru ismi «mâ»dır, mahallen mecrûr, cer harfi girdiği için elifi düşmüştür.", ["al-istifham", "huruf-jarr"], pre=("fa-fas",), pos="pron"),
  VERB("لَحَنْتَ", "lahana-err", "mta"), PART("فِيمَا", "fi", "«فِي» حَرْفُ جَرٍّ، وَ«مَا» اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«لَحَنْتَ».", "فِي, a jarr letter, with the relative مَا «what» in the seat of jarr; the phrase hangs on «made a mistake».", "«Fî» cer harfi, ism-i mevsûl «mâ» mahallen mecrûr; câr-mecrûr «lehante»ye müteallik.", ["huruf-jarr", "ism-mawsul"], pos="prep"),
  LA_NAFIYA(), VERB("يَلْحَنُ", "lahana-err", "u", doer_after=True, cl=SILA_), PRON_J("فِيهِ", "fi", "هِ", hg("يَلْحَنُ", "make a mistake", "«yelhanu»ya"), ref=("«مَا»", "«what»", "«mâ»")), NOUN("مِثْلُكَ", "mithl", "fail", enc="كَ", ref=SB, p="؟")]),
 SEN(6, "He said: «The governor made a mistake, so I made one; and the governor spoke correctly, so I spoke correctly.", "Şa'bî dedi ki: «Emîr hata yaptı, ben de yaptım; emîr doğru söyledi, ben de doğru söyledim.",
 [QALA_HID(SB), VERB("لَحَنَ", "lahana-err", "m", doer_after=True), NOUN("الْأَمِيرُ", "amir", "fail"), VERB("فَلَحَنْتُ", "lahana-err", "mtu", pre=("fa",), p="،"),
  VERB("وَأَعْرَبَ", "araba", "m", form="form-iv-verbs", doer_after=True, pre=("wa",)), NOUN("الْأَمِيرُ", "amir", "fail"), VERB("فَأَعْرَبْتُ", "araba", "mtu", form="form-iv-verbs", pre=("fa",), p="؛")]),
 SEN(7, "It was not for me, when the governor makes a mistake, to speak correctly against him,", "Emîr hata yaparken benim ona karşı doğru konuşmam olmazdı;",
 [LAM_J(("wa",)), KANA("أَكُنْ", "uj", ism=("أَنَا", SB)), VERB("لِيَلْحَنَ", "lahana-err", "usjuh", doer_after=True, pre=("li-juh",), note=(" — وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ جَرٍّ بِاللَّامِ، مُتَعَلِّقٌ بِخَبَرِ «أَكُنْ» الْمَحْذُوفِ", "; the maṣdar it makes is in jarr after the lam and hangs on the omitted khabar of «I was not»", "; te'vîlî masdar lâm ile mahallen mecrûr, «ekün»ün mahzûf haberine müteallik")),
  NOUN("الْأَمِيرُ", "amir", "fail"), VERB("فَأُعْرِبَ", "araba", "usatf", form="form-iv-verbs", hid="أَنَا", ref=SB, pre=("fa",)),
  PART("أَنَا", "ana", "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ تَوْكِيدٌ لِلْفَاعِلِ الْمُسْتَتِرِ.", "A detached pronoun, built on sukūn, in the seat of raf' as the emphasis of the hidden doer.", "Munfasıl zamir, sükûn üzere mebnî, gizli fâilin te'kîdi olarak mahallen merfû.", ["al-tawkid-al-lafzi-wal-manawi"], pos="pron"),
  PRON_J("عَلَيْهِ", "ala", "هِ", hg("أُعْرِبَ", "speak correctly", "«u'ribe»ye"), ref=("الْأَمِيرِ", "the governor", "emîr"), p="،")]),
 SEN(8, "and so be like one who shames him for his mistake and sets himself above him by speaking better before him!»", "o zaman onu hatası yüzünden azarlayan ve sözün doğrusunu ondan önce söylemekle ona üstünlük taslayan biri gibi olurdum!»",
 [KANA("فَأَكُونَ", "usatf", ism=("أَنَا", SB), pre=("fa",)), NOUN("كَالْمُقَرِّعِ", "muqarri", "majr", pre=("ka",), note=HG(KHM("خَبَرِ «أَكُونَ»", "khabar of «be»", "«ekûne»nin haberine"))),
  PRON_J("لَهُ", "li", "هُ", hg("الْمُقَرِّعِ", "one who shames", "«mukarri'»a"), ref=("الْأَمِيرِ", "the governor", "emîr")), NOUN("بِلَحْنِهِ", "lahn-mistake", "majr", pre=("bi",), enc="هِ", ref=("الْأَمِيرِ", "the governor", "emîr"), note=HG(hg("الْمُقَرِّعِ", "one who shames", "«mukarri'»a")), p="،"),
  NOUN("وَالْمُسْتَطِيلِ", "mustatil-above", "atf", "jarr", of=("الْمُقَرِّعِ", "one who shames", "«mukarri'»"), pre=("wa",)), PRON_J("عَلَيْهِ", "ala", "هِ", hg("الْمُسْتَطِيلِ", "who sets himself above", "«müstatîl»e"), ref=("الْأَمِيرِ", "the governor", "emîr")),
  NOUN("بِفَضْلِ", "fadl", "majr", pre=("bi",), mudaf=True, note=HG(hg("الْمُسْتَطِيلِ", "who sets himself above", "«müstatîl»e"))), NOUN("الْقَوْلِ", "qawl", "mi"), NOUN("قَبْلَهُ", "qabla", "zarf", enc="هُ", ref=("الْأَمِيرِ", "the governor", "emîr"), note=("، مُتَعَلِّقٌ بِـ«الْقَوْلِ»", "; it hangs on «speaking»", "; «kavl»e müteallik"), p="!")]),
 SEN(9, "This answer of his pleased al-Ḥajjāj, and he gave him money.", "Bu cevap Haccâc'ın hoşuna gitti ve ona mal verdi.",
 [VERB("فَأَعْجَبَهُ", "ajaba-please", "m", form="form-iv-verbs", doer_after=True, enc="هُ", encref=HJ, pre=("fa",)), ISHARA_T("ذَلِكَ", "dhalika", "فِي مَحَلِّ رَفْعٍ فَاعِلٌ", "in the seat of raf' as the doer", "fâil olarak mahallen merfû", g=["fail"]),
  PRON_J("مِنْهُ", "min", "هُ", hg("أَعْجَبَ", "pleased", "«a'cebe»ye"), ref=SB), VERB("وَوَهَبَهُ", "wahaba", "m", g=["mithal-verbs"], hid="هُوَ", ref=HJ, enc="هُ", encref=SB, pre=("wa",)), NOUN("مَالًا", "mal", "maful2", p=".")]),
]
NEW = {"lahana-err": NV("لَحَنَ", "ل ح ن", "I", "to make a mistake in speech, to give a word the wrong ending", "konuşurken i'râb hatası yapmak", level=4),
 "lahn-mistake": NN("لَحْن", "ل ح ن", "a mistake in speech, a wrong ending", "konuşma hatası, i'râb hatası", level=4),
 "muqarri": NN("مُقَرِّع", "ق ر ع", "one who scolds and shames (active participle of قَرَّعَ)", "azarlayan, ayıplayan (قَرَّعَ'nın ism-i fâili)", level=6),
 "mustatil-above": NN("مُسْتَطِيل", "ط و ل", "one who sets himself above others (active participle of اسْتَطَالَ عَلَيْهِ)", "üstünlük taslayan (اسْتَطَالَ عَلَيْهِ'nin ism-i fâili)", level=6)}
V_NEW = {"lahana-err": SG.sound1("fataha", "لَحَن", "لْحَن", "اِلْحَن", "لَحْن", "لَاحِن", None, None, None, "لَحَنَ فِي كَلَامِهِ: أَخْطَأَ فِي الْإِعْرَابِ.")}
GLOSS_HERE = {"ata-gift": ("a grant, a soldier's or scholar's yearly pay from the treasury", "ihsan; hazineden verilen yıllık maaş"), "araba": ("to give words their right endings, to speak correctly (Form IV)", "kelimelerin sonunu doğru söylemek, düzgün konuşmak (if'âl)"),
 "alf": ("a thousand", "bin"), "amir": ("a commander, a governor", "emîr, vali"), "mithl": ("like; مِثْلُكَ: a man like you", "gibi; مِثْلُكَ: senin gibi biri"), "ajaba-please": ("to please (Form IV)", "hoşuna gitmek (if'âl)"),
 "fadl": ("excess, superiority", "fazlalık, üstünlük"), "kam": ("how much? how many? (a question noun)", "ne kadar? kaç? (soru ismi)"), "wahaba": ("to give as a gift", "hibe etmek, bağışlamak"), "mal": ("money, property", "mal, para")}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 3, {"ar": "الشَّعْبِيُّ وَالْحَجَّاجُ", "en": "Al-Shaʿbī and al-Ḥajjāj", "tr": "Şa'bî ve Haccâc"},
    {"ar": "أَلْفَيْنِ أَمْ أَلْفَانِ؟", "en": "The governor erred, so I erred", "tr": "Emîr hata yaptı, ben de yaptım"},
    "iqd", ("ج ٢ ص ٦ (صَفْحَةُ الشَّامِلَةِ ٣٦٥)", "2:6 (Shamela p. 365)", "2:6 (Şâmile s. 365)"),
    ("خَبَرٌ وَاحِدٌ تَامٌّ مِنْ «وَدَخَلَ الشَّعْبِيُّ» إِلَى «وَوَهَبَهُ مَالًا»", "one whole report, from «ودخل الشعبي» to «ووهبه مالا»", "«ودخل الشعبي»den «ووهبه مالا»ya kadar tam bir haber"),
    vow="part", kept=[("«عَطَاءَكَ» وَ«أَلْفَيْنِ»، وَهُمَا لَحْنٌ مَقْصُودٌ أُعْلِمَ عَلَيْهِ", "«عطاءك» and «ألفين»: mistakes made on purpose in the tale, each marked", "«عطاءك» ve «ألفين»: hikâyede bilerek yapılan hatalar; her biri işaretlendi")],
    hoca=[("s7 «ولم أكن ليلحن الأمير فأعرب أنا عليه»: the lam read as the lam of denial, the maṣdar hanging on the omitted khabar; «فأعرب» and «فأكون» joined to it in nasb", "s7 «ولم أكن ليلحن الأمير فأعرب أنا عليه»: lâm cühûd lâmı okundu, masdar mahzûf habere müteallik; «فأعرب» ve «فأكون» ona ma'tûf olarak mansûb"),
          ("s8 «قبله» taken with «القول»: speaking before him", "s8 «قبله» «القول»e bağlandı: ondan önce söylemek"),
          ("the report has no chain; al-Shaʿbī's answer is told as tact, not as fear", "haberin isnadı yoktur; Şa'bî'nin cevabı korku değil, nezaket olarak anlatılır")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE, V_NEW=V_NEW)
