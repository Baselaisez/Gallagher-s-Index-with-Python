"""al-Nadwī, al-Sīra al-Nabawiyya — chapter 144: «الدّعوة جهارا على جبل «الصّفا»», second part, Shamela p. 176, printed p. 185: «يا صباحاه» and the question «أرأيتم لو
أخبرتكم …». «فخرج رسول الله … وصعد …» to «… صدّقتموني؟!» .». The report is in al-Bukhārī (4770, 4971) and Muslim (208); al-Nadwī's wording joins the versions, and it is kept as
he prints it. v495-NDW, round 8."""
from sira495_common import *

N_ = 144
TITLE = {"ar": "الدَّعْوَةُ جِهَارًا عَلَى جَبَلِ «الصَّفَا»", "en": "The Call Made Openly on Mount al-Ṣafā", "tr": "Safâ Tepesinde Açıktan Dâvet"}
META = {"pages": "185", "en": "he climbed al-Ṣafā and called «Yā ṣabāḥāh!», the cry the Arabs knew for an enemy's raid; Quraysh gathered, and he asked them whether they would believe him if he told them of horsemen behind the mountain (s1–s7)",
        "tr": "Safâ'ya çıkıp «Yâ sabâhâh!» diye seslendi: Arapların düşman baskını için bildiği sesleniş; Kureyş toplandı, o da dağın eteğinde atlılar olduğunu haber verse kendisine inanıp inanmayacaklarını sordu (s1–s7)"}
NBN = "النَّبِيِّ|the Prophet|Peygamber"; INS = "إِنْسَانٌ|a man|insânün"; QR = "قُرَيْشٍ|Quraysh|Kureyş"
HOCA = [("ch. 144: the report is in al-Bukhārī (4770, 4971) and Muslim (208); the wording here is al-Nadwī's, who joins the versions — al-Bukhārī 4971 has «أَرَأَيْتُمْ إِنْ أَخْبَرْتُكُمْ أَنَّ خَيْلًا تَخْرُجُ مِنْ سَفْحِ هَذَا الْجَبَلِ، أَكُنْتُمْ مُصَدِّقِيَّ؟»",
         "Bölüm 144: rivayet Buhârî (4770, 4971) ve Müslim'dedir (208); buradaki lafız rivayetleri birleştiren Nedvî'nindir — Buhârî 4971'de «أَرَأَيْتُمْ إِنْ أَخْبَرْتُكُمْ أَنَّ خَيْلًا تَخْرُجُ مِنْ سَفْحِ هَذَا الْجَبَلِ، أَكُنْتُمْ مُصَدِّقِيَّ؟» geçer"),
        ("ch. 144 s1, s3: «يَا صَبَاحَاهْ» — a call for help, the alif added and the hāʾ of silence, read with sukūn", "Bölüm 144 s1, s3: «يَا صَبَاحَاهْ» — istiğâse nidâsı, elif ziyade ve hâ-i sekt; sükûn ile okundu"),
        ("ch. 144 s7: «لَوْ أَخْبَرْتُكُمْ … صَدَّقْتُمُونِي» — «أَرَأَيْتُمْ» = tell me; the sentence of the condition stands in the place of its object", "Bölüm 144 s7: «لَوْ أَخْبَرْتُكُمْ … صَدَّقْتُمُونِي» — «أَرَأَيْتُمْ» «bana haber verin» demektir; şart cümlesi mef'ûlün yerindedir")]
LEFT = []
def SABAH(p, q=True):
    t = [YA(), O("صَبَاحَاهْ", "sabahah", "noun", "vocative-munada", "مُنَادًى مُسْتَغَاثٌ مَبْنِيٌّ عَلَى الضَّمِّ الْمُقَدَّرِ فِي مَحَلِّ نَصْبٍ، وَالْأَلِفُ زَائِدَةٌ لِلِاسْتِغَاثَةِ، وَالْهَاءُ لِلسَّكْتِ|The one called upon for help, built on an estimated ḍamma in the seat of nasb; the alif is added for the cry and the hāʾ is the hāʾ of silence: «O (woe of this) morning!»|Yardıma çağrılan (müstegās) münâdâ, takdîrî damme üzere mebnî, mahallen mansûb; elif istiğâse için, hâ sekt içindir: «Ey sabah! (Baskın var!)»", p=p)]
    return Q(t, kind="print")
def WHO(t): return VB(*t)
S = [
 SEN(1, "So the Messenger of Allah (peace and blessings be upon him) went out, climbed Mount «al-Ṣafā» and called at the top of his voice: «Yā ṣabāḥāh! (O, what a morning!)»", "Bunun üzerine Resûlullah (sallallâhu aleyhi ve sellem) çıktı, «Safâ» tepesine tırmandı ve en yüksek sesiyle seslendi: «Yâ sabâhâh! (Ey sabah!)»",
 [VB("فَخَرَجَ", "kharaja", "went out|çıktı", "past", pre="fa"), *RASUL("raf", "fail"), *RI(),
  VB("وَصَعِدَ", "saada-climb", "climbed|tırmandı", "past", "هُوَ|" + NBN, pre="wa"), H("عَلَى", "ala", "on, up|üzerine"),
  W("جَبَلِ", "jabal", "maj", "jarr", "the mountain of|dağı", by="عَلَى", mudaf=True, hang="v:صَعِدَ|climbed|saide"),
  *Q([NM("الصَّفَا", "safa-q", "mi", "jarr-e", "al-Ṣafā|Safâ")], kind="print"),
  VB("وَنَادَى", "nada", "called out|seslendi", "past-e", "هُوَ|" + NBN, pre="wa", g=("form-iii-verbs", "naqis-verbs")),
  PR("بِأَعْلَى", "bi", "ala-highest", "the highest of|en yükseği", "v:نَادَى|called out|nâdâ", case="jarr-e", mudaf=True, g=("ism-tafdil",)),
  W("صَوْتِهِ", "sawt", "mi", "jarr", "his voice|sesi", enc="هِ", who=NBN, p=":"), *SABAH("،")]),
 SEN(2, "It was a cry known and familiar:", "Bu, bilinen ve alışılmış bir seslenişti:",
 [T("وَكَانَتْ", "kana", "verb", ["kana-wa-akhawatuha", "hollow-verbs"], "الْوَاوُ اسْتِئْنَافِيَّةٌ، وَكَانَتْ فِعْلٌ مَاضٍ نَاقِصٌ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالتَّاءُ لِلتَّأْنِيثِ، وَاسْمُهُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هِيَ، يَعُودُ عَلَى الْكَلِمَةِ «يَا صَبَاحَاهْ».", "The waw resumes; the defective past verb «was», with the ta of the feminine; its noun the hidden «it» (the word «yā ṣabāḥāh»).", "Vâv isti'nâf içindir; nâkıs mâzî «idi», tâ te'nîs için; ismi gizli «hiye» («yâ sabâhâh» sözü).", pre=("wa",)),
  W("صَيْحَةً", "sayha-call", "kkana", "nasb", "a cry|bir sesleniş"), W("مَعْرُوفَةً", "maruf-known", "naat", "nasb", "known|bilinen", "صَيْحَةً|a cry|sayhaten", g=("ism-maful",)),
  W("مَأْلُوفَةً", "maluf", "naat2", "nasb", "familiar|alışılmış", "صَيْحَةً|a cry|sayhaten", g=("ism-maful",), p="،")]),
 SEN(3, "whenever a man sensed the danger of an enemy raiding a town or a tribe while they were unaware, he would call: «Yā ṣabāḥāh!»", "biri, habersiz oldukları sırada bir beldeye ya da bir kabileye baskın yapan bir düşmanın tehlikesini sezince «Yâ sabâhâh!» diye seslenirdi.",
 [O("كُلَّمَا", "kullama", "part", "maful-fih", "كُلَّ ظَرْفُ زَمَانٍ مَنْصُوبٌ بِالْفَتْحَةِ، مُضَافٌ، مُتَعَلِّقٌ بِـ«نَادَى» الْآتِي، وَمَا مَصْدَرِيَّةٌ ظَرْفِيَّةٌ، وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ|«Whenever»: كُلَّ, an adverb of time in nasb, annexed, hanging on «he would call» that follows; مَا of the maṣdar and of time, and the phrase after it the second term|«Her ne zaman»: «küll» zaman zarfı, mansûb, muzâf, sonra gelen «nâdâ» fiiline müteallik; «mâ» masdariyye-zarfiyye, te'vîl edilen masdar muzâfun ileyh"),
  VB("أَحَسَّ", "ahassa", "sensed|sezdi", "past", g=("form-iv-verbs", "doubled-verbs")), W("إِنْسَانٌ", "insan", "fail", "raf", "a man|bir insan"),
  PR("بِخَطَرِ", "bi", "khatar", "the danger of|tehlikesi", "v:أَحَسَّ|sensed|ehasse", mudaf=True), W("عَدُوٍّ", "aduww", "mi", "jarr", "an enemy|bir düşman", p="،"),
  VB("يُغِيرُ", "aghara", "raids|baskın yapar", "raf", "هُوَ|الْعَدُوِّ|the enemy|düşman", g=("form-iv-verbs", "hollow-verbs", "jumla-sifa"), cl="وَالْجُمْلَةُ فِي مَحَلِّ جَرٍّ نَعْتٌ لِـ«عَدُوٍّ»|the clause is an adjective of «an enemy», in the seat of jarr|cümle «adüvvin» kelimesinin na'tı, mahallen mecrûr"),
  H("عَلَى", "ala", "upon|üzerine"), W("بَلَدٍ", "balad", "maj", "jarr", "a town|bir belde", by="عَلَى", hang="v:يُغِيرُ|raids|yuğîru", p="،"),
  O("أَوْ", "aw", "part", "atf-nasaq", "حَرْفُ عَطْفٍ لِلتَّخْيِيرِ مَبْنِيٌّ عَلَى السُّكُونِ|«Or», a conjunction|«Ev» («ya da») atıf harfi"), H("عَلَى", "ala", "upon|üzerine"),
  W("قَبِيلَةٍ", "qabila-tribe", "maj", "jarr", "a tribe|bir kabile", by="عَلَى", hang="x:بِـ«يُغِيرُ»، مَعْطُوفَانِ عَلَى «عَلَى بَلَدٍ»|«raids», conjoined to «upon a town»|«alâ beledin» üzerine ma'tûf olarak «yuğîru» fiiline", p="،"),
  H("عَلَى", "ala", "in (a state of)|üzere"), W("غَفْلَةٍ", "ghafla", "maj", "jarr", "unawareness|habersizlik", by="عَلَى", hang="x:بِمَحْذُوفٍ حَالٍ|an omitted ḥāl|mahzûf hâle"),
  JH("مِنْهُمَا", "min", "هُمَا", "الْبَلَدِ وَالْقَبِيلَةِ|the town and the tribe|belde ile kabile", "n:غَفْلَةٍ|unawareness|gafletin", "of both|ikisinin", p="،"),
  VB("نَادَى", "nada", "called|seslendi", "past-e", "هُوَ|الْإِنْسَانِ|the man|o insan", g=("form-iii-verbs", "naqis-verbs"), cl="وَالْجُمْلَةُ جَوَابُ «كُلَّمَا» لَا مَحَلَّ لَهَا مِنَ الْإِعْرَابِ|the clause is the answer of «whenever», with no seat|cümle «küllemâ»nın cevabı, mahalli yoktur", p=":"),
  *SABAH(".")]),
 SEN(4, "So Quraysh did not delay in answering this call,", "Kureyş bu seslenişe karşılık vermekte gecikmedi;",
 [T("فَلَمْ", "lam-jazima", "part", ["lam-jazim", "atf-nasaq"], "الْفَاءُ عَاطِفَةٌ، وَلَمْ حَرْفُ نَفْيٍ وَجَزْمٍ وَقَلْبٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "The fa conjoins; لَمْ, a particle of negation and jazm that turns the present to the past.", "Fâ atıf; «lem» nefy, cezm ve kalb harfi.", pre=("fa",)),
  VB("تَتَأَخَّرْ", "taakhkhara", "did (not) delay|gecik(me)di", "jazm", g=("form-v-verbs", "mahmuz-verbs")), W("قُرَيْشٌ", "quraysh", "fail", "raf", "Quraysh|Kureyş", pos="propn"),
  H("فِي", "fi", "in|-de"), W("تَلْبِيَةِ", "talbiya-answer", "maj", "jarr", "answering|karşılık verme", by="فِي", mudaf=True, hang="v:تَتَأَخَّرْ|delay|teteahhar", g=("masdar",)),
  O("هٰذَا", "hadha", "pron", "asma-al-ishara-wa-sighuha idafa-definiteness", "اسْمُ إِشَارَةٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ|«This», a demonstrative, built, in the seat of jarr as the second term|«Hâzâ» işaret ismi, mebnî, mahallen mecrûr muzâfun ileyh"),
  W("النِّدَاءِ", "nida", "badal", "jarr", "call|sesleniş", "هٰذَا|this|hâzâ", p="،")]),
 SEN(5, "and they gathered to him, one man coming to him and another sending his messenger to him.", "yanında toplandılar: kimi kendisi geliyor, kimi de ona elçisini gönderiyordu.",
 [VB("وَاجْتَمَعُوا", "ijtamaa", "gathered|toplandılar", "past-w", "@" + QR, pre="wa", g=("form-viii-verbs",)), JH("إِلَيْهِ", "ila", "هِ", NBN, "v:اجْتَمَعُوا|gathered|ictemeû", "to him|ona"),
  W("بَيْنَ", "bayna", "makan", "nasb", "between; (here) some …|arasında; (burada) kimi …", mudaf=True, hang="x:بِمَحْذُوفٍ حَالٍ مِنْ وَاوِ «اجْتَمَعُوا»|an omitted ḥāl of the waw of «gathered»|«ictemeû» fiilinin vâvından mahzûf hâle"),
  W("رَجُلٍ", "rajul", "mi", "jarr", "a man|bir adam"), VB("يَجِيءُ", "jaa", "comes|gelir", "raf", "هُوَ|«رَجُلٍ»|the man|adam", g=("hollow-verbs", "mahmuz-verbs", "jumla-sifa"), cl="وَالْجُمْلَةُ فِي مَحَلِّ جَرٍّ نَعْتٌ لِـ«رَجُلٍ»|the clause is an adjective of «a man», in the seat of jarr|cümle «racülin» kelimesinin na'tı, mahallen mecrûr"),
  JH("إِلَيْهِ", "ila", "هِ", NBN, "v:يَجِيءُ|comes|yecîü", "to him|ona"),
  T("وَبَيْنَ", "bayna", "noun", ["atf-nasaq", "maful-fih", "idafa-definiteness"], "الْوَاوُ عَاطِفَةٌ، وَبَيْنَ ظَرْفٌ مَعْطُوفٌ عَلَى «بَيْنَ» الْأُولَى مَنْصُوبٌ بِالْفَتْحَةِ، مُضَافٌ — وَكُرِّرَ لِلتَّوْكِيدِ.", "The waw conjoins; «between», conjoined to the first one, in nasb, annexed — repeated for emphasis.", "Vâv atıf; «beyne» ilk «beyne»ye ma'tûf, mansûb, muzâf — te'kîd için tekrarlandı.", pre=("wa",)),
  W("رَجُلٍ", "rajul", "mi", "jarr", "a man|bir adam"), VB("يَبْعَثُ", "baatha", "sends|gönderir", "raf", "هُوَ|«رَجُلٍ»|the man|adam", g=("jumla-sifa",), cl="وَالْجُمْلَةُ فِي مَحَلِّ جَرٍّ نَعْتٌ لِـ«رَجُلٍ»|the clause is an adjective of «a man», in the seat of jarr|cümle «racülin» kelimesinin na'tı, mahallen mecrûr"),
  JH("إِلَيْهِ", "ila", "هِ", NBN, "v:يَبْعَثُ|sends|yeb'asü", "to him|ona"), W("رَسُولَهُ", "rasul-msg", "obj", "nasb", "his messenger|elçisini", enc="هُ", who="الرَّجُلِ|the man|adam", p=".")]),
 SEN(6, "Then the Messenger of Allah (peace and blessings be upon him) said: «O sons of ʿAbd al-Muṭṭalib, O sons of Fihr, O sons of Kaʿb!", "Resûlullah (sallallâhu aleyhi ve sellem) buyurdu: «Ey Abdülmuttalib oğulları, ey Fihr oğulları, ey Ka'b oğulları!",
 [VB("فَقَالَ", "qala", "said|buyurdu", "past", pre="fa", g=("hollow-verbs",)), *RASUL("raf", "fail"), *RI(p=":"),
  YA(), W("بَنِي", "banu", "mun", "nasb-ya", "sons of|oğulları", mudaf=True), W("عَبْدِ", "abd", "mi", "jarr", "ʿAbd (servant of)|Abd (kul)", mudaf=True), NM("الْمُطَّلِبِ", "muttalib", "mi", "jarr", "al-Muṭṭalib|Muttalib", p="،"),
  YA(), W("بَنِي", "banu", "mun", "nasb-ya", "sons of|oğulları", mudaf=True), NM("فِهْرٍ", "fihr", "mi", "jarr", "Fihr|Fihr", p="،"),
  YA(), W("بَنِي", "banu", "mun", "nasb-ya", "sons of|oğulları", mudaf=True), NM("كَعْبٍ", "kab-name", "mi", "jarr", "Kaʿb|Ka'b", p="!")]),
 SEN(7, "Tell me: if I informed you that horsemen at the foot of this mountain mean to raid you, would you believe me?»", "Söyleyin bana: size bu dağın eteğinde üzerinize baskın yapmak isteyen atlılar olduğunu haber versem, bana inanır mıydınız?»",
 [T("أَرَأَيْتُمْ", "raa", "verb", ["al-istifham", "mahmuz-verbs", "naqis-verbs", "al-bariz-al-muttasil"], "الْهَمْزَةُ لِلِاسْتِفْهَامِ، وَرَأَى فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى السُّكُونِ لِاتِّصَالِهِ بِضَمِيرِ الرَّفْعِ، وَ«تُمْ» ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ رَفْعٍ فَاعِلٌ — وَمَعْنَاهُ: أَخْبِرُونِي.", "The hamza of the question; «you saw», a past verb built on sukūn, «you» (all) its doer — it means «tell me».", "Hemze istifham için; «gördünüz» sükûn üzere mebnî mâzî, «tüm» fâil — «bana haber verin» demektir.", segs=[("أَ", "hamza-istifham", "part"), ("رَأَيْ", "raa", "verb"), ("تُمْ", "pron-2mp", "pron")]),
  O("لَوْ", "law", "part", "huruf-al-shart-fil-kafiya", "حَرْفُ شَرْطٍ غَيْرُ جَازِمٍ مَبْنِيٌّ عَلَى السُّكُونِ|لَوْ «if», a particle of condition that gives no jazm|«Lev» cezmetmeyen şart harfi"),
  T("أَخْبَرْتُكُمْ", "akhbara", "verb", ["form-iv-verbs", "maful-bihi", "al-bariz-al-muttasil"], "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى السُّكُونِ لِاتِّصَالِهِ بِتَاءِ الْفَاعِلِ، وَالتَّاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ رَفْعٍ فَاعِلٌ، وَكُمْ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ أَوَّلُ.", "«I informed you», a past verb built on sukūn; the ta «I» its doer; «you» its first object.", "«Haber versem» sükûn üzere mebnî mâzî; tâ fâil; «küm» birinci mef'ûl.", segs=[("أَخْبَرْتُ", "akhbara", "verb"), ("كُمْ", "pron-2mp", "pron")]),
  O("أَنَّ", "anna", "part", "inna-wa-akhawatuha", "حَرْفُ تَوْكِيدٍ وَنَصْبٍ وَمَصْدَرٍ، وَالْمَصْدَرُ الْمُؤَوَّلُ سَدَّ مَسَدَّ الْمَفْعُولَيْنِ الثَّانِي وَالثَّالِثِ لِـ«أَخْبَرَ»|«That», a particle of emphasis, nasb and the maṣdar; what follows it stands in the place of the second and third objects|«Enne» te'kîd, nasb ve masdar harfi; te'vîl edilen masdar ikinci ve üçüncü mef'ûlün yerini tutar"),
  W("خَيْلًا", "khayl", "iinna", "nasb", "horses, horsemen|atlılar", "أَنَّ|anna|enne"),
  PR("بِسَفْحِ", "bi", "safh", "the foot of|eteği", "x:بِمَحْذُوفٍ نَعْتٍ لِـ«خَيْلًا»|an omitted adjective of «horsemen»|«haylen» kelimesinin mahzûf sıfatına", mudaf=True, note="وَالْبَاءُ بِمَعْنَى «فِي»|the ba in the sense of «in»|bâ «fî» anlamındadır"),
  O("هٰذَا", "hadha", "pron", "asma-al-ishara-wa-sighuha idafa-definiteness", "اسْمُ إِشَارَةٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ|«This», a demonstrative, built, in the seat of jarr as the second term|«Hâzâ» işaret ismi, mebnî, mahallen mecrûr muzâfun ileyh"),
  W("الْجَبَلِ", "jabal", "badal", "jarr", "mountain|dağ", "هٰذَا|this|hâzâ"),
  VB("تُرِيدُ", "arada", "mean, want|ister", "raf", "هِيَ|الْخَيْلِ|the horsemen|atlılar", g=("form-iv-verbs", "hollow-verbs"), cl="وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ «أَنَّ»|the clause is the predicate of anna, in the seat of raf'|cümle «enne»nin haberi, mahallen merfû"),
  O("أَنْ", "an-masdariyya", "part", "an-masdariyya", "حَرْفٌ مَصْدَرِيٌّ وَنَصْبٍ مَبْنِيٌّ عَلَى السُّكُونِ|أَنْ, the particle of the maṣdar that gives nasb|«En» masdariyye, nasb harfi".replace("حَرْفٌ مَصْدَرِيٌّ وَنَصْبٍ", "حَرْفُ مَصْدَرٍ وَنَصْبٍ")),
  VB("تُغِيرَ", "aghara", "to raid|baskın yapmak", "nasb", "هِيَ|الْخَيْلِ|the horsemen|atlılar", q="أَنْ|en", g=("form-iv-verbs", "hollow-verbs"), cl="وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«تُرِيدُ»|the maṣdar so made is the object of «want»|te'vîl edilen masdar «türîdü» fiilinin mef'ûlü"),
  T("عَلَيْكُمْ", "ala", "prep", ["huruf-jarr", "al-bariz-al-muttasil"], "حَرْفُ جَرٍّ، وَكُمْ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ جَرٍّ" + J("بِـ«تُغِيرَ»") + ".", "A jarr letter with «you» — the phrase hangs on «raid»: «upon you».", "Cer harfi; «küm» mahallen mecrûr — câr-mecrûr «tuğîra» fiiline müteallik: «üzerinize».", p="،", segs=[("عَلَيْ", "ala", "prep"), ("كُمْ", "pron-2mp", "pron")]),
  T("صَدَّقْتُمُونِي", "saddaqa", "verb", ["form-ii-verbs", "maful-bihi", "al-bariz-al-muttasil"], "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى السُّكُونِ لِاتِّصَالِهِ بِضَمِيرِ الرَّفْعِ، وَ«تُمْ» ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ رَفْعٍ فَاعِلٌ، وَالْوَاوُ لِلْإِشْبَاعِ، وَالنُّونُ لِلْوِقَايَةِ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ — وَالْجُمْلَةُ جَوَابُ «لَوْ» لَا مَحَلَّ لَهَا مِنَ الْإِعْرَابِ.",
    "«You would believe me», a past verb built on sukūn; «you» (all) its doer, the waw lengthens the vowel, the nun guards the verb, the ya «me» is the object — the clause is the answer of لَوْ, with no seat.", "«Bana inanırdınız» sükûn üzere mebnî mâzî; «tüm» fâil, vâv işbâ' için, nûn vikāye için, yâ (beni) mef'ûl — cümle «lev»in cevabı, mahalli yoktur.", p="؟!", segs=[("صَدَّقْ", "saddaqa", "verb"), ("تُمُو", "pron-2mp", "pron"), ("نِي", "pron-1s", "pron")])]),
]
S[5]["tokens"][7]["quoteBefore"] = "«"; assert S[5]["tokens"][7]["surface"]["full"] == "يَا"; S[5]["tokens"][7].setdefault("grammar", []).insert(0, "al-iqtibas-wal-tadmin")
S[6]["tokens"][-1]["quoteAfter"] = "»"
NEW = {"sabahah": NN("صَبَاحَاهْ", "ص ب ح", "in «يَا صَبَاحَاهْ»: «O (what a) morning!», the cry of one who warns of an enemy's raid", "«yâ sabâhâh» sözünde: «Ey sabah!», düşman baskınını haber verenin seslenişi", level=5),
       "sayha-call": NN("صَيْحَة", "ص ي ح", "a cry, a call shouted out", "sesleniş, yüksek sesle çağırma", level=4),
       "aghara": NV("أَغَارَ", "غ و ر", "IV", "to raid (with عَلَى)", "baskın yapmak («alâ» ile)", level=5),
       "ghafla": NN("غَفْلَة", "غ ف ل", "heedlessness, being unaware", "gaflet, habersizlik", level=4),
       "talbiya-answer": NN("تَلْبِيَة", "ل ب ي", "answering (a call), responding", "(bir çağrıya) karşılık verme, icabet", level=5),
       "safh": NN("سَفْح", "س ف ح", "the foot, the lower slope of a mountain", "dağın eteği, alt yamacı", level=5)}
V = {"aghara": cells("aqama", (("ق", "غ"), ("م", "ر")), masdar="إِغَارَة", ismFail="مُغِير", ismMaful="مُغَار", note="أَجْوَفُ مِنَ الْإِفْعَالِ: أَغَارَ عَلَى الْعَدُوِّ يُغِيرُ إِغَارَةً: هَجَمَ عَلَيْهِ عَلَى غِرَّةٍ.")}
assert V["aghara"]["mazi"][0] == "أَغَارَ" and V["aghara"]["mudari"][0] == "يُغِيرُ" and V["aghara"]["mansub"] == "يُغِيرَ", (V["aghara"]["mazi"], V["aghara"]["mudari"])
GLOSS_HERE = {}
