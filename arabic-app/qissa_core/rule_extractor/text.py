"""The letters under the marks, with the way back (v373-RULE).

Every recogniser reads the FOLDED letters (no ḥarakāt, one alif, ى → ي, ة → ه, ؤ → و, ئ → ي); every field of a record is cut from the
RECEIVED text. :class:`Folded` keeps both and the map between them, so nothing the extractor writes is retyped.
"""

from __future__ import annotations

import re
from typing import List, NamedTuple

MARKS = re.compile("[\u064b-\u065f\u0670\u0640\u06d6-\u06ed\u200c-\u200f]")
_FOLD = {"أ": "ا", "إ": "ا", "آ": "ا", "ٱ": "ا", "ى": "ي", "ة": "ه", "ؤ": "و", "ئ": "ي", "ی": "ي", "ک": "ك", "گ": "ك"}
_WORD = re.compile("[ء-ي]+")


def norm(s: str) -> str:
    """The folded letters of a text; its spaces and stops stay."""
    return "".join(_FOLD.get(c, c) for c in MARKS.sub("", s or ""))


def words(s: str) -> List[str]:
    """The folded words of a text, stops dropped."""
    return _WORD.findall(norm(s))


class Tok(NamedTuple):
    n: str      # the folded letters
    a: int      # where it stands in the received text
    b: int      # one past its last mark


class Folded:
    """A received stretch, its folded letters and its words."""

    def __init__(self, raw: str) -> None:
        self.raw = raw
        out: List[str] = []
        self._at: List[int] = []
        for i, ch in enumerate(raw):
            if MARKS.match(ch):
                continue
            out.append(_FOLD.get(ch, ch))
            self._at.append(i)
        self.norm = "".join(out)
        self.toks: List[Tok] = [Tok(m.group(0), self._at[m.start()], self.end(m.end())) for m in _WORD.finditer(self.norm)]
        self._starts = [m.start() for m in _WORD.finditer(self.norm)]
        self.line = " ".join(t.n for t in self.toks)          # the words alone: what most patterns read
        self._off: List[int] = []
        k = 0
        for t in self.toks:
            self._off.append(k)
            k += len(t.n) + 1

    def end(self, n: int) -> int:
        """One past the last mark of the folded letter before ``n``."""
        if n <= 0:
            return 0
        return self._at[n] if n < len(self._at) else len(self.raw)

    def tok_at(self, off: int) -> int:
        """The word that holds an offset of :attr:`line`."""
        lo, hi = 0, len(self._off) - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if self._off[mid] <= off:
                lo = mid
            else:
                hi = mid - 1
        return lo

    def cut(self, i: int, j: int) -> str:
        """The received text of the words i … j-1."""
        if i >= j or i >= len(self.toks):
            return ""
        j = min(j, len(self.toks))
        return self.raw[self.toks[i].a: self.toks[j - 1].b].strip()

    def stops_after(self, i: int) -> str:
        """The stops written between word i and the next word."""
        b = self._starts[i] + len(self.toks[i].n)
        e = self._starts[i + 1] if i + 1 < len(self.toks) else len(self.norm)
        return self.norm[b:e]


CLITICS = ("وال", "فال", "بال", "كال", "ولل", "فلل", "لل", "ال", "و", "ف", "ب", "ل", "ك")
PRON = ("هما", "هم", "هن", "ها", "نا", "ه", "ي")


def peel(n: str) -> List[str]:
    """What a folded word may be under its joiners, article and jarr letters — the word itself first."""
    out = [n]
    for c in CLITICS:
        if n.startswith(c) and len(n) - len(c) >= 2:
            r = n[len(c):]
            if c in ("و", "ف", "ب", "ل", "ك") and r.startswith("ال") and len(r) >= 4:
                r = r[2:]
            if r not in out:
                out.append(r)
    return out


def unpronoun(n: str) -> List[str]:
    """A word without an attached pronoun («فاعله» → فاعل, «صفته» → صفه)."""
    out = []
    for p in PRON:
        if n.endswith(p) and len(n) - len(p) >= 3:
            r = n[: -len(p)]
            out.append(r)
            if r.endswith("ت"):
                out.append(r[:-1] + "ه")
    return out
