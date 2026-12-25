"""nukat491_common — eight classical tales whose point is a rule of grammar (v491-STA), each ONE received passage.

  adhkiya-al-asmai-wa-al-qirba    Ibn al-Jawzī, al-Adhkiyāʾ p. 197        one word of the five nouns in three cases
  iqd-shurayh-wa-al-mirath        Ibn ʿAbd Rabbih, al-ʿIqd 2:310          a father and a brother left behind
  iqd-al-shabi-wa-al-hajjaj       al-ʿIqd 2:6                             «ألفين» and «ألفان»
  hamqa-al-qassab-wa-al-nahwi     Ibn al-Jawzī, Akhbār al-ḥamqā p. 122    the butcher's dual
  uyun-al-arabi-fi-al-suq         Ibn Qutayba, ʿUyūn al-akhbār 2:174      they err and they gain
  uyun-ziyad-wa-al-mirath         ʿUyūn al-akhbār 2:174                   «إن أبينا هلك»
  iqd-abu-bakr-wa-bai-al-thawb    al-ʿIqd 2:322                           a missing wāw
  hamqa-abu-alqama-wa-al-tabib    Akhbār al-ḥamqā p. 123                  strange words, paid back

The kit is v380's (uyun380_common.py) over v376-STO's, untouched: the span guard, the vowels guard and the owner's spelling rules. Added here:

  LAHN()   a word the tale quotes as somebody's mistake. It stays exactly as received; the token carries `lahn: true` and one short line on the right
           form, and its iʿrāb line opens with «لَحْنٌ مَحْكِيٌّ» (a made-up word: «لَفْظٌ مَوْضُوعٌ مَحْكِيٌّ») and gives no case as fact. tools/validate_content.py holds both; no question of the app may
           take such a word as its key (Lahn491.quoted on the page, qissa_core/lahn491.py in Python).
  LINK()   the one word of a tale that shows the rule: its first grammar link is the note, and the note names the tale back (field «tales»).
"""
import json
import uyun380_common as _u
from uyun380_common import *               # noqa: F401,F403
from uyun380_common import _k, _ns, ROOT, VK

SLUGS491 = tuple(json.loads((ROOT / "research/stories491.json").read_text(encoding="utf-8"))["slugs"])
_k.SLUGS376 = tuple(sorted(set(_k.SLUGS376) | set(SLUGS491))); _ns["SLUGS376"] = _k.SLUGS376
_k.PUBLISHED = "2026-12-25"

VK.update({
 "ptum": ("فِعْلٌ مَاضٍ مَبْنِيٌّ لِلْمَجْهُولِ مَبْنِيٌّ عَلَى السُّكُونِ لِاتِّصَالِهِ بِضَمِيرِ الرَّفْعِ الْمُتَحَرِّكِ، وَتُمْ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ نَائِبُ فَاعِلٍ",
          "A past verb in the passive, built on sukūn because a moving raf' pronoun is attached; تُمْ («you») is its deputy doer, in the seat of raf'",
          "Meçhul mâzî, harekeli ref zamiri bitiştiği için sükûn üzere mebnî; «tüm» (siz) nâib-i fâildir, mahallen merfû"),
 "usjuh": ("فِعْلٌ مُضَارِعٌ مَنْصُوبٌ بِـ«أَنْ» مُضْمَرَةً بَعْدَ لَامِ الْجُحُودِ وَعَلَامَةُ نَصْبِهِ الْفَتْحَةُ", "a present verb in nasb by a hidden أَنْ after the lam of denial, by the fatḥa",
           "cühûd lâmından sonra gizli «en» ile mansûb muzâri, fetha ile"),
})
LAM_JUH = ("اللَّامُ لَامُ الْجُحُودِ، حَرْفُ جَرٍّ بَعْدَ كَوْنٍ مَنْفِيٍّ، وَ", "The lam of denial, a jarr letter after «was not»; ", "Cühûd lâmı, nefyedilmiş «kâne»den sonra gelen cer harfi; ")

_k.NAQ["usatf"] = ("فِعْلٌ مُضَارِعٌ نَاقِصٌ مَعْطُوفٌ عَلَى الْمَنْصُوبِ قَبْلَهُ مَنْصُوبٌ وَعَلَامَةُ نَصْبِهِ الْفَتْحَةُ", "An incomplete present verb conjoined to the one in nasb before it, in nasb by the fatḥa",
                    "Önceki mansûba ma'tûf, nâkıs mansûb muzâri, fetha ile")

LAHN_AR = "لَحْنٌ مَحْكِيٌّ"; MADE_AR = "لَفْظٌ مَوْضُوعٌ مَحْكِيٌّ"      # a wrong ending; a word made up in the tale
def LAHN(t, right, en, tr, why=("", "", ""), g=()):
    """`t` = the token as the DSL makes it; `right` = the right form, vowelled (or None where the fault is not one of ending);
    en / tr = who says it and what it was meant to be; `why` (ar, en, tr) = the rule in a few words"""
    a = (LAHN_AR if right else MADE_AR) + "، أُبْقِيَ كَمَا قِيلَ" + ("، وَصَوَابُهُ «" + right + "»" if right else "") + why[0] + "."
    e = ("A mistake quoted on purpose" if right else "A made-up word, quoted on purpose") + ", kept as it was said: " + en + (". The right form is «" + right + "»" + why[1] if right else "") + "."
    r = ("Bilerek aktarılan bir hata" if right else "Bilerek aktarılan uydurma bir söz") + ", söylendiği gibi bırakıldı: " + tr + ("; doğrusu «" + right + "»" + why[2] if right else "") + "."
    t["irab"] = {"ar": a, "en": e, "tr": r}
    t["grammar"] = list(g) or [x for x in t.get("grammar", []) if x in ("five-nouns", "al-muthanna", "huruf-jarr")]
    t["lahn"] = True
    t["lahnNote"] = {"ar": "الصَّوَابُ: «" + right + "»" + why[0], "en": "The right form: «" + right + "»" + why[1], "tr": "Doğrusu: «" + right + "»" + why[2]} if right else \
                    {"ar": "لَفْظٌ لَيْسَ مِنَ الْكَلَامِ" + why[0], "en": "Not a word of the language" + why[1], "tr": "Dilde olmayan bir söz" + why[2]}
    return t
def LINK(t, note):
    """this word opens the note: its first grammar link"""
    t["grammar"] = [note] + [x for x in t.get("grammar", []) if x != note]
    return t
def WA_AN(name=None):
    """«وَعَنْ» at the head of a report: the phrase hangs on a verb left out"""
    return PART("وَعَنْ", "an", "حَرْفُ جَرٍّ — وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِفِعْلٍ مَحْذُوفٍ تَقْدِيرُهُ: يُرْوَى.",
                "عَنْ «from», a jarr letter; the phrase hangs on a verb left out: «it is related».", "«an» cer harfi; câr-mecrûr mahzûf «rivayet edilir» fiiline müteallik.",
                ["huruf-jarr", "hadhf-wa-taqdir"], pre=("wa-isti",), pos="prep")
def ANA_LI(ref_ar, ref_en, ref_tr, hang_ar, hang_en, hang_tr, p=None):
    """«لِي»"""
    return tok("لِي", "li", "prep", ["huruf-jarr", "al-bariz-al-muttasil", "ya-al-mutakallim"],
               "اللَّامُ حَرْفُ جَرٍّ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ، يَعُودُ عَلَى " + ref_ar + " — وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ " + hang_ar + ".",
               "The lam is a jarr letter and the ya («me», " + ref_en + ") is in the seat of jarr; the phrase hangs on " + hang_en + ".",
               "Lâm cer harfi; yâ (" + ref_tr + ") bitişik zamir, mahallen mecrûr; câr-mecrûr " + hang_tr + " müteallik.", punct=p, segments=[seg("لِ", "li", "prep"), seg("ي", "pron-1s", "pron")])
def MIMMA(hang, p=None):
    """«مِمَّا»: from what"""
    return PART("مِمَّا", "min", "«مِنْ» حَرْفُ جَرٍّ أُدْغِمَتْ نُونُهُ، وَ«مَا» اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ " + hang[0] + ".",
                "مِنْ «than», a jarr letter whose nūn runs into the relative مَا «what», in the seat of jarr; the phrase hangs on " + hang[1] + ".",
                "«min» cer harfi, nûnu ism-i mevsûl «mâ»ya idgam edildi; «mâ» mahallen mecrûr; câr-mecrûr " + hang[2] + " müteallik.", ["huruf-jarr", "ism-mawsul"], pos="prep", p=p)

_fin = _u.finish
def finish(SLUG, TITLES, CHAPS, *a, **k):
    n = [t for S in CHAPS for s in S for t in s["tokens"] if t.get("lahn")]
    for S in CHAPS:
        for s in S:
            for t in s["tokens"]:   # a name given with its own quotation marks is not quoted twice; the bare verb of «عَافَاكَ» is written «عَافَى»
                t["irab"]["tr"] = t["irab"]["tr"].replace("««", "«").replace("»»", "»"); t["irab"]["ar"] = t["irab"]["ar"].replace("وَعَافَا فِعْلٌ", "وَعَافَى فِعْلٌ")
                if t["irab"]["ar"].startswith(VK["usjuh"][0]):      # the kit's openings of a line pass over a jarr letter fused to a verb
                    t["irab"] = {"ar": LAM_JUH[0] + t["surface"]["full"][2:] + " " + t["irab"]["ar"], "en": LAM_JUH[1] + t["irab"]["en"][0].lower() + t["irab"]["en"][1:], "tr": LAM_JUH[2] + t["irab"]["tr"]}
    for t in n: assert t["irab"]["ar"].startswith((LAHN_AR, MADE_AR)) and all(len(v) <= 160 for v in t["lahnNote"].values()), (SLUG, t["surface"]["full"], t["lahnNote"])
    print(SLUG, "—", len(n), "quoted mistake(s):", " ".join(t["surface"]["full"] for t in n) or "none")
    return _fin(SLUG, TITLES, CHAPS, *a, **k)
