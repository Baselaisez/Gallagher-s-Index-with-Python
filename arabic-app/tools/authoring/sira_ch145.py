"""al-Nadwī, al-Sīra al-Nabawiyya — chapter 145: «الدّعوة جهارا على جبل «الصّفا»», third part, Shamela pp. 176–177, printed p. 185: the Arabs answer «yes», and the warning.
«كان العرب واقعيّين عمليّين» to «… بين يدي عذاب شديد» .». The saying is in al-Bukhārī 4770 and 4971 and Muslim 208 (there «فَإِنِّي نَذِيرٌ لَكُمْ بَيْنَ يَدَيْ عَذَابٍ شَدِيدٍ»). v495-NDW, round 8."""
from sira495_common import *

N_ = 145
TITLE = {"ar": "الدَّعْوَةُ جِهَارًا عَلَى جَبَلِ «الصَّفَا»", "en": "The Call Made Openly on Mount al-Ṣafā", "tr": "Safâ Tepesinde Açıktan Dâvet"}
META = {"pages": "185", "en": "the Arabs were men of facts: they knew his truthfulness, he stood on the height and saw both sides, so they said «yes»; then he said: «I am a warner to you before a severe punishment» (s1–s6)",
        "tr": "Araplar gerçekçi insanlardı: doğruluğunu biliyorlardı; o, tepenin iki yanını da gören yerdeydi, «evet» dediler; o da «Ben sizin için şiddetli bir azabın önünde bir uyarıcıyım» buyurdu (s1–s6)"}
NBN = "النَّبِيِّ|the Prophet|Peygamber"; AR = "الْعَرَبِ|the Arabs|Araplar"; RJ = "الرَّجُلِ|the man|o zât"
HOCA, LEFT = [], []
S = [
 SEN(1, "The Arabs were a people of facts and of deeds:", "Araplar gerçekçi ve iş bilir insanlardı:",
 [T("كَانَ", "kana", "verb", ["kana-wa-akhawatuha", "hollow-verbs"], "فِعْلٌ مَاضٍ نَاقِصٌ مَبْنِيٌّ عَلَى الْفَتْحِ.", "The defective past verb «was».", "Nâkıs mâzî «idi»."),
  W("الْعَرَبُ", "arab", "ikana", "raf", "the Arabs|Araplar"), W("وَاقِعِيِّينَ", "waqii", "kkana", "nasb-ya", "realistic, people of facts|gerçekçi"),
  W("عَمَلِيِّينَ", "amali-practical", "kkana2", "nasb-ya", "practical, people of deeds|iş bilir", p="،")]),
 SEN(2, "they saw a man in whom they had tried truthfulness, trustworthiness and good counsel,", "doğruluğunu, güvenilirliğini ve samimiyetini denedikleri bir zât görmüşlerdi;",
 [INNA("إِنَّهُمْ", [("إِنَّ", "inna", "part"), ("هُمْ", "pron-3mp", "pron")], "هُمْ|they, the Arabs|onlar, Araplar"),
  VB("رَأَوْا", "raa", "saw|gördüler", "past-wt", g=("mahmuz-verbs", "naqis-verbs"), doer="", cl="وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ «إِنَّ»|the clause is the predicate of inna, in the seat of raf'|cümle «inne»nin haberi, mahallen merfû"),
  W("رَجُلًا", "rajul", "obj", "nasb", "a man|bir zât"),
  VB("جَرَّبُوا", "jarraba", "tried|denediler", "past-w", "", g=("form-ii-verbs", "jumla-sifa"), cl="وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ نَعْتٌ لِـ«رَجُلًا»|the clause is an adjective of «a man», in the seat of nasb|cümle «racülen» kelimesinin na'tı, mahallen mansûb"),
  JH("عَلَيْهِ", "ala", "هِ", RJ, "v:جَرَّبُوا|tried|cerrebû", "in him|onda"), W("الصِّدْقَ", "sidq", "obj", "nasb", "truthfulness|doğruluk", g=("masdar",)),
  W("وَالْأَمَانَةَ", "amana-trust", "atf", "nasb", "trustworthiness|güvenilirlik", "الصِّدْقَ|truthfulness|es-sıdk", pre="wa"),
  W("وَالنَّصِيحَةَ", "nasiha", "atf", "nasb", "good counsel, sincerity|samimiyet, hayırhahlık", "الصِّدْقَ|truthfulness|es-sıdk", pre="wa", p="،")]),
 SEN(3, "who had stood on a mountain, seeing what was before him and looking at what was behind it,", "o bir dağın üstünde durmuş, önündekini görüyor, arkasındakine de bakıyordu;",
 [QAD(), VB("وَقَفَ", "waqafa", "stood|durdu", "past", "هُوَ|" + RJ, g=("mithal-verbs", "jumla-sifa"), cl="وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ نَعْتٌ ثَانٍ لِـ«رَجُلًا»|the clause is a second adjective of «a man», in the seat of nasb|cümle «racülen» kelimesinin ikinci na'tı, mahallen mansûb"),
  H("عَلَى", "ala", "on|üstünde"), W("جَبَلٍ", "jabal", "maj", "jarr", "a mountain|bir dağ", by="عَلَى", hang="v:وَقَفَ|stood|vekafe"),
  VB("يَرَى", "raa", "sees|görür", "raf-a", "هُوَ|" + RJ, cl="hal", g=("mahmuz-verbs", "naqis-verbs")),
  SEAT("مَا", "ma-mawsula", "rel", "nasb", "مَفْعُولٌ بِهِ لِـ«يَرَى»|the object of «sees», «what»|«yerâ» fiilinin mef'ûlü, «şey»", g="maful-bihi"),
  W("أَمَامَهُ", "amama", "makan", "nasb", "before him|önünde", enc="هُ", who=RJ, hang="x:بِمَحْذُوفٍ صِلَةِ الْمَوْصُولِ|an omitted ṣila|mahzûf sılaya", pos="adv", p="،"),
  VB("وَيَنْظُرُ", "nazara", "looks|bakar", "raf", "هُوَ|" + RJ, pre="wa"), H("إِلَى", "ila", "at|-e"),
  SEAT("مَا", "ma-mawsula", "rel", "jarr", "بِـ«إِلَى»، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«يَنْظُرُ»|after ʿilā, «what» — the phrase hangs on «looks»|«ilâ» ile, «şey» — câr-mecrûr «yenzuru» fiiline müteallik".replace("ʿilā", "ilā")),
  W("وَرَاءَهُ", "wara", "makan", "nasb", "behind him|arkasında", enc="هُ", who=RJ, hang="x:بِمَحْذُوفٍ صِلَةِ الْمَوْصُولِ|an omitted ṣila|mahzûf sılaya", p="،")]),
 SEN(4, "while they saw only what was in front of them.", "onlarsa yalnız kendi önlerindekini görüyorlardı.",
 [SEAT("وَهُمْ", "hum", "pron", "raf", "مُبْتَدَأٌ، يَعُودُ عَلَى الْعَرَبِ|the mubtadaʾ (the Arabs), «they»|mübtedâ (Araplar), «onlar»", pre="wa-h", g="mubtada-khabar al-hal-jumla-wa-rabituha"),
  LA(), VB("يَرَوْنَ", "raa", "see|görürler", "raf-n", "", cl="khab", g=("mahmuz-verbs", "naqis-verbs"), segs=[("يَرَ", "raa", "verb"), ("وْنَ", "pron-3mp", "pron")]),
  O("إِلَّا", "illa", "part", "istithna-mufarragh", "أَدَاةُ حَصْرٍ لَا عَمَلَ لَهَا، وَالِاسْتِثْنَاءُ مُفَرَّغٌ|إِلَّا, a particle of restriction with no work; the exception is «emptied»: «only»|«İllâ» hasr edatı, amel etmez; istisnâ müferrağdır"),
  SEAT("مَا", "ma-mawsula", "rel", "nasb", "مَفْعُولٌ بِهِ لِـ«يَرَوْنَ»|the object of «see», «what»|«yeravne» fiilinin mef'ûlü, «şey»", g="maful-bihi"),
  SEAT("هُوَ", "huwa", "pron", "raf", "مُبْتَدَأٌ، يَعُودُ عَلَى «مَا»|the mubtadaʾ, going back to «what»: «it»|mübtedâ, «mâ»ya döner: «o»", g="mubtada-khabar", note="وَالْجُمْلَةُ صِلَةُ الْمَوْصُولِ|the clause is the ṣila of the relative|cümle mevsûlün sılası"),
  W("أَمَامَهُمْ", "amama", "makan", "nasb", "before them|önlerinde", enc="هُمْ", who=AR, hang="x:بِمَحْذُوفٍ خَبَرِ الْمُبْتَدَإِ|an omitted predicate|mahzûf habere", pos="adv", p="،")]),
 SEN(5, "So their intelligence and their fairness led them to believe this trustworthy, truthful bearer of news, and they said: «Yes.»", "Zekâları ve insafları onları bu güvenilir, doğru sözlü haberciyi tasdik etmeye götürdü ve «Evet» dediler.",
 [VB("فَهَدَاهُمْ", "hada", "led|götürdü", "past-e", pre="fa", enc="هُمْ", who=AR, g=("naqis-verbs",)),
  W("ذَكَاؤُهُمْ", "dhaka-intelligence", "fail", "raf", "their intelligence|zekâları", enc="هُمْ", who=AR), W("وَإِنْصَافُهُمْ", "insaf", "atf", "raf", "their fairness|insafları", "ذَكَاءُ|intelligence|zekâü", pre="wa", enc="هُمْ", who=AR, g=("masdar",)),
  H("إِلَى", "ila", "to|-e"), W("تَصْدِيقِ", "tasdiq", "maj", "jarr", "believing|tasdik etme", by="إِلَى", mudaf=True, hang="v:هَدَى|led|hedâ", g=("masdar",)),
  SEAT("هٰذَا", "hadha", "this", "jarr", "مُضَافٌ إِلَيْهِ|the second term of the idafa, «this»|muzâfun ileyh, «bu»", g="idafa-definiteness"),
  W("الْمُخْبِرِ", "mukhbir", "badal", "jarr", "bearer of news|haberci", "هٰذَا|this|hâzâ", g=("ism-fail",)), W("الْأَمِينِ", "amin", "naat", "jarr", "trustworthy|güvenilir", "الْمُخْبِرِ|the bearer of news|el-muhbir"),
  W("الصَّادِقِ", "sadiq", "naat2", "jarr", "truthful|doğru sözlü", "الْمُخْبِرِ|the bearer of news|el-muhbir", g=("ism-fail",), p="،"),
  VB("فَقَالُوا", "qala", "said|dediler", "past-w", "@" + AR, pre="fa", g=("hollow-verbs",), p=":"),
  O("نَعَمْ", "naam", "part", "al-iqtibas-wal-tadmin", "حَرْفُ جَوَابٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا مَحَلَّ لَهُ — وَجُمْلَةُ الْجَوَابِ الْمُقَدَّرَةُ مَقُولُ الْقَوْلِ|«Yes», a particle of answer with no seat — the answer understood after it is what is said|«Neam» cevap harfi, mahalli yoktur — mukadder cevap cümlesi mekūlü'l-kavl", p=".")]),
 SEN(6, "When this natural first stage was complete and the hearers had borne witness, the Messenger of Allah (peace and blessings be upon him) said: «Then I am a warner to you before a severe punishment.»", "Bu tabiî ilk merhale tamamlanıp dinleyenlerin şahitliği gerçekleşince Resûlullah (sallallâhu aleyhi ve sellem) buyurdu: «Öyleyse ben sizin için şiddetli bir azabın önünde bir uyarıcıyım.»",
 [LAMMA("wa-i", "قَالَ|said|kāle"), VB("تَمَّتْ", "tamma", "was complete|tamamlandı", "past-f", cl="lamma", g=("doubled-verbs",)),
  SEAT("هٰذِهِ", "hadhihi", "this", "raf", "فَاعِلٌ|the doer, «this»|fâil, «bu»", g="fail"), W("الْمَرْحَلَةُ", "marhala", "badal", "raf", "stage|merhale, aşama", "هٰذِهِ|this|hâzihî"),
  W("الطَّبِيعِيَّةُ", "tabii", "naat", "raf", "natural|tabiî", "الْمَرْحَلَةُ|the stage|el-merhale"), W("الْبِدَائِيَّةُ", "bidai", "naat2", "raf", "first, of the beginning|başlangıç", "الْمَرْحَلَةُ|the stage|el-merhale", p="،"),
  VB("وَتَحَقَّقَتْ", "tahaqqaqa-fulfil", "came true, was fulfilled|gerçekleşti", "past-f", pre="wa", g=("form-v-verbs", "doubled-verbs")), W("شَهَادَةُ", "shahada", "fail", "raf", "the witness of|şahitliği", mudaf=True),
  W("الْمُسْتَمِعِينَ", "mustami", "mi", "jarr-ya", "the hearers|dinleyenler", g=("ism-fail",), p="،"),
  VB("قَالَ", "qala", "said|buyurdu", "past", cl="jlamma", g=("hollow-verbs",)), *RASUL("raf", "fail"), *RI(p=":"),
  *Q([INNA("فَإِنِّي", [("فَ", "fa", "conj"), ("إِنِّ", "inna", "part"), ("ي", "pron-1s", "pron")], "الْيَاءُ|I, the Prophet|ben, Peygamber", pre="fa-f", note="وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ مَقُولُ الْقَوْلِ|the clause is what is said, in the seat of nasb|cümle mekūlü'l-kavl, mahallen mansûb"),
   W("نَذِيرٌ", "nadhir", "kinna", "raf", "a warner|bir uyarıcı", "إِنَّ|inna|inne"),
   T("لَكُمْ", "li", "prep", ["huruf-jarr", "al-bariz-al-muttasil"], "اللَّامُ حَرْفُ جَرٍّ، وَكُمْ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ جَرٍّ" + J("بِـ«نَذِيرٌ»") + ".", "The lam, a jarr letter with «you» — the phrase hangs on «warner»: «to you».", "Lâm cer harfi; «küm» mahallen mecrûr — câr-mecrûr «nezîrun» kelimesine müteallik: «size».", segs=[("لَ", "li", "prep"), ("كُمْ", "pron-2mp", "pron")]),
   W("بَيْنَ", "bayna", "makan", "nasb", "between (with the next word: before)|arasında (sonraki kelimeyle: önünde)", mudaf=True, hang="n:نَذِيرٌ|warner|nezîrun"),
   W("يَدَيْ", "yad", "mi", "jarr-2", "the two hands of (with bayna: before)|iki eli (beyne ile: önünde)", mudaf=True, note="وَحُذِفَتِ النُّونُ لِلْإِضَافَةِ|its nun dropped for the idafa|nûn izâfet için düştü", g=("al-muthanna",)),
   W("عَذَابٍ", "adhab", "mi", "jarr", "a punishment|bir azap"), W("شَدِيدٍ", "shadid", "naat", "jarr", "severe|şiddetli", "عَذَابٍ|a punishment|azâbin", p=".")], kind="hadith")]),
]
NEW = {"waqii": NN("وَاقِعِيّ", "و ق ع", "realistic, one who goes by facts", "gerçekçi, vâkıaya bakan", level=4), "amali-practical": NN("عَمَلِيّ", "ع م ل", "practical, one who looks to deeds", "iş bilir, amelî", level=3),
       "bidai": NN("بِدَائِيّ", "ب د ء", "of the beginning, first", "başlangıca ait, ilk", level=4), "mustami": NN("مُسْتَمِع", "س م ع", "a hearer, one who listens (active participle of اسْتَمَعَ)", "dinleyen (istemea'nın ism-i fâili)", level=3)}
V, GLOSS_HERE = {}, {"marhala": ("a stage; a day's journey", "merhale, aşama; konak (bir günlük yol)")}
