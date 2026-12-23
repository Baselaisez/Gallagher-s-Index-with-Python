"""Modern Symbolic Modal & Temporal Logic Bridge (Kripke / Prior / S5 ↔ Muwajjahāt).

Translates all 15 Post-Classical Islamic Modal Logic (Muwajjahāt / Müveccehât)
propositions and syllogisms into modern quantified modal & temporal logic
(∀x, ∃x, □, ◇, G [always], F [sometimes], □_{t0} [temporal necessity], W(x) [waṣf]),
and contrasts Kripke/S5 systems against Shamsiyya / Burhān-ı Gelenbevî rules.
"""

from __future__ import annotations

from typing import Any

from .modalities import ALL_CORE_MODALITY_IDS, MODALITIES
from .propositions import Form, Proposition
from .syllogism import LogicSchool, QiyasEngine, Syllogism


MODERN_MODALITY_MAP: dict[str, dict[str, str]] = {
    "daruriyya_mutlaqa": {
        "kripke_frame": "T / S4 / S5 (Essentialist De Re)",
        "scope": "de_re_dhati",
        "modern_label_en": "Absolute Essential Necessity (De Re □)",
        "modern_label_tr": "Zâtî Mutlak Zorunluluk (De Re □)",
        "symbolic_a": "∀x (S(x) → □P(x))",
        "symbolic_e": "∀x (S(x) → □¬P(x))",
        "symbolic_i": "∃x (S(x) ∧ □P(x))",
        "symbolic_o": "∃x (S(x) ∧ □¬P(x))",
        "modern_note_en": "Strongest Avicennian modality: predicate belongs to subject's essence in every accessible world/time.",
        "modern_note_tr": "En kuvvetli cihet: mahmûl her mümkün âlemde ve her vakitte mevzûun zâtı için zorunludur (Kripkean de re □).",
    },
    "daima_mutlaqa": {
        "kripke_frame": "Priorian Temporal Kt (Omnitemporal G)",
        "scope": "temporal_dhati",
        "modern_label_en": "Perpetual / Omnitemporal Actuality (G)",
        "modern_label_tr": "Zâtî Devâm / Her Zamanda Fiil (G)",
        "symbolic_a": "∀x (S(x) → G P(x))",
        "symbolic_e": "∀x (S(x) → G ¬P(x))",
        "symbolic_i": "∃x (S(x) ∧ G P(x))",
        "symbolic_o": "∃x (S(x) ∧ G ¬P(x))",
        "modern_note_en": "Holds at all times of the subject's existence (Priorian G) without requiring metaphysical necessity across worlds.",
        "modern_note_tr": "Mevzûun var olduğu tüm zamanlarda (Prior zaman mantığında G) geçerlidir; ancak özsel zorunluluk (□) şartı taşımaz.",
    },
    "mashruta_amma": {
        "kripke_frame": "Conditional / Restricted Necessity (□_W)",
        "scope": "de_re_wasfi",
        "modern_label_en": "Description-Relative Necessity (Waṣfī □)",
        "modern_label_tr": "Vasfî / Şartlı Zorunluluk (□_W)",
        "symbolic_a": "∀x □(W_S(x) → P(x))",
        "symbolic_e": "∀x □(W_S(x) → ¬P(x))",
        "symbolic_i": "∃x □(W_S(x) → P(x))",
        "symbolic_o": "∃x □(W_S(x) → ¬P(x))",
        "modern_note_en": "Parallels Kantian transcendental/conditional necessity and waṣfī scope: necessary while described as S.",
        "modern_note_tr": "Kantçı şartlı/transandantal zorunlulukla paraleldir: zât açısından değil, mevzûun unvânı (W_S) sürdükçe zorunludur.",
    },
    "urfiyya_amma": {
        "kripke_frame": "Restricted Temporal / Nomological Law (G_W)",
        "scope": "de_re_wasfi",
        "modern_label_en": "Description-Relative Perpetuity / Lawlike Regularity (G_W)",
        "modern_label_tr": "Vasfî Devâm / Kanunî Düzenlilik (G_W)",
        "symbolic_a": "∀x G(W_S(x) → P(x))",
        "symbolic_e": "∀x G(W_S(x) → ¬P(x))",
        "symbolic_i": "∃x G(W_S(x) → P(x))",
        "symbolic_o": "∃x G(W_S(x) → ¬P(x))",
        "modern_note_en": "Captures nomological or functional regularities: holds whenever the subject satisfies description W_S, without metaphysical □.",
        "modern_note_tr": "Tabiat kanunları veya fonksiyonel düzenlilikleri temsil eder: vasıf sürdükçe dâimâ geçerlidir, metafizik □ gerekmez.",
    },
    "waqtiyya_mutlaqa": {
        "kripke_frame": "Indexed Temporal-Modal Logic (□_{t0})",
        "scope": "temporal",
        "modern_label_en": "Time-Indexed Necessity (□ at specific t₀)",
        "modern_label_tr": "Muayyen Vakit Zorunluluğu (□_{t₀})",
        "symbolic_a": "∀x (S(x) → □_{t0} P(x))",
        "symbolic_e": "∀x (S(x) → □_{t0} ¬P(x))",
        "symbolic_i": "∃x (S(x) ∧ □_{t0} P(x))",
        "symbolic_o": "∃x (S(x) ∧ □_{t0} ¬P(x))",
        "modern_note_en": "Necessary at a fixed time/event index t₀ (e.g., lunar eclipse alignment or Frankfurt decision instant), without denying perpetuity.",
        "modern_note_tr": "Belirli bir t₀ anında/şartında zorunludur (Ay tutulması veya Frankfurt karar ânı gibi); lâ-devâm kaydı içermez.",
    },
    "muntashira_mutlaqa": {
        "kripke_frame": "Existential Temporal-Modal Logic (∃t □_t)",
        "scope": "temporal",
        "modern_label_en": "Unspecified-Time Necessity (∃t □_t)",
        "modern_label_tr": "Gayr-i Muayyen Vakit Zorunluluğu (∃t □_t)",
        "symbolic_a": "∀x (S(x) → ∃t □_t P(x))",
        "symbolic_e": "∀x (S(x) → ∃t □_t ¬P(x))",
        "symbolic_i": "∃x (S(x) ∧ ∃t □_t P(x))",
        "symbolic_o": "∃x (S(x) ∧ ∃t □_t ¬P(x))",
        "modern_note_en": "Predicate is necessitated at some unspecified time during x's lifespan (e.g., mortality, breathing, falsification event).",
        "modern_note_tr": "Mevzûun ömrünün belirsiz bir anında zorunlu olarak gerçekleşir (teneffüs, fânîlik, yanlışlanma anı vb.).",
    },
    "mutlaqa_amma": {
        "kripke_frame": "Existential Temporal Actuality (F / Actual World w₀)",
        "scope": "temporal_actual",
        "modern_label_en": "Actual / Existential-Time Predication (F)",
        "modern_label_tr": "Bilfiil Vuku / En Az Bir Zamanda Gerçekleşme (F)",
        "symbolic_a": "∀x (S(x) → F P(x))",
        "symbolic_e": "∀x (S(x) → F ¬P(x))",
        "symbolic_i": "∃x (S(x) ∧ F P(x))",
        "symbolic_o": "∃x (S(x) ∧ F ¬P(x))",
        "modern_note_en": "Minimal actuality (fiʿliyya): true at least once in actual history; baseline for Humean empirical observation.",
        "modern_note_tr": "En alt fi‘liyyet mertebesidir: fiilen en az bir vakitte gerçekleşir; Hume'cu tecrübe ve müşahedenin karşılığıdır.",
    },
    "mumkina_amma": {
        "kripke_frame": "One-Sided Possibility (◇ = ¬□¬)",
        "scope": "possibility",
        "modern_label_en": "One-Sided Possibility (◇)",
        "modern_label_tr": "Tek Taraflı İmkân (◇ = ¬□¬)",
        "symbolic_a": "∀x (S(x) → ◇P(x))",
        "symbolic_e": "∀x (S(x) → ◇¬P(x))",
        "symbolic_i": "∃x (S(x) ∧ ◇P(x))",
        "symbolic_o": "∃x (S(x) ∧ ◇¬P(x))",
        "modern_note_en": "Compatible with necessity (□P → ◇P). Crucial in Nasafī's Ruʾyatullāh, Chalmers' Zombies, and Plantinga's S5 argument.",
        "modern_note_tr": "Zarûretle bağdaşır (□P → ◇P). Nesefî'nin Ru'yetullah kıyâsı, Chalmers zombileri ve Plantinga S5 argümanının temelidir.",
    },
    "mashruta_khassa": {
        "kripke_frame": "Conditional Necessity + Non-Perpetuity (□_W ∧ F¬)",
        "scope": "de_re_wasfi_compound",
        "modern_label_en": "Strict Conditional + Contingent Essence (□_W ∧ F¬)",
        "modern_label_tr": "Vasfî Zorunluluk + Zâtî Lâ-Devâm (□_W ∧ F¬)",
        "symbolic_a": "∀x (□(W_S(x) → P(x)) ∧ F¬P(x))",
        "symbolic_e": "∀x (□(W_S(x) → ¬P(x)) ∧ F P(x))",
        "symbolic_i": "∃x (□(W_S(x) → P(x)) ∧ F¬P(x))",
        "symbolic_o": "∃x (□(W_S(x) → ¬P(x)) ∧ F P(x))",
        "modern_note_en": "Compound: necessary while W_S holds, yet actually fails at some time (enables Post-Classical O-conversion & Fig 4 Mood 6).",
        "modern_note_tr": "Mürekkep cihet: vasıf sürdükçe zorunlu, fakat zât bakımından dâimî değil (Şekl-i Râbi‘ 6. darbı mümkün kılar).",
    },
    "urfiyya_khassa": {
        "kripke_frame": "Restricted Regularity + Non-Perpetuity (G_W ∧ F¬)",
        "scope": "de_re_wasfi_compound",
        "modern_label_en": "Non-Perpetual Functional Regularity (G_W ∧ F¬)",
        "modern_label_tr": "Lâ-Devâmlı Vasfî Düzenlilik (G_W ∧ F¬)",
        "symbolic_a": "∀x (G(W_S(x) → P(x)) ∧ F¬P(x))",
        "symbolic_e": "∀x (G(W_S(x) → ¬P(x)) ∧ F P(x))",
        "symbolic_i": "∃x (G(W_S(x) → P(x)) ∧ F¬P(x))",
        "symbolic_o": "∃x (G(W_S(x) → ¬P(x)) ∧ F P(x))",
        "modern_note_en": "True throughout the functional/role state W_S, but reversible when W_S ends (e.g., AI objective regime or uttered speech).",
        "modern_note_tr": "Vasıf/rejim sürdükçe dâimî, vasıf kalktığında değişebilir (AI hedef rejimi veya telaffuz edilen lafızlar gibi).",
    },
    "wujudiyya_la_daruriyya": {
        "kripke_frame": "Contingent Actuality (F ∧ ◇¬)",
        "scope": "contingency_actual",
        "modern_label_en": "Contingent Matter of Fact (F ∧ ◇¬)",
        "modern_label_tr": "Zorunlu Olmayan Fiilî Gerçeklik (F ∧ ◇¬)",
        "symbolic_a": "∀x (S(x) → (F P(x) ∧ ◇¬P(x)))",
        "symbolic_e": "∀x (S(x) → (F ¬P(x) ∧ ◇P(x)))",
        "symbolic_i": "∃x (S(x) ∧ F P(x) ∧ ◇¬P(x))",
        "symbolic_o": "∃x (S(x) ∧ F ¬P(x) ∧ ◇P(x))",
        "modern_note_en": "Exact formalization of Humean 'matters of fact' and Ghazālī's habitual conjunction: actually occurs, yet not necessary.",
        "modern_note_tr": "Hume'un 'olgu meseleleri' ve Gazzâlî'nin 'âdet/iktirân' kavramının birebir formel karşılığıdır: fiilen olur ama zorunlu değildir.",
    },
    "wujudiyya_la_daima": {
        "kripke_frame": "Transient Actuality (F ∧ F¬)",
        "scope": "temporal_compound",
        "modern_label_en": "Transient / Non-Perpetual Actuality (F ∧ F¬)",
        "modern_label_tr": "Geçici Fiilî Hâl (F ∧ F¬)",
        "symbolic_a": "∀x (S(x) → (F P(x) ∧ F¬P(x)))",
        "symbolic_e": "∀x (S(x) → (F ¬P(x) ∧ F P(x)))",
        "symbolic_i": "∃x (S(x) ∧ F P(x) ∧ F¬P(x))",
        "symbolic_o": "∃x (S(x) ∧ F ¬P(x) ∧ F P(x))",
        "modern_note_en": "Holds at some time and fails at another (mutable empirical/epistemic states, Gettier luck, temporal speech).",
        "modern_note_tr": "Bir vakitte gerçekleşip başka bir vakitte kaybolan geçici durumlar (Gettier şansı, lafzî kelâm vb.).",
    },
    "waqtiyya": {
        "kripke_frame": "Indexed Necessity + Non-Perpetuity (□_{t0} ∧ F¬)",
        "scope": "temporal_compound",
        "modern_label_en": "Non-Perpetual Time-Indexed Necessity (□_{t0} ∧ F¬)",
        "modern_label_tr": "Lâ-Devâmlı Muayyen Vakit Zorunluluğu (□_{t0} ∧ F¬)",
        "symbolic_a": "∀x (S(x) → (□_{t0} P(x) ∧ F¬P(x)))",
        "symbolic_e": "∀x (S(x) → (□_{t0} ¬P(x) ∧ F P(x)))",
        "symbolic_i": "∃x (S(x) ∧ □_{t0} P(x) ∧ F¬P(x))",
        "symbolic_o": "∃x (S(x) ∧ □_{t0} ¬P(x) ∧ F P(x))",
        "modern_note_en": "Necessary at specific trigger time t₀, absent at other times (Gelenbevî's Lunar Eclipse, quantum measurement collapse).",
        "modern_note_tr": "Belirli t₀ anında zorunlu, diğer vakitlerde yok (Gelenbevî Ay tutulması, kuantum ölçüm çöküşü).",
    },
    "muntashira": {
        "kripke_frame": "Existential Temporal Necessity + Non-Perpetuity (∃t □_t ∧ F¬)",
        "scope": "temporal_compound",
        "modern_label_en": "Non-Perpetual Spread-Time Necessity (∃t □_t ∧ F¬)",
        "modern_label_tr": "Lâ-Devâmlı Gayr-i Muayyen Vakit Zorunluluğu (∃t □_t ∧ F¬)",
        "symbolic_a": "∀x (S(x) → (∃t □_t P(x) ∧ F¬P(x)))",
        "symbolic_e": "∀x (S(x) → (∃t □_t ¬P(x) ∧ F P(x)))",
        "symbolic_i": "∃x (S(x) ∧ ∃t □_t P(x) ∧ F¬P(x))",
        "symbolic_o": "∃x (S(x) ∧ ∃t □_t ¬P(x) ∧ F P(x))",
        "modern_note_en": "Necessary at some unspecified time, yet not perpetual (canonical breathing example in Burhān-ı Gelenbevî).",
        "modern_note_tr": "Belirsiz bir vakitte zorunlu ama dâimî değil (Burhân-ı Gelenbevî'deki teneffüs misâli).",
    },
    "mumkina_khassa": {
        "kripke_frame": "Two-Sided Contingency (◇P ∧ ◇¬P)",
        "scope": "contingency",
        "modern_label_en": "Two-Sided Contingency (◇P ∧ ◇¬P)",
        "modern_label_tr": "İki Taraflı İmkân / Olumsallık (◇P ∧ ◇¬P)",
        "symbolic_a": "∀x (S(x) → (◇P(x) ∧ ◇¬P(x)))",
        "symbolic_e": "∀x (S(x) → (◇¬P(x) ∧ ◇P(x)))",
        "symbolic_i": "∃x (S(x) ∧ ◇P(x) ∧ ◇¬P(x))",
        "symbolic_o": "∃x (S(x) ∧ ◇¬P(x) ∧ ◇P(x))",
        "modern_note_en": "Neither necessary nor impossible: core operator for Descartes' conceivability, quantum indeterminism, and libertarian free will.",
        "modern_note_tr": "Ne zorunlu ne imkânsız: Descartes düalizmi, kuantum belirsizliği ve özgür irade (ihtiyâr) tartışmalarının kilit operatörüdür.",
    },
}

_AUXILIARY_FALLBACK: dict[str, dict[str, str]] = {
    "hiniyya_mutlaqa": {
        "kripke_frame": "Actual-While-Described (F_W)",
        "scope": "de_re_wasfi_auxiliary",
        "modern_label_en": "Actual-While-Described (Ḥīniyya Muṭlaqa)",
        "modern_label_tr": "Vasıf Anında Fiil (Hîniyye-i Mutlaka)",
        "symbolic_a": "∀x F(W_S(x) ∧ P(x))",
        "symbolic_e": "∀x F(W_S(x) ∧ ¬P(x))",
        "symbolic_i": "∃x F(W_S(x) ∧ P(x))",
        "symbolic_o": "∃x F(W_S(x) ∧ ¬P(x))",
        "modern_note_en": "Auxiliary converse/contradiction modality: holds at some moment while subject bears description W_S.",
        "modern_note_tr": "Aks ve tenâkuz yardımcı ciheti: mevzû vasfını taşırken en az bir anda gerçekleşir.",
    },
    "hiniyya_la_daima": {
        "kripke_frame": "Actual-While-Described + Non-Perpetuity",
        "scope": "de_re_wasfi_auxiliary",
        "modern_label_en": "Non-Perpetual Ḥīniyya",
        "modern_label_tr": "Lâ-Devâmlı Hîniyye",
        "symbolic_a": "∀x (F(W_S(x) ∧ P(x)) ∧ F¬P(x))",
        "symbolic_e": "∀x (F(W_S(x) ∧ ¬P(x)) ∧ F P(x))",
        "symbolic_i": "∃x (F(W_S(x) ∧ P(x)) ∧ F¬P(x))",
        "symbolic_o": "∃x (F(W_S(x) ∧ ¬P(x)) ∧ F P(x))",
        "modern_note_en": "Auxiliary converse of compound waṣfī propositions.",
        "modern_note_tr": "Mürekkep vasfî kaziyyelerin aks-i müstevîsinde ortaya çıkan yardımcı cihet.",
    },
    "hiniyya_mumkina": {
        "kripke_frame": "Possible-While-Described (◇_W)",
        "scope": "de_re_wasfi_auxiliary",
        "modern_label_en": "Possible-While-Described (Dual of Mashrūṭa ʿĀmma)",
        "modern_label_tr": "Vasıf Anında İmkân (Meşrûta-i Âmme Nakîzi)",
        "symbolic_a": "∀x ◇(W_S(x) ∧ P(x))",
        "symbolic_e": "∀x ◇(W_S(x) ∧ ¬P(x))",
        "symbolic_i": "∃x ◇(W_S(x) ∧ P(x))",
        "symbolic_o": "∃x ◇(W_S(x) ∧ ¬P(x))",
        "modern_note_en": "Exact Tanāquḍ dual of Mashrūṭa ʿĀmma.",
        "modern_note_tr": "Meşrûta-i Âmmenin tam tenâkuz karşılığıdır.",
    },
    "waqtiyya_mumkina": {
        "kripke_frame": "Possible-at-Specific-Time (◇_{t0})",
        "scope": "temporal_auxiliary",
        "modern_label_en": "Possible at Specific Time (Dual of Waqtiyya Muṭlaqa)",
        "modern_label_tr": "Muayyen Vakitte İmkân (Vaktiyye-i Mutlaka Nakîzi)",
        "symbolic_a": "∀x (S(x) → ◇_{t0} P(x))",
        "symbolic_e": "∀x (S(x) → ◇_{t0} ¬P(x))",
        "symbolic_i": "∃x (S(x) ∧ ◇_{t0} P(x))",
        "symbolic_o": "∃x (S(x) ∧ ◇_{t0} ¬P(x))",
        "modern_note_en": "Exact Tanāquḍ dual of Waqtiyya Muṭlaqa.",
        "modern_note_tr": "Vaktiyye-i Mutlakanın tam tenâkuz karşılığıdır.",
    },
    "daima_mumkina": {
        "kripke_frame": "Always-Possible (G◇)",
        "scope": "temporal_auxiliary",
        "modern_label_en": "Always-Possible (Dual of Muntashira Muṭlaqa)",
        "modern_label_tr": "Dâimâ Mümkin (Münteşire-i Mutlaka Nakîzi)",
        "symbolic_a": "∀x (S(x) → G◇P(x))",
        "symbolic_e": "∀x (S(x) → G◇¬P(x))",
        "symbolic_i": "∃x (S(x) ∧ G◇P(x))",
        "symbolic_o": "∃x (S(x) ∧ G◇¬P(x))",
        "modern_note_en": "Exact Tanāquḍ dual of Muntashira Muṭlaqa.",
        "modern_note_tr": "Münteşire-i Mutlakanın tam tenâkuz karşılığıdır.",
    },
    "mutlaqa_waqtiyya": {
        "kripke_frame": "Actual-at-Specific-Time (F_{t0})",
        "scope": "temporal_auxiliary",
        "modern_label_en": "Actual at Specific Time",
        "modern_label_tr": "Muayyen Vakitte Fiil",
        "symbolic_a": "∀x (S(x) → F_{t0} P(x))",
        "symbolic_e": "∀x (S(x) → F_{t0} ¬P(x))",
        "symbolic_i": "∃x (S(x) ∧ F_{t0} P(x))",
        "symbolic_o": "∃x (S(x) ∧ F_{t0} ¬P(x))",
        "modern_note_en": "Auxiliary temporal actuality modality.",
        "modern_note_tr": "Muayyen vakitte fiil bildiren yardımcı cihet.",
    },
}


class ModernModalBridge:
    """Bridges Post-Classical Islamic Muwajjahāt with Modern Symbolic Modal & Temporal Logic."""

    def get_all_mappings(self) -> list[dict[str, Any]]:
        out: list[dict[str, Any]] = []
        for mid in ALL_CORE_MODALITY_IDS:
            mod = MODALITIES[mid]
            meta = MODERN_MODALITY_MAP[mid]
            out.append({
                "modality_id": mid,
                "code": mod.label.code,
                "ar": mod.label.ar,
                "tr": mod.label.tr,
                "en": mod.label.en,
                "kind": mod.kind.value,
                **meta,
            })
        return out

    def translate_proposition(self, prop: Proposition) -> dict[str, Any]:
        mid = prop.modality.id
        meta = MODERN_MODALITY_MAP.get(mid) or _AUXILIARY_FALLBACK.get(mid) or MODERN_MODALITY_MAP["mutlaqa_amma"]
        key = {
            Form.A: "symbolic_a",
            Form.E: "symbolic_e",
            Form.I: "symbolic_i",
            Form.O: "symbolic_o",
        }[prop.form]
        template = meta[key]
        s_name = prop.subject.name
        p_name = prop.predicate.name
        formula = (
            template.replace("W_S(x)", f"W_{{{s_name}}}(x)")
            .replace("S(x)", f"{s_name}(x)")
            .replace("P(x)", f"{p_name}(x)")
        )
        return {
            "modality_id": mid,
            "form": prop.form.value,
            "formula": formula,
            "schema": template,
            "kripke_frame": meta["kripke_frame"],
            "scope": meta["scope"],
            "modern_label": {"en": meta["modern_label_en"], "tr": meta["modern_label_tr"]},
            "modern_note": {"en": meta["modern_note_en"], "tr": meta["modern_note_tr"]},
        }

    def analyze_syllogism(self, syl: Syllogism) -> dict[str, Any]:
        res_sg = QiyasEngine(school=LogicSchool.SHAMSIYYA_GELENBEVI).evaluate(syl)
        res_qd = QiyasEngine(school=LogicSchool.QUDAMA).evaluate(syl)
        res_fr = QiyasEngine(school=LogicSchool.FARABI_IMKAN).evaluate(syl)

        minor_tr = self.translate_proposition(syl.minor)
        major_tr = self.translate_proposition(syl.major)
        conc_tr = self.translate_proposition(res_sg.conclusion) if res_sg.conclusion else None

        notes_tr: list[str] = []
        notes_en: list[str] = []

        if not res_sg.is_productive and res_fr.is_productive:
            notes_tr.append(
                "S5 / Fârâbî vs. Şemsiyye-Gelenbevî Ayrışması: Modern S5 modal mantığı ve Fârâbî ekolü "
                "imkân (◇) öncülünden zorunluluk/imkân zincirine geçişe izin verirken, Şemsiyye/Gelenbevî "
                f"Şekl-{syl.figure.value}'de fi‘liyyet şartı ({res_sg.fallacy_code}) sebebiyle kıyâsı akîm sayar."
            )
            notes_en.append(
                "S5 / al-Fārābī vs. Shamsiyya-Gelenbevî Split: While S5 modal systems (e.g., Plantinga) and al-Fārābī "
                "permit possibility-driven chains from ◇ premises, Shamsiyya/Gelenbevî rejects this syllogism "
                f"({res_sg.fallacy_code}) for lacking an actual (fiʿliyya) minor premise."
            )
        elif res_sg.is_productive and not res_qd.is_productive:
            notes_tr.append(
                "Müteahhirîn Genişlemesi: Gelenbevî/Şemsiyye ekolü bu kıyâsı hâssa-mün‘akise ve hakîkiyye şartlarıyla "
                "üretken sayarken, Mütekaddimîn (Qudamā’) ekolü akîm kabul eder."
            )
            notes_en.append(
                "Post-Classical Extension: Shamsiyya/Gelenbevî validates this mood via Khāṣṣa conversion / ḥaqīqiyya "
                "semantics, whereas classical Qudamāʾ rejects it."
            )

        if syl.minor.modality.has_la_dawam and res_sg.conclusion and not res_sg.conclusion.modality.has_la_dawam:
            notes_tr.append(
                "Lâ-Devâm Hazfi (Temporal Scope Stripping): Suğrâdaki 'F¬P' (dâimî olmama) kaydı netîceye taşınmaz; "
                "çünkü netîcedeki büyük terim başka bir sebeple dâimî olabilir."
            )
            notes_en.append(
                "Lā-Dawām Stripping: Minor's non-perpetuity clause (F¬) is dropped in the conclusion because P may "
                "still hold perpetually via an independent cause outside M."
            )

        if res_sg.conclusion and res_sg.conclusion.modality.id in ("mumkina_amma", "mumkina_khassa"):
            notes_tr.append(
                "İmkân Sınırı (◇ ≠ Fiil): Netîce yalnızca modal imkân/olumsallık (◇) düzeyindedir; gerçek vukû "
                "(F / w₀) veya zorunluluk (□) için ilâve fi‘lî/naklî delîl gerekir."
            )
            notes_en.append(
                "Possibility Ceiling (◇ ≠ Actuality): Conclusion establishes only modal possibility/contingency (◇), "
                "never actual-world occurrence (F / w₀) or necessity (□)."
            )

        if not notes_en:
            notes_tr.append(
                f"Kripke / Prior Eşlemesi: Suğrâ [{minor_tr['kripke_frame']}] ve Kübrâ [{major_tr['kripke_frame']}] "
                "çerçeveleri altında müveccehât hükmü modern nicelikli modal mantıkla uyumludur."
            )
            notes_en.append(
                f"Kripke / Prior Alignment: Minor [{minor_tr['kripke_frame']}] + Major [{major_tr['kripke_frame']}] "
                "maps cleanly into quantified modal/temporal logic."
            )

        return {
            "figure": syl.figure.value,
            "minor": minor_tr,
            "major": major_tr,
            "conclusion": conc_tr,
            "shamsiyya_productive": res_sg.is_productive,
            "qudama_productive": res_qd.is_productive,
            "farabi_productive": res_fr.is_productive,
            "s5_divergence": (not res_sg.is_productive) and res_fr.is_productive,
            "s5_vs_shamsiyya_note": {
                "tr": " ".join(notes_tr),
                "en": " ".join(notes_en),
            },
        }
