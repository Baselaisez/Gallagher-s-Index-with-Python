"""Kāna's ism and khabar by the gate — ``DabtEngine.kanaGate327`` of prototype/reader.html (v373-TWIN).

One of the passes the vowelling decision lays over its reading (``DabtEngine.decide``, after ``relabel170`` and the lāzim seat): for every
verb :class:`~.nasikh.NasikhGate` calls a sister of kāna, the words of its clause (up to five after it, the clause closed by a verb, a stop,
a noun joined by وَ / فَ or a particle that is no jarr phrase) are given the offices the gate implies:

* a DEFICIENT sister — the first built noun right after it (مَا، مَنْ، a relative, a demonstrative, a pronoun) is its ism; the first noun in
  rafʿ — by the seat the loop gave it (``fail``) or by its written ḍamma (``maful`` / ``mubtada`` / ``khabar``: لَمْ يَكُنْ لَهُ كُفُوًا أَحَدٌ) — is
  its ism; an «ism» written in naṣb is its khabar (the ism after it or concealed); where the sister works only on a condition (zāla, bariḥa,
  fatiʾa, infakka, dāma — ``NasikhGate.COND``) the first noun in naṣb after the ism is its khabar;
* a COMPLETE sister (``nasikh`` false) — an «ism» is its doer (``fail``, rafʿ), a «khabar» is ``tamm327``.

The verb's own pronoun is the ism where it is attached (كُنْتُ، كَانُوا) or the cell's person is not the third. Every renaming writes
``head`` (the verb) and ``gate327`` (the gate's rule). ``apply(rows, out, orig, punct_at)`` changes ``out`` in place as the page does;
``orig`` is the decision's own copy of the written words (``_orig24``) and ``punct_at`` the rows after which the text stops (``_punctAt``).
Where the page's pass would throw (it reads ``o.k`` of a word the reading left without an entry) the twin raises :class:`PassThrew` at the
same point, the words already renamed staying renamed — the decision catches it there (``try { this.kanaGate327 } catch``).

Held to the page by «v373-TWIN — the decision's passes: kanaGate327» (tools/kana_page373.js → tools/kana_agree373.py): every call the
decision makes on the shelf's sentences, as written and bare.
"""

from __future__ import annotations

import re
from typing import Any, Dict, Iterable, List, Mapping, Optional, Sequence

from . import gate_tables as GT
from .nasikh import NasikhGate
from .text import js_str, letters, nfc

Row = Mapping[str, Any]
_PUNCT = re.compile('[«»"،؛.:!؟]')
_NASB = re.compile("(?:\u064b|\u064bا|ا\u064b|[ء-ي]\u064e)$")
_RAF = re.compile("[\u064f]$|\u064c$")
_PRON_TAIL = re.compile("(هُمَا|هُمْ|هُنَّ|هُ|هَا|كَ|كِ|كُمْ|كُمَا|كُنَّ|نَا|ي)$")
_ATTACHED = re.compile("^(ت|تم|تن|تما|نا)$")
_BUILT = re.compile("^(ma|man|mawsul|ishara|pron)$")
_NOT_KHABAR = re.compile("^(mudafIlayh|nat|atf|badal|tawkid|zarf|innaIsm)$")


class PassThrew(Exception):
    """The page's pass throws here (a TypeError on a missing entry of ``out``); the decision catches it."""


def _num(x: Any) -> bool:
    return isinstance(x, (int, float)) and not isinstance(x, bool)


class KanaGate:
    """``DabtEngine.kanaGate327``."""

    def __init__(self, gate: Optional[NasikhGate] = None, cond: Optional[Mapping[str, str]] = None) -> None:
        self.gate = gate or NasikhGate()
        self.cond = GT.NASIKH_COND if cond is None else cond

    @staticmethod
    def _is_v(x: Optional[Row]) -> bool:
        return bool(x) and js_str(x.get("kind")).startswith("verb") and not x.get("__kindNoun")

    @staticmethod
    def _is_n(x: Optional[Row]) -> bool:
        k = js_str((x or {}).get("kind"))
        return bool(x) and k.startswith("noun") and not k.startswith("verb")

    def apply(self, rows: Sequence[Row], out: List[Optional[Dict[str, Any]]], orig: Optional[Sequence[str]] = None,
              punct_at: Optional[Iterable[int]] = None) -> None:
        orig = list(orig or [])
        stops = set(punct_at) if punct_at is not None else None

        def W(j: int) -> str:
            o = orig[j] if 0 <= j < len(orig) else None
            r = rows[j] if 0 <= j < len(rows) else None
            return _PUNCT.sub("", nfc(js_str(o) or js_str((r or {}).get("w"))))

        def nasb_w(j: int) -> bool:
            return bool(_NASB.search(W(j).replace("\u0651", ""))) and not rows[j].get("enc")

        def raf_w(j: int) -> bool:
            return bool(_RAF.search(_PRON_TAIL.sub("", W(j).replace("\u0651", ""), count=1)))

        def at(j: int) -> Optional[Dict[str, Any]]:
            return out[j] if 0 <= j < len(out) else None

        for i, r in enumerate(rows):
            g = self.gate.read(rows, i)
            if not g:
                continue
            cell = r.get("cell")
            attached = bool(cell) and (bool(_ATTACHED.match(js_str(r.get("enc")))) or (
                _num(cell.get("i")) and (cell.get("person") if _num(cell.get("person")) else cell.get("i")) not in (0, 3)))
            ism = i if attached else -1
            j = i + 1
            while j < len(rows) and j <= i + 5:
                x, o = rows[j], at(j)
                if self._is_v(x):
                    break
                if stops is not None and (j - 1) in stops:
                    break
                if g.nasikh and ism < 0 and j == i + 1 and not x.get("afterJarr"):
                    if o is None:
                        raise PassThrew("out[%d]" % j)
                    if (not o.get("k") or o.get("k") == "keep") and _BUILT.match(js_str(x.get("pk"))) and not re.match("^[وف]", letters(W(j))):
                        out[j] = dict(o, rule="kanaIsm", head=i, gate327="mabniIsm")
                        ism = j
                        j += 1
                        continue
                seg = x.get("seg") or []
                if self._is_n(x) and re.match("^[وف]\u064e", W(j)) and ((len(seg) > 1 and re.match("^[وف]$", letters(js_str(seg[0])))) or re.match("^[وف]ال", letters(W(j)))):
                    break
                if js_str(x.get("kind")) == "particle" and x.get("pk") != "jarr" and len(seg) != 2:
                    break
                if not o:
                    j += 1
                    continue
                if not g.nasikh:
                    if o.get("rule") == "kanaIsm":
                        out[j] = dict(o, k="raf", rule="fail", head=i, gate327=g.by)
                    elif o.get("rule") == "kanaKhabar":
                        out[j] = dict(o, rule="tamm327", gate327=g.by)
                    j += 1
                    continue
                rule = js_str(o.get("rule"))
                if ism < 0 and self._is_n(x) and not x.get("afterJarr") and not nasb_w(j) and (rule == "fail" or (raf_w(j) and rule in ("maful", "mubtada", "khabar"))):
                    out[j] = dict(o, k="raf", rule="kanaIsm", head=i, gate327=g.by)
                    ism = j
                    j += 1
                    continue
                if rule == "kanaIsm" and self._is_n(x) and nasb_w(j) and not raf_w(j):
                    out[j] = dict(o, k="nasb", rule="kanaKhabar", head=i, gate327="nasbIsm")
                    j += 1
                    continue
                if rule == "kanaIsm":
                    ism = j
                    j += 1
                    continue
                if not self.cond.get(g.fam):
                    j += 1
                    continue
                if rule == "kanaKhabar":
                    break
                if self._is_n(x) and not x.get("afterJarr") and (o.get("k") == "nasb" or (nasb_w(j) and not raf_w(j))) and not _NOT_KHABAR.match(rule):
                    out[j] = dict(o, k="nasb", rule="kanaKhabar", head=i, gate327=g.by)
                    break
                j += 1
