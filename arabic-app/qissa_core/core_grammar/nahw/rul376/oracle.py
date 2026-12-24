"""What the page's lexicon engines answered, by the question asked: a twin that asks what the page never asked is a twin that differs."""

from __future__ import annotations

from typing import Any, Dict


class Oracle:
    def __init__(self, table: Dict[str, Dict[str, Any]]):
        self.table = table

    def ask(self, name: str, arg: str) -> Any:
        return self.table[name][arg]
