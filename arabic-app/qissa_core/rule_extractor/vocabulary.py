"""What the grammarians speak of (v373-RULE): a word or a phrase of a statement → the concept it names.

The concepts are ``qissa_core/data/rule_vocab.json``; the 218 terms of ``content/rules/iarab_terms.json`` and the heads of
``istilah372.json`` (v372) are read beside them, so a term added there is known here. A term no concept holds keeps its own id
(``t:<term>``): known as a grammarian's word, of no bāb.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Mapping, Optional, Sequence, Tuple

from .text import Folded, norm, peel, unpronoun, words

ROOT = Path(__file__).resolve().parents[2]
VOCAB = ROOT / "qissa_core/data/rule_vocab.json"
TERMS = ROOT / "content/rules/iarab_terms.json"
HEADS = ROOT / "content/rules/istilah372.json"


#: words that only look like a term once a pronoun or a letter is taken off («التي» → آلة, «امرئ» → أمر, «لعلّه»)
NO_TERM = frozenset("التي الذي الذين واللات اللات امري وامري امرء لعله ولعله لعلهم ولعلهم حاله حالها بحاله بحالها علمه علمنا علمت علموا كلامهم كلامه امرها".split())


#: a word of a term that is not the term where it stands (v374-QWD, read on al-Jāmī and Qaṭr al-Nadā): concept → does (word, the word before, the word after) say so?
ELSEWHERE = {
    "hal": lambda w, p, n: w in ("احوال", "الاحوال", "حال", "حالا", "حالي") and (n in ("الرفع", "النصب", "الجر", "الجزم", "الوقف", "الوصل", "الاضافه", "كونه", "كونها", "التركيب", "الافراد")
                                                                                 or p in ("في", "علي", "كل", "او", "باي") or w.endswith("احوال")),   # «في حال الرفع», «ماضيا كان أو حالا»
    "amr": lambda w, p, n: w in ("امور", "الامور", "امورا") or n in ("اخر", "غير", "واحد", "زائد", "مرتقب", "خارج", "معنوي", "لفظي") or p in ("هذا", "اول", "ثاني", "اربعه", "ثلاثه", "خمسه"),
    "qasam": lambda w, p, n: w in ("قسم", "قسما", "اقسام", "الاقسام", "قسمان", "قسمين", "اقسامه", "اقسامها") or p in ("هذا", "بهذا", "لهذا") or n in ("الاول", "الثاني", "الثالث", "الرابع", "الاخير", "من"),
    "maqsur-mamdud": lambda w, p, n: w == "القصر",                                      # «يصح القصر»: the restriction, not the shortened alif
    "marifa": lambda w, p, n: w in ("تعريف", "تعريفه", "تعريفها", "وتعريفه", "لتعريف"),          # «تعريف الكلمة»: its definition
}


@dataclass(frozen=True)
class Concept:
    id: str
    sci: Optional[str]
    weight: int
    role: Optional[str] = None


@dataclass(frozen=True)
class Mention:
    concept: Concept
    at: int       # first word
    to: int       # one past the last


class Vocabulary:
    def __init__(self, concepts: Sequence[Mapping[str, object]], extra: Sequence[str] = ()) -> None:
        self.strict = False            # a feed's ``"strict_terms": true``: ELSEWHERE is asked (the four books of v373 are read as they were frozen)
        self.concepts: Dict[str, Concept] = {}
        self._forms: Dict[str, List[Tuple[Tuple[str, ...], Concept]]] = {}
        for c in concepts:
            k = Concept(str(c["id"]), c.get("sci"), int(c.get("w", 1)), c.get("role") or None)   # type: ignore[arg-type]
            self.concepts[k.id] = k
            for f in c["forms"]:   # type: ignore[union-attr]
                self._add(tuple(f.split()), k)
        for t in extra:
            f = tuple(norm(t).split())
            if f and not any(x[0] == f for x in self._forms.get(f[0], [])):
                self._add(f, Concept("t:" + " ".join(f), "nahw", 0))
        for v in self._forms.values():
            v.sort(key=lambda x: -len(x[0]))

    def _add(self, form: Tuple[str, ...], c: Concept) -> None:
        form = tuple(w[2:] if w.startswith("ال") and len(w) > 4 else w for w in form)
        self._forms.setdefault(form[0], []).append((form, c))

    @classmethod
    def load(cls) -> "Vocabulary":
        v = json.loads(VOCAB.read_text(encoding="utf-8"))["concepts"]
        t = [x["term"] for x in json.loads(TERMS.read_text(encoding="utf-8"))["terms"]]
        h = [x["w"].split("(")[0].strip() for x in json.loads(HEADS.read_text(encoding="utf-8"))["heads"]]
        return cls(v, t + h)

    @staticmethod
    def _shapes(n: str, last: bool) -> List[str]:
        out = peel(n)
        if last:
            out = out + [y for x in out for y in unpronoun(x)]
        return out

    def mentions(self, f: Folded) -> List[Mention]:
        """Every concept the statement names, the longest phrase at each word."""
        out: List[Mention] = []
        i, n = 0, len(f.toks)
        while i < n:
            if f.toks[i].n in NO_TERM:
                i += 1
                continue
            hit = None
            for first in self._shapes(f.toks[i].n, True):
                for form, c in self._forms.get(first, ()):
                    k = len(form)
                    if i + k > n or (hit and k <= hit.to - hit.at):
                        continue
                    if k > 1 and first not in peel(f.toks[i].n):
                        continue
                    if all(form[j] in self._shapes(f.toks[i + j].n, j == k - 1) for j in range(1, k)):
                        hit = Mention(c, i, i + k)
            if hit:
                no = ELSEWHERE.get(hit.concept.id) if self.strict else None
                if no and hit.to == i + 1 and no(f.toks[i].n, f.toks[i - 1].n if i else "", f.toks[i + 1].n if i + 1 < n else ""):
                    i += 1
                    continue
                out.append(hit)
                i = hit.to
            else:
                i += 1
        return out

    def of(self, text: Optional[str]) -> List[Concept]:
        """The concepts a heading names, the weightiest first."""
        ms = self.mentions(Folded(text or ""))
        seen: Dict[str, Concept] = {}
        for m in sorted(ms, key=lambda m: -m.concept.weight):
            seen.setdefault(m.concept.id, m.concept)
        return list(seen.values())
