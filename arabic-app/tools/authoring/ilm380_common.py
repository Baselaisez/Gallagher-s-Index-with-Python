"""ilm380_common — three short tales, each ONE received passage cut from a classical book:

  ilm-al-qubbara-wa-al-khisal   al-Damīrī (d. 808), Ḥayāt al-ḥayawān 2:327        the lark and her three sayings
  ilm-hushaym-wa-ibn-asim       al-Khaṭīb al-Baghdādī (d. 463), al-Riḥla p. 173–175   two students on the road to Kūfa
  ilm-ibn-abbas-ala-al-bab      Ibn ʿAbd al-Barr (d. 463), Jāmiʿ bayān al-ʿilm 1:365–366   the student asleep at a teacher's door

The kit is v376-STO's (stories376_common.py), untouched: the span guard, the vowels guard and the owner's four spelling rules are its own. Added here:
the three books, this batch's slugs, the sign «ﷺ» read as its words (the package writes them out, as the shelf does), and the few wordings the tales
need. Sources: research/sources/ilm-*-src.txt.
"""
import stories376_common as _k
from stories376_common import *            # noqa: F401,F403
from stories376_common import _ns, ROOT, VK
from tabaqat_common import PRE_TXT
from stories365_common import THUMMA, FA_IDHA      # noqa: F401

SLUGS380 = ("ilm-al-qubbara-wa-al-khisal", "ilm-hushaym-wa-ibn-asim", "ilm-ibn-abbas-ala-al-bab")
_k.SLUGS376 = tuple(_k.SLUGS376) + SLUGS380; _ns["SLUGS376"] = _k.SLUGS376

_span0 = _k.span_text
def _span(slug):
    """the saved span, the one sign «ﷺ» read as the four words it stands for (the printed-page mark ⦗n⦘ is not a word)"""
    return _span0(slug).replace("ﷺ", " صلى الله عليه وسلم ")
_k.span_text = _span

_k.BOOK.update({
 "damiri": ("«حَيَاةُ الْحَيَوَانِ الْكُبْرَى» لِكَمَالِ الدِّينِ مُحَمَّدِ بْنِ مُوسَى الدَّمِيرِيِّ (ت ٨٠٨ هـ)، دَارُ الْكُتُبِ الْعِلْمِيَّةِ، بَيْرُوتُ، ط ٢، ١٤٢٤ هـ (الشَّامِلَةُ ١٠٦٦٤)",
            "«Ḥayāt al-ḥayawān al-kubrā» (The Life of Animals) by Kamāl al-Dīn Muḥammad ibn Mūsā al-Damīrī (d. 808 AH), Dār al-Kutub al-ʿIlmiyya, Beirut, 2nd ed. 1424 AH, 2 vols (Shamela book 10664)",
            "Kemâleddin Muhammed b. Mûsâ ed-Demîrî'nin (ö. 808) «Hayâtü'l-hayevâni'l-kübrâ» (Hayvanların Hayatı) adlı eseri, Dârü'l-Kütübi'l-İlmiyye, Beyrut, 2. bs., 1424, 2 cilt (Şâmile kitap 10664)"),
 "rihla": ("«الرِّحْلَةُ فِي طَلَبِ الْحَدِيثِ» لِأَبِي بَكْرٍ أَحْمَدَ بْنِ عَلِيٍّ الْخَطِيبِ الْبَغْدَادِيِّ (ت ٤٦٣ هـ)، بِتَحْقِيقِ نُورِ الدِّينِ عِتْرٍ، ط ١، ١٣٩٥ هـ / ١٩٧٥ م (الشَّامِلَةُ ١٣٠٢٠)",
           "«al-Riḥla fī ṭalab al-ḥadīth» (Travelling in Search of Ḥadīth) by Abū Bakr Aḥmad ibn ʿAlī al-Khaṭīb al-Baghdādī (d. 463 AH), ed. Nūr al-Dīn ʿItr, 1st ed. 1395 AH / 1975 (Shamela book 13020)",
           "Ebû Bekr Ahmed b. Ali el-Hatîb el-Bağdâdî'nin (ö. 463) «er-Rihle fî talebi'l-hadîs» (Hadis Uğruna Yolculuk) adlı eseri, thk. Nûreddin Itr, 1. bs., 1395 / 1975 (Şâmile kitap 13020)"),
 "jamibayan": ("«جَامِعُ بَيَانِ الْعِلْمِ وَفَضْلِهِ» لِأَبِي عُمَرَ يُوسُفَ بْنِ عَبْدِ اللَّهِ ابْنِ عَبْدِ الْبَرِّ (ت ٤٦٣ هـ)، بِتَحْقِيقِ أَبِي الْأَشْبَالِ الزُّهَيْرِيِّ، دَارُ ابْنِ الْجَوْزِيِّ، ط ١، ١٤١٤ هـ / ١٩٩٤ م (الشَّامِلَةُ ٢٢٣٦٧)",
               "«Jāmiʿ bayān al-ʿilm wa-faḍlih» (On Knowledge and its Merit) by Abū ʿUmar Yūsuf ibn ʿAbd Allāh Ibn ʿAbd al-Barr (d. 463 AH), ed. Abū al-Ashbāl al-Zuhayrī, Dār Ibn al-Jawzī, 1st ed. 1414 AH / 1994, 2 vols (Shamela book 22367)",
               "Ebû Ömer Yûsuf b. Abdillâh İbn Abdilber'in (ö. 463) «Câmiu beyâni'l-ilm ve fazlih» (İlim ve Fazileti) adlı eseri, thk. Ebü'l-Eşbâl ez-Züheyrî, Dâru İbni'l-Cevzî, 1. bs., 1414 / 1994, 2 cilt (Şâmile kitap 22367)"),
})
VOWEL_FULL = ("الضَّبْطُ: النَّصُّ الْمَطْبُوعُ مَضْبُوطٌ، فَأُبْقِيَ ضَبْطُهُ بِرَسْمِ الْمَكْتَبَةِ إِلَّا مَا ذُكِرَ، وَمَا تَرَكَهُ بِلَا شَكْلٍ فَمِنْ ضَبْطِنَا، وَكَذَلِكَ تَقْطِيعُ الْجُمَلِ. ",
              "VOWELLING: the print is vowelled; its vowels are kept, set in the app's spelling, but for those named here; the few letters it leaves bare are vowelled by us, and the division into sentences is ours. ",
              "HAREKE: baskı harekelidir; harekeleri, burada adı geçenler dışında, uygulamanın imlâsıyla korunmuştur; harekesiz bıraktığı birkaç harfin harekesi ve cümlelere bölme bize aittir. ")
_k.VOW["full"] = VOWEL_FULL

PRE_TXT["fa-tal"] = ("الْفَاءُ تَعْلِيلِيَّةٌ، وَ", "The fa gives the reason; ", "Fâ ta'lîl içindir; ")
PRE_TXT["fa-amma"] = ("الْفَاءُ وَاقِعَةٌ فِي جَوَابِ «أَمَّا»، وَ", "The fa falls in the answer of أَمَّا; ", "Fâ «emmâ»nın cevabında gelmiştir; ")
PRE_TXT["fa-zaid"] = ("الْفَاءُ اسْتِئْنَافِيَّةٌ، وَ", "The fa resumes; ", "Fâ isti'nâf içindir; ")
VK["unn"] = ("فِعْلٌ مُضَارِعٌ مَبْنِيٌّ عَلَى الْفَتْحِ لِاتِّصَالِهِ بِنُونِ التَّوْكِيدِ الثَّقِيلَةِ فِي مَحَلِّ جَزْمٍ بِـ«لَا» النَّاهِيَةِ، وَالنُّونُ حَرْفُ تَوْكِيدٍ لَا مَحَلَّ لَهُ",
             "A present verb built on fatḥa because the heavy nūn of emphasis is attached, in the seat of jazm after the لَا that forbids; the nūn is a letter of emphasis with no seat",
             "Ağır te'kîd nûnu bitiştiği için fetha üzere mebnî muzâri, nehiy «lâ»sı ile mahallen meczûm; nûn te'kîd harfidir, mahalli yoktur")
VK["ujl"] = ("فِعْلٌ مُضَارِعٌ مَجْزُومٌ بِـ«لَمْ» وَعَلَامَةُ جَزْمِهِ السُّكُونُ", "A present verb in jazm after لَمْ, by the sukūn", "«Lem» ile meczûm muzâri, sükûn ile")
VK["usay"] = ("فِعْلٌ مُضَارِعٌ مَنْصُوبٌ بِـ«أَنْ» وَعَلَامَةُ نَصْبِهِ الْفَتْحَةُ الْمُقَدَّرَةُ عَلَى الْأَلِفِ لِلتَّعَذُّرِ", "A present verb in nasb after أَنْ, by a fatḥa estimated on the alif", "«En» ile mansûb muzâri, elif üzerinde takdîrî fetha ile")
VK["uslama"] = ("فِعْلٌ مُضَارِعٌ مَنْصُوبٌ بِـ«أَنْ» مُضْمَرَةً بَعْدَ لَامِ التَّعْلِيلِ وَعَلَامَةُ نَصْبِهِ الْفَتْحَةُ الْمُقَدَّرَةُ عَلَى الْأَلِفِ لِلتَّعَذُّرِ",
                "A present verb in nasb by a hidden أَنْ after the lam of purpose, by a fatḥa estimated on the alif", "Ta'lîl lâmından sonra gizli «en» ile mansûb muzâri, elif üzerinde takdîrî fetha ile")
VK["mAi"] = ("فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ الْمُقَدَّرِ عَلَى الْأَلِفِ لِلتَّعَذُّرِ", "A past verb built on a fatḥa estimated on the alif", "Elif üzerinde takdîrî fetha üzere mebnî mâzî")
WIQAYA = ("، وَالنُّونُ لِلْوِقَايَةِ", "; the nūn guards the verb's ending", "; nûn vikâye içindir")
def NAHY_N(full, lex, ref, g=(), form=None, cl=("", "", "")):
    """لَا تَأْسَفَنَّ: the forbidden verb with the heavy nūn; its nūn is its own segment"""
    t = VERB(full, lex, "unn", g=["nun-tawkid", "la-nahiya", *g], hid="أَنْتَ", ref=ref, form=form, cl=cl)
    t["segments"] = [seg(full[:full.rindex("ن")], lex, "verb"), seg("نَّ", "nun-tawkid", "part")]
    return t
def LA_NAHIYA(p=None):
    return PART("لَا", "la-nahiya", "حَرْفُ نَهْيٍ وَجَزْمٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "لَا forbids, and puts the verb in jazm.", "«Lâ» nehiy ve cezm harfi.", ["la-nahiya"], p=p)
def LAW(p=None, cl=("", "", "")):
    return PART("لَوْ", "law", "حَرْفُ شَرْطٍ غَيْرُ جَازِمٍ، حَرْفُ امْتِنَاعٍ لِامْتِنَاعٍ، مَبْنِيٌّ عَلَى السُّكُونِ" + cl[0] + ".", "لَوْ «if (it were)», a condition that did not happen, so its answer did not either; it governs no jazm" + cl[1] + ".",
                "«Lev» şart harfi; şart gerçekleşmediği için cevabı da gerçekleşmez; cezmetmez" + cl[2] + ".", ["al-qasam-wal-shart-fil-kafiya"], p=p)
def KAYFA(pre=(), cl=("", "", ""), p=None, full=None):
    return PART(full or ("فَكَيْفَ" if pre else "كَيْفَ"), "kayfa", "اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ نَصْبٍ حَالٌ" + cl[0] + ".", "A question noun «how?», built on fatḥa, in the seat of nasb as a ḥāl" + cl[1] + ".",
                "Soru ismi «keyfe», fetha üzere mebnî, hâl olarak mahallen mansûb" + cl[2] + ".", ["al-istifham", "hal"], p=p, pre=pre, pos="noun")
import tabaqat_common as _tc

PRE_TXT["la-law"] = ("اللَّامُ وَاقِعَةٌ فِي جَوَابِ «لَوْ»، وَ", "The lam opens the answer of لَوْ; ", "Lâm «lev»in cevabındadır; ")
_VERB0 = VERB
def VERB(full, lex, kind, *a, **k):
    """the kit's VERB; the lam of the answer of لَوْ and the lam that tells the lightened إِنْ apart get their own entries"""
    t = _VERB0(full, lex, kind, *a, **k)
    for key, lx in (("la-law", "lam-jawab"), ("la-far", "la-ibtida")):
        if key in tuple(k.get("pre", ())): SEGLEX(t, 0, lx)
    return t
PRE_TXT["la-far"] = ("اللَّامُ الْفَارِقَةُ، وَ", "The lam that tells the lightened إِنْ from the denying one; ", "Fârika lâmı (muhaffefe «in»i nefiyden ayırır); ")
SIGN_ITHN = {"raf": ("بِالْأَلِفِ لِأَنَّهُ مُلْحَقٌ بِالْمُثَنَّى", " by the alif (treated as a dual)", " (elif ile; tesniyeye mülhak)"), "nasb": ("بِالْيَاءِ لِأَنَّهُ مُلْحَقٌ بِالْمُثَنَّى", " by the ya (treated as a dual)", " (yâ ile; tesniyeye mülhak)"),
             "jarr": ("بِالْيَاءِ لِأَنَّهُ مُلْحَقٌ بِالْمُثَنَّى", " by the ya (treated as a dual)", " (yâ ile; tesniyeye mülhak)")}
_tc.SIGN["ya-ithn"] = SIGN_ITHN
_k.NAQ["u"] = ("فِعْلٌ مُضَارِعٌ نَاقِصٌ مَرْفُوعٌ لِتَجَرُّدِهِ مِنَ النَّاصِبِ وَالْجَازِمِ وَعَلَامَةُ رَفْعِهِ الضَّمَّةُ", "An incomplete present verb in raf', by the ḍamma", "Merfû nâkıs muzâri, damme ile")
def HATI_F(ref):
    """هَاتِي with the yāʾ of the woman addressed: an imperative (Ibn Hishām); its lexicon entry is the shelf's «hati»"""
    return tok("هَاتِي", "hati", "verb", ["imperative-amr", "ism-fil"], "فِعْلُ أَمْرٍ بِمَعْنَى «أَعْطِي» مَبْنِيٌّ عَلَى حَذْفِ النُّونِ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ فَاعِلٌ، يَعُودُ عَلَى " + ref[0] + " — وَقِيلَ: هُوَ اسْمُ فِعْلِ أَمْرٍ — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ مَقُولُ الْقَوْلِ.",
        "«Give!» — an imperative built on dropping the nūn; the ya («you», " + ref[1] + ") is its doer, in the seat of raf'; some call it a noun-verb of command; the clause is what is said, in the seat of nasb.",
        "«Ver!» — nûnun hazfi üzere mebnî emir; muhâtaba yâsı (sen, " + ref[2] + ") fâildir, mahallen merfû; ism-i fiil diyenler de vardır; cümle mekūlü'l-kavl olarak mahallen mansûb.")
def FIRST_OBJ(t):
    """the attached pronoun of a verb of two objects is its first one"""
    ir = t["irab"]
    ir["ar"] = ir["ar"].replace("فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ", "فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ أَوَّلُ", 1)
    ir["en"] = ir["en"].replace("the object", "the first object", 1); ir["tr"] = ir["tr"].replace("mansûb mef'ûlün bih", "mansûb birinci mef'ûlün bih", 1)
    return t
_k.PUNCT["rihla"] = _k.PUNCT["adhkiya"]
def IMMA(p=None, pre=()):
    """إِمَّا «either … or» in a report the teller is not sure of"""
    return PART("وَإِمَّا" if pre else "إِمَّا", "imma", "حَرْفُ تَفْصِيلٍ يُفِيدُ الشَّكَّ هُنَا، مَبْنِيٌّ عَلَى السُّكُونِ لَا مَحَلَّ لَهُ.", "إِمَّا «either … or», the particle of detailing — here for doubt; it has no seat.",
                "«İmmâ» («ya … ya da») tafsîl harfi, burada şüphe içindir; mahalli yoktur.", ["aw-imma-am-la-bal-lakin-fil-kafiya"], p=p, pre=pre)
def IBN_BN(case, name, name_lex, of, p=None, **kw):
    """بْنُ فُلَانٍ after a name: the adjective and the father's name"""
    return [NOUN({"raf": "بْنُ", "nasb": "بْنَ", "jarr": "بْنِ"}[case], "ibn-bn", "naat", case, mudaf=True, of=of, note=(" — وَحُذِفَتْ أَلِفُهُ خَطًّا لِوُقُوعِهِ بَيْنَ عَلَمَيْنِ", "; its alif is not written between the two names", "; iki alem arasında elifi yazılmaz")),
            NOUN(name, name_lex, "mi", p=p, **kw)]
def NAME(full, lex, role, case=None, **kw):
    """the kit's NAME, open to every argument of NOUN"""
    return NOUN(full, lex, role, case, pos="propn", **kw)
_k.NAQ["mta"] = ("فِعْلٌ مَاضٍ نَاقِصٌ مَبْنِيٌّ عَلَى السُّكُونِ لِاتِّصَالِهِ بِالتَّاءِ، وَالتَّاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ اسْمُهُ",
                 "An incomplete past verb, built on sukūn because the ta is attached; the ta («you») is its noun, in the seat of raf'", "Tâ bitiştiği için sükûn üzere mebnî nâkıs mâzî; tâ (sen) ismi, mahallen merfû")
def LAM_AMR(full, lex, conj, ref, g=(), form=None, cl=None, p=None, enc=None):
    """فَلْنَسْأَلْ / وَلْنَتَعَلَّمْ: the lam of command after a conjunction, and «we» in jazm"""
    c = {"fa": "فَ", "wa": "وَ"}[conj]; body = N(full)[len(c) + 2:]
    ca = {"fa": ("الْفَاءُ عَاطِفَةٌ", "The fa conjoins", "Fâ atıf"), "wa": ("الْوَاوُ عَاطِفَةٌ", "The waw conjoins", "Vâv atıf")}[conj]
    cl = cl or ("", "", "")
    return tok(full, lex, "verb", [form or "thulathi-mujarrad-babs", "lam-amr", *g],
        ca[0] + "، وَاللَّامُ لَامُ الْأَمْرِ، وَ" + body + " فِعْلٌ مُضَارِعٌ مَجْزُومٌ بِهَا وَعَلَامَةُ جَزْمِهِ السُّكُونُ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: نَحْنُ، يَعُودُ عَلَى " + ref[0] + cl[0] + ".",
        ca[1] + "; the lam is the lam of command («let us …»); a present verb in jazm after it, by the sukūn; its doer is the hidden «we» (" + ref[1] + ")" + cl[1] + ".",
        ca[2] + "; lâm emir lâmıdır («…-elim»); onunla meczûm muzâri, sükûn ile; fâili gizli «nahnü» (" + ref[2] + ")" + cl[2] + ".", punct=p,
        segments=[seg(c, conj, "conj"), seg("لْ", "lam-amr", "part"), seg(body, lex, "verb")])
def SEAT(ar, en, tr): return (" — " + ar, " — " + en, " — " + tr)
def HATTA_L(p=None):
    """حَتَّى of purpose: «so that»"""
    return PART("حَتَّى", "hatta", "حَرْفُ جَرٍّ وَتَعْلِيلٍ مَبْنِيٌّ عَلَى السُّكُونِ، وَالْمَصْدَرُ الْمُؤَوَّلُ مِنْ «أَنْ» الْمُضْمَرَةِ وَالْفِعْلِ بَعْدَهَا فِي مَحَلِّ جَرٍّ بِهَا.", "حَتَّى «so that», here a jarr letter of purpose; the maṣdar made by the hidden أَنْ and the verb after it is in the seat of jarr.",
                "«Hattâ» burada ta'lîl için cer harfidir («…-eyim diye»); gizli «en» ile sonrasındaki fiilden oluşan masdar mahallen mecrûrdur.", ["ila-hatta-fi-wal-ba-fil-kafiya"], p=p)
_HUWA0 = HUWA
def HUWA(full, pre=(), ref=("", "", ""), p=None, lex="huwa", extra=("", "", "")):
    """the kit's HUWA, with هِيَ under its own entry"""
    t = _HUWA0(full, pre=pre, ref=ref, p=p, lex="huwa" if lex == "hiya" else lex, extra=extra)
    if lex == "hiya":
        t["lex"] = "hiya"
        for g in t.get("segments", []):
            if g["lex"] == "huwa": g["lex"] = "hiya"
    return t
