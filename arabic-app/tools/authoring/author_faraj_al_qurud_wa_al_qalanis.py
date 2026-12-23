"""Author content/samples/faraj-al-qurud-wa-al-qalanis — the cap-seller of Yemen and the monkeys that put on his caps (night 380).

RECEIVED TEXT, VERBATIM: al-Tanūkhī, Nishwār al-muḥāḍara 2:347 (Shamela 10275, p. 774): research/sources/faraj-al-qurud-wa-al-qalanis-src.txt.
Run: python3 tools/authoring/author_faraj_al_qurud_wa_al_qalanis.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from faraj380_common import *

SLUG = "faraj-al-qurud-wa-al-qalanis"
TELLER = ("الْمُخْبِرِ", "the teller", "anlatan"); MAN = ("صَاحِبِ الْقَلَانِسِ", "the owner of the caps", "başlıkların sahibi"); CAPS = ("الْقَلَانِسِ", "the caps", "başlıklar"); CAP = ("الْقَلَنْسُوَةِ", "the cap", "başlık")
APES = ("الْقُرُودِ", "the monkeys", "maymunlar"); BIG = ("الْقِرْدِ الْكَبِيرِ", "the big monkey", "büyük maymun"); FOLK = ("أَهْلِ الْقَافِلَةِ", "the people of the caravan", "kafile halkı"); CAGE = ("الْقَفَصِ", "the crate", "sepet"); ME = ("الْمُتَكَلِّمِ", "the speaker", "konuşan")
def wref(r): return ("، يَعُودُ عَلَى " + r[0], " (" + r[1] + ")", " (" + r[2] + ")")
def TABIU():
    """فَتَبِعُوهُ: the line names the verb with the alif its wāw takes when nothing is attached"""
    t = VERB("فَتَبِعُوهُ", "tabia-follow", "mw", enc="هُ", encref=BIG, note=("، وَوَاوُ الْجَمَاعَةِ تَعُودُ عَلَى الْقُرُودِ", "; the waw stands for the monkeys", "; cemaat vâvı maymunlara döner"), pre=("fa",))
    a = t["irab"]["ar"]; assert a.count("تَبِعُو فِعْلٌ") == 1, a
    t["irab"]["ar"] = a.replace("تَبِعُو فِعْلٌ", "تَبِعُوا فِعْلٌ"); return t
TITLES = [{"ar": "الْقُرُودُ وَالْقَلَانِسُ", "en": "The Monkeys and the Caps", "tr": "Maymunlar ve Başlıklar"}]
S1 = [
 SEN(1, "One of those who travelled in far lands told me — he is Abū Ghānim ʿAbd al-Malik ibn ʿAlī al-Saqaṭī of Basra —", "Uzak diyarlara yolculuk edenlerden biri — Basralı Ebû Gânim Abdülmelik b. Ali es-Sakatî — bana haber verdi:",
 [AKHBARANI(pre=("wa",)), NOUN("بَعْضُ", "bad", "fail", mudaf=True), MAN_M(("فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ", "in the seat of jarr, the second term of the iḍāfa", "mahallen mecrûr muzâfun ileyh"), g=["idafa-definiteness"]),
  VERB("سَافَرَ", "safara", "m", form="form-iii-verbs", hid="هُوَ", ref=("«مَنْ»", "«who»", "«men»"), cl=SILA_), PREPT("فِي", "fi", hg("سَافَرَ", "travelled", "«sâfera»ya")), NOUN("الْآفَاقِ", "ufuq", "majr", by="فِي", g=["jam-taksir"], p="،"),
  HUWA("وَهُوَ", pre=("wa-itir",), ref=TELLER), NOUN("أَبُو", "ab", "khabar", sign="5", mudaf=True, g=["five-nouns"]), NAME("غَانِمٍ", "ghanim-name", "mi"),
  NOUN("عَبْدُ", "abd", "badal", "raf", mudaf=True, of=("أَبُو غَانِمٍ", "Abū Ghānim", "Ebû Gânim")), NAME("الْمَلِكِ", "malik-abd-al-malik", "mi"), BN("raf", ("عَبْدُ الْمَلِكِ", "ʿAbd al-Malik", "Abdülmelik")), NAME("عَلِيٍّ", "ali", "mi"),
  NOUN("السَّقَطِيُّ", "saqati", "naat", "raf", of=("عَبْدُ الْمَلِكِ", "ʿAbd al-Malik", "Abdülmelik")), NOUN("الْبَصْرِيُّ", "basri", "naat", "raf", of=("عَبْدُ الْمَلِكِ", "ʿAbd al-Malik", "Abdülmelik"), p=":")]),
 SEN(2, "that he was on one of the roads of Yemen,", "Yemen yollarından birindeymiş;",
 [INNA_P("أَنَّهُ", "anna", enc="هُ", ref=TELLER, cl=(" — وَالْمَصْدَرُ الْمُؤَوَّلُ مِنْهَا وَمِمَّا بَعْدَهَا فِي مَوْضِعِ الْمَفْعُولِ الثَّانِي لِـ«أَخْبَرَ»", " — the maṣdar it makes with what follows stands as the second object of «told»", " — sonrasıyla yaptığı masdar «ahbera»nın ikinci mef'ûlü yerindedir")),
  KANA("كَانَ", "m", ism=("هُوَ", TELLER), cl=KH_ANNA), PREPT("فِي", "fi", KHM("خَبَرِ كَانَ", "predicate of كَانَ", "kâne'nin haberine")), NOUN("بَعْضِ", "bad", "majr", mudaf=True, by="فِي"),
  NOUN("طُرُقَاتِ", "tariq", "mi", mudaf=True, note=(" (جَمْعُ «طُرُقٍ»، وَهُوَ جَمْعُ «طَرِيقٍ»)", " (the plural of طُرُق, itself the plural of طَرِيق)", " (طُرُق'un çoğulu; o da طَرِيق'ın çoğuludur)")), NAME("الْيَمَنِ", "yaman", "mi", p="،")]),
 SEN(3, "and with them was a man who had a crate with caps in it.", "yanlarında bir adam varmış; adamın, içinde başlıklar bulunan bir sepeti varmış.",
 [MA_ZARF("وَمَعَهُمْ", "هُمْ", FOLK, pre=("wa-hal",)), NOUN("رَجُلٌ", "rajul", "mubtm", note=HAL_WAW), MA_ZARF("مَعَهُ", "هُ", ("الرَّجُلِ", "the man", "adam")), NOUN("قَفَصٌ", "qafas", "mubtm", note=SENT_NAAT("رَجُلٌ", "a man", "«racülün»ün")),
  PRON_J("فِيهِ", "fi", "هِ", KHM("خَبَرٍ مُقَدَّمٍ", "predicate placed first", "öne alınmış habere"), ref=CAGE), NOUN("قَلَانِسُ", "qalansuwa", "mubtm", dipt="muntaha", g=["mamnu-min-sarf", "jam-taksir"], note=SENT_NAAT("قَفَصٌ", "a crate", "«kafasun»un"), p=".")]),
 SEN(4, "Rain caught them and the caps got wet,", "Derken yağmura tutuldular, başlıklar ıslandı;",
 [VERB("فَأَصَابَتْهُمْ", "asaba", "mt", g=["hollow-verbs"], form="form-iv-verbs", enc="هُمْ", encref=FOLK, doer_after=True, pre=("fa",)), NOUN("سَمَاءٌ", "sama", "fail", note=("، وَالسَّمَاءُ هُنَا الْمَطَرُ", "; «sky» here means rain", "; «semâ» burada yağmur demektir"), p="،"),
  VERB("فَابْتَلَّتِ", "lb-ibtalla", "mt", g=["doubled-verbs"], form="form-viii-verbs", doer_after=True, note=MOVED_T, pre=("fa",)), NOUN("الْقَلَانِسُ", "qalansuwa", "fail", g=["jam-taksir"], p="،")]),
 SEN(5, "so when they halted the man took them out and spread them in the sun to dry.", "konakladıklarında adam onları çıkarıp kurusunlar diye güneşe serdi.",
 [VERB("فَأَخْرَجَهَا", "akhraja", "m", form="form-iv-verbs", enc="هَا", encref=CAPS, doer_after=True, pre=("fa",)), NOUN("الرَّجُلُ", "rajul", "fail", p="،"),
  VERB("فَشَرَّهَا", "sharra-dry", "m", g=["doubled-verbs"], enc="هَا", encref=CAPS, hid="هُوَ", ref=("الرَّجُلِ", "the man", "adam"), pre=("fa",)), PREPT("فِي", "fi", hg("شَرَّ", "spread to dry", "«şerra»ya")), NOUN("الشَّمْسِ", "shams", "majr", by="فِي", p="،"),
  PART("لَمَّا", "lamma", "ظَرْفُ زَمَانٍ بِمَعْنَى حِينَ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ، مُتَعَلِّقٌ بِجَوَابِهِ الْمَحْذُوفِ الَّذِي دَلَّ عَلَيْهِ مَا قَبْلَهُ.", "«When» — an adverb of time in the sense of «at the time that», built, in the seat of nasb; it hangs on its answer, left out because what stands before shows it.",
       "«-ınca» — «hîn» anlamında zaman zarfı, mebnî, mahallen mansûb; öncesinin gösterdiği mahzûf cevabına müteallik.", ["maful-fih"]),
  VERB("نَزَلُوا", "nazala", "mw", note=wref(FOLK), cl=LAMMA_SHART, p=".")]),
 SEN(6, "And there was a great troop of monkeys: they had surrounded the caravan,", "Bir de baktılar ki büyük bir maymun sürüsü kafileyi kuşatmış;",
 [PART("وَإِذَا", "idha", "إِذَا لِلْمُفَاجَأَةِ حَرْفٌ مَبْنِيٌّ عَلَى السُّكُونِ لَا مَحَلَّ لَهُ (وَهُوَ ظَرْفٌ عِنْدَ قَوْمٍ) — وَلَا تَلِيهَا إِلَّا الْجُمْلَةُ الِاسْمِيَّةُ.".replace("إِذَا لِلْمُفَاجَأَةِ", "لِلْمُفَاجَأَةِ", 1), "إِذَا of surprise («and there…»), a particle with no seat (an adverb for some); only a nominal sentence follows it.",
       "«izâ» mufâcee (ansızınlık) içindir, mahalli olmayan harf (bazılarına göre zarf); ardından yalnız isim cümlesi gelir.", ["al-kinayat-wal-zuruf-al-mabniyya"], pre=("wa",)),
  tok("بِقِطْعَةٍ", "bi", "prep", ["huruf-jarr", "mubtada-khabar", "huruf-al-ziyada-fil-kafiya"], "الْبَاءُ حَرْفُ جَرٍّ زَائِدٌ، وَقِطْعَةٍ مُبْتَدَأٌ مَجْرُورٌ لَفْظًا مَرْفُوعٌ مَحَلًّا.", "The ba is an added jarr letter; «a troop» is the mubtadaʾ, jarr in its form and raf' in its seat.", "Bâ zâid cer harfi; «kıt'atin» mübtedâ, lafzen mecrûr, mahallen merfû.", segments=[seg("بِ", "bi", "prep"), seg("قِطْعَةٍ", "qita", "noun")]),
  NOUN("عَظِيمَةٍ", "azim", "naat", "jarr", of=("قِطْعَةٍ", "a troop", "sürü"), note=(" عَلَى اللَّفْظِ", ", following the form of its noun", ", lafza tâbi")), PREPT("مِنَ", "min", KHM("نَعْتٍ ثَانٍ لِـ«قِطْعَةٍ»", "second adjective of «a troop»", "«kıt'atin»in ikinci na'tına")), NOUN("الْقُرُودِ", "qird", "majr", by="مِنْ", g=["jam-taksir"], p="،"),
  QAD(), VERB("أَحَاطُوا", "ahata", "mw", g=["hollow-verbs"], form="form-iv-verbs", note=wref(APES), cl=KH_MUB_CL), NOUN("بِالْقَافِلَةِ", "qafila", "majr", pre=("bi",), note=HG(hg("أَحَاطُوا", "surrounded", "«ehâtû»ya")), p="،")]),
 SEN(7, "and when they saw the caps", "başlıkları görünce —",
 [LAMMA(), VERB("رَأَوُا", "raa", "mwa", g=["naqis-verbs", "mahmuz-verbs"], note=ADD(wref(APES), ("، وَحُرِّكَتِ الْوَاوُ بِالضَّمِّ لِالْتِقَاءِ السَّاكِنَيْنِ", "; the waw takes a ḍamma because two sukūns meet", "; iki sâkin karşılaştığı için vâv dammelendi")), cl=LAMMA_SHART), NOUN("الْقَلَانِسَ", "qalansuwa", "maful", g=["jam-taksir"], p="،")]),
 SEN(8, "— they lay outside the caravan, close to us —", "başlıklar kafilenin dışında, bize yakın bir yerdeydi —",
 [KANA("وَكَانَتْ", "mt", ism=("هِيَ", CAPS), pre=("wa-itir",), cl=(" — وَالْجُمْلَةُ مُعْتَرِضَةٌ بَيْنَ لَمَّا وَجَوَابِهَا لَا مَحَلَّ لَهَا", "; the sentence is set between لَمَّا and its answer and has no seat", "; cümle lemmâ ile cevabı arasında mu'terizadır, mahalli yoktur"), g=["jumla-mutarida"]),
  NOUN("خَارِجَةً", "kharij", "khk", g=["ism-fail"]), PREPT("عَنِ", "an", hg("خَارِجَةً", "outside", "«hâriceten»e")), NOUN("الْقَافِلَةِ", "qafila", "majr", by="عَنْ"), NOUN("بِالْقُرْبِ", "qurb", "majr", pre=("bi",), note=HG(KHM("خَبَرٍ ثَانٍ لِكَانَ", "second predicate of كَانَ", "kâne'nin ikinci haberine"))),
  tok("مِنَّا", "min", "prep", ["huruf-jarr", "al-bariz-al-muttasil"], "مِنْ حَرْفُ جَرٍّ أُدْغِمَتْ نُونُهُ فِي نُونِ «نَا»، وَنَا ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ، يَعُودُ عَلَى أَهْلِ الْقَافِلَةِ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«الْقُرْبِ».",
      "مِنْ, a jarr letter, its nūn merged into that of نَا, an attached pronoun in the seat of jarr (the people of the caravan); the phrase hangs on «close».", "«Min» cer harfi, nûnu «nâ»nın nûnuna idgâm edilmiş; «nâ» bitişik zamir, mahallen mecrûr (kafile halkı); câr-mecrûr «kurb»a müteallik.", punct="،", segments=[seg("مِ", "min", "prep"), seg("نَّا", "pron-1p", "pron")])]),
 SEN(9, "they stopped and looked at them.", "durup onlara bakmaya koyuldular.",
 [VERB("وَقَفُوا", "waqafa", "mw", g=["mithal-verbs"], note=wref(APES), cl=JAWAB_LAMMA), VERB("يَنْظُرُونَ", "nazara", "u5", g=["afal-khamsa"], note=wref(APES), cl=HALCL), PRON_J("إِلَيْهَا", "ila", "هَا", hg("يَنْظُرُونَ", "looked", "«yenzurûne»ye"), ref=CAPS, p=".")]),
 SEN(10, "Then a big monkey came at their head and put one on his own head,", "Sonra önlerinde yürüyen büyük bir maymun geldi ve başına bir tane geçirdi;",
 [VERB("فَجَاءَ", "jaa", "m", g=["hollow-verbs", "mahmuz-verbs"], doer_after=True, pre=("fa",)), NOUN("قِرْدٌ", "qird", "fail"), NOUN("كَبِيرٌ", "kabir", "naat", "raf", of=("قِرْدٌ", "a monkey", "maymun")), VERB("يَقْدُمُهُمْ", "qadama-lead", "u", enc="هُمْ", encref=APES, hid="هُوَ", ref=("الْقِرْدِ", "the monkey", "maymun"), cl=NAAT_RAF, p="،"),
  VERB("فَلَبِسَ", "labisa", "m", hid="هُوَ", ref=("الْقِرْدِ", "the monkey", "maymun"), pre=("fa",)), PREPT("فِي", "fi", hg("لَبِسَ", "put on", "«lebise»ye")), NOUN("رَأْسِهِ", "ras", "majr", enc="هِ", ref=("الْقِرْدِ", "the monkey", "maymun"), by="فِي"),
  NOUN("وَاحِدَةً", "wahid", "maful", note=(" (أَيْ: قَلَنْسُوَةً وَاحِدَةً)", " (that is, one cap)", " (yani bir başlık)"), p="،")]),
 SEN(11, "and each of them took one and put it on, until the caps were all gone.", "her biri birer tane alıp giydi, sonunda başlıklar tükendi.",
 [VERB("وَأَخَذَ", "akhadha", "m", g=["mahmuz-verbs"], doer_after=True, pre=("wa",)), NOUN("كُلُّ", "kull", "fail", mudaf=True), NOUN("وَاحِدٍ", "wahid", "mi"), PRON_J("مِنْهُمْ", "min", "هُمْ", KHM("نَعْتٍ لِـ«وَاحِدٍ»", "adjective of «one»", "«vâhidin»in na'tına"), ref=APES), NOUN("وَاحِدَةً", "wahid", "maful"),
  VERB("فَلَبِسَهَا", "labisa", "m", enc="هَا", encref=CAP, hid="هُوَ", ref=("«كُلُّ وَاحِدٍ»", "«each one»", "«her biri»"), pre=("fa",)), PREPT("إِلَى", "ila", hg("أَخَذَ", "took", "«ehaze»ye")),
  PART("أَنْ", "an-masdariyya", "حَرْفٌ مَصْدَرِيٌّ مَبْنِيٌّ عَلَى السُّكُونِ، دَخَلَ عَلَى الْمَاضِي فَلَمْ يَعْمَلْ فِي لَفْظِهِ — وَالْمَصْدَرُ الْمُؤَوَّلُ مِنْهُ وَمِنَ الْفِعْلِ بَعْدَهُ فِي مَحَلِّ جَرٍّ بِـ«إِلَى».", "أَنْ, a particle that makes a maṣdar of the verb; before a past verb it leaves its form as it is — the maṣdar is in the seat of jarr after «إِلَى».",
       "«En» masdar harfi; mâzînin başında lafzına amel etmez — sonrasındaki fiille yaptığı masdar «ilâ» ile mahallen mecrûrdur.", ["an-masdariyya"]),
  VERB("فَنِيَتِ", "faniya", "mt", g=["naqis-verbs"], doer_after=True, note=MOVED_T), NOUN("الْقَلَانِسُ", "qalansuwa", "fail", g=["jam-taksir"], p=".")]),
 SEN(12, "I watched their owner slapping his face and saying:", "Başlıkların sahibine dikkatle baktım; yüzüne vuruyor ve şöyle diyordu:",
 [VERB("فَتَأَمَّلْتُ", "taammala", "mtu", g=["mahmuz-verbs"], form="form-v-verbs", pre=("fa",)), NOUN("صَاحِبَهَا", "sahib", "maful", enc="هَا", ref=CAPS), VERB("يَلْطِمُ", "latama", "u", hid="هُوَ", ref=MAN, note=("، وَالْمَفْعُولُ بِهِ مَحْذُوفٌ: وَجْهَهُ", "; its object is left out: «his face»", "; mef'ûlü mahzûf: «yüzünü»"), cl=HALCL),
  VERB("وَيَقُولُ", "qala", "u", g=["hollow-verbs"], hid="هُوَ", ref=MAN, cl=ADD(ATF_CL, ("، وَمَا بَعْدَهَا فِي مَحَلِّ نَصْبٍ مَقُولُ الْقَوْلِ", ", and what follows is what is said, in the seat of nasb", "; sonrası mekūlü'l-kavl, mahallen mansûb")), pre=("wa",), p=":")]),
 SEN(13, "«If these go off with the caps on their heads, I am left a poor man,", "«Bunlar, başlıklar başlarındayken giderlerse yoksul kaldım demektir;",
 [PART("إِنْ", "in-shartiyya", "حَرْفُ شَرْطٍ جَازِمٌ مَبْنِيٌّ عَلَى السُّكُونِ.", "إِنْ «if», a conditional particle that puts its verbs in jazm.", "«İn» cezmeden şart harfi, sükûn üzere mebnî.", ["in-shartiyya"]),
  VERB("مَضَوْا", "mada", "mwa", g=["naqis-verbs"], note=wref(APES), cl=SHART_JAZM),
  PART("هَؤُلَاءِ", "haulai", "اسْمُ إِشَارَةٍ مَبْنِيٌّ عَلَى الْكَسْرِ فِي مَحَلِّ رَفْعٍ بَدَلٌ مِنْ وَاوِ الْجَمَاعَةِ (أَوْ هُوَ الْفَاعِلُ وَالْوَاوُ حَرْفٌ دَالٌّ عَلَى الْجَمْعِ، عَلَى لُغَةِ «أَكَلُونِي الْبَرَاغِيثُ»).", "A demonstrative, built, in the seat of raf' as a substitute (badal) for the waw — or it is itself the doer and the waw only a sign of the plural, as some Arabs speak.",
       "İşaret ismi, kesre üzere mebnî, vâvdan bedel olarak mahallen merfû — yahut fâil kendisidir, vâv ise bazı Arapların lehçesine göre yalnız çoğul alâmetidir.", ["asma-al-ishara-wa-sighuha", "badal"], pos="pron", p="،"),
  PART("وَهِيَ", "hiya", "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ، يَعُودُ عَلَى الْقَلَانِسِ — وَجُمْلَةُ الْمُبْتَدَأِ وَالْخَبَرِ فِي مَحَلِّ نَصْبٍ حَالٌ.", "A detached pronoun, built, in the seat of raf' as the mubtadaʾ (the caps); the sentence it opens is a ḥāl, in the seat of nasb.",
       "Munfasıl zamir, mebnî, mübtedâ olarak mahallen merfû (başlıklar); açtığı isim cümlesi hâl olarak mahallen mansûb.", ["mubtada-khabar", "al-mabni-wal-mudmar", "al-hal-jumla-wa-rabituha"], pre=("wa-hal",), pos="pron"),
  PREPT("عَلَى", "ala", KHM("خَبَرِ «هِيَ»", "predicate of «they»", "«hiye»nin haberine")), NOUN("رُؤُوسِهِمْ", "ras", "majr", enc="هِمْ", ref=APES, by="عَلَى", g=["jam-taksir"], p="،"), VERB("افْتَقَرْتُ", "iftaqara", "mtus", form="form-viii-verbs", p="،")]),
 SEN(14, "for I own nothing but these caps.»", "çünkü bu başlıklardan başka bir şeyim yok.»",
 [INNA_P("فَإِنِّي", "inna", enc="ي", ref=MAN, pre=("fa-tal",)), LA_NAFIYA(), VERB("أَمْلِكُ", "malaka", "u", hid="أَنَا", ref=MAN, cl=KH_INNA_CL), NOUN("غَيْرَ", "ghayr", "maful", mudaf=True),
  ISHARA_T("هَذِهِ", "hadhihi", "فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ", "in the seat of jarr, the second term of the iḍāfa", "mahallen mecrûr, muzâfun ileyh", built="الْكَسْرِ", g=["idafa-definiteness"]), BADAL_I("الْقَلَانِسِ", "qalansuwa", "jarr", p=".")]),
 SEN(15, "The people of the caravan said: «Sit down and be quiet,", "Kafile halkı dedi ki: «Otur ve sus,",
 [QALA_AFTER(pre=("fa",)), NOUN("أَهْلُ", "ahl", "fail", mudaf=True), NOUN("الْقَافِلَةِ", "qafila", "mi", p=":"), VERB("اجْلِسْ", "jalasa", "amr", g=["imperative-amr"], cl=MAQUL, p="،"), VERB("وَاسْكُتْ", "sakata", "amr", g=["imperative-amr"], cl=ATF_CL, pre=("wa",), p="،")]),
 SEN(16, "and do not stir them up.» So he sat down.", "onları ürkütme.» O da oturdu.",
 [PART("وَلَا", "la-nahiya", "لَا حَرْفُ نَهْيٍ وَجَزْمٍ مَبْنِيٌّ عَلَى السُّكُونِ.".replace("لَا ", "", 1), "لَا forbids, and puts the verb in jazm.", "«Lâ» nehiy ve cezm harfi, sükûn üzere mebnî.", ["la-nahiya"], pre=("wa",)),
  VERB("تَهِجْهُمْ", "haja-surge", "unh", g=["hollow-verbs"], enc="هُمْ", encref=APES, hid="أَنْتَ", ref=MAN, note=("، وَحُذِفَتِ الْيَاءُ لِالْتِقَاءِ السَّاكِنَيْنِ", "; its yāʾ drops because two sukūns meet", "; iki sâkin karşılaştığı için yâ düştü"), p="،"), VERB("فَجَلَسَ", "jalasa", "m", hid="هُوَ", ref=MAN, pre=("fa",), p=".")]),
 SEN(17, "When some time had passed,", "Bir süre geçince",
 [LAMMA(), VERB("كَانَ", "kana", "m", g=["hollow-verbs", "al-fil-al-tamm-wal-naqis"], hid="هُوَ", ref=("مَا يُفْهَمُ مِنَ السِّيَاقِ: الْأَمْرُ", "«the matter», understood from the context", "sözün gelişinden anlaşılan «iş»"), note=(" — وَ«كَانَ» هُنَا تَامَّةٌ بِمَعْنَى «حَدَثَ»", "; كَانَ is a full verb here: «happened»", "; «kâne» burada tâmdır: «oldu»"), cl=LAMMA_SHART),
  NOUN("بَعْدَ", "bada", "zarf", mudaf=True, note=("، مُتَعَلِّقٌ بِـ«كَانَ»", "; it hangs on «happened»", "; «kâne»ye müteallik")), NOUN("سَاعَةٍ", "saa-hour", "mi", p="،")]),
 SEN(18, "the big monkey took the cap off his head and put it down,", "büyük maymun başlığı başından çıkarıp yere koydu;",
 [VERB("وَضَعَ", "wadaa", "m", g=["mithal-verbs"], doer_after=True, cl=JAWAB_LAMMA), NOUN("الْقِرْدُ", "qird", "fail"), NOUN("الْكَبِيرُ", "kabir", "naat", "raf", of=("الْقِرْدُ", "the monkey", "maymun")), NOUN("الْقَلَنْسُوَةَ", "qalansuwa", "maful"), PREPT("مِنْ", "min", hg("وَضَعَ", "put down", "«vada'a»ya")), NOUN("رَأْسِهِ", "ras", "majr", enc="هِ", ref=BIG, by="مِنْ", p="،")]),
 SEN(19, "and they all put the caps down.", "hepsi de başlıkları bıraktı.",
 [VERB("فَوَضَعُوا", "wadaa", "mw", g=["mithal-verbs"], note=wref(APES), pre=("fa",)), NOUN("كُلُّهُمُ", "kull", "tawkid", "raf", enc="هُمُ", ref=APES, of=("وَاوِ الْجَمَاعَةِ", "the waw of the group", "cemaat vâvı")), NOUN("الْقَلَانِسَ", "qalansuwa", "maful", g=["jam-taksir"], p="،")]),
 SEN(20, "He went away, and they followed him as he went.", "Büyük maymun çekip gitti, ötekiler de peşinden gittiler.",
 [VERB("وَانْصَرَفَ", "insarafa", "m", form="form-vii-verbs", hid="هُوَ", ref=BIG, pre=("wa",), p="،"), TABIU(), PREPT("فِي", "fi", hg("تَبِعُوا", "followed", "«tebiû»ya")), NOUN("الِانْصِرَافِ", "insiraf", "majr", by="فِي", p=".")]),
 SEN(21, "And the man got up, went to his caps and gathered them.", "Adam da kalkıp başlıklarının yanına vardı ve onları topladı.",
 [VERB("وَقَامَ", "qama", "m", g=["hollow-verbs"], doer_after=True, pre=("wa",)), NOUN("الرَّجُلُ", "rajul", "fail"), PREPT("إِلَى", "ila", hg("قَامَ", "got up", "«kāme»ye")), NOUN("قَلَانِسِهِ", "qalansuwa", "majr", enc="هِ", ref=("الرَّجُلِ", "the man", "adam"), by="إِلَى", g=["jam-taksir"], note=(" — وَجُرَّ بِالْكَسْرَةِ لِأَنَّهُ أُضِيفَ", " — it takes the kasra because it is annexed", " — muzâf olduğu için kesre almıştır")),
  VERB("فَجَمَعَهَا", "jamaa-gather", "m", enc="هَا", encref=CAPS, hid="هُوَ", ref=("الرَّجُلِ", "the man", "adam"), pre=("fa",), p=".")]),
]
NEW = {
 "ghanim-name": NP("غَانِم", "Ghānim (in Abū Ghānim ʿAbd al-Malik ibn ʿAlī al-Saqaṭī, the teller)", "Gânim (anlatan Ebû Gânim Abdülmelik b. Ali es-Sakatî'nin künyesinde)"),
 "saqati": NN("سَقَطِيّ", "س ق ط", "al-Saqaṭī (nisba: a seller of small wares)", "Sakatî (nisbe: ufak tefek eşya satan)", level=3),
 "qafas": NN("قَفَص", "ق ف ص", "crate, basket; cage (pl. أَقْفَاص)", "sepet, sandık; kafes (ç. أَقْفَاص)", level=3),
 "sharra-dry": NV("شَرَّ", "ش ر ر", "I", "to spread out in the sun to dry (شَرَّ الثَّوْبَ يَشُرُّهُ)", "kurusun diye güneşe sermek (شَرَّ الثَّوْبَ يَشُرُّهُ)", level=5),
 "qadama-lead": NV("قَدَمَ", "ق د م", "I", "to go before, to lead (قَدَمَهُمْ يَقْدُمُهُمْ)", "önlerinden gitmek, başlarını çekmek (قَدَمَهُمْ يَقْدُمُهُمْ)", level=4),
}
V_NEW = {
 "qadama-lead": SG.sound1("nasara", "قَدَم", "قْدُم", "اُقْدُم", "قَدْم", "قَادِم", None, None, None, "قَدَمَ الْقَوْمَ: سَبَقَهُمْ فَصَارَ قُدَّامَهُمْ."),
 "sharra-dry": LIKE("adda-count", [("عَ", "شَ"), ("عُ", "شُ"), ("عْ", "شْ"), ("عِ", "شِ"), ("د", "ر")], masdar="شَرّ", ismFail="شَارّ", ismMaful="مَشْرُور", majhulMazi="شُرَّ", majhulMudari="يُشَرُّ", note="شَرَّ الثَّوْبَ: وَضَعَهُ فِي الشَّمْسِ لِيَجِفَّ."),
}
GLOSS_HERE = {"malik-abd-al-malik": ("al-Malik «the King» (a name of God) — in the name ʿAbd al-Malik", "el-Melik (Allah'ın ismi) — Abdülmelik adında"), "kana": ("to be; to happen", "olmak"), "qama": ("to stand up", "kalkmak"), "saa-hour": ("an hour; a while", "saat; bir süre"), "asaba": ("to strike, to befall (Form IV, hollow)", "isabet etmek, başına gelmek (IV. bâb, ecvef)"), "ufuq": ("horizon; (pl. آفَاق) far lands", "ufuk; (ç. آفَاق) uzak diyarlar"), "labisa": ("to wear, to put on", "giymek"), "nazala": ("to come down; to halt, to make camp", "inmek; konaklamak"), "mada": ("to go away, to pass on", "geçip gitmek"), "sahib": ("companion; owner", "arkadaş; sahip"), "faniya": ("to run out, to come to an end", "tükenmek, bitmek"), "akhraja": ("to take out", "çıkarmak"), "ahata": ("to surround (Form IV, hollow; with bi)", "kuşatmak (IV. bâb, ecvef; bâ ile)"), "taammala": ("to look at closely, to ponder", "dikkatle bakmak, düşünmek"), "rajul": ("man", "adam"), "wadaa": ("to put, to set down", "koymak"), "ab": ("father (one of the five nouns); in names «Abū …»", "baba (esmâ-i hamseden); isimlerde «Ebû …»"), "sama": ("sky; (here) rain", "gök; (burada) yağmur"), "haja-surge": ("to stir up, to provoke (هَاجَهُ يَهِيجُهُ)", "kışkırtmak, ürkütmek (هَاجَهُ يَهِيجُهُ)"), "qita": ("a piece; (here) a troop, a band", "parça; (burada) sürü, bölük"),
              "insarafa": ("to go away, to leave (Form VII)", "çekip gitmek, ayrılmak (VII. bâb)"), "qalansuwa": ("a cap worn on the head (pl. قَلَانِسُ)", "başa giyilen başlık, kalensüve (ç. قَلَانِسُ)"), "idha": ("(here) and there! — of surprise", "(burada) ansızın, bir de bakmış ki")}
# the stored paradigms carry a note on another use of the verb (a noun that «declines»; eating some of a dish; the sea that surges): here the use of this tale
NOTES = {
 "insarafa": {"note": "انْصَرَفَ الرَّجُلُ: ذَهَبَ وَتَرَكَ الْمَكَانَ — مُطَاوِعُ صَرَفَ، مِنْ بَابِ الِانْفِعَالِ، لَازِمٌ، هَمْزَتُهُ هَمْزَةُ وَصْلٍ."},
 "asaba": {"note": "أَصَابَهُ الْمَطَرُ: نَزَلَ بِهِ — أَجْوَفُ مِنَ الْإِفْعَالِ: يُصِيبُ ← لَمْ يُصِبْ."},
 "haja-surge": {"note": "مُتَعَدٍّ هُنَا: هَاجَهُ يَهِيجُهُ: أَثَارَهُ؛ وَيَأْتِي لَازِمًا: هَاجَ الْبَحْرُ.", "masdar": "هَيْج / هَيَجَان", "ismMaful": "مَهِيج", "majhulMazi": "هِيجَ", "majhulMudari": "يُهَاجُ"},
}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 3, TITLES[0],
    {"ar": "كَيْفَ رَجَعَتِ الْقَلَانِسُ إِلَى صَاحِبِهَا", "en": "How the caps came back to their owner", "tr": "Başlıklar sahibine nasıl döndü"},
    "nishwar", ("الْجُزْءُ ٢، ص ٣٤٧ (صَفْحَةُ الشَّامِلَةِ ٧٧٤)", "vol. 2, p. 347 (Shamela p. 774)", "c. 2, s. 347 (Şâmile s. 774)"),
    ("مِنْ «وَأَخْبَرَنِي بَعْضُ مَنْ سَافَرَ» إِلَى «قَلَانِسِهِ فَجَمَعَهَا»", "one whole tale with its isnād, from «وأخبرني بعض من سافر» to «قلانسه فجمعها»", "isnadıyla birlikte «وأخبرني بعض من سافر»den «قلانسه فجمعها»ya kadar tam bir hikâye"),
    vow="part", left=("عُنْوَانُ الْمُحَقِّقِ قَبْلَهُ، وَأَرْقَامُ حَوَاشِيهِ", "the editor's heading before it and the numbers of his footnotes", "önündeki nâşir başlığı ve dipnot numaraları"),
    hoca=[("«إن مضوا هؤلاء» is kept as printed; هؤلاء is parsed as a badal of the wāw, with the dialect of «أكلوني البراغيث» named beside it", "«إن مضوا هؤلاء» basıldığı gibi bırakıldı; هؤلاء vâvdan bedel sayıldı, yanında «أكلوني البراغيث» lehçesi de anıldı"),
          ("«ومعهم … منّا»: the tale moves from «them» to «us», and speaks of the monkeys in the masculine plural of persons; kept as printed", "«ومعهم … منّا»: hikâye «onlar»dan «biz»e geçer ve maymunlar için akıllılara mahsus müzekker çoğul kullanır; basıldığı gibi bırakıldı"),
          ("«سماء» is understood as rain", "«سماء» yağmur anlamında alındı"),
          ("«فشرّها» is شَرَّ يَشُرُّ, to spread in the sun to dry", "«فشرّها», شَرَّ يَشُرُّ: güneşe serip kurutmak"),
          ("«يقدمهم» is read يَقْدُمُهُمْ, going before them, and «ولا تهجهم» وَلَا تَهِجْهُمْ, from هَاجَ يَهِيجُ", "«يقدمهم» يَقْدُمُهُمْ (önlerinden gider), «ولا تهجهم» ise هَاجَ يَهِيجُ'den وَلَا تَهِجْهُمْ okundu"),
          ("«فلما كان بعد ساعة»: كان is taken as a full verb with a hidden doer", "«فلما كان بعد ساعة»: كان, fâili gizli tâm fiil sayıldı"),
          ("«وكانت خارجة عن القافلة بالقرب منّا» is parsed as a sentence set in between; a ḥāl of the caps is also possible", "«وكانت خارجة عن القافلة بالقرب منّا» mu'terıza cümlesi sayıldı; başlıklardan hâl olması da mümkündür"),
          ("«يلطم», striking his own face in distress, is told of the man, not approved (it is blamed in the religion); whether a line should say so is left open", "«يلطم»: üzüntüden yüzüne vurmak adamdan haber verilir, tasvip edilmez (dinen kınanmıştır); bunun ayrıca belirtilip belirtilmeyeceği hocaya bırakıldı")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE, V_NEW=V_NEW, NOTES=NOTES)
