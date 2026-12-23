"""v1.2 Classical Engines: Vahdet-i Semâniye, Tahlîl-i Kıyâs & 3-Circle Venn/Euler SVG Diagrams.

1. `VahdetiSemaniyeEngine`: Audits whether two opposed propositions satisfy all 8 Classical
   Unities of Contradiction (الوحدات الثماني للتناقض — Şemsiyye, Tehzîb, Mantık Risâleleri)
   plus Ibn Sīnā's 3-unity reduction notes, with 8 canonical madrasa paradox presets.
2. `TahlilEngine` (*Tahlîl-i Kıyâs / التحليل*): Reverse proof synthesizer that given any desired
   target conclusion `(S, P, Form, Modality)` discovers ranked minimal-strength (S, M, P)
   premise pairs across Figures 1–4.
3. `SyllogismDiagramEngine`: Renders pixel-accurate 3-circle Venn/Euler SVG diagrams via
   exact SVG masks across all 8 octants (s, m, p) with modal operators (□/◇/G/F).
"""

from __future__ import annotations

import html
from typing import Any

from .modalities import ALL_CORE_MODALITY_IDS, MODALITIES, ModalityLattice
from .propositions import Form, Proposition
from .syllogism import Figure, LogicSchool, QiyasEngine, Syllogism


# ---------------------------------------------------------------------------
# 1. Vahdet-i Semâniye (8 Unities of Contradiction)
# ---------------------------------------------------------------------------

VAHDET_KEYS: tuple[dict[str, str], ...] = (
    {
        "key": "subject",
        "ar": "وحدة الموضوع",
        "tr": "1. Vahdet-i Mevzû (Konu Birliği)",
        "en": "1. Unity of Subject",
        "ibn_sina": "Mevzû ve mahmûl vahdeti İbn Sînâ'da aslî 3 şarttan biridir.",
    },
    {
        "key": "predicate",
        "ar": "وحدة المحمول",
        "tr": "2. Vahdet-i Mahmûl (Yüklem Birliği)",
        "en": "2. Unity of Predicate",
        "ibn_sina": "Yüklemin hakîkatte ve mânâda aynı kalması şarttır.",
    },
    {
        "key": "time",
        "ar": "وحدة الزمان",
        "tr": "3. Vahdet-i Zamân (Vakit Birliği)",
        "en": "3. Unity of Time",
        "ibn_sina": "İbn Sînâ bunu Vahdet-i Haml (yükleme şartı) içine alır.",
    },
    {
        "key": "place",
        "ar": "وحدة المكان",
        "tr": "4. Vahdet-i Mekân (Yer Birliği)",
        "en": "4. Unity of Place",
        "ibn_sina": "İbn Sînâ'ya göre zamân ve mekân birliği yükleme birliğine râcidir.",
    },
    {
        "key": "potency_act",
        "ar": "وحدة القوة والفعل",
        "tr": "5. Vahdet-i Kuvve ve Fiil (Potansiyel / Aktüel Birliği)",
        "en": "5. Unity of Potentiality & Actuality",
        "ibn_sina": "Bilkuvve ile bilfiil arasındaki ayrım dikkate alınmalıdır.",
    },
    {
        "key": "whole_part",
        "ar": "وحدة الكل والجزء",
        "tr": "6. Vahdet-i Küll ve Cüz’ (Bütün / Parça Birliği)",
        "en": "6. Unity of Whole & Part",
        "ibn_sina": "Parça hakkında doğru olan bütüne kaydırılamaz.",
    },
    {
        "key": "condition",
        "ar": "وحدة الشرط",
        "tr": "7. Vahdet-i Şart (Koşul Birliği)",
        "en": "7. Unity of Condition",
        "ibn_sina": "Şart değiştikçe iki kaziyye birbirinin nakîzi sayılmaz.",
    },
    {
        "key": "relation",
        "ar": "وحدة الإضافة",
        "tr": "8. Vahdet-i İzâfet (Görelilik / Nispet Birliği)",
        "en": "8. Unity of Relation",
        "ibn_sina": "Bir şey bir şeye nispetle baba, başka şeye nispetle oğul olabilir.",
    },
)

_KEY_META = {row["key"]: row for row in VAHDET_KEYS}


def _norm_val(val: Any) -> str:
    return str(val or "").strip().casefold()


VAHDET_PRESETS: tuple[dict[str, Any], ...] = (
    {
        "id": "sarap_kup",
        "title_tr": "Klasik Medrese Misâli: Şarap Küpte Sarhoş Edici Midir? (Kuvve/Fiil)",
        "title_en": "Classical Example: Wine is Intoxicating in Potency vs. Actually in Jar",
        "p1": {
            "text_tr": "Şarap küp içinde (bil-kuvve) sarhoş edicidir",
            "text_en": "Wine in the jar is intoxicating (in potency)",
            "affirmative": True, "quantity": "universal",
            "subject": "Şarap", "predicate": "Sarhoş edici", "time": "Şimdi", "place": "Küp",
            "potency_act": "Bil-kuvve", "whole_part": "Küll", "condition": "Şartsız", "relation": "Mutlak",
        },
        "p2": {
            "text_tr": "Şarap küp içinde (bil-fiil) sarhoş edici değildir",
            "text_en": "Wine in the jar is not intoxicating (in act)",
            "affirmative": False, "quantity": "particular",
            "subject": "Şarap", "predicate": "Sarhoş edici", "time": "Şimdi", "place": "Küp",
            "potency_act": "Bil-fiil", "whole_part": "Küll", "condition": "Şartsız", "relation": "Mutlak",
        },
    },
    {
        "id": "zeyd_vakit",
        "title_tr": "Vahdet-i Zamân İhlâli: Zeyd Gündüz Uyur vs. Gece Uyumaz",
        "title_en": "Time Disunity: Zayd sleeps by day vs. does not sleep by night",
        "p1": {
            "text_tr": "Zeyd gündüz uyuyandır",
            "text_en": "Zayd is sleeping during the day",
            "affirmative": True, "quantity": "singular",
            "subject": "Zeyd", "predicate": "Uyuyan", "time": "Gündüz", "place": "Ev",
            "potency_act": "Bil-fiil", "whole_part": "Küll", "condition": "Şartsız", "relation": "Mutlak",
        },
        "p2": {
            "text_tr": "Zeyd gece uyuyan değildir",
            "text_en": "Zayd is not sleeping at night",
            "affirmative": False, "quantity": "singular",
            "subject": "Zeyd", "predicate": "Uyuyan", "time": "Gece", "place": "Ev",
            "potency_act": "Bil-fiil", "whole_part": "Küll", "condition": "Şartsız", "relation": "Mutlak",
        },
    },
    {
        "id": "zeyd_mekan",
        "title_tr": "Vahdet-i Mekân İhlâli: Zeyd Çarşıdadır vs. Evde Değildir",
        "title_en": "Place Disunity: Zayd sits in the market vs. not at home",
        "p1": {
            "text_tr": "Zeyd çarşıda oturandır",
            "text_en": "Zayd is sitting in the market",
            "affirmative": True, "quantity": "singular",
            "subject": "Zeyd", "predicate": "Oturan", "time": "Şimdi", "place": "Çarşı",
            "potency_act": "Bil-fiil", "whole_part": "Küll", "condition": "Şartsız", "relation": "Mutlak",
        },
        "p2": {
            "text_tr": "Zeyd evde oturan değildir",
            "text_en": "Zayd is not sitting at home",
            "affirmative": False, "quantity": "singular",
            "subject": "Zeyd", "predicate": "Oturan", "time": "Şimdi", "place": "Ev",
            "potency_act": "Bil-fiil", "whole_part": "Küll", "condition": "Şartsız", "relation": "Mutlak",
        },
    },
    {
        "id": "zeyd_izafet",
        "title_tr": "Vahdet-i İzâfet İhlâli: Zeyd Amr'ın Babasıdır vs. Bekr'in Babası Değildir",
        "title_en": "Relation Disunity: Zayd is father of Amr vs. not father of Bakr",
        "p1": {
            "text_tr": "Zeyd Amr'a nispetle babadır",
            "text_en": "Zayd is father relative to Amr",
            "affirmative": True, "quantity": "singular",
            "subject": "Zeyd", "predicate": "Baba", "time": "Şimdi", "place": "Her yer",
            "potency_act": "Bil-fiil", "whole_part": "Küll", "condition": "Şartsız", "relation": "Amr'a nispetle",
        },
        "p2": {
            "text_tr": "Zeyd Bekr'e nispetle baba değildir",
            "text_en": "Zayd is not father relative to Bakr",
            "affirmative": False, "quantity": "singular",
            "subject": "Zeyd", "predicate": "Baba", "time": "Şimdi", "place": "Her yer",
            "potency_act": "Bil-fiil", "whole_part": "Küll", "condition": "Şartsız", "relation": "Bekr'e nispetle",
        },
    },
    {
        "id": "cisim_sart",
        "title_tr": "Vahdet-i Şart İhlâli: Cisim Hareket Şartıyla Müteharrik vs. Sükûn Şartıyla Değil",
        "title_en": "Condition Disunity: Body seen while illuminated vs. not while dark",
        "p1": {
            "text_tr": "Cisim ışık şartıyla görülebilendir",
            "text_en": "A body is visible on condition of light",
            "affirmative": True, "quantity": "universal",
            "subject": "Cisim", "predicate": "Görülen", "time": "Şimdi", "place": "Mekân",
            "potency_act": "Bil-fiil", "whole_part": "Küll", "condition": "Işık varsa", "relation": "Mutlak",
        },
        "p2": {
            "text_tr": "Cisim karanlık şartıyla görülen değildir",
            "text_en": "A body is not visible on condition of darkness",
            "affirmative": False, "quantity": "particular",
            "subject": "Cisim", "predicate": "Görülen", "time": "Şimdi", "place": "Mekân",
            "potency_act": "Bil-fiil", "whole_part": "Küll", "condition": "Karanlıkta", "relation": "Mutlak",
        },
    },
    {
        "id": "zenci_cuz",
        "title_tr": "Vahdet-i Küll ve Cüz’ İhlâli: Zencinin Dişleri Beyaz vs. Bütünü Beyaz Değil",
        "title_en": "Whole/Part Disunity: White in teeth vs. not white as a whole body",
        "p1": {
            "text_tr": "Bu kimse dişleri bakımından beyazdır",
            "text_en": "This person is white in his teeth",
            "affirmative": True, "quantity": "singular",
            "subject": "Şahıs", "predicate": "Beyaz", "time": "Şimdi", "place": "Dış dünya",
            "potency_act": "Bil-fiil", "whole_part": "Cüz’ (Dişleri)", "condition": "Şartsız", "relation": "Mutlak",
        },
        "p2": {
            "text_tr": "Bu kimse bütün bedeni îtibâriyle beyaz değildir",
            "text_en": "This person is not white in his whole body",
            "affirmative": False, "quantity": "singular",
            "subject": "Şahıs", "predicate": "Beyaz", "time": "Şimdi", "place": "Dış dünya",
            "potency_act": "Bil-fiil", "whole_part": "Küll (Bütün beden)", "condition": "Şartsız", "relation": "Mutlak",
        },
    },
    {
        "id": "ay_isik",
        "title_tr": "İştirâk / Vahdet-i Mevzû ve Mahmûl: 'Güneş / Ay' ve 'Aydınlık' Ayrımı",
        "title_en": "Predicate Disunity: Self-luminous vs. Reflected light",
        "p1": {
            "text_tr": "Ay (yansıyan ışık olarak) aydınlıktır",
            "text_en": "The moon is luminous (reflected light)",
            "affirmative": True, "quantity": "singular",
            "subject": "Ay", "predicate": "Aydınlık (Yansıma)", "time": "Gece", "place": "Sema",
            "potency_act": "Bil-fiil", "whole_part": "Küll", "condition": "Güneşe karşı", "relation": "Mutlak",
        },
        "p2": {
            "text_tr": "Ay (zâtî kaynak olarak) aydınlık değildir",
            "text_en": "The moon is not luminous (intrinsic source)",
            "affirmative": False, "quantity": "singular",
            "subject": "Ay", "predicate": "Aydınlık (Zâtî kaynak)", "time": "Gece", "place": "Sema",
            "potency_act": "Bil-fiil", "whole_part": "Küll", "condition": "Güneşe karşı", "relation": "Mutlak",
        },
    },
    {
        "id": "gercek_tenakuz",
        "title_tr": "Hakîkî Tenâkuz (8 Vahdet Tam): Her İnsan Canlıdır vs. Bazı İnsanlar Canlı Değildir",
        "title_en": "True Contradiction (All 8 Unities Preserved): Every human is animal vs. Some is not",
        "p1": {
            "text_tr": "Her insan canlıdır",
            "text_en": "Every human is animal",
            "affirmative": True, "quantity": "universal",
            "subject": "İnsan", "predicate": "Canlı", "time": "Her vakit", "place": "Her yer",
            "potency_act": "Bil-fiil", "whole_part": "Küll", "condition": "Şartsız", "relation": "Mutlak",
        },
        "p2": {
            "text_tr": "Bazı insanlar canlı değildir",
            "text_en": "Some humans are not animal",
            "affirmative": False, "quantity": "particular",
            "subject": "İnsan", "predicate": "Canlı", "time": "Her vakit", "place": "Her yer",
            "potency_act": "Bil-fiil", "whole_part": "Küll", "condition": "Şartsız", "relation": "Mutlak",
        },
    },
)


class VahdetiSemaniyeEngine:
    """Audits all 8 classical unities required for genuine contradiction (Tanāquḍ)."""

    @staticmethod
    def get_presets() -> list[dict[str, Any]]:
        return list(VAHDET_PRESETS)

    @staticmethod
    def audit_contradiction(p1: dict[str, Any], p2: dict[str, Any]) -> dict[str, Any]:
        violated: list[dict[str, str]] = []
        for row in VAHDET_KEYS:
            k = row["key"]
            v1 = _norm_val(p1.get(k, ""))
            v2 = _norm_val(p2.get(k, ""))
            if v1 != v2:
                violated.append({
                    "key": k,
                    "ar": row["ar"],
                    "tr": row["tr"],
                    "en": row["en"],
                    "val_1": str(p1.get(k, "")),
                    "val_2": str(p2.get(k, "")),
                    "ibn_sina_note": row["ibn_sina"],
                })

        aff1 = bool(p1.get("affirmative", True))
        aff2 = bool(p2.get("affirmative", False))
        quality_opposed = aff1 != aff2

        q1 = str(p1.get("quantity", "singular")).lower()
        q2 = str(p2.get("quantity", "singular")).lower()
        quantity_conflict = (q1 in ("universal", "particular") and q2 in ("universal", "particular") and q1 == q2)

        is_true = (len(violated) == 0) and quality_opposed and (not quantity_conflict)
        if not quality_opposed:
            v_tr = "Keyfiyet muhâlefeti yok: İki kaziyye de aynı yönde (ikisi de mûcebe veya ikisi de sâlibe); tenâkuz oluşmaz."
            v_en = "No quality opposition: both propositions share affirmative/negative quality."
            v_ar = "لا اختلاف في الكيف فلا تناقض."
        elif violated:
            names_tr = ", ".join(v["tr"] for v in violated)
            v_tr = f"SAHTE ÇELİŞKİ (Tenâkuz Değil): İki kaziyye bir arada doğru olabilir çünkü şu vahdetler ihlâl edilmiştir: {names_tr}."
            v_en = f"FALSE CONTRADICTION: Both propositions can coexist because of unities violated: {', '.join(v['key'] for v in violated)}."
            v_ar = f"لا تناقض لانتفاء: {' و '.join(v['ar'] for v in violated)}."
        elif quantity_conflict:
            kind_name = "Tezâdd (ikisi de küllî — ikisi birden yanlış olabilir)" if q1 == "universal" else "Dühûl Tahte't-Tezâdd (ikisi de cüz’î — ikisi birden doğru olabilir)"
            v_tr = f"KEMİYET ŞARTI EKSİK: Vahdet-i Semâniye tam fakat {kind_name}; hakîkî tenâkuz için kemiyette de ihtilâf gerekir."
            v_en = f"Unities match, but equal quantity ({q1}) yields contrariety/subcontrariety rather than strict contradiction."
            v_ar = "اجتمعت الوحدات ولكن اتفقا في الكم فلا ينعقد التناقض."
        else:
            v_tr = "HAKÎKÎ TENÂKUZ (ÇELİŞKİ): Vahdet-i Semâniye'nin 8 şartı da tamdır ve keyfiyet/kemiyet zıttır; biri doğruysa diğeri mutlaka yanlıştır."
            v_en = "GENUINE CONTRADICTION (Tanāquḍ): All 8 unities hold and quality/quantity are properly opposed; one must be true and one false."
            v_ar = "تناقض حقيقي مستجمع للوحدات الثماني والاختلاف في الكيف والكم."

        return {
            "is_true_contradiction": is_true,
            "quality_opposed": quality_opposed,
            "quantity_conflict": quantity_conflict,
            "violated_unities": violated,
            "preserved_unity_count": 8 - len(violated),
            "verdict_tr": v_tr,
            "verdict_en": v_en,
            "verdict_ar": v_ar,
            "citation": "er-Risâletü'ş-Şemsiyye (Bâb-ı Tenâkuz); Mantık Risâleleri (s. 58); Tehzîbü'l-Mantık (s. 9)",
        }


# ---------------------------------------------------------------------------
# 2. Tahlîl-i Kıyâs (Reverse Proof Synthesizer)
# ---------------------------------------------------------------------------

_VALID_FORMS_BY_FIG: dict[int, tuple[tuple[str, str], ...]] = {
    1: (("A", "A"), ("A", "E"), ("I", "A"), ("I", "E")),
    2: (("A", "E"), ("E", "A"), ("I", "E"), ("O", "A")),
    3: (("A", "A"), ("A", "E"), ("A", "I"), ("A", "O"), ("I", "A"), ("I", "E")),
    4: (("A", "A"), ("A", "E"), ("I", "A"), ("I", "E"), ("E", "A"), ("E", "I"), ("A", "I"), ("O", "A"), ("A", "O")),
}


class TahlilEngine:
    """Reverse proof synthesis (التحليل / Tahlîl-i Kıyâs): given a target conclusion, find valid syllogisms."""

    def __init__(self) -> None:
        self._lattice = ModalityLattice()

    def synthesize_proofs(
        self,
        subject: str,
        predicate: str,
        middle: str,
        target_form: str,
        target_modality: str,
        *,
        school: str = LogicSchool.SHAMSIYYA_GELENBEVI.value,
        exact_modality: bool = False,
        max_results: int = 12,
    ) -> dict[str, Any]:
        tf = Form(target_form.upper())
        if target_modality not in MODALITIES:
            raise ValueError(f"Unknown target_modality: {target_modality}")

        eng = QiyasEngine(school=school)
        matches: list[tuple[tuple[int, int, int], dict[str, Any]]] = []
        by_figure_counts = {"1": 0, "2": 0, "3": 0, "4": 0}

        for fig_no in (1, 2, 3, 4):
            fig = Figure(fig_no)
            for mf_s, mjf_s in _VALID_FORMS_BY_FIG[fig_no]:
                mf, mjf = Form(mf_s), Form(mjf_s)
                for mm in ALL_CORE_MODALITY_IDS:
                    for mjm in ALL_CORE_MODALITY_IDS:
                        if fig == Figure.FIRST:
                            minor = Proposition.make(subject, middle, mf, mm)
                            major = Proposition.make(middle, predicate, mjf, mjm)
                        elif fig == Figure.SECOND:
                            minor = Proposition.make(subject, middle, mf, mm)
                            major = Proposition.make(predicate, middle, mjf, mjm)
                        elif fig == Figure.THIRD:
                            minor = Proposition.make(middle, subject, mf, mm)
                            major = Proposition.make(middle, predicate, mjf, mjm)
                        else:
                            minor = Proposition.make(middle, subject, mf, mm)
                            major = Proposition.make(predicate, middle, mjf, mjm)

                        res = eng.evaluate(Syllogism(fig, minor, major))
                        if not res.is_productive or res.conclusion is None:
                            continue
                        if res.conclusion.form != tf:
                            continue
                        cm = res.conclusion.modality.id
                        is_exact = (cm == target_modality)
                        if exact_modality and not is_exact:
                            continue
                        if not is_exact and not self._lattice.entails(cm, target_modality):
                            continue

                        by_figure_counts[str(fig_no)] += 1
                        strength_sum = MODALITIES[mm].strength_rank + MODALITIES[mjm].strength_rank
                        sort_key = (fig_no, 0 if is_exact else 1, strength_sum)
                        matches.append((
                            sort_key,
                            {
                                "figure": fig_no,
                                "mood_name": res.mood_name,
                                "exact_modality_match": is_exact,
                                "minor_form": mf_s,
                                "minor_modality": mm,
                                "major_form": mjf_s,
                                "major_modality": mjm,
                                "minor": minor.as_dict(),
                                "major": major.as_dict(),
                                "conclusion": res.conclusion.as_dict(),
                                "proof_rule": res.proof_steps[-1].rule if res.proof_steps else "Qiyas",
                            },
                        ))

        matches.sort(key=lambda item: item[0])
        top = [m[1] for m in matches[:max_results]]

        impossibility_notes: list[dict[str, str]] = []
        if tf in (Form.A, Form.I):
            impossibility_notes.append({
                "tr": "2. Şekl Mûcebe (A/I) vermez: Şekl-i Sânî her zaman sâlibe netîce çıkarır.",
                "en": "Figure 2 never produces Affirmative (A/I) conclusions (always negative).",
            })
        if tf in (Form.A, Form.E):
            impossibility_notes.append({
                "tr": "3. ve 4. Şekl Küllî (A/E) vermez: Bu iki şekil yalnızca cüz’î (I/O) netîce üretir.",
                "en": "Figures 3 and 4 never yield Universal (A/E) conclusions (always particular).",
            })

        target_prop = Proposition.make(subject, predicate, tf, target_modality)
        return {
            "target": target_prop.as_dict(),
            "school": eng.school.value,
            "exact_modality": exact_modality,
            "total_matching": len(matches),
            "by_figure_counts": by_figure_counts,
            "impossibility_notes": impossibility_notes,
            "solutions": top,
        }


# ---------------------------------------------------------------------------
# 3. Syllogism 3-Circle Venn/Euler SVG Visualizer
# ---------------------------------------------------------------------------

class SyllogismDiagramEngine:
    """Computes exact 8-octant Venn constraints and renders a self-contained SVG diagram."""

    @staticmethod
    def _apply_premise(
        subj_idx: int,
        pred_idx: int,
        form: Form,
        eliminated: set[tuple[int, int, int]],
        witnesses: list[dict[str, Any]],
        label_prefix: str,
    ) -> None:
        all_octants = [
            (s, m, p)
            for s in (0, 1)
            for m in (0, 1)
            for p in (0, 1)
        ]
        if form == Form.A:
            # Every Subj is Pred -> Subj=1 & Pred=0 eliminated
            for octant in all_octants:
                if octant[subj_idx] == 1 and octant[pred_idx] == 0:
                    eliminated.add(octant)
        elif form == Form.E:
            # No Subj is Pred -> Subj=1 & Pred=1 eliminated
            for octant in all_octants:
                if octant[subj_idx] == 1 and octant[pred_idx] == 1:
                    eliminated.add(octant)
        elif form == Form.I:
            cands = [o for o in all_octants if o[subj_idx] == 1 and o[pred_idx] == 1]
            witnesses.append({"source": label_prefix, "form": "I", "candidates": cands})
        else:
            cands = [o for o in all_octants if o[subj_idx] == 1 and o[pred_idx] == 0]
            witnesses.append({"source": label_prefix, "form": "O", "candidates": cands})

    @classmethod
    def generate_venn_svg(
        cls,
        syl: Syllogism,
        *,
        school: str = LogicSchool.SHAMSIYYA_GELENBEVI.value,
        lang: str = "tr",
    ) -> dict[str, Any]:
        fig = syl.figure
        # Indices in octant tuple (s=0, m=1, p=2)
        if fig == Figure.FIRST:
            min_idx, maj_idx = (0, 1), (1, 2)
        elif fig == Figure.SECOND:
            min_idx, maj_idx = (0, 1), (2, 1)
        elif fig == Figure.THIRD:
            min_idx, maj_idx = (1, 0), (1, 2)
        else:
            min_idx, maj_idx = (1, 0), (2, 1)

        eliminated: set[tuple[int, int, int]] = set()
        witnesses: list[dict[str, Any]] = []
        cls._apply_premise(min_idx[0], min_idx[1], syl.minor.form, eliminated, witnesses, "Minor")
        cls._apply_premise(maj_idx[0], maj_idx[1], syl.major.form, eliminated, witnesses, "Major")

        # Filter witness candidates by unshaded octants
        active_witness_points: list[tuple[int, int, int]] = []
        for w in witnesses:
            open_cands = [o for o in w["candidates"] if o not in eliminated]
            w["open_candidates"] = [f"{o[0]}{o[1]}{o[2]}" for o in open_cands]
            if len(open_cands) == 1:
                active_witness_points.append(open_cands[0])
            elif len(open_cands) >= 2:
                # Place on boundary or pick first non-empty open pair cleanly
                active_witness_points.extend(open_cands)

        res = QiyasEngine(school=school).evaluate(syl)

        # Geometry for 3 circles in viewBox 0 0 460 320:
        # M (Middle) top: (230, 118), S (Minor) bottom-left: (182, 198), P (Major) bottom-right: (278, 198)
        cx_s, cy_s = 182, 198
        cx_m, cy_m = 230, 118
        cx_p, cy_p = 278, 198
        rad = 82

        # Approximate visual centers inside each of the 7 interior octants (s, m, p)
        centers: dict[tuple[int, int, int], tuple[int, int]] = {
            (1, 0, 0): (138, 224),  # S only
            (0, 1, 0): (230, 72),   # M only
            (0, 0, 1): (322, 224),  # P only
            (1, 1, 0): (176, 138),  # S & M only
            (1, 0, 1): (230, 232),  # S & P only
            (0, 1, 1): (284, 138),  # M & P only
            (1, 1, 1): (230, 174),  # S & M & P
        }

        s_lbl = html.escape(syl.minor.subject.name if fig in (Figure.FIRST, Figure.SECOND) else syl.minor.predicate.name)
        m_lbl = html.escape(syl.minor.predicate.name if fig in (Figure.FIRST, Figure.SECOND) else syl.minor.subject.name)
        p_lbl = html.escape(syl.major.predicate.name if fig in (Figure.FIRST, Figure.THIRD) else syl.major.subject.name)

        defs: list[str] = [
            '<pattern id="venn-hatch" width="8" height="8" patternTransform="rotate(45 0 0)" patternUnits="userSpaceOnUse">'
            '<line x1="0" y1="0" x2="0" y2="8" stroke="#e74c3c" stroke-width="2" stroke-opacity="0.72" />'
            "</pattern>",
        ]
        shaded_layers: list[str] = []

        circles = [(cx_s, cy_s), (cx_m, cy_m), (cx_p, cy_p)]
        for octant in sorted(eliminated):
            if octant == (0, 0, 0):
                continue
            mid_str = f"mask_{octant[0]}{octant[1]}{octant[2]}"
            # First circle with bit=1 provides base; exclude bits=0 via black fill, intersect extra bits=1 via clipPath
            ones = [idx for idx, bit in enumerate(octant) if bit == 1]
            zeros = [idx for idx, bit in enumerate(octant) if bit == 0]
            base = ones[0]
            # ClipPaths for any additional ones
            clip_attr = ""
            if len(ones) > 1:
                clip_paths = []
                for oi in ones[1:]:
                    cid = f"cp_{mid_str}_{oi}"
                    clip_paths.append(f'<clipPath id="{cid}"><circle cx="{circles[oi][0]}" cy="{circles[oi][1]}" r="{rad}" /></clipPath>')
                defs.extend(clip_paths)
                clip_attr = f' clip-path="url(#cp_{mid_str}_{ones[1]})"'

            mask_inner = [f'<rect x="0" y="0" width="460" height="320" fill="black" />']
            # White region inside base (clipped if 2 or 3 ones)
            if len(ones) == 3:
                defs.append(
                    f'<clipPath id="cp3_{mid_str}"><circle cx="{circles[ones[2]][0]}" cy="{circles[ones[2]][1]}" r="{rad}" /></clipPath>'
                )
                mask_inner.append(
                    f'<g clip-path="url(#cp3_{mid_str})"><circle cx="{circles[base][0]}" cy="{circles[base][1]}" r="{rad}" fill="white"{clip_attr} /></g>'
                )
            else:
                mask_inner.append(f'<circle cx="{circles[base][0]}" cy="{circles[base][1]}" r="{rad}" fill="white"{clip_attr} />')

            for zi in zeros:
                mask_inner.append(f'<circle cx="{circles[zi][0]}" cy="{circles[zi][1]}" r="{rad}" fill="black" />')

            defs.append(f'<mask id="{mid_str}">{"".join(mask_inner)}</mask>')
            shaded_layers.append(f'<rect x="0" y="0" width="460" height="320" fill="url(#venn-hatch)" mask="url(#{mid_str})" />')

        witness_marks: list[str] = []
        for wo in active_witness_points:
            if wo in centers:
                wx, wy = centers[wo]
                witness_marks.append(
                    f'<text x="{wx}" y="{wy + 5}" text-anchor="middle" fill="#2ecc71" font-size="18" font-weight="bold">×</text>'
                )

        verdict_lbl = html.escape(
            (res.conclusion.render(lang) if res.is_productive and res.conclusion else f"AKÎM ({res.fallacy_code})")
        )
        badge_min = f"Suğrâ [{syl.minor.form.value}:{syl.minor.modality.label.code}]"
        badge_maj = f"Kübrâ [{syl.major.form.value}:{syl.major.modality.label.code}]"

        svg = (
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 320" '
            'style="width:100%;max-width:520px;background:#0f1620;border-radius:10px;border:1px solid #2b3a4b;">'
            f'<defs>{"".join(defs)}</defs>'
            + "".join(shaded_layers)
            + f'<circle cx="{cx_m}" cy="{cy_m}" r="{rad}" fill="rgba(93,173,226,0.08)" stroke="#5dade2" stroke-width="2" />'
            + f'<circle cx="{cx_s}" cy="{cy_s}" r="{rad}" fill="rgba(212,168,83,0.08)" stroke="#d4a853" stroke-width="2" />'
            + f'<circle cx="{cx_p}" cy="{cy_p}" r="{rad}" fill="rgba(46,204,113,0.08)" stroke="#2ecc71" stroke-width="2" />'
            + "".join(witness_marks)
            + f'<text x="{cx_m}" y="28" text-anchor="middle" fill="#5dade2" font-size="12" font-weight="700">M (Evsat): {m_lbl}</text>'
            + f'<text x="92" y="294" text-anchor="middle" fill="#d4a853" font-size="12" font-weight="700">S (Asgar): {s_lbl}</text>'
            + f'<text x="368" y="294" text-anchor="middle" fill="#2ecc71" font-size="12" font-weight="700">P (Ekber): {p_lbl}</text>'
            + f'<text x="14" y="18" fill="#cbd5e1" font-size="10">{html.escape(badge_min)} · {html.escape(badge_maj)}</text>'
            + f'<text x="230" y="312" text-anchor="middle" fill="{"#2ecc71" if res.is_productive else "#e74c3c"}" font-size="11" font-weight="700">{verdict_lbl}</text>'
            + "</svg>"
        )

        octant_table = [
            {
                "octant": f"{s}{m}{p}",
                "S": bool(s),
                "M": bool(m),
                "P": bool(p),
                "shaded": (s, m, p) in eliminated,
            }
            for s in (0, 1)
            for m in (0, 1)
            for p in (0, 1)
        ]
        return {
            "figure": fig.value,
            "is_productive": res.is_productive,
            "conclusion": res.conclusion.as_dict() if res.conclusion else None,
            "fallacy_code": res.fallacy_code,
            "eliminated_octants": [f"{s}{m}{p}" for (s, m, p) in sorted(eliminated)],
            "witnesses": witnesses,
            "octants": octant_table,
            "svg": svg,
        }
