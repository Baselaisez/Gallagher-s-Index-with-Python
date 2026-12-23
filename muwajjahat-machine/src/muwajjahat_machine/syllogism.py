"""Complete 4-Figure Categorical Modal Syllogism (Qiyās & Mukhtaliṭāt) Engine.

Supports three historical school configurations:
- SHAMSIYYA_GELENBEVI: Post-classical Avicennian/Shamsiyya + Gelenbevî's 8 Figure-4 moods
- QUDAMA: Classical 5 Figure-4 moods (excluding Mutaʾakhkhirīn khāṣṣa O-conversion moods 6–8)
- FARABI_IMKAN: Al-Fārābī's *bi-l-imkān* reading permitting *mumkina* minors in Figures 1 & 3

Also provides machine-readable fallacy codes (*ʿillat al-ʿuqm*) and minimal 1-edit repairs.
"""

from __future__ import annotations

from dataclasses import dataclass, field, replace
from enum import Enum, IntEnum

from .immediate import NECESSARY_E_CONVERSE, ImmediateInferenceEngine
from .modalities import ALL_CORE_MODALITY_IDS, Modality, ModalityLattice, get_modality
from .propositions import Form, Proposition
from .terminology import CLASSICAL_MOOD_NAMES, FIGURES


class LogicSchool(str, Enum):
    SHAMSIYYA_GELENBEVI = "shamsiyya_gelenbevi"  # مذهب الشمسية والكلنبوي
    QUDAMA = "qudama"                            # مذهب القدماء
    FARABI_IMKAN = "farabi_imkan"                # مذهب الفارابي (الاعتبار الإمكاني)


class Figure(IntEnum):
    FIRST = 1   # Şekl-i Evvel: M–P, S–M -> S–P
    SECOND = 2  # Şekl-i Sânî: P–M, S–M -> S–P
    THIRD = 3   # Şekl-i Sâlis: M–P, M–S -> S–P
    FOURTH = 4  # Şekl-i Râbiʿ: P–M, M–S -> S–P


@dataclass(frozen=True, slots=True)
class Syllogism:
    figure: Figure
    minor: Proposition  # Suğrâ (contains S and M)
    major: Proposition  # Kübrâ (contains M and P)

    @property
    def minor_term(self):
        return self.minor.subject if self.figure in (Figure.FIRST, Figure.SECOND) else self.minor.predicate

    @property
    def major_term(self):
        return self.major.predicate if self.figure in (Figure.FIRST, Figure.THIRD) else self.major.subject

    @property
    def middle_term(self):
        return self.minor.predicate if self.figure in (Figure.FIRST, Figure.SECOND) else self.minor.subject


@dataclass(frozen=True, slots=True)
class ProofStep:
    step_no: int
    rule: str
    ar: str
    tr: str
    en: str

    def as_dict(self) -> dict:
        return {
            "step_no": self.step_no,
            "rule": self.rule,
            "ar": self.ar,
            "tr": self.tr,
            "en": self.en,
        }


@dataclass(frozen=True, slots=True)
class SyllogismResult:
    figure: Figure
    minor: Proposition
    major: Proposition
    mood_name: str
    is_productive: bool
    conclusion: Proposition | None
    proof_method: str
    proof_steps: list[ProofStep] = field(default_factory=list)
    failure_reason_ar: str = ""
    failure_reason_tr: str = ""
    failure_reason_en: str = ""
    fallacy_code: str = ""

    def as_dict(self) -> dict:
        return {
            "figure": self.figure.value,
            "figure_label": FIGURES[self.figure.value].as_dict(),
            "mood_name": self.mood_name,
            "minor": self.minor.as_dict(),
            "major": self.major.as_dict(),
            "is_productive": self.is_productive,
            "conclusion": self.conclusion.as_dict() if self.conclusion else None,
            "proof_method": self.proof_method,
            "proof_steps": [s.as_dict() for s in self.proof_steps],
            "fallacy_code": self.fallacy_code,
            "failure_reason": {
                "ar": self.failure_reason_ar,
                "tr": self.failure_reason_tr,
                "en": self.failure_reason_en,
            },
        }


_WASFI_IDS = frozenset({"mashruta_amma", "urfiyya_amma", "mashruta_khassa", "urfiyya_khassa"})
_SIX_MUNAKISE_E = frozenset({
    "daruriyya_mutlaqa",
    "daima_mutlaqa",
    "mashruta_amma",
    "urfiyya_amma",
    "mashruta_khassa",
    "urfiyya_khassa",
})
_DHATI_DAWAM = frozenset({"daruriyya_mutlaqa", "daima_mutlaqa"})
_KHASSA_CONVERTIBLE_O = frozenset({"mashruta_khassa", "urfiyya_khassa"})
_MASHRUTA_IDS = frozenset({"mashruta_amma", "mashruta_khassa"})
_MUMKINA_IDS = frozenset({"mumkina_amma", "mumkina_khassa"})


def _strip_for_wasfi_major(minor_mod: Modality, major_mod: Modality) -> Modality:
    """Apply Gelenbevî's stripping rule (pp. 536-541) when Major is one of the 4 wasfī modalities."""
    mid = minor_mod.id
    if mid in _MUMKINA_IDS:
        return get_modality("mumkina_amma")

    strip_restrictions = {
        "mashruta_khassa": "mashruta_amma",
        "urfiyya_khassa": "urfiyya_amma",
        "wujudiyya_la_daruriyya": "mutlaqa_amma",
        "wujudiyya_la_daima": "mutlaqa_amma",
        "waqtiyya": "waqtiyya_mutlaqa",
        "muntashira": "muntashira_mutlaqa",
        "hiniyya_la_daima": "hiniyya_mutlaqa",
    }
    base_id = strip_restrictions.get(mid, mid)

    if not major_mod.is_daruri:
        drop_darura = {
            "daruriyya_mutlaqa": "daima_mutlaqa",
            "mashruta_amma": "urfiyya_amma",
            "waqtiyya_mutlaqa": "mutlaqa_amma",
            "muntashira_mutlaqa": "mutlaqa_amma",
        }
        base_id = drop_darura.get(base_id, base_id)

    if major_mod.has_la_dawam:
        add_la_dawam = {
            "mashruta_amma": "mashruta_khassa",
            "urfiyya_amma": "urfiyya_khassa",
            "waqtiyya_mutlaqa": "waqtiyya",
            "muntashira_mutlaqa": "muntashira",
            "mutlaqa_amma": "wujudiyya_la_daima",
            "hiniyya_mutlaqa": "hiniyya_la_daima",
        }
        base_id = add_la_dawam.get(base_id, base_id)

    return get_modality(base_id)


def _strip_la_dawam_la_darura_all_darura(mod: Modality) -> Modality:
    """Apply Gelenbevî's Figure 2 stripping rule (p. 544) when neither premise has dhātī dawām."""
    mapping = {
        "mashruta_amma": "urfiyya_amma",
        "mashruta_khassa": "urfiyya_amma",
        "urfiyya_khassa": "urfiyya_amma",
        "urfiyya_amma": "urfiyya_amma",
        "hiniyya_mutlaqa": "hiniyya_mutlaqa",
        "hiniyya_la_daima": "hiniyya_mutlaqa",
        "waqtiyya_mutlaqa": "mutlaqa_amma",
        "waqtiyya": "mutlaqa_amma",
        "muntashira_mutlaqa": "mutlaqa_amma",
        "muntashira": "mutlaqa_amma",
        "wujudiyya_la_daruriyya": "mutlaqa_amma",
        "wujudiyya_la_daima": "mutlaqa_amma",
        "mutlaqa_amma": "mutlaqa_amma",
    }
    return get_modality(mapping.get(mod.id, mod.id))


class QiyasEngine:
    """Evaluates any categorical modal syllogism across Figures 1–4 with complete proof steps."""

    def __init__(
        self,
        *,
        school: LogicSchool | str = LogicSchool.SHAMSIYYA_GELENBEVI,
        include_mutaakhkhirin_f4: bool | None = None,
    ) -> None:
        self.school = LogicSchool(school)
        if include_mutaakhkhirin_f4 is None:
            self.include_mutaakhkhirin_f4 = self.school != LogicSchool.QUDAMA
        else:
            self.include_mutaakhkhirin_f4 = include_mutaakhkhirin_f4
        self.imm = ImmediateInferenceEngine(school=self.school.value)
        self.lattice = ModalityLattice()

    def evaluate(self, syl: Syllogism) -> SyllogismResult:
        mood_name = CLASSICAL_MOOD_NAMES.get(
            (syl.figure.value, syl.minor.form.value, syl.major.form.value),
            f"Unrecognized Mood ({syl.minor.form.value}{syl.major.form.value})",
        )
        # The converse of a khāṣṣa E carries the rider "of some, not perpetually". That rider is about some
        # of its own subject and says nothing of the other terms, so as a premise it counts as an ʿurfiyya ʿāmma.
        if self._PARTIAL in (syl.minor.modality.id, syl.major.modality.id):
            plain = self.evaluate(Syllogism(syl.figure, self._without_rider(syl.minor), self._without_rider(syl.major)))
            return replace(plain, minor=syl.minor, major=syl.major)
        if syl.figure == Figure.FIRST:
            return self._eval_fig1(syl, mood_name)
        if syl.figure == Figure.SECOND:
            return self._eval_fig2(syl, mood_name)
        if syl.figure == Figure.THIRD:
            return self._eval_fig3(syl, mood_name)
        return self._eval_fig4(syl, mood_name)

    _PARTIAL = "urfiyya_la_daima_fil_bad"

    def _without_rider(self, p: Proposition) -> Proposition:
        return Proposition.make(p.subject, p.predicate, p.form, "urfiyya_amma") if p.modality.id == self._PARTIAL else p

    def _sterile(
        self,
        syl: Syllogism,
        mood_name: str,
        fallacy_code: str,
        ar: str,
        tr: str,
        en: str,
    ) -> SyllogismResult:
        return SyllogismResult(
            figure=syl.figure,
            minor=syl.minor,
            major=syl.major,
            mood_name=mood_name,
            is_productive=False,
            conclusion=None,
            proof_method="sterile",
            proof_steps=[],
            failure_reason_ar=ar,
            failure_reason_tr=tr,
            failure_reason_en=en,
            fallacy_code=fallacy_code,
        )

    def suggest_repairs(self, syl: Syllogism, max_suggestions: int = 5) -> list[dict]:
        """Suggest minimal 1-edit modifications that make a sterile syllogism productive."""
        base_res = self.evaluate(syl)
        if base_res.is_productive:
            return []

        candidates: list[tuple[tuple[int, int, int], dict]] = []
        forms = (Form.A, Form.E, Form.I, Form.O)

        def _try_candidate(
            new_minor: Proposition,
            new_major: Proposition,
            edit_target: str,
            edit_kind: str,
            priority: int,
            dist: int,
            desc_en: str,
            desc_tr: str,
            desc_ar: str,
        ) -> None:
            res = self.evaluate(Syllogism(syl.figure, new_minor, new_major))
            if not res.is_productive or res.conclusion is None:
                return
            rank = (priority, dist, -res.conclusion.modality.strength_rank)
            candidates.append(
                (
                    rank,
                    {
                        "edit_target": edit_target,
                        "edit_kind": edit_kind,
                        "description": {"en": desc_en, "tr": desc_tr, "ar": desc_ar},
                        "new_minor_form": new_minor.form.value,
                        "new_minor_modality": new_minor.modality.id,
                        "new_major_form": new_major.form.value,
                        "new_major_modality": new_major.modality.id,
                        "conclusion": res.conclusion.as_dict(),
                        "proof_method": res.proof_method,
                    },
                )
            )

        # 1. Modality edits (Minor & Major)
        for mid in ALL_CORE_MODALITY_IDS:
            mod = get_modality(mid)
            if mid != syl.minor.modality.id:
                new_m = Proposition(syl.minor.subject, syl.minor.predicate, syl.minor.form, mod)
                entails_old = self.lattice.entails(mod, syl.minor.modality)
                dist = abs(mod.strength_rank - syl.minor.modality.strength_rank)
                _try_candidate(
                    new_m, syl.major, "minor_modality",
                    "strengthen" if entails_old else "change_modality",
                    1 if entails_old else 2, dist,
                    f"Change Minor modality to {mod.label.en}",
                    f"Suğrâ cihetini {mod.label.tr} yap",
                    f"تبديل جهة الصغرى إلى ({mod.label.ar})",
                )
            if mid != syl.major.modality.id:
                new_mj = Proposition(syl.major.subject, syl.major.predicate, syl.major.form, mod)
                entails_old = self.lattice.entails(mod, syl.major.modality)
                dist = abs(mod.strength_rank - syl.major.modality.strength_rank)
                _try_candidate(
                    syl.minor, new_mj, "major_modality",
                    "strengthen" if entails_old else "change_modality",
                    1 if entails_old else 2, dist,
                    f"Change Major modality to {mod.label.en}",
                    f"Kübrâ cihetini {mod.label.tr} yap",
                    f"تبديل جهة الكبرى إلى ({mod.label.ar})",
                )

        # 2. Form edits (Minor & Major)
        for f in forms:
            if f != syl.minor.form:
                same_qual = int(f.quality != syl.minor.form.quality)
                new_m = Proposition(syl.minor.subject, syl.minor.predicate, f, syl.minor.modality)
                _try_candidate(
                    new_m, syl.major, "minor_form", "change_form",
                    3 + same_qual, 10,
                    f"Change Minor form {syl.minor.form.value} → {f.value}",
                    f"Suğrâ sûrunu {syl.minor.form.value} → {f.value} yap",
                    f"تغيير كم/كيف الصغرى من {syl.minor.form.value} إلى {f.value}",
                )
            if f != syl.major.form:
                same_qual = int(f.quality != syl.major.form.quality)
                new_mj = Proposition(syl.major.subject, syl.major.predicate, f, syl.major.modality)
                _try_candidate(
                    syl.minor, new_mj, "major_form", "change_form",
                    3 + same_qual, 10,
                    f"Change Major form {syl.major.form.value} → {f.value}",
                    f"Kübrâ sûrunu {syl.major.form.value} → {f.value} yap",
                    f"تغيير كم/كيف الكبرى من {syl.major.form.value} إلى {f.value}",
                )

        candidates.sort(key=lambda item: item[0])
        return [c[1] for c in candidates[:max_suggestions]]

    # ------------------------------------------------------------------
    # FIGURE 1: M-P, S-M -> S-P
    # ------------------------------------------------------------------
    def _eval_fig1(self, syl: Syllogism, mood_name: str) -> SyllogismResult:
        mf, mjf = syl.minor.form, syl.major.form
        mm, mjm = syl.minor.modality, syl.major.modality

        if not mf.is_affirmative:
            return self._sterile(
                syl, mood_name, "SALB_SUGHRA",
                "شرط الشكل الأول إيجاب الصغرى، والصغرى هنا سالبة.",
                "Şekl-i Evvel'de suğrânın mûcebe olması şarttır; suğrâ burada sâlibedir.",
                "Figure 1 requires an affirmative minor premise (ījāb al-ṣughrā).",
            )
        if not mjf.is_universal:
            return self._sterile(
                syl, mood_name, "JUZIYYAT_KUBRA",
                "شرط الشكل الأول كلية الكبرى، والكبرى هنا جزئية.",
                "Şekl-i Evvel'de kübrânın külliye olması şarttır; kübrâ burada cüz'iyyedir.",
                "Figure 1 requires a universal major premise (kulliyyat al-kubrā).",
            )
        if not mm.is_fiiliyya and self.school != LogicSchool.FARABI_IMKAN:
            return self._sterile(
                syl, mood_name, "ADAM_FILIYYAT_SUGHRA",
                "شرط الشكل الأول بحسب الجهة فعلية الصغرى، والصغرى هنا ممكنة غير فعلية.",
                "Şekl-i Evvel'de cihet şartı suğrânın fi‘liyye olmasıdır; mümkin suğrâ ile netîce çıkmaz.",
                "Figure 1 modal condition failed: minor premise must be actual (fiʿliyya), not mumkina.",
            )

        conc_form = Form.from_qq(mf.quantity, mjf.quality)
        steps: list[ProofStep] = [
            ProofStep(
                1, "f1_conditions",
                "تحققت شرائط الشكل الأول: إيجاب الصغرى وكلية الكبرى"
                + (" (باعتبار الإمكان الفارابي)." if not mm.is_fiiliyya else " وفعلية الصغرى."),
                "Şekl-i Evvel şerâiti tamam: Suğrâ mûcebe, kübrâ külliyedir"
                + (" (Fârâbî i‘tibâr-ı imkânı üzere)." if not mm.is_fiiliyya else " ve suğrâ fi‘liyyedir."),
                "Figure 1 conditions met: minor is affirmative, major is universal"
                + (" (under al-Fārābī bi-l-imkān)." if not mm.is_fiiliyya else ", and minor is fiʿliyya."),
            )
        ]

        if mjm.id not in _WASFI_IDS:
            conc_mod = mjm
            steps.append(
                ProofStep(
                    2, "f1_dhati_major",
                    f"الكبرى ليست من الوصفيات الأربع، فالنتيجة تتبع الكبرى في الجهة ({conc_mod.label.ar}).",
                    f"Kübrâ dört vasfiyyeden biri olmadığından netîce cihette aynen kübrâ gibidir ({conc_mod.label.tr}).",
                    f"Major is non-waṣfī; conclusion inherits major's exact modality ({conc_mod.label.en}).",
                )
            )
        else:
            conc_mod = _strip_for_wasfi_major(mm, mjm)
            note_extra = ""
            if mm.id in _DHATI_DAWAM and mjm.has_la_dawam:
                note_extra = " [Gelenbevî p. 539: adding lā-dawām to dāʾima/ḍarūriyya is impossible; base ʿāmma gives dhātī conclusion]"
            steps.append(
                ProofStep(
                    2, "f1_wasfi_major",
                    f"الكبرى وصفية ({mjm.label.ar})، فتتبع النتيجة الصغرى بعد حذف اللادوام واللاضرورة والضرورة المختصة مع ضم قيد الكبرى إن وجد -> {conc_mod.label.ar}.",
                    f"Kübrâ vasfiyye ({mjm.label.tr}) olduğundan netîce suğrâdan lâ-devâm/lâ-zarûret ve mahsûs zarûret hazfıyla -> {conc_mod.label.tr}.{note_extra}",
                    f"Major is waṣfī ({mjm.label.en}): strip lā-dawām/lā-ḍarūra/peculiar necessity from minor and apply major's lā-dawām if present -> {conc_mod.label.en}.{note_extra}",
                )
            )

        conclusion = Proposition(syl.minor_term, syl.major_term, conc_form, conc_mod)
        return SyllogismResult(
            figure=syl.figure,
            minor=syl.minor,
            major=syl.major,
            mood_name=mood_name,
            is_productive=True,
            conclusion=conclusion,
            proof_method="direct",
            proof_steps=steps,
        )

    # ------------------------------------------------------------------
    # FIGURE 2: P-M, S-M -> S-P
    # ------------------------------------------------------------------
    def _eval_fig2(self, syl: Syllogism, mood_name: str) -> SyllogismResult:
        mf, mjf = syl.minor.form, syl.major.form
        mm, mjm = syl.minor.modality, syl.major.modality

        if mf.quality == mjf.quality:
            return self._sterile(
                syl, mood_name, "ITTIFAQ_KAYF",
                "شرط الشكل الثاني اختلاف المقدمتين في الكيف، وهما هنا متفقتان.",
                "Şekl-i Sânî'de mukaddimeteynin keyfiyette ihtilâfı şarttır.",
                "Figure 2 requires opposite quality between minor and major premises.",
            )
        if not mjf.is_universal:
            return self._sterile(
                syl, mood_name, "JUZIYYAT_KUBRA",
                "شرط الشكل الثاني كلية الكبرى، والكبرى هنا جزئية.",
                "Şekl-i Sânî'de kübrânın külliye olması şarttır.",
                "Figure 2 requires a universal major premise.",
            )

        cond1 = (mm.id in _DHATI_DAWAM) or (mjm.id in _SIX_MUNAKISE_E)
        if not cond1:
            return self._sterile(
                syl, mood_name, "ADAM_DAWAM_AW_INIKAS",
                "شرط الشكل الثاني بحسب الجهة: إما صدق الدوام الذاتي على الصغرى أو كون الكبرى من الست المنعكسة السوالب.",
                "Şekl-i Sânî cihet şartı: Ya suğrâda devâm-ı zâtî sâdık olmalı veya kübrâ altı mün‘akiseden olmalıdır.",
                "Figure 2 modal condition failed: neither does minor have dhātī dawām nor is major among the 6 E-convertible modalities.",
            )

        if mm.id in _MUMKINA_IDS:
            if mjm.id not in ({"daruriyya_mutlaqa"} | _MASHRUTA_IDS):
                return self._sterile(
                    syl, mood_name, "MUMKINA_RESTRICTION_F2",
                    "لا تستعمل الممكنة في صغرى الشكل الثاني إلا مع الضرورية المطلقة أو إحدى المشروطتين في الكبرى.",
                    "Şekl-i Sânî'de suğrâ mümkine ise kübrâ ancak zarûriyye-i mutlaka veya meşrûtateynden biri olmalıdır.",
                    "Figure 2 modal condition failed: mumkina minor requires darūriyya muṭlaqa or mashrūṭa major.",
                )
        if mjm.id in _MUMKINA_IDS and mm.id != "daruriyya_mutlaqa":
            return self._sterile(
                syl, mood_name, "MUMKINA_RESTRICTION_F2",
                "لا تستعمل الممكنة في كبرى الشكل الثاني إلا مع الضرورية المطلقة في الصغرى.",
                "Şekl-i Sânî'de kübrâ mümkine ise suğrâ ancak zarûriyye-i mutlaka olmalıdır.",
                "Figure 2 modal condition failed: mumkina major requires darūriyya muṭlaqa minor.",
            )

        conc_form = Form.E if mf.is_universal else Form.O
        has_dhati_dawam = (mm.id in _DHATI_DAWAM) or (mjm.id in _DHATI_DAWAM)

        if mm.id == "daruriyya_mutlaqa" and mjm.id == "daruriyya_mutlaqa" and mf != Form.O:
            # Same dispute as the converse of a necessary E: perpetual or necessary (see immediate.py).
            conc_mod = get_modality(NECESSARY_E_CONVERSE[self.school.value])
        elif has_dhati_dawam:
            conc_mod = get_modality("daima_mutlaqa")
        elif mm.id in _MUMKINA_IDS:
            conc_mod = get_modality("mumkina_amma")
        else:
            conc_mod = _strip_la_dawam_la_darura_all_darura(mm)

        if mjf == Form.E and mjm.id in _SIX_MUNAKISE_E and mm.is_fiiliyya:
            proof_method = "aks_kubra"
            conv_maj = self.imm.convert_simple(syl.major).converse
            assert conv_maj is not None
            steps = [
                ProofStep(
                    1, "aks_kubra",
                    f"نعكس الكبرى ({syl.major.render('ar')}) عكساً مستوياً إلى: {conv_maj.render('ar')}.",
                    f"Kübrâ ({syl.major.render('tr')}) aks-i müstevî ile çevrilir: {conv_maj.render('tr')}.",
                    f"Convert Major ({syl.major.render('en')}) via ʿAks Mustawī to: {conv_maj.render('en')}.",
                ),
                ProofStep(
                    2, "reduce_f1",
                    f"ينتظم مع الصغرى في الشكل الأول وتنتج {conc_form.value} ({conc_mod.label.ar}).",
                    f"Suğrâ ile Şekl-i Evvel'e ircâ olunarak {conc_form.value} ({conc_mod.label.tr}) netîcesi hâsıl olur.",
                    f"Combine with Minor in Figure 1 to yield {conc_form.value} ({conc_mod.label.en}).",
                ),
            ]
        elif mf == Form.E and mm.id in _SIX_MUNAKISE_E and mjm.is_fiiliyya:
            proof_method = "aks_sughra_wa_tartib"
            conv_min = self.imm.convert_simple(syl.minor).converse
            assert conv_min is not None
            steps = [
                ProofStep(
                    1, "aks_sughra_wa_tartib",
                    f"نعكس الصغرى إلى ({conv_min.render('ar')}) ونعكس الترتيب ليرتد إلى الشكل الأول.",
                    f"Suğrâ ({conv_min.render('tr')}) çevrilip tertîb aks edilerek Şekl-i Evvel'e ircâ edilir.",
                    f"Convert Minor to ({conv_min.render('en')}) and transpose premises to Figure 1.",
                ),
                ProofStep(
                    2, "aks_netice",
                    f"تنتج في الأول سالبة كلية وتنعكس إلى {conc_form.value} ({conc_mod.label.ar}).",
                    f"Şekl-i Evvel'in netîcesi tekrar aks edilerek {conc_form.value} ({conc_mod.label.tr}) elde edilir.",
                    f"Figure 1 conclusion converts back to {conc_form.value} ({conc_mod.label.en}).",
                ),
            ]
        else:
            proof_method = "khulf"
            steps = [
                ProofStep(
                    1, "khulf_assume",
                    f"بطريق الخلف: لو كذبت النتيجة ({conc_form.value} {conc_mod.label.ar}) لصدق نقيضها.",
                    f"Burhân-ı Hulf: Netîce ({conc_form.value} {conc_mod.label.tr}) kâzib olsaydı nakîzi sâdık olurdu.",
                    f"By Burhān al-Khulf (reductio): assume contradictory of {conc_form.value} ({conc_mod.label.en}).",
                ),
                ProofStep(
                    2, "khulf_contradiction",
                    "بضم نقيض النتيجة إلى الكبرى في الشكل الأول يلزم نقيض الصغرى، وهو محال، فثبتت النتيجة.",
                    "Nakîz-ı netîce kübrâ ile Şekl-i Evvel'de terkîb olundukta suğrânın nakîzini intâc eder; bu ise muhâldir.",
                    "Combining assumed contradictory with Major in Figure 1 yields the contradictory of Minor — absurd; hence conclusion holds.",
                ),
            ]

        conclusion = Proposition(syl.minor_term, syl.major_term, conc_form, conc_mod)
        return SyllogismResult(
            figure=syl.figure,
            minor=syl.minor,
            major=syl.major,
            mood_name=mood_name,
            is_productive=True,
            conclusion=conclusion,
            proof_method=proof_method,
            proof_steps=steps,
        )

    # ------------------------------------------------------------------
    # FIGURE 3: M-P, M-S -> S-P
    # ------------------------------------------------------------------
    def _eval_fig3(self, syl: Syllogism, mood_name: str) -> SyllogismResult:
        mf, mjf = syl.minor.form, syl.major.form
        mm, mjm = syl.minor.modality, syl.major.modality

        if not mf.is_affirmative:
            return self._sterile(
                syl, mood_name, "SALB_SUGHRA",
                "شرط الشكل الثالث إيجاب الصغرى، والصغرى هنا سالبة.",
                "Şekl-i Sâlis'te suğrânın mûcebe olması şarttır.",
                "Figure 3 requires an affirmative minor premise (ījāb al-ṣughrā).",
            )
        if not (mf.is_universal or mjf.is_universal):
            return self._sterile(
                syl, mood_name, "JUZIYYATAYN",
                "شرط الشكل الثالث كلية إحدى المقدمتين، وكلتاهما هنا جزئية.",
                "Şekl-i Sâlis'te mukaddimeteynden en az birinin külliye olması şarttır.",
                "Figure 3 requires at least one universal premise.",
            )
        if not mm.is_fiiliyya and self.school != LogicSchool.FARABI_IMKAN:
            return self._sterile(
                syl, mood_name, "ADAM_FILIYYAT_SUGHRA",
                "شرط الشكل الثالث بحسب الجهة فعلية الصغرى، والصغرى هنا ممكنة غير فعلية.",
                "Şekl-i Sâlis cihet şartı: Suğrânın fi‘liyye olması şarttır (mümkin ile netîce çıkmaz).",
                "Figure 3 modal condition failed: minor premise must be actual (fiʿliyya).",
            )

        conc_form = Form.I if mjf.is_affirmative else Form.O

        if mjm.id not in _WASFI_IDS:
            conc_mod = mjm
        elif not mm.is_fiiliyya:
            # Fārābī bi-l-imkān: mumkina minor + waṣfī major -> mumkina_amma
            conc_mod = get_modality("mumkina_amma")
        else:
            conv_min = self.imm.convert_simple(syl.minor).converse
            assert conv_min is not None
            conc_mod = _strip_for_wasfi_major(conv_min.modality, mjm)

        conv_res = self.imm.convert_simple(syl.minor)
        if mjf.is_universal and conv_res.converts and conv_res.converse is not None:
            proof_method = "aks_sughra"
            conv_min = conv_res.converse
            steps = [
                ProofStep(
                    1, "aks_sughra",
                    f"نعكس الصغرى عكساً مستوياً إلى: {conv_min.render('ar')}.",
                    f"Suğrâ aks-i müstevî ile çevrilir: {conv_min.render('tr')}.",
                    f"Convert Minor via ʿAks Mustawī to: {conv_min.render('en')}.",
                ),
                ProofStep(
                    2, "reduce_f1",
                    f"ينتظم في الشكل الأول (Darii/Ferio) فينتج {conc_form.value} ({conc_mod.label.ar}).",
                    f"Şekl-i Evvel'e (Darii/Ferio) ircâ olunup {conc_form.value} ({conc_mod.label.tr}) netîcesi çıkar.",
                    f"Reduces to Figure 1 (Darii/Ferio), yielding {conc_form.value} ({conc_mod.label.en}).",
                ),
            ]
        elif mjf.is_universal:
            # Farabi bi-l-imkan mumkina minor -> I(mumkina_amma) conversion
            proof_method = "aks_sughra"
            steps = [
                ProofStep(
                    1, "aks_sughra_farabi",
                    "على مذهب الفارابي تنعكس الممكنة الموجبة ممكنةً عامة فيرتد إلى الشكل الأول.",
                    "Fârâbî mezhebine göre mümkin mûcebe mümkin-i âmme olarak aks edilip Şekl-i Evvel'e ircâ olunur.",
                    f"Under al-Fārābī's bi-l-imkān reading, mumkina minor converts to I (mumkina_amma) and reduces to Figure 1 -> {conc_form.value} ({conc_mod.label.en}).",
                )
            ]
        elif mjf == Form.I:
            conv_maj = self.imm.convert_simple(syl.major).converse
            if conv_maj is not None:
                proof_method = "aks_tartib"
                steps = [
                    ProofStep(
                        1, "aks_kubra_tartib",
                        f"نعكس الكبرى إلى ({conv_maj.render('ar')}) ونعكس الترتيب إلى الشكل الأول ثم نعكس النتيجة.",
                        f"Kübrâ ({conv_maj.render('tr')}) çevrilip tertîb aks edilerek Şekl-i Evvel'e ircâ ve netîce aks edilir.",
                        f"Convert Major to ({conv_maj.render('en')}), transpose to Figure 1, and convert the conclusion.",
                    )
                ]
            else:
                proof_method = "iftirad"
                steps = [
                    ProofStep(
                        1, "iftirad",
                        f"لما لم تنعكس الكبرى الممكنة نثبت الإنتاج بطريق الافتراض أو الخلف -> {conc_form.value} ({conc_mod.label.ar}).",
                        f"Kübrâ mümkin olup mün‘akis olmadığından tarîk-i iftirâz / hulf ile isbât olunur -> {conc_form.value} ({conc_mod.label.tr}).",
                        f"Major is non-convertible mumkina; proved via ecthesis (iftirāḍ) / khulf -> {conc_form.value} ({conc_mod.label.en}).",
                    )
                ]
        else:
            proof_method = "iftirad"
            steps = [
                ProofStep(
                    1, "iftirad_bocardo",
                    f"في الضرب السادس (Bocardo) نفرض ذاتاً معينة (د) يصدق عليها الأوسط والأكبر، فينتظم قياس من الأول ينتج {conc_form.value} ({conc_mod.label.ar}).",
                    f"Altıncı darbda (Bocardo) iftirâz tarîkiyle kübrâdaki ba‘za muayyen bir zât farz olunarak Şekl-i Evvel'e ircâ edilir -> {conc_form.value} ({conc_mod.label.tr}).",
                    f"Bocardo (A, O) proved by ecthesis (iftirāḍ) / khulf -> {conc_form.value} ({conc_mod.label.en}).",
                )
            ]

        conclusion = Proposition(syl.minor_term, syl.major_term, conc_form, conc_mod)
        return SyllogismResult(
            figure=syl.figure,
            minor=syl.minor,
            major=syl.major,
            mood_name=mood_name,
            is_productive=True,
            conclusion=conclusion,
            proof_method=proof_method,
            proof_steps=steps,
        )

    # ------------------------------------------------------------------
    # FIGURE 4: P-M, M-S -> S-P (5 Classical + 3 Muta'akhkhirin/Gelenbevi)
    # ------------------------------------------------------------------
    def _eval_fig4(self, syl: Syllogism, mood_name: str) -> SyllogismResult:
        mf, mjf = syl.minor.form, syl.major.form
        mm, mjm = syl.minor.modality, syl.major.modality
        pair = (mf, mjf)

        classical_pairs = {
            (Form.A, Form.A): Form.I,
            (Form.A, Form.I): Form.I,
            (Form.E, Form.A): Form.E,
            (Form.A, Form.E): Form.O,
            (Form.I, Form.E): Form.O,
        }
        muta_pairs = {
            (Form.O, Form.A): Form.O,
            (Form.A, Form.O): Form.O,
            (Form.E, Form.I): Form.O,
        }

        if pair not in classical_pairs and (not self.include_mutaakhkhirin_f4 or pair not in muta_pairs):
            return self._sterile(
                syl, mood_name, "SALIBATAYN_OR_INVALID_F4",
                "هذا الضرب غير منتج في الشكل الرابع من حيث الكم والكيف.",
                "Bu darb kemmiyet ve keyfiyet bakımından Şekl-i Râbi‘de akîmdir.",
                f"Mood ({mf.value}{mjf.value}) is assertorically sterile in Figure 4.",
            )

        if not (mm.is_fiiliyya and mjm.is_fiiliyya):
            return self._sterile(
                syl, mood_name, "ADAM_FILIYYAT_F4",
                "شرط الشكل الرابع فعلية المقدمتين، ولا تستعمل فيه الممكنتان.",
                "Şekl-i Râbi‘in birinci şartı mukaddimeteynin fi‘liyye olmasıdır (mümkine kullanılamaz).",
                "Figure 4 modal condition 1 failed: both premises must be actual (fiʿliyya).",
            )

        if mf == Form.E and mm.id not in _SIX_MUNAKISE_E:
            return self._sterile(
                syl, mood_name, "ADAM_INIKAS_SALIBA_F4",
                "شرط الشكل الرابع انعكاس السالبة المستعملة، والسالبة الكلية في الصغرى هنا غير منعكسة.",
                "Şekl-i Râbi‘in ikinci şartı: Kullanılan sâlibenin mün‘akise olması gerekir (suğrâ mün‘akise değildir).",
                "Figure 4 modal condition 2 failed: universal negative minor is not E-convertible.",
            )
        if mjf == Form.E and mjm.id not in _SIX_MUNAKISE_E:
            return self._sterile(
                syl, mood_name, "ADAM_INIKAS_SALIBA_F4",
                "شرط الشكل الرابع انعكاس السالبة المستعملة، والسالبة الكلية في الكبرى هنا غير منعكسة.",
                "Şekl-i Râbi‘in ikinci şartı: Kullanılan sâlibenin mün‘akise olması gerekir (kübrâ mün‘akise değildir).",
                "Figure 4 modal condition 2 failed: universal negative major is not E-convertible.",
            )
        if mf == Form.O and mm.id not in _KHASSA_CONVERTIBLE_O:
            return self._sterile(
                syl, mood_name, "ADAM_INIKAS_SALIBA_F4",
                "الضرب السادس من الرابع يشترط كون الصغرى السالبة الجزئية إحدى الخاصتين لتنعكس.",
                "Şekl-i Râbi‘in 6. darbında suğrânın mün‘akise olması için meşrûta/örfiyye-i hâssadan biri olması şarttır.",
                "Figure 4 Mood 6 requires minor O to be mashrūṭa khāṣṣa or ʿurfiyya khāṣṣa so it converts.",
            )
        if mjf == Form.O and mjm.id not in _KHASSA_CONVERTIBLE_O:
            return self._sterile(
                syl, mood_name, "ADAM_INIKAS_SALIBA_F4",
                "الضرب السابع من الرابع يشترط كون الكبرى السالبة الجزئية إحدى الخاصتين لتنعكس.",
                "Şekl-i Râbi‘in 7. darbında kübrânın mün‘akise olması için meşrûta/örfiyye-i hâssadan biri olması şarttır.",
                "Figure 4 Mood 7 requires major O to be mashrūṭa khāṣṣa or ʿurfiyya khāṣṣa so it converts.",
            )

        if pair in ((Form.A, Form.A), (Form.A, Form.I)):
            conc_form = Form.I
            if (mm.id in _DHATI_DAWAM) or (mm.id in _SIX_MUNAKISE_E and mjm.id in _SIX_MUNAKISE_E):
                conv_min = self.imm.convert_simple(syl.minor).converse
                assert conv_min is not None
                conc_mod = conv_min.modality
            else:
                conc_mod = get_modality("mutlaqa_amma")
            proof_method = "aks_tartib"
            steps = [
                ProofStep(
                    1, "aks_tartib",
                    "نعكس ترتيب المقدمتين فيصير شكلاً أول، ثم نعكس النتيجة عكساً مستوياً.",
                    "Tertîb aks olunup Şekl-i Evvel'e ircâ edilir, çıkan netîce aks-i müstevî ile çevrilir.",
                    "Transpose premises to Figure 1 and convert the resulting conclusion.",
                ),
                ProofStep(
                    2, "f4_m12_mod",
                    f"تنتج {conc_form.value} ({conc_mod.label.ar}).",
                    f"Netîce {conc_form.value} ({conc_mod.label.tr}) olur.",
                    f"Yields {conc_form.value} ({conc_mod.label.en}).",
                ),
            ]
        elif pair == (Form.E, Form.A):
            if not (mm.id in _DHATI_DAWAM or mjm.id in _SIX_MUNAKISE_E):
                return self._sterile(
                    syl, mood_name, "F4_MOOD3_COND",
                    "الشرط الثالث للرابع: في الضرب الثالث يجب صدق الدوام الذاتي على الصغرى أو كون الكبرى من الست المنعكسة.",
                    "Şekl-i Râbi‘in 3. şartı: Suğrâda devâm-ı zâtî sâdık olmalı veya kübrâ altı mün‘akiseden olmalıdır.",
                    "Figure 4 Mood 3 condition failed: minor must have dhātī dawām or major must be among the 6 mün‘akise.",
                )
            conc_form = Form.E
            if mm.id == "daruriyya_mutlaqa" and mjm.id == "daruriyya_mutlaqa":
                conc_mod = get_modality(NECESSARY_E_CONVERSE[self.school.value])
            elif mm.id in _DHATI_DAWAM or mjm.id in _DHATI_DAWAM:
                conc_mod = get_modality("daima_mutlaqa")
            else:
                conv_min = self.imm.convert_simple(syl.minor).converse
                assert conv_min is not None
                conc_mod = conv_min.modality
            proof_method = "aks_tartib"
            steps = [
                ProofStep(
                    1, "aks_tartib",
                    "نعكس ترتيب المقدمتين في الشكل الأول ثم نعكس النتيجة السالبة الكلية.",
                    "Tertîb aks edilerek Şekl-i Evvel'den çıkan sâlibe-i külliyye aks olunur.",
                    "Transpose premises to Figure 1 and convert the universal negative conclusion.",
                )
            ]
        elif pair in ((Form.A, Form.E), (Form.I, Form.E)):
            conc_form = Form.O
            if mjm.id in _DHATI_DAWAM:
                conc_mod = get_modality("daima_mutlaqa")
            else:
                # All majors left here are descriptional. A mashrūṭa excludes M in every world for as long as
                # something is P, so even a merely possible M is at some time actually not P: the conclusion
                # keeps the strength of the ordinary conversion and does not fall to a bare possibility.
                conv_min = ImmediateInferenceEngine().convert_simple(syl.minor).converse
                if conv_min is None:  # a possible minor, admitted only in the Fārābī column
                    conv_min = self.imm.convert_simple(syl.minor).converse
                assert conv_min is not None
                strip_ld = {"hiniyya_la_daima": "hiniyya_mutlaqa"}
                conc_mod = get_modality(strip_ld.get(conv_min.modality.id, conv_min.modality.id))
            proof_method = "aks_muqaddimatayn"
            steps = [
                ProofStep(
                    1, "aks_muqaddimatayn",
                    f"نعكس كلتا المقدمتين عكساً مستوياً فيرتد إلى الشكل الأول (Ferio) فينتج {conc_form.value} ({conc_mod.label.ar}).",
                    f"Mukaddimeteyn aks-i müstevî ile çevrilip Şekl-i Evvel (Ferio)'ya ircâ olunur -> {conc_form.value} ({conc_mod.label.tr}).",
                    f"Convert both premises via ʿAks Mustawī to reduce to Figure 1 (Ferio) -> {conc_form.value} ({conc_mod.label.en}).",
                )
            ]
        elif pair == (Form.O, Form.A):
            if mjm.id not in _SIX_MUNAKISE_E:
                return self._sterile(
                    syl, mood_name, "F4_MOOD6_COND",
                    "الشرط الرابع للرابع: في الضرب السادس يجب كون الكبرى من القضايا الست المنعكسة.",
                    "Şekl-i Râbi‘in 4. şartı: 6. darbda kübrâ altı mün‘akiseden olmalıdır.",
                    "Figure 4 Mood 6 condition failed: major must be one of the 6 mün‘akise modalities.",
                )
            conv_min = self.imm.convert_simple(syl.minor).converse
            assert conv_min is not None
            f2_res = self._eval_fig2(
                Syllogism(Figure.SECOND, conv_min, syl.major),
                "Baroco (Reduced from Fig 4 Mood 6)",
            )
            assert f2_res.is_productive and f2_res.conclusion is not None
            conc_form = f2_res.conclusion.form
            conc_mod = f2_res.conclusion.modality
            proof_method = "aks_sughra"
            steps = [
                ProofStep(
                    1, "aks_sughra_o",
                    f"نعكس الصغرى الجزئية السالبة الخاصة إلى ({conv_min.render('ar')}) فيرتد إلى الشكل الثاني (Baroco).",
                    f"Hâssa suğrâ aks-i müstevî ile ({conv_min.render('tr')}) olup Şekl-i Sânî (Baroco)'ya ircâ edilir.",
                    f"Convert khāṣṣa O-minor to ({conv_min.render('en')}), reducing to Figure 2 (Baroco).",
                ),
                *f2_res.proof_steps,
            ]
        elif pair == (Form.A, Form.O):
            conv_maj = self.imm.convert_simple(syl.major).converse
            assert conv_maj is not None
            f3_res = self._eval_fig3(
                Syllogism(Figure.THIRD, syl.minor, conv_maj),
                "Bocardo (Reduced from Fig 4 Mood 7)",
            )
            assert f3_res.is_productive and f3_res.conclusion is not None
            conc_form = f3_res.conclusion.form
            conc_mod = f3_res.conclusion.modality
            proof_method = "aks_kubra"
            steps = [
                ProofStep(
                    1, "aks_kubra_o",
                    f"نعكس الكبرى الجزئية السالبة الخاصة إلى ({conv_maj.render('ar')}) فيرتد إلى الشكل الثالث (Bocardo).",
                    f"Hâssa kübrâ aks-i müstevî ile ({conv_maj.render('tr')}) olup Şekl-i Sâlis (Bocardo)'e ircâ edilir.",
                    f"Convert khāṣṣa O-major to ({conv_maj.render('en')}), reducing to Figure 3 (Bocardo).",
                ),
                *f3_res.proof_steps,
            ]
        else:
            if mm.id not in _KHASSA_CONVERTIBLE_O or mjm.id not in _SIX_MUNAKISE_E:
                return self._sterile(
                    syl, mood_name, "F4_MOOD8_COND",
                    "الشرط الخامس للرابع: في الضرب الثامن يجب كون الصغرى إحدى الخاصتين والكبرى من القضايا الست المنعكسة.",
                    "Şekl-i Râbi‘in 5. şartı: 8. darbda suğrâ iki hâssadan biri, kübrâ da altı mün‘akiseden olmalıdır.",
                    "Figure 4 Mood 8 requires minor E in {mashrūṭa khāṣṣa, ʿurfiyya khāṣṣa} and major I in the 6 mün‘akise.",
                )
            f1_res = self._eval_fig1(
                Syllogism(Figure.FIRST, syl.major, syl.minor),
                "Ferio (Transposed from Fig 4 Mood 8)",
            )
            assert f1_res.is_productive and f1_res.conclusion is not None
            conc_f1 = f1_res.conclusion
            if mjm.id in _DHATI_DAWAM:
                conc_mod = get_modality("daima_mutlaqa")
            else:
                conv_conc = self.imm.convert_simple(conc_f1).converse
                assert conv_conc is not None
                conc_mod = conv_conc.modality
            conc_form = Form.O
            proof_method = "aks_tartib"
            steps = [
                ProofStep(
                    1, "aks_tartib",
                    f"نعكس الترتيب ليصبح شكلاً أولاً (Ferio) ينتج ({conc_f1.render('ar')}) ثم تنعكس النتيجة إلى O ({conc_mod.label.ar}).",
                    f"Tertîb aks edilerek Şekl-i Evvel (Ferio)'dan çıkan ({conc_f1.render('tr')}) tekrar aks edilip O ({conc_mod.label.tr}) olur.",
                    f"Transpose to Figure 1 (Ferio) yielding {conc_f1.render('en')}, then convert O-conclusion to ({conc_mod.label.en}).",
                )
            ]

        conclusion = Proposition(syl.minor_term, syl.major_term, conc_form, conc_mod)
        return SyllogismResult(
            figure=syl.figure,
            minor=syl.minor,
            major=syl.major,
            mood_name=mood_name,
            is_productive=True,
            conclusion=conclusion,
            proof_method=proof_method,
            proof_steps=steps,
        )
