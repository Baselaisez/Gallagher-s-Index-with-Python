"""Author content/samples/bayan-kalimat-ibn-hazm — six sayings of Ibn Ḥazm, each built on a likeness (v379-STO).

RECEIVED TEXT, VERBATIM: Ibn Ḥazm, al-Akhlāq wa-l-siyar (Shamela 6874), pp. 16, 22, 23, 27, 30, 40; the words between the sayings are left out,
each gap marked «[…]»: research/sources/bayan-kalimat-ibn-hazm-src.txt.
Run: python3 tools/authoring/author_bayan_kalimat_ibn_hazm.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stories379_common import *

SLUG = "bayan-kalimat-ibn-hazm"
YOU = ("الْمُخَاطَبِ", "the one spoken to", "muhâtap"); WHO = ("مَنْ", "the one who", "«men»"); FIRE = ("النَّارِ", "the fire", "ateş"); MED = ("الدَّوَاءِ", "the medicine", "ilaç")
MILL = ("الْمِطْحَنَةِ", "the mill", "değirmen")
TITLES = [{"ar": "كَلِمَاتٌ لِابْنِ حَزْمٍ", "en": "Six Sayings of Ibn Ḥazm", "tr": "İbn Hazm'dan Altı Söz"}]
def MAN_M(full, seat, en, tr, pre=(), p=None):
    return PART(full, "man-mawsula", "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ " + seat + ".", "«the one who», a relative, built on sukūn, " + en + ".", "«... kimse», ism-i mevsûl, sükûn üzere mebnî, " + tr + ".", ["ism-mawsul"], p=p, pre=pre, pos="pron")
SILA_N = (" — وَالْجُمْلَةُ صِلَةُ الْمَوْصُولِ لَا مَحَلَّ لَهَا مِنَ الْإِعْرَابِ", "; the clause completes the relative and has no seat", "; cümle sıladır, i'râbdan mahalli yoktur")
def IMMA(full, pre=(), p=None):
    return PART(full, "imma", "حَرْفُ تَفْصِيلٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "إِمَّا «either … or», the letter that sets out the two cases.", "«ya ... ya» — tafsîl harfi.", ["atf-nasaq"], pre=pre, p=p)
S1 = [
 SEN(1, "He who gives his self away for a passing thing of this world is like one who sells rubies for pebbles.", "Nefsini dünyanın geçici bir malı uğruna harcayan, yakutu çakıl taşına satan gibidir.",
 [NOUN("وَبَاذِلُ", "badhil", "mubt", mudaf=True, pre=("wa-isti",)), NOUN("نَفْسِهِ", "nafs", "mi", enc="هِ", ref=("الْبَاذِلِ", "the giver", "harcayan"), note=(" — وَهُوَ مَفْعُولٌ فِي الْمَعْنَى", " — in sense it is the object of the giving", " — mânâca mef'ûldür")),
  PREPT("فِي", "fi", hg("بَاذِلُ", "gives away", "«bâzil»e")), NOUN("عَرَضِ", "arad-goods", "majr", by="فِي", mudaf=True), NOUN("دُنْيَا", "dunya", "mi", sign="maq"),
  KAF_N("كَبَائِعِ", "bai", KHM("خَبَرِ «بَاذِلُ»", "predicate of «he who gives away»", "«bâzil»in haberine"), mudaf=True), NOUN("الْيَاقُوتِ", "yaqut", "mi"),
  NOUN("بِالْحَصَى", "hasa-pebbles", "majr", pre=("bi",), sign="maq", note=HG(hg("بَائِعِ", "sells", "«bâi'»e")), p=GAP)]),
 SEN(2, "To spread knowledge among those who are not its people does them harm,", "İlmi, ehli olmayanların arasında yaymak onları bozar;",
 [NOUN("نَشْرُ", "nashr", "mubt", mudaf=True), NOUN("الْعِلْمِ", "ilm", "mi"), NOUN("عِنْدَ", "inda", "zarf", mudaf=True, note=(" — مُتَعَلِّقٌ بِـ«نَشْرُ»", "; it hangs on «spreading»", "; «neşr»e müteallik")),
  MAN_M("مَنْ", "فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ", "in the seat of jarr, the second term", "mahallen mecrûr muzâfun ileyh"),
  tok("لَيْسَ", "laysa", "verb", ["kana-wa-akhawatuha"], "فِعْلٌ مَاضٍ نَاقِصٌ جَامِدٌ مَبْنِيٌّ عَلَى الْفَتْحِ، وَاسْمُهُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى «مَنْ» — وَالْجُمْلَةُ صِلَةُ الْمَوْصُولِ لَا مَحَلَّ لَهَا مِنَ الْإِعْرَابِ.",
      "The frozen defective verb «is not», built on fatḥa; its noun is the hidden «he» (the one who); the clause completes the relative and has no seat.", "Câmid nâkıs mâzî «değildir», fetha üzere mebnî; ismi gizli «hüve» («men»e döner); cümle sıladır, mahalli yoktur."),
  PREPT("مِنْ", "min", KHM("خَبَرِ «لَيْسَ»", "predicate of «is not»", "«leyse»nin haberine")), NOUN("أَهْلِهِ", "ahl", "majr", by="مِنْ", enc="هِ", ref=("الْعِلْمِ", "knowledge", "ilim")),
  NOUN("مُفْسِدٌ", "mufsid", "khabar"), PRON_J("لَهُمْ", "li", "هُمْ", hg("مُفْسِدٌ", "does harm", "«müfsid»e"), ref=WHO, p="،")]),
 SEN(3, "as when you feed honey and sweets to one with inflammation and fever,", "tıpkı iltihabı ve ateşi olana bal ve tatlı yedirmen,",
 [KAF_N("كَإِطْعَامِكَ", "itam", KHM("خَبَرٍ ثَانٍ لِـ«نَشْرُ»", "second predicate of «to spread»", "«neşr»in ikinci haberine"), enc="كَ", ref=YOU, note=(" — وَالْكَافُ فَاعِلُ الْمَصْدَرِ فِي الْمَعْنَى", " — in sense «you» are the doer of the feeding", " — kâf mânâca masdarın fâilidir")),
  NOUN("الْعَسَلَ", "asal", "maful", note=(" — لِلْمَصْدَرِ «إِطْعَام»، مُقَدَّمٌ عَلَى الْأَوَّلِ", " — of the maṣdar «feeding», set before the first object", " — «it'âm» masdarının; birinci mef'ûlden öne alınmıştır")),
  NOUN("وَالْحَلْوَاءَ", "halwa-sweets", "atf", "nasb", of=("الْعَسَلَ", "honey", "el-asel"), pre=("wa",)),
  MAN_M("مَنْ", "فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِلْمَصْدَرِ", "in the seat of nasb, the object of the maṣdar", "masdarın mef'ûlü olarak mahallen mansûb"),
  PRON_J("بِهِ", "bi", "هِ", KHM("خَبَرٍ مُقَدَّمٍ", "predicate placed first", "mukaddem habere"), ref=WHO), NOUN("احْتِرَاقٌ", "ihtiraq", "mubtm", note=SILA_N),
  NOUN("وَحُمَّى", "humma-fever", "atf", "raf", of=("احْتِرَاقٌ", "inflammation", "ihtirâkun"), sign="maq", dipt="alif", pre=("wa",), p="،")]),
 SEN(4, "or have one whose head aches from raging yellow bile smell musk and ambergris.", "yahut safra taşkınlığından başı ağrıyana misk ve amber koklatman gibi.",
 [PART("أَوْ", "aw", "حَرْفُ عَطْفٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "أَوْ «or», a conjunction.", "«Ev» — «veya», atıf harfi.", ["atf-nasaq"]),
  KAF_N("كَتَشْمِيمِكَ", "tashmim", KHM("مَعْطُوفٍ عَلَى خَبَرِ «نَشْرُ»", "word conjoined to the predicate of «to spread»", "«neşr»in haberine ma'tûfa"), enc="كَ", ref=YOU, note=(" — وَالْكَافُ فَاعِلُ الْمَصْدَرِ فِي الْمَعْنَى", " — in sense «you» are its doer", " — kâf mânâca masdarın fâilidir")),
  NOUN("الْمِسْكَ", "misk", "maful", note=(" — لِلْمَصْدَرِ «تَشْمِيم»", " — of the maṣdar", " — masdarın")), NOUN("وَالْعَنْبَرَ", "anbar", "atf", "nasb", of=("الْمِسْكَ", "musk", "el-misk"), pre=("wa",)),
  PART("لِمَنْ", "man-mawsula", "مَنْ اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ بِاللَّامِ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«تَشْمِيم».", "«to one who» — a relative in the seat of jarr after the lam; the phrase hangs on «have smell».", "«... kimseye» — lâm ile mahallen mecrûr ism-i mevsûl; câr-mecrûr «teşmîm»e müteallik.", ["ism-mawsul", "huruf-jarr"], pre=("li",), pos="pron"),
  PRON_J("بِهِ", "bi", "هِ", KHM("خَبَرٍ مُقَدَّمٍ", "predicate placed first", "mukaddem habere"), ref=WHO), NOUN("صُدَاعٌ", "suda", "mubtm", note=SILA_N),
  PREPT("مِنِ", "min", KHM("نَعْتٍ لِـ«صُدَاعٌ»", "adjective of «headache»", "«sudâun»un na'tına"), role=("، وَحُرِّكَ بِالْكَسْرِ لِالْتِقَاءِ السَّاكِنَيْنِ", ", its nūn moved by a kasra because two quiescents meet", "; iki sâkin karşılaştığı için nûnu kesre aldı")),
  NOUN("احْتِدَامِ", "ihtidam", "majr", by="مِنْ", mudaf=True), NOUN("الصَّفْرَاءِ", "safra-bile", "mi", p=GAP)]),
 SEN(5, "The deep sciences are like a strong medicine: it heals strong bodies and destroys weak ones.", "Derin ilimler kuvvetli ilaç gibidir: güçlü bedenleri iyileştirir, zayıf bedenleri helâk eder.",
 [NOUN("الْعُلُومُ", "ilm", "mubt"), NOUN("الْغَامِضَةُ", "ghamid", "naat", "raf", of=("الْعُلُومُ", "the sciences", "el-ulûm")),
  KAF_N("كَالدَّوَاءِ", "dawa-medicine", KHM("خَبَرِ «الْعُلُومُ»", "predicate of «the sciences»", "«el-ulûm»un haberine")), NOUN("الْقَوِيِّ", "qawi", "naat", "jarr", of=("الدَّوَاءِ", "the medicine", "ed-devâ"), p="؛"),
  VERB("يُصْلِحُ", "aslaha", "u", form="form-iv-verbs", hid="هُوَ", ref=MED, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ مِنَ «الدَّوَاءِ»", "; the clause is a ḥāl of the medicine, in the seat of nasb", "; cümle ilacın hâli olarak mahallen mansûb")),
  NOUN("الْأَجْسَادَ", "jasad", "maful"), NOUN("الْقَوِيَّةَ", "qawi", "naat", "nasb", of=("الْأَجْسَادَ", "the bodies", "el-ecsâd"), p="،"),
  VERB("وَيُهْلِكُ", "ahlaka", "u", form="form-iv-verbs", hid="هُوَ", ref=MED, pre=("wa",)), NOUN("الْأَجْسَادَ", "jasad", "maful"), NOUN("الضَّعِيفَةَ", "daif", "naat", "nasb", of=("الْأَجْسَادَ", "the bodies", "el-ecsâd"), p=GAP)]),
 SEN(6, "But make people like the fire: you warm yourself at it and do not mix with it.", "Lâkin insanları ateş gibi tut: onunla ısınırsın, fakat içine karışmazsın.",
 [PART("وَلَكِنِ", "lakin", "حَرْفُ اسْتِدْرَاكٍ مَبْنِيٌّ عَلَى السُّكُونِ، وَحُرِّكَ بِالْكَسْرِ لِالْتِقَاءِ السَّاكِنَيْنِ.", "«but», the light particle of correction, which governs nothing; its nūn takes a kasra because two quiescents meet.", "«lâkin», amel etmeyen istidrâk harfi; iki sâkin karşılaştığı için nûnu kesre almıştır.", ["atf-nasaq"], pre=("wa",)),
  VERB("اجْعَلْهُمْ", "jaala", "amr", g=["imperative-amr"], enc="هُمْ", encref=("النَّاسِ", "people", "insanlar")),
  KAF_N("كَالنَّارِ", "nar", KHM("مَفْعُولٍ بِهِ ثَانٍ لِـ«اجْعَلْ»", "second object of «make»", "«ic'al»in ikinci mef'ûlüne"), p="؛"),
  VERB("تَدْفَأُ", "dafia", "u", g=["mahmuz-verbs"], hid="أَنْتَ", cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ مِنْ فَاعِلِ «اجْعَلْ»", "; the clause is a ḥāl of the doer of «make», in the seat of nasb", "; cümle «ic'al»in fâilinden hâl olarak mahallen mansûb")),
  PRON_J("بِهَا", "bi", "هَا", hg("تَدْفَأُ", "warm yourself", "«tedfeü»ye"), ref=FIRE), LA_NAFIYA(pre=("wa",)),
  VERB("تُخَالِطُهَا", "khalata-amr", "u", form="form-iii-verbs", hid="أَنْتَ", enc="هَا", encref=FIRE, p=GAP)]),
 SEN(7, "What I have seen most like this world is the shadow play:", "Dünyaya en çok benzettiğim şey gölge oyunudur:",
 [NOUN("أَشْبَهُ", "ashbah-more", "mubt", mudaf=True), MA_L("فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ", "mahallen mecrûr muzâfun ileyh", "in the seat of jarr, the second term"),
  VERB("رَأَيْتُ", "raa", "mtu", g=["naqis-verbs", "mahmuz-verbs"], note=("، وَالْعَائِدُ مَحْذُوفٌ تَقْدِيرُهُ: رَأَيْتُهُ", "; the returning pronoun is left out («saw it»)", "; âid zamiri mahzûftur («onu gördüm»)"), cl=SILA_),
  NOUN("بِالدُّنْيَا", "dunya", "majr", pre=("bi",), sign="maq", note=HG(hg("أَشْبَهُ", "most like", "«eşbeh»e"))), NOUN("خَيَالُ", "khayal", "khabar", mudaf=True), NOUN("الظِّلِّ", "zill", "mi", p="،")]),
 SEN(8, "figures set on a wooden mill that is turned fast, so that one company goes out of sight and another comes into view.", "tahta bir değirmene takılmış suretlerdir; hızla döndürülür, bir takım kaybolur, bir başkası görünür.",
 [HUMA_W("وَهِيَ", ("خَيَالِ الظِّلِّ", "the shadow play", "gölge oyunu"), ("، وَأُنِّثَ لِتَأْنِيثِ الْخَبَرِ «تَمَاثِيلُ»", ", feminine because its predicate «figures» is", ", haberi «temâsîlü» müennes sayıldığı için müennestir"), lex="hiya", b="الْفَتْحِ", pre=("wa-isti",)), NOUN("تَمَاثِيلُ", "timthal", "khabar", dipt="muntaha"), NOUN("مُرَكَّبَةٌ", "murakkab", "naat", "raf", of=("تَمَاثِيلُ", "figures", "temâsîlü")),
  PREPT("عَلَى", "ala", hg("مُرَكَّبَةٌ", "set", "«mürekkebetün»e")), NOUN("مِطْحَنَةِ", "mithana", "majr", by="عَلَى", mudaf=True), NOUN("خَشَبٍ", "khashab", "mi"),
  VERB("تُدَارُ", "adara", "pu", g=["hollow-verbs", "naib-al-fail"], form="form-iv-verbs", hid="هِيَ", ref=MILL, cl=NAAT_JARR), NOUN("بِسُرْعَةٍ", "sura-speed", "majr", pre=("bi",), note=HG(hg("تُدَارُ", "is turned", "«tüdâru»ya")), p="،"),
  VERB("فَتَغِيبُ", "ghaba", "u", g=["hollow-verbs"], doer_after=True, pre=("fa",)), NOUN("طَائِفَةٌ", "taifa", "fail"),
  VERB("وَتَبْدُو", "bada-appear", "uw", g=["naqis-verbs"], doer_after=True, pre=("wa",)), NOUN("أُخْرَى", "ukhra", "fail", sign="maq", dipt="alif", p=GAP)]),
 SEN(9, "Reproof is to a friend what casting is to the ingot: either it comes out pure, or it flies off in smoke.", "Dosta sitem, külçeyi eritip dökmek gibidir: ya saflaşır ya uçar gider.",
 [NOUN("الْعِتَابُ", "itab", "mubt"), NOUN("لِلصَّدِيقِ", "sadiq-friend", "majr", pre=("li",), note=HG(hg("الْعِتَابُ", "reproof", "«el-itâb»a"))),
  KAF_N("كَالسَّبْكِ", "sabk", KHM("خَبَرِ «الْعِتَابُ»", "predicate of «reproof»", "«el-itâb»ın haberine")), NOUN("لِلسَّبِيكَةِ", "sabika", "majr", pre=("li",), note=HG(hg("السَّبْكِ", "casting", "«es-sebk»e")), p="؛"),
  IMMA("فَإِمَّا", pre=("fa",)), VERB("تَصْفُو", "safa-clear", "uw", g=["naqis-verbs"], hid="هِيَ", ref=("السَّبِيكَةِ", "the ingot", "külçe")),
  IMMA("وَإِمَّا", pre=("wa",)), VERB("تَطِيرُ", "tara", "u", g=["hollow-verbs"], hid="هِيَ", ref=("السَّبِيكَةِ", "the ingot", "külçe"), p=".")]),
]
NEW = {
 "badhil": NN("بَاذِل", "ب ذ ل", "one who gives away, who spends (ism fāʿil of بَذَلَ)", "harcayan, veren (بَذَلَ fiilinin ism-i fâili)", level=5),
 "arad-goods": NN("عَرَض", "ع ر ض", "a passing good, what one gets of this world and does not keep", "geçici mal, dünyalık", level=5),
 "hasa-pebbles": NN("حَصَى", "ح ص ي", "pebbles, small stones", "çakıl taşları", level=4),
 "halwa-sweets": NN("حَلْوَاء", "ح ل و", "sweet food, sweets", "tatlı, helva", level=3),
 "tashmim": NN("تَشْمِيم", "ش م م", "making someone smell (a thing) (maṣdar of شَمَّمَ)", "koklatma (شَمَّمَ masdarı)", level=5),
 "suda": NN("صُدَاع", "ص د ع", "a headache", "baş ağrısı", level=4),
 "ihtidam": NN("اِحْتِدَام", "ح د م", "blazing up, raging (of heat, of blood)", "kızışma, taşkınlık (ısı, kan)", level=6),
 "safra-bile": NN("صَفْرَاء", "ص ف ر", "yellow bile — one of the four humours of the old physicians", "safra — eski hekimlerin dört hıltından biri", level=5),
 "ashbah-more": NN("أَشْبَه", "ش ب ه", "more like, most like", "daha çok, en çok benzeyen", level=4),
 "mithana": NN("مِطْحَنَة", "ط ح ن", "a mill", "değirmen", level=5),
 "itab": NN("عِتَاب", "ع ت ب", "reproof between friends", "sitem, dostça kınama", level=4),
 "sabika": NN("سَبِيكَة", "س ب ك", "a cast piece of gold or silver, an ingot", "külçe (dökülmüş altın veya gümüş)", level=5),
 "dafia": NV("دَفِئَ", "د ف أ", "I", "to be warm, to warm oneself", "ısınmak", level=4),
 "adara": NV("أَدَارَ", "د و ر", "IV", "to turn (a thing) round", "döndürmek", level=4),
}
V_NEW = {"dafia": LIKE("zamia", [("ظ([ًٌٍَُِّْ]*)م", "د\\1ف")], masdar="دَفَأ", ismFail="دَفِئ", note="لَازِمٌ مَهْمُوزُ اللَّامِ مِنْ بَابِ سَمِعَ: دَفِئَ بِالنَّارِ يَدْفَأُ دَفَأً: سَخُنَ بِهَا."),
         "adara": LIKE("aada", [("د", "ر"), ("ع", "د")], masdar="إِدَارَة", ismFail="مُدِير", ismMaful="مُدَار", note="أَجْوَفُ وَاوِيٌّ مِنْ بَابِ الْإِفْعَالِ: أَدَارَ الرَّحَى يُدِيرُهَا: جَعَلَهَا تَدُورُ.")}
GLOSS_HERE = {"khayal": ("an image, a shape seen (خَيَالُ الظِّلِّ: the shadow play)", "hayal, görüntü («hayâlü'z-zıll»: gölge oyunu)"), "sabk": ("melting and casting (gold, silver)", "eritip dökme (altın, gümüş)"),
              "jaala": ("to make (a thing) so", "kılmak, yapmak"), "tara": ("to fly; to be gone", "uçmak; yok olup gitmek"), "murakkab": ("mounted, set on", "takılmış, monte edilmiş"),
              "ghamid": ("deep, hard to see into", "derin, kapalı"), "ihtiraq": ("burning; here: inflammation in the body", "yanma; burada: bedendeki iltihap")}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 4, TITLES[0],
    {"ar": "فِي كُلِّ كَلِمَةٍ تَشْبِيهٌ", "en": "A likeness in every saying", "tr": "Her sözde bir benzetme"},
    "ibnhazm", ("ص ١٦، ٢٢، ٢٣، ٢٧، ٣٠، ٤٠ (صَفَحَاتُ الشَّامِلَةِ ٦، ١٢، ١٣، ١٧، ٢٠، ٣٠)", "pp. 16, 22, 23, 27, 30, 40 (Shamela pp. 6, 12, 13, 17, 20, 30)", "s. 16, 22, 23, 27, 30, 40 (Şâmile s. 6, 12, 13, 17, 20, 30)"),
    ("سِتُّ كَلِمَاتٍ عَلَى تَرْتِيبِ الْكِتَابِ، وَمَا بَيْنَهَا مَتْرُوكٌ مُعَلَّمٌ عَلَيْهِ بِـ«[…]»", "six separate sayings in the order of the book; what stands between them is left out, and each gap is marked «[…]» in the text", "kitabın sırasıyla altı ayrı söz; aralarındakiler alınmadı, her boşluk metinde «[…]» ile gösterildi"),
    left=("", "the pages between the sayings; the text is not one running passage of the author's", "sözlerin arasındaki sayfalar; metin müellifin kesintisiz bir pasajı değildir"),
    hoca=[("the sixth «اجْعَلْهُمْ»: the pronoun is people in general, as the lines before it have it (the author advises little mixing)", "altıncıdaki «اجْعَلْهُمْ»: zamir, önceki satırlardaki gibi genel olarak insanlardır (müellif az karışmayı öğütler)"),
          ("«وَلَا تُخَالِطُهَا» read as a negation (rafʿ), joined to «تَدْفَأُ»; a prohibition (jazm) is possible", "«وَلَا تُخَالِطُهَا» «تَدْفَأُ»ya ma'tûf nefiy (ref) okundu; nehiy (cezm) de mümkündür"),
          ("«مطحنة» vowelled مِطْحَنَة, as a tool", "«مطحنة» alet ismi olarak مِطْحَنَة harekelendi"),
          ("«عرض دنيا» read عَرَضِ دُنْيَا (a passing good)", "«عرض دنيا» عَرَضِ دُنْيَا (geçici dünyalık) okundu")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE, V_NEW=V_NEW)
