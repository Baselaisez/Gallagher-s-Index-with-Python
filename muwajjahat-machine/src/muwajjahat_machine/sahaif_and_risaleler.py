"""OOP Engines & 10 Case Studies extracted from:
1. Shams al-Dīn al-Samarqandī — *al-Ṣaḥāʾif al-Ilāhiyya* (الصحائف الإلهية, 520 pp.)
2. al-Sayyid al-Sharīf al-Jurjānī, Nūreddīn al-Jurjānī & Mehmed Hālis Efendi —
   *Mantık Risâleleri* (*Suğrâ*, *Kübrâ*, *Dürre*, *Velediyye*, *Gurre*, *Mîzânü'l-Ezhân*, 348 pp.)

Implements 3 formal OOP engines:
- `DawrTasalsulEngine`: Directed causal cycle (Dawr Muṣarraḥ vs. Muḍmar), infinite regress
  (Tasalsul via Burhān al-Taṭbīq & al-Asadd), Overdetermination (Ijtimāʿ ʿIllatayn), and Tarjīḥ bi-lā Murajjiḥ.
- `SahaifOntologyEngine`: Samarqandī's 4-way distinction (Mawjūd / Wujūdī / Maʿdūm / ʿAdamī) + critique
  of Muʿtazilī/Ashʿarī *Ḥāl*, plus the 6 *Ṣaḥāʾif* of *Umūr ʿĀmma*.
- `CurcaniMunazaraAndNisabEngine`: *Takrīb* alignment auditor (*Mîzânü'l-Ezhân* p. 273), *Senedli Menʿ*,
  3 *Muʿāraḍa* modes, *Ghaṣb*, and exact 4-form *Nisab* square (*Mantık Risaleleri* p. 44).
"""

from __future__ import annotations

from typing import Any

from .case_library import ClassicalCaseStudy
from .modalities import ModalityLattice


# ---------------------------------------------------------------------------
# 1. Dawr, Tasalsul, Ijtimāʿ ʿIllatayn & Tarjīḥ Engine (al-Ṣaḥāʾif pp. 131–164)
# ---------------------------------------------------------------------------

class DawrTasalsulEngine:
    """Formal graph & preponderance auditor from al-Ṣaḥāʾif al-Ilāhiyya (Maqṣad 1, Ṣaḥīfa 6)."""

    @staticmethod
    def audit_causal_graph(
        edges: list[tuple[str, str]],
        *,
        infinite_chain: bool = False,
        independent_causes: list[tuple[str, str]] | None = None,
    ) -> dict[str, Any]:
        """Audit causal edges (cause -> effect) for Dawr Muṣarraḥ/Muḍmar, Tasalsul, and Ijtimāʿ ʿIllatayn."""
        nodes: set[str] = set()
        adj: dict[str, list[str]] = {}
        indegree: dict[str, int] = {}

        for u, v in edges:
            nodes.add(u)
            nodes.add(v)
            adj.setdefault(u, []).append(v)
            adj.setdefault(v, [])
            indegree[v] = indegree.get(v, 0) + 1
            indegree.setdefault(u, 0)

        # Find elementary cycle via DFS stack
        color: dict[str, int] = {n: 0 for n in nodes}  # 0=unvisited, 1=visiting, 2=done
        stack: list[str] = []
        cycles: list[list[str]] = []

        def _dfs(curr: str) -> None:
            color[curr] = 1
            stack.append(curr)
            for nxt in adj.get(curr, []):
                if color[nxt] == 1:
                    idx = stack.index(nxt)
                    cycles.append(stack[idx:] + [nxt])
                elif color[nxt] == 0:
                    _dfs(nxt)
            stack.pop()
            color[curr] = 2

        for n in sorted(nodes):
            if color[n] == 0:
                _dfs(n)

        defects: list[dict[str, str]] = []
        if cycles:
            shortest = min(cycles, key=lambda c: len(c) - 1)
            cycle_len = len(shortest) - 1
            if cycle_len <= 2:
                defects.append({
                    "code": "DAWR_MUSARRAH",
                    "ar": "الدور المصرّح (تقدّم الشيء على نفسه بمرتبة أو مرتبتين)",
                    "tr": f"Devr-i Musarrah (Açık Kısır Döngü: {' -> '.join(shortest)}): Bir şeyin kendine tekaddümü muhâldir (Sahâif s. 141).",
                    "en": f"Explicit Circularity (Dawr Muṣarraḥ: {' -> '.join(shortest)}): entity causally precedes itself.",
                })
            else:
                defects.append({
                    "code": "DAWR_MUZMAR",
                    "ar": "الدور المضمر (تقدّم الشيء على نفسه بوسائط متعدّدة)",
                    "tr": f"Devr-i Muzmar (Örtülü Döngü: {' -> '.join(shortest)}): Birden çok vasıta ile kendi üzerine dönüş muhâldir.",
                    "en": f"Implicit Circularity (Dawr Muḍmar: {' -> '.join(shortest)}): multi-step causal cycle.",
                })

        if infinite_chain:
            defects.append({
                "code": "TASALSUL",
                "ar": "التسلسل في العلل إلى غير النهاية (مُبطَل ببرهان التطبيق وبرهان الأسدّ)",
                "tr": "Teselsül-i İlel (Sonsuz İllet Zinciri): Burhân-ı Tatbîk (iki zinciri uç uca tatbik) ve Burhân-ı Esedd (mümkinât küllünün hârici illete muhtaçlığı) ile bâtıldır (Sahâif s. 141–148).",
                "en": "Infinite Causal Regress (Tasalsul): refuted via Burhān al-Taṭbīq (mapping correspondence) and Burhān al-Asadd (aggregate contingency).",
            })

        # Check overdetermination (two independent complete causes on the same effect)
        effect_causes: dict[str, set[str]] = {}
        for c, e in (independent_causes if independent_causes is not None else edges):
            nodes.add(c)
            nodes.add(e)
            indegree.setdefault(c, 0)
            effect_causes.setdefault(e, set()).add(c)
        multi_caused = [e for e, cs in effect_causes.items() if len(cs) >= 2]
        if independent_causes is not None and multi_caused:
            defects.append({
                "code": "IJTIMA_ILLATAYN",
                "ar": "اجتماع علّتين مستقلّتين على معلول شخصي واحد (الصحائف ص ١٦٢)",
                "tr": f"İctimâ‘-ı İlleteyn Müstakilleteyn ({', '.join(multi_caused)}): Tek bir şahsî mâlûl üzerinde iki müstakil tam illet içtimâ edemez (Sahâif s. 162).",
                "en": f"Dual Independent Complete Causes on Singular Effect ({', '.join(multi_caused)}): impossible redundancy (al-Ṣaḥāʾif p. 162).",
            })

        root_causes = sorted(n for n in nodes if indegree.get(n, 0) == 0)
        is_coherent = len(defects) == 0 and bool(root_causes)
        return {
            "is_coherent": is_coherent,
            "node_count": len(nodes),
            "edge_count": len(edges),
            "cycles": cycles,
            "infinite_chain": infinite_chain,
            "root_causes": root_causes,
            "defects": defects,
            "citation": "al-Ṣaḥāʾif al-Ilāhiyya (Maqṣad 1, Ṣaḥīfa 6, pp. 131–164)",
        }

    @staticmethod
    def evaluate_tarjih(
        alternatives: list[str],
        *,
        preponderator: str | None = None,
        voluntary_agent: bool = False,
    ) -> dict[str, Any]:
        """Evaluate *Tarjīḥ bi-lā Murajjiḥ* (p. 152) and voluntary agency (*Fāʿil Mukhtār*)."""
        if len(alternatives) < 2:
            return {
                "valid": True,
                "verdict_code": "NO_ALTERNATIVE",
                "tr": "Tek seçenek bulunduğundan mümkinler arası tercîh ihtilâfı doğmaz.",
                "en": "Fewer than two equal alternatives; no Tarjīḥ dilemma arises.",
                "citation": "al-Ṣaḥāʾif al-Ilāhiyya (p. 152)",
            }
        if preponderator and preponderator.strip():
            return {
                "valid": True,
                "verdict_code": "TARJIH_BI_MURAJJIḤ",
                "tr": f"Müessir Müreccih ('{preponderator.strip()}') bulunduğu için {alternatives[0]} şıkkının tahakkuku aklî kâideye muvâfıktır.",
                "en": f"Valid preponderance via causal determiner '{preponderator.strip()}'.",
                "citation": "al-Ṣaḥāʾif al-Ilāhiyya (pp. 152–158)",
            }
        if voluntary_agent:
            return {
                "valid": True,
                "verdict_code": "TAKHSIIS_IRADI",
                "tr": "Muhtâr İrâde (Kelâmî Tafsîl): Mütesâvî iki şık arasında fâ‘il-i muhtârın bizzat irâdesi (zâtî tahsîs sıfatı) ilâve bir müreccihe muhtaç olmadan birini tahsîs eder.",
                "en": "Voluntary Determination (Kelām): eternal free will (Irāda) directly specifies one alternative without an infinite regress of external preponderators.",
                "citation": "al-Ṣaḥāʾif al-Ilāhiyya (pp. 152–157, 318)",
            }
        return {
            "valid": False,
            "verdict_code": "TARJIH_BILA_MURAJJIḤ",
            "tr": "Tercîh Bilâ Müreccih Muhâldir (Sahâif s. 152): İki tarafı eşit olan mümkinin bir müreccih veya fâ‘il-i muhtâr irâdesi olmaksızın varlığa geçmesi aklen mümtenîdir.",
            "en": "Illicit Preponderance Without Determiner (Tarjīḥ bi-lā Murajjiḥ): contingent equilibrium cannot tilt without an external cause or voluntary will.",
            "citation": "al-Ṣaḥāʾif al-Ilāhiyya (p. 152)",
        }


# ---------------------------------------------------------------------------
# 2. Samarqandī Ontological Status & Umūr ʿĀmma Engine (pp. 65–130)
# ---------------------------------------------------------------------------

_SAHAIF_UMURI_AMME_TAXONOMY: tuple[dict[str, Any], ...] = (
    {
        "id": "sahifa_1_mawjud",
        "sahifa": 1,
        "pages": "73–81",
        "ar": "الصحيفة الأولى: في الموجود (ماهية الوجود، اشتراكه، زيادته على الماهية)",
        "tr": "1. Sahîfe: Mevcûd (Varlığın Mâhiyeti, Lâfzî/Ma‘nevî İştirâki ve Mâhiyete Ziyâdeliği)",
        "en": "Sahīfa 1: Existent Being (quiddity of existence, univocity/equivocity, existence added to essence)",
    },
    {
        "id": "sahifa_2_mawjud_madum",
        "sahifa": 2,
        "pages": "82–96",
        "ar": "الصحيفة الثانية: في الموجود والمعدوم وإعادة المعدوم ونفي الحال",
        "tr": "2. Sahîfe: Mevcûd ve Ma‘dûm, İ‘âde-i Ma‘dûm ve Hâl Vâsıtasının Reddi",
        "en": "Sahīfa 2: Existent vs. Non-Existent, Restoration of the Non-Existent, and Critique of Ḥāl",
    },
    {
        "id": "sahifa_3_mahiyya",
        "sahifa": 3,
        "pages": "97–107",
        "ar": "الصحيفة الثالثة: في تحقيق الماهية وأقسامها وأجزائها وجعلها",
        "tr": "3. Sahîfe: Mâhiyetin Tahkîki, Kısmî/Mürekkeb Cüzleri ve Mâhiyetin Mec‘ûliyeti",
        "en": "Sahīfa 3: Realization of Essence (Māhiyya), parts of quiddity, and origination",
    },
    {
        "id": "sahifa_4_lawaḥiq_wujud",
        "sahifa": 4,
        "pages": "108–122",
        "ar": "الصحيفة الرابعة: في لواحق الوجود (التعيّن، الوحدة والكثرة، الحدوث والقدم)",
        "tr": "4. Sahîfe: Vücûd Lâhıkları (Te‘ayyün, Vahdet/Kesret, Hudûs/Kıdem, Tekaddüm/Te‘ahhur)",
        "en": "Sahīfa 4: Concomitants of Existence (Individuation, Unity/Multiplicity, Origination/Eternity)",
    },
    {
        "id": "sahifa_5_wajib_mumkin",
        "sahifa": 5,
        "pages": "123–130",
        "ar": "الصحيفة الخامسة: في لواحق الماهية (الواجب والممكن والممتنع)",
        "tr": "5. Sahîfe: Mâhiyet Lâhıkları (Vâcib, Mümkin, Mümtenî ve İmkânın İ‘tibârîliği)",
        "en": "Sahīfa 5: Concomitants of Essence (Necessary, Contingent, Impossible Modals)",
    },
    {
        "id": "sahifa_6_illa_malul",
        "sahifa": 6,
        "pages": "131–164",
        "ar": "الصحيفة السادسة: في العلة والمعلول، الدور والتسلسل، الترجيح، وامتناع اجتماع علتين",
        "tr": "6. Sahîfe: İllet ve Mâlûl, Devr ü Teselsülün İbtâli, Tercîh ve İctimâ‘-ı İlleteyn",
        "en": "Sahīfa 6: Cause & Effect, Refutation of Dawr/Tasalsul, Tarjīḥ, and Overdetermination",
    },
)


class SahaifOntologyEngine:
    """Ontology classification from al-Ṣaḥāʾif al-Ilāhiyya (pp. 73–130)."""

    @staticmethod
    def get_sahaif_umuri_amme_taxonomy() -> list[dict[str, Any]]:
        return [dict(item) for item in _SAHAIF_UMURI_AMME_TAXONOMY]

    @staticmethod
    def classify_ontological_status(
        *,
        exists_externally: bool,
        positive_conceptual_attribute: bool,
        mental_only: bool = False,
        intermediary_hal: bool = False,
    ) -> dict[str, Any]:
        """Classify a predicate/concept per Maqṣad 1 Ṣaḥīfa 2 Khātima (pp. 93–96)."""
        if intermediary_hal:
            return {
                "category": "HAL_REJECTED",
                "tr": "Hâl (Vâsıta İddiası — Semerkandî Tarafından Reddedildi, s. 93–94): 'Ne mevcut ne ma‘dûm' üçüncü hâl nakîzeyn arasını cem‘ veya ref‘ ettiği için merdûddur.",
                "en": "Ḥāl (Intermediary State — Rejected by al-Samarqandī, pp. 93–94): violates Law of Excluded Middle between existence and non-existence.",
                "ar": "الحال (الواسطة بين الموجود والمعدوم — باطل لاستلزامه ارتفاع النقيضين، ص ٩٣)",
                "citation": "al-Ṣaḥāʾif al-Ilāhiyya (pp. 93–96)",
            }
        if exists_externally and positive_conceptual_attribute:
            return {
                "category": "MAWJUD",
                "tr": "Mevcûd (الموجود): Hâriçte aynî varlığı sâbit olan hakîkî nesne veya sıfat (ör. Cevher, Harâret).",
                "en": "Mawjūd (Externally Existent Entity/Attribute): concretely realized outside the mind.",
                "ar": "الموجود (ما ثبت له التحقّق في الخارج)",
                "citation": "al-Ṣaḥāʾif al-Ilāhiyya (p. 95)",
            }
        if not exists_externally and positive_conceptual_attribute:
            return {
                "category": "WUJUDI",
                "tr": "Vücûdî / Umûr-ı İ‘tibâriyye (الوجودي): Hâriçte müstakil aynî vücûdu olmasa da zihnen sübûtî kavram taşıyan îtibârî mefhûm (ör. İmkân, Şey’iyet, İzâfet, Mülkiyet).",
                "en": "Wujūdī (Conceptual Positive / Iʿtibārī Attribute): carries positive intelligibility without separate external subsistence (mental_only={}).".format(mental_only),
                "ar": "الوجودي (الأمر الاعتباري الثابت في الذهن بلا وجود عيني منفصل)",
                "citation": "al-Ṣaḥāʾif al-Ilāhiyya (p. 95)",
            }
        if not exists_externally and not positive_conceptual_attribute and mental_only:
            return {
                "category": "ADAMI",
                "tr": "Ademî (العدمي): Zihinde selb/yokluk îtibârıyla mütâlaa edilen mefhûm (ör. Körlük / ʿAmâ, Karanlık, Cehâlet).",
                "en": "ʿAdamī (Privative / Negative Concept): conceived as absence or privation of a habitus (e.g., blindness, darkness).",
                "ar": "العدمي (ما يكون مفهومه سلباً أو فقدان ملكة)",
                "citation": "al-Ṣaḥāʾif al-Ilāhiyya (p. 95)",
            }
        return {
            "category": "MADUM",
            "tr": "Ma‘dûm (المعدوم): Hâricî vâkıadan yoksun mutlak yokluk; Mu‘tezile'nin 'ma‘dûm şeydir' tezi Sahâif s. 86–90'da reddedilir.",
            "en": "Maʿdūm (Purely Non-Existent): lacks external realization (al-Ṣaḥāʾif pp. 86–90 refutes Muʿtazilī 'the non-existent is a thing').",
            "ar": "المعدوم (المنفي في الخارج — وردّ قول المعتزلة إن المعدوم ثابت، ص ٨٦)",
            "citation": "al-Ṣaḥāʾif al-Ilāhiyya (pp. 86–95)",
        }


# ---------------------------------------------------------------------------
# 3. Jurjānī & Mîzânü'l-Ezhân Rules Engine (Mantık Risâleleri, pp. 44–286)
# ---------------------------------------------------------------------------

class CurcaniMunazaraAndNisabEngine:
    """Rules extracted from Jurjānī's Suğrâ/Kübrâ/Dürre/Velediyye & Hālis's Mīzān al-Adhhān."""

    @staticmethod
    def audit_takrib_and_munazara_rules(
        claimed_form: str,
        claimed_modality: str,
        derived_form: str | None,
        derived_modality: str | None,
        *,
        move: str = "men",
        has_sened: bool = False,
        attacks_before_proof: bool = False,
    ) -> dict[str, Any]:
        """Audit Takrīb alignment (Mîzânü'l-Ezhân p. 273) & Jurjānī/Dürre Ādāb rules (pp. 76–81, 272–286)."""
        issues: list[dict[str, str]] = []

        if attacks_before_proof:
            issues.append({
                "code": "GASP_BEFORE_PROOF",
                "tr": "Gasp / Mükâbere (Mîzânü'l-Ezhân s. 274–276): Mu‘allil henüz delîlini veya mukaddimesini sevk etmeden sâ’il tarafından delîlsiz gasp/itirâz yapılması münâzara âdâbına aykırıdır.",
                "en": "Ghaṣb (Usurpation): respondent interferes or shifts the thesis before the claimant completes their proof.",
            })

        takrib_valid = False
        if derived_form is None or derived_modality is None:
            issues.append({
                "code": "TAKRIB_AKIM",
                "tr": "Takrîb Noksanlığı (Mîzânü'l-Ezhân s. 273): Delîl akîmdir; matlûbu (dâvâyı) hiç müstelzim değildir.",
                "en": "Takrīb Failure (Mīzān p. 273): argument is formally sterile and does not entail the claimed thesis.",
            })
        else:
            lat = ModalityLattice()
            mod_ok = (derived_modality == claimed_modality) or lat.entails(derived_modality, claimed_modality)
            form_ok = (derived_form.upper() == claimed_form.upper()) or (
                claimed_form.upper() == "I" and derived_form.upper() == "A"
            ) or (
                claimed_form.upper() == "O" and derived_form.upper() == "E"
            )
            takrib_valid = form_ok and mod_ok
            if not takrib_valid:
                issues.append({
                    "code": "TAKRIB_INCOMPLETE",
                    "tr": f"Nâkıs Takrîb (Mîzânü'l-Ezhân s. 273): Delîl '{derived_form}:{derived_modality}' netîcesini verir; iddia edilen '{claimed_form}:{claimed_modality}' dâvâsını istilzâm etmez.",
                    "en": f"Incomplete Takrīb: proof yields {derived_form}:{derived_modality}, which fails to entail claimed {claimed_form}:{claimed_modality}.",
                })

        move_notes = {
            "men": {
                "tr": ("Senedli Men‘ (منع مع السند): İtirâz edilen öncüle karşı başka bir muhtemel ihtimâl zikredilerek sened gösterilmiştir."
                       if has_sened else
                       "Mücerred Men‘ (منع مجرّد): Sâ’il öncüllerden birini senedsiz olarak reddeder ve ispat talep eder (Dürre s. 76–77)."),
                "en": ("Backed Objection (Manʿ maʿa al-Sanad): challenges a premise with an explicit alternative cause."
                       if has_sened else
                       "Pure Objection (Manʿ Mujarrad): requests proof for an unproved premise."),
            },
            "nakz": {
                "tr": "Nakz-ı İcmâlî (نقض): Delîlin bütününe karşı tahallüf (mevcût delîl, mefkûd netîce) şâhidi gösterme (Mîzânü'l-Ezhân s. 275).",
                "en": "Naqḍ: presenting a counter-example where the same argument form fails.",
            },
            "muaraza": {
                "tr": "Mu‘âraza (المعارضة — 3 Nev‘): Bi'l-Kalb (aynı delîlle aksi ispat), Bi'l-Misl (benzer sûretle), Bi'l-Gayr (başka müstakil delîlle; Mîzânü'l-Ezhân s. 278).",
                "en": "Muʿāraḍa in 3 classical forms: Bi-l-Qalb (inversion), Bi-l-Mithl (parallel form), and Bi-l-Ghayr (independent counter-proof).",
            },
        }
        selected_note = move_notes.get(move, move_notes["men"])
        return {
            "takrib_valid": takrib_valid,
            "move": move,
            "has_sened": has_sened,
            "move_guidance": selected_note,
            "issues": issues,
            "citation": "Mantık Risâleleri (Dürre Hâtimesi s. 76–81; Mîzânü'l-Ezhân s. 272–286)",
        }

    @staticmethod
    def proposition_square_relations(form_a: str, form_b: str) -> dict[str, Any]:
        """Exact classical 4-form opposition & conversion relations from Mantık Risâleleri p. 44."""
        fa = form_a.upper()
        fb = form_b.upper()
        key = tuple(sorted((fa, fb)))

        if fa == fb:
            rel = {
                "code": "MUSAVAT",
                "tr": "Müsâvât (Aynı Kemiyet ve Keyfiyet): Birbirine denk kaziyyeler (Aynü'l-kazıyye).",
                "en": "Equivalence (Musāwāt): identical quantity and quality.",
            }
        elif key == ("A", "O") or key == ("E", "I"):
            rel = {
                "code": "TANAKUZ",
                "tr": "Tenâkuz (Çelişki / النقيضان): İkisi birden doğru da olamaz, yanlış da olamaz (Mantık Risâleleri s. 44, 58).",
                "en": "Contradiction (Tanāquḍ): neither both true nor both false.",
            }
        elif key == ("A", "E"):
            rel = {
                "code": "MUBAYENET_TEZADD",
                "tr": "Mübâyenet / Tezâdd (التضادّ): İki küllî arasında ikisi birden doğru olamaz, ikisi birden yanlış olabilir (s. 44).",
                "en": "Contrariety (Taḍādd): universal pair cannot both be true, may both be false.",
            }
        elif key == ("A", "I") or key == ("E", "O"):
            rel = {
                "code": "UMUM_HUSUS_MUTLAK",
                "tr": "Umûm ve Husûs-ı Mutlak / Tedâhül (العموم والخصوص مطلقاً): Küllî (A/E) doğruysa cüz’î (I/O) zorunlu doğrudur; tersi şart değildir (s. 44).",
                "en": "Subalternation (ʿUmūm wa-Khuṣūṣ Muṭlaq): universal entails its subaltern particular, not conversely.",
            }
        else:
            rel = {
                "code": "UMUM_HUSUS_MIN_VECH",
                "tr": "Umûm ve Husûs Min-Vech / Dühûl Tahte't-Tezâdd (s. 44): I ve O bir arada doğru olabilir, ikisi birden yanlış olamaz.",
                "en": "Subcontrariety (Dukhūl taḥt al-Taḍādd / Min Wajh): I and O can both be true, cannot both be false.",
            }
        return {
            "form_a": fa,
            "form_b": fb,
            **rel,
            "citation": "Mantık Risâleleri (İçerik Analizi s. 44; Mîzânü'l-Ezhân s. 247)",
        }


# ---------------------------------------------------------------------------
# 4. 10 Case Studies from al-Ṣaḥāʾif al-Ilāhiyya & Mantık Risâleleri (Total -> 50)
# ---------------------------------------------------------------------------

SAHAIF_AND_RISALELER_CASES: dict[str, ClassicalCaseStudy] = {
    "samarqandi_wujub_wujud": ClassicalCaseStudy(
        id="samarqandi_wujub_wujud",
        category="kalam",
        title_tr="Semerkandî (Sahâif) — Vâcibü'l-Vücûd İspatı & Teselsülün İbtâli",
        title_en="Al-Samarqandī (Ṣaḥāʾif) — Necessary Being Proof & Refutation of Tasalsul",
        title_ar="استدلال السمرقندي على وجود الواجب وإبطال التسلسل (الصحائف ص ٣٠٦)",
        context_tr="es-Sahâifü'l-İlâhiyye (s. 141, 306): Mevcûdât ya zâtıyla vâcibdir ya da mümkinâttır; mümkinlerin devr ve teselsülü Burhân-ı Tatbîk ve Burhân-ı Esedd ile bâtıl olunca mutlaka Vâcib-i Bi-Zâtihî mevcûddur.",
        context_en="Al-Ṣaḥāʾif (pp. 141, 306): All finite chains of contingent existents require a non-contingent Necessary Cause outside the aggregate chain.",
        figure=1,
        subject="Silsile-i Mümkinât",
        middle="Mümtenîü't-Teselsül Hâdis",
        predicate="Vâcib İllete Muhtaç",
        minor_form="A",
        minor_modality="daruriyya_mutlaqa",
        major_form="A",
        major_modality="daruriyya_mutlaqa",
        minor_matter="nazariyyat",
        major_matter="evveliyat",
        causal_role="cause_reality_and_mind",
        equivocation_note_tr="Semerkandî, İbn Sînâcı zorunlu-feyz yerine ilâhî irâde ile tercih eden Vâcib'i ispat etmekte devr ve teselsülü birbirinden ayırır.",
        equivocation_note_en="Samarqandī preserves univocal causality across the whole contingent aggregate (Burhān al-Asadd).",
        modal_critique_points_tr=(
            "1. Şekl A+A (Zarûriyye + Zarûriyye) -> Mutlak Zarûrî netîce üretir.",
            "2. Sahâif s. 141: Sonsuz illet zincirine Burhân-ı Tatbîk uygulanarak fâil-i evvelin mecbûriyeti ispatlanır.",
        ),
        modal_critique_points_en=(
            "Figure 1 Barbara in Strict Necessity derives apodeictic external dependence on the Necessary Being.",
        ),
        modern_bridge_tr="Foundational Ontological Grounding (Metaphysical Foundationalism) ve sonsuz geri-gidiş (Regress) eleştirisi.",
        modern_bridge_en="Metaphysical Foundationalism vs. Infinite Causal Regress.",
        tags=("kalam", "sahaif", "samarqandi", "tasalsul", "daruriyya_mutlaqa"),
    ),
    "samarqandi_ziyadat_wujud": ClassicalCaseStudy(
        id="samarqandi_ziyadat_wujud",
        category="falsafa",
        title_tr="Semerkandî (Sahâif) — Vücûdun Mâhiyete Ziyâdeliği & İştirâk-ı Ma‘nevî",
        title_en="Al-Samarqandī (Ṣaḥāʾif) — Superaddition & Univocity of Existence",
        title_ar="زيادة الوجود على الماهيات واشتراكه المعنوي (الصحائف ص ٧٦–٧٨)",
        context_tr="es-Sahâifü'l-İlâhiyye (s. 76–78): İnsan mâhiyetini tasavvur edip dış dünyada mevcûd olup olmadığından şüphe edebilmemiz, vücûdun mâhiyetten zâid (haricî veya zihnî eklenti) olduğunu gösterir.",
        context_en="Al-Ṣaḥāʾif (pp. 76–78): Conceiving an essence while doubting its existence demonstrates that existence (wujūd) is distinct from quiddity (māhiyya).",
        figure=2,
        subject="Mâhiyet-i İmkâniyye",
        middle="Zihinde Şeksiz Tasavvur Olunan",
        predicate="Aynü'l-Vücûd",
        minor_form="A",
        minor_modality="daruriyya_mutlaqa",
        major_form="E",
        major_modality="wujudiyya_la_daruriyya",
        minor_matter="evveliyat",
        major_matter="musahedat",
        causal_role="sign_mind_only",
        equivocation_note_tr="Eş‘arîlerin 'vücûd ayn-ı mâhiyettir' itirâzına karşı Semerkandî lâ-zarûriyye (îcâb/selb farkı) üzerinden 2. Şekil kıyasını işletir.",
        equivocation_note_en="Challenges the Ashʿarī reduction of essence and existence via epistemic conceivability divergence.",
        modal_critique_points_tr=(
            "1. Şekl-i Sânî (A + E): Suğrâ Zâtî Zarûrî, Kübrâ Sâlibe-i Vücûdiyye-i Lâ-Zarûriyye ile Sâlibe-i Dâime/Mutlaka netîcesi test edilir.",
            "2. Vücûd mefhûmunun Vâcib ve Mümkin'de müşterek-i ma‘nevî olduğu savunulur.",
        ),
        modal_critique_points_en=(
            "Figure 2 Cesare separating quiddity from existence through asymmetric epistemic doubt.",
        ),
        modern_bridge_tr="Frege-Russell 'Existence is not a first-order predicate' ve Kripke a priori / a posteriori ayrımı.",
        modern_bridge_en="Existence vs. Essence: Avicennan-Samarqandī distinction next to Fregean quantification.",
        tags=("falsafa", "sahaif", "wujud", "mahiyya", "figure_2"),
    ),
    "samarqandi_tarjih_bila_murajjih": ClassicalCaseStudy(
        id="samarqandi_tarjih_bila_murajjih",
        category="kalam",
        title_tr="Semerkandî (Sahâif s. 152) — Tercîh Bilâ Müreccih vs. Muhtâr İrâde",
        title_en="Al-Samarqandī (Ṣaḥāʾif p. 152) — Tarjīḥ bi-lā Murajjiḥ & Free Agency",
        title_ar="امتناع الترجيح بلا مرجّح وإثبات الفاعل المختار (الصحائف ص ١٥٢)",
        context_tr="es-Sahâifü'l-İlâhiyye (s. 152, 318): İki tarafı eşit olan mümkin bir zâtın illetsiz tahakkuku muhâldir; ancak muhtâr fâ‘il kendi irâde sıfatıyla mütesâvî iki şıktan birini tahsîs edebilir.",
        context_en="Al-Ṣaḥāʾif (pp. 152, 318): A balanced contingent cannot tip itself without a determiner, yet a voluntary agent specifies by will.",
        figure=1,
        subject="Mütesâvî Mümkin",
        middle="İhtiyâc-ı Müreccihe Tâbi‘",
        predicate="İlletsiz Var Olmayan",
        minor_form="A",
        minor_modality="daruriyya_mutlaqa",
        major_form="A",
        major_modality="mashruta_amma",
        minor_matter="evveliyat",
        major_matter="nazariyyat",
        causal_role="cause_reality_and_mind",
        equivocation_note_tr="Filozofların 'mûcib bi'z-zât' zorunluluğu ile kelâmcıların 'fâ‘il-i muhtâr irâdesi' arasındaki 'sebep/müreccih' anlam farkına dikkat edilir.",
        equivocation_note_en="Separates necessitating mechanical cause from free voluntary specification.",
        modal_critique_points_tr=(
            "1. Meşrûta-i Âmme kübrâ ile netîce 'mümkin olduğu sürece zarûrî' (Meşrûta) sınırında kalır.",
            "2. Müreccih şartının zâtî değil irâdî olduğu tahkîki yapılır.",
        ),
        modal_critique_points_en=(
            "Mashrūṭa ʿĀmma keeps necessity conditional upon contingency, preserving voluntary divine choice.",
        ),
        modern_bridge_tr="Principle of Sufficient Reason (Leibniz PSR) ile Libertarian Free Will dengesi.",
        modern_bridge_en="Principle of Sufficient Reason (PSR) vs. Agent-Causal Free Will.",
        tags=("kalam", "sahaif", "tarjih", "mashruta_amma"),
    ),
    "samarqandi_ijtima_illatayn": ClassicalCaseStudy(
        id="samarqandi_ijtima_illatayn",
        category="falsafa",
        title_tr="Semerkandî (Sahâif s. 162) — Tek Mâlûlde İki Müstakil İllet İctimâı",
        title_en="Al-Samarqandī (Ṣaḥāʾif p. 162) — Impossibility of Causal Overdetermination",
        title_ar="امتناع اجتماع علّتين مستقلّتين على معلول شخصي واحد (ص ١٦٢)",
        context_tr="es-Sahâifü'l-İlâhiyye (s. 162): Bir şahsî mâlûlün üzerinde iki tam ve müstakil illetin birleşmesi, bir yandan mâlûlün her birinden ayrı ayrı müstağnî sayılması demek olup tenâkuza düşer.",
        context_en="Al-Ṣaḥāʾif (p. 162): Two independent complete causes cannot coincide on one singular effect without rendering each cause superfluous.",
        figure=2,
        subject="İki Müstakil Tam İllet",
        middle="Mâlûlü Müstağnî Kılan Şey",
        predicate="Bir Şeye Muhtaç Hakîkî İllet",
        minor_form="A",
        minor_modality="urfiyya_amma",
        major_form="E",
        major_modality="daruriyya_mutlaqa",
        minor_matter="nazariyyat",
        major_matter="evveliyat",
        causal_role="cause_reality_and_mind",
        equivocation_note_tr="'İllet-i tâmm' (tek başına yeterli sebep) ile 'şart/cüz-i illet' (beraber tesir eden ortak sebepler) karıştırılmamalıdır.",
        equivocation_note_en="Distinguishes complete independent causes (ʿilla tāmma) from joint partial conditions.",
        modal_critique_points_tr=(
            "1. Şekl 2 Camestres (A Örfiyye + E Zarûriyye): iki müstakil tam illetin bir tek mâlûlde içtimâ edemeyeceğini netîce verir.",
        ),
        modal_critique_points_en=(
            "Figure 2 rules out independent complete overdetermination via contradictory independence conditions.",
        ),
        modern_bridge_tr="Jaegwon Kim'in Causal Exclusion Argument'i ve felsefede Overdetermination problemi.",
        modern_bridge_en="Causal Exclusion Argument (Jaegwon Kim) and overdetermination metaphysics.",
        tags=("falsafa", "sahaif", "causation", "urfiyya_amma"),
    ),
    "samarqandi_ruyatullah": ClassicalCaseStudy(
        id="samarqandi_ruyatullah",
        category="kalam",
        title_tr="Semerkandî (Sahâif s. 360) — Ru'yetullah'ta Mukâbele Şartının Nakzı",
        title_en="Al-Samarqandī (Ṣaḥāʾif p. 360) — Critique of Directional Facing in Vision",
        title_ar="مسألة رؤية الله تعالى ودفع شرط المقابلة (الصحائف ص ٣٦٠)",
        context_tr="es-Sahâifü'l-İlâhiyye (s. 360–366): Mu‘tezile 'Görülen mutlaka cihet ve mukâbelede cisimdir' derken, Semerkandî mukâbele ve şu‘â‘ın cisimlere mahsûs âdetî şartlar olduğunu, görmek için aslî sebebin zâtî vücûd ve ilâhî halk olduğunu gösterir.",
        context_en="Al-Ṣaḥāʾif (pp. 360–366): Attacks the Muʿtazilī premise equating all possible vision with spatial facing; treats physical optics as contingent/habitual.",
        figure=1,
        subject="Ru'yet-i İlâhiyye",
        middle="Sırf Mevcûd ile Kâim İdrâk",
        predicate="Mümkin Aklen",
        minor_form="A",
        minor_modality="muntashira_mutlaqa",
        major_form="A",
        major_modality="mumkina_amma",
        minor_matter="nazariyyat",
        major_matter="nazariyyat",
        causal_role="unspecified",
        equivocation_note_tr="Mu‘tezilî 'ru'yet = mukâbeleli göz şuâı' tanımı ile Eş‘arî/Mâtürîdî 'ru'yet = idrâk-ı tâm' tanımı arasındaki lafzî ihtilâf çözümlenir.",
        equivocation_note_en="Separates optical bodily mechanics from general epistemic perceptual acquaintance.",
        modal_critique_points_tr=(
            "1. Şekl 1'de Suğrâ fi‘lî (Münteşire-i Mutlaka) + Kübrâ Mümkin-i Âmme -> Mümkin-i Âmme netîcesi verir.",
        ),
        modal_critique_points_en=(
            "Muntashira minor satisfies Figure 1 fiʿliyya requirement while preserving contingency in major.",
        ),
        modern_bridge_tr="Fizikalist algı kuramları vs. fenomenal/non-spatial bilinçli idrâk imkânı.",
        modern_bridge_en="Physicalist optical theories vs. non-spatial epistemic acquaintance.",
        tags=("kalam", "sahaif", "ruyatullah", "mumkina_amma"),
    ),
    "samarqandi_huduth_alam": ClassicalCaseStudy(
        id="samarqandi_huduth_alam",
        category="kalam",
        title_tr="Semerkandî (Sahâif s. 399) — Âlemin Hudûsu (Cisim ve Arazlar)",
        title_en="Al-Samarqandī (Ṣaḥāʾif p. 399) — Origination of the Cosmos (Ḥudūth)",
        title_ar="مسألة حدوث العالم وامتناع حوادث لا أول لها (الصحائف ص ٣٩٩)",
        context_tr="es-Sahâifü'l-İlâhiyye (s. 399–416): Âlem hâdis arazlardan hâlî kalmaz; hâdislerden hâlî olmayan her cisim de sonradan meydana gelmiştir (hâdis).",
        context_en="Al-Ṣaḥāʾif (pp. 399–416): The cosmos is never devoid of originated accidents, hence must itself have an originated beginning.",
        figure=1,
        subject="Âlem (Cisimler)",
        middle="Hâdis Arazlardan Hâlî Olmayan",
        predicate="Hâdis (Başlangıçlı)",
        minor_form="A",
        minor_modality="daima_mutlaqa",
        major_form="A",
        major_modality="daruriyya_mutlaqa",
        minor_matter="musahedat",
        major_matter="nazariyyat",
        causal_role="cause_reality_and_mind",
        equivocation_note_tr="Filozofların 'kıdem-i nev‘î' (ferdleri hâdis ama türü kadîm) savunusuna karşı Semerkandî mütenâhî fertler zincirini tatbikle keser.",
        equivocation_note_en="Addresses the Falāsifa 'eternal sequence of originated tokens' objection via Burhān al-Taṭbīq.",
        modal_critique_points_tr=(
            "1. Dâime Suğrâ + Zarûriyye Kübrâ (Şekl 1) -> Dâime-i Mutlaka netîcesini doğurur; zarûrî netîce için suğrânın da zarûrîliği gerekir.",
        ),
        modal_critique_points_en=(
            "Dāʾima minor + Ḍarūriyya major in Figure 1 yields Dāʾima conclusion unless minor is strengthened.",
        ),
        modern_bridge_tr="Kalām Cosmological Argument (William Lane Craig) ve Hilbert Oteli / sonsuz geçmiş imkânsızlığı.",
        modern_bridge_en="Kalām Cosmological Argument and impossibility of an actual infinite past.",
        tags=("kalam", "sahaif", "huduth", "daima_mutlaqa"),
    ),
    "samarqandi_taklif_mala_yutaq": ClassicalCaseStudy(
        id="samarqandi_taklif_mala_yutaq",
        category="kalam",
        title_tr="Semerkandî (Sahâif s. 470) — Teklîf-i Mâ Lâ Yutâk & Güç Yeterliği",
        title_en="Al-Samarqandī (Ṣaḥāʾif p. 470) — Obligations & Capacity (Taklīf mā lā yuṭāq)",
        title_ar="التكليف بما لا يطاق والقدرة مع الفعل (الصحائف ص ٤٧٠)",
        context_tr="es-Sahâifü'l-İlâhiyye (s. 470): Aklen mümtenî olan (iki zıddı birleştirme gibi) şey teklif edilemez; âdeten gücü aşan şeyin ise hikmet ve kudret münâsebetiyle vukûu mümtenîdir/vâkî değildir.",
        context_en="Al-Ṣaḥāʾif (p. 470): Distinguishes logical impossibility (strictly uncommandable) from contingent lack of capacity at the instant of non-action.",
        figure=1,
        subject="Teklîf Edilen Fiil",
        middle="Vüs‘ât (Kudret) Şartına Bağlı",
        predicate="Mümkin-i Zâtî",
        minor_form="A",
        minor_modality="mashruta_khassa",
        major_form="A",
        major_modality="urfiyya_khassa",
        minor_matter="meshurat",
        major_matter="nazariyyat",
        causal_role="unspecified",
        equivocation_note_tr="'Kudret' lâfzının 'salâhiyyet kudreti (âletlerin selâmeti)' ve 'fiille berâber tevfîk kudreti' anlamları ayrılır.",
        equivocation_note_en="Disambiguates antecedent anatomical power from simultaneous divine enabling.",
        modal_critique_points_tr=(
            "1. İki hâssa öncül (Meşrûta-i Hâssa + Örfiyye-i Hâssa) Şekl 1'de vasıf kayıtlı ve lâ-devâmlı mürekkep netîce verir.",
        ),
        modal_critique_points_en=(
            "Wasfī conditional + conventional mixture tracks scope of 'ought implies can' precisely.",
        ),
        modern_bridge_tr="Deontik mantıkta 'Ought Implies Can' (Kantian moral obligation) aksiyomunun modal incelemesi.",
        modern_bridge_en="Deontic logic analysis of Kant's 'Ought implies Can'.",
        tags=("kalam", "sahaif", "taklif", "mashruta_khassa", "urfiyya_khassa"),
    ),
    "samarqandi_baqa_arad": ClassicalCaseStudy(
        id="samarqandi_baqa_arad",
        category="falsafa",
        title_tr="Semerkandî (Sahâif s. 247) — Arazın İki Zamanda Bâkî Kalmaması",
        title_en="Al-Samarqandī (Ṣaḥāʾif p. 247) — Non-Endurance of Accidents Across Instants",
        title_ar="مسألة بقاء العرض في زمانين متتاليين (الصحائف ص ٢٤٧)",
        context_tr="es-Sahâifü'l-İlâhiyye (s. 247–252): Klasik Eş‘arî tezi 'araz iki zamanda bâkî kalmaz' derken Semerkandî mücerred aklî burhânların arazın bekâsını bütünüyle nefyedemediğini tahkîk eder.",
        context_en="Al-Ṣaḥāʾif (pp. 247–252): Examines the Kalām thesis of atomic occasionalist recreation of accidents and audits whether necessity holds.",
        figure=3,
        subject="Renk ve Tat (Arazlar)",
        middle="Vakitli Sübûta Sâhip",
        predicate="Müteceddid (Yenilenen)",
        minor_form="I",
        minor_modality="waqtiyya",
        major_form="A",
        major_modality="muntashira",
        minor_matter="musahedat",
        major_matter="nazariyyat",
        causal_role="sign_mind_only",
        equivocation_note_tr="Hareket ve ses gibi 'gayr-ı kârrü'z-zât' (bölüm bölüm var olan) arazlar ile siyahlık gibi 'kârrü'z-zât' arazlar arasındaki fark gözetilir.",
        equivocation_note_en="Distinguishes successive process-accidents (motion, sound) from static qualities (color).",
        modal_critique_points_tr=(
            "1. Şekl 3'te Vaktiyye + Münteşire birleşimi yalnızca cüz’î (I) ve vakit/fiil kayıtlı netîce verir; küllî hükme çıkmaz.",
        ),
        modal_critique_points_en=(
            "Figure 3 yields only a particular time-bound conclusion, cautioning against over-universalizing temporal recreation.",
        ),
        modern_bridge_tr="Process Philosophy (Whitehead), Occasionalism ve dört-boyutçu Temporal Parts teorisi.",
        modern_bridge_en="Occasionalism, Process Ontology, and temporal parts / perdurantism.",
        tags=("falsafa", "sahaif", "arad", "waqtiyya", "muntashira"),
    ),
    "curcani_takrib_munazara": ClassicalCaseStudy(
        id="curcani_takrib_munazara",
        category="falsafa",
        title_tr="Cürcânî & Mîzânü'l-Ezhân — Takrîb ve Şekl-i Râbi‘ Sâlibe Şartı",
        title_en="Al-Jurjānī & Mīzān al-Adhhān — Takrīb & Figure 4 Negative Rule",
        title_ar="التقريب وشروط الشكل الرابع في رسائل المنطق (الدرة والميزان ص ٢٧٣)",
        context_tr="Mantık Risâleleri (Mîzânü'l-Ezhân s. 273; Velediyye): Bir kıyâsın sûreten ve ciheten netîce vermesi yetmez; netîcesi dâvâ edilen matlûbu birebir istilzâm etmiyorsa 'Takrîb' fâsid olur.",
        context_en="Mantık Risaleleri (Mīzān p. 273; Velediyye): Even a formally productive syllogism fails Takrīb if its deduced conclusion does not entail the claimed thesis.",
        figure=4,
        subject="Nefs-i Nâtıka",
        middle="Cism-i Mütehayyiz",
        predicate="Mütelâşî (Fânî)",
        minor_form="E",
        minor_modality="daima_mutlaqa",
        major_form="A",
        major_modality="urfiyya_khassa",
        minor_matter="nazariyyat",
        major_matter="evveliyat",
        causal_role="cause_reality_and_mind",
        equivocation_note_tr="Şekl 4'te müteahhirînin örfiyye-i hâssa / meşrûta-i hâssa in‘ikâsı ile kabul ettiği 8 darb bu vakada sınanır.",
        equivocation_note_en="Demonstrates Figure 4 Mutaʾakhkhirīn mood conditions via Special Conventional conversion.",
        modal_critique_points_tr=(
            "1. E (Dâime) + A (Örfiyye-i Hâssa) Şekl 4'te mezhep farkı (Kudemâ vs Müteahhirîn) üzerinden netîce gücünü ve Takrîb sıhhatini test eder.",
        ),
        modal_critique_points_en=(
            "Tests Takrīb alignment between derived Figure 4 modal conclusion and disputant's thesis.",
        ),
        modern_bridge_tr="Formal Argumentation Theory'de Proof-Goal Alignment ve Relevance Logic.",
        modern_bridge_en="Proof-goal alignment in formal argumentation and dialogical logic.",
        tags=("falsafa", "risaleler", "curcani", "takrib", "figure_4"),
    ),
    "curcani_cihet_vahdet": ClassicalCaseStudy(
        id="curcani_cihet_vahdet",
        category="modern_analytic",
        title_tr="Mîzânü'l-Ezhân (Temhîd s. 212) — Cihet-i Vahdet & İlimlerin Tasnîfi",
        title_en="Mīzān al-Adhhān (p. 212) — Subject Unity (Jihat al-Waḥda) in Formal Systems",
        title_ar="جهة الوحدة الذاتية والعرضية في ميزان الأذهان (ص ٢١٢)",
        context_tr="Mantık Risâleleri / Mîzânü'l-Ezhân (s. 212–220): İki bilim veya akîdeler arasındaki sınır yalnız konu nesnesi (mevzû) ile değil, konuya hangi haysiyetle (cihet-i vahdet) bakıldığı ile belirlenir.",
        context_en="Mīzān al-Adhhān (pp. 212–220): Formal sciences are individuated by unifying perspective (jihat al-waḥda), distinguishing pure syntax from semantic epistemology.",
        figure=4,
        subject="Mantık İlmi",
        middle="Ma‘lûmât-ı Tasavvuriyye ve Tasdîkiyye",
        predicate="Mîzân-ı Hata (Hata Ölçüsü)",
        minor_form="I",
        minor_modality="wujudiyya_la_daima",
        major_form="A",
        major_modality="waqtiyya_mutlaqa",
        minor_matter="nazariyyat",
        major_matter="fitriyyat",
        causal_role="unspecified",
        equivocation_note_tr="Mantığın konusu 'ma‘lûmât-ı tasavvuriyye ve tasdîkiyye bi-hasebi îsâlihâ ilâ'l-mechûl' kaydıyla psikolojiden ayrılır.",
        equivocation_note_en="Separates normative inferential validity (anti-psychologism) from descriptive cognitive psychology.",
        modal_critique_points_tr=(
            "1. Şekl 4 cüz’î öncüllü birleşme (Vücûdiyye-i Lâ-Dâime + Vaktiyye-i Mutlaka) ile anti-psikolojist sınır koşullarını sınar.",
        ),
        modal_critique_points_en=(
            "Evaluates normative logic demarcation against psychologism via modal scope.",
        ),
        modern_bridge_tr="Husserl / Frege Anti-Psikolojizmi (Normative vs. Descriptive Logic).",
        modern_bridge_en="Frege & Husserl's Anti-Psychologism and individuation of formal sciences.",
        tags=("modern_analytic", "risaleler", "curcani", "cihet_vahdet", "waqtiyya_mutlaqa"),
    ),
}
