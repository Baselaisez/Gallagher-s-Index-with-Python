"""Author content/samples/tabaqat-ghulam-muallam — «إِنَّكَ غُلَامٌ مُعَلَّمٌ», the shelf «مِنَ الطَّبَقَاتِ الْكُبْرَى» (v371-A, batch 2).

RECEIVED TEXT: Ibn Saʿd, al-Ṭabaqāt al-kubrā (ed. ʿAṭā; Shamela 1686), the Companions of Badr, ʿAbd Allāh ibn Masʿūd's entry, vol. 3 p. 111
(Shamela p. 789): Ibn Masʿūd's khabar whole, isnād included — «قال: أخبرنا عفان بن مسلم» … «لا ينازعني فيها أحد.». Imported verbatim in v371-I.
The exact passage: research/sources/tabaqat-ghulam-muallam-src.txt. No correction. Every vowel is ours. The Prophet's words inside the khabar are
a ḥadīth: marked with the manifest's reference exactly (QH) and put on the hoca list «to be checked»; their wording is kept letter for letter.
The e-text's «عقبة ابن أبي معيط» keeps the alif of «ابن» (BN alif=True); its odd punctuation «:، هل … ؟،» is the e-text's, not words, and is set
as ordinary punctuation.
Run: python3 tools/authoring/author_tabaqat_ghulam_muallam.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from imports371_common import *

SLUG = "tabaqat-ghulam-muallam"
QH_NOTE, QH_EXTRA, QH_HOCA = QH(SLUG)
AKH = H("بِـ«أَخْبَرَنَا»", "«told us»", "«ahberanâ»ya")
IMS = ("عَبْدِ اللهِ بْنِ مَسْعُودٍ", "ʿAbd Allāh ibn Masʿūd", "Abdullah b. Mes'ûd")
NB = ("النَّبِيِّ", "the Prophet", "Peygamber")
AB = ("أَبِي بَكْرٍ", "Abū Bakr", "Ebû Bekir")
TWO = ("النَّبِيِّ وَأَبِي بَكْرٍ", "the Prophet and Abū Bakr", "Peygamber ve Ebû Bekir")
JD = ("الْجَذَعَةِ", "the young ewe", "genç koyun")
DR = ("الضَّرْعِ", "the udder", "meme")
SK = ("الصَّخْرَةِ", "the hollowed rock", "oyuk taş")
THUMMA = lambda: PART("ثُمَّ", "thumma", "حَرْفُ عَطْفٍ لِلتَّرْتِيبِ وَالتَّرَاخِي مَبْنِيٌّ عَلَى الْفَتْحِ.", "ثُمَّ «then», a conjunction of order with an interval.", "«Sümme» tertip ve terâhî için atıf harfi.", ["atf-nasaq"])
def INDAKA(note=("", "", "")):
    return NOUN("عِنْدَكَ", "inda", "zarf", enc="كَ", ref=("الْغُلَامِ", "the boy", "çocuk"),
                note=(" — ظَرْفُ مَكَانٍ مُتَعَلِّقٌ بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ" + note[0], " — an adverb of place hanging on the omitted predicate, put first" + note[1], " — öne alınmış mahzûf habere müteallik mekân zarfı" + note[2]))
MIN_Z = lambda: PART("مِنْ", "min", "حَرْفُ جَرٍّ زَائِدٌ لِلتَّوْكِيدِ لَا يَتَعَلَّقُ بِشَيْءٍ.", "مِنْ, an extra jarr letter for emphasis («any»), hanging on nothing.", "«Min» te'kîd için zâid cer harfi, hiçbir şeye müteallik değildir.", ["huruf-jarr"], pos="prep")
MUBT_Z = (" — مَجْرُورٌ لَفْظًا بِـ«مِنْ» الزَّائِدَةِ، مَرْفُوعٌ مَحَلًّا", " — in jarr in its wording after the extra «min», in raf' in its seat", " — lafzen zâid «min» ile mecrûr, mahallen merfû")
TITLES = [{"ar": "إِنَّكَ غُلَامٌ مُعَلَّمٌ", "en": "You are a boy who has been taught", "tr": "Sen öğretilmiş bir çocuksun"}]
S1 = [
 SEN(1, "He said: ʿAffān ibn Muslim told us; he said: Ḥammād ibn Salama told us, from ʿĀṣim ibn Abī al-Nujūd, from Zirr ibn Ḥubaysh, from ʿAbd Allāh ibn Masʿūd, who said:",
     "Dedi ki: Bize Affân b. Müslim haber verdi; dedi ki: Bize Hammâd b. Seleme, Âsım b. Ebi'n-Necûd'dan, o Zirr b. Hubeyş'ten, o Abdullah b. Mes'ûd'dan haber verdi; o dedi ki:",
 [QALA_HID(IBN_SAD), ISNAD_AKHBARANA(), NAME("عَفَّانُ", "affan", "fail", dipt="nun"), BN("raf", ("عَفَّانُ", "ʿAffān", "Affân")), NAME("مُسْلِمٍ", "muslim-name", "mi"),
  QALA_HID(("عَفَّانَ بْنِ مُسْلِمٍ", "ʿAffān ibn Muslim", "Affân b. Müslim")),
  ISNAD_AKHBARANA(), NAME("حَمَّادُ", "hammad-name", "fail", note=NT), BN("raf", ("حَمَّادُ", "Ḥammād", "Hammâd")), NAME("سَلَمَةَ", "salama-name", "mi", dipt="tanith"),
  AN(hang=AKH), NAME("عَاصِمِ", "asim-name", "majr", by="عَنْ", note=NT), BN("jarr", ("عَاصِمِ", "ʿĀṣim", "Âsım")), NOUN("أَبِي", "ab", "mi", sign="5", mudaf=True), NAME("النَّجُودِ", "nujud", "mi"),
  AN(hang=AKH), NAME("زِرِّ", "zirr", "majr", by="عَنْ", note=NT), BN("jarr", ("زِرِّ", "Zirr", "Zirr")), NAME("حُبَيْشٍ", "hubaysh", "mi"),
  AN(hang=AKH), NOUN("عَبْدِ", "abd", "majr", by="عَنْ", mudaf=True), ALLAH_MI(), BN("jarr", ("عَبْدِ اللهِ", "ʿAbd Allāh", "Abdullah")), NAME("مَسْعُودٍ", "masud-name", "mi"),
  QALA_HID(IMS)]),
 SEN(2, "I was a boy just grown, herding sheep for ʿUqba ibn Abī Muʿayṭ,",
     "Ukbe b. Ebî Muayt'ın koyunlarını güden, serpilmiş bir çocuktum;",
 [tok("كُنْتُ", "kana", "verb", ["kana-wa-akhawatuha", "hollow-verbs", "al-bariz-al-muttasil"],
      "فِعْلٌ مَاضٍ نَاقِصٌ مَبْنِيٌّ عَلَى السُّكُونِ لِاتِّصَالِهِ بِالتَّاءِ، وَالتَّاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ رَفْعٍ اسْمُ كَانَ — وَالْجُمْلَةُ مَقُولُ الْقَوْلِ.",
      "A defective past verb built on sukūn because the ta is attached; the ta («I») is its noun, in the seat of raf' — the clause is what is said.",
      "Nâkıs mâzî, tâ bitiştiği için sükûn üzere mebnî; tâ (ben) ismi, mahallen merfû — cümle mekūlü'l-kavl.",
      segments=[seg("كُنْ", "kana", "verb"), seg("تُ", "pron-1s", "pron")]),
  NOUN("غُلَامًا", "ghulam", "khk"), NOUN("يَافِعًا", "yafi", "naat", "nasb", of=("غُلَامًا", "a boy", "çocuk")),
  VERB("أَرْعَى", "raa-graze", "ua", g=["naqis-verbs"], hid="أَنَا", ref=IMS,
       cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ نَعْتٌ ثَانٍ لِـ«غُلَامًا»", "; the clause is a second description of «a boy», in the seat of nasb", "; cümle «ğulâmen»in ikinci na'tı, mahallen mansûb")),
  NOUN("غَنَمًا", "ghanam", "maful"),
  NAME("لِعُقْبَةَ", "uqba", "majr", pre=("li",), dipt="tanith", note=("، وَاللَّامُ لِلْمِلْكِ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِمَحْذُوفٍ نَعْتٍ لِـ«غَنَمًا»", " — the lam of ownership; the phrase hangs on an omitted adjective of «sheep»", " — lâm mülkiyet içindir; câr-mecrûr «ğanemen»in mahzûf na'tına müteallik")),
  BN("jarr", ("عُقْبَةَ", "ʿUqba", "Ukbe"), alif=True), NOUN("أَبِي", "ab", "mi", sign="5", mudaf=True), NAME("مُعَيْطٍ", "muayt", "mi", p="،")]),
 SEN(3, "when the Prophet — God bless him and grant him peace — and Abū Bakr came, having fled from the idolaters,",
     "Peygamber — Allah ona salât ve selâm etsin — ile Ebû Bekir, müşriklerden kaçmış olarak geldiler;",
 [VERB("فَجَاءَ", "jaa", "m", g=["hollow-verbs", "mahmuz-verbs"], doer_after=True, pre=("fa",)), NOUN("النَّبِيُّ", "nabi", "fail"), *SALLA(),
  NOUN("وَأَبُو", "ab", "atf", "raf", sign="5", mudaf=True, pre=("wa",), of=("النَّبِيُّ", "the Prophet", "Peygamber")), NAME("بَكْرٍ", "bakr", "mi", p="،"),
  PART("وَقَدْ", "qad", "قَدْ حَرْفُ تَحْقِيقٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "قَدْ, the particle of assurance («having …»).", "«Kad» tahkîk harfi.", ["qad-harf", "al-hal-jumla-wa-rabituha"], pre=("wa-hal",)),
  VERB("فَرَّا", "farra", "mA", g=["doubled-verbs"], note=(" (" + TWO[0] + ")", " (" + TWO[1] + ")", " (" + TWO[2] + ")"),
       cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ", "; the clause is a ḥāl, in the seat of nasb", "; cümle hâl, mahallen mansûb")),
  PREPT("مِنَ", "min", H("بِـ«فَرَّا»", "«fled»", "«ferrâ»ya")), NOUN("الْمُشْرِكِينَ", "mushrik", "majr", sign="smp", p="،")]),
 SEN(4, "and they said: Boy, have you any milk to give us to drink?", "ve dediler ki: Ey çocuk, bize içirecek sütün var mı?",
 [VERB("فَقَالَا", "qala", "mA", g=["hollow-verbs"], pre=("fa",), note=(" (" + TWO[0] + ")", " (" + TWO[1] + ")", " (" + TWO[2] + ")"), cl=QALA_W, p=":"),
  YA(), NOUN("غُلَامُ", "ghulam", "munada", note=(" — نَكِرَةٌ مَقْصُودَةٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ نَصْبٍ", " — an indefinite made definite by the call, built on ḍamma in the seat of nasb", " — nekre-i maksûde, damme üzere mebnî, mahallen mansûb"), p="،"),
  PART("هَلْ", "hal-istifham", "حَرْفُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا مَحَلَّ لَهُ.", "هَلْ, the particle of a yes-or-no question, with no seat.", "«Hel» soru harfi, mahalli yoktur.", ["al-istifham"]),
  INDAKA(), MIN_Z(), NOUN("لَبَنٍ", "laban", "mubtm", "jarr", note=MUBT_Z),
  VERB("تَسْقِينَا", "saqa-water", "uy", g=["naqis-verbs"], enc="نَا", encref=TWO, hid="أَنْتَ", ref=("الْغُلَامِ", "the boy", "çocuk"),
       cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ جَرٍّ نَعْتٌ لِـ«لَبَنٍ» عَلَى لَفْظِهِ", "; the clause describes «milk», following its wording, in the seat of jarr", "; cümle lafzına uyarak «lebenin»in na'tı, mahallen mecrûr"), p="؟")]),
 SEN(5, "I said: I am trusted with them, and I am not one to give you two to drink.", "Dedim ki: Ben emanetçiyim; size içirecek değilim.",
 [VERB("فَقُلْتُ", "qala", "mtu", g=["hollow-verbs"], pre=("fa",), cl=QALA_W, p=":"),
  INNI(), NOUN("مُؤْتَمَنٌ", "mutaman", "khinna", g=["ism-maful"], p="،"),
  tok("وَلَسْتُ", "laysa", "verb", ["kana-wa-akhawatuha", "al-bariz-al-muttasil"],
      "الْوَاوُ عَاطِفَةٌ، وَلَيْسَ فِعْلٌ مَاضٍ نَاقِصٌ جَامِدٌ مَبْنِيٌّ عَلَى السُّكُونِ لِاتِّصَالِهِ بِالتَّاءِ، وَالتَّاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ رَفْعٍ اسْمُ لَيْسَ.",
      "The waw conjoins; «I am not», a defective, frozen past verb built on sukūn because the ta is attached; the ta («I») is its noun, in the seat of raf'.",
      "Vâv atıf; «lestu» nâkıs, câmid mâzî, tâ bitiştiği için sükûn üzere mebnî; tâ (ben) ismi, mahallen merfû.",
      segments=[seg("وَ", "wa", "conj"), seg("لَسْ", "laysa", "verb"), seg("تُ", "pron-1s", "pron")]),
  tok("سَاقِيَكُمَا", "saqi", "noun", ["kana-wa-akhawatuha", "ism-fail", "idafa-definiteness", "al-bariz-al-muttasil"],
      "خَبَرُ لَيْسَ مَنْصُوبٌ بِالْفَتْحَةِ الظَّاهِرَةِ عَلَى الْيَاءِ، مُضَافٌ، وَكُمَا ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ — اسْمُ فَاعِلٍ مِنْ سَقَى مُضَافٌ إِلَى مَفْعُولِهِ.",
      "The predicate of laysa, in nasb by the fatḥa seen on the ya, annexed; «you two» is the second term, in the seat of jarr — an active participle of «to give drink», annexed to its object.",
      "Leyse'nin haberi, yâ üzerinde görünen fetha ile mansûb, muzâf; «kumâ» muzâfun ileyh, mahallen mecrûr — «sekā»nın ism-i fâili, mef'ûlüne muzâf.",
      segments=[seg("سَاقِيَ", "saqi", "noun"), seg("كُمَا", "pron-2d", "pron")], punct=".")]),
 SEN(6, "The Prophet — God bless him and grant him peace — said: Have you a young ewe that the ram has not yet covered?",
     "Peygamber — Allah ona salât ve selâm etsin — dedi ki: Yanında, üzerine henüz koç aşmamış genç bir koyun var mı?",
 [QALA_AFTER(pre=("fa",)), NOUN("النَّبِيُّ", "nabi", "fail"), *SALLA(p=":"),
  PART("هَلْ", "hal-istifham", "حَرْفُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا مَحَلَّ لَهُ" + QH_NOTE[0] + ".", "هَلْ, the particle of a yes-or-no question, with no seat" + QH_NOTE[1] + ".",
       "«Hel» soru harfi, mahalli yoktur" + QH_NOTE[2] + ".", ["al-istifham"]),
  INDAKA(), MIN_Z(), NOUN("جَذَعَةٍ", "jadhaa", "mubtm", "jarr", note=MUBT_Z),
  PART("لَمْ", "lam-jazima", "حَرْفُ نَفْيٍ وَجَزْمٍ وَقَلْبٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "لَمْ, which negates, puts the verb in jazm and turns it to the past.", "«Lem» nefy, cezm ve kalb harfi.", ["jawazim-al-mudari-wal-amr-fil-kafiya"]),
  tok("يَنْزُ", "naza", "verb", ["naqis-verbs", "al-majzum-wal-shart-wal-jaza"],
      "فِعْلٌ مُضَارِعٌ مَجْزُومٌ بِـ«لَمْ» وَعَلَامَةُ جَزْمِهِ حَذْفُ حَرْفِ الْعِلَّةِ (الْوَاوِ): يَنْزُو ← لَمْ يَنْزُ — وَالْجُمْلَةُ فِي مَحَلِّ جَرٍّ نَعْتٌ لِـ«جَذَعَةٍ» عَلَى لَفْظِهِ؛ وَالْفَاعِلُ بَعْدَهُ.",
      "A present verb in jazm after لَمْ by dropping the weak letter (the waw): yanzū → lam yanzu — the clause describes «a young ewe», following its wording; its doer follows.",
      "«Lem» ile meczûm muzâri, alameti illet harfinin (vâv) hazfi: yenzû → lem yenzu — cümle lafzına uyarak «cezeatin»in na'tı; fâili sonra gelir."),
  PRON_J("عَلَيْهَا", "ala", "هَا", H("بِـ«يَنْزُ»", "«covered»", "«yenzu»ya"), ref=JD),
  NOUN("الْفَحْلُ", "lb-fahl", "fail", p="؟")]),
 SEN(7, "I said: Yes. I brought it to them, and the Prophet — God bless him and grant him peace — hobbled it, stroked the udder and prayed, and the udder filled with milk;",
     "Dedim ki: Evet. Onu onlara getirdim; Peygamber — Allah ona salât ve selâm etsin — onu bağladı, memesini sıvazladı ve dua etti; meme sütle doldu;",
 [VERB("قُلْتُ", "qala", "mtu", g=["hollow-verbs"], cl=QALA_W, p=":"),
  PART("نَعَمْ", "naam", "حَرْفُ جَوَابٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا مَحَلَّ لَهُ مِنَ الْإِعْرَابِ.", "نَعَمْ «yes», the particle of answer; it has no seat.", "«Neam» cevap harfi; mahalli yoktur.", [], p="."),
  VERB("فَأَتَيْتُهُمَا", "ata", "mtu", g=["naqis-verbs", "mahmuz-verbs"], enc="هُمَا", encref=TWO, pre=("fa",)),
  PRON_J("بِهَا", "bi", "هَا", H("بِـ«أَتَيْتُ»: أَتَاهُ بِهِ جَاءَهُ بِهِ", "«brought»: أَتَاهُ بِ to bring to", "«eteytu»ya: «etâhu bihî» ona getirmek"), ref=JD, p="،"),
  VERB("فَاعْتَقَلَهَا", "iitaqala", "m", form="form-viii-verbs", enc="هَا", encref=JD, doer_after=True, pre=("fa",)),
  NOUN("النَّبِيُّ", "nabi", "fail"), *SALLA(p="،"),
  VERB("وَمَسَحَ", "masaha", "m", hid="هُوَ", ref=NB, pre=("wa",)), NOUN("الضَّرْعَ", "dar-udder", "maful", p="،"),
  VERB("وَدَعَا", "daa", "ma", g=["naqis-verbs"], hid="هُوَ", ref=NB, pre=("wa",), p="،"),
  VERB("فَحَفَلَ", "hafala-tf", "m", doer_after=True, pre=("fa",)), NOUN("الضَّرْعُ", "dar-udder", "fail", p="؛")]),
 SEN(8, "then Abū Bakr brought him a hollowed rock, and he milked into it; Abū Bakr drank, then I drank.",
     "sonra Ebû Bekir ona oyuk bir taş getirdi; onun içine sağdı; Ebû Bekir içti, sonra ben içtim.",
 [THUMMA(), VERB("أَتَاهُ", "ata", "ma", g=["naqis-verbs", "mahmuz-verbs"], enc="هُ", encref=NB, doer_after=True),
  NOUN("أَبُو", "ab", "fail", sign="5", mudaf=True), NAME("بَكْرٍ", "bakr", "mi"),
  NOUN("بِصَخْرَةٍ", "sakhra", "majr", pre=("bi",), note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«أَتَى»", " — the phrase hangs on «brought»", " — câr-mecrûr «etâ»ya müteallik")),
  NOUN("مُتَقَعِّرَةٍ", "mutaqaira", "naat", "jarr", of=("صَخْرَةٍ", "a rock", "taş"), g=["ism-fail"], p="،"),
  VERB("فَاحْتَلَبَ", "ihtalaba", "m", form="form-viii-verbs", hid="هُوَ", ref=NB, pre=("fa",)),
  PRON_J("فِيهَا", "fi", "هَا", H("بِـ«احْتَلَبَ»", "«milked»", "«ihtelebe»ye"), ref=SK, p="،"),
  VERB("فَشَرِبَ", "shariba", "m", doer_after=True, pre=("fa",)), NOUN("أَبُو", "ab", "fail", sign="5", mudaf=True), NAME("بَكْرٍ", "bakr", "mi", p="،"),
  THUMMA(), VERB("شَرِبْتُ", "shariba", "mtu", p=".")]),
 SEN(9, "Then he said to the udder: Shrink back — and it shrank back.", "Sonra memeye: Çekil, dedi; o da çekildi.",
 [THUMMA(), QALA_HID(NB, p=None),
  NOUN("لِلضَّرْعِ", "dar-udder", "majr", pre=("li",), note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«قَالَ»", " — the phrase hangs on «said»", " — câr-mecrûr «kâle»ye müteallik"), p=":"),
  VERB("اقْلِصْ", "qalasa-ant", "amr", p="،"),
  VERB("فَقَلَصَ", "qalasa-ant", "m", hid="هُوَ", ref=DR, pre=("fa",), p=".")]),
 SEN(10, "He said: I came to him after that and said: Teach me some of this speech.", "Dedi ki: Bundan sonra yanına geldim ve: Bana bu sözden öğret, dedim.",
 [QALA_HID(IMS),
  VERB("فَأَتَيْتُهُ", "ata", "mtu", g=["naqis-verbs", "mahmuz-verbs"], enc="هُ", encref=NB, pre=("fa-isti",)),
  NOUN("بَعْدَ", "bada", "zarf", mudaf=True, note=(" — ظَرْفُ زَمَانٍ مُتَعَلِّقٌ بِـ«أَتَيْتُ»", " — an adverb of time hanging on «came»", " — «eteytu»ya müteallik zaman zarfı")),
  PART("ذٰلِكَ", "dhalika", "اسْمُ إِشَارَةٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ، وَاللَّامُ لِلْبُعْدِ، وَالْكَافُ لِلْخِطَابِ.", "«that», a demonstrative, built, the second term in the seat of jarr; the lam marks distance, the kaf address.",
       "İşaret ismi «zâlike», mebnî, muzâfun ileyh, mahallen mecrûr; lâm uzaklık, kâf hitap içindir.", ["asma-al-ishara-wa-sighuha"], pos="pron"),
  VERB("فَقُلْتُ", "qala", "mtu", g=["hollow-verbs"], pre=("fa",), cl=QALA_W, p=":"),
  tok("عَلِّمْنِي", "allama", "verb", ["form-ii-verbs", "al-bariz-al-muttasil", "ya-al-mutakallim"],
      "فِعْلُ أَمْرٍ مَبْنِيٌّ عَلَى السُّكُونِ، وَالْفَاعِلُ مُسْتَتِرٌ وُجُوبًا تَقْدِيرُهُ: أَنْتَ، وَالنُّونُ لِلْوِقَايَةِ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ.",
      "An imperative built on sukūn; its doer is the hidden «you», necessarily; the nūn guards it, and the ya («me») is its object.",
      "Sükûn üzere mebnî emir; fâili vücûben gizli «ente»; nûn vikâye, yâ (bana) mef'ûl.",
      segments=[seg("عَلِّمْ", "allama", "verb"), seg("نِي", "pron-1s", "pron")]),
  PREPT("مِنْ", "min", H("بِـ«عَلِّمْ»؛ وَمِنْ لِلتَّبْعِيضِ", "«teach»; «min» here means «some of»", "«allim»e; «min» teb'îz içindir")),
  HADHA("فِي مَحَلِّ جَرٍّ بِـ«مِنْ»", "in the seat of jarr after «min»", "«min» ile mahallen mecrûr"),
  NOUN("الْقَوْلِ", "qawl", "badal", "jarr", of=("هٰذَا", "this", "bu"), p=".")]),
 SEN(11, "He said: You are a boy who has been taught.", "Dedi ki: Sen öğretilmiş bir çocuksun.",
 [QALA_HID(NB),
  PART("إِنَّكَ", "inna", "إِنَّ حَرْفُ تَوْكِيدٍ وَنَصْبٍ، وَالْكَافُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ نَصْبٍ اسْمُهَا — وَالْجُمْلَةُ مَقُولُ الْقَوْلِ.",
       "إِنَّ «indeed», with the attached «you» its noun in the seat of nasb — the sentence is what is said.", "«İnne»; bitişik «ke» ismi, mahallen mansûb — cümle mekūlü'l-kavl.", ["inna-wa-akhawatuha", "al-bariz-al-muttasil"], enc="كَ"),
  NOUN("غُلَامٌ", "ghulam", "khinna"),
  NOUN("مُعَلَّمٌ", "muallam", "naat", "raf", of=("غُلَامٌ", "a boy", "çocuk"), g=["ism-maful"],
       note=(" — اسْمُ مَفْعُولٍ مِنْ عَلَّمَ: قَدْ عُلِّمَ وَأُلْهِمَ — وَهُنَا يَنْتَهِي الْحَدِيثُ", " — a passive participle of «to teach»: one who has been taught and given insight — here the ḥadīth ends",
             " — «allema»nın ism-i mef'ûlü: öğretilmiş, ilham olunmuş — hadis burada biter"), p=".")]),
 SEN(12, "And I took from his mouth seventy sūras, in which no one can dispute with me.", "Ve onun ağzından yetmiş sûre aldım; onlarda kimse benimle çekişemez.",
 [VERB("فَأَخَذْتُ", "akhadha", "mtu", g=["mahmuz-verbs"], pre=("fa",)),
  PREPT("مِنْ", "min", H("بِـ«أَخَذْتُ»", "«took»", "«ehaztu»ya")),
  NOUN("فِيهِ", "fam", "majr", sign="5", enc="هِ", ref=NB, note=(" — مِنَ الْأَسْمَاءِ الْخَمْسَةِ: «فَمٌ» إِذَا أُضِيفَ صَارَ «فُو، فَا، فِي»", " — one of the five nouns: «fam», annexed, becomes fū / fā / fī", " — beş isimden: «fem» muzâf olunca «fû, fâ, fî» olur")),
  NOUN("سَبْعِينَ", "sabun", "maful", sign="smp", g=["asma-al-adad-fil-kafiya"], note=(" — مُلْحَقٌ بِجَمْعِ الْمُذَكَّرِ السَّالِمِ", " — declined like the sound masculine plural", " — cem-i müzekker sâlime mülhak")),
  NOUN("سُورَةً", "sura-quran", "tamyiz", p="،"),
  LA_NAFIYA(),
  tok("يُنَازِعُنِي", "nazaa-iii", "verb", ["form-iii-verbs", "al-bariz-al-muttasil", "ya-al-mutakallim"],
      "فِعْلٌ مُضَارِعٌ مَرْفُوعٌ بِالضَّمَّةِ، وَالنُّونُ لِلْوِقَايَةِ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ، وَالْفَاعِلُ بَعْدَهُ — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ نَعْتٌ لِـ«سَبْعِينَ».",
      "A present verb in raf' by the ḍamma; the nūn guards it and the ya («me») is its object; its doer follows — the clause describes «seventy», in the seat of nasb.",
      "Damme ile merfû muzâri; nûn vikâye, yâ (beni) mef'ûl; fâili sonra gelir — cümle «seb'îne»nin na'tı, mahallen mansûb.",
      segments=[seg("يُنَازِعُ", "nazaa-iii", "verb"), seg("نِي", "pron-1s", "pron")]),
  PRON_J("فِيهَا", "fi", "هَا", H("بِـ«يُنَازِعُ»", "«dispute»", "«yunâziu»ya"), ref=("السُّوَرِ", "the sūras", "sûreler")),
  NOUN("أَحَدٌ", "ahad", "fail", p=".")]),
]
CHAPS = [S1]
NEW_GLOSS = {
 "nujud": NP("النَّجُود", "al-Nujūd — in the name ʿĀṣim ibn Abī al-Nujūd, the Kūfan Qurʾān reader", "en-Necûd — Kûfeli kurrâ Âsım b. Ebi'n-Necûd'un adında"),
 "zirr": NP("زِرّ", "Zirr — a man's name (here Zirr ibn Ḥubaysh, the Kūfan Successor)", "Zirr — erkek adı (burada Kûfeli tâbiî Zirr b. Hubeyş)"),
 "hubaysh": NP("حُبَيْش", "Ḥubaysh — a man's name (here the father of Zirr)", "Hubeyş — erkek adı (burada Zirr'in babası)"),
 "uqba": NP("عُقْبَة", "ʿUqba — a man's name (here ʿUqba ibn Abī Muʿayṭ of Quraysh)", "Ukbe — erkek adı (burada Kureyş'ten Ukbe b. Ebî Muayt)"),
 "muayt": NP("مُعَيْط", "Muʿayṭ — in the name ʿUqba ibn Abī Muʿayṭ", "Muayt — Ukbe b. Ebî Muayt adında", level=5),
 "mutaman": NN("مُؤْتَمَن", "أ م ن", "entrusted, one in whose keeping a thing is put (passive participle of اِئْتَمَنَ)", "emanet bırakılmış, kendisine güvenilen («i'temene»nin ism-i mef'ûlü)", level=5),
 "jadhaa": NN("جَذَعَة", "ج ذ ع", "a young ewe (in her second year)", "genç dişi koyun (ikinci yaşında)", level=5),
 "naza": NV("نَزَا", "ن ز و", "I", "to leap; (of a male animal) to cover (نَزَا عَلَيْهَا)", "sıçramak; (erkek hayvan) aşmak", level=5),
 "iitaqala": NV("اِعْتَقَلَ", "ع ق ل", "VIII", "to hobble (an animal) — to hold its leg to milk it", "(hayvanı sağmak için) bacağını tutup bağlamak", level=5),
 "dar-udder": NN("ضَرْع", "ض ر ع", "an udder", "meme (hayvan memesi)", level=5),
 "mutaqaira": NN("مُتَقَعِّر", "ق ع ر", "hollowed, deep-bottomed (active participle of تَقَعَّرَ)", "oyuk, çukur («tekaara»nın ism-i fâili)", level=5),
 "ihtalaba": NV("اِحْتَلَبَ", "ح ل ب", "VIII", "to milk (an animal) for oneself", "sağmak (kendisi için)", level=5),
 "muallam": NN("مُعَلَّم", "ع ل م", "taught, one who has been taught (passive participle of عَلَّمَ)", "öğretilmiş («allema»nın ism-i mef'ûlü)", level=5),
 "sura-quran": NN("سُورَة", "س و ر", "a sūra, a chapter of the Qurʾān", "sûre"),
 "nazaa-iii": NV("نَازَعَ", "ن ز ع", "III", "to dispute with someone, to contend over a thing", "biriyle çekişmek, bir şeyde ihtilafa düşmek", level=5),
}
V_NEW = {
 "naza": SG.naqis1("nasara", "نَاقِصٌ وَاوِيٌّ", "w", "نَزَ", "نْز", "u", "اُنْز", "نَزْو", "نَازٍ", None, None, None, "نَزَا يَنْزُو نَزْوًا: وَثَبَ؛ وَنَزَا الْفَحْلُ عَلَى الْأُنْثَى."),
 "iitaqala": SG.derived(SG.B8, SG.W8, "َ", "اِعْتَقَل", "عْتَقِل", "اِعْتَقِل", "اِعْتِقَال", "مُعْتَقِل", "مُعْتَقَل", "اُعْتُقِلَ", "يُعْتَقَلُ", "مِنْ بَابِ الِافْتِعَالِ: اعْتَقَلَ الشَّاةَ: وَضَعَ رِجْلَهَا بَيْنَ سَاقِهِ وَفَخِذِهِ لِيَحْلُبَهَا."),
 "ihtalaba": SG.derived(SG.B8, SG.W8, "َ", "اِحْتَلَب", "حْتَلِب", "اِحْتَلِب", "اِحْتِلَاب", "مُحْتَلِب", "مُحْتَلَب", "اُحْتُلِبَ", "يُحْتَلَبُ", "مِنْ بَابِ الِافْتِعَالِ: احْتَلَبَ الشَّاةَ: حَلَبَهَا لِنَفْسِهِ."),
 "nazaa-iii": SG.derived(SG.B3, SG.W3, "ُ", "نَازَع", "نَازِع", "نَازِع", "مُنَازَعَة", "مُنَازِع", "مُنَازَع", "نُوزِعَ", "يُنَازَعُ", "مِنْ بَابِ الْمُفَاعَلَةِ: نَازَعَهُ فِي الْأَمْرِ: خَاصَمَهُ فِيهِ."),
}
GLOSS_HERE = {"affan": ("ʿAffān — here ʿAffān ibn Muslim al-Ṣaffār of Baṣra", "Affân — burada Basralı Affân b. Müslim es-Saffâr"),
              "muslim-name": ("Muslim — here the father of ʿAffān", "Müslim — burada Affân'ın babası"),
              "hammad-name": ("Ḥammād — here Ḥammād ibn Salama of Baṣra", "Hammâd — burada Basralı Hammâd b. Seleme"),
              "salama-name": ("Salama — here the father of Ḥammād ibn Salama", "Seleme — burada Hammâd b. Seleme'nin babası"),
              "asim-name": ("ʿĀṣim — here ʿĀṣim ibn Abī al-Nujūd, the Qurʾān reader", "Âsım — burada kurrâ Âsım b. Ebi'n-Necûd"),
              "masud-name": ("Masʿūd — here the father of ʿAbd Allāh ibn Masʿūd", "Mes'ûd — burada Abdullah b. Mes'ûd'un babası"),
              "bakr": ("Bakr — in the kunya «Abū Bakr»", "Bekir — «Ebû Bekir» künyesinde"),
              "hafala-tf": ("(of an udder) to fill with milk", "(meme) sütle dolmak"),
              "qalasa-ant": ("to shrink back, draw up (of an udder emptied)", "çekilmek, büzülmek (boşalan meme)"),
              "lb-fahl": ("a male (here the ram)", "erkek hayvan (burada koç)"),
              "ghulam": ("boy, young lad", "oğlan, delikanlı"),
              "salla": ("of God, to bless (صَلَّى اللهُ عَلَيْهِ)", "Allah için: salât etmek (sallallâhu aleyhi)")}
HOCA = [QH_HOCA,
        ("«يَنْزُ» — jazm by dropping the waw of «يَنْزُو»; the e-text «ينز» allows only this reading", "«yenzu» — «yenzû»nun vâvının hazfiyle cezm; e-metin «ينز» yalnız bu okumaya izin verir"),
        ("«عقبة ابن أبي معيط» — the e-text keeps the alif of «ابن» between the two names; KEPT", "«Ukbe ibn Ebî Muayt» — e-metin iki ad arasında «ibn»in elifini korur; bırakıldı"),
        ("«لَسْتُ سَاقِيَكُمَا» — the participle annexed to its object", "«lestu sâkıyekumâ» — ism-i fâil mef'ûlüne muzâf"),
        ("«يُنَازِعُنِي فِيهَا أَحَدٌ» — taken as describing «سَبْعِينَ»; a fresh clause is also possible", "«yunâziunî fîhâ ehadun» — «seb'îne»nin na'tı alındı; yeni cümle de olabilir")]
MANIFEST = manifest_tabaqat(SLUG, 4, {"ar": "إِنَّكَ غُلَامٌ مُعَلَّمٌ", "en": "You Are a Boy Who Has Been Taught", "tr": "Sen Öğretilmiş Bir Çocuksun"},
  {"ar": "ابْنُ مَسْعُودٍ رَاعِيَ غَنَمٍ", "en": "Ibn Masʿūd the shepherd boy", "tr": "Çoban çocuk İbn Mes'ûd"}, "sahaba",
  "ʿAbd Allāh ibn Masʿūd's entry, vol. 3, printed p. 111 (Shamela p. 789)", "Abdullah b. Mes'ûd maddesi, cilt 3, matbû s. 111 (Şâmile s. 789)",
  "تَرْجَمَةُ عَبْدِ اللهِ بْنِ مَسْعُودٍ، الْجُزْءُ ٣، ص ١١١ (الشَّامِلَةُ ص ٧٨٩)",
  "Ibn Masʿūd's khabar whole, from «قال: أخبرنا عفان بن مسلم» to «لا ينازعني فيها أحد.»", "İbn Mes'ûd'un haberinin tamamı, «قال: أخبرنا عفان بن مسلم»den «لا ينازعني فيها أحد.»a kadar",
  "خَبَرُ ابْنِ مَسْعُودٍ كُلُّهُ، مِنْ «قَالَ: أَخْبَرَنَا عَفَّانُ بْنُ مُسْلِمٍ» إِلَى «لَا يُنَازِعُنِي فِيهَا أَحَدٌ»",
  kept=[("«ابن» بِأَلِفِهِ فِي «عُقْبَةَ ابْنِ أَبِي مُعَيْطٍ» كَمَا فِي النَّصِّ الْإِلِكْتُرُونِيِّ", "«ابن» with its alif in «ʿUqba ibn Abī Muʿayṭ», as the e-text writes it", "«Ukbe ibn Ebî Muayt»ta «ابن» e-metindeki gibi elifiyle"),
        ("عَلَامَاتُ التَّرْقِيمِ الشَّاذَّةُ «:، … ؟،» مِنَ النَّصِّ الْإِلِكْتُرُونِيِّ وَلَيْسَتْ كَلِمَاتٍ، فَوُضِعَ مَكَانَهَا تَرْقِيمٌ عَادِيٌّ", "the e-text's odd punctuation «:، … ؟،» round the Prophet's question is not words and is set as ordinary punctuation", "Peygamber'in sorusunun etrafındaki tuhaf noktalama «:، … ؟،» kelime değildir; olağan noktalamayla verildi")],
  hoca=HOCA, extra_en=QH_EXTRA[0], extra_tr=QH_EXTRA[1], extra_ar=QH_EXTRA[2])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW_GLOSS, MANIFEST, GLOSS_HERE, V_NEW=V_NEW)
