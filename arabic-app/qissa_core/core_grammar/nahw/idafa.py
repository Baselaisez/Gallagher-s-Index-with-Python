"""The iḍāfa chain read off a sentence — the reading half of ``IdafaEngine`` of prototype/reader.html (v372-OOP).

``IdafaReader(tables).chain(rows, oracle)`` answers what the page's ``IdafaEngine.chain(rows)`` answers: the chains of muḍāf and muḍāf
ilayh in an analyzed sentence, each ``Chain(from_, to, words)`` — the head at ``from_``, the last member (the only one that is no muḍāf
itself) at ``to``. ``not_chain(rows, j)`` is ``IdafaEngine.notChain334``; ``has_al`` / ``is_definite`` the page's two tests of a word.

**The rule, as the page walks it** (each guard is a page comment, kept beside its line below):
* a HEAD is a noun (not a detached pronoun, a question or condition noun, an ism fiʿl, أَيُّهَا) that is no demonstrative — or the
  interrogative أَيّ, which never leaves the iḍāfa (أَيُّ الْفَرِيقَيْنِ);
* the head wears no tanwīn and no article — save أَلْ on an adjective before an articled noun that WRITES its kasra (الضَّارِبُ الرَّجُلِ;
  Ibn ʿAqīl 3:47 «ووصل أل بذا المضاف مغتفر»); a name annexes only as one of the five nouns or a construct (the kunya أَبُو حَفْصٍ); a fused
  jarr row (بِاللهِ) and the jalāla never head; nor a word closed by its own pronoun (``enc``);
* the chain runs on while the next is a noun that can BE a muḍāf ilayh: no fatḥatān / ḍammatān on it, no joining وَ / فَ in front, not two
  adjective-shaped indefinites on bare text (غَفُورٌ رَحِيمٌ is a khabar and its naʿt — wave 32m), no bare naṣb in its alif and no plural of a
  quality after a noun of people (v489), no name and no demonstrative in the middle;
* it may not CLOSE on a word showing rafʿ on its host (the pronoun's own vowel is no sign) — it steps back; two duals in ـَانِ agree, they do
  not annex (رَجُلَانِ حَسَنَانِ — v355-N2).

**What it consults** (through :class:`~.oracle.GateOracle`): ``RootFinder.nounFromCorpus`` (is the word a proper name: ``propn``) and
``DabtEngine.sifaShape`` (the adjective's shape, for the bare-text pair). ``RootFinder.FIVE_NOUNS`` and ``IdafaEngine.FIVE`` are tables
(``gate_tables.py``, generated from the page).

Held to the page by «v372-OOP — the reading gates' twins agree» (tools/gates_page372.js → tools/gates_agree372.py).
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any, List, Mapping, Optional, Sequence, Tuple

from . import gate_tables as GT
from .oracle import EngineError, GateOracle
from .text import fold_alef, js_str, letters, nfc, strip_ar, t

Row = Mapping[str, Any]
_NOT_HEAD_PK = ("pron", "istif-ism", "shart-jazim", "ism-fil", "ayyuha")
_TEEN = re.compile("^(احد|أحد|احدى|إحدى|اثنا|اثني|اثنتا|اثنتي|ثلاثة|ثلاث|اربعة|أربعة|اربع|أربع|خمسة|خمس|ستة|ست|سبعة|سبع|ثمانية|ثماني|ثمان|تسعة|تسع)$")


@dataclass(frozen=True)
class Chain:
    """One iḍāfa chain: rows ``from_`` … ``to``; every member but the last is a muḍāf."""

    from_: int
    to: int
    words: Tuple[str, ...]

    def as_page(self) -> Mapping[str, Any]:
        return {"from": self.from_, "to": self.to, "words": list(self.words)}


def _r(rows: Sequence[Optional[Row]], j: int) -> Optional[Row]:
    return rows[j] if 0 <= j < len(rows) else None


class IdafaReader:
    """``IdafaEngine``'s reading of a sentence: ``chain``, ``not_chain``, ``has_al``, ``is_definite``."""

    def __init__(self, five_nouns: Optional[Mapping[str, Any]] = None) -> None:
        self.five_nouns = GT.FIVE_NOUNS if five_nouns is None else five_nouns

    # -- the word -----------------------------------------------------------------------------------------------------------------
    @staticmethod
    def flat(w: Any) -> str:
        return letters(w)

    @staticmethod
    def has_al(w: Any) -> bool:
        """``IdafaEngine.hasAl``: the article, also behind a joining وَ / فَ (v355-N2: وَالزَّيْدَانِ is never a muḍāf; وَالِدُ keeps its kasra)."""
        s = nfc(w or "")
        return t("^[اٱ][ً-ْ]*ل", s) or t("^[وف]َ[اٱ]ل(?:ْ|[ء-ي][ًٌٍَُِْ]?ّ)", s)

    def is_definite(self, w: Any) -> bool:
        """``IdafaEngine.isDefinite``: by the article, or closed by a pronoun."""
        return self.has_al(w) or t("(ه|ها|هم|هن|ك|كم|نا|ي)$", self.flat(w))

    def not_chain(self, rows: Sequence[Row], j: int) -> bool:
        """``IdafaEngine.notChain334`` (v334 · audit B16; Iẓhār L46): a head that KEEPS its nūn (عِشْرُونَ كِتَابًا) annexes nothing, nor does
        the first part of a built compound number (خَمْسَةَ عَشَرَ)."""
        r, n = _r(rows, j), _r(rows, j + 1)
        if not r:
            return False
        w = re.sub("[«»،.:!؟]", "", nfc(js_str(r.get("w"))))
        b = re.sub("^[وف](?=..)", "", self.flat(w), count=1)
        if t("(ُونَ|ِينَ|َانِ|َيْنِ)$", w):
            return True
        if n and _TEEN.search(b) and t("^(عشر|عشرة)$", self.flat(n.get("w"))):
            return True
        return False

    # -- the chain ----------------------------------------------------------------------------------------------------------------
    def chain(self, rows: Sequence[Row], oracle: GateOracle) -> List[Chain]:
        """``IdafaEngine.chain(rows)``."""
        has_al = self.has_al

        def is_noun(r: Optional[Row]) -> bool:
            return bool(r) and r.get("kind") in ("noun", "noun?") and (r.get("pk") or "") not in _NOT_HEAD_PK

        def is_name(r: Optional[Row]) -> bool:
            if not r:
                return False
            if r.get("alam"):
                return True
            try:
                n = oracle.noun(js_str(r.get("w")) if r.get("w") is not None else "")
            except EngineError:
                return False
            return bool(n) and t("propn", n.get("pos") or "")

        def bare_of(r: Optional[Row]) -> str:
            return fold_alef(letters((r and r.get("w")) or ""))

        def is_head(r: Optional[Row]) -> bool:
            # (wave 32m) هٰذَا رَسُولُ اللهِ: a demonstrative never annexes; أَيّ heads a chain though it never takes the annexed seat
            return (is_noun(r) and (r.get("pk") or "") != "ishara") or bool(r and r.get("pk") == "istif-ism" and t("^[وف]?اي", bare_of(r)))

        def sifa_pair32(hj: int, mj: int) -> bool:
            # (wave 32m) on BARE text two adjective-shaped indefinites in a row are a khabar and its naʿt, never a muḍāf and its muḍāf ilayh
            h, m = _r(rows, hj), _r(rows, mj)
            try:
                if not h or not m or t("[ً-ٰ]", nfc(h.get("w") or "")):
                    return False
                mb = bare_of(m)
                if t("^ال", mb) or m.get("enc") or m.get("alam") or is_name(m):
                    return False
                return bool(oracle.sifa_shape(hj, h.get("w") or "") and oracle.sifa_shape(mj, m.get("w") or ""))
            except EngineError:
                return False

        def refuses489(h: Optional[Row], m: Optional[Row]) -> bool:
            # (v489) on BARE text the next word itself can refuse the seat: the alif of a naṣb's tanwīn, the plural of a quality after a noun of people
            if not h or not m or t("[\u064b-\u0650]", nfc(js_str(m.get("w") or ""))):
                return False
            mb, l0 = bare_of(m), nfc(re.split(r"[()\s]", js_str(m.get("lemma") or ""))[0])
            lb = bare_of({"w": l0})
            if len(lb) > 1 and not t("^ال", mb) and (mb == lb if t("\u064b\u0651?ا?$", l0) and t("ا$", lb) else mb == lb + "ا"):
                return True
            return t("^[ء-ي]{3}اء$", mb) and t("^[بلكوف]?(قوم|رجال|نساء|ناس|اناس|فتيه|فتيان|غلمان)$", re.sub("ة$", "ه", bare_of(h)))

        def five_noun(r: Optional[Row]) -> bool:
            return bool(r and self.five_nouns and self.five_nouns.get(bare_of(r)))

        def al_sifa(q: int) -> bool:
            # (v355-N2) الضَّارِبُ الرَّجُلِ: a head with أَلْ annexes when the next noun has أَلْ and WRITES its kasra while the head does not
            h = nfc(js_str((_r(rows, q) or {}).get("w"))).replace("ّ", "")
            n = _r(rows, q + 1)
            if not n:
                return False
            nw = nfc(js_str(n.get("w"))).replace("ّ", "")
            return has_al(nw) and t("ِ$", nw) and not t("(َانِ|َاتِ)$", nw) and t("[َُ]$", h) and not t("[ًٌٍ]", h)

        def joined(n: Row) -> bool:
            # a joining wa / fa on its front — unpeeled because the noun is indefinite — hangs it on the word before
            b, lb = letters(n.get("w") or ""), letters(n.get("lemma") or "")
            seg = n.get("seg") or []
            return (len(seg) > 1 and t("^[وف]$", letters(strip_ar(seg[0])))) or (t("^[وف]", b) and len(b) > 3 and not t("^[وف]", lb))

        def host_raf(r0: Row) -> bool:
            # read on the HOST: a clinging pronoun brings its own vowel (سَبَبِهِ / سَبَبهُ)
            x = nfc(r0.get("w") or "")
            enc = r0.get("enc")
            if enc:
                x = re.sub("[ً-ٰ]*".join(re.escape(c) for c in str(enc)) + "[ً-ٰ]*$", "", x, count=1)
            return t("[ٌُ]$", x)

        def tanwin(r: Row, rx: str = "[ًٌٍ]") -> bool:
            return t(rx, nfc(r.get("w")))

        out: List[Chain] = []
        i = 0
        while i < len(rows):
            ri = rows[i]
            if not is_head(ri):
                i += 1
                continue
            w = ri.get("w")
            if t("[ًٌٍ]", nfc(w)) or (has_al(w) and not al_sifa(i)):
                i += 1
                continue
            if is_name(ri) and not five_noun(ri) and not ri.get("construct"):
                i += 1
                continue
            # the clitic hides the article from hasAl (بِاللهِ); the jalāla never annexes — it stands to be annexed TO (عَبْدُ اللهِ)
            if (ri.get("fusedJarr") and not ri.get("construct")) or ri.get("alam"):
                i += 1
                continue
            if not is_noun(_r(rows, i + 1)):
                i += 1
                continue
            if ri.get("enc"):   # closed by its own pronoun: وَفَّقَكَ … the alam after it is the verb's fāʿil
                i += 1
                continue
            j = i
            while (is_noun(_r(rows, j + 1)) and not rows[j + 1].get("fusedJarr") and not rows[j].get("enc") and not sifa_pair32(j, j + 1) and not refuses489(rows[j], rows[j + 1])
                   and not tanwin(rows[j + 1], "[ًٌ]") and not joined(rows[j + 1]) and not tanwin(rows[j])
                   and (not has_al(rows[j].get("w")) or (j == i and al_sifa(j)))
                   and not (j > i and is_name(rows[j]))
                   and (rows[j].get("pk") or "") != "ishara"):   # (v329 · Shudhūr R46) a demonstrative closes the chain (مَلِكُ هٰذِهِ)
                j += 1
            while j > i and host_raf(rows[j]):   # the chain may not CLOSE on a word showing rafʿ
                j -= 1
            # (v355-N2) رَجُلَانِ حَسَنَانِ: two indefinites in the dual's rafʿ agree — a noun and its naʿt
            if (j == i + 1 and t("َانِ$", nfc(js_str(ri.get("w")))) and t("َانِ$", nfc(js_str(rows[j].get("w"))))
                    and not has_al(rows[j].get("w"))):
                j = i
            if j > i:
                out.append(Chain(i, j, tuple(r.get("w") for r in rows[i:j + 1])))
                i = j
            i += 1
        return out
