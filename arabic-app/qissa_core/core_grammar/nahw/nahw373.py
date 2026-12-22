"""Two rules of the Alfiyya's Sharḥ on the finished iʿrāb line (v373-RULE) — the twin of reader.html's ``Nahw373``.

Found unread by the rule extractor's probes. Each reads plain facts of the words (:class:`Word`) and answers with what the word is:

* :meth:`Nahw373.wasf_at` — the waṣf raises its doer in the khabar's place after «لَيْسَ», «غَيْر» and a question noun, not after the hamza
  alone (Ibn ʿAqīl l. 1787); the waṣf singular, the noun a definite dual or sound plural;
* :meth:`Nahw373.in_at` — the noun in rafʿ after «إِنْ» is the doer of a dropped verb, never a mubtadaʾ (l. 4684).

``tests/test_nahw373.py`` holds the page's record (``fixtures/nahw373_page.json``, written by ``tools/nahw_page373.js``).
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any, Callable, Dict, List, Optional, Sequence

CITE = {"wasf373": ("بين أن يكون النفي بالحرف كما مثل أو بالفعل كقولك ليس قائم الزيدان", "ibn_aqil:1787"),
        "inFail373": ("وكذلك كل اسم مرفوع وقع بعد إن أو إذا فإنه مرفوع بفعل محذوف وجوبا", "ibn_aqil:4684")}


@dataclass(frozen=True)
class Word:
    """What the page says of a written word: its letters and marks, its kind, whether a jarr letter governs it, the participle it is, a stop after it."""

    w: str
    noun: bool = False
    verb: bool = False
    jarr: bool = False
    part: str = ""       # act | pass
    stop: bool = False


def flat(w: str) -> str:
    s = re.sub("[^ء-ي]", "", w)
    return re.sub("[أإآ]", "ا", s).replace("ى", "ي")


class Nahw373:
    @staticmethod
    def _at(r: Sequence[Word], i: int) -> Optional[Word]:
        return r[i] if 0 <= i < len(r) else None

    def wasf_at(self, r: Sequence[Word], i: int) -> Optional[Dict[str, Any]]:
        x, p, q = self._at(r, i), self._at(r, i - 1), self._at(r, i - 2)
        if not x or not p or not q or not x.noun or x.jarr or not p.noun or not p.part:
            return None
        if not flat(x.w).startswith("ال") or not re.search("(?:انِ?|ونَ?)$", x.w):
            return None
        lead = re.sub("^[وف](?=ليس|غير|كيف|متي|اين)", "", flat(q.w))
        if lead == "غير":
            if not p.w.endswith("ٍ") or not q.w.endswith("ُ"):
                return None
        elif not re.match("^(ليس|كيف|متي|اين)$", lead) or not p.w.endswith("ٌ"):
            return None
        if re.search("(?:ان|ون|ين|ات|ه)$", flat(p.w)):
            return None
        if i >= 3 and not r[i - 3].stop and flat(q.w) == lead and flat(r[i - 3].w) != "نحو":
            return None
        return {"rule": "wasf373", "kind": p.part}

    def in_at(self, r: Sequence[Word], i: int, hidden: Callable[[int], bool]) -> Optional[Dict[str, Any]]:
        x, p = self._at(r, i), self._at(r, i - 1)
        if not x or not p or not x.noun or x.jarr or not re.match("^[وف]?َ?إِ?(?:نْ|نِ|ن)$", p.w):
            return None
        if not (i == 1 or p.w[0] in "وف" or r[i - 2].stop) or not re.search("(?:ُ|ٌ|انِ|ونَ)$", x.w):
            return None
        for j in range(i + 1, min(len(r), i + 7)):
            y = r[j]
            if flat(y.w) in ("الا", "لما"):
                return None
            if y.verb:
                return {"rule": "inFail373", "verb": j} if hidden(j) else None
            if y.stop or y.noun and not y.jarr and not re.search("(?:ِ|ٍ|ينَ|هِ|هَا)$", y.w):
                return None
        return None

    def read(self, r: List[Word], hidden: Callable[[int], bool]) -> List[List[Any]]:
        """Every word a rule speaks of: [place, the waṣf's answer, the answer after إِنْ]."""
        out = []
        for i in range(len(r)):
            a, b = self.wasf_at(r, i), self.in_at(r, i, hidden)
            if a or b:
                out.append([i, a, b])
        return out
