"""The term of a record by its chapter (v376-RUL).

A grammarian writes a chapter ON one thing and speaks in it OF many: in «الاستثناء» he names the badal, the ʿaṭf and the emphasis, and every
one of the statements is still about the exception. :class:`~qissa_core.rule_extractor.recognisers.Term` asked the word nearest the ruling
first and the chapter last, and was right in half of the records read by hand; here the order is turned round:

1. a concept of the chapter that the statement names itself                          via «chapter»
2. a thing the statement DEFINES, or opens on («وأمّا …»), that is no part of the chapter's subject             via «subject»
3. the chapter's own subject                                                         via «section»
4. in a chapter of many subjects («المعرب والمبني», «النكرة والمعرفة») or none         the older order

A feed is read this way by ``"chapter_terms": true``; every other book is read as before.
"""

from __future__ import annotations

import re
from typing import Callable, List, Optional, Tuple

from .recognisers import Recogniser, Statement, Term
from .record import RuleRecord
from .text import norm
from .vocabulary import Vocabulary

#: what a heading is about when its words name a neighbour, or several things: pattern → the concepts, the subject first
HEADS: Tuple[Tuple[str, Tuple[str, ...]], ...] = (
    (r"لم يسم فاعله|لم يسم$|النايب عن الفاعل", ("naib-fail",)),
    (r"علامات الاعراب", ("irab",)),
    (r"ما الحجازيه", ("ma-laysa",)),
    (r"كان واخوات|الافعال الرافعه الاسم", ("kana",)),
    (r"الافعال التي تنصب المبتدا والخبر|القول مجري الظن", ("zann",)),
    (r"(الحروف|الاحرف) المشبهه|الحروف الناصبه الاسم|المشبهه بالفعل|ان واخوات|باب ان$", ("inna",)),
    (r"اعراب الفعل|(نواصب|نصب|ناصب|رفع) (ال)?(فعل )?(ال)?(مضارع|فعل)( |$)|(المضارع|الفعل) (المنصوب|المرفوع)|(حروف|الحروف) (النصب|الناصبه)", ("irab-fil",)),
    (r"يجزم|جواز(م|يم)|عوامل الجزم|جزم (ال)?(فعل|مضارع)|^الجزم |(المضارع|الفعل) المجزوم|(حرفا|حروف|ادوات|اسماء) الشرط|الشرط والجزاء|الجزاء", ("jazm-shart", "law")),
    (r"^(باب |فصل )?(في )?لو( |$)|لولا", ("law", "jazm-shart")),
    (r"لا (التي لنفي|النافيه للجنس)|نفي الجنس|اسم لا|خبر لا", ("la-jins",)),
    (r"ما ولا|(^| )لات( |$)|المشبه(ات|تين|ه)? ب(ليس|لا)|بليس|ما الحجازيه|لا النافيه|ما النافيه", ("ma-laysa",)),
    (r"العوامل الداخله علي المبتدا|نواسخ الابتداء$", ("kana", "inna", "zann")),
    (r"(كاد|ظن|ليت|لعل) واخوات", ()),               # the vocabulary knows them; kept apart from what follows
    (r"^باب لا$|لا العامله عمل ان", ("la-jins",)),
    (r"مصادر الفعل|تصريف الفعل غير", ("masdar", "ism-fail", "ism-maful", "mudari")),
    (r"يركب من الاحوال|تمييز العدد", ("adad",)),
    (r"^اضافه ", ("idafa",)),
    (r"المعتل (العين واللام|العين مع اللام|الفاء واللام|اللام والعين)|اللفيف", ("lafif", "ilal", "qalb", "idgham", "ibdal", "hadhf")),
    (r"المعتل اللام|المعتل العين|المعتل الفاء", ()),
    (r"المعتل", ("ilal", "qalb", "naqis")),
    (r"^المضارع (الثلاثي|الرباعي|من)", ("bab", "mudari")),
    (r"الاخبار بالذي|الذي والالف واللام", ("mawsul", "khabar")),
    (r"(^|› )(وزن|اوزان) ", ("maani", "bab", "wazn")),
    (r"النون الموكده|نون(ا|ي)? الت[اوء]كيد|النون الخفيفه|النون الثقيله", ("nun-tawkid",)),
    (r"الاسم المجموع|^(ال)?جمع (الاسم|الصفه|القله|التكسير|الثلاثي|فعل|فعله)", ("taksir",)),
    (r"^التفسير$|شريطه التفسير|اشتغال", ("ishtighal",)),
    (r"(توابع|تابع) المنادي", ("nida",)),
    (r"^الامر$", ("amr",)),
    (r"^النعت$", ("naat",)),
    (r"الابتداء|المبتدا|والخبر$|الاخبار|خبر المبتدا", ("mubtada", "khabar")),
    (r"مخفوضات|المجرورات من|حروف الجر|حروف الاضافه", ("jarr", "idafa")),
    (r"^(?!.*مناد).*(المجرو[رف] بالاضافه|ياء المتكلم)", ("idafa",)),
    (r"(ابنيه|اوزان|امثله) (ال)?(مصادر|مصدر)", ("masdar", "wazn")),
    (r"(ال)?(ابنيه|بناء|اوزان|امثله) (ال)?(اسم|اسماء|فعل|افعال|ثلاثي|رباعي|خماسي|ماضي)?", ("wazn", "bab", "ziyada")),
    (r"معاني (فعل|فاعل|افعل|تفاعل|تفعل|انفعل|افتعل|استفعل|افعوعل|ابنيه|الابنيه)", ("maani", "bab")),
    (r"قلب الواو|قلب الياء|حذف الواو|حذف الياء|الواو المكسوره|اعلال|ما لا يعل|اعتلت|الواو والياء", ("ilal", "qalb", "hadhf", "ibdal")),
    (r"تخفيف الهمز|تحقيق الهمز|احكام الهمز", ("hamza",)),
    (r"ابدال|البدل من", ("ibdal", "qalb", "ilal")),
    (r"مخارج|صفات الحروف", ("letter",)),
    (r"العله (الاولي|الثانيه|الثالثه|الرابعه|الخامسه|السادسه|السابعه|الثامنه|التاسعه)|موانع (ال)?صرف|العجمه|العدل", ("mamnu",)),
    (r"^(ال)?(جمع|جموع) (الخماسي|الرباعي|الثلاثي|فاعل|افعل|فعلان|ما اخره)|تكسير|باب الاسم المجموع", ("taksir",)),
    (r"الاسم المنسوب|النسب", ("nasab",)),
    (r"ذو الاداه|(حرف|لام|اداه|ال) التعريف|المعرف بال", ("marifa",)),
    (r"كم وك|(^| )كم( |$)|العدد", ("adad", "tamyiz")),
    (r"المشبهه", ("sifa-mushabbaha",)),
    (r"الاصوات", ("asma-afal",)),
    (r"الساكن", ("sakinayn",)),
    (r"^(باب |فصل )?(في )?(ال)?(ضمير|ضماير|مضمر|مضمرات)", ("mudmar",)),
    (r"(ال)?(حروف|حرفا|حرف) (العطف|التصديق|الايجاب|التنبيه|الاستثناء|الخطاب|الصله|التفسير|التقريب|الاستقبال|التحضيض|التعليل|الردع)", ("huruf", "atf", "nida")),
)
#: a chapter that holds many subjects: its name decides nothing
WIDE = re.compile(r"تمييز ما|تقسيم التصريف|المعرب والمبني|الي معرب|النكره والمعرفه|^النكره$|المعرفه واقسام|علامات|انواع الاعراب|المشترك|تعريف الك|اقسام الفعل|^القسم (الاول|الثاني|الثالث|الرابع)( |$)(الاسماء|الافعال|الحروف|المشترك)?$|^ما يعمل عمل|المفعول وانواعه|^المجرورات$|بابي كان وان|^الفعل (الثلاثي|الرباعي)$|^التوابع$|مقدمه|خاتمه|تكمله|^$")
#: a thing said OF a subject, in every chapter; to name it is not to speak about it
ATTRIBUTE = frozenset("tanith hadhf jumla madi mudari sahih amr hamza alif waw ya ta nun letter haraka ziyada marifa amil irab bina kalam muqaddar nafy raf nasb jarr jarrcase jazm ism fil huruf wazn law".split())


#: a heading under a chapter that names its own subject outright, whatever the chapter's is
OWN = r"ما الحجازيه|لا النافيه للجنس|^المضارع (الثلاثي|الرباعي|من)|^اضافه |المشبهات بليس|العامله عمل ليس"


def folded(heading: Optional[str]) -> str:
    return " ".join(norm(re.sub(r"[()\[\]«»:.،]", " ", heading or "")).split())


def subjects(heading: Optional[str], concepts: List, look: Optional[Callable[[str], List]] = None) -> List[str]:
    """The concepts a chapter is about, its subject first; [] where it has many or none."""
    if heading and " › " in heading:             # the chapter's own subject; its heading's only where that is a term by itself («الحال › التمييز») or the chapter names none
        up, own = heading.split(" › ", 1)
        if not look:
            return []
        first, below = subjects(up, look(up)), [c for c in look(own) if c.weight >= 2]
        o = folded(own)
        if WIDE.search(o):
            return []                            # «علامات الاسم» under «الكلام»: one statement for each sign
        if re.search(OWN, o):
            return subjects(own, look(own)) or first
        if below and (len(own.split()) <= 2 and not own.startswith("حكم") and below[0].id not in ATTRIBUTE or not first):
            return subjects(own, below) or first
        return first or ([] if WIDE.search(folded(up)) else [c.id for c in look(up) if c.weight >= 2][:1])
    h = folded(heading)
    h = re.sub("^التوابع (?=ال)", "", h)          # «التوابع النعت»: the bāb, then the one of it
    named = [c.id for c in concepts if c.weight >= 2]
    for pat, ids in HEADS:
        if re.search(pat, h):
            return list(ids) or named[:1]
    if WIDE.search(h) and not re.search("علامات القلب", h):
        return []
    if named:
        return named if re.search(r" و(?=ال|ما )", h) else named[:1]      # «المبتدأ والخبر» are two subjects, «تأكيد المضمر» is one
    return [c.id for c in concepts if c.weight == 1]


#: «والمعرفة خمسة أشياء», «والنكرة كلّ اسم …»: what stands before the count is what the statement is about
COUNT = re.compile("^(قسمان|ثلاثه|اربعه|خمسه|سته|سبعه|ثمانيه|تسعه|عشره|نوعان|ضربان|كل)$")


class ChapterTerm(Term):
    """The chapter first, the word by the ruling after it."""

    def __init__(self, concepts: Optional[dict] = None, look: Optional[Callable[[str], List]] = None) -> None:
        self.concepts = concepts or {}
        self.look = look

    def read(self, s: Statement, r: RuleRecord) -> None:
        super().read(s, r)
        about = subjects(r.section, s.section, self.look)
        if not about:
            return
        own = [m for m in s.mentions if s.own(m.at) or s.in_quote[m.at]]
        said = next((m for a in about for m in own if m.concept.id == a), None)
        opens = "definition" in r.kinds or bool(own) and bool(own[0].at) and s.f.toks[own[0].at - 1].n in ("واما", "اما", "فاما")
        counted = bool(own) and own[0].at <= 1 and own[0].to < len(s.f.toks) and bool(COUNT.match(s.f.toks[own[0].to].n))
        head = own[0] if own and own[0].at <= 2 and (opens and own[0].concept.weight >= 2 and own[0].concept.id not in ATTRIBUTE or counted) and about[0] != "naib-fail" else None
        if said is not None and (head is None or head is said or head.concept.id in about):
            r.term = {"id": said.concept.id, "ar": s.f.cut(said.at, said.to), "via": "chapter"}
            r.science = said.concept.sci
        elif head is not None:
            r.term = {"id": head.concept.id, "ar": s.f.cut(head.at, head.to), "via": "subject"}
            r.science = head.concept.sci
        else:
            c = next((c for c in s.section if c.id == about[0]), None) or self.concepts.get(about[0])
            r.term = {"id": about[0], "ar": r.section or "", "via": "section"}
            r.science = c.sci if c else r.science
        r.topics = list(dict.fromkeys([r.term["id"]] + [t for t in r.topics]))



def by_chapter(recognisers: List[Recogniser], voc: Vocabulary) -> List[Recogniser]:
    """The same recognisers with the term asked of the chapter."""
    return [ChapterTerm(voc.concepts, voc.of) if type(q) is Term else q for q in recognisers]
