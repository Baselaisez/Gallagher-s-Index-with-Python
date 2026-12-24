"""The three helpers of ``Kalima376`` that mend a row before its rules are asked (v491-ENG).

``Asl``: the last letters are the word's own and no pronoun («مُلُوك، مِيَاه، دَرَاهِم»; «دِرْهَمًا» in bare letters) · ``ZarfJumla``: «بينما», «بينا»,
annexed to the clause after them · ``FailWazn``: the measure «فَاعِلٌ» written with tanwīn is a noun."""

from __future__ import annotations

import re
from typing import Any, Dict, List, Optional

from ..text import strip_ar
from .harf import t
from .oracle import Oracle

Row = Dict[str, Any]
#: the pronoun is built, always on the one vowel (al-Mufaṣṣal «المضمرات»): «كُ» or «هِمَ» is none
PRON = ("(?:كَ|كِ|كُمُ?\u0652?|كُمَا|كُنَّ|هُ|هِ|هَا|ه[\u064f\u0650]م[\u064f\u0650\u0652]?|ه[\u064f\u0650]مَا|ه[\u064f\u0650]نَّ|نَا|ي[\u064e\u0652]?|يَّ)$")
NOTE = "attached pronoun|the mudaf ilayh"
WEAK = "[اويىةءأؤئإ]"


def head(lemma: Any) -> str:
    """The letters of the lemma's first word."""
    return re.sub("[^ء-ي]", "", strip_ar(re.split(r"[()\s]", str(lemma or ""))[0]))


def _hamza(s: str) -> str:
    return re.sub("[أإآؤئ]", "ء", s)


def _in_order(w: str, letters: List[str]) -> bool:
    p = 0
    for c in letters:
        p = w.find(c, p)
        if p < 0:
            return False
        p += 1
    return True


class Asl:
    @staticmethod
    def drop(r: Row) -> None:
        r["notes"] = [z for z in r.get("notes") or [] if not t(NOTE, z)]

    @staticmethod
    def reroot(r: Row) -> None:
        """The root of a stem cut wrongly gives way to the lemma's own four letters, or to none."""
        lem, root = head(r.get("lemma")), r.get("root")
        strong = [z for z in str(root or "").split() if t("^[ء-ي]$", z) and not t("[ويءأؤئإ]", z)]
        held, four = all(z in lem for z in strong), t("^[ء-ي]{4}$", lem) and not t(WEAK, lem)
        if root and held and not (four and not lem.startswith("م")):
            return
        if four and not t("^[مأت]", lem):
            r["root"] = " ".join(lem)
        elif root and not held:
            r["root"] = None

    @classmethod
    def stale(cls, r: Row, x: Any) -> None:
        """The word was found whole in the lexicon, but the note of a pronoun and the root of the cut stem stayed: «دَرَاهِم» from «د ر ي»."""
        if (r.get("enc") or r.get("alam") or x.b.endswith("ي") and not strip_ar(str(r.get("lemma") or "")).endswith("ي") or x.k != "noun" or not r.get("lemma")
                or len(r.get("seg") or []) != 1 or not any(t(NOTE, z) for z in r.get("notes") or [])):
            return
        cls.drop(r)
        cls.reroot(r)

    @classmethod
    def tanwin_alif(cls, r: Row, x: Any, q: Oracle) -> bool:
        """«دِرْهَمًا، حُكْمًا» in bare letters: «هما / كما» is the last radical with the alif of the tanwīn, where the word less its alif is one."""
        if not t("^(?:هما|كما)$", r.get("enc") or "") or x.k != "noun" or r.get("lemma") or r.get("gloss"):
            return False
        h, n = x.b[:-1], None
        for g in (h, re.sub("^[وف]", "", h)):
            if not n and len(g) > 2:
                n = q.ask("lex", g)
        if not n or t("verb|part|pron", n.get("pos") or "") or head(n.get("lemma")) not in (re.sub("^[وف](?=[ء-ي]{4})", "", h), h):
            return False
        r.update(enc=None, seg=[x.b], lemma=n["lemma"], gloss=bool(n.get("gloss") or r.get("gloss")), own=True, root=None)
        cls.drop(r)
        cls.reroot(r)
        return True

    @classmethod
    def at(cls, r: Row, x: Any, q: Oracle) -> bool:
        cls.stale(r, x)
        if cls.tanwin_alif(r, x, q):
            return True
        e = r.get("enc") or ""
        if x.k != "noun" or not t("^(?:ه|ك|هم|كم|نا|ي|هن|كن)$", e) or len(x.b) < 4:
            return False
        own = not x.bare and e != "ي" and t("[\u064b-\u0650\u0652]\u0651?$", x.w) and not t(PRON, x.w)
        if not own and r.get("root") and e != "ي":
            # the root ends in that letter, and what stands before it has not all the root's letters; «أُمَّهَاتُهُمْ»: a doubled root is written with one
            s = [z for z in map(_hamza, str(r["root"]).split()) if t("^[ء-ي]$", z)]
            strong = [z for z in s if not t("[ويء]", z)]
            own = (bool(r.get("lemma")) and e[-1] in head(r["lemma"]) and len(s) >= 3 and s[-1] == e[-1] and s[-2] != e[-1] and len(strong) >= 2
                   and _in_order(_hamza(x.b), strong) and not _in_order(_hamza(x.b[:-len(e)]), strong))
        if not own and not r.get("gloss") and not r.get("lemma") and e in ("ك", "ه"):
            s = re.sub("^[وف]?(?=م)", "", x.b)
            own = t("^م[ء-ي]{2}و[كه]$", s) or e == "ك" and t("^م[ء-ي]{2}ك$|^م[ء-ي]ا[ء-ي]ك$", s) or t("^م[ء-ي]ت[ء-ي][كه]$", s)
        if not own:
            return False
        r.update(enc=None, seg=[x.b], own=True)
        cls.drop(r)
        if r.get("lemma"):
            cls.reroot(r)
        return True

    @staticmethod
    def described(x: Any) -> bool:
        """«دَرَاهِمَ مَعْدُودَةٍ»: described by the word after it, not annexed to it."""
        return bool(x.n) and t("^م[ء-ي]{2}و[ء-ي]ة$|^[ء-ي]ا[ء-ي]{2}ة$", x.n1) and not x.r.get("al")


class ZarfJumla:
    """«بينما هو يمشي»، «بينا هو يمشي»: the ẓarf annexed to the clause after it, no verb and no noun with tanwīn."""

    FORMS = {"بينما": "بَيْنَمَا", "بينا": "بَيْنَا"}
    PRONOUN = "^(?:هو|هي|هم|هما|هن|أنا|انا|نحن|أنت|انت|أنتم|انتم)$"

    @classmethod
    def at(cls, x: Any) -> Optional[str]:
        m = re.search("^([وف]?)(بينما|بينا)$", x.b) if x.bare else None
        if not m or not x.n1 or m[2] == "بينا" and not t(cls.PRONOUN, x.n1):
            return None
        return (m[1] + "\u064e" if m[1] else "") + cls.FORMS[m[2]]


class FailWazn:
    @staticmethod
    def at(x: Any) -> bool:
        return t("^[وف]\u064eا[ء-ي]\u0650[ء-ي](?:\u064eة)?(?:[\u064b-\u064d]ا?)$", x.w) and (bool(x.r.get("pk")) or x.k != "noun")
