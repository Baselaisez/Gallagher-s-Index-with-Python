"""ulama495_common — the kit of four short series on the scholars (v495-ULA): «The first lesson», «The mothers of scholars», «Teacher and pupil», «Truth and trust».

Every received word is from the older source named in the package and stands in research/sources/<slug>-src.txt; the house of zaman494_common.py.

  retell()    an easy retelling in our own words; `text` = its second chapter, the received lines themselves, held to their source
  received()  a received text as a package of its own, in one chapter or in several (S = a list of chapters when `heads` is given)
"""
import json
import re
import sabr494_common as _s      # first: its words for a print that is vowelled for the most part (it sets the date and the letter guard, which the next lines set again)
import zaman494_common as _z
from zaman494_common import *               # noqa: F401,F403
from zaman494_common import _w, _rns, _r, _k, _span
from tabaqat_common import YA as YA_NIDA, QAD, DIPT_WHY      # noqa: F401
from uyun380_common import JARR_LAMMA, JAWAB_LAMMA, CALLED, ABU_ABDALLAH      # noqa: F401
from stories376_common import HAL_WAW, KH_ANNA, QILA, ANTA      # noqa: F401

U495 = json.loads((ROOT / "research/stories495-ula.json").read_text(encoding="utf-8"))
SLUGS495 = tuple(U495["slugs"] + U495["texts"])
_r.SLUGS377 = tuple(sorted(set(_r.SLUGS377) | set(SLUGS495))); _rns["SLUGS377"] = _r.SLUGS377
_k.SLUGS376 = tuple(sorted(set(_k.SLUGS376) | set(SLUGS495))); _k._ns["SLUGS376"] = _k.SLUGS376
_k.PUBLISHED = U495["published"]; _r.PUBLISHED = U495["published"]
SER495 = {s: x for x in U495["series"] for s in x["slugs"]}
def series495(slug, more=("", "", "")):
    x = SER495[slug]
    return ("وَهِيَ مِنْ سِلْسِلَةِ «" + x["ar"] + "» فِي أَخْبَارِ الْعُلَمَاءِ. " + more[0], "One of the series «" + x["en"] + "», short reports on the scholars. " + more[1], "Âlimlerin haberlerini anlatan «" + x["tr"] + "» dizisindendir. " + more[2])

# ---- the sources ---------------------------------------------------------------------------------------------------------
B495 = {
 "tarikh": ("«تَارِيخُ مَدِينَةِ السَّلَامِ» (تَارِيخُ بَغْدَادَ) لِلْخَطِيبِ الْبَغْدَادِيِّ (ت ٤٦٣ هـ)، تَحْقِيقُ بَشَّار عَوَّاد مَعْرُوف، دَارُ الْغَرْبِ الْإِسْلَامِيِّ، بَيْرُوتُ ١٤٢٢ هـ (الشَّامِلَةُ ٧٠٧)",
            "«Tārīkh Baghdād» by al-Khaṭīb al-Baghdādī (d. 463 AH), ed. Bashshār ʿAwwād Maʿrūf, Dār al-Gharb al-Islāmī, Beirut 1422 AH (Shamela book 707)", "Hatîb el-Bağdâdî'nin (ö. 463) «Târîhu Bağdâd» adlı eseri, thk. Beşşâr Avvâd Ma'rûf, Dârü'l-Garbi'l-İslâmî, Beyrut 1422 (Şâmile kitap 707)"),
 "siyar": B494["siyar"], "jami": B494["jami"],
 "saymari": ("«أَخْبَارُ أَبِي حَنِيفَةَ وَأَصْحَابِهِ» لِأَبِي عَبْدِ اللَّهِ الصَّيْمَرِيِّ (ت ٤٣٦ هـ)، عَالَمُ الْكُتُبِ، بَيْرُوتُ ١٤٠٥ هـ (الشَّامِلَةُ ٢٣٢٨)",
             "«Akhbār Abī Ḥanīfa wa-aṣḥābih» by Abū ʿAbd Allāh al-Ṣaymarī (d. 436 AH), ʿĀlam al-Kutub, Beirut 1405 AH (Shamela book 2328)", "Ebû Abdullah es-Saymerî'nin (ö. 436) «Ahbâru Ebî Hanîfe ve ashâbih» adlı eseri, Âlemü'l-Kütüb, Beyrut 1405 (Şâmile kitap 2328)"),
 "adab": ("«آدَابُ الشَّافِعِيِّ وَمَنَاقِبُهُ» لِابْنِ أَبِي حَاتِمٍ الرَّازِيِّ (ت ٣٢٧ هـ)، دَارُ الْكُتُبِ الْعِلْمِيَّةِ، بَيْرُوتُ ١٤٢٤ هـ (الشَّامِلَةُ ١٣٢٨)",
          "«Ādāb al-Shāfiʿī wa-manāqibuh» by Ibn Abī Ḥātim al-Rāzī (d. 327 AH), Dār al-Kutub al-ʿIlmiyya, Beirut 1424 AH (Shamela book 1328)", "İbn Ebî Hâtim er-Râzî'nin (ö. 327) «Âdâbü'ş-Şâfiî ve menâkıbüh» adlı eseri, Dârü'l-Kütübi'l-İlmiyye, Beyrut 1424 (Şâmile kitap 1328)"),
 "taqdima": ("«تَقْدِمَةُ الْمَعْرِفَةِ لِكِتَابِ الْجَرْحِ وَالتَّعْدِيلِ» لِابْنِ أَبِي حَاتِمٍ الرَّازِيِّ (ت ٣٢٧ هـ)، حَيْدَرَ آبَادَ ١٣٧١ هـ (الشَّامِلَةُ ١٦١٥)",
             "«Taqdimat al-maʿrifa», the introduction to «al-Jarḥ wa-l-taʿdīl», by Ibn Abī Ḥātim al-Rāzī (d. 327 AH), Hyderabad 1371 AH (Shamela book 1615)", "İbn Ebî Hâtim er-Râzî'nin (ö. 327) «Takdimetü'l-ma'rife» (el-Cerh ve't-ta'dîl'in mukaddimesi) adlı eseri, Haydarâbâd 1371 (Şâmile kitap 1615)"),
 "saad": ("«الطَّبَقَاتُ الْكَبِيرُ» لِابْنِ سَعْدٍ (ت ٢٣٠ هـ)، تَحْقِيقُ عَلِيٍّ مُحَمَّدٍ عُمَرَ، مَكْتَبَةُ الْخَانْجِيِّ، الْقَاهِرَةُ ١٤٢١ هـ (الشَّامِلَةُ ١٣٧)",
          "«al-Ṭabaqāt al-kabīr» by Ibn Saʿd (d. 230 AH), ed. ʿAlī Muḥammad ʿUmar, Maktabat al-Khānjī, Cairo 1421 AH (Shamela book 137)", "İbn Sa'd'ın (ö. 230) «et-Tabakātü'l-kebîr» adlı eseri, thk. Ali Muhammed Ömer, Mektebetü'l-Hâncî, Kahire 1421 (Şâmile kitap 137)"),
 "shaqaiq": ("«الشَّقَائِقُ النُّعْمَانِيَّةُ فِي عُلَمَاءِ الدَّوْلَةِ الْعُثْمَانِيَّةِ» لِطَاشْ كُبْرِي زَادَه (ت ٩٦٨ هـ)، دَارُ الْكِتَابِ الْعَرَبِيِّ، بَيْرُوتُ (الشَّامِلَةُ ٢٣٦٤)",
             "«al-Shaqāʾiq al-nuʿmāniyya», on the scholars of the Ottoman state, by Ṭāshkubrī-zāda (d. 968 AH), Dār al-Kitāb al-ʿArabī, Beirut (Shamela book 2364)", "Taşköprîzâde'nin (ö. 968) Osmanlı âlimlerini anlatan «eş-Şekāiku'n-Nu'mâniyye» adlı eseri, Dârü'l-Kitâbi'l-Arabî, Beyrut (Şâmile kitap 2364)"),
}
_k.BOOK.update({"u-" + k: v for k, v in B495.items()})

def PARA(model, letters, **by_hand):
    """zaman494's PARA; a letter that is put in another's seat must not stand in the endings too: «kallama» made «جَهَّزْتُزَا» of «جَهَّزْتُمَا», for the mīm of «كَلَّمَ» and that of «ـتُمَا» are one letter"""
    v = _z.PARA(model, letters, **by_hand)
    assert v["mazi"][7].endswith("تُمَا") and v["mazi"][8].endswith("تُمْ") and (not str(v.get("ismFail", "م"))[1:2] == "ُ" or v["ismFail"][0] == "م"), ("a radical was changed in the endings", v["mazi"][7], v.get("ismFail"))
    return v

# ---- the short hand: what this wave adds ---------------------------------------------------------------------------------
CLASS["naqis-verbs"] += " daa ishtara afta istafta amma alqa dalla-lower rawa kana-x baqiya radiya nasiya"
CLASS["hollow-verbs"] += " istaara zada baa sara mata-die aada"
CLASS["doubled-verbs"] += " radda qassa"
CLASS["mahmuz-verbs"] += " ata"
FORM.update({"istaara": "form-x-verbs", "istafta": "form-x-verbs", "istaghfara": "form-x-verbs", "afta": "form-iv-verbs", "ajaba": "form-iv-verbs", "atama": "form-iv-verbs", "albasa": "form-iv-verbs", "akrama": "form-iv-verbs",
             "anzala": "form-iv-verbs", "alhama": "form-iv-verbs", "ahkama": "form-iv-verbs", "ajaba-please": "form-iv-verbs", "aalama": "form-iv-verbs", "alqa": "form-iv-verbs", "ahsana": "form-iv-verbs", "ahabba": "form-iv-verbs",
             "taallama": "form-v-verbs", "tasaddaqa": "form-v-verbs", "allama": "form-ii-verbs", "kallama": "form-ii-verbs", "bayyana": "form-ii-verbs", "jahhaza": "form-ii-verbs", "hammala": "form-ii-verbs", "bajjala": "form-ii-verbs",
             "waqqara": "form-ii-verbs", "dalla-lower": "form-ii-verbs", "ammama-turban": "form-ii-verbs", "imtalaa": "form-viii-verbs", "ishtara": "form-viii-verbs", "ikhtalafa": "form-viii-verbs", "intahara": "form-viii-verbs",
             "insarafa": "form-vii-verbs", "jalasa-sit-with": "form-iii-verbs"})
VK["ui"] = VK["uy"]
VK["usfq"] = ("فِعْلٌ مُضَارِعٌ مَنْصُوبٌ بِـ«أَنْ» مُضْمَرَةً بَعْدَ فَاءِ السَّبَبِيَّةِ الْمَسْبُوقَةِ بِالِاسْتِفْهَامِ وَعَلَامَةُ نَصْبِهِ الْفَتْحَةُ", "a present verb in nasb by a hidden أَنْ after the fa of consequence, which follows a question; by the fatḥa",
              "sorudan sonra gelen sebebiyye fâsının ardından gizli «en» ile mansûb muzâri, fetha ile")
VK["uskay"] = ("فِعْلٌ مُضَارِعٌ مَنْصُوبٌ بِـ«كَيْ» وَعَلَامَةُ نَصْبِهِ الْفَتْحَةُ", "A present verb in nasb after كَيْ, by the fatḥa", "«Key» ile mansûb muzâri, fetha ile")
VK["ujs"] = ("فِعْلٌ مُضَارِعٌ مَجْزُومٌ بِـ«لَمْ» وَعَلَامَةُ جَزْمِهِ السُّكُونُ", "A present verb in jazm after لَمْ, by the sukūn", "«Lem» ile meczûm muzâri, sükûn ile")
VK["ptu"] = ("فِعْلٌ مَاضٍ مَبْنِيٌّ لِلْمَجْهُولِ مَبْنِيٌّ عَلَى السُّكُونِ لِاتِّصَالِهِ بِالتَّاءِ، وَالتَّاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ رَفْعٍ نَائِبُ فَاعِلٍ",
             "A past verb in the passive, built on sukūn because the ta is attached; the ta («I») is its deputy doer, in the seat of raf'", "Meçhul mâzî, tâ bitiştiği için sükûn üzere mebnî; tâ (ben) nâib-i fâildir, mahallen merfû")
NAQ["mna"] = ("فِعْلٌ مَاضٍ نَاقِصٌ مَبْنِيٌّ عَلَى السُّكُونِ، وَ«نَا» ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ اسْمُهُ", "A defective past verb built on sukūn; نَا «we» is its noun, in the seat of raf'", "Nâkıs mâzî, sükûn üzere mebnî; «nâ» (biz) ismidir, mahallen merfû")
NAQ["mta"] = ("فِعْلٌ مَاضٍ نَاقِصٌ مَبْنِيٌّ عَلَى السُّكُونِ، وَالتَّاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ اسْمُهُ", "A defective past verb built on sukūn; the ta «you» is its noun, in the seat of raf'", "Nâkıs mâzî, sükûn üzere mebnî; tâ (sen) ismidir, mahallen merfû")
MF = lambda what: ("فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«" + what[0] + "»", "in the seat of nasb, the object of «" + what[1] + "»", "«" + what[0] + "» fiilinin mef'ûlü olarak mahallen mansûbdur")
def AH(role, case=None, pre=(), p="", **kw):
    """أَبُو حَنِيفَةَ in its seat"""
    c = case or ROLE[role][4]
    return [n_({"raf": "أَبُو", "nasb": "أَبَا", "jarr": "أَبِي"}[c], "ab", role, c, sign="5", mudaf=True, pre=pre, **kw), n_("حَنِيفَةَ" + p, "hanifa", "mi", pos="propn", dipt="tanith")]
def SAY(kind="mt", pre=(), who=None, hid=None, p=":"):
    """قَالَتْ and its kin with the doer named, hidden or attached"""
    pre = (pre,) if isinstance(pre, str) else tuple(pre)
    return VERB(_w({"m": "قَالَ", "mt": "قَالَتْ", "mtu": "قُلْتُ"}[kind], pre)[0], "qala", kind, g=["hollow-verbs"], pre=pre, hid=(hid or {"m": "هُوَ", "mt": "هِيَ"}.get(kind)) if who else None, ref=who, cl=QALA_W, p=p)
def KAMA(p=None, note=("", "", "")):
    """كَمَا: the kaf of likeness and the مَا that makes a maṣdar"""
    return tok("كَمَا", "ka", "prep", ["huruf-jarr", "anwa-ma"], "الْكَافُ حَرْفُ جَرٍّ لِلتَّشْبِيهِ، وَ«مَا» مَصْدَرِيَّةٌ — وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ جَرٍّ بِالْكَافِ" + note[0] + ".",
               "«as»: the kaf is a jarr letter of likeness; مَا makes a maṣdar of the verb after it, in the seat of jarr after the kaf" + note[1] + ".", "«gibi»: kâf teşbih için cer harfidir; «mâ» masdariyyedir, sonrasındaki fiille yaptığı masdar kâf ile mahallen mecrûrdur" + note[2] + ".",
               punct=p, segments=[seg("كَ", "ka", "prep"), seg("مَا", "ma-masdariyya", "part")])
def KADHA(full="كَذَا", seat=None, pre=(), g=("maful-bihi",)):
    """كَذَا, a word that stands for something not told"""
    pre = (pre,) if isinstance(pre, str) else tuple(pre); w, p = _w(full, pre)
    return PART(w, "kadha", "اسْمُ كِنَايَةٍ مَبْنِيٌّ عَلَى السُّكُونِ " + seat[0] + ".", "كَذَا «such and such» stands for what is not told; built on sukūn, " + seat[1] + ".", "«Kezâ» (şöyle, falan şey), söylenmeyen şeyin yerini tutar; sükûn üzere mebnî, " + seat[2] + ".", list(g), p=p, pre=pre, pos="pron")

def LAYSA_H(ref, cl=("", "", "")):
    """لَيْسَ whose noun is hidden"""
    return tok("لَيْسَ", "laysa", "verb", ["kana-wa-akhawatuha"], "فِعْلٌ مَاضٍ نَاقِصٌ جَامِدٌ مَبْنِيٌّ عَلَى الْفَتْحِ، وَاسْمُهُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى " + ref[0] + cl[0] + ".",
               "A defective past verb with no other tense, «is not»; its noun is the hidden «he» (" + ref[1] + ")" + cl[1] + ".", "Çekimsiz nâkıs mâzî, «değildir»; ismi gizli «hüve» (" + ref[2] + ")" + cl[2] + ".")
def IN_SH(pre=()):
    pre = (pre,) if isinstance(pre, str) else tuple(pre)
    return PART(_w("إِنْ", pre)[0], "in-shartiyya", "حَرْفُ شَرْطٍ جَازِمٌ مَبْنِيٌّ عَلَى السُّكُونِ.", "إِنْ «if», the particle of condition that puts its verbs in jazm.", "«İn», cezmeden şart harfi.", ["in-shartiyya", "al-majzum-wal-shart-wal-jaza"], pre=pre)
def TAAL():
    return tok("تَعَالَ", "taala-come", "part", ["imperative-amr"], "فِعْلُ أَمْرٍ جَامِدٌ مَبْنِيٌّ عَلَى حَذْفِ حَرْفِ الْعِلَّةِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ وُجُوبًا تَقْدِيرُهُ: أَنْتَ" + MAQUL[0] + ".",
               "تَعَالَ «come!» is an imperative found in this one shape only, built on the dropping of its weak letter; its doer is the hidden «you»" + MAQUL[1] + ".", "«teâle», yalnız bu şekilde kullanılan câmid emir fiili, illet harfinin hazfi üzere mebnî; fâili gizli «ente»" + MAQUL[2] + ".")
_r._PX.setdefault("la", "لَ")
AMR_K = ("، وَحُرِّكَ بِالْكَسْرِ لِالْتِقَاءِ السَّاكِنَيْنِ", "; it takes a kasra because two quiescents meet", "; iki sâkin karşılaştığı için kesre almıştır")
MUD_JUM = (" — وَالْجُمْلَةُ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ", "; the clause is the second term, in the seat of jarr", "; cümle muzâfun ileyh olarak mahallen mecrûr")
HAL_CL = (" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ", "; the clause is a ḥāl, in the seat of nasb", "; cümle hâl olarak mahallen mansûb")
def HUNAKA_(hang, p=None):
    return tok("هُنَاكَ", "hunaka", "noun", ["asma-al-ishara", "maful-fih"], "اسْمُ إِشَارَةٍ لِلْمَكَانِ الْبَعِيدِ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ نَصْبٍ ظَرْفُ مَكَانٍ، مُتَعَلِّقٌ " + hang[0] + ".",
               "«there»: the demonstrative of a far place, built on fatḥa, in the seat of nasb as an adverb of place; it hangs on " + hang[1] + ".", "«orada»: uzak yer için işaret ismi, fetha üzere mebnî, mekân zarfı olarak mahallen mansûb; " + hang[2] + " müteallik.", punct=p)
def MUNDHU_(hang):
    return tok("مُنْذُ", "mundhu", "prep", ["maful-fih"], "ظَرْفُ زَمَانٍ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ نَصْبٍ، مُضَافٌ إِلَى الْجُمْلَةِ بَعْدَهُ، مُتَعَلِّقٌ " + hang[0] + ".",
               "«since»: before a verb it is an adverb of time, built on ḍamma, in the seat of nasb, annexed to the clause after it; it hangs on " + hang[1] + ".", "«-den beri»: fiilden önce zaman zarfıdır, damme üzere mebnî, mahallen mansûb, sonraki cümleye muzâf; " + hang[2] + " müteallik.")
def HINA_(hang):
    return n_("حِينَ", "hina", "zarf", mudaf=True, note=(" إِلَى الْجُمْلَةِ بَعْدَهُ — مُتَعَلِّقٌ " + hang[0], " to the clause after it — it hangs on " + hang[1], " (sonraki cümleye) — " + hang[2] + " müteallik"))
def AW_(): return PART("أَوْ", "aw", "حَرْفُ عَطْفٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "أَوْ «or», a conjunction.", "«yahut», atıf harfi.", ["atf-nasaq"])
def AW_K(): return PART("أَوِ", "aw", "حَرْفُ عَطْفٍ مَبْنِيٌّ عَلَى السُّكُونِ، وَحُرِّكَ بِالْكَسْرِ لِالْتِقَاءِ السَّاكِنَيْنِ.", "أَوْ «or», a conjunction; it takes a kasra because two quiescents meet.", "«yahut», atıf harfi; iki sâkin karşılaştığı için kesre almıştır.", ["atf-nasaq"])
def DHALIKA_BI(hang, p=None):
    return tok("بِذَلِكَ", "bi", "prep", ["huruf-jarr", "asma-al-ishara"], "الْبَاءُ حَرْفُ جَرٍّ، وَ«ذَلِكَ» اسْمُ إِشَارَةٍ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ جَرٍّ بِالْبَاءِ — وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ " + hang[0] + ".",
               "«with that»: the ba is a jarr letter and ذَلِكَ a demonstrative in the seat of jarr; the phrase hangs on " + hang[1] + ".", "«buna»: bâ cer harfi, «zâlike» ism-i işaret, mahallen mecrûr; câr-mecrûr " + hang[2] + " müteallik.",
               punct=p, segments=[seg("بِ", "bi", "prep"), seg("ذَلِكَ", "dhalika", "pron")])
MANREF = ("مَنْ", "the one who", "o kimse")
def MAN_LI(hang):
    return tok("لِمَنْ", "li", "prep", ["huruf-jarr", "ism-mawsul"], "اللَّامُ حَرْفُ جَرٍّ، وَ«مَنْ» اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ بِاللَّامِ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ " + hang[0] + ".",
               "«for the one who»: the lam is a jarr letter and مَنْ a relative in the seat of jarr; the phrase hangs on " + hang[1] + ".", "«o kimse için ki»: lâm cer harfi, «men» ism-i mevsûl, mahallen mecrûr; câr-mecrûr " + hang[2] + " müteallik.",
               segments=[seg("لِ", "li", "prep"), seg("مَنْ", "man-mawsula", "pron")])
def ANNA_RUWIYA():
    return PART("أَنَّ", "anna", "حَرْفُ تَوْكِيدٍ وَنَصْبٍ وَمَصْدَرِيٌّ — وَالْمَصْدَرُ الْمُؤَوَّلُ مِنْهُ وَمِنْ جُمْلَتِهِ فِي مَحَلِّ رَفْعٍ نَائِبُ فَاعِلٍ لِفِعْلٍ مَحْذُوفٍ تَقْدِيرُهُ: رُوِيَ.",
                "أَنَّ «that», a particle of emphasis that puts its noun in nasb and makes a maṣdar of its clause: the deputy doer of an omitted verb, «it is told».", "«Enne» te'kîd, nasb ve masdar harfi; cümlesiyle yaptığı masdar, mahzûf «rivayet edildi» fiilinin nâib-i fâilidir.", ["inna-wa-akhawatuha", "hadhf-wa-taqdir"])
def TAWKID_P(full, lex, ref):
    """a detached pronoun that stresses the hidden or attached one before it («فَأَجِبْهَا أَنْتَ»)"""
    w, p = _w(full, ())
    return PART(w, lex, "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ تَوْكِيدٌ لِلضَّمِيرِ الْمُسْتَتِرِ، يَعُودُ عَلَى " + ref[0] + ".", "A detached pronoun, built, in the seat of raf': it stresses the hidden «you» of the verb (" + ref[1] + ").",
                "Munfasıl zamir, mebnî, mahallen merfû: fiildeki gizli «ente»yi te'kîd eder (" + ref[2] + ").", ["tawkid", "al-mabni-wal-mudmar"], p=p, pos="pron")
def HADHIHI(ref=None): return D("mubt", fem=True, note=MAQUL_N)
def ILLA_IST(): return PART("إِلَّا", "illa", "أَدَاةُ اسْتِثْنَاءٍ مَبْنِيَّةٌ عَلَى السُّكُونِ.", "إِلَّا «except», the tool of exception.", "«İllâ», istisnâ edatı.", ["istithna"])
_JP377 = JP                                                 # noqa: F405
def JP(full, enc, hang, ref, pre=()):                       # noqa: F811
    """a jarr letter with its pronoun; the shared one knows «عَنْ» by its first letter only and called it «عَلَى»"""
    r = _JP377(full, enc, hang, ref, pre)
    if re.sub("[\u064b-\u0652]", "", full).startswith("عن"):
        r["lex"] = "an-jarr"
        for g in r["segments"]: g["lex"] = "an-jarr" if g["lex"] == "ala" else g["lex"]
    return r
ROLE["ismsara"] = ("اسْمُ صَارَ", "The noun of ṣāra", "Sâra'nın ismi", ROLE["ismk"][3], ROLE["ismk"][4])
IDHA_LAST = (IDHA_SHART[0] + "، وَجَوَابُ «إِذَا» مَحْذُوفٌ يَدُلُّ عَلَيْهِ مَا قَبْلَهُ", IDHA_SHART[1] + "; its answer is omitted, for what stands before it shows it", IDHA_SHART[2] + "; cevabı mahzûftur, öncesi onu gösterir")
JARR495 = {"عن": "an-jarr", "على": "ala", "علي": "ala", "من": "min", "إلى": "ila", "إلي": "ila", "في": "fi"}
def right495(slug, C):
    """what the second reader found in this wave can not come back: a yāʾ that is written is not «dropped», and a jarr letter opens its own card"""
    for S in C:
        for s in S:
            for t in flat(s["tokens"]):
                w = re.sub("[\u064b-\u0652\u0670]", "", t["surface"]["full"] if isinstance(t.get("surface"), dict) else t["t"])
                assert not (w.endswith("ي") and "الْيَاءِ الْمَحْذُوفَةِ" in t["irab"]["ar"]), (slug, w, "its yāʾ is written: sign=\"manqy\"")
                for g in t.get("segments", []):
                    f = re.sub("[\u064b-\u0652\u0670]", "", g["form"])
                    assert g.get("pos") != "prep" or JARR495.get(f, g["lex"]) == g["lex"], (slug, w, f, g["lex"])
def NC(t): t.pop("punctAfter", None); return t             # قَالَ whose colon stands after «لَهُ»
def RE_(t, a, b):
    """our own Arabic line said better, once"""
    assert a in t["irab"]["ar"], (a, t["irab"]["ar"]); t["irab"]["ar"] = t["irab"]["ar"].replace(a, b, 1); return t
def COLON(t): t["punctAfter"] = ":"; return t
def SAY_K(who, p=":"):
    """ثُمَّ قَالَتِ: before a word that opens with a sukūn"""
    return VERB("قَالَتِ", "qala", "mt", g=["hollow-verbs"], hid="هِيَ", ref=who, cl=QALA_W, p=p, note=("، وَكُسِرَتِ التَّاءُ لِالْتِقَاءِ السَّاكِنَيْنِ", "; its ta takes a kasra because two quiescents meet", "; iki sâkin karşılaştığı için tâ kesrelendi"))
def KADHA_BI(hang):
    return tok("بِكَذَا", "bi", "prep", ["huruf-jarr"], "الْبَاءُ حَرْفُ جَرٍّ، وَ«كَذَا» اسْمُ كِنَايَةٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ بِالْبَاءِ — وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ " + hang[0] + ".",
               "«with such and such»: the ba is a jarr letter; كَذَا stands for what is not told, in the seat of jarr; the phrase hangs on " + hang[1] + ".", "«şöyle»: bâ cer harfi; «kezâ» söylenmeyen şeyin yerini tutar, mahallen mecrûr; câr-mecrûr " + hang[2] + " müteallik.",
               segments=[seg("بِ", "bi", "prep"), seg("كَذَا", "kadha", "pron")])
def PREP_MA(prep, lex, word, wlex, hang, istif=False):
    """a jarr letter written as one word with مَا or مَنْ: فِيمَا، بِمَا، مِمَّنْ"""
    full = {("فِي", "مَا"): "فِيمَا", ("بِ", "مَا"): "بِمَا", ("مِنْ", "مَنْ"): "مِمَّنْ"}[(prep, word)]
    k = ("اسْمُ اسْتِفْهَامٍ", "an interrogative", "soru ismi", "al-istifham") if istif else ("اسْمٌ مَوْصُولٌ", "a relative", "ism-i mevsûl", "ism-mawsul")
    pa = "الْبَاءُ" if prep == "بِ" else "«" + prep + "»"; pt = "bâ" if prep == "بِ" else "«" + prep + "»"
    id_ = ("، أُدْغِمَتْ نُونُهُ فِي الْمِيمِ", ", its nūn merged into the mīm", ", nûnu mîme idgam edilmiştir") if full == "مِمَّنْ" else ("", "", "")
    return tok(full, lex, "prep", ["huruf-jarr", k[3]], pa + " حَرْفُ جَرٍّ" + id_[0] + "، وَ«" + word + "» " + k[0] + " مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ — وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ " + hang[0] + ".",
               "«" + prep + "» is a jarr letter" + id_[1] + ", and «" + word + "» " + k[1] + " built on sukūn, in the seat of jarr; the phrase hangs on " + hang[1] + ".", pt[0].upper() + pt[1:] + " cer harfi" + id_[2] + "; «" + word + "» " + k[2] + ", sükûn üzere mebnî, mahallen mecrûr; câr-mecrûr " + hang[2] + " müteallik.",
               segments=[seg({"مِنْ": "مِ"}.get(prep, prep), lex, "prep"), seg("مَّنْ" if full == "مِمَّنْ" else word, wlex, "pron")])
def KAYFA_(seat):
    return tok("كَيْفَ", "kayfa", "noun", ["al-istifham", seat[3]], "اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى الْفَتْحِ " + seat[0] + ".", "كَيْفَ «how?», an interrogative noun built on fatḥa, " + seat[1] + ".", "Soru ismi «keyfe» (nasıl?), fetha üzere mebnî, " + seat[2] + ".")
def KAM_(seat, g):
    return tok("كَمْ", "kam", "pron", ["al-istifham"] + list(g), "اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ " + seat[0] + ".", "كَمْ «how many?», an interrogative noun built on sukūn, " + seat[1] + ".", "Soru ismi «kem» (kaç?), sükûn üzere mebnî, " + seat[2] + ".")
JAWAB_FA = (" — وَالْجُمْلَةُ فِي مَحَلِّ جَزْمٍ جَوَابُ الشَّرْطِ", "; the clause answers the condition, in the seat of jazm", "; cümle şartın cevabı olarak mahallen meczûm")

# what a word means HERE: read against every place of the thirteen
SIGN["mulhj"] = {"jarr": ("بِالْيَاءِ لِأَنَّهُ مُلْحَقٌ بِجَمْعِ الْمُذَكَّرِ السَّالِمِ", " by the ya (treated as a sound masculine plural)", " (yâ ile; cem'-i müzekker sâlime mülhak)")}


_k.VOW["most"] = _s._k.VOW["most"]
_k.VOW["bare"] = tuple(t.replace(x, "") for t, x in zip(_k.VOW["none"], ("", " (but for a tanwīn here and there, kept)", " (yer yer bir tenvin dışında; o korunmuştur)")))


HERE495 = {"": {"kadha": ("such and such", "falan, şöyle şöyle"), "mal": ("wealth, money", "mal, para"), "qadim": ("old", "eski"), "thaman": ("price", "bedel, fiyat"), "akhar": ("another (a diptote)", "başka (gayr-i munsarif)"), "rajul": ("a man", "adam"), "kana": ("to be (defective verb); used to", "olmak (nâkıs fiil); yerine göre: idi, -dır, vardı, -rdı")}}
def here_for(slug, chaps, new=None, here=None):
    used = {x for S in chaps for s in S for t in flat(s["tokens"]) for x in [t["lex"]] + [a["lex"] for a in t.get("segments", [])]}
    out = {k: v for k, v in {**HERE495[""], **HERE495.get(slug, {})}.items() if k in used and k not in (new or {})}
    return {**out, **(here or {})}

# ---- the two houses ------------------------------------------------------------------------------------------------------
def retell(slug, level, title, sub, book, where, changed, S, new=None, here=None, vnew=None, text=None, text_title=None, corr=(), chg=(), note=("", "", ""), more=("", "", ""), vow2=None):
    m = manifest377(slug, level, title, sub, where, changed, book=B495[book], extra=series495(slug, more), quote=note)
    assert bool(text) == bool(vow2), "say whose vowels the received chapter has"
    if text:
        A_ = m["attribution"]
        for l, a, b in (("ar", OURS[0], vow2[0] + OURS[0] if vow2 else ""), ("en", OURS[1], "The vowels of chapter 1, the translations and every iʿrāb line are ours; " + vow2[1] + ";"), ("tr", OURS[2], "1. bölümün harekeleri, tercümeler ve bütün i'râb satırları bize aittir; " + vow2[2] + ";")):
            assert A_[l].count(a) == 1, (l, a); A_[l] = A_[l].replace(a, b)
    T_, C = [title], [SENS(S)]
    right495(slug, C + ([SENS(text)] if text else []))
    if text: T_.append(text_title or CH2); C.append(SENS(text)); _span(slug, C[1], corr, chg)
    return finish377(slug, T_, C, new or {}, m, here_for(slug, C, new, here), vnew)
def received(slug, level, title, sub, book, where, span, S, new=None, here=None, vnew=None, corr=(), chg=(), more=("", "", ""), heads=None, **kw):
    m = _k.manifest376(slug, level, title, sub, "u-" + book, where, span, changed=chg, corrections=corr, extra=series495(slug, more), **kw)
    C = [[dict(s, tokens=flat(s["tokens"])) for s in SENS(s_)] for s_ in (S if heads else [S])]
    right495(slug, C)
    return _k.finish(slug, heads or [title], C, new or {}, m, here_for(slug, C, new, here), None, vnew, CORR=corr, CHANGED=chg)
