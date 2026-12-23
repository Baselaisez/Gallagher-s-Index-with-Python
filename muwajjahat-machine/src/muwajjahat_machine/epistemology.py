"""Epistemic Matter (Mevâdd-ı Edille), Five Arts (Sınâʿât-ı Hams), and Burhān Limmī vs. Innī.

Grounded in Burhān-ı Gelenbevî, Bâb-ı Hâmis (pp. 614–640).
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from .syllogism import LogicSchool, QiyasEngine, Syllogism


class FiveArt(str, Enum):
    BURHAN = "burhan"    # البرهان / Burhân (Demonstration — Yakîniyyât)
    CEDEL = "cedel"      # الجدل / Cedel (Dialectics — Meşhûrât & Müsellemât)
    HITABET = "hitabet"  # الخطابة / Hitâbet (Rhetoric — Makbûlât & Maznûnât)
    SIIR = "siir"        # الشعر / Şi‘r (Poetics — Muhayyelât)
    SAFSATA = "safsata"  # السفسطة / Safsata & Mugâlata (Sophistry — Mevhûmât & Cehliyye)


class CausalRole(str, Enum):
    CAUSE_REALITY_AND_MIND = "cause_reality_and_mind"  # علة في الخارج والذهن -> برهان لمّي
    SIGN_MIND_ONLY = "sign_mind_only"                  # علة في الذهن فقط -> برهان إنّي
    UNSPECIFIED = "unspecified"


class EpistemicMatter(str, Enum):
    # Yakîniyyât (6 Bedîhiyyât + Nazariyyât) -> Burhân
    EVVELIYAT = "evveliyat"       # الأوليات / Evveliyât (Self-evident axioms)
    MUSAHEDAT = "musahedat"       # المشاهدات / Müşâhedât (Sensory & inner observation)
    MUCERREBAT = "mucerrebat"     # المجربات / Mücerrebât (Repeated experience)
    HADSIYYAT = "hadsiyyat"       # الحدسيات / Hadsiyyât (Intuitive inference)
    MUTEVATIRAT = "mutevatirat"   # المتواترات / Mütevâtirât (Mass-transmitted testimony)
    FITRIYYAT = "fitriyyat"       # الفطريات / Fıtriyyât (Qiyāsātuhā maʿahā)
    NAZARIYYAT = "nazariyyat"     # النظريات / Nazariyyât (Demonstratively acquired certainties)
    # Cedel
    MESHURAT = "meshurat"         # المشهورات / Meşhûrât (Widely accepted endoxa)
    MUSELLEMAT = "musellemat"     # المسلمات / Müsellemât (Conceded by interlocutor)
    # Hitâbet
    MAKBULAT = "makbulat"         # المقبولات / Makbûlât (Trusted authority)
    MAZNUNAT = "maznunat"         # المظنونات / Maznûnât (Probable opinions)
    # Şi‘r
    MUHAYYELAT = "muhayyelat"     # المخيلات / Muhayyelât (Imaginative evocations)
    # Safsata
    MEVHUMAT = "mevhumat"         # الوهميات / Mevhûmât (Estimative illusions)
    CEHLIYYE = "cehliyye"         # الجهليات المركبة / Cehliyye-i Mürekkebe (Compound falsehood)


@dataclass(frozen=True, slots=True)
class MatterMeta:
    matter: EpistemicMatter
    rank: int
    art: FiveArt
    is_yaqini: bool
    ar: str
    tr: str
    en: str


MATTER_REGISTRY: dict[EpistemicMatter, MatterMeta] = {
    EpistemicMatter.EVVELIYAT: MatterMeta(EpistemicMatter.EVVELIYAT, 100, FiveArt.BURHAN, True, "الأوليات", "Evveliyât", "Primary Axioms"),
    EpistemicMatter.MUSAHEDAT: MatterMeta(EpistemicMatter.MUSAHEDAT, 95, FiveArt.BURHAN, True, "المشاهدات", "Müşâhedât", "Sensory/Inner Observation"),
    EpistemicMatter.FITRIYYAT: MatterMeta(EpistemicMatter.FITRIYYAT, 92, FiveArt.BURHAN, True, "الفطريات (قياساتها معها)", "Fıtriyyât (Kıyâsâtühâ Ma‘ahâ)", "Natural Syllogistic Axioms"),
    EpistemicMatter.MUCERREBAT: MatterMeta(EpistemicMatter.MUCERREBAT, 90, FiveArt.BURHAN, True, "المجربات", "Mücerrebât", "Empirical Inductions"),
    EpistemicMatter.HADSIYYAT: MatterMeta(EpistemicMatter.HADSIYYAT, 88, FiveArt.BURHAN, True, "الحدسيات", "Hadsiyyât", "Scientific Intuitions"),
    EpistemicMatter.MUTEVATIRAT: MatterMeta(EpistemicMatter.MUTEVATIRAT, 85, FiveArt.BURHAN, True, "المتواترات", "Mütevâtirât", "Mass Testimony"),
    EpistemicMatter.NAZARIYYAT: MatterMeta(EpistemicMatter.NAZARIYYAT, 80, FiveArt.BURHAN, True, "النظريات", "Nazariyyât", "Demonstrated Theorems"),
    EpistemicMatter.MESHURAT: MatterMeta(EpistemicMatter.MESHURAT, 60, FiveArt.CEDEL, False, "المشهورات", "Meşhûrât", "Widely Accepted Endoxa"),
    EpistemicMatter.MUSELLEMAT: MatterMeta(EpistemicMatter.MUSELLEMAT, 55, FiveArt.CEDEL, False, "المسلمات", "Müsellemât", "Dialectical Concessions"),
    EpistemicMatter.MAKBULAT: MatterMeta(EpistemicMatter.MAKBULAT, 45, FiveArt.HITABET, False, "المقبولات", "Makbûlât", "Authoritative Testimony"),
    EpistemicMatter.MAZNUNAT: MatterMeta(EpistemicMatter.MAZNUNAT, 35, FiveArt.HITABET, False, "المظنونات", "Maznûnât", "Probable Opinions"),
    EpistemicMatter.MUHAYYELAT: MatterMeta(EpistemicMatter.MUHAYYELAT, 25, FiveArt.SIIR, False, "المخيلات", "Muhayyelât", "Poetic Imaginings"),
    EpistemicMatter.MEVHUMAT: MatterMeta(EpistemicMatter.MEVHUMAT, 15, FiveArt.SAFSATA, False, "الوهميات", "Mevhûmât", "Estimative Illusions"),
    EpistemicMatter.CEHLIYYE: MatterMeta(EpistemicMatter.CEHLIYYE, 10, FiveArt.SAFSATA, False, "الجهليات", "Cehliyye-i Mürekkebe", "Compound Ignorance / Falsehood"),
}

ART_LABELS: dict[FiveArt, dict[str, str]] = {
    FiveArt.BURHAN: {"ar": "البرهان", "tr": "Burhân", "en": "Demonstration (Apodeixis)"},
    FiveArt.CEDEL: {"ar": "الجدل", "tr": "Cedel", "en": "Dialectic"},
    FiveArt.HITABET: {"ar": "الخطابة", "tr": "Hitâbet", "en": "Rhetoric"},
    FiveArt.SIIR: {"ar": "الشعر", "tr": "Şi‘r", "en": "Poetics"},
    FiveArt.SAFSATA: {"ar": "السفسطة والمغالطة", "tr": "Safsata / Mugâlata", "en": "Sophistry"},
}


class BurhanAnalyzer:
    """Evaluates both formal validity (Ṣūrat al-Qiyās) and epistemic matter (Māddat al-Qiyās)."""

    def evaluate(
        self,
        syl: Syllogism,
        minor_matter: EpistemicMatter | str = EpistemicMatter.NAZARIYYAT,
        major_matter: EpistemicMatter | str = EpistemicMatter.EVVELIYAT,
        *,
        causal_role: CausalRole | str = CausalRole.UNSPECIFIED,
        equivocal_middle: bool = False,
        school: LogicSchool | str = LogicSchool.SHAMSIYYA_GELENBEVI,
    ) -> dict:
        mm = EpistemicMatter(minor_matter)
        mjm = EpistemicMatter(major_matter)
        crole = CausalRole(causal_role)
        engine = QiyasEngine(school=school)
        form_res = engine.evaluate(syl)

        meta_min = MATTER_REGISTRY[mm]
        meta_maj = MATTER_REGISTRY[mjm]
        weakest_meta = meta_min if meta_min.rank <= meta_maj.rank else meta_maj

        material_fallacies: list[dict[str, str]] = []
        if equivocal_middle:
            material_fallacies.append({
                "code": "EQUIVOCATION",
                "ar": "الاشتراك اللفظي في الحد الأوسط (بطلان تكرر الأوسط معنىً).",
                "tr": "Hadd-i evsatta iştirâk-ı lafzî (lafzen müşterek, ma‘nen gayr-ı mükerrer).",
                "en": "Equivocation (Ishtirāk al-Lafẓ): middle term differs in meaning between premises.",
            })
        if form_res.conclusion and (form_res.conclusion == syl.minor or form_res.conclusion == syl.major):
            material_fallacies.append({
                "code": "PETITIO_PRINCIPII",
                "ar": "المصادرة على المطلوب (النتيجة عين إحدى المقدمتين).",
                "tr": "Müsâdere ale'l-matlûb (netîcenin mukaddimelerden biriyle aynı olması).",
                "en": "Begging the Question (Muṣādara ʿalā l-Maṭlūb): conclusion duplicates a premise.",
            })
        if mm in (EpistemicMatter.MEVHUMAT, EpistemicMatter.CEHLIYYE) or mjm in (
            EpistemicMatter.MEVHUMAT,
            EpistemicMatter.CEHLIYYE,
        ):
            material_fallacies.append({
                "code": "FALSE_MATTER",
                "ar": "فساد المادة لابتناء القياس على الوهميات أو الجهليات.",
                "tr": "Fesâd-ı mâdde: Kıyâs mevhûmât veya cehliyyât üzere mebnîdir.",
                "en": "Corrupt Material Premise: argument relies on illusions (mevhūmāt) or false beliefs (cehliyye).",
            })

        art = FiveArt.SAFSATA if material_fallacies else weakest_meta.art
        burhan_kind = "NONE"
        if form_res.is_productive and not material_fallacies and art == FiveArt.BURHAN:
            if crole == CausalRole.CAUSE_REALITY_AND_MIND:
                burhan_kind = "BURHAN_LIMMI"
            elif crole == CausalRole.SIGN_MIND_ONLY:
                burhan_kind = "BURHAN_INNI"
            else:
                burhan_kind = "BURHAN_GENERAL"

        burhan_desc = {
            "BURHAN_LIMMI": {
                "ar": "برهان لمّي: الأوسط علة لوجود النتيجة في الذهن والخارج معاً.",
                "tr": "Burhân-ı Limmî: Hadd-i evsat netîceye hem zihnen hem hâricen illettir.",
                "en": "Burhān Limmī (Demonstration of the Why): middle term is the real cause in both mind and reality.",
            },
            "BURHAN_INNI": {
                "ar": "برهان إنّي: الأوسط علة للتصديق الذهني بالنتيجة لا لوجودها الخارجي.",
                "tr": "Burhân-ı İnnî: Hadd-i evsat netîceye yalnız zihnen (tasdîken) illet olup hâricen mâlûl veya işârettir.",
                "en": "Burhān Innī (Demonstration of the That): middle term is epistemic sign/effect in mind only.",
            },
            "BURHAN_GENERAL": {
                "ar": "برهان يقيني مطلق (مقدماته يقينية وصورته منتجة).",
                "tr": "Mutlak Burhân (sûreten müntic ve mâddeten yakînî).",
                "en": "Valid Apodeictic Demonstration (Yaqīnī premises & valid form; causal direction unspecified).",
            },
            "NONE": {
                "ar": "ليس ببرهان يقيني (إما لخلل في الصورة أو لنزول المادة عن اليقين).",
                "tr": "Burhân değildir (ya sûreten akîm veya mâddeten yakînin dûnundadır).",
                "en": "Not a Burhān (either formally sterile, sophistical, or below Yaqīnī certainty).",
            },
        }[burhan_kind]

        return {
            "formal_result": form_res.as_dict(),
            "minor_matter": {
                "id": mm.value,
                "rank": meta_min.rank,
                "ar": meta_min.ar,
                "tr": meta_min.tr,
                "en": meta_min.en,
            },
            "major_matter": {
                "id": mjm.value,
                "rank": meta_maj.rank,
                "ar": meta_maj.ar,
                "tr": meta_maj.tr,
                "en": meta_maj.en,
            },
            "propagated_rank": 0 if material_fallacies else weakest_meta.rank,
            "art": {"id": art.value, **ART_LABELS[art]},
            "burhan_kind": burhan_kind,
            "burhan_explanation": burhan_desc,
            "material_fallacies": material_fallacies,
            "is_sound_demonstration": burhan_kind != "NONE",
        }
