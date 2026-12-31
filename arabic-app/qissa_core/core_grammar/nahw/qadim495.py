"""``Qadim495``: where the older gauge may not say «certain» (v495-MOT).

The older gauge (``Yaqin369``) weighs a line by how often its kind was right on the shelf, not by what the word excludes.  Each rule here is a condition of its own: the word as it is
WRITTEN serves another office too, or cannot have the office its line names.  Such a word is «likely» at most, and open where what
follows it speaks for the other reading (``open``).  A rule never names an office and moves no line.  ``kind`` is the
office of a noun, or «verb» or «particle».

Twin of the page's class of the same name; ``tools/burhan_page495.js`` writes what the page says and ``tests/test_burhan495.py`` holds this module to it."""

from __future__ import annotations

import re
from typing import Callable, List, NamedTuple, Optional, Sequence, Tuple

from . import itar495 as I
from .nahw374 import Sentence, Word
from .rul376.harf import t

#: names on the pattern of a verb in the present; one of the pattern «أَفْعَلُ» is known by its form
ALAM = I.words("[وف]?(?:يزيد|تغلب|ينبع|يشكر|يعيش|يعمر|يثرب|تدمر|يحيي|يعرب|يسوع|تماضر|يحصب|يشجب|تريم|ياسر|يافع|يامن|يزن|تبوك|يلملم|تنوخ|يزدجرد|يرموك)")
#: what stands before a verb only
LIFIIL = I.words("[وف]?(?:قد|سوف|لا|لم|لن|ما|كي|ان|لو|هلا|لكي)")
#: a letter of jarr may not stand after another: the later one is then a noun («مِنْ عَلَى الْفَرَسِ» from the top of the horse)
MIN = I.words("[وف]?(?:من|عن|الي|في|علي)")
ISMI = I.words("في|علي|عن")
#: a cry: what follows may be all that was cried
SIHA = I.words("صاح صرخ هتف نادي")
#: what a word is, when it is the word that is spoken of
TERM = I.words("فعل اسم حرف كلمه لفظ مصدر اداه ظرف")
TERM2 = I.words("فعل اسم حرف كلمه لفظ مصدر اصل مضارع ماضي مثال خبر وزن")
#: what a word does to another
AMAL = I.words("[تي](?:دخل|رفع|نصب|عمل|فيد|جر|جزم)")
RAF = ("fail", "naib", "ismKana", "mubtada", "khabar", "khabarInna")


def elative(r: Word) -> bool:
    """«أَحْفَظُ»: I memorize, or the one who memorizes most."""
    return t("^(?:[وف]\u064E)?أَ[^اأ]\u0652[^ا]\u064E[^ا]\u064F(?:ه|ك|$)|^(?:[وف]\u064E)?أَ[^ا]\u064E[^ا]\u064F\u0651(?:ه|ك|$)", r.w)


def fiil(s: Sentence, i: int, kind: str) -> bool:
    """A word that is a verb by its line and may be an elative or a name by its form.  What follows excludes the noun only where it is a definite noun in naṣb that no elative and no name can govern, or a clause with «أَنَّ»."""
    r, n = s[i], s[i + 1]
    if kind != "verb" or not (elative(r) or t(ALAM, r.b) or n and not r.stop and n.b == "بن") or "فعل مضارع" not in r.L or i and not s[i - 1].stop and t(LIFIIL, s[i - 1].b):
        return False
    if r.enc:
        return r.enc not in ("ك", "ني")             # «أَحْفَظُهُمْ» the best of them; none is the best of one man
    if r.stop or not n:
        return True
    if n.noun and (n.al or n.enc) and n.v == "nasb" and not I.two(n) and not n.fused and not n.joined:
        return any(x.verb and not x.joined for x in s.w[i + 1:])      # «يَزِيدُ الدَّرْسَ يَكْتُبُ»
    return not t("^أَنَّ|^أَنْ$", n.w)


def noun(s: Sentence, i: int) -> bool:
    """After such a word a noun in jarr, a verb or an indefinite noun in rafʿ says it is a noun."""
    r, n = s[i], s[i + 1]
    return bool(n) and not r.stop and not r.enc and not n.joined and (n.verb or n.noun and not n.fused and (n.v == "jarr" and not I.two(n) or n.v == "raf" and I.tan(n)))


def kasra(s: Sentence, i: int, kind: str) -> bool:
    """«ساعد الْمُعَلِّمَاتِ»: a noun written on a kasra has no office of rafʿ."""
    r = s[i]
    return kind in RAF and r.noun and not r.pron and not r.enc and t("\u0650\u0651?$", r.w) and not t("انِ$", r.w)


def mudaf(s: Sentence, i: int, kind: str) -> bool:
    """A noun with «ال», one in jarr on a fatḥa, one that carries a pronoun and a dual that keeps its nūn are annexed to nothing more: «الْخَلِيفَةِ عُمَرَ», «فِي حَقَائِبَ الْمَلَفَّاتِ», «بَيْتِي الْجَدِيدِ»,
    «قِسْمَيْنِ وَاجِبٍ وَمَنْدُوبٍ»."""
    from .burhan495 import zarf
    p = s[i - 1]
    if kind != "mudafIlayh" or not p or not p.noun or p.stop:
        return False
    if p.al and t("^(?:[وفبك][\u064E\u0650])*(?:ال|لِل(?:\u0652|.[\u064B-\u0650]?\u0651))", p.w):
        return True
    if p.enc and not t("\u064Eي[\u0652\u0650]?$", p.w) or t("^....*ين$", p.b[1:] if p.joined or p.fused else p.b) and t("\u064Eي\u0652?ن\u0650$", p.w):
        return True
    if t("\u0650\u0651?$", p.w) and I.known(p) and not I.MUDAF.has(p) and not s[i].propn and I.tan(s[i]) and not s[i].enc and I.quality(s[i]) and not t(I.SHAKHS.re, I.stem(s[i])) and I.agrees(p, s[i]):
        return True                                  # «فِي بَيْتِ كَبِيرٍ»: a tanwīn left out before the noun's own quality looks the same
    return t("\u064E\u0651?$", p.w) and (p.jarr or t("^[^«]*مجرور", p.L)) and not zarf(p) and not t(I.MUDAF.re, I.stem(p))


def harf(s: Sentence, i: int, kind: str) -> bool:
    """A letter of jarr right after another is a noun, and what follows it is annexed to it."""
    j = i if kind == "particle" else i - 1 if kind == "majrur" else -1
    return j > 0 and not s[j].noun and t(ISMI, s[j].b) and not s[j - 1].stop and not s[j - 1].noun and t(MIN, s[j - 1].b)


def asl(s: Sentence, i: int, kind: str) -> bool:
    """«كَسْلَانَ»: no word begins with a sukūn, so the letter before one is the word's own and puts nothing in jarr."""
    r = s[i]
    return kind == "majrur" and t("^(?:[وف]\u064E)?(?:كَ|[بل]ِ)[ء-غف-كم-ي]\u0652", r.w) and not t("^[وف]?بسم", r.b) and not (i and not s[i - 1].stop and not s[i - 1].noun and t(I.HURUF, s[i - 1].b))


def qawl(s: Sentence, i: int, kind: str) -> bool:
    """After a verb of speaking or reading, a thing that does not speak may open what was said, where a khabar can follow it: «رَدَّ: الْكِتَابُ عِنْدِي»."""
    from .burhan495 import zarf
    r, v, n = s[i], s[i - 1], s[i + 1]
    if kind != "fail" or not v or not v.verb or v.stop or not t(I.KALAM, v.lem) or r.propn and not r.al or I.SHAKHS.has(r) or I.quality(r):
        return False
    if not n or r.stop:
        return t(SIHA, v.lem)                       # «صَاحَ: النَّارُ!»
    if I.closes(s, i + 1) or t("^ا?بن", n.b) or I.stem(r) == "الله" and not (n.noun and n.v == "raf"):
        return False
    return bool(n.noun and (n.v == "raf" or zarf(n)) or n.verb or n.fused or I.pp(s, i + 1))


def ta(s: Sentence, i: int, kind: str) -> bool:
    """«تَكْتُبُ حَمْزَةُ»: the verb is «you» as well, and a name without tanwīn that is no woman's may be the one called."""
    r, v = s[i], s[i - 1]
    return kind == "fail" and bool(v) and v.verb and not v.stop and "فعل مضارع" in v.L and I.she(v) and r.propn and not r.al and not r.enc and not I.tan(r) and not t(I.NISA, I.alone(r))


def aid(s: Sentence, i: int, kind: str) -> bool:
    """«قَامَ عَيْنَاهُ دَامِعَتَانِ»: the pronoun of the noun may go back to a doer that is hidden, and the noun open a clause of state."""
    r, n = s[i], s[i + 1]
    return kind == "fail" and t("^ه", r.enc) and bool(n) and not r.stop and not n.joined and (n.noun and n.v == "raf" and not n.al or n.verb and "فعل مضارع" in n.L)


def sila(s: Sentence, i: int, kind: str) -> bool:
    """«الَّذِي شَرِبَ ثُمَّ نَامَ أَخُوكَ»: a verb joined to that of a ṣila hides its doer too, and the noun after it may be the khabar; so after «إِنَّ مَا»."""
    from .burhan495 import INNA, NISBI
    k = i - 1
    if kind != "fail" or k < 0 or not s[k].verb or s[k].stop:
        return False
    n = 0
    while k >= 0 and s[k].verb and not s[k].stop:
        p = s[k - 1]
        if k > 1 and p.b == "ما" and t(INNA, s[k - 2].b):
            return True
        if p and not p.stop and (t(NISBI, p.b) or t("^مَ?ن\u0652?$", p.w) and k - 1 == 0):
            return n > 0
        k -= 2 if p and not p.stop and t("^(?:ثم|او)$", p.b) else 1 if s[k].joined else len(s)
        n += 1
    return False


def lafz(s: Sentence, i: int, kind: str) -> bool:
    """«ضَرَبَ فِعْلٌ مَاضٍ، كَانَ فِعْلٌ نَاقِصٌ»: the word itself is spoken of, and a term of grammar is its khabar."""
    r, n, p = s[i], s[i + 1], s[i - 1]
    if kind == "verb" and p and p.verb and not p.stop and r.b == "كان" and t(AMAL, p.b) or kind == "ismInna" and p and p.b == "ان" and s[i - 2] and not s[i - 2].stop and t(AMAL, s[i - 2].b):
        return True                                  # «تَدْخُلُ كَانَ عَلَى الْمُبْتَدَإِ، تَنْصِبُ إِنَّ الِاسْمَ»
    if not i and not r.joined and kind == "verb" and n and not r.stop and not r.enc and n.noun and n.v == "raf" and not n.al and not n.joined and t(TERM2, I.stem(n)):
        return True                                  # «بَاعَ أَصْلُهُ بَيَعَ، ضَرَبَ خَبَرُ الْمُبْتَدَإِ»
    return kind in ("verb", "particle") and bool(n) and not r.stop and not r.pron and not r.enc and n.noun and n.v == "raf" and I.tan(n) and not n.al and not n.joined and t(TERM, I.stem(n))


class Qadim(NamedTuple):
    id: str
    ex: Tuple[str, int, str]                         # a sentence, the word, and the kind its line gives it
    at: Callable[[Sentence, int, str], bool]
    open: Optional[Callable[[Sentence, int], bool]] = None


RULES: List[Qadim] = [
    Qadim("fiil-ism", ("أَحْفَظُ الطُّلَّابِ خَالِدٌ", 0, "verb"), fiil, noun),
    Qadim("kasra", ("ساعد الْمُعَلِّمَاتِ", 1, "fail"), kasra),
    Qadim("mudaf", ("سَلَّمْتُ عَلَى الْخَلِيفَةِ عُمَرَ", 3, "mudafIlayh"), mudaf),
    Qadim("harf", ("نَزَلَ مِنْ عَلَى الْفَرَسِ", 2, "particle"), harf),
    Qadim("asl", ("لَا تَكُنْ أَحْمَدُ كَسْلَانَ", 3, "majrur"), asl),
    Qadim("qawl", ("رَدَّ الْكِتَابُ عِنْدِي", 1, "fail"), qawl),
    Qadim("ta", ("تَكْتُبُ حَمْزَةُ الدَّرْسَ", 1, "fail"), ta),
    Qadim("aid", ("قَامَ عَيْنَاهُ دَامِعَتَانِ", 1, "fail"), aid),
    Qadim("sila", ("الَّذِي شَرِبَ ثُمَّ نَامَ أَخُوكَ", 4, "fail"), sila),
    Qadim("lafz", ("ضَرَبَ فِعْلٌ مَاضٍ", 0, "verb"), lafz),
]


def of(s: Sentence, i: int, kind: str, off: Sequence[str] = ()) -> Optional[Qadim]:
    """The first rule that sees a second reading, or nothing."""
    return next((q for q in RULES if q.id not in off and s[i] and q.at(s, i, kind)), None)


def tier(s: Sentence, i: int, kind: str, now: str, off: Sequence[str] = ()) -> str:
    """What the word's certainty becomes: a rule only lowers «certain»."""
    q = of(s, i, kind, off) if now == "certain" else None
    return now if not q else "open" if q.open and q.open(s, i) else "likely"
