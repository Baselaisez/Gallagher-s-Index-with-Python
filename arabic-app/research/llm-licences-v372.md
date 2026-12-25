# The base models for the iʿrāb-line model — a licence survey (v372-LLM, 2026-12-21)

Read on huggingface.co on 2026-12-21: each model's API record (`/api/models/<id>`: the card's `license` field, `base_model`, gating, the
weight count) and its README (licence section, languages, how it was made). The cards are kept in the scratch folder
(`…/scratchpad/llm/cards/`). **The rule applied:** only a licence that lets the owner use the model in his commercial web app with no
use-policy the licensor can change or revoke — Apache-2.0, MIT or equal — may be recommended, and a model **derived** from a base under
another licence carries that base's terms whatever its own card says. «Fits a T4» = trainable with QLoRA (4-bit) on a 15 GB T4.

## Permissive — may be used

| model | weights | licence (card) | commercial | Arabic | T4 QLoRA | note |
|---|---:|---|---|---|---|---|
| **Qwen/Qwen3-4B-Instruct-2507** | 4.02 B | **Apache-2.0** (LICENSE file: Apache 2.0) | yes | multilingual (card: «multiple languages»; Qwen3: «100+ languages») — Arabic not named on this card | yes | **recommended base**: plain `Qwen3ForCausalLM`, text only, no thinking mode, the same tokenizer as the smoke model |
| **Qwen/Qwen3-1.7B** | 2.03 B | **Apache-2.0** | yes | «100+ languages and dialects» | yes, fast | **the ≤ 2B option** and the first run (same architecture and tokenizer) |
| Qwen/Qwen3-0.6B | 0.75 B | Apache-2.0 | yes | as Qwen3 | (CPU) | the CPU smoke model here — proves the notebook's code, not the task |
| Qwen/Qwen3-8B | 8.19 B | Apache-2.0 | yes | as Qwen3 | yes, slow (≈ 2× the 4B) | a later, larger run if the 4B is not enough |
| Qwen/Qwen3.5-0.8B · 2B · 4B · 9B | 0.87 · 2.27 · 4.66 · 9.65 B | Apache-2.0 | yes | «201 languages and dialects» | 2B / 4B yes | newer, but a vision-language model (`Qwen3_5ForConditionalGeneration`, transformers ≥ 4.57-dev): kept for a later comparison, not the first run |
| Qwen/Qwen2.5-0.5B · 1.5B · 7B-Instruct | 0.49 · 1.54 · 7.62 B | Apache-2.0 | yes | Arabic named on the card | yes | the previous generation; **Qwen2.5-3B is NOT Apache** (below) |
| humain-ai/ALLaM-7B-Instruct-preview | 7.00 B | Apache-2.0 (card metadata; the card says «see the LICENSE file» and the repository has **no LICENSE file**) | yes, by the metadata | **Arabic specialist** (SDAIA; trained from scratch: 4 T English + 1.2 T Arabic/English tokens) | yes (4,096-token context) | the best Arabic candidate by design — ask the owner to confirm the licence text before a run; a second comparison run |
| ibm-granite/granite-3.3-2b · 8b-instruct | 2.53 · 8.17 B | Apache-2.0 | yes | Arabic named | yes | permissive, Arabic weaker by design (12 languages) |
| microsoft/Phi-4-mini-instruct | 3.84 B | MIT | yes | Arabic named | yes | permissive; a possible comparison |
| google/gemma-4-E2B-it · E4B-it | 5.12 · 8.00 B (multimodal) | Apache-2.0 on the card (its link, ai.google.dev, could not be opened from here) | yes, by the card | «over 140 languages» | E2B likely | any-to-any multimodal architecture; **earlier Gemma generations are NOT permissive** (below) — read the linked page before using |
| inception42/Jais-3-0.9B · 7B | 0.9 · 7 B | Apache-2.0 | yes | Arabic-centred | yes | needs `trust_remote_code` (custom `K2HorizonForCausalLM` code runs on load) — left out of the first runs for that reason, not the licence |

## Excluded — and why

| model | licence | why excluded |
|---|---|---|
| Qwen/Qwen2.5-3B-Instruct | **qwen-research** | research licence, not commercial |
| google/gemma-2 · gemma-3 (1B, 2B, 4B) | **Gemma Terms of Use** | a use policy the licensor may update; derivatives carry it |
| silma-ai/SILMA-9B · SILMA-Kashif-2B | **gemma** | Gemma-based, Gemma terms |
| QCRI/Fanar-1-9B-Instruct | card says Apache-2.0, **but** «we continually pretrain the `google/gemma-2-9b` model» | a Gemma-2 derivative: the Gemma terms travel with it — not a licence the owner can rely on |
| QCRI/Fanar-2-27B-Instruct | Apache-2.0 card, `base_model: google/gemma-3-27b-pt` | Gemma-3 derivative, and 27 B does not fit a T4 |
| FreedomIntelligence/AceGPT-v2-8B-Chat | card says Apache-2.0, **but** built on `Meta-Llama-3-8B` | the Llama 3 community licence binds derivatives |
| meta-llama/Llama-3.1-8B · 3.2-1B · 3B | **llama3.1 / llama3.2** | Meta's licence: acceptable-use policy, attribution, a user cap — a licence that can be lost |
| CohereLabs/aya-expanse-8b · c4ai-command-r7b-arabic | **CC-BY-NC-4.0** | non-commercial |
| tiiuae/Falcon-H1-1.5B · Falcon3-7B | **Falcon LLM licence** | TII's own terms and acceptable-use policy |
| Navid-AI/Yehia-7B-preview | Apache-2.0, gated (manual) | an ALLaM fine-tune: try ALLaM itself first |
| inceptionai/jais-* (old ids) | — | the records are gone from huggingface.co (moved to inception42/…) |

## The recommendation

1. **Run 1 — Qwen/Qwen3-1.7B** (Apache-2.0, ≤ 2B): the whole pipeline on the T4 in one session, a first DEV figure.
2. **Run 2 — Qwen/Qwen3-4B-Instruct-2507** (Apache-2.0): the recommended base; one pass over the training rows, continued over two
   sessions if Colab stops (the notebook resumes from Drive).
3. **Run 3 (optional) — ALLaM-7B-Instruct-preview**, the Arabic specialist, once the owner has confirmed its licence text — compared with
   Run 2 on the same DEV with the same evaluator. The figures decide, not the names.
No model is shipped in the app by this round; the adapter is a file the owner keeps. Whatever base is chosen, its licence text is saved
next to the adapter (the notebook's `args.json` names the base).

## Second look, 2026-12-23 (v376-LLM) — what huggingface.co published since
Asked again through the hub's own API, organisation by organisation, licence read from each model card. Some lists answered «too many requests»
(ALLaM-AI, MiniCPM, the language filter «ar»): those stay unchecked.

| Model | Licence | Size | Arabic / Turkish | Why (not) |
|---|---|---|---|---|
| **Qwen/Qwen3-1.7B** (rev. 70d244cc) | Apache-2.0, LICENSE file present | 2.0 B | both | **kept: the base.** Downloaded here, checksums equal the hub's; fp16 is safe (largest activation 14,872 of 65,504) |
| Qwen/Qwen3-4B-Instruct-2507 (rev. cdbee75f) | Apache-2.0 | 4.0 B | both | second choice, two sittings on a T4 |
| Qwen4 (35B-A3B only) | Apache-2.0 | 35 B | both | too large for a T4; no small Qwen4 is public |
| ibm-granite/granite-4.1-3b, granite-4.0-micro | Apache-2.0 | 3.4 B | Arabic named, Turkish not | larger, and the explanations are Turkish |
| microsoft/Aion-1.0-Instruct-2.3B | MIT | 2.3 B | neither | — |
| allenai/olmicro (0.3–2.7 B) | Apache-2.0 | | English only | — |
| HuggingFaceTB/SmolLM3-3B | Apache-2.0 | 3.1 B | a little Arabic, no Turkish | — |
| Qwen/Qwen3.5-2B | Apache-2.0 | 2 B | both | a picture-and-text architecture: more parts to fail for a first run |
| LiquidAI LFM3, NVIDIA Nemotron, ytu CulTURLU-Gemma, EuroLLM (gated) | other / gemma / gated | | | excluded: not Apache-2.0 or MIT, or not readable without an account |
| ALLaM-7B | still no LICENSE file | 7 B | Arabic | excluded as before |

**Unchanged recommendation: Qwen3-1.7B.**
