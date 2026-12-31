"""The vocative — ``NidaEngine`` of prototype/reader.html: ``read``, ``ending``, ``tarkhim``, ``nadb`` (v372-OOP).

``NidaReader(tables).read(text, oracle)`` answers what the page's ``NidaEngine.read(text)`` answers for a call: the particle (يَا، أَيَا،
هَيَا، أَيْ، the joined hamza أَ — v334 · B22, Iẓhār L195 — and وَا of lament; اللَّهُمَّ with its mīm in the particle's stead), the munādā, its
KIND (mufrad, muḍāf, nakira, nakira-or-shibh, ayyuhā, lahumma, murakhkham, nadb, istighātha) and RULING (mabnī / manṣūb / majrūr), the sign
it shows — or a refusal (``ok`` false) with its reason: no particle, nothing after it, the article straight after يَا (the fix: أَيُّهَا), a
ḍammatān (the fix: one ḍamma), or no vowel to read.

The decision is read off the munādā's ENDING (``ending``: alif / yāʾ of the dual, wāw / yāʾ of the plural, the speaker's yāʾ, the last
short vowel or tanwīn), after the readings that need no ending: the single definite munādā built on what would raise it (يَا مُوسَى — v334 · B21,
Iẓhār L192–L195), the built word (يَا هٰذَا), the nudba on يَا (يَا زَيْدَاهْ — wave 60b), the clipped name (يَا فَاطِمَ، يَا حَارِ).

``tarkhim(name)`` clips a called name (a final tāʾ marbūṭa licenses it for any word; otherwise a name of more than three letters; a
long vowel left bare with three letters before it falls too), and gives both readings — «of one who awaits» (``muntazir``) and «of one who does
not» (``ghayrMuntazir``, built on the ḍamma). ``nadb(name)`` hangs the alif of grief and the hāʾ of pause on a name (وَا زَيْدَاهْ).

**What it consults** (through :class:`~.oracle.GateOracle`): ``RootFinder.nounFromCorpus`` — whether the letters after a joined أَ are a
known noun (and the whole word is not), and whether a clipped name's full form is a proper name. ``NidaEngine.PARTICLES / KIND / SIGN``,
``IrabSign.MABNI`` are tables (``gate_tables.py``, generated from the page).
"""

from __future__ import annotations

import re
from typing import Any, Dict, List, Mapping, Optional

from . import gate_tables as GT
from .oracle import EngineError, GateOracle
from .text import JS_WS, nfc, split_ws, strip_ar, t, trim

_FLAT_DROP = re.compile("[^ء-ي]")
_END_PUNCT = re.compile("[«»،.:!؟" + JS_WS + "]")
_SHORT = {"ُ": "damma", "ٌ": "dammatan", "َ": "fatha", "ً": "fathatan", "ِ": "kasra", "ٍ": "kasratan", "ْ": "sukun"}
# (v495) proper names on an alif: a closed list, so that a call asks no glossary (the page's NidaEngine.MAQSUR495)
_MAQSUR = frozenset("موسي عيسي يحيي مصطفي مرتضي مجتبي مثني ليلي سلمي بشري هدي لبني نجوي سلوي يعلي كسري بحيري اعشي".split())
# يَا فَاطِمَ، يَا حَارِ: the name clipped — the page's own short list of the clipped names whose full form is not the tāʾ
_CLIPPED = {"حار": "حارث", "مال": "مالك", "عام": "عامر", "جعف": "جعفر", "عثم": "عثمان", "منص": "منصور", "صاح": "صاحب", "سعا": "سعاد"}

_OPENS489 = "^[وف]?(ما|هل|لا|لم|لن|لماذا|ماذا|كيف|اين|متي|اني|قد|لقد|الا|ان|انما|لو|اذا|ليس|سوف)$"

Call = Dict[str, Any]


class NidaReader:
    def __init__(self, particles: Optional[List[Mapping[str, Any]]] = None, mabni: Optional[List[str]] = None) -> None:
        self.particles = GT.NIDA_PARTICLES if particles is None else particles
        self.mabni = GT.IRAB_MABNI if mabni is None else mabni
        self.marks = GT.NIDA_MARKS
        self._tail_marks = re.compile("[" + re.escape(self.marks) + "]+$")

    @staticmethod
    def flat(s: Any) -> str:
        """``NidaEngine.flat``: the letters, the hamza seats and the final ى folded."""
        x = strip_ar(nfc(s or ""))
        x = re.sub("[أإآ]", "ا", x).replace("ى", "ي")
        return _FLAT_DROP.sub("", x)

    @staticmethod
    def ending(word: Any) -> str:
        """``NidaEngine.ending``: what the last letter of a munādā shows (tanwīn kept apart from the plain vowel)."""
        s = _END_PUNCT.sub("", nfc(word or ""))
        if t("َ[ً-ٰ]*انِ$", s):
            return "alif"
        if t("َ[ً-ٰ]*يْنِ$", s):
            return "yaDual"
        if t("ُونَ$", s):
            return "waw"
        if t("ِ[ً-ٰ]*ينَ$", s):
            return "yaPlural"
        if t("ِي$", s):
            return "mutakallim"
        marks = [c for c in s if c in "ًٌٍَُِْ"]
        return _SHORT.get(marks[-1], "none") if marks else "none"

    def _particle(self, flat: str) -> Optional[Mapping[str, Any]]:
        return next((p for p in self.particles if p["flat"] == flat), None)

    @staticmethod
    def _N(**o: Any) -> Call:
        """The page's ``N``: an accepted call, labelled from the tables."""
        out: Call = {"ok": True, **o}
        out["kindLabel"] = o["kind"] if o.get("kind") in GT.NIDA_KIND else "-"
        out["signLabel"] = o["sign"] if o.get("sign") in GT.NIDA_SIGN else "-"
        return out

    def read(self, text: Any, oracle: GateOracle) -> Optional[Call]:
        """``NidaEngine.read(text)`` — the particle as its ``flat`` (the page's object is a table row)."""
        raw = trim(re.sub("[.,،!؟:؛«»]", " ", nfc(text or "")))
        words = split_ws(raw)
        if not words:
            return None
        N = self._N
        if self.flat(words[0]) == "اللهم":
            return N(particle=None, munada=words[0], kind="lahumma", ruling="mabni", sign="damma", tail=" ".join(words[1:]))
        P = self._particle(self.flat(words[0]))
        # (v334 · audit B22; Iẓhār L195 «… وأي والهمزة») the HAMZA of calling is written joined to the name: أَزَيْدُ is أَ + زَيْدُ
        if not P and t("^أَ[ء-ي][ًٌٍَُِّ]", words[0]):
            rest0 = words[0][2:]
            known = whole = None
            try:
                known = oracle.noun(rest0)
                whole = oracle.noun(words[0])
            except EngineError:
                pass
            if len(self.flat(rest0)) >= 3 and known and not whole:
                P = self._particle("ا")
                words[0:1] = ["أَ", rest0]
        if not P:
            return {"ok": False, "reason": "particle"}
        pf = P["flat"]
        rest = words[1:]
        if not rest:
            return {"ok": False, "reason": "empty", "particle": pf}
        w0, f0, tail = rest[0], self.flat(rest[0]), " ".join(rest[1:])
        if P["dist"] == "nadb":
            return N(particle=pf, munada=w0, kind="nadb", ruling="mabni", sign="damma", tail=tail)
        # (v495) يَا أَبَا بَكْرٍ، يَا أَبَانَا، يَا ذَا الْجَلَالِ: a muḍāf of the six nouns stands by its alif
        alone, own = t("^(ابا|اخا|حما|فا)$", f0) and len(rest) > 1, t("^(ابا|اخا|حما|فا)(ه|ها|هم|هما|هن|ك|كم|كما|كن|نا)$", f0) and t("َا[ء-ي]", w0)
        if alone or own or f0 == "ذا" and len(rest) > 1 and not t("[ٌُ]$", rest[1]):
            return N(particle=pf, munada=w0, kind="mudaf", ruling="mansub", sign="alifSitta", mudafIlayh=re.sub("^(ابا|اخا|حما|فا)", "", f0) if own else rest[1], tail=tail)
        # (v495) يَا بَنِي كَعْبٍ، يَا بَنِيَّ: the yāʾ of the plural; يَا بُنَيَّ: an estimated fatḥa; يَا صَاحِبَيَّ: a dual
        if t("^\u0628\u064E\u0646\u0650\u064A$", w0) and len(rest) > 1 or t("\u064A\u064E?\u0651\u064E?$", w0) and len(f0) >= 3:
            plural, single = t("^\u0628\u064E\u0646\u0650\u064A", w0), t("^.\u064F.\u064E\u064A", w0) or not t("\u064E\u064A\u064E?\u0651", w0)
            return N(particle=pf, munada=w0, kind="mudaf", ruling="mansub", sign="yaPlural" if plural else "fathaTaqdiri" if single else "yaDual",
                     mudafIlayh="ي" if "\u0651" in w0[-2:] else rest[1], tail=tail)
        if len(rest) > 1 and t("ى$", w0) and len(f0) >= 3:   # (v495) يَا مُوسَى إِنَّا …: a proper name on an alif, whatever follows it
            if f0 in _MAQSUR:
                return N(particle=pf, munada=w0, kind="mufrad", ruling="mabni", sign="dammaMuqaddar", tail=tail)
        if f0 in ("ايها", "ايتها"):
            return N(particle=pf, munada=w0, kind="ayyuha", ruling="mabni", sign="damma", tabi=rest[1] if len(rest) > 1 and rest[1] else None, tail=tail)
        if t("^لَ", w0) and len(f0) > 2:
            return N(particle=pf, munada=w0, kind="istighatha", ruling="majrur", sign="kasra", tail=tail)
        # يا never sits straight before الـ — save the Name itself (يَا اللهُ is heard); يَا أَيُّهَا is the way in for the rest
        if t("^ال", f0) and f0 != "الله" and len(f0) > 3:
            return {"ok": False, "reason": "alAfterYa", "particle": pf, "munada": w0, "fix": "أَيُّهَا " + w0}
        if t("َاهْ$|َاهُ$", w0) and len(f0) > 3:   # (wave 60b) يَا زَيْدَاهْ: the nudba on يَا, built on the fatḥa
            return N(particle=pf, munada=w0, kind="nadb", ruling="mabni", sign="fatha", tail=tail)
        # (v334 · audit B21) the single definite munādā built on what would raise it — also where the ending cannot show it
        # (v489) «يَا فَتَى، مَا يُبْكِيكَ؟»: a word that opens a clause of its own is no muḍāf ilayh; «مَنْ» is left out («يَا مَوْلَى مَنْ لَا مَوْلَى لَهُ»)
        if ((len(rest) == 1 or t("ى$", w0) and t(_OPENS489, self.flat(rest[1]))) and not t("^(ابا|اخا|حما|ذا|فا)$", f0) and t("َ?[ىا]$", w0) and not t("ً[ىا]?$", w0) and len(f0) >= 3
                and f0 not in self.mabni):
            return N(particle=pf, munada=w0, kind="mufrad", ruling="mabni", sign="dammaMuqaddar", tail=tail)   # يَا مُوسَى، يَا فَتَى
        if f0 in self.mabni:
            return N(particle=pf, munada=w0, kind="mufrad", ruling="mabni", sign="dammaBina", tail=tail)        # يَا هٰذَا
        if len(rest) == 1 and t("[َِ]$", w0):   # يَا فَاطِمَ، يَا حَارِ: the name clipped
            full = None
            for c in [x for x in (f0 + "ة", _CLIPPED.get(f0)) if x]:
                try:
                    nn = oracle.noun(c)
                except EngineError:
                    nn = None
                if (nn and t("propn", nn.get("pos") or "")) or c == _CLIPPED.get(f0):
                    full = c
                    break
            if full:
                return N(particle=pf, munada=w0, kind="murakhkham", ruling="mabni", sign="dammaTarkhim", tail=tail, full=full)
        e, has_tail = self.ending(w0), len(rest) > 1
        if e == "dammatan":
            return {"ok": False, "reason": "tanwin", "particle": pf, "munada": w0, "fix": re.sub("ٌ$", "ُ", w0, count=1)}
        if e == "fathatan":
            return N(particle=pf, munada=w0, kind="nakiraOrShibh" if has_tail else "nakira", ruling="mansub", sign="fathatan", ambiguous=has_tail, tail=tail)
        if e == "fatha":
            return N(particle=pf, munada=w0, kind="mudaf", ruling="mansub", sign="fatha", mudafIlayh=rest[1] if len(rest) > 1 and rest[1] else None,
                     warn=None if has_tail else "noMudafIlayh", tail=tail)
        if e in ("yaDual", "yaPlural"):
            return N(particle=pf, munada=w0, kind="mudaf", ruling="mansub", sign=e, mudafIlayh=rest[1] if len(rest) > 1 and rest[1] else None, tail=tail)
        if e == "mutakallim":
            return N(particle=pf, munada=w0, kind="mudaf", ruling="mansub", sign="fathaTaqdiri", mudafIlayh="ي", tail=tail)
        # …and the same construct with its yāʾ TRIMMED (يَا قَوْمِ، يَا رَبِّ): the kasra is the dropped yāʾ's witness
        if e == "kasra":
            return N(particle=pf, munada=w0, kind="mudaf", ruling="mansub", sign="fathaTaqdiri", mudafIlayh="ي", trimmedYa=True, tail=tail)
        if e in ("damma", "alif", "waw"):
            return N(particle=pf, munada=w0, kind="mufrad", ruling="mabni", sign="damma" if e == "damma" else e, tail=tail)
        return {"ok": False, "reason": "unvowelled", "particle": pf, "munada": w0}

    def tarkhim(self, name: Any) -> Call:
        """``NidaEngine.tarkhim(name)``."""
        w = _END_PUNCT.sub("", nfc(name or ""))
        bare = re.sub("[^ء-يٱ]", "", strip_ar(w))
        if len(bare) < 3:
            return {"ok": False, "reason": "short", "word": w}
        ta = t("ة$", bare)
        if not ta and len(bare) < 4:
            return {"ok": False, "reason": "three", "word": w}
        stem = self._tail_marks.sub("", w, count=1)
        if not stem:
            return {"ok": False, "reason": "short", "word": w}
        dropped = [stem[-1]]
        stem = stem[:-1]   # NOT stripped again: what is left keeps the vowel it wore — the whole difference between the two readings
        left = re.sub("[^ء-يٱ]", "", strip_ar(stem))
        if t("[اوي]$", stem) and len(left) >= 4:   # a long vowel left bare with three letters before it is zāʾid and falls too
            dropped.append(stem[-1])
            stem = stem[:-1]
        if not re.sub("[^ء-يٱ]", "", strip_ar(stem)):
            return {"ok": False, "reason": "short", "word": w}
        muntazir = stem
        marks = re.search("[ً-ْ]*$", stem).group(0)
        head = stem[:len(stem) - len(marks)]
        keep = re.sub("[ًٌٍَُِ]", "", marks)   # the shadda is two letters, not a vowel: it survives into the new form
        ghayr = stem if t("[اويٱ]$", head + keep) else head + keep + "ُ"
        return {"ok": True, "word": w, "licensed": True, "byTa": ta, "dropped": dropped, "muntazir": muntazir, "ghayrMuntazir": ghayr,
                "same": muntazir == ghayr, "needsAlam": not ta}

    def nadb(self, name: Any) -> Optional[Call]:
        """``NidaEngine.nadb(name)``: the lament — a tāʾ marbūṭa opens back into a plain tāʾ before the alif and the hāʾ."""
        w = _END_PUNCT.sub("", nfc(name or ""))
        stem = self._tail_marks.sub("", w, count=1)
        if not stem:
            return None
        if t("ة$", stem):
            stem = stem[:-1] + "ت"
        return {"call": "وَا " + stem + "َاهْ", "stem": stem}
