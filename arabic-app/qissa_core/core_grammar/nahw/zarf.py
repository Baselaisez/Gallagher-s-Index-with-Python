"""The ẓarf a row is — the ẓarf reading of ``TaalluqEngine`` in prototype/reader.html: ``zarfBase328``, ``endVowel328``,
``timeZarf328`` (v372-OOP; the page's v328 block, Shudhūr R104, triage I-11).

``ZarfReader(tables).base(row)`` answers what ``TaalluqEngine.zarfBase328(row)`` answers: the ẓarf's base word and whether it carries an
attached pronoun (عِنْدَهُ، بَيْنَهُمَا), also behind a separable وَ / فَ; or for a ẓarf of time (يَوْمَئِذٍ، لَيْلًا، غَدًا …) ``time``; or None:

* the host's vowel rules it out where it is no ẓarf — rafʿ (أَمَامُكَ وَاسِعٌ: a mubtadaʾ), jarr unless the pronoun is the speaker's yāʾ
  (مِنْ بَعْدِهِ: majrūr, the letter before it is the phrase);
* a bare new ẓarf with no vowel (نحو the cited word) is not claimed; نَحْوَ only in naṣb; حِينَ only with its pronoun (حِينَ + a clause hangs on a
  verb ahead — left alone).

``end_vowel(row)`` is the vowel the HOST wears at its end before an attached pronoun (``raf`` / ``nasb`` / ``jarr``; ``nasbjarr`` for the
dual and the plural's yāʾ; None for the maqṣūr — one face for all three). ``time_zarf(row)`` the ẓarf of time.

These are two of the case twin's oracle fields (``zarf``, ``endV`` — nahw/case.py); this module answers them from the row alone. It
consults nothing: ``ZARF328``, ``JARR``, ``PRON328``, ``TIME328`` are the page's tables (``gate_tables.py``).
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any, Mapping, Optional

from . import gate_tables as GT
from .text import js_str, letters, nfc, t

Row = Mapping[str, Any]


@dataclass(frozen=True)
class ZarfBase:
    base: str
    has_pron: bool
    time: Optional[bool] = None   # True for a ẓarf of time; None where the page leaves it unset

    def as_page(self) -> Mapping[str, Any]:
        return {"base": self.base, "hasPron": self.has_pron, "time": "-" if self.time is None else self.time}


class ZarfReader:
    def __init__(self) -> None:
        self.zarf = frozenset(GT.ZARF328)
        self.jarr = frozenset(GT.TAALLUQ_JARR)
        self.pron = re.compile(GT.PRON328)
        self.time_rx = re.compile(GT.TIME328)

    flat = staticmethod(letters)   # TaalluqEngine.flatOf

    @staticmethod
    def nfc328(w: Any) -> str:
        return re.sub("[،.:!؟؛]+$", "", re.sub("[«»\"”“()\\[\\]]", "", nfc(js_str(w))), count=1)

    def end_vowel(self, row: Optional[Row]) -> Optional[str]:
        """``TaalluqEngine.endVowel328(row)``."""
        if not row:
            return None
        w = self.nfc328(row.get("w"))
        seg = row.get("seg") or []
        if len(seg) > 1 and self.pron.search(self.flat(seg[-1])):
            n = len(self.flat(seg[-1]))
            while n > 0 and w:
                c, w = w[-1], w[:-1]
                if t("[ء-ي]", c):
                    n -= 1
        if t("ًى$|ىً$", w):   # the maqṣūr: one face for all three
            return None
        w = re.sub("ًا$", "ً", w, count=1)
        w = re.sub("([ً-ْ]*)ا$", lambda m: m.group(1) if "ً" in m.group(1) else m.group(0), w, count=1)
        fw = self.flat(w)
        if t("ُّ?ونَ$", w) and len(fw) >= 5:
            return "raf"
        if t("ِينَ$|َيْنِ$", w) and len(fw) >= 5:
            return "nasbjarr"
        d = re.search("[ً-ْ]*$", w).group(0)
        if t("[ٌُ]", d):
            return "raf"
        if t("[ًَ]", d):
            return "nasb"
        if t("[ٍِ]", d):
            return "jarr"
        return None

    def time_zarf(self, row: Optional[Row]) -> bool:
        """``TaalluqEngine.timeZarf328(row)``."""
        if not row or not str(row.get("kind") or "").startswith("noun"):
            return False
        f = self.flat(row.get("w"))
        if t("^[وف]", f) and not self.time_rx.search(f):
            return False
        if not self.time_rx.search(f):
            return False
        if t("ئذ$", f):
            return True
        seg = row.get("seg")
        return self.end_vowel(row) == "nasb" and not (seg and len(seg) > 1)

    def base(self, row: Optional[Row]) -> Optional[ZarfBase]:
        """``TaalluqEngine.zarfBase328(row)``."""
        if not row or not str(row.get("kind") or "").startswith("noun"):
            return None
        if self.time_zarf(row):
            return ZarfBase(self.flat(row.get("w")), False, True)
        seg = [x for x in (self.flat(s) for s in (row.get("seg") or [])) if x]
        parts = list(seg) if seg else [self.flat(row.get("w"))]
        if len(parts) > 1 and t("^[وف]$", parts[0]):
            parts = parts[1:]
        base = parts[0] if parts and parts[0] else ""
        if t("^[وف]", base) and base[1:] in self.zarf and base not in self.zarf:
            base = base[1:]
        has_pron = len(parts) > 1 and bool(self.pron.search(parts[-1]))
        if base not in self.zarf:
            return None
        v = self.end_vowel(row)
        if v == "raf":   # أَمَامُكَ وَاسِعٌ: a mubtadaʾ, not a ẓarf
            return None
        if v == "jarr" and not (has_pron and parts[-1] == "ي"):   # مِنْ بَعْدِهِ: majrūr
            return None
        if not v and base not in self.jarr and not has_pron and not t("ى$", base):   # a bare new ẓarf with no vowel is not claimed
            return None
        if base == "نحو" and v != "nasb":
            return None
        if base == "حين" and not has_pron:   # حِينَ + a clause hangs on a verb ahead; left alone
            return None
        return ZarfBase(base, has_pron)
