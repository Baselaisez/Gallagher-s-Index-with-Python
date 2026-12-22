"""The naḥw rules of v374-QWD on the finished iʿrāb line — the twin of reader.html's ``Nahw374``.

One class a rule: its line in the book (``cite``, ``src``), its condition (:meth:`Qaida.at`), its exceptions, its switch (``on``).  A rule reads the
plain facts of the words (:class:`Word`, what the page computed of them) and names the office of the word at ``i`` as ``{"k": office, "o": the
words it speaks of}``, or says nothing.  A rule speaks only where the letters or a written ending decide; where the book lets two readings
stand (``failLateOff``, ``mafulFirstOff``, ``failOrMub``) the office names both.  The wording is the page's alone.

``tests/test_nahw374.py`` holds the page's record (``fixtures/nahw374_page.json``, written by ``tools/nahw_page374.js``).
"""

from __future__ import annotations

import re
from dataclasses import dataclass, fields
from typing import Any, Dict, List, Optional, Sequence

Reading = Optional[Dict[str, Any]]

KAYL = re.compile("^(ال)?(منوان|منوين|رطلان|رطلين|قفيزان|قفيزين|قفزان|كران|كرين|شبران|شبرين|صاعان|صاعين)$")
UQUD = re.compile("^[وف]?(عشر|ثلاث|اربع|خمس|ست|سبع|ثمان|تسع)(ون|ين)$")
BAD = re.compile("^(صدور|قلوب|وجوه|ايدي|رؤوس|بطون|ظهور|اعناق|عيون|السنه)(هم|كم|نا)$")
ADAD = re.compile("^(اثنين|اثنتين|ثلاثه|ثلاثا|اربعه|اربعا|خمسه|خمسا)$")
GHAIB = re.compile("^(ه|ها|هم)$")


@dataclass(frozen=True)
class Word:
    """What the page says of a written word.  ``b``: its letters, the seats of the hamza flattened; ``v``: the case its ending shows; ``L``: its line, bare."""

    w: str
    b: str = ""
    noun: bool = False
    verb: bool = False
    jarr: bool = False
    fused: bool = False      # a jarr letter is written with it
    enc: str = ""            # the pronoun annexed to it
    al: bool = False
    pron: bool = False       # a jarr letter with its pronoun
    stop: bool = False       # a stop is written after it
    v: Optional[str] = None  # raf | nasb | jarr
    act: str = ""            # act | pass: the participle it is (a verb: act)
    hamza: bool = False      # the question's hamza before a participle
    propn: bool = False
    tr: bool = False
    dit: bool = False
    vroot: bool = False
    lem: str = ""
    root: str = ""
    dual: bool = False
    L: str = ""

    @classmethod
    def of(cls, d: Dict[str, Any]) -> "Word":
        return cls(**{f.name: d[f.name] for f in fields(cls) if f.name in d})

    # ── what the rules ask of one word
    @property
    def marked(self) -> bool:
        return bool(re.search("[ً-ِْ]", self.w)) and not re.search("[ء-هئ]$", self.w)

    @property
    def definite(self) -> bool:
        return self.al or bool(self.enc) or self.propn

    @property
    def joined(self) -> bool:
        return bool(re.match("[وف]", self.b)) and not re.match("[وف]", self.lem)

    @property
    def raf(self) -> bool:
        seat = not self.v and (not self.marked or self.enc == "ي" or bool(re.search("^الل[ءا-ي]*ه?$", self.b)) and "مرفوع" in self.L)
        return self.noun and (self.v == "raf" or seat) and not self.jarr

    @property
    def nasb(self) -> bool:
        return self.noun and (self.v == "nasb" or not self.v and not self.marked) and not self.jarr


class Sentence:
    """The words of a sentence; a place outside it holds nothing."""

    def __init__(self, words: Sequence[Word]):
        self.w = list(words)

    def __len__(self) -> int:
        return len(self.w)

    def __getitem__(self, i: int) -> Optional[Word]:
        return self.w[i] if 0 <= i < len(self.w) else None

    def end(self, i: int) -> bool:
        return i >= len(self.w) - 1 or self.w[i].stop

    def start(self, i: int) -> bool:
        return i == 0 or self.w[i - 1].stop


class Qaida:
    """A rule: its line, its condition, its switch."""

    id = ""
    cite = ""
    src = ""

    def __init__(self) -> None:
        self.on = True

    def read(self, s: Sentence, i: int) -> Reading:
        return self.at(s, i) if self.on and s[i] else None

    def at(self, s: Sentence, i: int) -> Reading:
        raise NotImplementedError

    @staticmethod
    def say(k: str, *o: int) -> Reading:
        return {"k": k, "o": list(o)}


class TamyizMiqdar(Qaida):
    id = "tamyiz-miqdar"
    cite = "الواقع بعد المقادير وهي الممسوحات نحو له شبر أرضا والمكيلات نحو له قفيز برا والموزونات نحو له منوان عسلا وتمرا"
    src = "ibn_aqil:6673"

    def at(self, s, i):
        r, p = s[i], s[i - 1]
        if not p or p.stop or not r.noun or r.fused or r.al or r.enc or r.joined or re.match("^[وف]?ما$|.*هذا$", r.b) or not r.b.endswith("ا") and r.v != "nasb" or not (KAYL.match(p.b) or UQUD.match(p.b)):
            return None
        return None if r.v and r.v != "nasb" or "تمييز" in r.L else self.say("tamyiz", i - 1)


class Sir(Qaida):
    id = "sir"
    cite = "فالسمن مبتدأ أول ومنوان مبتدأ ثان وبدرهم خبره والمبتدأ الثاني وخبره خبر المبتدأ الأول"
    src = "shudhur:992"

    @staticmethod
    def head(s, m):
        a, b, c = s[m - 1], s[m], s[m + 1]
        return bool(a and b and c and s.start(m - 1) and not a.stop and not b.stop and a.raf and a.al and not a.act and b.noun and b.v != "nasb"
                    and KAYL.match(b.b) and b.b.endswith("ان") and c.fused and c.b.startswith("ب") and s.end(m + 1))

    def at(self, s, i):
        if self.head(s, i + 1):
            return self.say("mub1", i + 1, i + 2)
        if self.head(s, i):
            return self.say("mub2", i + 1, i - 1)
        return self.say("khabar2J", i - 1) if self.head(s, i - 1) else None


class BaZaida(Qaida):
    id = "ba-zaida"
    cite = "فبحسبك مبتدأ وهو مجرد عن العوامل اللفظية غير الزائدة ولم يتجرد عن الزائدة فإن الباء الداخلة عليه زائدة"
    src = "ibn_aqil:1901"

    @staticmethod
    def head(s, i):
        a, b = s[i], s[i + 1]
        return bool(a and a.noun and s.start(i) and re.match("^بحسب(ك|كم|كما|كن|ه|هم|ها|ي|نا)$", a.b) and b and not a.stop and b.noun and b.raf and not b.fused)

    def at(self, s, i):
        return self.say("mubZaid", i + 1) if self.head(s, i) else self.say("khabar", i - 1) if self.head(s, i - 1) else None


class HalSadda(Qaida):
    id = "hal-sadda"
    cite = "أن يكون المبتدأ مصدرا وبعده حال سدت مسد الخبر وهي لا تصلح أن تكون خبرا فيحذف الخبر وجوبا لسد الحال مسده"
    src = "ibn_aqil:2416"

    @staticmethod
    def head(s, i):
        a, b, c = s[i], s[i + 1], s[i + 2]
        return bool(a and b and c and a.noun and not a.fused and not a.act and not a.al and re.match("^(ي|ك|ه|ها|نا|كم|هم)$", a.enc) and a.vroot and s.start(i)
                    and not a.stop and not b.stop and a.v != "nasb" and not a.jarr
                    and b.noun and b.definite and b.nasb and (b.v == "nasb" or b.al or b.b.endswith("ا"))
                    and c.noun and c.act and not c.al and not c.enc and c.b.endswith("ا") and (c.v == "nasb" or not c.marked) and s.end(i + 2))

    def at(self, s, i):
        if self.head(s, i):
            return self.say("mubHal", i + 2)
        if self.head(s, i - 1):
            return self.say("mafulMasdar", i - 1)
        return self.say("halSadda", i - 2) if self.head(s, i - 2) else None


class JumlaAyn(Qaida):
    id = "jumla-ayn"
    cite = "نطقي الله حسبي فنطقي مبتدأ أول والاسم الكريم مبتدأ ثان وحسبي خبر عن المبتدأ الثاني والمبتدأ الثاني وخبره خبر عن المبتدأ الأول"
    src = "ibn_aqil:1930"

    @staticmethod
    def head(s, i):
        a, b, c = s[i], s[i + 1], s[i + 2]
        return bool(a and re.match("^[وف]?(نطقي|قولي)$", a.b) and a.noun and s.start(i) and not a.stop and c and b.raf and b.definite and not b.stop
                    and c.noun and not c.fused and (c.enc == "ي" or c.raf) and s.end(i + 2))

    def at(self, s, i):
        if self.head(s, i):
            return self.say("mub1ayn", i + 1, i + 2)
        if self.head(s, i - 1):
            return self.say("mub2", i + 1, i - 1)
        return self.say("khabar2", i - 1) if self.head(s, i - 2) else None


class HalMuqaddam(Qaida):
    id = "hal-muqaddam"
    cite = "الوصف الفضلة المنتصب للدلالة على هيئة نحو: فردا أذهب ف فردا حال"
    src = "ibn_aqil:6235"

    def head(self, s, i):
        r, v = s[i], s[i + 1]
        if not r or not v or not v.verb or r.stop or not s.start(i) or not r.noun or r.al or r.enc or r.fused or not r.b.endswith("ا") or r.v and r.v != "nasb":
            return None
        if (r.act or r.b in ("فردا", "وحيدا", "جميعا")) and not (v.tr and not v.enc and r.act == "") or r.b == "فردا":
            return self.say("halFront", i + 1)
        return None

    def at(self, s, i):
        a = self.head(s, i)
        return a or (self.say("notKhabar", i - 1) if s[i].verb and self.head(s, i - 1) and "والجملة في محل رفع" in s[i].L else None)


class HalMudafIlayh(Qaida):
    id = "hal-mudaf-ilayh"
    cite = "وكذلك يجوز مجيء الحال من المضاف إليه إذا كان المضاف جزءا من المضاف إليه أو مثل جزئه"
    src = "ibn_aqil:6476"

    def at(self, s, i):
        r = s[i]
        if not r.noun or r.al or r.enc or r.fused or not r.b.endswith("ا") or r.v and r.v != "nasb" or not s.end(i):
            return None
        if r.b == "حنيفا" and s[i - 1] and s[i - 2] and re.match("^[وف]?(مله|دين)$", s[i - 2].b):
            return self.say("halMudaf", i - 1)
        if r.b not in ("اخوانا", "جميعا", "متقابلين") and not r.act:
            return None
        for j in range(i - 1, max(-1, i - 5), -1):
            if s[j].stop:
                break
            if BAD.match(s[j].b):
                return self.say("halMudaf", j) if any("مفعول به" in s[q].L for q in range(j)) else None
        return None


class KamMumayyiz(Qaida):
    id = "kam-mumayyiz"
    cite = "فتعيينه لأحد المنصوبات إنما هو بحسب المميز فالاستفهامية نحو كم رجلا ضربت في المفعول به و كم ضربة ضربت في المفعول المطلق كم يوما سرت في المفعول فيه"
    src = "fawaid:4212"
    TIME = re.compile("^(يوما|ليله|ساعه|شهرا|سنه|عاما|حولا)$")

    def head(self, s, i):
        a, b, v = s[i], s[i + 1], s[i + 2]
        if (not a or not b or not v or not re.match("^[وف]?كم$", a.b) or a.stop or b.stop or not b.noun or b.al or b.enc or not re.search("[اه]$", b.b)
                or b.v and b.v != "nasb" or not v.verb or v.enc or not re.search("التاء ضمير|و«?نا»? ضمير|الواو ضمير", v.L)):
            return None
        if b.b == "مره":
            return "kamMutlaq"
        return "kamZarf" if self.TIME.match(b.b) else "kamMutlaq" if b.root and b.root == v.root else None

    def at(self, s, i):
        h = self.head(s, i)
        if h:
            return self.say(h, i + 2)
        if self.head(s, i - 1):
            return None if "تمييز" in s[i].L else self.say("tamyiz", i - 1)
        return self.say("notKhabar", i - 2) if self.head(s, i - 2) and "والجملة في محل رفع خبر" in s[i].L else None


class KamMaful(Qaida):
    id = "kam-maful"
    cite = "تَقول كم عبدا ملكت فكم مفعول مقدم وعبدا تَمْيِيز وَاجِب النصب والإفراد"
    src = "shudhur:1466"

    @staticmethod
    def head(s, i):
        a, b, v = s[i], s[i + 1], s[i + 2]
        return bool(a and b and v and re.match("^[وف]?كم$", a.b) and not a.stop and not b.stop and b.noun and not b.al and not b.enc and b.b.endswith("ا")
                    and (not b.v or b.v == "nasb") and v.verb and v.tr and not v.enc and re.search("التاء ضمير|و«?نا»? ضمير|الواو ضمير", v.L) and s.end(i + 2))

    def at(self, s, i):
        if self.head(s, i):
            return self.say("kamMaful", i + 2)
        if self.head(s, i - 1) and "تمييز" not in s[i].L:
            return self.say("tamyiz", i - 1)
        return self.say("notKhabar", i - 2) if self.head(s, i - 2) and "والجملة في محل رفع خبر" in s[i].L else None


class FailMuakhkhar(Qaida):
    id = "fail-muakhkhar"
    cite = "تقديم المفعول المشتمل على ضمير يرجع إلى الفاعل المتأخر"
    src = "ibn_aqil:4873"

    @staticmethod
    def head(s, i):
        v, o, r = s[i - 2], s[i - 1], s[i]
        if (not v or not o or not r or not v.verb or not v.act or v.enc or v.stop or o.stop or not v.tr or not o.noun or o.enc != "ه" or o.fused or o.jarr
                or not r.noun or r.fused or r.enc or not (r.propn or r.al) or r.act or r.b.endswith("ه")):
            return None
        if r.v == "raf" and o.v == "nasb":
            return "raf"
        return "bare" if not r.marked and not o.marked and r.propn and s.start(i - 2) and s.end(i) else None

    @staticmethod
    def late(s, i):
        """«ضرب زيدا غلامه»: the object in naṣb first, then the doer in rafʿ with the object's pronoun."""
        v, o, r = s[i - 2], s[i - 1], s[i]
        return bool(v and o and r and v.verb and v.act and not v.enc and not v.stop and not o.stop and o.noun and o.v == "nasb" and not o.enc
                    and r.noun and r.v == "raf" and re.search("(ه|ها|هم)$", r.b) and "فاعل مؤخر" in r.L)

    def at(self, s, i):
        h = self.head(s, i)
        if h:
            return self.say("failLate" if h == "raf" else "failLateOff", i - 2, i - 1)
        if self.head(s, i + 1) == "bare":
            return self.say("mafulFirstOff", i + 1)
        if self.head(s, i + 2) == "raf" or self.late(s, i + 2):
            return self.say("verbFail", i + 2)
        return self.say("maful", i - 1) if self.late(s, i + 1) and "مفعول" not in s[i].L else None


class WasfKhabar(Qaida):
    id = "wasf-khabar"
    cite = "بل زيد مُبْتَدأ مُؤخر وقائم خبر مقدم وابواه فَاعل بِهِ"
    src = "shudhur:987"

    @staticmethod
    def head(s, i):
        a, b, c = s[i], s[i + 1], s[i + 2]
        return bool(a and b and c and s.start(i) and not a.stop and not b.stop and a.noun and a.act == "act" and a.hamza and not a.al and not a.enc
                    and (not a.marked or a.v == "raf") and b.noun and re.match("^(ه|ها|هم|هما)$", b.enc) and not b.fused and b.v not in ("nasb", "jarr")
                    and c.noun and c.definite and not c.enc and c.raf and not c.fused and s.end(i + 2))

    def at(self, s, i):
        if self.head(s, i):
            return self.say("khabarFront", i + 2)
        if self.head(s, i - 1):
            return self.say("failWasf", i - 1)
        return self.say("mubLate", i - 2) if self.head(s, i - 2) else None


class WasfBare(Qaida):
    id = "wasf-bare"
    cite = "بين أن يكون النفي بالحرف كما مثل أو بالفعل كقولك ليس قائم الزيدان"
    src = "ibn_aqil:1787"

    def one(self, s, i):
        """«أقائم زيد»: one of each — both readings."""
        r, p = s[i], s[i - 1]
        return bool(r and p and p.noun and p.hamza and not p.stop and s.start(i - 1) and not p.al and not p.enc and not p.v and not p.marked
                    and not re.search("(ان|ون|ين|ات|ه)$", p.b) and r.noun and not r.v and not r.marked and r.propn and not r.enc and not r.fused
                    and not r.b.endswith("ا") and s.end(i) and "مضاف اليه" in r.L)

    def tail(self, s, i):
        r, p, q = s[i], s[i - 1], s[i - 2]
        if (not r or not r.noun or not r.al or r.enc or r.marked or not re.search("(ان|ون)$", r.b) or not r.dual or not p or p.stop or not p.act or p.al or p.enc
                or p.marked or re.search("(ان|ون|ين|ات|ه)$", p.b)):
            return None
        if not (p.hamza or q and not q.stop and re.match("^[وف]?(ليس|غير|كيف|متي|اين|ما|هل)$", q.b)):
            return None
        return self.say("naibSadda" if p.act == "pass" else "failSadda", i - 1)

    def at(self, s, i):
        a = self.tail(s, i)
        if a:
            return a
        if "وهو مضاف" in s[i].L and s[i].act and (self.tail(s, i + 1) or self.one(s, i + 1)):
            return self.say("notMudaf")
        return self.say("failOrMub", i - 1) if self.one(s, i) else None


class Ishtighal(Qaida):
    id = "ishtighal"
    cite = "زيدا ضربت غُلَامه"
    src = "shudhur:2569"

    @staticmethod
    def head(s, i):
        r, v, x = s[i], s[i + 1], s[i + 2]
        if (not r or not v or not s.start(i) or r.stop or not r.noun or r.enc or r.fused or r.act or not r.propn or not r.b.endswith("ا")
                or r.v and r.v != "nasb" or not v.verb or not v.tr):
            return None
        if GHAIB.match(v.enc) or not v.enc and x and not v.stop and x.noun and GHAIB.match(x.enc) and s.end(i + 2):
            return "ishtighal"
        return "front" if not v.enc and s.end(i + 1) else None

    def at(self, s, i):
        h = self.head(s, i)
        if h:
            return self.say("mafulPlain" if h == "front" else "ishtighal", i + 1) if "مبتدا" in s[i].L or "مفعول" not in s[i].L else None
        return self.say("notKhabar", i - 1) if self.head(s, i - 1) and "والجملة في محل رفع خبر" in s[i].L else None


class AyyMaful(Qaida):
    id = "ayy-maful"
    cite = "وَأي من قَوْله {فَأَي آيَات الله تنكرون} مفعول بِهِ لتنكرون"
    src = "shudhur:648"

    def head(self, s, i):
        r = s[i]
        if not r or not r.noun or not re.match("^[وف]?اي$", r.b) or r.stop or r.v and r.v != "nasb":
            return None
        for j in range(i + 1, min(len(s), i + 4)):
            v = s[j]
            if v.verb:
                if j == i + 1 or v.enc or not s.end(j):
                    return None
                if v.root and v.root == s[i + 1].root:
                    return self.say("mutlaqFront", j)
                return self.say("mafulFront", j) if v.tr and re.search("(ون|ين|ان)$", v.b) else None
            if not v.noun or v.stop:
                return None
        return None

    def at(self, s, i):
        a = self.head(s, i)
        if a:
            return a
        return self.say("mudafIlayh", i - 1) if s[i - 1] and s[i].noun and "مضاف اليه" not in s[i].L and not s[i].v and self.head(s, i - 1) else None


class AlMudaf(Qaida):
    id = "al-mudaf"
    cite = "لا يجوز دخول الألف واللام على المضاف الذي إضافته محضة فلا تقول هذا الغلام رجل"
    src = "ibn_aqil:6994"

    def at(self, s, i):
        r, p = s[i], s[i - 1]
        if not p or p.stop or not r.noun or r.fused or r.joined or not p.noun or not p.al or p.act or p.enc or not re.match("^(ك|ه|ها|ي|نا|كم|هم)$", r.enc) or not p.fused:
            return None
        if r.v == "raf" or r.v and r.v != "jarr" and r.marked:
            return None
        if not ((r.v == "jarr" or s.end(i)) and re.match("(صاحب|اخي|ابي|جار|سيد|ابن|عم|خال)", r.b)):
            return None
        return self.say("tabi", i - 1) if re.search("مضاف اليه مجرور|مضاف اليه،|^اسم، مجرور", r.L) or not r.marked else None


class ZarfDamir(Qaida):
    id = "zarf-damir"
    cite = "أن يكون المبتدأ نكرة ليس لها مسوغ إلا تقدم الخبر والخبر ظرف أو جار ومجرور نحو عندك رجل وفي الدار امرأة"
    src = "ibn_aqil:2291"

    def at(self, s, i):
        r, p = s[i], s[i - 1]
        ok = (p and not p.stop and s.start(i - 1) and p.noun and re.match("^[وف]?(عند|لدي|مع|امام|خلف|فوق|تحت|وراء|حول|بين)(ك|ه|ها|هم|هما|هن|كم|كما|كن|ي|نا)$", p.b)
              and r.noun and not r.al and not r.enc and not r.fused and not r.marked and not r.b.endswith("ا") and "مضاف اليه" in r.L)
        return self.say("mubLate", i - 1) if ok else None


class BadalIshtimal(Qaida):
    id = "badal-ishtimal"
    cite = "بدل الاشتمال: وهو الدال على معنى في متبوعه نحو أعجبني زيد علمه واعرفه حقه"
    src = "ibn_aqil:8078"

    def at(self, s, i):
        r, p = s[i], s[i - 1]
        if not p or p.stop or not r.noun or r.fused or r.act or not GHAIB.match(r.enc) or not s.end(i) or re.search("بدل|نعت|خبر|فاعل|مبتدا|مفعول", r.L):
            return None
        if p.verb and p.enc and r.v == "nasb" and not p.dit and s.start(i - 1) and p.enc == r.enc:
            return self.say("badalPron", i - 1)
        if not p.noun or p.enc or not p.definite or not r.v or r.v != p.v or not re.search("فاعل|مفعول به", p.L):
            return None
        v = s[i - 2]
        return self.say("badal", i - 1) if v and v.verb and not v.stop and not v.dit and r.v in ("raf", "nasb") else None


class AdadMaful(Qaida):
    id = "adad-maful"
    cite = "{إِذْ أرسلنَا إِلَيْهِم اثْنَيْنِ} {قَالُوا رَبنَا أمتنَا اثْنَتَيْنِ} ف {اثْنَيْنِ} مفعول بِهِ واثنتين مفعول مُطلق"
    src = "shudhur:227"

    def at(self, s, i):
        r = s[i]
        if not r.noun or not ADAD.match(r.b) or r.fused or r.enc or not s.end(i) or re.search("مفعول|تمييز|حال|مجرور", r.L):
            return None
        p = s[i - 1]
        at = i - 2 if p and p.pron else i - 1
        v = s[at]
        return self.say("maful", at) if v and v.verb and not v.enc and v.tr and "ضمير متصل مبني في محل رفع" in v.L else None


class ManIstifham(Qaida):
    id = "man-istifham"
    cite = "وإذا كان المبتدأ مشتملا على ما له صدر الكلام مثل: (من أبوك؟)"
    src = "kafiya:173"

    @staticmethod
    def head(s, i):
        a, b = s[i], s[i + 1]
        return bool(a and b and re.match("^[وف]?من$", a.b) and a.noun and s.start(i) and re.match("^(ابو|اخو|حمو)(ك|ه|ها|كم|هم|نا)$", b.b) and s.end(i + 1))

    def at(self, s, i):
        return self.say("manMub", i + 1) if self.head(s, i) else self.say("khabar", i - 1) if self.head(s, i - 1) else None


class Tawkid(Qaida):
    id = "tawkid"
    cite = "فيؤكد بكل وجميع ما كان ذا أجزاء يصح وقوع بعضها موقعه نحو جاء الركب كله أو جميعه"
    src = "ibn_aqil:7862"

    def at(self, s, i):
        r, p = s[i], s[i - 1]
        if not p or p.stop or not r.noun or r.fused or not r.v or re.search("توكيد|بدل|مبتدا|خبر|مفعول|فاعل", r.L):
            return None
        if re.match("^(كل|جميع|كلا|كلتا)(ه|ها|هم|هما|هن|نا|كم)$", r.b):
            return self.say("tawkid", i - 1) if p.noun and p.v == r.v or "اشاره" in p.L else None
        return self.say("tawkid", i - 1) if re.match("^اجمع(ون|ين)$", r.b) and p.noun else None


class MafulThani(Qaida):
    id = "maful-thani"
    cite = "وأما أفعال التحويل وهي المرادة بقوله والتي كصيرا إلى آخره فتتعدى أيضا إلى مفعولين أصلهما المبتدأ والخبر"
    src = "ibn_aqil:4207"

    def at(self, s, i):
        r, p = s[i], s[i - 1]
        if (not p or p.stop or not r.noun or r.v != "nasb" or r.al or r.enc or r.fused or not r.L.startswith("اسم، منصوب")
                or re.search("مفعول|حال|تمييز|نعت|بدل|خبر|مطلق", r.L)):
            return None
        q = s[i - 2]
        at = i - 1 if p.verb and p.enc else i - 2 if p.noun and not p.fused and q and q.verb and not q.stop and not q.enc else -1
        v = s[at]
        if not v or v.lem not in ("جعل", "صير", "قلب", "اتخذ", "ترك", "رد"):
            return None
        if at == i - 2 and not (p.v == "nasb" if v.act else p.v == "raf"):
            return None
        return self.say("maful2", at) if v.act or at == i - 2 else None


class MafulSarih(Qaida):
    id = "maful-sarih"
    cite = "شأن الفعل المتعدي أن ينصب مفعوله إن لم ينب عن فاعله نحو تدبرت الكتب"
    src = "ibn_aqil:5306"
    #: words of time and place, and those that take the office of what they are annexed to: no plain object
    NOT = re.compile("^(كل|جميع|نفس|عين|غير|وحد|يوم|ليل|ليله|عام|سنه|شهر|ساعه|حين|وقت|زمان|صباح|مساء|غداه|عشيه|امام|خلف|فوق|تحت|عند|بين|حول|قبل|بعد|وراء|نحو|مثل)(ه|ها|هم|ك|نا)?$")

    def at(self, s, i):
        r = s[i]
        if (not r.noun or r.v != "nasb" or r.fused or r.jarr or r.act or not (r.al or r.enc) or not r.L.startswith("اسم، منصوب")
                or re.search("مفعول|حال|تمييز|نعت|بدل|خبر|مطلق|ظرف|معطوف|توكيد|مستثني|منادي|اسم ان", r.L)):
            return None
        if self.NOT.match(re.sub("^ال", "", r.b)) or r.joined:
            return None
        for j in range(i - 1, max(-1, i - 6), -1):
            x = s[j]
            if x.stop:
                return None
            if x.verb:
                return self.say("maful", j) if x.act and x.tr and not x.enc and "ناقص" not in x.L else None
            if not (x.v == "raf" and "فاعل" in x.L or x.v == "jarr" or x.fused) if x.noun else not x.pron and "حرف جر" not in x.L:
                return None
        return None


class NunIdafa(Qaida):
    id = "nun-idafa"
    cite = "إذا أريد إضافة اسم إلى آخر حذف ما في المضاف من نون تلي الإعراب وهي نون التثنية أو نون الجمع"
    src = "ibn_aqil:6977"

    @staticmethod
    def kept(r):
        return bool(r and r.noun and not r.enc and re.search("[اوي]ن$", r.b)
                    and (re.search("لانه مثني|جمع المذكر السالم|جمع مذكر سالم", r.L) or KAYL.match(r.b) or UQUD.match(r.b)))

    def at(self, s, i):
        r = s[i]
        if self.kept(r) and "وهو مضاف" in r.L:
            return self.say("notMudaf")
        return self.say("majrur") if self.kept(s[i - 1]) and r.noun and "مضاف اليه" in r.L and r.fused else None


class Nahw374:
    """The rules in the page's order: the first that speaks of a word is its answer."""

    RULES = (TamyizMiqdar, Sir, BaZaida, HalSadda, JumlaAyn, HalMuqaddam, HalMudafIlayh, KamMumayyiz, KamMaful, FailMuakhkhar, WasfKhabar, WasfBare, Ishtighal, AyyMaful, AlMudaf,
             ZarfDamir, BadalIshtimal, AdadMaful, ManIstifham, Tawkid, MafulThani, MafulSarih, NunIdafa)

    def __init__(self) -> None:
        self.rules: List[Qaida] = [c() for c in self.RULES]

    def __getitem__(self, rid: str) -> Qaida:
        return next(q for q in self.rules if q.id == rid)

    def decide(self, s: Sentence, i: int) -> Reading:
        for q in self.rules:
            a = q.read(s, i)
            if a:
                return {"rule": q.id, **a}
        return None

    def read(self, words: Sequence[Word]) -> List[Any]:
        s = Sentence(words)
        return [[i, a] for i in range(len(s)) for a in [self.decide(s, i)] if a]
