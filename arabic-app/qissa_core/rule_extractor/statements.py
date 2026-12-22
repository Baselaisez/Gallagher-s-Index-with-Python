"""Cutting a passage into statements (v373-RULE)."""

from __future__ import annotations

import re
from typing import Iterator, List, Tuple

from . import cues as C
from .sources import Passage
from .text import MARKS, Folded, norm

_OPEN = {"{": "}", "«": "»", "﴿": "﴾", "(": ")", "[": "]", "“": "”"}


class StatementCutter:
    """At the author's stops first; a stretch that writes none (an e-text without punctuation) at the words that open a new statement.

    ``soft`` is the length in words from which the second cut is made, ``least`` the shortest piece it may leave.
    """

    def __init__(self, soft: int = 34, least: int = 7) -> None:
        self.soft = soft
        self.least = least

    def cut(self, p: Passage) -> Iterator[Tuple[int, str]]:
        """(offset, statement) — each a received stretch of the passage."""
        for a, s in self._stops(p.text):
            yield from self._openers(a, s)

    def _stops(self, t: str) -> Iterator[Tuple[int, str]]:
        start, depth, i, n = 0, [], 0, len(t)
        while i < n:
            ch = t[i]
            if ch in _OPEN:
                depth.append((_OPEN[ch], i))
            elif depth and ch == depth[-1][0]:
                depth.pop()
            elif depth and i - depth[0][1] > 220:      # a bracket never closed
                depth = []
            hard = ch in ".؟!" and not (ch == "." and (t[i - 1: i] == "." or t[i + 1: i + 2] == "."))
            semi = ch == "؛"
            if (hard or semi) and not depth:
                rest = norm(t[i + 1: i + 40]).split()
                if not (semi and rest and rest[0] in C.NOCUT_BEFORE):
                    s = t[start: i + 1]
                    if s.strip():
                        yield start + (len(s) - len(s.lstrip())), s.strip()
                    start = i + 1
            i += 1
        s = t[start:]
        if s.strip():
            yield start + (len(s) - len(s.lstrip())), s.strip()

    def _openers(self, a: int, s: str) -> Iterator[Tuple[int, str]]:
        f = Folded(s)
        if len(f.toks) <= self.soft:
            yield a, s
            return
        guard = self._guarded(s)
        cuts: List[int] = [0]
        written = any(c in "،؛:." for c in f.norm[:-1])     # the source writes its stops: a bare «الأوّل» opens nothing without one before it
        for i, tk in enumerate(f.toks):
            if i - cuts[-1] < self.least or len(f.toks) - i < self.least or guard[tk.a]:
                continue
            if written and C.BARE_ORDINAL.match(tk.n) and not re.search("[،؛:.]", f.stops_after(i - 1)):
                continue
            if C.OPENERS.match(tk.n) and not (f.toks[i - 1].n in C.EX_OPEN or f.toks[i - 1].n in ("ان", "او", "قال", "و", "ما")):
                cuts.append(i)
        for k, i in enumerate(cuts):
            b = f.toks[cuts[k + 1]].a if k + 1 < len(cuts) else len(s)
            x = f.toks[i].a if k else 0
            piece = s[x:b].strip()
            if piece:
                yield a + x, piece

    @staticmethod
    def _guarded(s: str) -> List[bool]:
        """Whether an offset stands inside a quotation or a bracket."""
        out, depth = [], []
        for i, ch in enumerate(s):
            if ch in _OPEN:
                depth.append((_OPEN[ch], i))
            out.append(bool(depth) and i - depth[0][1] <= 220)
            if depth and ch == depth[-1][0]:
                depth.pop()
        out.append(False)
        return out


def clean(s: str) -> str:
    """One line, without the bracket or the stop a cut left in front."""
    return re.sub(r"^[)\]}»،,.:؛\s]+", "", re.sub(r"\s+", " ", s)).strip()


__all__ = ["StatementCutter", "clean", "MARKS"]
