"""Author content/samples/faraj-al-kis-wa-al-sariya — the purse forgotten at the foot of a mosque pillar, and the old woman who watched a year for its owner (night 380).

RECEIVED TEXT, VERBATIM: al-Tanūkhī, al-Faraj baʿd al-shidda 3:93 (Shamela 12828, p. 794): research/sources/faraj-al-kis-wa-al-sariya-src.txt.
Run: python3 tools/authoring/author_faraj_al_kis_wa_al_sariya.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from faraj380_common import *

SLUG = "faraj-al-kis-wa-al-sariya"
KIS = ("الْكِيسِ", "the purse", "kese"); ME = ("الْمُتَكَلِّمِ", "the speaker", "konuşan"); OLD = ("الْعَجُوزِ", "the old woman", "yaşlı kadın"); TELLER = ("الرَّاوِي", "the teller", "anlatan")
SELF = ("الرَّجُلِ", "the man", "adam")
TITLES = [{"ar": "الْكِيسُ وَالسَّارِيَةُ", "en": "The Purse and the Pillar", "tr": "Kese ve Direk"}]
def QULTU(pre=()): return VERB("قُلْتُ", "qala", "mtu", g=["hollow-verbs"], cl=QALA_W, p=":", pre=pre)
S1 = [
 SEN(1, "I entered the mosque,", "Mescide girdim;",
 [VERB("دَخَلْتُ", "dakhala", "mtu"), NOUN("الْمَسْجِدَ", "masjid", "maful", note=(" (عَلَى التَّوَسُّعِ، وَقِيلَ: ظَرْفُ مَكَانٍ)", " (by extension; some call it an adverbial of place)", " (genişletme yoluyla; mekân zarfı diyen de vardır)"), p="،")]),
 SEN(2, "and with me was a purse holding a thousand dirhams,", "yanımda, içinde bin dirhem bulunan bir kese vardı;",
 [NOUN("وَمَعِي", "maa", "zarf", sign="ya", enc="ي", ref=ME, pre=("wa-hal",), note=("، مُتَعَلِّقٌ بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ", "; it hangs on an omitted predicate placed first", "; mahzûf öne alınmış habere müteallik")),
  NOUN("كِيسٌ", "kis", "mubtm", note=HAL_WAW), PRON_J("فِيهِ", "fi", "هِ", KHM("خَبَرٍ مُقَدَّمٍ", "predicate placed first", "öne alınmış habere"), ref=KIS),
  NOUN("أَلْفُ", "alf", "mubtm", mudaf=True, g=["asma-al-adad-fil-kafiya"], note=(" — وَالْجُمْلَةُ مِنَ الْمُبْتَدَأِ وَالْخَبَرِ فِي مَحَلِّ رَفْعٍ نَعْتٌ لِـ«كِيسٌ»", "; the sentence it makes with its predicate is an adjective of «a purse», in the seat of raf'", "; haberiyle kurduğu cümle «kîsün»ün na'tı olarak mahallen merfû")),
  NOUN("دِرْهَمٍ", "dirham", "mi", p="،")]),
 SEN(3, "and I owned nothing else.", "ondan başka bir şeyim yoktu.",
 [LA_NAFIYA(), VERB("أَمْلِكُ", "malaka", "u", hid="أَنَا", ref=ME, cl=HALCL), NOUN("غَيْرَهُ", "ghayr", "maful", enc="هُ", ref=KIS, p="،")]),
 SEN(4, "I set it down at the foot of a pillar and prayed,", "Onu bir direğin dibine koydum ve namaz kıldım,",
 [VERB("فَوَضَعْتُهُ", "wadaa", "mtu", g=["mithal-verbs"], enc="هُ", encref=KIS, pre=("fa",)), PREPT("عَلَى", "ala", hg("وَضَعْتُ", "set down", "«vada'tü»ye")), NOUN("رُكْنِ", "rukn", "majr", mudaf=True, by="عَلَى"), NOUN("سَارِيَةٍ", "lb-sariya", "mi", p="،"),
  VERB("وَصَلَّيْتُ", "salla", "mtu", g=["naqis-verbs"], form="form-ii-verbs", pre=("wa",), p="،")]),
 SEN(5, "then went away and forgot it.", "sonra gittim ve onu unuttum.",
 [THUMMA(), VERB("ذَهَبْتُ", "dhahaba", "mtu"), VERB("وَنَسِيتُهُ", "nasiya", "mtu", g=["naqis-verbs"], enc="هُ", encref=KIS, pre=("wa",), p=".")]),
 SEN(6, "The matter grieved me,", "Bu iş beni kederlendirdi;",
 [VERB("فَكَرَبَنِي", "karaba-grieve", "m", g=["ya-al-mutakallim"], enc="نِي", encref=ME, doer_after=True, note=WIQAYA, pre=("fa",)), NOUN("أَمْرُهُ", "amr", "fail", enc="هُ", ref=KIS, p="،")]),
 SEN(7, "and I was crushed by its loss;", "onu kaybedince hâlim perişan oldu;",
 [VERB("وَفُدِحَتْ", "fadaha-crush", "pt", doer_after=True, pre=("wa",)), NOUN("حَالِي", "hal-state", "naib", sign="ya", enc="ي", ref=ME), NOUN("لِفَقْدِهِ", "faqd", "majr", pre=("li",), enc="هِ", ref=KIS, note=HG(hg("فُدِحَتْ", "was crushed", "«fudihat»e")), p="،")]),
 SEN(8, "yet for a year I told no one of it,", "bir yıl boyunca bunu kimseye söylemedim,",
 [NEG_MA("فَمَا", pre=("fa",)), VERB("حَدَّثْتُ", "haddatha", "mtu", form="form-ii-verbs"),
  tok("بِذَلِكَ", "bi", "prep", ["huruf-jarr", "asma-al-ishara-wa-sighuha"], "الْبَاءُ حَرْفُ جَرٍّ، وَذَلِكَ اسْمُ إِشَارَةٍ مَبْنِيٌّ فِي مَحَلِّ جَرٍّ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«حَدَّثْتُ».",
      "The ba is a jarr letter; ذَلِكَ, a demonstrative, built, in the seat of jarr; the phrase hangs on «told».", "Bâ cer harfi; «zâlike» işaret ismi, mebnî, mahallen mecrûr; câr-mecrûr «haddestü»ye müteallik.", segments=[seg("بِ", "bi", "prep"), seg("ذَلِكَ", "dhalika", "pron")]),
  NOUN("أَحَدًا", "ahad", "maful"), NOUN("سَنَةً", "sana", "zarf", note=("، مُتَعَلِّقٌ بِـ«حَدَّثْتُ»", "; it hangs on «told»", "; «haddestü»ye müteallik"), p="،")]),
 SEN(9, "and hardship wore me down.", "darlık da beni bitkin düşürdü.",
 [VERB("وَجَهَدَنِي", "jahada-tf", "m", g=["ya-al-mutakallim"], enc="نِي", encref=ME, doer_after=True, note=WIQAYA, pre=("wa",)), NOUN("الضُّرُّ", "durr", "fail", p=".")]),
 SEN(10, "He said: After that I prayed facing that same pillar,", "Dedi ki: Bundan sonra o direğe doğru namaz kıldım,",
 [QALA_HID(TELLER), VERB("فَصَلَّيْتُ", "salla", "mtu", g=["naqis-verbs"], form="form-ii-verbs", pre=("fa",)), PREPT("مِنْ", "min", hg("صَلَّيْتُ", "prayed", "«salleytü»ye")), NOUN("بَعْدِ", "bada", "majr", mudaf=True, by="مِنْ"),
  ISHARA_T("ذَلِكَ", "dhalika", "فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ", "in the seat of jarr, the second term of the iḍāfa", "mahallen mecrûr, muzâfun ileyh", built="الْفَتْحِ", p="،", g=["idafa-definiteness"]),
  PREPT("إِلَى", "ila", hg("صَلَّيْتُ", "prayed", "«salleytü»ye")), ISHARA_T("تِلْكَ", "tilka", "فِي مَحَلِّ جَرٍّ بِـ«إِلَى»", "in the seat of jarr after «إِلَى»", "«ilâ» ile mahallen mecrûr", built="الْفَتْحِ"), BADAL_I("السَّارِيَةِ", "lb-sariya", "jarr", p="،")]),
 SEN(11, "and I called upon God and asked Him to return it to me,", "Allah'a dua ettim ve onu bana geri vermesini istedim;",
 [VERB("وَدَعَوْتُ", "daa", "mtu", g=["naqis-verbs"], pre=("wa",)), ALLAH_MAFUL(p="،"), VERB("وَسَأَلْتُهُ", "saala", "mtu", g=["mahmuz-verbs", "mafulayn"], enc="هُ", encref=("اللَّهِ تَعَالَى", "God", "Allah Teâlâ"), note=("، وَهُوَ الْمَفْعُولُ الْأَوَّلُ", " — the first of two objects", " — birinci mef'ûl"), pre=("wa",)),
  NOUN("رَدَّهُ", "radd", "maful2", enc="هُ", ref=KIS, note=(" — مِنْ إِضَافَةِ الْمَصْدَرِ إِلَى مَفْعُولِهِ", " — a maṣdar annexed to its own object", " — masdarın mef'ûlüne izâfeti")), PRON_J("عَلَيَّ", "ala", "يَّ", hg("رَدَّ", "return", "«redd»e"), ref=ME, p="،")]),
 SEN(12, "while an old woman beside me could hear what I said.", "yanımda yaşlı bir kadın vardı, sözlerimi duyuyordu.",
 [NOUN("وَعَجُوزٌ", "ajuz-old", "mubt", pre=("wa-hal",), note=(" — وَسَوَّغَ الِابْتِدَاءَ بِالنَّكِرَةِ وَصْفُهَا بِمَا بَعْدَهَا — وَالْجُمْلَةُ الِاسْمِيَّةُ فِي مَحَلِّ نَصْبٍ حَالٌ", " — an indefinite may open here because what follows describes it; the nominal sentence is a ḥāl, in the seat of nasb", " — nekre ile başlanması, sonrasıyla vasıflandığı için câizdir; isim cümlesi hâl olarak mahallen mansûb")),
  PREPT("إِلَى", "ila", KHM("نَعْتٍ لِـ«عَجُوزٌ»", "adjective of «an old woman»", "«acûzün»ün na'tına")), NOUN("جَانِبِي", "janib", "majr", sign="ya", enc="ي", ref=ME, by="إِلَى"),
  VERB("تَسْمَعُ", "samia", "u", hid="هِيَ", ref=OLD, cl=KH_MUB_CL), NOUN("قَوْلِي", "qawl", "maful", sign="ya", enc="ي", ref=ME, p=".")]),
 SEN(13, "She said: «O servant of God, what is this I hear you mention?»", "Dedi ki: «Ey Allah'ın kulu, nedir bu söylediğini duyduğum şey?»",
 [QALAT_HID(OLD, pre=("fa",)), YA(), NOUN("عَبْدَ", "abd", "munada", mudaf=True), ALLAH_MI(p="،"),
  MA_Q(), PART("الَّذِي", "alladhi", "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ خَبَرُ الْمُبْتَدَأِ.", "A relative noun, built on sukūn, in the seat of raf' as the khabar.", "İsm-i mevsûl, sükûn üzere mebnî, haber olarak mahallen merfû.", ["ism-mawsul", "mubtada-khabar"], pos="pron"),
  VERB("أَسْمَعُكَ", "samia", "u", enc="كَ", encref=SELF, hid="أَنَا", ref=OLD, cl=SILA_), VERB("تَذْكُرُ", "dhakara", "u", hid="أَنْتَ", ref=SELF, note=("، وَالْمَفْعُولُ بِهِ مَحْذُوفٌ وَهُوَ الْعَائِدُ: تَذْكُرُهُ", "; its object is left out — the pronoun that ties back to «what»: «you mention it»", "; mef'ûlü mahzûftur ve âid zamirdir: «onu anıyorsun»"), cl=HALCL, p="؟")]),
 SEN(14, "I said: «A purse I was made to forget by this pillar last year.»", "Dedim ki: «Geçen yıl bu direğin dibinde unuttuğum bir kese.»",
 [QULTU(), NOUN("كِيسًا", "kis", "maful", g=["hadhf-wa-taqdir"], note=(" لِفِعْلٍ مَحْذُوفٍ دَلَّ عَلَيْهِ السُّؤَالُ، تَقْدِيرُهُ: أَذْكُرُ", ", of a verb left out, shown by the question: «I mention»", ", sorunun gösterdiği mahzûf fiilin: «anıyorum»")),
  VERB("أُنْسِيتُهُ", "ansa", "ptu", g=["naqis-verbs", "naib-al-fail", "mafulayn"], form="form-iv-verbs", enc="هُ", encref=KIS, note=("، وَهُوَ الْمَفْعُولُ الثَّانِي", " — the second of two objects", " — ikinci mef'ûl"), cl=NAAT_NASB), PREPT("عَلَى", "ala", hg("أُنْسِيتُ", "was made to forget", "«unsîtü»ye")),
  ISHARA_T("هَذِهِ", "hadhihi", "فِي مَحَلِّ جَرٍّ بِـ«عَلَى»", "in the seat of jarr after «عَلَى»", "«alâ» ile mahallen mecrûr", built="الْكَسْرِ"), BADAL_I("السَّارِيَةِ", "lb-sariya", "jarr"),
  NOUN("عَامَ", "aam-year", "zarf", mudaf=True, note=("، مُتَعَلِّقٌ بِـ«أُنْسِيتُ»", "; it hangs on «was made to forget»", "; «unsîtü»ye müteallik")), NOUN("أَوَّلَ", "awwal", "mi", dipt="wasf", g=["mamnu-min-sarf"], p=".")]),
 SEN(15, "She said: «Here it is with me,", "Dedi ki: «İşte o, bende;",
 [QALAT_HID(OLD), tok("هُوَذَا", "dha", "pron", ["mubtada-khabar", "asma-al-ishara-wa-sighuha"], "هُوَ ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ، يَعُودُ عَلَى الْكِيسِ، وَذَا اسْمُ إِشَارَةٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ خَبَرٌ.",
      "«Here it is»: هُوَ, a detached pronoun, built, in the seat of raf' as the mubtadaʾ (the purse); ذَا, a demonstrative, built, in the seat of raf' as the khabar.",
      "«İşte o»: «hüve» munfasıl zamir, mebnî, mübtedâ olarak mahallen merfû (kese); «zâ» işaret ismi, mebnî, haber olarak mahallen merfû.", segments=[seg("هُوَ", "huwa", "pron"), seg("ذَا", "dha", "pron")]),
  NOUN("عِنْدِي", "inda", "zarf", sign="ya", enc="ي", ref=OLD, note=("، مُتَعَلِّقٌ بِمَحْذُوفٍ حَالٍ", "; it hangs on an omitted ḥāl", "; mahzûf hâle müteallik"), p="،")]),
 SEN(16, "and for a year I have been watching for you.»", "ben de bir yıldır seni gözlüyorum.»",
 [HUWA("وَأَنَا", pre=("wa",), ref=OLD, lex="ana"), PART("مُنْذُ", "mundhu", "حَرْفُ جَرٍّ لِابْتِدَاءِ الْغَايَةِ فِي الزَّمَانِ مَبْنِيٌّ عَلَى الضَّمِّ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«أُرَاقِبُ».", "مُنْذُ «for, since», a jarr letter of the start of a time, built on ḍamma; the phrase hangs on «watching».", "«Münzü» zamanda başlangıç bildiren cer harfi, damme üzere mebnî; câr-mecrûr «urâkıbü»ye müteallik.", ["huruf-jarr-nawadir", "huruf-jarr"], pos="prep"),
  NOUN("سَنَةٍ", "sana", "majr", by="مُنْذُ"), VERB("أُرَاقِبُكَ", "raqaba-watch", "u", form="form-iii-verbs", enc="كَ", encref=SELF, hid="أَنَا", ref=OLD, cl=KH_MUB_CL, p="،")]),
 SEN(17, "And she brought it with its seal unbroken.", "Ve onu mührü bozulmamış hâlde getirdi.",
 [VERB("فَجَاءَتْ", "jaa", "mt", g=["hollow-verbs", "mahmuz-verbs"], hid="هِيَ", ref=OLD, pre=("fa",)), PRON_J("بِهِ", "bi", "هِ", hg("جَاءَتْ", "came (with it: brought it)", "«câet»e"), ref=KIS),
  NOUN("بِخَاتَمِهِ", "khatam", "majr", pre=("bi",), enc="هِ", ref=KIS, note=ADD((" (وَالْبَاءُ لِلْمُصَاحَبَةِ)", " (the ba of accompaniment)", " (bâ musâhabe içindir)"), HG(KHM("حَالٍ مِنَ الضَّمِيرِ فِي «بِهِ»", "ḥāl of the pronoun in «it»", "«bihî»deki zamirin hâline"))), p=".")]),
]
NEW = {
 "kis": NN("كِيس", "ك ي س", "purse, bag (pl. أَكْيَاس)", "kese, torba (ç. أَكْيَاس)", level=2),
 "karaba-grieve": NV("كَرَبَ", "ك ر ب", "I", "to grieve, to weigh on (كَرَبَهُ الْأَمْرُ يَكْرُبُهُ)", "kederlendirmek, sıkmak (كَرَبَهُ الْأَمْرُ يَكْرُبُهُ)", level=4),
 "fadaha-crush": NV("فَدَحَ", "ف د ح", "I", "to burden heavily, to crush", "ağır yük olmak, ezmek", level=5),
 "ansa": NV("أَنْسَى", "ن س ي", "IV", "to make (someone) forget (Form IV, naqis)", "unutturmak (IV. bâb, nâkıs)", level=3),
}
V_NEW = {
 "karaba-grieve": SG.sound1("nasara", "كَرَب", "كْرُب", "اُكْرُب", "كَرْب", "كَارِب", "مَكْرُوب", "كُرِبَ", "يُكْرَبُ", "كَرَبَهُ الْأَمْرُ: أَحْزَنَهُ وَاشْتَدَّ عَلَيْهِ."),
 "fadaha-crush": SG.sound1("fataha", "فَدَح", "فْدَح", "اِفْدَح", "فَدْح", "فَادِح", "مَفْدُوح", "فُدِحَ", "يُفْدَحُ", "فَدَحَهُ الدَّيْنُ: أَثْقَلَهُ."),
 "ansa": SG.derived_naqis(SG.B4 + " — نَاقِصٌ", SG.W4, "ُ", "أَنْسَ", "نْس", "i", "أَنْس", "إِنْسَاء", "مُنْسٍ", "مُنْسًى", "أُنْسِيَ", "يُنْسَى", "مُتَعَدٍّ إِلَى مَفْعُولَيْنِ: أَنْسَاهُ الشَّيْءَ."),
}
GLOSS_HERE = {"dhakara": ("to mention", "anmak, zikretmek"), "dha": ("this, that (the demonstrative without its هَا)", "bu, şu (hâ'sız işaret ismi)"), "radd": ("giving back, returning (maṣdar)", "geri verme (masdar)"), "wadaa": ("to put, to set down", "koymak"), "ahad": ("one; (after a negative) anyone", "bir; (olumsuzdan sonra) hiç kimse"), "rukn": ("side, corner; (here) the foot of a pillar", "köşe, yan; (burada) direğin dibi"), "salla": ("to pray (Form II, naqis)", "namaz kılmak (II. bâb, nâkıs)"),
              "jahada-tf": ("to exhaust, to wear down", "yormak, takatten düşürmek"), "khatam": ("seal; ring", "mühür; yüzük"), "saala": ("to ask; to ask for", "sormak; istemek"), "qawl": ("what one says, words", "söz, söylenen"), "raqaba-watch": ("to watch, to watch for (Form III)", "gözlemek, yolunu beklemek (III. bâb)"), "durr": ("harm, hardship", "zarar, darlık")}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 3, TITLES[0],
    {"ar": "أَمَانَةُ عَجُوزٍ حَفِظَتْ مَا نَسِيَهُ غَيْرُهَا", "en": "An old woman keeps what another forgot", "tr": "Başkasının unuttuğunu saklayan yaşlı kadın"},
    "faraj", ("الْجُزْءُ ٣، ص ٩٣ (صَفْحَةُ الشَّامِلَةِ ٧٩٤)", "vol. 3, p. 93 (Shamela p. 794)", "c. 3, s. 93 (Şâmile s. 794)"),
    ("مِنْ «دَخَلْتُ الْمَسْجِدَ» إِلَى «بِهِ بِخَاتَمِهِ»", "one whole tale, from «دخلت المسجد» to «به بخاتمه»", "«دخلت المسجد»den «به بخاتمه»ye kadar tam bir hikâye"),
    vow="part", left=("قَبْلَهُ الْإِسْنَادُ إِلَى هِشَامِ بْنِ خَالِدٍ الرَّبَعِيِّ، وَهُوَ الْمُتَكَلِّمُ، وَعُنْوَانُ الْمُحَقِّقِ", "the isnād stands before it (al-Ḥātimī, Abū ʿUmar Muḥammad ibn ʿAbd al-Wāḥid, Thaʿlab, ʿUmar ibn Shabba, Saʿīd ibn ʿĀmir, Hishām ibn Khālid al-Rabaʿī, who is the teller), and the editor's heading",
          "önünde isnad (el-Hâtimî, Ebû Ömer Muhammed b. Abdülvâhid, Sa'leb, Ömer b. Şebbe, Saîd b. Âmir, Hişâm b. Hâlid er-Rabaî; anlatan odur) ve nâşirin başlığı"),
    hoca=[("«وفدحت حالي» is read in the passive, فُدِحَتْ, «my state was crushed»: elsewhere the book uses the verb only with an object (1:146, 4:340); the active, with its object left out, is the other reading", "«وفدحت حالي» meçhul, فُدِحَتْ okundu: kitap bu fiili başka yerlerde (1:146, 4:340) hep mef'ûlle kullanır; mef'ûlü hazfedilmiş ma'lûm okuyuş da mümkündür"),
          ("«أنسيته» is read أُنْسِيتُهُ, «I was made to forget it»", "«أنسيته» أُنْسِيتُهُ, «bana unutturuldu» diye okundu"),
          ("«هوذا» is one word in the print; it is parsed as هُوَ + ذَا", "«هوذا» baskıda bitişiktir; هُوَ + ذَا olarak tahlil edildi"),
          ("«بخاتمه» is read with fatḥa on the tāʾ; خَاتِم is also correct", "«بخاتمه» tâ'nın fethasıyla okundu; خَاتِم de doğrudur"),
          ("«أسمعك تذكر»: the verb after the object is parsed as a ḥāl; some make it a second object", "«أسمعك تذكر»: mef'ûlden sonraki fiil hâl sayıldı; ikinci mef'ûl diyen de vardır")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE, V_NEW=V_NEW)
