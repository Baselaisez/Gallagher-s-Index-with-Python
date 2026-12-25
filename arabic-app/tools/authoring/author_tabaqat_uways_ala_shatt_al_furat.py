"""Author content/samples/tabaqat-uways-ala-shatt-al-furat — «أُوَيْسٌ عَلَى شَطِّ الْفُرَاتِ», the shelf «مِنَ الطَّبَقَاتِ الْكُبْرَى» (v372-STO; the v371-A kit).

RECEIVED TEXT: Ibn Saʿd, al-Ṭabaqāt al-kubrā (ed. ʿAṭā; Shamela 1686), the Successors of Kūfa, Uways al-Qaranī's entry, vol. 6 p. 207 (Shamela
p. 2139): Harim ibn Ḥayyān's khabar whole, isnād included — «قال: أخبرنا الفضل بن دكين» … «وليس له حديث عن أحد.». Imported verbatim in v371-I.
The exact passage: research/sources/tabaqat-uways-ala-shatt-al-furat-src.txt. No correction. Every vowel is ours EXCEPT the two Qurʾān quotations,
which the e-text prints vowelled: their marks are kept and completed in the house way (the fatḥa before a long alif, «حمٓ» with the muṣḥaf's
madda). The edition's references «الدخان: ١ - ٣» and «الدخان: ٦» are the editor's, not Ibn Saʿd's, and are left out (EDITOR_REFS in the kit).
The istiʿādha and both quotations are marked with the manifest's references (QH).
Run: python3 tools/authoring/author_tabaqat_uways_ala_shatt_al_furat.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from imports371_common import *

SLUG = "tabaqat-uways-ala-shatt-al-furat"
Q1, Q2, ISTI = QH(SLUG, 0), QH(SLUG, 1), QH(SLUG, 2)
AKH = H("بِـ«أَخْبَرَنَا»", "«told us»", "«ahberanâ»ya")
HDN = H("بِـ«حَدَّثَنَا»", "«told us»", "«haddesenâ»ya")
HDI = H("بِـ«حَدَّثَنِي»", "«told me»", "«haddesenî»ye")
HR = ("هَرِمِ بْنِ حَيَّانَ", "Harim ibn Ḥayyān", "Herim b. Hayyân")
UW = ("أُوَيْسٍ", "Uways", "Üveys")
ALLAHU = ("اللهِ", "God", "Allah")
THUMMA = lambda: PART("ثُمَّ", "thumma", "حَرْفُ عَطْفٍ لِلتَّرْتِيبِ وَالتَّرَاخِي مَبْنِيٌّ عَلَى الْفَتْحِ.", "ثُمَّ «then», a conjunction of order with an interval.", "«Sümme» tertip ve terâhî için atıf harfi.", ["atf-nasaq"])
def NOTE_Q(t, q):
    """the QH note on a quotation's first token"""
    t["irab"]["ar"] = t["irab"]["ar"].rstrip(".") + q[0][0] + "."
    t["irab"]["en"] = t["irab"]["en"].rstrip(".") + q[0][1] + "."
    t["irab"]["tr"] = t["irab"]["tr"].rstrip(".") + q[0][2] + "."
    return t
def KAYFA_ANTA(p="؟"):
    return [PART("كَيْفَ", "kayfa", "اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ خَبَرٌ مُقَدَّمٌ.", "A question noun «how?», built on fatḥa, in the seat of raf' as the khabar put first.",
                 "Soru ismi «keyfe», fetha üzere mebnî, öne alınmış haber, mahallen merfû.", ["al-istifham", "mubtada-khabar"], pos="noun"),
            PART("أَنْتَ", "anta", "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ مُؤَخَّرٌ.", "A detached pronoun «you», built, in the seat of raf' as the mubtadaʾ put last.",
                 "Munfasıl zamir «ente», mebnî, sonraya bırakılmış mübtedâ, mahallen merfû.", ["mubtada-khabar"], pos="pron")]
def YA_AKHI(p="؟"):
    return [YA(), NOUN("أَخِي", "akh", "munada", sign="ya", enc="ي", ref=("هَرِمٍ", "Harim", "Herim"),
                       note=(" — مُنَادًى مُضَافٌ إِلَى يَاءِ الْمُتَكَلِّمِ", " — a vocative annexed to the speaker's ya", " — mütekellim yâsına muzâf münâdâ"), p=p)]
TITLES = [{"ar": "أُوَيْسٌ عَلَى شَطِّ الْفُرَاتِ", "en": "Uways on the bank of the Euphrates", "tr": "Fırat kıyısında Üveys"}]
S1 = [
 SEN(1, "He said: al-Faḍl ibn Dukayn told us; he said: Sayf ibn Hārūn al-Burjumī told us, from Manṣūr, from Muslim ibn Sābūr, who said:",
     "Dedi ki: Bize el-Fadl b. Dükeyn haber verdi; dedi ki: Bize Seyf b. Hârûn el-Bürcümî, Mansûr'dan, o Müslim b. Sâbûr'dan anlattı; o dedi ki:",
 [QALA_HID(IBN_SAD), ISNAD_AKHBARANA(), NAME("الْفَضْلُ", "fadl-alam", "fail"), BN("raf", ("الْفَضْلُ", "al-Faḍl", "el-Fadl")), NAME("دُكَيْنٍ", "dukayn", "mi"),
  QALA_HID(("الْفَضْلِ بْنِ دُكَيْنٍ", "al-Faḍl ibn Dukayn", "el-Fadl b. Dükeyn")),
  ISNAD_HADDATHANA(), NAME("سَيْفُ", "sayf-name-amr", "fail", note=NT), BN("raf", ("سَيْفُ", "Sayf", "Seyf")), NAME("هَارُونَ", "harun", "mi", dipt="ujma"),
  NOUN("الْبُرْجُمِيُّ", "burjumi", "naat", "raf", of=("سَيْفُ", "Sayf", "Seyf"), note=(" — نِسْبَةٌ إِلَى الْبَرَاجِمِ مِنْ تَمِيمٍ", " — the nisba of al-Barājim of Tamīm", " — Temîm'den Berâcim'e nisbet")),
  AN(hang=HDN), NAME("مَنْصُورٍ", "mansur-name", "majr", by="عَنْ"),
  AN(hang=HDN), NAME("مُسْلِمِ", "muslim-name", "majr", by="عَنْ", note=NT), BN("jarr", ("مُسْلِمِ", "Muslim", "Müslim")), NAME("سَابُورَ", "sabur-name", "mi", dipt="ujma"),
  QALA_HID(("مُسْلِمِ بْنِ سَابُورَ", "Muslim ibn Sābūr", "Müslim b. Sâbûr"))]),
 SEN(2, "A shaykh of the Banū Ḥarām told me, from Harim ibn Ḥayyān al-ʿAbdī, who said:", "Bana Benî Harâm'dan bir şeyh, Herim b. Hayyân el-Abdî'den anlattı; o dedi ki:",
 [HADDATHANI(), NOUN("شَيْخٌ", "shaykh", "fail"),
  PREPT("مِنْ", "min", H("بِمَحْذُوفٍ نَعْتٍ لِـ«شَيْخٌ»", "an omitted adjective of «a shaykh»", "«şeyhun»un mahzûf na'tına")),
  NOUN("بَنِي", "ibn", "majr", by="مِنْ", sign="bn", mudaf=True, note=(" — جَمْعُ «ابْن»، وَحُذِفَتْ نُونُهُ لِلْإِضَافَةِ", " — the plural of ibn, its nūn dropped before the annexed name", " — «ibn»in çoğulu; izâfet sebebiyle nûnu düştü")),
  NAME("حَرَامٍ", "haram-tribe", "mi"),
  AN(hang=HDI), NAME("هَرِمِ", "harim", "majr", by="عَنْ", note=NT), BN("jarr", ("هَرِمِ", "Harim", "Herim")), NAME("حَيَّانَ", "hayyan", "mi", dipt="nun"),
  NOUN("الْعَبْدِيِّ", "abdi", "naat", "jarr", of=("هَرِمِ", "Harim", "Herim"), note=(" — نِسْبَةٌ إِلَى عَبْدِ الْقَيْسِ", " — the nisba of ʿAbd al-Qays", " — Abdülkays'a nisbet")),
  QALA_HID(HR)]),
 SEN(3, "I came from Baṣra and met Uways al-Qaranī on the bank of the Euphrates, without sandals, and I said: How are you, my brother? How are you, Uways?",
     "Basra'dan geldim; Fırat kıyısında yalınayak Üveys el-Karanî ile karşılaştım ve dedim ki: Nasılsın kardeşim? Nasılsın ey Üveys?",
 [VERB("قَدِمْتُ", "qadima", "mtu", cl=(" — وَالْجُمْلَةُ مَقُولُ الْقَوْلِ", "; the clause is what is said", "; cümle mekūlü'l-kavl")),
  PREPT("مِنَ", "min", H("بِـ«قَدِمْتُ»", "«came»", "«kadimtu»ya")), NAME("الْبَصْرَةِ", "al-basra", "majr", by="مِنْ"),
  VERB("فَلَقِيتُ", "laqiya", "mtu", g=["naqis-verbs"], pre=("fa",)),
  NAME("أُوَيْسًا", "uways", "maful"), NOUN("الْقَرَنِيَّ", "qarani", "naat", "nasb", of=("أُوَيْسًا", "Uways", "Üveys"), note=(" — نِسْبَةٌ إِلَى قَرَنٍ مِنْ مُرَادٍ", " — the nisba of Qaran, a clan of Murād", " — Murâd'dan Karan'a nisbet")),
  PREPT("عَلَى", "ala", H("بِـ«لَقِيتُ»", "«met»", "«lakītu»ya")), NOUN("شَطِّ", "shatt", "majr", by="عَلَى", mudaf=True), NAME("الْفُرَاتِ", "furat", "mi"),
  NOUN("بِغَيْرِ", "ghayr", "majr", pre=("bi",), mudaf=True, note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِمَحْذُوفٍ حَالٍ مِنْ «أُوَيْسًا»", " — the phrase hangs on an omitted ḥāl of «Uways»", " — câr-mecrûr «Üveysen»den mahzûf hâle müteallik")),
  NOUN("حِذَاءٍ", "hidhaa-shoe", "mi", p="،"),
  VERB("فَقُلْتُ", "qala", "mtu", g=["hollow-verbs"], pre=("fa",), cl=QALA_W, p=":"),
  *KAYFA_ANTA(), *YA_AKHI(), *KAYFA_ANTA(), YA(),
  NAME("أُوَيْسُ", "uways", "munada", note=(" — عَلَمٌ مُفْرَدٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ نَصْبٍ", " — a single proper name, built on ḍamma in the seat of nasb", " — müfred alem, damme üzere mebnî, mahallen mansûb"), p="؟")]),
 SEN(4, "He said to me: How are you, my brother? I said: Tell me something (of ḥadīth).", "Bana: Nasılsın kardeşim? dedi. Dedim ki: Bana (hadis) anlat.",
 [VERB("فَقَالَ", "qala", "m", g=["hollow-verbs"], hid="هُوَ", ref=UW, pre=("fa",)), PRON_J("لِي", "li", "ي", H("بِـ«قَالَ»", "«said»", "«kâle»ye"), ref=HR, p=":"),
  *KAYFA_ANTA(), *YA_AKHI(),
  VERB("قُلْتُ", "qala", "mtu", g=["hollow-verbs"], cl=QALA_W, p=":"),
  tok("حَدِّثْنِي", "haddatha", "verb", ["form-ii-verbs", "al-bariz-al-muttasil", "ya-al-mutakallim"],
      "فِعْلُ أَمْرٍ مَبْنِيٌّ عَلَى السُّكُونِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ وُجُوبًا تَقْدِيرُهُ: أَنْتَ، وَالنُّونُ لِلْوِقَايَةِ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ.",
      "An imperative built on sukūn; its doer is the hidden «you», necessarily; the nūn guards it, and the ya («me») is its object.",
      "Sükûn üzere mebnî emir; fâili vücûben gizli «ente»; nûn vikâye, yâ (bana) mef'ûl.", punct=".",
      segments=[seg("حَدِّثْ", "haddatha", "verb"), seg("نِي", "pron-1s", "pron")])]),
 SEN(5, "He said: I am loath to open this door — he meant, upon myself — to be a teller of ḥadīth, or a storyteller, or one who gives fatwās.",
     "Dedi ki: Bu kapıyı — yani kendime — açmaktan, muhaddis, kıssacı ya da müftü olmaktan hoşlanmam.",
 [QALA_HID(UW), INNI(),
  VERB("أَكْرَهُ", "kariha", "u", hid="أَنَا", ref=UW, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ «إِنَّ»", "; the clause is the predicate of inna", "; cümle inne'nin haberi")),
  PART("أَنْ", "an-masdariyya", "حَرْفٌ مَصْدَرِيٌّ وَنَصْبٍ — وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«أَكْرَهُ».", "أَنْ, which makes a maṣdar and puts the verb in nasb — the maṣdar is the object of «I am loath».",
       "«En» masdar ve nasb harfi — masdar «ekrahu»nun mef'ûlü, mahallen mansûb.", ["an-masdariyya"]),
  VERB("أَفْتَحَ", "fataha", "us", hid="أَنَا", ref=UW),
  HADHA("فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ", "in the seat of nasb as the object", "mahallen mansûb mef'ûl"), NOUN("الْبَابَ", "bab", "badal", "nasb", of=("هٰذَا", "this", "bu"), p="—"),
  VERB("يَعْنِي", "ana-mean", "uy", g=["naqis-verbs", "jumla-mutarida"], hid="هُوَ", ref=UW,
       cl=(" — وَالْجُمْلَةُ مُعْتَرِضَةٌ تَفْسِيرِيَّةٌ مِنْ كَلَامِ الرَّاوِي لَا مَحَلَّ لَهَا، وَمَا بَعْدَهَا مَقُولُهُ", "; the clause is the narrator's gloss set in between, with no seat; what follows is what he meant", "; cümle râvînin açıklayıcı ara sözü, mahalli yoktur")),
  PREPT("عَلَى", "ala", H("بِـ«أَفْتَحَ»", "«open»", "«eftaha»ya")),
  NOUN("نَفْسِي", "nafs", "majr", by="عَلَى", sign="ya", enc="ي", ref=UW, p="—"),
  PART("أَنْ", "an-masdariyya", "حَرْفٌ مَصْدَرِيٌّ وَنَصْبٍ — وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ نَصْبٍ بَدَلٌ مِنْ «هٰذَا الْبَابَ»: يُفَسِّرُ الْبَابَ.", "أَنْ, which makes a maṣdar and puts the verb in nasb — the maṣdar is a substitute for «this door», in nasb: it says what the door is.",
       "«En» masdar ve nasb harfi — masdar «hâze'l-bâbe»den bedel, mahallen mansûb: kapının ne olduğunu açıklar.", ["an-masdariyya", "badal"]),
  VERB("أَكُونَ", "kana", "us", form="kana-wa-akhawatuha", g=["hollow-verbs"], hid="أَنَا", ref=UW, note=(" — نَاقِصٌ، وَاسْمُهُ الضَّمِيرُ الْمُسْتَتِرُ", " — defective; its noun is the hidden «I»", " — nâkıs; ismi gizli «ene»")),
  NOUN("مُحَدِّثًا", "muhaddith", "khk", g=["ism-fail"]),
  PART("أَوْ", "aw", "حَرْفُ عَطْفٍ لِلتَّقْسِيمِ مَبْنِيٌّ عَلَى السُّكُونِ.", "أَوْ «or», a conjunction of division.", "«Ev» taksim için atıf harfi.", ["atf-nasaq"]),
  NOUN("قَاصًّا", "qass", "atf", "nasb", of=("مُحَدِّثًا", "a teller of ḥadīth", "muhaddis"), g=["ism-fail"]),
  PART("أَوْ", "aw", "حَرْفُ عَطْفٍ لِلتَّقْسِيمِ مَبْنِيٌّ عَلَى السُّكُونِ.", "أَوْ «or», a conjunction of division.", "«Ev» taksim için atıf harfi.", ["atf-nasaq"]),
  NOUN("مُفْتِيًا", "mufti", "atf", "nasb", of=("مُحَدِّثًا", "a teller of ḥadīth", "muhaddis"), g=["ism-fail"], note=(" — اسْمٌ مَنْقُوصٌ ظَهَرَتِ الْفَتْحَةُ عَلَى يَائِهِ", " — a manqūṣ noun: the fatḥa shows on its ya", " — menkūs isim: fetha yâsında görünür"), p=".")]),
 SEN(6, "Then he took my hand and wept.", "Sonra elimi tuttu ve ağladı.",
 [THUMMA(), VERB("أَخَذَ", "akhadha", "m", g=["mahmuz-verbs"], hid="هُوَ", ref=UW),
  NOUN("بِيَدِي", "yad", "majr", pre=("bi",), sign="ya", enc="ي", ref=HR, note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«أَخَذَ»", " — the phrase hangs on «took»", " — câr-mecrûr «ehaze»ye müteallik")),
  VERB("فَبَكَى", "baka", "ma", g=["naqis-verbs"], hid="هُوَ", ref=UW, pre=("fa",), p=".")]),
 SEN(7, "He said: I said: Then recite to me.", "Dedi ki: Dedim ki: Öyleyse bana (Kur'an) oku.",
 [QALA_HID(HR, p=None), VERB("قُلْتُ", "qala", "mtu", g=["hollow-verbs"], cl=QALA_W, p=":"),
  VERB("فَاقْرَأْ", "qaraa", "amr", g=["mahmuz-verbs"], pre=("fa",), note=(" — وَالْفَاءُ هُنَا رَابِطَةٌ لِجَوَابِ شَرْطٍ مُقَدَّرٍ: إِذَا كَرِهْتَ التَّحْدِيثَ فَاقْرَأْ", " — the fa answers an understood condition: «if you will not relate, then recite»", " — fâ takdîrî bir şartın cevabını bağlar: «anlatmayacaksan oku»")),
  PRON_J("عَلَيَّ", "ala", "يَّ", H("بِـ«اقْرَأْ»", "«recite»", "«ikra'»ya"), ref=HR, p=".")]),
 SEN(8, "He said: I seek refuge in God, the All-Hearing, the All-Knowing, from the accursed Satan: «Ḥā Mīm. By the clear Book! We sent it down on a blessed night — We have ever been warning.»",
     "Dedi ki: Her şeyi işiten, her şeyi bilen Allah'a, kovulmuş şeytandan sığınırım: «Hâ Mîm. Apaçık Kitab'a andolsun ki Biz onu mübarek bir gecede indirdik; şüphesiz Biz uyarıcılarız.»",
 [QALA_HID(UW),
  NOTE_Q(VERB("أَعُوذُ", "adha-refuge", "u", g=["hollow-verbs"], hid="أَنَا", ref=UW), ISTI),
  tok("بِاللهِ", "bi", "prep", ["huruf-jarr"], "الْبَاءُ حَرْفُ جَرٍّ، وَلَفْظُ الْجَلَالَةِ مَجْرُورٌ بِالْكَسْرَةِ — وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«أَعُوذُ».",
      "The ba is a jarr letter; the name of God in jarr — the phrase hangs on «I seek refuge».", "Bâ cer harfi; lafza-i celâl mecrûr — câr-mecrûr «eûzu»ya müteallik.",
      segments=[seg("بِ", "bi", "prep"), seg("اللهِ", "allah", "propn")]),
  NOUN("السَّمِيعِ", "samii", "naat", "jarr", of=ALLAHU), NOUN("الْعَلِيمِ", "alim", "naat", "jarr", of=ALLAHU, note=(" — نَعْتٌ ثَانٍ", " — a second adjective", " — ikinci na't")),
  PREPT("مِنَ", "min", H("بِـ«أَعُوذُ»", "«I seek refuge»", "«eûzu»ya")), NOUN("الشَّيْطَانِ", "shaytan", "majr", by="مِنْ"),
  NOUN("الرَّجِيمِ", "rajim", "naat", "jarr", of=("الشَّيْطَانِ", "Satan", "şeytan"), p=":"),
  *QURAN([
   NOTE_Q(tok("حمٓ", "ha-mim", "noun", ["al-mabni-wal-mudmar"], "حُرُوفٌ مُقَطَّعَةٌ تُقْرَأُ بِأَسْمَائِهَا، لَا مَحَلَّ لَهَا مِنَ الْإِعْرَابِ — وَاللهُ أَعْلَمُ بِمُرَادِهِ بِهَا.",
       "Separate letters read by their names; they have no place in the iʿrāb — God knows best what He meant by them.", "Harfleri adlarıyla okunan mukattaa harfleri; i'râbda yerleri yoktur — murâdını Allah bilir.", punct="،"), Q1),
   tok("وَالْكِتَابِ", "kitab", "noun", ["huruf-al-qasam-fil-kafiya", "huruf-jarr"],
       "الْوَاوُ حَرْفُ قَسَمٍ وَجَرٍّ، وَالْكِتَابِ مُقْسَمٌ بِهِ مَجْرُورٌ بِالْكَسْرَةِ — وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِفِعْلٍ مَحْذُوفٍ تَقْدِيرُهُ: أُقْسِمُ.",
       "The waw of the oath, a jarr letter; «the Book», sworn by, in jarr — the phrase hangs on an omitted «I swear».", "Kasem vâvı, cer harfi; «Kitap» kendisiyle yemin edilen, mecrûr — gizli «uksimu»ya müteallik.",
       segments=[seg("وَ", "wa-qasam", "part"), seg("الْكِتَابِ", "kitab", "noun")]),
   NOUN("الْمُبِينِ", "mubin", "naat", "jarr", of=("الْكِتَابِ", "the Book", "Kitap"), g=["ism-fail"], p="،"),
   PART("إِنَّا", "inna", "إِنَّ حَرْفُ تَوْكِيدٍ وَنَصْبٍ، وَنَا ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ اسْمُهَا — وَالْجُمْلَةُ جَوَابُ الْقَسَمِ لَا مَحَلَّ لَهَا.",
        "إِنَّ with «nā» («We»), its noun in the seat of nasb — the sentence answers the oath and has no seat.", "«İnne» ve «nâ» (Biz) ismi, mahallen mansûb — cümle kasemin cevabı, mahalli yoktur.", ["inna-wa-akhawatuha", "al-bariz-al-muttasil"], enc="نَا"),
   VERB("أَنْزَلْنَاهُ", "anzala", "mna", form="form-iv-verbs", enc="هُ", encref=("الْقُرْآنِ", "the Qurʾān", "Kur'an"), cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ «إِنَّ»", "; the clause is the predicate of inna", "; cümle inne'nin haberi")),
   PREPT("فِي", "fi", H("بِـ«أَنْزَلْنَا»", "«We sent down»", "«enzelnâ»ya")), NOUN("لَيْلَةٍ", "layla", "majr", by="فِي"),
   NOUN("مُبَارَكَةٍ", "mubarak", "naat", "jarr", of=("لَيْلَةٍ", "a night", "gece"), g=["ism-maful"], p="،"),
   PART("إِنَّا", "inna", "إِنَّ حَرْفُ تَوْكِيدٍ وَنَصْبٍ، وَنَا ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ اسْمُهَا — وَالْجُمْلَةُ اسْتِئْنَافِيَّةٌ لَا مَحَلَّ لَهَا.",
        "إِنَّ with «nā» («We»), its noun in the seat of nasb — the sentence resumes, with no seat.", "«İnne» ve «nâ» (Biz) ismi — cümle isti'nâfiyye, mahalli yoktur.", ["inna-wa-akhawatuha", "al-bariz-al-muttasil"], enc="نَا"),
   KUNNA(cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ «إِنَّ»", "; the clause is the predicate of inna", "; cümle inne'nin haberi")),
   NOUN("مُنْذِرِينَ", "mundhir", "khk", sign="smp", g=["ism-fail"], p=".")]),
 ]),
 SEN(9, "until he reached: that He is «the All-Hearing, the All-Knowing».", "Ta ki: O, «her şeyi işiten, her şeyi bilendir» (âyetine) ulaştı.",
 [PART("حَتَّى", "hatta", "حَرْفُ ابْتِدَاءٍ وَغَايَةٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا عَمَلَ لَهُ، دَخَلَ عَلَى الْجُمْلَةِ الْفِعْلِيَّةِ.", "حَتَّى «until», here a particle of a new start marking the end point, governing nothing: a verbal clause follows.",
        "«Hattâ» ibtidâ ve gâyet harfi, amel etmez; fiil cümlesine girmiştir.", ["ila-hatta-fi-wal-ba-fil-kafiya"]),
  VERB("بَلَغَ", "balagha", "m", hid="هُوَ", ref=UW, note=(" — أَيْ: فِي قِرَاءَتِهِ", " — in his reciting", " — okuyuşunda")),
  PART("أَنَّهُ", "anna", "أَنَّ حَرْفُ تَوْكِيدٍ وَنَصْبٍ، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ نَصْبٍ اسْمُهَا يَعُودُ عَلَى اللهِ — وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«بَلَغَ»: بَلَغَ قَوْلَهُ «إِنَّهُ هُوَ السَّمِيعُ الْعَلِيمُ».",
       "أَنَّ «that», with «He» (God) its noun in the seat of nasb — the maṣdar it makes is the object of «reached»: he reached the words «He is the All-Hearing…».",
       "«Enne»; hâ (Allah) ismi, mahallen mansûb — te'vîlî masdar «belağa»nın mef'ûlü: «innehû huve's-semîu'l-alîm» sözüne ulaştı.", ["inna-wa-akhawatuha"], enc="هُ"),
  PART("هُوَ", "huwa", "ضَمِيرُ فَصْلٍ مَبْنِيٌّ عَلَى الْفَتْحِ لَا مَحَلَّ لَهُ مِنَ الْإِعْرَابِ.", "A pronoun of separation (ḍamīr al-faṣl), built, with no seat: it marks what follows as the predicate.",
       "Fasl zamiri «huve», mebnî, i'râbta mahalli yoktur: sonrakinin haber olduğunu gösterir.", ["damir-fasl"], pos="pron"),
  *QURAN([NOTE_Q(NOUN("السَّمِيعُ", "samii", "khinna-anna"), Q2),
          NOUN("الْعَلِيمُ", "alim", "khinna-anna", note=(" — خَبَرٌ ثَانٍ", " — a second predicate", " — ikinci haber"), p=".")]),
 ]),
 SEN(10, "He said: Then he fainted, and then he came to.", "Dedi ki: Sonra bayıldı, ardından ayıldı.",
 [QALA_HID(HR, p=None),
  VERB("فَغُشِيَ", "ghashiya", "p", g=["naqis-verbs"], pre=("fa",), note=(" — وَنَائِبُ الْفَاعِلِ الْجَارُّ وَالْمَجْرُورُ بَعْدَهُ: غُشِيَ عَلَيْهِ: أُغْمِيَ عَلَيْهِ", " — its deputy doer is the phrase after it: «he was overcome», he fainted", " — nâib-i fâili sonraki câr-mecrûr: «bayıldı»"),
       cl=(" — وَالْجُمْلَةُ مَقُولُ الْقَوْلِ", "; the clause is what is said", "; cümle mekūlü'l-kavl")),
  PRON_J("عَلَيْهِ", "ala", "هِ", ref=UW, role=("، وَالْجَارُّ وَالْمَجْرُورُ فِي مَحَلِّ رَفْعٍ نَائِبُ فَاعِلٍ", "; the phrase stands in the seat of raf' as the deputy doer", "; câr-mecrûr mahallen merfû nâib-i fâil"), p="،"),
  THUMMA(), VERB("أَفَاقَ", "afaqa", "m", form="form-iv-verbs", g=["hollow-verbs"], hid="هُوَ", ref=UW, p=".")]),
 SEN(11, "Then he said: Solitude is dearer to me.", "Sonra dedi ki: Yalnızlık bana daha sevimlidir.",
 [THUMMA(), QALA_HID(UW), NOUN("الْوَحْدَةُ", "wahda-loneliness", "mubt"),
  NOUN("أَحَبُّ", "ahabb", "khabar", dipt="wasf", g=["ism-tafdil"]),
  PRON_J("إِلَيَّ", "ila", "يَّ", H("بِـ«أَحَبُّ»", "«dearer»", "«ehabbu»ya"), ref=UW, p=".")]),
 SEN(12, "Uways was trustworthy, and he has no ḥadīth from anyone.", "Üveys güvenilir biriydi; kimseden (rivayet ettiği) bir hadisi yoktur.",
 [VERB("وَكَانَ", "kana", "m", form="kana-wa-akhawatuha", g=["hollow-verbs"], doer_after=True, pre=("wa-isti",), note=(" — نَاقِصٌ، وَالْقَائِلُ ابْنُ سَعْدٍ", " — defective; Ibn Saʿd's own words", " — nâkıs; İbn Sa'd'ın kendi sözü")),
  NAME("أُوَيْسٌ", "uways", "ismk"), NOUN("ثِقَةً", "thiqa", "khk", note=(" — الثِّقَةُ: الْعَدْلُ الضَّابِطُ، يُوصَفُ بِهِ الْوَاحِدُ وَغَيْرُهُ", " — «trustworthy»: a maṣdar used as a description", " — «sika»: vasıf olarak kullanılan masdar"), p="،"),
  tok("وَلَيْسَ", "laysa", "verb", ["kana-wa-akhawatuha", "atf-nasaq"],
      "الْوَاوُ عَاطِفَةٌ، وَلَيْسَ فِعْلٌ مَاضٍ نَاقِصٌ جَامِدٌ مَبْنِيٌّ عَلَى الْفَتْحِ.", "The waw conjoins; «is not», a defective, frozen past verb built on fatḥa.", "Vâv atıf; «leyse» nâkıs, câmid mâzî, fetha üzere mebnî.",
      segments=[seg("وَ", "wa", "conj"), seg("لَيْسَ", "laysa", "verb")]),
  PRON_J("لَهُ", "li", "هُ", H("بِمَحْذُوفٍ خَبَرِ «لَيْسَ» مُقَدَّمٍ", "laysa's omitted predicate, put first", "«leyse»nin öne alınmış mahzûf haberine"), ref=UW),
  NOUN("حَدِيثٌ", "hadith", "ismk", note=(" — اسْمُ لَيْسَ مُؤَخَّرٌ", " — the noun of laysa, put last", " — sonraya bırakılmış «leyse»nin ismi")),
  AN(hang=H("بِمَحْذُوفٍ نَعْتٍ لِـ«حَدِيثٌ»", "an omitted adjective of «ḥadīth»", "«hadîsun»un mahzûf na'tına")), NOUN("أَحَدٍ", "ahad", "majr", by="عَنْ", p=".")]),
]
CHAPS = [S1]
NEW_GLOSS = {
 "dukayn": NP("دُكَيْن", "Dukayn — in the name al-Faḍl ibn Dukayn (Abū Nuʿaym) of Kūfa, d. 219 AH", "Dükeyn — Kûfeli el-Fadl b. Dükeyn'in (Ebû Nuaym, ö. 219) adında", level=5),
 "burjumi": NN("بُرْجُمِيّ", "ب ر ج م", "of al-Barājim, a group of clans of Tamīm (a nisba)", "Temîm'in Berâcim kollarına mensup (nisbe)", level=6),
 "sabur-name": NP("سَابُور", "Sābūr — a man's name of Persian origin (here the father of Muslim ibn Sābūr)", "Sâbûr — Farsça kökenli erkek adı (burada Müslim b. Sâbûr'un babası)", level=5),
 "haram-tribe": NP("حَرَام", "Ḥarām — the Banū Ḥarām, a clan", "Harâm — Benî Harâm boyu", level=5),
 "hayyan": NP("حَيَّان", "Ḥayyān — a man's name (here the father of Harim ibn Ḥayyān)", "Hayyân — erkek adı (burada Herim b. Hayyân'ın babası)", level=5),
 "abdi": NN("عَبْدِيّ", "ع ب د", "of ʿAbd al-Qays, the tribe of eastern Arabia (a nisba)", "Doğu Arabistan'daki Abdülkays kabilesine mensup (nisbe)", level=5),
 "qarani": NN("قَرَنِيّ", "ق ر ن", "of Qaran, a clan of Murād in Yemen (the nisba of Uways)", "Yemen'de Murâd'ın bir kolu olan Karan'a mensup (Üveys'in nisbesi)", level=5),
 "hidhaa-shoe": NN("حِذَاء", "ح ذ و", "a sandal, a shoe (بِغَيْرِ حِذَاءٍ: barefoot)", "ayakkabı, nalın («bi-ğayri hizâin»: yalınayak)", level=4),
 "qass": NN("قَاصّ", "ق ص ص", "a storyteller, a preacher who tells stories in the mosque (active participle of قَصَّ)", "kıssacı, mescitte kıssa anlatan vaiz («kassa»nın ism-i fâili)", level=5),
 "mufti": NN("مُفْتٍ", "ف ت ي", "one who gives fatwās, a jurist answering questions (active participle of أَفْتَى)", "fetva veren, müftü («eftâ»nın ism-i fâili)", level=4),
 "ha-mim": NN("حمٓ", "", "Ḥā Mīm — separate letters opening seven sūras (al-ḥawāmīm), read by their names", "Hâ Mîm — yedi sûrenin (havâmîm) başındaki, adlarıyla okunan mukattaa harfleri", level=4),
}
GLOSS_HERE = {"fadl-alam": ("al-Faḍl — here al-Faḍl ibn Dukayn (Abū Nuʿaym) of Kūfa", "el-Fadl — burada Kûfeli el-Fadl b. Dükeyn (Ebû Nuaym)"),
              "sayf-name-amr": ("Sayf — here Sayf ibn Hārūn al-Burjumī of Kūfa", "Seyf — burada Kûfeli Seyf b. Hârûn el-Bürcümî"),
              "harun": ("Hārūn — here the father of Sayf ibn Hārūn", "Hârûn — burada Seyf b. Hârûn'un babası"),
              "mansur-name": ("Manṣūr — here Manṣūr ibn al-Muʿtamir of Kūfa", "Mansûr — burada Kûfeli Mansûr b. el-Mu'temir"),
              "muslim-name": ("Muslim — here Muslim ibn Sābūr", "Müslim — burada Müslim b. Sâbûr"),
              "harim": ("Harim — here Harim ibn Ḥayyān al-ʿAbdī, the Successor", "Herim — burada tâbiî Herim b. Hayyân el-Abdî"),
              "uways": ("Uways — here Uways al-Qaranī, the Yemeni Successor and ascetic", "Üveys — burada Yemenli tâbiî ve zâhid Üveys el-Karanî"),
              "shatt": ("the bank of a river", "nehir kıyısı"),
              "thiqa": ("trustworthy (of a transmitter) — a maṣdar used as a description", "güvenilir (râvî için) — vasıf olarak kullanılan masdar"),
              "hadith": ("a ḥadīth, a report transmitted", "hadis, nakledilen haber"),
              "kitab": ("the Book (here the Qurʾān)", "Kitap (burada Kur'an)")}
HOCA = [Q1[2], Q2[2], ISTI[2],
        ("The two quotations keep the e-text's vowels, completed in the house way: «الْكِتَابِ»، «أَنْزَلْنَاهُ»، «مُبَارَكَةٍ» with the fatḥa before the alif the e-text leaves bare, «حمٓ» with the muṣḥaf's madda", "İki alıntı e-metnin harekelerini korur; ev usulüyle tamamlandı: e-metnin harekesiz bıraktığı elif öncesi fetha («el-kitâb», «enzelnâhu», «mübâraka»), mushaftaki meddiyle «Hâ Mîm»"),
        ("«حَتَّى بَلَغَ أَنَّهُ هُوَ «السَّمِيعُ الْعَلِيمُ»» — the e-text writes «أنه» with the hamza above: kept as أَنَّهُ, the narrator's report of where he reached (the verse itself, 44:6, reads «إِنَّهُ»)", "«hattâ belağa ennehû huve's-semîu'l-alîm» — e-metin «أنه»yi hemze üstte yazar: ennehû olarak korundu, râvînin nereye ulaştığını bildirmesi (âyetin kendisi, 44:6, «innehû» okur)"),
        ("«يَعْنِي عَلَى نَفْسِي» — the narrator's gloss set in between; «عَلَى نَفْسِي» hangs on «أَفْتَحَ»", "«ya'nî alâ nefsî» — râvînin araya giren açıklaması; «alâ nefsî» «eftaha»ya müteallik"),
        ("«أَنْ أَكُونَ مُحَدِّثًا …» — a substitute for «هٰذَا الْبَابَ»", "«en ekûne muhaddisen …» — «hâze'l-bâbe»den bedel"),
        ("«فَاقْرَأْ عَلَيَّ» — the fa answering an understood condition", "«fe'kra' aleyye» — takdîrî şartın cevabındaki fâ"),
        ("«قَاصًّا» — al-qāṣṣ, the mosque storyteller; the sense for the hoca", "«kāssan» — mescit kıssacısı; anlamı hocaya")]
MANIFEST = manifest_tabaqat(SLUG, 6, {"ar": "أُوَيْسٌ عَلَى شَطِّ الْفُرَاتِ", "en": "Uways on the Bank of the Euphrates", "tr": "Fırat Kıyısında Üveys"},
  {"ar": "الْوَحْدَةُ أَحَبُّ إِلَيَّ", "en": "Solitude is dearer to me", "tr": "Yalnızlık bana daha sevimlidir"}, "tabiun",
  "Uways al-Qaranī's entry, vol. 6, printed p. 207 (Shamela p. 2139)", "Üveys el-Karanî maddesi, cilt 6, matbû s. 207 (Şâmile s. 2139)",
  "تَرْجَمَةُ أُوَيْسٍ الْقَرَنِيِّ، الْجُزْءُ ٦، ص ٢٠٧ (الشَّامِلَةُ ص ٢١٣٩)",
  "Harim ibn Ḥayyān's khabar whole, from «قال: أخبرنا الفضل بن دكين» to «وليس له حديث عن أحد.»", "Herim b. Hayyân'ın haberinin tamamı, «قال: أخبرنا الفضل بن دكين»den «وليس له حديث عن أحد.»a kadar",
  "خَبَرُ هَرِمِ بْنِ حَيَّانَ كُلُّهُ، مِنْ «قَالَ: أَخْبَرَنَا الْفَضْلُ بْنُ دُكَيْنٍ» إِلَى «وَلَيْسَ لَهُ حَدِيثٌ عَنْ أَحَدٍ»",
  left_en="the edition's references «الدخان: ١ - ٣» and «الدخان: ٦» after the two quotations, which are the editor's and not Ibn Saʿd's",
  left_tr="iki alıntıdan sonraki neşre ait atıflar «الدخان: ١ - ٣» ve «الدخان: ٦»; bunlar İbn Sa'd'ın değil, naşirindir",
  left_ar="إِحَالَتَا الْمُحَقِّقِ «الدخان: ١ - ٣» وَ«الدخان: ٦» بَعْدَ الْآيَتَيْنِ، فَهُمَا مِنْ عَمَلِهِ لَا مِنْ كَلَامِ ابْنِ سَعْدٍ",
  hoca=HOCA,
  extra_en=Q1[1][0] + Q2[1][0] + ISTI[1][0] + "THE QURʾĀN'S VOWELS: the e-text prints the two quotations vowelled; those marks are KEPT, completed only as the muṣḥaf writes them — the statement above that every vowel is ours holds for the rest of the text. ",
  extra_tr=Q1[1][1] + Q2[1][1] + ISTI[1][1] + "KUR'ÂN'IN HAREKELERİ: e-metin iki alıntıyı harekeli verir; bu harekeler KORUNDU, yalnız mushafın yazdığı gibi tamamlandı — her harekenin bize ait olduğu yukarıdaki söz metnin geri kalanı içindir. ",
  extra_ar=Q1[1][2] + Q2[1][2] + ISTI[1][2] + "وَالْآيَتَانِ مَضْبُوطَتَانِ فِي النَّصِّ الْإِلِكْتُرُونِيِّ، فَأُبْقِيَ ضَبْطُهُمَا وَأُكْمِلَ عَلَى رَسْمِ الْمُصْحَفِ. ")
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW_GLOSS, MANIFEST, GLOSS_HERE)
