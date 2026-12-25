"""The four checks from the new feeders (v371-Q): ``Qawaid371`` — rulings Mughnī al-Labīb and the Lāmiyya state without khilāf.

Each cites its book verbatim at the printed page (``page_tables.CHECKS371``). They are added after the review, so no excuse withdraws them;
none speaks in a sentence that speaks of grammar (``Qawaid368.metaTalk``).
"""

from __future__ import annotations

import re
from typing import List, Optional, Tuple

from .base import FeederCheck
from .excuses import joined, meta_talk, propn
from .letters import B, F, bare, core, nfc, sub1, t
from .model import Finding, Word
from .reading import Reading

Z_ROWS = 30
Z_NEXT, Z_SELF, Z_QAD, Z_HAL, Z_ALIF = range(5)


def nb(r: Optional[Word]) -> str:
    """``Qawaid371.nb``: the letters, a joining وَ / فَ off before لَمْ / لَنْ / سَوْفَ / قَدْ / هَلْ."""
    b = bare(r.w if r else "")
    return sub1("^[وف](?=(لم|لن|سوف|قد|هل)$)", "", b) if len(b) > 2 else b


def verse(s: Reading) -> bool:
    return any(t("[•*]", x.punct) or "*" in x.w for x in s.words)


def mazi_cell(r: Optional[Word]) -> bool:
    return bool(r and r.cell and t("^(mazi|majhulMazi)$", r.cell.tense))


def sin_on(r: Optional[Word]) -> bool:
    """A verb written with a sīn its own cell does not have: exactly «سَ» + the cell the analyzer matched (سَذَهَبَ)."""
    if r is None or not r.cell or r.enc:
        return False
    f = F(r.w)
    lb, cf = bare(r.lemma), nfc(r.cell.form)
    if not lb or not cf:
        return False
    if t("^[وف]َ", f):
        if lb[0] == f[0]:
            return False
        f = f[2:]
    return t("^سَ", f) and not t("^س", lb) and f[2:] == cf and len(bare(cf)) >= 3


def _speaks_of_grammar(s: Reading) -> bool:
    return s.memo("meta371", lambda: meta_talk(s, -1))


class MudariOnly(FeederCheck):
    """لَمْ / لَنْ / سَوْفَ ذَهَبَ ✗ · سَذَهَبَ ✗ — Mughnī: لَمْ «حرف جزم لنفي الْمُضَارع», the sīn «يخْتَص بالمضارع». Consults: the rows only."""

    id = "mudariOnly"

    def applies(self, s: Reading) -> bool:
        return any(r.cell for r in s.words)

    def check(self, s: Reading) -> List[Finding]:
        out: List[Finding] = []
        for i, r in enumerate(s.words):
            b, nx = nb(r), s.at(i + 1)
            if (nx is not None and ((b == "لم" and r.pk == "jazm") or b == "لن" or b == "سوف") and (nx.is_verb or nx.cell) and mazi_cell(nx)
                    and not joined(nx) and not t("^[اأإآنيت]", bare(nx.w)) and not _speaks_of_grammar(s)):
                out.append(self.alarm(s, i + 1, None, "mudari", (Z_ROWS, i, Z_NEXT)))
            if (r.is_verb or r.cell) and mazi_cell(r) and sin_on(r) and not _speaks_of_grammar(s):
                out.append(self.alarm(s, i, None, "mudari", (Z_ROWS, i, Z_SELF)))
        return out


class QadFil(FeederCheck):
    """قَدْ لَمْ / لَنْ / لَا / سَوْفَ / سَـ / لَيْسَ / نِعْمَ / بِئْسَ ✗ — Mughnī قد (p. 227). Consults: the rows only."""

    id = "qadFil"

    def applies(self, s: Reading) -> bool:
        return any(nb(r) == "قد" for r in s.words)

    def check(self, s: Reading) -> List[Finding]:
        out: List[Finding] = []
        for i, r in enumerate(s.words):
            nx = s.at(i + 1)
            if not (nx is not None and nb(r) == "قد" and r.kind.startswith("particle")):
                continue
            x = nb(nx)
            if ((t("^(لم|لن|لا|سوف|ليس|نعم|بئس)$", x) or (nx.cell and t("^mudari$", nx.cell.tense) and sin_on(nx)))
                    and not _speaks_of_grammar(s)):
                out.append(self.alarm(s, i + 1, None, None, (Z_ROWS, i, Z_QAD)))
        return out


class HalIjab(FeederCheck):
    """هَلْ لَمْ يَقُمْ ✗ · هَلْ إِنَّ زَيْدًا قَائِمٌ ✗ · هَلْ زَيْدًا ضَرَبْتَ ✗ — Mughnī هل (pp. 456–458), in prose.
    Consults: ``fused`` and the proper-name test → the lexicon (record)."""

    id = "halIjab"

    def applies(self, s: Reading) -> bool:
        return any(nb(r) == "هل" for r in s.words)

    def check(self, s: Reading) -> List[Finding]:
        out: List[Finding] = []
        for i, r in enumerate(s.words):
            nx = s.at(i + 1)
            if not (nx is not None and nb(r) == "هل" and not verse(s)):
                continue
            x, f, nn = nb(nx), F(nx.w), s.at(i + 2)
            neg = t("^(لم|لن|ليس)$", x)
            inn = t("^إِنْ$|^إِنَّ$", f)
            noun = bool(nx.is_noun and not nx.pk and not nx.after_jarr and not s.fused(nx) and not joined(nx) and core(nx.w) not in s.ZARF
                        and not t("^(انا|نحن|انت|انتم|انتما|انتن|هو|هي|هم|هما|هن)$", re.sub("[أإآ]", "ا", x))
                        and (t("[ًٌٍ]", f) or t("^ال", B(nx.w)) or propn(s, nx)) and nn is not None and (nn.is_verb or nn.cell)
                        and not joined(nn) and not nn.enc)
            if (neg or inn or noun) and not _speaks_of_grammar(s):
                out.append(self.alarm(s, i + 1, None, None, (Z_ROWS, i, Z_HAL)))
        return out


class MajhulAlif(FeederCheck):
    """بِاعَ · قُاتِلَ · اُخْتِارَ ✗ — the Lāmiyya «ولا يكون الألف إلا ساكناً» (p. 131): a past passive with a kasra / ḍamma before its alif;
    ``want`` is the book's form (R4's rewrite: بِيعَ). Consults: the rows only."""

    id = "majhulAlif"

    def applies(self, s: Reading) -> bool:
        return any(r.cell and "majhulMazi" in r.cell.tense for r in s.words)

    def check(self, s: Reading) -> List[Finding]:
        out: List[Finding] = []
        for i, r in enumerate(s.words):
            if not (r.cell and "majhulMazi" in r.cell.tense):
                continue
            f = sub1("^[وف]َ(?=.{3})", "", F(r.w))
            if t("[ُِ]ا(?![ًٌٍَُِّْ])", f):
                want = nfc(re.sub("ُا(?![ًٌٍَُِّْ])", "ُو", re.sub("ِا(?![ًٌٍَُِّْ])", "ِي", f)))
                out.append(self.alarm(s, i, None, want, (Z_ROWS, i, Z_ALIF)))
        return out


FEEDER_CHECKS: Tuple[type, ...] = (MudariOnly, QadFil, HalIjab, MajhulAlif)
