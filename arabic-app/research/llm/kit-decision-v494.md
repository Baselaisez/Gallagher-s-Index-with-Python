# A choosing language model for the open words: kit NO (v494-SIN, 2026-12-26)

**The question.** Where the engine leaves a noun open, two witnesses stand beside each other: the engine's guess and the app's small net. Is a language model that chooses between them worth an evening of the owner in Colab? Only if all three gates hold (`tools/ustad_open.js`; intervals 95 %, bootstrap by story, seed 494).

| gate | bare, 2,645 open | vowelled, 1,130 open | 20 later stories: bare 453 / vowelled 191 | holds |
|---|---|---|---|---|
| 1. the owner's training run accepted | one of four conditions met (`result-edu2-2026-12-26.md`) | the same | – | **no** |
| 2. a PERFECT chooser gains at least 5 points over the net | +4.5 [3.6, 5.5] | +7.3 [5.6, 9.1] | +3.3 [0.9, 6.2] / +5.8 [1.7, 10.1] | **bare no**, vowelled yes |
| 3. a plain logistic rule gets less than half of that | 19 % | 42 % | −7 % / 45 % | yes, on vowelled text narrowly |

**Kit no**, because gate 1 is shut, and gate 2 is shut on bare text.

| rival, right on the open nouns | bare | vowelled |
|---|---|---|
| the engine's guess | 62.9 % [60.9, 65.0] | 65.1 % [61.4, 68.9] |
| the net | 86.7 % [85.0, 88.3] | 82.2 % [79.6, 84.9] |
| the net if p ≥ .5, else the engine | 86.7 % [85.0, 88.4] | 83.5 % [81.0, 86.1] |
| logistic rule over both | 87.5 % [86.0, 89.1] | 85.3 % [82.7, 87.8] |
| the net held to the WRITTEN ending (`SignEngine`) | – | 82.8 % [80.2, 85.4] |
| perfect chooser | 91.2 % [89.9, 92.5] | 89.6 % [87.6, 91.5] |

The language model itself was not asked these words. On its own exam (600 DEV questions, other stories) it was wrong on 17 of 38 words that the engine leaves open (the engine on 4 of 38), and called 31 of 40 right sentences wrong.

**What helps without a model.** Where engine and net name the same office and the net has p ≥ .8, they are right in 98.7 % [97.8, 99.5] bare and 99.1 % [98.2, 99.8] vowelled; that is just under half of the open nouns. Holding the net to the written ending is worth little: +0.6 points [−0.5, 1.8].

**What would have to change.** A next model passes the bar fixed before its training; and the prize is counted again on text that none of us has seen (the owner's sentences, `tools/ustad_intake.py`).

**Caveats.** Rules of the engine were mended while these stories came in, so it looks better here than on foreign text. The truth is our own iʿrāb line, most of it not yet read by the hoca. The reading of the written ending was mended once after a first count on these same stories (a diptote's fatḥa, «ـَانِ»); the held net's total stayed 936 on the 127 stories (single words moved both ways) and rose from 161 to 163 on the 20 later ones.
