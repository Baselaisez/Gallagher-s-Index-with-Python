"""al-Nadwī, al-Sīra al-Nabawiyya — chapter 137: «بين يدي ورقة بن نوفل» (2), Shamela p. 173, printed p. 182: the Prophet tells Waraqa what
he saw; Waraqa's words «والّذي نفسي بيده إنّك لنبيّ هذه الأمة …», the Prophet's wonder and his «أو مخرجيّ هم؟!» (the print's footnote on p. 183:
«مقتبس من حديث عائشة», al-Bukhārī no. 3). The print's detached «ب «الصّادق» وب «الأمين»» is kept as it stands: the bāʾ a token of its own before
each quoted name (the house's way with «و (الإنجيل)», ch. 134). «وأخبر رسول الله …» to «… «أو مخرجيّ هم؟!»». v373-SRC, round 7."""
from sira_common import *

N_ = 137
TITLE = {"ar": "بَيْنَ يَدَيْ وَرَقَةَ بْنِ نَوْفَلٍ (٢)",
         "en": "Before Waraqa ibn Nawfal (2)",
         "tr": "Varaka b. Nevfel'in Huzurunda (2)"}
META = {"pages": "182", "en": "The Prophet told Waraqa what he had seen; Waraqa swore that he was the prophet of this community, that the great Nāmūs that came to Moses had come to him, and that his people would deny, hurt, expel and fight him; the Prophet, known among Quraysh only as «the Truthful» and «the Trustworthy», wondered: «Will they really expel me?!» (s1–s7)",
        "tr": "Peygamber gördüklerini Varaka'ya anlattı; Varaka onun bu ümmetin peygamberi olduğuna, Mûsâ'ya gelen büyük Nâmûs'un ona geldiğine, kavminin onu yalanlayıp eziyet edeceğine, çıkaracağına ve onunla savaşacağına yemin etti; Kureyş arasında yalnız «es-Sâdık» ve «el-Emîn» diye bilinen Peygamber hayretle: «Beni çıkaracaklar mı?!» dedi (s1–s7)"}
NB = ("النَّبِيِّ", "the Prophet", "Peygamber")
WQ = ("وَرَقَةَ", "Waraqa", "Varaka")
QS = ("قَوْمِهِ (قُرَيْشٍ)", "his people (Quraysh)", "kavmi (Kureyş)")
HOCA = [("ch. 137 s2–s4, s7: Waraqa's words and the Prophet's «أَوَ مُخْرِجِيَّ هُمْ؟!» are those of ʿĀʾisha's ḥadīth of the first revelation in al-Nadwī's wording (the print's footnote: «مقتبس من حديث عائشة», al-Bukhārī no. 3; Ibn Hishām 1:238) — TO BE CHECKED",
         "Bölüm 137 s2–s4, s7: Varaka'nın sözleri ve Peygamber'in «eve muhricıyye hüm?!» sorusu, Hz. Âişe'nin ilk vahiy hadisinin en-Nedvî'nin ifadesiyle aktarılmışıdır (baskının dipnotu: «مقتبس من حديث عائشة», Buhârî no. 3; İbn Hişâm 1:238) — KONTROL EDİLECEK"),
        ("ch. 137 s7: «أَوَ مُخْرِجِيَّ هُمْ» — «مُخْرِجِيَّ» read as the predicate put first (a sound plural annexed to the ya: مُخْرِجُويَ → مُخْرِجِيَّ) and «هُمْ» the mubtadaʾ put last (Ibn Ḥajar, al-ʿAynī)",
         "Bölüm 137 s7: «eve muhricıyye hüm» — «muhricıyye» öne geçmiş haber (yâya muzâf cem-i müzekker-i sâlim: muhricûye → muhricıyye), «hüm» sonraya kalmış mübtedâ okundu (İbn Hacer, el-Aynî)"),
        ("ch. 137 s6: the print's «ب «الصّادق» وب «الأمين»» — the bāʾ apart from its quoted noun, kept as a token of its own", "Bölüm 137 s6: baskının «ب «الصّادق» وب «الأمين»» yazımı — bâ tırnaklı isminden ayrı, kendi tokeni olarak korundu"),
        ("ch. 137 s3: «النَّامُوسُ الْأَكْبَرُ» — Jibrīl, the keeper of the secret (al-Nawawī, Ibn Ḥajar)", "Bölüm 137 s3: «en-nâmûsü'l-ekber» — sır sahibi Cebrâil (Nevevî, İbn Hacer)")]
LEFT = []
ENC_NB = ("، وَالْكَافُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ", "; «you» its object", "; «ke» mef'ûlün bih")
def FUT(full, lex, g, en, tr, form, pre=()):
    """سَيُكَذِّبُونَكَ … — the sīn of the future, a present of the five verbs in raf' by the nūn, the waw its doer, «you» its object"""
    w = ("الْوَاوُ عَاطِفَةٌ، وَ", "The waw conjoins; ", "Vâv atıf; ") if pre else ("", "", "")
    sin = full.startswith(("سَ", "وَسَ"))
    s_ar = "السِّينُ حَرْفُ اسْتِقْبَالٍ، وَ" if sin else ""
    return T(full, lex, "verb", [form, "afal-khamsa", *g], w[0] + s_ar + "فِعْلٌ مُضَارِعٌ مَرْفُوعٌ بِثُبُوتِ النُّونِ لِأَنَّهُ مِنَ الْأَفْعَالِ الْخَمْسَةِ، وَالْوَاوُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ رَفْعٍ فَاعِلٌ" + ENC_NB[0] + ".",
             w[1] + ("the sīn of the future; " if sin else "") + "«" + en + "», a present verb in raf' by the nūn that stays (one of the five verbs); the waw («they») its doer" + ENC_NB[1] + ".",
             w[2] + ("istikbâl sîni; " if sin else "") + "«" + tr + "» nûnun sübûtuyla merfû muzâri (ef'âl-i hamse); vâv fâil" + ENC_NB[2] + ".",
             segs=([("وَ", "wa", "conj")] if pre else []) + ([("سَ", "sin-istiqbal", "part")] if sin else []) + [(N(full)[(2 if pre else 0) + (2 if sin else 0):-2], lex, "verb"), ("كَ", "pron-2ms", "pron")])
S = [
 SEN(1, "The Messenger of Allah (peace and blessings be upon him) told Waraqa the news of what he had seen, and Waraqa said:", "Resûlullah (sallallâhu aleyhi ve sellem) Varaka'ya gördüğünün haberini verdi; Varaka dedi ki:",
 [T("وَأَخْبَرَ", "akhbara", "verb", ["form-iv-verbs", "mafulayn"], "الْوَاوُ عَاطِفَةٌ، وَأَخْبَرَ فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَفَاعِلُهُ بَعْدَهُ، يَنْصِبُ مَفْعُولَيْنِ.", "The waw conjoins; «told», a past verb (Form IV) taking two objects; its doer follows.", "Vâv atıf; «haber verdi» mâzî (IV. bâb), iki mef'ûl alır; fâili sonra gelir.", pre=("wa",)),
  T("رَسُولُ", "rasul", "noun", ["fail", "idafa-definiteness"], "فَاعِلٌ مَرْفُوعٌ بِالضَّمَّةِ، مُضَافٌ.", "The doer, in raf', annexed: «the Messenger».", "Fâil, merfû, muzâf: «Resûl»."),
  ALLAH_J(), *SAW(),
  T("وَرَقَةَ", "waraqa-name", "propn", ["maful-bihi", "mamnu-min-sarf"], "مَفْعُولٌ بِهِ أَوَّلُ مَنْصُوبٌ بِالْفَتْحَةِ بِلَا تَنْوِينٍ لِأَنَّهُ مَمْنُوعٌ مِنَ الصَّرْفِ لِلْعَلَمِيَّةِ وَالتَّأْنِيثِ اللَّفْظِيِّ.",
    "The first object, in nasb without tanwin (a diptote): «Waraqa».", "Birinci mef'ûl, tenvinsiz mansûb (gayr-i munsarif): «Varaka»."),
  T("خَبَرَ", "khabar-news", "noun", ["mafulayn", "idafa-definiteness"], "مَفْعُولٌ بِهِ ثَانٍ مَنْصُوبٌ بِالْفَتْحَةِ، مُضَافٌ.", "The second object, in nasb, annexed: «the news of».", "İkinci mef'ûl, mansûb, muzâf: «haberi»."),
  T("مَا", "ma-mawsula", "pron", ["ism-mawsul", "idafa-definiteness"], "اسْمٌ مَوْصُولٌ بِمَعْنَى «الَّذِي» مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ.", "«What» (= that which), a relative noun, built, in the seat of jarr as the second term.", "«Mâ» ism-i mevsûl, mebnî, mahallen mecrûr muzâfun ileyh."),
  T("رَأَى", "raa", "verb", ["naqis-verbs", "mahmuz-verbs"], "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ الْمُقَدَّرِ عَلَى الْأَلِفِ لِلتَّعَذُّرِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى النَّبِيِّ — وَالْجُمْلَةُ صِلَةُ «مَا»، وَالْعَائِدُ مَحْذُوفٌ: رَآهُ.",
    "A past verb «he saw», built on a fatḥa estimated on the alif; its doer the hidden «he» (the Prophet) — the ṣila of mā, its returning pronoun left out (رَآهُ).", "Mâzî «gördü», elif üzerinde takdîrî fetha üzere mebnî; fâili gizli «hüve» (Peygamber) — «mâ»nın sılası, âid zamir hazfedildi (reâhü).", p="،"),
  T("فَقَالَ", "qala", "verb", ["hollow-verbs"], "الْفَاءُ عَاطِفَةٌ، وَقَالَ فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَفَاعِلُهُ بَعْدَهُ — وَمَا بَعْدَهُ فِي مَحَلِّ نَصْبٍ مَقُولُ الْقَوْلِ.", "The fa conjoins; «said», a past verb; its doer follows — what follows is what is said.", "Fâ atıf; «dedi» mâzî; fâili sonra gelir — sonrası mekūlü'l-kavl.", pre=("fa",)),
  T("وَرَقَةُ", "waraqa-name", "propn", ["fail", "mamnu-min-sarf"], "فَاعِلٌ مَرْفُوعٌ بِالضَّمَّةِ بِلَا تَنْوِينٍ لِأَنَّهُ مَمْنُوعٌ مِنَ الصَّرْفِ.", "The doer, in raf' without tanwin (a diptote): «Waraqa».", "Fâil, tenvinsiz merfû (gayr-i munsarif): «Varaka».", p=":")]),
 SEN(2, "«By Him in whose hand my soul is, you are the prophet of this community;", "«Canım elinde olana yemin olsun ki sen bu ümmetin peygamberisin;",
 [T("وَالَّذِي", "alladhi", "pron", ["huruf-al-qasam-fil-kafiya", "ism-mawsul"], "الْوَاوُ حَرْفُ قَسَمٍ وَجَرٍّ، وَالَّذِي اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ مُقْسَمٌ بِهِ — وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِفِعْلِ قَسَمٍ مَحْذُوفٍ: أُقْسِمُ.",
    "The waw of the oath, a jarr letter; «Him who», a relative noun in the seat of jarr, sworn by — the phrase hangs on an omitted «I swear».", "Kasem vâvı, cer harfi; «ellezî» ism-i mevsûl, mahallen mecrûr, kendisiyle yemin edilen — mahzûf «uksimu»ya müteallik.",
    segs=[("وَ", "wa-qasam", "part"), ("الَّذِي", "alladhi", "pron")]),
  T("نَفْسِي", "nafs", "noun", ["mubtada-khabar", "ya-al-mutakallim"], "مُبْتَدَأٌ مَرْفُوعٌ بِالضَّمَّةِ الْمُقَدَّرَةِ عَلَى مَا قَبْلَ يَاءِ الْمُتَكَلِّمِ، مُضَافٌ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ.",
    "The mubtadaʾ, in raf' by a ḍamma estimated before the speaker's ya: «my soul».", "Mübtedâ, mütekellim yâsından önce takdîrî dammeyle merfû: «canım».", enc="ي"),
  T("بِيَدِهِ", "bi", "prep", ["huruf-jarr", "al-bariz-al-muttasil", "mubtada-khabar"], "الْبَاءُ حَرْفُ جَرٍّ، وَيَدِ مَجْرُورٌ بِالْبَاءِ وَعَلَامَةُ جَرِّهِ الْكَسْرَةُ، مُضَافٌ، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ يَعُودُ عَلَى «الَّذِي»" + J("بِمَحْذُوفٍ خَبَرٍ") + " — وَالْجُمْلَةُ صِلَةُ الْمَوْصُولِ لَا مَحَلَّ لَهَا.",
    "The ba, a jarr letter; «His hand» in jarr, annexed to «Him» — the phrase stands for an omitted predicate; the clause is the ṣila, with no seat.", "Bâ cer harfi; «yed» mecrûr, «hû» zamirine («ellezî») muzâf — câr-mecrûr mahzûf habere müteallik; cümle sıla, mahalli yoktur.", pre=("bi",), enc="هِ", s="yad", spos="noun"),
  T("إِنَّكَ", "inna", "part", ["inna-wa-akhawatuha", "al-bariz-al-muttasil", "al-qasam-wal-shart-fil-kafiya"], "حَرْفُ تَوْكِيدٍ وَنَصْبٍ، وَالْكَافُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ نَصْبٍ اسْمُ «إِنَّ» — وَالْجُمْلَةُ جَوَابُ الْقَسَمِ لَا مَحَلَّ لَهَا.",
    "إِنَّ «truly», a particle of emphasis; «you» its noun — the clause answers the oath and has no seat.", "«İnne» te'kîd ve nasb harfi; «ke» ismi — cümle kasemin cevabı, mahalli yoktur.", enc="كَ"),
  T("لَنَبِيُّ", "nabi", "noun", ["inna-wa-akhawatuha", "idafa-definiteness"], "اللَّامُ الْمُزَحْلَقَةُ لِلتَّوْكِيدِ، وَنَبِيُّ خَبَرُ «إِنَّ» مَرْفُوعٌ بِالضَّمَّةِ، مُضَافٌ.",
    "The emphatic lam slid onto the predicate; «the prophet of», the predicate of inna, in raf', annexed.", "Habere kaydırılmış te'kîd lâmı; «nebiyyu» inne'nin haberi, merfû, muzâf.", segs=[("لَ", "lam-ibtida", "part"), ("نَبِيُّ", "nabi", "noun")]),
  T("هٰذِهِ", "hadhihi", "pron", ["asma-al-ishara-wa-sighuha", "idafa-definiteness"], "اسْمُ إِشَارَةٍ مَبْنِيٌّ عَلَى الْكَسْرِ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ.", "«This», a demonstrative, built on kasra, in the seat of jarr as the second term.", "«Hâzihî» işaret ismi, kesre üzere mebnî, mahallen mecrûr muzâfun ileyh."),
  T("الْأُمَّةِ", "umma", "noun", ["badal"], "بَدَلٌ مِنِ اسْمِ الْإِشَارَةِ مَجْرُورٌ بِالْكَسْرَةِ.", "A badal of the demonstrative, in jarr: «community».", "İşaret isminden bedel, mecrûr: «ümmet».", p="،")]),
 SEN(3, "the great Nāmūs that came to Moses has come to you,", "Mûsâ'ya gelen büyük Nâmûs sana gelmiştir;",
 [T("وَلَقَدْ", "qad", "part", ["atf-nasaq", "qad-harf", "al-qasam-wal-shart-fil-kafiya"], "الْوَاوُ عَاطِفَةٌ، وَاللَّامُ وَاقِعَةٌ فِي جَوَابِ الْقَسَمِ، وَقَدْ حَرْفُ تَحْقِيقٍ — وَالْجُمْلَةُ مَعْطُوفَةٌ عَلَى جَوَابِ الْقَسَمِ.",
    "The waw conjoins; the lam answering the oath; قَدْ, a particle of realisation — the clause is conjoined to the oath's answer.", "Vâv atıf; lâm kasemin cevabındadır; «kad» tahkîk harfi — cümle kasemin cevabına ma'tûf.",
    segs=[("وَ", "wa", "conj"), ("لَ", "lam-qasam", "part"), ("قَدْ", "qad", "part")]),
  T("جَاءَكَ", "jaa", "verb", ["hollow-verbs", "mahmuz-verbs", "al-bariz-al-muttasil", "maful-bihi"], "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ" + ENC_NB[0] + "، وَفَاعِلُهُ بَعْدَهُ.", "«came to», a past verb" + ENC_NB[1] + "; its doer follows.", "«geldi» mâzî" + ENC_NB[2] + "; fâili sonra gelir.", enc="كَ"),
  T("النَّامُوسُ", "namus", "noun", ["fail"], "فَاعِلٌ مَرْفُوعٌ بِالضَّمَّةِ.", "The doer, in raf': «the Nāmūs» (Jibrīl, the keeper of the secret).", "Fâil, merfû: «Nâmûs» (sır sahibi Cebrâil)."),
  T("الْأَكْبَرُ", "akbar", "noun", ["naat-sifa", "ism-tafdil"], "نَعْتٌ لِـ«النَّامُوسُ» مَرْفُوعٌ بِالضَّمَّةِ.", "An adjective of «the Nāmūs», in raf': «the great(est)».", "«en-Nâmûs»un na'tı, merfû: «en büyük»."),
  T("الَّذِي", "alladhi", "pron", ["ism-mawsul", "naat-sifa"], "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ نَعْتٌ ثَانٍ لِـ«النَّامُوسُ».", "«That (which)», a relative noun, built, in the seat of raf' as a second adjective of «the Nāmūs».", "«Ellezî» ism-i mevsûl, mebnî, «en-Nâmûs»un ikinci na'tı, mahallen merfû."),
  T("جَاءَ", "jaa", "verb", ["hollow-verbs", "mahmuz-verbs"], "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى «الَّذِي» — وَالْجُمْلَةُ صِلَةُ الْمَوْصُولِ لَا مَحَلَّ لَهَا.",
    "A past verb «came»; its doer the hidden «he» (that which) — the ṣila, with no seat.", "Mâzî «geldi»; fâili gizli «hüve» («ellezî») — sıla, mahalli yoktur."),
  T("مُوسَى", "musa", "propn", ["maful-bihi", "ism-maqsur-manqus", "mamnu-min-sarf"], "مَفْعُولٌ بِهِ مَنْصُوبٌ بِالْفَتْحَةِ الْمُقَدَّرَةِ عَلَى الْأَلِفِ لِلتَّعَذُّرِ، مَمْنُوعٌ مِنَ الصَّرْفِ لِلْعَلَمِيَّةِ وَالْعُجْمَةِ.",
    "The object, in nasb by a fatḥa estimated on the alif (a foreign name, a diptote): «Moses».", "Mef'ûlün bih, elif üzerinde takdîrî fethayla mansûb (yabancı alem, gayr-i munsarif): «Mûsâ».", p="،")]),
 SEN(4, "and your people will call you a liar, hurt you, drive you out and fight you.»", "kavmin seni yalanlayacak, sana eziyet edecek, seni çıkaracak ve seninle savaşacaktır.»",
 [T("وَإِنَّ", "inna", "part", ["inna-wa-akhawatuha", "atf-nasaq"], "الْوَاوُ عَاطِفَةٌ، وَإِنَّ حَرْفُ تَوْكِيدٍ وَنَصْبٍ مَبْنِيٌّ عَلَى الْفَتْحِ — وَالْجُمْلَةُ مَعْطُوفَةٌ عَلَى جَوَابِ الْقَسَمِ.",
    "The waw conjoins; إِنَّ «truly», a particle of emphasis — the clause is conjoined to the oath's answer.", "Vâv atıf; «inne» te'kîd ve nasb harfi — cümle kasemin cevabına ma'tûf.", pre=("wa",)),
  T("قَوْمَكَ", "qawm", "noun", ["inna-wa-akhawatuha", "al-bariz-al-muttasil"], "اسْمُ «إِنَّ» مَنْصُوبٌ بِالْفَتْحَةِ، مُضَافٌ، وَالْكَافُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ.", "The noun of inna, in nasb, annexed to «you»: «your people».", "İnne'nin ismi, mansûb, «ke»ye muzâf: «kavmin».", enc="كَ"),
  FUT("سَيُكَذِّبُونَكَ", "kadhdhaba", ["inna-wa-akhawatuha"], "will call you a liar", "yalanlayacaklar", "form-ii-verbs"),
  FUT("وَيُؤْذُونَكَ", "adha-verb", ["naqis-verbs", "mahmuz-verbs"], "will hurt you", "eziyet edecekler", "form-iv-verbs", pre=("wa",)),
  FUT("وَيُخْرِجُونَكَ", "akhraja", [], "will drive you out", "çıkaracaklar", "form-iv-verbs", pre=("wa",)),
  FUT("وَيُقَاتِلُونَكَ", "qatala-fight", [], "will fight you", "savaşacaklar", "form-iii-verbs", pre=("wa",))]),
 SEN(5, "The Messenger of Allah (peace and blessings be upon him) wondered when Waraqa said: They will drive you out,", "Varaka «Seni çıkaracaklar» deyince Resûlullah (sallallâhu aleyhi ve sellem) hayret etti;",
 [T("وَتَعَجَّبَ", "taajjaba", "verb", ["form-v-verbs", "atf-nasaq"], "الْوَاوُ عَاطِفَةٌ، وَتَعَجَّبَ فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَفَاعِلُهُ بَعْدَهُ.", "The waw conjoins; «wondered», a past verb (Form V); its doer follows.", "Vâv atıf; «hayret etti» mâzî (V. bâb); fâili sonra gelir.", pre=("wa",)),
  T("رَسُولُ", "rasul", "noun", ["fail", "idafa-definiteness"], "فَاعِلٌ مَرْفُوعٌ بِالضَّمَّةِ، مُضَافٌ.", "The doer, in raf', annexed: «the Messenger».", "Fâil, merfû, muzâf: «Resûl»."),
  ALLAH_J(), *SAW(),
  T("حِينَ", "hina", "noun", ["maful-fih", "idafa-definiteness"], "ظَرْفُ زَمَانٍ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ نَصْبٍ (لِإِضَافَتِهِ إِلَى جُمْلَةٍ صَدْرُهَا مَبْنِيٌّ)، مُتَعَلِّقٌ بِـ«تَعَجَّبَ».",
    "«When», an adverb of time, built on fatḥa (annexed to a clause that begins with a built verb), in the seat of nasb; it hangs on «wondered».", "«Hîne» zaman zarfı, fetha üzere mebnî (mebnî fiille başlayan cümleye muzâf), mahallen mansûb; «teaccebe»ye müteallik."),
  T("قَالَ", "qala", "verb", ["hollow-verbs", "idafa-definiteness"], "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَفَاعِلُهُ بَعْدَهُ — وَالْجُمْلَةُ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ.", "A past verb «said»; its doer follows — the clause is the second term of «when», in the seat of jarr.", "Mâzî «dedi»; fâili sonra gelir — cümle «hîne»nin muzâfun ileyhi, mahallen mecrûr."),
  T("وَرَقَةُ", "waraqa-name", "propn", ["fail", "mamnu-min-sarf"], "فَاعِلٌ مَرْفُوعٌ بِالضَّمَّةِ بِلَا تَنْوِينٍ لِأَنَّهُ مَمْنُوعٌ مِنَ الصَّرْفِ.", "The doer, in raf' without tanwin (a diptote): «Waraqa».", "Fâil, tenvinsiz merfû (gayr-i munsarif): «Varaka».", p=":"),
  T("إِنَّهُمْ", "inna", "part", ["inna-wa-akhawatuha", "al-bariz-al-muttasil"], "حَرْفُ تَوْكِيدٍ وَنَصْبٍ، وَهُمْ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ اسْمُ «إِنَّ» — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ مَقُولُ الْقَوْلِ.",
    "إِنَّ «truly»; «they» its noun — the clause is what was said.", "«İnne» te'kîd ve nasb harfi; «hüm» ismi — cümle mekūlü'l-kavl.", enc="هُمْ"),
  FUT("سَيُخْرِجُونَكَ", "akhraja", ["inna-wa-akhawatuha"], "will drive you out", "çıkaracaklar", "form-iv-verbs")]),
 SEN(6, "for he knew his standing among Quraysh: they called him and spoke to him only as «the Truthful» and «the Trustworthy».", "çünkü Kureyş yanındaki yerini biliyordu; ona yalnız «es-Sâdık» ve «el-Emîn» diye seslenir, öyle hitap ederlerdi.",
 [T("لِأَنَّهُ", "anna", "part", ["lam-taleel", "inna-wa-akhawatuha", "al-bariz-al-muttasil"], "اللَّامُ حَرْفُ جَرٍّ لِلتَّعْلِيلِ، وَأَنَّ حَرْفُ تَوْكِيدٍ وَنَصْبٍ، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ اسْمُهَا يَعُودُ عَلَى النَّبِيِّ — وَالْمَصْدَرُ الْمُؤَوَّلُ مَجْرُورٌ بِاللَّامِ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«تَعَجَّبَ».",
    "The lam of cause, a jarr letter; أَنَّ «that» with «he» (the Prophet) its noun — the maṣdar it makes is in jarr after the lam, hanging on «wondered»: «because he …».", "Ta'lîl lâmı, cer harfi; «enne» ve zamir (Peygamber) ismi — te'vîlî masdar lâmla mecrûr, «teaccebe»ye müteallik: «çünkü o …».",
    segs=[("لِ", "li", "prep"), ("أَنَّ", "anna", "part"), ("هُ", "pron-3ms", "pron")]),
  T("كَانَ", "kana", "verb", ["kana-wa-akhawatuha", "hollow-verbs", "inna-wa-akhawatuha"], "فِعْلٌ مَاضٍ نَاقِصٌ مَبْنِيٌّ عَلَى الْفَتْحِ، وَاسْمُهُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ «أَنَّ».",
    "The defective past verb «was»; its noun the hidden «he» — the clause is the predicate of anna.", "Nâkıs mâzî «idi»; ismi gizli «hüve» — cümle enne'nin haberi, mahallen merfû."),
  T("يَعْرِفُ", "arafa", "verb", ["mudari-marfu", "kana-wa-akhawatuha"], "فِعْلٌ مُضَارِعٌ مَرْفُوعٌ بِالضَّمَّةِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ خَبَرُ «كَانَ».", "A present verb in raf' «knows»; its doer the hidden «he» — the clause is the predicate of kāna.", "Merfû muzâri «bilir»; fâili gizli «hüve» — cümle kâne'nin haberi."),
  T("مَنْزِلَتَهُ", "manzila", "noun", ["maful-bihi", "al-bariz-al-muttasil"], "مَفْعُولٌ بِهِ مَنْصُوبٌ بِالْفَتْحَةِ، مُضَافٌ، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ.", "The object, in nasb, annexed to «his»: «his standing».", "Mef'ûlün bih, mansûb, «hû»ya muzâf: «yerini».", enc="هُ"),
  T("عِنْدَ", "inda", "noun", ["maful-fih", "idafa-definiteness"], "ظَرْفُ مَكَانٍ مَنْصُوبٌ بِالْفَتْحَةِ، مُضَافٌ، مُتَعَلِّقٌ بِـ«مَنْزِلَتَهُ».", "«With, among», an adverb in nasb, annexed; it hangs on «his standing».", "«İnde» zarf, mansûb, muzâf; «menziletehû»ya müteallik."),
  T("قُرَيْشٍ", "quraysh", "propn", ["idafa-definiteness"], "مُضَافٌ إِلَيْهِ مَجْرُورٌ بِالْكَسْرَةِ — مَصْرُوفٌ عَلَى إِرَادَةِ الْحَيِّ.", "The second term, in jarr, with tanwin (taken as the clan): «Quraysh».", "Muzâfun ileyh, mecrûr, tenvinli (kabile kastıyla munsarif): «Kureyş».", p="،"),
  T("فَلَا", "la-nafiya", "part", ["la-nafiya"], "الْفَاءُ عَاطِفَةٌ تُفَسِّرُ، وَلَا حَرْفُ نَفْيٍ لَا عَمَلَ لَهُ.", "The fa conjoins, explaining; لَا «not», governing nothing.", "Fâ açıklayıcı atıf; «lâ» nefy harfi, amel etmez.", pre=("fa",)),
  T("يُنَادُونَهُ", "nada", "verb", ["form-iii-verbs", "naqis-verbs", "afal-khamsa", "maful-bihi"], "فِعْلٌ مُضَارِعٌ مَرْفُوعٌ بِثُبُوتِ النُّونِ لِأَنَّهُ مِنَ الْأَفْعَالِ الْخَمْسَةِ، وَالْوَاوُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ رَفْعٍ فَاعِلٌ يَعُودُ عَلَى قُرَيْشٍ، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ — وَأَصْلُهُ: يُنَادِيُونَهُ، حُذِفَتِ الْيَاءُ وَضُمَّ مَا قَبْلَ الْوَاوِ.",
    "A present verb in raf' by the nūn (one of the five verbs) «they call»; the waw (Quraysh) its doer, «him» its object — from يُنَادِيُونَهُ: the ya dropped and the letter before the waw given ḍamma.", "Nûnun sübûtuyla merfû muzâri (ef'âl-i hamse) «seslenirler»; vâv (Kureyş) fâil, «hû» mef'ûl — aslı «yünâdiyûnehû»: yâ düştü, vâvdan önceki harf damme aldı.",
    segs=[("يُنَادُونَ", "nada", "verb"), ("هُ", "pron-3ms", "pron")]),
  T("وَلَا", "la-nafiya", "part", ["la-nafiya", "atf-nasaq"], "الْوَاوُ عَاطِفَةٌ، وَلَا حَرْفُ نَفْيٍ لَا عَمَلَ لَهُ.", "The waw conjoins; لَا «not», governing nothing.", "Vâv atıf; «lâ» nefy harfi, amel etmez.", pre=("wa",)),
  T("يُخَاطِبُونَهُ", "khataba", "verb", ["form-iii-verbs", "afal-khamsa", "maful-bihi"], "فِعْلٌ مُضَارِعٌ مَرْفُوعٌ بِثُبُوتِ النُّونِ لِأَنَّهُ مِنَ الْأَفْعَالِ الْخَمْسَةِ، وَالْوَاوُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ رَفْعٍ فَاعِلٌ، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ.",
    "A present verb in raf' by the nūn (one of the five verbs) «they address»; the waw its doer, «him» its object.", "Nûnun sübûtuyla merfû muzâri (ef'âl-i hamse) «hitap ederler»; vâv fâil, «hû» mef'ûl.", segs=[("يُخَاطِبُونَ", "khataba", "verb"), ("هُ", "pron-3ms", "pron")]),
  T("إِلَّا", "illa", "part", ["istithna-mufarragh", "istithna"], "أَدَاةُ حَصْرٍ لَا عَمَلَ لَهَا — وَالِاسْتِثْنَاءُ مُفَرَّغٌ.", "إِلَّا «only, but», governing nothing — the exception is emptied (the verbs before it negated).", "«İllâ» hasr edatı, amel etmez — istisna müferrağdır."),
  T("بِ", "bi", "prep", ["huruf-jarr"], "حَرْفُ جَرٍّ مَبْنِيٌّ عَلَى الْكَسْرِ — فَصَلَهُ الطَّبْعُ عَنْ مَجْرُورِهِ بِعَلَامَةِ التَّنْصِيصِ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«يُنَادُونَهُ».",
    "The ba «by (the name)», a jarr letter — set apart from its noun by the print's quotation mark; the phrase hangs on «they call him».", "Bâ cer harfi — baskı onu tırnakla mecrûrundan ayırır; câr-mecrûr «yünâdûnehû»ya müteallik."),
  T("الصَّادِقِ", "sadiq", "noun", ["huruf-jarr"], "اسْمٌ مَجْرُورٌ بِالْبَاءِ وَعَلَامَةُ جَرِّهِ الْكَسْرَةُ.", "A noun in jarr after the ba: «the Truthful».", "«Bi» ile mecrûr isim: «es-Sâdık»."),
  T("وَبِ", "bi", "prep", ["huruf-jarr", "atf-nasaq"], "الْوَاوُ عَاطِفَةٌ، وَالْبَاءُ حَرْفُ جَرٍّ — فَصَلَهُ الطَّبْعُ عَنْ مَجْرُورِهِ بِعَلَامَةِ التَّنْصِيصِ.", "The waw conjoins; the ba, a jarr letter — set apart from its noun by the print's quotation mark.", "Vâv atıf; bâ cer harfi — baskı onu tırnakla mecrûrundan ayırır.", pre=("wa",)),
  T("الْأَمِينِ", "amin", "noun", ["huruf-jarr"], "اسْمٌ مَجْرُورٌ بِالْبَاءِ وَعَلَامَةُ جَرِّهِ الْكَسْرَةُ.", "A noun in jarr after the ba: «the Trustworthy».", "«Bi» ile mecrûr isim: «el-Emîn».")]),
 SEN(7, "And he said in wonder: «Will they really drive me out?!»", "Hayretle: «Onlar beni çıkaracaklar mı?!» dedi.",
 [T("فَقَالَ", "qala", "verb", ["hollow-verbs"], "الْفَاءُ عَاطِفَةٌ، وَقَالَ فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى النَّبِيِّ.", "The fa conjoins; «said», a past verb; its doer the hidden «he» (the Prophet).", "Fâ atıf; «dedi» mâzî; fâili gizli «hüve» (Peygamber).", pre=("fa",)),
  T("مُتَعَجِّبًا", "mutaajjib", "noun", ["hal", "ism-fail"], "حَالٌ مِنْ فَاعِلِ «قَالَ» مَنْصُوبٌ بِالْفَتْحَةِ.", "A ḥāl of the doer of «said», in nasb: «wondering».", "«Kâle»nin fâilinden hâl, mansûb: «hayretle».", p=":"),
  T("أَوَ", "hamza-istifham", "part", ["al-istifham", "atf-nasaq"], "الْهَمْزَةُ لِلِاسْتِفْهَامِ (التَّعَجُّبِيِّ)، وَالْوَاوُ عَاطِفَةٌ عَلَى مَحْذُوفٍ أَوْ عَلَى كَلَامِ وَرَقَةَ — وَمَا بَعْدَهُ فِي مَحَلِّ نَصْبٍ مَقُولُ الْقَوْلِ.",
    "The hamza of the question (here wondering), the waw conjoining to what was said (or to an understood clause) — what follows is what is said.", "Soru hemzesi (hayret), vâv Varaka'nın sözüne (ya da takdîrî bir cümleye) atıf — sonrası mekūlü'l-kavl.",
    segs=[("أَ", "hamza-istifham", "part"), ("وَ", "wa", "conj")]),
  T("مُخْرِجِيَّ", "mukhrij", "noun", ["mubtada-khabar", "jam-mudhakkar-salim", "ya-al-mutakallim", "ism-fail"], "خَبَرٌ مُقَدَّمٌ مَرْفُوعٌ بِالْوَاوِ الْمُنْقَلِبَةِ يَاءً لِأَنَّهُ جَمْعُ مُذَكَّرٍ سَالِمٌ، وَحُذِفَتْ نُونُهُ لِلْإِضَافَةِ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ — وَأَصْلُهُ: مُخْرِجُونَ لِي ← مُخْرِجُويَ، قُلِبَتِ الْوَاوُ يَاءً وَأُدْغِمَتْ.",
    "The predicate put first, in raf' by the waw turned into ya (a sound masculine plural), its nūn dropped for the annexation; the speaker's ya, built on fatḥa, the second term — مُخْرِجُونَ + يَ → مُخْرِجُويَ: the waw became ya and merged: «those who will drive me out».",
    "Öne geçmiş haber, yâya dönen vâvla merfû (cem-i müzekker-i sâlim), izâfet için nûnu düştü; fetha üzere mebnî mütekellim yâsı muzâfun ileyh — muhricûne + ye → muhricûye: vâv yâya döndü ve idgâm edildi: «beni çıkaracak olanlar».",
    segs=[("مُخْرِجِي", "mukhrij", "noun"), ("يَ", "pron-1s", "pron")]),
  T("هُمْ", "hum", "pron", ["mubtada-khabar", "al-mabni-wal-mudmar"], "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ مُؤَخَّرٌ.", "«They», a detached pronoun, built, in the seat of raf' as the mubtadaʾ put last.", "«Hüm» munfasıl zamir, mebnî, sonraya kalmış mübtedâ, mahallen merfû.", p="؟!")]),
]
Q(S[1]["tokens"] + S[2]["tokens"] + S[3]["tokens"])
for t in S[5]["tokens"]:
    if t["surface"]["full"] in ("الصَّادِقِ", "الْأَمِينِ"): t["quoteBefore"] = "«"; t["quoteAfter"] = "»"
Q(S[6]["tokens"][2:])
NEW = {"mutaajjib": NN("مُتَعَجِّب", "ع ج ب", "wondering, astonished (the active participle of تَعَجَّبَ)", "hayret eden, şaşkın («teaccebe»nin ism-i fâili)", level=3)}
GLOSS_HERE = {"namus": ("a law; النَّامُوسُ الْأَكْبَرُ: the great keeper of secrets — Jibrīl", "kanun; «en-Nâmûsü'l-ekber»: büyük sır sahibi — Cebrâil"),
              "mukhrij": ("one who brings out, who drives out — the active participle of أَخْرَجَ (pl. مُخْرِجُونَ)", "çıkaran, süren — «ahrace»nin ism-i fâili (çoğ. muhricûn)")}
