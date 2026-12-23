"""The passive the Sarf lab draws (v371-P, round 2): the twin of the page's ``conjMajhul368`` and ``MaqsudEngine.majhul``.

* Form I — the Maqṣūd's own recitation by class (``MaqsudEngine.majhul``): قِيلَ يُقَالُ (Maqṣūd L862, L865), غُزِيَ يُغْزَى (L902, L906),
  مُدَّ يُمَدُّ, and the sound verb by the vowel rule, the hamza seated by the Maqṣūd's own rules.
  What the lab adds to it (v380, :class:`LabFormI`): a hamzated root goes by its BASE (أُتُوا يُؤْتَى, جِيءَ يُجَاءُ, أُمَّ يُؤَمُّ) and its hamza is
  seated as in the lab's active table (يُقْرَأُ); a weak fāʾ behind the ḍamma is a long wāw without sukūn (يُوعَدُ, يُوقَى, يُوسَرُ).
* Forms II–X — only for a SOUND root (no weak letter, no hamza): the vowel rule over the «he» of each tense
  («ضُمَّ أَوَّلُهُ وَكُسِرَ مَا قَبْلَ آخِرِهِ»), then the same fourteen endings as the active.  The page shows no passive for an augmented
  weak root rather than guess one; neither does this twin.
"""

from __future__ import annotations

import re
from typing import List, Optional, Tuple

from ..bab import nfc
from ..lamiyya import PassiveVowelRule
from .cells import Endings
from .classify import RootClass
from .form1 import Paradigm
from .hamza import HamzaSeat, MaqsudSeat, TwoHamzas

E = Endings
Pair = Optional[Tuple[List[str], List[str]]]


class FormIPassive:
    """``MaqsudEngine.majhul(model, d)`` → (māḍī 14, muḍāriʿ 14) of the passive, by the class name."""

    def __init__(self) -> None:
        self.seat = MaqsudSeat()

    def cells(self, root: str, c: str) -> Tuple[List[str], List[str]]:
        f, a, l0 = root.split(" ")
        l = "ي" if l0 == "ى" else l0
        S = self.seat.all
        if re.search("ajwaf", c):
            return E.mazi14(f + "ِي" + l, f + "ِ" + l), E.mudari14("ُ", f + "َا" + l, f + "َ" + l)
        if re.search("naqis|lafif-maqrun", c) or c == "lafif-mafruq":
            return E.mazi_kasra(f + "ُ" + a + "ِ", f + "ُ" + a + "ُوا"), E.mudari_naqis("ُ", f + "ْ" + a, "a")
        if c == "mahmuz-naqis":
            return S(E.mazi_kasra(f + "ُ" + a + "ِ", f + "ُ" + a + "ُوا")), E.mudari_naqis("ُ", f, "a")
        if c == "mahmuz-f-naqis":
            return S(E.mazi_kasra(f + "ُ" + a + "ِ", f + "ُ" + a + "ُوا")), S(E.mudari_naqis("ُ", f + "ْ" + a, "a"))
        if c == "gem":
            return E.mazi14(f + "ُ" + a + "ّ", f + "ُ" + a + "ِ" + l), E.mudari14("ُ", f + "َ" + a + "ّ", f + "ْ" + a + "َ" + l)
        return S(E.mazi14(f + "ُ" + a + "ِ" + l)), S(E.mudari14("ُ", f + "ْ" + a + "َ" + l))


class LabFormI:
    """Form I in the lab: the class is the root's BASE, the hamza is seated afterwards (the page's ``labMajhul380``).

    * the hamza is a sound letter (ʿIzzī L289), so أَتَى goes as رَمَى (L305), جَاءَ as كَالَ (L303), أَوَى as شَوَى (L310), أَمَّ as مَدَّ; then the
      two-hamza rule (L290: أُوتَى) and the seat the active table has (:class:`HamzaSeat`);
    * رَأَى alone drops its hamza in the muḍāriʿ (ʿIzzī L312, Marāḥ L668 «رُئِيَ يُرَى»); نَأَى keeps it (L312);
    * a quiescent wāw or yāʾ behind the ḍamma of the muḍāraʿa is a long wāw: يُوعَدُ (Maqṣūd L824), يُوقَى (L1037), يُوسَرُ (ʿIzzī L173);
    * وَدَّ is conjugated as عَضَّ (ʿIzzī L177);
    * no table for a weak fāʾ before a hamza (وَأَدَ، وَأَى، يَئِسَ): the books give the pattern (ʿIzzī L308 «وَوَأَى يَئِي كَوَقَى يَقِي», Marāḥ L677
      counts وَأَدَ to the mithāl), but the seat behind the long wāw is a question for the hoca (يُوأَدُ or يُوءَدُ); none for أ ي ي, ي م م.
    """

    CELLS = {"lafif-maqrun": "naqis", "mithal": "sound"}

    def __init__(self) -> None:
        self.form1 = FormIPassive()
        self.seat = HamzaSeat()

    def cells(self, cls: RootClass) -> Pair:
        f, a, l = cls.rs
        base = cls.base or cls.type or "sound"
        weak, twin = f in "وي", a == l
        if (weak and cls.hamza == "a") or (cls.hamza and twin and base != "gem") or (f == "ي" and twin):
            return None
        pm, pu = self.form1.cells(" ".join(cls.rs), "gem" if weak and twin else self.CELLS.get(base, base))
        if (f, a, l) == ("ر", "ء", "ي"):
            pu = [re.sub("رْء(?=[َُِ])", "ر", x) for x in pu]
        if weak:
            pu = [re.sub("^([يتأن]ُ)[وي]ْ", r"\1و", x) for x in pu]
        if cls.hamza:
            pm, pu = ([self.seat.write(TwoHamzas.write(x)) for x in xs] for xs in (pm, pu))
        return pm, pu


class LabPassive:
    """``conjMajhul368(cls, r)`` without the HTML: the two passive lists the lab shows for a built paradigm, or ``None``."""

    def __init__(self) -> None:
        self.form1 = LabFormI()
        self.rule = PassiveVowelRule()

    def cells(self, cls: RootClass, form: str, r: Paradigm) -> Pair:
        if not r or not isinstance(r.get("mazi"), list) or not isinstance(r.get("mudari"), list):
            return None
        pm: Optional[List[str]] = None
        pu: Optional[List[str]] = None
        try:
            if form == "I":
                pm, pu = self.form1.cells(cls) or (None, None)
            elif cls.type == "sound" and not cls.x:
                hm, hu = self.rule.build(r["mazi"][0], True), self.rule.build(r["mudari"][0], False)
                if hm and hu and hm.endswith("َ") and re.match("^ي[ً-ْ]*ُ", nfc(hu)) and hu.endswith("ُ"):
                    pm = E.mazi14(re.sub("َ\\Z", "", hm))
                    pu = E.mudari14("ُ", re.sub("ُ\\Z", "", re.sub("^يُ", "", nfc(hu))))
        except Exception:   # the page returns no table when its builder throws
            return None
        if not isinstance(pm, list) or not isinstance(pu, list) or len(pm) != 14 or len(pu) != 14 or not all(pm) or not all(pu):
            return None
        return pm, pu


__all__ = ["FormIPassive", "LabFormI", "LabPassive"]
