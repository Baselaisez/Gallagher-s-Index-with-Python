"""Deep Muwajjahāt Qiyās Analysis & Classical Kalām / Falsafa Critique Engine.

Performs 6-layer modal critique on any syllogism — including famous classical arguments
such as al-Nasafī's Ruʾyatullāh syllogism, Hudūth al-ʿĀlam, Avicenna's Contingent-World
argument, and Gelenbevî's Lunar Eclipse (Vaktiyye + Meşrûta) proof:
  1. Multi-school formal verdict (Shamsiyya/Gelenbevî, Qudamāʾ, Al-Fārābī)
  2. Full 15x15 = 225 modal sensitivity sweep (Necessity / Actuality / Possibility / Sterile)
  3. Automated modal & quantifier attack vectors (İtirâzât / Nakz Noktaları)
  4. Epistemic Matter & Five Arts audit (Burhān vs Cedel vs Hitābet vs Safsata/Equivocation)
  5. Minimal 1-edit repairs if sterile
  6. Rival counter-syllogism modal clash (e.g., Nasafī Fig. 1 vs. Muʿtazilī Fig. 2)
"""

from __future__ import annotations

from dataclasses import replace

from .case_library import CASE_CATEGORIES, ClassicalCaseStudy, EXTENDED_CASES
from .tahdhib_cases import TAHDHIB_AND_JUMAL_CASES
from .sahaif_and_risaleler import SAHAIF_AND_RISALELER_CASES
from .epistemology import BurhanAnalyzer
from .modalities import ALL_CORE_MODALITY_IDS, MODALITIES, ModalityLattice
from .modern_bridge import ModernModalBridge
from .propositions import Form, Proposition
from .semantics import SemanticModelChecker
from .syllogism import Figure, LogicSchool, QiyasEngine, Syllogism


CLASSICAL_CASES: dict[str, ClassicalCaseStudy] = {
    "nasafi_ruyatullah": ClassicalCaseStudy(
        id="nasafi_ruyatullah",
        title_tr="Nesefî / Eş‘arî — Ru'yetullah Kıyâsı (Allah'ın Görülmesi)",
        title_en="Al-Nasafī / Ashʿarī — Ruʾyatullāh (Beatific Vision) Syllogism",
        title_ar="قياس النسفي والأشعري في رؤية الله تعالى",
        context_tr=(
            "Akâidü'n-Nesefî ve Şerhu'l-Akâid (Teftâzânî): 'Allah mevcuttur (Suğrâ); her mevcut görülebilir (Kübrâ); "
            "o halde Allah görülebilir (Netîce).' Müveccehât mantığı bu kıyâsın tam olarak neyi ispat ettiğini ve nereden tenkit edilebileceğini cerrah hassasiyetiyle ortaya koyar."
        ),
        context_en=(
            "Al-ʿAqāʾid al-Nasafiyya & Sharḥ al-ʿAqāʾid (al-Taftāzānī): 'Allah is existent (Minor); every existent can be seen (Major); "
            "therefore Allah can be seen (Conclusion).' Muwajjahāt analysis reveals precisely what this proves and every modal/epistemic attack point."
        ),
        figure=1,
        subject="Allah",
        middle="Mevcut",
        predicate="Mer'î (Görülen)",
        minor_form="A",
        minor_modality="daruriyya_mutlaqa",
        major_form="A",
        major_modality="mumkina_amma",
        minor_matter="evveliyat",
        major_matter="nazariyyat",
        causal_role="cause_reality_and_mind",
        equivocation_note_tr=(
            "İştirâk-ı Lafz / Teşkîk Tenkidi: 'Mevcut' (vücûd) lafzı Vâcib (Allah) ile mümkinât (cisimler) hakkında mütevâtî değil, "
            "teşkîkî veya müşterek ise orta terim (hadd-i evsat) anlamca tekerrür etmez; kıyâs sûreten geçerli kalsa da mâddeten safsataya (iştirâk) düşer."
        ),
        equivocation_note_en=(
            "Equivocation / Tashkīk Critique: If 'Existent' (wujūd) is not univocal (mutawāṭiʾ) across Necessary Being and contingent bodies, "
            "the middle term splits in meaning (ishtirāk al-lafẓ), degrading the proof materially even when formally valid."
        ),
        modal_critique_points_tr=(
            "1. İmkân vs. Vukû Ayrımı (Mümkin-i Âmme): Kübrâ 'görülebilir' (mümkin-i âmme) olduğu için Şekl-i Evvel netîcesi de yalnızca 'Allah bi'l-imkân görülebilir' (mümkin-i âmme) çıkar; bi'l-fiil görmeyi (mutlaka-i âmme / vukû) asla ispat etmez! Vukû için Teftâzânî'nin belirttiği gibi naklî delil gerekir.",
            "2. Külliyyet-i Kübrâ Saldırısı (Mu‘tezilî Tenkidi): Mu‘tezile 'Her mevcut değil, yalnız bazı mevcutlar (cisimler) görülebilir' der. Kübrâ A'dan I'ya (cüz'iyye) düşerse Şekl-i Evvel JUZIYYAT_KUBRA illetiyle tamamen akîm olur!",
            "3. Vasfiyye / Şart Kaydı (Meşrûta Tenkidi): Kübrâ 'Her mevcut, cisim ve mukâbil olduğu sürece görülebilir' (vasfî/meşrûta) şeklinde kayıtlanırsa, orta terim 'mevcut'tan 'cisim-mevcut'a kayar; Suğrâ ile ittisâl kopar.",
            "4. Mümkin-i Hâssa İnceliği: Kübrâ mümkin-i hâssa (görülmesi de görülmemesi de mümkin) okunursa, netîce Allah hakkında hem âhirette görülebilmeyi hem dünyada görülmemeyi bir arada tutarlı kılar.",
            "5. Madde-i Kıyas Tenkidi (Mevâdd-ı Edille): Kübrânın ('Her mevcut görülebilir') kendisi bedîhî (evvelî) değildir; mücerrebât yoluyla sadece cisimler gözlemlendiğinden, sebr ü taksîm (kıyâs-ı mukassem) ile desteklenmezse kıyâs Burhân değil Cedel/Hitâbet derecesinde kalır.",
        ),
        modal_critique_points_en=(
            "1. Possibility vs. Actuality (Mumkina ʿĀmma): Because Major is mumkina_amma ('can be seen'), Fig. 1 concludes ONLY non-impossibility (mumkina_amma), NEVER actual occurrence (mutlaqa_amma / wuqūʿ). Scriptural proof is still required for actual vision.",
            "2. Universal-Major Attack (Muʿtazilī Critique): Restricting Major to 'Some existents (bodies) can be seen' (Form I) triggers JUZIYYAT_KUBRA, rendering Fig. 1 formally sterile.",
            "3. Waṣfī / Conditional Shift: Adding 'qua corporeal/facing' (mashrūṭa restriction) alters the middle term from 'Existent' to 'Corporeal Existent', breaking middle-term unity.",
            "4. Two-Sided Contingency (Mumkina Khāṣṣa): Reading Major as mumkina_khassa cleanly reconciles visibility in the Hereafter with invisibility in this world.",
            "5. Epistemic Matter Audit: Major is not an axiom (evvelî); empirical observation only covers bodies, so without a valid Qiyās al-Muqassam (sabr wa-taqsīm) grounding existence as the sole cause of visibility, the argument drops from Burhān to Cedel/Hitābet.",
        ),
        counter_syllogism={
            "title_tr": "Mu‘tezilî Karşı-Kıyâsı (Şekl-i Sânî — Camestres/Cesare)",
            "title_en": "Muʿtazilī Counter-Syllogism (Figure 2 — Camestres/Cesare)",
            "figure": 2,
            "subject": "Allah",
            "middle": "Mukâbil (Yönde/Cisim)",
            "predicate": "Mer'î (Görülen)",
            "minor_form": "E",
            "minor_modality": "daruriyya_mutlaqa",
            "major_form": "A",
            "major_modality": "daruriyya_mutlaqa",
            "ashari_counter_tr": (
                "Eş‘arî/Nesefî'nin Müveccehât Cevabı: Mu‘tezile 'Her görülen zarûreten mukâbildir' (D1) diyerek 'Allah zarûreten görülemez' (E-D1) çıkarır. "
                "Eğer Kübrâ 'âdeten/bilfiil' (mutlaka-i âmme) derecesine indirilirse, Şekl-i Sânî 'zarûreten imkânsız' (D1) değil yalnız 'dâime' çıkarır; "
                "eğer Kübrâ 'bazı görülenler (dünyada görülenler) mukâbildir' (I) yapılırsa Mu‘tezilî kıyâsı JUZIYYAT_KUBRA ile tamamen çöker!"
            ),
            "ashari_counter_en": (
                "Ashʿarī/Nasafī Muwajjahāt Counter-Attack: Muʿtazilīs need Major A(daruriyya_mutlaqa) to derive E(daruriyya_mutlaqa) (impossibility of vision). "
                "Downgrading Major from necessity to customary actuality (mutlaqa_amma) drops the conclusion from impossibility (daruriyya) to factual non-occurrence (daima); "
                "restricting Major to Form I ('some seen things') destroys the counter-argument completely via JUZIYYAT_KUBRA."
            ),
        },
    ),
    "kalam_huduth": ClassicalCaseStudy(
        id="kalam_huduth",
        title_tr="Kelâm — Âlemin Hudûsu Kıyâsı (Burhân-ı Gelenbevî s. 510)",
        title_en="Kalām — Origination of the World (Hudūth al-ʿĀlam, Gelenbevî p. 510)",
        title_ar="قياس حدوث العالم (كل جسم مؤلف وكل مؤلف حادث)",
        context_tr=(
            "Gelenbevî'nin Şekl-i Evvel örneği: 'Her cisim mü'elleftir (bileşik/mütegayyir); her mü'ellef hâdistir; o halde her cisim hâdistir.'"
        ),
        context_en=(
            "Gelenbevî's canonical Figure 1 example (p. 510): 'Every body is composite; every composite is originated; therefore every body is originated.'"
        ),
        figure=1,
        subject="Cism (Âlem)",
        middle="Mü'ellef (Mütegayyir)",
        predicate="Hâdis",
        minor_form="A",
        minor_modality="daima_mutlaqa",
        major_form="A",
        major_modality="daruriyya_mutlaqa",
        minor_matter="musahedat",
        major_matter="nazariyyat",
        causal_role="cause_reality_and_mind",
        equivocation_note_tr="Filozofların 'hudûs-i zâtî' vs. Kelâmcıların 'hudûs-i zamânî' ayrımı orta/büyük terimde anlam kaymasına yol açabilir.",
        equivocation_note_en="Philosophers' essential origination (hudūth dhātī) vs. theologians' temporal origination (hudūth zamānī) creates a subtle ambiguity in 'Hâdis'.",
        modal_critique_points_tr=(
            "1. Suğrâ dâime-i mutlaka ve Kübrâ zarûriyye-i mutlaka olduğunda netîce zarûriyye-i mutlaka (D1) olur.",
            "2. Kübrâ vasfî (meşrûta-i âmme: 'mütegayyir olduğu sürece hâdis') yapılırsa, Gelenbevî s. 536 kâidesiyle Suğrâdaki dâimelik (D2) netîceye taşınır ve netîce dâime-i mutlaka olur.",
            "3. Eğer Suğrâ 'bi'l-imkân mütegayyir' (mümkin-i âmme) derecesine zayıflatılırsa, Şekl-i Evvel ADAM_FILIYYAT_SUGHRA ile akîm kalır (İbn Sînâ/Gelenbevî mezhebinde; Fârâbî'de müntic kalır!).",
        ),
        modal_critique_points_en=(
            "1. With Minor=daima_mutlaqa and Major=daruriyya_mutlaqa, Figure 1 yields strong A(daruriyya_mutlaqa).",
            "2. If Major is weakened to waṣfī mashruta_amma, Gelenbevî's p. 536 rule transfers Minor's perpetuity (daima_mutlaqa).",
            "3. If Minor is weakened to mere possibility (mumkina_amma), Shamsiyya/Gelenbevî marks it sterile (ADAM_FILIYYAT_SUGHRA), while al-Fārābī bi-l-imkān keeps it productive!",
        ),
    ),
    "ibn_sina_wajib_mumkin": ClassicalCaseStudy(
        id="ibn_sina_wajib_mumkin",
        title_tr="İbn Sînâ — Mümkinü'l-Vücûd ve Mümkin Suğrâ Tuzağı",
        title_en="Avicenna — Contingent World & The 'Mumkina Minor' Trap",
        title_ar="قياس ابن سينا في احتياج الممكن إلى العلة ومزلق الصغرى الممكنة",
        context_tr=(
            "Klasik bir müveccehât hatâsı örneği: 'Âlem bi'l-imkân mümkündür' şeklinde mümkin-i âmme suğrâ kurulursa Şekl-i Evvel çöker! "
            "Doğru kuruluş: 'Âlem zarûreten (D1) mümkinü'l-vücûd vasfına sahiptir; her mümkinü'l-vücûd zarûreten illete muhtaçtır.'"
        ),
        context_en=(
            "A famous Muwajjahāt pitfall: framing the minor with modality mumkina_amma ('World is possibly contingent') breaks Fig. 1 (ADAM_FILIYYAT_SUGHRA)! "
            "The valid Avicennian formulation places 'contingency' inside the middle term with modality daruriyya_mutlaqa."
        ),
        figure=1,
        subject="Âlem",
        middle="Mümkinü'l-Vücûd",
        predicate="İllete Muhtaç",
        minor_form="A",
        minor_modality="mumkina_amma",
        major_form="A",
        major_modality="daruriyya_mutlaqa",
        minor_matter="nazariyyat",
        major_matter="evveliyat",
        causal_role="cause_reality_and_mind",
        equivocation_note_tr="'İmkân' kelimesini önerme ciheti (modality) ile mahmûl kavramı (predicate term) arasında karıştırmak en yaygın mantık hatâsıdır.",
        equivocation_note_en="Confusing contingency as a propositional modality (jiha) vs. as a predicate term (maḥmūl) is the classic trap here.",
        modal_critique_points_tr=(
            "1. Bu kuruluşta Suğrâ mümkin-i âmme olduğundan Şemsiyye/Gelenbevî'ye göre Şekl-i Evvel AKÎM (ADAM_FILIYYAT_SUGHRA) çıkar!",
            "2. Oysa Fârâbî (bi'l-imkân) mezhebinde aynı kıyâs müntictir — iki okulun farkını doğrudan gösterir.",
            "3. Suğrâyı mutlaka-i âmme veya zarûriyye-i mutlakaya ('Âlem bilfiil/zarûreten mümkinü'l-vücûddur') yükselttiğimizde kıyâs tam bir Burhân-ı Limmî'ye dönüşür!",
        ),
        modal_critique_points_en=(
            "1. With Minor modality = mumkina_amma, Shamsiyya/Gelenbevî rejects Fig. 1 (ADAM_FILIYYAT_SUGHRA).",
            "2. Under al-Fārābī bi-l-imkān it succeeds — cleanly demonstrating the Avicenna vs. Fārābī divergence.",
            "3. Repairing Minor modality to mutlaqa_amma or daruriyya_mutlaqa ('World is actually/necessarily a contingent-being') converts it into a sound Burhān Limmī.",
        ),
    ),
    "gelenbevi_eclipse": ClassicalCaseStudy(
        id="gelenbevi_eclipse",
        title_tr="Gelenbevî (s. 536) — Ay Tutulması (Vaktiyye + Meşrûta) Lâ-Devâm Hazfi",
        title_en="Gelenbevî (p. 536) — Lunar Eclipse (Waqtiyya + Mashrūṭa) Stripping Rule",
        title_ar="مثال الكلنبوي في الخسوف (الوقتية مع المشروطة العامة وحذف اللادوام)",
        context_tr=(
            "Gelenbevî s. 536'nın meşhur örneği: 'Her Ay haylûlet vaktinde zorunlu olarak [dâimâ değil] tutulur (Vaktiyye); "
            "her tutulan, tutulması devam ettikçe zorunlu olarak karanlıktır (Meşrûta-i Âmme).' Netîcede Suğrânın lâ-devâmı hazf edilerek Vaktiyye-i Mutlaka çıkar!"
        ),
        context_en=(
            "Gelenbevî's p. 536 textbook case: Minor is Waqtiyya (with non-perpetuity), Major is Mashrūṭa ʿĀmma. "
            "Because Major lacks lā-dawām, Minor's lā-dawām MUST be stripped, yielding Waqtiyya Muṭlaqa (not Waqtiyya Khāṣṣa)!"
        ),
        figure=1,
        subject="Kamer (Ay)",
        middle="Münkasif (Tutulan)",
        predicate="Muzlim (Karanlık)",
        minor_form="A",
        minor_modality="waqtiyya",
        major_form="A",
        major_modality="mashruta_amma",
        minor_matter="hadsiyyat",
        major_matter="evveliyat",
        causal_role="cause_reality_and_mind",
        equivocation_note_tr="Suğrâdaki 'dâimâ değil' (lâ-devâm) kaydını netîceye taşımak klasik bir müveccehât hatâsıdır; zîrâ Ay tutulma dışında başka bir sebeple de karanlık olabilir!",
        equivocation_note_en="Carrying Minor's lā-dawām into the conclusion is invalid: the Moon could remain dark for another reason outside eclipse!",
        modal_critique_points_tr=(
            "1. Netîce Vaktiyye (C5) değil, lâ-devâmı hazfedilmiş Vaktiyye-i Mutlaka (T1) olur (Gelenbevî s. 536).",
            "2. Kübrâ Meşrûta-i Hâssa (C1) yapılsaydı, o zaman Kübrânın kendi lâ-devâmı netîceye eklenerek tekrar Vaktiyye (C5) elde edilirdi.",
            "3. Kübrâ Örfiyye-i Âmme (W2 — zarûretsiz) yapılsaydı, Suğrâdaki mahsûs zarûret de hazfedilerek netîce Mutlaka-i Âmmeye düşerdi.",
        ),
        modal_critique_points_en=(
            "1. Conclusion is Waqtiyya Muṭlaqa (T1), NOT Waqtiyya Khāṣṣa (C5), because Minor's lā-dawām is stripped (Gelenbevî p. 536).",
            "2. Upgrading Major to Mashrūṭa Khāṣṣa (C1) re-introduces Major's lā-dawām, restoring Waqtiyya (C5).",
            "3. Weakening Major to ʿUrfiyya ʿĀmma (W2) strips Minor's peculiar necessity as well, dropping the conclusion to Mutlaqa ʿĀmma.",
        ),
    ),
    "razi_katibi_aks_daruriyya": ClassicalCaseStudy(
        id="razi_katibi_aks_daruriyya",
        title_tr="Râzî vs. Kâtibî — Şekl-i Sânî ve Meşrûta-i Hâssa Lâ-Devâm Tartışması",
        title_en="Rāzī vs. Kātibī — Figure 2 & Mashrūṭa Khāṣṣa Lā-Dawām Debate",
        title_ar="مناقشة الرازي والكاتبي في الشكل الثاني والمشروطة الخاصة",
        context_tr=(
            "Şemsiyye ve Tahrîr'de tartışılan klasik misâl: 'Her kâtip yazı yazdığı sürece zarûreten parmağını hareket ettirir (lâ-dâimâ — Meşrûta-i Hâssa); "
            "hiçbir sâkin (duran), sükûneti devam ettikçe parmağını hareket ettirmez (Meşrûta-i Hâssa).' Şekl-i Sânî (Cesare/Camestres) netîcesinde "
            "Kübrâdaki lâ-devâmın düşüp düşmeyeceği (Meşrûta-i Hâssa vs. Meşrûta-i Âmme) Kâtibî tarafından dakîk şerh edilir."
        ),
        context_en=(
            "Canonical Taḥrīr / Shamsiyya puzzle: Minor is A(Mashrūṭa Khāṣṣa) ['Writer moves fingers while writing, not always'], "
            "Major is E(Mashrūṭa Khāṣṣa) ['Stationary person never moves fingers while stationary, not always']. "
            "Figure 2 requires ʿAks of the E-major, showcasing why lā-dawām behaves asymmetrically under conversion."
        ),
        figure=2,
        subject="Kâtib (Yazar)",
        middle="Müteharrikü'l-Esâbi‘ (Parmağı Hareketli)",
        predicate="Sâkin (Hareketsiz)",
        minor_form="A",
        minor_modality="mashruta_khassa",
        major_form="E",
        major_modality="mashruta_khassa",
        minor_matter="evveliyat",
        major_matter="evveliyat",
        causal_role="sign_mind_only",
        equivocation_note_tr="Yazma hâli zâtî değil vasfî şarttır; zâtî zarûret (Zarûriyye-i Mutlaka) varmış gibi Kübrâyı veya Suğrâyı genişletmek Râzî-Kâtibî ihtilâfındaki başlıca galattır.",
        equivocation_note_en="Writing is a descriptive condition (waṣfī), not essential necessity (dhātī). Treating waṣfī necessity as perpetual induces error in conversion.",
        modal_critique_points_tr=(
            "1. Şekl-i Sânî'de (E + A / A + E) netîce her iki mukaddimenin vasfî şartı sebebiyle Meşrûta-i Âmmeye / Lâ-Dâimeye göre incelenir.",
            "2. Mütekaddimîn (Qudamā’) ile Müteahhirîn (Şemsiyye/Gelenbevî) ekolleri Şekl-i Sânîdeki lâ-devâm aktarımında nüans gösterir.",
            "3. Aksi ispatta E(Meşrûta-i Hâssa)'nın aks-i müstevîsi Hîniyye-i Lâ-Dâime ilavesiyle Meşrûta-i Hâssa olarak korunur.",
        ),
        modal_critique_points_en=(
            "1. In Figure 2, Camestres/Cesare with two Mashrūṭa Khāṣṣa premises requires tracking how conversion affects lā-dawām.",
            "2. Shamsiyya/Gelenbevî and Qudamāʾ schools can diverge when subject possibility (ḥaqīqiyya) is tested on E-conversions.",
            "3. Immediate conversion of E(Mashrūṭa Khāṣṣa) retains Mashrūṭa Khāṣṣa via ḥīnī non-perpetuity.",
        ),
    ),
    "ghazali_tahafut_fire": ClassicalCaseStudy(
        id="ghazali_tahafut_fire",
        title_tr="Gazzâlî (Tehâfüt — 17. Mesele) — Ateş ve Pamuğun Yanması (Zorunluluk vs. Âdet)",
        title_en="Al-Ghazālī (Tahāfut 17th Discussion) — Fire & Burning (Necessity vs. Habit)",
        title_ar="مسألة اقتران النار بالاحتراق في تهافت الفلاسفة للغزالي",
        context_tr=(
            "Felâsife: 'Ateşle temas eden her pamuk tabiatı gereği zorunlu olarak yanar (Zarûriyye-i Mutlaka).' "
            "Gazzâlî ise tecrübenin (Mücerrebât) sâdece 'beraberliği' (iktirân) verdiğini, zorunlu illiyeti (Zarûriyye) vermediğini; "
            "gerçek cihetin Vücûdiyye-i Lâ-Zarûriyye / İmkân-ı Âm veya Küllî Âdet (Vaktiyye/Örfiyye) olduğunu savunur."
        ),
        context_en=(
            "Philosophers claim fire necessarily burns cotton (Darūriyya Muṭlaqa). Al-Ghazālī objects that empirical observation (Tajribiyyāt) "
            "only establishes conjunction (iqtirān), not essential necessity, downgrading the Major to Wujūdiyya Lā-Darūriyya or Mumkina ʿĀmma."
        ),
        figure=1,
        subject="Ateşe Temas Eden Pamuk",
        middle="Ateşle Bitişen Cisim",
        predicate="Yanan (Muhterik)",
        minor_form="A",
        minor_modality="mutlaqa_amma",
        major_form="A",
        major_modality="wujudiyya_la_daruriyya",
        minor_matter="musahedat",
        major_matter="mucerrebat",
        causal_role="sign_mind_only",
        equivocation_note_tr="İktirân-ı âdî (peş peşe gelme) ile illiyet-i zarûriyye-i zâtiyye arasındaki fark göz ardı edilirse, Burhân-ı İnnî yanlışlıkla Burhân-ı Limmî sanılır.",
        equivocation_note_en="Conflating habitual conjunction (iqtirān) with essential necessity mistakes an epistemic innī sign for an ontological limmī cause.",
        modal_critique_points_tr=(
            "1. Kübrâ Vücûdiyye-i Lâ-Zarûriyye (M3) iken netîce ancak Mutlaka-i Âmme (M1) olur; zorunlu (Zarûriyye) çıkmaz!",
            "2. Felâsife Kübrâyı Zarûriyye-i Mutlaka (D1) varsayarsa netîce Zarûriyye görünür; fakat Gazzâlî buna Men‘ (Mâdde: Mücerrebât ≠ Evveliyyât) uygular.",
            "3. Mucize hâlinde (Hz. İbrâhîm'in ateşi) Kübrânın lâ-zarûret kaydı semantik olarak doğrulanır.",
        ),
        modal_critique_points_en=(
            "1. With Major = Wujūdiyya Lā-Darūriyya (M3), Figure 1 strips non-necessity and yields Mutlaqa ʿĀmma (M1), never Darūriyya!",
            "2. If philosophers assert Darūriyya Muṭlaqa (D1), al-Ghazālī blocks (Man‘) the Major on epistemic matter grounds (Mucerrebat vs. Evveliyat).",
            "3. Even when predictive, causal inference remains Burhān Innī unless an essential principle bridges mind and reality.",
        ),
        counter_syllogism={
            "title_tr": "Eş‘arî / Gazzâlî Karşı Kıyâsı (Kudret-i İlâhiyye & İmkân)",
            "title_en": "Ghazālī's Counter-Syllogism (Contingency of Conjunction)",
            "label_tr": "Eş‘arî / Gazzâlî Karşı Kıyâsı (Kudret-i İlâhiyye & İmkân)",
            "label_en": "Ghazālī's Counter-Syllogism (Contingency of Conjunction)",
            "figure": 1,
            "subject": "Ateşe Temas Eden Pamuk",
            "middle": "Kadîr-i Muhtâr'ın Âdetle Yarattığı Hadise",
            "predicate": "Yanmaması Aklen Mümkin (Câiz)",
            "minor_form": "A",
            "minor_modality": "mutlaqa_amma",
            "major_form": "A",
            "major_modality": "mumkina_amma",
            "ashari_counter_tr": (
                "Gazzâlî, ateşteki yanma iktirânının zâtî zarûret değil İlâhî âdet (mümkin) olduğunu gösterir; "
                "Kübrâ Mutlaka-i Âmmeye indirilince netîce de zorunluluk iddiâsını kaybeder."
            ),
            "ashari_counter_en": (
                "Al-Ghazālī demonstrates that causal conjunction is contingent upon Divine Will rather than essential necessity; "
                "weakening the Major removes essential necessity from the conclusion."
            ),
        },
    ),
    "ibn_sina_immaterial_soul": ClassicalCaseStudy(
        id="ibn_sina_immaterial_soul",
        title_tr="İbn Sînâ — Nefs-i Nâtıkanın Mücerredliği (Cismânî Olmadığı) Burhânı",
        title_en="Ibn Sīnā — Immateriality of the Rational Soul (Burhān Limmī)",
        title_ar="برهان ابن سينا على تجرد النفس الناطقة",
        context_tr=(
            "İşârât ve Şifâ'dan klasik felsefe kıyâsı: 'Her nefs-i nâtıka küllî ma‘kûlleri bilfiil veya bilkuvve kabul eder (Zarûriyye); "
            "küllî ma‘kûlleri kabul eden hiçbir şey cisim/cisimde müntabi‘ değildir (Zarûriyye-i Mutlaka).' Netîce: Nefs cisim değildir (Celâre / Celarent, E-Zarûriyye)."
        ),
        context_en=(
            "Ibn Sīnā's classic Celarent demonstration: Minor is A(Darūriyya Muṭlaqa) ['Every rational soul receives universal intelligibles'], "
            "Major is E(Darūriyya Muṭlaqa) ['Nothing receiving universals is divisible/corporeal']. Yields E(Darūriyya Muṭlaqa)."
        ),
        figure=1,
        subject="Nefs-i Nâtıka",
        middle="Küllî Ma‘kûlleri Kabul Eden",
        predicate="Cisim (Bölünebilir Heyûlânî)",
        minor_form="A",
        minor_modality="daruriyya_mutlaqa",
        major_form="E",
        major_modality="daruriyya_mutlaqa",
        minor_matter="evveliyat",
        major_matter="nazariyyat",
        causal_role="cause_reality_and_mind",
        equivocation_note_tr="Kelâmî/maddî itirazlarda 'küllîyi kabul' bölünmez tek nokta anlamında mı yoksa soyut temsil anlamında mı kullanıldığına dikkat edilir.",
        equivocation_note_en="Debates center on whether 'receiving universals' entails mathematical indivisibility or conceptual abstraction (equivocation check).",
        modal_critique_points_tr=(
            "1. Şekl-i Evvel Celarent (A-D1 + E-D1 -> E-D1): Şeklen ve ciheten tam burhânî kuvvet taşır.",
            "2. Mâdde analizinde Kübrâ 'Nazarîyat' (ispatlanmış teorem) olduğundan münâzara Sâ’il'i burada Men‘ (ispat talebi) açar.",
            "3. Semantik taramada 0 aksi misâl çıkar; geçerliliği Kübrânın bölünmezlik burhânına dayanır.",
        ),
        modal_critique_points_en=(
            "1. Figure 1 Celarent with A(Darūriyya) + E(Darūriyya) yields E(Darūriyya) with 0 semantic countermodels.",
            "2. Because the Major is Nazariyyāt (acquired theorem rather than Evveliyyāt), a disputation Sā’il naturally opens with Man‘ demanding proof of indivisibility.",
            "3. Both Shamsiyya and Qudamāʾ fully endorse this canonical Celarent form.",
        ),
    ),
    "gelenbevi_f4_darb6": ClassicalCaseStudy(
        id="gelenbevi_f4_darb6",
        title_tr="Burhân-ı Gelenbevî — Şekl-i Râbi‘ 6. Darb (O-Hâssa + A-Mün‘akise)",
        title_en="Burhān-ı Gelenbevî — Figure 4 Mood 6 (Muta’akhkhirīn Extra Mood)",
        title_ar="الضرب السادس من الشكل الرابع عند المتأخرين والكلنبوي",
        context_tr=(
            "Gelenbevî'de Mütekaddimîn'in (Qudamā’) reddedip Müteahhirîn'in (Şemsiyye/Gelenbevî) Hâssa suğrâ şartıyla kabul ettiği meşhur Şekl-i Râbi‘ 6. darbı: "
            "Suğrâ Cüz'iyye-i Sâlibe-i Hâssa (O — Meşrûta-i Hâssa) + Kübrâ Külliye-i Mûcebe-i Mün‘akise (A — Meşrûta-i Hâssa). "
            "Suğrânın aksi alınıp Şekl-i Sânî (Baroco)'ya ircâ olunur!"
        ),
        context_en=(
            "Famous Figure 4 Mood 6 accepted by Muta’akhkhirīn (Shamsiyya/Gelenbevî) yet rejected by Qudamāʾ: "
            "Minor = O(Mashrūṭa Khāṣṣa), Major = A(Mashrūṭa Khāṣṣa). Because the O-premise is Khāṣṣa, it converts to I, reducing to Figure 2 (Baroco)."
        ),
        figure=4,
        subject="Kâtip (Yazan İnsan)",
        middle="Müteharrik (Hareketli)",
        predicate="Nâtık (Düşünen)",
        minor_form="O",
        minor_modality="mashruta_khassa",
        major_form="A",
        major_modality="mashruta_khassa",
        minor_matter="evveliyat",
        major_matter="evveliyat",
        causal_role="sign_mind_only",
        equivocation_note_tr="Suğrâ hâssa olmayıp örneğin sâdece 'Mutlaka-i Âmme' (O) olsaydı aks-i müstevîsi yapılamaz ve Şekl-i Râbi‘ 6. darb tamamen akîm kalırdı!",
        equivocation_note_en="If Minor were merely Mutlaqa ʿĀmma (O), O would fail to convert and Figure 4 Mood 6 would immediately collapse into sterility!",
        modal_critique_points_tr=(
            "1. Şemsiyye/Gelenbevî ekolünde ÜRETKEN (netîce: O — Meşrûta-i Âmme veya Hîniyye), fakat Qudamā’ (Mütekaddimîn) ekolünde AKÎMDİR!",
            "2. İspat yolu: Suğrâ O(Meşrûta-i Hâssa) -> Aks ile I'ya döner ve Şekl-i Sânî Baroco üzerinden netîce çıkar.",
            "3. Semantik model denetleyicisinde 0 karşı-model ile doğrulanır.",
        ),
        modal_critique_points_en=(
            "1. PRODUCTIVE in Shamsiyya/Gelenbevî (via conversion of Khāṣṣa O-minor to Baroco), yet STERILE in Qudamāʾ!",
            "2. Showcases why Figure 4 expanded from 5 classical moods to 8 moods under Post-Classical modal logic.",
            "3. Semantic model checker confirms 0 finite countermodels for the Shamsiyya conclusion.",
        ),
    ),
    "kalam_tamanu_tawhid": ClassicalCaseStudy(
        id="kalam_tamanu_tawhid",
        title_tr="Kelâm — Burhân-ı Temânu‘ (İki İlâh İmkânsızlığı / Tevhîd Delîli)",
        title_en="Kalām — Burhān al-Tamānu‘ (Mutual Hindrance / Proof of Divine Unity)",
        title_ar="برهان التمانع في إثبات الوحدانية",
        context_tr=(
            "Cüveynî, Teftâzânî ve Gelenbevî'nin 'Lev kâne fîhimâ âlihetün illallâhu lefesedetâ' (Enbiyâ 22) âyetinden formülleştirdiği Burhân-ı Temânu‘: "
            "Hamlî kıyâsa ircâ edildiğinde: 'Her iki müstakil ilâh farzı irâde çatışmasında muhâle müeddîdir (Zarûriyye); muhâle müeddî olan her şey mümteni‘dir (Zarûriyye).' "
            "Netîce: İki ilâh zorunlu olarak mümteni‘dir (Hulf ile tevhîd ispatı)."
        ),
        context_en=(
            "Syllogistic formulation of the Qur’ānic mutual hindrance proof (21:22): Minor = A(Mashrūṭa ʿĀmma / hypothetical necessity of two sovereign wills clashing), "
            "Major = A(Darūriyya Muṭlaqa) ['Whatever entails impossibility is itself impossible']. Yields impossibility of two deities."
        ),
        figure=1,
        subject="Taaddüd-i Âlihe (İki İlâh Farzı)",
        middle="Mütekâbil İrâdede Muhâle Müeddî",
        predicate="Mümteni‘ bi-zâtihî (Muhâl)",
        minor_form="A",
        minor_modality="mashruta_amma",
        major_form="A",
        major_modality="daruriyya_mutlaqa",
        minor_matter="nazariyyat",
        major_matter="evveliyat",
        causal_role="cause_reality_and_mind",
        equivocation_note_tr="İki ilâh arasında zorunlu ittifak varsayılırsa (Fârâbî/Mu‘tezile itirazı), imkân düzeyindeki ihtilâfın bile vâcib olan kudret-i kâmileyi iptal edeceği gösterilmelidir.",
        equivocation_note_en="Objectors ask: 'What if two gods always agree?' Kalām replies that even the possibility (imkān) of conflict suffices to render both non-omnipotent.",
        modal_critique_points_tr=(
            "1. Şekl-i Evvel Barbara: Suğrâ Meşrûta-i Âmme (C2) + Kübrâ Zarûriyye-i Mutlaka (D1) -> Netîce Zarûriyye değil, Meşrûta-i Âmme olur; zîrâ D1 vasfiyye değildir -> netîce Kübrâyı mı Suğrâyı mı alır? D1 Kübrâda olduğunda netîce D1 (Zarûriyye-i Mutlaka) çıkar!",
            "2. Mîzân kuralı gereği Şekl-i Evvel'de Kübrâ vasfî olmadığında netîce doğrudan Kübrânın cihetini (Zarûriyye-i Mutlaka) miras alır.",
            "3. Münâzarada Sâ’il Kübrâ (Evveliyyât) yerine Suğrâyı (Nazarîyat) Men‘ eder; Mu‘allil Qiyâs-ı Hulf ile Suğrâyı ispatlar.",
        ),
        modal_critique_points_en=(
            "1. In Figure 1, because Major is Darūriyya Muṭlaqa (non-waṣfī), the conclusion directly inherits Darūriyya Muṭlaqa regardless of Minor's Mashrūṭa ʿĀmma!",
            "2. In Ādāb al-Baḥth, the Sā’il challenges Minor (Nazariyyāt) rather than Major (Evveliyyāt), prompting a Khulf reductio sub-proof.",
            "3. Demonstrates how Qur’ānic disjunctive/conditional reasoning (Sharṭiyyāt) translates cleanly into modal Ḥamliyya.",
        ),
    ),
    "maturidi_hikmah_taklif": ClassicalCaseStudy(
        id="maturidi_hikmah_taklif",
        title_tr="Mâtürîdî vs. Eş‘arî — Teklîf-i Mâ Lâ Yutâk ve Hikmet-i İlâhiyye",
        title_en="Māturīdī vs. Ash‘arī — Obligation Beyond Capacity (Taklīf mā lā yuṭāq)",
        title_ar="اختلاف الماتريدية والأشاعرة في تكليف ما لا يطاق",
        context_tr=(
            "Mâtürîdî kelâmı: 'Güç yetirilemeyen teklif (teklîf-i mâ lâ yutâk) abes / hikmete aykırıdır (Dâime/Meşrûta); "
            "hikmete aykırı hiçbir şey Hikmet-i İlâhiyyede vâki olmaz (Dâime-i Mutlaka).' Eş‘arî Sâ’il ise "
            "Kübrâyı 'Meşhûrât' (insanî hikmet kıstası) sayarak İlâhî İrâde adına Men‘ açar."
        ),
        context_en=(
            "Māturīdī argument: Minor = A(Mashrūṭa ʿĀmma) ['Obligation beyond capacity contradicts Wisdom'], "
            "Major = E(Dā’ima Muṭlaqa) ['Nothing contrary to Wisdom occurs in Divine Acts']. Ash‘arī opponents block Major as Mashhūrāt rather than Evveliyyāt."
        ),
        figure=1,
        subject="Teklîf-i Mâ Lâ Yutâk",
        middle="Hikmete Muhâlif Abes",
        predicate="İlâhî Fiilde Vâki Olan",
        minor_form="A",
        minor_modality="mashruta_amma",
        major_form="E",
        major_modality="daima_mutlaqa",
        minor_matter="meshurat",
        major_matter="evveliyat",
        causal_role="cause_reality_and_mind",
        equivocation_note_tr="Beşerî 'hikmet/zulüm' kavramı ile İlâhî kemâl sıfatı olan Hikmet arasındaki anlam kayması münâzaranın düğüm noktasıdır.",
        equivocation_note_en="Equivocation risk between human ethical conventions (Mashhūrāt) and ontological Divine Wisdom (Ḥikmah).",
        modal_critique_points_tr=(
            "1. Şekl-i Evvel Celarent: Suğrâ Meşrûta-i Âmme (C2) + Kübrâ Dâime-i Mutlaka (D2) -> Netîce E(Dâime-i Mutlaka).",
            "2. Mâdde analizi Suğrâda 'Meşhûrât' tespit ettiği için beş san‘atta kıyâs Cedel (diyalektik) derecesine iner; Eş‘arî Men‘i buradan girer.",
            "3. Mâtürîdî müdâfaası Suğrâyı Evveliyyât/Fıtriyyât seviyesine yükseltmeye çalışır (Def‘u'l-Men‘).",
        ),
        modal_critique_points_en=(
            "1. Figure 1 Celarent (A-C2 + E-D2) formally yields E(Dā’ima Muṭlaqa) with 0 semantic countermodels.",
            "2. Epistemic analysis classifies the argument as Jadal (Dialectical) if Minor rests on Mashhūrāt, inviting Ash‘arī Man‘.",
            "3. Upgrading Minor from Mashhūrāt to Evveliyyāt elevates the syllogism from Jadal to Burhān Limmī.",
        ),
    ),
}


_BASE_ENRICHMENT: dict[str, dict] = {
    "nasafi_ruyatullah": {
        "category": "kalam",
        "modern_bridge_tr": "S5 / Kripke mantığında □P + ◇Q ⊢ ◇Q: imkan öncülü vukû (F) vermez.",
        "modern_bridge_en": "In Kripke modal logic, □P + ◇Q yields only ◇Q, never actual-world F.",
        "tags": ("kalam", "ashari", "ruyatullah", "mumkina_amma", "daruriyya_mutlaqa"),
    },
    "kalam_huduth": {
        "category": "kalam",
        "modern_bridge_tr": "Prior zamansal mantıkta G(x) + □(x) → □(P) ile hudûs ispatı.",
        "modern_bridge_en": "Priorian omnitemporal G + □ yields essential contingency in Fig 1.",
        "tags": ("kalam", "huduth", "daima_mutlaqa", "daruriyya_mutlaqa"),
    },
    "ibn_sina_wajib_mumkin": {
        "category": "falsafa",
        "modern_bridge_tr": "S5 / Fârâbî ◇-öncülüne izin verirken Şemsiyye fi‘liyyet arar.",
        "modern_bridge_en": "Highlights S5 / al-Fārābī vs. Shamsiyya Fig 1 actuality requirement.",
        "tags": ("falsafa", "ibn_sina", "mumkina_amma", "farabi_imkan"),
    },
    "gelenbevi_eclipse": {
        "category": "falsafa",
        "modern_bridge_tr": "□_{t0} ∧ F¬P öncülünden F¬Q'nun düşmesi (monoton zaman projeksiyonu).",
        "modern_bridge_en": "Time-indexed □_{t0} ∧ F¬P strips F¬ in conclusion yielding □_{t0}.",
        "tags": ("falsafa", "gelenbevi", "waqtiyya", "mashruta_amma", "la_dawam"),
    },
    "razi_katibi_aks_daruriyya": {
        "category": "falsafa",
        "modern_bridge_tr": "□_W ∧ F¬ bağlamında Şekl-i Sânî aks simetrisi ve vasfî kapsam.",
        "modern_bridge_en": "Conditional necessity + non-perpetuity conversion asymmetry in Figure 2.",
        "tags": ("falsafa", "razi", "katibi", "mashruta_khassa", "fig2"),
    },
    "ghazali_tahafut_fire": {
        "category": "kalam",
        "modern_bridge_tr": "F ∧ ◇¬ (âdet/olgu) ile □ (zâtî zorunluluk) arasındaki Hume-öncesi ayrım.",
        "modern_bridge_en": "Prefigures Humean 'matters of fact' (F ∧ ◇¬) vs. necessary connection (□).",
        "tags": ("kalam", "ghazali", "causality", "wujudiyya_la_daruriyya", "mucerrebat"),
    },
    "ibn_sina_immaterial_soul": {
        "category": "falsafa",
        "modern_bridge_tr": "Kripke/Descartes zihin felsefesi öncülü: De Re □ bölünmezlik burhânı.",
        "modern_bridge_en": "De Re essentialist Celarent (□ + □¬ ⊢ □¬) for rational soul immateriality.",
        "tags": ("falsafa", "ibn_sina", "soul", "daruriyya_mutlaqa"),
    },
    "gelenbevi_f4_darb6": {
        "category": "falsafa",
        "modern_bridge_tr": "Vasfî hâssa önermelerin dar kapsamlı varoluşsal dışlaması (Şekl-i Râbi‘ 6. darb).",
        "modern_bridge_en": "Restricted Figure 4 Mood 6 valid via Shamsiyya Khāṣṣa conversion yet rejected by Qudamāʾ.",
        "tags": ("falsafa", "gelenbevi", "fig4", "mashruta_khassa", "qudama_diff"),
    },
    "kalam_tamanu_tawhid": {
        "category": "kalam",
        "modern_bridge_tr": "Modal irâde çatışmasının (□_W) imkânsızlıkla (□) birleşip Hulf ürettiği tevhîd burhânı.",
        "modern_bridge_en": "Formal reductio uniting hypothetical conflict (□_W) with essential impossibility (□).",
        "tags": ("kalam", "tawhid", "mashruta_amma", "daruriyya_mutlaqa"),
    },
    "maturidi_hikmah_taklif": {
        "category": "kalam",
        "modern_bridge_tr": "Deontik mantık ('Ought implies Can') ve ahlâkî gerçekçilik vs. İlâhî irâdecilik.",
        "modern_bridge_en": "Deontic principle ('Ought implies Can') vs. divine voluntarism via Mashhūrāt audit.",
        "tags": ("kalam", "maturidi", "ashari", "mashruta_amma", "daima_mutlaqa"),
    },
}

for _cid, _patch in _BASE_ENRICHMENT.items():
    if _cid in CLASSICAL_CASES:
        CLASSICAL_CASES[_cid] = replace(CLASSICAL_CASES[_cid], **_patch)

CLASSICAL_CASES.update(EXTENDED_CASES)
CLASSICAL_CASES.update(TAHDHIB_AND_JUMAL_CASES)
CLASSICAL_CASES.update(SAHAIF_AND_RISALELER_CASES)


def get_classical_cases(category: str | None = None, modality: str | None = None) -> list[dict]:
    items = list(CLASSICAL_CASES.values())
    if category and category != "all":
        items = [c for c in items if c.category == category]
    if modality and modality != "all":
        items = [c for c in items if c.minor_modality == modality or c.major_modality == modality]
    return [c.as_dict() for c in items]


class DeepMuwajjahatCritic:
    """Runs deep 7-layer Muwajjahāt & Modern Modal Bridge critique on any categorical syllogism."""

    def __init__(self) -> None:
        self.lattice = ModalityLattice()
        self.burhan = BurhanAnalyzer()
        self.checker = SemanticModelChecker()
        self.modern_bridge = ModernModalBridge()

    @staticmethod
    def _build_syl(
        figure: int, s: str, m: str, p: str, mf: str, mm: str, mjf: str, mjm: str
    ) -> Syllogism:
        fig = Figure(figure)
        f1, f2 = Form(mf.upper()), Form(mjf.upper())
        if fig == Figure.FIRST:
            return Syllogism(fig, Proposition.make(s, m, f1, mm), Proposition.make(m, p, f2, mjm))
        if fig == Figure.SECOND:
            return Syllogism(fig, Proposition.make(s, m, f1, mm), Proposition.make(p, m, f2, mjm))
        if fig == Figure.THIRD:
            return Syllogism(fig, Proposition.make(m, s, f1, mm), Proposition.make(m, p, f2, mjm))
        return Syllogism(fig, Proposition.make(m, s, f1, mm), Proposition.make(p, m, f2, mjm))

    def critique(
        self,
        figure: int,
        subject: str,
        middle: str,
        predicate: str,
        minor_form: str,
        minor_modality: str,
        major_form: str,
        major_modality: str,
        *,
        minor_matter: str = "nazariyyat",
        major_matter: str = "evveliyat",
        causal_role: str = "cause_reality_and_mind",
        equivocal_middle: bool = False,
        case_id: str | None = None,
    ) -> dict:
        syl = self._build_syl(figure, subject, middle, predicate, minor_form, minor_modality, major_form, major_modality)

        # 1. Multi-school verdict
        school_verdicts: dict[str, dict] = {}
        for sc in (LogicSchool.SHAMSIYYA_GELENBEVI, LogicSchool.QUDAMA, LogicSchool.FARABI_IMKAN):
            eng = QiyasEngine(school=sc)
            r = eng.evaluate(syl)
            school_verdicts[sc.value] = {
                "is_productive": r.is_productive,
                "conclusion": r.conclusion.as_dict() if r.conclusion else None,
                "proof_method": r.proof_method,
                "fallacy_code": r.fallacy_code,
            }

        # 2. Full 15x15 = 225 Modal Sensitivity Sweep for this Figure & Form pair
        eng_sg = QiyasEngine(school=LogicSchool.SHAMSIYYA_GELENBEVI)
        buckets = {"necessity_or_perpetuity": 0, "actuality_fiiliyya": 0, "possibility_imkan": 0, "sterile": 0}
        conc_dist: dict[str, int] = {}
        for mm in ALL_CORE_MODALITY_IDS:
            for mjm in ALL_CORE_MODALITY_IDS:
                r = eng_sg.evaluate(self._build_syl(figure, subject, middle, predicate, minor_form, mm, major_form, mjm))
                if not r.is_productive or r.conclusion is None:
                    buckets["sterile"] += 1
                else:
                    cm = r.conclusion.modality
                    conc_dist[cm.id] = conc_dist.get(cm.id, 0) + 1
                    if cm.id in ("daruriyya_mutlaqa", "daima_mutlaqa"):
                        buckets["necessity_or_perpetuity"] += 1
                    elif not cm.is_fiiliyya:
                        buckets["possibility_imkan"] += 1
                    else:
                        buckets["actuality_fiiliyya"] += 1

        # 3. Automated Attack Vectors (İtirâzât / Nakz Noktaları)
        base_res = eng_sg.evaluate(syl)
        attacks: list[dict] = []
        if base_res.is_productive and base_res.conclusion is not None:
            base_strength = base_res.conclusion.modality.strength_rank
            if syl.major.form.is_universal:
                weak_mjf = syl.major.form.to_particular()
                atk_r = eng_sg.evaluate(
                    self._build_syl(figure, subject, middle, predicate, minor_form, minor_modality, weak_mjf.value, major_modality)
                )
                if not atk_r.is_productive:
                    attacks.append({
                        "attack_type": "quantifier_weakening_major",
                        "tr": f"Kübrâ küllîden cüz'îye ({major_form} → {weak_mjf.value}) indirilirse kıyâs {atk_r.fallacy_code} ile akîm kalır.",
                        "en": f"Weakening Major from universal to particular ({major_form} → {weak_mjf.value}) breaks the syllogism ({atk_r.fallacy_code}).",
                        "ar": f"تخصيص الكبرى من كلية إلى جزئية ({major_form} → {weak_mjf.value}) يُعقم القياس بـ {atk_r.fallacy_code}.",
                        "resulting_verdict": f"STERILE ({atk_r.fallacy_code})",
                    })
            if minor_modality != "mumkina_amma":
                atk_m = eng_sg.evaluate(
                    self._build_syl(figure, subject, middle, predicate, minor_form, "mumkina_amma", major_form, major_modality)
                )
                if not atk_m.is_productive:
                    attacks.append({
                        "attack_type": "minor_to_mumkina",
                        "tr": f"Suğrâ bi'l-fiil olmaktan çıkıp Mümkin-i Âmmeye düşürülürse kıyâs {atk_m.fallacy_code} ile çöker.",
                        "en": f"Downgrading Minor to mumkina_amma invalidates the syllogism ({atk_m.fallacy_code}).",
                        "ar": f"تنزيل الصغرى إلى الممكنة العامة يُبطل الإنتاج بـ {atk_m.fallacy_code}.",
                        "resulting_verdict": f"STERILE ({atk_m.fallacy_code})",
                    })
            for target_mod in ("urfiyya_amma", "mutlaqa_amma", "mumkina_amma"):
                if target_mod == major_modality:
                    continue
                if self.lattice.entails(major_modality, target_mod):
                    atk_j = eng_sg.evaluate(
                        self._build_syl(figure, subject, middle, predicate, minor_form, minor_modality, major_form, target_mod)
                    )
                    if not atk_j.is_productive:
                        attacks.append({
                            "attack_type": f"major_to_{target_mod}",
                            "tr": f"Kübrâ {MODALITIES[target_mod].label.tr} cihetine indirilirse kıyâs {atk_j.fallacy_code} ile akîm olur.",
                            "en": f"Weakening Major to {MODALITIES[target_mod].label.en} makes it sterile ({atk_j.fallacy_code}).",
                            "ar": f"إضعاف الكبرى إلى ({MODALITIES[target_mod].label.ar}) يُعقم القياس.",
                            "resulting_verdict": f"STERILE ({atk_j.fallacy_code})",
                        })
                    elif atk_j.conclusion and atk_j.conclusion.modality.strength_rank < base_strength:
                        cm = atk_j.conclusion.modality
                        attacks.append({
                            "attack_type": f"major_to_{target_mod}",
                            "tr": f"Kübrâ {MODALITIES[target_mod].label.tr} yapılırsa netîce {cm.label.tr} seviyesine geriler.",
                            "en": f"Weakening Major to {MODALITIES[target_mod].label.en} downgrades conclusion to {cm.label.en}.",
                            "ar": f"إضعاف الكبرى إلى ({MODALITIES[target_mod].label.ar}) ينزل بالنتيجة إلى ({cm.label.ar}).",
                            "resulting_verdict": f"{atk_j.conclusion.form.value}:{cm.id}",
                        })

        # 4. Epistemic Matter & Five Arts Audit (normal + equivocation test)
        ep_clean = self.burhan.evaluate(
            syl,
            minor_matter=minor_matter,
            major_matter=major_matter,
            causal_role=causal_role,
            equivocal_middle=equivocal_middle,
        )
        ep_equiv = self.burhan.evaluate(
            syl,
            minor_matter=minor_matter,
            major_matter=major_matter,
            causal_role=causal_role,
            equivocal_middle=True,
        )

        # 5. Repairs if sterile
        repairs = eng_sg.suggest_repairs(syl, max_suggestions=4) if not base_res.is_productive else []

        # 6. Case study metadata & rival counter-syllogism analysis if provided
        case_meta = CLASSICAL_CASES.get(case_id) if case_id else None
        counter_analysis = None
        if case_meta and case_meta.counter_syllogism:
            cs = case_meta.counter_syllogism
            c_syl = self._build_syl(
                cs["figure"], cs["subject"], cs["middle"], cs["predicate"],
                cs["minor_form"], cs["minor_modality"], cs["major_form"], cs["major_modality"],
            )
            c_res = eng_sg.evaluate(c_syl)
            c_weak_mod = eng_sg.evaluate(
                self._build_syl(
                    cs["figure"], cs["subject"], cs["middle"], cs["predicate"],
                    cs["minor_form"], cs["minor_modality"], cs["major_form"], "mutlaqa_amma",
                )
            )
            c_weak_form = eng_sg.evaluate(
                self._build_syl(
                    cs["figure"], cs["subject"], cs["middle"], cs["predicate"],
                    cs["minor_form"], cs["minor_modality"], "I", cs["major_modality"],
                )
            )
            counter_analysis = {
                "title": {
                    "tr": cs.get("title_tr", cs.get("label_tr", "Karşı Kıyâs")),
                    "en": cs.get("title_en", cs.get("label_en", "Counter-Syllogism")),
                },
                "strong_evaluation": c_res.as_dict(),
                "weakened_to_mutlaqa": c_weak_mod.as_dict(),
                "weakened_to_particular": c_weak_form.as_dict(),
                "defense_note": {
                    "tr": cs.get("ashari_counter_tr", ""),
                    "en": cs.get("ashari_counter_en", ""),
                },
            }

        return {
            "primary_evaluation": base_res.as_dict(),
            "school_verdicts": school_verdicts,
            "modal_sensitivity_225": {
                "buckets": buckets,
                "conclusion_distribution": conc_dist,
            },
            "attack_vectors": attacks,
            "repairs": repairs,
            "epistemic_audit": ep_clean,
            "equivocation_stress_test": ep_equiv,
            "modern_modal_bridge": self.modern_bridge.analyze_syllogism(syl),
            "case_study": case_meta.as_dict() if case_meta else None,
            "counter_syllogism_analysis": counter_analysis,
        }
