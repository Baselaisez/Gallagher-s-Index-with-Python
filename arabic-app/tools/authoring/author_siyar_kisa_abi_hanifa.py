"""Author content/samples/siyar-kisa-abi-hanifa — «كِسَاءُ أَبِي حَنِيفَةَ», on the shelf «الْأَخْبَار وَالتَّرَاجِم» (v371-A, batch 2).

RECEIVED TEXT, VERBATIM: al-Dhahabī, Siyar aʿlām al-nubalāʾ (the Risāla edition as Shamela 10906 carries it), the entry on Abū Ḥanīfa (no. 163),
vol. 6 pp. 399–400: ONE contiguous run of al-Dhahabī's lines — al-Naḍr ibn Muḥammad's cloak story and three short portraits (Abū Yūsuf, Ḥammād
ibn Abī Ḥanīfa, Ibn al-Mubārak), «وَعَنِ النَّضْرِ بنِ مُحَمَّدٍ» … «مِنْ أَبِي حَنِيْفَةَ». Imported verbatim in v371-I. The print's vowels are kept
(siyar_layers proves it); its «خَجلْتَنِي» is completed as خَجَّلْتَنِي, the shadda and fatḥa on the bare jīm ours. Not part of the v333
siyar-abi-hanifa package (its p. 399 piece is another passage).
Run: python3 tools/authoring/author_siyar_kisa_abi_hanifa.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from imports371_common import *

SLUG = "siyar-kisa-abi-hanifa"
AH = ("أَبِي حَنِيفَةَ", "Abū Ḥanīfa", "Ebû Hanîfe")
ND = ("النَّضْرِ بْنِ مُحَمَّدٍ", "al-Naḍr ibn Muḥammad", "Nadr b. Muhammed")
AY = ("أَبِي يُوسُفَ", "Abū Yūsuf", "Ebû Yûsuf")
HM = ("حَمَّادِ بْنِ أَبِي حَنِيفَةَ", "Ḥammād ibn Abī Ḥanīfa", "Hammâd b. Ebî Hanîfe")
IM = ("ابْنِ الْمُبَارَكِ", "Ibn al-Mubārak", "İbnü'l-Mübârek")
NS = ("النَّاسِ", "people", "insanlar")
def WA_AN(full):
    """al-Dhahabī's «وَعَنْ X، قَالَ»: a new report, the jarr phrase hanging on a verb left out («and it is related from …»)"""
    return tok(full, "an", "prep", ["huruf-jarr", "hadhf-wa-taqdir"],
        "الْوَاوُ لِلِاسْتِئْنَافِ، وَعَنْ حَرْفُ جَرٍّ" + ("، حُرِّكَ بِالْكَسْرِ لِالْتِقَاءِ السَّاكِنَيْنِ" if full.endswith("ِ") else "")
        + " — وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِفِعْلٍ مَحْذُوفٍ تَقْدِيرُهُ: وَرُوِيَ؛ هٰكَذَا يَخْتَصِرُ الذَّهَبِيُّ الْإِسْنَادَ.",
        "The waw opens a new report; عَنْ «from» is a jarr letter" + (", given kasra before the following sukūn" if full.endswith("ِ") else "")
        + " — the phrase hangs on a verb left out, «and it is related»: al-Dhahabī's way of cutting the isnād short.",
        "Vâv isti'nâf; «an» cer harfi" + (", iki sâkin karşılaşınca kesre aldı" if full.endswith("ِ") else "")
        + " — câr-mecrûr mahzûf «ve rivayet edildi» fiiline müteallik; Zehebî isnadı böyle kısaltır.",
        segments=[seg("وَ", "wa", "conj"), seg(full[2:], "an", "prep")])
def SIFA_IDAFA(n):
    return (" — خَبَرُ كَانَ" + n[0] + "، مِنْ إِضَافَةِ الصِّفَةِ الْمُشَبَّهَةِ إِلَى فَاعِلِهَا فِي الْمَعْنَى", " — a predicate of kāna" + n[1] + ", an adjective annexed to what is its doer in meaning",
            " — kâne'nin haberi" + n[2] + "; sıfat-ı müşebbehe mânen fâiline muzâf")
SECOND = (" ثَانٍ", " (the second)", " (ikinci)"); THIRD = (" ثَالِثٌ", " (the third)", " (üçüncü)"); FIRST = ("", "", "")
TITLES = [{"ar": "كِسَاءُ أَبِي حَنِيفَةَ", "en": "Abū Ḥanīfa's cloak", "tr": "Ebû Hanîfe'nin abası"}]
S1 = [
 SEN(1, "And from al-Naḍr ibn Muḥammad, who said:", "Nadr b. Muhammed'den; dedi ki:",
 [WA_AN("وَعَنِ"), NAME("النَّضْرِ", "nadr", "majr", by="عَنْ"), BN("jarr", ("النَّضْرِ", "al-Naḍr", "Nadr")), NAME("مُحَمَّدٍ", "muhammad", "mi", p="،"), QALA_HID(ND)]),
 SEN(2, "Abū Ḥanīfa was fair of face, fine of dress, fragrant of scent.", "Ebû Hanîfe yüzü güzel, giyimi kaliteli, kokusu güzeldi.",
 [VERB("كَانَ", "kana", "m", form="kana-wa-akhawatuha", g=["hollow-verbs"], note=(" — نَاقِصٌ", " — defective", " — nâkıs"), cl=(" — وَالْجُمْلَةُ مَقُولُ الْقَوْلِ", "; the clause is what is said", "; cümle mekūlü'l-kavl")),
  NOUN("أَبُو", "ab", "ismk", sign="5", mudaf=True), NAME("حَنِيفَةَ", "hanifa", "mi", dipt="tanith"),
  NOUN("جَمِيلَ", "jamil", "khk", mudaf=True, g=["sifa-mushabbaha"], note=SIFA_IDAFA(FIRST)), NOUN("الْوَجْهِ", "wajh", "mi", p="،"),
  NOUN("سَرِيَّ", "sariyy", "khk", mudaf=True, g=["sifa-mushabbaha"], note=SIFA_IDAFA(SECOND)), NOUN("الثَّوْبِ", "thawb", "mi", p="،"),
  NOUN("عَطِرَ", "atir", "khk", mudaf=True, g=["sifa-mushabbaha"], note=SIFA_IDAFA(THIRD)), NOUN("الرِّيحِ", "rih", "mi", p=".")]),
 SEN(3, "I came to him about some need, wearing a Qirmīsī cloak; he ordered his mule saddled and said: Give me your cloak, and take mine.",
     "Bir ihtiyaç için yanına geldim; üzerimde Kırmîsî bir aba vardı. Katırının eyerlenmesini emretti ve: Abanı bana ver, benimkini al, dedi.",
 [VERB("أَتَيْتُهُ", "ata", "mtu", g=["naqis-verbs", "mahmuz-verbs"], enc="هُ", encref=AH),
  PREPT("فِي", "fi", H("بِـ«أَتَيْتُ»", "«came»", "«eteytu»ya")), NOUN("حَاجَةٍ", "haja", "majr", p="،"),
  PRON_J("وَعَلَيَّ", "ala", "يَّ", H("بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ، وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ", "an omitted predicate, put first; the clause is a ḥāl, in the seat of nasb", "öne alınmış mahzûf habere; cümle hâl, mahallen mansûb"), ref=ND, pre=("wa-hal",)),
  NOUN("كِسَاءٌ", "kisa", "mubtm"),
  NOUN("قِرْمِسِيٌّ", "qirmisi", "naat", "raf", of=("كِسَاءٌ", "a cloak", "aba"), note=(" — نِسْبَةٌ إِلَى قِرْمِيسِينَ", " — a nisba to Qirmīsīn", " — Kırmîsîn'e nisbet"), p="،"),
  VERB("فَأَمَرَ", "amara-command", "m", g=["mahmuz-verbs"], hid="هُوَ", ref=AH, pre=("fa",)),
  NOUN("بِإِسْرَاجِ", "israj", "majr", pre=("bi",), mudaf=True, note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«أَمَرَ»", " — the phrase hangs on «ordered»", " — câr-mecrûr «emera»ya müteallik")),
  NOUN("بَغْلِهِ", "baghl", "mi", enc="هِ", ref=AH, p="،"),
  QALA_HID(AH, pre=("wa",)),
  tok("أَعْطِنِي", "ata-give", "verb", ["form-iv-verbs", "naqis-verbs", "al-bariz-al-muttasil", "ya-al-mutakallim", "mafulayn"],
      "فِعْلُ أَمْرٍ مَبْنِيٌّ عَلَى حَذْفِ حَرْفِ الْعِلَّةِ (الْيَاءِ)، وَالْفَاعِلُ مُسْتَتِرٌ وُجُوبًا تَقْدِيرُهُ: أَنْتَ، وَالنُّونُ لِلْوِقَايَةِ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ أَوَّلُ.",
      "An imperative built on dropping the weak letter (the ya); its doer is the hidden «you», necessarily; the nūn guards it and the ya («me») is its first object.",
      "Illet harfinin (yâ) hazfi üzere mebnî emir; fâili vücûben gizli «ente»; nûn vikâye, yâ (bana) birinci mef'ûl.",
      segments=[seg("أَعْطِ", "ata-give", "verb"), seg("نِي", "pron-1s", "pron")]),
  NOUN("كِسَاءَكَ", "kisa", "maful2", enc="كَ", ref=ND, p="،"),
  VERB("وَخُذْ", "akhadha", "amr", g=["mahmuz-verbs"], pre=("wa",), note=(" — وَحُذِفَتْ فَاؤُهُ (الْهَمْزَةُ) تَخْفِيفًا: خُذْ لَا أُؤْخُذْ", " — its first radical (the hamza) dropped for lightness: خُذْ, not uʾkhudh", " — fâ'ül-fiili (hemze) hafiflik için düştü: «huz»")),
  NOUN("كِسَائِي", "kisa", "maful", sign="ya", enc="ي", ref=AH, p=".")]),
 SEN(4, "I did so; and when he came back he said: Naḍr! You have put me to shame with your cloak — it is coarse.",
     "Öyle yaptım; dönünce dedi ki: Ey Nadr! Abanla beni mahcup ettin; o kaba.",
 [VERB("فَفَعَلْتُ", "faala", "mtu", pre=("fa",), p="،"),
  PART("فَلَمَّا", "lamma", "ظَرْفٌ بِمَعْنَى «حِينَ» مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ، مُضَافٌ إِلَى الْجُمْلَةِ بَعْدَهُ، مُتَعَلِّقٌ بِجَوَابِهِ «قَالَ».",
       "«when», an adverb built on sukūn in the seat of nasb, annexed to the clause after it; it hangs on its answer, «said».",
       "«-ınca» anlamında zarf, sükûn üzere mebnî, mahallen mansûb; sonraki cümleye muzâf, cevabı «kâle»ye müteallik.", ["maful-fih"], pre=("fa",)),
  VERB("رَجَعَ", "rajaa", "m", hid="هُوَ", ref=AH, cl=LAMMA_SHART, p="،"),
  QALA_HID(AH), YA(),
  NAME("نَضْرُ", "nadr", "munada", note=(" — عَلَمٌ مُفْرَدٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ نَصْبٍ", " — a single proper name, built on ḍamma in the seat of nasb", " — müfred alem, damme üzere mebnî, mahallen mansûb"), p="!"),
  tok("خَجَّلْتَنِي", "khajjala", "verb", ["form-ii-verbs", "al-bariz-al-muttasil", "ya-al-mutakallim", "maful-bihi"],
      "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى السُّكُونِ لِاتِّصَالِهِ بِتَاءِ الْفَاعِلِ، وَالتَّاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ فَاعِلٌ، وَالنُّونُ لِلْوِقَايَةِ، وَالْيَاءُ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ — وَالطَّبْعَةُ تَضَعُ السُّكُونَ عَلَى اللَّامِ وَتَتْرُكُ الْجِيمَ بِلَا شَكْلٍ، فَالشَّدَّةُ وَالْفَتْحَةُ عَلَيْهَا مِنْ ضَبْطِنَا.",
      "A past verb built on sukūn because the doer's ta is attached; the ta («you») is its doer, the nūn guards it, and the ya («me») is its object — the print sets the sukūn on the lām and leaves the jīm bare; the shadda and fatḥa on it are ours.",
      "Fâil tâsı bitiştiği için sükûn üzere mebnî mâzî; tâ (sen) fâil, nûn vikâye, yâ (beni) mef'ûl — baskı lâma sükûn koyar, cîmi harekesiz bırakır; üzerindeki şedde ve fetha bizimdir.",
      segments=[seg("خَجَّلْ", "khajjala", "verb"), seg("تَ", "pron-2ms", "pron"), seg("نِي", "pron-1s", "pron")]),
  NOUN("بِكِسَائِكَ", "kisa", "majr", pre=("bi",), enc="كَ", ref=ND, note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«خَجَّلْتَ»", " — the phrase hangs on «put to shame»", " — câr-mecrûr «haccelte»ye müteallik"), p="،"),
  PART("هُوَ", "huwa", "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ، يَعُودُ عَلَى الْكِسَاءِ.", "«it» (the cloak), a detached pronoun built on fatḥa, the mubtadaʾ in the seat of raf'.",
       "«Hüve» (aba) munfasıl zamir, fetha üzere mebnî, mahallen merfû mübtedâ.", ["mubtada-khabar"], pos="pron"),
  NOUN("غَلِيظٌ", "ghaliz", "khabar", p=".")]),
 SEN(5, "He said: I had bought it for five dinars; then I saw him wearing a cloak I valued at thirty dinars.",
     "Dedi ki: Ben onu beş dinara almıştım; sonra onu, otuz dinar biçtiğim bir aba üzerinde iken gördüm.",
 [QALA_HID(ND),
  tok("وَكُنْتُ", "kana", "verb", ["kana-wa-akhawatuha", "hollow-verbs", "al-bariz-al-muttasil"],
      "الْوَاوُ لِلِاسْتِئْنَافِ، وَكُنْتُ فِعْلٌ مَاضٍ نَاقِصٌ مَبْنِيٌّ عَلَى السُّكُونِ لِاتِّصَالِهِ بِالتَّاءِ، وَالتَّاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ رَفْعٍ اسْمُ كَانَ.",
      "The waw opens the remark; «I was», a defective past verb built on sukūn because the ta is attached; the ta («I») is its noun, in the seat of raf'.",
      "Vâv isti'nâf; «kuntu» nâkıs mâzî, tâ bitiştiği için sükûn üzere mebnî; tâ (ben) ismi, mahallen merfû.",
      segments=[seg("وَ", "wa", "conj"), seg("كُنْ", "kana", "verb"), seg("تُ", "pron-1s", "pron")]),
  VERB("أَخَذْتُهُ", "akhadha", "mtu", g=["mahmuz-verbs"], enc="هُ", encref=("الْكِسَاءِ", "the cloak", "aba"),
       cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ خَبَرُ كَانَ", "; the clause is the predicate of kāna, in the seat of nasb", "; cümle kâne'nin haberi, mahallen mansûb")),
  NOUN("بِخَمْسَةِ", "khamsa", "majr", pre=("bi",), mudaf=True, note=("، وَالْبَاءُ لِلْعِوَضِ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«أَخَذْتُ»", " — the ba of the price; the phrase hangs on «bought»", " — bedel bâsı; câr-mecrûr «ehaztu»ya müteallik")),
  NOUN("دَنَانِيرَ", "dinar", "mi", dipt="muntaha", note=(" — جَمْعُ دِينَارٍ، تَمْيِيزُ الْعَدَدِ", " — plural of dīnār, specifying the number", " — dînâr'ın çoğulu, sayının temyîzi"), p="،"),
  PART("ثُمَّ", "thumma", "حَرْفُ عَطْفٍ لِلتَّرْتِيبِ وَالتَّرَاخِي مَبْنِيٌّ عَلَى الْفَتْحِ.", "ثُمَّ «then», a conjunction of order with an interval.", "«Sümme» tertip ve terâhî için atıf harfi.", ["atf-nasaq"]),
  INNI(),
  VERB("رَأَيْتُهُ", "raa", "mtu", g=["naqis-verbs", "mahmuz-verbs"], enc="هُ", encref=AH,
       cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ إِنَّ", "; the clause is inna's predicate, in the seat of raf'", "; cümle inne'nin haberi, mahallen merfû")),
  PRON_J("وَعَلَيْهِ", "ala", "هِ", H("بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ، وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ", "an omitted predicate, put first; the clause is a ḥāl, in the seat of nasb", "öne alınmış mahzûf habere; cümle hâl, mahallen mansûb"), ref=AH, pre=("wa-hal",)),
  NOUN("كِسَاءٌ", "kisa", "mubtm"),
  VERB("قَوَّمْتُهُ", "qawwama", "mtu", form="form-ii-verbs", enc="هُ", encref=("الْكِسَاءِ", "the cloak", "aba"),
       cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ نَعْتٌ لِـ«كِسَاءٌ»", "; the clause describes «a cloak», in the seat of raf'", "; cümle «kisâun»un na'tı, mahallen merfû")),
  NOUN("ثَلَاثِينَ", "thalathun", "maful2", sign="smp", g=["asma-al-adad-fil-kafiya", "hadhf-al-jarr"],
       note=(" — مُلْحَقٌ بِجَمْعِ الْمُذَكَّرِ السَّالِمِ؛ وَهُوَ مَنْصُوبٌ بِنَزْعِ الْخَافِضِ: قَوَّمْتُهُ بِثَلَاثِينَ", " — declined like the sound masculine plural; in nasb with its jarr letter dropped: «valued at thirty»",
             " — cem-i müzekker sâlime mülhak; harf-i cerrin hazfiyle mansûb: «otuza biçtim»")),
  NOUN("دِينَارًا", "dinar", "tamyiz", p=".")]),
 SEN(6, "And from Abū Yūsuf, who said: Abū Ḥanīfa was of middle height, among the finest of people in looks, the most eloquent of them in speech, the sweetest of them in voice, and the clearest of them in saying what was in his mind.",
     "Ebû Yûsuf'tan; dedi ki: Ebû Hanîfe orta boyluydu; insanların suretçe en güzeli, konuşmaca en beliği, sesçe en tatlısı ve içindekini en açık anlatanıydı.",
 [WA_AN("وَعَنْ"), NOUN("أَبِي", "ab", "majr", by="عَنْ", sign="5", mudaf=True), NAME("يُوسُفَ", "yusuf", "mi", dipt="ujma", p="،"), QALA_HID(AY),
  VERB("كَانَ", "kana", "m", form="kana-wa-akhawatuha", g=["hollow-verbs"], note=(" — نَاقِصٌ", " — defective", " — nâkıs"), cl=(" — وَالْجُمْلَةُ مَقُولُ الْقَوْلِ", "; the clause is what is said", "; cümle mekūlü'l-kavl")),
  NOUN("أَبُو", "ab", "ismk", sign="5", mudaf=True), NAME("حَنِيفَةَ", "hanifa", "mi", dipt="tanith"),
  NOUN("رَبْعَةً", "raba", "khk", note=(" — أَيْ: مَرْبُوعَ الْقَامَةِ، يَسْتَوِي فِيهِ الْمُذَكَّرُ وَالْمُؤَنَّثُ", " — «of middle stature»; the same word for man and woman", " — «orta boylu»; erkek ve kadın için aynı"), p="،"),
  PREPT("مِنْ", "min", H("بِمَحْذُوفٍ خَبَرٍ ثَانٍ لِكَانَ", "an omitted second predicate of kāna", "kâne'nin mahzûf ikinci haberine")),
  NOUN("أَحْسَنِ", "ahsan", "majr", by="مِنْ", mudaf=True, g=["ism-tafdil"]), NOUN("النَّاسِ", "nas", "mi"), NOUN("صُورَةً", "sura", "tamyiz", p="،"),
  NOUN("وَأَبْلَغِهِمْ", "ablagh", "atf", "jarr", pre=("wa",), enc="هِمْ", ref=NS, of=("أَحْسَنِ", "finest", "ahseni"), g=["ism-tafdil"]), NOUN("نُطْقًا", "nutq", "tamyiz", p="،"),
  NOUN("وَأَعْذَبِهِمْ", "adhab-sweeter", "atf", "jarr", pre=("wa",), enc="هِمْ", ref=NS, of=("أَحْسَنِ", "finest", "ahseni"), g=["ism-tafdil"]), NOUN("نَغْمَةً", "naghma", "tamyiz", p="،"),
  NOUN("وَأَبْيَنِهِمْ", "abyan", "atf", "jarr", pre=("wa",), enc="هِمْ", ref=NS, of=("أَحْسَنِ", "finest", "ahseni"), g=["ism-tafdil"]),
  tok("عَمَّا", "an", "prep", ["huruf-jarr", "ism-mawsul"],
      "عَنْ حَرْفُ جَرٍّ أُدْغِمَتْ نُونُهُ فِي مِيمِ «مَا»، وَمَا اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«أَبْيَنِ».",
      "عَنْ «about», its nūn merged into the mīm of مَا «what», a relative noun built on sukūn in the seat of jarr; the phrase hangs on «clearest».",
      "«An» cer harfi, nûnu «mâ»nın mîmine idgâm edilmiş; «mâ» ism-i mevsûl, mahallen mecrûr; câr-mecrûr «ebyen»e müteallik.",
      segments=[seg("عَ", "an", "prep"), seg("مَّا", "ma-mawsula", "pron")]),
  PREPT("فِي", "fi", H("بِمَحْذُوفٍ صِلَةٍ: مَا اسْتَقَرَّ فِي نَفْسِهِ", "an omitted relative clause: «what lay in his mind»", "mahzûf sılaya: «içinde bulunan»")),
  NOUN("نَفْسِهِ", "nafs", "majr", enc="هِ", ref=AH, p=".")]),
 SEN(7, "And from Ḥammād ibn Abī Ḥanīfa, who said: My father was handsome, a brownness over him, of fine bearing, much given to scent, held in awe; he did not speak except in answer, and he did not plunge — God have mercy on him — into what did not concern him.",
     "Hammâd b. Ebî Hanîfe'den; dedi ki: Babam yakışıklıydı, üzerinde bir esmerlik vardı; kılığı güzel, çok güzel kokular sürünen, heybetli biriydi; ancak cevap olarak konuşurdu ve — Allah ona rahmet etsin — kendisini ilgilendirmeyen şeye dalmazdı.",
 [WA_AN("وَعَنْ"), NAME("حَمَّادِ", "hammad-name", "majr", by="عَنْ", note=NT), BN("jarr", ("حَمَّادِ", "Ḥammād", "Hammâd")),
  NOUN("أَبِي", "ab", "mi", sign="5", mudaf=True), NAME("حَنِيفَةَ", "hanifa", "mi", dipt="tanith", p="،"), QALA_HID(HM),
  VERB("كَانَ", "kana", "m", form="kana-wa-akhawatuha", g=["hollow-verbs"], note=(" — نَاقِصٌ", " — defective", " — nâkıs"), cl=(" — وَالْجُمْلَةُ مَقُولُ الْقَوْلِ", "; the clause is what is said", "; cümle mekūlü'l-kavl")),
  NOUN("أَبِي", "ab", "ismk", sign="ya", enc="ي", ref=HM),
  NOUN("جَمِيلًا", "jamil", "khk", p="،"),
  VERB("تَعْلُوهُ", "ala-rise", "uw", g=["naqis-verbs"], enc="هُ", encref=AH, doer_after=True,
       cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ خَبَرٌ ثَانٍ لِكَانَ", "; the clause is a second predicate of kāna, in the seat of nasb", "; cümle kâne'nin ikinci haberi, mahallen mansûb")),
  NOUN("سُمْرَةٌ", "sumra", "fail", p="،"),
  NOUN("حَسَنَ", "hasan-adj", "khk", mudaf=True, g=["sifa-mushabbaha"], note=(" — خَبَرٌ بَعْدَ خَبَرٍ", " — a further predicate", " — haberden sonra haber")), NOUN("الْهَيْئَةِ", "haya-shape", "mi", p="،"),
  NOUN("كَثِيرَ", "kathir", "khk", mudaf=True, note=(" — خَبَرٌ بَعْدَ خَبَرٍ", " — a further predicate", " — haberden sonra haber")), NOUN("التَّعَطُّرِ", "taattur", "mi", p="،"),
  NOUN("هَيُوبًا", "hayub", "khk", note=(" — خَبَرٌ بَعْدَ خَبَرٍ؛ صِيغَةُ مُبَالَغَةٍ عَلَى فَعُولٍ", " — a further predicate; an intensive on the faʿūl pattern", " — haberden sonra haber; fe'ûl kalıbında mübalağa sîgası"), p="،"),
  LA_NAFIYA(),
  VERB("يَتَكَلَّمُ", "takallama", "u", form="form-v-verbs", hid="هُوَ", ref=AH,
       cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ خَبَرٌ بَعْدَ خَبَرٍ", "; the clause is a further predicate, in the seat of nasb", "; cümle haberden sonra haber, mahallen mansûb")),
  PART("إِلَّا", "illa", "حَرْفُ حَصْرٍ لَا عَمَلَ لَهُ — وَالِاسْتِثْنَاءُ مُفَرَّغٌ.", "A particle of restriction governing nothing — the exception is emptied.", "Hasr harfi, ameli yoktur — istisna müferrağdır.", ["istithna-mufarragh"]),
  NOUN("جَوَابًا", "jawab", "hal", note=(" — مَصْدَرٌ فِي مَوْضِعِ الْحَالِ: إِلَّا مُجِيبًا", " — a maṣdar standing as a ḥāl: «except answering»", " — hâl yerinde masdar: «ancak cevap vererek»"), p="،"),
  LA_NAFIYA(pre=("wa",)),
  VERB("يَخُوضُ", "khada", "u", g=["hollow-verbs"], hid="هُوَ", ref=AH,
       cl=(" — وَالْجُمْلَةُ مَعْطُوفَةٌ عَلَى «لَا يَتَكَلَّمُ»", "; the clause is conjoined to «did not speak»", "; cümle «lâ yetekellemu»ya ma'tûf"), p=" —"),
  VERB("رَحِمَهُ", "rahima", "m", enc="هُ", encref=AH, doer_after=True,
       note=(" — وَالْجُمْلَةُ دُعَائِيَّةٌ مُعْتَرِضَةٌ لَا مَحَلَّ لَهَا: لَفْظُهَا خَبَرٌ وَمَعْنَاهَا الدُّعَاءُ", " — a prayer set in between, with no seat: a statement in form, a supplication in meaning",
             " — araya giren dua cümlesi, mahalli yoktur: lafzen haber, mânen dua")),
  ALLAH_FAIL(p=" —"),
  tok("فِيمَا", "fi", "prep", ["huruf-jarr", "ism-mawsul"],
      "فِي حَرْفُ جَرٍّ، وَمَا اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«يَخُوضُ».",
      "فِي «into» with مَا «what», a relative noun built on sukūn in the seat of jarr; the phrase hangs on «plunge».",
      "«Fî» cer harfi; «mâ» ism-i mevsûl, sükûn üzere mebnî, mahallen mecrûr; câr-mecrûr «yehûdu»ya müteallik.",
      segments=[seg("فِي", "fi", "prep"), seg("مَا", "ma-mawsula", "pron")]),
  LA_NAFIYA(),
  VERB("يَعْنِيهِ", "ana-mean", "uy", g=["naqis-verbs"], enc="هِ", encref=AH, hid="هُوَ", ref=("مَا", "«what»", "«mâ»"), cl=SILA_, p=".")]),
 SEN(8, "And from Ibn al-Mubārak, who said: I never saw a man more grave in his sitting, nor finer in bearing and forbearance, than Abū Ḥanīfa.",
     "İbnü'l-Mübârek'ten; dedi ki: Meclisinde Ebû Hanîfe'den daha vakur, duruşça ve hilimce ondan daha güzel bir adam görmedim.",
 [WA_AN("وَعَنِ"), NOUN("ابْنِ", "ibn", "majr", by="عَنْ", mudaf=True), NAME("الْمُبَارَكِ", "mubarak-name", "mi", p="،"), QALA_HID(IM),
  MA_NAFIYA(), VERB("رَأَيْتُ", "raa", "mtu", g=["naqis-verbs", "mahmuz-verbs"]),
  NOUN("رَجُلًا", "rajul", "maful"),
  NOUN("أَوْقَرَ", "awqar", "naat", "nasb", of=("رَجُلًا", "a man", "adam"), dipt="wasf", g=["ism-tafdil"]),
  PREPT("فِي", "fi", H("بِـ«أَوْقَرَ»", "«more grave»", "«evkara»ya")), NOUN("مَجْلِسِهِ", "majlis", "majr", enc="هِ", ref=("الرَّجُلِ", "the man", "adam"), p="،"),
  PART("وَلَا", "la-nafiya", "الْوَاوُ عَاطِفَةٌ، وَلَا زَائِدَةٌ لِتَأْكِيدِ النَّفْيِ لَا عَمَلَ لَهَا.", "The waw conjoins; لَا only stresses the negation, governing nothing.", "Vâv atıf; «lâ» nefyi pekiştiren zâide, amel etmez.", ["la-nafiya"], pre=("wa",)),
  NOUN("أَحْسَنَ", "ahsan", "atf", "nasb", of=("أَوْقَرَ", "more grave", "evkara"), dipt="wasf", g=["ism-tafdil"]),
  NOUN("سَمْتًا", "samt-way", "tamyiz"), NOUN("وَحِلْمًا", "hilm", "atf", "nasb", pre=("wa",), of=("سَمْتًا", "bearing", "duruş")),
  PREPT("مِنْ", "min", H("بِـ«أَحْسَنَ» (وَيُقَدَّرُ مِثْلُهُ لِـ«أَوْقَرَ»)", "«finer» (and the like is understood with «more grave»)", "«ahsene»ye (benzeri «evkara» için de takdir edilir)")),
  NOUN("أَبِي", "ab", "majr", by="مِنْ", sign="5", mudaf=True), NAME("حَنِيفَةَ", "hanifa", "mi", dipt="tanith", p=".")]),
]
CHAPS = [S1]
NEW_GLOSS = {
 "sariyy": NN("سَرِيّ", "س ر و", "noble, fine; سَرِيُّ الثَّوْبِ: finely dressed", "değerli, seçkin; «seriyyu's-sevb»: giyimi kaliteli", level=5),
 "atir": NN("عَطِر", "ع ط ر", "fragrant, perfumed", "güzel kokulu", level=5),
 "qirmisi": NN("قِرْمِسِيّ", "ق ر م س", "Qirmīsī — of Qirmīsīn (Kermanshah), a nisba", "Kırmîsî — Kırmîsîn'e (Kirmanşah) nisbet", level=5),
 "israj": NN("إِسْرَاج", "س ر ج", "saddling (the maṣdar of أَسْرَجَ)", "eyerleme («esrece»nin masdarı)", level=5),
 "baghl": NN("بَغْل", "ب غ ل", "a mule", "katır"),
 "khajjala": NV("خَجَّلَ", "خ ج ل", "II", "to put to shame, to embarrass", "mahcup etmek, utandırmak", level=5),
 "ghaliz": NN("غَلِيظ", "غ ل ظ", "coarse, thick", "kaba, kalın"),
 "adhab-sweeter": NN("أَعْذَب", "ع ذ ب", "sweeter (ism tafḍīl of عَذْب)", "daha tatlı («azb»ın ism-i tafdîli)", level=5),
 "naghma": NN("نَغْمَة", "ن غ م", "a tone of voice, a melody", "ses tonu, nağme", level=5),
 "sumra": NN("سُمْرَة", "س م ر", "brownness, a brown tinge of the skin", "esmerlik", level=5),
 "taattur": NN("تَعَطُّر", "ع ط ر", "perfuming oneself (the maṣdar of تَعَطَّرَ)", "güzel koku sürünme («teattara»nın masdarı)", level=5),
 "hayub": NN("هَيُوب", "ه ي ب", "held in awe; much given to awe (an intensive)", "heybetli; çok çekingen (mübalağa sîgası)", level=5),
 "awqar": NN("أَوْقَر", "و ق ر", "graver, more dignified (ism tafḍīl of وَقُور)", "daha vakur («vakūr»un ism-i tafdîli)", level=5),
}
V_NEW = {"khajjala": SG.derived(SG.B2, SG.W2, "ُ", "خَجَّل", "خَجِّل", "خَجِّل", "تَخْجِيل", "مُخَجِّل", "مُخَجَّل", "خُجِّلَ", "يُخَجَّلُ",
                                "مِنْ بَابِ التَّفْعِيلِ: خَجَّلَهُ يُخَجِّلُهُ تَخْجِيلًا: أَوْقَعَهُ فِي الْخَجَلِ.")}
GLOSS_HERE = {"nadr": ("al-Naḍr — here al-Naḍr ibn Muḥammad al-Marwazī, Abū Ḥanīfa's companion", "Nadr — burada Ebû Hanîfe'nin arkadaşı Nadr b. Muhammed el-Mervezî"),
              "muhammad": ("Muḥammad — here the father of al-Naḍr", "Muhammed — burada Nadr'ın babası"),
              "yusuf": ("Yūsuf — here in the kunya «Abū Yūsuf» (Yaʿqūb ibn Ibrāhīm, the qāḍī)", "Yûsuf — burada «Ebû Yûsuf» künyesinde (kadı Ya'kūb b. İbrâhim)"),
              "hammad-name": ("Ḥammād — here Ḥammād ibn Abī Ḥanīfa, the imam's son", "Hammâd — burada imamın oğlu Hammâd b. Ebî Hanîfe"),
              "kisa": ("a cloak, a wrap", "aba, örtü"),
              "ala-rise": ("to rise above; تَعْلُوهُ سُمْرَةٌ: a brownness lies over him", "üstüne çıkmak; «ta'lûhu sumratun»: üzerinde bir esmerlik vardır"),
              "ana-mean": ("to concern; مَا لَا يَعْنِيهِ: what does not concern him", "ilgilendirmek; «mâ lâ ya'nîhi»: onu ilgilendirmeyen"),
              "haya-shape": ("bearing, outward appearance", "kılık, dış görünüş"),
              "samt-way": ("bearing — a man's way and gravity", "duruş — kişinin tavrı ve vakarı"),
              "raba": ("of middle height, neither tall nor short", "orta boylu")}
_bad, OURS = siyar_layers(SLUG, CHAPS)
assert not _bad, ("a printed vowel changed", _bad)
WDIFF = witness_diff(SLUG)
HOCA = [("«خَجلْتَنِي» — the print's sukūn on the lām kept; the bare jīm given shadda and fatḥa (خَجَّلْتَنِي, form II)", "«haccelteni» — baskıdaki lâm sükûnu korundu; harekesiz cîme şedde ve fetha verildi (II. bâb)"),
        ("«قرمسِيٌّ» — vowelled قِرْمِسِيٌّ, a nisba to Qirmīsīn; the print vowels only the sīn", "«Kırmisiyyun» — Kırmîsîn'e nisbet olarak harekelendi; baskı yalnız sîni harekeler"),
        ("«هَيُوبًا» — glossed «held in awe»; Lane gives both «much feared» and «much fearing»", "«heyûben» — «heybetli» diye açıklandı; sözlükler hem «çok korkulan» hem «çok korkan» verir"),
        ("«جَوَابًا» — a maṣdar standing as a ḥāl (إِلَّا مُجِيبًا)", "«cevâben» — hâl yerinde masdar"),
        ("«قَوَّمْتُهُ ثَلَاثِينَ» — in nasb with «بِ» dropped", "«kavvemtuhû selâsîne» — «bi» hazfiyle mansûb")]
MANIFEST = manifest_siyar(SLUG, 6, {"ar": "كِسَاءُ أَبِي حَنِيفَةَ", "en": "Abū Ḥanīfa's Cloak", "tr": "Ebû Hanîfe'nin Abası"},
  {"ar": "صِفَةُ أَبِي حَنِيفَةَ وَهَيْئَتُهُ", "en": "Abū Ḥanīfa as his people saw him", "tr": "Yakınlarının gözünden Ebû Hanîfe"},
  "the entry on Abū Ḥanīfa al-Nuʿmān ibn Thābit (no. 163)", "Ebû Hanîfe Nu'mân b. Sâbit maddesi (no. 163)", "تَرْجَمَةُ أَبِي حَنِيفَةَ النُّعْمَانِ بْنِ ثَابِتٍ (رَقْمُ ١٦٣)", 6, "399–400", "vol. 6, p. 458",
  "from «وَعَنِ النَّضْرِ بنِ مُحَمَّدٍ» to «مِنْ أَبِي حَنِيْفَةَ» — al-Naḍr's cloak story and the portraits by Abū Yūsuf, Ḥammād and Ibn al-Mubārak",
  "«وَعَنِ النَّضْرِ بنِ مُحَمَّدٍ»den «مِنْ أَبِي حَنِيْفَةَ»ye kadar — Nadr'ın aba hikâyesi ile Ebû Yûsuf, Hammâd ve İbnü'l-Mübârek'in tasvirleri",
  "مِنْ «وَعَنِ النَّضْرِ بْنِ مُحَمَّدٍ» إِلَى «مِنْ أَبِي حَنِيفَةَ»", OURS, WDIFF, hoca=HOCA,
  dropped_en="the witness writes the taraḥḥum as the single sign «﵀», read here as its two words", dropped_tr="şâhit baskı terahhumu tek «﵀» işaretiyle yazar; burada iki kelimesi olarak okundu",
  kept=[("«خَجلْتَنِي» بِسُكُونِ اللَّامِ، وَأُكْمِلَ ضَبْطُ الْجِيمِ", "«خَجلْتَنِي» with the print's sukūn on the lām; the bare jīm completed as خَجَّلْتَنِي", "«خَجلْتَنِي» baskının lâm sükûnuyla; harekesiz cîm خَجَّلْتَنِي diye tamamlandı")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW_GLOSS, MANIFEST, GLOSS_HERE, V_NEW=V_NEW)
