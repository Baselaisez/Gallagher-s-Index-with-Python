"""al-Nadwī, al-Sīra al-Nabawiyya — chapter 134: «في بيت خديجة رضي الله عنها» (2), Shamela p. 172, printed p. 181: the section's second
paragraph — Khadīja asks, the Prophet tells her the story; who she was; her cousin Waraqa ibn Nawfal, who had become a Christian and read the
scriptures; what she rejected in the people of Mecca. «وسألت خديجة- رضي الله عنها- عن السّبب» … «والأذهان المستقيمة.» The print's separated
«و (الإنجيل)» is kept as it stands: a «وَ» of its own and the bracketed name. v373-SRC, round 7."""
from sira_common import *

N_ = 134
TITLE = {"ar": "فِي بَيْتِ خَدِيجَةَ رَضِيَ اللهُ عَنْهَا (٢)",
         "en": "In the House of Khadīja (may Allah be pleased with her) (2)",
         "tr": "Hz. Hatice'nin Evinde (radıyallâhu anhâ) (2)"}
META = {"pages": "181", "en": "Khadīja asked him the cause and he told her the story; she was wise and virtuous and had heard of prophethood, the prophets and the angels; she used to visit her cousin Waraqa ibn Nawfal, who had become a Christian, read the scriptures and heard from the people of the Torah and the Gospel; and she rejected in the people of Mecca what sound nature rejects (s1–s5)",
        "tr": "Hz. Hatice sebebini sordu, o da başından geçeni anlattı; Hatice akıllı ve faziletli idi, nübüvveti, peygamberleri ve melekleri işitmişti; Hristiyan olmuş, kitapları okumuş, Tevrat ve İncil ehlinden dinlemiş amcasının oğlu Varaka b. Nevfel'i ziyaret ederdi; Mekke halkında selim fıtratın reddettiği şeyleri reddederdi (s1–s5)"}
HOCA = [("ch. 134 s2: «وَكَانَتْ عَاقِلَةً فَاضِلَةً، سَمِعَتْ …» — «فَاضِلَةً» and the clause «سَمِعَتْ …» read as further predicates of «كَانَ»; «فَاضِلَةً» an adjective of «عَاقِلَةً» and the clause a ḥāl are also read",
         "Bölüm 134 s2: «ve kânet âkıleten fâdıleten, semiat …» — «fâdıleten» ve «semiat …» cümlesi kâne'nin ikinci ve üçüncü haberi okundu; «fâdıleten»in «âkıleten»in sıfatı, cümlenin hâl olması da okunur"),
        ("ch. 134 s3: «وَرَقَةَ» a badal of «ابْنَ عَمِّهَا», a diptote (a name with the feminine ta)", "Bölüm 134 s3: «Varakate» «ibne ammihâ»dan bedel, gayr-i munsarif (te'nîs tâlı isim)"),
        ("ch. 134 s4: the print's «و (الإنجيل)» — the conjunction stands apart from its bracketed noun; kept as a token of its own", "Bölüm 134 s4: baskının «و (الإنجيل)» yazımı — atıf harfi parantezli isminden ayrı durur; kendi tokeni olarak korundu"),
        ("ch. 134 s5: «مَا يُنْكِرُهُ أَهْلُ الْفِطْرَةِ» — «مَا» read as the relative, the object of «تُنْكِرُ»; «مِنْ أَهْلِ مَكَّةَ» read on «تُنْكِرُ» (she disapproved in them)", "Bölüm 134 s5: «mâ yünkiruhû ehlü'l-fıtra» — «mâ» ism-i mevsûl, «tünkiru»nun mef'ûlü okundu; «min ehli Mekke» «tünkiru»ya müteallik")]
LEFT = [("ch. 134: the section «في بيت خديجة» continues on p. 173 («وكانت من أعرف الناس …», Khadīja's words «كلّا! والله ما يخزيك الله أبدا …»), then Waraqa under the editor's bracketed «[بين يدي ورقة بن نوفل:]» — the next parts",
         "Bölüm 134: «في بيت خديجة» kısmı s. 173'te devam eder («وكانت من أعرف الناس …», Hz. Hatice'nin «كلّا! والله ما يخزيك الله أبدا …» sözleri), sonra naşirin köşeli parantezli «[بين يدي ورقة بن نوفل:]» başlığı altında Varaka — sonraki kısımlar")]
KH = ("خَدِيجَةَ", "Khadīja", "Hatice")
WQ = ("وَرَقَةَ", "Waraqa", "Varaka")
def KANAT(note=("", "", ""), who=KH, fem=True):
    if fem:
        return T("وَكَانَتْ", "kana", "verb", ["kana-wa-akhawatuha", "hollow-verbs", "atf-nasaq"],
                 "الْوَاوُ عَاطِفَةٌ، وَكَانَ فِعْلٌ مَاضٍ نَاقِصٌ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالتَّاءُ لِلتَّأْنِيثِ، وَاسْمُهَا ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هِيَ، يَعُودُ عَلَى " + who[0] + note[0] + ".",
                 "The waw conjoins; the defective past verb «was», the ta of the feminine; its noun the hidden «she» (" + who[1] + ")" + note[1] + ".",
                 "Vâv atıf; nâkıs mâzî «idi», te'nîs tâsı; ismi gizli «hiye» (" + who[2] + ")" + note[2] + ".", pre=("wa",))
    return T("وَكَانَ", "kana", "verb", ["kana-wa-akhawatuha", "hollow-verbs", "atf-nasaq"],
             "الْوَاوُ عَاطِفَةٌ، وَكَانَ فِعْلٌ مَاضٍ نَاقِصٌ مَبْنِيٌّ عَلَى الْفَتْحِ، وَاسْمُهُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى " + who[0] + note[0] + ".",
             "The waw conjoins; the defective past verb «was»; its noun the hidden «he» (" + who[1] + ")" + note[1] + ".",
             "Vâv atıf; nâkıs mâzî «idi»; ismi gizli «hüve» (" + who[2] + ")" + note[2] + ".", pre=("wa",))
KHK = (" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ خَبَرُ «كَانَ»", " — the clause is the predicate of kāna", " — cümle kâne'nin haberi")
S = [
 SEN(1, "Khadīja (may Allah be pleased with her) asked him the cause, and he told her the story;", "Hz. Hatice (Allah ondan razı olsun) sebebini sordu, o da ona başından geçeni anlattı;",
 [T("وَسَأَلَتْ", "saala", "verb", ["thulathi-mujarrad-babs", "mahmuz-verbs", "hadhf-al-maful"], "الْوَاوُ عَاطِفَةٌ، وَسَأَلَ فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالتَّاءُ لِلتَّأْنِيثِ، وَفَاعِلُهُ بَعْدَهُ، وَمَفْعُولُهُ الْأَوَّلُ مَحْذُوفٌ: سَأَلَتْهُ.",
    "The waw conjoins; «asked», a past verb, the ta of the feminine; its doer follows, its first object (him) left out.", "Vâv atıf; «sordu» mâzî, te'nîs tâsı; fâili sonra gelir, birinci mef'ûlü (onu) hazfedildi.", pre=("wa",)),
  T("خَدِيجَةُ", "khadija", "propn", ["fail", "mamnu-min-sarf"], "فَاعِلٌ مَرْفُوعٌ بِالضَّمَّةِ بِلَا تَنْوِينٍ لِأَنَّهُ مَمْنُوعٌ مِنَ الصَّرْفِ لِلْعَلَمِيَّةِ وَالتَّأْنِيثِ.",
    "The doer, in raf' without tanwin (a diptote: a feminine proper name): «Khadīja».", "Fâil, tenvinsiz merfû (alemiyyet ve te'nîs: gayr-i munsarif): «Hatice».", p="—"),
  T("رَضِيَ", "radiya", "verb", ["thulathi-mujarrad-babs", "naqis-verbs", "jumla-mutarida"], "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، لَفْظُهُ خَبَرٌ وَمَعْنَاهُ الدُّعَاءُ — وَالْجُمْلَةُ دُعَائِيَّةٌ مُعْتَرِضَةٌ لَا مَحَلَّ لَهَا مِنَ الْإِعْرَابِ.",
    "«may (Allah) be pleased» — a past verb, a statement in form and a prayer in meaning; set in between, it has no seat.", "«razı olsun» — mâzî, lafzı haber anlamı duâ; araya girmiştir, mahalli yoktur."),
  T("اللهُ", "allah", "propn", ["fail"], "لَفْظُ الْجَلَالَةِ فَاعِلٌ مَرْفُوعٌ بِالضَّمَّةِ.", "The name of Allah, the doer, in raf'.", "Lafza-i celâl, fâil, merfû."),
  JP("عَنْهَا", "an", "هَا", ("رَضِيَ", "be pleased", "radıye"), KH, "with her", "ondan", p="—"),
  T("عَنِ", "an", "prep", ["huruf-jarr"], "حَرْفُ جَرٍّ، وَحُرِّكَ بِالْكَسْرِ لِالْتِقَاءِ السَّاكِنَيْنِ.", "A jarr letter «about», given kasra before the article.", "Cer harfi «-den», iki sâkin buluştuğu için kesre aldı."),
  MJ("السَّبَبِ", "sabab", "عَنْ", ("بِـ«سَأَلَتْ»", "«asked»", "«seelet»e"), "the cause", ("sebep", "an"), p="،"),
  T("فَقَصَّ", "qassa", "verb", ["doubled-verbs", "atf-nasaq"], "الْفَاءُ عَاطِفَةٌ، وَقَصَّ فِعْلٌ مَاضٍ مُضَاعَفٌ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى النَّبِيِّ.",
    "The fa conjoins; «told», a doubled past verb; its doer the hidden «he» (the Prophet).", "Fâ atıf; «anlattı» muzâaf mâzî; fâili gizli «hüve» (Peygamber).", pre=("fa",)),
  JP("عَلَيْهَا", "ala", "هَا", ("قَصَّ", "told", "kassa"), KH, "to her", "ona"),
  T("الْقِصَّةَ", "qissa", "noun", ["maful-bihi"], "مَفْعُولٌ بِهِ مَنْصُوبٌ بِالْفَتْحَةِ.", "The object, in nasb: «the story».", "Mef'ûlün bih, mansûb: «kıssa».", p="،")]),
 SEN(2, "she was wise and virtuous; she had heard of prophethood, the prophets and the angels;", "o akıllı ve faziletli idi; nübüvveti, peygamberleri ve melekleri işitmişti;",
 [KANAT(),
  T("عَاقِلَةً", "aqil", "noun", ["kana-wa-akhawatuha", "ism-fail"], "خَبَرُ «كَانَ» مَنْصُوبٌ بِالْفَتْحَةِ.", "The predicate of kāna, in nasb: «wise».", "Kâne'nin haberi, mansûb: «akıllı»."),
  T("فَاضِلَةً", "fadil", "noun", ["kana-wa-akhawatuha", "ism-fail"], "خَبَرٌ ثَانٍ لِـ«كَانَ» مَنْصُوبٌ بِالْفَتْحَةِ.", "A second predicate of kāna, in nasb: «virtuous».", "Kâne'nin ikinci haberi, mansûb: «faziletli».", p="،"),
  T("سَمِعَتْ", "samia", "verb", ["thulathi-mujarrad-babs", "kana-wa-akhawatuha"], "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالتَّاءُ لِلتَّأْنِيثِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هِيَ — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ خَبَرٌ ثَالِثٌ لِـ«كَانَ».",
    "A past verb «she heard», the ta of the feminine; its doer the hidden «she» — the clause is a third predicate of kāna.", "Mâzî «işitti», te'nîs tâsı; fâili gizli «hiye» — cümle kâne'nin üçüncü haberi."),
  T("بِالنُّبُوَّةِ", "bi", "prep", ["huruf-jarr"], "الْبَاءُ حَرْفُ جَرٍّ، وَالنُّبُوَّةِ مَجْرُورٌ بِالْبَاءِ وَعَلَامَةُ جَرِّهِ الْكَسْرَةُ" + J("بِـ«سَمِعَتْ»") + ".",
    "The ba, a jarr letter; «prophethood» in jarr — the phrase hangs on «she heard».", "Bâ cer harfi; «en-nübüvve» mecrûr — câr-mecrûr «semiat»e müteallik.", pre=("bi",), s="nubuwwa", spos="noun"),
  ATF("وَالْأَنْبِيَاءِ", "nabi", ("النُّبُوَّةِ", "prophethood", "nübüvvet"), "jarr", "and the prophets", "ve peygamberler"),
  ATF("وَالْمَلَائِكَةِ", "malak", ("النُّبُوَّةِ", "prophethood", "nübüvvet"), "jarr", "and the angels", "ve melekler", p="،")]),
 SEN(3, "and she used to visit her cousin, Waraqa ibn Nawfal;", "amcasının oğlu Varaka b. Nevfel'i ziyaret ederdi;",
 [KANAT(),
  T("تَزُورُ", "zara", "verb", ["hollow-verbs", "mudari-marfu", "kana-wa-akhawatuha"], "فِعْلٌ مُضَارِعٌ مَرْفُوعٌ بِالضَّمَّةِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هِيَ" + KHK[0] + ".",
    "A present verb in raf' «she visits»; its doer the hidden «she»" + KHK[1] + ".", "Merfû muzâri «ziyaret eder»; fâili gizli «hiye»" + KHK[2] + "."),
  T("ابْنَ", "ibn", "noun", ["maful-bihi", "idafa-definiteness"], "مَفْعُولٌ بِهِ مَنْصُوبٌ بِالْفَتْحَةِ، مُضَافٌ.", "The object, in nasb, annexed: «the son of».", "Mef'ûlün bih, mansûb, muzâf: «oğlu»."),
  T("عَمِّهَا", "amm-uncle", "noun", ["idafa-definiteness", "al-bariz-al-muttasil"], "مُضَافٌ إِلَيْهِ مَجْرُورٌ بِالْكَسْرَةِ، مُضَافٌ، وَهَا ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ.",
    "The second term, in jarr, annexed to «her»: «her (paternal) uncle».", "Muzâfun ileyh, mecrûr, «hâ» zamirine muzâf: «amcası».", enc="هَا"),
  T("وَرَقَةَ", "waraqa-name", "propn", ["badal", "mamnu-min-sarf"], "بَدَلٌ مِنْ «ابْنَ» مَنْصُوبٌ بِالْفَتْحَةِ بِلَا تَنْوِينٍ لِأَنَّهُ مَمْنُوعٌ مِنَ الصَّرْفِ لِلْعَلَمِيَّةِ وَالتَّأْنِيثِ اللَّفْظِيِّ — وَلَمْ يُنَوَّنْ أَيْضًا لِأَنَّهُ مَوْصُوفٌ بِـ«ابْن».",
    "A badal of «the son of», in nasb without tanwin (a diptote: a proper name with the feminine ta): «Waraqa».", "«İbne»den bedel, tenvinsiz mansûb (alemiyyet ve lafzî te'nîs: gayr-i munsarif): «Varaka»."),
  T("بْنَ", "ibn-bn", "noun", ["naat-sifa", "idafa-definiteness"], "نَعْتٌ لِـ«وَرَقَةَ» مَنْصُوبٌ بِالْفَتْحَةِ، مُضَافٌ — وَحُذِفَتْ أَلِفُهُ خَطًّا لِوُقُوعِهِ بَيْنَ عَلَمَيْنِ.",
    "An adjective of «Waraqa», in nasb, annexed — its alif dropped in writing between two names: «son of».", "«Varaka»nın na'tı, mansûb, muzâf — iki alem arasında olduğu için elifi yazıda düşer: «oğlu»."),
  MI("نَوْفَلٍ", "nawfal", "Nawfal", "Nevfel", p="،")]),
 SEN(4, "who had become a Christian, read the scriptures, and heard from the people of the Torah and the Gospel;", "o Hristiyan olmuş, kitapları okumuş, Tevrat ve İncil ehlinden dinlemişti;",
 [KANAT(who=WQ, fem=False),
  T("قَدْ", "qad", "part", ["qad-harf"], "حَرْفُ تَحْقِيقٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "قَدْ, a particle of realisation.", "«Kad» tahkîk harfi."),
  T("تَنَصَّرَ", "tanassara", "verb", ["form-v-verbs", "kana-wa-akhawatuha"], "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ" + KHK[0] + ".",
    "A past verb «had become a Christian»; its doer the hidden «he»" + KHK[1] + ".", "Mâzî «Hristiyan olmuştu»; fâili gizli «hüve»" + KHK[2] + ".", p="،"),
  T("وَقَرَأَ", "qaraa", "verb", ["mahmuz-verbs", "atf-nasaq"], "الْوَاوُ عَاطِفَةٌ، وَقَرَأَ فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ — وَالْجُمْلَةُ مَعْطُوفَةٌ عَلَى خَبَرِ «كَانَ».",
    "The waw conjoins; «read», a past verb; its doer the hidden «he» — conjoined to the predicate of kāna.", "Vâv atıf; «okudu» mâzî; fâili gizli «hüve» — kâne'nin haberine ma'tûf.", pre=("wa",)),
  T("الْكُتُبَ", "kitab", "noun", ["maful-bihi", "jam-taksir"], "مَفْعُولٌ بِهِ مَنْصُوبٌ بِالْفَتْحَةِ — جَمْعُ كِتَابٍ.", "The object, in nasb: «the books (the scriptures)» — the plural of kitāb.", "Mef'ûlün bih, mansûb: «kitaplar» — «kitâb»ın çoğulu.", p="،"),
  T("وَسَمِعَ", "samia", "verb", ["thulathi-mujarrad-babs", "atf-nasaq"], "الْوَاوُ عَاطِفَةٌ، وَسَمِعَ فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ.",
    "The waw conjoins; «heard», a past verb; its doer the hidden «he».", "Vâv atıf; «işitti» mâzî; fâili gizli «hüve».", pre=("wa",)),
  P_("مِنْ", "min", "from", "-den"),
  MJ("أَهْلِ", "ahl", "مِنْ", ("بِـ«سَمِعَ»", "«heard»", "«semia»ya"), "the people of", ("ehli", "min"), mudaf=True),
  MI("التَّوْرَاةِ", "tawrat", "the Torah", "Tevrat"),
  T("وَ", "wa", "conj", ["atf-nasaq"], "حَرْفُ عَطْفٍ مَبْنِيٌّ عَلَى الْفَتْحِ — فَصَلَهُ الطَّبْعُ عَنْ مَعْطُوفِهِ بِالْقَوْسِ.", "The waw «and», a conjunction — set apart from its noun by the print's bracket.", "Vâv atıf harfi — baskı onu parantezle ma'tûfundan ayırır."),
  T("الْإِنْجِيلِ", "injil", "propn", ["atf-nasaq"], "مَعْطُوفٌ عَلَى «التَّوْرَاةِ» مَجْرُورٌ بِالْكَسْرَةِ.", "Conjoined to «the Torah», in jarr: «the Gospel».", "«et-Tevrât»a ma'tûf, mecrûr: «İncil».", p="،")]),
 SEN(5, "and she rejected in the people of Mecca what the people of sound nature and upright minds reject.", "Mekke halkında selim fıtrat ve doğru akıl sahiplerinin reddettiği şeyleri reddederdi.",
 [KANAT(),
  T("تُنْكِرُ", "ankara", "verb", ["form-iv-verbs", "mudari-marfu", "kana-wa-akhawatuha"], "فِعْلٌ مُضَارِعٌ مَرْفُوعٌ بِالضَّمَّةِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هِيَ" + KHK[0] + ".",
    "A present verb in raf' «rejects»; its doer the hidden «she»" + KHK[1] + ".", "Merfû muzâri «reddeder»; fâili gizli «hiye»" + KHK[2] + "."),
  P_("مِنْ", "min", "in", "-de"),
  MJ("أَهْلِ", "ahl", "مِنْ", ("بِـ«تُنْكِرُ»", "«rejects»", "«tünkiru»ya"), "the people of", ("ehli", "min"), mudaf=True),
  T("مَكَّةَ", "makka", "propn", ["idafa-definiteness", "mamnu-min-sarf"], "مُضَافٌ إِلَيْهِ مَجْرُورٌ وَعَلَامَةُ جَرِّهِ الْفَتْحَةُ نِيَابَةً عَنِ الْكَسْرَةِ لِأَنَّهُ مَمْنُوعٌ مِنَ الصَّرْفِ لِلْعَلَمِيَّةِ وَالتَّأْنِيثِ.",
    "The second term, in jarr by the fatḥa standing for the kasra (a diptote: a feminine place-name): «Mecca».", "Muzâfun ileyh, kesre yerine fetha ile mecrûr (alemiyyet ve te'nîs: gayr-i munsarif): «Mekke»."),
  T("مَا", "ma-mawsula", "pron", ["ism-mawsul", "maful-bihi"], "اسْمٌ مَوْصُولٌ بِمَعْنَى «الَّذِي» مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«تُنْكِرُ».", "«What» (= that which), a relative noun, built, in the seat of nasb as the object of «rejects».", "«Mâ» («ellezî» anlamında) ism-i mevsûl, mebnî, mahallen mansûb «tünkiru»nun mef'ûlü."),
  T("يُنْكِرُهُ", "ankara", "verb", ["form-iv-verbs", "mudari-marfu", "al-bariz-al-muttasil"], "فِعْلٌ مُضَارِعٌ مَرْفُوعٌ بِالضَّمَّةِ، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ يَعُودُ عَلَى «مَا»، وَالْفَاعِلُ بَعْدَهُ — وَالْجُمْلَةُ صِلَةُ «مَا» لَا مَحَلَّ لَهَا.",
    "A present verb in raf' «reject»; «it» (returning to mā) its object, its doer after it — the ṣila of mā, with no seat.", "Merfû muzâri «reddeder»; zamir («mâ»ya döner) mef'ûlün bih, fâili sonra gelir — «mâ»nın sılası, mahalli yoktur.", enc="هُ"),
  T("أَهْلُ", "ahl", "noun", ["fail", "idafa-definiteness"], "فَاعِلٌ مَرْفُوعٌ بِالضَّمَّةِ، مُضَافٌ.", "The doer, in raf', annexed: «the people of».", "Fâil, merfû, muzâf: «ehli»."),
  MI("الْفِطْرَةِ", "fitra", "nature", "fıtrat"),
  NA("السَّلِيمَةِ", "salim-sound", "الْفِطْرَةِ", "jarr", ("nature", "sound"), ("fıtrat", "selim")),
  ATF("وَالْأَذْهَانِ", "dhihn", ("الْفِطْرَةِ", "nature", "fıtrat"), "jarr", "and the minds", "ve zihinler"),
  NA("الْمُسْتَقِيمَةِ", "mustaqim", "الْأَذْهَانِ", "jarr", ("the minds", "upright"), ("zihinler", "doğru"), p=".")]),
]
S[3]["tokens"][8]["quoteBefore"] = "("; S[3]["tokens"][8]["quoteAfter"] = ")"
S[3]["tokens"][10]["quoteBefore"] = "("; S[3]["tokens"][10]["quoteAfter"] = ")"
assert S[3]["tokens"][8]["surface"]["full"] == "التَّوْرَاةِ" and S[3]["tokens"][10]["surface"]["full"] == "الْإِنْجِيلِ"
NEW = {"waraqa-name": NP("وَرَقَة", "Waraqa ibn Nawfal — Khadīja's cousin, who had become a Christian and read the scriptures", "Varaka b. Nevfel — Hz. Hatice'nin amcasının oğlu, Hristiyan olmuş ve kitapları okumuş", level=4)}
GLOSS_HERE = {"nawfal": ("Nawfal — here the father of Waraqa ibn Nawfal", "Nevfel — burada Varaka b. Nevfel'in babası")}
