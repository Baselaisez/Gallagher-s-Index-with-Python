"""A record against what the shelf already holds (v373-RULE): the hand-built ledgers of the books, and the engine that answers for its concept.

``same``     the very statement stands in its own book's ledger;
``covered``  another book's ledger holds the rule: one concept shared, and one of its examples or a third of its content words;
``new``      no ledger entry was found. New is not «missing»: a probe says whether the engines know it.
"""

from __future__ import annotations

import json
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

from .evaluate import NOT_RULES, LedgerMatcher
from .record import RuleRecord
from .text import Folded, words
from .vocabulary import Vocabulary

ROOT = Path(__file__).resolve().parents[2]
LEDGERS = ("shudhur", "shudhur_sharh", "ibn_aqil", "izhar", "kafiya", "qawaid_al_irab", "qatr", "fawaid", "marah", "maqsud", "izzi", "lamiyya", "mughni", "jana")
FUNC = frozenset(("في من علي الي عن ان او ثم لا ما لم قد هو هي ذلك هذا هذه التي الذي كان نحو كقولك تقول قوله وهو وقد فان اذا لان بل مع كل غير اي به له الا ولا اذ وهي وان فيه منه عليه لانه فانه كما وما ومن وفي "
                  "يكون تكون يجوز يجب مثل قال اما وكذا وكذلك").split())


@dataclass(frozen=True)
class Entry:
    book: str
    id: str
    status: str
    ar: str
    topics: frozenset
    content: frozenset
    examples: Tuple[str, ...]


def entries_of(name: str) -> List[Mapping[str, Any]]:
    d = json.loads((ROOT / ("content/rules/coverage_%s.json" % name)).read_text(encoding="utf-8"))
    out = list(d.get("entries") or [])
    for r in d.get("rows") or []:
        out.append({"id": r["id"], "status": r["status"], "ar": r.get("rule") or r.get("kafiya_ar") or "", "ex": r.get("examples") or []})
    for part in ("bab1", "bab2"):
        for r in (d.get(part) or {}).get("entries", []):
            out.append({"id": r["id"], "status": r.get("status", "applied"), "ar": r.get("ar") or r.get("book") or ""})
    return out


def said(x: Any) -> str:
    """An example as a text: some ledgers keep it bare, some with its page."""
    if isinstance(x, Mapping):
        return str(x.get("s") or x.get("ar") or "")
    return " ".join(map(said, x)) if isinstance(x, (list, tuple)) else str(x or "")


class LedgerIndex:
    def __init__(self, vocabulary: Vocabulary, names: Sequence[str] = LEDGERS) -> None:
        self.voc = vocabulary
        self.entries: List[Entry] = []
        self.by_word: Dict[str, List[int]] = {}     # a content word or a word of an example → the entries that have it
        for n in names:
            for e in entries_of(n):
                ar = e.get("ar") or ""
                if e.get("status") in NOT_RULES or e.get("kind") in NOT_RULES or not ar:
                    continue
                ex = list(e.get("ex") or []) + [p.get("s", "") for p in e.get("probes") or [] if isinstance(p, dict)] + ([e["probe"]["s"]] if isinstance(e.get("probe"), dict) and e["probe"].get("s") else [])
                t = frozenset(m.concept.id for m in vocabulary.mentions(Folded(ar)) if m.concept.weight)
                self.entries.append(Entry(n, str(e["id"]), str(e.get("status")), ar, t, self.content(ar), tuple(" ".join(words(x)) for x in map(said, ex) if len(words(x)) >= 2)))
                last = self.entries[-1]
                for k in last.content | {w for x in last.examples for w in x.split()}:
                    self.by_word.setdefault(k, []).append(len(self.entries) - 1)

    @staticmethod
    def content(ar: str) -> frozenset:
        return frozenset(w for w in words(ar) if len(w) >= 3 and w not in FUNC)

    def match(self, r: RuleRecord) -> Tuple[str, Optional[Entry]]:
        mine, txt = self.content(r.ar), " " + " ".join(words(r.ar)) + " "
        ex = [" " + " ".join(words(x)) + " " for x in r.examples if len(words(x)) >= 2]
        best: Tuple[float, Optional[Entry]] = (0.0, None)
        mine_t, shared = set(r.topics[:4]), Counter()
        for w in mine | set(words(r.ar)):
            shared.update(self.by_word.get(w, ()))
        for i in [i for i, n in shared.items() if n >= 2 and mine_t & self.entries[i].topics]:
            e = self.entries[i]
            sh = len(mine & e.content)
            j = sh / max(1, len(mine | e.content))
            hold = sh / max(1, min(len(mine), len(e.content)))
            s = j if sh >= 3 and j >= 0.3 else hold * 0.6 if sh >= 5 and hold >= 0.6 else 0.0
            if any((" " + x + " ") in txt for x in e.examples) or any(x in " " + " ".join(words(e.ar)) + " " for x in ex):
                s = max(s, 0.5) + 0.1
            if s > best[0] or best[1] and s == best[0] and s and (e.book, e.id) < (best[1].book, best[1].id):
                best = (s, e)
        if not best[1]:
            return "new", None
        return ("same" if best[1].book.startswith(r.book) or best[0] >= 0.8 else "covered"), best[1]


def engines() -> Dict[str, str]:
    return json.loads((ROOT / "qissa_core/data/rule_engines.json").read_text(encoding="utf-8"))["engines"]
