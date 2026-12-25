"""Author content/samples/sabr-al-bukhari-wa-al-siraj — al-Bukhārī strikes a light fifteen times in one night (v494-SAF).

RECEIVED TEXT, VERBATIM: al-Khaṭīb al-Baghdādī, Tārīkh Baghdād 2:332 (Shamela 736, page 619): research/sources/sabr-al-bukhari-wa-al-siraj-src.txt.
Run: python3 tools/authoring/author_sabr_al_bukhari_wa_al_siraj.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from sabr494_common import *

SLUG = "sabr-al-bukhari-wa-al-siraj"
TITLES = [{"ar": "سِرَاجُ الْبُخَارِيِّ", "en": "al-Bukhārī's Lamp", "tr": "Buhârî'nin Kandili"}]
MB = ("مُحَمَّدٍ الْوَرَّاقِ", "Muḥammad al-Warrāq", "Muhammed el-Verrâk"); BU = ("الْبُخَارِيِّ", "al-Bukhārī", "Buhârî"); US = ("الْبُخَارِيِّ وَمُحَمَّدٍ الْوَرَّاقِ", "al-Bukhārī and Muḥammad al-Warrāq", "Buhârî ile Muhammed el-Verrâk")
HAD = ("الْأَحَادِيثِ", "the ḥadīths", "hadisler"); RAK = ("الرَّكَعَاتِ", "the rakʿas", "rek'atlar")
NMM = ("فِي مَحَلِّ نَصْبٍ نَائِبٌ عَنِ الْمَفْعُولِ الْمُطْلَقِ لِـ«يَقُومُ»", "in the seat of nasb, standing for the absolute object of «gets up»", "«yekūmu»nun mef'ûl-i mutlakının nâibi, mahallen mansûb")
S1 = [
 SEN(1, "Muḥammad ibn Abī Ḥātim, the copyist, told us; he said:", "Bize kâtip Muhammed b. Ebî Hâtim anlattı; dedi ki:",
 [ISNAD_HADDATHANA(), NAME("مُحَمَّدُ", "muhammad", "fail", note=(" — وَحُذِفَ تَنْوِينُهُ لِوَصْفِهِ بِـ«ابْنٍ» مُضَافٍ إِلَى عَلَمٍ", " — it loses its tanwin because «son of (a name)» describes it", " — «falan oğlu» ile vasıflandığı için tenvini düşer")),
  *IBN_BN("raf", "أَبِي", "ab", ("مُحَمَّدُ", "Muḥammad", "Muhammed"), sign="5", mudaf=True, g=["five-nouns"]), NAME("حَاتِمٍ", "abu-hatim-warraq", "mi"),
  NOUN("الْوَرَّاقُ", "warraq", "naat", "raf", of=("مُحَمَّدُ", "Muḥammad", "Muhammed"), g=["sighat-mubalagha"], p="،"), QALA_HID(MB)]),
 SEN(2, "When I was with Abū ʿAbd Allāh on a journey, one room held us both, except at times in the heat of summer.", "Ebû Abdullah ile yolculukta birlikte olduğumda bizi tek bir oda barındırırdı; yalnız yazın en sıcağında bazen böyle olmazdı.",
 [KANA("كَانَ", "m", "after", cl=(" — وَخَبَرُهُ جُمْلَةُ الشَّرْطِ بَعْدَهُ", "; its predicate is the whole «when…» sentence", "; haberi sonraki şart cümlesidir")), NOUN("أَبُو", "ab", "ismk", sign="5", mudaf=True, g=["five-nouns"]), NOUN("عَبْدِ", "abd", "mi", mudaf=True), ALLAH_MI(),
  IDHA_SH(), KANA("كُنْتُ", "mtu", cl=IDHA_SHART), NOUN("مَعَهُ", "maa", "zarf", "nasb", enc="هُ", ref=BU, note=(" — مُتَعَلِّقٌ بِمَحْذُوفٍ خَبَرِ كَانَ", " — it hangs on the omitted predicate of kāna", " — kâne'nin mahzûf haberine müteallik")),
  PREPT("فِي", "fi", KHM("خَبَرِ كَانَ أَيْضًا", "predicate of kāna too", "kâne'nin haberine de")), NOUN("سَفَرٍ", "safar", "majr", by="فِي", p="،"),
  VERB("يَجْمَعُنَا", "jamaa-gather", "u", enc="نَا", encref=US, doer_after=True, cl=JAWAB_IDHA), NOUN("بَيْتٌ", "bayt", "fail"), NOUN("وَاحِدٌ", "wahid", "naat", "raf", of=("بَيْتٌ", "a room", "beyt"), p="،"),
  PART("إِلَّا", "illa", "حَرْفُ اسْتِثْنَاءٍ مَبْنِيٌّ عَلَى السُّكُونِ — وَالْمُسْتَثْنَى مِنْهُ مَحْذُوفٌ تَقْدِيرُهُ: فِي كُلِّ وَقْتٍ.", "إِلَّا «except»; what it excepts from is left out: «(at every time)».", "«İllâ» istisnâ harfi; müstesnâ minh mahzûftur: «(her vakit)».", ["istithna"]),
  PREPT("فِي", "fi", hg("يَجْمَعُ", "held", "«yecmeu»ya")), NOUN("الْقَيْظِ", "qayz", "majr", by="فِي"), NOUN("أَحْيَانًا", "ahyanan", "zarf", "nasb", p=".")]),
 SEN(3, "I used to see him get up in one night fifteen to twenty times;", "Onun bir gecede on beş ile yirmi kere arasında kalktığını görürdüm.",
 [KANA("فَكُنْتُ", "mtu", pre=("fa",)), VERB("أَرَاهُ", "raa", "ua", g=["naqis-verbs", "mahmuz-verbs"], enc="هُ", encref=BU, hid="أَنَا", ref=MB, cl=KH_KANA), VERB("يَقُومُ", "qama", "u", g=["hollow-verbs"], hid="هُوَ", ref=BU, cl=HALCL),
  PREPT("فِي", "fi", hg("يَقُومُ", "get up", "«yekūmu»ya")), NOUN("لَيْلَةٍ", "layla", "majr", by="فِي"), NOUN("وَاحِدَةٍ", "wahid", "naat", "jarr", of=("لَيْلَةٍ", "a night", "leyle")),
  *NUM_TEEN("خَمْسَ", "khams", "خَمْسَ عَشْرَةَ", NMM, "fifteen", "on beş"), NOUN("مَرَّةً", "marra-once", "tamyiz"),
  PREPT("إِلَى", "ila", hg("يَقُومُ", "get up", "«yekūmu»ya")), NOUN("عِشْرِينَ", "ishrun", "majr", by="إِلَى", sign="bn", g=["asma-al-adad-fil-kafiya"]), NOUN("مَرَّةً", "marra-once", "tamyiz", p=".")]),
 SEN(4, "each time he would take the tinder-box, strike a fire with his own hand and light the lamp;", "Her seferinde çakmağı alır, kendi eliyle ateş yakar ve kandili tutuştururdu.",
 [PREPT("فِي", "fi", hg("يَأْخُذُ", "take", "«ye'huzü»ye")), NOUN("كُلِّ", "kull", "majr", by="فِي", mudaf=True), ISHARA_T("ذٰلِكَ", "dhalika", "فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ", "in the seat of jarr, the second term", "mahallen mecrûr muzâfun ileyh", built="الْفَتْحِ"),
  VERB("يَأْخُذُ", "akhadha", "u", g=["mahmuz-verbs"], hid="هُوَ", ref=BU), NOUN("الْقَدَّاحَةَ", "qaddaha", "maful", g=["ism-al-ala"]),
  VERB("فَيُورِي", "awra-kindle", "uy", form="form-iv-verbs", g=["lafif-verbs"], hid="هُوَ", ref=BU, pre=("fa",)), NOUN("نَارًا", "nar", "maful"), NOUN("بِيَدِهِ", "yad", "majr", pre=("bi",), enc="هِ", ref=BU, note=HG(hg("يُورِي", "strike", "«yûrî»ye"))),
  VERB("وَيُسْرِجُ", "asraja", "u", form="form-iv-verbs", hid="هُوَ", ref=BU, pre=("wa",), p=".")]),
 SEN(5, "then he would take out ḥadīths and mark them, then lay down his head.", "Sonra hadisler çıkarıp onlara işaret koyar, ardından başını koyardı.",
 [THUMMA(), VERB("يُخْرِجُ", "akhraja", "u", form="form-iv-verbs", hid="هُوَ", ref=BU), NOUN("أَحَادِيثَ", "hadith", "maful", dipt="muntaha", g=["jam-taksir", "mamnu-min-sarf"]),
  VERB("فَيُعَلِّمُ", "allama", "u", form="form-ii-verbs", hid="هُوَ", ref=BU, pre=("fa",)), PRON_J("عَلَيْهَا", "ala", "هَا", hg("يُعَلِّمُ", "mark", "«yuallimü»ye"), HAD, p="،"),
  THUMMA(), VERB("يَضَعُ", "wadaa", "u", g=["mithal-verbs"], hid="هُوَ", ref=BU), NOUN("رَأْسَهُ", "ras", "maful", enc="هُ", ref=BU, p=".")]),
 SEN(6, "In the last part of the night he would pray thirteen rakʿas, one of them the witr.", "Seher vaktinde on üç rek'at namaz kılar, bunun birini vitir yapardı.",
 [KANA("وَكَانَ", "m", ("هُوَ", BU), pre=("wa",)), VERB("يُصَلِّي", "salla", "uy", form="form-ii-verbs", g=["naqis-verbs"], hid="هُوَ", ref=BU, cl=KH_KANA),
  PREPT("فِي", "fi", hg("يُصَلِّي", "pray", "«yusallî»ye")), NOUN("وَقْتِ", "waqt", "majr", by="فِي", mudaf=True), NOUN("السَّحَرِ", "sahar-dawn", "mi"),
  *NUM_TEEN("ثَلَاثَ", "thalath", "ثَلَاثَ عَشْرَةَ", ("فِي مَحَلِّ نَصْبٍ نَائِبٌ عَنِ الْمَفْعُولِ الْمُطْلَقِ لِـ«يُصَلِّي»", "in the seat of nasb, standing for the absolute object of «pray»", "«yusallî»nin mef'ûl-i mutlakının nâibi, mahallen mansûb"), "thirteen", "on üç"), NOUN("رَكْعَةً", "raka", "tamyiz", p="،"),
  VERB("يُوتِرُ", "awtara", "u", form="form-iv-verbs", g=["mithal-verbs"], hid="هُوَ", ref=BU, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ نَعْتٌ لِلْعَدَدِ", "; the clause is an adjective of the number, in the seat of nasb", "; cümle sayının na'tı, mahallen mansûb")),
  PRON_J("مِنْهَا", "min", "هَا", hg("يُوتِرُ", "make the witr", "«yûtirü»ye"), RAK), NOUN("بِوَاحِدَةٍ", "wahid", "majr", pre=("bi",), note=HG(hg("يُوتِرُ", "make the witr", "«yûtirü»ye")), p=".")]),
 SEN(7, "He never woke me, whenever he got up.", "Bütün bu kalkışlarında beni uyandırmazdı.",
 [KANA("وَكَانَ", "m", ("هُوَ", BU), pre=("wa",)), LA_NAFIYA(), VERB("يُوقِظُنِي", "ayqaza", "u", form="form-iv-verbs", g=["mithal-verbs"], enc="نِي", encref=MB, hid="هُوَ", ref=BU, note=WIQAYA, cl=KH_KANA),
  PREPT("فِي", "fi", hg("يُوقِظُ", "wake", "«yûkızu»ya")), NOUN("كُلِّ", "kull", "majr", by="فِي", mudaf=True),
  PART("مَا", "ma-masdariyya", "حَرْفٌ مَصْدَرِيٌّ مَبْنِيٌّ عَلَى السُّكُونِ — وَالْمَصْدَرُ الْمُؤَوَّلُ مِنْهُ وَمِنَ الْفِعْلِ بَعْدَهُ «قِيَامِهِ» فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ.", "مَا turns the verb after it into a maṣdar, «his getting up», in the seat of jarr, the second term.",
       "«Mâ» masdariyyedir — sonraki fiille «kalkışı» masdarını yapar; mahallen mecrûr muzâfun ileyh.", ["anwa-ma"]), VERB("يَقُومُ", "qama", "u", g=["hollow-verbs"], hid="هُوَ", ref=BU, p=".")]),
 SEN(8, "I said to him: «You bear all this yourself and do not wake me?»", "Ona, «Bütün bunu kendin yükleniyorsun da beni uyandırmıyorsun, öyle mi?» dedim.",
 [VERB("فَقُلْتُ", "qala", "mtu", g=["hollow-verbs"], pre=("fa",), cl=QALA_W), PRON_J("لَهُ", "li", "هُ", hg("قُلْتُ", "said", "«kultü»ye"), BU, p=":"),
  INNA_P("إِنَّكَ", "inna", enc="كَ", ref=BU, cl=MAQUL_N), VERB("تَحْمِلُ", "hamala", "u", hid="أَنْتَ", ref=BU, cl=KH_INNA), PREPT("عَلَى", "ala", hg("تَحْمِلُ", "bear", "«tahmilü»ye")), NOUN("نَفْسِكَ", "nafs", "majr", by="عَلَى", enc="كَ", ref=BU),
  NOUN("كُلَّ", "kull", "maful", mudaf=True), HADHA("فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ", "in the seat of jarr, the second term", "mahallen mecrûr muzâfun ileyh"), LA_NAFIYA(pre=("wa",)),
  VERB("تُوقِظُنِي", "ayqaza", "u", form="form-iv-verbs", g=["mithal-verbs"], enc="نِي", encref=MB, hid="أَنْتَ", ref=BU, note=WIQAYA, p="؟")]),
 SEN(9, "He said: «You are young, and I do not like to spoil your sleep.»", "«Sen gençsin; uykunu bozmak istemem» dedi.",
 [QALA_HID(BU), ANTA("أَنْتَ", "anta", MB), NOUN("شَابٌّ", "shabb", "khabar", note=MAQUL_N), LA_NAFIYA(pre=("fa",)), VERB("أُحِبُّ", "ahabba", "u", form="form-iv-verbs", g=["doubled-verbs"], hid="أَنَا", ref=BU),
  AN_M(("فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«أُحِبُّ»", "in the seat of nasb, the object of «like»", "mahallen mansûb, «uhibbu»nun mef'ûlü")), VERB("أُفْسِدَ", "afsada", "us", form="form-iv-verbs", hid="أَنَا", ref=BU),
  PRON_J("عَلَيْكَ", "ala", "كَ", hg("أُفْسِدَ", "spoil", "«üfside»ye"), MB), NOUN("نَوْمَكَ", "nawm", "maful", enc="كَ", ref=MB, g=["masdar"], p=".")]),
]
NEW = {
 "abu-hatim-warraq": NP("حَاتِم", "Ḥātim — in «Abū Ḥātim»: the father of Muḥammad al-Warrāq, al-Bukhārī's copyist, who tells this story", "Hâtim — «Ebû Hâtim»: bu hikâyeyi anlatan, Buhârî'nin kâtibi Muhammed el-Verrâk'ın babası", level=3),
 "warraq": NN("وَرَّاق", "و ر ق", "a copyist, one who copies books", "kitap yazan kâtip, verrâk", 3),
 "qayz": NN("قَيْظ", "ق ي ظ", "the hottest part of summer", "yazın en sıcak zamanı", 4),
 "qaddaha": NN("قَدَّاحَة", "ق د ح", "a tinder-box: flint and steel for striking fire", "çakmak: taş ile demiri vurup ateş çıkaran alet", 4),
 "asraja": NV("أَسْرَجَ", "س ر ج", "IV", "to light a lamp", "kandil yakmak", 3),
 "sahar-dawn": NN("سَحَر", "س ح ر", "the last part of the night, just before dawn", "seher: gecenin son kısmı, tan yeri ağarmadan önce", 3),
 "ayqaza": NV("أَيْقَظَ", "ي ق ظ", "IV", "to wake (someone)", "uyandırmak", 2),
}
V_NEW = {
 "asraja": SG.derived(SG.B4, SG.W4, "ُ", "أَسْرَج", "سْرِج", "أَسْرِج", "إِسْرَاج", "مُسْرِج", "مُسْرَج", "أُسْرِجَ", "يُسْرَجُ", "أَسْرَجَ السِّرَاجَ: أَوْقَدَهُ."),
 "ayqaza": SG.derived(SG.B4, SG.W4, "ُ", "أَيْقَظ", "وقِظ", "أَيْقِظ", "إِيقَاظ", "مُوقِظ", "مُوقَظ", "أُوقِظَ", "يُوقَظُ", "أَيْقَظَهُ: نَبَّهَهُ مِنْ نَوْمِهِ، وَأَصْلُ الْوَاوِ فِي «يُوقِظُ» يَاءٌ."),
}
CHANGED = []
MANIFEST = manifest376(SLUG, 4, {"ar": "سِرَاجُ الْبُخَارِيِّ", "en": "al-Bukhārī's Lamp", "tr": "Buhârî'nin Kandili"},
 {"ar": "قَامَ فِي لَيْلَةٍ خَمْسَ عَشْرَةَ مَرَّةً", "en": "Up Fifteen Times in One Night", "tr": "Bir Gecede On Beş Kere Kalktı"}, "tbaghdad",
 ("ج ٢، ص ٣٣٢، تَرْجَمَةُ الْبُخَارِيِّ", "vol. 2, p. 332, the life of al-Bukhārī", "c. 2, s. 332, Buhârî'nin hayatı"),
 ("مِنْ «حَدَّثَنَا مُحَمَّدُ بْنُ أَبِي حَاتِمٍ» إِلَى «نَوْمَكَ»", "from «Muḥammad ibn Abī Ḥātim told us» to «your sleep»", "«Haddesenâ Muhammedü'bnü Ebî Hâtim»den «nevmek»e kadar"),
 vow="none", changed=CHANGED,
 left=("الْإِسْنَادُ قَبْلَ «مُحَمَّدِ بْنِ أَبِي حَاتِمٍ»، وَالْخَبَرُ الَّذِي بَعْدَهُ عَنْ فَرَبْرَ", "the chain before «Muḥammad ibn Abī Ḥātim», and the next report, set at Firabr", "«Muhammed b. Ebî Hâtim»den önceki isnâd ve Firebr'de geçen sonraki haber"),
 extra=SERIES(2, ("٤٣ وَ٤٤", "43–44"), ("«أَبُو عَبْدِ اللَّهِ» هُوَ الْبُخَارِيُّ. ", "«Abū ʿAbd Allāh» is al-Bukhārī himself. ", "«Ebû Abdullah», Buhârî'nin künyesidir. ")),
 hoca=[("«فِي كُلِّ مَا يَقُومُ» read with a maṣdar-making مَا", "«fî külli mâ yekūmu»daki «mâ»nın masdariyye okunması"), ("the vowels of the whole passage, which is printed bare", "tamamı harekesiz basılan pasajın harekeleri")])
GLOSS_HERE = {"muhammad": ("Muḥammad — Muḥammad ibn Abī Ḥātim, al-Bukhārī's copyist", "Muhammed — Buhârî'nin kâtibi (verrâkı) Muhammed b. Ebî Hâtim"), "allama": ("to put a mark on (عَلَّمَ عَلَى)", "işaret koymak (عَلَّمَ عَلَى)"), "bayt": ("a room, a house", "oda, ev"), "hamala": ("to carry, to load (عَلَى: on)", "yüklemek, yüklenmek (عَلَى)"), "nafs": ("self", "kendi"), "afsada": ("to spoil", "bozmak"),
 "awra-kindle": ("to strike fire", "çakmakla ateş yakmak"), "awtara": ("to pray the witr, to end with an odd number", "vitir kılmak, tekle bitirmek"), "haddatha": ("to tell, to report", "anlatmak, rivayet etmek"), "akhraja": ("to take out", "çıkarmak"), "wadaa": ("to put down", "koymak"),
 "qama": ("to get up", "kalkmak"), "salla": ("to pray", "namaz kılmak"), "raa": ("to see", "görmek"), "ahabba": ("to like", "sevmek, istemek"), "wahid": ("one", "bir, tek"), "kana": ("to be; used to", "olmak; …-ardı"), "akhadha": ("to take", "almak"), "qala": ("to say", "demek"), "waqt": ("time", "vakit"),
 "jamaa-gather": ("to bring together", "bir araya getirmek, toplamak"), "ras": ("head", "baş"), "yad": ("hand", "el"), "nar": ("fire", "ateş"), "hadith": ("ḥadīth", "hadis"), "safar": ("journey", "yolculuk")}
if __name__ == "__main__":
    finish(SLUG, TITLES, [S1], NEW, MANIFEST, GLOSS_HERE, V_NEW=V_NEW, CHANGED=CHANGED)
