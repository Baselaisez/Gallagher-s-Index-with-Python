# Muwajjahāt / Müveccehât Machine (v1.7)

Complete Post-Classical Islamic Modal Logic & Kalām Workbench built cover-to-cover from **6 Classical Masterworks**, bridged with **Modern Symbolic Modal & Temporal Logic ($\Box / \Diamond / \mathbf{G} / \mathbf{F}$)** — and packaged as a **Downloadable 43,200-Verdict (3-School × 14,400-Mood) Portable & Offline Machine**:

1. ***Burhān-ı Gelenbevî*** (برهان الكلنبوي — 664 pages, live PDF search & rules)
2. ***Taḥrīr al-Qawāʿid al-Manṭiqiyya*** (تحرير القواعد المنطقية شرح الرسالة الشمسية — Rāzī & Kātibī)
3. ***Kitāb al-Jumal fī al-Manṭiq*** (كتاب الجمل في المنطق — Afḍal al-Dīn al-Khūnajī, Shamela #719)
4. ***Matn Tahdhīb al-Manṭiq wa-l-Kalām*** (متن تهذيب المنطق والكلام — Saʿd al-Dīn al-Taftāzānī, 128 pages)
5. ***Mantık Risâleleri*** (*Suğrâ, Kübrâ, Dürre, Velediyye, Gurre, Mîzânü'l-Ezhân* — Seyyid Şerîf Cürcânî & Mehmed Hâlis Efendi, 348 pages)
6. ***al-Ṣaḥāʾif al-Ilāhiyya*** (الصحائف الإلهية — Shams al-Dīn al-Samarqandī, 520 pages)

### Key Capabilities (v1.7)
- **Kemâl-i Kalite & Canlı Stüdyo (v1.7)**:
  - **Evrensel Arama (`Ctrl+K` / `GET /api/search/global`)**: 50 vaka, 15 cihet, 14 mugâlata, 37 sözlük terimi ve 7 Zabt ağacında Türkçe/Arapça/İngilizce tek kutudan canlı arama ve tek tıkla ilgili sekmeye/öğeye sıçrama.
  - **Yazma / Gece Teması (`📜 Yazma` / `🌙 Gece`)**: `localStorage` ile kalıcı Osmanlı yazma-kağıdı açık okuma teması (çevrimdışı HTML sürümde de `#theme-btn` ile aktif).
  - **Sekmeler Arası Derin Bağlantılar (`Aç →`)**: 15×15 Muhtelitât ısı haritası, Tahlîl-i Kıyâs, Kıyâs-ı Muzmar ve Kelâm Tenkid laboratuvarından tek tıkla Kıyâs Kurucu & Akademik Rapor (`.html`) sekmesine aktarım.
  - **Sistem Özeti (`GET /api/system/overview`) & Külliyât Bölüm 8**: 7 Zabt ağacı, 8 Vahdet örneği, Lawāḥiq/Kemâl-i Şartiyyât ve ML Kānûn özeti Markdown Külliyât'a eklendi.
  - **Çevrimdışı HTML Paritesi**: `Muwajjahat_Offline_Machine_v1.7.html` içinde canlı 3-daire **Venn SVG (`#oq-venn`)**, **Çevrimdışı Tahlîl-i Kıyâs (`#ot-btn`)** ve **Yazma/Gece tema anahtarı (`#theme-btn`)**.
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
  - `extract_ml_qanuns`: 14.400 darb üzerinde eğitilmiş karar ağaçlarından Şekl 1–4 arası **%100 saf mantık kānûnlarını** çıkarıp ampirik olarak doğrular (`MLAnalyticsArtist.render_feature_svg` ile birlikte).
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
  - `Muwajjahat-Machine-v1.7-Portable.zip` (self-contained source + cached ML/14,400-summary data + `Baslat_Mantik_Makinesi.bat` / `start_machine.sh` / `build_exe.bat`)
  - `Muwajjahat_Offline_Machine_v1.7.html` (zero-install offline HTML app embedding **all 43,200 verdicts across 3 schools + interactive 15×15 heatmap + live 3-circle Venn SVG + Offline Tahlîl-i Kıyâs + Dark/Yazma theme**, 60 immediate inferences + live SVG Square of Opposition, 8 Vahdet presets, 7 Zabt trees, 50 cases, 14 fallacies, 37 glossary terms & Semerkandî Dawr checker)
  - `Muwajjahat_Kulliyati_v1.7.md` (full bilingual Markdown compendium with Section 8: Zabt, Vahdet, Lawāḥiq & ML Kānûn)
- **Semerkandî (*es-Sahâifü'l-İlâhiyye*) & Cürcânî/Mîzânü'l-Ezhân Engine ([sahaif_and_risaleler.py](src/muwajjahat_machine/sahaif_and_risaleler.py))**: `DawrTasalsulEngine`, `SahaifOntologyEngine`, `CurcaniMunazaraAndNisabEngine` + **50 Case Studies**.
- **Turkish-First (`🇹🇷 Türkçe` Default) & English (`🇬🇧 English`) Interface** + Arabic Script across **15 Web Tabs**.
- **Zabt Vecihleri (Hasr-ı Aklî) Motoru ([zabt.py](src/muwajjahat_machine/zabt.py))**: 7 kanonik ikili bölünme (*tardîd*) ağacı (*15 Müveccehât*, *6 Yakîniyyât*, *4 Eşkâl*, *5 Külliyât*, *8 Delâlet*, *5 Şartıyyât*, *5 Sınâ‘ât*), İnteraktif Sınıflandırma Sihirbazı, 15 Müveccehât çakışmasız 4-koordinat matrisi ve Şekl 1–4 için canlı 16-Darb eleme tablosu.
- **Mugâlata / Safsata Teşhis Motoru ([mugalata.py](src/muwajjahat_machine/mugalata.py))**: 14 klasik lâfzî/ma‘nevî safsata türü, otomatik metin & kıyâs taraması ve tek adımlı ıslâh önerileri.
- **Aranabilir Klasik Mantık Sözlüğü (37 Terim)**: Türkçe–Arapça–İngilizce aksansız/UTF-8 uyumlu arama (`sozluk`, `/api/glossary`).
- **Upgraded Turkish NLP Parser & Exam (`parser.py`, `exam.py`)**: Fluent Modern Turkish modal/copula/conclusion markers (`"zorunlu olarak"`, `"fiilen ama zorunlu değil"`, `"olduğu sürece"`, `"o halde"`), 4 Turkish parser presets, fluent Turkish *şartıyyât* exam wording, plus *Ma‘dûle* & *Mugâlata* exam categories.
- **50 Case Studies Across Categories** covering **all 15 core modalities** and **all 4 Figures** (Kelâm, İslâm Felsefesi, Modern Analitik & Yapay Zekâ, Tehzîb, Kitâbü'l-Cümel, es-Sahâif & Mantık Risâleleri).
- **5 Classical Manṭiq OOP Engines ([classical_mantiq.py](src/muwajjahat_machine/classical_mantiq.py))**: `MadulaEngine`, `ShartiAlgebraEngine`, `IftiradProver`, `TamthilIstiqraEngine`, `DalalaAndOppositionsEngine`.
- **Modern Modal & Temporal Bridge**, **Âdâbu'l-Bahs ve'l-Münâzara Simulator**, **4-Book Full-Text Search**, **ML & DecisionTree Explainer**, **13-Tab FastAPI Web Playground**.

## Quickstart

```powershell
cd muwajjahat-machine

# 1. Tüm 40 Kelâm / Felsefe / Modern Analitik / Tehzîb vakasını listele:
.\.venv\Scripts\python.exe -m muwajjahat_machine critique --list --lang tr

# 2. Burhân-ı İftirâz (Ecthesis) ispatı:
.\.venv\Scripts\python.exe -m muwajjahat_machine iftirad 3 I mutlaqa_amma A daruriyya_mutlaqa --lang tr

# 3. Boş Küme Mevzûu & Mûcebe-i Ma‘dûle vs. Sâlibe (Hûnecî / Russell):
.\.venv\Scripts\python.exe -m muwajjahat_machine madula

# 4. Kitâbü'l-Cümel Şartiyyât Cebri & Tehzîb Deverân:
.\.venv\Scripts\python.exe -m muwajjahat_machine sharti-algebra muttasila
.\.venv\Scripts\python.exe -m muwajjahat_machine dawaran

# 5. 4 kaynak kitap arasında canlı arama:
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

# 14. 15 sekmeli Web Arayüzünü başlat (Varsayılan Türkçe + İndirme Merkezi: http://127.0.0.1:8000/):
.\.venv\Scripts\python.exe -m muwajjahat_machine serve
```

Run tests:

```powershell
.\.venv\Scripts\pytest.exe -v
```
