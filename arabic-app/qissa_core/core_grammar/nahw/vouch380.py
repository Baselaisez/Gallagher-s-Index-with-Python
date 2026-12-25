"""«Do the shelf's paradigms know this word as a verb?» — ``MamnuEngine.verbVouch`` of prototype/reader.html (v380-OOP).

The one outside question of the diptote's twin (nahw/mamnu380.py): a name on يَفْعُل / تَفْعِل whose root the lexicon does not give is SURELY on a
verb's measure only when a paradigm holds it (يَزِيدُ is زَادَ's muḍāriʿ; يَقِين is no verb's, its yāʾ is its own). «كأحمد ويزيد فإن كلا من الهمزة والياء
يدل على معنى في الفعل وهو التكلم والغيبة» (Ibn ʿAqīl 3:333). The page asks the verb index twice: the word on a ḍamma, as the muḍāriʿ stands in rafʿ, then
the word as written. ``VerbVouch(verbs)`` asks the same of the index's twin (:class:`~..sarf.corpus_index.VerbIndex`, or anything with its ``lookup``).
"""

from __future__ import annotations

import re
from typing import Any, Dict

from .text import js_str


class VerbVouch:
    """``vouch(word)`` for :class:`~.mamnu380.MamnuEngine`."""

    def __init__(self, verbs: Any) -> None:
        self._verbs = verbs
        self._seen: Dict[str, bool] = {}

    def __call__(self, word: Any) -> bool:
        s = js_str(word)
        if s not in self._seen:
            hit = self._verbs.lookup(re.sub("[\u064b-\u0650\u0652]$", "", s) + "\u064f")
            if hit is None or not hit.root or not hit.cell:
                hit = self._verbs.lookup(s)
            self._seen[s] = bool(hit is not None and hit.root)
        return self._seen[s]


__all__ = ["VerbVouch"]
