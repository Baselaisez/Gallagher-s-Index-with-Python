"""Author content/samples/uyun-ibn-jafar-wa-al-ghulam — the servant who gave a stray dog his three loaves (night380).

RECEIVED TEXT, VERBATIM: al-Ibshīhī, al-Mustaṭraf p. 170 (Shamela 23802, p. 165), one report:
research/sources/uyun-ibn-jafar-wa-al-ghulam-src.txt; the witnesses for «وإنه»: research/sources/uyun-ibn-jafar-wa-al-ghulam-witness.txt.
Run: python3 tools/authoring/author_uyun_ibn_jafar_wa_al_ghulam.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from uyun380_common import *

SLUG = "uyun-ibn-jafar-wa-al-ghulam"
IJ = ("عَبْدِ اللَّهِ بْنِ جَعْفَرٍ", "ʿAbd Allāh ibn Jaʿfar", "Abdullah b. Ca'fer"); GH = ("الْغُلَامِ", "the servant", "hizmetçi"); DOG = ("الْكَلْبِ", "the dog", "köpek")
GARDEN = ("الْحَائِطِ", "the garden", "bahçe"); LOAF = ("الْقُرْصِ", "the loaf", "ekmek"); TWO = ("الْقُرْصَيْنِ الثَّانِي وَالثَّالِثِ", "the second and third loaves", "ikinci ve üçüncü ekmek")
WHAT = ("«مَا»", "«what»", "«mâ»")
SILA_H = KHM("صِلَةِ الْمَوْصُولِ", "word that is the relative's ṣila", "sıla fiiline")
KH_FRONT = KHM("خَبَرٍ مُقَدَّمٍ", "khabar, placed first", "öne alınmış habere")
def ABDALLAH(role="fail", p=None, pre=(), note=("", "", "")):
    return [NAME(("وَ" if pre else "") + {"fail": "عَبْدُ", "mubt": "عَبْدُ"}[role], "abd", role, mudaf=True, pre=pre, note=note), ALLAH_MI(p)]
def WHAT_IN_IT(first):
    """«(وَ/بِ)مَا فِيهِ مِنَ النَّخِيلِ وَالْآلَاتِ»"""
    return [first, PRON_J("فِيهِ", "fi", "هِ", SILA_H, ref=GARDEN), PREPT("مِنَ", "min", KHM("حَالٍ مِنْ «مَا»، وَ«مِنْ» لِلْبَيَانِ", "ḥāl of «what»; مِنْ makes plain what is meant", "hâle (hâl sahibi «mâ»; «min» beyân içindir)")),
            NOUN("النَّخِيلِ", "nakhil", "majr", by="مِنْ"), NOUN("وَالْآلَاتِ", "alat", "atf", "jarr", of=("النَّخِيلِ", "the palm trees", "hurma ağaçları"), pre=("wa",), g=["jam-muannath-salim"], p=".")]
TITLES = [{"ar": "ثَلَاثَةُ أَقْرَاصٍ", "en": "Three Loaves", "tr": "Üç Ekmek"}]
S1 = [
 SEN(1, "ʿAbd Allāh (ibn Jaʿfar), may God, exalted is He, be pleased with him, went out one day to an estate of his.", "Abdullah (b. Ca'fer) —Allah Teâlâ ondan razı olsun— bir gün bir çiftliğine gitmek üzere yola çıktı.",
 [VERB("وَخَرَجَ", "kharaja", "m", doer_after=True, pre=("wa-isti",)), *ABDALLAH(), *RADIYA(IJ, taala=True), NOUN("يَوْمًا", "yawm", "zarf", note=("، مُتَعَلِّقٌ بِـ«خَرَجَ»", "; it hangs on «went out»", "; «harece»ye müteallik")),
  PREPT("إِلَى", "ila", hg("خَرَجَ", "went out", "«harece»ye")), NOUN("ضَيْعَةٍ", "daya-estate", "majr", by="إِلَى"), PRON_J("لَهُ", "li", "هُ", KHM("نَعْتٍ لِـ«ضَيْعَةٍ»", "adjective of «an estate»", "na'ta (mevsûfu «day'atin»)"), ref=IJ, p=".")]),
 SEN(2, "He stopped at a walled garden with palm trees in it that belonged to some people; and in it was a black servant who looked after it.", "Bir topluluğa ait, içinde hurma ağaçları bulunan bir bahçede konakladı; orada bahçeye bakan siyah bir hizmetçi vardı.",
 [VERB("فَنَزَلَ", "nazala", "m", hid="هُوَ", ref=IJ, pre=("fa",)), PREPT("عَلَى", "ala", hg("نَزَلَ", "stopped", "«nezele»ye")), NOUN("حَائِطٍ", "hait", "majr", by="عَلَى"),
  BIH("بِهِ", KH_FRONT, GARDEN), NOUN("نَخِيلٌ", "nakhil", "mubtm", note=(" — وَجُمْلَةُ الْمُبْتَدَأِ وَالْخَبَرِ فِي مَحَلِّ جَرٍّ نَعْتٌ لِـ«حَائِطٍ»", "; the sentence it makes is an adjective of «a garden», in the seat of jarr", "; oluşturduğu isim cümlesi «hâitın»in na'tı olarak mahallen mecrûr")),
  NOUN("لِقَوْمٍ", "qawm", "majr", pre=("li",), note=HG(KHM("نَعْتٍ لِـ«نَخِيلٌ»", "adjective of «palm trees»", "na'ta (mevsûfu «nahîlün»)")), p="،"),
  PRON_J("وَفِيهِ", "fi", "هِ", KH_FRONT, ref=GARDEN, pre=("wa",)), NOUN("غُلَامٌ", "ghulam", "mubtm"), NOUN("أَسْوَدُ", "aswad", "naat", "raf", of=("غُلَامٌ", "a servant", "bir hizmetçi"), dipt="wasf"),
  VERB("يَقُومُ", "qama", "u", g=["hollow-verbs"], hid="هُوَ", ref=GH, cl=NAAT_RAF), PRON_J("عَلَيْهِ", "ala", "هِ", hg("يَقُومُ", "looks after", "«yekūmü»ye"), ref=GARDEN, p=".")]),
 SEN(3, "He was brought his food: three loaves.", "Ona yiyeceği getirildi: üç ekmek.",
 [VERB("فَأُتِيَ", "ata", "p", g=["naib-al-fail", "mahmuz-verbs", "naqis-verbs"], hid="هُوَ", ref=GH, pre=("fa",)), NOUN("بِقُوتِهِ", "qut", "majr", pre=("bi",), enc="هِ", ref=GH, note=HG(hg("أُتِيَ", "was brought", "«ütiye»ye"))),
  NOUN("ثَلَاثَةِ", "thalatha", "badal", "jarr", of=("قُوتِهِ", "his food", "yiyeceği"), mudaf=True, g=["asma-al-adad-fil-kafiya"]), NOUN("أَقْرَاصٍ", "qurs", "mi", g=["jam-taksir", "asma-al-adad-fil-kafiya"], note=(" — جَمْعُ قُرْصٍ", " — the plural of قُرْص", " — kurs'un cem'i"), p=".")]),
 SEN(4, "Then a dog came in and drew near to the servant.", "Derken bir köpek girdi ve hizmetçiye yaklaştı.",
 [VERB("فَدَخَلَ", "dakhala", "m", doer_after=True, pre=("fa",)), NOUN("كَلْبٌ", "kalb", "fail", p="،"), VERB("فَدَنَا", "dana", "ma", g=["naqis-verbs"], hid="هُوَ", ref=DOG, pre=("fa",)), PREPT("مِنَ", "min", hg("دَنَا", "drew near", "«denâ»ya")), NOUN("الْغُلَامِ", "ghulam", "majr", by="مِنْ", p=".")]),
 SEN(5, "The servant threw it a loaf, and the dog ate it.", "Hizmetçi ona bir ekmek attı; köpek onu yedi.",
 [VERB("فَرَمَى", "rama", "ma", g=["naqis-verbs"], hid="هُوَ", ref=GH, pre=("fa",)), PRON_J("إِلَيْهِ", "ila", "هِ", hg("رَمَى", "threw", "«ramâ»ya"), ref=DOG), NOUN("بِقُرْصٍ", "qurs", "majr", pre=("bi",), note=HG(hg("رَمَى", "threw", "«ramâ»ya")), p="،"),
  VERB("فَأَكَلَهُ", "akala", "m", g=["mahmuz-verbs"], hid="هُوَ", ref=DOG, enc="هُ", encref=LOAF, pre=("fa",), p=".")]),
 SEN(6, "Then he threw it the second and the third, and it ate them, while ʿAbd Allāh was looking at him.", "Sonra ona ikincisini ve üçüncüsünü de attı; köpek onları da yedi. Abdullah ise ona bakıyordu.",
 [THUMMA(), VERB("رَمَى", "rama", "ma", g=["naqis-verbs"], hid="هُوَ", ref=GH), PRON_J("إِلَيْهِ", "ila", "هِ", hg("رَمَى", "threw", "«ramâ»ya"), ref=DOG),
  NOUN("بِالثَّانِي", "thani", "majr", pre=("bi",), sign="manqy", g=["ism-maqsur-manqus"], note=HG(hg("رَمَى", "threw", "«ramâ»ya"))), NOUN("وَالثَّالِثِ", "thalith", "atf", "jarr", of=("الثَّانِي", "the second", "ikincisi"), pre=("wa",), p="،"),
  VERB("فَأَكَلَهُمَا", "akala", "m", g=["mahmuz-verbs"], hid="هُوَ", ref=DOG, enc="هُمَا", encref=TWO, pre=("fa",), p="،"),
  *ABDALLAH("mubt", pre=("wa-hal",), note=HAL_WAW), VERB("يَنْظُرُ", "nazara", "u", hid="هُوَ", ref=IJ, cl=KH_MUBT), PRON_J("إِلَيْهِ", "ila", "هِ", hg("يَنْظُرُ", "looks", "«yenzuru»ya"), ref=GH, p=".")]),
 SEN(7, "He said: «Young man, how much food do you get each day?»", "«Ey delikanlı, günlük yiyeceğin ne kadar?» dedi.",
 [QALA_HID(IJ, pre=("fa",)), YA(), CALLED("غُلَامُ", "ghulam", p="،", indef=True),
  PART("كَمْ", "kam", "اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ خَبَرٌ مُقَدَّمٌ، وَتَمْيِيزُهُ مَحْذُوفٌ: كَمْ قُرْصًا.", "كَمْ «how much?», a question noun built on sukūn, in the seat of raf' as the khabar, placed first; what it counts is left out: «how many loaves».",
       "«Kem» — «ne kadar?»: sükûn üzere mebnî soru ismi, öne alınmış haber olarak mahallen merfû; temyîzi mahzûftur: «kaç ekmek».", ["al-istifham", "al-kinayat-wal-zuruf-al-mabniyya", "mubtada-khabar"], pos="pron"),
  NOUN("قُوتُكَ", "qut", "mubtm", enc="كَ", ref=GH), NOUN("كُلَّ", "kull", "zarf", mudaf=True, note=("، نَائِبٌ عَنْ ظَرْفِ الزَّمَانِ لِإِضَافَتِهِ إِلَيْهِ، مُتَعَلِّقٌ بِـ«قُوتُكَ»", "; it stands for the adverb of time it is annexed to, and hangs on «your food»", "; muzâf olduğu zaman zarfının yerini tutar, «kūtüke»ye müteallik")), NOUN("يَوْمٍ", "yawm", "mi", p="؟")]),
 SEN(8, "He said: «What you saw.»", "«Gördüğün kadar» dedi.",
 [QALA_HID(GH), PART("مَا", "ma-mawsula", "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ خَبَرٌ لِمُبْتَدَأٍ مَحْذُوفٍ تَقْدِيرُهُ: قُوتِي" + MAQUL_N[0] + ".",
       "«what», a relative, built on sukūn, in the seat of raf' as the khabar of a mubtadaʾ left out: «my food is what you saw»" + MAQUL_N[1] + ".", "«Mâ» ism-i mevsûl, sükûn üzere mebnî, mahzûf mübtedânın («yiyeceğim») haberi olarak mahallen merfû" + MAQUL_N[2] + ".", ["ism-mawsul", "mubtada-khabar", "hadhf-wa-taqdir"], pos="pron"),
  VERB("رَأَيْتَ", "raa", "mta", g=["mahmuz-verbs", "naqis-verbs"], cl=ADD(SILA_, ("، وَالْعَائِدُ مَحْذُوفٌ: رَأَيْتَهُ", "; the pronoun that returns to it is left out: «you saw it»", "; âid zamiri mahzûftur: «raeytehû»")), p=".")]),
 SEN(9, "He said: «Then why did you put this dog before yourself?»", "«Öyleyse bu köpeği niçin kendine tercih ettin?» dedi.",
 [QALA_HID(IJ), tok("فَلِمَ", "lima", "pron", ["al-istifham", "huruf-jarr"], "الْفَاءُ اسْتِئْنَافِيَّةٌ، وَاللَّامُ حَرْفُ جَرٍّ، وَ«مَ» اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ فِي مَحَلِّ جَرٍّ، حُذِفَتْ أَلِفُهُ لِدُخُولِ حَرْفِ الْجَرِّ عَلَيْهِ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«آثَرْتَ».",
      "«then why?» — the fa resumes; the lam is a jarr letter, and «مَ» the question noun مَا in the seat of jarr, its alif dropped after a jarr letter; the phrase hangs on «you preferred».", "«öyleyse niçin?» — fâ isti'nâf; lâm cer harfi; «me» soru ismi «mâ»dır, mahallen mecrûr, cer harfi girdiği için elifi düşmüştür; câr-mecrûr «âserte»ye müteallik.",
      segments=[seg("فَ", "fa", "conj"), seg("لِمَ", "lima", "pron")]),
  VERB("آثَرْتَ", "athara-prefer", "mta", g=["mahmuz-verbs"], form="form-iv-verbs", cl=MAQUL), HADHA("فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ", "in the seat of nasb as the object", "mef'ûlün bih olarak mahallen mansûb"), NOUN("الْكَلْبَ", "kalb", "badal", "nasb", of=("هَذَا", "this", "bu"), p="؟")]),
 SEN(10, "He said: «Our land is not a land of dogs; this one has come from far away, hungry, and I did not like to turn it away.»", "Dedi ki: «Bizim topraklarımızda köpek bulunmaz; bu ise uzak bir yoldan aç gelmiş, onu geri çevirmek istemedim.»",
 [QALA_HID(GH), NOUN("أَرْضُنَا", "ard", "mubt", enc="نَا", ref=("الْغُلَامِ وَقَوْمِهِ", "the servant and his people", "hizmetçi ve kavmi")),
  PART("مَا", "ma-nafiya", "حَرْفُ نَفْيٍ يَعْمَلُ عَمَلَ «لَيْسَ» مَبْنِيٌّ عَلَى السُّكُونِ.", "مَا «not», here working as لَيْسَ does: it has a noun and a predicate.", "«Mâ» nefy harfi, «leyse» gibi amel eder.", ["ma-la-laysa-wa-la-al-jins", "anwa-ma"]),
  PART("هِيَ", "hiya", "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ اسْمُ «مَا»، يَعُودُ عَلَى الْأَرْضِ — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ «أَرْضُنَا».", "A detached pronoun (the land), built, in the seat of raf' as the noun of مَا; the sentence it opens is the khabar of «our land», in the seat of raf'.",
       "Munfasıl zamir (yer), fetha üzere mebnî, «mâ»nın ismi olarak mahallen merfû; cümle «arzunâ»nın haberi olarak mahallen merfû.", ["ma-la-laysa-wa-la-al-jins", "al-mabni-wal-mudmar", "mubtada-khabar"], pos="pron"),
  tok("بِأَرْضِ", "bi", "prep", ["huruf-jarr", "ma-la-laysa-wa-la-al-jins", "idafa-definiteness"], "الْبَاءُ حَرْفُ جَرٍّ زَائِدٌ لِتَوْكِيدِ النَّفْيِ، وَأَرْضِ مَجْرُورٌ لَفْظًا مَنْصُوبٌ مَحَلًّا خَبَرُ «مَا»، مُضَافٌ.",
      "The ba is an extra jarr letter that strengthens the denial; «land» is in jarr in form and in nasb in its seat, as the predicate of مَا; annexed.", "Bâ, nefyi pekiştiren zâid cer harfi; «arz» lafzen mecrûr, mahallen mansûb, «mâ»nın haberi; muzâf.", segments=[seg("بِ", "bi", "prep"), seg("أَرْضِ", "ard", "noun")]),
  NOUN("كِلَابٍ", "kalb", "mi", g=["jam-taksir"], note=(" — جَمْعُ كَلْبٍ", " — the plural of كَلْب", " — kelb'in cem'i"), p="،"),
  INNA_P("وَإِنَّهُ", "inna", enc="هُ", ref=DOG, pre=("wa",)), VERB("جَاءَ", "jaa", "m", g=["hollow-verbs", "mahmuz-verbs"], hid="هُوَ", ref=DOG, cl=KH_INNA), PREPT("مِنْ", "min", hg("جَاءَ", "came", "«câe»ye")), NOUN("مَسَافَةٍ", "masafa", "majr", by="مِنْ"),
  NOUN("بَعِيدَةٍ", "baid", "naat", "jarr", of=("مَسَافَةٍ", "a distance", "bir mesafe")), NOUN("جَائِعًا", "jai", "hal", g=["ism-fail"], p="،"),
  VERB("فَكَرِهْتُ", "kariha", "mtu", pre=("fa",)), AN_M(("فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«كَرِهْتُ»", "the object of «I disliked», in the seat of nasb", "«kerihtü»nün mef'ûlü olarak mahallen mansûbdur")),
  VERB("أَرُدَّهُ", "radda", "us", g=["doubled-verbs"], hid="أَنَا", ref=GH, enc="هُ", encref=DOG, p=".")]),
 SEN(11, "He said: «So what will you do today?»", "«Peki bugün ne yapacaksın?» dedi.",
 [QALA_HID(IJ), PART("فَمَا", "ma-istifham", "اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ مُقَدَّمٌ لِاسْمِ الْفَاعِلِ «صَانِعٌ».", "a question noun «what?», built on sukūn, in the seat of nasb as the object of the active participle «doing», placed first.",
       "«ne?» soru ismi, sükûn üzere mebnî, «sâniun» ism-i fâilinin öne alınmış mef'ûlü olarak mahallen mansûb.", ["al-istifham", "maful-bihi"], pre=("fa-isti",), pos="pron"),
  ANTA("أَنْتَ", "anta", GH, extra=MAQUL_N), NOUN("صَانِعٌ", "sani-craftsman", "khabar", g=["ism-fail"], note=("، وَهُوَ اسْمُ فَاعِلٍ عَمِلَ عَمَلَ فِعْلِهِ", "; an active participle, it governs an object as its verb does", "; ism-i fâil olup fiili gibi amel etmiştir")),
  NOUN("الْيَوْمَ", "yawm", "zarf", note=("، مُتَعَلِّقٌ بِـ«صَانِعٌ»", "; it hangs on «doing»", "; «sâniun»a müteallik"), p="؟")]),
 SEN(12, "He said: «I shall go hungry this day of mine.»", "«Bu günümü aç geçireceğim» dedi.",
 [QALA_HID(GH), VERB("أَطْوِي", "tawa", "uy", g=["naqis-verbs"], hid="أَنَا", ref=GH, cl=MAQUL), NOUN("يَوْمِي", "yawm", "zarf", sign="ya", enc="ي", ref=GH, g=["ya-al-mutakallim"], note=("، مُتَعَلِّقٌ بِـ«أَطْوِي»", "; it hangs on «I go hungry»", "; «atvî»ye müteallik")),
  HADHA("فِي مَحَلِّ نَصْبٍ نَعْتٌ لِـ«يَوْمِي»", "in the seat of nasb as an adjective of «my day»", "«yevmî»nin na'tı olarak mahallen mansûb", p=".", g=["naat-sifa"])]),
 SEN(13, "ʿAbd Allāh ibn Jaʿfar said: «I am blamed for my generosity, and here is one more generous than I am!»", "Abdullah b. Ca'fer dedi ki: «Cömertliğimden ötürü kınanıyorum; oysa bu, benden daha cömert!»",
 [QALA_AFTER(pre=("fa",)), *ABDALLAH(), BN("raf", ("عَبْدُ اللَّهِ", "ʿAbd Allāh", "Abdullah")), NAME("جَعْفَرٍ", "jafar", "mi", p=":"),
  VERB("أُلَامُ", "lama", "pu", g=["naib-al-fail", "hollow-verbs"], hid="أَنَا", ref=IJ, cl=MAQUL), PREPT("عَلَى", "ala", hg("أُلَامُ", "am blamed", "«ülâmü»ye")), NOUN("السَّخَاءِ", "sakha", "majr", by="عَلَى", p="،"),
  INNA_P("وَإِنَّ", "inna", pre=("wa-hal",), cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ", "; the sentence is a ḥāl, in the seat of nasb", "; cümle hâl olarak mahallen mansûb")),
  HADHA("فِي مَحَلِّ نَصْبٍ اسْمُ إِنَّ", "in the seat of nasb as the noun of إِنَّ", "inne'nin ismi olarak mahallen mansûb", g=["inna-wa-akhawatuha"]),
  NOUN("لَأَسْخَى", "askha", "khinna", sign="maq", pre=("la-muz",), g=["ism-tafdil"], note=("، وَهُوَ اسْمُ تَفْضِيلٍ", "; a noun of comparison: «more generous»", "; ism-i tafdîl: «daha cömert»")),
  tok("مِنِّي", "min", "prep", ["huruf-jarr", "ya-al-mutakallim", "al-bariz-al-muttasil", "ism-tafdil"], "«مِنْ» حَرْفُ جَرٍّ، وَالنُّونُ الثَّانِيَةُ لِلْوِقَايَةِ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ، يَعُودُ عَلَى عَبْدِ اللَّهِ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«أَسْخَى».",
      "مِنْ «than», a jarr letter; the second nūn guards it; the ya («me», ʿAbd Allāh) is in the seat of jarr; the phrase hangs on «more generous».", "«Min» (-den daha) cer harfi; ikinci nûn vikâye içindir; yâ (ben, Abdullah) mahallen mecrûr; câr-mecrûr «eshâ»ya müteallik.", punct=".")]),
 SEN(14, "So he bought the garden, and the palm trees and tools that were in it.", "Bunun üzerine bahçeyi, içindeki hurma ağaçlarını ve aletleri satın aldı.",
 [VERB("فَاشْتَرَى", "ishtara", "ma", g=["naqis-verbs"], form="form-viii-verbs", hid="هُوَ", ref=IJ, pre=("fa",)), NOUN("الْحَائِطَ", "hait", "maful", p="،"),
  *WHAT_IN_IT(PART("وَمَا", "ma-mawsula", "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ مَعْطُوفٌ عَلَى «الْحَائِطَ».", "«what», a relative, built on sukūn, in the seat of nasb, conjoined to «the garden».", "«Mâ» ism-i mevsûl, sükûn üzere mebnî, «el-hâita»ya ma'tûf olarak mahallen mansûb.", ["ism-mawsul", "atf-nasaq"], pre=("wa",), pos="pron"))]),
 SEN(15, "And he bought the servant, then set him free, and gave him the garden with the palm trees and tools that were in it.", "Hizmetçiyi de satın aldı, sonra onu âzâd etti; bahçeyi de içindeki hurma ağaçları ve aletlerle birlikte ona bağışladı.",
 [VERB("وَاشْتَرَى", "ishtara", "ma", g=["naqis-verbs"], form="form-viii-verbs", hid="هُوَ", ref=IJ, pre=("wa",)), NOUN("الْغُلَامَ", "ghulam", "maful", p="،"), THUMMA(), VERB("أَعْتَقَهُ", "ataqa-free", "m", form="form-iv-verbs", hid="هُوَ", ref=IJ, enc="هُ", encref=GH, p="،"),
  VERB("وَوَهَبَهُ", "wahaba", "m", g=["mithal-verbs", "mafulayn"], hid="هُوَ", ref=IJ, enc="هُ", encref=GH, note=("، وَالْهَاءُ هِيَ الْمَفْعُولُ الْأَوَّلُ", "; «him» is the first of its two objects", "; zamir iki mef'ûlden birincisidir"), pre=("wa",)), NOUN("الْحَائِطَ", "hait", "maful2"),
  *WHAT_IN_IT(tok("بِمَا", "bi", "prep", ["huruf-jarr", "ism-mawsul"], "الْبَاءُ حَرْفُ جَرٍّ بِمَعْنَى «مَعَ»، وَ«مَا» اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِمَحْذُوفٍ حَالٍ مِنَ «الْحَائِطَ».",
      "The ba is a jarr letter in the sense of «along with»; «what» is a relative, built on sukūn, in the seat of jarr; the phrase hangs on an omitted ḥāl of «the garden».", "Bâ «ile birlikte» anlamında cer harfi; «mâ» ism-i mevsûl, sükûn üzere mebnî, mahallen mecrûr; câr-mecrûr «el-hâita»nın mahzûf hâline müteallik.",
      segments=[seg("بِ", "bi", "prep"), seg("مَا", "ma-mawsula", "pron")]))]),
 SEN(16, "The servant said: «If that is mine, then it is given in the way of God, exalted is He.»", "Hizmetçi dedi ki: «Eğer bunlar benimse, Allah Teâlâ yolunda bağışlanmıştır.»",
 [QALA_AFTER(pre=("fa",)), NOUN("الْغُلَامُ", "ghulam", "fail", p=":"), PART("إِنْ", "in-shartiyya", "حَرْفُ شَرْطٍ جَازِمٌ مَبْنِيٌّ عَلَى السُّكُونِ" + MAQUL_N[0] + ".", "إِنْ «if», a particle of condition that governs jazm, built" + MAQUL_N[1] + ".", "«İn» — «eğer», cezmeden şart harfi, mebnî" + MAQUL_N[2] + ".", ["in-shartiyya"]),
  KANA("كَانَ", "m", ism="after", cl=("، فِي مَحَلِّ جَزْمٍ فِعْلُ الشَّرْطِ", "; it is in the seat of jazm as the verb of the condition", "; şart fiili olarak mahallen meczûm")),
  tok("ذَلِكَ", "dhalika", "pron", ["kana-wa-akhawatuha", "asma-al-ishara-wa-sighuha"], "«ذَا» اسْمُ إِشَارَةٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ اسْمُ «كَانَ»، وَاللَّامُ لِلْبُعْدِ، وَالْكَافُ حَرْفُ خِطَابٍ.", "The demonstrative ذَا is the noun of كَانَ, built, in the seat of raf'; the lam marks distance and the kaf addresses the listener.", "«Zâ» işaret ismi, mebnî, «kâne»nin ismi olarak mahallen merfû; lâm uzaklık, kâf hitap içindir."),
  tok("لِي", "li", "prep", ["huruf-jarr", "al-bariz-al-muttasil", "ya-al-mutakallim"], "اللَّامُ حَرْفُ جَرٍّ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ، يَعُودُ عَلَى الْغُلَامِ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِمَحْذُوفٍ خَبَرِ «كَانَ».",
      "The lam is a jarr letter with the attached «me» (the servant) in the seat of jarr; the phrase hangs on the omitted predicate of كَانَ.", "Lâm cer harfi; yâ (ben, hizmetçi) mahallen mecrûr; câr-mecrûr «kâne»nin mahzûf haberine müteallik.", segments=[seg("لِ", "li", "prep"), seg("ي", "pron-1s", "pron")]),
  PART("فَهُوَ", "huwa", "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ، يَعُودُ عَلَى «ذَلِكَ» — وَالْجُمْلَةُ فِي مَحَلِّ جَزْمٍ جَوَابُ الشَّرْطِ.", "a detached pronoun («that»), built, in the seat of raf' as the mubtadaʾ; the sentence answers the condition, in the seat of jazm.",
       "Munfasıl zamir («o»), fetha üzere mebnî, mübtedâ olarak mahallen merfû; cümle şartın cevabı olarak mahallen meczûm.", ["al-fa-fi-jawab-al-shart", "mubtada-khabar", "al-mabni-wal-mudmar"], pre=("fa-jaw",), pos="pron"),
  PREPT("فِي", "fi", KHM("خَبَرِ الْمُبْتَدَأِ", "khabar of «it»", "habere")), NOUN("سَبِيلِ", "sabil", "majr", by="فِي", mudaf=True), ALLAH_MI(), TAALA(p=".")]),
 SEN(17, "ʿAbd Allāh thought that a great thing from him.", "Abdullah onun bu yaptığını pek büyük buldu.",
 [VERB("فَاسْتَعْظَمَ", "istazama", "m", form="form-x-verbs", doer_after=True, pre=("fa",)), *ABDALLAH(),
  tok("ذَلِكَ", "dhalika", "pron", ["maful-bihi", "asma-al-ishara-wa-sighuha"], "«ذَا» اسْمُ إِشَارَةٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ، وَاللَّامُ لِلْبُعْدِ، وَالْكَافُ حَرْفُ خِطَابٍ.", "The demonstrative ذَا is the object, built, in the seat of nasb; the lam marks distance and the kaf addresses the listener.", "«Zâ» işaret ismi, mebnî, mef'ûlün bih olarak mahallen mansûb; lâm uzaklık, kâf hitap içindir."),
  PRON_J("مِنْهُ", "min", "هُ", hg("اسْتَعْظَمَ", "thought great", "«ista'zame»ye"), ref=GH, p=".")]),
 SEN(18, "He said: «Is this one to be generous and I to be miserly? May that never be!»", "«Bu cömertlik edecek de ben mi cimrilik edeceğim? Asla böyle bir şey olmasın!» dedi.",
 [QALA_HID(IJ, pre=("fa",)), VERB("يَجُودُ", "jada", "u", g=["hollow-verbs", "al-istifham", "hadhf-wa-taqdir"], doer_after=True, note=(" — وَهَمْزَةُ الِاسْتِفْهَامِ قَبْلَهُ مَحْذُوفَةٌ، أَيْ: أَيَجُودُ، وَهُوَ اسْتِفْهَامُ إِنْكَارٍ", "; the question hamza before it is left out: «is he to be generous…?», a question that rejects the thing asked", "; önündeki soru hemzesi mahzûftur: «cömertlik edecek de … mi?»; inkâr bildiren bir sorudur"), cl=MAQUL),
  HADHA("فِي مَحَلِّ رَفْعٍ فَاعِلٌ", "in the seat of raf' as the doer", "fâil olarak mahallen merfû", g=["fail"]), VERB("وَأَبْخَلُ", "bakhila", "u", hid="أَنَا", ref=IJ, pre=("wa",)),
  PART("أَنَا", "ana", "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ تَوْكِيدٌ لِلضَّمِيرِ الْمُسْتَتِرِ فِي «أَبْخَلُ».", "«I», a detached pronoun, built, in the seat of raf': it emphasises the doer hidden in the verb.", "«Ene» munfasıl zamir, mebnî; «ebhalü»deki gizli zamirin te'kîdi olarak mahallen merfû.", ["al-tawkid-al-lafzi-wal-manawi", "al-mabni-wal-mudmar"], p="؟", pos="pron"),
  PART("لَا", "la-nafiya", "حَرْفُ نَفْيٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا عَمَلَ لَهُ، وَهُوَ هُنَا لِلدُّعَاءِ.", "لَا negates and governs nothing; before a past verb here it makes a wish: «may it not be».", "«Lâ» nefy harfi, amel etmez; burada mâzî ile dua (temennî) bildirir: «olmasın».", ["la-nafiya"]),
  VERB("كَانَ", "kana", "m", g=["hollow-verbs", "al-fil-al-tamm-wal-naqis"], doer_after=True, note=(" — وَ«كَانَ» هُنَا تَامَّةٌ بِمَعْنَى «حَدَثَ»", "; كَانَ is a full verb here: «come to be»", "; «kâne» burada tâmdır: «olmak, meydana gelmek»")),
  tok("ذَلِكَ", "dhalika", "pron", ["fail", "asma-al-ishara-wa-sighuha"], "«ذَا» اسْمُ إِشَارَةٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ فَاعِلُ «كَانَ»، وَاللَّامُ لِلْبُعْدِ، وَالْكَافُ حَرْفُ خِطَابٍ.", "The demonstrative ذَا is the doer of كَانَ, built, in the seat of raf'; the lam marks distance and the kaf addresses the listener.", "«Zâ» işaret ismi, mebnî, «kâne»nin fâili olarak mahallen merfû; lâm uzaklık, kâf hitap içindir."),
  NOUN("أَبَدًا", "abadan", "zarf", note=("، مُتَعَلِّقٌ بِـ«كَانَ»", "; it hangs on «come to be»", "; «kâne»ye müteallik"), p=".")]),
]
NEW = {
 "daya-estate": NN("ضَيْعَة", "ض ي ع", "an estate, a piece of farm land (pl. ضِيَاع)", "çiftlik, arazi (çoğ. ضِيَاع)", level=4),
 "askha": NN("أَسْخَى", "س خ و", "more generous, most generous (comparative of سَخِيّ)", "daha cömert, en cömert (سَخِيّ'in ism-i tafdîli)", level=3),
 "istazama": NV("اِسْتَعْظَمَ", "ع ظ م", "X", "to think something great (Form X)", "büyük bulmak, büyük görmek (istif'âl bâbı)", level=4),
}
V_NEW = {"istazama": LIKE("istakbara", [("ك", "ع"), ("ب", "ظ"), ("ر", "م")], masdar="اِسْتِعْظَام", ismFail="مُسْتَعْظِم", note="اسْتَعْظَمَ الْأَمْرَ: رَآهُ عَظِيمًا")}
GLOSS_HERE = {
 "radiya": ("to be pleased (رَضِيَ عَنْهُ: he was pleased with him; رَضِيَ بِهِ: he accepted it)", "razı olmak (رَضِيَ عَنْهُ: ondan razı oldu; رَضِيَ بِهِ: ona razı oldu)"),
 "ata": ("to come; أُتِيَ بِهِ: it was brought", "gelmek; أُتِيَ بِهِ: getirildi"),
 "kam": ("how much? how many? (a question noun)", "ne kadar? kaç? (soru ismi)"),
 "jafar": ("Jaʿfar — here Jaʿfar ibn Abī Ṭālib, the father of ʿAbd Allāh", "Ca'fer — burada Abdullah'ın babası Ca'fer b. Ebî Tâlib"),
 "jada": ("to be generous, to give freely", "cömert davranmak, cömertçe vermek"),
 "kariha": ("to dislike, not to want", "hoşlanmamak, istememek"),
 "sabil": ("a way, a road; فِي سَبِيلِ اللَّهِ: in the way of God", "yol; فِي سَبِيلِ اللَّهِ: Allah yolunda"),
 "hait": ("a walled garden of palms; a wall", "etrafı çevrili hurma bahçesi; duvar"),
 "nazala": ("to stop and stay at a place; to come down", "bir yerde konaklamak; inmek"),
 "qama": ("to look after (قَامَ عَلَيْهِ); to stand", "bakmak, ilgilenmek (قَامَ عَلَيْهِ); ayağa kalkmak"),
 "ghulam": ("a young servant, here a slave; a boy", "genç hizmetçi, burada köle; oğlan"),
 "sani-craftsman": ("doing, making (active participle of صَنَعَ); a craftsman", "yapan (صَنَعَ'nın ism-i fâili); zanaatkâr"),
 "tawa": ("to go hungry on purpose, to pass (a day) without food; to fold", "aç durmak, (günü) yemeden geçirmek; dürmek"),
 "alat": ("a tool; here the tools of the garden (pl. آلَات)", "alet; burada bahçenin aletleri (çoğ. آلَات)"),
 "radda": ("to turn away, to send back", "geri çevirmek"),
}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 3, {"ar": "ابْنُ جَعْفَرٍ وَالْغُلَامُ", "en": "Ibn Jaʿfar and the Servant", "tr": "İbn Ca'fer ile Hizmetçi"},
    {"ar": "مَنْ أَسْخَى النَّاسِ؟", "en": "Who is the most generous?", "tr": "En cömert kim?"},
    "mustatraf", ("ص ١٧٠ (صَفْحَةُ الشَّامِلَةِ ١٦٥)", "p. 170 (Shamela p. 165)", "s. 170 (Şâmile s. 165)"),
    ("خَبَرٌ وَاحِدٌ تَامٌّ مِنْ «وَخَرَجَ عَبْدُ اللَّهِ» إِلَى «لَا كَانَ ذَلِكَ أَبَدًا»", "one whole report, from «وخرج عبد الله» to «لا كان ذلك أبدا»", "«وخرج عبد الله»tan «لا كان ذلك أبدا»ya kadar tam bir haber"),
    corrections=[("وأنه", "وَإِنَّهُ")],
    witness=("«إِحْيَاءُ عُلُومِ الدِّينِ» ٣ / ٢٥٨ وَ«الرِّسَالَةُ الْقُشَيْرِيَّةُ» ٢ / ٤٠٦، وَفِيهِمَا «إِنَّهُ جَاءَ»", "al-Ghazālī, Iḥyāʾ ʿulūm al-dīn 3:258 and al-Qushayrī, al-Risāla 2:406 both have «إنه جاء», a new sentence; the passages are in research/sources/" + SLUG + "-witness.txt",
             "Gazzâlî, İhyâü ulûmi'd-dîn 3:258 ve Kuşeyrî, er-Risâle 2:406; ikisinde de «إنه جاء» yeni cümledir; pasajlar research/sources/" + SLUG + "-witness.txt dosyasındadır"),
    kept=[("«أَرْضُنَا مَا هِيَ بِأَرْضِ كِلَابٍ»، وَفِي الشَّاهِدَيْنِ «مَا هِيَ بِأَرْضِ كِلَابٍ»", "«أرضنا ما هي بأرض كلاب», where the two witnesses have only «ما هي بأرض كلاب»", "«أرضنا ما هي بأرض كلاب»; iki şâhitte yalnız «ما هي بأرض كلاب»"),
          ("وَخَاتِمَةُ الْخَبَرِ مِنْ «فَقَالَ الْغُلَامُ» إِلَى آخِرِهِ لَيْسَتْ فِي الشَّاهِدَيْنِ", "the end of the report, from «فقال الغلام» on, is not in the two witnesses", "haberin sonu, «فقال الغلام»dan itibaren, iki şâhitte yoktur")],
    extra=("وَعَبْدُ اللَّهِ هُوَ ابْنُ جَعْفَرِ بْنِ أَبِي طَالِبٍ مِنْ صِغَارِ الصَّحَابَةِ؛ وَالْخَبَرُ بِلَا إِسْنَادٍ، فَهُوَ خَبَرُ أَدَبٍ لَا حَدِيثٌ. وَعَلَامَةُ الِاسْتِفْهَامِ بَعْدَ «مَا رَأَيْتَ» فِي الْمَطْبُوعِ جُعِلَتْ نُقْطَةً لِأَنَّهُ جَوَابٌ. ",
           "THE REPORT: ʿAbd Allāh is the son of Jaʿfar ibn Abī Ṭālib, one of the young Companions; the tale has no chain (both witnesses open it with «it is said»), it is a report of the books of adab, not a ḥadīth. The print puts a question mark after «ما رأيت»; as the words answer the question before them, a full stop stands here. ",
           "HABER: Abdullah, Ca'fer b. Ebî Tâlib'in oğludur, sahâbenin küçüklerindendir; haberin isnadı yoktur (iki şâhit de «denildi ki» diye başlar), edep kitaplarının bir haberidir, hadis değildir. Baskı «ما رأيت»den sonra soru işareti koyar; söz önceki soruya cevap olduğundan burada nokta kondu. "),
    hoca=[("the report about a young Companion has no chain: is it to be told as it stands?", "genç bir sahâbî hakkındaki haberin isnadı yoktur: Bu hâliyle anlatılabilir mi?"),
          ("s3 «فأتي بقوته» read as a passive, «فَأُتِيَ بِقُوتِهِ» (al-Risāla: «أتي الغلام بقوته»); the Iḥyāʾ is vowelled «أَتَى الْغُلَامُ بِقُوتِهِ». «ثلاثة أقراص» read in jarr as a substitute", "s3 «فأتي بقوته» meçhul okundu: «فَأُتِيَ بِقُوتِهِ» (er-Risâle: «أتي الغلام بقوته»); İhyâ'da hareke «أَتَى الْغُلَامُ بِقُوتِهِ»dir. «ثلاثة أقراص» bedel olarak mecrûr okundu"),
          ("s8 «ما رأيت» taken as a relative, «what you saw», not as a question", "s8 «ما رأيت» soru değil, «gördüğün şey» anlamında ism-i mevsûl alındı"),
          ("s12 «يومي» taken as an adverb of time after «أطوي»; it can also be its object", "s12 «يومي» «أطوي»den sonra zaman zarfı alındı; mef'ûlü de olabilir"),
          ("s15 «ووهبه الحائط»: وَهَبَ with two objects and no lam, as printed", "s15 «ووهبه الحائط»: vehebe lâmsız iki mef'ûl alır, basıldığı gibi"),
          ("s13 «ألام على السخاء» read as a statement; it can also be a question with its hamza left out", "s13 «ألام على السخاء» haber cümlesi okundu; hemzesi mahzûf soru da olabilir"),
          ("s18 «لا كان ذلك أبدا» taken as a wish, كَانَ as a full verb", "s18 «لا كان ذلك أبدا» temennî, «kâne» tâm fiil alındı"),
          ("the tale speaks of a black slave who is bought and freed: the words are the book's; is a note for students wanted?", "hikâye, satın alınıp âzâd edilen siyah bir köleden söz eder: Kelimeler kitabındır; talebe için bir not gerekir mi?")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE, V_NEW=V_NEW, CORR=[("وأنه", "وَإِنَّهُ")])
