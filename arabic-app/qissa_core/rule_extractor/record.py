"""The record of one rule statement (v373-RULE) and its schema."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any, Dict, List, Mapping, Optional

KINDS = ("definition", "ruling", "condition", "exception", "disagreement", "list", "raw")

SCHEMA: Mapping[str, Any] = {
    "type": "object", "additionalProperties": False,
    "required": ["id", "book", "source", "line", "ar", "kind", "kinds", "lang"],
    "properties": {
        "id": {"type": "string"}, "book": {"type": "string"}, "source": {"type": "string"},
        "line": {"type": "integer", "minimum": 1}, "page": {"type": ["string", "null"]}, "section": {"type": ["string", "null"]},
        "ar": {"type": "string"}, "lang": {"type": "string", "enum": ["ar", "tr"]},
        "kind": {"type": "string", "enum": list(KINDS)}, "kinds": {"type": "array", "items": {"type": "string", "enum": list(KINDS)}},
        "term": {"type": ["object", "null"], "properties": {"id": {"type": "string"}, "ar": {"type": "string"}, "via": {"type": "string"}}},
        "topics": {"type": "array", "items": {"type": "string"}}, "science": {"type": ["string", "null"], "enum": ["nahw", "sarf", None]},
        "rulings": {"type": "array", "items": {"type": "object", "required": ["id", "w"], "properties": {
            "id": {"type": "string"}, "w": {"type": "string"}, "neg": {"type": "boolean"}}}},
        "conditions": {"type": "array", "items": {"type": "string"}}, "exceptions": {"type": "array", "items": {"type": "string"}},
        "only": {"type": "array", "items": {"type": "string"}}, "reasons": {"type": "array", "items": {"type": "string"}},
        "schools": {"type": "array", "items": {"type": "string"}}, "items": {"type": "array", "items": {"type": "string"}},
        "examples": {"type": "array", "items": {"type": "string"}},
        "shawahid": {"type": "array", "items": {"type": "object", "required": ["kind", "ar"]}},
        "origins": {"type": "array", "items": {"type": "object", "required": ["w", "asl"]}},
        "named": {"type": "array", "items": {"type": "object", "required": ["w", "term"]}},
        "about": {"type": ["array", "null"], "items": {"type": "object", "required": ["ar", "term"]}},
        "why_raw": {"type": ["string", "null"]},
    },
}


@dataclass
class RuleRecord:
    """One statement of a grammar book, taken apart. Every Arabic field is cut from the received text; what was not read stays empty."""

    id: str
    book: str
    source: str
    line: int
    page: Optional[str]
    section: Optional[str]
    ar: str
    lang: str = "ar"
    kind: str = "raw"
    kinds: List[str] = field(default_factory=list)
    term: Optional[Dict[str, str]] = None              # {id, ar, via}: what the statement is about; via = subject | first | section
    topics: List[str] = field(default_factory=list)    # every concept the statement names, the term's first
    science: Optional[str] = None
    rulings: List[Dict[str, Any]] = field(default_factory=list)
    conditions: List[str] = field(default_factory=list)
    exceptions: List[str] = field(default_factory=list)
    only: List[str] = field(default_factory=list)      # a restriction, «لا … إلا»: not an exception
    reasons: List[str] = field(default_factory=list)
    schools: List[str] = field(default_factory=list)
    items: List[str] = field(default_factory=list)
    examples: List[str] = field(default_factory=list)
    shawahid: List[Dict[str, Any]] = field(default_factory=list)
    origins: List[Dict[str, str]] = field(default_factory=list)   # «X أصله Y»
    named: List[Dict[str, str]] = field(default_factory=list)     # «فزيد مبتدأ»: the word of the example and the office the book gives it
    about: Optional[List[Dict[str, str]]] = None                  # what each example is an example of, where the book is read so (woven.py)
    why_raw: Optional[str] = None

    @property
    def is_rule(self) -> bool:
        return self.kind != "raw"

    def as_json(self) -> Dict[str, Any]:
        """Empty fields are left out."""
        return {k: v for k, v in asdict(self).items() if v not in (None, [], {}) or k in ("kinds",)}

    @classmethod
    def from_json(cls, d: Mapping[str, Any]) -> "RuleRecord":
        return cls(**{**{"page": None, "section": None}, **d})
