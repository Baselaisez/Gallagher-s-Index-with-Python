"""Classical Manṭiq OOP Engines extracted cover-to-cover from:
1. Afḍal al-Dīn al-Khūnajī — Kitāb al-Jumal fī al-Manṭiq (كتاب الجمل في المنطق, Shamela #719)
2. Saʿd al-Dīn al-Taftāzānī — Matn Tahdhīb al-Manṭiq wa-l-Kalām (متن تهذيب المنطق والكلام, pp. 1–128)

Implements 5 formal engines:
- `MadulaEngine`: Maʿdūla (metathetic) vs. Muḥaṣṣala, empty-subject truth asymmetry (Khārijiyya vs. Ḥaqīqiyya vs. Dhihniyya), al-Khūnajī's 4-case opposition table, and Munḥarifa (predicate-quantified) resolution.
- `ShartiAlgebraEngine`: Truth tables, exact Shamela-719 inter-entailments between Muttaṣila & Munfaṣilāt, and 5-class Iqtirānī Sharṭī classifier.
- `IftiradProver`: Formal Burhān al-Iftirāḍ (Ecthesis / instantiation proof) for particular premises across Figures 1–4.
- `TamthilIstiqraEngine`: Dawarān (wujūdan wa-ʿadaman concomitant variation), Sibr wa-Taqsīm (eliminative disjunction), and Istiqrāʾ (complete/incomplete induction).
- `DalalaAndOppositionsEngine`: Signification (Muṭābaqa/Taḍammun/Iltizām), 5 Aqsām al-Imkān (incl. Imkān Akhaṣṣ, Istiqbālī, Istiʿdādī), Taqābul al-Arbaʿa, and 3 Parts of Sciences.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Any

from .propositions import Form, Proposition
from .syllogism import Figure, LogicSchool, QiyasEngine, Syllogism


# ---------------------------------------------------------------------------
# 1. Maʿdūla vs. Muḥaṣṣala, Empty-Subject Rule & Munḥarifa Engine
# ---------------------------------------------------------------------------

class TermStatus(str, Enum):
    MUHASSAL = "muhassal"  # محصّل / Muhassal (positive term)
    MADUL = "madul"        # معدول / Ma‘dûl (privative/negated term: non-P)


class ExistenceReading(str, Enum):
    KHARIJIYYA = "kharijiyya"  # خارجية (external actual existence required for affirmative)
    HAQIQIYYA = "haqiqiyya"    # حقيقية (possible/real essence, al-ʿAnqāʾ if assumed)
    DHIHNIYYA = "dhihniyya"    # ذهنية (mental existence suffices)


class CopulaForm(str, Enum):
    THUNAIYYA = "thunaiyya"    # ثنائية (bipartite: "Zayd non-seeing" — needs intention)
    THULATHIYYA = "thulathiyya"# ثلاثية (tripartite explicit rābiṭa)


@dataclass(frozen=True, slots=True)
class MadulaProposition:
    subject: str
    predicate: str
    affirmative: bool
    subject_status: TermStatus = TermStatus.MUHASSAL
    predicate_status: TermStatus = TermStatus.MUHASSAL
    existence_reading: ExistenceReading = ExistenceReading.KHARIJIYYA
    copula: CopulaForm = CopulaForm.THULATHIYYA

    def render(self, lang: str = "en") -> str:
        s_txt = f"non-{self.subject}" if self.subject_status == TermStatus.MADUL else self.subject
        if lang == "tr":
            s_txt = f"{self.subject}-olmayan" if self.subject_status == TermStatus.MADUL else self.subject
            p_txt = f"{self.predicate}-olmayan" if self.predicate_status == TermStatus.MADUL else self.predicate
            cop = "dır" if self.affirmative else "değildir"
            return f"{s_txt}, {p_txt} {cop}"
        if lang == "ar":
            s_ar = f"لا {self.subject}" if self.subject_status == TermStatus.MADUL else self.subject
            p_ar = f"لا {self.predicate}" if self.predicate_status == TermStatus.MADUL else self.predicate
            cop = "هو" if self.affirmative else "ليس هو"
            return f"{s_ar} {cop} {p_ar}"
        p_txt = f"non-{self.predicate}" if self.predicate_status == TermStatus.MADUL else self.predicate
        cop = "is" if self.affirmative else "is not"
        return f"{s_txt} {cop} {p_txt}"

    def as_dict(self) -> dict[str, Any]:
        return {
            "subject": self.subject,
            "predicate": self.predicate,
            "affirmative": self.affirmative,
            "subject_status": self.subject_status.value,
            "predicate_status": self.predicate_status.value,
            "existence_reading": self.existence_reading.value,
            "copula": self.copula.value,
            "rendered": {
                "en": self.render("en"),
                "tr": self.render("tr"),
                "ar": self.render("ar"),
            },
        }


class MadulaEngine:
    """Al-Khūnajī (Jumal pp. 1–2) & al-Taftāzānī (Tahdhīb p. 8) Maʿdūla & Munḥarifa Engine."""

    @staticmethod
    def evaluate_truth(
        prop: MadulaProposition,
        *,
        subject_exists: bool,
        subject_has_pred: bool,
    ) -> dict[str, Any]:
        """Truth evaluator enforcing Tahdhīb p. 8 & Jumal pp. 1–2:
        'لا بد في الموجبة من وجود الموضوع محققا وهي الخارجية أو مقدرا فالحقيقية أو ذهنا فالذهنية'
        - Affirmative (whether muḥaṣṣala 'S is P' or maʿdūla 'S is non-P') is FALSE if subject does not exist
          (under Khārijiyya/factual existence).
        - Negative muḥaṣṣala ('S is not P') is TRUE when subject does not exist!
        """
        exists_in_domain = subject_exists or prop.existence_reading == ExistenceReading.DHIHNIYYA
        pred_holds = subject_has_pred if prop.predicate_status == TermStatus.MUHASSAL else (not subject_has_pred)

        if prop.affirmative:
            truth = bool(exists_in_domain and pred_holds)
            reason_en = (
                "Affirmative proposition is FALSE: empty subject lacks existence in the Khārijiyya domain (Tahdhīb p. 8)."
                if not exists_in_domain
                else f"Affirmative holds iff predicate ({prop.predicate_status.value}) matches reality."
            )
            reason_tr = (
                "Mûcebe kaziyye YANLIŞTIR: Mevcut olmayan mevzû (Ankâ vb.) hâricî vücûdda sâbit değildir (Tehzîb s. 8)."
                if not exists_in_domain
                else "Mevzû mevcuttur; doğruluk mahmûlün sübûtuna bağlıdır."
            )
        else:
            # Sāliba: True whenever subject does not exist OR predicate does not hold of existent subject
            truth = (not exists_in_domain) or (not pred_holds)
            reason_en = (
                "Negative proposition is TRUE on empty subject (salb of existence entails absence of predicate, Jumal p. 2)."
                if not exists_in_domain
                else f"Negative holds iff predicate ({prop.predicate_status.value}) fails on the existent subject."
            )
            reason_tr = (
                "Sâlibe kaziyye DOĞRUDUR: Mevzû yoksa ondan mahmûlün selbi sâdıktır (Cümel s. 1–2; Mücebe-i ma‘dûle ile farkı!)."
                if not exists_in_domain
                else "Mevzû mevcuttur; sâlibe mahmûlün bulunmamasıyla doğrudur."
            )

        return {
            "proposition": prop.as_dict(),
            "subject_exists": subject_exists,
            "subject_has_pred": subject_has_pred,
            "truth_value": truth,
            "reason": {"en": reason_en, "tr": reason_tr},
            "citation": "Kitāb al-Jumal (Shamela 719, pp. 1–2); Tahdhīb al-Manṭiq (p. 8)",
        }

    @staticmethod
    def analyze_pair(p1: MadulaProposition, p2: MadulaProposition) -> dict[str, Any]:
        """Exact 4-case square of Maʿdūla / Muḥaṣṣala relations from Jumal p. 1–2."""
        same_status = p1.predicate_status == p2.predicate_status
        same_qual = p1.affirmative == p2.affirmative

        if same_status and not same_qual:
            rel = "tanaqud"
            desc_tr = "Tenâkuz: İki kaziyye tahsîl veya udûlde aynı, keyfiyette muhâliftir (biri doğruysa diğeri mutlaka yanlıştır)."
            desc_en = "Contradiction (Tanāquḍ): Identical term status, opposite quality — exactly one is true."
            decidable_empty = "exactly_one_true"
        elif (not same_status) and p1.affirmative and p2.affirmative:
            rel = "maniat_al_jam"
            desc_tr = "Mâni‘atü'l-Cem (Ta‘ânud fi'l-Îcâb): İki mûcebe (muhassala ve ma‘dûle) aynı anda doğru olamaz; fakat mevzû yokken ikisi de YANLIŞ olabilir!"
            desc_en = "Incompatibility in truth (Contraries / Māniʿat al-Jamʿ): cannot both be true; BOTH are FALSE if subject does not exist (Jumal p. 1)."
            decidable_empty = "both_false"
        elif (not same_status) and (not p1.affirmative) and (not p2.affirmative):
            rel = "maniat_al_khuluww"
            desc_tr = "Mâni‘atü'l-Huluv (Ta‘ânud fi's-Selb): İki sâlibe aynı anda yanlış olamaz; mevzû yokken ikisi de DOĞRU olur!"
            desc_en = "Incompatibility in falsehood (Subcontraries / Māniʿat al-Khuluww): cannot both be false; BOTH are TRUE if subject does not exist (Jumal p. 1)."
            decidable_empty = "both_true"
        else:
            # Opposite quality AND different predicate status -> affirmative is strictly narrower (akhaṣṣ muṭlaqan)
            rel = "akhass_mutlaqan"
            aff_prop = p1 if p1.affirmative else p2
            neg_prop = p2 if p1.affirmative else p1
            desc_tr = (
                f"Umûm ve Husûs Mutlak (A‘amm ve Ehass): Mûcebe ({aff_prop.render('tr')}), "
                f"sâlibeden ({neg_prop.render('tr')}) mutlak olarak daha özeldir; mûcebe her doğru olduğunda sâlibe doğrudur ama aksi gerekmez (Jumal s. 2)!"
            )
            desc_en = (
                f"Subaltern / Strictly Narrower (Akhaṣṣ Muṭlaqan): Affirmative ({aff_prop.render('en')}) entails "
                f"negative ({neg_prop.render('en')}), NOT conversely (Jumal p. 2)."
            )
            decidable_empty = "affirmative_false_negative_true"

        return {
            "p1": p1.as_dict(),
            "p2": p2.as_dict(),
            "relation": rel,
            "on_empty_subject": decidable_empty,
            "description": {"en": desc_en, "tr": desc_tr},
            "citation": "Kitāb al-Jumal fī al-Manṭiq (Shamela 719, pp. 1–2)",
        }

    @staticmethod
    def analyze_munharifa(
        subject: str,
        predicate: str,
        subject_quant: str = "kull",
        pred_quant: str = "kull",
        affirmative: bool = True,
    ) -> dict[str, Any]:
        """Predicate-quantified (Munḥarifa / المنحرفة) analysis per Jumal p. 2."""
        unnatural = pred_quant in ("kull", "la_shay", "bad")
        if affirmative and pred_quant == "kull":
            equiv_tr = f"'{subject}', '{predicate}' fertlerinin tamamıyla özdeş olmak zorundadır (yalnız hakîkati tek şahısta münhasır ise sâdık)."
            equiv_en = f"Every {subject} is identical with EVERY individual of {predicate} (typically false unless {predicate} is singleton/impossible)."
        elif (not affirmative) and pred_quant == "bad":
            equiv_tr = f"Bazı {predicate} fertleri {subject}'ten selbedilmiştir — ekseriyetle mümkin/sâdık."
            equiv_en = f"Not all {predicate} are {subject} — converted partial negative."
        else:
            equiv_tr = f"Mahmûlün başında sûr ({pred_quant}) bulunduğundan kaziyye 'Münharife' sayılır (Cümel s. 2)."
            equiv_en = f"Quantifier ({pred_quant}) attached to predicate creates a Munḥarifa (deviant) proposition (Jumal p. 2)."
        return {
            "is_munharifa": unnatural,
            "subject": subject,
            "predicate": predicate,
            "subject_quant": subject_quant,
            "pred_quant": pred_quant,
            "affirmative": affirmative,
            "canonical_analysis": {"tr": equiv_tr, "en": equiv_en},
            "citation": "Kitāb al-Jumal (Shamela 719, p. 2: الضابط في المنحرفة)",
        }


# ---------------------------------------------------------------------------
# 2. Al-Khūnajī's Sharṭiyyāt Boolean Algebra & Inter-Entailments
# ---------------------------------------------------------------------------

class ShartiAlgebraEngine:
    """Truth tables, inter-entailments (Istilzāmāt al-Sharṭiyyāt), and 5-class Iqtirānī rules (Jumal pp. 3–4)."""

    @staticmethod
    def truth_table(kind: str, *, negated: bool = False) -> list[dict[str, Any]]:
        rows: list[dict[str, Any]] = []
        for p_val in (True, False):
            for q_val in (True, False):
                if kind == "muttasila":
                    base = (not p_val) or q_val
                elif kind == "haqiqiyya":
                    base = (p_val != q_val)
                elif kind == "maniat_al_jam":
                    base = not (p_val and q_val)
                elif kind == "maniat_al_khuluww":
                    base = p_val or q_val
                else:
                    raise ValueError(f"Unknown sharti kind: {kind!r}")
                val = (not base) if negated else base
                rows.append({"P": p_val, "Q": q_val, "truth": val})
        return rows

    @staticmethod
    def inter_entailments(kind: str, p: str = "P", q: str = "Q") -> dict[str, Any]:
        """Exact inter-conversions stated by al-Khūnajī in Kitāb al-Jumal p. 3 lines 82–83."""
        if kind == "muttasila":
            entails = [
                {"kind": "muttasila", "expr": f"Muttasila-Negative-Cons equivalent check: {p} ⇒ ¬(¬{q})", "note_tr": "Mukaddemi aynı, tâlîsi nakîz olan sâlibeye mukâbil istilzâm (Cümel s. 3)."},
                {"kind": "maniat_al_jam", "expr": f"Māniʿat al-Jamʿ({p}, ¬{q})", "note_tr": "Ayn-ı mukaddem ile nakîz-i tâlîden mürekkeb mâni‘atü'l-cem (birbirini mütekâbilen müstelzim)."},
                {"kind": "maniat_al_khuluww", "expr": f"Māniʿat al-Khuluww(¬{p}, {q})", "note_tr": "Nakîz-i mukaddem ile ayn-ı tâlîden mürekkeb mâni‘atü'l-huluv (birbirini müstelzim)."},
            ]
            rule_tr = "Muttasıla (P → Q), Mâni‘atü'l-Cem (P, ¬Q) ve Mâni‘atü'l-Huluv (¬P, Q) ile karşılıklı denk (müte‘âkisen müstelzim) tir; ayrıca P/¬P veya Q/¬Q hakîkî munfasılasından da çıkar."
            rule_en = "Conditional (P → Q) is mutually equivalent with Māniʿat al-Jamʿ(P, ¬Q) and Māniʿat al-Khuluww(¬P, Q) (Jumal p. 3)."
        elif kind == "haqiqiyya":
            entails = [
                {"kind": "muttasila", "expr": f"{p} → ¬{q} (one-way entailment)", "note_tr": "Hakîkî munfasıladan muttasıla doğar ama aksi lâzım değildir (bila aks)."},
                {"kind": "muttasila", "expr": f"¬{p} → {q} (one-way entailment)", "note_tr": "İkinci istilzâm: mukaddemin kalkması tâlîyi gerektirir."},
                {"kind": "maniat_al_jam", "expr": f"Māniʿat al-Jamʿ({p}, {q})", "note_tr": "Hem cem'i hem huluvvu menettiğinden mâni‘atü'l-cemmi içine alır."},
                {"kind": "maniat_al_khuluww", "expr": f"Māniʿat al-Khuluww({p}, {q})", "note_tr": "Mâni‘atü'l-huluvvu da içine alır; fakat ikisinin hakîkiyye olması şart değildir."},
            ]
            rule_tr = "Hakîkiyye munfasıla diğer tüm şartiyyeleri tek taraflı olarak müstelzimdir (Jumal s. 3)."
            rule_en = "Strict Exclusive Disjunction (P ⊕ Q) entails both Māniʿat al-Jamʿ, Māniʿat al-Khuluww, and opposing conditionals (without converse)."
        elif kind == "maniat_al_jam":
            entails = [
                {"kind": "maniat_al_khuluww", "expr": f"Māniʿat al-Khuluww(¬{p}, ¬{q})", "note_tr": "İki cüz'ün nakîzlerinden mürekkeb mâni‘atü'l-huluvvu tek taraflı/de Morgan düzeyinde müstelzimdir."},
                {"kind": "muttasila", "expr": f"{p} → ¬{q}", "note_tr": "Biri doğruysa diğeri mutlaka kalkar (P → ¬Q)."},
                {"kind": "negated_haqiqiyya_note", "expr": f"Entails ¬Māniʿat al-Khuluww({p}, {q})? No, entails ¬(Both {p} & {q})", "note_tr": "Cümel s. 3: Hakîkiyye dışındaki her munfasıla cüzlerin nakîzlerinden diğerini doğurur."},
            ]
            rule_tr = "Mâni‘atü'l-Cem (P, Q) ≡ Mâni‘atü'l-Huluv (¬P, ¬Q) ≡ Muttasıla (P → ¬Q) [De Morgan + Cümel s. 3]."
            rule_en = "Māniʿat al-Jamʿ(P, Q) entails Māniʿat al-Khuluww(¬P, ¬Q) and (P → ¬Q) without converse."
        elif kind == "maniat_al_khuluww":
            entails = [
                {"kind": "maniat_al_jam", "expr": f"Māniʿat al-Jamʿ(¬{p}, ¬{q})", "note_tr": "Nakîzlerinden mürekkeb mâni‘atü'l-cemmi doğurur."},
                {"kind": "muttasila", "expr": f"¬{p} → {q}", "note_tr": "Biri kalkarsa diğeri zorunlu olarak sâbit olur (¬P → Q)."},
            ]
            rule_tr = "Mâni‘atü'l-Huluv (P, Q) ≡ Mâni‘atü'l-Cem (¬P, ¬Q) ≡ (¬P → Q) [Cümel s. 3]."
            rule_en = "Māniʿat al-Khuluww(P, Q) entails Māniʿat al-Jamʿ(¬P, ¬Q) and (¬P → Q)."
        else:
            raise ValueError(f"Unknown sharti kind: {kind!r}")

        return {
            "source_kind": kind,
            "antecedent": p,
            "consequent": q,
            "truth_table": ShartiAlgebraEngine.truth_table(kind),
            "entailments": entails,
            "rule": {"tr": rule_tr, "en": rule_en},
            "citation": "Kitāb al-Jumal fī al-Manṭiq (Shamela 719, p. 3: المتصلة تستلزم...)",
        }

    @staticmethod
    def classify_iqtirani_sharti(type_idx: int, middle_is_complete_part: bool = True) -> dict[str, Any]:
        """5 classes of Hypothetical Conjunctive Syllogisms from Jumal p. 4 & Tahdhīb p. 13."""
        classes = {
            1: ("Muttasılateyn (İki Muttasıladan)", "Two Conditionals", "Yields a conditional linking the two non-shared parts."),
            2: ("Munfasılateyn (İki Munfasıladan)", "Two Disjunctives", "Requires conversion/contraposition into conditionals or incomplete middle via Māniʿat al-Khuluww yielding Māniʿat al-Khuluww."),
            3: ("Muttasıla + Munfasıla", "Conditional + Disjunctive", "Produces conditional or Māniʿat al-Khuluww depending on middle share."),
            4: ("Hamliyye + Muttasıla", "Categorical + Conditional", "Replaces shared categorical consequent/antecedent inside the conditional."),
            5: ("Hamliyye + Munfasıla", "Categorical + Disjunctive (Kıyâs-ı Mukassem)", "Yields Categorical when every disjunct pairs uniformly with the shared result; otherwise Māniʿat al-Khuluww."),
        }
        if type_idx not in classes:
            raise ValueError(f"type_idx must be 1..5, got {type_idx}")
        tr_name, en_name, rule = classes[type_idx]
        part_note = (
            "Middle term is a complete proposition (juzʾ tāmm) -> reduce to productive categorical/conditional figure."
            if middle_is_complete_part
            else "Middle term is an incomplete sub-part -> requires universal premise & Māniʿat al-Khuluww composition."
        )
        return {
            "class_no": type_idx,
            "name": {"tr": tr_name, "en": en_name},
            "middle_is_complete_part": middle_is_complete_part,
            "result_rule_en": rule,
            "part_condition_en": part_note,
            "citation": "Kitāb al-Jumal (Shamela 719, p. 4); Tahdhīb (p. 13)",
        }


# ---------------------------------------------------------------------------
# 3. Formal Burhān al-Iftirāḍ (Ecthesis / Instantiation Proof) Prover
# ---------------------------------------------------------------------------

class IftiradProver:
    """Al-Khūnajī (Jumal p. 3) & Gelenbevî Formal Iftirāḍ (Ecthesis) Prover.

    Given a productive syllogism containing at least one particular premise (I or O),
    introduces a concrete designated witness `D` (تعيين موضوع الجزئية) satisfying the
    particular subject & predicate, converts the particular into universal singular/D
    premises, and derives the conclusion via Figure 1.
    """

    def __init__(self, school: LogicSchool | str = LogicSchool.SHAMSIYYA_GELENBEVI) -> None:
        self.engine = QiyasEngine(school=school)

    def prove_by_iftirad(self, syl: Syllogism, witness_name: str = "D") -> dict[str, Any]:
        base = self.engine.evaluate(syl)
        if not base.is_productive or base.conclusion is None:
            return {
                "applicable": False,
                "reason_en": f"Syllogism is sterile ({base.fallacy_code}); Burhān al-Iftirāḍ requires a productive syllogism.",
                "reason_tr": f"Kıyâs akîmdir ({base.fallacy_code}); Burhân-ı İftirâz yalnızca müntic kıyâslarda uygulanır.",
                "base_result": base.as_dict(),
            }

        has_particular = syl.minor.form.is_particular or syl.major.form.is_particular
        if not has_particular:
            return {
                "applicable": False,
                "reason_en": "Both premises are universal (Kullī); Ecthesis (Iftirāḍ) is only needed for particular premises (I/O) — Jumal p. 3.",
                "reason_tr": "Her iki mukaddime de küllîdir; İftirâz (muayyen şahıs farzı) cüz'î (I/O) mukaddimeler içindir (Cümel s. 3).",
                "base_result": base.as_dict(),
            }

        # Construct witness instantiation depending on which premise is particular
        s = syl.minor_term.name
        m = syl.middle_term.name
        p = syl.major_term.name

        if syl.minor.form.is_particular:
            part_prem = syl.minor
            inst_1 = f"Let {witness_name} instantiate the subject of Minor ({part_prem.subject.name}): ∀{witness_name} is {part_prem.subject.name}"
            inst_2 = (
                f"and ∀{witness_name} {'is' if part_prem.form.is_affirmative else 'is not'} {part_prem.predicate.name} [{part_prem.modality.label.code}]"
            )
            sub_tr = (
                f"Cüz'î Suğrânın ({part_prem.render('tr')}) mevzûundan muayyen bir '{witness_name}' zâtı farz ederiz: "
                f"Her {witness_name}, {part_prem.subject.name}'dir ve Her {witness_name}, {part_prem.predicate.name} "
                f"{'dır' if part_prem.form.is_affirmative else 'değildir'}."
            )
            universal_major_note_tr = f"Bu muayyen '{witness_name}' öncülünü Kübrâ [{syl.major.render('tr')}] ile Şekl-i Evvel'de birleştiririz."
            universal_major_note_en = f"Combine universal witness premise on {witness_name} with Major [{syl.major.render('en')}] in Figure 1 / 3."
        else:
            part_prem = syl.major
            inst_1 = f"Let {witness_name} instantiate Major ({part_prem.subject.name}): ∀{witness_name} is {part_prem.subject.name}"
            inst_2 = (
                f"and ∀{witness_name} {'is' if part_prem.form.is_affirmative else 'is not'} {part_prem.predicate.name} [{part_prem.modality.label.code}]"
            )
            sub_tr = (
                f"Cüz'î Kübrânın ({part_prem.render('tr')}) mevzûundan muayyen bir '{witness_name}' zâtı farz ederiz: "
                f"Her {witness_name}, {part_prem.subject.name}'dir ve Her {witness_name}, {part_prem.predicate.name} "
                f"{'dır' if part_prem.form.is_affirmative else 'değildir'}."
            )
            universal_major_note_tr = f"Suğrâ [{syl.minor.render('tr')}] ile muayyen '{witness_name}' küllîsini birleştirerek Şekl-i Sâlis üzerinden netîceye ulaşırız."
            universal_major_note_en = f"Combine Minor [{syl.minor.render('en')}] with universal {witness_name}-premise yielding particular link."

        steps = [
            {
                "step": 1,
                "rule": "ifti_witness",
                "en": f"Witness Assumption (Iftirāḍ): {inst_1}; {inst_2}.",
                "tr": sub_tr,
                "ar": f"الافتراض: نفرض ذاتاً معينة ({witness_name}) يصدق عليها موضوع القضية الجزئية ومحمولها.",
            },
            {
                "step": 2,
                "rule": "ifti_universal_pair",
                "en": universal_major_note_en,
                "tr": universal_major_note_tr,
                "ar": f"تأليف القياس الكلي من فرض ({witness_name}) والمقدمة الأخرى في الشكل الأول.",
            },
            {
                "step": 3,
                "rule": "ifti_reintegration",
                "en": f"Since {witness_name} is both {s} and {'P' if base.conclusion.form.is_affirmative else 'not-P'}, {base.conclusion.render('en')} holds.",
                "tr": f"'{witness_name}' zâtı hem {s} hem {'P' if base.conclusion.form.is_affirmative else f'{p} olmayan'} olduğundan: {base.conclusion.render('tr')} sâbit olur.",
                "ar": f"إذ وجدت ذات ({witness_name}) تجمع الطرفين، تثبت النتيجة: {base.conclusion.render('ar')}.",
            },
        ]
        return {
            "applicable": True,
            "witness": witness_name,
            "figure": syl.figure.value,
            "mood": base.mood_name,
            "conclusion": base.conclusion.as_dict(),
            "steps": steps,
            "citation": "Kitāb al-Jumal (Shamela 719, p. 3: بالافتراض وذلك بفرض موضوع المقدمة الجزئية معينا لتصير كلية)",
        }


# ---------------------------------------------------------------------------
# 4. Al-Taftāzānī's Tamthīl, Dawarān, Sibr wa-Taqsīm & Istiqrāʾ Engine
# ---------------------------------------------------------------------------

class TamthilIstiqraEngine:
    """Inductive & Analogical Method Engine grounded in Tahdhīb al-Manṭiq (p. 13)."""

    @staticmethod
    def run_dawaran(observations: list[dict[str, bool]], target: str) -> dict[str, Any]:
        """Dawarān (دوران وجوداً وعدماً): evaluates concomitant presence & absence across candidates."""
        if not observations:
            raise ValueError("Observations list cannot be empty.")
        keys = [k for k in observations[0].keys() if k != target]
        candidate_scores: list[dict[str, Any]] = []
        n = len(observations)

        for k in keys:
            w_t = sum(1 for row in observations if row.get(k) and row.get(target))
            w_nt = sum(1 for row in observations if row.get(k) and not row.get(target))
            nw_t = sum(1 for row in observations if (not row.get(k)) and row.get(target))
            nw_nt = sum(1 for row in observations if (not row.get(k)) and (not row.get(target)))
            matches = w_t + nw_nt
            score = round(matches / n, 4)
            is_perfect = (w_nt == 0 and nw_t == 0)
            sufficient_only = (w_nt == 0 and nw_t > 0)
            necessary_only = (w_nt > 0 and nw_t == 0)
            candidate_scores.append({
                "candidate": k,
                "concomitance_score": score,
                "both_present": w_t,
                "present_without_target": w_nt,
                "target_without_candidate": nw_t,
                "both_absent": nw_nt,
                "is_dawaran_tamm": is_perfect,
                "sufficient_only": sufficient_only,
                "necessary_only": necessary_only,
            })

        candidate_scores.sort(key=lambda x: x["concomitance_score"], reverse=True)
        perfect_causes = [c["candidate"] for c in candidate_scores if c["is_dawaran_tamm"]]
        if perfect_causes:
            summary_tr = f"Deverân-ı Tâm tespit edildi (vücûden ve ademen): {', '.join(perfect_causes)} -> zann-ı gâlip / muhtemel illet (Tehzîb s. 13)."
            summary_en = f"Perfect Dawarān (presence & absence) isolated: {', '.join(perfect_causes)} -> candidate cause (Tahdhīb p. 13)."
        else:
            best = candidate_scores[0]["candidate"] if candidate_scores else "none"
            summary_tr = f"Tam deverân çıkan tek vasıf yok; en yüksek iktirân '{best}'."
            summary_en = f"No single factor achieves perfect Dawarān; highest concomitance is '{best}'."

        return {
            "target": target,
            "num_observations": n,
            "perfect_causes": perfect_causes,
            "candidates": candidate_scores,
            "summary": {"tr": summary_tr, "en": summary_en},
            "citation": "Tahdhīb al-Manṭiq (p. 13: والعمدة في طريقه الدوران والترديد)",
        }

    @staticmethod
    def run_sibr_wa_taqsim(candidates: list[dict[str, Any]]) -> dict[str, Any]:
        """Sibr wa-Taqsīm / Tardīd (السبر والتقسيم / الترديد): disjunctive elimination of non-causes."""
        surviving = [c for c in candidates if not c.get("eliminated", False)]
        eliminated = [c for c in candidates if c.get("eliminated", False)]
        if len(surviving) == 1:
            winner = surviving[0]["name"]
            verdict_tr = f"Sibr ü Taksîm (Terdîd) tamamlandı: Diğer ihtimâller ibtâl edilince tek illet olarak '{winner}' taayyün etti."
            verdict_en = f"Sibr wa-Taqsīm isolated the unique surviving cause: '{winner}'."
        elif len(surviving) == 0:
            verdict_tr = "Tüm adaylar ibtâl edildi — hasr eksik (meçhul illet kalmıştır)."
            verdict_en = "All listed candidates were eliminated — disjunction was incomplete (non-exhaustive)."
        else:
            names = ", ".join(c["name"] for c in surviving)
            verdict_tr = f"Henüz tek illete inilmedi; kalan adaylar: {names}."
            verdict_en = f"Multiple candidates still remain uneliminated: {names}."
        return {
            "surviving": surviving,
            "eliminated": eliminated,
            "isolated_cause": surviving[0]["name"] if len(surviving) == 1 else None,
            "verdict": {"tr": verdict_tr, "en": verdict_en},
            "citation": "Tahdhīb al-Manṭiq (p. 13: الترديد والسبر والتقسيم)",
        }

    @staticmethod
    def analyze_istiqra(observed_cases: int, total_species_cases: int | None = None) -> dict[str, Any]:
        if total_species_cases is not None and observed_cases >= total_species_cases and total_species_cases > 0:
            return {
                "kind": "istiqra_tamm",
                "epistemic_level": "yaqin",
                "tr": f"İstikrâ-yı Tâm ({observed_cases}/{total_species_cases}): Tüm cüz'îler tarandığı için yakînî küllî hüküm verir (kıyâs-ı mukassem kuvvetinde).",
                "en": f"Complete Induction ({observed_cases}/{total_species_cases}): exhaustive enumeration yields certainty (yaqīn).",
            }
        return {
            "kind": "istiqra_naqis",
            "epistemic_level": "zann",
            "tr": f"İstikrâ-yı Nâkıs ({observed_cases} misâl): Eksik tarama yalnız zann-ı gâlip verir; yakîn için Burhân gerekir (Tehzîb s. 13).",
            "en": f"Incomplete Induction ({observed_cases} cases): yields probable opinion (zann), not certainty (Tahdhīb p. 13).",
        }


# ---------------------------------------------------------------------------
# 5. Dalāla, 5 Kinds of Imkān, 4 Oppositions & 3 Parts of Sciences
# ---------------------------------------------------------------------------

class DalalaAndOppositionsEngine:
    """Taxonomies from Kitāb al-Jumal pp. 1–2 & Tahdhīb pp. 4–5, 14, 24, 30."""

    @staticmethod
    def get_imkan_taxonomy() -> list[dict[str, str]]:
        return [
            {
                "id": "imkan_amm",
                "ar": "الإمكان العام",
                "tr": "İmkân-ı Âmm",
                "en": "General Possibility",
                "symbolic": "◇P (¬□¬P)",
                "definition_ar": "سلب الضرورة المطلقة عن الجانب المخالف للحكم.",
                "definition_tr": "Muhâlif taraftan zarûret-i mutlakanın selbi (hem mümkin-i hâs hem vâcibi içine alır).",
                "definition_en": "Denial of necessity of the opposite side; compatible with necessity of the affirmed side.",
                "citation": "Jumal p. 2; Tahdhīb p. 24",
            },
            {
                "id": "imkan_khass",
                "ar": "الإمكان الخاص",
                "tr": "İmkân-ı Hâss",
                "en": "Two-Sided Contingency",
                "symbolic": "◇P ∧ ◇¬P",
                "definition_ar": "سلب الضرورة المطلقة عن الطرفين (الوجود والعدم).",
                "definition_tr": "Her iki taraftan da (sübût ve selbden) zarûret-i mutlakanın selbi.",
                "definition_en": "Denial of essential necessity for both affirmation and negation.",
                "citation": "Jumal p. 2; Tahdhīb p. 24",
            },
            {
                "id": "imkan_akhass",
                "ar": "الإمكان الأخص",
                "tr": "İmkân-ı Ehass",
                "en": "Super-Special Possibility",
                "symbolic": "◇P ∧ ◇¬P ∧ ¬□_W P ∧ ¬□_t P",
                "definition_ar": "سلب جميع الضرورات (الذاتية والوصفية والوقتية) عن الطرفين.",
                "definition_tr": "Hem zâtî hem vasfî hem de vaktî tüm zarûretlerin her iki taraftan selbi (Cümel s. 2).",
                "definition_en": "Denial of ALL necessities (essential, description-relative, and temporal) on both sides (Khūnajī).",
                "citation": "Kitāb al-Jumal (Shamela 719, p. 2)",
            },
            {
                "id": "imkan_istiqbali",
                "ar": "الإمكان الاستقبالي",
                "tr": "İmkân-ı İstikbâlî",
                "en": "Future Contingency",
                "symbolic": "F_future(◇P ∧ ◇¬P)",
                "definition_ar": "الإمكان باعتبار الزمان المستقبل وعدم تعين الضرورة بالغير بعدُ.",
                "definition_tr": "Henüz vâki olmamış gelecek zamana nispetle zarûretin taayyün etmemiş oluşu.",
                "definition_en": "Contingency relative to the open future before actualization settles necessity bi-l-ghayr.",
                "citation": "Jumal p. 2; Tahdhīb p. 24",
            },
            {
                "id": "imkan_istidadi",
                "ar": "الإمكان الاستعدادي",
                "tr": "İmkân-ı İsti‘dâdî (Kuvve / Yatkınlık)",
                "en": "Dispositional / Preparatory Possibility",
                "symbolic": "Precondition(M, F_potential P)",
                "definition_ar": "تهيؤ المادة لحصول الشيء باعتبار تحقق الشرائط شيئاً فشيئاً (ويقبل الشدة والضعف).",
                "definition_tr": "Maddenin şartların tedrîcen tahakkukuyla sûreti kabûle yatkınlığı (şiddet ve zaaf kabûl eder — Tehzîb s. 24).",
                "definition_en": "Real dispositional readiness in matter as preconditions accumulate (admits degrees; rejected by Ashʿarīs as an independent pre-condition for creation ex nihilo).",
                "citation": "Tahdhīb al-Manṭiq wa-l-Kalām (p. 24–25)",
            },
        ]

    @staticmethod
    def get_four_oppositions() -> list[dict[str, str]]:
        return [
            {
                "id": "tadayuf",
                "ar": "تقابل التضايف",
                "tr": "Tekâbül-i Tedâyuf (Görelilik)",
                "en": "Correlative Opposition",
                "rule": "Both existential and mutually conceivable together (e.g., Father/Son, Cause/Effect); cannot coexist in the same single respect.",
                "citation": "Tahdhīb al-Kalām (p. 30, 55)",
            },
            {
                "id": "tadadd",
                "ar": "تقابل التضاد",
                "tr": "Tekâbül-i Tezâd (Zıtlık)",
                "en": "Contrariety",
                "rule": "Two positive existential qualities maximally opposed that cannot coexist in one locus, though both may be absent (e.g., Black/White).",
                "citation": "Tahdhīb al-Kalām (p. 30)",
            },
            {
                "id": "malaka_wa_adam",
                "ar": "تقابل العدم والملكة",
                "tr": "Tekâbül-i Adem ve Meleke (Yoksunluk)",
                "en": "Privation & Habit",
                "rule": "Existent faculty vs. its absence ONLY in a subject naturally capable of bearing that faculty (Sight vs. Blindness in an animal, not in a stone).",
                "citation": "Tahdhīb al-Kalām (p. 30)",
            },
            {
                "id": "ijab_wa_salb",
                "ar": "تقابل الإيجاب والسلب (التناقض)",
                "tr": "Tekâbül-i Îcâb ve Selb (Çelişki)",
                "en": "Contradiction",
                "rule": "Strictly exhaustive across every entity and non-entity (existence vs. non-existence; no middle possible).",
                "citation": "Tahdhīb al-Kalām (p. 30); Jumal (p. 2)",
            },
        ]

    @staticmethod
    def classify_signification(
        *,
        whole_meaning: str,
        signified: str,
        is_exact_whole: bool = False,
        is_internal_part: bool = False,
        mentally_entailed: bool = False,
        external_only: bool = False,
    ) -> dict[str, Any]:
        if is_exact_whole:
            kind = "mutabaqa"
            ar, tr, en = "دلالة المطابقة", "Mutâbakat Delâleti", "Signification by Congruence (Muṭābaqa)"
        elif is_internal_part:
            kind = "tadamun"
            ar, tr, en = "دلالة التضمن", "Tazammun Delâleti", "Signification by Containment (Taḍammun)"
        elif mentally_entailed and not external_only:
            kind = "iltizam_dhihni"
            ar, tr, en = "دلالة الالتزام (الذهني)", "İltizâm-ı Zihnî Delâleti", "Signification by Mental Entailment (Iltizām)"
        else:
            kind = "non_significative"
            ar, tr, en = "غير معتبر في الدلالة اللفظية", "Zihnî Lüzûm Yok (Mutâbaka/Tazammun Değil)", "External/non-entailed link fails Iltizām requirement (Jumal p. 1)"
        return {
            "whole_meaning": whole_meaning,
            "signified": signified,
            "kind": kind,
            "labels": {"ar": ar, "tr": tr, "en": en},
            "citation": "Kitāb al-Jumal (p. 1); Tahdhīb (p. 4)",
        }

    @staticmethod
    def describe_science_parts(
        science_name: str,
        subject: str,
        principles: list[str],
        questions: list[str],
    ) -> dict[str, Any]:
        return {
            "science": science_name,
            "mawdu_subject": subject,
            "mabadi_principles": principles,
            "masail_questions": questions,
            "note_en": "Ajzāʾ al-ʿUlūm al-Thalātha (Tahdhīb p. 14): Subject (whose essential accidents are investigated), Principles (definitions + axioms), Questions (demonstrated theorems).",
            "note_tr": "Eczâ-i Ulûm-i Selâse (Tehzîb s. 14): Mevzû (zâtî a‘râzları araştırılan), Mebâdî (hudûd ve mukaddimât), Mesâil (matlûb kaziyyeler).",
        }
