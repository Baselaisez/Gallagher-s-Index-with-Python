"""Author content/samples/adhkiya-al-asmai-wa-al-qirba — a child says «its mouth» three times, in three cases (v491-STA).

RECEIVED TEXT, VERBATIM: Ibn al-Jawzī, al-Adhkiyāʾ p. 197 (Shamela 6938, p. 201), one report: research/sources/adhkiya-al-asmai-wa-al-qirba-src.txt
Run: python3 tools/authoring/author_adhkiya_al_asmai_wa_al_qirba.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from nukat491_common import *

SLUG = "adhkiya-al-asmai-wa-al-qirba"
AS = ("الْأَصْمَعِيِّ", "al-Aṣmaʿī", "Asmaî"); BOY = ("الصَّبِيِّ", "the boy", "çocuk"); QI = ("الْقِرْبَةِ", "the water-skin", "kırba")
TITLES = [{"ar": "الْأَصْمَعِيُّ وَالْقِرْبَةُ", "en": "Al-Aṣmaʿī and the Water-skin", "tr": "Asmaî ve Kırba"}]
def KHMQ(en="khabar placed first"): return ("، مُتَعَلِّقٌ بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ", "; it hangs on an omitted predicate placed first", "; mahzûf haber-i mukaddeme müteallik")
S1 = [
 SEN(1, "Al-Aṣmaʿī said: While I was in one of the deserts,", "Asmaî dedi ki: Çöllerden birindeyken",
 [QALA_AFTER(), NAME("الْأَصْمَعِيُّ", "asmai", "fail", p=":"),
  tok("بَيْنَا", "bayna-a", "noun", ["maful-fih"], "ظَرْفُ زَمَانٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ، مُضَافٌ إِلَى الْجُمْلَةِ بَعْدَهُ، مُتَعَلِّقٌ بِمَا فِي «إِذَا» مِنْ مَعْنَى الْمُفَاجَأَةِ.",
      "«while», an adverb of time, built, in the seat of nasb, annexed to the sentence after it; it hangs on the sense of suddenness in إِذَا below.", "«iken», zaman zarfı, mebnî, mahallen mansûb, sonrasındaki cümleye muzâf; aşağıdaki izâ'nın ansızınlık anlamına müteallik."),
  HUWA("أَنَا", lex="ana", ref=AS), PREPT("فِي", "fi", KHM("خَبَرِ الْمُبْتَدَأِ", "khabar", "habere")), NOUN("بَعْضِ", "bad", "majr", by="فِي", mudaf=True), NOUN("الْبَوَادِي", "badiya", "mi", sign="manqy", p="،")]),
 SEN(2, "suddenly there was a boy (or he said: a girl) with a water-skin that was too much for him, and in it was water,", "bir de baktım ki bir oğlan (yahut «bir kız» dedi); yanında ona ağır gelmiş, içinde su olan bir kırba var;",
 [PART("إِذَا", "idha-fujaiyya", "إِذَا لِلْمُفَاجَأَةِ، حَرْفٌ مَبْنِيٌّ عَلَى السُّكُونِ لَا مَحَلَّ لَهُ، وَبَعْدَهُ جُمْلَةٌ اسْمِيَّةٌ.", "إِذَا of surprise, «and there!»; it has no seat, and a nominal sentence follows it.", "Ansızınlık bildiren «izâ» («bir de baktım ki»); mahalli yoktur, sonrasında isim cümlesi gelir.", ["idha-shartiyya"]),
  HUWA("أَنَا", lex="ana", ref=AS), NOUN("بِصَبِيٍّ", "sabi-boy", "majr", pre=("bi",), note=HG(KHM("خَبَرِ الْمُبْتَدَأِ", "khabar", "habere"))),
  PART("أَوْ", "aw", "حَرْفُ عَطْفٍ لِلشَّكِّ مَبْنِيٌّ عَلَى السُّكُونِ.", "أَوْ «or», a conjunction: the teller is not sure.", "«Ev» (yahut) atıf harfi; anlatan emin değildir.", ["atf-nasaq"]),
  VERB("قَالَ", "qala", "m", g=["hollow-verbs"], hid="هُوَ", ref=AS, note=(" — وَالْجُمْلَةُ اعْتِرَاضٌ مِنَ الرَّاوِي", "; the clause is the teller's own remark, set in between", "; cümle, râvinin araya soktuğu sözdür"), p=":"),
  NOUN("صَبِيَّةٍ", "sabiyya", "atf", "jarr", of=("صَبِيٍّ", "a boy", "«sabiyyin»"), p="،"),
  NOUN("مَعَهُ", "maa", "zarf", enc="هُ", ref=BOY, note=KHMQ()), NOUN("قِرْبَةٌ", "qirba", "mubtm", note=(" — وَالْجُمْلَةُ فِي مَحَلِّ جَرٍّ نَعْتٌ لِـ«صَبِيٍّ»", "; the clause is an adjective of «a boy», in the seat of jarr", "; cümle «sabiyyin»in na'tı, mahallen mecrûr")),
  QAD(), VERB("غَلَبَتْهُ", "ghalaba", "mt", hid="هِيَ", ref=QI, enc="هُ", encref=BOY, cl=NAAT_RAF, p="،"),
  PRON_J("فِيهَا", "fi", "هَا", KHM("خَبَرٍ مُقَدَّمٍ", "predicate placed first", "haber-i mukaddeme"), ref=QI), NOUN("مَاءٌ", "ma-water", "mubtm", note=NAAT_RAF, p="،")]),
 SEN(3, "and he was calling: «Father! Hold its mouth! Its mouth has beaten me! I have no strength for its mouth!»", "«Babacığım! Ağzını tut! Ağzı beni yendi! Ağzına gücüm yetmiyor!» diye sesleniyordu.",
 [HUWA("وَهُوَ", pre=("wa-hal",), ref=BOY, extra=HAL_WAW), VERB("يُنَادِي", "nada", "uy", form="form-iii-verbs", g=["naqis-verbs"], hid="هُوَ", ref=BOY, cl=KH_MUBT, p=":"), YA(),
  tok("أَبَتِ", "ab", "noun", ["vocative-munada", "ya-al-mutakallim", "idafa-definiteness"], "مُنَادًى مُضَافٌ مَنْصُوبٌ بِفَتْحَةٍ مُقَدَّرَةٍ، وَالتَّاءُ عِوَضٌ عَنْ يَاءِ الْمُتَكَلِّمِ الْمَحْذُوفَةِ، وَالْكَسْرَةُ دَلِيلُ الْيَاءِ.",
      "Called (munādā) and annexed, in nasb by an estimated fatḥa; the ta stands for the dropped ya «my», and the kasra points to it.", "Muzâf münâdâ, takdîrî fetha ile mansûb; tâ, düşen mütekellim yâsının yerini tutar, kesre onu gösterir.", punct="،"),
  VERB("أَدْرِكْ", "adraka", "amr", form="form-iv-verbs"), LINK(NOUN("فَاهَا", "fam", "maful", sign="5", enc="هَا", ref=QI, p="،"), "five-nouns"),
  VERB("غَلَبَنِي", "ghalaba", "m", doer_after=True, enc="نِي", encref=BOY, note=WIQAYA), LINK(NOUN("فُوهَا", "fam", "fail", sign="5", enc="هَا", ref=QI, p="،"), "five-nouns"),
  PART("لَا", "la-nafiya", "نَافِيَةٌ لِلْجِنْسِ، حَرْفٌ يَعْمَلُ عَمَلَ «إِنَّ».", "The لَا that denies the whole kind; it works like إِنَّ.", "Cinsi nefyeden «lâ»; inne gibi amel eder.", ["la-nafiya-lil-jins"]), ISM_LA("طَاقَةَ", "taqa"),
  ANA_LI("الصَّبِيِّ", "the boy", "çocuk", "بِمَحْذُوفٍ خَبَرِ «لَا»", "an omitted khabar of لَا", "mahzûf «lâ» haberine"),
  LINK(NOUN("بِفِيهَا", "fam", "majr", pre=("bi",), sign="5", enc="هَا", ref=QI, note=HG(hg("طَاقَةَ", "strength", "«tâkate»ye")), p="."), "five-nouns")]),
 SEN(4, "He said: «By God, he gathered the whole of Arabic into three words.»", "Dedi ki: «Vallahi, Arapçayı üç kelimede topladı.»",
 [QALA_HID(AS), tok("فَوَاللَّهِ", "allah", "propn", ["huruf-al-qasam-fil-kafiya", "huruf-jarr"], "الْفَاءُ لِلِاسْتِئْنَافِ، وَالْوَاوُ حَرْفُ قَسَمٍ وَجَرٍّ، وَلَفْظُ الْجَلَالَةِ مُقْسَمٌ بِهِ مَجْرُورٌ بِالْكَسْرَةِ — وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِفِعْلِ قَسَمٍ مَحْذُوفٍ.",
      "The fa opens the speech; the waw of the oath, a jarr letter; the name of God is sworn by, in jarr; the phrase hangs on an omitted verb of swearing.", "Fâ söze başlar; vâv kasem ve cer harfi; lafza-i celâl kendisine yemin edilen, kesre ile mecrûr; câr-mecrûr mahzûf yemin fiiline müteallik.",
      segments=[seg("فَ", "fa", "part"), seg("وَ", "wa-qasam", "part"), seg("اللَّهِ", "allah", "propn")]),
  tok("لَقَدْ", "qad", "part", ["qad-harf", "huruf-al-qasam-fil-kafiya"], "اللَّامُ وَاقِعَةٌ فِي جَوَابِ الْقَسَمِ، وَقَدْ حَرْفُ تَحْقِيقٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "The lam answers the oath; قَدْ makes the past sure.", "Lâm kasemin cevabındadır; «kad» tahkîk harfidir.",
      segments=[seg("لَ", "lam-qasam", "part"), seg("قَدْ", "qad", "part")]),
  VERB("جَمَعَ", "jamaa-gather", "m", hid="هُوَ", ref=BOY, cl=(" — وَالْجُمْلَةُ جَوَابُ الْقَسَمِ لَا مَحَلَّ لَهَا مِنَ الْإِعْرَابِ", "; the clause answers the oath and has no seat", "; cümle kasemin cevabıdır, mahalli yoktur")),
  NOUN("الْعَرَبِيَّةَ", "arabiyya", "maful"), PREPT("فِي", "fi", hg("جَمَعَ", "gathered", "«cemea»ya")), NOUN("ثَلَاثٍ", "thalath", "majr", by="فِي", note=(" — أَيْ: ثَلَاثِ كَلِمَاتٍ", ": «three words»", " — yani üç kelime"), p=".")]),
]
NEW = {"sabiyya": NN("صَبِيَّة", "ص ب و", "a girl, a small girl (pl. صَبَايَا)", "küçük kız (çoğ. صَبَايَا)", level=2)}
GLOSS_HERE = {"fam": ("a mouth, an opening (one of the five nouns: فُو، فَا، فِي); here the mouth of a water-skin", "ağız (beş isimden: فُو، فَا، فِي); burada kırbanın ağzı"),
 "ghalaba": ("to overcome, to be too strong for", "yenmek, baskın gelmek"), "adraka": ("to catch, to reach in time", "yetişmek, yetişip tutmak"), "bad": ("some; (of a plural) one of", "bazı; (çoğula muzâf) -den biri"),
 "arabiyya": ("the Arabic language, its grammar", "Arap dili, grameri"), "thalath": ("three", "üç")}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 3, {"ar": "الْأَصْمَعِيُّ وَالْقِرْبَةُ", "en": "Al-Aṣmaʿī and the Water-skin", "tr": "Asmaî ve Kırba"},
    {"ar": "فَاهَا، فُوهَا، فِيهَا", "en": "One word, three cases", "tr": "Bir kelime, üç hâl"},
    "adhkiya", ("ص ١٩٧ (صَفْحَةُ الشَّامِلَةِ ٢٠١)", "p. 197 (Shamela p. 201)", "s. 197 (Şâmile s. 201)"),
    ("خَبَرٌ وَاحِدٌ تَامٌّ مِنْ «قَالَ الْأَصْمَعِيُّ» إِلَى «فِي ثَلَاثٍ»", "one whole report, from «قال الأصمعي» to «في ثلاث»", "«قال الأصمعي»den «في ثلاث»a kadar tam bir haber"),
    vow="part", changed=[("فوهاً", "فُوهَا")], kept=[("«أَوْ قَالَ صَبِيَّةٍ»، وَالضَّمَائِرُ بَعْدَهُ لِلْمُذَكَّرِ", "«أو قال صبية», though every pronoun after it is masculine", "«أو قال صبية»; ondan sonraki zamirlerin hepsi müzekkerdir")],
    hoca=[("the e-text prints «فوهاً» with tanwīn; the word is annexed to «her», so it is read «فُوهَا»", "elektronik metin «فوهاً»ı tenvinle basar; kelime zamire muzâf olduğundan «فُوهَا» okundu"),
          ("s2 «إذا أنا بصبي»: the jarr phrase is taken as hanging on the khabar", "s2 «إذا أنا بصبي»: câr-mecrûr mahzûf habere müteallik alındı")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE, CHANGED=[("فوهاً", "فُوهَا")])
