"""Author content/samples/adhkiya-al-sabi-wa-al-taam — the child and the hot food (v376-STO).

RECEIVED TEXT, VERBATIM: Ibn al-Jawzī, Kitāb al-Adhkiyāʾ (Shamela 6938), p. 203 (Shamela p. 199): research/sources/adhkiya-al-sabi-wa-al-taam-src.txt.
Run: python3 tools/authoring/author_adhkiya_al_sabi_wa_al_taam.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stories376_common import *

SLUG = "adhkiya-al-sabi-wa-al-taam"
BOY = ("الصَّبِيِّ", "the child", "çocuk"); MEN = ("الْقَوْمِ", "the people eating", "yemek yiyenler"); FOOD = ("الطَّعَامِ", "the food", "yemek")
TITLES = [{"ar": "الصَّبِيُّ وَالطَّعَامُ الْحَارُّ", "en": "The Child and the Hot Food", "tr": "Çocuk ile Sıcak Yemek"}]
S1 = [
 SEN(1, "A child sat with some people who were eating, and he cried.", "Bir çocuk yemek yiyen bir toplulukla oturdu ve ağladı.",
 [VERB("قَعَدَ", "qaada", "m", doer_after=True), NOUN("صَبِيٌّ", "sabi-boy", "fail"),
  NOUN("مَعَ", "maa", "zarf", mudaf=True, note=(" — مُتَعَلِّقٌ بِـ«قَعَدَ»", " — it hangs on «sat»", " — «ka'ade»ye müteallik")), NOUN("قَوْمٍ", "qawm", "mi"),
  VERB("يَأْكُلُونَ", "akala", "u5", g=["mahmuz-verbs", "afal-khamsa"], cl=NAAT_JARR, p="،"), VERB("فَبَكَى", "baka", "ma", g=["naqis-verbs"], hid="هُوَ", ref=BOY, pre=("fa",), p=".")]),
 SEN(2, "They said: «What is it that makes you cry?»", "Dediler ki: «Neyin var, niye ağlıyorsun?»",
 [QALU(MEN),
  tok("مَالَكَ", "ma-istifham", "pron", ["al-istifham", "mubtada-khabar", "huruf-jarr", "al-bariz-al-muttasil"], "مَا اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ، وَاللَّامُ حَرْفُ جَرٍّ، وَالْكَافُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ فِي مَحَلِّ جَرٍّ — وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِمَحْذُوفٍ خَبَرٍ. وَكُتِبَتَا مَوْصُولَتَيْنِ كَمَا فِي النَّصِّ، وَالْأَكْثَرُ: مَا لَكَ.",
      "«what is with you?» — مَا is the question noun, the mubtadaʾ in the seat of raf'; the lam is a jarr letter with «you»; the phrase hangs on an omitted predicate. The text joins the two in writing; they are commonly written apart: مَا لَكَ.",
      "«neyin var?» — «mâ» soru ismi, mübtedâ olarak mahallen merfû; lâm cer harfi, «sen» mahallen mecrûr; câr-mecrûr mahzûf habere müteallik. Metin ikisini bitişik yazar; yaygını ayrı yazmaktır: مَا لَكَ.",
      segments=[seg("مَا", "ma-istifham", "pron"), seg("لَ", "li", "prep"), seg("كَ", "pron-2ms", "pron")]),
  VERB("تَبْكِي", "baka", "uy", g=["naqis-verbs"], hid="أَنْتَ", ref=BOY, cl=HALCL, p="؟")]),
 SEN(3, "He said: «The food is hot.»", "Çocuk: «Yemek sıcak» dedi.",
 [QALA_HID(BOY), NOUN("الطَّعَامُ", "taam", "mubt"), NOUN("حَارٌّ", "harr-hot", "khabar", note=MAQUL_N, p=".")]),
 SEN(4, "They said: «Then leave it until it cools.»", "Dediler ki: «Öyleyse bırak, soğusun.»",
 [QALU(MEN), VERB("فَدَعْهُ", "wadaa-let", "amr", g=["mithal-verbs", "imperative-amr"], enc="هُ", encref=FOOD, pre=("fa-fas",), cl=MAQUL), HATTA_JARR(),
  VERB("يَبْرُدَ", "barada-hr", "ushatta", hid="هُوَ", ref=FOOD, p=".")]),
 SEN(5, "He said: «But you will not leave it!»", "Çocuk dedi ki: «Siz bırakmıyorsunuz ki!»",
 [QALA_HID(BOY), ANTA("أَنْتُمْ", "antum", MEN), LA_NAFIYA(),
  VERB("تَدَعُونَهُ", "wadaa-let", "u5", g=["mithal-verbs", "afal-khamsa"], enc="هُ", encref=FOOD, cl=KH_MUB_CL, p=".")]),
]
NEW = {}
GLOSS_HERE = {"barada-hr": ("to grow cold, to cool", "soğumak"), "qaada": ("to sit, to sit down", "oturmak")}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 3, TITLES[0],
    {"ar": "صَبِيٌّ يَبْكِي عِنْدَ الْمَائِدَةِ", "en": "Why a child cries at the table — the shortest tale on the shelf", "tr": "Sofrada ağlayan çocuk — rafın en kısa hikâyesi"},
    "adhkiya", ("ص ٢٠٣ (صَفْحَةُ الشَّامِلَةِ ١٩٩)", "p. 203 (Shamela p. 199)", "s. 203 (Şâmile s. 199)"),
    ("مِنْ «قَعَدَ صَبِيٌّ مَعَ قَوْمٍ» إِلَى «أَنْتُمْ لَا تَدَعُونَهُ»", "one whole tale, from «قعد صبي مع قوم» to «أنتم لا تدعونه»", "«قعد صبي مع قوم»den «أنتم لا تدعونه»ye kadar tam bir hikâye"),
    kept=[("«مَالَكَ» مَوْصُولَةً", "«مالك» written as one word", "«مالك» bitişik")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE)
