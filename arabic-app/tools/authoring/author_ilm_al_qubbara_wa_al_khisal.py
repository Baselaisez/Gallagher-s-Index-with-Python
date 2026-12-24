"""Author content/samples/ilm-al-qubbara-wa-al-khisal — the lark and her three sayings (night of v380).

RECEIVED TEXT, VERBATIM: al-Damīrī, Ḥayāt al-ḥayawān al-kubrā (Shamela 10664), 2:327 (Shamela p. 843): research/sources/ilm-al-qubbara-wa-al-khisal-src.txt.
Run: python3 tools/authoring/author_ilm_al_qubbara_wa_al_khisal.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from ilm380_common import *

SLUG = "ilm-al-qubbara-wa-al-khisal"
BD = ("الْقُبَّرَةِ", "the lark", "tarla kuşu"); MN = ("الرَّجُلِ", "the man", "adam"); TELL = ("الرَّاوِي", "the teller", "anlatan")
KH = ("الْوَاحِدَةِ", "the first saying", "ilk öğüt"); BONES = ("الْعِظَامِ وَالرِّيشِ وَاللَّحْمِ", "the bones, feathers and flesh", "kemik, tüy ve et"); WHAT = ("«مَا»", "«what»", "«mâ»")
TITLES = [{"ar": "الْقُبَّرَةُ وَالْخِصَالُ الثَّلَاثُ", "en": "The Lark and the Three Sayings", "tr": "Tarla Kuşu ve Üç Öğüt"}]

def FATAKA(p):
    """عَلَى مَا فَاتَكَ"""
    return [PREPT("عَلَى", "ala", hg("تَأْسَفَنَّ", "grieve", "«te'sefenne»ye")), MA_L("فِي مَحَلِّ جَرٍّ بِـ«عَلَى»", "«alâ» ile mahallen mecrûr", "in the seat of jarr after عَلَى"),
            VERB("فَاتَكَ", "fata", "m", g=["hollow-verbs"], enc="كَ", encref=MN, hid="هُوَ", ref=WHAT, cl=SILA_, p=p)]
def LA_YAKUN(p):
    """لَا تُصَدِّقَنَّ بِمَا لَا يَكُونُ"""
    return [LA_NAHIYA(), NAHY_N("تُصَدِّقَنَّ", "saddaqa", MN, form="form-ii-verbs", cl=MAQUL),
            PART("بِمَا", "bi", "الْبَاءُ حَرْفُ جَرٍّ، وَمَا اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«تُصَدِّقَنَّ».", "The ba is a jarr letter; «what», a relative, built, in the seat of jarr; the phrase hangs on «believe».",
                 "Bâ cer harfi; «mâ» ism-i mevsûl, mebnî, mahallen mecrûr; câr-mecrûr «tusaddikanne»ye müteallik.", ["huruf-jarr", "ism-mawsul"], pre=("bi",), s="ma-mawsula", spos="pron"),
            LA_NAFIYA(), VERB("يَكُونُ", "kana", "u", g=["hollow-verbs"], hid="هُوَ", ref=WHAT, note=("، وَ«يَكُونُ» هُنَا تَامَّةٌ بِمَعْنَى «يَقَعُ»", " — «to be» is complete here: «to happen»", " — burada tam fiildir: «vuku bulmak»"), cl=SILA_, p=p)]
def DURRA(case, p):
    """دُرَّةٌ وَزْنُهَا عِشْرُونَ مِثْقَالًا — the sentence describes the pearl"""
    return [NOUN("وَزْنُهَا", "wazn", "mubt", enc="هَا", ref=("الدُّرَّةِ", "the pearl", "inci")),
            NOUN("عِشْرُونَ", "ishrun", "khabar", sign="bn", note=NAAT_NASB if case == "nasb" else NAAT_RAF, g=["asma-al-adad-fil-kafiya"]), NOUN("مِثْقَالًا", "mithqal", "tamyiz", p=p)]
def SIRTU(ref=BD, cl=IDHA_SHART):
    return X("صِرْتُ", "sara", "verb", ["kana-wa-akhawatuha", "hollow-verbs", "al-bariz-al-muttasil"], "فِعْلٌ مَاضٍ نَاقِصٌ مَبْنِيٌّ عَلَى السُّكُونِ لِاتِّصَالِهِ بِالتَّاءِ، وَالتَّاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ رَفْعٍ اسْمُهُ" + cl[0] + ".",
             "An incomplete past verb, built on sukūn because the ta is attached; the ta («I», the lark) is its noun, in the seat of raf'" + cl[1] + ".", "Tâ bitiştiği için sükûn üzere mebnî nâkıs mâzî; tâ (ben, tarla kuşu) ismi, mahallen merfû" + cl[2] + ".")
def IDHA_BARE():
    return PART("إِذَا", "idha", "ظَرْفٌ لِمَا يُسْتَقْبَلُ مِنَ الزَّمَانِ مُتَضَمِّنٌ مَعْنَى الشَّرْطِ، مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ، وَجَوَابُهُ مَحْذُوفٌ دَلَّ عَلَيْهِ مَا قَبْلَهُ: أُعَلِّمُكَ إِيَّاهَا — وَالْجُمْلَةُ الشَّرْطِيَّةُ فِي مَحَلِّ رَفْعٍ خَبَرُ الْمُبْتَدَأِ.",
        "«When» — an adverb of future time carrying a condition, built, in the seat of nasb; its answer is left out, shown by what came before: «I shall teach it to you»; the conditional sentence is the predicate of the mubtadaʾ, in the seat of raf'.",
        "«-dığında» — şart anlamı taşıyan gelecek zaman zarfı, mebnî, mahallen mansûb; cevabı mahzûftur, önceki söz gösterir: «onu sana öğretirim»; şart cümlesi mübtedânın haberi, mahallen merfû.", ["idha-shartiyya", "maful-fih", "hadhf-wa-taqdir"])
KHABAR_SARA = KHM("خَبَرِ «صَارَ»", "predicate of «was»", "«sâra»nın haberine")
def ALA(noun, lex, hang, p, **kw):
    return [PREPT("عَلَى", "ala", hang), NOUN(noun, lex, "majr", by="عَلَى", p=p, **kw)]

def TEACH(full, pre=(), cl=None, g=()):
    return FIRST_OBJ(VERB(full, "allama", "u", form="form-ii-verbs", g=["mafulayn", *g], enc="كَ", encref=MN, hid="أَنَا", ref=BD, pre=pre, cl=cl))
S1 = [
 SEN(1, "A man caught a lark.", "Bir adam bir tarla kuşu yakaladı.",
 [VERB("صَادَ", "sada-hunt", "m", g=["hollow-verbs"], doer_after=True), NOUN("رَجُلٌ", "rajul", "fail"), NOUN("قُبَّرَةً", "qubbara", "maful", p="،")]),
 SEN(2, "She said: «What do you want to do with me?»", "Kuş: «Bana ne yapmak istiyorsun?» dedi.",
 [QALAT_HID(BD, pre=("fa",)), MA_Q(), VERB("تُرِيدُ", "arada", "u", form="form-iv-verbs", g=["hollow-verbs"], hid="أَنْتَ", ref=MN, cl=KH_MUB_CL),
  AN_M(("فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«تُرِيدُ»", "the object of «want», in the seat of nasb", "«türîdü»nün mef'ûlün bihi, mahallen mansûb")),
  VERB("تَصْنَعَ", "sanaa", "us", hid="أَنْتَ", ref=MN, note=("، وَالْمَفْعُولُ مَحْذُوفٌ يَعُودُ عَلَى «مَا»: تَصْنَعُهُ", "; its object, which goes back to «what», is left out: «do (it)»", "; «mâ»ya dönen mef'ûlü mahzûftur: «onu yapmak»")),
  PRON_J("بِي", "bi", "ي", hg("تَصْنَعَ", "do", "«tasnaa»ya"), BD, p="؟")]),
 SEN(3, "He said: «I shall slaughter you and eat you!»", "Adam: «Seni kesip yiyeceğim!» dedi.",
 [QALA_HID(MN), VERB("أَذْبَحُكِ", "dhabaha", "u", hid="أَنَا", ref=MN, enc="كِ", encref=BD, cl=MAQUL),
  VERB("وَآكُلُكِ", "akala", "u", g=["mahmuz-verbs"], hid="أَنَا", ref=MN, enc="كِ", encref=BD, pre=("wa",), p="!")]),
 SEN(4, "She said: «By God, I do not fatten anyone, nor am I of any use against hunger,", "Kuş dedi ki: «Vallahi ben ne semirtirim ne de açlığa fayda ederim,",
 [QALAT_HID(BD, pre=("fa",)), WALLAHI(), INNI(cl=(" — وَالْجُمْلَةُ جَوَابُ الْقَسَمِ لَا مَحَلَّ لَهَا مِنَ الْإِعْرَابِ", "; its sentence is the answer of the oath and has no seat", "; cümlesi kasemin cevabıdır, i'râbdan mahalli yoktur")),
  LA_NAFIYA(), VERB("أُسْمِنُ", "asmana", "u", form="form-iv-verbs", hid="أَنَا", ref=BD, cl=KH_INNA_CL), LA_NAFIYA(pre=("wa",)),
  VERB("أُغْنِي", "aghna", "uy", form="form-iv-verbs", g=["naqis-verbs"], hid="أَنَا", ref=BD, cl=ATF_CL), PREPT("مِنْ", "min", hg("أُغْنِي", "am of use", "«uğnî»ye")), NOUN("جُوعٍ", "ju", "majr", by="مِنْ", p="،")]),
 SEN(5, "and I do not cure a craving for meat.", "et iştahını da gidermem.",
 [MA_NAFIYA(pre=("wa",)), VERB("أَشْفِي", "shafa", "uy", g=["naqis-verbs"], hid="أَنَا", ref=BD, cl=ATF_CL), PREPT("مِنْ", "min", hg("أَشْفِي", "cure", "«eşfî»ye")), NOUN("قَرَمٍ", "qaram-craving", "majr", by="مِنْ", p="،")]),
 SEN(6, "But I will teach you three sayings that are better for you than eating me:", "Ama sana, beni yemenden daha hayırlı üç öğüt öğreteyim:",
 [PART("وَلَكِنْ", "lakin", "الْوَاوُ عَاطِفَةٌ، وَلَكِنْ حَرْفُ اسْتِدْرَاكٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا عَمَلَ لَهُ.", "The waw conjoins; لَكِنْ «but» corrects what came before and governs nothing.", "Vâv atıf; «lâkin» istidrâk harfi, amel etmez.",
       ["kaanna-lakinna-layta-laalla-fil-kafiya"], pre=("wa",)),
  TEACH("أُعَلِّمُكَ"), NOUN("ثَلَاثَ", "thalath", "maful2", mudaf=True, g=["asma-al-adad-fil-kafiya"]), NOUN("خِصَالٍ", "khasla", "mi", g=["jam-taksir"]),
  ANTA("هِيَ", "hiya", ("الْخِصَالِ", "the sayings", "öğütler")),
  NOUN("خَيْرٌ", "khayr", "khabar", g=["ism-tafdil"], note=(" — وَهُوَ اسْمُ تَفْضِيلٍ حُذِفَتْ هَمْزَتُهُ، وَالْجُمْلَةُ فِي مَحَلِّ جَرٍّ نَعْتٌ لِـ«خِصَالٍ»", " — an elative whose hamza is dropped; the sentence is an adjective of «sayings», in the seat of jarr", " — hemzesi düşmüş ism-i tafdîl; cümle «hısâl»in na'tı, mahallen mecrûr")),
  PRON_J("لَكَ", "li", "كَ", hg("خَيْرٌ", "better", "«hayrun»a"), MN), PREPT("مِنْ", "min", hg("خَيْرٌ", "better", "«hayrun»a")),
  NOUN("أَكْلِي", "akl", "majr", by="مِنْ", sign="ya", enc="ي", ref=BD, g=["masdar", "ya-al-mutakallim"], note=(" — مِنْ إِضَافَةِ الْمَصْدَرِ إِلَى مَفْعُولِهِ", " — a maṣdar annexed to its object: «(your) eating me»", " — masdar mef'ûlüne muzâftır: «(senin) beni yemen»"), p=":")]),
 SEN(7, "the first I shall teach you while I am in your hand,", "birincisini elindeyken öğreteyim,",
 [PART("أَمَّا", "amma-tafsil", "حَرْفُ شَرْطٍ وَتَفْصِيلٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا مَحَلَّ لَهُ.", "أَمَّا «as for», the particle of condition and detailing, with no seat.", "«Emmâ» («-e gelince»), şart ve tafsîl harfi, mahalli yoktur.", ["amma-tafsiliyya"]),
  NOUN("الْوَاحِدَةُ", "wahid", "mubt"), TEACH("فَأُعَلِّمُكَ", pre=("fa-amma",), cl=KH_MUB_CL, g=["amma-tafsiliyya"]),
  PART("إِيَّاهَا", "iyya", "ضَمِيرُ نَصْبٍ مُنْفَصِلٌ مَبْنِيٌّ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ ثَانٍ، يَعُودُ عَلَى الْوَاحِدَةِ، وَ«هَا» حَرْفٌ يَدُلُّ عَلَى الْغَائِبَةِ.", "A detached object pronoun, built, in the seat of nasb, the second object («it», the first saying); the «hā» is a letter that marks the absent feminine.",
       "Munfasıl nasb zamiri, mebnî, ikinci mef'ûl olarak mahallen mansûb (ilk öğüt); «hâ» gâib müennesi gösteren harftir.", ["maful-bihi", "mafulayn", "al-mabni-wal-mudmar"], pos="pron"),
  HUWA("وَأَنَا", pre=("wa-hal",), lex="ana", ref=BD, extra=HAL_WAW), *ALA("يَدِكَ", "yad", KHM(), "،", enc="كَ", ref=MN)]),
 SEN(8, "the second when I am on the tree, and the third when I am on the mountain.»", "ikincisini ağaca konunca, üçüncüsünü de dağa varınca.»",
 [NOUN("وَالثَّانِيَةُ", "thani", "mubt", pre=("wa",)), IDHA_BARE(), SIRTU(), *ALA("الشَّجَرَةِ", "shajara", KHABAR_SARA, "،"),
  NOUN("وَالثَّالِثَةُ", "thalith", "mubt", pre=("wa",)), IDHA_BARE(), SIRTU(), *ALA("الْجَبَلِ", "jabal", KHABAR_SARA, ".")]),
 SEN(9, "He said: «Yes.»", "Adam: «Peki» dedi.",
 [QALA_HID(MN), PART("نَعَمْ", "naam", "حَرْفُ جَوَابٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا مَحَلَّ لَهُ مِنَ الْإِعْرَابِ.", "نَعَمْ «yes», a particle of answer, built, with no seat.", "«Neam» cevap harfi, mebnî, mahalli yoktur.", ["al-istifham"], p=".")]),
 SEN(10, "She said, while in his hand: «Never grieve over what has passed you by.»", "Kuş onun elindeyken: «Elinden kaçana sakın üzülme» dedi.",
 [QALAT_HID(BD, pre=("fa",), p=None), HUWA("وَهِيَ", pre=("wa-hal",), lex="hiya", ref=BD, extra=HAL_WAW), *ALA("يَدِهِ", "yad", KHM(), ":", enc="هِ", ref=MN),
  LA_NAHIYA(), NAHY_N("تَأْسَفَنَّ", "asifa-regret", MN, g=["mahmuz-verbs"], cl=MAQUL), *FATAKA("،")]),
 SEN(11, "So he let her go.", "Adam da onu bıraktı.",
 [VERB("فَخَلَّى", "khalla-release", "ma", form="form-ii-verbs", g=["naqis-verbs"], hid="هُوَ", ref=MN, pre=("fa",)), PRON_J("عَنْهَا", "an", "هَا", hg("خَلَّى", "let go", "«hallâ»ya"), BD, p="،")]),
 SEN(12, "When she was on the tree, she said: «Never believe in what cannot be.»", "Ağaca konunca: «Olmayacak şeye sakın inanma» dedi.",
 [LAMMA(), KANA("صَارَتْ", "mt", ("هِيَ", BD), lex="sara", cl=LAMMA_SHART), *ALA("الشَّجَرَةِ", "shajara", KHABAR_SARA, None),
  VERB("قَالَتْ", "qala", "mt", g=["hollow-verbs"], hid="هِيَ", ref=BD, cl=ADD(JAWAB_LAMMA, QALA_W), p=":"), *LA_YAKUN("،")]),
 SEN(13, "When she was on the mountain, she said: «You wretched man!", "Dağa varınca dedi ki: «Ey bedbaht!",
 [LAMMA(), KANA("صَارَتْ", "mt", ("هِيَ", BD), lex="sara", cl=LAMMA_SHART), *ALA("الْجَبَلِ", "jabal", KHABAR_SARA, "،"),
  VERB("قَالَتْ", "qala", "mt", g=["hollow-verbs"], hid="هِيَ", ref=BD, cl=ADD(JAWAB_LAMMA, QALA_W), p=":"), YA(),
  tok("شَقِيُّ", "shaqi", "noun", ["vocative-munada"], "مُنَادًى نَكِرَةٌ مَقْصُودَةٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ نَصْبٍ.", "Called — an indefinite noun meant for one man, built on ḍamma, in the seat of nasb.", "Münâdâ — belli birine yönelen nekre, damme üzere mebnî, mahallen mansûb.", punct="،")]),
 SEN(14, "Had you slaughtered me, you would have found in my crop a pearl weighing twenty mithqāls.»", "Beni kesseydin kursağımda yirmi miskal ağırlığında bir inci bulurdun.»",
 [LAW(), VERB("ذَبَحْتَنِي", "dhabaha", "mta", note=("، وَالنُّونُ لِلْوِقَايَةِ", "; the nūn guards the verb's ending", "; nûn vikâye içindir"), enc="نِي", encref=BD),
  VERB("لَوَجَدْتَ", "wajada", "mta", pre=("la-law",), g=["mithal-verbs"], cl=(" — وَالْجُمْلَةُ جَوَابُ «لَوْ» لَا مَحَلَّ لَهَا مِنَ الْإِعْرَابِ", "; the clause is the answer of لَوْ and has no seat of its own", "; cümle «lev»in cevabıdır, i'râbdan mahalli yoktur")),
  PREPT("فِي", "fi", hg("وَجَدْتَ", "found", "«vecedte»ye")), NOUN("حَوْصَلَتِي", "hawsala-crop", "majr", by="فِي", sign="ya", enc="ي", ref=BD, g=["ya-al-mutakallim"]),
  NOUN("دُرَّةً", "durra-pearl", "maful"), *DURRA("nasb", ".")]),
 SEN(15, "He said: The man bit his lip and sighed with regret,", "Anlatan der ki: Adam dudağını ısırıp hayıflandı,",
 [QALA_HID(TELL), VERB("فَعَضَّ", "adda-bite", "m", g=["doubled-verbs"], hid="هُوَ", ref=MN, pre=("fa",)), *ALA("شَفَتِهِ", "shafa-lip", hg("عَضَّ", "bit", "«adda»ya"), None, enc="هِ", ref=MN),
  VERB("وَتَلَهَّفَ", "talahhafa", "m", form="form-v-verbs", hid="هُوَ", ref=MN, pre=("wa",), p="،")]),
 SEN(16, "then he said: «Give me the third!»", "sonra: «Üçüncüsünü söyle!» dedi.",
 [THUMMA(), QALA_HID(MN), HATI_F(BD), NOUN("الثَّالِثَةَ", "thalith", "maful", p=".")]),
 SEN(17, "She said: «You have already forgotten the first two; how then should I teach you the third?»", "Kuş: «İlk ikisini unuttun bile; üçüncüsünü sana nasıl öğreteyim?» dedi.",
 [QALAT_HID(BD, pre=("fa",)), QAD(), VERB("نَسِيتَ", "nasiya", "mta", g=["naqis-verbs"], cl=MAQUL), NOUN("الثِّنْتَيْنِ", "thintan", "maful", sign="ya-ithn", g=["al-muthanna", "asma-al-adad-fil-kafiya"]),
  NOUN("الْأُولَيَيْنِ", "ula-first", "naat", "nasb", sign="du", g=["al-muthanna"], of=("الثِّنْتَيْنِ", "the two", "es-sinteyn"), p="،"),
  KAYFA(pre=("fa",)), TEACH("أُعَلِّمُكَ"), NOUN("الثَّالِثَةَ", "thalith", "maful2", p="؟")]),
 SEN(18, "He said: «How so?»", "Adam: «Nasıl yani?» dedi.",
 [QALA_HID(MN), PART("وَكَيْفَ", "kayfa", "اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ نَصْبٍ حَالٌ، وَعَامِلُهَا مَحْذُوفٌ مَعَ فَاعِلِهِ، تَقْدِيرُهُ: وَكَيْفَ نَسِيتُ؟", "A question noun «how?», built on fatḥa, in the seat of nasb as a ḥāl; its verb and doer are left out: «and how did I forget?»",
                       "Soru ismi «keyfe», fetha üzere mebnî, hâl olarak mahallen mansûb; fiili ve fâili mahzûftur: «nasıl unuttum?»", ["al-istifham", "hal", "hadhf-wa-taqdir"], pre=("wa",), pos="noun", p="؟")]),
 SEN(19, "She said: «Did I not tell you: Never grieve over what has passed you by? Yet you grieved over me.", "Kuş dedi ki: «Sana “Elinden kaçana sakın üzülme” demedim mi? Oysa bana üzüldün.",
 [QALAT_HID(BD), HAMZA_Q("أَلَمْ", "lam-jazima", "حَرْفُ نَفْيٍ وَجَزْمٍ وَقَلْبٍ مَبْنِيٌّ عَلَى السُّكُونِ — وَالِاسْتِفْهَامُ لِلتَّقْرِيرِ.", "لَمْ denies the verb and puts it in jazm; the question asks for assent: «did I not…?»", "«Lem» fiili nefyeder ve cezmeder; soru takrîr içindir: «…-medim mi?»", ["lam-jazim"]),
  VERB("أَقُلْ", "qala", "uj", g=["hollow-verbs"], hid="أَنَا", ref=BD, note=(" — وَحُذِفَتِ الْوَاوُ لِالْتِقَاءِ السَّاكِنَيْنِ", " — its waw drops because two quiescents meet", " — iki sâkin karşılaştığı için vâvı düşer"), cl=MAQUL), PRON_J("لَكَ", "li", "كَ", hg("أَقُلْ", "tell", "«ekul»e"), MN, p=":"),
  LA_NAHIYA(), NAHY_N("تَأْسَفَنَّ", "asifa-regret", MN, g=["mahmuz-verbs"], cl=MAQUL), *FATAKA(None),
  PART("وَقَدْ", "qad", "حَرْفُ تَحْقِيقٍ مَبْنِيٌّ عَلَى السُّكُونِ — وَالْجُمْلَةُ بَعْدَهُ فِي مَحَلِّ نَصْبٍ حَالٌ.", "قَدْ, the particle of assurance; the clause after it is a ḥāl, in the seat of nasb.", "«Kad» tahkîk harfi; sonraki cümle hâl olarak mahallen mansûb.", ["qad-harf", "al-hal-jumla-wa-rabituha"], pre=("wa-hal",)),
  VERB("تَأَسَّفْتَ", "taassafa", "mta", form="form-v-verbs"), PRON_J("عَلَيَّ", "ala", "يَّ", hg("تَأَسَّفْتَ", "grieved", "«teessefte»ye"), BD, p="،")]),
 SEN(20, "And I told you: Never believe in what cannot be. Yet you believed!", "Sana “Olmayacak şeye sakın inanma” da dedim. Oysa inandın!",
 [VERB("وَقُلْتُ", "qala", "mtu", g=["hollow-verbs"], pre=("wa",), cl=QALA_W), PRON_J("لَكَ", "li", "كَ", hg("قُلْتُ", "told", "«kultü»ye"), MN, p=":"), *LA_YAKUN("؟"),
  PART("وَقَدْ", "qad", "حَرْفُ تَحْقِيقٍ مَبْنِيٌّ عَلَى السُّكُونِ — وَالْجُمْلَةُ بَعْدَهُ فِي مَحَلِّ نَصْبٍ حَالٌ.", "قَدْ, the particle of assurance; the clause after it is a ḥāl, in the seat of nasb.", "«Kad» tahkîk harfi; sonraki cümle hâl olarak mahallen mansûb.", ["qad-harf", "al-hal-jumla-wa-rabituha"], pre=("wa-hal",)),
  VERB("صَدَّقْتَ", "saddaqa", "mta", form="form-ii-verbs", p="،")]),
 SEN(21, "For had you put together my bones, my feathers and my flesh, they would not come to twenty mithqāls;", "Çünkü kemiklerimi, tüylerimi ve etimi bir araya toplasaydın yirmi miskale varmazdı;",
 [PART("فَإِنَّهُ", "inna", "حَرْفُ تَوْكِيدٍ وَنَصْبٍ، وَالْهَاءُ ضَمِيرُ الشَّأْنِ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ نَصْبٍ اسْمُهَا، وَالْجُمْلَةُ الشَّرْطِيَّةُ بَعْدَهَا فِي مَحَلِّ رَفْعٍ خَبَرُهَا.",
       "إِنَّ, the particle of emphasis; the hā is the pronoun of the matter («the fact is»), its noun, in the seat of nasb; the conditional sentence after it is its predicate, in the seat of raf'.",
       "İnne te'kîd ve nasb harfi; hâ zamîr-i şândır («durum şu ki»), ismi, mahallen mansûb; sonraki şart cümlesi haberi, mahallen merfû.", ["inna-wa-akhawatuha", "mawadi-al-munfasil-wa-damir-al-fasl-wal-shan"], pre=("fa-tal",), enc="هُ"),
  LAW(), VERB("جَمَعْتَ", "jamaa-gather", "mta"), NOUN("عِظَامِي", "azm", "maful", sign="ya", enc="ي", ref=BD, g=["jam-taksir", "ya-al-mutakallim"]),
  NOUN("وَرِيشِي", "rish", "atf", "nasb", sign="ya", enc="ي", ref=BD, pre=("wa",), g=["ya-al-mutakallim"]), NOUN("وَلَحْمِي", "lahm", "atf", "nasb", sign="ya", enc="ي", ref=BD, pre=("wa",), g=["ya-al-mutakallim"]),
  LAM_J(), VERB("تَبْلُغْ", "balagha", "uj", hid="هِيَ", ref=BONES, cl=(" — وَالْجُمْلَةُ جَوَابُ «لَوْ» لَا مَحَلَّ لَهَا مِنَ الْإِعْرَابِ", "; the clause is the answer of لَوْ and has no seat of its own", "; cümle «lev»in cevabıdır, i'râbdan mahalli yoktur")),
  NOUN("عِشْرِينَ", "ishrun", "maful", sign="bn", g=["asma-al-adad-fil-kafiya"]), NOUN("مِثْقَالًا", "mithqal", "tamyiz", p="،")]),
 SEN(22, "so how could there be in my crop a pearl weighing twenty mithqāls?»", "öyleyse kursağımda yirmi miskallik bir inci nasıl olabilir?»",
 [KAYFA(pre=("fa",)),
  KANA("يَكُونُ", "u", "after", cl=("، وَذُكِّرَ لِلْفَصْلِ بَيْنَهُ وَبَيْنَ «دُرَّةٌ»", "; it is masculine because words stand between it and «pearl»", "; «dürretün» ile arasına söz girdiği için müzekkerdir")),
  PREPT("فِي", "fi", KHM("خَبَرٍ مُقَدَّمٍ لِـ«يَكُونُ»", "predicate of «be», placed first", "«yekûnü»nün öne alınmış haberine")), NOUN("حَوْصَلَتِي", "hawsala-crop", "majr", by="فِي", sign="ya", enc="ي", ref=BD, g=["ya-al-mutakallim"]),
  NOUN("دُرَّةٌ", "durra-pearl", "ismk", note=("، مُؤَخَّرٌ", ", placed after its predicate", ", sonraya bırakılmış")), *DURRA("raf", "؟")]),
]
NEW = {
 "qubbara": NN("قُبَّرَة", "ق ب ر", "a lark (a small bird with a crest)", "tarla kuşu, çayır kuşu (tepeli küçük bir kuş)", level=2, plural="قُبَّر"),
 "qaram-craving": NN("قَرَم", "ق ر م", "a strong craving for meat", "şiddetli et iştahı", level=4),
 "hawsala-crop": NN("حَوْصَلَة", "ح ص ل", "the crop of a bird", "kursak (kuşun)", level=3, plural="حَوَاصِل"),
 "durra-pearl": NN("دُرَّة", "د ر ر", "a large pearl", "iri inci", level=3, plural="دُرَر"),
 "asifa-regret": NV("أَسِفَ", "أ س ف", "I", "to grieve, to be sorry (over: عَلَى)", "üzülmek, esef etmek (-e: عَلَى)", level=2),
 "khalla-release": NV("خَلَّى", "خ ل و", "II", "to let go, to set free (خَلَّى عَنْهُ)", "bırakmak, salıvermek (خَلَّى عَنْهُ)", level=3),
 "talahhafa": NV("تَلَهَّفَ", "ل ه ف", "V", "to sigh with regret over what is lost", "kaçırdığı şeye yanmak, hayıflanmak", level=4),
}
V_NEW = {
 "asifa-regret": SG.sound1("samia", "أَسِف", "أْسَف", "اِئْسَف", "أَسَف", "آسِف", None, None, None, "أَسِفَ عَلَى الشَّيْءِ يَأْسَفُ: حَزِنَ عَلَى فَوَاتِهِ.", cls="مَهْمُوزُ الْفَاءِ"),
 "khalla-release": LIKE("salla", [("ص", "خ")], masdar="تَخْلِيَة", ismFail="مُخَلٍّ", ismMaful="مُخَلًّى", majhulMazi="خُلِّيَ", majhulMudari="يُخَلَّى", note="خَلَّى عَنْهُ: تَرَكَهُ وَأَطْلَقَهُ."),
 "talahhafa": SG.derived(SG.B5, SG.W5, "َ", "تَلَهَّف", "تَلَهَّف", "تَلَهَّف", "تَلَهُّف", "مُتَلَهِّف", None, None, None, "لَازِمٌ: تَلَهَّفَ عَلَى الشَّيْءِ: حَزِنَ وَتَحَسَّرَ عَلَى فَوَاتِهِ."),
}
GLOSS_HERE = {"rajul": ("a man", "adam"), "khayr": ("good; (with مِنْ) better than", "hayır, iyi; (مِنْ ile) daha hayırlı"), "balagha": ("to reach, to come to (a weight)", "ulaşmak, (bir ağırlığa) varmak"), "saddaqa": ("to affirm as true, to believe (Form II)", "tasdik etmek, inanmak (II. bâb)"), "sanaa": ("to do, to make", "yapmak, etmek"), "dhabaha": ("to slaughter", "kesmek, boğazlamak"), "khasla": ("a trait; (here) a wise saying to keep", "haslet; (burada) tutulacak öğüt"), "aghna": ("to be of use, to avail (against: مِنْ) (Form IV)", "fayda etmek, işe yaramak (-e karşı: مِنْ) (if'âl)"),
              "asmana": ("to make fat (Form IV)", "semirtmek (if'âl)"), "shafa": ("to cure (of: مِنْ)", "gidermek, şifa vermek (مِنْ)"), "wazn": ("weight", "ağırlık"), "akl": ("eating (maṣdar of أَكَلَ)", "yeme (أَكَلَ'nin masdarı)"),
              "mithqal": ("a mithqāl — a small weight for gold and pearls (about 4 g)", "miskal — altın ve inci tartısı (yaklaşık 4 gr)"), "sara": ("to become, to come to be (somewhere)", "olmak, (bir yere) varmış olmak"),
              "fata": ("to pass (someone) by, to be lost to him", "elinden kaçmak, geçip gitmek"), "shaqi": ("wretched, luckless", "bedbaht, talihsiz"), "wahid": ("one; (here) the first of them", "bir; (burada) birincisi")}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 3, TITLES[0],
    {"ar": "نَسِيَ الْخَصْلَتَيْنِ قَبْلَ أَنْ يَسْمَعَ الثَّالِثَةَ", "en": "He forgot two lessons before he heard the third", "tr": "Üçüncü öğüdü duymadan ilk ikisini unuttu"},
    "damiri", ("فِي مَادَّةِ «الْقُبَّرَةِ»، ج ٢ ص ٣٢٧ (صَفْحَةُ الشَّامِلَةِ ٨٤٣)", "in the entry «the lark» (al-qubbara), 2:327 (Shamela p. 843)", "«Tarla kuşu» (el-kubbere) maddesi, 2:327 (Şâmile s. 843)"),
    ("مِنْ «صَادَ رَجُلٌ قُبَّرَةً» إِلَى «عِشْرُونَ مِثْقَالًا»", "one whole tale, from «صاد رجل قبرة» to «عشرون مثقالا»", "«صاد رجل قبرة»den «عشرون مثقالا»e kadar tam bir hikâye"),
    vow="none",
    left=("قَبْلَهُ سَنَدُهُ: «رَوَى الْإِمَامُ الْحَافِظُ أَبُو بَكْرٍ الْخَطِيبُ الْبَغْدَادِيُّ بِإِسْنَادِهِ عَنْ دَاوُدَ بْنِ أَبِي هِنْدٍ، قَالَ:»، وَبَعْدَهُ خَبَرٌ آخَرُ",
          "before it stands its source, «روى الإمام الحافظ أبو بكر الخطيب البغدادي، بإسناده عن داود بن أبي هند، قال:» — al-Damīrī had the tale from al-Khaṭīb al-Baghdādī, with his chain to Dāwūd ibn Abī Hind; after it comes another report",
          "öncesinde kaynağı durur: «روى الإمام الحافظ أبو بكر الخطيب البغدادي، بإسناده عن داود بن أبي هند، قال:» — Demîrî hikâyeyi Hatîb el-Bağdâdî'nin, Dâvûd b. Ebî Hind'e varan isnadıyla nakleder; sonrasında başka bir haber gelir"),
    extra=("وَهِيَ حِكَايَةٌ مَضْرُوبَةٌ لِلْعِبْرَةِ عَلَى لِسَانِ طَائِرٍ، لَيْسَتْ حَدِيثًا. ", "It is a fable told for its lesson, a bird speaking; it is not a ḥadīth. Her words «لا أسمن ولا أغني من جوع» echo Qurʾān 88:7; they are her own sentence, not a quotation. ",
           "Bu, ibret için kuş dilinden anlatılan bir meseldir; hadis değildir. Kuşun «لا أسمن ولا أغني من جوع» sözü Gâşiye 88:7'yi çağrıştırır; iktibas değil, kendi cümlesidir. "),
    hoca=[("«تأسفن» and «تصدقن» are vowelled with the heavy nūn (تَأْسَفَنَّ، تُصَدِّقَنَّ); the bare letters also allow the light one", "«تأسفن» ve «تصدقن» ağır te'kîd nûnuyla harekelendi (تَأْسَفَنَّ، تُصَدِّقَنَّ); harekesiz yazı hafif nûna da elverir"),
          ("«جمعت عظامي» is read in the active (جَمَعْتَ «had you put together»); the passive (جُمِعَتْ عِظَامِي «had my bones been put together») is as possible", "«جمعت عظامي» ma'lûm okundu (جَمَعْتَ «toplasaydın»); meçhul (جُمِعَتْ عِظَامِي «toplansaydı») da mümkündür"),
          ("«وقد صدقت» is read صَدَّقْتَ («you believed»), from the saying it answers", "«وقد صدقت», karşılık verdiği öğüde göre صَدَّقْتَ («inandın») okundu"),
          ("«هاتي» is taken as an imperative, since the ya of the woman addressed is attached to it (Ibn Hishām's view); others call it a noun-verb", "«هاتي», muhâtaba yâsı bitiştiği için emir fiili sayıldı (İbn Hişâm'ın görüşü); ism-i fiil diyenler de vardır"),
          ("the predicate of «الثانية» and «الثالثة» is taken as the conditional sentence with its answer left out", "«الثانية» ve «الثالثة»nin haberi, cevabı mahzûf şart cümlesi sayıldı")])
# the shared note allows for a stray tanwīn; in this span the e-text prints no mark at all
for _l, _a in (("en", " (but for a tanwīn here and there, kept)"), ("tr", " (yer yer bir tenvin dışında; o korunmuştur)")):
    assert _a in MANIFEST["attribution"][_l]; MANIFEST["attribution"][_l] = MANIFEST["attribution"][_l].replace(_a, "")
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE, V_NEW=V_NEW)
