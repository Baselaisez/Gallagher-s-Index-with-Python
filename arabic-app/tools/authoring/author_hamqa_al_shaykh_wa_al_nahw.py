"""Author content/samples/hamqa-al-shaykh-wa-al-nahw — the grammarian's son and the spark (v376-STO).

RECEIVED TEXT, VERBATIM: Ibn al-Jawzī, Akhbār al-Ḥamqā wa-l-Mughaffalīn (Shamela 11068), p. 189 (Shamela p. 177): research/sources/hamqa-al-shaykh-wa-al-nahw-src.txt.
Run: python3 tools/authoring/author_hamqa_al_shaykh_wa_al_nahw.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stories376_common import *

SLUG = "hamqa-al-shaykh-wa-al-nahw"
FA = ("الْأَبِ", "the father", "baba"); SO = ("الِابْنِ", "the son", "oğul"); TH = ("«شَيْءٍ»", "the thing", "şey"); WD = ("الْكَلِمَةِ", "the word", "kelime"); SP = ("الشَّرَارَةِ", "the spark", "kıvılcım"); JB = ("الْجُبَّةِ", "the cloak", "cübbe"); TK = ("الْكَلَامِ", "the speech", "söz")
TITLES = [{"ar": "فَكِّرْ ثُمَّ تَكَلَّمْ", "en": "Think, Then Speak", "tr": "Önce Düşün, Sonra Konuş"}, {"ar": "الشَّرَارَةُ", "en": "The Spark", "tr": "Kıvılcım"}]
def IT(ref, hang, p=None): return PRON_J("فِيهِ", "fi", "هِ", hang, ref=ref, p=p)
S1 = [
 SEN(1, "There was in Sijistān an old man who busied himself with grammar, and he had a son.", "Sicistan'da nahivle uğraşan yaşlı bir adam vardı; bir de oğlu vardı.",
 [KANA("كَانَ", "m", ism="after"), NAME("بِسِجِسْتَانَ", "sijistan", "majr", dipt="ujma", pre=("bi",), note=HG(KHM("خَبَرِ كَانَ مُقَدَّمًا", "predicate of كَانَ, placed first", "kâne'nin öne alınmış haberine"))), NOUN("شَيْخٌ", "shaykh", "ismk"),
  VERB("يَتَعَاطَى", "taata", "ua", g=["naqis-verbs"], form="form-vi-verbs", hid="هُوَ", ref=FA, cl=NAAT_RAF), NOUN("النَّحْوَ", "nahw-grammar", "maful", p="،"),
  KANA("وَكَانَ", "m", ism="after", pre=("wa",)), PRON_J("لَهُ", "li", "هُ", KHM("خَبَرِ كَانَ مُقَدَّمًا", "predicate of كَانَ, placed first", "kâne'nin öne alınmış haberine"), ref=FA), NOUN("ابْنٌ", "ibn", "ismk", p=".")]),
 SEN(2, "He said to his son: «When you want to say something, lay it before your mind,", "Oğluna dedi ki: «Bir şey söylemek istediğinde onu aklına arz et,",
 [QALA_HID(FA, pre=("fa",), p=None), NOUN("لِابْنِهِ", "ibn", "majr", pre=("li",), enc="هِ", ref=FA, note=HG(hg("قَالَ", "said", "«kâle»ye")), p=":"),
  IDHA_SH(), VERB("أَرَدْتَ", "arada", "mta", g=["hollow-verbs"], form="form-iv-verbs", cl=IDHA_SHART), AN_M(("فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«أَرَدْتَ»", "the object of «want», in the seat of nasb", "«eradte»nin mef'ûlü, mahallen mansûb")),
  VERB("تَتَكَلَّمَ", "takallama", "us", form="form-v-verbs", hid="أَنْتَ", ref=SO), NOUN("بِشَيْءٍ", "shay", "majr", pre=("bi",), note=HG(hg("تَتَكَلَّمَ", "speak", "«tetekelleme»ye"))),
  VERB("فَاعْرِضْهُ", "arada-present", "amr", g=["imperative-amr"], enc="هُ", encref=TH, pre=("fa-jaw",), cl=JAWAB_IDHA), PREPT("عَلَى", "ala", hg("اعْرِضْ", "lay before", "«i'rıd»a")), NOUN("عَقْلِكَ", "aql", "majr", by="عَلَى", enc="كَ", ref=SO, p="،")]),
 SEN(3, "think about it as hard as you can until you have set it right, then bring the word out, set right.»", "bütün gayretinle üzerinde düşün; onu düzeltince de sözü düzgün olarak çıkar.»",
 [VERB("وَفَكِّرْ", "fakkara", "amr", g=["imperative-amr"], form="form-ii-verbs", pre=("wa",)), IT(TH, hg("فَكِّرْ", "think", "«fekkir»e")), NOUN("بِجُهْدِكَ", "juhd-effort", "majr", pre=("bi",), enc="كَ", ref=SO, note=HG(hg("فَكِّرْ", "think", "«fekkir»e")), p="،"),
  HATTA_JARR(), VERB("تُقَوِّمَهُ", "qawwama", "ushatta", form="form-ii-verbs", hid="أَنْتَ", ref=SO, enc="هُ", encref=TH), THUMMA(),
  VERB("أَخْرِجِ", "akhraja", "amr", g=["imperative-amr"], form="form-iv-verbs", note=("، وَحُرِّكَ بِالْكَسْرِ لِالْتِقَاءِ السَّاكِنَيْنِ", "; it takes a kasra because two quiescents meet", "; iki sâkin karşılaştığı için kesrelendi")), NOUN("الْكَلِمَةَ", "kalima", "maful"), NOUN("مُقَوَّمَةً", "muqawwam-ant", "hal", p=".")]),
]
S2 = [
 SEN(1, "One winter's day, while the two were sitting and the fire was blazing,", "Kışın bir gün ikisi oturuyor, ateş de yanıyorken,",
 [PART("فَبَيْنَمَا", "baynama", "ظَرْفُ زَمَانٍ مَنْصُوبٌ مُتَعَلِّقٌ بِـ«وَقَعَتْ»، وَ«مَا» فِيهِ زَائِدَةٌ كَافَّةٌ عَنِ الْإِضَافَةِ.", "«While» — an adverb of time in nasb, hanging on «fell», with an extra مَا that keeps it from annexing.", "«iken» — «veka'at»e müteallik zaman zarfı, mansûb; zâid «mâ» onu izâfetten alıkoyar.", ["maful-fih"], pre=("fa-isti",), pos="noun"),
  ANTA("هُمَا", "huma", ("الْأَبِ وَالِابْنِ", "father and son", "baba ile oğul")), NOUN("جَالِسَانِ", "jalis-sitting", "khabar", sign="du"), PREPT("فِي", "fi", hg("جَالِسَانِ", "sitting", "«câlisân»a")), NOUN("بَعْضِ", "bad", "majr", by="فِي", mudaf=True), NOUN("الْأَيَّامِ", "yawm", "mi"),
  PREPT("فِي", "fi", hg("جَالِسَانِ", "sitting", "«câlisân»a")), NOUN("الشِّتَاءِ", "shita", "majr", by="فِي"),
  NOUN("وَالنَّارُ", "nar", "mubt", pre=("wa-hal",)), VERB("تَتَّقِدُ", "ittaqada", "u", g=["mithal-verbs"], form="form-viii-verbs", hid="هِيَ", ref=("النَّارِ", "the fire", "ateş"), cl=ADD(KH_MUB_CL, (" — وَالْجُمْلَةُ الِاسْمِيَّةُ فِي مَحَلِّ نَصْبٍ حَالٌ", "; the whole sentence is a ḥāl, in the seat of nasb", "; isim cümlesi hâl olarak mahallen mansûb")), p="،")]),
 SEN(2, "a spark fell on a silk cloak that was on the father, who did not notice, while the son could see it.", "babanın üstündeki ipek cübbeye bir kıvılcım düştü; baba farkında değildi, oğlu ise görüyordu.",
 [VERB("وَقَعَتْ", "waqaa", "mt", g=["mithal-verbs"], doer_after=True), NOUN("شَرَارَةٌ", "sharara", "fail"), PREPT("فِي", "fi", hg("وَقَعَتْ", "fell", "«veka'at»e")), NOUN("جُبَّةِ", "jubba", "majr", by="فِي", mudaf=True), NOUN("خَزٍّ", "khazz", "mi"),
  KANA("كَانَتْ", "mt", ism=("هِيَ", JB), cl=NAAT_JARR), PREPT("عَلَى", "ala", KHM("خَبَرِ كَانَ", "predicate of كَانَ", "kâne'nin haberine")), NOUN("الْأَبِ", "ab", "majr", by="عَلَى"),
  HUWA("وَهُوَ", pre=("wa-hal",), ref=FA, extra=HAL_WAW), NOUN("غَافِلٌ", "ghafil", "khabar"), NOUN("وَالِابْنُ", "ibn", "mubt", pre=("wa-hal",)),
  VERB("يَرَاهُ", "raa", "ua", g=["naqis-verbs", "mahmuz-verbs"], hid="هُوَ", ref=SO, enc="هُ", encref=("مَا وَقَعَ", "what had happened", "olan şey"), cl=KH_MUB_CL, p=".")]),
 SEN(3, "He was silent for a while, thinking; then he said: «Father, I want to say something: do you give me leave?»", "Bir süre susup düşündü; sonra dedi ki: «Babacığım, bir şey söylemek istiyorum; izin verir misin?»",
 [VERB("فَسَكَتَ", "sakata", "m", hid="هُوَ", ref=SO, pre=("fa",)), NOUN("سَاعَةً", "saa-hour", "zarf", note=(" — مُتَعَلِّقٌ بِـ«سَكَتَ»", " — it hangs on «was silent»", " — «sekete»ye müteallik")), VERB("يُفَكِّرُ", "fakkara", "u", form="form-ii-verbs", hid="هُوَ", ref=SO, cl=HALCL), THUMMA(), QALA_HID(SO),
  YA(), tok("أَبَتِ", "ab", "noun", ["vocative-munada", "ya-al-mutakallim", "idafa-definiteness"], "مُنَادًى مُضَافٌ مَنْصُوبٌ بِفَتْحَةٍ مُقَدَّرَةٍ، وَالتَّاءُ عِوَضٌ عَنْ يَاءِ الْمُتَكَلِّمِ الْمَحْذُوفَةِ، وَالْكَسْرَةُ دَلِيلُ الْيَاءِ.",
   "«O my father» — a vocative annexed to the speaker's ya, in nasb by an estimated fatḥa; the ta stands in for the dropped ya, and the kasra is its trace.", "«babacığım» — mütekellim yâsına muzâf münâdâ, takdîrî fetha ile mansûb; tâ düşen yânın yerini tutar, kesre onun izidir.", punct="،"),
  VERB("أُرِيدُ", "arada", "u", g=["hollow-verbs"], form="form-iv-verbs", hid="أَنَا", ref=SO, cl=MAQUL), AN_M(("فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«أُرِيدُ»", "the object of «want», in the seat of nasb", "«ürîdü»nün mef'ûlü, mahallen mansûb")), VERB("أَقُولَ", "qala", "us", g=["hollow-verbs"], hid="أَنَا", ref=SO), NOUN("شَيْئًا", "shay", "maful", p="،"),
  VERB("فَتَأْذَنُ", "adhina", "u", g=["mahmuz-verbs"], hid="أَنْتَ", ref=FA, note=(" — وَهَمْزَةُ الِاسْتِفْهَامِ مُقَدَّرَةٌ", " — the question hamza is understood", " — soru hemzesi takdîrîdir"), pre=("fa-isti",)), PRON_J("لِي", "li", "ي", hg("تَأْذَنُ", "give leave", "«te'zenü»ye"), ref=SO), IT(TH, hg("تَأْذَنُ", "give leave", "«te'zenü»ye"), p="؟")]),
 SEN(4, "His father said: «If it is right, speak.» He said: «I think it right.» He said: «Say it.»", "Babası: «Doğru bir şeyse konuş» dedi. «Doğru olduğunu görüyorum» dedi. «Söyle» dedi.",
 [QALA_AFTER(), NOUN("أَبُوهُ", "ab", "fail", sign="5", enc="هُ", ref=SO, p=":"), PART("إِنْ", "in-shartiyya", "حَرْفُ شَرْطٍ جَازِمٌ مَبْنِيٌّ عَلَى السُّكُونِ، وَفِعْلُ الشَّرْطِ مَحْذُوفٌ مَعَ اسْمِهِ تَقْدِيرُهُ: إِنْ كَانَ.", "إِنْ «if», a particle of condition that gives jazm; its verb is left out with its noun: «if it is».", "«İn» şart ve cezm harfi; şart fiili ismiyle birlikte mahzûftur: «eğer … ise».", ["in-shartiyya", "hadhf-wa-taqdir"]),
  NOUN("حَقًّا", "haqq", "khk", note=(" (خَبَرُ «كَانَ» الْمَحْذُوفَةِ مَعَ اسْمِهَا)", " (of the كَانَ left out with its noun)", " (ismiyle birlikte hazfedilen kâne'nin haberi)")), VERB("فَتَكَلَّمْ", "takallama", "amr", g=["imperative-amr"], form="form-v-verbs", pre=("fa-jaw",), cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ جَزْمٍ جَوَابُ الشَّرْطِ", "; the clause answers the condition, in the seat of jazm", "; cümle şartın cevabı, mahallen meczûm"), p="،"),
  QALA_HID(SO), VERB("أَرَاهُ", "raa", "ua", g=["naqis-verbs", "mahmuz-verbs", "zanna-wa-akhawatuha"], hid="أَنَا", ref=SO, enc="هُ", encref=TH, cl=MAQUL), NOUN("حَقًّا", "haqq", "maful2", p="،"),
  QALA_HID(FA, pre=("fa",)), VERB("قُلْ", "qala", "amr", g=["hollow-verbs", "imperative-amr"], cl=MAQUL, p=".")]),
 SEN(5, "He said: «I see something red.» He said: «And what is it?» He said: «A spark that has fallen on your cloak.»", "«Kırmızı bir şey görüyorum» dedi. «Nedir o?» dedi. «Cübbene düşmüş bir kıvılcım» dedi.",
 [QALA_HID(SO), INNA_P("إِنِّي", "inna", enc="ي", ref=SO), VERB("أَرَى", "raa", "ua", g=["naqis-verbs", "mahmuz-verbs"], hid="أَنَا", ref=SO, cl=KH_INNA_CL), NOUN("شَيْئًا", "shay", "maful"), NOUN("أَحْمَرَ", "ahmar", "naat", "nasb", of=("شَيْئًا", "something", "bir şey"), dipt="wasf", p="،"),
  QALA_HID(FA), PART("وَمَا", "ma-istifham", "اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ خَبَرٌ مُقَدَّمٌ.", "«what?», a question noun built on sukūn, the predicate placed first, in the seat of raf'.", "«ne?» — soru ismi, sükûn üzere mebnî, öne alınmış haber olarak mahallen merfû.", ["al-istifham", "mubtada-khabar"], pre=("wa",), pos="pron"),
  ANTA("هُوَ", "huwa", TH, p="؟"), QALA_HID(SO), NOUN("شَرَارَةٌ", "sharara", "khmh", note=(" تَقْدِيرُهُ: هُوَ", ": «it is …»", ": «o, …»")), VERB("وَقَعَتْ", "waqaa", "mt", g=["mithal-verbs"], hid="هِيَ", ref=SP, cl=NAAT_RAF), PREPT("فِي", "fi", hg("وَقَعَتْ", "fallen", "«veka'at»e")), NOUN("جُبَّتِكَ", "jubba", "majr", by="فِي", enc="كَ", ref=FA, p=".")]),
 SEN(6, "The father looked at his cloak: a piece of it had already burned.", "Baba cübbesine baktı; bir parçası çoktan yanmıştı.",
 [VERB("فَنَظَرَ", "nazara", "m", doer_after=True, pre=("fa",)), NOUN("الْأَبُ", "ab", "fail"), PREPT("إِلَى", "ila", hg("نَظَرَ", "looked", "«nazara»ya")), NOUN("جُبَّتِهِ", "jubba", "majr", by="إِلَى", enc="هِ", ref=FA),
  PART("وَقَدِ", "qad", "حَرْفُ تَحْقِيقٍ مَبْنِيٌّ عَلَى السُّكُونِ، وَحُرِّكَ بِالْكَسْرِ لِالْتِقَاءِ السَّاكِنَيْنِ — وَالْجُمْلَةُ بَعْدَهُ فِي مَحَلِّ نَصْبٍ حَالٌ.", "قَدْ, the particle of assurance, with a kasra because two quiescents meet; the clause after it is a ḥāl, in the seat of nasb.", "«Kad» tahkîk harfi, iki sâkin karşılaştığı için kesreli; sonrasındaki cümle hâl olarak mahallen mansûb.", ["qad-harf", "hal"], pre=("wa-hal",)),
  VERB("احْتَرَقَ", "ihtaraqa", "m", form="form-viii-verbs", doer_after=True), PRON_J("مِنْهَا", "min", "هَا", KHM("حَالٍ مِنْ «قِطْعَةٌ»", "ḥāl of «a piece», placed before it", "«kıt'atün»ün öne geçmiş hâline"), ref=JB), NOUN("قِطْعَةٌ", "qita", "fail", p=".")]),
 SEN(7, "He said to his son: «Why did you not tell me quickly?»", "Oğluna: «Bana niçin hemen söylemedin?» dedi.",
 [QALA_HID(FA, pre=("fa",), p=None), NOUN("لِلِابْنِ", "ibn", "majr", pre=("li",), note=HG(hg("قَالَ", "said", "«kâle»ye")), p=":"), LIMA(), LAM_J(), VERB("تُعْلِمْنِي", "alama-inform", "uj", form="form-iv-verbs", hid="أَنْتَ", ref=SO, enc="نِي", encref=FA, cl=MAQUL),
  NOUN("سَرِيعًا", "sari", "nmm", "nasb", note=(" — نَعْتٌ لِمَصْدَرٍ مَحْذُوفٍ: إِعْلَامًا سَرِيعًا", " — it describes an omitted maṣdar: «a quick telling»", " — mahzûf masdarın na'tı: «i'lâmen serîan»"), p="؟")]),
 SEN(8, "He said: «I thought about it as you told me; then I set the words right, and spoke.»", "Dedi ki: «Bana emrettiğin gibi üzerinde düşündüm; sonra sözü düzelttim ve konuştum.»",
 [QALA_HID(SO), VERB("فَكَّرْتُ", "fakkara", "mtu", form="form-ii-verbs", cl=MAQUL), IT(TH, hg("فَكَّرْتُ", "thought", "«fekkertü»ye")),
  PART("كَمَا", "kama", "الْكَافُ حَرْفُ جَرٍّ لِلتَّشْبِيهِ، وَمَا مَصْدَرِيَّةٌ — وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ جَرٍّ، مُتَعَلِّقٌ بِنَعْتٍ لِمَصْدَرٍ مَحْذُوفٍ.", "«just as» — the kaf is a jarr letter of likeness, مَا makes a maṣdar of what follows, in the seat of jarr; the phrase describes an omitted maṣdar («a thinking like…»).", "«gibi» — kâf teşbîh için cer harfi, «mâ» masdariyyedir; masdar mahallen mecrûr, mahzûf masdarın na'tına müteallik.", ["huruf-jarr"]),
  VERB("أَمَرْتَنِي", "amara-command", "mta", g=["mahmuz-verbs"], enc="نِي", encref=SO, p="،"), THUMMA(), VERB("قَوَّمْتُ", "qawwama", "mtu", form="form-ii-verbs"), NOUN("الْكَلَامَ", "kalam", "maful"), VERB("وَتَكَلَّمْتُ", "takallama", "mtu", form="form-v-verbs", pre=("wa",)), IT(TK, hg("تَكَلَّمْتُ", "spoke", "«tekellemtü»ye"), p=".")]),
 SEN(9, "Then his father swore an oath of divorce that he would never speak of grammar again.", "Bunun üzerine babası, bir daha asla nahivden söz etmeyeceğine talâk üzerine yemin etti.",
 [VERB("فَحَلَفَ", "halafa", "m", doer_after=True, pre=("fa",)), NOUN("أَبُوهُ", "ab", "fail", sign="5", enc="هُ", ref=SO), NOUN("بِالطَّلَاقِ", "talaq", "majr", pre=("bi",), note=HG(hg("حَلَفَ", "swore", "«halefe»ye"))),
  AN_M(("فِي مَحَلِّ جَرٍّ بِـ«عَلَى» مَحْذُوفَةٍ", "in the seat of jarr after an omitted عَلَى", "hazfedilmiş «alâ» ile mahallen mecrûr")), LA_NAFIYA(), VERB("يَتَكَلَّمَ", "takallama", "us", form="form-v-verbs", hid="هُوَ", ref=FA), NOUN("بِالنَّحْوِ", "nahw-grammar", "majr", pre=("bi",), note=HG(hg("يَتَكَلَّمَ", "speak", "«yetekelleme»ye"))), NOUN("أَبَدًا", "abadan", "zarf", note=(" — مُتَعَلِّقٌ بِـ«يَتَكَلَّمَ»", " — it hangs on «speak»", " — «yetekelleme»ye müteallik"), p=".")]),
]
NEW = {
 "sijistan": NP("سِجِسْتَان", "Sijistān (Sīstān) — a land in the east of old Persia", "Sicistan (Sîstân) — eski İran'ın doğusunda bir ülke", level=3),
 "shita": NN("شِتَاء", "ش ت و", "winter", "kış", level=1),
 "ihtaraqa": NV("اِحْتَرَقَ", "ح ر ق", "VIII", "to burn, to be burned", "yanmak", level=2),
}
V_NEW = {"ihtaraqa": SG.derived(SG.B8, SG.W8, "َ", "اِحْتَرَق", "حْتَرِق", "اِحْتَرِق", "اِحْتِرَاق", "مُحْتَرِق", None, None, None, "لَازِمٌ: احْتَرَقَ الشَّيْءُ: أَكَلَتْهُ النَّارُ.")}
GLOSS_HERE = {"taata": ("to busy oneself with, to practise (Form VI)", "uğraşmak, meşgul olmak (tefâul)"), "arada-present": ("to lay (a thing) before (عَلَى)", "(bir şeyi) arz etmek, önüne koymak («alâ» ile)"), "waqaa": ("to fall", "düşmek"), "haqq": ("right, true", "doğru, hak"), "bad": ("some; (of a plural) one of", "bazı; (çoğula muzâf) -den biri"),
              "muqawwam-ant": ("set right, made straight", "düzeltilmiş, doğrultulmuş"), "qawwama": ("to set right, to straighten (Form II)", "düzeltmek, doğrultmak (tef'îl)"), "saa-hour": ("a while, a moment", "bir süre, bir an"), "sari": ("quick; quickly", "çabuk"), "kalam": ("speech, words", "söz, konuşma")}
CHAPS = [S1, S2]
MANIFEST = manifest376(SLUG, 4, {"ar": "الشَّيْخُ وَالنَّحْوُ", "en": "The Old Man and Grammar", "tr": "Yaşlı Adam ile Nahiv"},
    {"ar": "فَكَّرَ حَتَّى احْتَرَقَتِ الْجُبَّةُ", "en": "He set his sentence right while the cloak burned", "tr": "Cümlesini düzeltirken cübbe yandı"},
    "hamqa", ("ص ١٨٩ (صَفْحَةُ الشَّامِلَةِ ١٧٧)", "p. 189 (Shamela p. 177)", "s. 189 (Şâmile s. 177)"),
    ("مِنْ «كَانَ بِسِجِسْتَانَ شَيْخٌ» إِلَى «لَا يَتَكَلَّمَ بِالنَّحْوِ أَبَدًا»", "one whole tale, from «كان بسجستان شيخ يتعاطى النحو» to «بالنحو أبدا»", "«كان بسجستان شيخ يتعاطى النحو»den «بالنحو أبدا»ya kadar tam bir hikâye"),
    vow="none", kept=[("«أَنْ لَا» مَفْصُولَتَيْنِ", "«أن لا» written apart", "«أن لا» ayrı yazılı")],
    hoca=[("the father's oath is one of divorce; the word is glossed plainly", "babanın yemini talâk üzerinedir; kelime açıkça tercüme edildi"),
          ("«بجهدك» read جُهْدِكَ (your effort); جَهْدِكَ is possible", "«بجهدك» جُهْدِكَ (gayretin) okundu; جَهْدِكَ de mümkündür"),
          ("«فتأذن» in raf', a question without its hamza; nasb after fāʾ is possible", "«فتأذن» hemzesiz soru olarak merfû okundu; fâdan sonra nasb da mümkündür")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE, V_NEW=V_NEW)
