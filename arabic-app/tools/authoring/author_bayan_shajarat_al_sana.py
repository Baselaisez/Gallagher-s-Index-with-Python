"""Author content/samples/bayan-shajarat-al-sana — the year is a tree (v379-STO).

RECEIVED TEXT, VERBATIM: Ibn Qayyim al-Jawziyya, al-Fawāʾid (Shamela 212), pp. 240–241 (Shamela pp. 248–249):
research/sources/bayan-shajarat-al-sana-src.txt.
Run: python3 tools/authoring/author_bayan_shajarat_al_sana.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stories379_common import *

SLUG = "bayan-shajarat-al-sana"
YEAR = ("السَّنَةِ", "the year", "yıl"); TREE = ("الشَّجَرَةِ", "the tree", "ağaç"); MAN = ("مَنْ", "whoever", "«men»")
BREATHS = ("الْأَنْفَاسِ", "the breaths", "nefesler")
TITLES = [{"ar": "شَجَرَةُ السَّنَةِ", "en": "The Tree of the Year", "tr": "Yıl Ağacı"}]
FI = lambda h, **k: PREPT("فِي", "fi", h, **k)
S1 = [
 SEN(1, "The year is a tree, the months are its branches, the days its twigs, the hours its leaves, and the breaths its fruit.", "Yıl bir ağaçtır; aylar dalları, günler ince dalları, saatler yaprakları, nefesler de meyvesidir.",
 [NOUN("السَّنَةُ", "sana", "mubt"), NOUN("شَجَرَةٌ", "shajara", "khabar", p="،"),
  NOUN("وَالشُّهُورُ", "shahr", "mubt", pre=("wa",)), NOUN("فُرُوعُهَا", "far-branch", "khabar", enc="هَا", ref=TREE, p="،"),
  NOUN("وَالْأَيَّامُ", "yawm", "mubt", pre=("wa",)), NOUN("أَغْصَانُهَا", "ghusn", "khabar", enc="هَا", ref=TREE, p="،"),
  NOUN("وَالسَّاعَاتُ", "saa-hour", "mubt", sign="sfp", pre=("wa",)), NOUN("أَوْرَاقُهَا", "waraq", "khabar", enc="هَا", ref=TREE, p="،"),
  NOUN("وَالْأَنْفَاسُ", "nafas-breath", "mubt", pre=("wa",)), NOUN("ثَمَرُهَا", "thamar", "khabar", enc="هَا", ref=TREE, p=".")]),
 SEN(2, "Whoever's breaths are spent in obedience to Him, the fruit of his tree is sweet and good;", "Kimin nefesleri O'na itaatte geçerse, ağacının meyvesi güzeldir;",
 [MAN_SH("فَمَنْ", pre=("fa",)), KANA("كَانَتْ", "mt", ism="after", cl=SHART_JAZM), NOUN("أَنْفَاسُهُ", "nafas-breath", "ismk", enc="هُ", ref=MAN),
  FI(KHM("خَبَرِ كَانَ", "predicate of كَانَ", "kâne'nin haberine")), NOUN("طَاعَتِهِ", "taa", "majr", by="فِي", enc="هِ", ref=("اللَّهِ", "God", "Allah")),
  NOUN("فَثَمَرَةُ", "thamara", "mubt", mudaf=True, pre=("fa-jaw",)), NOUN("شَجَرَتِهِ", "shajara", "mi", enc="هِ", ref=MAN), NOUN("طَيِّبَةٌ", "tayyib-good", "khabar", note=JAWAB_MAN(), p="؛")]),
 SEN(3, "and whoever's breaths are spent in disobedience, his fruit is colocynth.", "kiminki de isyanda geçerse, onun meyvesi acı ebucehil karpuzudur.",
 [MAN_SH("وَمَنْ", pre=("wa",)), KANA("كَانَتْ", "mt", ism=("هِيَ", BREATHS), cl=SHART_JAZM),
  FI(KHM("خَبَرِ كَانَ", "predicate of كَانَ", "kâne'nin haberine")), NOUN("مَعْصِيَةٍ", "masiya", "majr", by="فِي"),
  NOUN("فَثَمَرَتُهُ", "thamara", "mubt", enc="هُ", ref=MAN, pre=("fa-jaw",)), NOUN("حَنْظَلٌ", "hanzal", "khabar", note=JAWAB_MAN(), p=".")]),
 SEN(4, "The picking is only on the Day of Return; and at the picking the sweet of the fruits is told from the bitter.", "Devşirme ancak dönüş (âhiret) günü olur; devşirme vakti meyvelerin tatlısı acısından ayırt edilir.",
 [PART("وَإِنَّمَا", "innama", "أَدَاةُ حَصْرٍ: «إِنَّ» كَفَّتْهَا «مَا» الزَّائِدَةُ عَنِ الْعَمَلِ.", "إِنَّمَا «only»: the extra مَا has stopped إِنَّ from governing.", "«ancak»: zâid «mâ» inne'yi amelden alıkoymuştur.", ["innama-kaffa", "turuq-al-qasr"], pre=("wa-isti",)),
  KANA("يَكُونُ", "u", ism="after"), NOUN("الْجَدَادُ", "jadad", "ismk"),
  NOUN("يَوْمَ", "yawm", "zarf", mudaf=True, note=(" — مُتَعَلِّقٌ بِمَحْذُوفٍ خَبَرِ «يَكُونُ»", "; it hangs on the omitted predicate of «is»", "; «yekûnü»nün mahzûf haberine müteallik")), NOUN("الْمَعَادِ", "maad", "mi", p="؛"),
  NOUN("فَعِنْدَ", "inda", "zarf", mudaf=True, pre=("fa",), note=(" — مُتَعَلِّقٌ بِـ«يَتَبَيَّنُ»", "; it hangs on «is told»", "; «yetebeyyenü»ye müteallik")), NOUN("الْجَدَادِ", "jadad", "mi"),
  VERB("يَتَبَيَّنُ", "tabayyana", "u", g=["hollow-verbs"], form="form-v-verbs", doer_after=True), NOUN("حُلْوُ", "hulw", "fail", mudaf=True), NOUN("الثِّمَارِ", "thamar", "mi"),
  PREPT("مِنْ", "min", hg("يَتَبَيَّنُ", "is told", "«yetebeyyenü»ye")), NOUN("مُرِّهَا", "murr-ant", "majr", by="مِنْ", enc="هَا", ref=("الثِّمَارِ", "the fruits", "meyveler"), p=".")]),
 SEN(5, "Sincerity and the oneness of God are a tree in the heart: its branches are deeds,", "İhlâs ile tevhid kalpte bir ağaçtır: dalları amellerdir,",
 [NOUN("وَالْإِخْلَاصُ", "ikhlas", "mubt", pre=("wa-isti",)), NOUN("وَالتَّوْحِيدُ", "tawhid", "atf", "raf", of=("الْإِخْلَاصُ", "sincerity", "el-ihlâs"), pre=("wa",)),
  NOUN("شَجَرَةٌ", "shajara", "khabar"), FI(KHM("نَعْتٍ لِـ«شَجَرَةٌ»", "adjective of «tree»", "«şeceretün»ün na'tına")), NOUN("الْقَلْبِ", "qalb", "majr", by="فِي", p="؛"),
  NOUN("فُرُوعُهَا", "far-branch", "mubt", enc="هَا", ref=TREE), NOUN("الْأَعْمَالُ", "amal-work", "khabar", p="،")]),
 SEN(6, "and its fruit is a good life in this world and lasting bliss in the next.", "meyvesi de dünyada hoş bir hayat, âhirette kalıcı nimettir.",
 [NOUN("وَثَمَرُهَا", "thamar", "mubt", enc="هَا", ref=TREE, pre=("wa",)), NOUN("طِيبُ", "tib-goodness", "khabar", mudaf=True), NOUN("الْحَيَاةِ", "hayat", "mi"),
  FI(hg("طِيبُ", "goodness", "«tîb»e")), NOUN("الدُّنْيَا", "dunya", "majr", by="فِي", sign="maq"),
  NOUN("وَالنَّعِيمُ", "naim", "atf", "raf", of=("طِيبُ", "goodness", "tîb"), pre=("wa",)), NOUN("الْمُقِيمُ", "muqim", "naat", "raf", of=("النَّعِيمُ", "the bliss", "en-naîm")),
  FI(hg("الْمُقِيمُ", "lasting", "«el-mukīm»e")), NOUN("الْآخِرَةِ", "akhira", "majr", by="فِي", p=".")]),
 SEN(7, "And as the fruits of the Garden are neither cut off nor forbidden, so is the fruit of tawḥīd and sincerity in this world.", "Cennet meyveleri nasıl kesilmez ve yasaklanmazsa, tevhid ile ihlâsın dünyadaki meyvesi de öyledir.",
 [PART("وَكَمَا", "kama", "الْكَافُ حَرْفُ جَرٍّ لِلتَّشْبِيهِ، وَ«مَا» زَائِدَةٌ، وَالْمَصْدَرُ الْمُؤَوَّلُ مِنْ «أَنَّ» وَجُمْلَتِهَا فِي مَحَلِّ جَرٍّ بِالْكَافِ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِمَا تَعَلَّقَ بِهِ «كَذَلِكَ».",
       "«just as» — the kaf of likening, a jarr letter; مَا is extra, and the maṣdar made of أَنَّ and its sentence is in the seat of jarr after the kaf; the phrase hangs on what «so» hangs on.",
       "«nasıl ... ise» — teşbîh kâfı, cer harfi; «mâ» zâiddir; «enne» ile cümlesinden oluşan masdar kâf ile mahallen mecrûr; câr-mecrûr «kezâlike»nin müteallakına müteallik.", ["huruf-jarr", "tashbih"], pre=("wa-isti",)),
  INNA_P("أَنَّ", "anna"), NOUN("ثِمَارَ", "thamar", "isminna-anna", mudaf=True), NOUN("الْجَنَّةِ", "janna", "mi"),
  LA_N(), NOUN("مَقْطُوعَةٌ", "maqtu", "khinna-anna"), PART("وَلَا", "la-nafiya", "حَرْفُ نَفْيٍ مَبْنِيٌّ عَلَى السُّكُونِ، مُؤَكِّدٌ لِلنَّفْيِ قَبْلَهُ.", "لَا, a particle of negation that strengthens the one before it.", "«Lâ» nefiy harfi; öncekini te'kîd eder.", ["la-nafiya"], pre=("wa",)),
  NOUN("مَمْنُوعَةٌ", "mamnu", "atf", "raf", of=("مَقْطُوعَةٌ", "cut off", "maktûatün"), p="؛"),
  NOUN("فَثَمَرَةُ", "thamara", "mubt", mudaf=True, pre=("fa-kama",)), NOUN("التَّوْحِيدِ", "tawhid", "mi"), NOUN("وَالْإِخْلَاصِ", "ikhlas", "atf", "jarr", of=("التَّوْحِيدِ", "tawḥīd", "et-tevhîd"), pre=("wa",)),
  FI(KHM("حَالٍ مِنَ «ثَمَرَةُ»", "ḥāl of «the fruit»", "«semere»nin hâline")), NOUN("الدُّنْيَا", "dunya", "majr", by="فِي", sign="maq"),
  PART("كَذَلِكَ", "kadhalika", "الْكَافُ حَرْفُ جَرٍّ لِلتَّشْبِيهِ، وَ«ذَلِكَ» اسْمُ إِشَارَةٍ فِي مَحَلِّ جَرٍّ بِهَا، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِمَحْذُوفٍ خَبَرِ «ثَمَرَةُ».",
       "«so» — the kaf of likening with a demonstrative in the seat of jarr; the phrase hangs on the omitted predicate of «the fruit».", "«öyle» — teşbîh kâfı ile mahallen mecrûr işaret ismi; câr-mecrûr «semere»nin mahzûf haberine müteallik.", ["huruf-jarr", "tashbih"], p=".")]),
 SEN(8, "And polytheism, lying and showing off are a tree in the heart:", "Şirk, yalan ve gösteriş de kalpte bir ağaçtır:",
 [NOUN("وَالشِّرْكُ", "shirk", "mubt", pre=("wa-isti",)), NOUN("وَالْكَذِبُ", "kadhib", "atf", "raf", of=("الشِّرْكُ", "polytheism", "eş-şirk"), pre=("wa",)),
  NOUN("وَالرِّيَاءُ", "riya", "atf", "raf", of=("الشِّرْكُ", "polytheism", "eş-şirk"), pre=("wa",)), NOUN("شَجَرَةٌ", "shajara", "khabar"),
  FI(KHM("نَعْتٍ لِـ«شَجَرَةٌ»", "adjective of «tree»", "«şeceretün»ün na'tına")), NOUN("الْقَلْبِ", "qalb", "majr", by="فِي", p="؛")]),
 SEN(9, "its fruit in this world is fear, care, grief, a tight breast and a dark heart,", "dünyadaki meyvesi korku, tasa, keder, göğüs darlığı ve kalp karanlığıdır,",
 [NOUN("ثَمَرُهَا", "thamar", "mubt", enc="هَا", ref=TREE), FI(KHM("حَالٍ مِنَ «ثَمَرُهَا»", "ḥāl of «its fruit»", "«semerühâ»nın hâline")), NOUN("الدُّنْيَا", "dunya", "majr", by="فِي", sign="maq"),
  NOUN("الْخَوْفُ", "khawf", "khabar"), NOUN("وَالْهَمُّ", "hamm", "atf", "raf", of=("الْخَوْفُ", "fear", "el-havf"), pre=("wa",)), NOUN("وَالْغَمُّ", "ghamm", "atf", "raf", of=("الْخَوْفُ", "fear", "el-havf"), pre=("wa",)),
  NOUN("وَضِيقُ", "diq", "atf", "raf", of=("الْخَوْفُ", "fear", "el-havf"), mudaf=True, pre=("wa",)), NOUN("الصَّدْرِ", "sadr", "mi"),
  NOUN("وَظُلْمَةُ", "zulma", "atf", "raf", of=("الْخَوْفُ", "fear", "el-havf"), mudaf=True, pre=("wa",)), NOUN("الْقَلْبِ", "qalb", "mi", p="،")]),
 SEN(10, "and its fruit in the next is the tree of Zaqqūm and lasting punishment.", "âhiretteki meyvesi ise zakkum ve kalıcı azaptır.",
 [NOUN("وَثَمَرُهَا", "thamar", "mubt", enc="هَا", ref=TREE, pre=("wa",)), FI(KHM("حَالٍ مِنَ «ثَمَرُهَا»", "ḥāl of «its fruit»", "«semerühâ»nın hâline")), NOUN("الْآخِرَةِ", "akhira", "majr", by="فِي"),
  NOUN("الزَّقُّومُ", "zaqqum", "khabar"), NOUN("وَالْعَذَابُ", "adhab", "atf", "raf", of=("الزَّقُّومُ", "Zaqqūm", "ez-zakkûm"), pre=("wa",)), NOUN("الْمُقِيمُ", "muqim", "naat", "raf", of=("الْعَذَابُ", "the punishment", "el-azâb"), p=".")]),
 SEN(11, "God has spoken of these two trees in the sura of Ibrāhīm.", "Allah bu iki ağacı İbrâhîm sûresinde zikretmiştir.",
 [QAD_W(), VERB("ذَكَرَ", "dhakara", "m", doer_after=True), ALLAH("اللَّهُ", "فَاعِلٌ مَرْفُوعٌ بِالضَّمَّةِ", "the doer, in raf'", "fâil, merfû", ["fail"]),
  PART("هَاتَيْنِ", "hatani", "اسْمُ إِشَارَةٍ لِلْمُثَنَّى الْمُؤَنَّثِ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ، جَاءَ بِالْيَاءِ عَلَى صُورَةِ الْمُثَنَّى الْمَنْصُوبِ.", "«these two» — a demonstrative for two feminine things, in nasb as the object, written with the ya as a dual in nasb is.",
       "«bu ikisi» — müennes tesniye işaret ismi, mef'ûlün bih olarak mansûb; mansûb tesniye gibi yâ ile gelmiştir.", ["asma-al-ishara-wa-sighuha", "maful-bihi"], pos="pron"),
  NOUN("الشَّجَرَتَيْنِ", "shajara", "badal", "nasb", sign="du", of=("هَاتَيْنِ", "these two", "hâteyni")), FI(hg("ذَكَرَ", "has spoken", "«zekera»ya")), NOUN("سُورَةِ", "sura-quran", "majr", by="فِي", mudaf=True),
  NAME("إِبْرَاهِيمَ", "ibrahim", "mi", dipt="ujma", p=".")]),
]
NEW = {
 "jadad": NN("جَدَاد", "ج د د", "the cutting of the palm's fruit, the time of picking (also جِدَاد)", "hurma devşirme, devşirme vakti (cidâd da denir)", level=5),
 "riya": NN("رِيَاء", "ر أ ي", "doing good to be seen, showing off", "gösteriş, riya", level=4),
 "zaqqum": NN("زَقُّوم", "ز ق م", "Zaqqūm — the tree whose fruit is the food of the people of the Fire", "zakkum — meyvesi cehennemliklerin yiyeceği olan ağaç", level=4),
}
GLOSS_HERE = {"far-branch": ("a main branch (pl. فُرُوع)", "ana dal (ç. فُرُوع)"), "ghusn": ("a twig, a branch that comes out of a bigger one (pl. أَغْصَان)", "dal, ince dal (ç. أَغْصَان)"),
              "maad": ("the Return: the life after death", "dönüş: âhiret"), "muqim": ("lasting, that stays", "kalıcı, devamlı"), "murr-ant": ("bitter", "acı"), "hulw": ("sweet", "tatlı")}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 4, TITLES[0],
    {"ar": "كُلُّ نَفَسٍ ثَمَرَةٌ", "en": "Every breath is a fruit", "tr": "Her nefes bir meyvedir"},
    "fawaid", ("ص ٢٤٠–٢٤١ (صَفْحَتَا الشَّامِلَةِ ٢٤٨–٢٤٩)", "pp. 240–241 (Shamela pp. 248–249)", "s. 240–241 (Şâmile s. 248–249)"),
    ("مِنْ «السَّنَةُ شَجَرَةٌ» إِلَى «فِي سُورَةِ إِبْرَاهِيمَ»، لَمْ يُحْذَفْ مِنْهُ شَيْءٌ", "one whole section, from «السنة شجرة» to «في سورة إبراهيم», nothing left out", "«السنة شجرة»den «في سورة إبراهيم»e kadar tam bir fasıl; hiçbir şey çıkarılmadı"),
    left=("", "the word «فصل» over the section, and the bullets the print sets before its three paragraphs", "faslın üstündeki «فصل» kelimesi ve baskının üç paragrafın başına koyduğu işaretler"),
    hoca=[("«طَاعَتِهِ» as this print has it, the pronoun read of God; an older print (Shamela book 2394, p. 164) has «في طاعة»", "«طَاعَتِهِ» bu baskıdaki gibi; zamir Allah'a döner okundu; eski bir baskıda (Şâmile kitap 2394, s. 164) «في طاعة»dir"),
          ("«لَا مَقْطُوعَةٌ وَلَا مَمْنُوعَةٌ» are the author's words inside his own sentence; they echo al-Wāqiʿa 56:33 and stand here in raf', as the print vowels them", "«لَا مَقْطُوعَةٌ وَلَا مَمْنُوعَةٌ» müellifin kendi cümlesi içindedir; el-Vâkıa 56:33'e telmihtir ve baskının harekelediği gibi burada merfûdur"),
          ("the two trees of the sura of Ibrāhīm (14:24–26) are the good tree and the bad one; the text names them only by «these two trees»", "İbrâhîm sûresindeki (14:24–26) iki ağaç, güzel ve kötü ağaçtır; metin onları yalnız «bu iki ağaç» diye anar")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE)
