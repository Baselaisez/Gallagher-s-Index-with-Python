"""THE SHELF'S AGE: the order in which the two word indexes walk the stories (v489; the page's ``ShelfAge``).

A word that several lexemes own went to the first story of the ALPHABET: one new tale whose name sorts early turned the reading of words that forty
older stories hold («يصح» went from صَحَّ to صَاحَ, «نهب» from نَهَبَ to وَهَبَ). The indexes walk the shelf in the order it arrived: the stories published
up to ``BASE`` as before, by name, and every later day's behind them. A new story adds its words and takes none.

``published`` stands in every manifest. A shelf with no later story comes back as it was given (the same object), so no older run changes.
"""

from __future__ import annotations

from typing import Any, List, Mapping, Sequence

BASE = "2026-12-23"


def arrival_day(story: Mapping[str, Any]) -> str:
    day = str(story.get("published") or "")
    return day if day > BASE else ""


def by_arrival(stories: Sequence[Mapping[str, Any]]) -> Sequence[Mapping[str, Any]]:
    if not any(arrival_day(s) for s in stories):
        return stories
    out: List[Mapping[str, Any]] = sorted(stories, key=arrival_day)      # the sort is stable: of one day the order given
    return out


__all__ = ["BASE", "arrival_day", "by_arrival"]
