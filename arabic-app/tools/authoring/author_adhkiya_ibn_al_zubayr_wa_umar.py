"""Author content/samples/adhkiya-ibn-al-zubayr-wa-umar — the boy who did not run from ʿUmar (v376-STO).

RECEIVED TEXT, VERBATIM: Ibn al-Jawzī, Kitāb al-Adhkiyāʾ (Shamela 6938), p. 199 (Shamela p. 195), one report in one span:
research/sources/adhkiya-ibn-al-zubayr-wa-umar-src.txt. The guard, the e-text's vowels and the spelling rules: stories376_common.finish.
Run: python3 tools/authoring/author_adhkiya_ibn_al_zubayr_wa_umar.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stories376_common import *

SLUG = "adhkiya-ibn-al-zubayr-wa-umar"
IZ = ("عَبْدِ اللَّهِ بْنِ الزُّبَيْرِ", "ʿAbd Allāh ibn al-Zubayr, named just before", "az önce adı geçen Abdullah b. Zübeyr")
BOY = ("الصَّبِيِّ", "the boy", "çocuk"); UM = ("عُمَرَ", "ʿUmar", "Ömer")
TITLES = [{"ar": "الصَّبِيُّ الَّذِي لَمْ يَفِرَّ", "en": "The Boy Who Did Not Run", "tr": "Kaçmayan Çocuk"}]
S1 = [
 SEN(1, "ʿUmar ibn al-Khaṭṭāb passed by him while he was a boy, playing with the boys,", "Ömer b. Hattâb, o henüz çocukken, çocuklarla oynarken onun yanından geçti;",
 [VERB("وَمَرَّ", "marra", "m", g=["doubled-verbs"], doer_after=True, pre=("wa-isti",)),
  PRON_J("بِهِ", "bi", "هِ", hg("مَرَّ", "passed", "«merra»ya"), ref=IZ),
  NAME("عُمَرُ", "umar", "fail", dipt="adl"),
  BN("raf", UM), NAME("الْخَطَّابِ", "khattab", "mi"),
  HUWA("وَهُوَ", pre=("wa-hal",), ref=BOY, extra=HAL_WAW),
  NOUN("صَبِيٌّ", "sabi-boy", "khabar"),
  VERB("يَلْعَبُ", "laiba", "u", hid="هُوَ", ref=BOY, cl=NAAT_RAF),
  NOUN("مَعَ", "maa", "zarf", mudaf=True, note=(" — ظَرْفُ مُصَاحَبَةٍ مُتَعَلِّقٌ بِـ«يَلْعَبُ»", " — of company; it hangs on «playing»", " — beraberlik zarfı; «yel'abü»ye müteallik")),
  NOUN("الصِّبْيَانِ", "sabi-boy", "mi", p="،")]),
 SEN(2, "and they ran away, but he stood still.", "çocuklar kaçtı, o ise durdu.",
 [VERB("فَفَرُّوا", "farra", "mw", g=["doubled-verbs"], pre=("fa",)),
  VERB("وَوَقَفَ", "waqafa", "m", g=["mithal-verbs"], hid="هُوَ", ref=BOY, pre=("wa",), p=".")]),
 SEN(3, "He said to him: «Why did you not run away with your companions?»", "Ona: «Neden arkadaşlarınla beraber kaçmadın?» dedi.",
 [QALA_HID(UM, p=None, pre=("fa",)),
  PRON_J("لَهُ", "li", "هُ", hg("قَالَ", "said", "«kâle»ye"), ref=BOY, p=":"),
  tok("مَالَكَ", "ma-istifham", "pron", ["al-istifham", "mubtada-khabar", "huruf-jarr", "al-bariz-al-muttasil"],
      "مَا اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ، وَاللَّامُ حَرْفُ جَرٍّ، وَالْكَافُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ فِي مَحَلِّ جَرٍّ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِمَحْذُوفٍ خَبَرِ الْمُبْتَدَأِ — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ مَقُولُ الْقَوْلِ، وَهِيَ مَكْتُوبَةٌ فِي النَّصِّ مُتَّصِلَةً.",
      "«What is it with you…?» — مَا, a question noun in the seat of raf' as the mubtadaʾ; the lam is a jarr letter with «you» in the seat of jarr, and the phrase hangs on the omitted predicate; the sentence is what is said. The print joins the two words.",
      "«Neyin var…?» — «mâ» soru ismi, mahallen merfû mübtedâ; lâm cer harfi, kâf mahallen mecrûr; câr-mecrûr mahzûf habere müteallik; cümle mekūlü'l-kavl. Baskı iki kelimeyi bitişik yazar.",
      segments=[seg("مَا", "ma-istifham", "pron"), seg("لَ", "li", "prep"), seg("كَ", "pron-2ms", "pron")]),
  LAM_J(),
  VERB("تَفِرَّ", "farra", "uj", g=["doubled-verbs"], hid="أَنْتَ", note=(" الْمُقَدَّرُ، وَحُرِّكَ آخِرُهُ بِالْفَتْحِ لِلتَّضْعِيفِ", " — estimated: a doubled verb takes the light fatḥa", " — takdîrî: muzâaf olduğu için sonu fetha ile harekelendi"), cl=HALCL),
  NOUN("مَعَ", "maa", "zarf", mudaf=True, note=(" — ظَرْفُ مُصَاحَبَةٍ مُتَعَلِّقٌ بِـ«تَفِرَّ»", " — of company; it hangs on «run away»", " — beraberlik zarfı; «tefirra»ya müteallik")),
  NOUN("أَصْحَابِكَ", "sahib", "mi", enc="كَ", p="؟")]),
 SEN(4, "He said: «O Commander of the Faithful, I have done no wrong, that I should be afraid;", "Dedi ki: «Ey müminlerin emîri! Bir suç işlemedim ki korkayım;",
 [QALA_HID(BOY), YA(), *AMIR_MUMININ(p="،"), LAM_J(),
  VERB("أُجْرِمْ", "ajrama", "uj", form="form-iv-verbs", hid="أَنَا", cl=MAQUL),
  VERB("فَأَخَافَ", "khafa", "usfa", g=["hollow-verbs"], hid="أَنَا", pre=("fa-sabab",), p="،")]),
 SEN(5, "and the road was not narrow, that I should make room for you.»", "yol da dar değildi ki sana yer açayım.»",
 [LAM_J(pre=("wa",)),
  KANA("تَكُنِ", "uj", ism="after"),
  NOUN("الطَّرِيقُ", "tariq", "ismk", note=("، وَالطَّرِيقُ تُذَكَّرُ وَتُؤَنَّثُ", " — ṭarīq may be masculine or feminine", " — «tarîk» müzekker de müennes de olur")),
  NOUN("ضَيِّقَةً", "dayyiq", "khk"),
  VERB("فَأُوسِعَ", "awsaa", "usfa", g=["mithal-verbs"], form="form-iv-verbs", hid="أَنَا", pre=("fa-sabab",)),
  PRON_J("لَكَ", "li", "كَ", hg("أُوسِعَ", "make room", "«ûsia»ya"), ref=("عُمَرَ", "ʿUmar", "Ömer"), p=".")]),
]
NEW = {"ajrama": NV("أَجْرَمَ", "ج ر م", "IV", "to commit a crime, to do wrong", "suç işlemek", level=3)}
V_NEW = {"ajrama": SG.derived(SG.B4, SG.W4, "ُ", "أَجْرَم", "جْرِم", "أَجْرِم", "إِجْرَام", "مُجْرِم", None, None, None, "لَازِمٌ: أَجْرَمَ الرَّجُلُ: أَذْنَبَ.")}
GLOSS_HERE = {"awsaa": ("to make room (أَوْسَعَ لَهُ); to be generous", "yer açmak («evsea lehû»); bol harcamak"), "sahib": ("companion, friend (pl. أَصْحَاب)", "arkadaş (ç. أَصْحَاب)")}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 3, TITLES[0],
    {"ar": "سَأَلَهُ عُمَرُ: لِمَاذَا لَمْ تَفِرَّ؟", "en": "The boys ran from ʿUmar; one stayed, and had an answer", "tr": "Çocuklar Ömer'den kaçtı; biri kaldı ve bir cevabı vardı"},
    "adhkiya", ("ص ١٩٩ (صَفْحَةُ الشَّامِلَةِ ١٩٥)", "p. 199 (Shamela p. 195)", "s. 199 (Şâmile s. 195)"),
    ("خَبَرٌ وَاحِدٌ تَامٌّ مِنْ «وَمَرَّ بِهِ عُمَرُ» إِلَى «فَأُوسِعَ لَكَ»", "one whole report, from «ومر به عمر» to «فأوسع لك»", "«ومر به عمر»den «فأوسع لك»e kadar tam bir haber"),
    kept=[("«مَالَكَ» كَلِمَةً وَاحِدَةً", "«مالك» written as one word (ما لك)", "bitişik yazılan «مالك» (ما لك)")],
    left=("مَا قَبْلَهُ خَبَرٌ آخَرُ فِي عَبْدِ اللَّهِ بْنِ الزُّبَيْرِ، وَإِلَيْهِ يَعُودُ الضَّمِيرُ فِي «بِهِ»", "the report before it is another one about ʿAbd Allāh ibn al-Zubayr; «him» in the first line is he", "önceki haber de Abdullah b. Zübeyr hakkındadır; ilk satırdaki «o» odur"),
    hoca=[("«فأوسع لك» vowelled فَأُوسِعَ (Form IV, أَوْسَعَ لَهُ); فَأُوَسِّعَ (Form II) is also heard", "«فأوسع لك» فَأُوسِعَ (if'âl) okundu; فَأُوَسِّعَ (tef'îl) de duyulur"),
          ("the two verbs after the fa («فَأَخَافَ», «فَأُوسِعَ») in nasb by a hidden أَنْ (fāʾ al-sababiyya after a negation)", "fâdan sonraki iki fiil («فَأَخَافَ», «فَأُوسِعَ») gizli «en» ile mansûb okundu (nefiyden sonra sebebiyye fâsı)")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE, V_NEW=V_NEW)
