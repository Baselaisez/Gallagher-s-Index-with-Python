# The OOP core against the page's engines — inventory (v371-P, 2026-12-10)

The owner's list (2026-12-10) keeps «OOP's and qawaid engines» developing. The page (`prototype/reader.html`) carries the engines the
app runs; `qissa_core/` is the typed Python interpreter of the same law tables (`qissa_core/__init__.py`: «neither holds a rule the
other lacks»). This table says, engine by engine, which page engine has a Python twin and how the twin is held to it.

How it was made: every `class` / `const` of the page named `…Engine`, `…Model`, `…Analyzer`, `RootFinder`, `RuleMiner`, `Murib`, the
versioned rule blocks (`Qawaid368`, `Lamiyya371`, …) and the five ṣarf functions the other engines call (`sarfDerive`, `rubai17Derive`,
`sjMajhul`, `sjAttested`, `sjSeatHamza`); «what it does» from the comment above each; «page smoke refs» = how many times
`tools/smoke_test.js` names it (0 = no check names it — it may still run inside a generic loop, e.g. the badīʿ figures). The generator
is scratch (`…/scratchpad/v371/p/inventory_gen.py`); re-run it when an engine is added.

## Totals

| | before v371-P | after v371-P |
|---|---:|---:|
| engines in the page (this list) | 110 | 110 |
| with a Python twin, whole | 1 (`IshtiqaqEngine`) | **5** (+ `Lamiyya371`, `sjMajhul`, `sjAttested`, `sjSeatHamza` via the shared `seat`) |
| with a Python twin, in part | 1 (`IlalEngine`: the noun rules run inside `Deriver`) | **2** (`IlalEngine` + its `babOf`; `RootFinder`: its `corpusIndex`) |
| trainers only (a Python / Node script fits the page's model offline, no runtime twin) | 2 | 2 (`BabModel`, `IrabModel`) |
| no twin | 106 | **101** |
| twins compared with the page over the shelf, pinned | 1 check (`sarf_agree.py`, 10,281 words) | **2 checks** (+ «v371-P — the OOP core's twins agree»: 6 comparisons, 61,443 inputs, 0 disagreements) |
| named by no smoke check | 8 | 8 (`AmilEngine` and six badīʿ figures, run inside generic loops; `sjSeatHamza` is now exercised by «v371-P» R3) |

What the naḥw side has in Python: nothing yet (`qissa_core/core_grammar/nahw/__init__.py` is reserved). The Qawāʿid checker, the
case engine and the vowelling engine are page-only.

## The next twins, in order of value (the reasoning)

1. **The conjugator's paradigm generator (`sarfDerive` + `IlalEngine.derive`)** — the largest missing ṣarf twin: every paradigm the
   authoring kit builds (`tools/authoring/sarf_gen.py` is a separate generator, not a twin of the page). Its inputs are now in Python
   (`ShelfIndex`, `attested`, `BabLookup`), and its passive is (`PassiveVowelRule`); the cells themselves are the next step. The
   comparison is ready-made: the shelf's 2,105 stored paradigms, cell for cell (the page's `sarfAudit` already does it in JS).
2. **`RootFinder`'s root finding** (a typed form → root / form / bāb) — the analyzer's verb half; depends on 1.
3. **`HamzaEngine`** — small, table-driven, and `orthography.seat` already agrees with it on every form R3 builds; a full twin would
   let the Python builders seat every hamza the page seats.
4. **`QawaidEngine` + `Qawaid368`** — the first naḥw twin would need `SentenceAnalyzer` and `CaseEngine` first; not a one-week step.

Done in v371-P (this wave): the Lāmiyya's four rules (`sarf/lamiyya.py`), the passive vowel rule (`PassiveVowelRule`), and — as the
«next most valuable» twin — **the bāb lookup** (`sarf/bab.py`: `ShelfIndex` = `RootFinder.corpusIndex`, `attested` = `sjAttested`,
`BabLookup` = `IlalEngine.babOf`). Why the bāb lookup before the conjugator: every Form I rule of the Lāmiyya (R1, R2) and every
future conjugator twin needs the shelf's recited bāb, and without it Python could not even count the shelf against R1; it is small
enough to be done whole and proved on every root (1,205), where the conjugator would have been half-done in the time left.

## The table

| area | engine (page) | what it does | Python twin (qissa_core) | twin tested | page smoke refs |
|---|---|---|---|---|---:|
| ṣarf · model | `BabModel` | which Form I bāb a root takes — a logistic regression over the radicals (trained offline, tools/ml/train_bab.py) | trainer only: tools/ml/train_bab.py (offline) — no runtime twin | — | 18 |
| ṣarf | `IlalEngine` | iʿlāl / ibdāl / idghām of the verb as an ordered rule system over the aṣl; the shelf's Form I bāb of a root (babOf) | partly: the noun rules in sarf/rules.py (run inside Deriver); babOf → sarf/bab.py BabLookup (v371-P); the verb derivation (derive) — none | BabLookup: test_lamiyya.py + «v371-P», 1,205 roots, 0 disagreements | 27 |
| ṣarf | `IshtiqaqEngine` | derived nouns: root + wazn → the origin form, the iʿlāl steps, the surface; reads a written noun back (analysis by synthesis); the maṣdar tendency | core_grammar/sarf: Deriver (build), Analyzer (read), SemanticDeducer, LawTable — the same law table | test_sarf.py; «v371-T» sarf_agree.py, 10,281 words, 0 disagreements | 9 |
| ṣarf | `Lamiyya371` | Lāmiyyat al-Afʿāl R1–R4: the muḍāriʿ's ʿayn by class, the qiyās maṣdar, مَفْعَلَة of abundance, the hollow / فَاعَلَ past passive | sarf/lamiyya.py MudariQiyas, MasdarQiyas, MafalaBuilder, HollowPassive (v371-P) | test_lamiyya.py (the ledger's probes); «v371-P» R1 10,656 / R2 9 / R3 1,205 / R4 26,407 inputs, 0 disagreements; the shelf 824 / 835 both | 14 |
| ṣarf | `RootFinder` | a typed form → its root, form and bāb: the corpus's paradigms first (corpusIndex, the inverted bare index), then the rules | corpusIndex only → sarf/bab.py ShelfIndex (v371-P); the root finding — none | through BabLookup / shelf_r1 | 100 |
| ṣarf | `sjAttested` | which form / bāb a stored paradigm recites (its bāb line, else the two ʿayn vowels of its wazn) | sarf/bab.py attested() (v371-P) | test_lamiyya.py (through BabLookup) | 7 |
| ṣarf | `sjMajhul` | the passive built by the vowel rule «ضُمَّ أَوَّلُهُ وَكُسِرَ مَا قَبْلَ آخِرِهِ»; recognition reads it | sarf/lamiyya.py PassiveVowelRule (v371-P) | test_lamiyya.py; «v371-P», 21,961 present cells, 0 disagreements | 6 |
| ṣarf | `sjSeatHamza` | writes a built form's bare hamza on its seat (through HamzaEngine.laterSeat) | orthography.seat (shared; agrees on every مَفْعَلَة R3 builds) | «v371-P» R3 | 0 |
| ṣarf | `Bab35Engine` | the 35 doors of the augmented and quadriliteral verb: wazn, model, bināʾ, ʿalāma | — | — | 11 |
| ṣarf / imlāʾ | `HamzaEngine` | the hamza's seat (initial, middle, final) by the vowels around it | — | — | 6 |
| ṣarf | `IdghamRuleEngine` | the ʿIzzī's ruling on two twin letters (idghām wājib / jāʾiz / mumtaniʿ) from the aṣl's vowels | — | — | 6 |
| ṣarf | `IsmEngine` | the ism's kinds and the derived nouns of place, time, tool (zamanMakan, the heard tool nouns) | — | — | 45 |
| ṣarf | `JamEngine` | the broken plural: recognised by shape, built where the rules allow, refused where heard | — | — | 6 |
| ṣarf | `MaqsudEngine` | al-Maqṣūd's model roots recited through the Emsile row, the ten paradigm blocks, the bābs | — | — | 40 |
| ṣarf | `SifaEngine` | the derived adjectives (mushtaqqāt) built by rule and read by shape | — | — | 3 |
| ṣarf | `TawkidNunEngine` | the ʿIzzī's table of the heavy / light nūn of emphasis by person class | — | — | 5 |
| ṣarf | `WaznEngine` | any form → its mīzān, by conjugating ف ع ل through the same cell | — | — | 9 |
| ṣarf | `rubai17Derive` | the quadriliteral and its augmented doors (17 rows) from four letters or three + a recipe | — | — | 2 |
| ṣarf | `sarfDerive` | the conjugator: a full paradigm (māḍī, muḍāriʿ, amr, the governed and passive cells) for a root class, form and bāb | — | — | 27 |
| naḥw · model | `IrabModel` | the iʿrāb perceptron over the analyzer's features (fitted by tools/gen_irab_model.js) | trainer only: tools/gen_irab_model.js — no Python twin | — | 86 |
| naḥw | `AdabEngine` | Qawāʿid al-Iʿrāb Bāb 4: the parser's manners | — | — | 12 |
| naḥw | `AdadEngine` | the number chapter: the counted noun's gender, case and number by the number | — | — | 8 |
| naḥw | `AlamaEngine` | the signs that realize a case on a word | — | — | 10 |
| naḥw | `AmilEngine` | ʿāmil / maʿmūl: who governs whom in a sentence | — | — | 0 |
| naḥw | `AnEngine` | أَنْ the maṣdar particle or the lightened أَنَّ, by what follows | — | — | 1 |
| naḥw | `CaseEngine` | the case a word's seat settles (rafʿ / naṣb / jarr / jazm / mabnī) or silence | — | — | 67 |
| naḥw | `DabtEngine` | the vowelling engine: decides every ending and the seat of each word (the decision engine) | — | — | 463 |
| naḥw | `DamirEngine` | the pronouns: kind, person, seat | — | — | 8 |
| naḥw | `Determ361` | the deterministic post-pass on Murib's line (fixed formulas: سُقْيًا، حَمْدًا …) | — | — | 1 |
| naḥw | `FahmEngine` | the Muḥallil: a new sentence read by the same rules as the stories | — | — | 8 |
| naḥw · audit | `GrammarAudit339` | one audit of the shelf: every engine against the authored lines | — | — | 7 |
| naḥw | `HadhfEngine` | ḥadhf: the omitted words the authored line names (seats) | — | — | 39 |
| naḥw | `Huruf371` | the Ḥurūf al-Maʿānī course: a lesson per Mughnī particle, the engine's column per sense | — | — | 4 |
| naḥw | `IdafaEngine` | the iḍāfa chain; the five nouns by letter | — | — | 13 |
| naḥw | `Ilal348` | the commentaries' own reasons (taʿlīl) behind a ruling (content/rules/ilal.json) | — | — | 21 |
| naḥw | `Illa346` | every iʿrāb line explains itself: what the word is, its family, its governor, its sign | — | — | 74 |
| naḥw | `InnaEngine` | inna and its sisters: the ism, the khabar, the kaffa | — | — | 14 |
| naḥw · teaching | `IrabShopEngine` | the Avâmil lesson's four columns from the engines' verdicts | — | — | 6 |
| naḥw | `IsmFilEngine` | the ism fiʿl: a built noun with a verb's meaning | — | — | 1 |
| naḥw | `IsmKindsEngine` | the fifteen kinds of ism of the Şerḥu'l-Muġnî notes, read off the word | — | — | 3 |
| naḥw | `IstithnaEngine` | the exception: the mustathnā's case by the clause | — | — | 1 |
| naḥw | `Jumla368` | Mughnī Bāb 2 clauses against JumlaMahallEngine | — | — | 4 |
| naḥw | `JumlaMahallEngine` | the clause's maḥall (the seven with a seat, the seven without — Mughnī Bāb 2) | — | — | 9 |
| naḥw | `LazimEngine` | re-vowels the endings from the governors alone, through AlamaEngine's signs; transitivity | — | — | 28 |
| naḥw | `MaEngine` | the twelve readings of مَا, decided by the neighbours | — | — | 5 |
| naḥw | `MamnuEngine` | the diptote (mamnūʿ min al-ṣarf) and its causes | — | — | 11 |
| naḥw | `MansubEngine` | the manṣūbāt: mafʿūl muṭlaq / lahu / maʿahu / fīhi, ḥāl, tamyīz | — | — | 9 |
| naḥw | `MudmaraEngine` | the hidden أَنْ after لِ / حَتَّى / فَ / وَ / أَوْ | — | — | 1 |
| naḥw | `MuqarabaEngine` | the verbs of approach as nawāsikh | — | — | 1 |
| naḥw | `Murib` | composes the iʿrāb line of a word from the engines' verdicts | — | — | 116 |
| naḥw | `Nahw342Engine` | the naḥw books' open rules consumed (Shudhūr, Qawāʿid, Iẓhār, Kāfiya) | — | — | 26 |
| naḥw | `Nahw368` | the reviewers' most frequent corrections as post-pass rules | — | — | 5 |
| naḥw | `Nahw369` | two offices the typed path left unsaid | — | — | 7 |
| naḥw | `NidaEngine` | the vocative: the munādā's kind and case | — | — | 9 |
| naḥw · checker | `Qawaid368` | the checker reviews its own alarms (43 cited excuses) and adds five checks the audit let pass | — | — | 6 |
| naḥw · checker | `QawaidEngine` | the Qawāʿid checker: the rules a sentence must keep, read against CaseEngine's claims; seeds and a ledger | — | — | 12 |
| naḥw | `ReadingEngine` | a literal reading (en / tr) composed from the glossary along the syntax | — | — | 6 |
| naḥw | `RoleEngine` | reads a stored iʿrāb line and names the word's function (the role colours) | — | — | 14 |
| naḥw · model | `RuleMiner` | mines governor → seat rules from the authored lines and grades DabtEngine | — | — | 11 |
| naḥw · model | `SeatModel` | a naive-Bayes seat predictor over RuleMiner's features | — | — | 7 |
| naḥw | `SentenceAnalyzer` | the analyzer: a sentence → rows (peel, lexicon, paradigm cell, kind, the seats' first reading) | — | — | 354 |
| naḥw | `Sh336Engine` | the remaining Shudhūr rules (backlog §3 items 1–10) | — | — | 8 |
| naḥw | `ShartEngine` | the conditional frame: adāt, shart, jawāb, the fāʾ | — | — | 16 |
| naḥw | `ShartIsmEngine` | the conditional nouns that make two verbs jussive | — | — | 3 |
| naḥw | `SignEngine` | the iʿrāb sign's taxonomy (ḥaraka / ḥarf / ḥadhf; lafẓī / taqdīrī / maḥallī) | — | — | 35 |
| naḥw | `TaalluqEngine` | taʿalluq: what a jarr phrase / ẓarf attaches to | — | — | 20 |
| naḥw | `TaqdirEngine` | the words a sentence carries unwritten (the hidden doer, the mutaʿallaq, the omitted) | — | — | 13 |
| naḥw | `TartibEngine` | the Kāfiya's order: where fāʿil / mafʿūl and mubtadaʾ / khabar must keep their order; tanāzuʿ | — | — | 14 |
| naḥw · model | `Tashkil369` | a trained prior under the vowelling engine for a typed sentence | — | — | 14 |
| naḥw | `TawkidEngine` | tawkīd and the omitted seats | — | — | 3 |
| naḥw | `Typed368` | a sentence typed bare is vowelled first | — | — | 4 |
| naḥw | `WaqfEngine` | the pause: what the last letter becomes when one stops | — | — | 8 |
| naḥw | `WawEngine` | the wāw's kinds (ʿaṭf, ḥāl, istiʾnāf, maʿiyya, qasam …) | — | — | 5 |
| naḥw | `WujuhEngine` | Qawāʿid al-Iʿrāb Bāb 3: the faces of the particles and words with many readings | — | — | 26 |
| naḥw · model | `Yaqin369` | a certainty tier per word of a typed sentence | — | — | 10 |
| naḥw | `ZarfBinaEngine` | the built ẓurūf (إِذْ، حَيْثُ، الْآنَ، أَمْسِ …) | — | — | 1 |
| balāgha | `InshaEngine` | inshāʾ ṭalabī: the wish, the command … | — | — | 14 |
| balāgha | `IstiaraEngine` | istiʿāra: what the surface settles (aṣliyya / tabaʿiyya, tarshīḥ) | — | — | 2 |
| balāgha | `IstifhamEngine` | istifhām: what is asked | — | — | 8 |
| balāgha | `KinayaEngine` | kināya: the seats and the rungs to the lāzim | — | — | 13 |
| balāgha | `MajazEngine` | majāz: by addition, by omission, the rational majāz | — | — | 18 |
| balāgha | `QasrEngine` | qaṣr: maqṣūr and maqṣūr ʿalayh | — | — | 5 |
| balāgha | `TaqdimEngine` | taqdīm and taʾkhīr: the fronted musnad | — | — | 7 |
| balāgha | `TashbihEngine` | tashbīh: its four arkān read off the naḥw seats | — | — | 17 |
| balāgha | `WaslEngine` | faṣl and waṣl | — | — | 3 |
| badīʿ | `BadiEngine` | ṭibāq and the figures of meaning | — | — | 29 |
| badīʿ | `IqtibasEngine` | iqtibās: the received text inside a sentence | — | — | 2 |
| badīʿ | `IttiradEngine` | iṭṭirād | — | — | 1 |
| badīʿ | `JinasEngine` | jinās, by letter comparison | — | — | 8 |
| badīʿ | `KalamiEngine` | al-madhhab al-kalāmī | — | — | 0 |
| badīʿ | `LuzumEngine` | luzūm mā lā yalzam | — | — | 2 |
| badīʿ | `MubalaghaEngine` | mubālagha's receipts | — | — | 0 |
| badīʿ | `MuwazanaEngine` | muwāzana / mumāthala | — | — | 1 |
| badīʿ | `QalbEngine` | qalb of the whole line | — | — | 1 |
| badīʿ | `QawlMujibEngine` | al-qawl bil-mūjib | — | — | 0 |
| badīʿ | `RaddEngine` | radd al-ʿajuz ʿalā al-ṣadr | — | — | 5 |
| badīʿ | `SajEngine` | sajʿ: clauses and their fawāṣil | — | — | 9 |
| badīʿ | `SariqaEngine` | sariqa: how much was taken | — | — | 0 |
| badīʿ | `TajahulEngine` | tajāhul al-ʿārif | — | — | 5 |
| badīʿ | `TajridEngine` | tajrīd | — | — | 0 |
| badīʿ | `TakidEngine` | taʾkīd al-madḥ bimā yushbih al-dhamm | — | — | 4 |
| badīʿ | `TalilEngine` | ḥusn al-taʿlīl and tafrīʿ | — | — | 6 |
| badīʿ | `TashriEngine` | tashrīʿ | — | — | 0 |
| badīʿ | `TashtirEngine` | tashṭīr | — | — | 1 |
| ʿarūḍ | `ArudEngine` | the taqṭīʿ of a bayt and its baḥr | — | — | 8 |
| ʿarūḍ | `QafiyaEngine` | the rhyme's letters and vowels | — | — | 2 |
| teaching | `CatechismEngine` | the sual-cevap banks as a game and a lab | — | — | 26 |
| teaching | `DistractorEngine` | wrong options that cannot be guessed by shape | — | — | 1 |
| learning | `EloModel` | the learner's rating per skill (Elo / IRT-lite) and the item difficulty | — | — | 19 |
| teaching | `Khilaf344` | the schools' disagreements shown as such | — | — | 3 |
