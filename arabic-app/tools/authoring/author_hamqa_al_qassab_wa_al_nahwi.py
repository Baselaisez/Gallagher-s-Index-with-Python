"""Author content/samples/hamqa-al-qassab-wa-al-nahwi — the butcher answers a grammarian with the wrong dual (v491-STA).

RECEIVED TEXT, VERBATIM: Ibn al-Jawzī, Akhbār al-ḥamqā p. 122 (Shamela 11068, p. 134): research/sources/hamqa-al-qassab-wa-al-nahwi-src.txt
«بدرهمان» is a quoted mistake (the token carries «lahn»); «يا ثقيلان» after it is right. The next report on the page is coarse and is not taken.
Run: python3 tools/authoring/author_hamqa_al_qassab_wa_al_nahwi.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from nukat491_common import *

SLUG = "hamqa-al-qassab-wa-al-nahwi"
ZD = ("أَبِي زَيْدٍ", "Abū Zayd", "Ebû Zeyd"); QS = ("الْقَصَّابِ", "the butcher", "kasap")
TITLES = [{"ar": "الْقَصَّابُ وَالنَّحْوِيُّ", "en": "The Butcher and the Grammarian", "tr": "Kasap ile Nahivci"}]
S1 = [
 SEN(1, "It is told of Abū Zayd the grammarian that he said: I stopped at a butcher's, and he had tripes,", "Nahivci Ebû Zeyd'den nakledilir; dedi ki: Bir kasabın önünde durdum, yanında işkembeler vardı;",
 [WA_AN(), NOUN("أَبِي", "ab", "majr", by="عَنْ", sign="5", mudaf=True), NAME("زَيْدٍ", "zayd", "mi"), NOUN("النَّحْوِيِّ", "nahwi", "naat", "jarr", of=("أَبِي زَيْدٍ", "Abū Zayd", "Ebû Zeyd")),
  QALA_HID(ZD), VERB("وَقَفْتُ", "waqafa", "mtu", g=["mithal-verbs"]), PREPT("عَلَى", "ala", hg("وَقَفْتُ", "stopped", "«vakaftü»ye")), NOUN("قَصَّابٍ", "qassab", "majr", by="عَلَى"),
  NOUN("وَعِنْدَهُ", "inda", "zarf", enc="هُ", ref=QS, pre=("wa-hal",), note=("، مُتَعَلِّقٌ بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ", "; it hangs on an omitted predicate placed first", "; mahzûf haber-i mukaddeme müteallik")),
  NOUN("بُطُونٌ", "batn", "mubtm", note=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ", "; the clause is a ḥāl, in the seat of nasb", "; cümle hâl olarak mahallen mansûb"), p="،")]),
 SEN(2, "and I said: «How much are the two tripes?»", "dedim ki: «Şu iki işkembe kaça?»",
 [VERB("فَقُلْتُ", "qala", "mtu", g=["hollow-verbs"], pre=("fa",), cl=QALA_W, p=":"),
  tok("بِكَمِ", "kam", "noun", ["al-istifham", "al-kinayat-wal-zuruf-al-mabniyya", "huruf-jarr", "iltiqa-al-sakinayn"] if (ROOT / "content/grammar/iltiqa-al-sakinayn.json").exists() else ["al-istifham", "al-kinayat-wal-zuruf-al-mabniyya", "huruf-jarr"],
      "الْبَاءُ حَرْفُ جَرٍّ، وَ«كَمْ» اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ، حُرِّكَ بِالْكَسْرِ لِالْتِقَاءِ السَّاكِنَيْنِ — وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ.",
      "The ba is a jarr letter, and كَمْ «how much?» a question noun built on sukūn, in the seat of jarr (its kasra only parts two resting letters); the phrase hangs on an omitted predicate placed first.",
      "Bâ cer harfi; «kem» (ne kadar?) sükûn üzere mebnî soru ismi, mahallen mecrûr, iki sâkin yan yana geldiği için kesre aldı; câr-mecrûr mahzûf haber-i mukaddeme müteallik.",
      segments=[seg("بِ", "bi", "prep"), seg("كَمِ", "kam", "noun")]),
  LINK(NOUN("الْبَطْنَانِ", "batn", "mubtm", sign="du", p="؟"), "al-muthanna")]),
 SEN(3, "He said: «For two dirhams, you two bores!» (and he gave «two dirhams» the wrong ending)", "Kasap: «İki dirheme, ey iki can sıkıcı!» dedi («iki dirhem»in sonunu yanlış söyleyerek).",
 [QALA_HID(QS, pre=("fa",)), LAHN(NOUN("بِدِرْهَمَانِ", "dirham", "majr", sign="du", pre=("bi",)), "بِدِرْهَمَيْنِ", "the butcher leaves the dual its alif after the ba", "kasap, bâdan sonra tesniyenin elifini bırakır", ("، بِالْيَاءِ لِأَنَّهُ مُثَنًّى بَعْدَ الْبَاءِ", ", with the ya: a dual after the ba", ", yâ ile: bâdan sonra gelen tesniye"), g=["al-muthanna", "huruf-jarr"]),
  YA(), LINK(tok("ثَقِيلَانِ", "thaqil", "noun", ["vocative-munada", "al-muthanna"], "مُنَادًى نَكِرَةٌ مَقْصُودَةٌ مَبْنِيٌّ عَلَى الْأَلِفِ لِأَنَّهُ مُثَنًّى، فِي مَحَلِّ نَصْبٍ.", "Called (munādā), an indefinite meant for two certain people: built on the alif because it is a dual, in the seat of nasb.",
      "Münâdâ, kastedilmiş nekre: tesniye olduğu için elif üzere mebnî, mahallen mansûb.", punct="."), "al-muthanna")]),
]
NEW = {"qassab": NN("قَصَّاب", "ق ص ب", "a butcher", "kasap", level=3)}
GLOSS_HERE = {"batn": ("a belly; here tripe, the stomach of a sheep (pl. بُطُونٌ)", "karın; burada işkembe (çoğ. بُطُونٌ)"), "thaqil": ("heavy; of a person: tiresome, a bore", "ağır; insan için: can sıkıcı"), "kam": ("how much? how many? (a question noun)", "ne kadar? kaç? (soru ismi)"),
 "waqafa": ("to stop, to stand", "durmak"), "zayd": ("Zayd — here in the kunya of Abū Zayd al-Anṣārī, the grammarian of al-Baṣra (d. 215 AH)", "Zeyd — burada Basralı nahivci Ebû Zeyd el-Ensârî'nin (ö. 215) künyesinde"), "nahwi": ("a grammarian", "nahivci"), "dirham": ("a dirham, a silver coin", "dirhem, gümüş para")}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 3, {"ar": "الْقَصَّابُ وَالنَّحْوِيُّ", "en": "The Butcher and the Grammarian", "tr": "Kasap ile Nahivci"},
    {"ar": "بِكَمِ الْبَطْنَانِ؟", "en": "The wrong dual, and the right one", "tr": "Yanlış tesniye ve doğrusu"},
    "hamqa", ("ص ١٢٢ (صَفْحَةُ الشَّامِلَةِ ١٣٤)", "p. 122 (Shamela p. 134)", "s. 122 (Şâmile s. 134)"),
    ("خَبَرٌ وَاحِدٌ تَامٌّ مِنْ «وَعَنْ أَبِي زَيْدٍ» إِلَى «يَا ثَقِيلَانِ»", "one whole report, from «وعن أبي زيد» to «يا ثقيلان»", "«وعن أبي زيد»den «يا ثقيلان»a kadar tam bir haber"),
    vow="none", kept=[("«بِدِرْهَمَانِ»، وَهُوَ لَحْنُ الْقَصَّابِ، وَقَدْ أُعْلِمَ عَلَيْهِ", "«بدرهمان»: the butcher's mistake, marked as a quoted one", "«بدرهمان»: kasabın hatası; aktarılan hata olarak işaretlendi")],
    left=("خَبَرٌ آخَرُ بَعْدَهُ فِي مَعْنَاهُ فِيهِ فُحْشٌ", "another telling of the same tale follows on the page; its answer is coarse", "sayfada aynı hikâyenin başka bir rivayeti gelir; cevabı kabadır"),
    hoca=[("«يا ثقيلان» is right as it stands: an indefinite meant for certain people, built on the alif", "«يا ثقيلان» olduğu gibi doğrudur: kastedilmiş nekre, elif üzere mebnî"),
          ("the grammarian stands alone in the tale; why the butcher says «you two» is not told", "hikâyede nahivci tektir; kasabın niçin «ikiniz» dediği anlatılmaz")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE)
