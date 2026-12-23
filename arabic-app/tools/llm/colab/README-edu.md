# İlk eğitim dil modeli — Colab rehberi

Toplam **yaklaşık 3 saat 15 dakika** (tahmin); yarım saat da pay bırakın. İlk 25 dakikada başında durun, sonrası kendisi yürür.

## Hazırlık

1. drive.google.com → **Drive'ım**. En az **5 GB boş yer** olsun (sol altta «Depolama»); gerekirse çöp kutusunu boşaltın.
2. `qissa_edu` klasörü yoksa: Yeni → Yeni klasör → adı tam olarak `qissa_edu`. İçinde eski `qissa_edu_bundle.zip` varsa silin.
3. Yeni `qissa_edu_bundle.zip` dosyasını (33 MB) bu klasöre sürükleyin; zip'i açmayın. Yükleme bitene kadar bekleyin. Adının sonunda «(1)» olmasın.
4. colab.research.google.com → Dosya → **Not defteri yükle** → yeni `edu_llm.ipynb`.
5. Çalışma zamanı → **Çalışma zamanı türünü değiştir** → **T4 GPU** → Kaydet.
6. Bilgisayarın **uyku kipini kapatın**, şarja takın, kapağı kapatmayın.

## Çalıştırma

**1, 2, 3, 4'ü sırayla** çalıştırın; biri bitmeden ötekine basmayın. 4'ün sonunda **HAZIR** yazınca **5, 6, 7 ve 8'e arka arkaya basın**: sıraya
girerler, kendileri çalışırlar. Yarım saatte bir sayfaya bakın; Colab «orada mısınız» ya da «robot değilim» diye sorarsa tıklayın.

| Hücre | Ne yapar | Süre (tahmin) | Ne görmelisiniz |
|---|---|---|---|
| 1 | Drive'ı bağlar, GPU'ya bakar. İzin penceresinde zip'i koyduğunuz hesabı seçin, **bütün kutuları** işaretleyin | 1 dk | «GPU: Tesla T4» |
| 2 | Programları kurar. Kırmızı İngilizce satırlar çıkabilir; zararsızdır | 3 dk | en sonda «Programlar tamam.» |
| 3 | Paketi açar | 1 dk | «Hazır: …» |
| 4 | Bellek denemesi, hızlı deneme, bitiş saati. İlk dakikalarda uzun süre yeni satır gelmeyebilir | 20 dk | **HAZIR** |
| 5 | Eğitimden önce sınav | 10 dk | «ÖNCEKİ cevaplar kaydedildi» |
| 6 | Eğitim. `loss` inip çıkabilir; bir saat sonra baştakinden küçük olması yeter | en çok 2 saat 55 dk | «✓ Drive'a kaydedildi», sonunda «Eğitim bitti.» |
| 7 | Eğitimden sonra aynı sınav | 10 dk | **KARAR: GEÇTİ** ya da **KALDI** |
| 8 | Gönderilecek dosyayı hazırlar | 1 dk | `edu2_sonuc.zip` |

**Gönderin:** küçük dosya, `edu2_sonuc.zip` (inmezse Drive'da `qissa_edu/out`). Büyük dosya `edu2_return.zip` (yaklaşık 70 MB, tahmin) Drive'da **kalsın**.

**Zamanınız azsa:** 3'üncü hücrede `SAAT = 1.5` yazın, sonra **3'ü ve 4'ü yeniden çalıştırın** (4 bu kez kısa sürer). Bunu 6'ncı hücreden önce yapın.

> **YAPMAYIN:** `qissa_edu/runs` klasörünü silmeyin · `ISIM` satırını değiştirmeyin · defteri iki sekmede çalıştırmayın · iş sürerken çalışma
> zamanı türünü değiştirmeyin · eğitim için «GPU olmadan bağlan»ı kabul etmeyin.

## Bir şey ters giderse

- **Sayfaya döndünüz, emin değilsiniz:** çalışan hücreye bakın. Solundaki işaret dönüyor ya da yeni satır geliyorsa dokunmayın. «Yeniden bağlan» yazıyorsa basın.
- **Oturum kapanmışsa, ertesi gün de:** T4 GPU'yu seçin, **her zaman 1'den** başlayın: 1, 2, 3, 4, sonra 5, 6, 7, 8. Bitmiş işler atlanır, eğitim son
  kayıttan sürer (yaklaşık 15 dakikada bir kayıt).
- **OLMADI yazarsa:** altındaki «Ne yapmalı» satırını uygulayın. Aynı hücrede ikinci kez olursa 8'i çalıştırıp küçük dosyayı gönderin.
- **«GPU YOK» ya da «kota doldu» derse:** hiçbir şey bozulmadı; ertesi gün deneyin. O gün yarım kalan işi göndermek isterseniz GPU'suz bağlanıp yalnız
  1, 3 ve 8'i çalıştırın (1 numara «GPU YOK» deyip durur; bu normaldir).
- **«Bu plan çok uzun» yazarsa:** 3'üncü hücrede `SAAT` sayısını, yazının söylediği sayı yapın; 3 ve 4'ü yeniden çalıştırın.
- **«sığmadı» satırları** hata değildir; defter sığan boyu kendisi arar.
- **Hiçbir yol çalışmadı derse:** Çalışma zamanı → «Oturumu yeniden başlat» (eski adı «Çalışma zamanını yeniden başlat»), sonra 1'den.

## Sonuç

Şart eğitimden önce yazıldı; dördü birden gerekir: beş görevin en az dördü öğrenilmiş; i'râb satırında kural motorundan ve kopyalamaktan belirgin
biçimde iyi; yanlış satır en çok %20; doğru cümleye «yanlış var» deme en çok %10. **KALDI da işe yarar bir cevaptır.** GEÇTİ, «öğrenciye gösterilir»
demek değildir: cümleler önce denetim programından, sonra hocanın gözünden geçer.

**Ne denendi, ne denenmedi:** burada GPU yok; **asıl model (Qwen3-1.7B) hiç eğitilmedi**. T4'teki hız ve bellek, 2 numaralı hücre, gerçek
Drive ve Colab'ın bugünkü Türkçe menü adları denenmedi. 4'üncü hücre, saatler harcanmadan önce asıl modeli GPU'da dener.
