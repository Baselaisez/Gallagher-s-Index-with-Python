"""The plural of the utmost pattern — ``JamEngine.recognize`` and ``JamEngine.muntaha`` of prototype/reader.html (v380-OOP).

«هي الجمع المتناهي وضابطه كل جمع بعد ألف تكسيره حرفان أو ثلاثة أوسطها ساكن نحو مساجد ومصابيح» (Ibn ʿAqīl 3:327). The page holds the measure as nine
shapes over the bare letters (:data:`SHAPES`), each with the singular patterns that break on it. Two questions are asked of it:

* ``shape(letters)``  — do these letters wear one of the shapes (five letters or more, no tāʾ: «فإن تحرك الثاني صرف نحو صياقلة»)?
* ``read(word)``      — the word as a plural: the shape with the most singulars the shelf's lexicon knows (مَسَاجِد ← مَسْجِد). ``sure`` when at least
  one is known and the lexicon does not hold the word whole as a singular (سَلَاسَة، مُسَافِر by their letters alone would pass).

``MuntahaReader(lexicon)`` takes the noun lexicon's twin (:class:`~.noun_lexicon.NounLexicon`); it holds no record. The page's shapes read the
letters only, never the vowels: «تَكَاسُل» wears فَعَالِل's letters. The twin follows it (see research/mamnu-faults-v380.json).
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Tuple

from .noun_lexicon import NounLexicon
from .text import js_str, letters, nfc

_HEAD = re.compile("[()\\s]")
_NO_NOUN = re.compile("verb|part|pron|prep|conj")
_SAYS_PLURAL = re.compile("plural|çoğul|jam'|(?<![A-Za-z0-9_])pl(?![A-Za-z0-9_])", re.I)


def lemma_letters(lemma: Any) -> str:
    """The letters of a glossary lemma's head word («خَالٍ (الْخَالِي)» → خال)."""
    return letters(nfc(_HEAD.split(js_str(lemma))[0]))


@dataclass(frozen=True)
class Shape:
    """One measure of the utmost plural: its letters, and the singulars that break on it (1–4 the radicals)."""

    key: str
    ar: str
    rx: str
    singulars: Tuple[str, ...]

    def radicals(self, bare: str) -> Optional[Tuple[str, ...]]:
        m = re.fullmatch(self.rx, bare)
        return m.groups() if m else None

    def singular_forms(self, rad: Tuple[str, ...]) -> List[str]:
        return [nfc(re.sub("[1-4]", lambda d: rad[int(d.group(0)) - 1] if int(d.group(0)) <= len(rad) else "", t)) for t in self.singulars]


SHAPES: Tuple[Shape, ...] = (
    Shape("mafaeel", "مَفَاعِيل", "م(.)ا(.)ي(.)", ("مَ1ْ2ُو3", "مِ1ْ2َا3", "مِ1ْ2ِي3", "مَ1ْ2ُو3ة")),
    Shape("mafail", "مَفَاعِل", "م(.)ا(.)(.)", ("مَ1ْ2َ3", "مَ1ْ2ِ3", "مِ1ْ2َ3", "مَ1ْ2َ3ة", "مِ1ْ2َ3ة", "مَ1ْ2ِ3ة", "مَ1ْ2َى")),
    Shape("afaeel", "أَفَاعِيل", "[أا](.)ا(.)ي(.)", ("أُ1ْ2ُو3ة", "إِ1ْ2ِي3", "أُ1ْ2ُو3")),
    Shape("afail", "أَفَاعِل", "[أا](.)ا(.)(.)", ("أَ1ْ2َ3", "أَ1ْ2َ3ة")),
    Shape("tafaeel", "تَفَاعِيل", "ت(.)ا(.)ي(.)", ("تَ1ْ2ِي3", "تَ1ْ2َا3")),
    Shape("fawail", "فَوَاعِل", "(.)وا(.)(.)", ("1َا2ِ3", "1َا2ِ3ة", "1َا2ُو3")),
    Shape("faail", "فَعَائِل", "(.)(.)ائ(.)", ("1َ2ِي3ة", "1َ2َا3ة", "1ِ2َا3ة", "1ُ2َا3ة")),
    Shape("faaleel", "فَعَالِيل", "(.)(.)ا(.)ي(.)", ("1ِ2ْ3َا4", "1ُ2ْ3ُو4", "1َ2ْ3ِي4", "1ِ2ْ3ِي4")),
    Shape("faalil", "فَعَالِل", "(.)(.)ا(.)(.)", ("1َ2ْ3َ4", "1ِ2ْ3ِ4", "1ُ2ْ3ُ4", "1َ2ْ3َ4ة", "1ُ2ْ3ُ4ة")),
)


@dataclass(frozen=True)
class BrokenPlural:
    """The word read as an utmost plural: its shape, how many of its possible singulars the lexicon knows, and whether the lexicon owns it whole."""

    shape: Shape
    known: int
    whole_singular: bool

    @property
    def sure(self) -> bool:
        return self.known > 0 and not self.whole_singular


class MuntahaReader:
    """``JamEngine``'s two readings of the utmost plural, over the lexicon's twin."""

    def __init__(self, lexicon: NounLexicon) -> None:
        self._lx = lexicon
        self._known: Dict[str, bool] = {}

    @staticmethod
    def stem(word: Any) -> str:
        """``JamEngine.strip``: the joiner, the jarr letter before the article, the article, «لل» and the ending taken off."""
        x = re.sub("[«»،.:!؟]", "", nfc(word))
        x = re.sub("^[وف][ً-ٰ]*(?=[^ً-ٰ]..)", "", x, count=1)
        x = re.sub("^[بلك][ً-ٰ]*(?=ا[ً-ٰ]*ل)", "", x, count=1)
        x = re.sub("^ا[ً-ٰ]*ل[ً-ٰ]*(?=[^ا])", "", x, count=1)
        x = re.sub("^ل[ً-ٰ]*ل[ً-ٰ]*(?=[^ا])", "", x, count=1)
        return re.sub("ً([اى])$", "\\1", re.sub("[ًٌٍَُِْ]+$", "", x))

    @staticmethod
    def shape(bare: str) -> Optional[Shape]:
        """``JamEngine.muntaha``: the shape these letters wear, or None."""
        b = re.sub("^ال", "", bare or "", count=1)
        if len(b) < 5 or b.endswith("ة") or (len(b) == 5 and b[-1] in "او"):
            return None
        return next((s for s in SHAPES if s.radicals(b)), None)

    def _is_noun(self, form: str) -> bool:
        """``JamEngine.lexHas``: the lexicon owns this very form (not a word it only reaches by peeling), and as a noun."""
        if form not in self._known:
            n = self._lx.lookup(form)
            self._known[form] = (n is not None and re.sub("ى$", "ي", lemma_letters(n.lemma)) == re.sub("ى$", "ي", letters(form))
                                 and not _NO_NOUN.search(js_str(n.pos)))
        return self._known[form]

    def read(self, word: Any) -> Optional[BrokenPlural]:
        """``JamEngine.recognize``."""
        w0 = self.stem(word)
        b = letters(w0)
        if b.endswith("ة"):
            return None
        best: Optional[Tuple[int, Shape]] = None
        for s in SHAPES:
            rad = s.radicals(b)
            if rad is None:
                continue
            n = sum(self._is_noun(f) for f in s.singular_forms(rad))
            if best is None or n > best[0]:
                best = (n, s)
        if best is None:
            return None
        return BrokenPlural(best[1], best[0], self._owned_whole(w0, b))

    def _owned_whole(self, w0: str, b: str) -> bool:
        n = self._lx.lookup(w0)
        if n is None or n.via_plural or lemma_letters(n.lemma) != b:
            return False
        g = n.gloss if isinstance(n.gloss, dict) else {}
        return not _SAYS_PLURAL.search(js_str(g.get("en")) + " " + js_str(g.get("tr")))


__all__ = ["BrokenPlural", "MuntahaReader", "SHAPES", "Shape", "lemma_letters"]
