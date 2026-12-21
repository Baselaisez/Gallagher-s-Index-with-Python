"""Lāmiyyat al-Afʿāl's four rules (R1–R4), the Python twin of the page's ``Lamiyya371`` (v371-P).

Ibn Mālik's Lāmiyyat al-Afʿāl with Baḥraq's commentary «فتح الأقفال وحل الإشكال» (al-Sharḥ al-Kabīr, Shamela 133416; the source
research/sources/lamiyyat-al-afal-bahraq-src.txt, the ledger content/rules/coverage_lamiyya.json).  Every answer carries the
ledger anchor (``lam:L<line>`` = the source line that quotes the verse) and the printed page it rests on.

* R1 :class:`MudariQiyas`   — the muḍāriʿ's ʿayn of a Form I verb by the class of its letters (lam:L178 … lam:L488);
* R2 :class:`MasdarQiyas`   — the Form I maṣdar by qiyās (lam:L959, lam:L977, lam:L983);
* R3 :class:`MafalaBuilder` — مَفْعَلَة, the land where a thing abounds, from a three-letter noun (lam:L1186, lam:L1194);
* R4 :class:`HollowPassive` — the past passive of the hollow verb and of فَاعَلَ (lam:L790, lam:L776), built on
  :class:`PassiveVowelRule`, the twin of the page's ``sjMajhul0`` («ضُمَّ أَوَّلُهُ وَكُسِرَ مَا قَبْلَ آخِرِهِ»).

A ruling the letters cannot decide (the mughālaba of lam:L417, a verb's meaning — a voice, an illness, a craft) is NAMED in
``unless``, never applied.  The smoke check «v371-P — the OOP core's twins agree» hands the page's answers and this module's to
tools/lamiyya_agree.py over the shelf's Form I verbs, roots and past cells; the disagreements are pinned at 0.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Dict, List, Literal, Mapping, Optional, Sequence, Tuple, Union

from ...orthography import seat
from .bab import ShelfIndex, attested, nfc, root_key

Mazi = Literal["a", "i", "u"]
RootLike = Union[str, Sequence[str]]

#: the throat letters (ḥurūf al-ḥalq) of lam:L426: ء ه ع ح غ خ
THROAT = frozenset("ءهعحغخ")


@dataclass(frozen=True)
class Cite:
    """A place in the book: the ledger anchor and the printed page."""

    id: str
    page: int


#: the page's ``Lamiyya371.CITE``, key for key
CITES: Mapping[str, Cite] = {
    "u": Cite("lam:L178", 60), "i": Cite("lam:L178", 60), "iBoth": Cite("lam:L183", 60), "iKasr": Cite("lam:L189", 61),
    "kasr": Cite("lam:L211", 65), "gemMuta": Cite("lam:L270", 78), "damm": Cite("lam:L388", 92), "gutt": Cite("lam:L426", 99),
    "guttCond": Cite("lam:L453", 106), "either": Cite("lam:L488", 113), "mughalaba": Cite("lam:L417", 98),
    "msMuta": Cite("lam:L959", 181), "msLazimA": Cite("lam:L959", 181), "msVoice": Cite("lam:L975", 184),
    "msLazimI": Cite("lam:L977", 184), "msU": Cite("lam:L983", 185), "msIll": Cite("lam:L997", 187),
    "msFlight": Cite("lam:L1000", 187), "msCraft": Cite("lam:L1005", 188), "mafala": Cite("lam:L1186", 216),
    "mafala4": Cite("lam:L1194", 217),
}


def letters3(root: RootLike) -> Optional[Tuple[str, str, str]]:
    """The page's ``Lamiyya371.rs``: three radicals (every hamza «ء», the final yāʾ «ي»), or ``None`` for any other count."""
    k = root_key("".join(root) if not isinstance(root, str) else root)
    return (k[0], k[1], k[2]) if len(k) == 3 else None


def _weak(c: str) -> bool:
    return c in ("و", "ي")


# ---------------------------------------------------------------- R1
@dataclass(frozen=True)
class QiyasAnswer:
    """R1's answer: the bābs the qiyās gives first, the ones it also allows, the rule's key, its place, what may overrule it.

    Bāb numbers are the shelf's: 1 نَصَرَ, 2 ضَرَبَ, 3 فَتَحَ, 4 عَلِمَ, 5 حَسُنَ, 6 حَسِبَ.
    """

    babs: Tuple[int, ...]
    also: Tuple[int, ...]
    rule: str
    cite: Cite
    unless: Tuple[str, ...] = ()

    def admits(self, bab: int) -> bool:
        return bab in self.babs or bab in self.also


class MudariQiyas:
    """R1 — the muḍāriʿ's ʿayn of a Form I verb by class (Lāmiyya pp. 60–113).

    فَعُلَ → يَفْعُلُ and فَعِلَ → يَفْعَلُ (lam:L178); the heard فَعِلَ with both يَفْعَلُ / يَفْعِلُ (lam:L183) or with kasr alone (lam:L189);
    kasr for the wāw fāʾ, the yāʾ ʿayn, the yāʾ lām (the lafīf too) and the doubled lāzim (lam:L211); ḍamm for the doubled
    transitive (lam:L270) and the wāw ʿayn or lām (lam:L388); fatḥ for a throat ʿayn or lām (lam:L426, its conditions lam:L453);
    otherwise kasr or ḍamm (lam:L488).
    """

    #: lam:L183 «وجهان فيه من أحسب مع وغرت وحر ... ت أنعم بئست يئست أوله يبس وهلا» — the verse's words read as roots (review pending)
    HEARD_BOTH: Tuple[str, ...] = ("حسب", "وغر", "وحر", "نعم", "بءس", "يءس", "وله", "يبس", "وهل")
    #: lam:L189 «وأفرد الكسر فيما من ورث وولى ... ورم ورعت ومقت مع وفقت حلا» + «وثقت مع وري المخ»
    HEARD_KASR: Tuple[str, ...] = ("ورث", "ولي", "ورم", "ورع", "ومق", "وفق", "وثق", "وري")
    MUGHALABA: Tuple[str, ...] = ("mughalaba",)

    @staticmethod
    def _out(babs: Sequence[int], also: Sequence[int], rule: str, unless: Sequence[str] = ()) -> QiyasAnswer:
        return QiyasAnswer(tuple(babs), tuple(also), rule, CITES[rule], tuple(unless))

    def answer(self, root: RootLike, mazi: Mazi = "a", lazim: Optional[bool] = None) -> Optional[QiyasAnswer]:
        """``mazi``: the māḍī's ʿayn vowel; ``lazim``: True / False / None (unknown).  ``None`` for a root of other than three letters."""
        r = letters3(root)
        if r is None:
            return None
        f, a, l = r
        key = f + a + l
        o = self._out
        if mazi == "u":
            return o([5], [], "u")
        if mazi == "i":
            if key in self.HEARD_KASR:
                return o([6], [], "iKasr")
            if key in self.HEARD_BOTH:
                return o([4, 6], [], "iBoth")
            return o([4], [], "i")
        unl = self.MUGHALABA   # فَاعَلَنِي فَفَعَلْتُهُ أَفْعُلُهُ: the meaning, not the letters (lam:L417)
        if a == l and not _weak(a):   # the doubled: lāzim kasr (L211), transitive ḍamm (L270)
            if lazim is True:
                return o([2], [], "kasr", unl)
            if lazim is False:
                return o([1], [], "gemMuta", unl)
            return o([1, 2], [], "gemMuta", unl)
        if l == "ي":
            # سَعَى يَسْعَى (L426), بَغَى يَبْغِي the famous kasr (L453); رَمَى يَرْمِي، أَتَى يَأْتِي and the lafīf (L211)
            return o([3], [2], "gutt", ("famous",) + unl) if a in THROAT else o([2], [], "kasr", unl)
        if a == "و":
            return o([1], [], "damm")   # قَالَ يَقُولُ (L388): the weak ʿayn decides before a throat lām
        if a == "ي":
            return o([2], [3] if l in THROAT else [], "kasr")   # بَاعَ يَبِيعُ (L211)
        if l == "و":
            return o([1], [], "damm", unl)   # دَعَا يَدْعُو (L388), a throat ʿayn notwithstanding
        if f == "و":
            return o([2], [3] if (a in THROAT or l in THROAT) else [], "kasr", unl)   # وَعَدَ يَعِدُ (L211); وَضَعَ يَضَعُ allowed (L426)
        if a in THROAT or l in THROAT:
            return o([3], [1, 2], "gutt", ("famous",) + unl)   # سَأَلَ يَسْأَلُ (L426), unless famous with kasr / ḍamm (L453)
        return o([1, 2], [], "either", ("famous",) + unl)   # «فاكسر أو اضمم» (L488)


# ---------------------------------------------------------------- R2
@dataclass(frozen=True)
class MasdarAnswer:
    """R2's answer: the maṣdar shapes the qiyās gives, the rule's key, its place, and the meanings that move it."""

    shapes: Tuple[str, ...]
    rule: str
    cite: Cite
    unless: Tuple[str, ...] = ()


class MasdarQiyas:
    """R2 — the Form I maṣdar by qiyās (Lāmiyya pp. 181–185): فَعْل of the transitive; فُعُول of the lāzim فَعَلَ, short of a voice,
    an illness, a flight or a craft (lam:L959, the list lam:L975–L1005); فَعَل of the lāzim فَعِلَ, a colour excepted (lam:L977);
    فَعَالَة / فُعُولَة of فَعُلَ (lam:L983)."""

    def answer(self, mazi: Mazi = "a", lazim: Optional[bool] = None) -> Optional[MasdarAnswer]:
        def o(shapes: Sequence[str], rule: str, unless: Sequence[str] = ()) -> MasdarAnswer:
            return MasdarAnswer(tuple(shapes), rule, CITES[rule], tuple(unless))
        if mazi == "u":
            return o(["فَعَالَة", "فُعُولَة"], "msU")
        if lazim is False:
            return o(["فَعْل"], "msMuta")
        if lazim is not True:
            return None
        if mazi == "i":
            return o(["فَعَل"], "msLazimI", ["colour"])   # a colour: فُعْلَة (the commentary, p. 185)
        return o(["فُعُول"], "msLazimA", ["voice", "illness", "flight", "craft"])


# ---------------------------------------------------------------- R3
@dataclass(frozen=True)
class Built:
    """A form a rule built, with its place in the book."""

    out: str
    cite: Cite


class MafalaBuilder:
    """R3 — مَفْعَلَة of abundance from a three-letter noun (lam:L1186 «كمثل مسبعة», p. 216: مَسْبَعَةٌ، مَأْسَدَةٌ); none from more
    letters (lam:L1194, p. 217).  A root with a weak letter is left to the books (``None``).  The hamza takes its seat as the
    page's ``sjSeatHamza`` gives it (the shared spelling rules, :func:`qissa_core.orthography.seat`)."""

    #: A doubled root takes the idghām the books write — مَحَبَّة، مَذَمَّة، مَضَنَّة (Lāmiyya lam:L1129 «… مذمة منسك مضنة البخلا», p. 204);
    #: the page builds it so since v371-E3 (``Lamiyya371.mafala``).  ``page_compat=True`` gives the page's form before that fix, مَحْبَبَة
    #: (research/tasrif-hoca-v371.md row 3).
    def __init__(self, page_compat: bool = False) -> None:
        self.page_compat = page_compat

    def build(self, root: RootLike) -> Optional[Built]:
        r = letters3(root)
        if r is None or any(_weak(c) for c in r):
            return None
        f, a, l = r
        w = "مَ" + f + "ْ" + a + "َ" + l + "َةٌ"
        if not self.page_compat and a == l:
            w = "مَ" + f + "َ" + a + "َّ" + "ةٌ"
        if "ء" in w:
            w = seat(w)
        return Built(nfc(w), CITES["mafala"])


# ---------------------------------------------------------------- R4
_LETTER = re.compile("[ء-يٱ]")
_MARK = re.compile("[ً-ٰٕ]")
_VOWELS_SUKUN = re.compile("[ً-ُِْ]")   # the page's /[ًٌٍَُِْ]/: tanwīn, the short vowels, sukūn (not the shadda)
_SUFFIX = re.compile(r"ْ(نَ|تُ|تَ|تِ|نَا|تُمْ|تُمَا|تُنَّ)\Z")
_ANY_MARK = re.compile("[ً-ٰ]")
_END_WEAK = re.compile(r"َ(ّ?)(ي|و)\Z")
_END_WEAK5 = re.compile(r"َ(ّ?)(ي|و)([ً-ٰ]*)(نَ|انِ|ونَ)\Z")


@dataclass
class _Slot:
    l: str
    m: str = ""


def _marks(text: str) -> List[_Slot]:
    """The page's ``sjMarks``: letters with the marks each carries (NFC)."""
    out: List[_Slot] = []
    for ch in nfc(text or ""):
        if _LETTER.match(ch):
            out.append(_Slot(ch))
        elif _MARK.match(ch) and out:
            out[-1].m += ch
    return out


def _set_vowel(m: str, v: str) -> str:
    """The page's ``sjSetVowel``: the letter's vowel (and sukūn, tanwīn) replaced, its shadda kept."""
    return _VOWELS_SUKUN.sub("", m or "") + v


class PassiveVowelRule:
    """The passive built by the rule every Emsile student recites (the page's ``sjMajhul0``, wave 163):

    الماضي «ضُمَّ أَوَّلُهُ وَكُسِرَ مَا قَبْلَ آخِرِهِ، وَيُضَمُّ الثَّانِي مَعَ التَّاءِ الزَّائِدَةِ وَالثَّالِثُ مَعَ هَمْزَةِ الْوَصْلِ» — نُصِرَ، تُعُلِّمَ، اُسْتُخْرِجَ;
    المضارع «ضُمَّ أَوَّلُهُ وَفُتِحَ مَا قَبْلَ آخِرِهِ» — يُنْصَرُ.  The person suffixes are stepped over; a madd alif carries no vowel of its own,
    so the vowel goes on the letter before it (which is why the hollow past needs R4).  The naqis passive ends on an alif maqṣūra.

    ``page_compat`` (default True) reproduces the page's ``sjMajhul``, which feeds its recognition indexes and is left as it is.  Two of its
    outputs are not the books' (research/tasrif-hoca-v371.md); ``page_compat=False`` writes the books' form — the page's
    ``sjMajhulBook371`` (v371-E3), which what the page DRAWS passes through (``Lamiyya371.majhul``, ``MaqsudEngine.recite``):
    * the passive muḍāriʿ of the hollow (and of IV / X hollow): يَبِيعُ → page يُبِيَعُ, book يُبَاعُ — the ʿayn's long vowel after naql becomes the
      alif of the fatḥa (Maqṣūd L865 «مضارع مجهول؛ يُقَالُ يُقَالَانِ …»; ʿIzzī L134 «وَيُقَالُ لَهُ الْأَصَمُّ»);
    * the passive māḍī of the nāqiṣ: رَمَى → page رُمِى, book رُمِيَ (Maqṣūd L902 «ماضى مجهول؛ غُزِيَ غُزِيَا …»).
    """

    def __init__(self, page_compat: bool = True) -> None:
        self.page_compat = page_compat

    def build(self, cell: str, past: bool) -> Optional[str]:
        v = self._build(cell, past)
        if self.page_compat or not isinstance(v, str):
            return v
        return self.book_form(v, past)

    @staticmethod
    def book_form(v: str, past: bool) -> str:
        """The books' spelling of what the vowel rule built (see the class doc)."""
        if past:   # only the nāqiṣ «he»: a final alif maqṣūra, or the alif of a three-letter cell (دُعِا) — a dual's alif (أُكْرَمِا) is no lām
            if re.search(r"\u0650\u0649\Z", v) or (re.search(r"\u0650\u0627\Z", v) and len(re.sub("[^\u0621-\u064a]", "", v)) == 3):
                return nfc(re.sub(r"\u0650[\u0649\u0627]\Z", "\u0650\u064a\u064e", v))   # رُمِى، دُعِا → رُمِيَ، دُعِيَ
            return nfc(v)
        # يُبِيَعُ → يُبَاعُ, and the five verbs: يُقِيَمَانِ → يُقَامَانِ، يُقِيَمُونَ → يُقَامُونَ (v371-E3)
        return nfc(re.sub(r"[\u064f\u0650][\u0648\u064a]\u064e(?=[\u0621-\u064a][\u064b-\u0652]*(?:[\u0627\u0648\u064a][\u064b-\u0652]*\u0646[\u064b-\u0652]*)?\Z)", "\u064e\u0627", v))

    def _build(self, cell: str, past: bool) -> Optional[str]:
        M = _marks(cell)
        if len(M) < 3:
            return None
        F, D, K = "َ", "ُ", "ِ"
        if past and len(M) >= 4:
            if M[0].l == "ت" and F in M[0].m and F in M[1].m and "ّ" not in M[1].m and ("ّ" in M[2].m or M[2].l == "ا"):
                M[1].m = _set_vowel(M[1].m, D)
                if M[2].l == "ا":
                    M[2].l = "و"
            elif M[0].l == "ا" and "ْ" in M[1].m and F in M[2].m and len(M) >= 5:
                M[2].m = _set_vowel(M[2].m, D)
        M[0].m = _set_vowel(M[0].m, D)
        k = len(M) - 2
        if len(M) >= 5 and M[-2].l in "واي" and M[-1].l == "ن":   # the five verbs' endings are no part of the stem
            k = len(M) - 4
        if len(M) >= 5 and M[-2].l == "و" and M[-1].l == "ا":     # the group-waw with its silent alif
            k = len(M) - 4
        suf = _SUFFIX.search(nfc(cell or ""))
        if suf and past:                                           # نُشِرْنَ، كُتِبْتُ: the vowel before the lām's sukūn
            k = len(M) - len(_ANY_MARK.sub("", suf.group(1))) - 2
        if M[k].l == "ا" and k > 0:                                # the alif carries no vowel of its own
            k -= 1
        M[k].m = _set_vowel(M[k].m, K if past else F)
        s = nfc("".join(x.l + x.m for x in M))
        s = _END_WEAK.sub(lambda m: "َ" + m.group(1) + "ى", s, count=1)

        def five(m: "re.Match[str]") -> str:
            t = m.group(4)
            return "َ" + m.group(1) + ("وْنَ" if t == "ونَ"
                                           else "يَانِ" if t == "انِ" else "يْنَ")
        return _END_WEAK5.sub(five, s, count=1)


class HollowPassive:
    """R4 — the past passive of the hollow verb and of فَاعَلَ (lam:L790 «وما لِفَا نحو باع اجعل لثالث نحو اختار وانقاد كاختير
    الذي فضلا», p. 158; the commentary on lam:L776, p. 157).  The vowel rule leaves a kasra or a ḍamma before a madd alif
    (بِاعَ، اُخْتِارَ، قُاتِلَ — never written); the book's form is built instead: the kasra brings its yāʾ (بِيعَ، قِيلَ، اُخْتِيرَ، اُنْقِيدَ),
    the ḍamma its wāw (قُوتِلَ).  Only those two impossible pairs are rewritten; any other cell is the vowel rule's own output.

    The page keeps this beside its recognition (sjMajhul feeds the recognition indexes and is untouched); so does this twin.  Before R4
    the vowel rule's output is put in the books' spelling (``PassiveVowelRule(page_compat=False)``, v371-E3): the nāqiṣ past رُمِيَ, and in
    the present the hollow's يُبَاعُ.
    """

    _NEEDS = re.compile("[ُِ]ا")
    _KASRA_ALIF = re.compile("ِا(?![ًٌٍَُِّْ])")
    _DAMMA_ALIF = re.compile("ُا(?![ًٌٍَُِّْ])")
    #: the anchors (the ledger names them; the page's CITE table does not): the hollow verb and اِخْتَارَ / اِنْقَادَ, and فَاعَلَ
    CITE_HOLLOW = Cite("lam:L790", 158)
    CITE_FAAL = Cite("lam:L776", 157)

    def __init__(self, vowel_rule: Optional[PassiveVowelRule] = None) -> None:
        # (v371-E3) the page's builder (Lamiyya371.majhul) reads the vowel rule in the books' spelling: يُبَاعُ، رُمِيَ
        self.vowel_rule = vowel_rule or PassiveVowelRule(page_compat=False)

    def build(self, cell: str, past: bool = True) -> Optional[str]:
        v = self.vowel_rule.build(cell, past)
        if not past or not isinstance(v, str) or not self._NEEDS.search(v):
            return v
        v = self._KASRA_ALIF.sub("ِي", v)
        v = self._DAMMA_ALIF.sub("ُو", v)
        return nfc(v)


# ---------------------------------------------------------------- the shelf against R1
@dataclass
class ShelfAgreement:
    """The shelf's Form I verbs against R1 (the page's ``Lamiyya371.shelf().r1``): how many, how many agree, the others."""

    n: int = 0
    agree: int = 0
    contra: List[Dict[str, object]] = field(default_factory=list)


def maz_of(bab: int) -> Mazi:
    """The bāb number → the māḍī's ʿayn vowel (the page's ``maziOf``)."""
    return "i" if bab in (4, 6) else "u" if bab == 5 else "a"


class Lamiyya:
    """The four rules behind one object, and the shelf read against R1.  Nothing global: the shelf index is handed in."""

    def __init__(self, index: Optional[ShelfIndex] = None) -> None:
        self.qiyas = MudariQiyas()
        self.masdar = MasdarQiyas()
        self.mafala = MafalaBuilder()
        self.majhul = HollowPassive()
        self.index = index

    def shelf_r1(self) -> ShelfAgreement:
        """Every Form I verb the shelf recites (one per root and bāb), its transitivity read from a recited ism mafʿūl."""
        if self.index is None:
            raise ValueError("Lamiyya.shelf_r1 needs a ShelfIndex")
        out, seen = ShelfAgreement(), set()
        for v in self.index:
            if v.jamid:
                continue
            r = letters3(v.root)
            if r is None:
                continue
            at = attested(v.morph)
            if not at or at.form != "I" or not at.bab:
                continue
            key = "".join(r) + "|" + str(at.bab)
            if key in seen:
                continue
            seen.add(key)
            lazim = not v.transitive
            q = self.qiyas.answer(r, maz_of(at.bab), lazim)
            out.n += 1
            if q is not None and q.admits(at.bab):
                out.agree += 1
            else:
                out.contra.append({"root": " ".join(r), "bab": at.bab, "mazi": v.first("mazi"), "mudari": v.first("mudari"),
                                   "want": list(q.babs) if q else [], "rule": q.rule if q else None, "lazim": lazim})
        return out


__all__ = ["Built", "CITES", "Cite", "HollowPassive", "Lamiyya", "MafalaBuilder", "MasdarAnswer", "MasdarQiyas",
           "MudariQiyas", "PassiveVowelRule", "QiyasAnswer", "ShelfAgreement", "THROAT", "letters3", "maz_of"]
