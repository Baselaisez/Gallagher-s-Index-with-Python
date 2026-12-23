"""Zabt Vecihleri (Vücûhü'z-Zabt / Hasr-ı Aklî — Rational Exhaustive Division Engine).

Models the classical Islamic logic methodology of *Wujūh al-Ḍabṭ wa-l-Ḥaṣr al-ʿAqlī*:
demonstrating via mutually exclusive, jointly exhaustive dichotomous trees (*tardīd
beyne'n-nefy ve'l-isbât*) why canonical logical classifications hold without omission
or overlap.

Covers 7 canonical classical Zabt Vecihleri trees from *Burhân-ı Gelenbevî*,
*Taḥrīr al-Qawāʿid al-Manṭiqiyya*, *Matn Tahdhīb al-Manṭiq*, and *Kitāb al-Jumal*:
1. `muwajjahat_15` — 15 Muwajjahāt / Müveccehât (8 Basāʾiṭ + 7 Murakkabāt)
2. `yakiniyyat_6`  — 6 Primary Certain Premises (al-Badīhiyyāt al-Sitta)
3. `ashkal_4`      — 4 Syllogistic Figures (al-Ashkāl al-Arbaʿa)
4. `kulliyat_5`    — 5 Predicables (al-Kulliyyāt al-Khams / Porphyry's Tree)
5. `delalet_8`     — 8 Signification Types (Dalālāt Lafẓiyya & Ghayr Lafẓiyya)
6. `shartiyyat_5`  — 5 Hypothetical Divisions (Muttaṣila & Munfaṣilāt)
7. `sinaat_5`      — 5 Logical Arts (al-Ṣināʿāt al-Khams)

Also provides:
- Interactive dichotomous classifier wizard (`classify_interactive`)
- 15-Modality 4-coordinate uniqueness matrix (`compute_muwajjahat_zabt_matrix`)
- Dynamic 16-mood (darb) elimination analyzer (`compute_dynamic_figure_zabt`)
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .modalities import ALL_CORE_MODALITY_IDS, MODALITIES
from .propositions import Form, Proposition
from .syllogism import Figure, LogicSchool, QiyasEngine, Syllogism


@dataclass(frozen=True, slots=True)
class ZabtNode:
    id: str
    label_tr: str
    label_en: str
    label_ar: str
    question_tr: str = ""
    question_en: str = ""
    question_ar: str = ""
    leaf_code: str | None = None
    leaf_desc_tr: str = ""
    leaf_desc_en: str = ""
    example_tr: str = ""
    example_en: str = ""
    children: tuple[ZabtNode, ...] = field(default_factory=tuple)

    @property
    def is_leaf(self) -> bool:
        return self.leaf_code is not None and len(self.children) == 0

    def as_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "label_tr": self.label_tr,
            "label_en": self.label_en,
            "label_ar": self.label_ar,
            "question_tr": self.question_tr,
            "question_en": self.question_en,
            "question_ar": self.question_ar,
            "is_leaf": self.is_leaf,
            "leaf_code": self.leaf_code,
            "leaf_desc_tr": self.leaf_desc_tr,
            "leaf_desc_en": self.leaf_desc_en,
            "example_tr": self.example_tr,
            "example_en": self.example_en,
            "children": [c.as_dict() for c in self.children],
        }


@dataclass(frozen=True, slots=True)
class ZabtTree:
    id: str
    title_tr: str
    title_en: str
    title_ar: str
    summary_tr: str
    summary_en: str
    source: str
    expected_leaves: int
    root: ZabtNode

    def collect_leaves(self) -> list[ZabtNode]:
        leaves: list[ZabtNode] = []

        def _walk(node: ZabtNode) -> None:
            if node.is_leaf:
                leaves.append(node)
            else:
                for child in node.children:
                    _walk(child)

        _walk(self.root)
        return leaves

    def validate_exhaustiveness(self) -> dict[str, Any]:
        seen_ids: set[str] = set()
        duplicate_ids: list[str] = []
        dangling_non_leaves: list[str] = []
        leaf_count = 0

        def _check(node: ZabtNode) -> None:
            nonlocal leaf_count
            if node.id in seen_ids:
                duplicate_ids.append(node.id)
            seen_ids.add(node.id)
            if node.children:
                for child in node.children:
                    _check(child)
            else:
                if node.leaf_code is None:
                    dangling_non_leaves.append(node.id)
                leaf_count += 1

        _check(self.root)
        is_valid = (
            not duplicate_ids
            and not dangling_non_leaves
            and leaf_count == self.expected_leaves
        )
        return {
            "tree_id": self.id,
            "expected_leaves": self.expected_leaves,
            "actual_leaves": leaf_count,
            "total_nodes": len(seen_ids),
            "duplicate_ids": duplicate_ids,
            "dangling_non_leaves": dangling_non_leaves,
            "is_exhaustive_valid": is_valid,
        }

    def as_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "title_tr": self.title_tr,
            "title_en": self.title_en,
            "title_ar": self.title_ar,
            "summary_tr": self.summary_tr,
            "summary_en": self.summary_en,
            "source": self.source,
            "expected_leaves": self.expected_leaves,
            "validation": self.validate_exhaustiveness(),
            "root": self.root.as_dict(),
        }


# ---------------------------------------------------------------------------
# 7 Canonical Zabt Vecihleri Trees
# ---------------------------------------------------------------------------

def _build_muwajjahat_15_tree() -> ZabtTree:
    basita_branch = ZabtNode(
        id="basita",
        label_tr="1. Basîte (Tek Kipli — Terkîbsiz)",
        label_en="1. Simple Modality (Basīṭa — Uncompounded)",
        label_ar="البسيطة (التي حقيقتها إيجاب فقط أو سلب فقط)",
        question_tr="Kaziyyede 'lâ-devâm' veya 'lâ-zarûret' gibi muhâlif ikinci bir hüküm kaydı var mı?",
        question_en="Does the modality carry a secondary restrictive opposite clause (lā-dawām / lā-ḍarūra)?",
        question_ar="هل القيد لا يتركب من حكمين متخالفين (بلا قيد اللادوام أو اللاضرورة)؟",
        children=(
            ZabtNode(
                id="b_darurat",
                label_tr="Zarûret Ciheti (Îcâb/Selb Zarûrî)",
                label_en="Necessity Group (Ḍarūra)",
                label_ar="ما اعتبر فيها الضرورة",
                question_tr="Zarûret hangi şartla kayıtlıdır: Zât-ı mevzû, vasıf, muayyen vakit, gayr-ı muayyen vakit?",
                question_en="Is necessity conditioned on essence (dhāt), description (waṣf), determinate time, or indeterminate time?",
                question_ar="بأي شيء قُيّدت الضرورة: بالذات أم بالوصف أم بوقت معيّن أم غير معيّن؟",
                children=(
                    ZabtNode(
                        id="daruriyya_mutlaqa",
                        label_tr="Zât devam ettiği sürece zarûrî",
                        label_en="Absolute Necessity (essence exists)",
                        label_ar="ما دام ذات الموضوع موجوداً",
                        leaf_code="daruriyya_mutlaqa",
                        leaf_desc_tr="Zarûriyye-i Mutlaka (الضرورية المطلقة): Zât-ı mevzû mevcut oldukça mahmûlün zarûreti.",
                        leaf_desc_en="Absolute Necessity (Ḍarūriyya Muṭlaqa): necessary as long as subject essence exists.",
                        example_tr="Her insan bil-zarûre canlıdır.",
                        example_en="Every human is necessarily animal.",
                    ),
                    ZabtNode(
                        id="mashruta_amma",
                        label_tr="Vasıf devam ettiği sürece zarûrî",
                        label_en="General Conditional (description holds)",
                        label_ar="ما دام الموضوع موصوفاً بالعنوان",
                        leaf_code="mashruta_amma",
                        leaf_desc_tr="Meşrûta-i Âmme (المشروطة العامة): Mevzû vasfıyla muttasıf oldukça zarûret.",
                        leaf_desc_en="General Conditional (Mashrūṭa ʿĀmma): necessary while subject satisfies description.",
                        example_tr="Her kâtip yazdığı sürece zarûreten parmak oynatır.",
                        example_en="Every writer necessarily moves fingers while writing.",
                    ),
                    ZabtNode(
                        id="waqtiyya_mutlaqa",
                        label_tr="Muayyen (belirli) bir vakitte zarûrî",
                        label_en="Absolute Determinate Time-Bound",
                        label_ar="في وقت معيّن من أوقات الذات",
                        leaf_code="waqtiyya_mutlaqa",
                        leaf_desc_tr="Vaktiyye-i Mutlaka (الوقتية المطلقة): Belirli bir vakitte zarûret (lâ-devâm kayıtsız).",
                        leaf_desc_en="Absolute Determinate-Time (Waqtiyya Muṭlaqa): necessary at a specified time.",
                        example_tr="Her ay hâylûlet vaktinde bil-zarûre tutulur.",
                        example_en="Every moon is necessarily eclipsed at lunar-node opposition.",
                    ),
                    ZabtNode(
                        id="muntashira_mutlaqa",
                        label_tr="Gayr-ı muayyen (belirsiz) bir vakitte zarûrî",
                        label_en="Absolute Indeterminate Time-Bound",
                        label_ar="في وقت غير معيّن",
                        leaf_code="muntashira_mutlaqa",
                        leaf_desc_tr="Münteşire-i Mutlaka (المنتشرة المطلقة): Belirsiz bir vakitte zarûret.",
                        leaf_desc_en="Absolute Spread-Time (Muntashira Muṭlaqa): necessary at some unspecified time.",
                        example_tr="Her insan belirsiz bir vakitte zarûreten nefes alır.",
                        example_en="Every human necessarily breathes at some indeterminate time.",
                    ),
                ),
            ),
            ZabtNode(
                id="b_gayri_darurat",
                label_tr="Zarûretsiz Basîte (Devâm, Fiil veya İmkân)",
                label_en="Non-Necessity Simple (Perpetuity / Actuality / Possibility)",
                label_ar="ما لم يُعتبر فيها الضرورة",
                question_tr="Hükmün nisbeti dâimî mi (devâm), bil-fiil mi (mutlaka), yoksa sâdece mümkin mi (imkân)?",
                question_en="Does it assert perpetuity (dawām), mere actuality (fiʿl), or bare possibility (imkān)?",
                question_ar="هل حُكم بالدوام أم بالفعل مطلقاً أم برفع ضرورة المخالف (الإمكان)؟",
                children=(
                    ZabtNode(
                        id="b_devam",
                        label_tr="Devâm (Süreklilik — Zarûretsiz)",
                        label_en="Perpetuity Group (Dawām)",
                        label_ar="ما اعتبر فيها الدوام",
                        question_tr="Devâm zât-ı mevzûa mı bağlı yoksa vasfa mı bağlı?",
                        question_en="Is perpetuity tied to subject essence or qualifying description?",
                        question_ar="هل الدوام مادام الذات أم مادام الوصف؟",
                        children=(
                            ZabtNode(
                                id="daima_mutlaqa",
                                label_tr="Zât devam ettiği sürece dâimâ",
                                label_en="Absolute Perpetuity",
                                label_ar="الدائمة المطلقة (مادام الذات)",
                                leaf_code="daima_mutlaqa",
                                leaf_desc_tr="Dâime-i Mutlaka (الدائمة المطلقة): Zât-ı mevzû oldukça dâimâ vukû (zarûret kayıtsız).",
                                leaf_desc_en="Absolute Perpetuity (Dāʾima Muṭlaqa): perpetually true while essence exists.",
                                example_tr="Her felek dâimâ hareket eder (müteahhirîn ittifâkıyla ittifâkî/meşhûr misâl).",
                                example_en="Every celestial sphere is perpetually in motion.",
                            ),
                            ZabtNode(
                                id="urfiyya_amma",
                                label_tr="Vasıf devam ettiği sürece dâimâ",
                                label_en="General Conventional Perpetuity",
                                label_ar="العرفية العامة (مادام الوصف)",
                                leaf_code="urfiyya_amma",
                                leaf_desc_tr="Örfiyye-i Âmme (العرفية العامة): Mevzû vasfıyla muttasıf oldukça dâimâ.",
                                leaf_desc_en="General Conventional (ʿUrfiyya ʿĀmma): perpetually while subject bears its description.",
                                example_tr="Her kâtip yazdığı sürece dâimâ kalem oynatır.",
                                example_en="Every writer perpetually moves fingers while writing.",
                            ),
                        ),
                    ),
                    ZabtNode(
                        id="b_fiil",
                        label_tr="Sırf Fi‘liyye (Devâm ve Zarûret Kayıtsız)",
                        label_en="Bare Actuality",
                        label_ar="ما حُكم فيها بالفعل فقط",
                        leaf_code="mutlaqa_amma",
                        leaf_desc_tr="Mutlaka-i Âmme (المطلقة العامة): Üç zamandan en az birinde bil-fiil gerçekleşme.",
                        leaf_desc_en="General Absolute (Muṭlaqa ʿĀmma): actual truth at some time.",
                        example_tr="Her insan bil-fiil nefes alandır.",
                        example_en="Every human actually breathes.",
                    ),
                    ZabtNode(
                        id="b_imkan",
                        label_tr="Tek Taraflı İmkân (Selb-i Zarûreti'l-Muhâlif)",
                        label_en="One-Sided General Possibility",
                        label_ar="ما حُكم فيها بالإمكان العام",
                        leaf_code="mumkina_amma",
                        leaf_desc_tr="Mümkin-i Âmme (الممكنة العامة): Hükmün zıddının zarûrî olmaması.",
                        leaf_desc_en="General Possibility (Mumkina ʿĀmma): opposite is not necessary.",
                        example_tr="Her ateşin sönmesi bil-imkân mümkindir (zıddı zâtî zarûrî değil).",
                        example_en="Every human possibly laughs.",
                    ),
                ),
            ),
        ),
    )

    murakkaba_branch = ZabtNode(
        id="murakkaba",
        label_tr="2. Mürekkebe (İki Hükümlü — Kayıtlı)",
        label_en="2. Compound Modality (Murakkaba — Bi-Propositional)",
        label_ar="المركّبة (المقيدة باللادوام أو اللاضرورة)",
        question_tr="İkinci hüküm 'Lâ-Devâm' (dâimî değil) mı yoksa 'Lâ-Zarûret' (zarûrî değil) mi?",
        question_en="Is the secondary restrictive clause 'Non-Perpetuity' (lā-dawām) or 'Non-Necessity' (lā-ḍarūra)?",
        question_ar="هل القيد الثاني هو اللادوام بحسب الذات أم اللاضرورة؟",
        children=(
            ZabtNode(
                id="m_la_dawam",
                label_tr="Lâ-Devâm Kayıtlılar (Vasfî + Vaktî + Vücûdiyye)",
                label_en="Restricted by Lā-Dawām (Non-Perpetuity)",
                label_ar="المقيدة باللادوام بحسب الذات",
                question_tr="Birinci cüz’ü vasıfla mı (Meşrûta/Örfiyye), vakitle mi (Vaktiyye/Münteşire), yoksa mutlak fiil ile mi kayıtlı?",
                question_en="Is the primary clause descriptive (mashrūṭa/ʿurfiyya), temporal (waqtiyya/muntashira), or bare actual?",
                question_ar="هل الجزء الأول وصفي أم وقتي أم مطلق فعلي؟",
                children=(
                    ZabtNode(
                        id="mashruta_khassa",
                        label_tr="Meşrûta-i Âmme + Lâ-Devâm",
                        label_en="Mashrūṭa ʿĀmma + Lā-Dawām",
                        label_ar="المشروطة الخاصة",
                        leaf_code="mashruta_khassa",
                        leaf_desc_tr="Meşrûta-i Hâssa (المشروطة الخاصة): Vasıf devamınca zarûrî + zâtça dâimî değil.",
                        leaf_desc_en="Special Conditional (Mashrūṭa Khāṣṣa): necessary while described, not perpetually in essence.",
                        example_tr="Her kâtip yazdığı sürece zarûreten fakat dâimâ olmayarak parmak oynatır.",
                        example_en="Every writer necessarily moves fingers while writing, not perpetually.",
                    ),
                    ZabtNode(
                        id="urfiyya_khassa",
                        label_tr="Örfiyye-i Âmme + Lâ-Devâm",
                        label_en="ʿUrfiyya ʿĀmma + Lā-Dawām",
                        label_ar="العرفية الخاصة",
                        leaf_code="urfiyya_khassa",
                        leaf_desc_tr="Örfiyye-i Hâssa (العرفية الخاصة): Vasıf devamınca dâimî + zâtça dâimî değil.",
                        leaf_desc_en="Special Conventional (ʿUrfiyya Khāṣṣa): perpetually while described, not perpetually in essence.",
                        example_tr="Her kâtip yazdığı sürece dâimâ fakat ömrü boyunca değil parmak oynatır.",
                        example_en="Every writer perpetually moves fingers while writing, not perpetually.",
                    ),
                    ZabtNode(
                        id="waqtiyya",
                        label_tr="Vaktiyye-i Mutlaka + Lâ-Devâm",
                        label_en="Determinate-Time + Lā-Dawām",
                        label_ar="الوقتية المقيدة (الوقتية الخاصة)",
                        leaf_code="waqtiyya",
                        leaf_desc_tr="Vaktiyye (الوقتية): Muâyyen vakitte zarûrî + dâimî değil.",
                        leaf_desc_en="Time-Bound Conditional (Waqtiyya): necessary at specific time, not perpetually.",
                        example_tr="Her ay tutulma anında bil-zarûre dâimâ olmaksızın tutulur.",
                        example_en="Every moon is eclipsed necessarily at specific time, not perpetually.",
                    ),
                    ZabtNode(
                        id="muntashira",
                        label_tr="Münteşire-i Mutlaka + Lâ-Devâm",
                        label_en="Indeterminate-Time + Lā-Dawām",
                        label_ar="المنتشرة المقيدة",
                        leaf_code="muntashira",
                        leaf_desc_tr="Münteşire (المنتشرة): Gayr-ı muâyyen vakitte zarûrî + dâimî değil.",
                        leaf_desc_en="Spread-Time Conditional (Muntashira): necessary at some time, not perpetually.",
                        example_tr="Her insan belirsiz vakitte bil-zarûre dâimâ olmaksızın nefes alır.",
                        example_en="Every human breathes necessarily at some time, not perpetually.",
                    ),
                    ZabtNode(
                        id="wujudiyya_la_daima",
                        label_tr="Mutlaka-i Âmme + Lâ-Devâm",
                        label_en="General Actual + Lā-Dawām",
                        label_ar="الوجودية اللادائمة",
                        leaf_code="wujudiyya_la_daima",
                        leaf_desc_tr="Vücûdiyye-i Lâ-Dâime (الوجودية اللادائمة): Bil-fiil gerçekleşir fakat dâimî değil.",
                        leaf_desc_en="Non-Perpetual Existential (Wujūdiyya Lā-Dāʾima): actual, not perpetual.",
                        example_tr="Her insan fiilen ama dâimâ değil güler.",
                        example_en="Every human actually laughs, not perpetually.",
                    ),
                ),
            ),
            ZabtNode(
                id="m_la_darura",
                label_tr="Lâ-Zarûret Kayıtlılar (Vücûdiyye & Mümkin-i Hâssa)",
                label_en="Restricted by Lā-Ḍarūra (Non-Necessity)",
                label_ar="المقيدة باللاضرورة بحسب الذات",
                question_tr="Hükmün fi‘liyyeti (en az bir vakitte bil-fiil gerçekleşme) zikredilmiş mi?",
                question_en="Does it assert at least one actual realization (fiʿliyya), or remain purely two-sided possible?",
                question_ar="هل حُكم بالفعل مع اللاضرورة أم بسلب الضرورة عن الطرفين (الإمكان الخاص)؟",
                children=(
                    ZabtNode(
                        id="wujudiyya_la_daruriyya",
                        label_tr="Mutlaka-i Âmme + Lâ-Zarûret",
                        label_en="Actual + Non-Necessity of Self",
                        label_ar="الوجودية اللاضرورية",
                        leaf_code="wujudiyya_la_daruriyya",
                        leaf_desc_tr="Vücûdiyye-i Lâ-Zarûriyye (الوجودية اللاضرورية): Bil-fiil sabit ama zâtî zarûrî değil.",
                        leaf_desc_en="Non-Necessary Existential (Wujūdiyya Lā-Ḍarūriyya): actual, not necessary.",
                        example_tr="Her canlı fiilen ama zorunlu değil hareket eder.",
                        example_en="Every animal moves actually, not necessarily.",
                    ),
                    ZabtNode(
                        id="mumkina_khassa",
                        label_tr="İki Taraflı Lâ-Zarûret (Mümkin-i Hâssa)",
                        label_en="Two-Sided Contingency (Non-Necessary Both Ways)",
                        label_ar="الممكنة الخاصة",
                        leaf_code="mumkina_khassa",
                        leaf_desc_tr="Mümkin-i Hâssa (الممكنة الخاصة): Hem îcâb hem selb cihetinden zarûretin selbi.",
                        leaf_desc_en="Special Contingency (Mumkina Khāṣṣa): neither affirming nor denying is necessary.",
                        example_tr="Her insan bil-imkân-ı hâss kâtiptir.",
                        example_en="Every human is contingently a writer.",
                    ),
                ),
            ),
        ),
    )

    root = ZabtNode(
        id="root_muw",
        label_tr="Mûteber 15 Müvecceh Kaziyye (Hasr-ı Aklî)",
        label_en="The 15 Validated Modal Propositions (Ḥaṣr al-ʿAqlī)",
        label_ar="وجه ضبط الموجهات المعتبرة الخمس عشرة",
        question_tr="Kaziyyenin ciheti tek hükümlü (Basîte) mi yoksa muhâlif ikinci kayıtlı (Mürekkebe) mi?",
        question_en="Is the proposition uncompounded (Simple / Basīṭa) or bi-propositional (Compound / Murakkaba)?",
        question_ar="هل القضية الموجهة بسيطة أم مركّبة؟",
        children=(basita_branch, murakkaba_branch),
    )
    return ZabtTree(
        id="muwajjahat_15",
        title_tr="15 Müveccehât'ın Zabt Vechi (8 Basîte + 7 Mürekkebe)",
        title_en="Zabt Vecihleri of the 15 Modalities (8 Simple + 7 Compound)",
        title_ar="وجه ضبط الموجهات الخمس عشرة (٨ بسائط + ٧ مركّبات)",
        summary_tr="er-Risâletü'ş-Şemsiyye, Tahrîr ve Burhân-ı Gelenbevî'de 15 temel müvecceh kaziyyenin tek bir çakışma veya eksiklik olmaksızın aklî taksîmi.",
        summary_en="Exhaustive rational division of the 15 canonical core modalities across necessity, perpetuity, actuality, possibility, and lā-dawām/lā-ḍarūra restrictions.",
        source="er-Risâletü'ş-Şemsiyye; Tahrîrü'l-Kavâid; Burhân-ı Gelenbevî",
        expected_leaves=15,
        root=root,
    )


def _build_yakiniyyat_6_tree() -> ZabtTree:
    root = ZabtNode(
        id="root_yaq",
        label_tr="Yakînî Bedîhî Öncüller (Bedîhiyyât-ı Sitte — 6 Kısım)",
        label_en="6 Primary Apodeictic Foundations (al-Badīhiyyāt al-Sitta)",
        label_ar="وجه ضبط البديهيات الستّ (اليقينيات الأولية)",
        question_tr="Zihin tarafeyni (mevzû ve mahmûlü) tasavvur edince hüküm için dış bir vasıtaya ihtiyaç duyar mı?",
        question_en="Upon conceiving subject and predicate, does the intellect assent without any external mediator?",
        question_ar="هل يكفي مجرد تصوّر الطرفين (مع النسبة) في جزم العقل أم يفتقر إلى واسطة؟",
        children=(
            ZabtNode(
                id="evveliyat",
                label_tr="Vasıtasız (Tarafeyn tasavvuru kâfî)",
                label_en="No External Mediator (Pure Self-Evident)",
                label_ar="بلا واسطة أصلاً (تصوّر الطرفين كافٍ)",
                leaf_code="EVVELIYAT",
                leaf_desc_tr="Evveliyât (الأوليات): Sırf akıl tarafeyni tasavvur etmekle yakînen hükmeder.",
                leaf_desc_en="Primary Axioms (Awwaliyyāt): grasped purely by intellect upon conceiving terms.",
                example_tr="Bütün, parçasından büyüktür.",
                example_en="The whole is greater than its part.",
            ),
            ZabtNode(
                id="vasitali",
                label_tr="Vasıtalı (Hüküm için his, haber veya kıyâs gerekir)",
                label_en="Requires a Mediator (Sense / Testimony / Reason)",
                label_ar="مفتقر إلى واسطة",
                question_tr="Bu vasıta sıradan kıyâsın tertîbi (kıyâsühâ ma‘ahâ) mıdır, yoksa his/tecrübe/haber midir?",
                question_en="Is the mediator an implicit syllogism naturally accompanying conception, or empirical/testimonial?",
                question_ar="هل الواسطة قياسٌ حاضرٌ في الفطرة أم حسّ وخبر وتكرار؟",
                children=(
                    ZabtNode(
                        id="fitriyyat",
                        label_tr="Zihinde Hâzır Fıtrî Kıyâs Vasıtası",
                        label_en="Innate Accompanying Syllogism",
                        label_ar="قياساتها معها (الفطريات)",
                        leaf_code="FITRIYYAT",
                        leaf_desc_tr="Fıtriyyât (الفطريات): Tarafeyn tasavvur edilince hadd-i evsat fıtraten hazır olur.",
                        leaf_desc_en="Natural Syllogistic Axioms (Fiṭriyyāt): middle term presents itself naturally.",
                        example_tr="Dört çift sayıdır (çünkü iki eşit parçaya bölünür).",
                        example_en="Four is even (because it divides into two equal parts).",
                    ),
                    ZabtNode(
                        id="his_tecrube_haber",
                        label_tr="His, Tekrar veya Mütevâtir Haber Vasıtası",
                        label_en="Sense / Repeated Experience / Mass Testimony",
                        label_ar="الحسّ أو التكرار أو الخبر",
                        question_tr="Vasıta doğrudan his/müşâhede mi, yoksa çok sayıda tekrar / haber mi?",
                        question_en="Is assent produced directly by sensory/inner observation, or via repeated cases / mass reports?",
                        question_ar="هل الجزم بمجرد الحس أم بالتكرار والاخبار؟",
                        children=(
                            ZabtNode(
                                id="musahedat",
                                label_tr="Doğrudan Zâhirî veya Bâtınî His",
                                label_en="Direct External or Inner Sense",
                                label_ar="الحسّ الظاهر أو الباطن بلا تكرار",
                                leaf_code="MUSAHEADAT",
                                leaf_desc_tr="Müşâhedât (المشاهدات / Hissiyyât ve Vicdâniyyât): Güneşin parlaklığı veya açlık hissi.",
                                leaf_desc_en="Observations (Mushāhadāt): direct external sensation or inner self-awareness.",
                                example_tr="Güneş aydınlatıcıdır; ben şu an düşünüyorum.",
                                example_en="The sun shines; I feel hungry or conscious.",
                            ),
                            ZabtNode(
                                id="tekrar_ve_haber",
                                label_tr="Tekrar veya Haber Vasıtası",
                                label_en="Multiplicity of Reports or Repeated Trials",
                                label_ar="التكرار أو تواتر الأخبار",
                                question_tr="Hüküm kalabalık ve yalanda birleşmesi imkânsız haberle mi, yoksa tabiat tekrarıyla mı oluşur?",
                                question_en="Is it via mass-corroborated reports (samʿ) or repeated natural occurrences?",
                                question_ar="هل ذلك بتواتر المخبرين أم بتكرار التجربة والحدس؟",
                                children=(
                                    ZabtNode(
                                        id="mutevatirat",
                                        label_tr="Aklen yalan ihtimâli olmayan tevatür",
                                        label_en="Mass-Corroborated Testimony",
                                        label_ar="تواتر الأخبار",
                                        leaf_code="MUTEVATIRAT",
                                        leaf_desc_tr="Mütevâtirât (المتواترات): Çoklukla kesînleşen tarihî/coğrafî yakîn.",
                                        leaf_desc_en="Mass Testimony (Mutawātirāt): historical/geographical certainty via independent reporters.",
                                        example_tr="Mekke ve Bağdat şehirleri mevcuttur.",
                                        example_en="Mecca and Baghdad exist.",
                                    ),
                                    ZabtNode(
                                        id="tekrar_aleti",
                                        label_tr="Tekrar eden tabiat gözlemi (İhtiyârî mi / İhtiyârsız mı)",
                                        label_en="Repeated Natural Observation",
                                        label_ar="تكرار المشاهدة",
                                        question_tr="Tekrar bizim ihtiyârımız ve deneyimizle mi (mücerrebât), yoksa ihtiyârsız nizam müşahedesiyle mi (hadsiyyât)?",
                                        question_en="Does it rest on controlled deliberate trial (tajriba) or non-deliberate theoretical flash (ḥads)?",
                                        question_ar="هل التكرار مقصود بالاختيار والتجربة أم حدس بلا قصد؟",
                                        children=(
                                            ZabtNode(
                                                id="mucerrebat",
                                                label_tr="İhtiyârî Deney & Tekrar",
                                                label_en="Deliberate Empirical Trial",
                                                label_ar="التجربة المقصودة",
                                                leaf_code="MUCERREBAT",
                                                leaf_desc_tr="Mücerrebât (المجربات): Tekrarlanan deney + gizli kıyâs-ı hafî ile yakîn.",
                                                leaf_desc_en="Empirical Inductions (Mujarrabāt): controlled repeated trials yielding certainty.",
                                                example_tr="Sekmûnyâ otu müshildir; ateş yakıcıdır.",
                                                example_en="Scammony purges bile; water boils at sea level under heat.",
                                            ),
                                            ZabtNode(
                                                id="hadsiyyat",
                                                label_tr="Hads (Sebeb-Netîce İntikâli)",
                                                label_en="Scientific Intuition (Hads)",
                                                label_ar="الحدس العقلي المتكرر",
                                                leaf_code="HADSIYYAT",
                                                leaf_desc_tr="Hadsiyyât (الحدسيات): İhtiyârî deney olmadan düzeni kavramaktan doğan yakîn.",
                                                leaf_desc_en="Scientific Intuitions (Ḥadsiyyāt): immediate grasp of systematic natural order.",
                                                example_tr="Ay ışığını güneşten alır.",
                                                example_en="The moon derives its light from the sun.",
                                            ),
                                        ),
                                    ),
                                ),
                            ),
                        ),
                    ),
                ),
            ),
        ),
    )
    return ZabtTree(
        id="yakiniyyat_6",
        title_tr="6 Bedîhî Yakînî Öncülün Zabt Vechi (Hasr-ı Aklî)",
        title_en="Zabt Vecihleri of the 6 Certain Premises (al-Badīhiyyāt)",
        title_ar="وجه ضبط البديهيات الستّ في البرهان",
        summary_tr="Tahrîr, Tehzîb ve Burhân-ı Gelenbevî'de bedîhî yakînî öncüllerin neden tam olarak 6 sınıfa ayrıldığının vasıtasızlık ve vasıta çeşitleri üzerinden aklî ispatı.",
        summary_en="Classic ḥaṣr al-ʿaqlī proving why immediate apodeictic premises fall exhaustively into 6 classes.",
        source="Tahrîrü'l-Kavâid; Tehzîbü'l-Mantık; Burhân-ı Gelenbevî",
        expected_leaves=6,
        root=root,
    )


def _build_ashkal_4_tree() -> ZabtTree:
    root = ZabtNode(
        id="root_ash",
        label_tr="İktirânî Hamlî Kıyâsın 4 Şekli (Eşkâl-i Erba‘a)",
        label_en="The 4 Syllogistic Figures via Middle Term Matrix",
        label_ar="وجه ضبط الأشكال الأربعة بالحدّ الأوسط",
        question_tr="Hadd-i Evsat (M) Suğrâ öncülde Mahmûl mü yoksa Mevzû mu?",
        question_en="In the Minor Premise, is the Middle Term (M) the Predicate or the Subject?",
        question_ar="هل الحدّ الأوسط محمول في الصغرى أم موضوع فيها؟",
        children=(
            ZabtNode(
                id="m_minor_pred",
                label_tr="Suğrâda Mahmûl (S → M)",
                label_en="M is Predicate in Minor (S → M)",
                label_ar="الأوسط محمول في الصغرى",
                question_tr="Hadd-i Evsat (M) Kübrâ öncülde Mevzû mu yoksa Mahmûl mü?",
                question_en="In the Major Premise, is M Subject (M → P) or Predicate (P → M)?",
                question_ar="هل الأوسط موضوع في الكبرى أم محمول فيها؟",
                children=(
                    ZabtNode(
                        id="shakl_1",
                        label_tr="Kübrâda Mevzû (M → P)",
                        label_en="M is Subject in Major (M → P)",
                        label_ar="موضوع في الكبرى (الشكل الأول)",
                        leaf_code="FIGURE_1",
                        leaf_desc_tr="Şekl-i Evvel (الشكل الأول): En bedîhî ve tabîî nazım (İcâb-ı Suğrâ + Külliyyet-i Kübrâ).",
                        leaf_desc_en="Figure 1 (al-Shakl al-Awwal): self-evident natural order (4 classical moods).",
                        example_tr="Her S M'dir; her M P'dir -> Her S P'dir.",
                        example_en="Every S is M; every M is P -> Every S is P.",
                    ),
                    ZabtNode(
                        id="shakl_2",
                        label_tr="Kübrâda da Mahmûl (P → M)",
                        label_en="M is Predicate in Major (P → M)",
                        label_ar="محمول في الكبرى (الشكل الثاني)",
                        leaf_code="FIGURE_2",
                        leaf_desc_tr="Şekl-i Sânî (الشكل الثاني): İki öncülde mahmûl (Keyfiyette ihtilâf + Külliyyet-i Kübrâ; dâimâ sâlibe netîce verir).",
                        leaf_desc_en="Figure 2 (al-Shakl al-Thānī): M predicate in both (differs in quality, always negative conclusion).",
                        example_tr="Her S M'dir; hiçbir P M değildir -> Hiçbir S P değildir.",
                        example_en="Every S is M; no P is M -> No S is P.",
                    ),
                ),
            ),
            ZabtNode(
                id="m_minor_subj",
                label_tr="Suğrâda Mevzû (M → S)",
                label_en="M is Subject in Minor (M → S)",
                label_ar="الأوسط موضوع في الصغرى",
                question_tr="Hadd-i Evsat (M) Kübrâ öncülde Mahmûl mü yoksa Mevzû mu?",
                question_en="In the Major Premise, is M Predicate (P → M) or Subject (M → P)?",
                question_ar="هل الأوسط محمول في الكبرى أم موضوع فيها؟",
                children=(
                    ZabtNode(
                        id="shakl_3",
                        label_tr="Kübrâda da Mevzû (M → P)",
                        label_en="M is Subject in Major (M → P)",
                        label_ar="موضوع في الكبرى (الشكل الثالث)",
                        leaf_code="FIGURE_3",
                        leaf_desc_tr="Şekl-i Sâlis (الشكل الثالث): İki öncülde mevzû (İcâb-ı Suğrâ + Birinin külliyyeti; dâimâ cüz’î netîce).",
                        leaf_desc_en="Figure 3 (al-Shakl al-Thālith): M subject in both (6 productive moods, always particular conclusion).",
                        example_tr="Her M S'dir; her M P'dir -> Bazı S P'dir.",
                        example_en="Every M is S; every M is P -> Some S is P.",
                    ),
                    ZabtNode(
                        id="shakl_4",
                        label_tr="Kübrâda Mahmûl (P → M)",
                        label_en="M is Predicate in Major (P → M)",
                        label_ar="محمول في الكبرى (الشكل الرابع)",
                        leaf_code="FIGURE_4",
                        leaf_desc_tr="Şekl-i Râbi‘ (الشكل الرابع): Tabîî nazma en uzak şekil (Kudemâda 5, Müteahhirînde İbn Sînâ/Şemsiyye'de 8 darb).",
                        leaf_desc_en="Figure 4 (al-Shakl al-Rābiʿ): 5 moods in Qudamāʾ, 8 in Mutaʾakhkhirīn.",
                        example_tr="Her M S'dir; her P M'dir -> Bazı S P'dir.",
                        example_en="Every M is S; every P is M -> Some S is P.",
                    ),
                ),
            ),
        ),
    )
    return ZabtTree(
        id="ashkal_4",
        title_tr="4 Kıyâs Şeklinin Zabt Vechi (2 × 2 Konum Matrisi)",
        title_en="Zabt Vecihleri of the 4 Syllogistic Figures (2 × 2 Matrix)",
        title_ar="وجه ضبط الأشكال الأربعة (قسمة ثنائية تامّة)",
        summary_tr="Hadd-i evsatın iki öncüldeki mevzû/mahmûl ihtimâllerinin 2 × 2 = 4 ile aklen sınırlandırılması.",
        summary_en="Combinatorial proof that middle term placement admits strictly 2 × 2 = 4 syllogistic figures.",
        source="Kitâbü'l-Cümel (s. 2); er-Risâletü'ş-Şemsiyye",
        expected_leaves=4,
        root=root,
    )


def _build_kulliyat_5_tree() -> ZabtTree:
    root = ZabtNode(
        id="root_kul",
        label_tr="Külliyât-ı Hams (Beş Küllî Kavram — Îsâgûcî)",
        label_en="The Five Predicables (al-Kulliyyāt al-Khams)",
        label_ar="وجه ضبط الكليات الخمس (الذاتي والعرضي)",
        question_tr="Küllî kavram fertlerinin mâhiyetine dâhil / onun aynı mıdır (Zâtî), yoksa mâhiyetin dışında mı kalır (Arazî)?",
        question_en="Is the universal essential to its particulars' quiddity (Dhātī), or external to it (ʿAraḍī)?",
        question_ar="هل الكلي داخل في حقيقة أفراده أو تمامها (ذاتي) أم خارج عنها (عرضي)؟",
        children=(
            ZabtNode(
                id="kul_zati",
                label_tr="Zâtî (Mâhiyete Dâhil veya Mâhiyetin Aynı)",
                label_en="Essential (Dhātī)",
                label_ar="الذاتي",
                question_tr="Bu küllî mâhiyetin tamamı mıdır yoksa cüz’ü müdür?",
                question_en="Is it the complete quiddity itself, or an internal part (component) of it?",
                question_ar="هل هو تمام الماهية أم جزء الماهية؟",
                children=(
                    ZabtNode(
                        id="kul_nev",
                        label_tr="Tamâm-ı Mâhiyet (Mâ hüve?) -> Nev‘",
                        label_en="Complete Quiddity -> Species (Nawʿ)",
                        label_ar="تمام الماهية (النوع)",
                        leaf_code="NEV",
                        leaf_desc_tr="Nev‘ (النوع): Hakîkatleri aynı olan fertlere tam mâhiyet olarak söylenir (ör. İnsan).",
                        leaf_desc_en="Species (Nawʿ): predicated of individuals identical in essence in answer to 'What is it?'.",
                        example_tr="Zeyd, Amr ve Bekr için 'İnsan'.",
                        example_en="'Human' predicated of Zayd and Amr.",
                    ),
                    ZabtNode(
                        id="kul_cuz",
                        label_tr="Cüz’-i Mâhiyet (Müşterek mi Mümeyyiz mi?)",
                        label_en="Internal Part of Quiddity",
                        label_ar="جزء الماهية",
                        question_tr="Başka hakîkatlerle ortak mıdır (Aynı mı sorulur), yoksa hakîkati diğerlerinden ayıran mıdır?",
                        question_en="Is it shared across distinct species (Genus), or what essentially distinguishes the species (Differentia)?",
                        question_ar="هل هو الجزء المشترك الأعمّ أم الجزء المميّز المساوي؟",
                        children=(
                            ZabtNode(
                                id="kul_cins",
                                label_tr="Müşterek Zâtî Cüz -> Cins",
                                label_en="Shared Essential Part -> Genus (Jins)",
                                label_ar="الجزء المشترك (الجنس)",
                                leaf_code="CINS",
                                leaf_desc_tr="Cins (الجنس): Hakîkatleri farklı olanlar hakkında 'Nedir?' cevabında söylenilir (ör. Canlı).",
                                leaf_desc_en="Genus (Jins): shared essential element across multiple species.",
                                example_tr="İnsan ve at hakkında 'Hayevân (Canlı)'.",
                                example_en="'Animal' for human and horse.",
                            ),
                            ZabtNode(
                                id="kul_fasl",
                                label_tr="Mümeyyiz Zâtî Cüz -> Fasıl",
                                label_en="Distinguishing Essential Part -> Differentia (Faṣl)",
                                label_ar="الجزء المميّز (الفصل)",
                                leaf_code="FASIL",
                                leaf_desc_tr="Fasıl (الفصل): Mâhiyeti cins ortaklığındaki diğer nevilerden zâtî olarak ayırır (ör. Nâtık).",
                                leaf_desc_en="Differentia (Faṣl): essential differentiator in answer to 'Which thing is it in essence?'.",
                                example_tr="İnsan için 'Nâtık (Düşünen/Konuşan)'.",
                                example_en="'Rational' for human.",
                            ),
                        ),
                    ),
                ),
            ),
            ZabtNode(
                id="kul_arazi",
                label_tr="Arazî (Mâhiyetin Dışında Lâzım veya Müfârık)",
                label_en="Accidental (ʿAraḍī)",
                label_ar="العرضي (الخارج عن الماهية)",
                question_tr="Bu arazî vasıf tek bir hakîkate mi mahsûstur yoksa birden fazla hakîkatte mi bulunur?",
                question_en="Is the accidental attribute exclusive to one species (Proprium) or shared by multiple species (General Accident)?",
                question_ar="هل يختصّ بحقيقة واحدة (خاصة) أم يعمّ حقائق شتى (عرض عام)؟",
                children=(
                    ZabtNode(
                        id="kul_hassa",
                        label_tr="Bir Hakîkate Mahsûs -> Hâssa",
                        label_en="Exclusive to One Species -> Proprium (Khāṣṣa)",
                        label_ar="الخاصة (مختصّ بحقيقة واحدة)",
                        leaf_code="HASSA",
                        leaf_desc_tr="Hâssa (الخاصة): Yalnızca bir hakîkate mahsûs zât dışı sıfat (ör. Bil-kuvve gülen).",
                        leaf_desc_en="Proprium (Khāṣṣa): non-essential property belonging strictly to one species.",
                        example_tr="İnsan için 'Gülücü (Dâhik)' veya 'Kâtib'.",
                        example_en="'Capable of laughter' for human.",
                    ),
                    ZabtNode(
                        id="kul_araz_amm",
                        label_tr="Birden Fazla Hakîkate Şâmil -> Araz-ı Âmm",
                        label_en="Shared Across Species -> General Accident (ʿAraḍ ʿĀmm)",
                        label_ar="العرض العام",
                        leaf_code="ARAZ_AMM",
                        leaf_desc_tr="Araz-ı Âmm (العرض العام): Birden çok hakîkate ârız olan haricî sıfat (ör. Yürüyen, beyaz).",
                        leaf_desc_en="General Accident (ʿAraḍ ʿĀmm): external attribute applying to several species.",
                        example_tr="İnsan, at ve kuş hakkında 'Mâşî (Yürüyen / Nefes alan)'.",
                        example_en="'Walking' or 'breathing' across animals.",
                    ),
                ),
            ),
        ),
    )
    return ZabtTree(
        id="kulliyat_5",
        title_tr="Külliyât-ı Hams'ın (5 Küllî) Zabt Vechi",
        title_en="Zabt Vecihleri of the Five Predicables (Porphyry's Tree)",
        title_ar="وجه ضبط الكليات الخمس (الذاتي والعرضي)",
        summary_tr="Îsâgûcî ve Şemsiyye'de zâtî/arazî ve ortak/mümeyyiz ayrımıyla beş küllî kavramın eksiksiz tesbiti.",
        summary_en="Classical division proving why universal concepts relative to quiddities fall exhaustively into 5 predicables.",
        source="Îsâgûcî; er-Risâletü'ş-Şemsiyye; Tehzîbü'l-Mantık",
        expected_leaves=5,
        root=root,
    )


def _build_delalet_8_tree() -> ZabtTree:
    lafzi = ZabtNode(
        id="del_lafzi",
        label_tr="1. Delâlet-i Lafziyye (Ses / Söz İle)",
        label_en="1. Verbal Signification (Lafẓiyya)",
        label_ar="الدلالة اللفظية",
        question_tr="Lafzın mânâya delâleti koyma (vaz‘), tabiat, yoksa sırf akıl sebebiyle midir?",
        question_en="Does the word signify via linguistic convention (waḍʿ), natural reaction (ṭabʿ), or pure reason (ʿaql)?",
        question_ar="هل الدلالة بالوضع أم بالطبع أم بالعقل؟",
        children=(
            ZabtNode(
                id="del_lafz_vaz",
                label_tr="Lafziyye-i Vaz‘iyye (Mantığın Asıl Konusu — 3 Kısım)",
                label_en="Conventional Verbal (Core Logic — 3 Kinds)",
                label_ar="اللفظية الوضعية (معتبرة عند المناطقة)",
                question_tr="Lafzın delâleti vaz‘ olunduğu mânânın tamamına mı, dâhilî cüz’üne mi, yoksa hâricî lâzımına mı?",
                question_en="Does it signify the whole posited meaning, an internal part, or an external necessary concomitant?",
                question_ar="هل هي دلالة على تمام الموضوع له أم جزئه أم لازمه الذهني؟",
                children=(
                    ZabtNode(
                        id="del_mutabaka",
                        label_tr="Tamâm-ı Mânâya -> Mutâbaka",
                        label_en="Congruence (Muṭābaqa)",
                        label_ar="دلالة المطابقة",
                        leaf_code="MUTABAKA",
                        leaf_desc_tr="Delâlet-i Mutâbaka: 'İnsan' lafzının 'hayvân-ı nâtık' bütününe delâleti.",
                        leaf_desc_en="Congruent signification of the complete meaning.",
                        example_tr="Ev -> Duvar ve tavan bütünü.",
                        example_en="'Triangle' -> 3-sided closed polygon.",
                    ),
                    ZabtNode(
                        id="del_tadammun",
                        label_tr="Dâhilî Cüz’e -> Tazammun",
                        label_en="Containment (Taḍammun)",
                        label_ar="دلالة التضمّن",
                        leaf_code="TADAMUN",
                        leaf_desc_tr="Delâlet-i Tazammun: 'İnsan' lafzının yalnız 'nâtık'a veya yalnız 'hayvân'a delâleti.",
                        leaf_desc_en="Containmental signification of a constituent part.",
                        example_tr="Ev -> Yalnızca tavan.",
                        example_en="'Human' -> 'Rational' (as internal part).",
                    ),
                    ZabtNode(
                        id="del_iltizam",
                        label_tr="Hâricî Lâzıma -> İltizâm",
                        label_en="Entailment (Iltizām)",
                        label_ar="دلالة الالتزام",
                        leaf_code="ILTIZAM",
                        leaf_desc_tr="Delâlet-i İltizâm: 'Dört'ün 'çift'e veya 'tavan'ın 'duvar'a lüzûm-ı beyyin ile delâleti.",
                        leaf_desc_en="Concomitant mental entailment outside internal parts.",
                        example_tr="Aslan -> Cesâret; Güneş -> Gündüz.",
                        example_en="'Four' -> 'Even'.",
                    ),
                ),
            ),
            ZabtNode(
                id="del_lafz_tab",
                label_tr="Lafziyye-i Tabî‘iyye",
                label_en="Natural Verbal (Ṭabīʿiyya)",
                label_ar="اللفظية الطبيعية",
                leaf_code="LAFZ_TABIIYYA",
                leaf_desc_tr="Öksürüğün boğaz rahatsızlığına veya 'Ah!' sesinin acıya delâleti.",
                leaf_desc_en="Natural vocal sign, e.g., groaning signifying pain.",
                example_tr="'Uh!' / 'Ah!' -> Acı.",
                example_en="'Ouch!' -> Pain.",
            ),
            ZabtNode(
                id="del_lafz_akl",
                label_tr="Lafziyye-i Akliyye",
                label_en="Rational Verbal (ʿAqliyya)",
                label_ar="اللفظية العقلية",
                leaf_code="LAFZ_AKLIYYA",
                leaf_desc_tr="Duvar arkasından gelen konuşma sesinin orada canlı bir konuşanın varlığına delâleti.",
                leaf_desc_en="Hearing speech behind a wall signifying the existence of a speaker.",
                example_tr="Duvar ardındaki ses -> Konuşanın varlığı.",
                example_en="Speech behind wall -> Presence of speaker.",
            ),
        ),
    )

    gayr_lafzi = ZabtNode(
        id="del_gayr_lafzi",
        label_tr="2. Delâlet-i Gayr-ı Lafziyye (İşâret / Yazı / Eser)",
        label_en="2. Non-Verbal Signification (Ghayr Lafẓiyya)",
        label_ar="الدلالة غير اللفظية",
        question_tr="Bu lafız dışı alâmet vaz‘la (uzlaşım), tabiatla mı yoksa akılla mı delâlet eder?",
        question_en="Does this non-verbal sign work via convention, nature, or rational causal inference?",
        question_ar="هل الدال غير اللفظي بالوضع أم بالطبع أم بالعقل؟",
        children=(
            ZabtNode(
                id="del_gl_vaz",
                label_tr="Gayr-ı Lafziyye-i Vaz‘iyye",
                label_en="Conventional Non-Verbal",
                label_ar="غير اللفظية الوضعية",
                leaf_code="GAYR_LAFZ_VAZIYYA",
                leaf_desc_tr="Yazı, trafik işâretleri, parmak işâreti veya sınır taşları.",
                leaf_desc_en="Writing, road signs, mathematical symbols.",
                example_tr="Kırmızı trafik ışığı -> Dur.",
                example_en="Red traffic light -> Stop.",
            ),
            ZabtNode(
                id="del_gl_tab",
                label_tr="Gayr-ı Lafziyye-i Tabî‘iyye",
                label_en="Natural Non-Verbal",
                label_ar="غير اللفظية الطبيعية",
                leaf_code="GAYR_LAFZ_TABIIYYA",
                leaf_desc_tr="Yüz kızarmasının utanca, sararmanın korkuya delâleti.",
                leaf_desc_en="Blushing signifying shame or paleness signifying fear.",
                example_tr="Yüz kızarması -> Mahcûbiyet.",
                example_en="Blushing -> Shyness.",
            ),
            ZabtNode(
                id="del_gl_akl",
                label_tr="Gayr-ı Lafziyye-i Akliyye",
                label_en="Rational Non-Verbal",
                label_ar="غير اللفظية العقلية",
                leaf_code="GAYR_LAFZ_AKLIYYA",
                leaf_desc_tr="Dumanın ateşe, eserin müessire aklen delâleti.",
                leaf_desc_en="Smoke signifying fire; artifact signifying maker.",
                example_tr="Duman -> Ateş; Âlem -> Sâni‘.",
                example_en="Smoke -> Fire.",
            ),
        ),
    )

    root = ZabtNode(
        id="root_del",
        label_tr="Bütün Delâlet Kısımlarının Zabtı (6 Ana + 3 Vaz‘î = 8 Yaprak)",
        label_en="Exhaustive Tree of Significations (al-Dalālāt — 8 Leaves)",
        label_ar="وجه ضبط الدلالات (لفظية وغير لفظية — ٨ أقسام)",
        question_tr="Delâlet eden (dâll) şey bir lafız/söz müdür yoksa lafız dışı (yazı, işâret, eser) bir şey midir?",
        question_en="Is the signifier a spoken/verbal utterance (lafẓ) or non-verbal (gesture/trace/writing)?",
        question_ar="هل الدال لفظ أم غير لفظ؟",
        children=(lafzi, gayr_lafzi),
    )
    return ZabtTree(
        id="delalet_8",
        title_tr="Delâlet Nevilerinin Zabt Vechi (8 Kısım)",
        title_en="Zabt Vecihleri of Signification (al-Dalālāt — 8 Leaves)",
        title_ar="وجه ضبط الدلالات اللفظية وغير اللفظية",
        summary_tr="Delâletin (lafzî / gayr-ı lafzî) × (vaz‘î / tabî‘î / aklî) çaprazlamasıyla 6 nev‘e ve mantıkça mûteber lafzî-vaz‘înin Mutâbaka/Tazammun/İltizâm olmak üzere toplam 8 uca taksîmi.",
        summary_en="Cartesian division of signification and the three core logical modes (Muṭābaqa, Taḍammun, Iltizām).",
        source="Kitâbü'l-Cümel (s. 1); er-Risâletü'ş-Şemsiyye; Tehzîb (s. 5)",
        expected_leaves=8,
        root=root,
    )


def _build_shartiyyat_5_tree() -> ZabtTree:
    root = ZabtNode(
        id="root_sh",
        label_tr="Şartıyyât Kısımlarının Zabt Vechi (5 Kısım)",
        label_en="Hypothetical Propositions (al-Sharṭiyyāt — 5 Types)",
        label_ar="وجه ضبط القضايا الشرطية (متصلة ومنفصلة)",
        question_tr="İki taraf arasında birinin varlığına göre diğerinin gerekliliği (ittisâl) mi, yoksa aralarında ayrılık/çatışma (infisâl) mı hükmediliyor?",
        question_en="Does it assert conditional connection/implication (ittaṣila) or mutual opposition/separation (infiṣāla)?",
        question_ar="هل حُكم بالاتصال والتلازم (متصلة) أم بالتنافي والانفصال (منفصلة)؟",
        children=(
            ZabtNode(
                id="sh_muttasila",
                label_tr="1. Şartiyye-i Muttasıla",
                label_en="1. Conjunctive Conditional (Muttaṣila)",
                label_ar="الشرطية المتّصلة",
                question_tr="Mukaddem ile tâlî arasındaki beraberlik zâtî bir sebep/alâkaya mı (lüzûm) yoksa sırf tesâdüfe mi dayanır?",
                question_en="Is the link grounded in an objective causal/rational entailment (luzūm) or coincidence (ittifāq)?",
                question_ar="هل التلازم لعلاقة بينهما (لزومية) أم بمجرد الاتفاق في الصدق (اتفاقية)؟",
                children=(
                    ZabtNode(
                        id="sh_luzumiyya",
                        label_tr="Alâka/İllet İle -> Lüzûmiyye",
                        label_en="Entailment Conditional -> Luzūmiyya",
                        label_ar="المتصلة اللزومية",
                        leaf_code="LUZUMIYYA",
                        leaf_desc_tr="Muttasıla-i Lüzûmiyye (لزومية): Güneş doğarsa gündüz vardır.",
                        leaf_desc_en="Causal/entailment conditional: 'If the sun has risen, it is day.'",
                        example_tr="Eğer güneş doğmuşsa gündüz vardır.",
                        example_en="If it rains, the ground gets wet.",
                    ),
                    ZabtNode(
                        id="sh_ittifaqiyya",
                        label_tr="Sırf Beraberlik -> İttifâkiyye",
                        label_en="Coincidental Conditional -> Ittifāqiyya",
                        label_ar="المتصلة الاتفاقية",
                        leaf_code="ITTIFAQIYYA",
                        leaf_desc_tr="Muttasıla-i İttifâkiyye (اتفاقية): İki doğru kaziyyenin tesâdüfen bir arada bulunması.",
                        leaf_desc_en="Material/coincidental conditional linking true facts without causal tie.",
                        example_tr="Eğer insan düşünen ise eşek anıran (iki tarafı rastlantısal doğru).",
                        example_en="If 2+2=4 then gold is yellow.",
                    ),
                ),
            ),
            ZabtNode(
                id="sh_munfasila",
                label_tr="2. Şartiyye-i Munfasıla (3 Kısım)",
                label_en="2. Disjunctive Hypothetical (Munfaṣila)",
                label_ar="الشرطية المنفصلة",
                question_tr="Tarafeyn hem doğrulukta hem yanlışlıkta mı (Hakîkiyye), yalnız birlikte bulunmada mı, yoksa yalnız birlikte yok olmada mı çatışır?",
                question_en="Do the disjuncts conflict in both truth & falsity (Haqīqiyya), only joint truth (Māniʿat al-Jamʿ), or only joint falsity (Māniʿat al-Khuluww)?",
                question_ar="هل التنافي في الصدق والكذب معاً أم في الصدق فقط أم في الكذب فقط؟",
                children=(
                    ZabtNode(
                        id="sh_haqiqiyya",
                        label_tr="Hem Cem‘ hem Hulüv Mümtenî -> Hakîkiyye",
                        label_en="Exclusive Disjunction -> Ḥaqīqiyya",
                        label_ar="المنفصلة الحقيقية",
                        leaf_code="HAQIQIYYA",
                        leaf_desc_tr="Hakîkiyye (الحقيقية): İkisi bir arada doğru da olamaz, yanlış da olamaz (P XOR Q).",
                        leaf_desc_en="Strict exclusive disjunction: neither both true nor both false.",
                        example_tr="Bu sayı ya tektir ya çifttir.",
                        example_en="This number is either odd or even.",
                    ),
                    ZabtNode(
                        id="sh_maniat_jam",
                        label_tr="Yalnız Birlikte Bulunamaz -> Mâni‘atü'l-Cem‘",
                        label_en="Incompatibility -> Māniʿat al-Jamʿ",
                        label_ar="مانعة الجمع",
                        leaf_code="MANIAT_AL_JAM",
                        leaf_desc_tr="Mâni‘atü'l-Cem‘ (مانعة الجمع): İkisi birden doğru olamaz ama ikisi birden yanlış olabilir (¬(P ∧ Q)).",
                        leaf_desc_en="Cannot both hold simultaneously, though both may fail.",
                        example_tr="Bu şey ya ağaçtır ya taştır.",
                        example_en="This thing is either a tree or a stone.",
                    ),
                    ZabtNode(
                        id="sh_maniat_khuluww",
                        label_tr="Yalnız İkisi Birden Yok Olamaz -> Mâni‘atü'l-Hulüv",
                        label_en="Exhaustive -> Māniʿat al-Khuluww",
                        label_ar="مانعة الخلوّ",
                        leaf_code="MANIAT_AL_KHULUWW",
                        leaf_desc_tr="Mâni‘atü'l-Hulüv (مانعة الخلو): İkisi birden yanlış olamaz ama ikisi birden doğru olabilir (P ∨ Q).",
                        leaf_desc_en="Cannot both fail simultaneously, though both may hold.",
                        example_tr="Zeyd ya denizdedir ya boğulmamıştır.",
                        example_en="Zayd is either in the sea or has not drowned.",
                    ),
                ),
            ),
        ),
    )
    return ZabtTree(
        id="shartiyyat_5",
        title_tr="Şartıyyât Kaziyyelerinin Zabt Vechi (5 Kısım)",
        title_en="Zabt Vecihleri of Hypothetical Propositions (5 Types)",
        title_ar="وجه ضبط القضايا الشرطية",
        summary_tr="Muttasıla (Lüzûmiyye/İttifâkiyye) ve Munfasıla'nın (Hakîkiyye, Mâni‘atü'l-Cem‘, Mâni‘atü'l-Hulüv) tam 5 kısma inhisârı.",
        summary_en="Complete division of conditional and disjunctive propositions into 5 canonical sub-kinds.",
        source="Kitâbü'l-Cümel (s. 3); er-Risâletü'ş-Şemsiyye",
        expected_leaves=5,
        root=root,
    )


def _build_sinaat_5_tree() -> ZabtTree:
    root = ZabtNode(
        id="root_sin",
        label_tr="Sınâ‘ât-ı Hamse'nin Zabt Vechi (5 Sanat)",
        label_en="The Five Logical Arts (al-Ṣināʿāt al-Khams)",
        label_ar="وجه ضبط الصناعات الخمس بحسب المادة والغاية",
        question_tr="Kıyâsın maddesi ve gâyesi kesin yakîn ve hakîkat midir, yoksa hakîkat dışı/altı bir maksad mıdır?",
        question_en="Does the argument rest on apodeictic certainty aiming at truth (Burhān), or below/outside strict certainty?",
        question_ar="هل القياس مؤلَّف من اليقينيات لإفادة اليقين أم لا؟",
        children=(
            ZabtNode(
                id="sin_burhan",
                label_tr="Yakîniyyâttan Mürekkeb & Gayesi Yakîn -> Burhân",
                label_en="Certain Premises -> Demonstration (Burhān)",
                label_ar="البرهان (من اليقينيات)",
                leaf_code="BURHAN",
                leaf_desc_tr="Burhân (البرهان): Evveliyât ve yakîniyyâttan kurulu en yüksek ispat sanatı (Limmî ve İnnî).",
                leaf_desc_en="Apodeictic demonstration yielding necessary truth.",
                example_tr="Üçgenin iç açıları toplamı 180 derecedir.",
                example_en="Every contingent whole requires an external cause.",
            ),
            ZabtNode(
                id="sin_gayri_yakin",
                label_tr="Yakînin Dışında Kalan 4 Sanat",
                label_en="Non-Apodeictic 4 Arts",
                label_ar="ما سوى البرهان من الصناعات الأربع",
                question_tr="Maksadı hasmı iknâ ve münâzara/kabul ettirmek mi, yoksa sırf duygu kabz-ı bastı (hayâl) veya aldatma (teşbîh-i hakîkat) mıdır?",
                question_en="Does it aim at dialectical/rhetorical persuasion, poetic imagination, or sophistical deception?",
                question_ar="هل الغاية الإلزام والإقناع أم التخييل أم التمويه والمغالطة؟",
                children=(
                    ZabtNode(
                        id="sin_ikna",
                        label_tr="İlzâm / İknâ Sanatları (Cedel & Hitâbet)",
                        label_en="Dialectic & Rhetoric",
                        label_ar="الإلزام أو الإقناع الجملي",
                        question_tr="Genel kabul görmüş Meşhûrât/Müsellemât ile hasmı susturmak mı (Cedel), yoksa halkı zannî iknâ etmek mi (Hitâbet)?",
                        question_en="Does it use shared dialectical axioms/concessions (Jadal) or probable/authoritative opinions (Khiṭāba)?",
                        question_ar="هل يعتمد على المشهورات والمسلّمات أم على المظنونات والمقبولات؟",
                        children=(
                            ZabtNode(
                                id="sin_cedel",
                                label_tr="Meşhûrât ve Müsellemât -> Cedel",
                                label_en="Endoxa & Concessions -> Dialectic (Jadal)",
                                label_ar="الجدل",
                                leaf_code="CEDEL",
                                leaf_desc_tr="Cedel (الجدل): Meşhûrât ve müsellemâta dayanarak muhatabı ilzâm sanatı.",
                                leaf_desc_en="Dialectic using widely accepted endoxa and opponent concessions.",
                                example_tr="'Adâlet güzel, zulüm çirkindir' öncülüyle tartışma.",
                                example_en="Debating from shared moral conventions.",
                            ),
                            ZabtNode(
                                id="sin_hitabet",
                                label_tr="Maznûnât ve Makbûlât -> Hitâbet",
                                label_en="Probable/Trusted -> Rhetoric (Khiṭāba)",
                                label_ar="الخطابة",
                                leaf_code="HITABET",
                                leaf_desc_tr="Hitâbet (الخطابة): Makbûlât ve zannî öncüllerle halka hitap ve teşvik.",
                                leaf_desc_en="Rhetoric aimed at public persuasion from authoritative/probable premises.",
                                example_tr="Halk sağlığı veya ahlâk öğütleri.",
                                example_en="Public civic and moral oratory.",
                            ),
                        ),
                    ),
                    ZabtNode(
                        id="sin_siir_safsata",
                        label_tr="Tahyîl veya Temvîh Sanatları (Şi‘r & Safsata)",
                        label_en="Poetics & Sophistry",
                        label_ar="التخييل أو التمويه",
                        question_tr="Maksadı nefsi kabz/bast eden hayâl uyandırmak mı (Şi‘r), yoksa bâtılı hak gösterip yanıltmak mı (Safsata/Mugâlata)?",
                        question_en="Does it seek imaginative emotion without truth claim (Shiʿr), or counterfeit proof to deceive (Safsaṭa)?",
                        question_ar="هل المراد تحريك النفس بالخيال أم الإيهام والمغالطة بالباطل؟",
                        children=(
                            ZabtNode(
                                id="sin_siir",
                                label_tr="Muhayyelât -> Şi‘r",
                                label_en="Imaginings -> Poetics (Shiʿr)",
                                label_ar="الشعر (من المخيلات)",
                                leaf_code="SIIR",
                                leaf_desc_tr="Şi‘r (الشعر): Muhayyelâttan kurulu olup nefsi teşvik veya tenfîr eder.",
                                leaf_desc_en="Poetics inducing emotional attraction or aversion via imagery.",
                                example_tr="'Şarap akıcı yakuttur' benzetmesi.",
                                example_en="Metaphorical imagery moving emotion.",
                            ),
                            ZabtNode(
                                id="sin_safsata",
                                label_tr="Mevhûmât / Bâtıl Benzetme -> Safsata (Mugâlata)",
                                label_en="Illusions/Falsehood -> Sophistry (Safsaṭa)",
                                label_ar="السفسطة والمغالطة",
                                leaf_code="SAFSATA",
                                leaf_desc_tr="Safsata/Mugâlata (السفسطة): Mevhûmât/Cehliyyât veya sûrî hîleyle hakkı iltibas etme.",
                                leaf_desc_en="Sophistry / Mugalata deceiving via estimative illusions or formal tricks.",
                                example_tr="Duvar resmi olan atın kişnemesini beklemek gibi şaşırtmacalar.",
                                example_en="'A painted horse is a horse, so it neighs.'",
                            ),
                        ),
                    ),
                ),
            ),
        ),
    )
    return ZabtTree(
        id="sinaat_5",
        title_tr="Sınâ‘ât-ı Hamse'nin Zabt Vechi (5 Mantık Sanatı)",
        title_en="Zabt Vecihleri of the Five Arts (al-Ṣināʿāt al-Khams)",
        title_ar="وجه ضبط الصناعات الخمس في المنطق",
        summary_tr="İstidlâl sanatlarının mâdde (yakîniyyât, meşhûrât, maznûnât, muhayyelât, mevhûmât) ve gâye îtibâriyle 5 sanata aklî hasrı.",
        summary_en="Exhaustive division of the 5 Aristotelian-Islamic arts by epistemic matter and rhetorical/logical end.",
        source="Tehzîbü'l-Mantık (s. 96–105); Burhân-ı Gelenbevî (s. 614–640)",
        expected_leaves=5,
        root=root,
    )


# ---------------------------------------------------------------------------
# Engine: Trees, Interactive Classifier, Modality Matrix, Dynamic 16-Darb Zabt
# ---------------------------------------------------------------------------

_ZABT_TREES_LIST: tuple[ZabtTree, ...] = (
    _build_muwajjahat_15_tree(),
    _build_yakiniyyat_6_tree(),
    _build_ashkal_4_tree(),
    _build_kulliyat_5_tree(),
    _build_delalet_8_tree(),
    _build_shartiyyat_5_tree(),
    _build_sinaat_5_tree(),
)

_ZABT_TREES: dict[str, ZabtTree] = {t.id: t for t in _ZABT_TREES_LIST}

_MODALITY_ZABT_COORDS: dict[str, tuple[str, str, str, str]] = {
    "daruriyya_mutlaqa": ("basita", "darurat", "zat", "yok"),
    "mashruta_amma": ("basita", "darurat", "vasf", "yok"),
    "waqtiyya_mutlaqa": ("basita", "darurat", "vakit_muayyen", "yok"),
    "muntashira_mutlaqa": ("basita", "darurat", "vakit_gayri_muayyen", "yok"),
    "daima_mutlaqa": ("basita", "devam", "zat", "yok"),
    "urfiyya_amma": ("basita", "devam", "vasf", "yok"),
    "mutlaqa_amma": ("basita", "fiil", "mutlak", "yok"),
    "mumkina_amma": ("basita", "imkan", "tek_tarafli", "yok"),
    "mashruta_khassa": ("murakkaba", "darurat", "vasf", "la_dawam"),
    "urfiyya_khassa": ("murakkaba", "devam", "vasf", "la_dawam"),
    "waqtiyya": ("murakkaba", "darurat", "vakit_muayyen", "la_dawam"),
    "muntashira": ("murakkaba", "darurat", "vakit_gayri_muayyen", "la_dawam"),
    "wujudiyya_la_daima": ("murakkaba", "fiil", "mutlak", "la_dawam"),
    "wujudiyya_la_daruriyya": ("murakkaba", "fiil", "mutlak", "la_darura"),
    "mumkina_khassa": ("murakkaba", "imkan", "iki_tarafli", "iki_zaruret_selbi"),
}

_FIGURE_RULE_SUMMARIES: dict[int, dict[str, str]] = {
    1: {
        "tr": "1. Şekl İki Şartı: (1) İcâb-ı Suğrâ (Suğrâ mûcebe olacak) + (2) Külliyyet-i Kübrâ (Kübrâ küllî olacak). 16 darbdan 12'si elenir, 4'ü (AA, AE, IA, IE) kalır.",
        "en": "Figure 1 Conditions: (1) Affirmative Minor + (2) Universal Major. Eliminates 12/16 combinations, leaving 4 moods.",
    },
    2: {
        "tr": "2. Şekl İki Şartı: (1) İhtilâf-ı Keyfiyet (Biri mûcebe diğeri sâlibe olacak) + (2) Külliyyet-i Kübrâ. 16 darbdan 12'si elenir, 4'ü (EA, AE, IA? hayır: EA, AE, IE, OA) kalır.",
        "en": "Figure 2 Conditions: (1) Opposite quality between premises + (2) Universal Major. Eliminates 12/16 combinations, leaving 4 moods.",
    },
    3: {
        "tr": "3. Şekl İki Şartı: (1) İcâb-ı Suğrâ + (2) İki öncülden en az birinin külliyyeti. 16 darbdan 10'u elenir, 6'sı kalır.",
        "en": "Figure 3 Conditions: (1) Affirmative Minor + (2) At least one Universal premise. Eliminates 10/16 combinations, leaving 6 moods.",
    },
    4: {
        "tr": "4. Şekl Şartı: İki hasis içtima etmemeli (ikisi birden sâlibe/cüz’iyye olmamalı, kübrâ cüz’î iken suğrâ mûcebe vb. olmamalı). Kudemâda 5, Müteahhirînde (örfiyye-i hâssa vb.) 8 darb kalır.",
        "en": "Figure 4 Conditions: No double-negative/double-particular defects and no A+O etc. Yields 5 classical moods (or 8 under Mutaʾakhkhirīn with special negatives).",
    },
}


class ZabtVecihleriEngine:
    """Master OOP engine for Zabt Vecihleri trees, interactive taxonomy, and 16-darb elimination."""

    def list_trees(self) -> list[dict[str, Any]]:
        out: list[dict[str, Any]] = []
        for t in _ZABT_TREES_LIST:
            val = t.validate_exhaustiveness()
            out.append({
                "id": t.id,
                "title_tr": t.title_tr,
                "title_en": t.title_en,
                "title_ar": t.title_ar,
                "summary_tr": t.summary_tr,
                "summary_en": t.summary_en,
                "source": t.source,
                "expected_leaves": t.expected_leaves,
                "is_exhaustive_valid": val["is_exhaustive_valid"],
            })
        return out

    def get_tree(self, tree_id: str) -> ZabtTree:
        if tree_id not in _ZABT_TREES:
            raise KeyError(f"Unknown Zabt tree_id: {tree_id}")
        return _ZABT_TREES[tree_id]

    def get_tree_dict(self, tree_id: str) -> dict[str, Any]:
        return self.get_tree(tree_id).as_dict()

    def classify_interactive(self, tree_id: str, path: list[str] | None = None) -> dict[str, Any]:
        """Traverse a Zabt tree along chosen child IDs, returning current node, next options, or final leaf."""
        tree = self.get_tree(tree_id)
        cur = tree.root
        breadcrumbs: list[dict[str, str]] = [
            {"id": cur.id, "label_tr": cur.label_tr, "label_en": cur.label_en, "label_ar": cur.label_ar}
        ]
        for step_id in (path or []):
            matched = next((c for c in cur.children if c.id == step_id), None)
            if matched is None:
                raise ValueError(f"Invalid Zabt step id {step_id!r} under node {cur.id!r}")
            cur = matched
            breadcrumbs.append({
                "id": cur.id,
                "label_tr": cur.label_tr,
                "label_en": cur.label_en,
                "label_ar": cur.label_ar,
            })

        return {
            "tree_id": tree.id,
            "path": list(path or []),
            "breadcrumbs": breadcrumbs,
            "current_node": {
                "id": cur.id,
                "label_tr": cur.label_tr,
                "label_en": cur.label_en,
                "label_ar": cur.label_ar,
                "question_tr": cur.question_tr,
                "question_en": cur.question_en,
                "question_ar": cur.question_ar,
            },
            "is_leaf": cur.is_leaf,
            "next_options": [
                {
                    "id": c.id,
                    "label_tr": c.label_tr,
                    "label_en": c.label_en,
                    "label_ar": c.label_ar,
                    "is_leaf": c.is_leaf,
                    "leaf_code": c.leaf_code,
                }
                for c in cur.children
            ],
            "result": cur.as_dict() if cur.is_leaf else None,
        }

    def compute_muwajjahat_zabt_matrix(self) -> dict[str, Any]:
        """Compute exact 4-coordinate Zabt partitioning across all 15 canonical core modalities."""
        rows: list[dict[str, Any]] = []
        coord_set: set[tuple[str, str, str, str]] = set()
        for idx, mod_id in enumerate(ALL_CORE_MODALITY_IDS, 1):
            m = MODALITIES[mod_id]
            coords = _MODALITY_ZABT_COORDS[mod_id]
            coord_set.add(coords)
            rows.append({
                "index": idx,
                "modality_id": mod_id,
                "code": m.label.code,
                "tr": m.label.tr,
                "ar": m.label.ar,
                "en": m.label.en,
                "kind": coords[0],
                "base_force": coords[1],
                "temporal_scope": coords[2],
                "restriction": coords[3],
                "coordinates": list(coords),
                "is_fiiliyya": m.is_fiiliyya,
                "is_wasfi": m.is_wasfi,
                "strength_rank": m.strength_rank,
            })
        return {
            "total_modalities": len(rows),
            "unique_coordinate_count": len(coord_set),
            "collision_free": len(coord_set) == len(rows) == 15,
            "basita_count": sum(1 for r in rows if r["kind"] == "basita"),
            "murakkaba_count": sum(1 for r in rows if r["kind"] == "murakkaba"),
            "rows": rows,
        }

    def compute_dynamic_figure_zabt(
        self,
        figure: int,
        *,
        school: str | LogicSchool = LogicSchool.SHAMSIYYA_GELENBEVI,
        modality: str = "daruriyya_mutlaqa",
    ) -> dict[str, Any]:
        """Evaluate all 16 (A,E,I,O) x (A,E,I,O) moods for a Figure and show exact elimination reasons."""
        if modality not in MODALITIES:
            raise ValueError(f"Unknown modality id: {modality}")
        fig = Figure(figure)
        eng = QiyasEngine(school=school)
        forms = [Form.A, Form.E, Form.I, Form.O]

        rows: list[dict[str, Any]] = []
        productive_count = 0
        for mf in forms:
            for mjf in forms:
                if fig == Figure.FIRST:
                    minor, major = Proposition.make("S", "M", mf, modality), Proposition.make("M", "P", mjf, modality)
                elif fig == Figure.SECOND:
                    minor, major = Proposition.make("S", "M", mf, modality), Proposition.make("P", "M", mjf, modality)
                elif fig == Figure.THIRD:
                    minor, major = Proposition.make("M", "S", mf, modality), Proposition.make("M", "P", mjf, modality)
                else:
                    minor, major = Proposition.make("M", "S", mf, modality), Proposition.make("P", "M", mjf, modality)

                res = eng.evaluate(Syllogism(fig, minor, major))
                if res.is_productive:
                    productive_count += 1
                rows.append({
                    "mood": f"{mf.value}{mjf.value}",
                    "minor_form": mf.value,
                    "major_form": mjf.value,
                    "is_productive": res.is_productive,
                    "conclusion_form": res.conclusion.form.value if res.conclusion else None,
                    "conclusion_modality": res.conclusion.modality.id if res.conclusion else None,
                    "fallacy_code": res.fallacy_code,
                    "reason_tr": res.proof_steps[-1].tr if (res.is_productive and res.proof_steps) else res.failure_reason_tr,
                    "reason_en": res.proof_steps[-1].en if (res.is_productive and res.proof_steps) else res.failure_reason_en,
                })

        return {
            "figure": fig.value,
            "school": eng.school.value,
            "modality": modality,
            "total_moods": 16,
            "productive_count": productive_count,
            "sterile_count": 16 - productive_count,
            "rule_summary": _FIGURE_RULE_SUMMARIES[fig.value],
            "rows": rows,
        }
