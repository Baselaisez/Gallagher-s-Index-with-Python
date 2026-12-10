"""The kinds of rule the checker is built from (v371-Q).

* :class:`Check`        a rule of the base audit — it reads the sentence against the case claims and writes ledger lines (kept or alarm);
* :class:`ExtraCheck`   a check ``Qawaid368.EXTRA`` adds for a wrong sentence the audit let pass (it raises under a ledger rule);
* :class:`FeederCheck`  a check ``Qawaid371`` adds from the new feeders (Mughnī, the Lāmiyya) — never excused;
* :class:`Excuse`       a cited rule of the books that WITHDRAWS an alarm (``Qawaid368.RULES``, with the v370 block's eight).

Every rule carries the page's identifier and the page's citation, copied by ``page_tables.py`` (generated from the page; the agreement tool
compares the tables with the page's on every run). A rule never invents a citation: one the page does not give is left empty.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable, ClassVar, FrozenSet, List, Mapping, Optional, Tuple

from . import page_tables as T
from .model import Finding, RuleVerdict, Verdict
from .reading import Reading


@dataclass(frozen=True)
class Citation:
    """Where a rule stands in the books, exactly as the page's rule cites it."""

    sources: Tuple[Any, ...] = ()      # the page's ``cite``: a line («Kāfiya 13:s5 «…»») or (book, quote, printed page)
    statement: str = ""                # the rule's own wording (``QawaidEngine.RULES[id].ar``)
    note: str = ""                     # the grammar note that teaches it
    gate: str = ""                     # the page's description of the trigger


class Rule:
    """A rule of the checker: an identifier equal to the page's, a citation, a trigger."""

    id: ClassVar[str] = ""
    family: ClassVar[str] = ""

    @property
    def citation(self) -> Citation:
        raise NotImplementedError

    @property
    def trigger(self) -> str:
        """The cheap test the page runs first, in the page's own words where it states them."""
        return self.citation.gate


def _ledger(rule: str) -> Mapping[str, Any]:
    return T.RULES.get(rule) or {}


class Check(Rule):
    """A rule of the base audit (``QawaidEngine.audit``): one ledger rule, one or more places in the audit's order."""

    family = "base"
    seen_by: ClassVar[str] = ""        # the cheap test, in words (the page states none for the base rules)

    @property
    def citation(self) -> Citation:
        L = _ledger(self.id)
        return Citation(sources=(), statement=str(L.get("ar") or ""), note=str(L.get("note") or ""), gate=self.seen_by)

    def applies(self, s: Reading) -> bool:
        """The cheap test: False only where :meth:`check` could write nothing."""
        return s.n > 0

    def check(self, s: Reading) -> List[Finding]:
        raise NotImplementedError

    def judge(self, s: Reading) -> RuleVerdict:
        """The rule's verdict on the sentence: alarm where a line is broken, kept where every line holds, silent where it did not fire."""
        fs = tuple(f for f in (self.check(s) if self.applies(s) else []) if f.rule == self.ledger_rule)
        if not fs:
            return RuleVerdict(self.id, Verdict.SILENT)
        return RuleVerdict(self.id, Verdict.ALARM if any(not f.ok for f in fs) else Verdict.KEPT, fs)

    @property
    def ledger_rule(self) -> str:
        return self.id


class ExtraCheck(Check):
    """One of ``Qawaid368.EXTRA``: a reading of the letters that raises an alarm under a rule the ledger already states."""

    family = "extra368"

    @property
    def _entry(self) -> Mapping[str, Any]:
        return T.EXTRA[self.id]

    @property
    def ledger_rule(self) -> str:
        return str(self._entry["rule"])

    @property
    def citation(self) -> Citation:
        L = _ledger(self.ledger_rule)
        return Citation(sources=tuple(self._entry.get("cite") or ()), statement=str(L.get("ar") or ""), note=str(L.get("note") or ""),
                        gate=str(self._entry.get("gate") or ""))

    def alarm(self, s: Reading, i: int, said: Optional[str], want: Optional[str], order: Tuple[Any, ...]) -> Finding:
        f = s.put(self.ledger_rule, i, False, said, want, order)
        f.family, f.source = self.family, self.id
        return f


class FeederCheck(ExtraCheck):
    """One of ``Qawaid371.CHECKS``: a ruling a feeder states without khilāf (each quote verbatim at its printed page)."""

    family = "feeders371"

    @property
    def _entry(self) -> Mapping[str, Any]:
        return T.CHECKS371[self.id]

    @property
    def citation(self) -> Citation:
        L = _ledger(self.ledger_rule)
        return Citation(sources=tuple(tuple(c) for c in (self._entry.get("cite") or ())), statement=str(L.get("ar") or ""),
                        note=str(L.get("note") or ""), gate=str(self._entry.get("gate") or ""))


@dataclass(frozen=True)
class Clause:
    """One place an excuse stands in the review's cascade: the alarms it may withdraw, its rank (the page's order), its test."""

    rank: int
    alarms: FrozenSet[str]
    test: Callable[[Any, Any], bool]
    compat: Optional[str] = None       # the named page behaviour this clause reproduces, where it has one


def clause(rank: int, *alarms: str, compat: Optional[str] = None) -> Callable[[Callable[[Any, Any], bool]], Callable[[Any, Any], bool]]:
    """Marks a method of an :class:`Excuse` as a clause of the cascade."""

    def mark(fn: Callable[[Any, Any], bool]) -> Callable[[Any, Any], bool]:
        marks = list(getattr(fn, "_clauses", []))
        marks.append((rank, frozenset(alarms), compat))
        fn._clauses = marks   # type: ignore[attr-defined]
        return fn

    return mark


class Excuse(Rule):
    """A cited rule of the books that gives an alarmed sentence a sound reading.

    An excuse stands at one or more places of the review (``Qawaid368.excuse`` is a cascade: for an alarm of rule R the page tries its
    tests in a fixed order and the first that holds names the excuse). Each place is a method marked ``@clause(rank, alarms…)``; the
    registry sorts every clause of every excuse by rank, so adding an excuse is adding a class.
    """

    family = "excuse"

    @property
    def citation(self) -> Citation:
        e = T.EXCUSES[self.id]
        return Citation(sources=tuple(e.get("cite") or ()), gate=str(e.get("gate") or ""))

    def clauses(self) -> List[Clause]:
        out: List[Clause] = []
        for name in dir(type(self)):
            fn = getattr(type(self), name, None)
            for rank, alarms, compat in getattr(fn, "_clauses", []):
                out.append(Clause(rank, alarms, getattr(self, name), compat))
        return sorted(out, key=lambda c: c.rank)

    def applies(self, alarm: Finding) -> bool:
        """The cheap test: the excuse can only answer the alarms its clauses name."""
        return any(alarm.rule in c.alarms for c in self.clauses())

    def check(self, view: Any) -> RuleVerdict:
        """Does this excuse, taken alone, withdraw the alarm? (The checker asks the clauses in the cascade's order instead.)"""
        for c in self.clauses():
            if view.alarm.rule in c.alarms and c.test(view):
                return RuleVerdict(self.id, Verdict.EXCUSED, (view.alarm,))
        return RuleVerdict(self.id, Verdict.SILENT)
