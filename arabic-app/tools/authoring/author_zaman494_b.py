"""«Zamanın değeri / The worth of time», stories 4–6 (v494-ZEM): «dictate it to me», Ibn al-Jawzī and the visitors, the lamp in the night.
Each is a pair: an easy retelling (level 2) and the received text itself, a package of its own (zaman-nass-…)."""
import sys
from zaman494_common import *
from zaman494_common import _w
only = sys.argv[1:]
def go(slug): return not only or slug in only
NAIB_ZARF = ("ظَرْفٌ مَنْصُوبٌ", "نَائِبٌ عَنْ ظَرْفِ الزَّمَانِ مَنْصُوبٌ")
HAL_J = lambda of: (" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ مِنْ «" + of[0] + "»", "; the clause is a ḥāl of " + of[1] + ", in the seat of nasb", "; cümle, " + of[2] + " hâl olarak mahallen mansûb")

# ---- 4 · «dictate it to me» -------------------------------------------------------------------------------------------------
YA = ("يَحْيَى", "Yaḥyā", "Yahyâ"); SH = ("الشَّيْخِ", "the shaykh", "hoca"); HD = ("الْحَدِيثِ", "the ḥadīth", "hadis"); FA = ("مُحَمَّدِ بْنِ الْفَضْلِ", "Muḥammad ibn al-Faḍl", "Muhammed b. el-Fadl")
YH = lambda full, role, case=None, **kw: NM(full, "yahya", role, case, sign="maq", dipt="wazn", **kw)
if go("zaman-amlihi-alayya"):
    retell("zaman-amlihi-alayya", 2, {"ar": "أَمْلِهِ عَلَيَّ", "en": "Dictate it to me", "tr": "Bana yazdır"},
      {"ar": "يَحْيَى بْنُ مَعِينٍ وَالشَّيْخُ", "en": "Yaḥyā ibn Maʿīn and the shaykh", "tr": "Yahyâ b. Maîn ile hocası"},
      "shamail", ("ص ٧٠، بَعْدَ الْحَدِيثِ ٦٠", "p. 70, after ḥadīth no. 60", "s. 70, 60. hadisten sonra"),
      ("the shaykh is Muḥammad ibn al-Faḍl of Baṣra. The asking, the shaykh who rose, the hand on the robe, the words «dictate it to me, I fear I may not meet you» and the two readings are the report's. «If only it were from your book» is said here as «I want the ḥadīth from your book»; that he had begun from memory follows from it. The sentence on the book and time and the closing words «no time was lost» are ours. The ḥadīth itself is not told: we say only that he asked about one.",
       "hoca, Basralı Muhammed b. el-Fadl'dır. Soru, kalkan hoca, elbiseyi tutan el, «bana yazdır, seni bir daha görememekten korkuyorum» sözü ve iki kez okunması haberdendir. «Keşke kitabından olsaydı» sözü burada «hadisi kitabından istiyorum» diye söylendi; hocanın ezberden başladığı da bu sözden anlaşılır. Kitap ile vakit üzerine olan cümle ile sondaki «vakit de kaybolmadı» sözü bize aittir. Hadisin kendisi anlatılmaz: yalnız bir hadis sorduğu söylenir."),
      [("Yaḥyā ibn Maʿīn sat before the shaykh Muḥammad for the first time.", "Yahyâ b. Maîn ilk kez Muhammed adlı hocanın yanına oturdu.",
        [V("جَلَسَ", "jalasa"), YH("يَحْيَى", "fail"), BN_("raf", YA), NM("مَعِينٍ", "main-name", "mi"), J("إِلَى", "الشَّيْخِ", "shaykh", H("جَلَسَ", "sat")), NM("مُحَمَّدٍ", "muhammad", "badal", "jarr", of=SH), fix_(Z("أَوَّلَ", "awwal", H("جَلَسَ", "sat")), NAIB_ZARF), I("مَرَّةٍ.", "marra-once")]),
       ("He asked him about a ḥadīth, and the shaykh began from memory.", "Ona bir hadis sordu; hoca ezberinden başladı.",
        [V("سَأَلَهُ", "saala", YA, enc="هُ", encref=SH), J("عَنْ", "حَدِيثٍ،", "hadith", H("سَأَلَ", "asked")), V("بَدَأَ", "badaa", pre="fa"), F("الشَّيْخُ", "shaykh"), J("مِنْ", "حِفْظِهِ.", "hifz", H("بَدَأَ", "began"), enc="هِ", ref=SH)]),
       ("Yaḥyā said: I want the ḥadīth from your book.", "Yahyâ dedi ki: «Hadisi kitabından istiyorum.»",
        [Q(), YH("يَحْيَى:", "fail"), V("أُرِيدُ", "arada", YA, k="u", hid="أَنَا", cl=MAQUL), O("الْحَدِيثَ", "hadith"), J("مِنْ", "كِتَابِكَ.", "kitab", H("أُرِيدُ", "I want"), enc="كَ", ref=SH)]),
       ("The shaykh got up to bring out the book.", "Hoca kitabı çıkarmak için ayağa kalktı.",
        [V("قَامَ", "qama"), F("الشَّيْخُ", "shaykh"), LIU("لِيُخْرِجَ", "akhraja", SH, hang=H("قَامَ", "got up")), O("الْكِتَابَ.", "kitab")]),
       ("Then Yaḥyā took hold of his robe!", "Yahyâ hemen elbisesinden tuttu!",
        [V("أَخَذَ", "akhadha", pre="fa"), YH("يَحْيَى", "fail"), JF("bi", "ثَوْبِهِ!", "thawb", H("أَخَذَ", "took hold"), enc="هِ", ref=SH)]),
       ("He said: Dictate the ḥadīth to me, for I fear that I may not meet you!", "Dedi ki: «Hadisi bana yazdır; çünkü seni bir daha görememekten korkuyorum!»",
        [Q(YA), V("أَمْلِ", "amla", "-", k="amr-ilal", cl=MAQUL), O("الْحَدِيثَ", "hadith"), JP("عَلَيَّ،", "يَّ", H("أَمْلِ", "dictate"), YA), FA_TAL(INNA_P("فَإِنِّي", "inna", "ي", YA, pre=("fa",))), V("أَخَافُ", "khafa", YA, k="u", hid="أَنَا", cl=KH_INNA), AN_M(("فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«أَخَافُ»", "in the seat of nasb, the object of «I fear»", "«أَخَافُ» fiilinin mef'ûlü olarak mahallen mansûbdur")), LA_NAFIYA(), V("أَلْقَاكَ!", "laqiya", YA, k="usalif", hid="أَنَا", enc="كَ", encref=SH)]),
       ("The book is better, but time does not wait.", "Kitaptan olması daha iyi; ama vakit beklemez.",
        [M("الْكِتَابُ", "kitab"), K("أَحْسَنُ،", "ahsan", dipt="wasf"), LAN(), n_("الْوَقْتَ", "waqt", "ismlakinna", "nasb"), LA_NAFIYA(), V("يَنْتَظِرُ.", "intazara", ("الْوَقْتِ", "time", "vakit"), k="u", cl=KH_LAN)]),
       ("The shaykh dictated, and Yaḥyā wrote.", "Hoca yazdırdı, Yahyâ yazdı.",
        [V("أَمْلَى", "amla", k="ma"), F("الشَّيْخُ،", "shaykh"), V("كَتَبَ", "kataba", pre="wa"), YH("يَحْيَى.", "fail")]),
       ("Then the shaykh brought out his book and read to him.", "Sonra hoca kitabını çıkardı ve ona okudu.",
        [THUMMA(), V("أَخْرَجَ", "akhraja"), F("الشَّيْخُ", "shaykh"), O("كِتَابَهُ،", "kitab", enc="هُ", ref=SH), V("قَرَأَ", "qaraa", SH, pre="wa"), JP("عَلَيْهِ.", "هِ", H("قَرَأَ", "read"), YA)]),
       ("Yaḥyā heard the ḥadīth twice, and no time was lost!", "Yahyâ hadisi iki kez dinledi, vakit de kaybolmadı!",
        [V("سَمِعَ", "samia"), YH("يَحْيَى", "fail"), O("الْحَدِيثَ", "hadith"), n_("مَرَّتَيْنِ،", "marra-once", "nmm", "nasb", sign="du"), MN("wa"), V("ضَاعَ", "daa-lose"), F("الْوَقْتُ!", "waqt")])],
      page="33-34",
      more=("وَشَرْحُهُ لِلْخَبَرِ هُنَاكَ لَمْ يُؤْخَذْ مِنْهُ شَيْءٌ. ", "(Nothing is taken from his explanation of the report there.) ", "(Onun oradaki açıklamasından bir şey alınmamıştır.) "))

if go("zaman-nass-amlihi-alayya"):
    ABD = ("عَبْدٍ", "ʿAbd", "Abd"); HM = ("حَمَّادٍ", "Ḥammād", "Hammâd")
    received("zaman-nass-amlihi-alayya", 4, {"ar": "أَمْلِهِ عَلَيَّ — نَصُّ الشَّمَائِلِ", "en": "Dictate it to me — the text of the Shamāʾil", "tr": "Bana yazdır — Şemâil'deki metin"},
      {"ar": "كَمَا رَوَاهُ التِّرْمِذِيُّ", "en": "As al-Tirmidhī tells it", "tr": "Tirmizî'nin naklettiği gibi"},
      "shamail", ("ص ٧٠", "p. 70", "s. 70"), ("مِنْ «وَقَالَ عَبْدُ بْنُ حُمَيْدٍ» إِلَى آخِرِ الْخَبَرِ", "from «وقال عبد بن حميد» to the end of the report", "«وقال عبد بن حميد»den haberin sonuna kadar"),
      [("ʿAbd ibn Ḥumayd said: Muḥammad ibn al-Faḍl said:", "Abd b. Humeyd dedi ki: Muhammed b. el-Fadl şöyle anlattı:",
        [Q(pre="wa"), NM("عَبْدُ", "abd-name", "fail", note=NT), BN_("raf", ABD), NM("حُمَيْدٍ:", "humayd", "mi"), Q(), NM("مُحَمَّدُ", "muhammad", "fail", note=NT), BN_("raf", ("مُحَمَّدٍ", "Muḥammad", "Muhammed")), NM("الْفَضْلِ:", "fadl-alam", "mi")]),
       ("Yaḥyā ibn Maʿīn asked me about this ḥadīth when he first sat down with me.", "Yahyâ b. Maîn yanıma ilk oturduğunda bana bu hadisi sordu.",
        [V("سَأَلَنِي", "saala", enc="نِي", encref=FA, note=WIQAYA), YH("يَحْيَى", "fail"), BN_("raf", YA), NM("مَعِينٍ", "main-name", "mi"), PREPT("عَنْ", "an-jarr", H("سَأَلَ", "asked")), ISHARA_T("هَذَا", "hadha", "فِي مَحَلِّ جَرٍّ بِـ«عَنْ»", "in the seat of jarr after عَنْ", "«an» ile mahallen mecrûr", g=["huruf-jarr"]), n_("الْحَدِيثِ", "hadith", "badal", "jarr", of=("هَذَا", "this", "bu")),
         fix_(Z("أَوَّلَ", "awwal", H("سَأَلَ", "asked")), NAIB_ZARF), PART("مَا", "ma-masdariyya", "حَرْفٌ مَصْدَرِيٌّ مَبْنِيٌّ عَلَى السُّكُونِ، وَالْمَصْدَرُ الْمُؤَوَّلُ مِنْهُ وَمِنَ الْفِعْلِ بَعْدَهُ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ.", "مَا makes a maṣdar of the verb after it — «the first of his sitting» — in the seat of jarr, the second term.", "«Mâ» masdariyye; sonrasındaki fiille yaptığı masdar mahallen mecrûr muzâfun ileyh: «oturuşunun ilki».", ["anwa-ma"]), V("جَلَسَ", "jalasa", YA), JP("إِلَيَّ،", "يَّ", H("جَلَسَ", "sat"), FA)]),
       ("I said: Ḥammād ibn Salama told us…", "«Bize Hammâd b. Seleme anlattı» diye başladım.",
        [QULTU(FA), ISNAD_HADDATHANA(), NM("حَمَّادُ", "hammad-name", "fail", note=NT), BN_("raf", HM), NM("سَلَمَةَ،", "salama-name", "mi", dipt="tanith")]),
       ("He said: If only it were from your book!", "Dedi ki: «Keşke kitabından olsaydı!»",
        [Q(YA, pre="fa"), PART("لَوْ", "law", "حَرْفُ شَرْطٍ غَيْرُ جَازِمٍ، وَفِيهِ مَعْنَى التَّمَنِّي، وَجَوَابُهُ مَحْذُوفٌ: لَكَانَ أَحْسَنَ.", "لَوْ, a condition that did not come to be, with the sense of a wish; its answer is left out: «it would have been better».", "«Lev» şart edatı, cezmetmez; temennî anlamı taşır, cevabı mahzûftur: «daha iyi olurdu».", ["huruf-al-shart-fil-kafiya"]),
         KANA("كَانَ", "m", ("هُوَ", HD), cl=(" — وَالْجُمْلَةُ مَعَ جَوَابِهَا الْمَحْذُوفِ مَقُولُ الْقَوْلِ", "; the clause with its omitted answer is what is said", "; cümle, mahzûf cevabıyla birlikte mekūlü'l-kavldir")), J("مِنْ", "كِتَابِكَ،", "kitab", KHM("خَبَرِ «كَانَ»", "predicate of كَانَ", "«kâne» haberine"), enc="كَ", ref=FA)]),
       ("So I got up to bring out my book.", "Kitabımı çıkarmak için kalktım.",
        [V("قُمْتُ", "qama", "-", k="mtu", pre="fa"), LIU("لِأُخْرِجَ", "akhraja", FA, hid="أَنَا", hang=H("قُمْتُ", "I got up")), O("كِتَابِي،", "kitab", sign="ya", enc="ي", ref=FA)]),
       ("He caught hold of my robe, then said: Dictate it to me;", "Elbisemi tuttu, sonra dedi ki: «Onu bana yazdır;",
        [V("قَبَضَ", "qabada", YA, pre="fa"), J("عَلَى", "ثَوْبِي،", "thawb", H("قَبَضَ", "caught hold"), sign="ya", enc="ي", ref=FA), THUMMA(), Q(YA), V("أَمْلِهِ", "amla", "-", k="amr-ilal", enc="هِ", encref=HD, cl=MAQUL), JP("عَلَيَّ؛", "يَّ", H("أَمْلِ", "dictate"), YA)]),
       ("for I fear that I may not meet you.", "çünkü seninle bir daha karşılaşamamaktan korkuyorum.»",
        [FA_TAL(INNA_P("فَإِنِّي", "inna", "ي", YA, pre=("fa",))), V("أَخَافُ", "khafa", YA, k="u", hid="أَنَا", cl=KH_INNA), AN_M(("فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«أَخَافُ»", "in the seat of nasb, the object of «I fear»", "«أَخَافُ» fiilinin mef'ûlü olarak mahallen mansûbdur")), LA_NAFIYA(), V("أَلْقَاكَ،", "laqiya", YA, k="usalif", hid="أَنَا", enc="كَ", encref=FA)]),
       ("He said: So I dictated it to him; then I brought out my book and read to him.", "Muhammed dedi ki: «Onu kendisine yazdırdım; sonra kitabımı çıkarıp ona okudum.»",
        [Q(FA), V("أَمْلَيْتُهُ", "amla", "-", k="mtu", pre="fa", enc="هُ", encref=HD, cl=MAQUL), JP("عَلَيْهِ،", "هِ", H("أَمْلَيْتُ", "I dictated"), YA), THUMMA(), V("أَخْرَجْتُ", "akhraja", "-", k="mtu"), O("كِتَابِي،", "kitab", sign="ya", enc="ي", ref=FA), V("قَرَأْتُ", "qaraa", "-", k="mtu", pre="fa"), JP("عَلَيْهِ.", "هِ", H("قَرَأْتُ", "I read"), YA)])],
      page="33-34", vow="full",
      new={"abd-name": NP("عَبْد", "ʿAbd — ʿAbd ibn Ḥumayd (d. 249 AH), a ḥadīth master, al-Tirmidhī's teacher", "Abd — Abd b. Humeyd (ö. 249), hadis hâfızı, Tirmizî'nin hocası")},
      left=("الْحَدِيثُ الْمَرْوِيُّ قَبْلَهُ (رَقْم ٦٠)", "the ḥadīth narrated before it (no. 60), which is not copied", "ondan önce rivayet edilen hadis (no. 60); alınmamıştır"),
      more=("وَالْخَبَرُ خَبَرُ شَيْخَيْنِ، لَا حَدِيثٌ. ", "The report is about two scholars; it is not itself a ḥadīth. ", "Haber iki âlim hakkındadır; kendisi hadis değildir. "))

# ---- 5 · Ibn al-Jawzī and the visitors ------------------------------------------------------------------------------------
JZ = ("ابْنِ الْجَوْزِيِّ", "Ibn al-Jawzī", "İbnü'l-Cevzî"); ZW = ("الزُّوَّارِ", "the visitors", "ziyaretçiler")
JAWZI = {"jawzi": NP("الْجَوْزِيّ", "al-Jawzī — in the name of Abū al-Faraj Ibn al-Jawzī of Baghdad (d. 597 AH), author of «Ṣayd al-khāṭir»", "el-Cevzî — Bağdatlı Ebü'l-Ferec İbnü'l-Cevzî'nin (ö. 597) adında; «Saydü'l-hâtır»ın yazarı")}
DAFTAR = {"daftar": NN("دَفْتَر", "د ف ت ر", "a notebook, a bound book of leaves (pl. دَفَاتِر)", "defter (ç. دَفَاتِر)", 2, plural="دَفَاتِر")}
if go("zaman-ibn-al-jawzi-wa-al-zuwwar"):
    V_ = {"bara-pen": PARA("jara", {"ج": "ب"}, ismFail="بَارٍ (الْبَارِي)", ismMaful="مَبْرِيّ", majhulMazi="بُرِيَ", majhulMudari="يُبْرَى", note="نَاقِصٌ يَائِيٌّ مِنْ بَابِ ضَرَبَ: بَرَى الْقَلَمَ يَبْرِيهِ بَرْيًا."),
          "hazama-tie": PARA("kasara", {"ك": "ح", "س": "ز", "ر": "م"}, note="مِنْ بَابِ ضَرَبَ: حَزَمَ الشَّيْءَ يَحْزِمُهُ حَزْمًا، إِذَا شَدَّهُ بِحَبْلٍ.")}
    retell("zaman-ibn-al-jawzi-wa-al-zuwwar", 2, {"ar": "ابْنُ الْجَوْزِيِّ وَالزُّوَّارُ", "en": "Ibn al-Jawzī and his visitors", "tr": "İbnü'l-Cevzî ile ziyaretçileri"},
      {"ar": "عَمَلٌ سَهْلٌ لِوَقْتِ الزِّيَارَةِ", "en": "Easy work kept for visiting time", "tr": "Ziyaret vaktine ayrılan kolay işler"},
      "sayd", ("الْفَصْلُ ٧٤١، ص ٢٤٠-٢٤١", "section 741, pp. 240-241", "741. bölüm, s. 240-241"),
      ("Ibn al-Jawzī tells this of himself; here it is told of him, and much shorter: his censure of idle visits and of backbiting, and that he disliked them, kept off meetings as far as he could and cut his talk short, are left out. «He does not want them to take offence» stands for his «a coldness would fall between us». The question, the sentence on his hand and the sentence on what was ready afterwards are ours.",
       "İbnü'l-Cevzî bunu kendi ağzından anlatır; burada ondan söz edilerek ve çok kısaltılarak anlatıldı: boş ziyaretleri ve gıybeti kınaması, bunlardan hoşlanmaması, görüşmekten elinden geldiğince kaçınması ve sözü kısa tutması alınmadı. «Onların kırılmasını istemiyor» sözü, onun «araya soğukluk girerdi» sözünün yerine geçer. Soru, elinin çalıştığı cümlesi ve sonunda nelerin hazır olduğu cümlesi bize aittir."),
      [("Ibn al-Jawzī was a scholar from Baghdad, and he had many visitors.", "İbnü'l-Cevzî, Bağdatlı bir âlimdi; ziyaretçisi çoktu.",
        [M("ابْنُ", "ibn", mudaf=True), NM("الْجَوْزِيِّ", "jawzi", "mi"), K("عَالِمٌ", "alim-scholar"), J("مِنْ", "بَغْدَادَ،", "baghdad", HA("عَالِمٌ"), pos="propn", dipt="tanith"), JP("لَهُ", "هُ", HKM, JZ, pre="wa"), ML("زُوَّارٌ", "zair"), A("كَثِيرُونَ.", "kathir", "raf", ("زُوَّارٌ", "visitors", "ziyaretçiler"), sign="smp")]),
       ("They sit with him and talk much.", "Yanında oturur, uzun uzun konuşurlar.",
        [V("يَجْلِسُونَ", "jalasa", "-", k="u5"), Z("عِنْدَهُ،", "inda", H("يَجْلِسُونَ", "sit"), mudaf=False, enc="هُ", ref=JZ), V("يَتَكَلَّمُونَ", "takallama", "-", k="u5", pre="wa"), n_("كَثِيرًا.", "kathir", "nmm", "nasb")]),
       ("He said: Time is the noblest thing!", "Dedi ki: «Vakit en şerefli şeydir!»",
        [Q(JZ), M("الْوَقْتُ", "waqt"), K("أَشْرَفُ", "ashraf", mudaf=True, dipt="wasf"), I("شَيْءٍ!", "shay")]),
       ("He does not want them to take offence, and he does not want time to be lost.", "Onların kırılmasını istemiyor, vaktin boşa gitmesini de istemiyor.",
        [LA_NAFIYA(), V("يُرِيدُ", "arada", JZ, k="u"), AN_M(("فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«يُرِيدُ»", "in the seat of nasb, the object of «wants»", "«يُرِيدُ» fiilinin mef'ûlü olarak mahallen mansûbdur")), V("يَغْضَبُوا،", "ghadiba", "-", k="us5"), LA_NAFIYA(pre=("wa",)), V("يُرِيدُ", "arada", JZ, k="u"), AN_M(("فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«يُرِيدُ»", "in the seat of nasb, the object of «wants»", "«يُرِيدُ» fiilinin mef'ûlü olarak mahallen mansûbdur")), V("يَضِيعَ", "daa-lose", k="us"), F("الْوَقْتُ.", "waqt")]),
       ("What is he to do?", "Ne yapsın?", [MADHA(), V("يَفْعَلُ؟", "faala", JZ, k="u")]),
       ("He left the easy tasks for visiting time.", "Kolay işleri ziyaret vaktine bıraktı.",
        [V("تَرَكَ", "taraka", JZ), O("الْأَعْمَالَ", "amal-work"), A("السَّهْلَةَ", "sahl", "nasb", ("الْأَعْمَالَ", "the tasks", "işler")), JF("li", "وَقْتِ", "waqt", H("تَرَكَ", "left"), mudaf=True), I("الزِّيَارَةِ.", "ziyara")]),
       ("He cuts the paper, trims the pens, and ties up the notebooks.", "Kâğıt keser, kalem yontar, defterleri bağlar.",
        [V("يَقْطَعُ", "qataa", JZ, k="u"), O("الْوَرَقَ،", "waraq"), V("يَبْرِي", "bara-pen", JZ, k="uy", pre="wa"), O("الْأَقْلَامَ،", "qalam"), V("يَحْزِمُ", "hazama-tie", JZ, k="u", pre="wa"), O("الدَّفَاتِرَ.", "daftar", g=("jam-taksir",))]),
       ("His hand works while the visitors are with him.", "Ziyaretçiler yanındayken eli çalışır.",
        [M("يَدُهُ", "yad", enc="هُ", ref=JZ), V("تَعْمَلُ،", "amila", ("الْيَدِ", "the hand", "el"), k="u", hid="هِيَ", cl=KH_MUBT), HALIYA(M("الزُّوَّارُ", "zair", pre="wa")), Z("عِنْدَهُ.", "inda", HK, mudaf=False, enc="هُ", ref=JZ)]),
       ("After the visit the paper is ready, and the pen is ready!", "Ziyaretten sonra kâğıt hazır, kalem hazır!",
        [Z("بَعْدَ", "bada", ("بِـ«حَاضِرٌ»", "«ready»", "«حَاضِرٌ» haberine")), I("الزِّيَارَةِ", "ziyara"), M("الْوَرَقُ", "waraq"), K("حَاضِرٌ،", "hadir"), M("الْقَلَمُ", "qalam", pre="wa"), K("حَاضِرٌ!", "hadir")]),
       ("He said: «Lest any of my time be lost.»", "Dedi ki: «Vaktimden bir şey boşa gitmesin diye.»",
        [Q(JZ), LILA(("بِفِعْلٍ مَحْذُوفٍ: فَعَلْتُ ذَلِكَ، وَالْجُمْلَةُ مَقُولُ الْقَوْلِ", "an omitted verb, «I did that», and the clause is what is said", "mahzûf «bunu yaptım» fiiline")), V("يَضِيعَ", "daa-lose", k="usla"), F("شَيْءٌ", "shay"), J("مِنْ", "وَقْتِي.", "waqt", HA("شَيْءٌ"), sign="ya", enc="ي", ref=JZ)])],
      page="58", vnew=V_,
      new={**JAWZI, **DAFTAR,
           "bara-pen": NV("بَرَى", "ب ر ي", 1, "to trim, to sharpen (a pen, an arrow)", "yontmak, (kalem) açmak", 3),
           "hazama-tie": NV("حَزَمَ", "ح ز م", 1, "to tie up, to bind into a bundle", "bağlamak, demet yapmak", 3)},
      here={"waraq": ("paper, sheets (here); leaves", "kâğıt, yapraklar (burada); ağaç yaprağı")})

if go("zaman-nass-ibn-al-jawzi"):
    ML_MAS = lambda ar, en, tr: (" — مِنْ إِضَافَةِ الْمَصْدَرِ إِلَى " + ar, " — a maṣdar annexed to its " + en, " — masdar " + tr + " muzâftır")
    V_ = {"arsada": PARA("arsala", {"س": "ص", "ل": "د"}, note="بَابُ الْإِفْعَالِ: أَرْصَدَ لَهُ الشَّيْءَ يُرْصِدُهُ إِرْصَادًا، إِذَا أَعَدَّهُ لَهُ.")}
    received("zaman-nass-ibn-al-jawzi", 4, {"ar": "لِئَلَّا يَضِيعَ شَيْءٌ مِنْ وَقْتِي", "en": "Lest any of my time be lost", "tr": "Vaktimden bir şey boşa gitmesin diye"},
      {"ar": "مِنْ «صَيْدِ الْخَاطِرِ»", "en": "From «Ṣayd al-khāṭir»", "tr": "«Saydü'l-hâtır»dan"},
      "sayd", ("ص ١٣، مُقَدِّمَةُ الْمُحَقِّقِ، وَهِيَ تَنْقُلُ الْفَصْلَ ٧٤١ (ص ٢٤٠-٢٤١)", "p. 13, the editor's introduction, which quotes section 741 (pp. 240-241)", "s. 13, nâşirin mukaddimesi; 741. bölümden (s. 240-241) nakleder"),
      ("مِنْ «ثم أعددت» إِلَى «من وقتي»", "from «ثم أعددت» to «من وقتي»", "«ثم أعددت»den «من وقتي»ye kadar"),
      [("Then I prepared, for the times of meeting them, tasks that do not hinder talk, lest the time pass empty.", "Sonra onlarla görüşme vakitleri için, konuşmaya engel olmayan işler hazırladım; zaman boş geçmesin diye.",
        [THUMMA(), V("أَعْدَدْتُ", "aadda", "-", k="mtu"), O("أَعْمَالًا", "amal-work"), LA_NAFIYA(), V("تَمْنَعُ", "manaa", ("الْأَعْمَالِ", "the tasks", "işler"), k="u", hid="هِيَ", cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ نَعْتٌ لِـ«أَعْمَالًا»", "; the clause describes «tasks», in the seat of nasb", "; cümle «أَعْمَالًا» kelimesinin na'tı olarak mahallen mansûb")), J("مِنَ", "الْمُحَادَثَةِ", "muhadatha", H("تَمْنَعُ", "hinder")), JF("li", "أَوْقَاتِ", "waqt", H("أَعْدَدْتُ", "I prepared"), mudaf=True), I("لِقَائِهِمْ،", "liqa", enc="هِمْ", ref=ZW, note=ML_MAS("مَفْعُولِهِ", "object", "mef'ûlüne")),
         LILA(H("أَعْدَدْتُ", "I prepared")), V("يَمْضِيَ", "mada", k="usla"), F("الزَّمَانُ", "zaman"), n_("فَارِغًا،", "farigh", "hal", "nasb")]),
       ("So I made part of the readiness for meeting them the cutting of paper, the trimming of pens and the tying of notebooks;", "Kâğıt kesmeyi, kalem yontmayı ve defter bağlamayı onlarla görüşmeye hazırlığın bir parçası yaptım;",
        [V("جَعَلْتُ", "jaala", "-", k="mtu", pre="fa"), J("مِنَ", "الِاسْتِعْدَادِ", "istidad", ("بِمَحْذُوفٍ مَفْعُولٍ بِهِ ثَانٍ مُقَدَّمٍ لِـ«جَعَلْتُ»", "an omitted second object of «I made», placed first", "«جَعَلْتُ» fiilinin öne alınmış mahzûf ikinci mef'ûlüne")), JF("li", "لِقَائِهِمْ", "liqa", ("بِالْمَصْدَرِ «الِاسْتِعْدَادِ»", "the maṣdar «readiness»", "«الِاسْتِعْدَاد» masdarına"), enc="هِمْ", ref=ZW),
         O("قَطْعَ", "qat", mudaf=True, note=(" — وَهُوَ الْمَفْعُولُ الْأَوَّلُ مُؤَخَّرًا", " — the first object, placed after", " — sonraya bırakılmış birinci mef'ûl")), I("الْكَاغَدِ،", "kaghad"), T("بَرْيَ", "bary", "nasb", ("قَطْعَ", "the cutting", "kesme"), mudaf=True), I("الْأَقْلَامِ،", "qalam"), T("حَزْمَ", "hazm-tying", "nasb", ("قَطْعَ", "the cutting", "kesme"), mudaf=True), I("الدَّفَاتِرِ؛", "daftar", g=("jam-taksir",))]),
       ("for these things cannot be done without, and they need neither thought nor presence of heart;", "çünkü bunlar yapılması gereken işlerdir; ne düşünmeye ne de zihin toplamaya ihtiyaç duyarlar;",
        [FA_TAL(INNA_P("فَإِنَّ", "inna", pre=("fa",))), ISHARA_T("هَذِهِ", "hadhihi", "فِي مَحَلِّ نَصْبٍ اسْمُ إِنَّ", "in the seat of nasb as the noun of إِنَّ", "inne'nin ismi olarak mahallen mansûb", built="الْكَسْرِ", g=["inna-wa-akhawatuha"]), n_("الْأَشْيَاءَ", "shay", "badal", "nasb", of=("هَذِهِ", "these", "bunlar")),
         PART("لَا", "la-nafiya", "لَا النَّافِيَةُ لِلْجِنْسِ حَرْفُ نَفْيٍ يَعْمَلُ عَمَلَ «إِنَّ».", "The لَا that denies the whole kind; it governs as إِنَّ does.", "Cinsi nefyeden «lâ»; inne gibi amel eder.", ["la-nafiya-lil-jins"]),
         tok("بُدَّ", "budd", "noun", ["la-nafiya-lil-jins"], "اسْمُ «لَا» مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ نَصْبٍ — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ إِنَّ.", "The noun of لَا, built on fatḥa, in the seat of nasb; the clause is the predicate of إِنَّ, in the seat of raf'.", "«Lâ»nın ismi, fetha üzere mebnî, mahallen mansûb; cümle inne'nin haberi olarak mahallen merfû."),
         JP("مِنْهَا،", "هَا", ("بِمَحْذُوفٍ خَبَرِ «لَا»", "an omitted predicate of لَا", "«lâ»nın mahzûf haberine"), ("الْأَشْيَاءِ", "the things", "şeyler")), LA_NAFIYA(pre=("wa",)), V("تَحْتَاجُ", "ihtaja", ("الْأَشْيَاءِ", "the things", "şeyler"), k="u", hid="هِيَ"), J("إِلَى", "فِكْرٍ", "fikr-thought", H("تَحْتَاجُ", "need")), T("حُضُورِ", "hudur-presence", "jarr", ("فِكْرٍ", "thought", "düşünme"), mudaf=True), I("قَلْبٍ،", "qalb", note=ML_MAS("فَاعِلِهِ", "doer", "fâiline"))]),
       ("so I set them aside for the times of their visits, lest any of my time be lost.", "bu yüzden onları ziyaret vakitlerine ayırdım; vaktimden bir şey boşa gitmesin diye.",
        [V("أَرْصَدْتُهَا", "arsada", "-", k="mtu", pre="fa", enc="هَا", encref=("الْأَشْيَاءِ", "the things", "şeyler")), JF("li", "أَوْقَاتِ", "waqt", H("أَرْصَدْتُ", "I set aside"), mudaf=True), I("زِيَارَتِهِمْ،", "ziyara", enc="هِمْ", ref=ZW, note=ML_MAS("فَاعِلِهِ", "doer", "fâiline")),
         LILA(H("أَرْصَدْتُ", "I set aside")), V("يَضِيعَ", "daa-lose", k="usla"), F("شَيْءٌ", "shay"), J("مِنْ", "وَقْتِي.", "waqt", HA("شَيْءٌ"), sign="ya", enc="ي", ref=JZ)])],
      page="58", vow="none", vnew=V_,
      hoca=[("section 741 itself (p. 241) prints «أعمالًا تمنع من المحادثة», «tasks that keep one from talk», and «من المستعد للقائهم»; the editor's introduction to the same print (p. 13), whose wording we give, and Abū Ghudda have «لا تمنع» and «من الاستعداد»: we ask which is the author's own", "aynı baskının 741. bölümünde (s. 241) «أعمالًا تمنع من المحادثة», yani «konuşmaktan alıkoyan işler» ve «من المستعد للقائهم» yazılıdır; bizim aldığımız, nâşirin mukaddimesindeki nakilde (s. 13) ve Ebû Gudde'de «لا تمنع» ile «من الاستعداد» vardır: müellifin sözünün hangisi olduğunu soruyoruz")],
      new={**DAFTAR,
           "muhadatha": NN("مُحَادَثَة", "ح د ث", "talking together, conversation (maṣdar of حَادَثَ, Form III)", "karşılıklı konuşma, sohbet (حَادَثَ'nin masdarı, müfâale bâbı)", 4),
           "istidad": NN("اِسْتِعْدَاد", "ع د د", "getting ready, readiness (maṣdar of اِسْتَعَدَّ, Form X)", "hazırlanma, hazırlık (اِسْتَعَدَّ'nin masdarı, istif'âl bâbı)", 4),
           "bary": NN("بَرْي", "ب ر ي", "trimming, sharpening (maṣdar of بَرَى)", "yontma, açma (بَرَى'nın masdarı)", 4),
           "hazm-tying": NN("حَزْم", "ح ز م", "tying up, binding (maṣdar of حَزَمَ); elsewhere: firm good sense", "bağlama, demet yapma (حَزَمَ'nin masdarı); başka yerde: tedbirli olma", 4),
           "fikr-thought": NN("فِكْر", "ف ك ر", "thought, thinking", "düşünme, fikir", 3),
           "hudur-presence": NN("حُضُور", "ح ض ر", "being present (maṣdar of حَضَرَ); حُضُورُ الْقَلْبِ: presence of heart, a gathered mind", "hazır bulunma (حَضَرَ'nin masdarı); حُضُورُ الْقَلْبِ: zihnin toplu olması", 3),
           "farigh": NN("فَارِغ", "ف ر غ", "empty; free, with nothing to do (ism fāʿil of فَرَغَ)", "boş; işsiz, boşta (فَرَغَ'nin ism-i fâili)", 2),
           "arsada": NV("أَرْصَدَ", "ر ص د", 4, "to set aside, to hold ready for something (Form IV)", "ayırmak, bir şey için hazır tutmak (if'âl bâbı)", 5)})

# ---- 6 · the lamp in the night ----------------------------------------------------------------------------------------------
IB = ("إِبْرَاهِيمَ", "Ibrāhīm", "İbrâhim"); AZ = ("الْعَالِمِ", "the scholar", "âlim"); AAZ = ("عَبْدِ الْعَظِيمِ", "ʿAbd al-ʿAẓīm", "Abdülazîm")
IBR = lambda full, role, case=None, **kw: NM(full, "ibrahim", role, case, dipt="ujma", **kw)
AZIM = ("the Mighty; here in the name ʿAbd al-ʿAẓīm (al-Mundhirī, d. 656 AH)", "azametli, yüce; burada Abdülazîm (el-Münzirî, ö. 656) adında")
def LIT(p="."): return [O("ضَوْءَ", "daw", mudaf=True), I("السِّرَاجِ" + p, "siraj")]
if go("zaman-al-siraj-fi-al-layl"):
    LAYLATAN = lambda c="": Z("لَيْلَةً" + c, "layla", H("اسْتَيْقَظَ", "woke"), mudaf=False)
    retell("zaman-al-siraj-fi-al-layl", 2, {"ar": "السِّرَاجُ فِي اللَّيْلِ", "en": "The lamp in the night", "tr": "Gecedeki kandil"},
      {"ar": "جَارُ الْعَالِمِ عَبْدِ الْعَظِيمِ", "en": "The neighbour of ʿAbd al-ʿAẓīm", "tr": "Âlim Abdülazîm'in komşusu"},
      "bustan", ("ص ٧٩-٨٠", "pp. 79-80", "s. 79-80"),
      ("Ibrāhīm ibn ʿĪsā al-Murādī, al-Nawawī's shaykh, tells this of himself and of ʿAbd al-ʿAẓīm al-Mundhirī; the houses, the twelve years, the lamp, the book at his meal and the Friday prayer are his. The two nights stand for his «on any night»; the question is ours. «I have not seen anyone like him» is short for «I neither saw nor heard of anyone who strove harder than he».",
       "Bunu Nevevî'nin hocası İbrâhim b. Îsâ el-Murâdî, kendisi ve Abdülazîm el-Münzirî hakkında anlatır; evler, on iki yıl, kandil, yemekteki kitap ve cuma namazı onun sözüdür. İki gece, onun «hangi gece uyandıysam» sözünün yerine geçer; soru bize aittir. «Onun gibisini görmedim» sözü, «ondan daha çok çalışan birini ne gördüm ne duydum» sözünün kısasıdır."),
      [("Ibrāhīm was the neighbour of a scholar whose name was ʿAbd al-ʿAẓīm.", "İbrâhim, Abdülazîm adlı bir âlimin komşusuydu.",
        [IBR("إِبْرَاهِيمُ", "mubt"), K("جَارٌ", "jar"), JF("li", "عَالِمٍ", "alim-scholar", HA("جَارٌ")), M("اسْمُهُ", "ism-name", enc="هُ", ref=AZ), n_("عَبْدُ", "abd", "khabar", mudaf=True, note=(" — وَالْجُمْلَةُ فِي مَحَلِّ جَرٍّ نَعْتٌ لِـ«عَالِمٍ»", "; the sentence describes «a scholar», in the seat of jarr", "; cümle «عَالِمٍ» kelimesinin na'tı olarak mahallen mecrûr")), I("الْعَظِيمِ.", "azim")]),
       ("His house was above the scholar's house, in a school in Cairo.", "Evi, Kahire'de bir medresede, âlimin evinin üstündeydi.",
        [M("بَيْتُهُ", "bayt", enc="هُ", ref=IB), Z("فَوْقَ", "fawqa", HK), I("بَيْتِ", "bayt", mudaf=True), I("الْعَالِمِ،", "alim-scholar"), J("فِي", "مَدْرَسَةٍ", "madrasa", ("بِمَحْذُوفٍ خَبَرٍ ثَانٍ", "an omitted second predicate", "mahzûf ikinci habere")), JF("bi", "الْقَاهِرَةِ.", "qahira", HA("مَدْرَسَةٍ"), pos="propn")]),
       ("One night Ibrāhīm woke up and saw the light of the lamp in the scholar's house.", "Bir gece İbrâhim uyandı; âlimin evinde kandilin ışığını gördü.",
        [V("اسْتَيْقَظَ", "istayqaza"), IBR("إِبْرَاهِيمُ", "fail"), LAYLATAN("،"), V("رَأَى", "raa", IB, pre="fa"), LIT(""), J("فِي", "بَيْتِ", "bayt", H("رَأَى", "saw"), mudaf=True), I("الْعَالِمِ.", "alim-scholar")]),
       ("He woke up another night and saw the light of the lamp!", "Başka bir gece uyandı; yine kandilin ışığını gördü!",
        [V("اسْتَيْقَظَ", "istayqaza", IB, pre="wa"), LAYLATAN(), A("أُخْرَى،", "ukhra", "nasb", ("لَيْلَةً", "a night", "gece"), sign="maq", dipt="alif"), V("رَأَى", "raa", IB, pre="fa"), LIT("!")]),
       ("Does this scholar ever sleep?", "Bu âlim hiç uyur mu?",
        [HAL_(), V("يَنَامُ", "nama", k="u"), ISHARA_T("هَذَا", "hadha", "فِي مَحَلِّ رَفْعٍ فَاعِلٌ", "in the seat of raf' as the doer", "fâil olarak mahallen merfû", g=["fail"]), n_("الْعَالِمُ؟", "alim-scholar", "badal", "raf", of=("هَذَا", "this", "bu"))]),
       ("Twelve years passed, and the lamp was in his house!", "On iki yıl geçti; kandil hep evindeydi!",
        [V("مَرَّتِ", "marra", k="mt"), TWELVE_F("اثْنَتَا", "fail", "raf"), n_("سَنَةً،", "sana", "tamyiz", "nasb"), HALIYA(M("السِّرَاجُ", "siraj", pre="wa")), J("فِي", "بَيْتِهِ!", "bayt", HK, enc="هِ", ref=AZ)]),
       ("The scholar eats, and the book is with him.", "Âlim yemek yerken bile kitap yanındadır.",
        [V("يَأْكُلُ", "akala", k="u"), F("الْعَالِمُ،", "alim-scholar"), HALIYA(M("الْكِتَابُ", "kitab", pre="wa")), Z("عِنْدَهُ.", "inda", HK, mudaf=False, enc="هُ", ref=AZ)]),
       ("He does not go out of the school except for the Friday prayer.", "Medreseden yalnız cuma namazı için çıkar.",
        [LA_NAFIYA(), V("يَخْرُجُ", "kharaja", AZ, k="u"), J("مِنَ", "الْمَدْرَسَةِ", "madrasa", H("يَخْرُجُ", "goes out")), ILLA_HASR(), JF("li", "صَلَاةِ", "salat", H("يَخْرُجُ", "goes out"), mudaf=True), I("الْجُمُعَةِ.", "jumua")]),
       ("All his time is for knowledge.", "Bütün vakti ilim içindir.",
        [M("كُلُّ", "kull", mudaf=True), I("وَقْتِهِ", "waqt", enc="هِ", ref=AZ), JF("li", "الْعِلْمِ.", "ilm", HK)]),
       ("Ibrāhīm said: I have not seen anyone like him.", "İbrâhim dedi ki: «Onun gibisini görmedim.»",
        [Q(), IBR("إِبْرَاهِيمُ:", "fail"), MN(), V("رَأَيْتُ", "raa", "-", k="mtu", cl=MAQUL), O("أَحَدًا", "ahad"), A("مِثْلَهُ.", "mithl", "nasb", ("أَحَدًا", "anyone", "kimse"), enc="هُ", ref=AZ)])],
      page="68-69", here={"azim": AZIM},
      more=("وَتُرِكَ يَوْمُ الْخَبَرِ لِاخْتِلَافِ الْكِتَابَيْنِ فِيهِ: فَفِي الْمَصْدَرِ السَّابِعُ مِنْ شَوَّالٍ، وَعِنْدَهُ السَّادِسُ. ", "(The day of the telling is left out, for the two books differ on it: the seventh of Shawwāl in the print we use, the sixth in his.) ", "(Haberin anlatıldığı gün alınmadı; iki kitap onu farklı verir: kullandığımız baskıda Şevvâl'in yedisi, onunkinde altısı.) "))

if go("zaman-nass-al-siraj"):
    MD = ("الْمَدْرَسَةِ", "the school", "medrese"); MU_ = ("الْمُنْذِرِيِّ", "al-Mundhirī", "Münzirî")
    LA_Z = lambda pre=(): PART(_w("لَا", pre)[0], "la-nafiya", "لَا حَرْفُ نَفْيٍ زِيدَ لِتَوْكِيدِ النَّفْيِ، لَا عَمَلَ لَهُ.", "لَا is repeated to strengthen the denial; it governs nothing.", "«Lâ», nefyi pekiştirmek için tekrarlanmıştır; amel etmez.", ["la-nafiya"], pre=pre)
    received("zaman-nass-al-siraj", 4, {"ar": "ضَوْءُ السِّرَاجِ — نَصُّ النَّوَوِيِّ", "en": "The light of the lamp — al-Nawawī's text", "tr": "Kandilin ışığı — Nevevî'nin metni"},
      {"ar": "مِنْ «بُسْتَانِ الْعَارِفِينَ»", "en": "From «Bustān al-ʿārifīn»", "tr": "«Bustânü'l-ârifîn»den"},
      "bustan", ("ص ٧٩-٨٠", "pp. 79-80", "s. 79-80"), ("مِنْ «وجاورته في المدرسة» إِلَى «في العلم»، وَمَوْضِعُ الْمَتْرُوكِ مُعَلَّمٌ", "from «وجاورته في المدرسة» to «في العلم»; the place left out is marked «[…]»", "«وجاورته في المدرسة»den «في العلم»e kadar; atlanan yer «[…]» ile gösterilmiştir"),
      [("I was his neighbour in the school (he means the one in Cairo, may God guard it) for twelve years, my house above his house.", "Medresede (Kahire'dekini kastediyor; Allah orayı korusun) on iki yıl onunla komşuluk ettim; evim onun evinin üstündeydi.",
        [V("جَاوَرْتُهُ", "jawara", "-", k="mtu", pre="wa", enc="هُ", encref=MU_), J("فِي", "الْمَدْرَسَةِ،", "madrasa", H("جَاوَرْتُ", "I was neighbour")), V("يَعْنِي", "ana-mean", IB, k="uy", note=(" — وَالْكَلَامُ لِلنَّوَوِيِّ", " — al-Nawawī's own word", " — bu söz Nevevî'nindir")), JF("bi", "الْقَاهِرَةِ،", "qahira", ("بِمَحْذُوفٍ: يَعْنِي الْمَدْرَسَةَ الَّتِي بِالْقَاهِرَةِ", "something omitted: «the school that is in Cairo»", "mahzûfa: «Kahire'deki medreseyi»"), pos="propn"),
         V("حَمَاهَا", "hama-protect", k="ma", enc="هَا", encref=("الْقَاهِرَةِ", "Cairo", "Kahire"), cl=(" — وَالْجُمْلَةُ دُعَائِيَّةٌ مُعْتَرِضَةٌ لَا مَحَلَّ لَهَا", "; the clause is a prayer set in between, with no seat", "; cümle ara cümlesidir (duâ), i'râbdan mahalli yoktur")), ALLAH_FAIL("،"),
         M("بَيْتِي", "bayt", sign="ya", enc="ي", ref=IB), Z("فَوْقَ", "fawqa", HK), I("بَيْتِهِ،", "bayt", enc="هِ", ref=MU_, note=(" — وَجُمْلَةُ «بَيْتِي فَوْقَ بَيْتِهِ» فِي مَحَلِّ نَصْبٍ حَالٌ", "; the sentence «my house above his house» is a ḥāl, in the seat of nasb", "; «evim evinin üstünde» cümlesi hâl olarak mahallen mansûb")),
         [fix_(t, NAIB_ZARF) if k == 0 else t for k, t in enumerate(TWELVE_F("اثْنَتَيْ", "zarf", "nasb", note=(" — مُتَعَلِّقٌ بِـ«جَاوَرْتُ»", "; it hangs on «I was neighbour»", "; «جَاوَرْتُ» fiiline müteallik")))], n_("سَنَةً،", "sana", "tamyiz", "nasb")]),
       ("I never woke on any night, at any hour of the night, but I found the lamp's light in his house, and he was busy with knowledge.", "Gecelerin hiçbirinde, gecenin hiçbir saatinde uyanmadım ki evinde kandilin ışığını görmeyeyim; o da ilimle meşgul oluyordu.",
        [LAM_J(pre=("fa",)), V("أَسْتَيْقِظْ", "istayqaza", IB, k="uj", hid="أَنَا"), J("فِي", "لَيْلَةٍ", "layla", H("أَسْتَيْقِظْ", "woke")), J("مِنَ", "اللَّيَالِي", "layla", HA("لَيْلَةٍ"), sign="manqy", g=("jam-taksir",)), J("فِي", "سَاعَةٍ", "saa-hour", H("أَسْتَيْقِظْ", "woke")), J("مِنْ", "سَاعَاتِ", "saa-hour", HA("سَاعَةٍ"), mudaf=True, g=("jam-muannath-salim",)), I("اللَّيْلِ", "layl"), ILLA_HASR(),
         V("وَجَدْتُ", "wajada", "-", k="mtu", cl=HAL_J(("أَنَا", "the «I» of «woke»", "«uyandım»daki «ben»den"))), O("ضَوْءَ", "daw", mudaf=True), I("السِّرَاجِ", "siraj"), J("فِي", "بَيْتِهِ", "bayt", H("وَجَدْتُ", "I found"), enc="هِ", ref=MU_), HALIYA(P("هُوَ", "huwa", MU_, pre="wa")), K("مُشْتَغِلٌ", "mushtaghil"), JF("bi", "الْعِلْمِ،", "ilm", ("بِـ«مُشْتَغِلٌ»", "«busy»", "«مُشْتَغِلٌ» kelimesine"))]),
       ("Even while he was eating, with the book and the books beside him, he was busy with them. […]", "Yemek yerken bile kitap, kitaplar yanında dururdu; onlarla meşgul olurdu. […]",
        [PART("وَحَتَّى", "hatta", "حَرْفُ ابْتِدَاءٍ يُفِيدُ الْغَايَةَ، لَا مَحَلَّ لَهُ.", "حَتَّى «even» opens a new clause and marks how far it went; it has no seat.", "«Hattâ» ibtidâ harfi; gâye bildirir, mahalli yoktur.", ["ila-hatta-fi-wal-ba-fil-kafiya"], pre=("wa",)), KANA("كَانَ", "m", ("هُوَ", MU_)), J("فِي", "حَالِ", "hal-state", ("بِـ«يَشْتَغِلُ»", "«busy»", "«يَشْتَغِلُ» fiiline"), mudaf=True), I("الْأَكْلِ،", "akl"),
         HALIYA(M("الْكِتَابُ", "kitab", pre="wa")), T("الْكُتُبُ", "kitab", "raf", ("الْكِتَابُ", "the book", "kitap"), g=("jam-taksir",)), Z("عِنْدَهُ،", "inda", HK, mudaf=False, enc="هُ", ref=MU_), V("يَشْتَغِلُ", "ishtaghala", MU_, k="u", cl=KH_KANA), GAP_(JP("فِيهَا", "هَا", H("يَشْتَغِلُ", "busy"), ("الْكُتُبِ", "the books", "kitaplar")))]),
       ("He did not go out of the school, not for condolence nor for congratulation nor for an outing nor for anything else, except for the Friday prayer;", "Medreseden ne taziye ne tebrik ne gezinti ne de başka bir şey için çıkardı; yalnız cuma namazına çıkardı;",
        [KANA("وَكَانَ", "m", ("هُوَ", MU_), pre=("wa",)), LA_NAFIYA(), V("يَخْرُجُ", "kharaja", MU_, k="u", cl=KH_KANA), J("مِنَ", "الْمَدْرَسَةِ،", "madrasa", H("يَخْرُجُ", "go out")), LA_Z(), JF("li", "عَزَاءٍ", "aza", H("يَخْرُجُ", "go out")), LA_Z(("wa",)), JF("li", "هَنَاءٍ", "hana-joy", H("يَخْرُجُ", "go out")), LA_Z(("wa",)), JF("li", "فُرْجَةٍ", "furja", H("يَخْرُجُ", "go out")), LA_Z(("wa",)), JF("li", "غَيْرِ", "ghayr", H("يَخْرُجُ", "go out"), mudaf=True),
         ISHARA_T("ذَلِكَ", "dhalika", "فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ", "in the seat of jarr, the second term", "muzâfun ileyh olarak mahallen mecrûr", built="الْفَتْحِ", p="،", g=["idafa-definiteness"]), ILLA_HASR(), JF("li", "صَلَاةِ", "salat", H("يَخْرُجُ", "go out"), mudaf=True), I("الْجُمُعَةِ،", "jumua")]),
       ("rather he filled his times with knowledge.", "aksine bütün vakitlerini ilimle doldururdu.",
        [PART("بَلْ", "bal", "حَرْفُ إِضْرَابٍ وَابْتِدَاءٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "بَلْ «rather» turns from what went before and opens a new clause.", "«Bel» idrâb ve ibtidâ harfi: «aksine».", ["atf-nasaq"]), V("يَسْتَغْرِقُ", "istaghraqa", MU_, k="u"), O("الْأَوْقَاتَ", "waqt", g=("jam-taksir",)), J("فِي", "الْعِلْمِ.", "ilm", H("يَسْتَغْرِقُ", "filled"))])],
      page="68-69", vow="bare", corr=[("اثني", "اثْنَتَيْ"), ("عشر", "عَشْرَةَ"), ("لفرجه", "لِفُرْجَةٍ")],
      witness=("قَاعِدَةُ الْعَدَدِ وَالرَّسْمِ: الْمَعْدُودُ «سَنَة» مُؤَنَّثٌ، وَكَذَلِكَ هِيَ «اثْنَتَيْ عَشْرَةَ» وَ«لِفُرْجَةٍ» فِي نَقْلِ عَبْدِ الْفَتَّاحِ أَبُو غُدَّةَ", "the rule of number and spelling (the counted «سنة» is feminine), and Abū Ghudda's quotation of the same passage, which has «اثنتي عشرة» and «لفرجة»", "sayı ve imlâ kaidesi (sayılan «سنة» müennestir) ile Ebû Gudde'nin aynı pasajı naklederken yazdığı «اثنتي عشرة» ve «لفرجة»"),
      more=("وَكُتِبَتْ هَمْزَةُ «أَسْتَيْقِظْ»، وَفِي النَّصِّ «استيقظ». ", "(The hamza of «أَسْتَيْقِظْ» is written; the e-text has «استيقظ».) ", "(«أَسْتَيْقِظْ» kelimesinin hemzesi yazılmıştır; elektronik metinde «استيقظ»dır.) "),
      left=("ثَنَاءُ إِبْرَاهِيمَ عَلَى عِلْمِهِ («وذكر من تحقيقه …») وَيَوْمُ الْخَبَرِ", "Ibrāhīm's praise of his learning («وذكر من تحقيقه …») and the day of the telling", "İbrâhim'in onun ilmini övmesi («وذكر من تحقيقه …») ve haberin anlatıldığı gün"),
      hoca=[("«وحتى كان في حال الأكل»: we read «even» with يَشْتَغِلُ as the predicate of كَانَ", "«وحتى كان في حال الأكل»: «hattâ»yı «bile» diye, «يَشْتَغِلُ»yü de kâne'nin haberi olarak okuduk"), ("a report of one man's zeal, not a pattern for a child's sleep", "bir âlimin gayretine dair haberdir; çocuğun uykusuna ölçü değildir")],
      new={"hana-joy": NN("هَنَاء", "ه ن أ", "congratulation, wishing joy", "tebrik, kutlama", 4), "furja": NN("فُرْجَة", "ف ر ج", "an outing, going out to look and enjoy", "gezinti, seyre çıkma", 5)},
      here={"aza": ("condolence, comforting the bereaved", "taziye, başsağlığı")})
