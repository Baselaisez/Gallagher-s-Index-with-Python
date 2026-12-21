"""``NasikhGate`` — is this verb of kāna's family deficient here, or complete? (v372-ENG; the page: ``NasikhGate.family`` / ``read`` / ``tamm372``).

The gate is one of the judges inside the vowelling decision (``DabtEngine.kanaGate327`` asks it for every row): a deficient verb raises an
ISM and owes a khabar, a complete one rests on its doer. It reads the analyzer's rows and nothing else — the word, its lemma, its cell, the
words beside it — so it is twinned whole, with no oracle:

* ``family``  which sister the verb is (kāna, ṣāra, the eight of kāna's hours, laysa, the four that need a negation, dāma), or none;
* ``read``    deficient or complete, and by which rule: nothing after it (``noKhabar``), «كُنْ فَيَكُونُ» (``kunFaYakun``), the negation
  زَالَ / بَرِحَ / فَتِئَ / اِنْفَكَّ owe (``nafy`` / ``noNafy``), the «مَا» of دَامَ (``ma`` / ``noMa``), and
* ``tamm``    the three frames of v372 where what stands AFTER the verb leaves nothing to be a khabar — «وَالْمُرَادُ بِالتَّامِّ: مَا يَكْتَفِي
  بِمَرْفُوعِهِ» (Ibn ʿAqīl l. 2690): ``noKhabarAfter`` «فَكَانَ الزَّوَاجُ», ``lammaJawab`` «فَلَمَّا أَصْبَحَ قَالَ», ``saraIla`` «صَارَ هٰذَا إِلَيْكِ».

``kana_forms`` is the page's ``DabtEngine.KANA_FORMS`` (data, handed in). Held to the page on every row of every authored sentence of the
shelf by tools/decide_agree.py (the check «v372-ENG — the decision's twins agree»).
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any, Dict, FrozenSet, Optional, Sequence

from .case import Row, nfc, strip_ar

_HARAKAT = "\u064b-\u0652"


@dataclass(frozen=True)
class Gate:
    """What the gate says of one verb: its family, deficient (``nasikh``) or complete, the rule, and the particle the rule stands on."""

    fam: str
    nasikh: bool
    by: str
    at: Optional[int] = None

    def as_page(self) -> Dict[str, Any]:
        out: Dict[str, Any] = {"fam": self.fam, "nasikh": self.nasikh, "by": self.by}
        if self.at is not None:
            out["at"] = self.at
        return out


class NasikhGate:
    LEMMA = {"كان": "kana", "صار": "sara", "اصبح": "asbaha", "امسى": "amsa", "اضحى": "adha", "ظل": "zalla", "بات": "bata", "ليس": "laysa",
             "زال": "zala", "برح": "bariha", "فتئ": "fatia", "فتا": "fatia", "انفك": "infakka", "دام": "dama"}
    COND = {"zala": "nafy", "bariha": "nafy", "fatia": "nafy", "infakka": "nafy", "dama": "ma"}
    TAMM = ("noKhabarAfter", "lammaJawab", "saraIla")

    _LAM = re.compile("^ل(?=(كان|كانت|كانوا|صار|صارت|اصبح|امسى|ظل|بات|يكون|تكون|نكون|اكون)$)")
    _FORMS = (
        (re.compile("^(ليس|ليست|ليسا|ليسوا|لست|لسنا|لستم|لسن|لستن)$"), "laysa"),
        (re.compile("^(زال|زالت|زالوا|زالا|يزال|تزال|نزال|ازال|يزالون|تزالون|يزل|تزل|نزل|ازل)$"), "zala"),
        (re.compile("^(دام|دامت|داموا|داما|دمت|دمنا|دمتم)$"), "dama"),
    )
    _NAFY4 = re.compile("^(برح|يبرح|تبرح|نبرح|فتئ|يفتا|يفتأ|انفك|ينفك|تنفك)$")
    _MUQARABA = re.compile("^(كاد|كادت|كادوا|يكاد|تكاد|يكادون|اوشك|يوشك|عسى|طفق)$")
    _SARA = re.compile("^(صار|صارت|صاروا|يصير|تصير|نصير|اصير)$")
    _KANA8 = re.compile("^(اصبح|اصبحت|اصبحوا|يصبح|تصبح|امسى|امست|يمسي|تمسي|اضحى|اضحت|يضحي|ظل|ظلت|ظلوا|يظل|تظل|بات|باتت|يبيت)$")
    _KANA = re.compile("^(كان|كانت|كانا|كانتا|كانوا|كن|كنت|كنا|كنتم|كنتما|كنتن|يكون|تكون|اكون|نكون|يكن|تكن|اكن|نكن|يك|تك|اك|نك)$")
    _STOP_W = re.compile("[.؟!؛]$")
    _STOP = re.compile("[.؟!؛]")
    _PUNCT = re.compile('[«»"،؛.:!؟]')
    _ILA = re.compile("^(الى|الي)(ه|ها|هم|هما|هن|ك|كم|كما|كن|نا)?$")
    _BUILT = re.compile("^(ma|man|mawsul|ishara|pron)$")

    def __init__(self, kana_forms: FrozenSet[str] = frozenset(), tamm: bool = True) -> None:
        self.kana_forms = kana_forms
        self.tamm_on = tamm   # the page's switch NasikhGate.off372, the other way round

    # ── the page's small readers ──
    @staticmethod
    def b(x: Optional[Row]) -> str:
        """``NasikhGate.b``: the bare letters of the word, the hamza seats read as a plain alif."""
        s = re.sub("[^\u0621-\u064a]", "", strip_ar(str((x.w if x is not None else None) or "")))
        return re.sub("[أإآ]", "ا", s)

    @classmethod
    def _f(cls, x: Optional[Row]) -> str:
        return cls._PUNCT.sub("", nfc(str((x.w if x is not None else None) or "")))

    @classmethod
    def _e(cls, x: Optional[Row]) -> str:
        return cls._f(x).replace("\u0651", "")

    @staticmethod
    def _is_v(x: Optional[Row]) -> bool:
        return x is not None and x.kind_.startswith("verb") and not x.kindNoun

    @staticmethod
    def _is_n(x: Optional[Row]) -> bool:
        return x is not None and x.kind_.startswith("noun")

    # ── which sister ──
    def family(self, r: Optional[Row]) -> Optional[str]:
        if r is None or not r.kind_.startswith("verb") or r.kindNoun:
            return None
        lm = re.split("[()\\s]", str(r.lemma or ""))[0]
        lm = re.sub("[أإآ]", "ا", re.sub("[^\u0621-\u064a]", "", strip_ar(lm)))
        if lm and lm in self.LEMMA:
            if lm == "كان":
                form = nfc(str(((r.cell or {}).get("form") if isinstance(r.cell, dict) else None) or r.w or ""))
                if re.search("و[" + _HARAKAT + "]*\u0651|\u0651[" + _HARAKAT + "]*و", form):
                    return None   # كَوَّنَ is another verb; كُنَّ is kāna with the nūn of women
            return self.LEMMA[lm]
        if lm:
            return None
        w = re.sub("^[وف](?=..)", "", self.b(r), count=1)
        w = re.sub("^ا(?=ليس)", "", w, count=1)
        w = self._LAM.sub("", w, count=1)   # لَكَانَ: the lām of the answer
        if r.pk != "kana" and w not in self.kana_forms:
            return None
        for rx, fam in self._FORMS:
            if rx.match(w):
                return fam
        if self._NAFY4.match(w):
            return "fatia" if re.match("^(فتئ|يفتا|يفتأ)$", w) else "infakka" if "نفك" in w else "bariha"
        if self._MUQARABA.match(w):
            return None   # the verbs of approach are not this gate's
        if self._SARA.match(w):
            return "sara"
        if self._KANA8.match(w):
            return "kana8"
        if self._KANA.match(w):
            return "kana"
        return None

    # ── complete by what stands after it (v372) ──
    def tamm(self, rows: Sequence[Row], i: int, fam: str) -> Optional[str]:
        if not self.tamm_on:
            return None
        r = rows[i] if 0 <= i < len(rows) else None
        n = rows[i + 1] if i + 1 < len(rows) else None
        if r is None or n is None:
            return None
        me = self.b(r)
        core = re.sub("^[وف](?=..)", "", me, count=1)
        if (fam == "kana" and re.match("^(كان|كانت)$", core) and (i == 0 or core != me) and self._is_n(n) and not n.afterJarr and not n.enc
                and not self._BUILT.match(str(n.pk or ""))):
            vowelled = re.search("[" + _HARAKAT + "]", self._f(n)) is not None
            raf = re.search("[\u064c\u064f]$", self._e(n)) is not None or (not vowelled and re.match("^[وفبكل]?(ال|لل)", self.b(n)) is not None)
            end = i + 2
            while (end < len(rows) and end <= i + 3 and self._is_n(rows[end]) and not rows[end].afterJarr
                   and re.search("[\u064d\u0650]$", self._e(rows[end])) and not re.match("^[وف]", self.b(rows[end]))):
                end += 1   # its muḍāf ilayh
            if raf and end >= len(rows):
                return "noKhabarAfter"
        if (re.match("^(اصبح|اصبحت|امسى|امست|اضحى|اضحت)$", me) and i > 0 and re.match("^[وف]?لما$", self.b(rows[i - 1])) and self._is_v(n)
                and str(((n.cell or {}).get("tense") if isinstance(n.cell, dict) else None) or "") == "mazi" and not self.family(n)):
            return "lammaJawab"
        if fam == "sara" and re.match("^(صار|صارت|يصير|تصير)$", core):
            def ila(x: Optional[Row]) -> bool:
                return x is not None and x.kind_ == "particle" and self._ILA.match(self.b(x)) is not None
            n2 = rows[i + 2] if i + 2 < len(rows) else None
            if ila(n) or (ila(n2) and self._is_n(n) and not n.afterJarr and not re.search("(?:\u064b|\u064bا|[\u0621-\u064a]\u064e)$", self._e(n))):
                return "saraIla"
        return None

    # ── deficient or complete ──
    def read(self, rows: Sequence[Row], i: int) -> Optional[Gate]:
        r = rows[i] if 0 <= i < len(rows) else None
        fam = self.family(r)
        if not fam or r is None:
            return None
        n = rows[i + 1] if i + 1 < len(rows) else None
        # a kāna-sister with nothing after it in its clause has no khabar to take — and the khabar of kāna is not dropped
        if n is None or self._STOP_W.search(str(r.w or "")) or self._STOP.search(str(r.punct or "")):
            return Gate(fam, False, "noKhabar")
        me = re.sub("^[وف]", "", self.b(r), count=1)
        pv = self.b(rows[i - 1]) if i >= 1 else ""
        nx = self.b(n)
        if fam == "kana" and ((me == "يكون" and re.match("^[وف]?كن$", pv)) or (me == "كن" and re.match("^فيكون$", nx))):
            return Gate(fam, False, "kunFaYakun")
        t = self.tamm(rows, i, fam)
        if t:
            return Gate(fam, False, t)
        cond = self.COND.get(fam)
        if not cond:
            return Gate(fam, True, "always")
        p = rows[i - 1] if i >= 1 else None
        pb = self.b(p) if p is not None else ""
        if cond == "nafy":
            ok = (p is not None and p.kind_ == "particle" and re.match("^[وف]?(لا|ما|لم|لن|الا)$", pb) is not None
                  and not (fam in ("infakka", "bariha") and re.match("^(عن|من)", self.b(n))))   # انْفَكَّ عَنْ، بَرِحَ مِنْ: «parted from», complete
            return Gate(fam, ok, "nafy" if ok else "noNafy", i - 1 if ok else -1)
        ok = p is not None and re.match("^[وف]?ما$", pb) is not None
        return Gate(fam, ok, "ma" if ok else "noMa", i - 1 if ok else -1)


__all__ = ["Gate", "NasikhGate"]
