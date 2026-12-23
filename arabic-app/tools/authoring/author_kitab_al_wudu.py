"""Author content/samples/kitab-al-wudu — «الْوُضُوءُ», on the shelf «الْفِقْه» (v376-FQH, stage two).

RECEIVED TEXT, VERBATIM: al-Qudūrī (d. 428), al-Mukhtaṣar, ed. ʿUwayḍa, DKI 1997, p. 11 (Shamela 124336, p. 1): what is obligatory, sunna and
recommended in the ablution. research/sources/kitab-al-wudu-src.txt; vowels checked against al-Jawhara 1:4–7.
Run: python3 tools/authoring/author_kitab_al_wudu.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from fiqh376_common import *

SLUG = "kitab-al-wudu"
W = ("الْمُتَوَضِّئِ", "the one making the ablution", "abdest alan")
TITLES = [{"ar": "فَرْضُ الطَّهَارَةِ", "en": "What Is Obligatory", "tr": "Abdestin Farzları"}, {"ar": "سُنَنُ الطَّهَارَةِ", "en": "What Is Sunna and Recommended", "tr": "Abdestin Sünnetleri ve Müstehapları"}]
def DO(full, lex, kind, **kw): return VERB(full, lex, kind, hid="هُوَ", ref=W, **kw)
GH = ("غَسْلُ", "washing", "yıkama")
def L(full, lex, **kw): return NOUN(full, lex, "atf", "raf", pre=("wa",), of=GH, **kw)
S1 = [
 SEN(1, "What is obligatory in purification is washing the three limbs and wiping the head.", "Taharetin farzı, üç uzvu yıkamak ve başı meshetmektir.",
 [NOUN("فَفَرْضُ", "fard", "mubt", pre=("fa-isti",), mudaf=True), NOUN("الطَّهَارَةِ", "tahara", "mi", p=":"), NOUN("غَسْلُ", "ghasl", "khabar", mudaf=True), NOUN("الْأَعْضَاءِ", "udw", "mi", g=("jam-taksir",)), NOUN("الثَّلَاثَةِ", "thalatha", "naat", "jarr", of=("الْأَعْضَاءِ", "the limbs", "uzuvlar"), g=("asma-al-adad-fil-kafiya",), note=(" — وَهِيَ الْوَجْهُ وَالْيَدَانِ وَالرِّجْلَانِ", " — the face, the arms and the feet", " — yüz, kollar ve ayaklar"), p="،"),
  L("وَمَسْحُ", "mash", mudaf=True), NOUN("الرَّأْسِ", "ras", "mi", p=".")]),
 SEN(2, "The elbows and the ankles are included in the washing.", "Dirsekler ve topuklar yıkamaya dahildir.",
 [NOUN("وَالْمِرْفَقَانِ", "marfiq", "mubt", pre=("wa-isti",), sign="du", g=("al-muthanna",)), NOUN("وَالْكَعْبَانِ", "kab-ankle", "atf", "raf", pre=("wa",), sign="du", of=("الْمِرْفَقَانِ", "the elbows", "dirsekler"), g=("al-muthanna",)), VERB("يَدْخُلَانِ", "dakhala", "u5d", g=["afal-khamsa"], cl=KH("الْمُبْتَدَإِ", "the mubtadaʾ", "mübtedânın")), PREPT("فِي", "fi", HG("يَدْخُلَانِ", "are included", "yedhulâni'ye")), NOUN("الْغَسْلِ", "ghasl", "majr", by="فِي", p=".")]),
 SEN(3, "What is obligatory in wiping the head is the measure of the forelock.", "Başı meshetmede farz olan, perçem kadar bir miktardır.",
 [NOUN("وَالْمَفْرُوضُ", "mafrud", "mubt", pre=("wa-isti",)), PREPT("فِي", "fi", HG("الْمَفْرُوضُ", "what is obligatory", "mefrûda")), NOUN("مَسْحِ", "mash", "majr", by="فِي", mudaf=True), NOUN("الرَّأْسِ", "ras", "mi"), NOUN("مِقْدَارُ", "miqdar", "khabar", mudaf=True), NOUN("النَّاصِيَةِ", "nasiya-forelock", "mi", p=".")]),
]
S2 = [
 SEN(1, "The sunnas of purification are: washing the hands before putting them in, when the one making the ablution wakes from his sleep;", "Taharetin sünnetleri şunlardır: abdest alan kişi uykusundan uyandığında, ellerini (kaba) sokmadan önce yıkamak;",
 [NOUN("وَسُنَنُ", "sunna", "mubt", pre=("wa-isti",), mudaf=True, g=("jam-taksir",)), NOUN("الطَّهَارَةِ", "tahara", "mi", p=":"), NOUN("غَسْلُ", "ghasl", "khabar", mudaf=True), NOUN("الْيَدَيْنِ", "yad", "mi", sign="du", g=("al-muthanna",)),
  Z("قَبْلَ", "qabla", hang=HG("غَسْلُ", "washing", "ğaslü'ye")), NOUN("إِدْخَالِهِمَا", "idkhal", "mi", enc="هِمَا", ref=("الْيَدَيْنِ", "the hands", "eller"), note=("، أَيْ: فِي الْإِنَاءِ", " — into the vessel, as the commentators say", " — şârihlerin dediği gibi: kaba")),
  IDHA(hang=True), VERB("اسْتَيْقَظَ", "istayqaza", "m", form="form-x-verbs", doer_after=True, cl=SHI), NOUN("الْمُتَوَضِّئُ", "mutawaddi", "fail"), PREPT("مِنْ", "min", HG("اسْتَيْقَظَ", "wakes", "isteykaza'ya")), NOUN("نَوْمِهِ", "nawm", "majr", by="مِنْ", enc="هِ", ref=W, p="،")]),
 SEN(2, "naming Allah Most High at the beginning of the ablution, cleaning the teeth, rinsing the mouth and drawing water into the nose;", "abdestin başında Yüce Allah'ın adını anmak, misvak kullanmak, ağza ve buruna su vermek;",
 [L("وَتَسْمِيَةُ", "tasmiya", mudaf=True), ALLAH_MI(), TAALA(), PREPT("فِي", "fi", HG("تَسْمِيَةُ", "naming", "tesmiyeye")), NOUN("ابْتِدَاءِ", "ibtida-start", "majr", by="فِي", mudaf=True), NOUN("الْوُضُوءِ", "wudu", "mi", p="،"), L("وَالسِّوَاكُ", "siwak", p="،"), L("وَالْمَضْمَضَةُ", "madmada", p="،"), L("وَالِاسْتِنْشَاقُ", "istinshaq", p="،")]),
 SEN(3, "wiping the ears, passing the fingers through the beard and between the fingers, and repeating the washing up to three times.", "kulakları meshetmek, sakalı ve parmakları hilâllemek ve yıkamayı üçe kadar tekrarlamak.",
 [L("وَمَسْحُ", "mash", mudaf=True), NOUN("الْأُذُنَيْنِ", "udhun", "mi", sign="du", g=("al-muthanna",), p="،"), L("وَتَخْلِيلُ", "takhlil", mudaf=True), NOUN("اللِّحْيَةِ", "lihya", "mi"), NOUN("وَالْأَصَابِعِ", "isba", "atf", "jarr", pre=("wa",), of=("اللِّحْيَةِ", "the beard", "sakal"), g=("jam-taksir",), p="،"),
  L("وَتَكْرَارُ", "takrar", mudaf=True), NOUN("الْغَسْلِ", "ghasl", "mi"), PREPT("إِلَى", "ila", HG("تَكْرَارُ", "repeating", "tekrâra")), NOUN("الثَّلَاثِ", "thalath", "majr", by="إِلَى", p=".")]),
 SEN(4, "It is recommended for the one making the ablution that he intend purification, take in the whole of his head with the wiping, and keep the order of the ablution,", "Abdest alanın taharete niyet etmesi, meshi başının tamamına yayması ve abdestte sırayı gözetmesi müstehaptır;",
 [VERB("وَيُسْتَحَبُّ", "istahabba", "pu", form="form-x-verbs", g=["doubled-verbs", "naib-al-fail"], pre=("wa-isti",), note=("، وَنَائِبُ الْفَاعِلِ الْمَصْدَرُ الْمُؤَوَّلُ بَعْدَهُ", "; its deputy doer is the maṣdar clause that follows", "; nâib-i fâili sonraki te'vîlî masdardır")), NOUN("لِلْمُتَوَضِّئِ", "mutawaddi", "majr", pre=("li",), note=JN(HG("يُسْتَحَبُّ", "is recommended", "yüstehabbü'ye"))),
  AN_M(), DO("يَنْوِيَ", "nawa", "us", g=["naqis-verbs"], cl=MAS("نَائِبُ فَاعِلِ «يُسْتَحَبُّ»", "is the deputy doer of «is recommended»", "«yüstehabbü»nün nâib-i fâili")), NOUN("الطَّهَارَةَ", "tahara", "maful", p="،"), DO("وَيَسْتَوْعِبَ", "istawaba", "usatf", form="form-x-verbs", pre=("wa",)), NOUN("رَأْسَهُ", "ras", "maful", enc="هُ", ref=W), NOUN("بِالْمَسْحِ", "mash", "majr", pre=("bi",), note=JN(HG("يَسْتَوْعِبَ", "take in", "yestev'ibe'ye")), p="،"),
  DO("وَيُرَتِّبَ", "rattaba", "usatf", form="form-ii-verbs", pre=("wa",)), NOUN("الْوُضُوءَ", "wudu", "maful", p="،")]),
 SEN(5, "so that he begins with what Allah Most High mentioned first, and with the right side.", "böylece Yüce Allah'ın zikretmeye başladığıyla ve sağ taraflarla başlaması.",
 [DO("فَيَبْدَأَ", "badaa", "usatf", g=["mahmuz-verbs"], pre=("fa",)), PM("بِمَا", ("بِ", "مَا"), "bi", HG("يَبْدَأَ", "begins", "yebdee'ye"), w="ma", en="with what", tr="şeyle"), VERB("بَدَأَ", "badaa", "m", g=["mahmuz-verbs"], doer_after=True, cl=SILA), ALLAH_FAIL(), TAALA(), NOUN("بِذِكْرِهِ", "dhikr", "majr", pre=("bi",), enc="هِ", ref=("«مَا»", "«what»", "«mâ»"), note=JN(HG("بَدَأَ", "began", "bedee'ye"))), NOUN("وَبِالْمَيَامِنِ", "maymana", "majr", pre=("wa", "bi"), g=("jam-taksir",), note=JN(HG("يَبْدَأَ", "begins", "yebdee'ye")), p=".")]),
]
CHAPS = [S1, S2]
NEW, V = new_of(CHAPS)
GLOSS_HERE = {
 "fard": ("what is obligatory: it cannot be left out (fiqh)", "farz: terk edilemeyen, yapılması kesin gereken (fıkıh)"), "mafrud": ("what is made obligatory", "farz kılınan"),
 "sunna": ("a sunna: what the Prophet ﷺ used to do, below the obligatory (fiqh)", "sünnet: Peygamber'in ﷺ devamlı yaptığı, farzın altındaki amel (fıkıh)"), "mash": ("wiping with a wet hand", "ıslak elle meshetme"),
 "istahabba": ("(passive) to be recommended (fiqh)", "(meçhul) müstehap olmak (fıkıh)"), "tasmiya": ("naming (Allah): saying bismillāh", "besmele çekme"), "istinshaq": ("drawing water into the nose", "buruna su çekme"),
 "rattaba": ("to do in order", "sırasıyla yapmak"), "miqdar": ("a measure, an amount", "miktar, ölçü"), "dakhala": ("to be included (in: fī)", "dahil olmak (في ile)"), "udw": ("a limb", "uzuv"), "nasiya-forelock": ("the forelock; the front of the head", "perçem; başın ön kısmı"), "wudu": ("the ablution before prayer", "abdest"),
}
MANIFEST = manifest_fiqh(SLUG, "quduri", 4, {"ar": "الْوُضُوءُ", "en": "The Ablution", "tr": "Abdest"},
 {"en": "The first page of al-Qudūrī's Mukhtaṣar: what is obligatory, what is sunna and what is recommended in the ablution", "tr": "Kudûrî'nin Muhtasar'ının ilk sayfası: abdestin farzları, sünnetleri ve müstehapları"},
 ("كِتَابُ الطَّهَارَةِ، ص ١١", "Kitāb al-ṭahāra, p. 11 (Shamela p. 1)", "Kitâbü't-tahâre, s. 11 (Şâmile s. 1)"),
 ("مَوْضِعَانِ مُتَتَابِعَانِ: مِنْ «فَفَرْضُ الطَّهَارَةِ» إِلَى «النَّاصِيَةِ»، وَمِنْ «وَسُنَنُ الطَّهَارَةِ» إِلَى «وَبِالْمَيَامِنِ»", "two spans of one page: from «What is obligatory in purification» to «the forelock», and from «The sunnas of purification» to «the right side»", "aynı sayfadan iki parça: «Taharetin farzı»ndan «perçem»e ve «Taharetin sünnetleri»nden «sağ taraflar»a kadar"),
 left=("آيَةُ الْوُضُوءِ قَبْلَهُ، وَحَدِيثُ الْمُغِيرَةِ بَيْنَ الْمَوْضِعَيْنِ، وَنَوَاقِضُ الْوُضُوءِ بَعْدَهُ", "the verse of the ablution before it, the ḥadīth of al-Mughīra between the two spans, and what breaks the ablution after it", "öncesindeki abdest âyeti, iki parça arasındaki Muğîre hadisi ve sonrasındaki abdesti bozanlar"),
 fixes=[("وغسل", "غَسْلُ", "Jawhara 1:5"), ("إدخالها", "إِدْخَالِهِمَا", "Jawhara 1:5")], witness=("jawhara",),
 hoca=[("«ويستوعب … ويرتب … فيبدأ» are read in nasb, conjoined to «أن ينوي» (all recommended); al-Jawhara vowels them in raf', as new statements", "«ويستوعب … ويرتب … فيبدأ», «أن ينوي»ye atfedilerek mansûb okunmuştur (hepsi müstehap); Cevhere bunları yeni cümleler olarak merfû harekeler"),
       ("«مقدار الناصية» is read in raf' as the khabar; al-Jawhara prints it in nasb", "«مقدار الناصية» haber olarak merfû okunmuştur; Cevhere'de mansûbdur"),
       ("other copies have «ثلاثا» after «غسل اليدين» and «الإناء» after «إدخالهما»; this print has neither, and nothing was added", "başka nüshalarda «غسل اليدين»den sonra «ثلاثا», «إدخالهما»dan sonra «الإناء» vardır; bu baskıda yoktur, eklenmemiştir")])
finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE=GLOSS_HERE, LEMMA_HERE={"marfiq": "مِرْفَق"}, V_NEW=V, FIX=[("وغسل", "غسل", 1), ("إدخالها", "إدخالهما", 1)])
