# İlk eğitim dil modeli — Colab rehberi

**Önce:** eski paketi ve eski defteri kullanmayın. İki yeni dosya birlikte değişir: `qissa_edu_bundle.zip` ve `edu_llm.ipynb`.

1. Drive'da `qissa_edu` klasörünü açın. Eski `qissa_edu_bundle.zip` dosyasını silin, yenisini koyun. Zip'i açmayın.
2. colab.research.google.com → Dosya → Not defteri yükle → yeni `edu_llm.ipynb`.
3. Çalışma zamanı → Çalışma zamanı türünü değiştir → **T4 GPU** → Kaydet.
4. Hücreleri sırayla çalıştırın. Biri bitmeden ötekine basmayın. Bilgisayar ve sayfa açık kalsın.

| Hücre | Ne yapar | Süre (tahmin) | Ne görmelisiniz |
|---|---|---|---|
| 1 | GPU'ya bakar, Drive'ı bağlar | 1 dk | «GPU: Tesla T4» |
| 2 | Programları kurar | 3 dk | «Programlar tamam.» |
| 3 | Paketi açar | 1 dk | «Hazır: …» |
| 4 | Önce bellek denemesi: verideki en büyük parçalar GPU'ya sığıyor mu? Sonra hızlı deneme; hızı ölçer, eğitimin biteceği saati yazar | 20 dk | **HAZIR** |
| 5 | Eğitimden önce sınav | 10 dk | «ÖNCEKİ cevaplar kaydedildi» |
| 6 | Eğitim; `loss` yavaşça küçülmeli | yaklaşık 2,5 saat; 2 saat 55 dakikada kendisi durur ve kaydeder | «Eğitim bitti.» |
| 7 | Eğitimden sonra aynı sınav | 10 dk | **GENEL: GEÇTİ** ya da **KALDI** |
| 8 | Geri gönderilecek dosyayı hazırlar | 1 dk | `edu1_return.zip` |

**Zamanınız azsa:** 3'üncü hücrede `SAAT = 1.5` yazın (en baştan ya da 4'ten sonra; 4 yeniden denemez, yalnız planı yeniden yazar). Her şey yaklaşık bir
saat kısalır. Model yine kaydedilir ve sınanır, ama daha az satır gördüğü için daha az öğrenmiş olabilir.

5. **Tek dosyayı geri gönderin:** Drive'da `qissa_edu/out/edu1_return.zip`.

## Bir şey ters giderse

- **OLMADI yazarsa:** altında sebep ve ne yapacağınız yazar. Aynı hücrede ikinci kez OLMADI görürseniz durun; Drive'da `qissa_edu/runs/edu1`
  klasöründeki `.log` dosyalarını geri gönderin. Bu da işe yarar bir cevaptır.
- **«Bu plan çok uzun» yazarsa:** 3'üncü hücrede `SAAT` sayısını, yazının söylediği sayı yapın; 3 ve 4'ü yeniden çalıştırın.
- **Colab koparsa, «oturum kilitlendi» derse ya da hücre sessizce durursa:** T4 GPU'yu yeniden seçin, hücreleri 1'den başlayarak çalıştırın.
  Bitmiş işler atlanır, eğitim son kayıttan sürer (yaklaşık 10 dakikada bir kayıt).
- **«GPU kotası doldu» derse:** ertesi gün aynı yerden devam edin.
- **GPU belleği yetmezse:** bu, 4'üncü hücrenin ilk dakikalarında belli olur; defter sığan boyu kendisi seçer. «sığmadı» satırları hata değildir.

## Sonuç iyi mi?

7'nci hücre **GEÇTİ** ya da **KALDI** yazar. Şart eğitimden önce yazıldı; dördü birden gerekir: beş görevin en az dördü öğrenilmiş; i'râb satırında
kural motorundan ve eski satırı kopyalamaktan belirgin biçimde iyi; yanlış satır en çok %20; doğru cümleye «yanlış var» deme en çok %10.
KALDI da değerli bir cevaptır. GEÇTİ, «öğrenciye gösterilir» demek değildir: satırlar önce kapıdan, sonra hocadan geçer.

**Bilinmesi gereken — denenmeyenler:** burada GPU yok. Defterin 3–8 numaralı hücreleri bu yeni paketle baştan sona yalnız **minyatür** bir modelle,
işlemcide denendi: bu, adımların çalıştığını gösterir, modelin öğreneceğini göstermez. **Asıl model (Qwen3-1.7B) hiç eğitilmedi.** T4'teki hız ve
bellek, 1 ve 2 numaralı hücreler ve Drive'ın kopması da denenmedi. 4'üncü hücre, 3 saat harcanmadan önce asıl modeli GPU'da dener. Süreler tahmindir.
