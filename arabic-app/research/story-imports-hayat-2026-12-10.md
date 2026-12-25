# New stories imported from Ḥayāt al-Ṣaḥāba — 2026-12-10 (v371-H)

The owner (2026-12-10): «Hayat al-Sahaba also kind of good resource». **25 story spans**, saved VERBATIM (كما هو) from Muḥammad Yūsuf
al-Kāndhlawī's «حياة الصحابة». This wave only IMPORTS: nothing is analysed (no iʿrāb, vowelling, glossary or package under `content/samples`).

- **The book**: Shamela book **8528** (https://shamela.ws/book/8528), «حياة الصحابة», محمد يوسف بن محمد إلياس بن محمد إسماعيل الكاندهلوي
  (ت ١٣٨٤ هـ / 1965). The edition as Shamela names it: «حققه، وضبط نصه، وعلق عليه: الدكتور بشار عوّاد معروف» — مؤسسة الرسالة، بيروت، ط ١،
  ١٤٢٠ هـ / ١٩٩٩ م، ٥ أجزاء، «ترقيم الكتاب موافق للمطبوع». The e-text is Shamela pages 1–1779 = printed 1:33 to 4:205; it has **no footnotes**,
  and it **stops at 4:205 inside bāb 12** (the end of vol. 4 and vol. 5 are not in it; its last page gives its last heading and paragraph twice).
  Page 1041 (the opening of vol. 3) has no printed number. All 1779 pages were fetched one at a time with pauses and cached in the scratchpad.
- **Table of contents**: `research/sources/hayat-al-sahaba-toc.json` — 765 headings from Shamela's side-menu (every page's menu merged), each with
  its Shamela page, vol:page and bāb, plus the 12 bābs as the text gives them (bāb 6 «باب الجهاد» has no number in the text; Shamela's menu has
  no heading after 4:5, so in vol. 4 only the bāb headings place a passage).
- **Where**: `research/sources/hayat-<slug>-src.txt` (one per story, the house header: book, author, edition, Shamela number, vol/page, bāb,
  the heading line before the span, «كما هو»); the manifest `research/story-imports-hayat-2026-12-10.json`; the builder
  `tools/authoring/story_imports_hayat_v371.py` (with its spec `story_imports_hayat_v371.json`; run with `python3 -I`, the cache folder as
  argument) regenerates all of them.
- **How a span was chosen**: one short, self-contained narration, 60–250 words, ONE contiguous run of whole paragraphs of the book — from the
  compiler's «أخرج …» to the end of his source line («كذا في …»، «قال الهيثمي …»). The source line is part of the span: it is how this book quotes.
  Nothing joined, abridged or corrected; no vowel added or removed; the inline verse references «(التوبة: ٧٩)» stand as printed. Passages that
  are only rulings, lists or long speeches were passed over, and so were two narrations unsuitable for children (ʿUmar and the burnt slave-girl,
  2:341; ʿAlī's armour with its harsh ḥadīth on dhimmīs, 1:274).

| # | Title (proposed) | Slug | Bāb | Source (vol:page) | Words | Level |
|---|---|---|---|---|---|---|
| 1 | أَنْتَ مَعَ مَنْ أَحْبَبْتَ — You are with those you love | `hayat-anta-maa-man-ahbabta` | 9 | 3:15 | 74 | 2 |
| 2 | سَلْمَانُ يَسُفُّ الْخُوصَ — Salmān weaving palm-leaves | `hayat-salman-wa-qudama` | 10 | 3:346 | 76 | 2 |
| 3 | طَعَامُ يَوْمِ الْجُمُعَةِ — The Friday meal | `hayat-taam-al-jumua` | 3 | 1:389–390 | 74 | 3 |
| 4 | سَلْمَانُ فِي الْمَدْبَغَةِ — Salmān at the tannery | `hayat-salman-fi-al-madbagha` | 10 | 3:346 | 77 | 3 |
| 5 | اجْلِسُوا — Sit down | `hayat-ibn-rawaha-yajlis` | 9 | 3:66–67 | 78 | 3 |
| 6 | فَمَا تَصْنَعُونَ بِالْحَيَاةِ بَعْدَهُ؟ — What will you do with life after him? | `hayat-anas-ibn-al-nadr` | 6 | 2:126 | 82 | 3 |
| 7 | رَبِحَ صُهَيْبٌ — Ṣuhayb has profited | `hayat-hijrat-suhayb` | 4 | 1:438 | 90 | 3 |
| 8 | خَيْطُ حَارِثَةَ — Ḥāritha's thread | `hayat-haritha-wa-al-miskin` | 8 | 2:430–431 | 92 | 3 |
| 9 | قَصْعَةُ الصُّفَّةِ — The bowl of the Ṣuffa | `hayat-juu-abi-hurayra` | 3 | 1:379–380 | 103 | 3 |
| 10 | سَوْطُ ثَوْبَانَ — Thawbān's whip | `hayat-thawban-wa-al-sawt` | 8 | 2:531–532 | 124 | 3 |
| 11 | بُكَاءُ الْحَبَشِيِّ — The Abyssinian weeps | `hayat-al-habashi-yabki` | 10 | 3:422–423 | 89 | 4 |
| 12 | إِبِلُ ابْنِ أَمِيرِ الْمُؤْمِنِينَ — The camels of the Commander's son | `hayat-ibil-ibn-umar` | 8 | 2:510 | 103 | 4 |
| 13 | صَاعُ أَبِي عَقِيلٍ — Abū ʿAqīl's measure of dates | `hayat-abu-aqil` | 8 | 2:410 | 108 | 4 |
| 14 | لَا أُبَالِي إِذَا سَلِمْتَ — I do not mind, if you are safe | `hayat-al-ansariyya-yawm-uhud` | 9 | 3:35–36 | 109 | 4 |
| 15 | نَخْلَةٌ فِي الْجَنَّةِ — A palm tree in Paradise | `hayat-abu-al-dahdah` | 8 | 2:413 | 117 | 4 |
| 16 | اسْتَأْذَنْتُ ثَلَاثًا — I asked leave three times | `hayat-abu-musa-yastadhin` | 9 | 3:275 | 122 | 4 |
| 17 | ابْنُ الْأَكْرَمَيْنِ — Son of the two noblest | `hayat-al-misri-wa-ibn-amr` | 7 | 2:337–338 | 135 | 4 |
| 18 | أُمُّ أَبِي هُرَيْرَةَ — Abū Hurayra's mother | `hayat-umm-abi-hurayra` | 1 | 1:227–228 | 142 | 4 |
| 19 | دُلُّونِي عَلَى السُّوقِ — Show me the market | `hayat-abd-al-rahman-wa-sad` | 5 | 1:459 | 157 | 4 |
| 20 | بَيْعَةُ أَبِي ذَرٍّ — Abū Dharr's pledge | `hayat-bayat-abi-dharr` | 2 | 1:285 | 129 | 5 |
| 21 | بِنْتُ خُفَافٍ — The daughter of Khufāf | `hayat-bint-khufaf` | 8 | 2:425 | 138 | 5 |
| 22 | ضِمَادٌ يَسْمَعُ الْكَلِمَاتِ — Ḍimād hears the words | `hayat-dimad` | 1 | 1:85–86 | 173 | 5 |
| 23 | الْأُصَيْرِمُ — al-Uṣayrim | `hayat-al-usayrim` | 6 | 2:99–100 | 194 | 5 |
| 24 | بِطَاقَةُ عُمَرَ إِلَى النِّيلِ — ʿUmar's card to the Nile | `hayat-nil-misr` | 11 | 4:22–23 | 187 | 6 |
| 25 | أَبُو مِعْلَقٍ وَاللِّصُّ — Abū Miʿlaq and the robber | `hayat-abu-muallaq` | 12 | 4:205 | 191 | 6 |

Bābs: 1 الدعوة · 2 البيعة · 3 تحمل الشدائد · 4 الهجرة · 5 النصرة · 6 الجهاد · 7 اجتماع الكلمة · 8 الإنفاق · 9 الخروج عن الشهوات النفسانية ·
10 الأخلاق والشمائل · 11 الإيمان بالغيب · 12 الاجتماع على الصلوات — every bāb of the e-text has at least one story. Levels (proposals, by reading:
length, the source line's weight, rare words, conditionals and oaths, Qurʾān inside): 2 (2) · 3 (8) · 4 (9) · 5 (4) · 6 (2). None at Level 1.

**The classical sources the book names** (copied exactly into each story's `sources_named`): al-Bukhārī («الشيخان» / «أخرج البخاري») in 5 stories,
Muslim 4, Aḥmad 6, al-Ṭabarānī 5, Abū Nuʿaym («الحلية»، «المعرفة») 4, Ibn Saʿd (named beside others) 3, Ibn ʿAsākir 3, Ibn Isḥāq 2, Ibn Ḥibbān, al-Bayhaqī,
Ibn Mardawayh, Ibn ʿAbd al-Ḥakam, Saʿīd ibn Manṣūr, Ibn Abī Shayba, Abū ʿUbayd («الأموال»), al-Lālakāʾī, Ibn Abī al-Dunyā («مجابو الدعوة»),
al-Ḥākim, al-Baghawī, al-Nasāʾī, Ibn Māja, Abū Dāwūd. The compiler mostly quotes them THROUGH a later collection, which he names at the end:
«كذا في البداية» (Ibn Kathīr) 4, «كذا في الترغيب» (al-Mundhirī) 5, «الإصابة» (Ibn Ḥajar) 5, «الكنز / المنتخب» (al-Muttaqī's
Kanz al-ʿUmmāl and its Muntakhab) 6, «التفسير لابن كثير» 2, and al-Haythamī's grading («قال الهيثمي») 3. Each story's `classical_sources` says it in
one line.

**Qurʾān and ḥadīth inside** (each in the manifest with its reference; every ḥadīth reference is flagged «to be checked by the hoca»): al-Tawba
9:79 (Abū ʿAqīl), {وقودها الناس والحجارة} al-Baqara 2:24 / al-Taḥrīm 66:6 (the Abyssinian, with a ḥadīth qudsī); the Prophet's words in 15
stories («أنت مع من أحببت»، «ربح صهيب»، «أولم ولو بشاة»، «إذا استأذن أحدكم …»، «من تكفل لي …»، «مناولة المسكين …» and others).

**Nothing twice.** Every span was checked by 5-word runs (letters only, the formulae left aside) against every `research/sources/*.txt` and the
tokens of every package: **no span shares a run with any imported story** (the 29 tabaqat-/siyar- spans of v371-I, the 8 older ones) **or any
package**, and the 25 share nothing with each other beyond formulae (the shahāda, «وأخرجه أبو نعيم في الحلية»). Khabars the shelf's whole-book sources also hold (not imported as stories there — a later wave
should take only one telling): «دلوني على السوق» = Ibn Saʿd 3:93 (tabaqat-ibn-sad-src.txt line 9415) and the «صور من حياة الصحابة» / Nadwī
sources; «أم أبي هريرة» = Ibn Saʿd 4:244 and the «صور» source; Anas ibn al-Naḍr's words = the Nadwī Sīra source (its Uḥud chapter, not in
the Nadwī package's chapters 101–112).

**Rights** (stated plainly, no legal conclusion): the compiler died in 1384 AH / 1965. The edition is Bashshār ʿAwwād Maʿrūf's (Risāla 1999),
who edited, vowelled and annotated it; neither the Shamela card nor the e-text says anything further about rights. The narrations are
quotations from classical works, each named by the compiler; the selection, arrangement, bāb and section headings and linking remarks are
the compiler's; the partial vowelling and the inline verse references are most likely the editor's. Nothing of the editor's notes is imported
(the e-text has none). Whether the edition may be used is for the owner to decide.

**Misprints noted, not fixed** (per story in the manifest's `notes`): «فدعُ الله»، «لا آله» (Abū Hurayra's mother); «فجعلت سقط» (the Ṣuffa);
«أُليها» (Friday meal); «خذ السوط ضرب»، «فلما أقلع عنه حتى تمنينا» (the Egyptian); «أخرج أحد» for أحمد (Abū al-Daḥdāḥ); «شهد أبها»
(Khufāf); «يا عبد الله بن عر» (the camels); «وروسله»، «أحبب» (Anas); «قال الهيثيم» (the Anṣāriyya); «قالت: ما منعك» (Abū Mūsā); «هذا الشعر»
for الشهر (the Nile); «فاتلك» for قاتلك (Abū Miʿlaq).

**What failed or was left**: nothing was refused — shamela.ws answered every request (1779 pages + the card + the author page). The e-text
ends at 4:205, so nothing after it could be taken; Shamela's menu has no headings after 4:5. No second print is at hand, so no story has a
witness file.
