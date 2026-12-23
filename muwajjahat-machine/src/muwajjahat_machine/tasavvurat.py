"""Tasavvurāt Engine: Nisab-ı Erba‘a (Four Relations), Külliyât-ı Hams (Five Predicables),
and Kavl-i Şârih (Definitions: Ḥadd & Rasm Validator).

Grounded in Burhān-ı Gelenbevî, Cilt 1 (pp. 112–235).
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class FourRelation(str, Enum):
    TASAWI = "tasawi"                          # التساوي / Tesâvî (Coextensive: A = B)
    UMUM_KHUSUS_MUTLAQ = "umum_khusus_mutlaq"  # العموم والخصوص المطلق (A ⊂ B or B ⊂ A)
    UMUM_KHUSUS_MIN_WAJH = "umum_khusus_min_wajh"  # العموم والخصوص من وجه (Overlapping)
    TABAYUN = "tabayun"                        # التباين / Tebâyün (Disjoint: A ∩ B = ∅)


RELATION_LABELS: dict[FourRelation, dict[str, str]] = {
    FourRelation.TASAWI: {
        "ar": "التساوي (كل أ ب وكل ب أ)",
        "tr": "Tesâvî (Eşitlik — Her A B'dir ve Her B A'dır)",
        "en": "Coextensiveness (A = B)",
    },
    FourRelation.UMUM_KHUSUS_MUTLAQ: {
        "ar": "العموم والخصوص المطلق (أحدهما أعم مطلقاً)",
        "tr": "Umûm ve Husûs Mutlak (Tam Kapsama — Biri Diğerinden Mutlaka E‘amm)",
        "en": "Absolute Subordination (Proper Inclusion: A ⊂ B or B ⊂ A)",
    },
    FourRelation.UMUM_KHUSUS_MIN_WAJH: {
        "ar": "العموم والخصوص من وجه (اجتماع وافتراق من الطرفين)",
        "tr": "Umûm ve Husûs Min Vechin (Kısmi Kesişim)",
        "en": "Partial Overlap (Cross-Cutting Intersection)",
    },
    FourRelation.TABAYUN: {
        "ar": "التباين الكلي (لا شيء من أ ب)",
        "tr": "Tebâyün (Tam Ayrıklık — Hiçbir A, B Değildir)",
        "en": "Total Disjointness (A ∩ B = ∅)",
    },
}


class Predicable(str, Enum):
    NAW = "naw"            # النوع / Nev‘ (Species)
    JINS = "jins"          # الجنس / Cins (Genus)
    FASL = "fasl"          # الفصل / Fasıl (Differentia)
    KHASSA = "khassa"      # الخاصة / Hâssa (Proprium)
    ARAD_AMM = "arad_amm"  # العرض العام / Araz-ı Âmm (General Accident)


class DefinitionKind(str, Enum):
    HADD_TAM = "hadd_tamm"      # الحد التام / Hadd-i Tâm (Proximate Genus + Proximate Differentia)
    HADD_NAQIS = "hadd_naqis"  # الحد الناقص / Hadd-i Nâkıs (Differentia alone or Remote Genus + Differentia)
    RASM_TAM = "rasm_tamm"      # الرسم التام / Resm-i Tâm (Proximate Genus + Proprium)
    RASM_NAQIS = "rasm_naqis"  # الرسم الناقص / Resm-i Nâkıs (Proprium alone or Remote Genus + Proprium)
    FASID = "fasid"            # تعريف فاسد / Ta‘rîf-i Fâsid (Invalid Definition)


@dataclass(frozen=True, slots=True)
class ConceptTerm:
    """A universal concept defined by its finite extension set (for exact set-theoretic Nisab-ı Erba‘a)."""

    name: str
    extension: frozenset[str]

    @classmethod
    def from_list(cls, name: str, items: list[str] | set[str]) -> ConceptTerm:
        return cls(name=name, extension=frozenset(items))


class TasavvuratEngine:
    """Computes Porphyrian concept relations, complement relations, and definition classification."""

    def analyze_four_relations(
        self,
        a: ConceptTerm,
        b: ConceptTerm,
        universe: frozenset[str] | set[str] | None = None,
    ) -> dict:
        """Compute exact Nisab-ı Erba‘a between A and B, truth of A/E/I/O, and relation of complements (~A, ~B)."""
        ext_a = a.extension
        ext_b = b.extension
        univ = frozenset(universe) if universe is not None else (ext_a | ext_b | {"__other__"})
        if not ext_a or not ext_b:
            raise ValueError("Both concepts must have non-empty extensions for Nisab-ı Erba‘a.")

        a_in_b = ext_a <= ext_b
        b_in_a = ext_b <= ext_a
        inter = ext_a & ext_b

        if a_in_b and b_in_a:
            rel = FourRelation.TASAWI
            direction = "equal"
        elif a_in_b:
            rel = FourRelation.UMUM_KHUSUS_MUTLAQ
            direction = f"{b.name} is broader (أعم) than {a.name}"
        elif b_in_a:
            rel = FourRelation.UMUM_KHUSUS_MUTLAQ
            direction = f"{a.name} is broader (أعم) than {b.name}"
        elif inter:
            rel = FourRelation.UMUM_KHUSUS_MIN_WAJH
            direction = "overlap"
        else:
            rel = FourRelation.TABAYUN
            direction = "disjoint"

        # Exact categorical truth values (for A -> B)
        truths = {
            "A(A,B)": a_in_b,
            "E(A,B)": len(inter) == 0,
            "I(A,B)": len(inter) > 0,
            "O(A,B)": not a_in_b,
        }

        # Complement relation (النسبة بين النقيضين, Gelenbevî pp. 142-145)
        comp_a = univ - ext_a
        comp_b = univ - ext_b
        if comp_a and comp_b:
            ca_in_cb = comp_a <= comp_b
            cb_in_ca = comp_b <= comp_a
            c_inter = comp_a & comp_b
            if ca_in_cb and cb_in_ca:
                comp_rel = FourRelation.TASAWI
            elif ca_in_cb or cb_in_ca:
                comp_rel = FourRelation.UMUM_KHUSUS_MUTLAQ
            elif c_inter:
                comp_rel = FourRelation.UMUM_KHUSUS_MIN_WAJH
            else:
                comp_rel = FourRelation.TABAYUN
        else:
            # Classical rule when universe has elements outside A U B:
            comp_rel = {
                FourRelation.TASAWI: FourRelation.TASAWI,
                FourRelation.UMUM_KHUSUS_MUTLAQ: FourRelation.UMUM_KHUSUS_MUTLAQ,
                FourRelation.UMUM_KHUSUS_MIN_WAJH: FourRelation.UMUM_KHUSUS_MIN_WAJH,
                FourRelation.TABAYUN: FourRelation.UMUM_KHUSUS_MIN_WAJH,
            }[rel]

        return {
            "a": a.name,
            "b": b.name,
            "relation": rel.value,
            "label": RELATION_LABELS[rel],
            "direction": direction,
            "intersection": sorted(inter),
            "a_only": sorted(ext_a - ext_b),
            "b_only": sorted(ext_b - ext_a),
            "categorical_truths": truths,
            "complement_relation": {
                "relation": comp_rel.value,
                "label": RELATION_LABELS[comp_rel],
                "rule_en": (
                    "Complements of disjoint (tabāyun) terms under a non-exhaustive universe stand in partial overlap (min wajh); "
                    "coextensive terms stay coextensive; subordination reverses direction."
                ),
            },
        }

    def validate_definition(
        self,
        definiendum: str,
        components: list[dict],
        *,
        is_coextensive: bool = True,
        more_obscure_than_definiendum: bool = False,
        contains_definiendum: bool = False,
        shared_terms_equivocal: bool = False,
    ) -> dict:
        """Classify and validate a Qawl Shāriḥ (definition) per Burhān-ı Gelenbevî (pp. 212–235).

        Each component dict has: {"term": str, "predicable": Predicable value, "proximate": bool}.
        """
        errors: list[dict[str, str]] = []
        if contains_definiendum or any(c["term"].strip().lower() == definiendum.strip().lower() for c in components):
            errors.append({
                "code": "DAWR_CIRCULARITY",
                "ar": "الدور (توقف معرفة الشيء على نفسه في الحد).",
                "tr": "Devr-i Tekaddümî (Ta‘rîf edilenin ta‘rîfde yer alması).",
                "en": "Circularity (Dawr): definiendum appears inside its own definition.",
            })
        if more_obscure_than_definiendum:
            errors.append({
                "code": "AKHFA_MORE_OBSCURE",
                "ar": "كون المعرِّف أخفى من المعرَّف (يجب أن يكون أجلى وأعرف).",
                "tr": "Mu‘arrifin mu‘arrefden ahfâ (daha gizli) olması.",
                "en": "Obscurity violation: definition is less known than the definiendum.",
            })
        if shared_terms_equivocal:
            errors.append({
                "code": "ALFAZ_GHER_MUBAYYANA",
                "ar": "استعمال الألفاظ المشتركة أو الغريبة بلا قرينة.",
                "tr": "Müşterek veya garîb elfâzın karînesiz isti‘mâli.",
                "en": "Equivocal/ambiguous terms used without disambiguation.",
            })

        preds = [Predicable(c["predicable"]) for c in components]
        has_jins = Predicable.JINS in preds
        has_prox_jins = any(Predicable(c["predicable"]) == Predicable.JINS and c.get("proximate", True) for c in components)
        has_fasl = Predicable.FASL in preds
        has_khassa = Predicable.KHASSA in preds

        if not is_coextensive and not (has_fasl or has_khassa):
            errors.append({
                "code": "NON_COEXTENSIVE",
                "ar": "عدم الاطراد أو الانعكاس (عدم مساواة المعرِّف للمعرَّف في الصدق).",
                "tr": "Ta‘rîfin ağyârını mâni‘ ve efrâdını câmi‘ olmaması (adem-i tesâvî).",
                "en": "Non-coextensive definition (neither jāmīʿ nor māniʿ).",
            })

        if errors:
            kind = DefinitionKind.FASID
            desc = {
                "ar": "تعريف فاسد لإخلاله بشرائط القول الشارح.",
                "tr": "Ta‘rîf-i fâsid: Kavl-i şârih şartlarından birini ihlâl ediyor.",
                "en": "Invalid Definition (Taʿrīf Fāsid) due to rule violation(s).",
            }
        elif has_prox_jins and has_fasl and is_coextensive:
            kind = DefinitionKind.HADD_TAM
            desc = {
                "ar": "الحد التام: مركب من الجنس القريب والفصل القريب.",
                "tr": "Hadd-i Tâm: Cins-i karîb ve fasl-ı karîbden mürekkeb hakîkî ta‘rîf.",
                "en": "Complete Essential Definition (Ḥadd Tāmm): proximate genus + differentia.",
            }
        elif has_fasl:
            kind = DefinitionKind.HADD_NAQIS
            desc = {
                "ar": "الحد الناقص: بالفصل وحده أو بالجنس البعيد والفصل.",
                "tr": "Hadd-i Nâkıs: Yalnız fasıl ile veya cins-i ba‘îd ve fasıl ile yapılan ta‘rîf.",
                "en": "Incomplete Essential Definition (Ḥadd Nāqiṣ): differentia alone or remote genus + differentia.",
            }
        elif has_prox_jins and has_khassa and is_coextensive:
            kind = DefinitionKind.RASM_TAM
            desc = {
                "ar": "الرسم التام: مركب من الجنس القريب والخاصة.",
                "tr": "Resm-i Tâm: Cins-i karîb ve hâssadan mürekkeb ta‘rîf.",
                "en": "Complete Description (Rasm Tāmm): proximate genus + proprium.",
            }
        elif has_khassa:
            kind = DefinitionKind.RASM_NAQIS
            desc = {
                "ar": "الرسم الناقص: بالخاصة وحدها أو بالجنس البعيد والخاصة.",
                "tr": "Resm-i Nâkıs: Yalnız hâssa ile veya cins-i ba‘îd ve hâssa ile yapılan ta‘rîf.",
                "en": "Incomplete Description (Rasm Nāqiṣ): proprium alone or remote genus + proprium.",
            }
        else:
            kind = DefinitionKind.FASID
            desc = {
                "ar": "تعريف فاسد لخلوه عن الفصل والخاصة المميزة.",
                "tr": "Ta‘rîf-i fâsid: Fasıl veya hâssa gibi mümeyyiz bir cüz bulunmuyor.",
                "en": "Invalid Definition: lacks a differentiating differentia (faṣl) or proprium (khāṣṣa).",
            }

        return {
            "definiendum": definiendum,
            "kind": kind.value,
            "explanation": desc,
            "has_genus": has_jins,
            "has_proximate_genus": has_prox_jins,
            "has_differentia": has_fasl,
            "has_proprium": has_khassa,
            "violations": errors,
            "is_valid": kind != DefinitionKind.FASID,
        }
