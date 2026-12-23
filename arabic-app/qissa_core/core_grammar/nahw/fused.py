"""A jarr letter fused with its pronoun — ``SentenceAnalyzer.fusedJarr`` of prototype/reader.html (v373-TWIN).

The written word's letters (``core``) are ONE word of the closed classes (``SentenceAnalyzer.PARTICLES``: كَيْ is no kāf + yāʾ) or a jarr head
with an attached pronoun: the enclitic peeled from the end (``ENCLITICS``, longest first as the page lists them), the head read from
``JARR_HEAD`` (a final yāʾ also read as the maqṣūra: عَلَيْهِ → عَلَى); the heads in ``ZARF_HEAD`` (مَعَ، عِنْدَ، لَدَى) are ẓurūf — an ism,
manṣūb and muḍāf — not huruf, and the answer says so. The tables are the page's (``gate_tables.py``, generated from the page).

The reading gates ask it (``TaqdimEngine``'s fused jarr phrase); :class:`~.lexicon_oracle.LexiconGateOracle` answers the gates' ``fused_jarr``
from it. Held to the page by «v372-OOP — the reading gates' twins agree» (every recorded answer compared).
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Collection, Mapping, Optional, Sequence

from . import gate_tables as GT


@dataclass(frozen=True)
class Fused:
    head: str
    pron: str
    zarf: bool

    def as_page(self) -> Mapping[str, object]:
        return {"head": self.head, "pron": self.pron, "zarf": self.zarf}


class FusedJarr:
    """``SentenceAnalyzer.fusedJarr(core)``."""

    def __init__(self, particles: Optional[Collection[str]] = None, enclitics: Optional[Sequence[str]] = None,
                 jarr_head: Optional[Mapping[str, str]] = None, zarf_head: Optional[Collection[str]] = None) -> None:
        self.particles = frozenset(GT.FUSED_PARTICLES if particles is None else particles)
        self.enclitics = tuple(GT.FUSED_ENCLITICS if enclitics is None else enclitics)
        self.jarr_head = dict(GT.FUSED_JARR_HEAD if jarr_head is None else jarr_head)
        self.zarf_head = frozenset(GT.FUSED_ZARF_HEAD if zarf_head is None else zarf_head)

    def read(self, core: str) -> Optional[Fused]:
        core = core if isinstance(core, str) else ""
        if core in self.particles:
            return None
        for e in self.enclitics:
            if len(core) <= len(e) or not core.endswith(e):
                continue
            h = core[:-len(e)]
            h2 = re.sub("ي$", "ى", h, count=1)
            head = self.jarr_head.get(h) or self.jarr_head.get(h2)
            if head:
                return Fused(head, e, h in self.zarf_head or h2 in self.zarf_head)
        return None
