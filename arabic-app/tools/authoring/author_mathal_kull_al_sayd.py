"""Author content/samples/mathal-kull-al-sayd — «كُلُّ الصَّيْدِ فِي جَوْفِ الْفَرَا», the three hunters (v376-STO).

RECEIVED TEXT, VERBATIM: Abū Hilāl al-ʿAskarī, Jamharat al-amthāl (Shamela 6897), vol. 2, § 1450 (Shamela pp. 747–748): research/sources/mathal-kull-al-sayd-src.txt.
Run: python3 tools/authoring/author_mathal_kull_al_sayd.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stories376_common import *

SLUG = "mathal-kull-al-sayd"
MEN = ("الْقَوْمِ", "the hunters", "avcılar"); THIRD = ("الثَّالِثِ", "the third man", "üçüncü avcı"); WILD = ("الْفَرَا", "the wild ass", "yaban eşeği"); WHAT = ("«مَا»", "what", "«mâ»")
TITLES = [{"ar": "كُلُّ الصَّيْدِ فِي جَوْفِ الْفَرَا", "en": "All the Game Is in the Belly of the Wild Ass", "tr": "Bütün Av Yaban Eşeğinin Karnındadır"}]
S1 = [
 SEN(1, "The proverb is an old one.", "Bu darbımesel eskidir.", [NOUN("الْمَثَلُ", "mathal", "mubt"), NOUN("قَدِيمٌ", "qadim", "khabar", p=".")]),
 SEN(2, "It began when some people went out to hunt.", "Aslı şudur: Bir topluluk ava çıkmıştı.",
 [*ASLUHU(), NOUN("قَوْمًا", "qawm", "isminna-anna"), VERB("خَرَجُوا", "kharaja", "mw", cl=KH_ANNA), NOUN("لِلصَّيْدِ", "sayd", "majr", pre=("li",), note=HG(hg("خَرَجُوا", "went out", "«haracû»ya")), p=".")]),
 SEN(3, "One of them caught a gazelle, another a hare, and another a «farā» — that is, a wild ass.", "Biri bir ceylan, biri bir tavşan, biri de bir «ferâ», yani yaban eşeği avladı.",
 [VERB("فَصَادَ", "sada-hunt", "m", g=["hollow-verbs"], doer_after=True, pre=("fa",)), NOUN("أَحَدُهُمْ", "ahad", "fail", enc="هُمْ", ref=MEN), NOUN("ظَبْيًا", "zaby", "maful", p="،"),
  NOUN("وَآخَرُ", "akhar", "atf", "raf", of=("أَحَدُهُمْ", "one of them", "ehadühüm"), dipt="wasf", pre=("wa",)), NOUN("أَرْنَبًا", "arnab", "atf", "nasb", of=("ظَبْيًا", "a gazelle", "zabyen"), p="،"),
  NOUN("وَآخَرُ", "akhar", "atf", "raf", of=("أَحَدُهُمْ", "one of them", "ehadühüm"), dipt="wasf", pre=("wa",)), NOUN("فَرًا", "fara-wild", "atf", "nasb", sign="maq", of=("ظَبْيًا", "a gazelle", "zabyen"), p="،"),
  HUWA("وَهُوَ", pre=("wa-isti",), ref=WILD), NOUN("الْحِمَارُ", "himar", "khabar"), NOUN("الْوَحْشِيُّ", "wahshi-ant", "naat", "raf", of=("الْحِمَارُ", "the ass", "el-himâr"), p=".")]),
 SEN(4, "He said to his companions: «All the game is in the belly of the wild ass!»", "Bu sonuncusu arkadaşlarına: «Bütün av yaban eşeğinin karnındadır!» dedi.",
 [QALA_HID(THIRD, pre=("fa",), p=None), NOUN("لِأَصْحَابِهِ", "sahib", "majr", pre=("li",), enc="هِ", ref=THIRD, note=HG(hg("قَالَ", "said", "«kâle»ye")), p=":"),
  NOUN("كُلُّ", "kull", "mubt", mudaf=True), NOUN("الصَّيْدِ", "sayd", "mi"), PREPT("فِي", "fi", KHM("خَبَرِ الْمُبْتَدَأِ", "predicate", "mahzûf habere")), NOUN("جَوْفِ", "jawf", "majr", by="فِي", mudaf=True), NOUN("الْفَرَا", "fara-wild", "mi", sign="maq", p="!")]),
 SEN(5, "That is: all that you have caught is little beside what I have caught.", "Yani: Sizin avladıklarınızın hepsi, benim avladığımın yanında azdır.",
 [AY(), NOUN("جَمِيعُ", "jami", "mubt", mudaf=True), MA_L("فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ", "muzâfun ileyh olarak mahallen mecrûr", "the second term of the iḍāfa, in the seat of jarr"), 
  VERB("صِدْتُمُوهُ", "sada-hunt", "mtum", g=["hollow-verbs"], enc="هُ", encref=WHAT, cl=SILA_), NOUN("يَسِيرٌ", "yasir", "khabar"), PREPT("فِي", "fi", hg("يَسِيرٌ", "little", "«yesîrun»e")), NOUN("جَنْبِ", "janb-ant", "majr", by="فِي", mudaf=True),
  MA_L("فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ", "muzâfun ileyh olarak mahallen mecrûr", "the second term of the iḍāfa, in the seat of jarr"), VERB("صِدْتُهُ", "sada-hunt", "mtu", g=["hollow-verbs"], enc="هُ", encref=WHAT, cl=SILA_, p=".")]),
]
NEW = {"fara-wild": NN("فَرًا", "ف ر أ", "a wild ass, the onager (also written فَرَأ)", "yaban eşeği (فَرَأ da denir)", level=3)}
GLOSS_HERE = {"mathal": ("a proverb", "darbımesel, atasözü"), "qadim": ("old", "eski"), "asl": ("origin, how a thing began", "asıl, bir şeyin başlangıcı"), "sada-hunt": ("to hunt, to catch", "avlamak"), "wahshi-ant": ("wild", "yabanî"), "janb-ant": ("side; فِي جَنْبِ: beside, compared with", "yan; فِي جَنْبِ: yanında, kıyasla"), "yasir": ("little, slight", "az, önemsiz"), "sayd": ("game, what is hunted; hunting", "av; avlanma")}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 4, TITLES[0],
    {"ar": "يُقَالُ لِمَنْ نَالَ أَكْبَرَ الْحَاجَاتِ فَأَغْنَتْهُ عَنْ غَيْرِهَا", "en": "Said when one gain is worth all the others together", "tr": "Bir kazanç diğerlerinin hepsine bedel olunca söylenir"},
    "askari", ("الْجُزْءُ الثَّانِي، الْمَثَلُ ١٤٥٠ (صَفْحَةُ الشَّامِلَةِ ٧٤٧–٧٤٨)", "vol. 2, proverb 1450 (Shamela pp. 747–748)", "2. cilt, 1450. mesel (Şâmile s. 747–748)"),
    ("مِنْ «الْمَثَلُ قَدِيمٌ» إِلَى «فِي جَنْبِ مَا صِدْتُهُ»", "one whole tale, across a page break, from «المثل قديم» to «في جنب ما صدته»", "sayfa geçişiyle birlikte «المثل قديم»den «في جنب ما صدته»ya kadar tam bir hikâye"),
    left=("بَعْدَهُ أَنَّ النَّبِيَّ تَمَثَّلَ بِهِ، بِإِسْنَادٍ؛ لَمْ نَنْقُلْهُ", "the book goes on that the Prophet ﷺ used the proverb, with its chain; a ḥadīth, so not taken without its takhrīj", "kitap, Peygamber'in ﷺ bu meseli kullandığını isnâdıyla nakleder; hadis olduğu için tahrîci yapılmadan alınmadı"),
    said=("when one gain is worth all the others together.", "bir kazanç diğerlerinin hepsine bedel olunca."),
    hoca=[("«صدته» read صِدْتُهُ (I caught), the hunter's own words explained", "«صدته», avcının kendi sözünün açıklaması olarak صِدْتُهُ (ben avladım) okundu")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE)
