"""Taṣrīf: the conjugator's Python twin (v371-P, round 2) — the paradigm generator the page's Sarf lab draws.

``Conjugator().derive(cls, form, bab)`` is the twin of ``sarfDerive`` in prototype/reader.html: the māḍī, muḍāriʿ and amr in their
fourteen (six) ṣīghas, the governed cells, the participles, the maṣdar of the augmented forms, the wazn line and the book's note — for
Form I through its six bābs and Forms II–X, sound and weak roots through their weak-letter changes.  ``Conjugator().passive(...)`` is the
twin of what the lab draws for the passive.  The pieces, each with one job:

* :mod:`.cells`     the fourteen ṣīghas and the governed cells (endings only);
* :mod:`.classify`  the root's class (sound, doubled, mithāl, hollow, defective, hamzated, lafīf);
* :mod:`.form1`     Form I by bāb and class;   :mod:`.augmented`  Forms II–X;
* :mod:`.adjust`    the rules over a built paradigm (the nūn of VII, the doubled jussive, the hamzated and the lafīf);
* :mod:`.hamza`     the hamza's seat;          :mod:`.heard`  the heard forms;   :mod:`.passive`  the lab's passive.

The check «v371-P — the conjugator's twins agree» (tools/tasrif_agree.py) compares every cell with the page's over every root of the
shelf × Form I's six bābs and Forms II–X.  Where the page departs from the books it is reproduced here and listed, with the book's form,
in research/tasrif-hoca-v371.md; ``BookForms`` gives the books' forms for those places.
"""

from __future__ import annotations

from typing import List, Optional, Tuple

from .adjust import DoubledJussive, HamzatedAndLafif, NunOfVII
from .augmented import AugmentedConjugator
from .cells import Endings
from .classify import RootClass, RootClassifier
from .form1 import FormIConjugator, Paradigm, no
from .passive import FormIPassive, LabPassive

FORMS: Tuple[str, ...] = ("I", "II", "III", "IV", "V", "VI", "VII", "VIII", "X")
_TEMPLATE = RootClass(("ف", "ع", "ل"), "sound")


class Conjugator:
    """The twin of ``sarfDerive`` (and ``sarfDerive0`` / ``sarfDerive1`` / ``sarfDeriveX``).  No state beyond its parts."""

    def __init__(self) -> None:
        self.classifier = RootClassifier()
        self.form1 = FormIConjugator()
        self.augmented = AugmentedConjugator()
        self.nun7 = NunOfVII()
        self._lab_passive = LabPassive()

    # the page's sarfDerive0: Form I or a derived form, nothing applied over it
    def derive0(self, cls: RootClass, form: str, bab: int) -> Paradigm:
        return self.form1.derive(cls, bab) if form == "I" else self.augmented.derive(cls, form)

    # the page's sarfDerive1
    def derive1(self, cls: RootClass, form: str, bab: int) -> Paradigm:
        return self.nun7.apply(self.derive0(cls, form, bab), cls, form)

    def _doubled(self, bab: int) -> DoubledJussive:
        return DoubledJussive(lambda form: self.derive1(_TEMPLATE, form, bab))

    def derive(self, cls: Optional[RootClass], form: str, bab: int = 1) -> Paradigm:
        """The page's ``sarfDerive(cls, form, bab)``."""
        if cls is None:
            return no("class")
        if cls.x:
            return HamzatedAndLafif(self.derive0, self._doubled(bab)).derive(cls, form, bab)
        return self._doubled(bab).apply(self.derive1(cls, form, bab), cls, form, bab)

    def conjugate(self, root: str, form: str = "I", bab: int = 1) -> Paradigm:
        """A written root («ق و ل») straight to its paradigm."""
        return self.derive(self.classifier.classify(root), form, bab)

    def passive(self, cls: RootClass, form: str, active: Paradigm) -> Optional[Tuple[List[str], List[str]]]:
        """What the lab draws for the passive of a built paradigm: (māḍī 14, muḍāriʿ 14) or ``None``."""
        return self._lab_passive.cells(cls, form, active)


__all__ = ["Conjugator", "Endings", "FORMS", "FormIPassive", "LabPassive", "RootClass", "RootClassifier"]
