"""A grammar text → its rule records (v373-RULE)."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Iterator, List, Optional, Sequence, Tuple

from .recognisers import Recogniser, Statement, default
from .record import RuleRecord
from .sources import HEADING, VERSE, HeadedShamelaReader, TabledShamelaReader, Passage, Reader, reader_for
from .statements import StatementCutter, clean
from .text import Folded, words
from .cues import CONTINUES
from .vocabulary import Concept, Vocabulary

ROOT = Path(__file__).resolve().parents[2]


@dataclass
class Feed:
    """One file of a book: its path under the app's root and, where a file holds more than the author's text, the pages and chapters taken."""

    path: str
    first: Optional[int] = None       # the first file line read
    last: Optional[int] = None        # the last
    skip_sections: Tuple[str, ...] = ()
    woven: bool = False               # a commentary run through its matn (woven.py)
    strict_terms: bool = False        # words that only look like a term are passed over (vocabulary.ELSEWHERE)
    headings: str = ""                # the headings stand in the text (sources.HeadedShamelaReader, v376-RUL): "inline" = a paragraph's short head too, "bracket" = in brackets only, "table" = the bāb kept over its «مدخل»
    chapter_terms: bool = False       # the term is asked of the chapter first (chapter.py, v376-RUL)
    strict_rules: bool = False        # an argument, a pointer, a headless remark is no rule (argument.py, v376-RUL)


class RuleExtractor:
    """Reads any grammar or ṣarf text of ``research/sources``. By rule only; the Qurʾān index is optional (a unit test needs none)."""

    lang = "ar"
    #: the longest a statement grows by the witnesses that follow it
    joined = 80

    def __init__(self, vocabulary: Optional[Vocabulary] = None, recognisers: Optional[Sequence[Recogniser]] = None,
                 cutter: Optional[StatementCutter] = None, index: Optional[object] = None) -> None:
        self.voc = vocabulary or Vocabulary.load()
        self.index = index
        self.recognisers = list(recognisers) if recognisers is not None else default(index)
        self.cutter = cutter or StatementCutter()

    # ── one statement
    def statement(self, ar: str, *, id: str = "x", book: str = "", source: str = "", line: int = 1, page: Optional[str] = None,
                  section: Optional[str] = None, concepts: Optional[List[Concept]] = None) -> RuleRecord:
        r = RuleRecord(id=id, book=book, source=source, line=line, page=page, section=section, ar=clean(ar), lang=self.lang)
        f = Folded(r.ar)
        s = Statement(f, self.voc.mentions(f), concepts if concepts is not None else self.voc.of(section))
        if f.toks:
            for q in self.recognisers:
                q.read(s, r)
        else:
            r.why_raw = "no Arabic letter"
        return r

    # ── a text
    def passages(self, text: str, feed: Optional[Feed] = None, reader: Optional[Reader] = None) -> Iterator[Passage]:
        for p in (reader or reader_for(text)).read(text):
            ln = p.marks[0][1]
            if feed and (feed.first and ln < feed.first or feed.last and ln > feed.last or p.section and p.section in feed.skip_sections):
                continue
            yield p

    def extract(self, text: str, book: str, source: str, feed: Optional[Feed] = None, reader: Optional[Reader] = None) -> List[RuleRecord]:
        out: List[RuleRecord] = []
        memo = {}
        head: Optional[str] = None
        last: Optional[Passage] = None      # the passage the last record was cut from
        for p in self.passages(text, feed, reader):
            if p.kind == HEADING:
                head = p.text if len(p.text.split()) <= 14 else head
                continue
            if p.kind == VERSE:
                continue
            sec = p.section or head
            if sec not in memo:
                memo[sec] = self.voc.of(sec)
            for off, s in self.cutter.cut(p):
                if len(words(s)) < 2:
                    continue
                ln, pg = p.place(off)
                prev = out[-1] if out else None
                if prev and prev.section == sec and ln - prev.line <= 2 and words(s)[0] in CONTINUES and len(words(prev.ar)) <= 45:
                    # a reason or an example the source set on a line of its own belongs to the statement before it
                    out[-1] = self.statement(prev.ar + " " + s, id=prev.id, book=book, source=source, line=prev.line, page=prev.page, section=sec, concepts=memo[sec])
                    continue
                r = self.statement(s, id="%s:%d.%d" % (book, ln, sum(1 for x in out[-40:] if x.line == ln) + 1), book=book, source=source,
                                   line=ln, page=pg, section=sec, concepts=memo[sec])
                if not r.is_rule and prev and last is p and prev.is_rule and (r.examples or r.shawahid) and not r.rulings and len(words(prev.ar)) + len(words(s)) <= self.joined:
                    # the witnesses a long stretch was cut before are the last statement's own
                    r = self.statement(prev.ar + " " + s, id=prev.id, book=book, source=source, line=prev.line, page=prev.page, section=sec, concepts=memo[sec])
                    if r.is_rule:
                        out[-1] = r
                        continue
                    r = self.statement(s, id="%s:%d.%d" % (book, ln, sum(1 for x in out[-40:] if x.line == ln) + 1), book=book, source=source,
                                       line=ln, page=pg, section=sec, concepts=memo[sec])
                out.append(r)
                last = p
        return out

    def file(self, feed: Feed, book: str) -> List[RuleRecord]:
        plain, self.voc.strict = self.recognisers, feed.strict_terms
        if feed.woven:
            from .woven import woven
            self.recognisers = woven(self.index)
        if feed.chapter_terms:
            from .chapter import by_chapter
            self.recognisers = by_chapter(self.recognisers, self.voc)
        if feed.strict_rules:
            from .argument import Argument
            self.recognisers = self.recognisers + [Argument()]
        try:
            return self.extract((ROOT / feed.path).read_text(encoding="utf-8"), book, feed.path, feed, None if not feed.headings else TabledShamelaReader() if feed.headings == "table" else HeadedShamelaReader(feed.headings == "inline"))
        finally:
            self.recognisers, self.voc.strict = plain, False
