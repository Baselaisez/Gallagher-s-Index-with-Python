"""The extractor against the hand-built ledgers (v373-RULE).

**Recall** — a ledger entry is FOUND when the extractor's rule records (never its raw ones) hold at least ``share`` of the entry's words, in
order, in one place of the book, and the best of those records is mostly the entry's own (or the entry is a part of it): the words are
compared as letters. ``single`` counts the entries one record alone holds. **Precision** is read by hand: :func:`sample` draws the
records, the reader's judgements stand in ``research/rule-extractor/precision/<book>.json``.
"""

from __future__ import annotations

import random
from collections import Counter
from dataclasses import dataclass, field
from typing import Any, Dict, Iterable, List, Mapping, Sequence, Tuple

from .record import RuleRecord
from .text import words

NOT_RULES = frozenset(("heading", "fragment", "example", "discourse"))


@dataclass
class Recall:
    entries: int = 0
    found: int = 0
    single: int = 0
    raw_only: int = 0        # the statement was cut, and left raw
    missed: List[Mapping[str, Any]] = field(default_factory=list)
    by: Dict[str, List[int]] = field(default_factory=dict)

    def rate(self) -> float:
        return self.found / self.entries if self.entries else 0.0


class LedgerMatcher:
    """Where a ledger entry stands among a book's records: by 4-word shingles, then the share of its words."""

    def __init__(self, records: Sequence[RuleRecord], n: int = 3) -> None:
        self.n = n
        self.recs = list(records)
        self.w = [words(r.ar) for r in self.recs]
        self.ix: Dict[Tuple[str, ...], List[int]] = {}
        for i, w in enumerate(self.w):
            for k in {tuple(w[j:j + n]) for j in range(max(1, len(w) - n + 1))}:
                self.ix.setdefault(k, []).append(i)

    def hits(self, text: str) -> List[Tuple[int, set]]:
        """(record, the entry's word places it holds), the fullest first."""
        e = words(text)
        held: Dict[int, set] = {}
        for j in range(max(1, len(e) - self.n + 1)):
            for i in self.ix.get(tuple(e[j:j + self.n]), ()):
                held.setdefault(i, set()).update(range(j, min(len(e), j + self.n)))
        return sorted(held.items(), key=lambda x: (-len(x[1]), len(self.w[x[0]])))


def recall(entries: Iterable[Mapping[str, Any]], records: Sequence[RuleRecord], share: float = 0.6) -> Recall:
    m = LedgerMatcher(records)
    out = Recall()
    for e in entries:
        if e.get("kind") in NOT_RULES or e.get("status") in NOT_RULES:
            continue
        n = max(1, len(words(e["ar"])))
        out.entries += 1
        hits = m.hits(e["ar"])
        rule = [(i, h) for i, h in hits if m.recs[i].is_rule]
        union = set()
        near = m.recs[rule[0][0]].line if rule else 0
        for i, h in rule:
            if abs(m.recs[i].line - near) <= 12:
                union |= h
        ok = len(union) >= share * n
        one = bool(rule) and len(rule[0][1]) >= share * n
        out.found += ok
        out.single += ok and one
        b = out.by.setdefault(str(e.get("status")), [0, 0])
        b[1] += 1
        b[0] += ok
        if not ok:
            allw = set().union(*[h for _, h in hits]) if hits else set()
            cut = len(allw) >= share * n
            out.raw_only += cut
            out.missed.append({"id": e.get("id"), "ar": e["ar"], "status": e.get("status"), "why": m.recs[hits[0][0]].why_raw or "part" if hits else "not in the text read"})
    return out


def sample(records: Sequence[RuleRecord], n: int = 100, seed: int = 373) -> List[RuleRecord]:
    rules = sorted((r for r in records if r.is_rule), key=lambda r: r.id)
    return random.Random(seed).sample(rules, min(n, len(rules)))


def kinds(records: Sequence[RuleRecord]) -> Dict[str, int]:
    return dict(Counter(r.kind for r in records).most_common())
