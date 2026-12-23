"""More of al-Raḍī's and Ibn ʿAqīl's diminutive and nisba (v374-QWD) — the forms those two books build and SaghirNasab refused or misread.

One class per rule: its line in the book, its shape (`take`), what it leaves alone, its own `on`. `alt` and `also` are forms the book permits beside the
first; where two imāms differ (`who`) both are named. The word is opened by SaghirNasab — the same letters, the same question to the lexicon.

Twin of the page's `Saghir374`; the page's record (tools/saghir_page374.js) is held word for word by tests/test_saghir374.py.
"""

from __future__ import annotations

import re
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Callable, ClassVar, Dict, List, NamedTuple, Optional, Tuple

from qissa_core.core_grammar.sarf.saghir_nasab import SUKUN, Lexicon, Opened, SaghirNasab, fold, nfc, without_article

Nisba = Callable[[str], Optional[Tuple[str, Optional[str]]]]
_VOWEL = re.compile("[\u064e\u064f\u0650]")


def bare(s: str) -> str:
    return re.sub("[^ء-ي]", "", nfc(s))


class Out(NamedTuple):
    out: str
    alt: Optional[str] = None
    also: Tuple[str, ...] = ()
    who: Tuple[str, ...] = ()
    at: str = ""


@dataclass(frozen=True)
class Built:
    out: str
    rule: str
    cite: str
    alt: Optional[str] = None
    also: Tuple[str, ...] = ()
    who: Tuple[str, ...] = ()


@dataclass(frozen=True)
class Unsaid:
    rule: str


class Word:
    """An opened word read by position: its letter, its vowel, its sukūn; past the end there is nothing."""

    def __init__(self, o: Opened) -> None:
        self.o, self.C, self.ta, self.n, self.fact = o, o.C, o.ta, len(o.C), o.fact
        self.voweled = o.voweled

    def c(self, i: int) -> str:
        return self.C[i].c if 0 <= i < self.n else ""

    def v(self, i: int) -> str:
        m = _VOWEL.search(self.C[i].m) if 0 <= i < self.n else None
        return m.group(0) if m else ""

    def sk(self, i: int) -> bool:
        return 0 <= i < self.n and self.C[i].m == SUKUN

    def strong(self, a: int, b: int) -> bool:
        return SaghirNasab._strong(self.C, a, b)

    @property
    def letters(self) -> str:
        return "".join(x.c for x in self.C)


def seat(c: str) -> str:
    """A hamza under its kasra: طُمَيْئِينَة."""
    return "ئ" if c in "أؤإآ" else c


def five(a: str, b: str, c: str, d: str, t: str = "") -> str:
    return a + "ُ" + b + "َيْ" + seat(c) + "ِ" + d + t


def six(a: str, b: str, c: str, d: str, t: str = "") -> str:
    return a + "ُ" + b + "َيْ" + seat(c) + "ِي" + d + t


class SarfQaida(ABC):
    id: ClassVar[str]
    cite: ClassVar[Tuple[str, str]]

    def __init__(self) -> None:
        self.on = True

    @abstractmethod
    def take(self, t: Word) -> Optional[Out]:
        ...

    def ask(self, t: Word) -> Optional[Built]:
        r = self.take(t) if self.on else None
        if r is None:
            return None
        return Built(nfc(r.out), self.id, r.at or self.cite[1], nfc(r.alt) if r.alt else None, tuple(nfc(x) for x in r.also), r.who)


# ── the diminutive ───────────────────────────────────────────────────────────────────────────────
class Nass(SarfQaida):
    """The words the book itself takes: which letter is the augment is known of them, not seen in them."""

    id = "t-nass"
    cite = ("عُضَيْمِيز، وَجُحَيْفل، وعُجَيْنِس", "radi:2139")
    _IMAMS = ("سيبويه", "المبرد")
    WORDS: ClassVar[Dict[str, Out]] = {
        "عنتريس": Out("عُتَيْرِيس", at="radi:2133"), "منجنيق": Out("مُجَيْنِيق", at="radi:2128"), "خنشليل": Out("خُنَيْشِيل", at="radi:2133"),
        "منجنين": Out("مُنَيْجِين", at="radi:2133"), "عيضموز": Out("عُضَيْمِيز"), "جحنفل": Out("جُحَيْفِل"), "عجنس": Out("عُجَيْنِس"),
        "عنكبوت": Out("عُنَيْكِب", "عُنَيْكِبِيت"), "إبراهيم": Out("بُرَيْهِيم", "أُبَيْرِيه", who=_IMAMS), "إسماعيل": Out("سُمَيْعِيل", "أُسَيْمِيع", who=_IMAMS),
        "قرعبلانة": Out("قُرَيْعِبَة", at="radi:1634"), "ماء": Out("مُوَيْه", at="radi:1760")}

    def take(self, t):
        return self.WORDS.get(bare(t.o.w))


class Wasl(SarfQaida):
    """The maṣdars of a joined hamza: it falls, and the ṭāʾ / dāl of iftiʿāl goes back to its tāʾ (radi:2127). Weak last letters and merged ones stay unsaid."""

    id = "t-wasl"
    cite = ("ويسقط جميع همزات الوصل، في الرباعي كانت أو في الثلاثي، تقول في افتقار وانطلاق: فُتَيْقِير ونُطَيْلِيق", "radi:2120")

    def take(self, t):
        c, n = t.c, t.n
        if t.ta or c(0) != "ا" or c(n - 2) != "ا" or t.v(0) == "َ" or c(n - 1) == "ء":
            return None
        if n == 7 and c(1) == "س" and c(2) == "ت" and t.strong(3, 5) and t.strong(6, 7):
            return Out(six("ت", c(3), c(4), c(6)))
        if n != 6 or not t.strong(1, 4) or not t.strong(5, 6) or c(1) == c(2):
            return None
        if c(2) == "ت" or c(2) == "ط" and c(1) in "صضطظ" or c(2) == "د" and c(1) in "دذز":
            return Out(six(c(1), "ت", c(3), c(5)))
        return Out(six("ن", c(2), c(3), c(5))) if c(1) == "ن" else None


class Rubai(SarfQaida):
    """Four radicals with augments: every augment falls but the length before the last letter."""

    id = "t-rubai"
    cite = ("وتقول في قَمَحْدُوَة وسُلَحْفَاةٍ: قُمَيْحِدَة وسُلَيْحِفَة", "radi:2128")

    def take(self, t):
        c, n = t.c, t.n
        if t.ta:
            if n == 5 and t.strong(0, 4) and c(4) in "وا" and c(0) != "م" and c(2) != c(3) and c(2) != "ن":
                return Out(five(c(0), c(1), c(2), c(3), "َة"))
            return Out(six(c(0), c(1), c(2), c(3), "َة")) if n == 6 and t.strong(0, 4) and c(4) == "ي" and c(5) == c(3) else None
        if n == 7 and c(0) == "ا" and c(3) == "ن" and c(5) == "ا" and t.strong(1, 5) and t.strong(6, 7):
            return Out(six(c(1), c(2), c(4), c(6)))
        if c(0) != "م" or t.v(0) != "ُ" or not t.strong(1, n) or t.v(1) == "":
            return None
        return Out(five(c(1), c(2), c(3), c(4))) if n == 5 and t.v(1) == "َ" and t.sk(2) and c(2) != c(3) else None


class Muqshair(SarfQaida):
    id = "t-muqshair"
    cite = ("وَيُحْذَفُ زِيَادَاتُ الرُّبَاعِيِّ كُلُّهَا مُطْلَقاً غَيْرَ الْمَدَّةِ كَقُشَيْعِرٍ في مُقْشَعِرٍّ", "radi:2041")

    def take(self, t):
        c = t.c
        if t.ta or t.n != 6 or c(0) != "م" or t.v(0) != "ُ" or not t.sk(1) or not t.strong(1, 6):
            return None
        if c(4) == c(5) and t.v(2) == "َ" and not t.sk(3) and c(2) != "ت":
            return Out(five(c(1), c(2), c(3), c(4)))
        return Out(five(c(1), c(2), c(4), c(5))) if c(2) != "ت" and c(3) == "ن" and t.sk(3) and t.v(2) == "َ" else None


class Tarquwa(SarfQaida):
    id = "t-tarquwa"
    cite = ("وكذا تقول في تَرْقُوَةٍ: تُرَيْقِيَة", "radi:2045")

    def take(self, t):
        return Out(five(t.c(0), t.c(1), t.c(2), "ي", "َة")) if t.ta and t.n == 4 and t.c(3) == "و" and t.strong(0, 3) else None


class Takhyir(SarfQaida):
    """Two augments of equal worth, the nūn and the soft letter: either falls."""

    id = "t-takhyir"
    cite = ("فَإِنْ تَسَاوَيَا فَمُخَيَّرٌ كَقُلَيْسِيَةٍ وَكَقُلَيْنِسَةٍ وَحُبَيْنِط وَحُبَيطٍ", "radi:2041")

    def take(self, t):
        c = t.c
        if t.n != 5 or c(2) != "ن" or not t.strong(0, 4) or c(0) in "مأإا":
            return None
        if t.ta and c(4) == "و":
            return Out(five(c(0), c(1), "ن", c(3), "َة"), five(c(0), c(1), c(3), "ي", "َة"))
        if not t.ta and c(4) == "ى":
            return Out(five(c(0), c(1), "ن", c(3)), c(0) + "ُ" + c(1) + "َيْ" + c(3) + "ٍ", (six(c(0), c(1), "ن", c(3)),))
        return None


class Ata(SarfQaida):
    """Three yāʾs meet at the end and the last is forgotten; سَمَاء, a feminine brought back to three letters, takes the ة (radi:1970)."""

    id = "t-ata"
    cite = ("قال السيرافي: تقول في عطاء: عُطَيّ، وفي قضاء قُضَيّ، وفي سِقاية سقية، وفي إداوة أَدَيَّة", "radi:1941")

    def take(self, t):
        c, root = t.c, t.fact.root if t.fact else ""
        if t.n != 4 or c(2) != "ا" or not t.strong(0, 2):
            return None
        head = ("أ" if c(0) in "إآ" else c(0)) + "ُ" + c(1)
        if t.ta:
            return Out(head + "َيَّة") if c(3) in "يو" else None
        if c(3) != "ء" or not root or root[2] not in "ويى" or root[1] != c(1):
            return None
        return Out(head + ("َيَّة" if bare(t.o.w) == "سماء" else "َيّ"))


class Atawwad(SarfQaida):
    id = "t-atawwad"
    cite = ("وإذا صغرت عَطَوَّداً فعند سيبويه تحذف الواو الأولى", "radi:2069")

    def take(self, t):
        c = t.c
        if t.ta or t.n != 5 or c(0) in "مت" or not (c(2) == c(3) == "و") or not t.sk(2) or t.v(1) != "َ" or not t.strong(0, 2) or not t.strong(4, 5):
            return None
        b = c(0) + "ُ" + c(1) + "َيِّ"
        return Out(b + c(4), b + "ي" + c(4), who=("سيبويه", "المبرد"))


class Muqawwam(SarfQaida):
    """مُقَوَّم: the mīm stays and one of the two wāws falls, as in مُقَدِّم."""

    id = "t-muqawwam"
    cite = ("كَمُطَيْلِقٍ وَمُغَيْلِم وَمُضَيْرِبٍ وَمُقَيْدِمٍ فِي مُنْطَلِقٍ وَمُغْتَلمٍ وَمُضَارِبٍ وَمُقَدِّمٍ", "radi:2041")

    def take(self, t):
        c = t.c
        if (t.ta or t.n != 5 or c(0) != "م" or t.v(0) != "ُ" or not (c(2) == c(3) == "و") or not t.sk(2) or t.v(1) != "َ"
                or not t.strong(1, 2) or not t.strong(4, 5)):
            return None
        b = "مُ" + c(1) + "َيِّ"
        return Out(b + c(4), b + "ي" + c(4))


class Mukarrar(SarfQaida):
    """A repeated radical is worth more than the nūn: it stays and is merged."""

    id = "t-mukarrar"
    cite = ("فتقول على هذا في عَفَنْجَج عُفَيْجٌّ بالإدغام أيضاً كأصَيْمٍّ", "radi:2076")

    def take(self, t):
        c = t.c
        ok = not t.ta and t.n == 5 and c(2) == "ن" and c(3) == c(4) and t.strong(0, 5) and c(0) not in "مأإا"
        return Out(c(0) + "ُ" + c(1) + "َيْ" + c(3) + "ّ") if ok else None


class Abawthuran(SarfQaida):
    """The alif and nūn that stand fifth once what must fall has fallen."""

    id = "t-abawthuran"
    cite = ("وذلك كما تقول في عَبَوْثَرَان عُبَيْثِرَان، لأن الواو زائدة", "radi:1634")

    def take(self, t):
        c, n = t.c, t.n
        if t.ta or c(n - 2) != "ا" or c(n - 1) != "ن":
            return None
        if n == 7 and c(2) == "و" and t.strong(0, 2) and t.strong(3, 5):
            return Out(five(c(0), c(1), c(3), c(4), "َان"))
        return Out(five(c(0), c(1), c(2), "ي", "َان")) if n == 6 and c(1) == c(2) and t.sk(1) and c(3) == "ي" and t.strong(0, 3) else None


class Afal(SarfQaida):
    """Typed bare: the hamza written above says أَفْعَال."""

    id = "t-afal"
    cite = ("يجب فتح ما ولى ياء التصغير إن وليته تاء التأنيث أو ألفه المقصورة أو الممدودة أو ألف أفعال جمعا", "ibn_aqil:9436")

    def take(self, t):
        c = t.c
        ok = not t.ta and not t.voweled and t.n == 5 and c(0) == "أ" and c(3) == "ا" and t.strong(1, 3) and t.strong(4, 5) and c(4) != "ء"
        return Out("أُ" + c(1) + "َيْ" + c(2) + "َا" + c(4)) if ok else None


class Abqari(SarfQaida):
    """Typed bare: a yāʾ after four sound letters is the nisba's, and is not counted."""

    id = "t-abqari"
    cite = ("أنه لا يضر بقاؤها مفصولة عن ياء التصغير بحرفين أصليين", "ibn_aqil:9447")

    def take(self, t):
        c = t.c
        ok = not t.ta and not t.voweled and t.n == 5 and c(4) == "ي" and t.strong(0, 4) and c(0) not in "مأإت"
        return Out(five(c(0), c(1), c(2), c(3), "ِيّ")) if ok else None


# ── the nisba ────────────────────────────────────────────────────────────────────────────────────
class Raya(SarfQaida):
    """An ʿayn turned to alif before the yāʾ: the yāʾ as it is — the more regular —, a hamza, or a wāw."""

    id = "n-raya"
    cite = ("نحو آية وآى وغاية وغاي وراية وراي، فالأقيس ترك الياء بحالها", "radi:2751")

    def take(self, t):
        c = t.c
        if not t.ta or c(t.n - 1) != "ي" or not (t.n == 3 and c(1) == "ا" and t.strong(0, 1) or t.n == 2 and c(0) == "آ"):
            return None
        a = c(0) + ("" if c(0) == "آ" else "َا")
        return Out(a + "يِيّ", a + "ئِيّ", (a + "وِيّ",))


class Siqaya(SarfQaida):
    id = "n-siqaya"
    cite = ("وإِن كانت الألف زائدة - وهو الكثير الغالب كما في سِقَايَةَ ونُقَاية - قلب الياء همزةً في النسب", "radi:2760")

    def take(self, t):
        c = t.c
        if not t.ta or t.n != 4 or c(2) != "ا" or c(3) not in "يو" or not t.strong(0, 2):
            return None
        s = c(0) + t.v(0) + c(1) + "َا"
        return Out(s + "ئِيّ", s + "وِيّ") if c(3) == "ي" else Out(s + "وِيّ")


class Maa(SarfQaida):
    id = "n-ma"
    cite = ("فالنسب إلى ماء مائى بلا", "radi:2793")

    def take(self, t):
        return None if t.ta else {"ماء": Out("مَائِيّ"), "شاء": Out("شَاوِيّ", "شَائِيّ")}.get(t.letters)


class Ithnan(SarfQaida):
    id = "n-ithnan"
    cite = ("ثم ينسب إِلى اثنان اثْنِيّ أَو ثَنَوِيّ", "radi:2906")

    def take(self, t):
        return Out("اثْنِيّ", "ثَنَوِيّ") if re.fullmatch("[اإ]ثن(ان|ين)", t.letters) else None


class Mazj(SarfQaida):
    id = "n-mazj"
    cite = ("وفي بعلبك بعلى", "ibn_aqil:9551")

    def take(self, t):
        return Out("بَعْلِيّ", "بَعْلَبَكِّيّ") if re.fullmatch("بعلبكك?", t.letters) else None


class Jam(SarfQaida):
    """A plural that is still a plural is taken back to its one, which the lexicon knows; أَنْصَار goes as a name (ibn_aqil:9577)."""

    id = "n-jam"
    cite = ("إذا نسب إلى جمع باق على جمعيته جيء بواحده ونسب إليه كقولك في النسب إلى الفرائض فرضي", "ibn_aqil:9576")

    def __init__(self, nisba: Optional[Nisba] = None) -> None:
        super().__init__()
        self.nisba = nisba

    def take(self, t):
        if t.letters == "فرائض":
            return Out("فَرَضِيّ")
        f = t.fact
        if not f or not f.plural or not f.lemma or t.ta or re.fullmatch("أن[صم]ار", t.letters) or fold(f.plural) == fold(f.lemma) or not self.nisba:
            return None
        r = self.nisba(f.lemma)
        return Out(r[0], r[1]) if r else None


class Murakkab(SarfQaida):
    """A name of two words (ibn_aqil:9551): a sentence gives its first; an iḍāfa its second after ابن / أبو, where the first would be taken for another's name
    (عَبْد — al-Raḍī, radi:2898, says عَبْدِيّ: both named), or where the second makes it known; else its first (امْرُؤ الْقَيْس)."""

    id = "n-murakkab"
    cite = ("وإن كان مركبا تركيب إضافة فإن كان صدره ابنا أو أبا أو كان معرفا بعجزه حذف صدره وألحق عجزه ياء النسب", "ibn_aqil:9551")

    def __init__(self, nisba: Optional[Nisba] = None) -> None:
        super().__init__()
        self.nisba = nisba

    def take(self, t):
        return None

    def phrase(self, phrase: str, engine: SaghirNasab):
        w = nfc(phrase).strip().split()
        if not self.on or len(w) != 2:
            return None

        def one(x: str) -> Optional[str]:
            r = self.nisba(x) if self.nisba else None
            return r[0] if r else None

        def mk(out: Optional[str], alt: Optional[str] = None):
            return Built(nfc(out), self.id, self.cite[1], nfc(alt) if alt and alt != out else None) if out else None

        a, second = re.sub("[أإآ]", "ا", bare(w[0])), engine.open(re.sub("[\u064b-\u0650\u0652]$", "", w[1])).w
        if a in ("ابن", "ابو", "ابي", "ابا"):
            return mk(one(second))
        if a == "عبد":
            return mk(one(second), "عَبْدِيّ")
        if re.fullmatch("امر[ئؤا]", a):
            return mk("امْرِئِيّ", "مَرَئِيّ")
        if re.search("\u064b\u0651?ا?$", w[1]) and w[0].endswith("َ"):
            return mk(one(w[0][:-1]))
        if re.search("[\u064d\u0650]$", w[1]) and not re.search("[\u064b-\u064d]$", w[0]):
            return mk(one(second), one(re.sub("[\u064e-\u0650]$", "", w[0])))
        return Unsaid(self.id)


class Saghir374:
    """The two chapters, each rule in the page's order; asked before SaghirNasab."""

    def __init__(self, lexicon: Optional[Lexicon] = None, nisba: Optional[Nisba] = None) -> None:
        self.on, self.engine = True, SaghirNasab(lexicon)
        self.TASGIR: List[SarfQaida] = [Nass(), Wasl(), Rubai(), Muqshair(), Tarquwa(), Takhyir(), Ata(), Atawwad(), Muqawwam(), Mukarrar(), Abawthuran(), Afal(), Abqari()]
        self.NISBA: List[SarfQaida] = [Raya(), Siqaya(), Maa(), Ithnan(), Mazj(), Jam(nisba)]
        self.murakkab = Murakkab(nisba)

    def _find(self, rules: List[SarfQaida], word: str) -> Optional[Built]:
        if not self.on:
            return None
        t = Word(self.engine.open(word))
        return next((x for x in (r.ask(t) for r in rules) if x), None)

    def tasgir(self, word: str) -> Optional[Built]:
        return self._find(self.TASGIR, word)

    def nisba(self, word: str):
        if re.search(r"\S\s+\S", word.strip()):
            return self.murakkab.phrase(word, self.engine) if self.on else None
        return self._find(self.NISBA, word)

    def cites(self) -> Dict[str, Tuple[str, str]]:
        return {r.id: r.cite for r in (*self.TASGIR, *self.NISBA, self.murakkab)}


__all__ = ["Built", "Saghir374", "SarfQaida", "Unsaid", "without_article"]
