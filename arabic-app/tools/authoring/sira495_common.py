"""sira495_common — a short hand for the chapters 141 on of `al-sira-al-nabawiyya-nadwi` (v495-NDW).

It writes nothing new: `W` (a noun, by its office and its sign), `VB` (a verb, by its form and its doer), `PR` (a jarr letter fused with its noun), `H`
(a jarr letter alone) and the names give the same three lines the older chapters write by hand, in the house's words (sira_common, amthal_common), from
«ar|en|tr» strings. Whatever a word needs beyond its office stands in `note`. The Turkish says «… fiiline / kelimesine müteallik», so that no suffix has to
follow a transliterated word.
"""
from sira_common import *                       # noqa: F401,F403
import json as _json

_s = lambda x: (x.split("|") + ["", ""])[:3] if isinstance(x, str) else list(x)
_n3 = lambda n: ["", "", ""] if not n else [" — " + y for y in _s(n)]

# --- the openings of a fused letter: what stands before the word's own line
PRE = {
 "wa": ("الْوَاوُ عَاطِفَةٌ، وَ", "The waw conjoins; ", "Vâv atıf; "), "fa": ("الْفَاءُ عَاطِفَةٌ، وَ", "The fa conjoins; ", "Fâ atıf; "),
 "wa-i": ("الْوَاوُ اسْتِئْنَافِيَّةٌ، وَ", "The waw resumes; ", "Vâv isti'nâf içindir; "), "fa-i": ("الْفَاءُ اسْتِئْنَافِيَّةٌ، وَ", "The fa resumes; ", "Fâ isti'nâf içindir; "),
 "wa-h": ("الْوَاوُ حَالِيَّةٌ، وَ", "The waw of the ḥāl; ", "Hâl vâvı; "),
 "fa-t": ("الْفَاءُ تَعْلِيلِيَّةٌ، وَ", "The fa gives the reason; ", "Fâ sebep bildirir; "),
 "fa-j": ("الْفَاءُ وَاقِعَةٌ فِي جَوَابِ الشَّرْطِ، وَ", "The fa opens the answer of the condition; ", "Fâ şartın cevabının başındadır; "),
 "fa-f": ("الْفَاءُ فَصِيحَةٌ، وَ", "The fa answers what is understood; ", "Fâ-i fasîha; "),
 "fa-l": ("الْفَاءُ رَابِطَةٌ لِجَوَابِ «أَمَّا» الْمُقَدَّرَةِ، وَ", "The fa binds an answer; ", "Fâ cevabı bağlar; "),
}
# --- signs beyond sira_common's
SA = dict(SIGN_AR, **{
 "raf-e": "مَرْفُوعٌ بِالضَّمَّةِ الْمُقَدَّرَةِ عَلَى الْأَلِفِ لِلتَّعَذُّرِ", "nasb-e": "مَنْصُوبٌ بِالْفَتْحَةِ الْمُقَدَّرَةِ عَلَى الْأَلِفِ لِلتَّعَذُّرِ", "jarr-e": "مَجْرُورٌ بِالْكَسْرَةِ الْمُقَدَّرَةِ عَلَى الْأَلِفِ لِلتَّعَذُّرِ",
 "raf-5": "مَرْفُوعٌ بِالْوَاوِ لِأَنَّهُ مِنَ الْأَسْمَاءِ الْخَمْسَةِ", "nasb-5": "مَنْصُوبٌ بِالْأَلِفِ لِأَنَّهُ مِنَ الْأَسْمَاءِ الْخَمْسَةِ", "jarr-5": "مَجْرُورٌ بِالْيَاءِ لِأَنَّهُ مِنَ الْأَسْمَاءِ الْخَمْسَةِ",
 "jarr-2": "مَجْرُورٌ بِالْيَاءِ لِأَنَّهُ مُثَنًّى", "jarr-1s": "مَجْرُورٌ بِالْكَسْرَةِ الْمُقَدَّرَةِ عَلَى مَا قَبْلَ يَاءِ الْمُتَكَلِّمِ"})
SE = dict(SIGN_EN, **{
 "raf-e": "raf' by a ḍamma estimated on the alif", "nasb-e": "nasb by a fatḥa estimated on the alif", "jarr-e": "jarr by a kasra estimated on the alif",
 "raf-5": "raf' by the waw (one of the five nouns)", "nasb-5": "nasb by the alif (one of the five nouns)", "jarr-5": "jarr by the ya (one of the five nouns)",
 "jarr-2": "jarr by the ya (a dual)", "jarr-1s": "jarr by a kasra estimated before the ya of «my»"})
ST = dict(SIGN_TR, **{
 "raf-e": "elif üzerinde takdîrî damme ile merfû", "nasb-e": "elif üzerinde takdîrî fetha ile mansûb", "jarr-e": "elif üzerinde takdîrî kesre ile mecrûr",
 "raf-5": "vâv ile merfû (esmâ-i hamse)", "nasb-5": "elif ile mansûb (esmâ-i hamse)", "jarr-5": "yâ ile mecrûr (esmâ-i hamse)",
 "jarr-2": "yâ ile mecrûr (tesniye)", "jarr-1s": "mütekellim yâsından önce takdîrî kesre ile mecrûr"})
SA["jarr-fd"] = "مَجْرُورٌ وَعَلَامَةُ جَرِّهِ الْفَتْحَةُ نِيَابَةً عَنِ الْكَسْرَةِ لِأَنَّهُ مَمْنُوعٌ مِنَ الصَّرْفِ"; SE["jarr-fd"] = SIGN_EN["jarr-fatha"]; ST["jarr-fd"] = SIGN_TR["jarr-fatha"]
JN = {"jarr": "الْكَسْرَةُ", "jarr-ya": "الْيَاءُ لِأَنَّهُ جَمْعُ مُذَكَّرٍ سَالِمٌ", "jarr-e": "الْكَسْرَةُ الْمُقَدَّرَةُ عَلَى الْأَلِفِ لِلتَّعَذُّرِ", "jarr-5": "الْيَاءُ لِأَنَّهُ مِنَ الْأَسْمَاءِ الْخَمْسَةِ",
      "jarr-2": "الْيَاءُ لِأَنَّهُ مُثَنًّى", "jarr-1s": "الْكَسْرَةُ الْمُقَدَّرَةُ عَلَى مَا قَبْلَ يَاءِ الْمُتَكَلِّمِ", "jarr-fd": "الْفَتْحَةُ نِيَابَةً عَنِ الْكَسْرَةِ لِأَنَّهُ مَمْنُوعٌ مِنَ الصَّرْفِ"}
BYT = {"فِي": "fî", "مِنْ": "min", "عَلَى": "alâ", "إِلَى": "ilâ", "عَنْ": "an"}
SIGN_TAG = {"raf-waw": "jam-mudhakkar-salim", "nasb-ya": "jam-mudhakkar-salim", "jarr-ya": "jam-mudhakkar-salim", "jarr-fatha": "mamnu-min-sarf", "jarr-fd": "mamnu-min-sarf",
            "raf-5": "five-nouns", "nasb-5": "five-nouns", "jarr-5": "five-nouns", "raf-e": "ism-maqsur-manqus", "nasb-e": "ism-maqsur-manqus", "jarr-e": "ism-maqsur-manqus"}
# --- the offices: Arabic before the sign, English, Turkish, the grammar tag ({0} {1} {2} = the word it leans on, ar / en / tr)
RO = {
 "fail": ("فَاعِلٌ", "The doer", "Fâil", "fail"), "naib": ("نَائِبُ فَاعِلٍ", "The doer's deputy", "Nâib-i fâil", "naib-al-fail"),
 "mub": ("مُبْتَدَأٌ", "The mubtadaʾ", "Mübtedâ", "mubtada-khabar"), "mub-m": ("مُبْتَدَأٌ مُؤَخَّرٌ", "The mubtadaʾ, placed after its predicate", "Sonraya bırakılmış mübtedâ", "mubtada-khabar"),
 "khab": ("خَبَرُ الْمُبْتَدَإِ", "The predicate", "Haber", "mubtada-khabar"),
 "obj": ("مَفْعُولٌ بِهِ", "The object", "Mef'ûlün bih", "maful-bihi"), "obj2": ("مَفْعُولٌ بِهِ ثَانٍ", "The second object", "İkinci mef'ûl", "maful-bihi"),
 "hal": ("حَالٌ مِنْ {0}", "A ḥāl of {1}", "{2} hâl", "hal"), "tam": ("تَمْيِيزٌ", "A specification (tamyīz)", "Temyîz", "tamyiz"),
 "mut": ("مَفْعُولٌ مُطْلَقٌ", "An absolute object (mafʿūl muṭlaq)", "Mef'ûl-i mutlak", "maful-mutlaq"),
 "mi": ("مُضَافٌ إِلَيْهِ", "The second term of the idafa", "Muzâfun ileyh", "idafa-definiteness"),
 "maj": ("", "", "", "huruf-jarr"),
 "naat": ("نَعْتٌ لِـ«{0}»", "An adjective of «{1}»", "«{2}» kelimesinin na'tı", "naat-sifa"), "naat2": ("نَعْتٌ ثَانٍ لِـ«{0}»", "A second adjective of «{1}»", "«{2}» kelimesinin ikinci na'tı", "naat-sifa"),
 "badal": ("بَدَلٌ مِنْ «{0}»", "A substitute (badal) for «{1}»", "«{2}» kelimesinden bedel", "badal"),
 "atf": ("مَعْطُوفٌ عَلَى «{0}»", "Conjoined to «{1}»", "«{2}» kelimesine ma'tûf", "atf-nasaq"),
 "ikana": ("اسْمُ «كَانَ»", "The noun of kāna", "Kâne'nin ismi", "kana-wa-akhawatuha"), "ikana-m": ("اسْمُ «كَانَ» مُؤَخَّرٌ", "The noun of kāna, placed after its predicate", "Kâne'nin sonraya bırakılmış ismi", "kana-wa-akhawatuha"),
 "kkana": ("خَبَرُ «كَانَ»", "The predicate of kāna", "Kâne'nin haberi", "kana-wa-akhawatuha"), "kkana2": ("خَبَرٌ ثَانٍ لِـ«كَانَ»", "A second predicate of kāna", "Kâne'nin ikinci haberi", "kana-wa-akhawatuha"),
 "iinna": ("اسْمُ «{0}»", "The noun of {0}", "«{2}» harfinin ismi", "inna-wa-akhawatuha"), "iinna-m": ("اسْمُ «{0}» مُؤَخَّرٌ", "The noun of {0}, placed after its predicate", "«{2}» harfinin sonraya bırakılmış ismi", "inna-wa-akhawatuha"),
 "kinna": ("خَبَرُ «{0}»", "The predicate of {0}", "«{2}» harfinin haberi", "inna-wa-akhawatuha"),
 "zaman": ("ظَرْفُ زَمَانٍ", "An adverb of time", "Zaman zarfı", "maful-fih"), "makan": ("ظَرْفُ مَكَانٍ", "An adverb of place", "Mekân zarfı", "maful-fih"),
 "mun": ("مُنَادًى مُضَافٌ", "The one called, annexed", "Muzâf münâdâ", "vocative-munada"),
 "lajins": ("اسْمُ «لَا»", "The noun of لَا", "«Lâ»nın ismi", "la-nafiya-lil-jins"),
}
def HANG(h):
    """«ar|en|tr» of what a phrase or an adverb hangs on: a verb «v:…», a noun «n:…», or an omitted word said whole «x:…»"""
    if not h: return ["", "", ""]
    k, r = h.split(":", 1); a, e, t = _s(r)
    if k == "x": return [a, e, t]
    return ["بِـ«" + a + "»", "«" + e + "»", "«" + t + "» " + ("fiiline" if k == "v" else "kelimesine")]
def _enc(enc, who):
    if not enc: return ["", "", ""]
    a, e, t = _s(who) if who else ["", "", ""]
    return ["، مُضَافٌ، وَ" + PRON_AR.get(enc, enc) + " ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ" + ("، يَعُودُ عَلَى " + a if a else ""), ", annexed to the pronoun" + (" (" + e + ")" if e else ""), ", muzâf; zamir" + (" (" + t + ")" if t else "") + " muzâfun ileyh"]

def W(full, lex, role, case, mean, of="", pre=None, mudaf=False, enc=None, who=None, hang=None, by=None, g=(), note=None, p=None, pos="noun", segs=None):
    """a noun: office, sign, «en|tr» of its meaning; `by` = the jarr letter that governs it (role maj), `of` = the word it leans on"""
    a, e, t, tag = RO[role]; o = _s(of); a, e, t = [x.format(*o) for x in (a, e, t)]
    en, tr = mean.split("|"); m = _enc(enc, who) if enc else (["، مُضَافٌ", ", annexed", ", muzâf"] if mudaf else ["", "", ""]); h = HANG(hang); n = _n3(note)
    st = N(full)[2:] if pre else ""; pa, pe, pt = PRE[pre] if pre else ("", "", "")
    ar_h = en_h = tr_h = ""
    if hang and role == "maj": ar_h, en_h, tr_h = J(h[0]), " — the phrase hangs on " + h[1], " — câr-mecrûr " + h[2] + " müteallik"
    elif hang: ar_h, en_h, tr_h = "، مُتَعَلِّقٌ " + h[0], "; it hangs on " + h[1], "; " + h[2] + " müteallik"
    if role == "maj": body = ("مَجْرُورٌ بِـ«" + by + "» وَعَلَامَةُ جَرِّهِ " + JN[case], "In " + SE[case] + " after " + by, "«" + BYT[by] + "» ile " + ST[case])
    else: body = (a + " " + SA[case], e + ", in " + SE[case], t + ", " + ST[case])
    ar = pa + (st + " " if pre else "") + body[0] + m[0] + ar_h + n[0] + "."
    enl = pe + (body[1][0].lower() + body[1][1:] if pre else body[1]) + m[1] + en_h + ": «" + en + "»" + n[1] + "."
    trl = pt + (("" if body[2].startswith("«") else "") + body[2]) + m[2] + tr_h + ": «" + tr + "»" + n[2] + "."
    gg = [tag] + ([SIGN_TAG[case]] if case in SIGN_TAG else []) + (["idafa-definiteness"] if (mudaf or enc) and tag != "idafa-definiteness" else []) + (["al-bariz-al-muttasil"] if enc else []) + (["atf-nasaq"] if pre in ("wa", "fa") and tag != "atf-nasaq" else []) + list(g)
    gg = [x for i, x in enumerate(gg) if x not in gg[:i]]
    if segs: return T(full, lex, pos, gg, ar, enl, trl, p=p, segs=segs)
    return T(full, lex, pos, gg, ar, enl, trl, p=p, pre=((pre[:2],) if pre else ()), enc=enc)

VF = {   # the form of the verb: Arabic, English, Turkish
 "past": ("فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ", "a past verb", "mâzî"),
 "past-e": ("فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ الْمُقَدَّرِ عَلَى الْأَلِفِ لِلتَّعَذُّرِ", "a past verb built on a fatḥa estimated on the alif", "elif üzerinde takdîrî fetha ile mebnî mâzî"),
 "past-f": ("فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالتَّاءُ لِلتَّأْنِيثِ", "a past verb with the ta of the feminine", "mâzî, tâ te'nîs için"),
 "pass": ("فِعْلٌ مَاضٍ مَبْنِيٌّ لِلْمَجْهُولِ مَبْنِيٌّ عَلَى الْفَتْحِ", "a past verb in the passive", "meçhul mâzî"),
 "past-w": ("فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الضَّمِّ لِاتِّصَالِهِ بِوَاوِ الْجَمَاعَةِ، وَالْوَاوُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ رَفْعٍ فَاعِلٌ", "a past verb built on ḍamma for the waw of the group, which is its doer", "cemâat vâvı bitiştiği için damme üzere mebnî mâzî; vâv fâil"),
 "past-wt": ("فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الضَّمِّ الْمُقَدَّرِ عَلَى الْأَلِفِ الْمَحْذُوفَةِ لِاتِّصَالِهِ بِوَاوِ الْجَمَاعَةِ، وَالْوَاوُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ رَفْعٍ فَاعِلٌ", "a past verb built on a ḍamma estimated on the dropped alif, for the waw of the group, which is its doer", "cemâat vâvı bitiştiği için düşen elif üzerinde takdîrî damme ile mebnî mâzî; vâv fâil"),
 "past-t": ("فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى السُّكُونِ لِاتِّصَالِهِ بِتَاءِ الْفَاعِلِ، وَالتَّاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ رَفْعٍ فَاعِلٌ", "a past verb built on sukūn; the ta is its doer", "sükûn üzere mebnî mâzî; tâ fâil"),
 "past-n": ("فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى السُّكُونِ لِاتِّصَالِهِ بِـ«نَا» الْفَاعِلِينَ، وَ«نَا» ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ رَفْعٍ فَاعِلٌ", "a past verb built on sukūn; «we» is its doer", "sükûn üzere mebnî mâzî; «nâ» fâil"),
 "past-tm": ("فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى السُّكُونِ لِاتِّصَالِهِ بِضَمِيرِ الرَّفْعِ، وَ«تُمْ» ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ رَفْعٍ فَاعِلٌ", "a past verb built on sukūn; «you» (all) is its doer", "sükûn üzere mebnî mâzî; «tüm» fâil"),
 "raf": ("فِعْلٌ مُضَارِعٌ مَرْفُوعٌ وَعَلَامَةُ رَفْعِهِ الضَّمَّةُ", "a present verb in raf'", "merfû muzâri"),
 "raf-y": ("فِعْلٌ مُضَارِعٌ مَرْفُوعٌ وَعَلَامَةُ رَفْعِهِ الضَّمَّةُ الْمُقَدَّرَةُ عَلَى الْيَاءِ لِلثِّقَلِ", "a present verb in raf' by a ḍamma estimated on the ya", "yâ üzerinde takdîrî damme ile merfû muzâri"),
 "raf-u": ("فِعْلٌ مُضَارِعٌ مَرْفُوعٌ وَعَلَامَةُ رَفْعِهِ الضَّمَّةُ الْمُقَدَّرَةُ عَلَى الْوَاوِ لِلثِّقَلِ", "a present verb in raf' by a ḍamma estimated on the waw", "vâv üzerinde takdîrî damme ile merfû muzâri"),
 "raf-a": ("فِعْلٌ مُضَارِعٌ مَرْفُوعٌ وَعَلَامَةُ رَفْعِهِ الضَّمَّةُ الْمُقَدَّرَةُ عَلَى الْأَلِفِ لِلتَّعَذُّرِ", "a present verb in raf' by a ḍamma estimated on the alif", "elif üzerinde takdîrî damme ile merfû muzâri"),
 "raf-n": ("فِعْلٌ مُضَارِعٌ مَرْفُوعٌ وَعَلَامَةُ رَفْعِهِ ثُبُوتُ النُّونِ لِأَنَّهُ مِنَ الْأَفْعَالِ الْخَمْسَةِ، وَالْوَاوُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ رَفْعٍ فَاعِلٌ", "a present verb in raf' by the standing nun (one of the five verbs), the waw its doer", "nûnun sübûtuyla merfû muzâri (ef'âl-i hamse), vâv fâil"),
 "raf-p": ("فِعْلٌ مُضَارِعٌ مَبْنِيٌّ لِلْمَجْهُولِ مَرْفُوعٌ وَعَلَامَةُ رَفْعِهِ الضَّمَّةُ", "a present verb in the passive, in raf'", "meçhul merfû muzâri"),
 "jazm": ("فِعْلٌ مُضَارِعٌ مَجْزُومٌ بِـ«لَمْ» وَعَلَامَةُ جَزْمِهِ السُّكُونُ", "a present verb in jazm after لَمْ", "«lem» ile meczûm muzâri"),
 "jazm-w": ("فِعْلٌ مُضَارِعٌ مَجْزُومٌ بِـ«لَمْ» وَعَلَامَةُ جَزْمِهِ حَذْفُ النُّونِ لِأَنَّهُ مِنَ الْأَفْعَالِ الْخَمْسَةِ، وَالْوَاوُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ رَفْعٍ فَاعِلٌ", "a present verb in jazm after لَمْ by the dropping of the nun (one of the five verbs), the waw its doer", "«lem» ile nûnun hazfiyle meczûm muzâri (ef'âl-i hamse), vâv fâil"),
 "jazm-n": ("فِعْلٌ مُضَارِعٌ مَجْزُومٌ بِـ«لَا» النَّاهِيَةِ وَعَلَامَةُ جَزْمِهِ السُّكُونُ", "a present verb in jazm after the لَا of forbidding", "nehiy «lâ»sı ile meczûm muzâri"),
 "nasb": ("فِعْلٌ مُضَارِعٌ مَنْصُوبٌ بِـ«{q}» وَعَلَامَةُ نَصْبِهِ الْفَتْحَةُ", "a present verb in nasb after {q}", "«{qt}» ile mansûb muzâri"),
 "nasb-e": ("فِعْلٌ مُضَارِعٌ مَنْصُوبٌ بِـ«{q}» وَعَلَامَةُ نَصْبِهِ الْفَتْحَةُ الْمُقَدَّرَةُ عَلَى الْأَلِفِ لِلتَّعَذُّرِ", "a present verb in nasb after {q}, by a fatḥa estimated on the alif", "«{qt}» ile elif üzerinde takdîrî fetha ile mansûb muzâri"),
 "nasb-n": ("فِعْلٌ مُضَارِعٌ مَنْصُوبٌ بِـ«{q}» وَعَلَامَةُ نَصْبِهِ حَذْفُ النُّونِ لِأَنَّهُ مِنَ الْأَفْعَالِ الْخَمْسَةِ، وَالْوَاوُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ رَفْعٍ فَاعِلٌ", "a present verb in nasb after {q} by the dropping of the nun (one of the five verbs), the waw its doer", "«{qt}» ile nûnun hazfiyle mansûb muzâri (ef'âl-i hamse), vâv fâil"),
 "amr": ("فِعْلُ أَمْرٍ مَبْنِيٌّ عَلَى السُّكُونِ", "an imperative built on sukūn", "sükûn üzere mebnî emir"),
 "amr-y": ("فِعْلُ أَمْرٍ مَبْنِيٌّ عَلَى حَذْفِ حَرْفِ الْعِلَّةِ (الْيَاءِ)", "an imperative built on the dropping of its weak letter (the ya)", "illet harfinin (yâ) hazfi üzere mebnî emir"),
}
VTAG = {"raf": "mudari-marfu", "raf-y": "mudari-marfu", "raf-u": "mudari-marfu", "raf-a": "mudari-marfu", "raf-p": "mudari-marfu", "raf-n": "afal-khamsa", "jazm": "lam-jazim",
        "jazm-w": "lam-jazim", "jazm-n": "la-nahiya", "nasb": "an-masdariyya", "nasb-e": "an-masdariyya", "nasb-n": "an-masdariyya", "amr": "imperative-amr", "amr-y": "imperative-amr"}
PNM = {"هُوَ": ("he", "hüve"), "هِيَ": ("she", "hiye"), "أَنَا": ("I", "ene"), "نَحْنُ": ("we", "nahnü"), "أَنْتَ": ("you", "ente")}
CL = {   # what the clause is
 "sila": ("وَالْجُمْلَةُ صِلَةُ الْمَوْصُولِ لَا مَحَلَّ لَهَا مِنَ الْإِعْرَابِ", "the clause is the ṣila of the relative, with no seat", "cümle mevsûlün sılası, mahalli yoktur"),
 "maqul": ("وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ مَقُولُ الْقَوْلِ", "the clause is what is said, in the seat of nasb", "cümle mekūlü'l-kavl, mahallen mansûb"),
 "kkana": ("وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ خَبَرُ «كَانَ»", "the clause is the predicate of kāna, in the seat of nasb", "cümle kâne'nin haberi, mahallen mansûb"),
 "khab": ("وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ الْمُبْتَدَإِ", "the clause is the predicate, in the seat of raf'", "cümle haber, mahallen merfû"),
 "hal": ("وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ", "the clause is a ḥāl, in the seat of nasb", "cümle hâl, mahallen mansûb"),
 "lamma": ("وَالْجُمْلَةُ فِي مَحَلِّ جَرٍّ بِإِضَافَةِ «لَمَّا» إِلَيْهَا", "the clause is annexed to لَمَّا, in the seat of jarr", "cümle «lemmâ»ya muzâfun ileyh, mahallen mecrûr"),
 "jlamma": ("وَالْجُمْلَةُ جَوَابُ «لَمَّا» لَا مَحَلَّ لَهَا مِنَ الْإِعْرَابِ", "the clause is the answer of لَمَّا, with no seat", "cümle «lemmâ»nın cevabı, mahalli yoktur"),
}
CLT = {"sila": "ism-mawsul", "kkana": "kana-wa-akhawatuha", "hal": "hal", "khab": "mubtada-khabar"}
def VB(full, lex, mean, form, doer="next", pre=None, enc=None, who=None, g=(), cl=None, note=None, p=None, segs=None, q=None, obj="مَفْعُولٌ بِهِ|its object|mef'ûlün bih"):
    """a verb: `form` of VF; `doer`: «next» (it follows), «» (already in the form), or «هُوَ|ar|en|tr»; `enc`/`who` its object pronoun; `cl` of CL or «ar|en|tr»"""
    en, tr = mean.split("|"); fa, fe, ft = VF[form]
    if q: qa, qt = q.split("|"); fa, fe, ft = fa.replace("{q}", qa), fe.replace("{q}", qa.split("»")[0]), ft.replace("{qt}", qt)
    pa, pe, pt = PRE[pre] if pre else ("", "", ""); st = N(full)[2:] if pre else ""
    if enc and pre: st = st[:-len(N(enc))] if st.endswith(N(enc)) else st
    if enc and pre and form == "past-e" and lex in ("hada", "nada") and st: st = st[:-1] + "ى"   # «هَدَاهُمْ» without its pronoun is written «هَدَى»
    da = de = dt = ""
    if doer == "next": da, de, dt = "، وَالْفَاعِلُ بَعْدَهُ", "; its doer follows", "; fâili sonra gelir"
    elif doer == "naib-next": da, de, dt = "، وَنَائِبُ الْفَاعِلِ بَعْدَهُ", "; what stands for its doer follows", "; nâib-i fâili sonra gelir"
    elif doer.startswith("*"): a, e, t = _s(doer[1:]); da, de, dt = "، " + a, "; " + e, "; " + t
    elif doer.startswith("@"):  a, e, t = _s(doer[1:]); da, de, dt = "، يَعُودُ عَلَى " + a, " (" + e + ")", " (" + t + ")"
    elif doer:
        pr, a, e, t = (doer.split("|") + ["", "", ""])[:4]; must = pr in ("أَنَا", "نَحْنُ", "أَنْتَ")
        da = "، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ " + ("وُجُوبًا " if must else "") + "تَقْدِيرُهُ: " + pr + ("، يَعُودُ عَلَى " + a if a else ""); nm = PNM[pr]
        de = "; its doer the hidden «" + ("it" if e.startswith("it:") else nm[0]) + "»" + (" (" + e.replace("it:", "") + ")" if e else ""); dt = "; fâili " + ("vücûben " if must else "") + "gizli «" + nm[1] + "»" + (" (" + t + ")" if t else "")
    ea = ee = et = ""
    if enc:
        a, e, t = _s(who) if who else ["", "", ""]; oa, oe, ot = obj.split("|")
        nun = enc in ("نِي", "ي") and N(full).endswith(N("نِي")); lab = {"ي": "الْيَاءُ", "نِي": "الْيَاءُ"}.get(enc, PRON_AR.get(enc, enc))
        ea = ("، وَالنُّونُ لِلْوِقَايَةِ" if nun else "") + "، وَ" + lab + " ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ " + oa + ("، يَعُودُ عَلَى " + a if a else ""); ee = "; the pronoun" + (" (" + e + ")" if e else "") + " " + oe; et = "; zamir" + (" (" + t + ")" if t else "") + " " + ot
    n = _n3(note); c = _n3("|".join(CL[cl]) if cl in CL else cl)
    ar = pa + (st + " " if pre else "") + fa + ea + da + c[0] + n[0] + "."
    enl = pe + "«" + en + "», " + fe + de + ee + c[1] + n[1] + "."; trl = pt + "«" + tr + "» " + ft + dt + et + c[2] + n[2] + "."
    enl = enl[0].upper() + enl[1:]
    gg = list(g) + ([VTAG[form]] if form in VTAG else []) + (["maful-bihi", "al-bariz-al-muttasil"] if enc else (["al-bariz-al-muttasil"] if form in ("past-w", "past-wt", "past-t", "past-n", "past-tm") else [])) + ([CLT[cl]] if cl in CLT else []) + (["atf-nasaq"] if pre in ("wa", "fa") else [])
    gg = [x for i, x in enumerate(gg) if x not in gg[:i]]
    pf = (pre[:2],) if pre else ()
    if segs is None and form in ("past-w", "past-wt", "jazm-w", "nasb-n"):
        r = N(full); segs = []
        if pre: segs.append(({"wa": "وَ", "fa": "فَ"}[pre[:2]], pre[:2], "conj")); r = r[2:]
        if enc: segs += [(r[:-len(N(enc))], lex, "verb"), (enc, PRON[enc], "pron")]
        else: segs += [(r[:-1], lex, "verb"), (r[-1], "pron-3mp", "pron")]
    if segs is None and form == "raf-n":
        r = N(full); segs = []
        if pre: segs.append(({"wa": "وَ", "fa": "فَ"}[pre[:2]], pre[:2], "conj")); r = r[2:]
        i = r.rindex("ون"); segs += [(r[:i], lex, "verb"), (r[i:i + 3], "pron-3mp", "pron")] + ([(r[i + 3:], PRON[enc], "pron")] if enc else [])
    if segs: return T(full, lex, "verb", gg, ar, enl, trl, p=p, segs=segs)
    return T(full, lex, "verb", gg, ar, enl, trl, p=p, pre=pf, enc=enc)

LET = {"bi": ("بِ", "الْبَاءُ", "The ba", "Bâ"), "li": ("لِ", "اللَّامُ", "The lam", "Lâm")}
def PR(full, k, lex, mean, hang, pre=None, case="jarr", mudaf=False, enc=None, who=None, g=(), note=None, p=None, spos="noun"):
    """بِ / لِ fused with its noun («بِدَعْوَتِهِ»): the jarr letter carries the token, as on the whole shelf"""
    L, la, le, lt = LET[k]; en, tr = mean.split("|"); h = HANG(hang); n = _n3(note); m = _enc(enc, who) if enc else (["، مُضَافٌ", ", annexed", ", muzâf"] if mudaf else ["", "", ""])
    pa, pe, pt = PRE[pre] if pre else ("", "", ""); r = N(full)[2:] if pre else N(full); noun = ("الْ" + r[4:]) if k == "li" and r.startswith("لِلْ") else ("ال" + r[3:]) if k == "li" and r.startswith("لِل") else r[2:]
    if enc: noun = noun[:-len(N(enc))]
    ar = pa + la + " حَرْفُ جَرٍّ، وَ" + noun + " مَجْرُورٌ بِـ«" + L + "» وَعَلَامَةُ جَرِّهِ " + JN[case] + m[0] + J(h[0]) + n[0] + "."
    enl = pe + (le if not pre else le.lower()) + ", a jarr letter; «" + en + "» in " + SE[case] + m[1] + " — the phrase hangs on " + h[1] + n[1] + "."
    trl = pt + lt + " cer harfi; «" + tr + "» " + ST[case] + m[2] + " — câr-mecrûr " + h[2] + " müteallik" + n[2] + "."
    gg = ["huruf-jarr"] + ([SIGN_TAG[case]] if case in SIGN_TAG else []) + (["idafa-definiteness"] if mudaf or enc else []) + (["atf-nasaq"] if pre in ("wa", "fa") else []) + list(g); gg = [x for i, x in enumerate(gg) if x not in gg[:i]]
    return T(full, k, "prep", gg, ar, enl, trl, p=p, pre=((pre[:2],) if pre else ()) + (k,), enc=enc, s=lex, spos=spos)
def H(full, lex, mean, pre=None, note=None, p=None):
    """a jarr letter standing alone; its noun and what it hangs on are told on the noun"""
    en, tr = mean.split("|"); n = _n3(note); pa, pe, pt = PRE[pre] if pre else ("", "", "")
    return T(full, lex, "prep", ["huruf-jarr"] + (["atf-nasaq"] if pre in ("wa", "fa") else []), pa + (N(full)[2:] + " " if pre else "") + "حَرْفُ جَرٍّ" + n[0] + ".", pe + ("a" if pre else "A") + " jarr letter: «" + en + "»" + n[1] + ".",
             pt + "cer harfi".replace("c", "C" if not pre else "c", 1) + ": «" + tr + "»" + n[2] + ".", p=p, pre=((pre[:2],) if pre else ()))
def JH(full, lex, enc, who, hang, mean, pre=None, note=None, p=None, segs=None):
    """a jarr letter with an attached pronoun (JP of the older kit, its governor said by HANG)"""
    a, e, t = _s(who); en, tr = mean.split("|"); h = HANG(hang); n = _n3(note); pa, pe, pt = PRE[pre] if pre else ("", "", ""); lab = "الْيَاءُ" if enc in ("ي", "يَ") else PRON_AR.get(enc, enc)
    f = N(full)[2:] if pre else N(full); f = f[:-len(N(enc))] if f.endswith(N(enc)) else f
    ar = (pa + f + " " if pre else "") + "حَرْفُ جَرٍّ، وَ" + lab + " ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ جَرٍّ" + ("، يَعُودُ عَلَى " + a if a else "") + J(h[0]) + n[0] + "."
    return T(full, lex, "prep", ["huruf-jarr", "al-bariz-al-muttasil"] + (["atf-nasaq"] if pre in ("wa", "fa") else []), ar, pe + ("a" if pre else "A") + " jarr letter with its pronoun" + (" (" + e + ")" if e else "") + " — the phrase hangs on " + h[1] + ": «" + en + "»" + n[1] + ".",
             pt + ("cer" if pre else "Cer") + " harfi; zamir" + (" (" + t + ")" if t else "") + " mahallen mecrûr — câr-mecrûr " + h[2] + " müteallik: «" + tr + "»" + n[2] + ".", p=p, pre=((pre[:2],) if pre else ()), enc=enc, segs=segs)
def O(full, lex, pos, g, line, p=None, pre=(), enc=None, s=None, spos=None, segs=None):
    """any other word, its three lines given whole «ar|en|tr»"""
    a, e, t = _s(line); return T(full, lex, pos, g.split(), a + ".", e + ".", t + ".", p=p, pre=pre, enc=enc, s=s, spos=spos, segs=segs)
def RI(p=None):
    """«رَسُولُ» … «اللهِ» «صَلَّى …»: the four words after the name's first term"""
    return [ALLAH_J(), *SAW(p=p)]
def IBN(case, of, tr=None, g=()):
    """«بْنُ / بْنَ / بْنِ» between two names"""
    a, e, t = _s(of)
    return T({"raf": "بْنُ", "nasb": "بْنَ", "jarr": "بْنِ"}[case], "ibn-bn", "noun", ["naat-sifa", "idafa-definiteness"], "نَعْتٌ لِـ«" + a + "» " + D[case] + "، مُضَافٌ — وَحُذِفَتْ أَلِفُهُ خَطًّا لِوُقُوعِهِ بَيْنَ عَلَمَيْنِ.",
             "An adjective of «" + e + "», in " + CE[case] + ", annexed — its alif dropped in writing between two names: «son of».", "«" + t + "» isminin na'tı, " + CT[case] + ", muzâf — iki alem arasında elifi yazıda düşer: «oğlu».")
NOTAN = "وَلَمْ يُنَوَّنْ لِأَنَّهُ عَلَمٌ مَوْصُوفٌ بِـ«ابْن» مُضَافًا إِلَى عَلَمٍ|no tanwīn: a name described by «ibn» annexed to a name|aleme muzâf «ibn» ile vasfedildiği için tenvinsiz"
def NM(full, lex, role, case, mean, note=None, **kw): return W(full, lex, role, case, mean, note=note, pos="propn", **kw)
NBI = "النَّبِيِّ|the Prophet|Peygamber"

def QAD(p=None): return O("قَدْ", "qad", "part", "qad-harf", "حَرْفُ تَحْقِيقٍ مَبْنِيٌّ عَلَى السُّكُونِ|قَدْ, a particle of realisation|«Kad» tahkîk harfi", p=p)
def THUMMA(): return O("ثُمَّ", "thumma", "part", "atf-nasaq", "حَرْفُ عَطْفٍ لِلتَّرْتِيبِ وَالتَّرَاخِي مَبْنِيٌّ عَلَى الْفَتْحِ|ثُمَّ «then», a conjunction of order after an interval|«Sümme» terâhî ile tertîb bildiren atıf harfi")
def MIN(p=None): return H("مِنْ", "min", "from, of|-den")
def RASUL(case, role, pre=None, **kw): return [W(({"wa": "وَ", "fa": "فَ"}[pre[:2]] if pre else "") + {"raf": "رَسُولُ", "nasb": "رَسُولَ", "jarr": "رَسُولِ"}[case], "rasul", role, case, "the Messenger|Resûl", pre=pre, mudaf=True, **kw)]
CA3 = {"raf": ("رَفْعٍ", "raf'", "merfû"), "nasb": ("نَصْبٍ", "nasb", "mansûb"), "jarr": ("جَرٍّ", "jarr", "mecrûr")}
def SEAT(full, lex, kind, case, office, pos="pron", g="", pre=None, p=None, segs=None, enc=None, note=None):
    """a built noun in the seat of a case: `kind` of KD, `office` «ar|en|tr»"""
    k = {"this": ("اسْمُ إِشَارَةٍ", "a demonstrative", "işaret ismi", "asma-al-ishara-wa-sighuha"), "rel": ("اسْمٌ مَوْصُولٌ", "a relative noun", "ism-i mevsûl", "ism-mawsul"),
         "pron": ("ضَمِيرٌ مُنْفَصِلٌ", "a pronoun standing alone", "munfasıl zamir", "al-mabni-wal-mudmar")}[kind]; oa, oe, ot = _s(office); n = _n3(note)
    pa, pe, pt = PRE[pre] if pre else ("", "", ""); st = N(full)[2:] + " " if pre else ""; b = "السُّكُونِ" if N(full)[-1] in "اْي" else "الْفَتْحِ" if N(full)[-1] == "َ" else "الْكَسْرِ" if N(full)[-1] == "ِ" else "الضَّمِّ"
    ce, cx, ct = CA3[case]; en = pe + k[1] + ", built, in the seat of " + cx + ": " + oe + n[1] + "."; tr = pt + k[2] + ", mebnî, mahallen " + ct + ": " + ot + n[2] + "."
    return T(full, lex, pos, [k[3]] + g.split(), pa + st + k[0] + " مَبْنِيٌّ عَلَى " + b + " فِي مَحَلِّ " + ce + " " + oa + n[0] + ".", en[0].upper() + en[1:], tr[0].upper() + tr[1:], p=p, pre=((pre[:2],) if pre else ()), segs=segs, enc=enc)
def LA(pre=None, p=None):
    pa, pe, pt = PRE[pre] if pre else ("", "", ""); return O(({"wa": "وَ", "fa": "فَ"}[pre[:2]] if pre else "") + "لَا", "la-nafiya", "part", "la-nafiya" + (" atf-nasaq" if pre in ("wa", "fa") else ""), pa + ("لَا " if pre else "") + "حَرْفُ نَفْيٍ مَبْنِيٌّ عَلَى السُّكُونِ|" + (pe + "لَا, a particle of negation" if pre else "لَا, a particle of negation") + "|" + pt + "«lâ» nefy harfi", p=p, pre=((pre[:2],) if pre else ()))
def LAM(pre=None):
    pa, pe, pt = PRE[pre] if pre else ("", "", ""); return O(({"wa": "وَ", "fa": "فَ"}[pre[:2]] if pre else "") + "لَمْ", "lam-jazima", "part", "lam-jazim" + (" atf-nasaq" if pre in ("wa", "fa") else ""), pa + ("لَمْ " if pre else "") + "حَرْفُ نَفْيٍ وَجَزْمٍ وَقَلْبٍ مَبْنِيٌّ عَلَى السُّكُونِ|" + pe + "لَمْ, a particle of negation and jazm that turns the present to the past|" + pt + "«lem» nefy, cezm ve kalb harfi", pre=((pre[:2],) if pre else ()))
def LANF(p=None): return O("لَا", "la-nafiya", "part", "la-nafiya-lil-jins", "نَافِيَةٌ لِلْجِنْسِ حَرْفٌ مَبْنِيٌّ عَلَى السُّكُونِ تَعْمَلُ عَمَلَ «إِنَّ»|لَا that denies the whole kind; it works like inna|Cinsi nefyeden «lâ»; «inne» gibi amel eder", p=p)
def LAN(full, lex, mean):
    en, tr = mean.split("|"); return O(full, lex, "noun", "la-nafiya-lil-jins", "اسْمُ «لَا» مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ نَصْبٍ|The noun of لَا, built on fatḥa, in the seat of nasb: «no " + en + "»|«Lâ»nın ismi, fetha üzere mebnî, mahallen mansûb: «hiçbir " + tr + "»")
def INNA(full, segs, noun=None, pre=None, note=None, p=None):
    """إِنَّ, alone or with its noun as a pronoun («إِنَّهُمْ»): `noun` = «ar|en|tr» of the pronoun"""
    pa, pe, pt = PRE[pre] if pre else ("", "", ""); n = _n3(note); a, e, t = _s(noun) if noun else ("", "", "")
    return T(full, "inna", "part", ["inna-wa-akhawatuha"] + (["al-bariz-al-muttasil"] if noun else []), pa + ("إِنَّ " if pre or noun else "") + "حَرْفُ تَوْكِيدٍ وَنَصْبٍ" + ("، وَ" + a + " ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ اسْمُ «إِنَّ»" if noun else "") + n[0] + ".",
             pe + "إِنَّ, a particle of emphasis and nasb" + ("; the pronoun (" + e + ") is its noun, in the seat of nasb" if noun else "") + n[1] + ".", pt + "«inne» te'kîd ve nasb harfi" + ("; zamir (" + t + ") ismi, mahallen mansûb" if noun else "") + n[2] + ".", p=p, segs=segs)
def ANNA(line, p=None): return O("أَنَّ", "anna", "part", "inna-wa-akhawatuha", "حَرْفُ تَوْكِيدٍ وَنَصْبٍ وَمَصْدَرٍ، وَالْمَصْدَرُ الْمُؤَوَّلُ " + "|".join(x + y for x, y in zip(("", "«That», a particle of emphasis, nasb and the maṣdar; what it makes ", "«Enne» te'kîd, nasb ve masdar harfi; te'vîl edilen masdar "), _s(line))), p=p)
def AN(line="", p=None):
    a, e, t = _s(line) if line else ("", "", ""); return O("أَنْ", "an-masdariyya", "part", "an-masdariyya", "حَرْفُ مَصْدَرٍ وَنَصْبٍ مَبْنِيٌّ عَلَى السُّكُونِ" + ("، وَالْمَصْدَرُ الْمُؤَوَّلُ " + a if a else "") + "|أَنْ, the particle of the maṣdar that gives nasb" + ("; the maṣdar so made " + e if e else "") + "|«En» masdariyye, nasb harfi" + ("; te'vîl edilen masdar " + t if t else ""), p=p)
def ABU(case, role, of="", p=None, pre=None, **kw):
    """«أَبُو / أَبَا / أَبِي» of a kunya, annexed"""
    f = {"raf": "أَبُو", "nasb": "أَبَا", "jarr": "أَبِي"}[case]
    return W(({"wa": "وَ", "fa": "فَ"}[pre[:2]] if pre else "") + f, "ab", role, case + "-5", "Abū|Ebû", of, pre=pre, mudaf=True, p=p, **kw)
def TALIB(p=None): return W("طَالِبٍ", "talib-name", "mi", "jarr", "Ṭālib|Tâlib", p=p, pos="propn")
def YA(p=None): return O("يَا", "ya-nida", "part", "vocative-munada", "حَرْفُ نِدَاءٍ مَبْنِيٌّ عَلَى السُّكُونِ|«Yā», the particle of calling|«Yâ» nidâ harfi", p=p)
def TAALA(p=None):
    return T("تَعَالَى", "taala", "verb", ["form-vi-verbs", "naqis-verbs", "jumla-mutarida"], "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ الْمُقَدَّرِ عَلَى الْأَلِفِ لِلتَّعَذُّرِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى اللهِ — وَالْجُمْلَةُ مُعْتَرِضَةٌ لِلتَّعْظِيمِ لَا مَحَلَّ لَهَا.",
             "«Exalted is He», a past verb built on a fatḥa estimated on the alif; its doer the hidden «He» (Allah) — a parenthetic clause of glorification, with no seat.", "«teâlâ» elif üzerinde takdîrî fetha ile mebnî mâzî; fâili gizli «hüve» (Allah) — ta'zîm için ara cümle, mahalli yoktur.", p=p)
def ALLAH(case, role, p=None):
    """the name of Allah as a doer, an object or after a jarr letter: «lafza-i celâl» first, then its office"""
    L = {"fail": ("فَاعِلٌ مَرْفُوعٌ بِالضَّمَّةِ", "the doer, in raf'", "fâil, merfû", "fail"), "mi": ("مُضَافٌ إِلَيْهِ مَجْرُورٌ بِالْكَسْرَةِ", "the second term of the idafa, in jarr", "muzâfun ileyh, mecrûr", "idafa-definiteness")}[role]
    return T("اللهُ" if case == "raf" else "اللهِ", "allah", "propn", [L[3]], "لَفْظُ الْجَلَالَةِ " + L[0] + ".", "The name of Allah, " + L[1] + ".", "Lafza-i celâl, " + L[2] + ".", p=p)
def LAMMA(pre="fa", ans="", p=None):
    a, e, t = _s(ans); pa, pe, pt = PRE[pre]; w = {"wa": "وَ", "fa": "فَ"}[pre[:2]]
    return T(w + "لَمَّا", "lamma", "part", ["maful-fih"], pa + "لَمَّا ظَرْفٌ بِمَعْنَى «حِينَ» مُتَضَمِّنٌ مَعْنَى الشَّرْطِ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ مُتَعَلِّقٌ بِجَوَابِهِ «" + a + "».",
             pe + "لَمَّا «when», an adverb with the sense of a condition, in the seat of nasb; it hangs on its answer «" + e + "».", pt + "«lemmâ» şart mânâlı zaman zarfı, mahallen mansûb; cevabı «" + t + "» fiiline müteallik.", p=p, pre=(pre[:2],))

# --- paradigms: a stored verb of the shelf with its radicals changed (the way of ch135 / ch139)
def cells(key, subs, **up):
    """the paradigm of `key` anywhere on the shelf, each (old, new) letter changed in every cell; `up` = masdar, ismFail, ismMaful, note …"""
    assert not any(a in "متنويا" for a, _ in subs), (key, "a letter of the endings is not a radical to swap: «أَقَمْتُمْ» would give «أَغَرْتُرْ»")
    for f in sorted((ROOT / "content/samples").glob("*/morphology.json")):
        v = _json.loads(f.read_text(encoding="utf-8")).get("verbs", {})
        if key in v: d = _json.loads(_json.dumps(v[key], ensure_ascii=False)); break
    else: raise KeyError(key)
    def r(x):
        if not isinstance(x, str): return x
        for i, (a, b) in enumerate(subs): x = x.replace(a, chr(0xE000 + i))
        for i, (a, b) in enumerate(subs): x = x.replace(chr(0xE000 + i), b)
        return x
    for c in ("mazi", "mudari", "amr", "mansub", "majzum", "majzum2", "majhulMazi", "majhulMudari"):
        if c in d: d[c] = [r(x) for x in d[c]] if isinstance(d[c], list) else r(d[c])
    d.update(up); return d
