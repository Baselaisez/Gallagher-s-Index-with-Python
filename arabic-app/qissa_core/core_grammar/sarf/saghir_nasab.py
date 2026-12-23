"""The diminutive and the nisba by the Alfiyya's own chapters (v373-RULE) — the twin of reader.html's ``SaghirNasab373``.

Ibn ʿAqīl's Sharḥ (``sharh-ibn-aqil-src.txt`` l. 9410–9590) and al-Raḍī on the Shāfiya (l. 1970, 2041, 2172). The rules were found by the
rule extractor's probes (:mod:`qissa_core.rule_extractor`): the page's older engine answered from a handful of the Şerḥu'l-Muġnī's rules.
Each rule names the book's line (:data:`RULES`; ``tests/test_saghir_nasab.py`` finds every line in its file). A rule answers with a
:class:`Form`, a :class:`Refusal` (the shape is known and the letters do not settle it) or nothing — then the older engine, which has no
twin, is asked on the page.

The lexicon is asked one thing through :class:`Lexicon`: a written word's vowelled lemma, its root, its kind, and the plural it is.
"""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass, field
from typing import Dict, List, Mapping, NamedTuple, Optional, Protocol, Tuple, Union

FATHA, DAMMA, KASRA, SUKUN, SHADDA = "\u064e", "\u064f", "\u0650", "\u0652", "\u0651"
_LETTER = re.compile("[ء-ي]")
_MARK = re.compile("[\u064b-\u0652]")
_AL = re.compile("^ا[\u064b\u064c\u064d\u064e\u064f\u0652]*ل\u0652?(?=(?:[ء-ي][\u064b-\u0652]*){2})")
WEAK = "اويىآ"

#: rule → (the book's line, book:line)
RULES: Dict[str, Tuple[str, str]] = {
    "t-mim": ("وذو الزيادتين غَيْرَهَا مِنَ الثُّلاَثِيِّ يُحْذَفُ أَقَلُّهُمَا فَائِدَةً كَمُطَيْلِقٍ", "radi:2041"),
    "t-baqi": ("أنه لا يضر بقاؤها مفصولة عن ياء التصغير بحرفين أصليين", "ibn_aqil:9447"),
    "t-alif5": ("إذا كانت ألف التأنيث المقصورة خامسة فصاعدا وجب حذفها في التصغير", "ibn_aqil:9452"),
    "t-hubara": ("فإن كانت خامسة وقبلها مدة زائدة جاز حذف المدة المزيدة وإبقاء ألف التأنيث", "ibn_aqil:9453"),
    "t-asl": ("إذا كان ثاني الاسم المصغر من حروف اللين وجب رده إلى أصله", "ibn_aqil:9459"),
    "t-id": ("وشذ قولهم في عيد عييد والقياس عويد", "ibn_aqil:9459"),
    "t-fath": ("يجب فتح ما ولى ياء التصغير إن وليته تاء التأنيث أو ألفه المقصورة أو الممدودة أو ألف أفعال جمعا أو ألف فعلان الذي مؤنثه فعلى", "ibn_aqil:9436"),
    "t-sinn": ("إذا صغر الثلاثي المؤنث الخالي من علامة التأنيث لحقته التاء عند أمن اللبس", "ibn_aqil:9475"),
    "t-kathra": ("وإنما لم يصغر جمع الكثر على لفظه لأن المقصود من تصغير الجمع تقليل العدد", "radi:2172"),
    "t-hamza": ("لأنه يجتمع فيه ثلاث يا آت فتحذف الأخيرة نَسْياً", "radi:1970"),
    "t-zawaid": ("وذو الزيادتين غَيْرَهَا مِنَ الثُّلاَثِيِّ يُحْذَفُ أَقَلُّهُمَا فَائِدَةً", "radi:2041"),
    "n-yaa": ("أن ما كان على فعيل أو فعيل بلا تاء وكان معتل اللام فحكمه حكم ما فيه التاء في وجوب حذف يائه وفتح عينه", "ibn_aqil:9536"),
    "n-tawil": ("أن ما كان على فعيلة وكان معتل العين أو مضاعفا لا تحذف ياؤه في النسب", "ibn_aqil:9540"),
    "n-fuayla": ("ويقال في النسب إلى فعيلة فعلى بحذف الياء إن لم يكن مضاعفا", "ibn_aqil:9532"),
    "n-tayyib": ("فإذا وقع قبل الحرف الذي يجب كسره في النسب ياء مكسورة مدغم فيها ياء وجب حذف الياء المكسورة", "ibn_aqil:9527"),
    "n-kasra": ("إذا نسب إلى ما قبل آخره كسرة وكانت الكسرة مسبوقة بحرف واحد وجب التخفيف بجعل الكسرة فتحة", "ibn_aqil:9511"),
    "n-manqus": ("إذا نسب إلى المنقوص فإن كانت ياؤه ثالثة قلبت واوا وفتح ما قبلها", "ibn_aqil:9506"),
    "n-alif5": ("وإن كانت خامسة فصاعدا وجب الحذف كمصطفى في مصطفى", "ibn_aqil:9505"),
    "n-alif4": ("وإن كانت رابعة ساكنا ثاني ما هي فيه كحبلى جاز فيها جهان", "ibn_aqil:9497"),
    "n-malha": ("وإن كانت رابعة قلبت أيضا واوا كملهوى وربما حذفت كملهى والأول هو المختار", "ibn_aqil:9505"),
    "n-hayy": ("ثم إن كان ثانيه ليس بدلا من واو لم يغير وإن كان بدلا من واو قلب واوا", "ibn_aqil:9520"),
    "n-shafii": ("إذا كان آخر الاسم ياء مشددة مسبوقة بأكثر من حرفين وجب حذفها في النسب", "ibn_aqil:9513"),
    "n-kisa": ("من أصل نحو كساء فوجهان التصحيح نحو علبائي وكسائي والقلب نحو علباوي وكساوي", "ibn_aqil:9545"),
    "n-bint": ("إلحاق أخت وبنت في النسب بأخ وابن فتحذف منهما تاء التأنيث ويرد إليهما المحذوف", "ibn_aqil:9562"),
    "n-ida": ("فإن كان صحيحها لم يرد إليه المحذوف فتقول في عدة وصفة عدى وصفى", "ibn_aqil:9571"),
}


def nfc(s: object) -> str:
    return unicodedata.normalize("NFC", "" if s is None else str(s))


@dataclass
class Unit:
    c: str
    m: str = ""


@dataclass(frozen=True)
class Form:
    out: str
    rule: str
    alt: Optional[str] = None

    @property
    def cite(self) -> str:
        return RULES[self.rule][1]


@dataclass(frozen=True)
class Refusal:
    rule: str


Answer = Optional[Union[Form, Refusal]]


@dataclass(frozen=True)
class Fact:
    """What the lexicon knows of a written word."""

    lemma: str = ""
    root: str = ""
    pos: str = ""
    plural: str = ""
    gloss: str = ""


class Lexicon(Protocol):
    def fact(self, word: str) -> Optional[Fact]:
        ...


class NoLexicon:
    def fact(self, word: str) -> Optional[Fact]:
        return None


class GivenLexicon:
    def __init__(self, facts: Mapping[str, Mapping[str, str]]) -> None:
        self.facts = facts

    def fact(self, word: str) -> Optional[Fact]:
        f = self.facts.get(nfc(word))
        return Fact(**f) if f else None


def units(s: str) -> List[Unit]:
    """The letters with their marks, a doubled letter as two (the first quiescent)."""
    out: List[Unit] = []
    for ch in nfc(s):
        if _MARK.match(ch):
            if not out:
                continue
            x = out[-1]
            if ch == SHADDA:
                v, x.m = x.m, SUKUN
                out.append(Unit(x.c, v))
            else:
                x.m += ch
        elif _LETTER.match(ch):
            out.append(Unit(ch))
    return out


def join(u: List[Unit]) -> str:
    s, i = "", 0
    while i < len(u):
        x = u[i]
        if i + 1 < len(u) and u[i + 1].c == x.c and x.m == SUKUN:
            s += x.c + SHADDA + u[i + 1].m
            i += 2
        else:
            s += x.c + x.m
            i += 1
    return nfc(s)


def fold(s: str) -> str:
    return "".join(c for c in nfc(s) if _LETTER.match(c)).replace("ى", "ي")


def weak(c: str) -> bool:
    return c != "" and c in WEAK


def without_article(w: str) -> str:
    """The word without «الـ», and without the doubling the article lays on a sun letter."""
    return re.sub("^([ء-ي])([\u064b-\u0650]?)\u0651", r"\1\2", _AL.sub("", w)) if _AL.match(w) else w


class Opened(NamedTuple):
    w: str
    C: List[Unit]
    ta: bool
    fact: Optional[Fact]
    manqus: bool
    voweled: bool


class SaghirNasab:
    #: the words the older table answers for (IsmEngine.SEMAI_NISBA) and the feminines without a mark (IsmEngine.SEMAI_FEM)
    YAFA = frozenset(("قن", "سر", "بس", "قظ"))
    ADJ = re.compile("drunk|thirst|hungr|angr|lazy|propn", re.I)

    def __init__(self, lexicon: Optional[Lexicon] = None, heard_nisba: Tuple[str, ...] = (), feminine: Tuple[str, ...] = ()) -> None:
        self.lexicon = lexicon or NoLexicon()
        self.heard = frozenset(heard_nisba)
        self.feminine = frozenset(feminine)

    # ── the word on the table
    def open(self, word: str) -> Opened:
        w = "".join(ch for ch in nfc(word) if _LETTER.match(ch) or _MARK.match(ch))
        f = self.lexicon.fact(word)
        if _AL.match(w) and not (re.match("^ا[\u064b-\u0652]*ل\u0652?ت", w) and f and f.root[:1] == "ل"):
            w = without_article(w)
        manqus = w.endswith("\u064d") and not (f and f.lemma and not re.search("(?:\u064d|\u0650ي)$", f.lemma)
                                              and re.sub("[\u064b-\u0650\u0652]$", "", without_article(f.lemma)) == w[:-1])
        had = bool(re.search("[\u064b-\u0651]", re.sub("[\u064b-\u0652]$", "", w)))
        w = re.sub("\u064b([اى])$", r"\1", w)
        mn = manqus
        if not had and f and f.lemma and not f.plural:
            lem = without_article(f.lemma)
            lm = re.sub("\u064b(?=[اى]$)", "", re.sub("\u064d$", KASRA + "ي", lem))
            if fold(lm) == fold(w):
                mn = mn or lem.endswith("\u064d")
                w = re.sub(KASRA + "ي$", "\u064d" if mn else KASRA + "ي", lm)
        if not had and f and f.plural and fold(f.plural) == fold(w):
            w = f.plural
        u = units(re.sub("\u064d$", "", re.sub("[\u064b\u064c\u064e\u064f\u0652]$", "", w)))
        if u:
            u[-1].m = ""
        ta = len(u) > 1 and u[-1].c == "ة"
        c = u[:-1] if ta else u
        if ta and c:
            c[-1] = Unit(c[-1].c)
        return Opened(w, c, ta, f, mn, had or bool(re.search("[\u064b-\u0651]", w)))

    @staticmethod
    def _strong(c: List[Unit], a: int, b: int) -> bool:
        return all(i < len(c) and not weak(c[i].c) for i in range(a, b))

    @staticmethod
    def _form(rule: str, out: str, alt: Optional[str] = None) -> Form:
        return Form(nfc(out), rule, nfc(alt) if alt else None)

    @staticmethod
    def _fuayil(a: str, b: str, c: str, d: str) -> str:
        return a + "ُ" + b + "َيْ" + c + "ِ" + d

    # ── the diminutive
    def tasgir(self, word: str) -> Answer:
        w, C, ta, f, _mn, voweled = self.open(word)
        n = len(C)
        if n < 3:
            return None
        c = [x.c for x in C] + [""] * 3
        tail = "َة" if ta else ""
        root = f.root if f else ""
        in_four = not root or all(weak(x) or any(y.c == x for y in C[:4]) for x in root)
        if n == 3 and not ta and C[1].m == SUKUN and c[1] == c[2] and c[0] + c[1] in self.feminine:
            return self._form("t-sinn", c[0] + "ُ" + c[1] + "َيْ" + c[2] + "َة")
        if not ta and n == 6 and self._strong(C, 0, 4) and in_four and c[2] != c[3] and c[1] != c[2]:
            e, b = c[4] + c[5], self._fuayil(*c[:4])
            if e == "ان" and c[0] not in "امإ":
                return self._form("t-baqi", b + "َان")
            if e == "يي":
                return self._form("t-baqi", b + "ِيّ")
            if c[0] == "م" and e == "ات":
                return self._form("t-baqi", b + "َات")
            if c[0] == "م" and e in ("ين", "ون"):
                return self._form("t-baqi", b + ("ِين" if e == "ين" else "ُون"))
        if not ta and n == 5 and c[3] == "ا" and self._strong(C, 0, 3):
            opened = bool(re.match("^[ء-ي]\u064e[ء-ي]\u0652[ء-ي]\u064e?$", join(C[:3])))
            head = c[0] + "ُ" + c[1] + "َيْ" + c[2]
            if c[4] == "ء" and (opened or not voweled and c[0] not in "أإا"):
                return self._form("t-fath", head + "َاء")
            if c[4] == "ن" and opened and f and self.ADJ.search(f.pos + " " + f.gloss):
                return self._form("t-fath", head + "َان")
            if c[0] == "أ" and (f and f.plural or re.match("^أ\u064e[ء-ي]\u0652", join(C[:3]))):
                return self._form("t-fath", "أُ" + c[1] + "َيْ" + c[2] + "َا" + c[4])
        if (not ta and n >= 5 and c[2] == "ا" and not weak(c[3]) and not (n >= 6 and c[n - 1] == "ي" and c[n - 2] == "ي")
                and (f and f.plural or FATHA in C[0].m and KASRA in C[3].m)):
            return Refusal("t-kathra")
        root4 = root or self._mim_root(C)
        if (c[0] == "م" and n >= 5 and len(root4) == 3 and not re.search("[اوىيأإآءؤئ]", root4) and root4[1] != root4[2]
                and not (n == 5 and c[3] in "اوي") and KASRA not in C[0].m):
            rest = "".join(x.c for x in C[1:])
            if re.match("^(?:س?ت|ن)?%s[تطدا]?%s%s?%s$" % (root4[0], root4[1], root4[1], root4[2]), rest):
                b = "مُ" + root4[0] + "َيْ" + root4[1]
                return self._form("t-mim", b + "ِ" + root4[2] + tail, b + "ِي" + root4[2] + tail)
        if not ta and n >= 5 and c[n - 1] in "ىا" and c[0] not in "ما" and not (f and f.plural):
            if n == 5 and c[2] == "ا" and DAMMA in C[0].m:
                return self._form("t-hubara", c[0] + "ُ" + c[1] + "َيْ" + c[3] + "َى", c[0] + "ُ" + c[1] + "َيِّ" + c[3])
            if n == 5 and self._strong(C, 0, 4):
                return self._form("t-alif5", self._fuayil(*c[:4]))
            if n == 6 and self._strong(C, 0, 3) and c[3] in "يوا" and not weak(c[4]):
                return self._form("t-alif5", c[0] + "ُ" + c[1] + "َيْ" + c[2] + "ِي" + c[4])
        if len(root) == 3:
            if n == 3 and c[1] == "ي" and not re.search("[\u064e\u064f\u0650]", C[1].m) and root[1] == "و" and root[0] == c[0] and not weak(c[2]) and FATHA not in C[0].m:
                t = "َة" if ta or "".join(x.c for x in C) in self.feminine else ""
                if c[0] == "ع" and c[2] == "د":
                    return self._form("t-id", "عُيَيْد", "عُوَيْد")
                return self._form("t-asl", c[0] + "ُوَيْ" + c[2] + t)
            if n == 3 and c[1] == "ا" and root[1] == "ي" and c[0] == "ن" and c[2] == "ب":
                return self._form("t-asl", "نُيَيْب")
        if n == 4 and c[0] == "م" and c[1] == "و" and FATHA not in C[0].m and self._strong(C, 2, 4) and (root[:1] == "ي" or c[2] + c[3] in self.YAFA):
            return self._form("t-asl", "مُيَيْ" + c[2] + "ِ" + c[3] + tail)
        if not ta and n == 5 and c[3] == "ا" and c[4] == "ء":
            return Refusal("t-hamza")
        if n == 6 and self._strong(C, 0, 4) and weak(c[4]) and not root and c[0] not in "أإاموتي":
            return None      # عَنْدَلِيب: five original letters and a long vowel
        if (n >= 5 and not (n == 5 and c[3] in "اوي" and not weak(c[4])) and not (self._strong(C, 0, n) and not self._augmented(C, root))
                and not (c[3] == "ا" and c[4] in "ءن" and n == 5)):
            return Refusal("t-zawaid")
        return None

    @staticmethod
    def _mim_root(u: List[Unit]) -> str:
        """The root a vowelled مُـ participle shows of itself, where the lexicon has none."""
        if not u or u[0].c != "م" or DAMMA not in u[0].m:
            return ""
        s = "".join(x.c for x in u)

        def sk(i: int) -> bool:
            return i < len(u) and u[i].m == SUKUN

        for pat, ok in (("^مست([^ا])([^ا])([^ا])$", lambda: sk(1)), ("^م(.)ت([^ا])([^ا])$", lambda: sk(1) and FATHA in u[2].m), ("^من([^ا])([^ا])([^ا])$", lambda: sk(1) and FATHA in u[2].m),
                        ("^م(.)ا(.)(.)$", lambda: True), (r"^مت(.)(.)\2(.)$", lambda: sk(3)), (r"^م(.)(.)\2(.)$", lambda: sk(2))):
            m = re.match(pat, s)
            if m and ok():
                return "".join(m.groups())
        return ""

    @staticmethod
    def _augmented(c: List[Unit], root: str) -> bool:
        if root:
            return len(c) > 3
        return c[0].c in "أإاموتي" or any(i and c[i - 1].c == x.c for i, x in enumerate(c))

    # ── the nisba
    def nisba(self, word: str) -> Answer:
        w, C, ta, f, manqus, voweled = self.open(word)
        n = len(C)
        if n < 2:
            return None
        c = [x.c for x in C]
        whole = "".join(c)
        if whole + ("ة" if ta else "") in self.heard or whole in self.heard:
            return None
        root = f.root if f else ""

        def v(i: int) -> str:
            m = re.search("[\u064e\u064f\u0650]", C[i].m)
            return m.group(0) if m else ""

        def stem(k: int, last: str) -> str:
            return join([Unit(x.c, last if i == k - 1 else x.m) for i, x in enumerate(C[:k])])

        if not ta and whole in ("بنت", "أخت", "اخت"):
            return self._form("n-bint", "بَنَوِيّ", "بِنْتِيّ") if whole == "بنت" else self._form("n-bint", "أَخَوِيّ", "أُخْتِيّ")
        if manqus and not ta:
            if n == 2:
                return self._form("n-manqus", "آ" + c[1] + "ِيّ", "آ" + c[1] + "َوِيّ") if c[0] == "آ" else self._form("n-manqus", c[0] + "َ" + c[1] + "َوِيّ")
            if n == 3 and c[1] != "ا" and not f:
                return None
            if n == 3:
                return self._form("n-manqus", stem(3, "ِ") + "يّ", stem(3, "َ") + "وِيّ")
            return self._form("n-manqus", stem(n, "ِ") + "يّ")
        if not ta and n >= 4 and c[-1] == "ي" and c[-2] != "ي" and KASRA in C[-2].m:
            return self._form("n-manqus", stem(3, "ِ") + "يّ", stem(3, "َ") + "وِيّ") if n == 4 else self._form("n-manqus", stem(n - 1, "ِ") + "يّ")
        if not ta and (c[-1] == "ى" or c[-1] == "ا" and c[-2] == "ي"):
            if n == 4 and C[1].m == SUKUN and (c[0] == "م" or c[0] == "أ" and v(0) == FATHA) and voweled:
                return self._form("n-malha", stem(3, "َ") + "وِيّ", stem(3, "ِ") + "يّ")
            if n >= 5:
                return self._form("n-alif5", stem(n - 1, "ِ") + "يّ")
            if n == 4 and C[1].m == SUKUN and c[0] != "م" and voweled:
                return self._form("n-alif4", stem(3, "ِ") + "يّ", stem(3, "َ") + "وِيّ")
        if ta and n == 2 and len(root) == 3 and root[0] == "و" and root[1] == c[0] and root[2] == c[1] and not weak(c[1]):
            return self._form("n-ida", c[0] + (v(0) or KASRA) + c[1] + "ِيّ")
        if not ta and n == 3 and c[1] == "ي" and c[2] == "ي" and C[1].m == SUKUN and root:
            return self._form("n-hayy", c[0] + ("َوَوِيّ" if root[1] == "و" else "َيَوِيّ"))
        yy = n >= 3 and c[-1] == "ي" and c[-2] == "ي" and (voweled or ta)
        if yy and n >= 5 and not ta:
            return self._form("n-shafii", stem(n - 2, "ِ") + "يّ", stem(n - 2, "َ") + "وِيّ" if c[0] == "م" and n == 5 and root and weak(root[2]) else None)
        if yy and n == 4 and v(0):
            return self._form("n-yaa", c[0] + v(0) + c[1] + "َوِيّ")
        if not ta and n == 4 and c[1] == "ي" and c[2] == "ي" and KASRA in C[2].m and c[3] != "ي":
            return self._form("n-tayyib", c[0] + "َيْ" + c[3] + "ِيّ")
        if ta and n == 4 and c[2] == "ي" and v(0):
            same = c[1] == c[3]
            if v(0) == FATHA and v(1) == KASRA and (same or weak(c[1])):
                return self._form("n-tawil", stem(4, "ِ") + "يّ")
            if v(0) == DAMMA and v(1) == FATHA and KASRA not in C[2].m:
                return self._form("n-tawil", stem(4, "ِ") + "يّ") if same else self._form("n-fuayla", c[0] + "ُ" + c[1] + "َ" + c[3] + "ِيّ")
        if not ta and n == 3 and v(1) == KASRA and v(0) in (DAMMA, KASRA) and v(0) and not weak(c[2]):
            mid = ("ؤ" if v(0) == DAMMA else "ئ") if c[1] in "أإئؤء" else c[1]
            return self._form("n-kasra", c[0] + v(0) + mid + "َ" + c[2] + "ِيّ")
        if not ta and n >= 4 and c[-1] == "ء" and c[-2] == "ا" and root and weak(root[2]) and voweled and not self.fem_hamza(w):
            s = join(C[:-1])
            return self._form("n-kisa", s + "ئِيّ", s + "وِيّ")
        return None

    @staticmethod
    def fem_hamza(stem: str) -> bool:
        """IsmEngine.femHamza: فَعْلَاء، فُعَلَاء، أَفْعِلَاء — the alif of femininity."""
        t = re.sub("[\u064b\u064c\u064d]", "", stem)
        return any(re.match(p, t) for p in ("^[^ا]َ[^ا]ْ[^ا]َاء$", "^[^ا]ُ[^ا]َ[^ا]َاء$", "^أَ[^ا]ْ[^ا]ِ[^ا]َاء$"))
