"""Author content/samples/uyun-umar-wa-al-hulla — ʿUmar on the pulpit in two garments, and Salmān's «we will not hear» (night380).

RECEIVED TEXT, VERBATIM: Ibn Qutayba, ʿUyūn al-akhbār 1:118 (Shamela 23790, p. 113), one report:
research/sources/uyun-umar-wa-al-hulla-src.txt; the witnesses for «سلمان»: research/sources/uyun-umar-wa-al-hulla-witness.txt.
Run: python3 tools/authoring/author_uyun_umar_wa_al_hulla.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from uyun380_common import *

SLUG = "uyun-umar-wa-al-hulla"
UM = ("عُمَرَ", "ʿUmar", "Ömer"); SL = ("سَلْمَانَ", "Salmān", "Selmân"); IB = ("عَبْدِ اللَّهِ بْنِ عُمَرَ", "ʿAbd Allāh ibn ʿUmar", "Abdullah b. Ömer")
HU = ("الْحُلَلِ", "the garments", "hulleler"); TH = ("الثَّوْبِ", "the garment", "elbise")
UTB = ("الْعُتْبِيِّ", "al-ʿUtbī", "Utbî")
TITLES = [{"ar": "عُمَرُ وَالْحُلَّةُ", "en": "ʿUmar and the Two Garments", "tr": "Ömer ve Hulle"}]
S1 = [
 SEN(1, "Al-ʿUtbī said: Some ḥullas (two-piece sets of clothing) were sent to ʿUmar, and he shared them out, and each man's share was one garment.", "Utbî dedi ki: Ömer'e hulleler gönderildi; o da onları bölüştürdü ve her adamın payına bir parça elbise düştü.",
 [QALA_AFTER(), NAME("الْعُتْبِيُّ", "utbi", "fail", p=":"),
  VERB("بُعِثَ", "baatha", "p", g=["naib-al-fail"], note=("، وَنَائِبُ الْفَاعِلِ الْجَارُّ وَالْمَجْرُورُ «بِحُلَلٍ»", "; its deputy doer is the jarr phrase «بِحُلَلٍ»", "; nâib-i fâili «bi-hulelin» câr-mecrûrudur"), cl=MAQUL),
  PREPT("إِلَى", "ila", hg("بُعِثَ", "were sent", "«buise»ye")), NAME("عُمَرَ", "umar", "majr", by="إِلَى", dipt="adl"),
  NOUN("بِحُلَلٍ", "hulla", "majr", pre=("bi",), g=["jam-taksir", "naib-al-fail"], note=(" — وَالْجَارُّ وَالْمَجْرُورُ فِي مَحَلِّ رَفْعٍ نَائِبُ فَاعِلِ «بُعِثَ»، وَ«حُلَلٌ» جَمْعُ «حُلَّةٍ»", "; the phrase stands in the seat of raf' as the deputy doer of «were sent»; the plural of حُلَّة", "; câr-mecrûr «buise»nin nâib-i fâili olarak mahallen merfû; «hulle»nin cem'i"), p="،"),
  VERB("فَقَسَّمَهَا", "qassama", "m", form="form-ii-verbs", hid="هُوَ", ref=UM, enc="هَا", encref=HU, pre=("fa",), p="،"),
  VERB("فَأَصَابَ", "asaba", "m", g=["hollow-verbs"], form="form-iv-verbs", doer_after=True, pre=("fa",)),
  NOUN("كُلَّ", "kull", "maful", mudaf=True, note=("، قُدِّمَ عَلَى الْفَاعِلِ", ", placed before the doer", ", fâilden önce gelmiştir")), NOUN("رَجُلٍ", "rajul", "mi"),
  NOUN("ثَوْبٌ", "thawb", "fail", note=("، أُخِّرَ عَنِ الْمَفْعُولِ", ", placed after the object", ", mef'ûlden sonra gelmiştir"), p=".")]),
 SEN(2, "Then he went up onto the pulpit wearing a ḥulla; and a ḥulla is two garments.", "Sonra minbere çıktı; üzerinde bir hulle vardı. Hulle ise iki parça elbisedir.",
 [VERB("فَصَعِدَ", "saada-climb", "m", hid="هُوَ", ref=UM, pre=("fa",)), NOUN("الْمِنْبَرَ", "minbar", "maful"),
  PRON_J("وَعَلَيْهِ", "ala", "هِ", ("بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ", "an omitted khabar, placed first", "mahzûf, öne alınmış habere"), ref=UM, pre=("wa-hal",)),
  NOUN("حُلَّةٌ", "hulla", "mubtm", note=HAL_WAW, p="،"),
  NOUN("وَالْحُلَّةُ", "hulla", "mubt", pre=("wa-itirad",), g=["jumla-mutarida"], note=(" — وَالْجُمْلَةُ مُعْتَرِضَةٌ لِلتَّفْسِيرِ لَا مَحَلَّ لَهَا", "; the sentence explains the word in passing and has no seat", "; cümle kelimeyi açıklamak için araya girmiştir, mahalli yoktur")),
  NOUN("ثَوْبَانِ", "thawb", "khabar", sign="du", g=["al-muthanna"], p=".")]),
 SEN(3, "He said: «People, will you not listen?»", "«Ey insanlar, dinlemez misiniz?» dedi.",
 [QALA_HID(UM, pre=("fa",)), AYYUHA(), AYY_NAAT("النَّاسُ", "nas", p="،"),
  HAMZA_Q("أَلَا", "la-nafiya", "حَرْفُ نَفْيٍ مَبْنِيٌّ عَلَى السُّكُونِ — وَمَجْمُوعُهُمَا هُنَا لِلْعَرْضِ: طَلَبٌ بِرِفْقٍ.", "لَا negates; together they ask gently: «will you not…?»", "«lâ» nefiy harfi; ikisi birlikte nazikçe istemeyi (arz) bildirir: «…-mez misiniz?»", ["la-nafiya"]),
  VERB("تَسْمَعُونَ", "samia", "u5", g=["afal-khamsa"], p="؟", cl=MAQUL)]),
 SEN(4, "Salmān said: «We will not listen.»", "Selmân: «Dinlemeyiz» dedi.",
 [QALA_AFTER(pre=("fa",)), NAME("سَلْمَانُ", "salman", "fail", dipt="nun", p=":"), LA_NAFIYA(), VERB("نَسْمَعُ", "samia", "u", hid="نَحْنُ", ref=("سَلْمَانَ وَمَنْ مَعَهُ", "Salmān and those with him", "Selmân ve yanındakiler"), cl=MAQUL, p=".")]),
 SEN(5, "He said: «Why not, Abū ʿAbd Allāh?»", "«Niçin, ey Ebû Abdullah?» dedi.",
 [QALA_HID(UM),
  tok("وَلِمَ", "lima", "pron", ["al-istifham", "huruf-jarr", "hadhf-wa-taqdir"],
      "الْوَاوُ عَاطِفَةٌ عَلَى كَلَامِ سَلْمَانَ، وَاللَّامُ حَرْفُ جَرٍّ، وَ«مَ» اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ فِي مَحَلِّ جَرٍّ، حُذِفَتْ أَلِفُهُ لِدُخُولِ حَرْفِ الْجَرِّ عَلَيْهِ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِمَحْذُوفٍ تَقْدِيرُهُ: وَلِمَ لَا تَسْمَعُونَ؟ — وَالْجُمْلَةُ مَقُولُ الْقَوْلِ.",
      "«and why?» — the waw joins it to Salmān's words; the lam is a jarr letter, and «مَ» the question noun مَا in the seat of jarr, its alif dropped after a jarr letter; the phrase hangs on an unsaid «do you not listen?»; the sentence is what is said.",
      "«peki niçin?» — vâv Selmân'ın sözüne atfeder; lâm cer harfi; «me» soru ismi «mâ»dır, mahallen mecrûr, cer harfi girdiği için elifi düşmüştür; câr-mecrûr söylenmemiş «dinlemiyorsunuz»a müteallik; cümle mekūlü'l-kavl.",
      segments=[seg("وَ", "wa", "conj"), seg("لِمَ", "lima", "pron")]),
  YA(), *ABU_ABDALLAH("؟")]),
 SEN(6, "He said: «Because you shared out to us one garment each, while you are wearing a ḥulla.»", "Dedi ki: «Çünkü sen bize birer parça elbise dağıttın, senin üzerinde ise bir hulle var.»",
 [QALA_HID(SL), LIANNAKA(UM), VERB("قَسَّمْتَ", "qassama", "mta", form="form-ii-verbs", cl=KH_ANNA), PRON_J("عَلَيْنَا", "ala", "نَا", hg("قَسَّمْتَ", "you shared out", "«kassemte»ye"), ref=("سَلْمَانَ وَالنَّاسِ", "Salmān and the people", "Selmân ve insanlar")),
  NOUN("ثَوْبًا", "thawb", "hal", note=("، جَامِدٌ دَلَّ عَلَى التَّفْصِيلِ: لِكُلِّ رَجُلٍ ثَوْبٌ، وَالْمَفْعُولُ مَحْذُوفٌ: الْحُلَلَ", " — a plain noun that tells how the sharing went: a garment to each man; the object, «the clothes», is left out", " — bölüştürmenin nasıl olduğunu bildiren câmid hâl: her adama birer parça; mef'ûl («elbiseleri») mahzûftur")),
  NOUN("ثَوْبًا", "thawb", "tawkid", "nasb", of=("ثَوْبًا", "a garment", "bir elbise"), note=("، وَهُوَ تَكْرَارٌ يُتِمُّ مَعْنَى الْحَالِ", " — the repetition completes the sense «one each»", " — bu tekrar «birer birer» anlamını tamamlar")),
  PRON_J("وَعَلَيْكَ", "ala", "كَ", ("بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ", "an omitted khabar, placed first", "mahzûf, öne alınmış habere"), ref=UM, pre=("wa-hal",)), NOUN("حُلَّةٌ", "hulla", "mubtm", note=HAL_WAW, p=".")]),
 SEN(7, "He said: «Do not be hasty, Abū ʿAbd Allāh.»", "«Acele etme, ey Ebû Abdullah» dedi.",
 [QALA_HID(UM), PART("لَا", "la-nahiya", "حَرْفُ نَهْيٍ وَجَزْمٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "لَا forbids, and puts the verb in jazm.", "«Lâ» nehiy harfi, fiili cezmeder.", ["la-nahiya"]),
  VERB("تَعْجَلْ", "ajila", "unh", hid="أَنْتَ", ref=SL, cl=MAQUL), YA(), *ABU_ABDALLAH(".")]),
 SEN(8, "Then he called out: «ʿAbd Allāh!» — and no one answered him.", "Sonra: «Ey Abdullah!» diye seslendi; kimse ona cevap vermedi.",
 [THUMMA(), VERB("نَادَى", "nada", "ma", g=["naqis-verbs"], form="form-iii-verbs", hid="هُوَ", ref=UM, p=":"), YA(), *ABD_CALLED("،"),
  LAM_J(pre=("fa",)), VERB("يُجِبْهُ", "ajaba", "uj", g=["hollow-verbs"], form="form-iv-verbs", doer_after=True, enc="هُ", encref=UM, note=("، وَحُذِفَتْ يَاؤُهُ لِالْتِقَاءِ السَّاكِنَيْنِ", "; its ya is dropped where two quiescent letters met", "; iki sâkin karşılaştığı için yâsı düşmüştür")),
  NOUN("أَحَدٌ", "ahad", "fail", p=".")]),
 SEN(9, "He said: «ʿAbd Allāh, son of ʿUmar!» He answered: «Here I am, Commander of the Faithful.»", "«Ey Ömer'in oğlu Abdullah!» dedi. O da: «Buyur, ey müminlerin emîri!» dedi.",
 [QALA_HID(UM, pre=("fa",)), YA(), *ABD_CALLED(), BN("nasb", ("عَبْدَ اللَّهِ", "ʿAbd Allāh", "Abdullah")), NAME("عُمَرَ", "umar", "mi", dipt="adl", p="."),
  QALA_HID(IB),
  tok("لَبَّيْكَ", "labbayka", "noun", ["maful-mutlaq", "al-muthanna", "idafa-definiteness", "al-bariz-al-muttasil"],
      "مَفْعُولٌ مُطْلَقٌ لِفِعْلٍ مَحْذُوفٍ وُجُوبًا، مَنْصُوبٌ بِالْيَاءِ لِأَنَّهُ مُلْحَقٌ بِالْمُثَنَّى، مُضَافٌ، وَالْكَافُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ، يَعُودُ عَلَى عُمَرَ — وَمَعْنَاهُ: إِجَابَةً بَعْدَ إِجَابَةٍ، وَالْجُمْلَةُ مَقُولُ الْقَوْلِ.",
      "«here I am»: the absolute object of a verb always left unsaid, in nasb by the ya because it is treated as a dual; annexed, the attached «you» (ʿUmar) the second term in the seat of jarr — «I answer you, and answer again»; the sentence is what is said.",
      "«buyur»: fiili daima hazfedilen mef'ûl-i mutlak; tesniyeye mülhak olduğu için yâ ile mansûb; muzâf, kâf (Ömer) mahallen mecrûr muzâfun ileyh — «tekrar tekrar icabet ederim»; cümle mekūlü'l-kavl.",
      segments=[seg("لَبَّيْ", "labbayka", "noun"), seg("كَ", "pron-2ms", "pron")]),
  YA(), *AMIR_MUMININ(p=".")]),
 SEN(10, "He said: «I ask you by God: the garment I have wrapped round my waist, is it your garment?» He answered: «By God, yes.»", "Dedi ki: «Allah aşkına söyle: Belime sardığım bu elbise senin elbisen mi?» O da: «Allah şahit, evet» dedi.",
 [QALA_HID(UM), VERB("نَشَدْتُكَ", "nashada-adjure", "mtu", enc="كَ", encref=IB, cl=MAQUL),
  tok("بِاللَّهِ", "bi", "prep", ["huruf-jarr"], "الْبَاءُ حَرْفُ جَرٍّ، وَلَفْظُ الْجَلَالَةِ مَجْرُورٌ بِالْكَسْرَةِ — وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«نَشَدْتُ».",
      "The ba is a jarr letter; the name of God in jarr — the phrase hangs on «I ask you».", "Bâ cer harfi; lafza-i celâl mecrûr — câr-mecrûr «neşedtü»ye müteallik.", punct=":", segments=[seg("بِ", "bi", "prep"), seg("اللَّهِ", "allah", "propn")]),
  NOUN("الثَّوْبُ", "thawb", "mubt", g=["al-istifham", "hadhf-wa-taqdir"], note=(" — وَهَمْزَةُ الِاسْتِفْهَامِ قَبْلَهُ مَحْذُوفَةٌ، أَيْ: أَالثَّوْبُ، وَالْجُمْلَةُ جَوَابُ «نَشَدْتُكَ» لَا مَحَلَّ لَهَا", " — the question hamza before it is left out: «is the garment…?»; the sentence is what he is asked under oath and has no seat", " — önündeki soru hemzesi mahzûftur: «elbise … mi?»; cümle «neşedtüke»nin cevabıdır, mahalli yoktur")),
  PART("الَّذِي", "alladhi", "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ نَعْتٌ لِـ«الثَّوْبُ».", "A relative, «which», built on sukūn, in the seat of raf' as an adjective of «the garment».", "İsm-i mevsûl, sükûn üzere mebnî, «es-sevbü»nün na'tı, mahallen merfû.", ["ism-mawsul", "naat-sifa"], pos="pron"),
  VERB("ائْتَزَرْتُ", "iitazara", "mtu", g=["mahmuz-verbs"], form="form-viii-verbs", cl=SILA_), BIH("بِهِ", hg("ائْتَزَرْتُ", "I have wrapped", "«i'tezertü»ye"), TH),
  tok("هُوَ", "huwa", "pron", ["damir-fasl"], "ضَمِيرُ فَصْلٍ مَبْنِيٌّ عَلَى الْفَتْحِ لَا مَحَلَّ لَهُ مِنَ الْإِعْرَابِ.", "The separating pronoun, built on fatḥa, with no seat: it shows that what follows is the khabar.", "Fasl zamiri, fetha üzere mebnî, mahalli yoktur; sonrasının haber olduğunu gösterir."),
  NOUN("ثَوْبُكَ", "thawb", "khabar", enc="كَ", ref=IB, p="؟"),
  QALA_HID(IB),
  tok("اللَّهُمَّ", "allahumma", "propn", ["vocative-munada"], "مُنَادًى مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ نَصْبٍ، وَالْمِيمُ الْمُشَدَّدَةُ عِوَضٌ عَنْ «يَا» الْمَحْذُوفَةِ — وَجِيءَ بِهِ هُنَا لِتَوْكِيدِ الْجَوَابِ، كَأَنَّهُ يُشْهِدُ اللَّهَ عَلَيْهِ.",
      "«O God»: called, built on ḍamma in the seat of nasb, the doubled mīm standing for the dropped يَا — here it strengthens the answer, as if to call God to witness.", "«Allah'ım»: damme üzere mebnî münâdâ, mahallen mansûb; şeddeli mîm düşen «yâ»nın yerinedir — burada cevabı pekiştirir, sanki Allah'ı şahit tutar."),
  PART("نَعَمْ", "naam", "حَرْفُ جَوَابٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا مَحَلَّ لَهُ مِنَ الْإِعْرَابِ.", "نَعَمْ «yes», a particle of answer, built, with no seat.", "«Neam» cevap harfi, mebnî, mahalli yoktur.", ["al-istifham"], p=".")]),
 SEN(11, "Then Salmān, may God be pleased with him, said: «Now, then, speak, and we will listen.»", "Bunun üzerine Selmân (Allah ondan razı olsun): «Şimdi söyle, dinleyelim» dedi.",
 [QALA_AFTER(pre=("fa",)), NAME("سَلْمَانُ", "salman", "fail", dipt="nun"), *RADIYA(SL, p=":"),
  PART("أَمَّا", "amma", "حَرْفُ شَرْطٍ وَتَفْصِيلٍ مَبْنِيٌّ عَلَى السُّكُونِ" + MAQUL_N[0] + ".", "أَمَّا «as for …», a particle of condition and of detail; its answer takes the fa" + MAQUL_N[1] + ".", "«Emmâ» — «… gelince»: şart ve tafsil harfi; cevabı fâ alır" + MAQUL_N[2] + ".", ["amma-tafsiliyya"]),
  tok("الْآنَ", "al-an", "noun", ["maful-fih"], "ظَرْفُ زَمَانٍ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ نَصْبٍ، مُتَعَلِّقٌ بِـ«قُلْ».", "«now»: an adverb of time built on fatḥa in the seat of nasb; it hangs on «speak».", "«şimdi»: fetha üzere mebnî zaman zarfı, mahallen mansûb; «kul»e müteallik."),
  VERB("فَقُلْ", "qala", "amr", g=["hollow-verbs", "imperative-amr"], pre=("fa-amma",), note=("، وَحُذِفَتْ عَيْنُهُ لِالْتِقَاءِ السَّاكِنَيْنِ", "; its middle letter is dropped where two quiescent letters met", "; iki sâkin karşılaştığı için orta harfi düşmüştür"), cl=(" — وَالْجُمْلَةُ جَوَابُ «أَمَّا» لَا مَحَلَّ لَهَا", "; the clause answers أَمَّا and has no seat", "; cümle «emmâ»nın cevabıdır, mahalli yoktur")),
  VERB("نَسْمَعْ", "samia", "ujt", g=["jawab-al-talab"], hid="نَحْنُ", ref=("سَلْمَانَ وَالنَّاسِ", "Salmān and the people", "Selmân ve insanlar"), p=".")]),
]
NEW = {
 "utbi": NP("الْعُتْبِيّ", "al-ʿUtbī — Muḥammad ibn ʿUbayd Allāh al-ʿUtbī of Basra (d. 228 AH), a teller of historical reports", "Utbî — Basralı Muhammed b. Ubeydullah el-Utbî (ö. 228), tarih haberleri râvisi", level=3),
 "hulla": NN("حُلَّة", "ح ل ل", "a ḥulla, a set of two pieces: a wrap for the waist and a mantle (pl. حُلَل)", "hulle: izâr ve ridâdan oluşan iki parçalı elbise (çoğ. حُلَل)", level=4),
 "labbayka": NN("لَبَّيْكَ", "ل ب ب", "«here I am, at your call» — a fixed answer to one who calls", "«buyur, emrindeyim» — çağırana verilen kalıp cevap", level=3),
 "nashada-adjure": NV("نَشَدَ", "ن ش د", "I", "to ask someone solemnly by God (نَشَدْتُكَ اللَّهَ، نَشَدْتُكَ بِاللَّهِ)", "Allah adına and vererek sormak (نَشَدْتُكَ اللَّهَ، نَشَدْتُكَ بِاللَّهِ)", level=4),
 "iitazara": NV("ائْتَزَرَ", "أ ز ر", "VIII", "to wrap a cloth round the waist, to wear an izār (Form VIII; with بِ)", "beline örtü sarmak, izâr kuşanmak (iftiâl bâbı; بِ ile)", level=5),
}
V_NEW = {"nashada-adjure": LIKE("nashada-tf", [], masdar="نَشْد", note="نَشَدَهُ اللَّهَ وَبِاللَّهِ: سَأَلَهُ بِهِ"),
         "iitazara": LIKE("italafa", [("تَلَف", "تَزَر"), ("تَلِف", "تَزِر")], masdar="اِئْتِزَار", ismFail="مُؤْتَزِر", note="ائْتَزَرَ بِالثَّوْبِ: لَبِسَهُ إِزَارًا — مَهْمُوزُ الْفَاءِ، وَيُقَالُ فِيهِ أَيْضًا: اتَّزَرَ")}
GLOSS_HERE = {
 "radiya": ("to be pleased (رَضِيَ عَنْهُ: he was pleased with him; رَضِيَ بِهِ: he accepted it)", "razı olmak (رَضِيَ عَنْهُ: ondan razı oldu; رَضِيَ بِهِ: ona razı oldu)"),
 "rajul": ("a man", "adam"),
 "ahad": ("anyone (after a negation); one", "hiç kimse (nefiyden sonra); bir"),
 "asaba": ("to fall to someone (as his share); to strike; to hit the mark (Form IV)", "(payına) düşmek; isabet etmek; çarpmak (if'âl)"),
              "ajaba": ("to answer (someone who calls)", "(çağırana) cevap vermek, icabet etmek")}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 3, TITLES[0],
    {"ar": "سُؤَالٌ لِلْخَلِيفَةِ عَلَى الْمِنْبَرِ", "en": "A question put to the caliph on his pulpit", "tr": "Minberdeki halifeye bir soru"},
    "uyun", ("الْجُزْءُ ١، ص ١١٨ (صَفْحَةُ الشَّامِلَةِ ١١٣)", "vol. 1, p. 118 (Shamela p. 113)", "c. 1, s. 118 (Şâmile s. 113)"),
    ("خَبَرٌ وَاحِدٌ تَامٌّ مِنْ «قَالَ الْعُتْبِيُّ» إِلَى «فَقُلْ نَسْمَعْ»", "one whole report, from «قال العتبي» to «فقل نسمع»", "«قال العتبي»den «فقل نسمع»ya kadar tam bir haber"),
    corrections=[("سليمان", "سَلْمَانُ"), ("سليمان", "سَلْمَانُ")],
    witness=("«نَثْرُ الدُّرِّ» لِلْآبِيِّ ٢ / ٢٢، وَ«التَّذْكِرَةُ الْحَمْدُونِيَّةُ» ١ / ١٢٨، وَ«صِفَةُ الصَّفْوَةِ» لِابْنِ الْجَوْزِيِّ ١ / ٢٠٣، وَفِيهَا كُلِّهَا «سَلْمَانُ»، وَ«أَبُو عَبْدِ اللَّهِ» كُنْيَةُ سَلْمَانَ الْفَارِسِيِّ",
             "al-Ābī, Nathr al-durr 2:22, Ibn Ḥamdūn, al-Tadhkira 1:128 and Ibn al-Jawzī, Ṣifat al-ṣafwa 1:203 all have «سلمان», and «Abū ʿAbd Allāh» is the kunya of Salmān al-Fārisī; the passages are in research/sources/" + SLUG + "-witness.txt",
             "el-Âbî, Nesrü'd-dürr 2:22, İbn Hamdûn, et-Tezkire 1:128 ve İbnü'l-Cevzî, Sıfatü's-safve 1:203; hepsinde «سلمان»dır ve «Ebû Abdullah» Selmân-ı Fârisî'nin künyesidir; pasajlar research/sources/" + SLUG + "-witness.txt dosyasındadır"),
    kept=[("«نَشَدْتُكَ بِاللَّهِ» وَفِي الشَّاهِدَيْنِ «نَشَدْتُكَ اللَّهَ»", "«نشدتك بالله», where two witnesses have «نشدتك الله»", "«نشدتك بالله»; iki şâhitte «نشدتك الله»"),
          ("«هُوَ ثَوْبُكَ» بِلَا هَمْزَةِ اسْتِفْهَامٍ، وَفِي الشَّاهِدَيْنِ «أَهُوَ»", "«هو ثوبك» with no question hamza, where two witnesses have «أهو»", "«هو ثوبك», soru hemzesi olmadan; iki şâhitte «أهو»")],
    extra=("وَالْعُتْبِيُّ (ت ٢٢٨ هـ) يَذْكُرُ الْخَبَرَ بِلَا إِسْنَادٍ إِلَى عُمَرَ، فَهُوَ خَبَرُ أَدَبٍ لَا حَدِيثٌ. وَ«رَضِيَ اللَّهُ عَنْهُ» رَمْزٌ وَاحِدٌ فِي الشَّامِلَةِ كُتِبَ هُنَا بِأَلْفَاظِهِ. ",
           "THE REPORT: al-ʿUtbī (d. 228 AH) tells it with no chain back to ʿUmar (d. 23 AH); it is a report of the books of adab, not a ḥadīth, and the book gives no grading of it. «رضي الله عنه» is one sign in the e-text and is written out here in its words. ",
           "HABER: Utbî (ö. 228) onu Ömer'e (ö. 23) ulaşan bir isnad vermeden anlatır; edep kitaplarının bir haberidir, hadis değildir, kitap da bir derece vermez. «رضي الله عنه» elektronik metinde tek işarettir, burada kelimeleriyle yazılmıştır. "),
    hoca=[("the report has no chain: is it to be told of ʿUmar and Salmān as it stands? (al-Riyāḍ al-naḍira 2:389 has a like report with an unnamed man)", "haberin isnadı yoktur: Ömer ve Selmân hakkında bu hâliyle anlatılabilir mi? (er-Riyâzü'n-nadıra 2:389'da benzer haber, adı verilmeyen bir adamladır)"),
          ("s1 «بعث إلى عمر» read as a passive, «بُعِثَ إِلَى عُمَرَ», its deputy doer «بِحُلَلٍ»; the print is unvowelled", "s1 «بعث إلى عمر» meçhul okundu: «بُعِثَ إِلَى عُمَرَ», nâib-i fâili «بِحُلَلٍ»; baskı harekesizdir"),
          ("s6 «ثَوْبًا ثَوْبًا» taken as a ḥāl («a garment to each») with an emphasis, not as object and emphasis", "s6 «ثَوْبًا ثَوْبًا» hâl («birer birer») ve te'kîd alındı, mef'ûl ve te'kîd değil"),
          ("s10 «هُوَ» taken as the separating pronoun; it can also be a second mubtadaʾ", "s10 «هُوَ» fasl zamiri alındı; ikinci mübtedâ da olabilir"),
          ("s11 «نَسْمَعْ» in jazm as the answer of «قُلْ»; «نَسْمَعُ» in raf' is also possible, the print is unvowelled", "s11 «نَسْمَعْ» «قُلْ»ün cevabı olarak meczûm; merfû «نَسْمَعُ» da mümkündür, baskı harekesizdir")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE, V_NEW=V_NEW, CORR=[("سليمان", "سَلْمَانُ"), ("سليمان", "سَلْمَانُ")])
