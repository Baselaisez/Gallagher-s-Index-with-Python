"""``Nahw491``: the verb's object, and mubtadaʾ with khabar as one pair (v491-ENG).

A seat is given only where the verb still wants it, or where one clause has closed and a new noun opens the next; both seats of a pair
are read together or neither is.  The rules stand behind v374's and before those of :mod:`.nahw376`.  Three guards run through them all:
look behind first (the verb's doer, its own pronoun), let a waiting condition have its verb, and trust the endings above the letters."""

from __future__ import annotations

import re
from typing import Dict, Optional, Tuple

from ..nahw374 import Qaida, Sentence, Word
from .harf import t

ISHARA = "^[وفل]?(?:هذا|هذه|ذلك|تلك|ذلكم|ذلكما|ذلكن|تلكم|تلكما|ه[ؤو]لاء|[أا]ول[ئي]ك|[أا]ول[ئي]كم|هذان|هاتان)$"
DAMIR = "^(?:ا?[وف]|ل)?(?:هو|هي|هم|هن|هما|انت|انتم|انتما|انتن|انا|نحن)$"
MAWSUL = "^[وف]?(?:الذي|التي|الذين|من|ما)$"
JARR = "^[وف]?(?:في|من|علي|الي|عن|حتي|مذ|منذ)$"
KAYF = "^[وفا]?(?:كيف|اني|اين|متي|كم|كلما|ايان|اي|ايما)$"
YAY = "^(?:بين|عند|فوق|تحت|قبل|بعد|خلف|حول|امام|وراء|لدي|مع)(?:هما|هن|ي|كما|كن)$"
ZARF = "^(?:(?:بين|عند|فوق|تحت|قبل|بعد|خلف|حول|امام|وراء|لدي|مع|بعض)(?:هما|هن|ي|كما|كن)$|دون|بغته|جهره|ضحي|سحر|بياتا|نهارا|ليلا|ظلما|حذر|ابتغاء|خشيه|رحمه|نعمه)"
YAWMA = "^(?:يوم|حين|وقت|ساعت)[ئيء]ذ$"
#: the verbs of two objects by their lemma (al-Ājurrūmiyya 95, al-Mufaṣṣal «يتعدى إلى مفعولين»)
TWO = ("^(?:هدي|سام|ابلغ|بلغ|زاد|بوا|اذاق|جزي|وقي|حذر|ذكر|غشي|اغشي|الهم|بدل|انكح|ترك|صير|رد|ظن|حسب|وجد|راي|زعم|اعطي|رزق|كسا|منح|سال|علم|قلد|ولي|زوج|وهب|اتي|اطعم|سقي|كفي|لقن|البس|اري|جعل|اتخذ|سمي|سلب|حرم|منع"
       "|وعد|واعد|اورث|كلف|حمل|ارهق|اصلي|نبا|اتبع|انذر|صدق)$")
QALB = "^(?:جعل|اتخذ|وجد|ظن|حسب|راي)$"
LAZIM = "^(?:قال|كان|صار|ليس|كاد|عاد|رجع|نزل|ذهب|خرج|زال|ساء|بءس|نعم|ضاق|مشي|جلس|مات)$"
NEGQ = "^[وفا]*(?:ما|ان|هل|لا)$"
HEADS = "^[وف]?(?:انما|بل|لكن|اما|لولا|حتي|او|اي|ان|هل|ما|ا|لان|اذا|اذ|كما|ثم)$"
QAL = "^[وف]?ا?(?:قال|قل|قالوا|قالت|قلت|قلنا|يقول|تقول|يقولون|تقولون|قولوا|اقول|نقول|قالا|قلتم|قيل|يقال)$"
ANNA = "^[وف]?(?:ا?ن|لكن|لعل|كان|ليت)(?:ه|ها|هم|هن|هما|ك|كم|نا|ي|ني|نني|ننا|ا)$"
WASF = "^(?:مبين|عظيم|كبير|كريم|شديد|اليم|واحد)ا?$"
MUFRAD = "^(?:الذي|التي|الذين)$"      # the relatives that can also describe the noun before them
AAT = "\u064eات\u0650"                 # the sound feminine plural shows its naṣb as kasra
US = "[^يو]\u0652نَا$"                 # «ضَرَبْنَا»: «نا» is the doer, no object


def _n():
    from . import nahw376          # the older rules take these into their list: asked for late
    return nahw376


def lo(r: Word) -> str:
    return _n().lo(r)


def qual(r: Optional[Word]) -> bool:
    return _n().qual(r)


def office(r: Word) -> str:
    """The word's office; its pronoun, and the khabar its line speaks of, left aside."""
    return re.sub("، وخبره.*$", "", lo(r).replace("والضمير مضاف اليه", "", 1))


def empty(r: Word) -> bool:
    return not t(_n().OFFICE, office(r))


def letter(x: Optional[Word]) -> bool:
    return bool(x) and not x.noun and not x.verb and not x.pron and ("حرف جر" in x.L or t(JARR, x.b))


def in_jarr(x: Optional[Word]) -> bool:
    return bool(x) and x.noun and (x.fused or x.jarr or x.v == "jarr" and not t("نصب|مرفوع", x.L) and not t(ISHARA, x.b))


def built(r: Word) -> bool:
    return t(ISHARA, r.b) or t(DAMIR, r.b) and not t("ن\u064e?\u0651", r.w)      # «وَأَنَّا»


def name(r: Word) -> bool:
    return t("^[وفا]?الله$", r.b)


def zarf(r: Word) -> bool:
    return t(_n().ZARF, re.sub("^ال", "", r.b))


def definite(r: Word) -> bool:
    return r.al or bool(r.enc) or r.propn or name(r) or built(r)


def raf(r: Word) -> bool:
    return r.noun and not r.fused and not r.jarr and not t("مجرور|منصوب", r.L) and (r.v == "raf" or name(r) or not r.v and (r.enc == "ي" or t("[اي]$", r.b)))


def mark(r: Word) -> bool:
    """The ending shows rafʿ, or shows nothing."""
    return r.v == "raf" or not r.v and (bool(r.enc) or t("[اي]$", r.b))


def wears(x: Word) -> bool:
    """The verb wears its doer: a written pronoun, or the letter of the first person, or a command."""
    if t("^[وف]?[سل]?ي", x.b) and "مضارع" in x.L and not t("(?:الواو|النون|الالف) ضمير", x.L):
        return False
    return t("(?:التاء|و«?نا»?|الواو|النون|الالف|الياء) ضمير|وجوبا", x.L) and "للمجهول" not in x.L


def qala(x: Optional[Word]) -> bool:
    return bool(x) and x.verb and (t("^(?:قال|نادي|اجاب|صاح)$", x.lem) or t(QAL, x.b))


def nasikh(p: Word) -> bool:
    return not p.noun and not p.verb and (t("^[وف]?(?:لكن|كان|ليت|لعل|ان)$", p.b) and t("ن\u0651|ن[\u064b-\u0650]*\u0651|ليت|لعل", p.w) or t("ناسخ|ينصب الاسم|تنصب الاسم", p.L))


def is_open(p: Optional[Word]) -> bool:
    """The word before may still want its muḍāf ilayh."""
    return bool(p) and not p.stop and p.noun and not p.al and not p.enc and not p.propn and not built(p) and not t("[\u064b-\u064d]", p.w) and not t(MAWSUL, p.b)


def doubled(x: Word) -> bool:
    return x.dit or t(TWO, x.lem)


def takes(v: Word) -> bool:
    """The verb wears its object, and «نا» of «ضَرَبْنَا» is none."""
    return bool(v.enc) and not t(US, v.w) and "ضمير رفع متحرك، و«نا»" not in v.L


def cognate(r: Word, v: Word) -> bool:
    return bool(r.root) and r.root == v.root


def mub_now(r: Word) -> bool:
    return "مبتدا" in lo(r)


def wants(s: Sentence, i: int, two: bool = False, passive: bool = False) -> int:
    """The verb whose object is still wanted: over its doer, whole phrases of jarr and words of time or place, and over nothing else.

    ``two``: its first object is the pronoun it wears; ``passive``: a passive serves as well."""
    for j in range(i - 1, max(-1, i - 10), -1):
        x = s[j]
        if x.stop or t(_n().MUQATTAA, x.b):
            return -1
        if x.verb:
            if "ناقص" in x.L or "للمجهول" in x.L and not passive or t(LAZIM, x.lem) or t("^[وف]?[سك]اء$", x.b) or not x.L:
                return -1
            if x.enc and not t(US, x.w) and "ضمير رفع متحرك، و«نا»" not in x.L and not (two and doubled(x) and not (x.lem == "اتي" and not t("[آؤ]", x.w))):
                return -1
            return j
        if "مفعول به" in lo(x):
            return -1
        if x.pron or letter(x):
            continue
        if not x.noun:
            return -1
        if in_jarr(x):
            continue
        own = lo(x)
        if (x.v == "raf" or "مرفوع" in x.L) and "فاعل" in own and "مبتدا" not in own or x.v == "nasb" and t("ظرف|مفعول فيه", own):
            continue
        return -1
    return -1


def known(s: Sentence, j: int, i: int) -> bool:
    """Its doer is known: the verb wears it, or it stands between them."""
    return wears(s[j]) or any("فاعل" in lo(x) for x in s.w[j + 1:i])


def obj(s: Sentence, i: int) -> bool:
    """A noun that may be an object by its form."""
    r = s[i]
    return (r.noun and not letter(s[i - 1]) and not (name(r) and ("مرفوع" in r.L or r.guess)) and not r.fused and not r.jarr and not r.joined and not t("^(?:ربنا|ربي|ايها|ايتها|ايضا|خليلي|زمنا|احيانا|فصاعدا|وي[حل](?:ه|ها|هم|ك|كم|ي))$", r.b)
            and not (r.al and not r.guess and t("\u064f$", r.w))
            and not t(DAMIR, r.b) and not t(KAYF, r.b) and (not zarf(r) or i > 0 and s[i - 1].b == "الا" and r.al) and not t(YAWMA, r.b) and not t(ZARF, r.b) and not t("استفهام|شرط", r.L))


def obj_noun(s: Sentence, i: int) -> bool:
    """… and no relative or demonstrative, and nothing the word before is annexed to."""
    r = s[i]
    return (obj(s, i) and not t("^(?:مثل|خلاف|سوا)(?:ه|ها|هم|هما|ك|كم)$", r.b) and not (r.al and t("ون$", r.b)) and not built(r) and not t(MAWSUL, r.b) and not is_open(s[i - 1]))


def weak(r: Word) -> bool:
    """A line that gives a word in naṣb an office of rafʿ or jarr, or none."""
    own = office(r)
    return empty(r) or r.v == "nasb" and (t("فاعل|مبتدا|، خبر", own) and not t("نائب عن|اسم (?:ان|كان)", own) or "، مضاف اليه" in own and "مجرور" not in own
                                          or (r.al or bool(r.enc)) and t("حال|تمييز", own))


def closed(s: Sentence, h: int, k: Dict[int, int]) -> bool:
    """The clause before word h is over: its verb has its doer, or its own pair stands."""
    if h == 0:
        return True
    seen = False
    for j in range(h - 1, max(-1, h - 15), -1):
        x = s[j]
        if x.stop:
            return j == h - 1 or seen
        if x.verb:
            if "ناقص" in x.L:
                return any("خبر" in lo(y) for y in s.w[j + 1:h])
            return "مستتر" in x.L or known(s, j, h)
        if not seen and nasikh(x) and t("^(?:بين|عند|فوق|تحت|قبل|بعد|خلف|لدي|مع)", s[h - 1].b):      # «لِأَنَّ تَحْتَهُ أَنَا»
            return False
        if "خبر" in lo(x) or j in k or x.noun and x.v == "raf" and not x.fused and j > 0 and (s[j - 1].pron or s[j - 1].fused) and (j == 1 or s[j - 2].stop or s[j - 1].joined):
            seen = True
    return seen


def start(s: Sentence, h: int, k: Dict[int, int]) -> int:
    """Where word h may open a clause: 3 at the start or behind a saying, 2 behind a letter that opens one, 1 behind a clause that is over, 0 nowhere."""
    r, p, n = s[h], s[h - 1], s[h + 1]
    if h == 0 or p.stop:
        return 3
    if nasikh(p) or p.b in ("الا", "غير"):
        return 0
    if qala(p):
        return 0 if not built(r) and not wears(p) else 3
    if t("^(?:لي|لك|له|لها|لهم|لكم|لنا)$", p.b) and qala(s[h - 2]):
        return 3
    if not p.noun and not p.verb and not p.pron and t(HEADS, p.b):
        return 2
    if r.joined:
        return 1 if closed(s, h, k) else 0
    if built(r) and closed(s, h, k) and not is_open(p) and (wants(s, h, True) < 0 or bool(n) and not r.stop and n.noun and n.v == "raf" and not n.al and not (p.verb and not wears(p))):
        return 1
    return 0


def sample(s: Sentence, h: int) -> bool:
    """A grammar book's samples in a row, «نَحْوُ …»: the wāw joins sample to sample."""
    j = h - 1
    while j >= 0 and not s[j].stop:
        if t("^[وفك]?نحو$", s[j].b) and s[j].v != "nasb":
            return True
        j -= 1
    return False


def pair(s: Sentence, h: int, K: Dict[int, int]) -> Optional[Tuple[int, int]]:
    """The pair that word h opens: (h, k), k the place of its khabar, -1 where the khabar is a phrase or a word whose seat is not said; None where either seat is in doubt."""
    r, p = s[h], s[h - 1]
    if not r.noun or r.fused or r.jarr or r.stop or "توكيد" in r.L:
        return None
    b, hasb = built(r), t("^[وف]?(?:حسب|ماوا?|مثوا?)(?:ه|ها|هم|ي|ك|كم|نا)$", r.b)
    mine, kull = r.enc == "ي" or t("ِيَ$", r.w), t("^[وف]?كل$", r.b)
    if not b and not hasb and not kull and not (definite(r) and (r.v == "raf" or name(r) and (t("\u064f$", r.w) or r.guess and "مرفوع" in r.L) or not r.v and r.enc == "ي")
                                                or mine and r.v != "jarr" and bool(p) and t("^[وف]?ان$", p.b)):
        return None
    if t(DAMIR, r.b) and not r.joined:      # «وَهُمْ بِالْآخِرَةِ هُمْ كَافِرُونَ»: a tawkīd
        j = h - 1
        while j > 0 and not s[j].stop and (s[j].pron or letter(s[j]) or in_jarr(s[j])):
            j -= 1
        if j >= 0 and not s[j].stop and t(DAMIR, s[j].b):
            return None
    if t(DAMIR, r.b) and "اسم ان" in r.L or r.joined and sample(s, h):      # «لِأَنَّ تَحْتَهُ أَنَا مُضْمَرٌ»; samples in a row after «نَحْوُ»
        return None
    if letter(p) or "شرط" in r.L or not b and r.joined and p and not p.stop and p.noun and (raf(p) or t("\u064f$", p.w) or built(p)) or not start(s, h, K):
        return None
    if p and not p.stop and t(NEGQ, p.b) and not p.verb:      # «إن هو إلا ذكر»، «وما محمد إلا رسول»
        for k in range(h + 1, min(len(s), h + 6)):
            if s[k - 1].stop or s[k].verb or t("^[وف]?(?:ان|ما)$", s[k].b):
                break
            if s[k].b in ("الا", "لما"):
                q = s[k + 1]
                if not q or q.verb:
                    return None
                if letter(q) or q.pron or q.fused:
                    return h, -1
                return (h, k + 1) if q.noun and not t("^(?:ما|من)$", q.b) and not q.jarr and (mark(q) or q.guess) else None
    if r.v == "nasb" and not b or b and p and not p.stop and (t("^[وف]?ما$", p.b) or t("^[وف]?من$", p.b) and s[h + 1] and s[h + 1].al) or t("^سوا", r.b):
        return None
    if kull:      # «كل نفس ذائقة الموت»
        m, q = s[h + 1], s[h + 2]
        ok = m and q and not m.stop and m.noun and m.v == "jarr" and not m.al and not m.fused and q.noun and q.v == "raf" and not q.al and not q.fused and qual(q) and not q.joined
        return (h, h + 2) if ok else None
    k = h + 1
    while k < len(s) and k <= h + 6:
        x = s[k]
        if s[k - 1].stop or (x.pron or letter(x)) and x.b.startswith("و") or x.fused and x.joined:
            return None
        if not (x.pron or letter(x) or in_jarr(x) and (x.fused or letter(s[k - 1]) or k > h + 1 and in_jarr(s[k - 1]))):
            break
        k += 1
    q, near, dem = s[k], k == h + 1, t(ISHARA, r.b)
    if not q or not q.noun or q.fused or q.joined or t("^و\u064e[^ا]", q.w) and len(q.b) > 4 or built(q):
        return None
    # «أولئك لهم نصيب»، «والكافرون لهم عذاب»: the clause «لهم نصيب» is the khabar
    if k == h + 2 and not q.al and not t("ون$", q.b) and q.v == "raf" and (not qual(q) or dem and s[h + 1].b.startswith("ل")) and t("^(?:ل|في|علي|من|عند)(?:ه|ها|هم|هن|هما|ك|كم|نا|ي)$", s[h + 1].b):
        return h, -1
    if not b:
        if hasb and near and (q.propn or name(q) or q.al) and q.v != "jarr":
            return h, k
        shut = (q.b in ("ايها", "ذو", "صلوات", "رضوان", "رحمه") or q.al or q.enc or q.jarr or q.propn or q.v != "raf" or t(_n().ZARF, q.b) or t("^(?:بن|ابن)$", q.b)
                or r.guess and r.joined and p and not p.stop and not qual(q) and not q.elat and not q.stop and k < len(s) - 1)
        return None if shut else (h, k)
    if t("^(?:ما|من|ايها|ايتها)$", q.b):
        return None
    if (zarf(q) or t(YAY, q.b)) and not t("^(?:حق|مثل|كل|خلال|جزاء|اول)$", q.b):
        return h, -1
    if not (mark(q) or q.guess and not q.al and not q.act if near else q.v == "raf"):
        return None
    if t(MAWSUL, q.b):
        return None if dem or not near else (h, k)
    if dem and q.al:      # «ذلك الفوز العظيم»: a badal behind a demonstrative, unless nothing else is left for the khabar
        if not near:
            return None
        e = k
        while s[e + 1] and not s[e].stop and s[e + 1].noun and s[e + 1].al and not s[e + 1].joined and qual(s[e + 1]):
            e += 1
        return (h, k) if not s[e + 1] or s[e].stop else None
    return h, k


def pairs(s: Sentence) -> Tuple[Dict[int, int], Dict[int, int]]:
    """The sentence's pairs, found once from its beginning: head → khabar, khabar → head."""
    o = getattr(s, "pair491", None)
    if o is None:
        o = ({}, {})
        for h in range(len(s)):
            p = pair(s, h, o[1])
            if p:
                o[0][h] = p[1]
                if p[1] >= 0:
                    o[1].setdefault(p[1], h)
        s.pair491 = o
    return o


class HasrMaful(Qaida):
    id, cite, src = "hasr-maful", "وإن كان الكلام ناقصا كان على حسب العوامل", "ajurrumiyya:160"

    def at(self, s, i):
        r, p = s[i], s[i - 1]
        if not p or p.stop or p.b != "الا" or not obj(s, i):
            return None
        m = t(MAWSUL, r.b) or t(ISHARA, r.b)
        if t("مفعول (?:به|مطلق|لاجله)", lo(r)) or not m and r.act and not r.al and not r.enc:
            return None
        nasb = r.v == "nasb"
        j = wants(s, i - 1, False, nasb or m)
        if (j < 0 or not s[j].tr and s[j].lem and (r.guess or m or not nasb) or r.b.startswith("ك") and not r.lem.startswith("ك") or m and not known(s, j, i - 1)
                or not m and not nasb and not (r.guess and wears(s[j]))):
            return None
        k = j - 1
        if k >= 0 and t("^[وف]?(?:قد|سوف)$", s[k].b):
            k -= 1
        denies = k >= 0 and not s[k].stop and t("^[وفا]*(?:ما|لا|لن|لم|ان|هل)$", s[k].b) and not (s[k].noun and "مستثني" in r.L)      # «مَا حَصَدْتُمْ … إِلَّا قَلِيلًا»: a relative denies nothing
        return self.say("maful", j) if denies else None


class MafulMarifa(Qaida):
    id, cite, src = "maful-marifa", "ولا يكون الحال إلا نكرة", "ajurrumiyya:148"

    def at(self, s, i):
        r = s[i]
        if (not obj_noun(s, i) or not (r.al or r.enc) or not (r.v == "nasb" or r.enc == "ي" and not r.v or t(AAT + "(?:ه|ك|نا)", r.w)) or not weak(r)
                or t("ين$", r.b) and t("مجرور|مضاف اليه", r.L)):
            return None
        j = wants(s, i)
        if (j < 0 or not r.al and cognate(r, s[j]) and "\u0651" not in s[j].w or r.guess and ("فاعل" in office(r) and not known(s, j, i) or r.al and s[i - 1].noun and s[i - 1].al)
                or "، مضاف اليه" in office(r) and not r.enc and not s[j].tr):
            return None
        return self.say("maful", j)


class MafulWears(Qaida):
    id, cite, src = "maful-wears", "إضمار الفاعل ومضمره في الإسناد إليه كمظهره تقول ضربت وضربنا وضربوا وضربن", "mufassal:149"

    def at(self, s, i):
        r, p = s[i], s[i - 1]
        if not r.guess or not obj_noun(s, i) or not (r.al or r.enc) or r.propn or "مفعول به" in lo(r) or "مجرور" in r.L:
            return None
        j = wants(s, i)
        if j < 0 or not s[j].tr or r.al and p.noun and p.al or not wears(s[j]) or "ماض" in s[j].L and t("ت$", s[j].b):      # «كتبت أيديهم»: she or you, the letters do not say
            return None
        return self.say("maful", j)


class MafulAid(Qaida):
    id, cite, src = "maful-aid", "ومن ضمير فيها يرجع إليه", "mufassal:1017"

    def at(self, s, i):
        r, p = s[i], s[i - 1]
        if i < 2 or not r.guess or not obj_noun(s, i) or not (r.al or r.enc) or t("مفعول به|مجرور", lo(r)) or p.noun and p.al or t("^(?:الرحمن|المتقون)$", r.b):
            return None
        j = wants(s, i)
        if j < 1 or not s[j].tr or known(s, j, i) or not t("مستتر|وفاعله", s[j].L):
            return None
        h = j - 1
        while h >= 0 and not s[h].stop and t("^(?:لا|ما|قد|لم|لن|كان)$", s[h].b) and not s[h].noun:
            h -= 1
        a = s[h]
        if not a or a.stop:
            return None
        if t("^[وف]?(?:الذي|التي)$", a.b) or t("^[وف]?من$", a.b) and a.noun or (name(a) or t(DAMIR, a.b)) and not a.jarr and "مجرور" not in a.L and not letter(s[h - 1]):
            return self.say("maful", j)
        return None


class MafulNakira(Qaida):
    id, cite, src = "maful-nakira", "وهو الاسم المنصوب الذي يقع به الفعل", "ajurrumiyya:127"

    def at(self, s, i):
        r = s[i]
        if not obj_noun(s, i) or r.al or r.enc or r.v != "nasb" or qual(r) or t("ين$|^(?:خاصه|كافه|ثم)$", r.b):
            return None
        hal = "حال" in office(r)
        if not empty(r) and not hal:
            return None
        j = wants(s, i)
        if j < 0 or not s[j].tr and (s[j].lem or hal) or hal and (r.vroot and not r.guess or not known(s, j, i)) or s[j].lem == "كفي" or cognate(r, s[j]):
            return None
        return self.say("maful", j)


class MafulMabni(Qaida):
    id, cite, src = "maful-mabni", "والمبهم وهو شيئان أسماء الأشارة والموصولات", "mufassal:1447"

    def at(self, s, i):
        r, n = s[i], s[i + 1]
        m = t(MAWSUL, r.b)
        if not obj(s, i) or not (m or t(ISHARA, r.b)) or not (empty(r) or "والظاهر" in r.L and not t("نعت|بدل", r.L)) or is_open(s[i - 1]):
            return None
        j = wants(s, i)
        v = s[j]
        if j < 0 or m and not v.tr and v.lem and v.lem != "شاء" or not known(s, j, i):
            return None
        if not m and (any(x.fused or letter(x) for x in s.w[j + 1:i]) or n and not r.stop and not (n.noun and n.al)):
            return None
        if t(MUFRAD, r.b) and s[i - 1].noun and (s[i - 1].al or s[i - 1].enc):
            return None
        if n and not r.stop and n.noun and n.v == "raf" and not n.fused:      # «مَا مَذْهَبُكُمْ»، «ذَلِكَ الْفَوْزُ»: a clause of its own
            return None
        if r.b == "ما" and n and (v.lem == "شاء" and i > j + 1 or n.verb and (j > 0 and t("^[وف]?لقد$", s[j - 1].b) or any(t("^[وف]?لو$", x.b) for x in s.w[:j]))):
            return None
        return self.say("maful", j)


class MafulThani(Qaida):
    id, cite, src = "maful-thani-damir", "تنصب المبتدأ والخبر على أنهما مفعولان لها", "ajurrumiyya:95"

    def at(self, s, i):
        r, p = s[i], s[i - 1]
        m = t(MAWSUL, r.b)
        n = s[i + 1]
        if m and n and not r.stop and (n.noun and n.v == "raf" and not n.fused or n.verb and n.lem and any(x.verb and x.lem == n.lem for x in s.w[max(0, i - 5):i])):
            return None      # «فَغَشِيَهُمْ … مَا غَشِيَهُمْ»
        if not obj(s, i) or built(r) or is_open(p) or "مفعول به" in lo(r) or t("مجرور|نائب عن الظرف", r.L) or r.v == "jarr" and not t(AAT, r.w):
            return None
        if (p and p.verb and not p.stop and not p.enc and "للمجهول" in p.L and t("(?:التاء|و«?نا»?|الواو) ضمير", p.L) and doubled(p) and not m
                and (r.v == "nasb" or r.guess and (r.al or r.enc)) and not r.act and not cognate(r, p)):      # «أوتوا الكتاب»
            return self.say("maful2nd", i - 1)
        if not m and r.v != "nasb" and not t(AAT, r.w) and not (r.enc == "ي" and not r.v) and not r.guess:
            return None
        j = wants(s, i, True)
        v = s[j]
        if j < 0 or not v.enc or not doubled(v) or v.lem == "خلق" or cognate(r, v):
            return None
        bare, w = not r.al and not r.enc, wears(v)
        if (r.guess and (not w and (r.v != "nasb" or not bare) or r.v == "raf" and bare) or t("^(?:جاء|اتي)$", v.lem) and r.v != "nasb"
                or r.enc == "ي" and not r.v and not w or r.al and p.noun and p.al):
            return None
        if t(MUFRAD, r.b) or (r.act or t("ين$", r.b)) and bare and not t(QALB, v.lem) or v.lem == "راي" and bare and "حال" in r.L:
            return None
        return self.say("maful2", j)


class MafulMuqaddam(Qaida):
    id, cite, src = "maful-muqaddam", "وأما تقدم المفعول جوازا فنحو ففريقا كذبتم وفريقا تقتلون", "awdah:2044"

    def at(self, s, i):
        r, v, p = s[i], s[i + 1], s[i - 1]
        if (not r.noun or r.fused or r.jarr or r.stop or r.v != "nasb" or not v or not v.verb or t("ناقص|للمجهول", v.L) or r.act or t(KAYF, r.b) or built(r) or t(MAWSUL, r.b) or "استفهام" in r.L):
            return None
        if p and not p.stop and (p.verb and "ناقص" in p.L and wears(p) or t("^[وف]?لكن$", p.b)) and r.enc and v.tr and not v.enc and wears(v):      # «كَانُوا أَنْفُسَهُمْ يَظْلِمُونَ»
            return self.say("mafulPlain", i + 1)
        if (r.guess or not empty(r) or t(_n().ZARF, re.sub("^ال", "", re.sub("^[وف]", "", r.b))) and not t("^[وف]?كلا$", r.b) or is_open(p)
                or not (i == 0 or p.stop or r.joined or t("^(?:اما|بل)$", p.b)) or not wears(v) and not (v.tr and "فاعله «" not in v.L)
                or not v.tr and not v.enc and s[i + 2] and (s[i + 2].fused or s[i + 2].pron or letter(s[i + 2]))):      # «زَيْدًا مَرَرْتُ بِهَا»
            return None
        return self.say("ishtighal" if v.enc else "mafulPlain", i + 1)


class ZawjIthnan(Qaida):
    id, cite, src = "zawj-ithnan", "والخبر هو الاسم المرفوع المسند إليه نحو قولك زيد قائم", "ajurrumiyya:77"

    def at(self, s, i):
        r = s[i]
        if not r.noun:
            return None
        heads, tells = pairs(s)
        if i in heads and "مبتدا" not in re.sub("والظاهر.*", "", lo(r), count=1):
            return self.say("mub", *([heads[i]] if heads[i] >= 0 else []))
        return self.say("khabar", tells[i]) if i in tells and "خبر" not in lo(r) else None


class AtfJumla(Qaida):
    id, cite, src = "atf-jumla", "العطف على ضربين عطف مفرد وعطف جملة على جملة", "mufassal:2491"

    def at(self, s, i):
        r, n, p = s[i], s[i + 1], s[i - 1]
        if not n or r.stop or not r.noun or r.fused or r.jarr or not p or t("مبتدا|قسم", lo(r)):
            return None
        k = pairs(s)[1]
        if name(r) and (t("\u064f$", r.w) or r.guess and "مرفوع" in r.L):
            if not (r.joined and not p.stop and closed(s, i, k) or t("^(?:ثم|بل|انما)$", p.b)):
                return None
            g = s[i + 2]
            return self.say("mub") if n.verb or n.noun and n.v == "raf" and not n.al or n.fused or letter(n) or t("^(?:لا|لم|لن|ما|قد|سوف)$", n.b) and not n.noun and g and g.verb else None
        # «وَالْمَلَائِكَةُ يَشْهَدُونَ»
        return self.say("mub") if r.joined and not p.stop and r.al and r.v == "raf" and n.verb and "مضارع" in n.L and "الواو ضمير" in n.L and closed(s, i, k) else None


class ManIstifham(Qaida):
    """«مَنْ», «مَا», «أَيّ» that ask, by the empty seat of their clause."""

    id, cite, src = "istifham-mubtada", "أن يكون المبتدأ مستحقا للتصدير إما بنفسه", "awdah:849"

    @staticmethod
    def head(s: Sentence, i: int) -> str:
        r, n, p, g = s[i], s[i + 1], s[i - 1], s[i + 2]
        if not r or not n or r.verb or r.stop or r.fused or r.jarr or letter(p):
            return ""
        ask = bool(p) and not p.stop and qala(p)
        first = i == 0 or p.stop
        know = bool(p) and not p.stop and p.verb and not takes(p) and t("^(?:علم|راي|نظر|دري|عرف)$", p.lem)
        if t("^[وفا]?من$", r.b):
            if not r.noun:
                return ""
            if n.verb:
                if "للمجهول" in n.L or not (ask or first):
                    return ""
                return "verb" if takes(n) or ask and n.tr and g and not n.stop and g.noun and (g.v == "nasb" or t(ISHARA, g.b)) else ""
            if not (ask or first or know or t("^[وف]", r.b)):
                return ""
            if n.elat and n.v != "jarr" or t("^(?:اظلم|احسن|اصدق|اضل|اوفي)$", n.b):
                return "elat"
            return "noun" if (ask or know) and n.noun and n.v == "raf" and not n.fused else ""
        if t("^[وف]?ما$", r.b):
            if t("^(?:ادراك|يدريك|يشعركم|يكذبك)$", n.b):
                return "verb"
            open_ = (first or ask or r.joined) and n.pron and not n.stop and t("^ل(?:ي|ك|كم|نا|ه|ها|هم)$", n.b)
            return "jarr" if open_ and g and (g.verb or t("^(?:لا|الا|ان|كيف)$", g.b) or g.noun and g.v == "nasb") else ""
        if not r.noun or r.v != "raf" or "موصول" in r.L or not t("^[وفا]?اي(?:هم|كم|نا|هما|كما)?$", r.b):
            return ""
        x, after = (n, s[i + 2]) if r.enc else (g, s[i + 3])
        if not x or (r if r.enc else n).stop:
            return ""
        good = x.v == "raf" and not x.fused and not x.joined if x.noun else x.verb and (takes(x) or x.tr and bool(after) and after.v == "nasb")
        return "ayy" if good else ""

    def at(self, s, i):
        k = self.head(s, i)
        if k and not mub_now(s[i]):
            return self.say("mub") if k == "ayy" else self.say("manMub", i + 1)
        return self.say("khabar", i - 1) if s[i].noun and self.head(s, i - 1) == "elat" and "خبر" not in lo(s[i]) else None


class ManShart(Qaida):
    id, cite, src = "man-shart", "من يقم أقم معه", "awdah:849"

    def at(self, s, i):
        r, n, p = s[i], s[i + 1], s[i - 1]
        if not r.noun or not t("^[وف]?من$", r.b) or not n or not n.verb or r.stop or r.fused or r.jarr or mub_now(r) or letter(p):
            return None
        if not (i == 0 or p.stop or qala(p) or t("^(?:بلي|بل|ثم|انه)$", p.b) and not p.verb or t("^[وف]", r.b) and closed(s, i, pairs(s)[1])):
            return None
        e, answer, has = i + 2, False, takes(n) or not n.tr or t("للمجهول|ناقص", n.L)
        while e < len(s) and e <= i + 14 and not s[e - 1].stop:
            x = s[e]
            if "جواب الشرط" in x.L:
                answer = True
                break
            if (not has and x.noun and not x.w.endswith("\u064F") and not x.fused and not x.jarr and e <= i + 5 and not (name(x) and x.guess)
                    and ("مفعول به" in lo(x) or x.v == "nasb" and not t("ظرف|حال", x.L))):
                has = True
            e += 1
        return self.say("manShart", i + 1) if has and (answer or "مجزوم" in n.L or "مضارع" in n.L and not n.enc and t("\u0652$", n.w)) else None


class KayfKana(Qaida):
    id, cite, src = "kayf-kana", "وكيف جار مجرى الظروف ومعناه السؤال عن الحال", "mufassal:1224"

    def at(self, s, i):
        r, v, a = s[i], s[i + 1], s[i + 2]
        return self.say("khabarKayf", i + 1) if t("^[وف]?كيف$", r.b) and v and not r.stop and t("^(?:كان|كانت|كنتم|كانوا)$", v.b) and a and not v.stop and a.noun else None


class KhabarJarr(Qaida):
    id, cite, src = "khabar-jarr", "وقد التزم تقديمه فيما وقع فيه المبتدأ نكرة والخبر ظرفا وذلك قولك في الدار رجل", "mufassal:186"

    def at(self, s, i):
        r, p = s[i], s[i - 1]
        if (not r.noun or not p or p.stop or r.fused or r.jarr or r.v != "raf" or r.joined or t("مبتدا|اسم", re.sub("^اسم( علم| اشارة)?", "", lo(r), count=1)) and "والظاهر" not in r.L
                or not r.al and not r.enc and (qual(r) or t("ون$", r.b)) or zarf(r)):
            return None
        k = pairs(s)[1]
        own = t("^[وفا]?(?:الي|علي|لدي)$", p.b) and not p.noun and not p.verb and t("ي\u0651", p.w)
        if not own and not (p.pron and t("^[وفا]?(?:ل|من|في|علي|الي|ب|عند|لدي)(?:ه|ها|هم|هن|هما|ك|كم|نا|ي)$", p.b)):      # «فِي كُلِّ سُنْبُلَةٍ مِائَةُ حَبَّةٍ»
            j = i - 1
            while j > 0 and j >= i - 3 and in_jarr(s[j]) and not s[j].fused:
                j -= 1
            if j > i - 3 or r.al or r.enc or not letter(s[j]) or any(x.stop for x in s.w[max(j, 0):i]):
                return None
            q = s[j - 1]
            return self.say("mubLateJ", j, j + 1) if j == 0 or q.stop or s[j].joined and closed(s, j, k) else None
        if r.al and not p.joined and t("^ل(?:ه|ها|هم|هن|هما|ك|كم|نا|ي)$", p.b) and s[i - 2] and not s[i - 2].stop and qala(s[i - 2]) and not wears(s[i - 2]):
            return None      # «قَالَ لَهُ الْأَسَدُ»: the lion is who said it
        a = i - 2
        while a >= 0 and not s[a].stop and s[a].pron:
            a -= 1
        q = s[a] if a >= 0 and not (a == i - 2 and s[a].stop) else None
        on = bool(q) and not q.stop
        rel = on and t(MAWSUL, q.b) and q.noun
        desc = on and t("^في(?:ه|ها)$", p.b) and q.noun and not q.al and not q.enc and not q.propn and q.v in ("nasb", "jarr") and len(q.b) > 2      # «كِتَابًا فِيهِ ذِكْرُكُمْ»
        if not p.joined and not desc:
            for v in range(i - 2, max(-1, i - 7), -1):
                x = s[v]
                if x.stop or x.verb or v in k:
                    break
                if nasikh(x) or t(ANNA, x.b) and not x.noun or x.noun and not x.fused and (x.v == "raf" or mub_now(x) or not x.jarr and not t(MAWSUL, x.b) and (v == 0 or s[v - 1].stop)):
                    return None
        if on and not desc and q.noun and not q.al and not q.enc and not rel and not in_jarr(q) and not p.joined:
            return None
        if "فاعل" in lo(r) and "والظاهر" not in r.L and not rel:
            v = a
            while v >= 0 and not s[v].verb:
                v -= 1
            if v >= 0 and not known(s, v, i - 1):
                return None
        if on and (built(q) or nasikh(q) or t(ANNA, q.b) or t("^[وف]?(?:لا|ما|ليس)$", q.b) and not rel):
            return None
        return self.say("mubLateJ", i - 1) if rel or desc or not on or p.joined or qala(q) or closed(s, i - 1, k) and not q.verb else None


class KhabarInnaJarr(Qaida):
    id, cite, src = "khabar-inna-jarr", "هو المرفوع في نحو قولك إن زيدا أخوك ولعل بشرا صاحبك", "mufassal:212"

    def at(self, s, i):
        r = s[i]
        if not r.noun or r.fused or r.jarr or r.enc or r.joined or r.v != "raf" and not t("ون$", r.b) or "خبر" in lo(r) or t("^(?:الصلاه|السلام)$", r.b):
            return None
        for j in range(i - 1, max(-1, i - 6), -1):
            x = s[j]
            if x.stop:
                return None
            if t(ANNA, x.b) and not x.noun and not x.verb:
                return self.say("khabarInnaJ", j) if j < i - 1 else None
            if not (x.pron or letter(x) or in_jarr(x)):
                return None
        return None


class KhabarTaaddud(Qaida):
    id, cite, src = "khabar-taaddud", "والأصح جواز تعدد الخبر نحو زيد شاعر كاتب", "awdah:920"
    ISM = "^(?:ال)?(?:ضمير|صبي|نبي|مدينه|قريه|شيخ|ولي|حديث|طريق|دليل|سبيل|امير|وزير|رسول|عدو)$"

    def quality(self, r: Word) -> bool:
        return not t(self.ISM, r.b) and (bool(r.act) or r.fayl or qual(r) or t("^(?:ال)?[ء-ي]{2}و[ء-ي]ا?$", r.b))

    def at(self, s, i):
        r, p, h = s[i], s[i - 1], s[i - 2]
        if (not p or p.stop or not h or h.stop or not r.noun or not p.noun or r.fused or r.jarr or r.enc or p.enc or p.al or r.al or r.joined or t("خبر ثان$", r.L)
                or t(WASF, r.b) or not r.v or r.v != p.v):
            return None
        mine = bool(r.act) or r.fayl or self.quality(r)
        if r.v == "nasb":
            return self.say("khabarThani", i - 1) if name(h) and "خبر" in lo(p) and self.quality(p) and mine else None
        if r.v != "raf" or not mine or not self.quality(p):
            return None
        return self.say("khabarThani", i - 1) if t(DAMIR, h.b) or t("^[وف]?[اأإ]?ن(?:ه|ك|ي|ني|هم)$", h.b) or name(h) and not letter(s[i - 3]) else None


OWN = (HasrMaful, MafulMarifa, MafulWears, MafulAid, MafulNakira, MafulMabni, MafulThani, MafulMuqaddam, ZawjIthnan, AtfJumla, ManIstifham, ManShart, KayfKana, KhabarJarr,
       KhabarInnaJarr, KhabarTaaddud)
