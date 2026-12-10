"""Author content/samples/tabaqat-said-wa-al-sakran — «اسْتُرْهُ بِثَوْبِكَ», the shelf «مِنَ الطَّبَقَاتِ الْكُبْرَى» (v371-A, batch 2).

RECEIVED TEXT: Ibn Saʿd, al-Ṭabaqāt al-kubrā (ed. ʿAṭā; Shamela 1686), the Successors, Saʿīd ibn al-Musayyib's entry, vol. 5 p. 104 (Shamela p. 1532):
Ibn Ḥarmala's khabar whole, isnād included — «حدثنا محمد بن سعد» … «قد حسنت حاله بعد.». Imported verbatim in v371-I.
The exact passage: research/sources/tabaqat-said-wa-al-sakran-src.txt. No correction. Every vowel is ours.
Run: python3 tools/authoring/author_tabaqat_said_wa_al_sakran.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from imports371_common import *
import tabaqat_common as _tc

_tc.DIPT_WHY.setdefault("falan", ("لِلْوَصْفِيَّةِ وَزِيَادَةِ الْأَلِفِ وَالنُّونِ (فَعْلَانُ فَعْلَى)", "an adjective ending in added -ān, feminine faʿlā", "vasfiyet ve elif-nûn ziyâdesi (fa'lân / fa'lâ)"))

SLUG = "tabaqat-said-wa-al-sakran"
AKH = H("بِـ«أَخْبَرَنَا»", "«told us»", "«ahberanâ»ya")
IH = ("ابْنِ حَرْمَلَةَ", "Ibn Ḥarmala", "İbn Harmele")
SA = ("سَعِيدِ بْنِ الْمُسَيّبِ", "Saʿīd ibn al-Musayyib", "Saîd b. el-Müseyyeb")
SK = ("السَّكْرَانِ", "the drunk man", "sarhoş")
RJ = ("رَجُلًا", "the man supposed", "farz edilen adam")
SL = ("السُّلْطَانِ", "the ruler", "sultan")
MUSAYYIB_NOTE = (" — وَتُرِكَتْ حَرَكَةُ يَائِهِ: يُقَالُ الْمُسَيَّبُ وَالْمُسَيِّبُ، وَيُرْوَى أَنَّ سَعِيدًا كَانَ يَكْرَهُ الْفَتْحَ",
                 " — the vowel of its ya is left: al-Musayyab and al-Musayyib are both said, and Saʿīd is reported to have disliked the fatḥa",
                 " — yâsının harekesi bırakıldı: Müseyyeb ve Müseyyib ikisi de söylenir; Saîd'in fethayı sevmediği rivayet edilir")
CL_KH = (" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرٌ", "; the clause is the predicate, in the seat of raf'", "; cümle haber, mahallen merfû")

def HAMZA_Q(t, stem):
    """the question hamza fused on a verb (PF «a»): name it at the head of the line"""
    t["irab"]["ar"] = "الْهَمْزَةُ لِلِاسْتِفْهَامِ، وَ" + stem + " " + t["irab"]["ar"]
    t["irab"]["en"] = "The hamza asks a question; a" + t["irab"]["en"][1:]
    t["irab"]["tr"] = "Hemze soru içindir; " + t["irab"]["tr"]
    return t

TITLES = [{"ar": "اسْتُرْهُ بِثَوْبِكَ", "en": "Cover him with your garment", "tr": "Onu elbisenle ört"}]
S1 = [
 SEN(1, "Muḥammad ibn Saʿd told us; he said: Aḥmad ibn Muḥammad ibn al-Walīd al-Azraqī told us; he said: ʿAṭṭāf ibn Khālid told us, from Ibn Ḥarmala, who said:",
     "Bize Muhammed b. Sa'd anlattı; dedi ki: Bize Ahmed b. Muhammed b. el-Velîd el-Ezrakī haber verdi; dedi ki: Bize Attâf b. Hâlid, İbn Harmele'den haber verdi; o dedi ki:",
 [VERB("حَدَّثَنَا", "haddatha", "m", form="form-ii-verbs", enc="نَا", doer_after=True,
       note=(" — وَالْقَائِلُ رَاوِي الْكِتَابِ عَنِ ابْنِ سَعْدٍ", " — the speaker is the book's transmitter from Ibn Saʿd", " — söyleyen, kitabı İbn Sa'd'dan rivayet eden râvi")),
  NAME("مُحَمَّدُ", "muhammad", "fail", note=NT), BN("raf", ("مُحَمَّدُ", "Muḥammad", "Muhammed")), NAME("سَعْدٍ", "sad-name", "mi"),
  QALA_HID(("مُحَمَّدِ بْنِ سَعْدٍ", "Muḥammad ibn Saʿd", "Muhammed b. Sa'd")),
  ISNAD_AKHBARANA(), NAME("أَحْمَدُ", "ahmad", "fail", note=NT), BN("raf", ("أَحْمَدُ", "Aḥmad", "Ahmed")),
  NAME("مُحَمَّدِ", "muhammad", "mi", note=NT), BN("jarr", ("مُحَمَّدِ", "Muḥammad", "Muhammed")), NAME("الْوَلِيدِ", "walid-alam", "mi"),
  NOUN("الْأَزْرَقِيُّ", "azraqi", "naat", "raf", of=("أَحْمَدُ", "Aḥmad", "Ahmed"),
       note=(" — نِسْبَةٌ إِلَى جَدِّهِمُ الْأَزْرَقِ", " — a nisba to the family's forebear al-Azraq", " — ailenin atası Ezrak'a nisbet")),
  QALA_HID(("أَحْمَدَ الْأَزْرَقِيِّ", "Aḥmad al-Azraqī", "Ahmed el-Ezrakī")),
  ISNAD_AKHBARANA(), NAME("عَطَّافُ", "attaf", "fail", note=NT), BN("raf", ("عَطَّافُ", "ʿAṭṭāf", "Attâf")), NAME("خَالِدٍ", "khalid", "mi"),
  AN("عَنِ", hang=AKH), NOUN("ابْنِ", "ibn", "majr", by="عَنْ", mudaf=True), NAME("حَرْمَلَةَ", "harmala", "mi", dipt="tanith"),
  QALA_HID(IH)]),
 SEN(2, "I went out to the dawn prayer and found a drunk man; I kept dragging him until I had brought him into my house.",
     "Sabah namazına çıktım ve bir sarhoş buldum; onu sürüklemeye devam ettim, sonunda evime soktum.",
 [VERB("خَرَجْتُ", "kharaja", "mtu"),
  PREPT("إِلَى", "ila", H("بِـ«خَرَجْتُ»", "«I went out»", "«haractu»ya")),
  NOUN("الصُّبْحِ", "subh", "majr", note=(" — أَيْ: إِلَى صَلَاةِ الصُّبْحِ، عَلَى حَذْفِ الْمُضَافِ", " — that is, to the dawn prayer, the annexed word left out", " — yani sabah namazına; muzâf hazfedilmiş")),
  VERB("فَوَجَدْتُ", "wajada", "mtu", pre=("fa",)),
  NOUN("سَكْرَانَ", "sakran", "maful", dipt="falan"),
  PART("فَلَمْ", "lam-jazima", "حَرْفُ نَفْيٍ وَجَزْمٍ وَقَلْبٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "لَمْ, which negates, puts the verb in jazm and turns it to the past.", "«Lem» nefy, cezm ve kalb harfi.",
       ["jawazim-al-mudari-wal-amr-fil-kafiya"], pre=("fa",)),
  tok("أَزَلْ", "zala-ant", "verb", ["kana-wa-akhawatuha", "hollow-verbs", "al-majzum-wal-shart-wal-jaza"],
      "فِعْلٌ مُضَارِعٌ نَاقِصٌ مِنْ أَخَوَاتِ كَانَ مَجْزُومٌ بِـ«لَمْ» وَعَلَامَةُ جَزْمِهِ السُّكُونُ، وَحُذِفَتْ عَيْنُهُ (الْأَلِفُ) لِالْتِقَاءِ السَّاكِنَيْنِ، وَاسْمُهُ ضَمِيرٌ مُسْتَتِرٌ وُجُوبًا تَقْدِيرُهُ: أَنَا، يَعُودُ عَلَى ابْنِ حَرْمَلَةَ — وَالنَّفْيُ مَعَ «زَالَ» إِثْبَاتٌ لِلدَّوَامِ: «مَا زِلْتُ أَجُرُّهُ».",
      "A defective present verb, a sister of kāna, in jazm after لَمْ by the sukūn; its middle letter (the alif) dropped where two quiescent letters met; its noun is the hidden «I» (Ibn Ḥarmala) — negating zāla affirms that a thing went on: «I kept dragging him».",
      "Kâne'nin kardeşi nâkıs muzâri, «lem» ile meczûm, alameti sükûn; ayn'ül-fiili (elif) iki sâkin karşılaşınca düştü; ismi gizli «ene» (İbn Harmele) — «zâle»nin nefyi devamı ispat eder: «onu sürükleyip durdum»."),
  VERB("أَجُرُّهُ", "jarra", "u", g=["doubled-verbs"], enc="هُ", encref=SK, hid="أَنَا", ref=IH,
       cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ خَبَرُ «أَزَلْ»", "; the clause is the predicate of «azal», in the seat of nasb", "; cümle «ezel»in haberi, mahallen mansûb")),
  PART("حَتَّى", "hatta", "حَرْفُ ابْتِدَاءٍ وَغَايَةٍ مَبْنِيٌّ عَلَى السُّكُونِ، وَالْجُمْلَةُ بَعْدَهُ مُسْتَأْنَفَةٌ لَا مَحَلَّ لَهَا.",
       "حَتَّى «until», here a particle that opens a fresh clause and marks the end point; the clause after it has no seat.",
       "«Hattâ» burada gâye bildiren ibtidâ harfi; sonraki cümlenin mahalli yoktur.", ["ila-hatta-fi-wal-ba-fil-kafiya"]),
  VERB("أَدْخَلْتُهُ", "adkhala", "mtu", form="form-iv-verbs", enc="هُ", encref=SK),
  NOUN("مَنْزِلِي", "manzil", "maful2", sign="ya", enc="ي", ref=IH,
       note=(" — وَقِيلَ: مَنْصُوبٌ عَلَى التَّوَسُّعِ بِنَزْعِ الْخَافِضِ (أَدْخَلْتُهُ فِي مَنْزِلِي)", " — some take it as in nasb with the jarr letter dropped («into my house»)", " — harf-i cerrin hazfiyle mansûb olduğu da söylenir («evime»)"), p=".")]),
 SEN(3, "He said: I met Saʿīd ibn al-Musayyib and said:",
     "Dedi ki: Saîd b. el-Müseyyeb'e rastladım ve dedim ki:",
 [QALA_HID(IH, p=None), VERB("فَلَقِيتُ", "laqiya", "mtu", g=["naqis-verbs"], pre=("fa",)),
  NAME("سَعِيدَ", "said-name", "maful", note=NT), BN("nasb", ("سَعِيدَ", "Saʿīd", "Saîd")), NAME("الْمُسَيّبِ", "musayyab", "mi", note=MUSAYYIB_NOTE),
  VERB("فَقُلْتُ", "qala", "mtu", g=["hollow-verbs"], pre=("fa",), cl=QALA_W, p=":")]),
 SEN(4, "Suppose a man found a drunk — should he hand him over to the ruler, who then applies the prescribed punishment to him?",
     "Bir adam bir sarhoş bulsa, onu sultana teslim etmeli mi ki o da ona haddi uygulasın?",
 [PART("لَوْ", "law", "حَرْفُ شَرْطٍ غَيْرُ جَازِمٍ مَبْنِيٌّ عَلَى السُّكُونِ، هُنَا لِلْفَرْضِ وَالتَّقْدِيرِ، وَجَوَابُهُ مَحْذُوفٌ يَدُلُّ عَلَيْهِ الِاسْتِفْهَامُ بَعْدَهُ — وَالْجُمْلَةُ مَقُولُ الْقَوْلِ.",
       "لَوْ «if», a conditional particle that governs no jazm, here putting a case; its answer is left out, the question after it showing it — the sentence is what is said.",
       "«Lev» cezm etmeyen şart harfi, burada farz için; cevabı mahzûf, sonraki soru ona delâlet eder — cümle mekūlü'l-kavl.", ["huruf-al-shart-fil-kafiya"]),
  PART("أَنَّ", "anna", "حَرْفُ تَوْكِيدٍ وَنَصْبٍ مُشَبَّهٌ بِالْفِعْلِ — وَ«أَنَّ» وَمَا بَعْدَهَا فِي تَأْوِيلِ مَصْدَرٍ فَاعِلٌ لِفِعْلٍ مَحْذُوفٍ بَعْدَ «لَوْ»: لَوْ ثَبَتَ وُجْدَانُ رَجُلٍ سَكْرَانَ، وَقِيلَ: مُبْتَدَأٌ اسْتُغْنِيَ عَنْ خَبَرِهِ.",
       "أَنَّ «that», which puts its noun in nasb — «anna» with its clause stands for a maṣdar, the doer of a verb left out after لَوْ («if it were so that a man found …»); others: a mubtadaʾ that needs no predicate.",
       "«Enne» te'kîd ve nasb harfi — «enne» ve sonrası masdar te'vîlinde, «lev»den sonra hazfedilmiş bir fiilin fâili («bir adamın bulması sabit olsa»); mübtedâ olduğu da söylenir.", ["inna-wa-akhawatuha"]),
  NOUN("رَجُلًا", "rajul", "isminna-anna"),
  VERB("وَجَدَ", "wajada", "m", hid="هُوَ", ref=RJ, cl=KH_ANNA),
  NOUN("سَكْرَانَ", "sakran", "maful", dipt="falan"),
  HAMZA_Q(VERB("أَيَدْفَعُهُ", "dafaa", "u", hid="هُوَ", ref=RJ, enc="هُ", encref=SK, pre=("a",),
               cl=(" — وَجُمْلَةُ الِاسْتِفْهَامِ دَلِيلُ جَوَابِ «لَوْ»", "; the question shows the answer «law» leaves unsaid", "; soru cümlesi «lev»in mahzûf cevabına delildir")), "يَدْفَعُ"),
  PREPT("إِلَى", "ila", H("بِـ«يَدْفَعُ»", "«hand over»", "«yedfau»ya")), NOUN("السُّلْطَانِ", "sultan", "majr"),
  VERB("فَيُقِيمُ", "aqama", "u", form="form-iv-verbs", g=["hollow-verbs"], hid="هُوَ", ref=SL, pre=("fa",),
       note=(" — مَعْطُوفٌ عَلَى «يَدْفَعُ»", " — conjoined to «hand over»", " — «yedfau»ya ma'tûf")),
  PRON_J("عَلَيْهِ", "ala", "هِ", H("بِـ«يُقِيمُ»", "«applies»", "«yukîmu»ya"), ref=SK),
  NOUN("الْحَدَّ", "hadd", "maful", p="؟")]),
 SEN(5, "He said: He said to me: If you can cover him with your garment, do so.",
     "Dedi ki: Bana dedi ki: Onu elbisenle örtebilirsen ört.",
 [QALA_HID(IH, p=None), QALA_HID(SA, p=None, pre=("fa",)),
  PRON_J("لِي", "li", "ي", H("بِـ«قَالَ»", "«said»", "«kâle»ye"), ref=IH, p=":"),
  PART("إِنِ", "in-shartiyya", "حَرْفُ شَرْطٍ جَازِمٌ مَبْنِيٌّ عَلَى السُّكُونِ، وَحُرِّكَ بِالْكَسْرِ لِالْتِقَاءِ السَّاكِنَيْنِ.", "إِنْ «if», the conditional particle that puts verbs in jazm; it takes kasra before the following sukūn.",
       "«İn» câzim şart harfi; iki sâkin karşılaşınca kesre aldı.", ["in-shartiyya"]),
  VERB("اسْتَطَعْتَ", "istataa", "mta", form="form-x-verbs", g=["hollow-verbs"],
       note=(" — فِي مَحَلِّ جَزْمٍ فِعْلُ الشَّرْطِ", " — in the seat of jazm as the condition", " — şart fiili olarak mahallen meczûm")),
  PART("أَنْ", "an-masdariyya", "حَرْفٌ مَصْدَرِيٌّ وَنَصْبٍ — وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«اسْتَطَعْتَ».", "أَنْ, which makes a maṣdar and puts the verb in nasb — the maṣdar is the object of «you can».",
       "«En» masdar ve nasb harfi — masdar «istata'te»nin mef'ûlü.", ["an-masdariyya"]),
  VERB("تَسْتُرَهُ", "satara", "us", enc="هُ", encref=SK, hid="أَنْتَ", ref=IH),
  NOUN("بِثَوْبِكَ", "thawb", "majr", pre=("bi",), enc="كَ", ref=IH,
       note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«تَسْتُرَ»", " — the phrase hangs on «cover»", " — câr-mecrûr «testure»ye müteallik")),
  tok("فَافْعَلْ", "faala", "verb", ["thulathi-mujarrad-babs", "al-fa-fi-jawab-al-shart"],
      "الْفَاءُ رَابِطَةٌ لِجَوَابِ الشَّرْطِ، وَافْعَلْ فِعْلُ أَمْرٍ مَبْنِيٌّ عَلَى السُّكُونِ، وَالْفَاعِلُ مُسْتَتِرٌ وُجُوبًا تَقْدِيرُهُ: أَنْتَ — وَالْجُمْلَةُ فِي مَحَلِّ جَزْمٍ جَوَابُ الشَّرْطِ.",
      "The fa ties the answer to the condition; «do», an imperative built on sukūn, its doer the hidden «you», necessarily — the clause answers the condition, in the seat of jazm.",
      "Fâ şartın cevabını bağlar; «if'al» sükûn üzere mebnî emir, fâili vücûben gizli «ente» — cümle şartın cevabı, mahallen meczûm.",
      segments=[seg("فَ", "fa", "conj"), seg("افْعَلْ", "faala", "verb")], punct=".")]),
 SEN(6, "He said: I went back to the house, and there was the man — he had come to.",
     "Dedi ki: Eve döndüm; bir de baktım ki adam ayılmış.",
 [QALA_HID(IH, p=None), VERB("فَرَجَعْتُ", "rajaa", "mtu", pre=("fa",)),
  PREPT("إِلَى", "ila", H("بِـ«رَجَعْتُ»", "«went back»", "«raca'tu»ya")), NOUN("الْبَيْتِ", "bayt", "majr"),
  PART("فَإِذَا", "idha", "إِذَا حَرْفُ مُفَاجَأَةٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا مَحَلَّ لَهُ.", "إِذَا, the particle of surprise («and there was …»), with no seat.",
       "müfâcee «izâ»sı («bir de baktım ki»), mahalli yoktur.", ["al-kinayat-wal-zuruf-al-mabniyya"], pre=("fa",)),
  NOUN("الرَّجُلُ", "rajul", "mubt"),
  QAD(), VERB("أَفَاقَ", "afaqa", "m", form="form-iv-verbs", g=["hollow-verbs"], hid="هُوَ", ref=SK, cl=CL_KH, p=".")]),
 SEN(7, "When he saw me I saw the shame in him, and I said: Are you not ashamed?",
     "Beni görünce yüzünde utancı fark ettim ve dedim ki: Utanmıyor musun?",
 [PART("فَلَمَّا", "lamma", "ظَرْفٌ بِمَعْنَى «حِينَ» مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ، مُضَافٌ إِلَى الْجُمْلَةِ بَعْدَهُ، مُتَعَلِّقٌ بِجَوَابِهِ «عَرَفْتُ».",
       "«when», an adverb built on sukūn in the seat of nasb, annexed to the clause after it; it hangs on its answer, «I knew».",
       "«-ınca» anlamında zarf, sükûn üzere mebnî, mahallen mansûb; sonraki cümleye muzâf, cevabı «areftu»ya müteallik.", ["maful-fih"], pre=("fa",)),
  VERB("رَآنِي", "raa", "ma", g=["naqis-verbs", "mahmuz-verbs"], enc="نِي", encref=IH, hid="هُوَ", ref=SK, cl=LAMMA_SHART),
  VERB("عَرَفْتُ", "arafa", "mtu", cl=(" — وَالْجُمْلَةُ جَوَابُ «لَمَّا» لَا مَحَلَّ لَهَا", "; the clause answers «lammā», with no seat", "; cümle «lemmâ»nın cevabı, mahalli yoktur")),
  PRON_J("فِيهِ", "fi", "هِ", H("بِـ«عَرَفْتُ»", "«I knew»", "«areftu»ya"), ref=SK),
  NOUN("الْحَيَاءَ", "haya-modesty", "maful"),
  VERB("فَقُلْتُ", "qala", "mtu", g=["hollow-verbs"], pre=("fa",), cl=QALA_W, p=":"),
  PART("أَمَا", "ama", "الْهَمْزَةُ لِلِاسْتِفْهَامِ الَّذِي يُرَادُ بِهِ التَّوْبِيخُ، وَمَا حَرْفُ نَفْيٍ مَبْنِيٌّ عَلَى السُّكُونِ.",
       "The question hamza over the negating مَا, asking in reproach: «are you not …?»", "Soru hemzesi ve nefy «mâ»sı, azarlama için: «… değil misin?»", ["al-istifham", "khuruj-al-istifham"]),
  VERB("تَسْتَحْيِي", "istahya", "uy", form="form-x-verbs", g=["naqis-verbs"], hid="أَنْتَ", ref=SK, p="؟")]),
 SEN(8, "Had you been seized last night, you would have been flogged, and among people you would be like a dead man whose testimony is not allowed.",
     "Dün gece yakalansaydın sana had vurulurdu; insanlar arasında, şahitliği geçmeyen bir ölü gibi olurdun.",
 [PART("لَوْ", "law", "حَرْفُ امْتِنَاعٍ لِامْتِنَاعٍ غَيْرُ جَازِمٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "لَوْ «had …», the particle of a thing withheld because another was; it governs no jazm.",
       "«Lev» imtinâ' li-imtinâ' harfi, cezm etmez.", ["huruf-al-shart-fil-kafiya"]),
  tok("أُخِذْتَ", "akhadha", "verb", ["thulathi-mujarrad-babs", "al-majhul-fil-kafiya", "naib-al-fail", "mahmuz-verbs"],
      "فِعْلٌ مَاضٍ مَبْنِيٌّ لِلْمَجْهُولِ، مَبْنِيٌّ عَلَى السُّكُونِ لِاتِّصَالِهِ بِالتَّاءِ، وَالتَّاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ نَائِبُ فَاعِلٍ — وَالْجُمْلَةُ فِعْلُ الشَّرْطِ لَا مَحَلَّ لَهَا.",
      "A past verb in the passive, built on sukūn because the ta is attached; the ta («you») is its deputy doer, in the seat of raf' — the clause is the condition, with no seat.",
      "Meçhul mâzî, tâ bitiştiği için sükûn üzere mebnî; tâ (sen) nâib-i fâil, mahallen merfû — cümle şart fiili, mahalli yoktur.",
      segments=[seg("أُخِذْ", "akhadha", "verb"), seg("تَ", "pron-2ms", "pron")]),
  NOUN("الْبَارِحَةَ", "al-bariha", "zarf",
       note=(" — ظَرْفُ زَمَانٍ: اللَّيْلَةُ الْمَاضِيَةُ، مُتَعَلِّقٌ بِـ«أُخِذْتَ»", " — an adverb of time, «last night», hanging on «you were seized»", " — zaman zarfı «dün gece», «uhizte»ye müteallik")),
  tok("لَحُدِدْتَ", "hadda", "verb", ["thulathi-mujarrad-babs", "doubled-verbs", "al-majhul-fil-kafiya", "naib-al-fail"],
      "اللَّامُ وَاقِعَةٌ فِي جَوَابِ «لَوْ»، وَحُدِدَ فِعْلٌ مَاضٍ مَبْنِيٌّ لِلْمَجْهُولِ، مَبْنِيٌّ عَلَى السُّكُونِ لِاتِّصَالِهِ بِالتَّاءِ، وَفُكَّ إِدْغَامُهُ لِسُكُونِ آخِرِهِ (حُدَّ ← حُدِدْتَ)، وَالتَّاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ نَائِبُ فَاعِلٍ — وَالْجُمْلَةُ جَوَابُ «لَوْ» لَا مَحَلَّ لَهَا.",
      "The lam opens the answer of «law»; «you were given the ḥadd», a past verb in the passive, built on sukūn because the ta is attached — its doubling undone before the quiescent end (ḥudda → ḥudidta); the ta («you») is its deputy doer — the clause answers «law», with no seat.",
      "Lâm «lev»in cevabındadır; «hudidte» meçhul mâzî, tâ bitiştiği için sükûn üzere mebnî; sonu sâkin olunca idgâmı çözüldü (hudde → hudidte); tâ (sen) nâib-i fâil — cümle «lev»in cevabı, mahalli yoktur.",
      segments=[seg("لَ", "lam-jawab", "part"), seg("حُدِدْ", "hadda", "verb"), seg("تَ", "pron-2ms", "pron")]),
  tok("فَكُنْتَ", "kana", "verb", ["kana-wa-akhawatuha", "hollow-verbs", "al-bariz-al-muttasil"],
      "الْفَاءُ عَاطِفَةٌ، وَكُنْتَ فِعْلٌ مَاضٍ نَاقِصٌ مَبْنِيٌّ عَلَى السُّكُونِ لِاتِّصَالِهِ بِالتَّاءِ، وَالتَّاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ اسْمُ كَانَ — وَالْجُمْلَةُ مَعْطُوفَةٌ عَلَى جَوَابِ «لَوْ».",
      "The fa conjoins; «you would be», a defective past verb built on sukūn because the ta is attached; the ta («you») is its noun, in the seat of raf' — the clause is conjoined to the answer of «law».",
      "Fâ atıf; «kunte» nâkıs mâzî, tâ bitiştiği için sükûn üzere mebnî; tâ (sen) ismi, mahallen merfû — cümle «lev»in cevabına ma'tûf.",
      segments=[seg("فَ", "fa", "conj"), seg("كُنْ", "kana", "verb"), seg("تَ", "pron-2ms", "pron")]),
  PREPT("فِي", "fi", H("بِـ«كُنْتَ»", "«you would be»", "«kunte»ye")), NOUN("النَّاسِ", "nas", "majr"),
  NOUN("مِثْلَ", "mithl", "khk", mudaf=True), NOUN("الْمَيِّتِ", "mayyit", "mi"),
  LA_NAFIYA(),
  VERB("تَجُوزُ", "jaaza", "u", g=["hollow-verbs"], doer_after=True,
       cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ خَبَرٌ ثَانٍ لِـ«كُنْتَ»", "; the clause is a second predicate of «you would be», in the seat of nasb", "; cümle «kunte»nin ikinci haberi, mahallen mansûb")),
  PRON_J("لَكَ", "li", "كَ", H("بِـ«تَجُوزُ»", "«is allowed»", "«tecûzu»ya"), ref=SK),
  NOUN("شَهَادَةٌ", "shahada", "fail", p=".")]),
 SEN(9, "He said: By God, I will never go back to it.",
     "Dedi ki: Vallahi bir daha asla dönmem.",
 [QALA_HID(SK, pre=("fa",)), WALLAHI(), LA_NAFIYA(),
  VERB("أَعُودُ", "ada-return", "u", g=["hollow-verbs"], hid="أَنَا", ref=SK,
       cl=(" — وَالْجُمْلَةُ جَوَابُ الْقَسَمِ لَا مَحَلَّ لَهَا", "; the clause answers the oath, with no seat", "; cümle kasemin cevabı, mahalli yoktur")),
  PRON_J("لَهُ", "li", "هُ", H("بِـ«أَعُودُ»", "«go back»", "«eûdu»ya"), ref=("السُّكْرِ الْمَفْهُومِ مِنَ الْكَلَامِ", "the drinking, understood from the talk", "sözden anlaşılan sarhoşluk")),
  NOUN("أَبَدًا", "abad-eternity", "zarf", note=(" — لِلتَّأْبِيدِ، مُتَعَلِّقٌ بِـ«أَعُودُ»", " — «ever», hanging on «go back»", " — ebediyet için, «eûdu»ya müteallik"), p=".")]),
 SEN(10, "Ibn Ḥarmala said: And I saw him afterwards, his state grown good.",
     "İbn Harmele dedi ki: Sonra onu gördüm, hâli güzelleşmişti.",
 [QALA_AFTER(), NOUN("ابْنُ", "ibn", "fail", mudaf=True), NAME("حَرْمَلَةَ", "harmala", "mi", dipt="tanith", p=":"),
  VERB("فَرَأَيْتُهُ", "raa", "mtu", g=["naqis-verbs", "mahmuz-verbs"], enc="هُ", encref=SK, pre=("fa-isti",)),
  QAD(), VERB("حَسُنَتْ", "hasuna", "mt", doer_after=True,
              cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ مِنَ الْهَاءِ فِي «رَأَيْتُهُ»", "; the clause is a ḥāl of the «him» in «I saw him», in the seat of nasb", "; cümle «raeytuhû»daki zamirden hâl, mahallen mansûb")),
  NOUN("حَالُهُ", "hal-state", "fail", enc="هُ", ref=SK),
  tok("بَعْدُ", "badu-after", "noun", ["maful-fih", "al-ghayat-wa-baqiyyat-al-zuruf-al-mabniyya"],
      "ظَرْفُ زَمَانٍ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ نَصْبٍ، لِقَطْعِهِ عَنِ الْإِضَافَةِ لَفْظًا لَا مَعْنًى (أَيْ: بَعْدَ ذٰلِكَ)، مُتَعَلِّقٌ بِـ«حَسُنَتْ».",
      "«afterwards», an adverb of time built on ḍamma in the seat of nasb — cut from its annexed word in wording, not in meaning («after that»); it hangs on «grew good».",
      "«sonra» zaman zarfı, lafzen muzâfun ileyhten kesildiği (mânâca değil: «ondan sonra») için zamme üzere mebnî, mahallen mansûb; «hasunet»e müteallik.", punct=".")]),
]
CHAPS = [S1]
NEW_GLOSS = {
 "azraqi": NN("أَزْرَقِيّ", "ز ر ق", "al-Azraqī — a nisba to the Meccan family of al-Azraq (here Aḥmad ibn Muḥammad, d. 222 AH, grandfather of the historian of Mecca)",
              "el-Ezrakī — Mekkeli Ezrak ailesine nisbet (burada Ahmed b. Muhammed, ö. 222; Mekke tarihçisinin dedesi)"),
 "attaf": NP("عَطَّاف", "ʿAṭṭāf — a man's name (here ʿAṭṭāf ibn Khālid al-Makhzūmī of Medina)", "Attâf — erkek adı (burada Medineli Attâf b. Hâlid el-Mahzûmî)"),
 "afaqa": NV("أَفَاقَ", "ف و ق", "IV", "to come to, to recover (from drunkenness, a faint or sleep)", "ayılmak, kendine gelmek"),
 "al-bariha": NN("بَارِحَة", "ب ر ح", "last night (the night just gone)", "dün gece"),
}
V_NEW = {"afaqa": SG.derived_hollow(SG.B4 + " — أَجْوَفُ وَاوِيٌّ", SG.W4, "ُ", "أَفَاق", "أَفَق", "فِيق", "فِق", "أَفِيق", "أَفِق", "إِفَاقَة", "مُفِيق", None, None, None,
                                    "مِنْ بَابِ الْإِفْعَالِ، أَجْوَفُ وَاوِيٌّ: أَفَاقَ مِنْ سُكْرِهِ يُفِيقُ إِفَاقَةً: صَحَا؛ لَازِمٌ.")}
GLOSS_HERE = {"muhammad": ("Muḥammad — here Muḥammad ibn Saʿd, the author, and Aḥmad al-Azraqī's father", "Muhammed — burada müellif Muhammed b. Sa'd ve Ahmed el-Ezrakī'nin babası"),
              "sad-name": ("Saʿd — here the father of Muḥammad ibn Saʿd, the author", "Sa'd — burada müellif Muhammed b. Sa'd'ın babası"),
              "ahmad": ("Aḥmad — here Aḥmad ibn Muḥammad al-Azraqī of Mecca", "Ahmed — burada Mekkeli Ahmed b. Muhammed el-Ezrakī"),
              "khalid": ("Khālid — here the father of ʿAṭṭāf", "Hâlid — burada Attâf'ın babası"),
              "said-name": ("Saʿīd — here Saʿīd ibn al-Musayyib, the Successor of Medina", "Saîd — burada Medineli tâbiî Saîd b. el-Müseyyeb"),
              "musayyab": ("al-Musayyab / al-Musayyib — Saʿīd's father; the vowel of the ya is disputed", "Müseyyeb / Müseyyib — Saîd'in babası; yânın harekesi ihtilaflı"),
              "hadda": ("to inflict the prescribed punishment (ḥadd) on someone (حَدَّهُ يَحُدُّهُ)", "birine had cezası uygulamak"),
              "subh": ("dawn; here the dawn prayer", "sabah; burada sabah namazı")}
HOCA = [("«حَدَّثَنَا مُحَمَّدُ بْنُ سَعْدٍ» — the speaker taken as the transmitter of the Ṭabaqāt from Ibn Saʿd; the edition does not name him here", "«haddesenâ Muhammedu bnu Sa'd» — söyleyen, Tabakāt'ı İbn Sa'd'dan rivayet eden râvi alındı; baskı onu burada adlandırmaz"),
        ("«لَوْ أَنَّ رَجُلًا وَجَدَ سَكْرَانَ» — لَوْ taken as putting a case, its answer left out; أَنَّ's clause as the doer of an omitted «ثَبَتَ» (the other view: a mubtadaʾ with no predicate)", "«lev enne racülen vecede sekrâne» — «lev» farz için alındı, cevabı mahzûf; «enne» cümlesi mahzûf «sebete»nin fâili (diğer görüş: habersiz mübtedâ)"),
        ("«فَيُقِيمُ» read in rafʿ, conjoined to «أَيَدْفَعُهُ»; «فَيُقِيمَ» in nasb after the fa of consequence answering the question is the other reading", "«fe-yukîmu» merfû okundu, «eyedfauhû»ya ma'tûf; soruya cevap sebebiyye fâsından sonra mansûb «fe-yukîme» de okunabilir"),
        ("«لَوْ أُخِذْتَ الْبَارِحَةَ لَحُدِدْتَ» — read in the passive, addressed to the drunk man; the bare letters also allow the active «أَخَذْتُ … لَحَدَدْتُ»", "«lev uhizte'l-bârihate le-hudidte» — meçhul okundu, sarhoşa hitap; harekesiz harfler malum «ehaztu … le-hadadtu» okumaya da izin verir"),
        ("«لَا تَجُوزُ لَكَ شَهَادَةٌ» — taken as a second predicate of «كُنْتَ»; a ḥāl, or a fresh explaining clause, is also possible", "«lâ tecûzu leke şehâdetun» — «kunte»nin ikinci haberi alındı; hâl ya da açıklayıcı yeni cümle de olabilir"),
        ("«أَدْخَلْتُهُ مَنْزِلِي» — «مَنْزِلِي» taken as the second object; nasb with «فِي» dropped is the other view", "«edhaltuhû menzilî» — «menzilî» ikinci mef'ûl alındı; «fî» hazfiyle mansûb olduğu da söylenir"),
        ("«الْمُسَيّبِ» — the ya's vowel is left, as in tabaqat-said-ibn-al-musayyib", "«el-Müseyyib» — yânın harekesi, tabaqat-said-ibn-al-musayyib'deki gibi bırakıldı")]
MANIFEST = manifest_tabaqat(SLUG, 4, {"ar": "اسْتُرْهُ بِثَوْبِكَ", "en": "Cover Him with Your Garment", "tr": "Onu Elbisenle Ört"},
  {"ar": "سَعِيدُ بْنُ الْمُسَيّبِ وَالسَّكْرَانُ", "en": "Saʿīd ibn al-Musayyib and the drunk man", "tr": "Saîd b. el-Müseyyeb ve sarhoş"}, "tabiun",
  "Saʿīd ibn al-Musayyib's entry, vol. 5, printed p. 104 (Shamela p. 1532)", "Saîd b. el-Müseyyeb maddesi, cilt 5, matbû s. 104 (Şâmile s. 1532)",
  "تَرْجَمَةُ سَعِيدِ بْنِ الْمُسَيّبِ، الْجُزْءُ ٥، ص ١٠٤ (الشَّامِلَةُ ص ١٥٣٢)",
  "Ibn Ḥarmala's khabar whole, from «حدثنا محمد بن سعد» to «قد حسنت حاله بعد.»", "İbn Harmele'nin haberinin tamamı, «حدثنا محمد بن سعد»den «قد حسنت حاله بعد.»e kadar",
  "خَبَرُ ابْنِ حَرْمَلَةَ كُلُّهُ، مِنْ «حَدَّثَنَا مُحَمَّدُ بْنُ سَعْدٍ» إِلَى «قَدْ حَسُنَتْ حَالُهُ بَعْدُ»", hoca=HOCA)
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW_GLOSS, MANIFEST, GLOSS_HERE, LEMMA_HERE={"musayyab": "الْمُسَيّب"}, V_NEW=V_NEW)
