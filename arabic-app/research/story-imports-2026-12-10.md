# New stories imported — 2026-12-10 (v371-I)

The owner (2026-12-10): «You have Tabaqat of Ibn al-Sa'd and Zahabi you can feed stories and engines from there also» and «You can also
increase stories from already given resources». **29 new story spans**, saved VERBATIM (كما هو) from the two given books — 17 from Ibn Saʿd's
«الطبقات الكبرى» and 12 from al-Dhahabī's «سير أعلام النبلاء». This wave only IMPORTS: nothing is analysed yet (no iʿrāb, vowelling, glossary
or package under `content/samples`); that is done later, after the engines are fixed.

- **Where**: `research/sources/<slug>-src.txt` (one per story, with the house header: book, author, volume/page, Shamela number and edition,
  «كما هو»); `research/sources/<slug>-witness.txt` for every Siyar story (the same span in the Dār al-Ḥadīth print, Shamela 22669);
  the manifest `research/story-imports-2026-12-10.json` (titles ar/tr/en proposed, vol/page, word count, proposed level with one line why,
  the people named, every Qurʾān / ḥadīth inside with its reference, the edition's rights note). Builder:
  `tools/authoring/story_imports_v371.py` (run with `python3 -I`).
- **How a span was chosen**: a short, self-contained narrative (an anecdote, a dialogue, a scene), 60–250 words counted WITH the isnād, and
  ONE contiguous span of the book — for Ibn Saʿd one khabar WHOLE with its isnād (the v358-T rule), for the Siyar one unbroken run of
  al-Dhahabī's lines (the v333 rule). Nothing joined, abridged or corrected; no vowel added or removed; al-Dhahabī's own remarks inside a
  span stand (e.g. his doubt closing «من الكلام إلى حلقة حماد»). Spans that are mostly isnād, name lists or polemic were passed over.
- **Nothing twice**: every line was checked by script against the shelf's `tabaqat-*-src.txt` (8 packages: 3:137 ×2, 3:146, 3:175, 3:180,
  3:270, 5:99, 8:196–197) and `siyar-*-src.txt` (Abū Ḥanīfa 6:390–403, Ibn al-Mubārak 8:378–387, al-Mufīd 17:344): no line is shared, and
  the new spans share no line with each other. Every line of a new file is a line of the book file (Ṭabaqāt) or of the cached page (Siyar).
- **Rights**: the classical texts are public domain. Ṭabaqāt — ed. Muḥammad ʿAbd al-Qādir ʿAṭā, Dār al-Kutub al-ʿIlmiyya, Beirut 1990: the
  matn letters only (unvowelled as the e-text is), no ḥāshiya, no editor's numbering. Siyar — Muʾassasat al-Risāla edition: the page's text
  with its own partial vowelling and footnote marks «(١)» as printed (the v333 precedent), the editors' footnotes NOT copied.

| # | Title (proposed) | Slug | Source (vol:page) | Words | Level |
|---|---|---|---|---|---|
| 1 | جَارِيَةٌ تَطِيشُ هُزَالًا — The thin girl | `tabaqat-umar-wa-jariya-hazila` | Ibn Saʿd, Ṭabaqāt 3:210 | 61 | 2 |
| 2 | فِي الْكُتَّابِ — At the Qurʾān school | `siyar-ibn-al-mubarak-fi-al-kuttab` | al-Dhahabī, Siyar 8:393 | 68 | 2 |
| 3 | فَرَسُ عُمَرَ — ʿUmar's horse | `tabaqat-shurayh-wa-faras-umar` | Ibn Saʿd, Ṭabaqāt 6:183 | 69 | 2 |
| 4 | ضَبِّيٌّ خَشِنٌ — A rough man of Ḍabba | `tabaqat-abu-ghadira-al-dabbi` | Ibn Saʿd, Ṭabaqāt 6:207 | 73 | 2 |
| 5 | وَدَائِعُ أَبِي حَنِيفَةَ — Abū Ḥanīfa's deposits | `siyar-hammad-wa-al-wadai` | al-Dhahabī, Siyar 6:403 | 62 | 3 |
| 6 | كَأَنِّي لَمْ أَسْمَعْهُ — As if I had never heard it | `tabaqat-ata-yunsitu` | Ibn Saʿd, Ṭabaqāt 6:21 | 77 | 3 |
| 7 | سَبْعَةُ آلَافِ دِرْهَمٍ — Seven thousand dirhams | `siyar-sabat-alaf-dirham` | al-Dhahabī, Siyar 8:386 | 79 | 3 |
| 8 | ابْنُ الْمُبَارَكِ فِي مَجْلِسِ مَالِكٍ — Ibn al-Mubārak in Mālik's circle | `siyar-ibn-al-mubarak-inda-malik` | al-Dhahabī, Siyar 8:420 | 84 | 3 |
| 9 | شُرَيْحٌ يَقْضِي عَلَى ابْنِهِ — Shurayḥ rules against his son | `tabaqat-shurayh-yaqdi-ala-ibnih` | Ibn Saʿd, Ṭabaqāt 6:184–185 | 87 | 3 |
| 10 | جَوْهَرُ فَاطِمَةَ — Fāṭima's jewels | `tabaqat-jawhar-fatima` | Ibn Saʿd, Ṭabaqāt 5:307 | 100 | 3 |
| 11 | اسْتُرْهُ بِثَوْبِكَ — Cover him with your garment | `tabaqat-said-wa-al-sakran` | Ibn Saʿd, Ṭabaqāt 5:104 | 101 | 3 |
| 12 | هُوَ الَّذِي يُخَاطِبُكَ — He is the one speaking to you | `siyar-ibn-al-mubarak-inda-hammad-ibn-zayd` | al-Dhahabī, Siyar 8:382–383 | 111 | 3 |
| 13 | مَفَاوِزُ تَنْقَطِعُ فِيهَا أَعْنَاقُ الْإِبِلِ — Deserts where camels' necks give out | `siyar-mafawiz-al-isnad` | al-Dhahabī, Siyar 8:400 | 86 | 4 |
| 14 | الطَّسْتُ وَالْمِنْدِيلُ — The basin and the cloth | `siyar-ibn-al-mubarak-wa-al-sufiyya` | al-Dhahabī, Siyar 8:385 | 104 | 4 |
| 15 | ابْنَةُ سَعِيدِ بْنِ الْمُسَيَّبِ — The daughter of Saʿīd ibn al-Musayyib | `tabaqat-said-yuzawwiju-ibnatahu` | Ibn Saʿd, Ṭabaqāt 5:104–105 | 109 | 4 |
| 16 | إِبْرَاهِيمُ التَّيْمِيُّ فِي السِّجْنِ — Ibrāhīm al-Taymī in prison | `tabaqat-ibrahim-al-taymi-fi-al-sijn` | Ibn Saʿd, Ṭabaqāt 6:291 | 115 | 4 |
| 17 | كِسَاءُ أَبِي حَنِيفَةَ — Abū Ḥanīfa's cloak | `siyar-kisa-abi-hanifa` | al-Dhahabī, Siyar 6:399–400 | 115 | 4 |
| 18 | إِنَّكَ غُلَامٌ مُعَلَّمٌ — You are a boy who has been taught | `tabaqat-ghulam-muallam` | Ibn Saʿd, Ṭabaqāt 3:111 | 128 | 4 |
| 19 | أَبُو حَنِيفَةَ وَالْمَنْصُورُ — Abū Ḥanīfa and al-Manṣūr | `siyar-abu-hanifa-wa-al-mansur` | al-Dhahabī, Siyar 6:401–402 | 133 | 4 |
| 20 | فَارِسٌ بِطَرَسُوسَ — A horseman at Ṭarsūs | `siyar-al-mubariz-bi-tarasus` | al-Dhahabī, Siyar 8:408–409 | 133 | 4 |
| 21 | دَارُ الطَّعَامِ — The house of food | `tabaqat-dar-al-taam` | Ibn Saʿd, Ṭabaqāt 5:294–295 | 155 | 4 |
| 22 | لَا تُعْجِلُوا صِبْيَانَكُمْ عَنِ الْفِطَامِ — Do not hurry your children's weaning | `tabaqat-umar-wa-al-fitam` | Ibn Saʿd, Ṭabaqāt 3:228–229 | 182 | 4 |
| 23 | طَعَامُ عُمَرَ — ʿUmar's food | `tabaqat-taam-umar` | Ibn Saʿd, Ṭabaqāt 3:212 | 105 | 5 |
| 24 | أُوَيْسٌ عَلَى شَطِّ الْفُرَاتِ — Uways on the bank of the Euphrates | `tabaqat-uways-ala-shatt-al-furat` | Ibn Saʿd, Ṭabaqāt 6:207 | 131 | 5 |
| 25 | عُمَرُ وَمُتَمِّمُ بْنُ نُوَيْرَةَ — ʿUmar and Mutammim ibn Nuwayra | `tabaqat-umar-wa-mutammim` | Ibn Saʿd, Ṭabaqāt 3:289 | 145 | 5 |
| 26 | عَارِيَةٌ مِنَ اللهِ — A loan from God | `tabaqat-umm-sulaym-wa-abu-talha` | Ibn Saʿd, Ṭabaqāt 5:56 | 223 | 5 |
| 27 | مِنَ الْكَلَامِ إِلَى حَلْقَةِ حَمَّادٍ — From kalām to Ḥammād's circle | `siyar-abu-hanifa-yatruku-al-kalam` | al-Dhahabī, Siyar 6:397–398 | 234 | 5 |
| 28 | يَا عَابِدَ الْحَرَمَيْنِ — O worshipper of the two sanctuaries | `siyar-ya-abid-al-haramayn` | al-Dhahabī, Siyar 8:412–413 | 122 | 6 |
| 29 | سَعِيدٌ وَالْخَلِيفَتَانِ — Saʿīd and the two caliphs | `tabaqat-said-wa-abd-al-malik` | Ibn Saʿd, Ṭabaqāt 5:97–98 | 248 | 6 |

Levels are proposals (by reading: length, the isnād's share, gharīb words, conditionals and oaths, verse or Qurʾān inside), spread
2 (4) · 3 (8) · 4 (10) · 5 (5) · 6 (2). None is proposed at Level 1: no whole khabar of these two books is that plain. The measured index
(v358-T `level.py`) can only be run once a story is vowelled and analysed.

**People and circles.** Abū Ḥanīfa and his circle (Ḥammād ibn Abī Sulaymān, his son Ḥammād, Abū Yūsuf, al-Naḍr ibn Muḥammad, al-Manṣūr);
Ibn al-Mubārak (with Ḥammād ibn Zayd, Mālik, al-Fuḍayl, the Ṣūfīs, the frontier); the Kufan judges and fuqahāʾ (Shurayḥ, Ibrāhīm al-Nakhaʿī /
al-Taymī, Uways); the Medinan fuqahāʾ (Saʿīd ibn al-Musayyib ×3, ʿAṭāʾ); the Companions (Ibn Masʿūd, ʿUmar in six stories, Umm Sulaym and Abū Ṭalḥa);
ʿUmar ibn ʿAbd al-ʿAzīz ×2.

**Qurʾān and ḥadīth inside** (each in the manifest with its reference; the ḥadīth references are flagged for the hoca to check): al-Dukhān
44:1–3, 6 (Uways); the Prophet's words in «إنك غلام معلم» and «عارية من الله»; Ibn al-Mubārak's «مفاوز» saying (also in the Muqaddima of
Ṣaḥīḥ Muslim); the ḥadīth of the dust of jihād and Āl ʿImrān 3:169 versified in «يا عابد الحرمين».

**What I could not get / left out**
- al-Dhahabī's «تذكرة الحفاظ» is not among the given resources (not in the owner's Shamela list), so nothing was taken from it.
- No second print of the Ṭabaqāt is at hand (v358-T had none either), so the 17 Ibn Saʿd files have no witness; the 12 Siyar files do.
- In the Dār al-Ḥadīth print the opening line of «فارس بطرسوس» (al-Dhahabī's «قد أسلفنا لعبد الله ما يدل على فروسيته») is absent at that
  place — noted in its witness file; the import keeps the Risāla text.
- Read and passed over: Uways and ʿUmar through Usayr ibn Jābir (6:206, 259 words — over the limit; «أويس على شط الفرات» taken instead);
  Abū Ḥanīfa choosing among the sciences (6:395–397, ≈300 words, broken by al-Dhahabī's refutations); ʿUmar at the mosque with Ubayy
  (3:223, the hard «أفكل»); ʿUmar ibn ʿAbd al-ʿAzīz and Muḥammad ibn Kaʿb (5:287 — ends in a list of ḥadīth rulings); Ibn al-Mubārak's duel
  in Byzantium (8:394, a second telling of the Ṭarsūs story).
- Abū Yūsuf's, Muḥammad ibn al-Ḥasan's and Zufar's own Siyar entries were not fetched in this wave (the Abū Ḥanīfa circle is reached
  through his own entry); they are the next candidates.
