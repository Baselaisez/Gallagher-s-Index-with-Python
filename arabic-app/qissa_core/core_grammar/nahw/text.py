"""The page's string idioms, once, for the naḥw twins (v372-OOP): what ``/rx/.test(s)``, ``s.replace(/rx/, …)``, ``.trim()`` and
``.split(/\\s+/)`` do in JavaScript, said in Python. ``nfc``, ``strip_ar`` and ``bare`` are the case twin's (the page's ``stripAr``)."""

from __future__ import annotations

import re
from typing import Any, List

from .case import bare, nfc, strip_ar  # noqa: F401  (re-exported: the page's NFC, stripAr and its letters-only reading)

# JavaScript's \s (ECMA-262 WhiteSpace + LineTerminator): Python's \s lacks U+FEFF and holds U+001C–U+001F, U+0085
JS_WS = "\t\n\u000b\u000c\r \u00a0\u1680\u2000-\u200a\u2028\u2029\u202f\u205f\u3000\ufeff"
_WS_RUN = re.compile("[" + JS_WS + "]+")
_TRIM = re.compile("^[" + JS_WS + "]+|[" + JS_WS + "]+$")
LETTERS = "ء-ي"
NOT_LETTER = re.compile("[^ء-ي]")


def t(rx: str, s: Any) -> bool:
    """``/rx/.test(s)`` on a string (a non-string reads as "")."""
    return re.search(rx, s if isinstance(s, str) else "") is not None


def ti(rx: str, s: Any) -> bool:
    """``/rx/i.test(s)``."""
    return re.search(rx, s if isinstance(s, str) else "", re.I) is not None


def sub1(rx: str, rep: str, s: str) -> str:
    """``s.replace(/rx/, rep)`` — the first match only."""
    return re.sub(rx, rep, s, count=1)


def js_str(x: Any) -> str:
    """``String(x || "")``."""
    return x if isinstance(x, str) and x else ("" if not x else str(x))


def trim(s: str) -> str:
    return _TRIM.sub("", s)


def split_ws(s: str) -> List[str]:
    """``s.split(/\\s+/).filter(Boolean)``."""
    return [w for w in _WS_RUN.split(s) if w]


def letters(s: Any) -> str:
    """``stripAr(s || "").replace(/[^ء-ي]/g, "")`` — the page's ``flat`` / ``flatOf`` / ``bare`` of most engines."""
    return bare(s or "")


def fold_alef(s: str) -> str:
    """``.replace(/[أإآ]/g, "ا")``."""
    return re.sub("[أإآ]", "ا", s)
