"""Author content/samples/tabaqat-shurayh-wa-faras-umar — «فَرَسُ عُمَرَ», the shelf «مِنَ الطَّبَقَاتِ الْكُبْرَى» (v371-A).

RECEIVED TEXT: Ibn Saʿd, al-Ṭabaqāt al-kubrā (ed. ʿAṭā; Shamela 1686), the Successors, Shurayḥ's entry, vol. 6 p. 183 (Shamela p. 2115): al-Shaʿbī's
khabar whole, isnād included — «قال: أخبرنا جرير بن عبد الحميد» … «وإنه لأول يوم عرفة فيه.». Imported verbatim in v371-I.
The exact passage: research/sources/tabaqat-shurayh-wa-faras-umar-src.txt. No correction. Every vowel is ours. The e-text's last-but-one word
«عرفة» (the sense wants «عَرَفَهُ») is kept with its letters and left UNVOWELLED, for the hoca.
Run: python3 tools/authoring/author_tabaqat_shurayh_wa_faras_umar.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from imports371_common import *

SLUG = "tabaqat-shurayh-wa-faras-umar"
ISNAD_V = H("بِـ«أَخْبَرَنَا»", "«told us»", "«ahberanâ»ya")
UM = ("عُمَرَ", "ʿUmar", "Ömer")
SH = ("الشَّعْبِيِّ", "al-Shaʿbī", "Şa'bî")
SR = ("شُرَيْحٍ", "Shurayḥ", "Şüreyh")
RJ = ("الرَّجُلِ", "the man, the seller", "adam, satıcı")
FR = ("الْفَرَسِ", "the horse", "at")
TITLES = [{"ar": "فَرَسُ عُمَرَ", "en": "ʿUmar's horse", "tr": "Ömer'in atı"}]
S1 = [
 SEN(1, "He said: Jarīr ibn ʿAbd al-Ḥamīd told us, from Abū Isḥāq — he means al-Shaybānī — from al-Shaʿbī, who said:",
     "Dedi ki: Bize Cerîr b. Abdülhamîd, Ebû İshâk'tan — Şeybânî'yi kastediyor — o da Şa'bî'den haber verdi; o dedi ki:",
 [QALA_HID(IBN_SAD), ISNAD_AKHBARANA(), NAME("جَرِيرُ", "jarir", "fail", note=NT), BN("raf", ("جَرِيرُ", "Jarīr", "Cerîr")),
  NOUN("عَبْدِ", "abd", "mi", mudaf=True), NAME("الْحَمِيدِ", "hamid-al", "mi"),
  AN(hang=ISNAD_V), NOUN("أَبِي", "ab", "majr", sign="5", by="عَنْ", mudaf=True), NAME("إِسْحَاقَ", "ishaq", "mi", dipt="ujma", p=" —"),
  VERB("يَعْنِي", "ana-mean", "uy", g=["naqis-verbs", "jumla-mutarida"], hid="هُوَ", ref=("الرَّاوِي", "the transmitter", "râvi"),
       cl=(" — وَالْجُمْلَةُ مُعْتَرِضَةٌ تَفْسِيرِيَّةٌ لَا مَحَلَّ لَهَا مِنَ الْإِعْرَابِ", "; the clause is set in between to explain, with no seat", "; cümle açıklayıcı ara cümledir, mahalli yoktur")),
  NAME("الشَّيْبَانِيَّ", "shaybani-rawi", "maful", p=" —"),
  AN("عَنِ", ISNAD_V), NAME("الشَّعْبِيِّ", "shabi", "majr", by="عَنْ"), QALA_HID(SH)]),
 SEN(2, "ʿUmar ibn al-Khaṭṭāb bargained for a horse;",
     "Ömer b. el-Hattâb bir at için pazarlık etti;",
 [VERB("سَاوَمَ", "sawama", "m", form="form-iii-verbs", doer_after=True),
  NAME("عُمَرُ", "umar", "fail", dipt="adl"), BN("raf", ("عُمَرُ", "ʿUmar", "Ömer")), NAME("الْخَطَّابِ", "khattab", "mi"),
  NOUN("بِفَرَسٍ", "faras", "majr", pre=("bi",), note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«سَاوَمَ»", " — the phrase hangs on «bargained»", " — câr-mecrûr «sâveme»ye müteallik"), p="؛")]),
 SEN(3, "he rode it to try out its paces, and it was injured.",
     "onu denemek için bindi; at sakatlandı.",
 [VERB("فَرَكِبَهُ", "rakiba", "m", enc="هُ", encref=FR, hid="هُوَ", ref=UM, pre=("fa",)),
  tok("لِيَشُورَهُ", "shara", "verb", ["lam-taleel", "nawasib-wa-jawazim-al-mudari", "hollow-verbs", "thulathi-mujarrad-babs", "al-bariz-al-muttasil"],
      "اللَّامُ لِلتَّعْلِيلِ حَرْفُ جَرٍّ، وَيَشُورَ فِعْلٌ مُضَارِعٌ مَنْصُوبٌ بِأَنْ مُضْمَرَةٍ بَعْدَ اللَّامِ وَعَلَامَةُ نَصْبِهِ الْفَتْحَةُ، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ، يَعُودُ عَلَى الْفَرَسِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى عُمَرَ — وَالْمَصْدَرُ الْمُؤَوَّلُ مَجْرُورٌ بِاللَّامِ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«رَكِبَ». شَارَ الدَّابَّةَ يَشُورُهَا: رَكِبَهَا لِيَخْتَبِرَ جَرْيَهَا.",
      "The lam of purpose, a jarr letter; «to try it out» is in nasb by a hidden أَنْ after the lam, its sign the fatḥa; the attached pronoun (the horse) is its object; its doer is the hidden «he» (ʿUmar) — the maṣdar is in jarr by the lam and the phrase hangs on «rode». شَارَ الدَّابَّةَ: to ride a mount to test its running.",
      "Ta'lîl lâmı, cer harfi; «yeşûra» lâmdan sonra gizli «en» ile mansûb, alâmeti fetha; bitişik zamir (at) mef'ûlün bih; fâili gizli «hüve» (Ömer) — masdar lâm ile mecrûr, câr-mecrûr «rakibe»ye müteallik. شَارَ الدَّابَّةَ: hayvanı koşusunu denemek için binmek.",
      segments=[seg("لِ", "lam-taleel", "part"), seg("يَشُورَ", "shara", "verb"), seg("هُ", "pron-3ms", "pron")], punct="،"),
  VERB("فَعَطِبَ", "atiba", "m", hid="هُوَ", ref=FR, pre=("fa",), p=".")]),
 SEN(4, "He said to the man: Take your horse.",
     "Adama: Atını al, dedi.",
 [QALA_HID(UM, p=None, pre=("fa",)), NOUN("لِلرَّجُلِ", "rajul", "majr", pre=("li",), note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«قَالَ»", " — the phrase hangs on «said»", " — câr-mecrûr «kâle»ye müteallik"), p=":"),
  VERB("خُذْ", "akhadha", "amr", g=["mahmuz-verbs"], note=(" — وَحُذِفَتْ فَاؤُهُ (الْهَمْزَةُ) فِي الْأَمْرِ عَلَى غَيْرِ قِيَاسٍ", " — its first radical, the hamza, drops in the imperative against the rule", " — fâ'ül-fiili olan hemze emirde kıyas dışı düşer")),
  NOUN("فَرَسَكَ", "faras", "maful", enc="كَ", ref=RJ, p=".")]),
 SEN(5, "The man said: No.",
     "Adam: Hayır, dedi.",
 [QALA_AFTER(pre=("fa",)), NOUN("الرَّجُلُ", "rajul", "fail", p=":"),
  PART("لَا", "la-jawab", "حَرْفُ جَوَابٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا مَحَلَّ لَهُ مِنَ الْإِعْرَابِ — يَنُوبُ عَنْ جُمْلَةٍ مَحْذُوفَةٍ: لَا آخُذُهُ.",
       "لَا «no», the answer particle, with no seat — it stands for a clause left out: «I will not take it».", "«Lâ» cevap harfi, mahalli yoktur — mahzûf bir cümlenin yerini tutar: «onu almam».", ["la-nafiya"], p=".")]),
 SEN(6, "He said: Appoint an arbiter between me and you.",
     "Dedi ki: Benimle senin aranda bir hakem belirle.",
 [QALA_HID(UM), VERB("اجْعَلْ", "jaala", "amr"),
  NOUN("بَيْنِي", "bayna", "zarf", sign="ya", enc="ي", ref=UM, note=(" — ظَرْفُ مَكَانٍ مُتَعَلِّقٌ بِـ«اجْعَلْ»", " — an adverb of place hanging on «appoint»", " — «ic'al»e müteallik mekân zarfı")),
  NOUN("وَبَيْنَكَ", "bayna", "atf", "nasb", enc="كَ", ref=RJ, pre=("wa",)),
  NOUN("حَكَمًا", "hakam", "maful", p=".")]),
 SEN(7, "The man said: Shurayḥ.",
     "Adam: Şüreyh, dedi.",
 [QALA_AFTER(), NOUN("الرَّجُلُ", "rajul", "fail", p=":"),
  NAME("شُرَيْحٌ", "shurayh", "khmh", note=(" — تَقْدِيرُهُ: الْحَكَمُ شُرَيْحٌ", " — understood: «the arbiter is Shurayḥ»", " — takdiri: «hakem Şüreyh'tir»"), p=".")]),
 SEN(8, "So the two took their case to him,",
     "İkisi davalarını ona götürdüler;",
 [VERB("فَتَحَاكَمَا", "tahakama", "mA", form="form-vi-verbs", pre=("fa",)),
  PRON_J("إِلَيْهِ", "ila", "هِ", H("بِـ«تَحَاكَمَا»", "«took their case»", "«tehâkemâ»ya"), ref=SR, p="،")]),
 SEN(9, "and Shurayḥ said: O Commander of the Faithful, keep what you bought, or return it as you took it.",
     "Şüreyh dedi ki: Ey mü'minlerin emîri, satın aldığını al, ya da aldığın gibi geri ver.",
 [QALA_AFTER(pre=("fa",)), NAME("شُرَيْحٌ", "shurayh", "fail", p=":"), YA(),
  *AMIR_MUMININ("munada", note=(" — مُنَادًى مُضَافٌ", " — a called noun that is annexed", " — muzâf münâdâ"), p="،"),
  VERB("حُزْ", "haza", "amr", g=["hollow-verbs"], note=(" — وَحُذِفَتْ عَيْنُهُ (الْوَاوُ) لِالْتِقَاءِ السَّاكِنَيْنِ", " — its middle radical (the waw) drops where two quiescent letters meet", " — ayn'ül-fiili (vâv) iki sâkin karşılaştığı için düştü")),
  PART("مَا", "ma-mawsula", "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«حُزْ».", "A relative noun «what», built on sukūn, in the seat of nasb as the object of «keep».",
       "İsm-i mevsûl «mâ», sükûn üzere mebnî, «huz»un mef'ûlü olarak mahallen mansûb.", ["ism-mawsul", "maful-bihi"], pos="pron"),
  VERB("ابْتَعْتَ", "ibtaa", "mta", form="form-viii-verbs", g=["hollow-verbs"],
       cl=(SILA_[0] + "، وَالْعَائِدُ مَحْذُوفٌ: ابْتَعْتَهُ", SILA_[1] + "; the pronoun returning to it is left out («you bought it»)", SILA_[2] + "; âid mahzûf: «onu satın aldın»")),
  PART("أَوْ", "aw", "حَرْفُ عَطْفٍ لِلتَّخْيِيرِ مَبْنِيٌّ عَلَى السُّكُونِ.", "أَوْ «or», a conjunction giving the choice.", "«Ev» muhayyerlik bildiren atıf harfi.", ["atf-nasaq"], pos="conj"),
  tok("رُدَّ", "radda", "verb", ["doubled-verbs", "imperative-amr", "atf-nasaq", "thulathi-mujarrad-babs"],
      "فِعْلُ أَمْرٍ مَبْنِيٌّ عَلَى السُّكُونِ الْمُقَدَّرِ، حُرِّكَ آخِرُهُ بِالْفَتْحِ لِلْخِفَّةِ لِأَنَّهُ مُضَاعَفٌ أُدْغِمَ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ وُجُوبًا تَقْدِيرُهُ: أَنْتَ، وَالْمَفْعُولُ مَحْذُوفٌ: رُدَّهُ — وَالْجُمْلَةُ مَعْطُوفَةٌ عَلَى جُمْلَةِ «حُزْ».",
      "An imperative built on a sukūn understood, its last letter moved with fatḥa for lightness, since a doubled verb's letters are merged; its doer is the hidden «you»; its object is left out («return it») — the clause is conjoined to «keep».",
      "Takdîrî sükûn üzere mebnî emir; muzâaf olup idgâm edildiği için sonu hafiflik için fetha ile harekelendi; fâili vücûben gizli «ente»; mef'ûlü mahzûf: «onu geri ver» — cümle «huz» cümlesine ma'tûftur."),
  tok("كَمَا", "ka", "prep", ["huruf-jarr", "an-masdariyya"],
      "الْكَافُ حَرْفُ جَرٍّ لِلتَّشْبِيهِ، وَمَا حَرْفٌ مَصْدَرِيٌّ — وَالْمَصْدَرُ الْمُؤَوَّلُ (أَخْذِكَ) مَجْرُورٌ بِالْكَافِ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِمَحْذُوفٍ حَالٍ مِنَ الْمَفْعُولِ الْمَحْذُوفِ: رُدَّهُ مِثْلَ أَخْذِكَ إِيَّاهُ.",
      "The kāf «as» is a jarr letter; مَا makes a maṣdar — «your taking» is in jarr by the kāf, and the phrase hangs on an omitted ḥāl of the unspoken object: «return it as it was when you took it».",
      "Kâf teşbih için cer harfi; «mâ» masdar harfi — masdar (alışın) kâf ile mecrûr; câr-mecrûr mahzûf mef'ûlden mahzûf bir hâle müteallik: «onu aldığın gibi geri ver».",
      segments=[seg("كَ", "ka", "prep"), seg("مَا", "ma-masdariyya", "part")]),
  VERB("أَخَذْتَ", "akhadha", "mta", g=["mahmuz-verbs"], cl=(" — وَالْجُمْلَةُ صِلَةُ «مَا» الْمَصْدَرِيَّةِ لَا مَحَلَّ لَهَا", "; the clause is the ṣila of the maṣdar-making مَا, with no seat", "; cümle masdar «mâ»sının sılasıdır, mahalli yoktur"), p=".")]),
 SEN(10, "ʿUmar said: And is judging anything but this?",
     "Ömer dedi ki: Kadılık bundan başka bir şey mi?",
 [QALA_AFTER(pre=("fa",)), NAME("عُمَرُ", "umar", "fail", dipt="adl", p=":"),
  PART("وَهَلِ", "hal-istifham", "الْوَاوُ اسْتِئْنَافِيَّةٌ، وَهَلْ حَرْفُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ، وَحُرِّكَ بِالْكَسْرِ لِالْتِقَاءِ السَّاكِنَيْنِ — وَالِاسْتِفْهَامُ بِمَعْنَى النَّفْيِ، وَلِذٰلِكَ جَاءَ بَعْدَهُ «إِلَّا».",
       "The waw resumes; هَلْ asks a question, voweled with kasra before the following sukūn — the question means denial, so «except» follows it.",
       "Vâv isti'nâf içindir; «hel» soru harfi, iki sâkin karşılaştığı için kesre ile harekelendi — soru nefy anlamındadır, bu yüzden ardından «illâ» gelir.", ["al-istifham", "khuruj-al-istifham"], pre=("wa",)),
  NOUN("الْقَضَاءُ", "qada", "mubt"),
  PART("إِلَّا", "illa", "حَرْفُ حَصْرٍ لَا عَمَلَ لَهُ — وَالِاسْتِثْنَاءُ مُفَرَّغٌ.", "A particle of restriction governing nothing — the exception is emptied (what follows fills the khabar's seat).",
       "Hasr harfi, ameli yoktur — istisna müferrağdır.", ["istithna-mufarragh"]),
  PART("هٰكَذَا", "hakadha", "الْهَاءُ لِلتَّنْبِيهِ، وَالْكَافُ حَرْفُ جَرٍّ لِلتَّشْبِيهِ، وَذَا اسْمُ إِشَارَةٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ — وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِمَحْذُوفٍ خَبَرٍ.",
       "«like this» — the hāʾ calls attention, the kāf of likeness is a jarr letter and ذَا a demonstrative in the seat of jarr — the phrase hangs on an omitted khabar.",
       "«böyle» — hâ tenbîh, kâf teşbih için cer harfi, «zâ» işaret ismi, mahallen mecrûr — câr-mecrûr mahzûf habere müteallik.", ["asma-al-ishara", "huruf-jarr"], pos="pron", p="؟")]),
 SEN(11, "Go to Kufa.",
     "Kûfe'ye git.",
 [VERB("سِرْ", "sara-travel", "amr", g=["hollow-verbs"], note=(" — وَحُذِفَتْ عَيْنُهُ (الْيَاءُ) لِالْتِقَاءِ السَّاكِنَيْنِ", " — its middle radical (the ya) drops where two quiescent letters meet", " — ayn'ül-fiili (yâ) iki sâkin karşılaştığı için düştü")),
  PREPT("إِلَى", "ila", H("بِـ«سِرْ»", "«go»", "«sir»e")), NAME("الْكُوفَةِ", "kufa", "majr", p=".")]),
 SEN(12, "And he sent him as judge over it.",
     "Ve onu oraya kadı olarak gönderdi.",
 [VERB("فَبَعَثَهُ", "baatha", "m", enc="هُ", encref=SR, hid="هُوَ", ref=UM, pre=("fa",)),
  NOUN("قَاضِيًا", "qadi", "hal", sign="manq", g=["ism-fail", "ism-maqsur-manqus"], note=(" — اسْمُ فَاعِلٍ مَنْقُوصٌ ظَهَرَتِ الْفَتْحَةُ عَلَى يَائِهِ لِخِفَّتِهَا", " — a manqūṣ active participle: the fatḥa shows on its ya, being light", " — menkûs ism-i fâil: fetha hafif olduğu için yâsında görünür")),
  PRON_J("عَلَيْهَا", "ala", "هَا", H("بِـ«قَاضِيًا»", "«judge»", "«kâdıyen»e"), ref=("الْكُوفَةِ", "Kufa", "Kûfe"), p=".")]),
 SEN(13, "He said: And that was the first day he knew him (as the e-text has it: «عرفة»).",
     "Dedi ki: O gün, onu tanıdığı ilk gündü (e-metin: «عرفة»).",
 [QALA_HID(SH),
  PART("وَإِنَّهُ", "inna", "الْوَاوُ اسْتِئْنَافِيَّةٌ، وَإِنَّ حَرْفُ تَوْكِيدٍ وَنَصْبٍ، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ نَصْبٍ اسْمُ إِنَّ، يَعُودُ عَلَى ذٰلِكَ الْيَوْمِ.",
       "The waw resumes; إِنَّ «indeed» puts its noun in nasb; the attached «it» (that day) is its noun, in the seat of nasb.",
       "Vâv isti'nâf içindir; «inne» te'kîd ve nasb harfi; bitişik zamir (o gün) ismi, mahallen mansûb.", ["inna-wa-akhawatuha", "al-bariz-al-muttasil"], pre=("wa",), enc="هُ"),
  NOUN("لَأَوَّلُ", "awwal", "khinna", mudaf=True, pre=("la-muz",)),
  NOUN("يَوْمٍ", "yawm", "mi"),
  tok("عرفة", "arafa", "verb", ["thulathi-mujarrad-babs"],
      "كَذَا فِي النَّصِّ الْإِلِكْتُرُونِيِّ «عرفة» بِالتَّاءِ الْمَرْبُوطَةِ، فَتُرِكَ بِحُرُوفِهِ بِلَا ضَبْطٍ؛ وَالْمَعْنَى يَقْتَضِي «عَرَفَهُ»: فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ يَعُودُ عَلَى شُرَيْحٍ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى عُمَرَ — وَالْجُمْلَةُ فِي مَحَلِّ جَرٍّ نَعْتٌ لِـ«يَوْمٍ».",
      "So the e-text writes it, «عرفة» with the tāʾ marbūṭa: the word keeps its letters and is left unvowelled. The sense wants «عَرَفَهُ» «he knew him»: a past verb built on fatḥa, the attached pronoun (Shurayḥ) its object, its doer the hidden «he» (ʿUmar) — the clause describes «day», in the seat of jarr.",
      "E-metin böyle yazar: tâ-i merbûta ile «عرفة»; kelime harfleriyle bırakıldı, harekelenmedi. Mânâ «عَرَفَهُ» «onu tanıdı» ister: fetha üzere mebnî mâzî, bitişik zamir (Şüreyh) mef'ûlün bih, fâili gizli «hüve» (Ömer) — cümle «yevm»in na'tı, mahallen mecrûr."),
  PRON_J("فِيهِ", "fi", "هِ", H("بِـ«عرفة» (عَرَفَهُ)", "«knew him»", "«arefehû»ya"), ref=("الْيَوْمِ", "the day", "gün"), p=".")]),
]
CHAPS = [S1]
NEW_GLOSS = {
 "hamid-al": NP("الْحَمِيد", "al-Ḥamīd — «the Praiseworthy», a name of God; here in the name ʿAbd al-Ḥamīd", "el-Hamîd — «övülmeye lâyık», Allah'ın ismi; burada Abdülhamîd adında"),
 "shurayh": NP("شُرَيْح", "Shurayḥ (ibn al-Ḥārith al-Kindī), the judge of Kufa from ʿUmar's time", "Şüreyh (b. el-Hâris el-Kindî), Hz. Ömer'den beri Kûfe kadısı", level=3),
 "sawama": NV("سَاوَمَ", "س و م", "III", "to bargain with someone over a price (سَاوَمَ بِالسِّلْعَةِ)", "(bir mal için) pazarlık etmek"),
 "shara": NV("شَارَ", "ش و ر", "I", "to try out a mount by riding it (شَارَ الدَّابَّةَ يَشُورُهَا)", "(hayvanı) binip denemek", level=5),
 "atiba": NV("عَطِبَ", "ع ط ب", "I", "to be injured, to break down, to perish", "sakatlanmak, helâk olmak", level=5),
 "tahakama": NV("تَحَاكَمَ", "ح ك م", "VI", "to take a dispute together to an arbiter (تَحَاكَمَا إِلَيْهِ)", "davayı birlikte hakeme götürmek"),
 "haza": NV("حَازَ", "ح و ز", "I", "to take into one's possession, to keep", "mülküne geçirmek, elde tutmak", level=5),
 "ibtaa": NV("ابْتَاعَ", "ب ي ع", "VIII", "to buy", "satın almak"),
}
V_NEW = {
 "shara": SG.hollow1("nasara", "أَجْوَفُ وَاوِيٌّ", "شَار", "شُر", "شُور", "شُر", "شُور", "شُر", "شَوْر", "شَائِر", "مَشُور", "شِيرَ", "يُشَارُ",
                     "أَجْوَفُ وَاوِيٌّ مِنْ بَابِ نَصَرَ: شَارَ الدَّابَّةَ يَشُورُهَا شَوْرًا: رَكِبَهَا لِيَخْتَبِرَ جَرْيَهَا."),
 "haza": SG.hollow1("nasara", "أَجْوَفُ وَاوِيٌّ", "حَاز", "حُز", "حُوز", "حُز", "حُوز", "حُز", "حَوْز", "حَائِز", "مَحُوز", "حِيزَ", "يُحَازُ",
                    "أَجْوَفُ وَاوِيٌّ مِنْ بَابِ نَصَرَ: حَازَ الشَّيْءَ يَحُوزُهُ حَوْزًا: ضَمَّهُ إِلَيْهِ وَمَلَكَهُ."),
 "atiba": SG.sound1("samia", "عَطِب", "عْطَب", "اِعْطَب", "عَطَب", "عَطِب", note="لَازِمٌ مِنْ بَابِ سَمِعَ: عَطِبَ يَعْطَبُ عَطَبًا: هَلَكَ أَوْ أَصَابَهُ مَا يُفْسِدُهُ."),
 "sawama": SG.derived(SG.B3, SG.W3, "ُ", "سَاوَم", "سَاوِم", "سَاوِم", "مُسَاوَمَة", "مُسَاوِم", "مُسَاوَم", "سُووِمَ", "يُسَاوَمُ",
                      "سَاوَمَهُ بِالسِّلْعَةِ يُسَاوِمُهُ مُسَاوَمَةً: فَاوَضَهُ عَلَى ثَمَنِهَا."),
 "tahakama": SG.derived(SG.B6, SG.W6, "َ", "تَحَاكَم", "تَحَاكَم", "تَحَاكَم", "تَحَاكُم", "مُتَحَاكِم", None, None, None,
                        "لَازِمٌ: تَحَاكَمَ الْخَصْمَانِ إِلَى الْحَاكِمِ يَتَحَاكَمَانِ تَحَاكُمًا: رَفَعَا أَمْرَهُمَا إِلَيْهِ."),
 "ibtaa": SG.derived_hollow(SG.B8, SG.W8, "َ", "اِبْتَاع", "اِبْتَع", "بْتَاع", "بْتَع", "اِبْتَاع", "اِبْتَع", "اِبْتِيَاع", "مُبْتَاع", "مُبْتَاع", "اُبْتِيعَ", "يُبْتَاعُ",
                            "أَجْوَفُ يَائِيٌّ مِنْ بَابِ الِافْتِعَالِ: ابْتَاعَ الشَّيْءَ يَبْتَاعُهُ ابْتِيَاعًا: اشْتَرَاهُ."),
}
GLOSS_HERE = {"jarir": ("Jarīr — here Jarīr ibn ʿAbd al-Ḥamīd al-Ḍabbī, the Kūfan master of ḥadīth", "Cerîr — burada Kûfeli hadis hâfızı Cerîr b. Abdülhamîd ed-Dabbî"),
              "shaybani-rawi": ("al-Shaybānī — here Abū Isḥāq Sulaymān ibn Abī Sulaymān al-Shaybānī, the Kūfan Successor", "Şeybânî — burada Kûfeli tâbiî Ebû İshâk Süleyman b. Ebî Süleyman eş-Şeybânî")}
HOCA = [("«عرفة» — so the e-text writes the last-but-one word, with the tāʾ marbūṭa; the sense wants «عَرَفَهُ» («the first day he knew him»); kept with its letters, unvowelled, no correction without a witness",
         "«عرفة» — e-metin sondan ikinci kelimeyi tâ-i merbûta ile böyle yazar; mânâ «عَرَفَهُ» («onu tanıdığı ilk gün») ister; harfleriyle, harekesiz bırakıldı; şâhit olmadan düzeltilmedi"),
        ("«كَمَا أَخَذْتَ» hung on an omitted ḥāl of the unspoken object («return it as it was when you took it»); the naʿt of an omitted maṣdar is the other reading",
         "«kemâ ehazte» mahzûf mef'ûlden hâle bağlandı; mahzûf masdarın na'tı da olabilir"),
        ("«شُرَيْحٌ» (the man's answer) parsed as the khabar of an omitted mubtadaʾ («the arbiter is Shurayḥ»)", "«Şüreyhun» (adamın cevabı) mahzûf mübtedânın haberi olarak i'râb edildi"),
        ("the e-text's full stops around «يعني الشيباني» are set as dashes (a parenthesis), and its «قال وإنه» given a colon", "e-metnin «يعني الشيباني» etrafındaki noktaları çizgi (ara söz) yapıldı; «قال وإنه»ye iki nokta konuldu")]
MANIFEST = manifest_tabaqat(SLUG, 3, {"ar": "فَرَسُ عُمَرَ", "en": "ʿUmar's Horse", "tr": "Ömer'in Atı"},
  {"ar": "عُمَرُ يَتَحَاكَمُ إِلَى شُرَيْحٍ", "en": "ʿUmar takes his case to Shurayḥ", "tr": "Ömer davasını Şüreyh'e götürür"}, "tabiun",
  "Shurayḥ's entry, vol. 6, printed p. 183 (Shamela p. 2115)", "Şüreyh maddesi, cilt 6, matbû s. 183 (Şâmile s. 2115)", "تَرْجَمَةُ شُرَيْحٍ، الْجُزْءُ ٦، ص ١٨٣ (الشَّامِلَةُ ص ٢١١٥)",
  "al-Shaʿbī's khabar whole, from «قال: أخبرنا جرير بن عبد الحميد» to «وإنه لأول يوم عرفة فيه.»", "Şa'bî'nin haberinin tamamı, «قال: أخبرنا جرير بن عبد الحميد»den «وإنه لأول يوم عرفة فيه.»a kadar",
  "خَبَرُ الشَّعْبِيِّ كُلُّهُ، مِنْ «قَالَ: أَخْبَرَنَا جَرِيرُ بْنُ عَبْدِ الْحَمِيدِ» إِلَى آخِرِهِ",
  kept=[("«عرفة» بِالتَّاءِ الْمَرْبُوطَةِ كَمَا فِي النَّصِّ الْإِلِكْتُرُونِيِّ، بِلَا ضَبْطٍ", "«عرفة» with the tāʾ marbūṭa as the e-text has it, unvowelled (the sense wants «عَرَفَهُ»)", "e-metindeki gibi tâ-i merbûta ile «عرفة», harekesiz (mânâ «عَرَفَهُ» ister)")],
  hoca=HOCA)
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW_GLOSS, MANIFEST, GLOSS_HERE, V_NEW=V_NEW)
