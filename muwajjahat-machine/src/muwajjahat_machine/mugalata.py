"""Mugâlata (Sophistical Fallacy) Diagnostic Engine & Searchable Trilingual Logic Glossary.

Grounds classical Islamic fallacy classification (*Mughālaṭāt / Safsaṭa*) from:
- al-Taftāzānī's *Tahdhīb al-Manṭiq wa-l-Kalām*
- al-Khūnajī's *Kitāb al-Jumal* (Shamela #719)
- al-Kātibī's *al-Shamsiyya* & Gelenbevî's *Burhān*

Provides both structured syllogistic diagnosis (`diagnose_syllogism`) and
natural-language / Turkish-Arabic-English argument scanning (`diagnose_text`),
alongside a 36-term searchable Turkish–Arabic–English Classical Logic Glossary.
"""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass
from typing import Any

from .epistemology import BurhanAnalyzer, CausalRole, EpistemicMatter
from .modalities import MODALITIES, ModalityKind
from .parser import ArgumentParser
from .propositions import Form, Proposition, Term
from .syllogism import Figure, LogicSchool, QiyasEngine, Syllogism


def _norm_search(text: str) -> str:
    """Normalize Turkish/Arabic/Latin strings for accent-insensitive search."""
    s = unicodedata.normalize("NFKD", text).casefold()
    # Replace Turkish dotless i / diacritics cleanly
    s = s.replace("ı", "i").replace("ğ", "g").replace("ü", "u").replace("ş", "s").replace("ö", "o").replace("ç", "c")
    return "".join(ch for ch in s if not unicodedata.combining(ch))


@dataclass(frozen=True, slots=True)
class MugalataEntry:
    code: str
    family: str  # "lafzi" (verbal) or "manevi" (semantic / formal)
    tr: str
    ar: str
    en: str
    desc_tr: str
    desc_en: str
    example_tr: str
    example_en: str
    remedy_tr: str
    remedy_en: str
    source: str

    def as_dict(self) -> dict[str, Any]:
        return {
            "code": self.code,
            "family": self.family,
            "tr": self.tr,
            "ar": self.ar,
            "en": self.en,
            "desc_tr": self.desc_tr,
            "desc_en": self.desc_en,
            "example_tr": self.example_tr,
            "example_en": self.example_en,
            "remedy_tr": self.remedy_tr,
            "remedy_en": self.remedy_en,
            "source": self.source,
        }


MUGALATA_CATALOG: tuple[MugalataEntry, ...] = (
    MugalataEntry(
        code="ISHTIRAK_AL_LAFZ",
        family="lafzi",
        tr="İştirâk-ı Lafzî (Müşterek Lafız / Terim Kayması)",
        ar="الاشتراك اللفظي في الحد الأوسط",
        en="Equivocation (Ishtirāk al-Lafẓ)",
        desc_tr="Hadd-i evsatın suğrâ ve kübrâda lafzen aynı fakat ma‘nen farklı iki mânâda kullanılması; hakîkatte kıyâsta dört terim (erba‘a hudûd) oluşur.",
        desc_en="Using the middle term with identical spelling/sound but two distinct meanings across the minor and major premises, creating four terms.",
        example_tr="'Ayın ışığı geceleri görünür; ay otuz gündür; o halde otuz gün geceleri görünür.'",
        example_en="'Every pen is an enclosure; every writer uses a pen; therefore every writer uses an enclosure.'",
        remedy_tr="Hadd-i evsatın her iki öncülde aynı hakîkî veya mecâzî mânâda (tekrîr-i ma‘nevî) kullanıldığını tesbit ve tahdîd et.",
        remedy_en="Disambiguate the middle term so minor and major refer to the exact same concept.",
        source="Tehzîbü'l-Mantık (Mebhas-ı Mugâlatât); Burhân-ı Gelenbevî",
    ),
    MugalataEntry(
        code="SU_AL_TALIF",
        family="manevi",
        tr="Sû-i Te’lîf (Sûrî İntâc Şartlarının İhlâli)",
        ar="سوء التأليف (اختلال شرائط الإنتاج الصوري)",
        en="Formal Structural Invalidity (Sūʾ al-Taʾlīf)",
        desc_tr="Kıyâsın şekline mahsûs kemiyet, keyfiyet veya cihet şartlarının bozulması (meselâ iki sâlibeden veya iki cüz’iyyeden netîce çıkarmak yahut 1. Şekilde kübrânın cüz’iyye olması).",
        desc_en="Violating the formal conditions of productivity for the figure (e.g., two negative premises, two particulars, undistributed middle, or illicit mood).",
        example_tr="'Her insan canlıdır; bazı canlılar uçandır; o halde her insan uçandır.' (1. Şekilde kübrâ küllî değil!)",
        example_en="'Every human is animal; some animals fly; therefore every human flies.' (Figure 1 major is particular.)",
        remedy_tr="İlgili şeklin Şart-ı Evvel ve Şart-ı Sânîsini (kemiyet/keyfiyet) kontrol et ve öncülü küllîleştir veya şekli dönüştür.",
        remedy_en="Restore the figure's formal quantity/quality conditions or apply immediate conversion to another figure.",
        source="Kitâbü'l-Cümel (Shamela 719); er-Risâletü'ş-Şemsiyye",
    ),
    MugalataEntry(
        code="IKHTILAL_AL_JIHA",
        family="manevi",
        tr="İhtilâl-i Cihet (Kip / Müveccehât Kayması)",
        ar="اختلال الجهة (تعدي النتيجة عن جهة مقدماتها)",
        en="Modal Shift / Illicit Modality Upgrade",
        desc_tr="Öncüllerin cihet şartı (ör. kübrânın fi‘liyye olması veya imkânın imkânla birleşmesi) ihlâl edilerek daha zayıf öncüllerden zarûret yahut devâm netîcesi çıkarılması.",
        desc_en="Claiming a stronger modal conclusion (e.g., Necessity or Perpetuity) than the premises warrant, or violating the figure's modal condition.",
        example_tr="'Her insan bil-fiil kâtiptir; her kâtip bil-imkân uyur; o halde her insan zorunlu olarak uyur.'",
        example_en="'Every human actually writes; every writer possibly sleeps; therefore every human necessarily sleeps.'",
        remedy_tr="Müveccehât ihtilât kurallarına göre 1. Şekilde kübrânın fi‘liyyetini veya 2. Şekilde sâlibe cihetini düzelt; netîcenin cihetini öncüllerin elverdiği dereceye indir.",
        remedy_en="Downgrade the conclusion modality to match what the modal mixing rules actually entail, or strengthen the required premise.",
        source="Burhân-ı Gelenbevî (Müveccehât); Tahrîrü'l-Kavâid",
    ),
    MugalataEntry(
        code="MUGHALATAT_AL_WAQT_WA_AL_SIFA",
        family="manevi",
        tr="Vasıf veya Vakit Kaydını Düşürme (Meşrûta/Vaktiyye Yanılgısı)",
        ar="إسقاط قيد الوصف أو الوقت",
        en="Fallacy of Dropping Vasfī / Waqtī Conditions",
        desc_tr="Mevzûnun sıfatıyla kayıtlı (meşrûta/örfiyye) veya belirli bir vakte bağlı (vaktiyye/münteşire) hükmü sanki mutlak dâimî yahut zâtî zarûrî imiş gibi aksine veya netîceye taşımak.",
        desc_en="Treating a predicate conditional on subject-description (mashrūṭa/ʿurfiyya) or time (waqtiyya) as an unconditional absolute necessity or perpetuity.",
        example_tr="'Her yazan kimse yazdığı sürece parmaklarını oynatır; o halde her yazan dâimâ parmaklarını oynatır.'",
        example_en="'Every writer necessarily moves fingers while writing; therefore every writer perpetually moves fingers.'",
        remedy_tr="Vasfa bağlı zarûrette (Meşrûta/Örfiyye) 'mâ-dâme el-vasf' kaydını muhâfaza et; küllî-sâlibe örfiyye-i hâssanın ancak hîniyye olarak aksedebileceğini gözet.",
        remedy_en="Preserve the 'so long as described' or temporal qualifier when forming converses or syllogistic conclusions.",
        source="er-Risâletü'ş-Şemsiyye (Tenâkuz ve Aks-i Müstevî); Tehzîbü'l-Mantık",
    ),
    MugalataEntry(
        code="MUSADARA_ALA_AL_MATLUB",
        family="manevi",
        tr="Müsâdere ale'l-Matlûb (Döngüsel İstidlâl / Kısır Döngü)",
        ar="المصادرة على المطلوب",
        en="Begging the Question (Petitio Principii)",
        desc_tr="İspat edilmek istenen netîcenin, lafzen veya ma‘nen öncüllerden biriyle aynı ya da netîcenin bilinmesine muhtaç bir öncüle dayalı olması (devr-i istidlâlî).",
        desc_en="Assuming the very conclusion (explicitly or through a synonym) as a premise to prove itself.",
        example_tr="'Her ruh ölümsüzdür; çünkü her nefs bâkîdir; o halde her ruh ölümsüzdür.'",
        example_en="'Every soul is immortal because every soul is undying; therefore every soul is immortal.'",
        remedy_tr="Matlûbdan epistemolojik olarak daha önce bilinen (akdem) evvelî veya yakînî bir hadd-i evsat bul.",
        remedy_en="Replace the circular premise with an epistemically prior middle term independent of the conclusion.",
        source="Burhân-ı Gelenbevî (Kısım-ı Burhân); Kitâbü'l-Cümel",
    ),
    MugalataEntry(
        code="IHAAM_AL_AKS",
        family="manevi",
        tr="Îhâm-ı Aks (Bâtıl Aks / Tâlînin İspâtı Yanılgısı)",
        ar="إيهام العكس",
        en="Illusory Conversion / Affirming the Consequent",
        desc_tr="Mûcebe-i külliyyenin külliyye olarak döndürülmesi (Her A B'dir -> Her B A'dır) yahut şartiyye-i muttasılada tâlînin aynını istisnâ edip mukaddemin aynını netîce sanma.",
        desc_en="Illicitly converting a universal affirmative simply ('All A are B' -> 'All B are A') or affirming the consequent in a conditional syllogism.",
        example_tr="'Yağmur yağarsa yer ıslanır; yer ıslanmıştır; o halde mutlaka yağmur yağmıştır.'",
        example_en="'If it rains, the ground is wet; the ground is wet; therefore it rained.'",
        remedy_tr="Mûcebe-i külliyyenin aks-i müstevîsi cüz’iyyedir; muttasıla istisnâsında ancak mukaddemin aynı (vaz‘-ı mukaddem) veya tâlînin nakîzi (ref‘-i tâlî) netîce verir.",
        remedy_en="Remember that universal affirmative converts only to particular affirmative, and only affirming antecedent or denying consequent is valid.",
        source="Tehzîbü'l-Mantık (Şartiyyât ve Mugâlatât); Cümel",
    ),
    MugalataEntry(
        code="SU_I_ITIBAR_EL_HAML",
        family="manevi",
        tr="Sû-i İ‘tibârü'l-Haml (Ma‘dûle ile Sâlibeyi Karıştırma)",
        ar="سوء اعتبار الحمل (الخلط بين السالبة المحصلة والموجبة المعدولة)",
        en="Conflating Negative Muḥaṣṣala with Affirmative Maʿdūla",
        desc_tr="Boş mevzûlarda (ör. Ankâ kuşu) varlık şartı gerektiren mûcebe-i ma‘dûle ('Ankâ görmeyendir') ile mevzûsuz da doğru olan sâlibe-i muhassalayı ('Ankâ gören değildir') özdeş saymak.",
        desc_en="Equating affirmative metathetic propositions ('Ankā is non-seeing', false if Ankā does not exist) with negative simple ones ('Ankā is not seeing', true on empty subject).",
        example_tr="'Ankâ kördür (görmeyendir); her görmeyen canlı eksik duyuludur; o halde Ankâ mevcut bir eksik duyulu canlıdır.'",
        example_en="'The phoenix is non-seeing; therefore the phoenix exists as a blind being.'",
        remedy_tr="Hâricî, hakîkî ve zihnî vücûd îtibârlarını ayır; mûcebede mevzûnun varlığını şart koş.",
        remedy_en="Apply the Maʿdūla empty-subject rule (Tehzîb p. 8; Cümel p. 1–2) distinguishing Khārijiyya vs. Dhihniyya existence.",
        source="Kitâbü'l-Cümel (Shamela 719, s. 1–2); Tehzîbü'l-Mantık (s. 8)",
    ),
    MugalataEntry(
        code="AKHDH_MA_BI_AL_ARAD",
        family="manevi",
        tr="Ahzü mâ bi'l-Araz Mekân-ı mâ bi'z-Zât (Arazîyi Zâtî Sanma)",
        ar="أخذ ما بالعرض مكان ما بالذات",
        en="Fallacy of Accident (Conflating Accidental with Essential)",
        desc_tr="Bir şey hakkında yalnızca ârızî bir bakımdan doğru olan hükmü onun zâtına veya her hâline mutlak surette yüklemek.",
        desc_en="Treating an accidental attribute or qualifier as if it belonged essentially and unconditionally to the subject.",
        example_tr="'Hekim mâlûmdur ve bu hasta yarın iyileşecek şeydir; fakat hekim yarın değil, tedaviye dairdir.'",
        example_en="'Medicine cures sickness; toxic substances can be used in medicine; therefore toxic substances are healthy.'",
        remedy_tr="Zâtî haml ile arazî hamli ve haysiyet kayıtlarını ('bi-mâ hüve') birbirinden ayır.",
        remedy_en="Separate essential predication (bi-dhātihī) from accidental qualification (bi-l-ʿaraḍ).",
        source="Burhân-ı Gelenbevî; Şifâ-yı İbn Sînâ (Sofistika)",
    ),
    MugalataEntry(
        code="TARKIB_WA_TAFSIL",
        family="lafzi",
        tr="Terkîb ve Tafsîl Mugâlatası (Bölme / Birleştirme Hatası)",
        ar="مغالطة التركيب والتفصيل",
        en="Fallacy of Composition and Division",
        desc_tr="Tek tek fertler hakkında geçerli (bi'l-infirâd) bir hükmü topluluğa (bi'l-ictimâ‘) yahut topluluğa âit hükmü her bir ferde kaydırmaksızın geçirmek.",
        desc_en="Illicitly transferring a predicate from individual parts to the composite whole (composition) or from the whole to each part (division).",
        example_tr="'Beş hem tek hem çift parçadan oluşur: iki ve üç beştir; o halde iki ve üç ayrı ayrı beştir.'",
        example_en="'Every soldier in this unit can lift 80kg; therefore the unit can lift 80kg total only.'",
        remedy_tr="Hükmün 'küllü vâhid' (her bir fert) için mi yoksa 'mecmû‘' (toplam) için mi verildiğini sarâhaten belirt.",
        remedy_en="Specify whether quantification ranges distributively (kullu wāḥid) or collectively (bi-l-majmūʿ).",
        source="Tehzîbü'l-Mantık (Mebhas-ı Mugâlatât)",
    ),
    MugalataEntry(
        code="JAHIL_BI_AL_MUDDA",
        family="manevi",
        tr="Cehl bi'l-Müdde‘â (Müdde‘âdan Gaflet / Konu Saptırma)",
        ar="الجهل بالمدّعى (إساءة فهم المطلوب)",
        en="Ignoratio Elenchi (Missing the Point / Strawman)",
        desc_tr="İspat veya ibtâl edilmesi gereken asıl dâvâyı bırakıp ona benzeyen fakat kemiyet, keyfiyet veya cihette farklı başka bir kaziyyeyi ispatlamak.",
        desc_en="Proving or refuting a proposition distinct from the actual thesis at issue.",
        example_tr="'Kelâmcı âlemin hâdis olduğunu iddia eder; hasım ise sûretlerin kadîm olmadığını ispatlayıp dâvâyı çürüttüğünü sanır.'",
        example_en="Refuting an opponent's qualified thesis by attacking an unqualified extreme caricature.",
        remedy_tr="Münâzarada önce 'tahrîr-i mahall-i nizâ‘' yap ve netîceyi bire bir dâvâ ile eşleştir.",
        remedy_en="Verify exact formal identity between the proved conclusion and the claimant's thesis.",
        source="Âdâbü'l-Bahs ve'l-Münâzara; Gelenbevî",
    ),
    MugalataEntry(
        code="WAHM_MINTAQ",
        family="manevi",
        tr="Vehmî / Mevhûm Öncül Mugâlatası (Mevhûmâta Dayanma)",
        ar="الابتناء على الوهميات والجهليات",
        en="Sophistry via Estimative Illusions (Mevhūmāt)",
        desc_tr="Aklen mahsûsât dışındaki makûlâta uygulanamayan vehmî kuruntuları ('her varlık mutlaka mekândadır' gibi) yakînî öncül yerine koymak.",
        desc_en="Using estimative/sensory illusions ('everything existent must occupy space') as apodeictic axioms in metaphysics.",
        example_tr="'Her mevcut görülebilir veya mekân tutar; Allah mevcuttur; o halde Allah mekândadır.' (Nesefî / Cismiyyet kıyâsı kritiği)",
        example_en="'Every existent occupies spatial location; God exists; therefore God occupies space.'",
        remedy_tr="Öncülün maddesini Evveliyât / Nazariyyât seviyesine çıkar ya da mevhûm öncüle karşı 'men‘' (ispat talebi) yönelt.",
        remedy_en="Challenge the minor/major epistemic matter via Burhān/Munāẓara 'Manʿ' demand for demonstration.",
        source="Tehzîbü'l-Mantık (Sınâ‘ât-ı Hamse); Şerhu'l-Akâid",
    ),
    MugalataEntry(
        code="ISTIQRA_NAQIS",
        family="manevi",
        tr="İstikrâ-i Nâkısı Tâmm Sanma (Acele Genelleme)",
        ar="تعميم الاستقراء الناقص كأنّه يقيني تام",
        en="Hasty Generalization from Incomplete Induction",
        desc_tr="Cüz’î örneklerin tamamı taranmadan ve zâtî illet tesbit edilmeden yapılan istikrâ-i nâkısı küllî yakînî hüküm sanmak.",
        desc_en="Treating an incomplete enumeration of instances without causal verification as a universal apodeictic rule.",
        example_tr="'Gördüğüm bütün kuğular beyazdır; o halde her kuğu zorunlu olarak beyazdır.'",
        example_en="'Every swan I observed is white; therefore every swan is necessarily white.'",
        remedy_tr="İstikrâ-i nâkısın zannî netîce verdiğini kabûl et; yakîn için zâtî illet veya tâmm tarama ara.",
        remedy_en="Downgrade epistemic rank to Maznūnāt (probable opinion) or establish a causal middle term.",
        source="Kitâbü'l-Cümel (İstikrâ); Tehzîbü'l-Mantık (s. 96)",
    ),
    MugalataEntry(
        code="ADAD_ASBAB_KADHIBA",
        family="manevi",
        tr="İllet Olmayanı İllet Sayma (Birlikteliği Sebep Sanma)",
        ar="أخذ ما ليس بعلة كأنّه علة",
        en="False Cause (Maʿa Shayʾin Laysa bi-ʿIlla)",
        desc_tr="Sırf zamanca beraber bulunmayı veya önce gelmeyi hakîkî illiyet (devârân-ı hakîkî olmadan) yerine koymak.",
        desc_en="Inferring true causal necessity solely from temporal succession or unexamined co-occurrence.",
        example_tr="'Horoz güneşten önce öter; o halde horozun ötmesi güneşin doğmasının illetidir.'",
        example_en="'The rooster crows before sunrise; therefore crowing causes the sun to rise.'",
        remedy_tr="Tard ve aks testini (devarân vücûden ve ademen) müşterek üçüncü bir illet ihtimâline karşı kontrol et.",
        remedy_en="Apply Dawarān elimination and rule out hidden common causes before claiming causal demonstration.",
        source="Tehzîbü'l-Mantık (Hüccet ve İllet); İbn Sînâ",
    ),
    MugalataEntry(
        code="TAKHSIIS_BI_LA_MUKHASSIS",
        family="manevi",
        tr="Nâkıs Taksimi Hasrî Sanma (Sahte İkilem)",
        ar="اعتبار المنفصلة غير الحصرية مانعة خلوّ تامّة",
        en="False Dilemma (Incomplete Disjunction Treated as Exhaustive)",
        desc_tr="Üçüncü veya daha fazla ihtimâli mümkün olan bir durumu mâni‘atü'l-hulüv yahut hakîkî munfasıla sanıp diğer şıkkı zorlamak.",
        desc_en="Treating a non-exhaustive disjunction as if it were māniʿat al-khuluww or ḥaqīqiyya.",
        example_tr="'Bu varlık ya cisimdir ya da hiçtir; cisim olmadığına göre yok olmalıdır.'",
        example_en="'Either this entity is bodily or nothing at all; not bodily, hence nonexistent.'",
        remedy_tr="Sebr ü taksîmde taksîmin 'hâsır ve dâir beyne'n-nefy ve'l-isbât' olmasını şart koş.",
        remedy_en="Verify exhaustiveness (ḥaṣr / Sibr wa-Taqsīm) by inserting the missing disjuncts.",
        source="Kitâbü'l-Cümel (Munfasılât); Tehzîbü'l-Mantık (Sebr ü Taksîm)",
    ),
)

MUGALATA_BY_CODE: dict[str, MugalataEntry] = {e.code: e for e in MUGALATA_CATALOG}


class MugalataDetector:
    """Automated classical fallacy analyzer for Syllogisms and natural-language arguments."""

    def __init__(self) -> None:
        self._burhan = BurhanAnalyzer()
        self._parser = ArgumentParser()

    def get_catalog(self, family: str | None = None) -> list[dict[str, Any]]:
        if family in ("lafzi", "manevi"):
            return [e.as_dict() for e in MUGALATA_CATALOG if e.family == family]
        return [e.as_dict() for e in MUGALATA_CATALOG]

    def diagnose_syllogism(
        self,
        syl: Syllogism,
        *,
        equivocal_middle: bool = False,
        minor_matter: str | EpistemicMatter = EpistemicMatter.NAZARIYYAT,
        major_matter: str | EpistemicMatter = EpistemicMatter.EVVELIYAT,
        causal_role: str | CausalRole = CausalRole.UNSPECIFIED,
        school: str | LogicSchool = LogicSchool.SHAMSIYYA_GELENBEVI,
    ) -> dict[str, Any]:
        """Run combined formal (Ṣūrat) + epistemic (Mādda) fallacy diagnosis on a Syllogism."""
        q_eng = QiyasEngine(school=school)
        form_res = q_eng.evaluate(syl)
        burhan_res = self._burhan.evaluate(
            syl,
            minor_matter=minor_matter,
            major_matter=major_matter,
            causal_role=causal_role,
            equivocal_middle=equivocal_middle,
            school=school,
        )

        findings: list[dict[str, Any]] = []
        seen_codes: set[str] = set()

        def _add(code: str, detail_tr: str, detail_en: str, detail_ar: str = "", severity: str = "high") -> None:
            if code in seen_codes:
                return
            seen_codes.add(code)
            entry = MUGALATA_BY_CODE[code]
            findings.append({
                "code": entry.code,
                "family": entry.family,
                "severity": severity,
                "title_tr": entry.tr,
                "title_ar": entry.ar,
                "title_en": entry.en,
                "detail_tr": detail_tr,
                "detail_en": detail_en,
                "detail_ar": detail_ar or entry.desc_tr,
                "remedy_tr": entry.remedy_tr,
                "remedy_en": entry.remedy_en,
                "source": entry.source,
            })

        # 1. Material fallacies from BurhanAnalyzer
        for mf in burhan_res["material_fallacies"]:
            mcode = mf["code"]
            if mcode == "EQUIVOCATION":
                _add("ISHTIRAK_AL_LAFZ", mf["tr"], mf["en"], mf["ar"], "critical")
            elif mcode == "PETITIO_PRINCIPII":
                _add("MUSADARA_ALA_AL_MATLUB", mf["tr"], mf["en"], mf["ar"], "critical")
            elif mcode == "FALSE_MATTER":
                _add("WAHM_MINTAQ", mf["tr"], mf["en"], mf["ar"], "high")

        # 2. Formal / modal sterility
        if not form_res.is_productive:
            fcode = (form_res.fallacy_code or "").upper()
            if "ACTUAL" in fcode or "MOD" in fcode or "JIHA" in fcode or "CIRCULAR" in fcode:
                _add(
                    "IKHTILAL_AL_JIHA",
                    form_res.failure_reason_tr or "Öncüllerin cihet şartı sağlanmadığı için netîce çıkmaz.",
                    form_res.failure_reason_en or "Modal productivity condition failed.",
                    form_res.failure_reason_ar,
                    "high",
                )
            else:
                _add(
                    "SU_AL_TALIF",
                    form_res.failure_reason_tr or "Kıyâsın şekil ve darba âit sûrî şartları bozulmuştur.",
                    form_res.failure_reason_en or "Formal syllogistic conditions violated.",
                    form_res.failure_reason_ar,
                    "high",
                )

        # 3. Advisory warning for Wasfī/Waqtī loss risk even when valid
        if form_res.is_productive and form_res.conclusion is not None:
            cm = form_res.conclusion.modality
            if (
                syl.minor.modality.id in ("mashruta_khassa", "urfiyya_khassa", "waqtiyya", "muntashira")
                or syl.major.modality.id in ("mashruta_khassa", "urfiyya_khassa", "waqtiyya", "muntashira")
            ) and cm.kind == ModalityKind.BASITA and cm.id in ("hiniyya_mutlaqa", "mutlaqa_amma", "hiniyya_la_daima"):
                _add(
                    "MUGHALATAT_AL_WAQT_WA_AL_SIFA",
                    f"Dikkat (Tenbîh): Öncüldeki vasıf/vakit kaydı netîcede '{cm.label.tr}' seviyesine gevşemiştir; netîceyi dâimî sanmak mugâlata doğurur.",
                    f"Advisory: Premise descriptive/temporal restriction dropped to '{cm.label.en}' in the conclusion; do not overstate perpetuity.",
                    severity="advisory",
                )

        repairs = q_eng.suggest_repairs(syl) if not form_res.is_productive else []
        has_error = any(f["severity"] != "advisory" for f in findings)
        return {
            "has_fallacy": has_error,
            "verdict_tr": "MUGÂLATA / GEÇERSİZLİK TESBİT EDİLDİ" if has_error else "Sûrî ve Mâddî Açıdan Sâlim (Uyarı Yok veya Yalnız Tenbîh Var)",
            "verdict_en": "FALLACY / INVALIDITY DETECTED" if has_error else "Sound under checked formal & epistemic constraints",
            "findings": findings,
            "formal_result": form_res.as_dict(),
            "burhan_analysis": burhan_res,
            "repairs": repairs,
        }

    def diagnose_text(
        self,
        text: str,
        *,
        school: str | LogicSchool = LogicSchool.SHAMSIYYA_GELENBEVI,
    ) -> dict[str, Any]:
        """Scan free-form Turkish, Arabic, or English argument text for formal & verbal fallacies."""
        raw = text.strip()
        if not raw:
            raise ValueError("Boş metin teşhis edilemez.")

        findings: list[dict[str, Any]] = []
        seen_codes: set[str] = set()

        def _add(code: str, detail_tr: str, detail_en: str, severity: str = "high") -> None:
            if code in seen_codes:
                return
            seen_codes.add(code)
            entry = MUGALATA_BY_CODE[code]
            findings.append({
                "code": entry.code,
                "family": entry.family,
                "severity": severity,
                "title_tr": entry.tr,
                "title_ar": entry.ar,
                "title_en": entry.en,
                "detail_tr": detail_tr,
                "detail_en": detail_en,
                "detail_ar": entry.desc_tr,
                "remedy_tr": entry.remedy_tr,
                "remedy_en": entry.remedy_en,
                "source": entry.source,
            })

        norm = _norm_search(raw)

        # Heuristic verbal / epistemological cues in Turkish & English
        if any(tok in norm for tok in ("anka", "phoenix", "unicorn", "mevcut olmayan")):
            if any(tok in norm for tok in ("görmeyen", "gormeyen", "kor", "blind", "non-", "-olmayan", "degildir")) is False or "kordur" in norm or "gormeyendir" in norm or "non-" in norm:
                _add(
                    "SU_I_ITIBAR_EL_HAML",
                    "Boş veya hayâlî mevzûda ('Ankâ' / 'mevcut olmayan') mûcebe-i ma‘dûle ile sâlibe-i muhassala karıştırılmış olabilir.",
                    "Empty-subject entity detected: verify Maʿdūla affirmative vs. Muḥaṣṣala negative distinction (Khārijiyya rule).",
                    severity="high",
                )

        if any(tok in norm for tok in ("gordugum butun", "gordugumuz butun", "every observed", "all observed", "simdiye kadar")):
            _add(
                "ISTIQRA_NAQIS",
                "Sınırlı gözleme ('gördüğüm bütün ...') dayanarak küllî zarûret hükmü verilmesi İstikrâ-i Nâkıs mugâlatasıdır.",
                "Generalizing universally from finite observed instances constitutes Incomplete Induction fallacy.",
                severity="high",
            )

        if any(tok in norm for tok in ("farkli anlam", "iki anlam", "equivoc", "baska anlamda")):
            _add(
                "ISHTIRAK_AL_LAFZ",
                "Metin içinde lafzın birden fazla mânâda kullanıldığına dâir emâre var (İştirâk-ı Lafzî).",
                "Possible equivocation across meanings detected in text.",
                severity="high",
            )

        if any(tok in norm for tok in ("hep birlikte", "tek tek", "toplami", "mecmuu", "parcalari")):
            _add(
                "TARKIB_WA_TAFSIL",
                "Küllî hükmün fertlere (bi'l-infirâd) veya toplama (bi'l-ictimâ‘) yüklenişinde terkîb/tafsîl kaymasına dikkat edilmeli.",
                "Possible Composition/Division shift between parts and collective whole.",
                severity="medium",
            )

        parsed_analysis: dict[str, Any] | None = None
        parse_error: str | None = None

        # Check explicit conclusion claims ("o halde ..." / "therefore ...") against formal derivation
        lines = [ln.strip() for ln in re.split(r"[\n;\.]+", raw) if ln.strip()]
        claimed_conclusion: Proposition | None = None
        if len(lines) >= 3:
            m_c = re.match(
                r"^(?:therefore|thus|so|o\s+halde|öyleyse|oyleyse|demek\s+ki|dolayısıyla|dolayisiyla|netice|إذن|فالنتيجة)\s*[:,-]?\s*(.+)$",
                lines[-1],
                flags=re.IGNORECASE,
            )
            if m_c:
                try:
                    claimed_conclusion = self._parser.parse_proposition(m_c.group(1))
                except Exception:
                    claimed_conclusion = None

        try:
            parsed_analysis = self._parser.analyze_text(raw, school=school)
        except Exception as exc:
            parse_error = str(exc)

        if parsed_analysis and parsed_analysis.get("mode") == "syllogism":
            def _to_term(val: Any) -> Term:
                if isinstance(val, dict):
                    return Term(name=str(val["name"]), negated=bool(val.get("negated", False)))
                return Term(str(val))

            pm1 = parsed_analysis["parsed_premises"][0]
            pm2 = parsed_analysis["parsed_premises"][1]
            p_minor = Proposition.make(
                _to_term(pm1["subject"]),
                _to_term(pm1["predicate"]),
                Form(pm1["form"]),
                pm1["modality"]["id"] if isinstance(pm1["modality"], dict) else pm1["modality"],
            )
            p_major = Proposition.make(
                _to_term(pm2["subject"]),
                _to_term(pm2["predicate"]),
                Form(pm2["form"]),
                pm2["modality"]["id"] if isinstance(pm2["modality"], dict) else pm2["modality"],
            )
            # Re-derive figure cleanly using existing syllogism evaluation
            fig = Figure(parsed_analysis["figure"])
            syl = Syllogism(fig, p_minor, p_major)
            syl_diag = self.diagnose_syllogism(syl, school=school)
            for f in syl_diag["findings"]:
                if f["code"] not in seen_codes:
                    seen_codes.add(f["code"])
                    findings.append(f)

            # Check if user's stated conclusion overreaches or contradicts the deduced conclusion
            derived_dict = parsed_analysis.get("conclusion")
            if claimed_conclusion is not None:
                if derived_dict is None:
                    _add(
                        "SU_AL_TALIF",
                        f"Metindeki kıyâs sûreten akîmdir; buna rağmen '{claimed_conclusion.render('tr')}' netîcesi iddia edilmiştir.",
                        f"Syllogism is formally sterile, yet claims conclusion '{claimed_conclusion.render('en')}'.",
                        severity="critical",
                    )
                else:
                    derived_form = Form(derived_dict["form"])
                    derived_mod = derived_dict["modality"]["id"] if isinstance(derived_dict["modality"], dict) else derived_dict["modality"]
                    if claimed_conclusion.form != derived_form:
                        _add(
                            "IHAAM_AL_AKS",
                            f"İddia edilen netîce şekli ({claimed_conclusion.form.value}) çıkan gerçek netîceyle ({derived_form.value}) uyuşmuyor (kemiyet/keyfiyet taşması).",
                            f"Claimed conclusion form ({claimed_conclusion.form.value}) diverges from derived form ({derived_form.value}).",
                            severity="high",
                        )
                    elif claimed_conclusion.modality.id != derived_mod:
                        # Check whether claimed modality is stronger/strictly different (e.g. Zaruriyye vs Mutlaqa/Hiniyya)
                        if claimed_conclusion.modality.id in ("daruriyya_mutlaqa", "daima_mutlaqa") and derived_mod not in ("daruriyya_mutlaqa", "daima_mutlaqa"):
                            _add(
                                "IKHTILAL_AL_JIHA",
                                f"Cihet Kayması: Gerçek netîce '{MODALITIES[derived_mod].label.tr}' iken metinde '{claimed_conclusion.modality.label.tr}' iddia edilmiştir.",
                                f"Modal Shift: Premises only yield '{MODALITIES[derived_mod].label.en}', not '{claimed_conclusion.modality.label.en}'.",
                                severity="critical",
                            )
                        elif MODALITIES[derived_mod].kind == ModalityKind.MURAKKABA or derived_mod in ("mashruta_khassa", "urfiyya_khassa", "waqtiyya"):
                            _add(
                                "MUGHALATAT_AL_WAQT_WA_AL_SIFA",
                                f"Vasıf/Vakit Kayması: Öncüllerin vasıf/vakit kaydı ('{MODALITIES[derived_mod].label.tr}') netîcede korunmamıştır.",
                                f"Condition dropped: '{MODALITIES[derived_mod].label.en}' was overstated as '{claimed_conclusion.modality.label.en}'.",
                                severity="high",
                            )
        elif parse_error and "middle term" in parse_error.lower():
            _add(
                "ISHTIRAK_AL_LAFZ",
                "İki öncül arasında ortak bir Hadd-i Evsat bulunamadı (Erba‘a Hudûd / Dört Terim hatâsı — lâfzî veya terimsel kopukluk).",
                "No shared middle term detected between the two premises (Fallacy of Four Terms).",
                severity="critical",
            )

        has_error = any(f["severity"] != "advisory" for f in findings)
        return {
            "input_text": raw,
            "has_fallacy": has_error,
            "finding_count": len(findings),
            "findings": findings,
            "parsed_analysis": parsed_analysis,
            "parse_error": parse_error,
            "verdict_tr": f"{len(findings)} adet mugâlata / uyarı tesbit edildi." if findings else "Metinde belirgin bir mugâlata tesbit edilmedi.",
            "verdict_en": f"Detected {len(findings)} fallacy / advisory item(s)." if findings else "No salient fallacy detected in text.",
        }


# ---------------------------------------------------------------------------
# Searchable Trilingual Classical Logic Glossary (36 Terms)
# ---------------------------------------------------------------------------

LOGIC_GLOSSARY: tuple[dict[str, str], ...] = (
    {
        "id": "tasavvur",
        "category": "temel",
        "tr": "Tasavvur",
        "ar": "التصوّر",
        "en": "Conception",
        "definition_tr": "Zihnin hüküm vermeksizin bir mânâyı (müfred veya nisbet-i gayr-ı tâmme olarak) kavraması; tanım (kavl-i şârih) ile elde edilir.",
        "definition_en": "Apprehension of a single essence or relation without asserting truth or falsity; attained via definition.",
        "source": "er-Risâletü'ş-Şemsiyye; Tehzîb",
    },
    {
        "id": "tasdik",
        "category": "temel",
        "tr": "Tasdîk",
        "ar": "التصديق",
        "en": "Assent / Judgment",
        "definition_tr": "İki şey arasındaki nisbetin hâricî vâkıaya mutâbık (îkâ‘) veya gayr-ı mutâbık (intizâ‘) olduğuna hükmetme; delîl (hüccet) ile elde edilir.",
        "definition_en": "Propositional judgment affirming or denying a nexus between subject and predicate; attained via argument (ḥujja).",
        "source": "er-Risâletü'ş-Şemsiyye; Tehzîb",
    },
    {
        "id": "delalet_mutabaka",
        "category": "temel",
        "tr": "Delâlet-i Mutâbaka",
        "ar": "دلالة المطابقة",
        "en": "Congruent Signification",
        "definition_tr": "Lafzın kendisi için vaz‘ olunduğu mânânın tamamına delâleti (ör. 'insan' lafzının 'hayvân-ı nâtık' bütününe delâleti).",
        "definition_en": "Word signifying the entirety of what it was coined for (e.g., 'human' -> 'rational animal').",
        "source": "Kitâbü'l-Cümel; Tehzîb",
    },
    {
        "id": "delalet_tadammun",
        "category": "temel",
        "tr": "Delâlet-i Tazammun",
        "ar": "دلالة التضمّن",
        "en": "Containmental Signification",
        "definition_tr": "Lafzın vaz‘ olunduğu mânânın dâhilî bir cüz’üne delâleti (ör. 'insan' lafzının yalnızca 'nâtık'a veya 'hayvân'a delâleti).",
        "definition_en": "Word signifying an internal constituent part of its full meaning.",
        "source": "Kitâbü'l-Cümel; Tehzîb",
    },
    {
        "id": "delalet_iltizam",
        "category": "temel",
        "tr": "Delâlet-i İltizâm",
        "ar": "دلالة الالتزام",
        "en": "Entailment Signification",
        "definition_tr": "Lafzın kendi mânâsının dışında kalan fakat zihnen ona lüzûm-ı beyyin ile bağlı olan lâzımına delâleti (ör. 'dört'ün 'çift'e delâleti).",
        "definition_en": "Word signifying an external necessary concomitant via immediate mental implication.",
        "source": "Kitâbü'l-Cümel; Tehzîb",
    },
    {
        "id": "kulliyat_hams",
        "category": "tasavvurat",
        "tr": "Külliyât-ı Hams (İsâgûcî)",
        "ar": "الكليّات الخمس",
        "en": "Five Predicables",
        "definition_tr": "Zâtî ve arazî beş küllî kavram: Cins, Nev‘, Fasıl, Hâssa ve Araz-ı Âmm.",
        "definition_en": "Genus, Species, Differentia, Proprium, and General Accident.",
        "source": "İsâgûcî; Tehzîb",
    },
    {
        "id": "hadd_tamm",
        "category": "tasavvurat",
        "tr": "Hadd-i Tâmm",
        "ar": "الحدّ التامّ",
        "en": "Complete Real Definition",
        "definition_tr": "Mâhiyetin yakînî cins ve yakînî faslından oluşan kâmil tanım (ör. İnsan: Hayvân-ı Nâtık).",
        "definition_en": "Essential definition composed of proximate genus and proximate differentia.",
        "source": "Tehzîbü'l-Mantık (Kavl-i Şârih)",
    },
    {
        "id": "kaziye_hamliyye",
        "category": "kazaya",
        "tr": "Kaziyye-i Hamliyye",
        "ar": "القضية الحملية",
        "en": "Categorical Proposition",
        "definition_tr": "İki tarafı müfred veya müfred hükmünde olup aralarında hüküm bağı bulunan kaziyye (Mevzû + Mahmûl + Râbıta).",
        "definition_en": "Proposition linking a subject and predicate term (S is/is not P).",
        "source": "er-Risâletü'ş-Şemsiyye",
    },
    {
        "id": "madula",
        "category": "kazaya",
        "tr": "Ma‘dûle Kaziyye",
        "ar": "القضية المعدولة",
        "en": "Metathetic / Infinite-Term Proposition",
        "definition_tr": "Selb edâtının mevzû veya mahmûlün cüz’ü kılındığı kaziyye ('Zeyd görmeyendir'). Boş mevzûda mûcebesi yanlıştır.",
        "definition_en": "Proposition where negation attaches to a term ('S is non-P'); its affirmative requires subject existence.",
        "source": "Kitâbü'l-Cümel (s. 1–2); Tehzîb (s. 8)",
    },
    {
        "id": "munharifa",
        "category": "kazaya",
        "tr": "Münharife Kaziyye",
        "ar": "القضية المنحرفة",
        "en": "Predicate-Quantified Proposition",
        "definition_tr": "Sûrun (küllîlik/cüz’îlik edâtının) mevzûya değil mahmûle bitiştiği kaziyye ('İnsan her hayvândır').",
        "definition_en": "Proposition whose quantifier attaches to the predicate rather than the subject.",
        "source": "Kitâbü'l-Cümel; Şemsiyye",
    },
    {
        "id": "cihet_madde",
        "category": "muwajjahat",
        "tr": "Cihet ve Mâdde",
        "ar": "الجهة والمادّة",
        "en": "Modality & Matter of Proposition",
        "definition_tr": "Mâdde mahmûlün mevzûya nisbetinin nefsü'l-emrdeki keyfiyeti (vücûb/imtinâ‘/imkân); Cihet ise bu keyfiyete delâlet eden lâfız ve kayıttır.",
        "definition_en": "Matter is the real-world modal status of predication; Modality (Jiha) is the explicit modal operator.",
        "source": "Tahrîrü'l-Kavâid; Burhân-ı Gelenbevî",
    },
    {
        "id": "daruriyya_mutlaqa",
        "category": "muwajjahat",
        "tr": "Zarûriyye-i Mutlaka",
        "ar": "الضرورية المطلقة",
        "en": "Absolute Necessity",
        "definition_tr": "Zât-ı mevzû mevcut olduğu sürece mahmûlün ondan ayrılmasının aklen imkânsız olduğu hüküm ('Her insan bil-zarûre canlıdır').",
        "definition_en": "Predicate holds necessarily for as long as the subject's essence exists.",
        "source": "Şemsiyye; Gelenbevî",
    },
    {
        "id": "daima_mutlaqa",
        "category": "muwajjahat",
        "tr": "Dâime-i Mutlaka",
        "ar": "الدائمة المطلقة",
        "en": "Absolute Perpetuity",
        "definition_tr": "Zât-ı mevzû mevcut olduğu bütün vakitlerde mahmûlün zarûret şartı olmaksızın fiilen ve dâimâ sübûtu/selbi.",
        "definition_en": "Predicate holds at all times the subject exists, without claiming metaphysical necessity.",
        "source": "Şemsiyye; Gelenbevî",
    },
    {
        "id": "mashruta_amma",
        "category": "muwajjahat",
        "tr": "Meşrûta-i Âmme",
        "ar": "المشروطة العامّة",
        "en": "General Conditional Necessity",
        "definition_tr": "Mevzûnun unvân/vasfı devam ettiği sürece mahmûlün zarûrî olduğu hüküm ('Her kâtip yazdığı sürece zarûreten parmak oynatır').",
        "definition_en": "Necessity conditioned on the persistence of the subject's qualifying description (bi-sharṭ al-waṣf).",
        "source": "Şemsiyye; Gelenbevî",
    },
    {
        "id": "mashruta_khassa",
        "category": "muwajjahat",
        "tr": "Meşrûta-i Hâssa",
        "ar": "المشروطة الخاصّة",
        "en": "Special Conditional Necessity",
        "definition_tr": "Meşrûta-i Âmme + 'lâ dâime bi-hasebi'z-zât' (vasfa göre zarûrî, fakat zât îtibâriyle dâimî değil).",
        "definition_en": "General conditional necessity combined with non-perpetuity according to the subject's essence.",
        "source": "Şemsiyye (Mürekkebât)",
    },
    {
        "id": "urfiyya_amma",
        "category": "muwajjahat",
        "tr": "Örfiyye-i Âmme",
        "ar": "العرفيّة العامّة",
        "en": "General Conventional Perpetuity",
        "definition_tr": "Mevzû vasfıyla muttasıf olduğu sürece mahmûlün dâimâ sâbit veya meslûb olması.",
        "definition_en": "Perpetuity conditioned on the subject retaining its qualifying description.",
        "source": "Şemsiyye; Tehzîb",
    },
    {
        "id": "urfiyya_khassa",
        "category": "muwajjahat",
        "tr": "Örfiyye-i Hâssa",
        "ar": "العرفيّة الخاصّة",
        "en": "Special Conventional Perpetuity",
        "definition_tr": "Örfiyye-i Âmme + 'lâ dâime bi-hasebi'z-zât'. Şemsiyye'de küllî sâlibesi ancak hîniyye-i lâ dâime olarak aksedebilir.",
        "definition_en": "Conventional perpetuity with non-perpetuity; its universal negative exhibits special conversion restrictions.",
        "source": "Şemsiyye; Gelenbevî",
    },
    {
        "id": "waqtiyya_muntashira",
        "category": "muwajjahat",
        "tr": "Vaktiyye ve Münteşire",
        "ar": "الوقتيّة والمنتشرة",
        "en": "Determinate & Indeterminate Time-Bound Necessity",
        "definition_tr": "Muayyen bir vakitte zarûret (Vaktiyye: ay tutulması) veya gayr-ı muayyen bir vakitte zarûret (Münteşire: teneffüs) + lâ devâm.",
        "definition_en": "Necessity bounded to a determinate time (Waqtiyya) or indeterminate time (Muntashira), coupled with non-perpetuity.",
        "source": "Şemsiyye; Tehzîb",
    },
    {
        "id": "mutlaqa_amma",
        "category": "muwajjahat",
        "tr": "Mutlaka-i Âmme",
        "ar": "المطلقة العامّة",
        "en": "General Absolute (Actual)",
        "definition_tr": "Nisbetin geçmiş, şimdiki veya gelecek üç zamandan birinde bil-fiil gerçekleştiğini bildiren en temel fi‘lî kaziyye.",
        "definition_en": "Asserts actual truth in at least one time (past, present, or future).",
        "source": "Şemsiyye; Gelenbevî",
    },
    {
        "id": "mumkina_amma_khassa",
        "category": "muwajjahat",
        "tr": "Mümkin-i Âmme ve Hâssa",
        "ar": "الممكنة العامّة والخاصّة",
        "en": "General & Special Possibility",
        "definition_tr": "Mümkin-i Âmme yalnız karşı tarafın zarûretini nefyeder; Mümkin-i Hâssa ise hem îcâb hem selb cihetinden zarûreti nefyeder.",
        "definition_en": "General possibility denies necessity of the opposite; special possibility denies necessity of both affirmation and negation.",
        "source": "Şemsiyye; Tehzîb",
    },
    {
        "id": "tanaqud",
        "category": "ahkam",
        "tr": "Tenâkuz (Çelişki)",
        "ar": "التناقض",
        "en": "Contradiction",
        "definition_tr": "İki kaziyyenin sekiz (veya İbn Sînâ'da üç) vahdet üzere keyfiyet ve cihette birbirinin tam nakîzi olup birinin doğruluğundan diğerinin yanlışlığı lâzım gelmesi.",
        "definition_en": "Opposition between two propositions across shared unities such that one is necessarily true and the other false.",
        "source": "Şemsiyye; Gelenbevî",
    },
    {
        "id": "aks_mustawi",
        "category": "ahkam",
        "tr": "Aks-i Müstevî (Düz Döndürme)",
        "ar": "العكس المستوي",
        "en": "Simple Conversion",
        "definition_tr": "Doğruluk ve keyfiyeti muhâfaza ederek mevzûyu mahmûl, mahmûlü mevzû yapma (Ör. Küllî Mûcebe Zarûriyye -> Cüz’î Mûcebe Hîniyye).",
        "definition_en": "Swapping subject and predicate while preserving truth and quality.",
        "source": "Şemsiyye; Gelenbevî",
    },
    {
        "id": "aks_naqid",
        "category": "ahkam",
        "tr": "Aks-i Nakîz",
        "ar": "عكس النقيض",
        "en": "Contraposition",
        "definition_tr": "Müteahhirîn mezhebinde keyfiyet korunarak ikinci tarafın nakîzi birinciye, birincinin aynı ikinciye konulur; Mütekaddimînde iki tarafın da nakîzi alınır.",
        "definition_en": "Contraposition replacing predicate/subject with contradictories according to Mutakaddimīn or Mutaʾakhkhirīn conventions.",
        "source": "Tahrîrü'l-Kavâid; Tehzîb",
    },
    {
        "id": "ashkal_arbaa",
        "category": "qiyas",
        "tr": "Eşkâl-i Erba‘a (Dört Şekil)",
        "ar": "الأشكال الأربعة",
        "en": "The Four Syllogistic Figures",
        "definition_tr": "Hadd-i evsatın konumuna göre 4 şekil: 1. Şekil (Suğrâda mahmûl, Kübrâda mevzû — en bedîhî), 2. (ikisinde mahmûl), 3. (ikisinde mevzû), 4. (Suğrâda mevzû, Kübrâda mahmûl).",
        "definition_en": "Four arrangements of the middle term M across minor (S) and major (P) premises.",
        "source": "Kitâbü'l-Cümel; Gelenbevî",
    },
    {
        "id": "ikhtilatat",
        "category": "qiyas",
        "tr": "İhtilâtât (Müveccehât Kıyâsı)",
        "ar": "الاختلاطات (قياس الموجّهات)",
        "en": "Modal Syllogistic Mixing",
        "definition_tr": "Farklı cihetlere sâhip suğrâ ve kübrâ öncüllerinin dört şekilde birleşip hangi netîce cihetini doğurduğunu belirleyen kurallar bütünü.",
        "definition_en": "Rules determining which conclusion modality follows from pairs of modal premises across Figures 1–4.",
        "source": "Burhân-ı Gelenbevî (Müveccehât); Tahrîr",
    },
    {
        "id": "burhan_iftirad",
        "category": "qiyas",
        "tr": "Burhân-ı İftirâd (Varsayım Yöntemi)",
        "ar": "برهان الافتراض",
        "en": "Ecthesis Proof",
        "definition_tr": "Cüz’î veya muayyen bir fert (Cîm) varsayarak 2., 3. veya 4. şekilleri yahut aks-i müstevîyi 1. Şekle ircâ ile ispat etme metodu.",
        "definition_en": "Proof by instantiating an existential witness (Jīm) to reduce complex figures or conversions to Figure 1.",
        "source": "Kitâbü'l-Cümel; Şemsiyye",
    },
    {
        "id": "qiyas_khulf",
        "category": "qiyas",
        "tr": "Kıyâs-ı Hulf (Olmayana Ergi)",
        "ar": "قياس الخُلف",
        "en": "Reductio ad Absurdum",
        "definition_tr": "Matlûbun nakîzini doğru varsayarak onu apaçık muhâl bir netîceye götürmek sûretiyle asıl matlûbu ispat etme yolu.",
        "definition_en": "Proving a target proposition by deriving an impossibility from its contradictory.",
        "source": "Tehzîb; Tahrîr",
    },
    {
        "id": "shartiyya_muttasila",
        "category": "shartiyyat",
        "tr": "Şartiyye-i Muttasıla",
        "ar": "الشرطية المتّصلة",
        "en": "Conjunctive Conditional Proposition",
        "definition_tr": "Bir kaziyyenin diğerine lüzûmen veya ittifâken bağlandığı şartlı hüküm ('Eğer A ise B vardır').",
        "definition_en": "Conditional ('If A then B'), classified as Luzūmiyya (causal/entailment) or Ittifāqiyya (coincidental).",
        "source": "Şemsiyye; Cümel",
    },
    {
        "id": "shartiyya_munfasila",
        "category": "shartiyyat",
        "tr": "Şartiyye-i Munfasıla",
        "ar": "الشرطية المنفصلة",
        "en": "Disjunctive Hypothetical Proposition",
        "definition_tr": "Üç nevi vardır: Hakîkiyye (hem cemi hem hulüv mümtenî), Mâni‘atü'l-Cem‘ (yalnız ikisi birden olamaz) ve Mâni‘atü'l-Hulüv (ikisi birden yok olamaz).",
        "definition_en": "Disjunction in 3 kinds: Haqīqiyya (exclusive), Māniʿat al-Jamʿ (incompatibility), Māniʿat al-Khuluww (exhaustive).",
        "source": "Şemsiyye; Cümel",
    },
    {
        "id": "burhan_limmi",
        "category": "sinaat",
        "tr": "Burhân-ı Limmî",
        "ar": "البرهان اللّمي",
        "en": "Demonstration of the Why (Propter Quid)",
        "definition_tr": "Hadd-i evsatın hem zihinde tasdîke hem hâricî vâkıada netîceye hakîkî illet olduğu en üstün burhân.",
        "definition_en": "Highest demonstration where the middle term is the real cause of the effect in both mind and reality.",
        "source": "Tehzîbü'l-Mantık (Sınâ‘ât); Burhân-ı Gelenbevî",
    },
    {
        "id": "burhan_inni",
        "category": "sinaat",
        "tr": "Burhân-ı İnnî",
        "ar": "البرهان الإنّي",
        "en": "Demonstration of the That (Quia)",
        "definition_tr": "Hadd-i evsatın yalnız zihinde netîceyi bilmeye sebep (mâlûlden illete istidlâl: 'Duman var -> Ateş var') olduğu burhân.",
        "definition_en": "Demonstration from effect or sign to cause (middle term causes epistemic assent only).",
        "source": "Tehzîb; Gelenbevî",
    },
    {
        "id": "yaqiniyyat",
        "category": "sinaat",
        "tr": "Yakîniyyât (6 Bedîhî + Nazariyyât)",
        "ar": "اليقينيات",
        "en": "Apodeictic Certain Premises",
        "definition_tr": "Burhânın maddesini teşkil eden yedi kısım: Evveliyât, Müşâhedât, Mücerrebât, Hadsiyyât, Mütevâtirât, Fıtriyyât ve bunlardan çıkan Nazariyyât.",
        "definition_en": "Certain foundations of Burhān: Axioms, Observations, Empirical Inductions, Intuitions, Mass Testimony, Natural Syllogisms, and Theorems.",
        "source": "Şemsiyye; Tehzîb",
    },
    {
        "id": "dawaran",
        "category": "istidlal",
        "tr": "Devarân (Tard ve Aks)",
        "ar": "الدوران وجوداً وعدماً",
        "en": "Concomitant Variation",
        "definition_tr": "Müessir sanılan vasıf var oldukça hükmün var olması (tard) ve yok oldukça yok olması (aks) ile illiyet emâresi tesbit etme.",
        "definition_en": "Identifying probable causal correlation via co-presence and co-absence across cases.",
        "source": "Tehzîb; Âdâbü'l-Bahs",
    },
    {
        "id": "sibr_taqsim",
        "category": "istidlal",
        "tr": "Sebr ü Taksîm",
        "ar": "السبر والتقسيم",
        "en": "Eliminative Disjunction",
        "definition_tr": "Muhtemel bütün şıkları hasredip mâni‘atü'l-hulüv kurduktan sonra fâsid olanları eleyerek hakîkî illeti veya hükmü ta‘yîn etme.",
        "definition_en": "Enumerating all exhaustive possibilities and eliminating all invalid candidates save one.",
        "source": "Tehzîbü'l-Mantık (s. 96)",
    },
    {
        "id": "mugalata_safsata",
        "category": "sinaat",
        "tr": "Mugâlata ve Safsata",
        "ar": "المغالطة والسفسطة",
        "en": "Sophistical Fallacy",
        "definition_tr": "Doğru sûrette fakat bozuk (mevhûm/cehlî) maddeden veya bozuk sûretten hakîkate aykırı netîce çıkarmak; hasım mugâlata kurarsa 'müşâğabe', hakîm kılığında kurarsa 'safsata' denir.",
        "definition_en": "Deceptive argument mimicking Burhān or Dialectic while violating either formal structure or epistemic matter.",
        "source": "Tehzîb (Sınâ‘ât-ı Hamse); Burhân-ı Gelenbevî",
    },
    {
        "id": "munazara_men",
        "category": "munazara",
        "tr": "Münâzara Vazîfeleri: Men‘, Nakz, Mu‘âraza",
        "ar": "وظائف المناظرة (المنع والنقض والمعارضة)",
        "en": "Dialectical Moves: Objection, Refutation, Counter-Proof",
        "definition_tr": "Sâilin muallelin delîline karşı üç silâhı: Men‘ (belirli bir öncüle delîl isteme), Nakz (delîlin netîcesini bozan şâhit/tahallüf gösterme), Mu‘âraza (aynı dâvânın nakîzini yeni delîlle ispatlama).",
        "definition_en": "Three formal respondent moves in Ādāb al-Baḥth: Manʿ (blocking a premise), Naqḍ (counter-example), and Muʿāraḍa (counter-demonstration).",
        "source": "Gelenbevî (Âdâbü'l-Münâzara)",
    },
    {
        "id": "zabt_vecihleri",
        "category": "istidlal",
        "tr": "Zabt Vecihleri (Vech-i Hasr / Hasr-ı Aklî)",
        "ar": "وجه الضبط والحصر العقلي",
        "en": "Exhaustive Rational Division (Zabt Vecihleri)",
        "definition_tr": "Bir konunun kısımlarını (ör. 15 müveccehe, 6 yakînî öncül, 4 şekil, 5 küllî) nefiy ve ispat arasında dâir ikili (tardîdî) ayrımlarla ne eksik ne fazla kalacak biçimde aklen kuşatma metodu.",
        "definition_en": "Proof of rational exhaustiveness showing via mutually exclusive, jointly exhaustive dichotomies why a classification admits neither omission nor redundancy.",
        "source": "Tahrîrü'l-Kavâid; Tehzîb; Burhân-ı Gelenbevî",
    },
)


def search_glossary(query: str = "", category: str | None = None) -> list[dict[str, Any]]:
    """Search the trilingual Turkish-Arabic-English classical logic glossary."""
    items = [
        item for item in LOGIC_GLOSSARY
        if not category or category == "all" or item["category"] == category
    ]
    q = _norm_search(query.strip())
    if not q:
        return [dict(item) for item in items]

    results: list[dict[str, Any]] = []
    for item in items:
        haystack = " ".join([
            item["id"],
            item["category"],
            item["tr"],
            item["ar"],
            item["en"],
            item["definition_tr"],
            item["definition_en"],
            item["source"],
        ])
        if q in _norm_search(haystack):
            results.append(dict(item))
    return results
