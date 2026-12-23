"""Author content/samples/bayan-amthilat-al-tashbih — a master's own short examples of likening, for Level 2 (v379-STO).

RECEIVED TEXT, VERBATIM: ʿAbd al-Qāhir al-Jurjānī, Asrār al-balāgha (Shamela 8187), pp. 71, 92, 93, 240, 246; six separate places in the order of the
book, every gap marked «[…]»: research/sources/bayan-amthilat-al-tashbih-src.txt.
Run: python3 tools/authoring/author_bayan_amthilat_al_tashbih.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stories379_common import *

SLUG = "bayan-amthilat-al-tashbih"
TITLES = [{"ar": "أَمْثِلَةٌ فِي التَّشْبِيهِ", "en": "Examples of Likening", "tr": "Teşbih Örnekleri"}]
WAJH = ("بِمَا فِي الْكَافِ مِنْ مَعْنَى التَّشْبِيهِ", "the sense of likening in the kāf: it says in what the two are alike", "kâfın teşbih anlamına (benzeme yönünü söyler)")
FI = lambda h=WAJH: PREPT("فِي", "fi", h)
BY = lambda full, lex, p=None: NOUN(full, lex, "majr", by="فِي", p=p)
KH = lambda ar, en, tr: KHM("خَبَرِ «" + ar + "»", "predicate of «" + en + "»", tr)
ZAYD = lambda pre=(), p=None: tok(("وَ" if pre else "") + "زَيْدٌ", "zayd", "propn", ["mubtada-khabar"], ("الْوَاوُ عَاطِفَةٌ، وَزَيْدٌ " if pre else "") + "مُبْتَدَأٌ مَرْفُوعٌ بِالضَّمَّةِ.",
    ("The waw joins; the" if pre else "The") + " mubtadaʾ, in raf' by the ḍamma.", ("Vâv atıf; mübtedâ" if pre else "Mübtedâ") + ", damme ile merfû.", punct=p,
    **({"segments": [{"form": "وَ", "lex": "wa", "pos": "part"}, {"form": "زَيْدٌ", "lex": "zayd", "pos": "propn"}]} if pre else {}))
def ISH(full, lex, built, pre=()):
    b = {"الْكَسْرِ": ("kasra", "kesre"), "السُّكُونِ": ("sukūn", "sükûn")}[built]
    return PART(full, lex, "اسْمُ إِشَارَةٍ مَبْنِيٌّ عَلَى " + built + " فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ.", "A demonstrative, built on " + b[0] + ", in the seat of raf' as the mubtadaʾ.", "İşaret ismi, " + b[1] + " üzere mebnî, mübtedâ olarak mahallen merfû.",
                ["mubtada-khabar", "asma-al-ishara-wa-sighuha"], pre=pre, pos="pron")
MAN_ = ("رَجُلٍ يُمْدَحُ", "a man who is praised", "övülen bir adam")
HUW = lambda full="هُوَ", pre=(): HUWA(full, pre=pre, ref=MAN_)
S1 = [
 SEN(1, "Grammar in speech is like salt in food.", "Sözde nahiv, yemekte tuz gibidir.",
 [NOUN("النَّحْوُ", "nahw-grammar", "mubt"), PREPT("فِي", "fi", KHM("حَالٍ مِنَ «النَّحْوِ»", "ḥāl of «grammar»", "«en-nahv»in hâline")), BY("الْكَلَامِ", "kalam", "،"),
  KAF_N("كَالْمِلْحِ", "milh", KH("النَّحْوُ", "grammar", "«en-nahv»in haberine")), PREPT("فِي", "fi", KHM("حَالٍ مِنَ «الْمِلْحِ»", "ḥāl of «salt»", "«el-milh»in hâline")), BY("الطَّعَامِ", "taam", GAP)]),
 SEN(2, "This is a proof like the sun in clearness.", "Bu, açıklıkta güneş gibi bir delildir.",
 [ISH("هَذِهِ", "hadhihi", "الْكَسْرِ"),
  NOUN("حُجَّةٌ", "hujja", "khabar"), KAF_N("كَالشَّمْسِ", "shams", KHM("نَعْتٍ لِـ«حُجَّةٌ»", "adjective of «a proof»", "«huccetün»ün na'tına")), FI(), BY("الظُّهُورِ", "zuhur", GAP)]),
 SEN(3, "His words are like water in smoothness, like the breeze in softness, and like honey in sweetness.", "Sözleri akıcılıkta su gibi, incelikte meltem gibi, tatlılıkta bal gibidir.",
 [NOUN("أَلْفَاظُهُ", "lafz", "mubt", enc="هُ", ref=("الْمُتَكَلِّمِ", "the speaker", "konuşan")), KAF_N("كَالْمَاءِ", "ma-water", KH("أَلْفَاظُهُ", "his words", "«elfâzuhu»nun haberine")), FI(), BY("السَّلَاسَةِ", "salasa", "،"),
  KAF_N("وَكَالنَّسِيمِ", "nasim", KHM("مَعْطُوفٍ عَلَى الْخَبَرِ", "word conjoined to the predicate", "habere ma'tûfa"), before=("wa",)), FI(), BY("الرِّقَّةِ", "riqqa", "،"),
  KAF_N("وَكَالْعَسَلِ", "asal", KHM("مَعْطُوفٍ عَلَى الْخَبَرِ", "word conjoined to the predicate", "habere ma'tûfa"), before=("wa",)), FI(), BY("الْحَلَاوَةِ", "halawa", GAP)]),
 SEN(4, "Zayd is like the lion,", "Zeyd aslan gibidir;",
 [ZAYD(), KAF_N("كَالْأَسَدِ", "asad", KH("زَيْدٌ", "Zayd", "«Zeyd»in haberine"), p="،")]),
 SEN(5, "this news is like the sun in being known to all,", "bu haber meşhurlukta güneş gibidir,",
 [ISH("وَهَذَا", "hadha", "السُّكُونِ", ("wa",)),
  NOUN("الْخَبَرُ", "khabar-news", "badal", "raf", of=("هَذَا", "this", "hâzâ")), KAF_N("كَالشَّمْسِ", "shams", KH("هَذَا", "this", "«hâzâ»nın haberine")), FI(), BY("الشُّهْرَةِ", "shuhra", "،")]),
 SEN(6, "and he has a judgement like the sword in its keenness.", "ve onun, keskinlikte kılıç gibi bir görüşü vardır.",
 [PRON_J("وَلَهُ", "li", "هُ", FIRST, ref=("زَيْدٍ", "Zayd", "Zeyd"), pre=("wa",)), NOUN("رَأْيٌ", "ray", "mubtm"), KAF_N("كَالسَّيْفِ", "sayf", KHM("نَعْتٍ لِـ«رَأْيٌ»", "adjective of «a judgement»", "«re'yün»ün na'tına")), FI(), BY("الْمَضَاءِ", "madaa-keenness", GAP)]),
 SEN(7, "He is like the lion, and he is like the sun, and he is like the sea.", "O aslan gibidir, o güneş gibidir, o deniz gibidir.",
 [HUW(), KAF_N("كَالْأَسَدِ", "asad", KH("هُوَ", "he", "«hüve»nin haberine")), HUW("وَهُوَ", ("wa",)), KAF_N("كَالشَّمْسِ", "shams", KH("هُوَ", "he", "«hüve»nin haberine")),
  HUW("وَهُوَ", ("wa",)), KAF_N("كَالْبَحْرِ", "bahr", KH("هُوَ", "he", "«hüve»nin haberine"), p=GAP)]),
 SEN(8, "Zayd is the lion and the sun and the sea; and Zayd is a lion and a sun and a full moon and a sea.", "Zeyd aslandır, güneştir, denizdir; Zeyd bir aslan, bir güneş, bir dolunay, bir denizdir.",
 [ZAYD(), NOUN("الْأَسَدُ", "asad", "khabar", note=(" — وَحُذِفَتِ الْكَافُ، وَالْمَعْنَى: كَالْأَسَدِ", " — the kāf is dropped; the sense is «like the lion»", " — kâf hazfedilmiştir, mânâ «aslan gibi»dir")),
  NOUN("وَالشَّمْسُ", "shams", "atf", "raf", of=("الْأَسَدُ", "the lion", "el-esedü"), pre=("wa",)), NOUN("وَالْبَحْرُ", "bahr", "atf", "raf", of=("الْأَسَدُ", "the lion", "el-esedü"), pre=("wa",)),
  ZAYD(("wa",)), NOUN("أَسَدٌ", "asad", "khabar", note=(" — وَحُذِفَتِ الْكَافُ وَصَارَ الْمُشَبَّهُ بِهِ خَبَرًا", " — the kāf is dropped and what he is likened to stands as the predicate", " — kâf hazfedilmiş, müşebbeh bih haber olmuştur")),
  NOUN("وَشَمْسٌ", "shams", "atf", "raf", of=("أَسَدٌ", "a lion", "esedün"), pre=("wa",)), NOUN("وَبَدْرٌ", "badr", "atf", "raf", of=("أَسَدٌ", "a lion", "esedün"), pre=("wa",)), NOUN("وَبَحْرٌ", "bahr", "atf", "raf", of=("أَسَدٌ", "a lion", "esedün"), pre=("wa",), p=".")]),
]
NEW = {
 "salasa": NN("سَلَاسَة", "س ل س", "smoothness, ease (of words, of water)", "akıcılık, kolaylık (söz, su için)", level=4),
 "madaa-keenness": NN("مَضَاء", "م ض ي", "keenness, cutting through (of a sword, of a resolve)", "keskinlik, kesip geçme (kılıç, azim için)", level=4),
}
GLOSS_HERE = {"zuhur": ("being plain to see, clearness", "açık olma, belirginlik"), "riqqa": ("softness, thinness", "incelik, yumuşaklık"), "lafz": ("a word, a wording (pl. أَلْفَاظ)", "söz, lafız (ç. أَلْفَاظ)")}
CHANGED = [("الرٍّقة", "الرِّقَّةِ")]   # two kasras on the rāʾ: a slip of typing, the word is الرِّقَّة
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 2, TITLES[0],
    {"ar": "مِنْ كَلَامِ عَبْدِ الْقَاهِرِ الْجُرْجَانِيِّ", "en": "In the words of ʿAbd al-Qāhir al-Jurjānī", "tr": "Abdülkāhir el-Cürcânî'nin sözleriyle"},
    "asrar", ("ص ٧١، ٩٢، ٩٣، ٢٤٠، ٢٤٦ (صَفَحَاتُ الشَّامِلَةِ ٦٩، ٩٠، ٩١، ٢٣٨، ٢٤٤)", "pp. 71, 92, 93, 240, 246 (Shamela pp. 69, 90, 91, 238, 244)", "s. 71, 92, 93, 240, 246 (Şâmile s. 69, 90, 91, 238, 244)"),
    ("أَمْثِلَتُهُ الْقَصِيرَةُ فِي التَّشْبِيهِ مِنْ سِتَّةِ مَوَاضِعَ عَلَى تَرْتِيبِ الْكِتَابِ، وَمَا بَيْنَهَا مَتْرُوكٌ مُعَلَّمٌ عَلَيْهِ بِـ«[…]»", "his own short examples of likening, from six places in the order of the book; what stands between them is left out, and each gap is marked «[…]» in the text", "teşbih hakkındaki kısa örnekleri, kitabın sırasıyla altı yerden; aralarındakiler alınmadı, her boşluk metinde «[…]» ile gösterildi"),
    changed=CHANGED,
    left=("", "his discussion of each example; the text is not one running passage of the author's", "her örneğin açıklaması; metin müellifin kesintisiz bir pasajı değildir"),
    hoca=[("the first example is quoted by the author as people's saying («في قولهم»), the third as someone's word in praise of speech («قوله في صفة الكلام»)", "ilk örneği müellif «في قولهم» diye halkın sözü, üçüncüyü «قوله في صفة الكلام» diye sözü öven birinin ifadesi olarak nakleder"),
          ("p. 247 adds that the noun after a dropped kāf may be definite or indefinite, both good; the two halves of the last line show it", "247. sayfada kâf hazfedilince ismin mârife de nekre de olabileceği, ikisinin de güzel olduğu söylenir; son satırın iki yarısı bunu gösterir")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE, CHANGED=CHANGED)
