"""Immediate Inferences Engine: Tanāquḍ (Contradiction), ʿAks Mustawī (Simple Conversion),
and ʿAks al-Naqīḍ (Contraposition - both Qudamāʾ and Mutaʾakhkhirīn schools).
"""

from __future__ import annotations

from dataclasses import dataclass

from .modalities import ModalityKind, get_modality
from .propositions import DisjunctiveProposition, Form, Proposition


@dataclass(frozen=True, slots=True)
class ContradictionResult:
    source: Proposition
    contradictory: Proposition | DisjunctiveProposition
    rule_ar: str
    rule_tr: str
    rule_en: str

    def as_dict(self) -> dict:
        return {
            "source": self.source.as_dict(),
            "contradictory": self.contradictory.as_dict(),
            "rule": {"ar": self.rule_ar, "tr": self.rule_tr, "en": self.rule_en},
        }


@dataclass(frozen=True, slots=True)
class ConversionResult:
    source: Proposition
    converts: bool
    converse: Proposition | None
    operation: str
    rule_ar: str
    rule_tr: str
    rule_en: str

    def as_dict(self) -> dict:
        return {
            "source": self.source.as_dict(),
            "converts": self.converts,
            "converse": self.converse.as_dict() if self.converse else None,
            "operation": self.operation,
            "rule": {"ar": self.rule_ar, "tr": self.rule_tr, "en": self.rule_en},
        }


# Exact Tanāquḍ dual map for simple & auxiliary modalities (involution: dual[dual[m]] == m)
_TANAQUD_SIMPLE_DUALS: dict[str, str] = {
    "daruriyya_mutlaqa": "mumkina_amma",
    "mumkina_amma": "daruriyya_mutlaqa",
    "daima_mutlaqa": "mutlaqa_amma",
    "mutlaqa_amma": "daima_mutlaqa",
    "mashruta_amma": "hiniyya_mumkina",
    "hiniyya_mumkina": "mashruta_amma",
    "urfiyya_amma": "hiniyya_mutlaqa",
    "hiniyya_mutlaqa": "urfiyya_amma",
    "waqtiyya_mutlaqa": "waqtiyya_mumkina",
    "waqtiyya_mumkina": "waqtiyya_mutlaqa",
    "muntashira_mutlaqa": "daima_mumkina",
    "daima_mumkina": "muntashira_mutlaqa",
}


# Exact ʿAks Mustawī (Simple Conversion) table:
# (modality_id, Form) -> (target_Form, target_modality_id) or None if non-convertible (lā tanʿakis)
_AKS_MUSTAWI_TABLE: dict[tuple[str, Form], tuple[Form, str] | None] = {}

# "By necessity no S is P": does it convert to a necessary or only to a perpetual negative?
# * Subject taken as actually S: only the perpetual converse follows (independent_check gives
#   a countermodel to the necessary one). Used for the later school.
# * Subject taken as possibly S (the reading reported of al-Fārābī): it converts as itself.
# * "Converts as itself" is also reported of Avicenna and Fakhr al-Rāzī (Ibn ʿArafa, Mukhtaṣar,
#   Shamela p. 8; see witnesses.py), so the qudamāʾ column keeps it, and the
#   independent audit reports it as unsound on the actual reading rather than hiding it.
NECESSARY_E_CONVERSE: dict[str, str] = {
    "shamsiyya_gelenbevi": "daima_mutlaqa",
    "qudama": "daruriyya_mutlaqa",
    "farabi_imkan": "daruriyya_mutlaqa",
}

def _populate_aks_mustawi() -> None:
    # 1. Affirmative propositions (A and I)
    # Per Shamsiyya / Taḥrīr / Burhān-ı Gelenbevî:
    # - D1 (daruriyya_mutlaqa), D2 (daima_mutlaqa), W1 (mashruta_amma), W2 (urfiyya_amma) -> I with hiniyya_mutlaqa
    #   (Note: D1 & D2 also entail I with mutlaqa_amma, and in Shamsiyya the exact converse of D1/D2/W1/W2 is hiniyya_mutlaqa;
    #    D1 & D2's sharpest dhātī converse in mutlaqa_amma is valid too, and hiniyya_mutlaqa entails mutlaqa_amma.)
    #   Wait: For A/I of daruriyya_mutlaqa and daima_mutlaqa, Shamsiyya explicitly states:
    #   "الضرورية والدائمة والمشروطة والعرفية العامتين تنعكس موجباتها حينية مطلقة" (their affirmatives convert to ḥīniyya muṭlaqa,
    #   or mutlaqa_amma for D1/D2 when no wasf is needed — actually wait: let's check! If S is P necessarily, some P is S WHILE it is P?
    #   Yes! Because when x is S, x is P, so at that time P is S, which is literally ḥīniyya muṭlaqa with P as wasf!
    #   And for Mutlaqa Amma / Waqtiyya Mutlaqa / Muntashira Mutlaqa / Wujudiyya La-Daruriyya / Wujudiyya La-Daima / Waqtiyya / Muntashira -> I with mutlaqa_amma.
    #   For Mashruta Khassa / Urfiyya Khassa -> I with hiniyya_la_daima (note: only for A/I? Wait: in Shamsiyya, A/I of Mashruta Khassa & Urfiyya Khassa convert to hiniyya_la_daima!)
    #   For Mumkina Amma & Mumkina Khassa -> Non-convertible (lā tanʿakis)!
    for f in (Form.A, Form.I):
        # hiniyya_la_daima keeps only its base: "not always" is said of S and does not carry over to P.
        for m in ("daruriyya_mutlaqa", "daima_mutlaqa", "mashruta_amma", "urfiyya_amma", "hiniyya_mutlaqa",
                  "hiniyya_la_daima"):
            _AKS_MUSTAWI_TABLE[(m, f)] = (Form.I, "hiniyya_mutlaqa")
        for m in ("mashruta_khassa", "urfiyya_khassa"):
            _AKS_MUSTAWI_TABLE[(m, f)] = (Form.I, "hiniyya_la_daima")
        for m in (
            "mutlaqa_amma",
            "waqtiyya_mutlaqa",
            "muntashira_mutlaqa",
            "wujudiyya_la_daruriyya",
            "wujudiyya_la_daima",
            "waqtiyya",
            "muntashira",
        ):
            _AKS_MUSTAWI_TABLE[(m, f)] = (Form.I, "mutlaqa_amma")
        for m in ("mumkina_amma", "mumkina_khassa", "hiniyya_mumkina", "waqtiyya_mumkina", "daima_mumkina"):
            _AKS_MUSTAWI_TABLE[(m, f)] = None

    # 2. Universal Negative propositions (E)
    # Disputed: see NECESSARY_E_CONVERSE. The table holds the position of the default school.
    _AKS_MUSTAWI_TABLE[("daruriyya_mutlaqa", Form.E)] = (Form.E, "daima_mutlaqa")
    _AKS_MUSTAWI_TABLE[("daima_mutlaqa", Form.E)] = (Form.E, "daima_mutlaqa")
    _AKS_MUSTAWI_TABLE[("mashruta_amma", Form.E)] = (Form.E, "urfiyya_amma")
    _AKS_MUSTAWI_TABLE[("urfiyya_amma", Form.E)] = (Form.E, "urfiyya_amma")
    _AKS_MUSTAWI_TABLE[("mashruta_khassa", Form.E)] = (Form.E, "urfiyya_la_daima_fil_bad")
    _AKS_MUSTAWI_TABLE[("urfiyya_khassa", Form.E)] = (Form.E, "urfiyya_la_daima_fil_bad")
    _AKS_MUSTAWI_TABLE[("urfiyya_la_daima_fil_bad", Form.E)] = (Form.E, "urfiyya_amma")
    for m in (
        "mutlaqa_amma",
        "mumkina_amma",
        "waqtiyya_mutlaqa",
        "muntashira_mutlaqa",
        "wujudiyya_la_daruriyya",
        "wujudiyya_la_daima",
        "waqtiyya",
        "muntashira",
        "mumkina_khassa",
        "hiniyya_mutlaqa",
        "hiniyya_mumkina",
        "hiniyya_la_daima",
        "waqtiyya_mumkina",
        "daima_mumkina",
    ):
        _AKS_MUSTAWI_TABLE[(m, Form.E)] = None

    # 3. Particular Negative propositions (O)
    # Only Mashrūṭa Khāṣṣa and ʿUrfiyya Khāṣṣa convert (to ʿUrfiyya Khāṣṣa O)!
    for m in (
        "daruriyya_mutlaqa",
        "daima_mutlaqa",
        "mashruta_amma",
        "urfiyya_amma",
        "mutlaqa_amma",
        "mumkina_amma",
        "waqtiyya_mutlaqa",
        "muntashira_mutlaqa",
        "wujudiyya_la_daruriyya",
        "wujudiyya_la_daima",
        "waqtiyya",
        "muntashira",
        "mumkina_khassa",
        "hiniyya_mutlaqa",
        "hiniyya_mumkina",
        "hiniyya_la_daima",
        "waqtiyya_mumkina",
        "daima_mumkina",
        "urfiyya_la_daima_fil_bad",
    ):
        _AKS_MUSTAWI_TABLE[(m, Form.O)] = None
    _AKS_MUSTAWI_TABLE[("mashruta_khassa", Form.O)] = (Form.O, "urfiyya_khassa")
    _AKS_MUSTAWI_TABLE[("urfiyya_khassa", Form.O)] = (Form.O, "urfiyya_khassa")


_populate_aks_mustawi()


# Two further differences between the schools:
# * al-Fārābī's possible subject. If "S" means whatever can be S, then "some S is P" only shows that
#   something P *can* be S, so an affirmative converts to a possible proposition and no more. This is
#   computed (independent_check, on both readings of the mashrūṭa), not quoted from al-Fārābī. The four
#   descriptional modes are left as they were: there the answer depends on how the description is read.
# * The earliest logicians did not convert the particular negative of the two khāṣṣas (Ibn ʿArafa,
#   Mukhtaṣar, Shamela p. 9), which is why the qudamāʾ column lacks the three later Figure 4 moods.
_NOT_DESCRIPTIONAL = (
    "daruriyya_mutlaqa", "daima_mutlaqa", "waqtiyya_mutlaqa", "muntashira_mutlaqa", "mutlaqa_amma", "mumkina_amma",
    "wujudiyya_la_daruriyya", "wujudiyya_la_daima", "waqtiyya", "muntashira", "mumkina_khassa",
)
SCHOOL_CONVERSES: dict[tuple[str, str, Form], tuple[Form, str] | None] = {
    **{("farabi_imkan", m, f): (Form.I, "mumkina_amma") for m in _NOT_DESCRIPTIONAL for f in (Form.A, Form.I)},
    **{("qudama", m, Form.O): None for m in ("mashruta_khassa", "urfiyya_khassa")},
}

# Exact ʿAks al-Naqīḍ Table (Mutaʾakhkhirīn / Mukhālif: S is P -> non-P is not S;
# and Qudamāʾ / Muwāfiq: S is P -> non-P is non-S).
# Note: In Shamsiyya / Taḥrīr / Gelenbevî, the ʿAks al-Naqīḍ Mukhālif rules mirror the
# negation-flipped ʿAks Mustawī rules:
#   - Universal Affirmative (A) behaves like E under quality-flip:
#     * D1 -> E(non-P, S) [daima_mutlaqa; as-itself in the schools of NECESSARY_E_CONVERSE]
#     * D2 -> E(non-P, S) [daima_mutlaqa]
#     * W1, W2 -> E(non-P, S) [urfiyya_amma]
#     * C1, C2 -> E(non-P, S) [urfiyya_la_daima_fil_bad]
#     * Others -> do NOT convert!
#   - Particular Affirmative (I) behaves like O under quality-flip:
#     * C1, C2 -> O(non-P, S) [urfiyya_khassa]
#     * Others -> do NOT convert!
#   - Universal Negative (E) & Particular Negative (O) behave like A & I under quality-flip:
#     * D1, D2, W1, W2 -> I(non-P, S) [hiniyya_mutlaqa]
#     * C1, C2 -> I(non-P, S) [hiniyya_la_daima]
#     * A1, T1, T2, C3, C4, C5, C6 -> I(non-P, S) [mutlaqa_amma]
#     * M1, C7 -> do NOT convert!
_AKS_NAQID_MUKHALIF_TABLE: dict[tuple[str, Form], tuple[Form, str] | None] = {}
_AKS_NAQID_MUWAFIQ_TABLE: dict[tuple[str, Form], tuple[Form, str] | None] = {}


def _populate_aks_naqid() -> None:
    for (mod_id, form), res in _AKS_MUSTAWI_TABLE.items():
        # Quality-flipped lookup for Muta'akhkhirin (mukhālif)
        # Because S is P (A/I) <=> S is not non-P (E/O), converting E/O yields E/O(non-P, S)
        # and S is not P (E/O) <=> S is non-P (A/I), converting A/I yields I(non-P, S).
        flipped_form = form.flip_quality()
        mirrored = _AKS_MUSTAWI_TABLE.get((mod_id, flipped_form))
        if mirrored is None:
            _AKS_NAQID_MUKHALIF_TABLE[(mod_id, form)] = None
            _AKS_NAQID_MUWAFIQ_TABLE[(mod_id, form)] = None
        else:
            target_form, target_mod = mirrored
            _AKS_NAQID_MUKHALIF_TABLE[(mod_id, form)] = (target_form, target_mod)
            # In Qudamāʾ (muwāfiq), non-P is non-S has the opposite quality of non-P is not S
            _AKS_NAQID_MUWAFIQ_TABLE[(mod_id, form)] = (target_form.flip_quality(), target_mod)


_populate_aks_naqid()


class ImmediateInferenceEngine:
    """Computes Tanāquḍ, ʿAks Mustawī, and ʿAks al-Naqīḍ across all 15 modalities.

    `school` settles the conversions the schools dispute (NECESSARY_E_CONVERSE, SCHOOL_CONVERSES).
    """

    def __init__(self, school: str = "shamsiyya_gelenbevi") -> None:
        self.school = getattr(school, "value", school)
        if self.school not in NECESSARY_E_CONVERSE:
            raise ValueError(f"Unknown school: {self.school}")

    def _for_school(self, prop: Proposition, res: tuple[Form, str] | None, disputed: Form) -> tuple[Form, str] | None:
        """Apply the school's own converse of a necessary universal negative (or its A mirror)."""
        if res is not None and prop.modality.id == "daruriyya_mutlaqa" and prop.form == disputed:
            return (res[0], NECESSARY_E_CONVERSE[self.school])
        return res

    def contradict_particular_three_part(self, prop: Proposition) -> dict:
        """Gelenbevî p. 434 alternative Tanāquḍ for particular murakkabāt (munfaṣila zāt ajzāʾ thalātha).

        For a particular compound proposition (I or O), either:
          1. Universal opposite of base (e.g. No S is P [dāʾima]), OR
          2. Universal base without restriction (e.g. Every S is P [dāʾima]), OR
          3. Some S satisfies universal base while another part fails? Specifically per Gelenbevî p. 434:
             "إما لا شيء من S بـP دائماً، أو كل S بـP دائماً، أو بعضه كذلك أبداً وبعضه ليس كذلك أبداً".
        """
        if prop.modality.kind != ModalityKind.MURAKKABA or not prop.form.is_particular:
            res = self.contradict(prop)
            return {"is_three_part": False, "contradictory": res.contradictory.as_dict()}

        daima = get_modality("daima_mutlaqa")
        b1 = Proposition(prop.subject, prop.predicate, Form.E, daima)
        b2 = Proposition(prop.subject, prop.predicate, Form.A, daima)
        b3_left = Proposition(prop.subject, prop.predicate, Form.I, daima)
        b3_right = Proposition(prop.subject, prop.predicate, Form.O, daima)
        return {
            "is_three_part": True,
            "source": prop.as_dict(),
            "branches": [
                b1.as_dict(),
                b2.as_dict(),
                {"conjunction": [b3_left.as_dict(), b3_right.as_dict()]},
            ],
            "rendered": {
                "ar": f"إما ({b1.render('ar')}) أو ({b2.render('ar')}) أو ({b3_left.render('ar')} و{b3_right.render('ar')})",
                "tr": f"Ya ({b1.render('tr')}) veya ({b2.render('tr')}) yahut ({b3_left.render('tr')} ve {b3_right.render('tr')})",
                "en": f"Either ({b1.render('en')}) OR ({b2.render('en')}) OR (({b3_left.render('en')}) AND ({b3_right.render('en')}))",
            },
            "rule": {
                "ar": "نقيض المركبة الجزئية بمنفصلة ذات أجزاء ثلاثة (الكلنبوي ص ٤٣٤).",
                "tr": "Mürekkebe-i cüz'iyyenin nakîzi munfasıla-i zât-ı eczâ-i selâsedir (Gelenbevî s. 434).",
                "en": "Gelenbevî p. 434 three-part disjunctive contradictory for particular compound propositions.",
            },
        }

    def contradict(self, prop: Proposition) -> ContradictionResult:
        """Compute exact Tanāquḍ (contradictory) of a categorical modal proposition."""
        mod = prop.modality
        if mod.kind == ModalityKind.MURAKKABA:
            base, rest = prop.decompose()
            assert rest is not None
            left_c = self.contradict(base).contradictory
            right_c = self.contradict(rest).contradictory
            assert isinstance(left_c, Proposition) and isinstance(right_c, Proposition)
            disj = DisjunctiveProposition(left=left_c, right=right_c)
            return ContradictionResult(
                source=prop,
                contradictory=disj,
                rule_ar="نقيض المركبة منفصلة مانعة الخلو من نقيضي جزأيها (لتركبها من موجبة وسالبة).",
                rule_tr="Mürekkebe kaziyyenin nakîzi, iki cüz'ünün nakîzlerinden teşekkül eden munfasıla-i mâniatü'l-hulüvdür.",
                rule_en="Contradictory of a compound (murakkaba) proposition is an inclusive disjunction of the contradictories of its two simple components.",
            )

        dual_id = _TANAQUD_SIMPLE_DUALS.get(mod.id)
        if dual_id is None:
            raise ValueError(f"No simple Tanāquḍ dual defined for {mod.id}")
        dual_mod = get_modality(dual_id)
        contra_prop = Proposition(
            subject=prop.subject,
            predicate=prop.predicate,
            form=prop.form.flip_both(),
            modality=dual_mod,
        )
        return ContradictionResult(
            source=prop,
            contradictory=contra_prop,
            rule_ar=f"اختلاف الكم والكيف وتبديل الجهة إلى نقيضها: ({mod.label.ar} ↔ {dual_mod.label.ar}).",
            rule_tr=f"Kemmiyet ve keyfiyette muhâlefet ile cihetin nakîzine tebdîli: ({mod.label.tr} ↔ {dual_mod.label.tr}).",
            rule_en=f"Flip quantity & quality ({prop.form.value} ↔ {contra_prop.form.value}) and dualize modality ({mod.label.en} ↔ {dual_mod.label.en}).",
        )

    def convert_simple(self, prop: Proposition) -> ConversionResult:
        """Compute ʿAks Mustawī (Simple Conversion: swap Subject and Predicate, keep truth & quality)."""
        res = self._for_school(prop, _AKS_MUSTAWI_TABLE.get((prop.modality.id, prop.form)), Form.E)
        if (self.school, prop.modality.id, prop.form) in SCHOOL_CONVERSES:
            res = SCHOOL_CONVERSES[self.school, prop.modality.id, prop.form]
        if res is None:
            return ConversionResult(
                source=prop,
                converts=False,
                converse=None,
                operation="aks_mustawi",
                rule_ar=f"{prop.form.value} من ({prop.modality.label.ar}) لا تنعكس عكساً مستوياً لقيام احتمال التخلف.",
                rule_tr=f"({prop.modality.label.tr}) cihetli {prop.form.value} kaziyyesi aks-i müstevî ile mün‘akis olmaz.",
                rule_en=f"{prop.form.value} with {prop.modality.label.en} does not convert by ʿAks Mustawī.",
            )
        target_form, target_mod_id = res
        target_mod = get_modality(target_mod_id)
        converse = Proposition(
            subject=prop.predicate,
            predicate=prop.subject,
            form=target_form,
            modality=target_mod,
        )
        return ConversionResult(
            source=prop,
            converts=True,
            converse=converse,
            operation="aks_mustawi",
            rule_ar=f"تنعكس {prop.form.value} ({prop.modality.label.ar}) إلى {target_form.value} ({target_mod.label.ar}).",
            rule_tr=f"{prop.form.value} ({prop.modality.label.tr}) kaziyyesi {target_form.value} ({target_mod.label.tr}) olarak mün‘akis olur.",
            rule_en=f"{prop.form.value} ({prop.modality.label.en}) converts to {target_form.value} ({target_mod.label.en}).",
        )

    def convert_contraposition(
        self, prop: Proposition, school: str = "mutaakhkhirin"
    ) -> ConversionResult:
        """Compute ʿAks al-Naqīḍ.

        school='mutaakhkhirin': Mukhālif (S is P -> non-P is not S, opposite quality).
        school='qudama': Muwāfiq (S is P -> non-P is non-S, same quality).
        """
        if school not in ("mutaakhkhirin", "qudama"):
            raise ValueError("school must be 'mutaakhkhirin' or 'qudama'")

        table = _AKS_NAQID_MUKHALIF_TABLE if school == "mutaakhkhirin" else _AKS_NAQID_MUWAFIQ_TABLE
        op_name = "aks_naqid_mukhalif" if school == "mutaakhkhirin" else "aks_naqid_muwafiq"
        res = self._for_school(prop, table.get((prop.modality.id, prop.form)), Form.A)

        if res is None:
            return ConversionResult(
                source=prop,
                converts=False,
                converse=None,
                operation=op_name,
                rule_ar=f"{prop.form.value} من ({prop.modality.label.ar}) لا تنعكس بعكس النقيض.",
                rule_tr=f"({prop.modality.label.tr}) cihetli {prop.form.value} kaziyyesi aks-i nakîz ile mün‘akis olmaz.",
                rule_en=f"{prop.form.value} with {prop.modality.label.en} does not contrapose ({school}).",
            )

        target_form, target_mod_id = res
        target_mod = get_modality(target_mod_id)
        new_subj = prop.predicate.negate()
        new_pred = prop.subject if school == "mutaakhkhirin" else prop.subject.negate()
        converse = Proposition(
            subject=new_subj,
            predicate=new_pred,
            form=target_form,
            modality=target_mod,
        )
        return ConversionResult(
            source=prop,
            converts=True,
            converse=converse,
            operation=op_name,
            rule_ar=f"تنعكس بعكس النقيض إلى {target_form.value} ({target_mod.label.ar}).",
            rule_tr=f"Aks-i nakîz ile {target_form.value} ({target_mod.label.tr}) kaziyyesine mün‘akis olur.",
            rule_en=f"Contraposes ({school}) to {target_form.value} ({target_mod.label.en}).",
        )
