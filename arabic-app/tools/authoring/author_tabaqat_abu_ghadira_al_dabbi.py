"""Author content/samples/tabaqat-abu-ghadira-al-dabbi — «ضَبِّيٌّ خَشِنٌ», the shelf «مِنَ الطَّبَقَاتِ الْكُبْرَى» (v371-A).

RECEIVED TEXT: Ibn Saʿd, al-Ṭabaqāt al-kubrā (ed. ʿAṭā; Shamela 1686), the Successors, Abū Ghudayra's entry, vol. 6 p. 207 (Shamela p. 2139): the khabar
whole, isnād included — «قال: أخبرنا أبو خيثمة زهير بن حرب» … «فرغ لنا ظهر راحلتنا.». Imported verbatim in v371-I.
The exact passage: research/sources/tabaqat-abu-ghadira-al-dabbi-src.txt. No correction. Every vowel is ours.
Run: python3 tools/authoring/author_tabaqat_abu_ghadira_al_dabbi.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from imports371_common import *

SLUG = "tabaqat-abu-ghadira-al-dabbi"
AKH = H("بِـ«أَخْبَرَنَا»", "«told us»", "«ahberanâ»ya")
HD = H("بِـ«حَدَّثَنَا»", "«told us»", "«haddesenâ»ya")
UM = ("عُمَرَ", "ʿUmar", "Ömer")
AG = ("أَبِي غُدَيْرَةَ", "Abū Ghudayra", "Ebû Gudeyre")
MG = ("مُغِيرَةَ", "Mughīra", "Mugîre")
WF = ("الْوَفْدِ", "the delegation", "heyet")
TITLES = [{"ar": "ضَبِّيٌّ خَشِنٌ", "en": "A rough man of Ḍabba", "tr": "Kaba bir Dabbalı"}]
S1 = [
 SEN(1, "He said: Abū Khaythama Zuhayr ibn Ḥarb told us; he said: Jarīr told us, from Mughīra, who said:",
     "Dedi ki: Bize Ebû Hayseme Züheyr b. Harb haber verdi; dedi ki: Bize Cerîr, Mugîre'den anlattı; o dedi ki:",
 [QALA_HID(IBN_SAD), ISNAD_AKHBARANA(), NOUN("أَبُو", "ab", "fail", sign="5", mudaf=True), NAME("خَيْثَمَةَ", "khaythama", "mi", dipt="tanith"),
  NAME("زُهَيْرُ", "zuhayr", "badal", "raf", of=("أَبُو خَيْثَمَةَ", "Abū Khaythama", "Ebû Hayseme"), note=NT), BN("raf", ("زُهَيْرُ", "Zuhayr", "Züheyr")), NAME("حَرْبٍ", "harb-name", "mi"),
  QALA_HID(("زُهَيْرٍ", "Zuhayr", "Züheyr")), ISNAD_HADDATHANA(), NAME("جَرِيرٌ", "jarir", "fail"),
  AN(hang=HD), NAME("مُغِيرَةَ", "mughira-name", "majr", by="عَنْ", dipt="tanith"), QALA_HID(MG)]),
 SEN(2, "Abū Ghudayra ʿAbd al-Raḥmān ibn Khaṣafa said: We came to ʿUmar ibn al-Khaṭṭāb with the delegation of the Banū Ḍabba.",
     "Ebû Gudeyre Abdurrahman b. Hasafe dedi ki: Benî Dabbe heyetiyle Ömer b. el-Hattâb'ın yanına geldik.",
 [QALA_AFTER(), NOUN("أَبُو", "ab", "fail", sign="5", mudaf=True), NAME("غُدَيْرَةَ", "ghudayra", "mi", dipt="tanith"),
  NOUN("عَبْدُ", "abd", "badal", "raf", mudaf=True, of=("أَبُو غُدَيْرَةَ", "Abū Ghudayra", "Ebû Gudeyre")), NAME("الرَّحْمٰنِ", "rahman", "mi"),
  BN("raf", ("عَبْدُ الرَّحْمٰنِ", "ʿAbd al-Raḥmān", "Abdurrahman")), NAME("خَصَفَةَ", "khasafa-name", "mi", dipt="tanith", p=":"),
  VERB("وَفَدْنَا", "wafada", "mna", g=["mithal-verbs"], cl=MAQUL),
  PREPT("إِلَى", "ila", H("بِـ«وَفَدْنَا»", "«came»", "«vefednâ»ya")), NAME("عُمَرَ", "umar", "majr", by="إِلَى", dipt="adl"), BN("jarr", UM), NAME("الْخَطَّابِ", "khattab", "mi"),
  PREPT("فِي", "fi", H("بِمَحْذُوفٍ حَالٍ مِنْ «نَا»", "an omitted ḥāl of «we»", "«nâ»dan mahzûf hâle")), NOUN("وَفْدِ", "lb-wafd", "majr", mudaf=True),
  NOUN("بَنِي", "banu", "mi", sign="bn", mudaf=True, note=(" — وَحُذِفَتْ نُونُهُ لِلْإِضَافَةِ", " — its nūn drops in the iḍāfa", " — nûnu izâfet sebebiyle düşmüştür")),
  NAME("ضَبَّةَ", "dabba-name", "mi", dipt="tanith", p=".")]),
 SEN(3, "He said: They got their business done — all but me.",
     "Dedi ki: Benden başka hepsi ihtiyaçlarını gördüler.",
 [QALA_HID(AG),
  VERB("فَقَضَوْا", "qada-verb", "mwa", g=["naqis-verbs"], pre=("fa",), cl=MAQUL),
  NOUN("حَوَائِجَهُمْ", "haja", "maful", enc="هُمْ", ref=WF, dipt="muntaha", note=(" — جَمْعُ حَاجَةٍ عَلَى غَيْرِ قِيَاسٍ", " — an irregular plural of حَاجَة", " — hâce'nin kıyas dışı çoğulu")),
  NOUN("غَيْرِي", "ghayr", "mustathna", sign="ya", enc="ي", ref=AG, g=["istithna", "al-mustathna-badaluhu-wa-jarruh-wa-ghayr-wa-illa"],
       note=(" — وَإِعْرَابُ «غَيْرٍ» إِعْرَابُ الِاسْمِ الْوَاقِعِ بَعْدَ «إِلَّا»", " — «ghayr» takes the case the noun after «except» would take",
             " — «gayr», «illâ»dan sonraki ismin i'râbını alır"), p=".")]),
 SEN(4, "He said: ʿUmar passed by me; I leapt up, and there I was behind ʿUmar on his riding-camel.",
     "Dedi ki: Ömer yanımdan geçti; ben de sıçradım, bir de baktım ki Ömer'in arkasında, onun binitinin üstündeyim.",
 [QALA_HID(AG),
  VERB("فَمَرَّ", "marra", "m", g=["doubled-verbs"], doer_after=True, pre=("fa",), cl=MAQUL),
  PRON_J("بِي", "bi", "ي", H("بِـ«مَرَّ»", "«passed»", "«merra»ya"), ref=AG),
  NAME("عُمَرُ", "umar", "fail", dipt="adl", p="،"),
  VERB("فَوَثَبْتُ", "wathaba", "mtu", g=["mithal-verbs"], pre=("fa",), p="،"),
  PART("فَإِذَا", "idha-fujaiyya", "الْفَاءُ عَاطِفَةٌ، وَإِذَا لِلْمُفَاجَأَةِ — ظَرْفُ مَكَانٍ عِنْدَ قَوْمٍ، حَرْفٌ عِنْدَ آخَرِينَ.",
       "The fa conjoins; إِذَا of surprise — «and there!» (an adverb of place for some grammarians, a particle for others).",
       "Fâ atıf; «izâ» müfâcee (ansızınlık) içindir — bazılarına göre mekân zarfı, bazılarına göre harf.", ["idha-shartiyya"], pre=("fa",)),
  PART("أَنَا", "ana", "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ.", "A detached pronoun «I», in the seat of raf' as the mubtadaʾ.", "Munfasıl zamir «ene», mahallen merfû mübtedâ.", ["mubtada-khabar"], pos="pron"),
  NOUN("خَلْفَ", "khalf", "zarf", mudaf=True, note=(" — ظَرْفُ مَكَانٍ مُتَعَلِّقٌ بِمَحْذُوفٍ خَبَرٍ", " — an adverb of place hanging on an omitted khabar", " — mahzûf habere müteallik mekân zarfı")),
  NAME("عُمَرَ", "umar", "mi", dipt="adl"),
  PREPT("عَلَى", "ala", H("بِمَحْذُوفٍ خَبَرٍ ثَانٍ (أَوْ حَالٍ)", "an omitted second khabar (or a ḥāl)", "mahzûf ikinci habere (ya da hâle)")),
  NOUN("رَاحِلَتِهِ", "rahila", "majr", enc="هِ", ref=UM, p=".")]),
 SEN(5, "He said: Who is the man?",
     "Dedi ki: Adam kim?",
 [QALA_HID(UM, pre=("fa",)),
  PART("مَنِ", "man-istifham", "اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ، وَحُرِّكَ بِالْكَسْرِ لِالْتِقَاءِ السَّاكِنَيْنِ، فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ.",
       "A question noun «who?», built on sukūn, moved with kasra before the following sukūn, in the seat of raf' as the mubtadaʾ.",
       "Soru ismi «men», sükûn üzere mebnî; iki sâkin karşılaştığı için kesre ile harekelendi; mahallen merfû mübtedâ.", ["al-istifham", "mubtada-khabar"], pos="pron"),
  NOUN("الرَّجُلُ", "rajul", "khabar", p="؟")]),
 SEN(6, "I said: A man of Ḍabba.",
     "Dedim ki: Dabbalıyım.",
 [VERB("قُلْتُ", "qala", "mtu", g=["hollow-verbs"], cl=QALA_W, p=":"),
  NOUN("ضَبِّيٌّ", "dabbi", "khmh", note=(" — تَقْدِيرُهُ: أَنَا ضَبِّيٌّ، وَهُوَ اسْمٌ مَنْسُوبٌ إِلَى ضَبَّةَ", " — understood: «I am a Ḍabbī»; a nisba to Ḍabba", " — takdiri: «ben Dabbî'yim»; Dabbe'ye nisbet"), p=".")]),
 SEN(7, "He said: Rough.",
     "Dedi ki: Kaba (bir kavim).",
 [QALA_HID(UM), NOUN("خَشِنٌ", "khashin", "khmh", g=["sifa-mushabbaha"], note=(" — تَقْدِيرُهُ: هُوَ خَشِنٌ، أَيِ الضَّبِّيُّ", " — understood: «he (the Ḍabbī) is rough»", " — takdiri: «o (Dabbî) kabadır»"), p=".")]),
 SEN(8, "I said: Against the enemy, O Commander of the Faithful.",
     "Dedim ki: Düşmana karşı, ey mü'minlerin emîri.",
 [VERB("قُلْتُ", "qala", "mtu", g=["hollow-verbs"], cl=QALA_W, p=":"),
  PREPT("عَلَى", "ala", H("بِـ«خَشِنٌ» مَحْذُوفًا: خَشِنٌ عَلَى الْعَدُوِّ", "an omitted «rough»: rough against the enemy", "mahzûf «haşin»e: düşmana karşı kaba")),
  NOUN("الْعَدُوِّ", "aduww", "majr"), YA(), *AMIR_MUMININ("munada", note=(" — مُنَادًى مُضَافٌ", " — a called noun that is annexed", " — muzâf münâdâ"), p=".")]),
 SEN(9, "He said: And against the friend.",
     "Dedi ki: Dosta karşı da.",
 [QALA_HID(UM),
  PREPT("وَعَلَى", "ala", H("بِمِثْلِ مَا تَعَلَّقَ بِهِ الْأَوَّلُ", "the same omitted «rough»", "birincinin müteallikine"), ("، وَالْوَاوُ عَاطِفَةٌ", ", with the conjoining waw", "; vâv atıf")),
  NOUN("الصَّدِيقِ", "sadiq-friend", "majr", p=".")]),
 SEN(10, "He said: Then he said: Out with your need.",
     "Dedi ki: Sonra: İhtiyacını söyle, dedi.",
 [QALA_HID(AG), QALA_HID(UM, pre=("fa",)),
  VERB("هَاتِ", "hati", "amr-ilal", g=["imperative-amr"], note=(" — فِعْلُ أَمْرٍ جَامِدٌ لَا اسْمُ فِعْلٍ لِأَنَّهُ يَقْبَلُ يَاءَ الْمُخَاطَبَةِ (هَاتِي)، كَمَا فِي «شُذُورِ الذَّهَبِ»",
       " — a rigid imperative verb, not a verb-noun, since it takes the -ī of the woman addressed (هَاتِي), as in Shudhūr al-dhahab", " — isim fiil değil câmid emir fiilidir, çünkü muhâtaba yâsını alır (هَاتِي); Şüzûrü'z-zeheb'de böyledir"), form="imperative-amr"),
  NOUN("حَاجَتَكَ", "haja", "maful", enc="كَ", ref=AG, p=".")]),
 SEN(11, "He said: So he saw to my need; then he said: Clear the back of our riding-camel for us.",
     "Dedi ki: İhtiyacımı gördü; sonra: Binitimizin sırtını bize boşalt, dedi.",
 [QALA_HID(AG),
  VERB("فَقَضَى", "qada-verb", "ma", g=["naqis-verbs"], hid="هُوَ", ref=UM, pre=("fa",), cl=MAQUL),
  NOUN("حَاجَتِي", "haja", "maful", sign="ya", enc="ي", ref=AG, p="،"),
  PART("ثُمَّ", "thumma", "حَرْفُ عَطْفٍ لِلتَّرْتِيبِ وَالتَّرَاخِي مَبْنِيٌّ عَلَى الْفَتْحِ.", "ثُمَّ «then», a conjunction of order with an interval.", "«Sümme» tertip ve terâhî için atıf harfi.", ["atf-nasaq"], pos="conj"),
  QALA_HID(UM),
  VERB("فَرِّغْ", "farragha", "amr", form="form-ii-verbs"),
  PRON_J("لَنَا", "li", "نَا", H("بِـ«فَرِّغْ»", "«clear»", "«ferrig»e"), ref=("عُمَرَ وَمَنْ مَعَهُ", "ʿUmar and his party", "Ömer ve yanındakiler")),
  NOUN("ظَهْرَ", "zahr", "maful", mudaf=True), NOUN("رَاحِلَتِنَا", "rahila", "mi", enc="نَا", ref=("عُمَرَ وَمَنْ مَعَهُ", "ʿUmar and his party", "Ömer ve yanındakiler"), p=".")]),
]
CHAPS = [S1]
NEW_GLOSS = {
 "khaythama": NP("خَيْثَمَة", "Khaythama — in the kunya «Abū Khaythama» (Zuhayr ibn Ḥarb, d. 234 AH)", "Hayseme — «Ebû Hayseme» künyesinde (Züheyr b. Harb, ö. 234)"),
 "harb-name": NP("حَرْب", "Ḥarb — a man's name (Zuhayr ibn Ḥarb's father)", "Harb — erkek adı (Züheyr b. Harb'in babası)"),
 "mughira-name": NP("مُغِيرَة", "Mughīra — a man's name (here Mughīra ibn Miqsam al-Ḍabbī, the Kūfan faqīh)", "Mugîre — erkek adı (burada Kûfeli fakih Mugîre b. Miksem ed-Dabbî)"),
 "ghudayra": NP("غُدَيْرَة", "Ghudayra — in the kunya «Abū Ghudayra» (ʿAbd al-Raḥmān ibn Khaṣafa al-Ḍabbī)", "Gudeyre — «Ebû Gudeyre» künyesinde (Abdurrahman b. Hasafe ed-Dabbî)", level=5),
 "khasafa-name": NP("خَصَفَة", "Khaṣafa — a man's name (Abū Ghudayra's father)", "Hasafe — erkek adı (Ebû Gudeyre'nin babası)", level=5),
 "dabbi": NN("ضَبِّيّ", "ض ب ب", "of the tribe of Ḍabba (a nisba)", "Dabbe kabilesinden (nisbe)"),
}
GLOSS_HERE = {"zuhayr": ("Zuhayr — here Zuhayr ibn Ḥarb, Abū Khaythama, the Baghdādī master of ḥadīth", "Züheyr — burada Bağdatlı hadis hâfızı Züheyr b. Harb, Ebû Hayseme"),
              "jarir": ("Jarīr — here Jarīr ibn ʿAbd al-Ḥamīd al-Ḍabbī", "Cerîr — burada Cerîr b. Abdülhamîd ed-Dabbî"),
              "dabba-name": ("Ḍabba — the Arab tribe Banū Ḍabba (after Ḍabba ibn Udd)", "Dabbe — Benî Dabbe kabilesi (Dabbe b. Ud'a nisbetle)")}
HOCA = [("«غُدَيْرَة» and «خَصَفَة» — the names' vowels are ours (the diminutive Ghudayra; Khaṣafa); the e-text is bare", "«Gudeyre» ve «Hasafe» — isimlerin harekeleri bizimdir (e-metin harekesiz)"),
        ("«فَقَضَوْا حَوَائِجَهُمْ» read in the active («they got their business done»); «غَيْرِي» an excepted term in nasb", "«fe-kadav havâicehum» malûm okundu; «gayrî» mansûb müstesnâ"),
        ("«فَإِذَا أَنَا خَلْفَ عُمَرَ عَلَى رَاحِلَتِهِ» — «عَلَى رَاحِلَتِهِ» a second khabar or a ḥāl", "«fe-izâ ene halfe Ömer alâ râhiletihî» — «alâ râhiletihî» ikinci haber ya da hâl"),
        ("«ضَبِّيٌّ» and «خَشِنٌ» parsed as khabars of omitted mubtadaʾs", "«Dabbiyyun» ve «haşinun» mahzûf mübtedâların haberi olarak i'râb edildi"),
        ("«هَاتِ» a rigid imperative VERB with Shudhūr; the shared glossary entry «hati» calls it a verb-noun — listed, not changed", "«hâti» Şüzûr'a göre câmid emir FİİL; ortak sözlük kaydı «hati» isim fiil der — not edildi, değiştirilmedi"),
        ("the e-text's «قال فقضوا / قال فمر / قال فقال / قال فقضى» given a colon after «قال»", "e-metnin «قال فقضوا / قال فمر / قال فقال / قال فقضى» kalıplarında «قال»den sonra iki nokta konuldu")]
MANIFEST = manifest_tabaqat(SLUG, 3, {"ar": "ضَبِّيٌّ خَشِنٌ", "en": "A Rough Man of Ḍabba", "tr": "Kaba Bir Dabbalı"},
  {"ar": "أَبُو غُدَيْرَةَ رَدِيفُ عُمَرَ", "en": "Abū Ghudayra rides behind ʿUmar", "tr": "Ebû Gudeyre Ömer'in terkisinde"}, "tabiun",
  "Abū Ghudayra ʿAbd al-Raḥmān ibn Khaṣafa's entry, vol. 6, printed p. 207 (Shamela p. 2139)", "Ebû Gudeyre Abdurrahman b. Hasafe maddesi, cilt 6, matbû s. 207 (Şâmile s. 2139)",
  "تَرْجَمَةُ أَبِي غُدَيْرَةَ، الْجُزْءُ ٦، ص ٢٠٧ (الشَّامِلَةُ ص ٢١٣٩)",
  "the khabar whole, from «قال: أخبرنا أبو خيثمة زهير بن حرب» to «فرغ لنا ظهر راحلتنا.»", "haberin tamamı, «قال: أخبرنا أبو خيثمة زهير بن حرب»den «فرغ لنا ظهر راحلتنا.»ya kadar",
  "الْخَبَرُ كُلُّهُ، مِنْ «قَالَ: أَخْبَرَنَا أَبُو خَيْثَمَةَ زُهَيْرُ بْنُ حَرْبٍ» إِلَى «فَرِّغْ لَنَا ظَهْرَ رَاحِلَتِنَا»", hoca=HOCA)
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW_GLOSS, MANIFEST, GLOSS_HERE)
