"""Author content/samples/ilm-ibn-abbas-ala-al-bab — the student asleep at a teacher's door (night of v380).

RECEIVED TEXT, VERBATIM: Ibn ʿAbd al-Barr, Jāmiʿ bayān al-ʿilm wa-faḍlih (Shamela 22367), no. 507, 1:365–366 (Shamela p. 412):
research/sources/ilm-ibn-abbas-ala-al-bab-src.txt.
Run: python3 tools/authoring/author_ilm_ibn_abbas_ala_al_bab.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from ilm380_common import *

SLUG = "ilm-ibn-abbas-ala-al-bab"
IA = ("ابْنِ عَبَّاسٍ", "Ibn ʿAbbās", "İbn Abbas"); YM = ("الشَّابِّ الْأَنْصَارِيِّ", "the young man of the Anṣār", "Ensârlı genç"); TWO = ("ابْنِ عَبَّاسٍ وَالْأَنْصَارِيِّ", "Ibn ʿAbbās and the young man", "İbn Abbas ile genç")
MAN = ("الرَّجُلِ", "the man", "adam"); COMP = ("الصَّحَابَةِ", "the companions", "sahâbîler"); HD = ("الْحَدِيثِ", "the ḥadīth", "hadis")
TITLES = [{"ar": "ابْنُ عَبَّاسٍ عَلَى الْبَابِ", "en": "Ibn ʿAbbās at the Door", "tr": "İbn Abbas Kapıda"}]
def ASHAB(full, role, case=None, p=None, **kw):
    """أَصْحَابُ رَسُولِ اللَّهِ صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ"""
    return [NOUN(full, "sahib", role, case, mudaf=True, g=["jam-taksir"], **kw), *RASUL("mi", p=p)]
def NADA(p=None, cl=None):
    return NOUN("ابْنَ", "ibn", "munada", mudaf=True)
HB = ("خَبَرِ", "", "")
S1 = [
 SEN(1, "When God's Messenger, God bless him and give him peace, died, I was a young man.", "Allah'ın Elçisi, Allah ona salât ve selâm etsin, vefat ettiğinde ben gençtim.",
 [LAMMA(pre=()), VERB("قُبِضَ", "qabada", "p", doer_after=True, cl=LAMMA_SHART), *RASUL("naib"),
  HUWA("وَأَنَا", pre=("wa-hal",), lex="ana", ref=IA, extra=HAL_WAW), NOUN("شَابٌّ", "shabb", "khabar", p="،")]),
 SEN(2, "I said to a young man of the Anṣār: «You there, come!", "Ensâr'dan bir gence dedim ki: «Ey falan, gel!",
 [VERB("قُلْتُ", "qala", "mtu", g=["hollow-verbs"], cl=ADD(JAWAB_LAMMA, QALA_W)), NOUN("لِشَابٍّ", "shabb", "majr", pre=("li",), note=HG(hg("قُلْتُ", "said", "«kultü»ye"))),
  PREPT("مِنَ", "min", KHM("نَعْتٍ لِـ«شَابٍّ»", "adjective of «a young man»", "«şâbbin»in na'tına")), NOUN("الْأَنْصَارِ", "ansar", "majr", by="مِنْ", p=":"),
  YA(), tok("فُلَانُ", "fulan", "noun", ["vocative-munada"], "مُنَادًى مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ نَصْبٍ — كِنَايَةٌ عَنِ اسْمِ الرَّجُلِ.", "Called, built on ḍamma, in the seat of nasb — «so-and-so» stands for the man's name.", "Münâdâ, damme üzere mebnî, mahallen mansûb — «falan», adamın adından kinaye.", punct="،"),
  tok("هَلُمَّ", "halumma", "noun", ["ism-fil"], "اسْمُ فِعْلِ أَمْرٍ بِمَعْنَى «أَقْبِلْ» مَبْنِيٌّ عَلَى الْفَتْحِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ وُجُوبًا تَقْدِيرُهُ: أَنْتَ — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ مَقُولُ الْقَوْلِ.",
      "A noun-verb of command, «come!», built on fatḥa; its doer is the hidden «you», necessarily; the clause is what is said, in the seat of nasb.", "«Gel!» anlamında emir ism-i fiili, fetha üzere mebnî; fâili vücûben gizli «ente»; cümle mekūlü'l-kavl olarak mahallen mansûb.", punct="،")]),
 SEN(3, "Let us ask the companions of God's Messenger, God bless him and give him peace,", "Allah'ın Elçisi'nin, Allah ona salât ve selâm etsin, ashabına soralım,",
 [LAM_AMR("فَلْنَسْأَلْ", "saala", "fa", TWO, g=["mahmuz-verbs"]), *ASHAB("أَصْحَابَ", "maful", p="،")]),
 SEN(4, "and learn from them, for they are many.»", "onlardan öğrenelim; çünkü onlar çoktur.»",
 [LAM_AMR("وَلْنَتَعَلَّمْ", "taallama", "wa", TWO, form="form-v-verbs"), PRON_J("مِنْهُمْ", "min", "هُمْ", hg("نَتَعَلَّمْ", "learn", "«neteallem»e"), COMP, p="؛"), INNA_P("فَإِنَّهُمْ", "inna", enc="هُمْ", ref=COMP, pre=("fa-tal",)), NOUN("كَثِيرٌ", "kathir", "khinna", p=".")]),
 SEN(5, "He said: «I wonder at you, Ibn ʿAbbās!", "Genç dedi ki: «Sana şaşarım, ey İbn Abbas!",
 [QALA_HID(YM), NOUN("الْعَجَبُ", "ajab", "mubt"), PRON_J("لَكَ", "li", "كَ", KHM(), IA), YA(), NOUN("ابْنَ", "ibn", "munada", mudaf=True), NAME("عَبَّاسٍ", "abbas-name", "mi", p="،")]),
 SEN(6, "Do you think that people will need you,", "İnsanların sana ihtiyaç duyacağını mı sanıyorsun,",
 [VERB("أَتَرَى", "raa", "ua", g=["al-istifham", "naqis-verbs", "mahmuz-verbs"], hid="أَنْتَ", ref=IA, note=("، وَ«تَرَى» هُنَا بِمَعْنَى «تَظُنُّ»", " — «see» here means «think»", " — «terâ» burada «sanıyorsun» demektir"), pre=("a",)),
  INNA_P("أَنَّ", "anna", cl=(" — وَالْمَصْدَرُ الْمُؤَوَّلُ مِنْهَا وَمِمَّا بَعْدَهَا سَدَّ مَسَدَّ مَفْعُولَيْ «تَرَى»", "; the maṣdar it makes stands in the place of the two objects of «think»", "; yaptığı masdar «terâ»nın iki mef'ûlünün yerini tutar")), NOUN("النَّاسَ", "nas", "isminna-anna"),
  VERB("يَحْتَاجُونَ", "ihtaja", "u5", form="form-viii-verbs", g=["hollow-verbs", "afal-khamsa"], cl=KH_ANNA), PRON_J("إِلَيْكَ", "ila", "كَ", hg("يَحْتَاجُونَ", "need", "«yahtâcûne»ye"), IA, p="،")]),
 SEN(7, "when there are on earth the companions of God's Messenger you see, God bless him and give him peace?»", "yeryüzünde, gördüğün gibi, Allah'ın Elçisi'nin, Allah ona salât ve selâm etsin, ashabı varken?»",
 [PREPT("وَفِي", "fi", KHM("خَبَرٍ مُقَدَّمٍ", "predicate, placed first", "öne alınmış habere"), pre=("wa-hal",)), NOUN("الْأَرْضِ", "ard", "majr", by="فِي"),
  PART("مَنْ", "man", "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ مُؤَخَّرٌ — وَالْجُمْلَةُ مِنَ الْمُبْتَدَإِ وَالْخَبَرِ فِي مَحَلِّ نَصْبٍ حَالٌ.", "«those whom», a relative, built on sukūn, in the seat of raf' as the mubtadaʾ, placed last; the whole sentence is a ḥāl, in the seat of nasb.", "«Men» ism-i mevsûl, sükûn üzere mebnî, sonraya bırakılmış mübtedâ, mahallen merfû; isim cümlesinin tamamı hâl olarak mahallen mansûb.", ["ism-mawsul", "mubtada-khabar", "al-hal-jumla-wa-rabituha"], pos="pron"),
  VERB("تَرَى", "raa", "ua", g=["naqis-verbs", "mahmuz-verbs"], hid="أَنْتَ", ref=IA, note=("، وَالْعَائِدُ مَحْذُوفٌ: تَرَاهُمْ", "; the pronoun that goes back to «those» is left out: «you see (them)»", "; âid zamiri mahzûftur: «(onları) gördüğün»"), cl=SILA_),
  PREPT("مِنْ", "min", KHM("حَالٍ مِنَ الْعَائِدِ", "ḥāl of the left-out «them»", "âidin hâline")), *ASHAB("أَصْحَابِ", "majr", by="مِنْ", p="؟")]),
 SEN(8, "He said: So I left that,", "İbn Abbas dedi ki: Bunu bıraktım,",
 [QALA_HID(IA), VERB("فَتَرَكْتُ", "taraka", "mtu", pre=("fa",)), ISHARA_T("ذَلِكَ", "dhalika", "فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ", "in the seat of nasb, the object", "mahallen mansûb mef'ûlün bih", built="الْفَتْحِ", p="،")]),
 SEN(9, "and set about asking, and seeking out the companions of God's Messenger, God bless him and give him peace.", "ve sormaya, Allah'ın Elçisi'nin, Allah ona salât ve selâm etsin, ashabını tek tek aramaya koyuldum.",
 [VERB("وَأَقْبَلْتُ", "aqbala", "mtu", form="form-iv-verbs", pre=("wa",)), PREPT("عَلَى", "ala", hg("أَقْبَلْتُ", "set about", "«akbeltü»ye")), NOUN("الْمَسْأَلَةِ", "masala", "majr", by="عَلَى"),
  NOUN("وَتَتَبُّعِ", "tatabbu", "atf", "jarr", mudaf=True, pre=("wa",), g=["masdar"], note=(" — مِنْ إِضَافَةِ الْمَصْدَرِ إِلَى مَفْعُولِهِ", " — a maṣdar annexed to its object", " — masdar mef'ûlüne muzâftır")), *ASHAB("أَصْحَابِ", "mi", p=".")]),
 SEN(10, "I would go to a man about a ḥadīth,", "Bir hadis için birine giderdim:",
 [PART("فَإِنْ", "in-mukhaffafa", "مُخَفَّفَةٌ مِنَ الثَّقِيلَةِ مُهْمَلَةٌ لَا عَمَلَ لَهَا، مَبْنِيَّةٌ عَلَى السُّكُونِ.", "إِنْ lightened from إِنَّ, «indeed»; it governs nothing.", "«İnne»den hafifletilmiş «in» («gerçekten»), amel etmez.", ["masail-inna-wal-mukhaffafa-fil-kafiya"], pre=("fa-isti",)),
  KANA("كُنْتُ", "mtu"), VERB("لَآتِي", "ata", "uy", g=["naqis-verbs", "mahmuz-verbs"], hid="أَنَا", ref=IA, pre=("la-far",), cl=KH_KANA), NOUN("الرَّجُلَ", "rajul", "maful"), PREPT("فِي", "fi", hg("آتِي", "go to", "«âtî»ye")), NOUN("الْحَدِيثِ", "hadith", "majr", by="فِي", p="،")]),
 SEN(11, "when word reached me that he had heard it from God's Messenger, God bless him and give him peace.", "onu Allah'ın Elçisi'nden, Allah ona salât ve selâm etsin, işittiği haberi bana ulaşırdı.",
 [VERB("يَبْلُغُنِي", "balagha", "u", enc="نِي", encref=IA, note=("، وَالنُّونُ لِلْوِقَايَةِ", "; the nūn guards the verb's ending", "; nûn vikâye içindir"), cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ مِنَ «الْحَدِيثِ»", "; the clause is a ḥāl of «the ḥadīth», in the seat of nasb", "; cümle «el-hadîs»in hâli, mahallen mansûb")),
  INNA_P("أَنَّهُ", "anna", enc="هُ", ref=MAN, cl=(" — وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ رَفْعٍ فَاعِلُ «يَبْلُغُ»", "; the maṣdar it makes is the doer of «reached», in the seat of raf'", "; yaptığı masdar «yeblüğu»nun fâili, mahallen merfû")),
  VERB("سَمِعَهُ", "samia", "m", enc="هُ", encref=HD, hid="هُوَ", ref=MAN, cl=KH_ANNA), PREPT("مِنْ", "min", hg("سَمِعَ", "heard", "«semia»ya")), *RASUL("majr", by="مِنْ", p=".")]),
 SEN(12, "I would find him taking his midday rest, so I would lay my head on my cloak at his door.", "Onu öğle uykusunda bulur, kapısında ridâmı yastık yapardım.",
 [FIRST_OBJ(VERB("فَأَجِدُهُ", "wajada", "u", g=["mithal-verbs", "mafulayn"], enc="هُ", encref=MAN, hid="أَنَا", ref=IA, pre=("fa",))), NOUN("قَائِلًا", "qail-napping", "maful2", g=["ism-fail"], note=(" — مِنَ الْقَيْلُولَةِ لَا مِنَ الْقَوْلِ", " — from the midday rest, not from «saying»", " — «kavl»den değil, «kaylûle»den"), p="،"),
  VERB("فَأَتَوَسَّدُ", "tawassada", "u", form="form-v-verbs", g=["mithal-verbs"], hid="أَنَا", ref=IA, pre=("fa",)), NOUN("رِدَائِي", "rida-cloak", "maful", sign="ya", enc="ي", ref=IA, g=["ya-al-mutakallim"]), PREPT("عَلَى", "ala", hg("أَتَوَسَّدُ", "lay my head", "«etevessedü»ye")), NOUN("بَابِهِ", "bab", "majr", by="عَلَى", enc="هِ", ref=MAN, p="،")]),
 SEN(13, "The wind would blow dust on my face until he came out.", "O çıkıncaya kadar rüzgâr yüzüme toz savururdu.",
 [VERB("تُسْفِي", "asfa-wind", "uy", form="form-iv-verbs", g=["naqis-verbs"], doer_after=True, note=("، وَالْمَفْعُولُ مَحْذُوفٌ تَقْدِيرُهُ: التُّرَابَ", "; its object is left out: «dust»", "; mef'ûlü mahzûftur: «toz»"), cl=HALCL), NOUN("الرِّيحُ", "rih", "fail"), PREPT("عَلَى", "ala", hg("تُسْفِي", "blow", "«tüsfî»ye")), NOUN("وَجْهِي", "wajh", "majr", by="عَلَى", sign="ya", enc="ي", ref=IA, g=["ya-al-mutakallim"]),
  HATTA_JARR(), VERB("يَخْرُجَ", "kharaja", "ushatta", hid="هُوَ", ref=MAN, p=".")]),
 SEN(14, "When he came out he would say: «Cousin of God's Messenger, God bless him and give him peace, what brings you?»", "Çıkınca: «Ey Allah'ın Elçisi'nin, Allah ona salât ve selâm etsin, amcasının oğlu, hayrola, neyin var?» derdi.",
 [IDHA_SH(pre=("fa",)), VERB("خَرَجَ", "kharaja", "m", hid="هُوَ", ref=MAN, cl=IDHA_SHART), VERB("قَالَ", "qala", "m", g=["hollow-verbs"], hid="هُوَ", ref=MAN, cl=ADD(JAWAB_IDHA, QALA_W), p=":"),
  YA(), NOUN("ابْنَ", "ibn", "munada", mudaf=True), NOUN("عَمِّ", "amm-uncle", "mi", mudaf=True), *RASUL("mi", p="،"), MA_Q(), PRON_J("لَكَ", "li", "كَ", KHM(), IA, p="؟")]),
 SEN(15, "I would say: «A ḥadīth: word reached me that you tell it from God's Messenger, God bless him and give him peace,", "Ben de derdim ki: «Bir hadis; onu Allah'ın Elçisi'nden, Allah ona salât ve selâm etsin, rivayet ettiğini duydum,",
 [VERB("فَأَقُولُ", "qala", "u", g=["hollow-verbs"], hid="أَنَا", ref=IA, pre=("fa",), cl=QALA_W, p=":"), NOUN("حَدِيثٌ", "hadith", "khmh", note=(" — تَقْدِيرُهُ: حَاجَتِي", " — understood: «what I want is»", " — takdiri: «hâcetim»"), g=["hadhf-wa-taqdir"]),
  VERB("بَلَغَنِي", "balagha", "m", enc="نِي", encref=IA, note=WIQAYA, cl=NAAT_RAF), INNA_P("أَنَّكَ", "anna", enc="كَ", ref=MAN, cl=(" — وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ رَفْعٍ فَاعِلُ «بَلَغَ»", "; the maṣdar it makes is the doer of «reached», in the seat of raf'", "; yaptığı masdar «belağa»nın fâili, mahallen merfû")),
  VERB("تُحَدِّثُ", "haddatha", "u", form="form-ii-verbs", hid="أَنْتَ", ref=MAN, cl=KH_ANNA), PRON_J("بِهِ", "bi", "هِ", hg("تُحَدِّثُ", "tell", "«tühaddisü»ye"), HD), AN("عَنْ", hg("تُحَدِّثُ", "tell", "«tühaddisü»ye")), *RASUL("majr", by="عَنْ", p="،")]),
 SEN(16, "and I wished to hear it from you.»", "onu senden dinlemek istedim.»",
 [VERB("فَأَحْبَبْتُ", "ahabba", "mtu", form="form-iv-verbs", g=["doubled-verbs"], pre=("fa",)), AN_M(("فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«أَحْبَبْتُ»", "the object of «wished», in the seat of nasb", "«ahbebtü»nün mef'ûlün bihi, mahallen mansûb")),
  VERB("أَسْمَعَهُ", "samia", "us", enc="هُ", encref=HD, hid="أَنَا", ref=IA), PRON_J("مِنْكَ", "min", "كَ", hg("أَسْمَعَ", "hear", "«esmea»ya"), MAN, p=".")]),
 SEN(17, "He said: He would say: «Why did you not send for me, so that I could come to you?»", "Dedi ki: Adam: «Bana haber gönderseydin de ben sana gelseydim ya!» derdi.",
 [QALA_HID(IA), VERB("فَيَقُولُ", "qala", "u", g=["hollow-verbs"], hid="هُوَ", ref=MAN, pre=("fa",), cl=QALA_W, p=":"),
  PART("فَهَلَّا", "halla", "حَرْفُ تَنْدِيمٍ وَتَحْضِيضٍ مَبْنِيٌّ عَلَى السُّكُونِ — وَهُوَ هُنَا لِلتَّنْدِيمِ لِدُخُولِهِ عَلَى الْمَاضِي.", "هَلَّا «why did you not…?», a particle that urges — before a past verb, as here, it reproaches gently.", "«Hellâ» («…-seydin ya!») teşvik ve sitem harfidir; burada mâzîden önce geldiği için sitem bildirir.", ["al-tahdid-wa-qad-wal-istifham-fil-kafiya"], pre=("fa-fas",)),
  VERB("بَعَثْتَ", "baatha", "mta", cl=MAQUL), PRON_J("إِلَيَّ", "ila", "يَّ", hg("بَعَثْتَ", "sent", "«beaste»ye"), MAN), HATTA_L(), VERB("آتِيَكَ", "ata", "ushatta", g=["naqis-verbs", "mahmuz-verbs"], enc="كَ", encref=IA, hid="أَنَا", ref=MAN, p="؟")]),
 SEN(18, "I would say: «It is more fitting that I should come to you.»", "Ben de: «Sana gelmek bana daha çok yaraşır» derdim.",
 [VERB("فَأَقُولُ", "qala", "u", g=["hollow-verbs"], hid="أَنَا", ref=IA, pre=("fa",), cl=QALA_W, p=":"), ANTA("أَنَا", "ana", IA), NOUN("أَحَقُّ", "ahaqq", "khabar", dipt="wasf", g=["ism-tafdil", "mamnu-min-sarf"]),
  AN_M(("فِي مَحَلِّ جَرٍّ بِبَاءٍ مَحْذُوفَةٍ، أَيْ: أَحَقُّ بِأَنْ آتِيَكَ", "in the seat of jarr after an omitted ba: «worthier of coming to you»", "mahzûf bâ ile mahallen mecrûr: «sana gelmeye daha lâyık»")),
  VERB("آتِيَكَ", "ata", "us", g=["naqis-verbs", "mahmuz-verbs"], enc="كَ", encref=MAN, hid="أَنَا", ref=IA, p=".")]),
 SEN(19, "Later that man would see me,", "Daha sonraları o adam beni görürdü;",
 [KANA("فَكَانَ", "m", "after", pre=("fa",)), ISHARA_T("ذَلِكَ", "dhalika", "فِي مَحَلِّ رَفْعٍ اسْمُ كَانَ", "in the seat of raf' as the noun of kāna", "kâne'nin ismi olarak mahallen merfû", built="الْفَتْحِ", g=["kana-wa-akhawatuha"]), NOUN("الرَّجُلُ", "rajul", "badal", "raf", of=("ذَلِكَ", "that", "zâlike")),
  NOUN("بَعْدَ", "bada", "zarf", "nasb", mudaf=True, note=(" — ظَرْفُ زَمَانٍ مُتَعَلِّقٌ بِـ«يَرَى»", " — an adverb of time; it hangs on «see»", " — zaman zarfı; «yerâ»ya müteallik")), ISHARA_T("ذَلِكَ", "dhalika", "فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ", "in the seat of jarr, the second term", "mahallen mecrûr muzâfun ileyh", built="الْفَتْحِ"),
  VERB("يَرَانِي", "raa", "ua", g=["naqis-verbs", "mahmuz-verbs"], enc="نِي", encref=IA, hid="هُوَ", ref=MAN, note=WIQAYA, cl=KH_KANA, p="،")]),
 SEN(20, "when the companions of God's Messenger, God bless him and give him peace, had passed away", "Allah'ın Elçisi'nin, Allah ona salât ve selâm etsin, ashabı göçüp gitmiş",
 [PART("وَقَدْ", "qad", "حَرْفُ تَحْقِيقٍ مَبْنِيٌّ عَلَى السُّكُونِ — وَالْجُمْلَةُ بَعْدَهُ فِي مَحَلِّ نَصْبٍ حَالٌ.", "قَدْ, the particle of assurance; the clause after it is a ḥāl, in the seat of nasb.", "«Kad» tahkîk harfi; sonraki cümle hâl olarak mahallen mansûb.", ["qad-harf", "al-hal-jumla-wa-rabituha"], pre=("wa-hal",)),
  VERB("ذَهَبَ", "dhahaba", "m", doer_after=True), *ASHAB("أَصْحَابُ", "fail", p="،")]),
 SEN(21, "and people had come to need me. And he would say: «You were wiser than I.»", "ve insanlar bana muhtaç olmuşken: «Sen benden akıllıymışsın» derdi.",
 [VERB("وَاحْتَاجَ", "ihtaja", "m", form="form-viii-verbs", g=["hollow-verbs"], doer_after=True, pre=("wa",), cl=ATF_CL), PRON_J("إِلَيَّ", "ila", "يَّ", hg("احْتَاجَ", "need", "«ihtâce»ye"), IA), NOUN("النَّاسُ", "nas", "fail", p="،"),
  VERB("فَيَقُولُ", "qala", "u", g=["hollow-verbs"], hid="هُوَ", ref=MAN, pre=("fa",), cl=(" — وَالْجُمْلَةُ مَعْطُوفَةٌ عَلَى «يَرَانِي»، وَمَا بَعْدَهَا فِي مَحَلِّ نَصْبٍ مَقُولُ الْقَوْلِ", "; the clause is conjoined to «would see me»; what follows is what is said, in the seat of nasb", "; cümle «yerânî»ye ma'tûftur; sonrası mekūlü'l-kavl, mahallen mansûb"), p=":"),
  KANA("كُنْتَ", "mta", cl=MAQUL), NOUN("أَعْقَلَ", "aqal", "khk", dipt="wasf", g=["ism-tafdil", "mamnu-min-sarf"]), PRON_J("مِنِّي", "min", "ي", hg("أَعْقَلَ", "wiser", "«a'kale»ye"), MAN, p=".")]),
]
NEW = {
 "tatabbu": NN("تَتَبُّع", "ت ب ع", "following up, seeking out one by one (maṣdar of تَتَبَّعَ)", "peşine düşme, tek tek arama (تَتَبَّعَ'nin masdarı)", level=4),
 "tawassada": NV("تَوَسَّدَ", "و س د", "V", "to lay one's head on (something) as a pillow", "(bir şeyi) yastık yapmak, başını üstüne koymak", level=4),
 "asfa-wind": NV("أَسْفَى", "س ف ي", "IV", "(of the wind) to blow dust about", "(rüzgâr) toz savurmak", level=5),
 "qail-napping": NN("قَائِل", "ق ي ل", "resting or sleeping at midday (active participle of قَالَ يَقِيلُ)", "öğle uykusunda olan (قَالَ يَقِيلُ'nun ism-i fâili)", level=4),
}
V_NEW = {
 "tawassada": SG.derived(SG.B5, SG.W5, "َ", "تَوَسَّد", "تَوَسَّد", "تَوَسَّد", "تَوَسُّد", "مُتَوَسِّد", "مُتَوَسَّد", "تُوُسِّدَ", "يُتَوَسَّدُ", "تَوَسَّدَ الشَّيْءَ: جَعَلَهُ وِسَادَةً تَحْتَ رَأْسِهِ."),
 "asfa-wind": SG.derived_naqis(SG.B4 + " — نَاقِصٌ", SG.W4, "ُ", "أَسْفَ", "سْف", "i", "أَسْف", "إِسْفَاء", "مُسْفٍ", "مُسْفًى", "أُسْفِيَ", "يُسْفَى", "أَسْفَتِ الرِّيحُ التُّرَابَ: ذَرَّتْهُ وَحَمَلَتْهُ؛ وَالثُّلَاثِيُّ «سَفَتْ تَسْفِي» أَشْهَرُ."),
}
GLOSS_HERE = {"rajul": ("a man", "adam"), "bab": ("a door", "kapı"), "baatha": ("to send, to send word", "göndermek, haber göndermek"), "kharaja": ("to go out, to come out", "çıkmak"), "ard": ("the earth", "yeryüzü"), "saala": ("to ask", "sormak"), "abbas-name": ("ʿAbbās — a man's name; Ibn ʿAbbās is the Prophet's cousin and the great teacher of the Qurʾān", "Abbas — erkek adı; İbn Abbas, Peygamber'in amcasının oğlu ve Kur'an'ın büyük hocası"),
              "qabada": ("to seize; قُبِضَ: he died, his soul was taken", "almak; قُبِضَ: vefat etti, ruhu alındı"), "halumma": ("come! (a noun-verb of command)", "gel! (emir ism-i fiili)"),
              "halla": ("why did you not …? (a gentle reproach before a past verb)", "…-seydin ya! (mâziden önce hafif sitem)"), "aqbala": ("to turn to, to set about (with عَلَى)", "yönelmek, koyulmak (عَلَى ile)"),
              "masala": ("asking, a question", "sorma, soru"), "rih": ("wind", "rüzgâr"), "wajh": ("face", "yüz"), "raa": ("to see; to think", "görmek; sanmak"), "dhahaba": ("to go; (here) to pass away", "gitmek; (burada) göçüp gitmek"),
              "ajab": ("wonder; الْعَجَبُ لَكَ: I wonder at you", "şaşma; الْعَجَبُ لَكَ: sana şaşarım")}
CHAPS = [S1]
CHANGED = [("مِنْ", "مَنْ")]
MANIFEST = manifest376(SLUG, 3, TITLES[0],
    {"ar": "تَوَسَّدَ رِدَاءَهُ عَلَى أَبْوَابِ مُعَلِّمِيهِ فَاحْتَاجَ إِلَيْهِ النَّاسُ", "en": "He waited at his teachers' doors, his cloak for a pillow — and in the end people needed him", "tr": "Hocalarının kapısında ridâsını yastık edip bekledi; sonunda insanlar ona muhtaç oldu"},
    "jamibayan", ("رَقْمُ ٥٠٧، ج ١ ص ٣٦٥–٣٦٦ (صَفْحَةُ الشَّامِلَةِ ٤١٢)", "no. 507, 1:365–366 (Shamela p. 412)", "no. 507, 1:365–366 (Şâmile s. 412)"),
    ("مِنْ «لَمَّا قُبِضَ» إِلَى «كُنْتَ أَعْقَلَ مِنِّي»", "the whole report, from «لما قبض» to «كنت أعقل مني»", "«لما قبض»dan «كنت أعقل مني»ye kadar haberin tamamı"),
    vow="full", changed=CHANGED, witness=("«مَنْ تَرَى» فِي فَضَائِلِ الصَّحَابَةِ لِأَحْمَدَ، رَقْمُ ١٩٢٥", "«مَنْ تَرَى» in Aḥmad's Faḍāʾil al-ṣaḥāba, no. 1925", "Ahmed'in Fezâilü's-sahâbe'sinde «مَنْ تَرَى», no. 1925"),
    left=("قَبْلَهُ إِسْنَادُهُ إِلَى يَزِيدَ بْنِ هَارُونَ عَنْ جَرِيرِ بْنِ حَازِمٍ عَنْ يَعْلَى بْنِ حَكِيمٍ عَنْ عِكْرِمَةَ عَنِ ابْنِ عَبَّاسٍ", "before it stands its chain, through Yazīd ibn Hārūn, Jarīr ibn Ḥāzim, Yaʿlā ibn Ḥakīm and ʿIkrima, to Ibn ʿAbbās, who speaks",
          "öncesinde isnadı durur: Yezîd b. Hârûn, Cerîr b. Hâzim, Ya'lâ b. Hakîm ve İkrime yoluyla, konuşan İbn Abbas'a"),
    extra=("وَهُوَ خَبَرٌ عَنِ ابْنِ عَبَّاسٍ لَيْسَ فِيهِ لَفْظٌ نَبَوِيٌّ، وَأَخْرَجَهُ الْحَاكِمُ فِي الْمُسْتَدْرَكِ (١: ١٨٨، رَقْمُ ٣٦٣) وَصَحَّحَهُ عَلَى شَرْطِ الْبُخَارِيِّ وَوَافَقَهُ الذَّهَبِيُّ، بِأَلْفَاظٍ قَرِيبَةٍ. وَقُرِئَ «مَنْ تَرَى» مَوْصُولًا لِأَنَّ الْجُمْلَةَ لَا مُبْتَدَأَ لَهَا مَعَ «مِنْ»، وَالشَّاهِدُ لَهُ مَا طُبِعَ مَضْبُوطًا فِي فَضَائِلِ الصَّحَابَةِ لِأَحْمَدَ (٢: ٩٧٦، رَقْمُ ١٩٢٥) مِنْ طَرِيقِ جَرِيرٍ نَفْسِهِ: «وَفِي الْأَرْضِ مَنْ تَرَى مِنْ أَصْحَابِ رَسُولِ اللَّهِ»، وَفِي مُسْنَدِ الدَّارِمِيِّ (رَقْمُ ٥٩٠): «مَنْ تَرَى» أَيْضًا. وَكُتِبَ رَمْزُ «ﷺ» بِأَلْفَاظِهِ. ",
           "It is a report of Ibn ʿAbbās about himself: no words of the Prophet stand in it. Al-Ḥākim gives it in near wording (al-Mustadrak 1:188, no. 363) and calls it sound on al-Bukhārī's condition; al-Dhahabī agrees. «مَنْ تَرَى» is read as «those whom you see», since with «مِنْ» the sentence has no mubtadaʾ; the witness is Aḥmad's Faḍāʾil al-ṣaḥāba (2:976, no. 1925), printed with its vowels, through the same Jarīr: «وَفِي الْأَرْضِ مَنْ تَرَى مِنْ أَصْحَابِ رَسُولِ اللَّهِ»; the Musnad of al-Dārimī (no. 590) has «مَنْ تَرَى» too. The sign «ﷺ» of the print is written out in its words. ",
           "Bu, İbn Abbas'ın kendisi hakkındaki haberidir; içinde Peygamber'in sözü yoktur. Hâkim onu yakın lafızlarla (el-Müstedrek 1:188, no. 363) Buhârî'nin şartına göre sahih sayarak verir; Zehebî de katılır. «مَنْ تَرَى» ism-i mevsûl okundu, çünkü «مِنْ» ile cümle mübtedâsız kalır; şâhidi, Ahmed'in Fezâilü's-sahâbe'sinde (2:976, no. 1925) aynı Cerîr yoluyla harekeli basılan metindir: «وَفِي الْأَرْضِ مَنْ تَرَى مِنْ أَصْحَابِ رَسُولِ اللَّهِ»; Dârimî'nin Müsned'inde de (no. 590) «مَنْ تَرَى» geçer. Baskıdaki «ﷺ» işareti lafızlarıyla yazılmıştır. "),
    hoca=[("«تُسْفِي» is kept as printed, form IV, as in al-Khaṭīb's al-Jāmiʿ (1:158, no. 215) too; the common form is «تَسْفِي» (form I), and so it is printed in Aḥmad and al-Dārimī", "«تُسْفِي» basıldığı gibi if'âl bâbından bırakıldı; Hatîb'in el-Câmi'inde de (1:158, no. 215) böyledir. Yaygın olanı sülâsî «تَسْفِي»dir; Ahmed ile Dârimî'de öyle basılmıştır"),
          ("«قَائِلًا» is read as «taking the midday rest» (from the qaylūla), as the cloak at the door shows", "«قَائِلًا», kapıdaki ridânın gösterdiği gibi «öğle uykusunda» (kaylûle) okundu"),
          ("«يَبْلُغُنِي» is taken as a ḥāl of «الْحَدِيث»; since «al-» there is generic, it could also be its adjective", "«يَبْلُغُنِي», «الْحَدِيث»in hâli sayıldı; oradaki «el» cins için olduğundan sıfatı da olabilir"),
          ("«حَدِيثٌ بَلَغَنِي» is taken as the khabar of an omitted mubtadaʾ; it could also be a mubtadaʾ", "«حَدِيثٌ بَلَغَنِي» mahzûf mübtedânın haberi sayıldı; mübtedâ da olabilir")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE, V_NEW=V_NEW, CHANGED=CHANGED)
