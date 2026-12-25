"""The checker's typed inputs and outputs (v371-Q): the word, the sentence, the case claim, the finding, the audit.

The input is the page's analyzer rows (``SentenceAnalyzer.analyze``), read into frozen dataclasses. A field the page leaves undefined is
``None`` here; the raw row is kept beside the typed word because the case twin (``nahw/case.py``) reads the row as the page made it.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Dict, FrozenSet, List, Mapping, Optional, Sequence, Tuple


@dataclass(frozen=True)
class Cell:
    """The paradigm cell the analyzer matched (``row.cell`` / ``row.__cell``)."""

    tense: str = ""
    form: str = ""
    i: Optional[int] = None
    person: Optional[int] = None

    @property
    def mazi(self) -> bool:
        return "mazi" in self.tense

    @property
    def slot(self) -> Optional[int]:
        """The person of the cell as the page reads it: ``person`` where it is a number, else ``i`` (None where ``i`` is no number)."""
        if self.i is None:
            return None
        return self.person if self.person is not None else self.i


@dataclass(frozen=True)
class Construct:
    """The annexed dual / sound plural the analyzer saw (``row.construct``)."""

    letter: Optional[str] = None
    num: Optional[str] = None
    enc: Optional[str] = None


@dataclass(frozen=True)
class Word:
    """One analyzer row."""

    index: int
    w: str
    kind: str = ""
    pk: str = ""
    cell: Optional[Cell] = None
    cell2: Optional[Cell] = None          # row.__cell
    lemma: str = ""
    root: str = ""
    enc: str = ""
    seg: Tuple[str, ...] = ()
    after_jarr: bool = False
    fused_jarr: bool = False
    construct: Optional[Construct] = None
    notes: Tuple[str, ...] = ()           # the notes' English lines
    sure: Optional[bool] = None
    alam: bool = False
    punct: str = ""
    flags: FrozenSet[str] = frozenset()   # the analyzer's private marks (__kindNoun, __hikVerb25, …)

    @property
    def is_noun(self) -> bool:
        return self.kind.startswith("noun")

    @property
    def is_verb(self) -> bool:
        return self.kind.startswith("verb")

    @property
    def is_particle(self) -> bool:
        return self.kind == "particle"

    @staticmethod
    def from_row(index: int, row: Mapping[str, Any]) -> "Word":
        def num(v: Any) -> Optional[int]:
            return v if isinstance(v, (int, float)) and not isinstance(v, bool) else None

        def cell(c: Any) -> Optional[Cell]:
            if not c:
                return None
            return Cell(str(c.get("tense") or ""), str(c.get("form") or ""), num(c.get("i")), num(c.get("person")))

        k = row.get("construct")
        return Word(index=index, w=str(row.get("w") or ""), kind=str(row.get("kind") or ""), pk=str(row.get("pk") or ""),
                    cell=cell(row.get("cell")), cell2=cell(row.get("cell2")), lemma=str(row.get("lemma") or ""), root=str(row.get("root") or ""),
                    enc=str(row.get("enc") or ""), seg=tuple(str(s or "") for s in (row.get("seg") or [])), after_jarr=bool(row.get("afterJarr")),
                    fused_jarr=bool(row.get("fusedJarr")),
                    construct=Construct(k.get("letter"), k.get("num"), k.get("enc") or None) if k else None,
                    notes=tuple(str(n or "") for n in (row.get("notes") or [])), sure=row.get("sure"), alam=bool(row.get("alam")),
                    punct=str(row.get("punct") or ""), flags=frozenset(row.get("flags") or ()))


@dataclass(frozen=True)
class Sentence:
    """The analyzer's rows for one sentence: typed words, and the raw rows the case twin reads."""

    words: Tuple[Word, ...]
    rows: Tuple[Mapping[str, Any], ...] = ()
    text: str = ""

    @staticmethod
    def from_rows(rows: Sequence[Mapping[str, Any]], text: str = "") -> "Sentence":
        return Sentence(tuple(Word.from_row(i, r) for i, r in enumerate(rows)), tuple(rows), text)

    def __len__(self) -> int:
        return len(self.words)

    def at(self, j: Any) -> Optional[Word]:
        """``rows[j]`` as the page reads it: out of range (or no number) is None, never the last word."""
        if not isinstance(j, int) or isinstance(j, bool) or j < 0 or j >= len(self.words):
            return None
        return self.words[j]


@dataclass(frozen=True)
class CaseClaim:
    """What ``CaseEngine.claim`` settles for a word: raf / nasb / jarr / jazm, harf, mabni — or silence (``k`` None)."""

    k: Optional[str] = None

    @property
    def settled(self) -> bool:
        """A claim the surface settled (the page's ``settled``): not silence, not «built in place»."""
        return bool(self.k) and self.k != "mabni"


class Verdict(Enum):
    ALARM = "alarm"      # a rule fired and the sentence broke it
    KEPT = "kept"        # a rule fired and the sentence kept it (the ledger's ✓)
    EXCUSED = "excused"  # an alarm a cited rule of the books withdrew
    SILENT = "silent"    # the rule did not fire


@dataclass
class Finding:
    """One line of the ledger (the page's ``check``): the rule, the word it points at, what the word says and what the rule wants."""

    rule: str
    i: int
    w: str
    ok: bool
    said: Optional[str] = None
    want: Optional[str] = None
    more: Dict[str, Any] = field(default_factory=dict)   # by / head / soft / letter / num / mudafIlayh, as the page writes them
    source: Optional[str] = None                         # the extra check that raised it (extra368 / extra371 id), else None
    family: str = "base"                                 # base | extra368 | feeders371
    excused: Optional[str] = None                        # the excuse that withdrew the alarm
    order: Tuple[Any, ...] = ()                           # the page's place in the ledger

    @property
    def verdict(self) -> Verdict:
        if self.excused:
            return Verdict.EXCUSED
        return Verdict.KEPT if self.ok else Verdict.ALARM

    def as_page(self) -> Dict[str, Any]:
        """The check as the page's ``audit`` writes it (undefined fields left out)."""
        out: Dict[str, Any] = {"rule": self.rule, "i": self.i, "w": self.w, "ok": self.ok, "said": self.said, "want": self.want}
        out.update(self.more)
        if self.excused:
            out["excused"] = self.excused
        if self.family == "extra368":
            out["extra368"] = self.source
        if self.family == "feeders371":
            out["extra371"] = self.source
        return out


@dataclass(frozen=True)
class RuleVerdict:
    """What one rule says of one sentence: its verdict and the findings (the words) it points at."""

    rule: str
    verdict: Verdict
    findings: Tuple[Finding, ...] = ()


@dataclass(frozen=True)
class Audit:
    """The ledger of one sentence (the page's ``QawaidEngine.audit`` after every wrapper)."""

    checks: Tuple[Finding, ...]

    @property
    def alarms(self) -> Tuple[Finding, ...]:
        return tuple(c for c in self.checks if not c.ok)

    @property
    def excused(self) -> Tuple[Finding, ...]:
        return tuple(c for c in self.checks if c.excused)

    @property
    def passed(self) -> int:
        return len(self.checks) - len(self.alarms)

    @property
    def rules(self) -> List[str]:
        seen: List[str] = []
        for c in self.checks:
            if c.rule not in seen:
                seen.append(c.rule)
        return seen

    def as_page(self) -> List[Dict[str, Any]]:
        return [c.as_page() for c in self.checks]
