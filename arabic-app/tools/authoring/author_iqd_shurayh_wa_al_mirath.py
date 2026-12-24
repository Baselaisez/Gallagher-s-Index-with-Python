"""Author content/samples/iqd-shurayh-wa-al-mirath — «what do you say of a man who died and left a father and a brother?» (v491-STA).

RECEIVED TEXT, VERBATIM: Ibn ʿAbd Rabbih, al-ʿIqd al-farīd 2:310 (Shamela 23789, p. 669): research/sources/iqd-shurayh-wa-al-mirath-src.txt
The asker's mistakes («وأخيه», «لأباه وأخاه») are quoted on purpose; the tokens carry «lahn».
Run: python3 tools/authoring/author_iqd_shurayh_wa_al_mirath.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from nukat491_common import *

SLUG = "iqd-shurayh-wa-al-mirath"
MN = ("الرَّجُلِ", "the man", "adam"); SH = ("شُرَيْحٍ", "Shurayḥ", "Şüreyh"); DEAD = ("الْمَيِّتِ", "the dead man", "ölen adam")
TITLES = [{"ar": "شُرَيْحٌ وَالْمِيرَاثُ", "en": "Shurayḥ and the Inheritance", "tr": "Şüreyh ve Miras"}]
OBJ = (" — لِفِعْلٍ مَحْذُوفٍ تَقْدِيرُهُ: قُلْ «تَرَكَ أَبَاهُ وَأَخَاهُ»", "; its verb is left out: say «he left his father and his brother»", "; fiili mahzûftur: «babasını ve kardeşini bıraktı» de")
S1 = [
 SEN(1, "A man said to Shurayḥ: «What do you say of a man who died and left a father and his brother?» (he said «his brother» with the wrong ending)", "Bir adam Şüreyh'e dedi ki: «Ölüp geride bir baba ve kardeşini bırakan bir adam hakkında ne dersin?» («kardeşini» kelimesinin sonunu yanlış söyledi.)",
 [VERB("وَقَالَ", "qala", "m", g=["hollow-verbs"], doer_after=True, pre=("wa-isti",)), NOUN("رَجُلٌ", "rajul", "fail"), NAME("لِشُرَيْحٍ", "shurayh", "majr", pre=("li",), note=HG(hg("قَالَ", "said", "«kâle»ye")), p=":"),
  MA_Q(("مَفْعُولٌ بِهِ مُقَدَّمٌ لِـ«تَقُولُ»", "the object of «say», placed first", "«tekûlü»nün öne geçmiş mef'ûlü"), case="نَصْبٍ", case_en="nasb", case_tr="mansûb"),
  VERB("تَقُولُ", "qala", "u", g=["hollow-verbs"], hid="أَنْتَ", ref=SH), PREPT("فِي", "fi", hg("تَقُولُ", "say", "«tekûlü»ye")), NOUN("رَجُلٍ", "rajul", "majr", by="فِي"),
  VERB("تُوُفِّيَ", "tawaffa", "p", form="form-v-verbs", g=["naqis-verbs"], hid="هُوَ", ref=DEAD, cl=NAAT_JARR), VERB("وَتَرَكَ", "taraka", "m", hid="هُوَ", ref=DEAD, pre=("wa",)),
  NOUN("أَبًا", "ab", "maful"), LAHN(NOUN("وَأَخِيهِ", "akh", "maful", sign="5", enc="هِ", pre=("wa",)), "وَأَخَاهُ", "the asker says «his brother» in the shape for jarr, where the word joins an object", "soran «kardeşi» kelimesini cer hâlinde söyler, oysa kelime mef'ûle ma'tûftur",
       ("، لِأَنَّهُ مِمَّا تَرَكَ", ", for it is among what he left", ", çünkü bırakılanlardandır"), g=["five-nouns"])]),
 SEN(2, "He said to him: «(Say) his father and his brother.»", "Şüreyh ona: «Babasını ve kardeşini (demelisin)» dedi.",
 [QALA_HID(SH, pre=("fa",), p=None), PRON_J("لَهُ", "li", "هُ", hg("قَالَ", "said", "«kâle»ye"), ref=MN, p=":"),
  LINK(NOUN("أَبَاهُ", "ab", "maful", sign="5", enc="هُ", ref=DEAD, note=OBJ), "five-nouns"), LINK(NOUN("وَأَخَاهُ", "akh", "atf", "nasb", sign="5", enc="هُ", ref=DEAD, of=("أَبَاهُ", "his father", "«ebâhu»"), pre=("wa",), p="."), "five-nouns")]),
 SEN(3, "He said: «How much is for his father and his brother?» (and now he said both with the wrong ending)", "Adam: «Babasına ve kardeşine ne kadar düşer?» dedi. (Bu sefer ikisinin de sonunu yanlış söyledi.)",
 [QALA_HID(MN, pre=("fa",)), PART("كَمْ", "kam", "اسْمُ اسْتِفْهَامٍ عَنِ الْعَدَدِ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ، وَخَبَرُهُ مَا بَعْدَهُ.", "«how much?» — a question noun of number built on sukūn, in the seat of raf' as the mubtadaʾ; what follows is its khabar.", "«ne kadar?» — sükûn üzere mebnî sayı soru ismi, mübtedâ olarak mahallen merfû; sonrası haberidir.", ["al-istifham", "al-kinayat-wal-zuruf-al-mabniyya"], pos="noun"),
  LAHN(NOUN("لِأَبَاهُ", "ab", "majr", sign="5", enc="هُ", pre=("li",)), "لِأَبِيهِ", "corrected a moment ago, the man now keeps the alif where the lam asks for the ya", "az önce düzeltilen adam, lâmın yâ istediği yerde elifi bırakır", ("، بِالْيَاءِ بَعْدَ اللَّامِ", ", with the ya after the lam", ", lâmdan sonra yâ ile"), g=["five-nouns"]),
  LAHN(NOUN("وَأَخَاهُ", "akh", "atf", "nasb", sign="5", enc="هُ", of=("أَبَاهُ", "", ""), pre=("wa",), p="؟"), "وَأَخِيهِ", "the same mistake in the word joined to it", "ona ma'tûf kelimede aynı hata", ("، بِالْيَاءِ تَبَعًا لِمَا قَبْلَهُ", ", with the ya, like the word before it", ", önceki kelimeye uyarak yâ ile"), g=["five-nouns"])]),
 SEN(4, "He said: «For his father and his brother.»", "Şüreyh: «Babasına ve kardeşine» dedi.",
 [QALA_HID(SH), LINK(NOUN("لِأَبِيهِ", "ab", "majr", sign="5", enc="هِ", ref=DEAD, pre=("li",), note=HG(("بِمَحْذُوفٍ يَدُلُّ عَلَيْهِ السُّؤَالُ", "what the question leaves to be understood", "sorunun gösterdiği mahzûfa"))), "five-nouns"),
  LINK(NOUN("وَأَخِيهِ", "akh", "atf", "jarr", sign="5", enc="هِ", ref=DEAD, of=("أَبِيهِ", "his father", "«ebîhi»"), pre=("wa",), p="."), "five-nouns")]),
 SEN(5, "He said: «It was you who taught me! So what am I to do?»", "Adam: «Bana sen öğrettin! Şimdi ne yapayım?» dedi.",
 [QALA_HID(MN), HUWA("أَنْتَ", lex="anta", ref=SH), VERB("عَلَّمْتَنِي", "allama", "mta", form="form-ii-verbs", enc="نِي", encref=MN, note=WIQAYA, cl=KH_MUBT, p="،"),
  PART("فَمَا", "ma-istifham", "اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ مُقَدَّمٌ لِـ«أَصْنَعُ».", "A question noun «what?», built on sukūn, in the seat of nasb as the object of «do», placed first.", "Soru ismi «mâ», sükûn üzere mebnî, «asnau»nun öne geçmiş mef'ûlü olarak mahallen mansûb.", ["al-istifham"], pre=("fa-fas",), pos="pron"),
  VERB("أَصْنَعُ", "sanaa", "u", hid="أَنَا", ref=MN, p="؟")]),
]
S1[0]["tokens"][-1]["punctAfter"] = "؟"
NEW = {}
GLOSS_HERE = {"shurayh": ("Shurayḥ — Shurayḥ ibn al-Ḥārith, the judge of al-Kūfa (d. c. 78 AH)", "Şüreyh — Kûfe kadısı Şüreyh b. el-Hâris (ö. 78 civarı)"),
 "tawaffa": ("to take in full; تُوُفِّيَ: he died", "tam almak; تُوُفِّيَ: vefat etti"), "taraka": ("to leave, to leave behind", "bırakmak, geride bırakmak"), "kam": ("how much? how many? (a question noun)", "ne kadar? kaç? (soru ismi)"),
 "akh": ("a brother (one of the five nouns: أَخُو، أَخَا، أَخِي)", "kardeş (beş isimden: أَخُو، أَخَا، أَخِي)"), "ab": ("a father (one of the five nouns: أَبُو، أَبَا، أَبِي)", "baba (beş isimden: أَبُو، أَبَا، أَبِي)")}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 2, {"ar": "شُرَيْحٌ وَالْمِيرَاثُ", "en": "Shurayḥ and the Inheritance", "tr": "Şüreyh ve Miras"},
    {"ar": "كَمْ لِأَبِيهِ وَأَخِيهِ؟", "en": "Corrected twice, wrong twice", "tr": "İki kere düzeltildi, iki kere yanıldı"},
    "iqd", ("ج ٢ ص ٣١٠ (صَفْحَةُ الشَّامِلَةِ ٦٦٩)", "2:310 (Shamela p. 669)", "2:310 (Şâmile s. 669)"),
    ("خَبَرٌ وَاحِدٌ تَامٌّ مِنْ «وَقَالَ رَجُلٌ لِشُرَيْحٍ» إِلَى «فَمَا أَصْنَعُ»", "one whole report, from «وقال رجل لشريح» to «فما أصنع»", "«وقال رجل لشريح»den «فما أصنع»ya kadar tam bir haber"),
    vow="part", kept=[("لَحْنُ السَّائِلِ «وَأَخِيهِ» وَ«لِأَبَاهُ وَأَخَاهُ»، وَهُوَ مَوْضِعُ النُّكْتَةِ، وَقَدْ أُعْلِمَ عَلَيْهِ", "the asker's mistakes «وأخيه» and «لأباه وأخاه»: they are the point of the tale, and each is marked as a quoted mistake", "soranın hataları «وأخيه» ve «لأباه وأخاه»: nükte bunlardadır; her biri aktarılan hata olarak işaretlendi")],
    hoca=[("this book prints «أبا وأخيه» (the first word right, the second wrong); other books of adab tell the tale with «أبيه وأخيه»: the print is followed", "bu kitap «أبا وأخيه» basar (ilk kelime doğru, ikincisi yanlış); başka edep kitapları hikâyeyi «أبيه وأخيه» ile anlatır: baskıya uyuldu"),
          ("the tale jokes about grammar, not about a ruling; it gives no share of inheritance, and none is added", "hikâye nahivle ilgilidir, hükümle değil; miras payı bildirmez, biz de eklemedik"),
          ("s2 «أباه وأخاه» taken as the object of «he left», said again rightly", "s2 «أباه وأخاه» doğrusu tekrar edilen «bıraktı»nın mef'ûlü alındı")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE)
