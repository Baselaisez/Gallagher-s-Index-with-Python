"""``Kalima376``: what a word IS where the first reading gave it the wrong kind — a verb read as a noun, a noun read as a verb, a verb with no tense.

One class a rule, its line in the book in ``src``.  A rule reads the word and its two neighbours; the lexicon is asked through the :class:`Oracle`."""

from __future__ import annotations

import re
from typing import Any, Dict, List, Optional, Tuple

from ..text import nfc
from .asl import Asl, FailWazn, ZarfJumla
from .harf import Harf, t
from .oracle import Oracle

Row = Dict[str, Any]
H = "[\u064b-\u0652]"
LETTER = "[ء-ي]"
WF = "^[وف]َ(?=[ء-ي][\u064b-\u0652].*[ء-ي].*[ء-ي])"
ENC = "(?:نِي|نَا|كَ|كِ|كُمْ|كُمُ|كُمَا|كُنَّ|هُ|هِ|هَا|هُمَا|هِمَا|هُمْ|هِمْ|هُمُ|هِمُ|هُنَّ|هِنَّ)$"
HARF = "^(?![وف]?أهل$)[وفأ]*(?:قد|لقد|سوف|لم|لن|أن|كي|لكي|إما|هل|إنما|الذي|الذين|التي|لما|حتى|إذا|لو|لولا)$"
PRE = {"أ": 12, "ن": 13, "ي": 0, "ت": 3}
NOT_NOUN = "verb|part|pron"


def sub1(rx: str, to: Any, s: str) -> str:
    return re.sub(rx, to, s, count=1)


def letters(w: str) -> str:
    return re.sub(H, "", w)


def enc_of(b: str, tail: str = "") -> str:
    m = re.search("(?:هما|كما|هم|هن|كم|كن|ها|نا|ه|ك%s)$" % tail, b)
    return m[0] if m else ""


def cell(tense: str, i: Optional[int], form: str) -> Dict[str, Any]:
    return {"tense": tense, "i": i, "form": form, "shape138": True}


class Fact:
    """A word, its row, and what stands on its two sides inside the clause."""

    def __init__(self, R: List[Row], i: int):
        r, p, n = R[i], R[i - 1] if i > 0 else None, R[i + 1] if i + 1 < len(R) else None
        self.R, self.i, self.r, self.p, self.n = R, i, r, p, n
        self.w, self.lem = self.word(r), str(r.get("lemma") or "")
        self.b, self.bare, self.k = letters(self.w), not re.search(H, self.w), self.kind(r)
        self.pe, self.e = not p or self.ends(p), not n or self.ends(r)
        self.pw = self.word(p) if p and not self.ends(p) else ""
        self.nw = self.word(n) if n and not self.ends(r) else ""
        self.p1, self.n1, self.pk = letters(self.pw), letters(self.nw), self.kind(p) if p else ""

    @staticmethod
    def word(r: Optional[Row]) -> str:
        return re.sub("[^ء-ي\u064b-\u0652]", "", nfc((r or {}).get("w") or ""))

    @staticmethod
    def kind(r: Row) -> str:
        k = r.get("kind") or ""
        return "verb" if k.startswith("verb") else "particle" if k.startswith("particle") else "noun"

    @staticmethod
    def ends(r: Optional[Row]) -> bool:
        return t("[.:!؟؛،]\\s*$", (r or {}).get("w") or "")


class Qaida:
    id = ""
    src = ""

    def __init__(self) -> None:
        self.on = True

    def at(self, x: Fact, e: "Kalima376") -> Optional[Dict[str, Any]]:
        raise NotImplementedError


class Kunna(Qaida):
    id, src = "kunna", "awdah:77"

    def at(self, x, e):
        return {"k": "verb"} if t("^(?:[وف]َ)?كُنَّا$", x.w) and x.k != "verb" else None


class Tafdil(Qaida):
    id, src = "tafdil", "mufassal:655"

    def at(self, x, e):
        c, enc = x.r.get("cell"), x.r.get("enc")
        if x.k != "verb" or enc:
            return None
        if c and c.get("i") == 12 and t("^(?:[وف]َ)?أَ[ء-ي](?:ْ[ء-ي]َ[ء-ي]\u064f|ْ[ء-ي]\u064eى|َ[ء-ي]\u064f?\u0651\u064f?)$", x.w) and (
                x.p and not x.pe and not t("^[وف]?(?:مع|عند|بين|لدى|لدي|خلف|أمام|فوق|تحت)(?:ه|ها|هم|هما|ك|كم|كما|نا|ي)?$", x.p1)
                and not t("^ال.*\u064e\u0651?$|[^ا]\u064e(?:هُ|هَا|هُمْ|كَ|كُمْ)$", x.nw)
                and x.pk == "noun" and not t("^[وف]?(?:أنا|انا|إذا|ما|من|الذي|الذين)$", x.p1) and not t("[\u064e\u0650]$|\u064bا$|ا\u064b$", x.pw) and not (t("ي$", x.pw) and t("^[وف]", x.w)) and not x.p1.startswith("إن") or t("^مِنْ?$", x.nw)):
            return {"k": "afal"}
        if not t("^(?:[وف]َ)?أَ[ء-ي](?:ْ[ء-ي]َ[ء-ي][\u064e\u064f]|ْ[ء-ي]\u064eى|َ[ء-ي][\u064e\u064f]?\u0651[\u064e\u064f]?)$", x.w):
            return None
        return {"k": "afal"} if (
            t("[^ا]\u064bا$|[^ا]ا\u064b$", x.nw) and x.p and not x.pe and x.pk == "noun" and not t("^(?:أنا|انا|الذي)$", x.p1) and not t("^(?:[وف]َ)?أَ(?:صْبَحَ|مْسَى|ضْحَى)$", x.w)
            and (t("\u064f\u0651?$", x.w) or x.w.startswith("وَ") and any(t("^(?:[وف]َ)?أَ[ء-ي](?:\u0652[ء-ي]\u064e[ء-ي]|\u064e[ء-ي]\u064f?\u0651|\u0652[ء-ي]\u064eى)", Fact.word(q)) and Fact.kind(q) == "noun" for q in x.R[max(0, x.i - 4):x.i])
                 or x.w.endswith("ى") and not t("^(?:من|ما)$", x.p1)
                 and not (not Fact.ends(x.n) and x.i + 2 < len(x.R) and t("\u064bا$|ا\u064b$", Fact.word(x.R[x.i + 2]))))
            or t("^(?:[وف]َ)?أَعْمَى$", x.w) or x.w.startswith("وَ") and (t("^(?:خير|شر|أشد)$", x.p1) or t("^أ[ء-ي]{3}$", x.p1) and x.pk == "noun")
            or x.w == "أَدْنَى" and x.nw == "أَنْ") else None


class Inna(Qaida):
    id, src = "inna", "awdah:1310"

    def at(self, x, e):
        return e.ism(x) if (x.k == "verb" and not x.bare and not x.pe and t("^(?:[وف]َ)?(?:[إأ]َ?ِ?نَّ|لَ?كِنَّ|كَأَنَّ|لَعَلَّ|لَيْتَ)$", x.pw) and not t("^[وف]?[يتن]", x.b)) else None


class Maful(Qaida):
    id, src = "maful", "mufassal:148"

    def at(self, x, e):
        c = x.r.get("cell")
        sh = re.search("^((?:أَ[ء-ي]\u0652|[ء-ي]\u064e)[ء-ي](?:\u064e\u0651|\u064e|\u0650|\u0651\u064e)[ء-ي]\u064e)(?:هُ|هَا|هُمْ|هُمَا|كُمْ|نَا|كَ)$", x.w)
        if sh and x.k == "verb" and not x.pe and x.pk == "verb":   # «وَإِنْ كَانَ لَا يُقْسَمُ حَفِظَهُ أَحَدُهُمَا»: the condition waits for its answer; and «حَفِظَ» is not the noun «حِفْظ»
            w = any(t("^(?:[وف]َ)?(?:إِن[\u0650\u0652]?|إِذَا|لَمَّا|كُلَّمَا|مَن[\u0650\u0652]?)$", Fact.word(r)) for r in x.R[max(0, x.i - 6):max(0, x.i - 1)])
            g = sub1("\u064e$", "", sh[1])
            n = e.noun(g)
            if (w or n and c and c.get("tense") == "mazi") and not (n and n.get("pos") != "adj" and nfc(n.get("lemma") or "") == nfc(g)):
                return None
        if x.k != "verb" or x.bare or x.pe or x.pk != "verb" or t("^[وفسل]َ", x.w):
            return None
        if c and c.get("tense") == "majhulMazi" and t("^[ء-ي]ُو[ء-ي]َ$", x.w):
            return e.ism(x)
        return e.ism(x) if ((not c or c.get("tense") == "mazi" and c.get("i") == 0 or c.get("shape138")) and t("\u064e(?:هُ|هَا|هُمْ|هُمَا|كُمْ|نَا|كَ)$|ا(?:هُ|هَا|هُمْ|كَ|كُمْ)$", x.w)
                            and not t("^(?:كان|كاد|كانوا|ليس)$", x.p1)
                            and not (t("^(?:جاء|أتى|دخل|قام|خرج|حضر|قدم|رجع|عاد|وصل|ذهب|شاء|أراد)$", x.p1) and x.i > 1 and t("^[وف]?(?:من|إذا|إن|لما|كلما)$", letters(x.R[x.i - 2].get("w") or "")))
                            and not t("^(?:تعالى|تبارك|سبحانه|وسلم)$", x.p1)   # «اللهُ تَعَالَى زَادَهُمْ», «مَنْ رَحِمَ رَحِمَهُ اللهُ»: praise, or the doer follows
                            and not (x.n and not x.e and (t("\u064f\u0651?$", x.nw) and Fact.kind(x.n) == "noun" or x.n1 == "الله" and not t("[\u064e\u0650]$", x.nw)))
                            and not x.p.get("enc") and not t("\u0652ت[\u064e\u064f\u0650](?:نَا|هُ|هَا|هُمْ|هُمَا)$", x.w)) else None


class Yanna(Qaida):
    id, src = "yanna", "mufassal:987"

    def at(self, x, e):
        return {"k": "anna"} if x.k == "verb" and (t("^(?:[وف]َ)?عَنَّا$", x.w) or x.bare and t("^[وف]?عنا$", x.b)) else None


class Fil(Qaida):
    id, src = "fil", "mufassal:1927"

    def at(self, x, e):
        r = x.r
        if (t("^[ء-ي]\u064eا[ء-ي]\u064fو(?:هُ|هَا|هُمْ|هُمَا|هُنَّ)$", x.w) and x.i > 2 and not x.pe and Fact.kind(x.R[x.i - 3]) == "verb"
                and t("^[وف]?(?:في|من|عن|على|إلى)$", letters(Fact.word(x.R[x.i - 2])))):   # «يَطْغَى فِي الرِّوَايَاتِ عَارُوهَا»: the doer the verb still owes (Marāḥ)
            return None
        if t("^وَ[ء-ي]\u0650ينَا$|\u0652نَانِ$|\u064e\u0651?تِ(?:نَا|هِ|هَا|هِمْ|هِمَا|كَ|كُمْ)$|^أَ[ء-ي]\u064eا[ء-ي]\u0650ي", x.w) or t("^[وف]?ب?دون|^[وف]?مع(?:ه|ها|هم|هما|هن|ك|كم|كما|نا|ي)$", x.b) or t("^[وف]?يا$", x.p1):   # nouns by their letters: «وَطِينَا، عَيْنَانِ، أُمَّتِنَا، بِدُونِ، مَعَكَ»
            return None
        if (x.k == "verb" or x.bare or r.get("pk") or r.get("al") or t("^[وف]?َ?كَ[ء-ي]\u064eا[ء-ي]\u064eت\u0652?$", x.w) or t("^(?:[وفبلك][\u064e\u0650])*ا?ل[\u0652\u0651]", x.w) or t("[\u064b-\u064d]ا?$", x.w) and not x.w.startswith("ل") or "ة" in x.w
                or x.k == "noun" and r.get("gloss") and x.pk == "verb" and t("\u064e(?:هُ|هَا|هُمْ|هُمَا|هُنَّ|كَ|كِ|كُمْ|نَا)$", x.w)
                and not t("^[وف]?(?:قال|قالت|قالوا|يقول|تقول|كان|كانت|كانوا|يكون|تكون|كاد|يكاد|ليس|ليست|عسى|جعل|أخذ|طفق)$", x.p1)
                or t("^[وف]?[بل]?(?:يد|دم|فم|نفس)(?:ه|ها|هم|هما|هن|ك|كم|كما|نا)$|^[وف]?[بلك]أمت?(?:ه|ها|هم|هما|هن|ك|كم|كما|نا|ي)?$|^[وفبلك]?(?:اثن(?:ا|ي|تا|تي)|هذ|هؤلا)", x.b)
                or t("^(?:[وفبلك][\u064e\u0650]?)?بَن(?:ِي|ُو)", x.w)   # «بَنُو، بَنِينَا»: the sons
                or t("^(?:[وفكل][\u064e\u0650])?[أإ][\u064e\u0650]ن\u064e?\u0651\u064e?$", x.pw) and not t("^[وف]?[يتن]", x.b) or e.atf(x) or t("^[وف]?لد(?:ن|ى$|ي)|^[وفبلك]?(?:أب|أخ|حم)[ويا](?:ه|ها|هم|هما|هن|ك|كم|كما|نا)$", x.b)
                or t("^[وف]?َ?[نتيأ]َ[ء-ي]ْ[ء-ي]َ(?:هُ|هَا|هُمْ|كَ|كُمْ|نَا)$", x.w) and r.get("gloss") and not t("^[وف]?(?:ل?أن|لن|ل?كي|حتى|ألا)$", x.p1)
                or x.pk == "particle" and t("^[وف]?(?:في|من|عن|على|إلى|مع)$", x.p1) or x.k == "particle"):
            return None
        known, V = bool(r.get("gloss")), e.verb_end(x)
        if known and not V and not (x.k == "noun" and t(HARF, x.p1) and not x.pe) and not e.clash(x.w, r):
            return None
        v = e.read(x.w)
        if v and (v["cell"].get("tense") or "").startswith("amr") and (v.get("enc") or "").startswith("ك"):   # «قِرَاكُمْ»: no one commands you to yourself
            return None
        if v:
            return {"k": "verb", "v": v}
        if known and not V or not t("[\u064b-\u0652ا]$", x.w):
            return None
        c = e.shape(x.w, x.p1)
        return {"k": "verb", "v": {"cell": c, "enc": None}} if c and (V or t(HARF, x.p1) or not (x.n and not x.e and t("[\u0650\u064d]$", x.nw) and Fact.kind(x.n) == "noun" and not t("^[وفبلك]", x.n1))) else None


class Zaman(Qaida):
    """A verb read as a verb with no tense said: the letter at its head, or its end, says it."""

    id, src = "zaman", "mufassal:1935"

    def at(self, x, e):
        if x.k != "verb" or t("^[وف]?(?:عدا|خلا|حاشا)$", letters(x.w)) or x.r.get("cell") or x.r.get("pk") or x.r.get("al") or x.p and not x.pe and x.pk == "particle" and t("^[وف]?(?:في|من|عن|على|إلى)$", x.p1) and not t("[\u064e\u064f\u0652]$", x.w):
            return None
        if not x.bare:
            v = e.read(x.w)
            if v:
                return {"k": "zaman", "c": v["cell"]}
        s = sub1("^[لس][\u064e\u0650\u0652]?(?=[يتن])", "", sub1("^[وف]\u064e?(?=[ء-ي][\u064b-\u0652]?.*[ء-ي].*[ء-ي])", "", x.w))
        b = letters(s)
        if len(b) < 3:
            return None
        m = re.search("(?:هما|كما|هم|هن|كم|كن|ها|ني|نا|ه|ك)$", b)
        en = m[0] if m else ""
        h = b[:-len(en)] if en and len(b) - len(en) >= 3 else b
        pl = t("(?:ون|وا|ؤن|ؤا|و)$", h)

        def C(tense, i):
            return {"k": "zaman", "c": cell(tense, i, s + "\u064e" if pl and b.endswith("ون") and s.endswith("ن") else s)}

        e0 = re.search(ENC, s) if en else None
        if t("^[يتن]\u064f.*(?:\u064e\u0651?ا?[ء-ي]\u0651?(?:[\u064e-\u0652]|\u064fون\u064e?)?|\u064eو\u0652ن\u064e?|\u064eى)$", s[:-len(e0[0])] if e0 else s):
            return C("majhulMudari", (2 if pl else 0) if b[0] == "ي" else 8 if pl else PRE[s[0]])
        if b[0] == "ي" and not b.startswith("يا"):
            return C("mudari", 2 if pl else 0)
        if x.bare:
            return C("mudari", 8) if t("^ت.{2,}ون$", b) else None
        if t("^ت[\u064e\u064f].*(?:\u0650ي|\u064eي\u0652)نَ$", s):
            return C("mudari", 9)
        if t("^[تنأ][\u064e\u064f][ء-ي]\u0652", s) or t("^[تنأ]\u064f", s) and s.endswith("\u064f") or t("^ت.*ونَ$", s):
            return C("mudari", 8 if pl else PRE[s[0]])
        if t("\u064f\u0651?وا$", s):
            return C("majhulMazi", 2) if t("^ا?[ء-ي]\u064f", s) and t("[\u0650][ء-ي]?\u064f?", s[2:]) else None if t("^[ء-ي]\u064eا?[ء-ي]\u0650", s) else C("mazi", 2)
        if t("\u064e\u0651?تْ$", s):
            return C("mazi", 3)
        return C("mazi", 0) if t("^[ء-ي]\u064e[ء-ي][\u064e\u0650][ء-ي]\u064e$", s) else None


class Ba(Qaida):
    id, src = "ba", "mufassal:44"

    def at(self, x, e):
        if x.k != "verb" or not x.bare or x.lem.startswith("ب") or not t("^[وف]?ب", x.b) or len(sub1("^[وف]", "", x.b)) < 4:
            return None
        r1 = e.root1(x.r)
        return e.ism_bare(x, "^[وف]?ب") if r1 and r1 != "ب" else None


class NasbAlif(Qaida):
    id, src = "nasb-alif", "mufassal:44"

    def at(self, x, e):
        c = x.r.get("cell")
        if x.k != "verb" or not x.bare or not t("[ء-طعغف-مهـ]ا$|[^ا]ن?ا$", x.b) or t("(?:وا|ىا|تما|هما|كما|ها)$", x.b) or not c \
                or not (c.get("i") == 1 or "amr" in (c.get("tense") or "") or c.get("i") == 13 and not t("^[ء-ي]+نا$", x.b)) or len(x.b) < 3:
            return None
        for r in x.R[max(0, x.i - 3):x.i]:
            b = letters(Fact.word(r))
            if t("(?:[^س]ان|هما|تما)$", b) or b.endswith("ا") and (r.get("cell") or {}).get("i") == 1:
                return None
        n = e.ism_bare(x, None, "ا$")
        return None if n and e.alone(x, n.get("n")) else n


class Baina(Qaida):
    id, src = "baina", "mufassal:633"

    def at(self, x, e):
        return e.ism_bare(x) if x.k == "verb" and x.bare and t("^[وف]?(?:بين(?:ي|ك|ه|ها|هما|هم|هن|كم|كما|كن|نا)|رب(?:نا|هم|كم|كما|هما)|أي(?:هم|كم|نا|ها|هما))$", x.b) else None


class Filan(Qaida):
    id, src = "filan", "mufassal:148"

    def at(self, x, e):
        c = x.r.get("cell")
        return e.ism_bare(x) if (x.k == "verb" and x.bare and c and c.get("tense") == "mazi" and c.get("i") == 0 and not t("^(?:كان|كانت|كانوا|كاد|كادت|ثم)$", x.b) and not x.r.get("enc") and not x.pe
                                 and x.pk == "verb" and not x.p.get("enc") and not t("^[وف][ء-ي]{3}|^ل[ء-ي]{3}", x.b) and not t("^(?:قال|قالت|قالوا|قلت|قل|يقول|ليس)$", sub1("^[وف]", "", x.p1))
                                 and x.n and not x.e and Fact.kind(x.n) == "noun" and not t("^(?:الله|من|ما)$", x.n1)) else None


class Li(Qaida):
    id, src = "li", "mufassal:44"

    def at(self, x, e):
        c = x.r.get("cell")
        if x.k != "verb" or not x.bare or not c or not t("^(?:mazi|amr|majhulMazi)$", c.get("tense") or "") or not t("^[وف]?ل", x.b) or len(sub1("^[وف]", "", x.b)) < 4:
            return None
        r1 = e.root1(x.r)
        if not r1 or r1 == "ل" or any(t("^[وفأ]*(?:لو|لولا|لئن|والله|تالله|لوما)$", letters(Fact.word(r))) for r in x.R[:x.i]):
            return None
        return e.ism_bare(x, "^[وف]?ل")


class Sila(Qaida):
    id, src = "sila", "awdah:678"

    def at(self, x, e):
        if x.k != "noun" or not x.bare or x.pe or not t("^(?:[وف]?ل?قد|[وفبلك]?ال(?:ذي|ذين|تي)|[وفبك]?الذي|[ولبك]?لمن|ممن|فمن|كمن|بمن|فيمن)$", x.p1):
            return None
        f = e.q.ask("fromCorpus", x.b)
        if not f or not t("^(?:mazi|majhulMazi)$", f.get("tense") or "") or len(letters(re.sub("[^ء-ي\u064b-\u0652]", "", nfc(f.get("form") or "")))) + 4 < len(x.b):
            return None
        v = e.one(x.b)
        return {"k": "verb", "v": {"cell": dict(f), "enc": v["enc"] if v else x.r.get("enc") or None}}


class Qul(Qaida):
    id, src = "qul", "mufassal:1927"

    def at(self, x, e):
        v = e.one("قُلْ") if x.k == "noun" and t("^[وف]قل$", x.b) and x.bare else None
        return {"k": "verb", "v": {"cell": dict(v["cell"]), "enc": v["enc"]}} if v else None


class Ya(Qaida):
    id, src = "ya", "ajurrumiyya:51"

    def at(self, x, e):
        r = x.r
        if x.k != "noun" or not x.bare or r.get("gloss") or r.get("al") or r.get("pk") or t("[ةى]$", x.b):
            return None
        m = re.search("^[وف]?([لس]?)([يتنأ])([ء-ي]{2,})$", x.b)
        if not m or len(x.b) < 4 or t(Harf.NOUN_Y, sub1("^[وف]?ل?", "", x.b)) or t("^(?:في|من|عن|على|إلى)$", sub1("^[وف]", "", x.p1)):
            return None
        h = t(HARF, x.p1) and not x.pe
        end = t("(?:ون|وا|ؤن|ؤا|وه|وها|وهم|وك|وكم|وني|هم|ه|ها|هما|ني|ك|كم|ن|نا)$", x.b)
        if m[2] != "ي" and not h or t("^[وف]?ي[ء-ي]+ي$", x.b) and not h and len(x.b) < 5 or e.q.ask("lex", x.b):
            return None
        g = sub1("^[لس](?=[يتن])", "", sub1("^[وف]", "", x.b))
        z = re.search("(?:هما|كما|هم|هن|كم|كن|ها|ني|نا|ه|ك)$", g)
        en = z[0] if z else ""
        stem = g[:-len(en)] if en and len(g) - len(en) >= 3 else g
        i = (8 if m[2] == "ت" else 2) if t("(?:ون|وا|ؤن|و)$", stem) and end else PRE[m[2]]
        return {"k": "verb", "v": {"cell": cell("mudari", i, stem), "enc": None if stem == g else en}}


class Mitta(Qaida):
    """«مِتُّ، دِمْنَا»: the hollow verb whose first letter takes the kasra."""

    id, src = "mitta", "mumti:2311"

    def at(self, x, e):
        m = re.search("^((?:[وف]\u064e)?)([مد])\u0650(ت[\u064e-\u0650]\u0651(?:مْ)?|تْنَا|مْت[\u064e-\u0650](?:مْ)?|مْنَا)$", x.w)
        if not m or m[2] == "م" and m[3].startswith("م") or m[2] == "د" and m[3].startswith("ت"):
            return None
        v = e.one(m[2] + "\u064f" + m[3])
        return {"k": "verb", "v": dict(v, cell=dict(v["cell"], form=m[2] + "\u0650" + m[3]))} if v else None


class Khafu(Qaida):
    """«خَافُوا»: the past and the command are written alike in the hollow verbs of fatḥa; told of someone, it is the past, unless a call or another command stands in the sentence."""

    id, src = "khafu", "ibn_aqil:10356"

    def at(self, x, e):
        c = x.r.get("cell")
        if x.k != "verb" or not c or not (c.get("tense") or "").startswith("amr") or not t("^[وف]?(?:خاف|نام|نال|هاب)وا$", x.b) or t("^(?:خافا|ناما|نالا|هابا)$", x.p1):
            return None
        if any(t("^[وف]?يا$", letters(Fact.word(r))) or Fact.kind(r) == "verb" and ((r.get("cell") or {}).get("tense") or "").startswith("amr") for j, r in enumerate(x.R) if j != x.i and r):
            return None
        return {"k": "zaman", "c": {"tense": "mazi", "i": 2, "form": sub1("^(.)ا(.)وا$", "\\1\u064eا\\2\u064fوا", sub1("^[وف]", "", x.b))}}


class Hatta(Qaida):
    """«حَتَّى يَلِجَ»: after «حَتَّى» a noun would be in jarr; a word on yāʾ, tāʾ or nūn that ends on a fatḥa is the muḍāriʿ in naṣb."""

    id, src = "hatta", "ajurrumiyya:53"

    def at(self, x, e):
        if x.k != "noun" or x.bare or x.pe or not t("^[وف]?حتى$", x.p1) or x.r.get("gloss") or x.r.get("al") or not t("^[يتن][\u064e\u064f].*[^اةى\u064b]\u064e$", x.w) or len(x.b) < 3:
            return None
        return {"k": "verb", "v": {"cell": cell("mudari", PRE[x.b[0]], sub1("\u064e$", "\u064f", x.w)), "enc": None}}


class LamKay(Qaida):
    """«لِأُصْلِحَ»: the lām of «so that» stands before a muḍāriʿ and never before a past, so the hamza on a ḍamma is the speaker's."""

    id, src = "lam-kay", "kafiya:721"

    def at(self, x, e):
        c = x.r.get("cell")
        m = x.k == "verb" and not x.bare and not x.r.get("enc") and c and t("^majhulMazi|^mazi", c.get("tense") or "") and re.search("^لِ(أ\u064f[ء-ي]\u0652[ء-ي]\u0650[ء-ي])\u064e$", x.w)
        return {"k": "zaman", "c": {"tense": "mudari", "i": 12, "form": m[1] + "\u064f"}} if m else None


class Amir(Qaida):
    """«أَمِيرُ الْمُؤْمِنِينَ»: a word annexed to the noun after it, or bearing a pronoun, is the noun «أَمِير», not «I supply»."""

    id, src = "amir", "shudhur:34"

    def at(self, x, e):
        m = x.k == "verb" and re.search("^(?:[وف]\u064e)?أ\u064eم\u0650ير[\u064e-\u0650](هُ|هِ|هَا|هُمْ|هِمْ|كُمْ|كَ|نَا)?$", x.w)
        if not m or not m[1] and not x.n1.startswith("ال"):
            return None
        return {"k": "ism", "n": e.noun("أَمِير") or {"lemma": "أَمِير", "gloss": None, "root": "أ م ر"}, "enc": letters(m[1]) if m[1] else None}


class Wiqaya(Qaida):
    """«فَكِيدُونِي»: before the nūn that shields the ending stands a verb; a hollow or sound measure on wāw is the command to many."""

    id, src = "wiqaya", "kafiya:500"

    def at(self, x, e):
        if x.k != "noun" or x.bare or x.r.get("gloss") or x.r.get("al"):
            return None
        m = re.search("^(?:[وف]\u064e)?((?:[ء-ي]\u0650ي|[ء-ي]\u064fو|ا[\u064e-\u0650]?[ء-ي]\u0652[ء-ي][\u064e-\u0650])[ء-ي]\u064fو)نِي$", x.w)
        if not m or e.noun(m[1] + "ن"):
            return None
        return {"k": "verb", "v": {"cell": {"tense": "amr", "i": 8, "form": m[1] + "ا"}, "enc": "ني"}}


class AlamFil(Qaida):
    """«ابْنِ يَعِيشَ»: what «ابْن» is annexed to is a name, though it wears a verb's measure."""

    id, src = "alam-fil", "mufassal:56"

    def at(self, x, e):
        ok = x.k == "verb" and not x.bare and not x.r.get("enc") and t("^[وفبل]?(?:ابن|بن)$", x.p1) and t("^[يت]\u064e[^ًٌٍ]*[\u064e\u0650]$", x.w)
        return {"k": "ism", "n": {"lemma": sub1("[\u064e\u0650]$", "", x.w), "gloss": None}, "enc": None} if ok else None


class Faqada(Qaida):
    """«فَقَدَ الرَّجُلُ مَالَهُ»: three written fatḥas are the verb «to lose»; «فَ» with «قَدْ» rests its dāl.  Then «مَالَهُ» is what was lost."""

    id, src = "faqada", "mufassal:1927"

    def at(self, x, e):
        if x.k == "particle" and t("^ف\u064eق\u064eد\u064e$", x.w) and x.n and Fact.kind(x.n) == "noun":
            return {"k": "verb", "v": {"cell": {"tense": "mazi", "i": 0, "form": "فَقَدَ"}, "enc": None}}
        m = x.k == "verb" and re.search("^مَالَ(هُ|هَا|هُمْ|كَ)$", x.w)
        if not m or x.i < 2 or Fact.kind(x.R[x.i - 2]) != "verb" or Fact.kind(x.p) != "noun":
            return None
        return {"k": "ism", "n": e.noun("مَال") or {"lemma": "مَال", "gloss": None, "root": "م و ل"}, "enc": letters(m[1])}


class Sitta:
    """The five nouns by their letters: «أبو، أبا، أبي» are «أَب», «فو، فا» with a pronoun is «فَم» (al-Ājurrūmiyya 28; Awḍaḥ 165)."""

    LEMMA = {"أب": "أَب", "أخ": "أَخ", "ف": "فَم"}
    PRON = "(ه|ها|هم|هما|هن|ك|كم|كما|كن|نا)"

    @classmethod
    def at(cls, x: Fact, e: "Kalima376") -> Optional[Dict[str, Any]]:
        if t("[\u064b-\u064d\u0651]", x.w) or t("\u0650ي\u064e", x.w) and not t("^[وفبلك]?[بل]?[أ]", x.b):
            return None
        m = re.search("^([وف]?)([لبك]?)(أب|أخ)([ويا])" + cls.PRON + "?$", x.b)
        stem = m[3] if m else ""
        if not m:
            m = re.search("^([وف]?)()(ف)([وا])" + cls.PRON + "$", x.b)
            if not m or x.pk != "verb" or x.pe or t("^[وف]?ب", x.n1):
                return None
            stem = "ف"
        if not m[5] and m[3] == "أب" and m[4] == "ي" and t("^(?:بن|ابن)$", x.n1):
            return {"n": {"lemma": "أُبَيّ", "gloss": True, "root": "أ ب ي"}, "enc": None, "by": "ubayy"}
        if t("\u064f(?!و|خ?\u064eو)", x.w[:4]) and t("أ\u064f", x.w) or x.k == "verb" and not x.bare and t("\u064fو\u0652?ا|\u064e[وي]\u0652", x.w) or m[4] == "و" and t("\u064eو", x.w):
            return None
        n = e.noun(cls.LEMMA[stem])
        if not n:
            return None
        jarr = bool(m[2]) or x.pk == "particle" and t("^[وف]?(?:من|عن|إلى|الى|على|في|مع)$", x.p1)
        ya = not m[5] and m[4] == "ي"
        lem = re.sub("[\u064b-\u0652]", "", str((x.n or {}).get("lemma") or ""))
        own = ya and not jarr and x.pk in ("verb", "particle") and not x.pe or ya and (
            x.e or bool(x.n) and Fact.kind(x.n) in ("verb", "particle") or t("^[وفبلك][ء-ي]{2,}$", x.n1) and bool(x.n) and not t("^[وفبلك]", lem))
        return {"n": n, "enc": m[5] or ("ي" if own and not (x.n and not x.e and Fact.kind(x.n) == "noun") else None), "by": "sitta"}

    @staticmethod
    def take(r: Row, a: Dict[str, Any]) -> None:
        n = a["n"]
        name = r.get("kind") == "noun" and r.get("gloss") and re.match("^أَب[ُ\u064e\u0650][ويا] ", nfc(str(r.get("lemma") or "")))   # «أَبُو بَكْرٍ» is a man's name in the lexicon and stays it
        r.update(kind="noun", cell=None, pk=None, enc=a["enc"], by=a["by"])
        if not name:
            r.update(lemma=n["lemma"], gloss=n["gloss"])
            if n.get("root"):
                r["root"] = n["root"]


class Kalima376:
    """The rules in the page's order; the first that speaks of a word changes it, and the word after it sees the change."""

    RULES = (Kunna, Tafdil, Inna, Maful, Yanna, Fil, Zaman, Mitta, Ba, NasbAlif, Baina, Filan, Li, Sila, Qul, Ya, Khafu, Hatta, LamKay, Amir, Wiqaya, AlamFil, Faqada)

    def __init__(self, oracle: Oracle):
        self.q, self.rules = oracle, [c() for c in self.RULES]

    def __getitem__(self, rid: str) -> Qaida:
        return next(q for q in self.rules if q.id == rid)

    def one(self, w: str) -> Optional[Dict[str, Any]]:
        return self.q.ask("one", w)

    # ── the forms a written verb goes back to
    @staticmethod
    def forms(w: str) -> List[Tuple[str, Optional[int], Optional[str]]]:
        o: List[Tuple[str, Optional[int], Optional[str]]] = []

        def add(x, i, enc):
            if x and len(x) > 3 and not any(z[0] == x for z in o):
                o.append((x, i, enc))

        s = sub1(WF, "", w)
        st = [s, w]
        if t("^أَ[ء-ي][\u064e-\u0652]", s):
            st.append(s[2:])
        if t("^(?:سَ|لَ)[يتنأ]", s):
            st.append(s[2:])
        if t("^لِ[يتنأ]", s):
            st.append(s[2:])
        for z in st:
            q: List[Tuple[str, Optional[str]]] = [(z, None)]
            e = re.search(ENC, z)
            if e:
                c = z[:-len(e[0])]
                q.append((c, e[0]))
                if c.endswith("تُمُو"):
                    q.append((c[:-2] + "ْ", e[0]))
                elif t("[\u064f\u064e]وْ?$", c):
                    q.append((sub1("ْ$", "", c) + "ا", e[0]))
            for x, enc in q:
                add(x, None, enc)
                if x.endswith("نَا"):
                    add(sub1("(ْ?)نَا$", "ْتُ", x), 13, enc)
                if x.endswith("نَّا"):
                    add(sub1("نَّا$", "نْتُ", x), 13, enc)
                if x.endswith("كُنَّا"):
                    add("كُنْتُ", 13, enc)
                if x.endswith("ؤُا"):
                    for v in ("أُ", "ءُوا", "أُوا"):
                        add(sub1("ؤُا$", v, x), None, enc)
                if x.endswith("ؤُنَ"):
                    add(sub1("ؤُنَ$", "ؤُونَ", x), None, enc)
                    add(sub1("ؤُنَ$", "أُونَ", x), None, enc)
                if x.endswith("اؤُ") and not enc:   # «بَاؤُهُ» is the letter bāʾ and its pronoun
                    add(sub1("ؤُ$", "ءُوا", x), 2, enc)
                if x.endswith("ُوا") and x[0] in "نأيت":
                    add(sub1("ُوا$", "ُو", x), None, enc)
                if "ْئَ" in x:
                    for m in list(o):
                        if "ْئَ" in m[0]:
                            add(m[0].replace("ْئَ", "ْأَ", 1), m[1], m[2])
                if x[:1] in ("ي", "ت", "ن", "أ"):
                    if t("[ء-ي]\u0651?[\u064e\u0650\u0652]$", x):
                        add(nfc(x[:-1] + "ُ"), None, enc)
                        if x.endswith("ِ"):
                            add(x + "ي", None, enc)
                        if x.endswith("ِيَ"):
                            add(x[:-1], None, enc)
                    if x.endswith("نَّ"):
                        add(sub1("َ?نَّ$", "ُ", x), None, enc)
                        add(sub1("ُ?نَّ$", "ُونَ", x), None, enc)
                    if t("َاً$|ًا$", x):
                        add(sub1("َاً$|ًا$", "ُ", x), None, enc)
                if enc and x.endswith("نِ"):   # «بُطُونِهَا»: the nūn of protection stands before the speaker's yāʾ alone
                    pass
                elif x.endswith("ُونِ"):
                    add(sub1("ُونِ$", "ُوا", x), None, "ني")
                    add(x[:-1] + "َ", None, "ني")
                elif t("[\u064eا]نِ$", x):
                    add(x[:-2], None, "ني")
                    add(sub1("انِ$", "ى", x), None, "ني")
                    if t("^[يتنأ].*[\u064e]نِ$", x):
                        add(sub1("َنِ$", "ُ", x), None, "ني")
                        add(sub1("ِيَنِ$", "ِي", x), None, "ني")
        return o

    def read(self, w: str) -> Optional[Dict[str, Any]]:
        for x, i, enc in self.forms(w):
            v = self.one(x)
            if v:
                c = dict(v["cell"])
                if i is not None:
                    c["i"] = i
                    if i == 13:
                        f = sub1(WF, "", sub1(ENC, "", w) if enc else w)
                        c["form"] = f if (v.get("lemma") or "").startswith("أ") else sub1("^أَ(?=[ء-ي][\u064e-\u0652])", "", f)
                if c.get("tense") == "mudari" and not enc and w.endswith("\u0650") and str(c.get("form") or "").endswith("\u0650ي"):   # «قِفَا نَبْكِ»: the yāʾ is cut
                    c["tense"], c["form"] = "majzum", c["form"][:-1]
                return {"cell": c, "enc": v["enc"] or (letters(enc) if enc else None)}
        return None

    # ── the measure alone, where the lexicon holds nothing
    @staticmethod
    def shape(w: str, p1: str) -> Optional[Dict[str, Any]]:
        s = sub1("^[سل]َ(?=[يتن])", "", sub1(WF, "", w))
        k = re.sub("[^ء-ي]", "", s)
        if t("\u064e\u0651?تْ$", s) and len(k) >= 4 and not t("^[يتن]", s):
            return cell("majhulMazi" if t("^(?:ا?[ء-ي]?\u0652?[ء-ي]\u064f|سِيئ)", s) else "mazi", 3, s)
        if t("^[ء-ي]\u064eا[ء-ي]\u064e$", s):
            return cell("mazi", 0, s)
        if t("^(?:ي[\u064e\u064f]|[تن][\u064e\u064f]).*(?:\u064f\u0651?|\u064f\u0651?ونَ|\u064e\u0651?وْنَ)$", s) and 3 <= len(k) <= 8 and not t("ا[ء-ي]ُ$", s) and not t("^تَ[ء-ي]َ[ء-ي]ّ?ُ", s):
            return cell("mudari", (8 if s[0] == "ت" else 2) if t("ونَ$|وْنَ$", s) else PRE[s[0]], s)
        if not p1:
            return None
        if t("^[وفأ]*(?:أن|لن|كي|لم|لا|قد|لقد|سوف|ألا)$", p1) and t("^[يتنأ][\u064e\u064f]", s) and len(k) >= 3 and not re.search("[\u064b-\u064d]", s) and not (p1 == "لا" and s[0] != "ي"):
            return cell("mudari", PRE[s[0]], s)
        if t("^[ء-ي][\u064e\u064f].*(?:\u0652|[يو])ت[\u064e\u064f]$", s) and len(k) >= 4 and t("^[وفأ]*(?:قد|لقد|الذي|إذ|إذا|لما|لو)$", p1):
            return cell("majhulMazi" if t("^[ء-ي]\u064f", s) else "mazi", 6 if s.endswith("\u064e") else 12, s)
        if t("^(?:[وفبلك]?(?:من|ما)|[وفبلك]*الذي|ممن|مما|فيمن)$", p1) and t("^[ء-ي]\u064e(?:[ء-ي][\u064e\u0650][ء-ي]\u064e|[ء-ي]\u064e?\u0651\u064e?|ا[ء-ي]\u064e)$", s) \
                and not s.startswith("مَعِيَ") and not t("^(?:مَعَ|قَبْلَ|بَعْدَ|عِنْدَ)$", s):
            return cell("mazi", 0, s + "\u064e" if t("[ء-طعغف-مهـنوي]\u0651?$", s) else s)
        return None

    def verb_end(self, x: Fact) -> bool:
        if "ة" in x.w:
            return False
        if t("\u064e\u0651?تْ$", x.w) or t("[ء-هي]\u0652نَا$", x.w) and not t("(?:َ|ِ)يْنَا$", x.w) and not t("^(?:[وف]َ)?(?:مِنْ|عَنْ|لَدُنْ)نَا$", x.w):
            return True
        return not x.pe and x.p1 != "" and t("^(?:[وفبلك]?(?:من|ما)|[وفبلك]*الذي|ممن|مما)$", x.p1) and bool(self.shape(x.w, x.p1)) and not t("^[يتن]", x.w)

    # ── the noun a word is
    def noun(self, g: str) -> Optional[Dict[str, Any]]:
        return self.q.ask("nounFromCorpus", g)

    def ism(self, x: Fact) -> Optional[Dict[str, Any]]:
        e = re.search(ENC, x.w)
        h = x.w[:-len(e[0])] if e else x.w
        n = self.noun(sub1("[\u064b-\u0650]$", "", h)) or self.noun(sub1("\u064e?ا$", "\u064eى", h))
        enc = letters(e[0]) if e else None
        if not n and e and t("^[ء-ي]\u064e[ء-هي]\u0652[ء-ي]\u064e$", h):
            return {"k": "ism", "enc": enc}
        if n and t(NOT_NOUN, n.get("pos") or ""):
            n = None
        return {"k": "ism", "n": n, "enc": enc} if n or not x.r.get("gloss") and not x.r.get("cell") else None

    def ism_bare(self, x: Fact, pre: Optional[str] = None, post: Optional[str] = None) -> Optional[Dict[str, Any]]:
        h = sub1(pre, "", x.b) if pre else x.b
        w0 = sub1("^[وف](?=[ء-ي]{3})", "", h)
        hs = [sub1(post, "", h), sub1(post, "", h), sub1("يا$", "ى", h), sub1(post, "ة", h)] if post else [h]
        if not pre and w0 != h:
            hs.append(sub1(post, "", w0) if post else w0)
        e = enc_of(h, "|ي")
        if not post and e and len(h) - len(e) >= 2:
            hs += [h[:-len(e)], sub1("ت$", "ة", h[:-len(e)])]
        for g in hs:
            if len(g) < 2:
                continue
            n = self.noun(g)
            if not n or t(NOT_NOUN, n.get("pos") or ""):
                n = self.q.ask("lex", g)
            if n and not t(NOT_NOUN, n.get("pos") or ""):
                return {"k": "ism", "n": n, "enc": e if not post and g != h else None, "jarr": bool(pre)}
        return None

    @staticmethod
    def alone(x: Fact, n: Optional[Dict[str, Any]]) -> bool:
        """«ذهبا إلى السوق»: with nothing before it that governs, a noun in naṣb could only be a maṣdar (Awḍaḥ 2:193)."""
        c = x.r.get("cell") or {}
        if not n or c.get("i") != 1 or "mazi" not in (c.get("tense") or "") or not (
                x.pe or t("^[وف]?(?:ثم|قد|لقد|لما|حتى|اذا|إذا|حين)$", x.p1) or x.b.startswith("ف") and not nfc(x.lem).startswith("ف")):
            return False
        lem = sub1("[\u064b-\u0650]$", "", nfc(str(n.get("lemma") or "")))
        if n.get("masdar") or t("^(?:مثلا|غدا|ابدا|أبدا|يوما|ليلا)$", x.b):
            return False
        return not (t("^[ء-ي][\u064e-\u0650][ء-ي](?:\u0652[ء-ي]ة?|\u0651)$", lem) and not n.get("plural"))

    def atf(self, x: Fact) -> bool:
        """«وَصِلَتِهَا» behind a noun: the wāw joins «صِلَة»; the verb would rest its tāʾ («وَصَلَتْهَا»)."""
        m = re.search("^[وف]\u064e([ء-ي].*\u064e)ت[\u064e-\u0650]?(?:هُ|هِ|هَا|هُمَا|هِمَا|هُمْ|هِمْ|كَ|كُمْ|نَا)$", x.w)
        n = self.noun(m[1] + "ة") if m and x.pk == "noun" else None
        return bool(n) and sub1("[\u064b-\u0650]$", "", nfc(str(n.get("lemma") or ""))) == m[1] + "ة"

    @staticmethod
    def own(r: Row, R: Optional[List[Row]] = None, i: int = 0) -> None:
        """«ليتمكن»: the letters taken for an attached pronoun are the verb's own, its cell ends with them already."""
        c = r.get("cell")
        if not r.get("enc") or not c or not c.get("form") or not (r.get("kind") or "").startswith("verb"):
            return
        f, b = re.sub("[^ء-ي]", "", nfc(c["form"])), letters(Fact.word(r))
        if R and i and t("^[وف]", b) and R[i - 1].get("enc") and Fact.kind(R[i - 1]) == "noun" and not Fact.ends(R[i - 1]):   # «مِنْ قَوْمِكَ وَأَهْلِكَ»
            return
        if len(f) >= 3 and b.endswith(f) and re.fullmatch("[وف]?[لس]?", b[:len(b) - len(f)]):
            r["enc"] = None

    @staticmethod
    def clash(w: str, r: Row) -> bool:
        """The noun the lexicon gives is written with other vowels than the word bears («صَرَّفْنَا» is no «صَرْف»)."""
        lem = sub1("[\u064b-\u0650]$", "", re.sub("[^ء-ي\u064b-\u0652]", "", nfc(str(r.get("lemma") or ""))))
        if len(lem) < 4:
            return False
        a, b = (re.findall("[ء-ي][\u064b-\u0652]*", z) for z in (sub1(WF, "", w), lem))
        if len(a) < len(b) or len(b) < 3 or any(p[0] != q[0] for p, q in zip(a, b)):
            return False
        return any(p[1:] and q[1:] and p[1:] != q[1:] for p, q in zip(a[:len(b) - 1], b[:-1]))

    @staticmethod
    def root1(r: Row) -> str:
        c = re.sub("[^ء-ي]", "", str(r.get("root") or ""))[:1]
        return "ء" if c and c in "أإؤئآ" else c

    # ── the change
    def take(self, r: Row, a: Dict[str, Any], x: Fact) -> bool:
        k = a["k"]
        if k == "anna":
            r.update(kind="particle", cell=None, lemma=None, gloss=None, pk=None, enc=None)
        elif k == "zaman":
            r["cell"] = a["c"]
        elif k == "afal":
            g = sub1("\u064f$", "", sub1("^[وف]َ", "", x.w))
            n = self.noun(g)
            r.update(kind="noun", cell=None, pk=None, lemma=n["lemma"] if n else g)
            if n and n.get("gloss"):
                r["gloss"] = True
        elif k == "ism":
            n = a.get("n")
            r.update(kind="noun", cell=None, pk=None, enc=a["enc"])
            if n:
                r.update(lemma=n["lemma"], gloss=n["gloss"])
                if n.get("root"):
                    r["root"] = n["root"]
        else:
            v = a.get("v") or self.read(x.w)
            if not v:
                return False
            r.update(kind="verb", pk=None, cell=v["cell"], enc=v["enc"], gloss=None, lemma=None)
        r["by"] = a["rule"]
        return True

    def run(self, rows: List[Row]) -> List[Row]:
        R = [dict(r) for r in rows]
        for i, r in enumerate(R):
            if not r.get("w"):
                continue
            x = Fact(R, i)
            if len(x.w) < 3:
                continue
            self.own(r, R, i)
            if Asl.at(r, x, self.q) and Asl.described(x):
                r["naat"] = True
            z = ZarfJumla.at(x)
            if z:
                r.update(self.q.ask("zarf", z), by="zarf-jumla")
                continue
            if FailWazn.at(x):
                r.update(kind="noun", cell=None, enc=None, pk=None, lemma=None, gloss=None, root=None, al=False, by="fail-wazn")
                continue
            s = Sitta.at(x, self)
            if s:
                Sitta.take(r, s)
                continue
            for q in self.rules:
                a = q.at(x, self) if q.on else None
                if a:
                    a["rule"] = q.id
                    self.take(r, a, x)
                    break
        return R
