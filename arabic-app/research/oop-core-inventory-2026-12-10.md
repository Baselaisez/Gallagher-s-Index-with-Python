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

| | before v371-P | after round 1 | after round 2 | after round 3 | after round 4 (v371-Q) | after round 5 (v372-OOP) | after round 6 (v373-TWIN) |
|---|---:|---:|---:|---:|---:|---:|---:|
| engines in the page (this list) | 110 | 110 | 110 | 110 | **112** (+ `Qawaid371`, written after this list was made, and `QawaidAtlas`, which the generator's name filter missed) | **113** (+ `NasikhGate`, which the name filter missed) | **114** (+ `Qawaid373`, written this round) |
| with a Python twin, whole | 1 (`IshtiqaqEngine`) | 5 | **6** (+ `sarfDerive`, the conjugator; `sjSeatHamza` now its own twin, `HamzaSeat`) | 6 | **9** (+ `QawaidEngine`, `Qawaid368`, `Qawaid371`: the Qawāʿid checker) | **14** (+ `ShartEngine`, `TaqdimEngine`, `NasikhGate`, `NidaEngine`, `LazimEngine`) | **15** (+ `Qawaid373`) |
| with a Python twin, in part | 1 | 2 | **4** (`IlalEngine`, `RootFinder`, + `MaqsudEngine`'s passive and seat, `HamzaEngine.laterSeat`) | **6** (+ `CaseEngine.claim`, `SignEngine.classify`: the first naḥw twins) | 6 | **8** (+ `IdafaEngine`'s reading: chain, notChain334, hasAl, isDefinite; `TaalluqEngine`'s ẓarf reading: zarfBase328, endVowel328, timeZarf328) | **9** (+ `SentenceAnalyzer`: `fusedJarr`; `RootFinder` gains its noun lexicon — `nounIndex` / `nounFromCorpus`, its most-asked function; `DabtEngine` gains the pass `kanaGate327`) |
| trainers only (a Python / Node script fits the page's model offline, no runtime twin) | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| no twin | 106 | 101 | 98 | **96** | **95** (− the two checker classes, + `QawaidAtlas`) | **89** (− the six above; `NasikhGate` enters whole) | **88** (− `SentenceAnalyzer`, in part now; `Qawaid373` enters whole; RootFinder and DabtEngine were already «in part») |
| twins compared with the page over the shelf, pinned at 0 | 1 check | 2 checks | **3 checks** (+ «v371-P — the conjugator's twins agree»: 31,178 (root, form, bāb) items, 1.77 M cells) | **4 checks** (+ «v371-P — the case engine's twins agree»: 97,170 tokens × claim and sign class) | **5 checks** (+ «v371-Q — the Qawāʿid checker's twins agree»: 10,330 sentences, 51,692 ledger lines; 16,343 sentences and 82,526 lines with every shelf sentence also turned wrong) | **6 checks** (+ «v372-OOP — the reading gates' twins agree»: 10,346 sentences, 1,518,337 answers; 16,450 sentences and 2,428,510 answers with every shelf sentence also turned wrong; LazimEngine's ledger 1,972 verbs / 21,126 uses) | **9 checks** (+ «v373-TWIN — the noun lexicon's twin agrees»: 1,076,713 questions; «… Qawaid373»: 12,554 / 43,703 sentences; «… the decision's passes: kanaGate327»: every call; and the checker / case / gates checks now run on the twins' lexicon and ẓarf reading) |
| named by no smoke check | 8 | 8 | 8 | 8 | 8 | 8 | 8 |

Round 6 (v373-TWIN) twinned the noun lexicon every engine asks, wired it and the ẓarf reading into the case twin, ran the checker on the
gates' twins, and added the first rule class of round 2 from the books (`Qawaid373`) and the decision's pass `kanaGate327` — see «Round 6» below.
The naḥw side's first twins landed in round 3 (`qissa_core/core_grammar/nahw/case.py`, `sign.py`) — see «Round 3» below; the plan they followed is kept after it.
Round 4 (v371-Q) put the Qawāʿid checker on them (`qissa_core/core_grammar/nahw/qawaid/`) — see «Round 4» below. Round 5 (v372-OOP) twinned the
reading gates the checker consults and the transitivity ledger (`nahw/idafa.py`, `shart.py`, `taqdim.py`, `nasikh.py`, `nida.py`, `zarf.py`, `lazim.py`) — see «Round 5».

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

## Round 4 — the Qawāʿid checker (`qissa_core/core_grammar/nahw/qawaid/`, v371-Q, 2026-12-10)

The owner (2026-12-10): «ML, engines and OOP engineering for qawaid automated Arabic grammer rules are much and much prior to the embedded data».
The page's checker is three classes laid over one another — `QawaidEngine.audit` (the ledger rules read against `CaseEngine`'s claims), `Qawaid368`
(five extra checks, and a review that withdraws an alarm a cited rule answers: 43 excuses, 8 more from the v370 block) and `Qawaid371` (four checks
from Mughnī and the Lāmiyya). The twin is one package, one class per rule.

**The class design, in ten lines.**
1. `model.py` — frozen dataclasses: `Word` (one analyzer row), `Cell`, `Construct`, `Sentence`, `CaseClaim` (`settled`: not silence, not «built»),
   `Finding` (a ledger line: rule, word, said, want, its place in the page's order), `Verdict` (alarm / kept / excused / silent), `Audit`.
2. `engines.py` — the ONE door to the other engines: the `Engines` protocol (18 questions, each named after the page function it stands for);
   `RecordedEngines` (the twins where they exist, the page's recorded answers elsewhere); `GivenEngines` (answers held in memory);
   `EngineError` (the page's engine threw: caught where the page's `catch` is) apart from `OracleMiss` (a question the page never asked: never caught).
3. `reading.py` — `Reading`: one sentence as the checker reads it — `ck` (the claim), `fused` (the page's `QawaidEngine.fused0`, ported), `joiner`,
   the iḍāfa walk shared by two rules; made per audit, thrown away.
4. `base.py` — the kinds of rule: `Check` (base audit) ← `ExtraCheck` (Qawaid368.EXTRA) ← `FeederCheck` (Qawaid371); `Excuse`; `Citation` (the page's
   cite, statement, grammar note, gate — copied, never written here); `@clause(rank, alarms…)`.
5. `checks.py` — the 20 ledger rules. The page's audit is one function of sections; a section writes several rules and a rule is written by several
   sections, so each line carries its place (`Finding.order`) and the checker sorts: the ledger comes out line for line (the review reads it in order).
6. `extras.py` — the 5 extra checks; `feeders.py` — the 4 feeder checks (never excused, silent in a sentence that speaks of grammar).
7. `excuses.py` — the 51 excuses. The page's review is a cascade (first test that holds names the excuse); here every place an excuse stands in it is a
   method with a rank = the page's order (84 clauses), and an `AlarmView` is what a clause sees. Adding an excuse = writing a class.
8. `registry.py` — `Registry.default()` builds the checker from the rule objects in the page's order; `problems()` names a rule held on one side only.
9. `checker.py` — `QawaidChecker(registry, page_compat=True).audit(sentence, engines)`: base → extras → review (only where an alarm stands) → feeders.
10. `page_tables.py` — GENERATED from the page (`tools/qawaid_agree.py DUMP --write-tables`): the rule tables with every citation, the seeds, the controls,
    the closed lists. The smoke check compares them with the page's live tables on every run: a rule added in the page fails the check until its twin exists.

**How it is held to the page.** `tools/qawaid_page371.js`: the page analyzes and audits each sentence and records, call by call, what the audit consulted
(only the checker's own calls) — and its final ledger. `tools/qawaid_agree.py`: the twin audits the same rows and the two ledgers must be the same list
(the same rules on the same words in the same order, the same verdict, excuse, «said» and «want»). Check «v371-Q — the Qawāʿid checker's twins agree».

| measured 2026-12-10 | sentences | ledger lines | base | extra checks | alarms reviewed | feeder checks | differ |
|---|---:|---:|---:|---:|---:|---:|---:|
| the shelf + 52 seeds + 35 controls | 8,215 | 41,693 | 41,672 | 7 | 565 | 14 | **0** |
| + every shelf sentence turned wrong (one mark turned) | 16,343 | 82,526 | 82,502 | 10 | 2,564 | 14 | **0** |
| the smoke check's set (+ 83 probes, every 4th sentence turned wrong) | 10,330 | 51,692 | 51,670 | 8 | 1,087 | 14 | **0** |

At the first whole run no ledger line differed; one sentence of 8,215 stopped on a question the page had not asked (the rewritten row, below); 0 since.
Seeds 52 / 52 caught, controls 35 / 35 silent, on both sides. Excuses used on the shelf, seeds and controls: 488 (48 of the 51 excuses; all 51 with the probes and the wrong sentences). The shelf's
false alarms: **45 in 43 of 8,128 sentences** (39 of 7,830 this morning; the six new ones in `research/qawaid-hoca-v371.md`). Under the audit the twins
answered as the page: the claim 0 of 201,093, the sign class 0 of 1,458, the fused jarr letter 0 of 201,093. The comparison has teeth: an excuse left out
shows in 105 sentences, two clauses out of order in 31, the lexicon's veto taken off `fused` in 5,043, two sections of the ledger swapped in 1,742.
Unit tests `qissa_core/tests/test_qawaid.py` (27) on the page's own record for the seeds, the controls and the probes, and on typed words with
`GivenEngines`.

**What is served by a twin, what by the page's record, and why.**

| the checker asks | served by | read by |
|---|---|---|
| `CaseEngine.claim(rows, i)` | **twin** `nahw/case.py` (its own token oracle from the record, as in round 3) | every rule that reads a case |
| `SignEngine.classify` | **twin** `nahw/sign.py` (`MamnuEngine.verdict` from the record) | `mudafIlayh` (the two-word sentence), `mamnuJarr`; the excuses' `mamnu` (`mamnuFatha`, `alamHead`) |
| `QawaidEngine.fused` / `joiner` / `ck` / `fiveNun`, `Qawaid368.F / E / B / joined / metaTalk / propn / mamnu / lexNoun / verbish` | **ported** (they are the checker's own) | — |
| `RootFinder.nounFromCorpus`, `nounIndex` — the lexicon | record | `fused` (so `jarr`, `jarrAmil`, `innaIsm`, `kanaIsm`, `fail`, `maful`, `kanaKhabar`, `mamnuJarr`, `mamnuTanwin`, `nunKept`, `laJarr`, `halIjab`), `shart`, `munadaMudaf`, the excuses' `propn` / `lexNoun` / `fusedJarr` |
| `IdafaEngine.chain`, `notChain334`; `TaalluqEngine.zarfBase328` | record | `mudafIlayh`, `jarrAmil` |
| `ShartEngine.read`; `Murib._shart` | record | `shart`, `afalKhamsa`; the excuses of a condition frame (`shartFrame`, `jawabRaf`, `jawabFa`, `maqul`, `qasamJawab`) |
| `TaqdimEngine.read` · `NidaEngine.read` · `NasikhGate.read` · `LazimEngine.lazim` · `Murib.doerSlot334` | record | `laJins` · `munada` · `kanaKhabar`, `maful`, `fail` · `maful` · `khamsa` |
| `DabtEngine.articleOn` · `DabtEngine.lex` | record | `alTanwin` · `jarrAmil` |
| `Murib._decidePure` (the decision's rule, the analyzer's private marks) | record | the review: `maziNoIrab`, `verbDoer`, `mabniKasr`, `jawabRaf`, `naatMahki`, `hikVerb` |
| `SentenceAnalyzer.analyze` of one word (`Qawaid368.aloneVerb`) — and the rows themselves | record | `hikVerb`, `verbDoer` |
| none — the rows only | — | `mudafHuruf`, `jazm`, `nasbVerb`, `tamyizAdad`, `khamsaSeat`, `jazmNaqis`, `mudariOnly`, `qadFil`, `majhulAlif` (with the claim where they read a case) |

Why a record: none of those engines has a Python twin yet, and each is larger than the checker that asks it one question. The record is strict — the
twin may only ask what the page asked while it audited that sentence, so a different road through the rules shows as an `OracleMiss`, not as a guess.

**Found in the page while porting (reproduced; `research/qawaid-hoca-v371.md` B).** An engine the audit consults rewrites an analyzer row while the
audit reads the rows (`DabtEngine.decide` through `CaseEngine.claim` → `AdadEngine.claim330` → `Murib.ruleOf`; nadwi 116:s2) — the ledger is the same
before and after, pinned; the same rewrite had made round 3's case check fail on the merged tree, and its tool now reads the claims on settled rows.
Two arms of the review test the heavy nūn on a reading without its shadda (behind `page_compat`; one shelf false alarm hangs on it). A clause that cannot
be reached, an excuse a condition alarm never reaches, a singular مَفْعُول taken for a plural, the speaker's «قُلْتُ» missing from the verbs of saying.

**The next twins, in order of value** (each removes a record from the checker and from the case twin at once):
1. **`Murib._decidePure` / `DabtEngine.decide`** — the decision engine: the review reads its rule, the case twin its office; it is also the engine that
   rewrites rows (B3), so a twin would settle what a pure decision is.
2. **`IdafaEngine.chain` + `notChain334`** — the most-asked record (70,039 questions on the shelf) and the base of two ledger rules.
3. **`RootFinder.nounFromCorpus`** — a corpus lookup (data, not logic): 54,323 questions; with `ShelfIndex` (round 1) half of it exists.
4. **`ShartEngine.read`** — the condition frame: three ledger rules and nine excuses lean on it, and 6 of the shelf's 45 false alarms are its frames.
5. **`NasikhGate.read`, `NidaEngine.read`, `TaqdimEngine.read`** — small gates, one rule each.
6. **`SentenceAnalyzer.analyze`** — the rows themselves; with it the checker would read a typed sentence with no page at all.

## Round 5 — the reading gates and the transitivity ledger (`qissa_core/core_grammar/nahw/`, v372-OOP, 2026-12-21)

**Chosen by weight.** Round 4 named the next twins by the questions the checker and the case twin put to the page's record. The decision engine
(`Murib._decidePure` / `DabtEngine.decide`, first on that list) is being changed this week on another branch, so it was left; the next ones were
taken, together with the engine every seat of the reading path consults for transitivity:

| page engine | Python twin | its outside questions (oracle) | who reads it |
|---|---|---|---|
| `IdafaEngine.chain`, `notChain334`, `hasAl`, `isDefinite` | `nahw/idafa.py` `IdafaReader` → `Chain` | `RootFinder.nounFromCorpus` (a name?), `DabtEngine.sifaShape` | the checker's `mudafIlayh`, `jarrAmil`; Murib's line; the pills |
| `ShartEngine.read`, `Murib._shart` | `nahw/shart.py` `ShartReader` → `ShartFrame` | `InshaEngine.lawTamanni`, the tense of `RootFinder.fromCorpus` | the checker's `shart`, `afalKhamsa` and nine excuses; Murib |
| `TaqdimEngine.read` | `nahw/taqdim.py` `TaqdimReader` → `Fronting` | `SentenceAnalyzer.fusedJarr` | the checker's `laJins`; the balāgha lab |
| `NasikhGate.family`, `read` | `nahw/nasikh.py` `NasikhGate` → `NasikhRead` | none | the checker's `kanaKhabar`, `maful`, `fail`; `Murib.doerSlot334` |
| `NidaEngine.read`, `ending`, `flat`, `tarkhim`, `nadb` | `nahw/nida.py` `NidaReader` | `RootFinder.nounFromCorpus` | the checker's `munada`; the vocative lab |
| `TaalluqEngine.zarfBase328`, `endVowel328`, `timeZarf328` | `nahw/zarf.py` `ZarfReader` → `ZarfBase` | none | the checker's `jarrAmil`; the case twin's oracle fields `zarf`, `endV` |
| `LazimEngine` (the ledger, `of`, `transitive`, `takesObject`, `seatsObject`, `ditransitive`, `patternOf`, `lazimWhy`, `lazim`) | `nahw/lazim.py` `TransitivityLedger` (`Use`, `Counts`) | `RootFinder.fromCorpus(…).root`, only without a root | the checker's `maful`; Murib's seats; the typed reader |

**The class design.** Each gate is a class with the page's methods, reading the analyzer's rows as given (plain mappings) and returning a frozen dataclass
with `as_page()` — the page's object, field for field (a doctrine is named by its key in the table, a vocative's particle by its letters).
`nahw/oracle.py` is the ONE door to engines that have no twin: the `GateOracle` protocol (five questions, each named after the page function),
`RecordedOracle` (the page's answers, strict) and `GivenOracle` (answers in memory); `EngineError` / `OracleMiss` are now shared with the
Qawāʿid twin (`qawaid/engines.py` imports them). `nahw/text.py` holds the page's string idioms (JavaScript's `\s`, `.trim()`, `/rx/.test`).
`nahw/gate_tables.py` is GENERATED from the page (`ShartEngine.ADAT / DOC`, `TaqdimEngine.DOC`, `NasikhGate.LEMMA / COND`, `DabtEngine.KANA_FORMS`,
`NidaEngine.PARTICLES / KIND / SIGN / WHY`, `IrabSign.MABNI`, `TaalluqEngine.ZARF328 / JARR / PRON328 / TIME328`, `IdafaEngine.FIVE`, `RootFinder.FIVE_NOUNS`);
the check compares it with the page on every run. `LazimEngine`'s ledger is mined by the twin itself from the stories as `tools/build_prototype.py`
builds them for the page — the same iʿrāb lines, not the page's ledger. `qawaid/engines.py` gains `GateEngines`: the checker's `Engines` with the
gates answered by these twins (and `lazim` by a mined ledger), the rest asked of any other `Engines`.

**How it is held to the page.** `tools/gates_page372.js`: for every sentence the page analyzes, it asks EVERY gate question on the rows (the chain,
`notChain334` / `family` / `read` / the ẓarf reading at every row, the vocative on every 3-word window and on «يَا» + every noun of the shelf, `tarkhim`
/ `nadb` of every noun) — not only those the checker happens to ask — and records the gates' own calls into the engines with no twin. The LazimEngine
line holds the page's whole ledger and its verdicts on every verb the analyzer met. `tools/gates_agree372.py` asks the twins the same questions.

| measured 2026-12-21 | sentences | answers | chain | notChain | shart (+ _shart) | taqdim | nasikh | nida | ẓarf (× 3) | differ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| the smoke check's set (shelf 8,139 + 52 seeds + 37 controls + 83 probes + every 4th shelf sentence turned wrong) | 10,346 | 1,518,337 | 10,346 | 126,312 | 10,346 × 2 | 10,346 | 126,312 | 196,897 | 126,312 | **0** |
| every shelf sentence also turned wrong (`SMOKE_G372_FULL=1`) | 16,450 | 2,428,510 | 16,450 | 201,843 | 16,450 × 2 | 16,450 | 201,843 | 315,595 | 201,843 | **0** |

LazimEngine: the ledger 1,972 verbs, 21,126 uses, entry for entry (sentence, object, doer, two objects, doer-and-object); 2,094 lāzim verdicts (242 by
the ledger, 62 by the pattern), 2,089 lemmas' counts and four verdicts, 2,089 counts with the sentence held out — **0 differ**. 0 questions the page
never asked, 0 page errors, the rows never moved under the gates. Every census branch is reached (the chain of 2–6 members; إِنْ / إِذَا / لَوْ / لَوْلَا /
كُلَّمَا with each mark and both nuktas; the three frontings; 28 sister × verdict pairs; 21 vocative kinds and refusals). **0 at the first whole run.**
The comparison has teeth — each break below was made in the twin and run on the full set: no step back from a rafʿ host 825 chains, the dual pair
annexing 4, notChain without the teens 114, no surprise idhā 104 frames, the fāʾ test off 374, the object's adjacency 863 frontings, kun fa-yakūn 14,
انْفَكَّ عَنْ 2, the joined hamza of calling 197 calls, the clipped name 7, a ẓarf in jarr 229, the deleted verb's object 37 ledger keys, the praise
parenthesis 17. Unit tests `qissa_core/tests/test_gates.py` (12): the page's record for the first sentence of every census branch, every seed and control
(`fixtures/gates_page.jsonl`), typed book examples with `GivenOracle`, the checker's door, and the transitivity verdicts mined from the shelf.

**Found while porting (reproduced, not changed — for the engines agent):** `ShartEngine.read` gives a verb with NO segment list the lām of the answer
(`/^لَ?$/` matches the empty first segment), so such an answer's `mark` is `lam`; `NasikhGate.read` at row 0 reads `rows[-1]` as nothing (as the page
does — the Python guards the index, the result is the same).

**What this removes from the records.** The Qawāʿid twin's record served `chain`, `notChain`, `shart`, `mshart`, `taqdim`, `nida`, `nasikh`, `zarf` and
`lazim`; each now has a twin that agrees with the page on every question of that kind on the shelf. `GateEngines` serves them; swapping it in for
the checker's own agreement run needs the checker's record (`tools/qawaid_page371.js`, being changed on another branch this week) to carry the gates'
five oracle answers — the next step. The case twin's `zarf` / `endV` oracle fields likewise (nahw/case.py, also being changed this week).

**The next twins, in order of value:** `Murib._decidePure` / `DabtEngine.decide` (once the other branch lands); `RootFinder.nounFromCorpus` / `fromCorpus`
(now the most-asked outside question of the gates too: 36,561 + 3,024 on the smoke set); `Murib.doerSlot334` (with `NasikhGate` twinned it asks only
`Murib.ruleOf`); `IsmFilEngine.read`, `AdadEngine.claim330`, `MamnuEngine.verdict` (the case twin's remaining oracle fields); `SentenceAnalyzer.analyze`.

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
| ṣarf | `RootFinder` | a typed form → its root, form and bāb: the corpus's paradigms first (corpusIndex, the inverted bare index), then the rules | corpusIndex only → sarf/bab.py ShelfIndex (v371-P); nounIndex / nounFromCorpus → nahw/noun_lexicon.py NounLexicon (v373-TWIN); the root finding — none | through BabLookup / shelf_r1; «v373-TWIN — the noun lexicon's twin agrees» | 101 |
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
| naḥw | `DabtEngine` | the vowelling engine: decides every ending and the seat of each word (the decision engine) | the contract → `nahw/decision.py` (v372-ENG); the pass `kanaGate327` → `nahw/kana_gate.py` (v373-TWIN); the body — none | «v372-ENG — the decision's twins agree», «v373-TWIN — the decision's passes: kanaGate327» | 463 |
| naḥw | `DamirEngine` | the pronouns: kind, person, seat | — | — | 8 |
| naḥw | `Determ361` | the deterministic post-pass on Murib's line (fixed formulas: سُقْيًا، حَمْدًا …) | — | — | 1 |
| naḥw | `FahmEngine` | the Muḥallil: a new sentence read by the same rules as the stories | — | — | 8 |
| naḥw · audit | `GrammarAudit339` | one audit of the shelf: every engine against the authored lines | — | — | 7 |
| naḥw | `HadhfEngine` | ḥadhf: the omitted words the authored line names (seats) | — | — | 39 |
| naḥw | `Huruf371` | the Ḥurūf al-Maʿānī course: a lesson per Mughnī particle, the engine's column per sense | — | — | 8 |
| naḥw | `IdafaEngine` | the iḍāfa chain; the five nouns by letter | partly (round 5): chain, notChain334, hasAl, isDefinite → nahw/idafa.py `IdafaReader` (`Chain`); `RootFinder.nounFromCorpus`, `DabtEngine.sifaShape` an oracle; build (the lab's construct) / mamnu — none | test_gates.py; «v372-OOP — the reading gates' twins agree»: chain 10,346, notChain 126,312, 0 differ | 13 |
| naḥw | `Ilal348` | the commentaries' own reasons (taʿlīl) behind a ruling (content/rules/ilal.json) | — | — | 21 |
| naḥw | `Illa346` | every iʿrāb line explains itself: what the word is, its family, its governor, its sign | — | — | 74 |
| naḥw | `InnaEngine` | inna and its sisters: the ism, the khabar, the kaffa | — | — | 14 |
| naḥw · teaching | `IrabShopEngine` | the Avâmil lesson's four columns from the engines' verdicts | — | — | 6 |
| naḥw | `IsmFilEngine` | the ism fiʿl: a built noun with a verb's meaning | — | — | 1 |
| naḥw | `IsmKindsEngine` | the fifteen kinds of ism of the Şerḥu'l-Muġnî notes, read off the word | — | — | 3 |
| naḥw | `IstithnaEngine` | the exception: the mustathnā's case by the clause | — | — | 1 |
| naḥw | `Jumla368` | Mughnī Bāb 2 clauses against JumlaMahallEngine | — | — | 4 |
| naḥw | `JumlaMahallEngine` | the clause's maḥall (the seven with a seat, the seven without — Mughnī Bāb 2) | — | — | 9 |
| naḥw | `LazimEngine` | transitivity mined from the shelf's own iʿrāb lines (the ledger), the lāzim patterns (v326), the verdicts | **whole** (round 5): nahw/lazim.py `TransitivityLedger` (from_stories = ledger, of, transitive, takes_object, seats_object, ditransitive, pattern_of, lazim_why, lazim; `Use`, `Counts`); `RootFinder.fromCorpus(…).root` an oracle where the analyzer gave no root | test_gates.py; «v372-OOP — the reading gates' twins agree»: the ledger 1,972 verbs / 21,126 uses entry for entry, 2,094 lāzim verdicts, 2,089 held-out counts, 0 differ | 28 |
| naḥw | `MaEngine` | the twelve readings of مَا, decided by the neighbours | — | — | 5 |
| naḥw | `MamnuEngine` | the diptote (mamnūʿ min al-ṣarf) and its causes | — | — | 11 |
| naḥw | `MansubEngine` | the manṣūbāt: mafʿūl muṭlaq / lahu / maʿahu / fīhi, ḥāl, tamyīz | — | — | 9 |
| naḥw | `MudmaraEngine` | the hidden أَنْ after لِ / حَتَّى / فَ / وَ / أَوْ | — | — | 1 |
| naḥw | `MuqarabaEngine` | the verbs of approach as nawāsikh | — | — | 1 |
| naḥw | `Murib` | composes the iʿrāb line of a word from the engines' verdicts | — | — | 118 |
| naḥw | `Nahw342Engine` | the naḥw books' open rules consumed (Shudhūr, Qawāʿid, Iẓhār, Kāfiya) | — | — | 26 |
| naḥw | `Nahw368` | the reviewers' most frequent corrections as post-pass rules | — | — | 5 |
| naḥw | `Nahw369` | two offices the typed path left unsaid | — | — | 7 |
| naḥw | `NidaEngine` | the vocative: the munādā's kind and case | **whole** (round 5): nahw/nida.py `NidaReader` (read, ending, flat, tarkhim, nadb); `RootFinder.nounFromCorpus` an oracle | test_gates.py; «v372-OOP — the reading gates' twins agree»: 196,897 calls (every 3-word window and «يَا» + every noun of the shelf), 0 differ | 9 |
| naḥw | `NasikhGate` | kāna and her sisters as a gate: which sister a verb is, and whether it works (a khabar after it, the negation of zāla, the maṣdar mā of dāma) | **whole** (round 5, merged with v372-ENG's twin): nahw/nasikh.py `NasikhGate` (family, read, tamm — the three complete frames of `tamm372`; `NasikhRead`) — consults nothing; the one class the decision twin and the reading gates share | test_gates.py, test_decision.py; «v372-OOP — the reading gates' twins agree» (201,843 rows × family and read, 0 differ) and «v372-ENG — the decision's twins agree» (100,630 rows, 0 differ) | 6 |
| naḥw · checker | `Qawaid368` | the checker reviews its own alarms (43 cited excuses, 8 more from the v370 block) and adds five checks the audit let pass | **whole** (round 4): nahw/qawaid/excuses.py (51 `Excuse` classes, 84 ranked clauses, `AlarmView`) + extras.py (5 `ExtraCheck`); `aloneVerb` / `_decidePure` / `_shart` answer from the page's record | test_qawaid.py; «v371-Q — the Qawāʿid checker's twins agree» (2,564 alarms reviewed, 0 differ) | 8 |
| naḥw · checker | `Qawaid371` | four checks from the new feeders: لَمْ / لَنْ / السِّين / سَوْفَ before a māḍī, قَدْ and هَلْ out of their domain, the passive with a moved alif | **whole** (round 4): nahw/qawaid/feeders.py (`MudariOnly`, `QadFil`, `HalIjab`, `MajhulAlif`) | test_qawaid.py; «v371-Q — the Qawāʿid checker's twins agree» | 7 |
| naḥw · atlas | `QawaidAtlas` | the grammar notes drawn as a sky (a sector per bāb, a ring per level, a star per note) — a view, no rule | — | — | 7 |
| naḥw · checker | `QawaidEngine` | the Qawāʿid checker: the rules a sentence must keep, read against CaseEngine's claims; seeds and a ledger | **whole** (round 4): nahw/qawaid/ — checks.py (20 `Check` classes = `audit`), reading.py (`fused`, `joiner`, `ck`), checker.py (`QawaidChecker`), page_tables.py (RULES, SEEDS, ZARF — generated); the engines it consults through `Engines` (twins: the claim, the sign class; the rest the page's record) | test_qawaid.py (27); «v371-Q — the Qawāʿid checker's twins agree» (82,526 ledger lines, 0 differ) | 17 |
| naḥw | `ReadingEngine` | a literal reading (en / tr) composed from the glossary along the syntax | — | — | 6 |
| naḥw | `RoleEngine` | reads a stored iʿrāb line and names the word's function (the role colours) | — | — | 14 |
| naḥw · model | `RuleMiner` | mines governor → seat rules from the authored lines and grades DabtEngine | — | — | 11 |
| naḥw · model | `SeatModel` | a naive-Bayes seat predictor over RuleMiner's features | — | — | 7 |
| naḥw | `SentenceAnalyzer` | the analyzer: a sentence → rows (peel, lexicon, paradigm cell, kind, the seats' first reading) | `fusedJarr` → `nahw/fused.py` `FusedJarr` (v373-TWIN); the walk — none | «v372-OOP» (every recorded answer) | 358 |
| naḥw | `Sh336Engine` | the remaining Shudhūr rules (backlog §3 items 1–10) | — | — | 8 |
| naḥw | `ShartEngine` | the conditional frame: adāt, shart, jawāb, the fāʾ | **whole** (round 5): nahw/shart.py `ShartReader.read` (`ShartFrame`), + `Murib._shart` (`murib_shart`); `InshaEngine.lawTamanni`, `RootFinder.fromCorpus`'s tense an oracle | test_gates.py; «v372-OOP — the reading gates' twins agree»: 10,346 sentences × read and _shart, 0 differ | 16 |
| naḥw | `ShartIsmEngine` | the conditional nouns that make two verbs jussive | — | — | 3 |
| naḥw | `SignEngine` | the iʿrāb sign's taxonomy (ḥaraka / ḥarf / ḥadhf; lafẓī / taqdīrī / maḥallī) | classify → nahw/sign.py SignClassifier (fix345, annexed_to, owns_tail, joined_alif361) (round 3); MamnuEngine.verdict an oracle; expect / authored / audit — none | test_case.py (the page's v345 / v361 probes); «v371-P — the case engine's twins agree»: 97,170 classify calls, 0 disagreements | 35 |
| naḥw | `TaalluqEngine` | taʿalluq: what a jarr phrase / ẓarf attaches to | partly (round 5): the ẓarf reading zarfBase328, endVowel328, timeZarf328 → nahw/zarf.py `ZarfReader` (the case twin's oracle fields `zarf`, `endV`); the attachment itself — none | test_gates.py; «v372-OOP — the reading gates' twins agree»: 126,312 rows × 3, 0 differ | 20 |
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
| balāgha | `TaqdimEngine` | taqdīm and taʾkhīr: the fronted musnad | **whole** (round 5): nahw/taqdim.py `TaqdimReader` (`Fronting`); `SentenceAnalyzer.fusedJarr` an oracle | test_gates.py; «v372-OOP — the reading gates' twins agree»: 10,346 sentences, 0 differ | 7 |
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

## Round 5 — the vowelling decision: its contract and its first judge (v372-ENG, 2026-12-21)

The next twin named above was `Murib._decidePure` / `DabtEngine.decide`. What was built, said plainly:

- **The contract, whole** — `qissa_core/core_grammar/nahw/decision.py`. The page's decision was not a function: a second call read the first
  call's notes and could answer otherwise. v372 fixed what a decision IS (the first reading's answer; the rows go on until they stand still;
  a row another engine changed is decided once more) and `DecisionKeeper` is that contract in Python, with `Decision` / `DecidedWord` as the
  typed answer. Held to the page on every 8th sentence of the shelf, bare and vowelled in turn: 1,018 sentences, 6,108 calls, 3,202 readings
  replayed — 0 disagreements in answers, rows and counts (`tools/decide_page372.js` → `tools/decide_agree.py`).
- **One reading of a sentence is NOT ported.** The body of `DabtEngine.decide` is ~4,400 lines (1.4 MB) that write some 250 working notes into
  the rows and consult the lexicon and about forty engines. It enters the twin as a `Reading` (the page's own readings, replayed strictly:
  `RecordedReading`). A port is a project of its own; the order that removes recorded answers soonest is below.
- **The first judge inside the reading, whole, no oracle** — `nahw/nasikh.py`: `NasikhGate.family` / `read` / `tamm` (kāna's family: deficient
  or complete, with v372's three frames «complete by what stands after it»). 100,630 rows, 2,370 verbs of the family — 0 disagreements. It
  could replace the checker's recorded `NasikhGate.read` (Round 4's table) — not wired in this round.
- Tests: `qissa_core/tests/test_decision.py` (12). Check: «v372-ENG — the decision's twins agree», pinned at 0.

Whole twins 9 → 10 (`NasikhGate`), in part 6 → 7 (`DabtEngine.decide`: the contract), none 95 → 93 of 112; six checks pinned at 0.

**The next twins inside the decision, in order** (each is a pass laid over the reading or a judge it asks, small enough to port whole):
1. `DabtEngine.kanaGate327` (the ism and the khabar by the gate — it stands on `NasikhGate`, twinned now);
2. `DabtEngine.relabel170` (the label pass: a rule of the books restated on what the loop settled — reads `out` and the rows only);
3. the v371 post-passes on `decide` (`Nahw371`'s seats, `Fil371`'s voice) and `Murib.officeCase` (the case twin's largest oracle);
4. `IdafaEngine.chain` + `notChain334`, then the loop itself, family by family (the jarr letters and the iḍāfa first: 18,484 tokens).


## Round 6 — the noun lexicon, the checker on the twins, the first pass of the decision (v373-TWIN, 2026-12-22)

**Chosen by weight** (Round 5's list): `RootFinder.nounFromCorpus` was the gates' most-asked outside question (36,864 on the smoke set) and the
case twin's (169,151 recorded answers) and the checker's (69,296 `nn` + 141 `nidx`); swapping `qawaid.GateEngines` into the checker's own run
was the step Round 5 named; the decision's passes were ENG's list (`kanaGate327` first).

| page engine | Python twin | held by | measured 2026-12-22 |
|---|---|---|---|
| `RootFinder.nounIndex` (`nounGen341` + `Istilah372.feed`), `nounFromCorpus` (`_nounFromCorpus0` / `00`, `_vowelAlt193`, `_agree193`, `homographs194`, the v362 / v337 / wave-174 choices) | `nahw/noun_lexicon.py` `NounLexicon` → `NounHit` | «v373-TWIN — the noun lexicon's twin agrees» (tools/noun_page373.js → noun_agree373.py) | index 7,587 keys; 1,076,713 questions (every written form of the shelf, its segments, lemmas, plurals, and each word turned 22 ways), 391,590 nouns, **0 differ**; breaks: wave 193 off 1,795, v362 4, v337 8, wave 174 8,475, the grammarians' table 413, v333 A58 6,329 |
| the gates' lexicon question | `nahw/lexicon_oracle.py` `LexiconGateOracle` | «v372-OOP» (`gates_agree372.py --twin-nouns`) | 1,537,252 answers 0 differ; the record's `nn` never read; 33,908 recorded answers = the twin's |
| the case twin's token oracle `nn`, `zarf`, `endV` | `nahw/token_oracle.py` `TwinTokenOracle` (NounLexicon, ZarfReader) | «v371-P» (`case_agree.py --twins`) | 102,095 tokens the same; nn 169,151 · zarf 79,701 · endV 79,701 recorded = twin |
| the checker's gates and lexicon | `qawaid.GateEngines(…, lexicon=)` over the gates' outside answers (`log.gate`, now recorded by tools/qawaid_page371.js) | «v371-Q» (`qawaid_agree.py --gates`) | 10,510 sentences, 52,553 lines, **0 differ**, 0 questions never asked; the record read only for `pure` 989, `alone` 710, `sign` 804, `lex` 94, `art` 6, `lazim` 2, `doer` 1 |
| `SentenceAnalyzer.fusedJarr` (the closed list and the peel) | `nahw/fused.py` `FusedJarr` → `Fused` (tables in `gate_tables.py`, generated) | «v372-OOP» (`--twin-nouns` answers `fused_jarr` too) | 61,747 questions by the twin; 40,680 recorded answers = the twin's; the record's `fj` never read (the gates and the checker's `--gates` run) |
| `Qawaid373` (new: A1 the relative after أَمَّا) | `nahw/qawaid373.py` | «v373-TWIN — Qawaid373 …» (qawaid_page373.js → qawaid_agree373.py) | 43,703 sentences (whole set), A1 3,429, **0 differ** |
| `DabtEngine.kanaGate327` (a pass of the decision; reads `NasikhGate`, twinned) | `nahw/kana_gate.py` `KanaGate` (`PassThrew` where the page's pass throws) | «v373-TWIN — the decision's passes: kanaGate327» (kana_page373.js wraps the pass, kana_agree373.py) | 9,044 sentences, 1,831 calls with a sister, 142 renamings, **0 differ**; breaks: the verb's pronoun 28, the written ḍamma 27, COND 156, the verb stop 45 (the `_punctAt` stop not reached) |

| `DabtEngine.diptoteObj330` (a pass of the decision; asks `MamnuEngine.verdict`) | `nahw/diptote_obj.py` `DiptoteObject` (the verdicts handed in, recorded) | the same check | smoke set 371 calls recorded, 207 verdicts, 6 renamings (the controls), 0 differ |

**What the records still hold** after this round, for the checker: `Murib._decidePure` (the decision), `Qawaid368.aloneVerb` (the analyzer on
one word), `SignEngine.classify`'s MamnuEngine answers, `DabtEngine.lex` / `articleOn`, `LazimEngine.lazim` (2 questions; the mined ledger
needs `RootFinder.fromCorpus(…).root`), `Murib.doerSlot334` (1; it asks `Murib.ruleOf`, the decision); for the gates: `RootFinder.fromCorpus`'s
tense (1,625 in the checker's run, 3,018 in the gates'), `DabtEngine.sifaShape` (7), `InshaEngine.lawTamanni` (176 / 342).

**The next twins, in order of value:** `RootFinder.fromCorpus` (the corpus index from the paradigms, `walkCandidates`, `_fromCorpusWalk`: ~22 KB — it needs `sjAttested`,
`paradigmBares136`, `formCandidates` first); the decision's next passes (`relabel170`, `encObj327`, `diptoteObj330`, `natChain333`) on the same
wrapper (kana_page373.js records a pass call by call without touching the decision); `MansubEngine` (62 KB, 339 lines, a dozen outside
questions — `DabtEngine.core / articleOn / masdarShape`, `WaznEngine.mizan`, `LazimEngine`: after `fromCorpus`); `Murib.doerSlot334` once the
decision's rule is a record the checker carries.
