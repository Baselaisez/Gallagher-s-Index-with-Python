"""Author content/samples/mathal-ajall-min-al-harsh — «هَذَا أَجَلُّ مِنَ الْحَرْشِ», the lizard's lesson (v376-STO).

RECEIVED TEXT, VERBATIM: Abū ʿUbayd al-Bakrī, Faṣl al-maqāl (Shamela 1025), 1:471 (Shamela p. 483): research/sources/mathal-ajall-min-al-harsh-src.txt.
Run: python3 tools/authoring/author_mathal_ajall_min_al_harsh.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stories376_common import *

SLUG = "mathal-ajall-min-al-harsh"
DB = ("الضَّبِّ", "the lizard", "keler"); SON = ("وَلَدِ الضَّبِّ", "the lizard's young", "kelerin yavrusu"); HU = ("الْحَارِشِ", "the hunter", "avcı"); DIG = ("الْحَافِرِ", "the digger", "kazıcı")
TITLES = [{"ar": "هَذَا أَجَلُّ مِنَ الْحَرْشِ", "en": "Worse than the Hunter's Hand", "tr": "Bu, Avcıdan da Beter"}]
def KADHA(p=None): return PART("كَذَا", "kadha", "كِنَايَةٌ مَبْنِيَّةٌ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ.", "«such-and-such», a word standing for what is not said, built, in the seat of nasb as the object.", "«Şöyle şöyle», söylenmeyenin yerini tutan kinâye; mebnî, mahallen mansûb mef'ûlün bih.", ["maful-bihi"], p=p, pos="pron")
def DO(cl, p=None): return [VERB("فَافْعَلْ", "faala", "amr", g=["imperative-amr"], pre=("fa-jaw",), cl=cl), KADHA(p)]
S1 = [
 SEN(1, "The Arabs tell that the lizard, while one day he was advising his young and saying:", "Araplar anlatır ki keler bir gün yavrusuna öğüt verirken ve şöyle derken:",
 [VERB("تَزْعُمُ", "zaama-claim", "u", doer_after=True), NAME("الْعَرَبُ", "arab-people", "fail"), INNA_P("أَنَّ", "anna", cl=(" — وَالْمَصْدَرُ الْمُؤَوَّلُ سَدَّ مَسَدَّ مَفْعُولَيْ «تَزْعُمُ»", "; the maṣdar it makes stands for the two objects of «tell»", "; oluşan masdar «tez'umu»nun iki mef'ûlünün yerini tutar")), NOUN("الضَّبَّ", "dabb", "isminna-anna"),
  tok("بَيْنَا", "bayna-a", "noun", ["maful-fih"], "ظَرْفُ زَمَانٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ، مُضَافٌ إِلَى الْجُمْلَةِ بَعْدَهُ، مُتَعَلِّقٌ بِمَا فِي «إِذَا» مِنْ مَعْنَى الْمُفَاجَأَةِ.", "«while», an adverb of time, built, in the seat of nasb, annexed to the sentence after it; it hangs on the sense of suddenness in إِذَا below.", "«iken», zaman zarfı, mebnî, mahallen mansûb, sonrasındaki cümleye muzâf; aşağıdaki «izâ»nın ansızlık anlamına müteallik."),
  HUWA("هُوَ", ref=DB), NOUN("يَوْمًا", "yawm", "zarf", note=(" — ظَرْفُ زَمَانٍ مُتَعَلِّقٌ بِـ«يُوصِي»", " — of time; it hangs on «advising»", " — zaman zarfı; «yûsî»ye müteallik")), VERB("يُوصِي", "awsa", "uy", g=["naqis-verbs"], form="form-iv-verbs", hid="هُوَ", ref=DB, cl=KH_MUB_CL), NOUN("وَلَدَهُ", "walad", "maful", enc="هُ", ref=DB),
  VERB("وَيَقُولُ", "qala", "u", g=["hollow-verbs"], hid="هُوَ", ref=DB, cl=QALA_W, pre=("wa",), p=":")]),
 SEN(2, "«My little son, when the hunter comes to you, do such-and-such;", "«Oğulcuğum, avcı sana geldiğinde şöyle şöyle yap;",
 [YA(), BUNAYYA("،"), IDHA_SH(), VERB("أَتَاكَ", "ata", "ma", g=["naqis-verbs", "mahmuz-verbs"], enc="كَ", encref=SON, doer_after=True, cl=IDHA_SHART), NOUN("الْحَارِشُ", "harish", "fail"), *DO(JAWAB_IDHA, "،")]),
 SEN(3, "and if the hunter does such-and-such, do such-and-such» —", "avcı şöyle yaparsa sen de şöyle yap» —",
 [PART("فَإِنْ", "in-shartiyya", "حَرْفُ شَرْطٍ جَازِمٌ مَبْنِيٌّ عَلَى السُّكُونِ.", "إِنْ «if», a particle of condition that gives jazm.", "«İn» şart ve cezm harfi.", ["in-shartiyya"], pre=("fa",)), VERB("فَعَلَ", "faala", "m", doer_after=True, cl=SHART_JAZM), NOUN("الْحَارِشُ", "harish", "fail"), KADHA(),
  *DO((" — وَالْجُمْلَةُ فِي مَحَلِّ جَزْمٍ جَوَابُ الشَّرْطِ", "; the clause answers the condition, in the seat of jazm", "; cümle şartın cevabı, mahallen meczûm"), "،")]),
 SEN(4, "there was a digger, digging away his burrow over him!", "bir de baktı, bir kazıcı üzerinden yuvasını kazıyor!",
 [PART("إِذَا", "idha-fujaiyya", "حَرْفُ مُفَاجَأَةٍ مَبْنِيٌّ عَلَى السُّكُونِ — وَالْجُمْلَةُ مِنْ «إِذَا» وَمَا قَبْلَهَا خَبَرُ «أَنَّ».", "إِذَا of surprise, a particle: «and there was …!» — with what goes before it, it completes the predicate of أَنَّ.", "Ansızlık bildiren «izâ», harf: «bir de baktı ki …!» — öncesiyle birlikte «enne»nin haberini tamamlar.", ["mawadi-irab-al-jumla"]),
  tok("بِحَافِرٍ", "bi", "prep", ["huruf-jarr", "mubtada-khabar"], "الْبَاءُ حَرْفُ جَرٍّ زَائِدٌ، وَحَافِرٍ مُبْتَدَأٌ مَرْفُوعٌ بِضَمَّةٍ مُقَدَّرَةٍ مَنَعَ مِنْ ظُهُورِهَا حَرَكَةُ حَرْفِ الْجَرِّ الزَّائِدِ.", "The ba is an extra jarr letter; «a digger» is the mubtadaʾ, in raf' by a ḍamma estimated behind the kasra of the extra letter.", "Bâ zâid cer harfi; «hâfirin» mübtedâ, zâid harfin kesresi yüzünden takdîrî damme ile merfû.", segments=[seg("بِ", "bi", "prep"), seg("حَافِرٍ", "hafir-digger", "noun")]),
  VERB("يَحْفِرُ", "hafara", "u", hid="هُوَ", ref=DIG, cl=KH_MUB_CL), PRON_J("عَنْهُ", "an", "هُ", hg("يَحْفِرُ", "digging", "«yahfiru»ya"), ref=DB), NOUN("جُحْرَهُ", "juhr", "maful", enc="هُ", ref=DB, p=".")]),
 SEN(5, "When the lizard's young heard the thud of the digging tool he said: «Father, is this the hunting?»", "Kelerin yavrusu kazma sesini duyunca: «Babacığım, avcılık dediğin bu mu?» dedi.",
 [LAMMA(), VERB("سَمِعَ", "samia", "m", doer_after=True, cl=LAMMA_SHART), NOUN("وَلَدُ", "walad", "fail", mudaf=True), NOUN("الضَّبِّ", "dabb", "mi"), NOUN("وَقْعَ", "waq-ant", "maful", mudaf=True), NOUN("الْمِحْفَارِ", "mihfar", "mi", p="،"),
  VERB("قَالَ", "qala", "m", g=["hollow-verbs"], hid="هُوَ", ref=SON, cl=JAWAB_LAMMA, p=":"), YA(),
  tok("أَبَتِي", "ab", "noun", ["vocative-munada", "ya-al-mutakallim", "idafa-definiteness"], "مُنَادًى مُضَافٌ مَنْصُوبٌ بِفَتْحَةٍ مُقَدَّرَةٍ، وَالتَّاءُ لِلتَّعْظِيمِ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ — كَذَا فِي الْمَطْبُوعِ، وَالْأَشْهَرُ: يَا أَبَتِ.", "«my father» — called and annexed, in nasb by an estimated fatḥa; the ta is one of respect, and the ya is the second term, in the seat of jarr — so the print; the usual form is يَا أَبَتِ.", "«babacığım» — muzâf münâdâ, takdîrî fetha ile mansûb; tâ saygı içindir; yâ mahallen mecrûr muzâfun ileyh — baskıda böyledir, yaygını «yâ ebeti»dir.", punct="،", segments=[seg("أَبَتِ", "ab", "noun"), seg("ي", "pron-1s", "pron")]),
  tok("أَهَذَا", "hadha", "pron", ["al-istifham", "mubtada-khabar", "asma-al-ishara-wa-sighuha"], "الْهَمْزَةُ حَرْفُ اسْتِفْهَامٍ، وَهَذَا اسْمُ إِشَارَةٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ.", "The hamza asks; «this», a demonstrative, built, in the seat of raf' as the mubtadaʾ.", "Hemze soru harfi; «hâzâ» işaret ismi, mebnî, mahallen merfû mübtedâ.", segments=[seg("أَ", "hamza-istifham", "part"), seg("هَذَا", "hadha", "pron")]),
  NOUN("الْحَرْشُ", "harsh-hunt", "khabar", note=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ مَقُولُ الْقَوْلِ", "; the sentence is what is said", "; cümle mekūlü'l-kavl"), p="؟")]),
 SEN(6, "He said: «My little son, this is worse than the hunting.»", "O da: «Oğulcuğum, bu, avcılıktan da büyüktür» dedi.",
 [QALA_HID(DB), YA(), BUNAYYA("،"), HADHA("فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ", "in the seat of raf' as the mubtadaʾ", "mahallen merfû mübtedâ", g=["mubtada-khabar"]), NOUN("أَجَلُّ", "ajall", "khabar", note=("، غَيْرُ مُنَوَّنٍ لِلْوَصْفِيَّةِ وَوَزْنِ الْفِعْلِ", " — no tanwin: an adjective on a verb's pattern", " — tenvinsiz: fiil vezninde vasıf")),
  PREPT("مِنَ", "min", hg("أَجَلُّ", "worse", "«ecellü»ye")), NOUN("الْحَرْشِ", "harsh-hunt", "majr", by="مِنْ", p=".")]),
]
NEW = {
 "harish": NN("حَارِش", "ح ر ش", "a hunter of lizards (he moves his hand at the burrow until the lizard comes out)", "keler avcısı (keler çıkıncaya kadar elini yuvasının ağzında oynatır)", level=4),
 "hafir-digger": NN("حَافِر", "ح ف ر", "a digger, one who digs", "kazıcı, kazan kişi", level=3),
 "mihfar": NN("مِحْفَار", "ح ف ر", "a digging tool, a pick", "kazma (âlet)", level=3),
 "harsh-hunt": NN("حَرْش", "ح ر ش", "hunting lizards by tricking them out of the burrow", "keleri kandırıp yuvasından çıkararak avlama", level=4),
}
GLOSS_HERE = {"zaama-claim": ("to tell (of a tale no one vouches for)", "(doğruluğu üstlenilmeyen bir şeyi) anlatmak"), "ajall": ("greater, graver (elative of جَلِيل)", "daha büyük, daha ağır («celîl»in ism-i tafdîli)"), "waq-ant": ("the thud, the fall of a blow", "vuruş sesi, darbenin inişi"), "kadha": ("such-and-such", "şöyle şöyle"), "awsa": ("to advise, to counsel", "öğüt vermek")}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 4, TITLES[0],
    {"ar": "يُقَالُ لِمَنْ خَافَ شَيْئًا فَوَقَعَ فِي أَشَدَّ مِنْهُ", "en": "Said when a person feared one thing and met something worse", "tr": "Bir şeyden korkarken daha büyüğüne düşen kimse için söylenir"},
    "bakri", ("١/٤٧١ (صَفْحَةُ الشَّامِلَةِ ٤٨٣)", "1:471 (Shamela p. 483)", "1:471 (Şâmile s. 483)"),
    ("مِنْ «تَزْعُمُ الْعَرَبُ أَنَّ الضَّبَّ» إِلَى «هَذَا أَجَلُّ مِنَ الْحَرْشِ»", "one whole tale, from «تزعم العرب أن الضب» to «هذا أجل من الحرش»", "«تزعم العرب أن الضب»dan «هذا أجل من الحرش»e kadar tam bir hikâye"),
    vow="none", kept=[("«يَا أَبَتِي» بِالْيَاءِ", "«يا أبتي» with its ya (the grammarians prefer «يَا أَبَتِ»)", "«يا أبتي» yâsıyla (nahivciler «يَا أَبَتِ»yi tercih eder)")],
    said=("of a person who feared one thing and then fell into something worse (al-Bakrī's own explanation, 1:471).", "bir şeyden korkarken daha ağırına düşen kimse için (Bekrî'nin kendi açıklaması, 1:471)."),
    hoca=[("«يا أبتي»: kept as printed; the ta and the ya together are called a weak usage by the grammarians", "«يا أبتي»: baskıdaki gibi bırakıldı; tâ ile yâyı birleştirmeye nahivciler zayıf bir kullanım der"),
          ("«إِذَا بِحَافِرٍ يَحْفِرُ»: the ba read as extra, «حَافِرٍ» a mubtadaʾ", "«إِذَا بِحَافِرٍ يَحْفِرُ»: bâ zâid, «حَافِرٍ» mübtedâ okundu"),
          ("«أَنَّ الضَّبَّ بَيْنَا هُوَ …»: its predicate taken as the whole sentence with إِذَا", "«أَنَّ الضَّبَّ بَيْنَا هُوَ …»: haberi, «izâ»lı cümlenin tamamı sayıldı")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE)
