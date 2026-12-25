# The day after the owner's training run (v376-LLM, written 2026-12-23, before any result)

The bar does not move: GEÇTİ and KALDI stay as the notebook prints them. This page says only what we do next. Nothing goes into the app on either answer.

## First, on both answers (half a day, no GPU)
Steps 1 to 4 are one command since v491: `python3 -I tools/llm/edu_intake.py edu2_sonuc.zip`. It refuses a damaged package (exit 2), stops when its own verdict differs from the notebook's (exit 3) or the run is not whole (exit 4), and writes the report and the blind sheet.

1. **Is the run whole?** `edu2_sonuc.zip`: 600 answers before and after, the pinned revision, how many rows were trained, does the loss still fall in the last third?
2. **The second reading** (`tools/llm/edu_second.py --panel … --pred before=… after=…`). The exam's «wrong» also counts lines that differ only in the governor or a clause, or say less. On office, state and sign alone:

| the exam's 200 iʿrāb questions | right / wrong, the exam's count | right / wrong, office + state + sign |
|---|---|---|
| the app's rule engine | 55.0 / 42.0 % | **91.0 / 5.5 %** |
| copying the same word's old line | 58.5 / 41.0 % | 84.0 / 13.5 % |

   So a model can beat the engine in the exam by its STYLE. It is better in grammar only if it also wins here: about 96 % right (18 questions are left in which the engine is not right).
3. **The gate** over the model's answers: how many refused, of what kind (`edu_gate.py measure --pred`, `edu_ex.py measure --pred`).
   The strict gate is for CHOOSING training rows, not for showing a line to a student: on the DEV half it was not built on, 9.2 % of what it passes (the same word's line from another story) is still wrong by the exam's count, and it keeps only 18.5 % of the right lines.
4. **The hoca** reads 60 lines without knowing the writer: 20 of the model, 20 of the engine, 20 authored.

## KALDI: each condition on its own
| failed | look at | then |
|---|---|---|
| **1** fewer than 4 tasks learned | which task, and «belli değil» or «geriledi». The book task has only 40 questions: it can stay undecided by its size alone | loss still falling: the same data for a second evening, from the saved part (the kit needs a small change for that). Loss flat: no more hours; change the data (below). «Geriledi» in one task: raise that task's share |
| **2** not better than engine AND copying | second reading | **worse or equal there too: the model stops writing iʿrāb lines.** The engine gives the fact, the model only words it (`edu_ex.py`). Better there but not in the exam: a matter of style, keep the task |
| **3** more than 20 % wrong lines | the fields that are wrong | office / state / sign above the engine's 5.5 %: more rows for the offices that fail. Below it: no new data for this; repair the exam's count for the NEXT round and set the next bar before training |
| **4** «there is a mistake» on more than 10 % of right sentences | the 40 clean sentences | clean to spoilt rows from 1 : 3 to 1 : 1. Until it passes, the model never judges a pupil's sentence |

Two or more failed: work on one cause at a time, in the order 4, 2, 3, 1. All four failed and the loss flat: stop this line; the templates and the engine already do the job.

## GEÇTİ: what it allows
1. Condition 4 rests on 40 sentences: 4 of 40 may be anything from 4 to 23 %. Run the other 741 clean DEV sentences first.
2. If the second reading agrees: let the model write lines ONLY where the engine is «open» (19 % wrong there on DEV; 7 % where it is «likely», under 2 % where it is «certain»). Every line goes through the gate, then to the hoca as a draft.
3. If only the exam says so: use it for wording, not for facts.
4. The TEST stories are opened once, when the owner says so. A smaller model for the phone comes only after that.

## What data the next round needs, in this order
1. **Read by the hoca: today 0 rows.** All authored lines are `pending`. Start with the 25 DEV words where the engine is «certain» and the authored line says otherwise (`certain-against-authored-v376.tsv`; about 5 of them differ only in wording), then the same list from TRAIN (about 270 at the same rate). It repairs engine and data at once: in 9 of the 25 the engine gives a kasra to a word that stands there with a fatḥa (مِصْرَ، دِمَشْقَ، حِمْصَ، عُمَرَ), in 2 to the dual يَدَيِ.
2. **Real pupils' mistakes.** The «find the mistake» rows come from 26,738 planted endings and only 726 authored mistakes. Needs the owner's yes to collect answers from the class.
3. **The offices where the engine fails** (wrong on DEV): badal 32 %, ism kāna 28 %, khabar 26 %, ḥāl 26 %, mafʿūl bih 21 %, ʿaṭf 19 %, naʿt 17 %. TRAIN is thin for badal (558), ḥāl (598), ism kāna (838), tamyīz (237).
4. **Fewer templates**: 60 % of the rows are filled from patterns.
5. **To settle**: al-Nadwī's rights (43,867 rows; the files without him are ready), and the 6 rows that read مِنْ as a noun.

Not next: a larger model, reward training, a server. None of them cures a fault listed here.
