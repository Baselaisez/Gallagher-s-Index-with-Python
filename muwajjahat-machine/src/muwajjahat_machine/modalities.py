"""The 15-Modality System (Muwajjahāt / Müveccehât) & Entailment Lattice."""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from .terminology import TrilingualLabel


class ModalityKind(str, Enum):
    BASITA = "basita"        # البسيطة / Basîta (8 simple modalities)
    MURAKKABA = "murakkaba"  # المركبة / Mürekkebe (7 compound modalities)
    AUXILIARY = "auxiliary"  # Auxiliary dual/converse modalities used in Tanāquḍ & ʿAks


@dataclass(frozen=True, slots=True)
class Modality:
    """Represents a modal operator in the post-classical Islamic logic tradition."""

    id: str
    label: TrilingualLabel
    kind: ModalityKind
    is_fiiliyya: bool          # Entails al-muṭlaqa al-ʿāmma (actualized in at least one time)
    is_wasfi: bool             # Tied to the subject's description (waṣf al-ʿunwān)
    is_daruri: bool            # Necessary (ḍarūrī bi-ḥasab al-dhāt or al-waṣf)
    is_daimi: bool             # Perpetual (dāʾim bi-ḥasab al-dhāt or al-waṣf)
    is_temporal_specific: bool # Waqtiyya / Muntashira
    has_la_dawam: bool         # Compound restriction: lā-dawām (bi-ḥasab al-dhāt)
    has_la_darura: bool        # Compound restriction: lā-ḍarūra (bi-ḥasab al-dhāt)
    base_modality_id: str | None = None
    restriction_modality_id: str | None = None
    strength_rank: int = 0     # Higher = stronger (partial order reference)
    definition_ar: str = ""
    definition_tr: str = ""
    definition_en: str = ""

    def as_dict(self) -> dict:
        return {
            "id": self.id,
            "label": self.label.as_dict(),
            "kind": self.kind.value,
            "is_fiiliyya": self.is_fiiliyya,
            "is_wasfi": self.is_wasfi,
            "is_daruri": self.is_daruri,
            "is_daimi": self.is_daimi,
            "is_temporal_specific": self.is_temporal_specific,
            "has_la_dawam": self.has_la_dawam,
            "has_la_darura": self.has_la_darura,
            "base_modality_id": self.base_modality_id,
            "restriction_modality_id": self.restriction_modality_id,
            "strength_rank": self.strength_rank,
            "definition_ar": self.definition_ar,
            "definition_tr": self.definition_tr,
            "definition_en": self.definition_en,
        }


# ---------------------------------------------------------------------------
# 15 Core Modalities (8 Basāʾiṭ + 7 Murakkabāt) + Auxiliary Modalities
# ---------------------------------------------------------------------------
_MODALITY_LIST: list[Modality] = [
    # === 8 BASĀʾIṬ (SIMPLE) ===
    Modality(
        id="daruriyya_mutlaqa",
        label=TrilingualLabel("D1", "الضرورية المطلقة", "Zarûriyye-i Mutlaka", "Absolute Necessary"),
        kind=ModalityKind.BASITA,
        is_fiiliyya=True,
        is_wasfi=False,
        is_daruri=True,
        is_daimi=True,
        is_temporal_specific=False,
        has_la_dawam=False,
        has_la_darura=False,
        strength_rank=100,
        definition_ar="ما حكم فيها بضرورة ثبوت المحمول للموضوع أو سلبه عنه ما دام ذات الموضوع موجوداً.",
        definition_tr="Zât-ı mevzû mevcut oldukça mahmûlün mevzûa sübûtunun veya selbinin zarûrî olması.",
        definition_en="Predicate holds necessarily of subject as long as subject's essence exists.",
    ),
    Modality(
        id="daima_mutlaqa",
        label=TrilingualLabel("D2", "الدائمة المطلقة", "Dâime-i Mutlaka", "Absolute Perpetual"),
        kind=ModalityKind.BASITA,
        is_fiiliyya=True,
        is_wasfi=False,
        is_daruri=False,
        is_daimi=True,
        is_temporal_specific=False,
        has_la_dawam=False,
        has_la_darura=False,
        strength_rank=90,
        definition_ar="ما حكم فيها بدوام ثبوت المحمول للموضوع أو سلبه عنه ما دام ذات الموضوع موجوداً.",
        definition_tr="Zât-ı mevzû mevcut oldukça mahmûlün mevzûa sübûtunun veya selbinin dâim olması.",
        definition_en="Predicate holds perpetually of subject across all times of subject's existence.",
    ),
    Modality(
        id="mashruta_amma",
        label=TrilingualLabel("W1", "المشروطة العامة", "Meşrûta-i Âmme", "General Conditional"),
        kind=ModalityKind.BASITA,
        is_fiiliyya=True,
        is_wasfi=True,
        is_daruri=True,
        is_daimi=True,
        is_temporal_specific=False,
        has_la_dawam=False,
        has_la_darura=False,
        strength_rank=75,
        definition_ar="ما حكم فيها بضرورة ثبوت المحمول للموضوع أو سلبه عنه بشرط وصف الموضوع.",
        definition_tr="Vasf-ı mevzû şartıyla mahmûlün sübût veya selbinin zarûrî olması.",
        definition_en="Predicate holds necessarily while the subject's description (wasf) holds.",
    ),
    Modality(
        id="urfiyya_amma",
        label=TrilingualLabel("W2", "العرفية العامة", "Örfiyye-i Âmme", "General Conventional"),
        kind=ModalityKind.BASITA,
        is_fiiliyya=True,
        is_wasfi=True,
        is_daruri=False,
        is_daimi=True,
        is_temporal_specific=False,
        has_la_dawam=False,
        has_la_darura=False,
        strength_rank=65,
        definition_ar="ما حكم فيها بدوام ثبوت المحمول للموضوع أو سلبه عنه ما دام ذات الموضوع موصوفاً بالعنوان.",
        definition_tr="Mevzû unvânı ile muttasıf oldukça mahmûlün sübût veya selbinin dâim olması.",
        definition_en="Predicate holds perpetually while the subject's description (wasf) holds.",
    ),
    Modality(
        id="waqtiyya_mutlaqa",
        label=TrilingualLabel("T1", "الوقتية المطلقة", "Vaktiyye-i Mutlaka", "Absolute Temporal (Specific Time)"),
        kind=ModalityKind.BASITA,
        is_fiiliyya=True,
        is_wasfi=False,
        is_daruri=True,
        is_daimi=False,
        is_temporal_specific=True,
        has_la_dawam=False,
        has_la_darura=False,
        strength_rank=55,
        definition_ar="ما حكم فيها بضرورة النسبة في وقت معين من أوقات وجود الموضوع، بلا قيد اللادوام.",
        definition_tr="Muayyen bir vakitte nispetin zarûrî olması (lâ-devâm kaydı olmaksızın).",
        definition_en="Predicate holds necessarily at a specific designated time, without a non-perpetuity clause.",
    ),
    Modality(
        id="muntashira_mutlaqa",
        label=TrilingualLabel("T2", "المنتشرة المطلقة", "Münteşire-i Mutlaka", "Absolute Spread-Time"),
        kind=ModalityKind.BASITA,
        is_fiiliyya=True,
        is_wasfi=False,
        is_daruri=True,
        is_daimi=False,
        is_temporal_specific=True,
        has_la_dawam=False,
        has_la_darura=False,
        strength_rank=45,
        definition_ar="ما حكم فيها بضرورة النسبة في وقت غير معين من أوقات وجود الموضوع، بلا قيد اللادوام.",
        definition_tr="Gayr-i muayyen bir vakitte nispetin zarûrî olması (lâ-devâm kaydı olmaksızın).",
        definition_en="Predicate holds necessarily at some unspecified time, without a non-perpetuity clause.",
    ),
    Modality(
        id="mutlaqa_amma",
        label=TrilingualLabel("A1", "المطلقة العامة", "Mutlaka-i Âmme", "General Absolute (Actual)"),
        kind=ModalityKind.BASITA,
        is_fiiliyya=True,
        is_wasfi=False,
        is_daruri=False,
        is_daimi=False,
        is_temporal_specific=False,
        has_la_dawam=False,
        has_la_darura=False,
        strength_rank=30,
        definition_ar="ما حكم فيها بثبوت المحمول للموضوع أو سلبه عنه بالفعل في الجملة.",
        definition_tr="Nispetin bilfiil vukû bulması (en az bir vakitte sübût veya selb).",
        definition_en="Predicate holds actually at some time during the subject's existence.",
    ),
    Modality(
        id="mumkina_amma",
        label=TrilingualLabel("M1", "الممكنة العامة", "Mümkin-i Âmme", "General Possible"),
        kind=ModalityKind.BASITA,
        is_fiiliyya=False,
        is_wasfi=False,
        is_daruri=False,
        is_daimi=False,
        is_temporal_specific=False,
        has_la_dawam=False,
        has_la_darura=False,
        strength_rank=10,
        definition_ar="ما حكم فيها برفع الضرورة عن الجانب المخالف للحكم.",
        definition_tr="Hükmün muhâlif tarafından zarûretin selbedilmesi.",
        definition_en="The opposite of the predicate is not necessary (one-sided possibility).",
    ),
    # === 7 MURAKKABĀT (COMPOUND) ===
    Modality(
        id="mashruta_khassa",
        label=TrilingualLabel("C1", "المشروطة الخاصة", "Meşrûta-i Hâssa", "Special Conditional"),
        kind=ModalityKind.MURAKKABA,
        is_fiiliyya=True,
        is_wasfi=True,
        is_daruri=True,
        is_daimi=True,
        is_temporal_specific=False,
        has_la_dawam=True,
        has_la_darura=False,
        base_modality_id="mashruta_amma",
        restriction_modality_id="mutlaqa_amma",
        strength_rank=80,
        definition_ar="المشروطة العامة مقيدة باللادوام بحسب الذات.",
        definition_tr="Meşrûta-i âmme ile zâtî lâ-devâm (mutlaka-i âmme-i muhâlife) terkîbi.",
        definition_en="General Conditional + non-perpetuity (not perpetually so in essence).",
    ),
    Modality(
        id="urfiyya_khassa",
        label=TrilingualLabel("C2", "العرفية الخاصة", "Örfiyye-i Hâssa", "Special Conventional"),
        kind=ModalityKind.MURAKKABA,
        is_fiiliyya=True,
        is_wasfi=True,
        is_daruri=False,
        is_daimi=True,
        is_temporal_specific=False,
        has_la_dawam=True,
        has_la_darura=False,
        base_modality_id="urfiyya_amma",
        restriction_modality_id="mutlaqa_amma",
        strength_rank=70,
        definition_ar="العرفية العامة مقيدة باللادوام بحسب الذات.",
        definition_tr="Örfiyye-i âmme ile zâtî lâ-devâm terkîbi.",
        definition_en="General Conventional + non-perpetuity (not perpetually so in essence).",
    ),
    Modality(
        id="wujudiyya_la_daruriyya",
        label=TrilingualLabel("C3", "الوجودية اللاضرورية", "Vücûdiyye-i Lâ-Zarûriyye", "Non-Necessary Existential"),
        kind=ModalityKind.MURAKKABA,
        is_fiiliyya=True,
        is_wasfi=False,
        is_daruri=False,
        is_daimi=False,
        is_temporal_specific=False,
        has_la_dawam=False,
        has_la_darura=True,
        base_modality_id="mutlaqa_amma",
        restriction_modality_id="mumkina_amma",
        strength_rank=35,
        definition_ar="المطلقة العامة مقيدة باللاضرورة بحسب الذات (أي ممكنة عامة مخالفة).",
        definition_tr="Mutlaka-i âmme ile lâ-zarûret (mümkin-i âmme-i muhâlife) terkîbi.",
        definition_en="General Absolute + non-necessity of the asserted side.",
    ),
    Modality(
        id="wujudiyya_la_daima",
        label=TrilingualLabel("C4", "الوجودية اللادائمة", "Vücûdiyye-i Lâ-Dâime", "Non-Perpetual Existential"),
        kind=ModalityKind.MURAKKABA,
        is_fiiliyya=True,
        is_wasfi=False,
        is_daruri=False,
        is_daimi=False,
        is_temporal_specific=False,
        has_la_dawam=True,
        has_la_darura=False,
        base_modality_id="mutlaqa_amma",
        restriction_modality_id="mutlaqa_amma",
        strength_rank=40,
        definition_ar="المطلقة العامة مقيدة باللادوام بحسب الذات.",
        definition_tr="Mutlaka-i âmme ile lâ-devâm (mutlaka-i âmme-i muhâlife) terkîbi.",
        definition_en="General Absolute + non-perpetuity (actual at one time, absent at another).",
    ),
    Modality(
        id="waqtiyya",
        label=TrilingualLabel("C5", "الوقتية (المقيدة)", "Vaktiyye (Mukayyede)", "Temporal (with non-perpetuity)"),
        kind=ModalityKind.MURAKKABA,
        is_fiiliyya=True,
        is_wasfi=False,
        is_daruri=True,
        is_daimi=False,
        is_temporal_specific=True,
        has_la_dawam=True,
        has_la_darura=False,
        base_modality_id="waqtiyya_mutlaqa",
        restriction_modality_id="mutlaqa_amma",
        strength_rank=60,
        definition_ar="الوقتية المطلقة مقيدة باللادوام بحسب الذات.",
        definition_tr="Vaktiyye-i mutlaka ile lâ-devâm terkîbi.",
        definition_en="Necessary at a specific time + non-perpetuity across all times.",
    ),
    Modality(
        id="muntashira",
        label=TrilingualLabel("C6", "المنتشرة (المقيدة)", "Münteşire (Mukayyede)", "Spread-Time (with non-perpetuity)"),
        kind=ModalityKind.MURAKKABA,
        is_fiiliyya=True,
        is_wasfi=False,
        is_daruri=True,
        is_daimi=False,
        is_temporal_specific=True,
        has_la_dawam=True,
        has_la_darura=False,
        base_modality_id="muntashira_mutlaqa",
        restriction_modality_id="mutlaqa_amma",
        strength_rank=50,
        definition_ar="المنتشرة المطلقة مقيدة باللادوام بحسب الذات.",
        definition_tr="Münteşire-i mutlaka ile lâ-devâm terkîbi.",
        definition_en="Necessary at an unspecified time + non-perpetuity across all times.",
    ),
    Modality(
        id="mumkina_khassa",
        label=TrilingualLabel("C7", "الممكنة الخاصة", "Mümkin-i Hâssa", "Special Possible (Two-Sided)"),
        kind=ModalityKind.MURAKKABA,
        is_fiiliyya=False,
        is_wasfi=False,
        is_daruri=False,
        is_daimi=False,
        is_temporal_specific=False,
        has_la_dawam=False,
        has_la_darura=True,
        base_modality_id="mumkina_amma",
        restriction_modality_id="mumkina_amma",
        strength_rank=20,
        definition_ar="الممكنة العامة مقيدة بسلب الضرورة عن الجانبين (الممكنة الخاصة).",
        definition_tr="İki taraftan da zarûretin selbi (hem îcâbı hem selbi mümkin).",
        definition_en="Two-sided contingency: neither the predicate nor its opposite is necessary.",
    ),
    # === AUXILIARY MODALITIES (used in Tanāquḍ, ʿAks Mustawī, ʿAks al-Naqīḍ) ===
    Modality(
        id="hiniyya_mutlaqa",
        label=TrilingualLabel("X1", "الحينية المطلقة", "Hîniyye-i Mutlaka", "Actual-While-Described (Ḥīniyya Muṭlaqa)"),
        kind=ModalityKind.AUXILIARY,
        is_fiiliyya=True,
        is_wasfi=True,
        is_daruri=False,
        is_daimi=False,
        is_temporal_specific=False,
        has_la_dawam=False,
        has_la_darura=False,
        strength_rank=32,
        definition_ar="ما حكم فيها بثبوت المحمول للموضوع أو سلبه عنه بالفعل في بعض أوقات الوصف.",
        definition_tr="Vasfın bulunduğu bazı vakitlerde nispetin bilfiil vukû bulması (Örfiyye-i âmmenin nakîzi).",
        definition_en="Predicate holds actually at least at one time while subject has its description.",
    ),
    Modality(
        id="hiniyya_mumkina",
        label=TrilingualLabel("X2", "الحينية الممكنة", "Hîniyye-i Mümkin", "Possible-While-Described (Ḥīniyya Mumkina)"),
        kind=ModalityKind.AUXILIARY,
        is_fiiliyya=False,
        is_wasfi=True,
        is_daruri=False,
        is_daimi=False,
        is_temporal_specific=False,
        has_la_dawam=False,
        has_la_darura=False,
        strength_rank=12,
        definition_ar="ما حكم فيها بإمكان النسبة في بعض أوقات الوصف (نقيض المشروطة العامة).",
        definition_tr="Vasfın bulunduğu bazı vakitlerde nispetin mümkin olması (Meşrûta-i âmmenin nakîzi).",
        definition_en="Contradictory of General Conditional: opposite is not necessary while description holds.",
    ),
    Modality(
        id="hiniyya_la_daima",
        label=TrilingualLabel("X3", "الحينية اللادائمة", "Hîniyye-i Lâ-Dâime", "Actual-While-Described + Non-Perpetual"),
        kind=ModalityKind.AUXILIARY,
        is_fiiliyya=True,
        is_wasfi=True,
        is_daruri=False,
        is_daimi=False,
        is_temporal_specific=False,
        has_la_dawam=True,
        has_la_darura=False,
        base_modality_id="hiniyya_mutlaqa",
        restriction_modality_id="mutlaqa_amma",
        strength_rank=42,
        definition_ar="الحينية المطلقة مقيدة باللادوام بحسب الذات (عكس المشروطة والعرفية الخاصتين الموجبتين).",
        definition_tr="Hîniyye-i mutlaka ile lâ-devâm terkîbi (Meşrûta/Örfiyye-i hâssa mûcebelerinin aksi).",
        definition_en="Converse of Special Conditional/Conventional affirmatives.",
    ),
    Modality(
        id="waqtiyya_mumkina",
        label=TrilingualLabel("X4", "الممكنة في الوقت المعين", "Vaktiyye-i Mümkin", "Possible at Specific Time"),
        kind=ModalityKind.AUXILIARY,
        is_fiiliyya=False,
        is_wasfi=False,
        is_daruri=False,
        is_daimi=False,
        is_temporal_specific=True,
        has_la_dawam=False,
        has_la_darura=False,
        strength_rank=15,
        definition_ar="رفع الضرورة عن الجانب المخالف في ذلك الوقت المعين (نقيض الوقتية المطلقة).",
        definition_tr="O muayyen vakitte zarûretin selbi (Vaktiyye-i mutlakanın nakîzi).",
        definition_en="Contradictory of Absolute Temporal: possible at the designated time.",
    ),
    Modality(
        id="daima_mumkina",
        label=TrilingualLabel("X5", "الدائمة الممكنة (أو الممكنة في جميع الأوقات)", "Dâime-i Mümkin", "Always Possible (Across All Times)"),
        kind=ModalityKind.AUXILIARY,
        is_fiiliyya=False,
        is_wasfi=False,
        is_daruri=False,
        is_daimi=True,
        is_temporal_specific=False,
        has_la_dawam=False,
        has_la_darura=False,
        strength_rank=18,
        definition_ar="إمكان الجانب الموافق في جميع أوقات وجود الذات (نقيض المنتشرة المطلقة).",
        definition_tr="Zâtın bütün vakitlerinde nispetin mümkin olması (Münteşire-i mutlakanın nakîzi).",
        definition_en="Contradictory of Absolute Spread-Time: possible at every time of subject's existence.",
    ),
    Modality(
        id="urfiyya_la_daima_fil_bad",
        label=TrilingualLabel("X6", "العرفية اللادائمة في البعض", "Örfiyye-i Lâ-Dâime fi'l-Ba'z", "Conventional + Non-Perpetual in Part"),
        kind=ModalityKind.AUXILIARY,
        is_fiiliyya=True,
        is_wasfi=True,
        is_daruri=False,
        is_daimi=True,
        is_temporal_specific=False,
        has_la_dawam=True,
        has_la_darura=False,
        base_modality_id="urfiyya_amma",
        restriction_modality_id="mutlaqa_amma",
        strength_rank=68,
        definition_ar="العرفية العامة السالبة الكلية مقيدة باللادوام في البعض (عكس السالبة الكلية من المشروطة والعرفية الخاصتين).",
        definition_tr="Örfiyye-i âmme sâlibe-i külliye + ba'zında lâ-devâm (Meşrûta/Örfiyye-i hâssa sâlibe-i külliyesinin aksi).",
        definition_en="Converse of E-Mashrūṭa Khāṣṣa / E-ʿUrfiyya Khāṣṣa: General Conventional E + particular non-perpetuity.",
    ),
]

MODALITIES: dict[str, Modality] = {m.id: m for m in _MODALITY_LIST}

BASITA_MODALITY_IDS: tuple[str, ...] = tuple(
    m.id for m in _MODALITY_LIST if m.kind == ModalityKind.BASITA
)

MURAKKABA_MODALITY_IDS: tuple[str, ...] = tuple(
    m.id for m in _MODALITY_LIST if m.kind == ModalityKind.MURAKKABA
)

ALL_CORE_MODALITY_IDS: tuple[str, ...] = tuple(
    m.id for m in _MODALITY_LIST if m.kind != ModalityKind.AUXILIARY
)


def get_modality(modality_id: str) -> Modality:
    if modality_id not in MODALITIES:
        raise KeyError(f"Unknown modality id: {modality_id!r}")
    return MODALITIES[modality_id]


# Direct entailment edges (m1 -> m2 means m1 directly implies m2 for same S, P, Form)
_ENTAILMENT_EDGES: dict[str, tuple[str, ...]] = {
    # Basāʾiṭ hierarchy
    "daruriyya_mutlaqa": ("daima_mutlaqa", "mashruta_amma", "waqtiyya_mutlaqa", "daima_mumkina"),
    "daima_mutlaqa": ("urfiyya_amma", "mutlaqa_amma", "daima_mumkina"),
    "mashruta_amma": ("urfiyya_amma", "hiniyya_mutlaqa"),
    "urfiyya_amma": ("hiniyya_mutlaqa",),
    "waqtiyya_mutlaqa": ("muntashira_mutlaqa", "waqtiyya_mumkina"),
    "muntashira_mutlaqa": ("mutlaqa_amma",),
    "hiniyya_mutlaqa": ("mutlaqa_amma", "hiniyya_mumkina"),
    "mutlaqa_amma": ("mumkina_amma",),
    # v1.8: these edges ran backwards in v1.7. Possibility at every time, at the designated
    # time, or while the description holds each contains bare possibility, not the reverse
    # (contrapose the dual necessities: daruriyya -> waqtiyya mutlaqa -> muntashira mutlaqa).
    "daima_mumkina": ("waqtiyya_mumkina",),
    "waqtiyya_mumkina": ("mumkina_amma",),
    "hiniyya_mumkina": ("mumkina_amma",),
    "mumkina_amma": (),
    # Murakkabāt -> their respective Basāʾiṭ + existential links
    "mashruta_khassa": ("mashruta_amma", "urfiyya_khassa", "hiniyya_la_daima"),
    "urfiyya_khassa": ("urfiyya_amma", "hiniyya_la_daima"),
    "hiniyya_la_daima": ("hiniyya_mutlaqa", "wujudiyya_la_daima"),
    "waqtiyya": ("waqtiyya_mutlaqa", "muntashira"),
    "muntashira": ("muntashira_mutlaqa", "wujudiyya_la_daima"),
    "wujudiyya_la_daima": ("mutlaqa_amma", "wujudiyya_la_daruriyya"),
    "wujudiyya_la_daruriyya": ("mutlaqa_amma", "mumkina_khassa"),
    "mumkina_khassa": ("mumkina_amma",),
    "urfiyya_la_daima_fil_bad": ("urfiyya_amma",),
}


class ModalityLattice:
    """Exact entailment DAG / lattice over the post-classical Muwajjahāt system."""

    def __init__(self) -> None:
        self._closure: dict[str, set[str]] = {}
        for mid in MODALITIES:
            self._closure[mid] = self._compute_closure(mid)

    def _compute_closure(self, start: str) -> set[str]:
        visited: set[str] = {start}
        stack = [start]
        while stack:
            curr = stack.pop()
            for nxt in _ENTAILMENT_EDGES.get(curr, ()):
                if nxt not in visited:
                    visited.add(nxt)
                    stack.append(nxt)
        return visited

    def entails(self, m1: str | Modality, m2: str | Modality) -> bool:
        """Returns True iff m1 entails m2 (same subject, predicate, quantity, quality)."""
        id1 = m1.id if isinstance(m1, Modality) else m1
        id2 = m2.id if isinstance(m2, Modality) else m2
        return id2 in self._closure.get(id1, set())

    def ancestors(self, m: str | Modality) -> list[Modality]:
        """All modalities entailed by m, sorted strongest to weakest."""
        mid = m.id if isinstance(m, Modality) else m
        return sorted(
            [MODALITIES[x] for x in self._closure[mid]],
            key=lambda mod: mod.strength_rank,
            reverse=True,
        )

    def strongest_common_consequence(
        self, m1: str | Modality, m2: str | Modality, *, core_only: bool = True
    ) -> Modality:
        """Least upper bound of consequences (weakening both to a shared entailed modality)."""
        id1 = m1.id if isinstance(m1, Modality) else m1
        id2 = m2.id if isinstance(m2, Modality) else m2
        common = self._closure[id1] & self._closure[id2]
        if core_only:
            common_filtered = [MODALITIES[x] for x in common if MODALITIES[x].kind != ModalityKind.AUXILIARY]
            if common_filtered:
                return max(common_filtered, key=lambda mod: mod.strength_rank)
        return max((MODALITIES[x] for x in common), key=lambda mod: mod.strength_rank)

    def decompose(self, m: str | Modality) -> tuple[Modality, Modality | None]:
        """Decompose a murakkaba into (base_modality, restriction_modality)."""
        mod = MODALITIES[m] if isinstance(m, str) else m
        if mod.kind != ModalityKind.MURAKKABA or mod.base_modality_id is None:
            return mod, None
        rest = MODALITIES[mod.restriction_modality_id] if mod.restriction_modality_id else None
        return MODALITIES[mod.base_modality_id], rest
