"""The books' examples in two halves, by a hash (v374-QWD).

A probe set an engine is developed on is no test of it. The example itself is hashed — a sentence, or a word of the ṣarf chapters — so
every question about one example falls on one side whatever book asks it: ``dev`` may be read failure by failure (the work order prints
only this half), ``held`` is counted and never listed until a round ends. The examples of the fourteen items read by hand in v373 are dev.
"""

from __future__ import annotations

import hashlib
from typing import Any, Mapping

from .text import norm, words

SALT = "qwd374"
#: the examples of order-head.md's items (v373): read already, so development
READ = ("ايد", "يري", "ملك", "مسلة", "يوعد", "اكرم", "اطهر", "اثاقل", "ماء", "سماء", "كساء", "ترقوة", "عفنجج", "عنكبوت", "عطود", "راية", "الاشهل", "الفرائض",
        "السمن منوان بدرهم", "بحسبك درهم", "ضربي العبد مسييا", "ضربي العبد مسيئا", "نطقي الله حسبي", "الدار صاحبها فيها", "فردا اذهب", "كم عبدا ملكت", "خاف ربه عمر",
        "ما في صدورهم من غل اخوانا")


def example_of(p: Mapping[str, Any]) -> str:
    """The example a probe asks about: its sentence; in ṣarf the word itself (two origins of one word are one example)."""
    return norm(p.get("w") or "") if p["t"] in ("ilal", "tasgir", "nisba") else " ".join(words(p.get("s") or ""))


def half(p: Mapping[str, Any]) -> str:
    x = example_of(p)
    if any(r == x or " " in r and r in x for r in (" ".join(words(r)) for r in READ)):
        return "dev"
    return "held" if hashlib.sha256((SALT + "|" + x).encode("utf-8")).digest()[0] & 1 else "dev"
