"""al-Nadwī, al-Sīra al-Nabawiyya — chapter 141: «إسلام أبي بكر بن أبي قحافة وفضله في الدعوة إلى الإسلام», Shamela pp. 174–175, printed pp. 183–184: the whole section
under the editor's bracketed heading (the heading not shown). «وأسلم أبو بكر …» to «… ويجلس إليه .» v495-NDW, round 8."""
from sira495_common import *

N_ = 141
TITLE = {"ar": "إِسْلَامُ أَبِي بَكْرِ بْنِ أَبِي قُحَافَةَ وَفَضْلُهُ فِي الدَّعْوَةِ إِلَى الْإِسْلَامِ",
         "en": "Abū Bakr ibn Abī Quḥāfa Becomes Muslim, and His Merit in Calling to Islam",
         "tr": "Ebû Bekir b. Ebû Kuhâfe'nin Müslüman Oluşu ve İslâm'a Dâvetteki Fazileti"}
META = {"pages": "183–184", "en": "Abū Bakr became Muslim and made it known: a man of standing in Quraysh for his mind, his manliness and his balance, loved and easy, a scholar of their lineages, a merchant of good character; he called to Allah and to Islam those of his people whom he trusted (s1–s5)",
        "tr": "Ebû Bekir Müslüman oldu ve bunu açıkladı: aklı, mertliği ve dengesiyle Kureyş içinde mevki sahibi, sevilen, yumuşak huylu, soyları bilen, güzel ahlâklı bir tâcir; kavminden güvendiklerini Allah'a ve İslâm'a çağırdı (s1–s5)"}
AB = "أَبِي بَكْرٍ|Abū Bakr|Ebû Bekir"
MAN = "الْمَوْصُولِ «مَنْ»|the relative «whom»|«men»"
HOCA = [("ch. 141 s5: «مَنْ» is the object of «يَدْعُو» (he called … those whom he trusted), and «يَغْشَاهُ» here = comes to him, visits him", "Bölüm 141 s5: «men» «yed'û» fiilinin mef'ûlüdür (güvendiği kimseleri … çağırırdı); «يَغْشَاهُ» burada «yanına gelip gider» demektir")]
LEFT = []
S = [
 SEN(1, "And Abū Bakr ibn Abī Quḥāfa became Muslim,", "Ebû Bekir b. Ebû Kuhâfe de Müslüman oldu;",
 [VB("وَأَسْلَمَ", "aslama", "became Muslim|Müslüman oldu", "past", pre="wa", g=("form-iv-verbs",)),
  ABU("raf", "fail"),
  NM("بَكْرِ", "bakr-siddiq", "mi", "jarr", "Bakr|Bekir", note=NOTAN), IBN("raf", "أَبُو بَكْرٍ|Abū Bakr|Ebû Bekir"),
  ABU("jarr", "mi"), NM("قُحَافَةَ", "quhafa", "mi", "jarr-fd", "Quḥāfa|Kuhâfe", p="،")]),
 SEN(2, "and he had a standing in Quraysh, for his mind, his manliness and his balance;", "aklı, mertliği ve dengesi sebebiyle Kureyş içinde bir mevkii vardı;",
 [T("وَكَانَتْ", "kana", "verb", ["kana-wa-akhawatuha", "hollow-verbs", "atf-nasaq"], "الْوَاوُ عَاطِفَةٌ، وَكَانَتْ فِعْلٌ مَاضٍ نَاقِصٌ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالتَّاءُ لِلتَّأْنِيثِ.", "The waw conjoins; the defective past verb «was», with the ta of the feminine.", "Vâv atıf; nâkıs mâzî «idi», tâ te'nîs için.", pre=("wa",)),
  JH("لَهُ", "li", "هُ", AB, "x:بِمَحْذُوفٍ خَبَرِ «كَانَ» الْمُقَدَّمِ|an omitted predicate of kāna, placed first|kâne'nin öne alınmış mahzûf haberine", "he had|onun vardı"),
  W("مَنْزِلَةٌ", "manzila", "ikana-m", "raf", "a standing|bir mevki"),
  H("فِي", "fi", "in|içinde"), W("قُرَيْشٍ", "quraysh", "maj", "jarr", "Quraysh|Kureyş", by="فِي", hang="x:بِمَحْذُوفٍ نَعْتٍ لِـ«مَنْزِلَةٌ»|an omitted adjective of «a standing»|«menzile» kelimesinin mahzûf sıfatına", p="،", pos="propn"),
  PR("لِعَقْلِهِ", "li", "aql", "his mind|aklı", "x:بِخَبَرِ «كَانَ» الْمَحْذُوفِ|the omitted predicate of kāna|kâne'nin mahzûf haberine", enc="هِ", who=AB, note="وَاللَّامُ لِلتَّعْلِيلِ|the lam gives the reason|lâm sebep bildirir"),
  W("وَمُرُوءَتِهِ", "muruwa", "atf", "jarr", "his manliness|mertliği", "عَقْلِهِ|his mind|aklıhî", pre="wa", enc="هِ", who=AB),
  W("وَاعْتِدَالِهِ", "itidal", "atf", "jarr", "his balance|dengesi", "عَقْلِهِ|his mind|aklıhî", pre="wa", enc="هِ", who=AB, p="،")]),
 SEN(3, "he made his Islam known; and he was a man loved and easy, learned in the lineages of Quraysh and in their news;", "Müslümanlığını açıkladı; sevilen, yumuşak huylu, Kureyş'in soylarını ve haberlerini bilen bir adamdı;",
 [VB("وَأَظْهَرَ", "azhara", "made known|açıkladı", "past", "هُوَ|" + AB, pre="wa", g=("form-iv-verbs",)),
  W("إِسْلَامَهُ", "islam", "obj", "nasb", "his Islam|Müslümanlığını", enc="هُ", who=AB, p="،"),
  O("وَقَدْ", "qad", "part", "qad-harf atf-nasaq", "الْوَاوُ عَاطِفَةٌ، وَقَدْ حَرْفُ تَحْقِيقٍ مَبْنِيٌّ عَلَى السُّكُونِ|The waw conjoins; قَدْ, a particle of realisation|Vâv atıf; «kad» tahkîk harfi", pre=("wa",)),
  T("كَانَ", "kana", "verb", ["kana-wa-akhawatuha", "hollow-verbs"], "فِعْلٌ مَاضٍ نَاقِصٌ مَبْنِيٌّ عَلَى الْفَتْحِ، وَاسْمُهُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى أَبِي بَكْرٍ.", "The defective past verb «was»; its noun the hidden «he» (Abū Bakr).", "Nâkıs mâzî «idi»; ismi gizli «hüve» (Ebû Bekir)."),
  W("رَجُلًا", "rajul", "kkana", "nasb", "a man|bir adam"),
  W("مُحَبَّبًا", "muhabbab", "naat", "nasb", "loved|sevilen", "رَجُلًا|a man|racülen", g=("ism-maful",)),
  W("سَهْلًا", "sahl-gentle", "naat2", "nasb", "easy, gentle|yumuşak huylu", "رَجُلًا|a man|racülen", p="،"),
  W("عَالِمًا", "alim-knowing", "kkana2", "nasb", "learned|bilen", g=("ism-fail",), note="أَوْ نَعْتٌ ثَالِثٌ لِـ«رَجُلًا»|or a third adjective of «a man»|ya da «racülen» kelimesinin üçüncü na'tı"),
  PR("بِأَنْسَابِ", "bi", "nasab", "the lineages of|soyları", "n:عَالِمًا|learned|âlimen", mudaf=True, g=("jam-taksir",)),
  W("قُرَيْشٍ", "quraysh", "mi", "jarr", "Quraysh|Kureyş", pos="propn"),
  T("وَبِأَخْبَارِهَا", "bi", "prep", ["huruf-jarr", "atf-nasaq", "al-bariz-al-muttasil", "jam-taksir"], "الْوَاوُ عَاطِفَةٌ، وَالْبَاءُ حَرْفُ جَرٍّ، وَأَخْبَارِ مَجْرُورٌ بِالْبَاءِ وَعَلَامَةُ جَرِّهِ الْكَسْرَةُ، مُضَافٌ، وَهَا ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ، يَعُودُ عَلَى قُرَيْشٍ — وَالْجَارُّ وَالْمَجْرُورُ مَعْطُوفٌ عَلَى «بِأَنْسَابِ».",
    "The waw conjoins; the ba, a jarr letter; «their news» in jarr, annexed to «their» (Quraysh) — the phrase is conjoined to «in the lineages».", "Vâv atıf; bâ cer harfi; «haberleri» mecrûr, «hâ»ya (Kureyş) muzâf — câr-mecrûr «bi-ensâbi» üzerine ma'tûf.", p="،", segs=[("وَ", "wa", "conj"), ("بِ", "bi", "prep"), ("أَخْبَارِ", "akhbar", "noun"), ("هَا", "pron-3fs", "pron")])]),
 SEN(4, "and he was a merchant, a man of good character and kindness;", "tâcirdi, güzel ahlâk ve iyilik sahibiydi;",
 [T("وَكَانَ", "kana", "verb", ["kana-wa-akhawatuha", "hollow-verbs", "atf-nasaq"], "الْوَاوُ عَاطِفَةٌ، وَكَانَ فِعْلٌ مَاضٍ نَاقِصٌ مَبْنِيٌّ عَلَى الْفَتْحِ، وَاسْمُهُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى أَبِي بَكْرٍ.", "The waw conjoins; the defective past verb «was»; its noun the hidden «he» (Abū Bakr).", "Vâv atıf; nâkıs mâzî «idi»; ismi gizli «hüve» (Ebû Bekir).", pre=("wa",)),
  W("تَاجِرًا", "tajir", "kkana", "nasb", "a merchant|tâcir", p="،"),
  W("ذَا", "dhu", "kkana2", "nasb-5", "a man of|sahibi", mudaf=True),
  W("خُلُقٍ", "khuluq", "mi", "jarr", "(good) character|(güzel) ahlâk"),
  W("وَمَعْرُوفٍ", "maruf", "atf", "jarr", "kindness|iyilik", "خُلُقٍ|character|hulukın", pre="wa", p="،")]),
 SEN(5, "so he began to call to Allah and to Islam those of his people whom he trusted, of those who came to him and sat with him.", "böylece kavminden güvendiği kimseleri, yanına gelip gidenleri ve kendisiyle oturanları, Allah'a ve İslâm'a çağırmaya başladı.",
 [T("فَجَعَلَ", "jaala-began", "verb", ["atf-nasaq", "afal-al-muqaraba-fil-kafiya"], "الْفَاءُ عَاطِفَةٌ، وَجَعَلَ فِعْلٌ مَاضٍ نَاقِصٌ مِنْ أَفْعَالِ الشُّرُوعِ مَبْنِيٌّ عَلَى الْفَتْحِ، وَاسْمُهُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى أَبِي بَكْرٍ.",
    "The fa conjoins; «began», a past verb of the verbs of beginning; its noun the hidden «he» (Abū Bakr).", "Fâ atıf; «başladı» ef'âl-i şurû'dan nâkıs mâzî; ismi gizli «hüve» (Ebû Bekir).", pre=("fa",)),
  VB("يَدْعُو", "daa", "to call|çağırmaya", "raf-u", "هُوَ|" + AB, g=("naqis-verbs",), cl="وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ خَبَرُ «جَعَلَ»|the clause is the predicate of «began», in the seat of nasb|cümle «ceale» fiilinin haberi, mahallen mansûb"),
  H("إِلَى", "ila", "to|-e"), T("اللهِ", "allah", "propn", ["huruf-jarr"], "لَفْظُ الْجَلَالَةِ مَجْرُورٌ بِـ«إِلَى» وَعَلَامَةُ جَرِّهِ الْكَسْرَةُ" + J("بِـ«يَدْعُو»") + ".", "The name of Allah, in jarr after ilā — the phrase hangs on «to call».", "Lafza-i celâl, «ilâ» ile mecrûr — câr-mecrûr «yed'û» fiiline müteallik."),
  H("وَإِلَى", "ila", "to|-e", pre="wa"), W("الْإِسْلَامِ", "islam", "maj", "jarr", "Islam|İslâm", by="إِلَى", hang="v:يَدْعُو|to call|yed'û", p="،"),
  O("مَنْ", "man", "pron", "ism-mawsul maful-bihi", "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«يَدْعُو»|«Whom» (= those whom), a relative noun, built on sukūn, in the seat of nasb as the object of «to call»|«Men» («kimse(ler)i») ism-i mevsûl, sükûn üzere mebnî, «yed'û» fiilinin mef'ûlü olarak mahallen mansûb"),
  VB("وَثِقَ", "wathiqa", "trusted|güvendi", "past", "هُوَ|" + AB, cl="sila", g=("mithal-verbs",)),
  JH("بِهِ", "bi", "هِ", MAN, "v:وَثِقَ|trusted|vesika", "in him|ona", note="وَهُوَ الْعَائِدُ|it is the pronoun that returns to the relative|âid zamiridir"),
  H("مِنْ", "min", "of|-den"), W("قَوْمِهِ", "qawm", "maj", "jarr", "his people|kavmi", by="مِنْ", enc="هِ", who=AB, hang="x:بِمَحْذُوفٍ حَالٍ مِنْ «مَنْ»|an omitted ḥāl of «whom»|«men» kelimesinden mahzûf hâle", p="،"),
  T("مِمَّنْ", "man", "pron", ["huruf-jarr", "ism-mawsul"], "مِنْ حَرْفُ جَرٍّ، وَمَنْ اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ — وَأُدْغِمَتِ النُّونُ فِي الْمِيمِ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِمَحْذُوفٍ حَالٍ ثَانِيَةٍ مِنْ «مَنْ» الْأُولَى.",
    "Min, a jarr letter, with «who», a relative noun in the seat of jarr (the nūn merged in the mīm) — the phrase hangs on an omitted second ḥāl of the first «whom».", "«Min» cer harfi; «men» ism-i mevsûl, mahallen mecrûr (nûn mîme idgam edildi) — câr-mecrûr ilk «men» kelimesinden ikinci mahzûf hâle müteallik.", segs=[("مِ", "min", "prep"), ("مَّنْ", "man", "pron")]),
  VB("يَغْشَاهُ", "ghashiya-visit", "came to (him)|gelirdi", "raf-a", "هُوَ|" + MAN, enc="هُ", who=AB, cl="sila", g=("naqis-verbs",)),
  VB("وَيَجْلِسُ", "jalasa", "sat|otururdu", "raf", "هُوَ|" + MAN, pre="wa", cl="وَالْجُمْلَةُ مَعْطُوفَةٌ عَلَى جُمْلَةِ الصِّلَةِ لَا مَحَلَّ لَهَا مِنَ الْإِعْرَابِ|the clause is conjoined to the ṣila, with no seat|cümle sıla cümlesine ma'tûf, mahalli yoktur"),
  JH("إِلَيْهِ", "ila", "هِ", AB, "v:يَجْلِسُ|sat|yeclisü", "with him|onunla", p=".")]),
]
NEW = {"bakr-siddiq": NP("بَكْر", "Bakr — in «Abū Bakr» al-Ṣiddīq, ʿAbd Allāh ibn ʿUthmān Abī Quḥāfa, the Companion, the first Caliph (may Allah be pleased with him)", "Bekir — «Ebû Bekir» es-Sıddîk, Abdullah b. Osman (Ebû Kuhâfe), sahâbî, ilk halife (radıyallâhu anh)", level=1),
       "quhafa": NP("قُحَافَة", "Quḥāfa — in «Abū Quḥāfa», the kunya of ʿUthmān ibn ʿĀmir, the father of Abū Bakr al-Ṣiddīq", "Kuhâfe — «Ebû Kuhâfe» künyesinde: Osman b. Âmir, Hz. Ebû Bekir'in babası", level=4),
       "muhabbab": NN("مُحَبَّب", "ح ب ب", "loved, dear to people (the ism mafʿūl of حَبَّبَ)", "sevilen, sevdirilmiş («habbebe»nin ism-i mef'ûlü)", level=4),
       "sahl-gentle": NN("سَهْل", "س ه ل", "easy, gentle in character", "yumuşak huylu, kolay geçinilen", level=4),
       "jaala-began": NV("جَعَلَ", "ج ع ل", "I", "to begin to … (one of the verbs of beginning, before a present verb)", "…maya başlamak (muzâriden önce, ef'âl-i şurû'dan)", level=3),
       "ghashiya-visit": NV("غَشِيَ", "غ ش ي", "I", "to come to, to visit (someone)", "(birinin) yanına gelmek, ona gelip gitmek", level=5)}
V = {"jaala-began": cells("jaala", (), note="جَعَلَ يَفْعَلُ كَذَا: شَرَعَ فِيهِ — مِنْ أَفْعَالِ الشُّرُوعِ، تَرْفَعُ الِاسْمَ وَتَنْصِبُ الْخَبَرَ."), "ghashiya-visit": cells("ghashiya", ())}
GLOSS_HERE = {}
