"""Author content/samples/mathal-mawaid-urqub — «مَوَاعِيدُ عُرْقُوبٍ», ʿUrqūb and the palm tree (v376-STO).

RECEIVED TEXT, VERBATIM: al-Maydānī, Majmaʿ al-amthāl (Shamela 12929), 2:311 § 4070 (Shamela p. 4161), who quotes Abū ʿUbayd; one correction against
Abū ʿUbayd's own book (Shamela 135, p. 87): research/sources/mathal-mawaid-urqub-src.txt and -witness.txt.
Run: python3 tools/authoring/author_mathal_mawaid_urqub.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stories376_common import *

SLUG = "mathal-mawaid-urqub"
UQ = ("عُرْقُوبٍ", "ʿUrqūb", "Urkûb"); BRO = ("الْأَخِ", "the brother", "kardeş"); PALM = ("النَّخْلَةِ", "the palm", "hurma ağacı")
TITLES = [{"ar": "مَوَاعِيدُ عُرْقُوبٍ", "en": "ʿUrqūb's Promises", "tr": "Urkûb'un Vaatleri"}]
def LET(): return VERB("دَعْهَا", "wadaa-let", "amr", g=["mithal-verbs", "imperative-amr"], enc="هَا", encref=PALM, cl=MAQUL)
def UNTIL(noun, lex, en, tr): return [LET(), HATTA_JARR(), KANA("تَصِيرَ", "ushatta", ism=("هِيَ", PALM), lex="sara"), NOUN(noun, lex, "khk", note=(" (خَبَرُ «تَصِيرَ»)", " (of «become»)", " («tasîra»nın haberi)"), p=".")]
def WHEN(full, lex, form, g=()): return [LAMMA(), VERB(full, lex, "mt", form=form, g=g, hid="هِيَ", ref=PALM, cl=LAMMA_SHART), VERB("قَالَ", "qala", "m", g=["hollow-verbs"], hid="هُوَ", ref=UQ, cl=JAWAB_LAMMA, p=":")]
S1 = [
 SEN(1, "Abū ʿUbayd said: He was a man of the ʿAmālīq.", "Ebû Ubeyd dedi ki: O, Amâlika'dan bir adamdı.",
 [QALA_AFTER(), NOUN("أَبُو", "ab", "fail", sign="5", mudaf=True), NAME("عُبَيْدٍ", "ubayd-name", "mi", p=":"),
  HUWA("هُوَ", ref=UQ), NOUN("رَجُلٌ", "rajul", "khabar", note=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ مَقُولُ الْقَوْلِ", "; the sentence is what is said", "; cümle mekūlü'l-kavl")), PREPT("مِنَ", "min", KHM("نَعْتٍ لِـ«رَجُلٌ»", "adjective of «a man»", "«racülün»ün na'tına")), NAME("الْعَمَالِيقِ", "amaliq", "majr", by="مِنْ", p=".")]),
 SEN(2, "A brother of his came to him, asking.", "Bir kardeşi ona, bir şey istemeye geldi.",
 [VERB("أَتَاهُ", "ata", "ma", g=["naqis-verbs", "mahmuz-verbs"], enc="هُ", encref=UQ, doer_after=True), NOUN("أَخٌ", "akh", "fail"), PRON_J("لَهُ", "li", "هُ", KHM("نَعْتٍ لِـ«أَخٌ»", "adjective of «a brother»", "«ahun»un na'tına"), ref=UQ),
  VERB("يَسْأَلُهُ", "saala", "u", g=["mahmuz-verbs"], hid="هُوَ", ref=BRO, enc="هُ", encref=UQ, cl=HALCL, p=".")]),
 SEN(3, "ʿUrqūb said to him: «When this palm puts out its spadix, the spadix is yours.»", "Urkûb ona dedi ki: «Bu hurma ağacı tomurcuk verince, tomurcuğu senindir.»",
 [QALA_AFTER(pre=("fa",)), PRON_J("لَهُ", "li", "هُ", hg("قَالَ", "said", "«kâle»ye"), ref=BRO), NAME("عُرْقُوبٌ", "urqub", "fail", p=":"),
  IDHA_SH(), VERB("أَطْلَعَتْ", "atlaa", "mt", form="form-iv-verbs", doer_after=True, cl=IDHA_SHART), HADHIHI("فِي مَحَلِّ رَفْعٍ فَاعِلٌ", "in the seat of raf' as the doer", "mahallen merfû fâil", g=["fail"]), NOUN("النَّخْلَةُ", "nakhla", "badal", "raf", of=("هَذِهِ", "this", "bu")),
  PRON_J("فَلَكَ", "li", "كَ", KHM("خَبَرٍ مُقَدَّمٍ", "predicate, placed first", "öne alınmış habere"), ref=BRO, pre=("fa-jaw",)), NOUN("طَلْعُهَا", "tal-spadix", "mubtm", enc="هَا", ref=PALM, note=(" — وَالْجُمْلَةُ جَوَابُ إِذَا", "; the sentence answers إِذَا", "; cümle izâ'nın cevabıdır"), p=".")]),
 SEN(4, "When it put it out, he came to him for the promise.", "Ağaç tomurcuk verince, kardeşi vaadi için ona geldi.",
 [LAMMA(), VERB("أَطْلَعَتْ", "atlaa", "mt", form="form-iv-verbs", hid="هِيَ", ref=PALM, cl=LAMMA_SHART), VERB("أَتَاهُ", "ata", "ma", g=["naqis-verbs", "mahmuz-verbs"], hid="هُوَ", ref=BRO, enc="هُ", encref=UQ, cl=JAWAB_LAMMA),
  NOUN("لِلْعِدَةِ", "ida-promise", "majr", pre=("li",), note=HG(hg("أَتَاهُ", "came to him", "«etâhu»ya")), p=".")]),
 SEN(5, "He said: «Leave it until it is green dates.»", "Urkûb: «Bırak, çağla hurma olsun» dedi.", [QALA_HID(UQ, pre=("fa",)), *UNTIL("بَلَحًا", "balah", "", "")]),
 SEN(6, "When it had green dates he said: «Leave it until they colour.»", "Çağla verince: «Bırak, renklensin» dedi.", [*WHEN("أَبْلَحَتْ", "ablaha", "form-iv-verbs"), *UNTIL("زَهْوًا", "zahw-dates", "", "")]),
 SEN(7, "When they coloured he said: «Leave it until they are soft and ripe.»", "Renklenince: «Bırak, taze hurma olsun» dedi.", [*WHEN("زَهَتْ", "zaha", None, ["naqis-verbs"]), *UNTIL("رُطَبًا", "rutab", "", "")]),
 SEN(8, "When they were ripe he said: «Leave it until they are dry dates.»", "Olgunlaşınca: «Bırak, kuru hurma olsun» dedi.", [*WHEN("أَرْطَبَتْ", "artaba", "form-iv-verbs"), *UNTIL("تَمْرًا", "tamr", "", "")]),
 SEN(9, "When they were dry, ʿUrqūb went to the palm by night and cut its dates,", "Kuruyunca Urkûb geceleyin ağaca gidip hurmaları kesti;",
 [LAMMA(), VERB("أَتْمَرَتْ", "atmara", "mt", form="form-iv-verbs", hid="هِيَ", ref=PALM, cl=LAMMA_SHART), VERB("عَمَدَ", "amada", "m", doer_after=True, cl=JAWAB_LAMMA), PRON_J("إِلَيْهَا", "ila", "هَا", hg("عَمَدَ", "went", "«amede»ye"), ref=PALM), NAME("عُرْقُوبٌ", "urqub", "fail"),
  PREPT("مِنَ", "min", hg("عَمَدَ", "went", "«amede»ye")), NOUN("اللَّيْلِ", "layl", "majr", by="مِنْ"), VERB("فَجَدَّهَا", "jadda-cut", "m", g=["doubled-verbs"], hid="هُوَ", ref=UQ, enc="هَا", encref=PALM, pre=("fa",), p="،")]),
 SEN(10, "and gave his brother nothing.", "kardeşine de hiçbir şey vermedi.",
 [LAM_J(pre=("wa",)), VERB("يُعْطِ", "aata", "uj-ilal", g=["naqis-verbs", "mafulayn"], form="form-iv-verbs", hid="هُوَ", ref=UQ), NOUN("أَخَاهُ", "akh", "maful", sign="5", enc="هُ", ref=UQ), NOUN("شَيْئًا", "shay", "maful2", p="،")]),
 SEN(11, "So he became a proverb for breaking one's word.", "Böylece sözünde durmamakta darbımesel oldu.",
 [KANA("فَصَارَ", "m", ism=("هُوَ", UQ), lex="sara", pre=("fa",)), NOUN("مَثَلًا", "mathal", "khk", note=(" (خَبَرُ «صَارَ»)", " (of «became»)", " («sâra»nın haberi)")), PREPT("فِي", "fi", KHM("نَعْتٍ لِـ«مَثَلًا»", "adjective of «a proverb»", "«meselen»in na'tına")), NOUN("الْخُلْفِ", "khulf", "majr", by="فِي", p=".")]),
]
NEW = {
 "amaliq": NP("الْعَمَالِيق", "al-ʿAmālīq — the Amalekites, a people of old Arabia", "Amâlika — eski Arabistan'da bir kavim", level=3),
 "urqub": NP("عُرْقُوب", "ʿUrqūb — the man whose promises became a proverb", "Urkûb — vaatleri darbımesel olan adam", level=2),
 "tal-spadix": NN("طَلْع", "ط ل ع", "the spadix of the palm — its first flower-sheath, eaten fresh", "hurma tomurcuğu — ağacın ilk çiçek kını, taze yenir", level=3),
 "balah": NN("بَلَح", "ب ل ح", "green, unripe dates", "çağla hurma, ham hurma", level=3),
 "ablaha": NV("أَبْلَحَ", "ب ل ح", "IV", "(of a palm) to bear green dates", "(hurma ağacı) çağla vermek", level=3),
 "zahw-dates": NN("زَهْو", "ز ه و", "dates turning red or yellow", "kızarmaya, sararmaya başlayan hurma", level=3),
 "rutab": NN("رُطَب", "ر ط ب", "fresh ripe dates", "taze olgun hurma", level=3),
 "artaba": NV("أَرْطَبَ", "ر ط ب", "IV", "(of a palm) to bear ripe dates", "(hurma ağacı) taze hurma vermek", level=3),
 "atmara": NV("أَتْمَرَ", "ت م ر", "IV", "(of a palm) to bear dry dates", "(hurma ağacının) meyvesi kuru hurma olmak", level=3),
 "jadda-cut": NV("جَدَّ", "ج د د", "I", "to cut (the fruit of a palm)", "(hurma) kesmek, toplamak", level=3),
 "khulf": NN("خُلْف", "خ ل ف", "breaking a promise", "sözünde durmama, vaadinden dönme", level=3),
}
def _palm(a, b, masdar, fail, note): return SG.derived(SG.B4, SG.W4, "ُ", a, b, b2[a], masdar, fail, None, None, None, note)
b2 = {"أَبْلَح": "أَبْلِح", "أَرْطَب": "أَرْطِب", "أَتْمَر": "أَتْمِر"}
V_NEW = {
 "ablaha": _palm("أَبْلَح", "بْلِح", "إِبْلَاح", "مُبْلِح", "لَازِمٌ: أَبْلَحَتِ النَّخْلَةُ: صَارَ مَا عَلَيْهَا بَلَحًا."),
 "artaba": _palm("أَرْطَب", "رْطِب", "إِرْطَاب", "مُرْطِب", "لَازِمٌ: أَرْطَبَتِ النَّخْلَةُ: صَارَ مَا عَلَيْهَا رُطَبًا."),
 "atmara": _palm("أَتْمَر", "تْمِر", "إِتْمَار", "مُتْمِر", "لَازِمٌ: أَتْمَرَتِ النَّخْلَةُ: صَارَ مَا عَلَيْهَا تَمْرًا."),
 "jadda-cut": LIKE("adda-count", [("ع", "ج")], masdar="جَدّ", ismFail="جَادّ", ismMaful="مَجْدُود", majhulMazi="جُدَّ", majhulMudari="يُجَدُّ", note="مُضَاعَفٌ: جَدَّ النَّخْلَ يَجُدُّهُ: صَرَمَهُ وَقَطَعَ ثَمَرَهُ."),
}
GLOSS_HERE = {"atlaa": ("(of a palm) to put out its spadix; to show", "(hurma ağacı) tomurcuk vermek; göstermek"), "zaha": ("(of dates) to turn red or yellow", "(hurma) kızarmak, sararmak"),
              "mathal": ("a proverb, a byword", "darbımesel, atasözü"), "rajul": ("a man", "adam"), "amada": ("to go straight to, to make for (إِلَى)", "doğruca gitmek, yönelmek («ilâ» ile)"),
              "ubayd-name": ("ʿUbayd — in «Abū ʿUbayd» al-Qāsim ibn Sallām (d. 224 AH), whose Book of Proverbs is the oldest full one we have", "Ubeyd — «Ebû Ubeyd» el-Kāsım b. Sellâm (ö. 224); emsâl kitabı elimizdeki en eski kapsamlı kitaptır")}
CHAPS = [S1]
CORR = [("أطلهت", "أَطْلَعَتْ")]
MANIFEST = manifest376(SLUG, 3, TITLES[0],
    {"ar": "يُقَالُ لِمَنْ يَعِدُ وَلَا يَفِي", "en": "Said of a man who promises again and again and never gives", "tr": "Durmadan söz verip hiç tutmayan kimse için söylenir"},
    "maydani", ("٢/٣١١، الْمَثَلُ ٤٠٧٠ (صَفْحَةُ الشَّامِلَةِ ٤١٦١)", "2:311, proverb 4070 (Shamela p. 4161)", "2:311, 4070. mesel (Şâmile s. 4161)"),
    ("مِنْ «قَالَ أَبُو عُبَيْدٍ: هُوَ رَجُلٌ» إِلَى «مَثَلًا فِي الْخُلْفِ»", "one whole tale, from «قال أبو عبيد: هو رجل من العماليق» to «فصار مثلا في الخلف»", "«قال أبو عبيد: هو رجل من العماليق»den «فصار مثلا في الخلف»e kadar tam bir hikâye"),
    corrections=CORR, witness=("كِتَابُ الْأَمْثَالِ لِأَبِي عُبَيْدٍ نَفْسِهِ (الشَّامِلَةُ ١٣٥، ص ٨٧): «فلما أطلعت أتاه للعدة»", "Abū ʿUbayd's own Book of Proverbs, which al-Maydānī quotes here (Shamela 135, p. 87): «فلما أطلعت أتاه للعدة»", "Meydânî'nin burada naklettiği Ebû Ubeyd'in kendi «Emsâl»i (Şâmile 135, s. 87): «فلما أطلعت أتاه للعدة»"),
    left=("بَعْدَهُ فِي الْكِتَابِ بَيْتٌ لِلْأَشْجَعِيِّ لَمْ نَنْقُلْهُ", "a verse by al-Ashjaʿī follows in the book and is not taken", "kitapta ardından el-Eşcaî'nin bir beyti gelir; alınmadı"),
    said=("of a man who promises again and again and never gives.", "durmadan söz verip hiç tutmayan kimse için."),
    hoca=[("«جَدَّهَا» (cut the palm's fruit) read from جَدَّ النَّخْلَ, as the text's shadda has it", "«جَدَّهَا» (hurmasını kesti) metnin şeddesiyle «cedde'n-nahle»den okundu")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE, V_NEW=V_NEW, CORR=CORR)
