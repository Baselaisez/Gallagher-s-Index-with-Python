"""Author content/samples/bayan-al-rajul-fi-al-bir — the man in the well, and what each thing stands for (v379-STO).

RECEIVED TEXT, VERBATIM: Kalīla wa-Dimna, bāb Barzawayh (Shamela 26537), pp. 89–90, one unbroken passage; ch. 1 the likeness, ch. 2 the author's own
naming of its parts: research/sources/bayan-al-rajul-fi-al-bir-src.txt.
Run: python3 tools/authoring/author_bayan_al_rajul_fi_al_bir.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stories379_common import *

SLUG = "bayan-al-rajul-fi-al-bir"
MAN = ("الرَّجُلِ", "the man", "adam"); WELL = ("الْبِئْرِ", "the well", "kuyu"); SNAKES = ("الْحَيَّاتِ", "the snakes", "yılanlar"); DRAGON = ("التِّنِّينِ", "the dragon", "ejderha")
TWIGS = ("الْغُصْنَيْنِ", "the two branches", "iki dal"); RATS = ("الْجُرَذَيْنِ", "the two rats", "iki fare"); HONEY = ("الْعَسَلِ", "the honey", "bal"); HUM = ("الْأَخْلَاطِ", "the humours", "hıltlar"); MANN = ("الْإِنْسَانِ", "man", "insan")
FI = lambda h, **k: PREPT("فِي", "fi", h, **k)
ALA = lambda h, **k: PREPT("عَلَى", "ala", h, **k)
AN = lambda h, **k: PREPT("عَنْ", "an", h, **k)
BI = lambda full, lex, h, **k: NOUN(full, lex, "majr", pre=("bi",), note=HG(h), **k)
SHB = hg("شَبَّهْتُ", "I likened", "«şebbehtü»ye")
def SHABBAHTU(full="وَشَبَّهْتُ", pre=("wa",)): return VERB(full, "shabbaha", "mtu", form="form-ii-verbs", pre=pre)
HAL_CL = lambda ar, en, tr: (" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ مِنْ " + ar, "; the clause is a ḥāl of " + en + ", in the seat of nasb", "; cümle " + tr + " hâli olarak mahallen mansûb")
TITLES = [{"ar": "الرَّجُلُ فِي الْبِئْرِ", "en": "The Man in the Well", "tr": "Kuyudaki Adam"}, {"ar": "مَا وَرَاءَ الْمَثَلِ", "en": "What Stands Behind It", "tr": "Benzetmenin Ardı"}]
S1 = [
 SEN(1, "So I looked for a likeness of man, and his likeness is that of a man who fled from the fear of a raging elephant to a well.", "İnsan için bir benzetme aradım; onun hâli, kudurmuş bir filin korkusundan bir kuyuya kaçan adamın hâli gibidir.",
 [VERB("فَالْتَمَسْتُ", "iltamasa", "mtu", form="form-viii-verbs", pre=("fa",)), NOUN("لِلْإِنْسَانِ", "insan", "majr", pre=("li",), note=HG(hg("الْتَمَسْتُ", "I looked for", "«iltemestü»ye"))), NOUN("مَثَلًا", "mathal", "maful", p="،"),
  IDHA_F("فَإِذَا"), NOUN("مَثَلُهُ", "mathal", "mubt", enc="هُ", ref=MANN), NOUN("مَثَلُ", "mathal", "khabar", mudaf=True), NOUN("رَجُلٍ", "rajul", "mi"),
  VERB("نَجَا", "naja-escape", "ma", g=["naqis-verbs"], hid="هُوَ", ref=MAN, cl=NAAT_JARR), PREPT("مِنْ", "min", hg("نَجَا", "fled", "«necâ»ya")), NOUN("خَوْفِ", "khawf", "majr", by="مِنْ", mudaf=True), NOUN("فِيلٍ", "fil-elephant", "mi"), NOUN("هَائِجٍ", "haij", "naat", "jarr", of=("فِيلٍ", "an elephant", "fîlin")),
  PREPT("إِلَى", "ila", hg("نَجَا", "fled", "«necâ»ya")), NOUN("بِئْرٍ", "bir", "majr", by="إِلَى", p="،")]),
 SEN(2, "He let himself down into it and hung on two branches that were over its mouth,", "Kuyuya sarktı ve ağzının üstündeki iki dala tutundu;",
 [VERB("فَتَدَلَّى", "tadalla", "ma", g=["naqis-verbs"], form="form-v-verbs", hid="هُوَ", ref=MAN, pre=("fa",)), PRON_J("فِيهَا", "fi", "هَا", hg("تَدَلَّى", "let himself down", "«tedellâ»ya"), ref=WELL, p="،"),
  VERB("وَتَعَلَّقَ", "taallaqa-hang", "m", form="form-v-verbs", hid="هُوَ", ref=MAN, pre=("wa",)), BI("بِغُصْنَيْنِ", "ghusn", hg("تَعَلَّقَ", "hung", "«teallaka»ya"), sign="du"),
  KANA("كَانَا", "mA", cl=NAAT_JARR), ALA(KHM("خَبَرِ «كَانَ»", "predicate of «were»", "«kâne»nin haberine")), NOUN("سَمَائِهَا", "sama", "majr", by="عَلَى", enc="هَا", ref=WELL, p="،")]),
 SEN(3, "and his feet came down on something in the lining of the well.", "ayakları da kuyunun taş örgüsünde bir şeyin üzerine bastı.",
 [VERB("فَوَقَعَتْ", "waqaa", "mt", g=["mithal-verbs"], doer_after=True, pre=("fa",)), NOUN("رِجْلَاهُ", "rijl", "fail", sign="du", enc="هُ", ref=MAN), ALA(hg("وَقَعَتْ", "came down", "«vekaat»e")), NOUN("شَيْءٍ", "shay", "majr", by="عَلَى"),
  FI(KHM("نَعْتٍ لِـ«شَيْءٍ»", "adjective of «something»", "«şey'in»in na'tına")), NOUN("طَيِّ", "tayy-fold-tf", "majr", by="فِي", mudaf=True), NOUN("الْبِئْرِ", "bir", "mi", p=".")]),
 SEN(4, "And there were four snakes that had put their heads out of their holes!", "Bir de ne görsün: deliklerinden başlarını çıkarmış dört yılan!",
 [IDHA_F("فَإِذَا"), NOUN("حَيَّاتٌ", "hayya-snake", "mubt", sign="sfp", note=(" — وَخَبَرُهُ مَحْذُوفٌ تَقْدِيرُهُ: مَوْجُودَةٌ", "; its predicate is left out («were there»)", "; haberi mahzûftur («vardı»)")), NOUN("أَرْبَعٌ", "arba", "naat", "raf", of=("حَيَّاتٌ", "snakes", "hayyâtün")),
  QAD(), VERB("أَخْرَجْنَ", "akhraja", "mn", form="form-iv-verbs", cl=NAAT_RAF), NOUN("رُءُوسَهُنَّ", "ras", "maful", enc="هُنَّ", ref=SNAKES), PREPT("مِنْ", "min", hg("أَخْرَجْنَ", "had put out", "«ahracne»ye")), NOUN("أَحْجَارِهِنَّ", "hajar", "majr", by="مِنْ", enc="هِنَّ", ref=SNAKES, p="،")]),
 SEN(5, "Then he looked, and at the bottom of the well was a dragon with its mouth open, waiting for him to fall and be taken.", "Sonra baktı: kuyunun dibinde ağzını açmış, düşsün de kapsın diye onu bekleyen bir ejderha!",
 [THUMMA(), VERB("نَظَرَ", "nazara", "m", hid="هُوَ", ref=MAN), IDHA_F("فَإِذَا"), FI(FIRST), NOUN("قَاعِ", "qa-bottom", "majr", by="فِي", mudaf=True), NOUN("الْبِئْرِ", "bir", "mi"), NOUN("تِنِّينٌ", "tinnin", "mubtm"),
  NOUN("فَاتِحٌ", "fatih", "naat", "raf", of=("تِنِّينٌ", "a dragon", "tinnînün")), NOUN("فَاهُ", "fam", "maful", sign="5", enc="هُ", ref=DRAGON, note=(" — لِاسْمِ الْفَاعِلِ «فَاتِحٌ»", " — of the participle «opening»", " — ism-i fâil «fâtihun»un")),
  NOUN("مُنْتَظِرٌ", "muntazir", "naat", "raf", of=("تِنِّينٌ", "a dragon", "tinnînün")), PRON_J("لَهُ", "li", "هُ", hg("مُنْتَظِرٌ", "waiting", "«muntazırun»a"), ref=MAN),
  VERB("لِيَقَعَ", "waqaa", "uslam", g=["mithal-verbs"], hid="هُوَ", ref=MAN, pre=("li",)), VERB("فَيَأْخُذَهُ", "akhadha", "usatf", g=["mahmuz-verbs"], hid="هُوَ", ref=DRAGON, enc="هُ", encref=MAN, pre=("fa",), p="؛")]),
 SEN(6, "He raised his eyes to the two branches, and at the root of them were two rats, a black and a white,", "Gözünü iki dala kaldırdı: köklerinde biri siyah biri beyaz iki sıçan;",
 [VERB("فَرَفَعَ", "rafaa", "m", hid="هُوَ", ref=MAN, pre=("fa",)), NOUN("بَصَرَهُ", "basar", "maful", enc="هُ", ref=MAN), PREPT("إِلَى", "ila", hg("رَفَعَ", "raised", "«refea»ya")), NOUN("الْغُصْنَيْنِ", "ghusn", "majr", by="إِلَى", sign="du"),
  IDHA_F("فَإِذَا"), FI(FIRST), NOUN("أَصْلِهِمَا", "asl", "majr", by="فِي", enc="هِمَا", ref=TWIGS), NOUN("جُرَذَانِ", "juradh", "mubtm", sign="du"), NOUN("أَسْوَدُ", "aswad", "badal", "raf", of=("جُرَذَانِ", "two rats", "cürezâni"), dipt="wasf"),
  NOUN("وَأَبْيَضُ", "abyad", "atf", "raf", of=("أَسْوَدُ", "a black", "esvedü"), dipt="wasf", pre=("wa",), p="،")]),
 SEN(7, "gnawing at the two branches, busy, never slackening.", "hiç durmadan, gevşemeden iki dalı kemiriyorlar.",
 [HUMA_W("وَهُمَا", RATS, HAL_WAW), VERB("يَقْرِضَانِ", "qarada", "u5A", g=["afal-khamsa"], cl=KH_MUB_CL), NOUN("الْغُصْنَيْنِ", "ghusn", "maful", sign="du"), NOUN("دَائِبَيْنِ", "daib", "hal", sign="du"),
  LA_NAFIYA(), VERB("يَفْتُرَانِ", "fatara-pause", "u5A", g=["afal-khamsa"], cl=HAL_CL("فَاعِلِ «يَقْرِضَانِ»", "the doer of «gnaw»", "«yekridâni»nin fâilinin"), p="،")]),
 SEN(8, "While he was looking to his case and caring for himself, he saw near him a hive with bees' honey in it;", "O, işine bakıp canının derdine düşmüşken, yakınında içinde arı balı olan bir kovan gördü;",
 [BAYNAMA("فَبَيْنَمَا"), HUWA("هُوَ", ref=MAN), FI(KHM("خَبَرِ «هُوَ»", "predicate of «he»", "«hüve»nin haberine")), NOUN("النَّظَرِ", "nazar", "majr", by="فِي"), NOUN("لِأَمْرِهِ", "amr", "majr", pre=("li",), enc="هِ", ref=MAN, note=HG(hg("النَّظَرِ", "looking", "«en-nazar»a"))),
  NOUN("وَالِاهْتِمَامِ", "ihtimam", "atf", "jarr", of=("النَّظَرِ", "looking", "en-nazar"), pre=("wa",)), NOUN("لِنَفْسِهِ", "nafs", "majr", pre=("li",), enc="هِ", ref=MAN, note=HG(hg("الِاهْتِمَامِ", "caring", "«el-ihtimâm»a")), p="،"),
  IDHA_F("إِذَا", pre=()), VERB("أَبْصَرَ", "absara", "m", form="form-iv-verbs", hid="هُوَ", ref=MAN, cl=(" — وَالْجُمْلَةُ جَوَابُ «بَيْنَمَا»", "; the clause answers «while»", "; cümle «beynemâ»nın cevabıdır")),
  NOUN("قَرِيبًا", "qarib", "zarf", note=(" — نَائِبٌ عَنْ ظَرْفِ الْمَكَانِ، مُتَعَلِّقٌ بِـ«أَبْصَرَ»", " — standing for the adverb of place; it hangs on «saw»", " — mekân zarfının nâibi; «ebsara»ya müteallik")), PRON_J("مِنْهُ", "min", "هُ", hg("قَرِيبًا", "near", "«karîben»e"), ref=MAN), NOUN("كُوَارَةً", "kuwara", "maful"),
  PRON_J("فِيهَا", "fi", "هَا", FIRST, ref=("الْكُوَارَةِ", "the hive", "kovan")), NOUN("عَسَلُ", "asal", "mubtm", mudaf=True, note=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ نَعْتٌ لِـ«كُوَارَةً»", "; the sentence is an adjective of «a hive», in the seat of nasb", "; cümle «küvâraten»in na'tı olarak mahallen mansûb")), NOUN("نَحْلٍ", "nahl-bees", "mi", p="؛")]),
 SEN(9, "he tasted the honey, and its sweetness held him and its pleasure drew him away from thinking of any of his case and from seeking a way out for himself.", "balı tattı; tatlılığı onu oyaladı, lezzeti onu kendi hâlini düşünmekten ve canına kurtuluş aramaktan alıkoydu.",
 [VERB("فَذَاقَ", "dhaqa", "m", g=["hollow-verbs"], hid="هُوَ", ref=MAN, pre=("fa",)), NOUN("الْعَسَلَ", "asal", "maful", p="،"),
  VERB("فَشَغَلَتْهُ", "shaghala", "mt", enc="هُ", encref=MAN, doer_after=True, pre=("fa",)), NOUN("حَلَاوَتُهُ", "halawa", "fail", enc="هُ", ref=HONEY),
  VERB("وَأَلْهَتْهُ", "alha", "mtd", g=["naqis-verbs"], form="form-iv-verbs", enc="هُ", encref=MAN, doer_after=True, pre=("wa",)), NOUN("لَذَّتُهُ", "ladhdha", "fail", enc="هُ", ref=HONEY),
  PREPT("عَنِ", "an", hg("أَلْهَتْهُ", "drew him away", "«elhethü»ye"), role=("، وَحُرِّكَ بِالْكَسْرِ لِالْتِقَاءِ السَّاكِنَيْنِ", ", its nūn moved by a kasra because two quiescents meet", "; iki sâkin karşılaştığı için nûnu kesre aldı")),
  NOUN("الْفِكْرَةِ", "fikra", "majr", by="عَنْ"), FI(hg("الْفِكْرَةِ", "thinking", "«el-fikra»ya")), NOUN("شَيْءٍ", "shay", "majr", by="فِي"), PREPT("مِنْ", "min", KHM("نَعْتٍ لِـ«شَيْءٍ»", "adjective of «any»", "«şey'in»in na'tına")), NOUN("أَمْرِهِ", "amr", "majr", by="مِنْ", enc="هِ", ref=MAN, p="،"),
  PART("وَأَنْ", "an-masdariyya", "حَرْفٌ مَصْدَرِيٌّ وَنَصْبٍ مَبْنِيٌّ عَلَى السُّكُونِ — وَالْمَصْدَرُ الْمُؤَوَّلُ مَعْطُوفٌ عَلَى «الْفِكْرَةِ» فِي مَحَلِّ جَرٍّ.", "أَنْ, which puts the verb in nasb and turns it into a maṣdar — the maṣdar is conjoined to «thinking», in the seat of jarr.", "«En», fiili nasb edip masdara çevirir — masdar «el-fikra»ya ma'tûf, mahallen mecrûr.", ["an-masdariyya", "atf-nasaq"], pre=("wa",)),
  VERB("يَلْتَمِسَ", "iltamasa", "us", form="form-viii-verbs", hid="هُوَ", ref=MAN), NOUN("الْخَلَاصَ", "khalas", "maful"), NOUN("لِنَفْسِهِ", "nafs", "majr", pre=("li",), enc="هِ", ref=MAN, note=HG(hg("يَلْتَمِسَ", "seeking", "«yeltemise»ye")), p="؛")]),
 SEN(10, "He did not remember that his feet were on four snakes and that he did not know when he would fall on them;", "Ayaklarının dört yılanın üzerinde olduğunu, ne zaman üzerlerine düşeceğini bilmediğini hatırlamadı;",
 [LAM_J(pre=("wa",)), VERB("يَذْكُرْ", "dhakara", "uj", hid="هُوَ", ref=MAN), INNA_P("أَنَّ", "anna", cl=(" — وَالْمَصْدَرُ الْمُؤَوَّلُ مَفْعُولُ «يَذْكُرْ»", "; the maṣdar it makes is the object of «remember»", "; yaptığı masdar «yezkür»ün mef'ûlüdür")), NOUN("رِجْلَيْهِ", "rijl", "isminna-anna", sign="du", enc="هِ", ref=MAN),
  ALA(KHM("خَبَرِ «أَنَّ»", "predicate of أَنَّ", "«enne»nin haberine")), NOUN("حَيَّاتٍ", "hayya-snake", "majr", by="عَلَى"), NOUN("أَرْبَعٍ", "arba", "naat", "jarr", of=("حَيَّاتٍ", "snakes", "hayyâtin")),
  LA_NAFIYA(), VERB("يَدْرِي", "dara", "uy", g=["naqis-verbs"], hid="هُوَ", ref=MAN, cl=HAL_CL("هَاءِ «رِجْلَيْهِ»", "«his»", "«ricleyhi»deki zamirin")),
  PART("مَتَى", "mata-istifham", "اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ ظَرْفُ زَمَانٍ مُتَعَلِّقٌ بِـ«يَقَعُ» — وَالْجُمْلَةُ بَعْدَهُ سَدَّتْ مَسَدَّ مَفْعُولَيْ «يَدْرِي».", "«when», a question word, built, in the seat of nasb as an adverb of time; it hangs on «fall»; the clause after it stands for the two objects of «know».", "«ne zaman», soru ismi, mebnî, zaman zarfı olarak mahallen mansûb; «yekau»ya müteallik; sonrasındaki cümle «yedrî»nin iki mef'ûlünün yerini tutar.", ["al-istifham", "maful-fih"], pos="pron"),
  VERB("يَقَعُ", "waqaa", "u", g=["mithal-verbs"], hid="هُوَ", ref=MAN), PRON_J("عَلَيْهِنَّ", "ala", "هِنَّ", hg("يَقَعُ", "fall", "«yekau»ya"), ref=SNAKES, p="؛")]),
 SEN(11, "nor did he remember that the two rats were busy cutting the two branches, and that once these were cut he would fall on the dragon.", "iki sıçanın iki dalı kesmekte olduğunu, dallar kopunca ejderhanın üzerine düşeceğini de hatırlamadı.",
 [LAM_J(pre=("wa",)), VERB("يَذْكُرْ", "dhakara", "uj", hid="هُوَ", ref=MAN), INNA_P("أَنَّ", "anna", cl=(" — وَالْمَصْدَرُ الْمُؤَوَّلُ مَفْعُولُ «يَذْكُرْ»", "; the maṣdar it makes is the object of «remember»", "; yaptığı masdar «yezkür»ün mef'ûlüdür")), NOUN("الْجُرَذَيْنِ", "juradh", "isminna-anna", sign="du"), NOUN("دَائِبَانِ", "daib", "khinna-anna", sign="du"),
  FI(hg("دَائِبَانِ", "busy", "«dâibâni»ye")), NOUN("قَطْعِ", "qat", "majr", by="فِي", mudaf=True), NOUN("الْغُصْنَيْنِ", "ghusn", "mi", sign="du", p="؛"),
  MATA_SH("وَمَتَى", pre=("wa",)), VERB("انْقَطَعَا", "inqataa", "msA", form="form-vii-verbs"), VERB("وَقَعَ", "waqaa", "mj", g=["mithal-verbs"], hid="هُوَ", ref=MAN), ALA(hg("وَقَعَ", "fall", "«vekaa»ya")), NOUN("التِّنِّينِ", "tinnin", "majr", by="عَلَى", p=".")]),
 SEN(12, "So he went on, amused, heedless, taken up with that sweetness, until he fell into the dragon's mouth and perished.", "Böylece o tatlılıkla oyalanıp gaflet içinde meşgul olmaya devam etti; sonunda ejderhanın ağzına düşüp helâk oldu.",
 [LAM_J(pre=("fa",)), tok("يَزَلْ", "zala-ant", "verb", ["kana-wa-akhawatuha", "hollow-verbs", "lam-jazim"], "فِعْلٌ مُضَارِعٌ نَاقِصٌ مِنْ أَخَوَاتِ «كَانَ» مَجْزُومٌ بِـ«لَمْ» وَعَلَامَةُ جَزْمِهِ السُّكُونُ، وَاسْمُهُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى الرَّجُلِ.",
   "An incomplete present verb, a sister of كَانَ, in jazm after لَمْ by the sukūn; with the negation it means «went on»; its noun is the hidden «he» (the man).", "«Kâne»nin kardeşlerinden nâkıs muzâri, «lem» ile meczûm, sükûn ile; nefiyle «devam etti» demektir; ismi gizli «hüve» (adam)."),
  KH_YZL("لَاهِيًا", "lahi-amused"), KH_YZL("غَافِلًا", "ghafil", 2), KH_YZL("مَشْغُولًا", "mashghul", 3),
  PART("بِتِلْكَ", "tilka", "تِلْكَ اسْمُ إِشَارَةٍ مَبْنِيٌّ فِي مَحَلِّ جَرٍّ بِالْبَاءِ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«مَشْغُولًا».", "«with that» — a demonstrative in the seat of jarr after the ba; the phrase hangs on «taken up».", "«o ... ile» — bâ ile mahallen mecrûr işaret ismi; câr-mecrûr «meşgūlen»e müteallik.", ["asma-al-ishara-wa-sighuha", "huruf-jarr"], pre=("bi",), pos="pron"),
  NOUN("الْحَلَاوَةِ", "halawa", "badal", "jarr", of=("تِلْكَ", "that", "tilke")),
  PART("حَتَّى", "hatta", "حَرْفُ ابْتِدَاءٍ وَغَايَةٍ مَبْنِيٌّ عَلَى السُّكُونِ، وَالْجُمْلَةُ بَعْدَهُ مُسْتَأْنَفَةٌ (وَقِيلَ: حَرْفُ جَرٍّ بِـ«أَنْ» مُضْمَرَةً).", "«until» — a particle that opens a sentence and gives the end point (some call it a jarr letter with a hidden أَنْ).", "«sonunda» — ibtidâ ve gâye harfi; sonrasındaki cümle müste'nefedir (gizli «en» ile cer harfi olduğu da söylenmiştir).", ["ila-hatta-fi-wal-ba-fil-kafiya"]),
  VERB("سَقَطَ", "saqata", "m", hid="هُوَ", ref=MAN), FI(hg("سَقَطَ", "fell", "«sekata»ya")), NOUN("فَمِ", "fam", "majr", by="فِي", mudaf=True), NOUN("التِّنِّينِ", "tinnin", "mi"), VERB("فَهَلَكَ", "halaka", "m", hid="هُوَ", ref=MAN, pre=("fa",), p=".")]),
]
S2 = [
 SEN(1, "To the well I likened this world, full of harms and evils, of dangers and ailments.", "Kuyuya, âfetlerle ve kötülüklerle, korkularla ve illetlerle dolu olan dünyayı benzettim.",
 [SHABBAHTU("فَشَبَّهْتُ", ("fa",)), BI("بِالْبِئْرِ", "bir", SHB), NOUN("الدُّنْيَا", "dunya", "maful", sign="maq"), NOUN("الْمَمْلُوءَةَ", "mamlu", "naat", "nasb", of=("الدُّنْيَا", "this world", "ed-dünyâ")), NOUN("آفَاتٍ", "aafa", "tamyiz", sign="sfp"),
  NOUN("وَشُرُورًا", "sharr", "atf", "nasb", of=("آفَاتٍ", "harms", "âfâtin"), pre=("wa",), p="،"), NOUN("وَمَخَافَاتٍ", "makhafa", "atf", "nasb", of=("آفَاتٍ", "harms", "âfâtin"), sign="sfp", pre=("wa",)), NOUN("وَعَاهَاتٍ", "aaha", "atf", "nasb", of=("آفَاتٍ", "harms", "âfâtin"), sign="sfp", pre=("wa",), p="؛")]),
 SEN(2, "To the four snakes I likened the four humours that are in the body;", "Dört yılana, bedendeki dört hıltı benzettim;",
 [SHABBAHTU(), BI("بِالْحَيَّاتِ", "hayya-snake", SHB), NOUN("الْأَرْبَعِ", "arba", "naat", "jarr", of=("الْحَيَّاتِ", "the snakes", "el-hayyât")), NOUN("الْأَخْلَاطَ", "khilt", "maful"), NOUN("الْأَرْبَعَةَ", "arba", "naat", "nasb", of=("الْأَخْلَاطَ", "the humours", "el-ahlât")),
  ALLADHI("الَّتِي", "allati", "nasb", ("الْأَخْلَاطَ", "the humours", "el-ahlât")), FI(KHM("صِلَةٍ", "clause that completes «which»", "sılaya")), NOUN("الْبَدَنِ", "badan", "majr", by="فِي", p=":")]),
 SEN(3, "for whenever they are stirred up, or one of them, they are like the venom of vipers and deadly poison.", "çünkü bunlar yahut içlerinden biri ne zaman kabarsa, engereklerin zehri ve öldürücü ağu gibi olur.",
 [INNA_P("فَإِنَّهَا", "inna", enc="هَا", ref=HUM, pre=("fa-taleel",)), MATA_SH(), VERB("هَاجَتْ", "haja-surge", "mst", g=["hollow-verbs"], hid="هِيَ", ref=HUM),
  PART("أَوْ", "aw", "حَرْفُ عَطْفٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "أَوْ «or», a conjunction.", "«Ev» — «veya», atıf harfi.", ["atf-nasaq"]), NOUN("أَحَدُهَا", "ahad", "atf", "raf", of=("الضَّمِيرِ الْمُسْتَتِرِ فِي «هَاجَتْ»", "the hidden doer of «are stirred up»", "«hâcet»teki gizli zamir"), enc="هَا", ref=HUM),
  KANA("كَانَتْ", "mjt", ism=("هِيَ", HUM), cl=(" — وَجُمْلَةُ الشَّرْطِ وَجَوَابِهِ فِي مَحَلِّ رَفْعٍ خَبَرُ «إِنَّ»", "; the condition with its answer is the predicate of إِنَّ", "; şart ile cevabı inne'nin haberidir")), KAF_N("كَحُمَةِ", "huma-venom", KHM("خَبَرِ «كَانَ»", "predicate of «are»", "«kâne»nin haberine"), mudaf=True), NOUN("الْأَفَاعِي", "afa-viper", "mi", sign="manq"),
  NOUN("وَالسُّمِّ", "summ-poison", "atf", "jarr", of=("حُمَةِ", "the venom", "humetin"), pre=("wa",)), NOUN("الْمُمِيتِ", "mumit-deadly", "naat", "jarr", of=("السُّمِّ", "poison", "es-süm"), p="؛")]),
 SEN(4, "To the two rats, the black and the white, I likened night and day, which are ever busy wearing out our term;", "Siyah ve beyaz iki sıçana, eceli tüketmekte durmadan çalışan gece ile gündüzü benzettim;",
 [SHABBAHTU(), BI("بِالْجُرَذَيْنِ", "juradh", SHB, sign="du"), NOUN("الْأَسْوَدِ", "aswad", "badal", "jarr", of=("الْجُرَذَيْنِ", "the two rats", "el-cürezeyn")), NOUN("وَالْأَبْيَضِ", "abyad", "atf", "jarr", of=("الْأَسْوَدِ", "the black", "el-esved"), pre=("wa",)),
  NOUN("اللَّيْلَ", "layl", "maful"), NOUN("وَالنَّهَارَ", "nahar", "atf", "nasb", of=("اللَّيْلَ", "night", "el-leyl"), pre=("wa",)), ALLADHI("اللَّذَيْنِ", "alladhani", "nasb", ("اللَّيْلَ وَالنَّهَارَ", "night and day", "el-leyl ve'n-nehâr"), sign=("لِلْمُثَنَّى، جَاءَ بِالْيَاءِ عَلَى صُورَةِ الْمُثَنَّى الْمَنْصُوبِ", "for two, written with the ya as a dual in nasb is", "tesniye için, mansûb tesniye gibi yâ ile")),
  ANTA("هُمَا", "huma", ("اللَّيْلِ وَالنَّهَارِ", "night and day", "gece ile gündüz")), NOUN("دَائِبَانِ", "daib", "khabar", sign="du", note=SILA_JUMLA), FI(hg("دَائِبَانِ", "busy", "«dâibâni»ye")), NOUN("إِفْنَاءِ", "ifna", "majr", by="فِي", mudaf=True), NOUN("الْأَجَلِ", "ajal", "mi", p="؛")]),
 SEN(5, "to the dragon I likened the end from which there is no escape;", "ejderhaya, kaçışı olmayan âkıbeti benzettim;",
 [SHABBAHTU(), BI("بِالتِّنِّينِ", "tinnin", SHB), NOUN("الْمَصِيرَ", "masir-fate", "maful"), ALLADHI("الَّذِي", "alladhi", "nasb", ("الْمَصِيرَ", "the end", "el-masîr")), LA_JINS(), ISM_LA("بُدَّ", "budd"),
  PRON_J("مِنْهُ", "min", "هُ", ("بِمَحْذُوفٍ خَبَرِ «لَا»، وَالْجُمْلَةُ صِلَةُ الْمَوْصُولِ", "the omitted predicate of لَا; the clause completes the relative", "«lâ»nın mahzûf haberine (cümle sıladır)"), ref=("الْمَصِيرِ", "the end", "âkıbet"), p="؛")]),
 SEN(6, "and to the honey I likened this little sweetness that man gets,", "bala da insanın eline geçen şu azıcık tatlılığı benzettim:",
 [SHABBAHTU(), BI("بِالْعَسَلِ", "asal", SHB), HADHIHI("فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ", "in the seat of nasb, the object", "mahallen mansûb mef'ûlün bih", g=["maful-bihi"]), NOUN("الْحَلَاوَةَ", "halawa", "badal", "nasb", of=("هَذِهِ", "this", "hâzihî")), NOUN("الْقَلِيلَةَ", "qalil", "naat", "nasb", of=("الْحَلَاوَةَ", "sweetness", "el-halâvete")),
  ALLADHI("الَّتِي", "allati", "nasb", ("الْحَلَاوَةَ", "the sweetness", "el-halâvete")), VERB("يَنَالُ", "nala", "u", g=["hollow-verbs"], doer_after=True, cl=SILA_JUMLA), PRON_J("مِنْهَا", "min", "هَا", hg("يَنَالُ", "gets", "«yenâlü»ye"), ref=("الْحَلَاوَةِ", "the sweetness", "tatlılık")), NOUN("الْإِنْسَانُ", "insan", "fail")]),
 SEN(7, "so that he eats and hears and smells and touches, and is busy with other than himself, and is amused away from his own case, and turns from the road he meant to take.", "onunla tadar, işitir, koklar, dokunur; kendinden gafil olur, işini unutup oyalanır ve gideceği yoldan yüz çevirir.",
 [VERB("فَيَطْعَمُ", "taima", "u", hid="هُوَ", ref=MANN, pre=("fa",)), VERB("وَيَسْمَعُ", "samia", "u", hid="هُوَ", ref=MANN, pre=("wa",)), VERB("وَيَشَمُّ", "shamma", "u", g=["doubled-verbs"], hid="هُوَ", ref=MANN, pre=("wa",)), VERB("وَيَلْمِسُ", "lamasa", "u", hid="هُوَ", ref=MANN, pre=("wa",), p="،"),
  VERB("وَيَتَشَاغَلُ", "tashaghala", "u", form="form-vi-verbs", hid="هُوَ", ref=MANN, pre=("wa",)), AN(hg("يَتَشَاغَلُ", "is busy", "«yeteşâgalü»ye")), NOUN("نَفْسِهِ", "nafs", "majr", by="عَنْ", enc="هِ", ref=MANN, p="،"),
  VERB("وَيَلْهُو", "laha-amuse", "uw", g=["naqis-verbs"], hid="هُوَ", ref=MANN, pre=("wa",)), AN(hg("يَلْهُو", "is amused away", "«yelhû»ya")), NOUN("شَأْنِهِ", "shan", "majr", by="عَنْ", enc="هِ", ref=MANN, p="،"),
  VERB("وَيَصُدُّ", "sadda", "u", g=["doubled-verbs"], hid="هُوَ", ref=MANN, pre=("wa",)), AN(hg("يَصُدُّ", "turns away", "«yesuddü»ye")), NOUN("سَبِيلِ", "sabil", "majr", by="عَنْ", mudaf=True), NOUN("قَصْدِهِ", "qasd", "mi", enc="هِ", ref=MANN, p=".")]),
]
NEW = {
 "tadalla": NV("تَدَلَّى", "د ل و", "V", "to let oneself down, to hang down", "sarkmak, kendini aşağı bırakmak", level=5),
 "qa-bottom": NN("قَاع", "ق و ع", "the bottom (of a well, a sea)", "dip (kuyunun, denizin dibi)", level=4),
 "tinnin": NN("تِنِّين", "ت ن ن", "a dragon, a great serpent", "ejderha, büyük yılan", level=4),
 "muntazir": NN("مُنْتَظِر", "ن ظ ر", "waiting for (ism fāʿil of اِنْتَظَرَ)", "bekleyen (اِنْتَظَرَ'nin ism-i fâili)", level=3),
 "juradh": NN("جُرَذ", "ج ر ذ", "a rat, a big field mouse", "iri fare, sıçan", level=5),
 "qarada": NV("قَرَضَ", "ق ر ض", "I", "to gnaw, to cut with the teeth", "kemirmek, dişiyle kesmek", level=5),
 "daib": NN("دَائِب", "د أ ب", "going on at a thing without rest", "durmadan çalışan, ara vermeyen", level=5),
 "kuwara": NN("كُوَارَة", "ك و ر", "a hive of twigs or clay for bees", "arı kovanı (dal veya çamurdan)", level=6),
 "nahl-bees": NN("نَحْل", "ن ح ل", "bees", "arılar", level=3),
 "fikra": NN("فِكْرَة", "ف ك ر", "thinking, a thought", "düşünme, düşünce", level=3),
 "lahi-amused": NN("لَاهٍ", "ل ه و", "amused, taken up with play (ism fāʿil of لَهَا)", "oyalanan, eğlenceye dalmış (لَهَا'nın ism-i fâili)", level=5),
 "aaha": NN("عَاهَة", "ع و ه", "an ailment, a blight (pl. عَاهَات)", "illet, âfet (ç. عَاهَات)", level=5),
 "khilt": NN("خِلْط", "خ ل ط", "a humour of the body: blood, phlegm, yellow bile, black bile (pl. أَخْلَاط)", "hılt: kan, balgam, safra, sevda (ç. أَخْلَاط)", level=6),
 "huma-venom": NN("حُمَة", "ح م و", "the venom of a scorpion or snake", "akrep veya yılan zehri", level=6),
 "afa-viper": NN("أَفْعَى", "ف ع و", "a viper (pl. أَفَاعٍ)", "engerek (ç. أَفَاعٍ)", level=4),
 "summ-poison": NN("سُمّ", "س م م", "poison (also سَمّ, سِمّ)", "zehir (سَمّ, سِمّ da denir)", level=3),
 "mumit-deadly": NN("مُمِيت", "م و ت", "deadly", "öldürücü", level=4),
 "ifna": NN("إِفْنَاء", "ف ن ي", "using up, bringing to an end (maṣdar of أَفْنَى)", "tüketme, yok etme (أَفْنَى masdarı)", level=5),
 "taima": NV("طَعِمَ", "ط ع م", "I", "to eat, to taste", "yemek, tatmak", level=3),
 "tashaghala": NV("تَشَاغَلَ", "ش غ ل", "VI", "to busy oneself; with عَنْ: with something else than", "meşgul olmak; عَنْ ile: ... bırakıp başka şeyle uğraşmak", level=5),
 "laha-amuse": NV("لَهَا", "ل ه و", "I", "to be amused; with عَنْ: to be drawn away from", "oyalanmak, eğlenmek; عَنْ ile: ... unutmak", level=5),
}
V_NEW = {
 "tadalla": LIKE("tawalla", [("و(?=[َّ]*ل[َُِّْ]*)", "د")], masdar="تَدَلٍّ (التَّدَلِّي)", ismFail="مُتَدَلٍّ (الْمُتَدَلِّي)", ismMaful=None, majhulMazi=None, majhulMudari=None, note="نَاقِصٌ مِنْ بَابِ التَّفَعُّلِ، لَازِمٌ: تَدَلَّى فِي الْبِئْرِ: نَزَلَ مُتَعَلِّقًا."),
 "qarada": LIKE("daraba", [("ض", "ق"), ("ب", "ض")], masdar="قَرْض", ismFail="قَارِض", ismMaful="مَقْرُوض", note="قَرَضَ الْفَأْرُ الثَّوْبَ يَقْرِضُهُ: قَطَعَهُ بِأَسْنَانِهِ."),
 "taima": LIKE("fahima", [("ف", "ط"), ("ه", "ع")], masdar="طُعْم", ismFail="طَاعِم", ismMaful="مَطْعُوم", note="مِنْ بَابِ سَمِعَ: طَعِمَ الشَّيْءَ يَطْعَمُهُ: أَكَلَهُ أَوْ ذَاقَهُ."),
 "tashaghala": LIKE("tabaaada", [("ب", "ش"), ("ع", "غ"), ("د", "ل")], masdar="تَشَاغُل", ismFail="مُتَشَاغِل", ismMaful=None, majhulMazi=None, majhulMudari=None, note="تَشَاغَلَ عَنِ الشَّيْءِ: اِشْتَغَلَ بِغَيْرِهِ."),
 "laha-amuse": LIKE("naja-escape", [("ن(?=[َْ]*ج)", "ل"), ("ج", "ه")], masdar="لَهْو", ismFail="لَاهٍ (اللَّاهِي)", ismMaful=None, note="نَاقِصٌ وَاوِيٌّ مِنْ بَابِ نَصَرَ: لَهَا بِالشَّيْءِ يَلْهُو: لَعِبَ بِهِ، وَلَهَا عَنْهُ: غَفَلَ."),
}
GLOSS_HERE = {"hajar": ("a stone (pl. أَحْجَار); here, as printed, where the holes of the snakes are meant", "taş (ç. أَحْجَار); burada, basıldığı gibi, yılanların delikleri kastedilir"), "tayy-fold-tf": ("the lining of a well with stones", "kuyunun taş örgüsü"),
              "sama": ("sky; what is above a thing", "gök; bir şeyin üstü"), "amr": ("affair, case", "iş, hâl"), "dhakara": ("to remember", "hatırlamak"), "makhafa": ("a fear, a thing to be feared", "korku, korkulacak şey"), "khawf": ("fear", "korku")}
CHAPS = [S1, S2]
MANIFEST = manifest376(SLUG, 4, TITLES[0],
    {"ar": "مَثَلٌ وَشَرْحُهُ مِنْ صَاحِبِهِ", "en": "A likeness, unfolded by its own author", "tr": "Bir benzetme ve müellifinin açıklaması"},
    "kalila", ("ص ٨٩–٩٠، بَابُ بَرْزَوَيْهِ (صَفْحَتَا الشَّامِلَةِ ٨١–٨٢)", "pp. 89–90, the bāb of Barzawayh the physician (Shamela pp. 81–82)", "s. 89–90, hekim Berzeveyh bâbı (Şâmile s. 81–82)"),
    ("مِنْ «فَالْتَمَسْتُ لِلْإِنْسَانِ مَثَلًا» إِلَى «عَنْ سَبِيلِ قَصْدِهِ»، لَمْ يُحْذَفْ مِنْهُ شَيْءٌ", "one unbroken passage, from «فالتمست للإنسان مثلاً» to «عن سبيل قصده», nothing left out; the division into two chapters is ours", "«فالتمست للإنسان مثلاً»den «عن سبيل قصده»ye kesintisiz tek bir pasaj; hiçbir şey çıkarılmadı, iki bölüme ayırma bizimdir"),
    hoca=[("«أَحْجَارِهِنَّ» stands as printed; the snakes' holes are أَجْحَار (pl. of جُحْر) or جِحَرَة, and the print's word looks like a slip of the dots. It is not corrected, because no second witness was at hand", "«أَحْجَارِهِنَّ» baskıdaki gibi bırakıldı; yılan delikleri أَجْحَار (جُحْر'un çoğulu) veya جِحَرَة'dir, baskıdaki kelime bir nokta hatasına benziyor. İkinci bir şahit elde olmadığından düzeltilmedi"),
          ("«فبينما هو … إذا أبصر» stands as printed; grammarians prefer إِذْ, or nothing, in the answer of بَيْنَمَا", "«فبينما هو … إذا أبصر» baskıdaki gibidir; nahivciler بَيْنَمَا'nın cevabında إِذْ'i veya hiçbirini tercih eder"),
          ("«هاجت أو أحدها»: the noun is joined to a hidden pronoun with no word between; the grammarians of Baṣra dislike it", "«هاجت أو أحدها»: isim, araya bir kelime girmeden gizli zamire atfedilmiştir; Basralılar bunu hoş görmez"),
          ("«كوارة» vowelled كُوَارَة; كُوَّارَة and كِوَارَة are also given", "«كوارة» كُوَارَة harekelendi; كُوَّارَة ve كِوَارَة de nakledilir"),
          ("the tale of the man in the well is older than the book and is told in several nations; here it is given in the words of Ibn al-Muqaffaʿ alone", "kuyudaki adam temsili kitaptan eskidir ve birçok millette anlatılır; burada yalnız İbnü'l-Mukaffa'nın sözleriyle verilmiştir")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE, V_NEW=V_NEW)
