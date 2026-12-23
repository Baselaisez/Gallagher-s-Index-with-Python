"""Author content/samples/adhkiya-al-asmai-wa-al-ghulam — al-Aṣmaʿī and the boy who would not be a rich fool (v376-STO).

RECEIVED TEXT, VERBATIM: Ibn al-Jawzī, Kitāb al-Adhkiyāʾ (Shamela 6938), p. 203 (Shamela p. 199): research/sources/adhkiya-al-asmai-wa-al-ghulam-src.txt.
Run: python3 tools/authoring/author_adhkiya_al_asmai_wa_al_ghulam.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stories376_common import *

SLUG = "adhkiya-al-asmai-wa-al-ghulam"
ASM = ("الْأَصْمَعِيِّ", "al-Aṣmaʿī", "Asmaî"); BOY = ("الْغُلَامِ", "the boy", "çocuk"); FOL = ("الْحُمْقِ", "the foolishness", "ahmaklık"); CRM = ("الْجِنَايَةِ", "the harm", "zarar")
TITLES = [{"ar": "الْأَصْمَعِيُّ وَالْغُلَامُ", "en": "Al-Aṣmaʿī and the Boy", "tr": "Asmaî ile Çocuk"}]
def QULTU(pre=(), p=":"): return VERB("قُلْتُ", "qala", "mtu", g=["hollow-verbs"], note=("، يَعُودُ عَلَى الْأَصْمَعِيِّ", " (al-Aṣmaʿī)", " (Asmaî)"), cl=QALA_W, p=p)
def AGAINST(p=None): return PRON_J("عَلَيَّ", "ala", "يَّ", hg("يَجْنِيَ", "bring harm", "«yecniye»ye"), ref=BOY, p=p)
S1 = [
 SEN(1, "Al-Aṣmaʿī said: I said to a young boy, a child of the Arabs:", "Asmaî dedi ki: Arap çocuklarından küçük yaşta bir çocuğa dedim ki:",
 [QALA_AFTER(), NAME("الْأَصْمَعِيُّ", "asmai", "fail", p=":"), VERB("قُلْتُ", "qala", "mtu", g=["hollow-verbs"], note=("، يَعُودُ عَلَى الْأَصْمَعِيِّ", " (al-Aṣmaʿī)", " (Asmaî)"), cl=MAQUL),
  NOUN("لِغُلَامٍ", "ghulam", "majr", pre=("li",), note=HG(hg("قُلْتُ", "said", "«kultü»ye"))),
  NOUN("حَدَثِ", "hadath", "naat", "jarr", mudaf=True, of=("غُلَامٍ", "a boy", "çocuk"), note=(" — إِضَافَةً لَفْظِيَّةً، فَبَقِيَ نَكِرَةً", " — an annexing in wording only, so it stays indefinite", " — lafzî izâfet olduğundan nekre kalır")), NOUN("السِّنِّ", "sinn", "mi"),
  PREPT("مِنْ", "min", KHM("نَعْتٍ لِـ«غُلَامٍ»", "adjective of «a boy»", "«gulâm»ın na'tına")), NOUN("أَوْلَادِ", "walad", "majr", by="مِنْ", mudaf=True), NOUN("الْعَرَبِ", "arab", "mi", p=":")]),
 SEN(2, "«Would it please you to have a hundred thousand dirhams and be a fool?»", "«Yüz bin dirhemin olsa da ahmak olsan, hoşuna gider mi?»",
 [VERB("أَيَسُرُّكَ", "sarra", "u", g=["doubled-verbs", "al-istifham"], doer_after=True, enc="كَ", encref=BOY, pre=("a",), cl=MAQUL),
  AN_M(("فِي مَحَلِّ رَفْعٍ فَاعِلُ «يَسُرُّ»", "the doer of «please», in the seat of raf'", "«yesürru»nun fâili, mahallen merfû")),
  tok("يَكُونَ", "kana", "verb", ["kana-wa-akhawatuha", "hollow-verbs"], "فِعْلٌ مُضَارِعٌ نَاقِصٌ مَنْصُوبٌ بِـ«أَنْ» وَعَلَامَةُ نَصْبِهِ الْفَتْحَةُ، وَاسْمُهُ بَعْدَهُ.", "An incomplete present verb in nasb after أَنْ, by the fatḥa; its noun follows.", "«En» ile mansûb nâkıs muzâri, fetha ile; ismi sonra gelir."),
  PRON_J("لَكَ", "li", "كَ", KHM("خَبَرِ «يَكُونَ» مُقَدَّمًا", "predicate of «be», placed first", "«yekûne»nin öne alınmış haberine"), ref=BOY),
  NOUN("مِائَةُ", "mia", "ismk", mudaf=True), NOUN("أَلْفِ", "alf", "mi", mudaf=True), NOUN("دِرْهَمٍ", "dirham", "mi"),
  INNA_P("وَإِنَّكَ", "inna", enc="كَ", ref=BOY, pre=("wa-hal",), cl=(" — وَجُمْلَةُ إِنَّ فِي مَحَلِّ نَصْبٍ حَالٌ", "; its sentence is a ḥāl, in the seat of nasb", "; cümlesi hâl olarak mahallen mansûb")),
  NOUN("أَحْمَقُ", "ahmaq", "khinna", dipt="wasf", p="؟")]),
 SEN(3, "He said: «No, by God.»", "Çocuk: «Hayır, vallahi» dedi.",
 [QALA_HID(BOY, pre=("fa",)), PART("لَا", "la-nafiya", "حَرْفُ جَوَابٍ وَنَفْيٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "لَا «no», the answer that denies.", "«Hayır» — nefiy bildiren cevap harfi.", ["la-nafiya"]), WALLAHI(p=".")]),
 SEN(4, "I said: «Why?»", "«Niçin?» dedim.",
 [QULTU(), PART("وَلِمَ", "lima", "الْوَاوُ عَاطِفَةٌ، وَاللَّامُ حَرْفُ جَرٍّ، وَ«مَ» اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ فِي مَحَلِّ جَرٍّ، حُذِفَتْ أَلِفُهُ لِدُخُولِ حَرْفِ الْجَرِّ عَلَيْهِ.", "The waw conjoins; «why?» — the lam is a jarr letter, and «مَ» the question noun مَا in the seat of jarr, its alif dropped because a jarr letter has come upon it.",
        "Vâv atıf harfi; «niçin?» — lâm cer harfi, «me» soru ismi «mâ»dır, mahallen mecrûr; cer harfi girdiği için elifi düşmüştür.", ["al-istifham", "huruf-jarr"], pos="pron", p="؟")]),
 SEN(5, "He said: «I fear that my foolishness would do me some harm that takes my money away,", "Dedi ki: «Korkarım ki ahmaklığım bana, malımı götürecek bir zarar açar;",
 [QALA_HID(BOY), VERB("أَخَافُ", "khafa", "u", g=["hollow-verbs"], hid="أَنَا", ref=BOY, cl=MAQUL),
  AN_M(("فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«أَخَافُ»", "the object of «I fear», in the seat of nasb", "«ehâfü»nun mef'ûlü, mahallen mansûb")),
  VERB("يَجْنِيَ", "jana-v-hr", "us", g=["naqis-verbs"], doer_after=True), AGAINST(),
  NOUN("حُمْقِي", "humq", "fail", sign="ya", enc="ي", ref=BOY), NOUN("جِنَايَةً", "janaya-hr", "mm"),
  VERB("تُذْهِبُ", "adhhaba-ant", "u", form="form-iv-verbs", hid="هِيَ", ref=CRM, cl=NAAT_NASB), NOUN("مَالِي", "mal", "maful", sign="ya", enc="ي", ref=BOY, p="،")]),
 SEN(6, "and my foolishness would stay with me.»", "ahmaklığım ise üzerimde kalır.»",
 [VERB("وَيَبْقَى", "baqiya", "usatfa", g=["naqis-verbs"], doer_after=True, pre=("wa",)), PRON_J("عَلَيَّ", "ala", "يَّ", hg("يَبْقَى", "stay", "«yebkâ»ya"), ref=BOY),
  NOUN("حُمْقِي", "humq", "fail", sign="ya", enc="ي", ref=BOY, p=".")]),
]
NEW = {}
GLOSS_HERE = {"jana-v-hr": ("to do (a wrong), to bring harm (عَلَى: upon) — جَنَى يَجْنِي", "(suç) işlemek, («alâ» ile) başına iş açmak — جَنَى يَجْنِي")}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 4, TITLES[0],
    {"ar": "مِائَةُ أَلْفٍ أَمِ الْعَقْلُ؟", "en": "A hundred thousand dirhams — or your wits?", "tr": "Yüz bin dirhem mi, akıl mı?"},
    "adhkiya", ("ص ٢٠٣ (صَفْحَةُ الشَّامِلَةِ ١٩٩)", "p. 203 (Shamela p. 199)", "s. 203 (Şâmile s. 199)"),
    ("مِنْ «قَالَ الْأَصْمَعِيُّ: قُلْتُ لِغُلَامٍ» إِلَى «وَيَبْقَى عَلَيَّ حُمْقِي»", "one whole tale, from «قال الأصمعي قلت لغلام» to «ويبقى علي حمقي»", "«قال الأصمعي قلت لغلام»dan «ويبقى علي حمقي»ye kadar tam bir hikâye"),
    hoca=[("«تذهب مالي» vowelled تُذْهِبُ (Form IV), as «مالي» follows without a ba", "«تذهب مالي», «mâlî» bâsız geldiği için تُذْهِبُ (if'âl) harekelendi"),
          ("«ويبقى» read in nasb, joined to «أن يجني»; raf' on a fresh start is possible", "«ويبقى», «أن يجني»ye atfedilerek mansûb okundu; isti'nâf ile ref de mümkündür")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE)
