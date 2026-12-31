"""One sentence as the checker reads it (v371-Q): the typed words, the door to the other engines, and what the rules share.

A :class:`Reading` is made per audit and thrown away: it holds no state between sentences. It answers the checker's own small
questions — the claim of a word (``ck``), whether a jarr letter is fused to it (``fused``, the page's ``QawaidEngine.fused0``), whether a
word is a joiner — and remembers what several rules need (the iḍāfa walk, the scans of a section the page runs once).
"""

from __future__ import annotations

import re
from typing import Any, Callable, Dict, List, Optional, Set, Tuple

from .engines import EngineError, Engines
from ....slip494 import own5
from .letters import bare, core, nfc, sub1, t
from .model import Finding, Sentence, Word


class Reading:
    def __init__(self, sentence: Sentence, engines: Engines, zarf: frozenset, say: "re.Pattern[str]") -> None:
        self.sentence, self.engines = sentence, engines
        self.words: Tuple[Word, ...] = sentence.words
        self.n = len(sentence.words)
        self.ZARF, self.SAY = zarf, say
        self._ck: Dict[int, Optional[str]] = {}
        self._fused: Dict[int, bool] = {}
        self._memo: Dict[str, Any] = {}

    # -- the rows -----------------------------------------------------------------------------------------------------------------
    def at(self, j: Any) -> Optional[Word]:
        return self.sentence.at(j)

    def memo(self, key: str, build: Callable[[], Any]) -> Any:
        if key not in self._memo:
            self._memo[key] = build()
        return self._memo[key]

    # -- the claim ----------------------------------------------------------------------------------------------------------------
    def ck(self, i: int) -> Optional[str]:
        """``QawaidEngine.ck``: the case the surface settled for word ``i`` — never guessed here."""
        if i not in self._ck:
            try:
                k = self.engines.claim(i).k or None
                w = self.words[i] if 0 <= i < self.n else None
                self._ck[i] = own5(w.w, w.lemma) or k if k == "raf" and w is not None and w.is_noun else k   # (v495-AD) الْعُيُونَ is no sound plural
            except EngineError:
                self._ck[i] = None
        return self._ck[i]

    @staticmethod
    def settled(k: Optional[str]) -> bool:
        return bool(k) and k != "mabni"

    def breaks(self, k: Optional[str], want: str) -> bool:
        """A rule is broken only by a claim the surface settled on another case."""
        return self.settled(k) and k != want

    # -- the checker's own readings of a row --------------------------------------------------------------------------------------
    def fused(self, r: Optional[Word]) -> bool:
        """``QawaidEngine.fused``: a jarr letter fused to the word it governs."""
        if r is None:
            return False
        if r.index not in self._fused:
            self._fused[r.index] = self._fused0(r)
        return self._fused[r.index]

    def _fused0(self, r: Word) -> bool:
        w = nfc(r.w)
        if t("^([وف][ً-ٰ]*)?ب[ً-ٰ]*[َُ]", w):
            return False
        if t("^([وف][ً-ٰ]*)?لَ[ً-ٰ]*ل", re.sub("[«»]", "", w)):
            return False
        if r.fused_jarr:
            return True
        seg = r.seg
        s0 = bare(seg[0] if seg else "")
        if len(seg) > 1 and t("^[بلك]$", s0):
            return True
        c = core(r.w)
        if t("^(لل|بال|كال)", c) and c != "الله":
            return True
        if c == "بسم":
            return True
        try:
            nw = self.engines.noun(c)
            if nw and not t("verb|part|pron|prep|conj", nw.pos):
                lbw = sub1("ى$", "ي", bare(re.split(r"[()\s]", nw.lemma)[0]))
                if lbw and (lbw == sub1("ى$", "ي", c) or lbw == sub1("ى$", "ي", sub1("^ال", "", c))):
                    return False
        except EngineError:
            pass
        lb = bare(r.lemma)
        host = s0 if (s0 and len(seg) > 1) else c
        vw = sub1("^[وف][ً-ٰ]*(?=[بلك])", "", re.sub("[«»،.:!؟]", "", w))
        jarr_vowel = t("^[بل][ً-ٰ]*ِ", vw) or t("^ك[ً-ٰ]*َ", vw)
        if lb and jarr_vowel and t("^[بلك]", host) and len(host) > len(lb) and sub1("^ال", "", host[1:]) == sub1("^ال", "", lb):
            return True
        rt = re.sub(r"[\s\-ـ]", "", r.root)
        if (len(rt) >= 3 and len(c) >= 4 and t("^[بلك]", c) and rt[0] != c[0] and not t("^[بلك]ال", c)
                and (t("^[بل][ً-ٰ]*ِ", w) or t("^ك[ً-ٰ]*َ", w)) and r.is_noun):
            return True
        return False

    def joiner(self, p: Optional[Word]) -> bool:
        """``QawaidEngine.joiner``: وَ، فَ، أَوْ — and the وَلَا that carries a majrūr's share forward."""
        return p is not None and (p.pk in ("atf", "waw", "fa") or (p.pk == "nafy" and t("^[وف]لا$", bare(p.w))))

    @property
    def versed(self) -> bool:
        return self.memo("versed", lambda: any("•" in x.punct for x in self.words))

    # -- the ledger's line --------------------------------------------------------------------------------------------------------
    def put(self, rule: str, i: int, ok: bool, said: Optional[str], want: Optional[str], order: Tuple[Any, ...], **more: Any) -> Finding:
        w = self.at(i)
        return Finding(rule=rule, i=i, w=w.w if w else "", ok=bool(ok), said=said, want=want, more=dict(more), order=order)

    # -- the iḍāfa walk (the page's audit § 2: the chain's links, and the set the later sections read) ----------------------------------
    def idafa_head(self, r: Optional[Word]) -> bool:
        """An iḍāfa-shaped head: bare, vowelled, no article, no pronoun — only such a head turns its link into a rule."""
        if r is None or not r.is_noun or r.pk or r.enc or r.sure is False:
            return False
        if self.engines.not_chain(r.index):
            return False
        w = re.sub("[«»،.:!؟]", "", nfc(r.w))
        if r.construct:
            return True
        if t("ايَ$|ِي$", w):
            return False
        b = core(w)
        if t("[ًٌٍ]", w) or t("^(ال|لل|بال|كال)", b) or len(b) < 3:
            return False
        if t("(هما|كما|هم|هن|كم|كن|نا|ها|ه|ك|ي)$", b) and len(b) > 3 and len(r.seg) > 1:
            return False
        if r.alam or not r.root:
            return False
        if t("(ون|ين|ان)$", b):
            return False
        if t("^(عشر|ثلاث|اربع|أربع|خمس|ست|سبع|ثمان|تسع|مائ|مئ|الف|ألف)", b):
            return False
        return t("[َُِ][ً-ٰ]*$", w)

    def idafa(self) -> "IdafaWalk":
        return self.memo("idafa", lambda: IdafaWalk(self))


class IdafaWalk:
    """The chain's links as the audit walks them: the findings of «the muḍāf ilayh is majrūr», and the words inside a chain."""

    def __init__(self, s: Reading) -> None:
        self.links: List[Finding] = []
        self.in_chain: Set[int] = set()
        try:
            chains = [c for c in s.engines.idafa_chains() if not s.engines.not_chain(c[0])]
        except EngineError:
            chains = []
        for ci, (c_from, c_to) in enumerate(chains):
            for j in range(c_from + 1, c_to + 1):
                if s.engines.not_chain(j - 1):
                    break
                h0, rj = s.at(c_from), s.words[j]
                hb, jb = bare(h0.w if h0 else ""), bare(rj.w)
                nx = s.at(j + 1)
                if j == c_from + 1 and t("^[وف]?نحو$", hb) and (t("^ال", jb) or (nx is not None and nx.is_noun and not t("^[وف]", bare(nx.w)))):
                    continue
                self.in_chain.add(j)
                k = s.ck(j)
                z = None
                try:
                    z = s.engines.zarf_base(j)
                except EngineError:
                    z = None
                if z and z.has_pron and not z.time and k == "nasb":
                    continue
                if not s.idafa_head(s.at(j - 1)):
                    if not s.settled(k) or k == "jarr":
                        self.links.append(s.put("mudafIlayh", j, True, k, "jarr", (2, ci, j), head=c_from, soft=True))
                    continue
                self.links.append(s.put("mudafIlayh", j, not s.breaks(k, "jarr"), k, "jarr", (2, ci, j), head=c_from))
