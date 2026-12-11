"""Author content/samples/siyar-ibn-al-mubarak-inda-malik — «ابْنُ الْمُبَارَكِ فِي مَجْلِسِ مَالِكٍ», on the shelf «الْأَخْبَار وَالتَّرَاجِم» (v371-A).

RECEIVED TEXT, VERBATIM: al-Dhahabī, Siyar aʿlām al-nubalāʾ (the Risāla edition as Shamela 10906 carries it), the entry on ʿAbd Allāh ibn
al-Mubārak (no. 112), vol. 8 p. 420: ONE contiguous run of al-Dhahabī's lines — Yaḥyā ibn Yaḥyā al-Laythī's report from the history of Abū ʿUmar
al-Ṣadafī, «مِنْ (تَارِيْخِ أَبِي عُمَرَ …)» … «فَقِيْهُ خُرَاسَانَ». Imported verbatim in v371-I: research/sources/siyar-ibn-al-mubarak-inda-malik-src.txt;
the witness (Dār al-Ḥadīth, Shamela 22669, 7/391–392) in -witness.txt. The print's vowels are kept (siyar_layers proves it and lists the vowels
we add); the print's parentheses round the book's title are kept as the quote marks of that token pair.
Run: python3 tools/authoring/author_siyar_ibn_al_mubarak_inda_malik.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from imports371_common import *

SLUG = "siyar-ibn-al-mubarak-inda-malik"
IM = ("ابْنِ الْمُبَارَكِ", "Ibn al-Mubārak", "İbnü'l-Mübârek")
ML = ("مَالِكٍ", "Mālik", "Mâlik")
YY = ("يَحْيَى بْنِ يَحْيَى", "Yaḥyā ibn Yaḥyā", "Yahyâ b. Yahyâ")
QR = ("الْقَارِئِ", "the reader", "okuyan")
def T_(t, before=None, after=None):
    if before: t["quoteBefore"] = before
    if after: t["quoteAfter"] = after
    return t
TITLES = [{"ar": "ابْنُ الْمُبَارَكِ فِي مَجْلِسِ مَالِكٍ", "en": "Ibn al-Mubārak in Mālik's circle", "tr": "Mâlik'in meclisinde İbnü'l-Mübârek"}]
S1 = [
 SEN(1, "From the History of Abū ʿUmar Aḥmad ibn Saʿīd al-Ṣadafī: Muḥammad ibn Waḍḍāḥ, from Yaḥyā ibn Yaḥyā al-Laythī, who said:",
     "Ebû Ömer Ahmed b. Saîd es-Sadefî'nin Târîh'inden: Muhammed b. Vaddâh, Yahyâ b. Yahyâ el-Leysî'den; o dedi ki:",
 [PREPT("مِنْ", "min", H("بِمَحْذُوفٍ تَقْدِيرُهُ: نَقَلْتُ — يَذْكُرُ الذَّهَبِيُّ مَصْدَرَهُ", "an understood «I quote» — al-Dhahabī names his source", "takdirî «naklettim»e — Zehebî kaynağını anar")),
  T_(NOUN("تَارِيخِ", "tarikh", "majr", mudaf=True, by="مِنْ", note=(" — وَهُوَ اسْمُ كِتَابٍ", " — the title of a book", " — bir kitabın adı")), before="("),
  NOUN("أَبِي", "ab", "mi", sign="5", mudaf=True), NAME("عُمَرَ", "umar", "mi", dipt="adl"),
  NAME("أَحْمَدَ", "ahmad", "badal", "jarr", dipt="wazn", of=("أَبِي عُمَرَ", "Abū ʿUmar", "Ebû Ömer"), note=NT), BN("jarr", ("أَحْمَدَ", "Aḥmad", "Ahmed")), NAME("سَعِيدٍ", "said-name", "mi"),
  T_(NOUN("الصَّدَفِيِّ", "sadafi", "naat", "jarr", of=("أَحْمَدَ", "Aḥmad", "Ahmed"), note=(" — نِسْبَةٌ إِلَى الصَّدِفِ، قَبِيلَةٍ مِنْ حِمْيَرَ", " — a nisba to al-Ṣadif, a clan of Ḥimyar", " — Himyer'den bir kabile olan Sadif'e nisbet"), p=":"), after=")"),
  NAME("مُحَمَّدُ", "muhammad", "fail", note=tuple(a + b for a, b in zip(HEAD_DH, NT))), BN("raf", ("مُحَمَّدُ", "Muḥammad", "Muhammed")), NAME("وَضَّاحٍ", "waddah", "mi", p="،"),
  AN(hang=H("بِـ«قَالَ» الْمَحْذُوفِ: رَاوِيًا", "the unsaid «said»: transmitting", "mahzûf «dedi»ye: rivayet ederek")),
  NAME("يَحْيَى", "yahya", "majr", by="عَنْ", sign="maq", dipt="wazn", note=NT), BN("jarr", ("يَحْيَى", "Yaḥyā", "Yahyâ")), NAME("يَحْيَى", "yahya", "mi", sign="maq", dipt="wazn"),
  NOUN("اللَّيْثِيِّ", "laythi", "naat", "jarr", of=("يَحْيَى", "Yaḥyā", "Yahyâ"), p="،"),
  QALA_HID(YY)]),
 SEN(2, "We were with Mālik, and leave was sought for ʿAbd Allāh ibn al-Mubārak to come in; he gave him leave;",
     "Mâlik'in yanındaydık; Abdullah b. el-Mübârek için girmek üzere izin istendi; Mâlik ona izin verdi;",
 [KUNNA(), NOUN("عِنْدَ", "inda", "zarf", mudaf=True, note=(" — ظَرْفُ مَكَانٍ مُتَعَلِّقٌ بِمَحْذُوفٍ خَبَرِ كَانَ", " — an adverb of place hanging on kāna's omitted predicate", " — kâne'nin mahzûf haberine müteallik mekân zarfı")),
  NAME("مَالِكٍ", "malik-name", "mi", p="،"),
  VERB("فَاسْتُؤْذِنَ", "istadhana", "p", form="form-x-verbs", g=["mahmuz-verbs", "al-majhul-fil-kafiya"], pre=("fa",),
       note=("، وَنَائِبُ الْفَاعِلِ الْجَارُّ وَالْمَجْرُورُ «لِعَبْدِ اللهِ»", "; its deputy doer is the phrase «for ʿAbd Allāh»", "; nâib-i fâili câr-mecrûr «li-Abdillâh»")),
  NOUN("لِعَبْدِ", "abd", "majr", pre=("li",), mudaf=True, note=(" — وَالْجَارُّ وَالْمَجْرُورُ فِي مَحَلِّ رَفْعٍ نَائِبُ فَاعِلٍ", " — the phrase is the deputy doer, in the seat of raf'", " — câr-mecrûr mahallen merfû nâib-i fâil")),
  ALLAH_MI(), BN("jarr", ("عَبْدِ اللهِ", "ʿAbd Allāh", "Abdullah")), NAME("الْمُبَارَكِ", "mubarak-name", "mi"),
  NOUN("بِالدُّخُولِ", "dukhul", "majr", pre=("bi",), g=["masdar"], note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«اسْتُؤْذِنَ»", " — the phrase hangs on «leave was sought»", " — câr-mecrûr «üstü'zine»ye müteallik"), p="،"),
  VERB("فَأَذِنَ", "adhina", "m", g=["mahmuz-verbs"], hid="هُوَ", ref=ML, pre=("fa",)),
  PRON_J("لَهُ", "li", "هُ", H("بِـ«أَذِنَ»", "«gave leave»", "«ezine»ye"), ref=IM, p="؛")]),
 SEN(3, "and we saw Mālik shift over for him in his seat, then sit him right beside him;",
     "Mâlik'in meclisinde onun için yer açtığını, sonra onu tam yanına oturttuğunu gördük;",
 [VERB("فَرَأَيْنَا", "raa", "mna", g=["mahmuz-verbs", "naqis-verbs"], pre=("fa",)), NAME("مَالِكًا", "malik-name", "maful"),
  VERB("تَزَحْزَحَ", "tazahzaha", "m", form="rubai-babs", hid="هُوَ", ref=ML, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ مِنْ «مَالِكًا»", "; the clause is a ḥāl of «Mālik», in the seat of nasb", "; cümle «Mâliken»den hâl, mahallen mansûb")),
  PRON_J("لَهُ", "li", "هُ", H("بِـ«تَزَحْزَحَ»", "«shifted»", "«tezahzaha»ya"), ref=IM),
  PREPT("فِي", "fi", H("بِـ«تَزَحْزَحَ»", "«shifted»", "«tezahzaha»ya")), NOUN("مَجْلِسِهِ", "majlis", "majr", enc="هِ", ref=ML, p="،"),
  PART("ثُمَّ", "thumma", "حَرْفُ عَطْفٍ لِلتَّرْتِيبِ وَالتَّرَاخِي مَبْنِيٌّ عَلَى الْفَتْحِ.", "ثُمَّ «then», a conjunction of order with an interval.", "«Sümme» tertip ve terâhî için atıf harfi.", ["atf-nasaq"], pos="conj"),
  VERB("أَقْعَدَهُ", "aqada-hold-back", "m", form="form-iv-verbs", enc="هُ", encref=IM, hid="هُوَ", ref=ML),
  NOUN("بِلِصْقِهِ", "lisq", "majr", pre=("bi",), enc="هِ", ref=ML, note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«أَقْعَدَ»: بِجَانِبِهِ مُلَاصِقًا", " — the phrase hangs on «sat him»: close at his side", " — câr-mecrûr «ak'ade»ye müteallik: bitişik yanında"), p="؛")]),
 SEN(4, "and I never saw Mālik shift over in his seat for anyone but him.",
     "Mâlik'in meclisinde ondan başka kimse için yer açtığını görmedim.",
 [PART("وَمَا", "ma-nafiya", "الْوَاوُ عَاطِفَةٌ، وَمَا حَرْفُ نَفْيٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا عَمَلَ لَهُ.", "The waw conjoins; مَا negates, governing nothing.", "Vâv atıf; «mâ» nefy harfi, amel etmez.", ["anwa-ma"], pre=("wa",)),
  VERB("رَأَيْتُ", "raa", "mtu", g=["mahmuz-verbs", "naqis-verbs"]), NAME("مَالِكًا", "malik-name", "maful"),
  VERB("تَزَحْزَحَ", "tazahzaha", "m", form="rubai-babs", hid="هُوَ", ref=ML, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ مِنْ «مَالِكًا»", "; the clause is a ḥāl of «Mālik», in the seat of nasb", "; cümle «Mâliken»den hâl, mahallen mansûb")),
  NOUN("لِأَحَدٍ", "ahad", "majr", pre=("li",), note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«تَزَحْزَحَ»", " — the phrase hangs on «shifted»", " — câr-mecrûr «tezahzaha»ya müteallik")),
  PREPT("فِي", "fi", H("بِـ«تَزَحْزَحَ»", "«shifted»", "«tezahzaha»ya")), NOUN("مَجْلِسِهِ", "majlis", "majr", enc="هِ", ref=ML),
  NOUN("غَيْرِهِ", "ghayr", "naat", "jarr", enc="هِ", ref=IM, of=("أَحَدٍ", "anyone", "kimse"), p=".")]),
 SEN(5, "The reader would read to Mālik, and often he came upon something,",
     "Okuyan, Mâlik'e okurdu; çoğu kez bir meseleye gelirdi,",
 [VERB("فَكَانَ", "kana", "m", form="kana-wa-akhawatuha", g=["hollow-verbs"], pre=("fa-isti",), note=("، وَاسْمُهُ بَعْدَهُ — نَاقِصٌ", "; its noun (ism) follows — defective", "; ismi sonra gelir — nâkıs")),   # (v371-L) a nāqiṣ verb raises an ISM, not a doer (Shudhūr, kāna and her sisters): the kit's «وَالْفَاعِلُ بَعْدَهُ» was the slip
  NOUN("الْقَارِئُ", "qari-reader", "ismk", g=["ism-fail"]),
  VERB("يَقْرَأُ", "qaraa", "u", g=["mahmuz-verbs"], hid="هُوَ", ref=QR, cl=KH_KANA),
  PREPT("عَلَى", "ala", H("بِـ«يَقْرَأُ»", "«read»", "«yakra'u»ya")), NAME("مَالِكٍ", "malik-name", "majr", by="عَلَى", p="،"),
  PART("فَرُبَّمَا", "rubbama", "الْفَاءُ عَاطِفَةٌ، وَرُبَّ حَرْفُ جَرٍّ شَبِيهٌ بِالزَّائِدِ لِلتَّكْثِيرِ هُنَا، كَفَّتْهُ «مَا» عَنِ الْعَمَلِ فَدَخَلَ عَلَى الْفِعْلِ.",
       "The fa conjoins; رُبَّ, here for «often», held back from governing by مَا and so set before a verb.", "Fâ atıf; «rubbe» burada çokluk içindir; «mâ» onu amelden alıkoyar ve fiile girer.", ["al-lam-wa-rubba-fil-kafiya"], pre=("fa",)),
  VERB("مَرَّ", "marra", "m", g=["doubled-verbs"], hid="هُوَ", ref=QR),
  NOUN("بِشَيْءٍ", "shay", "majr", pre=("bi",), note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«مَرَّ»", " — the phrase hangs on «came upon»", " — câr-mecrûr «merra»ya müteallik"), p="،")]),
 SEN(6, "and Mālik would ask him: What is your school's view on this? — or: What do you have on this?",
     "Mâlik de ona sorardı: Bu konuda sizin mezhebiniz nedir? — ya da: Bu konuda sizde ne var?",
 [VERB("فَيَسْأَلُهُ", "saala", "u", g=["mahmuz-verbs"], enc="هُ", encref=IM, doer_after=True, pre=("fa",)), NAME("مَالِكٌ", "malik-name", "fail", p=":"),
  MA_Q(), NOUN("مَذْهَبُكُمْ", "madhhab", "khabar", enc="كُمْ", ref=("ابْنِ الْمُبَارَكِ وَأَهْلِ بَلَدِهِ", "Ibn al-Mubārak and the scholars of his land", "İbnü'l-Mübârek ve memleketinin âlimleri")),
  PREPT("فِي", "fi", H("بِـ«مَذْهَبُ»", "«view»", "«mezheb»e")), HADHA("فِي مَحَلِّ جَرٍّ بِـ«فِي»", "in the seat of jarr after «in»", "«fî» ile mahallen mecrûr", p="؟"),
  PART("أَوْ", "aw", "حَرْفُ عَطْفٍ لِلشَّكِّ مِنَ الرَّاوِي مَبْنِيٌّ عَلَى السُّكُونِ — أَيْ: أَوْ قَالَ.", "أَوْ «or», marking the narrator's doubt — i.e. «or he said».", "«Ev» râvînin şüphesini bildiren atıf harfi — yani «ya da şöyle dedi».", ["atf-nasaq"], pos="conj", p=":"),
  MA_Q(), NOUN("عِنْدَكُمْ", "inda", "zarf", enc="كُمْ", ref=("ابْنِ الْمُبَارَكِ وَأَهْلِ بَلَدِهِ", "Ibn al-Mubārak and the scholars of his land", "İbnü'l-Mübârek ve memleketinin âlimleri"),
       note=(" — ظَرْفٌ مُتَعَلِّقٌ بِمَحْذُوفٍ خَبَرٍ", " — an adverb hanging on an omitted khabar", " — mahzûf habere müteallik zarf")),
  PREPT("فِي", "fi", H("بِمَا تَعَلَّقَ بِهِ «عِنْدَكُمْ»", "what «with you» hangs on", "«indekum»un müteallikine")), HADHA("فِي مَحَلِّ جَرٍّ بِـ«فِي»", "in the seat of jarr after «in»", "«fî» ile mahallen mecrûr", p="؟")]),
 SEN(7, "And I saw Ibn al-Mubārak answering him; then he rose and went out,",
     "İbnü'l-Mübârek'in ona cevap verdiğini gördüm; sonra kalktı ve çıktı;",
 [VERB("فَرَأَيْتُ", "raa", "mtu", g=["mahmuz-verbs", "naqis-verbs"], pre=("fa-isti",)),
  NOUN("ابْنَ", "ibn", "maful", mudaf=True), NAME("الْمُبَارَكِ", "mubarak-name", "mi"),
  VERB("يُجَاوِبُهُ", "jawaba", "u", form="form-iii-verbs", enc="هُ", encref=ML, hid="هُوَ", ref=IM, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ", "; the clause is a ḥāl, in the seat of nasb", "; cümle hâl, mahallen mansûb"), p="،"),
  PART("ثُمَّ", "thumma", "حَرْفُ عَطْفٍ لِلتَّرْتِيبِ وَالتَّرَاخِي مَبْنِيٌّ عَلَى الْفَتْحِ.", "ثُمَّ «then», a conjunction of order with an interval.", "«Sümme» tertip ve terâhî için atıf harfi.", ["atf-nasaq"], pos="conj"),
  VERB("قَامَ", "qama", "m", g=["hollow-verbs"], hid="هُوَ", ref=IM, p="،"),
  VERB("فَخَرَجَ", "kharaja", "m", hid="هُوَ", ref=IM, pre=("fa",), p="،")]),
 SEN(8, "and Mālik was taken with his manners; then Mālik said to us: This is Ibn al-Mubārak, the faqīh of Khurāsān.",
     "Mâlik onun edebine hayran kaldı; sonra Mâlik bize dedi ki: Bu, Horasan'ın fakihi İbnü'l-Mübârek'tir.",
 [VERB("فَأُعْجِبَ", "ujiba", "p", form="form-iv-verbs", g=["al-majhul-fil-kafiya"], doer_after=True, pre=("fa",)), NAME("مَالِكٌ", "malik-name", "naib"),
  NOUN("بِأَدَبِهِ", "adab", "majr", pre=("bi",), enc="هِ", ref=IM, note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«أُعْجِبَ»", " — the phrase hangs on «was taken with»", " — câr-mecrûr «u'cibe»ye müteallik"), p="،"),
  PART("ثُمَّ", "thumma", "حَرْفُ عَطْفٍ لِلتَّرْتِيبِ وَالتَّرَاخِي مَبْنِيٌّ عَلَى الْفَتْحِ.", "ثُمَّ «then», a conjunction of order with an interval.", "«Sümme» tertip ve terâhî için atıf harfi.", ["atf-nasaq"], pos="conj"),
  QALA_AFTER(), PRON_J("لَنَا", "li", "نَا", H("بِـ«قَالَ»", "«said»", "«kâle»ye"), ref=("يَحْيَى وَمَنْ مَعَهُ", "Yaḥyā and those with him", "Yahyâ ve yanındakiler")),
  NAME("مَالِكٌ", "malik-name", "fail", p=":"),
  HADHA("فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ", "in the seat of raf' as the mubtadaʾ", "mahallen merfû mübtedâ"),
  NOUN("ابْنُ", "ibn", "khabar", mudaf=True), NAME("الْمُبَارَكِ", "mubarak-name", "mi"),
  NOUN("فَقِيهُ", "faqih", "badal", "raf", mudaf=True, of=("ابْنُ الْمُبَارَكِ", "Ibn al-Mubārak", "İbnü'l-Mübârek")),
  NAME("خُرَاسَانَ", "khurasan", "mi", dipt="nun", p=".")]),
]
CHAPS = [S1]
NEW_GLOSS = {
 "sadafi": NN("صَدَفِيّ", "ص د ف", "of al-Ṣadif, a clan of Ḥimyar (a nisba)", "Sadefî (Himyer'den Sadif'e nisbet)", level=5),
 "waddah": NP("وَضَّاح", "Waḍḍāḥ — a man's name (Muḥammad ibn Waḍḍāḥ al-Qurṭubī's father)", "Vaddâh — erkek adı (Muhammed b. Vaddâh el-Kurtubî'nin babası)", level=5),
 "qari-reader": NN("قَارِئ", "ق ر أ", "a reader — one who reads a book aloud before a master", "okuyucu — hocanın önünde kitabı okuyan", level=3),
 "lisq": NN("لِصْق", "ل ص ق", "the place right next to (بِلِصْقِهِ: close at his side)", "bitişik yer (بِلِصْقِهِ: tam yanında)", level=5),
 "tazahzaha": NV("تَزَحْزَحَ", "ز ح ز ح", "Q2", "to move aside, to shift over (to make room)", "kenara çekilmek, yer açmak", level=5),
}
V_NEW = {"tazahzaha": SG.derived("الرُّبَاعِيُّ الْمَزِيدُ: تَفَعْلَلَ يَتَفَعْلَلُ تَفَعْلُلًا", "تَفَعْلَلَ يَتَفَعْلَلُ", "َ", "تَزَحْزَح", "تَزَحْزَح", "تَزَحْزَح", "تَزَحْزُح", "مُتَزَحْزِح", None, None, None,
                                 "رُبَاعِيٌّ مَزِيدٌ بِحَرْفٍ، لَازِمٌ: تَزَحْزَحَ عَنْ مَكَانِهِ يَتَزَحْزَحُ تَزَحْزُحًا: تَنَحَّى.")}
GLOSS_HERE = {"aqada-hold-back": ("to seat someone (أَقْعَدَهُ: made him sit)", "oturtmak (أَقْعَدَهُ: onu oturttu)"),
              "jawaba": ("to answer (a question put to one)", "(sorulana) cevap vermek"),
              "said-name": ("Saʿīd — here the father of Abū ʿUmar Aḥmad al-Ṣadafī", "Saîd — burada Ebû Ömer Ahmed es-Sadefî'nin babası"),
              "muhammad": ("Muḥammad — here Muḥammad ibn Waḍḍāḥ of Cordoba (d. 287 AH)", "Muhammed — burada Kurtubalı Muhammed b. Vaddâh (ö. 287)"),
              "yahya": ("Yaḥyā — here Yaḥyā ibn Yaḥyā al-Laythī, the Andalusian transmitter of Mālik's Muwaṭṭaʾ", "Yahyâ — burada Mâlik'in Muvatta'ını rivayet eden Endülüslü Yahyâ b. Yahyâ el-Leysî"),
              "malik-name": ("Mālik — here Mālik ibn Anas, the imam of Medina", "Mâlik — burada Medine imamı Mâlik b. Enes"),
              "ahmad": ("Aḥmad — here Abū ʿUmar Aḥmad ibn Saʿīd al-Ṣadafī, the Andalusian historian", "Ahmed — burada Endülüslü tarihçi Ebû Ömer Ahmed b. Saîd es-Sadefî")}
_bad, OURS = siyar_layers(SLUG, CHAPS)
assert not _bad, ("a printed vowel changed", _bad)
WDIFF = witness_diff(SLUG)
HOCA = [("«فَاسْتُؤْذِنَ لِعَبْدِ اللهِ» — the deputy doer taken to be the phrase «لِعَبْدِ اللهِ» (the passive of a verb that reaches its object through a letter)", "«fe'stü'zine li-Abdillâh» — nâib-i fâil câr-mecrûr «li-Abdillâh» alındı"),
        ("«تَزَحْزَحَ» after «رَأَيْنَا مَالِكًا» taken as a ḥāl (seeing with the eye)", "«tezahzaha», «raeynâ Mâliken»den sonra hâl alındı (gözle görme)"),
        ("«بِلِصْقِهِ» — the lām's kasra is ours; لِصْق «the place right next to»", "«bi-lisqıhî» — lâmın kesresi bizimdir; لِصْق «bitişik yer»"),
        ("«أَوْ» between Mālik's two questions read as the narrator's doubt", "Mâlik'in iki sorusu arasındaki «ev» râvînin şüphesi olarak okundu"),
        ("«فَقِيهُ خُرَاسَانَ» a badal of «ابْنُ الْمُبَارَكِ» (a second khabar is also said)", "«fakîhu Horâsân» «İbnü'l-Mübârek»ten bedel (ikinci haber de denir)")]
MANIFEST = manifest_siyar(SLUG, 4, {"ar": "ابْنُ الْمُبَارَكِ فِي مَجْلِسِ مَالِكٍ", "en": "Ibn al-Mubārak in Mālik's Circle", "tr": "Mâlik'in Meclisinde İbnü'l-Mübârek"},
  {"ar": "مَالِكٌ يُوَسِّعُ لِضَيْفِهِ", "en": "Mālik makes room for his guest", "tr": "Mâlik misafirine yer açar"},
  "the entry on ʿAbd Allāh ibn al-Mubārak (no. 112)", "Abdullah b. el-Mübârek maddesi (no. 112)", "تَرْجَمَةُ عَبْدِ اللهِ بْنِ الْمُبَارَكِ (رَقْمُ ١١٢)", 8, "420", "vol. 7, pp. 391–392",
  "from «مِنْ (تَارِيْخِ أَبِي عُمَرَ أَحْمَدَ بنِ سَعِيْدٍ الصَّدَفِيِّ)» to «فَقِيْهُ خُرَاسَانَ» — Yaḥyā ibn Yaḥyā's report, whole",
  "«مِنْ (تَارِيْخِ أَبِي عُمَرَ أَحْمَدَ بنِ سَعِيْدٍ الصَّدَفِيِّ)»den «فَقِيْهُ خُرَاسَانَ»a kadar — Yahyâ b. Yahyâ'nın rivayeti, tam olarak",
  "مِنْ «مِنْ تَارِيخِ أَبِي عُمَرَ أَحْمَدَ بْنِ سَعِيدٍ الصَّدَفِيِّ» إِلَى «فَقِيهُ خُرَاسَانَ»", OURS, WDIFF, hoca=HOCA,
  dropped_en="the parentheses round the book's title are kept, as quote marks on the title's first and last words", dropped_tr="kitap adının etrafındaki parantezler, başlığın ilk ve son kelimesinde tırnak olarak korundu")
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW_GLOSS, MANIFEST, GLOSS_HERE, V_NEW=V_NEW)
