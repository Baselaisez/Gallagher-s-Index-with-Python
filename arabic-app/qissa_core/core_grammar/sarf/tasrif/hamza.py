"""The hamza's seat in a built cell (v371-P, round 2).

* :class:`TwoHamzas` — the page's ``sjQalbTwo``: ʿIzzī L290 «إِذَا الْتَقَتَا فِي كَلِمَةٍ وَاحِدَةٍ وَثَانِيَتُهُمَا سَاكِنَةٌ وَجَبَ قَلْبُهَا بِجِنْسِ
  حَرَكَةِ مَا قَبْلَهَا» — اُءْ → اُو، اِءْ → اِي، أَءْ → آ، أُءْ → أُو، إِءْ → إِي.
* :class:`HamzaSeat` — the page's ``sjSeatHamza`` with ``HamzaEngine.laterSeat`` (the later convention of the seat by the stronger
  vowel; after a yāʾ on the line's yāʾ; after a long alif before a fatḥa, after a wāw, on the line).
* :class:`MaqsudSeat` — the page's ``MaqsudEngine.seat``, which the lab's Form I passive (``MaqsudEngine.majhul``) writes through.
"""

from __future__ import annotations

import re
from typing import List, Optional

from ....orthography import Unit, join
from ..bab import nfc

_MARK = re.compile("[ً-ْٰ]")


def _parse(s: str) -> List[Unit]:
    """The page's ``IlalEngine.parse``: a letter (any non-space) with the marks it carries (ً … ْ and the dagger alif)."""
    out: List[Unit] = []
    for ch in nfc(s or ""):
        if _MARK.match(ch):
            if out:
                out[-1].m += ch
        elif not ch.isspace():
            out.append(Unit(ch))
    return out


class LaterSeat:
    """``HamzaEngine.laterSeat(pos, own, prev, prevCh, tanwinAlif)`` — the seat by the later convention."""

    @staticmethod
    def seat(pos: str, own: str, prev: str, prev_ch: str, tanwin_alif: bool = False) -> str:
        def strong(a: Optional[str], b: Optional[str]) -> str:
            return "ya" if "i" in (a, b) else "waw" if "u" in (a, b) else "alif"
        weak_prev = prev in ("0", "long")
        if pos == "head":
            return "alif"
        if pos == "end":
            if tanwin_alif and weak_prev and not re.match("[ادذرزو]", prev_ch or ""):
                return "ya"
            return "line" if weak_prev else strong(None, prev)
        if weak_prev and prev_ch == "ي":
            return "ya"
        if prev == "long" and prev_ch == "ا" and own == "a":
            return "line"
        if weak_prev and prev_ch == "و" and own != "i":
            return "line"
        return strong(None if own == "0" else own, None if weak_prev else prev)


class HamzaSeat:
    """The page's ``sjSeatHamza``: every bare or seated hamza of a built word on the seat the later convention gives."""

    @staticmethod
    def _v(m: str) -> str:
        return "a" if re.search("[ًَ]", m) else "u" if re.search("[ٌُ]", m) else "i" if re.search("[ٍِ]", m) else "0"

    def write(self, s: str) -> str:
        if not isinstance(s, str) or not re.search("[ءأإؤئ]", s):
            return s
        u = _parse(s)
        i = 0
        while i < len(u):
            if u[i].c not in "ءأإؤئ":
                i += 1
                continue
            own = self._v(u[i].m)
            if i == 0:
                u[i].c = "إ" if own == "i" else "أ"
                i += 1
                continue
            p = u[i - 1]
            pv = self._v(p.m)
            long = p.c in "اوي" and pv == "0"
            seat = LaterSeat.seat("end" if i == len(u) - 1 else "mid", own, "long" if long else pv, p.c, False)
            if seat == "alif" and own == "a" and i + 1 < len(u) and u[i + 1].c == "ا" and not u[i + 1].m:
                u[i:i + 2] = [Unit("آ", u[i].m.replace("َ", ""))]
                i += 1
                continue
            u[i].c = "ئ" if seat == "ya" else "ؤ" if seat == "waw" else "ء" if seat == "line" else "أ"
            i += 1
        return nfc(join(u))


class TwoHamzas:
    """The page's ``sjQalbTwo`` (ʿIzzī L290)."""

    @staticmethod
    def write(s: str) -> str:
        t = nfc(str(s))
        t = re.sub("^[أإ]", "ء", t)
        t = re.sub("^ا([ُِ])ءْ", lambda m: "ا" + m.group(1) + ("و" if m.group(1) == "ُ" else "ي"), t)
        t = re.sub("^ءَءْ", "آ", t)
        t = re.sub("^ءُءْ", "أُو", t)
        t = re.sub("^ءِءْ", "إِي", t)
        t = re.sub("^ءَا(?![ًٌٍَُِّْ])", "آ", t)
        return nfc(t)


class MaqsudSeat:
    """The page's ``MaqsudEngine.seat`` — the Maqṣūd's seating of a built word (its own rules, kept apart from :class:`HamzaSeat`)."""

    @staticmethod
    def _v(m: str) -> int:
        return 3 if re.search("[ٍِ]", m) else 2 if re.search("[ٌُ]", m) else 1 if re.search("[ًَ]", m) else 0

    def write(self, word: str) -> str:
        u: List[Unit] = []
        for ch in nfc(word):
            if re.match("[ء-يٱ]", ch):
                u.append(Unit(ch))
            elif re.match("[ً-ٰ]", ch):
                if u:
                    u[-1].m += ch
            else:
                u.append(Unit(ch))
        out: List[Unit] = []
        i = 0
        while i < len(u):
            x = u[i]
            if x.c != "ء":
                out.append(x)
                i += 1
                continue
            v = self._v(x.m)
            prev = out[-1] if out else None
            nxt = u[i + 1] if i + 1 < len(u) else None
            last = i == len(u) - 1
            pv = self._v(prev.m) if prev else 0
            prev_long_a = bool(prev and prev.c == "ا" and not re.search("[َُِ]", prev.m))
            wasl = len(out) == 1 and prev is not None and prev.c in ("ا", "ٱ") and bool(re.search("[ُِ]", prev.m))
            if prev is None:
                seat = "إ" if v == 3 else "أ"
            elif wasl and v == 0:
                seat = "ي" if "ِ" in prev.m else "و"
                x.m = x.m.replace("ْ", "")
            elif prev_long_a:
                seat = "ء" if last else "ئ" if v == 3 else "ؤ" if v == 2 else "ء"
            elif prev.c in "وي" and not prev.m:
                seat = ("ئ" if prev.c == "ي" else "ء") if (last or v != 3) else "ئ"
            elif prev.c == "أ" and "َ" in prev.m and v == 0:
                out.pop()
                seat = "آ"
                x.m = x.m.replace("ْ", "")
            elif prev.c == "إ" and v == 0:
                seat = "ي"
                x.m = x.m.replace("ْ", "")
            elif prev.c == "أ" and "ُ" in prev.m and v == 0:
                seat = "و"
                x.m = x.m.replace("ْ", "")
            elif last and v == 0 and pv == 0:
                seat = "ء"
            elif last and pv == 0 and "ْ" in prev.m:
                seat = "ء"
            else:
                s = max(v, pv)
                seat = "ئ" if s == 3 else "ؤ" if s == 2 else "أ"
            if seat == "أ" and nxt is not None and nxt.c == "ا" and not nxt.m and "َ" in x.m and "ّ" not in x.m:
                out.append(Unit("آ", x.m.replace("َ", "", 1)))
                i += 2
                continue
            out.append(Unit(seat, x.m))
            i += 1
        return nfc("".join(y.c + y.m for y in out))

    def all(self, x):
        if isinstance(x, str):
            return self.write(x)
        if isinstance(x, list):
            return [self.all(y) for y in x]
        return x


__all__ = ["HamzaSeat", "LaterSeat", "MaqsudSeat", "TwoHamzas"]
