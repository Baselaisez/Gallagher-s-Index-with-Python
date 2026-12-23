# İlk eğitim dil modeli — Colab rehberi (v376-LLM)

## Ne yapacaksınız?

1. **Dosyayı koyun.** Drive'da `qissa_edu` adlı bir klasör açın. `qissa_edu_bundle.zip` dosyasını içine koyun. Zip'i açmayın.
2. **Defteri açın.** colab.research.google.com → Dosya → Not defteri yükle → `edu_llm.ipynb`.
3. **GPU seçin.** Çalışma zamanı → Çalışma zamanı türünü değiştir → **T4 GPU** → Kaydet.
4. **1, 2, 3 ve 4 numaralı hücreleri** sırayla çalıştırın (hücrenin solundaki üçgene basın; biri bitmeden ötekine basmayın).
   Drive izni sorulursa «İzin ver» deyin. 4'üncü hücre **hızlı denemedir**, yaklaşık 15 dakika sürer.
   - Sonunda **HAZIR** yazarsa devam edin.
   - **OLMADI** yazarsa durun ve yazdığı `.log` dosyasını geri gönderin. Bu bir hata değil, bir cevaptır.
5. **5, 6, 7 ve 8 numaralı hücreleri** çalıştırın. Toplam yaklaşık 3 saat sürer. Bilgisayar açık, sayfa açık kalsın.
6. **Tek dosyayı geri gönderin:** `qissa_edu/out/edu1_return.zip`.

## Colab yarıda koparsa

Defteri yeniden açın, T4 GPU'yu yeniden seçin, hücreleri **baştan sırayla** çalıştırın. Bitmiş işler atlanır. Eğitim, Drive'daki son kayıttan
sürer (yaklaşık her 10 dakikada bir kayıt yapılır). «GPU kotası doldu» derse ertesi gün aynı yerden devam edin.

## Hücreler ne yapar?

| Hücre | Ne yapar | Süre (tahmin) |
|---|---|---|
| 1 | GPU'ya bakar, Drive'ı bağlar | 1 dk |
| 2 | Programları kurar | 3 dk |
| 3 | Paketi açar. `SAAT = 2.5`: eğitim en çok bu kadar sürsün | 1 dk |
| 4 | Hızlı deneme: birkaç adım eğitir, yarıda keser, kaldığı yerden sürdürür, birkaç cevap yazdırır, hızı ölçer, planı yazar | 15 dk |
| 5 | **Önce** sınavı: model daha öğrenmeden soruları cevaplar | 10 dk |
| 6 | Eğitim. `loss` yavaşça küçülmeli; `hours_left` kalan saattir | en çok 2,5 saat |
| 7 | **Sonra** sınavı: aynı sorular. **KARAR** tablosunu ve birkaç cevabı yan yana yazar | 10 dk |
| 8 | Geri gönderilecek tek dosyayı hazırlar | 1 dk |

## KARAR tablosu nasıl okunur?

- **ÖĞRENDİ:** eğitimden sonra belirgin biçimde daha çok soruyu doğru bildi. **BELLİ DEĞİL:** fark şans olabilir. **GERİLEDİ:** kötüleşti.
- **«sonra yanlış»** en önemli sayıdır: modelin kitaba aykırı söz söyleme oranı.
- Altındaki iki satır modeli iki basit yöntemle karşılaştırır: uygulamanın kural motoru ve «aynı kelimenin eski satırını kopyala». Model bunları
  geçemezse işe yaramıyor demektir; bunu da açıkça yazar.
- **GENEL: GEÇTİ / KALDI.** Geçme şartı eğitimden önce yazıldı ve 5'inci hücrede, eğitim başlamadan ekrana çıkar. Dördü birden gerekir:
  (1) beş görevin en az dördü ÖĞRENDİ; (2) i'râb satırında kural motorundan da kopyalamadan da belirgin biçimde iyi; (3) i'râb satırlarında
  yanlış en çok %20 (kural motorunda bu %42); (4) doğru cümleye «yanlış var» deme en çok %10. **KALDI da değerli bir cevaptır.**
  GEÇTİ, «öğrenciye gösterilir» demek değildir: satırlar yine kapıdan ve hocadan geçer.
- Sorular, modelin eğitimde **hiç görmediği hikâyelerdendir**. Sizin sınav cümleleriniz ve kilitli testler bu pakette yoktur.

## Burada denenemeyen şeyler

Burada GPU yok. Denenen: aynı programın tamamı işlemcide, daha küçük bir modelle, baştan sona. Denenemeyen:
yarım hassasiyetli (fp16) eğitim, 4-bit yol (bitsandbytes), T4'teki hız ve bellek, gerçek Drive bağlantısı ve kopması, Colab'daki program sürümleri.
4'üncü hücre tam da bunları dener. Süreler bu yüzden tahmindir; gerçek hızı 4'üncü hücre ölçer.

---

**English.** Put `qissa_edu_bundle.zip` in `MyDrive/qissa_edu/`, open `edu_llm.ipynb` in Colab, choose a T4 GPU, run cells 1–4 (a 15-minute proof
that must end with HAZIR = ready), then 5–8 (about 3 hours), and send back `MyDrive/qissa_edu/out/edu1_return.zip`. After a disconnect run the cells
again from the top. To rebuild the bundle: `node tools/llm/edu_facts.js --out WORK/facts.jsonl`, `python3 tools/llm/edu_sft.py build --work WORK --facts
WORK/facts.jsonl`, `python3 tools/llm/edu_sft.py bundle --work WORK --out qissa_edu_bundle.zip`. The notebook's cells only call `tools/llm/edu_colab.py`.
