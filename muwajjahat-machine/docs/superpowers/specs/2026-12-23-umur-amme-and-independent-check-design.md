# v1.8: general questions, independent check, search by meaning, study path

**Intent.** Make the machine better at searching, teaching and checking Islamic logic and kalām, set beside modern logic and philosophy, with al-umūr al-ʿāmma, the modal rules and the syllogism at the centre. Main books: *Tahdhīb al-Manṭiq wa-l-Kalām*, *Taḥrīr al-Qawāʿid al-Manṭiqiyya*, *Burhān-ı Gelenbevî*.

**Goals**
- Show each general question as positions, arguments, objections, modern counterpart and the limit of the comparison.
- Test every verdict with an engine that shares no rules with the machine.
- Find passages by meaning in Turkish, Arabic and English.
- Teach along a path that returns to the learner's own mistakes.
- Say what kind of source stands behind every statement.

**Not goals.** Deciding which school is right; replacing the texts; putting book PDFs in this public repository.

## Approaches

| Approach | For | Against |
|---|---|---|
| **Extend the machine offline (chosen)** | Works in the portable zip, same answers every time, every rule can be read | The concept lexicon and the kalām entries are written by hand |
| Language model for search and tutoring | Wider coverage of questions | Needs a key and a connection; can invent quotations and page numbers |
| More machine learning on the 14,400 verdicts | Little new code | The labels come from the machine, so it repeats the machine's mistakes |

## Parts

- `independent_audit.py`: small situations (up to three worlds or three times) searched for a counterexample. A refutation is conclusive. A confirmation means none was found among these.
- `umur_amme.py`, `data/kalam_quotes.json`: 12 questions in 5 chapters; each argument runs through both engines.
- `meaning_search.py`: trilingual concept lexicon plus letter-group similarity. Its retrieval test guards against regressions; the lexicon was tuned while looking at part of those questions, so it does not measure quality on new ones.
- `study.py`: 10 lessons, seeded questions, Bayesian knowledge tracing. The server keeps no state.
- `web/discussion_api.py`: the web endpoints for all of these.

## Open, for a reader of the texts

1. The wording in *Taḥrīr* and *Shamsiyya* on converting the universal negative necessary proposition. v1.9 adds what Ibn ʿArafa reports about it (`witnesses.py`), which is not a substitute for the two books.
2. How a descriptional premise is meant when the subject is read as "what can be S" (the Fārābī column).
3. The modes given to the kalām premises.

## Added in v1.9

- `witnesses.py`: each disputed rule as a list of positions (holder, stated result, test cases, quotation). Which column agrees and on which of the four readings the position is valid are both computed. Nothing about validity is typed in by hand.
- **When a rule is changed.** Only where the machine contradicted itself, or where the checker refuted a rule on both readings of the mashrūṭa. Where a column merely differs from what Ibn ʿArafa reports, the page says so and the rule stays.
- `shamela_live.py`: runs only on request, sends only Arabic phrases, builds page addresses itself from the two numbers in the reply, and stores nothing. "Books of kalām" is a fixed list of titles, because a search of the whole creed category is dominated by works written against kalām.

## Added in v2.0: proofs for models of every size

**Why.** The audit searched frames of up to three worlds or three times. No counterexample there is not yet a proof, and the 2x2 frame used for the second opinion let through a few false "stronger" conclusions.

| Approach | For | Against |
|---|---|---|
| **A small prover of our own (chosen)** | No new dependency, works offline, always ends, and its proofs can be shown to a student line by line | We have to show that it is right |
| Z3 or cvc5 inside the program | Well tested | A 30 MB dependency; its proofs cannot be read by a student |
| Isabelle or Lean | Strongest guarantee | Needs a large separate installation; the results could not be recomputed inside the program |

**Why it always ends.** In every proposition the quantifiers run individual, time, world, and a "some time" never stands under "every". So only finitely many new times and worlds can be named. The search then closes, which is a proof, or stays open, which is a finite countermodel. The module's docstring gives the argument.

**Why we trust it.**
- The definitions are written a second time, as formulas, and compared with the finite search on every one-premise inference among all 21 modalities, on all four readings.
- `replay` checks each finished proof line by line without using the search.
- Z3 was asked about every conclusion of all three columns on both readings of the mashrūṭa, through the exported SMT-LIB text (12,384 different questions), and gave the same answer each time. An earlier random comparison used formulas written separately for Z3.

`independent_check.py` stays: it supplies the countermodels shown on the page and is the second party in the comparison.
