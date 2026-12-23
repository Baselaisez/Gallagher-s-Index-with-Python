"""Author content/samples/mathal-gharthan — «غَرْثَانُ فَارْبُكُوا لَهُ», feed the man first (v376-STO).

RECEIVED TEXT, VERBATIM: Abū Hilāl al-ʿAskarī, Jamharat al-amthāl (Shamela 6897), vol. 2, § 1291 (Shamela p. 667): research/sources/mathal-gharthan-src.txt.
Run: python3 tools/authoring/author_mathal_gharthan.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stories376_common import *

SLUG = "mathal-gharthan"
MAN = ("الرَّجُلِ", "the man", "adam"); BOY = ("الْغُلَامِ", "the boy", "oğlan"); FAWN = ("الطَّلَا", "the fawn", "yavru"); HOUSE = ("أَهْلِ الدَّارِ", "the household", "ev halkı"); ARABS = ("الْعَرَبِ", "the Arabs", "Araplar")
TITLES = [{"ar": "غَرْثَانُ فَارْبُكُوا لَهُ", "en": "He Is Starving — Mix Him a Meal", "tr": "Adam Aç, Ona Yemek Karın"}]
S1 = [
 SEN(1, "It began when a man came home from a journey, hungry.", "Aslı şudur: Bir adam yolculuktan aç olarak döndü.",
 [*ASLUHU(), NOUN("رَجُلًا", "rajul", "isminna-anna"), VERB("قَدِمَ", "qadima", "m", hid="هُوَ", ref=MAN, cl=KH_ANNA), PREPT("مِنْ", "min", hg("قَدِمَ", "came", "«kadime»ye")), NOUN("سَفَرٍ", "safar", "majr", by="مِنْ"),
  HUWA("وَهُوَ", pre=("wa-hal",), ref=MAN, extra=HAL_WAW), NOUN("جَائِعٌ", "jai", "khabar", p=".")]),
 SEN(2, "He was told: «Joy to you of the horseman!» — for a boy had been born to him.", "Ona: «Süvarin mübarek olsun!» dediler; çünkü bir oğlu doğmuştu.",
 [QILA(MAN), PRON_J("لَهُ", "li", "هُ", hg("قِيلَ", "was told", "«kîle»ye"), ref=MAN, p=":"),
  tok("لِيَهْنِكَ", "hanaa", "verb", ["lam-amr", "mahmuz-verbs", "al-bariz-al-muttasil"], "اللَّامُ لَامُ الْأَمْرِ لِلدُّعَاءِ، وَفِعْلٌ مُضَارِعٌ مَجْزُومٌ بِهَا وَعَلَامَةُ جَزْمِهِ سُكُونُ الْهَمْزَةِ الْمَحْذُوفَةِ تَخْفِيفًا — وَالْأَصْلُ: لِيَهْنِئْكَ — وَالْكَافُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ، وَالْفَاعِلُ بَعْدَهُ.",
      "The lam of command, here a wish; the present verb is in jazm by the sukūn of the hamza, dropped to lighten the word — originally لِيَهْنِئْكَ; the attached «you» is its object, in the seat of nasb; its doer follows.", "Emir lâmı, burada duâ içindir; muzâri, hafifletmek için düşürülen hemzenin sükûnuyla meczûmdur — aslı لِيَهْنِئْكَ; bitişik «sen» mef'ûl, mahallen mansûb; fâili sonra gelir.",
      segments=[seg("لِ", "lam-amr", "part"), seg("يَهْنِ", "hanaa", "verb"), seg("كَ", "pron-2ms", "pron")]), NOUN("الْفَارِسُ", "faris-ant", "fail", p="!"),
  KANA("وَكَانَ", "m", ism=("هُوَ", ("الشَّأْنِ", "the matter: the hidden pronoun of the case", "durum: zamîr-i şe'n")), pre=("wa-isti",)), QAD(), VERB("وُلِدَ", "walada", "p", g=["mithal-verbs", "naib-al-fail"], doer_after=True, cl=KH_KANA_CL), PRON_J("لَهُ", "li", "هُ", hg("وُلِدَ", "born", "«vülide»ye"), ref=MAN), NOUN("غُلَامٌ", "ghulam", "naib", p=".")]),
 SEN(3, "He said: «What am I to do with him? Eat him, or drink him?»", "Adam dedi ki: «Ne yapayım onu? Yiyeyim mi, içeyim mi?»",
 [QALA_HID(MAN, pre=("fa",)), MA_Q(("مَفْعُولٌ بِهِ مُقَدَّمٌ", "the object placed first", "öne alınmış mef'ûl"), case="نَصْبٍ", case_en="nasb", case_tr="mansûb"), VERB("أَصْنَعُ", "sanaa", "u", hid="أَنَا", ref=MAN, cl=MAQUL), PRON_J("بِهِ", "bi", "هِ", hg("أَصْنَعُ", "do", "«asnau»ya"), ref=BOY, p="؟"),
  VERB("آكُلُهُ", "akala", "u", g=["mahmuz-verbs"], hid="أَنَا", ref=MAN, enc="هُ", encref=BOY, note=(" — وَهَمْزَةُ الِاسْتِفْهَامِ مُقَدَّرَةٌ قَبْلَهُ", " — the question hamza before it is understood", " — önündeki soru hemzesi takdîrîdir")),
  PART("أَمْ", "am", "حَرْفُ عَطْفٍ مُتَّصِلَةٌ لِطَلَبِ التَّعْيِينِ، مَبْنِيٌّ عَلَى السُّكُونِ.", "«or», the conjunction that asks which of the two.", "«yoksa», ikisinden hangisi olduğunu soran atıf harfi.", ["atf-nasaq", "al-istifham"]), VERB("أَشْرَبُهُ", "shariba", "u", hid="أَنَا", ref=MAN, enc="هُ", encref=BOY, p="؟")]),
 SEN(4, "His wife said: «He is starving: mix him a meal!»", "Karısı dedi ki: «Adam aç, ona yemek karın!»",
 [VERB("فَقَالَتِ", "qala", "mt", g=["hollow-verbs"], doer_after=True, note=("، وَكُسِرَتِ التَّاءُ لِالْتِقَاءِ السَّاكِنَيْنِ", "; its ta takes a kasra because two quiescents meet", "; iki sâkin karşılaştığı için tâ kesrelendi"), pre=("fa",)), NOUN("امْرَأَتُهُ", "imraa", "fail", enc="هُ", ref=MAN, p=":"),
  NOUN("غَرْثَانُ", "gharthan", "khmh", dipt="wasfnun", note=(" تَقْدِيرُهُ: هُوَ", ": «he is …»", ": «o, …»")), VERB("فَارْبُكُوا", "rabaka", "amrw", g=["imperative-amr"], note=("، وَالْخِطَابُ لِأَهْلِ الدَّارِ", " (the household is addressed)", " (ev halkına hitaptır)"), pre=("fa-fas",)), PRON_J("لَهُ", "li", "هُ", hg("ارْبُكُوا", "mix", "«urbükû»ya"), ref=MAN, p="!")]),
 SEN(5, "That is: mix some food for him. «Rabk» is mixing, and «rabīka» is one of their dishes.", "Yani: Ona yemek karıştırın. «Rabk» karıştırmak, «rabîke» de onların bir yemeğidir.",
 [PART("أَيِ", "ay-tafsir", "حَرْفُ تَفْسِيرٍ مَبْنِيٌّ عَلَى السُّكُونِ، وَحُرِّكَ بِالْكَسْرِ لِالْتِقَاءِ السَّاكِنَيْنِ.", "«that is» — the particle of explanation, with a kasra because two quiescents meet.", "«yani» — tefsîr harfi; iki sâkin karşılaştığı için kesreli.", ["atf-bayan"], p=":"), VERB("اخْلِطُوا", "khalata", "amrw", g=["imperative-amr"]), PRON_J("لَهُ", "li", "هُ", hg("اخْلِطُوا", "mix", "«ıhlitû»ya"), ref=MAN), NOUN("طَعَامًا", "taam", "maful", p="."),
  NOUN("وَالرَّبْكُ", "rabk", "mubt", pre=("wa-isti",)), NOUN("الْخَلْطُ", "khalt", "khabar", p="،"), NOUN("وَالرَّبِيكَةُ", "rabika", "mubt", pre=("wa",)), NOUN("ضَرْبٌ", "darb", "khabar"), PREPT("مِنْ", "min", KHM("نَعْتٍ لِـ«ضَرْبٌ»", "adjective of «a kind»", "«darbun»un na'tına")), NOUN("أَطْعِمَتِهِمْ", "taam", "majr", by="مِنْ", enc="هِمْ", ref=ARABS, p=".")]),
 SEN(6, "When he had eaten he said: «How are the fawn and its mother?»", "Adam yemeğini yiyince: «Yavru ile annesi nasıl?» dedi.",
 [LAMMA(), VERB("أَكَلَ", "akala", "m", g=["mahmuz-verbs"], hid="هُوَ", ref=MAN, cl=LAMMA_SHART), VERB("قَالَ", "qala", "m", g=["hollow-verbs"], hid="هُوَ", ref=MAN, cl=JAWAB_LAMMA, p=":"),
  PART("كَيْفَ", "kayfa", "اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ خَبَرٌ مُقَدَّمٌ.", "«how?», a question noun built on fatḥa, the predicate placed first, in the seat of raf'.", "«nasıl?» — soru ismi, fetha üzere mebnî, öne alınmış haber olarak mahallen merfû.", ["al-istifham", "mubtada-khabar"], pos="noun"),
  NOUN("الطَّلَا", "tala-fawn", "mubtm", sign="maq"), NOUN("وَأُمُّهُ", "umm", "atf", "raf", of=("الطَّلَا", "the fawn", "et-talâ"), pre=("wa",), enc="هُ", ref=FAWN, p="؟")]),
 SEN(7, "«Ṭalā» is the young of the gazelle; he borrowed the word for his child.", "«Talâ» ceylan yavrusudur; adam bu kelimeyi çocuğu için ödünç aldı.",
 [NOUN("وَالطَّلَا", "tala-fawn", "mubt", sign="maq", pre=("wa-isti",)), NOUN("وَلَدُ", "walad", "khabar", mudaf=True), NOUN("الظَّبْيَةِ", "zabya", "mi", p="،"), VERB("فَاسْتَعَارَهُ", "istaara", "m", g=["hollow-verbs"], form="form-x-verbs", hid="هُوَ", ref=MAN, enc="هُ", encref=("لَفْظِ «الطَّلَا»", "the word «ṭalā»", "«talâ» sözü"), pre=("fa",)),
  NOUN("لِوَلَدِهِ", "walad", "majr", pre=("li",), enc="هِ", ref=MAN, note=HG(hg("اسْتَعَارَ", "borrowed", "«isteâra»ya")), p=".")]),
]
NEW = {
 "gharthan": NN("غَرْثَان", "غ ر ث", "starving, hungry (diptote; feminine غَرْثَى)", "aç (gayr-i munsarif; müennesi غَرْثَى)", level=3),
 "rabaka": NV("رَبَكَ", "ر ب ك", "I", "to mix (food), to make a رَبِيكَة", "(yemeği) karmak, رَبِيكَة yapmak", level=3),
 "rabk": NN("الرَّبْك", "ر ب ك", "mixing (food)", "(yemeği) karma, karıştırma", level=3),
 "khalt": NN("خَلْط", "خ ل ط", "mixing", "karıştırma", level=2),
 "rabika": NN("رَبِيكَة", "ر ب ك", "a dish of dates, butter and curd mixed together", "hurma, yağ ve kurut karıştırılarak yapılan yemek", level=3),
}
# (v376-STO, audit) the noun's lemma keeps the «ال» it has in the book: as the bare «رَبْك» it made the case engine read رَبُّكَ as this noun
# with tanwīn (21 lines of older stories).
V_NEW = {"rabaka": LIKE("talaba", [("ب", "ك"), ("ل", "ب"), ("ط", "ر")], masdar="رَبْك", ismFail="رَابِك", ismMaful="مَرْبُوك", majhulMazi="رُبِكَ", majhulMudari="يُرْبَكُ", note="رَبَكَ الرَّبِيكَةَ يَرْبُكُهَا: خَلَطَهَا.")}
GLOSS_HERE = {"asl": ("origin, how a thing began", "asıl, bir şeyin başlangıcı"), "hanaa": ("to be wholesome and pleasant to; لِيَهْنِكَ: joy to you of …", "yarayıp hoş gelmek; لِيَهْنِكَ: mübarek olsun, gözün aydın"), "darb": ("a kind, a sort", "çeşit, tür"), "istaara": ("to borrow; to use a word of one thing for another (istiʿāra)", "ödünç almak; bir kelimeyi başka bir şey için kullanmak (istiâre)"), "sanaa": ("to do, to make", "yapmak")}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 4, TITLES[0],
    {"ar": "يُقَالُ لِمَنْ تُكَلِّمُهُ وَلَهُ شَأْنٌ يَشْغَلُهُ عَنْكَ", "en": "Said of one you talk to whose mind is on something more pressing", "tr": "Konuştuğun kimsenin aklı daha acil bir işteyse söylenir"},
    "askari", ("الْجُزْءُ الثَّانِي، الْمَثَلُ ١٢٩١ (صَفْحَةُ الشَّامِلَةِ ٦٦٧)", "vol. 2, proverb 1291 (Shamela p. 667)", "2. cilt, 1291. mesel (Şâmile s. 667)"),
    ("مِنْ «وَأَصْلُهُ أَنَّ رَجُلًا قَدِمَ مِنْ سَفَرٍ» إِلَى «فَاسْتَعَارَهُ لِوَلَدِهِ»", "one whole tale with its glosses, from «وأصله أن رجلا قدم من سفر» to «فاستعاره لولده»", "açıklamalarıyla tam bir hikâye: «وأصله أن رجلا قدم من سفر»den «فاستعاره لولده»ye kadar"),
    said=("of one you talk to whose mind is on something more pressing.", "konuştuğun kimsenin aklı daha acil bir işteyken."),
    hoca=[("«ليهنك» read لِيَهْنِكَ, its hamza lightened away (لِيَهْنِئْكَ)", "«ليهنك» hemzesi hafifletilmiş olarak لِيَهْنِكَ okundu (لِيَهْنِئْكَ)"),
          ("the noun of «وكان» read as the hidden pronoun of the case; «غلام» as its postponed noun is possible", "«وكان»nin ismi zamîr-i şe'n okundu; «غلام»ın sona kalmış ismi olması da mümkündür")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE, V_NEW=V_NEW)
