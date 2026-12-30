"""al-Nadwī, al-Sīra al-Nabawiyya — chapter 143: «الدّعوة جهارا على جبل «الصّفا»», first part, Shamela pp. 175–176, printed pp. 184–185: three years of calling in private,
then the command to make it known, with the three places of the Qurʾān al-Nadwī quotes (al-Ḥijr 94, al-Shuʿarāʾ 214–215, al-Ḥijr 89). «وكان رسول الله … يخفي أمره» to
«… النَّذِيرُ الْمُبِينُ». The verses keep the vowels the e-text prints, completed in the house way (the fatḥa before a long alif: «بِما» → «بِمَا», «جَناحَكَ» → «جَنَاحَكَ»); the
editor's verse locators in square brackets are not shown, the verse number inside the second quotation is. v495-NDW, round 8."""
from sira495_common import *

N_ = 143
TITLE = {"ar": "الدَّعْوَةُ جِهَارًا عَلَى جَبَلِ «الصَّفَا»", "en": "The Call Made Openly on Mount al-Ṣafā", "tr": "Safâ Tepesinde Açıktan Dâvet"}
META = {"pages": "184–185", "en": "the Messenger of Allah (peace and blessings be upon him) called in private for three years; then Allah the Exalted commanded him to make His religion known, with the verses 15:94, 26:214–215 and 15:89 (s1–s4)",
        "tr": "Resûlullah (sallallâhu aleyhi ve sellem) üç yıl gizlice dâvet etti; sonra Allah Teâlâ ona dinini açığa vurmasını emretti: Hicr 94, Şuarâ 214–215 ve Hicr 89 (s1–s4)"}
NBN = "النَّبِيِّ|the Prophet|Peygamber"; AL = "اللهِ|Allah|Allah"; ANTA = "أَنْتَ|النَّبِيِّ|the Prophet|Peygamber"
HOCA = [("ch. 143 s2: «فَاصْدَعْ بِمَا تُؤْمَرُ» — «مَا» read as the relative, its pronoun left out (تُؤْمَرُ بِهِ); «مَا» of the maṣdar (by your being commanded) is also read", "Bölüm 143 s2: «فَاصْدَعْ بِمَا تُؤْمَرُ» — «mâ» ism-i mevsûl okundu, âidi mahzûf (تُؤْمَرُ بِهِ); masdariyye de okunur"),
        ("ch. 143 s4: «أَنَا» read as the pronoun of separation, «النَّذِيرُ» the predicate of إِنَّ; also a mubtadaʾ with its own predicate", "Bölüm 143 s4: «أَنَا» fasıl zamiri, «en-nezîr» «inne»nin haberi okundu; mübtedâ da okunur"),
        ("ch. 143 s4: the print has the author's own «و» and then the verse's «وَ» («ووَ قُلْ»): both are kept", "Bölüm 143 s4: basmada önce müellifin «و»ı, sonra âyetin kendi «وَ»ı vardır («ووَ قُلْ»): ikisi de korundu")]
LEFT = [("ch. 143: the editor's verse locators «[الحجر: ٩٤]», «[الشعراء: ٢١٤- ٢١٥]», «[الحجر: ٨٩]»", "Bölüm 143: hazırlayanın âyet yerleri «[الحجر: ٩٤]», «[الشعراء: ٢١٤- ٢١٥]», «[الحجر: ٨٩]»")]
def QALA(full, pre, p):
    return VB(full, "qala", "said|buyurdu", "past", "هُوَ|" + AL, pre=pre, g=("hollow-verbs",), p=p)
S = [
 SEN(1, "The Messenger of Allah (peace and blessings be upon him) kept his affair hidden, and three years passed so.", "Resûlullah (sallallâhu aleyhi ve sellem) işini gizli tutuyordu; böylece üç yıl geçti.",
 [T("وَكَانَ", "kana", "verb", ["kana-wa-akhawatuha", "hollow-verbs"], "الْوَاوُ اسْتِئْنَافِيَّةٌ، وَكَانَ فِعْلٌ مَاضٍ نَاقِصٌ مَبْنِيٌّ عَلَى الْفَتْحِ.", "The waw resumes; the defective past verb «was».", "Vâv isti'nâf içindir; nâkıs mâzî «idi».", pre=("wa",)),
  *RASUL("raf", "ikana"), *RI(),
  VB("يُخْفِي", "akhfa", "kept hidden|gizliyordu", "raf-y", "هُوَ|" + NBN, cl="kkana", g=("form-iv-verbs", "naqis-verbs")),
  W("أَمْرَهُ", "amr", "obj", "nasb", "his affair|işini", enc="هُ", who=NBN, p="،"),
  VB("وَمَضَى", "mada", "passed|geçti", "past-e", pre="wa", g=("naqis-verbs",)),
  H("عَلَى", "ala", "over, upon|üzerine"), O("ذٰلِكَ", "dhalika", "pron", "huruf-jarr asma-al-ishara-wa-sighuha", "اسْمُ إِشَارَةٍ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ جَرٍّ بِـ«عَلَى»" + J("بِـ«مَضَى»") + "|«That», a demonstrative, built, in the seat of jarr after ʿalā — the phrase hangs on «passed»|«Zâlike» işaret ismi, mebnî, «alâ» ile mahallen mecrûr — câr-mecrûr «medâ» fiiline müteallik"),
  W("ثَلَاثُ", "thalath", "fail", "raf", "three|üç", mudaf=True), W("سَنَوَاتٍ", "sana", "mi", "jarr", "years|yıl", g=("jam-muannath-salim",), p="،")]),
 SEN(2, "Then Allah the Exalted commanded him to make His religion known, and said: «So proclaim what you are commanded, and turn away from those who associate (others with Allah)»;", "Sonra Allah Teâlâ ona dinini açığa vurmasını emretti ve buyurdu: «Sana emrolunanı açıkça bildir ve müşriklerden yüz çevir»;",
 [THUMMA(), VB("أَمَرَهُ", "amara-command", "commanded|emretti", "past", enc="هُ", who=NBN, g=("mahmuz-verbs",)), ALLAH("raf", "fail"), TAALA(),
  PR("بِإِظْهَارِ", "bi", "izhar", "making known|açığa vurma", "v:أَمَرَ|commanded|emera", mudaf=True, g=("masdar",)), W("دِينِهِ", "din", "mi", "jarr", "His religion|dini", enc="هِ", who=AL, p="،"),
  QALA("وَقَالَ", "wa", ":"),
  *Q([VB("فَاصْدَعْ", "sadaa", "proclaim openly|açıkça bildir", "amr", ANTA, pre="fa-f", cl="maqul"),
   T("بِمَا", "bi", "prep", ["huruf-jarr", "ism-mawsul"], "الْبَاءُ حَرْفُ جَرٍّ، وَمَا اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ بِالْبَاءِ" + J("بِـ«اصْدَعْ»") + ".", "The ba, a jarr letter, with مَا «what», a relative noun in the seat of jarr — the phrase hangs on «proclaim».", "Bâ cer harfi ve «mâ» ism-i mevsûl, mahallen mecrûr — câr-mecrûr «ısda'» fiiline müteallik.", segs=[("بِ", "bi", "prep"), ("مَا", "ma-mawsula", "pron")]),
   VB("تُؤْمَرُ", "amara-command", "you are commanded|emrolunuyorsun", "raf-p", "*وَنَائِبُ الْفَاعِلِ ضَمِيرٌ مُسْتَتِرٌ وُجُوبًا تَقْدِيرُهُ: أَنْتَ|what stands for its doer is the hidden «you»|nâib-i fâili vücûben gizli «ente»", cl="sila", note="وَالْعَائِدُ مَحْذُوفٌ: تُؤْمَرُ بِهِ|the returning pronoun is left out: «with it»|âid zamir mahzûftur: «onunla»", g=("mahmuz-verbs", "naib-al-fail")),
   VB("وَأَعْرِضْ", "aarada", "turn away|yüz çevir", "amr", ANTA, pre="wa", g=("form-iv-verbs",)),
   O("عَنِ", "an", "prep", "huruf-jarr", "حَرْفُ جَرٍّ، وَحُرِّكَ بِالْكَسْرِ لِالْتِقَاءِ السَّاكِنَيْنِ|A jarr letter «from», voweled with kasra before the article|«-den» — cer harfi; iki sâkin buluştuğu için kesre ile harekelendi"),
   W("الْمُشْرِكِينَ", "mushrik", "maj", "jarr-ya", "those who associate others with Allah|müşrikler", by="عَنْ", hang="v:أَعْرِضْ|turn away|a'rıd", g=("ism-fail",), p="،")], kind="quran")]),
 SEN(3, "and He said: «And warn your nearest kin (214), and lower your wing to the believers who follow you»;", "ve buyurdu: «En yakın akrabanı uyar (214) ve sana uyan mü'minlere kanadını indir»;",
 [QALA("وَقَالَ", "wa", ":"),
  *Q([VB("وَأَنْذِرْ", "andhara", "warn|uyar", "amr", ANTA, pre="wa", cl="maqul", g=("form-iv-verbs",)),
   W("عَشِيرَتَكَ", "ashira", "obj", "nasb", "your kin|akraban", enc="كَ", who=NBN),
   W("الْأَقْرَبِينَ", "aqrab", "naat", "nasb-ya", "the nearest|en yakın", "عَشِيرَةَ|kin|aşîrete", g=("ism-tafdil",), p=" (٢١٤)"),
   VB("وَاخْفِضْ", "khafada", "lower|indir", "amr", ANTA, pre="wa"),
   W("جَنَاحَكَ", "janah", "obj", "nasb", "your wing|kanadın", enc="كَ", who=NBN, note="وَخَفْضُ الْجَنَاحِ كِنَايَةٌ عَنِ التَّوَاضُعِ وَاللِّينِ|to lower the wing is to be humble and gentle|kanat indirmek: tevazu ve yumuşaklık göstermek"),
   T("لِمَنِ", "li", "prep", ["huruf-jarr", "ism-mawsul"], "اللَّامُ حَرْفُ جَرٍّ، وَمَنْ اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ، وَحُرِّكَ بِالْكَسْرِ لِالْتِقَاءِ السَّاكِنَيْنِ" + J("بِـ«اخْفِضْ»") + ".", "The lam, a jarr letter, with «who», a relative noun in the seat of jarr (kasra before the next sukūn) — the phrase hangs on «lower».", "Lâm cer harfi; «men» ism-i mevsûl, mahallen mecrûr (iki sâkin buluştuğu için kesreli) — câr-mecrûr «ihfid» fiiline müteallik.", segs=[("لِ", "li", "prep"), ("مَنِ", "man", "pron")]),
   VB("اتَّبَعَكَ", "ittabaa", "followed|uydu", "past", "هُوَ|الْمَوْصُولِ «مَنْ»|the relative «who»|«men»", enc="كَ", who=NBN, cl="sila", g=("form-viii-verbs",)),
   O("مِنَ", "min", "prep", "huruf-jarr", "حَرْفُ جَرٍّ لِلْبَيَانِ، وَحُرِّكَ بِالْفَتْحِ لِالْتِقَاءِ السَّاكِنَيْنِ|A jarr letter that makes plain, voweled with fatḥa before the article: «of»|Beyân için cer harfi; iki sâkin buluştuğu için fetha ile harekelendi: «-den»"),
   W("الْمُؤْمِنِينَ", "mumin", "maj", "jarr-ya", "the believers|mü'minler", by="مِنْ", hang="x:بِمَحْذُوفٍ حَالٍ مِنْ «مَنْ»|an omitted ḥāl of «who»|«men» kelimesinden mahzûf hâle", g=("ism-fail",), p="،")], kind="quran")]),
 SEN(4, "and: «And say: I am indeed the plain warner.»", "ve: «De ki: Ben gerçekten apaçık uyarıcıyım.»",
 [O("وَ", "wa", "conj", "atf-nasaq", "حَرْفُ عَطْفٍ مِنْ كَلَامِ الْمُؤَلِّفِ يَعْطِفُ الْآيَةَ عَلَى مَا قَبْلَهَا|A conjunction, the author's own, joining this verse to those before it|Atıf harfi, müellifin kendi sözüdür; âyeti öncekilere bağlar"),
  *Q([VB("وَقُلْ", "qala", "say|de ki", "amr", ANTA, pre="wa", g=("hollow-verbs",)),
   T("إِنِّي", "inna", "part", ["inna-wa-akhawatuha", "al-bariz-al-muttasil"], "إِنَّ حَرْفُ تَوْكِيدٍ وَنَصْبٍ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ اسْمُ «إِنَّ» — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ مَقُولُ الْقَوْلِ.", "إِنَّ, a particle of emphasis and nasb; the ya «I» its noun, in the seat of nasb — the clause is what is said.", "«İnne» te'kîd ve nasb harfi; yâ (ben) ismi, mahallen mansûb — cümle mekūlü'l-kavl.", segs=[("إِنِّ", "inna", "part"), ("ي", "pron-1s", "pron")]),
   O("أَنَا", "ana", "pron", "damir-fasl", "ضَمِيرُ فَصْلٍ يُفِيدُ التَّوْكِيدَ لَا مَحَلَّ لَهُ مِنَ الْإِعْرَابِ|«I», a pronoun of separation for emphasis, with no seat|«Ben» te'kîd için fasıl zamiri, mahalli yoktur"),
   W("النَّذِيرُ", "nadhir", "kinna", "raf", "the warner|uyarıcı", "إِنَّ|inna|inne"),
   W("الْمُبِينُ", "mubin", "naat", "raf", "the plain|apaçık", "النَّذِيرُ|the warner|en-nezîr", g=("ism-fail",), p=".")], kind="quran")]),
]
NEW, V, GLOSS_HERE = {}, {}, {"sadaa": ("to declare openly (صَدَعَ بِهِ; from the splitting of a thing)", "açıkça bildirmek (صَدَعَ بِهِ; aslı: yarmak)")}
