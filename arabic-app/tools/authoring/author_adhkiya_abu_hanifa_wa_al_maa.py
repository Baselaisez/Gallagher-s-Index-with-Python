"""Author content/samples/adhkiya-abu-hanifa-wa-al-maa — Abū Ḥanīfa and the water in the desert (v376-STO).

RECEIVED TEXT, VERBATIM: Ibn al-Jawzī, Kitāb al-Adhkiyāʾ (Shamela 6938), p. 74 (Shamela p. 70), one report from Yaḥyā ibn Jaʿfar:
research/sources/adhkiya-abu-hanifa-wa-al-maa-src.txt.
Run: python3 tools/authoring/author_adhkiya_abu_hanifa_wa_al_maa.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stories376_common import *

SLUG = "adhkiya-abu-hanifa-wa-al-maa"
AH = ("أَبِي حَنِيفَةَ", "Abū Ḥanīfa", "Ebû Hanîfe"); BED = ("الْأَعْرَابِيِّ", "the Bedouin", "bedevî"); YJ = ("يَحْيَى بْنِ جَعْفَرٍ", "Yaḥyā ibn Jaʿfar", "Yahyâ b. Ca'fer"); QIR = ("الْقِرْبَةِ", "the water-skin", "kırba")
TITLES = [{"ar": "شَرْبَةٌ بِخَمْسَةِ دَرَاهِمَ", "en": "A Drink for Five Dirhams", "tr": "Beş Dirheme Bir Yudum"}]
def FIVE(full, role, case=None, **k): return NOUN(full, "khamsa", role, case, mudaf=True, **k)
def DIR(p=None): return tok("دَرَاهِمَ", "dirham", "noun", ["idafa-definiteness", "asma-al-adad-fil-kafiya"], "مُضَافٌ إِلَيْهِ مَجْرُورٌ بِالْفَتْحَةِ نِيَابَةً عَنِ الْكَسْرَةِ، مَمْنُوعٌ مِنَ الصَّرْفِ لِأَنَّهُ عَلَى صِيغَةِ مُنْتَهَى الْجُمُوعِ — وَهُوَ الْمَعْدُودُ.",
   "The second term of the iḍāfa, in jarr by the fatḥa in place of the kasra — barred from tanwin (the furthest plural pattern); the thing counted.", "Muzâfun ileyh, kesrenin yerine fetha ile mecrûr — gayr-i munsarif (müntehe'l-cumû' sîgası); sayılan şey.", punct=p)
S1 = [
 SEN(1, "Yaḥyā ibn Jaʿfar told us, he said: I heard Abū Ḥanīfa say:", "Yahyâ b. Ca'fer bize anlattı, dedi ki: Ebû Hanîfe'nin şöyle dediğini işittim:",
 [ISNAD_HADDATHANA(), NAME("يَحْيَى", "yahya", "fail", sign="maq", dipt="wazn"), BN("raf", YJ), NAME("جَعْفَرٍ", "jafar", "mi"), QALA_HID(YJ),
  VERB("سَمِعْتُ", "samia", "mtu", cl=MAQUL), NOUN("أَبَا", "ab", "maful", sign="5", mudaf=True), NAME("حَنِيفَةَ", "hanifa", "mi", dipt="tanith"),
  VERB("يَقُولُ", "qala", "u", g=["hollow-verbs"], hid="هُوَ", ref=AH, cl=HALCL, p=":")]),
 SEN(2, "I needed water in the desert.", "Çölde suya ihtiyaç duydum.",
 [VERB("احْتَجْتُ", "ihtaja", "mtu", g=["hollow-verbs"], form="form-viii-verbs", cl=MAQUL), PREPT("إِلَى", "ila", hg("احْتَجْتُ", "needed", "«ihtectü»ye")), NOUN("مَاءٍ", "ma-water", "majr", by="إِلَى"),
  NOUN("بِالْبَادِيَةِ", "badiya", "majr", pre=("bi",), note=HG(hg("احْتَجْتُ", "needed", "«ihtectü»ye")), p=".")]),
 SEN(3, "A Bedouin came to me with a skin of water,", "Yanında bir kırba su olan bir bedevî geldi;",
 [VERB("فَجَاءَنِي", "jaa", "m", g=["hollow-verbs", "mahmuz-verbs"], enc="نِي", encref=AH, doer_after=True, pre=("fa",)), NOUN("أَعْرَابِيٌّ", "arabi-bedouin", "fail"),
  NOUN("وَمَعَهُ", "maa", "zarf", enc="هُ", ref=BED, pre=("wa-hal",), note=(" — مُتَعَلِّقٌ بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ", " — it hangs on an omitted predicate, placed first", " — öne alınmış mahzûf habere müteallik")),
  NOUN("قِرْبَةٌ", "qirba", "mubtm", note=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ", "; the sentence is a ḥāl, in the seat of nasb", "; cümle hâl olarak mahallen mansûb")),
  PREPT("مِنْ", "min", KHM("نَعْتٍ لِـ«قِرْبَةٌ»", "adjective of «a skin»", "«kırbetün»ün na'tına")), NOUN("مَاءٍ", "ma-water", "majr", by="مِنْ", p="،")]),
 SEN(4, "but he refused to sell it to me for less than five dirhams.", "ama onu bana beş dirhemden aşağı satmayı kabul etmedi.",
 [VERB("فَأَبَى", "aba", "ma", g=["naqis-verbs", "mahmuz-verbs"], hid="هُوَ", ref=BED, pre=("fa",)),
  AN_M(("فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«أَبَى»", "the object of «refused», in the seat of nasb", "«ebâ»nın mef'ûlüdür, mahallen mansûb")),
  tok("يَبِيعَنِيهَا", "baa", "verb", ["thulathi-mujarrad-babs", "hollow-verbs", "mafulayn", "al-bariz-al-muttasil"], "فِعْلٌ مُضَارِعٌ مَنْصُوبٌ بِـ«أَنْ» وَعَلَامَةُ نَصْبِهِ الْفَتْحَةُ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى الْأَعْرَابِيِّ، وَالنُّونُ لِلْوِقَايَةِ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ أَوَّلُ، وَهَا ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ ثَانٍ.",
      "«sell it to me» — a present verb in nasb after أَنْ, by the fatḥa; its doer is the hidden «he» (the Bedouin); the nūn guards the verb; the ya «me» is the first object and هَا «it» (the skin) the second.", "«onu bana satması» — «en» ile mansûb muzâri, fetha ile; fâili gizli «hüve» (bedevî); nûn vikâye içindir; yâ (bana) birinci, «hâ» (onu, kırbayı) ikinci mef'ûldür.",
      segments=[seg("يَبِيعَ", "baa", "verb"), seg("نِي", "pron-1s", "pron"), seg("هَا", "pron-3fs", "pron")]),
  PART("إِلَّا", "illa", "حَرْفُ حَصْرٍ مَبْنِيٌّ عَلَى السُّكُونِ، لِأَنَّ «أَبَى» فِي مَعْنَى النَّفْيِ.", "إِلَّا restricts: «refused» has the sense of a negation, «would not sell except for …».", "«İllâ» hasr içindir: «ebâ» nefiy anlamındadır, «ancak … karşılığında satardı».", ["istithna"]),
  NOUN("بِخَمْسَةِ", "khamsa", "majr", pre=("bi",), mudaf=True, note=HG(hg("يَبِيعَ", "sell", "«yebîa»ya"))), DIR(".")]),
 SEN(5, "I paid him five dirhams and took the skin.", "Ona beş dirhem verdim ve kırbayı aldım.",
 [VERB("فَدَفَعْتُ", "dafaa", "mtu", pre=("fa",)), PRON_J("إِلَيْهِ", "ila", "هِ", hg("دَفَعْتُ", "paid", "«defa'tü»ye"), ref=BED), FIVE("خَمْسَةَ", "maful"), DIR(),
  VERB("وَقَبَضْتُ", "qabada", "mtu", pre=("wa",)), NOUN("الْقِرْبَةَ", "qirba", "maful", p=".")]),
 SEN(6, "Then I said: «Bedouin, what do you say to some sawīq?»", "Sonra dedim ki: «Ey bedevî, sevîke ne dersin?»",
 [PART("ثُمَّ", "thumma", "حَرْفُ عَطْفٍ لِلتَّرْتِيبِ وَالتَّرَاخِي مَبْنِيٌّ عَلَى الْفَتْحِ.", "ثُمَّ «then» conjoins, in order and after a while.", "«Sümme» tertîb ve terâhî ile atıf harfi.", ["atf-nasaq"]),
  VERB("قُلْتُ", "qala", "mtu", g=["hollow-verbs"], cl=QALA_W, p=":"), YA(),
  tok("أَعْرَابِيُّ", "arabi-bedouin", "noun", ["al-mabni-ghayr-al-lazim-al-maqtu-an-al-idafa-wal-munada"], "مُنَادًى نَكِرَةٌ مَقْصُودَةٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ نَصْبٍ.", "The one called, an indefinite meant for him, built on the ḍamma in the seat of nasb.", "Münâdâ, kastedilmiş nekre; damme üzere mebnî, mahallen mansûb.", punct="،"),
  MA_Q(), NOUN("رَأْيُكَ", "ray", "khabar", enc="كَ", ref=BED, note=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ مَقُولُ الْقَوْلِ", "; the sentence is what is said", "; cümle mekūlü'l-kavl")), PREPT("فِي", "fi", hg("رَأْيُكَ", "your opinion", "«re'yüke»ye")), NOUN("السَّوِيقِ", "sawiq", "majr", by="فِي", p="؟")]),
 SEN(7, "He said: «Give it here.»", "«Ver!» dedi.",
 [QALA_HID(BED, pre=("fa",)),
  tok("هَاتِ", "hati", "noun", ["imperative-amr"], "اسْمُ فِعْلِ أَمْرٍ بِمَعْنَى: أَعْطِ، مَبْنِيٌّ عَلَى الْكَسْرِ، وَفَاعِلُهُ ضَمِيرٌ مُسْتَتِرٌ وُجُوبًا تَقْدِيرُهُ: أَنْتَ — وَقِيلَ: فِعْلُ أَمْرٍ — وَالْجُمْلَةُ مَقُولُ الْقَوْلِ.", "«Give!» — a noun-verb of command, built on the kasra, its doer the hidden «you»; some call it an imperative; it is what is said.", "«Ver!» — emir ism-i fiili, kesre üzere mebnî, fâili vücûben gizli «ente»; emir fiili diyenler de vardır; mekūlü'l-kavl.", punct=".")]),
 SEN(8, "So I gave him sawīq mixed with oil, and he went on eating until he was full.", "Ona zeytinyağıyla yoğrulmuş sevîk verdim; doyuncaya kadar yedi durdu.",
 [VERB("فَأَعْطَيْتُهُ", "ata-give", "mtu", g=["naqis-verbs", "mafulayn"], form="form-iv-verbs", enc="هُ", encref=BED, pre=("fa",)), NOUN("سَوِيقًا", "sawiq", "maful2"),
  NOUN("مَلْتُوتًا", "maltut", "naat", "nasb", of=("سَوِيقًا", "sawīq", "sevîk")), NOUN("بِالزَّيْتِ", "zayt", "majr", pre=("bi",), note=HG(hg("مَلْتُوتًا", "mixed", "«meltûten»e")), p="،"),
  VERB("فَجَعَلَ", "jaala", "m", hid="هُوَ", ref=BED, note=("، وَهُوَ مِنْ أَفْعَالِ الشُّرُوعِ", "; it is a verb of beginning", "; şurû' (başlama) fiillerindendir"), pre=("fa",)),
  VERB("يَأْكُلُ", "akala", "u", g=["mahmuz-verbs"], hid="هُوَ", ref=BED, cl=KH_FIL),
  PART("حَتَّى", "hatta", "حَرْفُ غَايَةٍ وَابْتِدَاءٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "حَتَّى «until», a particle of the limit, opening a clause.", "«Hattâ» — gâye ve ibtidâ harfi.", ["ila-hatta-fi-wal-ba-fil-kafiya"]),
  VERB("امْتَلَأَ", "imtalaa", "m", g=["mahmuz-verbs"], form="form-viii-verbs", hid="هُوَ", ref=BED, p=".")]),
 SEN(9, "Then he grew thirsty and said: «A drink!»", "Sonra susadı ve: «Bir yudum su!» dedi.",
 [PART("ثُمَّ", "thumma", "حَرْفُ عَطْفٍ لِلتَّرْتِيبِ وَالتَّرَاخِي مَبْنِيٌّ عَلَى الْفَتْحِ.", "ثُمَّ «then» conjoins, in order and after a while.", "«Sümme» tertîb ve terâhî ile atıf harfi.", ["atf-nasaq"]),
  VERB("عَطِشَ", "atisha", "m", hid="هُوَ", ref=BED), QALA_HID(BED, pre=("fa",)),
  NOUN("شَرْبَةً", "sharba-tf", "maful", note=(" — لِفِعْلٍ مَحْذُوفٍ تَقْدِيرُهُ: أَعْطِنِي", " — of a verb left unsaid: «give me»", " — mahzûf bir fiilin: «bana ver»"), g=["hadhf-wa-taqdir"], p=".")]),
 SEN(10, "I said: «For five dirhams!»", "«Beş dirheme!» dedim.",
 [VERB("قُلْتُ", "qala", "mtu", g=["hollow-verbs"], cl=QALA_W, p=":"), NOUN("بِخَمْسَةِ", "khamsa", "majr", pre=("bi",), mudaf=True, note=HG(("بِمَحْذُوفٍ تَقْدِيرُهُ: أَبِيعُكَهَا", "a verb left unsaid: «I sell it to you»", "mahzûf bir fiile («onu sana satarım»)"))), DIR(".")]),
 SEN(11, "I took no less than five dirhams from him for a cup of water,", "Bir bardak su için ondan beş dirhemden aşağısını almadım;",
 [LAM_J(pre=("fa",)), VERB("أَنْقُصْهُ", "naqasa", "uj", hid="أَنَا", ref=AH, enc="هُ", encref=BED), PREPT("مِنْ", "min", hg("أَنْقُصْهُ", "less", "«enkushu»ya")), FIVE("خَمْسَةِ", "majr", by="مِنْ"), DIR(),
  PREPT("عَلَى", "ala", hg("أَنْقُصْهُ", "less", "«enkushu»ya")), NOUN("قَدَحٍ", "qadah", "majr", by="عَلَى"), PREPT("مِنْ", "min", KHM("نَعْتٍ لِـ«قَدَحٍ»", "adjective of «a cup»", "«kadehin»in na'tına")), NOUN("مَاءٍ", "ma-water", "majr", by="مِنْ", p="،")]),
 SEN(12, "so I got back the five, and the water stayed with me.", "böylece beş dirhemi geri aldım, su da bana kaldı.",
 [VERB("فَاسْتَرْدَدْتُ", "istaradda", "mtu", g=["doubled-verbs"], form="form-x-verbs", pre=("fa",)), NOUN("الْخَمْسَةَ", "khamsa", "maful"),
  VERB("وَبَقِيَ", "baqiya", "m", g=["naqis-verbs"], doer_after=True, pre=("wa",)), NOUN("مَعِي", "maa", "zarf", sign="ya", enc="ي", ref=AH, note=(" — مُتَعَلِّقٌ بِـ«بَقِيَ»", " — it hangs on «stayed»", " — «bakıye»ye müteallik")), NOUN("الْمَاءُ", "ma-water", "fail", p=".")]),
]
NEW = {
 "sawiq": NN("سَوِيق", "س و ق", "sawīq — ground parched barley or wheat, the traveller's food", "sevîk — kavrulup öğütülmüş arpa ya da buğday, yolcu yiyeceği", level=3),
 "maltut": NN("مَلْتُوت", "ل ت ت", "mixed, moistened (with fat or oil)", "(yağla) yoğrulmuş, ıslatılmış", level=4),
 "qadah": NN("قَدَح", "ق د ح", "a drinking cup, a bowl", "kadeh, bardak", level=2),
 "istaradda": NV("اِسْتَرَدَّ", "ر د د", "X", "to get back, to take back", "geri almak", level=3),
}
V_NEW = {"istaradda": LIKE("istaadda", [("ع", "ر")], masdar="اِسْتِرْدَاد", ismFail="مُسْتَرِدّ", ismMaful="مُسْتَرَدّ", majhulMazi="اُسْتُرِدَّ", majhulMudari="يُسْتَرَدُّ", note="مُضَاعَفٌ مِنْ بَابِ الِاسْتِفْعَالِ: اِسْتَرَدَّ مَالَهُ: أَخَذَهُ بَعْدَ أَنْ دَفَعَهُ.")}
GLOSS_HERE = {"yahya": ("Yaḥyā — in «Yaḥyā ibn Jaʿfar», who tells the tale from Abū Ḥanīfa", "Yahyâ — hikâyeyi Ebû Hanîfe'den nakleden «Yahyâ b. Ca'fer»"), "jafar": ("Jaʿfar — here the father of Yaḥyā, the narrator", "Ca'fer — burada râvi Yahyâ'nın babası"),
              "dafaa": ("to hand over, to pay (دَفَعَ إِلَيْهِ)", "vermek, ödemek («defea ileyh»)"), "qabada": ("to take into one's hand, to receive", "teslim almak, eline almak"), "jaala": ("(with a present verb) to begin, to go on doing", "(muzâri ile) başlamak, yapıp durmak"),
              "naqasa": ("to give (someone) less, to lower the price for", "eksiltmek, (fiyatta) indirim yapmak")}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 3, TITLES[0],
    {"ar": "بَاعَهُ الْمَاءَ غَالِيًا، فَاشْتَرَى مِنْهُ شَرْبَةً بِثَمَنِهِ", "en": "The dear water, and what a dry supper did for its price", "tr": "Pahalı su ve kuru bir yemeğin onun fiyatına ettiği"},
    "adhkiya", ("ص ٧٤ (صَفْحَةُ الشَّامِلَةِ ٧٠)", "p. 74 (Shamela p. 70)", "s. 74 (Şâmile s. 70)"),
    ("خَبَرٌ وَاحِدٌ تَامٌّ مِنْ «حَدَّثَنَا يَحْيَى بْنُ جَعْفَرٍ» إِلَى «وَبَقِيَ مَعِي الْمَاءُ»", "one whole report, from «حدثنا يحيى بن جعفر» to «وبقي معي الماء»", "«حدثنا يحيى بن جعفر»den «وبقي معي الماء»e kadar tam bir haber"),
    extra=("", "HOW TO READ IT: Ibn al-Jawzī tells it among the reports of Abū Ḥanīfa's quick wit; it is an anecdote, not a legal ruling, and its chain is not given in full. ", "NASIL OKUNUR: İbnü'l-Cevzî bunu Ebû Hanîfe'nin zekâsına dair haberler arasında anlatır; bir hikâyedir, fıkhî bir hüküm değildir, senedi de tam verilmemiştir. "),
    hoca=[("whether a tale in which Abū Ḥanīfa outbargains a Bedouin over water belongs on a student's shelf (told as wit; the man had set the price first)", "Ebû Hanîfe'nin su üzerinden bir bedevîyi pazarlıkta yendiği bir hikâyenin talebe rafında yeri olup olmadığı (zekâ olarak anlatılır; fiyatı önce bedevî koymuştur)"),
          ("«فلم أنقصه» vowelled أَنْقُصْهُ (Form I, «I gave him no less»)", "«فلم أنقصه» أَنْقُصْهُ (sülâsî) harekelendi"),
          ("«شربة» in nasb by an unsaid «give me»; raf' is possible", "«شربة» mahzûf «ver» fiiliyle mansûb okundu; merfû da mümkündür")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE, V_NEW=V_NEW)
