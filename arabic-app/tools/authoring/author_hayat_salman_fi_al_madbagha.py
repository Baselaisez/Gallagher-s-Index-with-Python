"""Author content/samples/hayat-salman-fi-al-madbagha — «سَلْمَانُ فِي الْمَدْبَغَةِ», on the shelf «الْأَخْبَار وَالتَّرَاجِم» (v373-SRC).

RECEIVED TEXT, VERBATIM: al-Kāndhlawī, Ḥayāt al-Ṣaḥāba (ed. Bashshār ʿAwwād Maʿrūf, al-Risāla 1999; Shamela 8528), vol. 3 p. 346, bāb 10
«باب أخلاق الصحابة وشمائلهم», among the reports on Salmān's humility (no heading of its own before it): ONE paragraph, the compiler's «وأخرج ابن عساكر عن الحارث
بن عميرة قال: …» to his source line «… وجعل ما ذكره سلمان من المرفوع.» — inside it Salmān's words «فإن الأرواح جنود مجنَّدة …» (the ḥadīth of the souls).
Imported verbatim in v371-H: research/sources/hayat-salman-fi-al-madbagha-src.txt. The e-text's vowels are kept (hayat373_common.finish).
Run: python3 tools/authoring/author_hayat_salman_fi_al_madbagha.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from hayat373_common import *
from amthal_common import JAWAB_LAMMA, LAMMA_SHART

SLUG = "hayat-salman-fi-al-madbagha"
HR = ("الْحَارِثِ بْنِ عُمَيْرَةَ", "al-Ḥārith ibn ʿUmayra", "Hâris b. Umeyre")
SLM = ("سَلْمَانَ", "Salmān", "Selmân")
MA_ = ("«مَا»", "«what»", "«mâ»")
AN_M = lambda: PART("أَنْ", "an-masdariyya", "حَرْفٌ مَصْدَرِيٌّ وَنَصْبٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "The maṣdar-making أَنْ, which puts the verb in nasb.", "Masdar ve nasb harfi «en».", ["an-masdariyya", "nawasib-wa-jawazim-al-mudari"])
TITLES = [{"ar": "سَلْمَانُ فِي الْمَدْبَغَةِ", "en": "Salmān at the Tannery", "tr": "Selmân Tabakhanede"}]
S1 = [
 SEN(1, "Ibn ʿAsākir reported from al-Ḥārith ibn ʿUmayra; he said:", "İbn Asâkir, Hâris b. Umeyre'den rivayet etti; dedi ki:",
 [AKHRAJA(),
  NOUN("ابْنُ", "ibn", "fail", mudaf=True),
  NAME("عَسَاكِرَ", "asakir", "mi", dipt="muntaha"),
  AN("عَنِ", hang=H("بِـ«أَخْرَجَ»", "«reported»", "«ahrace»ye")),
  NAME("الْحَارِثِ", "harith-alam", "majr", by="عَنْ"),
  BN("jarr", ("الْحَارِثِ", "al-Ḥārith", "Hâris")),
  NAME("عُمَيْرَةَ", "umayra", "mi", dipt="tanith"),
  QALA_HID(HR)]),
 SEN(2, "I came to Salmān (may Allah be pleased with him) at al-Madāʾin, and found him in a tannery of his, rubbing a hide with his two hands;", "Selmân'ın (Allah ondan razı olsun) yanına Medâin'e geldim; onu kendisine ait bir tabakhanede, iki eliyle bir deriyi ovarken buldum;",
 [VERB("قَدِمْتُ", "qadima", "mtu"),
  PREPT("إِلَى", "ila", H("بِـ«قَدِمْتُ»", "«I came»", "«kadimtü»ye")),
  NAME("سَلْمَانَ", "salman", "majr", by="إِلَى", dipt="nun"),
  *RADI("هُ"),
  NAME("الْمَدَائِنَ", "madain", "maful", note=(" — وَ«قَدِمَ الْبَلَدَ» يَتَعَدَّى إِلَيْهِ بِنَفْسِهِ", " — «to come to a town» takes the town as its object", " — «kadime'l-belede»: şehre bizzat geçişli olur")),
  VERB("فَوَجَدْتُهُ", "wajada", "mtu", g=["mithal-verbs"], enc="هُ", encref=SLM, pre=("fa",)),
  PREPT("فِي", "fi", H("بِمَحْذُوفٍ حَالٍ مِنَ الْهَاءِ", "an omitted ḥāl of «him»", "zamirden mahzûf hâle")),
  NOUN("مَدْبَغَةٍ", "madbagha", "majr", by="فِي"),
  PRON_J("لَهُ", "li", "هُ", H("بِمَحْذُوفٍ نَعْتٍ لِـ«مَدْبَغَةٍ»", "an omitted adjective of «a tannery»", "«medbağa»nın mahzûf na'tına"), ref=SLM),
  VERB("يَعْرُكُ", "araka", "u", hid="هُوَ", ref=SLM, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ ثَانِيَةٌ مِنَ الْهَاءِ", "; the clause is a second ḥāl of «him»", "; cümle zamirden ikinci hâl")),
  NOUN("إِهَابًا", "ihab", "maful"),
  NOUN("بِكَفَّيْهِ", "kaff-hand", "majr", pre=("bi",), sign="du", enc="هِ", ref=SLM, note=(" — وَحُذِفَتْ نُونُهُ لِلْإِضَافَةِ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«يَعْرُكُ»",
       " — its nūn dropped for the annexation; the phrase hangs on «rubbing»", " — izâfet için nûnu düştü; câr-mecrûr «ya'ruku»ya müteallik"), p="،")]),
 SEN(3, "and when I greeted him he said: Stay where you are, until I come out to you.", "ona selâm verince: Yerinde dur, yanına çıkayım, dedi.",
 [PART("فَلَمَّا", "lamma", "ظَرْفٌ بِمَعْنَى «حِينَ» مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ مُتَعَلِّقٌ بِجَوَابِهِ، مُضَافٌ إِلَى الْجُمْلَةِ بَعْدَهُ.",
       "لَمَّا «when», an adverb built on sukūn in the seat of nasb, hanging on its answer, annexed to the clause after it.",
       "«lemmâ» «-ınca» anlamında zarf, mahallen mansûb; cevabına müteallik, sonraki cümleye muzâf.", ["maful-fih"], pre=("fa",)),
  VERB("سَلَّمْتُ", "sallama", "mtu", form="form-ii-verbs", cl=LAMMA_SHART),
  PRON_J("عَلَيْهِ", "ala", "هِ", H("بِـ«سَلَّمْتُ»", "«I greeted»", "«sellemtü»ye"), ref=SLM),
  VERB("قَالَ", "qala", "m", g=["hollow-verbs"], hid="هُوَ", ref=SLM, cl=(JAWAB_LAMMA[0] + "، وَمَا بَعْدَهُ مَقُولُ الْقَوْلِ", JAWAB_LAMMA[1] + "; what follows is what is said", JAWAB_LAMMA[2] + "; sonrası mekūlü'l-kavl"), p=":"),
  NOUN("مَكَانَكَ", "makan", "maful", enc="كَ", ref=("الزَّائِرِ", "the visitor", "ziyaretçi"), g=("ighra-wa-ikhtisas",),
       note=(" — بِفِعْلٍ مَحْذُوفٍ تَقْدِيرُهُ: الْزَمْ مَكَانَكَ (وَيُعَدُّ اسْمَ فِعْلٍ بِمَعْنَى «اثْبُتْ»)", " — of an omitted verb, «keep (your place)»; also counted a verb-noun meaning «stay!»",
             " — mahzûf «ilzem» fiilinin (yerini koru); «dur!» anlamında isim fiil de sayılır")),
  PART("حَتَّى", "hatta", "حَرْفُ غَايَةٍ وَجَرٍّ مَبْنِيٌّ عَلَى السُّكُونِ، وَالْمُضَارِعُ بَعْدَهُ مَنْصُوبٌ بِـ«أَنْ» مُضْمَرَةً وُجُوبًا.",
       "حَتَّى «until», a particle of the limit and of jarr; the present verb after it is in nasb by an أَنْ understood.", "«Hattâ» gâye ve cer harfi; sonraki muzâri gizli «en» ile mansûb.",
       ["ila-hatta-fi-wal-ba-fil-kafiya", "nawasib-wa-jawazim-al-mudari"]),
  VERB("أَخْرُجَ", "kharaja", "us", hid="أَنَا", ref=SLM, note=(" — بِـ«أَنْ» الْمُضْمَرَةِ بَعْدَ «حَتَّى»", " — by the أَنْ understood after ḥattā", " — «hattâ»dan sonra gizli «en» ile"),
       cl=(" — وَالْمَصْدَرُ الْمُؤَوَّلُ مَجْرُورٌ بِـ«حَتَّى»، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِالْفِعْلِ الْمَحْذُوفِ", "; the maṣdar it makes is in jarr after ḥattā, hanging on the omitted verb", "; te'vîlî masdar «hattâ» ile mecrûr, mahzûf fiile müteallik")),
  PRON_J("إِلَيْكَ", "ila", "كَ", H("بِـ«أَخْرُجَ»", "«I come out»", "«ahruce»ye"), ref=("الزَّائِرِ", "the visitor", "ziyaretçi"), p=".")]),
 SEN(4, "I said: By Allah, I do not think you know me.", "Dedim ki: Vallahi beni tanıdığını sanmıyorum.",
 [VERB("قُلْتُ", "qala", "mtu", g=["hollow-verbs"], cl=QALA_W, p=":"),
  WALLAHI(),
  MA_NAFIYA(),
  VERB("أَرَاكَ", "raa", "ua", g=["naqis-verbs", "mahmuz-verbs", "zanna-wa-akhawatuha"], hid="أَنَا", enc="كَ", encref=SLM,
       note=(" — وَ«رَأَى» هُنَا قَلْبِيَّةٌ: أَظُنُّ، وَالْكَافُ مَفْعُولُهَا الْأَوَّلُ", " — «see» here of the heart, «think»; the kaf its first object", " — «reâ» burada kalbî (sanmak); kâf birinci mef'ûlü"),
       cl=(" — وَالْجُمْلَةُ جَوَابُ الْقَسَمِ لَا مَحَلَّ لَهَا", "; the clause answers the oath and has no seat", "; cümle kasemin cevabı, mahalli yoktur")),
  VERB("تَعْرِفُنِي", "arafa", "u", hid="أَنْتَ", ref=SLM, enc="نِي", encref=("الْمُتَكَلِّمِ", "the speaker", "konuşan"),
       cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ ثَانٍ لِـ«أَرَى»", "; the clause is the second object of «think»", "; cümle «erâ»nın ikinci mef'ûlü, mahallen mansûb"), p="،")]),
 SEN(5, "He said: Yes indeed; my soul knew your soul before I knew you,", "Dedi ki: Elbette; ruhum, ben seni tanımadan önce ruhunu tanıdı;",
 [QALA_HID(SLM),
  PART("بَلَى", "bala-yes", "حَرْفُ جَوَابٍ يُبْطِلُ النَّفْيَ قَبْلَهُ مَبْنِيٌّ عَلَى السُّكُونِ.", "بَلَى «yes indeed», the answer that undoes the negation before it.", "«Belâ» — önceki nefyi bozan cevap harfi.", ["la-nafiya"], p="،"),
  QAD(),
  VERB("عَرَفَتْ", "arafa", "mt", doer_after=True),
  NOUN("رُوحِي", "ruh", "fail", sign="ya", enc="ي", ref=SLM),
  NOUN("رُوحَكَ", "ruh", "maful", enc="كَ", ref=("الزَّائِرِ", "the visitor", "ziyaretçi")),
  NOUN("قَبْلَ", "qabla", "zarf", mudaf=True, note=(" — ظَرْفُ زَمَانٍ مُتَعَلِّقٌ بِـ«عَرَفَتْ»", " — an adverb of time; it hangs on «knew»", " — zaman zarfı; «arafet»e müteallik")),
  AN_M(),
  VERB("أَعْرِفَكَ", "arafa", "us", hid="أَنَا", ref=SLM, enc="كَ", encref=("الزَّائِرِ", "the visitor", "ziyaretçi"),
       cl=(" — وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ", "; the maṣdar it makes is the second term of «before»", "; te'vîlî masdar muzâfun ileyh, mahallen mecrûr"), p="،")]),
 SEN(6, "for the souls are hosts gathered in ranks: those of them that knew one another in Allah are drawn together, and those that were (known) for other than Allah differ.", "çünkü ruhlar toplanmış ordulardır: onlardan Allah için tanışanlar kaynaşır, Allah'tan başkası için olanlar ayrışır.",
 [PART("فَإِنَّ", "inna", "الْفَاءُ لِلتَّعْلِيلِ، وَإِنَّ حَرْفُ تَوْكِيدٍ وَنَصْبٍ مَبْنِيٌّ عَلَى الْفَتْحِ.", "The fa gives the reason; إِنَّ «indeed», a particle of emphasis that puts its noun in nasb.", "Fâ ta'lîl içindir; «inne» te'kîd ve nasb harfi.",
       ["inna-wa-akhawatuha"], pre=("fa",)),
  NOUN("الْأَرْوَاحَ", "ruh", "isminna", g=("jam-taksir",)),
  NOUN("جُنُودٌ", "jund", "khinna", g=("jam-taksir",)),
  NOUN("مُجَنَّدَةٌ", "mujannad", "naat", "raf", of=("جُنُودٌ", "hosts", "ordular"), g=("ism-maful",)),
  PART("فَمَا", "ma-mawsula", "اسْمٌ مَوْصُولٌ بِمَعْنَى «الَّذِي» مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ.", "«what» (= «those which»), a relative noun, built, in the seat of raf' as the mubtadaʾ.",
       "«Mâ» («ellezî» anlamında) ism-i mevsûl, mebnî, mahallen merfû mübtedâ.", ["ism-mawsul", "mubtada-khabar"], pre=("fa-isti",), pos="pron"),
  VERB("تَعَارَفَ", "taarafa", "m", form="form-vi-verbs", hid="هُوَ", ref=MA_, cl=(" — وَالْجُمْلَةُ صِلَةُ «مَا» لَا مَحَلَّ لَهَا", "; the ṣila of «mā», with no seat", "; «mâ»nın sılası, mahalli yoktur")),
  PRON_J("مِنْهَا", "min", "هَا", H("بِمَحْذُوفٍ حَالٍ مِنَ الضَّمِيرِ فِي «تَعَارَفَ»", "an omitted ḥāl of the doer of «knew one another»", "«teâlefe»deki zamirden mahzûf hâle"), ref=("الْأَرْوَاحِ", "the souls", "ruhlar")),
  PREPT("فِي", "fi", H("بِـ«تَعَارَفَ»", "«knew one another»", "«teârefe»ye")),
  tok("اللهِ", "allah", "propn", ["huruf-jarr"], "لَفْظُ الْجَلَالَةِ مَجْرُورٌ بِـ«فِي» وَعَلَامَةُ جَرِّهِ الْكَسْرَةُ.", "The name of Allah, in jarr after fī.", "Lafza-i celâl, «fî» ile mecrûr."),
  VERB("ائْتَلَفَ", "italafa", "m", form="form-viii-verbs", g=["mahmuz-verbs"], hid="هُوَ", ref=MA_, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ «مَا»", "; the clause is the predicate of «mā»", "; cümle «mâ»nın haberi, mahallen merfû")),
  PART("وَمَا", "ma-mawsula", "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ.", "«what», a relative noun, built, in the seat of raf' as the mubtadaʾ.", "«Mâ» ism-i mevsûl, mebnî, mahallen merfû mübtedâ.",
       ["ism-mawsul", "mubtada-khabar"], pre=("wa",), pos="pron"),
  VERB("كَانَ", "kana", "m", form="kana-wa-akhawatuha", g=["hollow-verbs"], note=(" — نَاقِصٌ، وَاسْمُهُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى «مَا»", " — defective; its noun the hidden «it» (mā)", " — nâkıs; ismi gizli «hüve» («mâ»)"),
       cl=(" — وَالْجُمْلَةُ صِلَةُ «مَا» لَا مَحَلَّ لَهَا", "; the ṣila of «mā», with no seat", "; «mâ»nın sılası, mahalli yoktur")),
  PREPT("فِي", "fi", H("بِمَحْذُوفٍ خَبَرِ «كَانَ»", "the omitted predicate of kāna", "kâne'nin mahzûf haberine")),
  NOUN("غَيْرِ", "ghayr", "majr", by="فِي", mudaf=True),
  ALLAH_MI(),
  VERB("اخْتَلَفَ", "ikhtalafa", "m", form="form-viii-verbs", hid="هُوَ", ref=MA_, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ «مَا»", "; the clause is the predicate of «mā»", "; cümle «mâ»nın haberi, mahallen merfû"), p=".")]),
 SEN(7, "So it is in the Muntakhab;", "Müntehab'da böyledir;", KADHA_FI("الْمُنْتَخَبِ", "muntakhab-kanz", "al-Muttaqī al-Hindī's «Muntakhab Kanz al-ʿummāl»", "el-Müttakî el-Hindî'nin «Müntehabü Kenzi'l-ummâl»i", p="،")),
 SEN(8, "and Abū Nuʿaym reported it in the Ḥilya from al-Ḥārith at length, and made what Salmān said a marfūʿ report (the Prophet's own words).", "Ebû Nuaym de onu «el-Hilye»de Hâris'ten uzunca rivayet etti ve Selmân'ın söylediğini merfû (Peygamber'in sözü) saydı.",
 [VERB("وَأَخْرَجَهُ", "akhraja", "m", form="form-iv-verbs", enc="هُ", encref=("الْخَبَرِ", "the report", "haber"), doer_after=True, pre=("wa-isti",)),
  NOUN("أَبُو", "ab", "fail", sign="5", mudaf=True),
  NAME("نُعَيْمٍ", "nuaym", "mi"),
  PREPT("فِي", "fi", H("بِـ«أَخْرَجَهُ»", "«reported it»", "«ahracehû»ya")),
  NAME("الْحِلْيَةِ", "hilya-awliya", "majr", by="فِي"),
  AN("عَنِ", hang=H("بِـ«أَخْرَجَهُ»", "«reported it»", "«ahracehû»ya")),
  NAME("الْحَارِثِ", "harith-alam", "majr", by="عَنْ"),
  NOUN("مُطَوَّلًا", "mutawwal", "hal", note=(" — مِنَ الْهَاءِ فِي «أَخْرَجَهُ»", " — of «it» in «reported it»", " — «ahracehû»daki zamirden"), p="،"),
  VERB("وَجَعَلَ", "jaala", "m", hid="هُوَ", ref=("أَبِي نُعَيْمٍ", "Abū Nuʿaym", "Ebû Nuaym"), pre=("wa",)),
  PART("مَا", "ma-mawsula", "اسْمٌ مَوْصُولٌ بِمَعْنَى «الَّذِي» مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ أَوَّلُ لِـ«جَعَلَ».", "«what» (= that which), a relative, built, in the seat of nasb as the first object of «made».",
       "«Mâ» ism-i mevsûl, mebnî, mahallen mansûb «ce'ale»nin birinci mef'ûlü.", ["ism-mawsul", "mafulayn"], pos="pron"),
  VERB("ذَكَرَهُ", "dhakara", "m", enc="هُ", encref=MA_, doer_after=True, cl=(" — وَالْجُمْلَةُ صِلَةُ «مَا» لَا مَحَلَّ لَهَا، وَالْهَاءُ عَائِدُهَا", "; the ṣila of «mā», with no seat; «it» returns to mā", "; «mâ»nın sılası, mahalli yoktur; zamir âiddir")),
  NAME("سَلْمَانُ", "salman", "fail", dipt="nun"),
  PREPT("مِنَ", "min", H("بِمَحْذُوفٍ مَفْعُولٍ بِهِ ثَانٍ لِـ«جَعَلَ»", "the omitted second object of «made»", "«ce'ale»nin mahzûf ikinci mef'ûlüne")),
  NOUN("الْمَرْفُوعِ", "marfu-raised", "majr", by="مِنْ", p=".")]),
]
QN, QX, QHOCA = HQH(SLUG)
mark_qh(S1[5]["tokens"][1], QN)
NEW = {
 "umayra": NP("عُمَيْرَة", "ʿUmayra — a name; here in «al-Ḥārith ibn ʿUmayra», the narrator", "Umeyre — bir isim; burada râvi «Hâris b. Umeyre»", level=5),
 "madbagha": NN("مَدْبَغَة", "د ب غ", "a tannery, the place where hides are tanned", "tabakhane, derilerin tabaklandığı yer", level=5),
 "ihab": NN("إِهَاب", "أ ه ب", "a hide, a skin not yet tanned", "deri, henüz tabaklanmamış post", level=5),
 "taarafa": NV("تَعَارَفَ", "ع ر ف", "VI", "to know one another, to become acquainted", "birbirini tanımak, tanışmak", level=4),
 "italafa": NV("ائْتَلَفَ", "أ ل ف", "VIII", "to be drawn together, to agree in harmony", "kaynaşmak, uyuşup bir araya gelmek", level=5),
 "mujannad": NN("مُجَنَّد", "ج ن د", "gathered into hosts, ranked as troops (ism mafʿūl of جَنَّدَ)", "ordular hâlinde toplanmış («cennede»nin ism-i mef'ûlü)", level=6),
 "muntakhab-kanz": NP("الْمُنْتَخَب", "al-Muntakhab — al-Muttaqī al-Hindī's selection from his «Kanz al-ʿummāl»", "el-Müntehab — el-Müttakî el-Hindî'nin «Kenzü'l-ummâl»inden seçmesi", level=5),
}
V = {"taarafa": SG.derived(SG.B6, SG.W6, "َ", "تَعَارَف", "تَعَارَف", "تَعَارَف", "تَعَارُف", "مُتَعَارِف", None, None, None, "تَعَارَفَ الْقَوْمُ: عَرَفَ بَعْضُهُمْ بَعْضًا — لَازِمٌ."),
     "italafa": SG.derived(SG.B8, SG.W8, "َ", "اِئْتَلَف", "أْتَلِف", "اِئْتَلِف", "اِئْتِلَاف", "مُؤْتَلِف", None, None, None, "ائْتَلَفَ الْقَوْمُ: اجْتَمَعُوا وَتَآلَفُوا — لَازِمٌ، مَهْمُوزُ الْفَاءِ.")}
GLOSS_HERE = {"marfu-raised": ("raised; (in ḥadīth) al-marfūʿ — a report traced up to the Prophet's own words", "kaldırılmış; (hadiste) merfû — Peygamber'in sözüne ulaştırılan rivayet"),
              "ruh": ("soul, spirit (pl. أَرْوَاح)", "ruh, can (çoğ. ervâh)"),
              "jund": ("a host, troops (pl. جُنُود)", "ordu, asker (çoğ. cünûd)"),
              "kaff-hand": ("the palm, the hand (dual كَفَّانِ)", "avuç, el (tesniye: keffân)")}
CHAPS = [S1]
OURS = layers(SLUG, CHAPS)
MANIFEST = manifest_hayat(SLUG, 5, TITLES[0],
    {"ar": "يَجِدُ الْحَارِثُ سَلْمَانَ فِي مَدْبَغَتِهِ: «الْأَرْوَاحُ جُنُودٌ مُجَنَّدَةٌ»", "en": "Al-Ḥārith finds Salmān in his tannery: «the souls are hosts gathered in ranks»",
     "tr": "Hâris, Selmân'ı tabakhanesinde bulur: «ruhlar toplanmış ordulardır»"},
    "the compiler's «وأخرج ابن عساكر عن الحارث بن عميرة قال: …» to his source line «… وجعل ما ذكره سلمان من المرفوع.» — al-Ḥārith visits Salmān in his tannery; Salmān's words on the souls",
    "derleyicinin «وأخرج ابن عساكر عن الحارث بن عميرة قال: …» sözünden kaynak satırı «… وجعل ما ذكره سلمان من المرفوع.»ya kadar — Hâris, Selmân'ı tabakhanesinde ziyaret eder; Selmân'ın ruhlar hakkındaki sözü",
    "مِنْ قَوْلِهِ «وَأَخْرَجَ ابْنُ عَسَاكِرَ عَنِ الْحَارِثِ بْنِ عُمَيْرَةَ قَالَ» إِلَى قَوْلِهِ «وَجَعَلَ مَا ذَكَرَهُ سَلْمَانُ مِنَ الْمَرْفُوعِ»",
    OURS,
    hoca=[("s2: «قَدِمْتُ إِلَى سَلْمَانَ … الْمَدَائِنَ» — «الْمَدَائِنَ» read as the object of «قَدِمَ» (it takes the town by itself); a ẓarf of place with «فِي» understood is also read", "s2: «kadimtü ilâ Selmâne … el-Medâine» — «el-Medâin» «kadime»nin mef'ûlü okundu (şehri bizzat alır); mukadder «fî» ile mekân zarfı da okunur"),
          ("s3: «مَكَانَكَ» — read as the object of an omitted «الْزَمْ» (stay where you are); counted a verb-noun «اثْبُتْ» by others", "s3: «mekâneke» — mahzûf «ilzem»in mef'ûlü okundu (yerinde dur); başkaları «isbüt» anlamında isim fiil sayar"),
          ("s4: «مَا أَرَاكَ تَعْرِفُنِي» — «أَرَاكَ» active (I think you), «رَأَى» of the heart with two objects; the passive «أُرَاكَ» (I am made to think) is equally heard", "s4: «mâ erâke ta'rifunî» — «erâke» malûm (seni sanıyorum), iki mef'ûllü kalbî «reâ»; meçhul «ürâke» de aynı şekilde işitilir"),
          ("s6: «فَمَا تَعَارَفَ مِنْهَا … ائْتَلَفَ وَمَا كَانَ … اخْتَلَفَ» — «مَا» read as relative, «ائْتَلَفَ» / «اخْتَلَفَ» its predicates; «مَا» as a conditional noun (the two past verbs in the seat of jazm) is the other reading; «كَانَ» read defective, its predicate the phrase", "s6: «fe-mâ teârefe minhâ … i'telefe ve mâ kâne … ihtelefe» — «mâ» mevsûl, «i'telefe» / «ihtelefe» haberleri okundu; «mâ»nın şart ismi olması (iki mâzî mahallen meczûm) diğer okuyuştur; «kâne» nâkıs, haberi câr-mecrûr")], extra_en=QX[0], extra_tr=QX[1], extra_ar=QX[2])
MANIFEST["attribution"]["en"] = MANIFEST["attribution"]["en"].replace("LEFT FOR THE SCHOLAR: ", "LEFT FOR THE SCHOLAR: " + QHOCA[0] + "; ")
MANIFEST["attribution"]["tr"] = MANIFEST["attribution"]["tr"].replace("HOCAYA BIRAKILANLAR: ", "HOCAYA BIRAKILANLAR: " + QHOCA[1] + "; ")
finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE=GLOSS_HERE, V_NEW=V, OURS=OURS)
