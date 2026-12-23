"""Author the serial «كَلِيلَةُ وَدِمْنَةُ» — content/samples/kalila-01-al-sawt … kalila-10-al-haqq: ten linked episodes for beginners (v376-STO, stage two).

A RETELLING in our own simple words after Ibn al-Muqaffaʿ (d. 142), the chapter of the Lion and the Bull (Shamela 26537, pp. 87–168); the page of every
episode stands in its attribution. The order is the word plan's: research/beginner-shelf-plan-2026-12-23.md.
Run: python3 tools/authoring/author_kalila_serial.py [slug …]
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from retellings377_common import *

VOICE = ("«الصَّوْتَ»", "the voice", "ses")
EP = {}
# ---------------------------------------------------------------------------------------------------------------- 1
EP["kalila-01-al-sawt"] = dict(
 title={"ar": "كَلِيلَةُ وَدِمْنَةُ (١): الصَّوْتُ", "en": "Kalīla and Dimna 1: The Voice", "tr": "Kelîle ve Dimne 1: Ses"},
 sub={"ar": "مَا هَذَا الصَّوْتُ؟", "en": "A lion king is afraid — of a voice", "tr": "Aslan kral bir sesten korkuyor"},
 where=("ص ٩٥ وَمَا بَعْدَهَا (صَفْحَةُ الشَّامِلَةِ ٨٧–٨٨)", "p. 95 f. (Shamela pp. 87–88)", "s. 95 vd. (Şâmile s. 87–88)"),
 changed=("the bull's owner and the road that brought him are left out; the lion asks his question aloud; the brothers' long talk about serving kings is one line.",
          "öküzün sahibi ve onu getiren yol anlatılmadı; aslan sorusunu açıktan soruyor; iki kardeşin krallara hizmet üzerine uzun konuşması tek satıra indirildi."),
 new=dict(NAMES),
 S=[
 ("In the forest is a big lion, and he is its king.", "Ormanda büyük bir aslan var; o, ormanın kralıdır.",
  [J("فِي", "الْغَابَةِ", "ghaba-forest", HKM), ML("أَسَدٌ", "asad"), A("كَبِيرٌ،", "kabir", "raf", ("أَسَدٌ", "a lion", "aslan")), P("هُوَ", "huwa", LION, pre="wa"), K("مَلِكُهَا.", "malik-king", enc="هَا", ref=("الْغَابَةِ", "the forest", "orman"))]),
 ("At his door are two brothers: Kalīla and Dimna.", "Kapısında iki kardeş var: Kelîle ve Dimne.",
  [Z("عِنْدَ", "inda", HKM, pre="wa"), I("بَابِهِ", "bab", enc="هِ", ref=LION), ML("أَخَوَانِ:", "akh", sign="du"), KL("raf", "badal", of=("أَخَوَانِ", "two brothers", "iki kardeş")), DM("raf", "atf", pre="wa", full="دِمْنَةُ.", of=("كَلِيلَةُ", "Kalīla", "Kelîle"))]),
 ("Kalīla is wise, and Dimna is clever.", "Kelîle akıllıdır, Dimne ise kurnazdır.",
  [KL("raf", "mubt"), K("عَاقِلٌ،", "aqil"), DM("raf", "mubt", pre="wa"), K("ذَكِيٌّ.", "dhaki")]),
 ("A strong bull came to the grass and the water.", "Güçlü bir öküz, otun ve suyun yanına geldi.",
  [V("جَاءَ", "jaa"), F("ثَوْرٌ", "thawr"), A("قَوِيٌّ", "qawi", "raf", ("ثَوْرٌ", "a bull", "öküz")), J("إِلَى", "الْعُشْبِ", "ushb", H("جَاءَ", "came")), T("الْمَاءِ.", "ma-water", "jarr", ("الْعُشْبِ", "the grass", "ot"))]),
 ("The bull ate and drank, then he bellowed.", "Öküz yedi, içti, sonra böğürdü.",
  [V("أَكَلَ", "akala"), F("الثَّوْرُ", "thawr"), V("شَرِبَ،", "shariba", BULL, pre="wa"), THUMMA(), V("صَاحَ.", "saha-shout", BULL)]),
 ("The lion heard the voice and was afraid.", "Aslan sesi duydu ve korktu.",
  [V("سَمِعَ", "samia"), F("الْأَسَدُ", "asad"), O("الصَّوْتَ،", "sawt"), V("خَافَ.", "khafa", LION, pre="fa")]),
 ("The lion said: What is this voice?", "Aslan dedi ki: Bu ses nedir?",
  [Q(), F("الْأَسَدُ:", "asad"), MA_Q(), D("khabar"), B("الصَّوْتُ؟", "sawt", "raf", ("هَذَا", "this", "bu"))]),
 ("Dimna said: The king is afraid, and I know a story!", "Dimne dedi ki: Kral korkuyor; ben ise bir hikâye biliyorum!",
  [Q(), DM("raf", "fail", full="دِمْنَةُ:"), M("الْمَلِكُ", "malik-king", note=MAQ()), K("خَائِفٌ،", "khaif"), P("أَنَا", "ana", DIM, pre="wa"), V("أَعْرِفُ", "arafa", DIM, k="u", hid="أَنَا", cl=KH_MUB_CL), O("قِصَّةً!", "qissa")]),
 ("Kalīla said: Do not go in, my brother!", "Kelîle dedi ki: Girme kardeşim!",
  [Q(), KL("raf", "fail", full="كَلِيلَةُ:"), NAHY(), V("تَدْخُلْ", "dakhala", DIM, k="uly", hid="أَنْتَ", cl=MAQUL), YA(), AKHI("!")]),
 ("But Dimna went in to the lion. And what did he say to him?", "Dimne ise aslanın yanına girdi. Peki ona ne dedi?",
  [V("دَخَلَ", "dakhala", pre="wa"), DM("raf", "fail"), J("عَلَى", "الْأَسَدِ.", "asad", H("دَخَلَ", "went in")), MADHA(pre="fa"), V("قَالَ", "qala", DIM), JP("لَهُ؟", "هُ", H("قَالَ", "said"), LION)]),
 ])
# ---------------------------------------------------------------------------------------------------------------- 2
FOX = ("الثَّعْلَبِ", "the fox", "tilki"); DRUM = ("الطَّبْلِ", "the drum", "davul")
EP["kalila-02-al-tabl"] = dict(
 title={"ar": "كَلِيلَةُ وَدِمْنَةُ (٢): الثَّعْلَبُ وَالطَّبْلُ", "en": "Kalīla and Dimna 2: The Fox and the Drum", "tr": "Kelîle ve Dimne 2: Tilki ile Davul"},
 sub={"ar": "صَوْتٌ كَبِيرٌ، وَبَطْنٌ خَالٍ!", "en": "A great voice and an empty belly", "tr": "Büyük bir ses, boş bir karın"},
 where=("ص ١٠٥–١٠٦ (صَفْحَةُ الشَّامِلَةِ ٩٧–٩٨)", "pp. 105–106 (Shamela pp. 97–98)", "s. 105–106 (Şâmile s. 97–98)"),
 changed=("the fox's last words are ours (in the book he says that perhaps the weakest things have the loudest voices); the lion sends Dimna in one line.",
          "tilkinin son sözü bizimdir (kitapta, en zayıf şeylerin belki de en gür sesliler olduğunu söyler); aslan Dimne'yi tek satırda gönderiyor."),
 new={"tabl-drum": NN("طَبْل", "ط ب ل", "a drum", "davul", level=1, plural="طُبُول")},
 S=[
 ("Dimna said to the lion: A fox went out to the forest.", "Dimne aslana dedi ki: Bir tilki ormana çıktı.",
  [Q(), DM("raf", "fail"), JF("li", "الْأَسَدِ:", "asad", H("قَالَ", "said")), V("خَرَجَ", "kharaja", cl=MAQUL), F("ثَعْلَبٌ", "thalab"), J("إِلَى", "الْغَابَةِ.", "ghaba-forest", H("خَرَجَ", "went out"))]),
 ("The fox was hungry.", "Tilki açtı.", [KANA("كَانَ", ism="after"), n_("الثَّعْلَبُ", "thalab", "ismk"), n_("جَائِعًا.", "jai", "khk")]),
 ("He heard a great voice and walked to the voice.", "Büyük bir ses duydu ve sese doğru yürüdü.",
  [V("سَمِعَ", "samia", FOX), O("صَوْتًا", "sawt"), A("كَبِيرًا،", "kabir", "nasb", ("صَوْتًا", "a voice", "ses")), V("مَشَى", "masha", FOX, pre="fa"), J("إِلَى", "الصَّوْتِ.", "sawt", H("مَشَى", "walked"))]),
 ("On a tree he saw a big drum.", "Bir ağacın üzerinde büyük bir davul gördü.",
  [V("رَأَى", "raa", FOX), J("عَلَى", "شَجَرَةٍ", "shajara", H("رَأَى", "saw")), O("طَبْلًا", "tabl-drum"), A("كَبِيرًا.", "kabir", "nasb", ("طَبْلًا", "a drum", "davul"))]),
 ("The wind struck the tree, the tree struck the drum, and the voice came out.", "Rüzgâr ağaca vurdu, ağaç davula vurdu ve ses çıktı.",
  [V("ضَرَبَتِ", "daraba"), F("الرِّيحُ", "rih"), O("الشَّجَرَةَ،", "shajara"), V("ضَرَبَتِ", "daraba", pre="fa"), F("الشَّجَرَةُ", "shajara"), O("الطَّبْلَ،", "tabl-drum"), V("خَرَجَ", "kharaja", pre="fa"), F("الصَّوْتُ.", "sawt")]),
 ("The fox said: In it is much meat!", "Tilki dedi ki: Bunun içinde çok et var!",
  [Q(), F("الثَّعْلَبُ:", "thalab"), JP("فِيهِ", "هِ", HKM, DRUM), ML("لَحْمٌ", "lahm", note=MAQ()), A("كَثِيرٌ!", "kathir", "raf", ("لَحْمٌ", "meat", "et"))]),
 ("The fox opened the drum and looked into it.", "Tilki davulu açtı ve içine baktı.",
  [V("فَتَحَ", "fataha"), F("الثَّعْلَبُ", "thalab"), O("الطَّبْلَ،", "tabl-drum"), V("نَظَرَ", "nazara", FOX, pre="wa"), JP("فِيهِ.", "هِ", H("نَظَرَ", "looked"), DRUM)]),
 ("He found nothing in it.", "İçinde hiçbir şey bulamadı.", [MN(), V("وَجَدَ", "wajada", FOX), JP("فِيهِ", "هِ", H("وَجَدَ", "found"), DRUM), O("شَيْئًا.", "shay")]),
 ("He said: A great voice and an empty belly!", "Dedi ki: Büyük bir ses, boş bir karın!",
  [Q(FOX), n_("صَوْتٌ", "sawt", "khmh", note=("، وَالتَّقْدِيرُ: هَذَا", " — «this is …»", " — takdîri: «bu»")), A("كَبِيرٌ،", "kabir", "raf", ("صَوْتٌ", "a voice", "ses")), T("بَطْنٌ", "batn", "raf", ("صَوْتٌ", "a voice", "ses")), A("خَالٍ!", "khali", "raf", ("بَطْنٌ", "a belly", "karın"), sign="manq")]),
 ("The lion laughed and said: Dimna, go to the voice!", "Aslan güldü ve dedi ki: Dimne, o sese git!",
  [V("ضَحِكَ", "dahika"), F("الْأَسَدُ", "asad"), Q(LION, pre="wa"), YA(), CALL("دِمْنَةُ،", "dimna-jackal"), V("اذْهَبْ", "dhahaba", "-", k="amr", cl=MAQUL), J("إِلَى", "الصَّوْتِ!", "sawt", H("اذْهَبْ", "go"))]),
 ])
# ---------------------------------------------------------------------------------------------------------------- 3
EP["kalila-03-al-thawr-al-sadiq"] = dict(
 title={"ar": "كَلِيلَةُ وَدِمْنَةُ (٣): صَدِيقُ الْمَلِكِ", "en": "Kalīla and Dimna 3: The King's Friend", "tr": "Kelîle ve Dimne 3: Kralın Dostu"},
 sub={"ar": "الْأَسَدُ وَالثَّوْرُ صَدِيقَانِ… وَدِمْنَةُ؟", "en": "The lion has a new friend — and Dimna?", "tr": "Aslanın yeni bir dostu var… ya Dimne?"},
 where=("ص ١٠٧–١٠٩ (صَفْحَةُ الشَّامِلَةِ ٩٩–١٠١)", "pp. 107–109 (Shamela pp. 99–101)", "s. 107–109 (Şâmile s. 99–101)"),
 changed=("the bull asks for a promise of safety in the book, and the lion asks him about his journey: both are left out.",
          "kitapta öküz önce can güvenliği sözü ister, aslan da ona yolculuğunu sorar: ikisi de anlatılmadı."),
 new={},
 S=[
 ("Dimna went to the voice and saw the bull.", "Dimne sese gitti ve öküzü gördü.",
  [V("ذَهَبَ", "dhahaba"), DM("raf", "fail"), J("إِلَى", "الصَّوْتِ،", "sawt", H("ذَهَبَ", "went")), V("رَأَى", "raa", DIM, pre="fa"), O("الثَّوْرَ.", "thawr")]),
 ("He returned to the lion and said: This is a bull; do not be afraid!", "Aslana döndü ve dedi ki: Bu bir öküz; korkma!",
  [V("رَجَعَ", "rajaa", DIM), J("إِلَى", "الْأَسَدِ،", "asad", H("رَجَعَ", "returned")), Q(DIM, pre="wa"), D("mubt", note=MAQ()), K("ثَوْرٌ،", "thawr"), NAHY(pre="fa"), V("تَخَفْ!", "khafa", LION, k="uly", hid="أَنْتَ")]),
 ("The bull came with Dimna to the lion.", "Öküz, Dimne'yle birlikte aslana geldi.",
  [V("جَاءَ", "jaa", pre="wa"), F("الثَّوْرُ", "thawr"), Z("مَعَ", "maa", H("جَاءَ", "came")), DM("jarr", "mi"), J("إِلَى", "الْأَسَدِ.", "asad", H("جَاءَ", "came"))]),
 ("The lion said to him: Sit with me; you are my friend.", "Aslan ona dedi ki: Yanıma otur; sen benim dostumsun.",
  [Q(), JP("لَهُ", "هُ", H("قَالَ", "said"), BULL), F("الْأَسَدُ:", "asad"), V("اجْلِسْ", "jalasa", "-", k="amr", cl=MAQUL), Z("مَعِي،", "maa", H("اجْلِسْ", "sit"), mudaf=False, enc="ي", ref=LION, sign="ya"), P("أَنْتَ", "anta", BULL), K("صَدِيقِي.", "sadiq-friend", enc="ي", ref=LION, sign="ya")]),
 ("The lion sat with the bull every day, and forgot Dimna.", "Aslan her gün öküzle oturdu ve Dimne'yi unuttu.",
  [V("جَلَسَ", "jalasa"), F("الْأَسَدُ", "asad"), Z("مَعَ", "maa", H("جَلَسَ", "sat")), I("الثَّوْرِ", "thawr"), Z("كُلَّ", "kull", H("جَلَسَ", "sat")), I("يَوْمٍ،", "yawm"), V("نَسِيَ", "nasiya", LION, pre="wa", k="m"), DM("nasb", "maful", full="دِمْنَةَ.")]),
 ("Dimna envied the bull.", "Dimne öküzü kıskandı.", [V("حَسَدَ", "hasada"), DM("raf", "fail"), O("الثَّوْرَ.", "thawr")]),
 ("He said to his brother: I brought the bull, and the bull took my place!", "Kardeşine dedi ki: Öküzü ben getirdim, öküz ise yerimi aldı!",
  [V("قَالَ", "qala", DIM, cl=QALA_W), JF("li", "أَخِيهِ:", "akh", H("قَالَ", "said"), sign="5", enc="هِ", ref=DIM), P("أَنَا", "ana", DIM, note=MAQ()), V("جِئْتُ", "jaa", "-", k="mtu", cl=KH_MUB_CL), JF("bi", "الثَّوْرِ،", "thawr", H("جِئْتُ", "came")), M("الثَّوْرُ", "thawr", pre="wa"), V("أَخَذَ", "akhadha", BULL, cl=KH_MUB_CL), O("مَكَانِي!", "makan", enc="ي", ref=DIM, sign="ya")]),
 ("Kalīla said: And what do you want?", "Kelîle dedi ki: Peki ne istiyorsun?",
  [Q(), KL("raf", "fail", full="كَلِيلَةُ:"), MADHA(pre="wa"), V("تُرِيدُ؟", "arada", DIM, k="u", hid="أَنْتَ")]),
 ("Dimna said: Hear the story of the crow and the snake!", "Dimne dedi ki: Karga ile yılanın hikâyesini dinle!",
  [Q(), DM("raf", "fail", full="دِمْنَةُ:"), V("اسْمَعْ", "samia", "-", k="amr", cl=MAQUL), O("قِصَّةَ", "qissa", mudaf=True), I("الْغُرَابِ", "ghurab"), T("الْحَيَّةِ!", "hayya-snake", "jarr", ("الْغُرَابِ", "the crow", "karga"))]),
 ])
# ---------------------------------------------------------------------------------------------------------------- 4
CROW = ("الْغُرَابِ", "the crow", "karga"); SNAKE = ("الْحَيَّةِ", "the snake", "yılan"); PPL = ("النَّاسِ", "the people", "insanlar")
EP["kalila-04-al-ghurab-wa-al-hayya"] = dict(
 title={"ar": "كَلِيلَةُ وَدِمْنَةُ (٤): الْغُرَابُ وَالْحَيَّةُ", "en": "Kalīla and Dimna 4: The Crow and the Snake", "tr": "Kelîle ve Dimne 4: Karga ile Yılan"},
 sub={"ar": "هِيَ قَوِيَّةٌ، وَأَنْتَ ذَكِيٌّ", "en": "She is strong — but you are clever", "tr": "O güçlü, ama sen akıllısın"},
 where=("ص ١١٢ وَ١١٥–١١٦ (صَفْحَةُ الشَّامِلَةِ ١٠٤ وَ١٠٧–١٠٨)", "pp. 112, 115–116 (Shamela pp. 104, 107–108)", "s. 112, 115–116 (Şâmile s. 104, 107–108)"),
 changed=("in the book the snake is a «black serpent» with a hole near the tree, and the crow takes the necklace from a roof where a woman is bathing; here he takes it from a house. The tale of the heron told inside this one is left out.",
          "kitapta yılan, ağacın yanında deliği olan «kara yılan»dır; karga gerdanlığı, bir kadının yıkandığı damdan alır; burada bir evden alıyor. Bu hikâyenin içinde anlatılan balıkçıl hikâyesi alınmadı."),
 new={},
 here={"iqd": ("a necklace", "gerdanlık, kolye"), "walad": ("child; (of a bird) young one", "çocuk; (kuşun) yavrusu")},
 S=[
 ("Dimna said: A crow lived in a tree.", "Dimne dedi ki: Bir karga bir ağaçta oturuyordu.",
  [Q(), DM("raf", "fail", full="دِمْنَةُ:"), V("سَكَنَ", "sakana", cl=MAQUL), F("غُرَابٌ", "ghurab"), J("فِي", "شَجَرَةٍ.", "shajara", H("سَكَنَ", "lived"))]),
 ("Under the tree was a black snake.", "Ağacın altında kara bir yılan vardı.",
  [Z("تَحْتَ", "tahta", HKM, pre="wa"), I("الشَّجَرَةِ", "shajara"), ML("حَيَّةٌ", "hayya-snake"), A("سَوْدَاءُ.", "aswad", "raf", ("حَيَّةٌ", "a snake", "yılan"), dipt="alif")]),
 ("The snake ate the crow's young, and the crow wept.", "Yılan karganın yavrularını yedi; karga ağladı.",
  [V("أَكَلَتِ", "akala"), F("الْحَيَّةُ", "hayya-snake"), O("أَوْلَادَ", "walad", mudaf=True), I("الْغُرَابِ،", "ghurab"), V("بَكَى", "baka", pre="fa", doer=None), F("الْغُرَابُ.", "ghurab")]),
 ("The crow said to his friend: I will kill the snake!", "Karga dostuna dedi ki: Yılanı öldüreceğim!",
  [Q(), F("الْغُرَابُ", "ghurab"), JF("li", "صَدِيقِهِ:", "sadiq-friend", H("قَالَ", "said"), enc="هِ", ref=CROW), P("أَنَا", "ana", CROW, note=MAQ()), V("أَقْتُلُ", "qatala", CROW, k="u", hid="أَنَا", cl=KH_MUB_CL), O("الْحَيَّةَ!", "hayya-snake")]),
 ("His friend said: She is strong, and you are clever.", "Dostu dedi ki: O güçlüdür, sen ise akıllısın.",
  [Q(), F("صَدِيقُهُ:", "sadiq-friend", enc="هُ", ref=CROW), P("هِيَ", "hiya", SNAKE, note=MAQ()), K("قَوِيَّةٌ،", "qawi"), P("أَنْتَ", "anta", CROW, pre="wa"), K("ذَكِيٌّ.", "dhaki")]),
 ("The crow flew to a house and took a necklace from it.", "Karga bir eve uçtu ve oradan bir gerdanlık aldı.",
  [V("طَارَ", "tara"), F("الْغُرَابُ", "ghurab"), J("إِلَى", "بَيْتٍ،", "bayt", H("طَارَ", "flew")), V("أَخَذَ", "akhadha", CROW, pre="wa"), JP("مِنْهُ", "هُ", H("أَخَذَ", "took"), ("الْبَيْتِ", "the house", "ev")), O("عِقْدًا.", "iqd")]),
 ("The people saw the necklace and went out behind the crow.", "İnsanlar gerdanlığı gördüler ve karganın arkasından çıktılar.",
  [V("رَأَى", "raa", doer=None), F("النَّاسُ", "nas"), O("الْعِقْدَ،", "iqd"), V("خَرَجُوا", "kharaja", "-", pre="fa"), Z("وَرَاءَ", "waraa", H("خَرَجُوا", "went out")), I("الْغُرَابِ.", "ghurab")]),
 ("The crow threw the necklace beside the snake.", "Karga gerdanlığı yılanın yanına attı.",
  [V("رَمَى", "rama", doer=None), F("الْغُرَابُ", "ghurab"), O("الْعِقْدَ", "iqd"), Z("عِنْدَ", "inda", H("رَمَى", "threw")), I("الْحَيَّةِ.", "hayya-snake")]),
 ("The people took the necklace and killed the snake.", "İnsanlar gerdanlığı aldılar ve yılanı öldürdüler.",
  [V("أَخَذَ", "akhadha"), F("النَّاسُ", "nas"), O("الْعِقْدَ،", "iqd"), V("قَتَلُوا", "qatala", "-", pre="wa"), O("الْحَيَّةَ.", "hayya-snake")]),
 ("Kalīla said: The bull is strong and wise.", "Kelîle dedi ki: Öküz hem güçlü hem akıllıdır.",
  [Q(), KL("raf", "fail", full="كَلِيلَةُ:"), M("الثَّوْرُ", "thawr", note=MAQ()), K("قَوِيٌّ", "qawi"), T("عَاقِلٌ.", "aqil", "raf", ("قَوِيٌّ", "strong", "güçlü"))]),
 ("Dimna laughed and went to the lion.", "Dimne güldü ve aslana gitti.",
  [V("ضَحِكَ", "dahika"), DM("raf", "fail", full="دِمْنَةُ،"), V("ذَهَبَ", "dhahaba", DIM, pre="wa"), J("إِلَى", "الْأَسَدِ.", "asad", H("ذَهَبَ", "went"))]),
 ])
# ---------------------------------------------------------------------------------------------------------------- 5
HUNT = ("الصَّيَّادَيْنِ", "the two fishermen", "iki balıkçı"); F1 = ("الْأُولَى", "the first", "birinci"); F2 = ("الثَّانِيَةِ", "the second", "ikinci"); F3 = ("الثَّالِثَةِ", "the third", "üçüncü")
EP["kalila-05-al-samakat-al-thalath"] = dict(
 title={"ar": "كَلِيلَةُ وَدِمْنَةُ (٥): السَّمَكَاتُ الثَّلَاثُ", "en": "Kalīla and Dimna 5: The Three Fish", "tr": "Kelîle ve Dimne 5: Üç Balık"},
 sub={"ar": "مَنْ تَخْرُجُ قَبْلَ الشَّبَكَةِ؟", "en": "Which of them leaves before the net?", "tr": "Hangisi ağdan önce çıkar?"},
 where=("ص ١٢٠–١٢١ (صَفْحَةُ الشَّامِلَةِ ١١٢–١١٣)", "pp. 120–121 (Shamela pp. 112–113)", "s. 120–121 (Şâmile s. 112–113)"),
 changed=("the book calls the fish «clever», «cleverer» and «helpless»; here they are the first, the second and the third. The second fish's thoughts are left out.",
          "kitap balıklara «akıllı», «daha akıllı» ve «âciz» der; burada birinci, ikinci ve üçüncüdürler. İkinci balığın düşünceleri anlatılmadı."),
 new={},
 here={"sayyad": ("a hunter, a fisherman", "avcı, balıkçı"), "nama": ("to sleep, to lie", "uyumak, yatmak")},
 S=[
 ("Dimna said: O king, the bull is your enemy!", "Dimne dedi ki: Ey kral, öküz senin düşmanındır!",
  [Q(), DM("raf", "fail", full="دِمْنَةُ:"), AYYUHA(), AYY_NAAT("الْمَلِكُ", "malik-king", "،"), M("الثَّوْرُ", "thawr", note=MAQ()), K("عَدُوُّكَ!", "aduww", enc="كَ", ref=LION)]),
 ("Hear the story of the fish: three fish lived in a water.", "Balıkların hikâyesini dinle: Bir suda üç balık yaşıyordu.",
  [V("اسْمَعْ", "samia", "-", k="amr"), O("قِصَّةَ", "qissa", mudaf=True), I("السَّمَكَاتِ:", "samaka"), V("سَكَنَتْ", "sakana"), F("ثَلَاثُ", "thalath", mudaf=True), I("سَمَكَاتٍ", "samaka"), J("فِي", "مَاءٍ.", "ma-water", H("سَكَنَتْ", "lived"))]),
 ("Two fishermen passed and said: We will come back with the net.", "İki balıkçı geçti ve dedi ki: Ağla geri döneceğiz.",
  [V("مَرَّ", "marra"), F("صَيَّادَانِ،", "sayyad", sign="du"), V("قَالَا:", "qala", "-", k="mA", pre="wa", cl=QALA_W), V("نَرْجِعُ", "rajaa", HUNT, k="u", hid="نَحْنُ"), JF("bi", "الشَّبَكَةِ.", "shabaka", H("نَرْجِعُ", "come back"))]),
 ("The first heard and went out to the river.", "Birincisi duydu ve nehre çıktı.",
  [V("سَمِعَتِ", "samia"), F("الْأُولَى،", "ula-first", sign="maq"), V("خَرَجَتْ", "kharaja", F1, pre="fa"), J("إِلَى", "النَّهْرِ.", "nahr", H("خَرَجَتْ", "went out"))]),
 ("The second saw the net, and lay on the water like the dead.", "İkincisi ağı gördü ve suyun üzerinde ölü gibi yattı.",
  [V("رَأَتِ", "raa"), F("الثَّانِيَةُ", "thani"), O("الشَّبَكَةَ،", "shabaka"),
   V("نَامَتْ", "nama", F2, pre="fa"), J("عَلَى", "الْمَاءِ", "ma-water", H("نَامَتْ", "lay")), JF("ka", "الْمَيِّتَةِ.", "mayyit", ("بِمَحْذُوفٍ حَالٍ", "an omitted ḥāl", "mahzûf hâle"))]),
 ("The two fishermen put her on the ground, and she went back to the river.", "İki balıkçı onu yere koydu; o da nehre geri döndü.",
  [V("وَضَعَهَا", "wadaa", enc="هَا", encref=F2), F("الصَّيَّادَانِ", "sayyad", sign="du"), J("عَلَى", "الْأَرْضِ،", "ard", H("وَضَعَ", "put")), V("رَجَعَتْ", "rajaa", F2, pre="fa"), J("إِلَى", "النَّهْرِ.", "nahr", H("رَجَعَتْ", "went back"))]),
 ("The third went and came back, went and came back.", "Üçüncüsü gitti geldi, gitti geldi.",
  [M("الثَّالِثَةُ", "thalith", pre="wa"), V("ذَهَبَتْ", "dhahaba", F3, cl=KH_MUB_CL), V("رَجَعَتْ،", "rajaa", F3, pre="wa"), V("ذَهَبَتْ", "dhahaba", F3, pre="wa"), V("رَجَعَتْ.", "rajaa", F3, pre="wa")]),
 ("So the two fishermen took her.", "Bunun üzerine iki balıkçı onu aldı.", [V("أَخَذَهَا", "akhadha", enc="هَا", encref=F3, pre="fa"), F("الصَّيَّادَانِ.", "sayyad", sign="du")]),
 ("The lion said: I understood. The bull is my friend!", "Aslan dedi ki: Anladım. Öküz benim dostumdur!",
  [Q(), F("الْأَسَدُ:", "asad"), V("فَهِمْتُ.", "fahima", "-", k="mtu", cl=MAQUL), M("الثَّوْرُ", "thawr"), K("صَدِيقِي!", "sadiq-friend", enc="ي", ref=LION, sign="ya")]),
 ("So Dimna went out and went to the bull.", "Bunun üzerine Dimne çıktı ve öküze gitti.",
  [V("خَرَجَ", "kharaja", pre="fa"), DM("raf", "fail", full="دِمْنَةُ،"), V("ذَهَبَ", "dhahaba", DIM, pre="wa"), J("إِلَى", "الثَّوْرِ.", "thawr", H("ذَهَبَ", "went"))]),
 ])
# ---------------------------------------------------------------------------------------------------------------- 6
DUCK = ("الْبَطَّةِ", "the duck", "ördek"); BAT = {"batta": NN("بَطَّة", "ب ط ط", "a duck", "ördek", level=1)}
EP["kalila-06-al-batta-wa-al-najm"] = dict(
 title={"ar": "كَلِيلَةُ وَدِمْنَةُ (٦): الْبَطَّةُ وَالنَّجْمُ", "en": "Kalīla and Dimna 6: The Duck and the Star", "tr": "Kelîle ve Dimne 6: Ördek ile Yıldız"},
 sub={"ar": "هَذِهِ سَمَكَةٌ… هَذَا نَجْمٌ!", "en": "A star is a fish, and a fish is a star", "tr": "Yıldız balık, balık yıldız oldu"},
 where=("ص ١٢٨–١٢٩ (صَفْحَةُ الشَّامِلَةِ ١٢٠–١٢١)", "pp. 128–129 (Shamela pp. 120–121)", "s. 128–129 (Şâmile s. 120–121)"),
 changed=("in the book the bull thinks this tale to himself; here he tells it to Dimna, who then tells him to watch the lion's face.",
          "kitapta öküz bu misali kendi kendine düşünür; burada Dimne'ye anlatıyor, Dimne de ona aslanın yüzüne bakmasını söylüyor."),
 new=dict(BAT),
 here={"akl": ("eating", "yeme, yemek")},
 S=[
 ("Dimna said to the bull: The lion wants to eat you!", "Dimne öküze dedi ki: Aslan seni yemek istiyor!",
  [Q(), DM("raf", "fail"), JF("li", "الثَّوْرِ:", "thawr", H("قَالَ", "said")), M("الْأَسَدُ", "asad", note=MAQ()), V("يُرِيدُ", "arada", LION, k="u", cl=KH_MUB_CL), O("أَكْلَكَ!", "akl", enc="كَ", ref=BULL)]),
 ("The bull said: Why? He is my friend! He heard a lie, and he is like the duck.", "Öküz dedi ki: Niçin? O benim dostum! Bir yalan duydu; şimdi o, ördek gibidir.",
  [Q(), F("الثَّوْرُ:", "thawr"), LIMADHA("؟"), P("هُوَ", "huwa", LION), K("صَدِيقِي!", "sadiq-friend", enc="ي", ref=BULL, sign="ya"), V("سَمِعَ", "samia", LION), O("كَذِبًا،", "kadhib"), P("هُوَ", "huwa", LION, pre="fa"), JF("ka", "الْبَطَّةِ.", "batta", HK)]),
 ("A duck saw a star's light in the water.", "Bir ördek suda bir yıldızın ışığını gördü.",
  [V("رَأَتْ", "raa"), F("بَطَّةٌ", "batta"), J("فِي", "الْمَاءِ", "ma-water", H("رَأَتْ", "saw")), O("نُورَ", "nur", mudaf=True), I("نَجْمٍ.", "najm")]),
 ("The duck said: This is a fish!", "Ördek dedi ki: Bu bir balık!", [Q(fem=2), F("الْبَطَّةُ:", "batta"), D("mubt", fem=True, note=MAQ()), K("سَمَكَةٌ!", "samaka")]),
 ("She sought the fish in the water, and found nothing.", "Balığı suda aradı ve hiçbir şey bulamadı.",
  [V("طَلَبَتِ", "talaba", DUCK), O("السَّمَكَةَ", "samaka"), J("فِي", "الْمَاءِ،", "ma-water", H("طَلَبَتْ", "sought")), MN(pre="wa"), V("وَجَدَتْ", "wajada", DUCK), O("شَيْئًا.", "shay")]),
 ("She sought it a second time, and found nothing.", "Onu ikinci bir kez aradı, yine hiçbir şey bulamadı.",
  [V("طَلَبَتْهَا", "talaba", DUCK, enc="هَا", encref=("السَّمَكَةِ", "the fish", "balık")), n_("مَرَّةً", "marra-once", "nmm"), A("ثَانِيَةً،", "thani", "nasb", ("مَرَّةً", "a time", "kez")), MN(pre="wa"), V("وَجَدَتْ", "wajada", DUCK), O("شَيْئًا.", "shay")]),
 ("In the morning she saw a fish, a big one.", "Sabahleyin bir balık gördü, büyük bir balık.",
  [J("فِي", "الصَّبَاحِ", "sabah", H("رَأَتْ", "saw"), pre="wa"), V("رَأَتْ", "raa", DUCK), O("سَمَكَةً", "samaka"), A("كَبِيرَةً.", "kabir", "nasb", ("سَمَكَةً", "a fish", "balık"))]),
 ("The duck said: This is a star! And she left the fish.", "Ördek dedi ki: Bu bir yıldız! Ve balığı bıraktı.",
  [Q(fem=2), F("الْبَطَّةُ:", "batta"), D("mubt", note=MAQ()), K("نَجْمٌ!", "najm"), V("تَرَكَتِ", "taraka", DUCK, pre="wa"), O("السَّمَكَةَ.", "samaka")]),
 ("Dimna said: Look at the lion's face tomorrow!", "Dimne dedi ki: Yarın aslanın yüzüne bak!",
  [Q(), DM("raf", "fail", full="دِمْنَةُ:"), V("انْظُرْ", "nazara", "-", k="amr", cl=MAQUL), J("إِلَى", "وَجْهِ", "wajh", H("انْظُرْ", "look"), mudaf=True), I("الْأَسَدِ", "asad"), Z("غَدًا!", "ghadan", H("انْظُرْ", "look"), mudaf=False)]),
 ])
# ---------------------------------------------------------------------------------------------------------------- 7
TORT = ("السُّلَحْفَاةِ", "the tortoise", "kaplumbağa"); DD = ("الْبَطَّتَيْنِ", "the two ducks", "iki ördek")
EP["kalila-07-al-sulahfah"] = dict(
 title={"ar": "كَلِيلَةُ وَدِمْنَةُ (٧): السُّلَحْفَاةُ وَالْبَطَّتَانِ", "en": "Kalīla and Dimna 7: The Tortoise and the Two Ducks", "tr": "Kelîle ve Dimne 7: Kaplumbağa ile İki Ördek"},
 sub={"ar": "لَا تَفْتَحِي فَمَكِ!", "en": "Do not open your mouth!", "tr": "Ağzını açma!"},
 where=("ص ١٤٠–١٤١ (صَفْحَةُ الشَّامِلَةِ ١٣٢–١٣٣)", "pp. 140–141 (Shamela pp. 132–133)", "s. 140–141 (Şâmile s. 132–133)"),
 changed=("in the book a bird tells this tale to her mate; here Kalīla tells it to his brother. The tortoise's curse on the people is left out.",
          "kitapta bu hikâyeyi bir kuş eşine anlatır; burada Kelîle kardeşine anlatıyor. Kaplumbağanın insanlara bedduası alınmadı."),
 new={"sulahfah": NN("سُلَحْفَاة", "س ل ح ف", "a tortoise, a turtle", "kaplumbağa", level=1, plural="سَلَاحِف")},
 here={"ud": ("a stick, a piece of wood", "çubuk, değnek")},
 S=[
 ("Kalīla said: My brother, a tortoise lived with two ducks by a water.", "Kelîle dedi ki: Kardeşim, bir kaplumbağa iki ördekle bir suyun yanında yaşıyordu.",
  [Q(), KL("raf", "fail", full="كَلِيلَةُ:"), YA(), AKHI("،"), V("سَكَنَتْ", "sakana"), F("سُلَحْفَاةٌ", "sulahfah"), Z("مَعَ", "maa", H("سَكَنَتْ", "lived")), I("بَطَّتَيْنِ", "batta", sign="du"), Z("عِنْدَ", "inda", H("سَكَنَتْ", "lived")), I("مَاءٍ.", "ma-water")]),
 ("The water went away, and the two ducks said: We will go to a far water.", "Su çekildi; iki ördek dedi ki: Uzak bir suya gideceğiz.",
  [V("ذَهَبَ", "dhahaba"), F("الْمَاءُ،", "ma-water"), Q(fem=2, pre="fa"), F("الْبَطَّتَانِ:", "batta", sign="du"), V("نَذْهَبُ", "dhahaba", DD, k="u", hid="نَحْنُ"), J("إِلَى", "مَاءٍ", "ma-water", H("نَذْهَبُ", "go")), A("بَعِيدٍ.", "baid", "jarr", ("مَاءٍ", "a water", "su"))]),
 ("The tortoise said: And I?", "Kaplumbağa dedi ki: Ya ben?",
  [Q(fem=2), F("السُّلَحْفَاةُ:", "sulahfah"), P("أَنَا؟", "ana", TORT, pre="wa", note=("، وَخَبَرُهُ مَحْذُوفٌ", "; its khabar is left out («and I — what shall I do?»)", "; haberi mahzûf («ya ben ne yapayım?»)"))]),
 ("They said: Take this stick with your mouth, and do not open your mouth!", "Dediler ki: Bu çubuğu ağzınla tut ve ağzını açma!",
  [tok("قَالَتَا", "qala", "verb", ["hollow-verbs"], VK["mAt"][0].replace("الْفَتْحِ الْمُقَدَّرِ عَلَى الْأَلِفِ الْمَحْذُوفَةِ لِالْتِقَاءِ السَّاكِنَيْنِ", "الْفَتْحِ") + QALA_W[0] + ".", "A past verb built on fatḥa; the ta marks the feminine, moved because of the alif after it; the alif of the two is its doer, in the seat of raf'" + QALA_W[1] + ".",
       "Fetha üzere mebnî mâzî; tâ te'nîs tâsı, elif sebebiyle harekelendi; tesniye elifi fâildir, mahallen merfû" + QALA_W[2] + ".", punct=":"),
   V("خُذِي", "akhadha", "-", k="amry", cl=MAQUL), D("maful"), B("الْعُودَ", "ud", "nasb", ("هَذَا", "this", "bu")), JF("bi", "فَمِكِ،", "fam", H("خُذِي", "take"), enc="كِ", ref=TORT), NAHY(pre="wa"), V("تَفْتَحِي", "fataha", "-", k="unhy", g=["afal-khamsa"]), O("فَمَكِ!", "fam", enc="كِ", ref=TORT)]),
 ("The two ducks flew with the stick, and with the tortoise.", "İki ördek çubukla ve kaplumbağayla uçtu.",
  [V("طَارَتِ", "tara", pre="wa"), F("الْبَطَّتَانِ", "batta", sign="du"), JF("bi", "الْعُودِ", "ud", H("طَارَتْ", "flew")), T("السُّلَحْفَاةِ.", "sulahfah", "jarr", ("الْعُودِ", "the stick", "çubuk"))]),
 ("The people saw the tortoise in the sky and said: This is a wonder!", "İnsanlar kaplumbağayı gökte gördüler ve dediler ki: Bu şaşılacak bir şey!",
  [V("رَأَى", "raa", doer=None), F("النَّاسُ", "nas"), O("السُّلَحْفَاةَ", "sulahfah"), J("فِي", "السَّمَاءِ،", "sama", H("رَأَى", "saw")), QALU(PPL, pre=("fa",)), D("mubt", note=MAQ()), K("عَجَبٌ!", "ajab")]),
 ("The tortoise opened her mouth to speak.", "Kaplumbağa konuşmak için ağzını açtı.",
  [V("فَتَحَتِ", "fataha", pre="fa"), F("السُّلَحْفَاةُ", "sulahfah"), O("فَمَهَا", "fam", enc="هَا", ref=TORT), JF("li", "الْكَلَامِ.", "kalam", H("فَتَحَتْ", "opened"))]),
 ("She fell to the ground and died.", "Yere düştü ve öldü.",
  [V("سَقَطَتْ", "saqata", TORT, pre="fa"), J("عَلَى", "الْأَرْضِ،", "ard", H("سَقَطَتْ", "fell")), V("مَاتَتْ.", "mata-die", TORT, pre="wa")]),
 ("Dimna laughed and did not hear the advice.", "Dimne güldü ve öğüdü dinlemedi.",
  [V("ضَحِكَ", "dahika"), DM("raf", "fail", full="دِمْنَةُ،"), MN(pre="wa"), V("سَمِعَ", "samia", DIM), O("النَّصِيحَةَ.", "nasiha")]),
 ("And in the morning the bull went to the lion.", "Sabahleyin öküz aslana gitti.",
  [J("فِي", "الصَّبَاحِ", "sabah", H("ذَهَبَ", "went"), pre="wa"), V("ذَهَبَ", "dhahaba"), F("الثَّوْرُ", "thawr"), J("إِلَى", "الْأَسَدِ.", "asad", H("ذَهَبَ", "went"))]),
 ])
# ---------------------------------------------------------------------------------------------------------------- 8
EP["kalila-08-al-asad-wa-al-thawr"] = dict(
 title={"ar": "كَلِيلَةُ وَدِمْنَةُ (٨): الْأَسَدُ وَالثَّوْرُ", "en": "Kalīla and Dimna 8: The Lion and the Bull", "tr": "Kelîle ve Dimne 8: Aslan ile Öküz"},
 sub={"ar": "مَا سَأَلَ الْأَسَدُ، وَمَا سَأَلَ الثَّوْرُ", "en": "Neither of them asked", "tr": "İkisi de sormadı"},
 where=("ص ١٤٣–١٤٤ وَ١٥٢–١٥٣ (صَفْحَةُ الشَّامِلَةِ ١٣٥–١٣٦ وَ١٤٤–١٤٥)", "pp. 143–144, 152–153 (Shamela pp. 135–136, 144–145)", "s. 143–144, 152–153 (Şâmile s. 135–136, 144–145)"),
 changed=("the fight is told in one line; «neither of them asked» is our wording of what the book shows: each saw the other's face and believed Dimna.",
          "dövüş tek satırda anlatıldı; «ikisi de sormadı» bizim sözümüzdür: kitapta her biri ötekinin yüzünü görür ve Dimne'ye inanır."),
 new={},
 here={"nafs": ("self (فِي نَفْسِهِ: to himself)", "kendi, nefis (فِي نَفْسِهِ: içinden)"), "akl": ("eating", "yeme, yemek"), "amal-work": ("a deed, work", "iş, amel")},
 S=[
 ("The bull went in to the lion.", "Öküz aslanın yanına girdi.", [V("دَخَلَ", "dakhala"), F("الثَّوْرُ", "thawr"), J("عَلَى", "الْأَسَدِ.", "asad", H("دَخَلَ", "went in"))]),
 ("The lion looked at the bull's face, and the bull looked at the lion's face.", "Aslan öküzün yüzüne baktı, öküz de aslanın yüzüne baktı.",
  [V("نَظَرَ", "nazara"), F("الْأَسَدُ", "asad"), J("إِلَى", "وَجْهِ", "wajh", H("نَظَرَ", "looked"), mudaf=True), I("الثَّوْرِ،", "thawr"), V("نَظَرَ", "nazara", pre="wa"), F("الثَّوْرُ", "thawr"), J("إِلَى", "وَجْهِ", "wajh", H("نَظَرَ", "looked"), mudaf=True), I("الْأَسَدِ.", "asad")]),
 ("The lion said to himself: The bull is my enemy!", "Aslan içinden dedi ki: Öküz benim düşmanım!",
  [Q(), F("الْأَسَدُ", "asad"), J("فِي", "نَفْسِهِ:", "nafs", H("قَالَ", "said"), enc="هِ", ref=LION), M("الثَّوْرُ", "thawr", note=MAQ()), K("عَدُوِّي!", "aduww", enc="ي", ref=LION, sign="ya")]),
 ("The bull said to himself: The lion wants to eat me!", "Öküz içinden dedi ki: Aslan beni yemek istiyor!",
  [Q(pre="wa"), F("الثَّوْرُ", "thawr"), J("فِي", "نَفْسِهِ:", "nafs", H("قَالَ", "said"), enc="هِ", ref=BULL), M("الْأَسَدُ", "asad", note=MAQ()), V("يُرِيدُ", "arada", LION, k="u", cl=KH_MUB_CL), O("أَكْلِي!", "akl", enc="ي", ref=BULL, sign="ya")]),
 ("The lion did not ask, and the bull did not ask.", "Aslan sormadı, öküz de sormadı.",
  [MN(), V("سَأَلَ", "saala"), F("الْأَسَدُ،", "asad"), MN(pre="wa"), V("سَأَلَ", "saala"), F("الثَّوْرُ.", "thawr")]),
 ("The lion became angry and struck the bull, and the bull died.", "Aslan öfkelendi ve öküze vurdu; öküz öldü.",
  [V("غَضِبَ", "ghadiba"), F("الْأَسَدُ،", "asad"), V("ضَرَبَ", "daraba", LION, pre="wa"), O("الثَّوْرَ،", "thawr"), V("مَاتَ", "mata-die", pre="fa"), F("الثَّوْرُ.", "thawr")]),
 ("The lion sat, sad, and said: My friend is dead!", "Aslan üzgün üzgün oturdu ve dedi ki: Dostum öldü!",
  [V("جَلَسَ", "jalasa"), F("الْأَسَدُ", "asad"), n_("حَزِينًا،", "hazin", "hal"), Q(LION, pre="wa"), V("مَاتَ", "mata-die", cl=MAQUL), F("صَدِيقِي!", "sadiq-friend", enc="ي", ref=LION, sign="ya")]),
 ("Kalīla said: Dimna, this is your work!", "Kelîle dedi ki: Dimne, bu senin işin!",
  [Q(), KL("raf", "fail", full="كَلِيلَةُ:"), YA(), CALL("دِمْنَةُ،", "dimna-jackal"), D("mubt"), K("عَمَلُكَ!", "amal-work", enc="كَ", ref=DIM)]),
 ("And the lion does not know.", "Aslan ise bilmiyor.",
  [M("الْأَسَدُ", "asad", pre="wa"), LA_NAFIYA(), V("يَعْرِفُ.", "arafa", LION, k="u", cl=KH_MUB_CL)]),
 ])
# ---------------------------------------------------------------------------------------------------------------- 9
APES = ("الْقُرُودِ", "the monkeys", "maymunlar"); FLY = ("الْيَرَاعَةِ", "the firefly", "ateş böceği"); BIRD = ("الطَّائِرِ", "the bird", "kuş")
EP["kalila-09-al-qurud-wa-al-nur"] = dict(
 title={"ar": "كَلِيلَةُ وَدِمْنَةُ (٩): الْقُرُودُ وَالنُّورُ", "en": "Kalīla and Dimna 9: The Monkeys and the Light", "tr": "Kelîle ve Dimne 9: Maymunlar ile Işık"},
 sub={"ar": "هَذِهِ لَيْسَتْ نَارًا!", "en": "This is not a fire!", "tr": "Bu ateş değil!"},
 where=("ص ١٤٦ وَ١٥٤–١٥٥ (صَفْحَةُ الشَّامِلَةِ ١٣٨ وَ١٤٦–١٤٧)", "pp. 146, 154–155 (Shamela pp. 138, 146–147)", "s. 146, 154–155 (Şâmile s. 138, 146–147)"),
 changed=("the man who warns the bird not to teach the monkeys is left out; the leopard at the door is the book's own (the next chapter), brought here to end the episode.",
          "kuşa maymunları uyarmamasını söyleyen adam anlatılmadı; kapıdaki pars kitabındır (sonraki bâb), bölümü bitirmek için buraya alındı."),
 new={"yaraa-firefly": NN("يَرَاعَة", "ي ر ع", "a firefly, a glow-worm", "ateş böceği", level=2, plural="يَرَاع"), "namir-leopard": NN("نَمِر", "ن م ر", "a leopard", "pars, kaplan", level=1, plural="نُمُور")},
 S=[
 ("Kalīla said: You are like the monkeys, Dimna!", "Kelîle dedi ki: Sen maymunlar gibisin Dimne!",
  [Q(), KL("raf", "fail", full="كَلِيلَةُ:"), P("أَنْتَ", "anta", DIM, note=MAQ()), JF("ka", "الْقُرُودِ", "qird", HK), YA(), CALL("دِمْنَةُ!", "dimna-jackal")]),
 ("The monkeys sought a fire on a cold night.", "Maymunlar soğuk bir gecede ateş aradı.",
  [V("طَلَبَ", "talaba"), F("الْقُرُودُ", "qird"), O("نَارًا", "nar"), J("فِي", "لَيْلَةٍ", "layla", H("طَلَبَ", "sought")), A("بَارِدَةٍ.", "barid", "jarr", ("لَيْلَةٍ", "a night", "gece"))]),
 ("They saw a firefly, and it had a light.", "Bir ateş böceği gördüler; onun bir ışığı vardı.",
  [tok("رَأَوْا", "raa", "verb", ["naqis-verbs", "mahmuz-verbs", "thulathi-mujarrad-babs"], VK["mwa"][0] + "، يَعُودُ عَلَى الْقُرُودِ.", VK["mwa"][1] + " (the monkeys).", VK["mwa"][2] + " (maymunlar)."), O("يَرَاعَةً،", "yaraa-firefly"), JP("لَهَا", "هَا", HKM, FLY, pre="wa"), ML("نُورٌ.", "nur")]),
 ("They said: This is a fire!", "Dediler ki: Bu bir ateş!", [QALU(APES), D("mubt", fem=True, note=MAQ()), K("نَارٌ!", "nar")]),
 ("They put wood on it and blew into it.", "Üzerine odun koydular ve üflediler.",
  [V("وَضَعُوا", "wadaa", "-"), JP("عَلَيْهَا", "هَا", H("وَضَعُوا", "put"), FLY), O("الْحَطَبَ،", "hatab"), V("نَفَخُوا", "nafakha", "-", pre="wa"), JP("فِيهَا.", "هَا", H("نَفَخُوا", "blew"), FLY)]),
 ("A bird said to them: This is not a fire!", "Bir kuş onlara dedi ki: Bu ateş değil!",
  [Q(), JP("لَهُمْ", "هُمْ", H("قَالَ", "said"), APES), F("طَائِرٌ:", "tair"), D("mubt", fem=True, note=MAQ()),
   tok("لَيْسَتْ", "laysa", "verb", ["kana-wa-akhawatuha"], "فِعْلٌ مَاضٍ نَاقِصٌ جَامِدٌ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالتَّاءُ تَاءُ التَّأْنِيثِ السَّاكِنَةُ، وَاسْمُهُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هِيَ" + KH_MUB_CL[0] + ".",
       "«is not» — a frozen incomplete past verb, built on fatḥa; the ta marks the feminine; its noun is the hidden «she»" + KH_MUB_CL[1] + ".", "«değildir» — câmid nâkıs mâzî, fetha üzere mebnî; tâ te'nîs tâsıdır; ismi gizli «hiye»" + KH_MUB_CL[2] + "."),
   tok("نَارًا", "nar", "noun", ["kana-wa-akhawatuha"], "خَبَرُ لَيْسَ مَنْصُوبٌ بِالْفَتْحَةِ.", "The predicate of لَيْسَ, in nasb.", "Leyse'nin haberi, mansûb.", punct="!")]),
 ("They did not hear the advice, and they blew a second time.", "Öğüdü dinlemediler ve ikinci bir kez üflediler.",
  [MN(), V("سَمِعُوا", "samia", "-"), O("النَّصِيحَةَ،", "nasiha"), V("نَفَخُوا", "nafakha", "-", pre="wa"), n_("مَرَّةً", "marra-once", "nmm"), A("ثَانِيَةً.", "thani", "nasb", ("مَرَّةً", "a time", "kez"))]),
 ("The bird came down to them; a monkey struck him, and he died.", "Kuş yanlarına indi; bir maymun ona vurdu ve kuş öldü.",
  [V("نَزَلَ", "nazala"), F("الطَّائِرُ", "tair"), JP("إِلَيْهِمْ،", "هِمْ", H("نَزَلَ", "came down"), APES), V("ضَرَبَهُ", "daraba", enc="هُ", encref=BIRD, pre="fa"), F("قِرْدٌ،", "qird"), V("مَاتَ.", "mata-die", BIRD, pre="fa")]),
 ("Kalīla wept, and Dimna laughed.", "Kelîle ağladı, Dimne ise güldü.",
  [V("بَكَى", "baka", doer=None), KL("raf", "fail", full="كَلِيلَةُ،"), V("ضَحِكَ", "dahika", pre="wa"), DM("raf", "fail", full="دِمْنَةُ.")]),
 ("And at the door was a leopard; he heard everything!", "Kapıda ise bir pars vardı; her şeyi duydu!",
  [Z("عِنْدَ", "inda", HKM, pre="wa"), I("الْبَابِ", "bab"), ML("نَمِرٌ،", "namir-leopard"), V("سَمِعَ", "samia", ("النَّمِرِ", "the leopard", "pars"), cl=NAAT_RAF), O("كُلَّ", "kull", mudaf=True), I("شَيْءٍ!", "shay")]),
 ])
# ---------------------------------------------------------------------------------------------------------------- 10
LEO = ("النَّمِرِ", "the leopard", "pars"); MOTH = ("أُمِّ الْأَسَدِ", "the lion's mother", "aslanın annesi")
EP["kalila-10-al-haqq"] = dict(
 title={"ar": "كَلِيلَةُ وَدِمْنَةُ (١٠): الْحَقُّ", "en": "Kalīla and Dimna 10: The Truth", "tr": "Kelîle ve Dimne 10: Hakikat"},
 sub={"ar": "عَرَفَ الْأَسَدُ الْحَقَّ", "en": "The lion learns the truth", "tr": "Aslan hakikati öğreniyor"},
 where=("ص ١٥٥–١٥٦ وَ١٦١ وَ١٧٤–١٧٦ (صَفْحَةُ الشَّامِلَةِ ١٤٧–١٤٨ وَ١٥٣ وَ١٦٦–١٦٨)", "pp. 155–156, 161, 174–176 (Shamela pp. 147–148, 153, 166–168)", "s. 155–156, 161, 174–176 (Şâmile s. 147–148, 153, 166–168)"),
 changed=("the trial before the judge and its speeches are left out; in the book Dimna is put to death in the prison — here it is only said that he died there. Kalīla's words in the prison are shortened.",
          "kadı önündeki yargılama ve konuşmalar anlatılmadı; kitapta Dimne zindanda öldürülür — burada yalnız orada öldüğü söylendi. Kelîle'nin zindandaki sözleri kısaltıldı."),
 new={},
 S=[
 ("The leopard went to the lion's mother.", "Pars, aslanın annesine gitti.",
  [V("ذَهَبَ", "dhahaba"), F("النَّمِرُ", "namir-leopard"), J("إِلَى", "أُمِّ", "umm", H("ذَهَبَ", "went"), mudaf=True), I("الْأَسَدِ.", "asad")]),
 ("The mother went in to her son and said: Why are you sad?", "Anne oğlunun yanına girdi ve dedi ki: Niçin üzgünsün?",
  [V("دَخَلَتِ", "dakhala", pre="fa"), F("الْأُمُّ", "umm"), J("عَلَى", "ابْنِهَا،", "ibn", H("دَخَلَتْ", "went in"), enc="هَا", ref=MOTH), Q(MOTH, fem=True, pre="wa"), LIMADHA(), P("أَنْتَ", "anta", LION), K("حَزِينٌ؟", "hazin")]),
 ("He said: The bull died, and he was my friend.", "Dedi ki: Öküz öldü; o benim dostumdu.",
  [Q(LION), V("مَاتَ", "mata-die", cl=MAQUL), F("الثَّوْرُ،", "thawr"), KANA("وَكَانَ", ism=("هُوَ", BULL), pre=("wa",)), n_("صَدِيقِي.", "sadiq-friend", "khk", enc="ي", ref=LION, sign="ya")]),
 ("She said: The bull was not your enemy. Dimna lied!", "Dedi ki: Öküz senin düşmanın değildi. Dimne yalan söyledi!",
  [Q(MOTH, fem=True), MN(), KANA("كَانَ", ism="after"), n_("الثَّوْرُ", "thawr", "ismk"), n_("عَدُوَّكَ.", "aduww", "khk", enc="كَ", ref=LION), V("كَذَبَ", "kadhaba"), DM("raf", "fail", full="دِمْنَةُ!")]),
 ("The lion became angry and said: Dimna to the prison!", "Aslan öfkelendi ve dedi ki: Dimne zindana!",
  [V("غَضِبَ", "ghadiba"), F("الْأَسَدُ،", "asad"), Q(LION, pre="wa"), DM("raf", "mubt", note=MAQ()), J("إِلَى", "السِّجْنِ!", "sijn", HK)]),
 ("In the night Kalīla went to the prison and wept.", "Gece Kelîle zindana gitti ve ağladı.",
  [J("فِي", "اللَّيْلِ", "layl", H("ذَهَبَ", "went"), pre="wa"), V("ذَهَبَ", "dhahaba"), KL("raf", "fail"), J("إِلَى", "السِّجْنِ،", "sijn", H("ذَهَبَ", "went")), V("بَكَى.", "baka", KAL, pre="wa")]),
 ("He said: My brother, you are clever, but you lied.", "Dedi ki: Kardeşim, sen zekisin; ama yalan söyledin.",
  [Q(KAL), YA(), AKHI("،"), P("أَنْتَ", "anta", DIM), K("ذَكِيٌّ،", "dhaki"), LAN_ENC("لَكِنَّكَ", "كَ", DIM), V("كَذَبْتَ.", "kadhaba", "-", k="mta", cl=KH_LAN)]),
 ("The leopard came to the lion and said: I heard everything.", "Pars aslana geldi ve dedi ki: Her şeyi duydum.",
  [V("جَاءَ", "jaa", pre="wa"), F("النَّمِرُ", "namir-leopard"), J("إِلَى", "الْأَسَدِ،", "asad", H("جَاءَ", "came")), Q(LEO, pre="wa"), P("أَنَا", "ana", LEO, note=MAQ()), V("سَمِعْتُ", "samia", "-", k="mtu", cl=KH_MUB_CL), O("كُلَّ", "kull", mudaf=True), I("شَيْءٍ.", "shay")]),
 ("So the lion knew the truth, and Dimna died in the prison.", "Böylece aslan hakikati öğrendi; Dimne de zindanda öldü.",
  [V("عَرَفَ", "arafa", pre="fa"), F("الْأَسَدُ", "asad"), O("الْحَقَّ،", "haqq"), V("مَاتَ", "mata-die", pre="wa"), DM("raf", "fail"), J("فِي", "السِّجْنِ.", "sijn", H("مَاتَ", "died"))]),
 ("This is the story of the lion, the bull, Kalīla and Dimna.", "Bu; aslanın, öküzün, Kelîle'nin ve Dimne'nin hikâyesidir.",
  [D("mubt", fem=True), K("قِصَّةُ", "qissa", mudaf=True), I("الْأَسَدِ", "asad"), T("الثَّوْرِ", "thawr", "jarr", ("الْأَسَدِ", "the lion", "aslan")), KL("jarr", "atf", pre="wa", of=("الْأَسَدِ", "the lion", "aslan")), DM("jarr", "atf", pre="wa", full="دِمْنَةَ.", of=("الْأَسَدِ", "the lion", "aslan"))]),
 ])

LEVELS = {s: 1 for s in SERIAL}
AR_NO = "٠١٢٣٤٥٦٧٨٩"
if __name__ == "__main__":
    for i, slug in enumerate(SERIAL, 1):
        if len(sys.argv) > 1 and slug not in sys.argv[1:]: continue
        e = EP[slug]
        m = manifest377(slug, LEVELS[slug], e["title"], e["sub"], e["where"], e["changed"], no=i)
        m["attribution"]["ar"] = re.sub(r"\d+", lambda x: "".join(AR_NO[int(c)] for c in x.group()), m["attribution"]["ar"])
        finish377(slug, [{"ar": e["title"]["ar"].split(": ", 1)[1], "en": e["title"]["en"].split(": ", 1)[1], "tr": e["title"]["tr"].split(": ", 1)[1]}],
                  [[SEN(k, en, tr, flat(ts)) for k, (en, tr, ts) in enumerate(e["S"], 1)]], e["new"], m, e.get("here"))
