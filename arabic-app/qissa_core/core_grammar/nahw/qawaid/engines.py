"""The one narrow door to the other engines (v371-Q).

The page's checker reads the answers of other engines while it audits a sentence. The rules here never import those engines: they ask an
:class:`Engines` object, one per sentence. Two kinds of answer stand behind it:

* **a Python twin** where one exists — ``CaseEngine.claim`` (``nahw/case.py``) and ``SignEngine.classify`` (``nahw/sign.py``); the twins
  in turn take what THEY consult and is not twinned from the record (the case twin's token oracle; ``MamnuEngine.verdict``);
* **a recorded answer of the page** where there is no twin — the lexicon (``RootFinder.nounFromCorpus`` / ``nounIndex``), ``DabtEngine.lex``
  / ``articleOn``, ``IdafaEngine.chain`` / ``notChain334``, ``TaalluqEngine.zarfBase328``, ``ShartEngine.read``, ``Murib._shart``,
  ``TaqdimEngine.read``, ``NidaEngine.read``, ``NasikhGate.read``, ``LazimEngine.lazim``, ``Murib.doerSlot334``, ``Murib._decidePure``
  (the decision's rule and the analyzer's private marks on its copy of the rows) and ``SentenceAnalyzer.analyze`` of one word alone
  (``Qawaid368.aloneVerb``). ``tools/qawaid_page371.js`` records them call by call while the page audits the sentence.

Two failures are kept apart: :class:`EngineError` is the page's own engine throwing (the rules catch it exactly where the page's
``try … catch`` does); :class:`OracleMiss` is a question the page never asked — the twin walked another road — and nothing catches it.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Dict, FrozenSet, List, Mapping, Optional, Protocol, Sequence, Tuple

from ..case import CaseEngine, Laws, Row
from ..sign import SignClassifier
from .model import CaseClaim, Sentence


class EngineError(Exception):
    """An engine of the page threw while answering (the page's ``catch`` sees it)."""


class OracleMiss(Exception):
    """The record holds no answer for this question: the twin asked what the page did not."""


@dataclass(frozen=True)
class LexEntry:
    """``RootFinder.nounFromCorpus``: the lexicon's noun for a written word."""

    pos: str = ""
    lemma: str = ""


@dataclass(frozen=True)
class ZarfBase:
    """``TaalluqEngine.zarfBase328``."""

    has_pron: bool = False
    time: bool = False


@dataclass(frozen=True)
class Frame:
    """A condition frame (``ShartEngine.read``): the tool's key, the condition verb, the answer."""

    key: str = ""
    shart: Optional[int] = None
    jawab: Optional[int] = None


@dataclass(frozen=True)
class Fronting:
    """``TaqdimEngine.read``: a fronted member (kind «lajins»: the genus-lā and its ism)."""

    kind: str = ""
    ism: Optional[int] = None


@dataclass(frozen=True)
class NidaVerdict:
    """``NidaEngine.read`` on the vocative and the two words after it."""

    ok: bool = False
    reason: Optional[str] = None
    ruling: Optional[str] = None


@dataclass(frozen=True)
class SignClass:
    """``SignEngine.classify``: the row of the sign table a written word declines by."""

    cls: Optional[str] = None
    why: Optional[str] = None


@dataclass(frozen=True)
class Decision:
    """``Murib._decidePure``: the decision engine's rule per word, and the analyzer's private marks on its copy of the rows."""

    rules: Tuple[str, ...] = ()
    flags: Tuple[FrozenSet[str], ...] = ()

    def rule(self, i: int) -> str:
        return self.rules[i] if 0 <= i < len(self.rules) else ""

    def has(self, i: int, *names: str) -> bool:
        return 0 <= i < len(self.flags) and any(n in self.flags[i] for n in names)


class Engines(Protocol):
    """What the checker may ask about ONE sentence. Every method names the page function it stands for."""

    def claim(self, i: int) -> CaseClaim: ...                           # CaseEngine.claim(rows, i)            [twin: nahw/case.py]
    def sign_class(self, word: str, opt: Mapping[str, Any]) -> Optional[SignClass]: ...   # SignEngine.classify  [twin: nahw/sign.py]
    def noun(self, word: str) -> Optional[LexEntry]: ...                # RootFinder.nounFromCorpus            [record]
    def noun_index_has(self, letters: str) -> bool: ...                 # RootFinder.nounIndex().has           [record]
    def lex(self, word: str) -> bool: ...                               # DabtEngine.lex                       [record]
    def article_on(self, word: str) -> bool: ...                        # DabtEngine.articleOn                 [record]
    def idafa_chains(self) -> List[Tuple[int, int]]: ...                # IdafaEngine.chain                    [record]
    def not_chain(self, i: int) -> bool: ...                            # IdafaEngine.notChain334              [record]
    def zarf_base(self, i: int) -> Optional[ZarfBase]: ...              # TaalluqEngine.zarfBase328            [record]
    def shart_frames(self) -> List[Frame]: ...                          # ShartEngine.read                     [record]
    def murib_shart(self) -> List[Frame]: ...                           # Murib._shart                         [record]
    def taqdim(self) -> List[Fronting]: ...                             # TaqdimEngine.read                    [record]
    def nida(self, text: str) -> Optional[NidaVerdict]: ...             # NidaEngine.read                      [record]
    def nasikh(self, i: int) -> bool: ...                               # NasikhGate.read(rows, i).nasikh      [record]
    def lazim(self, lemma: str, root: str) -> bool: ...                 # LazimEngine.lazim(lemma, null, root) [record]
    def doer_slot(self, v: int, j: int) -> bool: ...                    # Murib.doerSlot334                    [record]
    def decision(self) -> Decision: ...                                 # Murib._decidePure                    [record]
    def alone_verb(self, word: str) -> bool: ...                        # Qawaid368.aloneVerb → SentenceAnalyzer.analyze [record]


class RecordedEngines:
    """:class:`Engines` for one sentence of a dump of ``tools/qawaid_page371.js``: the twins where they exist, the record elsewhere.

    ``record`` is the sentence's JSON line: ``rows``, ``o`` (the case twin's token oracle), ``log`` (the answers the page's audit
    consulted, by engine and key) and ``nidx`` (the noun index by letters). ``laws`` are the two closed lists of the dump's head.
    """

    def __init__(self, record: Mapping[str, Any], laws: Laws, case: Optional[CaseEngine] = None, sign: Optional[SignClassifier] = None) -> None:
        self._rec = record
        self._log: Mapping[str, Mapping[str, Any]] = record.get("log") or {}
        self._rows = [Row(r) for r in record.get("rows") or []]
        self._o: Sequence[Mapping[str, Any]] = record.get("o") or []
        self._case = case or CaseEngine(laws)
        self._sign = sign or SignClassifier(laws.mabni)
        self._claims: Dict[int, CaseClaim] = {}
        self.sign_differs: List[Dict[str, Any]] = []   # where the sign twin and the page's own answer part (the agreement tool reads it)
        self.asked: Dict[str, int] = {}

    # -- the record ---------------------------------------------------------------------------------------------------------------
    def _ask(self, label: str, key: str) -> Any:
        self.asked[label] = self.asked.get(label, 0) + 1
        ent = (self._log.get(label) or {}).get(key)
        if ent is None:
            raise OracleMiss(label + " " + key)
        if "err" in ent:
            raise EngineError(label + " " + key)
        return ent.get("v")

    # -- the twins ----------------------------------------------------------------------------------------------------------------
    def claim(self, i: int) -> CaseClaim:
        if i not in self._claims:
            if not 0 <= i < len(self._rows):
                self._claims[i] = CaseClaim(None)
            else:
                c = self._case.claim(self._rows, i, self._o[i] or {}, self._o)
                self._claims[i] = CaseClaim(c.k if c else None)
        return self._claims[i]

    def sign_class(self, word: str, opt: Mapping[str, Any]) -> Optional[SignClass]:
        v = self._ask("sign", word + "|" + json.dumps(dict(opt), ensure_ascii=False, separators=(",", ":")))
        mine = self._sign.classify(word, dict(opt), v.get("mv") or {})
        if mine != v.get("c"):
            self.sign_differs.append({"w": word, "opt": dict(opt), "page": v.get("c"), "py": mine})
        return SignClass(mine.get("cls"), mine.get("why")) if mine else None

    # -- the recorded engines -----------------------------------------------------------------------------------------------------
    def noun(self, word: str) -> Optional[LexEntry]:
        v = self._ask("nn", word)
        return LexEntry(v.get("pos") or "", v.get("lemma") or "") if v else None

    def noun_index_has(self, letters: str) -> bool:
        self.asked["nidx"] = self.asked.get("nidx", 0) + 1
        v = (self._rec.get("nidx") or {}).get(letters)
        if v is None:
            raise OracleMiss("nidx " + letters)
        if isinstance(v, dict):
            raise EngineError("nidx " + letters)
        return bool(v)

    def lex(self, word: str) -> bool:
        return bool(self._ask("lex", word))

    def article_on(self, word: str) -> bool:
        return bool(self._ask("art", word))

    def idafa_chains(self) -> List[Tuple[int, int]]:
        return [(c.get("from"), c.get("to")) for c in self._ask("chain", "")]

    def not_chain(self, i: int) -> bool:
        return bool(self._ask("notChain", str(i)))

    def zarf_base(self, i: int) -> Optional[ZarfBase]:
        v = self._ask("zarf", str(i))
        return ZarfBase(bool(v.get("hasPron")), bool(v.get("time"))) if v else None

    @staticmethod
    def _frames(v: Any) -> List[Frame]:
        return [Frame(str(f.get("key") or ""), f.get("shart"), f.get("jawab")) for f in v or []]

    def shart_frames(self) -> List[Frame]:
        return self._frames(self._ask("shart", ""))

    def murib_shart(self) -> List[Frame]:
        return self._frames(self._ask("mshart", ""))

    def taqdim(self) -> List[Fronting]:
        return [Fronting(str(f.get("kind") or ""), f.get("ism")) for f in self._ask("taqdim", "") or []]

    def nida(self, text: str) -> Optional[NidaVerdict]:
        v = self._ask("nida", text)
        return NidaVerdict(bool(v.get("ok")), v.get("reason"), v.get("ruling")) if v else None

    def nasikh(self, i: int) -> bool:
        return bool(self._ask("nasikh", str(i)))

    def lazim(self, lemma: str, root: str) -> bool:
        return bool(self._ask("lazim", lemma + "|" + (root or "")))

    def doer_slot(self, v: int, j: int) -> bool:
        return bool(self._ask("doer", "%d,%d" % (v, j)))

    def decision(self) -> Decision:
        v = self._ask("pure", "")
        return Decision(tuple(v.get("rule") or ()), tuple(frozenset(f) for f in (v.get("flags") or ())))

    def alone_verb(self, word: str) -> bool:
        return bool(self._ask("alone", word))


class GivenEngines:
    """:class:`Engines` from answers held in memory — for a caller that has them already, and for the unit tests.

    Only what is given is known: an unknown claim is silence, an unknown word is not in the lexicon, there is no chain, no frame, no
    fronting; a sign class or a vocative ruling that was not given is None. Nothing here reads the page.
    """

    def __init__(self, claims: Optional[Mapping[int, str]] = None, nouns: Optional[Mapping[str, LexEntry]] = None,
                 chains: Sequence[Tuple[int, int]] = (), not_chain: Sequence[int] = (), frames: Sequence[Frame] = (),
                 fronting: Sequence[Fronting] = (), nida: Optional[Mapping[str, NidaVerdict]] = None, nasikh: Sequence[int] = (),
                 lazim: Sequence[str] = (), doer_slots: Sequence[Tuple[int, int]] = (), signs: Optional[Mapping[str, SignClass]] = None,
                 decision: Optional[Decision] = None, verbs_alone: Sequence[str] = (), zarf: Optional[Mapping[int, ZarfBase]] = None,
                 lexicon_words: Sequence[str] = (), articles: Optional[Sequence[str]] = None) -> None:
        self._claims, self._nouns, self._chains, self._not_chain = dict(claims or {}), dict(nouns or {}), list(chains), set(not_chain)
        self._frames, self._fronting, self._nida, self._nasikh = list(frames), list(fronting), dict(nida or {}), set(nasikh)
        self._lazim, self._doer, self._signs, self._decision = set(lazim), set(doer_slots), dict(signs or {}), decision or Decision()
        self._alone, self._zarf, self._lex, self._articles = set(verbs_alone), dict(zarf or {}), set(lexicon_words), articles

    def claim(self, i: int) -> CaseClaim:
        return CaseClaim(self._claims.get(i))

    def sign_class(self, word: str, opt: Mapping[str, Any]) -> Optional[SignClass]:
        return self._signs.get(word)

    def noun(self, word: str) -> Optional[LexEntry]:
        return self._nouns.get(word)

    def noun_index_has(self, letters: str) -> bool:
        return letters in self._lex

    def lex(self, word: str) -> bool:
        return word in self._lex

    def article_on(self, word: str) -> bool:
        return True if self._articles is None else word in self._articles

    def idafa_chains(self) -> List[Tuple[int, int]]:
        return list(self._chains)

    def not_chain(self, i: int) -> bool:
        return i in self._not_chain

    def zarf_base(self, i: int) -> Optional[ZarfBase]:
        return self._zarf.get(i)

    def shart_frames(self) -> List[Frame]:
        return list(self._frames)

    def murib_shart(self) -> List[Frame]:
        return list(self._frames)

    def taqdim(self) -> List[Fronting]:
        return list(self._fronting)

    def nida(self, text: str) -> Optional[NidaVerdict]:
        return self._nida.get(text)

    def nasikh(self, i: int) -> bool:
        return i in self._nasikh

    def lazim(self, lemma: str, root: str) -> bool:
        return lemma in self._lazim

    def doer_slot(self, v: int, j: int) -> bool:
        return (v, j) in self._doer

    def decision(self) -> Decision:
        return self._decision

    def alone_verb(self, word: str) -> bool:
        return word in self._alone


def sentence_of(record: Mapping[str, Any]) -> Sentence:
    """The typed sentence of a dump line."""
    return Sentence.from_rows(record.get("rows") or [], str(record.get("text") or ""))
