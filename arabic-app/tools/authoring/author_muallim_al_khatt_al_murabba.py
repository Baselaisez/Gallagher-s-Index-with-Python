"""Author content/samples/hadith-muallim-al-khatt-al-murabba — a square, a line and small lines: a lesson drawn (v494-MUA).

RECEIVED TEXT, VERBATIM: al-Bukhārī, al-Ṣaḥīḥ (Shamela 1681), no. 6417, 8:89: research/sources/hadith-muallim-al-khatt-al-murabba-src.txt.
Run: python3 tools/authoring/author_muallim_al_khatt_al_murabba.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from muallim494_common import *

SLUG = "hadith-muallim-al-khatt-al-murabba"
IM = ("عَبْدِ اللَّهِ بْنِ مَسْعُودٍ", "ʿAbd Allāh ibn Masʿūd", "Abdullah b. Mes'ûd"); SQ = ("الْخَطِّ الْمُرَبَّعِ", "the square", "kare"); MANK = ("الْإِنْسَانِ", "the human being", "insan"); MID = ("الْخَطِّ الْأَوْسَطِ", "the middle line", "ortadaki çizgi")
TERM = ("الْأَجَلِ", "the appointed term", "ecel")
TITLES = [{"ar": "خَطٌّ مُرَبَّعٌ", "en": "A Square and a Line", "tr": "Bir Kare ve Bir Çizgi"}]
def KHATTA(doer=False): return VERB("خَطَّ" if doer else "وَخَطَّ", "khatta", "m", g=["doubled-verbs"], **(dict(doer_after=True, cl=MAQUL) if doer else dict(hid="هُوَ", ref=NABI, pre=("wa",))))
def FIL_WASAT(hang, p=None): return [PREPT("فِي", "fi", hang), NOUN("الْوَسَطِ", "wasat", "majr", by="فِي", p=p)]
SILA_H = ("بِمَحْذُوفٍ صِلَةِ الْمَوْصُولِ", "an omitted verb, the relative's ṣila", "mahzûf sılaya")
def NAAT_H(ar, en, tr): return ("بِمَحْذُوفٍ نَعْتٍ لِـ«" + ar + "»", "an omitted adjective of «" + en + "»", "«" + tr + "»in mahzûf na'tına")
def HADHA_M(full="هَذَا", lex="hadha", pre=(), cl=("", "", ""), built="السُّكُونِ"):
    return ISHARA_T(full, lex, "فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ" + cl[0], "in the seat of raf' as the mubtadaʾ" + cl[1], "mübtedâ olarak mahallen merfû" + cl[2], built=built, g=["mubtada-khabar"], pre=pre)
def HADHA_F(p): return ISHARA_T("هَذَا", "hadha", "فِي مَحَلِّ رَفْعٍ فَاعِلٌ — وَهُوَ وَاحِدٌ مِنَ الْخُطُوطِ الصِّغَارِ", "in the seat of raf' as the doer — one of the small lines", "fâil olarak mahallen merfû — küçük çizgilerden biri", g=["fail"], p=p)
def ALLADHI_S(seat, p=None): return PART("الَّذِي", "alladhi", "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ " + seat[0] + ".", "A relative noun «which», built, " + seat[1] + ".", "İsm-i mevsûl «ki», mebnî, " + seat[2] + ".", ["ism-mawsul"], p=p, pos="pron")
NAAT_R = ("فِي مَحَلِّ رَفْعٍ نَعْتٌ لِاسْمِ الْإِشَارَةِ", "in the seat of raf', an adjective of «this»", "işaret isminin na'tı, mahallen merfû")
IN_ = lambda pre: PART(("فَ" if pre == ("fa-isti",) else "وَ") + "إِنْ", "in-shartiyya", "حَرْفُ شَرْطٍ جَازِمٌ مَبْنِيٌّ عَلَى السُّكُونِ.", "إِنْ «if», a particle of condition that puts the verb in jazm.", "«İn» — cezmeden şart harfi.", ["in-shartiyya", "huruf-al-shart-fil-kafiya"], pre=pre)
def MISS(p=None): return VERB("أَخْطَأَهُ", "akhtaa", "ms", form="form-iv-verbs", g=["mahmuz-verbs"], enc="هُ", encref=MANK, doer_after=True)
def BITE(): return VERB("نَهَشَهُ", "nahasha", "m", enc="هُ", encref=MANK, doer_after=True, cl=(" — وَالْجُمْلَةُ جَوَابُ الشَّرْطِ فِي مَحَلِّ جَزْمٍ", "; the verb answers the condition, in the seat of jazm", "; fiil şartın cevabıdır, mahallen meczûm"))
S1 = [
 SEN(1, "From ʿAbd Allāh (may God be pleased with him), who said:", "Abdullah'tan (Allah ondan razı olsun); dedi ki:",
 [AN("عَنْ", YURWA), NOUN("عَبْدِ", "abd", "majr", by="عَنْ", mudaf=True), ALLAH_MI(), *RADIYA(IM), QALA_HID(IM)]),
 SEN(2, "The Prophet (peace and blessings be upon him) drew a square,", "Peygamber (sallallâhu aleyhi ve sellem) bir kare çizdi;",
 [KHATTA(True), NABI_N("fail"), NOUN("خَطًّا", "khatt", "maful"), NOUN("مُرَبَّعًا", "murabba", "naat", "nasb", of=("خَطًّا", "a line", "hattan"), g=["ism-maful"], p="،")]),
 SEN(3, "and he drew a line in the middle, going out of it,", "ortasına, karenin dışına çıkan bir çizgi çizdi;",
 [KHATTA(), NOUN("خَطًّا", "khatt", "maful"), FIL_WASAT(NAAT_H("خَطًّا", "a line", "hattan")), NOUN("خَارِجًا", "kharij", "naat", "nasb", of=("خَطًّا", "a line", "hattan"), g=["ism-fail"]), PRON_J("مِنْهُ", "min", "هُ", hg("خَارِجًا", "going out", "«hâricen»e"), SQ, p="،")]),
 SEN(4, "and he drew small lines toward the one in the middle,", "ortadaki bu çizgiye doğru küçük çizgiler çizdi,",
 [KHATTA(), NOUN("خُطُطًا", "khatt", "maful", g=["jam-taksir"], note=(" — جَمْعُ «خَطٍّ»", "; the plural of «khaṭṭ»", "; «hatt»ın çoğulu")), NOUN("صِغَارًا", "saghir", "naat", "nasb", of=("خُطُطًا", "lines", "hututan"), g=["jam-taksir"]),
  PREPT("إِلَى", "ila", hg("خَطَّ", "drew", "«hatta»ya")), ISHARA_T("هَذَا", "hadha", "فِي مَحَلِّ جَرٍّ بِـ«إِلَى»", "in the seat of jarr after إِلَى", "«ilâ» ile mahallen mecrûr"),
  ALLADHI_S(("فِي مَحَلِّ جَرٍّ نَعْتٌ لِاسْمِ الْإِشَارَةِ", "in the seat of jarr, an adjective of «this»", "işaret isminin na'tı, mahallen mecrûr")), FIL_WASAT(SILA_H)]),
 SEN(5, "from its side that is in the middle.", "onun ortada kalan yanından.",
 [PREPT("مِنْ", "min", hg("خَطَّ", "drew", "«hatta»ya")), NOUN("جَانِبِهِ", "janib", "majr", by="مِنْ", enc="هِ", ref=MID), ALLADHI_S(("فِي مَحَلِّ جَرٍّ نَعْتٌ لِـ«جَانِبِهِ»", "in the seat of jarr, an adjective of «its side»", "«cânibihî»nin na'tı, mahallen mecrûr")), FIL_WASAT(SILA_H, p="،")]),
 SEN(6, "And he said: «This is the human being,", "Ve dedi ki: «Bu insandır;",
 [QALA_HID(NABI, pre=("wa",)), HADHA_M(cl=MAQUL_N), NOUN("الْإِنْسَانُ", "insan", "khabar")]),
 SEN(7, "and this is his term, surrounding him — or: it has surrounded him.", "bu da onu kuşatan, yahut kuşatmış olan ecelidir.",
 [HADHA_M("وَهَذَا", pre=("wa",)), NOUN("أَجَلُهُ", "ajal", "khabar", enc="هُ", ref=MANK), NOUN("مُحِيطٌ", "muhit", "khabar", g=["ism-fail"], note=(" — وَهُوَ خَبَرٌ ثَانٍ", "; it is a second khabar", "; ikinci haberdir")), PRON_J("بِهِ", "bi", "هِ", hg("مُحِيطٌ", "surrounding", "«muhîtun»a"), MANK, p="،"),
  PART("أَوْ", "aw", "حَرْفُ عَطْفٍ مَبْنِيٌّ عَلَى السُّكُونِ — وَهُوَ هُنَا لِشَكِّ الرَّاوِي فِي اللَّفْظِ.", "أَوْ «or» conjoins — here the narrator is not sure which of the two wordings he heard.", "«Ev» atıf harfi — burada râvi iki lafızdan hangisini işittiğinde tereddüt etmiştir.", ["atf-nasaq"]),
  QAD(), VERB("أَحَاطَ", "ahata", "m", form="form-iv-verbs", g=["hollow-verbs"], hid="هُوَ", ref=TERM), PRON_J("بِهِ", "bi", "هِ", hg("أَحَاطَ", "surrounded", "«ehâta»ya"), MANK, p="،")]),
 SEN(8, "This one that goes out is his hope,", "Şu dışarı çıkan ise onun emelidir;",
 [HADHA_M("وَهَذَا", pre=("wa",)), ALLADHI_S(NAAT_R), HUWA("هُوَ", ref=("«الَّذِي»", "«which»", "«ellezî»"), extra=(" — وَالْجُمْلَةُ صِلَةُ الْمَوْصُولِ لَا مَحَلَّ لَهَا", "; the sentence is the relative's ṣila and has no seat", "; cümle sıladır, mahalli yoktur")),
  NOUN("خَارِجٌ", "kharij", "khabar", g=["ism-fail"], note=(" — خَبَرُ «هُوَ»", "; the predicate of «it»", "; «hüve»nin haberi")), NOUN("أَمَلُهُ", "amal", "khabar", enc="هُ", ref=MANK, note=(" — خَبَرُ «هَذَا»", "; the predicate of «this»", "; «hâzâ»nın haberi"), p="،")]),
 SEN(9, "and these small lines are the things that befall him.", "bu küçük çizgiler de başına gelen şeylerdir.",
 [HADHA_M("وَهَذِهِ", "hadhihi", pre=("wa",), built="الْكَسْرِ"), NOUN("الْخُطُطُ", "khatt", "badal", "raf", of=("هَذِهِ", "these", "hâzihî"), g=["jam-taksir"]), NOUN("الصِّغَارُ", "saghir", "naat", "raf", of=("الْخُطُطُ", "the lines", "el-hutut"), g=["jam-taksir"]), NOUN("الْأَعْرَاضُ", "arad", "khabar", g=["jam-taksir"], p="،")]),
 SEN(10, "If this one misses him, that one bites him;", "Biri onu ıskalarsa öteki ısırır;",
 [IN_(("fa-isti",)), MISS(), HADHA_F(None), BITE(), HADHA_F("،")]),
 SEN(11, "and if that one misses him, this one bites him.»", "öteki ıskalarsa beriki ısırır.»",
 [IN_(("wa",)), MISS(), HADHA_F(None), BITE(), HADHA_F(".")]),
]
NEW = {
 "murabba": NN("مُرَبَّع", "ر ب ع", "square, four-sided", "kare, dört köşeli", level=4),
 "nahasha": NV("نَهَشَ", "ن ه ش", "I", "to bite, to snap at (as a snake or a wolf does)", "ısırmak (yılan yahut kurt gibi)", level=5),
}
V_NEW = {"nahasha": SG.sound1("fataha", "نَهَش", "نْهَش", "اِنْهَش", "نَهْش", "نَاهِش", "مَنْهُوش", "نُهِشَ", "يُنْهَشُ", "نَهَشَهُ يَنْهَشُهُ: عَضَّهُ أَوْ أَخَذَهُ بِأَضْرَاسِهِ.")}
GLOSS_HERE = {"radiya": ("to be pleased; رَضِيَ اللَّهُ عَنْهُ: may God be pleased with him", "razı olmak; رَضِيَ اللَّهُ عَنْهُ: Allah ondan razı olsun"), "khatta": ("to draw (a line)", "(çizgi) çizmek"), "khatt": ("a line; pl. خُطُط", "çizgi; ç. خُطُط"), "arad": ("a thing that befalls a person: illness, loss …", "insanın başına gelen şey: hastalık, kayıp …"), "kharij": ("going out, outside", "dışarı çıkan, dıştaki"),
              "akhtaa": ("to miss (a mark), not to hit", "ıskalamak, isabet etmemek"), "ajal": ("the appointed term, the hour of death", "ecel"), "amal": ("hope, long hope", "emel, uzun ümit"), "saghir": ("small", "küçük"), "abd": ("servant; in the name عَبْدُ اللَّهِ", "kul; عَبْدُ اللَّهِ adında")}
CHAPS = [S1]
CHANGED = [("الْخُِطُطُ", "الْخُطُطُ")]
MANIFEST = manifest376(SLUG, 3, TITLES[0],
    {"ar": "رَسْمٌ يَشْرَحُ الْإِنْسَانَ وَأَمَلَهُ وَأَجَلَهُ", "en": "A drawing that shows a person, his hope and his term", "tr": "İnsanı, emelini ve ecelini gösteren bir çizim"},
    "bukhari", ("رَقْمُ ٦٤١٧، ج ٨ ص ٨٩", "no. 6417, 8:89", "no. 6417, 8:89"),
    ("مِنْ «عَنْ عَبْدِ اللَّهِ» إِلَى «نَهَشَهُ هَذَا»", "from «عن عبد الله» to «نهشه هذا»", "«عن عبد الله»dan «نهشه هذا»ya kadar"), vow="full", changed=CHANGED,
    left=("قَبْلَهُ سَائِرُ الْإِسْنَادِ إِلَى عَبْدِ اللَّهِ، وَهُوَ ابْنُ مَسْعُودٍ", "before it stands the rest of the chain, down to ʿAbd Allāh, who is Ibn Masʿūd", "öncesinde Abdullah'a, yani İbn Mes'ûd'a kadar isnadın gerisi durur"),
    extra=ADD(("وَعَلَامَتَا «ﷺ» وَ«﵁» فِي الْمَطْبُوعِ مَكْتُوبَتَانِ هُنَا بِأَلْفَاظِهِمَا. ", "The print's signs «ﷺ» and «﵁» are written out here in their words. ", "Baskıdaki «ﷺ» ve «﵁» işaretleri burada kelimeleriyle yazıldı. "),
              ("وَطَبْعَتُهُ تَضَعُ عَلَى «الخطط» الضَّمَّةَ وَالْكَسْرَةَ مَعًا، وَأَثْبَتْنَا الضَّمَّ. ", "On «الخطط» the print sets both a ḍamma and a kasra; we write the ḍamma. ", "Baskı «الخطط» kelimesine hem damme hem kesre koyar; biz dammeyi yazdık. "),
              SOUND("رَوَاهُ الْبُخَارِيُّ فِي صَحِيحِهِ", "in al-Bukhārī's Ṣaḥīḥ", "Buhârî'nin Sahîh'indedir"),
              SERIES("فِي بَابِ التَّعْلِيمِ بِالرَّسْمِ عَلَى الْأَرْضِ وَالتُّرَابِ", "under teaching by drawing on the ground", "yere ve toprağa çizerek öğretme başlığı altındadır")),
    hoca=[("this narration does not say on what he drew, and we do not say it", "bu rivayet neyin üzerine çizdiğini söylemez; biz de söylemedik"),
          ("the commentators draw the figure in more than one way; the picture on the cover is only one simple reading of the words", "şârihler şekli birkaç türlü çizer; kapaktaki çizim kelimelerin yalnızca sade bir okunuşudur"),
          ("«خَطًّا» is taken as the object (what was drawn); it could also be the absolute object", "«خَطًّا» mef'ûlün bih (çizilen şey) sayıldı; mef'ûl-i mutlak da olabilir"),
          ("«مُحِيطٌ بِهِ» is taken as a second khabar", "«مُحِيطٌ بِهِ» ikinci haber sayıldı")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE, V_NEW=V_NEW, CHANGED=CHANGED)
