"""THE SHELF'S AGE: the order in which the two word indexes walk the stories (v489; the page's ``ShelfAge``).

A word that several lexemes own went to the first story of the ALPHABET: one new tale whose name sorts early turned the reading of words that forty
older stories hold («يصح» went from صَحَّ to صَاحَ, «نهب» from نَهَبَ to وَهَبَ). The indexes walk the shelf in the order it arrived: the stories published
up to ``BASE`` as before, by name, and every later day's behind them. A new story adds its words and takes none.

HOW OFTEN the shelf tells a verb and writes a word is counted the same way (v491-STA; ``vote`` and ``told``): on the stories published up to ``COUNTED``. A later story
counts only for what no older one has, and then for next to nothing. One tale with «ضَيَّعْتَ» had turned six older «يُضِيعُ» into «يُضَيِّعُ».

``published`` stands in every manifest. A shelf with no later story comes back as it was given (the same object), so no older run changes.
"""

from __future__ import annotations

from typing import Any, List, Mapping, Sequence

BASE = "2026-12-23"
COUNTED = "2026-12-24"
NOUNS = "2026-12-29"      # (v495-ULA) which of two nouns holds a bare word they share: the stories up to v494 have settled it («خلق» is خَلْق, ten stories to خُلُق's ten; an eleventh turned every «خلقكم» into «your character»)


def arrival_day(story: Mapping[str, Any]) -> str:
    day = str(story.get("published") or "")
    return day if day > BASE else ""


def by_arrival(stories: Sequence[Mapping[str, Any]]) -> Sequence[Mapping[str, Any]]:
    if not any(arrival_day(s) for s in stories):
        return stories
    out: List[Mapping[str, Any]] = sorted(stories, key=arrival_day)      # the sort is stable: of one day the order given
    return out


def vote(story: Mapping[str, Any], till: str = "") -> float:
    """What one story adds to a count: 1, or next to nothing when it came after ``till`` (``COUNTED``)."""
    return 1 / 1024 if str(story.get("published") or "") > (till or COUNTED) else 1


def told(n: float) -> float:
    """The count itself: where an older story speaks, the later ones are left out."""
    return int(n) if n >= 1 else n


__all__ = ["BASE", "COUNTED", "NOUNS", "arrival_day", "by_arrival", "told", "vote"]
