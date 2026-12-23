# The iʿrāb-line LLM — design note (v372-LLM, 2026-12-21)

**The rule it lives under.** The madrasa books and the authored analysis decide; the engines built on them decide where they are certain;
a model is support. A fluent wrong explanation is the worst failure in a madrasa app — so this model's first job is narrow and checkable.

## What it does
Given a sentence as the author wrote it, one word marked ⟦…⟧ (and, optionally, the engines' analysis of that word as JSON), it writes that
word's **iʿrāb line in the house style** — «فَاعِلٌ مَرْفُوعٌ بِالضَّمَّةِ، مُضَافٌ», «فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ …». It is trained on the
shelf's own ≈ 100,000 authored lines (main sources only; every row carries its package's `pending-scholarly-review`), split by story so
that its test is whole stories it never saw. A second, small task: a course rule id + its matn → the course's EN / TR explanation.

## What it does not do
- It is **not** a chatbot and is **not** shown to students. It does not answer questions, give rulings, or explain beyond the line.
- It never overrides an authored line, a book, or an engine reading marked certain; it never decides what a check expects.
- It is not wired into the app. No weights are in the repository; the adapter is a file the owner keeps.

## How its lines are reviewed before anything ships
1. **Machine gate** (`tools/llm/iarab_eval.py`): every generated line is read by the app's OWN readers (`Yaqin369.read`,
   `CaseEngine.humanCase`, `SignEngine.authored`, `AmilEngine.word` — copied out of the page and proven identical on all 100,624 authored
   lines) into class, office, case, place, sign, governor and each clause's claims. Proven: 100 % self-agreement on the authored lines;
   corrupted lines caught (case 100 %, class 100 %, office 98.5 %, sign 96.4 % on DEV); 0 false alarms on 1,995 lines rephrased with the
   same claims.
2. **Engine cross-check** at authoring time (built in v376: `tools/llm/edu_gate.py`, measured in `research/llm/edu-gate-v376.txt`): where an
   engine contradicts the line, or the line contradicts itself, it is refused, not offered. Passing does not mean right: see the figures.
3. **The hoca** reads every line that survives, in the review sheets the project already uses; only his approval turns a draft into
   authored content. A line the model wrote is tagged as the model's until then.
4. **Ship gate**: the figures that would let it near a learner are not set by this round. The held-out TEST stories are scored once, at
   the end, and the owner decides.

## How it could help later
- **Drafting iʿrāb for a new story** — the slowest part of authoring: the model drafts, the engines filter, the hoca corrects. Corrections
  become new training rows (the shelf grows, the model improves, the review gets shorter).
- **Explaining a rule from the engines' verified output** — given what the engines are certain of (case, governor, the rule and its book),
  the model writes the plain-language sentence in EN / TR for the «Neden?» panel; the content is the engine's, only the wording is the model's.
- **A second reader for the hoca** — the model's line beside the authored one: where the two disagree, the hoca looks first.

## Risks, and what answers them
| risk | answer |
|---|---|
| fluent but wrong lines | the machine gate (contradictions counted, not guessed), engine refusal, the hoca's review; never live |
| learning the authors' slips | the shelf is still pending review: rows carry `review`; retrain on approved rows when they exist |
| copying instead of analysing (memorised sentences) | split by story + 5-gram walls between the sides; the TEST is read once |
| eval leakage (the owner's sentences, the eval sets, the locked sets) | the v371-M firewall reused (6-grams against all owner records and every DEV set, by machine, sums only); the locked sets are never opened |
| a licence the owner could lose | Apache-2.0 / MIT bases only; Gemma-, Llama-derived and non-commercial models excluded (`research/llm-licences-v372.md`) |
| the readers cannot see a claim | stated: a verb's office «مَعْطُوفٌ عَلَى …» and a sign statement far from its case word are visible to exact match only |
| cost on a T4 | measured speed printed by the notebook; resumable from Drive; a ≤ 2B first run |

## The next step: the educational model (v376-LLM, 2026-12-23)
One model, several checkable tasks: the iʿrāb line; why this ending (TR / EN); a hint that does not give the answer; find the mistake the
engines made in a sentence. Data `tools/llm/edu_sft.py` (counts, walls and the share of templates: `research/llm/edu-data-v376.txt`), examiner
`edu_eval.py`, Colab notebook `tools/llm/colab/edu_llm.ipynb` with its Turkish guide `README-edu.md`. It is still not a chatbot, still not
wired into the app, and no weights are in the repository. Small on-device networks are a separate question: `research/neural-education-2026-12-23.md`.

## Türkçe özet
Bu model **dar ve denetlenebilir** tek bir iş yapar: işaretli kelimenin i'râb satırını, hikâyelerdeki yazarın kendi satırları gibi, kitap
üslûbunda yazar. Kaynağımız rafın kendi ≈ 100.000 i'râb satırıdır; hikâyeye göre bölünür, test hikâyeleri hiç görülmez. Öğrenciye canlı
sohbet olarak verilmez; uygulamaya bağlanmaz. Üretilen her satır önce uygulamanın kendi okuyucularıyla (rol, i'râb, alâmet, âmil) yazarın
satırıyla karşılaştırılır — çelişki sayılır —, sonra motorların kesin hükümleriyle süzülür, en sonunda hoca okur ve onaylar. İleride:
yeni hikâyelere i'râb taslağı, motorların kesin çıktısından «Neden?» açıklaması (EN / TR), hocaya ikinci okuyucu. Lisans: yalnız Apache-2.0 /
MIT tabanlar (önerilen: Qwen3-4B-Instruct-2507; küçük seçenek: Qwen3-1.7B). Kitaplar ve yazarın tahlili karar verir; model yalnızca destektir.
