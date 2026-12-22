"""al-Nadwī, al-Sīra al-Nabawiyya — chapter 138: «بين يدي ورقة بن نوفل» (3), Shamela pp. 173–174, printed pp. 182–183: the end of the section —
Waraqa's answer «نعم، لم يأت رجل قطّ بمثل ما جئت به إلا عاداه النّاس وحاربوه، وإن أدركت ذلك اليوم … نصرتك نصرا مؤزّرا» (the footnote: «مقتبس
من حديث عائشة», al-Bukhārī no. 3), and the pause of the revelation. «قال ورقة: …» to «… وبدأ القرآن ينزل.» v373-SRC, round 7."""
from sira_common import *
import json as _json

N_ = 138
TITLE = {"ar": "بَيْنَ يَدَيْ وَرَقَةَ بْنِ نَوْفَلٍ (٣)",
         "en": "Before Waraqa ibn Nawfal (3)",
         "tr": "Varaka b. Nevfel'in Huzurunda (3)"}
META = {"pages": "182–183", "en": "Waraqa: «Yes; no man ever brought the like of what you have brought but people showed him enmity and fought him; if I live to see that day, I will help you with a mighty help.» Then the revelation paused for a time, then came in succession, and the Qurʾān began to come down (s1–s3)",
        "tr": "Varaka: «Evet; senin getirdiğinin benzerini getiren hiçbir adam yoktur ki insanlar ona düşmanlık edip savaşmasın; o güne yetişirsem sana güçlü bir yardımla yardım ederim.» Sonra vahiy bir süre kesildi, sonra ardı ardına geldi ve Kur'ân inmeye başladı (s1–s3)"}
NB = ("النَّبِيِّ", "the Prophet", "Peygamber")
WQ = ("وَرَقَةَ", "Waraqa", "Varaka")
HOCA = [("ch. 138 s2: «وَإِنْ أَدْرَكْتُ … نَصَرْتُكَ» — «إِنْ» with two past verbs, the condition and its answer each in the seat of jazm; «وَطَالَتْ بِيَ الْحَيَاةُ» conjoined to the condition — the ya of «بي» vowelled with fatḥa before the article (بِيَ), the print unvowelled",
         "Bölüm 138 s2: «ve in edraktü … nasartüke» — «in» ile iki mâzî; şart ve cevabı mahallen meczûm; «ve tâlet biye'l-hayâtü» şarta ma'tûf — «بي»nin yâsı harf-i târiften önce fethalı (biye) okundu, baskı harekesiz"),
        ("ch. 138 s1: «إِلَّا عَادَاهُ النَّاسُ» — the clause after «إِلَّا» read as a ḥāl (an exception emptied from all states: «but in the state that …»)",
         "Bölüm 138 s1: «illâ âdâhü'n-nâs» — «illâ»dan sonraki cümle hâl okundu (bütün hâllerden müferrağ istisna)"),
        ("ch. 138 s3: «وَبَدَأَ الْقُرْآنُ يَنْزِلُ» — «بَدَأَ» read as a verb of beginning (a sister of «كَادَ»), «الْقُرْآنُ» its noun and «يَنْزِلُ» its predicate",
         "Bölüm 138 s3: «ve bedee'l-Kur'ânü yenzilu» — «bedee» şurû' fiili (kâde'nin kardeşi), ismi «el-Kur'ân», haberi «yenzilu» okundu")]
LEFT = [("ch. 138: the next section «[إسلام خديجة رضي الله عنها وأخلاقها:]» (the editor's bracketed heading, p. 183), then ʿAlī and Zayd, then Abū Bakr", "Bölüm 138: sonraki kısım «[إسلام خديجة رضي الله عنها وأخلاقها:]» (naşirin köşeli parantezli başlığı, s. 183), sonra Ali ve Zeyd, sonra Ebû Bekir")]
S = [
 SEN(1, "Waraqa said: «Yes; no man ever brought the like of what you have brought but people showed him enmity and made war on him;", "Varaka dedi ki: «Evet; senin getirdiğinin benzerini getiren hiçbir adam yoktur ki insanlar ona düşmanlık edip savaş açmasın;",
 [T("قَالَ", "qala", "verb", ["hollow-verbs"], "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَفَاعِلُهُ بَعْدَهُ — وَمَا بَعْدَهُ فِي مَحَلِّ نَصْبٍ مَقُولُ الْقَوْلِ.", "A past verb «said»; its doer follows — what follows is what is said.", "Mâzî «dedi»; fâili sonra gelir — sonrası mekūlü'l-kavl."),
  T("وَرَقَةُ", "waraqa-name", "propn", ["fail", "mamnu-min-sarf"], "فَاعِلٌ مَرْفُوعٌ بِالضَّمَّةِ بِلَا تَنْوِينٍ لِأَنَّهُ مَمْنُوعٌ مِنَ الصَّرْفِ.", "The doer, in raf' without tanwin (a diptote): «Waraqa».", "Fâil, tenvinsiz merfû (gayr-i munsarif): «Varaka».", p=":"),
  T("نَعَمْ", "naam", "part", [], "حَرْفُ جَوَابٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا مَحَلَّ لَهُ.", "نَعَمْ «yes», a particle of answer, built, with no seat.", "«Neam» cevap harfi, mebnî, mahalli yoktur.", p="،"),
  T("لَمْ", "lam-jazima", "part", ["lam-jazim"], "حَرْفُ نَفْيٍ وَجَزْمٍ وَقَلْبٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "لَمْ «did not», a particle of negation and jazm that turns the present to the past.", "«Lem» — nefy, cezm ve kalb harfi."),
  T("يَأْتِ", "ata", "verb", ["naqis-verbs", "mahmuz-verbs", "lam-jazim"], "فِعْلٌ مُضَارِعٌ مَجْزُومٌ بِـ«لَمْ» وَعَلَامَةُ جَزْمِهِ حَذْفُ حَرْفِ الْعِلَّةِ (الْيَاءِ)، وَفَاعِلُهُ بَعْدَهُ.", "A present verb in jazm after lam, by dropping the weak letter (the ya): «came»; its doer follows.", "«Lem» ile meczûm muzâri, illet harfinin (yâ) hazfiyle: «gelmedi»; fâili sonra gelir."),
  T("رَجُلٌ", "rajul", "noun", ["fail"], "فَاعِلٌ مَرْفُوعٌ بِالضَّمَّةِ.", "The doer, in raf': «a man».", "Fâil, merfû: «adam»."),
  T("قَطُّ", "qattu", "noun", ["maful-fih"], "ظَرْفٌ لِاسْتِغْرَاقِ مَا مَضَى مِنَ الزَّمَانِ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ نَصْبٍ مُتَعَلِّقٌ بِـ«يَأْتِ».", "«Ever (in the past)», an adverb covering all past time, built on ḍamma, in the seat of nasb; it hangs on «came».", "«Kattu» geçmiş zamanın tamamını kuşatan zarf, damme üzere mebnî, mahallen mansûb; «ye'ti»ye müteallik."),
  T("بِمِثْلِ", "bi", "prep", ["huruf-jarr"], "الْبَاءُ حَرْفُ جَرٍّ لِلتَّعْدِيَةِ، وَمِثْلِ مَجْرُورٌ بِالْبَاءِ وَعَلَامَةُ جَرِّهِ الْكَسْرَةُ، مُضَافٌ" + J("بِـ«يَأْتِ»") + ".",
    "The ba (with «come»: «bring»), a jarr letter; «the like of» in jarr, annexed — the phrase hangs on «came».", "Bâ (ta'diye: «getirmek») cer harfi; «misl» mecrûr, muzâf — câr-mecrûr «ye'ti»ye müteallik.", pre=("bi",), s="mithl", spos="noun"),
  T("مَا", "ma-mawsula", "pron", ["ism-mawsul", "idafa-definiteness"], "اسْمٌ مَوْصُولٌ بِمَعْنَى «الَّذِي» مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ.", "«What» (= that which), a relative noun, built, in the seat of jarr as the second term.", "«Mâ» ism-i mevsûl, mebnî, mahallen mecrûr muzâfun ileyh."),
  T("جِئْتَ", "jaa", "verb", ["hollow-verbs", "mahmuz-verbs"], "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى السُّكُونِ لِاتِّصَالِهِ بِتَاءِ الْفَاعِلِ، وَالتَّاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ فَاعِلٌ — وَالْجُمْلَةُ صِلَةُ «مَا» لَا مَحَلَّ لَهَا.",
    "A past verb built on sukūn because the doer's ta is attached: «you came»; the ta («you») its doer — the ṣila of mā, with no seat.", "Fâil tâsı bitiştiği için sükûn üzere mebnî mâzî «geldin»; tâ fâil — «mâ»nın sılası, mahalli yoktur."),
  T("بِهِ", "bi", "prep", ["huruf-jarr", "al-bariz-al-muttasil"], "الْبَاءُ حَرْفُ جَرٍّ، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ جَرٍّ يَعُودُ عَلَى «مَا» — وَهُوَ الْعَائِدُ" + J("بِـ«جِئْتَ»") + ".",
    "The ba with «it» (what — the returning pronoun) — the phrase hangs on «you came (with)»: «brought».", "Bâ ve zamir («mâ»ya döner, âid) — câr-mecrûr «ci'te»ye müteallik: «getirdin».", enc="هِ"),
  T("إِلَّا", "illa", "part", ["istithna-mufarragh", "istithna"], "أَدَاةُ حَصْرٍ لَا عَمَلَ لَهَا — وَالِاسْتِثْنَاءُ مُفَرَّغٌ مِنْ عُمُومِ الْأَحْوَالِ.", "إِلَّا «but», governing nothing — the exception is emptied from all states.", "«İllâ» hasr edatı — ahvâlin umumundan müferrağ istisna."),
  T("عَادَاهُ", "ada-enemy", "verb", ["form-iii-verbs", "naqis-verbs", "maful-bihi", "hal"], "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ الْمُقَدَّرِ عَلَى الْأَلِفِ لِلتَّعَذُّرِ، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ يَعُودُ عَلَى «رَجُلٌ»، وَفَاعِلُهُ بَعْدَهُ — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ.",
    "A past verb «showed enmity to», built on a fatḥa estimated on the alif; «him» (the man) its object; its doer follows — the clause is a ḥāl.", "Mâzî «düşmanlık etti», elif üzerinde takdîrî fetha üzere mebnî; «hû» (adam) mef'ûl; fâili sonra gelir — cümle hâl, mahallen mansûb.", enc="هُ"),
  T("النَّاسُ", "nas", "noun", ["fail"], "فَاعِلٌ مَرْفُوعٌ بِالضَّمَّةِ.", "The doer, in raf': «people».", "Fâil, merfû: «insanlar»."),
  T("وَحَارَبُوهُ", "haraba", "verb", ["form-iii-verbs", "atf-nasaq", "maful-bihi"], "الْوَاوُ عَاطِفَةٌ، وَحَارَبَ فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الضَّمِّ لِاتِّصَالِهِ بِوَاوِ الْجَمَاعَةِ، وَالْوَاوُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ رَفْعٍ فَاعِلٌ يَعُودُ عَلَى النَّاسِ، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ.",
    "The waw conjoins; «made war on», a past verb built on ḍamma for the waw of the group; the waw (people) its doer, «him» its object.", "Vâv atıf; «savaştılar» cemaat vâvı için damme üzere mebnî mâzî; vâv (insanlar) fâil, «hû» mef'ûl.",
    p="،", segs=[("وَ", "wa", "conj"), ("حَارَبُو", "haraba", "verb"), ("هُ", "pron-3ms", "pron")])]),
 SEN(2, "and if I live to see that day, and life lasts long for me, I will help you with a mighty help.»", "o güne yetişir ve ömrüm uzarsa sana güçlü bir yardımla yardım ederim.»",
 [T("وَإِنْ", "in-shartiyya", "part", ["in-shartiyya", "al-majzum-wal-shart-wal-jaza"], "الْوَاوُ عَاطِفَةٌ، وَإِنْ حَرْفُ شَرْطٍ جَازِمٌ مَبْنِيٌّ عَلَى السُّكُونِ.", "The waw conjoins; إِنْ «if», a particle of condition that governs jazm.", "Vâv atıf; «in» cezm eden şart harfi.", pre=("wa",)),
  T("أَدْرَكْتُ", "adraka", "verb", ["form-iv-verbs", "in-shartiyya"], "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى السُّكُونِ لِاتِّصَالِهِ بِتَاءِ الْفَاعِلِ فِي مَحَلِّ جَزْمٍ فِعْلُ الشَّرْطِ، وَالتَّاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ رَفْعٍ فَاعِلٌ.",
    "A past verb built on sukūn for the doer's ta, «I reach (live to see)», in the seat of jazm as the verb of the condition; the ta («I») its doer.", "Fâil tâsı için sükûn üzere mebnî mâzî «yetişirsem», mahallen meczûm şart fiili; tâ (ben) fâil."),
  T("ذٰلِكَ", "dhalika", "pron", ["asma-al-ishara-wa-sighuha", "maful-bihi"], "اسْمُ إِشَارَةٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ، وَاللَّامُ لِلْبُعْدِ، وَالْكَافُ لِلْخِطَابِ.", "«That», a demonstrative, built, in the seat of nasb as the object.", "«Zâlike» işaret ismi, mebnî, mahallen mansûb mef'ûlün bih."),
  T("الْيَوْمَ", "yawm", "noun", ["badal"], "بَدَلٌ مِنِ اسْمِ الْإِشَارَةِ مَنْصُوبٌ بِالْفَتْحَةِ.", "A badal of the demonstrative, in nasb: «day».", "İşaret isminden bedel, mansûb: «gün».", p="،"),
  T("وَطَالَتْ", "tala-long", "verb", ["hollow-verbs", "atf-nasaq", "in-shartiyya"], "الْوَاوُ عَاطِفَةٌ، وَطَالَ فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالتَّاءُ لِلتَّأْنِيثِ، وَفَاعِلُهُ بَعْدَهُ — وَالْجُمْلَةُ مَعْطُوفَةٌ عَلَى فِعْلِ الشَّرْطِ فِي مَحَلِّ جَزْمٍ.",
    "The waw conjoins; «lasts long», a past verb, the ta of the feminine; its doer follows — conjoined to the verb of the condition, in the seat of jazm.", "Vâv atıf; «uzar» mâzî, te'nîs tâsı; fâili sonra gelir — şart fiiline ma'tûf, mahallen meczûm.", pre=("wa",)),
  T("بِيَ", "bi", "prep", ["huruf-jarr", "ya-al-mutakallim"], "الْبَاءُ حَرْفُ جَرٍّ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ جَرٍّ" + J("بِـ«طَالَتْ»") + ".",
    "The ba with the speaker's ya (built on fatḥa before the article) — the phrase hangs on «lasts long»: «for me».", "Bâ ve mütekellim yâsı (harf-i târiften önce fetha üzere mebnî) — câr-mecrûr «tâlet»e müteallik: «bende».", segs=[("بِ", "bi", "prep"), ("يَ", "pron-1s", "pron")]),
  T("الْحَيَاةُ", "hayat", "noun", ["fail"], "فَاعِلٌ مَرْفُوعٌ بِالضَّمَّةِ.", "The doer, in raf': «life».", "Fâil, merfû: «hayat».", p="،"),
  T("نَصَرْتُكَ", "nasara", "verb", ["in-shartiyya", "al-majzum-wal-shart-wal-jaza", "maful-bihi"], "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى السُّكُونِ لِاتِّصَالِهِ بِتَاءِ الْفَاعِلِ فِي مَحَلِّ جَزْمٍ جَوَابُ الشَّرْطِ، وَالتَّاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ رَفْعٍ فَاعِلٌ، وَالْكَافُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ.",
    "A past verb built on sukūn for the doer's ta, «I (will) help you», in the seat of jazm as the answer of the condition; the ta («I») its doer, «you» its object.", "Fâil tâsı için sükûn üzere mebnî mâzî «yardım ederim», mahallen meczûm şartın cevabı; tâ fâil, «ke» mef'ûl.",
    segs=[("نَصَرْتُ", "nasara", "verb"), ("كَ", "pron-2ms", "pron")]),
  T("نَصْرًا", "nasr", "noun", ["maful-mutlaq"], "مَفْعُولٌ مُطْلَقٌ مَنْصُوبٌ بِالْفَتْحَةِ.", "The absolute object, in nasb: «a help».", "Mef'ûl-i mutlak, mansûb: «yardım»."),
  T("مُؤَزَّرًا", "muazzar", "noun", ["naat-sifa", "ism-maful"], "نَعْتٌ لِـ«نَصْرًا» مَنْصُوبٌ بِالْفَتْحَةِ.", "An adjective of «a help», in nasb: «mighty, strong».", "«Nasran»ın na'tı, mansûb: «güçlü».", p=".")]),
 SEN(3, "The revelation paused for a time, then came one part after another, and the Qurʾān began to come down.", "Vahiy bir süre kesildi, sonra ardı ardına geldi ve Kur'ân inmeye başladı.",
 [T("وَفَتَرَ", "fatara-pause", "verb", ["thulathi-mujarrad-babs", "atf-nasaq"], "الْوَاوُ اسْتِئْنَافِيَّةٌ، وَفَتَرَ فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَفَاعِلُهُ بَعْدَهُ.", "The waw opens a fresh sentence; «paused, slackened», a past verb; its doer follows.", "Vâv isti'nâfiyye; «kesildi, gevşedi» mâzî; fâili sonra gelir.", pre=("wa",)),
  T("الْوَحْيُ", "wahy", "noun", ["fail"], "فَاعِلٌ مَرْفُوعٌ بِالضَّمَّةِ.", "The doer, in raf': «the revelation».", "Fâil, merfû: «vahiy»."),
  T("زَمَانًا", "zaman", "noun", ["maful-fih"], "ظَرْفُ زَمَانٍ مَنْصُوبٌ بِالْفَتْحَةِ مُتَعَلِّقٌ بِـ«فَتَرَ».", "An adverb of time in nasb «for a time»; it hangs on «paused».", "Zaman zarfı, mansûb «bir süre»; «fetera»ya müteallik.", p="،"),
  T("ثُمَّ", "thumma", "part", ["atf-nasaq"], "حَرْفُ عَطْفٍ لِلتَّرْتِيبِ وَالتَّرَاخِي مَبْنِيٌّ عَلَى الْفَتْحِ.", "ثُمَّ «then», a conjunction of order after an interval.", "«Sümme» terâhî ile tertîb bildiren atıf harfi."),
  T("تَتَابَعَ", "tatabaa", "verb", ["form-vi-verbs"], "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى الْوَحْيِ.", "A past verb (Form VI) «came in succession»; its doer the hidden «it» (the revelation).", "Mâzî (VI. bâb) «ardı ardına geldi»; fâili gizli «hüve» (vahiy).", p="،"),
  T("وَبَدَأَ", "badaa", "verb", ["mahmuz-verbs", "afal-al-muqaraba", "atf-nasaq"], "الْوَاوُ عَاطِفَةٌ، وَبَدَأَ فِعْلٌ مَاضٍ نَاقِصٌ مِنْ أَفْعَالِ الشُّرُوعِ مَبْنِيٌّ عَلَى الْفَتْحِ، يَرْفَعُ الِاسْمَ وَخَبَرُهُ جُمْلَةٌ فِعْلِيَّةٌ فِعْلُهَا مُضَارِعٌ.",
    "The waw conjoins; «began», a defective past verb of beginning (a sister of kāda): it raises its noun, and its predicate is a clause with a present verb.", "Vâv atıf; «başladı» şurû' fiillerinden nâkıs mâzî (kâde'nin kardeşi): ismini ref' eder, haberi muzâri fiil cümlesidir.", pre=("wa",)),
  T("الْقُرْآنُ", "quran", "noun", ["afal-al-muqaraba"], "اسْمُ «بَدَأَ» مَرْفُوعٌ بِالضَّمَّةِ.", "The noun of «began», in raf': «the Qurʾān».", "«Bedee»nin ismi, merfû: «Kur'ân»."),
  T("يَنْزِلُ", "nazala", "verb", ["mudari-marfu", "afal-al-muqaraba"], "فِعْلٌ مُضَارِعٌ مَرْفُوعٌ بِالضَّمَّةِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى الْقُرْآنِ — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ خَبَرُ «بَدَأَ».",
    "A present verb in raf' «comes down»; its doer the hidden «it» (the Qurʾān) — the clause is the predicate of «began», in the seat of nasb.", "Merfû muzâri «iner»; fâili gizli «hüve» (Kur'ân) — cümle «bedee»nin haberi, mahallen mansûb.", p=".")]),
]
Q(S[0]["tokens"][2:] + S[1]["tokens"])
NEW = {
 "ada-enemy": NV("عَادَى", "ع د و", "III", "to show enmity to, to be hostile to (عَادَاهُ)", "düşmanlık etmek", level=4),
 "muazzar": NN("مُؤَزَّر", "أ ز ر", "strong, mighty (of help) — نَصْرًا مُؤَزَّرًا: with a mighty help (the passive participle of أَزَّرَ «to strengthen»)", "güçlü, kuvvetli (yardım) — «nasran müezzeran»: güçlü bir yardımla («ezzera»nın ism-i mef'ûlü)", level=6),
 "fatara-pause": NV("فَتَرَ", "ف ت ر", "I", "to pause, to slacken, to abate (فَتَرَ يَفْتُرُ فُتُورًا)", "kesilmek, gevşemek, durulmak", level=4),
 "tatabaa": NV("تَتَابَعَ", "ت ب ع", "VI", "to follow one upon another, to come in succession", "ardı ardına gelmek", level=4),
}
def _stored(key, pkg):
    v = _json.loads((ROOT / "content/samples" / pkg / "morphology.json").read_text(encoding="utf-8"))["verbs"][key]
    return _json.loads(_json.dumps(v, ensure_ascii=False))
_ad = _stored("ada-hunt", "qisas-al-nabiyyin-4")
_ad["note"] = "نَاقِصٌ مِنَ الْمُفَاعَلَةِ: عَادَاهُ يُعَادِيهِ مُعَادَاةً وَعِدَاءً: اتَّخَذَهُ عَدُوًّا — مُتَعَدٍّ."
assert _ad["mazi"][0] == "عَادَى" and _ad["mudari"][0] == "يُعَادِي", _ad["mazi"][:2]
V = {"ada-enemy": _ad,
     "fatara-pause": SG.sound1("nasara", "فَتَر", "فْتُر", "اُفْتُر", "فُتُور", "فَاتِر", None, None, None, "فَتَرَ الشَّيْءُ يَفْتُرُ فُتُورًا: سَكَنَ بَعْدَ حِدَّةٍ وَلَانَ بَعْدَ شِدَّةٍ — لَازِمٌ."),
     "tatabaa": SG.derived(SG.B6, SG.W6, "َ", "تَتَابَع", "تَتَابَع", "تَتَابَع", "تَتَابُع", "مُتَتَابِع", None, None, None, "تَتَابَعَتِ الْأُمُورُ: تَوَالَتْ وَجَاءَ بَعْضُهَا فِي إِثْرِ بَعْضٍ — لَازِمٌ.")}
GLOSS_HERE = {}
