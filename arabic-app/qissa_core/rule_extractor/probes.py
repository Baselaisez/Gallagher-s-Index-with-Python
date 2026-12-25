"""From a record to a question for the engines (v373-RULE).

A probe is built from the book's OWN example and what the book says of it — never from an engine:

* ``office``   «فزيدٌ مبتدأ»: the sentence, the word, the office the author gives it (strong: the book names the word);
* ``bab``      a ruling about an office, and its example sentence: some word of it must be given that office (weaker);
* ``ilal``     «X أصله Y» with Y vowelled: the iʿlāl engine must turn Y into X;
* ``tasgir`` / ``nisba``  a word and its diminutive / its nisba standing beside it in those chapters: the engine must build it.

A verse is never a probe (the locked role set is verses of poetry), nor an āya of a sūra held for development or locked for the vowels, nor
five words of the locked ḥadīth test (asked by hash).
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any, Callable, Dict, Iterable, List, Optional, Sequence, Tuple

from .record import RuleRecord
from .text import Folded, norm, words
from .vocabulary import Vocabulary

OFFICES = {"mubtada", "khabar", "fail", "naib-fail", "maful-bih", "maful-mutlaq", "maful-lah", "maful-maah", "maful-fih", "hal", "tamyiz", "istithna", "badal", "naat",
           "tawkid", "atf", "nida", "kana", "inna", "la-jins", "ma-laysa", "muqaraba", "asma-afal", "tajjub", "madh", "mamnu", "idafa", "ishtighal", "ikhtisas", "zann", "tafdil",
           "jazm-shart", "irab-fil", "qasam", "mawsul", "ishara", "mudmar"}
STOP = frozenset("قال قيل علي الي اليه لا ما في من عن هذا ذلك التي الذي قلت تقول يقال كان جاء شاء وقال فقال فقيل وعلي".split())
MARK = re.compile("[\u064b-\u0652]")
_W = re.compile("[ء-يٱ][ء-يٱ\u064b-\u0652\u0670]*")
HAM = str.maketrans("أإآؤئٱ", "ءءءءءا")


@dataclass
class Probe:
    t: str
    rec: str
    s: str = ""
    w: str = ""
    want: str = ""
    strong: bool = False

    def as_json(self) -> Dict[str, Any]:
        return {k: v for k, v in self.__dict__.items() if v not in ("", False)}


def vowelled(w: str, least: int = 2) -> bool:
    return len(MARK.findall(w)) >= least


def letters(w: str) -> str:
    """The letters with the hamza kept and its seat folded (سماء is no سما)."""
    return MARK.sub("", w).translate(HAM).replace("ى", "ي").replace("ـ", "")


def is_tasgir(a: str, b: str) -> bool:
    """Whether ``b`` has the diminutive's shape over ``a``'s first two letters — by the scale فُعَيْل, no engine asked."""
    x, y = letters(a), letters(b)
    if len(x) < 2 or len(y) < 4 or len(y) > len(x) + 3 or y[2] != "ي" or x[0] != y[0]:
        return False
    if not (x[1] == y[1] or x[1] in "اويء" and y[1] in "ويء"):
        return False
    m = re.match("^[ء-ي]([\u064b-\u0652]*)[ء-ي]([\u064b-\u0652]*)[ء-ي]([\u064b-\u0652]*)", b)
    if m and (m.group(1) and "ُ" not in m.group(1) or m.group(2) and "َ" not in m.group(2)):
        return False
    if any(c not in x and not (c == "ه" and x.endswith("اء")) for c in y if c not in "اويءة"):
        return False                                    # a letter the word has not: they are two words
    return x != y and sum(1 for c in set(x) if c in y and c not in "اويءه") >= max(1, len({c for c in x if c not in "اويءةه"}) - 2)


def is_nisba(a: str, b: str) -> bool:
    """Whether ``b`` is ``a`` with the nisba's yāʾ: its last letter yāʾ, the first two of ``a`` kept."""
    x, y = letters(a), letters(b)
    if len(x) < 2 or len(y) < 3 or y[-1] != "ي" or x[0] != y[0] or x == y or x == y[:-1] + "ه" and False:
        return False
    if any(c not in x and c != "ز" for c in y if c not in "اويء"):
        return False
    if vowelled(b, 1) and not re.search("ي[ِ]?ّ|ى[ِ]?ّ|[يى]$", b):
        return False
    core = [c for c in x if c not in "اويءةه"]
    return len(y) <= len(x) + 2 and all(c in y for c in core) and (x[1] == y[1] or x[1] in "اوي") and x[-1] != "ي" or (x[-1] == "ي" and "وي" == y[-2:] and all(c in y for c in core))


def is_origin(w: str, asl: str) -> bool:
    """A form and its origin are one word: near in length, and of its sound letters at least two (or all) are shared."""
    x, y = letters(w), letters(asl)
    a, b = {c for c in x if c not in "اويءة"}, {c for c in y if c not in "اويءة"}
    return x != y and abs(len(x) - len(y)) <= 3 and (len(a & b) >= 2 or a == b)


class ProbeBuilder:
    def __init__(self, vocabulary: Vocabulary, index: Optional[Any] = None, locked: Optional[Callable[[Sequence[str]], bool]] = None) -> None:
        self.voc = vocabulary
        self.index = index
        self.locked = locked

    # ── naḥw
    def _allowed(self, s: str) -> bool:
        if " ... " in s or "*" in s or "…" in s:
            return False
        if self.voc.mentions(Folded(s)) and any(m.concept.weight >= 1 or m.concept.id in ("haraka", "ism", "fil", "huruf") for m in self.voc.mentions(Folded(s))):
            return False                                # the author's own prose, not his example
        if self.locked and self.locked(words(s)):
            return False
        if self.index is not None:
            ref = self.index.find(s, marked=False)
            if ref and not self.index.usable(ref):
                return False
        return True

    def _sentences(self, r: RuleRecord) -> List[str]:
        out = [e for e in r.examples if 2 <= len(words(e)) <= 9]
        if self.index is not None:
            for x in r.shawahid:
                if x["kind"] == "aya" and x.get("ref") and 2 <= len(words(x["ar"])) <= 12:
                    s, a = (int(v) for v in x["ref"].split(":"))
                    if self.index.usable((s, a)):
                        out.append(x["ar"])
        return [s for s in out if self._allowed(s)]

    def nahw(self, r: RuleRecord) -> List[Probe]:
        out: List[Probe] = []
        sents = self._sentences(r)
        for x in r.named:
            c = self.voc.concepts.get(x["term"])
            w = norm(x["w"])
            s = next((s for s in sents if w in words(s)), None)
            if s and c and c.role:
                out.append(Probe("office", r.id, s=s, w=next(z for z in s.split() if norm(z).strip("،.:؛») ") == w) if any(norm(z).strip("،.:؛») ") == w for z in s.split()) else x["w"], want=c.role, strong=True))
        if r.about is not None:                          # a woven commentary: each example's own office, not the statement's subject
            strong = {p.s for p in out}
            for x in r.about if r.is_rule and not r.schools else []:
                role = self.voc.concepts[x["term"]].role
                if role and x["term"] in OFFICES and x["ar"] in sents and x["ar"] not in strong:
                    out.append(Probe("bab", r.id, s=x["ar"], want=role))
            return out
        if not out and r.is_rule and r.term and r.term["id"] in OFFICES and (r.term["via"] != "section" or r.lang == "tr") and not any(x.get("neg") for x in r.rulings) and not r.schools and not r.exceptions:
            role = self.voc.concepts[r.term["id"]].role
            if role and sents:
                out.append(Probe("bab", r.id, s=sents[0], want=role))
        return out

    # ── ṣarf
    def sarf(self, r: RuleRecord) -> List[Probe]:
        out: List[Probe] = []
        for o in r.origins:
            if o["w"][:1] in "وف" and norm(o["asl"])[:1] not in ("و", "ف") and norm(o["w"][1:])[:1] == norm(o["asl"])[:1]:      # «وقيلَ أصلُه قُوِلَ»: the joiner is the author's
                o = {**o, "w": re.sub("^[وف][\u064b-\u0652]*", "", o["w"])}
            if o["w"] and vowelled(o["asl"], 2) and vowelled(o["w"], 1) and " " not in o["w"] + o["asl"] and "..." not in o["asl"] and is_origin(o["w"], o["asl"]):
                out.append(Probe("ilal", r.id, w=o["w"], s=o["asl"], strong=True))
        out += self.pairs(r)
        return out

    def pairs(self, r: RuleRecord) -> List[Probe]:
        topics = set(r.topics[:1]) | ({r.term["id"]} if r.term else set())
        sec = {c.id for c in self.voc.of(r.section)}
        kind = "tasgir" if "tasghir" in topics | sec else "nisba" if "nasab" in topics | sec else None
        if not kind:
            return []
        if re.search("ترخيم|شذ|شواذ|ولا يقاس|غير لفظ", norm(r.ar)):
            return []                                   # heard forms, and the diminutive of clipping: not the chapter's rule
        test = is_tasgir if kind == "tasgir" else is_nisba
        toks = [m.group(0) for m in _W.finditer(r.ar)]
        out: List[Probe] = []
        for i, a in enumerate(toks):
            a0 = a
            if norm(a)[:1] in ("و", "ف", "ك", "ب", "ل") and len(letters(a)) > 3:
                a0 = re.sub("^[وفكبل][\u064b-\u0652]*", "", a)
            for j in (i + 1, i + 2):
                if j >= len(toks):
                    break
                if j == i + 2 and norm(toks[i + 1]) not in ("و", "علي", "تقول", "قلت", "قالوا", "نحو", "فتقول", "فقالوا", "فقلت", "صغر", "تصغيره"):
                    continue
                if self.voc.mentions(Folded(a)) or norm(a) in STOP:
                    break
                hit = next((x for x in dict.fromkeys((a, a0)) if test(x, toks[j])), None)
                if hit and len(letters(hit)) >= 2:
                    out.append(Probe(kind, r.id, w=hit, want=toks[j], strong=i > 0 and norm(toks[i - 1]) in ("في", "تصغير", "الي", "تقول", "نحو")))
                    break
        return out

    def build(self, records: Iterable[RuleRecord]) -> List[Probe]:
        seen, out = set(), []
        for r in records:
            for p in (self.sarf(r) if r.science == "sarf" or r.origins else []) + (self.nahw(r) if r.science == "nahw" else []):
                k = (p.t, norm(p.s), letters(p.w), letters(p.want))
                if k not in seen:
                    seen.add(k)
                    out.append(p)
        return out
