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

| | before v371-P | after round 1 | after round 2 | after round 3 |
|---|---:|---:|---:|---:|
| engines in the page (this list) | 110 | 110 | 110 | 110 |
| with a Python twin, whole | 1 (`IshtiqaqEngine`) | 5 | **6** (+ `sarfDerive`, the conjugator; `sjSeatHamza` now its own twin, `HamzaSeat`) | 6 |
| with a Python twin, in part | 1 | 2 | **4** (`IlalEngine`, `RootFinder`, + `MaqsudEngine`'s passive and seat, `HamzaEngine.laterSeat`) | **6** (+ `CaseEngine.claim`, `SignEngine.classify`: the first naḥw twins) |
| trainers only (a Python / Node script fits the page's model offline, no runtime twin) | 2 | 2 | 2 | 2 |
| no twin | 106 | 101 | 98 | **96** |
| twins compared with the page over the shelf, pinned at 0 | 1 check | 2 checks | **3 checks** (+ «v371-P — the conjugator's twins agree»: 31,178 (root, form, bāb) items, 1.77 M cells) | **4 checks** (+ «v371-P — the case engine's twins agree»: 97,170 tokens × claim and sign class) |
| named by no smoke check | 8 | 8 | 8 | 8 |

The naḥw side's first twins landed in round 3 (`qissa_core/core_grammar/nahw/case.py`, `sign.py`) — see «Round 3» below; the plan they followed is kept after it.

## Round 2 — the conjugator's twin (`qissa_core/core_grammar/sarf/tasrif/`)

One responsibility per class: `Endings` (the fourteen ṣīghas and the governed cells), `RootClassifier` (nakilClass + sarfClassX),
`FormIConjugator` (the six bābs by class), `AugmentedConjugator` (II–X with the ibdāl of اِفْتَعَلَ and the hollow / defective / doubled
changes), `NunOfVII`, `DoubledJussive` (ʿIzzī L146–L152, Marāḥ L530–L531), `LafifMafruq` and `HamzatedAndLafif` (ʿIzzī L264–L319),
`HamzaSeat` / `TwoHamzas` / `MaqsudSeat` (the seats), `LabPassive` / `FormIPassive` (what the Sarf lab draws), behind `Conjugator`. Every
weak-letter branch carries the page's citation in its docstring. **Agreement: 0 disagreements on the first run** over every root of the shelf
(2,348) × Form I's six bābs and Forms II–X = 31,178 items (28,962 built, 20,706 with the lab's passive), every key compared; pinned at 0.
Against the books' own paradigms on the shelf (2,025 stored): 1,968 equal cell for cell, 56 differ only by the hamza-seat / final-alif spellings
the page's audit tolerates, 1 by a variant the Marāḥ allows (اِدَّخَرَ / اِذَّخَرَ). The page's departures from the books — the vowel rule's passive
muḍāriʿ of the hollow (يُبِيَعُ for يُبَاعُ), its passive māḍī of the nāqiṣ (رُمِى for رُمِيَ), R3's مَحْبَبَة for مَحَبَّة — are reproduced by default and
corrected behind `page_compat=False` (`PassiveVowelRule`, `MafalaBuilder`); listed with book and page in `research/tasrif-hoca-v371.md`.

## The next twins, in order of value

1. **`IlalEngine.derive`** (the step-by-step iʿlāl narration the Sarf ledger shows) — the conjugator now gives the outputs; the steps are next.
2. **`RootFinder`'s root finding** (a typed form → root / form / bāb): with `Conjugator` and `ShelfIndex` in Python it is a search over built cells.
3. **`HamzaEngine.analyse`** (the matn's vs the later seat, the verdicts the audit's tolerance reads).
4. ~~The first naḥw twin~~ — done in round 3 (below): `CaseEngine.claim` and `SignEngine.classify`, 0 disagreements on the shelf.
5. **The claim's oracle engines**, in order of the tokens they decide: `Murib.officeCase` and `_decidePure` (the dual / plural yāʾ, the seat),
   `RootFinder.nounFromCorpus` (a corpus lookup — data, not logic), `MamnuEngine.verdict` (the diptote), `TaalluqEngine.zarfBase328` /
   `endVowel328`, `AdadEngine.claim330`, `IsmFilEngine.read`, `DabtEngine.diptote` / `alifSeat`. Each one twinned removes an oracle field.
6. **`SentenceAnalyzer.analyze`** — the rows themselves; the twin takes them from the page today.

## Round 3: the first NAḤW twin, as built (v371-P, 2026-12-10)

- `qissa_core/core_grammar/nahw/case.py` — `CaseEngine(laws).claim(rows, i, oracle, oracles)`. Porting showed that the page's claim is **not
  organised by governor families**: it reads the WRITTEN ENDING, guarded by the neighbours and the analyzer's row, and only consults the
  governor through other engines. So the twin's classes are the claim's own stages in the page's order (`Preamble`, `ClosedClass`,
  `BuiltNouns`, `Construct`, `Neighbours`, `MoodReader`, `NounEnding`), then the three passes the page lays over `CaseEngine.claim` later in
  the file (`MaSeat` — Nahw368.maSeat with its v370 extension; `DecadeNasb` — V370; `MaNegation` — v371-E). The governor families of the plan
  are kept as the **report's** axis: every token is labelled by the rule the page's decision engine (`Murib._decidePure`) names for it.
- `qissa_core/core_grammar/nahw/sign.py` — `SignClassifier(mabni).classify(word, opt, mamnu)`, the whole of `SignEngine.classify` with
  `fix345`, `annexedTo`, `ownsTail`, `joinedAlif361`.
- The other engines the two consult are not twinned; their answers are dumped per token by the page and handed in as an **oracle**
  (named in each module's docstring). The analyzer's rows are the input, as planned.
- Agreement (`tools/case_page371.js` → `tools/case_agree.py`, check «v371-P — the case engine's twins agree»): 7,830 sentences, **97,170
  tokens, 0 disagreements** for the claim (in every stage and every family: jarr & iḍāfa 18,484, inna & kāna 3,462, the moods 7,664, the verb's
  seats 12,367, the followers 8,531, the nominal clause 6,873, built / no rule 39,789) and **0 of 97,170** for the sign class. A broken pass or
  a missing oracle shows at once (removing `MaSeat` gives 2 disagreements on the first 400 sentences; dropping the Mamnū oracle 9).
- The second gauge: the claim against the case the authored line names — 79,016 / 80,181 agree (98.5 %), pinned as a rate; the 1,165 are
  sorted in `research/case-hoca-v371.md` (79 the claim's sign reading, 118 for the hoca, the rest conventions, the reader, the analyzer).

## Plan (not code): the first NAḤW twin

**Which engine first: `CaseEngine.claim` — the case a word's seat settles — with `SignEngine.classify` under it.** Why this one:
- **It is the smallest decision that every iʿrāb consumer reads.** `QawaidEngine.audit` checks its claims, `Murib.line` writes from them, `DabtEngine`
  vowels from the same seats. A twin of it is the base the Qawāʿid checker's twin (the owner's «qawaid engines») would stand on.
- **It has an exact contract.** It answers rafʿ / naṣb / jarr / jazm, `harf`, `mabni`, or silence, and the page already separates «settled» from
  «hedged». A role reader (`RoleEngine`, `Nahw369`) answers in free text and would need a normaliser before it could be compared.
- **Its law tables already exist as data.** The governors: the jarr letters, inna's and kāna's sisters, the nawāṣib and jawāzim, in the
  ledgers and `content/rules`. The sign classes are `SignEngine`'s received Turkish tables. That is the «law table → typed interpreter» route the
  ṣarf twins took.

What it does NOT need first: the analyzer's full peel. The twin takes the page's own rows as input (`SentenceAnalyzer.analyze` → rows with w,
kind, pk, cell, lemma, root, enc, afterJarr, fused), exactly as `tools/sarf_agree.py` takes the page's word list. The analyzer is the
following twin, not a precondition.

**Interface** (`qissa_core/core_grammar/nahw/case.py`):
- `Row` — a frozen dataclass of the fields above, built from the page's JSON row.
- `Claim` — `k`: rafʿ, naṣb, jarr, jazm, harf or mabni; `by`: the governing row; `rule`: the law-table key; `cert`: exact or offered; `cite`.
- `CaseEngine(laws).claim(rows: Sequence[Row], i: int) -> Optional[Claim]`, with one class per governor family (`JarrLetter`, `Idafa`,
  `InnaSisters`, `KanaSisters`, `Nawasib`, `Jawazim`, `VerbSeats`, `Followers`), each citing its book line as `Lamiyya` does.
- `SignClassifier.classify(word, pos, kase)` — the class (the five nouns, the dual, the sound plural, the diptote, the manqūṣ / maqṣūr, built).

**How agreement is measured** (`tools/case_agree.py` + a smoke check «v37x — the case engine's twins agree»):
1. The page runs `SentenceAnalyzer.analyze` on every authored sentence of the shelf (7,830) and on the typed sentences that are not locked
   (`content/eval/typed_sentences.jsonl`, the «nahw» half — never `locked_*`, never the owner's sentences). It dumps the rows and
   `CaseEngine.claim` for every token as JSONL, chunked like the conjugator check.
2. Python claims on the same rows. The comparison is per token: (k, by, rule), with silence as a value.
3. Report agree / page-only / Python-only / differ, by governor family. Pin by `rate371` (differ / judged tokens) at the measured fraction,
   never looser. The goal is 0, the way the ṣarf twins reached it.
4. A second gauge reads the *authored* iʿrāb lines (the main source): the twin's claims against the case the line names. This uses the same
   reader `GrammarAudit339` uses, so the twin cannot be «right» only by agreeing with a wrong page. A place where page and twin agree and the
   line disagrees goes to a hoca list, as `research/tasrif-hoca-v371.md` does for the conjugator.

Order of work:
1. the jarr letter and the iḍāfa (the largest families, the simplest gates);
2. inna / kāna and their sisters;
3. the verb's moods (nawāṣib, jawāzim);
4. the verb's seats (doer, object);
5. the followers.

Each family lands only at 0 disagreements on the shelf.

## The table

| area | engine (page) | what it does | Python twin (qissa_core) | twin tested | page smoke refs |
|---|---|---|---|---|---:|
| ṣarf · model | `BabModel` | which Form I bāb a root takes — a logistic regression over the radicals (trained offline, tools/ml/train_bab.py) | trainer only: tools/ml/train_bab.py (offline) — no runtime twin | — | 18 |
| ṣarf / imlāʾ | `HamzaEngine` | the hamza's seat (initial, middle, final) by the vowels around it | partly: laterSeat → sarf/tasrif/hamza.py LaterSeat; analyse — none | through the conjugator check | 6 |
| ṣarf | `IlalEngine` | iʿlāl / ibdāl / idghām of the verb as an ordered rule system over the aṣl; the shelf's Form I bāb of a root (babOf) | partly: the noun rules in sarf/rules.py (run inside Deriver); babOf → sarf/bab.py BabLookup (v371-P); the verb derivation (derive) — none | BabLookup: test_lamiyya.py + «v371-P», 1,205 roots, 0 disagreements | 30 |
| ṣarf | `IshtiqaqEngine` | derived nouns: root + wazn → the origin form, the iʿlāl steps, the surface; reads a written noun back (analysis by synthesis); the maṣdar tendency | core_grammar/sarf: Deriver (build), Analyzer (read), SemanticDeducer, LawTable — the same law table | test_sarf.py; «v371-T» sarf_agree.py, 10,281 words, 0 disagreements | 9 |
| ṣarf | `Lamiyya371` | Lāmiyyat al-Afʿāl R1–R4: the muḍāriʿ's ʿayn by class, the qiyās maṣdar, مَفْعَلَة of abundance, the hollow / فَاعَلَ past passive | sarf/lamiyya.py MudariQiyas, MasdarQiyas, MafalaBuilder, HollowPassive (v371-P) | test_lamiyya.py (the ledger's probes); «v371-P» R1 10,656 / R2 9 / R3 1,205 / R4 26,407 inputs, 0 disagreements; the shelf 824 / 835 both | 16 |
| ṣarf | `MaqsudEngine` | al-Maqṣūd's model roots recited through the Emsile row, the ten paradigm blocks, the bābs | partly: majhul + seat → sarf/tasrif/passive.py FormIPassive, hamza.py MaqsudSeat (the lab's Form I passive); the recitation blocks — none | through «v371-P — the conjugator's twins agree» (20,706 passives) | 41 |
| ṣarf | `RootFinder` | a typed form → its root, form and bāb: the corpus's paradigms first (corpusIndex, the inverted bare index), then the rules | corpusIndex only → sarf/bab.py ShelfIndex (v371-P); the root finding — none | through BabLookup / shelf_r1 | 101 |
| ṣarf | `sarfDerive` | the conjugator: a full paradigm (māḍī, muḍāriʿ, amr, the governed and passive cells) for a root class, form and bāb | sarf/tasrif: Conjugator (FormIConjugator, AugmentedConjugator, NunOfVII, DoubledJussive, HamzatedAndLafif, RootClassifier, Endings) (round 2) | test_tasrif.py; «v371-P — the conjugator's twins agree»: 31,178 (root, form, bāb) items, 1.77 M cells, 0 disagreements; the shelf's 2,025 stored paradigms | 29 |
| ṣarf | `sjAttested` | which form / bāb a stored paradigm recites (its bāb line, else the two ʿayn vowels of its wazn) | sarf/bab.py attested() (v371-P) | test_lamiyya.py (through BabLookup) | 7 |
| ṣarf | `sjMajhul` | the passive built by the vowel rule «ضُمَّ أَوَّلُهُ وَكُسِرَ مَا قَبْلَ آخِرِهِ»; recognition reads it | sarf/lamiyya.py PassiveVowelRule (v371-P) | test_lamiyya.py; «v371-P», 21,961 present cells, 0 disagreements | 10 |
| ṣarf | `sjSeatHamza` | writes a built form's bare hamza on its seat (through HamzaEngine.laterSeat) | sarf/tasrif/hamza.py HamzaSeat + TwoHamzas (round 2) | «v371-P — the conjugator's twins agree» (every hamzated paradigm) | 0 |
| ṣarf | `Bab35Engine` | the 35 doors of the augmented and quadriliteral verb: wazn, model, bināʾ, ʿalāma | — | — | 11 |
| ṣarf | `IdghamRuleEngine` | the ʿIzzī's ruling on two twin letters (idghām wājib / jāʾiz / mumtaniʿ) from the aṣl's vowels | — | — | 6 |
| ṣarf | `IsmEngine` | the ism's kinds and the derived nouns of place, time, tool (zamanMakan, the heard tool nouns) | — | — | 45 |
| ṣarf | `JamEngine` | the broken plural: recognised by shape, built where the rules allow, refused where heard | — | — | 6 |
| ṣarf | `SifaEngine` | the derived adjectives (mushtaqqāt) built by rule and read by shape | — | — | 3 |
| ṣarf | `TawkidNunEngine` | the ʿIzzī's table of the heavy / light nūn of emphasis by person class | — | — | 5 |
| ṣarf | `WaznEngine` | any form → its mīzān, by conjugating ف ع ل through the same cell | — | — | 9 |
| ṣarf | `rubai17Derive` | the quadriliteral and its augmented doors (17 rows) from four letters or three + a recipe | — | — | 2 |
| naḥw · model | `IrabModel` | the iʿrāb perceptron over the analyzer's features (fitted by tools/gen_irab_model.js) | trainer only: tools/gen_irab_model.js — no Python twin | — | 86 |
| naḥw | `AdabEngine` | Qawāʿid al-Iʿrāb Bāb 4: the parser's manners | — | — | 12 |
| naḥw | `AdadEngine` | the number chapter: the counted noun's gender, case and number by the number | — | — | 8 |
| naḥw | `AlamaEngine` | the signs that realize a case on a word | — | — | 10 |
| naḥw | `AmilEngine` | ʿāmil / maʿmūl: who governs whom in a sentence | — | — | 0 |
| naḥw | `AnEngine` | أَنْ the maṣdar particle or the lightened أَنَّ, by what follows | — | — | 1 |
| naḥw | `CaseEngine` | the case a word's seat settles (rafʿ / naṣb / jarr / jazm / mabnī) or silence | claim → nahw/case.py CaseEngine (Preamble, ClosedClass, BuiltNouns, Construct, Neighbours, MoodReader, NounEnding + the passes MaSeat, DecadeNasb, MaNegation) (round 3); the other engines it consults arrive as an oracle; laMudaf330 / humanCase — none | test_case.py; «v371-P — the case engine's twins agree»: 97,170 tokens, 0 disagreements; the authored lines 79,016 / 80,181 (research/case-hoca-v371.md) | 67 |
| naḥw | `DabtEngine` | the vowelling engine: decides every ending and the seat of each word (the decision engine) | — | — | 463 |
| naḥw | `DamirEngine` | the pronouns: kind, person, seat | — | — | 8 |
| naḥw | `Determ361` | the deterministic post-pass on Murib's line (fixed formulas: سُقْيًا، حَمْدًا …) | — | — | 1 |
| naḥw | `FahmEngine` | the Muḥallil: a new sentence read by the same rules as the stories | — | — | 8 |
| naḥw · audit | `GrammarAudit339` | one audit of the shelf: every engine against the authored lines | — | — | 7 |
| naḥw | `HadhfEngine` | ḥadhf: the omitted words the authored line names (seats) | — | — | 39 |
| naḥw | `Huruf371` | the Ḥurūf al-Maʿānī course: a lesson per Mughnī particle, the engine's column per sense | — | — | 8 |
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
| naḥw | `Murib` | composes the iʿrāb line of a word from the engines' verdicts | — | — | 118 |
| naḥw | `Nahw342Engine` | the naḥw books' open rules consumed (Shudhūr, Qawāʿid, Iẓhār, Kāfiya) | — | — | 26 |
| naḥw | `Nahw368` | the reviewers' most frequent corrections as post-pass rules | — | — | 5 |
| naḥw | `Nahw369` | two offices the typed path left unsaid | — | — | 7 |
| naḥw | `NidaEngine` | the vocative: the munādā's kind and case | — | — | 9 |
| naḥw · checker | `Qawaid368` | the checker reviews its own alarms (43 cited excuses) and adds five checks the audit let pass | — | — | 6 |
| naḥw · checker | `QawaidEngine` | the Qawāʿid checker: the rules a sentence must keep, read against CaseEngine's claims; seeds and a ledger | — | — | 15 |
| naḥw | `ReadingEngine` | a literal reading (en / tr) composed from the glossary along the syntax | — | — | 6 |
| naḥw | `RoleEngine` | reads a stored iʿrāb line and names the word's function (the role colours) | — | — | 14 |
| naḥw · model | `RuleMiner` | mines governor → seat rules from the authored lines and grades DabtEngine | — | — | 11 |
| naḥw · model | `SeatModel` | a naive-Bayes seat predictor over RuleMiner's features | — | — | 7 |
| naḥw | `SentenceAnalyzer` | the analyzer: a sentence → rows (peel, lexicon, paradigm cell, kind, the seats' first reading) | — | — | 358 |
| naḥw | `Sh336Engine` | the remaining Shudhūr rules (backlog §3 items 1–10) | — | — | 8 |
| naḥw | `ShartEngine` | the conditional frame: adāt, shart, jawāb, the fāʾ | — | — | 16 |
| naḥw | `ShartIsmEngine` | the conditional nouns that make two verbs jussive | — | — | 3 |
| naḥw | `SignEngine` | the iʿrāb sign's taxonomy (ḥaraka / ḥarf / ḥadhf; lafẓī / taqdīrī / maḥallī) | classify → nahw/sign.py SignClassifier (fix345, annexed_to, owns_tail, joined_alif361) (round 3); MamnuEngine.verdict an oracle; expect / authored / audit — none | test_case.py (the page's v345 / v361 probes); «v371-P — the case engine's twins agree»: 97,170 classify calls, 0 disagreements | 35 |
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
