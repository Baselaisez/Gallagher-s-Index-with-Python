"""Twelve Classical Logic & Kalām Case Studies extracted cover-to-cover from:
- Saʿd al-Dīn al-Taftāzānī — Matn Tahdhīb al-Manṭiq wa-l-Kalām (pp. 4–127)
- Afḍal al-Dīn al-Khūnajī — Kitāb al-Jumal fī al-Manṭiq (Shamela #719, pp. 1–4)
"""

from __future__ import annotations

from .case_library import ClassicalCaseStudy

TAHDHIB_AND_JUMAL_CASES: dict[str, ClassicalCaseStudy] = {
    "tahdhib_wujub_nazar": ClassicalCaseStudy(
        id="tahdhib_wujub_nazar",
        category="kalam",
        tags=("tahdhib", "taftazani", "wujub_nazar", "daruriyya_mutlaqa", "mashruta_amma"),
        title_tr="Tehzîb (s. 16-17) — Vücûb-ı Nazar (Akıl Yürütmenin Zorunluluğu ve Devir Def‘i)",
        title_en="Tahdhīb (pp. 16–17) — Obligation of Inquiry (Wujūb al-Naẓar) & No Circularity",
        title_ar="وجوب النظر في معرفة الله ودفع الدور في تهذيب الكلام",
        context_tr=(
            "Teftâzânî s. 16-17: 'Allâh'ı bilmek şer‘î/aklî olarak zarûrî vâciptir (Zarûriyye-i Mutlaka); "
            "vâcip ancak kendisiyle tamam olan her vesîle (nazar), vâciplik sürdükçe zorunlu olarak vâciptir (Meşrûta-i Âmme).' "
            "Sâ’il 'şer‘ sabit olmadan nazar vâcip olmaz (devir!)' der; Teftâzânî cevabı: Nazarın nefsü'l-emrdeki vücûbu ile şer‘î ilmi farklıdır."
        ),
        context_en=(
            "Al-Taftāzānī (Tahdhīb pp. 16–17): Minor A(Darūriyya Muṭlaqa) ['Knowing God is a necessary obligation']; "
            "Major A(Mashrūṭa ʿĀmma) ['Every indispensable prerequisite of an obligation is obligatory while the obligation holds']. Refutes the Muʿtazilī/Skeptical circularity charge."
        ),
        figure=1,
        subject="Mükellefin Allah Hakkında İstidlâl ve Nazarı",
        middle="Ma‘rifetullâh Vâcibinin Zorunlu Vesîlesi (Mukaddimetü'l-Vâcib)",
        predicate="Vâcip (Mükellef Üzerine Gerekli)",
        minor_form="A",
        minor_modality="daruriyya_mutlaqa",
        major_form="A",
        major_modality="mashruta_amma",
        minor_matter="nazariyyat",
        major_matter="evveliyat",
        causal_role="cause_reality_and_mind",
        equivocation_note_tr="'Vücûbun nefsü'l-emrde sübûtu' ile 'vücûbun bilinmesi' karıştırılırsa devir vehmi doğar (Tehzîb s. 17 haşiyesi).",
        equivocation_note_en="Equivocating ontological obligation vs. epistemic knowledge of obligation triggers the false circularity objection.",
        modal_critique_points_tr=(
            "1. Şekl-i Evvel (A-D1 + A-W1): Kübrâ Meşrûta-i Âmme (vasfiyye) ve Suğrâ Zâtî-Zarûrî olduğu için netîce Suğrâdan gelen zâtî zarûreti taşır.",
            "2. Mu‘tezile 'Şer‘ten önce akılla da vâciptir (azâb korkusunu def‘ için)'; Eş‘arî 'Şer‘ ile sâbit olur fakat nefsü'l-emrde mûcizeye nazar mecburiyeti devir yapmaz' der.",
            "3. Tehzîb s. 17'de Abdülkâdir el-Kürdî hâşiyesi 'İlm bi'l-vücûb' ile 'nefsü'l-vücûb'u ayırarak Men‘i çözer.",
        ),
        modal_critique_points_en=(
            "1. Figure 1 propagates Minor's D1 necessity across waṣfī Major (giving Zarūriyya Muṭlaqa).",
            "2. Dissolves the epistemic circularity (Dawr) between miracle-examination and revealed law.",
            "3. Mirrors modern foundationalist vs. coherentist debates in Epistemology.",
        ),
        modern_bridge_tr="Deontik mantıktaki K-dağıtım aksiyomu (O(P) ∧ □(P → Q) ⊢ O(Q)) ve epistemik döngü (Problem of the Criterion) tartışmasının tam örneğidir.",
        modern_bridge_en="Exemplifies Deontic closure (O(P) ∧ □(P→Q) ⊢ O(Q)) and Chisholm's Problem of the Criterion.",
        counter_syllogism={
            "title_tr": "Münkir Karşı Kıyâsı — Şer‘î Delîl ve Devir İtirâzı",
            "title_en": "Circularity Counter-Syllogism — Law Prior to Proof",
            "figure": 2,
            "subject": "Şer‘den Önceki Nazar Teklîfi",
            "middle": "Şer‘î Emrin Bilinmesine Bağlı Şey",
            "predicate": "Şer‘ İspatlanmadan İlzâm Edilebilen",
            "minor_form": "A",
            "minor_modality": "mashruta_amma",
            "major_form": "E",
            "major_modality": "daruriyya_mutlaqa",
            "ashari_counter_tr": "Teftâzânî cevabı: Peygamberin mu‘cizesi muhatabı 'aklî ilim zarûretiyle' zaten nazar etmeye mecbur bırakır; şer‘i beklemeye muhtaç değildir (Tehzîb s. 17).",
            "ashari_counter_en": "Taftāzānī replies: Witnessing a challenge-miracle compels immediate inquiry prior to scriptural derivation, dissolving Dawr.",
        },
    ),
    "tahdhib_wujud_dhihni": ClassicalCaseStudy(
        id="tahdhib_wujud_dhihni",
        category="falsafa",
        tags=("tahdhib", "wujud_dhihni", "nonexistent", "meinong", "mutlaqa_amma", "daruriyya_mutlaqa"),
        title_tr="Tehzîb (s. 19) — Vücûd-ı Zihnî İspatı ('Mümteni‘lere Müsbet Hüküm Verilir')",
        title_en="Tahdhīb (p. 19) — Mental Existence (Wujūd Dhihnī) Proof via Affirmative Predication",
        title_ar="إثبات الوجود الذهني بالحكم الإيجابي على الممتنعات والمعدومات (تهذيب الكلام ص ١٩)",
        context_tr=(
            "Teftâzânî s. 19: 'Şerîkü'l-Bârî ve Ankâ gibi hâriçte yok/mümteni‘ şeylere bilfiil müsbet hüküm veririz (Mutlaka-i Âmme: Şerîk mümteni‘dir); "
            "hakkında sâdık müsbet hüküm verilen her şey zarûreten bir sübût/varlığa (zihinde olsa bile) sâhiptir (Zarûriyye-i Mutlaka).' Netîce: Hâricen yokların zihnî vücûdu vardır!"
        ),
        context_en=(
            "Al-Taftāzānī (Tahdhīb p. 19): Minor A(Mutlaqa ʿĀmma) ['We make true affirmative judgments about non-existents/impossibles']; "
            "Major A(Darūriyya Muṭlaqa) ['Every subject of a true affirmative predication possesses some mode of subsistence (dhihnī existence)']. Yields D1!"
        ),
        figure=1,
        subject="Hâriçte Yok / Mümteni‘ Şey (Şerîkü'l-Bârî / Ankâ)",
        middle="Hakkında Sâdık Müsbet Hüküm Verilen",
        predicate="Zihnî Vücûda (Gayr-ı Müte’assıl) Sâhip Olan",
        minor_form="A",
        minor_modality="mutlaqa_amma",
        major_form="A",
        major_modality="daruriyya_mutlaqa",
        minor_matter="musahedat",
        major_matter="evveliyat",
        causal_role="sign_mind_only",
        equivocation_note_tr="'Zihnî vücûd' (suyun kapta bulunması gibi hâricî mutâbakat mı, yoksa zihnin müteallakı/sûreti olması mı?) Teftâzânî s. 19'da Mu‘tezile'nin 'ma‘dûm şey'dir' ve 'hâl' görüşleriyle kıyaslanır.",
        equivocation_note_en="Taftāzānī contrasts Dhihnī existence against Muʿtazilī 'the non-existent is a thing (thābit)' and Bāqillānī's 'Ḥāl'.",
        modal_critique_points_tr=(
            "1. Şekl-i Evvel Barbara (A-A1 + A-D1 -> A-D1): Tehzîb s. 8'deki 'Mûcebede mevzûun varlığı şarttır' (hâricî/hakîkî/zihnî) kâidesinin doğrudan kelâmî tatbîkidir.",
            "2. Râzî gibi zihnî vücûdu inkâr edenler 'izâfet-i mahza' der; Teftâzânî s. 19'da sâf yokluğa izâfet olamayacağını ispatlar.",
            "3. Modern analitik felsefedeki Meinongcu 'Golden Mountain' ve Brentano 'Intentionality / Inexistence' teziyle birebir aynı argümandır.",
        ),
        modal_critique_points_en=(
            "1. Directly applies Tahdhīb p. 8's rule that true affirmative predication requires subject existence (dhihnī when not khārijī).",
            "2. Refutes Fakhr al-Dīn al-Rāzī's pure-relation (iḍāfa) reduction of mental representation.",
            "3. Exact Islamic precursor to Meinong's Jungle and Brentano's intentional inexistence.",
        ),
        modern_bridge_tr="Alexius Meinong'un 'Nesne Teorisi' (Altın Dağ) ve Franz Brentano'nun 'Zihinsel Yönelimsellik (Intentionality)' argümanının tam klasik formülüdür.",
        modern_bridge_en="Islamic precursor to Meinongian Object Theory and Brentano's Intentionality thesis.",
    ),
    "tahdhib_ma_lam_yajib": ClassicalCaseStudy(
        id="tahdhib_ma_lam_yajib",
        category="kalam",
        tags=("tahdhib", "buridan", "choice", "mumkina_khassa", "daruriyya_mutlaqa", "preponderance"),
        title_tr="Tehzîb (s. 25-26) — 'Mâ Lem Yecib Lem Yûced' Tenkidi & İki Ekmek / Hârib (Buridan'ın Eşeği)",
        title_en="Tahdhīb (pp. 25–26) — Volitional Choice (Two Loaves / Fleeing Man) vs. Determinism",
        title_ar="نقض قاعدة ما لم يجب لم يوجد ومثال الجائع والرغيفين (تهذيب الكلام ص ٢٥-٢٦)",
        context_tr=(
            "Felâsife 'müreccihsiz tercîh muhâldir -> bir mümkin vâcip olmadıkça var olmaz' der. Teftâzânî s. 25'te Şekl-i Sânî'den cevap verir: "
            "'İki eşit ekmekten birini seçen aç veya iki yoldan birine kaçan kişi haricî/zâtî bir öncelik olmadan iki taraftan birini seçer (Mümkin-i Hâssa); "
            "hiçbir zâtî zorunlu mekanizma haricî müreccih olmadan eşit iki şeyden birini tek taraflı ayıramaz (Zarûriyye-i Mutlaka).' Netîce: İhtiyârî irâde zorunlu îcâb değildir!"
        ),
        context_en=(
            "Al-Taftāzānī (Tahdhīb pp. 25–26) counters Avicennian determinism ('What is not necessitated does not exist'): "
            "Minor A(Mumkina Khāṣṣa) ['A starving man facing two identical loaves (or fleeing man facing two equal roads) chooses one option while the other remains equally possible']; "
            "Major E(Darūriyya Muṭlaqa) ['No mechanical necessity selects between indiscernible equals without prior asymmetry']. Predates Buridan's Ass!"
        ),
        figure=2,
        subject="Muhtâr Fâilin İrâdî Tercîhi (Aç ve İki Eşit Ekmek)",
        middle="Eşit İki Alternatiften Birini Tahsîs",
        predicate="Mekanik / Zâtî Îcâb (Deterministik Zorunluluk)",
        minor_form="A",
        minor_modality="mumkina_khassa",
        major_form="E",
        major_modality="daruriyya_mutlaqa",
        minor_matter="musahedat",
        major_matter="evveliyat",
        causal_role="cause_reality_and_mind",
        equivocation_note_tr="'Tercîh bilâ müreccih' (sebepsiz tercih — imkânsız) ile 'tercîh bi-irâdeti'l-muhtâr bilâ muhassisin hâricî' (irâdenin bizzat muhassis olması — câiz) farkı Teftâzânî s. 25'in can damarıdır.",
        equivocation_note_en="Distinguishes 'preponderance with no agent at all' (impossible) from 'agentive choice as its own selector between equal alternatives' (possible).",
        modal_critique_points_tr=(
            "1. Şekl-i Sânî (A-C7 + E-D1 -> E-D2): Netîce irâdî fiilin zorunlu mekanik îcâb olmadığını ispatlar.",
            "2. Felâsife Suğrâyı Men‘ edip 'mutlaka bilinçaltı/küçük bir fark vardır' der (Leibniz Yeter Sebep İlkesi / Buridan eşeği tartışması).",
            "3. Gazzâlî'nin Tehâfüt'te 'dünyanın yaratılma ânı' ve 'iki hurma' misâllerinin Teftâzânî'de sistematikleşmiş hâlidir.",
        ),
        modal_critique_points_en=(
            "1. Figure 2 Camestres yields universal E rejecting deterministic necessity in free choice.",
            "2. Philosophers apply Man‘ invoking hidden differential triggers (like Leibniz's PSR).",
            "3. Directly parallels Buridan's Ass & Libertarian Agent Causation in modern philosophy.",
        ),
        modern_bridge_tr="Leibniz'in Yeter Sebep İlkesi (PSR) ve Buridan'ın Eşeği paradoksuna karşı Kelâmî Libertarian / Fail-Nedensellik (Agent Causation) yanıtıdır.",
        modern_bridge_en="Direct counter to Leibniz's Principle of Sufficient Reason and Buridan's Ass via ◇P ∧ ◇¬P agent causation.",
        counter_syllogism={
            "title_tr": "İbn Sînâ Karşı Kıyâsı — 'Mâ Lem Yecib Lem Yûced'",
            "title_en": "Avicenna's Necessity Principle Counter-Syllogism",
            "figure": 1,
            "subject": "Varlığa Çıkan Her Mümkin Olay",
            "middle": "Varlık Tarafı Yokluğa Gâlip (Müreccah) Kılınan",
            "predicate": "İlletiyle Vâcip (Mûceb bi-l-Ghayr)",
            "minor_form": "A",
            "minor_modality": "daruriyya_mutlaqa",
            "major_form": "A",
            "major_modality": "daruriyya_mutlaqa",
            "ashari_counter_tr": "Teftâzânî cevabı: Hâlik'ın ihtiyârı 'varlık esnasında' zıddı dışlasa da (imtinâ-ı cem‘), bu durum zorunlu determinizm (îcâb) anlamına gelmez (Tehzîb s. 26).",
            "ashari_counter_en": "Taftāzānī clarifies (p. 26): necessity conditional on choice occurring does not abolish antecedent libertarian contingency.",
        },
    ),
    "tahdhib_alwahid_la_yasdur": ClassicalCaseStudy(
        id="tahdhib_alwahid_la_yasdur",
        category="falsafa",
        tags=("tahdhib", "ex_uno", "ibn_sina", "emanation", "mashruta_amma", "daruriyya_mutlaqa"),
        title_tr="Tehzîb (s. 31-32) — 'Birden Ancak Bir Çıkar' (Ex Uno Non Fit Nisi Unum) Kâidesinin Reddi",
        title_en="Tahdhīb (pp. 31–32) — Refuting Avicenna's 'Ex Uno Non Fit Nisi Unum'",
        title_ar="إبطال قاعدة الواحد لا يصدر عنه إلا الواحد بالاعتبار العقلي (تهذيب الكلام ص ٣١-٣٢)",
        context_tr=(
            "Felâsife: 'Mutlak Basît Vâcib'den ancak Tek Akıl çıkar; aksi hâlde Zât'ta terkîp gerekir.' "
            "Teftâzânî s. 32'de şâheser cevabını verir: 'Masdariyet / nispet-i i‘tibâriyye (A ve B'yi ayrı nispetlerle yaratmak) zihnin kurduğu i‘tibârî bir nispettir (Meşrûta-i Âmme); "
            "hiçbir salt zihnî i‘tibâr hakîkî zâtta gerçek çokluk/terkîp îcâb etmez (E — Zarûriyye-i Mutlaka).' Netîce: Allah tüm mümkinâtı vâsıtasız yaratabilir!"
        ),
        context_en=(
            "Refuting Avicenna's emanation rule (Tahdhīb pp. 31–32): Minor A(Mashrūṭa ʿĀmma) ['Originating X vs. Y differs only as conceptual relational aspects (iʿtibār ʿaqlī)']; "
            "Major E(Darūriyya Muṭlaqa) ['No purely conceptual relational distinction induces real composition in the Essence']. Yields E(D1)!"
        ),
        figure=1,
        subject="Vâcib'den Müteaddit Mümkinlerin İbtidâen Sudûru",
        middle="Yalnız İ‘tibârî Nispetlerde Farklılaşan Mânâ",
        predicate="Zât-ı Bârî'de Hakîkî Terkîb Îcâb Eden",
        minor_form="A",
        minor_modality="mashruta_amma",
        major_form="E",
        major_modality="daruriyya_mutlaqa",
        minor_matter="nazariyyat",
        major_matter="evveliyat",
        causal_role="cause_reality_and_mind",
        equivocation_note_tr="Filozoflar 'Masdariyet-i A'yı Zât'ta var olan hakîkî bir vasıf sanıp gerçek çokluğa sıçrar; Mütekellimler ise bunun salt i‘tibârî nispet olduğunu söyler (Tehzîb s. 32).",
        equivocation_note_en="Equivocation between a real intrinsic ontological property in God and an extrinsic Cambridge/relational property (iʿtibār).",
        modal_critique_points_tr=(
            "1. Şekl-i Evvel Celarent (A-W1 + E-D1 -> E-D1): Çokluğun Zât'ta terkîp gerektirmediğini zâtî zarûret (D1) kuvvetiyle ispatlar!",
            "2. Tehzîb s. 32'de ayrıca Muhtâr Fâilin tek kudret ve irâdeyle çok şeyi murad etmesinin Basît-Mûceb kıyasından farklı olduğu vurgulanır.",
            "3. Cambridge Değişimi / İçsel vs. Dışsal İlişkiler (Russell & Moore) mantığıyla birebir örtüşür.",
        ),
        modal_critique_points_en=(
            "1. Figure 1 Celarent (A-W1 + E-D1 -> E-D1) definitively blocks the emanationists' composition charge.",
            "2. Also differentiates a free omnipotent Agent from mechanical emanation.",
            "3. Parallels modern analytic distinction between intrinsic properties and extrinsic Cambridge/relational predicates.",
        ),
        modern_bridge_tr="İçsel özellikler (intrinsic properties) ile İlişkisel/Cambridge yüklemleri (extrinsic relations) arasındaki ayrımın Şekl-i Evvel D1 savunusudur.",
        modern_bridge_en="Applies intrinsic vs. extrinsic relational predicate distinction in Figure 1 Celarent.",
        counter_syllogism={
            "title_tr": "İbn Sînâ / Tûsî Sudûr Kıyâsı — Zâtî Basîtlik",
            "title_en": "Avicennian Emanationist Counter-Syllogism",
            "figure": 1,
            "subject": "Bir Ayrıntıyı B Ayrıntısından Ayrı Yaratma",
            "middle": "Hakîkî Müteğâyir İki İllet İktizâsı",
            "predicate": "Basît Vâhidde Terkîb Gerektiren",
            "minor_form": "A",
            "minor_modality": "daruriyya_mutlaqa",
            "major_form": "A",
            "major_modality": "daruriyya_mutlaqa",
            "ashari_counter_tr": "Teftâzânî: Haşiyede bile (s. 32 dipnot 1) masdariyetin hakîkî emr olduğu teslim edilse dahi aynı kaynak farklı mef‘ûllere farklı nispet taşıyabilir denerek Suğrâ Men‘ edilir!",
            "ashari_counter_en": "Taftāzānī blocks Minor (Manʿ): distinctness of effects does not require ontological multiplicity inside the Single Source.",
        },
    ),
    "tahdhib_burhan_tatbiq": ClassicalCaseStudy(
        id="tahdhib_burhan_tatbiq",
        category="kalam",
        tags=("tahdhib", "tatbiq", "cantor", "infinite_regress", "daruriyya_mutlaqa"),
        title_tr="Tehzîb (s. 33-34) — Burhân-ı Tatbîk ile Devr ve Teselsülün İbtâli",
        title_en="Tahdhīb (pp. 33–34) — Burhān al-Taṭbīq (Mapping Proof Against Infinite Regress)",
        title_ar="برهان التطبيق لإبطال التسلسل (تهذيب الكلام ص ٣٣-٣٤)",
        context_tr=(
            "Teftâzânî s. 34'teki meşhur Tatbîk Burhânı: 'Sonsuz farz edilen silsileden (N) bir eleman eksik alt-silsile (N-1) birebir eşlenirse (tatbîk), "
            "N-1 ya N'nin bir parçasında biter [ki sonludur -> N de ondan 1 fazla sonludur!] ya da N'ye tam denk düşer [o zaman bütün parçaya eşit olur -> muhâl!].' "
            "Her iki ihtimâlde bilfiil sonsuz illetler zinciri zorunlu olarak sonludur!"
        ),
        context_en=(
            "Al-Taftāzānī (Tahdhīb pp. 33–34) formalizes Burhān al-Taṭbīq: Minor A(Darūriyya Muṭlaqa) ['Matching an infinite chain with its shifted sub-chain forces either cutoff or Whole = Proper Part']; "
            "Major A(Darūriyya Muṭlaqa) ['Both cutoff and Whole=Part contradiction force finitude']. Yields D1 finitude (before Cantor's transfinite revision)!"
        ),
        figure=1,
        subject="Bilfiil Var Olan İllet-Mâlûl Silsilesi",
        middle="Tatbîk Metoduyla Parça-Bütün Eşlemesinde Sınıra Tâbi Olan",
        predicate="Zorunlu Olarak Sonlu ve Vâcib'de Biten",
        minor_form="A",
        minor_modality="daruriyya_mutlaqa",
        major_form="A",
        major_modality="daruriyya_mutlaqa",
        minor_matter="evveliyat",
        major_matter="evveliyat",
        causal_role="cause_reality_and_mind",
        equivocation_note_tr="Modern Cantorcu küme teorisi soyut matematiksel sonsuzlukta 'bütün = öz alt-küme' eşitliğini kabûl eder; fakat Teftâzânî ve Craig 'somut/fizikî veya nedensel gerçekleşmiş zincirlerde' Tatbîk ilkesini savunur.",
        equivocation_note_en="Georg Cantor accepts Whole = Proper Part in abstract infinite cardinals (ℵ₀), whereas Taṭbīq theorists restrict Euclid's Common Notion 5 to actualized physical/causal series.",
        modal_critique_points_tr=(
            "1. Şekl-i Evvel Barbara (A-D1 + A-D1 -> A-D1): Klasik burhânî kuvvet taşır.",
            "2. Tehzîb s. 34 ayrıca 'İlâhî vâcib sâbitleşmeden hiçbir hâdis tam mâlûl olamaz' diyerek tekâfü delîlini de ekler.",
            "3. Cantor (1883) vs. Hilbert/Craig (gerçekleşen fiziksel sonsuzluk imkânsızdır) tartışmasının doğrudan tarihsel kaynağıdır.",
        ),
        modal_critique_points_en=(
            "1. Figure 1 Barbara (A-D1 + A-D1 -> A-D1) demonstrates necessity once Euclid's Axiom holds of concrete wholes.",
            "2. Paired in Tahdhīb p. 34 with the pure-effect dependence argument.",
            "3. Directly connects Avicenna/Taftāzānī with Cantor's transfinite set theory and modern metaphysical finitism.",
        ),
        modern_bridge_tr="Cantor'un ℵ₀ birebir eşleme paradoksu ile Hilbert'in 'Fiziksel gerçeklikte aktüel sonsuz yoktur' tezinin birebir modal mantık karşılığıdır.",
        modern_bridge_en="Directly bridges Taṭbīq mapping with Cantor's bijections (ℵ₀) and Hilbert's prohibition of actual physical infinities.",
    ),
    "tahdhib_juz_la_yatajazza": ClassicalCaseStudy(
        id="tahdhib_juz_la_yatajazza",
        category="kalam",
        tags=("tahdhib", "atomism", "zeno", "juz_la_yatajazza", "daruriyya_mutlaqa", "daima_mutlaqa"),
        title_tr="Tehzîb (s. 57-60) — Cüz-i Lâ-Yetecezzâ (Kelâm Atomculuğu vs. Sonsuz Bölünebilirlik & Zenon)",
        title_en="Tahdhīb (pp. 57–60) — Kalām Atomism (Juzʾ lā yatajazzaʾ) vs. Infinite Divisibility",
        title_ar="إثبات الجزء الذي لا يتجزأ والرد على الهيولى والصورة (تهذيب الكلام ص ٥٧-٦٠)",
        context_tr=(
            "Teftâzânî s. 58: 'Cisimler sonsuza dek bilfiil bölünseydi (veya hareket mesafesi sonsuz noktadan oluşsaydı) hardal tanesi ile dağ aynı sayıda parçaya sâhip olur ve hızlı kaplumbağa/ok hedefe varamazdı (Zenon!).' "
            "Şekl-i Sânî: 'Her sonlu cisim farklı büyüklük ve harekete tam vukû bulur (Zarûriyye); hiçbir bilfiil sonsuz parçalı bütünlük sonlu adımda kat edilemez (Dâime).' Netîce: Atom (cüz) sâbittir!"
        ),
        context_en=(
            "Kalām Atomism in Tahdhīb pp. 57–60 (echoing Zeno's Paradoxes): Minor A(Darūriyya Muṭlaqa) ['Every finite body differs measurably in magnitude and permits completed traversal']; "
            "Major E(Dā’ima Muṭlaqa) ['No actual infinite manifold of parts admits completed stepwise traversal']. Rejects actual infinite divisibility!"
        ),
        figure=2,
        subject="Hâricî Fiziksel Cisim (Hardal vs. Dağ)",
        middle="Sonlu Adımda Kat Edilen ve Ölçü Farkı Taşıyan",
        predicate="Bilfiil Sonsuz Parçalı Süreklilik (Heyûlâî)",
        minor_form="A",
        minor_modality="daruriyya_mutlaqa",
        major_form="E",
        major_modality="daima_mutlaqa",
        minor_matter="musahedat",
        major_matter="nazariyyat",
        causal_role="cause_reality_and_mind",
        equivocation_note_tr="Filozofların 'bilkuvve (vehmen) sonsuz bölünme' ile 'bilfiil (hâricen) sonsuz parça mevcûdiyeti' arasındaki ayrımı Tehzîb s. 57-59'un merkezî münâzarasıdır.",
        equivocation_note_en="Distinguishes Aristotle's potential divisibility in imagination from actualized physical atomic parts (Bāqillānī / Juwaynī).",
        modal_critique_points_tr=(
            "1. Şekl-i Sânî (A-D1 + E-D2 -> E-D2): Netîce Dâime-i Mutlaka ile fizikî cismin bilfiil sonsuz bölünmesini reddeder.",
            "2. Tehzîb s. 58'de Teftâzânî ayrıca kürenin düzleme tek noktada değmesini cüz-i lâ-yetecezzâ lehine geometrik delîl olarak kurar!",
            "3. Modern Planck uzunluğu (1.6×10⁻³⁵ m) ve kuantum uzay-zaman ayrıklığı (Loop Quantum Gravity) tartışmalarıyla şaşırtıcı paralellik taşır.",
        ),
        modal_critique_points_en=(
            "1. Figure 2 yields universal E rejecting actual physical infinite division.",
            "2. Tahdhīb p. 58 invokes sphere-on-plane tangent point proof and Zeno's stadium/arrow arguments.",
            "3. Anticipates discrete spacetime debates (Planck scale / Quantum Gravity).",
        ),
        modern_bridge_tr="Zenon Dikotomi paradoksu, Planck ölçeği ayrık uzay-zaman (discrete spacetime) ve Aristotelesçi süreklilik (continuum) tartışmasının modelidir.",
        modern_bridge_en="Models Zeno's Dichotomy and discrete spacetime vs. mathematical continuum.",
    ),
    "tahdhib_ilm_juziyyat": ClassicalCaseStudy(
        id="tahdhib_ilm_juziyyat",
        category="kalam",
        tags=("tahdhib", "knowledge_of_particulars", "ibn_sina", "cambridge_change", "urfiyya_amma", "daruriyya_mutlaqa"),
        title_tr="Tehzîb (s. 82) — Allah'ın Değişen Cüz'îleri Bilmesi ve İlimde Değişmeme (Tagayyür-i İzâfet)",
        title_en="Tahdhīb (p. 82) — Divine Knowledge of Changing Particulars & No Intrinsic Change",
        title_ar="علم الله تعالى بالجزئيات المتغيرة وتغير الإضافة لا المضاف (تهذيب الكلام ص ٨٢)",
        context_tr=(
            "Felâsife 'Zeyd'in şimdi burada olduğunu bilmek, sonra olmadığını bilmekten farklıdır; demek ki cüz'îyi bilmek Zât'ta değişim gerektirir' der. "
            "Teftâzânî s. 82'de Şekl-i Sânî ile reddeder: 'Cüz'îlerin değişimine göre değişen sâdece mâlûm ile izâfettir (Örfiyye-i Âmme); "
            "hiçbir haricî izâfet değişimi zâtî sıfatı (kadîm ayna misâli) zâtında değiştirmez (Zarûriyye).' Netîce: Cüz'îleri bilmek İlâhî zâtta tagayyür değildir!"
        ),
        context_en=(
            "Al-Taftāzānī (Tahdhīb p. 82) answers Ibn Sīnā's problem of God knowing temporal particulars: "
            "Minor A(ʿUrfiyya ʿĀmma) ['Temporal knowledge tracks changes merely in the external relational linkage while events change']; "
            "Major E(Darūriyya Muṭlaqa) ['Mere relational shifts (Cambridge change) never alter the intrinsic attribute/knower']. Yields universal E!"
        ),
        figure=2,
        subject="Kadîm İlim Sıfatının Mütegayyir Cüz'îlere Taalluku",
        middle="Yalnız İlim-Mâlûm İzâfetinde Değişme Gösteren",
        predicate="Vâcib'in Zâtında Hakîkî Tagayyür (Hudûs)",
        minor_form="A",
        minor_modality="urfiyya_amma",
        major_form="E",
        major_modality="daruriyya_mutlaqa",
        minor_matter="nazariyyat",
        major_matter="evveliyat",
        causal_role="cause_reality_and_mind",
        equivocation_note_tr="Teftâzânî s. 82'de açıklar: 'İlim = İdrâk sûreti' denmeyip 'kendisinde her şeyin ayna gibi açıldığı taalluk sıfatı' olduğunda zâtta değişim doğmaz (sütunun sol/sağ değişimi gibi).",
        equivocation_note_en="Equivocation on 'knowledge is identical with passive imprint' vs. active non-material unveiling attribute.",
        modal_critique_points_tr=(
            "1. Şekl-i Sânî (A-W2 + E-D1 -> E-D2): İzâfetin değişmesi sıfatın zâtında hudûs gerektirmediğini Dâime-i Mutlaka ile kanıtlar.",
            "2. Modern A-Teorisi vs. B-Teorisi zaman ve Arthur Prior'un 'Tense Logic & Omniscience' (De Se / Now-knowledge) tartışmasıyla doğrudan bağlantılıdır!",
            "3. İbn Sînâ 'küllî vechle bilir' diyerek karşı kıyâs kurar; Teftâzânî ise doğrudan bilfiil cüz'î taalluku savunur.",
        ),
        modal_critique_points_en=(
            "1. Figure 2 yields universal E proving extrinsic relational shift leaves the knower unchanging.",
            "2. Directly engages A-Theory vs. B-Theory of time and Prior's omniscience of tensed truths.",
            "3. Contrasts Ibn Sīnā's universal-only mode with classical Ashʿarī/Māturīdī direct omniscience.",
        ),
        modern_bridge_tr="Peter Geach'in 'Cambridge Change' kavramı ile A. Prior'un 'Zamansal Kipler ve Her Şeyi Bilme (Omniscience)' probleminin klasik İslâm mantığındaki zirve çözümüdür.",
        modern_bridge_en="Solves the problem of divine omniscience of tensed facts via Geach's 'Cambridge Change' distinction.",
        counter_syllogism={
            "title_tr": "İbn Sînâ Karşı Kıyâsı — Değişmez İlmin Küllîliği",
            "title_en": "Ibn Sīnā Counter-Syllogism — Immutability Requires Universal Way",
            "figure": 1,
            "subject": "Zamansal Şahıs Bilgisi (Şimdi/Sonra)",
            "middle": "Zâtî Değişime Paralel İntibâ",
            "predicate": "Kadîm Vâcip için Mümteni‘",
            "minor_form": "A",
            "minor_modality": "mashruta_amma",
            "major_form": "E",
            "major_modality": "daruriyya_mutlaqa",
            "ashari_counter_tr": "Teftâzânî Suğrâyı Men‘ eder: İlâhî ilim maddeye veya zihne intibâ eden bir 'resim' değil, hâdisâtı küllî-cüz'î ayna gibi ihâta eden tek kadîm sıfattır.",
            "ashari_counter_en": "Taftāzānī blocks Minor (Manʿ): divine knowledge is not a passively acquired mental impression.",
        },
    ),
    "tahdhib_taklif_abi_lahab": ClassicalCaseStudy(
        id="tahdhib_taklif_abi_lahab",
        category="kalam",
        tags=("tahdhib", "abi_lahab", "taklif", "foreknowledge", "imkan_bi_l_dhat", "mutlaqa_amma", "mashruta_amma"),
        title_tr="Tehzîb (s. 93) — Ebû Leheb'in İmanla Teklîfi (Zâtî İmkân vs. İlm-i Ezelî ile İmtinâ)",
        title_en="Tahdhīb (p. 93) — Obligation of Abū Lahab & Foreknowledge Paradox (Imtināʿ bi-l-Ghayr)",
        title_ar="تكليف أبي لهب والممتنع بالغير مقابل الممتنع بالذات (تهذيب الكلام ص ٩٣)",
        context_tr=(
            "İtiraz: 'Kur'ân Ebû Leheb'in iman etmeyeceğini haber verdiğine göre, iman etmesiyle mükellef kılınması iki nakîzi birleştirmek (tenâkuz) değil midir?' "
            "Teftâzânî s. 93'te müveccehât kılıcıyla çözer: 'Ebû Leheb'in imanı zâtı itibârıyla bilfiil mümkindir / kulun kudretine dahildir (Mutlaka-i Âmme); "
            "zâtında mümkin ve kudrete dâhil olan her şey, muhâlif haber/ilm-i sâbık bulunsa bile teklîf şartı sürdükçe teklîfe sâlihtir (Meşrûta-i Âmme).' "
            "Çünkü ilim mâlûma tâbidir; 'İmtinâ bi-l-Ghayr' zâtî imkânı iptal etmez!"
        ),
        context_en=(
            "Al-Taftāzānī (Tahdhīb p. 93) solves the Divine Foreknowledge Paradox: Minor A(Mutlaqa ʿĀmma) ['Abū Lahab's faith is an act falling actually within human power/possibility per se']; "
            "Major A(Mashrūṭa ʿĀmma) ['Every act within human power per se remains validly commanded despite foreknowledge of non-occurrence']. Separates necessity of the consequence from necessity of the consequent!"
        ),
        figure=1,
        subject="Ebû Leheb'in İman Etmesi (Fiil-i İhtiyârî)",
        middle="Zâtında Mümkin ve Kulun Kudretine Dâhil Olan",
        predicate="Teklîf-i İlâhîye Sâlih (Cem‘-i Nakîzeyn Olmayan)",
        minor_form="A",
        minor_modality="mutlaqa_amma",
        major_form="A",
        major_modality="mashruta_amma",
        minor_matter="evveliyat",
        major_matter="nazariyyat",
        causal_role="cause_reality_and_mind",
        equivocation_note_tr="'Zâtî İmkânsızlık (İmtinâ bi-z-zât: cem‘-i nakîzeyn)' ile 'Ezelî ilmin taallukuyla vâki olmaması (İmtinâ bi-l-gayr)' arasındaki modal kapsam farkı bütün problemi çözer.",
        equivocation_note_en="Exact Boethian/Ockhamist distinction between □(Knows ¬P → ¬P) [Necessity of Consequence] and Knowable ¬P → □¬P [Modal Fallacy].",
        modal_critique_points_tr=(
            "1. Şekl-i Evvel (A-A1 + A-W1 -> A-W2 / A1): İman zâtında mümkin olduğu için teklîfin cem‘-i nakîzeyn olmadığı çıkar.",
            "2. Modern modal mantıkta '□(Eğer Allah ¬P biliyorsa ¬P olur)' önermesinden '¬P zorunludur (□¬P)' çıkarmak en meşhur Modal Kapsam Hatâsıdır (Modal Scope Fallacy)!",
            "3. Tehzîb s. 93, İlm-i İlâhî ile İnsan Özgürlüğü meselesini (Pike / Plantinga Free Will & Foreknowledge) asırlar önce aynı modal kaideyle çözmüştür.",
        ),
        modal_critique_points_en=(
            "1. Figure 1 yields actual admissibility of obligation without logical contradiction.",
            "2. Exposes the classic Modal Scope Fallacy confusing □(K_g ¬P → ¬P) with K_g ¬P → □¬P.",
            "3. Direct medieval parallel to Plantinga's Ockhamist reply to Nelson Pike.",
        ),
        modern_bridge_tr="Nelson Pike'ın İlâhî Önbilgi ve Özgür İrâde paradoksunu çözen □(K¬P → ¬P) ≠ (K¬P → □¬P) kâidesinin birebir İslâm mantığı karşılığıdır.",
        modern_bridge_en="Exact match for the Boethian/Plantinga solution to the Divine Foreknowledge & Freedom paradox.",
    ),
    "tahdhib_iadat_madum": ClassicalCaseStudy(
        id="tahdhib_iadat_madum",
        category="kalam",
        tags=("tahdhib", "resurrection", "maad", "parfit", "personal_identity", "daima_mutlaqa", "mumkina_amma"),
        title_tr="Tehzîb (s. 104-105) — İâde-i Ma‘dûm & Âkil-Me’kûl (Yamyam) Şüphesi (Şahsiyet Özdeşliği)",
        title_en="Tahdhīb (pp. 104–105) — Re-Creation of the Non-Existent & The Cannibal Paradox",
        title_ar="إعادة المعدوم وشبهة الآكل والمأكول والهوية الشخصية (تهذيب الكلام ص ١٠٤-١٠٥)",
        context_tr=(
            "Teftâzânî s. 104-105: 'Mümkinin zâtî imkânı yokluk döneminde de dâimâ bâkîdir (Dâime-i Mutlaka); zâtî imkânı bâkî olan her şeyin "
            "Kâdir-i Muhtâr tarafından yeniden yaratılması (aslî eczâ korunarak Âkil-Me’kûl şüphesini aşacak biçimde) aklen mümkindir (Mümkin-i Âmme).' "
            "Modern kişisel özdeşlik (Personal Identity / Derek Parfit) ve beden sürekliliği tartışmalarının klasik zirvesidir!"
        ),
        context_en=(
            "Tahdhīb (pp. 104–105) defends bodily resurrection against the Cannibal Paradox (Ākil wa-Maʾkūl): Minor A(Dā’ima Muṭlaqa) "
            "['Every contingent essence perpetually retains its intrinsic possibility of existence even while absent']; Major A(Mumkina ʿĀmma) "
            "['Whatever retains intrinsic possibility can be re-instantiated with preserved core parts (ajzāʾ aṣliyya)']. Yields M1!"
        ),
        figure=1,
        subject="Yok Olmuş İnsanın Aslî Cüzleri (Mübde’)",
        middle="Zâtî İmkânı Vakitler İçinde Dâimâ Bâkî Olan",
        predicate="Yeniden İâde Edilmesi Mümkin (Mu‘âd)",
        minor_form="A",
        minor_modality="daima_mutlaqa",
        major_form="A",
        major_modality="mumkina_amma",
        minor_matter="nazariyyat",
        major_matter="evveliyat",
        causal_role="cause_reality_and_mind",
        equivocation_note_tr="Filozofların 'iki varlık arasına tam yokluk girerse sayısal özdeşlik (bi-aynihî) kalmaz' itirâzına karşı Teftâzânî 'zâtî imkânın zeval bulmaması ve aslî parçaların muhafazası' ile cevap verir (s. 104-105).",
        equivocation_note_en="Debates numerical identity across temporal gaps (gappy existence) vs. qualitative replica problem.",
        modal_critique_points_tr=(
            "1. Şekl-i Evvel Barbara (A-D2 + A-M1 -> A-M1): Aklî cevâzı (Mümkin-i Âmme) kanıtlar; bilfiil vukû ise sem‘î (naklî) delîle dayanır — tıpkı Ru’yetullah gibi!",
            "2. Yamyam şüphesi (bir insanın başkasını yemesiyle aynı maddenin iki ruha aslî parça olması): Teftâzânî 'fuzlî parçaların değil yalnız aslî parçaların ilâhî hıfzını' ileri sürer.",
            "3. Derek Parfit ve John Locke'un 'Personal Identity & Teletransportation' problemlerinin 14. yüzyıldaki birebir tartışmasıdır.",
        ),
        modal_critique_points_en=(
            "1. Figure 1 yields modal possibility (mumkina_amma); revelation secures actual occurrence.",
            "2. Solves the Cannibal Paradox by distinguishing essential bodily atoms (ajzāʾ aṣliyya) from metabolic superfluities.",
            "3. Mirrors Locke & Parfit on numerical personal identity across spatio-temporal gaps.",
        ),
        modern_bridge_tr="John Locke & Derek Parfit'in 'Kişisel Özdeşlik / Parçalı Varoluş (Gappy Existence)' ve Peter van Inwagen'ın 'Simulacrum / Body-Snatching' tezlerinin klasik Kelâmî versiyonudur.",
        modern_bridge_en="Connects Locke/Parfit on personal identity across gappy existence with classical Kalām mereology.",
    ),
    "tahdhib_iman_tasdiq_ikhtiyar": ClassicalCaseStudy(
        id="tahdhib_iman_tasdiq_ikhtiyar",
        category="kalam",
        tags=("tahdhib", "iman", "tasdiq", "doxastic_voluntarism", "mashruta_amma", "mutlaqa_amma"),
        title_tr="Tehzîb (s. 113-115) — İmanın İhtiyârî Tasdîk ve İz‘ân Oluşu (Doxastic Voluntarism)",
        title_en="Tahdhīb (pp. 113–115) — Faith (Īmān) as Volitional Assent vs. Doxastic Voluntarism",
        title_ar="حقيقة الإيمان والتصديق والإذعان الاختياري (تهذيب الكلام ص ١١٣-١١٥)",
        context_tr=(
            "İtiraz (s. 114): 'Tasdîk bir kalp keyfiyetidir (ilimdir), fiil değildir; öyleyse iman nasıl teklîfe/seçime konu olur?' "
            "Teftâzânî s. 114-115'te çözer: 'Emredilen her kalbî hâl, sebeplerine bilfiil yönelme şartıyla ihtiyârîdir (Meşrûta-i Âmme); "
            "delîle yönelip iz‘ân etmek kullarda bilfiil gerçekleşen kesbî bir durumdur (Mutlaka-i Âmme).' "
            "Böylece sâdece bilme (Ehl-i Kitâp inkârı) ile kalbî kabul/iz‘ân (gerçek iman) ayrılır!"
        ),
        context_en=(
            "Tahdhīb (pp. 113–115) resolves Epistemic Involuntarism regarding Faith: Minor A(Mashrūṭa ʿĀmma) "
            "['Every cognitive assent, insofar as acquired via voluntary inquiry & submission (idhʿān), is voluntary']; "
            "Major A(Mutlaqa ʿĀmma) ['Everything thus voluntary falls actually within moral accountability']. Separates bare knowledge from willing assent!"
        ),
        figure=1,
        subject="Şer‘î İman (Kalbî Tasdîk ve İz‘ân)",
        middle="İhtiyârî Sebeplere Mübâşeret ve Kabûl ile Kesbedilen Hâl",
        predicate="Teklîf ve Sorumluluğa Muhatap",
        minor_form="A",
        minor_modality="mashruta_amma",
        major_form="A",
        major_modality="mutlaqa_amma",
        minor_matter="fitriyyat",
        major_matter="musahedat",
        causal_role="cause_reality_and_mind",
        equivocation_note_tr="'Salt ma‘rifet/bilme' (bazı kâfirlerin bildiği halde kibirle inkâr etmesi — Tehzîb s. 114-115) ile 'kalbî iz‘ân ve kabûl (Farsça: bigeravîden)' arasındaki ayrım kritik önemdedir.",
        equivocation_note_en="Separates passive awareness (maʿrifa without assent) from volitional cognitive submission (idhʿān / tasdīq).",
        modal_critique_points_tr=(
            "1. Şekl-i Evvel (A-W1 + A-A1 -> A-A1 Mutlaka-i Âmme): İmanın bilfiil sorumluluk alanına girdiğini gösterir.",
            "2. Tehzîb s. 114'te 'mütekellef olanın yalnız makûle-i fiil olması şart değildir; kıyâm, ku‘ûd ve tefekkür gibi keyfiyetler de sebepleriyle ihtiyârîdir' denir.",
            "3. Çağdaş epistemolojide Bernard Williams ve William Alston'ın 'Doxastic Voluntarism' (İnanç üzerinde doğrudan vs. dolaylı irâde kontrolü) tartışmasıyla birebir aynıdır!",
        ),
        modal_critique_points_en=(
            "1. Figure 1 validates indirect volitional responsibility for cognitive assent.",
            "2. Distinguishes external compulsion/bare perception from chosen attention & assent.",
            "3. Mirrors modern Epistemology on Direct vs. Indirect Doxastic Voluntarism (Alston / Williams).",
        ),
        modern_bridge_tr="William Alston ve Bernard Williams'ın 'İnanç İstemciliği (Doxastic Voluntarism)' ve 'Dolaylı İrâdî Kontrol' tartışmasının birebir Kelâmî çözümüdür.",
        modern_bridge_en="Exact pre-modern solution to Alston & Williams's debate over Indirect Doxastic Voluntarism.",
    ),
    "khunaji_madula_vs_saliba": ClassicalCaseStudy(
        id="khunaji_madula_vs_saliba",
        category="falsafa",
        tags=("khunaji", "jumal", "madula", "empty_subject", "russell", "mutlaqa_amma", "daima_mutlaqa"),
        title_tr="Hûnecî (Cümel s. 1-2) & Tehzîb (s. 8) — Boş Küme Mevzûu ('Ankâ') ve Mûcebe-i Ma‘dûle vs. Sâlibe",
        title_en="Al-Khūnajī (Jumal pp. 1–2) & Tahdhīb (p. 8) — Empty Subject (ʿAnqāʾ) & Maʿdūla",
        title_ar="الموضوع المعدوم والفرق بين الموجبة المعدولة والسالبة المحصلة (جمل الخونجي ص ١-٢)",
        context_tr=(
            "Hûnecî (Cümel s. 1-2) & Teftâzânî (s. 8): 'Hâriçte bulunmayan Ankâ/Zümrüdüanka mevcut olmayan şeydir [Mûcebe-i Ma‘dûle];' "
            "ile 'Ankâ mevcut değildir [Sâlibe-i Muhassala]' aynı değildir! "
            "Hâricî okumada Ankâ yokken Mûcebe-i Ma‘dûle YANLIŞ, Sâlibe-i Muhassala ise DOĞRUDUR (Ehass/A‘amm asimetrisi). Russell'ın 'Fransa Kralı Keldir' (1905) analizinin 700 yıl önceki İslâm mantığı çözümüdür!"
        ),
        context_en=(
            "Al-Khūnajī (Jumal pp. 1–2) & Tahdhīb (p. 8): Why affirmative Maʿdūla ('Phoenix is non-seeing') is FALSE when Phoenix does not exist, whereas negative Muḥaṣṣala "
            "('Phoenix is not seeing') is TRUE! Formalized here in Fig 2: Every true Khārijiyya affirmative entails subject-existence (A1); no nonexistent empty term satisfies subject-existence (E-D2)."
        ),
        figure=2,
        subject="Ankâ (Hâriçte Olmayan Mevzû / Şu Anki Fransa Kralı)",
        middle="Hâricî Vücûda (Mevcut Mevzûa) Sâhip Olan",
        predicate="Hâricî Mûcebe-i Ma‘dûle İle Doğrulanabilen",
        minor_form="E",
        minor_modality="daima_mutlaqa",
        major_form="A",
        major_modality="daruriyya_mutlaqa",
        minor_matter="evveliyat",
        major_matter="evveliyat",
        causal_role="cause_reality_and_mind",
        equivocation_note_tr="İki terimli (sünâiyye) ifadede 'Zeyd basîr-olmayandır' ile 'Zeyd basîr değildir' lafzen karışabilir; Hûnecî bu yüzden sülâsiyye râbıta ('hüve lâ-basîr' vs 'leyse hüve basîran') ayrımını koyar.",
        equivocation_note_en="Bipartite copula-less Arabic blurs affirmative maʿdūla and negative muḥaṣṣala unless resolved via tripartite rābiṭa or speaker intention (Jumal p. 2).",
        modal_critique_points_tr=(
            "1. Şekl-i Sânî (E-D2 + A-D1 -> E-D2): Mevzû yoksa hiçbir hâricî mûcebe (ma‘dûle dâhil) sâdık olamaz!",
            "2. MadulaEngine modülümüzle bizzat test edildiğinde 'Ankâ basîr-olmayandır (mûcebe-i ma‘dûle)' = False, 'Ankâ basîr değildir (sâlibe-i muhassala)' = True çıkar!",
            "3. Bertrand Russell'ın (On Denoting, 1905) 'İç kaplamalı varlık iddiâsı' ile birebir aynı mantıksal mekanizmadır!",
        ),
        modal_critique_points_en=(
            "1. Figure 2 Cesare confirms empty terms cannot make affirmative predications true in Khārijiyya.",
            "2. Automated directly inside `MadulaEngine` alongside al-Khūnajī's 4-relation square.",
            "3. Historically anticipates Bertrand Russell's 1905 Theory of Descriptions ('Present King of France').",
        ),
        modern_bridge_tr="Bertrand Russell'ın 'On Denoting (1905)' ve Serbest Mantık (Free Logic) teorisindeki 'varoluş varsayımı (existential import)' çözümünün tam klasik karşılığıdır.",
        modern_bridge_en="Exact precursor to Russell's 1905 Theory of Descriptions and modern Free Logic on empty terms.",
    ),
    "khunaji_shartiyyat_conversion": ClassicalCaseStudy(
        id="khunaji_shartiyyat_conversion",
        category="falsafa",
        tags=("khunaji", "jumal", "fig4", "aks", "imkan_akhass", "daruriyya_mutlaqa", "daima_mutlaqa"),
        title_tr="Hûnecî (Cümel s. 2-3) — Şekl-i Râbi‘ Sâlibe Aksı & İmkan-ı Ehass İnceliği",
        title_en="Al-Khūnajī (Jumal pp. 2–3) — Figure 4 Negative Conversion & Super-Special Possibility",
        title_ar="انعكاس السالبة في الشكل الرابع والإمكان الأخص في جمل الخونجي (ص ٢-٣)",
        context_tr=(
            "Hûnecî (Cümel s. 2-3): Şekl-i Râbi‘de sâlibenin ancak küllî vakit/efrâd umûmuyla aksedebileceğini ve bunun için ya Dâim/Zarûrî ya da Altı Mün‘akise şartını vurgular; "
            "Suğrâ E(Zarûriyye-i Mutlaka) + Kübrâ A(Dâime-i Mutlaka) tertîbinde tertîb aksı ve sâlibe netîce aksıyla zarûreten/dâimen sâlibe netîce çıkar!"
        ),
        context_en=(
            "Al-Khūnajī (Jumal pp. 2–3) codifies Figure 4 modal conditions (contrasting Qudamāʾ vs. post-classical conversion rules): "
            "Minor E(Darūriyya Muṭlaqa) + Major A(Dā’ima Muṭlaqa) in Fig 4 reduces via transposition (`aks_tartib`) to yield E(Dā’ima Muṭlaqa)!"
        ),
        figure=4,
        subject="Mümteni‘ bi-zâtihî (Kendinde Çelişik)",
        middle="Varlığı Tüm Vakitlerde Zorunlu Olmayan (İmkân-ı Ehass)",
        predicate="Kadîm Vâcib (Zâtıyla Zorunlu Varlık)",
        minor_form="E",
        minor_modality="daruriyya_mutlaqa",
        major_form="A",
        major_modality="daima_mutlaqa",
        minor_matter="evveliyat",
        major_matter="evveliyat",
        causal_role="cause_reality_and_mind",
        equivocation_note_tr="Hûnecî Cümel s. 2'de İmkân-ı Ehass'ı 'hem zâtî hem vasfî hem vaktî tüm zarûretlerin iki taraftan selbi' diye tanımlar; bu da Vâcib ve Mümteni‘ ile tam zıt kutbu oluşturur.",
        equivocation_note_en="Highlights Khūnajī's distinction between Imkān Akhaṣṣ (denying every necessity) and D1/D2 perpetual domains.",
        modal_critique_points_tr=(
            "1. Şekl-i Râbi‘ 3. Darb (E-D1 + A-D2 -> E-D2): Hûnecî'nin 'terkîbi Şekl-i Evvel'e çevirip netîceyi aks etme' (aks_tartib) kuralıyla üretkendir.",
            "2. Eğer Suğrâ E(Mutlaka-i Âmme) olsaydı aks-i müstevîsi yapılamayacağı için Hûnecî s. 3 kâidesince F4_MOOD3_COND ile akîm kalırdı!",
            "3. İki okul (`shamsiyya_gelenbevi` vs `qudama`) arasındaki Şekl-i Râbi‘ sâlibe aksı tartışmasının temel referans örneğidir.",
        ),
        modal_critique_points_en=(
            "1. Figure 4 Mood 3 (E-D1 + A-D2 -> E-D2) demonstrates Khūnajī's `aks_tartib` transposition proof.",
            "2. Weakening Minor to E(Mutlaqa) triggers F4_MOOD3_COND sterility (non-convertible universal negative).",
            "3. Directly bridges Jumal pp. 2–3 conversion theory with Shamsiyya's 8 Figure-4 moods.",
        ),
        modern_bridge_tr="İkili/Üçlü kipliklerin simetri kırılması (Conversion under Restricted Domains) ve Imkân-ı Ehass (□-serbest olumsallık) modellemesidir.",
        modern_bridge_en="Demonstrates conversion asymmetry across essential (D1/D2) vs. super-contingent domains.",
    ),
}
