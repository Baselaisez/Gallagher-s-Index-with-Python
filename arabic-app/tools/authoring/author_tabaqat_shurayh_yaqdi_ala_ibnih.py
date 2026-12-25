"""Author content/samples/tabaqat-shurayh-yaqdi-ala-ibnih — «شُرَيْحٌ يَقْضِي عَلَى ابْنِهِ», the shelf «مِنَ الطَّبَقَاتِ الْكُبْرَى» (v371-A).

RECEIVED TEXT: Ibn Saʿd, al-Ṭabaqāt al-kubrā (ed. ʿAṭā; Shamela 1686), the Successors, Shurayḥ's entry, vol. 6 pp. 184–185 (Shamela pp. 2116–2117): ʿĀmir
al-Shaʿbī's khabar whole, isnād included — «أخبرنا موسى بن إسماعيل» … «فتذهب ببعض حقهم.». Imported verbatim in v371-I.
The exact passage: research/sources/tabaqat-shurayh-yaqdi-ala-ibnih-src.txt. No correction. Every vowel is ours. The e-text's «اهله» is written
أَهْلِهِ with the same letters (the v358-T precedent).
Run: python3 tools/authoring/author_tabaqat_shurayh_yaqdi_ala_ibnih.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from imports371_common import *

SLUG = "tabaqat-shurayh-yaqdi-ala-ibnih"
HD = H("بِـ«حَدَّثَنَا»", "«told us»", "«haddesenâ»ya")
SR = ("شُرَيْحٍ", "Shurayḥ", "Şüreyh")
SN = ("ابْنِ شُرَيْحٍ", "Shurayḥ's son", "Şüreyh'in oğlu")
QM = ("الْقَوْمِ", "the people he disputed with", "davalaştığı kavim")
TITLES = [{"ar": "شُرَيْحٌ يَقْضِي عَلَى ابْنِهِ", "en": "Shurayḥ rules against his son", "tr": "Şüreyh oğlunun aleyhine hüküm verir"}]
S1 = [
 SEN(1, "Mūsā ibn Ismāʿīl told us; he said: Wuhayb told us, from Dāwūd, from ʿĀmir, that a son of Shurayḥ said to his father:",
     "Bize Mûsâ b. İsmâil haber verdi; dedi ki: Bize Vüheyb, Dâvûd'dan, o Âmir'den anlattı ki: Şüreyh'in bir oğlu babasına dedi ki:",
 [ISNAD_AKHBARANA(note=(" — وَالْقَائِلُ ابْنُ سَعْدٍ", " — Ibn Saʿd speaking", " — söyleyen İbn Sa'd")),
  NAME("مُوسَى", "musa", "fail", sign="maq", note=NT), BN("raf", ("مُوسَى", "Mūsā", "Mûsâ")), NAME("إِسْمَاعِيلَ", "ismail", "mi", dipt="ujma"),
  QALA_HID(("مُوسَى بْنِ إِسْمَاعِيلَ", "Mūsā ibn Ismāʿīl", "Mûsâ b. İsmâil")), ISNAD_HADDATHANA(), NAME("وُهَيْبٌ", "wuhayb", "fail"),
  AN(hang=HD), NAME("دَاوُدَ", "dawud", "majr", by="عَنْ", dipt="ujma"), AN(hang=HD), NAME("عَامِرٍ", "amir-name", "majr", by="عَنْ"),
  ANNA_ISNAD(), NOUN("ابْنًا", "ibn", "isminna-anna"),
  NAME("لِشُرَيْحٍ", "shurayh", "majr", pre=("li",), note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِمَحْذُوفٍ نَعْتٍ لِـ«ابْنًا»", " — the phrase hangs on an omitted adjective of «a son»", " — câr-mecrûr «ibnen»in mahzûf na'tına müteallik")),
  VERB("قَالَ", "qala", "m", g=["hollow-verbs"], hid="هُوَ", ref=SN, cl=KH_ANNA),
  NOUN("لِأَبِيهِ", "ab", "majr", sign="5", pre=("li",), enc="هِ", ref=SN, note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«قَالَ»", " — the phrase hangs on «said»", " — câr-mecrûr «kâle»ye müteallik"), p=":")]),
 SEN(2, "Between me and some people there is a dispute; so look into it:",
     "Benimle bir kavim arasında bir dava var; bir bak:",
 [PART("إِنَّ", "inna", "حَرْفُ تَوْكِيدٍ وَنَصْبٍ مُشَبَّهٌ بِالْفِعْلِ مَبْنِيٌّ عَلَى الْفَتْحِ — وَالْجُمْلَةُ مَقُولُ الْقَوْلِ.", "إِنَّ «indeed», which puts its noun in nasb — the sentence is what is said.", "«İnne» te'kîd ve nasb harfi — cümle mekūlü'l-kavl.", ["inna-wa-akhawatuha"]),
  NOUN("بَيْنِي", "bayna", "zarf", sign="ya", enc="ي", ref=SN, note=(" — ظَرْفُ مَكَانٍ مُتَعَلِّقٌ بِمَحْذُوفٍ خَبَرِ إِنَّ مُقَدَّمٍ", " — an adverb of place hanging on inna's omitted predicate, put first", " — inne'nin öne alınmış mahzûf haberine müteallik mekân zarfı")),
  NOUN("وَبَيْنَ", "bayna", "atf", "nasb", mudaf=True, pre=("wa",)), NOUN("قَوْمٍ", "qawm", "mi"),
  NOUN("خُصُومَةً", "khusuma", "isminnam", p="؛"),
  VERB("فَانْظُرْ", "nazara", "amr", pre=("fa",), p=":")]),
 SEN(3, "if the right is mine, I will take them to court; and if the right is not mine, I will not go to court.",
     "hak benimse onlarla davalaşırım; hak benim değilse davalaşmam.",
 [PART("فَإِنْ", "in-shartiyya", "الْفَاءُ تَفْصِيلِيَّةٌ، وَإِنْ حَرْفُ شَرْطٍ جَازِمٌ مَبْنِيٌّ عَلَى السُّكُونِ.", "The fa sets out the cases; إِنْ «if», the conditional particle that puts verbs in jazm.", "Fâ tafsîl içindir; «in» câzim şart harfi.", ["in-shartiyya"], pre=("fa",)),
  VERB("كَانَ", "kana", "m", form="kana-wa-akhawatuha", g=["hollow-verbs"], note=(" — نَاقِصٌ فِي مَحَلِّ جَزْمٍ فِعْلُ الشَّرْطِ", " — defective, in the seat of jazm as the condition", " — nâkıs, şart fiili olarak mahallen meczûm")),
  NOUN("الْحَقُّ", "haqq", "ismk"),
  PRON_J("لِي", "li", "ي", H("بِمَحْذُوفٍ خَبَرِ كَانَ", "kāna's omitted predicate", "kâne'nin mahzûf haberine"), ref=SN),
  VERB("خَاصَمْتُهُمْ", "khaasama", "mtu", form="form-iii-verbs", enc="هُمْ", encref=QM, note=(" — فِي مَحَلِّ جَزْمٍ جَوَابُ الشَّرْطِ", " — in the seat of jazm as the answer of the condition", " — şartın cevabı olarak mahallen meczûm"), p="،"),
  PART("وَإِنْ", "in-shartiyya", "الْوَاوُ عَاطِفَةٌ، وَإِنْ حَرْفُ شَرْطٍ جَازِمٌ مَبْنِيٌّ عَلَى السُّكُونِ.", "The waw conjoins; إِنْ «if», the conditional particle that puts verbs in jazm.", "Vâv atıf; «in» câzim şart harfi.", ["in-shartiyya"], pre=("wa",)),
  PART("لَمْ", "lam-jazima", "حَرْفُ نَفْيٍ وَجَزْمٍ وَقَلْبٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "لَمْ, which negates, puts the verb in jazm and turns it to the past.", "«Lem» nefy, cezm ve kalb harfi.", ["jawazim-al-mudari-wal-amr-fil-kafiya"]),
  VERB("يَكُنْ", "kana", "uj", form="kana-wa-akhawatuha", g=["hollow-verbs"], note=(" — نَاقِصٌ، وَحُذِفَتِ الْوَاوُ لِالْتِقَاءِ السَّاكِنَيْنِ، وَالْجُمْلَةُ فِي مَحَلِّ جَزْمٍ فِعْلُ الشَّرْطِ", " — defective; its waw dropped where two quiescent letters met; the clause is the condition, in the seat of jazm", " — nâkıs; iki sâkin karşılaşınca vâvı düştü; cümle şart fiili, mahallen meczûm")),
  PRON_J("لِيَ", "li", "يَ", H("بِمَحْذُوفٍ خَبَرِ يَكُنْ مُقَدَّمٍ — وَفُتِحَتِ الْيَاءُ لِالْتِقَاءِ السَّاكِنَيْنِ", "yakun's omitted predicate, put first — the ya opened with fatḥa before the following sukūn",
         "«yekun»un öne alınmış mahzûf haberine — yâ iki sâkin karşılaştığı için fetha aldı"), ref=SN),
  NOUN("الْحَقُّ", "haqq", "ismk", note=(" — مُؤَخَّرٌ", " — put after", " — sonraya bırakılmış")),
  PART("لَمْ", "lam-jazima", "حَرْفُ نَفْيٍ وَجَزْمٍ وَقَلْبٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "لَمْ, which negates, puts the verb in jazm and turns it to the past.", "«Lem» nefy, cezm ve kalb harfi.", ["jawazim-al-mudari-wal-amr-fil-kafiya"]),
  VERB("أُخَاصِمْ", "khaasama", "uj", form="form-iii-verbs", hid="أَنَا", ref=SN, note=(" — وَالْجُمْلَةُ فِي مَحَلِّ جَزْمٍ جَوَابُ الشَّرْطِ", " — the clause answers the condition, in the seat of jazm", " — cümle şartın cevabı, mahallen meczûm"), p=".")]),
 SEN(4, "So he told him his story, and he said: Go and take them to court.",
     "Ona durumunu anlattı; o da: Git, onlarla davalaş, dedi.",
 [VERB("فَقَصَّ", "qassa", "m", g=["doubled-verbs"], hid="هُوَ", ref=SN, pre=("fa",)), NOUN("قِصَّتَهُ", "qissa", "maful", enc="هُ", ref=SN),
  PRON_J("عَلَيْهِ", "ala", "هِ", H("بِـ«قَصَّ»", "«told»", "«kassa»ya"), ref=SR, p="،"),
  QALA_HID(SR, pre=("fa",)), VERB("انْطَلِقْ", "intalaqa", "amr", form="form-vii-verbs"),
  VERB("فَخَاصِمْهُمْ", "khaasama", "amr", form="form-iii-verbs", enc="هُمْ", encref=QM, pre=("fa",), p=".")]),
 SEN(5, "He went to them and took them to court, and Shurayḥ ruled against his son.",
     "Onlara gitti ve davalaştı; Şüreyh de oğlunun aleyhine hüküm verdi.",
 [VERB("فَانْطَلَقَ", "intalaqa", "m", form="form-vii-verbs", hid="هُوَ", ref=SN, pre=("fa",)),
  PRON_J("إِلَيْهِمْ", "ila", "هِمْ", H("بِـ«انْطَلَقَ»", "«went»", "«intalaka»ya"), ref=QM),
  VERB("فَخَاصَمَهُمْ", "khaasama", "m", form="form-iii-verbs", enc="هُمْ", encref=QM, hid="هُوَ", ref=SN, pre=("fa",), p="،"),
  VERB("فَقَضَى", "qada-verb", "ma", g=["naqis-verbs"], hid="هُوَ", ref=SR, pre=("fa",)),
  PREPT("عَلَى", "ala", H("بِـ«قَضَى»", "«ruled»", "«kadâ»ya")), NOUN("ابْنِهِ", "ibn", "majr", enc="هِ", ref=SR, p=".")]),
 SEN(6, "When he came back to his household, the son said to him: By God, had I not come to you first, I would not have blamed you.",
     "Ailesinin yanına döndüğünde oğlu ona dedi ki: Vallahi önce sana gelmeseydim seni kınamazdım.",
 [QALA_HID(SN, p=None, pre=("fa",)), PRON_J("لَهُ", "li", "هُ", H("بِـ«قَالَ»", "«said»", "«kâle»ye"), ref=SR),
  PART("لَمَّا", "lamma", "ظَرْفٌ بِمَعْنَى «حِينَ» مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ، مُضَافٌ إِلَى الْجُمْلَةِ بَعْدَهُ — وَجَوَابُهُ مَحْذُوفٌ دَلَّ عَلَيْهِ «قَالَ» الْمُتَقَدِّمُ.",
       "An adverb meaning «when», built on sukūn in the seat of nasb, annexed to the clause after it — its answer is left out, the «said» before it showing it.",
       "«-ınca» anlamında zarf, mahallen mansûb, sonraki cümleye muzâf — cevabı mahzûf, öndeki «kâle» ona delâlet eder.", ["maful-fih"]),
  VERB("رَجَعَ", "rajaa", "m", hid="هُوَ", ref=SR, cl=LAMMA_SHART),
  PREPT("إِلَى", "ila", H("بِـ«رَجَعَ»", "«came back»", "«racea»ya")), NOUN("أَهْلِهِ", "ahl", "majr", enc="هِ", ref=SR, p=":"),
  WALLAHI(),
  PART("لَوْ", "law", "حَرْفُ امْتِنَاعٍ لِامْتِنَاعٍ غَيْرُ جَازِمٍ مَبْنِيٌّ عَلَى السُّكُونِ — وَجُمْلَةُ «لَوْ» وَجَوَابِهَا جَوَابُ الْقَسَمِ لَا مَحَلَّ لَهَا.",
       "لَوْ «had …», the particle of a thing withheld because another was; it governs no jazm — the «law» sentence with its answer answers the oath, with no seat.",
       "«Lev» imtinâ' li-imtinâ' harfi, cezm etmez — «lev» cümlesi cevabıyla birlikte kasemin cevabıdır, mahalli yoktur.", ["huruf-al-shart-fil-kafiya", "al-qasam-wal-shart-fil-kafiya"]),
  PART("لَمْ", "lam-jazima", "حَرْفُ نَفْيٍ وَجَزْمٍ وَقَلْبٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "لَمْ, which negates, puts the verb in jazm and turns it to the past.", "«Lem» nefy, cezm ve kalb harfi.", ["jawazim-al-mudari-wal-amr-fil-kafiya"]),
  VERB("أَتَقَدَّمْ", "taqaddama", "uj", form="form-v-verbs", hid="أَنَا", ref=SN, cl=(" — وَالْجُمْلَةُ فِعْلُ الشَّرْطِ لَا مَحَلَّ لَهَا", "; the clause is the condition, with no seat", "; cümle şart fiilidir, mahalli yoktur")),
  PRON_J("إِلَيْكَ", "ila", "كَ", H("بِـ«أَتَقَدَّمْ»", "«come first»", "«etekaddem»e"), ref=SR),
  PART("لَمْ", "lam-jazima", "حَرْفُ نَفْيٍ وَجَزْمٍ وَقَلْبٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "لَمْ, which negates, puts the verb in jazm and turns it to the past.", "«Lem» nefy, cezm ve kalb harfi.", ["jawazim-al-mudari-wal-amr-fil-kafiya"]),
  VERB("أَلُمْكَ", "lama", "uj", g=["hollow-verbs"], enc="كَ", encref=SR, hid="أَنَا", ref=SN,
       note=(" — وَحُذِفَتْ عَيْنُهُ (الْوَاوُ) لِالْتِقَاءِ السَّاكِنَيْنِ: أَلُومُ ← أَلُمْ", " — its middle radical (the waw) dropped where two quiescent letters met: أَلُومُ → أَلُمْ", " — ayn'ül-fiili (vâv) iki sâkin karşılaştığı için düştü: elûmu → elum"),
       cl=(" — وَالْجُمْلَةُ جَوَابُ «لَوْ» لَا مَحَلَّ لَهَا", "; the clause answers «law», with no seat", "; cümle «lev»in cevabıdır, mahalli yoktur"), p=".")]),
 SEN(7, "You have disgraced me.",
     "Beni rezil ettin.",
 [tok("فَضَحْتَنِي", "fadaha", "verb", ["thulathi-mujarrad-babs", "al-bariz-al-muttasil", "ya-al-mutakallim"],
      "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى السُّكُونِ لِاتِّصَالِهِ بِتَاءِ الْفَاعِلِ، وَالتَّاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ فَاعِلٌ، وَالنُّونُ لِلْوِقَايَةِ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ.",
      "A past verb built on sukūn because the doer's ta is attached; the ta («you») is its doer, the nūn guards it, and the ya («me») is its object, in the seat of nasb.",
      "Fâil tâsı bitiştiği için sükûn üzere mebnî mâzî; tâ (sen) fâil, nûn vikâye içindir, yâ (beni) mef'ûlün bih, mahallen mansûb.",
      segments=[seg("فَضَحْ", "fadaha", "verb"), seg("تَ", "pron-2ms", "pron"), seg("نِي", "pron-1s", "pron")], punct=".")]),
 SEN(8, "He said: My little son, by God, you are dearer to me than the earth's fill of people like them;",
     "Dedi ki: Yavrum, vallahi sen bana onlar gibilerle dolu bir yeryüzünden daha sevgilisin;",
 [QALA_HID(SR, pre=("fa",)), YA(), NOUN("بُنَيَّ", "bunayy", "munada", sign="ya", mudaf=True, note=(" — مُضَافٌ إِلَى يَاءِ الْمُتَكَلِّمِ الْمُدْغَمَةِ فِي يَاءِ التَّصْغِيرِ، وَهُوَ تَصْغِيرُ ابْنٍ لِلشَّفَقَةِ", " — annexed to the speaker's ya, merged into the ya of the diminutive: «my little son», in tenderness", " — mütekellim yâsına muzâf, tasgîr yâsına idgâm edilmiş: şefkat için «yavrucuğum»"), p="،"),
  WALLAHI(),
  SEGLEX(PART("لَأَنْتَ", "anta", "اللَّامُ وَاقِعَةٌ فِي جَوَابِ الْقَسَمِ، وَأَنْتَ ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ.", "The lam answers the oath; «you», a detached pronoun built on fatḥa, the mubtadaʾ in the seat of raf'.",
       "Lâm kasemin cevabındadır; «ente» munfasıl zamir, fetha üzere mebnî, mahallen merfû mübtedâ.", ["mubtada-khabar", "huruf-al-qasam-fil-kafiya"], pre=("la-q",), pos="pron"), 0, "lam-qasam"),
  NOUN("أَحَبُّ", "ahabb", "khabar", g=["ism-tafdil"], note=(" — اسْمُ تَفْضِيلٍ، وَالْجُمْلَةُ جَوَابُ الْقَسَمِ لَا مَحَلَّ لَهَا", " — an elative; the sentence answers the oath, with no seat", " — ism-i tafdîl; cümle kasemin cevabıdır, mahalli yoktur")),
  PRON_J("إِلَيَّ", "ila", "يَّ", H("بِـ«أَحَبُّ»", "«dearer»", "«ehabbu»ya"), ref=SR),
  PREPT("مِنْ", "min", H("بِـ«أَحَبُّ»", "«dearer than»", "«ehabbu»ya")), NOUN("مِلْءِ", "mil", "majr", mudaf=True, by="مِنْ"), NOUN("الْأَرْضِ", "ard", "mi"),
  NOUN("مِثْلَهُمْ", "mithl", "tamyiz", enc="هُمْ", ref=QM, mudaf=True, note=(" — تَمْيِيزٌ لِـ«مِلْءِ»: مِثْلُ مِلْءِ الْأَرْضِ ذَهَبًا", " — the specifier of «fill», as in «the earth's fill of gold»", " — «mil'»in temyîzi; «yeryüzü dolusu altın» gibi"), p="؛")]),
 SEN(9, "but God is dearer to me than you.",
     "ama Allah bana senden daha azizdir.",
 [PART("وَلٰكِنَّ", "lakinna", "الْوَاوُ عَاطِفَةٌ، وَلٰكِنَّ حَرْفُ اسْتِدْرَاكٍ وَنَصْبٍ مُشَبَّهٌ بِالْفِعْلِ.", "The waw conjoins; لٰكِنَّ «but», the particle of correction that puts its noun in nasb.", "Vâv atıf; «lâkinne» istidrâk ve nasb harfi.", ["kaanna-lakinna-layta-laalla-fil-kafiya"], pre=("wa",)),
  tok("اللهَ", "allah", "propn", ["inna-wa-akhawatuha"], "لَفْظُ الْجَلَالَةِ اسْمُ لٰكِنَّ مَنْصُوبٌ بِالْفَتْحَةِ.", "The name of God, the noun of لٰكِنَّ, in nasb.", "Lafza-i celâl, «lâkinne»nin ismi, mansûb."),
  PART("هُوَ", "huwa", "ضَمِيرُ فَصْلٍ مَبْنِيٌّ عَلَى الْفَتْحِ لَا مَحَلَّ لَهُ مِنَ الْإِعْرَابِ — وَيَجُوزُ كَوْنُهُ مُبْتَدَأً خَبَرُهُ «أَعَزُّ»، وَالْجُمْلَةُ خَبَرُ لٰكِنَّ.",
       "«He», the pronoun of separation, with no seat — or a mubtadaʾ whose khabar is «dearer», the clause then the predicate of لٰكِنَّ.", "«Hüve» fasl zamiri, mahalli yoktur — ya da haberi «eazzu» olan mübtedâ; cümle «lâkinne»nin haberi.", ["damir-fasl"], pos="pron"),
  NOUN("أَعَزُّ", "aazz", "khinna", g=["ism-tafdil"], note=(" — خَبَرُ «لٰكِنَّ»، اسْمُ تَفْضِيلٍ", " — the predicate of لٰكِنَّ, an elative", " — «lâkinne»nin haberi, ism-i tafdîl")),
  PRON_J("عَلَيَّ", "ala", "يَّ", H("بِـ«أَعَزُّ»", "«dearer»", "«eazzu»ya"), ref=SR),
  PRON_J("مِنْكَ", "min", "كَ", H("بِـ«أَعَزُّ»", "«than»", "«eazzu»ya"), ref=SN, p=".")]),
 SEN(10, "I feared that if I told you the ruling would go against you, you would make a settlement with them and so carry off part of their right.",
     "Hükmün senin aleyhine olduğunu sana haber verirsem, onlarla uzlaşıp haklarının bir kısmını götürmenden korktum.",
 [VERB("خَشِيتُ", "khashiya", "mtu", g=["naqis-verbs"]),
  PART("أَنْ", "an-masdariyya", "حَرْفٌ مَصْدَرِيٌّ وَنَصْبٍ — وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«خَشِيتُ».", "أَنْ, which makes a maṣdar and puts the verb in nasb — the maṣdar is the object of «I feared».", "«En» masdar ve nasb harfi — masdar «haşîtu»nun mef'ûlü.", ["an-masdariyya"]),
  VERB("أُخْبِرَكَ", "akhbara", "us", form="form-iv-verbs", enc="كَ", encref=SN, hid="أَنَا", ref=SR),
  PART("أَنَّ", "anna", "حَرْفُ تَوْكِيدٍ وَنَصْبٍ مُشَبَّهٌ بِالْفِعْلِ — وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ نَصْبٍ بِنَزْعِ الْخَافِضِ: بِأَنَّ.", "أَنَّ «that», which puts its noun in nasb — the maṣdar is in nasb with its letter dropped («of that»).",
       "«Enne» te'kîd ve nasb harfi — masdar, harf-i cerrin hazfiyle mansûb («bi-enne»).", ["inna-wa-akhawatuha", "hadhf-al-jarr"]),
  NOUN("الْقَضَاءَ", "qada", "isminna-anna"),
  PRON_J("عَلَيْكَ", "ala", "كَ", H("بِمَحْذُوفٍ خَبَرِ أَنَّ", "anna's omitted predicate", "enne'nin mahzûf haberine"), ref=SN),
  VERB("فَتُصَالِحَهُمْ", "salaha", "usatf", form="form-iii-verbs", enc="هُمْ", encref=QM, hid="أَنْتَ", ref=SN, pre=("fa",), note=(" — عَلَى «أُخْبِرَكَ»", " — on «I tell you»", " — «uhbirake»ye")),
  VERB("فَتَذْهَبَ", "dhahaba", "usatf", hid="أَنْتَ", ref=SN, pre=("fa",)),
  NOUN("بِبَعْضِ", "bad", "majr", pre=("bi",), mudaf=True, note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«تَذْهَبَ»: ذَهَبَ بِالشَّيْءِ: أَخَذَهُ", " — the phrase hangs on «carry off»: ذَهَبَ بِ to take away", " — câr-mecrûr «tezhebe»ye müteallik: ذَهَبَ بِ götürmek")),
  NOUN("حَقِّهِمْ", "haqq", "mi", enc="هِمْ", ref=QM, p=".")]),
]
CHAPS = [S1]
NEW_GLOSS = {
 "wuhayb": NP("وُهَيْب", "Wuhayb — a man's name (here Wuhayb ibn Khālid al-Baṣrī, d. 165 AH)", "Vüheyb — erkek adı (burada Vüheyb b. Hâlid el-Basrî, ö. 165)"),
 "khaasama": NV("خَاصَمَ", "خ ص م", "III", "to dispute with someone, to take him to court", "biriyle davalaşmak, mahkemeye düşmek"),
}
V_NEW = {"khaasama": SG.derived(SG.B3, SG.W3, "ُ", "خَاصَم", "خَاصِم", "خَاصِم", "مُخَاصَمَة", "مُخَاصِم", "مُخَاصَم", "خُوصِمَ", "يُخَاصَمُ",
                                "مِنْ بَابِ الْمُفَاعَلَةِ: خَاصَمَهُ يُخَاصِمُهُ مُخَاصَمَةً وَخِصَامًا: نَازَعَهُ وَجَادَلَهُ.")}
GLOSS_HERE = {"musa": ("Mūsā — here Mūsā ibn Ismāʿīl al-Tabūdhakī, the Baṣran master of ḥadīth", "Mûsâ — burada Basralı hadis hâfızı Mûsâ b. İsmâil et-Tebûzekî"),
              "dawud": ("Dāwūd — here Dāwūd ibn Abī Hind, the Baṣran Successor", "Dâvûd — burada Basralı tâbiî Dâvûd b. Ebî Hind"),
              "nazara": ("to look into, to consider (a matter)", "(bir işe) bakmak, düşünmek")}
HOCA = [("«مِثْلَهُمْ» vowelled as the tamyīz of «مِلْءِ» (the earth's fill of men like them); «مِثْلِهِمْ» as a naʿt is the other reading the bare letters allow", "«mislehum» «mil'»in temyîzi olarak harekelendi; harekesiz harfler na't olarak «mislihim» okumaya da izin verir"),
        ("«وَلٰكِنَّ اللهَ هُوَ أَعَزُّ» — لٰكِنَّ with its shadda (the bare letters allow the light «وَلٰكِنِ اللهُ»); «هُوَ» a pronoun of separation", "«ve lâkinnallâhe huve eazzu» — şeddeli «lâkinne» (harekesiz harfler hafif «lâkini'llâhu»ya da izin verir); «hüve» fasl zamiri"),
        ("«فَقَالَ لَهُ لَمَّا رَجَعَ إِلَى أَهْلِهِ» — the speaker taken to be the son; «لَمَّا»'s answer left out, the «قَالَ» before it showing it", "«fe-kâle lehû lemmâ race'a ilâ ehlihî» — söyleyen oğul alındı; «lemmâ»nın cevabı mahzûf, öndeki «kâle» delâlet eder"),
        ("«أَنَّ الْقَضَاءَ عَلَيْكَ» — in nasb with «بِ» dropped (أَخْبَرَهُ بِكَذَا); the second object of «أُخْبِرَ» is the other reading", "«enne'l-kadâe aleyke» — «bi» hazfiyle mansûb; «uhbira»nın ikinci mef'ûlü de olabilir"),
        ("«لِيَ الْحَقُّ» — the ya of «لِي» opened before the article (لِيَ)", "«liye'l-hakku» — «lî»nin yâsı harf-i târiften önce fethalı okundu")]
MANIFEST = manifest_tabaqat(SLUG, 4, {"ar": "شُرَيْحٌ يَقْضِي عَلَى ابْنِهِ", "en": "Shurayḥ Rules Against His Son", "tr": "Şüreyh Oğlunun Aleyhine Hükmeder"},
  {"ar": "الْقَاضِي وَابْنُهُ وَالْحَقُّ", "en": "The judge, his son, and the right", "tr": "Kadı, oğlu ve hak"}, "tabiun",
  "Shurayḥ's entry, vol. 6, printed pp. 184–185 (Shamela pp. 2116–2117)", "Şüreyh maddesi, cilt 6, matbû s. 184–185 (Şâmile s. 2116–2117)", "تَرْجَمَةُ شُرَيْحٍ، الْجُزْءُ ٦، ص ١٨٤–١٨٥ (الشَّامِلَةُ ص ٢١١٦–٢١١٧)",
  "ʿĀmir al-Shaʿbī's khabar whole, from «أخبرنا موسى بن إسماعيل» to «فتذهب ببعض حقهم.»", "Âmir eş-Şa'bî'nin haberinin tamamı, «أخبرنا موسى بن إسماعيل»den «فتذهب ببعض حقهم.»a kadar",
  "خَبَرُ عَامِرٍ الشَّعْبِيِّ كُلُّهُ، مِنْ «أَخْبَرَنَا مُوسَى بْنُ إِسْمَاعِيلَ» إِلَى «فَتَذْهَبَ بِبَعْضِ حَقِّهِمْ»",
  kept=[("«اهله» بِلَا هَمْزٍ كَمَا فِي النَّصِّ الْإِلِكْتُرُونِيِّ، وَكُتِبَ «أَهْلِهِ» بِالْحُرُوفِ نَفْسِهَا", "the e-text's «اهله» (no hamza seat) is written أَهْلِهِ — the same letters", "e-metnin «اهله» (hemzesiz) yazımı aynı harflerle أَهْلِهِ yazıldı")],
  hoca=HOCA)
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW_GLOSS, MANIFEST, GLOSS_HERE, V_NEW=V_NEW)
