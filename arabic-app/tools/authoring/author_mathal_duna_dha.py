"""Author content/samples/mathal-duna-dha — «دُونَ ذَا وَيَنْفُقُ الْحِمَارُ», praise it less and the donkey will sell (v376-STO).

RECEIVED TEXT, VERBATIM: Abū Hilāl al-ʿAskarī, Jamharat al-amthāl (Shamela 6897), vol. 1, § 787 (Shamela p. 448): research/sources/mathal-duna-dha-src.txt.
Run: python3 tools/authoring/author_mathal_duna_dha.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stories376_common import *

SLUG = "mathal-duna-dha"
ARABS = ("الْعَامَّةِ", "the people", "halk"); MAN = ("الرَّجُلِ", "the man", "adam"); ASS = ("الْحِمَارِ", "the donkey", "eşek")
TITLES = [{"ar": "دُونَ ذَا وَيَنْفُقُ الْحِمَارُ", "en": "Less Than That, and the Donkey Will Sell", "tr": "Bundan Azı Yeter, Eşek Satılır"}]
def SOFT(ar, en, tr): return NOUN("فَبِدُونِ", "dun", "majr", pre=("fa-isti", "bi"), mudaf=True, note=HG(hg(ar, en, tr)))
S1 = [
 SEN(1, "Their saying «Less than that, and the donkey will sell» is said of a man who praises a thing too much;", "«Bundan azı yeter, eşek satılır» sözü, bir şeyi fazla öven kimse için söylenir;",
 [NOUN("قَوْلُهُمْ", "qawl", "mubt", enc="هُمْ", ref=ARABS, p=":"), NOUN("دُونَ", "duna", "zarf", mudaf=True, note=(" — مُتَعَلِّقٌ بِفِعْلٍ مَحْذُوفٍ تَقْدِيرُهُ: امْدَحْ", " — it hangs on an omitted «praise it …»", " — mahzûf «öv» fiiline müteallik")),
  PART("ذَا", "dha", "اسْمُ إِشَارَةٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ.", "«this», a demonstrative built on sukūn, the second term of the iḍāfa, in the seat of jarr.", "«bu», ism-i işâret, sükûn üzere mebnî, muzâfun ileyh olarak mahallen mecrûr.", ["asma-al-ishara", "idafa-definiteness"], pos="pron"),
  VERB("وَيَنْفُقُ", "nafaqa-sell", "u", doer_after=True, pre=("wa-isti",)), NOUN("الْحِمَارُ", "himar", "fail", p="،"),
  VERB("يُضْرَبُ", "daraba", "pu", hid="هُوَ", ref=("الْقَوْلِ", "the saying", "söz"), cl=KH_MUB_CL), NOUN("مَثَلًا", "mathal", "hal"), NOUN("لِلرَّجُلِ", "rajul", "majr", pre=("li",), note=HG(hg("يُضْرَبُ", "is said", "«yudrabü»ye"))),
  VERB("يُكْثِرُ", "akthara", "u", form="form-iv-verbs", hid="هُوَ", ref=MAN, cl=HALCL), PREPT("مِنْ", "min", hg("يُكْثِرُ", "does much", "«yüksirü»ye")), NOUN("مَدْحِ", "madh", "majr", by="مِنْ", mudaf=True), NOUN("الشَّيْءِ", "shay", "mi", p="،")]),
 SEN(2, "he is told: «Go gently: with less praise than this you will get what you want.»", "ona şöyle denir: «Ölçülü ol; bu övgüden azıyla da muradına erersin.»",
 [X("فَيُقَالُ", "qala", "verb", ["naib-al-fail", "hollow-verbs"], "الْفَاءُ عَاطِفَةٌ، وَفِعْلٌ مُضَارِعٌ مَبْنِيٌّ لِلْمَجْهُولِ مَرْفُوعٌ وَعَلَامَةُ رَفْعِهِ الضَّمَّةُ، وَنَائِبُ الْفَاعِلِ الْجُمْلَةُ الْمَحْكِيَّةُ بَعْدَهُ.", "The fa conjoins; a present verb in the passive, in raf' by the ḍamma; its deputy doer is the sentence quoted after it.", "Fâ atıf harfi; meçhul muzâri, damme ile merfû; nâib-i fâili sonrasında nakledilen cümledir.", pre=("fa",)),
  PRON_J("لَهُ", "li", "هُ", hg("يُقَالُ", "is told", "«yukālü»ye"), ref=MAN, p=":"), VERB("اقْتَصِدْ", "iqtasada", "amr", g=["imperative-amr"], form="form-viii-verbs", p="،"),
  SOFT("تَبْلُغُ", "reach", "«teblüğu»ya"), HADHA("فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ", "in the seat of jarr as the second term of the iḍāfa", "mahallen mecrûr muzâfun ileyh"), NOUN("الْمَدْحِ", "madh", "badal", "jarr", of=("هَذَا", "this", "hâzâ")),
  VERB("تَبْلُغُ", "balagha", "u", hid="أَنْتَ", ref=MAN), NOUN("حَاجَتَكَ", "haja", "maful", enc="كَ", ref=MAN, p=".")]),
 SEN(3, "It began when a man wanted to sell a donkey, and went on praising it.", "Aslı şudur: Bir adam eşeğini satmak istedi ve onu övdükçe övdü.",
 [*ASLUHU(), NOUN("رَجُلًا", "rajul", "isminna-anna"), VERB("أَرَادَ", "arada", "m", g=["hollow-verbs"], form="form-iv-verbs", hid="هُوَ", ref=MAN, cl=KH_ANNA), NOUN("بَيْعَ", "bay", "maful", mudaf=True), NOUN("حِمَارٍ", "himar", "mi", p="،"),
  tok("فَجَعَلَ", "jaala", "verb", ["afal-al-muqaraba", "kana-wa-akhawatuha"], "الْفَاءُ عَاطِفَةٌ، وَفِعْلٌ مَاضٍ مِنْ أَفْعَالِ الشُّرُوعِ مَبْنِيٌّ عَلَى الْفَتْحِ، وَاسْمُهُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى الرَّجُلِ.",
      "The fa conjoins; «he began», a verb of starting, past, built on fatḥa; its noun is the hidden «he» (the man).", "Fâ atıf harfi; «başladı» — şurû' fiili, fetha üzere mebnî mâzî; ismi gizli «hüve» (adam).", segments=[seg("فَ", "fa", "conj"), seg("جَعَلَ", "jaala", "verb")]),
  VERB("يَمْدَحُهُ", "madaha", "u", hid="هُوَ", ref=MAN, enc="هُ", encref=ASS, cl=KH_FIL, p=".")]),
 SEN(4, "He was told: «Say less: with less than that your donkey will go in the market.»", "Ona dediler ki: «Kısa kes; bundan azıyla da eşeğin satılıp gider.»",
 [QILA(MAN), PRON_J("لَهُ", "li", "هُ", hg("قِيلَ", "was told", "«kîle»ye"), ref=MAN, p=":"), VERB("أَقْلِلْ", "aqalla", "amr", g=["imperative-amr", "doubled-verbs"], form="form-iv-verbs", p="،"), SOFT("يَخْرُجُ", "go", "«yahrucü»ye"),
  PART("ذَلِكَ", "dhalika", "اسْمُ إِشَارَةٍ مَبْنِيٌّ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ، وَاللَّامُ لِلْبُعْدِ وَالْكَافُ لِلْخِطَابِ.", "«that», a demonstrative, built, the second term of the iḍāfa in the seat of jarr; the lam marks distance, the kaf the one addressed.", "«o», ism-i işâret, mebnî, muzâfun ileyh olarak mahallen mecrûr; lâm uzaklık, kâf hitap içindir.", ["asma-al-ishara", "idafa-definiteness"], pos="pron"),
  VERB("يَخْرُجُ", "kharaja", "u", doer_after=True), NOUN("حِمَارُكَ", "himar", "fail", enc="كَ", ref=MAN), PREPT("فِي", "fi", hg("يَخْرُجُ", "go", "«yahrucü»ye")), NOUN("الْبَيْعِ", "bay", "majr", by="فِي", p=".")]),
]
NEW = {
 "iqtasada": NV("اِقْتَصَدَ", "ق ص د", "VIII", "to be moderate, to keep the middle way", "ölçülü olmak, orta yolu tutmak", level=3),
 "nafaqa-sell": NV("نَفَقَ", "ن ف ق", "I", "(of goods) to sell well, to find buyers", "(mal) sürümlü olmak, satılmak", level=3),
 "aqalla": NV("أَقَلَّ", "ق ل ل", "IV", "to do or say little", "azaltmak, az yapmak", level=3),
}
V_NEW = {
 "iqtasada": SG.derived(SG.B8, SG.W8, "َ", "اِقْتَصَد", "قْتَصِد", "اِقْتَصِد", "اِقْتِصَاد", "مُقْتَصِد", None, None, None, "اِقْتَصَدَ فِي الْأَمْرِ: تَوَسَّطَ بَيْنَ الْإِفْرَاطِ وَالتَّفْرِيطِ."),
 "nafaqa-sell": LIKE("nasara", [("ص", "ف"), ("ر", "ق")], masdar="نَفَاق", ismFail="نَافِق", ismMaful=None, majhulMazi=None, majhulMudari=None, note="لَازِمٌ: نَفَقَتِ السِّلْعَةُ: رَاجَتْ وَكَثُرَ طَالِبُوهَا."),
 "aqalla": LIKE("ahabba", [("ح", "ق"), ("ب", "ل")], masdar="إِقْلَال", ismFail="مُقِلّ", ismMaful=None, majhulMazi=None, majhulMudari=None, note="أَقَلَّ مِنَ الشَّيْءِ: جَعَلَهُ قَلِيلًا؛ وَالْأَمْرُ بِالْفَكِّ: أَقْلِلْ، وَبِالْإِدْغَامِ: أَقِلَّ."),
}
GLOSS_HERE = {"mathal": ("a proverb", "darbımesel, atasözü"), "asl": ("origin, how a thing began", "asıl, bir şeyin başlangıcı"), "daraba": ("to strike; ضَرَبَ مَثَلًا: to cite a proverb, a likeness", "vurmak; ضَرَبَ مَثَلًا: darbımesel getirmek"), "jaala": ("(with a present verb) to begin, to go on doing", "(muzâri ile) başlamak, yapıp durmak"), "dha": ("this (without the ha of هَذَا)", "bu (هَذَا'nın hâ'sız hâli)"), "duna": ("short of, less than", "-den az, -in altında"), "dun": ("short of, less than; بِدُونِ: with less than", "-den az; بِدُونِ: -den azıyla"), "kharaja": ("to go out; (of goods) to go, to be sold", "çıkmak; (mal) elden çıkmak, satılmak")}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 4, TITLES[0],
    {"ar": "يُقَالُ لِمَنْ يُكْثِرُ مِنْ مَدْحِ الشَّيْءِ", "en": "Said to one who praises a thing too much", "tr": "Bir şeyi fazla öven kimseye söylenir"},
    "askari", ("الْجُزْءُ الْأَوَّلُ، الْمَثَلُ ٧٨٧ (صَفْحَةُ الشَّامِلَةِ ٤٤٨)", "vol. 1, proverb 787 (Shamela p. 448)", "1. cilt, 787. mesel (Şâmile s. 448)"),
    ("مِنْ «قَوْلُهُمْ: دُونَ ذَا» إِلَى «حِمَارُكَ فِي الْبَيْعِ»", "the proverb, its use and its tale, from «قولهم دون ذا» to «حمارك في البيع»", "mesel, kullanılışı ve hikâyesi: «قولهم دون ذا»den «حمارك في البيع»e kadar"),
    left=("بَعْدَهُ أَنَّهُ مِنْ أَمْثَالِ الْعَامَّةِ، وَمَثَلُ «شَاكِهْ» فِي مَعْنَاهُ", "the book goes on that this is a proverb of the common people, and gives «شاكه», the older Arabs' word for it", "kitap bunun halk mesellerinden olduğunu ekler ve Arapların aynı anlamdaki «شاكه» meselini verir"),
    said=("to one who praises a thing too much.", "bir şeyi fazla öven kimseye."),
    hoca=[("«دون» read in nasb on an omitted verb («praise it less than this»)", "«دون» mahzûf bir fiile bağlı olarak mansûb okundu («bundan az öv»)")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE, V_NEW=V_NEW)
