# Explanations audit — where a learner meets an explanation, and in which language (2026-12-10, agent v371-X)

The owner (2026-12-10): «Turkish/English explanatories for Huruf al-Ma'ni and Alfiyyah and others has to be added to thoose current tasks.»
This table was counted by script from the files (`content/rules/*.json`, `content/grammar/*.json`, the packages, the page's `L.en` / `L.tr`
tables) on branch `tmp/s371` at commit 9d7a657, BEFORE any explanation was added. The «after» column is filled at the end of the wave (section 3).

«Both» = an English AND a Turkish text, in sentences. «One» = one language only. «Missing» = the learner sees Arabic only (or nothing).
«Terse» = both languages exist but it is a label of a few words where a sentence is needed.

## 1. The table (before)

| # | Where the learner meets it | Items | Both | One | Missing | Terse | Note |
|---|---|---:|---:|---:|---:|---:|---|
| 1a | **Alfiyya course — what a unit is about** (a summary per unit) | 72 units | 0 | 0 | 72 | — | a unit opened straight on the verses |
| 1b | Alfiyya course — **what the verses say** | 1,006 verses | 50 | 0 | 956 | — | the 50 are renderings of Ibn ʿAqīl's sentence (alfiyya.json, pending); 893 more show his Arabic sentence only; 63 show the verse alone |
| 1c | Alfiyya course — **each ruling** (the ledger's rows, Ibn ʿAqīl's own sentence) | 806 rulings | 0 | 0 | 806 | — | Arabic verbatim with its page; no en / tr |
| 1d | Alfiyya course — the book's examples | 21 examples in 10 units | 21 | 0 | 0 | 21 | the role's NAME in en / tr (a label), no sentence |
| 1e | Alfiyya course — «applied in the stories» | 72 units | 30 units (84 links) | — | 42 units | — | the story's own translation and iʿrāb line (both languages) where a link exists |
| 1f | Alfiyya course — role questions | 19 in 8 units | 19 | 0 | — | — | after an answer: the «Neden?» chain (both languages) |
| 2a | **Ḥurūf al-Maʿānī course — the particle's explanation** | 101 Mughnī entries | 37 | 0 | 64 | — | 37 lessons exist (v371-S); 64 entries have no lesson at all |
| 2b | Ḥurūf course — each sense | 254 senses (37 lessons) | 254 | 0 | 0 | 254 | a sense is a NAME (≈ 4 words: «cause, reason»; «sebep, ta'lîl») + Mughnī's Arabic line; no sentence of ours |
| 3 | **Iẓhār course — a unit's meaning** | 100 units | 75 | 0 | 25 | — | Turkish = the received tercüme (verbatim), English = ours (pending); the 25 show the matn and the notes only |
| 3b | Iẓhār course — the suʾāl–cevap questions | 39 | 39 | 0 | 0 | — | |
| 4 | **Grammar notes** (title, plain summary, explanation, question test) | 354 notes | 354 | 0 | 0 | 9 | 9 explanations under 40 Turkish words (list in 2.4); 11 plain summaries under 8 words |
| 4b | Grammar notes — worked examples | 2,143 | 2,143 | 0 | 0 | — | |
| 4c | Grammar notes — common mistakes | 916 | 916 | 0 | 0 | — | |
| 5 | **Rule texts** — the reasons (ʿilal) shown under «Neden?» and in notes | 170 | 164 | 0 | 6 | — | 6 reasons are Arabic only |
| 5b | Rule texts — kinds of ʿilla (al-Iqtirāḥ) | 24 | 24 | 0 | 0 | — | |
| 5c | Rule texts — the `ʿibārī` entries, al-Inṣāf's masāʾil (titles and both sides) | 24 + 121 | 145 | 0 | 0 | — | |
| 5d | Rule texts — the particle senses' names (harf_concepts) | 105 | 105 | 0 | 0 | 105 | names by design; see 2b |
| 6 | **«Neden?» — the roles** (name + one sentence each) | 29 roles | 29 | 0 | 0 | 0 | e.g. «Hâl — iş olurken fâilin ya da mef'ûlün durumunu anlatan.» |
| 6b | «Neden?» — the step sentences (`illa*`, `naw*` templates) | 68 strings | 68 | 0 | 0 | 0 | 16 are chip labels by design («çünkü», «mebnî»); the step sentences are full sentences in both |
| 7 | **Lab** — the 44 tools on the index | 44 tiles | 44 | 0 | 0 | 44 | a tile is the Arabic name + a one- or two-word label («Sarf», «Çözücü», «Zabt»); the Ṣarf, Analyzer and Ḍabṭ tools open on a full intro in both languages (`conjIntro`, `jumlaIntro`, `dabtIntro`) — the other tools' intros were not read one by one |
| 7b | Lab — strings inside the Ṣarf / Jumla / Ḍabṭ tools | 36 strings | 36 | 0 | 0 | — | labels where labels belong |
| 8 | All other screen strings (`L.en` / `L.tr`) | 2,015 keys | 2,015 | 0 | 0 | — | every English key has its Turkish |
| 9 | Stories — sentence translations and iʿrāb lines | 97,170 tokens | all | 0 | 0 | — | `check_i18n.py` clean |
| 10 | Catechism banks (15) | 591 items | 591 | 0 | 0 | — | |
| 11 | **Kit wording still open** (authored iʿrāb lines of the stories) | 5 wordings | — | — | — | 5 | see 2.5 — NOT changed in this wave (authored iʿrāb; the inventory rule) |

**Totals over the rows where text was missing (1a, 1b, 1c, 2a, 3, 5):** 2,255 places — both languages 326 · one language 0 · missing 1,929.
Nothing in the app exists in one language only; the gap is «Arabic only», and it sits in the three book courses.

## 2. What the numbers mean

### 2.1 Alfiyya course
A unit showed: the verses (Arabic), under each group of verses Ibn ʿAqīl's explaining sentence in Arabic («not yet translated», 50 translated),
then the ledger's 806 rulings in Arabic. A madrasa student who cannot yet read the sharḥ had no way in. 42 units had no story link; role questions 19.

### 2.2 Ḥurūf al-Maʿānī course
37 lessons of 101 Mughnī entries. Each has a 20–50-word explanation in both languages. The senses carry Mughnī's own line (Arabic) and a short
name; the prepositions' senses are «only the meaning decides».

### 2.3 Iẓhār course
75 of 100 units carry the tercüme's Turkish and our English; 25 units (bāb 1: 7, bāb 2: 10, bāb 3: 8) show the matn only.

### 2.4 Grammar notes
All 354 are bilingual. The nine shortest Turkish explanations (words en / tr): five-nouns (L2, 49 / 34), form-ii-verbs (L3, 55 / 29),
form-iv-verbs (L3, 54 / 31), form-viii-verbs (L3, 67 / 35), huruf-jarr (L1, 38 / 29), idafa-definiteness (L2, 56 / 31), imperative-amr
(L2, 48 / 19), la-nahiya (L2, 70 / 39), mulhaq-bil-jinas (L6, 39 / 32). Short is not wrong: each is a complete statement; listed for the hoca.

### 2.5 Kit wording still open (not changed — owner / hoca decides)
These are sentences of the stories' AUTHORED iʿrāb (the authoring kits write them); changing one changes the iʿrāb hash of every package that
uses it, which this wave may not do. Proposed wordings, for a decision:

| Kit | Now | Tokens | Problem | Proposal (pending) |
|---|---|---:|---|---|
| ḤĀL (en) | «… the doer's condition at the time of the action» | 54 | a ḥāl may describe the object too (ṣāḥib al-ḥāl) | «… the state of its owner (ṣāḥib al-ḥāl — here the doer) at the time of the act»; the Turkish line to be read against the same point |
| TAMYĪZ | «تَمْيِيزٌ … يُبَيِّنُ جِهَةَ التَّفْضِيلِ» | 16 | the same sentence is written on a tamyīz that is not after a comparative (a number's tamyīz) | split the kit: after أَفْعَل keep it; after a number «تَمْيِيزُ الْعَدَدِ»; else «يُبَيِّنُ إِبْهَامَ النِّسْبَةِ / الذَّاتِ» |
| NAʿT (en / tr) | the Arabic names the case, the en / tr line often does not | en 1,809 · tr 2,365 | the translation says less than the line | add the case the Arabic already states («a naʿt, in naṣb like the word it follows» / «na't, metbûu gibi mansûb») |
| KH_MUQ2 | «وَالْجَارُّ وَالْمَجْرُورُ خَبَرُ كَانَ مُقَدَّمٌ» | 103 | the jarr phrase is muta‘alliq to the omitted khabar, or is itself «in the place of naṣb» — the line names neither | «… مُتَعَلِّقَانِ بِمَحْذُوفٍ خَبَرُ كَانَ مُقَدَّمٌ» (the wording the other kits use) |
| LAHU | «اللَّامُ حَرْفُ جَرٍّ، وَالضَّمِيرُ مَبْنِيٌّ فِي مَحَلِّ جَرٍّ» | 107 | does not say what the built pronoun is built ON, nor what the phrase attaches to | «… وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ جَرٍّ» (+ the mutaʿallaq where the kit knows it) |

(Token counts: iʿrāb lines in content/ carrying that wording today.)

## 3. After the wave (2026-12-10, v371-X) — before → after

| # | Where | Items | Both: before → after | Missing: before → after | What was done |
|---|---|---:|---|---|---|
| 1a | Alfiyya — a summary per unit | 72 | 0 → **72** | 72 → 0 | ours, pending review |
| 1b | Alfiyya — what the verses say | 1,006 verses | 50 → **1,006** | 956 → 0 | 352 runs of verses, each verse in exactly one; follows Ibn ʿAqīl, his page cited; an explanation, not a translation |
| 1c | Alfiyya — each ruling (806 ledger rows) | 806 | 0 → 0 (each now points to the run of verses that explains its page) | 806 → 806 | NOT rendered one by one — the run's explanation is the ruling in plain words; the row keeps Ibn ʿAqīl's Arabic |
| 1e | Alfiyya — «applied in the stories» | 72 units | 30 → **37** units (84 → 104 links) | 42 → 35 | a second pass with the bāb's own wording, engine-proved |
| 1f | Alfiyya — role questions | — | 19 → **47** (19 on the book's examples + 28 on story sentences, 10 units) | — | asked only where the authored and the engine's line agree |
| 2a | Particles — a lesson per Mughnī entry | 101 | 37 → **101** | 64 → 0 | every entry of Mughnī's first part; khilāf named |
| 2b | Particles — each sense | 254 → 389 senses | names only (unchanged) | — | still a name + Mughnī's Arabic line: left |
| 3 | Iẓhār — a unit's meaning | 100 | 75 → **100** | 25 → 0 | the 25 are ours (marked so), the 75 stay the received tercüme |
| 5 | The reasons (ʿilal) | 170 | 164 → 164 | 6 → 6 | left |
| 7 | Lab tiles | 44 | labels (unchanged) | — | left; the three named tools already explain themselves inside |
| 11 | Kit wording | 5 | — | — | not changed (authored iʿrāb); proposals in 2.5 |

**Totals over rows 1a, 1b, 1c, 2a, 3, 5 (2,255 places): both languages 326 → 1,443; missing 1,929 → 812** — the 812 are the 806 Alfiyya ledger rows (each
now pointing to its verses' explanation) and the 6 reasons. Every new text is marked `pending-scholarly-review` and shown as «our explanation · awaiting the
teacher's review» / «açıklama bizimdir · hoca onayı bekliyor».
