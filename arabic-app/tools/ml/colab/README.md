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

**If something stops (v373):**
- Every step now prints its own lines in the notebook. If a cell stops, copy the last 30 lines **above** the red «stopped» line —
  they hold the reason.
- **The base model** is downloaded from Hugging Face once, into `MyDrive/qissa_ft_v372/base_camelbert_ca/`. Every later step reads
  that copy. If the download is refused (Hugging Face limits downloads from Colab's shared addresses), make a free Hugging Face
  account → Settings → Access Tokens → a «read» token. Then, in Colab, click the key icon (Secrets) → add `HF_TOKEN` with the token
  and turn on «Notebook access». Run all again.
- **A cut session** (the browser closed, the 12-hour limit): open the notebook again and press Run all. Finished seeds say
  «already done», and the running seed continues from its last checkpoint in Drive.
- **Which bundle:** cell 2 prints the bundle's `manifest.json`. Its `made` date and `dev_rows` must be the ones we sent with it.
  If they are not, the bundle in Drive is an older one: replace it and run all again.
- **What we do with the three files:** `python3 -I tools/ml/ft_intake.py --work WORK --zips FOLDER --out OUT` unpacks and checks
  them (nothing outside DEV may come back). It then prints the model against the engines on DEV: the engine alone, the model
  alone, and the support-only rule — the engine's answer stays first, and the model only offers its reading beside an
  undecided word. A dry run of the three notebooks on a CPU (`tools/ml/colab/dryrun.py`) proves that path before you start.

**Bir şey durursa (v373):**
- Her adım artık kendi satırlarını defterde yazar. Bir hücre durursa, kırmızı «stopped» satırının **üstündeki** son 30 satırı
  kopyalayıp gönderin; sebep oradadır.
- **Taban model** Hugging Face'ten bir kez indirilir: `MyDrive/qissa_ft_v372/base_camelbert_ca/`. Sonraki her adım bu kopyayı okur.
  İndirme reddedilirse (Hugging Face, Colab'ın ortak adreslerinden yapılan indirmeleri sınırlar), ücretsiz bir Hugging Face hesabı
  açın → Settings → Access Tokens → «read» yetkili bir anahtar alın. Sonra Colab'da anahtar simgesine (Secrets) tıklayın →
  `HF_TOKEN` adıyla ekleyin ve «Notebook access»i açın. Sonra Tümünü çalıştır.
- **Oturum kesilirse:** defteri yeniden açıp Tümünü çalıştır'a basın. Biten tohumlar «already done» der; yarım kalan tohum, Drive'daki
  son kontrol noktasından devam eder.
- **Hangi paket:** 2. hücre paketin `manifest.json` dosyasını yazar. Oradaki `made` tarihi ve `dev_rows` sayısı, paketle birlikte
  gönderdiğimiz değerlerle aynı olmalı. Değilse Drive'daki paket eskidir: değiştirip Tümünü çalıştır.
- **Gönderdiğiniz üç dosyayla ne yaparız:** `ft_intake.py` dosyaları açar ve denetler (DEV dışında hiçbir satır gelmemeli). Sonra
  DEV'de modeli motorlarla karşılaştırır: motor tek başına, model tek başına ve «yalnız destek» kuralı. Bu kurala göre motorun
  cevabı hep önde kalır; model yalnız karar verilmemiş bir kelimenin yanında kendi okuyuşunu önerir.


**Two more notebooks (v373):**

| step | notebook | upload | send back |
|---|---|---|---|
| 4 | `final_test.ipynb` — your TEST sentences, read ONCE: the kept model (and the students) alone against your gold; the model is frozen in Drive before the test file is opened, a second run is refused | `qissa_test_bundle_v372.zip` | `qissa_final_test_v372.zip` (small) |
| 5 | `teach_v2.ipynb` — (a) the students distilled again with a large BARE transfer set (letters only), the step chosen on DEV without the dev-side books; (b) the teacher vowels the bare text for about an hour (silver, for the app's clean vowelling prior) | `qissa_teach_v373.zip` (55 MB) | `qissa_students_v373.zip`, `qissa_silver_v373.zip` |

The bare text of `teach_v2` is classical books (authors died ≤ 1300 H) with every vowel mark stripped: the books were chosen from a vowelled
Shamela dump, but this file carries letters only, so no editor's vowelling travels in it.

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

**İki defter daha (v373):**

| adım | defter | yükleyin | geri gönderin |
|---|---|---|---|
| 4 | `final_test.ipynb` — TEST cümleleriniz BİR KEZ okunur: tutulan model (ve öğrenciler) sizin cevaplarınızla karşılaştırılır; test dosyası açılmadan önce model Drive'da dondurulur, ikinci çalıştırma reddedilir | `qissa_test_bundle_v372.zip` | `qissa_final_test_v372.zip` (küçük) |
| 5 | `teach_v2.ipynb` — (a) öğrenciler büyük bir HAREKESİZ aktarım kümesiyle yeniden damıtılır; adım, dev-side kitapları olmadan DEV'de seçilir; (b) öğretmen harekesiz metni yaklaşık bir saat harekeler (uygulamanın temiz hareke modeli için gümüş veri) | `qissa_teach_v373.zip` (55 MB) | `qissa_students_v373.zip`, `qissa_silver_v373.zip` |

`teach_v2`'nin harekesiz metni klasik kitaplardır (müellifler h. 1300'den önce vefat etmiş); bütün harekeler silinmiştir. Kitaplar harekeli bir
Şamile dökümünden seçildi, ama bu dosyada yalnız harfler vardır: hiçbir muhakkikin harekesi taşınmaz.

## Round 3 (v374): `round3.ipynb`

One notebook and one bundle, `qissa_round3_v374.zip` (made by `tools/ml/ft_round3.py build`; its docstring holds the reasons and the rule).
It trains a teacher that has never seen the selection set, a 6-layer student for 30,000 steps, and the same student for 7,000 steps as the
control. About 2 hours on a T4 (estimate from round 2's logs, not run on a GPU): teacher 15 min, long student 65, control 15, the rest 10–20.
The base model kept in Drive by round 2 is used again. Send back `qissa_round3_students_v374.zip` and `qissa_round3_teacher_v374.zip`.

**Türkçe.** `qissa_round3_v374.zip` dosyasını Drive'da `MyDrive/qissa_ft_v372/` klasörüne koyun, `round3.ipynb` defterini T4 GPU ile açın ve
Tümünü çalıştır'a basın. Yaklaşık 2 saat sürer (tahmin; GPU'da denenmedi). Oturum koparsa yine Tümünü çalıştır'a basın. Sonunda yazılan iki zip dosyasını gönderin.
