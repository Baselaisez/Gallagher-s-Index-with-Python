"""The vowelling decision — one sentence, one decision (v372-ENG; the page: the outermost ``DabtEngine.decide``).

``DabtEngine.decide`` reads a sentence's rows and gives every word its ending, its rule (the office: fāʿil, mafʿūl, muḍāf ilayh …) and
its head. The page's reading writes working notes into the rows it reads, and a later reading read them: asked twice, it could answer
otherwise. Since v372 the ANSWER is one, and this module is the typed twin of that contract:

* a sentence's decision is its first reading; asked again — on the same rows or on a copy of them — it is THAT answer;
* the rows go on as they always did: until they stand still, each later call still reads the sentence once and throws that reading's
  answer away (the notes settle, a verb is re-read as the noun it is), so every engine that reads a row finds it as it found it before;
  once a reading changes no field of any row, nothing more is read;
* where something else has changed a row since, the sentence is decided once more from the rows as they are, and that answer serves
  every caller after it.

What is twinned and what is not (said plainly): :class:`DecisionKeeper` is the whole of that contract, and :class:`Decision` /
:class:`DecidedWord` the typed answer. ONE READING of a sentence — the body of ``DabtEngine.decide``, some 4,400 lines that consult the
lexicon and forty engines — is NOT ported: it is a :class:`Reading` handed in. The agreement check replays the page's own readings
(:class:`RecordedReading`, strict: a state the page never read is an error, never a guess) and compares answer, rows and counts call by
call (tools/decide_page372.js → tools/decide_agree.py; the check «v372-ENG — the decision's twins agree»). The judges inside the
reading are twinned one by one beside this module; the first is :mod:`.nasikh` (kāna's family: deficient or complete).
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, List, Mapping, Optional, Protocol, Sequence, Tuple

Snapshot = Dict[str, str]          # one row as the page compares it: field → «typeof:value», or the JSON of an object


@dataclass(frozen=True)
class DecidedWord:
    """One word of the answer: ``k`` the case or build the ending shows (raf / nasb / jarr / jazm / keep / cell …), ``rule`` the office or
    the rule that gave it (fail, maful, mudafIlayh, mubtada, kanaIsm …), ``head`` the word it hangs on."""

    k: Optional[str] = None
    rule: Optional[str] = None
    head: Optional[int] = None
    extra: Tuple[Tuple[str, str], ...] = ()

    @staticmethod
    def of(o: Optional[Mapping[str, Any]]) -> Optional["DecidedWord"]:
        if o is None:
            return None
        rest = tuple(sorted((k, json.dumps(v, ensure_ascii=False, sort_keys=True)) for k, v in o.items() if k not in ("k", "rule", "head")))
        h = o.get("head")
        return DecidedWord(o.get("k"), o.get("rule"), h if isinstance(h, int) else None, rest)


@dataclass(frozen=True)
class Decision:
    """The answer for a sentence: a word each, and the page's own JSON kept whole (``raw``) so nothing is lost in the typing."""

    words: Tuple[Optional[DecidedWord], ...]
    raw: str

    @staticmethod
    def parse(raw: str) -> "Decision":
        d = json.loads(raw) if raw else {}
        return Decision(tuple(DecidedWord.of(o) for o in (d.get("out") or [])), raw)

    def rule(self, i: int) -> str:
        w = self.words[i] if 0 <= i < len(self.words) else None
        return (w.rule if w else None) or ""


class DecisionRow:
    """A row as the decision sees it: its fields (a snapshot) and, under it, the record of the decision that left it so. A copy carries the
    record with it — the page keeps it on the row under a symbol key, which ``{ ...row }`` copies."""

    __slots__ = ("fields", "record")

    def __init__(self, fields: Mapping[str, str], record: Optional["_Record"] = None) -> None:
        self.fields: Snapshot = dict(fields)
        self.record = record

    def copy(self) -> "DecisionRow":
        return DecisionRow(self.fields, self.record)


@dataclass
class _Kept:
    answer: str
    n: int


@dataclass
class _Record:
    kept: _Kept
    i: int
    post: Snapshot
    still: bool


class Reading(Protocol):
    """One reading of a sentence: returns its answer (the page's JSON) and leaves the rows as that reading leaves them."""

    def __call__(self, rows: List[DecisionRow]) -> str: ...


class ReadingMiss(KeyError):
    """A state of the rows the page never read: the recorded reading has no answer for it (never caught, never guessed)."""


class RecordedReading:
    """The page's own readings, replayed: (rows before) → (answer, rows after)."""

    def __init__(self, passes: Sequence[Tuple[Sequence[Snapshot], str, Sequence[Snapshot]]]) -> None:
        self._by: Dict[str, Tuple[str, List[Snapshot]]] = {}
        for before, answer, after in passes:
            self._by[self.key(before)] = (answer, [dict(s) for s in after])

    @staticmethod
    def key(rows: Sequence[Mapping[str, str]]) -> str:
        return json.dumps([sorted(r.items()) for r in rows], ensure_ascii=False)

    def __call__(self, rows: List[DecisionRow]) -> str:
        hit = self._by.get(self.key([r.fields for r in rows]))
        if hit is None:
            raise ReadingMiss("the page never read the rows in this state")
        answer, after = hit
        for r, s in zip(rows, after):
            r.fields = dict(s)
        return answer


@dataclass
class Counts:
    kept: int = 0
    fresh: int = 0
    redo: int = 0
    passes: int = 0
    foreign: Dict[str, int] = field(default_factory=dict)


class DecisionKeeper:
    """One sentence, one decision — the contract of the page's outermost ``DabtEngine.decide``."""

    def __init__(self, reading: Callable[[List[DecisionRow]], str]) -> None:
        self.reading = reading
        self.counts = Counts()

    def decide(self, rows: List[DecisionRow]) -> str:
        """The page's JSON of the answer (``Decision.parse`` types it)."""
        c = self.counts
        prev = [dict(r.fields) for r in rows]
        recs = [r.record for r in rows]
        k0 = recs[0].kept if recs and recs[0] is not None else None
        kept: Optional[_Kept] = None
        if k0 is not None and k0.n == len(rows) and all(x is not None and x.kept is k0 and x.i == i and x.post == prev[i] for i, x in enumerate(recs)):
            if recs[0].still:           # the rows stand as the decision left them, and they stand still: nothing is read
                c.kept += 1
                return k0.answer
            kept = k0                   # the same decision, its rows not yet still: read once more, for the rows alone
        elif any(x is not None for x in recs):
            c.redo += 1
            for i, x in enumerate(recs):
                if x is not None:
                    for f in set(prev[i]) | set(x.post):
                        if prev[i].get(f) != x.post.get(f):
                            c.foreign[f] = c.foreign.get(f, 0) + 1
        else:
            c.fresh += 1
        answer = self.reading(rows)
        c.passes += 1
        now = [dict(r.fields) for r in rows]
        still = now == prev
        if kept is not None:
            c.kept += 1                 # that reading's answer is thrown away
        else:
            kept = _Kept(answer, len(rows))
        for i, r in enumerate(rows):
            r.record = _Record(kept, i, now[i], still)
        return kept.answer

    def decision(self, rows: List[DecisionRow]) -> Decision:
        return Decision.parse(self.decide(rows))


__all__ = ["Counts", "DecidedWord", "Decision", "DecisionKeeper", "DecisionRow", "Reading", "ReadingMiss", "RecordedReading"]
