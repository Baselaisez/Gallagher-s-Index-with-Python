"""Author content/samples/ilm-hushaym-wa-ibn-asim — two students on the road to Kūfa (night of v380).

RECEIVED TEXT, VERBATIM: al-Khaṭīb al-Baghdādī, al-Riḥla fī ṭalab al-ḥadīth (Shamela 13020), no. 73, pp. 173–175 (Shamela p. 166–168):
research/sources/ilm-hushaym-wa-ibn-asim-src.txt.
Run: python3 tools/authoring/author_ilm_hushaym_wa_ibn_asim.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from ilm380_common import *

SLUG = "ilm-hushaym-wa-ibn-asim"
ALI = ("عَلِيِّ بْنِ عَاصِمٍ", "ʿAlī ibn ʿĀṣim", "Ali b. Âsım"); HU = ("هُشَيْمٍ", "Hushaym", "Hüşeym"); MET = ("الرَّجُلِ", "the man he met", "karşılaştığı adam")
US = ("عَلِيٍّ وَهُشَيْمٍ", "ʿAlī and Hushaym", "Ali ile Hüşeym"); SH = ("الشَّيْخِ", "the old man", "yaşlı adam"); IK = ("عِكْرِمَةَ", "ʿIkrima", "İkrime"); PPL = ("النَّاسِ", "the people there", "oradakiler")
KU = ("الْكُوفَةِ", "Kūfa", "Kûfe"); THOUS = ("الْآلَافِ", "the thousands", "binler"); IA = ("ابْنِ عَبَّاسٍ", "Ibn ʿAbbās", "İbn Abbas"); WHO = ("«مَنْ»", "«one who»", "«men»"); WHAT = ("«مَا»", "«what»", "«mâ»")
DEAD = ("الشَّيْخِ مَنْصُورٍ", "the shaykh Manṣūr", "Şeyh Mansûr")
TITLES = [{"ar": "هُشَيْمٌ وَابْنُ عَاصِمٍ فِي الطَّرِيقِ إِلَى الْكُوفَةِ", "en": "Hushaym and Ibn ʿĀṣim on the Road to Kūfa", "tr": "Hüşeym ile İbn Âsım Kûfe Yolunda"}]
def QULTU(pre=(), p=":", after=False):
    return VERB("فَقُلْتُ" if pre else "قُلْتُ", "qala", "mtu", g=["hollow-verbs"], pre=pre, cl=QALA_W, p=p)
def TAWSI(ar="", en="", tr=""):
    return (" (عَلَى التَّوَسُّعِ، وَقِيلَ: ظَرْفُ مَكَانٍ)", " (by extension; some call it an adverb of place)", " (genişletme yoluyla; mekân zarfı diyen de vardır)")
def AN_J(seat): return AN_M(seat)
S1 = [
 SEN(1, "I set out from Wāsiṭ for Kūfa, Hushaym and I, to meet Manṣūr.", "Hüşeym'le ben, Mansûr'la görüşmek için Vâsıt'tan Kûfe'ye yola çıktık.",
 [VERB("خَرَجْتُ", "kharaja", "mtu"), PREPT("مِنْ", "min", hg("خَرَجْتُ", "set out", "«haractü»ye")), NAME("وَاسِطٍ", "wasit-city", "majr", by="مِنْ"), PREPT("إِلَى", "ila", hg("خَرَجْتُ", "set out", "«haractü»ye")), NAME("الْكُوفَةِ", "kufa", "majr", by="إِلَى"),
  PART("أَنَا", "ana", "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ تَوْكِيدٌ لِلتَّاءِ فِي «خَرَجْتُ» — أُكِّدَتْ بِهِ لِيُعْطَفَ عَلَيْهَا.", "A detached pronoun, built, in the seat of raf': it repeats the ta of «I set out», so that another name can be joined to it.",
       "Munfasıl zamir, mebnî, mahallen merfû; «haractü»deki tâyı te'kîd eder ki ona atıf yapılabilsin.", ["tawkid", "al-tawkid-al-lafzi-wal-manawi"], pos="pron"),
  NAME("وَهُشَيْمٌ", "hushaym", "atf", "raf", pre=("wa",), note=(" — عَلَى التَّاءِ فِي «خَرَجْتُ»", " — that is, to the ta «I»", " — yani «ben» anlamındaki tâya")),
  VERB("لِنَلْقَى", "laqiya", "uslama", g=["naqis-verbs", "lam-taleel"], hid="نَحْنُ", ref=US, pre=("li-taleel",), cl=(" — وَاللَّامُ وَالْمَصْدَرُ الْمُؤَوَّلُ مُتَعَلِّقَانِ بِـ«خَرَجْتُ»", "; the lam and the maṣdar hang on «set out»", "; lâm ile masdar «haractü»ye müteallik")),
  NAME("مَنْصُورًا", "mansur-name", "maful", p=".")]),
 SEN(2, "When I had left Wāsiṭ, I travelled some farsakhs.", "Vâsıt'tan çıkınca birkaç fersah yol aldım.",
 [LAMMA(), VERB("خَرَجْتُ", "kharaja", "mtu", cl=LAMMA_SHART), PREPT("مِنْ", "min", hg("خَرَجْتُ", "left", "«haractü»ye")), NAME("وَاسِطٍ", "wasit-city", "majr", by="مِنْ", p="،"),
  VERB("سِرْتُ", "sara-travel", "mtu", g=["hollow-verbs"], cl=JAWAB_LAMMA), NOUN("فَرَاسِخَ", "farsakh", "zarf", "nasb", dipt="muntaha", g=["jam-taksir", "mamnu-min-sarf"], note=(" — نَائِبٌ عَنْ ظَرْفِ الْمَكَانِ", " — a measure of distance in place of an adverb of place", " — mekân zarfı yerine geçen mesafe ölçüsü"), p=".")]),
 SEN(3, "There met me either Abū Muʿāwiya or someone else.", "Karşıma ya Ebû Muâviye ya da başka biri çıktı.",
 [VERB("لَقِيَنِي", "laqiya", "m", g=["naqis-verbs"], enc="نِي", encref=ALI, note=("، وَالنُّونُ لِلْوِقَايَةِ، وَالْفَاعِلُ بَعْدَهُ", "; the nūn guards the verb's ending; its doer follows", "; nûn vikâye içindir; fâili sonra gelir")), IMMA(),
  NAME("أَبُو", "ab", "fail", sign="5", mudaf=True), NAME("مُعَاوِيَةَ", "abu-muawiya", "mi", dipt="tanith", g=["mamnu-min-sarf"]),
  IMMA(pre=("wa",)), NOUN("غَيْرُهُ", "ghayr", "atf", "raf", enc="هُ", ref=("أَبِي مُعَاوِيَةَ", "Abū Muʿāwiya", "Ebû Muâviye"), p=".")]),
 SEN(4, "I said: «Where are you going?»", "«Nereye gidiyorsun?» dedim.",
 [QULTU(pre=("fa",)), PART("أَيْنَ", "ayna", "اسْمُ اسْتِفْهَامٍ عَنِ الْمَكَانِ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ مُقَدَّمٌ لِـ«تُرِيدُ».", "A question noun of place «where?», built on fatḥa, in the seat of nasb: the object of «want», placed first.",
       "Mekân soran soru ismi «eyne», fetha üzere mebnî, «türîdü»nün öne alınmış mef'ûlü, mahallen mansûb.", ["al-istifham"], pos="pron"), VERB("تُرِيدُ", "arada", "u", form="form-iv-verbs", g=["hollow-verbs"], hid="أَنْتَ", ref=MET, p="؟", cl=MAQUL)]),
 SEN(5, "He said: «I am working to pay a debt I owe.»", "«Borcumu ödemek için koşturuyorum» dedi.",
 [QALA_HID(MET), VERB("أَسْعَى", "saa-verb", "ua", g=["naqis-verbs"], hid="أَنَا", ref=MET, cl=MAQUL), PREPT("فِي", "fi", hg("أَسْعَى", "am working", "«es'â»ya")), NOUN("دَيْنٍ", "dayn", "majr", by="فِي"),
  PRON_J("عَلَيَّ", "ala", "يَّ", KHM("نَعْتٍ لِـ«دَيْنٍ»", "adjective of «debt»", "«deyn»in na'tına"), MET, p=".")]),
 SEN(6, "He said: So I said: «Come back with me;", "Dedi ki: Ben de «Benimle geri dön» dedim,",
 [QALA_HID(ALI), QULTU(pre=("fa",)), VERB("ارْجِعْ", "rajaa", "amr", g=["imperative-amr"], cl=MAQUL),
  NOUN("مَعِي", "maa", "zarf", "nasb", sign="ya", enc="ي", ref=ALI, note=(" — مُتَعَلِّقٌ بِـ«ارْجِعْ»", " — it hangs on «come back»", " — «irci'»a müteallik"), p="،")]),
 SEN(7, "I have four thousand dirhams, and will give you two thousand of them.»", "«bende dört bin dirhem var; iki binini sana veririm.»",
 [INNA_P("فَإِنَّ", "inna", pre=("fa-tal",)), NOUN("عِنْدِي", "inda", "zarf", "nasb", sign="ya", enc="ي", ref=ALI, note=(" — مُتَعَلِّقٌ بِمَحْذُوفٍ خَبَرِ إِنَّ مُقَدَّمٍ", " — it hangs on the omitted predicate of إِنَّ, placed first", " — inne'nin öne alınmış mahzûf haberine müteallik")),
  NOUN("أَرْبَعَةَ", "arbaa", "isminnam", mudaf=True, g=["asma-al-adad-fil-kafiya"]), NOUN("آلَافِ", "alf", "mi", mudaf=True, g=["jam-taksir"]), NOUN("دِرْهَمٍ", "dirham", "mi", p="،"),
  FIRST_OBJ(VERB("أُعْطِيكَ", "aata", "uy", form="form-iv-verbs", g=["naqis-verbs", "mafulayn"], enc="كَ", encref=MET, hid="أَنَا", ref=ALI, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ نَعْتٌ لِـ«أَرْبَعَةَ»", "; the clause is an adjective of «four», in the seat of nasb", "; cümle «erbaa»nın na'tı, mahallen mansûb"))),
  PRON_J("مِنْهَا", "min", "هَا", hg("أُعْطِي", "give", "«u'tî»ye"), THOUS), NOUN("أَلْفَيْنِ", "alf", "maful2", sign="du", g=["al-muthanna"], p=".")]),
 SEN(8, "So I went back and gave him two thousand;", "Böylece geri döndüm ve ona iki bin verdim;",
 [VERB("فَرَجَعْتُ", "rajaa", "mtu", pre=("fa",)), FIRST_OBJ(VERB("فَأَعْطَيْتُهُ", "aata", "mtu", form="form-iv-verbs", g=["naqis-verbs", "mafulayn"], enc="هُ", encref=MET, pre=("fa",))), NOUN("أَلْفَيْنِ", "alf", "maful2", sign="du", g=["al-muthanna"], p="،")]),
 SEN(9, "then I set out. Hushaym entered Kūfa in the early morning, and I entered it in the evening.", "sonra yola çıktım. Hüşeym Kûfe'ye sabahleyin girdi, ben ise akşamleyin girdim.",
 [THUMMA(), VERB("خَرَجْتُ", "kharaja", "mtu", p="،"), VERB("فَدَخَلَ", "dakhala", "m", doer_after=True, pre=("fa",)), NAME("هُشَيْمٌ", "hushaym", "fail"), NAME("الْكُوفَةَ", "kufa", "maful", note=TAWSI()),
  NOUN("بِالْغَدَاةِ", "ghadat", "majr", pre=("bi",), note=HG(hg("دَخَلَ", "entered", "«dahale»ye")), p="،"),
  VERB("وَدَخَلْتُهَا", "dakhala", "mtu", enc="هَا", encref=KU, pre=("wa",)), NOUN("بِالْعَشِيِّ", "ashiyy", "majr", pre=("bi",), note=HG(hg("دَخَلْتُ", "entered", "«dehaltü»ye")), p=".")]),
 SEN(10, "Hushaym went and heard forty ḥadīths from Manṣūr.", "Hüşeym gidip Mansûr'dan kırk hadis dinledi.",
 [VERB("فَذَهَبَ", "dhahaba", "m", doer_after=True, pre=("fa",)), NAME("هُشَيْمٌ", "hushaym", "fail"), VERB("فَسَمِعَ", "samia", "m", hid="هُوَ", ref=HU, pre=("fa",)),
  PREPT("مِنْ", "min", hg("سَمِعَ", "heard", "«semia»ya")), NAME("مَنْصُورٍ", "mansur-name", "majr", by="مِنْ"), NOUN("أَرْبَعِينَ", "arbaun", "maful", sign="bn", g=["asma-al-adad-fil-kafiya"]), NOUN("حَدِيثًا", "hadith", "tamyiz", p="،")]),
 SEN(11, "As for me, I went to the bath-house.", "Ben ise hamama girdim.",
 [VERB("وَدَخَلْتُ", "dakhala", "mtu", pre=("wa",)), PART("أَنَا", "ana", "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ تَوْكِيدٌ لِلتَّاءِ فِي «دَخَلْتُ».", "A detached pronoun, built, in the seat of raf': it stresses the ta of «I went in».", "Munfasıl zamir, mebnî, mahallen merfû; «dehaltü»deki tâyı te'kîd eder.", ["tawkid", "al-tawkid-al-lafzi-wal-manawi"], pos="pron"),
  NOUN("الْحَمَّامَ", "hammam-bath", "maful", note=TAWSI(), p=".")]),
 SEN(12, "When morning came I went and came to Manṣūr's door — and there was a funeral!", "Sabah olunca gittim, Mansûr'un kapısına vardım; bir de baktım ki bir cenaze!",
 [LAMMA(), VERB("أَصْبَحْتُ", "asbaha", "mtu", form="form-iv-verbs", note=(" — وَهُوَ تَامٌّ بِمَعْنَى «دَخَلْتُ فِي الصَّبَاحِ»", " — complete here: «I came into the morning»", " — burada tam fiildir: «sabaha girdim»"), cl=LAMMA_SHART), VERB("مَضَيْتُ", "mada", "mtu", g=["naqis-verbs"], cl=JAWAB_LAMMA, p="،"),
  VERB("فَأَتَيْتُ", "ata", "mtu", g=["naqis-verbs", "mahmuz-verbs"], pre=("fa",)), NOUN("بَابَ", "bab", "maful", mudaf=True), NAME("مَنْصُورٍ", "mansur-name", "mi", p="،"),
  FA_IDHA(), NOUN("جَنَازَةٌ", "janaza", "mubt", note=(" — وَالْخَبَرُ مَحْذُوفٌ تَقْدِيرُهُ: حَاضِرَةٌ", " — its khabar is left out: «(is there)»", " — haberi mahzûftur: «(hazır)»"), g=["hadhf-wa-taqdir"], p="!")]),
 SEN(13, "I said: «What is this?» They said: «The funeral of Manṣūr.»", "«Bu nedir?» dedim. «Mansûr'un cenazesi» dediler.",
 [QULTU(pre=("fa",)), MA_Q(), HADHIHI("فِي مَحَلِّ رَفْعٍ خَبَرٌ", "in the seat of raf' as the khabar", "mahallen merfû haber", p="؟"), QALU(PPL),
  NOUN("جَنَازَةُ", "janaza", "khmh", mudaf=True, note=(" — تَقْدِيرُهُ: هَذِهِ", " — understood: «this is»", " — takdiri: «hâzihî»"), g=["hadhf-wa-taqdir"]), NAME("مَنْصُورٍ", "mansur-name", "mi", p=".")]),
 SEN(14, "So I sat down weeping.", "Oturup ağlamaya koyuldum.",
 [VERB("فَقَعَدْتُ", "qaada", "mtu", pre=("fa",)), VERB("أَبْكِي", "baka", "uy", g=["naqis-verbs"], hid="أَنَا", ref=ALI, cl=HALCL, p=".")]),
 SEN(15, "An old man there said to me: «Young man, what makes you weep?»", "Orada yaşlı bir adam bana: «Delikanlı, seni ağlatan nedir?» dedi.",
 [VERB("فَقَالَ", "qala", "m", g=["hollow-verbs"], doer_after=True, pre=("fa",), cl=(" — وَالنِّدَاءُ وَمَا بَعْدَهُ فِي مَحَلِّ نَصْبٍ مَقُولُ الْقَوْلِ", "; the call and what follows it are what is said, in the seat of nasb", "; nidâ ile sonrası mekūlü'l-kavl, mahallen mansûb")), PRON_J("لِي", "li", "ي", hg("قَالَ", "said", "«kāle»ye"), ALI), NOUN("شَيْخٌ", "shaykh", "fail"),
  PART("هُنَاكَ", "hunaka", "اسْمُ إِشَارَةٍ لِلْمَكَانِ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ عَلَى الظَّرْفِيَّةِ، مُتَعَلِّقٌ بِمَحْذُوفٍ نَعْتٍ لِـ«شَيْخٌ»، وَالْكَافُ حَرْفُ خِطَابٍ.", "A demonstrative of place, «there», built, in the seat of nasb as an adverb; it hangs on an omitted adjective of «old man»; the kaf is a letter of address.",
       "Mekân için işaret ismi «orada», mebnî, zarf olarak mahallen mansûb; «şeyhun»un mahzûf na'tına müteallik; kâf hitap harfidir.", ["maful-fih", "asma-al-ishara-wa-sighuha"], pos="noun", p=":"),
  YA(), tok("فَتَى", "fata-youth", "noun", ["vocative-munada", "ism-maqsur-manqus"], "مُنَادًى نَكِرَةٌ مَقْصُودَةٌ مَبْنِيٌّ عَلَى الضَّمِّ الْمُقَدَّرِ عَلَى الْأَلِفِ لِلتَّعَذُّرِ فِي مَحَلِّ نَصْبٍ.", "Called — an indefinite noun meant for one youth, built on a ḍamma estimated on the alif, in the seat of nasb.", "Münâdâ — belli birine yönelen nekre, elif üzerinde takdîrî damme üzere mebnî, mahallen mansûb.", punct="،"),
  MA_Q(), VERB("يُبْكِيكَ", "abka-weep", "uy", form="form-iv-verbs", g=["naqis-verbs"], enc="كَ", encref=ALI, hid="هُوَ", ref=WHAT, cl=KH_MUB_CL, p="؟")]),
 SEN(16, "He said: I said: «I came to hear from this shaykh, and he has died.»", "Dedi ki: «Bu şeyhten hadis dinlemeye geldim, oysa vefat etmiş» dedim.",
 [QALA_HID(ALI), QULTU(), VERB("قَدِمْتُ", "qadima", "mtu", cl=MAQUL), PREPT("عَلَى", "ala", hg("قَدِمْتُ", "came", "«kadimtü»ye")), AN_M(("فِي مَحَلِّ جَرٍّ بِـ«عَلَى»", "in the seat of jarr after عَلَى", "«alâ» ile mahallen mecrûr")),
  VERB("أَسْمَعَ", "samia", "us", hid="أَنَا", ref=ALI), PREPT("مِنْ", "min", hg("أَسْمَعَ", "hear", "«esmea»ya")), HADHA("فِي مَحَلِّ جَرٍّ بِـ«مِنْ»", "in the seat of jarr after مِنْ", "«min» ile mahallen mecrûr"), NOUN("الشَّيْخِ", "shaykh", "badal", "jarr", of=("هَذَا", "this", "hâzâ"), p="،"),
  PART("وَقَدْ", "qad", "حَرْفُ تَحْقِيقٍ مَبْنِيٌّ عَلَى السُّكُونِ — وَالْجُمْلَةُ بَعْدَهُ فِي مَحَلِّ نَصْبٍ حَالٌ.", "قَدْ, the particle of assurance; the clause after it is a ḥāl, in the seat of nasb.", "«Kad» tahkîk harfi; sonraki cümle hâl olarak mahallen mansûb.", ["qad-harf", "al-hal-jumla-wa-rabituha"], pre=("wa-hal",)),
  VERB("مَاتَ", "mata-die", "m", g=["hollow-verbs"], hid="هُوَ", ref=DEAD, p=".")]),
 SEN(17, "He said: «Then shall I lead you to one who was at the wedding of this man's mother?»", "«Öyleyse seni, bunun anasının düğününde bulunmuş birine götüreyim mi?» dedi.",
 [QALA_HID(SH), VERB("فَأَدُلُّكَ", "dalla", "u", g=["doubled-verbs"], enc="كَ", encref=ALI, hid="أَنَا", ref=SH, pre=("fa-fas",), note=(" — وَالْكَلَامُ اسْتِفْهَامٌ حُذِفَتْ هَمْزَتُهُ", " — it is a question whose hamza is left out", " — hemzesi düşürülmüş bir sorudur"), cl=MAQUL),
  PREPT("عَلَى", "ala", hg("أَدُلُّ", "lead", "«edüllü»ye")), PART("مَنْ", "man", "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ بِـ«عَلَى».", "«one who», a relative, built on sukūn, in the seat of jarr after عَلَى.", "«Men» ism-i mevsûl, sükûn üzere mebnî, «alâ» ile mahallen mecrûr.", ["ism-mawsul"], pos="pron"),
  VERB("شَهِدَ", "shahida", "m", hid="هُوَ", ref=WHO, cl=SILA_), NOUN("عُرْسَ", "urs", "maful", mudaf=True), NOUN("أُمِّ", "umm", "mi", mudaf=True), ISHARA_T("ذَا", "dha", "فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ", "in the seat of jarr, the second term", "mahallen mecrûr muzâfun ileyh", p="؟")]),
 SEN(18, "I said: «Yes.»", "«Evet» dedim.",
 [QULTU(), PART("نَعَمْ", "naam", "حَرْفُ جَوَابٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا مَحَلَّ لَهُ مِنَ الْإِعْرَابِ.", "نَعَمْ «yes», a particle of answer, built, with no seat.", "«Neam» cevap harfi, mebnî, mahalli yoktur.", ["al-istifham"], p=".")]),
 SEN(19, "He said: «Write: ʿIkrima told me, from Ibn ʿAbbās.»", "«Yaz: Bana İkrime, İbn Abbas'tan rivayet etti» dedi.",
 [QALA_HID(SH), VERB("اكْتُبْ", "kataba", "amr", g=["imperative-amr"], cl=MAQUL, p=":"),
  VERB("حَدَّثَنِي", "haddatha", "m", form="form-ii-verbs", enc="نِي", encref=SH, note=("، وَالنُّونُ لِلْوِقَايَةِ، وَالْفَاعِلُ بَعْدَهُ", "; the nūn guards the verb's ending; its doer follows", "; nûn vikâye içindir; fâili sonra gelir"), cl=(" — وَالْجُمْلَةُ مَحْكِيَّةٌ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«اكْتُبْ»", "; the sentence, quoted as it is, is the object of «write», in the seat of nasb", "; cümle aynen hikâye edilmiş, «üktüb»ün mef'ûlün bihi olarak mahallen mansûb")),
  NAME("عِكْرِمَةُ", "ikrima", "fail", dipt="tanith", g=["mamnu-min-sarf"]), AN("عَنِ", hg("حَدَّثَ", "told", "«haddese»ye")), NOUN("ابْنِ", "ibn", "majr", by="عَنْ", mudaf=True), NAME("عَبَّاسٍ", "abbas-name", "mi", p=".")]),
 SEN(20, "He said: So I kept writing from him for a month.", "Dedi ki: Böylece bir ay boyunca ondan yazıp durdum.",
 [QALA_HID(ALI), X("فَجَعَلْتُ", "jaala", "verb", ["afal-al-muqaraba", "kana-wa-akhawatuha"], "الْفَاءُ عَاطِفَةٌ، وَجَعَلْتُ فِعْلٌ مَاضٍ نَاقِصٌ مِنْ أَفْعَالِ الشُّرُوعِ مَبْنِيٌّ عَلَى السُّكُونِ لِاتِّصَالِهِ بِالتَّاءِ، وَالتَّاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ رَفْعٍ اسْمُهُ.",
      "The fa conjoins; «I began» — an incomplete past verb of beginning, built on sukūn; the ta («I») is its noun, in the seat of raf'.", "Fâ atıf; başlama fiillerinden nâkıs mâzî, sükûn üzere mebnî; tâ (ben) ismi, mahallen merfû.", pre=("fa",)),
  VERB("أَكْتُبُ", "kataba", "u", hid="أَنَا", ref=ALI, cl=KH_FIL), PRON_J("عَنْهُ", "an", "هُ", hg("أَكْتُبُ", "writing", "«ektübü»ye"), SH), NOUN("شَهْرًا", "shahr", "zarf", "nasb", note=(" — ظَرْفُ زَمَانٍ مُتَعَلِّقٌ بِـ«أَكْتُبُ»", " — an adverb of time; it hangs on «writing»", " — zaman zarfı; «ektübü»ye müteallik"), p=".")]),
 SEN(21, "I said to him: «Who are you, God have mercy on you?»", "Ona: «Allah sana rahmet etsin, sen kimsin?» dedim.",
 [QULTU(pre=("fa",), p=None), PRON_J("لَهُ", "li", "هُ", hg("قُلْتُ", "said", "«kultü»ye"), SH, p=":"), MAN_Q(("خَبَرٌ مُقَدَّمٌ", "the khabar, placed first", "öne alınmış haber")),
  ANTA("أَنْتَ", "anta", SH, extra=(" — وَهُوَ مُؤَخَّرٌ عَنْ خَبَرِهِ", "; it is placed after its khabar", "; haberinden sonraya bırakılmıştır")), VERB("رَحِمَكَ", "rahima", "m", doer_after=True, enc="كَ", encref=SH, cl=(" — وَالْجُمْلَةُ دُعَائِيَّةٌ لَا مَحَلَّ لَهَا مِنَ الْإِعْرَابِ", "; the clause is a prayer and has no seat", "; cümle duadır, i'râbdan mahalli yoktur")), ALLAH_FAIL(p="؟")]),
 SEN(22, "He said: «You have been writing from me for a month, and you do not know me?", "«Bir aydır benden yazıyorsun da beni tanımadın mı?» dedi,",
 [QALA_HID(SH), ANTA("أَنْتَ", "anta", ALI), VERB("تَكْتُبُ", "kataba", "u", hid="أَنْتَ", ref=ALI, cl=KH_MUB_CL), PRON_J("عَنِّي", "an", "ي", hg("تَكْتُبُ", "writing", "«tektübü»ye"), SH),
  PART("مُنْذُ", "mundhu", "حَرْفُ جَرٍّ مَبْنِيٌّ عَلَى الضَّمِّ، وَهُوَ مَعَ الْمُدَّةِ الْمَعْدُودَةِ لِابْتِدَاءِ الْغَايَةِ وَانْتِهَائِهَا، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«تَكْتُبُ».", "مُنْذُ «for, since», a jarr letter built on ḍamma; with a counted stretch of time, as here, it covers it from start to end; the phrase hangs on «writing».", "«Münzü» («-dır») cer harfi, damme üzere mebnî; burada olduğu gibi belirli bir süreyle gelince o süreyi başından sonuna bildirir; câr-mecrûr «tektübü»ye müteallik.", ["huruf-jarr-nawadir", "huruf-jarr"], pos="prep"),
  NOUN("شَهْرٍ", "shahr", "majr", by="مُنْذُ"), LAM_J(), VERB("تَعْرِفْنِي", "arafa", "uj", enc="نِي", encref=SH, hid="أَنْتَ", ref=ALI, note=WIQAYA, cl=HALCL, p="؟")]),
 SEN(23, "I am Ḥuṣayn ibn ʿAbd al-Raḥmān.", "«Ben Husayn b. Abdurrahman'ım.",
 [ANTA("أَنَا", "ana", SH), NAME("حُصَيْنُ", "husayn-rawi", "khabar", note=(" — وَحُذِفَ تَنْوِينُهُ لِوَصْفِهِ بِـ«ابْنٍ» مُضَافٍ إِلَى عَلَمٍ", " — it loses its tanwin because «son of (a name)» describes it", " — «falan oğlu» ile vasıflandığı için tenvini düşer")), *IBN_BN("raf", "عَبْدِ", "abd", ("حُصَيْنُ", "Ḥuṣayn", "Husayn"), mudaf=True), NAME("الرَّحْمَنِ", "rahman", "mi", p="،")]),
 SEN(24, "Nothing stood between me and meeting Ibn ʿAbbās but seven dirhams, or nine dirhams.", "İbn Abbas'la karşılaşmama yalnız yedi dirhem, yahut dokuz dirhem engel oldu.",
 [MA_NAFIYA(pre=("wa",)), KANA("كَانَ", "m", ("هُوَ", ("الْمَانِعِ الْمَفْهُومِ مِنَ الْكَلَامِ", "the hindrance, understood from the sentence", "sözden anlaşılan engel"))),
  NOUN("بَيْنِي", "bayna", "zarf", "nasb", sign="ya", enc="ي", ref=SH, note=(" — ظَرْفُ مَكَانٍ مُتَعَلِّقٌ بِمَحْذُوفٍ حَالٍ مِنِ اسْمِ كَانَ", " — an adverb of place; it hangs on an omitted ḥāl of kāna's noun", " — mekân zarfı; kâne'nin isminden mahzûf hâle müteallik")),
  NOUN("وَبَيْنَ", "bayna", "atf", "nasb", mudaf=True, pre=("wa",)), AN_M(("فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ", "in the seat of jarr, the second term after «between»", "mahallen mecrûr muzâfun ileyh")),
  VERB("أَلْقَى", "laqiya", "usay", g=["naqis-verbs"], hid="أَنَا", ref=SH), NOUN("ابْنَ", "ibn", "maful", mudaf=True), NAME("عَبَّاسٍ", "abbas-name", "mi"),
  PART("إِلَّا", "illa", "حَرْفُ اسْتِثْنَاءٍ مُلْغًى يُفِيدُ الْحَصْرَ، مَبْنِيٌّ عَلَى السُّكُونِ.", "إِلَّا «but, only» after a denial: it restricts and governs nothing.", "«İllâ» nefiyden sonra hasr bildirir, amel etmez.", ["istithna", "istithna-mufarragh"]),
  NOUN("سَبْعَةَ", "saba-seven", "khk", mudaf=True, g=["asma-al-adad-fil-kafiya"]), NOUN("دَرَاهِمَ", "dirham", "mi", dipt="muntaha", g=["jam-taksir", "mamnu-min-sarf"]),
  PART("أَوْ", "aw", "حَرْفُ عَطْفٍ يُفِيدُ الشَّكَّ مَبْنِيٌّ عَلَى السُّكُونِ.", "أَوْ «or» conjoins; here it shows doubt.", "«Ev» atıf harfi; burada şüphe bildirir.", ["aw-imma-am-la-bal-lakin-fil-kafiya"], pos="conj"),
  NOUN("تِسْعَةَ", "tisa", "atf", "nasb", mudaf=True, g=["asma-al-adad-fil-kafiya"]), NOUN("دَرَاهِمَ", "dirham", "mi", dipt="muntaha", g=["jam-taksir", "mamnu-min-sarf"], p=".")]),
 SEN(25, "So ʿIkrima used to hear from him, then come and tell me.»", "İkrime ondan dinler, sonra gelip bana rivayet ederdi.»",
 [KANA("فَكَانَ", "m", "after", pre=("fa",)), NAME("عِكْرِمَةُ", "ikrima", "ismk", dipt="tanith", g=["mamnu-min-sarf"]), VERB("يَسْمَعُ", "samia", "u", hid="هُوَ", ref=IK, cl=KH_KANA), PRON_J("مِنْهُ", "min", "هُ", hg("يَسْمَعُ", "hear", "«yesmau»ya"), IA, p="،"),
  THUMMA(), VERB("يَجِيءُ", "jaa", "u", g=["hollow-verbs", "mahmuz-verbs"], hid="هُوَ", ref=IK, cl=ATF_CL), VERB("فَيُحَدِّثُنِي", "haddatha", "u", form="form-ii-verbs", enc="نِي", encref=SH, hid="هُوَ", ref=IK, note=WIQAYA, pre=("fa",), p=".")]),
]
NEW = {
 "hushaym": NP("هُشَيْم", "Hushaym — Hushaym ibn Bashīr of Wāsiṭ (d. 183 AH), who became a great scholar of ḥadīth", "Hüşeym — Vâsıtlı Hüşeym b. Beşîr (ö. 183), sonradan büyük bir hadis âlimi oldu", level=3),
 "ikrima": NP("عِكْرِمَة", "ʿIkrima — the freedman and pupil of Ibn ʿAbbās (d. c. 105 AH)", "İkrime — İbn Abbas'ın azatlısı ve talebesi (ö. 105 civarı)", level=3),
 "husayn-rawi": NP("حُصَيْن", "Ḥuṣayn — Ḥuṣayn ibn ʿAbd al-Raḥmān of Kūfa (d. 136 AH), a teacher of ḥadīth", "Husayn — Kûfeli Husayn b. Abdurrahman (ö. 136), hadis hocası", level=3),
 "abu-muawiya": NP("مُعَاوِيَة", "Muʿāwiya — a man's name; Abū Muʿāwiya: «the father of Muʿāwiya», the name one traveller went by", "Muâviye — erkek adı; Ebû Muâviye: «Muâviye'nin babası», bir yolcunun künyesi", level=3),
 "hammam-bath": NN("حَمَّام", "ح م م", "a public bath-house", "hamam", level=2, plural="حَمَّامَات"),
 "abka-weep": NV("أَبْكَى", "ب ك ي", "IV", "to make (someone) weep", "ağlatmak", level=3),
}
V_NEW = {
 "abka-weep": SG.derived_naqis(SG.B4 + " — نَاقِصٌ", SG.W4, "ُ", "أَبْكَ", "بْك", "i", "أَبْك", "إِبْكَاء", "مُبْكٍ", "مُبْكًى", "أُبْكِيَ", "يُبْكَى", "أَبْكَاهُ الْأَمْرُ يُبْكِيهِ: جَعَلَهُ يَبْكِي."),
}
GLOSS_HERE = {"dha": ("this (without the ha of هَذَا)", "bu (هَذَا'nın hâ'sız hâli)"), "shahida": ("to be present at; to bear witness", "hazır bulunmak; tanık olmak"), "mada": ("to go on one's way; to pass", "yürüyüp gitmek; geçmek"), "bab": ("a door", "kapı"), "ayna": ("where?, where to?", "nerede?, nereye?"), "jaa": ("to come", "gelmek"), "arada": ("to want; to be making for (a place)", "istemek; (bir yere) gitmek istemek"), "mansur-name": ("Manṣūr — here Manṣūr ibn al-Muʿtamir of Kūfa (d. 132 AH), a famous teacher of ḥadīth", "Mansûr — burada Kûfeli Mansûr b. el-Mu'temir (ö. 132), meşhur hadis hocası"),
              "abbas-name": ("ʿAbbās — a man's name; Ibn ʿAbbās is the Prophet's cousin and the great teacher of the Qurʾān", "Abbas — erkek adı; İbn Abbas, Peygamber'in amcasının oğlu ve Kur'an'ın büyük hocası"),
              "saa-verb": ("to run about, to work (for: فِي)", "koşturmak, çalışmak (için: فِي)"), "farsakh": ("a farsakh — about three miles", "fersah — yaklaşık üç mil"),
              "dalla": ("to lead, to show (someone) to", "götürmek, göstermek (-e: عَلَى)"), "sara-travel": ("to travel, to go along", "yol almak, gitmek"), "shaykh": ("an old man; a teacher", "yaşlı adam; hoca, şeyh")}
CHAPS = [S1]
CHANGED = [("مِنَ", "مِنْ"), ("جَنَازَةَ", "جَنَازَةُ"), ("تُكْتَبُ", "تَكْتُبُ")]
WIT = ("«الْجَامِعُ لِأَخْلَاقِ الرَّاوِي» لِلْخَطِيبِ نَفْسِهِ ٢: ٢٤٣–٢٤٤، رَقْمُ ١٧٣٩", "the same tale in al-Khaṭīb's own al-Jāmiʿ li-akhlāq al-rāwī 2:243–244, no. 1739", "aynı hikâye, Hatîb'in kendi eseri el-Câmi' li-ahlâki'r-râvî 2:243–244, no. 1739")
MANIFEST = manifest376(SLUG, 3, TITLES[0],
    {"ar": "تَأَخَّرَ يَوْمًا فَفَاتَهُ شَيْخٌ وَوَجَدَ شَيْخًا آخَرَ", "en": "ʿAlī ibn ʿĀṣim came one day too late — and found another teacher", "tr": "Ali b. Âsım bir gün geç kaldı ve başka bir hoca buldu"},
    "rihla", ("رَقْمُ ٧٣، ص ١٧٣–١٧٥ (صَفَحَاتُ الشَّامِلَةِ ١٦٦–١٦٨)", "no. 73, p. 173–175 (Shamela p. 166–168)", "no. 73, s. 173–175 (Şâmile s. 166–168)"),
    ("مِنْ «خَرَجْتُ مِنْ وَاسِطٍ» إِلَى «ثُمَّ يَجِيءُ فَيُحَدِّثُنِي»", "the whole report, from «خرجت من واسط» to «ثم يجيء فيحدثني»", "«خرجت من واسط»tan «ثم يجيء فيحدثني»ye kadar haberin tamamı"),
    vow="full", changed=CHANGED, witness=WIT,
    left=("قَبْلَهُ إِسْنَادُهُ: «أنبا القاضي أبو بكر أحمد بن الحسن الحرشي …» إِلَى قَوْلِهِ «سمعت علي بن عاصم يقول»", "before it stands its chain, «أنبا القاضي أبو بكر أحمد بن الحسن الحرشي …», ending «سمعت علي بن عاصم يقول»: the speaker is ʿAlī ibn ʿĀṣim of Wāsiṭ (d. 201 AH). Two footnote marks of the editor are left out",
          "öncesinde isnadı durur: «أنبا القاضي أبو بكر أحمد بن الحسن الحرشي …», sonu «سمعت علي بن عاصم يقول»: konuşan Vâsıtlı Ali b. Âsım'dır (ö. 201). Muhakkikin iki dipnot işareti alınmadı"),
    extra=("وَهُوَ خَبَرٌ مِنْ سِيَرِ الْعُلَمَاءِ لَا حَدِيثٌ نَبَوِيٌّ، وَفِي إِسْنَادِهِ ضَعْفٌ. وَالشَّاهِدُ عَلَى الْحَرَكَاتِ الثَّلَاثِ: " + WIT[0] + ". وَزِيدَتْ حَرَكَةُ الذَّالِ فِي «هَذِهِ». ", "It is an anecdote of scholars' lives, not a Prophetic ḥadīth, and its chain is weak (through al-Khaḍir ibn Abān). The witness for the three changed vowels is " + WIT[1] + ". «هَذه» is printed without the vowel of its dhāl; the kasra is ours. Who Manṣūr, Ḥuṣayn and Hushaym are is told by us in the word list. ",
           "Bu, âlimlerin hayatından bir haberdir, nebevî hadis değildir; isnadı da zayıftır (Hadır b. Ebân sebebiyle). Değişen üç harekenin şâhidi: " + WIT[2] + ". «هَذه»nin zâl harfi baskıda harekesizdir; kesresi bizdendir. Mansûr, Husayn ve Hüşeym'in kim oldukları sözlükte bizim açıklamamızdır. "),
    hoca=[("«إِلَّا سَبْعَةَ دَرَاهِمَ» is kept in nasb, as printed, and read as the predicate of كَانَ with its noun understood («the hindrance»); al-Jāmiʿ words it «إلا أن يكون عندي سبعة دراهم»", "«إِلَّا سَبْعَةَ دَرَاهِمَ» basıldığı gibi nasb ile bırakıldı ve ismi sözden anlaşılan («engel») كَانَ'nin haberi sayıldı; el-Câmi'in lafzı: «إلا أن يكون عندي سبعة دراهم»"),
          ("what the seven or nine dirhams were for is not said in the text: the wording of al-Jāmiʿ suggests the money for the journey, the editor of al-Riḥla explains it otherwise; the translation leaves it open", "yedi veya dokuz dirhemin ne için olduğu metinde söylenmez: el-Câmi'in lafzı yol parasını düşündürür, er-Rihle'nin muhakkiki başka açıklar; tercüme ucunu açık bırakır"),
          ("«فَأَدُلُّكَ عَلَى مَنْ شَهِدَ عُرْسَ أُمِّ ذَا» is read as a question with its hamza left out, since the answer is «yes», and al-Jāmiʿ prints it with a question mark; it means: a man older than the dead shaykh", "«فَأَدُلُّكَ عَلَى مَنْ شَهِدَ عُرْسَ أُمِّ ذَا» cevabı «evet» olduğu ve el-Câmi'de soru işaretiyle basıldığı için hemzesi düşmüş soru sayıldı; kastı: ölen şeyhten daha yaşlı biri"),
          ("«لَقِيَنِي» is taken as a new sentence after «سِرْتُ فَرَاسِخَ»; it could also be the answer of لَمَّا with «سِرْتُ» joined to what precedes", "«لَقِيَنِي», «سِرْتُ فَرَاسِخَ»tan sonra yeni cümle sayıldı; لَمَّا'nın cevabı da olabilir"),
          ("«أَيْنَ تُرِيدُ»: أَيْنَ is taken as the object of «تُرِيدُ», placed first, as in «tabaqat-abu-bakr-fi-al-suq»; many take it as an adverb of place (ẓarf), the object left out", "«أَيْنَ تُرِيدُ»: أَيْنَ, «tabaqat-abu-bakr-fi-al-suq» hikâyesinde olduğu gibi «تُرِيدُ»nün öne alınmış mef'ûlü sayıldı; mef'ûl hazfedilmiş sayılıp zarf-ı mekân diyenler de çoktur")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE, V_NEW=V_NEW, CHANGED=CHANGED)
