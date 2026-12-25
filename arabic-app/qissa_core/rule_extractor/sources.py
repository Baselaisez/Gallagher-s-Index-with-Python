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
    BRACKET = re.compile(r"^\[\[?.*\]?\]\s*$")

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
            if self.BRACKET.match(r) or r.startswith("ـ["):
                yield i, page, sec, HEADING, r
                continue
            kind = mode
            if mode == PROSE and (is_verse(r, prev) or (re.match(r"^[٠-٩]+\s*-", r) and len(r) < 140)):
                kind = VERSE
            prev = r
            yield i, page, sec, kind, _FOOT.sub("", r)


class HeadedShamelaReader(ShamelaReader):
    """A Shamela print whose headings stand in the text itself, «[حذف خبر إن]» (v376-RUL, al-Mufaṣṣal): a page holds several, and the page's own section
    names only one. The heading over the statement is its section; the chapter above it («الفصل الثالث خبر إن وأخواتها») is kept before it, «chapter › heading»,
    for a heading that names nothing («حكم آخر»). A paragraph's own short head («أوزان بعض الأعلام: ومن الأعلام …») is the edition's too and is read so.
    Taken by ``"headings"`` on the file in ``rule_feeds.json``: ``"inline"`` (with the paragraph heads) or ``"bracket"`` (bracketed headings alone)."""

    #: «[علامات الاسم] :» — the print's stop after its bracket is the heading's too
    BRACKET = re.compile(r"^\[\[?.*\]?\]\s*[:.]?\s*$")
    #: the name of a metre in its brackets heads no paragraph
    METRE = frozenset("طويل مديد بسيط وافر كامل هزج رجز رمل سريع منسرح خفيف مضارع مقتضب مجتث متقارب متدارك".split())
    #: «باب كذا», «الفصل الثالث كذا»: a heading that opens a chapter
    CHAPTER = re.compile(r"^(?:ال)?(?:باب|فصل|كتاب|قسم|نوع|ذكر)(?: |$)|^هذا باب|^(?:ال)?(?:اسم|فعل|فعلا|افعال|حروف|حرف|اسماء|اصناف) (?:ال)?[ء-ي]+(?: (?:ال|وال|و|ب|لل)[ء-ي]+){0,2}$")
    NOT_CHAPTER = re.compile("المستثنى|المستثني|حروف النصب|حروف النفي|الجمع$|الاعداد")
    #: a line that only counts («الباب الأول»): the heading after it opens the chapter
    TITLED = re.compile(r"^((?:ال)?(?:باب|فصل|قسم|نوع) (?:ال)?[ء-ي]+(?: (?:و?ال)?عشر(?:ون|ين)?)?)\s*:?\s+(?!(?:و?ال)?عشر)(.{2,70})$")
    COUNT = re.compile(r"^(?:ال)?(?:باب|فصل|قسم|نوع|ضرب) (?:ال)?[ء-ي]+(?: (?:و?ال)?[ء-ي]+)?:?$")
    ORDINAL = frozenset("اول ثاني ثالث رابع خامس سادس سابع ثامن تاسع عاشر حادي".split())
    #: words no edition heads a paragraph with
    SPEECH = frozenset("قال قوله وقوله قولك قولهم كقولك يقال تقول يقول قالوا قلت نحو هو هي هما علي عددها عدتها في من منها منه يحتمل واحد احدهما اضرب ضربين تعالي وجهان وجهين جاء كما اذا ان لا اراد اسمين تلحق سمعت يريد تريد يريدون يعني اي اولها احدها ثانيها ثالثها رابعها او ثم".split())

    @classmethod
    def owns(cls, text: str) -> bool:
        return False            # by the feed's word only

    @classmethod
    def counts(cls, h: str) -> bool:
        """«الباب الأول» only counts; «باب الحال» names its chapter."""
        return bool(cls.COUNT.match(h)) and re.sub("^ال", "", h.split()[1].rstrip(":")) in cls.ORDINAL | {"اخر"}

    def __init__(self, inline: bool = True) -> None:
        self.inline = inline         # the short head of a paragraph is a heading too (al-Mufaṣṣal's print); a print that brackets all of its headings has none

    def lines(self, text):
        chapter = head = None
        counted = False
        page_sec = None
        for i, pg, sec, kind, r in super().lines(text):
            if sec != page_sec:                          # the print's own running head names the chapter
                page_sec = sec
                t = self.TITLED.match(sec or "")
                if t and t.group(2) != chapter and norm(t.group(1)).split()[1][2:] in self.ORDINAL:
                    counted, chapter, head = False, t.group(2).strip(), None
                elif not chapter or not self.inline and re.match(r"(هذا )?باب |فصل ", norm(sec or "")) or re.search("معتل", norm(sec or "")):
                    chapter = head = None                # the next chapter of the print's own table
            t = self.TITLED.match(r.strip().strip("[]")) if len(r.split()) <= 9 and not re.search(r"[.،؛]\s*\S", r) else None
            if t and norm(t.group(1)).split()[1][2:] in self.ORDINAL:
                counted, chapter, head = False, t.group(2).strip(" :."), None
                yield i, pg, chapter, HEADING, r
                continue
            t = re.match(r"^\[?((?:باب|فصل)): ([^\[\]«».،؛:]{3,50})\]?$", r.strip())       # «باب: أبنية الأسماء» (Ibn ʿUṣfūr's print)
            if t:
                counted, chapter, head = False, "%s %s" % t.groups(), None
                yield i, pg, chapter, HEADING, r
                continue
            if kind == HEADING and norm(re.sub(r"[^ء-ي ]", "", r)).split()[-1:] and re.sub("^ال", "", norm(re.sub(r"[^ء-ي ]", "", r)).split()[-1]) in self.METRE and len(r.split()) <= 3:
                continue
            if kind == HEADING or kind == PROSE and self.counts(norm(r)):
                h = re.sub(r"^\[+|\]+$", "", r.strip().strip("ـ").rstrip(" :.")).strip(" :.")
                if self.counts(norm(h)):
                    counted, chapter, head = True, None, None
                elif counted or self.CHAPTER.match(norm(h)) and not self.NOT_CHAPTER.search(norm(h)):
                    counted, chapter, head = False, h, None
                else:
                    head = h
                yield i, pg, self._name(chapter or sec, head), HEADING, r
                continue
            counted = False
            m = re.match(r"^([^\[\]{}«»\"().:،؛]{4,60}): (?=\S)", r) if kind == PROSE and self.inline else None
            if m and 2 <= len(m.group(1).split()) <= 8 and not re.match("[وف]", r) and not self.SPEECH & set(norm(m.group(1)).split()):
                head, r = m.group(1), r[m.end():]
                yield i, pg, self._name(chapter or sec, head), HEADING, head
            yield i, pg, self._name(chapter or sec, head), kind, r

    @staticmethod
    def _name(chapter: Optional[str], head: Optional[str]) -> Optional[str]:
        return "%s › %s" % (chapter, head) if chapter and head and chapter != head else head or chapter


class TabledShamelaReader(ShamelaReader):
    """A Shamela print whose table names a chapter once and then «مدخل» (v376-RUL, Sharḥ al-Kāfiya al-Shāfiya): the bāb stays before it,
    «باب جمع التكسير › مدخل»; a «فصل» there is often about something else and is left to its own words. Taken by ``"headings": "table"``."""

    @classmethod
    def owns(cls, text: str) -> bool:
        return False            # by the feed's word only

    def lines(self, text):
        bab = None
        for i, pg, sec, kind, r in super().lines(text):
            if sec and norm(sec).startswith("باب "):
                bab = sec
            elif sec and bab and norm(sec) == "مدخل":
                sec = "%s › %s" % (bab, sec)
            yield i, pg, sec, kind, r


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
