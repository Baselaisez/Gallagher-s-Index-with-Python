"""Author content/samples/hamqa-al-sabi-ala-atiqihi — the man who looked for the boy on his own shoulder (v376-STO).

RECEIVED TEXT, VERBATIM: Ibn al-Jawzī, Akhbār al-Ḥamqā wa-l-Mughaffalīn (Shamela 11068), p. 179 (Shamela p. 167): research/sources/hamqa-al-sabi-ala-atiqihi-src.txt.
Run: python3 tools/authoring/author_hamqa_al_sabi_ala_atiqihi.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stories376_common import *

SLUG = "hamqa-al-sabi-ala-atiqihi"
MAN = ("الْمُغَفَّلِ", "the simpleton", "dalgın adam"); BOY = ("الصَّبِيِّ", "the boy", "çocuk"); ONE = ("الْإِنْسَانِ", "the passer-by", "o kişi"); WHO_ = ("«مَنْ»", "whoever", "«men»")
TITLES = [{"ar": "صَبِيٌّ عَلَى عَاتِقِهِ", "en": "The Boy on His Shoulder", "tr": "Omzundaki Çocuk"}]
def RED(p): return [PRON_J("عَلَيْهِ", "ala", "هِ", KHM("خَبَرٍ مُقَدَّمٍ", "predicate, placed first", "öne alınmış habere"), ref=BOY), NOUN("قَمِيصٌ", "qamis", "mubtm"),
                    NOUN("أَحْمَرُ", "ahmar", "naat", "raf", of=("قَمِيصٌ", "a shirt", "gömlek"), dipt="wasf", p=p)]
S1 = [
 SEN(1, "A simpleton went out of his house, and with him a boy in a red shirt.", "Dalgının biri evinden çıktı; yanında kırmızı gömlekli bir çocuk vardı.",
 [VERB("خَرَجَ", "kharaja", "m", doer_after=True), NOUN("بَعْضُ", "bad", "fail", mudaf=True), NOUN("الْمُغَفَّلِينَ", "mughaffal", "mi", sign="smp"), PREPT("مِنْ", "min", hg("خَرَجَ", "went out", "«harace»ye")), NOUN("مَنْزِلِهِ", "manzil", "majr", by="مِنْ", enc="هِ", ref=MAN),
  NOUN("وَمَعَهُ", "maa", "zarf", enc="هُ", ref=MAN, pre=("wa-hal",), note=(" — مُتَعَلِّقٌ بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ، وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ", " — it hangs on an omitted predicate, placed first; the sentence is a ḥāl, in the seat of nasb", " — öne alınmış mahzûf habere müteallik; cümle hâl olarak mahallen mansûb")),
  NOUN("صَبِيٌّ", "sabi-boy", "mubtm"), *RED("،")]),
 SEN(2, "He lifted him onto his shoulder; then he forgot him.", "Onu omzuna aldı, sonra unuttu.",
 [VERB("فَحَمَلَهُ", "hamala", "m", hid="هُوَ", ref=MAN, enc="هُ", encref=BOY, pre=("fa",)), PREPT("عَلَى", "ala", hg("حَمَلَ", "lifted", "«hamele»ye")), NOUN("عَاتِقِهِ", "atiq-shoulder", "majr", by="عَلَى", enc="هِ", ref=MAN),
  THUMMA(), VERB("نَسِيَهُ", "nasiya", "m", g=["naqis-verbs"], hid="هُوَ", ref=MAN, enc="هُ", encref=BOY, p="،")]),
 SEN(3, "He began to say to everyone he saw: «Have you seen a boy in a red shirt?»", "Gördüğü herkese: «Kırmızı gömlekli bir çocuk gördün mü?» demeye başladı.",
 [tok("فَجَعَلَ", "jaala", "verb", ["afal-al-muqaraba", "kana-wa-akhawatuha"], "الْفَاءُ عَاطِفَةٌ، وَفِعْلٌ مَاضٍ مِنْ أَفْعَالِ الشُّرُوعِ مَبْنِيٌّ عَلَى الْفَتْحِ، وَاسْمُهُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى الْمُغَفَّلِ.",
      "The fa conjoins; «he began», a verb of starting, past, built on fatḥa; its noun is the hidden «he» (the simpleton).", "Fâ atıf harfi; «başladı» — şurû' fiili, fetha üzere mebnî mâzî; ismi gizli «hüve» (dalgın adam).", segments=[seg("فَ", "fa", "conj"), seg("جَعَلَ", "jaala", "verb")]),
  VERB("يَقُولُ", "qala", "u", g=["hollow-verbs"], hid="هُوَ", ref=MAN, cl=KH_FIL), NOUN("لِكُلِّ", "kull", "majr", pre=("li",), mudaf=True, note=HG(hg("يَقُولُ", "say", "«yekūlü»ye"))),
  PART("مَنْ", "man-mawsula", "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ.", "«whoever», a relative, built on sukūn, the second term of the iḍāfa in the seat of jarr.", "«kim ki», ism-i mevsûl, sükûn üzere mebnî, muzâfun ileyh olarak mahallen mecrûr.", ["ism-mawsul", "idafa-definiteness"], pos="pron"),
  VERB("رَآهُ", "raa", "ma", g=["naqis-verbs", "mahmuz-verbs"], hid="هُوَ", ref=MAN, enc="هُ", encref=WHO_, cl=SILA_, p=":"),
  VERB("رَأَيْتَ", "raa", "mta", g=["naqis-verbs", "mahmuz-verbs"], note=(" — وَهَمْزَةُ الِاسْتِفْهَامِ مُقَدَّرَةٌ قَبْلَهُ", " — the question hamza before it is understood", " — önündeki soru hemzesi takdîrîdir"), cl=MAQUL), NOUN("صَبِيًّا", "sabi-boy", "maful"),
  *RED("؟")]),
 SEN(4, "A man said to him: «Perhaps he is the one on your shoulder?»", "Biri ona: «Belki omzundakidir?» dedi.",
 [QALA_AFTER(pre=("fa",)), PRON_J("لَهُ", "li", "هُ", hg("قَالَ", "said", "«kâle»ye"), ref=MAN), NOUN("إِنْسَانٌ", "insan", "fail", p=":"),
  INNA_P("لَعَلَّهُ", "laalla", enc="هُ", ref=BOY), PART("الَّذِي", "alladhi", "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ خَبَرُ لَعَلَّ.", "«the one who», a relative, built on sukūn, the predicate of لَعَلَّ in the seat of raf'.", "«o ki», ism-i mevsûl, sükûn üzere mebnî, lealle'nin haberi olarak mahallen merfû.", ["ism-mawsul"], pos="pron"),
  PREPT("عَلَى", "ala", ("بِمَحْذُوفٍ صِلَةٍ", "an omitted ṣila («is»)", "mahzûf sılaya")), NOUN("عَاتِقِكَ", "atiq-shoulder", "majr", by="عَلَى", enc="كَ", ref=MAN, p="؟")]),
 SEN(5, "He raised his head, slapped the boy and said:", "Başını kaldırdı, çocuğa bir tokat attı ve dedi ki:",
 [VERB("فَرَفَعَ", "rafaa", "m", hid="هُوَ", ref=MAN, pre=("fa",)), NOUN("رَأْسَهُ", "ras", "maful", enc="هُ", ref=MAN), VERB("وَلَطَمَ", "latama", "m", hid="هُوَ", ref=MAN, pre=("wa",)), NOUN("الصَّبِيَّ", "sabi-boy", "maful"), QALA_HID(MAN, pre=("wa",))]),
 SEN(6, "«You rascal! Did I not tell you, when you are with me, not to part from me?»", "«Seni yaramaz! Sana, benimle olduğun zaman yanımdan ayrılma demedim mi?»",
 [YA(), tok("خَبِيثُ", "khabith", "noun", ["vocative-munada"], "مُنَادًى نَكِرَةٌ مَقْصُودَةٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ نَصْبٍ.", "Called: an intended indefinite, built on ḍamma, in the seat of nasb.", "Münâdâ, nekre-i maksûde: damme üzere mebnî, mahallen mansûb.", punct="!"),
  HAMZA_Q("أَلَمْ", "lam-jazima", "لَمْ حَرْفُ نَفْيٍ وَجَزْمٍ وَقَلْبٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "لَمْ denies the verb and puts it in jazm: «did I not…?»", "«Lem» fiili nefyeder ve cezmeder: «…-medim mi?»", ["lam-jazim"]),
  VERB("أَقُلْ", "qala", "uj", g=["hollow-verbs"], hid="أَنَا", ref=MAN, cl=QALA_W), PRON_J("لَكَ", "li", "كَ", hg("أَقُلْ", "tell", "«ekul»e"), ref=BOY, p=":"),
  IDHA_SH(), tok("كُنْتَ", "kana", "verb", ["kana-wa-akhawatuha", "hollow-verbs"], "فِعْلٌ مَاضٍ نَاقِصٌ مَبْنِيٌّ عَلَى السُّكُونِ، وَالتَّاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ اسْمُهُ — وَالْجُمْلَةُ فِي مَحَلِّ جَرٍّ بِإِضَافَةِ إِذَا إِلَيْهَا.", "An incomplete past verb, built on sukūn; the ta («you») is its noun, in the seat of raf'; the clause is in the seat of jarr, annexed to إِذَا.", "Nâkıs mâzî, sükûn üzere mebnî; tâ (sen) ismi, mahallen merfû; cümle izâ'ya muzâfun ileyh olarak mahallen mecrûr."),
  NOUN("مَعِي", "maa", "zarf", sign="ya", enc="ي", ref=MAN, note=(" — مُتَعَلِّقٌ بِمَحْذُوفٍ خَبَرِ «كُنْتَ»", " — it hangs on the omitted predicate of «were»", " — «künte»nin mahzûf haberine müteallik")),
  PART("لَا", "la-nahiya", "حَرْفُ نَهْيٍ وَجَزْمٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "لَا forbids, and puts the verb in jazm.", "«Lâ» nehiy ve cezm harfi.", ["la-nahiya"]),
  VERB("تُفَارِقْنِي", "faraqa", "unh", form="form-iii-verbs", hid="أَنْتَ", ref=BOY, enc="نِي", encref=MAN, cl=JAWAB_IDHA, p="؟")]),
]
NEW = {
 "mughaffal": NN("مُغَفَّل", "غ ف ل", "a simpleton, a man always inattentive (passive participle of غَفَّلَ)", "saf, dalgın kimse («ğaffele»nin ism-i mef'ûlü)", level=3),
 "atiq-shoulder": NN("عَاتِق", "ع ت ق", "the shoulder, between the neck and the shoulder-joint", "omuz (boyun ile omuz başı arası)", level=3),
}
GLOSS_HERE = {"hamala": ("to carry, to lift onto", "taşımak, yüklenmek"), "bad": ("some; (of a plural) one of", "bazı; (çoğula muzâf) -den biri"), "khabith": ("wicked; as a scolding: you rascal!", "kötü; azarlamada: seni yaramaz!"), "faraqa": ("to part from, to leave (Form III)", "ayrılmak, terk etmek (müfâale)"), "jaala": ("(with a present verb) to begin, to go on doing", "(muzâri ile) başlamak, yapıp durmak"), "rafaa": ("to raise", "kaldırmak")}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 3, TITLES[0],
    {"ar": "هَلْ رَأَيْتَ صَبِيًّا عَلَيْهِ قَمِيصٌ أَحْمَرُ؟", "en": "«Have you seen a boy in a red shirt?»", "tr": "«Kırmızı gömlekli bir çocuk gördün mü?»"},
    "hamqa", ("ص ١٧٩ (صَفْحَةُ الشَّامِلَةِ ١٦٧)", "p. 179 (Shamela p. 167)", "s. 179 (Şâmile s. 167)"),
    ("مِنْ «خَرَجَ بَعْضُ الْمُغَفَّلِينَ» إِلَى «لَا تُفَارِقْنِي»", "one whole tale, from «خرج بعض المغفلين من منزله» to «لا تفارقني»", "«خرج بعض المغفلين من منزله»den «لا تفارقني»ye kadar tam bir hikâye"),
    vow="none", hoca=[("«لا تفارقني» read as a prohibition (jazm); raf' as a statement meant as one is possible", "«لا تفارقني» nehiy olarak meczûm okundu; nehiy anlamında haber olarak ref de mümkündür")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE)
