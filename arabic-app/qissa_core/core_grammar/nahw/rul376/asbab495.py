"""``Nahw495``: the causes the older rules left open (v495-MOT).

Question nouns, «الَّذِي» after its noun, the feminine «كَانَتْ», a quality after a verb that takes no object, duals, and what follows
«قَالَ».  They are asked before every older rule.  Each has its line in a book and a sentence of its own (``ex``) that falls when the rule is
switched off.  ``tests/test_burhan495.py`` holds the page's record (``fixtures/burhan495_page.json``, written by ``tools/burhan_page495.js``)."""

from __future__ import annotations

import re
from typing import Optional

from ..nahw374 import Qaida, Reading, Sentence, Word
from .harf import t
from . import pair491 as Z

SOAL = "^[وفا]?(?:اين|متي|كيف|ايان)$"
NISBI = "^(?:الذي|التي|الذين|اللذان|اللذين|اللتان|اللتين|اللاتي|اللائي|اللواتي)$"
NAS = "^[وف]?(?:رجل|انسان|احد|شيخ|اعرابي|غلام|شاب|امراه|بعض|احد)(?:هم|هما|كم|نا)?$"
KANA = "^(?:كان|صار|ليس|اصبح|امسي|اضحي|ظل|بات|زال|دام|برح|انفك|كاد|عسي|اوشك)$"
QARIB = "^(?:اب|اخ|ام|ابن|عم|خال|جد|زوج|سيد|شيخ|صاحب|صديق|استاذ)ي$"
#: qualities the measures do not show, and the numbers, which are no thing described
VASF = "^[وف]?(?:حر|جواد|شجاع|جبان|ناعمه?|صعبه?|سهله?|اربعه?|خمسه|سته|ثلاثه|سبعه|ثمانيه|تسعه|عشره|غفور|شكور|صبور|ودود|عفو|كذوب|جهول|ظلوم|كفور|حقود|حسود|غيور|خجول|عجول|كسول|وقور|حنون|عطوف|غضوب|فخور|جسور|طموح|كتوم|لحوح|خووف|رووف|رءوف|رؤوف|ملول|يؤوس|يءوس|قنوط|كنود|ذلول|طهور|نصوح)ا?$"
AL = "^(?:[وف][\u064B-\u0652]*)?(?:(?:[بك][\u064B-\u0652]*)?[اٱ][\u064B-\u0652]*ل|ل[\u064B-\u0652]*ل)"
QALA = "^[وف]?(?:ي|ت)?[قف]ا?و?ل?[اوي]?لت?$"


def _n():
    from . import nahw376
    return nahw376


def _zaman(b: str) -> bool:
    from ..nahw374 import ZAMAN
    return bool(ZAMAN.match(b))


def _uqud(b: str) -> bool:
    from ..nahw374 import UQUD
    return bool(UQUD.match(b))


def tan(r: Word) -> bool:
    return t("[\u064B-\u064D]\u0651?[اى]?$|[اى]\u064B$", r.w)


def al(r: Word) -> bool:
    """The article as it is written: «أَلْسُن» and «آلَاء» have none."""
    return r.al and t(AL, r.w)


def naqis(v: Optional[Word]) -> bool:
    return bool(v) and v.verb and "ناقص" in v.L


def sifa(r: Optional[Word]) -> bool:
    """A quality by its form, or a word the dictionary calls an adjective that is no noun of a place."""
    return bool(r) and r.noun and (bool(r.act) or r.fayl or r.nis or r.elat or t("ِي[\u064B-\u0650]?\u0651(?:َة)?[\u064B-\u0650]?ا?$", r.w) and len(r.b) > 4
                                   or t("^(?:ال)?.[\u064E]ي[\u0650]\u0651", r.w) or r.adj and not t("^م..?.ه$", r.b))


def ism(r: Optional[Word]) -> bool:
    """A thing or a person, not a quality."""
    return bool(r) and not t(VASF, r.b) and r.noun and not r.act and not r.fayl and not r.nis and not r.elat


def raf(r: Optional[Word]) -> bool:
    return bool(r) and r.noun and not r.fused and not r.jarr and (r.v == "raf" or not r.v and not t("مجرور|منصوب", r.L) and (bool(r.enc) or t("[اي]$", r.b)))


def fil(s: Sentence, i: int) -> int:
    """The verb a question word belongs to: the one after it, over «لا، لم، قد» and their like."""
    for j in range(i + 1, min(len(s), i + 4)):
        if s[j - 1].stop:
            break
        if s[j].verb:
            return j
        if s[j].noun or s[j].pron or Z.letter(s[j]):
            return -1
    return -1


def ask(s: Sentence, i: int) -> bool:
    p = s[i - 1]
    if i == 0 or p.stop or Z.qala(p) or "منادي" in p.L:
        return True
    if not (i > 1 and (Z.qala(s[i - 2]) or i > 2 and Z.qala(s[i - 3]) and not s[i - 2].stop)) or p.verb or s[i - 2].stop:
        return False
    return p.pron or p.noun and not p.fused and not p.jarr and p.v == "raf" and not Z.is_open(p) or p.noun and (p.fused or p.jarr) and not Z.is_open(p)


def qail(s: Sentence, i: int) -> int:
    """The verb of saying over «له، لهم» and their like, its speaker not said yet."""
    j = i - 1
    while j >= 0 and not s[j].stop and (s[j].pron and s[j].b.startswith("ل") or s[j].fused and t("^[وف]?ل", s[j].b)):
        j -= 1
    return j if j >= 0 and not s[j].stop and t(QALA, s[j].b) and Z.qala(s[j]) and "للمجهول" not in s[j].L and not Z.wears(s[j]) else -1


def know(s: Sentence, i: int) -> bool:
    p = s[i - 1]
    return bool(p) and not p.stop and p.verb and t("^(?:علم|دري|عرف|سال|حدث|نظر|اخبر)$", p.lem)


def khabar_after(s: Sentence, i: int) -> bool:
    n = s[i + 1]
    return bool(n) and not s[i].stop and n.noun and n.v == "raf" and not n.al and not n.fused and not n.jarr and not n.joined and not n.propn and not Z.built(n) and (tan(n) or n.elat and bool(s[i + 2]) and s[i + 2].pron)


def wajh(b: str) -> str:
    return "Kayf" if b.endswith("كيف") else "Ayna" if b.endswith("اين") else "Mata"


def soal(s: Sentence, i: int) -> Reading:
    r = s[i]
    if not r or not t(SOAL, r.b) or not r.noun or r.stop or "متي" in r.b and t("^[وف]?\u064E?أُ|\u0651", r.w) or t("شرط|معطوف", r.L) or tan(r) or i > 0 and not s[i - 1].stop and (Z.letter(s[i - 1]) or s[i - 1].b == "بلا"):
        return None
    n, j, kf = s[i + 1], fil(s, i), r.b.endswith("كيف")
    if j >= 0:
        v = s[j]
        if "مجزوم" in v.L and j == i + 1:
            return None
        if naqis(v):
            return {"k": "kayfHal", "o": [j]} if kf and any("خبر" in x.L for x in s.w[j + 1:]) else None
        return {"k": "kayfHal" if kf else wajh(r.b).lower() + "Zarf", "o": [j]}
    if n and n.noun and (raf(n) and Z.definite(n) or n.v == "raf" and not tan(n) or Z.built(n) and not n.jarr):
        return {"k": "soalKhabar" + wajh(r.b), "o": [i + 1]}
    return None


def answered(s: Sentence, i: int) -> bool:
    """«مَنْ أَطَاعَنِي دَخَلَ الْجَنَّةَ», «مَنْ وَجَدَ بَعِيرِي فَهُوَ لَهُ»: a second verb or a «فَ» answers the first: a condition, no question."""
    k, q = t("^[وف]?(?:كان|كانت)$", s[i + 1].b), Z.qala(s[i + 1])
    if s[i].b.startswith("ف"):
        return False
    for j in range(i + 2, len(s)):
        x, p = s[j], s[j - 1]
        if p.stop:
            break
        if x.w.startswith("ف\u064E") and (x.verb or x.joined or t("^ف(?:قد|هو|هي|هم|ان|انه|انها|انهم|ل|لا|لن|لم|ما|سوف|له|لها|لهم)$", x.b)):
            return True
        if not q and x.w.startswith("إ\u0650ن") and x.b.startswith("ان"):
            return True
        if x.verb and not q and not x.w.startswith("و\u064E") and not (k and j == i + 2) and not t("^[وفبلك]?(?:ان|لان|انه|الذي|التي|الذين|ما|من|او|ثم|حتي|لم|لا|كي|لكي|قد|و)$", p.b):
            return True
        if x.verb and p.b == "لم" and not t("^[وف]", p.w) and not (k and j == i + 3):
            return True
    return False


def maman(s: Sentence, i: int) -> Reading:
    r, n = s[i], s[i + 1]
    if not r:
        return None
    ma = t("^[وف]?ما$", r.b)
    if (not (ma or t("^[وف]?من$", r.b)) or not r.noun and not (ma and n and n.enc) or r.stop or not n or not ask(s, i) and not (know(s, i) and ma and n.noun)):
        return None
    for j in range(i + 1, min(len(s), i + 7)):
        if s[j - 1].stop:
            break
        if s[j].b == "الا" or ma and n.al and s[j].b.startswith("ب"):
            return None
    if n.noun:
        ok = ((n.al or bool(n.enc) or Z.built(n) or n.propn or n.v == "raf" and not tan(n)) and n.v != "nasb" and not n.fused and not (n.v == "jarr" and not Z.built(n)) and not n.joined)
        return {"k": "maMub" if ma else "manMub495", "o": [i + 1]} if ok else None
    if not ma and n.verb:
        p = s[i - 1]
        led = bool(i) and not p.stop and (t("^(?:اجاب|نادي)$", p.lem) or Z.is_open(p) or p.noun and not t("^[^،]*،[^،]*(?:فاعل|منادي)", p.L))
        ok = (not t("^[وف]", r.b) and not answered(s, i) and not led and "مجزوم" not in n.L and "للمجهول" not in n.L and not Z.wears(n)
              and (bool(n.enc) or not n.tr or any(x.noun and (x.v == "nasb" or t(Z.ISHARA, x.b)) for x in s.w[i + 2:i + 5])))
        return {"k": "manMubQ", "o": [i + 1]} if ok else None
    return {"k": "maMub", "o": [i + 1]} if ma and (n.pron or Z.letter(n)) and not Z.letter(s[i - 1]) else None


def after(s: Sentence, i: int, f) -> Reading:
    """The noun such a word leads to: the khabar of «مَا هٰذَا», the mubtadaʾ of «أَيْنَ الْكِتَابُ», where its own line has not said so."""
    r, p = s[i], s[i - 1]
    if not p or p.stop or not r.noun or r.fused or t("خبر|مبتدا", Z.office(r)):
        return None
    a = f(s, i - 1)
    if not a or not t("^(?:maMub|manMub|khabar|soalKhabar)", a["k"]) or a["o"][0] != i:
        return None
    return {"k": "khabar" if f is maman else "mubLate", "o": [i - 1]}


class SoalJarr(Qaida):
    id, cite, src = "soal-jarr", "فأما المخفوض بالحرف فهو ما يخفض بمن وإلى وعن وعلى وفي", "ajurrumiyya:192"
    word, ex = "^[وفا]?(?:اين|متي)$", "مِنْ أَيْنَ جِئْتَ"

    def at(self, s, i):
        r, p = s[i], s[i - 1]
        return self.say("soalJarr", i - 1) if p and not p.stop and r.b in ("اين", "متي") and (Z.letter(p) or t("^[وف]?من$", p.b)) else None


class SoalZarf(Qaida):
    id, cite, src = "soal-zarf", "وكيف جار مجرى الظروف ومعناه السؤال عن الحال", "mufassal:1224"
    word, ex = SOAL, "كَيْفَ جِئْتَ"

    def at(self, s, i):
        return soal(s, i) or after(s, i, soal)


class KamMubtada(Qaida):
    id, cite, src = "kam-mubtada", "فكم مبتدأ وهي استفهامية", "shudhur:1948"
    word, ex = "^[وف]?كم$", "كَمْ طَالِبًا فِي الْفَصْلِ"

    def at(self, s, i):
        r, n, x, p = s[i], s[i + 1], s[i + 2], s[i - 1]
        if not t(self.word, r.b) or r.stop or not n or not n.noun or i > 0 and not p.stop and p.noun and not p.propn and not t("فاعل|منادي", p.L) or n.fused:
            return None
        if n.al or n.enc or n.v == "raf":
            return None if n.v == "jarr" else self.say("khabarKam", i + 1)
        if n.stop or not tan(n) or t(_n().ZARF, n.b) or t("^(?:يوما|ليله|ساعه|شهرا|سنه|عاما|حولا)$|^(?:مره|ضربه)$", n.b) or not x or x.verb and x.tr and not x.enc and "للمجهول" not in x.L:
            return None
        return self.say("kamKathir" if n.v == "jarr" else "kamMub", i + 1)


class MaManMubtada(Qaida):
    id, cite, src = "ma-man-mubtada", "وإذا كان المبتدأ مشتملا على ما له صدر الكلام مثل من أبوك", "kafiya:173"
    word, ex = "^[وف]?(?:ما|من)$", "مَا هٰذَا"

    def at(self, s, i):
        return maman(s, i) or after(s, i, maman)


class MaKhabar(Qaida):
    id, cite, src = "ma-khabar", "وما بمعنى الذي", "fawaid:4020"
    word, ex = "^(?:ما|من)$", "الْكَلَامُ مَا أَفَادَ"

    def at(self, s, i):
        r, n = s[i], s[i + 1]
        if i == 0 or not t("^(?:ما|من)$", r.b) or r.joined or not r.noun or r.stop or not n or n.noun and not n.fused or not Z.empty(r) and "والظاهر" not in r.L or s[i - 1].stop:
            return None
        h = i - 1
        while h > 0 and not s[h - 1].stop and "مبتدا" not in Z.office(s[h]) and s[h].noun and (s[h].v == "jarr" or t("نعت|مضاف اليه", s[h].L)):
            h -= 1
        p = s[h]
        pron = t(Z.DAMIR, p.b) and not (h > 0 and Z.nasikh(s[h - 1]))
        return self.say("maKhabar", h) if p.noun and not p.fused and (pron or (p.al or p.propn or h < i - 1) and p.v == "raf" and "مبتدا" in Z.office(p)) else None


JAM = "^(?:ناس|قوم|رهط|نفر|فريق|جماعه|طائفه|فئه|اهل|جيش|عرب|معشر)$"


def mufrad(r: Word) -> bool:
    """One thing or one person: «الَّذِينَ» does not describe it."""
    b = re.sub("^[وف]?(?:[بك]?ال|لل)", "", r.b)
    return t("(?:^|[وفبكت])(?:ا?لله)$", r.b) or r.propn or not r.enc and bool(r.lem) and b == r.lem and not t(JAM, b) and not t("^ا..(?:ا.|ياء)$", b)


def host(s: Sentence, i: int) -> int:
    """The place of the noun «الَّذِي» describes; -1 where «الَّذِينَ» has no plural before it and is an office of its own."""
    r, p, q = s[i], s[i - 1], s[i - 2]
    at = bool(q) and not q.stop and q.noun
    if p.b == "السلام" and q and not q.stop and not q.noun and q.b.startswith("علي"):
        return i - 3 if s[i - 3] and s[i - 3].noun and not s[i - 3].stop else -1
    m, gen = mufrad(p) and not t("^[وف]?[بل]?(?:كل|جميع|بعض|سائر|اكثر)$", q.b if q else ""), at and "مضاف اليه" in p.L
    if r.b == "الذين" and m:
        return i - 2 if gen and (t(JAM, q.lem) or not mufrad(q) and not q.b.endswith("ه")) else -1
    if r.b == "التي" and m and gen and not p.b.endswith("ه") and q.b.endswith("ه"):
        return i - 2
    j = i - 1
    while j > 0 and s[j].al and "نعت" in s[j].L and s[j - 1].noun and not s[j - 1].stop and (s[j - 1].al or s[j - 1].enc) and s[j - 1].v == s[j].v:
        j -= 1
    return j


class NisbiNaat(Qaida):
    id, cite, src = "nisbi-naat", "والذي وضع وصلة إلى وصف المعارف بالجمل", "mufassal:1019"
    word, ex = NISBI, "جَاءَ الرَّجُلُ الَّذِي نَصَرَ زَيْدًا"

    def at(self, s, i):
        r, p, q = s[i], s[i - 1], s[i - 2]
        if not p or p.stop or not t(NISBI, r.b) or not p.noun or t(NISBI, p.b) or t(Z.DAMIR, p.b) or t(Z.ISHARA, p.b):
            return None
        if p.v == "raf" and "فاعل" in p.L and i > 1 and (Z.qala(q) or p.propn and q.tr) or not (p.al or p.enc or p.propn or Z.name(p) or "مضاف اليه" in p.L) or tan(p) and not p.propn:
            return None
        j = host(s, i)
        if j < 0:
            return None
        if j < i - 1:
            h = s[j]
            shown = h.v and (h.al or h.enc or "مضاف اليه" not in h.L) and not h.propn
            return self.say("naatNisbi" + ({"raf": "R", "nasb": "N", "jarr": "J"}["jarr" if h.jarr or h.fused else h.v] if shown else ""), j)
        fem = p.b.endswith("ه") and not p.enc and not Z.name(p) and not p.propn
        if r.b == "الذي" and fem and not (q and "مضاف اليه" in p.L) or r.b == "التي" and p.act and not fem and not p.enc and not p.b.endswith("ات"):
            return None
        case = "" if "مضاف اليه" in p.L or not p.v else {"raf": "R", "nasb": "N", "jarr": "J"}["jarr" if p.jarr or p.fused else p.v]
        return self.say("naatNisbi" + case, i - 1)


class KanaIsm(Qaida):
    id, cite, src = "kana-ism", "فأما كان وأخواتها فإنها ترفع الاسم", "ajurrumiyya:91"
    ex = "كَانَتِ الْمَدِينَةُ كَبِيرَةً"

    def at(self, s, i):
        r, v = s[i], s[i - 1]
        if (not v or v.stop or not naqis(v) or not t(KANA, v.lem) or v.enc or t("ضمير متصل|(?:الواو|الالف|النون|التاء) ضمير|و«?نا»? ضمير", v.L) or not r.noun or r.fused or r.jarr
                or not (r.v == "raf" or not r.v and not t(SOAL, r.b)) or not t("فاعل|يحتمل", r.L) or r.joined):
            return None
        whole = i > 1 and t("^[وف]?(?:اذا|لما|ما)$", s[i - 2].b) and not any("خبر كان" in x.L for x in s.w[i + 1:])      # «فَإِذَا كَانَتْ نَوْبَةُ النَّاقَةِ»: it may be whole
        return None if whole else self.say("ismKanaQ", i - 1)


class InnaMabni(Qaida):
    id, cite, src = "inna-mabni", "وأما إن وأخواتها فإنها تنصب الاسم", "ajurrumiyya:94"
    ex = "عَرَفَ الْوَلَدُ أَنَّ هٰؤُلَاءِ طُلَّابٌ"

    def at(self, s, i):
        r, p, n = s[i], s[i - 1], s[i + 1]
        if not p or p.stop or not Z.nasikh(p) or p.b.endswith("ما") or not t("ن\u064E?\u0651", p.w) or not r.noun or r.fused or r.joined or t("اسم (?:ان|لكن|كان|لعل)", r.L):
            return None
        ma = r.b in ("ما", "من") and n and not r.stop and (n.verb or Z.letter(n) or n.pron)
        return self.say("ismInnaMab", i - 1) if t(NISBI, r.b) or t(Z.ISHARA, r.b) or ma else None


class HalLazim(Qaida):
    id, cite, src = "hal-lazim", "الحال هو الاسم المنصوب المفسر لما انبهم من الهيئات", "ajurrumiyya:147"
    ex = "رَجَعَ الرَّجُلُ سَعِيدًا"

    def at(self, s, i):
        r = s[i]
        if (i == 0 or not r.noun or r.al or r.enc or r.fused or r.jarr or r.v != "nasb" and not t("[َي]ي?نَ$", r.w) or not (tan(r) or t("ِينَ$", r.w)) or not (r.act or r.fayl or t("^مُ[^\u0650]*\u0650\u0651?[^\u0650]\u064Bا$", r.w))
                or t("^(?:كثير|قليل|طويل|شديد|بعيد|قريب|سريع)ا$", r.b) or r.joined or "مفعول به" not in r.L):
            return None
        j = i - 1
        while j >= 0 and j >= i - 5:
            x = s[j]
            if x.stop:
                return None
            if x.verb:
                break
            if not (x.pron or Z.letter(x) or x.b == "الا" or Z.in_jarr(x) or x.noun and t("فاعل|(?:^|[^ر]) مضاف اليه|بدل|عطف بيان", x.L)):
                return None
            j -= 1
        v = s[j]
        return self.say("hal", j) if v and v.verb and not naqis(v) and (not v.tr or t(Z.LAZIM, v.lem)) and not v.enc and Z.known(s, j, i) else None


def dual(x: Optional[Word], ya: bool = False) -> bool:
    return bool(x) and x.noun and not x.enc and t("\u064Eيْنِ$" if ya else "َانِ$", x.w) and len(x.b) > 4


class NaatMuthanna(Qaida):
    id, cite, src = "naat-muthanna", "النعت تابع للمنعوت في رفعه ونصبه وخفضه وتعريفه وتنكيره", "ajurrumiyya:99"
    ex = "هٰذَانِ كِتَابَانِ مُفِيدَانِ"

    def at(self, s, i):
        r, p, n = s[i], s[i - 1], s[i + 1]
        if not r.noun:
            return None
        h = i - 1
        while h > 0 and not s[h - 1].stop and not s[h].joined:
            h -= 1
        # «وَالزَّيْدَانِ الْأَفْضَلَانِ.»: two words, the head and what is said of it: the khabar
        alone = p and p.al and (n is None or r.stop) and h == i - 1
        if p and not p.stop and dual(p) and dual(r) and not alone and "نعت" not in r.L and not r.joined and p.al == r.al and not Z.built(p) and not t("^[وف]?هذان$", p.b):
            return self.say("naatRaf", i - 1)
        if (p and not p.stop and dual(p, True) and dual(r, True) and not r.b.startswith("و") and not r.fused and not r.joined and "نعت" not in r.L and p.al == r.al
                and not _uqud(p.b) and not t("^[وف]?هذين$", p.b)):
            return self.say("naatYa", i - 1)
        return self.say("notMudaf", i + 1) if dual(r) and n and not r.stop and dual(n) and "وهو مضاف" in r.L else None


class NaatMamnu(Qaida):
    id, cite, src = "naat-mamnu", "وأما الفتحة فتكون علامة للخفض في الاسم الذي لا ينصرف", "ajurrumiyya:29"
    ex = "صَلَّيْتُ فِي مَسَاجِدَ كَثِيرَةٍ"

    @staticmethod
    def two(s: Sentence, j: int) -> bool:
        p, r = s[j], s[j + 1]
        return (bool(p) and bool(r) and not p.stop and r.noun and p.noun and not r.al and not p.al and not r.enc and not p.enc and not p.propn and not r.fused and not r.joined
                and t("[\u064D]$", r.w) and t("[^\u0651]\u064E$", p.w) and t("مجرور.*ممنوع من الصرف", p.L) and r.b not in ("غير", "مثل", "كل", "بعض") and not t(_n().ZARF, p.b))

    def at(self, s, i):
        if self.two(s, i - 1):
            return self.say("naatJarr", i - 1)
        return self.say("notMudaf", i + 1) if self.two(s, i) and "وهو مضاف" in s[i].L else None


class NaatJarr(Qaida):
    id, cite, src = "naat-jarr", "النعت تابع للمنعوت في رفعه ونصبه وخفضه وتعريفه وتنكيره", "ajurrumiyya:99"
    ex = "أَجِبْهُمْ بِكَلِمَةٍ طَيِّبَةٍ"

    def at(self, s, i):
        r, p = s[i], s[i - 1]
        if (not p or p.stop or not r.noun or not p.noun or r.fused or r.enc or p.enc or p.propn or r.joined or not (p.fused or p.jarr) or r.v in ("raf", "nasb") or Z.built(p) or Z.name(p) or Z.name(r)
                or t("^[وف]", r.b) or "نعت" in r.L):
            return None
        both = al(r) and al(p) and t("ِينَ$|[^\u0652]ن?ِ$", r.w) and not t("\u064Eيْنِ$", r.w) and not t(NISBI, r.b)
        return self.say("naatJarr", i - 1) if both or sifa(r) and not sifa(p) and tan(r) and tan(p) and r.v == "jarr" and p.v == "jarr" else None


class NaatNakira(Qaida):
    id, cite, src = "naat-nakira", "النعت تابع للمنعوت في رفعه ونصبه وخفضه وتعريفه وتنكيره", "ajurrumiyya:99"
    ex = "هٰذِهِ مَدْرَسَةٌ كَبِيرَةٌ"

    def at(self, s, i):
        r, p, n = s[i], s[i - 1], s[i + 1]
        if (not p or p.stop or not r.noun or not p.noun or r.fused or r.enc or p.enc or p.propn or r.al or p.al or r.joined or not ism(p) or _zaman(p.b) or Z.sample(s, i) or n and n.b == "كان"
                or not sifa(r) or not tan(r) or not tan(p) or r.v != p.v or r.v not in ("raf", "nasb") or t("بدل|توكيد|خبر ثان", r.L) or "نعت" in r.L and "خبر" not in p.L
                or "خبر" in p.L and t("^[وف]?.ا..ه?ا?$", p.b)):       # «هِيَ بَاقِيَةٌ جَارِيَةٌ»: two khabars
            return None
        return self.say("naatRaf" if r.v == "raf" else "naat", i - 1)


class MafulYa(Qaida):
    id, cite, src = "maful-ya", "فأما التثنية فترفع بالألف وتنصب وتخفض بالياء", "ajurrumiyya:43"
    ex = "رَأَيْتُ وَلَدَيْنِ"

    def at(self, s, i):
        r = s[i]
        if (i == 0 or not r.noun or r.enc or r.fused or r.jarr or r.joined or not t("َيْنِ$|ِينَ$", r.w) or _uqud(r.b) or r.propn or not t(r"مجرور|^اسم\.?$", r.L) or t("مضاف اليه|نعت|جر ب", r.L)
                or Z.letter(s[i - 1]) or Z.is_open(s[i - 1])):
            return None
        j = i - 1
        if s[j].noun and s[j].v == "raf" and "فاعل" in s[j].L:
            j -= 1
        v = s[j]
        ok = v and v.verb and not v.stop and v.tr and not v.enc and not naqis(v) and Z.known(s, j, i)
        return self.say("mafulYaT" if t("َيْنِ$", r.w) else "mafulYaJ", j) if ok else None


class ZarfQatt(Qaida):
    id, cite, src = "zarf-qatt", "كلها للماضي المنفي", "fawaid:4379"
    word, ex = "^قط$", "مَا رَأَيْتُهُ قَطُّ"

    def at(self, s, i):
        return self.say("zarfQatt") if s[i].b == "قط" and t("ُّ|ُّ", s[i].w) and i > 0 and any(x.verb for x in s.w[:i]) else None


class QailFail(Qaida):
    id, cite, src = "qail-fail", "الفاعل هو الاسم المرفوع المذكور قبله فعله", "ajurrumiyya:64"
    ex = "قَالَ لَهُ يُوسُفُ"

    def at(self, s, i):
        r = s[i]
        if (not r.noun or i < 2 or r.fused or r.jarr or r.v != "raf" and r.enc != "ي" or r.joined or not (r.propn or r.al or r.enc or t(NAS, r.b) or t("^ا?بن$|^ابو$", r.b))
                or r.enc == "ي" and not t(QARIB, r.b)):
            return None
        j = qail(s, i)
        return self.say("fail", j) if 0 <= j < i - 1 and not khabar_after(s, i) and "فاعل" not in r.L else None


class FailYa(Qaida):
    id, cite, src = "fail-ya", "الفاعل هو الاسم المرفوع المذكور قبله فعله", "ajurrumiyya:64"
    ex = "جَاءَ صَاحِبِي وَأَبِي"

    def at(self, s, i):
        r, v = s[i], s[i - 1]
        return self.say("failYa", i - 1) if (r.noun and (r.enc == "ي" or "وحذفت النون" in r.L) and not r.fused and not r.jarr and t(QARIB, r.b) and v and v.verb and not v.stop and not v.enc and not v.tr and not naqis(v)
                                             and not Z.qala(v) and "للمجهول" not in v.L and not Z.wears(v) and "فاعل" not in r.L) else None


class QawlMubtada(Qaida):
    id, cite, src = "qawl-mubtada", "المبتدأ هو الاسم المرفوع العاري عن العوامل اللفظية", "ajurrumiyya:76"
    ex = "قَالَ أَمِيرُكُمْ فَقِيرٌ"

    @staticmethod
    def head(s: Sentence, h: int) -> bool:
        x, q, v = s[h], s[h - 1], s[h - 2]
        if (not x or not q or q.stop or not x.noun or not raf(x) or x.stop or t("^اي", x.b) or Z.built(x) or x.joined or not (x.al or x.enc or x.propn) or not khabar_after(s, h)):
            return False
        if Z.qala(q) and v and not v.stop and t("^[وفبلك]?(?:الذي|التي|الذين|اللذان|اللذين|اللتان|اللتين|اللاتي|اللائي|اللواتي|ما)$", v.b):   # the doer inside the relative clause
            return False
        return Z.qala(q) or x.al and not sifa(x) and q.noun and q.v == "raf" and "فاعل" in q.L and bool(v) and Z.qala(v) and not v.stop

    def at(self, s, i):
        p, v = s[i - 1], s[i]
        if self.head(s, i):
            return self.say("mub")
        if v.verb and not v.stop and "وفاعله «" in v.L and self.head(s, i + 1):
            return self.say("verbHid")
        return self.say("khabar", i - 1) if p and not p.stop and self.head(s, i - 1) else None


class WawLahu(Qaida):
    id, cite, src = "waw-lahu", "ويجوز تقديم الخبر على المبتدأ", "mufassal:186"
    ex = "جَارِي عَالِمٌ وَلَهُ أُخْتٌ"

    def at(self, s, i):
        r, p = s[i], s[i - 1]
        ok = (p and not p.stop and r.noun and not r.al and not r.fused and not r.jarr and r.v == "raf" and tan(r) and not r.joined and "خبر" in r.L and "مبتدا" not in r.L
              and t("^[وف](?:ل|عند|في|علي|من|مع|ب)(?:ه|ها|هم|هما|ك|كم|نا|ي)$", p.b) and not any(Z.nasikh(x) for x in s.w[:i]))
        return self.say("mubLateJ", i - 1) if ok else None


class WawMubtada(Qaida):
    id, cite, src = "waw-mubtada", "المبتدأ هو الاسم المرفوع العاري عن العوامل اللفظية", "ajurrumiyya:76"
    ex = "الدِّينَارُ يَرْجِعُ وَالْوَقْتُ لَا يَرْجِعُ"

    @staticmethod
    def coupled(s: Sentence, i: int) -> bool:
        """«عَبْدُهُ وَرَسُولُهُ», «شَعْرُ الْمَيْتَةِ وَعَظْمُهَا طَاهِرٌ»: joined to the noun before it, no new sentence."""
        r, p, q = s[i], s[i - 1], s[i - 2]
        return bool(r.enc) and (p.noun and p.v == "raf" and p.enc == r.enc
                                or p.noun and p.v == "jarr" and not p.jarr and bool(q) and q.noun and q.v == "raf" and not q.stop and not t("(?:^|، )خبر|فاعل", q.L))

    @staticmethod
    def head(s: Sentence, i: int) -> bool:
        r, n, p = s[i], s[i + 1], s[i - 1]
        # «وَالْوَقْتُ»: the lemma's own wāw does not hide the one before the article
        if (not r or not p or p.stop or not r.noun or r.stop or not n or not (r.joined or r.al and t("^[وف]ال", r.b)) or r.v != "raf" or not (r.al or Z.name(r) or r.enc)
                or not t("معطوف|فاعل", r.L) or p.noun and p.v == "raf" and p.al == r.al and (p.al or not t("(?:^|، )خبر", p.L)) or n.b == "نحو" or WawMubtada.coupled(s, i)):
            return False
        if khabar_after(s, i):
            return True
        v = s[i + 2 if t("^(?:لا|لم|لن|قد|ما)$", n.b) and not n.noun else i + 1]
        return bool(v) and v.verb and "مضارع" in v.L and not t("للمجهول|ضمير متصل", v.L) and not t("ون$|ان$", v.b) and not (v.b.startswith("ت") and not r.b.endswith("ه"))

    def at(self, s, i):
        v = s[i]
        if self.head(s, i):
            return self.say("mub")
        return self.say("verbHid") if v.verb and not v.stop and "وفاعله «" in v.L and self.head(s, i + 1) else None


class Risala(Qaida):
    id, cite, src = "risala", "وهو الاسم المنصوب الذي يقع به الفعل", "ajurrumiyya:127"
    ex = "أَرْسَلَ الْوَلَدُ رِسَالَةً"

    def at(self, s, i):
        r = s[i]
        if not r.noun or r.v != "nasb" or "مفعول مطلق" not in r.L or not t("^[^اوي]{2}ا[^اوي]ه$", r.b):
            return None
        for j in range(i - 1, max(-1, i - 5), -1):
            v = s[j]
            if v.stop:
                return None
            if v.verb:
                return self.say("maful", j) if v.tr and not v.enc and t("^ا...$", v.lem) and v.root == r.root else None
        return None


OWN = (SoalJarr, SoalZarf, KamMubtada, MaManMubtada, MaKhabar, NisbiNaat, KanaIsm, InnaMabni, HalLazim, NaatMuthanna, NaatMamnu, NaatJarr, NaatNakira, MafulYa, ZarfQatt, QailFail, FailYa, QawlMubtada,
       WawLahu, WawMubtada, Risala)
