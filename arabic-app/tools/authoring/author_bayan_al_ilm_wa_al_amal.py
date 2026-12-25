"""Author content/samples/bayan-al-ilm-wa-al-amal — knowledge and deeds (v379-STO).

RECEIVED TEXT, VERBATIM: al-Zamakhsharī, Aṭwāq al-dhahab (Shamela 277), maqāla 1 whole (p. 4), the first sentence of maqāla 75 and maqāla 77 whole
(p. 30); the maqālas between are left out, each gap marked «[…]»: research/sources/bayan-al-ilm-wa-al-amal-src.txt.
Run: python3 tools/authoring/author_bayan_al_ilm_wa_al_amal.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stories379_common import *

SLUG = "bayan-al-ilm-wa-al-amal"
MAN = ("الْمَرْءِ", "the man", "kişi"); YOU = ("الْمُخَاطَبِ", "the one spoken to", "muhâtap"); TWO = ("الْعِلْمِ وَالتَّقْوَى", "knowledge and godfear", "ilim ile takvâ"); WHO = ("مَنْ", "whoever", "«men»")
ARM = ("السِّلَاحِ", "the weapon", "silah"); WORD = ("الْكَلِمَةِ", "the word", "söz")
FAIL_LATE = ("، وَفَاعِلُهُ بَعْدَهُ", "", "")
TITLES = [{"ar": "الْعِلْمُ وَالْعَمَلُ", "en": "Knowledge and Deeds", "tr": "İlim ile Amel"}]
IDHA_L = lambda: tok("إِذَا", "idha", "part", ["idha-shartiyya", "maful-fih"], "ظَرْفٌ لِمَا يُسْتَقْبَلُ مِنَ الزَّمَانِ مُتَضَمِّنٌ مَعْنَى الشَّرْطِ، مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ، وَجَوَابُهُ مَحْذُوفٌ دَلَّ عَلَيْهِ مَا قَبْلَهُ.",
    "«When» — an adverb of future time carrying a condition, built, in the seat of nasb; its answer is left out, shown by what stands before it.", "«-ınca» — şart anlamı taşıyan gelecek zaman zarfı, mebnî, mahallen mansûb; cevabı mahzûftur, öncesi ona delâlet eder.")
def FASL(full, lex, ref, p=None):
    return tok(full, lex, "pron", ["al-mabni-wal-mudmar", "mubtada-khabar"], "ضَمِيرُ فَصْلٍ مَبْنِيٌّ عَلَى الْفَتْحِ لَا مَحَلَّ لَهُ مِنَ الْإِعْرَابِ، يُفِيدُ التَّوْكِيدَ وَالْحَصْرَ (وَقِيلَ: مُبْتَدَأٌ ثَانٍ).", "The pronoun of separation, built on fatḥa; it has no seat and gives force: «it is … that is» (some call it a second mubtadaʾ).",
               "Fasl zamiri, fetha üzere mebnî, mahalli yoktur; te'kîd ve hasr bildirir (ikinci mübtedâ da denmiştir).", punct=p)
BAL = lambda: tok("بَلْ", "bal", "part", ["atf-nasaq"], "حَرْفُ إِضْرَابٍ وَابْتِدَاءٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "«rather, more than that» — the particle of turning, with a new sentence after it.", "«hatta, dahası» — idrâb harfi; sonrasında yeni cümle başlar.")
def LAM_N(full, lex, h, **k): return NOUN(full, lex, "majr", pre=tuple(k.pop("before", ())) + ("li",), note=HG(h), **k)
def RUBBA(full, pre=()):
    return PART(full, "rubba", "حَرْفُ جَرٍّ شَبِيهٌ بِالزَّائِدِ مَبْنِيٌّ عَلَى الْفَتْحِ، يُفِيدُ هُنَا التَّكْثِيرَ.", "رُبَّ «many a …», a jarr letter like the extra ones: it governs, but hangs on nothing.", "«nice» — zâide benzeyen cer harfi; burada çokluk bildirir, bir şeye müteallik olmaz.", ["huruf-jarr"], pre=pre)
RUBBA_N = (" — مَجْرُورٌ لَفْظًا بِـ«رُبَّ» مَرْفُوعٌ مَحَلًّا لِأَنَّهُ مُبْتَدَأٌ", "; in jarr by its form after رُبَّ, in raf' by its seat, for it is the mubtadaʾ", "; «rubbe» ile lafzen mecrûr, mübtedâ olduğu için mahallen merfûdur")
KH_R = (" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ الْمُبْتَدَأِ", "; the clause is the predicate, in the seat of raf'", "; cümle haber olarak mahallen merfû")
LAHU = lambda: PRON_J("لَهُ", "li", "هُ", ("بِمَحْذُوفٍ خَبَرِ «لَا»، وَالْجُمْلَةُ صِلَةُ «مَنْ»", "the omitted predicate of لَا; the clause completes «the one who»", "«lâ»nın mahzûf haberine (cümle «men»in sılasıdır)"), ref=WHO)
MAN_MUB = lambda full, pre: MAN_MAWSUL(full, "فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ", "in the seat of raf' as the mubtadaʾ", "mübtedâ olarak mahallen merfû", pre=pre)
S1 = [
 SEN(1, "Poverty and orphanhood do not bring a man low, when his religion and his knowledge raise him.", "Dini ve ilmi yükselttiğinde, kişiyi yoksulluğu ve yetimliği alçaltmaz.",
 [MA_NAFIYA(), VERB("يَخْفِضُ", "khafada", "u", doer_after=True), NOUN("الْمَرْءَ", "mar", "maful", note=(" — مُقَدَّمٌ عَلَى الْفَاعِلِ", ", placed before the doer", ", fâilden öne alınmıştır")), NOUN("عُدْمُهُ", "udm", "fail", enc="هُ", ref=MAN),
  NOUN("وَيُتْمُهُ", "yutm", "atf", "raf", of=("عُدْمُهُ", "his poverty", "udmuhû"), enc="هُ", ref=MAN, pre=("wa",), p="،"),
  IDHA_L(), VERB("رَفَعَهُ", "rafaa", "m", enc="هُ", encref=MAN, doer_after=True, cl=IDHA_SHART), NOUN("دِينُهُ", "din", "fail", enc="هُ", ref=MAN), NOUN("وَعِلْمُهُ", "ilm", "atf", "raf", of=("دِينُهُ", "his religion", "dînühû"), enc="هُ", ref=MAN, pre=("wa",), p=".")]),
 SEN(2, "And his wealth and his people do not raise him, when his sinning and his ignorance bring him low.", "Günahkârlığı ve cahilliği alçalttığında da, onu malı ve ailesi yükseltmez.",
 [LA_NAFIYA(pre=("wa",)), VERB("يَرْفَعُهُ", "rafaa", "u", enc="هُ", encref=MAN, doer_after=True), NOUN("مَالُهُ", "mal", "fail", enc="هُ", ref=MAN), NOUN("وَأَهْلُهُ", "ahl", "atf", "raf", of=("مَالُهُ", "his wealth", "mâlühû"), enc="هُ", ref=MAN, pre=("wa",), p="،"),
  IDHA_L(), VERB("خَفَضَهُ", "khafada", "m", enc="هُ", encref=MAN, doer_after=True, cl=IDHA_SHART), NOUN("فُجُورُهُ", "fujur", "fail", enc="هُ", ref=MAN), NOUN("وَجَهْلُهُ", "jahl", "atf", "raf", of=("فُجُورُهُ", "his sinning", "fücûruhû"), enc="هُ", ref=MAN, pre=("wa",), p=".")]),
 SEN(3, "Knowledge is the father; no, it mends what is torn better than a father.", "İlim babadır; hatta yırtığı (babadan) daha iyi onarır.",
 [NOUN("الْعِلْمُ", "ilm", "mubt"), FASL("هُوَ", "huwa", None), NOUN("الْأَبُ", "ab", "khabar", p="،"), BAL(), HUWA("هُوَ", ref=("الْعِلْمِ", "knowledge", "ilim")), LAM_N("لِلثَّأْيِ", "thay", hg("أَرْأَبُ", "mends better", "«er'eb»e")), NOUN("أَرْأَبُ", "arab-mend", "khabar", dipt="wasf", p=".")]),
 SEN(4, "And godfear is the mother; no, she presses closer to the breast.", "Takvâ da annedir; hatta bağrına (anneden) daha çok basar.",
 [NOUN("وَالتَّقْوَى", "taqwa", "mubt", sign="maq", pre=("wa",)), FASL("هِيَ", "hiya", None), NOUN("الْأُمُّ", "umm", "khabar", p="،"), BAL(), ANTA("هِيَ", "hiya", ("التَّقْوَى", "godfear", "takvâ")),
  PREPT("إِلَى", "ila", hg("أَضَمُّ", "presses closer", "«edamm»a")), NOUN("اللَّبَانِ", "laban-ant", "majr", by="إِلَى"), NOUN("أَضَمُّ", "adamm", "khabar", dipt="wasf", p=".")]),
 SEN(5, "So guard yourself in the stronghold of the two, and tighten your hands on their stirrup;", "Öyleyse nefsini bu ikisinin korunağında koru ve üzengilerine sımsıkı sarıl;",
 [VERB("فَأَحْرِزْ", "ahraza", "amr", g=["imperative-amr"], form="form-iv-verbs", pre=("fa-fas",)), NOUN("نَفْسَكَ", "nafs", "maful", enc="كَ", ref=YOU), PREPT("فِي", "fi", hg("أَحْرِزْ", "guard", "«ahriz»e")), NOUN("حِرْزِهِمَا", "hirz", "majr", by="فِي", enc="هِمَا", ref=TWO, p="،"),
  VERB("وَاشْدُدْ", "shadda", "amr", g=["imperative-amr", "doubled-verbs"], pre=("wa",)), NOUN("يَدَيْكَ", "yad", "maful", sign="du", enc="كَ", ref=YOU), NOUN("بِغَرْزِهِمَا", "gharz-stirrup", "majr", pre=("bi",), enc="هِمَا", ref=TWO, note=HG(hg("اشْدُدْ", "tighten", "«üşdüd»e")), p=".")]),
 SEN(6, "God will water you with a pouring favour and give you a good life.", "Allah sana bol yağmur gibi bir nimet içirir ve seni hoş bir hayatla yaşatır.",
 [VERB("يَسْقِكَ", "saqa-water", "uj-talab", g=["naqis-verbs"], enc="كَ", encref=YOU, doer_after=True), ALLAH("اللَّهُ", "فَاعِلٌ مَرْفُوعٌ بِالضَّمَّةِ", "the doer, in raf'", "fâil, merfû", ["fail"]), NOUN("نِعْمَةً", "nima", "maful2"), NOUN("صَيِّبَةً", "sayyib", "naat", "nasb", of=("نِعْمَةً", "a favour", "ni'meten"), p="،"),
  VERB("وَيُحْيِكَ", "ahya", "uj-talab", g=["naqis-verbs"], form="form-iv-verbs", enc="كَ", encref=YOU, hid="هُوَ", ref=("اللَّهِ", "God", "Allah"), pre=("wa",)), NOUN("حَيَاةً", "hayat", "mm"), NOUN("طَيِّبَةً", "tayyib-good", "naat", "nasb", of=("حَيَاةً", "a life", "hayâten"), p=GAP)]),
 SEN(7, "Many a weapon says to its bearer, «Put me down», and many a word says to its speaker, «Leave me».", "Nice silah vardır, taşıyanına «beni bırak» der; nice söz vardır, sahibine «beni terk et» der.",
 [RUBBA("رُبَّ"), NOUN("سِلَاحٍ", "silah", "majr", by="رُبَّ", note=RUBBA_N), VERB("يَقُولُ", "qala", "u", g=["hollow-verbs"], hid="هُوَ", ref=ARM, cl=KH_R), LAM_N("لِحَامِلِهِ", "hamil", hg("يَقُولُ", "says", "«yekūlü»ye"), enc="هِ", ref=ARM),
  VERB("ضَعْنِي", "wadaa", "amr", g=["imperative-amr", "mithal-verbs"], enc="نِي", encref=ARM, cl=MAQUL, p="،"),
  RUBBA("وَرُبَّ", pre=("wa",)), NOUN("كَلِمَةٍ", "kalima", "majr", by="رُبَّ", note=RUBBA_N), VERB("تَقُولُ", "qala", "u", g=["hollow-verbs"], hid="هِيَ", ref=WORD, cl=KH_R), LAM_N("لِصَاحِبِهَا", "sahib", hg("تَقُولُ", "says", "«tekūlü»ye"), enc="هَا", ref=WORD),
  VERB("دَعْنِي", "wadaa-let", "amr", g=["imperative-amr", "mithal-verbs"], enc="نِي", encref=WORD, cl=MAQUL, p=GAP)]),
 SEN(8, "Knowledge is to the one who acts as the builder's line is to the builder, and deeds are to the one who knows as the well-rope is to the drawer of water.", "Amel eden için ilim, duvarcının çırpı ipi gibidir; ilim sahibi için amel de su çekenin kuyu ipi gibidir.",
 [NOUN("الْعِلْمُ", "ilm", "mubt"), LAM_N("لِلْعَامِلِ", "amil", KHM("حَالٍ مِنَ «الْعِلْمِ»", "ḥāl of «knowledge»", "«el-ilm»in hâline")), KAF_N("كَالْمِطْمَرِ", "mitmar", KHM("خَبَرِ «الْعِلْمُ»", "predicate of «knowledge»", "«el-ilm»in haberine")), LAM_N("لِلْبَانِي", "bani", KHM("حَالٍ مِنَ «الْمِطْمَرِ»", "ḥāl of «the plumb line»", "«el-mitmar»ın hâline"), sign="manq", p="،"),
  NOUN("وَالْعَمَلُ", "amal-work", "mubt", pre=("wa",)), LAM_N("لِلْعَالِمِ", "alim-scholar", KHM("حَالٍ مِنَ «الْعَمَلِ»", "ḥāl of «deeds»", "«el-amel»in hâline")), KAF_N("كَالرِّشَاءِ", "risha", KHM("خَبَرِ «الْعَمَلُ»", "predicate of «deeds»", "«el-amel»in haberine")), LAM_N("لِلسَّانِي", "sani-drawer", KHM("حَالٍ مِنَ «الرِّشَاءِ»", "ḥāl of «the well-rope»", "«er-rişâ»nın hâline"), sign="manq", p=".")]),
 SEN(9, "He who has no builder's line, his building does not stand even;", "Çırpı ipi olmayanın yapısı düzgün olmaz;",
 [MAN_MUB("وَمَنْ", ("wa",)), LA_JINS(), ISM_LA("مِطْمَرَ", "mitmar"), LAHU(), LAM_J(), VERB("يَسْتَوِ", "istawa", "uj-ilal", g=["naqis-verbs"], form="form-viii-verbs", doer_after=True, cl=KH_R), NOUN("بِنَاؤُهُ", "bina", "fail", enc="هُ", ref=WHO, p="،")]),
 SEN(10, "and he who has no well-rope, his thirsty ones do not drink their fill.", "kuyu ipi olmayanın susuzları da kanmaz.",
 [MAN_MUB("وَمَنْ", ("wa",)), LA_JINS(), ISM_LA("رِشَاءَ", "risha"), LAHU(), LAM_J(), VERB("يَرْتَوِ", "irtawa", "uj-ilal", g=["naqis-verbs"], form="form-viii-verbs", doer_after=True, cl=KH_R), NOUN("ظِمَاؤُهُ", "zima", "fail", enc="هُ", ref=WHO, p=".")]),
 SEN(11, "So whoever wants to be the complete man, let him be the one who knows and acts.", "Öyleyse kâmil insan olmak isteyen, ilmiyle amel eden âlim olsun.",
 [MAN_SH("فَمَنْ", pre=("fa",)), VERB("أَرَادَ", "arada", "ms", g=["hollow-verbs"], form="form-iv-verbs", hid="هُوَ", ref=WHO), AN_M(("فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«أَرَادَ»", "in the seat of nasb as the object of «wants»", "«erâde»nin mef'ûlü olarak mahallen mansûb")),
  KANA("يَكُونَ", "us", ism=("هُوَ", WHO)), NOUN("الْكَامِلَ", "kamil", "khk", p="،"),
  LIYAKUN("فَلْيَكُنِ", WHO, cl=ADD(("، وَحُرِّكَ بِالْكَسْرِ لِالْتِقَاءِ السَّاكِنَيْنِ", ", moved by a kasra because two quiescents meet", ", iki sâkin karşılaştığı için kesre almıştır"), JAWAB_MAN())), NOUN("الْعَالِمَ", "alim-scholar", "khk"), NOUN("الْعَامِلَ", "amil", "naat", "nasb", of=("الْعَالِمَ", "the one who knows", "el-âlim"), p=".")]),
]
NEW = {
 "udm": NN("عُدْم", "ع د م", "want, poverty (also عُدُم, عَدَم)", "yoksulluk (عُدُم, عَدَم da denir)", level=5),
 "fujur": NN("فُجُور", "ف ج ر", "open sinning, wickedness", "fücur, açıkça günah işleme", level=4),
 "thay": NN("ثَأْي", "ث أ ي", "a tear, a split seam; a breach between people", "yırtık, sökük; insanlar arasındaki bozukluk", level=6),
 "arab-mend": NN("أَرْأَب", "ر أ ب", "better at mending (elative; رَأَبَ: to mend a break)", "daha iyi onaran (ism-i tafdîl; رَأَبَ: kırığı onarmak)", level=6),
 "adamm": NN("أَضَمّ", "ض م م", "pressing closer, embracing more (elative of ضَمَّ)", "daha çok bağrına basan (ضَمَّ'den ism-i tafdîl)", level=5),
 "ahraza": NV("أَحْرَزَ", "ح ر ز", "IV", "to keep safe, to guard", "korumak, muhafaza altına almak", level=5),
 "gharz-stirrup": NN("غَرْز", "غ ر ز", "the leather stirrup of a camel's saddle; اُشْدُدْ يَدَيْكَ بِغَرْزِهِ: hold fast to him", "devenin deri üzengisi; اُشْدُدْ يَدَيْكَ بِغَرْزِهِ: ona sımsıkı tutun", level=6),
 "sayyib": NN("صَيِّب", "ص و ب", "pouring (of rain, of a cloud)", "bol bol yağan (yağmur, bulut)", level=5),
 "mitmar": NN("مِطْمَر", "ط م ر", "the builder's line, by which he keeps his wall straight", "duvarcının çırpı ipi", level=6),
 "bani": NN("بَانٍ", "ب ن ي", "a builder (ism fāʿil of بَنَى; الْبَانِي)", "bina eden, yapı ustası (بَنَى'nın ism-i fâili)", level=3),
 "risha": NN("رِشَاء", "ر ش و", "the rope of a well bucket", "kuyu kovasının ipi", level=5),
 "sani-drawer": NN("سَانٍ", "س ن و", "one who draws water (سَنَا يَسْنُو; السَّانِي)", "su çeken (سَنَا يَسْنُو)", level=6),
 "irtawa": NV("اِرْتَوَى", "ر و ي", "VIII", "to drink one's fill", "suya kanmak", level=5),
 "zima": NN("ظِمَاء", "ظ م أ", "thirsty ones (plural of ظَمْآن)", "susuzlar (ظَمْآن'ın çoğulu)", level=5),
}
V_NEW = {"ahraza": LIKE("ahraqa", [("ق", "ز")], masdar="إِحْرَاز", ismFail="مُحْرِز", ismMaful="مُحْرَز", majhulMazi="أُحْرِزَ", majhulMudari="يُحْرَزُ", note="أَحْرَزَ الشَّيْءَ يُحْرِزُهُ: جَعَلَهُ فِي حِرْزٍ."),
         "irtawa": LIKE("istawa", [("س", "ر")], masdar="اِرْتِوَاء", ismFail="مُرْتَوٍ", ismMaful=None, note="لَفِيفٌ مَقْرُونٌ مِنْ بَابِ الِافْتِعَالِ، لَازِمٌ: اِرْتَوَى مِنَ الْمَاءِ: شَرِبَ حَتَّى ذَهَبَ عَطَشُهُ.")}
GLOSS_HERE = {"laban-ant": ("the breast, the chest", "bağır, göğüs"), "shadda": ("to tighten, to hold fast", "sıkmak, sıkıca tutmak"), "hirz": ("a safe place, a stronghold", "korunak, sığınak"), "istawa": ("to be even, straight", "düzgün, doğru olmak"),
              "amil": ("one who acts (on what he knows)", "(bildiğiyle) amel eden")}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 4, TITLES[0],
    {"ar": "أَبٌ وَأُمٌّ، وَخَيْطٌ وَحَبْلٌ", "en": "A father and a mother, a line and a rope", "tr": "Bir baba, bir anne; bir ip, bir halat"},
    "atwaq", ("ص ٤ وَص ٣٠ (صَفْحَتَا الشَّامِلَةِ ٣ وَ٢٩)", "p. 4 and p. 30 (Shamela pp. 3 and 29)", "s. 4 ve s. 30 (Şâmile s. 3 ve 29)"),
    ("الْمَقَالَةُ الْأُولَى كَامِلَةً، ثُمَّ الْجُمْلَةُ الْأُولَى مِنَ الْمَقَالَةِ ٧٥، ثُمَّ الْمَقَالَةُ ٧٧ كَامِلَةً، وَبَيْنَهَا «[…]»", "maqāla 1 whole, then the first sentence of maqāla 75, then maqāla 77 whole; each gap between them is marked «[…]» in the text, and the three do not follow one another in the book", "birinci makalenin tamamı, sonra 75. makalenin ilk cümlesi, sonra 77. makalenin tamamı; aralarındaki boşluklar metinde «[…]» ile gösterildi, bu üçü kitapta art arda gelmez"),
    left=("", "maqālas 2–74 and 76, the rest of 75, and the titles over the maqālas, which are not the author's", "2–74. ve 76. makaleler, 75. makalenin devamı ve müellife ait olmayan makale başlıkları"),
    hoca=[("«إلى اللبان أضم» read اللَّبَان (the breast), with أَضَمّ «presses closer»; اللِّبَان (suckling) is also possible", "«إلى اللبان أضم» اللَّبَان (göğüs) okundu, أَضَمّ «daha çok basar» ile uyumludur; اللِّبَان (emzirme) de mümkündür"),
          ("«المطمر» vowelled مِطْمَر, the builder's line; «الساني» the drawer of water, from سَنَا يَسْنُو", "«المطمر» مِطْمَر (çırpı ipi) harekelendi; «الساني» su çeken, سَنَا يَسْنُو'dan"),
          ("«ظماؤه» read ظِمَاؤُهُ (his thirsty ones); ظَمَاؤُهُ (his thirst) is said too, though of thirst one says that it is quenched, not that it drinks its fill", "«ظماؤه» ظِمَاؤُهُ (susuzları) okundu; ظَمَاؤُهُ (susuzluğu) da denmiştir"),
          ("«ويحيك حياة طيبة» echoes al-Naḥl 16:97 inside the author's own sentence; it is not given as a quotation", "«ويحيك حياة طيبة» müellifin kendi cümlesi içinde en-Nahl 16:97'ye telmihtir; iktibas olarak verilmedi"),
          ("«يَسْقِكَ … وَيُحْيِكَ» in jazm as the answer of the two commands, as the print's letters show", "«يَسْقِكَ … وَيُحْيِكَ» baskının harflerinin gösterdiği gibi iki emrin cevabı olarak meczûmdur")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE, V_NEW=V_NEW)
