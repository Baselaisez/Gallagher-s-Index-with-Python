"""Author content/samples/sabr-al-samaka — the fish there was no time to cook (v494-SAF).

RECEIVED TEXT, VERBATIM: al-Dhahabī, Siyar aʿlām al-nubalāʾ 13:266 (Shamela 10906, page 8385): research/sources/sabr-al-samaka-src.txt.
Run: python3 tools/authoring/author_sabr_al_samaka.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from sabr494_common import *

SLUG = "sabr-al-samaka"
TITLES = [{"ar": "سَمَكَةُ ابْنِ أَبِي حَاتِمٍ", "en": "Ibn Abī Ḥātim's Fish", "tr": "İbn Ebî Hâtim'in Balığı"}]
IA = ("ابْنِ أَبِي حَاتِمٍ", "Ibn Abī Ḥātim", "İbn Ebî Hâtim"); US = ("ابْنِ أَبِي حَاتِمٍ وَرَفِيقِهِ", "Ibn Abī Ḥātim and his companion", "İbn Ebî Hâtim ile arkadaşı")
FISH = ("السَّمَكِ", "the fish; the pronoun is masculine because it means «al-samak»", "balık; zamir «semek» anlamı gözetilerek müzekkerdir"); FISHF = ("السَّمَكَةِ", "the fish", "balık")
SH = ("الشَّيْخِ", "the shaykh", "şeyh"); PPL = ("أَهْلِ الشَّيْخِ", "the shaykh's household", "şeyhin yanındakiler"); MON = ("الْأَشْهُرِ", "the months", "aylar")
WHO = ("«مَنْ»", "«someone who»", "«men»")

S1 = [
 SEN(1, "I heard ʿAbd al-Raḥmān ibn Abī Ḥātim say:", "Abdurrahman b. Ebî Hâtim'in şöyle dediğini duydum:",
 [VERB("سَمِعْتُ", "samia", "mtu"), NOUN("عَبْدَ", "abd", "maful", pos="propn", mudaf=True), NAME("الرَّحْمَنِ", "rahman", "mi"),
  NOUN("بْنَ", "ibn-bn", "naat", "nasb", mudaf=True, of=("عَبْدَ", "ʿAbd (al-Raḥmān)", "Abdurrahman"), note=(" — وَحُذِفَتْ أَلِفُهُ خَطًّا لِوُقُوعِهِ بَيْنَ عَلَمَيْنِ", "; its alif is not written between the two names", "; iki alem arasında elifi yazılmaz")),
  NOUN("أَبِي", "ab", "mi", sign="5", mudaf=True, g=["five-nouns"]), NAME("حَاتِمٍ", "abu-hatim-razi", "mi"),
  VERB("يَقُولُ", "qala", "u", g=["hollow-verbs"], hid="هُوَ", ref=IA, cl=HALCL, p=":")]),
 SEN(2, "«We were in Egypt for seven months, in which we ate no broth.", "«Mısır'da yedi ay kaldık; bu aylarda hiç sulu yemek yemedik.",
 [KUNNA(cl=(" — وَالْكَلَامُ مِنْ هُنَا مَقُولُ الْقَوْلِ", "; from here on is what is said", "; buradan itibaren mekūlü'l-kavldir")),
  NAME("بِمِصْرَ", "misr", "majr", dipt="tanith", pre=("bi",), g=["mamnu-min-sarf"], note=HG(KHM("خَبَرِ كَانَ", "predicate of kāna", "kâne'nin haberine"))),
  NOUN("سَبْعَةَ", "saba-seven", "zarf", "nasb", mudaf=True, g=["asma-al-adad-fil-kafiya"], note=(" — نَائِبٌ عَنْ ظَرْفِ الزَّمَانِ", " — a number standing for the adverb of time", " — zaman zarfının yerini tutan sayı")),
  NOUN("أَشْهُرٍ", "shahr", "mi", g=["jam-taksir"], p="،"), LAM_J(),
  VERB("نَأْكُلْ", "akala", "uj", g=["mahmuz-verbs", "lam-jazim"], hid="نَحْنُ", ref=US, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ نَعْتٌ لِـ«سَبْعَةَ»", "; the clause is an adjective of «seven», in the seat of nasb", "; cümle «seb'a»nın na'tı, mahallen mansûb")),
  PRON_J("فِيهَا", "fi", "هَا", hg("نَأْكُلْ", "ate", "«ne'kül»e"), MON), NOUN("مَرَقَةً", "maraqa-broth", "maful", p=".")]),
 SEN(3, "All our day was divided among the shaykhs' classes, and at night there was copying and checking.", "Bütün gündüzümüz hocaların derslerine bölünmüştü; gece de yazma ve karşılaştırma vardı.",
 [NOUN("كُلُّ", "kull", "mubt", mudaf=True), NOUN("نَهَارِنَا", "nahar", "mi", enc="نَا", ref=US), NOUN("مُقَسَّمٌ", "muqassam", "khabar", g=["ism-maful"]),
  NOUN("لِمَجَالِسِ", "majlis", "majr", pre=("li",), mudaf=True, g=["jam-taksir"], note=HG(hg("مُقَسَّمٌ", "divided", "«mukassemün»e"))), NOUN("الشُّيُوخِ", "shaykh", "mi", g=["jam-taksir"], p="،"),
  NOUN("وَبِاللَّيْلِ", "layl", "majr", pre=("wa", "bi"), note=HG(KHM("خَبَرٍ مُقَدَّمٍ", "predicate, placed first", "öne alınmış habere")), p=":"),
  NOUN("النَّسْخُ", "naskh-copy", "mubtm", g=["taqdim-al-musnad"]), NOUN("وَالْمُقَابَلَةُ", "muqabala", "atf", "raf", pre=("wa",), p=".")]),
 SEN(4, "He said: One day a companion of mine and I came to a shaykh, but they said: ‹He is ill.›", "Dedi ki: Bir gün ben ve bir arkadaşım bir şeyhe gittik. ‹O hasta› dediler.",
 [QALA_HID(IA), VERB("فَأَتَيْنَا", "ata", "mna", g=["naqis-verbs", "mahmuz-verbs"], pre=("fa",)), NOUN("يَوْمًا", "yawm", "zarf", "nasb"),
  PART("أَنَا", "ana", "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ تَوْكِيدٌ لِـ«نَا» فِي «أَتَيْنَا»، أُكِّدَتْ بِهِ لِيُعْطَفَ عَلَيْهَا.", "A detached pronoun, built, in the seat of raf': it strengthens the «we» of «we came», so that another name can be joined to it.",
       "Munfasıl zamir, mebnî, mahallen merfû; «eteynâ»daki «nâ»yı te'kîd eder ki ona atıf yapılabilsin.", ["al-tawkid-al-lafzi-wal-manawi", "tawkid"], pos="pron"),
  NOUN("وَرَفِيقٌ", "rafiq-companion", "atf", "raf", pre=("wa",), note=(" — عَلَى «نَا»", " — that is, to the «we»", " — «nâ»ya")), PRON_J("لِي", "li", "ي", KHM("نَعْتٍ لِـ«رَفِيقٌ»", "adjective of «companion»", "«refîk»in na'tına"), IA),
  NOUN("شَيْخًا", "shaykh", "maful", p="،"), QALU(PPL, pre=("fa",)), HUWA("هُوَ", ref=SH), NOUN("عَلِيلٌ", "alil", "khabar", g=["sifa-mushabbaha"], note=MAQUL_N, p=".")]),
 SEN(5, "On our way we saw a fish that pleased us, and we bought it.", "Yolumuzda hoşumuza giden bir balık gördük ve onu satın aldık.",
 [VERB("فَرَأَيْنَا", "raa", "mna", g=["naqis-verbs", "mahmuz-verbs"], pre=("fa",)), PREPT("فِي", "fi", hg("رَأَيْنَا", "saw", "«raeynâ»ya")), NOUN("طَرِيقِنَا", "tariq", "majr", by="فِي", enc="نَا", ref=US),
  NOUN("سَمَكَةً", "samaka", "maful"), LINK(VERB("أَعْجَبَتْنَا", "ajaba-please", "mt", form="form-iv-verbs", enc="نَا", encref=US, hid="هِيَ", ref=FISHF, cl=NAAT_NASB, g=["jumla-sifa"], p="،"), "jumla-sifa"),
  VERB("فَاشْتَرَيْنَاهُ", "ishtara", "mna", form="form-viii-verbs", g=["naqis-verbs"], enc="هُ", encref=FISH, pre=("fa",), p=".")]),
 SEN(6, "When we got home, it was time for a class.", "Eve varınca bir dersin vakti geldi.",
 [LAMMA(), VERB("صِرْنَا", "sara", "mna", g=["hollow-verbs", "al-fil-al-tamm-wal-naqis"], note=(" — وَهُوَ تَامٌّ هُنَا بِمَعْنَى «رَجَعْنَا»", " — complete here: «we came back»", " — burada tam fiildir: «döndük»"), cl=LAMMA_SHART),
  PREPT("إِلَى", "ila", hg("صِرْنَا", "got", "«sırnâ»ya")), NOUN("الْبَيْتِ", "bayt", "majr", by="إِلَى", p="،"),
  VERB("حَضَرَ", "hadara", "m", doer_after=True, cl=JAWAB_LAMMA), NOUN("وَقْتُ", "waqt", "fail", mudaf=True), NOUN("مَجْلِسٍ", "majlis", "mi", p=".")]),
 SEN(7, "We could not prepare it, and we went to the class.", "Onu hazırlamaya imkân bulamadık ve derse gittik.",
 [LAM_J(pre=("fa",)),
  tok("يُمْكِنَّا", "amkana", "verb", ["form-iv-verbs", "lam-jazim", "al-bariz-al-muttasil"],
      "فِعْلٌ مُضَارِعٌ مَجْزُومٌ بِـ«لَمْ» وَعَلَامَةُ جَزْمِهِ السُّكُونُ، أُدْغِمَتْ نُونُهُ فِي نُونِ «نَا»، وَنَا ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ، يَعُودُ عَلَى " + US[0] + "، وَالْفَاعِلُ بَعْدَهُ.",
      "A present verb in jazm after لَمْ, by sukūn; its nūn runs into the nūn of «nā», the attached pronoun in the seat of nasb, the object (" + US[1] + "); its doer follows.",
      "«Lem» ile meczûm muzâri, sükûn ile; nûnu «nâ»nın nûnuna idgâm edilmiştir. «Nâ» bitişik zamir, mahallen mansûb mef'ûlün bih (" + US[2] + "); fâili sonra gelir.",
      segments=[seg("يُمْكِ", "amkana", "verb"), seg("نَّا", "pron-1p", "pron")]),
  NOUN("إِصْلَاحُهُ", "islah", "fail", enc="هُ", ref=FISH, g=["masdar"], p="،"),
  VERB("وَمَضَيْنَا", "mada", "mna", g=["naqis-verbs"], pre=("wa",)), PREPT("إِلَى", "ila", hg("مَضَيْنَا", "went", "«madaynâ»ya")), NOUN("الْمَجْلِسِ", "majlis", "majr", by="إِلَى", p=".")]),
 SEN(8, "We went on like this until three days had passed over it.", "Böyle devam ettik; sonunda balığın üstünden üç gün geçti.",
 [LAM_J(pre=("fa",)), KANA("نَزَلْ", "uj", ("نَحْنُ", US), lex="zala", g=["lam-jazim"], cl=(" — وَخَبَرُهُ مَحْذُوفٌ تَقْدِيرُهُ: عَلَى ذَلِكَ", "; its predicate is left out: «(like this)»", "; haberi mahzûftur: «(böyle)»")),
  HATTA_IBT(), VERB("أَتَى", "ata", "ma", g=["naqis-verbs", "mahmuz-verbs"], doer_after=True), PRON_J("عَلَيْهِ", "ala", "هِ", hg("أَتَى", "passed", "«etâ»ya"), FISH),
  NOUN("ثَلَاثَةُ", "thalatha", "fail", mudaf=True, g=["asma-al-adad-fil-kafiya"]), NOUN("أَيَّامٍ", "yawm", "mi", g=["jam-taksir"], p="،")]),
 SEN(9, "It was on the point of turning, so we ate it raw;", "Neredeyse bozulacaktı; biz de onu çiğ yedik.",
 [X("وَكَادَ", "kada", "verb", ["afal-al-muqaraba", "kana-wa-akhawatuha"], "الْوَاوُ عَاطِفَةٌ، وَكَادَ فِعْلٌ مَاضٍ نَاقِصٌ مِنْ أَفْعَالِ الْمُقَارَبَةِ مَبْنِيٌّ عَلَى الْفَتْحِ، وَاسْمُهُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى السَّمَكِ.",
    "The waw conjoins; «almost» — an incomplete past verb of nearness, built on fatḥa; its noun is the hidden «he» (the fish).", "Vâv atıf; mukārebe fiillerinden nâkıs mâzî, fetha üzere mebnî; ismi gizli «hüve» (balık).", pre=("wa",)),
  AN_M(("فِي مَحَلِّ نَصْبٍ خَبَرُ «كَادَ»، وَاقْتِرَانُ خَبَرِهَا بِـ«أَنْ» قَلِيلٌ", "in the seat of nasb, the predicate of «almost»; it seldom takes أَنْ", "mahallen mansûb, «kâde»nin haberi; haberinin «en» ile gelmesi azdır")),
  VERB("يَتَغَيَّرَ", "taghayyara", "us", form="form-v-verbs", hid="هُوَ", ref=FISH, p="،"),
  VERB("فَأَكَلْنَاهُ", "akala", "mna", g=["mahmuz-verbs"], enc="هُ", encref=FISH, pre=("fa",)), NOUN("نِيئًا", "ni-raw", "hal", p=".")]),
 SEN(10, "we had no free time to give it to someone who would grill it.»", "Onu kızartacak birine verecek kadar boş vaktimiz yoktu.»",
 [LAM_J(), KANA("يَكُنْ", "uj", "after", g=["lam-jazim"]), PRON_J("لَنَا", "li", "نَا", KHM("خَبَرِ كَانَ مُقَدَّمٍ", "predicate of kāna, placed first", "kâne'nin öne alınmış haberine"), US), NOUN("فَرَاغٌ", "faragh", "ismk"),
  AN_M(("فِي مَحَلِّ جَرٍّ بِلَامٍ مَحْذُوفَةٍ: لِأَنْ نُعْطِيَهُ", "in the seat of jarr after a lam left out: «(free) for giving it»", "düşürülmüş lâm ile mahallen mecrûr: «vermek (için)»")),
  X("نُعْطِيَهُ", "aata", "verb", ["form-iv-verbs", "naqis-verbs", "mafulayn", "al-bariz-al-muttasil"],
    "فِعْلٌ مُضَارِعٌ مَنْصُوبٌ بِـ«أَنْ» وَعَلَامَةُ نَصْبِهِ الْفَتْحَةُ، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ ثَانٍ مُقَدَّمٌ، يَعُودُ عَلَى السَّمَكِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: نَحْنُ.",
    "A present verb in nasb after أَنْ, by the fatḥa; the attached pronoun (the fish) is its second object, placed first; its doer is the hidden «we».",
    "«En» ile mansûb muzâri, fetha ile; bitişik zamir (balık) öne alınmış ikinci mef'ûlün bih, mahallen mansûb; fâili gizli «nahnü».", enc="هُ"),
  PART("مَنْ", "man", "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ أَوَّلُ لِـ«نُعْطِي».", "«someone who», a relative, built on sukūn, in the seat of nasb: the first object of «give».", "«Men» ism-i mevsûl, sükûn üzere mebnî, «nu'tî»nin birinci mef'ûlü, mahallen mansûb.", ["ism-mawsul", "mafulayn"], pos="pron"),
  VERB("يَشْوِيهِ", "shawa", "uy", g=["lafif-verbs"], enc="هِ", encref=FISH, hid="هُوَ", ref=WHO, cl=SILA_, p=".")]),
 SEN(11, "Then he said: «Knowledge is not to be gained by resting the body.»", "Sonra şöyle dedi: «İlim, beden rahatlığıyla elde edilmez.»",
 [THUMMA(), QALA_HID(IA), LA_NAFIYA(), VERB("يُسْتَطَاعُ", "istataa", "pu", form="form-x-verbs", g=["hollow-verbs", "naib-al-fail"], doer_after=True, cl=MAQUL),
  NOUN("الْعِلْمُ", "ilm", "naib"), NOUN("بِرَاحَةِ", "raha-rest", "majr", pre=("bi",), mudaf=True, note=HG(hg("يُسْتَطَاعُ", "gained", "«yüstetâu»ya"))), NOUN("الْجَسَدِ", "jasad", "mi", p=".")]),
]
NEW = {
 "abu-hatim-razi": NP("حَاتِم", "Ḥātim — in «Abū Ḥātim»: the ḥadīth master Abū Ḥātim al-Rāzī (d. 277 AH); his son ʿAbd al-Raḥmān (d. 327 AH) is the hero of this story", "Hâtim — «Ebû Hâtim»: hadis âlimi Ebû Hâtim er-Râzî (ö. 277); oğlu Abdurrahman (ö. 327) bu hikâyenin kahramanıdır", level=3),
 "maraqa-broth": NN("مَرَقَة", "م ر ق", "broth, a stew with its juice", "et suyu, sulu yemek", 3),
 "muqassam": NN("مُقَسَّم", "ق س م", "divided up, shared out", "bölünmüş, paylaştırılmış", 3),
 "ni-raw": NN("نِيء", "ن ي أ", "raw, not cooked", "çiğ, pişmemiş", 2),
}
CHANGED = [("وَبَاللَّيْلِ", "وَبِاللَّيْلِ"), ("فَاشتَرِيَنَاهُ", "فَاشْتَرَيْنَاهُ"), ("ثَلاَثَةَ", "ثَلَاثَةُ"), ("نُعْطِيَهْ", "نُعْطِيَهُ")]
MANIFEST = manifest376(SLUG, 3, {"ar": "سَمَكَةُ ابْنِ أَبِي حَاتِمٍ", "en": "Ibn Abī Ḥātim's Fish", "tr": "İbn Ebî Hâtim'in Balığı"},
 {"ar": "لَا وَقْتَ لِشَيِّ السَّمَكَةِ", "en": "No Time to Grill the Fish", "tr": "Balığı Kızartacak Vakit Yok"}, "siyar",
 ("ج ١٣، ص ٢٦٦، تَرْجَمَةُ ابْنِ أَبِي حَاتِمٍ", "vol. 13, p. 266, the life of Ibn Abī Ḥātim", "c. 13, s. 266, İbn Ebî Hâtim'in hayatı"),
 ("مِنْ «سَمِعْتُ عَبْدَ الرَّحْمَنِ» إِلَى «بِرَاحَةِ الْجَسَدِ»، وَالسَّامِعُ عَلِيُّ بْنُ أَحْمَدَ الْخَوَارِزْمِيُّ", "from «I heard ʿAbd al-Raḥmān» to «resting the body»; the one who heard it is ʿAlī ibn Aḥmad al-Khwārizmī", "«Semi'tü Abderrahmân»dan «bi-râhati'l-cesed»e kadar; işiten kişi Ali b. Ahmed el-Hârizmî'dir"),
 vow="most", changed=CHANGED,
 kept=[("ضَمِيرُ السَّمَكَةِ مُذَكَّرٌ مِنْ «فَاشْتَرَيْنَاهُ» إِلَى آخِرِ الْقِصَّةِ، عَلَى مَعْنَى «السَّمَكِ»", "the fish is «he» from «we bought it» on, in the sense of «al-samak»", "balığın zamiri «fe'şteraynâhü»den sona kadar müzekkerdir («semek» anlamıyla)")],
 left=("سِيَاقُ التَّرْجَمَةِ قَبْلَهَا وَبَعْدَهَا؛ وَالْقِصَّةُ فِي «تَذْكِرَةِ الْحُفَّاظِ» (٣/ ٣٥) بِلَفْظٍ آخَرَ لَمْ يُخْلَطْ بِهَا", "the rest of the life before and after; the «Tadhkirat al-ḥuffāẓ» (3:35) tells it in other words, not mixed in here", "hayatın öncesi ve sonrası; «Tezkiretü'l-huffâz» (3/35) olayı başka lafızla anlatır, buraya karıştırılmadı"),
 extra=SERIES(2, ("٤٨", "48"), ("وَأَكْلُ السَّمَكِ نِيئًا كَانَ لِضِيقِ الْوَقْتِ، لَا وَصْفَةً يُقْتَدَى بِهَا. ", "They ate the fish raw because they had no time; it is not advice about food. ", "Balığı vakit bulamadıkları için çiğ yediler; bu bir yemek öğüdü değildir. ")),
 hoca=[("the printed fatḥa of «ثَلَاثَةَ أَيَّامٍ», read here as the doer of «أَتَى»", "baskıdaki «ثَلَاثَةَ أَيَّامٍ» fethası; burada «etâ»nın fâili olarak okundu")])
GLOSS_HERE = {"muqabala": ("checking a copy against its original", "karşılaştırma: yazılan nüshayı aslıyla kontrol etme"), "naskh-copy": ("copying (a text by hand)", "yazma, kopya etme"),
 "islah": ("preparing, putting right", "hazırlama, düzeltme"), "majlis": ("a class, a sitting with a teacher", "ders, hocanın meclisi"), "istataa": ("to be able to reach", "elde edebilmek, gücü yetmek"),
 "sara": ("to get to, to come to (صَارَ إِلَى)", "varmak (صَارَ إِلَى)"), "mada": ("to go", "gitmek"), "hadara": ("to come, to be there", "gelmek, hazır olmak"), "zala": ("(with «not») to go on, to keep on", "(olumsuzla) sürüp gitmek, devam etmek"),
 "ata": ("to come; to pass over (أَتَى عَلَى)", "gelmek; üstünden geçmek (أَتَى عَلَى)"), "jasad": ("body", "beden"), "faragh": ("free time", "boş vakit"), "shawa": ("to grill", "kızartmak, közde pişirmek"),
 "kana": ("to be", "olmak, bulunmak"), "aata": ("to give", "vermek"), "shaykh": ("teacher, shaykh", "hoca, şeyh"), "tariq": ("way, road", "yol"), "taghayyara": ("to change, to go bad", "değişmek; bozulmak"), "layl": ("night", "gece"), "nahar": ("daytime", "gündüz"),
 "alil": ("ill", "hasta"), "waqt": ("time", "vakit"), "bayt": ("house, home", "ev"), "raa": ("to see", "görmek"), "samia": ("to hear", "duymak, işitmek"), "qala": ("to say", "demek"), "amkana": ("to be possible (for someone)", "mümkün olmak, imkân vermek"), "akala": ("to eat", "yemek")}
if __name__ == "__main__":
    finish(SLUG, TITLES, [S1], NEW, MANIFEST, GLOSS_HERE, CHANGED=CHANGED)
