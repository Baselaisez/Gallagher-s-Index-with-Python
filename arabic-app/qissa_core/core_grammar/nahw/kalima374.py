"""What a word typed with no mark is, where a rule of the books settles it from its letters alone — the twin of reader.html's ``Kalima374``.

One class a rule: its line, its condition, its switch.  It reads what the page's lexicon says of the word (:class:`Kalima`) and answers with
the kind the word takes: ``verb`` (and its tense), ``nounA`` (a noun with the alif of its tanwīn), ``nounY`` (with the speaker's yāʾ), ``nounB``
(«بحسبك»), ``dualAb`` («أبواه»), ``man`` (the question noun), ``verbI`` (the first person's muḍāriʿ).  ``tests/test_nahw374.py`` holds the record.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, fields
from typing import Any, Dict, List, Optional, Sequence

Answer = Optional[Dict[str, Any]]


@dataclass(frozen=True)
class Kalima:
    w: str
    b: str = ""                 # its letters
    bare: bool = False          # typed with no mark
    noun: bool = False
    verb: bool = False
    particle: bool = False
    enc: str = ""
    cell: Optional[Sequence[str]] = None   # [tense, "niswa" where the form is the women's plural]
    first: bool = False         # it opens its clause
    first1: bool = False        # the word before it does
    last: bool = False
    last1: bool = False
    p1: str = ""                # the letters of the word before, in its clause
    n1: str = ""
    nextNoun: bool = False
    kull: bool = False          # already read as «كُلّ» with its pronoun
    known: bool = False         # the lexicon explains it as it was read
    two: bool = False           # two people, or two nouns joined, before it in its clause
    rare: bool = False          # (v489) a rare verb was refused here for the noun of the same letters (sarf/shelf_age.py)
    nounA: str = ""             # less its alif, a noun of the lexicon: noun | propn
    maq: bool = False           # typed with «ى»
    fala: bool = False          # its letters with «ان» for the final alif are a quality of the lexicon
    nounY: bool = False         # less its yāʾ
    verbK: bool = False         # less «ني», a past verb of the lexicon
    verbI: bool = False
    halP: bool = False          # an indefinite noun in alif before it

    @classmethod
    def of(cls, d: Dict[str, Any]) -> "Kalima":
        return cls(**{f.name: d[f.name] for f in fields(cls) if f.name in d and d[f.name] is not None})


class KalimaQaida:
    id = ""
    src = ""

    def __init__(self) -> None:
        self.on = True

    def at(self, x: Kalima) -> Answer:
        raise NotImplementedError


class Kull(KalimaQaida):
    """«وكلهم آتيه»: «كل اسم موضوع لاستغراق أفراد المنكر … والمعرف المجموع» (Mughnī 2136); «كُلًّا» is it in naṣb, not the particle «كَلَّا»."""

    id, src = "kull", "mughni:2136"

    def at(self, x):
        if re.search("^(?:[وف]َ?)?كُل[ًّ]{1,2}ا[ًّ]?$", x.w):
            return {"k": "kullan"} if x.particle or x.verb else None
        if x.kull or x.noun and not re.search("^[وف]", x.b) or not re.search("^[وف]?كل(?:ه|ها|هم|هما|هن|كم|كما|كن|نا)$", x.b):
            return None
        if not x.bare:
            return {"k": "kull"} if re.search("^(?:[وف]َ?)?كُل[َُِ]?ّ", x.w) else None
        # «فكله» "eat it", «وكله إليه» "he entrusted him": true homographs of the bare letters
        return None if re.search("^(?:فكله|فكلها|وكله)$", x.b) or re.search("^[وف]", x.b) and re.search("^(?:ب|[إا]لى$|[إا]لي$)", x.n1) else {"k": "kull"}


class Niswa(KalimaQaida):
    """«ضربني»: its one nūn is the nūn of protection (Ibn ʿAqīl 1028), so no plural of women."""

    id, src = "niswa", "ibn_aqil:1028"

    def at(self, x):
        if not x.bare or not x.verb or not re.search("[^ن]ني$", x.b) or not x.cell or x.cell[1] != "niswa" or x.cell[0] not in ("mazi", "amr"):
            return None
        return {"k": "verb", "t": "amr" if x.cell[0] == "amr" and not (x.nextNoun and x.b.startswith("أ")) else "mazi"}


class Jaani(KalimaQaida):
    id, src = "jaani", "ibn_aqil:1028"

    def at(self, x):
        return {"k": "verb", "t": "mazi"} if x.bare and x.noun and not x.known and re.search("[^ن]ني$", x.b) and x.verbK else None


class Fala(KalimaQaida):
    """«سَكْرَان وَسَكْرَى»: the feminine of the quality on faʿlān, not a verb with the speaker's yāʾ."""

    id, src = "fala", "ibn_aqil:570"

    def at(self, x):
        return {"k": "fala"} if x.bare and x.verb and x.enc == "ي" and x.maq and x.fala else None


class Wiqaya(KalimaQaida):
    """«ضربي»: no nūn, so no verb with the speaker's yāʾ."""

    id, src = "wiqaya", "ibn_aqil:1028"

    def at(self, x):
        return {"k": "nounY"} if x.bare and x.verb and x.cell and x.cell[0] == "mazi" and x.enc == "ي" and re.search("[^ن]ي$", x.b) and x.nounY else None


class Kam(KalimaQaida):
    id, src = "kam", "shudhur:1466"

    def at(self, x):
        return {"k": "nounA"} if x.bare and (x.verb or x.rare) and re.search("[^ا]ا$", x.b) and re.match("^[وف]?كم$", x.p1) and x.nounA else None


class Alam(KalimaQaida):
    id, src = "alam", "shudhur:2569"

    def at(self, x):
        return {"k": "nounA"} if x.bare and x.verb and re.search("[^اوي]ا$", x.b) and x.nounA == "propn" and x.p1 != "يا" else None


class Adad(KalimaQaida):
    id, src = "adad", "ibn_aqil:6763"
    BEFORE = re.compile("^(?:[وف]?(?:عشر|ثلاث|أربع|اربع|خمس|ست|سبع|ثمان|تسع)(?:ون|ين)|(?:ال)?(?:منو|رطل|قفيز|قفز|شبر|صاع|كر)(?:ان|ين))$")

    def at(self, x):
        return {"k": "nounA"} if x.bare and re.search("^[^وف].*[^ا]ا$", x.b) and x.nounA and (x.verb or x.rare or x.enc) and self.BEFORE.match(x.p1) else None


class Abawa(KalimaQaida):
    id, src = "abawa", "shudhur:987"

    def at(self, x):
        return {"k": "dualAb"} if x.bare and x.verb and re.match("^[أا](?:ب|خ)وا(?:ه|ها|ك|هم)$", x.b) else None


class Sitta(KalimaQaida):
    """«أبوك»: the wāw is the rafʿ of the six names, not a verb with an object."""

    id, src = "sitta", "ibn_aqil:417"

    def at(self, x):
        return {"k": "ab"} if x.bare and x.verb and re.match("^[وف]?[أا](?:ب|خ)و(?:ه|ها|ك|هم|كم|نا)$", x.b) else None


class Tanwin(KalimaQaida):
    """«بنى بيتا»: inside its clause, with no two people before it, the alif is what the tanwīn of naṣb leaves, not the pronoun of two."""

    id, src = "tanwin", "ibn_aqil:9595"

    def at(self, x):
        return {"k": "nounA"} if (x.bare and (x.verb or x.rare) and not x.first and not x.enc and re.match("^(?!هات|[عم]نا$)[^وفيآ].*[^اوي]ا$", x.b) and x.nounA == "noun" and (x.rare or x.cell and x.cell[0] != "mudari")
                                  and not x.two and not (x.halP and re.match("^[^ا]ا[^اوي][^اوي]ا$", x.b))  # «رجلا صالحا»: the quality is read as one already
                                  and not re.match("^(?:يا|لم|لن|لا|ما|ان|أن|قد|إذا|اذا|الذين|ثم|و|حتى|حتي|في|من|إلى|الى|على|عن)$", x.p1)) else None


class Rawi(KalimaQaida):
    """«أخبرني عبد الله / حدثني معاذ»: the object is the pronoun on the verb, so the doer must stand after it («أو اتصل مفعوله وهو غير متصل به وجب تأخيره», Kāfiya 134; al-Jāmī: «ضربك زيد»); a noun in naṣb would show its alif."""
    id, src = "rawi", "kafiya:134"

    def at(self, x):
        if not (x.bare and x.noun and not x.enc and not x.particle and re.match("^[وف]?(?:حدث|أخبر|اخبر|أنبأ|انبا)ت?(?:ني|ه|ها|هم)$", x.p1)):
            return None
        if x.b == "عبد":
            return {"k": "name"} if x.n1.startswith("ال") else None
        return {"k": "name"} if (re.search("[^اوةءىي]$", x.b) and not re.match("^(?:ال|لل)", x.b)
                                 and (x.last or re.match("^(?:بن|ابن|عن|قال)$", x.n1))) else None


class Wahda(KalimaQaida):
    """«اجتهد وحدك»: after its clause has begun, «وحد» with a pronoun is the ḥāl «alone», not «he made one»."""

    id, src = "wahda", "ibn_aqil:6301"

    def at(self, x):
        return {"k": "wahda"} if (x.bare and not x.first and (x.verb or x.noun) and re.match("^وحد(?:ه|ها|هم|هما|ك|كم|كما|ي|نا)$", x.b)
                                  and not re.match("^(?:قد|لقد|لم|لن|لا|ما|الذي|من|ثم|ان|أن|نسيج|جحيش|عيير)$", x.p1)) else None


class Hal(KalimaQaida):
    id, src = "hal", "ibn_aqil:6235"

    def at(self, x):
        return {"k": "nounA"} if x.bare and x.verb and x.first and x.b == "فردا" and not x.last else None


class Bihasb(KalimaQaida):
    id, src = "bihasb", "ibn_aqil:1901"

    def at(self, x):
        return {"k": "nounB"} if x.bare and x.verb and x.first and re.match("^بحسب(?:ك|كم|كما|كن|ه|هم|ها|ي|نا)$", x.b) else None


class Man(KalimaQaida):
    id, src = "man", "kafiya:173"

    def at(self, x):
        if x.first and x.particle and x.bare and re.match("^[وف]?من$", x.b) and re.match("^ل(?:ي|ك|كم|نا)$", x.n1) and not x.last1:
            return {"k": "man"}  # «من لي منجدا»: no jarr letter stands before a jarr letter
        return {"k": "man"} if (x.first and x.particle and re.match("^[وف]?من$", x.b) and (x.bare or re.match("^(?:[وف]َ)?مَنْ?$", x.w))
                                and re.match("^(?:أبو|ابو|أخو|اخو|حمو)(?:ك|ه|ها|كم|هم|نا)$", x.n1) and x.last1) else None


class Fard(KalimaQaida):
    id, src = "fard", "ibn_aqil:6235"

    def at(self, x):
        return {"k": "verbI"} if (x.noun and not x.first and x.first1 and re.match("^أ[^اوي]{3}$", x.b) and (x.bare or re.match("^أَ[ء-ي]ْ[ء-ي][َُِ][ء-ي]ُ$", x.w))
                                  and x.verbI and x.halP and x.last) else None


class Kalima374:
    RULES = (Kull, Niswa, Jaani, Fala, Wiqaya, Kam, Alam, Adad, Abawa, Sitta, Tanwin, Rawi, Wahda, Hal, Bihasb, Man, Fard)

    def __init__(self) -> None:
        self.rules: List[KalimaQaida] = [c() for c in self.RULES]

    def __getitem__(self, rid: str) -> KalimaQaida:
        return next(q for q in self.rules if q.id == rid)

    def decide(self, x: Kalima) -> Answer:
        for q in self.rules:
            a = q.at(x) if q.on else None
            if a:
                return {"rule": q.id, **a}
        return None
