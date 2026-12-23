"""The derived noun by its written shape — ``SifaEngine.classify`` of prototype/reader.html (v380-OOP).

The Bināʾ and the Maqṣūd recite the measures of the derived nouns (الْمُشْتَقَّات); the page reads them back from a written, vowelled word: which measure it
wears and what kinds a word of that measure can be — a shortlist where the shape is shared (فَعِيل is كَرِيم the settled quality and عَلِيم the
intensive), one kind where it is not. :data:`MEASURES` is the page's order: the first measure that fits answers. The settled qualities heard from
the Arabs, on measures plain nouns wear too, are the Marāḥ al-Arwāḥ's list (:data:`HEARD`): only the words of the table answer.

``DerivedShape.read(word)`` → :class:`Shape380` (``wazn`` or None, ``kinds``; ``("unknown",)`` where no measure fits). It asks nobody.
MamnuEngine reads it for «is this word an adjective» (nahw/mamnu380.py).
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any, Optional, Tuple

from .text import js_str, letters, nfc


def _t(rx: str, s: str) -> bool:
    return re.search(rx.replace("$", "\\Z"), s) is not None        # JavaScript's $ is the very end

QUALITY = frozenset(("sifa-mushabbaha", "sighat-mubalagha", "ism-tafdil", "colour"))
_TA = "(ة)?$"


@dataclass(frozen=True)
class Shape380:
    wazn: Optional[str]
    kinds: Tuple[str, ...]


UNKNOWN = Shape380(None, ("unknown",))


@dataclass(frozen=True)
class Written:
    """The word's faces the measures are tried on."""

    word: str       # as written, NFC
    stem: str       # the article and the case ending off
    skel: str       # the stem without tanwīn
    bare: str       # its letters

    @property
    def undoubled(self) -> str:
        return self.skel.replace("ّ", "")

    @classmethod
    def of(cls, word: Any) -> "Written":
        w = nfc(word)
        s = re.sub("[«»،.:!؟]", "", w)
        s = re.sub("^ا[ً-ٰ]*ل[ً-ٰ]*", "", s, count=1)
        s = re.sub("[ًٌٍَُِْ]+$", "", s, count=1)
        s = re.sub("[ًٌٍَُِْ]+(ة)$", "\\1", s, count=1)
        return cls(w, s, re.sub("[ًٌٍ]", "", s), letters(s))


@dataclass(frozen=True)
class Measure:
    """One measure: any of ``rx`` on the face ``on``; ``unless`` a shape an earlier rule should have; at ``least`` so many letters;
    ``ending``: what the word as written must end with (the tanwīn of a defective participle)."""

    wazn: str
    kinds: Tuple[str, ...]
    rx: Tuple[str, ...]
    on: str = "skel"
    unless: Optional[str] = None
    least: int = 3
    bare: Optional[str] = None      # what its letters alone must be
    ending: Optional[str] = None
    also: Optional[str] = None      # …and this shape on the skeleton itself

    def fits(self, w: Written) -> bool:
        face = {"skel": w.skel, "undoubled": w.undoubled, "stem": re.sub("[ًٌ]", "", w.stem)}[self.on]
        if len(w.bare) < self.least or (self.bare and not _t(self.bare, w.bare)):
            return False
        if self.ending and not _t(self.ending, w.word):
            return False
        if self.also and not _t(self.also, w.skel):
            return False
        return any(_t(r, face) for r in self.rx) and not (self.unless and _t(self.unless, w.skel))


_M3 = "^مُ[^ا]ْ?[^ا]$"
MEASURES: Tuple[Measure, ...] = (
    Measure("فَعَّال", ("sighat-mubalagha",), ("^[^ا]\u064e[^ا]\u064e?\u0651\u064e?ا[^ا]" + _TA,)),             # the doubled middle is what makes it (NFC: the vowel before the shadda)
    Measure("مِفْعَال", ("sighat-mubalagha", "ism-ala"), ("^مِ[^ا]ْ?[^ا]َا[^ا]$",)),
    Measure("مَفْعُول", ("ism-maful", "sighat-mubalagha"), ("^مَ[^ا]ُو[^ا]$",)),                  # a hollow root's (مَصُون), or فَعُول
    Measure("مُفْعٍ", ("ism-fail",), ("^مُ",), ending="ٍ$"),                                      # مُخْتَفٍ
    Measure("مُفْعًى", ("ism-maful",), ("^مُ",), ending="ً[ّ]?ى$"),                                # مُصْطَفًى
    Measure("فَعُول", ("sighat-mubalagha",), ("^[^ا]َ[^ا]ُو[^ا]" + _TA,)),
    Measure("فَعِيل", ("sifa-mushabbaha", "sighat-mubalagha"), ("^[^ا]َ[^ا]ِي[^ا]" + _TA,), bare="^(.{3}[^ة]|.{4}ة)$"),
    Measure("فَعْلَان", ("sifa-mushabbaha",), ("^[^ا]َ[^ا]ْ?[^ا]َان$",)),
    Measure("أَفْعَل", ("ism-tafdil", "colour"), ("^أَ[^ا]ْ?[^ا]َ[^ا]$",)),
    Measure("أَفَلّ", ("ism-tafdil",), ("^أَ[^ا]َ[^ا]ّ$",)),
    Measure("فَاعِل", ("ism-fail",), ("^[^ا]َا[^ا]ِ[^ا]" + _TA,)),
    Measure("فَاعٍ", ("ism-fail",), ("^[^ا]َا[^ا]ٍ?$",), on="stem", bare="^[^ا]ا[^ا]$"),
    Measure("مَفْعُول", ("ism-maful",), ("^مَ[^ا]ْ?[^ا]ُو[^ا]" + _TA,)),
    Measure("مَفْعُول", ("ism-maful",), ("^مَ[^ا]ِي[^ا]$", "^مَ[^ا]ُو[^ا]$")),                       # مَبِيع
    Measure("مَفْعُول", ("ism-maful",), ("^مَ[^ا]ْ?[^ا][ُِ]?[وي]ّ$",)),                             # مَرْمِيّ
    Measure("فَعِيل", ("sifa-mushabbaha",), ("^[^ا]َ[^ا]ِيّ$",)),                                  # غَنِيّ
    Measure("فُعْلَى", ("ism-tafdil",), ("^[^ا]ُ[^ا]ْ?[^ا]َ(ى|ا)$",)),
    Measure("فَاعِل", ("ism-fail",), ("^آ[^ا]ِ[^ا]" + _TA,)),                                      # آثِم
    Measure("فَاعِل", ("ism-fail",), ("^[^ا]َا[^ا]ّ" + _TA,)),                                     # حَالّ
    Measure("فَيْعِل", ("sifa-mushabbaha",), ("^[^ا]َ[^ا]ِّ[^ا]" + _TA,)),                          # سَيِّد
    Measure("مُفْتَعِلّ", ("ism-fail", "ism-maful"), ("^مُ.*[^ا]ّ" + _TA,), least=4),                # مُخْتَصّ
    Measure("مُفِلّ", ("ism-fail",), ("^مُ[^ا]ِ[^ا]ّ" + _TA,)),
    Measure("مُفَلّ", ("ism-maful",), ("^مُ[^ا]َ[^ا]ّ" + _TA,)),
    Measure("مُفِيل", ("ism-fail",), ("^مُ.*ِي[^ا]" + _TA,), on="undoubled", least=4, unless="^مُ[^ا]ْ?[^ا]ِي[^ا]$"),   # مُسْتَقِيم
    Measure("مُفْعِل", ("ism-fail",), ("^مُ[^ا]ْ?[^ا]ِي[^ا]$",)),
    Measure("مُفَال", ("ism-maful",), ("^مُ.*َا[^ا]" + _TA,), on="undoubled", least=4),              # مُسْتَعَار
    Measure("مُفْعِل", ("ism-fail",), ("^مُ[^ا][َْ]?.*[ِ][^ا]" + _TA,), on="undoubled", least=4, unless=_M3, also="^مُ"),
    Measure("مُفْعَل", ("ism-maful",), ("^مُ[^ا][َْ]?.*[َ][^ا]" + _TA,), on="undoubled", least=4, unless=_M3, also="^مُ"),
    Measure("مَفْعَل", ("zaman-makan", "masdar"), ("^مَ[^ا]ْ?[^ا][َِ][^ا]" + _TA, "^مَ[^ا]َا[^ا]$")),
    Measure("مِفْعَل", ("ism-ala",), ("^مِ[^ا]ْ?[^ا]َ[^ا]" + _TA,)),
    Measure("فَعِل", ("sifa-mushabbaha", "sighat-mubalagha"), ("^[^ا]َ[^ا]ِ[^ا]$",), bare="^...$"),
)

#: «وَتَجِيءُ الصِّفَةُ الْمُشَبَّهَةُ عَلَى وَزْنِ فَعِل وَفَعْل وَفُعْل وَفِعْل وَفُعُل وَفَعَل وَفَعَال وَفُعَال وَفَعْلَان وَأَفْعَل» — Marāḥ al-Arwāḥ, the section on the ism al-fāʿil:
#: the seven measures of the ten no shape can tell from a plain noun's, with the words the page holds for each.
HEARD: Tuple[Tuple[str, str, Tuple[str, ...]], ...] = (
    ("فَعْل", "^[^ا]َ[^ا]ْ[^ا]$", ("شكس", "ضخم", "صعب", "سهل", "عذب", "سمح", "رحب", "شهم")),
    ("فُعْل", "^[^ا]ُ[^ا]ْ[^ا]$", ("صلب", "حلو")),
    ("فِعْل", "^[^ا]ِ[^ا]ْ[^ا]$", ("ملح", "صفر", "رخو")),
    ("فُعُل", "^[^ا]ُ[^ا]ُ[^ا]$", ("جنب",)),
    ("فَعَل", "^[^ا]َ[^ا]َ[^ا]$", ("حسن", "بطل")),
    ("فَعَال", "^[^ا]َ[^ا]َا[^ا]$", ("جبان", "حصان", "رزان")),
    ("فُعَال", "^[^ا]ُ[^ا]َا[^ا]$", ("شجاع", "فرات", "زلال")),
)


class DerivedShape:
    """``SifaEngine.classify``."""

    @staticmethod
    def read(word: Any) -> Shape380:
        w = Written.of(js_str(word))
        if len(w.bare) < 3:
            return UNKNOWN
        for m in MEASURES:
            if m.fits(w):
                return Shape380(m.wazn, m.kinds)
        for wazn, rx, words in HEARD:
            if _t(rx, w.skel) and w.bare in words:
                return Shape380(wazn, ("sifa-mushabbaha",))
        return UNKNOWN


__all__ = ["DerivedShape", "HEARD", "MEASURES", "QUALITY", "Shape380", "Written"]
