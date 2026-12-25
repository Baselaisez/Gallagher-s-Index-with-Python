"""``Dabt376``: what the sentence read has settled and the ending did not follow — each bāb with its own switch.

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
HARAKA = {"raf": "\u064f", "nasb": "\u064e", "jarr": "\u0650"}
ENC = {"ه": "هُ", "ها": "هَا", "هم": "هُمْ", "هما": "هُمَا", "هن": "هُنَّ", "ك": "كَ", "كم": "كُمْ", "كما": "كُمَا", "كن": "كُنَّ", "نا": "نَا"}
IQD = "^(?:[وف]?[بلك]?(?:ال|ل(?=ل))?)(?:عشر|ثلاث|اربع|خمس|ست|سبع|ثمان|تسع|اجمع|اكتع)(?:ون|ين)$"
VERBAL = "^(?:mazi|raf|jazm|nasbVerb|amr)$"


def one(rx: str, to: Any, s: str) -> str:
    return re.sub(rx, to, s, count=1)


class Dabt:
    def __init__(self, words: List[Dict[str, Any]], rows: List[Dict[str, Any]], oracle: Oracle, skip: Sequence[str] = (), typed: Optional[List[str]] = None, ends: bool = False):
        self.ends = ends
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

    def zarf_jumla(self, i: int) -> None:
        """«بَيْنَمَا الرَّجُلُ يَمْشِي»: annexed to a clause, whose mubtadaʾ is in rafʿ; «أَيُّمَا امْرَأَةٍ» (al-Mufaṣṣal 253)."""
        m = re.search("^([وف]?)(بينما|بينا|أيما|ايما)$", self.B[i])
        if not m or self.end(i + 1):
            return
        n, no, pre, nx = self.B[i + 1], self.o(i + 1), m[1] + "\u064e" if m[1] else "", self.W[i + 1]
        if m[2].startswith("ب"):
            if m[2] == "بينا" and not t("^(?:هو|هي|هم|هما|هن|أنا|انا|نحن|أنت|انت|أنتم|انتم)$", n):
                return
            self.put(i, pre + ("بَيْنَا" if m[2] == "بينا" else "بَيْنَمَا"), "nasb", "zarf", "zarf-jumla")
            if bare(nx) and n.startswith("ال") and t("[\u064e\u0650]$", no) and not t("ا[تي]?.?$", n):
                self.put(i + 1, no[:-1] + "\u064f", "raf", "mubtada", "zarf-jumla")
            return
        if i > 0 and not self.end(i) or not bare(nx) or not t("[\u064b-\u064d]ا?$", no) or self.end(i + 2):
            return
        self.put(i, pre + "أَيُّمَا", "raf", "mubtada", "ayyuma")
        self.put(i + 1, one("[\u064b-\u064d]ا?$", "\u064d", no), "jarr", "mudafIlayh", "ayyuma")

    def sitta(self, i: int) -> None:
        """«بِأَبِيهَا», «فَاهَا»: the five nouns with a pronoun are written one way for each letter (al-Ājurrūmiyya 28)."""
        by, x = self.row(i).get("by376"), self.W[i]
        if by == "ubayy":
            v = HARAKA.get(str(x.get("k")))
            if v:
                head = re.sub("[وف]", lambda z: z[0] + "\u064e", re.sub("أبي$", "", self.B[i]), count=1)
                head = re.sub("[بلك]$", lambda z: z[0] + ("\u064e" if z[0] == "ك" else "\u0650"), head)
                self.put(i, head + "أُبَي" + v + "\u0651", x.get("k"), x.get("rule"), "sitta")
            return
        m = re.search("^([وف]?)([لبك]?)(أب|أخ|ف)([ويا])(ه|ها|هم|هما|هن|ك|كم|كما|كن|نا)$", self.B[i]) if by == "sitta" else None
        if not m:
            return
        k, e = {"و": "raf", "ا": "nasb", "ي": "jarr"}[m[4]], ENC[m[5]]
        if m[4] == "ي":
            e = re.sub("^هُ", "هِ", e)
        out = ((m[1] + "\u064e" if m[1] else "") + (m[2] + ("\u0650" if m[2] == "ب" or m[2] == "ل" and m[4] == "ي" else "\u064e") if m[2] else "")
               + {"أب": "أَب", "أخ": "أَخ", "ف": "ف"}[m[3]] + {"و": "\u064fو", "ا": "\u064eا", "ي": "\u0650ي"}[m[4]] + e)
        if nfc(out) != self.o(i):
            self.put(i, out, k, x.get("rule") if x.get("k") == k and x.get("rule") else {"raf": "fail", "nasb": "maful", "jarr": "jarr"}[k], "sitta")

    def la_jins(self, i: int) -> None:
        """«لَا مَالِكَ لَهُ»: built on the fatḥa, no tanwīn (al-Mufaṣṣal 230)."""
        b = self.B[i]
        if (i < 1 or not t("^[وف]?لا$", self.B[i - 1]) or self.end(i) or self.end(i + 1)
                or not t("^(?:له|لها|لهم|لهما|لي|لنا|لك|لكم|فيه|فيها|فيهم|عنده|عندها|عندهم|معه|معهم)$", self.B[i + 1])
                or not t("^[ء-ي]{3,}$", b) or t("^ال|^[يتن]|[وا]$", b) or self.W[i].get("k") == "mabni" or not (self.row(i).get("kind") or "").startswith("noun")):
            return
        n = self.q.ask("lexLemma", b)
        lem = one("[\u064b-\u0650\u0652]$", "", re.split(r"[()\s]", nfc(n["lemma"]))[0]) if n and not re.search("verb|part|pron", n["pos"]) else ""
        if re.sub("[\u064b-\u0652]", "", lem) == b:
            self.put(i, one("(\u0651?)$", lambda z: "\u064e" + z[1], lem), "nasb", "laJins", "la-jins")

    def idh(self, i: int) -> None:
        """«نَحْنُ جُلُوسٌ إِذْ جَاءَ»: only a word of time is annexed to «إِذْ» and its clause; any other noun keeps its tanwīn."""
        if self.b(i + 1) not in ("إذ", "إذا") or self.end(i + 1):
            return
        o, b, x, r = self.o(i), self.B[i], self.W[i], self.row(i)
        if (not (r.get("kind") or "").startswith("noun") or r.get("enc") or t("^(?:[وفبلك]?ال|لل)", b) or not t("[ء-ي][\u064f\u0650]$", o) or x.get("k") not in ("raf", "jarr")
                or t("^[وف]?(?:يوم|حين|وقت|ساع|ليل|عام|زم|غدا|عشي|بعد|قبل|كل|أي|حيث)", b)
                or t("^[وف]?(?:أ[ء-ي]{3}|م[ء-ي]ا[ء-ي]{2,3}|[ء-ي]{2}ا[ئء][ء-ي]|[ء-ي]+اء|[ء-ي]+ان)$", b) or r.get("alam")):
            return
        self.put(i, o[:-1] + ("\u064c" if x["k"] == "raf" else "\u064d"), x["k"], x.get("rule"), "idh")

    # ── v491-ENG: the letters settle the ending
    def seat(self, i: int) -> str:
        """The office of a word whose letters say rafʿ where the reading said another case."""
        if t("^[وف][ء-ي]{3}", self.B[i]) and i > 0 and not self.end(i) and not t("^[وف]", str(self.row(i).get("root") or "")):
            return "atf"
        if i == 0 or self.end(i):
            return "mubtada"
        j = i - 1
        while j >= 0 and not self.end(j + 1):
            verb = (self.row(j).get("kind") or "").startswith("verb")
            if self.W[j].get("k") == "raf" and not verb:
                return "khabar"
            if verb:
                return "fail"
            j -= 1
        return "mubtada"

    def letters(self, i: int) -> str:
        x = self.W[i]
        return x["rule"] if x.get("k") == "raf" and x.get("rule") else self.seat(i)

    def nun(self, i: int) -> None:
        """«الزَّيْدَانِ», «الزَّيْدُونَ», «بِسِتِّينَ»: the nūn has one vowel whatever the case is (Awḍaḥ 248, 259); «عُثْمَان», «زَيْتُون» are singulars, and the rhyme's sukūn is the poet's."""
        b, r, o = self.B[i], self.row(i), self.o(i)
        m, e = re.search("(ان|ون|ين)$", b), re.search("([\u064b-\u0651]*)([اوي]\u0652?)ن([\u064b-\u0652]*)$", o)
        if not m or not e or not (r.get("kind") or "").startswith("noun") or r.get("enc") or "\u0652" in e[3]:
            return
        f = re.sub("[أإآ]", "ا", b)
        jam, who = t(IQD, f), t("^[وف]?اللذ(?:ان|ين)$", f)
        if not jam and not who and (not t("^[وفبلك]*ال", b) and self.q.ask("nameLex", b) or not self.q.ask("two", b)):
            return
        dual = who or not jam and (m[1] == "ان" or m[1] == "ين" and "\u064e" in e[1])
        pre = ("\u064e" if dual else "\u064f" if m[1] == "ون" else "\u0650") + ("\u0651" if "\u0651" in e[1] else "")
        if self.ends and m[1] != "ين":
            head = o[:len(o) - len(e[3])]
        else:
            stem = (b[0] + "\u064e" if t("^[وف]", b) else "") + "اللَّذ" if who else o[:-len(e[0])]
            head = stem + pre + {"ان": "ا", "ون": "و", "ين": "ي\u0652" if dual else "ي"}[m[1]] + "ن"
        out = head + ("\u0650" if dual else "\u064e")
        if nfc(out).replace("ي\u0652", "ي") == o.replace("ي\u0652", "ي"):
            return
        x = self.W[i]
        k = "raf" if m[1] != "ين" else "nasb" if x.get("k") == "raf" else x.get("k")
        self.put(i, out, k, self.letters(i) if m[1] != "ين" else x.get("rule"), "nun-ithnan" if dual else "nun-jam")

    def fath(self, i: int) -> None:
        """«ضَرَبَ زَيْدٌ عَمْرًا وَبَكْرٌ خَالِدًا»: naṣb with tanwīn is written with an alif (al-Mumtiʿ 2163), so a word typed without one is a muḍāf, or in jarr by what stands before it, or in rafʿ; «بَعْدُ» alone is built on its ḍamma."""
        b, o, x = self.B[i], self.o(i), self.W[i]
        fold = lambda z: re.sub("[أإآ]", "ا", z)  # noqa: E731
        noun = lambda j: (self.row(j).get("kind") or "").startswith("noun")  # noqa: E731
        if not t("\u064b\u0651?ا$", o) or t("[اىيء]$", b) or not noun(i) or fold(re.sub("[^ء-ي]", "", o)) != fold(b) + "ا":
            return

        def put(e: str, k: Any, rule: Any) -> None:
            self.put(i, one("(\u0651?)$", lambda z: e + z[1], cut(o)), k, rule, "fath-alif")

        root, al = str(self.row(i).get("root") or ""), "^[وفبلك]*ال"
        joined = t("^[وف][ء-ي]{3}", b) and not t("^[وف]", root)
        p, po, n = self.B[i - 1] if i > 0 and not self.end(i) else "", self.o(i - 1), "" if self.end(i + 1) else self.B[i + 1]
        if t("^[وف]?(?:قبل|بعد)$", b):
            return put("\u064f", "mabni", "zarf")
        if t("^[وف]?[بلك][ء-ي]{3}", b) and t("^(?:[وف]\u064e)?[بل]\u0650|^(?:[وف]\u064e)?كَ", o) and not t("^[بلك]", root):
            return put("\u064d", "jarr", "jarr")
        if n and noun(i + 1) and not t("^[وف][ء-ي]{3}", n) and not (t("^[بلك][ء-ي]{3}", n) and not t("^[بلك]", str(self.row(i + 1).get("root") or ""))) and not t(al, b) and not self.q.ask("nameLex", b) and (n.startswith("ال") or self.row(i + 1).get("enc") or self.rule(i + 1) == "mudafIlayh"):
            if joined and p and noun(i - 1) and t("[\u064c\u064f]\u0651?$", po):
                return put("\u064f", "raf", "atf")
            if joined and p and noun(i - 1) and t("[\u064d\u0650]\u0651?$", po):
                return put("\u0650", "jarr", "atf")
            return put("\u064e", x.get("k"), x.get("rule"))
        if joined and p and noun(i - 1) and t("[\u064d\u0650]\u0651?$", po):
            return put("\u064d", "jarr", "atf")
        if x.get("rule") == "nat" and not joined and p and noun(i - 1) and t("\u064d\u0651?$", po):
            return put("\u064d", "jarr", "nat")
        if (p and not joined and noun(i - 1) and not self.row(i - 1).get("enc") and not t(al, p) and t("[\u064e\u064f\u0650]\u0651?$", po)
                and not self.q.ask("closed", p) and not self.q.ask("nameLex", p)):
            return put("\u064d", "jarr", "mudafIlayh")
        put("\u064c", "raf", self.letters(i))

    @classmethod
    def apply(cls, words: List[Dict[str, Any]], rows: List[Dict[str, Any]], oracle: Oracle, text: str = "", skip: Sequence[str] = ()) -> None:
        d = cls(words, rows, oracle, skip, [z for z in re.split(r"\s+", text or "") if re.search("[ء-ي]", z)])
        for i, b in enumerate(d.B):
            if not b or not bare(words[i]):
                continue
            if i > 0:
                d.nasb(i)
            for f in (d.tajrid, d.ghayr, d.idafa, d.basmala, d.wallah, d.ibn, d.kunya, d.forms, d.zarf_jumla, d.sitta, d.la_jins, d.idh, d.nun, d.fath):
                f(i)

    @classmethod
    def endings(cls, words: List[Dict[str, Any]], rows: List[Dict[str, Any]], oracle: Oracle, skip: Sequence[str] = ()) -> None:
        """The lab that writes the endings only: the two bābs the letters settle, and nothing more."""
        d = cls(words, rows, oracle, skip, ends=True)
        for i, b in enumerate(d.B):
            if b and bare(words[i]):
                d.nun(i)
                d.fath(i)
