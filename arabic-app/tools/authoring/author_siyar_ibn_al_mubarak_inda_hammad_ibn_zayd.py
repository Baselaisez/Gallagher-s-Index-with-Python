"""Author content/samples/siyar-ibn-al-mubarak-inda-hammad-ibn-zayd — «هُوَ الَّذِي يُخَاطِبُكَ», on the shelf «الْأَخْبَار وَالتَّرَاجِم» (v371-A, batch 2).

RECEIVED TEXT, VERBATIM: al-Dhahabī, Siyar aʿlām al-nubalāʾ (the Risāla edition as Shamela 10906 carries it), the entry on ʿAbd Allāh ibn
al-Mubārak (no. 112), vol. 8 pp. 382–383: ONE contiguous run of al-Dhahabī's lines — Aḥmad ibn Sinān's report (Ibn al-Mubārak unknown to Ḥammād
ibn Zayd) and Ismāʿīl al-Khuṭabī's (he will not teach in Ḥammād's presence), «قَالَ أَحْمَدُ بنُ سِنَانٍ القَطَّانُ» … «إِلاَّ عَنْ حَمَّادٍ». Imported
verbatim in v371-I. The print's vowels are kept — three of them against the usual reading, KEPT and remarked on: «مَنْ أَيْنَ» and «مَنْ أَهْلِ»
(fatḥa on the mīm of the jarr letter) and «تُحِدِّثُهُم» (kasra on the ḥāʾ).
Run: python3 tools/authoring/author_siyar_ibn_al_mubarak_inda_hammad_ibn_zayd.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from imports371_common import *

SLUG = "siyar-ibn-al-mubarak-inda-hammad-ibn-zayd"
IM = ("ابْنِ الْمُبَارَكِ", "Ibn al-Mubārak", "İbnü'l-Mübârek")
HZ = ("حَمَّادِ بْنِ زَيْدٍ", "Ḥammād ibn Zayd", "Hammâd b. Zeyd")
AS = ("أَصْحَابِ الْحَدِيثِ", "the ḥadīth students", "hadis talebeleri")
MAN_PRINT = (" — كَذَا ضُبِطَتْ فِي الطَّبْعَةِ بِفَتْحِ الْمِيمِ، فَأُبْقِيَتْ كَمَا طُبِعَتْ؛ وَالْمُرَادُ «مِنْ» حَرْفُ الْجَرِّ",
             " — so the print vowels it, with fatḥa on the mīm, and it is kept as printed; the word meant is the jarr letter «min»",
             " — baskı mîmi fetha ile harekeler, öyle bırakıldı; kastedilen cer harfi «min»dir")
def MIN_P(hang, p=None):
    return PART("مَنْ", "min", "حَرْفُ جَرٍّ" + MAN_PRINT[0] + "، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ " + hang[0] + ".", "A jarr letter «from»" + MAN_PRINT[1] + "; the phrase hangs on " + hang[1] + ".",
                "Cer harfi «-den»" + MAN_PRINT[2] + "; câr-mecrûr " + hang[2] + " müteallik.", ["huruf-jarr"], pos="prep", p=p)
TITLES = [{"ar": "هُوَ الَّذِي يُخَاطِبُكَ", "en": "He is the one speaking to you", "tr": "Seninle konuşan odur"}]
S1 = [
 SEN(1, "Aḥmad ibn Sinān al-Qaṭṭān said: I was told that Ibn al-Mubārak came to Ḥammād ibn Zayd;",
     "Ahmed b. Sinân el-Kattân dedi ki: Bana ulaştı ki İbnü'l-Mübârek, Hammâd b. Zeyd'in yanına geldi;",
 [QALA_AFTER(), NAME("أَحْمَدُ", "ahmad", "fail", note=NT), BN("raf", ("أَحْمَدُ", "Aḥmad", "Ahmed")), NAME("سِنَانٍ", "sinan-name", "mi"),
  NOUN("الْقَطَّانُ", "qattan", "naat", "raf", of=("أَحْمَدُ", "Aḥmad", "Ahmed"), note=(" — لَقَبٌ بِالصَّنْعَةِ: بَائِعُ الْقُطْنِ", " — a by-name from the trade: the cotton-seller", " — meslek lakabı: pamukçu"), p=":"),
  tok("بَلَغَنِي", "balagha", "verb", ["thulathi-mujarrad-babs", "ya-al-mutakallim", "al-bariz-al-muttasil", "maful-bihi"],
      "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالنُّونُ لِلْوِقَايَةِ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ، وَالْفَاعِلُ الْمَصْدَرُ الْمُؤَوَّلُ مِنْ «أَنَّ» وَمَا بَعْدَهَا — وَالْجُمْلَةُ مَقُولُ الْقَوْلِ.",
      "A past verb built on fatḥa; the nūn guards it and the ya («me») is its object; its doer is the maṣdar made by «that» and what follows — the clause is what is said.",
      "Fetha üzere mebnî mâzî; nûn vikâye içindir, yâ (bana) mef'ûlün bih; fâili «enne» ve sonrasından oluşan masdardır — cümle mekūlü'l-kavl.",
      segments=[seg("بَلَغَ", "balagha", "verb"), seg("نِي", "pron-1s", "pron")]),
  PART("أَنَّ", "anna", "حَرْفُ تَوْكِيدٍ وَنَصْبٍ مُشَبَّهٌ بِالْفِعْلِ — وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ رَفْعٍ فَاعِلُ «بَلَغَ».", "أَنَّ «that», which puts its noun in nasb — the maṣdar it makes is the doer of «reached», in the seat of raf'.",
       "«Enne» te'kîd ve nasb harfi — oluşan masdar «belağa»nın fâili, mahallen merfû.", ["inna-wa-akhawatuha"]),
  NOUN("ابْنَ", "ibn", "isminna-anna", mudaf=True), NAME("الْمُبَارَكِ", "mubarak-name", "mi"),
  VERB("أَتَى", "ata", "ma", g=["mahmuz-verbs", "naqis-verbs"], hid="هُوَ", ref=IM, cl=KH_ANNA),
  NAME("حَمَّادَ", "hammad-name", "maful", note=NT), BN("nasb", ("حَمَّادَ", "Ḥammād", "Hammâd")), NAME("زَيْدٍ", "zayd", "mi", p="؛")]),
 SEN(2, "he looked at him, and his bearing pleased him, and he said: Where are you from?",
     "Hammâd ona baktı, duruşu hoşuna gitti ve: Nerelisin? dedi.",
 [VERB("فَنَظَرَ", "nazara", "m", hid="هُوَ", ref=HZ, pre=("fa",)),
  PRON_J("إِلَيْهِ", "ila", "هِ", H("بِـ«نَظَرَ»", "«looked»", "«nazara»ya"), ref=IM, p="،"),
  VERB("فَأَعْجَبَهُ", "ajaba-please", "m", form="form-iv-verbs", enc="هُ", encref=HZ, doer_after=True, pre=("fa",)),
  NOUN("سَمْتُهُ", "samt-way", "fail", enc="هُ", ref=IM, note=(" — السَّمْتُ: هَيْئَةُ الرَّجُلِ وَوَقَارُهُ", " — samt: a man's bearing and gravity", " — semt: kişinin duruşu ve vakarı"), p="،"),
  QALA_HID(HZ, pre=("fa",)), MIN_P(H("بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ", "an omitted, fronted khabar", "öne alınmış mahzûf habere")),
  PART("أَيْنَ", "ayna", "اسْمُ اسْتِفْهَامٍ عَنِ الْمَكَانِ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ جَرٍّ بِـ«مِنْ».", "A question noun «where», built on fatḥa, in the seat of jarr after «from».", "Mekân soran soru ismi «eyne», fetha üzere mebnî, «min» ile mahallen mecrûr.", ["al-istifham"], pos="pron"),
  PART("أَنْتَ", "anta", "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ مُؤَخَّرٌ.", "«you», a detached pronoun built on fatḥa, the mubtadaʾ put after its khabar, in the seat of raf'.", "«Ente» munfasıl zamir, fetha üzere mebnî, mahallen merfû muahhar mübtedâ.", ["mubtada-khabar"], pos="pron", p="؟")]),
 SEN(3, "He said: Of the people of Khurāsān — of Marw.",
     "Dedi ki: Horasan halkındanım, Merv'den.",
 [QALA_HID(IM), MIN_P(H("بِمَحْذُوفٍ خَبَرٍ لِمُبْتَدَإٍ مَحْذُوفٍ: أَنَا مِنْ أَهْلِ خُرَاسَانَ", "an omitted khabar of an omitted mubtadaʾ: «I am of…»", "mahzûf mübtedânın mahzûf haberine: «ben … -denim»")),
  NOUN("أَهْلِ", "ahl", "majr", mudaf=True, by="مِنْ"), NAME("خُرَاسَانَ", "khurasan", "mi", dipt="nun", p="،"),
  PREPT("مِنْ", "min", H("بِمَا تَعَلَّقَ بِهِ الْأَوَّلُ — بَدَلٌ مِنْهُ", "the same as the first — a badal of it", "birincinin müteallikine — ondan bedel")),
  tok("مَرْوَ", "marw", "propn", ["huruf-jarr", "mamnu-min-sarf"], "اسْمٌ مَجْرُورٌ بِـ«مِنْ» وَعَلَامَةُ جَرِّهِ الْفَتْحَةُ نِيَابَةً عَنِ الْكَسْرَةِ، عَلَمٌ عَلَى بَلْدَةٍ أَعْجَمِيٌّ مُؤَنَّثٌ مَمْنُوعٌ مِنَ الصَّرْفِ؛ هٰكَذَا ضَبَطَتْهُ الطَّبْعَةُ.",
      "A noun in jarr after «from», the fatḥa standing for the kasra — a town's name, foreign and feminine, barred from tanwin; so the edition vowels it.",
      "«Min» ile mecrûr isim, kesre yerine fetha ile — yabancı ve müennes şehir adı, gayr-i munsarif; baskı böyle harekeler.", punct=".")]),
 SEN(4, "He said: Do you know a man called ʿAbd Allāh ibn al-Mubārak?",
     "Dedi ki: Abdullah b. el-Mübârek denen bir adamı tanır mısın?",
 [QALA_HID(HZ),
  VERB("تَعْرِفُ", "arafa", "u", hid="أَنْتَ", ref=IM, note=(" — وَالْكَلَامُ اسْتِفْهَامٌ حُذِفَتْ هَمْزَتُهُ: أَتَعْرِفُ؟", " — a question with its hamza left out: «do you know?»", " — hemzesi hazfedilmiş soru: «tanır mısın?»")),
  NOUN("رَجُلًا", "rajul", "maful"),
  VERB("يُقَالُ", "qala", "u", g=["hollow-verbs", "al-majhul-fil-kafiya"],
       note=(" — مَبْنِيٌّ لِلْمَجْهُولِ، وَنَائِبُ الْفَاعِلِ الْجُمْلَةُ الْمَحْكِيَّةُ بَعْدَهُ؛ وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ نَعْتٌ لِـ«رَجُلًا»", " — passive; its deputy doer is the clause quoted after it; the clause describes «a man», in the seat of nasb",
             " — meçhul; nâib-i fâili sonra hikâye edilen cümle; cümle «racülen»in na'tı, mahallen mansûb")),
  PRON_J("لَهُ", "li", "هُ", H("بِـ«يُقَالُ»", "«is called»", "«yukâlu»ya"), ref=("الرَّجُلِ", "the man", "adam"), p=":"),
  NOUN("عَبْدُ", "abd", "khmh", mudaf=True, note=(" — تَقْدِيرُهُ: هُوَ عَبْدُ اللهِ", " — understood: «he is ʿAbd Allāh»", " — takdiri: «o Abdullah'tır»")),
  ALLAH_MI(), BN("raf", ("عَبْدُ اللهِ", "ʿAbd Allāh", "Abdullah")), NAME("الْمُبَارَكِ", "mubarak-name", "mi", p="؟")]),
 SEN(5, "He said: Yes.", "Dedi ki: Evet.",
 [QALA_HID(IM), PART("نَعَمْ", "naam", "حَرْفُ جَوَابٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا مَحَلَّ لَهُ مِنَ الْإِعْرَابِ.", "نَعَمْ «yes», the particle of answer; it has no seat.", "«Neam» cevap harfi; mahalli yoktur.", [], p=".")]),
 SEN(6, "He said: How is he doing?", "Dedi ki: Ne yapıyor (nasıl)?",
 [QALA_HID(HZ), MA_Q(("مَفْعُولٌ بِهِ مُقَدَّمٌ لِـ«فَعَلَ»", "the fronted object of «did»", "«feale»nin öne alınmış mef'ûlü"), case="نَصْبٍ", case_en="nasb", case_tr="mansûb"),
  VERB("فَعَلَ", "faala", "m", hid="هُوَ", ref=IM, p="؟")]),
 SEN(7, "He said: He is the one speaking to you.", "Dedi ki: Seninle konuşan odur.",
 [QALA_HID(IM),
  PART("هُوَ", "huwa", "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ.", "«he», a detached pronoun built on fatḥa, the mubtadaʾ in the seat of raf'.", "«Hüve» munfasıl zamir, fetha üzere mebnî, mahallen merfû mübtedâ.", ["mubtada-khabar"], pos="pron"),
  PART("الَّذِي", "alladhi", "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ خَبَرٌ.", "A relative noun «the one who», built on sukūn, the khabar in the seat of raf'.", "İsm-i mevsûl «ellezî», sükûn üzere mebnî, mahallen merfû haber.", ["ism-mawsul", "mubtada-khabar"], pos="pron"),
  VERB("يُخَاطِبُكَ", "khataba", "u", form="form-iii-verbs", enc="كَ", encref=HZ, hid="هُوَ", ref=IM, cl=SILA_, p=".")]),
 SEN(8, "He said: So he greeted him and welcomed him.", "Dedi ki: Bunun üzerine ona selâm verdi ve ona hoş geldin dedi.",
 [QALA_HID(("أَحْمَدَ بْنِ سِنَانٍ", "Aḥmad ibn Sinān", "Ahmed b. Sinân")),
  VERB("فَسَلَّمَ", "sallama", "m", form="form-ii-verbs", hid="هُوَ", ref=HZ, pre=("fa",)),
  PRON_J("عَلَيْهِ", "ala", "هِ", H("بِـ«سَلَّمَ»", "«greeted»", "«selleme»ye"), ref=IM, p="،"),
  VERB("وَرَحَّبَ", "rahhaba", "m", form="form-ii-verbs", hid="هُوَ", ref=HZ, pre=("wa",)),
  PRON_J("بِهِ", "bi", "هِ", H("بِـ«رَحَّبَ»", "«welcomed»", "«rahhabe»ye"), ref=IM, p=".")]),
 SEN(9, "And Ismāʿīl al-Khuṭabī said: I was told of Ibn al-Mubārak that he was once present at Ḥammād ibn Zayd's,",
     "İsmâil el-Hutabî de dedi ki: İbnü'l-Mübârek hakkında bana ulaştı ki o, Hammâd b. Zeyd'in yanında bulundu;",
 [VERB("وَقَالَ", "qala", "m", g=["hollow-verbs"], doer_after=True, pre=("wa-isti",)), NAME("إِسْمَاعِيلُ", "ismail", "fail", dipt="ujma"),
  NOUN("الْخُطَبِيُّ", "khutabi", "naat", "raf", of=("إِسْمَاعِيلُ", "Ismāʿīl", "İsmâil"), note=(" — نِسْبَةٌ", " — a nisba", " — nisbe"), p=":"),
  tok("بَلَغَنِي", "balagha", "verb", ["thulathi-mujarrad-babs", "ya-al-mutakallim", "al-bariz-al-muttasil", "maful-bihi"],
      "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالنُّونُ لِلْوِقَايَةِ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ، وَالْفَاعِلُ الْمَصْدَرُ الْمُؤَوَّلُ مِنْ «أَنَّهُ حَضَرَ» — وَالْجُمْلَةُ مَقُولُ الْقَوْلِ.",
      "A past verb built on fatḥa; the nūn guards it and the ya («me») is its object; its doer is the maṣdar of «that he was present» — the clause is what is said.",
      "Fetha üzere mebnî mâzî; nûn vikâye içindir, yâ (bana) mef'ûlün bih; fâili «ennehû hadara»dan oluşan masdar — cümle mekūlü'l-kavl.",
      segments=[seg("بَلَغَ", "balagha", "verb"), seg("نِي", "pron-1s", "pron")]),
  AN("عَنِ", H("بِـ«بَلَغَ»", "«reached»", "«belağa»ya")), NOUN("ابْنِ", "ibn", "majr", by="عَنْ", mudaf=True), NAME("الْمُبَارَكِ", "mubarak-name", "mi", p=":"),
  PART("أَنَّهُ", "anna", "أَنَّ حَرْفُ تَوْكِيدٍ وَنَصْبٍ، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ نَصْبٍ اسْمُهَا، يَعُودُ عَلَى ابْنِ الْمُبَارَكِ — وَالْمَصْدَرُ الْمُؤَوَّلُ فَاعِلُ «بَلَغَ».",
       "أَنَّ «that», with the attached «he» (Ibn al-Mubārak) its noun in the seat of nasb — the maṣdar is the doer of «reached».", "«Enne»; bitişik zamir (İbnü'l-Mübârek) ismi, mahallen mansûb — masdar «belağa»nın fâili.", ["inna-wa-akhawatuha", "al-bariz-al-muttasil"], enc="هُ"),
  VERB("حَضَرَ", "hadara", "m", hid="هُوَ", ref=IM, cl=KH_ANNA),
  NOUN("عِنْدَ", "inda", "zarf", mudaf=True, note=(" — ظَرْفُ مَكَانٍ مُتَعَلِّقٌ بِـ«حَضَرَ»", " — an adverb of place hanging on «was present»", " — «hadara»ya müteallik mekân zarfı")),
  NAME("حَمَّادِ", "hammad-name", "mi", note=NT), BN("jarr", ("حَمَّادِ", "Ḥammād", "Hammâd")), NAME("زَيْدٍ", "zayd", "mi", p="،")]),
 SEN(10, "and the ḥadīth students said to Ḥammād: Ask Abū ʿAbd al-Raḥmān to relate to us.",
     "ve hadis talebeleri Hammâd'a: Ebû Abdurrahman'dan bize hadis anlatmasını iste, dediler.",
 [QALA_AFTER(pre=("fa",)), NOUN("أَصْحَابُ", "sahib", "fail", mudaf=True, note=(" — جَمْعُ صَاحِبٍ", " — plural of صَاحِب", " — sâhib'in çoğulu")), NOUN("الْحَدِيثِ", "hadith", "mi"),
  NAME("لِحَمَّادٍ", "hammad-name", "majr", pre=("li",), note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«قَالَ»", " — the phrase hangs on «said»", " — câr-mecrûr «kâle»ye müteallik"), p=":"),
  VERB("سَلْ", "saala", "amr", g=["mahmuz-verbs"], note=(" — مِنْ «سَأَلَ» حُذِفَتْ عَيْنُهُ الْهَمْزَةُ بَعْدَ نَقْلِ حَرَكَتِهَا، فَاسْتُغْنِيَ عَنْ هَمْزَةِ الْوَصْلِ", " — from سَأَلَ, its hamza dropped after its vowel moved back, so no connecting hamza is needed", " — «seele»den; hemzesi harekesi nakledildikten sonra düştü, vasıl hemzesine gerek kalmadı")),
  NOUN("أَبَا", "ab", "maful", sign="5", mudaf=True), NOUN("عَبْدِ", "abd", "mi", mudaf=True), NAME("الرَّحْمٰنِ", "rahman", "mi"),
  PART("أَنْ", "an-masdariyya", "حَرْفٌ مَصْدَرِيٌّ وَنَصْبٍ — وَالْمَصْدَرُ الْمُؤَوَّلُ مَفْعُولٌ بِهِ ثَانٍ لِـ«سَلْ».", "أَنْ, which makes a maṣdar and puts the verb in nasb — the maṣdar is the second object of «ask».", "«En» masdar ve nasb harfi — masdar «sel»in ikinci mef'ûlü.", ["an-masdariyya", "mafulayn"]),
  VERB("يُحَدِّثَنَا", "haddatha", "us", form="form-ii-verbs", enc="نَا", encref=AS, hid="هُوَ", ref=IM, p=".")]),
 SEN(11, "He said: O Abū ʿAbd al-Raḥmān! Will you relate to them? For they have asked me.",
     "Dedi ki: Ey Ebû Abdurrahman! Onlara hadis anlatır mısın? Çünkü benden istediler.",
 [QALA_HID(HZ, pre=("fa",)), YA(), NOUN("أَبَا", "ab", "munada", sign="5", mudaf=True), NOUN("عَبْدِ", "abd", "mi", mudaf=True), NAME("الرَّحْمٰنِ", "rahman", "mi", p="!"),
  VERB("تُحِدِّثُهُمْ", "haddatha", "u", form="form-ii-verbs", enc="هُمْ", encref=AS, hid="أَنْتَ", ref=IM,
       note=(" — كَذَا ضُبِطَتِ الْحَاءُ فِي الطَّبْعَةِ بِالْكَسْرِ فَأُبْقِيَتْ، وَالْوَجْهُ «تُحَدِّثُ» بِفَتْحِهَا؛ وَالْكَلَامُ اسْتِفْهَامٌ حُذِفَتْ هَمْزَتُهُ", " — the print gives the ḥāʾ a kasra and it is kept; the usual form is «tuḥaddith», with fatḥa; a question with its hamza left out",
             " — baskı hâya kesre verir, öyle bırakıldı; doğrusu fetha ile «tuhaddisu»; hemzesi hazfedilmiş soru"), p="،"),
  PART("فَإِنَّهُمْ", "inna", "الْفَاءُ لِلتَّعْلِيلِ، وَإِنَّ حَرْفُ تَوْكِيدٍ وَنَصْبٍ، وَهُمْ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ اسْمُ إِنَّ.", "The fa gives the reason; إِنَّ, with the attached «they» its noun in the seat of nasb.",
       "Fâ ta'lîl içindir; «inne», bitişik «hum» ismi, mahallen mansûb.", ["inna-wa-akhawatuha", "al-bariz-al-muttasil"], pre=("fa",), enc="هُمْ"),
  QAD(), tok("سَأَلُونِي", "saala", "verb", ["mahmuz-verbs", "thulathi-mujarrad-babs", "al-bariz-al-muttasil", "ya-al-mutakallim"],
      "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الضَّمِّ لِاتِّصَالِهِ بِوَاوِ الْجَمَاعَةِ، وَالْوَاوُ فَاعِلٌ، وَالنُّونُ لِلْوِقَايَةِ، وَالْيَاءُ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ إِنَّ.",
      "A past verb built on ḍamma because the waw of the group is attached; the waw is its doer, the nūn guards it, and the ya («me») is its object — the clause is inna's predicate.",
      "Cemaat vâvı bitiştiği için damme üzere mebnî mâzî; vâv fâil, nûn vikâye, yâ (beni) mef'ûlün bih — cümle inne'nin haberi.",
      segments=[seg("سَأَلُو", "saala", "verb"), seg("نِي", "pron-1s", "pron")], punct="؟")]),
 SEN(12, "He said: Glory be to God! O Abū Ismāʿīl, shall I relate while you are present?",
     "Dedi ki: Sübhânallah! Ey Ebû İsmâil, sen burada iken ben mi hadis anlatayım?",
 [QALA_HID(IM), NOUN("سُبْحَانَ", "subhan", "mm", mudaf=True, note=(" — لِفِعْلٍ مَحْذُوفٍ تَقْدِيرُهُ: أُسَبِّحُ، وَهُوَ لِلتَّعَجُّبِ هُنَا", " — of an omitted «I glorify»; here an exclamation of wonder", " — mahzûf «tesbih ederim»in; burada hayret için")), ALLAH_MI(p="!"),
  YA(), NOUN("أَبَا", "ab", "munada", sign="5", mudaf=True), NAME("إِسْمَاعِيلَ", "ismail", "mi", dipt="ujma", p="،"),
  VERB("أُحَدِّثُ", "haddatha", "u", form="form-ii-verbs", hid="أَنَا", ref=IM, note=(" — وَالْكَلَامُ اسْتِفْهَامُ إِنْكَارٍ حُذِفَتْ هَمْزَتُهُ: أَأُحَدِّثُ؟", " — a reproachful question with its hamza left out", " — hemzesi hazfedilmiş inkârî soru")),
  PART("وَأَنْتَ", "anta", "الْوَاوُ حَالِيَّةٌ، وَأَنْتَ ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ.", "The waw of the ḥāl; «you», a detached pronoun, the mubtadaʾ in the seat of raf'.", "Hâl vâvı; «ente» munfasıl zamir, mahallen merfû mübtedâ.", ["mubtada-khabar", "al-hal-jumla-wa-rabituha"], pre=("wa",), pos="pron"),
  NOUN("حَاضِرٌ", "hadir", "khabar", g=["ism-fail"], note=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ", " — the clause is a ḥāl, in the seat of nasb", " — cümle hâl, mahallen mansûb"), p=".")]),
 SEN(13, "He said: I adjure you — you shall do it.", "Dedi ki: Sana yemin veriyorum, mutlaka yapacaksın.",
 [QALA_HID(HZ, pre=("fa",)), VERB("أَقْسَمْتُ", "aqsama", "mtu", form="form-iv-verbs", note=(" — وَالْجُمْلَةُ جُمْلَةُ الْقَسَمِ", " — the sentence of the oath", " — kasem cümlesi")),
  PRON_J("عَلَيْكَ", "ala", "كَ", H("بِـ«أَقْسَمْتُ»", "«adjure»", "«aksemtu»ya"), ref=IM),
  SEGLEX(VERB("لَتَفْعَلَنَّ", "faala", "u", hid="أَنْتَ", ref=IM, pre=("la-q",),
       note=(" — اللَّامُ وَاقِعَةٌ فِي جَوَابِ الْقَسَمِ، وَهُوَ مَبْنِيٌّ عَلَى الْفَتْحِ لِاتِّصَالِهِ بِنُونِ التَّوْكِيدِ الثَّقِيلَةِ لَا مَرْفُوعٌ؛ وَالْجُمْلَةُ جَوَابُ الْقَسَمِ لَا مَحَلَّ لَهَا", " — the lam answers the oath; the verb is built on fatḥa before the heavy nūn of emphasis (not in raf'); the clause answers the oath, with no seat",
             " — lâm kasemin cevabındadır; fiil şeddeli te'kîd nûnu yüzünden fetha üzere mebnîdir (merfû değil); cümle kasemin cevabı, mahalli yoktur"), g=["nun-tawkid"], p="."), 0, "lam-qasam")]),
 SEN(14, "He said: Take it — Abū Ismāʿīl Ḥammād ibn Zayd told us … and he related not a letter but from Ḥammād.",
     "Dedi ki: Alın: Bize Ebû İsmâil Hammâd b. Zeyd anlattı … ve Hammâd'dan başkasından tek harf anlatmadı.",
 [QALA_HID(IM, pre=("fa",)), VERB("خُذُوا", "akhadha", "amrw", g=["mahmuz-verbs"], p="،"),
  ISNAD_HADDATHANA(), NOUN("أَبُو", "ab", "fail", sign="5", mudaf=True), NAME("إِسْمَاعِيلَ", "ismail", "mi", dipt="ujma"),
  NAME("حَمَّادُ", "hammad-name", "badal", "raf", of=("أَبُو إِسْمَاعِيلَ", "Abū Ismāʿīl", "Ebû İsmâil"), note=NT), BN("raf", ("حَمَّادُ", "Ḥammād", "Hammâd")), NAME("زَيْدٍ", "zayd", "mi", p="،"),
  PART("فَمَا", "ma-nafiya", "الْفَاءُ عَاطِفَةٌ، وَمَا حَرْفُ نَفْيٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا عَمَلَ لَهُ.", "The fa conjoins; مَا negates, governing nothing.", "Fâ atıf; «mâ» nefy harfi, amel etmez.", ["anwa-ma"], pre=("fa",)),
  VERB("حَدَّثَ", "haddatha", "m", form="form-ii-verbs", hid="هُوَ", ref=IM),
  NOUN("بِحَرْفٍ", "harf", "majr", pre=("bi",), note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«حَدَّثَ»", " — the phrase hangs on «related»", " — câr-mecrûr «haddese»ye müteallik")),
  PART("إِلَّا", "illa", "حَرْفُ حَصْرٍ لَا عَمَلَ لَهُ — وَالِاسْتِثْنَاءُ مُفَرَّغٌ.", "A particle of restriction governing nothing — the exception is emptied.", "Hasr harfi, ameli yoktur — istisna müferrağdır.", ["istithna-mufarragh"]),
  AN(hang=H("بِـ«حَدَّثَ»", "«related»", "«haddese»ye")), NAME("حَمَّادٍ", "hammad-name", "majr", by="عَنْ", p=".")]),
]
CHAPS = [S1]
NEW_GLOSS = {
 "qattan": NN("قَطَّان", "ق ط ن", "a cotton-seller (as a by-name: al-Qaṭṭān)", "pamukçu (lakap olarak: el-Kattân)", level=5),
 "rahhaba": NV("رَحَّبَ", "ر ح ب", "II", "to welcome (رَحَّبَ بِهِ: said «marḥaban» to him)", "hoş geldin demek, karşılamak"),
 "khutabi": NN("خُطَبِيّ", "خ ط ب", "al-Khuṭabī (a nisba; here Ismāʿīl ibn ʿAlī al-Khuṭabī, the Baghdādī historian)", "el-Hutabî (nisbe; burada Bağdatlı tarihçi İsmâil b. Ali el-Hutabî)", level=5),
}
V_NEW = {"rahhaba": SG.derived(SG.B2, SG.W2, "ُ", "رَحَّب", "رَحِّب", "رَحِّب", "تَرْحِيب", "مُرَحِّب", "مُرَحَّب", "رُحِّبَ", "يُرَحَّبُ",
                               "مِنْ بَابِ التَّفْعِيلِ: رَحَّبَ بِهِ يُرَحِّبُ تَرْحِيبًا: قَالَ لَهُ «مَرْحَبًا».")}
GLOSS_HERE = {"ahmad": ("Aḥmad — here Aḥmad ibn Sinān al-Qaṭṭān (d. 256 AH)", "Ahmed — burada Ahmed b. Sinân el-Kattân (ö. 256)"),
              "sinan-name": ("Sinān — here the father of Aḥmad ibn Sinān", "Sinân — burada Ahmed b. Sinân'ın babası"),
              "hammad-name": ("Ḥammād — here Ḥammād ibn Zayd, the Baṣran imam (d. 179 AH), Abū Ismāʿīl", "Hammâd — burada Basralı imam Hammâd b. Zeyd (ö. 179), Ebû İsmâil"),
              "ismail": ("Ismāʿīl — a man's name; also in the kunya «Abū Ismāʿīl» (Ḥammād ibn Zayd)", "İsmâil — erkek adı; «Ebû İsmâil» künyesinde de (Hammâd b. Zeyd)"),
              "rahman": ("al-Raḥmān — «the All-Merciful»; here in the kunya «Abū ʿAbd al-Raḥmān» (Ibn al-Mubārak)", "er-Rahmân — burada «Ebû Abdurrahman» künyesinde (İbnü'l-Mübârek)")}
_bad, OURS = siyar_layers(SLUG, CHAPS)
assert not _bad, ("a printed vowel changed", _bad)
WDIFF = witness_diff(SLUG)
HOCA = [("«مَنْ أَيْنَ» and «مَنْ أَهْلِ» — the print puts fatḥa on the mīm of the jarr letter; KEPT as printed, analysed as «مِنْ»", "«men eyne» ve «men ehli» — baskı cer harfinin mîmine fetha koyar; baskıdaki gibi bırakıldı, «min» olarak tahlil edildi"),
        ("«تُحِدِّثُهُم» — the print's kasra on the ḥāʾ (the usual form is تُحَدِّثُ); KEPT as printed", "«tuhiddisuhum» — baskıdaki hâ kesresi (doğrusu tuhaddisu); baskıdaki gibi bırakıldı"),
        ("«تُحِدِّثُهُمْ» and «أُحَدِّثُ» read as questions with their hamza left out", "«tuhiddisuhum» ve «uhaddisu» hemzesi hazfedilmiş soru okundu"),
        ("«خُذُوا، حَدَّثَنَا … فَمَا حَدَّثَ» — the print gives the start of his report and al-Dhahabī's summary; the «…» in the translation is ours", "«huzû, haddesenâ … fe-mâ haddese» — baskı rivayetin başını ve Zehebî'nin özetini verir; tercümedeki «…» bizimdir")]
MANIFEST = manifest_siyar(SLUG, 3, {"ar": "هُوَ الَّذِي يُخَاطِبُكَ", "en": "He Is the One Speaking to You", "tr": "Seninle Konuşan Odur"},
  {"ar": "ابْنُ الْمُبَارَكِ عِنْدَ حَمَّادِ بْنِ زَيْدٍ", "en": "Ibn al-Mubārak with Ḥammād ibn Zayd", "tr": "Hammâd b. Zeyd'in yanında İbnü'l-Mübârek"},
  "the entry on ʿAbd Allāh ibn al-Mubārak (no. 112)", "Abdullah b. el-Mübârek maddesi (no. 112)", "تَرْجَمَةُ عَبْدِ اللهِ بْنِ الْمُبَارَكِ (رَقْمُ ١١٢)", 8, "382–383", "vol. 7, p. 367",
  "from «قَالَ أَحْمَدُ بنُ سِنَانٍ القَطَّانُ» to «إِلاَّ عَنْ حَمَّادٍ» — Aḥmad ibn Sinān's report and Ismāʿīl al-Khuṭabī's, as al-Dhahabī sets them one after the other",
  "«قَالَ أَحْمَدُ بنُ سِنَانٍ القَطَّانُ»den «إِلاَّ عَنْ حَمَّادٍ»a kadar — Ahmed b. Sinân'ın ve İsmâil el-Hutabî'nin rivayetleri, Zehebî'nin art arda koyduğu gibi",
  "مِنْ «قَالَ أَحْمَدُ بْنُ سِنَانٍ الْقَطَّانُ» إِلَى «إِلَّا عَنْ حَمَّادٍ»", OURS, WDIFF, hoca=HOCA,
  kept=[("«مَنْ أَيْنَ» وَ«مَنْ أَهْلِ» بِفَتْحِ الْمِيمِ، وَ«تُحِدِّثُهُم» بِكَسْرِ الْحَاءِ", "«مَنْ أَيْنَ» and «مَنْ أَهْلِ» with fatḥa on the mīm, and «تُحِدِّثُهُم» with kasra on the ḥāʾ — the print's own vowels, remarked on in the iʿrāb", "«مَنْ أَيْنَ» ve «مَنْ أَهْلِ» mîm fethasıyla, «تُحِدِّثُهُم» hâ kesresiyle — baskının harekeleri, i'râbda not edildi")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW_GLOSS, MANIFEST, GLOSS_HERE, V_NEW=V_NEW)
