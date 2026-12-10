"""Author content/samples/tabaqat-ata-yunsitu — «كَأَنِّي لَمْ أَسْمَعْهُ», the shelf «مِنَ الطَّبَقَاتِ الْكُبْرَى» (v371-A).

RECEIVED TEXT: Ibn Saʿd, al-Ṭabaqāt al-kubrā (ed. ʿAṭā; Shamela 1686), the Successors, ʿAṭāʾ ibn Abī Rabāḥ's entry, vol. 6 p. 21 (Shamela p. 1953):
Muʿādh ibn Saʿīd's khabar whole, isnād included, with ʿAmr ibn ʿĀṣim's coda on Ibn al-Mubārak — «أخبرنا عمرو بن عاصم الكلابي» … «فأسمعه منه.».
Imported verbatim in v371-I. The exact passage: research/sources/tabaqat-ata-yunsitu-src.txt. No correction. Every vowel is ours.
Run: python3 tools/authoring/author_tabaqat_ata_yunsitu.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from imports371_common import *

SLUG = "tabaqat-ata-yunsitu"
AT = ("عَطَاءٍ", "ʿAṭāʾ", "Atâ")
AM = ("عَمْرِو بْنِ عَاصِمٍ", "ʿAmr ibn ʿĀṣim", "Amr b. Âsım")
MH = ("مَهْدِيٍّ", "Mahdī", "Mehdî")
MU = ("مُعَاذٍ", "Muʿādh", "Muâz")
RJ1 = ("الرَّجُلِ الْمُحَدِّثِ", "the man relating", "anlatan adam")
HDT = ("الْحَدِيثِ", "the ḥadīth", "hadis")
IM = ("ابْنِ الْمُبَارَكِ", "Ibn al-Mubārak", "İbnü'l-Mübârek")
TITLES = [{"ar": "كَأَنِّي لَمْ أَسْمَعْهُ", "en": "As if I had never heard it", "tr": "Sanki hiç duymamışım gibi"}]
S1 = [
 SEN(1, "ʿAmr ibn ʿĀṣim al-Kilābī told us; he said: Mahdī ibn Maymūn told me; he said: Muʿādh ibn Saʿīd al-Aʿwar told me; he said:",
     "Bize Amr b. Âsım el-Kilâbî haber verdi; dedi ki: Bana Mehdî b. Meymûn anlattı; dedi ki: Bana Muâz b. Saîd el-A'ver anlattı; dedi ki:",
 [ISNAD_AKHBARANA(note=(" — وَالْقَائِلُ ابْنُ سَعْدٍ", " — Ibn Saʿd speaking", " — söyleyen İbn Sa'd")),
  NAME("عَمْرُو", "amr-name", "fail", note=NT), BN("raf", ("عَمْرُو", "ʿAmr", "Amr")), NAME("عَاصِمٍ", "asim-name", "mi"),
  NOUN("الْكِلَابِيُّ", "kilabi", "naat", "raf", of=("عَمْرُو", "ʿAmr", "Amr"), note=(" — نِسْبَةٌ إِلَى بَنِي كِلَابٍ", " — a nisba to the Banū Kilāb", " — Benî Kilâb'a nisbet")),
  QALA_HID(AM), HADDATHANI(), NAME("مَهْدِيُّ", "mahdi-name", "fail", note=NT), BN("raf", ("مَهْدِيُّ", "Mahdī", "Mehdî")), NAME("مَيْمُونٍ", "maymun", "mi"),
  QALA_HID(MH), HADDATHANI(), NAME("مُعَاذُ", "muadh", "fail", note=NT), BN("raf", ("مُعَاذُ", "Muʿādh", "Muâz")), NAME("سَعِيدٍ", "said-name", "mi"),
  NOUN("الْأَعْوَرُ", "awar", "naat", "raf", of=("مُعَاذُ", "Muʿādh", "Muâz"), note=(" — لَقَبٌ", " — a by-name", " — lakap")),
  QALA_HID(MU)]),
 SEN(2, "We were with ʿAṭāʾ; a man related a ḥadīth, and another man broke in on him;",
     "Atâ'nın yanındaydık; bir adam bir hadis anlattı, başka bir adam da onun sözünü kesip itiraz etti;",
 [KUNNA(),
  NOUN("عِنْدَ", "inda", "zarf", mudaf=True, note=(" — ظَرْفُ مَكَانٍ مُتَعَلِّقٌ بِمَحْذُوفٍ خَبَرِ كَانَ", " — an adverb of place hanging on kāna's omitted predicate", " — kâne'nin mahzûf haberine müteallik mekân zarfı")),
  NAME("عَطَاءٍ", "ata-name", "mi", p="،"),
  VERB("فَحَدَّثَ", "haddatha", "m", form="form-ii-verbs", doer_after=True, pre=("fa",)), NOUN("رَجُلٌ", "rajul", "fail"),
  NOUN("بِحَدِيثٍ", "hadith", "majr", pre=("bi",), note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«حَدَّثَ»", " — the phrase hangs on «related»", " — câr-mecrûr «haddese»ye müteallik"), p="،"),
  VERB("فَاعْتَرَضَهُ", "itarada", "m", form="form-viii-verbs", enc="هُ", encref=RJ1, doer_after=True, pre=("fa",)), NOUN("رَجُلٌ", "rajul", "fail", p="؛")]),
 SEN(3, "ʿAṭāʾ grew angry and said: What manners are these?",
     "Atâ öfkelendi ve dedi ki: Bu ne ahlâk?",
 [VERB("فَغَضِبَ", "ghadiba", "m", doer_after=True, pre=("fa",)), NAME("عَطَاءٌ", "ata-name", "fail", p="،"),
  QALA_HID(AT, pre=("fa",)), MA_Q(),
  HADHIHI("فِي مَحَلِّ رَفْعٍ خَبَرٌ", "in the seat of raf' as the khabar", "mahallen merfû haber"),
  NOUN("الْأَخْلَاقُ", "khuluq", "badal", "raf", of=("هٰذِهِ", "these", "bu"), note=(" — جَمْعُ خُلُقٍ، وَالِاسْتِفْهَامُ لِلْإِنْكَارِ", " — plural of خُلُق; the question reproaches", " — hulk'un çoğulu; soru inkâr içindir"), p="؟")]),
 SEN(4, "What natures are these?",
     "Bu ne tabiat?",
 [MA_Q(), HADHIHI("فِي مَحَلِّ رَفْعٍ خَبَرٌ", "in the seat of raf' as the khabar", "mahallen merfû haber"),
  NOUN("الطِّبَاعُ", "tab-nature", "badal", "raf", of=("هٰذِهِ", "these", "bu"), note=(" — جَمْعُ طَبْعٍ", " — plural of طَبْع", " — tab'ın çoğulu"), p="؟")]),
 SEN(5, "By God, a man will relate a ḥadīth — and I know it better than he does —",
     "Vallahi adam bir hadis anlatır — ben onu ondan daha iyi bilirim —",
 [WALLAHI(),
  PART("إِنَّ", "inna", "حَرْفُ تَوْكِيدٍ وَنَصْبٍ مُشَبَّهٌ بِالْفِعْلِ مَبْنِيٌّ عَلَى الْفَتْحِ — وَالْجُمْلَةُ جَوَابُ الْقَسَمِ لَا مَحَلَّ لَهَا.", "إِنَّ «indeed», which puts its noun in nasb — the sentence answers the oath and has no seat.",
       "«İnne» te'kîd ve nasb harfi — cümle kasemin cevabıdır, mahalli yoktur.", ["inna-wa-akhawatuha", "huruf-al-qasam-fil-kafiya"]),
  NOUN("الرَّجُلَ", "rajul", "isminna"),
  VERB("لَيُحَدِّثُ", "haddatha", "u", form="form-ii-verbs", hid="هُوَ", ref=("الرَّجُلِ", "the man", "adam"), pre=("la-muz",), cl=KH_INNA_CL),
  NOUN("بِالْحَدِيثِ", "hadith", "majr", pre=("bi",), note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«يُحَدِّثُ»", " — the phrase hangs on «relates»", " — câr-mecrûr «yuhaddisu»ya müteallik")),
  PART("لَأَنَا", "ana", "اللَّامُ لَامُ الِابْتِدَاءِ لِلتَّوْكِيدِ، وَأَنَا ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ.",
       "The lam of the opening, for emphasis; «I», a detached pronoun, the mubtadaʾ in the seat of raf'.", "İbtidâ lâmı, te'kîd için; «ene» munfasıl zamir, mahallen merfû mübtedâ.", ["mubtada-khabar"], pre=("la-ibt",), pos="pron"),
  NOUN("أَعْلَمُ", "alam-tafdil", "khabar", g=["ism-tafdil"], note=(" — اسْمُ تَفْضِيلٍ، وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ مِنْ فَاعِلِ «يُحَدِّثُ»، رَابِطُهَا الضَّمِيرُ فِي «مِنْهُ»",
       " — an elative; the clause is a ḥāl of the doer of «relates», tied to it by the pronoun in «than he»", " — ism-i tafdîl; cümle «yuhaddisu»nun fâilinden hâl, râbıtı «minhu»daki zamir")),
  PRON_J("بِهِ", "bi", "هِ", H("بِـ«أَعْلَمُ»", "«know better»", "«a'lemu»ya"), ref=HDT),
  PRON_J("مِنْهُ", "min", "هُ", H("بِـ«أَعْلَمُ»", "«better than»", "«a'lemu»ya"), ref=("الرَّجُلِ", "the man", "adam"), p="؛")]),
 SEN(6, "and it may well be that he heard it from me; yet I listen to him and let him see it is as if I had not heard it before.",
     "belki de onu benden işitmiştir; ben de onu dinlerim ve ona, sanki bundan önce hiç duymamışım gibi gösteririm.",
 [SEGLEX(VERB("وَلَعَسَى", "asa-hope", "ma", g=["afal-al-muqaraba", "huruf-al-qasam-fil-kafiya"], pre=("wa", "la"),
       note=(" — فِعْلٌ جَامِدٌ لِلرَّجَاءِ، تَامٌّ هُنَا: الْمَصْدَرُ الْمُؤَوَّلُ مِنْ «أَنْ» وَالْفِعْلِ فَاعِلُهُ", " — a rigid verb of hope, here complete: the maṣdar of «that» and the verb is its doer",
             " — ümit bildiren câmid fiil, burada tâmmdır: «en» ile fiilden oluşan masdar fâilidir")), 1, "lam-qasam"),
  PART("أَنْ", "an-masdariyya", "حَرْفٌ مَصْدَرِيٌّ وَنَصْبٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "أَنْ, the particle that makes a maṣdar and puts the verb in nasb.", "«En» masdar ve nasb harfi.", ["an-masdariyya", "nawasib-wa-jawazim-al-mudari"]),
  VERB("يَكُونَ", "kana", "us", form="kana-wa-akhawatuha", g=["hollow-verbs"], hid="هُوَ", ref=("الرَّجُلِ", "the man", "adam"), note=(" — نَاقِصٌ، وَاسْمُهُ ضَمِيرٌ مُسْتَتِرٌ", " — defective; its noun hidden", " — nâkıs; ismi gizli")),
  VERB("سَمِعَهُ", "samia", "m", enc="هُ", encref=HDT, hid="هُوَ", ref=("الرَّجُلِ", "the man", "adam"), cl=KH_KANA),
  PRON_J("مِنِّي", "min", "ي", H("بِـ«سَمِعَ»", "«heard»", "«semi'a»ya"), ref=AT, role=(" وَالنُّونُ الثَّانِيَةُ لِلْوِقَايَةِ", " (the second nūn guards it)", " (ikinci nûn vikâye içindir)"), p="،"),
  VERB("فَأُنْصِتُ", "ansata", "u", form="form-iv-verbs", hid="أَنَا", ref=AT, pre=("fa",), cl=(" — وَالْجُمْلَةُ مَعْطُوفَةٌ عَلَى جُمْلَةِ «إِنَّ الرَّجُلَ لَيُحَدِّثُ»", "; the clause is conjoined to «a man will relate»", "; cümle «inne'r-racule leyuhaddisu»ya ma'tûftur")),
  PRON_J("إِلَيْهِ", "ila", "هِ", H("بِـ«أُنْصِتُ»", "«listen»", "«unsitu»ya"), ref=("الرَّجُلِ", "the man", "adam")),
  VERB("وَأُرِيهِ", "ara", "uy", form="form-iv-verbs", g=["mahmuz-verbs", "naqis-verbs"], enc="هِ", encref=("الرَّجُلِ", "the man", "adam"), hid="أَنَا", ref=AT, pre=("wa",)),
  PART("كَأَنِّي", "kaanna", "كَأَنَّ حَرْفُ تَشْبِيهٍ وَنَصْبٍ مُشَبَّهٌ بِالْفِعْلِ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ اسْمُهَا — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ.",
       "كَأَنَّ «as if», the verb-like particle of likening; the ya «I» is its noun, in the seat of nasb — the clause is a ḥāl, in the seat of nasb.",
       "«Keenne» teşbih ve nasb harfi; yâ (ben) ismi, mahallen mansûb — cümle hâl, mahallen mansûb.", ["kaanna-lakinna-layta-laalla-fil-kafiya", "al-bariz-al-muttasil"], enc="ي"),
  PART("لَمْ", "lam-jazima", "حَرْفُ نَفْيٍ وَجَزْمٍ وَقَلْبٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "لَمْ, which negates, puts the verb in jazm and turns it to the past.", "«Lem» nefy, cezm ve kalb harfi.", ["jawazim-al-mudari-wal-amr-fil-kafiya"]),
  VERB("أَسْمَعْهُ", "samia", "uj", enc="هُ", encref=HDT, hid="أَنَا", ref=AT, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ كَأَنَّ", "; the clause is the predicate of كَأَنَّ, in the seat of raf'", "; cümle «keenne»nin haberi, mahallen merfû")),
  NOUN("قَبْلَ", "qabla", "zarf", mudaf=True, note=(" — ظَرْفُ زَمَانٍ مُتَعَلِّقٌ بِـ«أَسْمَعْ»", " — an adverb of time hanging on «heard»", " — «esma'»a müteallik zaman zarfı")),
  PART("ذٰلِكَ", "dhalika", "اسْمُ إِشَارَةٍ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ، وَاللَّامُ لِلْبُعْدِ وَالْكَافُ لِلْخِطَابِ.", "A demonstrative «that», built, in the seat of jarr as the second term; the lam marks distance and the kāf address.",
       "İşaret ismi «zâlike», mebnî, mahallen mecrûr muzâfun ileyh; lâm uzaklık, kâf hitap içindir.", ["asma-al-ishara-wa-sighuha"], pos="pron", p=".")]),
 SEN(7, "ʿAmr ibn ʿĀṣim said: I told this ḥadīth to ʿAbd Allāh ibn al-Mubārak,",
     "Amr b. Âsım dedi ki: Bu hadisi Abdullah b. el-Mübârek'e anlattım;",
 [QALA_AFTER(), NAME("عَمْرُو", "amr-name", "fail", note=NT), BN("raf", ("عَمْرُو", "ʿAmr", "Amr")), NAME("عَاصِمٍ", "asim-name", "mi", p=":"),
  VERB("فَحَدَّثْتُ", "haddatha", "mtu", form="form-ii-verbs", pre=("fa",), cl=MAQUL),
  BI_HADHA("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«حَدَّثْتُ»", "; the phrase hangs on «told»", "; câr-mecrûr «haddestu»ya müteallik"),
  NOUN("الْحَدِيثِ", "hadith", "badal", "jarr", of=("هٰذَا", "this", "bu")),
  NOUN("عَبْدَ", "abd", "maful", mudaf=True), ALLAH_MI(), BN("nasb", ("عَبْدَ اللهِ", "ʿAbd Allāh", "Abdullah")), NAME("الْمُبَارَكِ", "mubarak-name", "mi", p="،")]),
 SEN(8, "and he said: I will not take off my sandals until I go to Mahdī and hear it from him.",
     "O da dedi ki: Mehdî'ye gidip onu ondan işitmedikçe ayakkabılarımı çıkarmam.",
 [QALA_HID(IM, pre=("fa",)), LA_NAFIYA(),
  VERB("أَنْزِعُ", "nazaa", "u", hid="أَنَا", ref=IM), NOUN("نَعْلِي", "nal", "maful", sign="ya", enc="ي", ref=IM),
  PART("حَتَّى", "hatta", "حَرْفُ غَايَةٍ وَجَرٍّ، وَبَعْدَهُ «أَنْ» مُضْمَرَةٌ تَنْصِبُ الْمُضَارِعَ — وَالْمَصْدَرُ الْمُؤَوَّلُ مَجْرُورٌ بِـ«حَتَّى»، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«أَنْزِعُ».",
       "حَتَّى «until», a jarr letter with أَنْ understood after it, putting the verb in nasb; the phrase hangs on «take off».", "«Hattâ» gâye ve cer harfi; ardından gizli «en» muzâriyi nasbeder; câr-mecrûr «enzi'u»ya müteallik.",
       ["huruf-jarr", "nawasib-wa-jawazim-al-mudari"], pos="prep"),
  VERB("أَذْهَبَ", "dhahaba", "us", hid="أَنَا", ref=IM, note=(" — مَنْصُوبٌ بِأَنْ مُضْمَرَةٍ بَعْدَ «حَتَّى»", " — in nasb by أَنْ understood after حَتَّى", " — «hattâ»dan sonra gizli «en» ile mansûb")),
  PREPT("إِلَى", "ila", H("بِـ«أَذْهَبَ»", "«go»", "«ezhebe»ye")), NAME("مَهْدِيٍّ", "mahdi-name", "majr", by="إِلَى"),
  VERB("فَأَسْمَعَهُ", "samia", "usatf", enc="هُ", encref=HDT, hid="أَنَا", ref=IM, pre=("fa",)),
  PRON_J("مِنْهُ", "min", "هُ", H("بِـ«أَسْمَعَ»", "«hear»", "«esmea»ya"), ref=MH, p=".")]),
]
CHAPS = [S1]
NEW_GLOSS = {
 "asim-name": NP("عَاصِم", "ʿĀṣim — a man's name (here ʿAmr ibn ʿĀṣim al-Kilābī's father)", "Âsım — erkek adı (burada Amr b. Âsım el-Kilâbî'nin babası)"),
 "kilabi": NN("كِلَابِيّ", "ك ل ب", "of the Banū Kilāb (a nisba)", "Kilâbî (Benî Kilâb'a nisbet)"),
 "mahdi-name": NP("مَهْدِيّ", "Mahdī — a man's name (here Mahdī ibn Maymūn al-Baṣrī)", "Mehdî — erkek adı (burada Mehdî b. Meymûn el-Basrî)"),
 "maymun": NP("مَيْمُون", "Maymūn — a man's name (Mahdī's father)", "Meymûn — erkek adı (Mehdî'nin babası)"),
 "muadh": NP("مُعَاذ", "Muʿādh — a man's name (here Muʿādh ibn Saʿīd al-Aʿwar)", "Muâz — erkek adı (burada Muâz b. Saîd el-A'ver)"),
 "tab-nature": NN("طَبْع", "ط ب ع", "nature, natural disposition (pl. طِبَاع)", "tabiat, yaratılış (çoğ. tıbâ')"),
 "ansata": NV("أَنْصَتَ", "ن ص ت", "IV", "to listen in silence (أَنْصَتَ إِلَيْهِ / لَهُ)", "susup dinlemek"),
}
V_NEW = {"ansata": SG.derived(SG.B4, SG.W4, "ُ", "أَنْصَت", "نْصِت", "أَنْصِت", "إِنْصَات", "مُنْصِت", None, None, None,
                              "لَازِمٌ مِنْ بَابِ الْإِفْعَالِ: أَنْصَتَ إِلَيْهِ يُنْصِتُ إِنْصَاتًا: سَكَتَ مُسْتَمِعًا.")}
GLOSS_HERE = {"said-name": ("Saʿīd — here the father of Muʿādh ibn Saʿīd", "Saîd — burada Muâz b. Saîd'in babası"),
              "ata-name": ("ʿAṭāʾ — here ʿAṭāʾ ibn Abī Rabāḥ, the Meccan Successor (d. 114 AH)", "Atâ — burada Mekkeli tâbiî Atâ b. Ebî Rebâh (ö. 114)"),
              "awar": ("al-Aʿwar — «the one-eyed», a by-name (here of Muʿādh ibn Saʿīd)", "el-A'ver — «tek gözlü», lakap (burada Muâz b. Saîd'in)")}
HOCA = [("«لَأَنَا أَعْلَمُ بِهِ مِنْهُ» — read with the lam of the opening, the clause a ḥāl of the one relating; a fresh sentence under the oath is the other reading; «لِأَنَّا» does not fit the sense",
         "«le-ene a'lemu bihî minhu» — ibtidâ lâmı ile, cümle anlatanın hâli olarak okundu; kasem altında müste'nefe de olabilir; «li-ennâ» mânâya uymaz"),
        ("«وَلَعَسَى» — the lam on the rigid past verb taken as the lam of an understood oath's answer; عَسَى complete, its doer the maṣdar of «أَنْ يَكُونَ»", "«ve le-asâ» — câmid mâzî üzerindeki lâm takdirî kasemin cevap lâmı alındı; «asâ» tâmm, fâili «en yekûne» masdarı"),
        ("«كَأَنِّي لَمْ أَسْمَعْهُ» parsed as a ḥāl after «أُرِيهِ»; a second object of «أُرِي» is also said", "«keennî lem esma'hu» «urîhi»den sonra hâl olarak i'râb edildi; «urî»nin ikinci mef'ûlü de denir"),
        ("the e-text opens with «أخبرنا» with no «قال» before it: kept so", "e-metin önünde «قال» olmadan «أخبرنا» ile başlar: öyle bırakıldı"),
        ("«ما هذه الأخلاق.» — the e-text's full stop set as a question mark", "«ما هذه الأخلاق.» — e-metnin noktası soru işareti yapıldı")]
MANIFEST = manifest_tabaqat(SLUG, 3, {"ar": "كَأَنِّي لَمْ أَسْمَعْهُ", "en": "As If I Had Never Heard It", "tr": "Sanki Hiç Duymamışım Gibi"},
  {"ar": "عَطَاءٌ يُنْصِتُ لِلْمُحَدِّثِ", "en": "ʿAṭāʾ listens to the one relating", "tr": "Atâ anlatanı dinler"}, "tabiun",
  "ʿAṭāʾ ibn Abī Rabāḥ's entry, vol. 6, printed p. 21 (Shamela p. 1953)", "Atâ b. Ebî Rebâh maddesi, cilt 6, matbû s. 21 (Şâmile s. 1953)", "تَرْجَمَةُ عَطَاءِ بْنِ أَبِي رَبَاحٍ، الْجُزْءُ ٦، ص ٢١ (الشَّامِلَةُ ص ١٩٥٣)",
  "Muʿādh ibn Saʿīd's khabar whole with ʿAmr ibn ʿĀṣim's coda, from «أخبرنا عمرو بن عاصم الكلابي» to «فأسمعه منه.»", "Muâz b. Saîd'in haberinin tamamı ve Amr b. Âsım'ın eki, «أخبرنا عمرو بن عاصم الكلابي»den «فأسمعه منه.»ya kadar",
  "خَبَرُ مُعَاذِ بْنِ سَعِيدٍ كُلُّهُ مَعَ زِيَادَةِ عَمْرِو بْنِ عَاصِمٍ", hoca=HOCA)
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW_GLOSS, MANIFEST, GLOSS_HERE, V_NEW=V_NEW)
