# Qissa model, round 2 — Colab project (v372-FT)

Three notebooks, run in this order on Google Colab with a **T4 GPU**. Everything is kept in Google Drive
(`MyDrive/qissa_ft_v372/`), so a cut session continues where it stopped: open the notebook again and press **Run all**.
No notebook reads the TEST sentences: the bundle has none, and every notebook stops if it finds a test file or a TEST row.

## English

**Before you start (on our side):** `python3 tools/ml/ft_data.py build --work WORK …` then
`python3 tools/ml/ft_data.py bundle --work WORK --out qissa_ft_bundle_v372.zip`. That makes the main bundle: the stories, your
TRAIN records, the Qurʾān verses' own vowels; no GPL text, no TEST record. Its `manifest.json` lists what is inside.

| step | notebook | upload | press | how long (estimate, not measured on a GPU) | send back |
|---|---|---|---|---|---|
| 1 | `train_v2.ipynb` | `qissa_ft_bundle_v372.zip` (put it in `MyDrive/qissa_ft_v372/`, or pick it when asked) | Runtime → Change runtime type → T4 GPU, then Runtime → Run all | about 15–20 min a seed, about 1 hour for the three seeds | `qissa_run_v372.zip` (about 230 MB) |
| 2 | `distill.ipynb` | nothing new (it finds step 1 in Drive) | Run all | about 10–15 min a student, two students | `qissa_students_v372.zip` (about 100 MB) |
| 3 | `export_onnx.ipynb` | nothing new | Run all (it works without a GPU: set `ALLOW_CPU = True` in cell 0) | a few minutes a student | `qissa_onnx_v372.zip` (about 60 MB) |

What each one does:
1. **train_v2** trains the 12-layer model with four heads: the ending, the role, the case, and the vowel of every letter. It
   runs three seeds (371, 372, 373) of six passes each. The kept seed is chosen by the rule written before the run. Then it
   fits one temperature per head (calibration) on DEV only, and draws the curves.
2. **distill** teaches two small students from the kept model: s4 (4 layers) and s6 (6 layers). It then measures how often
   each agrees with the teacher on DEV.
3. **export_onnx** makes the 8-bit ONNX file of each student and measures its size and speed on one CPU thread. It writes the
   web-trial folder that `tools/ml/web/index.html` opens in a browser.

If a cell stops with an error, copy the last lines and send them. The files you send back go into our scratch folder, never into
the repository. Then `ft_eval.py dev` compares the model with the engines, and the new TEST records are read once.

## Türkçe

**Başlamadan önce (bizim tarafta):** `python3 tools/ml/ft_data.py build --work WORK …`, sonra
`python3 tools/ml/ft_data.py bundle --work WORK --out qissa_ft_bundle_v372.zip`. Bu, ana paketi yapar: hikâyeler, sizin TRAIN
kayıtlarınız, Kur'ân âyetlerinin kendi harekeleri. Pakette GPL metin ve TEST kaydı yoktur. İçinde ne olduğunu `manifest.json`
gösterir.

| adım | defter | yükleyin | basın | süre (tahmin; GPU'da ölçülmedi) | geri gönderin |
|---|---|---|---|---|---|
| 1 | `train_v2.ipynb` | `qissa_ft_bundle_v372.zip` (`MyDrive/qissa_ft_v372/` içine koyun ya da sorulunca seçin) | Çalışma zamanı → Çalışma zamanı türünü değiştir → T4 GPU, sonra Çalışma zamanı → Tümünü çalıştır | tohum başına yaklaşık 15–20 dk, üç tohum yaklaşık 1 saat | `qissa_run_v372.zip` (yaklaşık 230 MB) |
| 2 | `distill.ipynb` | yeni bir şey yok (1. adımı Drive'da bulur) | Tümünü çalıştır | öğrenci başına yaklaşık 10–15 dk, iki öğrenci | `qissa_students_v372.zip` (yaklaşık 100 MB) |
| 3 | `export_onnx.ipynb` | yeni bir şey yok | Tümünü çalıştır (GPU'suz da çalışır: 0. hücrede `ALLOW_CPU = True` yapın) | öğrenci başına birkaç dakika | `qissa_onnx_v372.zip` (yaklaşık 60 MB) |

Her defter ne yapar:
1. **train_v2**, 12 katmanlı modeli dört başlıkla eğitir: kelimenin sonu (i'râb harekesi), görevi, hâli (ref/nasb/cer/cezm/mebnî)
   ve her harfin harekesi. Altı turluk üç tohum çalıştırır (371, 372, 373). Tutulacak tohumu, çalıştırmadan önce yazılan kural
   seçer. Sonra yalnız DEV üzerinde her başlık için bir sıcaklık ayarlar (kalibrasyon) ve eğrileri çizer.
2. **distill**, tutulan modelden iki küçük öğrenci yetiştirir: s4 (4 katman) ve s6 (6 katman). Sonra DEV'de her birinin
   öğretmenle ne kadar aynı cevabı verdiğini ölçer.
3. **export_onnx**, her öğrencinin 8 bitlik ONNX dosyasını yapar ve tek CPU çekirdeğinde boyutunu ve hızını ölçer.
   `tools/ml/web/index.html` sayfasının tarayıcıda açtığı web deneme klasörünü yazar.

Bir hücre hata verip durursa son satırları kopyalayıp gönderin. Gönderdiğiniz dosyalar depoya değil, bizim geçici klasörümüze
girer. Sonra `ft_eval.py dev` modeli motorlarla karşılaştırır ve yeni TEST kayıtları bir kez okunur.
