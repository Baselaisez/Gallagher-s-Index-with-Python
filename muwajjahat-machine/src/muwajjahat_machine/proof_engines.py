"""Formal Proof Engines: Burhān al-Khulf (Reductio ad Absurdum) and Qiyās al-Musāwāt.

Grounded in Burhān-ı Gelenbevî (pp. 472–474 for Musāwāt / Muqaddima Ajnabiyya; p. 610 for Khulf).
"""

from __future__ import annotations

from .immediate import ImmediateInferenceEngine
from .propositions import DisjunctiveProposition, Form, Proposition
from .syllogism import Figure, LogicSchool, QiyasEngine, Syllogism


class KhulfProver:
    """Constructs a formal step-by-step Burhān al-Khulf (Reductio ad Absurdum) proof."""

    def __init__(self, school: LogicSchool | str = LogicSchool.SHAMSIYYA_GELENBEVI) -> None:
        self.engine = QiyasEngine(school=school)
        self.imm = ImmediateInferenceEngine(school=self.engine.school.value)

    def prove_by_khulf(self, syl: Syllogism) -> dict:
        res = self.engine.evaluate(syl)
        if not res.is_productive or res.conclusion is None:
            return {
                "is_productive": False,
                "syllogism": res.as_dict(),
                "khulf_steps": [],
                "reason": {
                    "ar": "القياس عقيم فلا ينهض عليه برهان الخلف.",
                    "tr": "Kıyâs akîm olduğundan burhân-ı hulf kurulamaz.",
                    "en": "Syllogism is formally sterile; no Khulf reductio exists.",
                },
            }

        conc = res.conclusion
        neg_res = self.imm.contradict(conc)
        contra = neg_res.contradictory
        is_disj = isinstance(contra, DisjunctiveProposition)
        assumed = contra.left if is_disj else contra

        # Construct explicit reduction contradiction depending on Figure
        if syl.figure == Figure.FIRST:
            # Assume ¬(S-P) alongside Minor(S-M) or Major(M-P)
            retained = syl.major
            absurd_target = syl.minor
            aux_desc_en = (
                f"Combine Minor ({syl.minor.render('en')}) with assumed contradictory ({assumed.render('en')}) "
                f"in Figure 3 (via ʿaks al-ṣughrā), yielding an assertion incompatible with Major ({retained.render('en')})."
            )
            aux_desc_tr = (
                f"Suğrâ ({syl.minor.render('tr')}) ile mefrûz nakîz ({assumed.render('tr')}) Şekl-i Sâlis'te terkîb edilerek "
                f"Kübrâya ({retained.render('tr')}) münâfî netîce verir."
            )
            aux_desc_ar = (
                f"بضم الصغرى ({syl.minor.render('ar')}) إلى نقيض النتيجة ({assumed.render('ar')}) في الشكل الثالث "
                f"يلزم ما ينافي الكبرى ({retained.render('ar')})."
            )
        elif syl.figure == Figure.SECOND:
            # Combine assumed(S-P) with Major(P-M) in Figure 1 -> contradicts Minor(S-M)
            retained = syl.major
            absurd_target = syl.minor
            f1_contra = self.engine.evaluate(Syllogism(Figure.FIRST, assumed, retained))
            derived_txt = f1_contra.conclusion.render("en") if f1_contra.conclusion else f"contradiction to {absurd_target.render('en')}"
            aux_desc_en = (
                f"Combine assumed contradictory ({assumed.render('en')}) with Major ({retained.render('en')}) "
                f"in Figure 1, deriving ({derived_txt}), which directly contradicts Minor ({absurd_target.render('en')})."
            )
            aux_desc_tr = (
                f"Mefrûz nakîz ({assumed.render('tr')}) ile Kübrâ ({retained.render('tr')}) Şekl-i Evvel'de terkîb edilince "
                f"Suğrâya ({absurd_target.render('tr')}) muhâlif netîce çıkar."
            )
            aux_desc_ar = (
                f"بضم نقيض النتيجة ({assumed.render('ar')}) إلى الكبرى ({retained.render('ar')}) في الشكل الأول "
                f"يلزم نقيض الصغرى ({absurd_target.render('ar')})."
            )
        elif syl.figure == Figure.THIRD:
            # Combine Minor(M-S) with assumed(S-P) in Figure 1 -> contradicts Major(M-P)
            retained = syl.minor
            absurd_target = syl.major
            aux_desc_en = (
                f"Combine Minor ({retained.render('en')}) with assumed contradictory ({assumed.render('en')}) "
                f"(after conversion if needed) in Figure 1, contradicting Major ({absurd_target.render('en')})."
            )
            aux_desc_tr = (
                f"Suğrâ ({retained.render('tr')}) ile mefrûz nakîz ({assumed.render('tr')}) Şekl-i Evvel'e ircâ edilerek "
                f"Kübrânın ({absurd_target.render('tr')}) nakîzini intâc eder."
            )
            aux_desc_ar = (
                f"بضم الصغرى ({retained.render('ar')}) إلى نقيض النتيجة ({assumed.render('ar')}) في الشكل الأول "
                f"يلزم ما يناقض الكبرى ({absurd_target.render('ar')})."
            )
        else:
            # Figure 4: combine assumed(S-P) with Major(P-M) -> contradicts Minor(M-S)
            retained = syl.major
            absurd_target = syl.minor
            aux_desc_en = (
                f"Combine assumed contradictory ({assumed.render('en')}) with Major ({retained.render('en')}) "
                f"in Figure 1, deriving an S–M assertion incompatible with Minor ({absurd_target.render('en')})."
            )
            aux_desc_tr = (
                f"Mefrûz nakîz ({assumed.render('tr')}) ile Kübrâ ({retained.render('tr')}) Şekl-i Evvel'de terkîb edilerek "
                f"Suğrâya ({absurd_target.render('tr')}) münâfî netîce çıkar."
            )
            aux_desc_ar = (
                f"بضم نقيض النتيجة ({assumed.render('ar')}) إلى الكبرى ({retained.render('ar')}) في الشكل الأول "
                f"يلزم ما يناقض الصغرى ({absurd_target.render('ar')})."
            )

        steps = [
            {
                "step": 1,
                "phase": "suppose_false",
                "en": f"Suppose the target conclusion {conc.render('en')} were false.",
                "tr": f"Matlûb olan {conc.render('tr')} kaziyyesinin kâzib olduğunu farz edelim.",
                "ar": f"لو كذبت النتيجة المطلوبة: {conc.render('ar')}.",
            },
            {
                "step": 2,
                "phase": "take_contradictory",
                "en": f"By Tanāquḍ, its contradictory holds: {contra.render('en')}.",
                "tr": f"Tenâkuz kâidesiyle nakîzi sâdık olur: {contra.render('tr')}.",
                "ar": f"لصدق نقيضها بحكم التناقض: {contra.render('ar')}.",
            },
            {
                "step": 3,
                "phase": "derive_absurdity",
                "en": aux_desc_en,
                "tr": aux_desc_tr,
                "ar": aux_desc_ar,
            },
            {
                "step": 4,
                "phase": "conclude_truth",
                "en": f"Contradicting a true premise is absurd (muḥāl); therefore {conc.render('en')} is necessarily true.",
                "tr": f"Sâdık mukaddimeye muhâlefet muhâl olduğundan {conc.render('tr')} bil-zarûre sâdıktır.",
                "ar": f"وهذا محال لمخالفته المقدمة الصادقة، فثبت صدق: {conc.render('ar')}.",
            },
        ]

        return {
            "is_productive": True,
            "conclusion": conc.as_dict(),
            "contradictory": contra.as_dict(),
            "khulf_steps": steps,
        }


_TRANSITIVE_RELATIONS: dict[str, dict[str, str]] = {
    "equals": {
        "ar": "مساوٍ لـ",
        "tr": "müsâvîdir",
        "en": "is equal to",
        "axiom_ar": "كل مساوٍ لمساوٍ لشيء فهو مساوٍ لذلك الشيء",
        "axiom_tr": "Bir şeye müsâvî olanın müsâvîsi o şeye müsâvîdir",
        "axiom_en": "Whatever is equal to something equal to C is equal to C",
    },
    "greater_than": {
        "ar": "أعظم من",
        "tr": "büyüktür",
        "en": "is greater than",
        "axiom_ar": "الأكبر من الأكبر من شيء أكبر من ذلك الشيء",
        "axiom_tr": "Bir şeyden büyük olandan büyük olan, o şeyden büyüktür",
        "axiom_en": "Whatever is greater than something greater than C is greater than C",
    },
    "less_than": {
        "ar": "أصغر من",
        "tr": "küçüktür",
        "en": "is less than",
        "axiom_ar": "الأصغر من الأصغر من شيء أصغر من ذلك الشيء",
        "axiom_tr": "Bir şeyden küçük olandan küçük olan, o şeyden küçüktür",
        "axiom_en": "Whatever is less than something less than C is less than C",
    },
    "part_of": {
        "ar": "جزء من",
        "tr": "cüz'üdür",
        "en": "is part of",
        "axiom_ar": "جزء الجزء جزء بالذات",
        "axiom_tr": "Cüz'ün cüz'ü küllün cüz'üdür",
        "axiom_en": "A part of a part of C is a part of C",
    },
    "cause_of": {
        "ar": "علة لـ",
        "tr": "illetidir",
        "en": "is a cause of",
        "axiom_ar": "علة العلة علة بالعرض/بالواسطة",
        "axiom_tr": "İlletin illeti ma‘lûlün illetidir",
        "axiom_en": "A cause of a cause of C is a cause of C",
    },
    "subset_of": {
        "ar": "مندرج تحت",
        "tr": "mündericdir",
        "en": "is included in",
        "axiom_ar": "المندرج تحت المندرج تحت شيء مندرج تحته",
        "axiom_tr": "Mündericin münderic olduğu şey altında mündericdir",
        "axiom_en": "What is included in a subset of C is included in C",
    },
}

_NON_TRANSITIVE_RELATIONS: dict[str, dict[str, str]] = {
    "not_equals": {"ar": "مباين / غير مساوٍ لـ", "tr": "müsâvî değildir", "en": "is not equal to"},
    "half_of": {"ar": "نصف لـ", "tr": "yarısıdır", "en": "is half of"},
    "friend_of": {"ar": "صديق لـ", "tr": "dostudur", "en": "is friend of"},
}


class MusawatEngine:
    """Evaluates Qiyās al-Musāwāt (relational syllogisms requiring a Muqaddima Ajnabiyya)."""

    def evaluate(self, a: str, b: str, c: str, relation: str = "equals") -> dict:
        if relation in _TRANSITIVE_RELATIONS:
            meta = _TRANSITIVE_RELATIONS[relation]
            return {
                "is_productive": True,
                "relation": relation,
                "minor": f"{a} {meta['en']} {b}",
                "major": f"{b} {meta['en']} {c}",
                "muqaddima_ajnabiyya": {
                    "ar": meta["axiom_ar"],
                    "tr": meta["axiom_tr"],
                    "en": meta["axiom_en"],
                },
                "conclusion": {
                    "ar": f"{a} {meta['ar']} {c}",
                    "tr": f"{a}, {c}'ye {meta['tr']}",
                    "en": f"{a} {meta['en']} {c}",
                },
                "explanation": {
                    "ar": "قياس المساواة ينتج بواسطة المقدمة الأجنبية الصادقة الدالة على التعدي.",
                    "tr": "Kıyâs-ı müsâvât, sâdık olan mukaddime-i ecnebiyye vâsıtasıyla netîce verir (Gelenbevî s. 472).",
                    "en": "Qiyās al-Musāwāt succeeds via the true external bridge premise (muqaddima ajnabiyya, Gelenbevî p. 472).",
                },
            }

        meta = _NON_TRANSITIVE_RELATIONS.get(
            relation, {"ar": relation, "tr": relation, "en": relation}
        )
        return {
            "is_productive": False,
            "relation": relation,
            "minor": f"{a} {meta['en']} {b}",
            "major": f"{b} {meta['en']} {c}",
            "muqaddima_ajnabiyya": None,
            "conclusion": None,
            "explanation": {
                "ar": "المقدمة الأجنبية هنا كاذبة لعدم تعدي هذه النسبة، فلا ينتج قياس المساواة.",
                "tr": "Bu nispet müte‘addî olmadığından mukaddime-i ecnebiyye kâzibdir; kıyâs akîmdir.",
                "en": f"Sterile: relation '{relation}' is non-transitive, so the required muqaddima ajnabiyya is false.",
            },
        }
