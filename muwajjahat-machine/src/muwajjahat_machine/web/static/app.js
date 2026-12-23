let META = null;
let CHAIN_PRESETS = [];
let LATTICE_DATA = null;
let CRITIQUE_CASES = [];
let CRITIQUE_CATEGORIES = {};
let CRITIQUE_CATEGORY_COUNTS = {};
let CRITIQUE_CAT_FILTER = 'all';
let CRITIQUE_SEARCH = '';
let CURRENT_CASE_ID = 'nasafi_ruyatullah';
let UI_LANG = 'tr';

const I18N = {
  en: {
    app_title: 'Muwajjahāt / Müveccehât Machine v2.0',
    app_sub: '6 Masterworks · General Questions · Ctrl+K Search · Yazma/Gece Theme · Lawāḥiq · Treatise · Hypotheticals · ML Kānūn · 43,200 Offline',
    mz_title: 'Kıyâs-ı Muzmar (Enthymeme / Missing Premise Solver)',
    tr_title: 'Multi-Premise Treatise & Kalām Discourse Auditor',
    btn_tr_audit: 'Audit Full Treatise (+ SVG)',
    btn_jump_dl: '⬇ Download Machine',
    btn_venn: 'Venn Diagram',
    btn_countermodel: 'Countermodel World (Kripke SVG)',
    btn_reduce: 'Figure 1 Reduction & 3 Schools',
    btn_dossier: 'Academic Report (.html)',
    vh_title: 'Vahdet-i Semâniye (8 Unities of Contradiction)',
    th_title: 'Tahlîl-i Kıyâs (Reverse Proof Synthesizer)',
    tab_umur: 'General Questions',
    tab_ask: 'Search Three Books',
    tab_study: 'Study Path',
    tab_audit: 'Independent Check',
    um_title: 'The General Questions of Kalām',
    um_desc: 'Positions, arguments as syllogisms, objections, the modern counterpart, and where the comparison breaks down. Each argument is tested by the machine and by the independent checker.',
    um_school: 'School used to test the arguments',
    ask_title: 'Search the Three Books by Meaning',
    ask_desc: 'Ask in Turkish, Arabic or English. Passages from Tahdhīb, Taḥrīr and Gelenbevî appear side by side. Each one says whether it is a quotation, a section title or a summary.',
    ask_btn: 'Search',
    sh_title: 'Search Shamela Live', sh_btn: 'Send to Shamela',
    sh_desc: 'Pressing the button sends Arabic phrases taken from the question above over the internet to mcp.shamela.ws. What comes back is for discovery; open the page and check the wording and context before you quote it.',
    wt_title: 'The Rules and Their Witnesses',
    wt_desc: 'Who held what on the disputed rules, in the words of Ibn ʿArafa’s Mukhtaṣar (d. 803/1401). Beside each position: which of the machine’s columns gives the same result, and on which reading the checker finds it valid. Ibn ʿArafa is a later reporter; the text of the Taḥrīr and the Shamsiyya has not been compared yet.',
    st_title: 'Study Path',
    st_desc: 'A lesson opens when the ones before it are mastered. When you make a mistake, a question where that mistake is possible comes back. Your progress stays in this browser.',
    st_reset: 'Delete my progress',
    au_title: 'Independent Check',
    au_desc: 'A second engine that shares no rules with the machine. It knows only the truth conditions of each mode and looks for a situation where the premises are true and the conclusion false.',
    au_list_title: 'Moods where the two disagree',
    tab_qiyas: 'Qiyās Builder',
    tab_heatmap: '15×15 Heatmap',
    tab_immediate: 'Immediate Inferences',
    tab_shartiyyat: 'Sharṭiyyāt & Istithnāʾī',
    tab_chain: 'Chain Prover',
    tab_schools: 'Schools & PCA Space',
    tab_ml: 'ML & MLP Benchmark',
    tab_parser: 'NL Parser & Burhān',
    tab_lattice: 'Modality Lattice DAG',
    tab_tasavvurat: 'Tasavvurât & Exam',
    tab_critique: 'Kalām & Modern Philosophy',
    tab_munazara: 'Münâzara & Source Search',
    tab_classical: 'Tahdhīb, Mugalata & Glossary',
    tab_zabt: 'Zabt Vecihleri',
    zb_tree_title: 'Zabt Tree & Rational Exhaustion View',
    zb_wiz_title: 'Interactive Tardīd Classification Wizard',
    zb_mat_title: '15-Modality Zabt Coordinate Matrix',
    zb_fig_title: 'Live 16-Mood Elimination Table',
    tab_sahaif: 'Ṣaḥāʾif, Risaleler & Download',
    sh_causal_title: 'al-Samarqandī Dawr, Tasalsul & Tarjīḥ Engine',
    sh_ont_title: 'al-Samarqandī Mawjūd/Maʿdūm/Ḥāl & Umūr ʿĀmma',
    rs_title: 'Jurjānī & Mīzān al-Adhhān: Takrīb & Opposition Square',
    dl_title: 'Downloadable Standalone Machine Center',
    dl_desc: 'Download the portable ZIP (with Windows/macOS/Linux one-click launchers), zero-install Offline HTML app, or full Compendium.',
    btn_eval: 'Evaluate Qiyās',
    btn_ml_explain: 'ML Decision Path',
    btn_bridge: 'Modern Modal (□/◇)',
    btn_iftirad: 'Iftirāḍ (Ecthesis)',
    btn_khulf: 'Formal Khulf Proof',
    btn_tex: 'Export LaTeX',
    btn_md: 'Export Markdown',
    hdr_nl: 'Trilingual NL Argument Parser',
    btn_parse_eval: 'Parse & Evaluate',
    btn_scan_mugalata: 'Scan Fallacies (Mugâlata)',
    btn_new_q: 'New Question',
    cls_mug_title: 'Mugâlata / Fallacy Diagnostic Engine',
    cls_mug_desc: 'Detects formal, modal, equivocation, empty-subject, and circular fallacies in Turkish, Arabic & English arguments.',
    btn_mug_scan: 'Scan Fallacies',
    btn_mug_cat: 'Show 14-Fallacy Catalog',
    cls_gl_title: 'Searchable Logic Glossary',
    crit_title: 'Deep Muwajjahāt, Kalām & Modern Philosophy Lab',
    crit_desc: '50 trilingual cases (Kalām, Islamic Philosophy, Modern Analytic & AI) analyzed across 7 modal, epistemic & Kripke/Temporal layers.',
    crit_out_title: '7-Layer Critique & Modern Modal Report',
    btn_run_critique: 'Run 7-Layer Muwajjahāt Critique',
    lbl_figure: 'Figure',
    lbl_causal: 'Causal Role (Limmī/Innī)',
    lbl_minor: 'Minor Premise (Suğrâ)',
    lbl_major: 'Major Premise (Kübrâ)',
    mun_title: 'Âdâbu’l-Bahs ve’l-Münâzara Simulator',
    mun_case_lbl: 'Select Classical or Modern Dispute (50 Cases)',
    mun_sim_btn: 'Run Full Disputation',
    mun_clear_btn: 'Reset Transcript',
    mun_step_lbl: 'Interactive Moves (Mu‘allil / Sâ’il / Hakem)',
    src_title: '664-Page Burhân-ı Gelenbevî Live Search',
    src_btn: 'Search Source PDF',
    comp_title: 'Complete Bilingual Compendium',
    comp_btn: 'Generate Full Markdown Compendium',
    mun_out_title: 'Disputation Transcript & Source Excerpts',
  },
  tr: {
    app_title: 'Müveccehât ve Kıyâs Makinesi v2.0',
    app_sub: '6 Kaynak · Umûr-ı Âmme · Ctrl+K Arama · Yazma/Gece · Muzmar / Temsîl / Hasriyye · Risâle · Şartiyyât · Kānûn-ı ML · 43.200 Çevrimdışı',
    mz_title: 'Kıyâs-ı Muzmar (Gizli Öncül Bulucu / Enthymeme Solver)',
    tr_title: 'Çok-Öncüllü Risâle & Kelâm Argümanı Denetleyicisi',
    btn_tr_audit: 'Risâleyi Baştan Sona Denetle (+ SVG)',
    btn_jump_dl: '⬇ Makineyi İndir',
    btn_venn: 'Venn Diyagramı',
    btn_countermodel: 'Karşı-Örnek Dünyası (Kripke SVG)',
    btn_reduce: 'Şekl 1’e İrcâ & 3 Mezheb',
    btn_dossier: 'Akademik Rapor (.html)',
    vh_title: 'Vahdet-i Semâniye (8 Tenâkuz Şartı & Paradoks Çözücü)',
    th_title: 'Tahlîl-i Kıyâs (Hedef Netîceden Tersine Öncül Sentezi)',
    tab_umur: 'Umûr-ı Âmme',
    tab_ask: 'Üç Kitapta Ara',
    tab_study: 'Ders Yolu',
    tab_audit: 'Müstakil Denetim',
    um_title: 'Umûr-ı Âmme',
    um_desc: 'Mezhebler, kıyâs sûretinde deliller, itirazlar, modern karşılığı ve mukayesenin nerede bozulduğu. Her delil hem makine hem de müstakil denetleyici tarafından sınanır.',
    um_school: 'Delillerin denetleneceği mezheb',
    ask_title: 'Üç Kitapta Mânâya Göre Ara',
    ask_desc: 'Türkçe, Arapça veya İngilizce sorun. Tehzîb, Tahrîr ve Gelenbevî’den yerler yan yana gelir. Her birinin alıntı mı, bölüm başlığı mı, özet mi olduğu yazar.',
    ask_btn: 'Ara',
    sh_title: 'Şâmile’de Canlı Ara', sh_btn: 'Şâmile’ye gönder',
    sh_desc: 'Düğmeye basınca yukarıdaki sorudan çıkarılan Arapça ibâreler internet üzerinden mcp.shamela.ws adresine gönderilir. Bulunan parçalar keşif içindir; alıntılamadan önce sayfayı açıp metni ve bağlamı kontrol edin.',
    wt_title: 'Kâideler ve Şâhidleri',
    wt_desc: 'İhtilâflı kâidelerde kimin ne dediği, İbn Arafe’nin (ö. 803/1401) el-Muhtasar’ındaki ibâreyle. Yanında makinenin hangi sütununun aynı netîceyi verdiği ve denetleyicinin o sözü hangi okuyuşta geçerli bulduğu yazar. İbn Arafe sonraki bir nâkildir; Tahrîr ve Şemsiyye metinleriyle karşılaştırma henüz yapılmadı.',
    st_title: 'Ders Yolu',
    st_desc: 'Bir ders, öncekiler öğrenilince açılır. Hatâ yaptığınızda, aynı hatânın mümkün olduğu bir soru geri gelir. İlerlemeniz bu tarayıcıda kalır.',
    st_reset: 'İlerlememi sil',
    au_title: 'Müstakil Denetim',
    au_desc: 'Makineyle hiçbir kâideyi paylaşmayan ikinci bir motor. Yalnız cihetlerin doğruluk şartlarını bilir; öncüllerin doğru, netîcenin yanlış olduğu bir durum arar.',
    au_list_title: 'İkisinin ihtilâf ettiği darblar',
    tab_qiyas: 'Kıyâs Kurucu',
    tab_heatmap: '15×15 Muhtelitât',
    tab_immediate: 'Tenâkuz ve Aks',
    tab_shartiyyat: 'Şartıyyât ve İstisnâî',
    tab_chain: 'Kıyâs-ı Mürekkeb',
    tab_schools: 'Mezhebler & PCA',
    tab_ml: 'ML & MLP Analizi',
    tab_parser: 'Metin Çözücü & Burhân',
    tab_lattice: 'Cihet İstilsâm Ağı',
    tab_tasavvurat: 'Tasavvurât & İmtihân',
    tab_critique: 'Kelâm & Modern Felsefe',
    tab_munazara: 'Münâzara & Kaynak Arama',
    tab_classical: 'Tehzîb, Mugâlata & Sözlük',
    tab_zabt: 'Zabt Vecihleri',
    zb_tree_title: 'Zabt Ağacı & Hasr-ı Aklî Görünümü',
    zb_wiz_title: 'İnteraktif Tardîd / Sınıflandırma Sihirbazı',
    zb_mat_title: '15 Müveccehât Zabt Koordinat Matrisi',
    zb_fig_title: 'Canlı 16-Darb Eleme Tablosu (Eşkâl-i Erba‘a Zabtı)',
    tab_sahaif: 'Sahâif, Risâleler & İndir',
    sh_causal_title: 'Semerkandî Devr, Teselsül & Tercîh Motoru',
    sh_ont_title: 'Semerkandî Varlık / Ma‘dûm / Hâl & Umûr-ı Âmme',
    rs_title: 'Cürcânî & Mîzânü’l-Ezhân: Takrîb & Kaziyye Karesi',
    dl_title: 'İndirilebilir Mantık Makinesi Merkezi',
    dl_desc: 'Müveccehât & Mantık Makinesi’ni tek tıkla taşınabilir Python paketi veya kurulumsuz çevrimdışı HTML uygulaması olarak indirin.',
    btn_eval: 'Kıyâsı İncele',
    btn_ml_explain: 'ML Karar Ağacı Yolu',
    btn_bridge: 'Modern Modal (□/◇)',
    btn_iftirad: 'İftirâz (Ecthesis)',
    btn_khulf: 'Burhân-ı Hulf İspatı',
    btn_tex: 'LaTeX Çıktısı',
    btn_md: 'Markdown Çıktısı',
    hdr_nl: 'Türkçe / Arapça / İngilizce Metin Çözücü',
    btn_parse_eval: 'Çözümle ve Değerlendir',
    btn_scan_mugalata: 'Mugâlata (Safsata) Tara',
    btn_new_q: 'Yeni Soru',
    cls_mug_title: 'Mugâlata / Safsata Teşhis Motoru',
    cls_mug_desc: 'Türkçe, Arapça veya İngilizce kıyâslardaki sû-i te’lîf, ihtilâl-i cihet, iştirâk-ı lafzî, boş mevzû ve müsâdere hatalarını tesbit eder.',
    btn_mug_scan: 'Mugâlata Tara',
    btn_mug_cat: '14 Mugâlata Kataloğunu Göster',
    cls_gl_title: 'Aranabilir Mantık Sözlüğü',
    crit_title: 'Kelâm, İslâm Felsefesi & Modern Felsefe Laboratuvarı',
    crit_desc: '50 Türkçe/İngilizce/Arapça vaka (Kelâm, Felsefe, Modern Analitik & Yapay Zekâ) 7 katmanlı Müveccehât ve Kripke/Prior köprüsüyle tahlîl edilir.',
    crit_out_title: '7 Katmanlı Tenkid ve Modern Modal Raporu',
    btn_run_critique: '7 Katmanlı Müveccehât Tenkidini Çalıştır',
    lbl_figure: 'Şekl',
    lbl_causal: 'İllet Hâli (Limmî/İnnî)',
    lbl_minor: 'Suğrâ (Küçük Öncül)',
    lbl_major: 'Kübrâ (Büyük Öncül)',
    mun_title: 'Âdâbu’l-Bahs ve’l-Münâzara Simülatörü',
    mun_case_lbl: 'Münâzara Davası Seçin (50 Klasik & Modern Vaka)',
    mun_sim_btn: 'Tam Münâzarayı Başlat',
    mun_clear_btn: 'Tutanağı Sıfırla',
    mun_step_lbl: 'Adım Adım Hamleler (Mu‘allil / Sâ’il / Hakem)',
    src_title: '664 Sayfalık Burhân-ı Gelenbevî Canlı Arama',
    src_btn: 'Kaynak PDF İçinde Ara',
    comp_title: 'Kapsamlı Türkçe / İngilizce Külliyât',
    comp_btn: 'Tam Markdown Külliyâtı Üret',
    mun_out_title: 'Münâzara Tutanağı ve Kaynak İktibasları',
  },
};

function applyLanguage(lang) {
  UI_LANG = lang === 'tr' ? 'tr' : 'en';
  localStorage.setItem('muwajjahat_lang', UI_LANG);
  document.getElementById('lang-tr').classList.toggle('active', UI_LANG === 'tr');
  document.getElementById('lang-en').classList.toggle('active', UI_LANG === 'en');
  const dict = I18N[UI_LANG];
  document.querySelectorAll('[data-i18n]').forEach(el => {
    const k = el.getAttribute('data-i18n');
    if (dict[k]) el.textContent = dict[k];
  });
  if (CRITIQUE_CASES.length) {
    renderCaseButtons();
    populateMunazaraCases();
  }
  renderDiscussionTabs();
}

async function init() {
  const res = await fetch('/api/meta');
  META = await res.json();
  const urlLang = new URLSearchParams(window.location.search).get('lang');
  const savedLang = urlLang || localStorage.getItem('muwajjahat_lang') || 'tr';
  setupTabs();
  populateSelectors();
  updateOrderBadges();
  updateModDefinition();
  initShartiyyatControls();
  loadChainPresets();
  initParserAndEpistemology();
  initTasavvuratAndExam();
  initCritiqueLab();
  initMunazaraAndSearch();
  initClassicalLab();
  initZabtLab();
  initSahaifLab();
  initVahdetAndTahlil();
  initShartiyyatExtraControls();
  initTreatiseStudio();
  initLawahiqLab();
  initDiscussionTabs();
  initThemeToggle();
  initCommandPalette();
  document.getElementById('jump-dl-btn')?.addEventListener('click', () => {
    document.querySelector('.tab-btn[data-tab="sahaif"]')?.click();
  });
  document.getElementById('lang-tr').addEventListener('click', () => { applyLanguage('tr'); runCritique(); });
  document.getElementById('lang-en').addEventListener('click', () => { applyLanguage('en'); runCritique(); });
  applyLanguage(savedLang);
}

function setupTabs() {
  document.querySelectorAll('.tab-btn[data-tab]').forEach(btn => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('.tab-btn[data-tab]').forEach(b => b.classList.remove('active'));
      document.querySelectorAll('.tab-panel').forEach(p => p.classList.remove('active'));
      btn.classList.add('active');
      const tab = btn.dataset.tab;
      document.getElementById(`tab-${tab}`).classList.add('active');
      if (tab === 'heatmap' && !document.getElementById('hm-grid').children.length) loadHeatmap();
      if (tab === 'schools') loadSchoolsAndEmbeddings();
      if (tab === 'ml' && document.getElementById('ml-overview').textContent.includes('Loading')) loadML();
      if (tab === 'lattice' && !LATTICE_DATA) loadLattice();
      if (tab === 'critique' && !CRITIQUE_CASES.length) loadCritiqueCases();
      if (tab === 'classical') { loadClassicalTaxonomies(); loadGlossary(); }
      if (tab === 'zabt') loadZabtInitial();
      if (tab === 'sahaif') loadSahaifInitial();
      if (tab === 'umur') loadUmur();
      if (tab === 'study') loadStudy();
      if (tab === 'audit') loadAudit();
    });
  });
}

function populateSelectors() {
  const schoolOpts = META.schools.map(s => `<option value="${s.id}">${s.label}</option>`).join('');
  document.getElementById('q-school').innerHTML = schoolOpts;
  document.getElementById('hm-school').innerHTML = schoolOpts;

  const figOpts = Object.entries(META.figures)
    .map(([k, v]) => `<option value="${k}">Figure ${k} — ${v.tr}</option>`)
    .join('');
  document.getElementById('q-figure').innerHTML = figOpts;
  document.getElementById('hm-figure').innerHTML = figOpts;

  const formOpts = Object.entries(META.forms)
    .map(([k, v]) => `<option value="${k}">${k} — ${v.tr} (${v.ar})</option>`)
    .join('');
  ['q-minor-form', 'q-major-form', 'hm-minor-form', 'hm-major-form', 'im-form'].forEach(id => {
    document.getElementById(id).innerHTML = formOpts;
  });
  document.getElementById('q-major-form').value = 'A';
  document.getElementById('hm-major-form').value = 'A';

  const coreModOpts = META.core_modalities
    .map(m => `<option value="${m.id}">${m.label.code}: ${m.label.tr} · ${m.label.ar} (${m.label.en})</option>`)
    .join('');
  document.getElementById('q-minor-mod').innerHTML = coreModOpts;
  document.getElementById('q-major-mod').innerHTML = coreModOpts;
  document.getElementById('ch-tm').innerHTML = coreModOpts;
  document.getElementById('cr-mm').innerHTML = coreModOpts;
  document.getElementById('cr-mjm').innerHTML = coreModOpts;
  document.getElementById('q-minor-mod').value = 'mutlaqa_amma';
  document.getElementById('q-major-mod').value = 'daruriyya_mutlaqa';
  const thMod = document.getElementById('th-mod');
  if (thMod) thMod.innerHTML = coreModOpts;

  const allModOpts = Object.values(META.all_modalities)
    .map(m => `<option value="${m.id}">${m.label.code}: ${m.label.tr} · ${m.label.ar}</option>`)
    .join('');
  document.getElementById('im-mod').innerHTML = allModOpts;
  document.getElementById('im-mod').value = 'mashruta_khassa';

  const matOpts = META.epistemic_matters
    .map(m => `<option value="${m.id}">[${m.rank}] ${m.tr} · ${m.ar} (${m.en})</option>`)
    .join('');
  document.getElementById('ep-minor-matter').innerHTML = matOpts;
  document.getElementById('ep-major-matter').innerHTML = matOpts;
  document.getElementById('cr-mmat').innerHTML = matOpts;
  document.getElementById('cr-mjmat').innerHTML = matOpts;
  document.getElementById('ep-minor-matter').value = 'nazariyyat';
  document.getElementById('ep-major-matter').value = 'evveliyat';

  document.getElementById('q-figure').addEventListener('change', updateOrderBadges);
  document.getElementById('im-mod').addEventListener('change', updateModDefinition);
  document.getElementById('q-eval-btn').addEventListener('click', evaluateQiyas);
  document.getElementById('q-reduce-btn')?.addEventListener('click', runReduceAndSchools);
  document.getElementById('q-dossier-btn')?.addEventListener('click', downloadAcademicDossier);
  document.getElementById('q-venn-btn')?.addEventListener('click', runVennFromBuilder);
  document.getElementById('q-countermodel-btn')?.addEventListener('click', runCountermodelArt);
  document.getElementById('q-ml-explain-btn').addEventListener('click', explainBuilderMLPath);
  document.getElementById('q-bridge-btn').addEventListener('click', explainBuilderModernBridge);
  document.getElementById('q-iftirad-btn').addEventListener('click', runIftiradFromBuilder);
  document.getElementById('q-khulf-btn').addEventListener('click', runKhulfFromBuilder);
  document.getElementById('q-tex-btn').addEventListener('click', () => exportFromBuilder('latex'));
  document.getElementById('q-md-btn').addEventListener('click', () => exportFromBuilder('markdown'));
  document.getElementById('hm-load-btn').addEventListener('click', loadHeatmap);
  document.getElementById('im-run-btn').addEventListener('click', runImmediate);
  document.getElementById('ml-load-btn').addEventListener('click', loadML);
}

function getCurrentBuilderPayload() {
  return {
    school: document.getElementById('q-school').value,
    figure: parseInt(document.getElementById('q-figure').value, 10),
    minor_form: document.getElementById('q-minor-form').value,
    minor_modality: document.getElementById('q-minor-mod').value,
    major_form: document.getElementById('q-major-form').value,
    major_modality: document.getElementById('q-major-mod').value,
    subject: document.getElementById('q-subj').value || 'S',
    middle: document.getElementById('q-mid').value || 'M',
    predicate: document.getElementById('q-pred').value || 'P',
    include_repairs: document.getElementById('q-repairs').checked,
    include_counterexample: document.getElementById('q-counterexample').checked,
  };
}

function updateOrderBadges() {
  const f = parseInt(document.getElementById('q-figure').value, 10);
  const map = { 1: ['S → M', 'M → P'], 2: ['S → M', 'P → M'], 3: ['M → S', 'M → P'], 4: ['M → S', 'P → M'] };
  document.getElementById('q-minor-order').textContent = map[f][0];
  document.getElementById('q-major-order').textContent = map[f][1];
}

function updateModDefinition() {
  const mid = document.getElementById('im-mod').value;
  const m = META.all_modalities[mid];
  if (!m) return;
  document.getElementById('im-mod-def').innerHTML = `
    <div><strong>Kind:</strong> ${m.kind} | <strong>Fiʿliyya:</strong> ${m.is_fiiliyya} | <strong>Waṣfī:</strong> ${m.is_wasfi} | <strong>Lā-dawām:</strong> ${m.has_la_dawam}</div>
    <div class="ar-line">${m.definition_ar}</div>
    <div class="tr-line">${m.definition_tr}</div>
    <div class="en-line">${m.definition_en}</div>
  `;
}

async function evaluateQiyas() {
  document.getElementById('q-extra-output').innerHTML = '';
  const res = await fetch('/api/evaluate', {
    method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(getCurrentBuilderPayload()),
  });
  const data = await res.json();
  const box = document.getElementById('q-result-body');
  const isTr = UI_LANG === 'tr';

  const banner = data.is_productive
    ? `<div class="verdict-banner verdict-ok"><span>${isTr ? 'MÜNTİC · مُنتِج · PRODUCTIVE' : 'PRODUCTIVE · مُنتِج · Müntic'} (${data.school})</span><span>${data.mood_name}</span></div>`
    : `<div class="verdict-banner verdict-bad"><span>${isTr ? 'AKÎM · عقيم · STERILE' : 'STERILE · عقيم · Akîm'} (${data.fallacy_code})</span><span>${data.mood_name}</span></div>`;

  let html = banner;
  html += `
    <div class="trilingual-box">
      <div><strong>${isTr ? 'Suğrâ (Küçük Öncül)' : 'Minor (Suğrâ)'}:</strong> ${isTr ? data.minor.rendered.tr : data.minor.rendered.en} · <em>${isTr ? data.minor.rendered.en : data.minor.rendered.tr}</em></div>
      <div class="ar-line">${data.minor.rendered.ar}</div>
      <div style="margin-top:8px;"><strong>${isTr ? 'Kübrâ (Büyük Öncül)' : 'Major (Kübrâ)'}:</strong> ${isTr ? data.major.rendered.tr : data.major.rendered.en} · <em>${isTr ? data.major.rendered.en : data.major.rendered.tr}</em></div>
      <div class="ar-line">${data.major.rendered.ar}</div>
    </div>
  `;

  if (data.conclusion) {
    html += `
      <div class="trilingual-box" style="border-color: var(--green);">
        <div><strong>${isTr ? 'Netîce (Sonuç / النتيجة)' : 'Conclusion (Netîce / النتيجة)'}:</strong></div>
        <div class="tr-line"><strong>${data.conclusion.rendered.tr}</strong></div>
        <div class="en-line">${data.conclusion.rendered.en}</div>
        <div class="ar-line">${data.conclusion.rendered.ar}</div>
      </div>
    `;
  } else {
    html += `
      <div class="trilingual-box" style="border-color: var(--red);">
        <div class="tr-line"><strong>${isTr ? 'Fesâd / Sebeb' : 'Fallacy'} (${data.fallacy_code}):</strong> ${data.failure_reason.tr}</div>
        <div class="en-line">${data.failure_reason.en}</div>
        <div class="ar-line">${data.failure_reason.ar}</div>
      </div>
    `;
  }

  html += '<div id="q-second-opinion"></div>';

  if (data.repairs && data.repairs.length) {
    html += `<div class="trilingual-box" style="border-color: var(--accent);"><strong>${isTr ? 'Tek Hamlede Islâh Önerileri (tıkla ve uygula):' : 'Minimal 1-Edit Repairs (click to apply):'}</strong><div style="margin-top:6px;">`;
    data.repairs.forEach((rep, idx) => {
      const desc = isTr ? (rep.description.tr || rep.description.en) : rep.description.en;
      html += `<button class="repair-btn" data-rep="${idx}">${desc} → ${rep.conclusion.form}:${rep.conclusion.modality_label.code}</button>`;
    });
    html += `</div></div>`;
  }

  if (data.proof_steps && data.proof_steps.length) {
    html += `<table class="proof-table"><thead><tr><th>#</th><th>${isTr ? 'Kâide' : 'Rule'}</th><th>${isTr ? 'Osmanlıca / Türkçe' : 'English'}</th><th>${isTr ? 'English' : 'Ottoman/TR'}</th><th>${isTr ? 'Arapça' : 'Arabic'}</th></tr></thead><tbody>`;
    for (const s of data.proof_steps) {
      html += `<tr><td>${s.step_no}</td><td><code>${s.rule}</code></td><td>${isTr ? s.tr : s.en}</td><td>${isTr ? s.en : s.tr}</td><td dir="rtl">${s.ar}</td></tr>`;
    }
    html += `</tbody></table>`;
  }

  if (data.counterexample) {
    const ce = data.counterexample;
    html += `
      <div class="trilingual-box" style="margin-top:12px; border-color: var(--accent);">
        <strong>${isTr ? 'Semantik Nakz / Karşı-Örnek (التخلف)' : 'Semantic Counterexample (التخلف / Nakz)'}</strong> — ${isTr ? 'Öncüller DOĞRU, Netîce' : 'Premises TRUE, Conclusion'} (${ce.target_conclusion}) ${isTr ? 'YANLIŞ' : 'FALSE'}:
        <pre class="tree-code">${JSON.stringify(ce.model, null, 2)}</pre>
      </div>
    `;
  }

  if (data.citations && data.citations.length) {
    html += `<h3 style="margin-top:14px;">${isTr ? 'Ana Kaynak Metin Atıfları' : 'Primary Text References'}</h3>`;
    for (const c of data.citations.slice(0, 3)) {
      html += `<div class="citation-box"><strong>${c.book_title}</strong> — ${c.page ? `s. ${c.page}` : ''} (<em>${c.matched_term}</em>) ${statusTag(c.status, c.status_label)}<div class="${c.book_id === 'gelenbevi' ? 'tr-line' : 'ar-line'}">${c.excerpt}</div></div>`;
    }
  }
  box.innerHTML = html;
  showSecondOpinion();

  if (data.repairs && data.repairs.length) {
    box.querySelectorAll('.repair-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        const rep = data.repairs[parseInt(btn.dataset.rep, 10)];
        document.getElementById('q-minor-form').value = rep.new_minor_form;
        document.getElementById('q-minor-mod').value = rep.new_minor_modality;
        document.getElementById('q-major-form').value = rep.new_major_form;
        document.getElementById('q-major-mod').value = rep.new_major_modality;
        evaluateQiyas();
      });
    });
  }
}

async function runKhulfFromBuilder() {
  const res = await fetch('/api/proof/khulf', {
    method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(getCurrentBuilderPayload()),
  });
  const d = await res.json();
  if (!d.is_productive) {
    document.getElementById('q-extra-output').innerHTML = `<div class="trilingual-box" style="margin-top:12px;border-color:var(--red);">${d.reason.en}</div>`;
    return;
  }
  let html = `<div class="trilingual-box" style="margin-top:12px;border-color:var(--accent);"><strong>Formal Burhān al-Khulf (برهان الخلف / Reductio ad Absurdum)</strong>`;
  html += `<table class="proof-table"><thead><tr><th>Step</th><th>English</th><th>Ottoman/TR</th><th>Arabic</th></tr></thead><tbody>`;
  for (const s of d.khulf_steps) {
    html += `<tr><td>${s.step}</td><td>${s.en}</td><td>${s.tr}</td><td dir="rtl">${s.ar}</td></tr>`;
  }
  html += `</tbody></table></div>`;
  document.getElementById('q-extra-output').innerHTML = html;
}

async function exportFromBuilder(fmt) {
  const payload = { ...getCurrentBuilderPayload(), fmt };
  const res = await fetch('/api/export/syllogism', {
    method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(payload),
  });
  const d = await res.json();
  document.getElementById('q-extra-output').innerHTML = `
    <div class="trilingual-box" style="margin-top:12px;">
      <strong>Exported ${fmt.toUpperCase()} Report:</strong>
      <pre class="tree-code">${d.content.replace(/</g, '&lt;')}</pre>
      ${fmt === 'latex' ? `<strong>15×15 Heatmap LaTeX Table:</strong><pre class="tree-code">${d.heatmap_latex.replace(/</g, '&lt;')}</pre>` : ''}
    </div>
  `;
}

async function loadHeatmap() {
  const school = document.getElementById('hm-school').value;
  const fig = document.getElementById('hm-figure').value;
  const mf = document.getElementById('hm-minor-form').value;
  const mjf = document.getElementById('hm-major-form').value;
  const res = await fetch(`/api/heatmap/${fig}/${mf}/${mjf}?school=${encodeURIComponent(school)}`);
  const data = await res.json();
  const isTr = UI_LANG === 'tr';

  document.getElementById('hm-summary').textContent = isTr
    ? `[${data.school}] Şekl ${data.figure} (${data.minor_form}${data.major_form}): ${data.productive_count} / ${data.total_cells} cihet birleşimi müntic (${((data.productive_count / data.total_cells) * 100).toFixed(1)}%)`
    : `[${data.school}] Figure ${data.figure} (${data.minor_form}${data.major_form}): ${data.productive_count} / ${data.total_cells} modal combinations productive (${((data.productive_count / data.total_cells) * 100).toFixed(1)}%)`;

  const grid = document.getElementById('hm-grid');
  let html = `<div class="hm-hdr">${isTr ? 'Suğrâ ↓ / Kübrâ →' : 'Minor ↓ / Major →'}</div>`;
  for (const m of data.modalities) {
    html += `<div class="hm-hdr" title="${m.label.tr} / ${m.label.ar}">${m.label.code}<br><span style="font-weight:400;font-size:0.65rem;">${m.label.tr.slice(0, 10)}</span></div>`;
  }
  data.grid.forEach((row, rIdx) => {
    const rm = data.modalities[rIdx];
    html += `<div class="hm-row-hdr" title="${rm.label.ar}">${rm.label.code}: ${rm.label.tr}</div>`;
    row.forEach((cell, cIdx) => {
      const cls = cell.is_productive ? 'hm-cell hm-prod' : 'hm-cell hm-sterile';
      const txt = cell.is_productive ? `${cell.conclusion_form}:${cell.conclusion_label.code}` : '×';
      html += `<div class="${cls}" data-r="${rIdx}" data-c="${cIdx}" title="${rm.id} + ${cell.major_modality}">${txt}</div>`;
    });
  });
  grid.innerHTML = html;

  grid.querySelectorAll('.hm-cell').forEach(el => {
    el.addEventListener('click', () => {
      const r = parseInt(el.dataset.r, 10);
      const c = parseInt(el.dataset.c, 10);
      const cell = data.grid[r][c];
      const rm = data.modalities[r];
      const cm = data.modalities[c];
      const openBtn = `<button id="hm-open-builder" class="repair-btn" style="margin-left:8px;">${isTr ? 'Kıyâs Kurucuda Aç →' : 'Open in Builder →'}</button>`;
      document.getElementById('hm-inspector').innerHTML = cell.is_productive
        ? `<strong>${rm.label.tr}</strong> + <strong>${cm.label.tr}</strong> → <span style="color:var(--green);font-weight:700;">${isTr ? 'Müntic' : 'Productive'}: ${cell.conclusion_form} (${cell.conclusion_label.tr} / ${cell.conclusion_label.ar})</span> · ${isTr ? 'İspat' : 'Proof'}: <code>${cell.proof_method}</code> ${openBtn}`
        : `<strong>${rm.label.tr}</strong> + <strong>${cm.label.tr}</strong> → <span style="color:var(--red);font-weight:700;">${isTr ? 'Akîm' : 'Sterile'} (${cell.fallacy_code})</span> ${openBtn}`;
      document.getElementById('hm-open-builder')?.addEventListener('click', () => {
        loadIntoQiyasBuilder({
          school: document.getElementById('hm-school')?.value || 'shamsiyya_gelenbevi',
          figure: parseInt(document.getElementById('hm-figure')?.value || '1', 10),
          minor_form: document.getElementById('hm-minor-form')?.value || 'A',
          minor_modality: rm.id,
          major_form: document.getElementById('hm-major-form')?.value || 'A',
          major_modality: cm.id,
        });
      });
    });
  });
}

async function runImmediate() {
  const payload = {
    subject: document.getElementById('im-subj').value || 'S',
    predicate: document.getElementById('im-pred').value || 'P',
    form: document.getElementById('im-form').value,
    modality: document.getElementById('im-mod').value,
  };
  const res = await fetch('/api/immediate', {
    method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(payload),
  });
  const data = await res.json();

  const renderConv = (title, obj) => {
    if (!obj.converts) {
      return `<div class="trilingual-box"><strong>${title}</strong>: <span style="color:var(--red);">Does not convert (لا تنعكس)</span><div class="tr-line">${obj.rule.tr}</div><div class="ar-line">${obj.rule.ar}</div></div>`;
    }
    return `<div class="trilingual-box" style="border-color:var(--green);"><strong>${title}</strong><div class="en-line">${obj.converse.rendered.en}</div><div class="tr-line">${obj.converse.rendered.tr}</div><div class="ar-line">${obj.converse.rendered.ar}</div><div class="muted">${obj.rule.en}</div></div>`;
  };

  document.getElementById('im-result-body').innerHTML = `
    <div class="trilingual-box">
      <strong>Tanāquḍ (التناقض / Tenâkuz — Contradictory)</strong>
      <div class="en-line">${data.tanaqud.contradictory.rendered.en}</div>
      <div class="tr-line">${data.tanaqud.contradictory.rendered.tr}</div>
      <div class="ar-line">${data.tanaqud.contradictory.rendered.ar}</div>
      <div class="muted">${data.tanaqud.rule.en}</div>
    </div>
    ${renderConv('ʿAks Mustawī (العكس المستوي / Aks-i Müstevî)', data.aks_mustawi)}
    ${renderConv('ʿAks al-Naqīḍ Mukhālif (مذهب المتأخرين)', data.aks_naqid_mukhalif)}
    ${renderConv('ʿAks al-Naqīḍ Muwāfiq (مذهب القدماء)', data.aks_naqid_muwafiq)}
    ${data.tanaqud_three_part && data.tanaqud_three_part.is_three_part ? `
      <div class="trilingual-box" style="border-color:var(--accent);">
        <strong>Gelenbevî p. 434 Three-Part Tanāquḍ (منفصلة ذات أجزاء ثلاثة)</strong>
        <div class="en-line">${data.tanaqud_three_part.rendered.en}</div>
        <div class="tr-line">${data.tanaqud_three_part.rendered.tr}</div>
        <div class="ar-line">${data.tanaqud_three_part.rendered.ar}</div>
      </div>` : ''}
  `;

  try {
    const sqRes = await fetch('/api/art/opposition-square', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({
        modality: payload.modality,
        subject: payload.subject,
        predicate: payload.predicate,
        lang: UI_LANG,
      }),
    });
    const sq = await sqRes.json();
    const sqEl = document.getElementById('im-square-svg');
    if (sqEl && sq.svg) {
      sqEl.innerHTML = sq.svg;
    }
  } catch (err) {
    console.error('Opposition square render error:', err);
  }
}

function initShartiyyatControls() {
  document.getElementById('st-mode').addEventListener('change', e => {
    const isCond = e.target.value === 'conditional';
    document.getElementById('st-cond-fields').style.display = isCond ? 'block' : 'none';
    document.getElementById('st-disj-fields').style.display = isCond ? 'none' : 'block';
  });

  document.getElementById('st-run-btn').addEventListener('click', async () => {
    const mode = document.getElementById('st-mode').value;
    const payload = {
      mode,
      antecedent: document.getElementById('st-ant').value,
      consequent: document.getElementById('st-cons').value,
      action: document.getElementById('st-action').value,
      disj_type: document.getElementById('st-disj-type').value,
      branches: document.getElementById('st-branches').value.split(',').map(s => s.trim()).filter(Boolean),
      branch_index: parseInt(document.getElementById('st-bidx').value || '0', 10),
      asserted: document.getElementById('st-bassert').value === 'true',
    };
    const res = await fetch('/api/shartiyyat/istithnai', {
      method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(payload),
    });
    const d = await res.json();
    document.getElementById('st-result').innerHTML = `
      <div style="color:${d.is_productive ? 'var(--green)' : 'var(--red)'};font-weight:700;">${d.is_productive ? 'PRODUCTIVE' : 'STERILE'} (${d.rule})</div>
      ${d.conclusion ? `<div><strong>Conclusion:</strong> ${d.conclusion.statement}</div>` : ''}
      <div class="en-line">${d.explanation.en}</div>
      <div class="tr-line">${d.explanation.tr}</div>
      <div class="ar-line">${d.explanation.ar}</div>
    `;
  });

  document.getElementById('iq-run-btn').addEventListener('click', async () => {
    const payload = {
      figure: parseInt(document.getElementById('iq-fig').value, 10),
      minor_form: document.getElementById('iq-mf').value,
      minor_relation: document.getElementById('iq-mr').value,
      minor_ant: document.getElementById('iq-ma').value,
      minor_cons: document.getElementById('iq-mc').value,
      major_form: document.getElementById('iq-mjf').value,
      major_relation: document.getElementById('iq-mjr').value,
      major_ant: document.getElementById('iq-mja').value,
      major_cons: document.getElementById('iq-mjc').value,
    };
    const res = await fetch('/api/shartiyyat/iqtirani', {
      method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(payload),
    });
    const d = await res.json();
    document.getElementById('iq-result').innerHTML = `
      <div style="color:${d.is_productive ? 'var(--green)' : 'var(--red)'};font-weight:700;">${d.is_productive ? 'PRODUCTIVE' : 'STERILE'} (Figure ${d.figure})</div>
      ${d.conclusion ? `<div class="en-line">${d.conclusion.rendered.en}</div><div class="tr-line">${d.conclusion.rendered.tr}</div><div class="ar-line">${d.conclusion.rendered.ar}</div>` : ''}
      <div class="muted">${d.explanation.en}</div>
    `;
  });

  document.getElementById('mk-run-btn').addEventListener('click', async () => {
    const payload = {
      subject: document.getElementById('mk-subj').value,
      disj_type: document.getElementById('mk-type').value,
      branches: document.getElementById('mk-branches').value.split(',').map(s => s.trim()).filter(Boolean),
      branch_modalities: document.getElementById('mk-mods').value.split(',').map(s => s.trim()).filter(Boolean),
      predicate: document.getElementById('mk-pred').value,
      form: document.getElementById('mk-form').value,
    };
    const res = await fetch('/api/shartiyyat/mukassem', {
      method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(payload),
    });
    const d = await res.json();
    document.getElementById('mk-result').innerHTML = `
      <div style="color:${d.is_productive ? 'var(--green)' : 'var(--red)'};font-weight:700;">${d.is_productive ? 'PRODUCTIVE' : 'STERILE'}</div>
      ${d.conclusion ? `<div class="en-line">${d.conclusion.rendered.en}</div><div class="tr-line">${d.conclusion.rendered.tr}</div><div class="ar-line">${d.conclusion.rendered.ar}</div>` : ''}
      <div class="muted">${d.explanation.en}</div>
    `;
  });
}

async function loadChainPresets() {
  const res = await fetch('/api/chain/presets');
  const data = await res.json();
  CHAIN_PRESETS = data.presets;
  const wrap = document.getElementById('ch-presets');
  wrap.innerHTML = CHAIN_PRESETS.map((p, idx) => `<button class="repair-btn" data-p="${idx}">${p.title}</button>`).join('');
  wrap.querySelectorAll('button').forEach(b => {
    b.addEventListener('click', () => applyChainPreset(CHAIN_PRESETS[parseInt(b.dataset.p, 10)]));
  });
  document.getElementById('ch-add-prem').addEventListener('click', () => addChainPremiseRow({subject:'A', predicate:'B', form:'A', modality:'mutlaqa_amma'}));
  document.getElementById('ch-run-btn').addEventListener('click', runChainProver);
  if (CHAIN_PRESETS.length) applyChainPreset(CHAIN_PRESETS[0]);
}

function addChainPremiseRow(p) {
  const list = document.getElementById('ch-premises-list');
  const row = document.createElement('div');
  row.className = 'chain-prem-row';
  const modOpts = META.core_modalities.map(m => `<option value="${m.id}" ${m.id === p.modality ? 'selected' : ''}>${m.label.tr}</option>`).join('');
  row.innerHTML = `
    <input type="text" class="cp-s" value="${p.subject}" />
    <input type="text" class="cp-p" value="${p.predicate}" />
    <select class="cp-f">
      <option value="A" ${p.form==='A'?'selected':''}>A</option>
      <option value="E" ${p.form==='E'?'selected':''}>E</option>
      <option value="I" ${p.form==='I'?'selected':''}>I</option>
      <option value="O" ${p.form==='O'?'selected':''}>O</option>
    </select>
    <select class="cp-m">${modOpts}</select>
    <button class="tab-btn cp-del" title="Remove">×</button>
  `;
  row.querySelector('.cp-del').addEventListener('click', () => row.remove());
  list.appendChild(row);
}

function applyChainPreset(preset) {
  const list = document.getElementById('ch-premises-list');
  list.innerHTML = '';
  preset.premises.forEach(addChainPremiseRow);
  document.getElementById('ch-ts').value = preset.target.subject;
  document.getElementById('ch-tp').value = preset.target.predicate;
  document.getElementById('ch-tf').value = preset.target.form;
  document.getElementById('ch-tm').value = preset.target.modality;
}

async function runChainProver() {
  const premises = Array.from(document.querySelectorAll('.chain-prem-row')).map(r => ({
    subject: r.querySelector('.cp-s').value,
    predicate: r.querySelector('.cp-p').value,
    form: r.querySelector('.cp-f').value,
    modality: r.querySelector('.cp-m').value,
  }));
  const target = {
    subject: document.getElementById('ch-ts').value,
    predicate: document.getElementById('ch-tp').value,
    form: document.getElementById('ch-tf').value,
    modality: document.getElementById('ch-tm').value,
  };
  const res = await fetch('/api/chain/prove', {
    method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({premises, target}),
  });
  const d = await res.json();
  let html = `
    <div class="verdict-banner ${d.found ? 'verdict-ok' : 'verdict-bad'}">
      <span>${d.found ? 'TARGET PROVED (المطلوب ثابت)' : 'TARGET NOT REACHED'}</span>
      <span>Derived ${d.all_derived_count} intermediate nodes</span>
    </div>
    ${d.proof_tree_svg ? `<div class="art-svg-stage" style="margin-bottom:14px;">${d.proof_tree_svg}</div>` : ''}
  `;
  if (d.mawsul_steps.length) {
    html += `<h3>Mawṣūl al-Natāʾij (موصول النتائج — Step-by-Step Derivation)</h3>
      <table class="proof-table"><thead><tr><th>ID</th><th>Parents</th><th>Rule</th><th>English</th><th>Arabic</th></tr></thead><tbody>`;
    for (const n of d.mawsul_steps) {
      html += `<tr><td>${n.node_id}</td><td>${JSON.stringify(n.parents)}</td><td><code>${n.rule}</code></td><td>${n.prop.rendered.en}</td><td dir="rtl">${n.prop.rendered.ar}</td></tr>`;
    }
    html += `</tbody></table>`;
    html += `<div class="trilingual-box" style="margin-top:12px;"><strong>Mafṣūl al-Natāʾij (مفصول النتائج):</strong> Used ${d.mafsul_summary.premise_count} premises → <strong>${d.mafsul_summary.final_conclusion.rendered.en}</strong></div>`;
  }
  document.getElementById('ch-result-body').innerHTML = html;
}

async function loadSchoolsAndEmbeddings() {
  const [scRes, embRes] = await Promise.all([fetch('/api/schools/compare'), fetch('/api/ml/embeddings')]);
  const sc = await scRes.json();
  const emb = await embRes.json();

  let tbl = `<table class="proof-table"><thead><tr><th>School</th><th>Productive / 14,400</th><th>Rate</th><th>F1</th><th>F2</th><th>F3</th><th>F4</th></tr></thead><tbody>`;
  for (const [sname, sd] of Object.entries(sc.schools)) {
    tbl += `<tr><td><code>${sname}</code></td><td><strong>${sd.total_productive}</strong></td><td>${(sd.rate*100).toFixed(2)}%</td><td>${sd.by_figure['1']}</td><td>${sd.by_figure['2']}</td><td>${sd.by_figure['3']}</td><td>${sd.by_figure['4']}</td></tr>`;
  }
  tbl += `</tbody></table>`;
  tbl += `<div class="trilingual-box" style="margin-top:12px;">
    <div><strong>Shamsiyya vs Qudamāʾ differences:</strong> ${sc.shamsiyya_vs_qudama_diff_count} moods (the 3 Mutaʾakhkhirīn Figure-4 <em>khāṣṣa</em> moods)</div>
    <div><strong>Al-Fārābī vs Shamsiyya differences:</strong> ${sc.farabi_vs_shamsiyya_diff_count} moods (permitting <em>mumkina</em> minors in Figures 1 &amp; 3)</div>
  </div>`;
  document.getElementById('sc-table-body').innerHTML = tbl;

  const pts = emb.points;
  const xs = pts.map(p => p.x), ys = pts.map(p => p.y);
  const minX = Math.min(...xs) - 5, maxX = Math.max(...xs) + 5;
  const minY = Math.min(...ys) - 5, maxY = Math.max(...ys) + 5;
  const W = 620, H = 420, PAD = 46;
  const sx = x => PAD + ((x - minX) / (maxX - minX || 1)) * (W - 2 * PAD);
  const sy = y => H - PAD - ((y - minY) / (maxY - minY || 1)) * (H - 2 * PAD);
  const colors = ['#d4a853', '#2ecc71', '#5dade2', '#e74c3c', '#af7ac5'];

  let svg = `<svg viewBox="0 0 ${W} ${H}">`;
  svg += `<line x1="${PAD}" y1="${sy(0)}" x2="${W-PAD}" y2="${sy(0)}" stroke="#2e3b4a" stroke-dasharray="4"/>`;
  svg += `<line x1="${sx(0)}" y1="${PAD}" x2="${sx(0)}" y2="${H-PAD}" stroke="#2e3b4a" stroke-dasharray="4"/>`;
  for (const p of pts) {
    const cx = sx(p.x), cy = sy(p.y), col = colors[p.cluster % colors.length];
    svg += `<g><circle cx="${cx}" cy="${cy}" r="8" fill="${col}" stroke="#fff" stroke-width="1.5"><title>${p.tr} (${p.ar}) | Cluster ${p.cluster}</title></circle>`;
    svg += `<text x="${cx + 11}" y="${cy + 4}" fill="#edf2f7" font-size="11">${p.code}: ${p.tr.split('-')[0]}</text></g>`;
  }
  svg += `</svg>`;
  document.getElementById('emb-svg-wrap').innerHTML = svg;
  document.getElementById('emb-legend').textContent =
    `Behavioral dimension: ${emb.behavior_dim} features/modality · PCA explained variance: [${emb.pca_explained_variance_ratio.map(v => (v*100).toFixed(1)+'%').join(', ')}] · 5 Agglomerative Clusters`;
}

async function loadML() {
  const isTr = UI_LANG === 'tr';
  const [anRes, mlRes, qkRes] = await Promise.all([
    fetch('/api/analytics'),
    fetch('/api/ml'),
    fetch(`/api/ml/qanuns?lang=${encodeURIComponent(UI_LANG)}`),
  ]);
  const an = await anRes.json();
  const ml = await mlRes.json();
  const qk = await qkRes.json();

  const gp = ml.global_productivity;
  const fc = ml.fallacy_classification;
  document.getElementById('ml-overview').innerHTML = `
    <div class="stat-grid">
      <div class="stat-card"><div class="stat-val">${an.total_syllogisms.toLocaleString()}</div><div class="stat-lbl">Total Combinations Evaluated</div></div>
      <div class="stat-card"><div class="stat-val">${an.total_productive.toLocaleString()}</div><div class="stat-lbl">Productive Moods (${(an.productivity_rate * 100).toFixed(1)}%)</div></div>
      <div class="stat-card"><div class="stat-val">${(gp.decision_tree_test_accuracy * 100).toFixed(2)}%</div><div class="stat-lbl">Decision Tree Test Accuracy</div></div>
      <div class="stat-card"><div class="stat-val">${(ml.conclusion_modality_prediction.test_accuracy * 100).toFixed(2)}%</div><div class="stat-lbl">Conclusion Modality RF (${ml.conclusion_modality_prediction.num_classes} classes)</div></div>
      <div class="stat-card"><div class="stat-val">${(fc.random_forest_test_accuracy * 100).toFixed(2)}%</div><div class="stat-lbl">Fallacy Classifier RF (${fc.num_fallacy_classes} classes)</div></div>
    </div>
  `;

  if (ml.unseen_modality_test) {
    const u = ml.unseen_modality_test;
    document.getElementById('ml-overview').innerHTML += `
      <div class="citation-box" style="margin-bottom:14px;"><strong>${isTr ? 'Bu yüzdeler neyi gösterir?' : 'What do these percentages show?'}</strong>
        <div>${isTr ? ml.caveat.tr : ml.caveat.en}</div>
        <div style="margin-top:6px;">${isTr
          ? `Ağacın hiç görmediği bir cihette ortalama isabet: ${(u.mean_accuracy * 100).toFixed(2)}% (hep “akîm” demek: ${(u.mean_baseline * 100).toFixed(2)}%).`
          : `Mean accuracy on a mode the tree never saw: ${(u.mean_accuracy * 100).toFixed(2)}% (always answering “sterile”: ${(u.mean_baseline * 100).toFixed(2)}%).`}</div>
      </div>`;
  }

  const svgEl = document.getElementById('ml-feature-svg');
  if (svgEl && qk.feature_svg) {
    svgEl.innerHTML = qk.feature_svg;
  }

  const qkEl = document.getElementById('ml-qanuns');
  if (qkEl && qk.by_figure) {
    let qRows = '';
    for (const fnum of ['1', '2', '3', '4']) {
      for (const r of (qk.by_figure[fnum] || []).slice(0, 3)) {
        const badge = r.verdict === 'productive'
          ? '<span style="color:var(--green);font-weight:700;">MÜNTİC</span>'
          : '<span style="color:var(--red);font-weight:700;">AKÎM</span>';
        qRows += `<tr><td>Şekl-${fnum}</td><td>${badge}</td><td>${r.support}</td><td>${isTr ? r.rule_tr : r.rule_en}</td></tr>`;
      }
    }
    qkEl.innerHTML = `
      <strong>${isTr ? 'Karar Ağacından Çıkarılan %100 Saf Mantık Kānûnları (14.400 Darb Doğrulamalı)' : 'Extracted 100%-Pure Logic Laws (Verified on 14,400 Moods)'} (${qk.total_extracted_qanuns} rules):</strong>
      <table class="proof-table" style="margin-top:8px;">
        <thead><tr><th>${isTr ? 'Şekl' : 'Fig'}</th><th>${isTr ? 'Hüküm' : 'Verdict'}</th><th>${isTr ? 'Destek' : 'Support'}</th><th>${isTr ? 'Keşfedilen Kānûn' : 'Extracted Rule'}</th></tr></thead>
        <tbody>${qRows}</tbody>
      </table>`;
  }

  if (ml.model_benchmark) {
    const bm = ml.model_benchmark;
    document.getElementById('ml-benchmark').innerHTML = `
      <strong>Symbolic vs. Neural Model Benchmark (DT vs. Random Forest vs. Neural MLP):</strong>
      <table class="proof-table"><thead><tr><th>Task</th><th>Decision Tree</th><th>Random Forest</th><th>Neural MLP (64×32)</th></tr></thead><tbody>
        <tr><td>Productivity (14,400 rows)</td><td>${(bm.productivity.decision_tree*100).toFixed(2)}%</td><td>${(bm.productivity.random_forest*100).toFixed(2)}%</td><td>${(bm.productivity.neural_mlp*100).toFixed(2)}%</td></tr>
        <tr><td>Conclusion Modality (18 classes)</td><td>${(bm.conclusion_modality.decision_tree*100).toFixed(2)}%</td><td>${(bm.conclusion_modality.random_forest*100).toFixed(2)}%</td><td>${(bm.conclusion_modality.neural_mlp*100).toFixed(2)}%</td></tr>
        <tr><td>Fallacy Diagnosis (13 classes)</td><td>${(bm.fallacy_classification.decision_tree*100).toFixed(2)}%</td><td>${(bm.fallacy_classification.random_forest*100).toFixed(2)}%</td><td>${(bm.fallacy_classification.neural_mlp*100).toFixed(2)}%</td></tr>
      </tbody></table>
    `;
  }

  document.getElementById('ml-fallacies').innerHTML = `
    <strong>Multi-Class Fallacy Distribution across ${ml.sterile_rows.toLocaleString()} Sterile Moods:</strong>
    <div style="margin-top:6px;">${Object.entries(fc.class_counts).map(([k, v]) => `<span class="badge" style="margin:2px 6px 2px 0;">${k}: ${v}</span>`).join('')}</div>
  `;

  let figsHtml = '';
  for (const [fnum, fd] of Object.entries(ml.by_figure)) {
    figsHtml += `
      <div class="trilingual-box">
        <h3>Figure ${fnum} — ${fd.productive_cases}/${fd.total_cases} Productive · Tree Acc: ${(fd.decision_tree_accuracy * 100).toFixed(2)}%</h3>
        <div class="en-line"><strong>Classical Rule:</strong> ${fd.classical_rule.en}</div>
        <div class="tr-line">${fd.classical_rule.tr}</div>
        <div class="ar-line">${fd.classical_rule.ar}</div>
        <div style="margin:6px 0;"><strong>ML Top Features:</strong> ${fd.top_features.map(f => `<code>${f.feature} (${(f.importance*100).toFixed(1)}%)</code>`).join(', ')}</div>
        <pre class="tree-code">${fd.decision_tree_rules}</pre>
      </div>
    `;
  }
  document.getElementById('ml-figures').innerHTML = figsHtml;
}

async function initParserAndEpistemology() {
  const sRes = await fetch('/api/parse/samples');
  const sData = await sRes.json();
  const wrap = document.getElementById('nl-samples');
  wrap.innerHTML = sData.samples.map((s, idx) => `<button class="repair-btn" data-s="${idx}">${s.title}</button>`).join('');
  wrap.querySelectorAll('button').forEach(b => {
    b.addEventListener('click', () => {
      document.getElementById('nl-text').value = sData.samples[parseInt(b.dataset.s, 10)].text;
    });
  });
  if (sData.samples.length) document.getElementById('nl-text').value = sData.samples[0].text;

  document.getElementById('nl-run-btn').addEventListener('click', async () => {
    const res = await fetch('/api/parse/analyze', {
      method: 'POST', headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({ text: document.getElementById('nl-text').value, school: document.getElementById('q-school').value }),
    });
    const d = await res.json();
    const isTr = UI_LANG === 'tr';
    if (!res.ok) {
      document.getElementById('nl-result').innerHTML = `<span style="color:var(--red);">${d.detail}</span>`;
      return;
    }
    let out = `<div><strong>${isTr ? 'Tesbit Edilen Kip' : 'Detected Mode'}:</strong> <code>${d.mode}</code></div>`;
    out += `<div class="muted">${isTr ? 'Çözümlenen' : 'Parsed'} ${d.parsed_premises.length} ${isTr ? 'kaziyye' : 'proposition(s)'}: ${d.parsed_premises.map(p => isTr ? p.rendered.tr : p.rendered.en).join(' | ')}</div>`;
    if (d.mode === 'syllogism') {
      out += d.is_productive
        ? `<div class="tr-line" style="color:var(--green);margin-top:6px;"><strong>${isTr ? 'Netîce' : 'Conclusion'} (Şekl ${d.figure}):</strong> ${isTr ? d.conclusion.rendered.tr : d.conclusion.rendered.en}</div><div class="en-line">${isTr ? d.conclusion.rendered.en : d.conclusion.rendered.tr}</div><div class="ar-line">${d.conclusion.rendered.ar}</div>`
        : `<div style="color:var(--red);margin-top:6px;"><strong>${isTr ? 'Akîm' : 'Sterile'} (${d.fallacy_code}):</strong> ${isTr ? d.failure_reason.tr : d.failure_reason.en}</div>`;
    } else if (d.mode === 'chain') {
      out += `<div style="margin-top:6px;color:${d.found?'var(--green)':'var(--red)'};"><strong>${isTr ? 'Zincir Matlûbu Sâbit mi?' : 'Chain Target Proved'}:</strong> ${d.found ? (isTr ? 'Evet / Sâbit' : 'Yes') : (isTr ? 'Hayır' : 'No')} (${d.all_derived_count} ${isTr ? 'ara düğüm' : 'derived nodes'})</div>`;
    } else {
      out += `<div style="margin-top:6px;"><strong>Tenâkuz:</strong> ${isTr ? d.tanaqud.contradictory.rendered.tr : d.tanaqud.contradictory.rendered.en}</div>`;
    }
    document.getElementById('nl-result').innerHTML = out;
  });

  const nlMugBtn = document.getElementById('nl-mugalata-btn');
  if (nlMugBtn) {
    nlMugBtn.addEventListener('click', async () => {
      await runMugalataTextScan(document.getElementById('nl-text').value, 'nl-result');
    });
  }

  document.getElementById('ep-run-btn').addEventListener('click', async () => {
    const p = getCurrentBuilderPayload();
    const payload = {
      ...p,
      minor_matter: document.getElementById('ep-minor-matter').value,
      major_matter: document.getElementById('ep-major-matter').value,
      causal_role: document.getElementById('ep-causal').value,
      equivocal_middle: document.getElementById('ep-equivocal').checked,
    };
    const res = await fetch('/api/epistemology/evaluate', {
      method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(payload),
    });
    const d = await res.json();
    document.getElementById('ep-result').innerHTML = `
      <div><strong>Art:</strong> ${d.art.en} (${d.art.tr} · ${d.art.ar})</div>
      <div><strong>Classification:</strong> <span class="badge">${d.burhan_kind}</span> (Rank: ${d.propagated_rank}/100)</div>
      <div class="en-line" style="margin-top:6px;">${d.burhan_explanation.en}</div>
      <div class="tr-line">${d.burhan_explanation.tr}</div>
      <div class="ar-line">${d.burhan_explanation.ar}</div>
      ${d.material_fallacies.length ? `<div style="color:var(--red);margin-top:6px;">Fallacies: ${d.material_fallacies.map(f=>f.en).join('; ')}</div>` : ''}
    `;
  });

  document.getElementById('ms-run-btn').addEventListener('click', async () => {
    const payload = {
      a: document.getElementById('ms-a').value,
      b: document.getElementById('ms-b').value,
      c: document.getElementById('ms-c').value,
      relation: document.getElementById('ms-rel').value,
    };
    const res = await fetch('/api/proof/musawat', {
      method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(payload),
    });
    const d = await res.json();
    document.getElementById('ms-result').innerHTML = `
      <div style="color:${d.is_productive?'var(--green)':'var(--red)'};font-weight:700;">${d.is_productive ? 'PRODUCTIVE' : 'STERILE'}</div>
      ${d.conclusion ? `<div class="en-line"><strong>Conclusion:</strong> ${d.conclusion.en}</div><div class="tr-line">${d.conclusion.tr}</div><div class="ar-line">${d.conclusion.ar}</div>` : ''}
      ${d.muqaddima_ajnabiyya ? `<div class="muted">Bridge (Muqaddima Ajnabiyya): ${d.muqaddima_ajnabiyya.en}</div>` : ''}
      <div class="muted">${d.explanation.en}</div>
    `;
  });
}

async function loadLattice() {
  const res = await fetch('/api/lattice');
  LATTICE_DATA = await res.json();
  const nodes = LATTICE_DATA.nodes;
  const edges = LATTICE_DATA.edges;

  // Group nodes by rank tiers for clean Hasse layout
  const sorted = [...nodes].sort((a, b) => b.strength_rank - a.strength_rank);
  const W = 1100, H = 560, PAD_X = 90, PAD_Y = 45;
  const layers = {};
  sorted.forEach(n => {
    const bucket = Math.round((100 - n.strength_rank) / 14);
    if (!layers[bucket]) layers[bucket] = [];
    layers[bucket].push(n);
  });
  const layerKeys = Object.keys(layers).sort((a, b) => a - b);
  const pos = {};
  layerKeys.forEach((lk, li) => {
    const row = layers[lk];
    const y = PAD_Y + (li / Math.max(layerKeys.length - 1, 1)) * (H - 2 * PAD_Y);
    row.forEach((n, idx) => {
      const x = PAD_X + ((idx + 1) / (row.length + 1)) * (W - 2 * PAD_X);
      pos[n.id] = { x, y, node: n };
    });
  });

  // Compute reachability for interactive highlight
  const adj = {}, rev = {};
  nodes.forEach(n => { adj[n.id] = []; rev[n.id] = []; });
  edges.forEach(e => { adj[e.from].push(e.to); rev[e.to].push(e.from); });
  const reach = (start, graph) => {
    const vis = new Set([start]), q = [start];
    while (q.length) {
      const c = q.pop();
      for (const nxt of (graph[c] || [])) if (!vis.has(nxt)) { vis.add(nxt); q.push(nxt); }
    }
    return vis;
  };

  function renderSvg(selectedId = null) {
    const down = selectedId ? reach(selectedId, adj) : new Set();
    const up = selectedId ? reach(selectedId, rev) : new Set();
    let svg = `<svg viewBox="0 0 ${W} ${H}">`;
    for (const e of edges) {
      const p1 = pos[e.from], p2 = pos[e.to];
      if (!p1 || !p2) continue;
      const active = selectedId && ((down.has(e.from) && down.has(e.to)) || (up.has(e.from) && up.has(e.to)));
      svg += `<line x1="${p1.x}" y1="${p1.y}" x2="${p2.x}" y2="${p2.y}" stroke="${active ? '#d4a853' : '#2e3b4a'}" stroke-width="${active ? 2.4 : 1.2}" opacity="${selectedId && !active ? 0.25 : 0.9}"/>`;
    }
    for (const n of nodes) {
      const p = pos[n.id];
      let fill = n.kind === 'auxiliary' ? '#4a5568' : '#2b4c7e';
      if (n.id === selectedId) fill = '#d4a853';
      else if (down.has(n.id)) fill = '#2ecc71';
      else if (up.has(n.id)) fill = '#5dade2';
      svg += `<g class="lat-node" data-id="${n.id}" style="cursor:pointer;">
        <rect x="${p.x - 52}" y="${p.y - 14}" width="104" height="28" rx="7" fill="${fill}" stroke="#edf2f7" stroke-width="${n.id===selectedId?2:0.8}"/>
        <text x="${p.x}" y="${p.y + 4}" text-anchor="middle" fill="#fff" font-size="10.5" font-weight="600">${n.code}: ${n.tr.slice(0, 12)}</text>
      </g>`;
    }
    svg += `</svg>`;
    const wrap = document.getElementById('lat-svg-wrap');
    wrap.innerHTML = svg;
    wrap.querySelectorAll('.lat-node').forEach(el => {
      el.addEventListener('click', () => {
        const nid = el.dataset.id;
        renderSvg(nid);
        const nd = pos[nid].node;
        const entails = [...reach(nid, adj)].filter(x => x !== nid).map(x => pos[x].node.tr);
        const entailedBy = [...reach(nid, rev)].filter(x => x !== nid).map(x => pos[x].node.tr);
        document.getElementById('lat-inspector').innerHTML = `
          <strong>${nd.code} — ${nd.tr} · ${nd.ar} (${nd.en})</strong><br>
          <span style="color:var(--green);">Entails (${entails.length}):</span> ${entails.join(', ') || 'None'}<br>
          <span style="color:var(--blue);">Entailed by (${entailedBy.length}):</span> ${entailedBy.join(', ') || 'None'}
        `;
      });
    });
  }
  renderSvg();
}

function initTasavvuratAndExam() {
  document.getElementById('ts-rel-btn').addEventListener('click', async () => {
    const split = id => document.getElementById(id).value.split(',').map(s => s.trim()).filter(Boolean);
    const u = split('ts-univ');
    const payload = {
      a_name: document.getElementById('ts-aname').value || 'A',
      a_items: split('ts-aitems'),
      b_name: document.getElementById('ts-bname').value || 'B',
      b_items: split('ts-bitems'),
      universe_items: u.length ? u : null,
    };
    const res = await fetch('/api/tasavvurat/relations', {
      method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(payload),
    });
    const d = await res.json();
    if (!res.ok) {
      document.getElementById('ts-rel-result').innerHTML = `<span style="color:var(--red);">${d.detail}</span>`;
      return;
    }
    document.getElementById('ts-rel-result').innerHTML = `
      <div><strong>Relation:</strong> <span class="badge">${d.label.en}</span></div>
      <div class="tr-line">${d.label.tr}</div>
      <div class="ar-line">${d.label.ar}</div>
      <div class="muted">${d.direction} · Intersection: [${d.intersection.join(', ')}]</div>
      <div style="margin-top:6px;"><strong>Complements (~A, ~B):</strong> ${d.complement_relation.label.en}</div>
    `;
  });

  document.getElementById('df-run-btn').addEventListener('click', async () => {
    const comps = [];
    const g = document.getElementById('df-genus').value.trim();
    if (g) comps.push({ term: g, predicable: 'jins', proximate: document.getElementById('df-prox').value === 'true' });
    const s = document.getElementById('df-second').value.trim();
    if (s) comps.push({ term: s, predicable: document.getElementById('df-pred').value, proximate: true });
    const payload = {
      definiendum: document.getElementById('df-name').value || 'Term',
      components: comps,
      is_coextensive: document.getElementById('df-coext').checked,
      more_obscure: document.getElementById('df-obscure').checked,
    };
    const res = await fetch('/api/tasavvurat/define', {
      method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(payload),
    });
    const d = await res.json();
    document.getElementById('df-result').innerHTML = `
      <div style="color:${d.is_valid?'var(--green)':'var(--red)'};font-weight:700;">${d.kind.toUpperCase()}</div>
      <div class="en-line">${d.explanation.en}</div>
      <div class="tr-line">${d.explanation.tr}</div>
      <div class="ar-line">${d.explanation.ar}</div>
      ${d.violations.length ? `<div style="color:var(--red);margin-top:6px;">${d.violations.map(v=>v.en).join('; ')}</div>` : ''}
    `;
  });

  let examCorrect = 0, examTotal = 0;
  document.getElementById('ex-new-btn').addEventListener('click', async () => {
    const cat = document.getElementById('ex-cat').value;
    const isTr = UI_LANG === 'tr';
    const res = await fetch(`/api/exam/question?category=${encodeURIComponent(cat)}`);
    const q = await res.json();
    let html = `
      <div class="${isTr ? 'tr-line' : 'en-line'}"><strong>${isTr ? q.prompt_tr : q.prompt_en}</strong></div>
      <div class="${isTr ? 'en-line muted' : 'tr-line'}">${isTr ? q.prompt_en : q.prompt_tr}</div>
      <div class="ar-line">${q.prompt_ar}</div>
      <div style="margin-top:10px;display:flex;flex-direction:column;gap:6px;">
        ${q.options.map(o => `<button class="repair-btn ex-opt" data-oid="${o.id}" style="text-align:left;">${o.label}</button>`).join('')}
      </div>
      <div id="ex-feedback" style="margin-top:10px;"></div>
    `;
    const box = document.getElementById('ex-box');
    box.innerHTML = html;
    box.querySelectorAll('.ex-opt').forEach(btn => {
      btn.addEventListener('click', async () => {
        const ansRes = await fetch('/api/exam/answer', {
          method: 'POST', headers: {'Content-Type': 'application/json'},
          body: JSON.stringify({ question_id: q.question_id, selected_id: btn.dataset.oid }),
        });
        const a = await ansRes.json();
        examTotal += 1;
        if (a.is_correct) examCorrect += 1;
        document.getElementById('ex-score').textContent = `${isTr ? 'Puan' : 'Score'}: ${examCorrect} / ${examTotal}`;
        box.querySelectorAll('.ex-opt').forEach(b => b.disabled = true);
        document.getElementById('ex-feedback').innerHTML = `
          <div style="color:${a.is_correct?'var(--green)':'var(--red)'};font-weight:700;">
            ${a.is_correct
              ? (isTr ? 'DOĞRU! (صحيح · Correct)' : 'CORRECT! (صحيح / Doğru)')
              : (isTr ? `YANLIŞ — Doğru Cevap: ${a.correct_label}` : `INCORRECT — Correct: ${a.correct_label}`)}
          </div>
          <div class="muted">${isTr ? (a.explanation.tr || a.explanation.en) : a.explanation.en}</div>
        `;
      });
    });
  });
}

function initCritiqueLab() {
  document.getElementById('cr-run-btn').addEventListener('click', () => {
    CURRENT_CASE_ID = null;
    runCritique();
  });
  document.getElementById('cr-open-builder-btn')?.addEventListener('click', () => {
    loadIntoQiyasBuilder({
      figure: parseInt(document.getElementById('cr-fig')?.value || '1', 10),
      subject: document.getElementById('cr-s')?.value || 'S',
      middle: document.getElementById('cr-m')?.value || 'M',
      predicate: document.getElementById('cr-p')?.value || 'P',
      minor_form: document.getElementById('cr-mf')?.value || 'A',
      minor_modality: document.getElementById('cr-mm')?.value || 'mutlaqa_amma',
      major_form: document.getElementById('cr-mjf')?.value || 'A',
      major_modality: document.getElementById('cr-mjm')?.value || 'daruriyya_mutlaqa',
    });
  });
  const searchEl = document.getElementById('cr-search');
  if (searchEl) {
    searchEl.addEventListener('input', e => {
      CRITIQUE_SEARCH = (e.target.value || '').toLowerCase();
      renderCaseButtons();
    });
  }
  loadCritiqueCases();
}

function renderCaseButtons() {
  const L = UI_LANG || 'en';
  const catBox = document.getElementById('cr-cat-filters');
  if (catBox) {
    const allLabel = L === 'tr' ? `Tümü (${CRITIQUE_CASES.length})` : `All (${CRITIQUE_CASES.length})`;
    let pills = `<button class="repair-btn ${CRITIQUE_CAT_FILTER === 'all' ? 'active' : ''}" data-cat="all">${allLabel}</button>`;
    for (const [ck, cmeta] of Object.entries(CRITIQUE_CATEGORIES)) {
      const cnt = CRITIQUE_CATEGORY_COUNTS[ck] || 0;
      const cls = CRITIQUE_CAT_FILTER === ck ? 'primary-btn' : 'repair-btn';
      pills += `<button class="${cls}" data-cat="${ck}">${cmeta[L]} (${cnt})</button>`;
    }
    catBox.innerHTML = pills;
    catBox.querySelectorAll('button').forEach(btn => {
      btn.addEventListener('click', () => {
        CRITIQUE_CAT_FILTER = btn.dataset.cat;
        renderCaseButtons();
      });
    });
  }

  const wrap = document.getElementById('cr-cases');
  const filtered = CRITIQUE_CASES.filter(c => {
    if (CRITIQUE_CAT_FILTER !== 'all' && c.category !== CRITIQUE_CAT_FILTER) return false;
    if (CRITIQUE_SEARCH) {
      const hay = `${c.id} ${c.title.tr} ${c.title.en} ${(c.tags || []).join(' ')} ${c.minor_modality} ${c.major_modality}`.toLowerCase();
      if (!hay.includes(CRITIQUE_SEARCH)) return false;
    }
    return true;
  });
  wrap.innerHTML = filtered.map(c =>
    `<button class="repair-btn" data-cid="${c.id}" title="${c.category_label ? c.category_label[L] : ''}">${c.title[L]}</button>`
  ).join('') || `<span class="muted">${L === 'tr' ? 'Eşleşen vaka bulunamadı.' : 'No matching cases.'}</span>`;
  wrap.querySelectorAll('button').forEach(b => {
    b.addEventListener('click', () => {
      const cs = CRITIQUE_CASES.find(x => x.id === b.dataset.cid);
      if (cs) applyCaseStudy(cs);
    });
  });
}

async function loadCritiqueCases() {
  const res = await fetch('/api/critique/cases');
  const data = await res.json();
  CRITIQUE_CASES = data.cases || [];
  CRITIQUE_CATEGORIES = data.categories || {};
  CRITIQUE_CATEGORY_COUNTS = data.category_counts || {};
  renderCaseButtons();
  populateMunazaraCases();
  const def = CRITIQUE_CASES.find(x => x.id === 'nasafi_ruyatullah') || CRITIQUE_CASES[0];
  if (def) applyCaseStudy(def);
}

function applyCaseStudy(c) {
  CURRENT_CASE_ID = c.id;
  document.getElementById('cr-fig').value = String(c.figure);
  document.getElementById('cr-s').value = c.subject;
  document.getElementById('cr-m').value = c.middle;
  document.getElementById('cr-p').value = c.predicate;
  document.getElementById('cr-mf').value = c.minor_form;
  document.getElementById('cr-mm').value = c.minor_modality;
  document.getElementById('cr-mjf').value = c.major_form;
  document.getElementById('cr-mjm').value = c.major_modality;
  document.getElementById('cr-mmat').value = c.minor_matter;
  document.getElementById('cr-mjmat').value = c.major_matter;
  document.getElementById('cr-causal').value = c.causal_role;
  runCritique();
}

async function runCritique() {
  const box = document.getElementById('cr-result-body');
  if (!box) return;
  const payload = {
    figure: parseInt(document.getElementById('cr-fig').value, 10),
    subject: document.getElementById('cr-s').value || 'S',
    middle: document.getElementById('cr-m').value || 'M',
    predicate: document.getElementById('cr-p').value || 'P',
    minor_form: document.getElementById('cr-mf').value,
    minor_modality: document.getElementById('cr-mm').value,
    major_form: document.getElementById('cr-mjf').value,
    major_modality: document.getElementById('cr-mjm').value,
    minor_matter: document.getElementById('cr-mmat').value,
    major_matter: document.getElementById('cr-mjmat').value,
    causal_role: document.getElementById('cr-causal').value,
    equivocal_middle: document.getElementById('cr-equiv').checked,
    case_id: CURRENT_CASE_ID,
  };
  const res = await fetch('/api/critique/run', {
    method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(payload),
  });
  const d = await res.json();
  const L = UI_LANG;
  const pe = d.primary_evaluation;
  const bk = d.modal_sensitivity_225.buckets;

  let html = '';
  if (d.case_study) {
    html += `<div class="trilingual-box" style="border-color:var(--accent);">
      <strong>${d.case_study.title[L]}</strong>
      <div class="muted" style="margin-top:4px;">${d.case_study.context[L]}</div>
    </div>`;
  }

  html += `
    <div class="verdict-banner ${pe.is_productive ? 'verdict-ok' : 'verdict-bad'}">
      <span>${pe.is_productive ? (L==='tr' ? 'SÛRETEN MÜNTİC (GEÇERLİ)' : 'FORMALLY PRODUCTIVE') : (L==='tr' ? `AKÎM (${pe.fallacy_code})` : `STERILE (${pe.fallacy_code})`)}</span>
      <span>${pe.conclusion ? pe.conclusion.rendered[L] : ''}</span>
    </div>
    <div class="trilingual-box">
      <div><strong>${L==='tr'?'Suğrâ':'Minor'}:</strong> ${pe.minor.rendered[L]}</div>
      <div><strong>${L==='tr'?'Kübrâ':'Major'}:</strong> ${pe.major.rendered[L]}</div>
      <div class="ar-line">${pe.conclusion ? pe.conclusion.rendered.ar : ''}</div>
    </div>
    <div class="stat-grid">
      <div class="stat-card"><div class="stat-val">${bk.necessity_or_perpetuity}</div><div class="stat-lbl">${L==='tr'?'Zarûret / Devâm (D1/D2)':'Necessity / Perpetuity'}</div></div>
      <div class="stat-card"><div class="stat-val">${bk.actuality_fiiliyya}</div><div class="stat-lbl">${L==='tr'?'Fi‘lî Netîce':'Actuality (Fiʿliyya)'}</div></div>
      <div class="stat-card"><div class="stat-val">${bk.possibility_imkan}</div><div class="stat-lbl">${L==='tr'?'Yalnız İmkân (Mümkin)':'Mere Possibility (Imkān)'}</div></div>
      <div class="stat-card"><div class="stat-val">${bk.sterile}</div><div class="stat-lbl">${L==='tr'?'Akîm (225 İçinde)':'Sterile (of 225)'}</div></div>
    </div>
  `;

  html += `<div class="trilingual-box"><strong>${L==='tr'?'3 Mezheb Karşılaştırması':'3-School Formal Verdict'}:</strong> `;
  for (const [sname, sv] of Object.entries(d.school_verdicts)) {
    html += `<span class="badge" style="margin-right:6px;">${sname}: ${sv.is_productive ? (sv.conclusion.modality_label.code) : sv.fallacy_code}</span>`;
  }
  html += `</div>`;

  if (d.attack_vectors.length) {
    html += `<div class="trilingual-box"><strong>${L==='tr'?'Otomatik İtirâz ve Zayıflatma Vektörleri':'Automated Modal & Quantifier Attack Vectors'}:</strong>
      <table class="proof-table"><thead><tr><th>${L==='tr'?'Saldırı':'Attack'}</th><th>${L==='tr'?'Açıklama':'Explanation'}</th><th>${L==='tr'?'Yeni Hüküm':'Result'}</th></tr></thead><tbody>`;
    for (const a of d.attack_vectors) {
      html += `<tr><td><code>${a.attack_type}</code></td><td>${a[L]}</td><td><strong>${a.resulting_verdict}</strong></td></tr>`;
    }
    html += `</tbody></table></div>`;
  }

  html += `<div class="trilingual-box">
    <strong>${L==='tr'?'Mevâdd-ı Edille ve İştirâk-ı Lafz Stres Testi':'Epistemic Matter & Equivocation Stress Test'}:</strong>
    <div>• ${L==='tr'?'Normal Madde':'Clean Matter'}: <span class="badge">${d.epistemic_audit.art[L]}</span> — ${d.epistemic_audit.burhan_explanation[L]}</div>
    <div>• ${L==='tr'?'Orta Terimde İştirâk/Teşkîk Varsa':'If Middle Term Equivocal'}: <span class="badge">${d.equivocation_stress_test.art[L]}</span> — ${d.equivocation_stress_test.material_fallacies.map(f=>f[L]).join('; ')}</div>
    ${d.case_study ? `<div class="muted" style="margin-top:6px;">${d.case_study.equivocation_note[L]}</div>` : ''}
  </div>`;

  if (d.case_study) {
    html += `<div class="trilingual-box" style="border-color:var(--accent);">
      <strong>${L==='tr'?'Klasik Müveccehât Tenkid Maddeleri':'Classical Muwajjahāt Critique Points'}:</strong>
      <ul style="margin:6px 0 0 18px;">${d.case_study.modal_critique_points[L].map(pt => `<li>${pt}</li>`).join('')}</ul>
    </div>`;
  }

  if (d.modern_modal_bridge) {
    const mb = d.modern_modal_bridge;
    html += `<div class="trilingual-box" style="border-color:var(--green);">
      <strong>${L==='tr'?'7. Modern Modal ve Zamansal Mantık Köprüsü (Kripke / Prior / S5)':'7. Modern Modal & Temporal Logic Bridge (Kripke / Prior / S5)'}:</strong>
      <div>• ${L==='tr'?'Suğrâ':'Minor'}: <code>${mb.minor.formula}</code> <span class="badge">${mb.minor.kripke_frame}</span></div>
      <div>• ${L==='tr'?'Kübrâ':'Major'}: <code>${mb.major.formula}</code> <span class="badge">${mb.major.kripke_frame}</span></div>
      <div>• ${L==='tr'?'Netîce':'Conclusion'}: <code>${mb.conclusion ? mb.conclusion.formula : (L==='tr'?'Şemsiyye’de Akîm':'Sterile in Shamsiyya')}</code></div>
      <div class="muted" style="margin-top:6px;">${mb.s5_vs_shamsiyya_note[L]}</div>
      ${d.case_study && d.case_study.modern_bridge && d.case_study.modern_bridge[L] ? `<div style="margin-top:4px;"><em>${d.case_study.modern_bridge[L]}</em></div>` : ''}
    </div>`;
  }

  if (d.counter_syllogism_analysis) {
    const ca = d.counter_syllogism_analysis;
    const strongTxt = ca.strong_evaluation.conclusion ? ca.strong_evaluation.conclusion.rendered[L] : ca.strong_evaluation.fallacy_code;
    const mutlaqaTxt = ca.weakened_to_mutlaqa.conclusion ? ca.weakened_to_mutlaqa.conclusion.rendered[L] : ca.weakened_to_mutlaqa.fallacy_code;
    const partTxt = ca.weakened_to_particular.conclusion ? ca.weakened_to_particular.conclusion.rendered[L] : ca.weakened_to_particular.fallacy_code;
    html += `<div class="trilingual-box" style="border-color:var(--blue);">
      <strong>${ca.title[L]}</strong>
      <div style="margin-top:4px;">• ${L==='tr'?'Kuvvetli Hâli':'Strong Formulation'}: <code>${strongTxt}</code></div>
      <div>• ${L==='tr'?'Kübrâ Mutlaka-i Âmme Yapılırsa':'Major Weakened to Mutlaqa'}: <code>${mutlaqaTxt}</code></div>
      <div>• ${L==='tr'?'Kübrâ Cüz’î (I) Yapılırsa':'Major Weakened to Form I'}: <span style="color:var(--red);">${partTxt}</span></div>
      <div class="muted" style="margin-top:6px;">${ca.defense_note[L]}</div>
    </div>`;
  }

  box.innerHTML = html;
}

async function explainBuilderModernBridge() {
  const L = UI_LANG || 'en';
  const p = getCurrentBuilderPayload();
  const res = await fetch('/api/modern/bridge', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      figure: p.figure,
      minor_form: p.minor_form,
      minor_modality: p.minor_modality,
      major_form: p.major_form,
      major_modality: p.major_modality,
      subject: p.subject,
      middle: p.middle,
      predicate: p.predicate,
    }),
  });
  const mb = await res.json();
  document.getElementById('q-extra-output').innerHTML = `
    <div class="trilingual-box" style="margin-top:12px; border-color: var(--green);">
      <strong>${L === 'tr' ? 'Modern Modal / Zamansal Mantık Karşılığı (□ / ◇ / G / F)' : 'Modern Modal / Temporal Logic Bridge (□ / ◇ / G / F)'}:</strong>
      <div>• Minor: <code>${mb.minor.formula}</code> <span class="badge">${mb.minor.kripke_frame}</span></div>
      <div>• Major: <code>${mb.major.formula}</code> <span class="badge">${mb.major.kripke_frame}</span></div>
      <div>• Conclusion: <code>${mb.conclusion ? mb.conclusion.formula : (L === 'tr' ? 'Şemsiyye’de Akîm' : 'Sterile in Shamsiyya')}</code></div>
      <div style="margin-top:6px;">
        <span class="badge">Shamsiyya: ${mb.shamsiyya_productive}</span>
        <span class="badge">Qudamāʾ: ${mb.qudama_productive}</span>
        <span class="badge">al-Fārābī / S5: ${mb.farabi_productive}</span>
      </div>
      <div class="muted" style="margin-top:6px;">${mb.s5_vs_shamsiyya_note[L]}</div>
    </div>`;
}

async function explainBuilderMLPath() {
  const L = UI_LANG || 'en';
  const payload = getCurrentBuilderPayload();
  const res = await fetch('/api/ml/explain', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      figure: payload.figure,
      minor_form: payload.minor_form,
      minor_modality: payload.minor_modality,
      major_form: payload.major_form,
      major_modality: payload.major_modality,
    }),
  });
  const d = await res.json();
  const verdict = d.ml_predicted_productive
    ? (L === 'tr' ? 'Üretken (Müntic)' : 'Productive')
    : (L === 'tr' ? 'Akîm (Sterile)' : 'Sterile');
  const note = d.classical_comparison ? (d.classical_comparison[L] || d.classical_comparison.en || '') : '';
  let html = `
    <div class="trilingual-box" style="margin-top:12px; border-color: var(--accent);">
      <strong>${L === 'tr' ? 'ML Karar Ağacı Yolu' : 'DecisionTree Split Path'} — Şekl-${d.figure}:</strong>
      <span class="badge">${verdict} (P=${d.ml_productive_probability})</span>
      <table class="proof-table" style="margin-top:8px;">
        <thead><tr><th>Node</th><th>${L === 'tr' ? 'Karar Kuralı' : 'Split Rule'}</th></tr></thead>
        <tbody>
          ${d.path_steps.map(st => `<tr><td>#${st.node_id}</td><td>${L === 'tr' ? st.rule_tr : st.rule_en}</td></tr>`).join('')}
        </tbody>
      </table>
      ${note ? `<div class="muted" style="margin-top:6px;">${note}</div>` : ''}
    </div>`;
  document.getElementById('q-extra-output').innerHTML = html;
}

let MUNAZARA_TURNS = [];

function initMunazaraAndSearch() {
  document.getElementById('mun-sim-btn').addEventListener('click', runFullMunazara);
  document.getElementById('mun-clear-btn').addEventListener('click', () => {
    MUNAZARA_TURNS = [];
    document.getElementById('mun-transcript').innerHTML = '';
  });
  document.querySelectorAll('.mun-move-btn').forEach(btn => {
    btn.addEventListener('click', () => applyMunazaraMove(btn.dataset.move, btn.dataset.target || 'major'));
  });
  document.getElementById('src-search-btn').addEventListener('click', runCorpusSearch);
  document.getElementById('comp-gen-btn').addEventListener('click', generateCompendium);
  populateMunazaraCases();
}

async function populateMunazaraCases() {
  if (!CRITIQUE_CASES.length) {
    const res = await fetch('/api/critique/cases');
    const data = await res.json();
    CRITIQUE_CASES = data.cases || [];
    CRITIQUE_CATEGORIES = data.categories || {};
    CRITIQUE_CATEGORY_COUNTS = data.category_counts || {};
  }
  const sel = document.getElementById('mun-case');
  if (!sel) return;
  const L = UI_LANG || 'en';
  const prev = sel.value || 'nasafi_ruyatullah';
  const catOrder = Object.keys(CRITIQUE_CATEGORIES).length ? Object.keys(CRITIQUE_CATEGORIES) : ['kalam', 'falsafa', 'modern_analytic', 'modern_science_ai'];
  let html = '';
  for (const ck of catOrder) {
    const group = CRITIQUE_CASES.filter(c => (c.category || 'kalam') === ck);
    if (!group.length) continue;
    const glabel = CRITIQUE_CATEGORIES[ck] ? CRITIQUE_CATEGORIES[ck][L] : ck;
    html += `<optgroup label="${glabel}">` + group.map(c => `<option value="${c.id}">${c.title[L]}</option>`).join('') + `</optgroup>`;
  }
  sel.innerHTML = html || CRITIQUE_CASES.map(c => `<option value="${c.id}">${c.title[L]}</option>`).join('');
  if (CRITIQUE_CASES.some(c => c.id === prev)) sel.value = prev;
}

function renderMunazaraTurns(headerHtml = '') {
  const L = UI_LANG || 'en';
  const box = document.getElementById('mun-transcript');
  let html = headerHtml;
  for (const t of MUNAZARA_TURNS) {
    const color = t.speaker.includes('Mu') ? 'var(--accent)' : (t.speaker.includes('Hakem') ? 'var(--green)' : 'var(--red)');
    html += `
      <div class="trilingual-box" style="margin-top:8px; border-left: 4px solid ${color};">
        <div><strong>#${t.turn_number} [${t.speaker}]</strong> · ${L === 'tr' ? t.title_tr : t.title_en} <span class="muted">(${t.title_ar})</span></div>
        <div style="margin-top:4px;">${L === 'tr' ? t.body_tr : t.body_en}</div>
      </div>`;
  }
  box.innerHTML = html || '—';
}

async function runFullMunazara() {
  const caseId = document.getElementById('mun-case').value || 'nasafi_ruyatullah';
  const res = await fetch('/api/munazara/simulate', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ case_id: caseId }),
  });
  const d = await res.json();
  const L = UI_LANG || 'en';
  MUNAZARA_TURNS = d.turns || [];
  const verdictCls = d.verdict === 'IFHAM' ? 'verdict-ok' : 'verdict-bad';
  const hdr = `
    <div class="verdict-banner ${verdictCls}">
      <span>${L === 'tr' ? d.title_tr : d.title_en}</span>
      <span>${L === 'tr' ? d.verdict_tr : d.verdict_en}</span>
    </div>`;
  renderMunazaraTurns(hdr);
}

async function applyMunazaraMove(move, target) {
  const caseId = document.getElementById('mun-case').value || 'nasafi_ruyatullah';
  const nextNo = MUNAZARA_TURNS.length + 1;
  const res = await fetch('/api/munazara/move', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ case_id: caseId, move, target, turn_number: nextNo }),
  });
  const d = await res.json();
  if (d.turn) MUNAZARA_TURNS.push(d.turn);
  renderMunazaraTurns();
}

async function runCorpusSearch() {
  const q = document.getElementById('src-query').value.trim();
  const book = document.getElementById('src-book').value;
  if (q.length < 2) return;
  const res = await fetch(`/api/corpus/search?q=${encodeURIComponent(q)}&book_id=${encodeURIComponent(book)}&max_hits=8`);
  const d = await res.json();
  const box = document.getElementById('src-results');
  if (!d.hits || !d.hits.length) {
    box.innerHTML = `<div class="muted">No hits found for "${q}" in ${book}.</div>`;
    return;
  }
  box.innerHTML = `<h3>Source Hits (${d.count})</h3>` + d.hits.map(h => `
    <div class="trilingual-box" style="margin-top:8px;">
      <div><strong>${h.book_title}</strong> — ${h.page ? `<span class="badge">s. ${h.page}</span>` : ''} ${statusTag(h.status, h.status_label)}</div>
      <div style="margin-top:4px; font-size:0.9rem;">${h.excerpt}</div>
    </div>`).join('');
}

async function generateCompendium() {
  const st = document.getElementById('comp-status');
  st.textContent = 'Generating compendium...';
  const res = await fetch('/api/export/compendium');
  const d = await res.json();
  st.textContent = `Generated ${d.lines} lines (${d.chars} chars) -> ${d.path}`;
}

async function runIftiradFromBuilder() {
  const L = UI_LANG || 'en';
  const p = getCurrentBuilderPayload();
  const res = await fetch('/api/classical/iftirad', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(p),
  });
  const d = await res.json();
  const box = document.getElementById('q-extra-output');
  if (!d.applicable) {
    box.innerHTML = `<div class="trilingual-box" style="margin-top:12px; border-color:var(--red);">
      <strong>${L === 'tr' ? 'Burhân-ı İftirâz (Ecthesis)' : 'Burhān al-Iftirāḍ'}</strong>: ${L === 'tr' ? d.reason_tr : d.reason_en}
    </div>`;
    return;
  }
  box.innerHTML = `<div class="trilingual-box" style="margin-top:12px; border-color:var(--green);">
    <strong>${L === 'tr' ? 'Burhân-ı İftirâz İspatı' : 'Burhān al-Iftirāḍ (Ecthesis Proof)'} (${d.mood})</strong>
    <ul style="margin:6px 0 0 18px;">${d.steps.map(s => `<li><code>${s.rule}</code>: ${s[L]}</li>`).join('')}</ul>
    <div class="muted" style="margin-top:6px;">${d.citation}</div>
  </div>`;
}

let CLASSICAL_TAX_LOADED = false;

function initClassicalLab() {
  document.getElementById('mad-run-btn').addEventListener('click', runMadulaLab);
  document.getElementById('sha-run-btn').addEventListener('click', runShartiAlgebraLab);
  document.getElementById('daw-run-btn').addEventListener('click', runDawaranLab);

  const mugBtn = document.getElementById('mug-diagnose-btn');
  if (mugBtn) {
    mugBtn.addEventListener('click', () => {
      runMugalataTextScan(document.getElementById('mug-text').value, 'mug-result');
    });
  }
  const catBtn = document.getElementById('mug-catalog-btn');
  if (catBtn) {
    catBtn.addEventListener('click', loadMugalataCatalog);
  }
  const glSearch = document.getElementById('gl-search');
  const glCat = document.getElementById('gl-cat');
  if (glSearch && glCat) {
    glSearch.addEventListener('input', loadGlossary);
    glCat.addEventListener('change', loadGlossary);
  }
}

async function runMugalataTextScan(text, targetId) {
  const isTr = UI_LANG === 'tr';
  const res = await fetch('/api/mugalata/diagnose', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ text, school: document.getElementById('q-school').value }),
  });
  const d = await res.json();
  const el = document.getElementById(targetId);
  if (!res.ok) {
    el.innerHTML = `<span style="color:var(--red);">${d.detail}</span>`;
    return;
  }
  let html = `<div style="font-weight:700;color:${d.has_fallacy ? 'var(--red)' : 'var(--green)'};">${isTr ? d.verdict_tr : d.verdict_en}</div>`;
  if (d.findings && d.findings.length) {
    html += `<div style="margin-top:8px;display:flex;flex-direction:column;gap:8px;">`;
    for (const f of d.findings) {
      html += `
        <div class="citation-box" style="border-left:3px solid ${f.severity === 'advisory' ? 'var(--accent)' : 'var(--red)'};">
          <div><strong>[${f.code}] ${isTr ? f.title_tr : f.title_en}</strong> <span class="badge">${f.family} · ${f.severity}</span></div>
          <div class="ar-line">${f.title_ar}</div>
          <div style="margin-top:4px;">${isTr ? f.detail_tr : f.detail_en}</div>
          <div class="muted" style="margin-top:4px;"><strong>${isTr ? 'Çâre / Islâh' : 'Remedy'}:</strong> ${isTr ? f.remedy_tr : f.remedy_en} (${f.source})</div>
        </div>`;
    }
    html += `</div>`;
  }
  el.innerHTML = html;
}

async function loadMugalataCatalog() {
  const isTr = UI_LANG === 'tr';
  const res = await fetch('/api/mugalata/catalog');
  const d = await res.json();
  document.getElementById('mug-result').innerHTML = `
    <div><strong>${isTr ? 'Klasik Mugâlata Kataloğu' : 'Classical Fallacy Catalog'} (${d.count})</strong></div>
    <div style="margin-top:8px;max-height:360px;overflow-y:auto;display:flex;flex-direction:column;gap:6px;">
      ${d.items.map(x => `
        <div class="citation-box">
          <div><strong>${isTr ? x.tr : x.en}</strong> <span class="badge">${x.family}</span></div>
          <div class="ar-line">${x.ar}</div>
          <div style="margin-top:4px;">${isTr ? x.desc_tr : x.desc_en}</div>
          <div class="muted" style="margin-top:3px;"><em>${isTr ? x.example_tr : x.example_en}</em></div>
        </div>
      `).join('')}
    </div>`;
}

async function loadGlossary() {
  const isTr = UI_LANG === 'tr';
  const q = document.getElementById('gl-search')?.value || '';
  const cat = document.getElementById('gl-cat')?.value || 'all';
  const res = await fetch(`/api/glossary?q=${encodeURIComponent(q)}&category=${encodeURIComponent(cat)}`);
  const d = await res.json();
  const el = document.getElementById('gl-list');
  if (!el) return;
  if (!d.items.length) {
    el.innerHTML = `<div class="muted">${isTr ? 'Eşleşen terim bulunamadı.' : 'No matching glossary entries.'}</div>`;
    return;
  }
  el.innerHTML = d.items.map(item => `
    <div class="citation-box">
      <div style="display:flex;justify-content:space-between;gap:8px;align-items:center;">
        <strong>${item.tr} · ${item.en}</strong>
        <span class="badge">${item.category}</span>
      </div>
      <div class="ar-line">${item.ar}</div>
      <div style="margin-top:4px;">${isTr ? item.definition_tr : item.definition_en}</div>
      <div class="muted" style="margin-top:3px;">${item.source}</div>
    </div>
  `).join('');
}

let ZABT_LOADED = false;
let ZABT_PATH = [];

function initZabtLab() {
  const schoolSel = document.getElementById('zb-fig-school');
  const modSel = document.getElementById('zb-fig-mod');
  if (schoolSel && META) {
    schoolSel.innerHTML = META.schools.map(s => `<option value="${s.id}">${s.label}</option>`).join('');
  }
  if (modSel && META) {
    modSel.innerHTML = META.core_modalities.map(({ id: mid }) => {
      const m = META.all_modalities[mid];
      return `<option value="${mid}">${m.label.code} — ${m.label.tr}</option>`;
    }).join('');
  }
  const treeSel = document.getElementById('zb-tree-select');
  if (treeSel) {
    treeSel.addEventListener('change', () => {
      ZABT_PATH = [];
      renderZabtTree(treeSel.value);
      stepZabtWizard(treeSel.value, []);
    });
  }
  document.getElementById('zb-wizard-reset')?.addEventListener('click', () => {
    ZABT_PATH = [];
    const tid = document.getElementById('zb-tree-select')?.value || 'muwajjahat_15';
    stepZabtWizard(tid, []);
  });
  document.getElementById('zb-fig-run')?.addEventListener('click', runZabtFigureTable);
}

async function loadZabtInitial() {
  if (ZABT_LOADED) return;
  ZABT_LOADED = true;
  const isTr = UI_LANG === 'tr';
  const res = await fetch('/api/zabt/trees');
  const d = await res.json();
  const sel = document.getElementById('zb-tree-select');
  if (sel) {
    sel.innerHTML = d.trees.map(t => `<option value="${t.id}">${isTr ? t.title_tr : t.title_en} (${t.expected_leaves})</option>`).join('');
    const firstId = d.trees[0]?.id || 'muwajjahat_15';
    await Promise.all([
      renderZabtTree(firstId),
      stepZabtWizard(firstId, []),
      loadZabtModalityMatrix(),
      runZabtFigureTable(),
    ]);
  }
}

async function renderZabtTree(treeId) {
  const isTr = UI_LANG === 'tr';
  const res = await fetch(`/api/zabt/tree/${encodeURIComponent(treeId)}`);
  const t = await res.json();
  const val = t.validation;
  document.getElementById('zb-meta').textContent = `${val.actual_leaves}/${val.expected_leaves} ${isTr ? 'Uç · Hasr Tam' : 'Leaves · Exhaustive'}`;
  document.getElementById('zb-tree-desc').textContent = `${isTr ? t.summary_tr : t.summary_en} (${t.source})`;

  const renderNode = (node) => {
    const lbl = isTr ? node.label_tr : node.label_en;
    if (node.is_leaf) {
      return `<li><span class="badge" style="background:rgba(46,204,113,0.18);color:var(--green);">${node.leaf_code}</span> <strong>${lbl}</strong> <span class="muted">(${node.label_ar})</span><br><span class="muted">${isTr ? node.leaf_desc_tr : node.leaf_desc_en} — <em>${isTr ? node.example_tr : node.example_en}</em></span></li>`;
    }
    const q = isTr ? node.question_tr : node.question_en;
    return `<li><strong>${lbl}</strong> <span class="muted">(${node.label_ar})</span>${q ? `<div class="muted" style="font-size:0.82rem;">↳ ${q}</div>` : ''}<ul style="margin:4px 0 6px 18px;">${node.children.map(renderNode).join('')}</ul></li>`;
  };
  document.getElementById('zb-tree-view').innerHTML = `<ul style="margin:0 0 0 16px;">${renderNode(t.root)}</ul>`;
}

async function stepZabtWizard(treeId, path) {
  ZABT_PATH = [...path];
  const isTr = UI_LANG === 'tr';
  const res = await fetch('/api/zabt/classify', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ tree_id: treeId, path: ZABT_PATH }),
  });
  const d = await res.json();
  const crumbs = d.breadcrumbs.map(b => `<span class="badge">${isTr ? b.label_tr : b.label_en}</span>`).join(' → ');
  if (d.is_leaf && d.result) {
    const r = d.result;
    document.getElementById('zb-wizard-box').innerHTML = `
      <div style="margin-bottom:8px;">${crumbs}</div>
      <div class="verdict-banner verdict-ok"><span>${r.leaf_code}</span><span>${isTr ? r.label_tr : r.label_en}</span></div>
      <div class="ar-line">${r.label_ar}</div>
      <div style="margin-top:6px;">${isTr ? r.leaf_desc_tr : r.leaf_desc_en}</div>
      <div class="muted" style="margin-top:4px;"><strong>${isTr ? 'Örnek' : 'Example'}:</strong> ${isTr ? r.example_tr : r.example_en}</div>`;
    return;
  }
  const cur = d.current_node;
  document.getElementById('zb-wizard-box').innerHTML = `
    <div style="margin-bottom:8px;">${crumbs}</div>
    <div><strong>${isTr ? cur.question_tr : cur.question_en}</strong></div>
    <div class="ar-line">${cur.question_ar}</div>
    <div style="margin-top:10px;display:flex;flex-direction:column;gap:6px;">
      ${d.next_options.map(o => `<button class="repair-btn zb-opt" data-oid="${o.id}" style="text-align:left;">${isTr ? o.label_tr : o.label_en} <span class="muted">(${o.label_ar})</span></button>`).join('')}
    </div>`;
  document.querySelectorAll('.zb-opt').forEach(btn => {
    btn.addEventListener('click', () => {
      stepZabtWizard(treeId, [...ZABT_PATH, btn.dataset.oid]);
    });
  });
}

async function loadZabtModalityMatrix() {
  const isTr = UI_LANG === 'tr';
  const res = await fetch('/api/zabt/muwajjahat-matrix');
  const d = await res.json();
  document.getElementById('zb-mod-matrix').innerHTML = `
    <div class="muted" style="margin-bottom:6px;">${isTr ? 'Çakışmasız Koordinat' : 'Unique Coordinates'}: <strong>${d.unique_coordinate_count}/${d.total_modalities}</strong> (${d.basita_count} Basîte + ${d.murakkaba_count} Mürekkebe)</div>
    <table class="proof-table">
      <thead><tr><th>#</th><th>Kod</th><th>${isTr ? 'Cihet' : 'Modality'}</th><th>Nev‘</th><th>Kuvvet</th><th>Süre/Vasıf</th><th>Kayıt</th></tr></thead>
      <tbody>
        ${d.rows.map(r => `<tr><td>${r.index}</td><td><code>${r.code}</code></td><td>${isTr ? r.tr : r.en}</td><td>${r.kind}</td><td>${r.base_force}</td><td>${r.temporal_scope}</td><td>${r.restriction}</td></tr>`).join('')}
      </tbody>
    </table>`;
}

async function runZabtFigureTable() {
  const isTr = UI_LANG === 'tr';
  const fig = document.getElementById('zb-fig')?.value || '1';
  const school = document.getElementById('zb-fig-school')?.value || 'shamsiyya_gelenbevi';
  const modality = document.getElementById('zb-fig-mod')?.value || 'daruriyya_mutlaqa';
  const res = await fetch(`/api/zabt/figure/${fig}?school=${encodeURIComponent(school)}&modality=${encodeURIComponent(modality)}`);
  const d = await res.json();
  document.getElementById('zb-fig-summary').textContent = `${d.rule_summary[isTr ? 'tr' : 'en']} → ${d.productive_count}/16 ${isTr ? 'Müntic' : 'Productive'}`;
  document.getElementById('zb-fig-table').innerHTML = `
    <table class="proof-table">
      <thead><tr><th>Darb</th><th>${isTr ? 'Hüküm' : 'Status'}</th><th>${isTr ? 'Netîce / Fesâd' : 'Conclusion / Defect'}</th><th>${isTr ? 'İzah' : 'Reason'}</th></tr></thead>
      <tbody>
        ${d.rows.map(r => `<tr>
          <td><code>${r.mood}</code></td>
          <td style="color:${r.is_productive ? 'var(--green)' : 'var(--red)'};font-weight:700;">${r.is_productive ? (isTr ? 'MÜNTİC' : 'PROD') : (isTr ? 'AKÎM' : 'STERILE')}</td>
          <td>${r.is_productive ? `${r.conclusion_form}:${r.conclusion_modality}` : (r.fallacy_code || '-')}</td>
          <td>${isTr ? r.reason_tr : r.reason_en}</td>
        </tr>`).join('')}
      </tbody>
    </table>`;
}

let SAHAIF_LOADED = false;

function initSahaifLab() {
  if (META) {
    const modOpts = META.core_modalities.map(({ id: mid }) => {
      const m = META.all_modalities[mid];
      return `<option value="${mid}">${m.label.code} — ${m.label.tr}</option>`;
    }).join('');
    ['rs-cm', 'rs-dm'].forEach(id => {
      const el = document.getElementById(id);
      if (el) el.innerHTML = modOpts;
    });
  }
  document.getElementById('sh-causal-btn')?.addEventListener('click', runSahaifCausalAudit);
  document.getElementById('sh-tarjih-btn')?.addEventListener('click', runSahaifTarjih);
  document.getElementById('sh-ont-btn')?.addEventListener('click', runSahaifOntology);
  document.getElementById('rs-takrib-btn')?.addEventListener('click', runRisalelerTakrib);
  document.getElementById('rs-sq-btn')?.addEventListener('click', runRisalelerSquare);
}

async function loadSahaifInitial() {
  if (SAHAIF_LOADED) return;
  SAHAIF_LOADED = true;
  await Promise.all([
    loadSahaifTaxonomy(),
    runSahaifCausalAudit(),
    runRisalelerSquare(),
  ]);
}

async function loadSahaifTaxonomy() {
  const isTr = UI_LANG === 'tr';
  const res = await fetch('/api/sahaif/taxonomy');
  const d = await res.json();
  const el = document.getElementById('sh-tax-box');
  if (el) {
    el.innerHTML = d.items.map(s => `
      <div class="citation-box">
        <strong>${isTr ? s.tr : s.en}</strong> <span class="badge">s. ${s.pages}</span>
        <div class="ar-line">${s.ar}</div>
      </div>`).join('');
  }
}

async function runSahaifCausalAudit() {
  const isTr = UI_LANG === 'tr';
  const lines = (document.getElementById('sh-edges')?.value || '').split(/\r?\n/).map(s => s.trim()).filter(Boolean);
  const edges = [];
  for (const ln of lines) {
    const pts = ln.split(/->|→/).map(s => s.trim()).filter(Boolean);
    if (pts.length === 2) edges.push(pts);
  }
  const infinite_chain = !!document.getElementById('sh-inf')?.checked;
  const res = await fetch('/api/sahaif/causal-audit', {
    method: 'POST', headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ edges, infinite_chain }),
  });
  const d = await res.json();
  document.getElementById('sh-causal-out').innerHTML = `
    <div style="font-weight:700;color:${d.is_coherent ? 'var(--green)' : 'var(--red)'};">
      ${d.is_coherent ? (isTr ? 'SÂLİM SİLSİLE (Vâcib Kök Mevcut)' : 'COHERENT CAUSAL DAG') : (isTr ? 'FÂSİD SİLSİLE (Devr / Teselsül)' : 'DEFECTIVE CAUSAL STRUCTURE')}
    </div>
    <div class="muted">${isTr ? 'Kök Nedenler (Mebde)' : 'Uncaused Roots'}: ${d.root_causes.join(', ') || '-'}</div>
    ${d.defects.map(df => `<div style="margin-top:6px;"><strong>[${df.code}]</strong> ${isTr ? df.tr : df.en}<div class="ar-line">${df.ar}</div></div>`).join('')}`;
}

async function runSahaifTarjih() {
  const isTr = UI_LANG === 'tr';
  const res = await fetch('/api/sahaif/tarjih', {
    method: 'POST', headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      alternatives: ['Varlık', 'Yokluk'],
      preponderator: document.getElementById('sh-tarjih-prep')?.value || null,
      voluntary_agent: !!document.getElementById('sh-tarjih-vol')?.checked,
    }),
  });
  const d = await res.json();
  document.getElementById('sh-tarjih-out').innerHTML = `
    <div style="font-weight:700;color:${d.valid ? 'var(--green)' : 'var(--red)'};">${d.verdict_code}</div>
    <div>${isTr ? d.tr : d.en}</div>`;
}

async function runSahaifOntology() {
  const isTr = UI_LANG === 'tr';
  const res = await fetch('/api/sahaif/ontology', {
    method: 'POST', headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      exists_externally: !!document.getElementById('sh-ext')?.checked,
      positive_conceptual_attribute: !!document.getElementById('sh-pos')?.checked,
      mental_only: !!document.getElementById('sh-ment')?.checked,
      intermediary_hal: !!document.getElementById('sh-hal')?.checked,
    }),
  });
  const d = await res.json();
  document.getElementById('sh-ont-out').innerHTML = `
    <div><span class="badge">${d.category}</span></div>
    <div style="margin-top:4px;">${isTr ? d.tr : d.en}</div>
    <div class="ar-line">${d.ar}</div>`;
}

async function runRisalelerTakrib() {
  const isTr = UI_LANG === 'tr';
  const res = await fetch('/api/risaleler/takrib', {
    method: 'POST', headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      claimed_form: document.getElementById('rs-cf')?.value || 'A',
      claimed_modality: document.getElementById('rs-cm')?.value || 'daruriyya_mutlaqa',
      derived_form: document.getElementById('rs-df')?.value || 'A',
      derived_modality: document.getElementById('rs-dm')?.value || 'daruriyya_mutlaqa',
      move: document.getElementById('rs-move')?.value || 'men',
      has_sened: !!document.getElementById('rs-sened')?.checked,
      attacks_before_proof: !!document.getElementById('rs-gasp')?.checked,
    }),
  });
  const d = await res.json();
  document.getElementById('rs-takrib-out').innerHTML = `
    <div style="font-weight:700;color:${d.takrib_valid ? 'var(--green)' : 'var(--red)'};">
      Takrîb: ${d.takrib_valid ? (isTr ? 'TÂM (Müstelzim)' : 'VALID') : (isTr ? 'NÂKIS / FÂSİD' : 'INCOMPLETE')}
    </div>
    <div style="margin-top:4px;">${isTr ? d.move_guidance.tr : d.move_guidance.en}</div>
    ${d.issues.map(i => `<div style="color:var(--red);margin-top:4px;">• [${i.code}] ${isTr ? i.tr : i.en}</div>`).join('')}`;
}

async function runRisalelerSquare() {
  const isTr = UI_LANG === 'tr';
  const fa = document.getElementById('rs-sq-a')?.value || 'A';
  const fb = document.getElementById('rs-sq-b')?.value || 'O';
  const res = await fetch(`/api/risaleler/square?form_a=${encodeURIComponent(fa)}&form_b=${encodeURIComponent(fb)}`);
  const d = await res.json();
  document.getElementById('rs-sq-out').innerHTML = `
    <div><strong>${d.form_a} ↔ ${d.form_b}:</strong> <span class="badge">${d.code}</span></div>
    <div style="margin-top:4px;">${isTr ? d.tr : d.en}</div>`;
}

async function loadClassicalTaxonomies() {
  if (CLASSICAL_TAX_LOADED) return;
  const res = await fetch('/api/classical/imkan-taxonomy');
  const d = await res.json();
  const L = UI_LANG || 'en';
  CLASSICAL_TAX_LOADED = true;
  document.getElementById('cls-imkan-table').innerHTML = `
    <table class="proof-table">
      <thead><tr><th>${L==='tr'?'İmkân Nev‘i':'Imkān'}</th><th>Symbolic</th><th>${L==='tr'?'Tanım':'Definition'}</th></tr></thead>
      <tbody>
        ${d.imkan_kinds.map(k => `<tr><td><strong>${k[L]}</strong><br><span class="muted">${k.ar}</span></td><td><code>${k.symbolic}</code></td><td>${L==='tr'?k.definition_tr:k.definition_en}</td></tr>`).join('')}
      </tbody>
    </table>`;
}

async function runMadulaLab() {
  const L = UI_LANG || 'en';
  const mode = document.getElementById('mad-aff').value;
  const [affStr, status] = mode.split('_');
  const res = await fetch('/api/classical/madula', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      subject: document.getElementById('mad-s').value || 'Ankâ',
      predicate: document.getElementById('mad-p').value || 'Basîr',
      affirmative: affStr === 'true',
      predicate_status: status === 'madul' ? 'madul' : 'muhassal',
      existence_reading: document.getElementById('mad-dom').value,
      subject_exists: document.getElementById('mad-exists').checked,
      subject_has_pred: document.getElementById('mad-hasp').checked,
      compare_predicate_status: status === 'madul' ? 'muhassal' : 'madul',
      compare_affirmative: affStr !== 'true',
    }),
  });
  const d = await res.json();
  document.getElementById('mad-out').innerHTML = `
    <div><strong>${d.proposition.rendered[L]}</strong> → <span class="badge">${d.truth_value ? 'TRUE / SÂDIK' : 'FALSE / KÂZİB'}</span></div>
    <div style="margin-top:4px;">${d.reason[L]}</div>
    ${d.pair_analysis ? `<div style="margin-top:6px;"><strong>${L==='tr'?'Karşılaştırma':'Square Relation'} (${d.pair_analysis.relation}):</strong> ${d.pair_analysis.description[L]}</div>` : ''}
    <div class="muted" style="margin-top:4px;">${d.citation}</div>`;
}

async function runShartiAlgebraLab() {
  const L = UI_LANG || 'en';
  const kind = document.getElementById('sha-kind').value;
  const res = await fetch('/api/classical/sharti-algebra', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ kind }),
  });
  const d = await res.json();
  document.getElementById('sha-out').innerHTML = `
    <div><strong>${d.rule[L]}</strong></div>
    <table class="proof-table" style="margin-top:8px;">
      <thead><tr><th>P</th><th>Q</th><th>Truth</th></tr></thead>
      <tbody>${d.truth_table.map(r => `<tr><td>${r.P}</td><td>${r.Q}</td><td><strong>${r.truth}</strong></td></tr>`).join('')}</tbody>
    </table>
    <ul style="margin:6px 0 0 18px;">${d.entailments.map(e => `<li><code>${e.expr}</code> — ${e.note_tr}</li>`).join('')}</ul>`;
}

async function runDawaranLab() {
  const L = UI_LANG || 'en';
  const res = await fetch('/api/classical/dawaran', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      target: 'galiyan',
      observations: [
        { hararet: true, ates: true, gece: false, galiyan: true },
        { hararet: true, ates: true, gece: true, galiyan: true },
        { hararet: false, ates: false, gece: true, galiyan: false },
        { hararet: false, ates: false, gece: false, galiyan: false },
      ],
    }),
  });
  const d = await res.json();
  document.getElementById('daw-out').innerHTML = `
    <div><strong>${d.summary[L]}</strong></div>
    <table class="proof-table" style="margin-top:8px;">
      <thead><tr><th>Candidate</th><th>Score</th><th>Dawarān Tāmm</th></tr></thead>
      <tbody>${d.candidates.map(c => `<tr><td>${c.candidate}</td><td>${c.concomitance_score}</td><td><strong>${c.is_dawaran_tamm}</strong></td></tr>`).join('')}</tbody>
    </table>`;
}

async function runVennFromBuilder() {
  const isTr = UI_LANG === 'tr';
  const res = await fetch('/api/diagram/venn', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(getCurrentBuilderPayload()),
  });
  const d = await res.json();
  document.getElementById('q-extra-output').innerHTML = `
    <div class="trilingual-box" style="margin-top:12px;border-color:var(--accent);">
      <div><strong>${isTr ? '3-Daire Venn/Euler Diyagramı & 8 Bölge (Oktant) Denetimi' : '3-Circle Venn/Euler Diagram & 8-Octant Audit'}</strong></div>
      <div style="margin-top:8px;text-align:center;">${d.svg}</div>
      <div class="muted" style="margin-top:6px;">${isTr ? 'Taralı (Boş) Bölgeler' : 'Eliminated Regions'}: <code>${d.eliminated_octants.join(', ') || '-'}</code></div>
    </div>`;
}

let VAHDET_PRESETS_CACHE = [];

async function initVahdetAndTahlil() {
  const vhSel = document.getElementById('vh-preset');
  if (vhSel) {
    const res = await fetch('/api/vahdet/presets');
    const d = await res.json();
    VAHDET_PRESETS_CACHE = d.presets || [];
    vhSel.innerHTML = VAHDET_PRESETS_CACHE.map(p => `<option value="${p.id}">${UI_LANG === 'tr' ? p.title_tr : p.title_en}</option>`).join('');
    const fillPreset = () => {
      const pr = VAHDET_PRESETS_CACHE.find(x => x.id === vhSel.value) || VAHDET_PRESETS_CACHE[0];
      if (!pr) return;
      document.getElementById('vh-t1').value = pr.p1.text_tr;
      document.getElementById('vh-time1').value = pr.p1.time;
      document.getElementById('vh-place1').value = pr.p1.place;
      document.getElementById('vh-pot1').value = pr.p1.potency_act;
      document.getElementById('vh-cond1').value = pr.p1.condition;
      document.getElementById('vh-part1').value = pr.p1.whole_part;
      document.getElementById('vh-rel1').value = pr.p1.relation;
      document.getElementById('vh-t2').value = pr.p2.text_tr;
      document.getElementById('vh-time2').value = pr.p2.time;
      document.getElementById('vh-place2').value = pr.p2.place;
      document.getElementById('vh-pot2').value = pr.p2.potency_act;
      document.getElementById('vh-cond2').value = pr.p2.condition;
      document.getElementById('vh-part2').value = pr.p2.whole_part;
      document.getElementById('vh-rel2').value = pr.p2.relation;
    };
    vhSel.addEventListener('change', fillPreset);
    fillPreset();
    document.getElementById('vh-run-btn')?.addEventListener('click', runVahdetAudit);
  }
  document.getElementById('th-run-btn')?.addEventListener('click', runTahlilSynth);
}

async function runVahdetAudit() {
  const isTr = UI_LANG === 'tr';
  const vhSel = document.getElementById('vh-preset');
  const pr = VAHDET_PRESETS_CACHE.find(x => x.id === vhSel?.value) || {
    p1: { affirmative: true, quantity: 'universal', subject: 'S', predicate: 'P' },
    p2: { affirmative: false, quantity: 'particular', subject: 'S', predicate: 'P' },
  };
  const p1 = {
    ...pr.p1,
    time: document.getElementById('vh-time1').value,
    place: document.getElementById('vh-place1').value,
    potency_act: document.getElementById('vh-pot1').value,
    condition: document.getElementById('vh-cond1').value,
    whole_part: document.getElementById('vh-part1').value,
    relation: document.getElementById('vh-rel1').value,
  };
  const p2 = {
    ...pr.p2,
    time: document.getElementById('vh-time2').value,
    place: document.getElementById('vh-place2').value,
    potency_act: document.getElementById('vh-pot2').value,
    condition: document.getElementById('vh-cond2').value,
    whole_part: document.getElementById('vh-part2').value,
    relation: document.getElementById('vh-rel2').value,
  };
  const res = await fetch('/api/vahdet/audit', {
    method: 'POST', headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ p1, p2 }),
  });
  const d = await res.json();
  document.getElementById('vh-out').innerHTML = `
    <div style="font-weight:700;color:${d.is_true_contradiction ? 'var(--green)' : 'var(--red)'};">
      ${isTr ? d.verdict_tr : d.verdict_en} (${d.preserved_unity_count}/8)
    </div>
    <div class="ar-line">${d.verdict_ar}</div>
    ${d.violated_unities.map(v => `<div class="muted" style="margin-top:4px;">• <strong>${isTr ? v.tr : v.en}:</strong> "${v.val_1}" ≠ "${v.val_2}"</div>`).join('')}`;
}

async function runTahlilSynth() {
  const isTr = UI_LANG === 'tr';
  const payload = {
    subject: document.getElementById('th-s')?.value || 'Âlem',
    predicate: document.getElementById('th-p')?.value || 'Hâdis',
    middle: document.getElementById('th-m')?.value || 'Mütegayyir',
    target_form: document.getElementById('th-f')?.value || 'A',
    target_modality: document.getElementById('th-mod')?.value || 'daruriyya_mutlaqa',
    school: document.getElementById('q-school')?.value || 'shamsiyya_gelenbevi',
    exact_modality: !!document.getElementById('th-exact')?.checked,
    max_results: 12,
  };
  const res = await fetch('/api/tahlil/synthesize', {
    method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload),
  });
  const d = await res.json();
  document.getElementById('th-out').innerHTML = `
    <div><strong>${isTr ? 'Hedef Netîce' : 'Target'}:</strong> ${isTr ? d.target.rendered.tr : d.target.rendered.en} · <strong>${d.total_matching}</strong> ${isTr ? 'geçerli kıyâs bulundu' : 'matching moods'}</div>
    <div class="muted" style="margin:4px 0;">F1:${d.by_figure_counts['1']} | F2:${d.by_figure_counts['2']} | F3:${d.by_figure_counts['3']} | F4:${d.by_figure_counts['4']}</div>
    ${d.impossibility_notes.map(n => `<div class="muted">ℹ ${isTr ? n.tr : n.en}</div>`).join('')}
    <table class="proof-table" style="margin-top:8px;">
      <thead><tr><th>Şekl</th><th>Darb</th><th>Suğrâ</th><th>Kübrâ</th><th>Netîce</th><th></th></tr></thead>
      <tbody>
        ${d.solutions.map((s, i) => `<tr><td>${s.figure}</td><td><code>${s.mood_name}</code></td><td>${isTr ? s.minor.rendered.tr : s.minor.rendered.en}</td><td>${isTr ? s.major.rendered.tr : s.major.rendered.en}</td><td>${isTr ? s.conclusion.rendered.tr : s.conclusion.rendered.en}</td><td><button class="repair-btn th-open-btn" data-idx="${i}">${isTr ? 'Aç →' : 'Open →'}</button></td></tr>`).join('')}
      </tbody>
    </table>`;
  document.querySelectorAll('.th-open-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      const s = d.solutions[parseInt(btn.dataset.idx, 10)];
      if (!s) return;
      loadIntoQiyasBuilder({
        school: payload.school,
        figure: s.figure,
        minor_form: s.minor.form,
        minor_modality: s.minor.modality,
        major_form: s.major.form,
        major_modality: s.major.modality,
        subject: payload.subject,
        middle: payload.middle,
        predicate: payload.predicate,
      });
    });
  });
}

async function runReduceAndSchools() {
  const isTr = UI_LANG === 'tr';
  const payload = getCurrentBuilderPayload();
  const res = await fetch('/api/proof/reduce', {
    method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload),
  });
  const d = await res.json();
  const red = d.reduction;
  const comp = d.school_comparison;

  const schoolRows = ['shamsiyya_gelenbevi', 'qudama', 'farabi_imkan'].map(sk => {
    const sv = comp.verdicts[sk];
    const lbl = isTr ? sv.school_label.tr : sv.school_label.en;
    const status = sv.is_productive
      ? `<span style="color:var(--green);font-weight:700;">${isTr ? 'MÜNTİC' : 'PRODUCTIVE'}</span>`
      : `<span style="color:var(--red);font-weight:700;">${isTr ? 'AKÎM' : 'STERILE'} (${sv.fallacy_code})</span>`;
    const cstr = sv.conclusion_rendered ? (isTr ? sv.conclusion_rendered.tr : sv.conclusion_rendered.en) : (isTr ? sv.failure_reason.tr : sv.failure_reason.en);
    return `<tr><td>${lbl}</td><td>${status}</td><td><code>${sv.proof_method}</code></td><td>${cstr}</td></tr>`;
  }).join('');

  let routesHtml = '';
  if (!red.is_productive) {
    routesHtml = `<div class="muted">${isTr ? red.failure_reason.tr : red.failure_reason.en}</div>`;
  } else {
    const dc = red.direct_conversion || {};
    const kh = red.khulf || {};
    const ift = red.iftirad || {};
    routesHtml = `
      <div style="margin-top:8px;">
        <strong>1. ${isTr ? 'Doğrudan Aks-i Müstevî & Tertîb' : 'Direct Conversion'}:</strong>
        ${dc.applicable
          ? `<span style="color:var(--green);">✓ ${isTr ? dc.label.tr : dc.label.en}</span>`
            + `<ul>${(dc.steps || []).map(s => `<li>${isTr ? s.tr : s.en}</li>`).join('')}</ul>`
            + `<div class="muted"><em>${dc.modality_preservation ? (isTr ? dc.modality_preservation.tr : dc.modality_preservation.en) : ''}</em></div>`
          : `<span class="muted">${dc.reason ? (isTr ? dc.reason.tr : dc.reason.en) : '—'}</span>`}
      </div>
      <div style="margin-top:8px;">
        <strong>2. ${isTr ? 'Burhân-ı Hulf (Reductio)' : 'Burhān al-Khulf'}:</strong>
        ${kh.applicable
          ? `<span style="color:var(--green);">✓</span><ul>${(kh.steps || []).map(s => `<li>${isTr ? (s.tr || s.en) : s.en}</li>`).join('')}</ul>`
          : `<span class="muted">${kh.reason || '—'}</span>`}
      </div>
      <div style="margin-top:8px;">
        <strong>3. ${isTr ? 'Burhân-ı İftirâz (Ecthesis)' : 'Burhān al-Iftirāḍ'}:</strong>
        ${ift.applicable
          ? `<span style="color:var(--green);">✓ (${isTr ? 'Şâhid' : 'Witness'}: ${ift.witness})</span><ul>${(ift.steps || []).map(s => `<li>${isTr ? s.tr : s.en}</li>`).join('')}</ul>`
          : `<span class="muted">${(isTr ? ift.reason_tr : ift.reason_en) || '—'}</span>`}
      </div>`;
  }

  document.getElementById('q-extra-output').innerHTML = `
    <div class="trilingual-box" style="margin-top:12px;border-color:var(--accent);">
      <strong>${isTr ? "Şekl-i Evvel'e İrcâ Yolları" : 'Figure 1 Reduction Routes'}</strong> (<code>${red.preferred_route || 'none'}</code>)
      ${routesHtml}
      <hr style="border-color:var(--border);margin:12px 0;" />
      <strong>${isTr ? '3 Tarihî Mantık Mezhebi Karşılaştırması' : '3-School Historical Comparison'}</strong>
      <div class="muted" style="margin:4px 0 8px;">${isTr ? comp.summary.tr : comp.summary.en}</div>
      <table class="proof-table">
        <thead><tr><th>${isTr ? 'Mezheb' : 'School'}</th><th>${isTr ? 'Hüküm' : 'Verdict'}</th><th>${isTr ? 'Yol' : 'Proof'}</th><th>${isTr ? 'Netîce / Fesâd' : 'Conclusion / Failure'}</th></tr></thead>
        <tbody>${schoolRows}</tbody>
      </table>
    </div>`;
}

async function downloadAcademicDossier() {
  const payload = getCurrentBuilderPayload();
  const res = await fetch('/api/export/dossier', {
    method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload),
  });
  const htmlText = await res.text();
  const blob = new Blob([htmlText], { type: 'text/html;charset=utf-8' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = `Muwajjahat_Dossier_Fig${payload.figure}_${payload.minor_form}${payload.major_form}.html`;
  document.body.appendChild(a);
  a.click();
  a.remove();
  URL.revokeObjectURL(url);
}

async function runCountermodelArt() {
  const isTr = UI_LANG === 'tr';
  const payload = { ...getCurrentBuilderPayload(), lang: UI_LANG };
  const res = await fetch('/api/art/countermodel', {
    method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload),
  });
  const d = await res.json();
  document.getElementById('q-extra-output').innerHTML = `
    <div class="art-svg-stage" style="margin-top:12px;">
      ${d.svg}
      <div class="trilingual-box" style="margin-top:10px;border-color:var(--accent);">
        <div><strong>${isTr ? 'Semantik Hüküm' : 'Semantic Verdict'} (${d.mode}):</strong> ${isTr ? d.explanation.tr : d.explanation.en}</div>
        <div class="ar-line">${d.explanation.ar}</div>
        <div class="muted" style="margin-top:6px;"><strong>${isTr ? 'Klâsik Mâdde-i Nakz' : 'Classical Counterexample'} (${d.classical_naqz.source}):</strong> ${isTr ? d.classical_naqz.tr : d.classical_naqz.en}</div>
      </div>
    </div>`;
}

function initShartiyyatExtraControls() {
  const isTr = () => UI_LANG === 'tr';

  document.getElementById('mf-run-btn')?.addEventListener('click', async () => {
    const payload = {
      branches_1: document.getElementById('mf-b1').value.split(',').map(s => s.trim()).filter(Boolean),
      type_1: document.getElementById('mf-t1').value,
      branches_2: document.getElementById('mf-b2').value.split(',').map(s => s.trim()).filter(Boolean),
      type_2: document.getElementById('mf-t2').value,
    };
    const res = await fetch('/api/shartiyyat/munfasilatayn', {
      method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload),
    });
    const d = await res.json();
    document.getElementById('mf-result').innerHTML = `
      <div style="color:${d.is_productive ? 'var(--green)' : 'var(--red)'};font-weight:700;">${d.is_productive ? 'MÜNTİC / PRODUCTIVE' : 'AKÎM / STERILE'}</div>
      ${d.conclusion ? `<div class="tr-line">${d.conclusion.rendered.tr}</div><div class="en-line">${d.conclusion.rendered.en}</div><div class="ar-line">${d.conclusion.rendered.ar}</div>` : ''}
      <div class="muted">${isTr() ? d.explanation.tr : d.explanation.en}</div>`;
  });

  document.getElementById('mx-run-btn')?.addEventListener('click', async () => {
    const payload = {
      antecedent: document.getElementById('mx-ant').value,
      consequent: document.getElementById('mx-cons').value,
      branches: document.getElementById('mx-branches').value.split(',').map(s => s.trim()).filter(Boolean),
      disj_type: document.getElementById('mx-type').value,
    };
    const res = await fetch('/api/shartiyyat/mixed-cond-disj', {
      method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload),
    });
    const d = await res.json();
    document.getElementById('mx-result').innerHTML = `
      <div style="color:${d.is_productive ? 'var(--green)' : 'var(--red)'};font-weight:700;">${d.is_productive ? 'MÜNTİC / PRODUCTIVE' : 'AKÎM / STERILE'}</div>
      ${d.conclusion ? `<div class="tr-line">${d.conclusion.rendered.tr}</div><div class="en-line">${d.conclusion.rendered.en}</div><div class="ar-line">${d.conclusion.rendered.ar}</div>` : ''}
      ${d.equivalent_disjunction ? `<div class="muted"><strong>Muâdil Munfasıla:</strong> ${d.equivalent_disjunction.rendered.tr}</div>` : ''}
      <div class="muted">${isTr() ? d.explanation.tr : d.explanation.en}</div>`;
  });

  document.getElementById('si-run-btn')?.addEventListener('click', async () => {
    const payload = {
      antecedent: document.getElementById('si-ant').value,
      consequent: document.getElementById('si-cons').value,
      form: document.getElementById('si-form').value,
      relation: document.getElementById('si-rel').value,
    };
    const res = await fetch('/api/shartiyyat/immediate', {
      method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload),
    });
    const d = await res.json();
    const L = isTr() ? 'tr' : 'en';
    document.getElementById('si-result').innerHTML = `
      <div><strong>Tenâkuz:</strong> ${d.tanaqud.contradictory.rendered[L]}</div>
      <div style="margin-top:6px;"><strong>Aks-i Müstevî:</strong> ${d.aks_mustawi.converts ? d.aks_mustawi.converse.rendered[L] : d.aks_mustawi.rule[L]}</div>
      <div style="margin-top:6px;"><strong>Aks-i Nakîz:</strong> ${d.aks_naqid.converts ? d.aks_naqid.contrapositive.rendered[L] : d.aks_naqid.rule[L]}</div>`;
  });
}

async function initTreatiseStudio() {
  const wrap = document.getElementById('tr-presets');
  const txtEl = document.getElementById('tr-text');
  if (!wrap || !txtEl) return;
  const res = await fetch('/api/treatise/presets');
  const data = await res.json();
  const presets = data.presets || [];
  wrap.innerHTML = presets.map((p, i) => `<button class="repair-btn" data-ti="${i}">${UI_LANG === 'tr' ? p.title_tr : p.title_en}</button>`).join('');
  wrap.querySelectorAll('button').forEach(btn => {
    btn.addEventListener('click', () => {
      txtEl.value = presets[parseInt(btn.dataset.ti, 10)].text;
    });
  });
  if (presets.length) txtEl.value = presets[0].text;
  document.getElementById('tr-run-btn')?.addEventListener('click', runTreatiseAudit);
}

async function runTreatiseAudit() {
  const isTr = UI_LANG === 'tr';
  const payload = {
    text: document.getElementById('tr-text')?.value || '',
    school: document.getElementById('q-school')?.value || 'shamsiyya_gelenbevi',
    lang: UI_LANG,
  };
  const res = await fetch('/api/treatise/analyze', {
    method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload),
  });
  const d = await res.json();
  const outEl = document.getElementById('tr-out');
  if (!res.ok) {
    outEl.innerHTML = `<div class="trilingual-box" style="border-color:var(--red);color:var(--red);">${d.detail}</div>`;
    return;
  }
  const ca = d.claim_audit;
  const mug = d.mugalata;
  outEl.innerHTML = `
    <div class="trilingual-box" style="border-color:${d.is_productive ? 'var(--green)' : 'var(--red)'};">
      <div><strong>${isTr ? 'Risâle Kipi' : 'Treatise Mode'}:</strong> <code>${d.mode}</code> · <strong>${d.parsed_premises.length}</strong> ${isTr ? 'kaziyye çözümlendi' : 'propositions parsed'}</div>
      ${ca ? `<div style="margin-top:6px;color:${ca.claim_verified ? 'var(--green)' : 'var(--red)'};font-weight:700;">[${ca.status}] ${isTr ? ca.tr : ca.en}</div>` : ''}
      ${d.weakest_premise_modality ? `<div class="muted" style="margin-top:4px;"><strong>${isTr ? 'Zincirin En Zayıf Halkası' : 'Weakest Link'}:</strong> ${isTr ? d.weakest_premise_modality.tr : d.weakest_premise_modality.en}</div>` : ''}
      ${mug && mug.findings && mug.findings.length ? `<div style="margin-top:6px;color:var(--red);"><strong>Mugâlata:</strong> ${mug.findings.map(f => `${f.code}: ${isTr ? (f.detail_tr || f.title_tr) : (f.detail_en || f.title_en)}`).join(' | ')}</div>` : ''}
    </div>
    ${d.svg ? `<div class="art-svg-stage" style="margin-top:12px;">${d.svg}</div>` : ''}`;
}

async function initLawahiqLab() {
  if (!META || !META.core_modalities) return;
  const modOpts = META.core_modalities.map(m => `<option value="${m.id}">${m.label.code} — ${m.label.tr}</option>`).join('');
  ['mz-m1', 'mz-cm', 'hs-mod'].forEach(id => {
    const el = document.getElementById(id);
    if (el) el.innerHTML = modOpts;
  });
  if (document.getElementById('mz-m1')) document.getElementById('mz-m1').value = 'mutlaqa_amma';
  if (document.getElementById('mz-cm')) document.getElementById('mz-cm').value = 'daruriyya_mutlaqa';
  if (document.getElementById('hs-mod')) document.getElementById('hs-mod').value = 'daruriyya_mutlaqa';

  const res = await fetch('/api/lawahiq/presets');
  const data = await res.json();

  const mzWrap = document.getElementById('mz-presets');
  if (mzWrap && data.enthymeme_presets) {
    mzWrap.innerHTML = data.enthymeme_presets.map((p, i) => `<button class="repair-btn" data-mi="${i}">${UI_LANG === 'tr' ? p.title_tr : p.title_en}</button>`).join('');
    mzWrap.querySelectorAll('button').forEach(btn => btn.addEventListener('click', () => {
      const pr = data.enthymeme_presets[parseInt(btn.dataset.mi, 10)];
      document.getElementById('mz-s1').value = pr.stated.subject;
      document.getElementById('mz-p1').value = pr.stated.predicate;
      document.getElementById('mz-f1').value = pr.stated.form;
      document.getElementById('mz-m1').value = pr.stated.modality;
      document.getElementById('mz-cs').value = pr.conclusion.subject;
      document.getElementById('mz-cp').value = pr.conclusion.predicate;
      document.getElementById('mz-cf').value = pr.conclusion.form;
      document.getElementById('mz-cm').value = pr.conclusion.modality;
    }));
  }

  const tmWrap = document.getElementById('tm-presets');
  if (tmWrap && data.tamthil_presets) {
    tmWrap.innerHTML = data.tamthil_presets.map((p, i) => `<button class="repair-btn" data-tmi="${i}">${UI_LANG === 'tr' ? p.title_tr : p.title_en}</button>`).join('');
    tmWrap.querySelectorAll('button').forEach(btn => btn.addEventListener('click', () => {
      const pr = data.tamthil_presets[parseInt(btn.dataset.tmi, 10)];
      document.getElementById('tm-asl').value = pr.asl;
      document.getElementById('tm-far').value = pr.far;
      document.getElementById('tm-illa').value = pr.illa;
      document.getElementById('tm-hukm').value = pr.hukm;
      document.getElementById('tm-proof').value = pr.illa_proven_by;
      document.querySelectorAll('.tm-q').forEach(cb => { cb.checked = (pr.qawadih || []).includes(cb.value); });
    }));
  }

  document.getElementById('mz-run-btn')?.addEventListener('click', async () => {
    const isTr = UI_LANG === 'tr';
    const payload = {
      stated_subject: document.getElementById('mz-s1').value,
      stated_predicate: document.getElementById('mz-p1').value,
      stated_form: document.getElementById('mz-f1').value,
      stated_modality: document.getElementById('mz-m1').value,
      conclusion_subject: document.getElementById('mz-cs').value,
      conclusion_predicate: document.getElementById('mz-cp').value,
      conclusion_form: document.getElementById('mz-cf').value,
      conclusion_modality: document.getElementById('mz-cm').value,
      school: document.getElementById('q-school')?.value || 'shamsiyya_gelenbevi',
      exact_modality: !!document.getElementById('mz-exact')?.checked,
      lang: UI_LANG,
    };
    const r = await fetch('/api/lawahiq/mudmar', {
      method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload),
    });
    const d = await r.json();
    const out = document.getElementById('mz-out');
    if (!r.ok) {
      out.innerHTML = `<div class="trilingual-box" style="border-color:var(--red);color:var(--red);">${d.detail}</div>`;
      return;
    }
    const mzSlice = (d.solutions || []).slice(0, 6);
    const rows = mzSlice.map((s, i) => `<tr><td>Şekl-${s.figure}</td><td><code>${s.mood_name}</code></td><td>${isTr ? s.hidden_premise.rendered.tr : s.hidden_premise.rendered.en}</td><td>${isTr ? s.derived_conclusion.rendered.tr : s.derived_conclusion.rendered.en}</td><td><button class="repair-btn mz-open-btn" data-idx="${i}">${isTr ? 'Aç →' : 'Open →'}</button></td></tr>`).join('');
    out.innerHTML = `
      <div class="art-svg-stage">${d.svg}</div>
      <div class="trilingual-box" style="margin-top:10px;">
        <div><strong>${isTr ? d.summary.tr : d.summary.en}</strong></div>
        ${rows ? `<table class="proof-table" style="margin-top:8px;"><thead><tr><th>Şekl</th><th>Darb</th><th>Gizli Öncül (Matviyye)</th><th>Çıkan Netîce</th><th></th></tr></thead><tbody>${rows}</tbody></table>` : ''}
      </div>`;
    out.querySelectorAll('.mz-open-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        const s = mzSlice[parseInt(btn.dataset.idx, 10)];
        if (!s) return;
        const stated = d.stated_premise;
        const hidden = s.hidden_premise;
        const minor = d.stated_role === 'minor' ? stated : hidden;
        const major = d.stated_role === 'major' ? stated : hidden;
        loadIntoQiyasBuilder({
          school: payload.school,
          figure: s.figure,
          minor_form: minor.form,
          minor_modality: minor.modality,
          major_form: major.form,
          major_modality: major.modality,
          subject: payload.conclusion_subject,
          middle: d.middle_term,
          predicate: payload.conclusion_predicate,
        });
      });
    });
  });

  document.getElementById('tm-run-btn')?.addEventListener('click', async () => {
    const isTr = UI_LANG === 'tr';
    const qawadih = Array.from(document.querySelectorAll('.tm-q:checked')).map(cb => cb.value);
    const payload = {
      asl: document.getElementById('tm-asl').value,
      far: document.getElementById('tm-far').value,
      illa: document.getElementById('tm-illa').value,
      hukm: document.getElementById('tm-hukm').value,
      illa_proven_by: document.getElementById('tm-proof').value,
      qawadih,
      lang: UI_LANG,
    };
    const r = await fetch('/api/lawahiq/tamthil', {
      method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload),
    });
    const d = await r.json();
    const okCol = d.status === 'refuted' ? 'var(--red)' : (d.status === 'valid_certain' ? 'var(--green)' : 'var(--accent)');
    document.getElementById('tm-out').innerHTML = `
      <div style="color:${okCol};font-weight:700;">[${d.status}] ${d.epistemic_level}</div>
      <div style="margin-top:4px;">${isTr ? d.verdict.tr : d.verdict.en}</div>
      <div class="ar-line">${d.verdict.ar}</div>
      <div class="muted" style="margin-top:6px;"><strong>Şekl-1 İrcâ:</strong> ${d.figure1_reduction.minor.rendered.tr} + ${d.figure1_reduction.major.rendered.tr} ⇒ ${d.figure1_reduction.conclusion ? d.figure1_reduction.conclusion.rendered.tr : '—'}</div>`;
  });

  document.getElementById('hs-run-btn')?.addEventListener('click', async () => {
    const isTr = UI_LANG === 'tr';
    const payload = {
      subject: document.getElementById('hs-s').value,
      predicate: document.getElementById('hs-p').value,
      kind: document.getElementById('hs-kind').value,
      modality: document.getElementById('hs-mod').value,
    };
    const r = await fetch('/api/lawahiq/hasriyya', {
      method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload),
    });
    const d = await r.json();
    document.getElementById('hs-out').innerHTML = `
      <div><strong>${isTr ? d.statement.tr : d.statement.en}</strong></div>
      <div class="ar-line">${d.statement.ar}</div>
      <div style="margin-top:6px;"><strong>Mantûk:</strong> ${isTr ? d.mantuq.rendered.tr : d.mantuq.rendered.en}</div>
      <div><strong>Mefhûm-ı Muhâlefet:</strong> ${isTr ? d.mafhum_mukhalafa.rendered.tr : d.mafhum_mukhalafa.rendered.en}</div>
      <div><strong>Münfasıla Tenâkuz:</strong> ${isTr ? d.disjunctive_tanaqud.tr : d.disjunctive_tanaqud.en}</div>
      <div style="margin-top:4px;color:var(--green);"><strong>Hasrî Aks-i Müstevî:</strong> ${isTr ? d.upgraded_aks_mustawi.exclusive_aks.rendered.tr : d.upgraded_aks_mustawi.exclusive_aks.rendered.en}</div>
      <div class="muted">${isTr ? d.upgraded_aks_mustawi.note_tr : d.upgraded_aks_mustawi.note_en}</div>`;
  });
}

// ============================================================
// v1.7 Kemâl-i Kalite & Canlı Stüdyo: Deep Links, Theme & Ctrl+K
// ============================================================
function loadIntoQiyasBuilder(cfg = {}) {
  const setVal = (id, val) => {
    const el = document.getElementById(id);
    if (el && val !== undefined && val !== null && val !== '') el.value = String(val);
  };
  setVal('q-school', cfg.school);
  setVal('q-figure', cfg.figure);
  setVal('q-minor-form', cfg.minor_form);
  setVal('q-minor-mod', cfg.minor_modality);
  setVal('q-major-form', cfg.major_form);
  setVal('q-major-mod', cfg.major_modality);
  setVal('q-subj', cfg.subject);
  setVal('q-mid', cfg.middle);
  setVal('q-pred', cfg.predicate);
  document.querySelector('.tab-btn[data-tab="qiyas"]')?.click();
  updateOrderBadges();
  evaluateQiyas();
  window.scrollTo({ top: 0, behavior: 'smooth' });
}

function initThemeToggle() {
  const btn = document.getElementById('theme-toggle-btn');
  const applyTheme = (mode) => {
    const isLight = mode === 'parchment';
    document.body.classList.toggle('theme-parchment', isLight);
    if (btn) btn.textContent = isLight ? '🌙 Gece' : '📜 Yazma';
    localStorage.setItem('muwajjahat_theme', isLight ? 'parchment' : 'dark');
  };
  const saved = localStorage.getItem('muwajjahat_theme') || 'dark';
  applyTheme(saved);
  btn?.addEventListener('click', () => {
    applyTheme(document.body.classList.contains('theme-parchment') ? 'dark' : 'parchment');
  });
}

function initCommandPalette() {
  const openBtn = document.getElementById('cmd-open-btn');
  const backdrop = document.getElementById('cmd-backdrop');
  const input = document.getElementById('cmd-input');
  const resultsEl = document.getElementById('cmd-results');
  if (!backdrop || !input || !resultsEl) return;

  const KIND_LABELS = {
    case: 'Vaka',
    modality: 'Cihet',
    mugalata: 'Mugâlata',
    glossary: 'Sözlük',
    zabt: 'Zabt Ağacı',
    umur: 'Umûr-ı Âmme',
  };

  let timer = null;
  const closePalette = () => backdrop.classList.remove('open');
  const openPalette = () => {
    backdrop.classList.add('open');
    input.focus();
    input.select();
    runSearch(input.value || '');
  };

  async function runSearch(q) {
    const isTr = UI_LANG === 'tr';
    const r = await fetch(`/api/search/global?q=${encodeURIComponent(q)}&limit=18`);
    const d = await r.json();
    const items = d.results || [];
    if (!items.length) {
      resultsEl.innerHTML = `<div class="muted" style="padding:12px;">${isTr ? 'Eşleşen sonuç bulunamadı.' : 'No matching items.'}</div>`;
      return;
    }
    resultsEl.innerHTML = items.map((it, i) => `
      <div class="cmd-item" data-idx="${i}">
        <div>
          <span class="badge" style="margin-right:6px;">${KIND_LABELS[it.kind] || it.kind}</span>
          <strong>${isTr ? it.title_tr : it.title_en}</strong>
        </div>
        <div class="muted" style="font-size:12px;margin-top:2px;">${it.snippet_tr || ''}</div>
      </div>`).join('');
    resultsEl.querySelectorAll('.cmd-item').forEach(el => {
      el.addEventListener('click', () => {
        const hit = items[parseInt(el.dataset.idx, 10)];
        if (!hit) return;
        closePalette();
        document.querySelector(`.tab-btn[data-tab="${hit.tab}"]`)?.click();
        if (hit.kind === 'case') {
          const cs = CRITIQUE_CASES.find(x => x.id === hit.id);
          if (cs) applyCaseStudy(cs);
        } else if (hit.kind === 'modality') {
          const sel = document.getElementById('im-mod');
          if (sel) { sel.value = hit.id; updateModDefinition(); runImmediate(); }
        } else if (hit.kind === 'zabt') {
          const sel = document.getElementById('zb-tree-select');
          if (sel) { sel.value = hit.id; sel.dispatchEvent(new Event('change')); }
        } else if (hit.kind === 'umur') {
          openUmur(hit.id);
        } else if (hit.kind === 'glossary') {
          const gs = document.getElementById('gl-search');
          if (gs) { gs.value = hit.id; gs.dispatchEvent(new Event('input')); }
        }
      });
    });
  }

  openBtn?.addEventListener('click', openPalette);
  backdrop.addEventListener('click', (e) => { if (e.target === backdrop) closePalette(); });
  input.addEventListener('input', () => {
    clearTimeout(timer);
    timer = setTimeout(() => runSearch(input.value), 140);
  });
  document.addEventListener('keydown', (e) => {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {
      e.preventDefault();
      if (backdrop.classList.contains('open')) closePalette();
      else openPalette();
    } else if (e.key === 'Escape' && backdrop.classList.contains('open')) {
      closePalette();
    }
  });
}

window.addEventListener('DOMContentLoaded', init);

// ============================================================
// v1.8: General questions, search by meaning, study path, independent check
// ============================================================
const esc = (s) => String(s ?? '').replace(/[&<>"']/g, ch => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[ch]));
const tx = (o) => (o ? esc(o[UI_LANG] ?? o.en ?? '') : '');
const L2 = (tr, en) => (UI_LANG === 'tr' ? tr : en);
const statusTag = (status, label) => (label ? `<span class="status-tag ${esc(status)}">${tx(label)}</span>` : '');
const modeName = (id) => esc(META.all_modalities[id]?.label[UI_LANG] || id);

const UMUR = { index: null, current: null };
let ASK_DATA = null;
const STUDY = { history: [], path: null, q: null, graded: null };
const AUDIT = { summary: null, list: null };

async function getJSON(url, body) {
  const res = await fetch(url, body === undefined ? {} : {
    method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body),
  });
  if (!res.ok) throw new Error(`${res.status}`);
  return res.json();
}

function failBox(el, retry) {
  el.innerHTML = `<div class="trilingual-box" style="border-color:var(--red);">${L2('Sunucuya ulaşılamadı. Makinenin çalıştığından emin olup yeniden deneyin.', 'The server did not answer. Check that the machine is running, then try again.')}
    <div><button class="repair-btn">${L2('Yeniden dene', 'Try again')}</button></div></div>`;
  el.querySelector('button').addEventListener('click', retry);
}

function initDiscussionTabs() {
  const schools = META.schools.map(s => `<option value="${s.id}">${esc(s.label)}</option>`).join('');
  document.getElementById('um-school').innerHTML = schools;
  document.getElementById('au-school').innerHTML = schools;
  document.getElementById('um-school').addEventListener('change', () => UMUR.current && openUmur(UMUR.current.id));
  document.getElementById('ask-form').addEventListener('submit', (e) => { e.preventDefault(); runAsk(); });
  document.getElementById('sh-btn').addEventListener('click', runShamela);
  document.getElementById('st-reset-btn').addEventListener('click', () => {
    if (!window.confirm(L2('Bütün ilerlemeniz silinsin mi?', 'Delete all your progress?'))) return;
    STUDY.history = [];
    localStorage.removeItem('muwajjahat_study');
    loadStudy(true);
  });
  ['au-school', 'au-kind', 'au-figure'].forEach(id => document.getElementById(id).addEventListener('change', loadAuditList));
  try {
    const saved = JSON.parse(localStorage.getItem('muwajjahat_study') || '[]');
    if (Array.isArray(saved)) STUDY.history = saved.filter(h => h && typeof h.skill === 'string' && typeof h.right === 'boolean').slice(-1000);
  } catch { STUDY.history = []; }
}

/** Called on every language change, before or after the tabs were opened. */
function renderDiscussionTabs() {
  renderUmurList(); renderUmur(); renderAskSamples(); renderAsk(); renderStudy(); renderAuditFilters(); renderAudit(); renderAuditList(); renderShamela(); renderWitnesses();
  document.getElementById('ask-q').placeholder = L2('Sorunuzu yazın…', 'Type your question…');
  if (document.getElementById('q-second-opinion')?.innerHTML) showSecondOpinion();
}

// ---------- General questions ----------
async function loadUmur() {
  if (UMUR.index) return;
  try {
    UMUR.index = await getJSON('/api/umur');
  } catch { return failBox(document.getElementById('um-list'), loadUmur); }
  renderUmurList();
  if (!UMUR.current) openUmur('dawr');
}

async function openUmur(id) {
  const school = document.getElementById('um-school').value;
  try {
    UMUR.current = await getJSON(`/api/umur/${encodeURIComponent(id)}?school=${encodeURIComponent(school)}`);
  } catch { return failBox(document.getElementById('um-body'), () => openUmur(id)); }
  renderUmurList(); renderUmur();
}

function renderUmurList() {
  if (!UMUR.index) return;
  const box = document.getElementById('um-list');
  box.innerHTML = UMUR.index.chapters.map(ch => `
    <div class="premise-box"><h3><span>${tx(ch.title)} <span class="muted">(${esc(ch.title.ar)})</span></span></h3>
      <div class="muted">${esc(ch.books)}</div>
      ${ch.questions.map(q => `<button class="repair-btn list-btn" data-qid="${q.id}" aria-current="${UMUR.current?.id === q.id}">${tx(q.title)}</button>`).join('')}
    </div>`).join('');
  box.querySelectorAll('button').forEach(b => b.addEventListener('click', () => openUmur(b.dataset.qid)));
}

function sourceHtml(s) {
  if (!s) return '';
  const q = s.quote;
  if (!q) return `<div style="margin-top:4px;">${statusTag(s.status, s.label)} <span class="muted">${esc(s.ref)}</span></div>`;
  return `<div class="citation-box">${statusTag(s.status, s.label)} <a href="${esc(q.url)}" target="_blank" rel="noopener" style="color:var(--accent);">${esc(q.book_title)}, s. ${esc(q.page)}</a>
    <div class="ar-line" lang="ar">${esc(q.text)}</div><div class="tr-line">${tx(q)}</div></div>`;
}

const TARGET_LABELS = {
  minor: ['Suğrâya', 'Against the minor premise'], major: ['Kübrâya', 'Against the major premise'],
  middle: ['Orta terime', 'Against the middle term'], conclusion: ['Netîceye', 'Against the conclusion'],
  form: ['Delilin sûretine', 'Against what the form shows'], consequent: ['Tâlîye', 'Against the consequent'],
};

function argumentHtml(a, i) {
  const r = a.result, s = a.sentences[UI_LANG];
  const ok = r.productive && r.verdict === 'agree';
  const verdict = ok && a.kind !== 'hamli' ? L2('Sûreti geçerli (doğruluk tablosuyla denetlendi)', 'Valid in form (checked by truth table)')
    : ok ? L2('Sûreti geçerli: makine ve müstakil denetleyici aynı fikirde', 'Valid in form: the machine and the independent checker agree')
    : !r.productive ? L2('Bu mezhebde netîce vermez', 'Yields nothing in this school')
      : L2('Müstakil denetleyici bu netîceyi doğrulamıyor', 'The independent checker does not confirm this conclusion');
  let weaker = '';
  if (r.weaker_premises?.length) {
    weaker = `<details style="margin-top:8px;"><summary>${L2('Bir öncülün ciheti zayıflarsa ne olur?', 'What if one premise is weakened?')}</summary>
      <table class="proof-table"><thead><tr><th>${L2('Öncül', 'Premise')}</th><th>${L2('Ciheti', 'Its mode')}</th><th>${L2('Netîcenin ciheti', 'Mode of the conclusion')}</th></tr></thead><tbody>
      ${r.weaker_premises.map(w => `<tr><td>${w.premise === 'minor' ? L2('Suğrâ', 'Minor') : L2('Kübrâ', 'Major')}</td><td>${modeName(w.modality)}${w.original ? ` <span class="muted">(${L2('delildeki', 'as argued')})</span>` : ''}</td><td>${w.conclusion_modality ? modeName(w.conclusion_modality) : L2('Netîce vermez', 'Nothing follows')}</td></tr>`).join('')}
      </tbody></table></details>`;
  }
  return `<div class="premise-box">
    <h3><span>${L2('Delil', 'Argument')} ${i + 1}</span>${a.kind === 'hamli' ? `<span class="badge">${L2(`${a.figure}. şekil`, `Figure ${a.figure}`)}</span>` : `<span class="badge">${L2('İstisnâî', 'Conditional')}</span>`}</h3>
    <div>${esc(s.minor)}</div><div>${esc(s.major)}</div><div style="margin-top:4px;"><strong>∴ ${esc(s.conclusion)}</strong></div>
    <div style="margin-top:8px;color:var(--${ok ? 'green' : 'red'});">${verdict}</div>
    ${a.note ? `<div class="muted" style="margin-top:4px;">${tx(a.note)}</div>` : ''}
    ${sourceHtml(a.source)}${weaker}
    ${a.kind === 'hamli' ? `<button class="repair-btn" data-arg="${i}" style="margin-top:8px;">${L2('Kıyâs Kurucu’da aç', 'Open in Qiyās Builder')}</button>` : ''}
  </div>`;
}

function renderUmur() {
  const q = UMUR.current;
  if (!q) return;
  const box = document.getElementById('um-body');
  const argNo = Object.fromEntries(q.arguments.map((a, i) => [a.id, i + 1]));
  box.innerHTML = `
    <h2>${tx(q.title)} <span class="muted">(${esc(q.title.ar)})</span></h2>
    <h3>${L2('Mezhebler', 'Positions')}</h3>
    ${q.positions.map(p => `<div class="trilingual-box"><strong>${tx(p.name)}</strong><div class="muted">${esc(p.holders)}</div>${sourceHtml(p.source)}</div>`).join('')}
    <h3>${L2('Deliller', 'Arguments')}</h3>
    ${q.arguments.map(argumentHtml).join('')}
    <h3>${L2('İtirazlar', 'Objections')}</h3>
    ${q.objections.map(o => `<div class="trilingual-box"><span class="badge">${L2(`Delil ${argNo[o.against]}`, `Argument ${argNo[o.against]}`)} · ${L2(...(TARGET_LABELS[o.targets] || [o.targets, o.targets]))}</span>
      <div style="margin-top:6px;">${tx(o.text)}</div>${sourceHtml(o.source)}
      ${o.reply ? `<div style="margin-top:8px;"><strong>${L2('Cevap', 'Reply')}:</strong> ${tx(o.reply)}</div>${sourceHtml(o.reply_source)}` : ''}</div>`).join('')}
    <h3>${L2('Modern karşılığı', 'Modern counterpart')}</h3>
    <div class="trilingual-box">${statusTag(q.modern.source.status, q.modern.source.label)}<div style="margin-top:6px;">${tx(q.modern.counterpart)}</div>
      <div style="margin-top:8px;"><strong>${L2('Mukayesenin sınırı', 'Where the comparison breaks down')}:</strong> ${tx(q.modern.breaks)}</div>
      ${q.modern.works.length ? `<div class="muted" style="margin-top:8px;">${q.modern.works.map(esc).join('<br>')}</div>` : ''}</div>
    <p class="muted">${tx(q.note)}</p>`;
  box.querySelectorAll('button[data-arg]').forEach(b => b.addEventListener('click', () => {
    const a = q.arguments[Number(b.dataset.arg)];
    loadIntoQiyasBuilder({
      school: q.school, figure: a.figure, minor_form: a.minor_form, minor_modality: a.minor_modality,
      major_form: a.major_form, major_modality: a.major_modality, subject: a.S[UI_LANG], middle: a.M[UI_LANG], predicate: a.P[UI_LANG],
    });
  }));
}

// ---------- Search by meaning ----------
const ASK_SAMPLES = [
  ['İki şey birbirinin sebebi olabilir mi?', 'Can two things cause each other?'],
  ['Zarûriyye sâlibesi nasıl akseder?', 'How does a necessary negative convert?'],
  ['İkinci şeklin şartları nelerdir?', 'What are the conditions of the second figure?'],
  ['هل المعدوم شيء؟', 'هل المعدوم شيء؟'],
];

function renderAskSamples() {
  const box = document.getElementById('ask-samples');
  box.innerHTML = ASK_SAMPLES.map(s => `<button type="button" class="repair-btn">${esc(L2(...s))}</button>`).join('');
  box.querySelectorAll('button').forEach(b => b.addEventListener('click', () => {
    document.getElementById('ask-q').value = b.textContent;
    runAsk();
  }));
}

async function runAsk() {
  const q = document.getElementById('ask-q').value.trim();
  if (!q) return document.getElementById('ask-q').focus();
  try {
    ASK_DATA = await getJSON(`/api/ask?q=${encodeURIComponent(q)}`);
  } catch {
    document.getElementById('ask-main').innerHTML = document.getElementById('ask-others').innerHTML = '';
    return failBox(document.getElementById('ask-info'), runAsk);
  }
  renderAsk();
}

function hitHtml(h) {
  const names = h.shared_concepts.map(c => tx(ASK_DATA.concept_names[c])).join(', ');
  const arabic = /[\u0600-\u06FF]/.test(h.text.slice(0, 40));
  return `<div class="citation-box">
    <div>${h.page ? `<span class="badge">s. ${esc(h.page)}</span> ` : ''}${statusTag(h.status, h.status_label)}</div>
    ${h.title ? `<div class="ar-line" lang="ar"><strong>${esc(h.title)}</strong></div>` : ''}
    <div class="${arabic ? 'ar-line' : 'tr-line'}">${esc(h.text)}</div>
    ${h[UI_LANG] ? `<div class="tr-line">${tx(h)}</div>` : ''}
    <div class="muted" style="margin-top:4px;">${names ? `${L2('Ortak kavramlar', 'Shared concepts')}: ${names}` : L2('Harf benzerliğiyle bulundu', 'Found by similar spelling')}</div>
  </div>`;
}

function renderAsk() {
  const d = ASK_DATA;
  if (!d) return;
  const info = document.getElementById('ask-info');
  info.innerHTML = (d.concepts.length
    ? `${L2('Soruda bulunan kavramlar', 'Concepts found in the question')}: ${d.concepts.map(tx).join(', ')}`
    : L2('Soruda bilinen bir ıstılah bulunamadı. Bir mantık veya kelâm terimiyle yeniden deneyin.', 'No known term was found in the question. Try again with a term from logic or kalām.'))
    + (d.questions.length ? `<div>${d.questions.map(q => `<button class="repair-btn" data-qid="${q.id}">${L2('Umûr-ı âmme', 'General question')}: ${tx(q.title)}</button>`).join('')}</div>` : '')
    + (d.local_pdf_text ? '' : `<div class="muted">${L2('Tehzîb için bölüm başlıkları, Tahrîr için özetler aranır. Kendi PDF’lerinizin tam metnini eklemek için: <code>muwajjahat_machine index-books</code>',
      'Tahdhīb is searched by section title and Taḥrīr by summary. To add the full text of your own PDFs: <code>muwajjahat_machine index-books</code>')}</div>`);
  info.querySelectorAll('button[data-qid]').forEach(b => b.addEventListener('click', () => {
    document.querySelector('.tab-btn[data-tab="umur"]').click();
    openUmur(b.dataset.qid);
  }));
  const column = (c) => `<div class="card"><h2>${esc(c.title)}</h2>${c.hits.map(hitHtml).join('') || `<p class="muted">${L2('Bu kitapta yeterince yakın bir yer bulunamadı.', 'Nothing close enough was found in this book.')}</p>`}</div>`;
  document.getElementById('ask-main').innerHTML = d.main.map(column).join('');
  document.getElementById('ask-others').innerHTML = d.others.length
    ? `<h2 style="color:var(--accent);font-size:1.12rem;">${L2('Öteki kitaplar', 'Other books')}</h2><div class="grid-3">${d.others.map(column).join('')}</div>` : '';
}

// ---------- Live search in Shamela (only when the button is pressed) ----------
const SHAMELA = { data: null, busy: false, failed: false };
const SHAMELA_SCOPES = [['mantiq', 'Mantık kitapları', 'Books on logic'], ['kalam', 'Kelâm kitapları', 'Books of kalām'], ['all', 'Bütün kütüphâne', 'The whole library']];

async function runShamela() {
  const q = document.getElementById('ask-q').value.trim();
  if (!q) return document.getElementById('ask-q').focus();
  if (SHAMELA.busy) return;
  Object.assign(SHAMELA, { busy: true, failed: false, data: null });
  renderShamela();
  try {
    SHAMELA.data = await getJSON(`/api/shamela?scope=${document.getElementById('sh-scope').value}&q=${encodeURIComponent(q)}`);
  } catch { SHAMELA.failed = true; }
  SHAMELA.busy = false;
  renderShamela();
}

function renderShamela() {
  const sel = document.getElementById('sh-scope'), keep = sel.value || 'mantiq';
  sel.innerHTML = SHAMELA_SCOPES.map(([id, tr, en]) => `<option value="${id}">${L2(tr, en)}</option>`).join('');
  sel.value = keep;
  document.getElementById('sh-btn').disabled = SHAMELA.busy;
  const box = document.getElementById('sh-results'), d = SHAMELA.data;
  if (SHAMELA.busy) { box.innerHTML = `<p class="muted">${L2('Şâmile’de aranıyor…', 'Searching Shamela…')}</p>`; return; }
  if (SHAMELA.failed) {
    box.innerHTML = `<p>${L2('Şâmile’ye ulaşılamadı. İnternet bağlantınızı kontrol edip düğmeye yeniden basın; makinenin geri kalanı internetsiz çalışır.', 'Shamela could not be reached. Check your internet connection and press the button again; the rest of the machine works offline.')}</p>`;
    return;
  }
  if (!d) { box.innerHTML = ''; return; }
  if (!d.sent.length) {
    box.innerHTML = `<p class="muted">${L2('Soruda bilinen bir ıstılah bulunamadığı için hiçbir şey gönderilmedi. Arapça bir ibâre yazmayı deneyin.', 'Nothing was sent, because no known term was found in the question. Try typing an Arabic phrase.')}</p>`;
    return;
  }
  box.innerHTML = `<p class="muted">${L2('Gönderilen ibâreler', 'Phrases sent')}: <bdi lang="ar">${d.sent.map(esc).join(' · ')}</bdi></p>`
    + (d.hits.map(h => `<div class="citation-box"><div><a href="${esc(h.url)}" target="_blank" rel="noopener noreferrer" lang="ar"><bdi>${esc(h.citation)}</bdi></a></div><div class="ar-line" lang="ar">${esc(h.text)}</div></div>`).join('')
      || `<p class="muted">${L2('Bu kitaplarda bir yer bulunamadı. Kapsamı genişletin veya Arapça bir ibâre yazın.', 'Nothing was found in these books. Widen the scope or type an Arabic phrase.')}</p>`);
}

// ---------- Study path ----------
async function loadStudy(restart = false) {
  if (STUDY.q && !restart) return;
  STUDY.q = STUDY.graded = null;
  await nextStudyQuestion();
}

async function nextStudyQuestion(lesson = null) {
  try {
    const body = { history: STUDY.history, lesson };
    const [path, q] = await Promise.all([getJSON('/api/study/path', { history: STUDY.history }), getJSON('/api/study/next', body)]);
    Object.assign(STUDY, { path, q, graded: null });
  } catch { return failBox(document.getElementById('st-question'), () => nextStudyQuestion(lesson)); }
  renderStudy();
}

async function answerStudy(id) {
  if (STUDY.graded) return;
  const { skill, seed } = STUDY.q;
  try {
    const g = await getJSON('/api/study/grade', { skill, seed, answer: id });
    STUDY.graded = { ...g, chosen: id };
    STUDY.history = [...STUDY.history, { skill, right: g.right, mistake: g.mistake }].slice(-1000);
    localStorage.setItem('muwajjahat_study', JSON.stringify(STUDY.history));
    STUDY.path = await getJSON('/api/study/path', { history: STUDY.history });
  } catch { return failBox(document.getElementById('st-question'), () => renderStudy()); }
  renderStudy();
  document.getElementById('st-next')?.focus();
}

const STUDY_REASONS = {
  path: ['Sıradaki ders', 'Next on the path'], repeat: ['Son hatânızı tekrar', 'Back to your last mistake'],
  review: ['Tekrar', 'Review'], chosen: ['Seçtiğiniz ders', 'The lesson you chose'],
};

function renderStudy() {
  const { path, q, graded } = STUDY;
  if (!path || !q) return;
  const box = document.getElementById('st-path');
  box.innerHTML = path.lessons.map((x, i) => `
    <button class="repair-btn list-btn" data-lesson="${x.id}" ${x.open ? '' : 'disabled'} aria-current="${x.id === q.skill}">
      ${i + 1}. ${tx(x.title)}
      <span class="muted">· ${x.open ? (x.answered ? `${Math.round(x.mastery * 100)}%` : L2('başlanmadı', 'not started')) : `${L2('önce', 'first')}: ${x.needs.map(n => tx(path.lessons.find(y => y.id === n).title)).join(', ')}`}</span>
      <div class="meter ${x.mastery >= path.mastered_at ? 'full' : ''}"><span style="width:${x.answered ? Math.round(x.mastery * 100) : 0}%"></span></div>
    </button>`).join('');
  box.querySelectorAll('button').forEach(b => b.addEventListener('click', () => nextStudyQuestion(b.dataset.lesson)));

  document.getElementById('st-lesson').innerHTML = `
    <h2>${tx(q.lesson.title)}</h2><p>${tx(q.lesson.text)}</p><p class="muted">${esc(q.lesson.books)}</p>`;
  const cls = (o) => !graded ? '' : o.id === graded.answer ? 'option-right' : o.id === graded.chosen ? 'option-wrong' : '';
  const qb = document.getElementById('st-question');
  qb.innerHTML = `
    <div class="premise-box"><span class="badge">${L2(...STUDY_REASONS[q.reason])}</span>
      ${q.given.map(g => `<div style="margin-top:8px;">${tx(g)}</div>${g.ar ? `<div class="ar-line" lang="ar">${esc(g.ar)}</div>` : ''}`).join('')}
      <p><strong>${tx(q.prompt)}</strong></p>
      ${q.options.map((o, i) => `<button class="repair-btn list-btn ${cls(o)}" data-opt="${i}" ${graded ? 'disabled' : ''}>${tx(o.label)}${o.label.ar ? ` <span class="muted" lang="ar">· ${esc(o.label.ar)}</span>` : ''}</button>`).join('')}
    </div>
    ${graded ? `<div class="verdict-banner ${graded.right ? 'verdict-ok' : 'verdict-bad'}"><span>${graded.right ? L2('Doğru', 'Right') : tx(graded.mistake_text)}</span></div>
      <p>${tx(graded.why)}</p>
      <button id="st-next" class="primary-btn">${L2('Sonraki soru', 'Next question')}</button>` : ''}`;
  qb.querySelectorAll('button[data-opt]').forEach(b => b.addEventListener('click', () => answerStudy(q.options[Number(b.dataset.opt)].id)));
  document.getElementById('st-next')?.addEventListener('click', () => nextStudyQuestion());
}

// ---------- Independent check ----------
const FORM_SIGNS = { A: ['Küllî mûcebe', 'Universal affirmative'], E: ['Küllî sâlibe', 'Universal negative'], I: ['Cüz’î mûcebe', 'Particular affirmative'], O: ['Cüz’î sâlibe', 'Particular negative'] };
const claimText = (c) => `${L2(...FORM_SIGNS[c[0]])}, ${modeName(c[1])}`;

/** A situation as a table: which of S, M, P holds of each thing, in each world at each time. */
function countermodelHtml(cm) {
  const cells = [];
  for (let w = 0; w < cm.worlds; w++) for (let t = 0; t < cm.times; t++) cells.push([w, t]);
  const actual = (w) => (w === cm.actual_world ? L2('bu âlem', 'this world') : L2('başka mümkin âlem', 'another possible world'));
  return `<table class="proof-table"><thead><tr><th>${L2('Ferd', 'Thing')}</th>${cells.map(([w, t]) => `<th>${actual(w)}, ${L2('vakit', 'time')} ${t + 1}</th>`).join('')}</tr></thead><tbody>
    ${cm.individuals.map(x => `<tr><td>${esc(x.name)}</td>${cells.map(([w, t]) => {
      const on = Object.entries(x.is).filter(([, at]) => at.some(p => p.world === w && p.time === t)).map(([term]) => esc(term));
      return `<td>${on.join(', ') || '—'}</td>`;
    }).join('')}</tr>`).join('')}</tbody></table>`;
}

const UNLISTED_REASONS = {
  restriction_clause: ['Netîce, öncüllerden birinin kaydından (lâ-devâm / lâ-zarûret) çıkar.', 'It follows from the restriction in one premise (“not always” / “not necessarily”).'],
  both_restriction_clauses: ['Netîce, iki öncülün kayıtlarından çıkar.', 'It follows from the restrictions in both premises.'],
  parts_combined: ['Netîce, öncüllerin cüz’leri birleştirilince çıkar.', 'It follows once the parts of the premises are combined.'],
  same_designated_time: ['Netîce, iki öncüldeki belirli vakit aynı ise çıkar.', 'It follows only if both premises mean the same designated time.'],
};

function proofHtml(w, names = {}) {
  if (!w || !w.proof) return '';
  const goal = claimText(w.conclusion), cases = w.proof.cases;
  const said = (t) => tx(t).replace(/“([SMP])”/g, (_, k) => `“${esc(names[k] || k)}”`);
  const title = w.source === 'strongest' ? L2(`${goal} netîcesinin ispatı`, `Proof that ${goal} follows`) : L2('Netîcenin ispatı', 'Proof of the conclusion');
  return `<details class="proof-steps"><summary>${title}</summary>
    <p class="muted">${L2('Netîcenin yanlış olduğu farz edilir ve bir çelişkiye varılır (burhân-ı hulf). d, herhangi bir ferddir. w0 bu âlem, t0 öncüldeki belirli vakittir; w1, t1 gibi adlar ispat sırasında verilir. Âlem ve vakit sayısı hiçbir yerde sınırlanmaz.',
      'The conclusion is supposed false and a contradiction is reached. d is any individual. w0 is this world and t0 the designated time; names such as w1 and t1 are given during the proof. Nowhere is the number of worlds or times limited.')}</p>
    ${cases.map((lines, i) => `${cases.length > 1 ? `<div><strong>${L2(`${i + 1}. kısım`, `Part ${i + 1}`)}</strong></div>` : ''}
      <ol>${lines.map(l => `<li value="${l.n}" class="${l.depth ? 'in-case' : ''}${l.end ? ' closes' : ''}" style="--depth:${l.depth}">${said(l.text)} <span class="muted">(${tx(l.why)})</span></li>`).join('')}</ol>`).join('')}
  </details>`;
}

let SECOND_OPINION_RUN = 0;
async function showSecondOpinion() {
  const run = ++SECOND_OPINION_RUN, payload = getCurrentBuilderPayload();
  const box = document.getElementById('q-second-opinion');
  if (!box) return;
  let d;
  try {
    d = await getJSON('/api/audit/mood', payload);
  } catch { if (run === SECOND_OPINION_RUN) box.innerHTML = ''; return; }
  if (run !== SECOND_OPINION_RUN) return;
  const r = d.readings[d.school_reading];
  const best = r.strongest_conclusions.map(claimText).join(' · ');
  const texts = {
    agree: d.machine_conclusion
      ? L2('Netîce ispatlandı: âlem, vakit ve ferd sayısı ne olursa olsun, öncüller doğruysa o da doğrudur.', 'The conclusion is proved: however many worlds, times and individuals there are, it is true whenever the premises are.')
      : L2('Denetleyici de bu öncüllerden bir netîce çıkmadığını buluyor.', 'The checker also finds that nothing follows from these premises.'),
    refuted: L2('Denetleyici bu netîceyi çürütüyor: aşağıdaki durumda öncüller doğru, netîce yanlıştır.', 'The checker refutes this conclusion: in the situation below the premises are true and the conclusion is false.'),
    premises_clash: L2('Bu iki öncül birlikte doğru olamaz; onlardan her şey çıkar. Netîce bu yüzden bir şey göstermez.', 'These premises cannot both be true, so anything follows from them. The conclusion therefore shows nothing.'),
    not_listed_but_valid: `${L2('Makine akîm diyor, fakat denetleyiciye göre bir netîce çıkar', 'The machine says sterile, but by the checker something follows')}: <strong>${best}</strong>. ${L2(...(UNLISTED_REASONS[r.source_of_unlisted] || ['', '']))}`,
  };
  const stronger = d.verdict === 'agree' && d.machine_conclusion && best && !r.strongest_conclusions.some(c => c[0] === d.machine_conclusion[0] && c[1] === d.machine_conclusion[1]);
  const color = { agree: 'green', refuted: 'red' }[d.verdict] || 'accent';
  box.innerHTML = `<div class="trilingual-box" style="margin-top:12px;border-color:var(--${color});">
    <strong>${L2('Müstakil denetleyicinin görüşü', 'The independent checker’s opinion')}</strong>
    <div style="margin-top:4px;">${texts[d.verdict]}</div>
    ${stronger ? `<div style="margin-top:4px;">${L2('Daha kuvvetlisi de çıkar', 'Something stronger also follows')}: ${best}</div>` : ''}
    ${r.countermodel ? countermodelHtml(r.countermodel) : ''}
    ${d.verdict === 'premises_clash' ? '' : proofHtml(d.written, { S: payload.subject, M: payload.middle, P: payload.predicate })}
    ${r.countermodel && `${payload.minor_modality} ${payload.major_modality}`.includes('waqtiyya') ? `<div class="muted">${L2('Belirli vakit', 'The designated time')}: ${r.countermodel.designated_time + 1}</div>` : ''}
  </div>`;
}

async function loadAudit() {
  if (AUDIT.summary) return;
  try {
    AUDIT.summary = await getJSON('/api/audit');
  } catch { return failBox(document.getElementById('au-summary'), loadAudit); }
  renderAudit();
  loadAuditList();
  loadWitnesses();
}

function renderAuditFilters() {
  const kind = document.getElementById('au-kind'), fig = document.getElementById('au-figure');
  const k = kind.value || 'weaker', f = fig.value || '0';
  kind.innerHTML = [['weaker', 'Daha kuvvetli netîce mümkin', 'A stronger conclusion is possible'], ['refuted', 'Çürütülen', 'Refuted'], ['clashing', 'Öncülleri çelişen', 'Premises clash']]
    .map(([v, tr, en]) => `<option value="${v}">${L2(tr, en)}</option>`).join('');
  fig.innerHTML = [0, 1, 2, 3, 4].map(n => `<option value="${n}">${n ? L2(`${n}. şekil`, `Figure ${n}`) : L2('Bütün şekiller', 'All figures')}</option>`).join('');
  kind.value = k; fig.value = f;
}

function renderAudit() {
  const d = AUDIT.summary;
  if (!d) return;
  const names = Object.fromEntries(META.schools.map(s => [s.id, s.label]));
  const rows = [
    ['productive', 'Makinenin müntic saydığı darblar', 'Moods the machine calls productive'],
    ['confirmed', 'İspatlanan', 'Proved'],
    ['refuted', 'Çürütülen', 'Refuted'],
    ['clashing', 'Öncülleri birlikte doğru olamayan', 'Premises cannot both be true'],
    ['weaker', 'Daha kuvvetli bir netîce mümkin olan', 'A stronger conclusion is possible'],
    ['unlisted', 'Makinenin akîm saydığı, fakat netîce veren', 'Called sterile, yet something follows'],
  ];
  const ids = Object.keys(d.schools);
  const conv = d.schools;
  document.getElementById('au-summary').innerHTML = `
    <table class="proof-table"><thead><tr><th></th>${ids.map(i => `<th>${esc(names[i] || i)}</th>`).join('')}</tr></thead><tbody>
      ${rows.map(([k, tr, en]) => `<tr><td>${L2(tr, en)}</td>${ids.map(i => `<td>${conv[i][k].toLocaleString(UI_LANG)}</td>`).join('')}</tr>`).join('')}
      <tr><td>${L2('Çürütülen akisler', 'Refuted conversions')}</td>${ids.map(i => `<td>${conv[i].refuted_conversions.length}</td>`).join('')}</tr>
    </tbody></table>
    <div class="citation-box"><strong>${L2('Zarûriyye-i mutlaka sâlibesi', 'The absolute necessary negative')}</strong>
      <div>${L2('v1.7’de küllî sâlibe zarûriyye bütün mezheblerde kendisi olarak aksederdi. Mevzû fiilen S olan ferdler ise bunun karşı örneği vardır; bu yüzden müteahhirîn sütununda artık dâime-i mutlaka olarak akseder. Kudemâ ve Fârâbî sütunlarında eski kâide durur. İbn Arafe’ye göre dâime sözü müteahhirînin, “kendisi gibi” sözü İbn Sînâ ile Fahreddin er-Râzî’nindir (aşağıdaki “Kâideler ve Şâhidleri”). Tahrîr ve Şemsiyye’nin kendi ibâreleri henüz karşılaştırılmadı.',
        'In v1.7 a universal negative necessary proposition converted as itself in every school. If the subject means what is actually S, that has a counterexample, so in the later school’s column it now converts to a perpetual. The earlier rule stands in the Qudamāʾ and Fārābī columns. Ibn ʿArafa ascribes the perpetual to the later logicians and “as itself” to Avicenna and Fakhr al-Dīn al-Rāzī (see “The Rules and Their Witnesses” below). The wording of the Taḥrīr and the Shamsiyya has not been compared yet.')}</div></div>
    <div class="citation-box"><strong>${L2('Fârâbî sütunu', 'The Fārābī column')}</strong>
      <div>${L2(`Burada mevzû “S olması mümkin” diye okunur. Çürütülen ${conv.farabi_imkan.refuted.toLocaleString('tr')} darbın ${conv.farabi_imkan.refuted_without_wasfi} tanesinde vasfiyye öncül yoktur; geri kalanı, vasfın bu okuyuşta nasıl anlaşılacağına dair bizim kabûlümüze bağlıdır. Kesin hüküm saymayın.`,
        `Here the subject is read as “what can be S”. Of the ${conv.farabi_imkan.refuted.toLocaleString('en')} refuted moods, ${conv.farabi_imkan.refuted_without_wasfi} have no descriptional premise; the rest depend on our own assumption about how the description is meant under that reading. Do not take them as settled.`)}</div></div>
    <p class="muted">${L2('“İspatlanan” darbların her biri için, âlem, vakit ve ferd sayısına bağlı olmayan bir ispat vardır; çürütülenlerin her biri için bir karşı örnek vardır. Bir darbın ispatını Kıyâs Kurucu sekmesinde okuyabilirsiniz. İspat, kaziyyelerin bizim verdiğimiz mânâlarına dayanır; bu mânâların kitaplardaki mânâ olduğunu göstermez.', 'Each mood counted as “proved” has a proof that does not depend on the number of worlds, times or individuals, and each refuted one has a counterexample. You can read the proof of a mood in the Qiyās Builder tab. The proofs rest on the meanings we gave the propositions; they do not show that the books meant the same.')}</p>`;
}

let WITNESSES = null;
async function loadWitnesses() {
  if (WITNESSES) return;
  try {
    WITNESSES = (await getJSON('/api/witnesses')).rules;
  } catch { return failBox(document.getElementById('wt-list'), loadWitnesses); }
  renderWitnesses();
}

function quoteHtml(q) {
  const where = q.page ? `${L2('s.', 'p.')} ${q.page}` : `${L2('Şâmile sayfası', 'Shamela page')} ${q.shamela_page}`;
  return `<div class="ar-line" lang="ar">«${esc(q.text)}»</div><div class="tr-line">${tx(q)}</div>
    <div class="muted"><a href="${esc(q.url)}" target="_blank" rel="noopener noreferrer">${esc(q.book_title)}, ${where}</a></div>`;
}

function readingText(p) {
  if (p.holds_everywhere) return L2('Her okuyuşta geçerli', 'Valid on every reading');
  if (!p.holds_on.length) return L2('Denenen hiçbir okuyuşta geçerli değil', 'Valid on none of the readings tried');
  const subjects = [...new Set(p.holds_on.map(h => h.subject))], wasfs = [...new Set(p.holds_on.map(h => h.wasf))];
  const S = { actual: L2('“S” fiilen S olan demekse', 'if “S” means what is actually S'), possible: L2('“S” S olması mümkin olan demekse', 'if “S” means what can be S') };
  const V = { ma_dama: L2('meşrûta “vasıf sürdükçe” zarûrî ise', 'the mashrūṭa is necessary while the description holds'), bi_shart: L2('meşrûta “vasıf şartıyla” zarûrî ise', 'the mashrūṭa is necessary on condition of the description') };
  return `${L2('Ancak şu okuyuşta geçerli: ', 'Valid only ')}${subjects.map(s => S[s]).join(L2(' veya ', ' or '))}${wasfs.length === 1 ? L2(' ve ', ' and ') + V[wasfs[0]] : ''}`;
}

function renderWitnesses() {
  if (!WITNESSES) return;
  const names = { shamsiyya_gelenbevi: L2('Şemsiyye / Gelenbevî', 'Shamsiyya / Gelenbevî'), qudama: L2('Kudemâ', 'Qudamāʾ'), farabi_imkan: L2('Fârâbî', 'al-Fārābī') };
  document.getElementById('wt-list').innerHTML = WITNESSES.map(r => `<details class="citation-box" ${r.id === 'nec_e' ? 'open' : ''}><summary><strong>${tx(r.title)}</strong></summary>
    ${r.positions.map((p, i) => `<div style="margin-top:10px;"><div><strong>${tx(p.holders)}</strong>: ${tx(p.result)}</div>
      ${i && p.quote.text === r.positions[i - 1].quote.text ? '' : quoteHtml(p.quote)}
      <div>${L2('Makinede', 'In the machine')}: ${p.agrees.length ? p.agrees.map(s => `<span class="badge">${esc(names[s] || s)}</span>`).join(' ') : L2('hiçbir sütun', 'no column')}</div>
      <div>${L2('Denetleyici', 'Checker')}: ${readingText(p)}</div></div>`).join('')}
    ${r.why ? `<div style="margin-top:10px;"><strong>${L2('Metindeki gerekçe', 'The reason given in the text')}</strong>${quoteHtml(r.why)}</div>` : ''}
    ${r.note ? `<p class="muted" style="margin:10px 0 0;">${tx(r.note)}</p>` : ''}</details>`).join('');
}

async function loadAuditList() {
  const v = (id) => encodeURIComponent(document.getElementById(id).value);
  try {
    AUDIT.list = await getJSON(`/api/audit/list?school=${v('au-school')}&kind=${v('au-kind')}&figure=${v('au-figure')}&limit=60`);
  } catch { return failBox(document.getElementById('au-list'), loadAuditList); }
  renderAuditList();
}

function renderAuditList() {
  const d = AUDIT.list;
  if (!d) return;
  const box = document.getElementById('au-list');
  if (!d.total) { box.innerHTML = `<p class="muted">${L2('Bu seçimde ihtilâf yok.', 'No disagreement for this choice.')}</p>`; return; }
  box.innerHTML = `<p class="muted">${L2(`${d.total} darbdan ${d.rows.length} tanesi gösteriliyor.`, `Showing ${d.rows.length} of ${d.total} moods.`)}</p>
    <table class="proof-table"><thead><tr><th>${L2('Şekil', 'Figure')}</th><th>${L2('Suğrâ', 'Minor')}</th><th>${L2('Kübrâ', 'Major')}</th><th>${L2('Makine', 'Machine')}</th><th>${L2('Denetleyici', 'Checker')}</th><th></th></tr></thead><tbody>
    ${d.rows.map((r, i) => `<tr><td>${r.mood[0]}</td><td>${claimText(r.mood.slice(1, 3))}</td><td>${claimText(r.mood.slice(3, 5))}</td>
      <td>${r.claimed ? claimText(r.claimed) : '—'}</td>
      <td>${r.strongest ? r.strongest.map(claimText).join('<br>') + (r.depends_on_mashruta_reading ? `<div class="muted">${L2('meşrûtanın okunuşuna bağlı', 'depends on how mashrūṭa is read')}</div>` : '') : r.claimed ? L2('Karşı örnek var', 'Has a counterexample') : L2('Öncüller çelişir', 'Premises clash')}</td>
      <td><button class="repair-btn" data-row="${i}">${L2('Aç', 'Open')}</button></td></tr>`).join('')}</tbody></table>`;
  const school = document.getElementById('au-school').value;
  box.querySelectorAll('button[data-row]').forEach(b => b.addEventListener('click', () => {
    const [figure, minor_form, minor_modality, major_form, major_modality] = d.rows[Number(b.dataset.row)].mood;
    loadIntoQiyasBuilder({ school, figure, minor_form, minor_modality, major_form, major_modality, subject: 'S', middle: 'M', predicate: 'P' });
  }));
}
