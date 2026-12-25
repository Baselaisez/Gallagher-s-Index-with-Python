"""A stored paradigm, and which of its cells a written word is — the page's ``findFormInParadigm`` and ``paradigmBares136`` (v380-OOP).

A paradigm of the shelf recites the three tables every student recites (the māḍī and the muḍāriʿ in fourteen persons, the amr in six) and
five single cells: the manṣūb, the two majzūm (يَزُرْ, تَزُرْ) and the two passives, each of the «he» alone. ``Paradigm.find(word)`` answers
with the :class:`Cell` a written word is, and it asks in this order, each road a method of its own:

1. ``_whole``        the written word IS a cell, letter and vowel (behind its joiner at most) — سَأَلْنَا is «we asked», not سَأَلَ with a pronoun;
2. ``_we_passive``   أُخْرِجْنَا, the stored passive with the doers' نَا, before a loose reading could make it «I …»;
3. ``_stored``       a candidate spelling is a cell: first every table EXACTLY, then, where asked, by letters with the vowels that ṣarf owns
   agreeing (:func:`~.written_word.sarf_agrees`) — and beside each single cell the persons the paradigm leaves to the rule (:class:`_Beside`);
4. ``_passive_built`` the passive of an active cell, «ضُمَّ أَوَّلُهُ وَكُسِرَ / فُتِحَ مَا قَبْلَ آخِرِهِ» (:class:`~.lamiyya.PassiveVowelRule`), exact only;
5. ``_passive_governed`` the same under a nāṣib or a jāzim (أَنْ تُشَبَّهَ);
6. ``_ya_twin``      last, a نـ / أـ / تـ word tried as the «he» of the three governed cells: the hollow shortens (نُجِدْ), and only يُجِدْ is stored.

A cell's ``tense`` keeps the page's names (mazi, mudari, amr, mansub, majzum, majzum2, majhulMazi, majhulMudari); :attr:`Cell.voice`,
:attr:`Cell.mood` and :attr:`Cell.person_index` say what they mean.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from functools import cached_property
from typing import Any, Callable, Dict, Iterator, List, Mapping, Optional, Sequence, Tuple

from ..nahw.text import nfc, strip_ar
from .lamiyya import PassiveVowelRule
from .written_word import DAMMA, FATHA, KASRA, MARK, SHADDA, SUKUN, WrittenWord, built_end_clashes, rx, sarf_agrees

TABLES = ("amr", "mazi", "mudari")
SINGLES = ("mansub", "majzum", "majzum2", "majhulMazi", "majhulMudari")
#: the fourteen persons in the order every table is recited in
PERSONS = ("he", "they two (m)", "they (m)", "she", "they two (f)", "they (f)", "you", "you two", "you (pl)", "you (f)", "you two (f)", "you (pl, f)", "I", "we")


@dataclass(frozen=True)
class Cell:
    """One cell of a paradigm, as the page hands it out.

    ``form`` is the CELL's spelling, never the written word's. ``person`` is set where the cell was built beside a stored «he»; ``also`` names
    the other cells of the same table with the same spelling (تَأْتِي is «she» and «you»: «وَسُوِّيَ بَيْنَ الْمُخَاطَبِ وَالْغَائِبَةِ», Marāḥ L287).
    """

    tense: str
    i: int
    form: str
    person: Optional[int] = None
    also: Tuple[int, ...] = ()
    derived: bool = False               # built by a rule, not stored
    amr_twin: bool = False              # وَدَّ: the command is spelt like the past, and the past stands
    waqf: bool = False                  # a verse pause quieted the last vowel
    twin: bool = False                  # reached as the «he» of a نـ / أـ / تـ word
    itlaq: bool = False                 # the rhyme's alif is no letter of the word
    itlaq_alt: Optional[str] = None     # … or it may be none
    gov: Optional[str] = None           # nasb | jazm: the governor's mark on a built passive

    @property
    def voice(self) -> str:
        return "passive" if self.tense.startswith("majhul") else "active"

    @property
    def mood(self) -> str:
        return {"mazi": "past", "majhulMazi": "past", "amr": "command", "mansub": "subjunctive", "majzum": "jussive", "majzum2": "jussive"}.get(
            self.tense, {"nasb": "subjunctive", "jazm": "jussive"}.get(self.gov or "", "indicative"))

    @property
    def person_index(self) -> int:
        """The place in :data:`PERSONS`: a command's six are the six of «you»; the second majzūm (تَزُرْ) is «you»."""
        if self.person is not None:
            return self.person
        return self.i + 6 if self.tense == "amr" else 6 if self.tense == "majzum2" else self.i

    @property
    def dual(self) -> bool:
        """(wave 157) a cell of two doers: the marked reading of its letters."""
        return self.i in (1, 4) if self.tense == "amr" else self.i in (1, 4, 7, 10) if self.tense in ("mazi", "mudari", "mansub", "majzum") else False

    def as_page(self) -> Dict[str, Any]:
        o: Dict[str, Any] = {"tense": self.tense, "i": self.i, "form": self.form}
        if self.person is not None:
            o["person"] = self.person
        if self.also:
            o["also"] = list(self.also)
        for key, value in (("derived", self.derived), ("amrTwin", self.amr_twin), ("waqf", self.waqf), ("twin", self.twin), ("itlaq", self.itlaq)):
            if value:
                o[key] = True
        if self.itlaq_alt is not None:
            o["itlaqAlt"] = self.itlaq_alt
        if self.gov is not None:
            o["gov"] = self.gov
        return o


Match = Callable[[str], bool]


class _Beside:
    """The persons built BESIDE a stored single cell, for the paradigm stores that cell of the «he» alone. Each yields (spelling to match, the
    cell it is, exact only?); the first that matches answers."""

    _FATHA_END, _FATHA_SHADDA_END, _KASRA_YA_END = rx("َ$"), rx("\u064e\u0651$"), rx("ِيَ$")

    @classmethod
    def of(cls, tense: str, f: str) -> Iterator[Tuple[str, Cell, bool]]:
        if tense == "majhulMudari":
            yield from cls.passive_present(tense, f)
        elif tense == "majhulMazi":
            yield from cls.passive_past(tense, f)
        elif tense in ("majzum", "majzum2"):
            yield from cls.jussive(tense, f)

    @staticmethod
    def _built(tense: str, person: int, form: str, **more: Any) -> Cell:
        return Cell(tense, 0, form, person=person, derived=True, **more)

    @classmethod
    def passive_present(cls, tense: str, f: str) -> Iterator[Tuple[str, Cell, bool]]:
        """يُوصَفُ → يُوصَفُونَ، تُوصَفُ، أُوصَفُ، نُوصَفُ (the persons of ʿIzzī L70 on the stored passive)."""
        if not f.endswith(DAMMA):
            return
        yield f + "ونَ", cls._built(tense, 2, f + "ونَ"), False
        if f.startswith("ي"):
            for prefix, person, also in (("ت", 3, (6,)), ("أ", 12, ()), ("ن", 13, ())):
                v = nfc(prefix + f[1:])
                yield v, cls._built(tense, person, v, also=also), False

    @classmethod
    def passive_past(cls, tense: str, f: str) -> Iterator[Tuple[str, Cell, bool]]:
        """كُذِّبَ → كُذِّبَتْ، كُذِّبُوا، بُلِّغْتَ، أُخْرِجْنَا، نُشِرْنَ."""
        if cls._FATHA_SHADDA_END.search(f):           # (wave 164) the doubled passive: her cell, the two and the group, on the written marks alone
            for v, person in ((f + "تْ", 3), (f + "ا", 1), (f[:-2] + DAMMA + SHADDA + "وا", 2)):
                yield nfc(v), cls._built(tense, person, nfc(v)), True
        if not cls._FATHA_END.search(f):
            return
        stem, quiet = f[:-1], f[:-1] + SUKUN
        if cls._KASRA_YA_END.search(f):               # دُعُوا: the nāqiṣ drops its yāʾ before the group's wāw and rounds the kasra
            v = nfc(f[:-3] + "ُوا")
            yield v, cls._built(tense, 2, v), False
        two = nfc(f + "ا")
        yield two, cls._built(tense, 1, two, itlaq_alt=f), False
        for v, person in ((stem + "ُوا", 2), (f + "تْ", 3), (quiet + "تَ", 6), (quiet + "نَا", 13), (quiet + "نَ", 5)):
            yield nfc(v), cls._built(tense, person, nfc(v)), False
        yield two, cls._built(tense, 0, f, itlaq=True), True     # كُلُّ مَا قُدِرَا: the rhyme's alif

    @classmethod
    def jussive(cls, tense: str, f: str) -> Iterator[Tuple[str, Cell, bool]]:
        """لَمْ أَصُنْ، لَمْ نَصُنْ beside the stored يَصُنْ (ʿIzzī L192), and the kasra of two sākins (لَمْ يَضَعِ الْكِتَابَ; Maqṣūd L748).

        As the page: «we» is built with its fatḥa AND the cell's own first vowel (نََكْتُبْ), a spelling no word has; by letters it still answers."""
        if f[:1] in ("ي", "ت"):
            for prefix, person in (("أ", 12), ("نَ", 13)):
                v = nfc(prefix + f[1:])
                cell = Cell("majzum", 0, v, person=person, derived=True)
                yield v, cell, False
                if v.endswith(SUKUN):
                    yield v[:-1] + KASRA, cell, False
        if f.endswith(SUKUN):
            yield nfc(f[:-1] + KASRA), Cell(tense, 0, f), False


class Paradigm:
    """One verb's stored morphology, its cells normalised once."""

    _WASL_TWIN = rx("\u0651\u064e$|\u064e\u0651$")
    _GOVERNED_END = rx("\u064f(\u0651?)$")
    _PREFIXED = rx("^([وف]" + MARK + "*)?([نأت])(" + MARK + "*)(.+)$")
    _END_MARK = rx("[\u064b-\u0650\u0652]$")
    _SKELETON = re.compile("[^\u0621-\u064a\u0671]")

    def __init__(self, morph: Mapping[str, Any], passive: Optional[PassiveVowelRule] = None) -> None:
        self.morph = morph
        self._passive = passive or PassiveVowelRule()
        self.tables: Dict[str, Optional[List[str]]] = {k: [nfc(x or "") for x in morph[k]] if isinstance(morph.get(k), list) else None for k in TABLES}
        self.singles: Dict[str, Optional[str]] = {k: nfc(str(morph[k])) if morph.get(k) else None for k in SINGLES}
        self._bare: Dict[str, str] = {}

    # ---- what the paradigm owns ----------------------------------------------------------------------------------------------------
    @cached_property
    def whole_cells(self) -> frozenset:
        """Every stored cell, as written (the walk's first two passes ask for nothing else)."""
        return frozenset([f for t in self.tables.values() for f in t or () if f] + [f for f in self.singles.values() if f])

    _LAST_VOWEL = rx("[\u064e\u064f\u0650\u0652]$")

    @cached_property
    def without_ending(self) -> frozenset:
        """(wave 209) the cells of the three tables, their last vowel unsaid."""
        return frozenset(self._LAST_VOWEL.sub("", f) for t in self.tables.values() for f in t or () if f)

    @cached_property
    def built_passives(self) -> Tuple[List[Optional[str]], List[Optional[str]]]:
        """The passive of every active cell: (from the māḍī, from the muḍāriʿ)."""
        return ([self._passive.build(f, True) for f in self.tables["mazi"] or ()], [self._passive.build(f, False) for f in self.tables["mudari"] or ()])

    def skeletons(self) -> List[str]:
        """Every row of bare letters this paradigm could own a word by (``paradigmBares136``): its cells, and what :meth:`find` builds beside them."""
        out: Dict[str, None] = {}

        def add(b: str) -> None:
            if b:
                out.setdefault(b)

        def bare(f: str) -> str:
            return self._SKELETON.sub("", strip_ar(f))

        past, present = self.built_passives
        for k in TABLES:
            for i, f in enumerate(self.tables[k] or ()):
                if not f:
                    continue
                add(bare(f))
                built = past[i] if k == "mazi" else present[i] if k == "mudari" else None
                if built:
                    add(bare(built))
        for k in SINGLES:
            f1 = self.singles[k]
            if not f1 or not isinstance(self.morph.get(k), str):
                continue
            b = bare(f1)
            add(b)
            if k == "majhulMudari":
                add(b + "ون")
                if b.startswith("ي"):
                    for p in "تأن":
                        add(p + b[1:])
            if k == "majhulMazi":
                add(b + "ا")
                add(b + "وا")
                if b.endswith("ي"):
                    add(b[:-1] + "وا")
                for tail in ("ت", "نا", "ن"):
                    add(b + tail)
            if k in ("majzum", "majzum2") and b[:1] in ("ي", "ت"):
                add("أ" + b[1:])
                add("ن" + b[1:])
            if k in ("majzum", "mansub", "majzum2") and b.startswith("ي"):
                for p in "نأت":
                    add(p + b[1:])
        return list(out)

    # ---- which cell a word is ------------------------------------------------------------------------------------------------------
    def find(self, word: WrittenWord, exact_only: bool = False, is_noun: Optional[Callable[[str], bool]] = None, free_ending: bool = False) -> Optional[Cell]:
        """The cell ``word`` is, or ``None``. ``is_noun``: the shelf's lexicon, asked before the last road. ``free_ending``: the māḍī's last vowel
        left free, only to NAME the cell it refused (wave 168)."""
        exact: Match = word.spelling_set.__contains__

        def loose(f: str, built: bool = False) -> bool:
            b = self._bare.get(f)
            if b is None:
                b = self._bare[f] = strip_ar(f)
            return any(sarf_agrees(c, f) and not (built and not free_ending and built_end_clashes(c, f)) for c in word.by_letters.get(b, ()))

        got = self._whole(word) or self._we_passive(word) or self._stored(word, exact, None)
        if got is None and not exact_only:
            got = self._stored(word, exact, loose)
        got = got or self._passive_built(exact) or self._passive_governed(exact)
        if got is None and not exact_only and not (is_noun is not None and is_noun(word.surface)):
            got = self._ya_twin(word)
        return got

    def _all_slots(self) -> Iterator[Tuple[str, Sequence[str]]]:
        for k in TABLES:
            if self.tables[k] is not None:
                yield k, self.tables[k] or ()
        for k in SINGLES:
            if self.singles[k]:
                yield k, (self.singles[k] or "",)

    def _whole(self, word: WrittenWord) -> Optional[Cell]:
        w0, w1 = word.whole, word.behind_joiner
        if not w0:
            return None
        amr, mazi = self.tables["amr"], self.tables["mazi"]
        for tense, forms in self._all_slots():
            for i, f in enumerate(forms):
                if f != w0 and (w1 == w0 or f != w1):
                    continue
                if tense == "amr" and i <= 2 and amr and amr[0] and mazi and mazi[0] == amr[0] and self._WASL_TWIN.search(amr[0]) and i < len(mazi) and mazi[i] == f:
                    return Cell("mazi", i, f, amr_twin=True)      # (wave 210) وَدَّ، وَدَّا، وَدُّوا: one spelling, two cells — the past stands
                return Cell(tense, i, f, also=tuple(j for j in range(i + 1, len(forms)) if forms[j] == w0))   # as the page: the twins are sought by the WHOLE word
        return None

    def _we_passive(self, word: WrittenWord) -> Optional[Cell]:
        f = self.singles["majhulMazi"]
        if word.whole and f and f.endswith(FATHA):
            v = nfc(f[:-1] + SUKUN + "نَا")
            if v in (word.whole, word.behind_joiner):
                return Cell("majhulMazi", 0, v, person=13, derived=True)
        return None

    def _stored(self, word: WrittenWord, exact: Match, loose: Optional[Callable[..., bool]]) -> Optional[Cell]:
        """The three tables, then the five single cells with the persons built beside each. ``loose`` None: exact spellings only."""
        mazi = self.tables["mazi"]
        for tense in TABLES:
            forms = self.tables[tense]
            for i, f in enumerate(forms or ()):
                if loose is None:
                    if tense == "mazi" and i == 0 and f.endswith(FATHA) and exact(f[:-1] + SUKUN) and not exact(f):
                        return Cell(tense, i, f, waqf=True)       # verse pause: the rhyme quiets the «he» (لَمَّا غَفَلْ)
                    hit = exact(f)
                else:
                    if tense == "amr" and i == 0 and mazi and mazi[0] and not _WRITES_A_VOWEL.search(word.surface) and loose(f) and loose(mazi[0], True):
                        return Cell("mazi", 0, mazi[0])           # (wave 179) سافر typed bare: the past is the unmarked reading, the command the marked
                    hit = loose(f, tense == "mazi")
                if hit:
                    return Cell(tense, i, f, also=tuple(j for j in range(i + 1, len(forms or ())) if (forms or ())[j] == f))
        for tense in SINGLES:
            f1 = self.singles[tense]
            if not f1:
                if tense == "majhulMazi" and loose is None:
                    got = self._built_he_passive(exact)
                    if got:
                        return got
                continue
            if exact(f1) if loose is None else loose(f1, tense == "majhulMazi"):
                return Cell(tense, 0, f1)
            for spelling, cell, written_only in _Beside.of(tense, f1):
                if exact(spelling) if loose is None else (not written_only and loose(spelling)):
                    return cell
        return None

    def _built_he_passive(self, exact: Match) -> Optional[Cell]:
        """(wave 209) أُبْدِلَتْ، أُبْدِلَا، أُبْدِلُوا where no passive is stored: from the «he» the vowel rule gives, on the written marks alone."""
        past = self.built_passives[0]
        f = past[0] if past and (self.tables["mazi"] or [""])[0] else None
        if not f or not _SOUND_FATHA_END.search(f):
            return None
        for v, person in ((f + "تْ", 3), (f + "تِ", 3), (f + "ت", 3), (f + "ا", 1), (f[:-1] + "ُوا", 2), (f + "تَا", 4)):
            if exact(nfc(v)):
                return Cell("majhulMazi", 0, nfc(f + "تْ") if person == 3 else nfc(v), person=person, derived=True)
        return None

    def _passive_built(self, exact: Match) -> Optional[Cell]:
        for tense, forms in zip(("majhulMazi", "majhulMudari"), self.built_passives):
            for i, f in enumerate(forms):
                if f and exact(f):
                    return Cell(tense, 0, f, person=i, derived=True)
        return None

    def _passive_governed(self, exact: Match) -> Optional[Cell]:
        for i, f in enumerate(self.built_passives[1]):
            if not f or not self._GOVERNED_END.search(f):
                continue
            stem = self._GOVERNED_END.sub(lambda m: m[1], f)      # the ḍamma lifted out from under the shadda (NFC writes the shadda last)
            for gov, mark in (("nasb", FATHA), ("jazm", FATHA if stem.endswith(SHADDA) else SUKUN)):   # لَمْ يُضَمَّ: the doubled moves on a fatḥa (ʿIzzī L150)
                if exact(nfc(stem + mark)):
                    return Cell("majhulMudari", 0, f, person=i, derived=True, gov=gov)
            if exact(nfc(stem)):
                return Cell("majhulMudari", 0, f, person=i, derived=True)
        return None

    def _ya_twin(self, word: WrittenWord) -> Optional[Cell]:
        twins = []
        for c in word.spellings:
            m = self._PREFIXED.match(c)
            if m and 3 <= len(re.findall("[\u0621-\u064a]", c)) <= 6:
                twins.append(((m[1] or "") + "ي" + m[3] + m[4], {"ن": 13, "أ": 12}.get(m[2], 6)))
        end = self._END_MARK.search(nfc(word.surface))
        for tense in ("majzum", "mansub", "majzum2"):
            f = self.singles[tense]
            if not f or end and end[0] != (FATHA if tense == "mansub" else SUKUN):   # a written ending refutes the shelf: a sukūn for the jussive, a fatḥa for the subjunctive
                continue
            for v, person in twins:
                if v == f or strip_ar(v) == strip_ar(f) and sarf_agrees(v, f):
                    return Cell(tense, 0, f, person=person, twin=True)
        return None


_WRITES_A_VOWEL = re.compile("[\u064b-\u0652\u0670]")
_SOUND_FATHA_END = rx("[^\u0651]\u064e$")

__all__ = ["Cell", "PERSONS", "Paradigm", "SINGLES", "TABLES"]
