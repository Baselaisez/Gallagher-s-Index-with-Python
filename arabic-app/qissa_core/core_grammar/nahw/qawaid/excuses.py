"""The review's excuses (v371-Q): ``Qawaid368.RULES`` (43) with the v370 block's eight — one class per cited rule.

The page's ``Qawaid368.excuse`` is a cascade: for an alarm of ledger rule R it tries tests in a fixed order and the first that holds names
the excuse; where none holds, the v370 block's tests follow. Here each excuse is a class and each place it stands in the cascade is a
method marked ``@clause(rank, alarms…)`` — rank = the page's order (1xxx the jarr alarm, 2xxx the muḍāf ilayh, 3xxx a jarr with no
governor, 4xxx kāna's ism, 5xxx the moods, 6xxx the annexed dual / plural, 7xxx the vocative, 8xxx inna's ism, 10xxx the v370 block). The registry sorts
every clause by rank; the review asks them in that order.

An :class:`AlarmView` is what a clause sees: the alarm, the word and its neighbours as the page's ``excuse`` reads them (``f`` = the word
without stops and shadda, ``b`` = its letters folded), the decision engine's reading (record: ``Murib._decidePure``), and the ledger as it
stands at that moment (an excuse already given has cleared its alarm — «a far maʿṭūf» reads that).

Consulted besides the rows: the lexicon ``RootFinder.nounFromCorpus`` (record) — propn / mamnu / lexNoun / fusedJarr; ``SignEngine.classify``
(twin) — mamnu; ``Qawaid368.aloneVerb`` (record: the analyzer on one word) — verbish; ``Murib._decidePure`` (record) — the rule and the
marks; ``Murib._shart`` (record) — the condition frame; the case claim (twin) and ``fused`` — a far maʿṭūf.
"""

from __future__ import annotations

import re
from typing import Optional, Sequence, Tuple

from . import page_tables as T
from .base import Excuse, clause
from .engines import Decision, EngineError, Frame
from .letters import B, E, F, b370, bare, core, n370, nfc, root_tail, sub1, t
from .model import Finding, Word
from .reading import Reading

META = re.compile(T.META)
ADJ_ART = re.compile(T.ADJ_ART)
META_VERB = re.compile(T.META_VERB)
TOOL = re.compile(T.TOOL)
COMPOUND = re.compile(T.COMPOUND)
VERB_MARKS = ("__kindNoun", "__tplCited151", "__kafVerb151", "__verbRescue", "__hikVerb25", "__citedV135", "__quotedVerb47")
TERM_MARKS = ("__termCase131", "__termOf131", "__natOfQuoted46")
PART_370 = "^(ال|أل|ال|من|عن|في|الى|إلى|على|إن|ان|أن|لا|لم|لن|ما|ثم|او|أو|ام|أم|بل|حتى|لكن|كي|قد|هل|إذا|اذا|لو|نعم)$"
# the page behaviours reproduced behind the checker's switch (QawaidChecker(page_compat=…)); research/qawaid-hoca-v371.md lists them
COMPAT_SHADDA = "shadda-stripped"
HEAVY_NUN = "ن(?:[\u064e\u0650]\u0651|\u0651[\u064e\u0650])$"   # the heavy nūn on a fatḥa or a kasra, the two marks in either order
HEAVY_NUN_A = "ن(?:\u064e\u0651|\u0651\u064e)$"


class AlarmView:
    """One alarm as the review reads it."""

    def __init__(self, s: Reading, alarm: Finding, ledger: Sequence[Finding], decision: Decision, page_compat: bool = True) -> None:
        self.s, self.alarm, self.ledger, self.P, self.page_compat = s, alarm, ledger, decision, page_compat
        self.rule, self.said, self.want = alarm.rule, alarm.said, alarm.want
        self.i = alarm.i
        self.r: Optional[Word] = s.at(self.i)
        self.p, self.n = s.at(self.i - 1), s.at(self.i + 1)
        r = self.r
        self.f, self.b = E(r.w if r else ""), B(r.w if r else "")
        self.pb = B(self.p.w) if self.p else ""
        self.jn = bool(r) and (joined(r) or (len(r.seg) > 1 and t("^[وف]$", bare(r.seg[0]))))
        by = alarm.more.get("by")
        self.by: Optional[int] = by if isinstance(by, int) and not isinstance(by, bool) else None
        self.g: Optional[Word] = s.at(self.by) if self.by is not None else None    # the governor the alarm names
        self.gb = B(self.g.w) if self.g else ""

    # -- the page's small readings ---------------------------------------------------------------------------------------------
    @property
    def off(self) -> bool:
        """The word says a case other than jarr (the jarr and muḍāf-ilayh alarms the page reviews)."""
        return bool(self.said) and self.said != "jarr"

    def marks(self, i: int, *names: str) -> bool:
        return self.P.has(i, *names)

    def verbish(self, i: int) -> bool:
        """``Qawaid368.verbish``: a verb form by its cell, by the analyzer's marks, or read alone (record)."""
        r = self.s.at(i)
        if r is None:
            return False
        if r.cell or self.marks(i, *VERB_MARKS):
            return True
        return self.s.engines.alone_verb(sub1("^(?:[وف]َ)?كَ(?=.{3})", "", F(r.w)))

    def propn(self, r: Optional[Word]) -> bool:
        return propn(self.s, r)

    def mamnu(self, r: Optional[Word]) -> bool:
        """``Qawaid368.mamnu``: a diptote — a name, مَفَاعِل / مَفَاعِيل, or the sign engine's own class (twin)."""
        if r is None:
            return False
        e = sub1("^(?:[وف]َ)?(?:[بل]ِ|كَ)(?=.{4})", "", E(r.w))
        if t("[ًٌٍ]", e) or t("^ال", bare(e)):
            return False
        if self.propn(r):
            return True
        if t("^.َ.َا.ِ.[َُِ]?$|^.َ.َا.ِي.[َُِ]?$", e):
            return True
        try:
            c = self.s.engines.sign_class(e, {"pos": "noun", "kase": "jarr"})
            return bool(c and c.cls == "mamnu")
        except EngineError:
            return False

    def lex_noun(self, written: str) -> bool:
        """``Qawaid368.lexNoun``: the lexicon owns the written word as a noun (record)."""
        try:
            n = self.s.engines.noun(sub1("^[وف]َ(?=.{3})", "", F(written)))
            return bool(n and not t("verb|part|prep|conj|pron", n.pos))
        except EngineError:
            return False

    def meta_talk(self, skip: int) -> bool:
        """``Qawaid368.metaTalk``: the sentence speaks of grammar — a term of the art stands in it."""
        return meta_talk(self.s, skip)

    # -- the condition frame the alarm stands in (record: Murib._shart) ------------------------------------------------------------
    @property
    def frame(self) -> Optional[Frame]:
        def find() -> Optional[Frame]:
            if self.rule not in ("shart", "afalKhamsa"):
                return None
            try:
                return next((x for x in self.s.engines.murib_shart() if x.shart == self.i or x.jawab == self.i), None)
            except EngineError:
                return None
        return self.s.memo("frame@%d:%s" % (self.i, self.rule), find)

    def back(self, k: Optional[int]) -> int:
        """The word before ``k``, past لَمْ / لَا / قَدْ."""
        j = (k if k is not None else 0) - 1
        while j >= 0 and t("^(لم|لا|قد)$", B(self.s.words[j].w)):
            j -= 1
        return j

    def is_tool(self, x: Optional[Word]) -> bool:
        return x is not None and (TOOL.search(sub1("ى$", "ي", re.sub("[أإآ]", "ا", bare(x.w)))) is not None or "shart" in x.pk)

    @property
    def frame_is_mine(self) -> bool:
        """The alarmed verb is the frame's CONDITION verb."""
        return self.frame is not None and self.frame.shart == self.i

    @property
    def frame_tool(self) -> Optional[Word]:
        fr = self.frame
        return self.s.at(self.back(fr.shart)) if fr is not None and fr.shart is not None else None

    @property
    def answer_frame_sound(self) -> bool:
        """The alarm is the ANSWER of a frame whose condition is a verb standing after a condition tool (the page's two «shartFrame» tests passed)."""
        fr = self.frame
        if fr is None or self.frame_is_mine:
            return False
        sh = self.s.at(fr.shart)
        return sh is not None and bool(sh.is_verb or sh.cell) and self.is_tool(self.frame_tool)

    @property
    def between(self) -> Optional[str]:
        """Between the condition and the answer: the first word that is fāʾ-joined («jawabFa») or a verb of saying («maqul»)."""
        fr = self.frame
        if not self.answer_frame_sound or t("^[وف]?لئن$", re.sub("[أإآ]", "ا", bare(self.frame_tool.w))):
            return None
        for j in range(fr.shart + 1, self.i):
            x = self.s.words[j]
            if t("^فَ", F(x.w)) and len(bare(x.w)) > 2:
                return "jawabFa"
            if t("^[وف]?(قيل|يقال|قلنا|قلت|نقول|قالوا)$", B(x.w)):
                return "maqul"
        return None


def propn(s: Reading, r: Optional[Word]) -> bool:
    """``Qawaid368.propn``: a proper name by the analyzer's mark or by the lexicon (record)."""
    if r is None:
        return False
    if r.alam:
        return True
    try:
        n = s.engines.noun(sub1("^[وف]َ(?=.{3})", "", F(r.w)))
        return bool(n and "propn" in n.pos)
    except EngineError:
        return False


def joined(r: Optional[Word]) -> bool:
    """``Qawaid368.joined``: the word opens on a joining وَ / فَ."""
    f = F(r.w if r else "")
    return t("^[وف]َ", f) and len(bare(f)) > 2 and not (r is not None and r.is_particle and len(bare(f)) <= 3)


def meta_talk(s: Reading, skip: int) -> bool:
    for j, x in enumerate(s.words):
        if j == skip:
            continue
        b = sub1("^[بلك](?=.{3})", "", sub1("^(ال|لل|بال|كال)", "", B(x.w)))
        if META.search(b) or META.search(sub1("(ه|ها|هما|هم|هن)$", "", b)):
            return True
    return False


MOODS = ("nasbVerb", "jazm", "afalKhamsa", "shart")


# ── ḥikāya: the word is named, not used ────────────────────────────────────────────────────────────────────────────────────────────────
class HikVerb(Excuse):
    id = "hikVerb"

    @clause(1060, "jarr")
    def after_jarr(self, a: AlarmView) -> bool:
        return a.off and a.verbish(a.i)

    @clause(2060, "mudafIlayh")
    def as_mudaf_ilayh(self, a: AlarmView) -> bool:
        return a.off and (a.verbish(a.i) or a.said == "harf")

    @clause(3130, "jarrAmil")
    def no_governor(self, a: AlarmView) -> bool:
        return a.verbish(a.i) and not a.r.is_noun


class HikJoin(Excuse):
    id = "hikJoin"

    @clause(1020, "jarr")
    def after_jarr(self, a: AlarmView) -> bool:
        return a.off and a.jn

    @clause(5010, *MOODS)
    def right_after_governor(self, a: AlarmView) -> bool:
        return a.jn and a.by is not None and a.by == a.i - 1

    @clause(5020, *MOODS)
    def joined_after_governor(self, a: AlarmView) -> bool:
        return a.by is not None and a.by < a.i - 1 and a.s.at(a.by + 1) is not None and joined(a.s.at(a.by + 1))

    @clause(8010, "innaIsm")
    def after_inna(self, a: AlarmView) -> bool:
        return a.jn


class HikNahw(Excuse):
    id = "hikNahw"

    @clause(1080, "jarr")
    def nahw_in_raf(self, a: AlarmView) -> bool:
        return a.off and t("^(نحو|مثل)$", a.b) and a.said == "raf"

    @clause(1090, "jarr")
    def grammar_talk(self, a: AlarmView) -> bool:
        return a.off and a.meta_talk(a.i)

    @clause(2070, "mudafIlayh")
    def example_after_head(self, a: AlarmView) -> bool:
        return a.off and t("^(نحو|مثل|باب|وزن|لفظ|قول|قولك|قوله)$", sub1("^[بلك](?=.{3})", "", a.pb))

    @clause(3160, "jarrAmil")
    def after_named_governor(self, a: AlarmView) -> bool:
        p = a.p
        return p is not None and p.is_particle and p.pk != "jarr" and t("^(لعل|كان|ان|لكن)$", a.pb) and a.meta_talk(a.i)

    @clause(3170, "jarrAmil")
    def said_in_jarr(self, a: AlarmView) -> bool:
        return any(t("^(بجر|بالجر)$", B(x.w)) for x in a.s.words)

    @clause(8050, "innaIsm")
    def nahw_after_inna(self, a: AlarmView) -> bool:
        return t("^(نحو|مثل)$", a.b)


class NaatMahki(Excuse):
    id = "naatMahki"

    def _term(self, a: AlarmView) -> bool:
        return ADJ_ART.search(a.b) is not None or a.marks(a.i, *TERM_MARKS)

    @clause(3090, "jarrAmil")
    def after_particle(self, a: AlarmView) -> bool:
        p = a.p
        return p is not None and p.is_particle and p.pk != "jarr" and self._term(a)

    @clause(8040, "innaIsm")
    def after_inna(self, a: AlarmView) -> bool:
        return self._term(a)

    @clause(10070, "jarrAmil")
    def after_fused_particle(self, a: AlarmView) -> bool:
        return a.p is not None and t("^(?:[وف]َ)?[بلك]ِ?(مَا|مَنْ|لَا|أَنْ|إِنْ)$", n370(a.p.w))


class HikAmil(Excuse):
    id = "hikAmil"

    @clause(5040, *MOODS)
    def governor_named_before_verb_of_art(self, a: AlarmView) -> bool:
        return (a.said == "raf" and META_VERB.search(bare(a.f)) is not None and a.meta_talk(a.i)
                and a.g is not None and a.g is a.s.at(a.i - 1))

    @clause(5050, *MOODS)
    def governor_after_jarr(self, a: AlarmView) -> bool:
        if a.g is None or not a.by or a.by <= 0:
            return False
        pg = a.s.words[a.by - 1]
        return (pg.pk == "jarr" or core(pg.w) in a.s.ZARF or (t("^(?:[وف]َ)?[بلك][َِ]", F(a.g.w)) and len(a.gb) <= 3)) and a.meta_talk(a.i)

    @clause(5070, *MOODS)
    def condition_verb_of_art(self, a: AlarmView) -> bool:
        return (a.frame_is_mine and a.is_tool(a.s.at(a.back(a.i))) and a.said == "raf" and META_VERB.search(bare(a.f)) is not None
                and a.meta_talk(a.i))

    @clause(8030, "innaIsm")
    def inna_after_jarr(self, a: AlarmView) -> bool:
        if a.g is None or a.by is None or a.by <= 0:
            return False
        pg = a.s.words[a.by - 1]
        return pg.pk == "jarr" or core(pg.w) in a.s.ZARF


class HikHarf370(Excuse):
    id = "hikHarf370"

    @clause(10010, "jarr", "jarrAmil")
    def named_particle(self, a: AlarmView) -> bool:
        b = b370(a.r.w)
        return t("^[بلك]", b) and t(PART_370, b[1:])


class HikKaf370(Excuse):
    id = "hikKaf370"

    @clause(10020, "jarr")
    def cited_clause(self, a: AlarmView) -> bool:
        f = n370(a.r.w)
        return t("^(?:[وف]َ)?كَ", f) and t("ٌ$", f) and a.n is not None and t("ٌ$", n370(a.n.w))


class HikKana370(Excuse):
    id = "hikKana370"

    @clause(10030, "kanaIsm")
    def kana_named(self, a: AlarmView) -> bool:
        if a.by is None:
            return False
        h = a.s.at(a.by - 1)
        return h is not None and h.is_noun and not t("[ًٌٍ]", n370_raw(h.w)) and t("ُ$", n370(h.w))


def n370_raw(w: str) -> str:
    """V370's ``N``: NFC only."""
    return nfc(str(w or ""))


class Barred370(Excuse):
    id = "barred370"

    @clause(10100, "shart", "jazm", "nasbVerb")
    def example_named_barred(self, a: AlarmView) -> bool:
        head = a.s.words[:a.i]
        if not any(t("^(امتنع|يمتنع|ممتنع|يجوز|شاذ|ضرورة|خطا|خطأ|لحن)$", b370(y.w)) for y in head):
            return False
        return any(t("^(امتنع|يمتنع|ممتنع|شاذ|ضرورة|خطا|خطأ|لحن)$", b370(y.w))
                   or (b370(y.w) == "يجوز" and a.s.at(k - 1) is not None and t("^لا$", b370(a.s.at(k - 1).w)))
                   for k, y in enumerate(head))


# ── the seat is another's ───────────────────────────────────────────────────────────────────────────────────────────────────────────────
class AtfFar(Excuse):
    id = "atfFar"

    @clause(3180, "jarrAmil")
    def far_matuf(self, a: AlarmView) -> bool:
        p, s = a.p, a.s
        if not (a.jn or (p is not None and (s.joiner(p) or t("^(او|ام|ثم|بل|لا|ولا)$", a.pb)))):
            return False
        bad = {x.i for x in a.ledger if not x.ok and x.i != a.i}
        for j in range(a.i - 1, -1, -1):
            x = s.words[j]
            if t("[.؟!]", x.punct):
                break
            if x.pk == "jarr" or (x.is_particle and t("^(?:[وف]َ)?[بلك][َِ]", F(x.w)) and len(bare(x.w)) >= 3):
                return True
            if not x.is_noun or j in bad:
                continue
            if x.after_jarr or s.fused(x) or s.ck(j) == "jarr":
                return True
        return False


class AtfMudaf(Excuse):
    id = "atfMudaf"

    @clause(2020, "mudafIlayh")
    def joined_word(self, a: AlarmView) -> bool:
        return a.off and a.jn


class NaatJarr370(Excuse):
    id = "naatJarr370"

    @clause(10060, "jarrAmil")
    def naat_or_matuf(self, a: AlarmView) -> bool:
        if a.p is None:
            return False
        if t("ٍ$", n370(a.p.w)):
            return True
        return t("^(او|أو|ام|أم)$", b370(a.p.w)) and any(y.is_noun and t("ِ$|ٍ$", n370(y.w)) for y in a.s.words[max(0, a.i - 4):a.i - 1])


class Kam(Excuse):
    id = "kam"

    @clause(3020, "jarrAmil")
    def tamyiz(self, a: AlarmView) -> bool:
        return a.p is not None and t("^(كم|اي|ايما|كاين)$", a.pb)


class MunadaYa(Excuse):
    id = "munadaYa"

    @clause(3070, "jarrAmil")
    def dropped_ya(self, a: AlarmView) -> bool:
        p = a.p
        return (t("ِ$", a.f) and t("^(رب|قوم|ابت|ام|عباد|بني)$", a.b) and p is not None
                and (p.pk == "nida" or a.s.SAY.search(core(p.w)) is not None))

    @clause(6020, "mudafHuruf")
    def lamented(self, a: AlarmView) -> bool:
        return a.p is not None and a.p.pk == "nida" and t("َا$", a.f)


class MunadaDamm(Excuse):
    id = "munadaDamm"

    @clause(7010, "munada")
    def built_on_damm(self, a: AlarmView) -> bool:
        return a.said == "raf" and t("ُ$", a.f)


class Ibn(Excuse):
    id = "ibn"

    @clause(2010, "mudafIlayh")
    def between_names(self, a: AlarmView) -> bool:
        return a.off and t("^(بن|ابن)$", a.b)


class MudafHead(Excuse):
    id = "mudafHead"

    @clause(3110, "jarrAmil")
    def lexicon_noun_before(self, a: AlarmView) -> bool:
        p = a.p
        return (p is not None and not p.is_noun and not t("[ًٌٍ]", F(p.w)) and not t("^ال", a.pb) and t("[َُِىا]$", E(p.w))
                and a.lex_noun(p.w))

    @clause(3150, "jarrAmil")
    def annexed_dual_before(self, a: AlarmView) -> bool:
        p = a.p
        return p is not None and p.is_noun and bool(p.construct) and t("(َا|َتَا|ُو|ِي)$", E(p.w))


class AlamHead(Excuse):
    id = "alamHead"

    @clause(2050, "mudafIlayh")
    def head_annexes_nothing(self, a: AlarmView) -> bool:
        h = a.p
        if not a.off or h is None:
            return False
        return bool(a.propn(h) or h.enc or t("^ل?(انت|انتم|هو|هي|انا|نحن|هم|هما)$", a.pb)
                    or (not t("^ال", a.pb) and t("[َُ]$", E(h.w)) and a.mamnu(h)))


class VerbDoer(Excuse):
    id = "verbDoer"

    @clause(2100, "mudafIlayh")
    def head_is_verb(self, a: AlarmView) -> bool:
        h, hi = a.p, a.i - 1
        if not a.off or h is None:
            return False
        return bool(a.verbish(hi) or h.is_verb or t("^(kana|kada)$", h.pk) or t("^(mazi|amr)$", a.P.rule(hi))) and a.said in ("raf", "nasb")


class MaZaida(Excuse):
    id = "maZaida"

    @clause(3060, "jarrAmil")
    def extra_ma(self, a: AlarmView) -> bool:
        h = a.s.at(a.i - 2)
        return a.p is not None and t("^ما$", a.pb) and h is not None and h.is_noun and not t("[ًٌٍ]", E(h.w)) and not t("^ال", B(h.w))


class MaMawsul370(Excuse):
    id = "maMawsul370"

    @clause(10080, "shart")
    def relative_after_mudaf(self, a: AlarmView) -> bool:
        h = a.s.at(a.i - 2)
        return (a.p is not None and t("^ما$", b370(a.p.w)) and h is not None and h.is_noun and not t("[ًٌٍ]", n370_raw(h.w))
                and t("^(?:[وف]َ)?(?:[بلك]ِ)?[ء-ي]", n370_raw(h.w)) and t("^(بحسب|حسب|قدر|مثل|بعد|قبل|عند|بقدر|بمثل)$", b370(h.w)))


class KanaNaat(Excuse):
    id = "kanaNaat"

    @clause(4010, "kanaIsm")
    def both_indefinite(self, a: AlarmView) -> bool:
        return a.n is not None and t("ً[اى]?$|[اى]ً$", a.f) and not t("^ال", a.b) and not a.propn(a.r)

    @clause(4020, "kanaIsm")
    def both_definite(self, a: AlarmView) -> bool:
        return a.n is not None and t("^ال", a.b) and (t("^ال", B(a.n.w)) or joined(a.n))


# ── the sign is the seat's own ──────────────────────────────────────────────────────────────────────────────────────────────────────────
class Waqf(Excuse):
    id = "waqf"

    @clause(1010, "jarr")
    def unwritten_ending(self, a: AlarmView) -> bool:
        return a.off and a.said == "jazm" and a.r.is_noun


class Bare370(Excuse):
    id = "bare370"

    @clause(10110, "mudafIlayh", "jarr")
    def no_mark(self, a: AlarmView) -> bool:
        f = n370(a.r.w)
        return t("[ء-ي]$", f) and not t("[ً-ْ]$", f)


class Khala(Excuse):
    id = "khala"

    @clause(1030, "jarr")
    def nasb_after_khala(self, a: AlarmView) -> bool:
        return a.off and a.p is not None and t("^(خلا|عدا|حاشا)$", a.pb) and a.said == "nasb"


class HattaRaf(Excuse):
    id = "hattaRaf"

    @clause(1040, "jarr")
    def raf_after_hatta(self, a: AlarmView) -> bool:
        return a.off and a.p is not None and t("^حتي$", a.pb) and a.said == "raf"


class MudhRaf(Excuse):
    id = "mudhRaf"

    @clause(1050, "jarr")
    def raf_after_mudh(self, a: AlarmView) -> bool:
        return a.off and a.p is not None and t("^(مذ|منذ)$", a.pb) and a.said == "raf"


class MamnuFatha(Excuse):
    id = "mamnuFatha"

    @clause(1070, "jarr")
    def after_jarr(self, a: AlarmView) -> bool:
        n = a.n
        return (a.off and a.said == "nasb" and t("َ$", a.f) and not (n is not None and n.is_noun and t("^ال", B(n.w))) and a.mamnu(a.r))

    @clause(2030, "mudafIlayh")
    def as_mudaf_ilayh(self, a: AlarmView) -> bool:
        return a.off and a.said == "nasb" and t("َ$", a.f) and a.mamnu(a.r)

    @clause(2110, "mudafIlayh")
    def feminine_name_after_ibn(self, a: AlarmView) -> bool:
        return a.off and t("^(ابن|بن|ابو|ابي|ابا|ام|بنت)$", a.pb) and a.said == "nasb" and t("ةَ$", a.f)

    @clause(6010, "mudafHuruf")
    def after_annexed_plural(self, a: AlarmView) -> bool:
        return a.n is not None and a.mamnu(a.n) and t("َ$", E(a.n.w))


class DualYa(Excuse):
    id = "dualYa"

    @clause(2040, "mudafIlayh")
    def dual_or_plural_ya(self, a: AlarmView) -> bool:
        return a.off and a.said == "nasb" and t("(َيْنِ|ِينَ)$", a.f)

    @clause(3030, "jarrAmil")
    def dual_nun(self, a: AlarmView) -> bool:
        return t("َيْنِ$", a.f) or t("َيِ$", a.f)


class DualMudaf370(Excuse):
    id = "dualMudaf370"

    @clause(10040, "mudafIlayh")
    def annexed_dual(self, a: AlarmView) -> bool:
        f = n370(a.r.w)
        return t("[ء-ي]َيْ?ِ?$", f) and not t("[ًٌٍ]", f)

    @clause(10050, "jarrAmil")
    def after_dual_number(self, a: AlarmView) -> bool:
        return a.p is not None and t("^(?:[وف]َ)?(ثِنْتَا|اثْنَتَا|اثْنَا|كِلَا|كِلْتَا)$", n370(a.p.w))


class Murakkab(Excuse):
    id = "murakkab"

    @clause(2080, "mudafIlayh", compat=COMPAT_SHADDA)
    def built_compound(self, a: AlarmView) -> bool:
        p = a.p
        if not a.off or p is None:
            return False
        # the page tests the heavy nūn on «f», from which the shadda is already gone: that arm never holds (page_compat reproduces it)
        heavy = t("نَّ$|نِّ$", a.f) if a.page_compat else t(HEAVY_NUN, F(a.r.w))
        return bool(COMPOUND.search(a.pb + " " + a.b) or (a.pb == a.b and t("َ$", a.f) and t("َ$", F(p.w)))
                    or (heavy and t("نَّ$|نِّ$", F(p.w))))


class Manqus(Excuse):
    id = "manqus"

    @clause(3080, "jarrAmil")
    def tanwin_kasra(self, a: AlarmView) -> bool:
        return t("ٍ$", a.f) and not t("^ال", a.b) and t("[وي]$", root_tail(a.r.root)) and not t("[يواىةه]$", bare(a.f))

    @clause(3120, "jarrAmil")
    def before_article(self, a: AlarmView) -> bool:
        return (t("ِ$", a.f) and t("[وي]$", root_tail(a.r.root)) and not t("[يواىةه]$", bare(a.f)) and a.n is not None
                and t("^ال", B(a.n.w)))


class MabniKasr(Excuse):
    id = "mabniKasr"

    @staticmethod
    def built(a: AlarmView) -> bool:
        return bool(t("^(اولاء|هؤلاء|امس|ممن|عمن)$", a.b) or (a.P.rule(a.i) == "mabni" and not t("ٍ$", a.f))
                    or (t("^(?:[وف]َ)?.َ.َا.ِ$", a.f) and not a.lex_noun(a.r.w)))

    @clause(3050, "jarrAmil")
    def built_on_kasra(self, a: AlarmView) -> bool:
        return self.built(a) and not t("^(ممن|عمن)$", a.b)


class FusedJarr(Excuse):
    id = "fusedJarr"

    @clause(3040, "jarrAmil")
    def mimman(self, a: AlarmView) -> bool:
        return MabniKasr.built(a) and t("^(ممن|عمن)$", a.b)

    @clause(3055, "jarrAmil")
    def lam_kaf(self, a: AlarmView) -> bool:
        return t("^(?:[وف]َ)?لَكَ", a.f) and t("^ل?كال", sub1("^[وف]", "", bare(a.f)))

    @clause(3100, "jarrAmil")
    def ba_or_lam_on_lexicon_noun(self, a: AlarmView) -> bool:
        if not t("^(?:[وف]َ)?[بل]ِ", a.f):
            return False
        rest = sub1("^(?:[وف]َ)?[بل]ِ", "", a.f)
        if len(bare(rest)) < 2:
            return False
        try:
            e = a.s.engines.noun(rest)
            return bool(e and not t("verb|part|prep|conj", e.pos))
        except EngineError:
            return False

    @clause(3140, "jarrAmil")
    def kaf_on_lexicon_noun(self, a: AlarmView) -> bool:
        return t("^(?:[وف]َ)?كَ", a.f) and a.lex_noun(sub1("^(?:[وف]َ)?كَ", "", a.f))


class Qasam(Excuse):
    id = "qasam"

    @clause(3010, "jarrAmil")
    def oath_letter(self, a: AlarmView) -> bool:
        return t("^[وف]?[وت]الله$", bare(a.f))


class ZarfNasb(Excuse):
    id = "zarfNasb"

    @clause(2090, "mudafIlayh")
    def zarf_in_nasb(self, a: AlarmView) -> bool:
        return a.off and a.said == "nasb" and t("^(اليوم|يوم|مع|غدا|الان|امس)$", a.b)


# ── the moods ───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
class MaziNoIrab(Excuse):
    id = "maziNoIrab"

    @clause(5030, "jazm", "nasbVerb")
    def mazi_by_decision(self, a: AlarmView) -> bool:
        return a.P.rule(a.i) == "mazi"


class ShartFrame(Excuse):
    id = "shartFrame"

    @clause(5060, "shart", "afalKhamsa")
    def condition_not_after_tool(self, a: AlarmView) -> bool:
        return a.frame_is_mine and not a.is_tool(a.s.at(a.back(a.i)))

    @clause(5080, "shart", "afalKhamsa")
    def condition_is_no_verb(self, a: AlarmView) -> bool:
        fr = a.frame
        if fr is None or a.frame_is_mine:
            return False
        sh = a.s.at(fr.shart)
        return sh is None or not (sh.is_verb or sh.cell)

    @clause(5090, "shart", "afalKhamsa")
    def answer_frame_without_tool(self, a: AlarmView) -> bool:
        fr = a.frame
        return fr is not None and not a.frame_is_mine and not a.is_tool(a.frame_tool)


class QasamJawab(Excuse):
    id = "qasamJawab"

    @clause(5100, "shart", "afalKhamsa")
    def after_lain(self, a: AlarmView) -> bool:
        return a.answer_frame_sound and t("^[وف]?لئن$", re.sub("[أإآ]", "ا", bare(a.frame_tool.w)))


class JawabFa(Excuse):
    id = "jawabFa"

    @clause(5110, "shart", "afalKhamsa")
    def fa_between(self, a: AlarmView) -> bool:
        return a.between == "jawabFa"

    @clause(10090, "shart")
    def fa_on_the_verb(self, a: AlarmView) -> bool:
        return t("^فَ", n370(a.r.w)) and len(b370(a.r.w)) > 3


class Maqul(Excuse):
    id = "maqul"

    @clause(5120, "shart", "afalKhamsa")
    def saying_between(self, a: AlarmView) -> bool:
        return a.between == "maqul"

    @clause(5230, "shart")
    def right_after_saying(self, a: AlarmView) -> bool:
        return a.p is not None and t("^(قيل|يقال|قلنا|قلت|نقول|فيقال|قالوا)$", a.pb)


class JawabRaf(Excuse):
    id = "jawabRaf"

    @clause(5130, "shart", "afalKhamsa")
    def after_past_condition(self, a: AlarmView) -> bool:
        if not a.answer_frame_sound or a.said != "raf":
            return False
        fr = a.frame
        sh, before = a.s.at(fr.shart), a.s.at(fr.shart - 1)
        return bool(a.P.rule(fr.shart) == "mazi" or (sh.cell and sh.cell.mazi) or (before is not None and t("^[وف]?لم$", B(before.w))))


def _nasb_for_jazm(a: AlarmView) -> bool:
    return a.said == "nasb" and a.want == "jazm" and t("َ$", a.f)


class JazmHadhf(Excuse):
    id = "jazmHadhf"

    @clause(5140, *MOODS)
    def weak_letter_dropped(self, a: AlarmView) -> bool:
        return _nasb_for_jazm(a) and t("[وي]$", root_tail(a.r.root)) and not t("[اوىي]$", bare(a.f))

    @clause(5150, *MOODS)
    def doubled_closed_by_fatha(self, a: AlarmView) -> bool:
        return _nasb_for_jazm(a) and "ّ" in F(a.r.w)[-3:]


class NasbAn(Excuse):
    id = "nasbAn"

    @clause(5160, *MOODS)
    def nasib_within_three(self, a: AlarmView) -> bool:
        if not _nasb_for_jazm(a):
            return False
        return any(t("^(nasb-verb|an-amb)$", a.s.words[j].pk) or t("^(ان|كي|لئلا|لكيلا|الا)$", B(a.s.words[j].w))
                   for j in range(a.i - 1, max(0, a.i - 3) - 1, -1))


class Idhan(Excuse):
    id = "idhan"

    @clause(5170, *MOODS)
    def raf_after_idhan(self, a: AlarmView) -> bool:
        return a.g is not None and t("^(اذن|اذا)$", a.gb) and t("ذ[ً-ٰ]*ن|ذًا", F(a.g.w))


class KhamsaNun(Excuse):
    id = "khamsaNun"

    @clause(5180, *MOODS)
    def nun_dropped(self, a: AlarmView) -> bool:
        return a.want == "nasb" and a.said == "jazm" and t("(ُوا|َا|ِي|ُوهُ|ُوهَا|ُوهُمْ|ُونِي|َاهُ|َاهَا)$", sub1("ْ$", "", a.f))


class Niswa(Excuse):
    id = "niswa"

    @clause(5190, *MOODS, compat=COMPAT_SHADDA)
    def nun_of_women(self, a: AlarmView) -> bool:
        # the page tests «نَّ$» on «f», from which the shadda is already gone: the heavy nūn is never seen (page_compat reproduces it)
        heavy = t("نَّ$", a.f) if a.page_compat else t(HEAVY_NUN_A, F(a.r.w))
        return t("[ْ]نَ$", a.f) or heavy or (t("ُونَ$", a.f) and t("و$", root_tail(a.r.root)))


class EncDamm(Excuse):
    id = "encDamm"

    @clause(5200, *MOODS)
    def pronoun_mim(self, a: AlarmView) -> bool:
        return a.said == "raf" and t("(كُمُ|هُمُ)$", a.f)


class Mukhaffafa(Excuse):
    id = "mukhaffafa"

    @clause(5210, "nasbVerb", "afalKhamsa", "shart")
    def light_before_lam(self, a: AlarmView) -> bool:
        if a.g is None or not t("^(ان|كان|لكن)$", a.gb) or "ّ" in F(a.g.w):
            return False
        return any(t("^لَ(?!مْ|مَّا|ا$|نْ|وْ)", F(a.s.words[j].w)) and len(B(a.s.words[j].w)) >= 3
                   for j in range(a.i + 1, min(a.i + 3, a.s.n - 1) + 1))

    @clause(8020, "innaIsm")
    def light_inna(self, a: AlarmView) -> bool:
        g = a.g if a.by is not None else a.p
        return g is not None and "ّ" not in F(g.w)


class JawabInna(Excuse):
    id = "jawabInna"

    @clause(5220, "shart")
    def khabar_of_inna(self, a: AlarmView) -> bool:
        return any(a.s.words[j].pk == "inna" and t("^ف", bare(a.s.words[j].w)) for j in range(a.i - 1, max(0, a.i - 3) - 1, -1))


class Istifham(Excuse):
    id = "istifham"

    @clause(5240, "shart")
    def question_verb(self, a: AlarmView) -> bool:
        return a.p is not None and t("^(?:[وف]َ)?(لِمَ|أَنَّى|كَيْفَ)$", F(a.p.w))


EXCUSES: Tuple[type, ...] = (
    HikVerb, HikJoin, HikNahw, NaatMahki, AtfFar, Kam, MunadaYa, Manqus, MudafHead, FusedJarr, Qasam, Ibn, Murakkab, VerbDoer, ZarfNasb,
    AtfMudaf, Khala, HattaRaf, MudhRaf, KanaNaat, Idhan, KhamsaNun, Niswa, EncDamm, Mukhaffafa, JawabInna, Maqul, MabniKasr, DualYa, MaZaida,
    MamnuFatha, AlamHead, JazmHadhf, NasbAn, ShartFrame, JawabRaf, JawabFa, QasamJawab, HikAmil, MaziNoIrab, MunadaDamm, Waqf, Istifham,
    HikHarf370, HikKaf370, HikKana370, DualMudaf370, NaatJarr370, MaMawsul370, Barred370, Bare370)
