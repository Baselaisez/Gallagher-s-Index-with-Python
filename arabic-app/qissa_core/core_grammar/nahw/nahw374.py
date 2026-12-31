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
ZAMAN = re.compile("^(دهرا|حينا|زمنا|زمانا|شهرا|يوما|ليلا|نهارا|عاما|اسبوعا|صباحا|مساء|غدا|شهرين|يومين|عامين|اليوم|الليله)$")
JUZ = re.compile("^(ثلث|نصف|ربع|خمس|سدس|بعض|اكثر|راس|يد|رجل|وجه|بطن|ظهر)(ه|ها|هم)$")
NEG = re.compile("^[وف]?(ما|لم|لن|لا|هل|ليس)$")
#: words whose alif is their own, or the sign of the six names
ALIF = re.compile("^[وف]?(هذا|هنا|انا|كذا|ذا|كلا|هما|متا|اذا|لما|مهما|ابا|اخا|حما|فا|ما|انما|كلما|حيثما|اينما|جدا|ايضا)$")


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
    guess: bool = False      # the sentence's endings are the vowelling engine's own, not written ones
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
    adj: bool = False        # the lexicon calls it a quality, or it is a participle
    fayl: bool = False       # of the measure faʿīl
    nis: bool = False        # a nisba
    elat: bool = False       # an elative
    nt: bool = False         # read as a verb, and a noun of the lexicon less its alif
    msd: bool = False        # a maṣdar by its form or by the lexicon, or a word the lexicon does not hold (asked of an indefinite word in naṣb only, by ``burhan495``)
    full: bool = False       # a full stop is written after it, no comma (asked by ``itar495``)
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
        return bool(re.match("[وف]", self.b)) and not re.match("في(?:ه|ها|هم|هما|هن|ك|كم|كما|نا)?$", self.b) and not re.match("[وف]", self.lem) and not self.own_waw

    @property
    def own_waw(self) -> bool:
        """«واسعة»: the wāw is the root's first letter and joins nothing."""
        q = str(self.root or "").split()
        return len(q) == 3 and q[0] in ("و", "ف") and self.b[:3] == q[0] + "ا" + q[1]

    @property
    def raf(self) -> bool:
        seat = not self.v and (not self.marked or self.enc == "ي" or bool(re.search("^الل[ءا-ي]*ه?$", self.b)) and "مرفوع" in self.L)
        return self.noun and (self.v == "raf" or seat) and not self.jarr

    @property
    def tan(self) -> bool:
        """The alif the tanwīn of naṣb leaves in the writing («رأيت زيدا»): the word is in naṣb, so it is no doer and no muḍāf ilayh."""
        b = self.b
        if not self.noun or self.al or self.fused or not re.search("..ا$", b) or b.endswith("وا") or not re.search("[ًء-ي]ا$|اً$", re.sub("[.:!؟؛،]+$", "", self.w)) or b.endswith("نا") and not self.lem.endswith("ن"):
            return False
        if self.v not in (None, "nasb") or ALIF.match(b) or re.match("اسم (اشار|موصول|استفهام|شرط)|ضمير", self.L):
            return False
        return self.lem == b[:-1] or not self.enc and not re.search("[اي]$", self.lem) and (not self.propn or bool(re.match("^(زيد|عمر|بكر|خالد)ا$", b)))

    @property
    def raf_pron(self) -> bool:
        """The verb has its doer in a pronoun written with it."""
        return bool(re.search("(التاء|و«?نا»?|الواو|والنون|والالف) ضمير", self.L))

    @property
    def quality(self) -> bool:
        return bool(self.act) or self.adj or self.fayl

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
    #: (v377-QWD) a word without which the rule can say nothing ("" = tried in every sentence)
    word = ""

    def __init__(self) -> None:
        self.on = True

    def may(self, s: Sentence) -> bool:
        return not self.word or any(re.search(self.word, x.b) for x in s.w)

    def read(self, s: Sentence, i: int) -> Reading:
        return self.at(s, i) if self.on and s[i] else None

    def at(self, s: Sentence, i: int) -> Reading:
        raise NotImplementedError

    @staticmethod
    def say(k: str, *o: int) -> Reading:
        return {"k": k, "o": list(o)}


class TamyizMiqdar(Qaida):
    id = "tamyiz-miqdar"
    word = KAYL.pattern + "|" + UQUD.pattern
    cite = "الواقع بعد المقادير وهي الممسوحات نحو له شبر أرضا والمكيلات نحو له قفيز برا والموزونات نحو له منوان عسلا وتمرا"
    src = "ibn_aqil:6673"

    def at(self, s, i):
        r, p = s[i], s[i - 1]
        if not p or p.stop or not r.noun or r.fused or r.al or r.enc or r.joined or re.match("^[وف]?ما$|.*هذا$", r.b) or not r.b.endswith("ا") and r.v != "nasb" or not (KAYL.match(p.b) or UQUD.match(p.b)):
            return None
        return None if r.v and r.v != "nasb" or "تمييز" in r.L else self.say("tamyiz", i - 1)


class Sir(Qaida):
    id = "sir"
    word = KAYL.pattern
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


class JumlaRabit(Qaida):
    """«الْكِتَابُ غِلَافُهُ جَمِيلٌ»: the second mubtadaʾ; before a jarr phrase the other reading (the pronoun of someone named before) is offered beside it."""

    id = "jumla-rabit"
    cite = "والرابط إما ضمير يرجع إلى المبتدأ نحو زيد قام أبوه"
    src = "ibn_aqil:1921"

    @staticmethod
    def head(s, m):
        a, b, c, d = s[m - 1], s[m], s[m + 1], s[m + 2]
        if not a or not b or not c or not s.start(m - 1) or a.stop or b.stop or not a.raf or not (a.al or a.propn) or a.enc or a.act or a.fused:
            return None
        if not b.raf or b.fused or b.joined or b.enc not in ("ه", "ها", "هم", "هما"):
            return None
        if b.enc == "ه" and a.b.endswith("ه") or b.enc == "ها" and a.propn and not re.search("[هاي]$", a.b) or re.match("نفس|عين|كل|جميع|كلا|كلتا|وحد|مثل|غير|نحو|شبه|سوي", b.b):
            return None
        if re.search("بدل|نعت|توكيد", b.L) or "، مبتدا" in b.L and "وخبره شبه الجملة" not in a.L or not re.search("خبر|فاعل", b.L):  # two mubtadaʾs are not given one khabar
            return None
        if c.noun:
            return "khabar" if c.raf and not c.al and not c.enc and not c.propn and not c.fused and s.end(m + 1) else None
        letter = not c.verb and re.match("^(في|من|علي|الي|عن)$", c.b) and not c.stop and d and d.noun and s.end(m + 2)
        return "jarr" if c.pron and s.end(m + 1) or letter else None

    def at(self, s, i):
        h = self.head(s, i + 1)
        if h:
            return self.say("mub1RabitOff" if h == "jarr" else "mub1Rabit", *([i + 1, i + 2, i + 3] if h == "jarr" and not s[i + 2].pron else [i + 1, i + 2]))
        h = self.head(s, i)
        if h == "jarr":
            return self.say("mub2Off", *([i - 1, i + 1] if s[i + 1].pron else [i - 1, i + 1, i + 2]))
        if h:
            return self.say("mub2", i + 1, i - 1)
        return self.say("khabar2", i - 1) if self.head(s, i - 1) == "khabar" else None


class BaZaida(Qaida):
    id = "ba-zaida"
    word = "^بحسب"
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
    word = "^[وف]?(نطقي|قولي)$"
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
        if not r or not v or not v.verb or r.stop or not s.start(i) or not r.noun or r.al or r.enc or r.fused or not r.b.endswith("ا") or r.v and r.v != "nasb" or "ناقص" in (v.L or ""):  # before kāna it is the khabar put first
            return None
        if (r.act or r.b in ("فردا", "وحيدا", "جميعا")) and not (v.tr and not v.enc and r.act == "") or r.b == "فردا":
            return self.say("halFront", i + 1)
        return None

    def at(self, s, i):
        a = self.head(s, i)
        return a or (self.say("notKhabar", i - 1) if s[i].verb and self.head(s, i - 1) and "والجملة في محل رفع" in s[i].L else None)


class HalMudafIlayh(Qaida):
    id = "hal-mudaf-ilayh"
    word = "^حنيفا$|" + BAD.pattern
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
    word = "^[وف]?كم$"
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
    word = "^[وف]?كم$"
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


class FailBaadDamir(Qaida):
    """«ضَرَبَكَ زَيْدٌ»: the object is written with the verb, so the name after it is the doer."""

    id = "fail-baad-damir"
    cite = "بأن يكون المفعول ضميرا متصلا بالفعل"
    src = "fawaid:1956"

    @staticmethod
    def head(s, m):
        v, r = s[m - 1], s[m]
        if not (v and r and v.verb and v.enc == "ني" and not v.stop and not v.raf_pron and "مستتر جوازا" in v.L and r.noun and not r.fused and not r.joined and not r.tan):
            return False
        return r.v == "raf" or not r.v and (r.propn or bool(not r.stop and s[m + 1] and re.match("^بن(ت)?$", s[m + 1].b)) or bool(re.match("^(عبد|ابو|اخو|ابن|رجل|رسول|ربي|ربه|ربك|ربنا)$", r.b)))

    def at(self, s, i):
        if self.head(s, i):
            return None if "فاعل" in s[i].L else self.say("fail", i - 1)
        return self.say("verbFail", i + 1) if self.head(s, i + 1) else None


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
        if (not r or not v or not s.start(i) or r.stop or not r.noun or r.enc or r.fused or r.v and r.v != "nasb" or not v.verb or v.stop):
            return None
        by = x and not x.noun and not v.enc and re.match("^(ب|ل|في|علي|الي|من|عن)(ه|ها|هم)$", x.b)

        def his(e):  # the pronoun is of the noun's own gender
            return not r.propn or not r.b.endswith("ا") or e == ("ها" if re.match("^(هند|دعد)ا$", r.b) else "ه")

        if by and his(by[2]) and (r.propn and r.b.endswith("ا") and s.end(i + 2) or r.v == "nasb" and r.al and r.b.endswith("ين") and x.b.endswith("هم")):
            return "ishtighal"
        if r.act or not r.propn or not r.b.endswith("ا") or not v.tr:
            return None
        if GHAIB.match(v.enc) and his(v.enc) or not v.enc and x and not v.stop and x.noun and GHAIB.match(x.enc) and his(x.enc) and s.end(i + 2):
            return "ishtighal"
        return "front" if not v.enc and s.end(i + 1) else None

    def at(self, s, i):
        h = self.head(s, i)
        if h:
            return self.say("mafulPlain" if h == "front" else "ishtighal", i + 1) if "مبتدا" in s[i].L or "مفعول" not in s[i].L else None
        return self.say("notKhabar", i - 1) if self.head(s, i - 1) and "والجملة في محل رفع خبر" in s[i].L else None


class AyyMaful(Qaida):
    id = "ayy-maful"
    word = "^[وف]?اي$"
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
    word = "^[وف]?(عند|لدي|مع|امام|خلف|فوق|تحت|وراء|حول|بين)(ك|ه|ها|هم|هما|هن|كم|كما|كن|ي|نا)$"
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
        if not p or p.stop or not r.noun or r.fused or r.act or not GHAIB.match(r.enc) or not s.end(i) or r.joined or r.b.startswith("وحد") or re.search("بدل|نعت|خبر|فاعل|مبتدا|مفعول|توكيد|معطوف|، حال", r.L):
            return None
        if p.verb and p.enc and r.v == "nasb" and not p.dit and s.start(i - 1) and p.enc == r.enc:
            return self.say("badalPron", i - 1)
        if not p.noun or p.enc or not p.definite or not r.v or r.v != p.v or not re.search("فاعل|مفعول به", p.L):
            return None
        v = s[i - 2]
        return self.say("badal", i - 1) if v and v.verb and not v.stop and not v.dit and r.v in ("raf", "nasb") else None


class AdadMaful(Qaida):
    id = "adad-maful"
    word = ADAD.pattern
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
    word = "^[وف]?من$"
    cite = "وإذا كان المبتدأ مشتملا على ما له صدر الكلام مثل: (من أبوك؟)"
    src = "kafiya:173"

    @staticmethod
    def head(s, i):
        a, b = s[i], s[i + 1]
        return bool(a and b and re.match("^[وف]?من$", a.b) and a.noun and s.start(i) and re.match("^(ابو|اخو|حمو)(ك|ه|ها|كم|هم|نا)$", b.b) and s.end(i + 1))

    def at(self, s, i):
        return self.say("manMub", i + 1) if self.head(s, i) else self.say("khabar", i - 1) if self.head(s, i - 1) else None


class ManLi(Qaida):
    """«مَنْ لِي مُنْجِدًا»: mubtadaʾ, khabar and ḥāl."""

    id = "man-li"
    word = "^[وف]?من$"
    cite = "من لي منجدا فمن مبتدأ ولي خبر ومنجدا حال"
    src = "ibn_aqil:2270"

    @staticmethod
    def head(s, i):
        a, b, c = s[i], s[i + 1], s[i + 2]
        return bool(a and b and c and re.match("^[وف]?من$", a.b) and a.noun and s.start(i) and not a.stop and not b.noun and re.match("^ل(ي|ك|كم|نا)$", b.b) and not b.stop
                    and c.tan and (c.act or c.adj) and s.end(i + 2))

    def at(self, s, i):
        return self.say("manMub", i + 1) if self.head(s, i) else self.say("hal", i - 2) if self.head(s, i - 2) else None


class Tawkid(Qaida):
    id = "tawkid"
    word = "^(كل|جميع|كلا|كلتا)(ه|ها|هم|هما|هن|نا|كم)$|^اجمع(ون|ين)$"
    cite = "فيؤكد بكل وجميع ما كان ذا أجزاء يصح وقوع بعضها موقعه نحو جاء الركب كله أو جميعه"
    src = "ibn_aqil:7862"

    def at(self, s, i):
        r, p = s[i], s[i - 1]
        if not p or p.stop or not r.noun or r.fused or not r.v or re.search("توكيد|بدل|مبتدا|خبر|مفعول|فاعل", r.L):
            return None
        if re.match("^(كل|جميع|كلا|كلتا)(ه|ها|هم|هما|هن|نا|كم)$", r.b):
            return self.say("tawkid", i - 1) if p.noun and p.v == r.v and p.definite or re.search("اشار[هة]", p.L) else None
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
        if (not r.noun or r.guess or r.v != "nasb" or r.fused or r.jarr or r.act or not (r.al or r.enc) or not r.L.startswith("اسم، منصوب")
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


class AlifNasb(Qaida):
    id = "alif-nasb"
    cite = "إذا وقف على الاسم المنون فإن كان التنوين واقعا بعد فتحه أبدل ألفا ويشمل ذلك ما فتحته للإعراب نحو رأيت زيدا"
    src = "ibn_aqil:9595"

    @staticmethod
    def head(s, i):
        v, r, x = s[i - 1], s[i], s[i + 1]
        if (not v or not r or v.stop or not v.verb or v.act != "act" or not v.tr or v.enc or v.raf_pron or not r.tan or r.act or ZAMAN.match(r.b) or "فاعل" not in r.L):
            return None
        if s.end(i) or not x.noun and not x.verb and not AlifNasb.free(s, i + 1):
            return "hid"
        if not x.noun or x.fused or x.v and x.v != "raf" or not s.end(i + 1):
            return None
        if GHAIB.match(x.enc) and not x.joined:
            return "juz" if JUZ.match(x.b) and not x.v else "late"
        return "two" if (x.al or x.propn) and not x.enc and not x.act else None

    @staticmethod
    def free(s, k):
        """A name that could be the doer further on, before the next verb or stop («ضرب زيدا في الدار عمرو»)."""
        while s[k] and not s[k].verb:
            if s[k].noun and (s[k].propn or s[k].al) and not s[k].fused and not s[k].jarr:
                return True
            if s[k].stop:
                return False
            k += 1
        return False

    def at(self, s, i):
        if self.head(s, i):
            return self.say("maful", i - 1)
        h = self.head(s, i + 1)
        if h:
            return self.say("verbFail", i + 2) if h in ("late", "two") else self.say("verbHid")
        g = self.head(s, i - 1)
        if g == "two" or g == "late" and s[i].v:
            return self.say("failLate", i - 2, i - 1)
        return self.say("failOrBadal", i - 2, i - 1) if g == "late" else None


class HalMajrur(Qaida):
    """«مَرَّ بِزَيْدٍ جَالِسًا»: the ḥāl after an intransitive verb's jarr phrase."""

    id = "hal-majrur"
    cite = "اعلم أن صاحب الحال قد يكون مجرورا بحرف جر غير زائد، كقولك: مررت بهند جالسة"
    src = "ibn_aqil:6437"

    @staticmethod
    def head(s, i):
        r, p = s[i], s[i - 1]
        if not r or not p or p.stop or not r.noun or not r.tan or not (r.act or r.adj) or "فاعل" not in r.L or not p.noun or "مجرور بحرف الجر" not in p.L:
            return -1
        j = i - 2 if s[i - 2] and s[i - 2].verb else i - 3
        v, y = s[j], s[j + 1]
        return j if v and v.verb and v.act == "act" and not v.tr and not v.stop and not v.enc and not (y and y.stop) else -1

    def at(self, s, i):
        if self.head(s, i) >= 0:
            return self.say("hal")
        return self.say("verbHid") if i in (self.head(s, i + 2), self.head(s, i + 3)) else None


class ZarfZaman(Qaida):
    id = "zarf-zaman"
    word = ZAMAN.pattern
    cite = "لاشتراكهما في الزمانية نحوه (صمت دهرا) و (أفطرت اليوم)"
    src = "fawaid:2653"
    #: verbs that take a time as their object («خاف يوما») or make a sentence of it
    NOT = re.compile("^(خاف|خشي|اتقي|رجا|ذكر|انذر|قضي|انتظر|جعل|كان|صار|وعد|نسي|احب|يوم|راي|اري|شهد|ادرك|عاش|امضي|وصف)$")

    def at(self, s, i):
        r, p, q, x = s[i], s[i - 1], s[i - 2], s[i + 1]
        if (not p or p.stop or not r.noun or r.fused or r.jarr or not ZAMAN.match(r.b) or r.v and r.v != "nasb" or not re.search("فاعل|مفعول به|مضاف اليه", r.L)
                or re.search("ظرف|مفعول فيه", r.L) or p.noun and not p.definite and not r.tan):  # «صيام شهرين»: a bare noun before it is its muḍāf
            return None
        j = i - 1 if p.verb else i - 2 if (p.pron or p.noun and "فاعل" in p.L) and q and q.verb and not q.stop else -1
        if j < 0 or self.NOT.match(s[j].lem) or x and not r.stop and x.verb:
            return None
        return None if r.al and (s[j].enc or x and not r.stop and x.noun and x.al) else self.say("zarf", j)


class MustathnaMuqaddam(Qaida):
    id = "mustathna-muqaddam"
    word = "^الا$"
    cite = "فإن كان موجبا وجب نصب المستثنى نحو قام إلا زيدا القوم وإن كان غير موجب فالمختار نصبه فتقول ما قام إلا زيدا القوم"
    src = "ibn_aqil:5987"

    @staticmethod
    def head(s, i):
        v, e, r, x = s[i - 2], s[i - 1], s[i], s[i + 1]
        return bool(v and e and r and x and v.verb and not v.raf_pron and not v.stop and e.b == "الا" and not e.noun and not e.stop and not r.stop and (r.tan or r.noun and r.v == "nasb")
                    and x.noun and x.al and not x.fused and x.v in (None, "raf") and s.end(i + 1))

    def at(self, s, i):
        if self.head(s, i):
            return self.say("mustathna", i + 1)
        return self.say("fail", i - 3) if self.head(s, i - 1) else self.say("verbFail", i + 3) if self.head(s, i + 2) else None


class BadalIlla(Qaida):
    id = "badal-illa"
    word = "^الا$"
    cite = "(ما جاءني من أحد إلا زيد) فزيد بدل مرفوع محمول على موضع (أحد) لا مجرور محمول على لفظه"
    src = "fawaid:3026"

    @staticmethod
    def head(s, i):
        r, e, a, v = s[i], s[i - 1], s[i - 2], s[i - 3]
        if (not r or not e or not a or not r.noun or r.fused or r.v == "nasb" or r.tan or e.b != "الا" or e.noun or e.stop or not re.match("^[بل]?احد$", a.b) or a.stop or not s.end(i)):
            return None
        neg = False
        for j in range(i - 3, -1, -1):
            if s[j].stop:
                break
            neg = neg or bool(NEG.match(s[j].b))
        if not neg:
            return None
        if a.b != "احد":
            return "b"
        if v and v.b == "من" and s[i - 4] and s[i - 4].verb:
            return "min"
        return "fail" if v and v.verb and not v.raf_pron else None

    def at(self, s, i):
        if self.head(s, i):
            return self.say("badalIlla", i - 2)
        h = self.head(s, i + 2)
        if h in ("fail", "min"):
            return self.say("fail", i - 1) if h == "fail" else self.say("failMin", i - 2)
        h = self.head(s, i + 3)
        if h == "min":
            return self.say("minZaida")
        return self.say("verbFail", i + 1) if h == "fail" else self.say("verbFail", i + 2) if self.head(s, i + 4) == "min" else None


class HalNakira(Qaida):
    id = "hal-nakira"
    cite = "منها: أن يتقدم الحال على النكرة نحو فيها قائما رجل"
    src = "ibn_aqil:6345"

    @staticmethod
    def head(s, i):
        """Where the jarr phrase that is the khabar begins; -1: this is no such sentence."""
        r, x, p, q = s[i], s[i + 1], s[i - 1], s[i - 2]
        if (not r or not x or not p or p.stop or r.stop or not r.tan or not r.act or not x.noun or x.al or x.enc or x.fused or x.joined or x.b.endswith("ا")
                or x.v and x.v != "raf" or not s.end(i + 1)):
            return -1
        if (p.pron or p.fused) and s.start(i - 1):
            return i - 1
        return i - 2 if p.noun and not p.fused and q and "حرف جر" in q.L and s.start(i - 2) else -1

    def at(self, s, i):
        if self.head(s, i) >= 0:
            return self.say("halNakira", i + 1)
        h = self.head(s, i - 1)
        return None if h < 0 else self.say("mubLateJ", h) if h == i - 2 else self.say("mubLateJ", h, h + 1)


class MaHijaziyya(Qaida):
    id = "ma-hijaziyya"
    word = "^[وف]?ما$"
    cite = "فيرفعون بها الاسم وينصبون بها الخبر نحو ما زيد قائما قال الله تعالى: {مَا هَذَا بَشَراً}"
    src = "ibn_aqil:2919"
    BUILT = re.compile("اشار[هة]|ضمير منفصل")

    def head(self, s, i):
        m, a, b = s[i], s[i + 1], s[i + 2]
        if not (m and a and b and re.match("^[وف]?ما$", m.b) and s.start(i) and not m.stop and not a.stop and a.noun and not a.fused and not a.tan and a.v in (None, "raf") and s.end(i + 2)):
            return False
        built = bool(self.BUILT.search(a.L))
        return (built or a.definite and not a.act) and (b.tan or b.nt and built)

    def at(self, s, i):
        if self.head(s, i):
            return self.say("maHijaz", i + 1, i + 2)
        if self.head(s, i - 1):
            return self.say("ismMaMahall" if self.BUILT.search(s[i].L) else "ismMa", i - 1)
        return self.say("khabarMa", i - 2) if self.head(s, i - 2) else None


class TawkidNafs(Qaida):
    id = "tawkid-nafs"
    word = "^(نفس|عين|انفس|اعين)(ه|ها|هما|هم|هن|ك|كما|كم|ي|نا)$"
    cite = "فتقول جاء الزيدان أنفسهما أو أعينهما والهندان أنفسهما أو أعينهما والزيدون أنفسهم أو أعينهم"
    src = "ibn_aqil:7857"

    def at(self, s, i):
        r, p, v = s[i], s[i - 1], s[i - 2]
        m = re.match("^(نفس|عين|انفس|اعين)(ه|ها|هما|هم|هن|ك|كما|كم|ي|نا)$", r.b)
        if not m or not p or p.stop or not v or v.stop or not v.verb or not r.noun or re.search("توكيد|بدل|مبتدا|خبر", r.L):
            return None
        e = m[2]
        if p.pron:
            return self.say("tawkid", i - 1) if v.raf_pron and p.b.endswith(e) and r.v in (None, "jarr") else None
        if not (p.noun and not p.enc and not p.fused and p.definite and "فاعل" in p.L and not v.tr and not v.enc and r.v in (None, "raf")):
            return None
        return self.say("tawkid", i - 1) if (p.b.endswith("ان") if e == "هما" else p.b.endswith("ون") if e == "هم" else e in ("ه", "ها")) else None


class BadalBaad(Qaida):
    id = "badal-baad"
    word = JUZ.pattern
    cite = "بدل البعض من الكل: نحو أكلت الرغيف ثلثه وقبله اليد"
    src = "ibn_aqil:8077"

    @staticmethod
    def head(s, i):
        r, p, v = s[i], s[i - 1], s[i - 2]
        if (not r or not p or not v or p.stop or v.stop or not v.verb or v.enc or v.act != "act" or not r.noun or r.fused or not JUZ.match(r.b) or r.v and r.v != "nasb"
                or re.search("بدل|توكيد|خبر|مفعول", r.L) or not s.end(i) or not p.noun or p.fused or p.enc):
            return None
        if p.tan and not v.raf_pron:
            return "hid" if v.tr and not ZAMAN.match(p.b) else None
        return "pron" if v.raf_pron and not re.match("^(ال)?(ليل|نهار|يوم|شهر|عام|سنه)", p.b) and (p.al or p.tan) and p.v in (None, "nasb") else None

    def at(self, s, i):
        if self.head(s, i):
            return self.say("badal", i - 1)
        if self.head(s, i + 1):
            return None if "مفعول" in s[i].L else self.say("maful", i - 1)
        return self.say("verbHid") if self.head(s, i + 2) == "hid" else None


class MunadaMudaf(Qaida):
    id = "munada-mudaf"
    word = "^يا$"
    cite = "فالمضاف كقولك يا عبد الله ويا رسول الله"
    src = "shudhur:580"

    @staticmethod
    def head(s, i):
        p, r, x = s[i - 1], s[i], s[i + 1]
        return bool(p and r and x and p.b == "يا" and not p.noun and not r.stop and r.noun and re.match("^(عبد|امه|ابن|بنت|رسول|نبي|اهل|صاحب|رب|خادم)$", r.b) and r.v in (None, "nasb")
                    and "مناد" in r.L and "مضاف" not in r.L and x.noun and x.al and not x.fused and x.v in (None, "jarr"))

    def at(self, s, i):
        if self.head(s, i):
            return self.say("munadaMudaf", i + 1)
        return self.say("mudafIlayh", i - 1) if self.head(s, i - 1) and "مضاف اليه" not in s[i].L else None


class NaatMunada(Qaida):
    id = "naat-munada"
    word = "^يا$"
    cite = "فتقول يا زيد الكريم الأب برفع الكريم ونصبه ويا زيد الظريف برفع الظريف ونصبه"
    src = "ibn_aqil:8176"

    def at(self, s, i):
        r, p, q = s[i], s[i - 1], s[i - 2]
        return self.say("naatMunada", i - 1) if (p and q and q.b == "يا" and not q.noun and not p.stop and p.noun and p.propn and not p.al and not p.enc and r.noun and r.al and not r.enc
                                                 and not r.fused and r.quality and r.v != "jarr" and "نعت" not in r.L) else None


class AfalMudaf(Qaida):
    id = "afal-mudaf"
    cite = "إذا أضيف أفعل إلى غيره فإنه ينصب حينئذ نحو أنت أفضل الناس رجلا"
    src = "ibn_aqil:6705"

    @staticmethod
    def head(s, i):
        a, r, x = s[i - 1], s[i], s[i + 1]
        return bool(a and r and x and s.start(i - 1) and not a.stop and not r.stop and a.noun and not a.fused and (a.definite or re.search("ضمير منفصل|اشار[هة]", a.L))
                    and r.noun and not r.al and not r.enc and not r.fused and re.match("^(ا[^اوي][^اوي][^اوي]|خير|شر)$", r.b) and r.elat and "خبر" in r.L and r.v in (None, "raf")
                    and x.noun and x.al and not x.enc and not x.fused and x.v in (None, "jarr"))

    def at(self, s, i):
        r = s[i]
        if self.head(s, i):
            return None if "مضاف" in r.L else self.say("khabarMudaf", i - 1)
        if self.head(s, i - 1):
            return None if "مضاف اليه" in r.L else self.say("mudafIlayh", i - 1)
        return self.say("tamyizAfal", i - 2) if self.head(s, i - 2) and r.tan and not r.act and s.end(i) and "تمييز" not in r.L else None


class NaatLa(Qaida):
    id = "naat-la"
    word = "^[وف]?لا$"
    cite = "إن كان النعت مفردا والمنعوت مفردا ولم يفصل بينهما جاز في النعت ثلاثة أوجه نحو لا رجل ظريف وظريفا وظريف"
    src = "ibn_aqil:3968"

    @staticmethod
    def head(s, i):
        p, r, q = s[i - 1], s[i], s[i - 2]
        return bool(p and q and r and re.match("^[وف]?لا$", q.b) and not p.stop and p.noun and not p.al and not p.enc and not p.act and not p.tan and re.search("اسم لا النافي[هة] للجنس", p.L)
                    and r.noun and not r.al and not r.enc and not r.fused and not r.joined and r.v != "jarr" and (r.adj or r.fayl) and "مضاف اليه" in r.L)

    def at(self, s, i):
        if self.head(s, i):
            return self.say("naatLa" if s[i].adj or s[i].tan else "naatOrMudaf", i - 1)
        return self.say("notMudaf") if self.head(s, i + 1) and "وهو مضاف" in s[i].L else None


class NaatNisba(Qaida):
    id = "naat-nisba"
    cite = "فيحتاج إلى موصوف يخصص تلك الذات، إما هو أو متعلقه نحو: مررت برجل تميمي"
    src = "radi_shafiya:2476"

    @staticmethod
    def head(s, i):
        p, r = s[i - 1], s[i]
        return bool(p and r and not p.stop and p.noun and not p.al and not p.enc and not p.act and "وهو مضاف" in p.L and r.noun and not r.al and not r.enc and not r.fused and not r.v
                    and r.nis and "مضاف اليه" in r.L and not re.search("ه$|^فقط$", p.b))

    def at(self, s, i):
        return self.say("naatOrMudaf", i - 1) if self.head(s, i) else self.say("notMudaf") if self.head(s, i + 1) else None


class WawMaiyya(Qaida):
    id = "waw-maiyya"
    word = "^كل$"
    cite = "أن يقع بعد المبتدأ واو هي نص في المعية نحو كل رجل وضيعته فكل مبتدأ وقوله وضيعته معطوف على كل والخبر محذوف"
    src = "ibn_aqil:2414"

    @staticmethod
    def head(s, i):
        a, b, c = s[i], s[i + 1], s[i + 2]
        return bool(a and b and c and a.b == "كل" and s.start(i) and not a.stop and not b.stop and b.noun and not b.al and not b.enc and not b.fused and re.match("^و..+(ه|ها)$", c.b)
                    and s.end(i + 2) and a.v in (None, "raf"))

    def at(self, s, i):
        return self.say("mubMaiyya", i + 2) if self.head(s, i) else self.say("atfMaiyya", i - 2) if self.head(s, i - 2) else None


class TamyizNisba(Qaida):
    id = "tamyiz-nisba"
    cite = "والمبين إجمال النسبة: هو المسوق لبيان ما تعلق به العامل من فاعل أو مفعول نحو طاب زيد نفسا"
    src = "ibn_aqil:6674"
    VERBS = re.compile("^(طاب|اشتعل|تفقا|تصبب|حسن|كرم|ضاق|ازداد|امتلا)$")

    def at(self, s, i):
        r, p, v = s[i], s[i - 1], s[i - 2]
        return self.say("tamyizNisba", i - 1) if (p and v and not p.stop and not v.stop and v.verb and not v.enc and self.VERBS.match(v.lem) and p.noun and "فاعل" in p.L and r.tan
                                                  and not r.act and not ZAMAN.match(r.b) and re.search("مفعول به|حال", r.L)) else None


class NaatNasb(Qaida):
    id = "naat-nasb"
    cite = "النعت يجب فيه أن يتبع ما قبله في إعرابه وتعريفه أو تنكيره"
    src = "ibn_aqil:7776"

    TERM = re.compile("^(فاعل|مفعول|مضاف|منصوب|مرفوع|مجرور)ا$")

    def head(self, s, i):
        r, p = s[i], s[i - 1]
        return bool(r and p and not p.stop and p.tan and (r.tan or re.search("[^ا]ه$", r.b) and not r.al and not r.enc and not r.fused and r.v in (None, "nasb"))
                    and not r.joined and not self.TERM.match(r.b) and (r.adj or r.fayl)
                    and ("مضاف اليه" in r.L or r.tan and not p.propn and not p.adj and re.match("^[^—]*(مفعول به|مفعول مطلق|، فاعل|انه فاعل)", r.L))
                    and not (s[i - 2] and not s[i - 2].stop and s[i - 2].verb and s[i - 2].dit and not s[i - 2].enc))  # «ظننت رجلا قائما»: right behind a verb of two objects it may be the second

    def at(self, s, i):
        return self.say("naat", i - 1) if self.head(s, i) else self.say("notMudaf") if self.head(s, i + 1) and "وهو مضاف" in s[i].L else None


class NaatTa(Qaida):
    id = "naat-ta"
    cite = "فيطابق في التذكير والتأنيث والإفراد والتثنية والجمع"
    src = "ibn_aqil:7780"

    @staticmethod
    def head(s, i):
        p, r = s[i - 1], s[i]
        ta = lambda x: x.noun and re.search("[^ا]ه$", x.b) and not x.al and not x.enc and not x.fused
        return bool(p and r and not p.stop and ta(p) and ta(r) and not re.match("مع|ل?كل", p.b) and not re.match("^(ساعه|ليله|سنه|مره|برهه|مده)$", r.b) and not r.v and not r.joined and (r.adj or r.fayl) and "وهو مضاف" in p.L and "مضاف اليه" in r.L)

    def at(self, s, i):
        return self.say("naatOrMudaf", i - 1) if self.head(s, i) else self.say("notMudaf") if self.head(s, i + 1) else None


class NasbLaIdafa(Qaida):
    id = "nasb-la-idafa"
    cite = "إذا أريد إضافة اسم إلى آخر حذف ما في المضاف من نون تلي الإعراب وهي نون التثنية أو نون الجمع وكذا ما ألحق بهما أو تنوين وجر المضاف إليه"
    src = "ibn_aqil:6977"

    def at(self, s, i):
        r, x = s[i], s[i + 1]
        if r.tan and not re.match("^[وف]?(?:ا[بخ]انا|امنا|كما|مما|عما|فيما)$", r.b) and not r.L.startswith("ظرف") and re.search("مضاف اليه|مبتدا|فاعل", r.L.split(" — ")[0]) and not re.search("اسم الفاعل|مفعول|، (حال|تمييز|نعت|ظرف|بدل|توكيد|خبر)", r.L):  # the office, not the «الفاعل» of its explanation
            dual = x and not r.stop and x.noun and (x.al or x.propn) and not x.fused and "مضاف اليه" not in r.L      # «غلاما زيد»: the dual less its nūn
            dual = dual or x and not r.stop and x.noun and not r.v and "مضاف اليه" in x.L and not x.tan or r.b.startswith("ف")
            if not dual and not re.search("مؤخر|مقدم", r.L) and not any(z.verb and f"فاعله «{r.b}»" in z.L for z in s.w):
                return self.say("mansub")
        return self.say("notMudaf") if r.noun and "وهو مضاف" in r.L and not r.stop and x and x.tan and "مضاف اليه" in x.L else None


class ZarfMudaf(Qaida):
    id = "zarf-mudaf"
    word = "^[وف]?(يوم|ليله|شهر|عام|سنه|وقت|ساعه|صباح|مساء)$"
    cite = "نحو سرت يوم الجمعة أو بوصف نحو سرت يوما طويلا أو بعدد نحو سرت يومين"
    src = "ibn_aqil:5804"

    def at(self, s, i):
        r, p = s[i], s[i - 1]
        return self.say("mudafIlayh", i - 1) if (p and not p.stop and p.noun and not p.enc and not p.al and re.match("^[وف]?(يوم|ليله|شهر|عام|سنه|وقت|ساعه|صباح|مساء)$", p.b)
                                                 and re.search("ظرف|مفعول فيه", p.L) and r.noun and r.al and not r.fused and not r.v and not re.search("مضاف اليه|نعت", r.L)
                                                 and re.search("فاعل|مفعول به", r.L)) else None


class AlamMudaf(Qaida):
    """«عَبْدُ اللهِ»: the second word of a name built by annexation is its muḍāf ilayh."""

    id = "alam-mudaf"
    word = "^[وفبلك]?عبد$"
    cite = "ما ركب تركيب إضافة كعبد شمس وأبي قحافة وهو معرب"
    src = "ibn_aqil:1191"

    def at(self, s, i):
        r, p = s[i], s[i - 1]
        ok = (p and not p.stop and p.noun and not p.enc and not p.al and re.match("^[وفبلك]?عبد$", p.b) and r.noun and not r.fused and not r.enc and r.v in (None, "jarr")
              and re.match("^(الله|الرحمن|الرحيم|الملك|العزيز|القادر|المطلب|الاشهل|شمس|مناف)$", r.b) and "مضاف اليه" not in r.L)
        return self.say("mudafIlayh", i - 1) if ok else None


class ZarfHuna(Qaida):
    id = "zarf-huna"
    cite = "أمكث هنا أزمنا فهنا ظرف مكان وأزمنا ظرف زمان"
    src = "ibn_aqil:5765"
    KANA = re.compile("^[وف]?(كان|يكون|كانت|تكون|ليس|ليست)$")

    @staticmethod
    def huna(r):
        return bool(r and re.match("^[وف]?(هنا|ههنا|هناك|هنالك)$", r.b) and not re.match("^[وف]?َ?هَن", r.w) and not r.verb and not r.jarr and not re.search("ظرف|بحرف الجر|مضاف اليه", r.L))

    def head(self, s, i):
        x = s[i + 1]
        return bool(self.huna(s[i]) and s.start(i) and not s[i].stop and x and x.noun and not x.fused and x.v not in ("jarr", "nasb") and not x.tan)

    def at(self, s, i):
        r, h, y, q = s[i], s[i + 1], s[i + 2], s[i - 2]
        late = lambda z: z.noun and not z.fused and z.v != "nasb" and not z.tan
        if h and y and self.KANA.match(r.b) and self.huna(h) and not h.stop and late(y) and "واسمها «" + h.b in r.L:
            return self.say("kanaIsm", i + 2)
        if q and self.huna(s[i - 1]) and self.KANA.match(q.b) and not q.stop and not s[i - 1].stop and late(r) and "اسم كان" not in r.L:
            return self.say("ismKana", i - 2)
        if self.head(s, i):
            return self.say("hunaKhabar", i + 1)
        if self.huna(r):
            return self.say("huna")
        return self.say("mubLate", i - 1) if i and self.head(s, i - 1) and re.search("خبر|بدل|نعت|مضاف اليه|فاعل|اسم كان", r.L) else None


class AlamIbn(Qaida):
    """«حدثني معاذ بن سعيد»: «ibn» describes the name and is annexed to the next one; the name itself is no muḍāf."""

    id = "alam-ibn"
    word = "^(?:بن|ابن|بنت|ابنة)$"
    cite = "تنوين العلم الموصوف بابن مضافا إلى علم"
    src = "radi_shafiya:4156"

    def at(self, s, i):
        r, x = s[i], s[i + 1]
        return self.say("notMudaf") if (r.noun and not r.al and not r.enc and not r.stop and "وهو مضاف" in r.L and x and re.match("^(?:بن|ابن|بنت|ابنة)$", x.b)
                                        and "نعت" in x.L and "مضاف اليه" not in x.L) else None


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

    RULES = (TamyizMiqdar, Sir, JumlaRabit, BaZaida, HalSadda, JumlaAyn, HalMuqaddam, HalMudafIlayh, KamMumayyiz, KamMaful, FailMuakhkhar, FailBaadDamir, WasfKhabar, WasfBare, Ishtighal, AyyMaful, AlMudaf,
             ZarfDamir, BadalIshtimal, AdadMaful, ManIstifham, ManLi, Tawkid, MafulThani, MafulSarih,
             AlifNasb, HalMajrur, ZarfZaman, MustathnaMuqaddam, BadalIlla, HalNakira, MaHijaziyya, TawkidNafs, BadalBaad, MunadaMudaf,
             NaatMunada, AfalMudaf, NaatLa, NaatNisba, WawMaiyya, TamyizNisba, NaatNasb, NaatTa, NasbLaIdafa, ZarfMudaf, AlamMudaf, ZarfHuna, AlamIbn, NunIdafa)

    def __init__(self) -> None:
        self.rules: List[Qaida] = [c() for c in self.RULES]

    def __getitem__(self, rid: str) -> Qaida:
        return next(q for q in self.rules if q.id == rid)

    def active(self, s: Sentence) -> List[Qaida]:
        """The rules this sentence can use, in their order."""
        return [q for q in self.rules if q.may(s)]

    def decide(self, s: Sentence, i: int, rules: Optional[List[Qaida]] = None) -> Reading:
        for q in self.rules if rules is None else rules:
            a = q.read(s, i)
            if a:
                return {"rule": q.id, **a}
        return None

    def read(self, words: Sequence[Word]) -> List[Any]:
        s = Sentence(words)
        q = self.active(s)
        return [[i, a] for i in range(len(s)) for a in [self.decide(s, i, q)] if a]
