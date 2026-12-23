"""Author content/samples/adhkiya-al-fath-wa-al-mutasim — the boy al-Fatḥ and the caliph's ring (v376-STO).

RECEIVED TEXT, VERBATIM: Ibn al-Jawzī, Kitāb al-Adhkiyāʾ (Shamela 6938), p. 202 (Shamela p. 198), one report:
research/sources/adhkiya-al-fath-wa-al-mutasim-src.txt.
Run: python3 tools/authoring/author_adhkiya_al_fath_wa_al_mutasim.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stories376_common import *

SLUG = "adhkiya-al-fath-wa-al-mutasim"
MU = ("الْمُعْتَصِمِ", "al-Muʿtaṣim", "Mu'tasım"); KH = ("خَاقَانَ", "Khāqān", "Hâkan"); FA = ("الْفَتْحِ", "al-Fatḥ", "el-Feth"); FASS = ("الْفَصِّ", "the stone", "yüzük taşı")
TITLES = [{"ar": "الْفَتْحُ وَالْخَاتَمُ", "en": "Al-Fatḥ and the Ring", "tr": "el-Feth ve Yüzük"}]
S1 = [
 SEN(1, "It reached us that al-Muʿtaṣim rode to Khāqān to visit him, and al-Fatḥ was then a boy.", "Bize ulaştığına göre Mu'tasım, Hâkan'ı ziyaret etmek için ata bindi; el-Feth o gün bir çocuktu.",
 [VERB("وَبَلَغَنَا", "balagha", "m", enc="نَا", encref=("الْمُؤَلِّفِ وَمَنْ مَعَهُ", "the author and those with him", "yazar ve beraberindekiler"), pre=("wa-isti",), note=("، وَفَاعِلُهُ الْمَصْدَرُ الْمُؤَوَّلُ مِنْ «أَنَّ» وَمَا بَعْدَهَا", "; its doer is the maṣdar made by أَنَّ and what follows", "; fâili «enne» ve sonrasının oluşturduğu masdardır")),
  INNA_P("أَنَّ", "anna"), NAME("الْمُعْتَصِمَ", "mutasim-caliph", "isminna-anna"),
  VERB("رَكِبَ", "rakiba", "m", hid="هُوَ", ref=MU, cl=KH_ANNA), PREPT("إِلَى", "ila", hg("رَكِبَ", "rode", "«rakibe»ye")), NAME("خَاقَانَ", "khaqan", "majr", by="إِلَى", dipt="ujma"),
  VERB("يَعُودُهُ", "ada-visit", "u", g=["hollow-verbs"], hid="هُوَ", ref=MU, enc="هُ", encref=KH, cl=HALCL, p="،"),
  NAME("وَالْفَتْحُ", "fath-khaqan", "mubt", pre=("wa-hal",), note=HAL_WAW), NOUN("صَبِيٌّ", "sabi-boy", "khabar"),
  tok("يَوْمَئِذٍ", "yawmaidhin", "noun", ["maful-fih"], "ظَرْفُ زَمَانٍ مَنْصُوبٌ بِالْفَتْحَةِ، وَ«إِذٍ» مُضَافٌ إِلَيْهِ، وَالتَّنْوِينُ عِوَضٌ عَنْ جُمْلَةٍ مَحْذُوفَةٍ — مُتَعَلِّقٌ بِمَحْذُوفٍ نَعْتٍ لِـ«صَبِيٌّ».",
      "«on that day» — an adverb of time in nasb, annexed to إِذْ, whose tanwin stands for a clause left out; it hangs on an omitted adjective of «a boy».", "«o gün» — mansûb zaman zarfı, «iz»e muzâf; tenvin mahzûf cümlenin yerinedir; «sabiyyün»ün mahzûf na'tına müteallik.", punct=".")]),
 SEN(2, "Al-Muʿtaṣim said to him: «Which is finer: the house of the Commander of the Faithful, or your father's house?»", "Mu'tasım ona: «Hangisi daha güzel: müminlerin emîrinin evi mi, yoksa babanın evi mi?» dedi.",
 [QALA_AFTER(pre=("fa",)), PRON_J("لَهُ", "li", "هُ", hg("قَالَ", "said", "«kâle»ye"), ref=FA), NAME("الْمُعْتَصِمُ", "mutasim-caliph", "fail", p=":"),
  tok("أَيُّمَا", "ayy", "noun", ["al-istifham", "mubtada-khabar"], "اسْمُ اسْتِفْهَامٍ مُبْتَدَأٌ مَرْفُوعٌ بِالضَّمَّةِ، وَمَا زَائِدَةٌ — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ مَقُولُ الْقَوْلِ.",
      "A question noun, «which of the two?», the mubtadaʾ in raf' by the ḍamma; the مَا is extra; the sentence is what is said.", "Soru ismi, «ikisinden hangisi?», damme ile merfû mübtedâ; «mâ» zâid; cümle mekūlü'l-kavl.", segments=[seg("أَيُّ", "ayy", "noun"), seg("مَا", "ma-zaida", "part")]),
  NOUN("أَحْسَنُ", "ahsan", "khabar", note=("، غَيْرُ مُنَوَّنٍ لِلْوَصْفِيَّةِ وَوَزْنِ الْفِعْلِ", " — no tanwin: an adjective on a verb's pattern", " — tenvinsiz: fiil vezninde vasıf"), p=":"),
  NOUN("دَارُ", "dar", "badal", "raf", mudaf=True, of=("أَيُّمَا", "which", "hangisi")), *AMIR_MUMININ("mi"),
  PART("أَوْ", "aw", "حَرْفُ عَطْفٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "أَوْ «or» conjoins.", "«Ev» atıf harfi.", ["atf-nasaq"]),
  NOUN("دَارُ", "dar", "atf", "raf", mudaf=True, of=("دَارُ", "the house", "ev")), NOUN("أَبِيكَ", "ab", "mi", sign="5", enc="كَ", ref=FA, p="؟")]),
 SEN(3, "He said: «When the Commander of the Faithful is in my father's house, it is the finer.»", "Dedi ki: «Müminlerin emîri babamın evindeyken, daha güzel olan orasıdır.»",
 [QALA_HID(FA), IDHA_SH(), KANA("كَانَ", "m", ism="after", cl=IDHA_SHART), *AMIR_MUMININ("ismk"), PREPT("فِي", "fi", KHM("خَبَرِ كَانَ", "predicate of كَانَ", "kâne'nin haberine")),
  NOUN("دَارِ", "dar", "majr", by="فِي", mudaf=True), NOUN("أَبِي", "ab", "mi", sign="ya", enc="ي", ref=FA, p="،"),
  NOUN("أَحْسَنُ", "ahsan", "khmh", note=(" تَقْدِيرُهُ: هِيَ (أَيْ: دَارُ أَبِي) — وَالْجُمْلَةُ جَوَابُ إِذَا، وَلَيْسَ فِي النَّصِّ فَاءٌ", ": «it» (my father's house); the sentence answers إِذَا, and the print has no fa before it", ": «o» (babamın evi); cümle izâ'nın cevabıdır, baskıda önünde fâ yoktur"), p=".")]),
 SEN(4, "Then he showed him a ring-stone on his hand, and said: «Have you ever seen, Fatḥ, anything finer than this stone?»", "Sonra ona elindeki bir yüzük taşını gösterdi ve: «Ey Feth! Bu taştan daha güzelini gördün mü?» dedi.",
 [VERB("فَأَرَاهُ", "ara", "ma", g=["naqis-verbs", "mahmuz-verbs", "mafulayn"], form="form-iv-verbs", hid="هُوَ", ref=MU, enc="هُ", encref=FA, pre=("fa",)),
  NOUN("فَصًّا", "fass", "maful2"), PREPT("فِي", "fi", KHM("نَعْتٍ لِـ«فَصًّا»", "adjective of «a stone»", "«fassan»ın na'tına")), NOUN("يَدِهِ", "yad", "majr", by="فِي", enc="هِ", ref=MU, p="،"),
  QALA_HID(MU, pre=("fa",)),
  PART("هَلْ", "hal-istifham", "حَرْفُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "هَلْ asks a yes-or-no question.", "«Hel» soru harfi.", ["al-istifham"]),
  VERB("رَأَيْتَ", "raa", "mta", g=["naqis-verbs", "mahmuz-verbs"], cl=MAQUL), YA(),
  tok("فَتْحُ", "fath-khaqan", "propn", ["al-mabni-ghayr-al-lazim-al-maqtu-an-al-idafa-wal-munada"], "مُنَادًى مُفْرَدٌ عَلَمٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ نَصْبٍ.", "The one called, a single proper name, built on the ḍamma in the seat of nasb.", "Münâdâ, müfred alem; damme üzere mebnî, mahallen mansûb."),
  NOUN("أَحْسَنَ", "ahsan", "maful", note=("، غَيْرُ مُنَوَّنٍ لِلْوَصْفِيَّةِ وَوَزْنِ الْفِعْلِ", " — no tanwin: an adjective on a verb's pattern", " — tenvinsiz: fiil vezninde vasıf")),
  PREPT("مِنْ", "min", hg("أَحْسَنَ", "finer", "«ahsen»e")), HADHA("فِي مَحَلِّ جَرٍّ بِـ«مِنْ»", "in the seat of jarr after مِنْ", "«min» ile mahallen mecrûr"), NOUN("الْفَصِّ", "fass", "badal", "jarr", of=("هَذَا", "this", "bu"), p="؟")]),
 SEN(5, "He said: «Yes: the hand it is on.»", "Dedi ki: «Evet: üzerinde bulunduğu el.»",
 [QALA_HID(FA, pre=("fa",)),
  PART("نَعَمْ", "naam", "حَرْفُ جَوَابٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا مَحَلَّ لَهُ مِنَ الْإِعْرَابِ.", "نَعَمْ «yes», a particle of answer, built, with no seat.", "«Neam» cevap harfi, mebnî, mahalli yoktur.", ["al-istifham"], p="،"),
  NOUN("الْيَدُ", "yad", "khmh", note=(" تَقْدِيرُهُ: هُوَ (أَيْ: مَا رَأَيْتُهُ أَحْسَنَ)", ": «it», the finer thing I have seen", ": «o», gördüğüm daha güzel şey")),
  PART("الَّتِي", "allati", "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ نَعْتٌ لِـ«الْيَدُ».", "A relative, «which», built, in the seat of raf' as an adjective of «the hand».", "İsm-i mevsûl, mebnî, «el-yed»in na'tı, mahallen merfû.", ["ism-mawsul", "naat-sifa"], pos="pron"),
  HUWA("هُوَ", ref=FASS), PRON_J("فِيهَا", "fi", "هَا", ("بِمَحْذُوفٍ خَبَرِ الْمُبْتَدَأِ، وَالْجُمْلَةُ صِلَةُ الْمَوْصُولِ", "an omitted predicate, and the sentence is the relative's ṣila", "mahzûf habere; cümle sıladır;"), ref=("الْيَدِ", "the hand", "el"), p=".")]),
]
NEW = {
 "mutasim-caliph": NP("الْمُعْتَصِم", "al-Muʿtaṣim — Abū Isḥāq al-Muʿtaṣim bi-llāh, ʿAbbāsid caliph (218–227 AH)", "Mu'tasım — Ebû İshâk el-Mu'tasım-Billâh, Abbâsî halifesi (218–227)", level=2),
 "khaqan": NP("خَاقَان", "Khāqān — a commander at al-Muʿtaṣim's court, the father of al-Fatḥ", "Hâkan — Mu'tasım'ın sarayında bir kumandan, el-Feth'in babası", level=2),
 "fath-khaqan": NP("الْفَتْح", "al-Fatḥ ibn Khāqān (d. 247 AH) — here a boy; later the vizier of al-Mutawakkil and a great reader of books", "el-Feth b. Hâkan (ö. 247) — burada çocuk; sonra Mütevekkil'in vezîri ve büyük bir kitap okuru", level=2),
 "fass": NN("فَصّ", "ف ص ص", "the stone set in a ring", "yüzük taşı, kaş", level=3),
}
GLOSS_HERE = {"ayy": ("which? (أَيُّمَا: which of the two?)", "hangi? («eyyümâ»: ikisinden hangisi?)"), "ma-zaida": ("the added مَا (in أَيُّمَا), without a meaning of its own", "zâid «mâ» («eyyümâ»da), kendi anlamı yoktur")}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 3, TITLES[0],
    {"ar": "الْخَلِيفَةُ يَسْأَلُ وَالصَّبِيُّ يُجِيبُ", "en": "Two questions from the caliph, two answers from a boy", "tr": "Halifeden iki soru, bir çocuktan iki cevap"},
    "adhkiya", ("ص ٢٠٢ (صَفْحَةُ الشَّامِلَةِ ١٩٨)", "p. 202 (Shamela p. 198)", "s. 202 (Şâmile s. 198)"),
    ("خَبَرٌ وَاحِدٌ تَامٌّ مِنْ «وَبَلَغَنَا أَنَّ الْمُعْتَصِمَ» إِلَى «الْيَدُ الَّتِي هُوَ فِيهَا»", "one whole report, from «وبلغنا أن المعتصم» to «اليد التي هو فيها»", "«وبلغنا أن المعتصم»dan «اليد التي هو فيها»ya kadar tam bir haber"),
    kept=[("«فِي دَارِ أَبِي أَحْسَنُ» بِلَا فَاءٍ وَلَا مُبْتَدَأٍ", "«في دار أبي أحسن», with no fa and no mubtadaʾ before «أحسن»", "«في دار أبي أحسن», «أحسن»den önce fâ ve mübtedâ olmadan")],
    hoca=[("s3 «إِذَا كَانَ … فِي دَارِ أَبِي أَحْسَنُ»: «أَحْسَنُ» read as the predicate of an unsaid «it» answering إِذَا without its fa; a word may have dropped from the print", "s3 «إِذَا كَانَ … فِي دَارِ أَبِي أَحْسَنُ»: «أَحْسَنُ» mahzûf «o»nun haberi ve izâ'nın fâsız cevabı okundu; baskıdan bir kelime düşmüş olabilir")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE)
