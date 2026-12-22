"""Recognising the Qurʾān in a book's examples (v373-RULE), by the wall helpers of v372-DATA.

``tools/eval/iarab372_common.py`` holds the verses the project already reads (``quran()``: the role corpus' train, dev and retired sūras),
the muṣḥaf skeleton (``skel``) and the locked ḥadīth test is known by hash only (``tools/ml/ft_iarab372.locked_hit``). Those helpers
are used as they are: no locked file is opened, no verse is stored — a record keeps the book's own words and the reference.
"""

from __future__ import annotations

import importlib.util
import sys
from functools import lru_cache
from pathlib import Path
from types import ModuleType
from typing import Dict, List, Optional, Sequence, Set, Tuple

ROOT = Path(__file__).resolve().parents[2]


def _load(rel: str) -> ModuleType:
    p = ROOT / rel
    if str(p.parent) not in sys.path:
        sys.path.append(str(p.parent))
    if p.stem in sys.modules:
        return sys.modules[p.stem]
    spec = importlib.util.spec_from_file_location(p.stem, p)
    mod = importlib.util.module_from_spec(spec)   # type: ignore[arg-type]
    sys.modules[p.stem] = mod
    spec.loader.exec_module(mod)   # type: ignore[union-attr]
    return mod


class QuranIndex:
    """Three words in a row (two, when they are the whole citation) → the verse."""

    def __init__(self) -> None:
        self.ic = _load("tools/eval/iarab372_common.py")
        verses, self.tier, _ = self.ic.quran()
        import json
        sp = json.loads((ROOT / "content/eval/roles_split.json").read_text(encoding="utf-8"))
        self.vowel_locked: Set[int] = {int(x) for x in sp["vowel_locked"]}
        self.by3: Dict[Tuple[str, ...], List[Tuple[int, int]]] = {}
        self.by2: Dict[Tuple[str, ...], List[Tuple[int, int]]] = {}
        for ref, v in verses.items():
            k = [self.ic.skel(x) for x in v["w"]]
            k = [x for x in k if x]
            for i in range(len(k) - 2):
                self.by3.setdefault(tuple(k[i:i + 3]), []).append(ref)
            for i in range(len(k) - 1):
                self.by2.setdefault(tuple(k[i:i + 2]), []).append(ref)

    def find(self, text: str, marked: bool = False) -> Optional[Tuple[int, int]]:
        """The verse a citation is cut from; ``marked`` = the book itself brackets it as a verse (two words are then enough)."""
        k = [x for x in (self.ic.skel(w) for w in text.split()) if x]
        votes: Dict[Tuple[int, int], int] = {}
        for i in range(len(k) - 2):
            for r in set(self.by3.get(tuple(k[i:i + 3]), ())):
                votes[r] = votes.get(r, 0) + 1
        if votes:
            best = max(votes.items(), key=lambda x: (x[1], -x[0][0], -x[0][1]))
            if marked or best[1] >= min(2, len(k) - 2) and len(k) >= 4:
                return best[0]
        if marked and len(k) == 2:
            r = self.by2.get(tuple(k))
            if r and len(set(r)) == 1:
                return r[0]
        return None

    def usable(self, ref: Tuple[int, int]) -> bool:
        """Whether a verse may be a probe: no dev or retired sūra, none of the vowel-locked ones."""
        return self.tier.get(ref[0]) == "train" and ref[0] not in self.vowel_locked


@lru_cache(maxsize=1)
def quran_index() -> QuranIndex:
    return QuranIndex()


def locked_hit(words: Sequence[str]) -> bool:
    """Whether five words in a row belong to the LOCKED ḥadīth test (asked by hash; the file is never opened)."""
    return bool(_load("tools/ml/ft_iarab372.py").locked_hit(list(words)))
