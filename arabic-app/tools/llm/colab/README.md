# The iʿrāb-line model on Colab · İ'râb satırı modeli Colab'da (v372-LLM)

> The next step is the educational model of v376: `edu_llm.ipynb` with the Turkish guide `README-edu.md`. This page describes the earlier, narrower v372 notebook.

## Türkçe

**Bu nedir?** Hikâyelerdeki yazarın kendi i'râb satırlarından («مُبْتَدَأٌ مَرْفُوعٌ وَعَلَامَةُ رَفْعِهِ الضَّمَّةُ …») öğrenen küçük, açık
lisanslı (Apache-2.0) bir dil modeli. Görevi dar ve ölçülebilir: **bir cümledeki işaretli kelimenin i'râb satırını, kitap üslûbunda
yazmak.** Yalnızca yeni hikâye yazılırken taslak üretir; her satırı hoca okur ve onaylar. Öğrencilere canlı sohbet olarak verilmez.

**Ne yüklenecek?** Tek dosya: `qissa_iarab_bundle.zip` (≈ 5 MB; içinde eğitim ve DEV verisi, TEST'in yalnızca soruları, betikler).
Google Drive'da `Drive'ım/qissa_llm/` klasörüne koyun (ya da 3. hücrede yükleyin). Defter: `finetune_iarab.ipynb`.

**Neye basılacak?**
1. Colab'da defteri açın → **Çalışma zamanı → Çalışma zamanı türünü değiştir → T4 GPU**.
2. Hücreleri sırayla çalıştırın: **1** (GPU ve Drive — Drive izni ister), **2** (paketler), **3** (paket), **4** (ayarlar), **5** (eğitim).
3. Eğitim bitince **6** (DEV ölçümü) ve **9** (dışa aktarma). 7 ve 8 isteğe bağlıdır.
4. Colab koparsa: defteri yeniden açın, 1–4'ü ve sonra 5'i yeniden çalıştırın — eğitim **Drive'daki son kayıttan devam eder**.

**İlk koşu ve ana koşu.** 4. hücrede `BASE = 'Qwen/Qwen3-1.7B'`, `RUN_NAME = 'r1-qwen3-1.7b'` ile başlayın (küçük model, tek oturum).
Sonra ana koşu: `BASE = 'Qwen/Qwen3-4B-Instruct-2507'`, `RUN_NAME = 'r2-qwen3-4b'` (iki oturuma yayılabilir; devam eder).

**T4'te ne kadar sürer? (TAHMİN — burada GPU yok, ölçülmedi)** Bir geçiş ≈ 15,7 milyon token. 1.7B: yaklaşık **1,5–3 saat**;
4B: yaklaşık **3,5–7 saat** (`TRAIN_ROWS = 30000` ile yarısı kadar). Gerçek hızı 5. hücre ilk dakikalarda yazar: `tokens_per_s` ve
`hours_left` satırlarına bakın. DEV ölçümü (2.000 satır) ≈ 10–20 dk, TEST (10.422 satır) ≈ 30–60 dk.

**Ne geri gönderilecek?** `Drive'ım/qissa_llm/out/<RUN_NAME>_return.zip` (9. hücre indirir): LoRA adaptörü, kayıtlar, DEV tahminleri ve
puanı, (yaptıysanız) TEST tahminleri. Model ağırlığının kendisi gönderilmez — adaptör tahminen 1.7B için ≈ 70 MB, 4B için ≈ 130 MB'tır (0.6B'de ölçülen: 39 MB).

## English

**What it is.** A small open model (Apache-2.0) fine-tuned on the stories' AUTHORED iʿrāb lines. Its one job: **write the iʿrāb line of
the marked word in a sentence, in the house style.** It drafts at authoring time only; the hoca reviews every line; no student sees it.

**Upload** one file, `qissa_iarab_bundle.zip` (≈ 5 MB: TRAIN and DEV, the TEST questions without their answers, the scripts), to
`MyDrive/qissa_llm/` (or upload it in cell 3). It is built here by
`python3 tools/llm/iarab_sft.py build --work WORK --engine WORK/engine_shelf.jsonl` then `python3 tools/llm/iarab_sft.py bundle --work WORK --out qissa_iarab_bundle.zip`.

**Press:** Runtime → Change runtime type → **T4 GPU**; run cells **1–5** (train), then **6** (DEV score) and **9** (export). If Colab
disconnects, run 1–4 and 5 again: training resumes from the last checkpoint on Drive (every 200 steps).

**Runs.** First `Qwen/Qwen3-1.7B` (the ≤ 2B option, one session), then the recommended `Qwen/Qwen3-4B-Instruct-2507`. Settings are in cell 4
(`WITH_ENGINE = True` adds the engines' analysis of the word to the prompt — a second comparison).

**Time on a T4 — ESTIMATES, not measured** (no GPU here): one pass ≈ 15.7 M tokens; 1.7B ≈ 1.5–3 h, 4B ≈ 3.5–7 h. Cell 5 prints the
measured `tokens_per_s` and `hours_left` within minutes. What WAS run: the same script on a CPU here (Qwen3-0.6B, LoRA without 4-bit),
training, resuming, generating and scoring end to end — the 4-bit / GPU path (bitsandbytes, fp16) could not be run here.

**Send back** `MyDrive/qissa_llm/out/<RUN_NAME>_return.zip`. At home: `python3 tools/llm/iarab_eval.py score --gold WORK/iarab_dev.jsonl
--pred pred_dev.jsonl` repeats the DEV score; the TEST predictions are scored once with `--final`.
