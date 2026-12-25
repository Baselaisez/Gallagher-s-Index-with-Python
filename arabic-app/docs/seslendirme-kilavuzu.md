# Seslendirme kılavuzu — hoca için

Qissa'daki hikâyeleri kendi sesinizle okuyabilirsiniz. Bir bölümün kaydı varsa uygulama **her zaman onu** çalar; cihazın
makine sesi yalnızca kaydı olmayan yerde konuşur. Bu sayfa telefonla kayıt içindir. (Cümle cümle kaydetmek isterseniz
uygulamanın içinde de bir stüdyo var: Ayarlar → «Seslendirme stüdyosu»; orada kesme işine gerek kalmaz.)

## 1. Telefonu hazırlayın

- **Sessiz bir oda**: pencere ve kapı kapalı, vantilatör / klima kapalı. Halılı, perdeli bir oda yankıyı azaltır.
- **Uçak modu** açık olsun (arama ve bildirim sesi kayda girmesin).
- Telefonu masaya koyun, ağzınızdan **bir karış** (15–20 cm) uzakta dursun; elinizde tutmayın. Kayıt boyunca yerini değiştirmeyin.
- **Android**: telefonun «Ses Kaydedici» uygulaması. Ayarlarında kaliteyi **Yüksek** seçin (M4A / AAC, 44,1 ya da 48 kHz,
  128 kb/s veya üstü). «Stereo» seçeneği varsa kapalı (mono) kalsın.
- **iPhone**: «Sesli Notlar». Ayarlar → Sesli Notlar → Ses Kalitesi → **Kayıpsız**.
- Başlamadan beş saniyelik bir deneme kaydı alıp kulaklıkla dinleyin: ses net mi, cızırtı var mı?

## 2. Nasıl okunur

- **Her bölüm tek dosyadır.** Bir hikâyenin 1. bölümü bir kayıt, 2. bölümü ayrı bir kayıt.
- Cümleleri metindeki **sırayla** okuyun, hiçbirini atlamayın, araya söz katmayın (besmele, «birinci bölüm» gibi eklemeler
  de dahil — makine her sesi bir cümle sanar).
- **Her cümleden sonra en az bir saniye susun** (içinizden «bir, iki» deyin). Uygulama cümleleri bu sessizliklerden ayırır.
- Cümlenin **içinde** (virgülde) nefes alabilirsiniz, ama kısa olsun: yarım saniyeyi geçmesin. Cümle içindeki duraklama,
  cümle sonundakinden uzun olursa makine kararsız kalır ve o yeri size sorar.
- Kayda bastıktan sonra bir saniye bekleyip başlayın; son cümleden sonra bir saniye bekleyip durdurun.
- **Yanlış okursanız** kaydı durdurun ve bölümü baştan kaydedin (bölümler kısadır: çoğu bir-üç dakika). Telefonun kayıt
  düzenleyicisiyle hatalı yeri kesip atmak da olur; yeter ki cümleler sırasıyla ve birer kez kalsın.
- Okuyuş: harekeler metinde yazıldığı gibi, acele etmeden. Cümle sonunda vakıf mı yapacaksınız, harekeyi mi
  okuyacaksınız — tercih sizindir; bütün kayıtlarda **aynı** olsun.

## 3. Dosya adları

Her dosyanın adı: **`<hikâye-kimliği>-ch<bölüm numarası>.m4a`**

Örnek: «الْأَسَدُ وَالْفَأْرُ» hikâyesinin kimliği `al-asad-wa-al-far`, dört bölümü var:

    al-asad-wa-al-far-ch1.m4a
    al-asad-wa-al-far-ch2.m4a
    al-asad-wa-al-far-ch3.m4a
    al-asad-wa-al-far-ch4.m4a

Bütün hikâyelerin dosya adlarını, cümle sayılarını ve yaklaşık sürelerini geliştirici şu komutla çıkarır
(`--level 1` yalnız birinci seviyeyi verir):

    python3 tools/narration_import.py --names --level 1

Okunacak metnin numaralı dökümü (kâğıda basıp oradan okumak için):

    python3 tools/narration_import.py --script al-asad-wa-al-far

Dosya türü m4a, mp3, wav, ogg, opus, 3gp, amr olabilir; telefonun verdiği dosyayı **dönüştürmeden** gönderin.
Bütün dosyaları tek bir klasöre koyup geliştiriciye iletin.

## 4. Uygulama cümleleri nasıl keser

Geliştirici klasörü şu komuta verir:

    python3 tools/narration_import.py KLASÖR

Komut hiçbir şeyi kendiliğinden yayımlamaz; yalnızca **hizalar ve rapor yazar**:

1. Kayıttaki sessizlikleri bulur (odanın gürültüsünü ve sesinizin seviyesini kaydın kendisinden ölçer).
2. Bölümde N cümle varsa N−1 kesim yeri gerekir. Daha çok sessizlik varsa (cümle içinde nefes), her cümlenin **harf
   sayısından beklenen uzunluğuna** en iyi uyan ve daha uzun olan sessizlikleri seçer.
3. Daha **az** sessizlik bulursa (iki cümle arada durmadan okunmuşsa) **hiç kesmez**; o bölümü yeniden kaydetmenizi ister.
4. `report.html` dosyasını yazar: her cümlenin yanında ▶ düğmesi yalnız o cümlenin dilimini çalar; makinenin emin
   olmadığı her yer ⚠ ile işaretlidir (uzunluk uymuyor · cümle içindeki duraklama sondakinden uzun · başka bir kesim de
   neredeyse aynı derecede uyuyor).
5. Bir insan raporu **dinleyip** `alignment.json` içinde o bölümü `"confirmed": true` yapmadan paket yazılmaz. Yanlış bir
   kesim aynı dosyada milisaniye olarak düzeltilebilir.

Onaydan sonra:

    python3 tools/narration_import.py KLASÖR --write --reader "Okuyanın adı"

her onaylı bölüm için bir **seslendirme paketi** (`qissa-narration-<hikâye>-ch<N>.zip`) üretir. Paket iki yoldan kullanılır:

- **Hemen dinlemek için**: uygulamada Ayarlar → «Seslendirme stüdyosu» → «Paket içe aktar». Hikâyede cümlenin ▶ düğmesi
  artık sizin sesinizi çalar (yalnız o cihazda).
- **Herkese ulaştırmak için**: geliştirici `python3 tools/narration_pack.py PAKET.zip` komutuyla paketi hikâyeye yazar.

## 5. Bilinmesi gerekenler

- Kayıt çalarken kelime kelime işaretleme olmaz; cümle bütün olarak işaretlenir (kelimenin kayıttaki yerini tahmin etmiyoruz).
- Bir dakikalık okuyuş, yayımlandığında yaklaşık 0,4 MB yer tutar; kayıtlar ilk dinlemede indirilir, sonra çevrimdışı çalar.
- Kayıtlarınız yalnızca geliştiriciye verdiğiniz klasörde ve ürettiği paketlerde durur; başka hiçbir yere yüklenmez.
