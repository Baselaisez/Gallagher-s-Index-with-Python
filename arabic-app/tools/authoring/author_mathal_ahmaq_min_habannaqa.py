"""Author content/samples/mathal-ahmaq-min-habannaqa — «أَحْمَقُ مِنْ هَبَنَّقَةَ», the man with the necklace (v376-STO).

RECEIVED TEXT, VERBATIM: al-Maydānī, Majmaʿ al-amthāl (Shamela 12929), 1:217–218 § 1169 (Shamela p. 1191), TWO passages of the same entry, each a
chapter; the dispute of two clans that stands between them is left out and named: research/sources/mathal-ahmaq-min-habannaqa-src.txt.
Run: python3 tools/authoring/author_mathal_ahmaq_min_habannaqa.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stories376_common import *

SLUG = "mathal-ahmaq-min-habannaqa"
HB = ("هَبَنَّقَةَ", "Habannaqa", "Hebennaka"); CAM = ("الْبَعِيرِ", "the camel", "deve"); BRO = ("الْأَخِ", "the brother", "kardeş"); NECK = ("الْقِلَادَةِ", "the necklace", "gerdanlık")
TITLES = [{"ar": "الْبَعِيرُ الضَّالُّ", "en": "The Lost Camel", "tr": "Kayıp Deve"}, {"ar": "الْقِلَادَةُ", "en": "The Necklace", "tr": "Gerdanlık"}]
def ANNAHU(): return tok("أَنَّهُ", "anna", "part", ["inna-wa-akhawatuha", "al-bariz-al-muttasil", "mawadi-fath-anna"], "حَرْفُ تَوْكِيدٍ وَنَصْبٍ وَمَصْدَرِيٌّ، وَالْهَاءُ ضَمِيرُ الشَّأْنِ فِي مَحَلِّ نَصْبٍ اسْمُهَا — وَالْمَصْدَرُ الْمُؤَوَّلُ فَاعِلُ «بَلَغَ».",
   "«that» — a particle of emphasis which puts its noun in nasb; the hāʾ is the pronoun of the matter, its noun; the maṣdar it makes is the doer of «went so far».", "«ki» — te'kîd ve nasb harfi; hâ zamîr-i şe'n, ismi, mahallen mansûb; oluşan masdar «belağa»nın fâilidir.", segments=[seg("أَنَّ", "anna", "part"), seg("هُ", "pron-3ms", "pron")])
S1 = [
 SEN(1, "He is the one of the shells; his name is Yazīd ibn Tharwān, one of Banū Qays ibn Thaʿlaba.", "O, deniz kabuklu adamdır; adı Yezîd b. Servân'dır, Benî Kays b. Sa'lebe'den biridir.",
 [HUWA("هُوَ", ref=HB), NOUN("ذُو", "dhu", "khabar", sign="5", mudaf=True), NOUN("الْوَدَعَاتِ", "wadaat", "mi", p="،"),
  NOUN("وَاسْمُهُ", "ism", "mubt", enc="هُ", ref=HB, pre=("wa",)), NAME("يَزِيدُ", "yazid", "khabar", dipt="wazn"), BN("raf", ("يَزِيدُ", "Yazīd", "Yezîd")), NAME("ثَرْوَانَ", "tharwan", "mi", dipt="nun", p="،"),
  NOUN("أَحَدُ", "ahad", "badal", "raf", mudaf=True, of=("يَزِيدُ", "Yazīd", "Yezîd")), tok("بَنِي", "ibn", "noun", ["idafa-definiteness"], "مُضَافٌ إِلَيْهِ مَجْرُورٌ بِالْيَاءِ لِأَنَّهُ مُلْحَقٌ بِجَمْعِ الْمُذَكَّرِ السَّالِمِ، وَحُذِفَتْ نُونُهُ لِلْإِضَافَةِ، مُضَافٌ.", "The second term, in jarr by the ya: it is treated as a sound masculine plural, and its nūn falls in the iḍāfa; annexed.", "Muzâfun ileyh; cem'-i müzekker sâlime mülhak olduğundan yâ ile mecrûr, nûnu izâfetle düşmüş; muzâf."),
  NAME("قَيْسِ", "qays-name-tf", "mi", note=NT), BN("jarr", ("قَيْسِ", "Qays", "Kays")), NAME("ثَعْلَبَةَ", "thalaba", "mi", dipt="tanith", p=".")]),
 SEN(2, "His foolishness went so far that a camel of his strayed,", "Ahmaklığı o dereceye vardı ki bir devesi kayboldu;",
 [VERB("وَبَلَغَ", "balagha", "m", pre=("wa-isti",), note=("، وَفَاعِلُهُ الْمَصْدَرُ الْمُؤَوَّلُ بَعْدَهُ", "; its doer is the maṣdar after it", "; fâili sonrasındaki masdardır")), PREPT("مِنْ", "min", hg("بَلَغَ", "went so far", "«belağa»ya")), NOUN("حُمْقِهِ", "humq", "majr", by="مِنْ", enc="هِ", ref=HB),
  ANNAHU(), VERB("ضَلَّ", "dalla-stray", "m", g=["doubled-verbs"], doer_after=True, cl=KH_ANNA), PRON_J("لَهُ", "li", "هُ", KHM("حَالٍ مِنْ «بَعِيرٌ»", "ḥāl of «a camel»", "«beîrun»un hâline"), ref=HB), NOUN("بَعِيرٌ", "bair", "fail", p="،")]),
 SEN(3, "and he began to call out: «Whoever finds my camel, it is his!»", "o da: «Devemi kim bulursa onun olsun!» diye bağırmaya başladı.",
 [VERB("فَجَعَلَ", "jaala", "m", hid="هُوَ", ref=HB, note=("، وَهُوَ مِنْ أَفْعَالِ الشُّرُوعِ", "; it is a verb of beginning", "; şurû' (başlama) fiillerindendir"), pre=("fa",)), VERB("يُنَادِي", "nada", "uy", g=["naqis-verbs"], form="form-iii-verbs", hid="هُوَ", ref=HB, cl=KH_FIL, p=":"),
  PART("مَنْ", "man-shartiyya", "اسْمُ شَرْطٍ جَازِمٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ، وَخَبَرُهُ جُمْلَةُ الشَّرْطِ — وَالْجُمْلَةُ مَقُولُ النِّدَاءِ.", "«whoever», a noun of condition, built on sukūn, in the seat of raf' as the mubtadaʾ; the clause of the condition is its predicate; the whole is what he calls.", "«Kim» şart ismi, sükûn üzere mebnî, mahallen merfû mübtedâ; haberi şart cümlesidir; bütünü seslenilen sözdür.", ["huruf-al-shart-fil-kafiya", "mubtada-khabar"], pos="pron"),
  VERB("وَجَدَ", "wajada", "m", g=["mithal-verbs"], hid="هُوَ", ref=("مَنْ", "whoever", "kim"), cl=SHART_JAZM), NOUN("بَعِيرِي", "bair", "maful", sign="ya", enc="ي", ref=HB),
  HUWA("فَهُوَ", pre=("fa-jaw",), ref=CAM), PRON_J("لَهُ", "li", "هُ", KHM("خَبَرِ الْمُبْتَدَأِ، وَالْجُمْلَةُ فِي مَحَلِّ جَزْمٍ جَوَابُ الشَّرْطِ", "predicate, and the sentence answers the condition", "habere; cümle şartın cevabıdır;"), ref=("مَنْ وَجَدَهُ", "the finder", "bulan kişi"), p=".")]),
 SEN(4, "It was said to him: «Then why do you search for it?»", "Ona: «Öyleyse onu niye arıyorsun?» denildi.",
 [VERB("فَقِيلَ", "qala", "p", g=["hollow-verbs", "naib-al-fail"], note=("، وَنَائِبُ الْفَاعِلِ الْجُمْلَةُ الْمَحْكِيَّةُ بَعْدَهُ", "; its deputy doer is the sentence quoted after it", "; nâib-i fâili sonrasında nakledilen cümledir"), pre=("fa",)), PRON_J("لَهُ", "li", "هُ", hg("قِيلَ", "was said", "«kîle»ye"), ref=HB, p=":"),
  tok("فَلِمَ", "li", "prep", ["huruf-jarr", "al-istifham"], "الْفَاءُ الْفَصِيحَةُ، وَاللَّامُ حَرْفُ جَرٍّ، وَ«مَا» اسْمُ اسْتِفْهَامٍ فِي مَحَلِّ جَرٍّ، حُذِفَتْ أَلِفُهُ لِدُخُولِ الْجَارِّ — وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«تَنْشُدُهُ».",
      "«then why?» — the fa shows a condition left unsaid; the lam is a jarr letter, and «what?», whose alif falls after a jarr letter, is in the seat of jarr; the phrase hangs on «search».", "«öyleyse niçin?» — fâ-i fasîha; lâm cer harfi; soru «mâ»sının elifi cer harfinden sonra düşer, mahallen mecrûr; câr-mecrûr «tenşüdühû»ya müteallik.",
      segments=[seg("فَ", "fa", "conj"), seg("لِ", "li", "prep"), seg("مَ", "ma-istifham", "pron")]),
  VERB("تَنْشُدُهُ", "nashada-tf", "u", hid="أَنْتَ", ref=HB, enc="هُ", encref=CAM, p="؟")]),
 SEN(5, "He said: «But where is the sweetness of finding?»", "«Ya bulmanın tadı nerede?» dedi.",
 [QALA_HID(HB), PART("فَأَيْنَ", "ayna", "اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ نَصْبٍ ظَرْفُ مَكَانٍ، مُتَعَلِّقٌ بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ.", "«where?», a question noun of place, built on the fatḥa, in the seat of nasb; it hangs on an omitted predicate, placed first.", "«Nerede?» mekân soru ismi, fetha üzere mebnî, mahallen mansûb; öne alınmış mahzûf habere müteallik.", ["al-istifham", "maful-fih"], pre=("fa-fas",), pos="noun"),
  NOUN("حَلَاوَةُ", "halawa", "mubtm", mudaf=True), NOUN("الْوِجْدَانِ", "wijdan", "mi", p="؟")]),
]
S2 = [
 SEN(1, "And of his foolishness is that he put on his neck a necklace of shells, bones and pottery, though he had a long beard.", "Ahmaklığından biri de şudur: boynuna deniz kabuğu, kemik ve çömlek parçalarından bir gerdanlık taktı; oysa uzun sakallı bir adamdı.",
 [PREPT("وَمِنْ", "min", KHM("خَبَرٍ مُقَدَّمٍ", "predicate, placed first", "öne alınmış habere"), pre=("wa-isti",)), NOUN("حُمْقِهِ", "humq", "majr", by="مِنْ", enc="هِ", ref=HB),
  INNA_P("أَنَّهُ", "anna", enc="هُ", ref=HB, cl=(" — وَالْمَصْدَرُ الْمُؤَوَّلُ مُبْتَدَأٌ مُؤَخَّرٌ", "; the maṣdar it makes is the mubtadaʾ, placed after its khabar", "; oluşan masdar sonraya bırakılmış mübtedâdır")), VERB("جَعَلَ", "jaala", "m", hid="هُوَ", ref=HB, cl=KH_ANNA),
  PREPT("فِي", "fi", hg("جَعَلَ", "put", "«ceale»ye")), NOUN("عُنُقِهِ", "unuq", "majr", by="فِي", enc="هِ", ref=HB), NOUN("قِلَادَةً", "qilada", "maful"),
  PREPT("مِنْ", "min", KHM("نَعْتٍ لِـ«قِلَادَةً»", "adjective of «a necklace»", "«kılâdeten»in na'tına")), NOUN("وَدَعٍ", "wada-shells", "majr", by="مِنْ"), NOUN("وَعِظَامٍ", "azm", "atf", "jarr", pre=("wa",), of=("وَدَعٍ", "shells", "deniz kabuğu")), NOUN("وَخَزَفٍ", "khazaf", "atf", "jarr", pre=("wa",), of=("وَدَعٍ", "shells", "deniz kabuğu"), p="،"),
  HUWA("وَهُوَ", pre=("wa-hal",), ref=HB, extra=HAL_WAW), NOUN("ذُو", "dhu", "khabar", sign="5", mudaf=True), NOUN("لِحْيَةٍ", "lihya", "mi"), NOUN("طَوِيلَةٍ", "tawil-long", "naat", "jarr", of=("لِحْيَةٍ", "a beard", "sakal"), p=".")]),
 SEN(2, "He was asked about that, and said: «So that I may know myself by it, and not get lost.»", "Bu ona sorulunca: «Kendimi onunla tanıyayım ve kaybolmayayım diye» dedi.",
 [VERB("فَسُئِلَ", "saala", "p", g=["mahmuz-verbs", "naib-al-fail"], hid="هُوَ", ref=HB, pre=("fa",)), AN(hang=hg("سُئِلَ", "was asked", "«süile»ye")), ISHARA_T("ذَلِكَ", "dhalika", "فِي مَحَلِّ جَرٍّ بِـ«عَنْ»، وَاللَّامُ لِلْبُعْدِ، وَالْكَافُ لِلْخِطَابِ", "in the seat of jarr after عَنْ", "«an» ile mahallen mecrûr", p="،"),
  QALA_HID(HB, pre=("fa",)),
  VERB("لِأَعْرِفَ", "arafa", "uslam", g=["lam-taleel"], hid="أَنَا", ref=HB, pre=("li-taleel",), cl=(" — وَالْجَارُّ وَالْمَصْدَرُ الْمُؤَوَّلُ مُتَعَلِّقَانِ بِمَحْذُوفٍ تَقْدِيرُهُ: جَعَلْتُهَا", "; the lam and the maṣdar hang on a verb left unsaid: «I put it on»", "; lâm ile masdar mahzûf bir fiile («onu taktım») müteallik")),
  PRON_J("بِهَا", "bi", "هَا", hg("أَعْرِفَ", "know", "«a'rife»ye"), ref=NECK), NOUN("نَفْسِي", "nafs", "maful", sign="ya", enc="ي", ref=HB, p="،"),
  tok("وَلِئَلَّا", "an-nasiba", "part", ["lam-taleel", "la-nafiya", "nawasib-wa-jawazim-al-mudari"], "الْوَاوُ عَاطِفَةٌ، وَاللَّامُ لِلتَّعْلِيلِ، وَ«أَنْ» حَرْفٌ مَصْدَرِيٌّ وَنَصْبٍ، وَ«لَا» نَافِيَةٌ، أُدْغِمَتِ النُّونُ فِي اللَّامِ — أَصْلُهُ: لِأَنْ لَا.",
      "«and so that … not» — the waw conjoins; the lam of purpose, أَنْ which puts the verb in nasb, and لَا which denies it, written as one (li-an-lā).", "«ve … -meyeyim diye» — vâv atıf; ta'lîl lâmı, nasbeden «en» ve nefyeden «lâ» bitişik yazılmıştır (li-en-lâ).",
      segments=[seg("وَ", "wa", "conj"), seg("لِئَلَّا", "an-nasiba", "part")]),
  VERB("أَضِلَّ", "dalla-stray", "us", g=["doubled-verbs"], hid="أَنَا", ref=HB, p=".")]),
 SEN(3, "One night he slept, and his brother took his necklace and put it on.", "Bir gece uyudu; kardeşi onun gerdanlığını alıp kendi boynuna taktı.",
 [VERB("فَبَاتَ", "bata", "m", g=["hollow-verbs"], hid="هُوَ", ref=HB, note=("، وَهُوَ هُنَا تَامٌّ", "; complete here: he passed the night", "; burada tamdır: geceledi"), pre=("fa",)), NOUN("ذَاتَ", "dhat", "zarf", mudaf=True, note=(" — نَائِبٌ عَنْ ظَرْفِ الزَّمَانِ لِإِضَافَتِهِ إِلَيْهِ، مُتَعَلِّقٌ بِـ«بَاتَ»", " — standing for the adverb of time it is annexed to; it hangs on «slept»", " — muzâf olduğu zaman zarfının yerini tutar; «bâte»ye müteallik")), NOUN("لَيْلَةٍ", "layla", "mi", p="،"),
  VERB("وَأَخَذَ", "akhadha", "m", g=["mahmuz-verbs"], doer_after=True, pre=("wa",)), NOUN("أَخُوهُ", "akh", "fail", sign="5", enc="هُ", ref=HB), NOUN("قِلَادَتَهُ", "qilada", "maful", enc="هُ", ref=HB),
  VERB("فَتَقَلَّدَهَا", "taqallada", "m", form="form-v-verbs", hid="هُوَ", ref=BRO, enc="هَا", encref=NECK, pre=("fa",), p=".")]),
 SEN(4, "When he woke and saw the necklace on his brother's neck, he said:", "Sabah olup gerdanlığı kardeşinin boynunda görünce dedi ki:",
 [LAMMA(), VERB("أَصْبَحَ", "asbaha", "m", form="form-iv-verbs", hid="هُوَ", ref=HB, note=("، وَهُوَ هُنَا تَامٌّ", "; complete here: he came to morning", "; burada tamdır: sabaha erdi"), cl=LAMMA_SHART),
  VERB("وَرَأَى", "raa", "ma", g=["naqis-verbs", "mahmuz-verbs"], hid="هُوَ", ref=HB, pre=("wa",)), NOUN("الْقِلَادَةَ", "qilada", "maful"), PREPT("فِي", "fi", KHM("حَالٍ مِنَ «الْقِلَادَةَ»", "ḥāl of «the necklace»", "«el-kılâde»nin hâline")), NOUN("عُنُقِ", "unuq", "majr", by="فِي", mudaf=True), NOUN("أَخِيهِ", "akh", "mi", sign="5", enc="هِ", ref=HB),
  VERB("قَالَ", "qala", "m", g=["hollow-verbs"], hid="هُوَ", ref=HB, cl=JAWAB_LAMMA, p=":")]),
 SEN(5, "«Brother, you are me; so who am I?»", "«Kardeşim, sen bensin; öyleyse ben kimim?»",
 [YA(), NOUN("أَخِي", "akh", "munada", sign="ya", enc="ي", ref=HB, p="،"), HUWA("أَنْتَ", lex="anta", ref=BRO),
  PART("أَنَا", "ana", "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ خَبَرٌ.", "«I», a detached pronoun, built, in the seat of raf' as the predicate.", "«Ben», munfasıl zamir, mebnî, haber olarak mahallen merfû.", ["mubtada-khabar", "al-mabni-wal-mudmar"], pos="pron", p="،"),
  PART("فَمَنْ", "man-istifham", "اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ خَبَرٌ مُقَدَّمٌ.", "«who?», a question noun, built, in the seat of raf' as the predicate, placed first.", "«Kim?» soru ismi, mebnî, öne alınmış haber olarak mahallen merfû.", ["al-istifham", "mubtada-khabar"], pre=("fa-fas",), pos="pron"),
  PART("أَنَا", "ana", "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ مُؤَخَّرٌ.", "«I», a detached pronoun, built, in the seat of raf' as the mubtadaʾ, placed after its khabar.", "«Ben», munfasıl zamir, mebnî, sonraya bırakılmış mübtedâ olarak mahallen merfû.", ["mubtada-khabar", "al-mabni-wal-mudmar"], pos="pron", p="؟")]),
]
NEW = {
 "wadaat": NN("وَدَعَات", "و د ع", "seashells, cowries (one: وَدَعَة)", "deniz kabukları (tekili وَدَعَة)", level=3),
 "wada-shells": NN("وَدَع", "و د ع", "seashells, cowries (the kind)", "deniz kabuğu (cins ismi)", level=3),
 "tharwan": NP("ثَرْوَان", "Tharwān — the father of Yazīd, who was called Habannaqa", "Servân — Hebennaka denilen Yezîd'in babası", level=3),
 "humq": NN("حُمْق", "ح م ق", "foolishness", "ahmaklık", level=2),
 "wijdan": NN("وِجْدَان", "و ج د", "finding (maṣdar of وَجَدَ)", "bulma («vecede»nin masdarı)", level=3),
 "qilada": NN("قِلَادَة", "ق ل د", "a necklace", "gerdanlık, kolye", level=2),
}
GLOSS_HERE = {"yazid": ("Yazīd — the name of the man called Habannaqa", "Yezîd — Hebennaka denilen adamın adı"), "qays-name-tf": ("Qays — in «Banū Qays ibn Thaʿlaba», a clan of Bakr", "Kays — «Benî Kays b. Sa'lebe» adında, Bekr'in bir kolu"),
              "thalaba": ("Thaʿlaba — the father of Qays, ancestor of the clan", "Sa'lebe — Kays'ın babası, kolun atası"), "dalla-stray": ("to stray, to get lost", "kaybolmak, yolunu şaşırmak"), "jaala": ("to put; (with a present verb) to begin", "koymak; (muzâri ile) başlamak"),
              "nafs": ("self (نَفْسِي: myself)", "kendi («nefsî»: kendim)"), "taqallada": ("to put on (as a necklace)", "(gerdanlık gibi) takmak"), "ahad": ("one of", "-den biri"), "asbaha": ("to come to morning, to wake up", "sabaha ermek"), "bata": ("to pass the night, to sleep", "gecelemek"), "dhat": ("(ذَاتَ لَيْلَةٍ) one night — ذَات annexed to a time", "(«zâte leyletin») bir gece — zamana muzâf «zât»"),
              "balagha": ("to reach, to go so far", "ulaşmak, o dereceye varmak"), "an-nasiba": ("that (أَنْ, puts the verb in nasb; here in لِئَلَّا: so that … not)", "-mesi (nasbeden «en»; burada «liellâ»: -mesin diye)"), "nada": ("to call out", "seslenmek, bağırmak")}
CHAPS = [S1, S2]
MANIFEST = manifest376(SLUG, 3, {"ar": "أَحْمَقُ مِنْ هَبَنَّقَةَ", "en": "More Foolish than Habannaqa", "tr": "Hebennaka'dan Ahmak"},
    {"ar": "يُقَالُ لِمَنْ لَا مِثْلَ لَهُ فِي الْحُمْقِ", "en": "Said of a person whose foolishness has no match", "tr": "Ahmaklıkta eşi bulunmayan kimse için söylenir"},
    "maydani", ("١/٢١٧–٢١٨، الْمَثَلُ ١١٦٩ (صَفْحَةُ الشَّامِلَةِ ١١٩١)", "1:217–218, proverb 1169 (Shamela p. 1191)", "1:217–218, 1169. mesel (Şâmile s. 1191)"),
    ("مَوْضِعَانِ مِنْ مَادَّةٍ وَاحِدَةٍ، كُلٌّ مِنْهُمَا فَصْلٌ: «هُوَ ذُو الْوَدَعَاتِ … حَلَاوَةُ الْوِجْدَانِ» وَ«وَمِنْ حُمْقِهِ أَنَّهُ جَعَلَ … فَمَنْ أَنَا»",
     "TWO passages of one entry, each a chapter: «هو ذو الودعات … فأين حلاوة الوجدان» and «ومن حمقه أنه جعل في عنقه … فمن أنا»", "bir maddenin İKİ parçası, her biri bir bölüm: «هو ذو الودعات … فأين حلاوة الوجدان» ve «ومن حمقه أنه جعل في عنقه … فمن أنا»"),
    left=("بَيْنَ الْمَوْضِعَيْنِ خَبَرُ تَنَازُعِ حَيَّيْنِ فِي رَجُلٍ، لَمْ نَنْقُلْهُ", "between the two passages stands the tale of two clans disputing over a man; it is not taken, and nothing is joined across it", "iki parça arasında bir adam üzerine çekişen iki kabilenin hikâyesi vardır; alınmadı ve araya bir şey eklenmedi"),
    said=("of a person whose foolishness has no match.", "ahmaklıkta eşi bulunmayan kimse için."),
    hoca=[("the tale laughs at one named man of the Jāhiliyya; it is told as a proverb, not of his clan", "hikâye Câhiliye'den adı belli bir adama güler; kabilesi hakkında değil, mesel olarak anlatılır"),
          ("ch. 1 s2 «أَنَّهُ ضَلَّ لَهُ بَعِيرٌ»: the hāʾ read as the pronoun of the matter (ḍamīr al-shaʾn)", "1. bölüm s2 «أَنَّهُ ضَلَّ لَهُ بَعِيرٌ»: hâ zamîr-i şe'n okundu")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE)
