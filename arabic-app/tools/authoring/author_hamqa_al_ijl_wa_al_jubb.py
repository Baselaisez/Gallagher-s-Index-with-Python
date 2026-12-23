"""Author content/samples/hamqa-al-ijl-wa-al-jubb — the calf with its head in the jar, and the village teacher (v376-STO).

RECEIVED TEXT, VERBATIM: Ibn al-Jawzī, Akhbār al-Ḥamqā wa-l-Mughaffalīn (Shamela 11068), p. 152 (Shamela p. 140): research/sources/hamqa-al-ijl-wa-al-jubb-src.txt.
Run: python3 tools/authoring/author_hamqa_al_ijl_wa_al_jubb.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stories376_common import *

SLUG = "hamqa-al-ijl-wa-al-jubb"
VIL = ("الْقَرَوِيِّ", "the villager", "köylü"); CALF = ("الْعِجْلِ", "the calf", "buzağı"); TCH = ("الْمُعَلِّمِ", "the teacher", "muallim"); HD = ("الرَّأْسِ", "the head", "baş"); EV = ("الْوَاقِعَةِ", "the mishap", "hâdise")
TITLES = [{"ar": "الْعِجْلُ وَالْجُبُّ", "en": "The Calf and the Water Jar", "tr": "Buzağı ile Su Küpü"}]
def JAR(p=None): return NOUN("الْجُبِّ", "jubb-jar", "majr", by="فِي", p=p)
S1 = [
 SEN(1, "There was with us in Khurāsān a villager, and he had a calf.", "Horasan'da bizim orada bir köylü vardı; bir de buzağısı vardı.",
 [KANA("كَانَ", "m", ism="after"), NOUN("عِنْدَنَا", "inda", "zarf", enc="نَا", ref=("الْمُتَكَلِّمِينَ", "the teller and his people", "anlatan ve kavmi"), note=(" — مُتَعَلِّقٌ بِمَحْذُوفٍ خَبَرِ كَانَ مُقَدَّمًا", " — it hangs on the omitted predicate of كَانَ, placed first", " — kâne'nin öne alınmış mahzûf haberine müteallik")),
  NAME("بِخُرَاسَانَ", "khurasan", "majr", dipt="ujma", pre=("bi",), note=HG(KHM("خَبَرِ كَانَ", "predicate of كَانَ", "kâne'nin haberine"))), NOUN("إِنْسَانٌ", "insan", "ismk"), NOUN("قَرَوِيٌّ", "qarawi", "naat", "raf", of=("إِنْسَانٌ", "a man", "insan")),
  KANA("فَكَانَ", "m", ism="after", pre=("fa",)), PRON_J("لَهُ", "li", "هُ", KHM("خَبَرِ كَانَ مُقَدَّمًا", "predicate of كَانَ, placed first", "kâne'nin öne alınmış haberine"), ref=VIL), NOUN("عِجْلٌ", "ijl", "ismk", p="،")]),
 SEN(2, "It went into his house and put its head into the water jar to drink,", "Buzağı eve girdi, su içmek için başını su küpüne soktu;",
 [VERB("فَدَخَلَ", "dakhala", "m", hid="هُوَ", ref=CALF, pre=("fa",)), NOUN("دَارَهُ", "dar", "maful", enc="هُ", ref=VIL), VERB("وَأَدْخَلَ", "adkhala", "m", form="form-iv-verbs", hid="هُوَ", ref=CALF, pre=("wa",)), NOUN("رَأْسَهُ", "ras", "maful", enc="هُ", ref=CALF),
  PREPT("فِي", "fi", hg("أَدْخَلَ", "put into", "«edhale»ye")), NOUN("جُبِّ", "jubb-jar", "majr", by="فِي", mudaf=True), NOUN("الْمَاءِ", "ma", "mi"),
  VERB("لِيَشْرَبَ", "shariba", "uslam", g=["lam-taleel"], hid="هُوَ", ref=CALF, pre=("li-taleel",), cl=(" — وَالْجَارُّ وَالْمَصْدَرُ الْمُؤَوَّلُ مُتَعَلِّقَانِ بِـ«أَدْخَلَ»", "; the lam and the maṣdar hang on «put into»", "; lâm ile masdar «edhale»ye müteallik"), p="،")]),
 SEN(3, "and its head stayed in the jar.", "başı da küpte kaldı.",
 [VERB("فَبَقِيَ", "baqiya", "m", g=["naqis-verbs"], doer_after=True, pre=("fa",)), NOUN("رَأْسُهُ", "ras", "fail", enc="هُ", ref=CALF), PREPT("فِي", "fi", hg("بَقِيَ", "stayed", "«bakıye»ye")), JAR(".")]),
 SEN(4, "The man worked at its head to get it out of the jar, and could not.", "Adam başını küpten çıkarmak için uğraşıp durdu, ama çıkaramadı.",
 [tok("فَجَعَلَ", "jaala", "verb", ["afal-al-muqaraba", "kana-wa-akhawatuha"], "الْفَاءُ عَاطِفَةٌ، وَفِعْلٌ مَاضٍ مِنْ أَفْعَالِ الشُّرُوعِ مَبْنِيٌّ عَلَى الْفَتْحِ، وَاسْمُهُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى الْقَرَوِيِّ.",
      "The fa conjoins; «he began», a verb of starting, past, built on fatḥa; its noun is the hidden «he» (the villager).", "Fâ atıf harfi; «başladı» — şurû' fiili, fetha üzere mebnî mâzî; ismi gizli «hüve» (köylü).", segments=[seg("فَ", "fa", "conj"), seg("جَعَلَ", "jaala", "verb")]),
  VERB("يُعَالِجُ", "alaja", "u", form="form-iii-verbs", hid="هُوَ", ref=VIL, cl=KH_FIL), NOUN("رَأْسَهُ", "ras", "maful", enc="هُ", ref=CALF),
  VERB("لِيُخْرِجَهُ", "akhraja", "uslam", g=["lam-taleel"], form="form-iv-verbs", hid="هُوَ", ref=VIL, enc="هُ", encref=HD, pre=("li-taleel",), cl=(" — وَالْجَارُّ وَالْمَصْدَرُ الْمُؤَوَّلُ مُتَعَلِّقَانِ بِـ«يُعَالِجُ»", "; the lam and the maṣdar hang on «worked at»", "; lâm ile masdar «yuâlicü»ye müteallik")),
  PREPT("مِنَ", "min", hg("يُخْرِجَ", "get out", "«yuhrice»ye")), NOUN("الْجُبِّ", "jubb-jar", "majr", by="مِنْ"), LAM_J(pre=("fa",)), VERB("يَقْدِرْ", "qadara-able", "uj", hid="هُوَ", ref=VIL, p="،")]),
 SEN(5, "So he sent for the village teacher and said: «A mishap has happened.»", "Bunun üzerine köyün muallimini çağırttı ve: «Bir hâdise oldu» dedi.",
 [VERB("فَاسْتَحْضَرَ", "istahdara", "m", form="form-x-verbs", hid="هُوَ", ref=VIL, pre=("fa",)), NOUN("مُعَلِّمَ", "muallim", "maful", mudaf=True), NOUN("الْقَرْيَةِ", "qarya", "mi"), QALA_HID(VIL, pre=("fa",)), QAD(),
  VERB("وَقَعَتْ", "waqaa", "mt", g=["mithal-verbs"], doer_after=True, cl=MAQUL), NOUN("وَاقِعَةٌ", "waqia-event", "fail", p=".")]),
 SEN(6, "He said: «What is it?»", "Muallim: «Nedir o?» dedi.",
 [QALA_HID(TCH), PART("فَمَا", "ma-istifham", "مَا اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ خَبَرٌ مُقَدَّمٌ.", "«what?», a question noun built on sukūn, the predicate placed first, in the seat of raf'.", "«ne?» — soru ismi, sükûn üzere mebnî, öne alınmış haber olarak mahallen merfû.", ["al-istifham", "mubtada-khabar"], pre=("fa-fas",), pos="pron"),
  PART("هِيَ", "hiya", "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ مُؤَخَّرٌ، يَعُودُ عَلَى الْوَاقِعَةِ.", "A detached pronoun, built on fatḥa, the mubtadaʾ placed after, in the seat of raf' (the mishap).", "Munfasıl zamir, fetha üzere mebnî, sona kalmış mübtedâ olarak mahallen merfû (hâdise).", ["mubtada-khabar", "al-mabni-wal-mudmar"], pos="pron", p="؟")]),
 SEN(7, "He brought him in and showed him the calf.", "Köylü onu getirip buzağıyı gösterdi.",
 [VERB("فَأَحْضَرَهُ", "ahdara", "m", form="form-iv-verbs", hid="هُوَ", ref=VIL, enc="هُ", encref=TCH, pre=("fa",)), VERB("وَأَرَاهُ", "ara", "ma", g=["naqis-verbs", "mafulayn"], form="form-iv-verbs", hid="هُوَ", ref=VIL, enc="هُ", encref=TCH, pre=("wa",)), NOUN("الْعِجْلَ", "ijl", "maful2", p=".")]),
 SEN(8, "He said: «I will set you free of this. Give me a knife.»", "Muallim dedi ki: «Seni ben kurtarırım; bana bir bıçak ver.»",
 [QALA_HID(TCH, pre=("fa",)), HUWA("أَنَا", ref=TCH, lex="ana"), VERB("أُخَلِّصُكَ", "khallasa", "u", form="form-ii-verbs", hid="أَنَا", ref=TCH, enc="كَ", encref=VIL, cl=KH_MUB_CL, p="،"),
  VERB("أَعْطِنِي", "aata", "amr-ilal", g=["naqis-verbs", "mafulayn", "imperative-amr"], form="form-iv-verbs", enc="نِي", encref=TCH), NOUN("سِكِّينًا", "sikkin", "maful2", p=".")]),
 SEN(9, "He slaughtered the calf, and its head fell into the jar; then he took a stone and broke the jar.", "Buzağıyı kesti, başı küpün içine düştü; sonra bir taş aldı ve küpü kırdı.",
 [VERB("فَذَبَحَ", "dhabaha", "m", hid="هُوَ", ref=TCH, pre=("fa",)), NOUN("الْعِجْلَ", "ijl", "maful"), VERB("فَوَقَعَ", "waqaa", "m", g=["mithal-verbs"], doer_after=True, pre=("fa",)), NOUN("رَأْسُهُ", "ras", "fail", enc="هُ", ref=CALF), PREPT("فِي", "fi", hg("وَقَعَ", "fell", "«veka'a»ya")), JAR("،"),
  VERB("وَأَخَذَ", "akhadha", "m", g=["mahmuz-verbs"], hid="هُوَ", ref=TCH, pre=("wa",)), NOUN("حَجَرًا", "hajar", "maful"), VERB("وَكَسَرَ", "kasara", "m", hid="هُوَ", ref=TCH, pre=("wa",)), NOUN("الْجُبَّ", "jubb-jar", "maful", p=".")]),
 SEN(10, "The villager said: «God bless you! You have killed the calf and broken the jar.»", "Köylü dedi ki: «Allah senden razı olsun! Buzağıyı da öldürdün, küpü de kırdın.»",
 [QALA_AFTER(pre=("fa",)), NOUN("الْقَرَوِيُّ", "qarawi", "fail", p=":"), VERB("بَارَكَ", "baraka-bless", "m", form="form-iii-verbs", doer_after=True, cl=(" — وَالْجُمْلَةُ دُعَائِيَّةٌ فِي مَحَلِّ نَصْبٍ مَقُولُ الْقَوْلِ", "; the clause is a prayer, in the seat of nasb as what is said", "; duâ cümlesi, mekūlü'l-kavl olarak mahallen mansûb")),
  NAME("اللهُ", "allah", "fail"), PRON_J("فِيكَ", "fi", "كَ", hg("بَارَكَ", "bless", "«bâreke»ye"), ref=TCH, p="،"), VERB("قَتَلْتَ", "qatala", "mta"), NOUN("الْعِجْلَ", "ijl", "maful"), VERB("وَكَسَرْتَ", "kasara", "mta", pre=("wa",)), NOUN("الْجُبَّ", "jubb-jar", "maful", p=".")]),
]
NEW = {
 "qarawi": NN("قَرَوِيّ", "ق ر ي", "a villager (nisba of قَرْيَة)", "köylü (قَرْيَة'nin nisbesi)", level=2),
 "jubb-jar": NN("جُبّ", "ج ب ب", "a great water jar (the jar called حُبّ in other books); also: a deep well", "büyük su küpü (başka kitaplarda «حُبّ»); ayrıca: derin kuyu", level=3),
 "istahdara": NV("اِسْتَحْضَرَ", "ح ض ر", "X", "to send for, to have (someone) come", "çağırtmak, getirtmek", level=4),
 "waqia-event": NN("وَاقِعَة", "و ق ع", "a mishap, an event that has befallen", "başa gelen hâdise, vak'a", level=3),
}
V_NEW = {
 "istahdara": SG.derived(SG.B10, SG.W10, "َ", "اِسْتَحْضَر", "سْتَحْضِر", "اِسْتَحْضِر", "اِسْتِحْضَار", "مُسْتَحْضِر", "مُسْتَحْضَر", "اُسْتُحْضِرَ", "يُسْتَحْضَرُ", "اِسْتَحْضَرَهُ: طَلَبَ حُضُورَهُ."),
}
GLOSS_HERE = {"alaja": ("to work at, to struggle with (Form III)", "uğraşmak, çabalamak (müfâale)"), "ara": ("to show (someone something) (Form IV of رَأَى)", "(birine bir şeyi) göstermek (رَأَى'nın if'âli)"), "dhabaha": ("to slaughter", "kesmek, boğazlamak"), "waqaa": ("to happen; to fall", "olmak, vâki olmak; düşmek")}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 3, TITLES[0],
    {"ar": "مُعَلِّمُ الْقَرْيَةِ يَحُلُّ الْمُشْكِلَةَ", "en": "The village teacher solves the problem", "tr": "Köyün muallimi meseleyi çözüyor"},
    "hamqa", ("ص ١٥٢ (صَفْحَةُ الشَّامِلَةِ ١٤٠)", "p. 152 (Shamela p. 140)", "s. 152 (Şâmile s. 140)"),
    ("مِنْ «كَانَ عِنْدَنَا بِخُرَاسَانَ» إِلَى «وَكَسَرْتَ الْجُبَّ»", "one whole tale, from «كان عندنا بخراسان إنسان قروي» to «وكسرت الجب»", "«كان عندنا بخراسان إنسان قروي»den «وكسرت الجب»e kadar tam bir hikâye"),
    vow="none", left=("قَبْلَهُ ذِكْرُ الرَّاوِي: «عَنْ أَبِي الْفَتْحِ مُحَمَّدِ بْنِ أَحْمَدَ الْحُرَيْمِيِّ قَالَ»", "the teller's name stands before it: «عن أبي الفتح محمد بن أحمد الحريمي قال»", "önünde râvînin adı vardır: «عن أبي الفتح محمد بن أحمد الحريمي قال»"),
    hoca=[("«جب» is read جُبّ as printed; the water jar is commonly called حُبّ (with ḥāʾ), and the dot may be a copyist's", "«جب» baskıdaki gibi جُبّ okundu; su küpünün yaygın adı (hâ ile) حُبّ'dür, nokta müstensihten olabilir")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE, V_NEW=V_NEW)
