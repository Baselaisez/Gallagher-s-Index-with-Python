"""The Qawāʿid checker (v371-Q): the Python twin of the page's ``QawaidEngine.audit`` as it stands after every wrapper.

    checker = QawaidChecker()                       # the default registry, the page's behaviour
    audit = checker.audit(sentence, engines)        # the ledger: every line the page writes, in the page's order
    audit.alarms                                    # the lines the sentence breaks

The page's audit is four layers, and so is this one:

1. :meth:`base`      ``QawaidEngine.audit`` — the 20 ledger rules read against the case claims;
2. :meth:`extras`    ``Qawaid368.extra`` — five checks for wrong sentences the audit let pass (skipped where the base audit already raised
   the same rule on the same word);
3. :meth:`review`    ``Qawaid368.review`` — only where an alarm stands: each alarm of the base audit is put to the excuses' cascade, and
   the first clause that holds withdraws it (the alarms of the extra checks are never reviewed);
4. :meth:`feeders`   ``Qawaid371.extra`` — four checks from Mughnī and the Lāmiyya, added after the review (never excused).

``page_compat`` (default True) reproduces the page where the twin's author judges the page's behaviour wrong; each such place is a clause
marked ``compat=…`` and is listed in research/qawaid-hoca-v371.md. With ``page_compat=False`` those clauses read what the rule's own gate
says. The checker keeps no state between sentences and does no I/O.
"""

from __future__ import annotations

import re
from typing import Dict, List, Optional, Sequence

from . import page_tables as T
from .engines import Decision, EngineError, Engines
from .excuses import AlarmView
from .model import Audit, Finding, Sentence
from .reading import Reading
from .registry import V370_RANK, Registry

ZARF = frozenset(T.ZARF)
SAY = re.compile(T.SAY334)
# what the page's ``catch`` swallows inside the review: an engine that threw, or a property read on a missing row
_PAGE_CATCH = (EngineError, AttributeError, TypeError, IndexError)


class QawaidChecker:
    def __init__(self, registry: Optional[Registry] = None, page_compat: bool = True) -> None:
        self.registry = registry or Registry.default()
        self.page_compat = page_compat
        self.swallowed: List[str] = []   # the review's caught errors, for the agreement tool (the page's catch is silent)
        self.fired: Dict[str, int] = {}  # «excuse@rank» → how often that clause withdrew an alarm (the agreement tool's coverage)

    # -- the whole audit -------------------------------------------------------------------------------------------------------------
    def audit(self, sentence: Sentence, engines: Engines) -> Audit:
        s = self.reading(sentence, engines)
        ledger = self.base(s)
        ledger = self.extras(s, ledger)
        if any(not c.ok for c in ledger):
            self.review(s, ledger)
        ledger = self.feeders(s, ledger)
        return Audit(tuple(ledger))

    def reading(self, sentence: Sentence, engines: Engines) -> Reading:
        return Reading(sentence, engines, ZARF, SAY)

    # -- 1 · the base audit ------------------------------------------------------------------------------------------------------------
    def base(self, s: Reading) -> List[Finding]:
        out: List[Finding] = []
        for rule in self.registry.checks:
            if rule.applies(s):
                out.extend(f for f in rule.check(s) if f.rule == rule.id)
        out.sort(key=lambda f: f.order)
        return out

    # -- 2 · the extra checks ----------------------------------------------------------------------------------------------------------
    def extras(self, s: Reading, ledger: List[Finding]) -> List[Finding]:
        if not s.n:
            return ledger
        raised = {(c.rule, c.i) for c in ledger if not c.ok}
        add: List[Finding] = []
        try:
            for rule in self.registry.extras:
                if rule.applies(s):
                    add.extend(f for f in rule.check(s) if (f.rule, f.i) not in raised)
        except _PAGE_CATCH as e:           # the page: try { a = Qawaid368.extra(rows, a) || a } catch (e) {}
            self.swallowed.append("extras: %r" % (e,))
            return ledger
        add.sort(key=lambda f: f.order)
        return ledger + add

    # -- 3 · the review ----------------------------------------------------------------------------------------------------------------
    def review(self, s: Reading, ledger: List[Finding]) -> List[Finding]:
        try:
            decision = s.engines.decision()
        except EngineError:               # the page's pure(): d = null — no rule, and the rows' own marks
            decision = Decision((), tuple(w.flags for w in s.words))
        for c in ledger:
            if c.ok or c.family != "base":
                continue
            x = self.excuse(s, c, ledger, decision)
            if x:
                c.ok, c.excused = True, x
        return ledger

    def excuse(self, s: Reading, alarm: Finding, ledger: Sequence[Finding], decision: Decision) -> Optional[str]:
        """The excuse that withdraws ``alarm``, or None: the first clause of the cascade that holds (then the v370 block's)."""
        if s.at(alarm.i) is None:
            return None
        view = AlarmView(s, alarm, ledger, decision, self.page_compat)
        cascade = self.registry.cascade(alarm.rule)
        try:
            for cl, x in cascade:
                if cl.rank < V370_RANK and cl.test(view):
                    return self._fire(x.id, cl.rank)
        except _PAGE_CATCH as e:           # the page: try { x = this.excuse(…) } catch (e) { x = null } — the v370 block is not reached
            self.swallowed.append("review %s@%d: %r" % (alarm.rule, alarm.i, e))
            return None
        try:
            for cl, x in cascade:
                if cl.rank >= V370_RANK and cl.test(view):
                    return self._fire(x.id, cl.rank)
        except _PAGE_CATCH as e:
            self.swallowed.append("v370 %s@%d: %r" % (alarm.rule, alarm.i, e))
        return None

    def _fire(self, excuse_id: str, rank: int) -> str:
        key = "%s@%d" % (excuse_id, rank)
        self.fired[key] = self.fired.get(key, 0) + 1
        return excuse_id

    # -- 4 · the checks from the new feeders -------------------------------------------------------------------------------------------
    def feeders(self, s: Reading, ledger: List[Finding]) -> List[Finding]:
        if not s.n or (s.n < 2 and not s.words[0].cell):
            return ledger
        add: List[Finding] = []
        try:
            for rule in self.registry.feeders:
                if rule.applies(s):
                    add.extend(rule.check(s))
        except _PAGE_CATCH as e:           # the page: try { return Qawaid371.extra(rows, a) || a } catch (e) { return a }
            self.swallowed.append("feeders: %r" % (e,))
            return ledger
        add.sort(key=lambda f: f.order)
        seen, kept = set(), []
        for f in add:                      # one alarm of a rule per word
            if (f.rule, f.i) not in seen:
                seen.add((f.rule, f.i))
                kept.append(f)
        return ledger + kept

    # -- the page's own test sets ------------------------------------------------------------------------------------------------------
    @staticmethod
    def seeds() -> List[Dict[str, str]]:
        """``QawaidEngine.SEEDS``: the seeded wrong sentences, one broken rule each."""
        return [dict(x) for x in T.SEEDS]

    @staticmethod
    def controls() -> List[str]:
        """``Qawaid368.CONTROLS`` and ``Qawaid371.CONTROLS``: correct sentences of the books that must raise no alarm."""
        return list(T.CONTROLS368) + list(T.CONTROLS371)
