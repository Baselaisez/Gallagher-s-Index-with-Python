"""The grammarians' vocabulary (v372-QWD) — the twin of reader.html's ``Istilah372``.

The classical iʿrāb books speak in their own words — مَحْذُوف، مُبْتَدَأ، زَائِدَة، مَنْصُوب، مَاضٍ، ثَانٍ — and on the owner's 300 iʿrāb passages
these were most of the 7.4 % of words the lexicon did not know. ``content/rules/iarab_terms.json`` (v372-DATA) lists the 218 terms;
``content/rules/istilah372.json`` holds the words of those terms that no glossary of the shelf owns (root, pos, kind, gloss).

Computed here by rule, as on the page:

* the **wazn** — the root's letters seated in ف ع ل in order, the hamza seats folded, every other letter an augment of سألتمونيها
  (:meth:`Istilah.mizan`); a head whose weak radical turned or fell carries the books' scale and the computation must be silent there;
* the **forms** — the feminine (ـَة; a manqūṣ ـِيَة; a maqṣūr ـَاة), its sound plural (ـَات), the recited plural, the definite twin;
* the **reach** — a written word peeled as the noun lexicon peels it (:meth:`Istilah.candidates`).

``tests/test_istilah.py`` holds the page's own dump (``fixtures/istilah_page.json``, made by ``tools/istilah_page372.js``) to this class.
"""

from __future__ import annotations

import json
import re
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Tuple

CONTENT = Path(__file__).resolve().parents[3] / "content" / "rules"
MARKS = re.compile("[\u064b-\u0652\u0670]")
ZIYADA = frozenset("سألتمونيهاٱإأآةء")
HAMZA = str.maketrans("أإآؤئ", "ءءءءء")
TAILS = ("هما", "كما", "هم", "هن", "كم", "كن", "نا", "ها", "ه", "ك")


def nfc(x: object) -> str:
    return unicodedata.normalize("NFC", "" if x is None else str(x))


def bare(x: str) -> str:
    return "".join(ch for ch in MARKS.sub("", nfc(x)) if "ء" <= ch <= "ي")


def fold(x: str) -> str:
    return (x or "").translate(HAMZA)


def citation(w: str) -> str:
    parts = [p for p in re.split(r"[()\s]", nfc(w)) if p]
    return parts[0] if parts else ""


def definite(w: str) -> str:
    m = re.search(r"\((\S+)\)", nfc(w))
    return m.group(1) if m else ""


def feminine(c: str) -> str:
    c = nfc(c)
    if c.endswith("ٍ"):
        return nfc(c[:-1] + "ِيَة")
    if c.endswith("ًى"):
        return nfc(c[:-2] + "َاة")
    return nfc(c + "َة")


def feminine_plural(f: str) -> str:
    f = nfc(f)
    return nfc(f[:-1] + "ات") if re.search("َّ?ة$", f) else ""


@dataclass
class Head:
    """One word of the grammarians that the shelf's glossaries do not own."""

    lemma: str
    cit: str
    root: str
    pos: str
    kind: str
    gloss: Dict[str, str]
    wazn: str
    wazn_by: str            # «rule» (computed) or «book» (the books' scale, where a weak radical turned or fell)
    computed: str           # what the rule gives ('' where it cannot seat the root)
    no_index: bool
    hold: str = ""          # kept out of the page's noun index for a measured reason (the vowelling misreads a formula once it is known)
    forms: List[Tuple[str, str, str]] = field(default_factory=list)   # (bare key, form, written)

    @property
    def verbal(self) -> bool:
        return self.kind in ("masdar", "fail", "maful")


@dataclass(frozen=True)
class Term:
    """One term of iarab_terms.json: the word as the books write it, what kind of term, its meaning, the app's label."""

    term: str
    category: str
    meaning: str
    label: Optional[str]


@dataclass(frozen=True)
class Hit:
    head: Head
    form: str
    key: str
    written: str


class Istilah:
    """The heads, their forms, and the peel that reaches them from a written word."""

    def __init__(self, heads: List[Head], terms: List[Term]) -> None:
        self.heads = heads
        self.terms = terms
        self._ix: Dict[str, Tuple[Head, str, str]] = {}
        for h in heads:
            for k, form, written in h.forms:
                self._ix.setdefault(k, (h, form, written))

    @staticmethod
    def mizan(word: str, root: str) -> str:
        rs = [r for r in fold(nfc(root)).split() if r]
        if not 3 <= len(rs) <= 4:
            return ""
        scale = ["ف", "ع", "ل"] if len(rs) == 3 else ["ف", "ع", "ل", "ل"]
        ri, out = 0, ""
        for ch in citation(word):
            if MARKS.match(ch):
                out += ch
                continue
            if ri < len(rs) and fold(ch) == rs[ri]:
                out += scale[ri]
                ri += 1
                continue
            if ch not in ZIYADA:
                return ""
            out += ch
        return nfc(out) if ri == len(rs) else ""

    @classmethod
    def head_of(cls, h: dict) -> Head:
        cit = citation(h["w"])
        wz = cls.mizan(cit, h["root"])
        e = Head(lemma=nfc(h["w"]), cit=cit, root=h["root"], pos=h.get("pos") or "noun", kind=h.get("kind") or "ism",
                 gloss={"en": h.get("en", ""), "tr": h.get("tr", "")}, wazn=h.get("wazn") or wz,
                 wazn_by="book" if h.get("wazn") else "rule", computed=wz, no_index=bool(h.get("noIndex")),
                 hold=h.get("hold") or "")

        def add(written: str, form: str) -> None:
            k = bare(written)
            if k and not any(f[0] == k for f in e.forms):
                e.forms.append((k, form, nfc(written)))

        add(cit, "masc")
        if definite(h["w"]):
            add(definite(h["w"]), "masc")
        if h.get("fem"):
            f = feminine(cit)
            add(f, "fem")
            fp = feminine_plural(f)
            if fp:
                add(fp, "fempl")
        for p in h.get("pl") or []:
            add(p, "pl")
        return e

    @classmethod
    def load(cls, rules: Path = CONTENT) -> "Istilah":
        heads = json.loads((rules / "istilah372.json").read_text(encoding="utf-8"))["heads"]
        terms = json.loads((rules / "iarab_terms.json").read_text(encoding="utf-8"))["terms"]
        return cls([cls.head_of(h) for h in heads],
                   [Term(t["term"], t["category"], t.get("meaning", ""), t.get("label")) for t in terms])

    @staticmethod
    def candidates(word: str) -> List[str]:
        b = bare(word)
        out: List[str] = []

        def push(x: str) -> None:
            if x and len(x) >= 2 and x not in out:
                out.append(x)

        heads = [b] + ([b[1:]] if b[:1] in ("و", "ف") and len(b) > 3 else [])
        stems: List[str] = []
        for h in heads:
            stems.append(h)
            if h.startswith("لل") and len(h) > 4:
                stems.append(h[2:])
            if h[:1] in ("ب", "ل", "ك") and len(h) > 3:
                stems.append(h[1:])
        for s in list(stems):
            if s.startswith("ال") and len(s) > 4:
                stems.append(s[2:])
        for s in stems:
            push(s)
            if s.endswith("ا") and len(s) >= 4:
                push(s[:-1])
            t = next((t for t in TAILS if s.endswith(t)), None)
            if t and len(s) - len(t) >= 3:
                h = s[:-len(t)]
                push(h[:-1] + "ة" if h.endswith("ت") else h)
        return out

    def lookup(self, word: str) -> Optional[Hit]:
        for c in self.candidates(word):
            got = self._ix.get(c) or self._ix.get(fold(c))
            if got:
                return Hit(got[0], got[1], c, got[2])
        return None

    def indexed(self) -> List[Tuple[str, str]]:
        """What goes into the page's noun index (before the shelf's keys are subtracted): (key, form) of every head neither noIndex nor held."""
        return [(k, form) for h in self.heads if not (h.no_index or h.hold) for k, form, _ in h.forms if form in ("masc", "pl")]

    def is_term(self, row: dict) -> bool:
        """The page's ``termOf``: a noun row whose lemma, or whose written word peeled, is a term of one word."""
        if not str(row.get("kind") or "").startswith("noun") or row.get("pk"):
            return False
        singles = {re.sub("^ال(?=...)", "", bare(t.term)) for t in self.terms if len(nfc(t.term).split()) == 1}
        keys = [re.sub("^ال(?=...)", "", bare(citation(row["lemma"])))] if row.get("lemma") else []
        return any(k in singles for k in keys + self.candidates(row["w"]))

    def prose(self, rows: List[dict], owned: "set[str]") -> List[Tuple[int, str]]:
        """(v379) A head a story's glossary owns too (``owned``: their citation forms) keeps the term's sense where the sentence holds one more
        term: [(index, citation)]. In a story the glossary's sense answers."""
        out: List[Tuple[int, str]] = []
        for i, r in enumerate(rows):
            if not str(r.get("kind") or "").startswith("noun") or r.get("pk") or r.get("enc"):
                continue
            h = self.lookup(r["w"])
            if h and not h.head.hold and h.head.cit in owned and any(self.is_term(x) for j, x in enumerate(rows) if j != i):
                out.append((i, h.head.cit))
        return out

    def term_words(self) -> Dict[str, List[str]]:
        """Every term's words, the closed-class words left out — what must be a head here or on the shelf."""
        closed = {"من", "ما", "لم", "لا", "له", "به", "فيه", "معه", "عليه", "منه", "إليه", "لأجله", "أجله", "يسم", "فاعله", "و"}
        out: Dict[str, List[str]] = {}
        for t in self.terms:
            ws = [bare(w) for w in nfc(t.term).split()]
            out[t.term] = [w[2:] if w.startswith("ال") and len(w) > 3 else w for w in ws if w and w not in closed]
        return out
