"""The root's class for the conjugator (v371-P, round 2): the twin of the page's ``nakilClass`` and ``sarfClassX``.

The seven classes of the Marāḥ («الصَّحِيحُ وَالْمُضَاعَفُ وَالْمَهْمُوزُ وَالْمِثَالُ وَالْأَجْوَفُ وَالنَّاقِصُ وَاللَّفِيفُ», Marāḥ ch. 2) as the engine
uses them: ``sound``, ``gem`` (doubled), ``mithal``, ``ajwaf`` (hollow), ``naqis`` (defective) from ``nakilClass``; the hamzated and the
doubly weak from ``sarfClassX`` (ʿIzzī L289 «حُكْمُ الْمَهْمُوزِ … كَحُكْمِ الصَّحِيحِ»; L266 the lafīf maqrūn is the nāqiṣ with a sound ʿayn;
L276–L282 the lafīf mafrūq; L284 a root weak in fāʾ and ʿayn builds no verb; two hamzas are refused here).
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Optional, Tuple


@dataclass(frozen=True)
class RootClass:
    """What the conjugator needs of a root: its three letters and its class.

    ``x`` marks the extended classifier (the page's ``cls.x``): hamzated and lafīf roots, conjugated through their base class and the
    hamza's seat written afterwards.  ``refuse`` names the book's reason when no verb is built.
    """

    rs: Tuple[str, str, str]
    type: Optional[str]
    x: bool = False
    base: Optional[str] = None
    hamza: Optional[str] = None          # "f" | "a" | "l"
    refuse: Optional[str] = None


class RootClassifier:
    """``classify(root)`` → :class:`RootClass` or ``None`` (not three single letters, or an alif among them)."""

    @staticmethod
    def _letters(root: str) -> Optional[list]:
        rs = [r for r in re.split(r"\s+", str(root or "")) if r]
        if len(rs) != 3 or any(len(r) != 1 for r in rs):
            return None
        return rs

    def nakil(self, root: str) -> Optional[RootClass]:
        """The drill's classifier: no hamza, at most one weak letter."""
        rs = self._letters(root)
        if rs is None:
            return None
        f, a, l = rs
        if any(r in "ءأإئؤا" for r in (f, a, l)):
            return None
        wf, wa, wl = f in "وي", a in "وي", (l in "وي" or l == "ى")
        if wf + wa + wl > 1:
            return None
        t = "mithal" if wf else "ajwaf" if wa else "naqis" if wl else "gem" if a == l else "sound"
        return RootClass((f, a, l), t)

    def classify(self, root: str) -> Optional[RootClass]:
        c = self.nakil(root)
        if c is not None:
            return c
        rs0 = self._letters(root)
        if rs0 is None or "ا" in rs0:
            return None
        rs = tuple("ء" if re.match("[ءأإئؤآ]", r) else ("ي" if (i == 2 and r == "ى") else r) for i, r in enumerate(rs0))
        f, a, l = rs
        nh = sum(1 for r in rs if r == "ء")
        wf, wa, wl = f in "وي", a in "وي", l in "وي"
        if nh > 1:
            return RootClass(rs, None, x=True, refuse="hamza-two")
        if wf and wa:
            return RootClass(rs, None, x=True, refuse="lafif-fa-ayn")
        base = ("lafif-mafruq" if wf and wl else "lafif-maqrun" if wa and wl else "mithal" if wf else "ajwaf" if wa
                else "naqis" if wl else "gem" if a == l else "sound")
        hamza = "f" if f == "ء" else "a" if a == "ء" else "l" if l == "ء" else None
        return RootClass(rs, "mahmuz" if hamza else base, x=True, base=base, hamza=hamza)


__all__ = ["RootClass", "RootClassifier"]
