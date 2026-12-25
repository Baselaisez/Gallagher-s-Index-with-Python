"""The five extra checks (v371-Q): ``Qawaid368.EXTRA`` — cheap readings of the letters for wrong sentences the audit let pass.

Each raises an alarm under a rule the ledger already states (``ledger_rule``); the checker leaves out an alarm the base audit already
raised for the same rule on the same word (the page's ``has``). The review never excuses these.
"""

from __future__ import annotations

import re
from typing import List, Tuple

from .base import ExtraCheck
from .excuses import joined
from .letters import B, E, F, bare, root_tail, sub1, t
from .model import Finding
from .reading import Reading

X_HEAD, X_ROWS, X_TAIL = 20, 21, 22


class KhamsaSeat(ExtraCheck):
    """رَأَيْتُ أَبُوكَ ✗ · جَاءَ أَخِيكَ ✗ — a two-word sentence: a verb and one of the five nouns with a pronoun. Consults: the rows only."""

    id = "khamsaSeat"

    def applies(self, s: Reading) -> bool:
        return s.n == 2 and bool(s.words[0].is_verb or s.words[0].cell)

    def check(self, s: Reading) -> List[Finding]:
        r0, r1 = s.words[0], s.words[1]
        m = re.search("^(اب|اخ|حم)(و|ا|ي)(ك|ه|ها|هم|هما|كم|نا)$", re.sub("[أإآ]", "ا", bare(r1.w)))
        if not m or t("[ًٌٍ]", F(r1.w)):
            return []
        cl = r0.cell
        pi = cl.slot if cl else None
        subj_enc = t("^(ت|تم|تن|تما|نا)$", r0.enc) or (pi is not None and pi not in (0, 3) and "majhul" not in cl.tense)
        if subj_enc and m.group(2) != "ا":
            return [self.alarm(s, 1, "raf" if m.group(2) == "و" else "jarr", "nasb", (X_HEAD,))]
        if not subj_enc and m.group(2) == "ي" and cl and "majhul" not in cl.tense:
            return [self.alarm(s, 1, "jarr", "raf", (X_HEAD,))]
        return []


class JazmNaqis(ExtraCheck):
    """لَمْ يَدْعُو ✗ — right after لَمْ, a muḍāriʿ still ending in its weak letter. Consults: the rows only."""

    id = "jazmNaqis"

    def applies(self, s: Reading) -> bool:
        return any(r.pk == "jazm" for r in s.words)

    def check(self, s: Reading) -> List[Finding]:
        out: List[Finding] = []
        for i, r in enumerate(s.words):
            v = s.at(i + 1)
            if not (r.pk == "jazm" and v is not None and t("^(?:[وف]َ)?لَمْ$", F(r.w))):
                continue
            f = E(v.w)
            mud = re.search("mudari", v.cell.tense, re.I) is not None if v.cell else t("^ي[َُ]", f)
            if (mud and t("(ُو|ِي|َى)$", f) and (v.is_verb or v.cell) and not v.enc
                    and (t("^[ينأ][َُ]", f) or (t("(ُو|َى)$", f) and t("^ت[َُ]", f)))):
                rt = root_tail(v.root)
                if not rt or t("[ويى]$", rt):
                    out.append(self.alarm(s, i + 1, "raf", "jazm", (X_ROWS, i, 0)))
        return out


class MamnuTanwin(ExtraCheck):
    """مَرَرْتُ بِمَسَاجِدٍ ✗ — a مَفَاعِل / مَفَاعِيل plural with tanwīn-kasra after a jarr letter, in a sentence of at most four words.
    Consults: ``fused`` → the lexicon (record)."""

    id = "mamnuTanwin"

    def applies(self, s: Reading) -> bool:
        return s.n <= 4 and any(t("ٍ", r.w) for r in s.words)

    def check(self, s: Reading) -> List[Finding]:
        out: List[Finding] = []
        for i, r in enumerate(s.words):
            if not ((r.after_jarr or s.fused(r)) and r.is_noun):
                continue
            f = sub1("^(?:[وف]َ)?(?:[بل]ِ|كَ)", "", E(r.w))
            if s.n <= 4 and t("^.َ.َا.ِ.ٍ$|^.َ.َا.ِي.ٍ$", f) and not s.versed:
                out.append(self.alarm(s, i, "kasra", "fatha", (X_ROWS, i, 1)))
        return out


class NunKept(ExtraCheck):
    """جَاءَ مُسْلِمُونَ الْمَدِينَةِ ✗ — a sound masculine plural that keeps its nūn right before a noun in written jarr nothing else governs.
    Consults: the claim (twin); ``fused`` → the lexicon (record)."""

    id = "nunKept"

    def applies(self, s: Reading) -> bool:
        return any(t("ُونَ$", E(r.w)) for r in s.words)

    def check(self, s: Reading) -> List[Finding]:
        out: List[Finding] = []
        for i, r in enumerate(s.words):
            x = s.at(i + 1)
            if not (t("ُونَ$", E(r.w)) and r.is_noun and not r.cell and x is not None):
                continue
            pv = s.at(i - 1)
            if (x.is_noun and not x.pk and not x.after_jarr and not s.fused(x) and not joined(x) and t("[ٍِ]$", E(x.w)) and t("^ال", B(x.w))
                    and s.ck(i + 1) == "jarr" and len(bare(r.w)) >= 5
                    and not (i > 0 and (pv.after_jarr or s.fused(pv) or s.ck(i - 1) == "jarr"))):
                out.append(self.alarm(s, i, "nun", "no-nun", (X_ROWS, i, 2)))
        return out


class LaJarr(ExtraCheck):
    """لَا رَجُلٍ فِي الدَّارِ ✗ — a two- to four-word sentence opening on a bare لَا and an indefinite noun with tanwīn-kasra.
    Consults: ``fused`` → the lexicon (record)."""

    id = "laJarr"

    def applies(self, s: Reading) -> bool:
        return 2 <= s.n <= 4 and bare(s.words[0].w) == "لا"

    def check(self, s: Reading) -> List[Finding]:
        r1 = s.words[1]
        if (r1.is_noun and t("ٍ$", E(r1.w)) and not t("^ال", B(r1.w)) and not r1.after_jarr and not s.fused(r1)
                and not t("[وي]$", root_tail(r1.root))):
            return [self.alarm(s, 1, "jarr", "mabni", (X_TAIL,))]
        return []


EXTRA_CHECKS: Tuple[type, ...] = (KhamsaSeat, JazmNaqis, MamnuTanwin, NunKept, LaJarr)
