"""The books (v373-RULE): which files a book is fed from, and which hand-built ledger is its gold.

``qissa_core/data/rule_feeds.json`` — a new source needs a line there only when its file holds more than the author's text (an
appendix, another author's commentary) or when it has a ledger to be measured against.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from .extractor import Feed

ROOT = Path(__file__).resolve().parents[2]
TABLE = ROOT / "qissa_core/data/rule_feeds.json"


@dataclass
class Book:
    id: str
    title: str
    feeds: List[Feed]
    ledger: Optional[str] = None
    lang: str = "ar"
    role: str = ""       # tune | held-out | fed


def books() -> Dict[str, Book]:
    out = {}
    for k, b in json.loads(TABLE.read_text(encoding="utf-8"))["books"].items():
        feeds = [Feed(f["path"], f.get("first"), f.get("last"), tuple(f.get("skip_sections", ())), bool(f.get("woven")), bool(f.get("strict_terms")), f.get("headings", ""), bool(f.get("chapter_terms")), bool(f.get("strict_rules"))) for f in b["files"]]
        out[k] = Book(k, b["title"], feeds, b.get("ledger"), b.get("lang", "ar"), b.get("role", ""))
    return out
