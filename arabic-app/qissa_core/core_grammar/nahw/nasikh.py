"""Kāna and her sisters as a gate — ``NasikhGate`` of prototype/reader.html (``NasikhGate.family`` / ``read`` / ``tamm372``).

The gate is one of the judges inside the vowelling decision (``DabtEngine.kanaGate327`` asks it for every row) and a reading gate the
Qawāʿid checker and the case twin consult: a deficient verb raises an ISM and owes a khabar, a complete one rests on its doer. It reads the
analyzer's rows (plain mappings, the page's row fields) and nothing else — the word, its lemma, its cell, the words beside it — so it is
twinned whole, with no oracle:

* ``family(row)`` names the sister a verb row is (``kana``, ``sara``, ``asbaha`` … ``laysa``, ``zala``, ``bariha``, ``fatia``, ``infakka``,
  ``dama``; the written forms of أَصْبَحَ / أَمْسَى / أَضْحَى / ظَلَّ / بَاتَ read as ``kana8``), or None — by its lemma where the analyzer gave
  one (كَوَّنَ and كُنَّ with the women's nūn are no kāna), else by its written letters when the analyzer marked it ``kana`` or the form is
  one of ``DabtEngine.KANA_FORMS``. The verbs of approach are not this gate's.
* ``read(rows, i)`` decides whether the sister at ``i`` WORKS (``nasikh``) — ``by``:

  - ``noKhabar`` — nothing after it in its clause: the khabar of kāna is not dropped, the verb is complete (كُنْ فَيَكُونُ، ذٰلِكَ لَا يَكُونُ);
  - ``kunFaYakun`` — the command of creation and its answer, «be», «and it is»;
  - ``noKhabarAfter`` / ``lammaJawab`` / ``saraIla`` — ``tamm``: the three frames (v372-ENG) where what stands AFTER the verb leaves nothing
    to be a khabar — «وَالْمُرَادُ بِالتَّامِّ: مَا يَكْتَفِي بِمَرْفُوعِهِ» (Ibn ʿAqīl l. 2690): «فَكَانَ الزَّوَاجُ», «فَلَمَّا أَصْبَحَ قَالَ»,
    «صَارَ هٰذَا إِلَيْكِ» (the page's switch ``NasikhGate.off372`` is ``tamm=False`` here);
  - ``lammaWaqt`` — ``tamm`` too (v489): «فَلَمَّا كَانَ بَعْدَ سَاعَةٍ», a time and no ism after it;
  - ``always`` — kāna, ṣāra, aṣbaḥa … laysa need no condition;
  - ``nafy`` / ``noNafy`` — zāla, bariḥa, fatiʾa, infakka work only after a negation (لَا، مَا، لَمْ، لَنْ، إِلَّا) — and انْفَكَّ عَنْ /
    بَرِحَ مِنْ («parted from») is complete; ``at`` the negation's row;
  - ``ma`` / ``noMa`` — dāma works only after the maṣdar مَا.

``LEMMA`` / ``COND`` and ``DabtEngine.KANA_FORMS`` are the page's tables (``gate_tables.py``, generated from the page); a caller may hand in
its own ``kana_forms`` (the decision's dump carries the page's). Held to the page on every row of every authored sentence of the shelf by
tools/decide_agree.py («v372-ENG — the decision's twins agree») and tools/gates_agree372.py («v372-OOP — the reading gates' twins agree»).
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any, Dict, FrozenSet, Mapping, Optional, Sequence

from . import gate_tables as GT
from .text import fold_alef, js_str, letters, nfc, strip_ar, t

Row = Mapping[str, Any]


@dataclass(frozen=True)
class NasikhRead:
    """What the gate says of one verb: its family, deficient (``nasikh``) or complete, the rule, and the particle the rule stands on."""

    fam: str
    nasikh: bool
    by: str
    at: Optional[int] = None   # None: the page leaves it unset (every rule but nafy / ma)

    def as_page(self) -> Dict[str, Any]:
        """The page's object as JSON writes it (an unset ``at`` is left out)."""
        out: Dict[str, Any] = {"fam": self.fam, "nasikh": self.nasikh, "by": self.by}
        if self.at is not None:
            out["at"] = self.at
        return out


_LAM_ANSWER = re.compile("^ل(?=(كان|كانت|كانوا|صار|صارت|اصبح|امسى|ظل|بات|يكون|تكون|نكون|اكون)$)")
_PUNCT = re.compile('[«»"،؛.:!؟]')
_ILA = "^(الى|الي)(ه|ها|هم|هما|هن|ك|كم|كما|كن|نا)?$"


def _is_v(x: Optional[Row]) -> bool:
    return bool(x) and str(x.get("kind") or "").startswith("verb") and not (x.get("kindNoun") or x.get("__kindNoun"))


def _is_n(x: Optional[Row]) -> bool:
    return bool(x) and str(x.get("kind") or "").startswith("noun")


def _f(x: Optional[Row]) -> str:
    """The word, NFC, its quotation marks and stops off (the page's ``F``)."""
    return _PUNCT.sub("", nfc(js_str((x or {}).get("w"))))


def _e(x: Optional[Row]) -> str:
    """… and its shadda off (the page's ``E``)."""
    return _f(x).replace("\u0651", "")


class NasikhGate:
    TAMM = ("noKhabarAfter", "lammaJawab", "saraIla", "lammaWaqt")

    def __init__(self, kana_forms: Optional[FrozenSet[str]] = None, *, lemma: Optional[Mapping[str, str]] = None,
                 cond: Optional[Mapping[str, str]] = None, tamm: bool = True) -> None:
        self.kana_forms = frozenset(GT.KANA_FORMS) if kana_forms is None else kana_forms
        self.lemma = GT.NASIKH_LEMMA if lemma is None else lemma
        self.cond = GT.NASIKH_COND if cond is None else cond
        self.tamm_on = tamm   # the page's switch NasikhGate.off372, the other way round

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

    def tamm(self, rows: Sequence[Row], i: int, fam: str) -> Optional[str]:
        """``NasikhGate.tamm372(rows, i, fam)``: the frame that makes the verb complete by what stands after it (v372-ENG), or None."""
        if not self.tamm_on:
            return None
        at = lambda j: rows[j] if 0 <= j < len(rows) else None   # noqa: E731 — the page's rows[j] (undefined off the ends)
        r, n = at(i), at(i + 1)
        if not r or not n:
            return None
        me = self.b(r)
        core = re.sub("^[وف](?=..)", "", me, count=1)
        if (fam == "kana" and t("^(كان|كانت)$", core) and (i == 0 or core != me) and _is_n(n) and not n.get("afterJarr") and not n.get("enc")
                and not t("^(ma|man|mawsul|ishara|pron)$", js_str(n.get("pk")))):
            raf = t("[ٌُ]$", _e(n)) or (not t("[ً-ْ]", _f(n)) and t("^[وفبكل]?(ال|لل)", self.b(n)))
            end = i + 2
            while (end < len(rows) and end <= i + 3 and _is_n(rows[end]) and not rows[end].get("afterJarr")
                   and t("[ٍِ]$", _e(rows[end])) and not t("^[وف]", self.b(rows[end]))):
                end += 1   # its muḍāf ilayh
            if raf and end >= len(rows):
                return "noKhabarAfter"
        if (fam == "kana" and me == "كان" and i > 0 and t("^[وف]?لما$", self.b(at(i - 1))) and t("^(بعد|قبل)$", self.b(n)) and not n.get("enc") and _is_n(at(i + 2))):
            e9 = i + 3   # (v489) «فَلَمَّا كَانَ بَعْدَ سَنَةٍ أَتَاهُ»: a time and its muḍāf ilayh, then the end or the answer; the time hangs on the complete verb
            while (e9 < len(rows) and _is_n(rows[e9]) and not rows[e9].get("afterJarr") and t("[ٍِ]$", _e(rows[e9])) and not t("^[وف]", self.b(rows[e9]))):
                e9 += 1
            if e9 >= len(rows) or (_is_v(rows[e9]) and js_str((rows[e9].get("cell") or {}).get("tense")) == "mazi"):
                return "lammaWaqt"
        if (t("^(اصبح|اصبحت|امسى|امست|اضحى|اضحت)$", me) and i > 0 and t("^[وف]?لما$", self.b(at(i - 1))) and _is_v(n)
                and js_str((n.get("cell") or {}).get("tense")) == "mazi" and not self.family(n)):
            return "lammaJawab"
        if fam == "sara" and t("^(صار|صارت|يصير|تصير)$", core):
            def ila(x: Optional[Row]) -> bool:
                return bool(x) and (x.get("kind") or "") == "particle" and t(_ILA, self.b(x))
            if ila(n) or (ila(at(i + 2)) and _is_n(n) and not n.get("afterJarr") and not t("(?:ً|ًا|[ء-ي]َ)$", _e(n))):
                return "saraIla"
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
        by = self.tamm(rows, i, fam)
        if by:
            return NasikhRead(fam, False, by)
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


__all__ = ["NasikhGate", "NasikhRead"]
