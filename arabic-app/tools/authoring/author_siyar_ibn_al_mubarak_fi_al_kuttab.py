"""Author content/samples/siyar-ibn-al-mubarak-fi-al-kuttab — «فِي الْكُتَّابِ», on the shelf «الْأَخْبَار وَالتَّرَاجِم» (v371-A).

RECEIVED TEXT, VERBATIM: al-Dhahabī, Siyar aʿlām al-nubalāʾ (the Risāla edition as Shamela 10906 carries it), the entry on ʿAbd Allāh ibn
al-Mubārak (no. 112), vol. 8 p. 393: ONE contiguous run of al-Dhahabī's lines — al-Ḥasan ibn ʿĪsā's report from Ṣakhr (the sermon learnt by heart
in the Qurʾān school) and Nuʿaym ibn Ḥammād's (the father's threat to burn the books), «قَالَ الحَسَنُ بنُ عِيْسَى» … «وَهِيَ فِي صَدْرِي». Imported
verbatim in v371-I: research/sources/siyar-ibn-al-mubarak-fi-al-kuttab-src.txt; the witness (Dār al-Ḥadīth, Shamela 22669, 7/373) in -witness.txt.
The print's vowels are kept (siyar_layers proves it and lists the vowels we add); the footnote marks «(١)» «(٢)» are dropped, the hyphens set as dashes.
Run: python3 tools/authoring/author_siyar_ibn_al_mubarak_fi_al_kuttab.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from imports371_common import *

SLUG = "siyar-ibn-al-mubarak-fi-al-kuttab"
IM = ("ابْنِ الْمُبَارَكِ", "Ibn al-Mubārak", "İbnü'l-Mübârek")
SK = ("صَخْرٍ", "Ṣakhr", "Sahr")
KH = ("الْخُطْبَةِ", "the sermon", "hutbe")
RJ = ("الرَّجُلِ", "the man", "adam")
TITLES = [{"ar": "فِي الْكُتَّابِ", "en": "At the Qurʾān school", "tr": "Mektepte"}]
S1 = [
 SEN(1, "Al-Ḥasan ibn ʿĪsā said: Ṣakhr — Ibn al-Mubārak's friend — told me; he said:",
     "Hasan b. Îsâ dedi ki: Bana İbnü'l-Mübârek'in arkadaşı Sahr haber verdi; dedi ki:",
 [QALA_AFTER(), NAME("الْحَسَنُ", "hasan-name", "fail", note=NT), BN("raf", ("الْحَسَنُ", "al-Ḥasan", "Hasan")), NAME("عِيسَى", "isa", "mi", sign="maq", dipt="ujma", p=":"),
  AKHBARANI(note=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ مَقُولُ الْقَوْلِ", "; the clause is what is said", "; cümle mekūlü'l-kavl")),
  NAME("صَخْرٌ", "sakhr", "fail", p=" —"),
  NOUN("صَدِيقُ", "sadiq-friend", "badal", "raf", mudaf=True, of=("صَخْرٌ", "Ṣakhr", "Sahr")), NOUN("ابْنِ", "ibn", "mi", mudaf=True), NAME("الْمُبَارَكِ", "mubarak-name", "mi", p=" —"),
  QALA_HID(SK)]),
 SEN(2, "We were boys in the Qurʾān school,",
     "Biz mektepte çocuklardık;",
 [KUNNA(), NOUN("غِلْمَانًا", "ghulam", "khk", note=(" — جَمْعُ غُلَامٍ", " — plural of غُلَام", " — gulâm'ın çoğulu")),
  PREPT("فِي", "fi", H("بِمَحْذُوفٍ نَعْتٍ لِـ«غِلْمَانًا»", "an omitted adjective of «boys»", "«gılmânen»in mahzûf na'tına")),
  NOUN("الْكُتَّابِ", "kuttab", "majr", p="،")]),
 SEN(3, "and I passed by, I and Ibn al-Mubārak, while a man was giving a sermon;",
     "ben ve İbnü'l-Mübârek (bir yerden) geçtik; bir adam hutbe okuyordu;",
 [VERB("فَمَرَرْتُ", "marra", "mtu", g=["doubled-verbs"], pre=("fa",), note=(" — وَفُكَّ إِدْغَامُهُ لِسُكُونِ آخِرِهِ", " — the doubling is undone, its last letter being quiescent", " — sonu sâkin olduğu için idgâm çözüldü")),
  PART("أَنَا", "ana", "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ تَوْكِيدٌ لِلتَّاءِ — أُكِّدَ بِهِ لِيُعْطَفَ عَلَى ضَمِيرِ الرَّفْعِ الْمُتَّصِلِ.",
       "A detached pronoun «I», in the seat of raf', emphasising the ta — it is said so that a noun may be conjoined to the attached raf' pronoun.",
       "Munfasıl zamir «ene», mahallen merfû, tâyı te'kîd eder — bitişik ref zamirine atıf yapılabilsin diye getirildi.", ["tawkid", "al-tawkid-al-lafzi-wal-manawi"], pos="pron"),
  NOUN("وَابْنُ", "ibn", "atf", "raf", mudaf=True, pre=("wa",), note=(" — عَلَى التَّاءِ فِي «مَرَرْتُ»", " — to the ta of «I passed»", " — «merartu»daki tâya")),
  NAME("الْمُبَارَكِ", "mubarak-name", "mi", p="،"),
  NOUN("وَرَجُلٌ", "rajul", "mubt", pre=("wa-hal",), note=(" — وَسَوَّغَ الِابْتِدَاءَ بِالنَّكِرَةِ وُقُوعُهَا بَعْدَ وَاوِ الْحَالِ", " — an indefinite may open the sentence after the waw of the ḥāl", " — hâl vâvından sonra geldiği için nekre ile ibtidâ câiz oldu")),
  VERB("يَخْطُبُ", "khataba-sermon", "u", hid="هُوَ", ref=RJ, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ «رَجُلٌ»، وَجُمْلَةُ «وَرَجُلٌ يَخْطُبُ» فِي مَحَلِّ نَصْبٍ حَالٌ",
       "; the clause is the khabar of «a man», and «while a man was preaching» is a ḥāl, in the seat of nasb", "; cümle «racülün»ün haberi; «ve racülün yahtubu» cümlesi hâl, mahallen mansûb"), p="،")]),
 SEN(4, "and he gave a long sermon.",
     "Uzun bir hutbe okudu.",
 [VERB("فَخَطَبَ", "khataba-sermon", "m", hid="هُوَ", ref=RJ, pre=("fa",)),
  NOUN("خُطْبَةً", "khutba", "mm", note=(" — مُبَيِّنٌ لِلنَّوْعِ لِأَنَّهُ مَوْصُوفٌ", " — it tells the kind, being described", " — nitelendiği için türü bildirir")),
  NOUN("طَوِيلَةً", "tawil-long", "naat", "nasb", of=("خُطْبَةً", "sermon", "hutbe"), p="،")]),
 SEN(5, "When he had finished, Ibn al-Mubārak said to me: I have learnt it by heart.",
     "Bitirince İbnü'l-Mübârek bana: Onu ezberledim, dedi.",
 [PART("فَلَمَّا", "lamma", "الْفَاءُ عَاطِفَةٌ، وَلَمَّا ظَرْفٌ بِمَعْنَى «حِينَ» مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ مُتَعَلِّقٌ بِجَوَابِهِ، مُضَافٌ إِلَى الْجُمْلَةِ بَعْدَهُ.",
       "The fa conjoins; لَمَّا «when», an adverb built on sukūn in the seat of nasb, hanging on its answer, annexed to the clause after it.",
       "Fâ atıf; «lemmâ» «-ınca» anlamında zarf, mahallen mansûb; cevabına müteallik, sonraki cümleye muzâf.", ["maful-fih"], pre=("fa",)),
  VERB("فَرَغَ", "faragha", "m", hid="هُوَ", ref=RJ, cl=LAMMA_SHART, p="،"),
  VERB("قَالَ", "qala", "m", g=["hollow-verbs"], doer_after=True, cl=JAWAB_LAMMA),
  PRON_J("لِي", "li", "ي", H("بِـ«قَالَ»", "«said»", "«kâle»ye"), ref=SK),
  NOUN("ابْنُ", "ibn", "fail", mudaf=True), NAME("الْمُبَارَكِ", "mubarak-name", "mi", p=":"),
  QAD(), VERB("حَفِظْتُهَا", "hafiza", "mtu", enc="هَا", encref=KH, p=".")]),
 SEN(6, "A man of the company heard him, and said: Give it here.",
     "Topluluktan bir adam onu işitti ve: Getir onu (söyle), dedi.",
 [VERB("فَسَمِعَهُ", "samia", "m", enc="هُ", encref=IM, doer_after=True, pre=("fa",)),
  NOUN("رَجُلٌ", "rajul", "fail"),
  PREPT("مِنَ", "min", H("بِمَحْذُوفٍ نَعْتٍ لِـ«رَجُلٌ»", "an omitted adjective of «a man»", "«racülün»ün mahzûf na'tına")),
  NOUN("الْقَوْمِ", "qawm", "majr", p="،"),
  QALA_HID(RJ, pre=("fa",)),
  tok("هَاتِهَا", "hati", "verb", ["imperative-amr", "al-bariz-al-muttasil"],
      "هَاتِ فِعْلُ أَمْرٍ جَامِدٌ مَبْنِيٌّ عَلَى حَذْفِ حَرْفِ الْعِلَّةِ (الْيَاءِ)، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ وُجُوبًا تَقْدِيرُهُ: أَنْتَ، وَهَا ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ يَعُودُ عَلَى الْخُطْبَةِ — وَهُوَ فِعْلٌ لَا اسْمُ فِعْلٍ لِأَنَّهُ يَقْبَلُ يَاءَ الْمُخَاطَبَةِ (هَاتِي)، كَمَا قَالَ ابْنُ هِشَامٍ فِي «شُذُورِ الذَّهَبِ».",
      "«Give!» — a rigid imperative built on dropping the weak letter (the ya); its doer is the hidden «you»; «hā» (the sermon) is its object — a verb, not a verb-noun, since it takes the -ī of the woman addressed (هَاتِي), as Ibn Hishām says in Shudhūr al-dhahab.",
      "«Ver!» — câmid emir, illet harfinin (yâ) hazfi üzere mebnî; fâili vücûben gizli «ente»; «hâ» (hutbe) mef'ûlün bih — isim fiil değil fiildir, çünkü muhâtaba yâsını alır (هَاتِي); İbn Hişâm «Şüzûrü'z-zeheb»de böyle der.",
      segments=[seg("هَاتِ", "hati", "verb"), seg("هَا", "pron-3fs", "pron")], punct=".")]),
 SEN(7, "And he repeated it, for he had learnt it by heart.",
     "O da onu tekrarladı; çünkü ezberlemişti.",
 [VERB("فَأَعَادَهَا", "aada", "m", form="form-iv-verbs", g=["hollow-verbs"], enc="هَا", encref=KH, hid="هُوَ", ref=IM, pre=("fa",)),
  PART("وَقَدْ", "qad", "الْوَاوُ حَالِيَّةٌ، وَقَدْ حَرْفُ تَحْقِيقٍ.", "The waw of the ḥāl; قَدْ of assurance.", "Hâl vâvı; «kad» tahkîk harfi.", ["qad-harf", "al-hal-jumla-wa-rabituha"], pre=("wa",)),
  VERB("حَفِظَهَا", "hafiza", "m", enc="هَا", encref=KH, hid="هُوَ", ref=IM, cl=HALCL, p=".")]),
 SEN(8, "Nuʿaym ibn Ḥammād: I heard Ibn al-Mubārak; he said:",
     "Nuaym b. Hammâd: İbnü'l-Mübârek'i işittim; dedi ki:",
 [NOTE(NAME("نُعَيْمُ", "nuaym", "fail", note=NT), HEAD_DH[0], HEAD_DH[1], HEAD_DH[2]),
  BN("raf", ("نُعَيْمُ", "Nuʿaym", "Nuaym")), NAME("حَمَّادٍ", "hammad-name", "mi", p=":"),
  VERB("سَمِعْتُ", "samia", "mtu", cl=(" — وَالْجُمْلَةُ مَقُولُ الْقَوْلِ الْمَحْذُوفِ", "; the clause is what the unsaid «said» says", "; cümle mahzûf «dedi»nin mekūlü")),
  NOUN("ابْنَ", "ibn", "maful", mudaf=True), NAME("الْمُبَارَكِ", "mubarak-name", "mi", p="،"),
  VERB("قَالَ", "qala", "m", g=["hollow-verbs"], hid="هُوَ", ref=IM, cl=(" — وَالْجُمْلَةُ مُسْتَأْنَفَةٌ تُبَيِّنُ مَا سَمِعَ، وَمَا بَعْدَهَا مَقُولُ الْقَوْلِ", "; the clause starts afresh, telling what he heard; what follows is what is said", "; cümle işittiğini açıklayan müste'nefe; sonrası mekūlü'l-kavl"), p=":")]),
 SEN(9, "My father said to me: If I find your books, I shall burn them.",
     "Babam bana dedi ki: Kitaplarını bulursam, onları mutlaka yakacağım.",
 [QALA_AFTER(), PRON_J("لِي", "li", "ي", H("بِـ«قَالَ»", "«said»", "«kâle»ye"), ref=IM),
  NOUN("أَبِي", "ab", "fail", sign="ya", enc="ي", ref=IM, note=(" — وَهُوَ مِنَ الْأَسْمَاءِ الْخَمْسَةِ أُضِيفَ إِلَى يَاءِ الْمُتَكَلِّمِ فَأُعْرِبَ بِالْحَرَكَاتِ الْمُقَدَّرَةِ", " — one of the five nouns, annexed to the speaker's ya, so its vowels are estimated", " — esmâ-i hamseden olup mütekellim yâsına muzâf olduğu için harekeleri takdîrîdir"), p=":"),
  tok("لَئِنْ", "in-shartiyya", "part", ["al-qasam-wal-shart-fil-kafiya", "in-shartiyya", "huruf-al-qasam-fil-kafiya"],
      "اللَّامُ مُوَطِّئَةٌ لِلْقَسَمِ الْمُقَدَّرِ، وَإِنْ حَرْفُ شَرْطٍ جَازِمٌ مَبْنِيٌّ عَلَى السُّكُونِ.",
      "The lam paves the way for an understood oath; إِنْ «if» is the conditional particle that puts verbs in jazm.",
      "Lâm, takdir edilen kasemi hazırlar (muvattia); «in» câzim şart harfi.", segments=[seg("لَ", "lam-qasam", "part"), seg("إِنْ", "in-shartiyya", "part")]),
  VERB("وَجَدْتُ", "wajada", "mtu", g=["mithal-verbs"], note=(" — فِي مَحَلِّ جَزْمٍ فِعْلُ الشَّرْطِ", " — in the seat of jazm as the condition", " — şart fiili olarak mahallen meczûm")),
  NOUN("كُتُبَكَ", "kitab", "maful", enc="كَ", ref=IM, note=(" — جَمْعُ كِتَابٍ", " — plural of كِتَاب", " — kitâb'ın çoğulu"), p="،"),
  tok("لَأُحَرِّقَنَّهَا", "harraqa", "verb", ["huruf-al-qasam-fil-kafiya", "nun-tawkid", "form-ii-verbs", "al-bariz-al-muttasil", "al-qasam-wal-shart-fil-kafiya"],
      "اللَّامُ وَاقِعَةٌ فِي جَوَابِ الْقَسَمِ، وَأُحَرِّقَ فِعْلٌ مُضَارِعٌ مَبْنِيٌّ عَلَى الْفَتْحِ لِاتِّصَالِهِ بِنُونِ التَّوْكِيدِ الثَّقِيلَةِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: أَنَا، وَهَا ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ يَعُودُ عَلَى الْكُتُبِ — وَالْجُمْلَةُ جَوَابُ الْقَسَمِ لَا مَحَلَّ لَهَا، وَجَوَابُ الشَّرْطِ مَحْذُوفٌ دَلَّ عَلَيْهِ جَوَابُ الْقَسَمِ لِتَقَدُّمِهِ.",
      "The lam answers the oath; «I shall burn» is built on fatḥa before the heavy nūn of emphasis; its doer is the hidden «I»; «hā» (the books) its object — the clause answers the oath and has no seat; the condition's answer is left out, the oath's answer standing for it, since the oath came first.",
      "Lâm kasemin cevabındadır; «uharrika» şeddeli te'kîd nûnu bitiştiği için fetha üzere mebnî muzâri; fâili gizli «ene»; «hâ» (kitaplar) mef'ûlün bih — cümle kasemin cevabıdır, mahalli yoktur; şartın cevabı mahzûf, önce geldiği için kasemin cevabı ona delâlet eder.",
      segments=[seg("لَ", "lam-qasam", "part"), seg("أُحَرِّقَ", "harraqa", "verb"), seg("نَّ", "nun-tawkid", "part"), seg("هَا", "pron-3fs", "pron")], punct=".")]),
 SEN(10, "I said: And what is that to me, when they are in my breast?",
     "Dedim ki: Bundan bana ne? Onlar göğsümde (ezberimde).",
 [VERB("قُلْتُ", "qala", "mtu", g=["hollow-verbs"], cl=QALA_W, p=":"),
  PART("وَمَا", "ma-istifham", "الْوَاوُ اسْتِئْنَافِيَّةٌ، وَمَا اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ — وَالِاسْتِفْهَامُ بِمَعْنَى النَّفْيِ: لَا شَيْءَ عَلَيَّ.",
       "The waw resumes; مَا «what?», a question noun built on sukūn, the mubtadaʾ in the seat of raf' — the question means denial: «nothing is on me».",
       "Vâv isti'nâf içindir; «mâ» soru ismi, sükûn üzere mebnî, mahallen merfû mübtedâ — soru nefy anlamındadır: «bana bir şey yok».", ["al-istifham", "khuruj-al-istifham", "mubtada-khabar"], pre=("wa",), pos="pron"),
  PRON_J("عَلَيَّ", "ala", "يَّ", H("بِمَحْذُوفٍ خَبَرٍ", "an omitted khabar", "mahzûf habere"), ref=IM),
  PREPT("مِنْ", "min", H("بِمَا تَعَلَّقَ بِهِ «عَلَيَّ»", "what «on me» hangs on", "«aleyye»nin müteallikine")),
  PART("ذٰلِكَ", "dhalika", "اسْمُ إِشَارَةٍ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ جَرٍّ بِـ«مِنْ»، وَاللَّامُ لِلْبُعْدِ وَالْكَافُ لِلْخِطَابِ.", "A demonstrative «that», built, in the seat of jarr after «from»; the lam marks distance and the kāf address.",
       "İşaret ismi «zâlike», mebnî, «min» ile mahallen mecrûr; lâm uzaklık, kâf hitap içindir.", ["asma-al-ishara-wa-sighuha"], pos="pron"),
  PART("وَهِيَ", "hiya", "الْوَاوُ حَالِيَّةٌ، وَهِيَ ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ، يَعُودُ عَلَى الْكُتُبِ.", "The waw of the ḥāl; «they» (the books), a detached pronoun built on fatḥa, the mubtadaʾ in the seat of raf'.",
       "Hâl vâvı; «hiye» (kitaplar) munfasıl zamir, fetha üzere mebnî, mahallen merfû mübtedâ.", ["mubtada-khabar", "al-hal-jumla-wa-rabituha"], pre=("wa",), pos="pron"),
  PREPT("فِي", "fi", H("بِمَحْذُوفٍ خَبَرٍ — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ", "an omitted khabar — the clause is a ḥāl, in the seat of nasb", "mahzûf habere — cümle hâl, mahallen mansûb")),
  NOUN("صَدْرِي", "sadr", "majr", sign="ya", enc="ي", ref=IM, p=".")]),
]
CHAPS = [S1]
NEW_GLOSS = {
 "kuttab": NN("كُتَّاب", "ك ت ب", "a Qurʾān school for children (pl. كَتَاتِيب)", "mektep, sıbyan mektebi (çoğ. ketâtîb)", level=4),
 "nuaym": NP("نُعَيْم", "Nuʿaym — a man's name (here Nuʿaym ibn Ḥammād al-Marwazī, d. 228 AH)", "Nuaym — erkek adı (burada Nuaym b. Hammâd el-Mervezî, ö. 228)"),
}
GLOSS_HERE = {"sakhr": ("Ṣakhr — here a childhood friend of Ibn al-Mubārak", "Sahr — burada İbnü'l-Mübârek'in çocukluk arkadaşı"),
              "hasan-name": ("al-Ḥasan — here al-Ḥasan ibn ʿĪsā, a client and pupil of Ibn al-Mubārak", "Hasan — burada İbnü'l-Mübârek'in mevlâsı ve talebesi Hasan b. Îsâ"),
              "hammad-name": ("Ḥammād — here Nuʿaym's father", "Hammâd — burada Nuaym'ın babası"),
              "isa": ("ʿĪsā — here the father of al-Ḥasan ibn ʿĪsā", "Îsâ — burada Hasan b. Îsâ'nın babası")}
_bad, OURS = siyar_layers(SLUG, CHAPS)
assert not _bad, ("a printed vowel changed", _bad)
WDIFF = witness_diff(SLUG)
HOCA = [("«خُطْبَةً» parsed as an absolute object telling the kind (it is described); an object (mafʿūl bihi) is the other reading", "«hutbeten» türü bildiren mef'ûl-i mutlak olarak i'râb edildi; mef'ûlün bih de olabilir"),
        ("«وَمَا عَلَيَّ مِنْ ذٰلِكَ» read with «مَا» a question meaning denial (the mubtadaʾ); «مِنْ ذٰلِكَ» hangs with the khabar", "«ve mâ aleyye min zâlike»de «mâ» nefy anlamında soru (mübtedâ) okundu"),
        ("«هَاتِ» taken as a rigid imperative VERB with Shudhūr (it takes «هَاتِي»); the shared glossary entry «hati» calls it a verb-noun (ism fiʿl) — listed, not changed", "«hâti» Şüzûr'a göre câmid emir FİİL alındı (هَاتِي alır); ortak sözlük kaydı «hati» onu isim fiil sayar — not edildi, değiştirilmedi"),
        ("«قَالَ» after «سَمِعْتُ ابْنَ الْمُبَارَكِ» parsed as a fresh clause (a past-tense ḥāl with «قَدْ» understood is also said)", "«semi'tu İbne'l-Mübârek»ten sonraki «kâle» müste'nefe sayıldı (takdirî «kad» ile hâl de denir)")]
MANIFEST = manifest_siyar(SLUG, 2, {"ar": "فِي الْكُتَّابِ", "en": "At the Qurʾān School", "tr": "Mektepte"},
  {"ar": "ابْنُ الْمُبَارَكِ صَبِيًّا يَحْفَظُ الْخُطْبَةَ", "en": "Ibn al-Mubārak as a boy learns a sermon by heart", "tr": "Çocuk İbnü'l-Mübârek bir hutbeyi ezberler"},
  "the entry on ʿAbd Allāh ibn al-Mubārak (no. 112)", "Abdullah b. el-Mübârek maddesi (no. 112)", "تَرْجَمَةُ عَبْدِ اللهِ بْنِ الْمُبَارَكِ (رَقْمُ ١١٢)", 8, "393", "vol. 7, p. 373",
  "from «قَالَ الحَسَنُ بنُ عِيْسَى» to «وَهِيَ فِي صَدْرِي» — al-Ḥasan ibn ʿĪsā's report from Ṣakhr and Nuʿaym ibn Ḥammād's, as al-Dhahabī sets them one after the other",
  "«قَالَ الحَسَنُ بنُ عِيْسَى»den «وَهِيَ فِي صَدْرِي»ye kadar — Hasan b. Îsâ'nın Sahr'dan rivayeti ile Nuaym b. Hammâd'ınki, Zehebî'nin art arda koyduğu gibi",
  "مِنْ «قَالَ الْحَسَنُ بْنُ عِيسَى» إِلَى «وَهِيَ فِي صَدْرِي»", OURS, WDIFF, hoca=HOCA,
  dropped_en="the hyphens around «صَدِيْقُ ابْنِ المُبَارَكِ» are set as dashes", dropped_tr="«صَدِيْقُ ابْنِ المُبَارَكِ» etrafındaki kısa çizgiler uzun çizgi yapıldı")
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW_GLOSS, MANIFEST, GLOSS_HERE)
