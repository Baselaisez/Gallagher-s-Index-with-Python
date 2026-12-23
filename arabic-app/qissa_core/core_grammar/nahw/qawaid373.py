"""Rules from the books, round 2 (v373-TWIN) — the twin of reader.html's ``Qawaid373``.

The same contract as :mod:`.qawaid372`: the rules run after it on the vowelling engine's reading of a sentence (``DabtEngine.decide``'s
``out``, where the iʿrāb card reads it — ``Murib._decide`` / ``_decidePure``), and only on a word that reading left WITHOUT an office (its
rule «mabni» or empty). Switches: ``on`` (all), ``a1`` (the rule) — the page's ``Qawaid373.on`` / ``Qawaid373.offA1``.

* **A1 the relative after «أَمَّا»** — «وَهُوَ حرف شَرط وتفصيل وتوكيد … ويفصل بَين أما وَبَين الْفَاء بِوَاحِد من أُمُور سِتَّة أَحدهَا الْمُبْتَدَأ كالآيات
  السَّابِقَة {فَأَما الَّذين آمنُوا فيعلمون}» (Mughnī l. 554, 571; research/sources/mughni-al-labib-src.txt); the TRAIN statements on
  «فَأَمَّا مَنْ أَعْطَى» (Ibn Khālawayh p. 107 «حرف شرط وهو رفعٌ بالابتداء») and «فَأَمَّا مَنْ ثَقُلَتْ مَوَازِينُهُ» (p. 159; al-Naḥḥās p. 1392). A relative or
  conditional noun (مَنْ، مَا، الَّذِي and its family; the analyzer's ``pk`` man / ma / mawsul) right after the analyzer's «amma» — never إِمَّا
  («imma»), and where the particle is vowelled its mīm doubled (أَمَا the opener is another word) — with its office open, and no conditional
  noun's frame at it (``ShartIsmEngine.frameAt``: a مَنْ with its answer in sight is already the line's «اسْمُ شَرْطٍ … مُبْتَدَأٌ»), is the
  mubtadaʾ. ShartIsmEngine has no twin: its answer is handed in (``framed(i)``, recorded by tools/qawaid_page373.js). Measured and narrowed:
  «مَا» was dropped (MaEngine's line already names its seat) and so was the framed مَنْ (the tier fell from likely to open).

Rows and outs are plain dicts as the page holds them (``w``, ``kind``, ``pk``, ``afterJarr``, ``fusedJarr``; ``rule``). ``tests/test_qawaid373.py``
holds the page's record (``fixtures/qawaid373_page.json``, written by ``tools/qawaid_page373.js``); the smoke check «v373-TWIN — Qawaid373»
replays the whole set.
"""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, List, Mapping, Optional

from .qawaid372 import is_open
from .text import letters

REL = re.compile("^(من|الذي|التي|الذين|اللذان|اللذين|اللتان|اللتين|اللاتي|اللائي|اللواتي)$")
_MARK = re.compile("[\u064b-\u0652]")
_DOUBLED_MIM = re.compile("م\u0651|م\u064e\u0651")


@dataclass(frozen=True)
class Renaming:
    """One word the rules gave an office: its index, the office, the rule's name."""

    i: int
    rule: str
    by: str


@dataclass
class Qawaid373:
    """The rules of round 2, each with its switch."""

    on: bool = True
    a1: bool = True
    renamed: List[Renaming] = field(default_factory=list)

    def apply(self, rows: List[Dict[str, Any]], out: List[Dict[str, Any]], framed: Optional[Callable[[int], bool]] = None) -> List[Dict[str, Any]]:
        """The rules on ``out`` (changed in place, as the page changes decide's out, and returned). ``framed(i)``: the page's
        ``!!ShartIsmEngine.frameAt(rows, i)`` (asked only where A1 would otherwise rename)."""
        if not self.on:
            return out
        if self.a1:
            self.amma(rows, out, framed or (lambda i: False))
        return out

    def amma(self, rows: List[Mapping[str, Any]], out: List[Dict[str, Any]], framed: Callable[[int], bool]) -> None:
        for i, r in enumerate(rows):
            o = out[i] if i < len(out) else None
            p = rows[i - 1] if i > 0 else None
            if not p or not o or not is_open(o):
                continue
            if str(p.get("kind") or "") != "particle" or str(p.get("pk") or "") != "amma":
                continue
            pw = unicodedata.normalize("NFC", str(p.get("w") or ""))
            if _MARK.search(pw) and not _DOUBLED_MIM.search(pw):
                continue
            if not str(r.get("kind") or "").startswith("noun") or r.get("afterJarr") or r.get("fusedJarr"):
                continue
            if not re.match("^(man|mawsul)$", str(r.get("pk") or "")):
                continue
            if not REL.match(letters(str(r.get("w") or ""))):   # the page's stripAr (the waṣl alif plain), not Istilah's bare
                continue
            if framed(i):
                continue
            o["rule"], o["q373"] = "mubtada", "A1"
            self.renamed.append(Renaming(i, "mubtada", "A1"))
