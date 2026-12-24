"""Who governs this word, read off the sentence's own iʿrāb lines — the twin of AmilEngine380 in prototype/reader.html (v380-AMIL).

Until v488 the page tested the WHOLE line of a word for «مفعول به» or «فاعل», so the clause about an attached pronoun («وَالْهَاءُ ضَمِيرٌ … مَفْعُولٌ بِهِ») was taken as said of the
verb that carries it, and the verb was shown as governed by the nearest verb before it. Here only the clause about the word itself is read, and where the lines do not settle the governor
the answer is «unclear».

The doctrine is al-Birgiwī's, Iẓhār al-asrār, on the governors (research/sources/izhar-al-asrar-matn-lithograph.txt, line 55): the abstract governor is two, «الأول رافع المبتدأ والخبر
وهو التجرد عن العوامل اللفظية … والثاني رافع الفعل المضارع». A verb is therefore never the doer or the object of another verb; its governor is a particle, the bareness, or none.

A token is (word, line, punct). word(tokens, i) -> {kind, amil?, rel?, via?} ; pairs(tokens) -> [(amil, mamul, gov, rel)], the word itself where the
governing letter is fused to it. As a program: python3 -m qissa_core.core_grammar.nahw.amil FILE compares the page's own answers, a sentence a line.
"""
from __future__ import annotations

import json
import re
import sys
import unicodedata

_H = re.compile("[\u064b-\u0652\u0670\u0640]")
_L = re.compile("[^\u0621-\u064a]")


def bare(x: str) -> str:
    return _L.sub("", _H.sub("", unicodedata.normalize("NFC", x or "")))


def fold(x: str) -> str:
    return re.sub("[أإآٱ]", "ا", bare(x))


_LET = {"واو": "و", "فاء": "ف", "باء": "ب", "لام": "ل", "كاف": "ك", "همزة": "أ", "سين": "س", "تاء": "ت", "من": "م", "عن": "ع", "في": "ف", "على": "ع", "إلى": "إ", "و": "و", "ف": "ف", "ب": "ب", "ل": "ل", "ك": "ك"}
# where the line leaves the word and speaks of something else: an attached or hidden pronoun, the clause, what the phrase hangs on
_STOP = re.compile(r"^(?:و)?(?:(?:ال)?(?:هاء|تاء|واو|ألف|ياء|كاف|نون|ميم|ضمير|فاعل|جار|جملة|ظرف|شبه|مصدر المؤول|مصدر المؤول|مبتدأ محذوف|خبر محذوف)(?: |$|:)|(?:هم|هما|هن|ه|ها|هو|هي|كم|كما|نا|ي|ك)(?: |$)|نائب الفاعل|نون الوقاية|واو الجماعة|ألف الاثنين|ياء المتكلم|حرف المضارعة|يعود|عائد|تقديره|متعلق|علامة|هو مضاف)")
_DEFST = re.compile(r"^و(?:ال)(?:فاعل|هاء|تاء|واو|ألف|ياء|كاف|نون|ميم|ضمير|جار|جملة|ظرف|شبه|مصدر|خبر|مبتدأ|مفعول)|^والفعل")


def clauses(line: str):
    s = _H.sub("", unicodedata.normalize("NFC", line or ""))
    s = re.sub(r"\([^)]*\)", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"^((?:ال)?(?:واو|فاء) [ء-ي]+، و?)?((?:ال)?(?:باء|لام|كاف|تاء|واو) (?:حرف جر|جارة)) و", r"\1\2، و", s)
    out = []
    for part in re.split(r"(—)", s):
        if part == "—":
            out.append("—")
            continue
        out += [x.strip() for x in re.split(r"[،؛.]", part) if x.strip()]
    return out


def own(word: str, line: str):
    """(self letter: 'jarr' | 'jazm' | 'zaid' | '', the clause about the word, muḍāf?, everything said)"""
    c = clauses(line)
    w = bare(word)
    i, me = 0, ""
    while i < len(c) - 1 and c[i] != "—":
        m = re.match(r"^«?(?:ال)?([ء-ي]+)»? ", c[i] + " ")
        k = m.group(1) if m else ""
        nxt = c[i + 1]
        if not m or k not in _LET or nxt == "—" or not w.startswith(_LET[k]) or len(w) < 2:
            break
        if k in ("من", "عن", "في", "على", "إلى") and w in ("من", "عن", "في", "على", "إلى"):
            break
        if re.match(r"^(?:و)?(?:ال)?(?:جار|ضمير|هاء|ياء|كاف|نا|هم)(?: |$)", nxt) and "مجرور" not in nxt.split(" ")[-1:]:
            break
        if "لام الأمر" in c[i] or "الأمر" in c[i] and k == "لام":
            me = "jazm"
        elif re.search(r"(?:^| )و?جر(?: |$)|جارة|للجر", c[i]):
            me = "zaid" if "زائد" in c[i] else "jarr"
            if "قسم" in c[i]:
                me = "jarr"
        w = w[len(_LET[k]):]
        i += 1
    seg, mudaf, dash = [], False, False
    for j in range(i, len(c)):
        x = c[j]
        if x == "—":
            if seg and (_role(" ، ".join(seg)) or _kind(" ، ".join(seg))):
                dash = True
            if dash:
                break
            continue
        if j > i and (_STOP.match(x) or _DEFST.match(x)):
            break
        if re.match(r"^(?:و)?(?:هو )?مضاف(?: |$)(?!إليه)", x):
            mudaf = True
            continue
        if j == i and i > 0:
            x = re.sub(r"^و(?=[«ء-ي]{2})", "", x)
        seg.append(x)
    o = " ، ".join(seg)
    if not me and i and "مجرور" in o and re.match(r"^«?(?:ال)?(?:باء|لام|كاف)»? ", c[i - 1]):
        me = "jarr"
    if re.search(r"(?:^| )مضاف(?! إليه)(?: |$)", o):
        mudaf = True
    if re.search(r"وهو مضاف|، مضاف(?! إليه)|(?:^| )مضاف وما بعده", " ".join(c)):
        mudaf = True
    return me, o, mudaf, " ، ".join(c)


def _kind(o: str) -> str:
    if re.search(r"(?:^| )اسم فعل(?: |$)", o):
        return "ismfil"
    if re.search(r"(?:^|[ «و])فعل (?:ماض|مضارع|أمر|الأمر|ناقص|جامد|شرط|تعجب|مبني|مجهول|من)", o) or re.match(r"^«?(?:[ء-ي]+»? )?فعل(?: |$)", o):
        return "naqis" if re.search(r"ناقص", o) else "verb"
    if re.match(r"^(?:و)?(?:«?[ء-ي]+»? )?(?:ماض|مضارع|أمر)(?: |$)", o) and re.search(r"مبني|مرفوع|منصوب|مجزوم|في محل", o):
        return "naqis" if "ناقص" in o else "verb"
    if re.search(r"(?:^|[ «و])حرف(?:ان)?(?: |$)", o) or re.search(r"^«?[ء-ي]*»? ?(?:نافية|ناهية|زائدة|عاطفة|استئنافية|مصدرية|كافة|أداة|رابطة|حالية|لام )", o):
        return "harf"
    return ""


_ROLES = [
    ("tabi", r"(?:^|[ و])(?:نعت|صفة|معطوف|المعطوف|بدل|توكيد|عطف بيان)(?: |$)"),
    ("naib", r"نائب (?:عن )?(?:ال)?فاعل"), ("mutlaq", r"مفعول مطلق|نائب عن المفعول المطلق|نائب عن المصدر"), ("lah", r"مفعول (?:لأجله|له)"),
    ("maah", r"مفعول معه"), ("thani", r"مفعول(?: به)? (?:ثان|ثالث)|المفعول (?:به )?الثاني"), ("maful", r"مفعول (?:به|أول)"), ("zarf", r"(?:^|[ و])ظرف|مفعول فيه"),
    ("ismInna", r"اسم «?(?:إن|أن|لكن|كأن|ليت|لعل|لا)»?(?: |$)"), ("khabarInna", r"خبر «?(?:إن|أن|لكن|كأن|ليت|لعل|لا)»?(?: |$)"),
    ("ismKana", r"اسم «?(?:كان|ليس|صار|يصير|تصير|يكون|تكون|يكن|تكن|كانت|كانوا|أصبح|أمسى|أضحى|ظل|بات|زال|يزال|دام|كن|كاد|يكاد|عسى|ما)»?(?: |$)"),
    ("khabarKana", r"خبر «?(?:كان|ليس|صار|يصير|تصير|يكون|تكون|يكن|تكن|كانت|كانوا|أصبح|أمسى|أضحى|ظل|بات|زال|يزال|دام|كن|كاد|يكاد|عسى|ما)»?(?: |$)"),
    ("mubtada", r"(?:^|[ و])مبتدأ(?: |$)"), ("khabar", r"(?:^|[ و])خبر(?: |$)"), ("fail", r"(?:^|[ و])فاعل(?: |$)"),
    ("mudafIlayh", r"مضاف إليه|بالإضافة"), ("hal", r"(?:^|[ و])حال(?: |$)"), ("tamyiz", r"تمييز"), ("munada", r"(?:^|[ و])منادى"), ("mustathna", r"(?:^|[ و])مستثنى"),
    ("majrur", r"(?:^|[ و])(?:اسم )?مجرور|في محل جر"),
]
_ROLES = [(k, re.compile(r)) for k, r in _ROLES]


def _role(o: str) -> str:
    best, at = "", 10 ** 9
    for k, r in _ROLES:
        m = r.search(o)
        if not m:
            continue
        a = m.start() + (o[m.start():m.start() + 1] in (" ", "و")) + (5000 if k == "majrur" else 0)   # «خبر ليس مجرور لفظًا»: the office is named beside the case
        if a < at:
            best, at = k, a
    return best


_BY = re.compile(r"(?:منصوب|مجزوم|مجرور|في محل جر|في محل جزم|في محل نصب|خفض)(?: محلا| لفظا)? ?ب ?«?([ء-ي]+)»?")
_SAYFAIL = re.compile(r"(?:^| )(?:و)?(?:الفاعل|فاعله)(?: ضمير)? ?(?:مستتر|محذوف|ضمير|:)|(?:ضمير|الجماعة|التاء|النون|الألف|نا)[^،]*(?:في محل رفع|مرفوع)[^،]* فاعل|ضمير[^،]*فاعل")
_SAYNAIB = re.compile(r"(?:نائب الفاعل|نائب فاعله)(?: ضمير)? ?(?:مستتر|محذوف|ضمير|:)|ضمير[^،]*نائب (?:ال)?فاعل")
_SAYOBJ = re.compile(r"(?:ضمير|الهاء|الياء|الكاف|نا|ها|هم)[^،]*(?:في محل نصب|مفعول به)|المفعول (?:به )?(?:محذوف|ضمير)|مفعوله محذوف|مفعول (?:به )?أول")
_PASSIVE = re.compile(r"للمجهول|للمفعول|لم يسم فاعله|لما لم يسم|مجهول")
_END = re.compile(r"[.؟!؛]")
_NAMES = {"fail": r"فاعل(?: مرفوع)? ?(?:ل|لـ|لـ?ـ)?ـ? ?«([^»]+)»", "maful": r"مفعول به(?: ثان| أول| مقدم)?[^،«]{0,24}ل ?«([^»]+)»", "any": r"(?:متعلق(?:ان|ة)?|عامله|والعامل فيه|ناصبه) ?(?:هو )?ب? ?«([^»]+)»"}
_NAMES = {k: re.compile(v) for k, v in _NAMES.items()}

GOVS = {"harfjarr": "jarr", "nasikh": "nasikh", "naqis": "kana", "verb": "verb", "mudaf": "mudaf", "jazm": "jazm", "nasb": "nasb"}


def read(tokens):
    R = []
    for t in tokens:
        w, line = t[0], t[1]
        me, o, mudaf, all_ = own(w, line)
        k = _kind(o)
        if k == "verb" and re.search(r"فعل [ء-ي]+ ناقص", all_):
            k = "naqis"
        r = "" if k in ("verb", "naqis", "harf") else _role(o)
        if r == "maful" and re.search(r"المفعول (?:به )?الثاني", all_):
            r = "thani"
        x = {"w": w, "me": me, "own": o, "kind": k, "role": r, "mudaf": mudaf and k != "harf", "all": all_, "p": t[2] if len(t) > 2 else "", "line": bool(line)}
        if k in ("verb", "naqis"):
            x["passive"] = bool(_PASSIVE.search(all_))
            x["fail"] = -2 if (_SAYNAIB if x["passive"] else _SAYFAIL).search(all_) else None
            x["maful"] = -2 if _SAYOBJ.search(all_) else None
            x["ism"] = -2 if re.search(r"اسم(?:ها|ه)? ?(?:ضمير|مستتر|محذوف|:)|ضمير[^،]*اسم", all_) else None
        x["jarr"] = k == "harf" and bool(re.search(r"(?:^| )(?:حرف|حرفا) (?:جر|خفض)|حرف [ء-ي ]*وجر(?: |$)|حرف [ء-ي]+ جار", o))
        x["nasikh"] = k == "harf" and bool(re.search(r"مشبه بالفعل|حرف [ء-ي]+ ونصب|ناسخ|النافية للجنس|لنفي الجنس|نافية للجنس", all_))
        R.append(x)
    return R


def _find(R, i, name, both=False):
    n = fold(name)
    if not n:
        return -1
    ok = lambda j: fold(R[j]["w"]) == n or (len(n) > 2 and fold(R[j]["w"]).endswith(n)) or (len(n) > 3 and fold(R[j]["w"]).startswith(n))
    for j in range(i - 1, -1, -1):
        if ok(j):
            return j
    if both:
        for j in range(i + 1, len(R)):
            if ok(j):
                return j
    return -1


def solve(tokens):
    """one answer a word, in reading order: {kind, amil, rel, via}"""
    R, A = read(tokens), []
    verbs = [j for j, x in enumerate(R) if x["kind"] in ("verb", "naqis")]

    def cut(i, j):   # a full stop between the two
        return any(_END.search(R[q]["p"] or "") for q in range(min(i, j), max(i, j)))
    for i, x in enumerate(R):
        y = _one(R, A, i, x, verbs, cut)
        A.append({"kind": "mebni", "amil": None} if y and y["kind"] == "unclear" and x["kind"] != "verb" and x["kind"] != "naqis" and "مبني" in x["own"] else y)   # a built noun whose place is not settled is still built
    return A


def _un():
    return {"kind": "unclear", "amil": None}


def _g(j, rel, via=""):
    return {"kind": "amil", "amil": j, "rel": rel, "via": via}


def _one(R, A, i, x, verbs, cut):
    if not x["line"]:
        return None
    o, k, r = x["own"], x["kind"], x["role"]
    by = _BY.search(o)
    if k in ("verb", "naqis"):
        if re.search(r"فعل ماض|فعل أمر|ماض |أمر ", o + " ") and not re.search(r"مضارع", o):
            return {"kind": "mebni", "amil": None}
        if re.search(r"مجزوم|في محل جزم|منصوب|في محل نصب", o):
            if x["me"] == "jazm":
                return {"kind": "self", "amil": None}
            if re.search(r"مضمرة|محذوفة|مقدرة وجوبا", o) and re.search(r"منصوب", o):
                return {"kind": "hidden", "amil": None, "via": "an"}
            if by and by.group(1) not in ("حذف", "سكون", "السكون", "الفتحة", "فتحة", "ثبوت"):
                j = _find(R, i, by.group(1))
                if j >= 0 and R[j]["kind"] not in ("verb", "naqis") and not cut(i, j):
                    return _g(j, None, "named")
            jz = "مجزوم" in o or "جزم" in o
            m = re.search(r"(?:معطوف|لعطفه|عطفا) على ?«?([ء-ي]+)»?", o)
            if m:
                j = _find(R, i, m.group(1))
                return {"kind": "tabi", "amil": j if j >= 0 else None}
            if i and not cut(i, i - 1) and R[i - 1]["kind"] not in ("verb", "naqis") and re.match(r"^[وفأ]*(?:لم|لما)$" if jz else r"^[وف]?[بلك]?(?:أن|ألا|لن|كي|لئلا|إذن)$", bare(R[i - 1]["w"])) and not R[i - 1]["nasikh"]:
                return _g(i - 1, None, "adjacent")
            for j in range(i - 1, max(-1, i - 4), -1):
                if R[j]["kind"] in ("verb", "naqis") or cut(i, j):
                    break
                if R[j]["kind"] == "harf" and re.search(r"جزم|جازمة|ناهية|شرط" if jz else r"نصب|ناصبة", R[j]["all"]) and not R[j]["nasikh"]:
                    return _g(j, None, "adjacent")
                if jz and re.search(r"شرط", R[j]["own"]):
                    return _g(j, None, "adjacent")
            return {"kind": "tabi", "amil": None} if re.search(r"(?:^| )معطوف", o) else _un()
        if re.search(r"مرفوع", o):
            return {"kind": "manevi", "amil": None}
        if re.search(r"مبني على", o):
            return {"kind": "mebni", "amil": None}
        return {"kind": "manevi", "amil": None} if "مضارع" in o and re.search("\u064f$", x["w"]) and not re.search(r"محكي|مؤكد|نون التوكيد", x["all"]) else _un()   # the line names no case, the word shows its raf'
    if k == "harf" and re.search(r"مجرور|محل جر", x["all"]) and (x["me"] == "jarr" or re.match(r"^[وف]?(?:إلي|علي|من|عن|في|ل|ب)(?:ي|ك|كم|كما|كن|ه|ها|هم|هما|هن|نا)?$", bare(x["w"])) and bare(x["w"]) not in ("من", "عن", "في")):
        return {"kind": "self", "amil": None, "rel": "majrur"}   # the preposition and what it governs are one written word
    if k == "harf":
        return {"kind": "none" if re.search(r"لا عمل ل", x["all"]) else "mebni", "amil": None}
    if r == "tabi":
        m = re.search(r"(?:ل|على|من) ?«([^»]+)»", o)
        j = _find(R, i, m.group(1)) if m else -1
        return {"kind": "tabi", "amil": j if j >= 0 else None}
    if re.match(r"^(?:و)?(?:[ء-ي]+ )?جار ومجرور", o) and re.match(r"^[وفأ]?[بلك]|^[وف]?(?:من|عن|على|إلى|في|م|ع|إلي)", bare(x["w"])):
        return {"kind": "self", "amil": None, "rel": "majrur"}
    if x["me"] in ("jarr", "zaid") and (r in ("majrur", "") or re.search(r"مجرور|محل جر", o)):
        return {"kind": "self", "amil": None, "rel": "majrur"} if re.search(r"مجرور|جر", o) else _un()
    if r == "majrur" or r == "mudafIlayh":
        if by and r == "majrur":
            j = _find(R, i, by.group(1))
            if j >= 0 and R[j]["jarr"] and i - j <= 3:
                return _g(j, "majrur", "named")
        if r == "majrur" and i and bare(R[i - 1]["w"]) in ("بلا", "وبلا", "فبلا"):
            return _g(i - 1, "majrur")
        for j in range(i - 1, max(-1, i - 3), -1):
            y = R[j]
            if r == "majrur" and y["jarr"] and not (re.search(r"ضمير", y["all"]) and "متصل" in y["all"]):
                return _g(j, "majrur")
            if y["mudaf"] and y["kind"] != "verb":
                return _g(j, "majrur")
            if j == i - 1 and r == "mudafIlayh" and y["kind"] in ("", "ismfil") and y["line"] and not re.search("[\u064b-\u064d]", y["w"]) and not bare(y["w"]).startswith("ال") and "ضمير متصل" not in y["all"]:
                return _g(j, "majrur")
            if not (y["kind"] == "harf" and re.search(r"زائد|نافية", y["all"])):
                break
        return _un()
    if r in ("mubtada", "khabar"):
        return _un() if r == "khabar" and re.search(r"خبر[^،—]*منصوب", o) else {"kind": "manevi", "amil": None}   # «خبر المصدر (كون) منصوب»: a word puts it in naṣb, and the line does not say which
    if r in ("fail", "naib", "maful", "thani"):
        m = _NAMES["fail" if r in ("fail", "naib") else "maful"].search(o)
        if m:
            j = _find(R, i, m.group(1), True)
            if j >= 0 and R[j]["kind"] != "harf":
                if R[j]["kind"] == "verb" and r != "thani":
                    R[j]["fail" if r in ("fail", "naib") else "maful"] = i
                return _g(j, r, "named")
            return _un()
        slot = "fail" if r in ("fail", "naib") else "maful"
        if i and (R[i - 1]["kind"] == "ismfil" or re.search(r"اسم الفعل", x["all"])):
            return _g(i - 1, r)
        if re.search(r"(?:فعل|عامل)(?: مضمر| مقدر)? محذوف|بفعل مقدر|بفعل مضمر|لفعل محذوف", x["all"]):
            return _un()
        for j in range(i - 1, -1, -1):
            if cut(i, j):
                break
            y = R[j]
            if y["kind"] != "verb":
                continue
            if r == "naib" and not y["passive"]:
                if y["fail"] is None:
                    return _un()
                continue
            if r == "fail" and y["passive"]:
                continue
            if r == "maful" and y["passive"]:
                return _un()
            if r == "thani":
                return _g(j, r) if y["maful"] is not None or y["passive"] else _un()   # a second object asks for a verb that has its first
            if y[slot] is not None:
                if slot == "fail":
                    continue
                return _un()
            y[slot] = i
            return _g(j, r)
        if slot == "maful":   # the object before its verb
            for j in range(i + 1, min(len(R), i + 4)):
                if cut(i, j):
                    break
                if R[j]["kind"] == "verb":
                    if R[j]["maful"] is None and not R[j]["passive"]:
                        R[j]["maful"] = i
                        return _g(j, r, "front")
                    break
        return _un()
    lm = re.search(r"(?:اسم|خبر) «?(لا|ما)»?(?: |$)", o) if r in ("ismInna", "khabarInna", "ismKana", "khabarKana") else None
    if lm:   # the two letters that do the work of «إن» and of «ليس»
        for j in range(i - 1, max(-1, i - (2 if r.startswith("ism") else 8)), -1):
            if R[j]["kind"] in ("verb", "naqis") or cut(i, j):
                break
            if re.match("^[وفأ]?" + lm.group(1) + "$", bare(R[j]["w"])):
                return _g(j, r)
        return _un()
    if r in ("ismInna", "khabarInna"):
        slot = "ism" if r == "ismInna" else "khabar"
        for j in range(i - 1, -1, -1):
            if R[j]["nasikh"]:
                if R[j].get(slot) is not None:
                    continue
                if cut(i, j):
                    break
                R[j][slot] = i
                return _g(j, r)
        return _un()
    if r in ("ismKana", "khabarKana"):
        slot = "ism" if r == "ismKana" else "khabar"
        for j in range(i - 1, -1, -1):
            if R[j]["kind"] == "naqis":
                if R[j].get(slot) is not None:
                    continue
                if cut(i, j):
                    break
                R[j][slot] = i
                return _g(j, r)
        return _un()
    if r in ("mutlaq", "lah", "maah", "zarf", "hal"):
        if r == "mutlaq" and re.match("^[وف]?أيضا$", bare(x["w"])):
            return _un()   # «أَيْضًا»: its verb (آضَ) is never said
        if r == "zarf" and re.search(r"متعلق[ء-ي]* ?ب ?«?(?:محذوف|خبر)", x["all"]):
            return {"kind": "hidden", "amil": None}
        m = _NAMES["any"].search(x["all"]) if r == "zarf" else None
        if m:
            j = _find(R, i, m.group(1), True)
            return _g(j, r, "named") if j >= 0 else _un()
        if r == "zarf" and i and R[i - 1]["kind"] == "verb" and not cut(i, i - 1):
            return _g(i - 1, r, "adjacent")
        return _g(verbs[0], r, "sole") if len(verbs) == 1 and verbs[0] < i and R[verbs[0]]["kind"] == "verb" and not cut(i, verbs[0]) else _un()
    return _un()


def word(tokens, i):
    return solve(tokens)[i]


def _gov(x, rel):
    """the governor's own kind, or '' where the pair is not to be shown"""
    if rel == "majrur":
        return "jarr" if x["kind"] == "harf" or bare(x["w"]).endswith("بلا") else "mudaf"
    if rel.endswith("Inna"):
        return "nasikh"
    if rel.endswith("Kana"):
        return "kana" if x["kind"] in ("naqis", "verb") else ""
    return {"naqis": "kana", "verb": "verb"}.get(x["kind"], "")


def pairs(tokens):
    R, out = read(tokens), []
    for i, a in enumerate(solve(tokens)):
        if not a or not a.get("rel"):
            continue
        if a["kind"] == "self":
            out.append((i, i, "jarr", a["rel"]))
        elif a["kind"] == "amil" and _gov(R[a["amil"]], a["rel"]):
            out.append((a["amil"], i, _gov(R[a["amil"]], a["rel"]), a["rel"]))
    return out


def main(path):
    n = s = differ = verbs = under = 0
    kinds, first = {}, []
    with open(path, encoding="utf-8") as f:
        for ln in f:
            r = json.loads(ln)
            toks = [tuple(t) for t in r["t"]]
            V = [x["kind"] in ("verb", "naqis") for x in read(toks)]
            mine = [None if a is None else [a["kind"], a["amil"], a.get("rel") or None, a.get("via") or ""] for a in solve(toks)]
            s += 1
            if [list(p) for p in pairs(toks)] != r["p"]:
                differ += 1
                first.append([r["id"], "pairs"])
            for i, (a, b) in enumerate(zip(mine, r["a"])):
                n += 1
                k = a[0] if a else "none said"
                kinds[k] = kinds.get(k, 0) + 1
                verbs += V[i]
                under += bool(V[i] and a and a[0] == "amil" and V[a[1]])
                if a != b:
                    differ += 1
                    first.append([r["id"], i, a, b])
    print(json.dumps({"sentences": s, "words": n, "differ": differ, "verbs": verbs, "verbUnderVerb": under, "kinds": kinds, "first": first[:5]}, ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1])
