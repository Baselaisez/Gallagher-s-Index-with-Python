"""A written word on its way to a paradigm: the spellings it may be looked for under, and when two spellings are one word (v380-OOP).

A verb never stands on the page as the paradigm stores it. It wears a joiner (وَ، فَ), a lām, the sīn of the future, a pronoun; a governor has
taken its nūn; a meeting of two sākins has moved its last letter; the writer has turned its alif maqṣūra into an alif before the pronoun.
The page (``formCandidates`` of prototype/reader.html) answers with a LIST of spellings, built step by step from the vowelled surface, and
asks the paradigm for any of them. Here each step is one :class:`Respelling`: its name, the rule in the books' words, where the book says
it, and what it adds to the list. The order of :data:`RESPELLINGS` is the page's: a later step works on what the earlier ones added.

The spellings are for MATCHING only; nothing here is shown or stored.

:func:`sarf_agrees` (the page's ``sjSarfAgree``) is the second half: two spellings with the same letters are one word when every vowel before
the last letter agrees — those belong to ṣarf — while the last letter's vowel may move, because it belongs to iʿrāb («وَيَدْخُلُ النَّاصِبُ عَلَيْهِ
فَيُبْدِلُ مِنَ الضَّمَّةِ فَتْحَةً», ʿIzzī L83). :func:`built_end_clashes` (wave 168) takes that freedom back from the māḍī, which is built on its fatḥa
(Qaṭr al-nadā L73 «وَبِنَاؤُهُ عَلَى الْفَتْحِ كَضَرَبَ»).

Citations: ``izzi`` = Taṣrīf al-ʿIzzī, ``marah`` = Marāḥ al-arwāḥ, ``maqsud`` = al-Maqṣūd, ``qatr`` = Sharḥ Qaṭr al-nadā, ``ibn-aqil`` = Sharḥ Ibn
ʿAqīl, ``ajurr`` = al-Ājurrūmiyya, ``radi`` = al-Raḍī on the Shāfiya, each with the line of its file in research/sources. «print» marks a habit of
spelling the page met in the texts, for which no line of these books was looked up.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from functools import cached_property
from typing import Callable, Dict, FrozenSet, Iterator, List, Sequence, Tuple

from ..nahw.text import nfc, strip_ar

FATHA, DAMMA, KASRA, SHADDA, SUKUN = "\u064e", "\u064f", "\u0650", "\u0651", "\u0652"
MARK = "[\u064b-\u0670]"          # the page's [ً-ٰ]
NOT_MARK = "[^\u064b-\u0670]"
LETTER = "[\u0621-\u064a]"        # the page's [ء-ي]
_NOT_LETTER = re.compile("[^\u0621-\u064a]")
_PUNCT = re.compile("[«»،:.!؟]")


def rx(pattern: str) -> "re.Pattern[str]":
    """A pattern of the page: ``$`` is the very end of the text, as in JavaScript (Python's also stands before a last line feed)."""
    return re.compile(pattern.replace("$", r"\Z"))


def letters_of(s: str) -> str:
    """The letters alone (``stripAr(s).replace(/[^ء-ي]/g, "")``)."""
    return _NOT_LETTER.sub("", strip_ar(s))


def _count(s: str) -> int:
    return len(_NOT_LETTER.sub("", s))


# ---------------------------------------------------------------------------------------------------------------- the respellings
Spellings = Sequence[str]


@dataclass(frozen=True)
class Respelling:
    """One reason why the page writes a verb otherwise than its paradigm does, and the spellings that undo it.

    ``make`` receives the spellings gathered so far (the first is the surface itself) and yields those it adds.
    """

    name: str
    rule: str
    cite: str
    make: Callable[[Spellings], Iterator[str]]


_JOINER_VOWELLED = rx("^[وف]" + MARK + "*[\u064c\u064d\u064f\u0650\u0651\u0652]")   # (wave 28c) a joiner wears its fatḥa; another mark proves the letter radical
_FIVE_NOUNS_WAW = rx("(?:^|^[وفبل]" + MARK + "*)(?:أَبُو|أَخُو|حَمُو|فُو|ذُو)$")


def _madda(out: Spellings) -> Iterator[str]:
    s = out[0]
    if s.startswith("آ"):
        yield "أَأْ" + s[1:]
    if "آ" in s:
        yield s.replace("آ", "أَا")


_HAMZA_WAW = rx("ؤُوا$")


def _hamza_seat(out: Spellings) -> Iterator[str]:
    if _HAMZA_WAW.search(out[0]):
        yield _HAMZA_WAW.sub("ءُوا", out[0])


def _hamza_seat_all(out: Spellings) -> Iterator[str]:
    for c in out:
        if _HAMZA_WAW.search(c):
            yield _HAMZA_WAW.sub("ءُوا", c)


_SWALLOWED_TA = rx("^([يتنأ]" + MARK + "*)([تطثدذزسشصضظ])(" + MARK + "*\u0651" + MARK + "*)")


def _swallowed_ta(out: Spellings) -> Iterator[str]:
    m = _SWALLOWED_TA.match(out[0])
    if m:
        yield m[1] + "تَ" + m[2] + m[3].replace(SHADDA, "", 1) + out[0][m.end():]


_WA = rx("وا$")


def _group_nun(out: Spellings) -> Iterator[str]:
    for c in out:
        if _WA.search(c):
            yield _WA.sub("ونَ", c)


_YA_FEM, _TA_PERSON = rx("[^ا]ِي$"), rx("^[وف]?" + MARK + "*ت")


def _feminine_nun(out: Spellings) -> Iterator[str]:
    for c in out:
        if _YA_FEM.search(c) and _TA_PERSON.search(c) and len(letters_of(c)) >= 4:
            yield c + "نَ"


_NAQIS_WA, _WIQAYA = rx("و[\u064f\u0652]ا$"), rx("وْنِ?$")


def _naqis_group(out: Spellings) -> Iterator[str]:
    for c in out:
        if _NAQIS_WA.search(c):
            yield _NAQIS_WA.sub("وْنَ", c)
        if _WIQAYA.search(c):
            yield _WIQAYA.sub("وْا", c)


_PERSON_PREFIX, _BARE_ALIF = rx("^[وف]?" + MARK + "*[يت]" + MARK + "*" + NOT_MARK), rx(NOT_MARK + "َ" + MARK + "*ا$")


def _dual_nun(out: Spellings) -> Iterator[str]:
    for c in out:
        if _PERSON_PREFIX.search(c) and _BARE_ALIF.search(c) and len(letters_of(c)) >= 4:
            yield c + "نِ"


#: the light command of سَأَلَ, whole and typed bare, and the regular spelling the paradigm stores
LIGHT_COMMAND: Dict[str, str] = {
    "سَلْ": "اِسْأَلْ", "سَلَا": "اِسْأَلَا", "سَلُوا": "اِسْأَلُوا", "سَلِي": "اِسْأَلِي", "سَلْنَ": "اِسْأَلْنَ", "سَل": "اِسْأَلْ", "سل": "اِسْأَلْ",
}
_JOINER = rx("^[وف][\u064b-\u0652]*")


def _light_command(out: Spellings) -> Iterator[str]:
    for c in out:
        full = LIGHT_COMMAND.get(_JOINER.sub("", c))
        if full:
            yield full


_LAM_JOINED, _LAM_BARE = rx("^[وف]" + MARK + "*ل\u0652"), rx("^ل\u0652(?=[يتنأ])")


def _lam_of_command(out: Spellings) -> Iterator[str]:
    s = out[0]
    if _LAM_JOINED.search(s):
        yield _LAM_JOINED.sub("", s)
    elif _LAM_BARE.search(s):
        yield s[2:]


def _rhyme_alif(out: Spellings) -> Iterator[str]:
    if out[0].endswith("كَا"):
        yield out[0][:-1]


_WASL_SILENT = rx("^ا(?!" + MARK + ")" + LETTER + MARK + "*\u0652")


def _command_behind_joiner(out: Spellings) -> Iterator[str]:
    for c in out:
        c0 = _JOINER.sub("", c)
        if c0.startswith("أْ"):
            for head in ("اِئْ", "اُؤْ", "اُو", "اِي"):
                yield head + c0[2:]
            if c0.startswith("أْمُر"):
                yield c0[2:]
        if _WASL_SILENT.search(c0) and len(c0) >= 4:
            yield "اِ" + c0[1:]
            yield "اُ" + c0[1:]


_PROCLITIC = rx("^(وَ|فَ|سَ|لَ|لِ|بِ)")


def _proclitics(out: Spellings) -> Iterator[str]:
    p = out[0]
    for _ in range(2):
        if not _PROCLITIC.search(p) or _JOINER_VOWELLED.search(nfc(p)):
            return
        head, p = p[0], p[2:]
        if head not in "وف" and _count(p) < 3:      # بِيلٍ، يلٍ: no verb hides behind them
            return
        yield p
        if head == "س":                             # the sīn, if a prefix, sits on the verb itself
            return


_LAST_NUN = rx("ن(" + MARK + "*)$")


def _heavy_nun(out: Spellings) -> Iterator[str]:
    for c in out:
        m = _LAST_NUN.search(c)
        if not m or SHADDA not in m[1]:
            continue
        base = c[:m.start()]
        if _count(base) < 3:
            continue
        if base.endswith(DAMMA):
            yield base + "ونَ"
        elif base.endswith(KASRA):
            yield base + "ينَ"
        elif base.endswith(FATHA):
            yield base


_ENCLITIC = rx("(هُمَا|كُمَا|هُمْ|هُمُ|هُمِ|هِمْ|هِمُ|هِمِ|هُنَّ|هِنَّ|كُمْ|كُمُ|كُمِ|كُنَّ|هَا|نَا|نِيَ|نِي|هُ|هِ|كَ|كِ|يَ)$")
_WAW_END = rx("وْ?$")


def _pronoun_off(out: Spellings) -> Iterator[str]:
    for c in out:
        host = _ENCLITIC.sub("", c, count=1)
        if not host or host == c:
            continue
        yield host
        if _WAW_END.search(host):
            yield host + "ا"
        if host.endswith("تُمُو"):
            yield host[:-2] + SUKUN
        if host.endswith("ُو") and not _FIVE_NOUNS_WAW.search(host):
            yield host + "نَ"
        if host.endswith("ا"):
            yield host[:-1] + "ى"


_TA_KASRA, _TA_DOUBLED = rx(NOT_MARK + "ت" + MARK + "*ِ$"), rx("\u0651" + MARK + "*$")


def _sakin_before_sakin(out: Spellings) -> Iterator[str]:
    for c in out:
        if c.endswith("وُا"):
            yield c[:-3] + "وْا"
        if _TA_KASRA.search(c) and not _TA_DOUBLED.search(c):
            yield c[:-1] + SUKUN


_FIVE_NOUNS_WA = rx("^[وف]?" + MARK + "*(أ|ا)" + MARK + "*(ب|خ)" + MARK + "*وا$|^[وف]?" + MARK + "*(ح" + MARK + "*م|ف|ذ)" + MARK + "*وا$")


def _group_nun_peeled(out: Spellings) -> Iterator[str]:
    have = set(out)
    for c in out:
        if _WA.search(c) and _count(c) >= 4 and not _FIVE_NOUNS_WA.search(c):
            v = _WA.sub("ونَ", c)
            if v not in have:
                have.add(v)
                yield v


_BARE_GROUP_WAW = rx("ُ" + MARK + "*و$")


def _group_alif_back(out: Spellings) -> Iterator[str]:
    for c in out:
        if _BARE_GROUP_WAW.search(c) and _count(c) >= 3 and not _FIVE_NOUNS_WAW.search(c):
            yield c + "ا"


RESPELLINGS: Tuple[Respelling, ...] = (
    Respelling("madda", "وَإِذَا اجْتَمَعَتْ هَمْزَتَانِ وَكَانَتِ الْأُولَى مَفْتُوحَةً وَالثَّانِيَةُ سَاكِنَةً تُقْلَبُ الثَّانِيَةُ أَلِفًا: آخُذُ is أَأْخُذُ, and رَآهُ is رَأَى whose alif met the hamza", "marah:L616 · izzi:L290", _madda),
    Respelling("hamza-seat", "جَاؤُوا is what the print writes, جَاءُوا what the paradigm stores: one word, two seats", "print", _hamza_seat),
    Respelling("swallowed-ta", "وَيُدْغَمُ تَاءُ تَفَعُّلٍ وَتَفَاعُلٍ فِيمَا بَعْدَهَا (the book: اِطَّهَّرَ from تَطَهَّرَ); so يَطَّيَّرُ is يَتَطَيَّرُ", "marah:L587", _swallowed_ta),
    Respelling("group-nun", "وَيُسْقِطُ الْجَازِمُ وَالنَّاصِبُ النُّونَاتِ: يَكْتُبُوا reaches يَكْتُبُونَ", "izzi:L83, L232 · ajurr:L24", _group_nun),
    Respelling("feminine-nun", "the same nūn of «you» (f.): لَا تَعْبُدِي reaches تَعْبُدِينَ", "izzi:L83, L232", _feminine_nun),
    Respelling("naqis-group", "the nāqiṣ keeps a fatḥa before the group's wāw: تَخْشَوْا، تَخْشَوُا reach تَخْشَوْنَ, and وَاخْشَوْنِ, its yāʾ elided, the command اخْشَوْا", "izzi:L232", _naqis_group),
    Respelling("dual-nun", "the nūn of the dual: تُتْعِبَا reaches تُتْعِبَانِ", "izzi:L83 · ajurr:L24", _dual_nun),
    Respelling("light-command", "وَيَجُوزُ بِالتَّخْفِيفِ سَالَ يَسَالُ سَلْ: the command of سَأَلَ without its hamza", "izzi:L301 · maqsud:L775–L779", _light_command),
    Respelling("lam-of-command", "وَأُسْكِنَتْ إِذَا اتَّصَلَتْ بِالْوَاوِ وَالْفَاءِ وَ «ثُمَّ» مِثْلُ «وَلْيَضْرِبْ» وَ «فَلْيَضْرِبْ» وَ «ثُمَّ لْيَضْرِبْ»", "marah:L314", _lam_of_command),
    Respelling("rhyme-alif", "«وحروفُ الإطلاق: أي الألف والواو والياء … تلحق في الشعر لقصد الإطلاق»: the rhyme prolongs the vowel of the pronoun — أَتَاكَا is أَتَاكَ", "radi:L4696", _rhyme_alif),
    Respelling("command-behind-joiner", "فَإِنْ كَانَتِ الْأُولَى هَمْزَةَ وَصْلٍ تَعُودُ الثَّانِيَةُ هَمْزَةً عِنْدَ الْوَصْلِ: وَأْمُلْ is اُومُلْ; وَأْمُرْ is مُرْ on its origin; and the alif of waṣl, silent behind the "
               "joiner, wears no mark (وَارْفِقْ)", "izzi:L291, L294", _command_behind_joiner),
    Respelling("proclitics", "the joiner is a word of its own, and so are what is put before the muḍāriʿ: «فَإِذَا أَدْخَلْتَ عَلَيْهِ السِّينَ … وَإِذَا أَدْخَلْتَ عَلَيْهِ اللَّامَ»", "izzi:L65, L66", _proclitics),
    Respelling("heavy-nun", "فَحُذِفَتِ النُّونُ الْأُولَى لِتَوَالِي الْأَمْثَالِ … فَحُذِفَتِ الْوَاوُ لِالْتِقَاءِ السَّاكِنَيْنِ: the vowel left before the nūn of emphasis names what fell (تَضْرِبُنَّ the group's wāw, "
               "تَضْرِبِنَّ the yāʾ)", "ibn-aqil:L367", _heavy_nun),
    Respelling("pronoun-off", "the attached pronoun is a word of its own; before it the group's wāw loses its written alif (written, as some say, «ليفصلوا بين ضمير المفعول نحو (ضربوهم) وبين ضمير التأكيد نحو (ضربواهم)»), the plural's mīm takes back its wāw (ضَرَبْتُمُوهُ، لِأَنَّ "
               "الْوَاوَ قَدْ خَرَجَ مِنَ الطَّرَفِ بِسَبَبِ الضَّمِيرِ), and the alif maqṣūra is written as an alif (رَوَاهُ)", "radi:L4494 · marah:L140", _pronoun_off),
    Respelling("sakin-before-sakin", "اَلسَّاكِنُ اِذَا حُرِّكَ حُرِّكَ بِالْكَسْرِ: قَالَتِ الْمَرْأَةُ is قَالَتْ; the group's wāw takes a ḍamma instead", "maqsud:L748", _sakin_before_sakin),
    Respelling("group-nun-peeled", "the fallen nūn again, for the verb that stood behind a joiner or a lām (فَلْيَضْحَكُوا) — never the wāw of the five nouns", "izzi:L232", _group_nun_peeled),
    Respelling("group-alif-back", "the alif of the group's wāw, for a word whose pronoun was already taken off (خُذُو)", "marah:L105", _group_alif_back),
    Respelling("hamza-seat-again", "the seat of جَاؤُوا, on every spelling the steps above added", "print", _hamza_seat_all),
)


# ---------------------------------------------------------------------------------------------------------------- one word, two spellings
@dataclass(frozen=True)
class Slot:
    """A letter and the marks that sit on it."""

    letter: str
    marks: str


_SLOT_LETTER, _SLOT_MARK = re.compile("[\u0621-\u064a\u0671]"), re.compile("[\u064b-\u0670\u0655]")
_TANWIN = str.maketrans({"\u064b": FATHA, "\u064c": DAMMA, "\u064d": KASRA})
_slots_memo: Dict[str, Tuple[Slot, ...]] = {}


def slots(text: str) -> Tuple[Slot, ...]:
    """The word letter by letter (the page's ``sjMarks``)."""
    got = _slots_memo.get(text)
    if got is None:
        out: List[List[str]] = []
        for ch in nfc(text or ""):
            if _SLOT_LETTER.match(ch):
                out.append([ch, ""])
            elif out and _SLOT_MARK.match(ch):
                out[-1][1] += ch
        got = tuple(Slot(a, b) for a, b in out)
        if len(_slots_memo) > 200000:
            _slots_memo.clear()
        _slots_memo[text] = got
    return got


def sarf_agrees(surface: str, cell: str) -> bool:
    """Do the vowels that belong to ṣarf agree (the page's ``sjSarfAgree``)?  A mark that is not written is no evidence, other letters are not
    this test's question; the last letter's vowel is iʿrāb and may move, its shadda is not and may not — nor may a madd letter be doubled
    (نَقِيُّ «pure» is not نَقِي «we guard»)."""
    a, b = slots(surface), slots(cell)
    if len(a) != len(b):
        return True
    for x, y in zip(a[:-1], b[:-1]):
        if x.letter != y.letter:
            return True
        if x.marks and y.marks and x.marks.translate(_TANWIN) != y.marks.translate(_TANWIN):
            return False
    if a:
        x, y = a[-1], b[-1]
        if x.marks and y.marks and (SHADDA in x.marks) != (SHADDA in y.marks):
            return False
        if SHADDA in x.marks and not y.marks and y.letter in "اويى":
            return False
    return True


_BUILT_ON_FATHA = rx("\u064e\u0651?$")


def built_end_clashes(surface: str, cell: str) -> bool:
    """(wave 168) The māḍī is built: where its cell ends on a fatḥa, a ḍamma or kasra WRITTEN there is another word's case (طَلَبُ الْعِلْمِ)."""
    if not _BUILT_ON_FATHA.search(cell):
        return False
    a = slots(surface)
    return bool(a) and FATHA not in a[-1].marks and re.search("[\u064c\u064d\u064f\u0650]", a[-1].marks) is not None


# ---------------------------------------------------------------------------------------------------------------- the word
_JOINER_BEFORE_WORD = rx("^[وف]" + MARK + "*(?=" + NOT_MARK + ")")


class WrittenWord:
    """A written word, its candidate spellings (``formCandidates``) and what the matcher asks of them."""

    def __init__(self, surface: str) -> None:
        self.surface = surface or ""

    @cached_property
    def spellings(self) -> Tuple[str, ...]:
        out: List[str] = [nfc(_PUNCT.sub("", self.surface))]
        for step in RESPELLINGS:
            out += list(step.make(tuple(out)))
        return tuple(dict.fromkeys(out))

    def why(self, spelling: str) -> List[Respelling]:
        """Which steps offered this spelling (for the reader of an answer; the engine itself does not ask)."""
        out, by = [nfc(_PUNCT.sub("", self.surface))], []
        for step in RESPELLINGS:
            new = list(step.make(tuple(out)))
            if spelling in new:
                by.append(step)
            out += new
        return by

    @cached_property
    def spelling_set(self) -> FrozenSet[str]:
        return frozenset(self.spellings)

    @cached_property
    def by_letters(self) -> Dict[str, List[str]]:
        """The spellings under their unmarked text: what a loose match compares."""
        out: Dict[str, List[str]] = {}
        for c in self.spellings:
            out.setdefault(strip_ar(c), []).append(c)
        return out

    @cached_property
    def whole(self) -> str:
        return nfc(self.spellings[0])

    @cached_property
    def behind_joiner(self) -> str:
        """The word with a joining wāw or fāʾ taken off (the same word where it has none)."""
        return _JOINER_BEFORE_WORD.sub("", self.whole)


__all__ = ["LIGHT_COMMAND", "RESPELLINGS", "Respelling", "Slot", "WrittenWord", "built_end_clashes", "letters_of", "sarf_agrees", "slots"]
