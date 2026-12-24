"""What is no rule though it holds a ruling word (v376-RUL): the author's argument.

A book says «يجوز» and «الأصل» in its rules and in its proofs of them.  Six shapes were found in the records read by hand; each is a class:

* :class:`Pointer`   «وقد تقدّم», «وقد ذكرنا», «فهذا جميع ما …»: it points at the text, and rules nothing;
* :class:`Headless`  it opens on a pronoun or a deixis whose thing stands in the sentence before («وهو الأكثر», «وهذا أولى من …»), or on the gloss «أي»;
* :class:`Proof`     «فدلّ ذلك», «ألا ترى», «ولو كان … لما»: the ruling is a step of a proof;
* :class:`Glossary`  a list of verbs with their meanings;
* :class:`Bare`      nothing but a verb and its witness, the subject left in the sentence before («أُبدل … من …»).

A feed is read this way by ``"strict_rules": true``.  What it is worth, measured (research/rule-extractor/evaluation-rul376.json): the shapes were read off
al-Mumtiʿ, al-Mufaṣṣal and Awḍaḥ and clean those (74 → 92 of 100 in al-Mumtiʿ); in a book they were not read off (Sharḥ al-Kāfiya al-Shāfiya) they
touch two statements in a hundred and leave the precision where it was.
"""

from __future__ import annotations

import re
from typing import List, Optional

from .recognisers import Recogniser, Statement
from .record import RuleRecord

#: a statement that carries one of these is a rule whatever it opens on
STATED = re.compile(r"(^| )(كل|حكم(ه|ها)?|شرط(ه|ها)?|يشترط|لا يكون|اعلم ان|القياس ان|الاصل ان|الاصل في|ضابط\w*|والقاعده)( |$)")


class Shape:
    """One shape of argument: why, or None."""

    why = ""
    rx: re.Pattern = re.compile("$^")

    def test(self, n: str, words: List[str], r: RuleRecord) -> bool:
        return bool(self.rx.search(n))


class Pointer(Shape):
    why = "it points at another place of the book"
    rx = re.compile(r"^(ف|و)?(قد|كما)? ?(تقدم|ذكرنا|نبهت|اشرت|بينته|ذكرت|بينا|بينت|مضي|سبق|سياتي|سيذكر|ياتي) (ذكر|احكام|بيان|حكم|من اي|في|الكلام|شرح|القول|الي هذا|حكم ما)|^(ف|و)?هذ(ا|ه) (ايضا )?(جميع|جمله|امور|حكم|احكام|بيان|ما ذكر)|لما تقدم ?$|(^| )(ما|فقد|قد) تقدم(ت)? (ذكر[^ ]*|هناك)")


class Headless(Shape):
    why = "its subject is in the sentence before"
    rx = re.compile(r"^(ف|و)?(هو|هي|هذا|هذه|ذلك|هما|هم) (ال)?(اكثر|اولي|اقل|احسن|اجود|اقيس|اصح|ضعيف|شاذ|قليل|كثير|القياس|الصحيح|الاصل|بعيد|فاسد|خطا|باطل|نادر|المشهور|الاظهر)( |$)|^(و|ف)?اي (?!ان |اذا )|^(و|ف)?(انما )?(يلزمه?|تلزم|لم يجي|لم يات|لم تات|لم ترد|لم يرد)( |$)|^(ف|و)?ب?(خلاف|كذلك|مثله|نحوه) (نحو )?[^ ]+( [^ ]+){0,2}$|^(بل|حتي|لكونها|لكونه) ")

    def test(self, n: str, words: List[str], r: RuleRecord) -> bool:
        return bool(self.rx.search(n)) and not re.search(r"^[^ ]+ [^ ]+ (اذا|ان|في|من كل) | فان(ه|ها|هما|هم) ", n) and len(words) <= (40 if words[0].lstrip("وف") == "اي" else 26)


class Proof(Shape):
    why = "a step of a proof"
    rx = re.compile(r"^(ف|و)?(دل|يدل|يدلك|استدل) (ذلك |علي ذلك |علي )|^(ف|و)?مما (يبين|يدل|يقوي)|^(ف|و)?(كانهم|كانه) ([^ ]+ ){1,22}[^ ]+$|^و?لو (كان|كانت|كانتا|كانا|لم|قلت|جعل|بني)[^ ]*( [^ ]+){0,12} (لما|لكان|لكنت|لوجب|لجاز)|^الا تري |^(ف|و)?اما (ما ذهب|قول|استدلال|زعم|احتجاج)|^(ف|و)?(امتنعوا|استوحشوا|خصوا|عدلوا|ارادوا) |^(ف|و)?(لما|حيث) (خفي|راي|كره|ارا?د) |فان قال قائل|في نهايه الفساد|^(ف|و)?(التقدير|المعني|الاصل) [^ ]+ [^ ]+( [^ ]+)?$|(ف|و)?الاحري ان ")


class Bare(Shape):
    why = "a verb and its witness: the subject stands before"
    rx = re.compile(r"^(قلبت|ابدل|ابدلت|حذفت|حذف|وجب|ادغمت|زيدت|ان كان|وذلك اذا كان)( |$)|^(و|ف)?(يجوز العكس|جاز في الباقي)( |$)|^(كقوله|كقولك|في قولك|في قوله) ")

    def test(self, n: str, words: List[str], r: RuleRecord) -> bool:
        return bool(self.rx.search(n)) and len(words) <= (40 if "قول" in words[0] + words[1] else 16) and not re.search(r" (في|من|علي) (ال|كل)", n)


class OnlyNames(Shape):
    """A bare list («وهي: التاء والثاء …»), a heading, or the count that opens it: no ruling, no definition."""

    why = "a list or a heading, its ruling stands before"
    rx = re.compile(r"^(و|ف)?(هي|هو|منها|منه|حكم|فتقول|تقول)( |$)")

    def test(self, n: str, words: List[str], r: RuleRecord) -> bool:
        return bool(self.rx.search(n)) and not re.search(r"(^| )(قسم\w*|اقسام|نوع\w*|انواع|اضرب|ضرب\w*|ثلاث\w*|اربع\w*|خمس\w*|ست\w*|سبع\w*|ثمان\w*|عشر\w*)( |$)", n) and (not r.rulings and len(words) <= 24 and "definition" not in r.kinds or len(words) <= 5)


class Glossary(Shape):
    """«وعمده: أقامه، وله: قصده، وقصد في أمره: اعتدل»: a ṣarf book's list of verbs with their meanings; a ruling word there is a gloss."""

    why = "a list of glossed words"

    def test(self, n: str, words: List[str], r: RuleRecord) -> bool:
        return len(re.findall(r"[^\s،]{2,}(?: [^\s،:]{1,8}){0,2}\s?: [^\s،:]{2,}(?: [^\s،:]+){0,3}\s?[،؛.]", re.sub("[\u064b-\u0652]", "", r.ar))) >= 3 and "definition" not in r.kinds and not re.search(r"[\"{﴿«]|نحو|قسم|قسام|باب ", r.ar)


SHAPES = (Pointer(), Headless(), Proof(), Bare(), OnlyNames(), Glossary())


class Argument(Recogniser):
    """Asked last: a record of one of the shapes goes back to «raw», with its reason."""

    def reason(self, s: Statement, r: RuleRecord) -> Optional[str]:
        w = [t.n for t in s.f.toks]
        n = " ".join(w)
        if not w or STATED.search(n):
            return None
        return next((q.why for q in SHAPES if q.test(n, w, r)), None)

    def read(self, s: Statement, r: RuleRecord) -> None:
        if r.is_rule:
            why = self.reason(s, r)
            if why:
                r.kind, r.kinds, r.why_raw = "raw", [], why
