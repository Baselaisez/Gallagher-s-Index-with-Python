"""``Isnad376``: the chain of narrators, bare — every link gives the man after it his case, and «ابْن» carries it down the names (al-Mufaṣṣal 302)."""

from __future__ import annotations

import re
from typing import Any, Dict, List, Optional, Set

from ..text import nfc
from .harf import t
from .oracle import Oracle

HARAKAT = "[\u064b-\u0652]"


def flat(x: Optional[Dict[str, Any]]) -> str:
    s = re.sub("[\u064b-\u0652\u0670\u0640]", "", nfc((x or {}).get("w") or ""))
    return re.sub("[أإآ]", "ا", re.sub("[^ء-ي]", "", s))


def bare(x: Optional[Dict[str, Any]]) -> bool:
    return not re.search(HARAKAT, (x or {}).get("w") or "")


def stop(x: Optional[Dict[str, Any]]) -> bool:
    return t("[.،؛:؟!»)]\\s*$", (x or {}).get("w") or "")


def shown_out(x: Dict[str, Any]) -> str:
    return nfc(x.get("out") or x.get("w") or "")


def cut(o: str) -> str:
    return re.sub("[\u064b-\u0650\u0652](\u0651?)$", "\\1", re.sub("\u064b(\u0651?)[اى]$", "\\1", o))


def set_(x: Dict[str, Any], n: str, k: str, why: str) -> None:
    n, o = nfc(n), shown_out(x)
    if n == o:
        return
    x["out"], x["k"], x["rule"] = n, k, why
    if isinstance(x.get("alts"), list):
        x["alts"] = [a for a in x["alts"] if nfc(a) != n]
        if o not in x["alts"]:
            x["alts"].insert(0, o)


class Isnad:
    LINK = {"ثنا": "raf", "نا": "raf", "انا": "raf", "حدثنا": "raf", "حدثني": "raf", "اخبرنا": "raf", "اخبرني": "raf", "انبانا": "raf", "انباني": "raf", "رواه": "raf", "اخرجه": "raf", "تابعه": "raf",
            "سمعت": "nasb", "عن": "jarr"}
    SURE = {"ثنا", "نا"}
    NOT = set("به بهذا بها هذا ذلك هو هي هم انه ان من ما في على الى عن لا لم قد كان قال قالا قالوا يقول تقول قالت كل كلهم كلاهما جميعا نحوه مثله الا ثم او ام مرسلا موقوفا مرفوعا مختصرا كما اذا اذ حتى انما انها لو يعني "
              "كذا هكذا هنا عند بعد قبل بين مع كيف متى اين التي الذي الذين هذه تلك اولئك غير بعض يحدث".split())
    BARRED = set("ابراهيم اسماعيل اسحاق يعقوب يوسف داود سليمان هارون ادريس يونس ايوب الياس اسرائيل جبريل ميكائيل فرعون قارون مريم زينب سعاد عمر زفر مضر قثم جشم يزيد يشكر تغلب يعمر احمد اسعد ايمن اسلم اشهب اصبغ اكثم "
                 "اشعث ازهر احنف احوص اخضر اخرم ارقم اوفى اسماء حبان عفان".split())
    HARAKA = {"raf": ("\u064f", "\u064c"), "nasb": ("\u064e", "\u064b"), "jarr": ("\u0650", "\u064d")}

    def __init__(self, words: List[Dict[str, Any]], oracle: Oracle, chain: bool = True, ibn: bool = True):
        self.W, self.q, self.chain, self.ibns = words, oracle, chain, ibn
        self.B = [flat(x) for x in words]
        self.done: Set[int] = set()
        self.proof = sum(b in self.SURE or t("^و?(?:عن|حدثنا|حدثني|اخبرنا|اخبرني|انبانا)$", b) or b == "بن" for b in self.B)

    # ── what stands at a place
    def b(self, i: int) -> str:
        return self.B[i] if 0 <= i < len(self.B) else ""

    def verdict(self, o: str) -> Dict[str, bool]:
        return self.q.ask("verdict", o)

    def barred(self, b: str, o: str) -> bool:
        c = re.sub("^و(?=[ء-ي]{3})", "", b)
        if c.endswith("ة") or t("^[ء-ي]{3,}ان$", c) and c != "ابان" or b in self.BARRED or c in self.BARRED:
            return True
        v = self.verdict(o)
        return bool(v["sure"] and v["barred"])

    def link(self, i: int) -> str:
        b = self.b(i)
        return (self.LINK.get(b) or self.LINK.get(re.sub("^[وف]", "", b)) or "") if b else ""

    def open(self, i: int) -> bool:
        return 0 < i < len(self.B) and not stop(self.W[i - 1])

    def ibn(self, i: int) -> bool:
        return self.open(i) and (t("^(?:بن|بنت|ابنة)$", self.B[i]) or self.B[i] == "ابن" and self.b(i + 1) == "مريم")

    def kunya(self, i: int) -> bool:
        b = self.b(i)
        return t("^[وف]?اب[ويا]$", b) and not (b.endswith("ي") and self.ibn(i + 1))

    def abd(self, i: int) -> bool:
        b = self.b(i)
        return t("^[وف]?(?:عبد|عبيد)$", b) and self.open(i + 1) and self.B[i + 1].startswith("ال") and not (b.endswith("عبيد") and self.B[i + 1].endswith("ي"))

    def propn(self, i: int) -> bool:
        return 0 <= i < len(self.W) and self.verdict(self.W[i].get("out") or self.W[i].get("w") or "")["propn"]

    def verb(self, i: int) -> bool:
        return t("^(?:mazi|raf-verb|jazm|nasbVerb|amr)$", (self.W[i] if 0 <= i < len(self.W) else {}).get("rule") or "")

    def man(self, i: int, sure: bool) -> bool:
        b = self.b(i)
        if not b or len(b) < 3 and not self.kunya(i) or b in self.NOT or re.sub("^[وف]", "", b) in self.NOT or not bare(self.W[i]):
            return False
        if self.kunya(i) or self.abd(i) or t("^[وف]?ابن$", b) or self.ibn(i + 1) or self.propn(i):
            return True
        if t("[^ة]ه$|ها$|هم$|نا$", b):
            return False
        return sure and not self.verb(i) or self.proof >= 2 and (i + 1 >= len(self.B) or bool(self.link(i + 1))) and not t("^ال.*[^ي]$", b)

    # ── the ending written
    def put(self, i: int, k: str, tan: Optional[bool], why: str) -> None:
        if not 0 <= i < len(self.W) or not bare(self.W[i]):
            return
        x, b = self.W[i], self.B[i]
        self.done.add(i)
        if self.kunya(i) or t("^[وف]?ذ[وي]$", b) or t("(?:ى|ا)$", b):
            return
        o, al = shown_out(x), t("^[وف]?[بك]?ال|^[وف]?لل", b)
        c = cut(o)
        if b.endswith("ي") and not c.endswith("\u0651") and (not al or t("^[وف]?ال[ء-ي]ا[ء-ي]ي$", b)) or b != "الله" and t("[ء-ي]{2}(?:ه|ها|هم)$", b):
            return
        if al or tan is False:
            e = self.HARAKA[k][0]
        elif self.barred(b, o):
            e = "\u064e" if k == "jarr" else self.HARAKA[k][0]
        else:
            e = self.HARAKA[k][1 if (t("[\u064b-\u064d]\u0651?[اى]?$", o) if tan is None else tan) else 0]
        if tan is False and not al and k == "jarr" and self.ibn(i + 1) and self.barred(b, o):
            e = "\u064e"
        if b.endswith("عمرو"):
            if e == "\u064b":
                return
            n = (re.sub("ع[\u064b-\u0652]*م.*$", "", c) if len(b) > 4 else "") + "عَمْر" + e + "و"
        else:
            n = c + e + ("ا" if e == "\u064b" and not t("[ةء]$", b) else "")
        set_(x, n, k, why)

    # ── a name, from a place on
    def one(self, i: int, j: int, k: str, why: str, sure: bool) -> int:
        if self.kunya(j):
            if k == "raf" and j == i and not self.B[j].endswith("و"):
                return j + 1
            if not self.open(j + 1) or self.B[j + 1] in self.NOT:
                return j + 1
            return self.one(i, j + 1, "jarr", why, sure)
        if t("^[وف]?ابن$", self.b(j)):
            self.put(j, k, False, why)
            return self.one(i, j + 1, "jarr", why, sure) if self.open(j + 1) else j + 1
        if self.abd(j):
            self.put(j, k, False, why)
            self.put(j + 1, "jarr", None, "mudafIlayh")
            return j + 2
        known = self.propn(j) or self.ibn(j + 1) or j > i or sure or self.barred(self.B[j], "")
        self.put(j, k, False if self.ibn(j + 1) else True if known else None, why if j == i or k != "jarr" else "mudafIlayh")
        return j + 1

    def name(self, i: int, k: str, why: str, sure: bool) -> int:
        if not self.man(i, sure):
            return i
        n, at = len(self.B), self.one(i, i, k, why, sure)
        if self.kunya(i) and at < n and self.open(at) and not t("^[وف]", self.B[at]) and (self.ibn(at + 1) or self.propn(at)) and not self.link(at) and not self.ibn(at):
            at = self.one(i, at, k, why, sure)
        kk = k
        while self.ibn(at):
            self.put(at, kk, False, "nat")
            if not self.open(at + 1) or self.B[at + 1] in self.NOT:
                return at + 1
            at, kk = self.one(i, at + 1, "jarr", why, sure), "jarr"
        while at < n and self.open(at) and t("^ال[ء-ي]+ي$", self.B[at]):
            self.put(at, k, False, "nat")
            at += 1
        if at < n and self.open(at) and t("^و[ء-ي]{3}", self.B[at]) and not self.link(at) and (self.ibn(at + 1) or self.propn(at) or self.kunya(at) or self.B[at] == "وابن" or self.abd(at)):
            return self.name(at, k, "atf", False)
        return at

    def run(self) -> None:
        n = len(self.B)
        if self.chain:
            for i in range(n - 1):
                k = self.link(i)
                if not k or not self.open(i + 1) or not bare(self.W[i]):
                    continue
                b = re.sub("^[وف]", "", self.B[i])
                if b == "انا" and not (any(x in self.SURE for x in self.B) and self.man(i + 1, False)):
                    continue
                sure = b in self.SURE or t("^(?:حدثنا|حدثني|اخبرنا|اخبرني|انبانا|انباني)$", b) and self.proof >= 2
                self.name(i + 1, k, {"raf": "fail", "nasb": "maful"}.get(k, "jarr"), sure)
            if self.proof >= 2:
                for i in range(n - 1):
                    if self.B[i] in ("كلهم", "كلاهما") and self.B[i + 1] == "عن" and bare(self.W[i]):
                        set_(self.W[i], "كُلُّهُمْ" if self.B[i] == "كلهم" else "كِلَاهُمَا", "raf", "mubtada")
        if self.ibns:
            for i in range(1, n):
                if self.ibn(i) and self.B[i] in ("بن", "بنت") and i not in self.done and self.open(i + 1) and bare(self.W[i]):
                    self.down(i)

    def below(self, j: int) -> int:
        if self.kunya(j):
            return self.below(j + 1) if self.open(j + 1) else j + 1
        if self.abd(j):
            self.put(j, "jarr", False, "mudafIlayh")
            self.put(j + 1, "jarr", None, "mudafIlayh")
            return j + 2
        self.put(j, "jarr", not self.ibn(j + 1), "mudafIlayh")
        return j + 1

    def down(self, i: int) -> None:
        h = i - 1
        if h > 0 and self.open(h) and (self.kunya(h - 1) or t("^[وفبلك]*(?:عبد|عبيد)$", self.B[h - 1])):
            h -= 1
        if self.B[h] in self.NOT:
            return
        k = {"و": "raf", "ي": "jarr", "ا": "nasb"}.get(self.B[h][-1:], "") if self.kunya(h) else self.shown(self.W[h])
        if k and h == i - 1:
            self.put(h, k, False, self.W[h].get("rule") or "nat")
        at, kk = i, k
        while self.ibn(at):
            if kk:
                self.put(at, kk, False, "nat")
            if not self.open(at + 1) or self.B[at + 1] in self.NOT:
                break
            at, kk = self.below(at + 1), "jarr"

    @staticmethod
    def shown(x: Dict[str, Any]) -> str:
        m = re.search("(\u064b)\u0651?[اى]$|([\u064c\u064d\u064f\u0650\u064e])\u0651?و?$", nfc(x.get("out") or ""))
        if not m:
            return ""
        e = m[1] or m[2]
        return "raf" if e in "\u064c\u064f" else "jarr" if e in "\u064d\u0650" else "jarr" if x.get("k") == "jarr" else "nasb"

    @classmethod
    def apply(cls, words: List[Dict[str, Any]], oracle: Oracle, chain: bool = True, ibn: bool = True) -> None:
        if len(words) > 1 and any(re.sub("^[وف]", "", flat(x)) in cls.LINK or flat(x) in ("بن", "بنت") for x in words):
            cls(words, oracle, chain, ibn).run()
