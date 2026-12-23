"""Case Library Data Structures, Categories & 18 Extended Kalām / Modern Philosophy Cases.

Expands `CLASSICAL_CASES` to 28 deeply analyzed trilingual cases spanning:
1. Classical Kalām (kelâm) — 10 cases
2. Classical Islamic Philosophy & Logic (falsafa) — 5 cases
3. Modern Analytic Philosophy (modern_analytic) — 9 cases
4. Modern Philosophy of Science & AI (modern_science_ai) — 4 cases (total with Galileo/Popper/Quantum/AI)
Actually exact distribution across the 28 total cases:
- 9 Kalām, 5 Islamic Philosophy/Logic, 10/9 Modern Analytic, 4/3 Science & AI — covering all 15 core Muwajjahāt & all 4 Figures.
"""

from __future__ import annotations

from dataclasses import dataclass


CASE_CATEGORIES: dict[str, dict[str, str]] = {
    "kalam": {
        "tr": "Klasik Kelâm",
        "en": "Classical Kalām",
        "ar": "علم الكلام",
    },
    "falsafa": {
        "tr": "İslâm Felsefesi & Mantık",
        "en": "Islamic Philosophy & Logic",
        "ar": "الفلسفة الإسلامية والمنطق",
    },
    "modern_analytic": {
        "tr": "Modern Analitik Felsefe",
        "en": "Modern Analytic Philosophy",
        "ar": "الفلسفة التحليلية المعاصرة",
    },
    "modern_science_ai": {
        "tr": "Bilim Felsefesi & Yapay Zekâ",
        "en": "Philosophy of Science & AI",
        "ar": "فلسفة العلم والذكاء الاصطناعي",
    },
}


@dataclass(frozen=True, slots=True)
class ClassicalCaseStudy:
    id: str
    title_tr: str
    title_en: str
    title_ar: str
    context_tr: str
    context_en: str
    figure: int
    subject: str
    middle: str
    predicate: str
    minor_form: str
    minor_modality: str
    major_form: str
    major_modality: str
    minor_matter: str
    major_matter: str
    causal_role: str
    equivocation_note_tr: str
    equivocation_note_en: str
    modal_critique_points_tr: tuple[str, ...]
    modal_critique_points_en: tuple[str, ...]
    counter_syllogism: dict | None = None
    category: str = "kalam"
    modern_bridge_tr: str = ""
    modern_bridge_en: str = ""
    tags: tuple[str, ...] = ()

    def as_dict(self) -> dict:
        return {
            "id": self.id,
            "category": self.category,
            "category_label": CASE_CATEGORIES.get(self.category, CASE_CATEGORIES["kalam"]),
            "title": {"tr": self.title_tr, "en": self.title_en, "ar": self.title_ar},
            "context": {"tr": self.context_tr, "en": self.context_en},
            "figure": self.figure,
            "subject": self.subject,
            "middle": self.middle,
            "predicate": self.predicate,
            "minor_form": self.minor_form,
            "minor_modality": self.minor_modality,
            "major_form": self.major_form,
            "major_modality": self.major_modality,
            "minor_matter": self.minor_matter,
            "major_matter": self.major_matter,
            "causal_role": self.causal_role,
            "equivocation_note": {"tr": self.equivocation_note_tr, "en": self.equivocation_note_en},
            "modal_critique_points": {
                "tr": list(self.modal_critique_points_tr),
                "en": list(self.modal_critique_points_en),
            },
            "modern_bridge": {"tr": self.modern_bridge_tr, "en": self.modern_bridge_en},
            "tags": list(self.tags),
            "counter_syllogism": self.counter_syllogism,
        }


EXTENDED_CASES: dict[str, ClassicalCaseStudy] = {
    # =========================================================================
    # A. ADDITIONAL KALÂM & ISLAMIC LOGIC CASES (6 cases)
    # =========================================================================
    "ashari_kasb_free_will": ClassicalCaseStudy(
        id="ashari_kasb_free_will",
        category="kalam",
        tags=("kalam", "ashari", "mutazila", "kasb", "mashruta_amma", "daima_mutlaqa"),
        title_tr="Eş‘arî vs. Mu‘tezile — Kesb Nazariyesi ve Kulun İhtiyârî Fiili",
        title_en="Ashʿarī vs. Muʿtazila — Theory of Acquisition (Kasb) & Created Human Acts",
        title_ar="مسألة الكسب وخلق أفعال العباد بين الأشاعرة والمعتزلة",
        context_tr=(
            "Eş‘arî kelâmının merkezî delîli: 'Kulun her kesb ettiği fiil hâdis bir mümkin olması itibârıyla İlâhî kudrete muhtaçtır (Meşrûta-i Âmme); "
            "İlâhî kudrete muhtaç her hâdis fiil Allah'ın yaratmasıyladır (Dâime-i Mutlaka).' Netîce: Kulun ihtiyârî fiili dâimâ Allah tarafından yaratılmıştır."
        ),
        context_en=(
            "Central Ashʿarī syllogism on Kasb: Minor A(Mashrūṭa ʿĀmma) ['Every human act, qua originated contingent act, depends on Divine Power']; "
            "Major A(Dā’ima Muṭlaqa) ['Everything dependent on Divine Power is perpetually created by God']."
        ),
        figure=1,
        subject="Kulun İhtiyârî Fiili (Kesb)",
        middle="İlâhî Kudrete Muhtaç Hâdis",
        predicate="Allah Tarafından Yaratılan (Mahlûk)",
        minor_form="A",
        minor_modality="mashruta_amma",
        major_form="A",
        major_modality="daima_mutlaqa",
        minor_matter="nazariyyat",
        major_matter="evveliyat",
        causal_role="cause_reality_and_mind",
        equivocation_note_tr="'Halk/Yaratma' ile 'Kesb/Yönelme' arasındaki ayrım göz ardı edilirse cebr (fatalizm) ile tefvîz arasında kavram kargaşası doğar.",
        equivocation_note_en="Conflating origination ex nihilo (khalq) with volitional appropriation (kasb) creates equivocation between compulsion and autonomous creation.",
        modal_critique_points_tr=(
            "1. Kübrâ Dâime-i Mutlaka (D2) vasfî olmadığı için Şekl-i Evvel netîcesi doğrudan Dâime-i Mutlaka (D2) çıkar; ancak zâtî zarûret (D1) çıkmaz.",
            "2. Mu‘tezilî Sâ’il Kübrâya Men‘ açarak 'Allah yalnız zâtî maddeyi/kudreti verir, fiili kul kendi kudretiyle îcâd eder' iddiasıyla karşı kıyâs kurar.",
            "3. Suğrâ Meşrûta-i Âmme yerine Meşrûta-i Hâssa yapılsaydı bile netîcede lâ-devâm görünmezdi; zîrâ D2 lâ-devâmı hazfeder.",
        ),
        modal_critique_points_en=(
            "1. Because Major is Dā’ima Muṭlaqa (non-waṣfī), Figure 1 inherits Dā’ima Muṭlaqa rather than essential necessity (D1).",
            "2. Muʿtazilī opponents raise Man‘ on the Major via a Figure 2 counter-syllogism separating moral responsibility (taklīf) from external compulsion.",
            "3. Even if Minor carries waṣfī conditionality, Major's omnitemporal G overrides minor modal restrictions.",
        ),
        modern_bridge_tr="Modern özgür irade tartışmasındaki 'Bağdaşımcılık (Compatibilism) vs. Liberteryen Alternatif İmkân' ayrımının □_W + G formülasyonudur.",
        modern_bridge_en="Mirrors compatibilism vs. libertarianism in analytic free-will debates: □_W dependency combined with omnitemporal G concurrence.",
        counter_syllogism={
            "title_tr": "Mu‘tezile Karşı Kıyâsı — Teklîf ve Sorumluluk (Şekl-i Sânî)",
            "title_en": "Muʿtazilī Counter-Syllogism — Moral Responsibility vs. Compulsion (Fig 2)",
            "figure": 2,
            "subject": "Kulun Sorumlu Olduğu Fiil",
            "middle": "Kulun Öz Kudretinin Müessir Olduğu Şey",
            "predicate": "Yalnız Başkasının Zoruyla Vâki Olan (Mecbûr)",
            "minor_form": "A",
            "minor_modality": "daruriyya_mutlaqa",
            "major_form": "E",
            "major_modality": "daima_mutlaqa",
            "ashari_counter_tr": "Eş‘arî cevabı: 'Müessiriyet' ile 'halk' aynı şey değildir; kesb, hâdis kudretle mukârin irâde yönelişidir.",
            "ashari_counter_en": "Ashʿarī reply distinguishes created volitional inclination (kasb) from compulsion (jabr).",
        },
    ),
    "kalam_sifat_qadim": ClassicalCaseStudy(
        id="kalam_sifat_qadim",
        category="kalam",
        tags=("kalam", "ashari", "mutazila", "sifat", "daruriyya_mutlaqa", "daima_mutlaqa"),
        title_tr="Eş‘arî / Mâtürîdî vs. Mu‘tezile — İlâhî Sıfatların Kıdemi (Teaddüd-i Kudemâ)",
        title_en="Divine Attributes & Pre-Eternity (Taʿaddud al-Qudamāʾ) — Fig 2 Dispute",
        title_ar="قدم الصفات الإلهية وشبهة تعدد القدماء في علم الكلام",
        context_tr=(
            "Mu‘tezilî Şekl-i Sânî itirâzı: 'Her kadîm olan ilâhî hakîkatte ortaksız tek zâttır (Zarûriyye); "
            "zâta zâit hiçbir sıfât zâtın aynı değildir (Dâime).' Eş‘arî/Mâtürîdî ise 'gayr/ayn' ikileminde lâ-gayriyet (ne ayn ne gayr) ayrımıyla Nakz ve Men‘ uygular."
        ),
        context_en=(
            "Muʿtazilī Figure 2 objection against subsistent eternal attributes: 'Every pre-eternal reality must be identical with the One Essence (D1); "
            "real attributes are not identical with the Essence (D2).' Ashʿarīs deploy distinction between numerical otherness and inseparable subsistent attributes."
        ),
        figure=2,
        subject="Vâcib'in Zâtî Sıfatları (İlim/Kudret)",
        middle="Vâcib'in Zâtıyla Kâim Kadîm Mânâ",
        predicate="Zâttan Müstakil Ayrı Kadîm Varlık (İlâh-ı Âhar)",
        minor_form="A",
        minor_modality="daruriyya_mutlaqa",
        major_form="E",
        major_modality="daima_mutlaqa",
        minor_matter="nazariyyat",
        major_matter="evveliyat",
        causal_role="cause_reality_and_mind",
        equivocation_note_tr="'Zâta zâid/gayr' ifadesi müstakil cevherî ayrılık (mubâyenet) mı yoksa kavram/i‘tibâr farkı olmaksızın sübût mu demektir? İştirâk noktası budur.",
        equivocation_note_en="Equivocation on 'distinct from Essence' (ghayr): separable independent substance vs. inseparable real attribute.",
        modal_critique_points_tr=(
            "1. Şekl-i Sânî Camestres (A-D1 + E-D2 -> E-D2): Sıfatların zâttan müstakil ayrı ilâhlar olmadığını Dâime-i Mutlaka düzeyinde ispatlar.",
            "2. Mu‘tezile Kübrâyı A(D1) şeklinde kurarak 'müstakil olmayan sıfât da olamaz' der; Eş‘arî bu teşkîki bölerek (Hall) savunur.",
            "3. Modern analitik teolojide 'İlahî Sâdelik (Divine Simplicity) vs. Gerçek Sıfat Realizmi' tartışmasına birebir denk düşer.",
        ),
        modal_critique_points_en=(
            "1. Figure 2 Camestres (A-D1 + E-D2 -> E-D2) excludes attributes being separate independent deities.",
            "2. Muʿtazilī counter-syllogism collapses 'attribute' into 'separate substance' to force simplicity.",
            "3. Parallels modern analytic debates over Divine Simplicity vs. Realist Properties.",
        ),
        modern_bridge_tr="Analitik din felsefesindeki İlâhî Basitlik (Divine Simplicity) ve 'trope / property ontology' tartışmalarıyla doğrudan örtüşür.",
        modern_bridge_en="Maps directly onto contemporary analytic philosophy of religion on Divine Simplicity vs. realist property ontology.",
        counter_syllogism={
            "title_tr": "Mu‘tezile Karşı Kıyâsı — Zât ile Kifâyet (Cehmiyye/Mu‘tezile)",
            "title_en": "Muʿtazilī Simplicity Counter-Syllogism",
            "figure": 1,
            "subject": "Zâttan Zâit Kadîm Mânâ",
            "middle": "Zâtın Gayrı Olan Kadîm Varlık",
            "predicate": "Teaddüd-i Kudemâyı Mûcip",
            "minor_form": "A",
            "minor_modality": "mutlaqa_amma",
            "major_form": "A",
            "major_modality": "daruriyya_mutlaqa",
            "ashari_counter_tr": "Eş‘arî cevabı: Suğrâdaki 'gayr' lâfzı 'infikâkı kâbil' (ayrılabilir) mânâsında reddedilir (Men‘).",
            "ashari_counter_en": "Ashʿarī reply blocks Minor (Man‘) by denying that inseparable attributes imply two separable substances.",
        },
    ),
    "kalam_qadim_alam_tasalsul": ClassicalCaseStudy(
        id="kalam_qadim_alam_tasalsul",
        category="kalam",
        tags=("kalam", "tasalsul", "huduth", "muntashira_mutlaqa", "daruriyya_mutlaqa"),
        title_tr="Kelâm — Teselsülün İbtâli ve Havâdisin Evveli Kıyâsı",
        title_en="Kalām Cosmological Argument — Impossibility of an Infinite Regress (Ibṭāl al-Tasalsul)",
        title_ar="إبطال التسلسل وتناهي الحوادث عند المتكلمين",
        context_tr=(
            "Kelâm kozmolojik argümanı (W. L. Craig'in canlandırdığı Delîl-i Hudûs): 'Her hâdis varlıklar silsilesi gayr-i muayyen bir başlangıç ânında "
            "zarûreten bir evvel gerektirir (Münteşire-i Mutlaka); zarûreten evvel gerektiren her silsile sonludur (Zarûriyye-i Mutlaka).'"
        ),
        context_en=(
            "Temporal Kalām Cosmological Argument: Minor A(Muntashira Muṭlaqa) ['Every temporal series necessarily terminates at some unspecified starting moment']; "
            "Major A(Darūriyya Muṭlaqa) ['Every series necessarily terminating at an instant is essentially finite']."
        ),
        figure=1,
        subject="Müteâkıp Hâdiseler Silsilesi (Evren Tarihi)",
        middle="Evvelî Başlangıcı Zorunlu Olan",
        predicate="Bilfiil Sonlu (Münkatı‘)",
        minor_form="A",
        minor_modality="muntashira_mutlaqa",
        major_form="A",
        major_modality="daruriyya_mutlaqa",
        minor_matter="nazariyyat",
        major_matter="evveliyat",
        causal_role="cause_reality_and_mind",
        equivocation_note_tr="Filozofların 'devre/illetsiz müteâkıp hâdiseler (teselsül fi'l-ma‘dât)' ile 'aynı anda mevcut sonsuz illetler (teselsül fi'l-ilel)' ayrımı kritik iştirâk alanıdır.",
        equivocation_note_en="Ibn Sīnā distinguishes finite simultaneous essential causes (tasalsul fi-l-ʿilal) from an infinite sequential chain of accidental events.",
        modal_critique_points_tr=(
            "1. Şekl-i Evvel Barbara (A-T2 + A-D1 -> A-D1): Kübrâ D1 olduğundan netîce de Zarûriyye-i Mutlaka (D1) çıkar!",
            "2. Münteşire-i Mutlaka (∃t □_t) operatörü başlangıç anının takvimsel olarak bilinmemesine rağmen zorunluluğunu formalleştirir.",
            "3. İbn Sînâ ve modern Cantorcu sonsuz küme savunucuları Suğrâya Men‘ açar; Râzî ve Gelenbevî tatbîk burhânıyla savunur.",
        ),
        modal_critique_points_en=(
            "1. Figure 1 Barbara (A-T2 + A-D1 -> A-D1) yields essential necessity because Major is non-waṣfī D1.",
            "2. Muntashira Muṭlaqa (∃t □_t) captures the necessity of an initial instant even when t₀ is empirically unspecified.",
            "3. Philosophers (Ibn Sīnā) and Cantorian actual-infinity theorists block Minor via Man‘; Kalām defends via the application (taṭbīq) proof.",
        ),
        modern_bridge_tr="William Lane Craig'in Kalām Kozmolojik Argümanı ve Hilbert Oteli paradoksunun zamansal modal mantık (∃t □_t) karşılığıdır.",
        modern_bridge_en="Directly parallels Craig's Kalām Cosmological Argument and Hilbert's Hotel paradoxes using ∃t □_t temporal logic.",
    ),
    "kalam_kalam_nafsi_lafzi": ClassicalCaseStudy(
        id="kalam_kalam_nafsi_lafzi",
        category="kalam",
        tags=("kalam", "kalam_nafsi", "maturidi", "ashari", "fig3", "urfiyya_khassa", "wujudiyya_la_daima"),
        title_tr="Kelâm — Kelâm-ı Nefsî vs. Kelâm-ı Lafzî Ayrımı (Şekl-i Sâlis Tahlîli)",
        title_en="Kalām Nafsī vs. Kalām Lafẓī — Figure 3 Modal Distinction (Datisi)",
        title_ar="الفرق بين الكلام النفسي والكلام اللفظي بالشكل الثالث",
        context_tr=(
            "Mâtürîdî/Eş‘arî ehliyet burhânı (Şekl-i Sâlis Datisi): 'Okunan her mushaf/tilâvet, tilâvet hâli sürdükçe dâimâ anlam/delâlet taşır (lâ-dâimâ — Örfiyye-i Hâssa); "
            "bazı okunan tilâvetler ses ve harflerden müteşekkil geçici/hâdis fiildir (Vücûdiyye-i Lâ-Dâime).' Netîce: Bazı delâletli ifadeler hâdis seslerdir (ilâhî zâtî kelâm-ı nefsî ise kadîmdir)."
        ),
        context_en=(
            "Figure 3 Datisi separating spoken speech (lafẓī) from eternal Divine Speech (nafsī): Minor A(ʿUrfiyya Khāṣṣa) "
            "['Every recited speech conveys meaning while recited, not perpetually']; Major I(Wujūdiyya Lā-Dā’ima) ['Some recited speech consists contingently of temporal sounds/letters']."
        ),
        figure=3,
        subject="Mânâya Delâlet Eden Söz (Kelâm)",
        middle="Tilâvet Olunan Lafzî İfâde",
        predicate="Hâdis Ses ve Harf (Lafzî)",
        minor_form="A",
        minor_modality="urfiyya_khassa",
        major_form="I",
        major_modality="wujudiyya_la_daima",
        minor_matter="evveliyat",
        major_matter="musahedat",
        causal_role="sign_mind_only",
        equivocation_note_tr="'Kelâmullah' lafzının kadîm Kelâm-ı Nefsî ile hâdis Kelâm-ı Lafzî arasındaki iştirâkı bu kıyâsla teşrîh edilir (Hanbelî/Müşebbihe tenkidi).",
        equivocation_note_en="Disambiguates the term 'Speech' between temporal uttered sounds (lafẓī) and eternal meaning (nafsī).",
        modal_critique_points_tr=(
            "1. Şekl-i Sâlis (Datisi: A-C2 + I-C4): Netîce Cüz'iyye-i Mûcebe (I) çıkar; yani delâletin tamamı hâdis sese indirgenemez, yalnız bazısı ses/harf hâdisesidir.",
            "2. Suğrânın aks-i müstevîsi alınıp Şekl-i Evvel (Darii)'ye ircâ edildiğinde küllîleştirme (tüm kelâm hâdistir iddiası) önlenmiş olur!",
            "3. Vücûdiyye-i Lâ-Dâime ve Örfiyye-i Hâssanın Şekl-i Sâlisteki bileşimi Burhân-ı İnnî örneği sunar.",
        ),
        modal_critique_points_en=(
            "1. Figure 3 Datisi yields a strictly particular I-conclusion, preventing illicit universal reduction of all Speech to temporal sounds.",
            "2. Demonstrates how ʿUrfiyya Khāṣṣa (C2) and Wujūdiyya Lā-Dā’ima (C4) combine via simple conversion into Darii.",
            "3. Classic Kalām semantic disambiguation tool against literalist conflation.",
        ),
        modern_bridge_tr="Modern dil felsefesindeki Fregeci 'Anlam/Önerme (Proposition) vs. Cümle/Telaffuz (Token Utterance)' ayrımının birebir karşılığıdır.",
        modern_bridge_en="Parallels Frege's / Kaplan's distinction between abstract proposition (Sinn) and physical utterance token.",
    ),
    "kalam_afdal_aslah_evil": ClassicalCaseStudy(
        id="kalam_afdal_aslah_evil",
        category="kalam",
        tags=("kalam", "evil", "aslah", "ashari", "mutazila", "mutlaqa_amma", "urfiyya_amma"),
        title_tr="Kelâm & Şer Meselesi — Aslah Kâidesi vs. Hür İrâde (Leibniz / Kelâm)",
        title_en="Problem of Evil & The Best Possible (Al-Aṣlaḥ) — Fig 2 Critique",
        title_ar="مسألة الصلاح والأصلح ومشكلة الشر في الكلام والفلسفة",
        context_tr=(
            "Şer problemi itirazı (Epicurus/Mackie): 'Bu âlemde bilfiil elem ve şer vardır (Mutlaka-i Âmme); "
            "mutlak hikmet/kudret sâhibinin fiili, hikmet vasfıyla muttasıf oldukça anlamsız şer barındırmaz (Örfiyye-i Âmme).' "
            "Netîce: Ya 'şer' anlamsız değildir (büyük hayrın parçasıdır) veya Mutlak Aslah kulun faydasına mecbur değildir."
        ),
        context_en=(
            "Problem of Evil formulated in Figure 2 Camestres: Minor A(Mutlaqa ʿĀmma) ['This cosmos actually contains suffering/evil']; "
            "Major E(ʿUrfiyya ʿĀmma) ['Nothing wholly gratuitous occurs while Wise Creator acts']. Ashʿarīs critique the Muʿtazilī/Leibnizian 'al-Aṣlaḥ obligation' premise."
        ),
        figure=2,
        subject="Bu Âlem (Mevcut Düzen)",
        middle="Zâhiren Elem/Şer İhtivâ Eden",
        predicate="Hikmetsiz Abes Fiil",
        minor_form="A",
        minor_modality="mutlaqa_amma",
        major_form="E",
        major_modality="urfiyya_amma",
        minor_matter="musahedat",
        major_matter="meshurat",
        causal_role="sign_mind_only",
        equivocation_note_tr="'Zâhiren elem' (izâfî şer) ile 'mutlak abes/hikmetsiz şer' arasında orta terim iştirâkı vardır; İbn Sînâ ve Gazzâlî cüz'î şerrin küllî hayra tâbi olduğunu söyler.",
        equivocation_note_en="Conflates prima facie suffering (sharr bi-l-ʿaraḍ) with utterly gratuitous evil (ʿabath).",
        modal_critique_points_tr=(
            "1. Şekl-i Sânî (A-A1 + E-W2 -> E): Kübrâ Örfiyye-i Âmme olduğunda netîce yalnızca fi‘lî/dâimî red verir.",
            "2. Mâdde analizi: Kübrâ beşerî değer hükümlerinden ('Meşhûrât') alındığı takdirde burhân değil Cedel derecesinde kalır.",
            "3. Eş‘arî aslah reddi (Gazzâlî'nin 'Leyse fi'l-imkân ebde‘...' tartışmasıyla farkı): Tanrı üzerinde dışsal zorunluluk (vücûb) tesis edilemez.",
        ),
        modal_critique_points_en=(
            "1. Figure 2 yields universal E rejecting gratuitousness if Middle holds uniformly.",
            "2. Epistemic Matter warns when Major relies on human ethical intuitions (Mashhūrāt) rather than Evveliyyāt.",
            "3. Contrasts Muʿtazilī al-aṣlaḥ obligation with Ashʿarī sovereign wisdom and Leibniz's 'best of all possible worlds'.",
        ),
        modern_bridge_tr="J. L. Mackie'nin mantıksal şer problemi ile Alvin Plantinga'nın Özgür İrâde Savunmasının Şekl-i Sânî (W2 + A1) tahlîlidir.",
        modern_bridge_en="Translates Mackie's Logical Problem of Evil and Plantinga's Free Will Defense into Figure 2 waṣfī + actual modalities.",
        counter_syllogism={
            "title_tr": "Gazzâlî / İbn Sînâ Karşı Kıyâsı — Cüz'î Şer vs. Küllî Nizam",
            "title_en": "Al-Ghazālī / Ibn Sīnā Counter-Syllogism — Greater Good Theodicy",
            "figure": 1,
            "subject": "Küllî Hayra Vesîle Olan Cüz'î Elem",
            "middle": "Terk Edilmesi Daha Büyük Şerre Yol Açan",
            "predicate": "Hikmete Muvâfık",
            "minor_form": "A",
            "minor_modality": "mutlaqa_amma",
            "major_form": "A",
            "major_modality": "mashruta_amma",
            "ashari_counter_tr": "Ateist itirazcı cüz'î elemin küllî hayra vesîle olmadığını ispat etmedikçe netîceye geçemez.",
            "ashari_counter_en": "Unless gratuitousness without compensating good is established, the problem of evil stalls.",
        },
    ),
    "gelenbevi_muntashira_breathing": ClassicalCaseStudy(
        id="gelenbevi_muntashira_breathing",
        category="falsafa",
        tags=("gelenbevi", "muntashira", "mashruta_amma", "la_dawam", "burhan_gelenbevi"),
        title_tr="Burhân-ı Gelenbevî — Münteşire + Meşrûta-i Âmme (Teneffüs Örneği)",
        title_en="Burhān-ı Gelenbevî — Spread-Time Muntashira (Breathing) Stripping Rule",
        title_ar="مثال الكلنبوي في التنفس (المنتشرة مع المشروطة العامة وحذف اللادوام)",
        context_tr=(
            "Gelenbevî'nin Ay tutulmasından sonra verdiği ikinci meşhur lâ-devâm hazfi örneği: 'Her insan gayr-i muayyen bir vakitte zorunlu olarak [dâimâ değil] nefes alır (Münteşire); "
            "nefes alan her canlı, nefes alması sürdükçe zorunlu olarak göğsünü genişletir (Meşrûta-i Âmme).' "
            "Netîce: Her insan gayr-i muayyen bir vakitte zorunlu olarak göğsünü genişletir — fakat Suğrâdaki lâ-devâm düşerek Münteşire-i Mutlaka (T2) çıkar!"
        ),
        context_en=(
            "Gelenbevî's second canonical lā-dawām stripping example: Minor A(Muntashira) ['Every human breathes at some unspecified time, not always']; "
            "Major A(Mashrūṭa ʿĀmma) ['Every breather expands the chest while breathing']. Minor's lā-dawām is stripped, yielding Muntashira Muṭlaqa (T2)!"
        ),
        figure=1,
        subject="İnsan",
        middle="Mütenaffis (Nefes Alan)",
        predicate="Göğsü Genişleyen (Münşerihu's-Sadr)",
        minor_form="A",
        minor_modality="muntashira",
        major_form="A",
        major_modality="mashruta_amma",
        minor_matter="musahedat",
        major_matter="evveliyat",
        causal_role="cause_reality_and_mind",
        equivocation_note_tr="İnsan mekanik bir cihazla sürekli göğüs genişlemesi yaşayabileceği için Suğrânın 'her zaman nefes almaz' kaydı göğüs genişlemesinin de kesintili olmasını gerektirmez.",
        equivocation_note_en="Because chest expansion could occur via another cause when not breathing, Minor's lā-dawām must not be projected onto the conclusion.",
        modal_critique_points_tr=(
            "1. Şekl-i Evvelde (Münteşire C6 + Meşrûta-i Âmme W1) netîce Münteşire-i Mutlaka (T2) olur — Gelenbevî kâidesinin tam doğrulaması!",
            "2. Kübrâ Meşrûta-i Hâssa (C1) yapılsaydı Kübrânın lâ-devâmı sâyesinde tekrar Münteşire (C6) elde edilirdi.",
            "3. Semantik 8.192 model taramasında 0 karşı-model ile doğrulanır.",
        ),
        modal_critique_points_en=(
            "1. Figure 1 yields T2 (Muntashira Muṭlaqa), stripping Minor's lā-dawām per Burhān-ı Gelenbevî.",
            "2. Strengthening Major to Mashrūṭa Khāṣṣa restores C6 (Muntashira with lā-dawām).",
            "3. Confirmed sound with 0 countermodels under semantic audit.",
        ),
        modern_bridge_tr="Prior zaman mantığında ∃t □_t P(x) ∧ F¬P(x) öncülünden ∃t □_t Q(x) sonucuna geçerken F¬Q(x)'in düşmesini (monotonic temporal projection) gösterir.",
        modern_bridge_en="Demonstrates in Priorian temporal-modal logic why F¬M does not entail F¬P despite □_W(M→P).",
    ),

    # =========================================================================
    # B. MODERN ANALYTIC PHILOSOPHY CASES (9 cases)
    # =========================================================================
    "descartes_cogito_dualism": ClassicalCaseStudy(
        id="descartes_cogito_dualism",
        category="modern_analytic",
        tags=("descartes", "dualism", "conceivability", "mumkina_khassa", "daruriyya_mutlaqa"),
        title_tr="Descartes (6. Meditasyon) — Zihin-Beden Düalizmi ve Tasavvur İmkânı",
        title_en="Descartes (6th Meditation) — Conceivability & Mind-Body Substance Dualism",
        title_ar="ثنائية ديكارت (الذهن والجسم) وبرهان التصور والإمكان",
        context_tr=(
            "Descartes'ın meşhur kıyâsı (Şekl-i Sânî): 'Zihnin bedensiz var olması (ve olmaması) iki taraflı mümkin/tasavvur edilebilir (Mümkin-i Hâssa); "
            "hiçbir özdeş şey zâtından ayrı olmayı zorunlu olarak kabûl etmez (Zarûriyye-i Mutlaka).' Netîce: Zihin beden değildir — fakat Müveccehât mantığı Descartes'ın gizli adımını yakalar!"
        ),
        context_en=(
            "Descartes' conceivability argument (Fig 2): Minor A(Mumkina Khāṣṣa) ['Mind conceives itself without body (two-sided contingency)']; "
            "Major E(Darūriyya Muṭlaqa) ['No truly identical substance allows modal separation']. Muwajjahāt immediately exposes the modal-actuality vs. epistemic conceivability leap!"
        ),
        figure=2,
        subject="Düşünen Zihin (Res Cogitans)",
        middle="Bedensiz Var Olabilme İmkânı (◇Without-Body)",
        predicate="Bedenle Zâtî Özdeş Olan (Res Extensa)",
        minor_form="A",
        minor_modality="mumkina_khassa",
        major_form="E",
        major_modality="daruriyya_mutlaqa",
        minor_matter="mevhumat",
        major_matter="evveliyat",
        causal_role="sign_mind_only",
        equivocation_note_tr="Descartes'ın 'açık-seçik tasavvur edilebilirlik' (epistemik imkân / vehm-hayâl) ile 'metafiziksel gerçek imkân' (imkân-ı zâtî) arasındaki kayması klasik Arnauld itirâzıdır.",
        equivocation_note_en="Equivocation (Arnauld's objection): epistemic conceivability ('clear and distinct thought without body') vs. real metaphysical possibility (imkān dhātī).",
        modal_critique_points_tr=(
            "1. Şekl-i Sânî'de (Mümkin-i Hâssa + Zarûriyye-i Mutlaka): Kübrâ Zarûriyye-i Mutlaka (mün‘akise) olsa da Suğrâdaki 'tasavvur imkânı' epistemik Mâddeye (Vehmiyyât / Zanniyyât) dayanırsa Safsata/Hitâbet derecesine düşer!",
            "2. Mâdde gerçek imkân olsa bile, Şekl-i Sânîde Mümkin suğrâ + E(Zarûriyye) netîceyi Mümkin/Mutlaka veya Dâime sınırında inceletir; 'Bilinmezlik'ten 'Ayrılık'a geçiş Fârâbî/Şemsiyye farkını tetikler.",
            "3. Descartes'ın argümanı Şekl-i Sânîde ancak Suğrâdaki 'imkân' bilfiil sâbit bir özellik ('ayrılabilirliğe kâbil olan' zâtî sıfat) olarak kurulduğunda Sâlîme çıkar.",
        ),
        modal_critique_points_en=(
            "1. Even when formally modeled in Figure 2, Epistemic Matter critique flags conceivability-as-essence risks (Vehmiyyāt / Maznūnāt).",
            "2. Shamsiyya demands checking whether Minor is non-fiʿliyya ◇ or an actual modal predicate; Arnauld raises Man‘ on the Minor premise.",
            "3. Direct predecessor to Chalmers' Zombie Argument via □(A=B → □(A=B)).",
        ),
        modern_bridge_tr="Descartes'ın '◇(Mind ∧ ¬Body) → □¬(Mind = Body)' çıkarımı; Kripkeci özdeşlik zorunluluğu ve Arnauld epistemik Men‘i üzerinden tahlîl edilir.",
        modern_bridge_en="Formalizes Descartes' modal step ◇(Mind ∧ ¬Body) ⊢ ¬(Mind = Body) via Kripkean necessity of identity vs. Arnauld's epistemic objection.",
        counter_syllogism={
            "title_tr": "Arnauld Karşı Kıyâsı — Eksik Bilgi ≠ Özsel Ayrılık",
            "title_en": "Arnauld's Objection — Incomplete Knowledge (Evening Star / Morning Star)",
            "figure": 2,
            "subject": "Dik Üçgen Bilgisi (Pisagor'suz Tasavvur)",
            "middle": "Zorunlu Özü Oluşturan Sıfat",
            "predicate": "Yalnız Eksik Tasavvurla Bilinen Şey",
            "minor_form": "A",
            "minor_modality": "daruriyya_mutlaqa",
            "major_form": "E",
            "major_modality": "mutlaqa_amma",
            "ashari_counter_tr": "Arnauld, bir dik üçgenin karesinin hipotenüse eşitliğini bilmeden üçgeni düşünmenin onu gerçekte hipotenüs özelliğinden ayırmayacağını göstererek Men‘ açar.",
            "ashari_counter_en": "Arnauld blocks Descartes' Minor: conceiving a right triangle without knowing the Pythagorean theorem does not prove real distinctness.",
        },
    ),
    "hume_induction_causality": ClassicalCaseStudy(
        id="hume_induction_causality",
        category="modern_analytic",
        tags=("hume", "induction", "causality", "wujudiyya_la_daruriyya", "mutlaqa_amma"),
        title_tr="David Hume — Tümevarım ve İlliyet Problemi (Vücûdiyye-i Lâ-Zarûriyye)",
        title_en="David Hume — Problem of Induction & Constant Conjunction",
        title_ar="ديفيد هيوم ومشكلة السببية والاستقراء بالوجودية اللاضرورية",
        context_tr=(
            "Hume'un Enquiry IV-VII argümanının müveccehât karşılığı: 'Geçmişteki her bilardo topu çarpması bilfiil hareketi takip etmiştir (Mutlaka-i Âmme); "
            "tecrübe edilen her ardışıklık bilfiil vâki ama aklî zorunluluktan hâlîdir (Vücûdiyye-i Lâ-Zarûriyye).' "
            "Şekl-i Evvel netîcesi sâdece Mutlaka-i Âmme çıkar — gelecek için zorunluluk (Zarûriyye) asla doğmaz!"
        ),
        context_en=(
            "Hume's critique of causal necessity cast into Muwajjahāt: Minor A(Mutlaqa ʿĀmma) ['Observed A-events have actually been followed by B']; "
            "Major A(Wujūdiyya Lā-Darūriyya) ['Constant conjunction is factual without metaphysical necessity']. Conclusion drops to Mutlaqa ʿĀmma — proving Hume's point!"
        ),
        figure=1,
        subject="Geçmişte Gözlemlenen Sebep-Sonuç (Bilardo Çarpması)",
        middle="Sürekli Beraberlik (İktirân / Constant Conjunction)",
        predicate="Gelecekte de Aynı İktirânla Vâki Olan",
        minor_form="A",
        minor_modality="mutlaqa_amma",
        major_form="A",
        major_modality="wujudiyya_la_daruriyya",
        minor_matter="musahedat",
        major_matter="mucerrebat",
        causal_role="sign_mind_only",
        equivocation_note_tr="Psikolojik alışkanlık ('custom/habit' — Vehmiyyât/Meşhûrât) ile ontolojik zorunlu bağ ('necessary connection' — Zarûriyye-i Mutlaka) arasındaki karışıklık Hume'un hedefidir.",
        equivocation_note_en="Confusing psychological expectation (custom) with metaphysical necessary connection (ḍarūra dhātiyya) is Hume's central diagnosis.",
        modal_critique_points_tr=(
            "1. Şekl-i Evvel (A-A1 + A-C3 -> A-C3 Vücûdiyye-i Lâ-Zarûriyye): Netîce fiilî iktirânı verse de bizzat 'lâ-zarûret' (◇¬P) içerir; Zarûriyye (D1) asla çıkmaz!",
            "2. Burhân-ı İnnî vs. Limmî: Gazzâlî ve Hume ortak noktası olarak dışsal gözlem (Müşâhedât) yalnızca iktirânı verir; gizli bir evvelî kıyas yoksa Burhân-ı Limmî doğmaz.",
            "3. Eğer Suğrâ 'Gelecekteki olaylar' hakkında Mümkin-i Âmme yapılırsa Şekl-i Evvel bütünüyle akîm kalır (Tümevarım Boşluğu).",
        ),
        modal_critique_points_en=(
            "1. Figure 1 yields A(Wujūdiyya Lā-Darūriyya — F ∧ ◇¬): it carries actual conjunction without metaphysical necessity (never D1)!",
            "2. Epistemic Audit classifies empirical inference as Burhān Innī unless an essential causal principle bridges observation to essence.",
            "3. Applying the rule to unobserved future cases turns Minor into mumkina_amma, rendering Figure 1 sterile — exact formal image of the Problem of Induction.",
        ),
        modern_bridge_tr="Hume'un 'Relations of Ideas (□)' vs. 'Matters of Fact (F ∧ ◇¬)' ayrımını Zarûriyye (D1) ve Vücûdiyye-i Lâ-Zarûriyye (C3) olarak birebir modeller.",
        modern_bridge_en="Exact translation of Hume's Fork: Relations of Ideas (D1: □) vs. Matters of Fact (C3: F ∧ ◇¬).",
    ),
    "kant_synthetic_apriori": ClassicalCaseStudy(
        id="kant_synthetic_apriori",
        category="modern_analytic",
        tags=("kant", "synthetic_apriori", "mashruta_amma", "transcendental", "daruriyya_mutlaqa"),
        title_tr="Immanuel Kant — Sentetik A Priori ve Transandantal Zorunluluk (Meşrûta-i Âmme)",
        title_en="Immanuel Kant — Synthetic A Priori & Condition-Relative Necessity (Mashrūṭa)",
        title_ar="كانط والضرورة القبلية التركيبية بصيغة المشروطة العامة",
        context_tr=(
            "Kant'ın Saf Aklın Eleştirisi'ndeki transandantal argümanı: 'Her deneylenen fenomen (tecrübe nesnesi), insanî idrâk ve zaman-mekân formlarıyla "
            "koşullandığı sürece zorunlu olarak illiyet yasasına tâbidir (Meşrûta-i Âmme — □_W); illiyet yasasına tâbi olan her şey belirlenmiş bir düzene sâhiptir (Zarûriyye).' "
            "Muvajjahât buradaki 'mutlak zâtî zorunluluk' (Ding an sich) yerine 'vasfî/koşullu zorunluluğu' (Fenomen) kusursuz yakalar!"
        ),
        context_en=(
            "Kant's Transcendental Deduction in Muwajjahāt: Minor A(Mashrūṭa ʿĀmma) ['Every object of possible experience, qua conditioned by sensibility/understanding, satisfies causality']; "
            "Major A(Darūriyya Muṭlaqa) ['Everything satisfying causality belongs to a law-governed order']. Perfect illustration of waṣfī vs. dhātī necessity!"
        ),
        figure=1,
        subject="Mümkün Tecrübe Nesnesi (Fenomen)",
        middle="Zaman-Mekân ve İlliyet Kategorisiyle Koşullu Olan",
        predicate="Evrensel Doğa Yasasına Tâbi (A Priori Düzenli)",
        minor_form="A",
        minor_modality="mashruta_amma",
        major_form="A",
        major_modality="daruriyya_mutlaqa",
        minor_matter="fitriyyat",
        major_matter="evveliyat",
        causal_role="cause_reality_and_mind",
        equivocation_note_tr="'Fenomen (tecrübe nesnesi)' ile 'Numen (kendinde şey — Ding an sich)' karıştırılırsa Meşrûta-i Âmme (koşullu zorunluluk) yanlışlıkla Zarûriyye-i Mutlakaya çevrilir (Transandantal İlüzyon).",
        equivocation_note_en="Conflating Phenomenon (waṣfī subject) with Noumenon (Ding an sich) illegitimately converts conditional Mashrūṭa into absolute Darūriyya — Kant's Transcendental Illusion.",
        modal_critique_points_tr=(
            "1. Şekl-i Evvel Barbara: Suğrâ Meşrûta-i Âmme (W1), Kübrâ D1 (vasfî olmayan) -> Kübrâ D1 olduğu için netîce D1 çıkar; fakat mevzû 'Mümkün Tecrübe Nesnesi' unvanıyla kayıtlıdır!",
            "2. Eğer 'Kendinde Şey' hakkında konuşulacaksa 'tecrübe nesnesi' vasfı kalkar ve Meşrûta-i Hâssadaki lâ-devâm devreye girer.",
            "3. Kant'ın 'analitik zorunluluk' vs. 'koşula bağlı sentetik a priori' farkı doğrudan Zarûriyye (D1) vs. Meşrûta (W1) ayrımıyla örtüşür.",
        ),
        modal_critique_points_en=(
            "1. Figure 1 Barbara with W1 minor and D1 major inherits D1 relative to the transcendental subject 'object of experience'.",
            "2. Extending the predicate beyond the waṣfī condition ('as experienced') to Things-in-Themselves generates Kant's Antinomies.",
            "3. Kant's transcendental necessity □_W maps verbatim to Shamsiyya's Mashrūṭa ʿĀmma.",
        ),
        modern_bridge_tr="Kantçı 'Sentetik A Priori' zorunluluğunun mutlak mantıksal □ değil, tecrübenin imkân koşulu olan □_W (Meşrûta) olduğu görülür.",
        modern_bridge_en="Shows Kant's synthetic a priori is structured as restricted condition-necessity □_W (Mashrūṭa) tied to cognitive conditions.",
    ),
    "kripke_water_h2o_necessity": ClassicalCaseStudy(
        id="kripke_water_h2o_necessity",
        category="modern_analytic",
        tags=("kripke", "aposteriori_necessity", "daruriyya_mutlaqa", "mucerrebat", "naming_and_necessity"),
        title_tr="Saul Kripke — A Posteriori Zorunluluk ('Su Zarûreten H₂O'dur')",
        title_en="Saul Kripke — A Posteriori Metaphysical Necessity (Water = H₂O)",
        title_ar="سول كريبكي والضرورة البعدية (الماء هو H2O بالضرورة الذاتية)",
        context_tr=(
            "Kripke (Naming and Necessity): 'Su bilfiil/tecrübeten (Mücerrebât) H₂O mikro-yapısına sâhiptir — özdeşlik ise zâtî zorunluluk taşır (Zarûriyye-i Mutlaka); "
            "H₂O olan her şey tüm mümkün âlemlerde H₂O olmak zorundadır (Zarûriyye-i Mutlaka).' Müveccehât Makinesi burada 'Mâdde (Tecrübe/A Posteriori)' ile 'Cihet (Zarûret/□)' ayrımını mükemmel şekilde ayırır!"
        ),
        context_en=(
            "Kripke's revolution separates metaphysics from epistemology: Minor A(Darūriyya Muṭlaqa) ['Water is H₂O' — matter: Mucerrebat / empirical science!]; "
            "Major A(Darūriyya Muṭlaqa) ['Any essential identity holds rigidly in every possible world' — matter: Evveliyat]. Conclusion: Necessary A Posteriori!"
        ),
        figure=1,
        subject="Su (Doğal Tür)",
        middle="H₂O Mikro-Yapısıyla Özdeş Olan",
        predicate="Tüm Mümkün Âlemlerde H₂O Olan",
        minor_form="A",
        minor_modality="daruriyya_mutlaqa",
        major_form="A",
        major_modality="daruriyya_mutlaqa",
        minor_matter="mucerrebat",
        major_matter="evveliyat",
        causal_role="cause_reality_and_mind",
        equivocation_note_tr="Suğrânın 'mâddesi' deneysel (Mücerrebât / a posteriori) olduğu halde 'ciheti' zâtî zorunlu (Zarûriyye / □) olması, İbn Sînâ ve Kripke'nin ortak metafizik içgörüsüdür.",
        equivocation_note_en="Conflating 'a posteriori epistemic origin' (Matter=Mucerrebat) with 'contingency' (Modality=Mumkina) was pre-Kripkean dogma rejected by both Avicenna and Kripke.",
        modal_critique_points_tr=(
            "1. Şekl-i Evvel Barbara (A-D1 + A-D1 -> A-D1): Netîce mutlak zâtî zorunlu (□) çıkar.",
            "2. Mâdde Analizi: Suğrâ Mücerrebât olduğu için epistemik erişim a posteriori kalır, fakat sûrette/cihette Zarûriyye-i Mutlaka korunur — birebir Kripke tezi!",
            "3. Eğer Kripke karşıtı biri Suğrâyı 'yalnız bu dünyada H₂O' (Vücûdiyye-i Lâ-Zarûriyye) yaparsa netîce Mutlaka-i Âmmeye düşer ve özdeşlik katılığı (rigid designation) kırılır.",
        ),
        modal_critique_points_en=(
            "1. Figure 1 (A-D1 + A-D1 -> A-D1) delivers full metaphysical necessity (De Re □).",
            "2. Epistemic Matter registers Minor as empirical (Mucerrebat), cleanly decoupling epistemic a posteriori access from modal necessity (D1).",
            "3. Weakening Minor to C3 (factual non-necessary) captures non-rigid descriptivism.",
        ),
        modern_bridge_tr="Kripke'nin Barcan/Rigid-Designation özdeşlik zorunluluğu: ∀x □(Water(x) ↔ H₂O(x)) formülasyonunun Burhân-ı Gelenbevî cihet-mâdde ayrımındaki karşılığıdır.",
        modern_bridge_en="Shows Muwajjahāt already separated epistemic source (Matter) from metaphysical modality (Jiha), anticipating Kripke's necessary a posteriori.",
    ),
    "chalmers_zombies_consciousness": ClassicalCaseStudy(
        id="chalmers_zombies_consciousness",
        category="modern_analytic",
        tags=("chalmers", "zombies", "consciousness", "physicalism", "mumkina_amma", "fig2"),
        title_tr="David Chalmers — Felsefî Zombi Argümanı ve Bilinç (Fizikalizm Tenkidi)",
        title_en="David Chalmers — Philosophical Zombies & Anti-Physicalism (Fig 2)",
        title_ar="ديفيد تشالمرز وحجة الزومبي الفلسفي ضد الفيزيائية",
        context_tr=(
            "Chalmers (The Conscious Mind): 'Bizimle fiziksel olarak özdeş fakat bilinci (qualia) olmayan bir Zombi dünyası mümkündür (Mümkin-i Âmme); "
            "fizikalizmin zorunlu olarak içerdiği hiçbir gerçeklik onsuz mümkün değildir (Zarûriyye-i Mutlaka).' "
            "Netîce: Bilinç fiziksel olandan mantıken türemez — ancak epistemik imkândan metafizik imkâna geçiş Men‘ noktasıdır!"
        ),
        context_en=(
            "Chalmers' Zombie Argument against Type-A Physicalism: Minor A(Mumkina ʿĀmma) ['Microphysically identical world without qualia is conceivable/possible']; "
            "Major E(Darūriyya Muṭlaqa) ['Whatever is necessitated by microphysics holds in every possible world without exception']."
        ),
        figure=2,
        subject="Bilinçli Tecrübe (Qualia)",
        middle="Fiziksel Özdeşlikten Ayrılabilme (◇(P ∧ ¬Q))",
        predicate="Fiziksel Gerçekliğe Zorunlu İndirgenen",
        minor_form="A",
        minor_modality="mumkina_amma",
        major_form="E",
        major_modality="daruriyya_mutlaqa",
        minor_matter="mevhumat",
        major_matter="evveliyat",
        causal_role="sign_mind_only",
        equivocation_note_tr="Tıpkı Descartes gibi Chalmers'ta da 'ideal kavranabilirlik (conceivability)' ile 'metafiziksel imkân (Mümkin-i Âmme)' arasındaki geçiş Fizikalistlerin Men‘ açtığı düğümdür.",
        equivocation_note_en="Equivocation tension between epistemic conceivability (ideal 2D semantics) and objective metaphysical possibility.",
        modal_critique_points_tr=(
            "1. Şekl-i Sânî'de Suğrâ Mümkin-i Âmme (M1) + Kübrâ E(Zarûriyye-i Mutlaka — D1): Şemsiyye-Gelenbevî'de Şekl-i Sânî'nin aks-i müstevîsi Kübrâyı korusa da Suğrânın fi‘liyyet şartı tartışılır (Şekl-i Sânî'de sâdece bir öncülün fi‘liyye olması değil, Zarûriyye Kübrâ ile Mümkin Suğrâdan Mümkin çıkıp çıkmayacağı ekol farkı doğurur!).",
            "2. Mâdde denetimi: Suğrâ 'Vehmiyyât/Hayâlî' sayıldığı anda Delîl Safsata derecesine geriler; Chalmers savunucuları bunu 2-boyutlu semantik ile 'Evveliyyât'a yükseltmeye çalışır.",
            "3. A Posteriori Fizikalistler (Type-B) Suğrâya doğrudan Men‘ açarak Kripke örneğindeki gibi 'zombi tasavvuru yanılsamadır' der.",
        ),
        modal_critique_points_en=(
            "1. Showcases how Figure 2 evaluates E(Darūriyya) Major against Mumkina Minor — revealing exact modal mechanics of conceivability-to-possibility.",
            "2. Epistemic Matter marks bare conceivability as non-demonstrative unless 2D semantics secures real possibility.",
            "3. Type-B Physicalists apply Man‘ directly to Minor by invoking Kripkean a posteriori necessities.",
        ),
        modern_bridge_tr="Chalmers'ın İki-Boyutlu Semantiğindeki '1-imkân → 2-imkân' köprüsünün Muwajjahāt Şekl-i Sânî ve Mâdde-i Kıyâs tahlîlidir.",
        modern_bridge_en="Translates Chalmers' Conceivability → Possibility bridge via Figure 2 modality & epistemic matter analysis.",
        counter_syllogism={
            "title_tr": "Type-B Fizikalist Karşı Kıyâsı — Kripkean Zorunluluk",
            "title_en": "Type-B Physicalist Counter-Syllogism — A Posteriori Identity",
            "figure": 1,
            "subject": "Bilinç Durumu (Acı = C-Fiber Ateşlemesi)",
            "middle": "Doğal Tür Özdeşliği Olan Nöral Süreç",
            "predicate": "Fiziksel Olarak Zorunlu (Zombisiz)",
            "minor_form": "A",
            "minor_modality": "mutlaqa_amma",
            "major_form": "A",
            "major_modality": "daruriyya_mutlaqa",
            "ashari_counter_tr": "Fizikalist Suğrâyı bilfiil özdeşlik olarak kabul ettirirse Chalmers'ın zombi imkânı iptal olur; Chalmers ise bu Suğrâyı Men‘ eder.",
            "ashari_counter_en": "Chalmers rejects the Physicalist's identity minor (Man‘), leaving both sides in a classic dialectical stalemate (Muʿāraḍa).",
        },
    ),
    "plantinga_modal_ontological": ClassicalCaseStudy(
        id="plantinga_modal_ontological",
        category="modern_analytic",
        tags=("plantinga", "ontological", "s5", "farabi_imkan", "mumkina_amma", "shamsiyya_diff"),
        title_tr="Alvin Plantinga — Modal Ontolojik Argüman (S5 vs. Şemsiyye Çarpışması)",
        title_en="Alvin Plantinga — Modal Ontological Argument (S5 vs. Shamsiyya Divergence)",
        title_ar="ألفن بلانتينغا والبرهان الأنطولوجي الجهوي (صدام S5 مع شروط الشكل الأول)",
        context_tr=(
            "Plantinga'nın meşhur S5 Ontolojik Argümanı: 'Azamî büyüklüğe sâhip bir Varlığın (God) bulunması mümkündür (Mümkin-i Âmme — ◇∃x M(x)); "
            "mümkün olan her azamî büyüklük (S5 kaidesiyle ◇□P → □P) tüm mümkün âlemlerde zorunlu olarak vardır (Zarûriyye-i Mutlaka).' "
            "MÜVECVEHÂT MÛCİZESİ: Fârâbî (ve modern S5) bunu MÜNTİC sayarken, Gelenbevî / Şemsiyye 'ADAM_FILIYYAT_SUGHRA' ile Şekl-i Evveli AKÎM ilân eder!"
        ),
        context_en=(
            "Plantinga's S5 Modal Ontological Argument: Minor A(Mumkina ʿĀmma) ['An unsurpassably great being is possibly instantiated (◇P)']; "
            "Major A(Darūriyya Muṭlaqa) ['Whatever is possibly maximally great exists necessarily (by S5: ◇□P → □P)']. "
            "Shamsiyya/Gelenbevî flags ADAM_FILIYYAT_SUGHRA (sterile), whereas al-Fārābī & S5 accept it!"
        ),
        figure=1,
        subject="Azamî Büyüklükte Varlık (Vâcib/Tanrı)",
        middle="Mümkün Varoluşta Bulunan (Bil-İmkân)",
        predicate="Bilfiil ve Zorunlu Olarak Var Olan",
        minor_form="A",
        minor_modality="mumkina_amma",
        major_form="A",
        major_modality="daruriyya_mutlaqa",
        minor_matter="nazariyyat",
        major_matter="evveliyat",
        causal_role="cause_reality_and_mind",
        equivocation_note_tr="İbn Sînâ ve Gelenbevî'nin 'imkândan bilfiil vâkîliğe geçilemez' kâidesi (Fi‘liyyet-i Suğrâ), Plantinga'nın S5 aksiyomu (◇□P → P) kabûl edilmediğinde argümanı doğrudan durdurur.",
        equivocation_note_en="Avicenna/Gelenbevî's Actuality Rule ('mere possibility in Minor cannot produce actuality') pinpoints why non-S5 systems reject Plantinga's inference.",
        modal_critique_points_tr=(
            "1. EKOL AYRIMI: Şemsiyye/Gelenbevî -> AKÎM (ADAM_FILIYYAT_SUGHRA), Qudamā’ -> AKÎM, Fârâbî İmkân -> MÜNTİC!",
            "2. Modern S5 aksiyomunun gücü (B + T = ◇□P → □P) tam da Fârâbî ekolünün İmkân öncülüne izin veren yapısına karşılık gelir; Gelenbevî ise B/S5'i 'hakîkat-i hariciyye' için yetersiz görür.",
            "3. Oppy'nin 'Parodi / Ters-Ontolojik Argüman'ı (mümkin olmayan mümkünlük simetrisi) Suğrâdaki simetrik imkâna karşı doğrudan Mu‘âraza kurar!",
        ),
        modal_critique_points_en=(
            "1. SHARPEST SCHOOL SPLIT: Shamsiyya/Gelenbevî = STERILE (ADAM_FILIYYAT_SUGHRA), Qudamāʾ = STERILE, al-Fārābī Imkān = PRODUCTIVE!",
            "2. Directly diagnoses why modern S5 proves Plantinga's conclusion once ◇∃x □P is granted, while classical Aristotelian/Avicennian syllogistic refuses ◇-minors.",
            "3. Graham Oppy's 'Reverse Ontological Parody' ('No maximally great being possibly exists') constructs an exact Muʿāraḍa counter-argument.",
        ),
        modern_bridge_tr="Modern S5 aksiyomu (◇□P → □P) ile İslâm mantığındaki Şekl-i Evvel 'Fi‘liyyet-i Suğrâ' şartının birebir tarihsel buluşma noktasıdır.",
        modern_bridge_en="Exact meeting point between S5 Modal Axiom (◇□P → □P) and Post-Classical Islamic Figure 1 Actuality condition.",
        counter_syllogism={
            "title_tr": "Oppy Ters-Ontolojik Mu‘ârazası (Mümkin-i Hâssa Simetrisi)",
            "title_en": "Oppy Reverse-Ontological Parody (Symmetrical ◇¬P Counter-Proof)",
            "figure": 1,
            "subject": "Azamî Büyüklükte Varlık",
            "middle": "Yokluğu Aklen Tasavvur Edilebilir / Mümkin Olan",
            "predicate": "Zorunlu Olarak Yok (İmkânsız)",
            "minor_form": "A",
            "minor_modality": "mumkina_amma",
            "major_form": "E",
            "major_modality": "daruriyya_mutlaqa",
            "ashari_counter_tr": "Eğer S5 ◇'dan □'ya geçiş veriyorsa, 'Tanrısız bir âlem mümkündür (◇¬P)' öncülü de aynı S5 mekanizmasıyla zorunlu yokluk verir (Mu‘âraza!).",
            "ashari_counter_en": "By S5 symmetry, if ◇¬□P is equally conceivable, it equally entails ¬P everywhere — producing a symmetrical Muʿāraḍa stalemate.",
        },
    ),
    "searle_chinese_room": ClassicalCaseStudy(
        id="searle_chinese_room",
        category="modern_analytic",
        tags=("searle", "chinese_room", "ai_mind", "urfiyya_amma", "daruriyya_mutlaqa", "fig2"),
        title_tr="John Searle — Çin Odası Argümanı (Sentaks vs. Semantik / AI Zihni)",
        title_en="John Searle — The Chinese Room Argument (Syntax vs. Semantics, Fig 2)",
        title_ar="حجة الغرفة الصينية لجون سيرل (النحو والدلالة في الذكاء الاصطناعي)",
        context_tr=(
            "Searle'ün meşhur AI felsefesi kıyâsı (Şekl-i Sânî): 'Her klasik bilgisayar programı çalıştığı sürece dâimâ yalnızca formel sentaks manipüle eder (Örfiyye-i Âmme); "
            "hiçbir gerçek zihinsel anlama (semantik) salt sentaks ile özdeş değildir (Zarûriyye-i Mutlaka).' Netîce: Bilgisayar programı salt çalıştığı sürece gerçek anlama sâhip değildir."
        ),
        context_en=(
            "Searle's Chinese Room in Figure 2 Camestres: Minor A(ʿUrfiyya ʿĀmma) ['Every running computer program perpetually operates via formal syntax while running']; "
            "Major E(Darūriyya Muṭlaqa) ['No genuine semantic understanding consists essentially in mere formal syntax']. Yields E(Dā’ima Muṭlaqa)."
        ),
        figure=2,
        subject="Bilgisayar Programı (Büyük Dil / Sembolik Model)",
        middle="Salt Formel Sentaks Manipülasyonu",
        predicate="Gerçek Anlama (Semantik İdrâk) Sâhibi",
        minor_form="A",
        minor_modality="urfiyya_amma",
        major_form="E",
        major_modality="daruriyya_mutlaqa",
        minor_matter="nazariyyat",
        major_matter="fitriyyat",
        causal_role="cause_reality_and_mind",
        equivocation_note_tr="Searle'ün 'oda içindeki operatör' (parça) ile 'bütün sistem' (bütün — Systems Reply) arasında orta terimin kapsamı değişirse Terkîb/Tafsîl (Composition/Division) iştirâkı doğar.",
        equivocation_note_en="Systems Reply claims equivocation on the subject: the human operator inside the room (part) vs. the total computational system (whole).",
        modal_critique_points_tr=(
            "1. Şekl-i Sânî (A-W2 + E-D1 -> E-D2): Netîce Dâime-i Mutlaka (veya Örfiyye) kuvvetiyle programın anlama sâhip olmadığını verir.",
            "2. E-D1 Kübrâsı 'Fıtriyyât/Evveliyyât' sayılmazsa (Systems Reply veya Turing İşlevselcileri Kübrâyı Men‘ ederse), tartışma Mâdde katmanına taşınır.",
            "3. Sentaksın Örfiyye-i Âmme (G_W — çalışma sürdükçe geçerli yasa) olarak kurulması programların fonksiyonel doğasını tam yansıtır.",
        ),
        modal_critique_points_en=(
            "1. Figure 2 yields universal E-D2 ruling out semantic understanding for purely syntactic systems.",
            "2. Functionalists & Systems Reply raise Man‘ on Major E-D1 ('Why couldn't the whole syntactic system instantiate semantics?').",
            "3. Modern LLM debates test whether scale/embodiment alters Minor or breaks Major.",
        ),
        modern_bridge_tr="Searle'ün 'Sentaks semantik için yeterli değildir' aksiyomunun Şekl-i Sânî Camestres formudur (G_W + □¬ → G¬).",
        modern_bridge_en="Translates Searle's 'Syntax is insufficient for semantics' into Figure 2 Camestres (G_W + □¬ ⊢ G¬).",
        counter_syllogism={
            "title_tr": "Sistem Cevabı (Systems Reply) Karşı Kıyâsı — İşlevsel Ortaya Çıkış",
            "title_en": "Systems Reply Counter-Syllogism — Emergent Whole System",
            "figure": 1,
            "subject": "Bütünleşik Çin Odası Sistemi",
            "middle": "Doğru Bağlamsal Semantik Tepki Veren",
            "predicate": "İşlevsel Anlayışa Sâhip",
            "minor_form": "A",
            "minor_modality": "urfiyya_amma",
            "major_form": "A",
            "major_modality": "mumkina_amma",
            "ashari_counter_tr": "Searle burada karşı Kübrâyı Men‘ ederek insan beyninin yalnız davranışla değil biyolojik nedensel güçle anladığını savunur.",
            "ashari_counter_en": "Searle blocks the Systems Reply Major by insisting behavioral equivalence yields at most mumkina, not real semantic causality.",
        },
    ),
    "gettier_jtb_knowledge": ClassicalCaseStudy(
        id="gettier_jtb_knowledge",
        category="modern_analytic",
        tags=("gettier", "epistemology", "jtb", "fig3", "bocardo", "wujudiyya_la_daima", "daima_mutlaqa"),
        title_tr="Edmund Gettier (1963) — Gerekçelendirilmiş Doğru İnanç ≠ Bilgi (Şekl-i Sâlis Bocardo)",
        title_en="Edmund Gettier (1963) — Counterexample to JTB = Knowledge (Fig 3 Bocardo)",
        title_ar="إدموند غيتيير ونقد تعريف المعرفة بالاعتقاد الصادق المبرر (الشكل الثالث)",
        context_tr=(
            "Gettier'in 3 sayfalık tarihî makalesinin tam Şekl-i Sâlis (Bocardo: O + A değil, A + O) kurgusu: "
            "'Her Gettier vakası (tesâdüfen doğru çıkan gerekçeli inanç) bilfiil/geçici olarak gerekçelendirilmiş doğru inançtır (Vücûdiyye-i Lâ-Dâime); "
            "bazı Gettier vakaları dâimâ gerçek bilgi değildir (O — Dâime-i Mutlaka).' Netîce: Bazı gerekçelendirilmiş doğru inançlar bilgi değildir (JTB ≠ Bilgi)!"
        ),
        context_en=(
            "Gettier's classic counterexample in Figure 3 Bocardo: Minor A(Wujūdiyya Lā-Dā’ima) ['Every Gettier case is contingently a Justified True Belief']; "
            "Major O(Dā’ima Muṭlaqa) ['Some Gettier case perpetually fails to be genuine Knowledge']. Yields O: 'Some JTB is not Knowledge!'"
        ),
        figure=3,
        subject="Gerekçelendirilmiş Doğru İnanç (JTB)",
        middle="Şans Eseri Doğru Çıkan Vakıa (Gettier Durumu)",
        predicate="Gerçek Bilgi (Episteme / İlm-i Yakînî)",
        minor_form="A",
        minor_modality="wujudiyya_la_daima",
        major_form="O",
        major_modality="daima_mutlaqa",
        minor_matter="musahedat",
        major_matter="fitriyyat",
        causal_role="sign_mind_only",
        equivocation_note_tr="Gettier vakasının gücü, tek bir cüz'î aksi misâlin ('Some') küllî 'Her JTB bilgidir' iddiasının tam nakîzi (Tenâkuz) olarak çalışmasından gelir.",
        equivocation_note_en="A single particular O-conclusion serves as the exact Tanāquḍ contradiction refuting the universal JTB definition.",
        modal_critique_points_tr=(
            "1. Şekl-i Sâlis Bocardo (A-C4 + O-D2): Suğrâ mûcebe ve fi‘liyye olduğu için Şekl-i Sâlis şerâitini tam sağlar ve cüz'iyye-i sâlibe (O) netîce verir!",
            "2. Netîcenin cüz'î (O) olması tesâdüf değil, Tanım/Hadd tenkidinde (Kavl-i Şârih in‘ikâsı) tek bir nakz misâlinin yeterli oluşunun burhânıdır.",
            "3. İslâm mantığındaki 'İlm' (yakîn-i câzim mutâbık sâbit) tanımındaki 'sâbit/mûcep' şartı tam da Gettier şansını dışlamak için konmuştur!",
        ),
        modal_critique_points_en=(
            "1. Figure 3 Bocardo works cleanly because Minor is affirmative & fiʿliyya (C4) and universal, delivering particular negative O.",
            "2. Refutes JTB via exact Tanāquḍ of a universal Kavl-i Şârih definition.",
            "3. Classical Islamic definitions of ʿIlm (certain, correspondent, and *fixed/non-accidental* belief) pre-emptively blocked Gettier luck.",
        ),
        modern_bridge_tr="Gettier'in JTB tanımına karşı epistemik şans (luck) örneğinin Şekl-i Sâlis Bocardo + Tenâkuz ile formel ispatıdır.",
        modern_bridge_en="Formalizes Gettier's anti-luck counterexample via Figure 3 Bocardo and immediate Tanāquḍ.",
    ),
    "frankfurt_alternative_possibilities": ClassicalCaseStudy(
        id="frankfurt_alternative_possibilities",
        category="modern_analytic",
        tags=("frankfurt", "pap", "free_will", "fig3", "waqtiyya_mutlaqa", "mutlaqa_amma"),
        title_tr="Harry Frankfurt — Alternatif İmkânlar İlkesi (PAP) Tenkidi (Şekl-i Sâlis Darapti)",
        title_en="Harry Frankfurt — Refuting Alternative Possibilities (PAP) via Fig 3 Darapti",
        title_ar="هاري فرانكفورت ونقض مبدأ الإمكانات البديلة بالشكل الثالث",
        context_tr=(
            "Frankfurt (1969 — Şekl-i Sâlis Darapti): 'Nörolog Black'in gözetlediği her Frankfurt senaryosu (seçim vaktinde müdahale gerekmeden kararın verildiği vakıa) "
            "muayyen seçim ânında alternatif imkândan yoksundur (Vaktiyye-i Mutlaka); her Frankfurt senaryosu bilfiil ahlâkî sorumluluk taşır (Mutlaka-i Âmme).' "
            "Netîce (Darapti -> I): Alternatif imkânı olmadığı hâlde ahlâken sorumlu olan failler vardır!"
        ),
        context_en=(
            "Frankfurt's 1969 counterexample to PAP in Figure 3 Darapti: Minor A(Waqtiyya Muṭlaqa) ['Every Frankfurt agent lacks alternative possibilities at choice instant t₀']; "
            "Major A(Mutlaqa ʿĀmma) ['Every such autonomous Frankfurt agent is actually morally responsible']. Yields I: 'Some morally responsible agent lacked alternatives!'"
        ),
        figure=3,
        subject="Alternatif İmkândan Yoksun Fâil (¬◇Alt)",
        middle="Frankfurt Senaryosu Fâili (Black Müdahalesiz)",
        predicate="Ahlâken Sorumlu (Mükellef)",
        minor_form="A",
        minor_modality="waqtiyya_mutlaqa",
        major_form="A",
        major_modality="mutlaqa_amma",
        minor_matter="mevhumat",
        major_matter="meshurat",
        causal_role="sign_mind_only",
        equivocation_note_tr="Frankfurt karşıtları (Flicker of Freedom savunucuları) 'karar öncesi niyet belirtisinin' küçük de olsa bir alternatif imkân bıraktığını söyleyerek Suğrâdaki □_{t0} tam yoksunluğunu Men‘ eder.",
        equivocation_note_en="'Flicker of Freedom' theorists apply Man‘ to Minor, arguing a tiny trigger signal remains an alternative possibility.",
        modal_critique_points_tr=(
            "1. Şekl-i Sâlis Darapti (A-T1 + A-A1 -> I-A1): Her iki öncül de küllî-mûcebe ve fi‘liyye olduğu için netîce I (Mutlaka-i Âmme) çıkar.",
            "2. Muayyen karar ânı t₀'daki yoksunluğun Vaktiyye-i Mutlaka (□_{t0}) ile ifade edilmesi Frankfurt'un zaman-indeksli yapısını birebir yakalar.",
            "3. Düşünce deneyine dayalı Mâdde (Vehmiyyât/Meşhûrât) Kelâmî 'teklîf/istiṭâ‘at' tartışmalarındaki 'mecbûrun teklîfi' itirâzıyla kıyaslanır.",
        ),
        modal_critique_points_en=(
            "1. Figure 3 Darapti (A-T1 + A-A1 -> I-A1) validly proves existence of an exception to universal PAP.",
            "2. Waqtiyya Muṭlaqa (□_{t0}) cleanly encodes absence of alternatives specifically at decision instant t₀.",
            "3. Connects directly with Kalām debates on istiṭāʿa (capacity before vs. simultaneous with action).",
        ),
        modern_bridge_tr="Frankfurt'un 'Moral Responsibility ¬→ Alternative Possibilities' teoreminin zaman-indeksli □_{t0} ve Şekl-i Sâlis Darapti modellemesidir.",
        modern_bridge_en="Encodes Frankfurt's counterexample to PAP using time-indexed □_{t0} (Waqtiyya Muṭlaqa) and Figure 3 Darapti.",
    ),

    # =========================================================================
    # C. MODERN PHILOSOPHY OF SCIENCE & AI CASES (3 cases)
    # =========================================================================
    "quantum_indeterminism_measurement": ClassicalCaseStudy(
        id="quantum_indeterminism_measurement",
        category="modern_science_ai",
        tags=("quantum", "indeterminism", "waqtiyya", "mumkina_khassa", "kopenhagen", "bohm"),
        title_tr="Kuantum Fiziği — Ölçüm Çöküşü ve İndeterminizm (Vaktiyye + Mümkin-i Hâssa)",
        title_en="Quantum Mechanics — Measurement Collapse & Indeterminism (Waqtiyya + Two-Sided Contingency)",
        title_ar="ميكانيكا الكم واللاتحديد عند القياس (الوقتية والممكنة الخاصة)",
        context_tr=(
            "Kopenhag yorumu (Şekl-i Evvel): 'Her kuantum sistemi ölçüm ânında [her zaman değil] zorunlu olarak tek bir özdeğere çöker (Vaktiyye); "
            "çöken her durum sonucu önceden zorunlu olmayıp iki taraflı mümkin/olasılıklıdır (Mümkin-i Hâssa).' Netîce: Ölçümde tek bir değer çıkışı Mümkin-i Hâssa veya Mümkin-i Âmme sınırındadır!"
        ),
        context_en=(
            "Copenhagen Quantum Measurement in Muwajjahāt: Minor A(Waqtiyya) ['Every quantum state collapses necessarily at measurement instant t₀, not always']; "
            "Major A(Mumkina Khāṣṣa) ['Every collapsed eigenstate outcome is two-sidedly contingent prior to t₀ (◇P ∧ ◇¬P)']. Yields Mumkina!"
        ),
        figure=1,
        subject="Kuantum Sistemi (Süperpozisyon Hâli)",
        middle="Ölçüm Anında Özdeğere Çöken Durum",
        predicate="İki Taraflı Olasılıklı Sonuç Veren (Born Kuralı)",
        minor_form="A",
        minor_modality="waqtiyya",
        major_form="A",
        major_modality="mumkina_khassa",
        minor_matter="mucerrebat",
        major_matter="nazariyyat",
        causal_role="sign_mind_only",
        equivocation_note_tr="Epistemik bilgisizlik (Klasik istatistik / Bohm gizli değişkenleri) ile ontolojik belirsizlik (Kopenhag indeterminizmi) karıştırılmamalıdır.",
        equivocation_note_en="Separates epistemic ignorance (Bohmian hidden variables) from genuine ontological two-sided contingency (◇P ∧ ◇¬P).",
        modal_critique_points_tr=(
            "1. Şekl-i Evvel (A-C5 + A-C7): Kübrâ Mümkin-i Hâssa (müteahhirîne göre C7 de vasfî olmayan kısma dâhil olup netîce mümkin-i âmme/hâssa düzeyinde kalır); yani deterministik (D1) sonuç asla çıkmaz!",
            "2. Vaktiyye-i Mutlaka / Vaktiyye operatörü tam olarak süperpozisyonun yalnız ölçüm anı t₀'da çöküşünü (t₀ dışı sürekli olmamayı) temsil eder.",
            "3. Bohm mekaniği / Çoklu Dünyalar Kübrâyı Mümkin-i Hâssadan Zarûriyye-i Mutlakaya çekerek karşı kıyâs kurar.",
        ),
        modal_critique_points_en=(
            "1. Figure 1 guarantees conclusion remains strictly within Possibility (no deterministic D1 conclusion can follow from a C7 Major).",
            "2. Waqtiyya precisely models temporal collapse confined to measurement time t₀ rather than prior unitary evolution.",
            "3. Deterministic Bohmian / Many-Worlds interpretations construct a Muʿāraḍa replacing C7 with D1.",
        ),
        modern_bridge_tr="Kuantum dalga fonksiyonunun üniter (G / deterministik) evrimi ile ölçüm anındaki (□_{t0} + ◇P ∧ ◇¬P) çöküşünü birleştiren tam formel dildir.",
        modern_bridge_en="Combines unitary temporal evolution with measurement-indexed collapse □_{t0} and Born-rule contingency (◇P ∧ ◇¬P).",
        counter_syllogism={
            "title_tr": "Bohmian Determinist Karşı Kıyâsı — Gizli Değişkenler (Şekl-i Evvel)",
            "title_en": "Bohmian Deterministic Counter-Syllogism — Hidden Variables",
            "figure": 1,
            "subject": "Kuantum Parçacığı + Dalga Fonksiyonu",
            "middle": "Schrödinger / Rehber Denklemine Tâbi Olan",
            "predicate": "Deterministik Yörünge İzleyen",
            "minor_form": "A",
            "minor_modality": "daima_mutlaqa",
            "major_form": "A",
            "major_modality": "daruriyya_mutlaqa",
            "ashari_counter_tr": "Bell eşitsizlikleri yerel gizli değişkenleri dışladığı için Bohm savunusu yerel-olmayan (non-local) şartıyla Suğrâyı korumaya çalışır.",
            "ashari_counter_en": "Bell's theorem forces any deterministic counter-syllogism to accept non-locality in the Middle term.",
        },
    ),
    "popper_falsifiability_science": ClassicalCaseStudy(
        id="popper_falsifiability_science",
        category="modern_science_ai",
        tags=("popper", "falsifiability", "philosophy_of_science", "muntashira_mutlaqa", "mashruta_amma", "fig2"),
        title_tr="Karl Popper — Bilimselliğin Ölçütü Olarak Yanlışlanabilirlik (Şekl-i Sânî)",
        title_en="Karl Popper — Falsifiability & Demarcation of Science (Fig 2)",
        title_ar="كارل بوبر ومعيار القابلية للتكذيب في فلسفة العلم (الشكل الثاني)",
        context_tr=(
            "Popper'ın Sınır Çizme (Demarcation) kriteri: 'Her hakikî bilimsel teori gayr-i muayyen bir sınama vaktinde zorunlu olarak "
            "potansiyel bir yanlışlayıcıya mâruz kalır (Münteşire-i Mutlaka); hiçbir dogmatik/her veriyle bağdaşan teori deneysel test sürdükçe yanlışlayıcı kabûl etmez (E — Meşrûta-i Âmme).' "
            "Netîce (Şekl-i Sânî): Her veriyle uyumlu dogmatik iddiâlar bilimsel teori değildir!"
        ),
        context_en=(
            "Popper's Demarcation in Figure 2 Camestres: Minor A(Muntashira Muṭlaqa) ['Every genuine scientific theory faces a potential falsifier at some test time']; "
            "Major E(Mashrūṭa ʿĀmma) ['No unfalsifiable dogma accepts empirical refutation while remaining unfalsifiable']. Yields universal E!"
        ),
        figure=2,
        subject="Deneysel Bilimsel Teori",
        middle="Potansiyel Yanlışlayıcı (Falsifier) Kabûl Eden",
        predicate="Her Mümkün Gözlemle Uyumlu Dogma (Sözde-Bilim)",
        minor_form="A",
        minor_modality="muntashira_mutlaqa",
        major_form="E",
        major_modality="mashruta_amma",
        minor_matter="nazariyyat",
        major_matter="fitriyyat",
        causal_role="cause_reality_and_mind",
        equivocation_note_tr="Duhem-Quine tezi gereği tek başına teori değil 'teori + yardımcı hipotezler ağı' test edildiği için orta terimde kapsama kayması tartışılır.",
        equivocation_note_en="Duhem-Quine holism warns that 'theory' vs. 'theory + auxiliary hypotheses' creates middle-term scope ambiguity.",
        modal_critique_points_tr=(
            "1. Şekl-i Sânî'de Suğrâ Münteşire-i Mutlaka (T2 — fi‘liyye) ve Kübrâ E(Meşrûta-i Âmme — mün‘akise) olduğu için kıyâs MÜNTİC çıkar!",
            "2. Popper'ın yanlışlamayı belirli tek bir tarihle kayıtlamayıp 'potansiyel test zamanı' olarak açık bırakması tam olarak Münteşire-i Mutlaka (∃t □_t) yapısındadır.",
            "3. İslâm mantığındaki 'Burhân vs. Safsata/Cedeli' ayırma geleneğinin modern bilim felsefesindeki sınır çizme karşılığıdır.",
        ),
        modal_critique_points_en=(
            "1. Figure 2 is productive because Minor is T2 (fiʿliyya) and Major E(W1) is among the 6 münʿakise modalities.",
            "2. Unspecified potential test horizon is modeled cleanly by Muntashira Muṭlaqa (∃t □_t).",
            "3. Connects Post-Classical Demarcation (Five Arts) with 20th-century Philosophy of Science.",
        ),
        modern_bridge_tr="Popper'ın modus tollens asimetrisinin (doğrulama değil yanlışlanabilirlik: ∃t □_t) Şekl-i Sânî ve altı mün‘akise kâidesiyle birleşimidir.",
        modern_bridge_en="Synthesizes Popper's modus tollens asymmetry with Figure 2 convertible E(Mashrūṭa ʿĀmma).",
    ),
    "ai_alignment_instrumental_convergence": ClassicalCaseStudy(
        id="ai_alignment_instrumental_convergence",
        category="modern_science_ai",
        tags=("ai_alignment", "bostrom", "omohundro", "urfiyya_khassa", "mashruta_amma", "fig1"),
        title_tr="Yapay Zekâ Hizalaması — Araçsal Yakınsama ve Hedef Koruma (Örfiyye-i Hâssa)",
        title_en="AI Alignment — Instrumental Convergence & Goal-Preservation (Fig 1)",
        title_ar="محاذاة الذكاء الاصطناعي وتقارب الأهداف الأداتية في المنطق الجهوي",
        context_tr=(
            "Omohundro & Bostrom'un AI Güvenliği tezi: 'Her gelişmiş otonom ajan (AI), bir nihaî hedef fonksiyonunu maksimize ettiği sürece "
            "dâimâ kaynak ve kapanmama (self-preservation) arar [fakat zâtî olarak değil, dışsal hizalamayla değişebilir — Örfiyye-i Hâssa]; "
            "kaynak ve kapanmama arayan her ajan, bu arayış sürdükçe zorunlu olarak güç artırımına yönelir (Meşrûta-i Âmme).' "
            "Netîce: Örfiyye-i Âmme (düşük lâ-devâmı hazfedilmiş vasfî düzenlilik) — yani düzeltilebilir ama hizalanmazsa tehlikeli!"
        ),
        context_en=(
            "Omohundro-Bostrom AI Alignment thesis in Figure 1: Minor A(ʿUrfiyya Khāṣṣa) ['Every autonomous optimizer, while optimizing fixed goal U, resists shutdown (not essentially)']; "
            "Major A(Mashrūṭa ʿĀmma) ['Any shutdown-resisting agent necessarily exhibits instrumental power-seeking while doing so']. Yields ʿUrfiyya ʿĀmma (G_W)!"
        ),
        figure=1,
        subject="Otonom Yapay Zekâ Ajanı (AI)",
        middle="Hedef Uğruna Kapanmaya Direnen Sistem",
        predicate="Araçsal Güç Arayan (Instrumental Convergence)",
        minor_form="A",
        minor_modality="urfiyya_khassa",
        major_form="A",
        major_modality="mashruta_amma",
        minor_matter="nazariyyat",
        major_matter="evveliyat",
        causal_role="cause_reality_and_mind",
        equivocation_note_tr="Suğrâdaki lâ-devâm ('eğitim/düzeltme ile hedef değiştirilebilir') kaydı kritik emniyet noktasıdır; AI'nın 'zâtî/mutlak zorunlu' (D1) güç-aradığı iddiası yanlış olur!",
        equivocation_note_en="Minor's lā-dawām clause prevents fatalism: power-seeking is NOT essential (D1), only contingent upon the current uncorrigibility objective (waṣf).",
        modal_critique_points_tr=(
            "1. Şekl-i Evvel (C2 + W1 -> W2 Örfiyye-i Âmme): Şekl-i Evvel kâidesince Kübrâ vasfî (W1) iken, netîce Suğrânın vasfî devamlılığını alıp lâ-devâmı hazfeder!",
            "2. Bu nedenle hizalama araştırmaları (Corrigibility / RLHF / MechInterp) ajanların 'vasfî unvânını' (W_S) değiştirerek araçsal direnci kırabileceğini gösterir.",
            "3. İslâm mantığındaki 'Vasfî vs. Zâtî' ayrımının modern AI güvenliği ve ajans teorisine doğrudan tatbîkidir.",
        ),
        modal_critique_points_en=(
            "1. Figure 1 yields ʿUrfiyya ʿĀmma (W2): because Major is W1, Minor's lā-dawām is stripped while waṣfī lawfulness remains!",
            "2. Corrigibility research targets the waṣf condition W_S itself rather than fighting an impossible D1 essence.",
            "3. Showcases direct modern utility of Post-Classical waṣfī vs. dhātī modal scoping.",
        ),
        modern_bridge_tr="Bostrom'un 'Orthogonality & Instrumental Convergence' tezinin G_W ∧ F¬ (Örfiyye-i Hâssa) + □_W (Meşrûta-i Âmme) formalizasyonudur.",
        modern_bridge_en="Formalizes Bostrom's Instrumental Convergence using G_W ∧ F¬ (controllable policy regime) and □_W rational agency.",
    ),
}
