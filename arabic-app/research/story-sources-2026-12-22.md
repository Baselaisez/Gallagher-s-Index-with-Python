# Story sources — the owner's Shamela links, the next stories, and the sources the shelf rests on (v373-SRC, 2026-12-22)

The owner (2026-12-22): «Extracting the sources implying the stories. Finding new stories and texts from given shamel links.» This file is the
report of that work: (1) every Shamela book the repository cites, where it came from, what has been taken from it and what is left; (2) what
this round shelved; (3) every story whose text is RECEIVED, proved sentence by sentence against its source text in `research/sources/`, with the
divergences listed for the owner (the story's received wording stands in every case — no pushed story was edited); (4) the content decisions.
The machine-readable proof is `research/story-sources-proof-2026-12-22.json` (`python3 -I tools/authoring/sources_proof_v373.py --json …`).

## 1. The Shamela books, one by one

**Where the owner gave them.** The trace (`research/dev-trace-2026-11.md` l. 100, 196–199; `research/dev-trace-2026-12.md` l. 861–868) and
the waves' notes name the links the owner sent: 2026-11-26 Iqtirāḥ (14246), Khaṣāʾiṣ (9986), Ibn ʿAqīl (9904); 2026-11-27 Ibn Saʿd's
Ṭabaqāt (1686, «stories at different levels»), al-Nadwī's Sīra (9914, «ONE story with many parts»), Shudhūr's web text (6969); 2026-12-02
Mughnī (6972); 2026-12-04 the Lāmiyya's sharḥ (133416), al-maktaba.org 31618 (not identified) and a shamela.org PDF (= Jāmī's Fawāʾid);
2026-12-10 «Hayat al-Sahaba also kind of good resource» (8528). His iʿrāb sheet of 2026-12-21 (`research/owner-sentences/irab-300-2026-12-21.csv`,
column `link`) carries twelve more — read here from its TRAIN rows only (the 45 test rows are locked).

**Story sources** (books that give the shelf its stories):

| Shamela | book | came from | in `research/sources` | shelved | left |
|---|---|---|---|---|---|
| 1686 | Ibn Saʿd, «الطبقات الكبرى» (ed. ʿAṭā) | the owner, 2026-11-27 | the whole e-text `tabaqat-ibn-sad-src.txt` + 25 span files | 25 `tabaqat-*` packages (all 17 spans v371-I imported, and v358's) | the rest of the book: no further span imported yet |
| 9914 | al-Nadwī, «السيرة النبوية» | the owner, 2026-11-27 (with al-Nadwī's permission in his words) | the whole e-text (743 Shamela pp.) | ONE story, chapters 101–140 (40 chapters, 230 sentences, 3,422 tokens), printed pp. 157–183 (134–140 in round 7) | chapters 1–100 reserved (preface, Faṣl 1); from p. 174 «[إسلام أبي بكر بن أبي قحافة …:]» (printed 183) to the end — about 587 printed pages |
| 8528 | al-Kāndhlawī, «حياة الصحابة» (ed. Maʿrūf) | the owner, 2026-12-10 | 25 spans verbatim (v371-H) + the table of contents | **4 this round** (`hayat-salman-wa-qudama`, `hayat-ibn-rawaha-yajlis`, `hayat-salman-fi-al-madbagha`; round 7 `hayat-anas-ibn-al-nadr`) | 21 spans (§ 2) |
| 10906 / 22669 | al-Dhahabī, «سير أعلام النبلاء» (Risāla; Dār al-Ḥadīth the witness) | ours (v333 / v358 / v371-I) | span + witness files | 14 `siyar-*` | `siyar-abu-hanifa-yatruku-al-kalam` LEFT OUT (v372-STO: a fiqh question on divorce and menses) |
| 30089 | Raʾfat al-Bāshā, «صور من حياة الصحابة» | ours (v365-S1) | pp. 1–700 | 3 `suwar-*` | the rest of vol. 1–2 (round 7: the Anas ibn Mālik section authored, not shelved — § 2) |
| 23789 | Ibn ʿAbd Rabbih, «العقد الفريد» | ours (v365-S2) | the pages used | 2 `iqd-*` | — |
| 1025 · 12929 | al-Bakrī, «فصل المقال في شرح كتاب الأمثال» · al-Maydānī, «مجمع الأمثال» (the witness) | ours (v348-A) | span + witness files | 11 `mathal-*` | — |
| 9986 | Ibn Jinnī, «الخصائص» | the owner, 2026-11-26 («both feeder and text») | the whole book | 8 `khasais-*` readings | — |
| 151017 · 11253 · 37488 · 23785 | al-Durra's Iʿrāb al-Muʿallaqāt · al-Zawzanī · al-Tibrīzī · Ibn Qutayba's «الشعر والشعراء» | ours (2026-11-19) | the pages used | 7 `muallaqat-*` | — |
| 12828 | al-Tanūkhī, «الفرج بعد الشدة» | ours (witness) | pp. 640–643 | `muhammad-ibn-zayd-wa-al-umawi` | — |

**Grammar feeders the owner gave** (not story sources; each is used where its wave says): 6969 Sharḥ Shudhūr (whole, `sharh-shudhur-al-dhahab-src.txt`),
6972 Mughnī (whole), 133416 Baḥraq on the Lāmiyya (whole), 14246 al-Iqtirāḥ, 9904 Ibn ʿAqīl, 12024 Sharḥ al-Kāfiya al-Shāfiya, the shamela.org
Fawāʾid Ḍiyāʾiyya (EPUB); 31618 on al-maktaba.org is still unidentified.

**The owner's iʿrāb sheet** (2026-12-21; books of iʿrāb and commentary — no narrative): Makkī's Mushkil (5538, 34 train rows), Ibn Khālawayh's
Thalāthīn Sūra (13237, 34), al-ʿUkbarī's Tibyān (22928, 30), al-Naḥḥās (23587, 30) — the four taken WHOLE by v372-DATA; al-Samīn's al-Durr al-Maṣūn
(9057, 26 — its Fātiḥa only, the pilot); Abū Ḥayyān's al-Baḥr al-Muḥīṭ (23591, 21), al-Shihāb's Ḥāshiya on al-Bayḍāwī (1535, 21), al-Qasṭallānī's
Irshād al-Sārī (21716, 17), Ibn ʿĀbidīn's Radd al-Muḥtār (21613, 17), al-Qārī's Mirqāt (8176, 13), al-Kirmānī's al-Kawākib al-Darārī (13605, 8),
Ibn Nujaym's al-Baḥr al-Rāʾiq (12227, 4) — their pointer pages read by DATA's rule reader. None is a story source, so nothing is shelved from them;
they are DATA's and ML's (the sheet's test rows are locked and were not used).

## 2. Shelved this round

- **al-Nadwī, chapters 132–133** (round 6): 132 «مَبْعَثُهُ صَلَّى اللهُ عَلَيْهِ وَسَلَّمَ» — al-Nadwī's whole section: the promised day in Ramaḍān
  (his date gloss «(١٧ من رمضان، في السنة الحادية والأربعين من ميلاده، الموافق ٦ أغسطس ٦١٠ م)» kept, its numerals riding as printed), the angel at
  Ḥirāʾ, «اقرأ» three times in the Prophet's own words (ʿĀʾisha's ḥadīth), al-ʿAlaq 96:1–5 with the print's vowels (the editor's «[العلق: ١- ٥]» not
  shown), «وكان ذلك أوّل يوم من أيام النبوّة» (9 sentences, 109 tokens); 133 «فِي بَيْتِ خَدِيجَةَ … (١)» — the first paragraph of that section, the fright
  and «زمّلوني، زمّلوني» (3 sentences, 37 tokens). Level 5 (the package's).
- **Ḥayāt al-Ṣaḥāba, the first three spans** (proposed level → measured, the v358-T index): `hayat-salman-wa-qudama` 2 → **3** (8 s / 76 t),
  `hayat-ibn-rawaha-yajlis` 3 → **6** (5 s / 77 t — one 27-token sentence: the compiler's chain and the whole report before the first comma, and two
  quoted words of the Prophet), `hayat-salman-fi-al-madbagha` 3 → **5** (8 s / 77 t; the ḥadīth of the souls). Chosen because their e-text is clean
  (no misprint to keep), they are short and plain, and nothing in them is unsuitable.

- **Round 7 (the coordinator's second batch: al-Nadwī 134 onward, beginners preferred, the core engines exercised)**:
  - **al-Nadwī 134–135** — 134 «فِي بَيْتِ خَدِيجَةَ … (٢)», p. 181: Khadīja asks, he tells her; who she was; Waraqa ibn Nawfal named; the print's
    separated «و (الإنجيل)» kept as a lone «وَ» token with the bracketed name after it (5 s / 47 t; kāna ×4). 135 «… (٣)», pp. 181–182: what she
    knew of his character, why no devil or jinn could touch such a man, and her words «كلّا! والله ما يخزيك الله أبدا، إنّك لتصل الرّحم …» (ʿĀʾisha's
    ḥadīth, al-Bukhārī no. 3 — on the hoca list «TO BE CHECKED»; the print's footnote sends to its takhrīj on p. 180) — 7 s / 102 t: kāna ×3, anna
    ×3 (one with a relative noun whose ṣila is a kāna clause), inna with the slid lām, the oath and its negated answer, a passive with its deputy
    doer, the hollow and defective verbs (يُخَافُ، تُعِينُ، يَتَنَافَى، يُخْزِي، تَقْرِي). Package 35 chapters / 206 sentences / 3,174 tokens; 18 new keys
    (verbs تَنَافَى and أَخْزَى built cell by cell from the stored تَعَالَى and أَلْقَى). Then **136** «بَيْنَ يَدَيْ وَرَقَةَ بْنِ نَوْفَلٍ (١)», p. 182,
    under the editor's bracketed heading (not shown): why Khadīja spoke so, why the matter wanted a man learned in the religions, and how she took
    the Prophet to Waraqa (5 s / 59 t; lākinna with a kāna clause, kāna + a present, an + subjunctive of a hollow Form X, a nominal clause as an
    adjective; one new key خِبْرَة); **137–138** «… (٢)» and «… (٣)», pp. 182–183: Waraqa's oath «والّذي نفسي بيده إنّك لنبيّ هذه الأمة …»
    (inna with the slid lām, «لقد», four futures of the five verbs with «you» their object), the Prophet's «أو مخرجيّ هم؟!» (a sound plural annexed to
    the ya, the predicate put first), the print's detached «ب «الصّادق» وب «الأمين»» kept as lone bāʾ tokens, Waraqa's answer — «لم يأت … إلا
    عاداه النّاس» (an emptied exception) and **«وإن أدركت ذلك اليوم … نصرتك نصرا مؤزّرا» (a condition with two past verbs in the seat of jazm)** — and
    «وبدأ القرآن ينزل» (a verb of beginning); 7 + 3 s / 65 + 33 t; 4 new keys (verbs عَادَى «to show enmity» from the stored عَادَى cells, فَتَرَ،
    تَتَابَعَ); **139** «إِسْلَامُ خَدِيجَةَ … وَأَخْلَاقُهَا» (2 s / 19 t; kāna ×2, four presents in raf' as its predicates) and **140** «إِسْلَامُ عَلِيِّ بْنِ أَبِي
    طَالِبٍ، وَزَيْدِ بْنِ حَارِثَةَ …» (7 s / 72 t; a nominal ḥāl with «يَوْمَئِذٍ», kāna ×3, the five nouns, «سِنِينَ» attached to the sound plural, the
    saying «وأهل البيت أدرى بما فيه»), the two short sections under the editor's next bracketed headings; 5 new keys (verbs آزَرَ from the stored
    آخَذَ cells, هَوَّنَ). Package **40 chapters / 230 sentences / 3,422 tokens**. Level 5 (the package's).
  - `hayat-anas-ibn-al-nadr` — «فَمَا تَصْنَعُونَ بِالْحَيَاةِ بَعْدَهُ؟», 2:126: Ibn Isḥāq's report of Anas ibn al-Naḍr at Uḥud (8 s / 80 t; proposed 3,
    **measured 3.54 → Level 4** — the chain's rare names); its two dashes kept as punctuation; one new key (الْبِدَايَة). The e-text's few vowels
    («عديِّ», «ألقَوا», «قُتل») kept, ours listed in the attribution.
  - **Not shelved, for the owner**: the first Level-2 candidate, Raʾfat al-Bāshā's Anas ibn Mālik section «مَا كَادَ الرَّسُولُ الْكَرِيمُ ﷺ يَسْتَقِرُّ
    بِالْمَدِينَةِ …» (Ṣuwar 30089, printed p. 15; 8 s / 72 t; kāda, lam jazm, lam amr, inna, hollow and doubled verbs) was authored and passes its
    guard (no vowel of ours), but the Ṣuwar series' rule (one or two whole sections, 180–320 tokens in 2–4 chapters, smoke «v365-S1») does not
    take a 72-token section, and the sections after it carry e-text misprints («لَمْ يَعْرِفُهُ», «فَلْنَتْرُكُ», «مَالِكِ») — parked in
    `tools/authoring/author_suwar_ghayra_ibni_hadha.py` (it writes only with `--shelve`) for a decision. The Ḥayāt Level-2/3 spans without misprints were weighed: `hayat-hijrat-suhayb`
    prints «فخلُّوا» (a wrong ḍamma the rule would keep), `hayat-haritha-wa-al-miskin` wants a decision on its two chains («كان حارثة … - وفي رواية
    له: عن حارثة -»).

**The 21 spans left** (for the next rounds; the misprints are the e-text's, and by the rule (no correction without a witness) they would stand
in the package — the spans with none are the easier next steps):

| slug | vol:page | words | level proposed | the e-text's misprints (kept by the rule; a witness would be needed to mend them) |
|---|---|---|---|---|
| `hayat-anta-maa-man-ahbabta` — You are with those you love | 3:15 | 74 | 2 | «وروسله»، «أحبب» |
| `hayat-taam-al-jumua` — The Friday meal | 1:389–390 | 74 | 3 | «أُليها» |
| `hayat-hijrat-suhayb` — Ṣuhayb has profited | 1:438 | 90 | 3 | — |
| `hayat-haritha-wa-al-miskin` — Ḥāritha's thread | 2:430–431 | 92 | 3 | — |
| `hayat-juu-abi-hurayra` — The bowl of the Ṣuffa | 1:379–380 | 103 | 3 | «فجعلت سقط» |
| `hayat-thawban-wa-al-sawt` — Thawbān's whip | 2:531–532 | 124 | 3 | — |
| `hayat-al-habashi-yabki` — The Abyssinian weeps | 3:422–423 | 89 | 4 | — |
| `hayat-ibil-ibn-umar` — The camels of the Commander's son | 2:510 | 103 | 4 | «يا عبد الله بن عر» |
| `hayat-abu-aqil` — Abū ʿAqīl's measure of dates | 2:410 | 108 | 4 | — |
| `hayat-al-ansariyya-yawm-uhud` — I do not mind, if you are safe | 3:35–36 | 109 | 4 | «قال الهيثيم» |
| `hayat-abu-al-dahdah` — A palm tree in Paradise | 2:413 | 117 | 4 | «أخرج أحد» for أحمد |
| `hayat-abu-musa-yastadhin` — I asked leave three times | 3:275 | 122 | 4 | «قالت: ما منعك» |
| `hayat-al-misri-wa-ibn-amr` — Son of the two noblest | 2:337–338 | 135 | 4 | «خذ السوط ضرب»، «فلما أقلع عنه حتى تمنينا» |
| `hayat-umm-abi-hurayra` — Abū Hurayra's mother | 1:227–228 | 142 | 4 | «فدعُ الله»، «لا آله» |
| `hayat-abd-al-rahman-wa-sad` — Show me the market | 1:459 | 157 | 4 | — |
| `hayat-bayat-abi-dharr` — Abū Dharr's pledge | 1:285 | 129 | 5 | — |
| `hayat-bint-khufaf` — The daughter of Khufāf | 2:425 | 138 | 5 | «شهد أبها» |
| `hayat-dimad` — Ḍimād hears the words | 1:85–86 | 173 | 5 | — |
| `hayat-al-usayrim` — al-Uṣayrim | 2:99–100 | 194 | 5 | — |
| `hayat-nil-misr` — ʿUmar's card to the Nile | 4:22–23 | 187 | 6 | «هذا الشعر» for الشهر |
| `hayat-abu-muallaq` — Abū Miʿlaq and the robber | 4:205 | 191 | 6 | «فاتلك» for قاتلك |

## 3. The sources the shelf rests on — every received story proved

The proof (`tools/authoring/sources_proof_v373.py`): for each package whose attribution does not open «ORIGINAL», its source files are every
`research/sources` file its attribution names, every file named after its id, and the witnesses fetched this round; a file is read without its
comment lines, page headers and the editor's notes. A sentence is **whole** when its letters (vowels, shadda, punctuation, digits and spaces
dropped; hamza seats, alif maqṣūra and tāʾ marbūṭa folded) stand in the source's letters; otherwise its best window in the source is found and the
share of its words found there in order decides **near** (≥ 80 %, the divergences listed) or **not found**.

**Fetched this round** (Shamela answered every request): «الكافية» (122234, whole), «متن شذور الذهب» (96770, whole, vowelled), «خلاصة الأفكار
شرح مختصر المنار» (124365, whole, the matn spans marked), «مختصر القدوري» (124336, whole), Ibn Nujaym's «الأشباه والنظائر» (1666, pp. 346–361:
Abū Ḥanīfa's testament to Abū Yūsuf), al-Ṣaʿīdī's «بغية الإيضاح لتلخيص المفتاح» (10281, whole, 710 pp.). Each is in `research/sources/` with its provenance header (`research/sources/README.md`, «v373-SRC»).

<!-- proof:start -->
| story | sentences | whole | near (≥ 80 % of its words in order) | not found | source(s) |
|---|---|---|---|---|---|
| `al-kafiya` | 442 | 36 | 20 | 386 | `al-kafiya-matn-shamela-src.txt`; `kafiya-ibn-hajib-sual-cevap.txt`; `al-kafiya-matn-shamela-src.txt` |
| `al-maqamat-birgivi` | 149 | 149 | 0 | 0 | `maqamat-birgivi-src.txt` |
| `al-sira-al-nabawiyya-nadwi` | 230 | 230 | 0 | 0 | `al-sira-al-nabawiyya-nadwi-src.txt` |
| `al-usul-al-munifa` | 350 | 350 | 0 | 0 | `usul-al-munifa-src.txt` |
| `aqaid-ahl-al-sunna` | 170 | 138 | 8 | 24 | `aqaid-nasafi-matn-full.txt` |
| `bad-al-amali` | 67 | 65 | 2 | 0 | `emali-qasida-ottoman.txt` |
| `hayat-anas-ibn-al-nadr` | 8 | 8 | 0 | 0 | `hayat-anas-ibn-al-nadr-src.txt` |
| `hayat-ibn-rawaha-yajlis` | 5 | 5 | 0 | 0 | `hayat-ibn-rawaha-yajlis-src.txt` |
| `hayat-salman-fi-al-madbagha` | 8 | 8 | 0 | 0 | `hayat-salman-fi-al-madbagha-src.txt` |
| `hayat-salman-wa-qudama` | 8 | 8 | 0 | 0 | `hayat-salman-wa-qudama-src.txt` |
| `iqd-al-arabi-wa-al-amir` | 32 | 32 | 0 | 0 | `al-iqd-al-farid-src.txt`; `iqd-al-arabi-wa-al-amir-src.txt` |
| `iqd-ismun-mushtaqqun-min-ismik` | 21 | 21 | 0 | 0 | `al-iqd-al-farid-src.txt`; `iqd-ismun-mushtaqqun-min-ismik-src.txt` |
| `izhar-al-asrar` | 441 | 386 | 52 | 3 | `izhar-al-asrar-matn-lithograph.txt` |
| `kamil-abu-bakr-fi-illatihi` | 21 | 21 | 0 | 0 | `al-kamil-al-mubarrad-src.txt`; `kamil-abu-bakr-fi-illatihi-src.txt` |
| `khasais-al-irab` | 10 | 9 | 1 | 0 | `khasais-al-irab-src.txt` |
| `khasais-al-kalam-wal-qawl` | 8 | 8 | 0 | 0 | `khasais-al-kalam-wal-qawl-src.txt` |
| `khasais-al-lugha` | 14 | 14 | 0 | 0 | `khasais-al-lugha-src.txt` |
| `khasais-al-nahw` | 6 | 6 | 0 | 0 | `khasais-al-nahw-src.txt` |
| `khasais-asl-al-lugha` | 10 | 10 | 0 | 0 | `khasais-asl-al-lugha-src.txt` |
| `khasais-ilal-al-arabiyya` | 9 | 9 | 0 | 0 | `khasais-ilal-al-arabiyya-src.txt` |
| `khasais-iradat-al-arab` | 9 | 9 | 0 | 0 | `khasais-iradat-al-arab-src.txt` |
| `khasais-shajaat-al-arabiyya` | 10 | 10 | 0 | 0 | `khasais-shajaat-al-arabiyya-src.txt` |
| `kitab-al-buyu` | 15 | 2 | 2 | 11 | `mukhtasar-al-quduri-src.txt` |
| `kitab-al-kaffarat` | 10 | 1 | 0 | 9 | `mukhtasar-al-quduri-src.txt` |
| `marah-al-arwah` | 592 | 592 | 0 | 0 | `marah-al-arwah-matn.txt`; `marah-al-arwah-src.txt`; `marah-al-arwah.records.json` |
| `mathal-al-maru-yajizu` | 10 | 10 | 0 | 0 | `mathal-al-maru-yajizu-src.txt` |
| `mathal-arafatni-nasaaha-allah` | 8 | 8 | 0 | 0 | `mathal-arafatni-nasaaha-allah-src.txt` |
| `mathal-asa-al-ghuwayr-abusan` | 12 | 11 | 1 | 0 | `mathal-asa-al-ghuwayr-abusan-src.txt` |
| `mathal-asmin-kalbaka-yakulka` | 12 | 12 | 0 | 0 | `mathal-asmin-kalbaka-yakulka-src.txt` |
| `mathal-ati-al-qaws-bariha` | 16 | 16 | 0 | 0 | `mathal-ati-al-qaws-bariha-src.txt` |
| `mathal-bi-khuffay-hunayn` | 7 | 7 | 0 | 0 | `mathal-bi-khuffay-hunayn-src.txt` |
| `mathal-inda-al-sabah` | 14 | 12 | 2 | 0 | `mathal-inda-al-sabah-src.txt` |
| `mathal-istanwaqa-al-jamal` | 10 | 9 | 1 | 0 | `mathal-istanwaqa-al-jamal-src.txt` |
| `mathal-kilahuma-wa-tamran` | 7 | 6 | 1 | 0 | `mathal-kilahuma-wa-tamran-src.txt`; `mathal-kilahuma-wa-tamran-witness.txt` |
| `mathal-sabaqa-al-sayf-al-adhal` | 16 | 16 | 0 | 0 | `mathal-sabaqa-al-sayf-al-adhal-src.txt`; `mathal-sabaqa-al-sayf-al-adhal-witness.txt` |
| `mathal-wafaqa-shannun-tabaqah` | 24 | 23 | 1 | 0 | `mathal-wafaqa-shannun-tabaqah-src.txt`; `mathal-wafaqa-shannun-tabaqah-witness.txt` |
| `min-muqaddimat-al-maqsud` | 6 | 0 | 0 | 6 | — none in research/sources |
| `muallaqat-al-harith` | 89 | 89 | 0 | 0 | `muallaqat-al-harith-durra.txt`; `muallaqat-al-harith-src.txt` |
| `muallaqat-amr-ibn-kulthum` | 111 | 107 | 3 | 1 | `muallaqat-amr-ibn-kulthum-durra.txt`; `muallaqat-amr-ibn-kulthum-src.txt`; `muallaqat-amr-ibn-kulthum-zawzani.txt` |
| `muallaqat-antara` | 83 | 81 | 1 | 1 | `muallaqat-antara-src.txt` |
| `muallaqat-imri-al-qays` | 89 | 89 | 0 | 0 | `muallaqat-imri-al-qays-src.txt` |
| `muallaqat-labid` | 95 | 95 | 0 | 0 | `muallaqat-labid-durra.txt`; `muallaqat-labid-src.txt`; `muallaqat-labid-zawzani.txt` |
| `muallaqat-tarafa` | 111 | 110 | 1 | 0 | `muallaqat-tarafa-durra.txt`; `muallaqat-tarafa-src.txt`; `muallaqat-tarafa-tibrizi.txt` |
| `muallaqat-zuhayr` | 70 | 70 | 0 | 0 | `muallaqat-zuhayr-src.txt` |
| `muhammad-ibn-zayd-wa-al-umawi` | 46 | 41 | 5 | 0 | `muhammad-ibn-zayd-wa-al-umawi-src.txt`; `muhammad-ibn-zayd-wa-al-umawi-witness.txt` |
| `mukhtasar-al-manar` | 75 | 1 | 2 | 72 | `khulasat-al-afkar-mukhtasar-al-manar-src.txt (marked matn)` |
| `qisas-al-nabiyyin-1` | 597 | 0 | 0 | 597 | — none in research/sources |
| `qisas-al-nabiyyin-2` | 445 | 0 | 0 | 445 | — none in research/sources |
| `qisas-al-nabiyyin-4` | 401 | 0 | 0 | 401 | — none in research/sources |
| `shudhur-al-dhahab` | 265 | 243 | 22 | 0 | `shudhur-al-dhahab-matn-shamela-src.txt`; `shudhur-al-dhahab-qawaid.jsonl`; `shudhur-al-dhahab-src.pp94-99-web.txt`; `shudhur-al-dhahab-src.txt`; `shudhur-al-dhahab-matn-shamela-src.txt` |
| `siyar-abi-hanifa` | 35 | 35 | 0 | 0 | `siyar-abi-hanifa-src.txt` |
| `siyar-abu-hanifa-wa-al-mansur` | 16 | 16 | 0 | 0 | `siyar-abu-hanifa-wa-al-mansur-src.txt`; `siyar-abu-hanifa-wa-al-mansur-witness.txt` |
| `siyar-al-mubariz-bi-tarasus` | 11 | 11 | 0 | 0 | `siyar-al-mubariz-bi-tarasus-src.txt`; `siyar-al-mubariz-bi-tarasus-witness.txt` |
| `siyar-al-shaykh-al-mufid` | 18 | 18 | 0 | 0 | `siyar-al-shaykh-al-mufid-src.txt` |
| `siyar-hammad-wa-al-wadai` | 7 | 7 | 0 | 0 | `siyar-hammad-wa-al-wadai-src.txt`; `siyar-hammad-wa-al-wadai-witness.txt` |
| `siyar-ibn-al-mubarak-fi-al-kuttab` | 10 | 10 | 0 | 0 | `siyar-ibn-al-mubarak-fi-al-kuttab-src.txt`; `siyar-ibn-al-mubarak-fi-al-kuttab-witness.txt` |
| `siyar-ibn-al-mubarak-inda-hammad-ibn-zayd` | 14 | 14 | 0 | 0 | `siyar-ibn-al-mubarak-inda-hammad-ibn-zayd-src.txt`; `siyar-ibn-al-mubarak-inda-hammad-ibn-zayd-witness.txt` |
| `siyar-ibn-al-mubarak-inda-malik` | 8 | 8 | 0 | 0 | `siyar-ibn-al-mubarak-inda-malik-src.txt`; `siyar-ibn-al-mubarak-inda-malik-witness.txt` |
| `siyar-ibn-al-mubarak-wa-al-sufiyya` | 8 | 8 | 0 | 0 | `siyar-ibn-al-mubarak-wa-al-sufiyya-src.txt`; `siyar-ibn-al-mubarak-wa-al-sufiyya-witness.txt` |
| `siyar-ibn-al-mubarak` | 36 | 36 | 0 | 0 | `siyar-ibn-al-mubarak-fi-al-kuttab-src.txt`; `siyar-ibn-al-mubarak-fi-al-kuttab-witness.txt`; `siyar-ibn-al-mubarak-inda-hammad-ibn-zayd-src.txt`; `siyar-ibn-al-mubarak-inda-hammad-ibn-zayd-witness.txt`; `siyar-ibn-al-mubarak-inda-malik-src.txt`; `siyar-ibn-al-mubarak-inda-malik-witness.txt`; `siyar-ibn-al-mubarak-src.txt`; `siyar-ibn-al-mubarak-wa-al-sufiyya-src.txt`; `siyar-ibn-al-mubarak-wa-al-sufiyya-witness.txt`; `siyar-ibn-al-mubarak-witness.txt` |
| `siyar-kisa-abi-hanifa` | 8 | 8 | 0 | 0 | `siyar-kisa-abi-hanifa-src.txt`; `siyar-kisa-abi-hanifa-witness.txt` |
| `siyar-mafawiz-al-isnad` | 8 | 8 | 0 | 0 | `siyar-mafawiz-al-isnad-src.txt`; `siyar-mafawiz-al-isnad-witness.txt` |
| `siyar-sabat-alaf-dirham` | 8 | 8 | 0 | 0 | `siyar-sabat-alaf-dirham-src.txt`; `siyar-sabat-alaf-dirham-witness.txt` |
| `siyar-ya-abid-al-haramayn` | 10 | 10 | 0 | 0 | `siyar-ya-abid-al-haramayn-src.txt`; `siyar-ya-abid-al-haramayn-witness.txt` |
| `suwar-amirukum-faqir` | 24 | 24 | 0 | 0 | `suwar-min-hayat-al-sahaba-src.txt` |
| `suwar-bal-uqimu-maak` | 23 | 23 | 0 | 0 | `suwar-min-hayat-al-sahaba-src.txt` |
| `suwar-ma-bika-ya-umayr` | 22 | 22 | 0 | 0 | `suwar-min-hayat-al-sahaba-src.txt` |
| `tabaqat-abu-bakr-fi-al-suq` | 11 | 11 | 0 | 0 | `tabaqat-abu-bakr-fi-al-suq-src.txt` |
| `tabaqat-abu-ghadira-al-dabbi` | 11 | 11 | 0 | 0 | `tabaqat-abu-ghadira-al-dabbi-src.txt` |
| `tabaqat-ahad-ahad` | 12 | 12 | 0 | 0 | `tabaqat-ahad-ahad-src.txt` |
| `tabaqat-ata-yunsitu` | 8 | 8 | 0 | 0 | `tabaqat-ata-yunsitu-src.txt` |
| `tabaqat-dar-al-taam` | 15 | 15 | 0 | 0 | `tabaqat-dar-al-taam-src.txt` |
| `tabaqat-dhat-al-nitaqayn` | 9 | 9 | 0 | 0 | `tabaqat-dhat-al-nitaqayn-src.txt` |
| `tabaqat-ghulam-muallam` | 12 | 12 | 0 | 0 | `tabaqat-ghulam-muallam-src.txt` |
| `tabaqat-hawl-al-muttala` | 5 | 5 | 0 | 0 | `tabaqat-hawl-al-muttala-src.txt` |
| `tabaqat-ibrahim-al-taymi-fi-al-sijn` | 15 | 15 | 0 | 0 | `tabaqat-ibrahim-al-taymi-fi-al-sijn-src.txt` |
| `tabaqat-innama-ana-habashi` | 6 | 6 | 0 | 0 | `tabaqat-innama-ana-habashi-src.txt` |
| `tabaqat-jawhar-fatima` | 13 | 13 | 0 | 0 | `tabaqat-jawhar-fatima-src.txt` |
| `tabaqat-lastu-bi-khalifat-allah` | 4 | 4 | 0 | 0 | `tabaqat-lastu-bi-khalifat-allah-src.txt` |
| `tabaqat-said-ibn-al-musayyib` | 4 | 4 | 0 | 0 | `tabaqat-said-ibn-al-musayyib-src.txt` |
| `tabaqat-said-wa-abd-al-malik` | 19 | 19 | 0 | 0 | `tabaqat-said-wa-abd-al-malik-src.txt` |
| `tabaqat-said-wa-al-sakran` | 10 | 10 | 0 | 0 | `tabaqat-said-wa-al-sakran-src.txt` |
| `tabaqat-said-yuzawwiju-ibnatahu` | 10 | 10 | 0 | 0 | `tabaqat-said-yuzawwiju-ibnatahu-src.txt` |
| `tabaqat-sakrat-al-mawt` | 5 | 5 | 0 | 0 | `tabaqat-sakrat-al-mawt-src.txt` |
| `tabaqat-shurayh-wa-faras-umar` | 13 | 13 | 0 | 0 | `tabaqat-shurayh-wa-faras-umar-src.txt` |
| `tabaqat-shurayh-yaqdi-ala-ibnih` | 10 | 10 | 0 | 0 | `tabaqat-shurayh-yaqdi-ala-ibnih-src.txt` |
| `tabaqat-taam-umar` | 7 | 7 | 0 | 0 | `tabaqat-taam-umar-src.txt` |
| `tabaqat-umar-wa-al-fitam` | 20 | 20 | 0 | 0 | `tabaqat-umar-wa-al-fitam-src.txt` |
| `tabaqat-umar-wa-jariya-hazila` | 11 | 11 | 0 | 0 | `tabaqat-umar-wa-jariya-hazila-src.txt` |
| `tabaqat-umar-wa-mutammim` | 13 | 13 | 0 | 0 | `tabaqat-umar-wa-mutammim-src.txt` |
| `tabaqat-umm-sulaym-wa-abu-talha` | 22 | 22 | 0 | 0 | `tabaqat-umm-sulaym-wa-abu-talha-src.txt` |
| `tabaqat-uways-ala-shatt-al-furat` | 12 | 12 | 0 | 0 | `tabaqat-uways-ala-shatt-al-furat-src.txt` |
| `talkhis-al-miftah` | 847 | 384 | 128 | 335 | `talkhis-al-miftah-balagha.txt`; `bughyat-al-idah-talkhis-src.txt` |
| `tasrif-al-izzi` | 278 | 278 | 0 | 0 | `tasrif-al-izzi-src.txt` |
| `wasiyyat-abi-hanifa-L4` | 6 | 0 | 0 | 6 | — none in research/sources |
| `wasiyyat-abi-hanifa-samti` | 82 | 81 | 1 | 0 | `wasiyya-samti-arabic.txt` |
| `wasiyyat-abi-hanifa-L2` | 18 | 0 | 0 | 18 | — none in research/sources |
| `wasiyyat-abi-yusuf-L5` | 27 | 25 | 1 | 1 | `ashbah-ibn-nujaym-wasiyya-abi-yusuf-src.txt` |
| **all 98** | **7065** | **4494** | **255** | **2316** | |

**The divergences, story vs source** (letters only; «story → source»; the story's received wording stands — nothing was edited):

- `al-kafiya` (20): 1:s3 «والثاني» → «الثاني» · 1:s4 «والثاني» → «الثاني» · 1:s5 «اللفظ» → «لفظدر لفظ»; «او حكما» → «اوحكما» · 1:s11 «والكلام» → «منها الكلام» · 1:s12 «والاسناد» → «كبي اسناد» · 1:s15 «والاسم» → «واسم الاسم» · 1:s16 «والفعل» → «واسم الاسم» · 1:s17 «والحرف» → «الحروف الحرف» · 2:s4 «والاعراب» → «الاعراب الاعراب» · 5:s1 «اسم» → «لازم اسما الاشاره اسما» · 9:s2 «سته» → «—»; «—» → «وبالندا»; «والمنادي» → «العلم ما وضع لشي بعينه» · 10:s2 «واصولها» → «الاشيا اصولها»; «من» → «—» · 12:s1 «نحو مسلمان» → «فالمقصور ان كانت الفه عن» · 13:s5 «نحو مسلمون ومسلمين» → «فان كان اخره يا قبلها كسره» · 16:s2 «غيره» → «غير الثلاثي»; «نحو» → «مثل»; «ومستخرج» → «و مستخرج ويعمل عمل» · 17:s8 «الفاعليه» → «الفعليه» · 24:s1 «نحو» → «ك» · 29:s3 «حرف» → «فعل حروف الجر حروف» · 46:s4 «والاسناد» → «كبي اسناد» · 46:s7 «والتوابع» → «التوابع التوابع»
- `aqaid-ahl-al-sunna` (8): 2:s3 «هو» → «وهو»; «الكذب» → «—» · 5:s6 «وهو» → «يدل عليه» · 7:s2 «وقضايه» → «وقضيته» · 17:s2 «ذو» → «ذي» · 21:s1 «يجب» → «ينبغي» · 21:s3 «وولد» → «واولاد» · 41:s2 «للعشره» → «للعشر» · 45:s1 «السما» → «المسا»
- `bad-al-amali` (2): 10:s48 «وشييا» → «و شيا» · 10:s49 «كشي» → «كشيي»
- `izhar-al-asrar` (52): 1:s1 «والصلاه» → «والصلوه» · 1:s3 «ثلاثه» → «ثلثه»; «ثلاثه» → «ثلثه» · 1:s5 «ثلاثه» → «ثلثه فعل وهو ما دل» · 1:s6 «الثلاثه» → «الثلثه ومن خواصه دخول قد» · 1:s8 «الثلاثه» → «الثلثه ومن خواصه دخول التنوين» · 3:s2 «ثلاثه» → «ثلثه» · 3:s3 «لم يثبت» → «ثبت» · 3:s6 «كنت جانب» → «كلت جانبا»; «مقاما» → «مقام» · 3:s13 «الثلاثه» → «الثلثه» · 4:s2 «ثلاثه» → «ثلثه» · 4:s4 «ولها» → «ومعها لها» · 5:s10 «ثدياه حقان» → «ذا ناب حقا»; «الغاوها» → «الفا وهما» · 6:s1 «لكونها» → «لكونهما»; «الحمار» → «الاحمار» · 7:s7 «المجازاه» → «المجازات» · 9:s1 «ثلاثه» → «ثلثه» · 9:s2 «ثلاثه» → «ثلثه» · 9:s6 «وعدم» → «عديم»; «حدها» → «حد» · 10:s1 «ثلاثه» → «ثلثه» · 12:s7 «ثلاثه» → «ثلثه»; «الثلاثه» → «الثلثه» · 14:s1 «الاسم» → «اسم» · 15:s4 «ثلاثه» → «ثلثه»; «ثلاثه» → «ثلثه»; «ثلاثمايه» → «ثلثمايه» · 16:s6 «علي» → «الا» · 18:s1 «ثلاثه» → «ثلثه» · 19:s5 «الحرف العامل» → «الجر فالعامل» · 23:s3 «ضارب ومضروب» → «ضاربا ومضروبا» · 26:s3 «ثلاثه» → «ثلثه»; «ثلاثه» → «ثلثه» · 26:s4 «ثلاثه» → «ثلثه»; «اثبتت» → «اثبت»; «ثلاثه» → «ثلثه» · 39:s5 «فيكون ما» → «فتكون تابعا» · 41:s3 «زيدا» → «زيد» · 42:s5 «اتينا حكما وعلما» → «اتيناه»; «يوميذ» → «ويوميذ» · 42:s6 «منويا» → «منوي» · 49:s4 «له» → «فيجب» · 50:s2 «الثلاثه» → «الثلثه» · 51:s2 «كان» → «—» · 51:s3 «زيدا» → «زيد» · 51:s8 «ثلاثون» → «ثلثون الباب الثالث في» · 52:s3 «ثلاثه» → «ثلثه» · 52:s5 «ثلاثه» → «ثلثه» · 52:s7 «الثلاث» → «الثلث» · 57:s2 «ثلاثه» → «ثلثه»; «ثلاثه» → «ثلثه» … +12
- `khasais-al-irab` (1): 1:s8 «بالتثنيه» → «بالتثينه»
- `kitab-al-buyu` (2): 1:s3 «وخيار» → «باب خيار الشرط خيار» · 2:s2 «نقله» → «نقل ما ملكه بالعقد الاول»
- `mathal-asa-al-ghuwayr-abusan` (1): 1:s3 «الزبا» → «الزبي وذلك انها لما وجهت»
- `mathal-inda-al-sabah` (2): 1:s4 «سر» → «صر» · 1:s14 «عند» → «يري ند»
- `mathal-istanwaqa-al-jamal` (1): 1:s5 «المتلمس» → «الملتمس انشد شعره الذي يقول»
- `mathal-kilahuma-wa-tamran` (1): 1:s6 «اطعمني» → «اطمعني»
- `mathal-wafaqa-shannun-tabaqah` (1): 1:s6 «راكب» → «ركب»
- `muallaqat-amr-ibn-kulthum` (3): 7:s2 «فيختلينا» → «فتختلينا الاختلاب قطع الشي بالمخلب» · 8:s7 «متلببينا» → «متلبينا الامعان الاسراع والمبالغه في» · 15:s4 «بانا» → «لمجتدينا وانا»
- `muallaqat-antara` (1): 12:s4 «لبي» → «لبتي»
- `muallaqat-tarafa` (1): 3:s6 «نصاتها» → «نساتها»
- `muhammad-ibn-zayd-wa-al-umawi` (5): 1:s7 «فقام» → «مناف فقال» · 2:s2 «فمن» → «نعم قال امن» · 2:s5 «بهذا» → «بهاذ» · 2:s7 «للحسين» → «للحسنين» · 5:s7 «فلما» → «به معه»
- `mukhtasar-al-manar` (2): 5:s3 «ازداد» → «زاد» · 7:s2 «فعباره» → «الاستدلال بعباره»
- `shudhur-al-dhahab` (22): 9:s4 «وعلي» → «المايده و علي» · 16:s2 «قدرنه» → «قدرناه»; «ابرهم» → «ابراهيم» · 23:s3 «منها» → «—» · 24:s2 «و» → «—»; «خلق» → «خالق» · 39:s2 «ولامن» → «يترقب لامن»; «و» → «—»; «ضاحكا و» → «ضحكا» · 54:s1 «وهي» → «—» · 54:s2 «ان لا» → «الا» · 58:s2 «الكوفي والبغدادي» → «الكوفيون والبغداديون واما نحو ان مصابك» · 59:s2 «في» → «—» · 60:s2 «غيره» → «غير» · 61:s1 «ممايل» → «مماثل» · 61:s2 «والانعام» → «والانعم» · 62:s2 «جاني» → «جا» · 64:s1 «البيان» → «البيانن»; «مساكين» → «مسكين ويتبعه في اربعه من» · 64:s4 «ابراهيم» → «ابرهيم» · 65:s5 «ولكن» → «وضديهما لكن» · 66:s1 «والمهله» → «—»; «وبثم» → «وثم» · 66:s3 «ومردافه» → «ومرادفه» · 66:s5 «لنفي» → «لنقل» · 66:s7 «بالعين» → «العين» · 68:s7 «واحمر» → «—» · 68:s9 «العجميه» → «العجمه»
- `talkhis-al-miftah` (128): 1:s2 «ففصاحه» → «بليغه فصاحه» · 1:s3 «وفصاحه» → «بمعناها فصاحه» · 1:s4 «والتعقيد» → «ديمكدر تعقيد» · 2:s2 «وفي» → «وقبولا بلاغه» · 2:s3 «وعلم» → «الاول علم» · 4:s2 «وينزل» → «وكذلك ينزل» · 4:s3 «وينزل» → «وكذلك ينزل» · 6:s2 «بسبب محبتك» → «لمحبتك اي جيتك لمحبتك وانما» · 12:s3 «انت» → «من قولك» · 12:s4 «رجل» → «المستتر في» · 31:s2 «ترك» → «تعريف الوصل والفصل الوصل» · 38:s1 «الايجاز» → «تيرمكدر ايجاز» · 38:s2 «والاطناب» → «تيرمكدر اطناب» · 43:s1 «التكميل» → «تكميل وهو» · 43:s5 «والتتميم» → «تتميم وهو» · 44:s1 «الاعتراض» → «اعتراض وهو» · 45:s10 «وقد» → «انه قد» · 46:s7 «التشبيه» → «اولدي تشبيه» · 47:s6 «وهي» → «اسود فهي» · 47:s12 «صاحبه كمن» → «صاحبها في حكم من» · 48:s9 «رووسنا» → «روسنا» · 48:s15 «سالنا» → «سيلنا» · 48:s19 «والمتعدد» → «باخري المتعدد العقلي المتعدد» · 48:s20 «والمختلف» → «والمتعدد المختلف» · 48:s21 «وقد» → «الشبه قد»; «وجه الشبه» → «—» · 49:s15 «وكتشبيه» → «في تشبيه»; «جمر» → «جمره» · 49:s20 «والثاني» → «المشبه به» · 49:s21 «واذا» → «بالزايد فان» · 50:s20 «تدقق» → «تدقيق نظر» · 51:s2 «والمجاز» → «المفرد فهو» · 51:s17 «وباسم» → «الحال باسم» · 52:s8 «فالتهكم» → «في التشبيه» · 52:s15 «كقوله» → «اولديغي كبي» · 52:s16 «الغرابه» → «—» · 52:s17 «كقوله» → «اولديغي كبي» · 53:s5 «كقولك» → «في قولنا» · 53:s11 «واما» → «او الي» · 53:s15 «كقوله» → «كقول كثير» · 53:s18 «يجتمعان كقول» → «يجتمع التجريد والترشيح كما في قول» · 53:s21 «كقوله» → «ابو تمام» … +88
- `wasiyyat-abi-hanifa-samti` (1): 10:s65 «يكلفونك» → «يكلفوك وارض لهم ما رضوا»
- `wasiyyat-abi-yusuf-L5` (1): 1:s3 «اليه» → «—»
<!-- proof:end -->

**What the numbers say** (the owner's reading; nothing was edited):
- **Proved whole or nearly**: every Ṭabaqāt, Siyar, Ṣuwar, ʿIqd, Kāmil and Khaṣāʾiṣ package, the seven Muʿallaqāt,
  Marāḥ al-Arwāḥ, Taṣrīf al-ʿIzzī, al-Uṣūl al-Munīfa, al-Maqāmāt, al-Nadwī's Sīra (194 of 194) and the three new Ḥayāt packages. Their «near» rows are
  the corrections each manifest already declares (a misprint mended against a named witness — «الزبى» → «الزباء», «صر» → «سر», «أطمعني» → «أطعمني»,
  «بهاذ» → «بهذا», «للحسنين» → «للحسين» …) and the e-text's own spellings («شيأ», «فى»).
- **Badʾ al-Amālī** 65 + 2 near of 67 (the upload's «شيأ / شيئ» spellings); **the Waṣiyya to Yūsuf al-Samtī** 81 + 1 (the declared «يُكَلِّفُونَكَ»).
- **The Waṣiyya to Abū Yūsuf** (`wasiyyat-abi-yusuf-L5`, «to be checked against a critical printed edition»): against Ibn Nujaym's al-Ashbāh,
  **25 of 27 sentences whole**, 1 near (1:s3 the story has «إِلَيْهِ» the print lacks), 1 not found (1:s5 — its wording differs from the print's).
- **Shudhūr al-dhahab** (read from the owner's page images): against the vowelled matn of 96770, **243 whole, 22 near, 0 not found** — the near ones
  are spellings of the muṣḥaf the package keeps («السموات / السماوات», «الإنسن») and a few words where the two prints differ: 9:s4, 18:s1, 21:s1,
  42:s4, 51:s7, 52:s1, 58:s2 and **66:s5 «لِنَفْيِ» where 96770 has «لنقل»**, 64:s1 «مَسَاكِين» / «مسكين» — for the owner's print.
- **al-Kāfiya** (the notebook's matn): 442 sentences, of which 249 are the notebook's commentary (marked «commentary»; not the matn, so not looked
  for) and **193 presented as the matn: 34 whole, 16 near, 143 not found — 118 of the 143 are the ones marked «Restored»**: their wording is not
  Ibn al-Ḥājib's as the Shāʿir edition prints it (for example 2:s1 «The noun: some of it is declinable …», 2:s17 the six nouns). **For the owner:
  the «restored» matn sentences of al-Kāfiya are not the Kāfiya's words**; the received matn is now in `research/sources/al-kafiya-matn-shamela-src.txt`.
- **Mukhtaṣar al-Manār**: 1 whole, 2 near, 72 not found against Ibn Quṭlūbughā's own marked matn (124365). The package says so itself («Chapter 2
  onward is set from the RECEIVED matn of the Hanafi usul tradition, not from the owner's supplied page»): its definitions are the tradition's
  formulas, not the Mukhtaṣar's wording. For the owner: a decision whether to re-set it from the matn now in the tree.
- **Kitāb al-Buyūʿ / al-Kaffārāt**: 2 + 2 near of 15 / 1 of 10 found in al-Qudūrī — as their attributions say, most lines are the Hidāya's, the
  Mecelle's or our phrasing of the owner's Turkish definitions. For the owner.
- **The Talkhīṣ** (847 sentences): against the Ottoman-Turkish file it was read from alone, 307 whole; with al-Ṣaʿīdī's «بغية الإيضاح» (Shamela 10281, whole, fetched this round — the Talkhīṣ set out with al-Qazwīnī's own Īḍāḥ) **384 whole, 128 near, 335 not found**. Bughya interleaves the matn with the Īḍāḥ, so a «near» or «not found» row is not yet proof of a divergence; the rows are in the JSON for a closer reading (the package's «restored received matn» and its own example sentences are most of the 335).
- **No source text in the tree**: `qisas-al-nabiyyin-1/2/4` (1,443 sentences — al-Nadwī's «قصص النبيين للأطفال», the owner's Karachi print; the book
  is NOT on Shamela: al-Nadwī's author page there lists six other books) — for the owner: the scans, if he wants it proved; `min-muqaddimat-al-maqsud`
  (two ḥadīths quoted in the owner's Maqṣūd notes); the retellings (`wasiyyat-abi-hanifa-L2/L4`, `ashab-al-fil`, `yunus-wa-al-hut`) are the app's own
  wording and have nothing to be proved against.

## 4. Content decisions (the house's calls, and v372-STO's)

- Nothing was left out of the spans shelved this round: the four Ḥayāt spans and al-Nadwī 132–135 hold no intimate fiqh and nothing harsh.
- **Round 7, flagged and kept**: `hayat-anas-ibn-al-nadr` is a death in battle at Uḥud and repeats the men's false report «قُتل رسول الله» — the hoca
  list asks for a reader's note that the report was false; al-Nadwī 135 names «لمّة من الشيطان» and «مسّ من الجنّ» only to deny them.
- **Flagged for the owner, kept by the rule**: al-Nadwī 132 tells the angel pressing the Prophet «حتى بلغ منّي الجهد» three times and his fear, and 133
  his trembling and «لقد خشيت على نفسي» — the received sīra, told as al-Nadwī tells it; `hayat-salman-fi-al-madbagha` makes Salmān's words a marfūʿ
  ḥadīth by the compiler's note (the import's reference is on the hoca list «TO BE CHECKED»).
- **For the next rounds** (from the 21 left): `hayat-umm-abi-hurayra` (a mother's insult to the Prophet before her Islam), `hayat-al-usayrim` (death in battle), `hayat-thawban-wa-al-sawt` (a whip), `hayat-al-habashi-yabki` (the Fire) — fit for the shelf in the
  house's judgement, but each should carry a note for the owner like v372-STO's.

## 5. Left

- The Talkhīṣ: a closer reading of its 335 «not found» rows against «بغية الإيضاح» (done above only by letters).
- al-Nadwī from 141: «[إسلام أبي بكر بن أبي قحافة وفضله في الدعوة إلى الإسلام:]» (p. 183) and the first Muslims (pp. 183–).
- The 21 Ḥayāt spans (above); the rest of Ibn Saʿd; the Ṣuwar Anas section (above) once the owner decides on the series' length rule.
