"""al-Nadwī, al-Sīra al-Nabawiyya — chapter 118: «مثال غريب من التعصّب الدينيّ والإمعان في الافتراض والتخمين» (6), Shamela p. 162,
printed p. 170: «وشبّ رسول الله» to «ويقنع بالقوت.» — the two paragraphs under the editor's bracketed heading «[التربية الإلهية:]» (the
heading is the editor's and is not shown; the text is al-Nadwī's and stays in his section): the young man kept by Allah, «al-Amīn».
v371-N, round 3."""
from sira_common import *

N_ = 118
TITLE = {"ar": "مِثَالٌ غَرِيبٌ مِنَ التَّعَصُّبِ الدِّينِيِّ وَالْإِمْعَانِ فِي الِافْتِرَاضِ وَالتَّخْمِينِ (٦)",
         "en": "A Strange Example of Religious Bigotry and of Going Far in Supposition and Guesswork (6)",
         "tr": "Dinî Taassubun, Varsayım ve Tahminde Aşırı Gitmenin Garip Bir Örneği (6)"}
META = {"pages": "170", "en": "(under the editor's heading «Divine upbringing») he grew up kept by Allah from the filth of the Jāhiliyya — the best of his people in manliness, character, modesty, truthfulness and trust, so that they named him only «al-Amīn»; he kept the ties of kin and ate from his own work (s1–s4)",
        "tr": "(muhakkikin «İlâhî terbiye» başlığı altında) Allah'ın koruyuşuyla Câhiliye pisliklerinden uzak büyüdü — kavminin mürüvvet, ahlâk, hayâ, doğruluk ve emanette en üstünü; ona yalnız «el-Emîn» dediler; sıla-i rahim yaptı, kendi emeğinden yedi (s1–s4)"}
HOCA = []
LEFT = [("ch. 118–119: the editor's bracketed heading «[التربية الإلهية:]» (Shamela p. 162) is not shown; the paragraphs under it are al-Nadwī's and stay in his section «مثال غريب …» until his own next heading «زواجه- صلى الله عليه وسلم- من خديجة:»",
         "Bölüm 118–119: muhakkikin köşeli parantezli başlığı «[التربية الإلهية:]» (Şâmile s. 162) gösterilmedi; altındaki paragraflar Nedvî'nindir ve onun bir sonraki kendi başlığı «زواجه- صلى الله عليه وسلم- من خديجة:»ya kadar «مثال غريب …» kısmında kalır")]
HANG = lambda w, en, tr: ("بِـ«" + w + "»", "«" + en + "»", "«" + tr + "»ya")
TAALA = lambda: T("تَعَالَى", "taala", "verb", ["form-vi-verbs", "naqis-verbs", "jumla-mutarida"], "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ الْمُقَدَّرِ عَلَى الْأَلِفِ لِلتَّعَذُّرِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى اللهِ — وَالْجُمْلَةُ مُعْتَرِضَةٌ لِلتَّعْظِيمِ لَا مَحَلَّ لَهَا.",
    "«exalted is He» — a past verb built on a fatha estimated on the alif; its doer the hidden «He» (Allah) — a parenthesis of glorification with no seat.", "«teâlâ» elif üzerinde takdîrî fetha ile mebnî mâzî; fâili gizli «hüve» (Allah) — ta'zîm için ara cümle, mahalli yoktur.")
def ELAT(full, lex, case_note, en, tr, tamyiz_after=True, first=False, p=None):
    """أَفْضَلَ قَوْمِهِ / وَأَحْسَنَهُمْ …: the predicates of «كَانَ» in a row, each an elative annexed to «his people» / «them»"""
    pre = () if first else ("wa",)
    enc = "هِ" if full.endswith("هِ") and first else "هُمْ"
    ar = ("" if first else "الْوَاوُ عَاطِفَةٌ، وَ" + N(full)[2:-len(enc)] + " ") + ("خَبَرُ «كَانَ» مَنْصُوبٌ بِالْفَتْحَةِ" if first else "مَعْطُوفٌ عَلَى «أَفْضَلَ» مَنْصُوبٌ بِالْفَتْحَةِ") + "، مُضَافٌ، وَ" + PRON_AR.get(enc, enc) + " ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ — اسْمُ تَفْضِيلٍ" + case_note + "."
    return T(full, lex, "noun", ["ism-tafdil", "kana-wa-akhawatuha" if first else "atf-nasaq", "al-bariz-al-muttasil"], ar,
             ("The predicate of كَانَ" if first else "The waw conjoins; conjoined to «the best»") + ", in nasb, annexed: «" + en + "» (an elative).",
             ("Kâne'nin haberi" if first else "Vâv atıf; «efdale»ye ma'tûf") + ", mansûb, muzâf: «" + tr + "» (ism-i tafdîl).", p=p, pre=pre, enc=enc)
TAMYIZ = lambda full, lex, en, tr, p="،": T(full, lex, "noun", ["tamyiz"], "تَمْيِيزٌ مَنْصُوبٌ بِالْفَتْحَةِ.", "A specifier, in nasb: «in " + en + "».", "Temyîz, mansûb: «" + tr + " bakımından».", p=p)

S = [
 SEN(1, "The Messenger of Allah — Allah bless him and grant him peace — grew up kept by Allah the Exalted, far from the filth of the Jāhiliyya and its customs;",
     "Resûlullah — sallallâhu aleyhi ve sellem — Allah Teâlâ tarafından korunarak, Câhiliye'nin pisliklerinden ve âdetlerinden uzak büyüdü;",
 [T("وَشَبَّ", "shabba", "verb", ["doubled-verbs", "thulathi-mujarrad-babs"], "الْوَاوُ اسْتِئْنَافِيَّةٌ، وَشَبَّ فِعْلٌ مَاضٍ مُضَعَّفٌ مَبْنِيٌّ عَلَى الْفَتْحِ، وَفَاعِلُهُ بَعْدَهُ.", "The waw resumes; «grew up» is a doubled past verb built on fatha; its doer follows.", "Vâv isti'nâf içindir; «şebbe» muzaaf mâzî, fetha üzere mebnî; fâili sonra gelir.", pre=("wa",)),
  T("رَسُولُ", "rasul", "noun", ["fail", "idafa-definiteness"], "فَاعِلٌ مَرْفُوعٌ بِالضَّمَّةِ، مُضَافٌ.", "The doer, in raf', annexed: «the Messenger of».", "Fâil, merfû, muzâf: «Resûlü»."), ALLAH_J(), *SAW(),
  T("مَحْفُوظًا", "mahfuz", "noun", ["hal", "ism-maful"], "حَالٌ مِنْ «رَسُولُ» مَنْصُوبٌ بِالْفَتْحَةِ — اسْمُ مَفْعُولٍ.", "A hal of «the Messenger», in nasb: «kept, protected» (a passive participle).", "«Resûl»den hâl, mansûb: «korunmuş olarak» (ism-i mef'ûl)."),
  P_("مِنَ", "min", "by", "tarafından"),
  T("اللهِ", "allah", "propn", ["huruf-jarr"], "لَفْظُ الْجَلَالَةِ مَجْرُورٌ بِـ«مِنْ» وَعَلَامَةُ جَرِّهِ الْكَسْرَةُ" + J("بِـ«مَحْفُوظًا»") + ".", "The name of Allah, in jarr after مِنْ — the phrase hangs on «kept».", "Lafza-i celâl, «min» ile mecrûr — câr-mecrûr «mahfûzan»a müteallik."),
  TAALA(),
  T("بَعِيدًا", "baid", "noun", ["hal", "sifa-mushabbaha"], "حَالٌ ثَانِيَةٌ مَنْصُوبَةٌ بِالْفَتْحَةِ.", "A second hal, in nasb: «far».", "İkinci hâl, mansûb: «uzak olarak».", p=None),
  P_("عَنْ", "an", "from", "-den"),
  MJ("أَقْذَارِ", "qadhar", "عَنْ", HANG("بَعِيدًا", "far", "baîden"), "the filth of", ("pislikleri", "an"), mudaf=True, g=("jam-taksir",)),
  MI("الْجَاهِلِيَّةِ", "jahiliyya", "the Jāhiliyya (the age of ignorance)", "Câhiliye"),
  ATF("وَعَادَاتِهَا", "ada", ("أَقْذَارِ", "the filth", "akzâr"), "jarr", "and its customs", "ve âdetleri", p="،", enc="هَا", g=("jam-muannath-salim",))]),
 SEN(2, "and he was the best of his people in manliness, the finest of them in character, the greatest of them in modesty, the most truthful of them in speech, the greatest of them in trustworthiness, and the furthest of them from obscenity and foul talk — so that they named him among his people nothing but «al-Amīn» (the Trustworthy).",
     "Kavminin mürüvvetçe en üstünü, ahlâkça en güzeli, hayâca en ileri olanı, sözce en doğrusu, emanetçe en büyüğü, çirkin ve kaba sözden en uzak olanıydı; öyle ki kavmi içinde ona «el-Emîn»den başka ad vermediler.",
 [T("فَكَانَ", "kana", "verb", ["kana-wa-akhawatuha", "hollow-verbs"], "الْفَاءُ عَاطِفَةٌ، وَكَانَ فِعْلٌ مَاضٍ نَاقِصٌ مَبْنِيٌّ عَلَى الْفَتْحِ، وَاسْمُهُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى النَّبِيِّ.", "The fa conjoins; the defective past verb «was»; its noun the hidden «he» (the Prophet).", "Fâ atıf; nâkıs mâzî «idi»; ismi gizli «hüve» (Peygamber).", pre=("fa",)),
  T("أَفْضَلَ", "afdal", "noun", ["kana-wa-akhawatuha", "ism-tafdil", "idafa-definiteness"], "خَبَرُ «كَانَ» مَنْصُوبٌ بِالْفَتْحَةِ، مُضَافٌ — اسْمُ تَفْضِيلٍ.", "The predicate of كَانَ, in nasb, annexed: «the best of» (an elative).", "Kâne'nin haberi, mansûb, muzâf: «en üstünü» (ism-i tafdîl)."),
  MI("قَوْمِهِ", "qawm", "his people", "kavmi", note=("، مُضَافٌ، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ", ", annexed to «his»", ", muzâf; zamir muzâfun ileyh")),
  TAMYIZ("مُرُوءَةً", "muruwa", "manliness", "mürüvvet"),
  ELAT("وَأَحْسَنَهُمْ", "ahsan", "", "the finest of them", "onların en güzeli"), TAMYIZ("خُلُقًا", "khuluq", "character", "ahlâk"),
  ELAT("وَأَشَدَّهُمْ", "ashadd", "", "the greatest of them", "onların en ileri olanı"), TAMYIZ("حَيَاءً", "haya-modesty", "modesty", "hayâ"),
  ELAT("وَأَصْدَقَهُمْ", "asdaq", "", "the most truthful of them", "onların en doğrusu"), TAMYIZ("حَدِيثًا", "hadith", "speech", "söz"),
  ELAT("وَأَعْظَمَهُمْ", "azam", "", "the greatest of them", "onların en büyüğü"), TAMYIZ("أَمَانَةً", "amana-trust", "trustworthiness", "emanet"),
  ELAT("وَأَبْعَدَهُمْ", "abad", "", "the furthest of them", "onların en uzağı"),
  P_("عَنِ", "an", "from", "-den"),
  MJ("الْفُحْشِ", "fuhsh", "عَنْ", HANG("أَبْعَدَ", "furthest", "eb'ade"), "obscenity", ("çirkin söz", "an")),
  ATF("وَالْبَذَاءَةِ", "badhaa", ("الْفُحْشِ", "obscenity", "el-fuhş"), "jarr", "and foul talk", "ve kaba söz", p="،"),
  T("حَتَّى", "hatta", "part", ["ila-hatta-fi-wal-ba-fil-kafiya"], "حَرْفُ ابْتِدَاءٍ — وَالْجُمْلَةُ بَعْدَهُ مُسْتَأْنَفَةٌ لَا مَحَلَّ لَهَا.", "حَتَّى «so that», opening a new clause with no seat.", "«Hattâ» ibtidâ harfi; sonraki cümle mahalli olmayan müste'neftir."),
  T("مَا", "ma-nafiya", "part", ["anwa-ma", "istithna-mufarragh"], "حَرْفُ نَفْيٍ لَا عَمَلَ لَهُ.", "مَا «not», a letter of negation governing nothing.", "«Mâ» nefy harfi, amel etmez."),
  T("أَسْمَوْهُ", "asma-name", "verb", ["form-iv-verbs", "naqis-verbs", "mafulayn", "al-bariz-al-muttasil"], "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الضَّمِّ الْمُقَدَّرِ عَلَى الْأَلِفِ الْمَحْذُوفَةِ لِالْتِقَاءِ السَّاكِنَيْنِ، وَالْوَاوُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ رَفْعٍ فَاعِلٌ يَعُودُ عَلَى قَوْمِهِ، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ أَوَّلُ.",
    "A past verb «they named», built on a damma estimated on the alif dropped before the waw; the waw (his people) its doer; «him» the first object.", "İki sâkin karşılaşınca düşen elif üzerinde takdîrî damme ile mebnî mâzî «ad verdiler»; vâv (kavmi) fâil; zamir birinci mef'ûl.", segs=[("أَسْمَوْ", "asma-name", "verb"), ("هُ", "pron-3ms", "pron")]),
  P_("فِي", "fi", "among", "içinde"),
  MJ("قَوْمِهِ", "qawm", "فِي", HANG("أَسْمَوْهُ", "they named", "esmevhu"), "his people", ("kavmi", "fî"), enc="هِ"),
  T("إِلَّا", "illa", "part", ["istithna-mufarragh"], "أَدَاةُ حَصْرٍ لَا عَمَلَ لَهَا، وَالِاسْتِثْنَاءُ مُفَرَّغٌ.", "إِلَّا «but» — mufarragh: it restricts and governs nothing.", "«İllâ» hasr edatı, amel etmez; istisnâ müferreğdır."),
  *Q([T("الْأَمِينَ", "amin", "noun", ["mafulayn", "sifa-mushabbaha"], "مَفْعُولٌ بِهِ ثَانٍ مَنْصُوبٌ بِالْفَتْحَةِ — صِفَةٌ مُشَبَّهَةٌ صَارَتْ لَقَبًا.", "The second object, in nasb: «al-Amīn, the Trustworthy» (an adjective become a title).", "İkinci mef'ûl, mansûb: «el-Emîn» (lakap olmuş sıfat-ı müşebbehe).", p=".")], kind="name")]),
 SEN(3, "Allah the Exalted kept him from falling into what did not befit his standing — the customs of the Jāhiliyya — and what they saw no harm in, and did not raise their heads to;",
     "Allah Teâlâ onu şanına yakışmayan şeylere — Câhiliye âdetlerine —, onların hiçbir sakınca görmedikleri ve başlarını kaldırıp bakmadıkları şeylere bulaşmaktan korurdu;",
 [T("يَعْصِمُهُ", "asama", "verb", ["thulathi-mujarrad-babs", "mudari-marfu", "al-bariz-al-muttasil"], "فِعْلٌ مُضَارِعٌ مَرْفُوعٌ بِالضَّمَّةِ، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ، وَفَاعِلُهُ بَعْدَهُ — وَالْجُمْلَةُ مُسْتَأْنَفَةٌ تُبَيِّنُ مَا قَبْلَهَا.", "A present verb in raf' «keeps»; «him» its object; its doer follows — a new clause that explains what went before.", "Merfû muzâri «korur»; zamir mef'ûlün bih; fâili sonra gelir — öncesini açıklayan müste'nef cümle.", segs=[("يَعْصِمُ", "asama", "verb"), ("هُ", "pron-3ms", "pron")]),
  T("اللهُ", "allah", "propn", ["fail"], "لَفْظُ الْجَلَالَةِ فَاعِلٌ مَرْفُوعٌ بِالضَّمَّةِ.", "The name of Allah, the doer, in raf'.", "Lafza-i celâl, fâil, merfû."), TAALA(),
  P_("مِنْ", "min", "from", "-den"),
  T("أَنْ", "an-masdariyya", "part", ["an-masdariyya", "nawasib-wa-jawazim-al-mudari"], "حَرْفٌ مَصْدَرِيٌّ وَنَصْبٍ — وَالْمَصْدَرُ الْمُؤَوَّلُ مَجْرُورٌ بِـ«مِنْ»، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«يَعْصِمُهُ».", "The masdar-making أَنْ — the masdar is in jarr by مِنْ, hanging on «keeps».", "Masdar ve nasb harfi «en» — masdar «min» ile mecrûr, «ya'simuhû»ya müteallik."),
  T("يَتَوَرَّطَ", "tawarrata", "verb", ["form-v-verbs", "nawasib-wa-jawazim-al-mudari"], "فِعْلٌ مُضَارِعٌ مَنْصُوبٌ بِـ«أَنْ» وَعَلَامَةُ نَصْبِهِ الْفَتْحَةُ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ.", "A present verb in nasb after أَنْ «fall into»; its doer the hidden «he».", "«en» ile mansûb muzâri «bulaşmak»; fâili gizli «hüve»."),
  T("فِيمَا", "fi", "prep", ["huruf-jarr", "ism-mawsul"], "فِي حَرْفُ جَرٍّ، وَمَا اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ" + J("بِـ«يَتَوَرَّطَ»") + ".", "فِي, a jarr letter, with مَا «what», a relative in the seat of jarr — the phrase hangs on «fall into».", "«fî» cer harfi; «mâ» ism-i mevsûl, mahallen mecrûr — câr-mecrûr «yetevarrata»ya müteallik.", segs=[("فِي", "fi", "prep"), ("مَا", "ma-mawsula", "pron")]),
  T("لَا", "la-nafiya", "part", ["la-nafiya"], "حَرْفُ نَفْيٍ لَا عَمَلَ لَهُ.", "لَا «not».", "«Lâ» nefy harfi."),
  T("يَلِيقُ", "laqa-befit", "verb", ["hollow-verbs", "mudari-marfu"], "فِعْلٌ مُضَارِعٌ مَرْفُوعٌ بِالضَّمَّةِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى «مَا» — وَهُوَ الْعَائِدُ؛ وَالْجُمْلَةُ صِلَةُ الْمَوْصُولِ لَا مَحَلَّ لَهَا.", "A present verb in raf' «befits»; its doer the hidden «it» (the «what», the link back) — the clause is the ṣila.", "Merfû muzâri «yakışır»; fâili gizli «hüve» («mâ»; âid) — cümle sıladır."),
  T("بِشَأْنِهِ", "bi", "prep", ["huruf-jarr", "al-bariz-al-muttasil"], "الْبَاءُ حَرْفُ جَرٍّ، وَشَأْنِ مَجْرُورٌ بِالْبَاءِ وَعَلَامَةُ جَرِّهِ الْكَسْرَةُ، مُضَافٌ، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ" + J("بِـ«يَلِيقُ»") + ".", "The ba, a jarr letter; «his standing» in jarr, annexed to «his» — the phrase hangs on «befits».", "Bâ cer harfi; «şe'n» mecrûr, muzâf; zamir muzâfun ileyh — câr-mecrûr «yelîku»ya müteallik.", p="،", pre=("bi",), enc="هِ", s="shan", spos="noun"),
  P_("مِنْ", "min", "namely, of", "-den (beyân)"),
  MJ("عَادَاتِ", "ada", "مِنْ", ("بِمَحْذُوفٍ حَالٍ مِنْ «مَا» — وَمِنْ بَيَانِيَّةٌ", "an omitted hal of «what» (the explaining مِنْ)", "«mâ»nın mahzûf hâline (beyân «min»i)"), "the customs of", ("âdetleri", "min"), mudaf=True, g=("jam-muannath-salim",)),
  MI("الْجَاهِلِيَّةِ", "jahiliyya", "the Jāhiliyya", "Câhiliye", p="،"),
  T("وَمَا", "ma-mawsula", "pron", ["atf-nasaq", "ism-mawsul"], "الْوَاوُ عَاطِفَةٌ، وَمَا اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ مَعْطُوفٌ عَلَى «مَا» الْأُولَى.", "The waw conjoins; «and what» is a relative in the seat of jarr, conjoined to the first «what».", "Vâv atıf; «mâ» ism-i mevsûl, ilk «mâ»ya ma'tûf olarak mahallen mecrûr.", segs=[("وَ", "wa", "conj"), ("مَا", "ma-mawsula", "pron")]),
  T("لَا", "la-nafiya", "part", ["la-nafiya"], "حَرْفُ نَفْيٍ لَا عَمَلَ لَهُ.", "لَا «not».", "«Lâ» nefy harfi."),
  T("يَرَوْنَ", "raa", "verb", ["mahmuz-verbs", "naqis-verbs", "afal-khamsa"], "فِعْلٌ مُضَارِعٌ مَرْفُوعٌ وَعَلَامَةُ رَفْعِهِ ثُبُوتُ النُّونِ، وَالْوَاوُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ رَفْعٍ فَاعِلٌ يَعُودُ عَلَى أَهْلِ الْجَاهِلِيَّةِ — وَالْجُمْلَةُ صِلَةُ الْمَوْصُولِ لَا مَحَلَّ لَهَا.", "A present verb in raf' by the standing nun «they see»; the waw (the people of the Jāhiliyya) its doer — the clause is the ṣila.", "Nûnun sübûtuyla merfû muzâri «görürler»; vâv (Câhiliye ehli) fâil — cümle sıladır."),
  JP("بِهِ", "bi", "هِ", ("بَأْسًا", "harm", "be'sen"), ("«مَا» — وَهُوَ الْعَائِدُ", "the «what» (the link back)", "«mâ»; âid"), "in it", "onda"),
  T("بَأْسًا", "bas", "noun", ["maful-bihi"], "مَفْعُولٌ بِهِ مَنْصُوبٌ بِالْفَتْحَةِ.", "The object, in nasb: «harm».", "Mef'ûlün bih, mansûb: «sakınca».", p="،"),
  T("وَلَا", "la-nafiya", "part", ["atf-nasaq", "la-nafiya"], "الْوَاوُ عَاطِفَةٌ، وَلَا نَافِيَةٌ.", "The waw conjoins; لَا negates.", "Vâv atıf; «lâ» nefy harfi.", pre=("wa",)),
  T("يَرْفَعُونَ", "rafaa", "verb", ["thulathi-mujarrad-babs", "afal-khamsa"], "فِعْلٌ مُضَارِعٌ مَرْفُوعٌ وَعَلَامَةُ رَفْعِهِ ثُبُوتُ النُّونِ، وَالْوَاوُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ رَفْعٍ فَاعِلٌ — وَالْجُمْلَةُ مَعْطُوفَةٌ عَلَى الصِّلَةِ.", "A present verb in raf' by the standing nun «they raise»; the waw its doer — conjoined to the ṣila.", "Nûnun sübûtuyla merfû muzâri «kaldırırlar»; vâv fâil — sılaya ma'tûf."),
  JP("لَهُ", "li", "هُ", ("يَرْفَعُونَ", "raise", "yerfeûn"), ("«مَا»", "the «what»", "«mâ»"), "to it", "ona"),
  T("رَأْسًا", "ras", "noun", ["maful-bihi"], "مَفْعُولٌ بِهِ مَنْصُوبٌ بِالْفَتْحَةِ — وَ«لَا يَرْفَعُ لَهُ رَأْسًا»: لَا يُبَالِي بِهِ.", "The object, in nasb: «a head» — «not to raise one's head to it»: to pay it no heed.", "Mef'ûlün bih, mansûb: «baş» — «ona baş kaldırmaz»: aldırış etmez.", p="،")]),
 SEN(4, "He kept the ties of kinship, bore what weighs down people's shoulders, honoured guests, was a help to goodness and godfearing; and he ate from the fruit of his own work and was content with what sufficed.",
     "Sıla-i rahim yapar, insanların omuzlarını ağırlaştıran yükleri taşır, misafirlere ikram eder, iyiliğe ve takvaya yardımcı olurdu; kendi emeğinin karşılığından yer, yetecek kadarına kanaat ederdi.",
 [T("وَكَانَ", "kana", "verb", ["kana-wa-akhawatuha", "hollow-verbs"], "الْوَاوُ عَاطِفَةٌ، وَكَانَ فِعْلٌ مَاضٍ نَاقِصٌ مَبْنِيٌّ عَلَى الْفَتْحِ، وَاسْمُهُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ.", "The waw conjoins; the defective past verb «was»; its noun the hidden «he».", "Vâv atıf; nâkıs mâzî «idi»; ismi gizli «hüve».", pre=("wa",)),
  T("وَاصِلًا", "wasil", "noun", ["kana-wa-akhawatuha", "ism-fail"], "خَبَرُ «كَانَ» مَنْصُوبٌ بِالْفَتْحَةِ — اسْمُ فَاعِلٍ.", "The predicate of كَانَ, in nasb: «one who keeps (ties)» (an active participle).", "Kâne'nin haberi, mansûb: «gözeten» (ism-i fâil)."),
  T("لِلرَّحِمِ", "li", "prep", ["huruf-jarr"], "اللَّامُ حَرْفُ جَرٍّ تُقَوِّي عَمَلَ اسْمِ الْفَاعِلِ، وَالرَّحِمِ مَجْرُورٌ بِاللَّامِ وَعَلَامَةُ جَرِّهِ الْكَسْرَةُ" + J("بِـ«وَاصِلًا»") + ".", "The lam strengthening the participle; «the (ties of) kinship» in jarr — the phrase hangs on «keeping».", "İsm-i fâilin amelini güçlendiren lâm; «er-rahim» mecrûr — câr-mecrûr «vâsılen»e müteallik.", p="،", pre=("li",), s="rahim-womb", spos="noun"),
  T("حَامِلًا", "hamil", "noun", ["kana-wa-akhawatuha", "ism-fail"], "خَبَرٌ ثَانٍ لِـ«كَانَ» مَنْصُوبٌ بِالْفَتْحَةِ.", "A second predicate of كَانَ, in nasb: «bearing».", "Kâne'nin ikinci haberi, mansûb: «taşıyan»."),
  T("لِمَا", "li", "prep", ["huruf-jarr", "ism-mawsul"], "اللَّامُ حَرْفُ جَرٍّ تُقَوِّي عَمَلَ اسْمِ الْفَاعِلِ، وَمَا اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ" + J("بِـ«حَامِلًا»") + ".", "The lam strengthening the participle, with مَا «what», a relative in the seat of jarr — the phrase hangs on «bearing».", "Lâm ve «mâ» ism-i mevsûl, mahallen mecrûr — câr-mecrûr «hâmilen»e müteallik.", segs=[("لِ", "li", "prep"), ("مَا", "ma-mawsula", "pron")]),
  T("يُثْقِلُ", "athqala", "verb", ["form-iv-verbs", "mudari-marfu"], "فِعْلٌ مُضَارِعٌ مَرْفُوعٌ بِالضَّمَّةِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى «مَا» — وَهُوَ الْعَائِدُ؛ وَالْجُمْلَةُ صِلَةُ الْمَوْصُولِ لَا مَحَلَّ لَهَا.", "A present verb in raf' «weighs down»; its doer the hidden «it» (the «what», the link back) — the clause is the ṣila.", "Merfû muzâri «ağırlaştırır»; fâili gizli «hüve» («mâ»; âid) — cümle sıladır."),
  T("كَوَاهِلَ", "kahil", "noun", ["maful-bihi", "idafa-definiteness", "jam-taksir"], "مَفْعُولٌ بِهِ مَنْصُوبٌ بِالْفَتْحَةِ، مُضَافٌ — جَمْعُ «كَاهِلٍ».", "The object, in nasb, annexed: «the shoulders of» (plural of كَاهِل).", "Mef'ûlün bih, mansûb, muzâf: «omuzları» («kâhil»in cemi)."),
  MI("النَّاسِ", "nas", "people", "insanlar", p="،"),
  T("مُكْرِمًا", "mukrim", "noun", ["kana-wa-akhawatuha", "ism-fail", "form-iv-verbs"], "خَبَرٌ ثَالِثٌ لِـ«كَانَ» مَنْصُوبٌ بِالْفَتْحَةِ.", "A third predicate of كَانَ, in nasb: «honouring».", "Kâne'nin üçüncü haberi, mansûb: «ikram eden»."),
  T("لِلضُّيُوفِ", "li", "prep", ["huruf-jarr", "jam-taksir"], "اللَّامُ حَرْفُ جَرٍّ تُقَوِّي عَمَلَ اسْمِ الْفَاعِلِ، وَالضُّيُوفِ مَجْرُورٌ بِاللَّامِ وَعَلَامَةُ جَرِّهِ الْكَسْرَةُ" + J("بِـ«مُكْرِمًا»") + " — جَمْعُ «ضَيْفٍ».", "The lam strengthening the participle; «guests» (plural of ضَيْف) in jarr — the phrase hangs on «honouring».", "İsm-i fâilin amelini güçlendiren lâm; «ed-duyûf» («dayf»ın cemi) mecrûr — câr-mecrûr «mukrimen»e müteallik.", p="،", pre=("li",), s="dayf", spos="noun"),
  T("عَوْنًا", "awn", "noun", ["kana-wa-akhawatuha", "masdar"], "خَبَرٌ رَابِعٌ لِـ«كَانَ» مَنْصُوبٌ بِالْفَتْحَةِ — مَصْدَرٌ وُصِفَ بِهِ.", "A fourth predicate of كَانَ, in nasb: «a help» (a masdar used to describe).", "Kâne'nin dördüncü haberi, mansûb: «yardım» (vasıf olarak kullanılan masdar)."),
  P_("عَلَى", "ala", "to, toward", "-e"),
  MJ("الْبِرِّ", "birr", "عَلَى", HANG("عَوْنًا", "a help", "avnen"), "goodness", ("iyilik", "alâ")),
  T("وَالتَّقْوَى", "taqwa", "noun", ["atf-nasaq"], "الْوَاوُ عَاطِفَةٌ، وَالتَّقْوَى مَعْطُوفٌ عَلَى «الْبِرِّ» مَجْرُورٌ بِكَسْرَةٍ مُقَدَّرَةٍ عَلَى الْأَلِفِ لِلتَّعَذُّرِ.", "The waw conjoins; «and godfearing» is conjoined to «goodness», in jarr by a kasra estimated on the alif.", "Vâv atıf; «et-takvâ» «el-birr»e ma'tûf, elif üzerinde takdîrî kesre ile mecrûr.", p="،", pre=("wa",)),
  T("وَكَانَ", "kana", "verb", ["kana-wa-akhawatuha", "hollow-verbs"], "الْوَاوُ عَاطِفَةٌ، وَكَانَ فِعْلٌ مَاضٍ نَاقِصٌ مَبْنِيٌّ عَلَى الْفَتْحِ، وَاسْمُهُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ.", "The waw conjoins; the defective past verb «was»; its noun the hidden «he».", "Vâv atıf; nâkıs mâzî «idi»; ismi gizli «hüve».", pre=("wa",)),
  T("يَأْكُلُ", "akala", "verb", ["thulathi-mujarrad-babs", "mahmuz-verbs", "mudari-marfu", "kana-wa-akhawatuha"], "فِعْلٌ مُضَارِعٌ مَرْفُوعٌ بِالضَّمَّةِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ خَبَرُ «كَانَ».", "A present verb in raf' «ate»; its doer the hidden «he» — the clause is the predicate of كَانَ.", "Merfû muzâri «yerdi»; fâili gizli «hüve» — cümle kâne'nin haberi."),
  P_("مِنْ", "min", "from", "-den"),
  MJ("نَتِيجَةِ", "natija", "مِنْ", HANG("يَأْكُلُ", "ate", "ye'kulu"), "the fruit (result) of", ("karşılığı", "min"), mudaf=True),
  MI("عَمَلِهِ", "amal-work", "his work", "emeği", note=("، مُضَافٌ، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ", ", annexed to «his»", ", muzâf; zamir muzâfun ileyh"), p="،"),
  T("وَيَقْنَعُ", "lb-qania", "verb", ["thulathi-mujarrad-babs", "mudari-marfu", "atf-nasaq"], "الْوَاوُ عَاطِفَةٌ، وَيَقْنَعُ فِعْلٌ مُضَارِعٌ مَرْفُوعٌ بِالضَّمَّةِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ — وَالْجُمْلَةُ مَعْطُوفَةٌ عَلَى «يَأْكُلُ».", "The waw conjoins; «and was content» is a present verb in raf'; its doer the hidden «he» — conjoined to «ate».", "Vâv atıf; «yakneu» merfû muzâri; fâili gizli «hüve» — «ye'kulu»ya ma'tûf.", pre=("wa",)),
  T("بِالْقُوتِ", "bi", "prep", ["huruf-jarr"], "الْبَاءُ حَرْفُ جَرٍّ، وَالْقُوتِ مَجْرُورٌ بِالْبَاءِ وَعَلَامَةُ جَرِّهِ الْكَسْرَةُ" + J("بِـ«يَقْنَعُ»") + ".", "The ba, a jarr letter; «what suffices (to live)» in jarr — the phrase hangs on «was content».", "Bâ cer harfi; «el-kût» mecrûr — câr-mecrûr «yakneu»ya müteallik.", p=".", pre=("bi",), s="qut", spos="noun")]),
]
NEW = {
 "qadhar": NN("قَذَر", "ق ذ ر", "filth, uncleanness (pl. أَقْذَار)", "pislik (cemi: akzâr)", level=5),
 "asdaq": NN("أَصْدَق", "ص د ق", "more truthful, most truthful (elative of صَادِق)", "daha doğru, en doğru", level=5),
 "fuhsh": NN("فُحْش", "ف ح ش", "obscenity, foul conduct", "çirkinlik, hayâsızca söz", level=5),
 "badhaa": NN("بَذَاءَة", "ب ذ و", "foul talk, scurrility", "kaba ve çirkin söz", level=6),
 "athqala": NV("أَثْقَلَ", "ث ق ل", "IV", "to weigh down, to burden", "ağırlaştırmak, yük olmak", level=5),
 "natija": NN("نَتِيجَة", "ن ت ج", "a result, the fruit (of)", "netice, sonuç", level=5),
}
V = {"athqala": SG.derived(SG.B4, SG.W4, "ُ", "أَثْقَل", "ثْقِل", "أَثْقِل", "إِثْقَال", "مُثْقِل", "مُثْقَل", "أُثْقِلَ", "يُثْقَلُ", "أَثْقَلَهُ يُثْقِلُهُ: حَمَّلَهُ مَا يَشُقُّ عَلَيْهِ.")}
