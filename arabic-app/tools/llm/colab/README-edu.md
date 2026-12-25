# İlk eğitim dil modeli — Colab rehberi

Toplam **yaklaşık 3 saat 15 dakika** (tahmin); yarım saat pay bırakın. İlk 25 dakika başında durun, sonrası kendisi yürür.

## Hazırlık

1. drive.google.com → **Drive'ım**. En az **5 GB boş yer** olsun; gerekirse çöp kutusunu boşaltın.
2. `qissa_edu` adlı klasör yoksa oluşturun (Yeni → Yeni klasör). İçinde eski `qissa_edu_bundle.zip` varsa silin.
3. Yeni `qissa_edu_bundle.zip` dosyasını (33 MB) bu klasöre sürükleyin ve yüklemenin bitmesini bekleyin. Zip'i açmayın; adının sonunda «(1)» olmasın.
4. colab.research.google.com → Dosya → **Not defteri yükle** → yeni `edu_llm.ipynb`.
5. Çalışma zamanı → **Çalışma zamanı türünü değiştir** → **T4 GPU** → Kaydet.
6. Bilgisayarın **uyku kipini kapatın**, şarja takın, kapağı açık bırakın.

## Çalıştırma

7. **1, 2, 3, 4 numaralı hücreleri sırayla** çalıştırın (soldaki ▶ düğmesi). Biri bitmeden ötekine basmayın.
8. 4'ün sonunda **HAZIR** yazınca **5, 6, 7 ve 8'e arka arkaya basın**. Sıraya girerler, kendileri çalışırlar.
9. Yarım saatte bir sayfaya bakın. Colab «orada mısınız» ya da «robot değilim» diye sorarsa tıklayın.
10. Sonunda inen **küçük dosyayı, `edu2_sonuc.zip`, gönderin** (inmezse Drive'da `qissa_edu/out` içindedir). Büyük dosya `edu2_return.zip` Drive'da **kalsın**.

| Hücre | Ne yapar | Süre (tahmin) | Ne görmelisiniz |
|---|---|---|---|
| 1 | Drive'ı bağlar. İzin penceresinde zip'i koyduğunuz hesabı seçin, **bütün kutuları** işaretleyin | 1 dk | «GPU: Tesla T4» |
| 2 | Programları kurar. Kırmızı İngilizce satırlar çıkabilir; zararsızdır | 3 dk | en sonda «Programlar tamam.» |
| 3 | Paketi açar | 1 dk | «Hazır: …» |
| 4 | Dener ve bitiş saatini yazar. İlk dakikalarda uzun süre yeni satır gelmeyebilir | 20 dk | **HAZIR** |
| 5 | Eğitimden önce sınav | 10 dk | «Eğitimden ÖNCEKİ cevaplar kaydedildi.» |
| 6 | Eğitim. `loss` (hata puanı) inip çıkabilir; bir saat sonra baştakinden küçük olması yeter | 2 saat 30 dk (en çok 2 saat 55 dk) | «✓ Drive'a kaydedildi», sonunda «Eğitim bitti.» |
| 7 | Eğitimden sonra aynı sınav | 10 dk | en sonda **KARAR: GEÇTİ** ya da **KARAR: KALDI** |
| 8 | Gönderilecek dosyayı hazırlar | 1 dk | `edu2_sonuc.zip` |

**Zamanınız azsa:** 6'ncı hücreden önce, 3'üncü hücrede `SAAT = 1.5` yazın; **3'ü ve 4'ü yeniden çalıştırın** (4 bu kez kısa sürer).

> **YAPMAYIN:** `qissa_edu/runs` klasörünü silmeyin · `ISIM` satırını değiştirmeyin · defteri iki sekmede çalıştırmayın · iş sürerken çalışma
> zamanı türünü değiştirmeyin · eğitim için «GPU olmadan bağlan»ı kabul etmeyin.

## Bir şey ters giderse

- **Sayfaya döndünüz, çalışıyor mu emin değilsiniz:** çalışan hücrenin solundaki işaret dönüyorsa dokunmayın. «Yeniden bağlan» yazıyorsa basın.
- **Oturum kapanmış (ertesi gün de olur):** 5'inci adımı yapın, sonra hücreleri **her zaman 1'den** başlatın. Bitmiş işler atlanır, eğitim son kayıttan
  sürer (yaklaşık 15 dakikada bir kayıt).
- **OLMADI yazıyor:** altındaki «Ne yapmalı» satırını uygulayın. Aynı hücrede ikinci kez olursa 8'i çalıştırıp küçük dosyayı gönderin.
- **«GPU YOK» ya da kota doldu:** hiçbir şey bozulmadı, ertesi gün deneyin. Yarım işi o gün göndermek isterseniz GPU'suz bağlanıp yalnız 1, 3 ve 8'i
  çalıştırın (1 «GPU YOK» deyip durur; bu normaldir).
- **«sığmadı» satırları** hata değildir; defter sığan boyu kendisi arar.
- **Hiçbiri işe yaramadı:** Çalışma zamanı → «Oturumu yeniden başlat» (eski adı «Çalışma zamanını yeniden başlat»), sonra 1'den.

## Sonuç ne demek?

Şart eğitimden önce yazıldı; dördü birden gerekir: beş görevin en az dördü öğrenilmiş; i'râb satırında kural motorundan ve kopyalamaktan belirgin
biçimde iyi; yanlış satır en çok %20; doğru cümleye «yanlış var» deme en çok %10. **KALDI da işe yarar bir cevaptır.** GEÇTİ, «öğrenciye gösterilir»
demek değildir: cümleler önce denetim programından, sonra hocanın gözünden geçer.

**Ne denendi, ne denenmedi:** Burada GPU yok; **asıl model (Qwen3-1.7B) hiç eğitilmedi**. 1 ve 3–8 numaralı hücreler bu paketle, GPU'suz, yalnız çok
küçük bir **minyatür** modelle baştan sona çalıştı. Gerçek boyda bir modelle (Qwen3-0.6B) yalnız önceki paketin bellek denemesi, birkaç eğitim adımı ve
kaldığı yerden sürmesi denendi; sınavı denenmedi. T4'ün hızı ve belleği, 2 numaralı hücre, gerçek Drive ve Colab'ın bugünkü menü adları denenmedi.
4 numaralı hücre, saatler harcanmadan önce asıl modeli GPU'da dener.
