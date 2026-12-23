"""Author content/samples/faraj-al-arabiyya-wa-al-barad — the woman whose crop the hail took, and what she said (night 380).

RECEIVED TEXT, VERBATIM: al-Tanūkhī, al-Faraj baʿd al-shidda 1:181 (Shamela 12828, p. 123): research/sources/faraj-al-arabiyya-wa-al-barad-src.txt.
Run: python3 tools/authoring/author_faraj_al_arabiyya_wa_al_barad.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from faraj380_common import *

SLUG = "faraj-al-arabiyya-wa-al-barad"
WOM = ("الْمَرْأَةِ", "the woman", "kadın"); HAIL = ("الْبَرَدِ", "the hail", "dolu"); CROP = ("الزَّرْعِ", "the crop", "ekin"); GOD = ("اللَّهِ تَعَالَى", "God", "Allah Teâlâ")
US = ("الْمُتَكَلِّمَةِ وَمَنْ مَعَهَا", "the speaker and hers", "konuşan ve yakınları"); MAN = ("الرَّجُلِ", "the man", "adam"); TELLER = ("الرَّاوِي", "the teller", "anlatan"); MA = ("«مَا»", "«what»", "«mâ»")
TITLES = [{"ar": "الْأَعْرَابِيَّةُ وَالْبَرَدُ", "en": "The Desert Woman and the Hail", "tr": "Çöldeki Kadın ve Dolu"}]
S1 = [
 SEN(1, "I saw a woman in the desert.", "Çölde bir kadın gördüm.",
 [VERB("رَأَيْتُ", "raa", "mtu", g=["naqis-verbs", "mahmuz-verbs"]), NOUN("امْرَأَةً", "imraa", "maful"),
  NOUN("بِالْبَادِيَةِ", "badiya", "majr", pre=("bi",), note=HG(KHM("نَعْتٍ لِـ«امْرَأَةً»", "adjective of «a woman»", "«imraeten»in na'tına")), p="،")]),
 SEN(2, "Hail had come,", "Dolu yağmış,",
 [PART("وَقَدْ", "qad", "حَرْفُ تَحْقِيقٍ مَبْنِيٌّ عَلَى السُّكُونِ — وَالْجُمْلَةُ بَعْدَهُ فِي مَحَلِّ نَصْبٍ حَالٌ.", "قَدْ, the particle of assurance; the clause after it is a ḥāl, in the seat of nasb.", "«Kad» tahkîk harfi; sonrasındaki cümle hâl olarak mahallen mansûb.", ["qad-harf", "al-hal-jumla-wa-rabituha"], pre=("wa-hal",)),
  VERB("جَاءَ", "jaa", "m", g=["hollow-verbs", "mahmuz-verbs"], doer_after=True), NOUN("الْبَرَدُ", "barad", "fail")]),
 SEN(3, "and it had carried off a crop of hers,", "ona ait bir ekini alıp götürmüştü;",
 [VERB("فَذَهَبَ", "dhahaba", "m", hid="هُوَ", ref=HAIL, pre=("fa",)), NOUN("بِزَرْعٍ", "zar", "majr", pre=("bi",), note=ADD(HG(hg("ذَهَبَ", "carried off", "«zehebe»ye")), (" (ذَهَبَ بِهِ: أَذْهَبَهُ)", " (ذَهَبَ بِـ: to take away)", " (ذَهَبَ بِـ: alıp götürmek)"))),
  KANA("كَانَ", "m", ism=("هُوَ", CROP), cl=NAAT_JARR), PRON_J("لَهَا", "li", "هَا", KHM("خَبَرِ كَانَ", "predicate of كَانَ", "kâne'nin haberine"), ref=WOM, p="،")]),
 SEN(4, "and the people came to console her.", "insanlar da onu teselli etmeye geldiler.",
 [VERB("فَجَاءَ", "jaa", "m", g=["hollow-verbs", "mahmuz-verbs"], doer_after=True, pre=("fa",)), NOUN("النَّاسُ", "nas", "fail"),
  VERB("يُعَزُّونَهَا", "azza", "u5", g=["naqis-verbs", "afal-khamsa"], form="form-ii-verbs", enc="هَا", encref=WOM, cl=HALCL, p="،")]),
 SEN(5, "She raised her eyes to the sky,", "Kadın gözünü göğe kaldırdı",
 [VERB("فَرَفَعَتْ", "rafaa", "mt", hid="هِيَ", ref=WOM, pre=("fa",)), NOUN("طَرْفَهَا", "tarf", "maful", enc="هَا", ref=WOM), PREPT("إِلَى", "ila", hg("رَفَعَتْ", "raised", "«refeat»e")), NOUN("السَّمَاءِ", "sama", "majr", by="إِلَى", p="،")]),
 SEN(6, "and said: «O God, You are the One we look to for the best recompense,", "ve dedi ki: «Allah'ım, en güzel karşılık için ümit bağlanan Sensin;",
 [QALAT_HID(WOM, pre=("wa",)),
  tok("اللَّهُمَّ", "allahumma", "propn", ["vocative-munada"], "مُنَادًى مُفْرَدٌ عَلَمٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ نَصْبٍ، وَالْمِيمُ الْمُشَدَّدَةُ عِوَضٌ عَنْ «يَا» الْمَحْذُوفَةِ — وَالنِّدَاءُ وَمَا بَعْدَهُ فِي مَحَلِّ نَصْبٍ مَقُولُ الْقَوْلِ.",
      "The called name «O God», built on ḍamma in the seat of nasb; the doubled mīm stands in for the dropped يَا; the call and what follows are what is said, in the seat of nasb.",
      "Münâdâ, müfred alem, damme üzere mebnî, mahallen mansûb; şeddeli mîm hazfedilen «yâ»nın yerinedir; nidâ ve sonrası mekūlü'l-kavl olarak mahallen mansûb."),
  HUWA("أَنْتَ", ref=GOD, lex="anta"), NOUN("الْمَأْمُولُ", "mamul-hoped", "khabar", g=["ism-maful"]),
  NOUN("لِأَحْسَنِ", "ahsan", "majr", mudaf=True, pre=("li",), g=["ism-tafdil"], note=HG(hg("الْمَأْمُولُ", "hoped in", "«me'mûl»e"))), NOUN("الْخَلَفِ", "khalaf-substitute", "mi", p="،")]),
 SEN(7, "and it is in Your hand to make good what has perished.", "yok olanın yerini doldurmak Senin elindedir.",
 [NOUN("وَبِيَدِكَ", "yad", "majr", pre=("wa", "bi"), enc="كَ", ref=GOD, note=HG(KHM("خَبَرٍ مُقَدَّمٍ", "predicate placed first", "öne alınmış habere"))), NOUN("التَّعْوِيضُ", "tawid", "mubtm"),
  tok("عَمَّا", "an", "prep", ["huruf-jarr", "ism-mawsul"], "عَنْ حَرْفُ جَرٍّ أُدْغِمَتْ نُونُهُ فِي مِيمِ «مَا»، وَمَا اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«التَّعْوِيضُ».",
      "عَنْ «for», its nūn merged into the mīm of مَا «what», a relative noun built on sukūn in the seat of jarr; the phrase hangs on «making good».",
      "«An» cer harfi, nûnu «mâ»nın mîmine idgâm edilmiş; «mâ» ism-i mevsûl, sükûn üzere mebnî, mahallen mecrûr; câr-mecrûr «ta'vîz»e müteallik.", segments=[seg("عَ", "an", "prep"), seg("مَّا", "ma-mawsula", "pron")]),
  VERB("تَلِفَ", "talifa", "m", hid="هُوَ", ref=MA, cl=SILA_, p="،")]),
 SEN(8, "So deal with us as befits You,", "Öyleyse bize Sana yaraşanı yap;",
 [VERB("فَافْعَلْ", "faala", "amr", g=["imperative-amr"], pre=("fa-fas",), note=(" — وَالْأَمْرُ هُنَا دُعَاءٌ", "; the imperative is a prayer here", "; emir burada duadır")), PRON_J("بِنَا", "bi", "نَا", hg("افْعَلْ", "deal", "«if'al»e"), ref=US),
  MA_L("فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ", "mahallen mansûb mef'ûlün bih", "in the seat of nasb as the object"),
  HUWA("أَنْتَ", ref=GOD, lex="anta", extra=(" — وَجُمْلَةُ الْمُبْتَدَأِ وَالْخَبَرِ صِلَةُ الْمَوْصُولِ لَا مَحَلَّ لَهَا مِنَ الْإِعْرَابِ", "; the sentence it opens is the relative's ṣila and has no seat of its own", "; açtığı isim cümlesi sıla cümlesidir, i'râbdan mahalli yoktur")),
  NOUN("أَهْلُهُ", "ahl", "khabar", enc="هُ", ref=MA, note=("، وَهُوَ الْعَائِدُ", " — the pronoun that ties the ṣila to it", " — âid zamir"), p="،")]),
 SEN(9, "for our provision rests with You,", "çünkü rızkımız Sana aittir,",
 [INNA_P("فَإِنَّ", "inna", pre=("fa-tal",)),
  NOUN("أَرْزَاقَنَا", "rizq", "isminna", enc="نَا", ref=US, g=["jam-taksir"]), PRON_J("عَلَيْكَ", "ala", "كَ", KHM("خَبَرِ إِنَّ", "predicate of إِنَّ", "inne'nin haberine"), ref=GOD, p="،")]),
 SEN(10, "and our hopes are turned to You.»", "ümitlerimiz Sana yönelmiştir.»",
 [NOUN("وَآمَالَنَا", "amal", "atf", "nasb", of=("أَرْزَاقَنَا", "our provision", "rızkımız"), enc="نَا", ref=US, g=["jam-taksir"], pre=("wa",)),
  NOUN("مَصْرُوفَةٌ", "masruf-turned", "khinna", g=["ism-maful"], note=("، مَعْطُوفٌ عَلَى الْخَبَرِ الْأَوَّلِ", ", conjoined to the first predicate", ", ilk habere ma'tûf")), PRON_J("إِلَيْكَ", "ila", "كَ", hg("مَصْرُوفَةٌ", "turned", "«masrûfe»ye"), ref=GOD, p=".")]),
 SEN(11, "He said: I had not left my place", "Anlatan der ki: Daha oradan ayrılmamıştım ki",
 [QALA_HID(TELLER), LAM_J(pre=("fa",)), VERB("أَبْرَحْ", "bariha", "uj", hid="أَنَا", ref=TELLER, note=(" — وَهُوَ تَامٌّ هُنَا: لَمْ أُفَارِقْ مَكَانِي", "; it is a full verb here: «I did not leave my place»", "; burada tâm fiildir: «yerimden ayrılmadım»"), p="،")]),
 SEN(12, "when a man of high standing came,", "ileri gelenlerden bir adam geldi;",
 [HATTA_IBT(), VERB("جَاءَ", "jaa", "m", g=["hollow-verbs", "mahmuz-verbs"], doer_after=True), NOUN("رَجُلٌ", "rajul", "fail"), PREPT("مِنَ", "min", KHM("نَعْتٍ لِـ«رَجُلٌ»", "adjective of «a man»", "«racülün»ün na'tına")), NOUN("الْأَجِلَّاءِ", "jalil-great", "majr", by="مِنْ", g=["jam-taksir"], p="،")]),
 SEN(13, "and he was told what had happened,", "ona olup biten anlatıldı,",
 [VERB("فَحُدِّثَ", "haddatha", "p", g=["naib-al-fail"], form="form-ii-verbs", hid="هُوَ", ref=MAN, pre=("fa",)),
  PART("بِمَا", "bi", "الْبَاءُ حَرْفُ جَرٍّ، وَمَا اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«حُدِّثَ».", "The ba is a jarr letter; مَا «what», a relative noun built on sukūn, in the seat of jarr; the phrase hangs on «was told».",
       "Bâ cer harfi; «mâ» ism-i mevsûl, sükûn üzere mebnî, mahallen mecrûr; câr-mecrûr «huddise»ye müteallik.", ["huruf-jarr", "ism-mawsul"], pre=("bi",), s="ma-mawsula", spos="pron", pos="prep"),
  VERB("كَانَ", "kana", "m", g=["hollow-verbs", "al-fil-al-tamm-wal-naqis"], hid="هُوَ", ref=MA, note=(" — وَ«كَانَ» هُنَا تَامَّةٌ بِمَعْنَى «حَدَثَ»", "; كَانَ is a full verb here: «happened»", "; «kâne» burada tâmdır: «oldu»"), cl=SILA_, p="،")]),
 SEN(14, "and he gave her five hundred dinars.", "o da kadına beş yüz dinar bağışladı.",
 [VERB("فَوَهَبَ", "wahaba", "m", g=["mithal-verbs"], hid="هُوَ", ref=MAN, pre=("fa",)), PRON_J("لَهَا", "li", "هَا", hg("وَهَبَ", "gave", "«vehebe»ye"), ref=WOM), NOUN("خَمْسَ", "khams", "maful", mudaf=True, g=["asma-al-adad-fil-kafiya"]), NOUN("مِائَةِ", "mia", "mi", mudaf=True), NOUN("دِينَارٍ", "dinar", "mi", note=(" — وَهُوَ تَمْيِيزُ الْعَدَدِ فِي الْمَعْنَى", " — in meaning it names what is counted", " — anlamca adedin temyîzidir"), p=".")]),
]
NEW = {
 "mamul-hoped": NN("مَأْمُول", "أ م ل", "hoped for, hoped in (ism mafʿūl of أَمَلَ)", "umulan, ümit bağlanan (أَمَلَ'nin ism-i mef'ûlü)", level=3),
 "talifa": NV("تَلِفَ", "ت ل ف", "I", "to perish, to be ruined", "telef olmak, yok olmak", level=3),
 "masruf-turned": NN("مَصْرُوف", "ص ر ف", "turned, directed (ism mafʿūl of صَرَفَ)", "çevrilmiş, yöneltilmiş (صَرَفَ'nin ism-i mef'ûlü)", level=3),
 "jalil-great": NN("جَلِيل", "ج ل ل", "great, of high standing (pl. أَجِلَّاءُ)", "büyük, itibarlı (ç. أَجِلَّاءُ)", level=3),
}
V_NEW = {"talifa": SG.sound1("samia", "تَلِف", "تْلَف", "اِتْلَف", "تَلَف", "تَالِف", None, None, None, "لَازِمٌ: تَلِفَ الشَّيْءُ: هَلَكَ وَفَسَدَ.")}
GLOSS_HERE = {"rajul": ("man", "adam"), "dhahaba": ("to go; with bi: to carry off", "gitmek; bâ ile: alıp götürmek"), "bariha": ("to leave a place", "bir yerden ayrılmak"), "kana": ("to be; to happen", "olmak"), "faala": ("to do; to deal (with bi)", "yapmak; muamele etmek (bâ ile)"), "hatta": ("until", "-inceye kadar"), "an": ("from; (here) for, in place of", "-den; (burada) yerine"), "tarf": ("the eye; a glance", "göz; bakış"), "rafaa": ("to raise, to lift", "kaldırmak"),
              "khalaf-substitute": ("what comes in place of a thing lost", "kaybedilenin yerine gelen"), "ahl": ("people of; one worthy of (a thing)", "ehil; bir şeye lâyık olan"), "azza": ("to console (Form II, naqis)", "teselli etmek (II. bâb, nâkıs)")}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 3, TITLES[0],
    {"ar": "كَلِمَةُ رَجَاءٍ بَعْدَ ذَهَابِ الزَّرْعِ", "en": "A word of hope after the crop was lost", "tr": "Ekin gidince söylenen bir ümit sözü"},
    "faraj", ("الْجُزْءُ ١، ص ١٨١ (صَفْحَةُ الشَّامِلَةِ ١٢٣)", "vol. 1, p. 181 (Shamela p. 123)", "c. 1, s. 181 (Şâmile s. 123)"),
    ("مِنْ «رَأَيْتُ امْرَأَةً بِالْبَادِيَةِ» إِلَى «خَمْسَ مِائَةِ دِينَارٍ»", "one whole tale, from «رأيت امرأة بالبادية» to «خمس مائة دينار»", "«رأيت امرأة بالبادية»den «خمس مائة دينار»a kadar tam bir hikâye"),
    vow="part", left=("قَبْلَهُ الْإِسْنَادُ: أَبُو بَكْرٍ الصُّولِيُّ عَنِ الْبَرْقِيِّ، وَعُنْوَانُ الْمُحَقِّقِ", "the isnād stands before it (Abū Bakr al-Ṣūlī, read to him in Basra in 335 AH, from al-Barqī, who is the teller), and the editor's heading",
          "önünde isnad (Ebû Bekr es-Sûlî, 335'te Basra'da kendisine okunurken, el-Berkî'den; anlatan odur) ve nâşirin başlığı vardır"),
    hoca=[("«فحدث» is read فَحُدِّثَ, «he was told» (the print leaves it bare)", "«فحدث» فَحُدِّثَ, «ona anlatıldı» diye okundu (baskıda harekesiz)"),
          ("«البرد» is read الْبَرَدُ, hail, since it «carried off» the crop; الْبَرْدُ, cold, is the other reading", "«البرد», ekini «götürdüğü» için الْبَرَدُ (dolu) okundu; öbür okuyuş الْبَرْدُ (soğuk)"),
          ("«وآمالنا» is read in nasb, joined to the noun of إِنَّ; raf' as a new sentence is also sound", "«وآمالنا» inne'nin ismine atıfla mansûb okundu; yeni cümle olarak ref' de doğrudur")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE, V_NEW=V_NEW)
