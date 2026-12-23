# Muwajjahāt / Müveccehât Machine (v2.0)

Complete Post-Classical Islamic Modal Logic & Kalām Workbench built cover-to-cover from **6 Classical Masterworks**, bridged with **Modern Symbolic Modal & Temporal Logic ($\Box / \Diamond / \mathbf{G} / \mathbf{F}$)** — and packaged as a **Downloadable 43,200-Verdict (3-School × 14,400-Mood) Portable & Offline Machine**:

1. ***Burhān-ı Gelenbevî*** (برهان الكلنبوي — 664 pages, live PDF search & rules)
2. ***Taḥrīr al-Qawāʿid al-Manṭiqiyya*** (تحرير القواعد المنطقية شرح الرسالة الشمسية — Rāzī & Kātibī)
3. ***Kitāb al-Jumal fī al-Manṭiq*** (كتاب الجمل في المنطق — Afḍal al-Dīn al-Khūnajī, Shamela #719)
4. ***Matn Tahdhīb al-Manṭiq wa-l-Kalām*** (متن تهذيب المنطق والكلام — Saʿd al-Dīn al-Taftāzānī, 128 pages)
5. ***Mantık Risâleleri*** (*Suğrâ, Kübrâ, Dürre, Velediyye, Gurre, Mîzânü'l-Ezhân* — Seyyid Şerîf Cürcânî & Mehmed Hâlis Efendi, 348 pages)
6. ***al-Ṣaḥāʾif al-Ilāhiyya*** (الصحائف الإلهية — Shams al-Dīn al-Samarqandī, 520 pages)

### v2.0'da Yeni / New in v2.0

- **Her büyüklükte geçerli ispat** (Kıyâs Kurucu ve Müstakil Denetim sekmeleri, `prove`): Önceki sürümler küçük durumları tarar, karşı örnek bulamazsa “doğrulandı” derdi. Artık her netîcenin, âlem, vakit ve ferd sayısına bağlı olmayan bir ispatı veya bir karşı örneği var; kararsız kalan yok. / Earlier versions searched small situations and said “confirmed” when they found no counterexample. Now every conclusion has either a proof that does not depend on the number of worlds, times or individuals, or a counterexample. None is left undecided.
- **Okunabilir burhân-ı hulf**: Kıyâs Kurucu, netîcenin altında ispatı numaralı satırlarla, Türkçe ve İngilizce gösterir. / The Qiyās Builder tab writes the proof out in numbered lines, in Turkish and English.
- **Başka bir ispatlayıcıya sorma / Asking another prover**: `prove ... --smt2 dosya.smt2`, soruyu Z3 ve cvc5'in okuduğu dilde yazar (`unsat` = geçerli). / Writes the question in the language Z3 and cvc5 read (`unsat` means valid).

| Sütun / Column | Müntic / Productive | İspatlanan / Proved | Çürütülen / Refuted | Öncülleri çelişen / Premises clash |
|---|---|---|---|---|
| Şemsiyye / Gelenbevî | 2.944 | 2.912 | 0 | 32 |
| Kudemâ | 2.894 | 2.862 | 4 | 28 |
| Fârâbî | 3.244 | 1.907 | 1.305 | 32 |

Varsayılan sütunda netîceler, meşrûtanın iki okuyuşunda da (“vasıf sürdükçe” ve “vasıf şartıyla”) ispatlanır; 39 aksin hepsi de ispatlıdır. / In the default column the conclusions are proved on both readings of the mashrūṭa, and all 39 conversions are proved too.

**Düzeltilen hatâ / Corrected mistake.** v1.9'da denetleyicinin görüşü, varsayılan sütunun 146 darbında çıkan netîceler arasında en az bir yanlış netîce de sayıyordu (84'ünde “daha kuvvetlisi de çıkar”, 62'sinde “makine akîm diyor, fakat netîce çıkar” derken); sebebi yalnız iki âlem ve iki vakte bakmasıydı. Aynı sebeple Ders Yolu, iki hâssanın mûcebesinin aksini hiç sormuyordu. Şimdi kitaplardaki aks, yani *hîniyye-i lâ-dâime*, çıkabilecek en kuvvetli mûcebe netîce olarak ispatlanıyor. Makinenin kendi netîceleri ve yayımlanan sayılar değişmedi. / On 146 moods of the default column the checker's opinion in v1.9 listed at least one conclusion that does not follow (on 84 as “something stronger also follows”, on 62 where the machine says sterile), because it looked at only two worlds and two times. For the same reason the study path never asked for the converse of the two affirmative khāṣṣas. The converse given in the books, *ḥīniyya lā dāʾima*, is now proved to be the strongest affirmative one. The machine's own conclusions and the published counts did not change.

**İspatın sınırı / What a proof does not show.** İspatlar, kaziyyelere verdiğimiz mânâlara dayanır. Bu mânâların *Tahrîr* veya *Gelenbevî*'deki mânâ olduğunu göstermez; bunu metinleri okuyan biri kontrol etmelidir. / The proofs rest on the meanings we gave the propositions. They do not show that *Taḥrīr* or Gelenbevî meant the same; a reader of the texts has to check that.

### v1.9'da Yeni / New in v1.9

- **Kâideler ve Şâhidleri** (Müstakil Denetim sekmesi, `witnesses`): Aks ve muhtelitâtın 14 bahsinde kimin ne dediği, İbn Arafe'nin *el-Muhtasar*'ındaki ibâreyle (Şâmile sayfasına bağlantılı). Yanında makinenin hangi sütununun aynı netîceyi verdiği ve denetleyicinin o sözü hangi okuyuşta geçerli bulduğu durur. / Who held what on 14 rules of conversion and mixed moods, in the words of Ibn ʿArafa's *Mukhtaṣar* with links to the pages, set beside the machine's three columns and the readings on which the checker finds each position valid.
- **Şâmile'de Canlı Ara** (Üç Kitapta Ara sekmesi, `shamela`): Yalnız düğmeye basınca çalışır. Sorudaki (veya sorudan çıkarılan) Arapça ibâreler `mcp.shamela.ws` adresine gönderilir; başka bir şey gönderilmez, gelen metin saklanmaz. / Runs only when you press the button. It sends the Arabic phrases in, or derived from, your question to `mcp.shamela.ws` and nothing else, and stores nothing that comes back.
- **Kelâm iktibasları**: Âmidî, Gazzâlî, Râzî ve Bâkıllânî'den, matbû sayfa numarasıyla on yeni ibâre. / Ten more quotations with printed page numbers.
- **Kaynak araştırması / Resources**: [docs/RESOURCES.md](docs/RESOURCES.md).

**Değişen kâideler / Changed rules** (varsayılan ve Kudemâ sütunlarının 14.400'er hükmü aynıdır; Fârâbî sütununda 286 netîce zayıfladı / all 14,400 verdicts of the default and Qudamāʾ columns are the same; 286 conclusions in the Fārābī column became weaker):
- Fârâbî sütununda vasfiyye olmayan mûcebeler artık *mümkine-i âmme* olarak akseder; önceki netîceler bu okuyuşta çürüktü. Çürütülen darb sayısı 1.359'dan 1.305'e indi. / In the Fārābī column non-descriptional affirmatives now convert to a general possible; the earlier results were refuted on that reading. Refuted moods fall from 1,359 to 1,305.
- Kudemâ sütununda iki hâssanın cüz'î sâlibesi aksetmez (İbn Arafe'nin ilk mantıkçılardan nakli). / In the Qudamāʾ column the particular negatives of the two khāṣṣas no longer convert, as Ibn ʿArafa reports of the earliest logicians.
- “Ba‘zısında lâ-devâm” kaydı artık kıyâsın netîcesine taşınmaz. / The rider “not perpetually, of some” is no longer carried into a conclusion.
- `verify --save` hatâ veriyordu, düzeltildi. / `verify --save` used to crash; fixed.

### v1.8'de Yeni / New in v1.8

- **Umûr-ı Âmme** (sekme, `umur`): 5 bahiste 12 mesele. Mezhebler, kıyâs sûretinde deliller, itirazlar, modern karşılığı ve mukayesenin nerede bozulduğu. / Twelve general questions of kalām with positions, arguments as syllogisms, objections, the modern counterpart and its limits.
- **Üç Kitapta Ara** (sekme, `ask`): *Tehzîb*, *Tahrîr* ve *Burhân-ı Gelenbevî* içinde Türkçe, Arapça veya İngilizce soruyla mânâya göre arama. / Search by meaning across the three books.
- **Ders Yolu** (sekme, `study`): Hatâlarınıza göre soru seçen 10 ders. İlerleme yalnız tarayıcınızda durur. / Ten lessons that adapt to your mistakes. Progress stays in your browser.
- **Müstakil Denetim** (sekme, `verify`): Makinenin kâidelerini kullanmayan ikinci bir motor 14.400 darbı üç mezhebde sınar; Kıyâs Kurucu her netîcede onun görüşünü de gösterir. / A second engine that shares no rules with the machine tests every mood and gives a second opinion on each verdict.
- **Kaynak etiketleri / Source labels**: her yer alıntı mı, bölüm başlığı mı, özet mi, modern yorum mu olduğunu söyler. / Each passage says whether it is a quotation, a section title, a summary or a modern interpretation.

**Değişen kâide / Changed rule.** Küllî sâlibe zarûriyye, varsayılan (Şemsiyye / Gelenbevî) sütununda artık kendisi olarak değil *dâime-i mutlaka* olarak akseder; mevzû fiilen S olan ferdler ise eski kâidenin karşı örneği vardır. Kudemâ ve Fârâbî sütunlarında eski kâide durur. İbn Arafe'ye göre dâime sözü müteahhirînindir, “kendisi gibi” sözü İbn Sînâ ile Fahreddin er-Râzî'nindir. **Tahrîr ve Şemsiyye'nin kendi ibâreleri henüz karşılaştırılmadı.** / In the default column a universal negative necessary proposition now converts to a perpetual, because the old rule has a counterexample when the subject means what is actually S. Ibn ʿArafa ascribes the perpetual to the later logicians and “as itself” to Avicenna and Fakhr al-Dīn al-Rāzī. **The wording of the Taḥrīr and the Shamsiyya themselves has not been compared yet.**

**Bilinen sınırlar / Known limits.**
- Fârâbî sütununda çürütülen 1.305 darbın 153'ü dışındakiler, vasfın bu okuyuşta nasıl anlaşılacağına dair bir kabûle bağlıdır; kesin hüküm sayılmamalıdır. / In the Fārābī column all but 153 of the 1,305 refuted moods depend on an assumption about the description, so they are not settled.
- Kelâm delillerinin öncüllerine verilen cihetler metinlerde yazmaz; programın sûretlendirmesidir. Tercümeler de programa âittir. / The modes on the kalām premises are this program's formalisation, and the translations are its own.
- *Tehzîb* için bölüm başlıkları, *Tahrîr* için özetler aranır. Kendi PDF'lerinizi `sources/` klasörüne koyup (veya `MUWAJJAHAT_SOURCES` ile klasörü gösterip) `index-books` çalıştırın. Bu metin bilgisayarınızda kalır, pakete ve depoya girmez. / Tahdhīb is searched by section title and Taḥrīr by summary until you index your own PDFs; that text stays on your computer.
- ML modelleri makinenin kendi hükümleriyle eğitilir; yüksek isabet mantığın doğruluğunu göstermez. / The ML models are trained on the machine's own verdicts, so high accuracy does not show that the logic is right.

```powershell
.\.venv\Scripts\python.exe -m muwajjahat_machine umur                 # 12 mesele
.\.venv\Scripts\python.exe -m muwajjahat_machine umur tasalsul
.\.venv\Scripts\python.exe -m muwajjahat_machine ask "İki şey birbirinin sebebi olabilir mi?"
.\.venv\Scripts\python.exe -m muwajjahat_machine study
.\.venv\Scripts\python.exe -m muwajjahat_machine verify
.\.venv\Scripts\python.exe -m muwajjahat_machine prove 3 A urfiyya_amma I waqtiyya
.\.venv\Scripts\python.exe -m muwajjahat_machine witnesses
.\.venv\Scripts\python.exe -m muwajjahat_machine shamela "الواحد لا يصدر عنه إلا الواحد" --scope kalam
.\.venv\Scripts\python.exe -m muwajjahat_machine index-books
```

### Key Capabilities
- **Kemâl-i Kalite & Canlı Stüdyo (v1.7)**:
  - **Evrensel Arama (`Ctrl+K` / `GET /api/search/global`)**: 50 vaka, 15 cihet, 14 mugâlata, 37 sözlük terimi ve 7 Zabt ağacında Türkçe/Arapça/İngilizce tek kutudan canlı arama ve tek tıkla ilgili sekmeye/öğeye sıçrama.
  - **Yazma / Gece Teması (`📜 Yazma` / `🌙 Gece`)**: `localStorage` ile kalıcı Osmanlı yazma-kağıdı açık okuma teması (çevrimdışı HTML sürümde de `#theme-btn` ile aktif).
  - **Sekmeler Arası Derin Bağlantılar (`Aç →`)**: 15×15 Muhtelitât ısı haritası, Tahlîl-i Kıyâs, Kıyâs-ı Muzmar ve Kelâm Tenkid laboratuvarından tek tıkla Kıyâs Kurucu & Akademik Rapor (`.html`) sekmesine aktarım.
  - **Sistem Özeti (`GET /api/system/overview`) & Külliyât Bölüm 8**: 7 Zabt ağacı, 8 Vahdet örneği, Lawāḥiq/Kemâl-i Şartiyyât ve ML Kānûn özeti Markdown Külliyât'a eklendi.
  - **Çevrimdışı HTML Paritesi**: `Muwajjahat_Offline_Machine_v2.0.html` içinde canlı 3-daire **Venn SVG (`#oq-venn`)**, **Çevrimdışı Tahlîl-i Kıyâs (`#ot-btn`)** ve **Yazma/Gece tema anahtarı (`#theme-btn`)**.
- **Lawāḥiq al-Qiyās ([lawahiq.py](src/muwajjahat_machine/lawahiq.py))**:
  - `MudmarEnthymemeEngine` (*Kıyâs-ı Muzmar*): Tek verilen öncül ve hedeflenen netîceden eksik/gizli öncülü (*mukaddime-i matviyye*) Şekl 1–4 × 15 cihet arasında en zayıf yeterli güçle bulur ve SVG şema çizer.
  - `TamthilUsuliEngine` (*Kıyâs-ı Temsîlî & 5 Kavâdih*): *Asl, Fer‘, İllet, Hüküm* üzerinden Şekl-1 ircâsı ve *Nakz, Fark, Adem-i Te'sîr, Kalb, Mu‘âraza* itiraz denetimi.
  - `HasriyyaExclusiveEngine` (*Kaziyye-i Hasriyye*): «Yalnızca / Ancak / İnnemâ / İllâ» önermelerinde *mantûk*, *mefhûm-ı muhâlefet*, *münfasıla tenâkuz* ve küllî *aks-i müstevî* terfîsi.
- **Kemâl-i Şartiyyât ([shartiyyat.py](src/muwajjahat_machine/shartiyyat.py))**:
  - `evaluate_munfasilatayn`: *Min al-Munfaṣilatayn* (Gelenbevî s. 575–581 — iki munfasılanın müşterek cüz hazfi veya *Hakîkıyye* lüzûmu).
  - `evaluate_muttasila_plus_munfasila` & `evaluate_hamliyya_muttasila`: Karma *Muttasıla + Munfaṣıla* ve *Muttasıla + Hamlî* iktirânları (Gelenbevî s. 582–585).
  - `contrapose_conditional`: Şartıyye *Aks-i Nakîz* (`A → B ⊢ ¬B → ¬A`).
- **Multi-Paragraph Treatise Auditor ([treatise.py](src/muwajjahat_machine/treatise.py))**:
  - `TreatiseAuditor`: Çok-cümleli Türkçe/Arapça/İngilizce felsefî/kelâmî metinleri çözer; 2-öncüllü kıyâs veya çok-adımlı zincir kurar, **Modal Taşkınlık (Overclaim)** ve **14 Mugâlata**'yı tarayıp *Şecere-i İstidlâl / Karşı-Örnek SVG*'si üretir.
- **Interpretable ML Kānūn Extractor ([ml_engine.py](src/muwajjahat_machine/ml_engine.py), [art_studio.py](src/muwajjahat_machine/art_studio.py))**:
  - `extract_ml_qanuns`: 14.400 darb üzerinde eğitilmiş karar ağaçlarından Şekl 1–4 arası makinenin kendi kânûnlarını çıkarıp ampirik olarak doğrular (`MLAnalyticsArtist.render_feature_svg` ile birlikte).
- **Mīzān & Şecere — Illuminated Logic Art Studio ([art_studio.py](src/muwajjahat_machine/art_studio.py))**:
  - `AvicennianCountermodelArtist`: Akîm kıyâslar için İbn Sînâcı / Kripke zaman-dünya ($w_0, w_1 \times t_0, t_1$) **Karşı-Örnek (*Mâdde-i Nakz*) SVG Atlası** ve müntic kıyâslar için **Modal Keskinlik İspâtı** (daha güçlü iddiayı çürüten model veya Zarûriyye-i Mutlaka altın mührü).
  - `ModalOppositionPolygonArtist`: Seçilen 15 müvecceheden her biri için 8 köşeli Osmanlı geometrik yıldızlı **Tenâkuz Karesi + Aks-i Müstevî Uydu Rozetleri SVG** diyagramı.
  - `ProofTreeArtist`: *Kıyâs-ı Mürekkeb* (*Mawṣūl al-Natāʾij*) zincir ispatlarını katmanlı, eğrisel oklarla **Şecere-i İstidlâl SVG** ağacı olarak çizer.
- **Figure 1 Reduction Engine & 3-School Comparator ([reduction.py](src/muwajjahat_machine/reduction.py)) & Academic HTML Dossier ([exporter.py](src/muwajjahat_machine/exporter.py))**:
  - `FigureReductionEngine`: Unifies **Doğrudan Aks-i Müstevî & Tertîb**, **Burhân-ı Hulf**, and **Burhân-ı İftirâz** to reduce Figures 2–4 to Figure 1 (including modal-preservation diagnostics).
  - `compare_syllogism_across_schools`: Compares every syllogism simultaneously across **Şemsiyye/Gelenbevî**, **Kudemâ (5 Râbiʿ)**, and **Fârâbî (*bi-l-imkān*)**.
  - `export_syllogism_html_dossier`: Generates a standalone printable dark/light-print academic HTML dossier (trilingual proof + embedded 3-circle Venn SVG + Avicennian Kripke Countermodel SVG + reduction paths + 3-school comparison + Kripke bridge).
- **Vahdet-i Semâniye, Tahlîl-i Kıyâs & Venn SVG ([vahdet_and_tahlil.py](src/muwajjahat_machine/vahdet_and_tahlil.py))**:
  - `VahdetiSemaniyeEngine`: 8 tenâkuz şartı denetimi ve 8 klasik medrese paradoks misâli.
  - `TahlilEngine`: Hedef netîceden (*Matlûb*) Şekl 1–4 arası en zayıf yeterli öncül çiftlerini (*Ecved-i Delîl*) tersine sentezleme.
  - `SyllogismDiagramEngine`: 3 daireli, 8 oktantlı etkileşimli Venn/Euler SVG görselleştiricisi.
- **Downloadable Standalone Machine ([packager.py](src/muwajjahat_machine/packager.py))**:
  - `Muwajjahat-Machine-v2.0-Portable.zip` (self-contained source + cached ML/14,400-summary data + `Baslat_Mantik_Makinesi.bat` / `start_machine.sh` / `build_exe.bat`)
  - `Muwajjahat_Offline_Machine_v2.0.html` (zero-install offline HTML app embedding **all 43,200 verdicts across 3 schools + interactive 15×15 heatmap + live 3-circle Venn SVG + Offline Tahlîl-i Kıyâs + Dark/Yazma theme**, 60 immediate inferences + live SVG Square of Opposition, 8 Vahdet presets, 7 Zabt trees, 50 cases, 14 fallacies, 37 glossary terms & Semerkandî Dawr checker)
  - `Muwajjahat_Kulliyati_v2.0.md` (full bilingual Markdown compendium with Section 8: Zabt, Vahdet, Lawāḥiq & ML Kānûn)
- **Semerkandî (*es-Sahâifü'l-İlâhiyye*) & Cürcânî/Mîzânü'l-Ezhân Engine ([sahaif_and_risaleler.py](src/muwajjahat_machine/sahaif_and_risaleler.py))**: `DawrTasalsulEngine`, `SahaifOntologyEngine`, `CurcaniMunazaraAndNisabEngine` + **50 Case Studies**.
- **Turkish-First (`🇹🇷 Türkçe` Default) & English (`🇬🇧 English`) Interface** + Arabic Script across **19 Web Tabs**.
- **Zabt Vecihleri (Hasr-ı Aklî) Motoru ([zabt.py](src/muwajjahat_machine/zabt.py))**: 7 kanonik ikili bölünme (*tardîd*) ağacı (*15 Müveccehât*, *6 Yakîniyyât*, *4 Eşkâl*, *5 Külliyât*, *8 Delâlet*, *5 Şartıyyât*, *5 Sınâ‘ât*), İnteraktif Sınıflandırma Sihirbazı, 15 Müveccehât çakışmasız 4-koordinat matrisi ve Şekl 1–4 için canlı 16-Darb eleme tablosu.
- **Mugâlata / Safsata Teşhis Motoru ([mugalata.py](src/muwajjahat_machine/mugalata.py))**: 14 klasik lâfzî/ma‘nevî safsata türü, otomatik metin & kıyâs taraması ve tek adımlı ıslâh önerileri.
- **Aranabilir Klasik Mantık Sözlüğü (37 Terim)**: Türkçe–Arapça–İngilizce aksansız/UTF-8 uyumlu arama (`sozluk`, `/api/glossary`).
- **Upgraded Turkish NLP Parser & Exam (`parser.py`, `exam.py`)**: Fluent Modern Turkish modal/copula/conclusion markers (`"zorunlu olarak"`, `"fiilen ama zorunlu değil"`, `"olduğu sürece"`, `"o halde"`), 4 Turkish parser presets, fluent Turkish *şartıyyât* exam wording, plus *Ma‘dûle* & *Mugâlata* exam categories.
- **50 Case Studies Across Categories** covering **all 15 core modalities** and **all 4 Figures** (Kelâm, İslâm Felsefesi, Modern Analitik & Yapay Zekâ, Tehzîb, Kitâbü'l-Cümel, es-Sahâif & Mantık Risâleleri).
- **5 Classical Manṭiq OOP Engines ([classical_mantiq.py](src/muwajjahat_machine/classical_mantiq.py))**: `MadulaEngine`, `ShartiAlgebraEngine`, `IftiradProver`, `TamthilIstiqraEngine`, `DalalaAndOppositionsEngine`.
- **Modern Modal & Temporal Bridge**, **Âdâbu'l-Bahs ve'l-Münâzara Simulator**, **6-Book Search**, **ML & DecisionTree Explainer**, **19-Tab FastAPI Web Playground**.

## Quickstart

```powershell
cd muwajjahat-machine

# 1. Tüm 50 Kelâm / Felsefe / Modern Analitik / Tehzîb vakasını listele:
.\.venv\Scripts\python.exe -m muwajjahat_machine critique --list --lang tr

# 2. Burhân-ı İftirâz (Ecthesis) ispatı:
.\.venv\Scripts\python.exe -m muwajjahat_machine iftirad 3 I mutlaqa_amma A daruriyya_mutlaqa --lang tr

# 3. Boş Küme Mevzûu & Mûcebe-i Ma‘dûle vs. Sâlibe (Hûnecî / Russell):
.\.venv\Scripts\python.exe -m muwajjahat_machine madula

# 4. Kitâbü'l-Cümel Şartiyyât Cebri & Tehzîb Deverân:
.\.venv\Scripts\python.exe -m muwajjahat_machine sharti-algebra muttasila
.\.venv\Scripts\python.exe -m muwajjahat_machine dawaran

# 5. 6 kaynak kitap arasında canlı arama:
.\.venv\Scripts\python.exe -m muwajjahat_machine search "التناقض" --book khunaji_jumal
.\.venv\Scripts\python.exe -m muwajjahat_machine search "المعدوم" --book taftazani_tahdhib

# 6. Mugâlata (Safsata) Teşhis Motoru ve Klasik Mantık Sözlüğü (v0.9):
.\.venv\Scripts\python.exe -m muwajjahat_machine mugalata --catalog
.\.venv\Scripts\python.exe -m muwajjahat_machine mugalata "Her insan zorunlu olarak canlıdır; her canlı fiilen ama zorunlu değil hareket eder; o halde her insan zorunlu olarak hareket eder"
.\.venv\Scripts\python.exe -m muwajjahat_machine sozluk tenakuz

# 7. Zabt Vecihleri (Hasr-ı Aklî) ağaçları, 15 Müveccehât matrisi & 16-darb elemesi (v1.0):
.\.venv\Scripts\python.exe -m muwajjahat_machine zabt --list
.\.venv\Scripts\python.exe -m muwajjahat_machine zabt yakiniyyat_6
.\.venv\Scripts\python.exe -m muwajjahat_machine zabt --matrix
.\.venv\Scripts\python.exe -m muwajjahat_machine zabt --figure 1

# 8. Semerkandî (Sahâif), Mantık Risâleleri canlı arama ve İndirilebilir Paket Üretici (v1.1):
.\.venv\Scripts\python.exe -m muwajjahat_machine sahaif --dawr --ontology --tarjih --taxonomy
.\.venv\Scripts\python.exe -m muwajjahat_machine search "takrîb" --book mantik_risaleleri
.\.venv\Scripts\python.exe -m muwajjahat_machine search "الدور" --book samarqandi_sahaif
.\.venv\Scripts\python.exe -m muwajjahat_machine package

# 9. Tahlîl-i Kıyâs, Vahdet-i Semâniye ve İndirilebilir v1.2 Paket Üretici:
.\.venv\Scripts\python.exe -m muwajjahat_machine tahlil A daruriyya_mutlaqa --subject "Âlem" --middle "Mümkin" --predicate "Hâdis"
.\.venv\Scripts\python.exe -m muwajjahat_machine vahdet --list
.\.venv\Scripts\python.exe -m muwajjahat_machine vahdet --preset sarap_kup
.\.venv\Scripts\python.exe -m muwajjahat_machine package

# 10. Şekl-i Evvel'e İrcâ, 3 Mezheb Karşılaştırması & İndirilebilir v1.3 Paketleri:
.\.venv\Scripts\python.exe -m muwajjahat_machine reduce 4 E daruriyya_mutlaqa A urfiyya_amma --dossier out/dossier.html
.\.venv\Scripts\python.exe -m muwajjahat_machine package

# 11. Mîzân & Şecere — Illuminated SVG Art Studio & v1.4 Paketleri:
.\.venv\Scripts\python.exe -m muwajjahat_machine art --mode countermodel --figure 1 --minor-mod mumkina_amma --major-mod daruriyya_mutlaqa --out out/countermodel.svg
.\.venv\Scripts\python.exe -m muwajjahat_machine art --mode square --modality mashruta_khassa --out out/square.svg
.\.venv\Scripts\python.exe -m muwajjahat_machine art --mode tree --preset avicenna_substance --out out/tree.svg
.\.venv\Scripts\python.exe -m muwajjahat_machine package

# 12. Kemâl-i Şartiyyât, Risâle Çözücü, ML Kānûn Çıkarıcı & v1.5 Paketleri:
.\.venv\Scripts\python.exe -m muwajjahat_machine sharti --mode munfasilatayn
.\.venv\Scripts\python.exe -m muwajjahat_machine treatise --preset hume_ghazali_overclaim --out out/treatise.svg
.\.venv\Scripts\python.exe -m muwajjahat_machine qanun --out out/ml_features.svg
.\.venv\Scripts\python.exe -m muwajjahat_machine package

# 13. Lawāḥiq al-Qiyās (Kıyâs-ı Muzmar, Temsîl-i Usûlî & Hasriyye) ve v1.6 Paketleri:
.\.venv\Scripts\python.exe -m muwajjahat_machine mudmar --preset zeyd_hadis --out out/enthymeme.svg
.\.venv\Scripts\python.exe -m muwajjahat_machine tamthil --preset hamr_nebiz
.\.venv\Scripts\python.exe -m muwajjahat_machine hasr --subject İnsan --predicate Nâtık --kind biconditional
.\.venv\Scripts\python.exe -m muwajjahat_machine package

# 14. 19 sekmeli Web Arayüzünü başlat (Varsayılan Türkçe + İndirme Merkezi: http://127.0.0.1:8000/):
.\.venv\Scripts\python.exe -m muwajjahat_machine serve
```

Run tests:

```powershell
.\.venv\Scripts\pytest.exe -v
```
