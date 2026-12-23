"""The case twin's token oracle with four of its fields answered by twins (v373-TWIN, v380-OOP).

``CaseEngine.claim`` (nahw/case.py) reads, per token, the answers of the engines it consults (tools/case_page371.js records them as ``o``).
These have Python twins:

* ``nn``    ``RootFinder.nounFromCorpus`` of the word, the word without its joiner and the word before — :class:`~.noun_lexicon.NounLexicon`,
  in the record's own shape (``{pos, lemma, gloss: {en, tr} | None, plural}``);
* ``zarf``  ``TaalluqEngine.zarfBase328`` of the row — :class:`~.zarf.ZarfReader` ``base`` (``{base, hasPron, time?}``);
* ``endV``  ``TaalluqEngine.endVowel328`` of the row — ``ZarfReader.end_vowel``;
* ``mamnu`` (v380-OOP, given ``diptotes``) ``MamnuEngine.verdict`` of the word without its joiner — :class:`~.mamnu380.MamnuEngine`, as
  ``{sure, barred, mabni}``.

``TwinTokenOracle(o, row, lexicon, zarf, diptotes)`` is the record ``o`` with those answered by the twins (only where the record holds the field:
the page asks the ẓarf of no particle); every other field is the record's. ``compare()`` says where the twins and the record part.
"""

from __future__ import annotations

import re
from typing import Any, Dict, Iterator, List, Mapping, Optional

from .noun_lexicon import NounLexicon
from .text import js_str, nfc
from .zarf import ZarfReader


class _Nouns(Mapping):
    """``o.nn`` as a mapping that answers any word from the lexicon twin (the record's keys are the words it holds)."""

    def __init__(self, lexicon: NounLexicon, keys: List[str]) -> None:
        self._lx, self._keys = lexicon, keys

    def __getitem__(self, s: str) -> Optional[Dict[str, Any]]:
        h = self._lx.lookup(s)
        if h is None:
            return None
        g = h.gloss
        gl = {"en": js_str(g.get("en")), "tr": js_str(g.get("tr"))} if isinstance(g, Mapping) else (None if not g else {"en": "", "tr": ""})
        return {"pos": js_str(h.pos), "lemma": js_str(h.lemma), "gloss": gl, "plural": js_str(h.plural)}

    def get(self, s: str, default: Any = None) -> Any:
        return self[s]

    def __iter__(self) -> Iterator[str]:
        return iter(self._keys)

    def __len__(self) -> int:
        return len(self._keys)


class TwinTokenOracle(Mapping):
    """One token's oracle: ``nn``, ``zarf``, ``endV`` (and ``mamnu``) from the twins, the rest from the record."""

    TWINNED = ("nn", "zarf", "endV", "mamnu")

    def __init__(self, o: Mapping[str, Any], row: Mapping[str, Any], lexicon: NounLexicon, zarf: ZarfReader, diptotes: Optional[Any] = None) -> None:
        self._o, self._row, self._lx, self._zr = o or {}, row, lexicon, zarf
        self._mine: Dict[str, Any] = {}
        if "nn" in self._o:
            self._mine["nn"] = _Nouns(lexicon, list((self._o.get("nn") or {}).keys()))
        if "zarf" in self._o:
            z = zarf.base(row)
            self._mine["zarf"] = None if z is None else dict({"base": z.base, "hasPron": z.has_pron}, **({} if z.time is None else {"time": z.time}))
        if "endV" in self._o:
            self._mine["endV"] = zarf.end_vowel(row)
        if "mamnu" in self._o and diptotes is not None:
            v = diptotes.verdict(re.sub("^[وف]َ", "", nfc(js_str(row.get("w"))), count=1))
            self._mine["mamnu"] = None if v is None else {"sure": v.sure, "barred": v.barred, "mabni": v.mabni}

    def __getitem__(self, k: str) -> Any:
        return self._mine[k] if k in self._mine else self._o[k]

    def get(self, k: str, default: Any = None) -> Any:
        return self._mine[k] if k in self._mine else self._o.get(k, default)

    def __iter__(self) -> Iterator[str]:
        return iter(self._o)

    def __len__(self) -> int:
        return len(self._o)

    def compare(self) -> Dict[str, List[Any]]:
        """Where a twinned field and the record part: {field: [[key, record, twin], …]}."""
        out: Dict[str, List[Any]] = {}
        for k in ("zarf", "endV", "mamnu"):
            if k in self._mine and self._mine[k] != self._o.get(k):
                out.setdefault(k, []).append([k, self._o.get(k), self._mine[k]])
        if "nn" in self._mine:
            for s, v in (self._o.get("nn") or {}).items():
                mine = self._mine["nn"][s]
                if mine != v:
                    out.setdefault("nn", []).append([s, v, mine])
        return out
