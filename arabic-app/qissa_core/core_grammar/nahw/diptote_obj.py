"""The diptote object before its doer — ``DabtEngine.diptoteObj330`` of prototype/reader.html (v373-TWIN).

A pass the vowelling decision lays over its reading (v330, «ابْتَلَى إِبْرَاهِيمَ رَبُّهُ»): after an active verb that does not wear its own doer
(no attached ت / تم / تن / تما / نا, the cell's person the third), a noun written with a bare fatḥa that is SURELY a diptote barred from tanwīn
(``MamnuEngine.verdict``: sure, barred, not built — no article, no tanwīn) followed by a noun whose written ending (its pronoun aside) is a
ḍamma: the loop read the first as the doer, the written vowels say the first is the object, put first, and the second the doer. Not after a
sister of kāna (``pk`` «kana», ``DabtEngine.KANA_FORMS``), a passive, a stop, a joined second noun, or a noun after a jarr letter.

``apply(rows, out, verdict, orig, punct_at)`` changes ``out`` in place as the page does. (v380-OOP) ``MamnuEngine.verdict`` is asked of its twin:
``DiptoteObject(diptotes=MamnuEngine(lexicon, vouch))`` (nahw/mamnu380.py) needs no ``verdict``. One handed in (``verdict(word)`` →
``{sure, barred, mabni}`` or None, the page's answers recorded by tools/kana_page373.js) is asked instead.
Held to the page by «v373-TWIN — the decision's passes: kanaGate327, diptoteObj330».
"""

from __future__ import annotations

import re
from typing import Any, Callable, Dict, Iterable, List, Mapping, Optional, Sequence

from . import gate_tables as GT
from .text import js_str, letters, nfc

Row = Mapping[str, Any]
_PUNCT = re.compile('[«»"،؛.:!؟]')
_PRON_TAIL = re.compile("(هُمَا|هُمْ|هُنَّ|هُ|هَا|كَ|كِ|كُمْ|كُمَا|كُنَّ|نَا|ي)$")


def _num(x: Any) -> bool:
    return isinstance(x, (int, float)) and not isinstance(x, bool)


class DiptoteObject:
    """``DabtEngine.diptoteObj330``."""

    def __init__(self, kana_forms: Optional[Iterable[str]] = None, diptotes: Optional[Any] = None) -> None:
        self.diptotes = diptotes
        self.kana_forms = frozenset(GT.KANA_FORMS if kana_forms is None else kana_forms)

    def apply(self, rows: Sequence[Row], out: List[Optional[Dict[str, Any]]], verdict: Optional[Callable[[str], Optional[Mapping[str, Any]]]] = None,
              orig: Optional[Sequence[str]] = None, punct_at: Optional[Iterable[int]] = None) -> None:
        if verdict is None:
            if self.diptotes is None:
                raise ValueError("DiptoteObject asks MamnuEngine.verdict: build it with diptotes=… or hand a verdict in")
            verdict = self.diptotes.verdict
        orig = list(orig or [])
        stops = set(punct_at) if punct_at is not None else None

        def W(i: int) -> str:
            o = orig[i] if 0 <= i < len(orig) else None
            r = rows[i] if 0 <= i < len(rows) else None
            return _PUNCT.sub("", nfc(js_str(o) or js_str((r or {}).get("w"))))

        def at(i: int) -> Dict[str, Any]:
            return (out[i] if 0 <= i < len(out) else None) or {}

        v = 0
        while v + 2 < len(rows):
            V, a, b = rows[v], rows[v + 1], rows[v + 2]
            cell = (V or {}).get("cell")
            if not V or not js_str(V.get("kind")).startswith("verb") or V.get("__kindNoun") or not cell or re.search("majhul", js_str(cell.get("tense")), re.I) \
                    or V.get("pk") == "kana" or re.sub("^[وف]", "", letters(js_str(V.get("w"))), count=1) in self.kana_forms:
                v += 1
                continue
            if (V.get("enc") and re.match("^(ت|تم|تن|تما|نا)$", js_str(V.get("enc")))) or (
                    _num(cell.get("i")) and (cell.get("person") if _num(cell.get("person")) else cell.get("i")) not in (0, 3)):
                v += 1
                continue
            if stops is not None and (v in stops or (v + 1) in stops):
                v += 1
                continue
            if not a or not b or not js_str(a.get("kind")).startswith("noun") or not js_str(b.get("kind")).startswith("noun") or a.get("enc") \
                    or a.get("afterJarr") or b.get("afterJarr"):
                v += 1
                continue
            wa, wb = W(v + 1), W(v + 2).replace("\u0651", "")
            if not re.search("[ء-ي]\u064e$", wa.replace("\u0651", "")) or re.search("[\u064b\u064c\u064d]", wa) or re.match("^(?:[وف]\u064e?)?ال", wa) \
                    or re.match("^[وف]\u064e", wb):
                v += 1
                continue
            mv = verdict(wa)
            if not mv or not mv.get("sure") or not mv.get("barred") or mv.get("mabni"):
                v += 1
                continue
            hb = _PRON_TAIL.sub("", wb, count=1)
            if not re.search("(\u064f|\u064c)$", hb):
                v += 1
                continue
            oa, ob = at(v + 1), at(v + 2)
            if oa.get("rule") != "fail" or ob.get("rule") == "fail":
                v += 1
                continue
            out[v + 1] = dict(oa, k="nasb", rule="maful", head=v, dip330=True)
            out[v + 2] = dict(ob, k="raf", rule="fail", head=v, dip330=True)
            v += 1
