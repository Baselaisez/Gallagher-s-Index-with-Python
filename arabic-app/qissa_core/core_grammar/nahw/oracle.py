"""What a naḥw twin asks of an engine that has no twin yet — one narrow door (v372-OOP).

The reading gates (:mod:`.idafa`, :mod:`.shart`, :mod:`.taqdim`, :mod:`.nasikh`, :mod:`.nida`, :mod:`.zarf`) are pure readings of the
analyzer's rows. Five times they consult another engine of the page, and only through this protocol:

* ``noun(word)``          ``RootFinder.nounFromCorpus(word)``  — the lexicon's noun (its ``pos``), or None
* ``corpus_tense(word)``  ``RootFinder.fromCorpus(word).cell.tense`` — the tense of the corpus cell the word is, or None
* ``sifa_shape(i, w)``    ``DabtEngine.sifaShape(rows[i], w)``  — the word has an adjective's shape
* ``law_tamanni(i)``      ``InshaEngine.lawTamanni(rows, i)``   — the لَوْ at ``i`` is the wish, not a condition
* ``fused_jarr(s)``       ``SentenceAnalyzer.fusedJarr(s)``      — the letters are a jarr letter fused with its noun (فِيهِ، لَهُ)

Two failures are kept apart (the Qawāʿid twin uses the same two): :class:`EngineError` — the page's engine threw (a twin catches it
exactly where the page's ``try … catch`` stands); :class:`OracleMiss` — the record holds no answer: the twin asked what the page did not,
so it walked another road. Nothing catches an ``OracleMiss``.
"""

from __future__ import annotations

from typing import Any, Dict, Mapping, Optional, Protocol, Sequence, Set, Tuple


class EngineError(Exception):
    """An engine of the page threw while answering (the page's ``catch`` sees it)."""


class OracleMiss(Exception):
    """The record holds no answer for this question: the twin asked what the page did not."""


class GateOracle(Protocol):
    def noun(self, word: str) -> Optional[Mapping[str, Any]]: ...      # RootFinder.nounFromCorpus
    def corpus_tense(self, word: str) -> Tuple[bool, Optional[str]]: ...   # RootFinder.fromCorpus → (found, cell.tense)
    def sifa_shape(self, i: int, w: str) -> bool: ...                 # DabtEngine.sifaShape(rows[i], w)
    def law_tamanni(self, i: int) -> bool: ...                        # InshaEngine.lawTamanni(rows, i)
    def fused_jarr(self, s: str) -> bool: ...                         # SentenceAnalyzer.fusedJarr(s)


class RecordedOracle:
    """The page's answers for ONE sentence, as tools/gates_page372.js recorded them (``oracle`` of a dump line), held strictly."""

    def __init__(self, record: Optional[Mapping[str, Mapping[str, Any]]]) -> None:
        self._r = record or {}
        self.asked: Dict[str, int] = {}

    def _ask(self, label: str, key: str) -> Any:
        self.asked[label] = self.asked.get(label, 0) + 1
        ent = (self._r.get(label) or {}).get(key)
        if ent is None:
            raise OracleMiss(label + " " + key)
        if "err" in ent:
            raise EngineError(label + " " + key)
        return ent.get("v")

    def noun(self, word: str) -> Optional[Mapping[str, Any]]:
        return self._ask("nn", word)

    def corpus_tense(self, word: str) -> Tuple[bool, Optional[str]]:
        v = self._ask("fc", word)
        return (False, None) if v is None else (True, v.get("tense"))

    def sifa_shape(self, i: int, w: str) -> bool:
        return bool(self._ask("sifa", "%d|%s" % (i, w)))

    def law_tamanni(self, i: int) -> bool:
        return bool(self._ask("tam", str(i)))

    def fused_jarr(self, s: str) -> bool:
        return bool(self._ask("fj", s))


class GivenOracle:
    """Answers held in memory — for a caller that has them, and for the unit tests. Only what is given is known: an unknown word is
    not in the lexicon, no corpus cell, no adjective shape, no wish, no fused jarr letter."""

    def __init__(self, nouns: Optional[Mapping[str, str]] = None, tenses: Optional[Mapping[str, str]] = None, sifa: Sequence[int] = (),
                 tamanni: Sequence[int] = (), fused: Sequence[str] = ()) -> None:
        self._nouns: Dict[str, str] = dict(nouns or {})
        self._tenses: Dict[str, str] = dict(tenses or {})
        self._sifa: Set[int] = set(sifa)
        self._tam: Set[int] = set(tamanni)
        self._fused: Set[str] = set(fused)

    def noun(self, word: str) -> Optional[Mapping[str, Any]]:
        return {"pos": self._nouns[word]} if word in self._nouns else None

    def corpus_tense(self, word: str) -> Tuple[bool, Optional[str]]:
        return (True, self._tenses[word]) if word in self._tenses else (False, None)

    def sifa_shape(self, i: int, w: str) -> bool:
        return i in self._sifa

    def law_tamanni(self, i: int) -> bool:
        return i in self._tam

    def fused_jarr(self, s: str) -> bool:
        return s in self._fused
