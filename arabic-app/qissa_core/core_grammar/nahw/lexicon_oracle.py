"""The gates' outside questions with the lexicon and the fused jarr letter answered by their twins (v373-TWIN).

:class:`~.oracle.GateOracle` has five questions; the first — ``RootFinder.nounFromCorpus`` — now has a Python twin
(:class:`~.noun_lexicon.NounLexicon`). ``LexiconGateOracle(inner, lexicon)`` answers ``noun`` from the twin, exactly as the page's record
wrote it (``{pos: e.pos || ''}`` or None), and hands the other four to ``inner`` (a recorded or given oracle). So a gate's agreement run
no longer reads the lexicon from the page's record: ``inner.asked`` shows it was never consulted for a noun. Given a ``fused``
(:class:`~.fused.FusedJarr`), ``fused_jarr`` — ``!!SentenceAnalyzer.fusedJarr(s)``, the record's largest — is the twin's too.
"""

from __future__ import annotations

from typing import Any, Dict, Mapping, Optional, Tuple

from .fused import FusedJarr
from .noun_lexicon import NounLexicon
from .oracle import GateOracle
from .text import js_str


class LexiconGateOracle:
    """A :class:`~.oracle.GateOracle` whose lexicon is the twin's; the rest is ``inner``'s."""

    def __init__(self, inner: GateOracle, lexicon: NounLexicon, fused: Optional[FusedJarr] = None) -> None:
        self.inner, self.lexicon, self.fused = inner, lexicon, fused
        self.asked: Dict[str, int] = {}

    def noun(self, word: str) -> Optional[Mapping[str, Any]]:
        self.asked["nn"] = self.asked.get("nn", 0) + 1
        hit = self.lexicon.lookup(word)
        return {"pos": js_str(hit.pos)} if hit is not None else None

    def corpus_tense(self, word: str) -> Tuple[bool, Optional[str]]:
        return self.inner.corpus_tense(word)

    def sifa_shape(self, i: int, w: str) -> bool:
        return self.inner.sifa_shape(i, w)

    def law_tamanni(self, i: int) -> bool:
        return self.inner.law_tamanni(i)

    def fused_jarr(self, s: str) -> bool:
        if self.fused is None:
            return self.inner.fused_jarr(s)
        self.asked["fj"] = self.asked.get("fj", 0) + 1
        return self.fused.read(s) is not None
