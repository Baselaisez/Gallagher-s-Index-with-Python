"""Kāna and her sisters as a gate — ``NasikhGate`` of prototype/reader.html (v372-OOP).

``NasikhGate().family(row)`` names the sister a verb row is (``kana``, ``sara``, ``asbaha`` … ``laysa``, ``zala``, ``bariha``, ``fatia``,
``infakka``, ``dama``; the written forms of أَصْبَحَ / أَمْسَى / أَضْحَى / ظَلَّ / بَاتَ read as ``kana8``), or None — by its lemma where the
analyzer gave one (كَوَّنَ and كُنَّ with the women's nūn are no kāna), else by its written letters when the analyzer marked it ``kana`` or
the form is one of ``DabtEngine.KANA_FORMS``. The verbs of approach are not this gate's.

``NasikhGate().read(rows, i)`` decides whether the sister at ``i`` WORKS (``nasikh``) — ``by``:

* ``noKhabar`` — nothing after it in its clause: the khabar of kāna is not dropped, the verb is complete (كُنْ فَيَكُونُ، ذٰلِكَ لَا يَكُونُ);
* ``kunFaYakun`` — the command of creation and its answer, «be», «and it is»;
* ``always`` — kāna, ṣāra, aṣbaḥa … laysa need no condition;
* ``nafy`` / ``noNafy`` — zāla, bariḥa, fatiʾa, infakka work only after a negation (لَا، مَا، لَمْ، لَنْ، إِلَّا) — and انْفَكَّ عَنْ / بَرِحَ مِنْ
  («parted from») is complete; ``at`` the negation's row;
* ``ma`` / ``noMa`` — dāma works only after the maṣdar مَا.

It consults nothing: ``LEMMA`` / ``COND`` are its own tables and ``DabtEngine.KANA_FORMS`` a closed list (``gate_tables.py``).
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any, FrozenSet, Mapping, Optional, Sequence

from . import gate_tables as GT
from .text import fold_alef, js_str, letters, nfc, strip_ar, t

Row = Mapping[str, Any]


@dataclass(frozen=True)
class NasikhRead:
    fam: str
    nasikh: bool
    by: str
    at: Optional[int] = None   # None: the page leaves it unset (noKhabar, kunFaYakun, always)

    def as_page(self) -> Mapping[str, Any]:
        return {"fam": self.fam, "nasikh": self.nasikh, "by": self.by, "at": "-" if self.at is None else self.at}


_LAM_ANSWER = re.compile("^ل(?=(كان|كانت|كانوا|صار|صارت|اصبح|امسى|ظل|بات|يكون|تكون|نكون|اكون)$)")


class NasikhGate:
    def __init__(self, lemma: Optional[Mapping[str, str]] = None, cond: Optional[Mapping[str, str]] = None,
                 kana_forms: Optional[FrozenSet[str]] = None) -> None:
        self.lemma = GT.NASIKH_LEMMA if lemma is None else lemma
        self.cond = GT.NASIKH_COND if cond is None else cond
        self.kana_forms = frozenset(GT.KANA_FORMS) if kana_forms is None else kana_forms

    @staticmethod
    def b(x: Optional[Row]) -> str:
        """``NasikhGate.b``: the letters, the hamza seats folded."""
        return fold_alef(letters(js_str((x or {}).get("w"))))

    def family(self, r: Optional[Row]) -> Optional[str]:
        """``NasikhGate.family(row)``."""
        if not r or not str(r.get("kind") or "").startswith("verb") or r.get("kindNoun") or r.get("__kindNoun"):
            return None
        lm = fold_alef(letters(strip_ar(re.split(r"[()\s]", js_str(r.get("lemma")))[0])))
        if lm and self.lemma.get(lm):
            cell = r.get("cell") or {}
            if lm == "كان" and t("و[ً-ْ]*ّ|ّ[ً-ْ]*و", nfc(js_str(cell.get("form") or r.get("w")))):
                return None   # كَوَّنَ is another verb; كُنَّ is kāna with the nūn of women
            return self.lemma[lm]
        if lm:
            return None
        w = self.b(r)
        w = re.sub("^[وف](?=..)", "", w, count=1)
        w = re.sub("^ا(?=ليس)", "", w, count=1)
        w = _LAM_ANSWER.sub("", w, count=1)   # لَكَانَ: the lām of the answer
        if r.get("pk") != "kana" and w not in self.kana_forms:
            return None
        if t("^(ليس|ليست|ليسا|ليسوا|لست|لسنا|لستم|لسن|لستن)$", w):
            return "laysa"
        if t("^(زال|زالت|زالوا|زالا|يزال|تزال|نزال|ازال|يزالون|تزالون|يزل|تزل|نزل|ازل)$", w):
            return "zala"
        if t("^(دام|دامت|داموا|داما|دمت|دمنا|دمتم)$", w):
            return "dama"
        if t("^(برح|يبرح|تبرح|نبرح|فتئ|يفتا|يفتأ|انفك|ينفك|تنفك)$", w):
            return "fatia" if t("^(فتئ|يفتا|يفتأ)$", w) else ("infakka" if t("نفك", w) else "bariha")
        if t("^(كاد|كادت|كادوا|يكاد|تكاد|يكادون|اوشك|يوشك|عسى|طفق)$", w):
            return None   # the verbs of approach are not this gate's
        if t("^(صار|صارت|صاروا|يصير|تصير|نصير|اصير)$", w):
            return "sara"
        if t("^(اصبح|اصبحت|اصبحوا|يصبح|تصبح|امسى|امست|يمسي|تمسي|اضحى|اضحت|يضحي|ظل|ظلت|ظلوا|يظل|تظل|بات|باتت|يبيت)$", w):
            return "kana8"
        if t("^(كان|كانت|كانا|كانتا|كانوا|كن|كنت|كنا|كنتم|كنتما|كنتن|يكون|تكون|اكون|نكون|يكن|تكن|اكن|نكن|يك|تك|اك|نك)$", w):
            return "kana"
        return None

    def read(self, rows: Sequence[Row], i: int) -> Optional[NasikhRead]:
        """``NasikhGate.read(rows, i)``."""
        at = lambda j: rows[j] if 0 <= j < len(rows) else None   # noqa: E731 — the page's rows[j] (undefined off the ends)
        r = at(i)
        fam = self.family(r)
        if not fam:
            return None
        n = at(i + 1)
        if not n or t("[.؟!؛]$", js_str(r.get("w"))) or t("[.؟!؛]", js_str(r.get("punct"))):
            return NasikhRead(fam, False, "noKhabar")
        me, pv, nx = re.sub("^[وف]", "", self.b(r), count=1), self.b(at(i - 1)), self.b(n)
        if fam == "kana" and ((me == "يكون" and t("^[وف]?كن$", pv)) or (me == "كن" and t("^فيكون$", nx))):
            return NasikhRead(fam, False, "kunFaYakun")
        cond = self.cond.get(fam)
        if not cond:
            return NasikhRead(fam, True, "always")
        p = at(i - 1)
        pb = self.b(p)
        if cond == "nafy":
            ok = (bool(p) and (p.get("kind") or "") == "particle" and t("^[وف]?(لا|ما|لم|لن|الا)$", pb)
                  and not (t("^(infakka|bariha)$", fam) and t("^(عن|من)", self.b(n))))   # انْفَكَّ عَنْ، بَرِحَ مِنْ: «parted from», complete
            return NasikhRead(fam, ok, "nafy" if ok else "noNafy", i - 1 if ok else -1)
        ok = bool(p) and t("^[وف]?ما$", pb)
        return NasikhRead(fam, ok, "ma" if ok else "noMa", i - 1 if ok else -1)
