"""
Âdâbu'l-Bahs ve'l-Münâzara (آداب البحث والمناظرة) Simulator.

Implements formal Ottoman/Post-Classical Islamic disputation protocol between:
- Mu‘allil (معلّل / İddia Sahibi — Proponent defending a Qiyās)
- Sâ’il (سائل / Mu‘teriz — Questioner raising MEN‘, NAKZ, MU‘ÂRAZA)
- Hakem (حكم / Mîzân — Arbiter adjudicating İFHÂM vs. İLZÂM)

Grounded in Burhān-ı Gelenbevî and Risāle-i Ādāb-ı Gelenbevî, directly coupled to:
- `ImmediateInferenceEngine` (for Men‘ via exact Tanāquḍ of premises)
- `SemanticModelChecker` (for Nakz via finite countermodels)
- `QiyasEngine` (for modal soundness, repair / Def‘-i Men‘, and multi-school checks)
- `DeepMuwajjahatCritic` & `BurhanAnalyzer` (for epistemic matter & causal gaps)
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Any

from .epistemology import BurhanAnalyzer
from .immediate import ImmediateInferenceEngine
from .kalam_critique import CLASSICAL_CASES, DeepMuwajjahatCritic
from .modalities import ModalityLattice
from .semantics import SemanticModelChecker
from .syllogism import LogicSchool, QiyasEngine, Syllogism


class MunazaraMoveKind(str, Enum):
    DAWA = "DAWA"
    MEN = "MEN"
    NAKZ = "NAKZ"
    MUARAZA = "MUARAZA"
    DEF_ISBAT = "DEF_ISBAT"
    DEF_NAKZ = "DEF_NAKZ"
    IFHAM = "IFHAM"
    ILZAM = "ILZAM"


MOVE_METADATA: dict[MunazaraMoveKind, dict[str, str]] = {
    MunazaraMoveKind.DAWA: {
        "ar": "الدعوى والدليل",
        "tr": "Da‘vâ ve Delîl (Mu‘allil'in İddiası)",
        "en": "Claim & Proof (Mu‘allil's Syllogism)",
    },
    MunazaraMoveKind.MEN: {
        "ar": "المنع (مع السند)",
        "tr": "Men‘ (Mukaddimeye İtiraz ve Nakîz İsnadı)",
        "en": "Men‘ (Premise Denial with Sanad / Contradiction)",
    },
    MunazaraMoveKind.NAKZ: {
        "ar": "النقض الإجمالي (بالتخلف)",
        "tr": "Nakz-ı İcmâlî (Semantik Takhalluf / Aksi Misâl)",
        "en": "Naqḍ (Total Refutation via Counterexample)",
    },
    MunazaraMoveKind.MUARAZA: {
        "ar": "المعارضة (إقامة دليل النقيض)",
        "tr": "Mu‘âraza (Karşı Kıyas ile Nakîzi İspat)",
        "en": "Mu‘āraḍa (Counter-Syllogism Proving the Contradiction)",
    },
    MunazaraMoveKind.DEF_ISBAT: {
        "ar": "دفع المنع بإثبات الممنوع",
        "tr": "Def‘u'l-Men‘ (Ta‘dîl-i Cihet veya Mâdde İspatı)",
        "en": "Def‘ al-Man‘ (Defending Blocked Premise via Matter or Modal Repair)",
    },
    MunazaraMoveKind.DEF_NAKZ: {
        "ar": "دفع النقض (الحل والفرق)",
        "tr": "Def‘u'n-Nakz (Hall ve Fark / Kayıt Tahsîsi)",
        "en": "Def‘ al-Naqḍ (Resolving Counterexample via Distinction)",
    },
    MunazaraMoveKind.IFHAM: {
        "ar": "الإفحام (إسكات السائل)",
        "tr": "İfhâm (Sâ’il'in İskâtı — Delîl Gâlip)",
        "en": "Ifḥām (Questioner Silenced — Proponent Prevails)",
    },
    MunazaraMoveKind.ILZAM: {
        "ar": "الإلزام (إفحام المعلّل)",
        "tr": "İlzâm (Mu‘allil'in İlzâmı — İtiraz Gâlip)",
        "en": "Ilzām (Proponent Refuted — Objection Prevails)",
    },
}

_NON_YAQINI_MATTERS = {
    "meshurat",
    "musellemat",
    "makbulat",
    "maznunat",
    "muhayyelat",
    "mevhumat",
    "cehliyye",
}


@dataclass(slots=True)
class MunazaraTurn:
    turn_number: int
    speaker: str
    move: MunazaraMoveKind
    target: str
    title_ar: str
    title_tr: str
    title_en: str
    body_tr: str
    body_en: str
    formal_artifact: dict[str, Any] | None = None

    def as_dict(self) -> dict[str, Any]:
        return {
            "turn_number": self.turn_number,
            "speaker": self.speaker,
            "move": self.move.value,
            "target": self.target,
            "title_ar": self.title_ar,
            "title_tr": self.title_tr,
            "title_en": self.title_en,
            "body_tr": self.body_tr,
            "body_en": self.body_en,
            "formal_artifact": self.formal_artifact,
        }


class MunazaraEngine:
    """Interactive and automated Âdâbu'l-Bahs ve'l-Münâzara disputation engine."""

    def __init__(self) -> None:
        self.imm = ImmediateInferenceEngine()
        self.critic = DeepMuwajjahatCritic()
        self.checker = SemanticModelChecker()
        self.burhan = BurhanAnalyzer()
        self.lattice = ModalityLattice()

    @staticmethod
    def _build_syl(
        figure: int,
        subject: str,
        middle: str,
        predicate: str,
        minor_form: str,
        minor_modality: str,
        major_form: str,
        major_modality: str,
    ) -> Syllogism:
        return DeepMuwajjahatCritic._build_syl(
            figure, subject, middle, predicate, minor_form, minor_modality, major_form, major_modality
        )

    def _resolve_params(
        self,
        *,
        case_id: str | None = None,
        figure: int = 1,
        subject: str = "S",
        middle: str = "M",
        predicate: str = "P",
        minor_form: str = "A",
        minor_modality: str = "mutlaqa_amma",
        major_form: str = "A",
        major_modality: str = "daruriyya_mutlaqa",
        minor_matter: str = "nazariyyat",
        major_matter: str = "evveliyat",
        causal_role: str = "cause_reality_and_mind",
        equivocal_middle: bool = False,
    ) -> dict[str, Any]:
        case = CLASSICAL_CASES.get(case_id) if case_id else None
        if case is not None:
            return {
                "case": case,
                "case_id": case.id,
                "figure": case.figure,
                "subject": case.subject,
                "middle": case.middle,
                "predicate": case.predicate,
                "minor_form": case.minor_form,
                "minor_modality": case.minor_modality,
                "major_form": case.major_form,
                "major_modality": case.major_modality,
                "minor_matter": case.minor_matter,
                "major_matter": case.major_matter,
                "causal_role": case.causal_role,
                "equivocal_middle": getattr(case, "equivocal_middle", equivocal_middle),
            }
        return {
            "case": None,
            "case_id": None,
            "figure": figure,
            "subject": subject,
            "middle": middle,
            "predicate": predicate,
            "minor_form": minor_form,
            "minor_modality": minor_modality,
            "major_form": major_form,
            "major_modality": major_modality,
            "minor_matter": minor_matter,
            "major_matter": major_matter,
            "causal_role": causal_role,
            "equivocal_middle": equivocal_middle,
        }

    def _make_turn(
        self,
        turn_number: int,
        speaker: str,
        move: MunazaraMoveKind,
        target: str,
        body_tr: str,
        body_en: str,
        formal_artifact: dict[str, Any] | None = None,
    ) -> MunazaraTurn:
        meta = MOVE_METADATA[move]
        return MunazaraTurn(
            turn_number=turn_number,
            speaker=speaker,
            move=move,
            target=target,
            title_ar=meta["ar"],
            title_tr=meta["tr"],
            title_en=meta["en"],
            body_tr=body_tr,
            body_en=body_en,
            formal_artifact=formal_artifact,
        )

    def apply_move(
        self,
        *,
        move: MunazaraMoveKind | str,
        target: str = "major",
        turn_number: int = 1,
        case_id: str | None = None,
        figure: int = 1,
        subject: str = "S",
        middle: str = "M",
        predicate: str = "P",
        minor_form: str = "A",
        minor_modality: str = "mutlaqa_amma",
        major_form: str = "A",
        major_modality: str = "daruriyya_mutlaqa",
        minor_matter: str = "nazariyyat",
        major_matter: str = "evveliyat",
        causal_role: str = "cause_reality_and_mind",
        equivocal_middle: bool = False,
    ) -> dict[str, Any]:
        mv = MunazaraMoveKind(move.upper() if isinstance(move, str) else move.value)
        params = self._resolve_params(
            case_id=case_id,
            figure=figure,
            subject=subject,
            middle=middle,
            predicate=predicate,
            minor_form=minor_form,
            minor_modality=minor_modality,
            major_form=major_form,
            major_modality=major_modality,
            minor_matter=minor_matter,
            major_matter=major_matter,
            causal_role=causal_role,
            equivocal_middle=equivocal_middle,
        )
        case = params["case"]
        syl = self._build_syl(
            params["figure"], params["subject"], params["middle"], params["predicate"],
            params["minor_form"], params["minor_modality"], params["major_form"], params["major_modality"],
        )
        eng = QiyasEngine(school=LogicSchool.SHAMSIYYA_GELENBEVI)
        eval_res = eng.evaluate(syl)
        ep_res = self.burhan.evaluate(
            syl,
            minor_matter=params["minor_matter"],
            major_matter=params["major_matter"],
            causal_role=params["causal_role"],
            equivocal_middle=params["equivocal_middle"],
        )
        art_id = ep_res["art"]["id"]
        art_tr = ep_res["art"]["tr"]
        art_en = ep_res["art"]["en"]

        if mv == MunazaraMoveKind.DAWA:
            conc_tr = eval_res.conclusion.render("tr") if eval_res.conclusion else "Akîm (Netîce yok)"
            conc_en = eval_res.conclusion.render("en") if eval_res.conclusion else "Sterile (No valid conclusion)"
            turn = self._make_turn(
                turn_number,
                "Mu‘allil",
                mv,
                "whole",
                (
                    f"Da‘vâmızı Şekl-{params['figure']} kıyâsı ile kuruyoruz: "
                    f"Suğrâ [{syl.minor.render('tr')}], Kübrâ [{syl.major.render('tr')}]. "
                    f"Netîce: [{conc_tr}]."
                ),
                (
                    f"We establish our claim via Figure {params['figure']} syllogism: "
                    f"Minor [{syl.minor.render('en')}], Major [{syl.major.render('en')}]. "
                    f"Conclusion: [{conc_en}]."
                ),
                formal_artifact={
                    "minor": syl.minor.as_dict(),
                    "major": syl.major.as_dict(),
                    "conclusion": eval_res.conclusion.as_dict() if eval_res.conclusion else None,
                    "is_productive": eval_res.is_productive,
                },
            )
            next_moves = ["MEN", "NAKZ", "MUARAZA"]
        elif mv == MunazaraMoveKind.MEN:
            prem_key = "minor" if target == "minor" else "major"
            prem = syl.minor if prem_key == "minor" else syl.major
            matter_key = params["minor_matter"] if prem_key == "minor" else params["major_matter"]
            contrad = self.imm.contradict(prem)
            sanad_tr = f"Nakîz senedi: {contrad.contradictory.render('tr')}"
            sanad_en = f"Sanad (exact contradiction): {contrad.contradictory.render('en')}"
            sanad_dict = contrad.contradictory.as_dict()

            matter_weak = matter_key in _NON_YAQINI_MATTERS
            prem_label_tr = "Suğrâ" if prem_key == "minor" else "Kübrâ"
            prem_label_en = "Minor" if prem_key == "minor" else "Major"
            weak_note_tr = (
                f" Zîrâ {prem_label_tr} mâddesi '{matter_key}' cinsindendir (yakînî/burhânî değildir)."
                if matter_weak
                else f" {prem_label_tr} mâddesi '{matter_key}' olsa da tasdîkî delîl talep olunur."
            )
            weak_note_en = (
                f" Moreover, its epistemic matter '{matter_key}' is non-demonstrative (not yaqīnī)."
                if matter_weak
                else f" Although its matter is '{matter_key}', a formal proof (sanad) is demanded."
            )
            turn = self._make_turn(
                turn_number,
                "Sâ’il",
                mv,
                prem_key,
                f"{prem_label_tr} mukaddimesini [{prem.render('tr')}] men‘ ediyoruz.{weak_note_tr} {sanad_tr}.",
                f"We block (men‘) the {prem_label_en} premise [{prem.render('en')}].{weak_note_en} {sanad_en}.",
                formal_artifact={"blocked_premise": prem_key, "matter": matter_key, "contradiction": sanad_dict},
            )
            next_moves = ["DEF_ISBAT", "NAKZ", "ILZAM"]
        elif mv == MunazaraMoveKind.NAKZ:
            ce = None
            if eval_res.is_productive and eval_res.conclusion is not None:
                ce = self.checker.find_syllogism_counterexample(syl.minor, syl.major, eval_res.conclusion)
            equiv_tr = case.equivocation_note_tr if case else ""
            equiv_en = case.equivocation_note_en if case else ""
            if ce is not None:
                ce_dict = ce.as_dict()
                n_worlds = len(ce_dict["model"].get("worlds", []))
                turn = self._make_turn(
                    turn_number,
                    "Sâ’il",
                    mv,
                    "conclusion",
                    (
                        f"Takhalluf tespit edildi! Semantik model taramasında 2 bireyli karşı-model bulundu "
                        f"({n_worlds} âlem). Mukaddimeler doğruyken netîce sâkıt oldu."
                    ),
                    (
                        f"Takhalluf (semantic counterexample) detected! Found a model with {n_worlds} worlds "
                        f"where premises hold and the conclusion fails."
                    ),
                    formal_artifact={"counterexample": ce_dict},
                )
            elif params["equivocal_middle"] or not eval_res.is_productive:
                reason_tr = (
                    "Had-i evsatta iştirâk-ı lafzî / kıyas akîm (dâr-ı takhalluf)"
                    if params["equivocal_middle"] or not eval_res.is_productive
                    else "Müveccehât takhallufu"
                )
                turn = self._make_turn(
                    turn_number,
                    "Sâ’il",
                    mv,
                    "whole",
                    (
                        f"Nakz-ı İcmâlî ({reason_tr}): "
                        + (equiv_tr or eval_res.failure_reason_tr or "Kıyâs şeklen veya ciheten mâlûldür.")
                    ),
                    (
                        f"Total Refutation (Naqḍ): "
                        + (equiv_en or eval_res.failure_reason_en or "Syllogism suffers from formal or modal failure.")
                    ),
                    formal_artifact={
                        "fallacy_code": eval_res.fallacy_code,
                        "equivocal_middle": params["equivocal_middle"],
                    },
                )
            else:
                weak_mods = []
                if syl.minor.modality.has_la_dawam or syl.major.modality.has_la_dawam:
                    weak_mods.append("lâ-devâm kaydı")
                if art_id != "burhan":
                    weak_mods.append(f"Beş San‘at = {art_tr}")
                mod_note_tr = (
                    f" ({', '.join(weak_mods)}) üzerinden cihet/mâdde takhallufu iddia ediyoruz."
                    if weak_mods
                    else " Süreklilik (devâm) veya zarûret kaydına karşı semantik takhalluf arıyoruz — 2 bireyli model taramasında formel takhalluf çıkmadı (0 aksi misâl)."
                )
                mod_note_en = (
                    f" Claiming epistemic/modal mismatch via {', '.join(weak_mods)}."
                    if weak_mods
                    else " Probing for semantic counterexample — 0 countermodels found in finite modal search."
                )
                turn = self._make_turn(
                    turn_number,
                    "Sâ’il",
                    mv,
                    "conclusion",
                    f"Nakz teşebbüsü:{mod_note_tr}",
                    f"Naqḍ attempt:{mod_note_en}",
                    formal_artifact={"counterexample_found": False, "five_art": art_id},
                )
            next_moves = ["DEF_NAKZ", "MUARAZA", "IFHAM"]
        elif mv == MunazaraMoveKind.MUARAZA:
            cs_spec = case.counter_syllogism if case else None
            if cs_spec is not None:
                cs = self._build_syl(
                    cs_spec["figure"],
                    cs_spec["subject"],
                    cs_spec["middle"],
                    cs_spec["predicate"],
                    cs_spec["minor_form"],
                    cs_spec["minor_modality"],
                    cs_spec["major_form"],
                    cs_spec["major_modality"],
                )
                cs_res = eng.evaluate(cs)
                cs_conc_tr = cs_res.conclusion.render("tr") if cs_res.conclusion else "Akîm"
                cs_conc_en = cs_res.conclusion.render("en") if cs_res.conclusion else "Sterile"
                cs_lbl_tr = cs_spec.get("label_tr", cs_spec.get("title_tr", "Karşı Kıyas"))
                cs_lbl_en = cs_spec.get("label_en", cs_spec.get("title_en", "Counter-Syllogism"))
                turn = self._make_turn(
                    turn_number,
                    "Sâ’il",
                    mv,
                    "conclusion",
                    (
                        f"Mu‘âraza ({cs_lbl_tr}): "
                        f"[{cs.minor.render('tr')}] + [{cs.major.render('tr')}] ⊢ [{cs_conc_tr}]."
                    ),
                    (
                        f"Mu‘āraḍa ({cs_lbl_en}): "
                        f"[{cs.minor.render('en')}] + [{cs.major.render('en')}] ⊢ [{cs_conc_en}]."
                    ),
                    formal_artifact={
                        "counter_minor": cs.minor.as_dict(),
                        "counter_major": cs.major.as_dict(),
                        "counter_conclusion": cs_res.conclusion.as_dict() if cs_res.conclusion else None,
                    },
                )
            else:
                target_prop = eval_res.conclusion or syl.major
                contr = self.imm.contradict(target_prop)
                opp_tr = contr.contradictory.render("tr")
                opp_en = contr.contradictory.render("en")
                turn = self._make_turn(
                    turn_number,
                    "Sâ’il",
                    mv,
                    "conclusion",
                    f"Mu‘âraza: Karşı delîl ile netîcenin nakîzini ({opp_tr}) mukâbil kıyasla kuruyoruz.",
                    f"Mu‘āraḍa: We establish the negation of your conclusion ({opp_en}) via an independent counter-proof.",
                    formal_artifact={"opposed_target": opp_tr},
                )
            next_moves = ["DEF_ISBAT", "ILZAM", "IFHAM"]
        elif mv == MunazaraMoveKind.DEF_ISBAT:
            repairs = [] if eval_res.is_productive else eng.suggest_repairs(syl, max_suggestions=3)
            if repairs:
                rep = repairs[0]
                turn = self._make_turn(
                    turn_number,
                    "Mu‘allil",
                    mv,
                    rep["edit_target"],
                    (
                        f"Def‘u'l-Men‘ (Cihet/Sûr Tamîri): '{rep['description']['tr']}' tatbîk edilerek kıyâs üretken kılınır -> "
                        f"yeni netîce: [{rep['conclusion']['rendered']['tr']}]."
                    ),
                    (
                        f"Def‘ al-Man‘ (Modal/Form Repair): Applying '{rep['description']['en']}' makes the syllogism productive -> "
                        f"new conclusion: [{rep['conclusion']['rendered']['en']}]."
                    ),
                    formal_artifact={"repair": rep},
                )
            else:
                weaker = [
                    m.id
                    for m in self.lattice.ancestors(
                        syl.major.modality if target != "minor" else syl.minor.modality
                    )[:4]
                ]
                turn = self._make_turn(
                    turn_number,
                    "Mu‘allil",
                    mv,
                    target,
                    (
                        f"Def‘u'l-Men‘: İtiraz edilen mukaddime ({ep_res['burhan_explanation']['tr']}) esâsınca müdelleldir; "
                        f"cihet en az {weaker} mertebesinde sabittir."
                    ),
                    (
                        f"Def‘ al-Man‘: The contested premise is warranted ({ep_res['burhan_explanation']['en']}); "
                        f"it holds at least down to {weaker} in the modality lattice."
                    ),
                    formal_artifact={"entailed_modalities": weaker, "five_art": art_id},
                )
            next_moves = ["NAKZ", "MUARAZA", "IFHAM", "ILZAM"]
        elif mv == MunazaraMoveKind.DEF_NAKZ:
            strong_points_tr = " ".join(case.modal_critique_points_tr[:2]) if case else ""
            strong_points_en = " ".join(case.modal_critique_points_en[:2]) if case else ""
            turn = self._make_turn(
                turn_number,
                "Mu‘allil",
                mv,
                "whole",
                (
                    f"Def‘u'n-Nakz (Hall ve Fark): Şâhit gösterilen misâlde cihet farkı (lâ-devâm / imkân-zarûret ayrımı) mevcuttur. "
                    + (strong_points_tr or f"Şekl-{params['figure']} kaidesince 0 aksi model bulunmuştur.")
                ),
                (
                    f"Def‘ al-Naqḍ (Hall & Farq): The alleged counterexample conflates distinct modal scopes. "
                    + (strong_points_en or f"Under Figure {params['figure']} modal rules, 0 semantic countermodels exist.")
                ),
                formal_artifact={"is_productive": eval_res.is_productive, "proof_method": eval_res.proof_method},
            )
            next_moves = ["IFHAM", "ILZAM", "MUARAZA"]
        elif mv in (MunazaraMoveKind.IFHAM, MunazaraMoveKind.ILZAM):
            has_ce = False
            if eval_res.is_productive and eval_res.conclusion is not None:
                has_ce = self.checker.find_syllogism_counterexample(syl.minor, syl.major, eval_res.conclusion) is not None
            fails = (not eval_res.is_productive) or has_ce or params["equivocal_middle"] or (art_id != "burhan")
            if mv == MunazaraMoveKind.IFHAM and not fails:
                body_tr = (
                    f"Hüküm — İFHÂM: Kıyâs şeklen ve ciheten sâlim ({eval_res.mood_name}), semantik karşı-model 0 ve mâddesi Burhân derecesindedir. "
                    f"Sâ’il iskât olundu."
                )
                body_en = (
                    f"Verdict — IFḤĀM: Syllogism is formally and modally sound ({eval_res.mood_name}), 0 countermodels, "
                    f"and demonstrative (Burhān). The Sā’il is silenced."
                )
            elif mv == MunazaraMoveKind.IFHAM and fails:
                body_tr = (
                    f"Mu‘allil İfhâm talep etse de Hakem uyarır: tam burhân şartları henüz dolmamıştır "
                    f"(Üretken={eval_res.is_productive}, San‘at={art_tr}, İştirâk={params['equivocal_middle']})."
                )
                body_en = (
                    f"Proponent calls Ifḥām, yet Hakem notes incomplete demonstrative conditions "
                    f"(Productive={eval_res.is_productive}, Art={art_en}, Equivocal={params['equivocal_middle']})."
                )
            else:
                body_tr = (
                    f"Hüküm — İLZÂM: Sâ’il'in men‘/nakz/mu‘âraza itirazları netîcesinde delîlin sınırı açığa çıktı "
                    f"(Üretken={eval_res.is_productive}, Beş San‘at={art_tr}, İştirâk={params['equivocal_middle']}). "
                    f"Mu‘allil yeni cihet/mâdde ile tashîhe mecburdur."
                )
                body_en = (
                    f"Verdict — ILZĀM: Through Sā’il's objections, the proof's limits are exposed "
                    f"(Productive={eval_res.is_productive}, Art={art_en}, Equivocal={params['equivocal_middle']}). "
                    f"Mu‘allil must revise modality or matter."
                )
            turn = self._make_turn(
                turn_number,
                "Hakem",
                mv,
                "whole",
                body_tr,
                body_en,
                formal_artifact={"verdict": mv.value, "is_sound_burhan": not fails},
            )
            next_moves = []
        else:
            raise ValueError(f"Unsupported move: {mv}")

        return {
            "turn": turn.as_dict(),
            "recommended_next_moves": next_moves,
            "is_terminal": mv in (MunazaraMoveKind.IFHAM, MunazaraMoveKind.ILZAM),
            "context": {
                "case_id": params["case_id"],
                "figure": params["figure"],
                "mood_name": eval_res.mood_name,
                "is_productive": eval_res.is_productive,
                "five_art": art_id,
                "equivocal_middle": params["equivocal_middle"],
            },
        }

    def simulate_disputation(
        self,
        *,
        case_id: str | None = None,
        figure: int = 1,
        subject: str = "S",
        middle: str = "M",
        predicate: str = "P",
        minor_form: str = "A",
        minor_modality: str = "mutlaqa_amma",
        major_form: str = "A",
        major_modality: str = "daruriyya_mutlaqa",
        minor_matter: str = "nazariyyat",
        major_matter: str = "evveliyat",
        causal_role: str = "cause_reality_and_mind",
        equivocal_middle: bool = False,
    ) -> dict[str, Any]:
        params = self._resolve_params(
            case_id=case_id,
            figure=figure,
            subject=subject,
            middle=middle,
            predicate=predicate,
            minor_form=minor_form,
            minor_modality=minor_modality,
            major_form=major_form,
            major_modality=major_modality,
            minor_matter=minor_matter,
            major_matter=major_matter,
            causal_role=causal_role,
            equivocal_middle=equivocal_middle,
        )
        kw = {k: v for k, v in params.items() if k != "case"}

        turns: list[dict[str, Any]] = []
        r1 = self.apply_move(move=MunazaraMoveKind.DAWA, turn_number=1, **kw)
        turns.append(r1["turn"])

        men_target = (
            "minor"
            if params["minor_matter"] in _NON_YAQINI_MATTERS and params["major_matter"] == "evveliyat"
            else "major"
        )
        r2 = self.apply_move(move=MunazaraMoveKind.MEN, target=men_target, turn_number=2, **kw)
        turns.append(r2["turn"])

        r3 = self.apply_move(move=MunazaraMoveKind.DEF_ISBAT, target=men_target, turn_number=3, **kw)
        turns.append(r3["turn"])

        r4 = self.apply_move(move=MunazaraMoveKind.NAKZ, target="conclusion", turn_number=4, **kw)
        turns.append(r4["turn"])

        r5 = self.apply_move(move=MunazaraMoveKind.DEF_NAKZ, target="whole", turn_number=5, **kw)
        turns.append(r5["turn"])

        turn_idx = 6
        case = params["case"]
        if case and case.counter_syllogism is not None:
            r6 = self.apply_move(move=MunazaraMoveKind.MUARAZA, target="conclusion", turn_number=turn_idx, **kw)
            turns.append(r6["turn"])
            turn_idx += 1

        crit = self.critic.critique(**{k: v for k, v in kw.items() if k != "case_id"}, case_id=params["case_id"])
        has_ce = bool((r4["turn"].get("formal_artifact") or {}).get("counterexample"))
        is_burhan_sound = (
            crit["primary_evaluation"]["is_productive"]
            and not has_ce
            and not params["equivocal_middle"]
            and crit["epistemic_audit"]["art"]["id"] == "burhan"
        )
        final_mv = MunazaraMoveKind.IFHAM if (is_burhan_sound and not (case and case.counter_syllogism)) else MunazaraMoveKind.ILZAM
        r_final = self.apply_move(move=final_mv, target="whole", turn_number=turn_idx, **kw)
        turns.append(r_final["turn"])

        return {
            "case_id": params["case_id"],
            "title_tr": case.title_tr if case else f"Şekl-{params['figure']} Münâzarası",
            "title_en": case.title_en if case else f"Figure {params['figure']} Disputation",
            "title_ar": case.title_ar if case else "مناظرة منطقية في الموجهات",
            "verdict": final_mv.value,
            "verdict_tr": MOVE_METADATA[final_mv]["tr"],
            "verdict_en": MOVE_METADATA[final_mv]["en"],
            "turns": turns,
            "critique_summary": {
                "is_productive": crit["primary_evaluation"]["is_productive"],
                "mood_name": crit["primary_evaluation"]["mood_name"],
                "five_art": crit["epistemic_audit"]["art"]["id"],
                "burhan_type": crit["epistemic_audit"]["burhan_kind"],
                "counterexample_found": has_ce,
            },
        }
