"""Taqdīm and taʾkhīr at the head of a sentence — ``TaqdimEngine.read`` of prototype/reader.html (v372-OOP).

``TaqdimReader(tables).read(rows, oracle)`` answers what the page's ``TaqdimEngine.read(rows)`` answers, reading only the first three words:

* ``lajins`` — لَا + a bare fatḥa-final noun right after it: the genus-lā (its ism at ``ism``; ``kh`` the first fused jarr phrase after it,
  the khabar; ``order`` the lā made void when that khabar is fronted — لَا فِيهَا غَوْلٌ);
* ``maful-muqaddam`` — the OBJECT before its verb (إِيَّاكَ نَعْبُدُ، زَيْدًا عَرَفْتُ): the iyyā family, or a noun in fatḥatān, the verb DIRECTLY
  after it (adjacency keeps the claim exact: two words off it may be a ḥāl, a tamyīz, a ẓarf); ``order`` «mostly takhṣīṣ, not always»;
* ``khabar-muqaddam`` — a fused jarr / ẓarf phrase standing before its indefinite marfūʿ noun, at the head or after only لَا / particles:
  obligatory (``wajib``), with the four faces of fronting (``wujuh``) and, after لَا, the lā made void.

**What it consults** (through :class:`~.oracle.GateOracle`): ``SentenceAnalyzer.fusedJarr`` on a word's letters — on both spellings, the
joining letter off and on (the page: «the joining-letter strip eats فِيهَا's own fa»). ``TaqdimEngine.DOC`` is a table (``gate_tables.py``).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, List, Mapping, Optional, Sequence, Tuple

from . import gate_tables as GT
from .oracle import GateOracle
from .text import letters, nfc, sub1, t

Row = Mapping[str, Any]


@dataclass(frozen=True)
class Fronting:
    """One fronting the head of the sentence shows. ``places`` are the row indices the page names (la, ism, kh, mf, v, mb)."""

    kind: str
    places: Tuple[Tuple[str, Any], ...]
    doctrine: str
    order: Optional[str] = None
    wujuh: Tuple[str, ...] = field(default=())

    def get(self, k: str, default: Any = None) -> Any:
        return dict(self.places).get(k, default)

    @property
    def ism(self) -> Optional[int]:
        return self.get("ism")

    def as_page(self) -> Mapping[str, Any]:
        o = {"kind": self.kind, **dict(self.places), "doctrine": self.doctrine, "order": self.order}
        if self.kind == "khabar-muqaddam":
            o["wujuh"] = list(self.wujuh)
        return o


class TaqdimReader:
    def __init__(self, doc: Optional[Mapping[str, Any]] = None) -> None:
        self.doc = GT.TAQDIM_DOC if doc is None else doc

    @staticmethod
    def _bare(w: Any) -> str:
        return sub1("^[وف]", "", letters(w or ""))

    def read(self, rows: Sequence[Row], oracle: GateOracle) -> List[Fronting]:
        """``TaqdimEngine.read(rows)``."""
        bare = self._bare

        def fused(w: Any) -> bool:
            return oracle.fused_jarr(letters(w or "")) or oracle.fused_jarr(bare(w))

        out: List[Fronting] = []
        n = len(rows)
        for i in range(min(n, 3)):
            r = rows[i]
            if not r:
                continue
            b = bare(r.get("w"))
            nx = rows[i + 1] if i + 1 < n else None
            # (2) la + a bare fatha-final noun directly after: the jins frame
            if b == "لا" and nx and nx.get("kind") == "noun" and t("َ$", nfc(nx.get("w") or "")) and not t("[ًٌٍ]", nfc(nx.get("w") or "")):
                kh = -1
                for j in range(i + 2, n):
                    if fused(rows[j].get("w")):
                        kh = j
                        break
                out.append(Fronting("lajins", (("la", i), ("ism", i + 1), ("kh", kh)), "lajins", "mulgha"))
                continue
            # (3) the OBJECT fronted before its verb (stripAr keeps the hamza SEAT: إِيَّاكَ bares to «إياك»)
            iyya = t("^[أإا]يا", bare(r.get("w")))
            mansub_tanwin = r.get("kind") == "noun" and t("ً", nfc(r.get("w") or ""))
            if (iyya or mansub_tanwin) and nx and nx.get("kind") == "verb":
                out.append(Fronting("maful-muqaddam", (("mf", i), ("v", i + 1)), "maful", "ihtimam"))
                continue
            # (1) a fused jarr/zarf phrase standing BEFORE its indefinite marfuʿ noun — at the head, or with only la / a joining letter before it
            if not fused(r.get("w")):
                continue
            before = rows[:i]
            if not all(bare(x.get("w")) == "لا" or (x.get("kind") or "") == "particle" for x in before):
                continue
            mb = -1
            for j in range(i + 1, n):
                if rows[j].get("kind") == "noun" and t("ٌ", nfc(rows[j].get("w") or "")):
                    mb = j
                    break
            if mb < 0:
                continue
            la = any(bare(x.get("w")) == "لا" for x in before)
            out.append(Fronting("khabar-muqaddam", (("kh", i), ("mb", mb), ("la", la), ("wajib", True)), "wajib",
                                "mulgha" if la else None, ("qasr", "tanbih", "tafaul", "tashwiq")))
        return out
