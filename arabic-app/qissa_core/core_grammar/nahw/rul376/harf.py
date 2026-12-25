"""``Harf376``: what the letters round a bare particle decide before the sentence is read.

A letter of jarr governs nouns only (al-Mufaṣṣal 44), «أَنْ» enters on verbs and «أَنَّ» on nouns (Awḍaḥ 1310, 1508), «إِنْ … إِلَّا» denies (Mufaṣṣal 2524)."""

from __future__ import annotations

import re
from typing import List, Optional, Sequence

from ..text import NOT_LETTER, nfc, split_ws, strip_ar
from .oracle import Oracle


def b_of(w: str) -> str:
    return NOT_LETTER.sub("", strip_ar(nfc(w or "")))


def t(rx: str, s: str) -> bool:
    return re.search(rx, s) is not None


class Harf:
    NOUN_Y = "^(?:يوم|يوما|يومئذ|يومه|يومهم|يومها|يومي|يومين|يد|يده|يدها|يدي|يدك|يدين|يديه|يديها|يدهم|يمين|يمينه|يمينها|يحيى|يعقوب|يوسف|يونس|يهود|يهودي|يسار|يساره|ياقوت|يأس|يسر|يقين|يقينه|يقظة|يزيد|يعلى|يعمر|يشكر|يمن|يثرب|يتيم|يتامى|يسير|ينبوع|يبس|يافث|ياسر)$"
    MAN = "^(?:لم|لن|لا|قد|قال|قالت|قالوا|كان|كانت|كانوا|هو|هي|ليس|ليست|يكون|سوف|أنا|أنت|أنتم)$"
    HEAVY = "^(?:في|من|عن|علي|ل|ب|عند|مع)(?:ه|ها|هم|هما|هن|ك|كم|نا)$|^لد(?:ن|ي)(?:ه|ها|هم|ك|كم|نا|ي)?$|^(?:لي|به|بها|بهم|عنده|عندها|عندهم|تحته|فوقه|بعده|قبله)$"

    def __init__(self, ws: Sequence[str], os: Sequence[str], oracle: Oracle, skip: Sequence[str] = ()):
        self.ws, self.os, self.q, self.skip = list(ws), list(os), oracle, set(skip)
        self.B = [b_of(w) for w in ws]
        self.hit = False

    def end(self, i: int) -> bool:
        return i >= len(self.B) or i > 0 and t("[.،؛:؟!]$", self.ws[i - 1])

    def b(self, i: int) -> str:
        return self.B[i] if 0 <= i < len(self.B) else ""

    def own(self, i: int) -> str:
        return self.q.ask("tense", self.B[i])

    def past(self, i: int) -> bool:
        return not self.end(i) and (self.own(i).startswith("mazi") or self.q.ask("verbLike", self.ws[i]))

    def object(self, i: int) -> bool:
        b = self.b(i)
        if self.end(i) or not t("(?:ني|ه|ها|هم|هما|ك|كم|نا)$", b) or len(b) < 4 or t("^ال|^رب|^(?:أن|إن|كأن)|ت(?:ه|ها|هم|هما|ك|كم|نا)$", b) or t(self.HEAVY, b) or self.q.ask("closed", b):
            return False
        return not self.q.ask("nounLex", self.ws[i]) and "mazi" in self.q.ask("derive", b)

    def verb(self, i: int) -> bool:
        b = self.b(i)
        if self.end(i) or len(b) < 3:
            return False
        if t(self.MAN, b) and not t("^(?:هو|هي|أنا|أنت|أنتم)$", b):
            return True
        if b[0] == "ي":
            return not t(self.NOUN_Y, b)
        if b[0] not in "تنأ" or len(b) < 4 or t("^(?:تلك|نحن|أبي|أبو|أخي|أهل|أول|أحد|أكثر|أصل|أنه|أنها|أنهم)", b):
            return False
        return "mudari" in self.q.ask("derive", b) and not t("^nn|propn", self.q.ask("pos", self.ws[i]))

    def put(self, i: int, w: str, why: str) -> None:
        if why in self.skip or self.os[i] == w:
            return
        self.os[i], self.hit = w, True

    def amana(self, i: int) -> bool:
        """«مَنْ آمَنَ بِاللَّهِ»: behind «مَنْ» and before what one believes in, «آمن» is the verb and not «آمِن»."""
        if self.b(i + 1) != "آمن" or self.end(i + 2) or not t("^(?:ب..|وعمل|وأصلح|واتقى|وهاجر|منهم|منكم|معه|معك|لي$|له$)", self.B[i + 2]):
            return False
        self.put(i + 1, "آمَنَ", "man-verb")
        return True

    def liman(self, i: int, pre: str) -> None:
        if self.end(i + 1):
            return
        n = self.B[i + 1]
        if t("^(?:حوله|حولها|حولهم|عنده|معه|معهم|في|كان|كانت|لم|لا|هو|هي|قال)$", n) or self.amana(i) or n.startswith("ي") and len(n) > 2 and not t(self.NOUN_Y, n) or self.own(i + 1).startswith("mazi"):
            self.put(i, pre + "لِمَنْ", "man-verb")

    def man(self, i: int, c: str, pre: str) -> None:
        if c != "من" or self.end(i + 1):
            return
        if self.amana(i):
            return self.put(i, pre + "مَنْ", "man-verb")
        n, p = self.B[i + 1], self.B[i - 1] if not pre and not self.end(i) and i > 0 else ""
        if t("^أن(?:ه|ها|هم|هما|ك|كم|ي|ني|نا)?$", n):
            return self.put(i, pre + "مِنْ", "min-an")
        if t(self.MAN, n) or n.startswith("ي") and len(n) > 2 and not t(self.NOUN_Y, n):
            return self.put(i, pre + "مَنْ", "man-verb")
        if t("^(?:في|إلى|عليه|عليها|له|لها|لهم|فيه|فيها|مع|معه|معها|معهم|معي|معك|معنا)$", n) or t("^(?:حولها|حوله|حولهم)$", n) and t("^[وف]?(?:على|إلى|الى|عن|في|كل|بعض)$", p) or pre and n == "أظلم" or self.object(i + 1) \
                or pre and self.own(i + 1).startswith("mazi") and not t("^(?:قبل|بعد|هنا|ثم|أجل|جهة)$", n):
            return self.put(i, pre + "مَنْ", "man-verb")
        if t("^[وف]?(?:قال|قيل|يقال|قالت|قلت)$", p) and t("^(?:هذا|هؤلاء|هذه|ذا)$", n):
            return self.put(i, "مَنْ", "man-verb")
        if t("^[وف]?(?:على|إلى|الى|عن|في)$", p):
            return self.put(i, "مَنْ", "man-jarr")
        if t("^[وف]?ب?(?:كل|أول|قول|غير|بعض)$", p) and self.past(i + 1):
            self.put(i, "مَنْ", "man-head")

    def an(self, i: int, c: str, pre: str) -> None:
        m = re.search("^([بل]?)أن$", c)
        if not m or self.end(i + 1):
            return
        n, h, p = self.B[i + 1], pre + {"ب": "بِ", "ل": "لِ"}.get(m[1], "") + "أَ", self.B[i - 1] if i > 0 else ""
        if t(self.HEAVY, n) or n == "أصل" or self.b(i + 2) == "بن" and not self.end(i + 2) or t("^(?:عبد|عبيد|ابن|أبا|أم)$", n):
            return self.put(i, h + "نَّ", "an-noun")
        if n.startswith("ال"):
            return
        if not m[1] and self.object(i + 1) or self.verb(i + 1) or t("^[وف]?(?:لولا|إلى|الى|إلا|قبل|بعد)$", p) and self.past(i + 1):
            self.put(i, h + "نْ", "an-verb")

    def in_(self, i: int, c: str, pre: str) -> None:
        if c != "إن" or self.end(i + 1):
            return
        k = i + 2
        while k <= i + 3 and not self.end(k):
            if t("^(?:لا|لم|ما|ليس|لن)$", self.B[k - 1]):
                break
            if self.B[k] == "إلا":
                return self.put(i, pre + "إِنْ", "in-illa")
            k += 1
        n = self.B[i + 1]
        if t("^(?:عبد|ابن|أبا|(?:أب|أخ|حم)ا(?:ه|ها|هم|هما|ك|كم|نا))$", n) or self.b(i + 2) == "بن" and not self.end(i + 2):
            return self.put(i, pre + "إِنَّ", "in-noun")
        if t("^كاد(?:وا|ت)?$", n) or self.object(i + 1):
            self.put(i, pre + "إِنْ", "in-verb")

    def lakin(self, i: int, c: str, pre: str) -> None:
        if c != "لكن" or self.end(i + 1):
            return
        n = self.B[i + 1]
        if t(self.HEAVY, n) or t("^(?:لم|لا|لن|قد|إذا|إن|في|من|على|عن|هو|هي|كان|قال|ليس|بما|لما|عند|بعد|لو|ب.*)$", n) or self.verb(i + 1):
            self.put(i, pre + "لَكِنْ", "lakin")

    def kalla(self, i: int, c: str, pre: str) -> None:
        if c == "كلا" and not self.end(i + 1) and t("^(?:إن|إنه|إنها|إنهم|بل|لا|والله|سوف|لو|لئن|سيعلمون|لما|إذا|ف.*)$", self.B[i + 1]):
            self.put(i, pre + "كَلَّا", "kalla")

    def ala(self, i: int, c: str, pre: str) -> None:
        if c != "ألا" or self.end(i + 1):
            return
        n, start = self.B[i + 1], i == 0 or self.end(i) or t("^[وف]?(?:قال|قالت|فقال|فقالت|قالوا|يقول|الناس)$", self.B[i - 1])
        if t("^(?:إن|إنه|إنها|إنهم|إنما|يا|هل|ليت|وإن|ومن|فمن|من|كل|رب|لا|أيها|ترى|ترون|أدلك|أدلكم|أخبرك|أخبركم|أنبئكم|تتقون|تحبون|رجل|أحد)$", n) or start and self.verb(i + 1):
            self.put(i, pre + "أَلَا", "ala")

    def lima(self, i: int, c: str, pre: str) -> None:
        if c != "لما" or pre or i == 0 or self.end(i) or self.end(i + 1):
            return
        n = self.B[i + 1]
        if t("^(?:تقدم|قدمناه|قدمنا|ذكرناه|ذكرنا|ذكره|روي|روى|روينا|رويناه|مر|سبق|بيناه|بينا|فيه|فيها|في|يأتي|سيأتي|يتضمنه|بينهما|بينهم)$", n) or n.startswith("ي") and len(n) > 3 and not t(self.NOUN_Y, n):
            self.put(i, "لِمَا", "lima")

    def umm(self, i: int, c: str, pre: str) -> None:
        if c != "أم" or self.end(i + 1) or i == 0:
            return
        if t("^(?:على|إلى|عن|من|يا|في|عائشة|قالت|فقالت|جاءت|كانت|وكانت|سألت|حدثتني)$", self.B[i - 1]) \
                or t("^(?:المؤمنين|ولد|الولد|سلمة|سليم|حبيبة|هانئ|الدرداء|القرى|الكتاب|كلثوم|عطية|أيمن|حكيم)$", self.B[i + 1]):
            self.put(i, pre + "أُمّ", "umm")

    def run(self) -> bool:
        for i, w in enumerate(self.B):
            if re.search("[\u064b-\u0652]", self.ws[i]):
                continue
            m = re.search("^([وف]?)(.+)$", w)
            pre, c = (m[1] + "َ" if m[1] else "", m[2]) if m else ("", "")
            if c == "لمن":
                self.liman(i, pre)
            elif t("^(?:من|[بل]?أن|إن|لكن|كلا|ألا|لما|أم)$", c):
                for f in (self.man, self.an, self.in_, self.lakin, self.kalla, self.ala, self.lima, self.umm):
                    f(i, c, pre)
        return self.hit

    @classmethod
    def pre(cls, text: str, out: str, oracle: Oracle, skip: Sequence[str] = ()) -> str:
        ws, os = split_ws(text or ""), split_ws(out or "")
        if len(ws) != len(os):
            return out
        h = cls(ws, [nfc(x) for x in os], oracle, skip)
        return " ".join(h.os) if h.run() else out
