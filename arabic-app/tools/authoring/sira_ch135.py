"""al-Nadwī, al-Sīra al-Nabawiyya — chapter 135: «في بيت خديجة رضي الله عنها» (3), Shamela pp. 172–173, printed pp. 181–182: the end of the
section — what Khadīja knew of the Prophet's character, why she was sure no devil or jinn had touched him, and her words «كلّا! والله ما
يخزيك الله أبدا …» (ʿĀʾisha's ḥadīth of the first revelation). «وكانت من أعرف الناس …» to «… وتعين على نوائب الحق». v373-SRC, round 7."""
from sira_common import *
from sira_ch134 import KANAT, KHK, KH

N_ = 135
TITLE = {"ar": "فِي بَيْتِ خَدِيجَةَ رَضِيَ اللهُ عَنْهَا (٣)",
         "en": "In the House of Khadīja (may Allah be pleased with her) (3)",
         "tr": "Hz. Hatice'nin Evinde (radıyallâhu anhâ) (3)"}
META = {"pages": "181–182", "en": "Khadīja knew the Prophet's character better than anyone, from living with him; she had seen in it what showed him a man granted success and help from Allah, and that such a man could not be touched by a devil or the jinn; so she said with trust and force: «No, by Allah, Allah will never disgrace you …» (s1–s7)",
        "tr": "Hz. Hatice, onunla yaşadığı için Peygamber'in ahlâkını herkesten iyi bilirdi; onda Allah'ın başarı ve yardım verdiği bir adam olduğunu ve böyle birine şeytanın ya da cinnin ilişemeyeceğini görmüştü; bu yüzden güven ve kuvvetle: «Hayır, vallahi Allah seni asla rezil etmez …» dedi (s1–s7)"}
NB = ("النَّبِيِّ", "the Prophet", "Peygamber")
MN = ("«مَنْ»", "«whoever»", "«men»")
HOCA = [("ch. 135 s1: «وَكَانَتْ مِنْ أَعْرَفِ النَّاسِ بِأَخْلَاقِ …» — «مِنْ أَعْرَفِ النَّاسِ» read as the predicate of «كَانَ» (the phrase hanging on an omitted khabar), «بِأَخْلَاقِ» and «لِمَكَانِهَا» both on the elative «أَعْرَفِ»",
         "Bölüm 135 s1: «ve kânet min a'rafi'n-nâsi bi-ahlâki …» — «min a'rafi'n-nâs» kâne'nin haberi (mahzûf habere müteallik), «bi-ahlâk» ve «li-mekânihâ» ikisi de ism-i tafdîl «a'raf»a müteallik okundu"),
        ("ch. 135 s2: «مِنْ أَخْلَاقِ … وَشَمَائِلِهِ» read as explaining «مَا» (a ḥāl put before it); «الْمُصْطَفَى» and «الْمَرْضِيُّ» read as further adjectives of «الرَّجُلُ» (second and third predicates of «أَنَّ» are also read)",
         "Bölüm 135 s2: «min ahlâki … ve şemâilihî» «mâ»yı açıklayan, önüne geçmiş hâl okundu; «el-mustafâ» ve «el-merdıyy» «er-racül»ün sıfatları (enne'nin ikinci, üçüncü haberleri de okunur)"),
        ("ch. 135 s3: «مَنْ كَانَتْ هٰذِهِ أَخْلَاقَهُ» — «هٰذِهِ» read as the noun of «كَانَ» and «أَخْلَاقَهُ» its predicate (the demonstrative the more definite); «أَخْلَاقُهُ» in raf' as a delayed noun with «هٰذِهِ» the predicate put first is also read",
         "Bölüm 135 s3: «men kânet hâzihî ahlâkahû» — «hâzihî» kâne'nin ismi, «ahlâkahû» haberi okundu (işaret ismi daha marife); «ahlâkuhû» ref ile sonraya kalmış isim, «hâzihî» öne geçmiş haber okunuşu da var"),
        ("ch. 135 s3: «لَا يُخَافُ عَلَيْهِ لَمَّةٌ …» read in the passive, «لَمَّةٌ» its deputy doer and «أَنْ يَكُونَ …» conjoined to it — the e-text is unvowelled here",
         "Bölüm 135 s3: «lâ yuhâfu aleyhi lemmetün …» meçhul okundu, «lemmetün» nâib-i fâil, «en yekûne …» ona ma'tûf — e-metin burada harekesizdir"),
        ("ch. 135 s6–s7: Khadīja's words «كَلَّا! وَاللهِ مَا يُخْزِيكَ اللهُ أَبَدًا، إِنَّكَ لَتَصِلُ الرَّحِمَ …» are those of ʿĀʾisha's ḥadīth of the first revelation (al-Bukhārī no. 3, Muslim no. 160); the print's footnote sends the reader to its takhrīj on p. 180 — TO BE CHECKED",
         "Bölüm 135 s6–s7: Hz. Hatice'nin «kellâ! vallâhi mâ yuhzîkellâhu ebedâ, inneke le-tasılu'r-rahim …» sözleri Hz. Âişe'nin ilk vahiy hadisinindir (Buhârî no. 3, Müslim no. 160); baskının dipnotu tahrîci için s. 180'e gönderir — KONTROL EDİLECEK"),
        ("ch. 135 s7: «وَتَكْسِبُ الْمَعْدُومَ» — read تَكْسِبُ (you earn for the destitute what they lack); تُكْسِبُ (you give the destitute) is also read", "Bölüm 135 s7: «ve teksibü'l-ma'dûm» — teksibü okundu (yoksula bulamadığını kazandırırsın); tuksibü (yoksula verirsin) de okunur")]
LEFT = [("ch. 135: the next section «[بين يدي ورقة بن نوفل:]» (the editor's bracketed heading, p. 182) — Khadīja takes the Prophet to Waraqa", "Bölüm 135: sonraki kısım «[بين يدي ورقة بن نوفل:]» (naşirin köşeli parantezli başlığı, s. 182) — Hz. Hatice Peygamber'i Varaka'ya götürür")]
ANNA_MASDAR = ("، وَ«أَنَّ» وَمَا بَعْدَهَا فِي تَأْوِيلِ مَصْدَرٍ مَعْطُوفٍ عَلَى الْمَصْدَرِ قَبْلَهُ (مَفْعُولِ «يُؤَكِّدُ»)", "; with what follows it makes a maṣdar conjoined to the one before (the object of «shows»)", "; sonrasıyla birlikte öncekine (yüekkidü'nün mef'ûlüne) ma'tûf te'vîlî masdar")
S = [
 SEN(1, "She was among those who knew the character of the Messenger of Allah (peace and blessings be upon him) best, from her place with him, her life with him and her knowledge of his private and public life;",
     "Hz. Hatice, onun yanındaki yeri, onunla birlikte yaşaması, gizli ve açık hâllerine vâkıf olması sebebiyle Resûlullah'ın (sallallâhu aleyhi ve sellem) ahlâkını en iyi bilenlerdendi;",
 [KANAT(),
  T("مِنْ", "min", "prep", ["huruf-jarr"], "حَرْفُ جَرٍّ لِلتَّبْعِيضِ.", "A jarr letter «(one) of».", "Teb'îz bildiren cer harfi «-den»."),
  T("أَعْرَفِ", "araf-knowing", "noun", ["huruf-jarr", "ism-tafdil", "kana-wa-akhawatuha"], "اسْمُ تَفْضِيلٍ مَجْرُورٌ بِـ«مِنْ» وَعَلَامَةُ جَرِّهِ الْكَسْرَةُ لِإِضَافَتِهِ، مُضَافٌ" + J("بِمَحْذُوفٍ خَبَرِ «كَانَ»") + ".",
    "An elative «who know best», in jarr after min (the kasra, since it is annexed), annexed — the phrase hangs on an omitted predicate of kāna.", "İsm-i tafdîl «en iyi bilen», «min» ile mecrûr (muzâf olduğu için kesreyle), muzâf — câr-mecrûr kâne'nin mahzûf haberine müteallik."),
  MI("النَّاسِ", "nas", "people", "insanlar"),
  T("بِأَخْلَاقِ", "bi", "prep", ["huruf-jarr", "jam-taksir"], "الْبَاءُ حَرْفُ جَرٍّ، وَأَخْلَاقِ مَجْرُورٌ بِالْبَاءِ وَعَلَامَةُ جَرِّهِ الْكَسْرَةُ، مُضَافٌ — جَمْعُ خُلُقٍ" + J("بِـ«أَعْرَفِ»") + ".",
    "The ba, a jarr letter; «the character (manners)» — the plural of khuluq — in jarr, annexed; the phrase hangs on «who know best».", "Bâ cer harfi; «ahlâk» («hulk»un çoğulu) mecrûr, muzâf — câr-mecrûr «a'raf»a müteallik.", pre=("bi",), s="khuluq", spos="noun"),
  MI("رَسُولِ", "rasul", "the Messenger", "Resûl", note=("، مُضَافٌ", ", annexed", ", muzâf")),
  ALLAH_J(), *SAW(),
  T("لِمَكَانِهَا", "li", "prep", ["huruf-jarr", "al-bariz-al-muttasil"], "اللَّامُ حَرْفُ جَرٍّ لِلتَّعْلِيلِ، وَمَكَانِ مَجْرُورٌ بِاللَّامِ وَعَلَامَةُ جَرِّهِ الْكَسْرَةُ، مُضَافٌ، وَهَا ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ" + J("بِـ«أَعْرَفِ»") + ".",
    "The lam of cause, a jarr letter; «place» in jarr, annexed to «her» — the phrase hangs on «who know best»: «because of her place».", "Ta'lîl lâmı, cer harfi; «mekân» mecrûr, «hâ» zamirine muzâf — câr-mecrûr «a'raf»a müteallik: «yeri sebebiyle».",
    pre=("li",), enc="هَا", s="makan", spos="noun"),
  JP("مِنْهُ", "min", "هُ", ("مَكَانِهَا", "her place", "mekânı"), NB, "with him", "onun yanında", p="،"),
  ATF("وَعِشْرَتِهَا", "ishra", ("مَكَانِهَا", "her place", "mekânı"), "jarr", "her life together", "birlikte yaşaması", enc="هَا"),
  JP("لَهُ", "li", "هُ", ("عِشْرَتِهَا", "her life together", "işreti"), NB, "with him", "onunla", p="،"),
  ATF("وَاطِّلَاعِهَا", "ittila", ("مَكَانِهَا", "her place", "mekânı"), "jarr", "her knowledge", "vâkıf olması", enc="هَا"),
  P_("عَلَى", "ala", "of", "-e"),
  MJ("السِّرِّ", "sirr", "عَلَى", ("بِـ«اطِّلَاعِهَا»", "«her knowledge»", "«ıttılâ»ya"), "the private (life)", ("gizli hâl", "alâ")),
  ATF("وَالْعَلَانِيَةِ", "alaniya", ("السِّرِّ", "the private", "gizli"), "jarr", "and the public", "ve açık hâl", p="،")]),
 SEN(2, "and she had seen in the character and the qualities of the Messenger of Allah (peace and blessings be upon him) what showed that he was the man granted success and help from Allah, chosen from His creation, well-pleasing in his life and conduct;",
     "Resûlullah'ın (sallallâhu aleyhi ve sellem) ahlâkında ve şemâilinde, onun Allah'tan başarı ve yardım görmüş, yarattıkları arasından seçilmiş, hayatı ve gidişatı beğenilmiş adam olduğunu gösteren şeyler görmüştü;",
 [T("وَقَدْ", "qad", "part", ["qad-harf", "atf-nasaq"], "الْوَاوُ عَاطِفَةٌ، وَقَدْ حَرْفُ تَحْقِيقٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "The waw conjoins; قَدْ, a particle of realisation (with the past: «had»).", "Vâv atıf; «kad» tahkîk harfi (mâzî ile: «-mişti»).", pre=("wa",)),
  T("رَأَتْ", "raa", "verb", ["naqis-verbs", "mahmuz-verbs"], "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ الْمُقَدَّرِ عَلَى الْأَلِفِ الْمَحْذُوفَةِ لِالْتِقَاءِ السَّاكِنَيْنِ، وَالتَّاءُ لِلتَّأْنِيثِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هِيَ، يَعُودُ عَلَى خَدِيجَةَ.",
    "A past verb «she saw», built on a fatḥa estimated on the alif dropped before the ta (رَأَى); the ta of the feminine; its doer the hidden «she» (Khadīja).", "Mâzî «gördü», tâdan önce düşen elif (reâ) üzerinde takdîrî fetha üzere mebnî; te'nîs tâsı; fâili gizli «hiye» (Hatice)."),
  T("مِنْ", "min", "prep", ["huruf-jarr"], "حَرْفُ جَرٍّ لِبَيَانِ الْجِنْسِ.", "A jarr letter explaining what kind («in, of»).", "Beyân-ı cins bildiren cer harfi."),
  MJ("أَخْلَاقِ", "khuluq", "مِنْ", ("بِمَحْذُوفٍ حَالٍ مِنْ «مَا» مُقَدَّمٍ عَلَيْهِ", "an omitted ḥāl of «what», put before it", "«mâ»dan öne geçmiş mahzûf hâle"), "the character", ("ahlâk", "min"), mudaf=True),
  MI("رَسُولِ", "rasul", "the Messenger", "Resûl", note=("، مُضَافٌ", ", annexed", ", muzâf")),
  ALLAH_J(), *SAW(),
  ATF("وَشَمَائِلِهِ", "shamail", ("أَخْلَاقِ", "the character", "ahlâk"), "jarr", "his qualities", "şemâili", enc="هِ",
      note=(" — جَمْعٌ عَلَى صِيغَةِ مُنْتَهَى الْجُمُوعِ، وَجُرَّ بِالْكَسْرَةِ لِإِضَافَتِهِ", " — a plural on the furthest pattern, in jarr by the kasra because it is annexed", " — müntehe'l-cumû' vezninde çoğul, muzâf olduğu için kesreyle mecrûr")),
  T("مَا", "ma-mawsula", "pron", ["ism-mawsul", "maful-bihi"], "اسْمٌ مَوْصُولٌ بِمَعْنَى «الَّذِي» مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«رَأَتْ».", "«What» (= that which), a relative noun, built, in the seat of nasb as the object of «she saw».", "«Mâ» («ellezî» anlamında) ism-i mevsûl, mebnî, «raet»in mef'ûlü, mahallen mansûb."),
  T("يُؤَكِّدُ", "akkada", "verb", ["form-ii-verbs", "mahmuz-verbs", "mudari-marfu"], "فِعْلٌ مُضَارِعٌ مَرْفُوعٌ بِالضَّمَّةِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى «مَا» — وَالْجُمْلَةُ صِلَةُ «مَا» لَا مَحَلَّ لَهَا.",
    "A present verb in raf' «shows, confirms»; its doer the hidden «it» (mā) — the ṣila of mā, with no seat.", "Merfû muzâri «teyit eder»; fâili gizli «hüve» («mâ») — «mâ»nın sılası, mahalli yoktur."),
  T("أَنَّهُ", "anna", "part", ["inna-wa-akhawatuha", "mawadi-fath-anna", "al-bariz-al-muttasil"], "حَرْفُ تَوْكِيدٍ وَنَصْبٍ، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ نَصْبٍ اسْمُ «أَنَّ»، يَعُودُ عَلَى النَّبِيِّ — وَ«أَنَّ» وَمَا بَعْدَهَا فِي تَأْوِيلِ مَصْدَرٍ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«يُؤَكِّدُ».",
    "أَنَّ «that», a particle of emphasis; «he» (the Prophet) its noun — with what follows it makes a maṣdar, the object of «shows».", "«Enne» te'kîd ve nasb harfi; zamir (Peygamber) ismi — sonrasıyla birlikte «yüekkidü»nün mef'ûlü olan te'vîlî masdar.", enc="هُ"),
  T("الرَّجُلُ", "rajul", "noun", ["inna-wa-akhawatuha"], "خَبَرُ «أَنَّ» مَرْفُوعٌ بِالضَّمَّةِ.", "The predicate of anna, in raf': «the man».", "Enne'nin haberi, merfû: «adam»."),
  NA("الْمُوَفَّقُ", "muwaffaq", "الرَّجُلُ", "raf", ("the man", "granted success"), ("adam", "muvaffak")),
  ATF("وَالْمُؤَيَّدُ", "muayyad", ("الْمُوَفَّقُ", "granted success", "muvaffak"), "raf", "and helped", "ve desteklenmiş"),
  T("مِنَ", "min", "prep", ["huruf-jarr"], "حَرْفُ جَرٍّ لِابْتِدَاءِ الْغَايَةِ، وَحُرِّكَ بِالْفَتْحِ لِالْتِقَاءِ السَّاكِنَيْنِ.", "A jarr letter «from», given fatḥa before the article.", "Cer harfi «-den», iki sâkin buluştuğu için fetha aldı."),
  T("اللهِ", "allah", "propn", ["huruf-jarr"], "لَفْظُ الْجَلَالَةِ مَجْرُورٌ بِـ«مِنْ» وَعَلَامَةُ جَرِّهِ الْكَسْرَةُ" + J("بِـ«الْمُوَفَّقُ» وَ«الْمُؤَيَّدُ» عَلَى التَّنَازُعِ") + ".",
    "The name of Allah, in jarr after min — the phrase hangs on «granted success» and «helped» (both reach for it).", "Lafza-i celâl, «min» ile mecrûr — câr-mecrûr tenâzu' yoluyla «el-muvaffak» ve «el-müeyyed»e müteallik.", p="،"),
  T("الْمُصْطَفَى", "mustafa", "noun", ["naat-sifa", "ism-maqsur-manqus"], "نَعْتٌ ثَانٍ لِـ«الرَّجُلُ» مَرْفُوعٌ بِالضَّمَّةِ الْمُقَدَّرَةِ عَلَى الْأَلِفِ لِلتَّعَذُّرِ.",
    "A second adjective of «the man», in raf' by a ḍamma estimated on the alif: «the chosen».", "«er-Racül»ün ikinci sıfatı, elif üzerinde takdîrî dammeyle merfû: «seçilmiş»."),
  T("مِنْ", "min", "prep", ["huruf-jarr"], "حَرْفُ جَرٍّ.", "A jarr letter «from (among)».", "Cer harfi «arasından»."),
  MJ("خَلْقِهِ", "khalq", "مِنْ", ("بِـ«الْمُصْطَفَى»", "«the chosen»", "«el-mustafâ»ya"), "His creation", ("yarattıkları", "min"), enc="هِ", extra=("، يَعُودُ عَلَى اللهِ", " (Allah)", " (Allah)"), p="،"),
  T("الْمَرْضِيُّ", "mardi", "noun", ["naat-sifa", "ism-maful"], "نَعْتٌ ثَالِثٌ لِـ«الرَّجُلُ» مَرْفُوعٌ بِالضَّمَّةِ.", "A third adjective of «the man», in raf': «well-pleasing».", "«er-Racül»ün üçüncü sıfatı, merfû: «beğenilmiş»."),
  P_("فِي", "fi", "in", "-de"),
  MJ("سِيرَتِهِ", "sira", "فِي", ("بِـ«الْمَرْضِيُّ»", "«well-pleasing»", "«el-merdıyy»e"), "his life", ("hayatı", "fî"), enc="هِ"),
  ATF("وَسُلُوكِهِ", "suluk", ("سِيرَتِهِ", "his life", "hayatı"), "jarr", "his conduct", "gidişatı", enc="هِ", p="،")]),
 SEN(3, "and that one whose character and life were these could not be feared to suffer a touch of the devil, or to have a touch of the jinn,",
     "ve ahlâkı ve hayatı bu olan birine şeytandan bir ilişme ya da cinden bir çarpma olacağından korkulmaz;",
 [T("وَأَنَّ", "anna", "part", ["inna-wa-akhawatuha", "mawadi-fath-anna", "atf-nasaq"], "الْوَاوُ عَاطِفَةٌ، وَأَنَّ حَرْفُ تَوْكِيدٍ وَنَصْبٍ مَبْنِيٌّ عَلَى الْفَتْحِ" + ANNA_MASDAR[0] + ".",
    "The waw conjoins; أَنَّ «that», a particle of emphasis" + ANNA_MASDAR[1] + ".", "Vâv atıf; «enne» te'kîd ve nasb harfi" + ANNA_MASDAR[2] + ".", pre=("wa",)),
  T("مَنْ", "man-mawsula", "pron", ["ism-mawsul", "inna-wa-akhawatuha"], "اسْمٌ مَوْصُولٌ بِمَعْنَى «الَّذِي» مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ اسْمُ «أَنَّ».", "«Whoever» (= the one who), a relative noun, built, in the seat of nasb as the noun of anna.", "«Men» («ellezî» anlamında) ism-i mevsûl, mebnî, enne'nin ismi, mahallen mansûb."),
  T("كَانَتْ", "kana", "verb", ["kana-wa-akhawatuha", "hollow-verbs"], "فِعْلٌ مَاضٍ نَاقِصٌ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالتَّاءُ لِلتَّأْنِيثِ — وَالْجُمْلَةُ صِلَةُ «مَنْ» لَا مَحَلَّ لَهَا.", "The defective past verb «were», the ta of the feminine — the clause is the ṣila of man, with no seat.", "Nâkıs mâzî «idi», te'nîs tâsı — cümle «men»in sılası, mahalli yoktur."),
  T("هٰذِهِ", "hadhihi", "pron", ["asma-al-ishara-wa-sighuha", "kana-wa-akhawatuha"], "اسْمُ إِشَارَةٍ مَبْنِيٌّ عَلَى الْكَسْرِ فِي مَحَلِّ رَفْعٍ اسْمُ «كَانَ».", "«These», a demonstrative, built on kasra, in the seat of raf' as the noun of kāna.", "«Hâzihî» işaret ismi, kesre üzere mebnî, kâne'nin ismi, mahallen merfû."),
  T("أَخْلَاقَهُ", "khuluq", "noun", ["kana-wa-akhawatuha", "jam-taksir", "al-bariz-al-muttasil"], "خَبَرُ «كَانَ» مَنْصُوبٌ بِالْفَتْحَةِ، مُضَافٌ، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ يَعُودُ عَلَى «مَنْ» — وَهُوَ الْعَائِدُ.",
    "The predicate of kāna, in nasb, annexed to «his» (whoever — the returning pronoun): «his character».", "Kâne'nin haberi, mansûb, zamire («men»e döner, âid) muzâf: «ahlâkı».", enc="هُ"),
  ATF("وَسِيرَتَهُ", "sira", ("أَخْلَاقَهُ", "his character", "ahlâkı"), "nasb", "his life", "hayatı", enc="هُ", p="،"),
  T("لَا", "la-nafiya", "part", ["la-nafiya"], "حَرْفُ نَفْيٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا عَمَلَ لَهُ.", "لَا «not», a negation that governs nothing.", "«Lâ» nefy harfi, amel etmez."),
  T("يُخَافُ", "khafa", "verb", ["hollow-verbs", "naib-al-fail", "al-majhul-fil-kafiya", "inna-wa-akhawatuha"], "فِعْلٌ مُضَارِعٌ مَبْنِيٌّ لِلْمَجْهُولِ مَرْفُوعٌ بِالضَّمَّةِ، وَنَائِبُ فَاعِلِهِ بَعْدَهُ — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ «أَنَّ».",
    "A present verb in the passive, in raf' «is feared»; its deputy doer follows — the clause is the predicate of anna.", "Meçhul muzâri, merfû «korkulur»; nâib-i fâili sonra gelir — cümle enne'nin haberi, mahallen merfû."),
  JP("عَلَيْهِ", "ala", "هِ", ("يُخَافُ", "is feared", "yuhâfu"), MN, "for him", "onun için"),
  T("لَمَّةٌ", "lamma-touch", "noun", ["naib-al-fail"], "نَائِبُ فَاعِلٍ مَرْفُوعٌ بِالضَّمَّةِ.", "The deputy doer, in raf': «a touch, a visitation».", "Nâib-i fâil, merfû: «ilişme, dokunuş»."),
  T("مِنَ", "min", "prep", ["huruf-jarr"], "حَرْفُ جَرٍّ لِابْتِدَاءِ الْغَايَةِ، وَحُرِّكَ بِالْفَتْحِ لِالْتِقَاءِ السَّاكِنَيْنِ.", "A jarr letter «from», given fatḥa before the article.", "Cer harfi «-den», iki sâkin buluştuğu için fetha aldı."),
  MJ("الشَّيْطَانِ", "shaytan", "مِنْ", ("بِمَحْذُوفٍ نَعْتٍ لِـ«لَمَّةٌ»", "an omitted adjective of «a touch»", "«lemmetün»ün mahzûf na'tına"), "the devil", ("şeytan", "min"), p="،"),
  T("أَوْ", "aw", "part", ["atf-nasaq", "aw-imma-am-la-bal-lakin-fil-kafiya"], "حَرْفُ عَطْفٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "أَوْ «or», a conjunction.", "«Ev» atıf harfi «ya da»."),
  T("أَنْ", "an-masdariyya", "part", ["an-masdariyya", "nawasib-wa-jawazim-al-mudari"], "حَرْفٌ مَصْدَرِيٌّ وَنَصْبٍ مَبْنِيٌّ عَلَى السُّكُونِ — وَالْمَصْدَرُ الْمُؤَوَّلُ «أَنْ يَكُونَ …» مَعْطُوفٌ عَلَى «لَمَّةٌ» فِي مَحَلِّ رَفْعٍ.",
    "The maṣdar-making أَنْ, which puts the verb in nasb — the maṣdar «that there be …» is conjoined to «a touch», in the seat of raf'.", "Masdar ve nasb harfi «en» — «en yekûne …» te'vîlî masdarı «lemmetün»e ma'tûf, mahallen merfû."),
  T("يَكُونَ", "kana", "verb", ["kana-wa-akhawatuha", "hollow-verbs", "nawasib-wa-jawazim-al-mudari"], "فِعْلٌ مُضَارِعٌ نَاقِصٌ مَنْصُوبٌ بِـ«أَنْ» وَعَلَامَةُ نَصْبِهِ الْفَتْحَةُ، وَاسْمُهُ بَعْدَهُ.",
    "A defective present verb in nasb after an «be»; its noun follows.", "«En» ile mansûb nâkıs muzâri «olmak»; ismi sonra gelir."),
  T("بِهِ", "bi", "prep", ["huruf-jarr", "al-bariz-al-muttasil", "kana-wa-akhawatuha"], "الْبَاءُ حَرْفُ جَرٍّ، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ جَرٍّ يَعُودُ عَلَى «مَنْ»" + J("بِمَحْذُوفٍ خَبَرِ «يَكُونَ» مُقَدَّمٍ") + ".",
    "The ba with «him» (whoever) — the phrase hangs on an omitted predicate of «be», put first: «in him».", "Bâ ve zamir («men») — câr-mecrûr öne geçmiş mahzûf «yekûne» haberine müteallik: «onda».", enc="هِ"),
  T("مَسٌّ", "mass-touch", "noun", ["kana-wa-akhawatuha"], "اسْمُ «يَكُونَ» مُؤَخَّرٌ مَرْفُوعٌ بِالضَّمَّةِ.", "The noun of «be», put last, in raf': «a touch (of madness)».", "«Yekûne»nin sonraya kalmış ismi, merfû: «çarpma»."),
  T("مِنَ", "min", "prep", ["huruf-jarr"], "حَرْفُ جَرٍّ لِابْتِدَاءِ الْغَايَةِ، وَحُرِّكَ بِالْفَتْحِ لِالْتِقَاءِ السَّاكِنَيْنِ.", "A jarr letter «from», given fatḥa before the article.", "Cer harfi «-den», iki sâkin buluştuğu için fetha aldı."),
  MJ("الْجِنِّ", "jinn", "مِنْ", ("بِمَحْذُوفٍ نَعْتٍ لِـ«مَسٌّ»", "an omitted adjective of «a touch»", "«messün»ün mahzûf na'tına"), "the jinn", ("cin", "min"), p="،")]),
 SEN(4, "and that this was incompatible with what she knew of the wisdom of Allah and His tender mercy to His creation;", "ve bunun, Allah'ın yarattıklarına karşı hikmeti ve şefkati hakkında bildikleriyle bağdaşmayacağını (görmüştü);",
 [T("وَأَنَّ", "anna", "part", ["inna-wa-akhawatuha", "mawadi-fath-anna", "atf-nasaq"], "الْوَاوُ عَاطِفَةٌ، وَأَنَّ حَرْفُ تَوْكِيدٍ وَنَصْبٍ مَبْنِيٌّ عَلَى الْفَتْحِ" + ANNA_MASDAR[0] + ".",
    "The waw conjoins; أَنَّ «that», a particle of emphasis" + ANNA_MASDAR[1] + ".", "Vâv atıf; «enne» te'kîd ve nasb harfi" + ANNA_MASDAR[2] + ".", pre=("wa",)),
  T("ذٰلِكَ", "dhalika", "pron", ["asma-al-ishara-wa-sighuha", "inna-wa-akhawatuha"], "اسْمُ إِشَارَةٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ اسْمُ «أَنَّ»، وَاللَّامُ لِلْبُعْدِ، وَالْكَافُ لِلْخِطَابِ.", "«That», a demonstrative, built, in the seat of nasb as the noun of anna.", "«Zâlike» işaret ismi, mebnî, enne'nin ismi, mahallen mansûb."),
  T("يَتَنَافَى", "tanafa", "verb", ["form-vi-verbs", "naqis-verbs", "mudari-marfu", "inna-wa-akhawatuha"], "فِعْلٌ مُضَارِعٌ مَرْفُوعٌ بِالضَّمَّةِ الْمُقَدَّرَةِ عَلَى الْأَلِفِ لِلتَّعَذُّرِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى «ذٰلِكَ» — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ «أَنَّ».",
    "A present verb in raf' by a ḍamma estimated on the alif «is incompatible»; its doer the hidden «it» (that) — the clause is the predicate of anna.", "Elif üzerinde takdîrî dammeyle merfû muzâri «bağdaşmaz»; fâili gizli «hüve» (zâlike) — cümle enne'nin haberi, mahallen merfû."),
  T("مَعَ", "maa", "noun", ["maful-fih", "idafa-definiteness"], "ظَرْفٌ مَنْصُوبٌ بِالْفَتْحَةِ دَالٌّ عَلَى الْمُصَاحَبَةِ، مُضَافٌ، مُتَعَلِّقٌ بِـ«يَتَنَافَى».", "مَعَ «with», an adverb in nasb, annexed; it hangs on «is incompatible».", "«Mea» zarf, mansûb, muzâf; «yetenâfâ»ya müteallik."),
  T("مَا", "ma-mawsula", "pron", ["ism-mawsul", "idafa-definiteness"], "اسْمٌ مَوْصُولٌ بِمَعْنَى «الَّذِي» مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ.", "«What» (= that which), a relative noun, built, in the seat of jarr as the second term.", "«Mâ» («ellezî» anlamında) ism-i mevsûl, mebnî, mahallen mecrûr muzâfun ileyh."),
  T("عَرَفَتْهُ", "arafa", "verb", ["thulathi-mujarrad-babs", "al-bariz-al-muttasil", "maful-bihi"], "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالتَّاءُ لِلتَّأْنِيثِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هِيَ، يَعُودُ عَلَى خَدِيجَةَ، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ يَعُودُ عَلَى «مَا» — وَالْجُمْلَةُ صِلَةُ «مَا» لَا مَحَلَّ لَهَا.",
    "A past verb «she knew», the ta of the feminine; its doer the hidden «she» (Khadīja); «it» (mā) its object — the ṣila of mā, with no seat.", "Mâzî «bildi», te'nîs tâsı; fâili gizli «hiye» (Hatice); zamir («mâ») mef'ûlün bih — «mâ»nın sılası, mahalli yoktur.", enc="هُ"),
  T("مِنْ", "min", "prep", ["huruf-jarr"], "حَرْفُ جَرٍّ لِبَيَانِ الْجِنْسِ.", "A jarr letter explaining «what» («of»).", "Beyân-ı cins bildiren cer harfi."),
  MJ("حِكْمَةِ", "hikma", "مِنْ", ("بِمَحْذُوفٍ حَالٍ مِنَ الْهَاءِ فِي «عَرَفَتْهُ»", "an omitted ḥāl of «it» in «she knew it»", "«arafethû»daki zamirden mahzûf hâle"), "the wisdom", ("hikmet", "min"), mudaf=True),
  ALLAH_J(),
  ATF("وَرَأْفَتِهِ", "rafa-hr", ("حِكْمَةِ", "the wisdom", "hikmet"), "jarr", "His tender mercy", "şefkati", enc="هِ"),
  P_("فِي", "fi", "toward", "hakkında"),
  MJ("خَلْقِهِ", "khalq", "فِي", ("بِـ«رَأْفَتِهِ»", "«His mercy»", "«ra'fetihî»ye"), "His creation", ("yarattıkları", "fî"), enc="هِ", extra=("، يَعُودُ عَلَى اللهِ", " (Allah)", " (Allah)"), p="،")]),
 SEN(5, "so she said with trust and faith, with strength and assurance:", "bu yüzden güven ve imanla, kuvvet ve kesinlikle şöyle dedi:",
 [T("فَقَالَتْ", "qala", "verb", ["hollow-verbs"], "الْفَاءُ عَاطِفَةٌ، وَقَالَ فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالتَّاءُ لِلتَّأْنِيثِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هِيَ، يَعُودُ عَلَى خَدِيجَةَ — وَمَا بَعْدَهُ فِي مَحَلِّ نَصْبٍ مَقُولُ الْقَوْلِ.",
    "The fa conjoins; «she said», a past verb, the ta of the feminine; its doer the hidden «she» (Khadīja) — what follows is what is said.", "Fâ atıf; «dedi» mâzî, te'nîs tâsı; fâili gizli «hiye» (Hatice) — sonrası mekūlü'l-kavl.", pre=("fa",)),
  P_("فِي", "fi", "with", "içinde"),
  MJ("ثِقَةٍ", "thiqa", "فِي", ("بِمَحْذُوفٍ حَالٍ مِنْ فَاعِلِ «قَالَتْ»", "an omitted ḥāl of the doer of «she said»", "«kâlet»in fâilinden mahzûf hâle"), "trust", ("güven", "fî")),
  ATF("وَإِيمَانٍ", "iman", ("ثِقَةٍ", "trust", "güven"), "jarr", "faith", "iman"),
  T("وَفِي", "fi", "prep", ["huruf-jarr", "atf-nasaq"], "الْوَاوُ عَاطِفَةٌ، وَفِي حَرْفُ جَرٍّ.", "The waw conjoins; فِي, a jarr letter «with».", "Vâv atıf; «fî» cer harfi.", pre=("wa",)),
  MJ("قُوَّةٍ", "quwwa", "فِي", ("بِمَا تَعَلَّقَ بِهِ «فِي ثِقَةٍ»", "what «with trust» hangs on", "«fî sikatin»in müteallikine"), "strength", ("kuvvet", "fî")),
  ATF("وَتَأْكِيدٍ", "takid", ("قُوَّةٍ", "strength", "kuvvet"), "jarr", "assurance", "kesinlik", p=":")]),
 SEN(6, "«No indeed! By Allah, Allah will never disgrace you;", "«Hayır! Vallahi Allah seni asla rezil etmez;",
 [T("كَلَّا", "kalla", "part", ["kalla-wa-ta-al-tanith-wal-tanwin-fil-kafiya"], "حَرْفُ رَدْعٍ وَزَجْرٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا مَحَلَّ لَهُ.", "كَلَّا «no indeed!», a particle of rebuke and denial, built, with no seat.", "«Kellâ» reddetme ve men' harfi, mebnî, mahalli yoktur.", p="!"),
  T("وَاللهِ", "allah", "propn", ["huruf-al-qasam-fil-kafiya", "huruf-jarr"], "الْوَاوُ حَرْفُ قَسَمٍ وَجَرٍّ، وَلَفْظُ الْجَلَالَةِ مُقْسَمٌ بِهِ مَجْرُورٌ بِالْكَسْرَةِ — وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِفِعْلِ قَسَمٍ مَحْذُوفٍ: أُقْسِمُ.",
    "The waw of the oath, a jarr letter; the name of Allah is sworn by, in jarr — the phrase hangs on an omitted «I swear».", "Kasem vâvı, cer harfi; lafza-i celâl kendisiyle yemin edilen, mecrûr — mahzûf «uksimu»ya müteallik.",
    segs=[("وَ", "wa-qasam", "part"), ("اللهِ", "allah", "propn")]),
  T("مَا", "ma-nafiya", "part", ["anwa-ma", "al-qasam-wal-shart-fil-kafiya"], "حَرْفُ نَفْيٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا عَمَلَ لَهُ — وَالْجُمْلَةُ بَعْدَهُ جَوَابُ الْقَسَمِ لَا مَحَلَّ لَهَا.", "مَا «not», a negation that governs nothing — the clause after it answers the oath and has no seat.", "«Mâ» nefy harfi, amel etmez — sonraki cümle kasemin cevabı, mahalli yoktur."),
  T("يُخْزِيكَ", "akhza", "verb", ["form-iv-verbs", "naqis-verbs", "mudari-marfu", "al-bariz-al-muttasil", "maful-bihi"], "فِعْلٌ مُضَارِعٌ مَرْفُوعٌ بِالضَّمَّةِ الْمُقَدَّرَةِ عَلَى الْيَاءِ لِلثِّقَلِ، وَالْكَافُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ، وَالْفَاعِلُ بَعْدَهُ.",
    "A present verb in raf' by a ḍamma estimated on the ya (too heavy to show) «disgraces»; «you» its object; its doer follows.", "Ağırlık yüzünden yâ üzerinde takdîrî dammeyle merfû muzâri «rezil eder»; «ke» mef'ûlün bih; fâili sonra gelir.", enc="كَ"),
  T("اللهُ", "allah", "propn", ["fail"], "لَفْظُ الْجَلَالَةِ فَاعِلٌ مَرْفُوعٌ بِالضَّمَّةِ.", "The name of Allah, the doer, in raf'.", "Lafza-i celâl, fâil, merfû."),
  T("أَبَدًا", "abadan", "noun", ["maful-fih"], "ظَرْفُ زَمَانٍ مَنْصُوبٌ بِالْفَتْحَةِ مُتَعَلِّقٌ بِـ«يُخْزِيكَ» — وَهُوَ لِلتَّأْبِيدِ فِي النَّفْيِ.", "An adverb of time in nasb «ever», hanging on «disgraces» — with the negation: «never».", "Zaman zarfı, mansûb, «yuhzîke»ye müteallik — nefy ile: «asla».", p="،")]),
 SEN(7, "you keep the ties of kinship, you carry the one who is a burden, you earn for the destitute, you entertain the guest, and you help against the calamities that strike in truth.»",
     "sen akrabalık bağını gözetirsin, düşkünün yükünü taşırsın, yoksula kazandırırsın, misafiri ağırlarsın ve hak yolunda gelen musibetlere karşı yardım edersin.»",
 [T("إِنَّكَ", "inna", "part", ["inna-wa-akhawatuha", "al-bariz-al-muttasil"], "حَرْفُ تَوْكِيدٍ وَنَصْبٍ، وَالْكَافُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ نَصْبٍ اسْمُ «إِنَّ» — وَالْجُمْلَةُ مُسْتَأْنَفَةٌ تَعْلِيلِيَّةٌ لَا مَحَلَّ لَهَا.",
    "إِنَّ «truly», a particle of emphasis; «you» its noun in the seat of nasb — a fresh clause giving the reason, with no seat.", "«İnne» te'kîd ve nasb harfi; «ke» ismi, mahallen mansûb — sebep bildiren müste'nef cümle, mahalli yoktur.", enc="كَ"),
  T("لَتَصِلُ", "wasala", "verb", ["mithal-verbs", "mudari-marfu", "inna-wa-akhawatuha"], "اللَّامُ الْمُزَحْلَقَةُ لِلتَّوْكِيدِ، وَتَصِلُ فِعْلٌ مُضَارِعٌ مَرْفُوعٌ بِالضَّمَّةِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ وُجُوبًا تَقْدِيرُهُ: أَنْتَ — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ «إِنَّ»، وَحُذِفَتْ وَاوُهُ (يَوْصِلُ) لِوُقُوعِهَا بَيْنَ يَاءٍ وَكَسْرَةٍ.",
    "The emphatic lam slid onto the predicate; «you keep (the tie)», a present verb in raf'; its doer the hidden «you» — the clause is the predicate of inna; its waw (يَوْصِلُ) fell between the prefix and the kasra.",
    "Habere kaydırılmış te'kîd lâmı; «tasılu» merfû muzâri; fâili gizli «ente» — cümle inne'nin haberi; vâvı (yevsılu) yâ ile kesre arasında düştü.",
    segs=[("لَ", "lam-ibtida", "part"), ("تَصِلُ", "wasala", "verb")]),
  T("الرَّحِمَ", "rahim-womb", "noun", ["maful-bihi"], "مَفْعُولٌ بِهِ مَنْصُوبٌ بِالْفَتْحَةِ.", "The object, in nasb: «the womb — the ties of kinship».", "Mef'ûlün bih, mansûb: «rahim — akrabalık bağı».", p="،"),
  T("وَتَحْمِلُ", "hamala", "verb", ["mudari-marfu", "atf-nasaq"], "الْوَاوُ عَاطِفَةٌ، وَتَحْمِلُ فِعْلٌ مُضَارِعٌ مَرْفُوعٌ بِالضَّمَّةِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ وُجُوبًا تَقْدِيرُهُ: أَنْتَ — وَالْجُمْلَةُ مَعْطُوفَةٌ عَلَى خَبَرِ «إِنَّ».",
    "The waw conjoins; «you carry», a present verb in raf'; its doer the hidden «you» — conjoined to the predicate of inna.", "Vâv atıf; «tahmilu» merfû muzâri; fâili gizli «ente» — inne'nin haberine ma'tûf.", pre=("wa",)),
  T("الْكَلَّ", "kall-burden", "noun", ["maful-bihi"], "مَفْعُولٌ بِهِ مَنْصُوبٌ بِالْفَتْحَةِ.", "The object, in nasb: «the one who is a burden (on others)».", "Mef'ûlün bih, mansûb: «(başkasına) yük olan».", p="،"),
  T("وَتَكْسِبُ", "kasaba", "verb", ["mudari-marfu", "atf-nasaq"], "الْوَاوُ عَاطِفَةٌ، وَتَكْسِبُ فِعْلٌ مُضَارِعٌ مَرْفُوعٌ بِالضَّمَّةِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ وُجُوبًا تَقْدِيرُهُ: أَنْتَ.",
    "The waw conjoins; «you earn», a present verb in raf'; its doer the hidden «you».", "Vâv atıf; «teksibu» merfû muzâri; fâili gizli «ente».", pre=("wa",)),
  T("الْمَعْدُومَ", "madum", "noun", ["maful-bihi", "ism-maful"], "مَفْعُولٌ بِهِ مَنْصُوبٌ بِالْفَتْحَةِ.", "The object, in nasb: «the destitute (who has nothing)».", "Mef'ûlün bih, mansûb: «yoksul (hiçbir şeyi olmayan)».", p="،"),
  T("وَتَقْرِي", "qara-host", "verb", ["naqis-verbs", "mudari-marfu", "atf-nasaq"], "الْوَاوُ عَاطِفَةٌ، وَتَقْرِي فِعْلٌ مُضَارِعٌ مَرْفُوعٌ بِالضَّمَّةِ الْمُقَدَّرَةِ عَلَى الْيَاءِ لِلثِّقَلِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ وُجُوبًا تَقْدِيرُهُ: أَنْتَ.",
    "The waw conjoins; «you entertain (a guest)», a present verb in raf' by a ḍamma estimated on the ya; its doer the hidden «you».", "Vâv atıf; «takrî» yâ üzerinde takdîrî dammeyle merfû muzâri «ağırlarsın»; fâili gizli «ente».", pre=("wa",)),
  T("الضَّيْفَ", "dayf", "noun", ["maful-bihi"], "مَفْعُولٌ بِهِ مَنْصُوبٌ بِالْفَتْحَةِ.", "The object, in nasb: «the guest».", "Mef'ûlün bih, mansûb: «misafir».", p="،"),
  T("وَتُعِينُ", "aana", "verb", ["form-iv-verbs", "hollow-verbs", "mudari-marfu", "atf-nasaq"], "الْوَاوُ عَاطِفَةٌ، وَتُعِينُ فِعْلٌ مُضَارِعٌ مَرْفُوعٌ بِالضَّمَّةِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ وُجُوبًا تَقْدِيرُهُ: أَنْتَ — وَأَصْلُهُ: تُعْوِنُ، نُقِلَتْ كَسْرَةُ الْوَاوِ إِلَى الْعَيْنِ فَقُلِبَتْ يَاءً.",
    "The waw conjoins; «you help», a present verb in raf'; its doer the hidden «you» — from تُعْوِنُ: the kasra of the waw moved to the ʿayn and the waw became ya.", "Vâv atıf; «tuînu» merfû muzâri «yardım edersin»; fâili gizli «ente» — aslı «tu'vinu»: vâvın kesresi ayne geçti, vâv yâya döndü.", pre=("wa",)),
  P_("عَلَى", "ala", "against", "karşı"),
  MJ("نَوَائِبِ", "naiba", "عَلَى", ("بِـ«تُعِينُ»", "«you help»", "«tuînu»ya"), "the calamities", ("musibetler", "alâ"), mudaf=True,
     extra=(" — جَمْعُ نَائِبَةٍ عَلَى صِيغَةِ مُنْتَهَى الْجُمُوعِ، وَجُرَّ بِالْكَسْرَةِ لِإِضَافَتِهِ", " (the plural of nāʾiba on the furthest pattern, in jarr by the kasra because it is annexed)", " (nâibe'nin müntehe'l-cumû' çoğulu, muzâf olduğu için kesreyle mecrûr)")),
  MI("الْحَقِّ", "haqq", "the truth", "hak")]),
]
Q(S[5]["tokens"] + S[6]["tokens"])
assert S[5]["tokens"][0]["quoteBefore"] == "«" and S[6]["tokens"][-1]["quoteAfter"] == "»"
NEW = {
 "araf-knowing": NN("أَعْرَف", "ع ر ف", "who knows best, best acquainted with (the elative of عَرَفَ)", "en iyi bilen, en çok tanıyan («arafe»nin ism-i tafdîli)", level=4),
 "ittila": NN("اِطِّلَاع", "ط ل ع", "acquaintance with, knowing the inside of (masdar of اِطَّلَعَ عَلَى)", "bir şeye vâkıf olma, iç yüzünü bilme («ittalaa alâ»nın masdarı)", level=5),
 "shamail": NN("شَمَائِل", "ش م ل", "qualities, natural dispositions (the plural of شِمَال)", "şemâil, tabiî huylar («şimâl»in çoğulu)", level=5),
 "muwaffaq": NN("مُوَفَّق", "و ف ق", "granted success (by Allah) — the passive participle of وَفَّقَ", "muvaffak, Allah'ın başarı verdiği («vaffaka»nın ism-i mef'ûlü)", level=4),
 "lamma-touch": NN("لَمَّة", "ل م م", "a touch, a passing visitation (of a devil): لَمَّةٌ مِنَ الشَّيْطَانِ", "ilişme, uğrayış (şeytanın): «lemmetün mine'ş-şeytân»", level=6),
 "mass-touch": NN("مَسّ", "م س س", "a touch; مَسٌّ مِنَ الْجِنِّ: a touch of the jinn, madness", "dokunma; «messün mine'l-cinn»: cin çarpması, delilik", level=5),
 "tanafa": NV("تَنَافَى", "ن ف ي", "VI", "to be incompatible (with: مَعَ), to exclude one another", "bağdaşmamak, birbirini dışlamak («mea» ile)", level=6),
 "akhza": NV("أَخْزَى", "خ ز ي", "IV", "to disgrace, to put to shame (أَخْزَاهُ اللهُ)", "rezil etmek, utandırmak", level=5),
 "kall-burden": NN("كَلّ", "ك ل ل", "one who is a burden on others — the weak, the orphan, the dependant", "başkasına yük olan — zayıf, yetim, bakıma muhtaç", level=6),
 "naiba": NN("نَائِبَة", "ن و ب", "a misfortune, a calamity that befalls one (pl. نَوَائِب)", "başa gelen musibet, felaket (çoğ. nevâib)", level=5),
}
def _cells(key, subs, pkg=None):
    for f in sorted((ROOT / "content/samples").glob("*/morphology.json")):
        if pkg and f.parent.name != pkg: continue
        v = json.loads(f.read_text(encoding="utf-8")).get("verbs", {})
        if key in v:
            out = json.loads(json.dumps(v[key], ensure_ascii=False))
            def s(x):
                for a, b in subs: x = x.replace(a, b)
                return x
            for c in ("mazi", "mudari", "amr", "mansub", "majzum", "majzum2", "majhulMazi", "majhulMudari"):
                if c in out: out[c] = [s(x) for x in out[c]] if isinstance(out[c], list) else s(out[c])
            return out
    raise KeyError(key)
_tn = _cells("taala", (("ع", "ن"), ("ل", "ف")), "bad-al-amali")
_tn.update({"masdar": "تَنَافٍ (التَّنَافِي)", "ismFail": "مُتَنَافٍ (الْمُتَنَافِي)", "note": "نَاقِصٌ مِنَ التَّفَاعُلِ: تَنَافَى الْأَمْرَانِ يَتَنَافَيَانِ: لَمْ يَجْتَمِعَا — لَازِمٌ، وَيُقَالُ: يَتَنَافَى مَعَ كَذَا."})
_ak = _cells("alqa", (("ل", "خ"), ("ق", "ز")), "al-sira-al-nabawiyya-nadwi")
_ak.update({"masdar": "إِخْزَاء", "ismFail": "مُخْزٍ", "ismMaful": "مُخْزًى", "note": "نَاقِصٌ مِنَ الْإِفْعَالِ: أَخْزَاهُ يُخْزِيهِ: أَذَلَّهُ وَفَضَحَهُ — يُخْزِي ← لَمْ يُخْزِ، وَمَجْهُولُهُ يُخْزَى."})
assert _tn["mazi"][0] == "تَنَافَى" and _tn["mudari"][0] == "يَتَنَافَى" and _ak["mazi"][0] == "أَخْزَى" and _ak["mudari"][0] == "يُخْزِي" and _ak["majhulMudari"] == "يُخْزَى", (_tn["mazi"][:2], _ak["mazi"][:2])
V = {"tanafa": _tn, "akhza": _ak}
GLOSS_HERE = {"madum": ("the non-existent; (here) the destitute, one who has nothing", "yok olan; (burada) hiçbir şeyi olmayan yoksul"),
              "suluk": ("conduct, behaviour; a way of going", "gidişat, davranış; yol tutma")}
