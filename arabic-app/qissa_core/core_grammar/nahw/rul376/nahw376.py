"""``Nahw376``: offices the finished line left out or named wrongly, each with its line in the books fed in v376; asked after the rules of v374.
Before them stand the rules of the verb's object and of the pair (:mod:`.pair491`).

The words, the sentence and the manner are :mod:`..nahw374`'s."""

from __future__ import annotations

import re
from typing import Optional

from ..nahw374 import Nahw374, Qaida, Sentence, Word
from . import pair491
from .harf import t

MAWSUL = "^[وف]?[بلك]?(?:الذي|التي|الذين|اللذين|اللاتي|هذا|هذه|ذلك|تلك|ه[ؤو]لاء|[أا]ولئك)$"
ZARF = ("^(?:كل|جميع|نفس|عين|غير|وحد|يوم|ليل|ليله|عام|سنه|شهر|ساعه|حين|وقت|زمان|صباح|مساء|غداه|عشيه|امام|خلف|فوق|تحت|عند|بين|حول|قبل|بعد|وراء|نحو|مثل|سوي|لدن|لدي|ذات|اذ|اول|مره|ابد|غد|بكره|اصيل|ليالي|ايام|سنين"
        "|سبحان|معاذ|حق|جزاء|خلال|وسط|دون|مع|كلما|ايان|انا?)(?:ه|ها|هم|ك|كم|نا|ا)?$")
MUQATTAA = "^(?:الم|المص|المر|الر|كهيعص|طه|طسم|طس|يس|حم|عسق|ص|ق|ن)$"
OPEN = "^[وف]?(?:الذي|التي|الذين|من|ما|ان|انما|لكن|بل|اولئك|ف|و)$"
OFFICE = "مبتدا|خبر|فاعل|مفعول|مضاف اليه|نعت|بدل|حال|تمييز|معطوف|توكيد|ظرف|مستثني|منادي|اسم (?:ان|كان|لا|ليت|لعل|ليس|صار|اصبح|امسي|اضحي|ظل|بات|كاد)|مجرور|جر ب"


def qual(r: Optional[Word]) -> bool:
    return bool(r) and bool(r.act or r.adj or r.fayl or r.nis or t("^[وف]?(?:ذو|ذا|ذي)$", r.b))


def lo(r: Word) -> str:
    """The word's own part of its line: of a relative, what comes before its clause."""
    return re.sub("، وجملة.*$", "", r.L)


def named(r: Word) -> bool:
    return t(OFFICE, lo(r))


def relative(r: Word) -> bool:
    return t(MAWSUL, r.b) or t("^(?:ما|من)$", r.b) and "موصول" in r.L


def wants(s: Sentence, i: int) -> int:
    """The verb whose object is still wanted: over its doer in rafʿ and the phrases of jarr, and over nothing else."""
    for j in range(i - 1, max(-1, i - 8), -1):
        x = s[j]
        if x.stop or t(MUQATTAA, x.b):
            return -1
        if x.verb:
            return j if (x.act and (not x.enc or t("[^يو]\u0652نَا$", x.w)) and not t("ناقص|للمجهول", x.L) and (x.tr or not x.lem)
                         and not t("^(?:قال|جاء|ذهب|دخل|خرج|كان|صار|ليس|كاد|عاد|رجع|نزل)$", x.lem)) else -1
        if x.noun:
            if not (x.fused or x.jarr or x.v == "jarr" or (x.v == "raf" or "مرفوع" in x.L) and "فاعل" in x.L and "مبتدا" not in x.L):
                return -1
        elif not x.pron and "حرف جر" not in x.L:
            return -1
        if "مفعول به" in x.L:
            return -1
    return -1


def doer(s: Sentence, i: int) -> int:
    """The verb before word i that has shown no doer yet: over the phrases of jarr and the words in naṣb, and over nothing else."""
    r = s[i]
    if not r or not r.noun or r.guess or r.fused or r.jarr or r.joined or t(OFFICE, lo(r).replace("والضمير مضاف اليه", "", 1)) or not (r.v == "raf" or not r.v and r.enc == "ي" or relative(r)):
        return -1
    for j in range(i - 1, max(-1, i - 7), -1):
        x = s[j]
        if x.stop:
            return -1
        if x.verb:
            shut = (t("مجهول|ناقص|امر", x.L) or not t("مستتر [^،.]*(?:هو|هي|انت)", x.L) or t("^[وفسل]*[نا]", x.b) and "مضارع" in x.L
                    or t("^(?:قال|كان|ليس|صار)$", x.lem) and j < i - 1 and not t("^(?:له|لهم|لها|لي|لنا|لك|لكم)$", s[j + 1].b))
            return -1 if shut else j
        if not (x.fused or x.jarr or x.v in ("jarr", "nasb")) if x.noun else not x.pron and "حرف جر" not in x.L:
            return -1
    return -1


class FailZahir(Qaida):
    id, cite, src = "fail-zahir", "الاسم المرفوع المذكور قبله فعله", "ajurrumiyya:64"

    def at(self, s, i):
        j = doer(s, i)
        if j >= 0:
            return self.say("fail", j)
        if s[i].verb:
            for h in range(i + 1, min(len(s), i + 7)):
                if doer(s, h) == i:
                    return self.say("verbFail", h)
                if s[h].verb or s[h].stop:
                    return None
        return None


class MajrurHarf(Qaida):
    id, cite, src = "majrur-harf", "المخفوض بالحرف فهو ما يخفض بمن وإلى وعن وعلى وفي ورب والباء والكاف واللام", "ajurrumiyya:192"

    def at(self, s, i):
        r = s[i]
        return self.say("majrur") if r.noun and r.fused and t("^[وف]?(?:[بك]ال|لل)", r.b) and not t("^(?:[وف]\u064e?)?(?:ب\u064e|[بك][\u064e\u0650]?ال[\u064e-\u0650](?!ا))", r.w) and not t("زائد|جر|مضاف اليه", r.L) and t("مبتدا|نعت|خبر|مفعول|فاعل|حال", r.L) else None


class MubtadaAwwal(Qaida):
    id, cite, src = "mubtada-awwal", "الاسم المرفوع العاري عن العوامل اللفظية", "ajurrumiyya:76"

    def at(self, s, i):
        r, n = s[i], s[i + 1]
        if i > 0 and r.b == "والله" and r.v == "raf" and n and not r.stop and (n.verb or n.noun and n.v == "raf" and not n.al and not n.fused and not n.joined) and not t("مبتدا|فاعل|قسم", r.L):
            return self.say("mub")
        return self.say("mub") if (s.start(i) and s[i + 1] and not r.stop and r.noun and not r.guess and not r.fused and not r.jarr and not named(r) and not r.joined
                                   and (r.v == "raf" and not t(ZARF, r.b) or t(MAWSUL, r.b) or r.b == "الله" and "مرفوع" in r.L)) else None


class KhabarThani(Qaida):
    id, cite, src = "khabar-thani", "والأصح جواز تعدد الخبر نحو زيد شاعر كاتب", "awdah:920"

    def at(self, s, i):
        r, p = s[i], s[i - 1]
        if not p or p.stop or not r.noun or not p.noun or r.fused or r.jarr or p.jarr or r.enc or p.enc or r.joined or "نعت" not in r.L or "خبر" not in p.L or t("وخبره|مبتدا", p.L) or p.al != r.al \
                or r.v and p.v and r.v != p.v:
            return None
        return self.say("khabarThani", i - 1) if qual(p) and qual(r) and not t("^(?:مبين|عظيم|كبير|كريم|شديد|اليم|واحد)ا?$", r.b) else None


class AtfHarf(Qaida):
    id, cite, src = "atf-harf", "فإن عطفت بها على مرفوع رفعت أو على منصوب نصبت", "ajurrumiyya:107"

    def at(self, s, i):
        r, p = s[i], s[i - 1]
        if not p or p.stop or not r.noun or not p.noun or r.fused or not r.joined or r.b.startswith("واحد") or "نعت" not in r.L or "معطوف" in r.L or r.v and p.v and r.v != p.v or p.enc and not r.enc and r.al:
            return None
        return self.say("matuf", i - 1)


class MafulBih(Qaida):
    id, cite, src = "maful-bih", "وهو الاسم المنصوب الذي يقع به الفعل نحو ضربت زيدا وركبت الفرس", "ajurrumiyya:127"

    def at(self, s, i):
        r = s[i]
        if not r.noun or r.guess or r.fused or r.jarr or r.act or r.joined or r.w.endswith("\u064F"):
            return None
        m = t(MAWSUL, r.b)
        if not m and (r.v != "nasb" and not (r.enc == "ي" and not r.v) or t(ZARF, re.sub("^ال", "", r.b))):
            return None
        if qual(r) and not r.al and not r.enc if "حال" in r.L and not m and not t("تمييز|مفعول لاجله", r.L) else named(r) and not (r.v == "nasb" and "فاعل" in r.L and not t("مفعول|نائب", r.L)):
            return None
        j = wants(s, i)
        return None if j < 0 or r.root and r.root == s[j].root and not r.al and not r.enc else self.say("maful", j)


class MubtadaMuakhkhar(Qaida):
    id, cite, src = "mubtada-muakhkhar", "ويجوز تقديم الخبر على المبتدأ", "mufassal:186"

    def at(self, s, i):
        r, p = s[i], s[i - 1]
        if not p or p.stop or not r.noun or r.guess or r.fused or r.jarr or r.joined or named(r) or not relative(r) and r.v != "raf":
            return None
        j = i - 1
        if not p.pron and not p.fused:
            a = s[j - 1] if p.noun else None
            if not a or a.stop or a.noun or a.verb or "حرف جر" not in a.L:
                return None
            j -= 1
        a = s[j - 1]
        if a and not a.stop and not s[j].joined and not t(OPEN, a.b) or t("ما|لا|هل", s[j].b) and not s[j].pron:
            return None
        return self.say("mubLateJ", *([j] if j == i - 1 else [j, i - 1]))


class NaibThani(Qaida):
    id, cite, src = "naib-thani", "بقي ما بقي على انتصابه كقولك أعطي زيد درهما", "mufassal:2071"
    TWO = "^(?:أعطى|رزق|كسا|منح|سأل|علم|قلد|ولى|زوج|وهب|آتى|أطعم|سقى|كفى|لقن|ألبس|أرى|جعل|اتخذ|سمى|سلب|حرم|منع|وعد|أورث|كلف)$"

    def second(self, s, h, j) -> int:
        r, v = s[h], s[j]
        if not r or not v or not v.verb or "للمجهول" not in v.L or not r.noun or r.guess or r.v != "nasb" or r.fused or r.jarr or r.joined:
            return 0
        return 1 if "نائب فاعل" in lo(r) else 2 if "مفعول مطلق" in lo(r) and r.root != v.root and t(self.TWO, re.sub("[\u064b-\u0652]", "", str(v.lem))) else 0

    def at(self, s, i):
        for j in range(i - 1, max(-1, i - 4), -1):
            if s[j].stop:
                break
            if self.second(s, i, j):
                return self.say("maful2nd", j)
            if s[j].verb:
                break
        return self.say("naibHid") if s[i].verb and not s[i].stop and self.second(s, i + 1, i) == 1 else None


class NasbBilKasra(Qaida):
    id, cite, src = "nasb-bil-kasra", "الكسرة فتكون علامة للنصب في جمع المؤنث السالم", "ajurrumiyya:22"

    def at(self, s, i):
        r = s[i]
        if not r.noun or r.guess or r.fused or r.jarr or r.enc or r.joined or not t("\u064eات[\u0650\u064d]$", r.w) or "فاعل" not in r.L or t("مفعول|مضاف اليه|مجرور ب", r.L):
            return None
        j = wants(s, i)
        return self.say("mafulKasra", j) if j >= 0 else None


class MudafIlayh(Qaida):
    id, cite, src = "mudaf-ilayh", "وأما ما يخفض بالإضافة فنحو قولك غلام زيد", "ajurrumiyya:193"

    def at(self, s, i):
        r, p = s[i], s[i - 1]
        if not p or p.stop or not p.noun or p.pron or p.al or p.enc or p.propn or t(MAWSUL, p.b) or t("^[وف]?(?:ها)?(?:هاتان|هذان|هذين|هاتين|[أا]ولئك|ه[ؤو]لاء)$", p.b) or not r.noun or r.pron or r.guess or r.fused or r.jarr \
                or r.joined or p.tan or t("[\u064b-\u064d]ا?$", p.w) or not t("[\u064e-\u0650]$", p.w):
            return None
        time = t("^(?:بين|قبل|بعد|عند|فوق|تحت|خلف|امام|حول|دون)$", p.b) and not t(OFFICE, lo(r).replace("والضمير مضاف اليه", "", 1)) and r.v not in ("raf", "nasb")
        return self.say("mudafIlayh", i - 1) if "بدل" in r.L and r.v == "jarr" or time else None


class NaatTabi(Qaida):
    id, cite, src = "naat-tabi", "النعت تابع للمنعوت في رفعه ونصبه وخفضه", "ajurrumiyya:99"

    def at(self, s, i):
        r, p = s[i], s[i - 1]
        return self.say("naatJarr", i - 1) if (p and not p.stop and p.noun and not p.al and not p.enc and r.noun and not r.guess and not r.fused and not r.al and not r.enc and not r.joined
                                               and t("\u064d$", r.w) and t("\u064d$", p.w) and "فاعل" in r.L and not t("نعت|مضاف اليه", r.L)) else None


class Subhan(Qaida):
    id, cite, src = "subhan", "ومنه ما لا يتصرف نحو سبحان الله ومعاذ الله", "mufassal:264"

    def at(self, s, i):
        r = s[i]
        return self.say("subhan") if t("^[وف]?(?:سبحان|معاذ)(?:ه|ك|ي)?$", r.b) and not r.jarr and not r.fused and "مطلق" not in r.L and r.v not in ("raf", "jarr") else None


class Nahw376(Nahw374):
    """v374's rules and after them these: the page's one list."""

    OWN = pair491.OWN + (FailZahir, MajrurHarf, MubtadaAwwal, KhabarThani, AtfHarf, MafulBih, NaibThani, MubtadaMuakhkhar, NasbBilKasra, MudafIlayh, NaatTabi, Subhan)
    RULES = Nahw374.RULES + OWN
