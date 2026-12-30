"""al-Nadwī, al-Sīra al-Nabawiyya — chapter 142: «إسلام أشراف من قريش», Shamela p. 175, printed p. 184: the whole section under the editor's bracketed heading (the
heading not shown). «وأسلم بدعوته …» to «… وتحدّث به .» v495-NDW, round 8."""
from sira495_common import *

N_ = 142
TITLE = {"ar": "إِسْلَامُ أَشْرَافٍ مِنْ قُرَيْشٍ", "en": "Nobles of Quraysh Become Muslims", "tr": "Kureyş'in İleri Gelenlerinden Bir Kısmının Müslüman Oluşu"}
META = {"pages": "184", "en": "through Abū Bakr's call nobles of Quraysh became Muslims — ʿUthmān, al-Zubayr, ʿAbd al-Raḥmān ibn ʿAwf, Saʿd ibn Abī Waqqāṣ and Ṭalḥa — and others followed them; then people entered Islam in groups, men and women, till it was spoken of in Makka (s1–s7)",
        "tr": "Ebû Bekir'in dâvetiyle Kureyş'in ileri gelenlerinden Osman, Zübeyr, Abdurrahman b. Avf, Sa'd b. Ebî Vakkâs ve Talha Müslüman oldu; başkaları da onları izledi; sonra erkeklerden ve kadınlardan insanlar bölük bölük İslâm'a girdi, Mekke'de ondan söz edilir oldu (s1–s7)"}
AB = "أَبِي بَكْرٍ|Abū Bakr|Ebû Bekir"
AW, RW = "الْأَشْرَافِ|the nobles|ileri gelenler", "الرِّجَالِ|the men|adamlar"
ASH = "أَشْرَافٌ|nobles|eşrâfün"; RJ = "رِجَالٌ|men|ricâlün"; UTH = "عُثْمَانُ|ʿUthmān|Osmân"; ABU_U = "أَبُو عُبَيْدَةَ|Abū ʿUbayda|Ebû Ubeyde"
QUR = "x:بِمَحْذُوفٍ نَعْتٍ لِـ«{0}»|an omitted adjective of «{1}»|«{2}» kelimesinin mahzûf sıfatına"
def FROM_Q(of, p="،"): return [H("مِنْ", "min", "of|-den"), W("قُرَيْشٍ", "quraysh", "maj", "jarr", "Quraysh|Kureyş", by="مِنْ", hang=QUR.format(*of.split("|")), p=p, pos="propn")]
def LAHUM(who): return JH("لَهُمْ", "li", "هُمْ", who, "x:بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ|an omitted predicate, placed first|öne alınmış mahzûf habere", "they had|onların vardı")
CL_N = "وَالْجُمْلَةُ الِاسْمِيَّةُ فِي مَحَلِّ رَفْعٍ نَعْتٌ لِـ«{0}»|the nominal clause is an adjective of «{1}», in the seat of raf'|isim cümlesi «{2}» kelimesinin na'tı, mahallen merfû"
def NMW(full, lex, mean, of, case="raf", **kw): return NM(full, lex, "atf", case, mean, of=of, pre="wa", **kw)
HOCA = [("ch. 142 s1: «سُؤْدُد» — with the hamza read with two ḍammas; «سُودَد» (no hamza) is the other form", "Bölüm 142 s1: «سُؤْدُد» — hemzeli şekli iki damme ile okundu; öteki şekli hemzesiz «سُودَد»"),
        ("ch. 142 s7: «وَتُحُدِّثَ بِهِ» read in the passive (it was spoken of); the print sets the shadda only", "Bölüm 142 s7: «وَتُحُدِّثَ بِهِ» meçhul okundu (ondan söz edildi); basmada yalnız şedde var"),
        ("ch. 142 s7: «أَرْسَالًا» — a ḥāl of «النَّاسُ», the plural of «رَسَل»: group after group", "Bölüm 142 s7: «أَرْسَالًا» — «en-nâs»tan hâl, «رَسَل»in çoğulu: bölük bölük")]
LEFT = []
def P5(p=None):  # «عنهم» of the prayer
    return JH("عَنْهُمْ", "an", "هُمْ", "الْمَذْكُورِينَ|those named|anılanlar", "v:رَضِيَ|be pleased|radıye", "with them|onlardan", p=p)
S = [
 SEN(1, "And through his call nobles of Quraysh became Muslims, men of standing and mastery:", "Onun dâvetiyle Kureyş'in ileri gelenlerinden, mevki ve itibar sahibi kimseler Müslüman oldu;",
 [VB("وَأَسْلَمَ", "aslama", "became Muslim|Müslüman oldu", "past", pre="wa", g=("form-iv-verbs",)),
  PR("بِدَعْوَتِهِ", "bi", "dawa", "his call|dâveti", "v:أَسْلَمَ|became Muslim|esleme", enc="هِ", who=AB, note="وَالْبَاءُ لِلسَّبَبِيَّةِ|the ba of the cause|bâ sebep bildirir"),
  W("أَشْرَافٌ", "sharif", "fail", "raf", "nobles|ileri gelenler", g=("jam-taksir",)),
  *FROM_Q(ASH),
  LAHUM(AW), W("مَكَانَةٌ", "makana", "mub-m", "raf", "standing|mevki", note=CL_N.format(*ASH.split("|"))),
  W("وَسُؤْدُدٌ", "sudud", "atf", "raf", "mastery, honour|itibar", "مَكَانَةٌ|standing|mekânetün", pre="wa", p="،")]),
 SEN(2, "among them ʿUthmān ibn ʿAffān, al-Zubayr ibn al-ʿAwwām, ʿAbd al-Raḥmān ibn ʿAwf, Saʿd ibn Abī Waqqāṣ and Ṭalḥa ibn ʿUbayd Allāh.", "onlardan: Osman b. Affân, Zübeyr b. Avvâm, Abdurrahman b. Avf, Sa'd b. Ebî Vakkâs ve Talha b. Ubeydullah;",
 [JH("مِنْهُمْ", "min", "هُمْ", AW, "x:بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ|an omitted predicate, placed first|öne alınmış mahzûf habere", "among them|onlardan"),
  NM("عُثْمَانُ", "uthman-ibn-affan", "mub-m", "raf", "ʿUthmān|Osman", note="مَمْنُوعٌ مِنَ الصَّرْفِ|a diptote|gayr-i munsarif", g=("mamnu-min-sarf",)), IBN("raf", UTH), NM("عَفَّانَ", "affan-name", "mi", "jarr-fd", "ʿAffān|Affân", p="،"),
  NMW("وَالزُّبَيْرُ", "zubayr-ibn-awwam", "al-Zubayr|Zübeyr", UTH), IBN("raf", "الزُّبَيْرُ|al-Zubayr|ez-Zübeyr"), NM("الْعَوَّامِ", "awwam-name", "mi", "jarr", "al-ʿAwwām|Avvâm", p="،"),
  W("وَعَبْدُ", "abd-rahman-ibn-awf", "atf", "raf", "ʿAbd (al-Raḥmān)|Abdu(rrahman)", UTH, pre="wa", mudaf=True, pos="propn"), NM("الرَّحْمٰنِ", "rahman", "mi", "jarr", "the All-Merciful|Rahmân"), IBN("raf", "عَبْدُ الرَّحْمٰنِ|ʿAbd al-Raḥmān|Abdurrahman"), NM("عَوْفٍ", "awf-name", "mi", "jarr", "ʿAwf|Avf", p="،"),
  NMW("وَسَعْدُ", "sad-ibn-abi-waqqas", "Saʿd|Sa'd", UTH, note=NOTAN), IBN("raf", "سَعْدُ|Saʿd|Sa'd"), ABU("jarr", "mi"), NM("وَقَّاصٍ", "waqqas-name", "mi", "jarr", "Waqqāṣ|Vakkâs", p="،"),
  NMW("وَطَلْحَةُ", "talha-ibn-ubayd-allah", "Ṭalḥa|Talha", UTH, note="مَمْنُوعٌ مِنَ الصَّرْفِ|a diptote|gayr-i munsarif"), IBN("raf", "طَلْحَةُ|Ṭalḥa|Talha"), NM("عُبَيْدِ", "ubayd-allah-name", "mi", "jarr", "ʿUbayd (Allāh)|Ubeyd(ullah)", mudaf=True), ALLAH("jarr", "mi", p="،")]),
 SEN(3, "He brought them to the Messenger of Allah (peace and blessings be upon him), and they became Muslims.", "onları Resûlullah'a (sallallâhu aleyhi ve sellem) getirdi, onlar da Müslüman oldular.",
 [VB("فَجَاءَ", "jaa", "came|geldi", "past", "هُوَ|" + AB, pre="fa", g=("hollow-verbs", "mahmuz-verbs"), note="وَ«جَاءَ بِهِ»: أَتَى بِهِ|with the ba: «brought»|bâ ile: «getirdi»"),
  JH("بِهِمْ", "bi", "هِمْ", "الْأَشْرَافِ|the nobles|ileri gelenler", "v:جَاءَ|came|câe", "(with) them|onları", note="وَالْبَاءُ لِلتَّعْدِيَةِ|the ba makes the verb transitive|bâ fiili müteaddî yapar"),
  H("إِلَى", "ila", "to|-e"), W("رَسُولِ", "rasul", "maj", "jarr", "the Messenger|Resûl", by="إِلَى", mudaf=True, hang="v:جَاءَ|came|câe"), *RI(),
  VB("فَأَسْلَمُوا", "aslama", "became Muslims|Müslüman oldular", "past-w", "@الْأَشْرَافِ|the nobles|ileri gelenler", pre="fa", g=("form-iv-verbs",), p=".")]),
 SEN(4, "And men of Quraysh followed them, men of honour and standing:", "Onları Kureyş'ten şeref ve mevki sahibi adamlar izledi;",
 [VB("وَتَلَاهُمْ", "tala-follow", "followed|izledi", "past-e", pre="wa", enc="هُمْ", who="الْأَشْرَافِ|the nobles|ileri gelenler", g=("naqis-verbs",)),
  W("رِجَالٌ", "rijal", "fail", "raf", "men|adamlar", g=("jam-taksir",)), *FROM_Q(RJ),
  LAHUM(RW), W("شَرَفٌ", "sharaf", "mub-m", "raf", "honour|şeref", note=CL_N.format(*RJ.split("|"))),
  W("وَمَكَانَةٌ", "makana", "atf", "raf", "standing|mevki", "شَرَفٌ|honour|şerefün", pre="wa", p="،")]),
 SEN(5, "among them Abū ʿUbayda ibn al-Jarrāḥ, al-Arqam ibn Abī al-Arqam, ʿUthmān ibn Maẓʿūn, ʿUbayda ibn al-Ḥārith ibn al-Muṭṭalib ibn ʿAbd Manāf,", "onlardan: Ebû Ubeyde b. Cerrâh, Erkam b. Ebi'l-Erkam, Osman b. Maz'ûn, Ubeyde b. Hâris b. Muttalib b. Abdümenâf,",
 [JH("مِنْهُمْ", "min", "هُمْ", RW, "x:بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ|an omitted predicate, placed first|öne alınmış mahzûf habere", "among them|onlardan"),
  ABU("raf", "mub-m"), NM("عُبَيْدَةَ", "ubayda-ibn-jarrah", "mi", "jarr-fd", "ʿUbayda|Ubeyde"), IBN("raf", ABU_U), NM("الْجَرَّاحِ", "jarrah-name", "mi", "jarr", "al-Jarrāḥ|Cerrâh", p="،"),
  NMW("وَالْأَرْقَمُ", "arqam-ibn-abi-arqam", "al-Arqam|Erkam", ABU_U), IBN("raf", "الْأَرْقَمُ|al-Arqam|el-Erkam"), ABU("jarr", "mi"), NM("الْأَرْقَمِ", "arqam-father", "mi", "jarr", "al-Arqam|Erkam", p="،"),
  NMW("وَعُثْمَانُ", "uthman-ibn-mazun", "ʿUthmān|Osman", ABU_U), IBN("raf", UTH), NM("مَظْعُونٍ", "mazun-name", "mi", "jarr", "Maẓʿūn|Maz'ûn", p="،"),
  NMW("وَعُبَيْدَةُ", "ubayda-ibn-harith", "ʿUbayda|Ubeyde", ABU_U), IBN("raf", "عُبَيْدَةُ|ʿUbayda|Ubeyde"), NM("الْحَارِثِ", "harith-ibn-muttalib", "mi", "jarr", "al-Ḥārith|Hâris"), IBN("jarr", "الْحَارِثِ|al-Ḥārith|el-Hâris"),
  NM("الْمُطَّلِبِ", "muttalib-ibn-manaf", "mi", "jarr", "al-Muṭṭalib|Muttalib"), IBN("jarr", "الْمُطَّلِبِ|al-Muṭṭalib|el-Muttalib"), W("عَبْدِ", "abd-manaf-abd", "mi", "jarr", "ʿAbd (Manāf)|Abd(ümenâf)", mudaf=True, pos="propn"), NM("مَنَافٍ", "manaf", "mi", "jarr", "Manāf|Menâf", p="،")]),
 SEN(6, "Saʿīd ibn Zayd, Khabbāb ibn al-Aratt, ʿAbd Allāh ibn Masʿūd, ʿAmmār ibn Yāsir, Ṣuhayb and others — may Allah be pleased with them.", "Saîd b. Zeyd, Habbâb b. Eret, Abdullah b. Mes'ûd, Ammâr b. Yâsir, Suheyb ve başkaları (Allah onlardan razı olsun).",
 [NMW("وَسَعِيدُ", "said-ibn-zayd", "Saʿīd|Saîd", ABU_U, note=NOTAN), IBN("raf", "سَعِيدُ|Saʿīd|Saîd"), NM("زَيْدٍ", "zayd-ibn-amr", "mi", "jarr", "Zayd|Zeyd", p="،"),
  NMW("وَخَبَّابُ", "khabbab", "Khabbāb|Habbâb", ABU_U, note=NOTAN), IBN("raf", "خَبَّابُ|Khabbāb|Habbâb"), NM("الْأَرَتِّ", "aratt-name", "mi", "jarr", "al-Aratt|Eret", p="،"),
  W("وَعَبْدُ", "abd-allah-ibn-masud", "atf", "raf", "ʿAbd (Allāh)|Abd(ullah)", ABU_U, pre="wa", mudaf=True, pos="propn"), ALLAH("jarr", "mi"), IBN("raf", "عَبْدُ اللهِ|ʿAbd Allāh|Abdullah"), NM("مَسْعُودٍ", "masud-father", "mi", "jarr", "Masʿūd|Mes'ûd", p="،"),
  NMW("وَعَمَّارُ", "ammar-ibn-yasir", "ʿAmmār|Ammâr", ABU_U, note=NOTAN), IBN("raf", "عَمَّارُ|ʿAmmār|Ammâr"), NM("يَاسِرٍ", "yasir-name", "mi", "jarr", "Yāsir|Yâsir", p="،"),
  NMW("وَصُهَيْبٌ", "suhayb-rumi", "Ṣuhayb|Suheyb", ABU_U, p="،"),
  W("وَغَيْرُهُمْ", "ghayr", "atf", "raf", "others than they|onlardan başkaları", ABU_U, pre="wa", enc="هُمْ", who="الْمَذْكُورِينَ|those named|anılanlar", p="—"),
  T("رَضِيَ", "radiya", "verb", ["thulathi-mujarrad-babs", "naqis-verbs", "jumla-mutarida"], "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، لَفْظُهُ خَبَرٌ وَمَعْنَاهُ الدُّعَاءُ — وَالْجُمْلَةُ دُعَائِيَّةٌ لَا مَحَلَّ لَهَا مِنَ الْإِعْرَابِ.",
    "«may (Allah) be pleased» — a past verb, a statement in form and a prayer in meaning; the clause has no seat.", "«razı olsun» — mâzî, lafzı haber anlamı duâ; cümlenin mahalli yoktur."), ALLAH("raf", "fail"), P5(p=".")]),
 SEN(7, "And people entered Islam in groups, men and women, until the mention of Islam spread in Makka and it was spoken of.", "Erkeklerden ve kadınlardan insanlar bölük bölük İslâm'a girdiler; öyle ki İslâm'ın adı Mekke'de yayıldı ve ondan söz edilir oldu.",
 [VB("وَدَخَلَ", "dakhala", "entered|girdi", "past", pre="wa-i"),
  W("النَّاسُ", "nas", "fail", "raf", "people|insanlar"), H("فِي", "fi", "into|-e"), W("الْإِسْلَامِ", "islam", "maj", "jarr", "Islam|İslâm", by="فِي", hang="v:دَخَلَ|entered|dehale"),
  W("أَرْسَالًا", "arsal", "hal", "nasb", "in groups, group after group|bölük bölük", "«النَّاسُ»|«people»|«en-nâs» kelimesinden", g=("jam-taksir",)),
  O("مِنَ", "min", "prep", "huruf-jarr", "حَرْفُ جَرٍّ لِلْبَيَانِ، وَحُرِّكَ بِالْفَتْحِ لِالْتِقَاءِ السَّاكِنَيْنِ|A jarr letter that makes plain, voweled with fatḥa before the article: «of»|Beyân için cer harfi; iki sâkin buluştuğu için fetha ile harekelendi: «-den»"),
  W("الرِّجَالِ", "rijal", "maj", "jarr", "men|erkekler", by="مِنْ", hang="x:بِمَحْذُوفٍ حَالٍ مِنْ «النَّاسُ»|an omitted ḥāl of «people»|«en-nâs» kelimesinden mahzûf hâle", g=("jam-taksir",)),
  W("وَالنِّسَاءِ", "nisa", "atf", "jarr", "women|kadınlar", "الرِّجَالِ|men|er-ricâl", pre="wa", p="،"),
  O("حَتَّى", "hatta", "part", "huruf-jarr", "حَرْفُ غَايَةٍ وَجَرٍّ مَبْنِيٌّ عَلَى السُّكُونِ، بَعْدَهُ «أَنْ» مُقَدَّرَةٌ، وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ جَرٍّ مُتَعَلِّقٌ بِـ«دَخَلَ»|«Until», a jarr letter of the end reached; an «an» is understood after it, and the phrase hangs on «entered»|«Hattâ» gâye bildiren cer harfi; ardında mukadder «en» vardır, te'vîl edilen masdar «dehale» fiiline müteallik"),
  VB("فَشَا", "fasha", "spread|yayıldı", "past-e", g=("naqis-verbs",)), W("ذِكْرُ", "dhikr", "fail", "raf", "the mention of|anılması", mudaf=True), W("الْإِسْلَامِ", "islam", "mi", "jarr", "Islam|İslâm"),
  PR("بِمَكَّةَ", "bi", "makka", "Makka|Mekke", "v:فَشَا|spread|feşâ", case="jarr-fd", spos="propn", note="وَالْبَاءُ بِمَعْنَى «فِي»|the ba in the sense of «in»|bâ «fî» anlamındadır", p="،"),
  VB("وَتُحُدِّثَ", "tahaddatha", "was spoken (of)|söz edildi", "pass", "", pre="wa", g=("form-v-verbs", "naib-al-fail")),
  T("بِهِ", "bi", "prep", ["huruf-jarr", "al-bariz-al-muttasil", "naib-al-fail"], "حَرْفُ جَرٍّ، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ جَرٍّ، يَعُودُ عَلَى الْإِسْلَامِ — وَالْجَارُّ وَالْمَجْرُورُ فِي مَحَلِّ رَفْعٍ نَائِبُ فَاعِلِ «تُحُدِّثَ».",
    "A jarr letter with its pronoun (Islam) — the phrase stands for the doer of «was spoken», in the seat of raf': «of it».", "Cer harfi; zamir (İslâm) mahallen mecrûr — câr-mecrûr «tuhuddise» fiilinin nâib-i fâili, mahallen merfû: «ondan».", enc="هِ", p=".")]),
]
_A = ("(may Allah be pleased with him)", "(radıyallâhu anh)")
def _co(lemma, en, tr, level=2): return NP(lemma, en + " " + _A[0], tr + " " + _A[1], level=level)
NEW = {
 "sudud": NN("سُؤْدُد", "س و د", "mastery, honour, being looked up to", "itibar, efendilik, sözü geçerlik", level=5),
 "arsal": NN("أَرْسَال", "ر س ل", "groups, one after another (the plural of رَسَل)", "bölük bölük, birbiri ardınca gelen topluluklar («resel»in çoğulu)", level=5),
 "uthman-ibn-affan": _co("عُثْمَان", "ʿUthmān ibn ʿAffān, the Companion, the third Caliph", "Osman b. Affân, sahâbî, üçüncü halife", 1), "affan-name": NP("عَفَّان", "ʿAffān, the father of ʿUthmān", "Affân, Hz. Osman'ın babası", level=4),
 "zubayr-ibn-awwam": _co("الزُّبَيْر", "al-Zubayr ibn al-ʿAwwām, the Companion", "Zübeyr b. Avvâm, sahâbî"), "awwam-name": NP("الْعَوَّام", "al-ʿAwwām, the father of al-Zubayr", "Avvâm, Hz. Zübeyr'in babası", level=4),
 "abd-rahman-ibn-awf": _co("عَبْد", "ʿAbd al-Raḥmān ibn ʿAwf, the Companion (ʿAbd = servant of)", "Abdurrahman b. Avf, sahâbî (abd = kul)"), "awf-name": NP("عَوْف", "ʿAwf, the father of ʿAbd al-Raḥmān", "Avf, Hz. Abdurrahman'ın babası", level=4),
 "sad-ibn-abi-waqqas": _co("سَعْد", "Saʿd ibn Abī Waqqāṣ, the Companion", "Sa'd b. Ebî Vakkâs, sahâbî"), "waqqas-name": NP("وَقَّاص", "Waqqāṣ — in «Abū Waqqāṣ», the kunya of the father of Saʿd", "Vakkâs — «Ebû Vakkâs» künyesinde: Hz. Sa'd'ın babası", level=4),
 "talha-ibn-ubayd-allah": _co("طَلْحَة", "Ṭalḥa ibn ʿUbayd Allāh, the Companion", "Talha b. Ubeydullah, sahâbî"), "ubayd-allah-name": NP("عُبَيْد", "ʿUbayd — in «ʿUbayd Allāh», the father of Ṭalḥa", "Ubeyd — «Ubeydullah» adında: Hz. Talha'nın babası", level=4),
 "ubayda-ibn-jarrah": _co("عُبَيْدَة", "ʿUbayda — in «Abū ʿUbayda» ibn al-Jarrāḥ, the Companion", "Ubeyde — «Ebû Ubeyde» b. Cerrâh, sahâbî"), "jarrah-name": NP("الْجَرَّاح", "al-Jarrāḥ, the forefather by whom Abū ʿUbayda is known", "Cerrâh, Hz. Ebû Ubeyde'nin nisbet edildiği dedesi", level=4),
 "arqam-ibn-abi-arqam": _co("الْأَرْقَم", "al-Arqam ibn Abī al-Arqam, the Companion", "Erkam b. Ebi'l-Erkam, sahâbî", 3), "arqam-father": NP("الْأَرْقَم", "al-Arqam — in «Abū al-Arqam», the kunya of the father of al-Arqam", "Erkam — «Ebü'l-Erkam» künyesinde: Hz. Erkam'ın babası", level=4),
 "uthman-ibn-mazun": _co("عُثْمَان", "ʿUthmān ibn Maẓʿūn, the Companion", "Osman b. Maz'ûn, sahâbî", 3), "mazun-name": NP("مَظْعُون", "Maẓʿūn, the father of ʿUthmān", "Maz'ûn, Hz. Osman b. Maz'ûn'un babası", level=4),
 "ubayda-ibn-harith": _co("عُبَيْدَة", "ʿUbayda ibn al-Ḥārith, the Companion", "Ubeyde b. Hâris, sahâbî", 3), "harith-ibn-muttalib": NP("الْحَارِث", "al-Ḥārith ibn al-Muṭṭalib, the father of ʿUbayda", "Hâris b. Muttalib, Hz. Ubeyde'nin babası", level=4),
 "muttalib-ibn-manaf": NP("الْمُطَّلِب", "al-Muṭṭalib ibn ʿAbd Manāf, the brother of Hāshim (another than ʿAbd al-Muṭṭalib, the Prophet's grandfather)", "Muttalib b. Abdümenâf, Hâşim'in kardeşi (Peygamber'in dedesi Abdülmuttalib başkadır)", level=4),
 "abd-manaf-abd": NP("عَبْد", "ʿAbd — in the name «ʿAbd Manāf», the father of Hāshim and al-Muṭṭalib", "Abd — «Abdümenâf» adında: Hâşim ile Muttalib'in babası", level=4),
 "said-ibn-zayd": _co("سَعِيد", "Saʿīd ibn Zayd, the Companion", "Saîd b. Zeyd, sahâbî"), "zayd-ibn-amr": NP("زَيْد", "Zayd ibn ʿAmr ibn Nufayl, the father of Saʿīd", "Zeyd b. Amr b. Nüfeyl, Hz. Saîd'in babası", level=4),
 "khabbab": _co("خَبَّاب", "Khabbāb ibn al-Aratt, the Companion", "Habbâb b. Eret, sahâbî", 3), "aratt-name": NP("الْأَرَتّ", "al-Aratt, the father of Khabbāb", "Eret, Hz. Habbâb'ın babası", level=4),
 "abd-allah-ibn-masud": _co("عَبْد", "ʿAbd Allāh ibn Masʿūd, the Companion (ʿAbd = servant of)", "Abdullah b. Mes'ûd, sahâbî (abd = kul)"), "masud-father": NP("مَسْعُود", "Masʿūd, the father of ʿAbd Allāh", "Mes'ûd, Hz. Abdullah'ın babası", level=4),
 "ammar-ibn-yasir": _co("عَمَّار", "ʿAmmār ibn Yāsir, the Companion", "Ammâr b. Yâsir, sahâbî"), "yasir-name": _co("يَاسِر", "Yāsir, the father of ʿAmmār, the Companion", "Yâsir, Hz. Ammâr'ın babası, sahâbî", 3),
 "suhayb-rumi": _co("صُهَيْب", "Ṣuhayb al-Rūmī, the Companion", "Suheyb er-Rûmî, sahâbî"),
}
V = {"tala-follow": cells("tala-follow", (), masdar="تُلُوّ")}
GLOSS_HERE = {}
