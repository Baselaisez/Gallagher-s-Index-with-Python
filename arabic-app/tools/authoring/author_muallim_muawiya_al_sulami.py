"""Author content/samples/hadith-muallim-muawiya-al-sulami — a word said in the prayer, and a teacher who did not scold (v494-MUA).

RECEIVED TEXT, VERBATIM: Muslim, al-Ṣaḥīḥ (Shamela 1727), no. 537, 1:381–382, its first part: research/sources/hadith-muallim-muawiya-al-sulami-src.txt.
Run: python3 tools/authoring/author_muallim_muawiya_al_sulami.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from muallim494_common import *

SLUG = "hadith-muallim-muawiya-al-sulami"
MU = ("مُعَاوِيَةَ", "Muʿāwiya", "Muâviye"); PEOPLE = ("الْقَوْمِ", "the people at prayer", "namazdakiler"); SNEEZER = ("الرَّجُلِ", "the man", "adam"); PRAYER = ("الصَّلَاةِ", "the prayer", "namaz")
TITLES = [{"ar": "مَا رَأَيْتُ مُعَلِّمًا أَحْسَنَ مِنْهُ", "en": "I Never Saw a Better Teacher", "tr": "Ondan Güzel Bir Öğretmen Görmedim"}]
def NOT_ME(full, lex, cl, p=None, g=()):
    return VERB(full, lex, "m", g=list(g), enc="نِي", encref=MU, hid="هُوَ", ref=NABI, note=WIQAYA, cl=cl, p=p)
S1 = [
 SEN(1, "From Muʿāwiya ibn al-Ḥakam al-Sulamī, who said:", "Muâviye b. el-Hakem es-Sülemî'den; dedi ki:",
 [AN("عَنْ", YURWA), NAME("مُعَاوِيَةَ", "muawiya-al-sulami", "majr", by="عَنْ", dipt="tanith"), BN("jarr", MU), NAME("الْحَكَمِ", "al-hakam-name", "mi"), NAME("السُّلَمِيِّ", "sulami-nisba", "naat", "jarr", of=MU, p="؛"), QALA_HID(MU)]),
 SEN(2, "While I was praying with God's Messenger (peace and blessings be upon him),", "Allah'ın Elçisi (sallallâhu aleyhi ve sellem) ile namaz kılıyordum;",
 [PART("بَيْنَا", "bayna-a", "ظَرْفُ زَمَانٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ، مُضَافٌ إِلَى الْجُمْلَةِ بَعْدَهُ، مُتَعَلِّقٌ بِجَوَابِهِ — وَالْأَلِفُ إِشْبَاعٌ لِفَتْحَةِ النُّونِ.", "«while», an adverb of time, built, in the seat of nasb, annexed to the sentence after it; it hangs on its answer; its alif draws out the fatḥa of the nūn.",
       "«iken», zaman zarfı, mebnî, mahallen mansûb, sonraki cümleye muzâf; cevabına müteallik; elifi nûnun fethasını uzatır.", ["maful-fih"], pos="noun"),
  HUWA("أَنَا", ref=MU, lex="ana"), VERB("أُصَلِّي", "salla", "uy", form="form-ii-verbs", g=["naqis-verbs"], hid="أَنَا", ref=MU, cl=KH_MUBT), NOUN("مَعَ", "maa", "zarf", mudaf=True, note=(" — مُتَعَلِّقٌ بِـ«أُصَلِّي»", " — it hangs on «praying»", " — «usallî»ye müteallik")), RASUL("mi", p="،")]),
 SEN(3, "a man among the people sneezed.", "derken cemaatten bir adam aksırdı.",
 [PART("إِذْ", "idh", "إِذْ لِلْمُفَاجَأَةِ، مَبْنِيٌّ عَلَى السُّكُونِ: حَرْفٌ لَا مَحَلَّ لَهُ عِنْدَ قَوْمٍ، وَظَرْفٌ عِنْدَ آخَرِينَ — وَالْجُمْلَةُ بَعْدَهُ جَوَابُ بَيْنَا.", "The إِذْ of surprise («when, all at once»), built on sukūn — a particle with no seat for some grammarians, an adverb for others; the clause after it answers بَيْنَا.",
       "Müfâcee iz'i («derken»), sükûn üzere mebnî — kimine göre mahalli olmayan harf, kimine göre zarf; sonraki cümle «beynâ»nın cevabıdır.", ["al-ghayat-wa-baqiyyat-al-zuruf-al-mabniyya"], pos="noun"),
  VERB("عَطَسَ", "atasa", "m", doer_after=True), NOUN("رَجُلٌ", "rajul", "fail"), PREPT("مِنَ", "min", ("بِمَحْذُوفٍ نَعْتٍ لِـ«رَجُلٌ»", "an omitted adjective of «a man»", "«racülün»ün mahzûf na'tına")), NOUN("الْقَوْمِ", "qawm", "majr", by="مِنْ", p=".")]),
 SEN(4, "I said: «God have mercy on you!»", "Ben de: «Allah sana rahmet etsin!» dedim.",
 [VERB("فَقُلْتُ", "qala", "mtu", g=["hollow-verbs"], pre=("fa",), cl=QALA_W, p=":"), VERB("يَرْحَمُكَ", "rahima", "u", enc="كَ", encref=SNEEZER, doer_after=True, note=("، وَهُوَ خَبَرٌ بِمَعْنَى الدُّعَاءِ", "; a statement that is meant as a prayer", "; dua anlamında haberdir")), ALLAH_FAIL("!")]),
 SEN(5, "The people threw glances at me.", "Cemaat gözlerini bana dikti.",
 [VERB("فَرَمَانِي", "rama", "ma", g=["naqis-verbs"], enc="نِي", encref=MU, doer_after=True, note=WIQAYA, pre=("fa",)), NOUN("الْقَوْمُ", "qawm", "fail"), NOUN("بِأَبْصَارِهِمْ", "basar", "majr", pre=("bi",), enc="هِمْ", ref=PEOPLE, g=["jam-taksir"], note=HG(hg("رَمَى", "threw", "«ramâ»ya")), p=".")]),
 SEN(6, "I said: «Woe is me!", "«Vay başıma!» dedim,",
 [VERB("فَقُلْتُ", "qala", "mtu", g=["hollow-verbs"], pre=("fa",), cl=QALA_W, p=":"),
  tok("وَاثُكْلَ", "thukl", "noun", ["vocative-munada", "idafa-definiteness"], "وَا حَرْفُ نِدَاءٍ وَنُدْبَةٍ مَبْنِيٌّ عَلَى السُّكُونِ، وَثُكْلَ مُنَادًى مَنْدُوبٌ مَنْصُوبٌ بِالْفَتْحَةِ، مُضَافٌ.", "وَا «alas» is the particle of lament; «the loss» is called in lament, in nasb, annexed: «O the loss (of me) for my mother!»",
      "«Vâ» nüdbe (ağıt) harfi; «sükl» mendûb münâdâ, mansûb, muzâf: «vay anamın kaybına!»", segments=[seg("وَا", "wa-nudba", "part"), seg("ثُكْلَ", "thukl", "noun")]),
  tok("أُمِّيَاهْ", "umm", "noun", ["idafa-definiteness", "ya-al-mutakallim"], "مُضَافٌ إِلَيْهِ مَجْرُورٌ بِالْكَسْرَةِ الْمُقَدَّرَةِ عَلَى مَا قَبْلَ الْيَاءِ، وَهُوَ مُضَافٌ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ، وَالْأَلِفُ لِلنُّدْبَةِ، وَالْهَاءُ لِلسَّكْتِ.",
      "«my mother»: the second term, in jarr by a kasra estimated before the ya; the ya is a second term in its turn; the alif is the alif of lament and the final hāʾ is only for the pause.", "«Anacığım»: muzâfun ileyh, yâdan önce takdîrî kesre ile mecrûr; yâ da muzâfun ileyh; elif nüdbe elifi, sondaki hâ sekt hâsıdır.",
      punct="!", segments=[seg("أُمِّ", "umm", "noun"), seg("ي", "pron-1s", "pron"), seg("َاهْ", "wa-nudba", "part")])]),
 SEN(7, "What is the matter with you, that you look at me?»", "«Size ne oluyor da bana bakıyorsunuz?»",
 [MA_WHAT(), NOUN("شَأْنُكُمْ", "shan", "khabar", enc="كُمْ", ref=PEOPLE, p="؟"), VERB("تَنْظُرُونَ", "nazara", "u5", g=["afal-khamsa"], cl=HALCL), PRON_J("إِلَيَّ", "ila", "يَّ", hg("تَنْظُرُونَ", "look", "«tenzurûne»ye"), MU, p=".")]),
 SEN(8, "They began to strike their thighs with their hands.", "Elleriyle uyluklarına vurmaya başladılar.",
 [tok("فَجَعَلُوا", "jaala", "verb", ["afal-al-muqaraba", "thulathi-mujarrad-babs"], "الْفَاءُ عَاطِفَةٌ، وَجَعَلُوا فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الضَّمِّ لِاتِّصَالِهِ بِوَاوِ الْجَمَاعَةِ، مِنْ أَفْعَالِ الشُّرُوعِ، وَالْوَاوُ اسْمُهُ.", "The fa conjoins; a past verb built on ḍamma because the waw of the group is attached — a verb of beginning; the waw («they») is its noun.",
      "Fâ atıf; cemaat vâvı bitiştiği için damme üzere mebnî mâzî, başlama fiillerinden; vâv (onlar) ismi.", segments=[seg("فَ", "fa", "conj"), seg("جَعَلُوا", "jaala", "verb")]),
  VERB("يَضْرِبُونَ", "daraba", "u5", g=["afal-khamsa"], cl=KH_FIL), NOUN("بِأَيْدِيهِمْ", "yad", "majr", pre=("bi",), sign="manqy", enc="هِمْ", ref=PEOPLE, g=["jam-taksir"], note=HG(hg("يَضْرِبُونَ", "strike", "«yadribûne»ye"))), PREPT("عَلَى", "ala", hg("يَضْرِبُونَ", "strike", "«yadribûne»ye")),
  NOUN("أَفْخَاذِهِمْ", "fakhidh", "majr", by="عَلَى", enc="هِمْ", ref=PEOPLE, g=["jam-taksir"], p=".")]),
 SEN(9, "When I saw them hushing me … but I kept silent.", "Beni susturmak istediklerini görünce … ama sustum.",
 [LAMMA(), VERB("رَأَيْتُهُمْ", "raa", "mtu", g=["naqis-verbs", "mahmuz-verbs"], enc="هُمْ", encref=PEOPLE, cl=ADD(JARR_LAMMA, ("، وَجَوَابُ «لَمَّا» مَحْذُوفٌ يَدُلُّ عَلَيْهِ مَا بَعْدَهُ", "; the answer of «when» is left out, and what follows points to it", "; «lemmâ»nın cevabı mahzûftur, sonrası ona delâlet eder"))),
  VERB("يُصَمِّتُونَنِي", "sammata", "u5", form="form-ii-verbs", g=["afal-khamsa"], enc="نِي", encref=MU, note=WIQAYA, cl=HALCL, p="،"),
  tok("لَكِنِّي", "lakinna", "part", ["inna-wa-akhawatuha", "al-bariz-al-muttasil", "ya-al-mutakallim"], "حَرْفُ اسْتِدْرَاكٍ وَنَصْبٍ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ فِي مَحَلِّ نَصْبٍ اسْمُهَا.", "لَكِنَّ «but», a sister of إِنَّ; the ya «I» is its noun, in the seat of nasb.", "«Lâkinne» istidrâk ve nasb harfi; yâ (ben) ismi, mahallen mansûb.",
      segments=[seg("لَكِنِّ", "lakinna", "part"), seg("ي", "pron-1s", "pron")]), VERB("سَكَتُّ", "sakata", "mtu", cl=KH_LAKIN, p=".")]),
 SEN(10, "Then, when God's Messenger (peace and blessings be upon him) had prayed —", "Allah'ın Elçisi (sallallâhu aleyhi ve sellem) namazı bitirince —",
 [LAMMA(), VERB("صَلَّى", "salla", "ma", form="form-ii-verbs", g=["naqis-verbs"], doer_after=True, cl=ADD(JARR_LAMMA, ("، وَجَوَابُ «لَمَّا» يَأْتِي فِي قَوْلِهِ: «قَالَ»", "; its answer comes later: «he said»", "; cevabı ileride «kāle» sözüyle gelir"))), RASUL("fail", p="،")]),
 SEN(11, "may my father and my mother be given for him! —", "anam babam ona feda olsun! —",
 [NOUN("فَبِأَبِي", "ab", "majr", pre=("fa-itirad", "bi"), sign="ya", enc="ي", ref=MU, g=["ya-al-mutakallim", "hadhf-wa-taqdir"], note=HG(("بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ تَقْدِيرُهُ: مَفْدِيٌّ", "an omitted predicate, placed first: «ransomed»", "öne alınmış mahzûf habere («fidye verilsin»)"))),
  PART("هُوَ", "huwa", "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ مُؤَخَّرٌ، يَعُودُ عَلَى النَّبِيِّ — وَالْجُمْلَةُ دُعَائِيَّةٌ مُعْتَرِضَةٌ لَا مَحَلَّ لَهَا.", "A detached pronoun, built, in the seat of raf' as the mubtadaʾ, placed after its khabar (the Prophet); the wish is set in between and has no seat.", "Munfasıl zamir, mebnî, haberinden sonra gelen mübtedâ olarak mahallen merfû (Peygamber); dua cümlesi araya girmiştir, mahalli yoktur.", ["mubtada-khabar", "al-mabni-wal-mudmar", "jumla-mutarida"], pos="pron"),
  NOUN("وَأُمِّي", "umm", "atf", "jarr", pre=("wa",), of=("أَبِي", "my father", "ebî"), sign="ya", enc="ي", ref=MU, g=["ya-al-mutakallim"], p="!")]),
 SEN(12, "I have never seen a teacher, before him or after him, who taught better than he.", "ne ondan önce ne ondan sonra, ondan daha güzel öğreten bir öğretmen görmedim.",
 [MA_NAFIYA(), VERB("رَأَيْتُ", "raa", "mtu", g=["naqis-verbs", "mahmuz-verbs"]), NOUN("مُعَلِّمًا", "muallim", "maful", g=["ism-fail"]), NOUN("قَبْلَهُ", "qabla", "zarf", enc="هُ", ref=NABI, note=(" — مُتَعَلِّقٌ بِـ«رَأَيْتُ»", " — it hangs on «seen»", " — «raeytü»ye müteallik")),
  WALA(), NOUN("بَعْدَهُ", "bada", "atf", "nasb", enc="هُ", ref=NABI, of=("قَبْلَهُ", "before him", "kablehû")), NOUN("أَحْسَنَ", "ahsan", "naat", "nasb", of=("مُعَلِّمًا", "a teacher", "muallimen"), dipt="wasf", g=["ism-tafdil", "mamnu-min-sarf"]), NOUN("تَعْلِيمًا", "talim", "tamyiz", g=["masdar"]),
  PRON_J("مِنْهُ", "min", "هُ", hg("أَحْسَنَ", "better", "«ahsene»ye"), NABI, p=".")]),
 SEN(13, "By God, he did not scold me, nor strike me, nor insult me.", "Vallahi beni ne azarladı, ne dövdü, ne de bana sövdü.",
 [tok("فَوَاللَّهِ", "allah", "propn", ["al-qasam-wal-shart-fil-kafiya", "huruf-jarr"], "الْفَاءُ اسْتِئْنَافِيَّةٌ، وَالْوَاوُ حَرْفُ قَسَمٍ وَجَرٍّ، وَلَفْظُ الْجَلَالَةِ مَجْرُورٌ بِالْكَسْرَةِ — وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِفِعْلِ الْقَسَمِ الْمَحْذُوفِ.", "The fa resumes; the waw of the oath is a jarr letter, and the name of God is in jarr; the phrase hangs on the omitted «I swear».", "Fâ isti'nâf; kasem vâvı cer harfidir, lafza-i celâl mecrûr; câr-mecrûr mahzûf kasem fiiline müteallik.",
      punct="!", segments=[seg("فَ", "fa", "conj"), seg("وَ", "wa-qasam", "part"), seg("اللَّهِ", "allah", "propn")]),
  MA_NAFIYA(), NOT_ME("كَهَرَنِي", "kahara", (" — وَالْجُمْلَةُ جَوَابُ الْقَسَمِ لَا مَحَلَّ لَهَا", "; the clause answers the oath and has no seat", "; cümle kasemin cevabıdır, mahalli yoktur")),
  WALA(), NOT_ME("ضَرَبَنِي", "daraba", ATF_CL), WALA(), NOT_ME("شَتَمَنِي", "shatama", ATF_CL, p=".")]),
 SEN(14, "He said: «In this prayer nothing of people's talk is right;", "Dedi ki: «Bu namazda insan sözünden hiçbir şey uygun değildir;",
 [QALA_HID(NABI), INNA_P("إِنَّ", "inna"), ISHARA_T("هَذِهِ", "hadhihi", "فِي مَحَلِّ نَصْبٍ اسْمُ «إِنَّ»", "in the seat of nasb as the noun of إِنَّ", "inne'nin ismi olarak mahallen mansûb", built="الْكَسْرِ", g=["inna-wa-akhawatuha"]), NOUN("الصَّلَاةَ", "salat", "badal", "nasb", of=("هَذِهِ", "this", "hâzihî")),
  LA_NAFIYA(), VERB("يَصْلُحُ", "saluha", "u", doer_after=True, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ «إِنَّ»", "; the clause is the predicate of إِنَّ, in the seat of raf'", "; cümle inne'nin haberi olarak mahallen merfû")), PRON_J("فِيهَا", "fi", "هَا", hg("يَصْلُحُ", "is right", "«yasluhu»ya"), PRAYER), NOUN("شَيْءٌ", "shay", "fail"),
  PREPT("مِنْ", "min", ("بِمَحْذُوفٍ نَعْتٍ لِـ«شَيْءٌ»", "an omitted adjective of «thing»", "«şey'ün»ün mahzûf na'tına")), NOUN("كَلَامِ", "kalam", "majr", by="مِنْ", mudaf=True), NOUN("النَّاسِ", "nas", "mi", p=".")]),
 SEN(15, "it is only glorifying God, saying «God is most great», and reciting the Qurʾan»", "o ancak tesbih, tekbir ve Kur'an okumaktır»",
 [PART("إِنَّمَا", "innama", "كَافَّةٌ وَمَكْفُوفَةٌ لِلْحَصْرِ: إِنَّ وَمَا الْكَافَّةُ، لَا عَمَلَ لَهَا.", "«only»: إِنَّ and the مَا that stops its government; it governs nothing.", "«Ancak»: «inne» ile onu amelden alıkoyan «mâ»; amel etmez.", ["innama-kaffa"]),
  HUWA("هُوَ", ref=("مَا يَصْلُحُ فِي الصَّلَاةِ", "what is right in the prayer", "namazda uygun olan")), NOUN("التَّسْبِيحُ", "tasbih", "khabar", g=["masdar"]), NOUN("وَالتَّكْبِيرُ", "takbir", "atf", "raf", pre=("wa",), of=("التَّسْبِيحُ", "glorifying", "et-tesbîh"), g=["masdar"]),
  NOUN("وَقِرَاءَةُ", "qiraa", "atf", "raf", pre=("wa",), of=("التَّسْبِيحُ", "glorifying", "et-tesbîh"), mudaf=True, g=["masdar"]), NOUN("الْقُرْآنِ", "quran", "mi", p=".")]),
 SEN(16, "— or as God's Messenger (peace and blessings be upon him) said it.", "— yahut Allah'ın Elçisi (sallallâhu aleyhi ve sellem) nasıl dediyse öyle.",
 [PART("أَوْ", "aw", "حَرْفُ عَطْفٍ مَبْنِيٌّ عَلَى السُّكُونِ — يَقُولُهُ الرَّاوِي احْتِيَاطًا فِي نَقْلِ اللَّفْظِ.", "أَوْ «or» conjoins — the narrator says it out of care, lest a word of the wording be otherwise.", "«Ev» atıf harfi — râvi, lafızda bir kelime farklı olabilir diye ihtiyatla söyler.", ["atf-nasaq"]),
  PART("كَمَا", "kama", "الْكَافُ حَرْفُ جَرٍّ وَتَشْبِيهٍ، وَمَا اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ — وَالتَّقْدِيرُ: أَوْ قَالَ كَمَا قَالَ.", "The kaf, a jarr letter of likeness, with مَا «what», a relative in the seat of jarr — understood: «or he said it as he said it».", "Kâf teşbih ve cer harfi; «mâ» ism-i mevsûl, mahallen mecrûr — takdiri: «yahut nasıl dediyse öyle dedi».", ["huruf-jarr", "ism-mawsul"]),
  VERB("قَالَ", "qala", "m", g=["hollow-verbs"], doer_after=True, cl=SILA_), RASUL("fail", p=".")]),
]
NEW = {
 "muawiya-al-sulami": NP("مُعَاوِيَة", "Muʿāwiya ibn al-Ḥakam al-Sulamī, a Companion (not the caliph)", "Muâviye b. el-Hakem es-Sülemî, sahâbî (halife olan Muâviye değil)", level=3),
 "al-hakam-name": NP("حَكَم", "al-Ḥakam — a man's name, said with its article (الْحَكَم); here the father of Muʿāwiya al-Sulamī", "el-Hakem — erkek adı, harf-i ta'rifle söylenir (الْحَكَم); burada Muâviye es-Sülemî'nin babası", level=3),   # the lemma without «ال»: an entry «الْحَكَم» took every «الْحُكْم» (the ruling) for the name
 "sulami-nisba": NP("السُّلَمِيّ", "al-Sulamī — of the tribe of Sulaym", "es-Sülemî — Süleym kabilesinden", level=4),
 "atasa": NV("عَطَسَ", "ع ط س", "I", "to sneeze", "aksırmak, hapşırmak", level=4),
 "thukl": NN("ثُكْل", "ث ك ل", "a mother's loss of her child; «وَاثُكْلَ أُمِّيَاهْ»: woe is me!", "annenin evladını kaybetmesi; «وَاثُكْلَ أُمِّيَاهْ»: vay başıma!", level=5),
 "sammata": NV("صَمَّتَ", "ص م ت", "II", "to make (someone) be silent", "susturmak", level=5),
 "kahara": NV("كَهَرَ", "ك ه ر", "I", "to scold, to meet with a harsh face", "azarlamak, yüz ekşitmek", level=5),
 "takbir": NN("تَكْبِير", "ك ب ر", "saying «God is most great» (maṣdar of كَبَّرَ)", "tekbir: «Allahu ekber» demek (كَبَّرَ'nin masdarı)", level=2),
}
V_NEW = {
 "atasa": SG.sound1("daraba", "عَطَس", "عْطِس", "اِعْطِس", "عُطَاس", "عَاطِس", None, None, None, "لَازِمٌ: عَطَسَ يَعْطِسُ، وَفِي مُضَارِعِهِ الضَّمُّ أَيْضًا: يَعْطُسُ."),
 "kahara": SG.sound1("fataha", "كَهَر", "كْهَر", "اِكْهَر", "كَهْر", "كَاهِر", "مَكْهُور", "كُهِرَ", "يُكْهَرُ", "كَهَرَهُ يَكْهَرُهُ: انْتَهَرَهُ وَاسْتَقْبَلَهُ بِوَجْهٍ عَابِسٍ."),
 "sammata": SG.derived(SG.B2, SG.W2, "ُ", "صَمَّت", "صَمِّت", "صَمِّت", "تَصْمِيت", "مُصَمِّت", "مُصَمَّت", "صُمِّتَ", "يُصَمَّتُ", "صَمَّتَهُ: أَسْكَتَهُ."),
}
GLOSS_HERE = {"idh": ("(after بَيْنَا) when all at once", "(بَيْنَا'dan sonra) derken, birden"), "salla": ("to pray (the ritual prayer); of God: to bless", "namaz kılmak; Allah için: salât etmek"), "salat": ("the ritual prayer", "namaz"), "rajul": ("a man", "adam"), "qawm": ("people, the people present", "topluluk, oradakiler"), "rama": ("to throw; رَمَاهُ بِبَصَرِهِ: to throw a glance at", "atmak; رَمَاهُ بِبَصَرِهِ: gözünü dikmek"),
              "basar": ("sight, glance; pl. أَبْصَار", "göz, bakış; ç. أَبْصَار"), "shan": ("matter; مَا شَأْنُكُمْ؟: what is the matter with you?", "iş, hâl; مَا شَأْنُكُمْ؟: size ne oluyor?"), "nazara": ("نَظَرَ إِلَيْهِ: to look at", "نَظَرَ إِلَيْهِ: bakmak"), "jaala": ("(with a present verb) to begin", "(muzâri ile) başlamak"),
              "daraba": ("to strike, to hit", "vurmak, dövmek"), "raa": ("to see", "görmek"), "saluha": ("to be right, to be fit", "uygun olmak"), "qiraa": ("reading, reciting", "okuma"), "kalam": ("speech, talk", "söz, konuşma"), "tasbih": ("glorifying God, saying «سُبْحَانَ اللَّه»", "tesbih: «سُبْحَانَ اللَّه» demek"),
              "wa-nudba": ("وَا … اهْ: alas! (the cry of lament)", "وَا … اهْ: vah, vay! (ağıt sesi)"), "ahsan": ("better", "daha güzel"), "talim": ("teaching", "öğretme"), "shatama": ("to insult", "sövmek")}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 3, TITLES[0],
    {"ar": "تَكَلَّمَ فِي الصَّلَاةِ، فَعَلَّمَهُ النَّبِيُّ ﷺ وَلَمْ يَنْهَرْهُ", "en": "He spoke in the prayer, and the Prophet ﷺ taught him without scolding", "tr": "Namazda konuştu; Peygamber ﷺ ona azarlamadan öğretti"},
    "muslim", ("رَقْمُ ٥٣٧، ج ١ ص ٣٨١–٣٨٢", "no. 537, 1:381–382", "no. 537, 1:381–382"),
    ("مِنْ «عَنْ مُعَاوِيَةَ بْنِ الْحَكَمِ» إِلَى «أَوْ كَمَا قَالَ رَسُولُ اللَّهِ ﷺ»", "from «عن معاوية بن الحكم» to «أو كما قال رسول الله ﷺ»", "«عن معاوية بن الحكم»den «أو كما قال رسول الله ﷺ»ya kadar"), vow="full",
    left=("قَبْلَهُ سَائِرُ الْإِسْنَادِ، وَبَعْدَهُ بَقِيَّةُ الْحَدِيثِ، وَفِيهَا أَسْئِلَةٌ أُخْرَى سَأَلَهَا مُعَاوِيَةُ", "before it stands the rest of the chain; after it the ḥadīth goes on, with other questions that Muʿāwiya asked", "öncesinde isnadın gerisi durur; sonrasında hadis, Muâviye'nin sorduğu başka sorularla devam eder"),
    extra=ADD(SIGN_, ("وَنِدَاءُ النُّدْبَةِ كُتِبَ «واثكل» كَلِمَةً وَاحِدَةً كَمَا فِي الْمَطْبُوعِ. ", "The cry «واثكل» is written as one word, as in the print. ", "«واثكل» nüdbesi baskıdaki gibi bitişik yazıldı. "),
              SOUND("رَوَاهُ مُسْلِمٌ فِي صَحِيحِهِ", "in Muslim's Ṣaḥīḥ", "Müslim'in Sahîh'indedir"),
              SERIES("فِي أَوَائِلِهِ، تَحْتَ عُنْوَانِ «إِثْبَاتُ السُّنَّةِ أَنَّ الرَّسُولَ ﷺ هَادٍ بَصِيرٌ»", "near its beginning, under «The Sunna's proof that the Messenger ﷺ is a clear-sighted guide»", "baş taraflarda, «Sünnetin, Resûl ﷺ'in basiretli bir yol gösterici olduğunu ispatı» başlığı altındadır")),
    hoca=[("the answer of the first «فَلَمَّا» is left out in the text («and I was about to …»); the translation shows the break with dots", "ilk «فَلَمَّا»nın cevabı metinde mahzûftur; tercüme bu kopukluğu üç nokta ile gösterir"),
          ("«ثكل» may be read ثُكْل or ثَكَل; we vowel it with a ḍamma", "«ثكل» hem ثُكْل hem ثَكَل okunabilir; dammeli harekeledik"),
          ("the editor's print has «لَكِنِّي سَكَتُّ»; its words are kept", "baskıda «لَكِنِّي سَكَتُّ» yazar; lafzı korundu"),
          ("«مَا كَهَرَنِي» is glossed «he did not scold me»; some explain it as «he did not frown at me»", "«مَا كَهَرَنِي» «beni azarlamadı» diye karşılandı; «yüzünü ekşitmedi» diye de açıklanır")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE, V_NEW=V_NEW)
