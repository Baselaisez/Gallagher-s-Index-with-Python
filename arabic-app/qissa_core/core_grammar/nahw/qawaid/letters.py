"""The checker's readings of a written word (the page's ``QawaidEngine.bare / core`` and ``Qawaid368.F / E / B``) — pure functions."""

from __future__ import annotations

import re
from typing import Any, Optional

from ..case import bare, nfc, strip_ar  # noqa: F401  (the page's stripAr and its letters-only reading)

HARAKAT = "ً-ٰ"          # the page's [ً-ٰ]
TANWIN = "[ًٌٍ]"
_PUNCT_Q = re.compile("[«»،.:!؟]")
_PUNCT_F = re.compile("[«»،.:!؟؛•\"()]")
_PUNCT_B16 = re.compile("[«»،.:!؟•]")
_PUNCT_370 = re.compile("[«»،.:!؟؛]")
SUFFIX = "(هما|كما|هم|هن|كم|كن|نا|ها|ه|ك|ي)$"


def t(rx: str, s: Any) -> bool:
    """``/rx/.test(s)``."""
    return re.search(rx, s if isinstance(s, str) else "") is not None


def sub1(rx: str, rep: str, s: str) -> str:
    """``s.replace(/rx/, rep)`` — the first match only."""
    return re.sub(rx, rep, s, count=1)


def core(w: Any) -> str:
    """``QawaidEngine.core``: the letters, a joining وَ / فَ off (where two letters are left)."""
    return sub1("^[وف](?=..)", "", bare(w))


def clean(w: Any) -> str:
    """NFC, the quotation marks and stops off (the audit's ``w``)."""
    return _PUNCT_Q.sub("", nfc(w or ""))


def f16(w: Any) -> str:
    """The audit's ``F`` (v334 · B16): NFC, marks of the page's punctuation and the verse dot off."""
    return _PUNCT_B16.sub("", nfc(str(w or "")))


def F(w: Any) -> str:
    """``Qawaid368.F``."""
    return _PUNCT_F.sub("", nfc(str(w or "")))


def E(w: Any) -> str:
    """``Qawaid368.E``: F without the shadda."""
    return F(w).replace("ّ", "")


def B(w: Any) -> str:
    """``Qawaid368.B``: the core letters, the hamza seats, the final ى and ة folded."""
    b = re.sub("[أإآٱ]", "ا", core(w))
    return sub1("ة$", "ه", sub1("ى$", "ي", b))


def n370(w: Any) -> str:
    """V370's reading of a word: NFC, the stops off."""
    return _PUNCT_370.sub("", nfc(str(w or "")))


def b370(w: Any) -> str:
    """``V370.B``: the letters only (no joiner taken off, no seat folded)."""
    return bare(nfc(str(w or "")))


def five_nun(w: Any) -> bool:
    """``QawaidEngine.fiveNun``: a muḍāriʿ that keeps the nūn of the five verbs."""
    return t("(ُونَ|َانِ|ِينَ)$", clean(w))


def root_tail(root: Optional[str]) -> str:
    return str(root or "").strip()
