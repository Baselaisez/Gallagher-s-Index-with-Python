# Small networks for the learner's own device — what is worth building (v376-LLM, 2026-12-23)

**In one line.** The network worth having is a per-learner memory model, and it cannot be built yet because no review history is kept; the
difficulty network could be tested today, was built, and **lost to a straight line of ten numbers** — so no network is proposed for the app now.

**The rule.** A network enters the app only if it beats, on data it never saw, the simplest method that needs no network; it is small enough
not to be felt (no extra start time, ≤ 50 KB); it never states a grammar fact (books, then engines, decide those); and it learns from a
student only with his consent.

## What the app already has without a network
- **FSRS-4.5** plans every review: 17 published numbers, the same for every learner. It keeps each card's present state (stability,
  difficulty, lapses, due day) — **not the history** of reviews.
- **EloModel** holds one rating per skill area and one per item, moved after every answer; games pick items near 75 % expected success.
- **struggleScore** puts often-failed cards first.

These are the rivals. They are good, they cost nothing, and they need no training.

## The four candidates

| | 1 · Memory: when will HE forget this card? | 2 · Difficulty: how hard is this text? | 3 · Next exercise: which question teaches most now? | 4 · Confusion: which two roles does he mix up? |
|---|---|---|---|---|
| Data today | **none** (states only, on each device) | 148 packages with an editor's level 1–6 | none | none |
| To collect | each review: card, day, grade, seconds | learners' own rating or reading time per story | each answer with the item and the time | the wrong option chosen, not only «wrong» |
| How much (my estimate) | about 1,000 reviews to fit one learner; about 20,000 from 30 or more learners for a shared start | about 20 ratings per story | about 50,000 answers | about 200 answers per learner |
| Rival to beat | FSRS with its published numbers; then FSRS with the numbers re-fitted to the same data | one line: words per sentence | the Elo rule (serve near 75 %) | a table that counts his mistakes |
| Honest test | the LAST fifth of each learner's reviews, by log-loss and calibration | stories never seen | only a trial with two groups of students | the last fifth of his answers |
| Size | a recurrent cell of 8–16 numbers: about 300–1,000 weights, 2–4 KB | 97 weights, under 1 KB | about 2,000 weights, 8 KB | a table is enough: no network |
| Verdict | **recommended — collect first** | tested today: **the network lost** | later; needs a trial, not a file | build the table, not a network |

## Candidate 2 was tested, because today's data can test it
`python3 tools/ml/level376.py` → `research/llm/level-v376.txt`. 148 packages, 142 story groups; twenty random splits, a fifth of the
groups held out each time; only what any pasted text shows (letters, no authored analysis).

| Method | mean error (levels) | within one level | rank correlation |
|---|---:|---:|---:|
| always the middle level | 1.24 | 60.6 % | 0.00 |
| words a sentence, one line | 1.14 | 47.6 % | 0.35 |
| words a sentence + rare words | 1.03 | 56.9 % | 0.52 |
| **ten features, a straight line** | **0.84** | 66.3 % | **0.66** |
| small network (97 weights, five averaged) | 0.88 | 67.1 % | 0.65 |

The network beats the one-line rule in 18 of 20 splits but the straight line in only 5 of 20. **It is not worth having.** The straight line
(11 numbers) could tell a student how hard a text he pastes is, to about one level. Two warnings: the label is the level the *editor* gave
the story, not what a learner found hard; and with 142 groups a difference under about 0.1 cannot be settled.

## The recommendation: collect for the memory model, then test it
1. **Keep a review log on the device.** One short line per review — card id, day number, grade, seconds, state before. About 40 bytes;
   10,000 reviews are 400 KB; the oldest are dropped beyond that. Nothing leaves the device. It gives FSRS something to be re-fitted on.
2. **Consent, in plain words.** For the log on the device: one switch in the settings, off by default, with «sil» (erase) beside it. For
   sharing: the student presses «dışa aktar» himself, sees the file, and sends it. No name, no e-mail, no text he typed, no story he read —
   only card ids and numbers, under a random number he can discard. For students under age, a guardian or the hoca agrees as well.
3. **First the rival, then the network.** On the collected log: (a) FSRS as it is; (b) FSRS with its 17 numbers re-fitted; (c) a small
   recurrent network. If (b) is as good as (c), take (b): it is already in the app and a teacher can explain it.
4. **What it must show before it plans one review:** lower log-loss than (b) on the last fifth of the reviews of learners it never saw,
   predicted and real recall within 3 points of each other in every tenth, and no review moved by more than half or double FSRS's interval.

**Not built this round:** the log (step 1) touches the app and needs the owner's yes; the network has no data to be tested on, and a network
tested on invented reviews would only show that it can learn the inventor's formula.

## What the owner decides
- Whether the app may keep a review log on the device (step 1), and the words of the consent switch.
- Whether about 30 madrasa students could send their exported logs after a month.
- Whether the straight line for the difficulty of a pasted text is wanted; it needs no network and no new data.
