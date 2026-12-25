"""``Rasm376`` and ``Shakl376``: the spelling of a word.

An alif is preceded by a fatḥa and by nothing else, so a letter written bare before it has one; a shadda with no vowel is no spelling of a word."""

from __future__ import annotations

import re
from typing import Any, Dict, List

from ..text import nfc

HARAKA = "[\u064b-\u0652]"


class Rasm:
    MARK = re.compile(HARAKA)

    # the closed words whose last alif stands on a fatḥa whatever follows: «لَمّا، إِلّا، كَلّا، عَلَيْها»
    OWN_FATHA = ("^(?:[وفأ]\u064e?)?(?:ل\u064eم|[إأ][\u064e\u0650][ملن]|ك\u064eل|[مع][\u0650\u064e][من]|ه\u064eل|ك\u064fن|ل\u064e?[كٰ]*\u0650ن)\u0651ا$"
                 "|^(?:عَلَ|إِلَ|لَدَ|فِ)يْ?هَ?ا$")

    @classmethod
    def word(cls, w: str) -> str:
        if not cls.MARK.search(w) or re.match("(?:[وف]\u064e?)?بال[\u064e-\u0650](?!ا)", w):   # «بالِغُوهُ»: a vowelled lām is no article's; v371-R reads it as typed
            return w

        # «رَجُلا»: a last alif after a bare letter is as often the tanwīn's as the dual's; nothing is written before it
        h = "[\u064b-\u0652]"
        e = re.match("^(.*[ء-ي]%s*[ء-ي]%s*)([ء-ي]\u0651?ا)$" % (h, h), w)
        if e and (re.search("^(?:[وفبلك][\u064e\u0650])*تَ[ء-ي]َ[ء-ي]ُّنا$", w) or not (e[2][0] in "هن" and re.search("[\u064e\u064f]\u0651?$", e[1]))) and not re.search(cls.OWN_FATHA, w):
            return cls.word(e[1]) + e[2]

        def fix(m: "re.Match[str]") -> str:
            c, s, o = m[1], m[2], m.start()
            if c in "اآىءأإ" and c not in "ءأ" or c == "و" and re.search("\u064f\u0651?$", w[:o]) or not s and o == 0 and not re.search("[\u064b-\u0652]", w[2:]):
                return m[0]
            return c + "\u064e" + s

        return re.sub("([ء-ي])(\u0651?)(?=[اى](?![\u064b\u0651]))", fix, w)

    @classmethod
    def text(cls, t: str) -> str:
        if not t or not re.search("[ء-ي]\u0651?[اى]", t) or not cls.MARK.search(t):
            return t
        s = nfc(t)
        v = nfc("".join(cls.word(w) for w in re.split(r"(\s+)", s)))
        return t if v == s else v


class Shakl:
    ILL = re.compile("[ء-ي]\u0651(?:$|(?:ه|ك)[\u064b-\u0650]|(?:هَا|هُمْ|هِمْ|هُمُ|هُمَا|هِمَا|كُمْ|نَا)$)")
    FORM = {"اولاهما": "أُولَاهُمَا", "اولاها": "أُولَاهَا", "احداهما": "إِحْدَاهُمَا", "احداها": "إِحْدَاهَا", "اخراهما": "أُخْرَاهُمَا"}

    @staticmethod
    def fix(o: str) -> str:
        t = re.sub("([ء-ي])\u0651(?=[اى])", "\\1\u064e\u0651", nfc(o or ""))
        t = re.sub("((?:^|[^ء-ي])(?:[وفبتك][\u064e\u0650]?)*(?:ال|لِ?ل))\u0651(?=ه[\u064b-\u0652]?$)", "\\1\u064e\u0651", t, count=1)
        t = re.sub("([\u064e\u064f\u0650])\u0651\u0652|\u0651\u0652", lambda m: (m[1] or "") + "\u0651", t)
        return nfc(re.sub("[\u064b\u064d]ا(?=[هك])", "\u064eا", t, count=1))

    @classmethod
    def close(cls, o: str, k: str, rule: str, b: str, prev: str) -> str:
        f = cls.FORM.get(re.sub("^[وف](?=..)", "", re.sub("[أإآ]", "ا", b)))
        if f and re.search("[\u064b\u064c\u064d]", o):
            return (b[0] + "\u064e" if b[:1] in "وف" and b else "") + f
        if not cls.ILL.search(o) or rule == "mabni" and not re.search("^[وفبلك]*(?:كل|رب|عم|أم|حق|أي)(?:ه|ها|هم|هما|ك|كم|نا)?$", b):
            return o
        if re.search("^[وف]?[بلك](?:كل|رب|حق|عم|أم|حد|ظن|شر|جد|سر|أي)", b) or re.search("^[وف]?(?:من|عن|في|على|إلى)$", prev):
            k = "jarr"
        elif re.search("^[وف]?أي(?:هم|هما|ها)$", b):
            k = "raf"
        e = {"raf": "\u064f", "nasb": "\u064e", "jarr": "\u0650"}.get(k)
        if not e:
            return o
        s = re.sub("\u0651(?=$|[هكن])", e + "\u0651", o, count=1)
        if s == o:
            return o
        if k == "jarr":
            s = re.sub("هُ$", "هِ", s)
            s = re.sub("هُمْ$", "هِمْ", s)
            s = re.sub("هُمَا$", "هِمَا", s)
        return s

    @staticmethod
    def fail(x: Dict[str, Any]) -> None:
        """«وَاهِب», «فَاهِم»: an alif that bears no hamza bears no vowel; a word typed with its vowels keeps them."""
        o = nfc(x["out"])
        if not re.search("^[وف]\u064e?ا[\u064e\u064f\u0650]", o):
            return
        w = re.sub("[^ء-ي\u064b-\u0652]", "", nfc(str(x.get("w") or "")))
        s = None
        if re.search("[\u064b-\u0652]", w):
            s = None if re.search("ا[\u064e\u064f\u0650]", w) else w
        else:
            m = re.search("^([وف])ا([ء-ي])([ء-ي])(ة?)(ا?)$", w)
            if m:
                k = "\u064d" if x.get("k") == "jarr" else ("\u064b" if m[4] or m[5] else "\u064e") if x.get("k") == "nasb" else "\u064c"
                s = m[1] + "\u064eا" + m[2] + "\u0650" + m[3] + ("\u064e" + m[4] if m[4] else "") + ("\u064bا" if m[5] else k)
        if s and s != o:
            x["out"] = nfc(s)

    @classmethod
    def apply(cls, words: List[Dict[str, Any]]) -> None:
        from .isnad import bare, flat
        for at, x in enumerate(words):
            if isinstance(x.get("out"), str):
                cls.fail(x)
            out = x.get("out")
            if not isinstance(out, str) or "\u0651" not in out:
                continue
            o = nfc(out)
            s = cls.fix(o)
            if bare(x):
                s = nfc(cls.close(s, x.get("k") or "", x.get("rule") or "", flat(x), flat(words[at - 1]) if at else ""))
            if s != o:
                x["out"] = s
            if isinstance(x.get("alts"), list):
                x["alts"] = [cls.fix(a) if isinstance(a, str) else a for a in x["alts"]]
