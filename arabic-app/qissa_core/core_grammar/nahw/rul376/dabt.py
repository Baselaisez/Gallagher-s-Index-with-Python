"""``Dabt376``: what the sentence read has settled and the ending did not follow — seven bābs, each with its own switch.

A muḍāriʿ is in rafʿ until a letter of naṣb or jazm enters on it (al-Ājurrūmiyya 51); a muḍāf has no tanwīn (al-Mumtiʿ 2796) and «غَيْر» is always one
(al-Mufaṣṣal 633)."""

from __future__ import annotations

import re
from typing import Any, Dict, List, Optional, Sequence

from ..text import nfc
from .harf import b_of, t
from .isnad import bare, cut, set_, shown_out, stop
from .oracle import Oracle

PRON = "(?:هُ|هَا|هُمْ|هُمَا|نِي|نَا|كَ|كُمْ)$"
VERBAL = "^(?:mazi|raf|jazm|nasbVerb|amr)$"


def one(rx: str, to: Any, s: str) -> str:
    return re.sub(rx, to, s, count=1)


class Dabt:
    def __init__(self, words: List[Dict[str, Any]], rows: List[Dict[str, Any]], oracle: Oracle, skip: Sequence[str] = (), typed: Optional[List[str]] = None):
        self.W, self.R, self.q, self.skip = words, rows, oracle, set(skip)
        self.B = [b_of(x.get("w") or "") for x in words]
        self.joined = -1
        self.typed = typed if typed is not None and len(typed) == len(self.B) else None

    # ── what stands at a place
    def b(self, i: int) -> str:
        return self.B[i] if 0 <= i < len(self.B) else ""

    def o(self, i: int) -> str:
        return shown_out(self.W[i]) if 0 <= i < len(self.W) else ""

    def rule(self, i: int) -> str:
        return str(self.W[i].get("rule") or "") if 0 <= i < len(self.W) else ""

    def row(self, i: int) -> Dict[str, Any]:
        return (self.R[i] if 0 <= i < len(self.R) else None) or {}

    def end(self, i: int) -> bool:
        return i >= len(self.B) or i > 0 and stop(self.W[i - 1])

    def verb(self, i: int) -> bool:
        return t("^(?:raf|jazm|nasbVerb)$", self.rule(i)) and t("^[وفلس]*[أيتن]", self.B[i]) and (self.row(i).get("kind") or "").startswith("verb")

    def verb_past(self, i: int) -> bool:
        r = self.row(i)
        return (not self.end(i) and (r.get("cell") or {}).get("tense") == "mazi" and (r.get("kind") or "").startswith("verb") and t("(?:ه|ها|هم|هما|ك|كم|ني)$", self.B[i])
                and bool(r.get("enc")) and self.W[i].get("k") not in ("raf", "jarr", "nasb"))

    def propn(self, w: str) -> bool:
        return self.q.ask("verdict", w)["propn"]

    def put(self, i: int, out: str, k: Any, rule: Any, why: str) -> None:
        if why not in self.skip and i < len(self.W) and bare(self.W[i]):
            set_(self.W[i], out, k, rule)

    # ── the bābs
    def nasb(self, i: int) -> None:
        """«أَنْ يَفْعَلَ»: after أَنْ / لَنْ / كَيْ (and «أَنْ لَا») a muḍāriʿ shown in rafʿ takes its fatḥa."""
        p, q, b = self.o(i - 1), self.o(i - 2) if i > 1 else "", self.B[i]
        if self.verb(i) and not self.end(i) and t("[ء-ي]وَ" + PRON, self.o(i)) and t("^[وفلس]*[يت]", b):
            return self.put(i, one("[\u064b-\u0652]?وَ(?=" + PRON + ")", "\u064fو", self.o(i)), "nasb", "nasbVerb", "waw")
        if self.verb_past(i) and self.typed and t("^[وف]?أن$", self.typed[i - 1]) and t("أ\u064eن[\u064e\u0651]{2}$", p) and "an-fil" not in self.skip:
            set_(self.W[i - 1], p[:-2] + "\u0652", "keep", "mabni")
        if not (t("^(?:[وف]َ)?(?:[بل]ِ)?أَنِ?ْ?$|^(?:[وف]َ)?لَنْ?$|^(?:ل?ِ)?كَيْ?$|^أَلَّا$", p) or t("^(?:[وف]َ)?لَا$", p) and t("^(?:[وف]َ)?(?:[بل]ِ)?أَنْ$", q)) \
                or self.end(i) or not self.verb(i) or t("و(?:ه|ها|هم|هما|هن|ني|نا|ك|كم)$", b) or i > 1 and t("^[وف]?(?:علم|علموا|ظن|يعلم)", self.B[i - 2]):
            return
        m = re.search("^(.*?[ء-ي]\u0651?)\u064f(\u0651?)((?:ه|ها|هم|هما|هن|ك|كم|نا)?[\u064b-\u0652]*(?:ا|مْ|مَا|نَّ)?)$", self.o(i))
        if not m or not m[3] and t("[\u064e\u0627][هك]$", m[1]) or m[1].endswith("و") or t("^[وفلس]*[أيتن][\u064b-\u0652]*$", m[1]) or m[3] and not t("^(?:هُ|هَا|هُمْ|هُمَا|هُنَّ|كَ|كُمْ|نَا)$", m[3]):
            return
        self.put(i, m[1] + "\u064e" + m[2] + m[3], "nasb", "nasbVerb", "nasb")

    def tajrid(self, i: int) -> None:
        """«يَصِحُّ»: no letter of jazm, no condition — the reading in jazm is another verb's, the one offered in rafʿ is meant."""
        x, b = self.W[i], self.B[i]
        if self.rule(i) != "jazm" or not t("^[وفس]?[يتن]", b) or not t("[\u0652\u0650]$", self.o(i)):
            return
        p = self.B[i - 1] if i > 0 and not self.end(i) else ""
        if t("^[وف]?ل[يت]", b) or t("^[وف]?أ?(?:لم|لما)$", p):
            return
        k = i - 1
        while k >= 0 and k >= i - 10 and not self.end(k + 1):
            if t("^[وف]?(?:إن|لئن|من|ما|مهما|متى|أينما|حيثما|كيفما)$", self.B[k]) or self.rule(k) == "amr":
                return
            k -= 1
        if t("^[وف]?لا$", p) and not t("^[وف]?[يت](?:صح|جب|حل|تم|جوز|كون|لزم|ضر)$", b):
            return
        alt = next((nfc(a) for a in x.get("alts") or [] if t("\u064f\u0651?$", nfc(a))), None)
        if alt is None:
            f = self.q.ask("rafForm", one("^[وف]", "", b))
            alt = nfc(f) if f and not t("^[وف]", b) else None
        if alt:
            self.put(i, alt, "raf", "raf", "tajrid")

    def ghayr(self, i: int) -> None:
        """«بِغَيْرِ عِلْمٍ»: «غَيْر» is a muḍāf, it takes no tanwīn, and what follows it is in jarr."""
        if not t("^[وف]?[بلك]?غير$", self.B[i]) or self.end(i + 1):
            return
        n = self.B[i + 1]
        if t("^(?:و|ف|في|من|على|إلى|عن|لا|لم|إذا|ب|ل)", n) and not t("^(?:ما|من)$", n) and len(n) < 5:
            return
        m = re.search("^(.*ر)([\u064b-\u064d])$", self.o(i))
        if not m:
            return
        self.put(i, m[1] + {"\u064b": "\u064e", "\u064c": "\u064f", "\u064d": "\u0650"}[m[2]], self.W[i].get("k"), self.W[i].get("rule"), "ghayr")
        nk = self.o(i + 1)
        if t("[\u064b\u064c]\u0651?ا?$|[\u064f\u064e]$", nk) and not t("^[وف]?أ?ن|ة$", n) and not t("^(?:mabni|mazi|raf|jazm|nasbVerb)$", self.rule(i + 1)):
            self.put(i + 1, cut(nk) + ("\u064d" if re.search("[\u064b\u064c]", nk[-3:]) else "\u0650"), "jarr", "mudafIlayh", "ghayr")

    def idafa(self, i: int) -> None:
        """«مِنْ طَرِيقِ ابْنِ وَهْبٍ»: an indefinite noun is not described by a definite one, so the definite after it is its muḍāf ilayh — and a muḍāf has no tanwīn."""
        x, o, b = self.W[i], self.o(i), self.B[i]
        m = re.search("^(.*[ء-ي])(\u064d)(\u0651?)$|^(.*[ء-ي]\u0651)(\u064d)$", o)
        if not m or self.end(i + 1) or not t("^(?:jarr|mudafIlayh|atf|raf|nat)$", self.rule(i)) or t("^[وفبلك]*ال", b) or t("^(?:كل|بعض|أحد|شيء|يومئذ|حينئذ)$", b):
            return
        n, no, nr = self.B[i + 1], self.o(i + 1), self.rule(i + 1)
        if not bare(self.W[i + 1]) or (self.propn(o) or self.q.ask("nameLex", b)) and not t("^(?:عبيد|عبد)$", one("^[وفبلك]", "", b)) or i > 0 and not self.end(i) and t("^[وف]?(?:بن|ابن|ابنة|أب[ويا]|بني|بنو|قوم|عن|آل|معشر|أم)$", self.B[i - 1]):
            return
        al = t("^ال[ء-ي]{2}", n) and not t("^(?:الذي|التي|الذين|اللذين|الآن|اليوم|الحديث|الآية|التقى|الت.*وا)$", n) and not t("^(?:mazi|raf|jazm|nasbVerb|amr|mabni|fail|mubtada)$", nr)
        name = t("^(?:ابن|أبي|عبد|عبيد|بني|أم)$", n) or len(n) > 2 and not self.q.ask("closed", n) and not t("^[وفبل]", n) and self.propn(no) and not t(VERBAL, nr)
        if not (al or name or t("^[وفبل]*(?:طريق|جهة|رواية|حديث|باب|وجه)$", b) and nr == "mudafIlayh" or n == "كذا" or t("^[وفب]*دون$", b) and not t("^(?:أن|ما|ذلك)$", n)):
            return
        self.put(i, m[1] + "\u0650" + m[3] if m[1] is not None else m[4] + "\u0650", x.get("k"), x.get("rule"), "idafa")
        if t("[\u064e\u064f]$", no) and (al and not n.endswith("ات") or t("^(?:ابن|عبد|عبيد)$", n)):
            self.put(i + 1, no[:-1] + "\u0650", "jarr", "mudafIlayh", "idafa")

    def basmala(self, i: int) -> None:
        if not t("^[وف]?بسم$", self.B[i]) or self.b(i + 1) != "الله":
            return
        self.put(i + 1, "اللَّهِ", "jarr", "mudafIlayh", "basmala")
        if self.b(i + 2) == "الرحمن":
            self.put(i + 2, "الرَّحْمَنِ", "jarr", "nat", "basmala")
            if self.b(i + 3) == "الرحيم":
                self.put(i + 3, "الرَّحِيمِ", "jarr", "nat", "basmala")

    def wallah(self, i: int) -> None:
        """«وَاللَّهُ يَعْلَمُ»: a khabar follows, so it is no oath."""
        if not t("^[وف]الله$", self.B[i]) or self.end(i + 1) or not self.o(i).endswith("\u0650"):
            return
        n = self.B[i + 1]
        if t("^(?:أعلم|بما|خير|ذو|غني|المستعان|الموفق|سبحانه|تعالى|على|عنده|هو|أكبر|أحق|ولي|مع)$", n) or t("^ي[ء-ي]{2}", n) or n == "لا" and t("^ي[ء-ي]{2}", self.b(i + 2)) or self.o(i + 1).endswith("\u064c"):
            self.put(i, self.o(i)[:-1] + "\u064f", "raf", "mubtada", "wallah")

    def ibn(self, i: int) -> None:
        """«هُوَ ابْنُ زَيْدٍ»: the khabar; «كَانَ ابْنُ عُمَرَ يَقُولُ»: kāna's noun, its khabar the verb."""
        if self.B[i] != "ابن" or i == 0 or self.end(i) or self.end(i + 1) or not t("ن[\u064e\u0650]$", self.o(i)):
            return
        p, u = self.B[i - 1], self.o(i)[:-1] + "\u064f"
        if t("^[وف]?(?:هو|وهو)$", p):
            return self.put(i, u, "raf", "khabar", "ibn")
        if t("^[وف]?(?:كان|قال|قاله|رواه|ذكره|ذكر|زاد|روى)$", p):
            kana = p.endswith("كان")
            if kana:
                v, k = False, i + 2
                while k <= i + 6 and not self.end(k):
                    v = v or t("^(?:ي[ء-ي]{2}|إذا|لا|قد)", self.B[k])
                    k += 1
                if not v:
                    return
            self.put(i, u, "raf", "kanaIsm" if kana else "fail", "ibn")

    def kunya(self, i: int) -> None:
        """«قَالَ أَبُو يُوسُفَ وَمُحَمَّدٌ»: a name joined to a kunya follows its first word, not the word beside it."""
        m, j = re.search("^([وف]?)([ء-ي]{3,})$", self.B[i]), i - 1
        if not m or j < 1 or self.end(i) or m[2].startswith("ال"):
            return
        if not m[1]:
            if self.B[j] != "ثم" or self.end(j):
                return
            j -= 1
        o = self.o(i)
        e = re.search("([\u064d\u064e\u0650])(\u0651?)$", o)
        if not e or j < 1:
            return
        if t("^ال[ء-ي]{2}", self.B[j]) and j > 1 and not self.end(j):
            j -= 1
        raf = not self.end(j) and (t("^[وف]?(?:أبو|أخو)$", self.B[j - 1]) or t("^[وف]?ابن$", self.B[j - 1]) and self.o(j - 1).endswith("\u064f"))
        if not raf and self.joined != j:
            return
        if not self.q.ask("nameLex", m[2]) and self.propn(o[2:] if m[1] else o) is not True:
            return
        self.joined = i
        self.put(i, o[:-len(e[0])] + ("\u064c" if e[1] == "\u064d" else "\u064f") + e[2], "raf", "atf", "kunya")

    def forms(self, i: int) -> None:
        b, p = self.B[i], self.B[i - 1] if i > 0 and not self.end(i) else ""
        if b == "فرق" and t("^[وف]?لا$", p):
            return self.put(i, "فَرْقَ", "nasb", "laJins", "farq")
        if t("^[وف]?رو[ىي]$", b) and self.typed and "روى" in self.typed[i] and "رَوِي" in self.o(i):
            return self.put(i, (b[0] + "َ" if len(b) > 3 else "") + "رَوَى", "mabni", "mazi", "rawa")
        if b == "أم" and self.o(i) == "أُمّ" and p:
            f = p.endswith("ت")
            self.put(i, "أُمُّ" if f else "أُمَّ", "raf" if f else "nasb", "fail" if f else "maful", "umm")

    @classmethod
    def apply(cls, words: List[Dict[str, Any]], rows: List[Dict[str, Any]], oracle: Oracle, text: str = "", skip: Sequence[str] = ()) -> None:
        d = cls(words, rows, oracle, skip, [z for z in re.split(r"\s+", text or "") if re.search("[ء-ي]", z)])
        for i, b in enumerate(d.B):
            if not b or not bare(words[i]):
                continue
            if i > 0:
                d.nasb(i)
            for f in (d.tajrid, d.ghayr, d.idafa, d.basmala, d.wallah, d.ibn, d.kunya, d.forms):
                f(i)
