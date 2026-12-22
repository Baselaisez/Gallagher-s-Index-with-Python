"""Reading a source file into passages (v373-RULE).

The sources of ``research/sources`` come in a handful of shapes. A :class:`Reader` knows one shape: it says whether a file is its own
(:meth:`Reader.owns`) and cuts it into :class:`Passage` — the author's text only (an editor's footnotes under «--- hashiya ---» are left
out), with the line of the file and the page of the print for every stretch. A new shape is a new reader class in :data:`READERS`.
"""

from __future__ import annotations

import re
from abc import ABC, abstractmethod
from bisect import bisect_right
from dataclasses import dataclass, field
from typing import Iterable, List, Optional, Sequence, Tuple, Type

from .text import norm

PROSE, VERSE, HEADING = "prose", "verse", "heading"
AR = re.compile("[ء-ي]")
LATIN = re.compile("[a-zA-ZçğıöşüÇĞİÖŞÜâîûêáíúḥṣṭḍẓʿʾāīū]")


@dataclass
class Passage:
    text: str
    kind: str = PROSE
    section: Optional[str] = None
    marks: List[Tuple[int, int, Optional[str]]] = field(default_factory=list)   # (offset, file line, page)

    def place(self, off: int) -> Tuple[int, Optional[str]]:
        i = max(0, bisect_right([m[0] for m in self.marks], off) - 1)
        return self.marks[i][1], self.marks[i][2]

    def join(self, other: "Passage") -> None:
        """The next stretch of the same sentence (a line or a page broke it)."""
        base = len(self.text) + 1
        self.text += " " + other.text
        self.marks += [(base + a, ln, pg) for a, ln, pg in other.marks]


def is_verse(line: str, before: str = "") -> bool:
    s = line.strip()
    if len(s) > 170:
        return False
    return bool(re.search(r"\S \.\.\. \S|…\s*\S.*…?$|\S\s*\*{1,3}\s*\S", s)) and not re.search(r"\.\.\.\s*الخ", s) and ("*" in s or len(s) < 140)


STOP = re.compile(r"[.؟!:؛»)\]}]\s*$")
_FOOT = re.compile(r"\s*\(\s*[٠-٩0-9]{1,3}\s*\)")


class Reader(ABC):
    """One shape of source file."""

    #: a sentence may run on over a line or a page (the source writes its stops)
    runs_on = True

    @classmethod
    @abstractmethod
    def owns(cls, text: str) -> bool:
        """Whether a file has this shape."""

    @abstractmethod
    def lines(self, text: str) -> Iterable[Tuple[int, Optional[str], Optional[str], str, str]]:
        """(file line, page, section, kind, received text) of the author's text."""

    def read(self, text: str) -> List[Passage]:
        out: List[Passage] = []
        for ln, page, sec, kind, s in self.lines(text):
            s = s.strip()
            if not s:
                continue
            p = Passage(s, kind, sec, [(0, ln, page)])
            prev = out[-1] if out else None
            if prev and self.runs_on and kind == PROSE and prev.kind == PROSE and prev.section == sec and not STOP.search(prev.text):
                prev.join(p)
            else:
                out.append(p)
        return out


class ShamelaReader(Reader):
    """«=== p. 31 (1:32) [باب] ===», matn, «--- hashiya ---», the editor's notes. The matn / sharḥ marker lines of our own cuts are read too."""

    HDR = re.compile(r"^=== p\. (\d+) \(([\d:]+)\) \[(.*)\] ===\s*$")
    MARK = re.compile(r"^--- (\w+) ---\s*$")

    @classmethod
    def owns(cls, text: str) -> bool:
        return bool(re.search(r"(?m)^=== p\. \d+ \([\d:]+\) \[", text))

    def lines(self, text):
        rows = text.split("\n")
        page = sec = None
        mode = "skip"
        # a text that hardly writes a full stop breaks its sentence at the paragraph
        body = [r for r in rows if AR.search(r)]
        self.runs_on = sum(1 for r in body if STOP.search(r)) > 0.35 * max(1, len(body))
        prev = ""
        for i, r in enumerate(rows, 1):
            m = self.HDR.match(r)
            if m:
                page, sec, mode = m.group(2), m.group(3).strip(), PROSE
                continue
            m = self.MARK.match(r)
            if m:
                mode = {"hashiya": "skip", "heading": HEADING}.get(m.group(1), PROSE)
                continue
            if mode == "skip" or r.startswith("#") or not r.strip():
                continue
            if re.match(r"^\[\[?.*\]?\]\s*$", r) or r.startswith("ـ["):
                yield i, page, sec, HEADING, r
                continue
            kind = mode
            if mode == PROSE and (is_verse(r, prev) or (re.match(r"^[٠-٩]+\s*-", r) and len(r) < 140)):
                kind = VERSE
            prev = r
            yield i, page, sec, kind, _FOOT.sub("", r)


class PagedLinesReader(Reader):
    """«# page 63», «## 24 الأمر», one statement a line — our own collated transcriptions."""

    runs_on = False

    @classmethod
    def owns(cls, text: str) -> bool:
        return bool(re.search(r"(?m)^# page \d+", text))

    def lines(self, text):
        page = sec = None
        for i, r in enumerate(text.split("\n"), 1):
            m = re.match(r"^# page (\S+)", r)
            if m:
                page = m.group(1)
                continue
            m = re.match(r"^##+ (?:\d+\s+)?(.*)$", r)
            if m:
                sec = m.group(1).strip()
                yield i, page, sec, HEADING, sec
                continue
            if r.startswith("#") or not r.strip():
                continue
            m = re.search(r"\[p(\d+)\]", r)
            yield i, page, sec, VERSE if is_verse(r) else PROSE, re.sub(r"\s*\[p\d+\]\s*", " ", r)
            if m:
                page = m.group(1)


class BracketPageReader(Reader):
    """«[٨٤] …», «[ص 9]», «[p. 137] …»: a transcription or a text layer with the page in brackets."""

    PG = re.compile(r"^\s*\[(?:ص\s*|p\.?\s*)?([٠-٩\d]+)\]\s*")

    @classmethod
    def owns(cls, text: str) -> bool:
        return len(re.findall(r"(?m)^\s*\[(?:ص\s*|p\.?\s*)?[٠-٩\d]+\]", text)) >= 5

    def lines(self, text):
        page = sec = None
        for i, r in enumerate(text.split("\n"), 1):
            if r.startswith("#") or not r.strip():
                continue
            m = self.PG.match(r)
            if m:
                page = m.group(1)
                r = r[m.end():]
            h = re.match(r"^\s*((?:الباب|باب|فصل)\s[^.:]{2,60})[.:]", r)
            if h and len(norm(h.group(1)).split()) <= 8:
                sec = h.group(1).strip()
            yield i, page, sec, VERSE if is_verse(r) else PROSE, r


class PlainReader(Reader):
    """Anything else: a paragraph a line; a short line that ends in no stop is a heading."""

    @classmethod
    def owns(cls, text: str) -> bool:
        return True

    def lines(self, text):
        sec = None
        turkish = len(LATIN.findall(text)) > len(AR.findall(text))
        self.runs_on = turkish
        for i, r in enumerate(text.split("\n"), 1):
            s = r.strip()
            if not s or s.startswith(("#", "===", "---")):
                continue
            w = s.split()
            if len(w) <= 7 and (s.isupper() or (not STOP.search(s) and not re.search(r"[,،]", s) and s[:1].isupper() and turkish)):
                sec = s
                yield i, None, sec, HEADING, s
                continue
            yield i, None, sec, PROSE, s


READERS: Sequence[Type[Reader]] = (ShamelaReader, PagedLinesReader, BracketPageReader, PlainReader)


def reader_for(text: str) -> Reader:
    for r in READERS:
        if r.owns(text):
            return r()
    raise ValueError("no reader")   # PlainReader owns everything: never reached
