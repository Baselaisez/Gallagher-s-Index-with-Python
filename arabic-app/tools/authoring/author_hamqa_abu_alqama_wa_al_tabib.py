"""Author content/samples/hamqa-abu-alqama-wa-al-tabib — strange words, answered with stranger ones (v491-STA).

RECEIVED TEXT, VERBATIM: Ibn al-Jawzī, Akhbār al-ḥamqā p. 123 (Shamela 11068, p. 135): research/sources/hamqa-abu-alqama-wa-al-tabib-src.txt
«غلوص» and «وخلوص» are words the physician makes up; the tokens carry «lahn», and their last vowel is left unwritten (it cannot be known).
Run: python3 tools/authoring/author_hamqa_abu_alqama_wa_al_tabib.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from nukat491_common import *

SLUG = "hamqa-abu-alqama-wa-al-tabib"
AQ = ("أَبِي عَلْقَمَةَ", "Abū ʿAlqama", "Ebû Alkame"); TB = ("الطَّبِيبِ", "the physician", "tabip"); IS = ("إِسْحَاقَ", "Isḥāq", "İshâk")
TITLES = [{"ar": "أَبُو عَلْقَمَةَ وَالطَّبِيبُ", "en": "Abū ʿAlqama and the Physician", "tr": "Ebû Alkame ile Tabip"}]
def ASABA(p=None): return VERB("فَأَصَابَنِي", "asaba", "m", form="form-iv-verbs", g=["hollow-verbs"], doer_after=True, enc="نِي", encref=AQ, note=WIQAYA, pre=("fa",), p=p)
def BATNI(p=None): return tok("بَطْنِي", "batn", "noun", ["huruf-jarr", "ya-al-mutakallim", "idafa-definiteness"], "اسْمٌ مَجْرُورٌ بِـ«فِي» وَعَلَامَةُ جَرِّهِ الْكَسْرَةُ الْمُقَدَّرَةُ عَلَى مَا قَبْلَ يَاءِ الْمُتَكَلِّمِ، مُضَافٌ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ.",
      "A noun after «in», in jarr by a kasra estimated before the ya «my»; annexed, and the ya is in the seat of jarr as the second term.", "«Fî»den sonra mecrûr isim, mütekellim yâsından önce takdîrî kesre ile; muzâf, yâ muzâfun ileyh olarak mahallen mecrûr.", punct=p, segments=[seg("بَطْنِ", "batn", "noun"), seg("ي", "pron-1s", "pron")])
S1 = [
 SEN(1, "It is told of Isḥāq ibn Muḥammad al-Kūfī that he said: Abū ʿAlqama came to ʿUmar the physician and said:", "İshâk b. Muhammed el-Kûfî'den nakledilir; dedi ki: Ebû Alkame, Tabip Ömer'e gelip dedi ki:",
 [WA_AN(), NAME("إِسْحَاقَ", "ishaq", "majr", by="عَنْ", dipt="ujma"), BN("jarr", ("إِسْحَاقَ", "Isḥāq", "«İshâk»")), NAME("مُحَمَّدٍ", "muhammad", "mi"), NAME("الْكُوفِيِّ", "kufi", "naat", "jarr", of=("إِسْحَاقَ", "Isḥāq", "«İshâk»")), QALA_HID(IS),
  VERB("جَاءَ", "jaa", "m", g=["hollow-verbs", "mahmuz-verbs"], doer_after=True), NOUN("أَبُو", "ab", "fail", sign="5", mudaf=True), NAME("عَلْقَمَةَ", "alqama", "mi", dipt="tanith"), PREPT("إِلَى", "ila", hg("جَاءَ", "came", "«câe»ye")), NAME("عُمَرَ", "umar", "majr", by="إِلَى", dipt="adl"),
  NOUN("الطَّبِيبِ", "tabib", "naat", "jarr", of=("عُمَرَ", "ʿUmar", "«Ömer»")), QALA_HID(AQ, pre=("fa",))]),
 SEN(2, "«I ate a daʿlaj, and a sajaḥ struck me in my belly.»", "«Bir da'lec yedim, karnıma bir seceh çarptı.»",
 [VERB("أَكَلْتُ", "akala", "mtu", g=["mahmuz-verbs"]), NOUN("دَعْلَجًا", "dalaj", "maful"), ASABA(), PREPT("فِي", "fi", hg("أَصَابَ", "struck", "«esâbe»ye")), BATNI(), NOUN("سَجَحٌ", "sajah-ill", "fail", p="،")]),
 SEN(3, "He said: «Take ghulūṣ and khulūṣ.» (two words he has made up)", "Tabip: «Gulûs ve hulûs al» dedi (ikisi de uydurma söz).",
 [QALA_HID(TB, pre=("fa",)), LINK(VERB("خُذْ", "akhadha", "amr", g=["mahmuz-verbs"]), "maful-bihi"),
  LAHN(tok("غُلُوص", "ghulus-made-up", "noun", ["maful-bihi"], "", "", ""), None, "the physician makes a word up, to pay strange speech back in kind", "tabip, garip söze aynıyla karşılık vermek için kelime uydurur",
       ("، وَضَعَهُ الطَّبِيبُ جَوَابًا عَلَى الْغَرِيبِ", "; the physician makes it up, to answer strange words", "; tabip onu garip kelimelere cevap olarak uydurdu"), g=["maful-bihi"]),
  LAHN(tok("وَخُلُوص", "khulus-made-up", "noun", ["maful-bihi"], "", "", "", punct="،", segments=[seg("وَ", "wa", "part"), seg("خُلُوص", "khulus-made-up", "noun")]), None, "a second word to rhyme with the first", "birincisine kafiye olsun diye söylenen ikinci söz",
       ("، أُتِيَ بِهِ لِلْقَافِيَةِ", "; it only rhymes with the first", "; yalnız birincisiyle kafiyelidir"), g=["maful-bihi"])]),
 SEN(4, "Abū ʿAlqama said: «And what is this?»", "Ebû Alkame: «Bu da ne?» dedi.",
 [VERB("فَقَالَ", "qala", "m", g=["hollow-verbs"], doer_after=True, pre=("fa",)), NOUN("أَبُو", "ab", "fail", sign="5", mudaf=True), NAME("عَلْقَمَةَ", "alqama", "mi", dipt="tanith", p=":"),
  PART("وَمَا", "ma-istifham", "اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ.", "A question noun «what?», built on sukūn, in the seat of raf' as the mubtadaʾ.", "Soru ismi «mâ», sükûn üzere mebnî, mübtedâ olarak mahallen merfû.", ["al-istifham", "mubtada-khabar"], pre=("wa-isti",), pos="pron"),
  ISHARA_T("هَذَا", "hadha", "فِي مَحَلِّ رَفْعٍ خَبَرٌ", "in the seat of raf' as the khabar", "haber olarak mahallen merfû", p="؟", g=["mubtada-khabar"])]),
 SEN(5, "He said: «And what is it that you said? Speak to me with what I understand.»", "Tabip: «Ya senin söylediğin ne? Bana anlayacağım şeyle konuş» dedi.",
 [QALA_HID(TB), PART("وَمَا", "ma-istifham", "اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ.", "A question noun «what?», built on sukūn, in the seat of raf' as the mubtadaʾ.", "Soru ismi «mâ», sükûn üzere mebnî, mübtedâ olarak mahallen merfû.", ["al-istifham", "mubtada-khabar"], pre=("wa-isti",), pos="pron"),
  PART("الَّذِي", "alladhi", "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ خَبَرٌ.", "«that which», a relative, built on sukūn, in the seat of raf' as the khabar.", "«o ki», ism-i mevsûl, sükûn üzere mebnî, haber olarak mahallen merfû.", ["ism-mawsul", "mubtada-khabar"], pos="pron"),
  VERB("قُلْتَ", "qala", "mta", g=["hollow-verbs"], cl=SILA_, note=("، وَالْعَائِدُ مَحْذُوفٌ: قُلْتَهُ", "; the pronoun that goes back to «that which» is left out", "; âid mahzûftur")),
  PART("أَنْتَ", "anta", "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ تَوْكِيدٌ لِلتَّاءِ فِي «قُلْتَ».", "A detached pronoun, built on fatḥa, in the seat of raf' as the emphasis of the ta in «you said».", "Munfasıl zamir, fetha üzere mebnî, «kulte»deki tânın te'kîdi olarak mahallen merfû.", ["al-tawkid-al-lafzi-wal-manawi"], p="؟", pos="pron"),
  VERB("كَلِّمْنِي", "kallama", "amr", form="form-ii-verbs", enc="نِي", encref=TB, note=WIQAYA), PART("بِمَا", "bi", "الْبَاءُ حَرْفُ جَرٍّ، وَ«مَا» اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«كَلِّمْ».", "The ba is a jarr letter, with the relative مَا «what» in the seat of jarr; the phrase hangs on «speak».", "Bâ cer harfi, ism-i mevsûl «mâ» mahallen mecrûr; câr-mecrûr «kellim»e müteallik.", ["huruf-jarr", "ism-mawsul"], pos="prep"),
  VERB("أَفْهَمُ", "fahima", "u", hid="أَنَا", ref=TB, cl=SILA_, p="،")]),
 SEN(6, "He said: «I ate some butter from a small bowl, and a swelling of wind struck me in my belly.»", "Ebû Alkame: «Küçük bir kâsede tereyağı yedim, karnıma bir şişkinlik geldi» dedi.",
 [QALA_HID(AQ), VERB("أَكَلْتُ", "akala", "mtu", g=["mahmuz-verbs"]), NOUN("زُبْدًا", "zubd", "maful"), PREPT("فِي", "fi", KHM("نَعْتٍ لِـ«زُبْدًا»", "adjective of «butter»", "«zübden»in na'tına")), NOUN("سُكُرُّجَةٍ", "sukurruja", "majr", by="فِي"),
  ASABA(), NOUN("نَفْخٌ", "nafkh", "fail"), PREPT("فِي", "fi", hg("أَصَابَ", "struck", "«esâbe»ye")), BATNI("،")]),
 SEN(7, "He said: «Take thyme.»", "Tabip: «Kekik al» dedi.",
 [QALA_HID(TB, pre=("fa",)), VERB("خُذْ", "akhadha", "amr", g=["mahmuz-verbs"]), LINK(NOUN("صَعْتَرًا", "satar", "maful", p="."), "maful-bihi")]),
]
NEW = {
 "dalaj": NN("دَعْلَج", "د ع ل ج", "a rare word; Abū ʿAlqama explains it himself afterwards as butter", "nadir bir kelime; Ebû Alkame az sonra onu kendisi «tereyağı» diye açıklar", level=6),
 "sajah-ill": NN("سَجَح", "س ج ح", "a rare word for an illness of the belly; he explains it afterwards as a swelling of wind", "karın ağrısı için nadir bir kelime; sonra onu «şişkinlik» diye açıklar", level=6),
 "ghulus-made-up": NN("غُلُوص", None, "not a word: the physician makes it up", "kelime değildir: tabip uydurur", level=6),
 "khulus-made-up": NN("خُلُوص", None, "not a remedy: said only to rhyme with the word before it", "bir ilaç değildir: yalnız önceki söze kafiye olsun diye söylenir", level=6),
 "sukurruja": NN("سُكُرُّجَة", None, "a small bowl for food (a Persian word)", "küçük yemek kâsesi (Farsça asıllı)", level=6),
 "nafkh": NN("نَفْخ", "ن ف خ", "a blowing; wind, a swelling of the belly", "üfleme; karında şişkinlik", level=4),
 "satar": NN("صَعْتَر", None, "thyme, a herb good for the stomach", "kekik; mideye iyi gelen bir ot", level=4)}
GLOSS_HERE = {"alqama": ("ʿAlqama — in the kunya of Abū ʿAlqama, a grammarian known for his strange words", "Alkame — garip kelimeler kullanmasıyla tanınan nahivci Ebû Alkame'nin künyesinde"), "umar": ("ʿUmar — here a physician of that name", "Ömer — burada bu isimde bir tabip"), "tabib": ("a physician", "tabip"),
 "muhammad": ("Muḥammad (a man's name)", "Muhammed (bir erkek adı)"), "asaba": ("to strike, to befall (Form IV)", "isabet etmek, başına gelmek (if'âl)"), "zubd": ("butter", "tereyağı"), "akhadha": ("to take", "almak"), "kallama": ("to speak to someone (Form II)", "biriyle konuşmak (tef'îl)"),
 "batn": ("a belly", "karın"), "ishaq": ("Isḥāq (a man's name)", "İshâk (bir erkek adı)"), "kufi": ("of al-Kūfa", "Kûfeli")}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 4, {"ar": "أَبُو عَلْقَمَةَ وَالطَّبِيبُ", "en": "Abū ʿAlqama and the Physician", "tr": "Ebû Alkame ile Tabip"},
    {"ar": "كَلِّمْنِي بِمَا أَفْهَمُ", "en": "Speak so that I understand", "tr": "Anlayacağım gibi konuş"},
    "hamqa", ("ص ١٢٣ (صَفْحَةُ الشَّامِلَةِ ١٣٥)", "p. 123 (Shamela p. 135)", "s. 123 (Şâmile s. 135)"),
    ("خَبَرٌ وَاحِدٌ تَامٌّ مِنْ «وَعَنْ إِسْحَاقَ» إِلَى «خُذْ صَعْتَرًا»", "one whole report, from «وعن إسحاق» to «خذ صعترا»", "«وعن إسحاق»dan «خذ صعترا»ya kadar tam bir haber"),
    vow="none", kept=[("«غُلُوص وَخُلُوص» بِلَا تَنْوِينٍ وَلَا أَلِفٍ، وَهُمَا لَفْظَانِ مَوْضُوعَانِ", "«غلوص وخلوص» with no tanwīn and no alif: two words made up in the tale; their last vowel is not written, since nothing tells it", "«غلوص وخلوص» tenvinsiz ve elifsiz: hikâyede uydurulan iki söz; son harekeleri yazılmadı, çünkü hiçbir şey onu göstermez"),
          ("«سجح» كَمَا طُبِعَ", "«سجح» as printed", "«سجح» basıldığı gibi")],
    left=("خَبَرٌ آخَرُ لِأَبِي عَلْقَمَةَ مَعَ أَعْيَنَ الطَّبِيبِ", "another tale of Abū ʿAlqama, with Aʿyan the physician, follows", "ardından Ebû Alkame'nin tabip A'yen ile başka bir hikâyesi gelir"),
    hoca=[("«سجح» is read سَجَحٌ as printed; a slip for «سحج» (سَحْجٌ, a graze of the bowel) is likely, but no witness was seen, so nothing is changed", "«سجح» basıldığı gibi سَجَحٌ okundu; «سحج» (سَحْجٌ, bağırsak sıyrığı) yerine bir dizgi hatası olması muhtemeldir, fakat bir şâhit görülmediği için değiştirilmedi"),
          ("the vowels of the made-up words غُلُوص and خُلُوص are a guess on the pattern of فُعُول", "uydurma غُلُوص ve خُلُوص kelimelerinin harekesi فُعُول vezniyle tahmindir"),
          ("«دعلج» is a rare word; the tale's own explanation («زبدا») is followed in the glossary", "«دعلج» nadir bir kelimedir; sözlükte hikâyenin kendi açıklamasına («زبدا») uyuldu")])
if __name__ == "__main__":
    for k in ("ghulus-made-up", "khulus-made-up"): NEW[k]["lahn"] = True
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE)
