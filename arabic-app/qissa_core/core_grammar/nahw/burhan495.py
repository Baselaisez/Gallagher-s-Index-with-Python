"""``Burhan495``: proofs and brakes of the certainty of an office, one object each (v495-MOT).

A **proof** holds where the written endings leave a word one office only and the line already names that office: the word is then «certain»
(kesin), if a **frame** of ``itar495`` accounts for every word of its clause; else «likely».  A **brake** takes certainty away and is asked after every proof, so a brake always wins.  Neither ever names an office.  A sentence
typed bare has the engine's own endings, so nothing in it is proved: there a proof may lift an *open* word to «likely», never higher.

Twin of the page's class of the same name.  Both read the same plain facts (``nahw374.Word``); ``tools/burhan_page495.js`` writes what the
page says and ``tests/test_burhan495.py`` holds this module to it, word by word."""

from __future__ import annotations

import re
from typing import Any, Callable, Dict, List, NamedTuple, Optional, Sequence, Tuple

from . import itar495
from .nahw374 import ZAMAN, Sentence, Word
from .rul376 import asbab495, pair491
from .rul376.harf import t

SAY = "^[وف]?[ايتن]?(?:قال|قالت|قالوا|قلت|قلنا|قل|قول|قولون|قيل|حكي|زعم)$"
KANA = "ناقص"
INNA = "^[وف]?(?:ان|لكن|كان|لعل|ليت|لان|بان)$"
NEG = "^[وف]?ا?(?:ما|لا|هل|لم|ليس|غير|كم|كاين|لن)$"
ISM = ("^[وفبلك]?(?:هذ(?:ا|ه|ي|ان|ين)|ها?تان|هاتين|ذ(?:لك|لكم|اك)|ت(?:لك|لكم)|هؤلاء|اولئك|الذي|التي|الذين|اللذان|اللذين|اللتان|اللتين|اللاتي|اللائي|اللواتي"
       "|من|ما|ماذا|كيف|اين|متي|كم|ايان)$")
PRON = "^[وفل]?(?:هو|هي|هم|هن|هما|انا|انت|انتم|انتما|انتن|نحن)$"
NISBI = "^[وفبلك]?(?:الذي|التي|الذين|اللذان|اللذين|اللتان|اللتين|اللاتي|اللائي|اللواتي)$"
KAWN = "^[وف]?(?:س?[ايتن]كو?ن|كنت?|كانت?)$"
#: times, turns and ways that stand in naṣb of themselves; the older lists of times lack them
HIN = ("^[وف]?(?:(?:ال)?(?:رمضان|شعبان|رجب|شوال|محرم|سبت|اثنين|ثلاثاء|اربعاء|خميس|جمعه|بارحه|شتاء|صيف|ربيع|خريف|ظهر|عصر|فجر|ضحي|سحر)ا?|احيانا|مطلقا|دائما|ابدا|مرارا"
       "|مره|مرات|مرتين|تاره|ايضا|جدا|معا|جميعا|غالبا|عاده|اخيرا|اولا|ثانيا|ثالثا|فجاه|انفا|سنوات|شهورا|لحظه|لحظات|دقيقه|دقائق|ساعات|(?:مكان|مقام)(?:ا|ه|ها|هم)?|(?:ثلاث|اربع|خمس|ست|سبع|ثمان|تسع|عشر)ي?ا?)$")
#: maṣdars the lexicon does not mark as such: with a verb they are as well its cause, its manner or its own maṣdar
MASDAR = ("^[وف]?(?:نقد|عمد|سهو|خطا|جهر|سر|علن|غيب|نظر|غصب|قهر|قسر|ظلم|عدوان|طوع|كره|خوف|طمع|رغب[هة]|رهب[هة]|عبث|شفاه|حفظ|صبر|حق|صدق|كذب|شكر|فور|حال|مجان|هدر|جزاف|يقين|قطع|طبع"
          "|حزن|حب|جهل|ندم|ادب|كرم|جوع|تعب|عجل|هزل|سخري[هة]|مزاح|سرع[هة]|عجب|تعليم|بخل|جبن|حياء|وفاء|رياء)ا?$")
#: the case an office needs (the page's ``Tutarli492.NEED``)
NEED = {"mubtada": "raf", "khabar": "raf", "fail": "raf", "naib": "raf", "ismKana": "raf", "khabarInna": "raf", "maful": "nasb", "mutlaq": "nasb",
        "lah": "nasb", "maah": "nasb", "zarf": "nasb", "khabarKana": "nasb", "ismInna": "nasb", "hal": "nasb", "mudafIlayh": "jarr", "majrur": "jarr"}
SAME = {"khabarKana": "khabar", "khabarInna": "khabar"}

Answer = Optional[Tuple[str, int]]
Test = Callable[[Sentence, int, Word], Answer]


# ── what the words are, read off the facts
def marked(w: str) -> bool:
    return t("[\u064B-\u0650]\u0651?$|[\u064B][اى]$|[اى]\u064B$", w)


def tan(r: Word) -> bool:
    return t("[\u064B-\u064D]\u0651?[اى]?$|[اى]\u064B$|[\u064C\u064D]و$", r.w)


def clean(r: Optional[Word], needs: str = "") -> bool:
    return bool(r) and r.noun and not r.pron and marked(r.w) and not r.fused and (needs == "jarr" or not r.jarr) and not (
        r.enc and r.v == "raf" and not r.dual and t("ا(?:ه|ها|هم|هما|ك|كم|نا)$", r.b))      # «مَعْنَاهُ»: the alif shows no case


def definite(r: Word) -> bool:
    return r.al or bool(r.enc) or r.propn


def verb(v: Optional[Word]) -> bool:
    return bool(v) and v.verb and not v.stop and KANA not in v.L


def passive(v: Word) -> bool:
    return t("للمجهول|للمفعول", v.L)


def third(v: Word) -> bool:
    """The verb has not said its doer yet."""
    return t("وفاعله «|ونائب فاعله «", v.L) or not t("ضمير متصل|مستتر|التاء ضمير|الواو ضمير", re.sub("التاء للتانيث|تاء التانيث", "", v.L))


def sifa(r: Word) -> bool:
    return r.adj or bool(r.act) or r.fayl or r.nis or r.b.endswith("ين") or t("^(?:[وف]\u064E)?مُ.*\u0650يً", r.w)


def masdar(r: Word) -> bool:
    return t("^.?ت..?ي.ا?$|^.?ا...?ا.ا?$", r.b)


def root(r: Word) -> str:
    """Its root, the seats of the hamza made one: the dictionary writes «ء ك ل», the verb «أ ك ل»."""
    return re.sub("[أإؤئآ]", "ء", r.root)


def seat(s: Sentence, i: int) -> int:
    """The verb a doer belongs to: the word before it, or the one before a jarr phrase that stands between."""
    j = i - 1
    if j < 0 or s[j].stop:
        return -1
    p = s[j]
    if p.verb:
        return j
    if p.noun and p.fused and not p.stop:
        j -= 1
    elif p.noun and p.jarr and s[j - 1] and not s[j - 1].stop and not s[j - 1].noun and not s[j - 1].verb:
        j -= 2
    elif not p.noun and not p.verb and t("جار ومجرور|حرف جر", p.L) and p.enc:
        j -= 1
    else:
        return -1
    return j if j >= 0 and s[j].verb and not s[j].stop else -1


def zarf(r: Word) -> bool:
    from .rul376 import nahw376
    if t("^(?:[وف]\u064E)?إِمَام", r.w):
        return False
    return t(nahw376.ZARF, re.sub("^ال", "", r.b)) or t(pair491.ZARF, r.b) or bool(ZAMAN.match(r.b)) or t(HIN, r.b)


def sila(s: Sentence, r: Word, j: int) -> bool:
    """The verb belongs to «الَّذِي» or «مَنْ» (over «لا، لم، قد»): its doer may be hidden in it, and the noun after it be the khabar.  «ما» may be a negation: there only an indefinite noun is held."""
    k = j - 1
    while k >= 0 and not s[k].stop and t("^[وف]?(?:لا|لم|لن|قد|سوف|كان|كانت)$", s[k].b):
        k -= 1
    x = s[k] if k >= 0 else None
    return bool(x) and not x.stop and (t(NISBI, x.b) or t("^[وفبلك]?من$", x.b) and not t("^(?:[وفبلك][\u064B-\u0652]*)?مِ", x.w) or t("^[وف]?ما$", x.b) and tan(r))


def qata(s: Sentence, i: int, j: int) -> bool:
    """A new clause may begin at the word: after the words of blessing, after «و، ف» at the head of the phrase between, or after what was written «on the wall»."""
    if t("^تعالي$", s[j].b) or t("^[وف]?سلم$", s[j].b) and any(t("^علي(?:ه|ها|هم|هما)$", x.b) for x in s.w[max(0, j - 3):j]):
        return True
    n = s[j + 1]
    return j < i - 1 and (n.joined or t("^[وف](?:في|من|علي|عن|الي|عند|ل|ب)", n.b) or t("^[وف]?ي?(?:كتب|نقش|قرا|وجد|راي)ت?$", s[j].b) and t("^[وف]?(?:علي|في)$", n.b))


def whole(s: Sentence, i: int) -> bool:
    """«كَانَ» with no khabar in sight: the speech stops at its noun, or a clause of its own follows («فَأَصْبَحَ الْغَنِيُّ فَرَأَى»)."""
    k = i
    while k < len(s) - 1 and not s[k].stop and s[k + 1].noun and s[k + 1].al and s[k + 1].v == "raf" and not s[k + 1].joined:
        k += 1
    n = None if s[k].stop else s[k + 1]
    return not n or n.verb and (n.b.startswith("ف") or t("^فعل ماض", n.L) and not t("^و?(?:صلي|رضي|رحم)", n.b))


def governed(s: Sentence, j: int) -> bool:
    """The noun in rafʿ is a doer, or the khabar of a pronoun that opens the sentence; elsewhere the quality after it may be a second khabar («حَقٌّ كَائِنٌ»)."""
    k = seat(s, j)
    p = s[j - 1]
    return k >= 0 and verb(s[k]) or bool(p) and not p.stop and s.start(j - 1) and t("^(?:هو|هي|هذا|هذه|ذلك|تلك|انا|انت)$", p.b)


class Hold(NamedTuple):
    """Where the ending is written and the office is still not settled; ``ex``: a sentence and the word it is asked of."""

    ex: Tuple[str, int]
    at: Callable[[Sentence, int, Word, int], bool]


HOLD: Dict[str, Hold] = {
    "qawl": Hold(("قَالَ رَجُلٌ صَالِحٌ", 1), lambda s, i, r, j: t(SAY, s[j].b)),
    "tamma": Hold(("كَانَ رَجُلٌ فِي الْبَيْتِ", 1), lambda s, i, r, j: not definite(r)),
    "minZaid": Hold(("مَا جَاءَ مِنْ رَجُلٍ", 3), lambda s, i, r, j: s[j].b.endswith("من") and (not definite(r) or tan(r)) and any(t(NEG, x.b) for x in s.w[max(0, j - 7):j]) or s[j].b == "من" and tan(r) and bool(s[j - 1]) and s[j - 1].pron and s[j - 1].b.startswith("ل")),
    "mabni": Hold(("كِتَابُ هٰذِهِ الْبِنْتِ", 1), lambda s, i, r, j: t(ISM, r.b) or t(PRON, r.b)),
    "wasf": Hold(("كَتَبَ الْوَلَدُ مَسْرُورًا", 2), lambda s, i, r, j: not definite(r) and (sifa(r) or r.elat or masdar(r) or r.msd or tan(r) and t(MASDAR, r.b) or bool(r.root) and root(r) == root(s[j]))),
    "zarf": Hold(("قَرَأَ الْوَلَدُ يَوْمًا", 2), lambda s, i, r, j: zarf(r)),
    "ithnan": Hold(("أَعْطَى الرَّجُلُ الْوَلَدَ كِتَابًا", 2), lambda s, i, r, j: s[j].dit),
    "baid": Hold(("دَخَلَ فِي الْبَيْتِ كَبِيرٌ", 3), lambda s, i, r, j: j < i - 1 and (not definite(r) and sifa(r) or r.enc.startswith("ه"))),
    "waw": Hold(("وَالْوَلَدُ نَائِمٌ", 0), lambda s, i, r, j: r.joined or r.al and t("^[وف]ال", r.b)),
    "jiha": Hold(("خَرَجَ الْمَاءُ مِنْ تَحْتِ الْأَرْضِ", 3), lambda s, i, r, j: s[j].b.endswith("من") and t("^(?:تحت|فوق|بعد|قبل|عند|دون|خلف|بين|حول|وراء|امام|لدن|غير)", r.b)),
    "sila": Hold(("الَّذِي فَازَ التَّاجِرُ", 2), lambda s, i, r, j: sila(s, r, j)),
    "kawn": Hold(("كَانَ الْمَطَرُ", 1), lambda s, i, r, j: t(KAWN, s[j].b)),
    "qata": Hold(("كَتَبَ عَلَى الْجِدَارِ الصَّبْرُ جَمِيلٌ", 3), lambda s, i, r, j: qata(s, i, j)),
    "mithl": Hold(("يَجِيءُ نَحْوُ زَيْدٍ", 1), lambda s, i, r, j: t("^(?:نحو|اي|اصل(?:ه|ها))$", r.b) or r.w.startswith("مِثْل")),
    "wasfRaf": Hold(("إِدْغَامُ اتَّخَذَ مَعْرُوفٌ", 2), lambda s, i, r, j: tan(r) and (r.act == "pass" or t("^(?:شاذ|جائز|واجب|لازم|ضعيف|صحيح)$", r.b))),
    "tamyiz": Hold(("كَانَ أَرْفَقَ بِهِ وَأَكْثَرَ مَالًا", 4), lambda s, i, r, j: j == i - 1 and tan(r) and t("^(?:[وف]َ)?أَ[^اوي]ْ[^اوي]َ[^اوي]َ$", s[j].w) and (s[j].w[0] in "وف" or bool(s[j - 1]) and (s[j - 1].noun or t(NEG, s[j - 1].b)))),
    "dukhul": Hold(("دَخَلَ الْمُعَلِّمُ الْمَسْجِدَ", 2), lambda s, i, r, j: t("^[وف]?[اأيتن]?(?:دخل|سكن|نزل|صعد)", s[j].b)),
    "tikrar": Hold(("قَرَأْتُ صَفْحَةً صَفْحَةً", 1), lambda s, i, r, j: bool(s[i + 1]) and s[i + 1].b == r.b),
    "tamm": Hold(("فَأَصْبَحَ الْغَنِيُّ فَرَأَى جَنَّتَيْهِ", 1), lambda s, i, r, j: whole(s, i)),
    "yawm": Hold(("كُنْتُ يَوْمًا جَالِسًا", 2), lambda s, i, r, j: s[j].v == "nasb" and zarf(s[j]) and not t("^[وف]?(?:مكان|مقام|وقت|مره)", s[j].b) and not t("^(?:ثاني|ثالث|رابع|خامس|كامل|طويل|اخر|واحد|مبارك|مشهود)", r.b)),
    "khabar2": Hold(("عَمَلُ الْوَلَدِ شَيْءٌ ظَاهِرٌ", 3), lambda s, i, r, j: r.v == "raf" and tan(r) and not governed(s, j)),
    "nun": Hold(("بَعْدَ سِنِينَ قَلِيلَةٍ", 2), lambda s, i, r, j: t("\u0650ينَ$", s[j].w) and s[j].v != "raf" and not t("^(?:دين|حين|تين|طين|عين|سكين|يمين|جبين|مسكين|امين)", re.sub("^[وفبلك]", "", s[j].b))),
    "manu": Hold(("كَلَّمَ لِأَعْجَمَ طِمْطِمٍ", 2), lambda s, i, r, j: not r.al and t("^(?:[وفبلك][\u064E\u0650])*(?:آخَرَ|أَ[^اوي]ْ[^اوي]َ[^اوي]َ|أَ[^اوي]َ[^اوي]\u0651َ|.َ.ْ.َاءَ)$", s[j].w) and (s[j].jarr or s[j].fused or j > 0 and not s[j - 1].stop and s[j - 1].v == "jarr" and tan(s[j - 1]))),
    "baqiya": Hold(("بَقِيَ الْوَلَدُ يَبْكِي", 1), lambda s, i, r, j: t("^[وف]?[يت]?بق[ايت]ت?$", s[j].b)),
}


class BurhanQaida:
    """One proof: its line in the book, the case without which it is not asked, its holds and its switch."""

    id = office = cite = src = needs = ""
    #: what it may say of a word whose ending is written; and whether it may lift an open word of a bare sentence to «likely»
    tier, bare = "certain", False
    silent: Tuple[str, ...] = ()
    ex: Tuple[str, int] = ("", 0)

    def __init__(self) -> None:
        self.on = True

    def read(self, s: Sentence, i: int, off: Sequence[str] = ()) -> Answer:
        r = s[i]
        if not self.on or not r or self.needs and r.v != self.needs or not clean(r, self.needs):
            return None
        a = self.at(s, i, r)
        return None if not a or any(HOLD[h].at(s, i, r, a[1]) for h in self.silent if h not in off) else a

    def at(self, s: Sentence, i: int, r: Word) -> Answer:
        raise NotImplementedError

    def loose(self, s: Sentence, i: int) -> bool:
        """Typed bare, the look of the words is not enough even for «likely»."""
        return False


class Fail(BurhanQaida):
    id = office = "fail"
    cite, src, needs, bare = "الفاعل هو الاسم المرفوع المذكور قبله فعله", "ajurrumiyya:64", "raf", True
    silent, ex = ("qawl", "waw", "baid", "baqiya", "sila", "kawn", "qata", "mithl", "wasfRaf"), ("نَصَرَ زَيْدٌ عَمْرًا", 1)

    def at(self, s, i, r):
        j = seat(s, i)
        return ("fail", j) if j >= 0 and verb(s[j]) and not (j and t("^ا?بن$", s[j - 1].b)) and not passive(s[j]) and third(s[j]) else None


class Naib(BurhanQaida):
    id = office = "naib"
    cite, src, needs, tier = "وهو الاسم المرفوع الذي لم يذكر معه فاعله", "ajurrumiyya:71", "raf", "likely"
    silent, ex = ("waw", "baid", "qawl"), ("فُتِحَ الْبَابُ", 1)

    def at(self, s, i, r):
        j = seat(s, i)
        return ("naib", j) if j >= 0 and verb(s[j]) and passive(s[j]) and third(s[j]) else None


class Maful(BurhanQaida):
    id = office = "maful"
    cite, src, needs, bare = "وهو الاسم المنصوب الذي يقع به الفعل", "ajurrumiyya:127", "nasb", True
    silent, ex = ("waw", "mabni", "zarf", "ithnan", "wasf", "tamyiz", "dukhul", "tikrar"), ("نَصَرَ زَيْدٌ عَمْرًا", 2)

    def at(self, s, i, r):
        d, j = s[i - 1], i - 1
        if not d or d.stop:
            return None
        if d.noun and d.v == "raf" and clean(d) and "فاعل" in d.L and "نائب" not in d.L:
            j -= 1
        v = s[j]
        if (not verb(v) or passive(v) or not v.tr or v.enc and not v.w.endswith("نَا") or j == i - 1 and "وفاعله «" in v.L
                or j < i - 1 and r.b.endswith("ين") and not d.al and not d.enc and not tan(d)):
            return None
        return ("maful", j)


class Mubtada(BurhanQaida):
    id = office = "mubtada"
    cite, src, needs, tier, bare = "المبتدأ هو الاسم المرفوع العاري عن العوامل اللفظية", "ajurrumiyya:76", "raf", "likely", True
    silent, ex = ("waw", "mabni"), ("الْوَلَدُ نَائِمٌ", 0)

    def at(self, s, i, r):
        n = s[i + 1]
        return ("mubtada", i + 1) if s.start(i) and definite(r) and not r.stop and n and (n.verb or n.noun and not n.al and not n.joined or "حرف جر" in n.L) else None


class Khabar(BurhanQaida):
    id = office = "khabar"
    cite, src, needs, tier, bare = "والخبر هو الاسم المرفوع المسند إليه", "ajurrumiyya:77", "raf", "likely", True
    silent, ex = ("waw",), ("الْوَلَدُ نَائِمٌ", 1)

    def at(self, s, i, r):
        p = s[i - 1]
        return ("khabar", i - 1) if p and not p.stop and tan(r) and s.start(i - 1) and clean(p) and p.v == "raf" and definite(p) else None


class Idafa(BurhanQaida):
    id, office = "idafa", "mudafIlayh"
    cite, src, needs, bare = "وأما ما يخفض بالإضافة فنحو قولك غلام زيد", "ajurrumiyya:193", "jarr", True
    silent, ex = ("waw", "mabni", "nun", "manu"), ("كِتَابُ الْوَلَدِ جَدِيدٌ", 1)

    def at(self, s, i, r):
        p = s[i - 1]
        ok = (p and not p.stop and p.noun and not p.pron and not p.al and not p.enc and not p.propn and not t(ISM, p.b) and marked(p.w) and not tan(p)
              and not (p.jarr and t("\u064E\u0651?$", p.w)) and not r.b.startswith("مم") and not t("\u064E?انِ$", r.w)
              and not (not r.al and sifa(r) and not t("^(?:كل|بعض)", p.b)))
        return ("mudafIlayh", i - 1) if ok else None

    def loose(self, s, i):
        """«فِي قَرْيَةٍ رَجُلٌ» looks like an annexation: our own vowels decide nothing there."""
        p = s[i - 1]
        return not definite(s[i]) and (p.jarr or p.fused or p.v == "jarr")


class Nat(BurhanQaida):
    id = office = "nat"
    cite, src, bare = "النعت تابع للمنعوت في رفعه ونصبه وخفضه وتعريفه وتنكيره", "ajurrumiyya:99", True
    silent, ex = ("waw", "yawm", "khabar2", "zarf"), ("جَاءَ رَجُلٌ صَالِحٌ", 2)

    def at(self, s, i, r):
        p = s[i - 1]
        ok = (p and not p.stop and p.noun and not p.pron and marked(p.w) and p.v and p.v == r.v and not sifa(p) and not p.propn and (r.adj or r.act) and not r.enc
              and (p.al and r.al or tan(p) and tan(r)))
        return ("nat", i - 1) if ok else None


class Jarr(BurhanQaida):
    id, office = "jarr", "majrur"
    cite, src, needs = "فأما المخفوض بالحرف فهو ما يخفض بمن وإلى وعن وعلى وفي", "ajurrumiyya:192", "jarr"
    silent, ex = ("waw", "minZaid", "mabni", "jiha"), ("جَلَسَ الْوَلَدُ فِي الْبَيْتِ", 3)

    def at(self, s, i, r):
        p = s[i - 1]
        return ("majrur", i - 1) if p and not p.stop and t("[\u0650\u064D]\u0651?$", r.w) and t("^[وف]?(?:من|في|الي|علي|عن)$", p.b) and not t("\u0651\u064E$", p.w) else None


class Atf(BurhanQaida):
    id = office = "atf"
    cite, src, bare = "فإن عطفت بها على مرفوع رفعت أو على منصوب نصبت أو على مخفوض خفضت", "ajurrumiyya:107", True
    ex = ("جَاءَ الْأَبُ وَالْوَلَدُ", 2)

    def at(self, s, i, r):
        p = s[i - 1]
        ok = (p and not p.stop and (r.joined and r.b.startswith("و") or r.al and r.b.startswith("وال")) and p.noun and not p.pron and marked(p.w) and p.v and p.v == r.v and p.al == r.al and p.propn == r.propn
              and (i == len(s) - 1 or r.stop) and any(x.verb for x in s.w[:i]))
        return ("atf", i - 1) if ok else None


class Kana1(BurhanQaida):
    id, office = "kana1", "ismKana"
    cite, src, needs, bare = "فأما كان وأخواتها فإنها ترفع الاسم", "ajurrumiyya:91", "raf", True
    silent, ex = ("waw", "tamma", "tamm"), ("كَانَ الْوَلَدُ نَائِمًا", 1)

    def at(self, s, i, r):
        v = s[i - 1]
        return ("ismKana", i - 1) if v and v.verb and not v.stop and not v.enc and KANA in v.L else None


class Kana2(BurhanQaida):
    id, office = "kana2", "khabarKana"
    cite, src, needs, bare = "وتنصب الخبر وهي كان وأمسى وأصبح", "ajurrumiyya:91", "nasb", True
    silent, ex = ("waw", "zarf"), ("كَانَ الْوَلَدُ نَائِمًا", 2)

    def at(self, s, i, r):
        p, v = s[i - 1], s[i - 2]
        return ("khabarKana", i - 2) if v and v.verb and not v.stop and not p.stop and KANA in v.L and tan(r) and clean(p) and p.v == "raf" else None


class Inna1(BurhanQaida):
    id, office = "inna1", "ismInna"
    cite, src, needs, bare = "وأما إن وأخواتها فإنها تنصب الاسم", "ajurrumiyya:94", "nasb", True
    silent, ex = ("waw", "mabni"), ("إِنَّ الْوَلَدَ نَائِمٌ", 1)

    def at(self, s, i, r):
        p = s[i - 1]
        return ("ismInna", i - 1) if p and not p.stop and not p.verb and t(INNA, p.b) and t("[\u064E]\u0651$|\u0651\u064E$|لَيْتَ|لَعَلَّ", p.w) else None


class Inna2(BurhanQaida):
    id, office = "inna2", "khabarInna"
    cite, src, needs, bare = "وترفع الخبر وهي إن وأن ولكن وكأن وليت ولعل", "ajurrumiyya:94", "raf", True
    silent, ex = ("waw",), ("إِنَّ الْوَلَدَ نَائِمٌ", 2)

    def at(self, s, i, r):
        p, q = s[i - 1], s[i - 2]
        return ("khabarInna", i - 2) if q and not q.stop and not p.stop and not q.verb and t(INNA, q.b) and tan(r) and clean(p) and p.v == "nasb" else None


class Nida(BurhanQaida):
    id, office = "nida", "munada"
    cite, src, bare = "فأما المفرد العلم والنكرة المقصودة فيبنيان على الضم من غير تنوين", "ajurrumiyya:173", True
    silent, ex = ("mabni",), ("يَا زَيْدُ", 1)

    def at(self, s, i, r):
        p = s[i - 1]
        return ("munada", i - 1) if p and p.b == "يا" and not r.al and (t("\u064F\u0651?$", r.w) or r.v == "nasb") else None


def cases(r: Word) -> Optional[List[str]]:
    """The cases a written ending leaves open: one, or two where the sign serves both; ``None`` for a built word or an ending not written."""
    if not r.noun or r.pron or r.guess or t(ISM, r.b):
        return None
    w = r.w
    if t("ُونَ$|َانِ$", w):
        return ["raf"]
    if t("[ِ]ينَ$|َيْنِ$", w):
        return ["nasb", "jarr"]
    if r.enc:
        if r.enc == "ي" or not r.v or t("[اوي]ه|[اويى](?:ك|نا|هم|ها)", r.b[-4:]):
            return None
        return ["nasb", "jarr"] if r.v == "jarr" and t("ات(?:ه|ها|هم|هما|ك|كم|نا)$", r.b) else [r.v]
    if t("[\u064C\u064F]\u0651?$|\u064Cو$", w):
        return ["raf"]
    if "\u064B" in w[-3:]:
        return ["nasb"]
    if t("\u064E\u0651?$", w):
        return ["nasb"] if r.al else ["nasb", "jarr"]
    if t("[\u064D\u0650]\u0651?$", w):
        return ["nasb", "jarr"] if r.b.endswith("ات") else ["jarr"]
    return None


def offered(r: Word, role: str) -> bool:
    """May this reading stand beside the card?  A word with tanwīn or «ال» is no verb; an office of another case than the written one is not offered."""
    if role == "verb":
        return not (r.noun and (r.al or tan(r)))
    k = cases(r)
    return not (k and role in NEED and NEED[role] not in k)


class Burhan495:
    """The proofs in the page's order."""

    RULES = (Fail, Naib, Maful, Mubtada, Khabar, Idafa, Nat, Jarr, Atf, Kana1, Kana2, Inna1, Inna2, Nida)
    #: the brakes of the page, asked after every proof, in their order (they read the page's own state, so only their names are kept here; the last has its twin in ``qadim495``)
    BRAKES = ("lafz371", "had373", "qaida492", "shakk495", "qadim495")

    def __init__(self) -> None:
        self.rules: List[BurhanQaida] = [c() for c in self.RULES]
        self.off: List[str] = []      # holds switched off
        self.shut: List[str] = []     # frames switched off

    def __getitem__(self, rid: str) -> BurhanQaida:
        return next(q for q in self.rules if q.id == rid)

    def decide(self, s: Sentence, i: int) -> Optional[Dict[str, Any]]:
        """The first proof that holds for the word, whatever its line says."""
        for q in self.rules:
            a = q.read(s, i, self.off)
            if a:
                return {"rule": q.id, "k": a[0], "o": [a[1]]}
        return None

    def of(self, s: Sentence, i: int, role: str) -> Optional[Tuple[BurhanQaida, int]]:
        """The proof of the office the line itself names."""
        for q in self.rules:
            if role and SAME.get(q.office, q.office) == SAME.get(role, role):
                a = q.read(s, i, self.off)
                if a:
                    return q, a[1]
        return None

    def framed(self, s: Sentence, i: int, office: str, g: int) -> str:
        """The frame of ``itar495`` that places the word with this office and this governor: without one a proof is «likely» at most."""
        return next((f for o, k, f in itar495.read(s, tuple(self.shut)).get(i, []) if SAME.get(o, o) == SAME.get(office, office) and k == g), "")

    def letter(self, s: Sentence, i: int) -> bool:
        """The other half of the proof «jarr»: the noun after it is proved to be in jarr by this very letter, so the letter is no other word."""
        r = s[i]
        a = self["jarr"].read(s, i + 1, self.off) if r and not r.noun and not r.verb and r.L.startswith("حرف جر") else None
        return bool(a) and a[1] == i

    def tier(self, s: Sentence, i: int, role: str, now: str, bare: bool = False) -> str:
        """What the word's certainty becomes before the brakes: ``certain`` | ``likely`` | ``open``."""
        if now == "certain" or bare and now != "open":
            return now
        if not bare and now == "likely" and self.letter(s, i):
            return "certain"
        a = self.of(s, i, role)
        if not a or bare and (not a[0].bare or a[0].loose(s, i)):
            return now
        if a[0].tier == "certain" and not bare and self.framed(s, i, a[0].office, a[1]):
            return "certain"
        return "likely"


#: the causes asked before the older rules stand in their own module
Nahw495 = asbab495.OWN
