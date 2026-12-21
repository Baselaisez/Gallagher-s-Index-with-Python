"""al-Nadwī, al-Sīra al-Nabawiyya — chapter 129: «العهد المكّيّ من البعثة إلى الهجرة» (1), Shamela p. 170, printed p. 179: the opening
of «الفصل الثالث» under al-Nadwī's own heading, the first paragraph «أتمّ رسول الله صلى الله عليه وسلم أربعين سنة من عمره» … «وطالت الشّقوة.»
(the editor's bracketed «[تباشير الصبح وطلائع السعادة:]» not shown). Shamela p. 169 (printed 177) is the Faṣl's title page — a list of its
sections — and is not shown either: it is a contents page, not text. v372-STO, round 5."""
from sira_common import *

N_ = 129
TITLE = {"ar": "الْعَهْدُ الْمَكِّيُّ مِنَ الْبِعْثَةِ إِلَى الْهِجْرَةِ (١)",
         "en": "The Meccan Period, from the Mission to the Hijra (1)",
         "tr": "Bi'setten Hicrete Mekke Dönemi (1)"}
META = {"pages": "179", "en": "he completed forty years while the world stood on the brink of a pit of fire and mankind strode towards suicide; then the first signs of dawn appeared and the time of the Mission came — Allah's way when the darkness deepens (s1–s4)",
        "tr": "dünya bir ateş çukurunun kenarında dururken ve insanlık intihara koşarken kırk yaşını doldurdu; o zaman sabahın müjdecileri göründü ve bi'set vakti geldi — karanlık koyulaşınca Allah'ın âdeti (s1–s4)"}
HOCA = [("ch. 129 s1: «عَلَى شَفَا حُفْرَةٍ مِنَ النَّارِ» — the words of Āl ʿImrān 3:103, woven into al-Nadwī's sentence without quotation marks (an iqtibās); «شَفَا» a maqṣūr noun, its kasra estimated",
         "Bölüm 129 s1: «alâ şefâ hufratin mine'n-nâr» — Âl-i İmrân 3:103'ün sözleri, tırnaksız olarak Nedvî'nin cümlesine örülmüş (iktibâs); «şefâ» maksûr isim, kesresi takdîrî"),
        ("ch. 129 s1–s2: «وَالدُّنْيَا وَاقِفَةٌ …» and «وَالْإِنْسَانِيَّةُ تَخْطُو …» — read as two ḥāl clauses of «أَتَمَّ», the waw of the ḥāl, the second conjoined to the first", "Bölüm 129 s1–s2: «ve'd-dünyâ vâkıfatün …» ve «ve'l-insâniyyetü tahtû …» — «etemme»nin iki hâl cümlesi okundu; ikincisi birinciye ma'tûf"),
        ("ch. 129 s3: «وَآنَ أَوَانُ الْبِعْثَةِ» — آنَ يَئِينُ «to come due» (hollow, its first radical a hamza); its paradigm is ours, built for this word", "Bölüm 129 s3: «ve âne evânü'l-bi'se» — «âne ye'înu» vakti gelmek (ecvef, fâsı hemzeli); sîgası bizim, bu kelime için kuruldu"),
        ("ch. 129 s4: «وَتِلْكَ سُنَّةُ اللهِ إِذَا اشْتَدَّ الظَّلَامُ …» — the answer of «إِذَا» left out, shown by what comes before", "Bölüm 129 s4: «ve tilke sünnetullâhi izâ'şteddezzalâm …» — «izâ»nın cevabı mahzûf, önceki söz ona delâlet eder")]
LEFT = [("ch. 129: Shamela p. 169 (printed 177), the title page of Faṣl 3 listing its sections, is a contents page and is not shown; the editor's bracketed heading «[تباشير الصبح وطلائع السعادة:]» is not al-Nadwī's and is left out",
         "Bölüm 129: Şâmile s. 169 (matbû 177), üçüncü faslın bölümlerini sayan başlık sayfası bir içindekiler sayfasıdır, gösterilmedi; naşirin köşeli parantezli başlığı «[تباشير الصبح وطلائع السعادة:]» Nedvî'nin değildir, alınmadı")]
HANG = lambda w, en, tr: ("بِـ«" + w + "»", "«" + en + "»", "«" + tr + "»ya")
NB = ("النَّبِيِّ", "the Prophet", "Peygamber")
S = [
 SEN(1, "The Messenger of Allah — Allah bless him and grant him peace — completed forty years of his life, while the world stood on the brink of a pit of fire,",
     "Resûlullah — sallallâhu aleyhi ve sellem — ömrünün kırk yılını doldurdu; dünya ise bir ateş çukurunun kenarında duruyordu,",
 [T("أَتَمَّ", "atamma", "verb", ["form-iv-verbs", "doubled-verbs"], "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَفَاعِلُهُ بَعْدَهُ.", "A past verb «completed»; its doer follows.", "Mâzî «doldurdu»; fâili sonra gelir."),
  T("رَسُولُ", "rasul", "noun", ["fail", "idafa-definiteness"], "فَاعِلٌ مَرْفُوعٌ بِالضَّمَّةِ، مُضَافٌ.", "The doer, in raf', annexed: «the Messenger of».", "Fâil, merfû, muzâf: «Resûlü»."), ALLAH_J(), *SAW(),
  T("أَرْبَعِينَ", "arbaun", "noun", ["maful-bihi", "asma-al-adad-fil-kafiya"], "مَفْعُولٌ بِهِ مَنْصُوبٌ وَعَلَامَةُ نَصْبِهِ الْيَاءُ لِأَنَّهُ مُلْحَقٌ بِجَمْعِ الْمُذَكَّرِ السَّالِمِ.", "The object, in nasb by the ya (declined like the sound masculine plural): «forty».", "Mef'ûlün bih; cem-i müzekker sâlime mülhak olduğundan yâ ile mansûb: «kırk»."),
  T("سَنَةً", "sana", "noun", ["al-tamyiz-wa-ahkamuh"], "تَمْيِيزٌ مَنْصُوبٌ بِالْفَتْحَةِ.", "A specifier (tamyīz), in nasb: «years».", "Temyîz, mansûb: «yıl»."),
  P_("مِنْ", "min", "of", "-den"),
  MJ("عُمُرِهِ", "umr", "مِنْ", ("بِمَحْذُوفٍ نَعْتٍ لِـ«سَنَةً»", "an omitted adjective of «years»", "«seneten»in mahzûf na'tına"), "his life", ("ömrü", "min"), enc="هِ", extra=(" يَعُودُ عَلَى النَّبِيِّ", " (the Prophet)", " (Peygamber)"), p="،"),
  T("وَالدُّنْيَا", "dunya", "noun", ["mubtada-khabar", "al-hal-jumla-wa-rabituha"], "الْوَاوُ حَالِيَّةٌ، وَالدُّنْيَا مُبْتَدَأٌ مَرْفُوعٌ بِالضَّمَّةِ الْمُقَدَّرَةِ عَلَى الْأَلِفِ لِلتَّعَذُّرِ — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ.",
    "The waw of the ḥāl; «the world», the mubtadaʾ, in raf' by a ḍamma estimated on the alif — the clause is a ḥāl.", "Hâl vâvı; «ed-dünyâ» mübtedâ, elif üzerinde takdîrî damme ile merfû — cümle hâl.", pre=("wa",)),
  T("وَاقِفَةٌ", "waqif", "noun", ["mubtada-khabar", "ism-fail"], "خَبَرٌ مَرْفُوعٌ بِالضَّمَّةِ — اسْمُ فَاعِلٍ مِنْ وَقَفَ.", "The khabar, in raf': «standing» (an active participle of «to stand»).", "Haber, merfû: «duran» («vakafe»nin ism-i fâili)."),
  P_("عَلَى", "ala", "on", "üzerinde"),
  T("شَفَا", "shafa-brink", "noun", ["huruf-jarr", "idafa-definiteness", "al-iqtibas-wal-tadmin"], "مَجْرُورٌ بِـ«عَلَى» وَعَلَامَةُ جَرِّهِ الْكَسْرَةُ الْمُقَدَّرَةُ عَلَى الْأَلِفِ لِلتَّعَذُّرِ، مُضَافٌ" + J("بِـ«وَاقِفَةٌ»") + " — مِنْ لَفْظِ آلِ عِمْرَانَ: ١٠٣.",
    "In jarr after «ʿalā», the kasra estimated on the alif, annexed — the phrase hangs on «standing»: «the brink of» (the words of Āl ʿImrān 3:103).", "«Alâ» ile mecrûr, kesre elif üzerinde takdîrî, muzâf — câr-mecrûr «vâkıfa»ya müteallik: «kenarı» (Âl-i İmrân 3:103'ün lafzı)."),
  MI("حُفْرَةٍ", "hufra", "a pit", "bir çukur"),
  P_("مِنَ", "min", "of", "-den"),
  MJ("النَّارِ", "nar", "مِنْ", ("بِمَحْذُوفٍ نَعْتٍ لِـ«حُفْرَةٍ»", "an omitted adjective of «a pit»", "«hufratin»in mahzûf na'tına"), "the fire", ("ateş", "min"), p="،")]),
 SEN(2, "and mankind was striding with swift strides towards suicide;", "insanlık ise hızlı adımlarla intihara gidiyordu;",
 [T("وَالْإِنْسَانِيَّةُ", "insaniyya", "noun", ["mubtada-khabar", "atf-nasaq"], "الْوَاوُ عَاطِفَةٌ، وَالْإِنْسَانِيَّةُ مُبْتَدَأٌ مَرْفُوعٌ بِالضَّمَّةِ — وَالْجُمْلَةُ مَعْطُوفَةٌ عَلَى جُمْلَةِ الْحَالِ قَبْلَهَا.",
    "The waw conjoins; «mankind», the mubtadaʾ, in raf' — the clause is conjoined to the ḥāl before it.", "Vâv atıf; «el-insâniyye» mübtedâ, merfû — cümle önceki hâl cümlesine ma'tûf.", pre=("wa",)),
  T("تَخْطُو", "khata-step", "verb", ["naqis-verbs", "mudari-marfu"], "فِعْلٌ مُضَارِعٌ مَرْفُوعٌ بِضَمَّةٍ مُقَدَّرَةٍ عَلَى الْوَاوِ لِلثِّقَلِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هِيَ — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرٌ.",
    "A present verb in raf' by a ḍamma estimated on the waw «strides»; its doer the hidden «she» — the clause is the khabar.", "Vâv üzerinde takdîrî damme ile merfû muzâri «adım atar»; fâili gizli «hiye» — cümle haber."),
  T("بِخُطًى", "bi", "prep", ["huruf-jarr"], "الْبَاءُ حَرْفُ جَرٍّ، وَخُطًى مَجْرُورٌ بِالْبَاءِ وَعَلَامَةُ جَرِّهِ الْكَسْرَةُ الْمُقَدَّرَةُ عَلَى الْأَلِفِ الْمَحْذُوفَةِ لِلتَّعَذُّرِ — جَمْعُ خُطْوَةٍ" + J("بِـ«تَخْطُو»") + ".",
    "The ba, a jarr letter; «strides» (the plural of khuṭwa), in jarr by a kasra estimated on the dropped alif — the phrase hangs on «strides».", "Bâ cer harfi; «hutan» («hutve»nin çoğulu), düşen elif üzerinde takdîrî kesre ile mecrûr — câr-mecrûr «tahtû»ya müteallik.", pre=("bi",), s="khutwa", spos="noun"),
  NA("سَرِيعَةٍ", "sari", "خُطًى", "jarr", ("strides", "swift"), ("adımlar", "hızlı")),
  P_("إِلَى", "ila", "to", "-e"),
  MJ("الِانْتِحَارِ", "intihar", "إِلَى", ("بِـ«تَخْطُو»", "«strides»", "«tahtû»ya"), "suicide", ("intihar", "ilâ"), p="؛", g=("masdar",))]),
 SEN(3, "there and then the first signs of the dawn and the vanguard of happiness appeared, and the time of the Mission came;", "işte o zaman sabahın müjdecileri ve mutluluğun öncüleri göründü, bi'setin vakti geldi;",
 [T("هُنَالِكَ", "hunalika", "noun", ["asma-al-ishara-wa-sighuha", "maful-fih"], "اسْمُ إِشَارَةٍ لِلْمَكَانِ الْبَعِيدِ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ نَصْبٍ عَلَى الظَّرْفِيَّةِ، وَاسْتُعْمِلَ هُنَا لِلزَّمَانِ: حِينَئِذٍ، مُتَعَلِّقٌ بِـ«ظَهَرَتْ».",
    "«there», the demonstrative of the far place, built, in the seat of nasb as an adverb — used here of time («then»), hanging on «appeared».", "Uzak mekân işaret ismi «hunâlike», mebnî, zarf olarak mahallen mansûb — burada zaman için («o zaman»), «zaharat»a müteallik."),
  T("ظَهَرَتْ", "zahara", "verb", ["thulathi-mujarrad-babs"], "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالتَّاءُ لِلتَّأْنِيثِ، وَفَاعِلُهُ بَعْدَهُ.", "A past verb «appeared», the ta of the feminine; its doer follows.", "Mâzî «göründü», te'nîs tâsı; fâili sonra gelir."),
  T("تَبَاشِيرُ", "tabashir", "noun", ["fail", "idafa-definiteness"], "فَاعِلٌ مَرْفُوعٌ بِالضَّمَّةِ، مُضَافٌ — جَمْعٌ عَلَى صِيغَةِ مُنْتَهَى الْجُمُوعِ لَا وَاحِدَ لَهُ.", "The doer, in raf', annexed: «the first signs of» (a plural on the furthest pattern, with no singular).", "Fâil, merfû, muzâf: «müjdecileri» (tekili olmayan müntehe'l-cumû' çoğul)."),
  MI("الصُّبْحِ", "subh", "the dawn", "sabah"),
  ATF("وَطَلَائِعُ", "taliah", ("تَبَاشِيرُ", "the first signs", "müjdeciler"), "raf", "and the vanguard of", "ve öncüleri", mudaf=True, note=(" — جَمْعُ طَلِيعَةٍ، مَمْنُوعٌ مِنَ الصَّرْفِ", " (the plural of ṭalīʿa, a diptote)", " («talîa»nın çoğulu, gayr-i munsarif)")),
  MI("السَّعَادَةِ", "saada", "happiness", "mutluluk", p="،"),
  T("وَآنَ", "ana-time", "verb", ["atf-nasaq", "hollow-verbs", "mahmuz-verbs"], "الْوَاوُ عَاطِفَةٌ، وَآنَ فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَفَاعِلُهُ بَعْدَهُ — آنَ يَئِينُ: حَانَ.", "The waw conjoins; «came (due)», a past verb; its doer follows — آنَ يَئِينُ «its time came».",
    "Vâv atıf; «âne» mâzî «vakti geldi»; fâili sonra gelir.", pre=("wa",)),
  T("أَوَانُ", "awan", "noun", ["fail", "idafa-definiteness"], "فَاعِلٌ مَرْفُوعٌ بِالضَّمَّةِ، مُضَافٌ.", "The doer, in raf', annexed: «the time of».", "Fâil, merfû, muzâf: «vakti»."),
  MI("الْبِعْثَةِ", "bitha", "the Mission", "bi'set", p="؛")]),
 SEN(4, "and that is Allah's way when the darkness deepens and the wretchedness lasts long.", "Karanlık koyulaşıp bedbahtlık uzayınca Allah'ın âdeti budur.",
 [T("وَتِلْكَ", "tilka", "pron", ["asma-al-ishara-wa-sighuha", "mubtada-khabar"], "الْوَاوُ اسْتِئْنَافِيَّةٌ، وَتِلْكَ اسْمُ إِشَارَةٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ، وَاللَّامُ لِلْبُعْدِ، وَالْكَافُ حَرْفُ خِطَابٍ.",
    "The waw resumes; «that», a demonstrative, built, in the seat of raf' as the mubtadaʾ.", "Vâv isti'nâf; «tilke» işaret ismi, mebnî, mahallen merfû mübtedâ.", pre=("wa",)),
  T("سُنَّةُ", "sunna", "noun", ["mubtada-khabar", "idafa-definiteness"], "خَبَرٌ مَرْفُوعٌ بِالضَّمَّةِ، مُضَافٌ.", "The khabar, in raf', annexed: «the way of».", "Haber, merfû, muzâf: «âdeti»."), ALLAH_J(),
  T("إِذَا", "idha", "part", ["idha-shartiyya"], "ظَرْفٌ لِمَا يُسْتَقْبَلُ مِنَ الزَّمَانِ مُتَضَمِّنٌ مَعْنَى الشَّرْطِ، مُضَافٌ إِلَى جُمْلَتِهِ — وَجَوَابُهُ مَحْذُوفٌ دَلَّ عَلَيْهِ مَا قَبْلَهُ.", "إِذَا «when», an adverb of the future with the sense of a condition, annexed to its clause — its answer is left out, shown by what came before.",
    "«İzâ» şart manalı istikbal zarfı, cümlesine muzâf — cevabı mahzûf, öncesi ona delâlet eder."),
  T("اشْتَدَّ", "ishtadda", "verb", ["form-viii-verbs", "doubled-verbs"], "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَفَاعِلُهُ بَعْدَهُ — وَالْجُمْلَةُ فِي مَحَلِّ جَرٍّ بِإِضَافَةِ «إِذَا» إِلَيْهَا.", "A past verb «deepens»; its doer follows — the clause is in the seat of jarr, «idhā» annexed to it.",
    "Mâzî «koyulaşır»; fâili sonra gelir — cümle «izâ»nın izâfetiyle mahallen mecrûr."),
  T("الظَّلَامُ", "zalam", "noun", ["fail"], "فَاعِلٌ مَرْفُوعٌ بِالضَّمَّةِ.", "The doer, in raf': «the darkness».", "Fâil, merfû: «karanlık»."),
  T("وَطَالَتِ", "tala-long", "verb", ["atf-nasaq", "hollow-verbs"], "الْوَاوُ عَاطِفَةٌ، وَطَالَ فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالتَّاءُ لِلتَّأْنِيثِ وَحُرِّكَتْ بِالْكَسْرِ لِالْتِقَاءِ السَّاكِنَيْنِ.", "The waw conjoins; «lasts long», a past verb; the ta of the feminine, voweled with kasra before the following sukūn.",
    "Vâv atıf; «tâlet» mâzî; te'nîs tâsı iki sâkin karşılaştığı için kesre ile harekelendi.", pre=("wa",)),
  T("الشِّقْوَةُ", "shiqwa", "noun", ["fail"], "فَاعِلٌ مَرْفُوعٌ بِالضَّمَّةِ.", "The doer, in raf': «the wretchedness».", "Fâil, merfû: «bedbahtlık».", p=".")]),
]
NEW = {
 "shafa-brink": NN("شَفًا", "ش ف و", "the brink, the edge (of a pit, a valley) — a maqṣūr noun", "kenar (çukur, vadi) — maksûr isim", level=5),
 "khata-step": NV("خَطَا", "خ ط و", "I", "to step, to stride (خَطَا يَخْطُو)", "adım atmak", level=5),
 "intihar": NN("اِنْتِحَار", "ن ح ر", "suicide (the maṣdar of اِنْتَحَرَ)", "intihar («intehara»nın masdarı)", level=5),
 "tabashir": NN("تَبَاشِير", "ب ش ر", "the first signs, the harbingers (of dawn) — a plural with no singular", "ilk belirtiler, müjdeciler (sabahın) — tekili olmayan çoğul", level=6),
 "taliah": NN("طَلِيعَة", "ط ل ع", "a vanguard, what comes first (pl. طَلَائِع)", "öncü, önce gelen (çoğulu «talâi'»)", level=5),
 "ana-time": NV("آنَ", "أ ي ن", "I", "to come due, its time to arrive (آنَ يَئِينُ)", "vakti gelmek («âne ye'înu»)", level=6),
 "shiqwa": NN("شِقْوَة", "ش ق و", "wretchedness, misery (شَقَاء)", "bedbahtlık, sefalet", level=6),
}
V = {"khata-step": SG.naqis1("nasara", "نَاقِصٌ وَاوِيٌّ", "w", "خَطَ", "خْط", "u", "اُخْط", "خَطْو", "خَاطٍ", None, None, None, "خَطَا يَخْطُو خَطْوًا: نَقَلَ قَدَمَهُ — لَازِمٌ."),
     "ana-time": SG.hollow1("daraba", "أَجْوَفُ يَائِيٌّ مَهْمُوزُ الْفَاءِ", "آن", "إِن", "ئِين", "ئِن", "إِين", "إِن", "أَيْن", "آئِن", None, None, None, "آنَ يَئِينُ أَيْنًا: حَانَ — لَازِمٌ.")}
GLOSS_HERE = {"waqif": ("standing (active participle of وَقَفَ)", "duran («vakafe»nin ism-i fâili)"),
              "khutwa": ("a stride, a step (pl. خُطًى)", "adım (çoğulu «hutan»)")}
