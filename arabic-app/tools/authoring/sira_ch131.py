"""al-Nadwī, al-Sīra al-Nabawiyya — chapter 131: «العهد المكّيّ من البعثة إلى الهجرة» (3), Shamela p. 171, printed p. 180: the section's
last two paragraphs — «وكان أوّل ما بدىء به، الرّؤيا الصادقة في النوم» and, under the editor's bracketed «[في غار حراء:]» (not shown; the text is
al-Nadwī's and stays in his section), «وكان يخلو- غالبا- بغار «حراء»» … «المنيبة إلى الله». The section ends here; al-Nadwī's next heading is
«مبعثه- صلى الله عليه وسلم-:» (the next chapter, 132). v372-STO, round 5."""
from sira_common import *

N_ = 131
TITLE = {"ar": "الْعَهْدُ الْمَكِّيُّ مِنَ الْبِعْثَةِ إِلَى الْهِجْرَةِ (٣)",
         "en": "The Meccan Period, from the Mission to the Hijra (3)",
         "tr": "Bi'setten Hicrete Mekke Dönemi (3)"}
META = {"pages": "180", "en": "the first of it was the true dream, which came like the break of dawn; he would retire to the cave of Ḥirāʾ for nights on end, with provision, worshipping on the way of Ibrāhīm and the sound nature turned towards Allah (s1–s4)",
        "tr": "ilki sadık rüyaydı, sabahın aydınlığı gibi gelirdi; Hirâ mağarasına gecelerce, azığıyla çekilir, İbrâhim'in yolu ve Allah'a yönelen selim fıtrat üzere ibadet ederdi (s1–s4)"}
HOCA = [("ch. 131 s1: «بُدِىءَ» — the print's old spelling of بُدِئَ (the hamza written after a dotless ya), its letters kept; «أَوَّلَ» the predicate of «كَانَ» put first and «الرُّؤْيَا» its noun put last (the comma is the print's); the reverse is also read",
         "Bölüm 131 s1: «büdie» — baskının «büdie»yi noktasız yâdan sonra hemzeyle yazan eski imlâsı, harfleri korundu; «evvele» kâne'nin öne alınmış haberi, «er-ru'yâ» sonraya bırakılmış ismi (virgül baskının); tersi de okunur"),
        ("ch. 131 s1–s2: «الرُّؤْيَا الصَّادِقَةُ فِي النَّوْمِ … مِثْلَ فَلَقِ الصُّبْحِ» — the words of ʿĀʾisha's ḥadīth (al-Bukhārī, no. 3), woven into al-Nadwī's sentence without quotation marks", "Bölüm 131 s1–s2: «er-ru'yâ's-sâdıka fi'n-nevm … misle felaki's-subh» — Hz. Âişe'nin hadisinin sözleri (Buhârî, no. 3), tırnaksız olarak Nedvî'nin cümlesine örülmüş"),
        ("ch. 131 s2: «إِلَّا جَاءَتْ مِثْلَ فَلَقِ الصُّبْحِ» — the clause after «إِلَّا» a ḥāl; «مِثْلَ» a ḥāl of the doer (or standing for an absolute object)", "Bölüm 131 s2: «illâ câet misle felaki's-subh» — «illâ»dan sonraki cümle hâl; «misle» fâilden hâl (ya da mef'ûl-i mutlak yerine)"),
        ("ch. 131 s3: «غَالِبًا» — read as standing for an adverb of time («most of the time»), set off by the print's dashes; a ḥāl is also read", "Bölüm 131 s3: «ğâliben» — zaman zarfı yerine geçen («çoğu zaman») okundu, baskının çizgileri arasında; hâl de okunur"),
        ("ch. 131 s3: «حِرَاءٍ» — with tanwīn, the mountain's name taken as masculine; «حِرَاءَ» as a diptote (a feminine place-name) is also heard; the print's quotation marks round it kept", "Bölüm 131 s3: «Hirâin» — dağın adı müzekker alınarak tenvinli; gayr-i munsarif «Hirâe» de işitilir; baskının tırnakları korundu")]
LEFT = [("ch. 131: the editor's bracketed heading «[في غار حراء:]» and the footnote marks «١» «٢» with his notes are not al-Nadwī's and are left out",
         "Bölüm 131: naşirin köşeli parantezli başlığı «[في غار حراء:]» ve «١» «٢» dipnot işaretleri ile notları Nedvî'nin değildir, alınmadı")]
NB = ("النَّبِيِّ", "the Prophet", "Peygamber")
KANA_NB = lambda pre=True: T("وَكَانَ", "kana", "verb", ["kana-wa-akhawatuha", "hollow-verbs", "atf-nasaq"], "الْوَاوُ عَاطِفَةٌ، وَكَانَ فِعْلٌ مَاضٍ نَاقِصٌ مَبْنِيٌّ عَلَى الْفَتْحِ، وَاسْمُهُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى النَّبِيِّ.",
    "The waw conjoins; the defective past verb «used to»; its noun the hidden «he» (the Prophet).", "Vâv atıf; nâkıs mâzî «-erdi»; ismi gizli «hüve» (Peygamber).", pre=("wa",))
KH_KANA = (" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ خَبَرُ «كَانَ»", " — the clause is the predicate of kāna", " — cümle kâne'nin haberi")
S = [
 SEN(1, "The first thing with which it began for him was the true dream in sleep;", "Ona ilk başlayan şey, uykudaki sadık rüyaydı;",
 [T("وَكَانَ", "kana", "verb", ["kana-wa-akhawatuha", "hollow-verbs"], "الْوَاوُ اسْتِئْنَافِيَّةٌ، وَكَانَ فِعْلٌ مَاضٍ نَاقِصٌ مَبْنِيٌّ عَلَى الْفَتْحِ.", "The waw resumes; the defective past verb «was».", "Vâv isti'nâf içindir; nâkıs mâzî «idi».", pre=("wa",)),
  T("أَوَّلَ", "awwal", "noun", ["kana-wa-akhawatuha", "idafa-definiteness", "mamnu-min-sarf"], "خَبَرُ «كَانَ» مُقَدَّمٌ مَنْصُوبٌ بِالْفَتْحَةِ، مُضَافٌ.", "The predicate of kāna put first, in nasb, annexed: «the first of».", "Kâne'nin öne alınmış haberi, mansûb, muzâf: «ilki»."),
  T("مَا", "ma-mawsula", "pron", ["ism-mawsul"], "اسْمٌ مَوْصُولٌ بِمَعْنَى «الَّذِي» مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ.", "A relative noun «what» (= «that which»), built, in the seat of jarr as the second term.", "İsm-i mevsûl «mâ» («ellezî» anlamında), mebnî, muzâfun ileyh, mahallen mecrûr."),
  T("بُدِىءَ", "badaa", "verb", ["thulathi-mujarrad-babs", "mahmuz-verbs", "naib-al-fail"], "فِعْلٌ مَاضٍ مَبْنِيٌّ لِلْمَجْهُولِ مَبْنِيٌّ عَلَى الْفَتْحِ، وَنَائِبُ الْفَاعِلِ الْجَارُّ وَالْمَجْرُورُ بَعْدَهُ — وَالْجُمْلَةُ صِلَةُ «مَا» لَا مَحَلَّ لَهَا؛ وَرُسِمَ «بُدِىءَ» عَلَى الرَّسْمِ الْقَدِيمِ لِـ«بُدِئَ».",
    "A past verb in the passive «it was begun»; its deputy doer is the phrase after it — the ṣila of «mā», with no seat; «بُدِىءَ» is the old spelling of بُدِئَ.", "Meçhul mâzî «başlandı»; nâib-i fâili sonraki câr-mecrûr — «mâ»nın sılası, mahalli yoktur; «büdie» eski imlâdır."),
  T("بِهِ", "bi", "prep", ["huruf-jarr", "al-bariz-al-muttasil", "naib-al-fail"], "حَرْفُ جَرٍّ، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ جَرٍّ يَعُودُ عَلَى النَّبِيِّ — وَالْجَارُّ وَالْمَجْرُورُ فِي مَحَلِّ رَفْعٍ نَائِبُ فَاعِلٍ.", "بِ with «him» (the Prophet) — the phrase stands in the seat of raf' as the deputy doer: «(begun) for him».",
    "«Bi» ve hâ (Peygamber) — câr-mecrûr mahallen merfû nâib-i fâil: «onunla (başlandı)».", p="،", enc="هِ"),
  T("الرُّؤْيَا", "ruya-dream", "noun", ["kana-wa-akhawatuha"], "اسْمُ «كَانَ» مُؤَخَّرٌ مَرْفُوعٌ بِالضَّمَّةِ الْمُقَدَّرَةِ عَلَى الْأَلِفِ لِلتَّعَذُّرِ.", "The noun of kāna put last, in raf' by a ḍamma estimated on the alif: «the dream».", "Kâne'nin sonraya bırakılmış ismi, elif üzerinde takdîrî damme ile merfû: «rüya»."),
  NA("الصَّادِقَةُ", "sadiq", "الرُّؤْيَا", "raf", ("the dream", "true"), ("rüya", "sadık")),
  P_("فِي", "fi", "in", "-de"),
  MJ("النَّوْمِ", "nawm", "فِي", ("بِمَحْذُوفٍ حَالٍ مِنَ «الرُّؤْيَا»", "an omitted ḥāl of «the dream»", "«er-ru'yâ»dan mahzûf hâle"), "sleep", ("uyku", "fî"), p="؛")]),
 SEN(2, "he would see no dream but it came like the break of dawn.", "gördüğü her rüya sabahın aydınlığı gibi çıkardı.",
 [KANA_NB(),
  T("لَا", "la-nafiya", "part", ["la-nafiya"], "حَرْفُ نَفْيٍ لَا عَمَلَ لَهُ.", "لَا «not», governing nothing.", "«Lâ» nefy harfi, amel etmez."),
  T("يَرَى", "raa", "verb", ["naqis-verbs", "mahmuz-verbs"], "فِعْلٌ مُضَارِعٌ مَرْفُوعٌ بِضَمَّةٍ مُقَدَّرَةٍ عَلَى الْأَلِفِ لِلتَّعَذُّرِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ" + KH_KANA[0] + ".", "A present verb in raf' by a ḍamma estimated on the alif «sees»; its doer the hidden «he»" + KH_KANA[1] + ".",
    "Elif üzerinde takdîrî damme ile merfû muzâri «görür»; fâili gizli «hüve»" + KH_KANA[2] + "."),
  T("رُؤْيَا", "ruya-dream", "noun", ["maful-bihi"], "مَفْعُولٌ بِهِ مَنْصُوبٌ بِالْفَتْحَةِ الْمُقَدَّرَةِ عَلَى الْأَلِفِ لِلتَّعَذُّرِ.", "The object, in nasb by a fatḥa estimated on the alif: «a dream».", "Mef'ûlün bih, elif üzerinde takdîrî fetha ile mansûb: «rüya»."),
  T("إِلَّا", "illa", "part", ["istithna-mufarragh", "istithna"], "أَدَاةُ حَصْرٍ لَا عَمَلَ لَهَا — وَالِاسْتِثْنَاءُ مُفَرَّغٌ مِنْ عُمُومِ الْأَحْوَالِ.", "إِلَّا «but», governing nothing — the exception is emptied from all states.", "«İllâ» hasr edatı — ahvâlin umumundan müferrağ istisna."),
  T("جَاءَتْ", "jaa", "verb", ["hollow-verbs", "mahmuz-verbs"], "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالتَّاءُ لِلتَّأْنِيثِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هِيَ، يَعُودُ عَلَى الرُّؤْيَا — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ.",
    "A past verb «came», the ta of the feminine; its doer the hidden «she» (the dream) — the clause is a ḥāl.", "Mâzî «geldi», te'nîs tâsı; fâili gizli «hiye» (rüya) — cümle hâl."),
  T("مِثْلَ", "mithl", "noun", ["hal", "idafa-definiteness"], "حَالٌ مِنْ فَاعِلِ «جَاءَتْ» مَنْصُوبٌ بِالْفَتْحَةِ، مُضَافٌ.", "A ḥāl of the doer of «came», in nasb, annexed: «like».", "«Câet»in fâilinden hâl, mansûb, muzâf: «gibi»."),
  MI("فَلَقِ", "falaq", "the break of", "aydınlığı"),
  MI("الصُّبْحِ", "subh", "dawn", "sabah", p=".")]),
 SEN(3, "He would retire — most often — to the cave of «Ḥirāʾ», and stay in it for nights in succession; and he used to take provisions for it;", "Çoğu zaman «Hirâ» mağarasına çekilir, orada art arda geceler kalırdı; bunun için azık alırdı;",
 [KANA_NB(),
  T("يَخْلُو", "khala", "verb", ["naqis-verbs", "mudari-marfu"], "فِعْلٌ مُضَارِعٌ مَرْفُوعٌ بِضَمَّةٍ مُقَدَّرَةٍ عَلَى الْوَاوِ لِلثِّقَلِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ" + KH_KANA[0] + ".", "A present verb in raf' by a ḍamma estimated on the waw «retires alone»; its doer the hidden «he»" + KH_KANA[1] + ".",
    "Vâv üzerinde takdîrî damme ile merfû muzâri «yalnızlığa çekilir»; fâili gizli «hüve»" + KH_KANA[2] + ".", p="—"),
  T("غَالِبًا", "ghalib", "noun", ["maful-fih"], "نَائِبٌ عَنْ ظَرْفِ الزَّمَانِ مَنْصُوبٌ بِالْفَتْحَةِ: فِي غَالِبِ أَوْقَاتِهِ، مُتَعَلِّقٌ بِـ«يَخْلُو».", "Standing for an adverb of time, in nasb: «most often» (in most of his times) — it hangs on «retires».",
    "Zaman zarfı yerine geçen, mansûb: «çoğu zaman» — «yahlû»ya müteallik.", p="—"),
  T("بِغَارِ", "bi", "prep", ["huruf-jarr", "idafa-definiteness"], "الْبَاءُ حَرْفُ جَرٍّ بِمَعْنَى «فِي»، وَغَارِ مَجْرُورٌ بِالْبَاءِ وَعَلَامَةُ جَرِّهِ الْكَسْرَةُ، مُضَافٌ" + J("بِـ«يَخْلُو»") + ".", "The ba «in», a jarr letter; «the cave of» in jarr, annexed — the phrase hangs on «retires».",
    "Bâ «fî» anlamında cer harfi; «ğâr» mecrûr, muzâf — câr-mecrûr «yahlû»ya müteallik.", pre=("bi",), s="ghar", spos="noun"),
  *Q([T("حِرَاءٍ", "hira", "propn", ["idafa-definiteness"], "مُضَافٌ إِلَيْهِ مَجْرُورٌ بِالْكَسْرَةِ — اسْمُ جَبَلٍ بِمَكَّةَ، مَصْرُوفٌ عَلَى تَذْكِيرِ الْمَكَانِ.", "The second term, in jarr: «Ḥirāʾ» (a mountain near Mecca, declined as a masculine place-name).",
         "Muzâfun ileyh, mecrûr: «Hirâ» (Mekke'de bir dağ; mekân müzekker alınarak munsarif).", p="،")], kind="name"),
  T("فَيَمْكُثُ", "makatha", "verb", ["thulathi-mujarrad-babs", "atf-nasaq"], "الْفَاءُ عَاطِفَةٌ، وَيَمْكُثُ فِعْلٌ مُضَارِعٌ مَرْفُوعٌ بِالضَّمَّةِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ.", "The fa conjoins; «stays», a present verb in raf'; its doer the hidden «he».", "Fâ atıf; «yemkusu» merfû muzâri «kalır»; fâili gizli «hüve».", pre=("fa",)),
  JP("فِيهِ", "fi", "هِ", ("يَمْكُثُ", "stays", "yemkusu"), ("الْغَارِ", "the cave", "mağara"), "in it", "orada"),
  T("لَيَالِيَ", "layla", "noun", ["maful-fih", "mamnu-min-sarf", "jam-taksir"], "ظَرْفُ زَمَانٍ مَنْصُوبٌ بِالْفَتْحَةِ الظَّاهِرَةِ عَلَى الْيَاءِ بِلَا تَنْوِينٍ لِأَنَّهُ عَلَى صِيغَةِ مُنْتَهَى الْجُمُوعِ — جَمْعُ لَيْلَةٍ، مُتَعَلِّقٌ بِـ«يَمْكُثُ».",
    "An adverb of time, in nasb by the fatḥa seen on the ya, without tanwin (the furthest plural pattern): «nights» (the plural of layla) — it hangs on «stays».", "Zaman zarfı, yâ üzerinde görünen tenvinsiz fetha ile mansûb (müntehe'l-cumû'): «geceler» («leyle»nin çoğulu) — «yemkusu»ya müteallik."),
  NA2("مُتَوَالِيَاتٍ", "mutawali", "لَيَالِيَ", "nasb-kasra", ("nights", "in succession"), ("geceler", "art arda"), p="،"),
  KANA_NB(),
  T("يَتَزَوَّدُ", "tazawwada", "verb", ["form-v-verbs", "mudari-marfu"], "فِعْلٌ مُضَارِعٌ مَرْفُوعٌ بِالضَّمَّةِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ" + KH_KANA[0] + ".", "A present verb in raf' «takes provisions»; its doer the hidden «he»" + KH_KANA[1] + ".", "Merfû muzâri «azık alır»; fâili gizli «hüve»" + KH_KANA[2] + "."),
  T("لِذٰلِكَ", "li", "prep", ["huruf-jarr", "asma-al-ishara-wa-sighuha"], "اللَّامُ حَرْفُ جَرٍّ لِلتَّعْلِيلِ، وَذٰلِكَ اسْمُ إِشَارَةٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ" + J("بِـ«يَتَزَوَّدُ»") + ".", "The lam «for», a jarr letter; «that», a demonstrative in the seat of jarr — the phrase hangs on «takes provisions».",
    "Lâm ta'lîl için cer harfi; «zâlike» işaret ismi, mahallen mecrûr — câr-mecrûr «yetezevvedu»ya müteallik.", p="؛", pre=("li",), s="dhalika", spos="pron")]),
 SEN(4, "and he would worship and pray on the way of Ibrāhīm, the upright faith, and the sound nature that turns in repentance to Allah.", "İbrâhim'in hanîf yolu ve Allah'a yönelen selim fıtrat üzere ibadet eder ve dua ederdi.",
 [KANA_NB(),
  T("يَتَعَبَّدُ", "taabbada", "verb", ["form-v-verbs", "mudari-marfu"], "فِعْلٌ مُضَارِعٌ مَرْفُوعٌ بِالضَّمَّةِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ" + KH_KANA[0] + ".", "A present verb in raf' «worships»; its doer the hidden «he»" + KH_KANA[1] + ".", "Merfû muzâri «ibadet eder»; fâili gizli «hüve»" + KH_KANA[2] + "."),
  T("وَيَدْعُو", "daa", "verb", ["naqis-verbs", "atf-nasaq"], "الْوَاوُ عَاطِفَةٌ، وَيَدْعُو فِعْلٌ مُضَارِعٌ مَرْفُوعٌ بِضَمَّةٍ مُقَدَّرَةٍ عَلَى الْوَاوِ لِلثِّقَلِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ.", "The waw conjoins; «prays», a present verb in raf' by a ḍamma estimated on the waw; its doer the hidden «he».",
    "Vâv atıf; «yed'û» vâv üzerinde takdîrî damme ile merfû muzâri «dua eder»; fâili gizli «hüve».", pre=("wa",)),
  P_("عَلَى", "ala", "on", "üzere"),
  MJ("الطَّرِيقَةِ", "tariqa", "عَلَى", ("بِـ«يَتَعَبَّدُ وَيَدْعُو»", "«worships and prays»", "«yeteabbedu ve yed'û»ya"), "the way", ("yol", "alâ")),
  NA("الْإِبْرَاهِيمِيَّةِ", "ibrahimi", "الطَّرِيقَةِ", "jarr", ("the way", "of Ibrāhīm"), ("yol", "İbrâhimî")),
  NA("الْحَنِيفِيَّةِ", "hanifi", "الطَّرِيقَةِ", "jarr", ("the way", "upright (ḥanīf)"), ("yol", "hanîf")),
  ATF("وَالْفِطْرَةِ", "fitra", ("الطَّرِيقَةِ", "the way", "yol"), "jarr", "and the nature", "ve fıtrat"),
  NA("السَّلِيمَةِ", "salim-sound", "الْفِطْرَةِ", "jarr", ("the nature", "sound"), ("fıtrat", "selim")),
  NA("الْمُنِيبَةِ", "munib", "الْفِطْرَةِ", "jarr", ("the nature", "turning in repentance"), ("fıtrat", "yönelen"), g=("ism-fail",)),
  P_("إِلَى", "ila", "to", "-e"),
  T("اللهِ", "allah", "propn", ["huruf-jarr"], "لَفْظُ الْجَلَالَةِ مَجْرُورٌ بِـ«إِلَى»" + J("بِـ«الْمُنِيبَةِ»") + ".", "The name of Allah, in jarr after «ilā» — the phrase hangs on «turning».", "Lafza-i celâl, «ilâ» ile mecrûr — câr-mecrûr «el-münîbe»ye müteallik.", p=".")]),
]
NEW = {
 "hira": NP("حِرَاء", "Ḥirāʾ — the mountain near Mecca with the cave where the revelation began", "Hirâ — vahyin başladığı mağaranın bulunduğu, Mekke yakınındaki dağ", level=3),
 "tazawwada": NV("تَزَوَّدَ", "ز و د", "V", "to take provisions (for a journey or a stay)", "azık almak", level=5),
 "taabbada": NV("تَعَبَّدَ", "ع ب د", "V", "to devote oneself to worship", "kendini ibadete vermek", level=4),
 "ibrahimi": NN("إِبْرَاهِيمِيّ", "", "of Ibrāhīm (Abraham), Abrahamic (a nisba)", "İbrâhim'e ait, İbrâhimî (nisbe)", level=4),
 "hanifi": NN("حَنِيفِيّ", "ح ن ف", "upright, ḥanīf — of the pure faith of Ibrāhīm (a nisba)", "hanîf, İbrâhim'in saf dinine ait (nisbe)", level=5),
 "munib": NN("مُنِيب", "ن و ب", "turning in repentance (to Allah) (active participle of أَنَابَ)", "(Allah'a) yönelen, tevbe eden («enâbe»nin ism-i fâili)", level=5),
}
V = {"tazawwada": SG.derived(SG.B5, SG.W5, "َ", "تَزَوَّد", "تَزَوَّد", "تَزَوَّد", "تَزَوُّد", "مُتَزَوِّد", None, None, None, "تَزَوَّدَ لِلسَّفَرِ: اتَّخَذَ زَادًا — لَازِمٌ."),
     "taabbada": SG.derived(SG.B5, SG.W5, "َ", "تَعَبَّد", "تَعَبَّد", "تَعَبَّد", "تَعَبُّد", "مُتَعَبِّد", None, None, None, "تَعَبَّدَ: تَنَسَّكَ وَانْقَطَعَ لِلْعِبَادَةِ — لَازِمٌ.")}
GLOSS_HERE = {"ghalib": ("prevailing; غَالِبًا: most often, for the most part", "galip; «ğâliben»: çoğu zaman"),
              "badaa": ("to begin; بُدِئَ بِهِ: it began for him", "başlamak; «büdie bihî»: ona başlandı")}
