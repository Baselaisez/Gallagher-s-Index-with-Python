"""The registry (v371-Q): the checker is built from rule objects, in the page's order.

``Registry.default()`` holds the 20 base rules (``QawaidEngine.RULES``' order), the 5 extra checks (``Qawaid368.EXTRA``), the 51 excuses
(``Qawaid368.RULES``: 43, then the v370 block's 8) and the 4 feeder checks (``Qawaid371.CHECKS``). To extend the checker, write a class
and register it: a new excuse states its clauses and their ranks, and the cascade is rebuilt from every excuse's clauses.
``problems()`` compares the registry with the page's tables (identifiers and order), so a rule added on one side only is named.
"""

from __future__ import annotations

from typing import Dict, Iterable, List, Sequence, Tuple

from . import page_tables as T
from .base import Check, Clause, Excuse, ExtraCheck, FeederCheck, Rule
from .checks import BASE_CHECKS
from .excuses import EXCUSES
from .extras import EXTRA_CHECKS
from .feeders import FEEDER_CHECKS

V370_RANK = 10000   # the clauses of the v370 block: asked only where the first cascade gave nothing


class Registry:
    def __init__(self, checks: Iterable[Check] = (), extras: Iterable[ExtraCheck] = (), excuses: Iterable[Excuse] = (),
                 feeders: Iterable[FeederCheck] = ()) -> None:
        self.checks: List[Check] = list(checks)
        self.extras: List[ExtraCheck] = list(extras)
        self.excuses: List[Excuse] = list(excuses)
        self.feeders: List[FeederCheck] = list(feeders)
        self._cascade: Dict[str, List[Tuple[Clause, Excuse]]] = {}

    @classmethod
    def default(cls) -> "Registry":
        return cls((c() for c in BASE_CHECKS), (c() for c in EXTRA_CHECKS), (c() for c in EXCUSES), (c() for c in FEEDER_CHECKS))

    def register(self, rule: Rule) -> "Registry":
        """Adds a rule to its family (a feeder check before an extra check before a base check: each is a kind of the next)."""
        if isinstance(rule, Excuse):
            self.excuses.append(rule)
            self._cascade.clear()
        elif isinstance(rule, FeederCheck):
            self.feeders.append(rule)
        elif isinstance(rule, ExtraCheck):
            self.extras.append(rule)
        elif isinstance(rule, Check):
            self.checks.append(rule)
        else:
            raise TypeError("not a rule of the checker: %r" % (rule,))
        return self

    def rules(self) -> List[Rule]:
        return [*self.checks, *self.extras, *self.excuses, *self.feeders]

    def get(self, rule_id: str) -> Rule:
        for r in self.rules():
            if r.id == rule_id:
                return r
        raise KeyError(rule_id)

    def cascade(self, alarm_rule: str) -> List[Tuple[Clause, Excuse]]:
        """Every clause that may withdraw an alarm of ``alarm_rule``, in the page's order."""
        if alarm_rule not in self._cascade:
            cs = [(c, x) for x in self.excuses for c in x.clauses() if alarm_rule in c.alarms]
            self._cascade[alarm_rule] = sorted(cs, key=lambda cx: cx[0].rank)
        return self._cascade[alarm_rule]

    def problems(self) -> List[str]:
        """Where the registry and the page's tables part: an identifier missing on one side, or out of the page's order."""
        out: List[str] = []

        def same(name: str, mine: Sequence[str], page: Sequence[str]) -> None:
            if list(mine) != list(page):
                out.append("%s: registry %s ≠ page %s" % (name, [x for x in mine if x not in page] or list(mine), [x for x in page if x not in mine] or list(page)))

        feeders = [r.id for r in self.feeders]
        same("base rules (QawaidEngine.RULES)", [r.id for r in self.checks] + feeders, list(T.RULES))
        same("extra checks (Qawaid368.EXTRA)", [r.id for r in self.extras], list(T.EXTRA))
        same("excuses (Qawaid368.RULES)", [r.id for r in self.excuses], list(T.EXCUSES))
        same("feeder checks (Qawaid371.CHECKS)", feeders, list(T.CHECKS371))
        for x in self.excuses:
            if not x.clauses():
                out.append("excuse %s has no clause" % x.id)
        ranks = [c.rank for x in self.excuses for c in x.clauses()]
        if len(ranks) != len(set(ranks)):
            out.append("two clauses share a rank")
        return out
