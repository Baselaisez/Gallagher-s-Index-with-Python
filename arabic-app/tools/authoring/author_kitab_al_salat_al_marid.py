"""Author content/samples/kitab-al-salat-al-marid — «صَلَاةُ الْمَرِيضِ», on the shelf «الْفِقْه» (v491-STA).

RECEIVED TEXT, VERBATIM: al-Qudūrī (d. 428), al-Mukhtaṣar, ed. ʿUwayḍa, DKI 1997, p. 36 (Shamela 124336, p. 26): the whole chapter of the
prayer of the sick. research/sources/kitab-al-salat-al-marid-src.txt; vowels checked against al-Jawhara 1:79–81; two misprints corrected.
Run: python3 tools/authoring/author_kitab_al_salat_al_marid.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import fiqh376_common as _k
from fiqh376_common import *
_k.PUBLISHED = "2026-12-24"

SLUG = "kitab-al-salat-al-marid"
MR = ("الْمَرِيضِ", "the sick man", "hasta"); SH = ("الصَّحِيحِ", "the healthy man", "sağlam kimse"); PRY = ("الصَّلَاةِ", "the prayer", "namaz"); MN = ("«مَنْ»", "«whoever»", "«men»"); FV = ("خَمْسِ الصَّلَوَاتِ", "the five prayers", "beş vakit"); TH = ("«شَيْئًا»", "«a thing»", "«şey'en»")
TITLES = [{"ar": "قَاعِدًا، ثُمَّ إِيمَاءً", "en": "Sitting, Then by Nodding", "tr": "Oturarak, Sonra Îmâ ile"}, {"ar": "مُسْتَلْقِيًا", "en": "Lying Down", "tr": "Yatarak"}, {"ar": "إِذَا تَغَيَّرَتِ الْحَالُ", "en": "When His State Changes", "tr": "Hâli Değişince"}]
def D(full, lex, kind, ref=MR, **kw): return VERB(full, lex, kind, hid="هُوَ", ref=ref, **kw)
HALC = (" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ", "; the clause is a ḥāl, in the seat of nasb", "; cümle hâldir, mahallen mansûb")
HAL2 = (" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ ثَانِيَةٌ", "; the clause is a second ḥāl, in the seat of nasb", "; cümle ikinci hâldir, mahallen mansûb")
HOLLOW = ("، وَأَصْلُهُ «يَسْتَطِيعُ»، حُذِفَتِ الْيَاءُ لِالْتِقَاءِ السَّاكِنَيْنِ", "; it is «yastaṭīʿu», its ya dropped where two still letters met", "; aslı «yestatî'u»dur, iki sâkin buluşunca yâ düşmüştür")
SHN = tuple(a + b for a, b in zip(HOLLOW, (" — وَالْجُمْلَةُ فِعْلُ الشَّرْطِ", "; the clause is the condition", "; cümle şarttır")))
def CANNOT(pre=("fa",), note=("", "", ""), ref=MR): return [IN(pre, note=note), LAM(), D("يَسْتَطِعِ", "istataa", "ujk", ref, form="form-x-verbs", g=["hollow-verbs"], cl=SHN)]
def BOW(p=None, case="maful"): return [NOUN("الرُّكُوعَ", "ruku", "maful"), NOUN("وَالسُّجُودَ", "sujud", "atf", "nasb", pre=("wa",), of=("الرُّكُوعَ", "the bowing", "rükû"), p=p)]
def BOWJ(by, p=None): return [NOUN("الرُّكُوعِ", "ruku", "majr", by=by), NOUN("وَالسُّجُودِ", "sujud", "atf", "jarr", pre=("wa",), of=("الرُّكُوعِ", "the bowing", "rükû"), p=p)]
def IMA(p=None): return NOUN("إِيمَاءً", "ima", "mm", p=p)
def NOR(): return PART("وَلَا", "la-nafiya", "زَائِدَةٌ لِتَوْكِيدِ النَّفْيِ، مَبْنِيَّةٌ عَلَى السُّكُونِ.", "«nor»: this لَا only strengthens the denial already made.", "«ne de»: bu «lâ» zâidedir, önceki nefyi pekiştirir.", ["la-nafiya", "atf-nasaq"], pre=("wa",))
def BIN(full, lex, hang, p=None, **kw): return NOUN(full, lex, "majr", pre=("bi",), note=JN(hang), p=p, **kw)
NOD = HG("أَوْمَأَ", "nods", "evmee'ye"); NODU = HG("يُومِئُ", "nods", "yûmiü'ye")
S1 = [
 SEN(1, "When standing becomes impossible for the sick man, he prays sitting, bowing and prostrating.", "Hasta ayakta duramaz olunca, oturarak, rükû ve secde ederek namaz kılar.",
 [IDHA(), VERB("تَعَذَّرَ", "taadhdhara", "m", form="form-v-verbs", doer_after=True, cl=SHI), PREPT("عَلَى", "ala", HG("تَعَذَّرَ", "becomes impossible", "teazzera'ya")), NOUN("الْمَرِيضِ", "marid", "majr", by="عَلَى"), NOUN("الْقِيَامُ", "qiyam", "fail", p="،"),
  D("صَلَّى", "salla", "ma", form="form-ii-verbs", g=["naqis-verbs"], cl=JWI), NOUN("قَاعِدًا", "qaid", "hal"), D("يَرْكَعُ", "rakaa", "u", cl=HAL2), D("وَيَسْجُدُ", "sajada", "u", pre=("wa",), p=".")]),
 SEN(2, "If he is not able to bow and prostrate, he nods with his head, and makes the prostration lower than the bowing.", "Rükû ve secdeye gücü yetmezse başıyla îmâ eder; secdeyi rükûdan daha alçak yapar.",
 [*CANNOT(), *BOW(p="،"), D("أَوْمَأَ", "awmaa", "m", form="form-iv-verbs", g=["mahmuz-verbs"], cl=JAWAB), IMA(), BIN("بِرَأْسِهِ", "ras", NOD, enc="هِ", ref=MR, p="،"),
  D("وَجَعَلَ", "jaala", "m", pre=("wa",)), NOUN("السُّجُودَ", "sujud", "maful"), NOUN("أَخْفَضَ", "akhfad", "maful2", dipt="wasf"), PREPT("مِنَ", "min", HG("أَخْفَضَ", "lower", "ahfada'ya")), NOUN("الرُّكُوعِ", "ruku", "majr", by="مِنْ", p=".")]),
 SEN(3, "He does not lift anything to his face to prostrate on.", "Üzerine secde etmek için yüzüne bir şey kaldırmaz.",
 [LA(("wa",)), D("يَرْفَعُ", "rafaa", "u"), PREPT("إِلَى", "ila", HG("يَرْفَعُ", "lift", "yerfau'ya")), NOUN("وَجْهِهِ", "wajh", "majr", by="إِلَى", enc="هِ", ref=MR), NOUN("شَيْئًا", "shay", "maful"), D("يَسْجُدُ", "sajada", "u", cl=SIFA("شَيْئًا", "a thing", "şey'en", "نَصْبٍ", "nasb", "mansûb")), PRON_J("عَلَيْهِ", "ala", "هِ", HG("يَسْجُدُ", "prostrate", "yescüdü'ye"), ref=TH, p=".")]),
]
S2 = [
 SEN(1, "If he is not able to sit, he lies on his back, puts his feet towards the qibla, and nods for the bowing and the prostration.", "Oturmaya da gücü yetmezse sırtüstü yatar, ayaklarını kıbleye doğru uzatır, rükû ve secdeyi îmâ ile yapar.",
 [*CANNOT(), NOUN("الْقُعُودَ", "quud", "maful", p="،"), D("اسْتَلْقَى", "istalqa", "ma", form="form-x-verbs", g=["naqis-verbs"], cl=JAWAB), PREPT("عَلَى", "ala", HG("اسْتَلْقَى", "lies", "istelkā'ya")), NOUN("ظَهْرِهِ", "zahr", "majr", by="عَلَى", enc="هِ", ref=MR, p="،"),
  D("وَجَعَلَ", "jaala", "m", pre=("wa",)), NOUN("رِجْلَيْهِ", "rijl", "maful", sign="du", enc="هِ", ref=MR, g=("al-muthanna",)), PREPT("إِلَى", "ila", HM("مَفْعُولٍ ثَانٍ لِـ«جَعَلَ»", "second object of «puts»", "«ceale»nin ikinci mef'ûlüne")), NOUN("الْقِبْلَةِ", "qibla", "majr", by="إِلَى", p="،"),
  D("وَأَوْمَأَ", "awmaa", "m", form="form-iv-verbs", g=["mahmuz-verbs"], pre=("wa",)), BIN("بِالرُّكُوعِ", "ruku", NOD), NOUN("وَالسُّجُودِ", "sujud", "atf", "jarr", pre=("wa",), of=("الرُّكُوعِ", "the bowing", "rükû"), p=".")]),
 SEN(2, "If he lies on his side with his face towards the qibla, and nods, that is allowed.", "Yüzü kıbleye dönük olarak yanı üzerine yatıp îmâ ederse caizdir.",
 [IN(("wa",), full="إِنِ"), D("اسْتَلْقَى", "istalqa", "ma", form="form-x-verbs", g=["naqis-verbs"], cl=SHART), PREPT("عَلَى", "ala", HG("اسْتَلْقَى", "lies", "istelkā'ya")), NOUN("جَنْبِهِ", "janb-ant", "majr", by="عَلَى", enc="هِ", ref=MR), NOUN("وَوَجْهُهُ", "wajh", "mubt", pre=("wa-hal",), enc="هُ", ref=MR, note=HALC), PREPT("إِلَى", "ila", HM("خَبَرِ الْمُبْتَدَإِ", "khabar", "mübtedânın haberine")), NOUN("الْقِبْلَةِ", "qibla", "majr", by="إِلَى"),
  D("وَأَوْمَأَ", "awmaa", "m", form="form-iv-verbs", g=["mahmuz-verbs"], pre=("wa",), p="،"), D("جَازَ", "jaaza", "m", ("الْفِعْلِ", "what he did", "yaptığı"), g=["hollow-verbs"], cl=JAWAB, p=".")]),
 SEN(3, "If he is not able to nod with his head, he puts the prayer off; he does not nod with his eyes, nor with his heart, nor with his eyebrows.", "Başıyla îmâya da gücü yetmezse namazı erteler; gözleriyle, kalbiyle ve kaşlarıyla îmâ etmez.",
 [*CANNOT(), NOUN("الْإِيمَاءَ", "ima", "maful"), BIN("بِرَأْسِهِ", "ras", HG("الْإِيمَاءَ", "nodding", "îmâ'ya"), enc="هِ", ref=MR, p="،"), D("أَخَّرَ", "akhkhara", "m", form="form-ii-verbs", g=["mahmuz-verbs"], cl=JAWAB), NOUN("الصَّلَاةَ", "salat", "maful", p="،"),
  LA(("wa",)), D("يُومِئُ", "awmaa", "u", form="form-iv-verbs", g=["mahmuz-verbs"]), BIN("بِعَيْنَيْهِ", "ayn-eye", NODU, sign="du", enc="هِ", ref=MR, g=("al-muthanna",)), NOR(), BIN("بِقَلْبِهِ", "qalb", NODU, enc="هِ", ref=MR), NOR(), BIN("بِحَاجِبَيْهِ", "hajib-eyebrow", NODU, sign="du", enc="هِ", ref=MR, g=("al-muthanna",), p=".")]),
 SEN(4, "If he is able to stand but not able to bow and prostrate, standing is not binding on him,", "Ayakta durabilir de rükû ve secde edemezse, kıyam ona gerekmez;",
 [IN(("fa",)), D("قَدَرَ", "qadara-able", "m", cl=SHART), PREPT("عَلَى", "ala", HG("قَدَرَ", "is able", "kadera'ya")), NOUN("الْقِيَامِ", "qiyam", "majr", by="عَلَى"), LAM(("wa",)), D("يَقْدِرْ", "qadara-able", "uj"), PREPT("عَلَى", "ala", HG("يَقْدِرْ", "is able", "yakdir'e")), *BOWJ("عَلَى", p="،"),
  LAM(), VERB("يَلْزَمْهُ", "lazima", "uj", enc="هُ", encref=MR, doer_after=True, cl=JAWAB_J), NOUN("الْقِيَامُ", "qiyam", "fail", p="،")]),
 SEN(5, "and it is allowed that he pray sitting, nodding.", "oturarak, îmâ ederek kılması caizdir.",
 [VERB("وَجَازَ", "jaaza", "m", g=["hollow-verbs"], pre=("wa",), note=("، وَفَاعِلُهُ الْمَصْدَرُ الْمُؤَوَّلُ بَعْدَهُ", "; its doer is the maṣdar clause that follows", "; fâili sonraki te'vîlî masdardır")), AN_M(), D("يُصَلِّيَ", "salla", "us", form="form-ii-verbs", g=["naqis-verbs"], cl=MFA), NOUN("قَاعِدًا", "qaid", "hal"), D("يُومِئُ", "awmaa", "u", form="form-iv-verbs", g=["mahmuz-verbs"], cl=HAL2), IMA(p=".")]),
]
S3 = [
 SEN(1, "If the healthy man has prayed part of his prayer standing, and then an illness befalls him, he completes it sitting, bowing and prostrating,", "Sağlam kimse namazının bir kısmını ayakta kılar da sonra hastalanırsa, onu oturarak, rükû ve secde ederek tamamlar;",
 [IN(("fa",)), VERB("صَلَّى", "salla", "ma", form="form-ii-verbs", g=["naqis-verbs"], doer_after=True, cl=SHART), NOUN("الصَّحِيحُ", "sahih", "fail"), NOUN("بَعْضَ", "bad", "maful", mudaf=True), NOUN("صَلَاتِهِ", "salat", "mi", enc="هِ", ref=SH), NOUN("قَائِمًا", "qaim", "hal"), THUMMA(), VERB("حَدَثَ", "hadatha", "m", doer_after=True), PRON_J("بِهِ", "bi", "هِ", HG("حَدَثَ", "befalls", "hadese'ye"), ref=SH), NOUN("مَرَضٌ", "marad", "fail", p="،"),
  D("أَتَمَّهَا", "atamma", "m", SH, form="form-iv-verbs", g=["doubled-verbs"], enc="هَا", encref=PRY, cl=JAWAB), NOUN("قَاعِدًا", "qaid", "hal"), D("يَرْكَعُ", "rakaa", "u", SH, cl=HAL2), D("وَيَسْجُدُ", "sajada", "u", SH, pre=("wa",), p="،")]),
 SEN(2, "or nodding if he is not able to bow and prostrate, or lying down if he is not able to sit.", "rükû ve secdeye gücü yetmezse îmâ ederek, oturmaya gücü yetmezse yatarak.",
 [AW(), D("يُومِئُ", "awmaa", "u", SH, form="form-iv-verbs", g=["mahmuz-verbs"], cl=ATFJ("يَرْكَعُ", "bows", "yerkeu")), *CANNOT((), DZ, SH), *BOW(p="،"), AW(), NOUN("مُسْتَلْقِيًا", "mustalqi", "atf", "nasb", of=("قَاعِدًا", "sitting", "oturarak")), *CANNOT((), DZ, SH), NOUN("الْقُعُودَ", "quud", "maful", p=".")]),
 SEN(3, "If he prays by nodding and then becomes able to bow and prostrate, he begins the prayer anew.", "Îmâ ile kılarken sonra rükû ve secdeye gücü yeterse, namaza yeniden başlar.",
 [IN(("fa",)), D("صَلَّى", "salla", "ma", form="form-ii-verbs", g=["naqis-verbs"], cl=SHART), BIN("بِإِيمَاءٍ", "ima", HG("صَلَّى", "prays", "sallâ'ya")), THUMMA(), D("قَدَرَ", "qadara-able", "m"), PREPT("عَلَى", "ala", HG("قَدَرَ", "is able", "kadera'ya")), *BOWJ("عَلَى", p="،"), D("اسْتَأْنَفَ", "istanafa", "m", form="form-x-verbs", g=["mahmuz-verbs"], cl=JAWAB), NOUN("الصَّلَاةَ", "salat", "maful", p=".")]),
 SEN(4, "Whoever faints for five prayers or fewer makes them up when he recovers.", "Beş vakit namaz süresi veya daha az baygın kalan, iyileşince onları kaza eder.",
 [MAN_SH(("wa-isti",)), VERB("أُغْمِيَ", "ughmiya", "p", form="form-iv-verbs", g=["naqis-verbs", "naib-al-fail"], note=("، وَنَائِبُ الْفَاعِلِ الْجَارُّ وَالْمَجْرُورُ بَعْدَهُ", "; its deputy doer is the phrase after it", "; nâib-i fâili sonraki câr-mecrûrdur"), cl=SHART), PRON_J("عَلَيْهِ", "ala", "هِ", HG("أُغْمِيَ", "faints", "uğmiye'ye"), ref=MN), NOUN("خَمْسَ", "khams", "zarf", mudaf=True, g=("asma-al-adad-fil-kafiya",), note=(" — وَهُوَ نَائِبٌ عَنِ الظَّرْفِ: وَقْتَ خَمْسِ صَلَوَاتٍ", "; it stands in for an adverb of time: «for the time of five prayers»", "; zarfın yerini tutar: «beş namaz vakti kadar»")), NOUN("صَلَوَاتٍ", "salat", "mi", g=("jam-muannath-salim",)),
  MA_M(("فِي مَحَلِّ نَصْبٍ مَعْطُوفٌ عَلَى «خَمْسَ»", "in the seat of nasb, conjoined to «five»", "mahallen mansûb, «hamse»ye ma'tûf"), full="فَمَا", pre=("fa",)), Z("دُونَهَا", "duna", hang=HM("صِلَةِ «مَا»", "clause that completes «mā»", "«mâ»nın sılasına"), enc="هَا", ref=FV, p="،"), D("قَضَاهَا", "qada-verb", "ma", MN, g=["naqis-verbs"], enc="هَا", encref=FV, cl=JAWAB), IDHA(hang=True), D("صَحَّ", "sahha", "m", MN, g=["doubled-verbs"], cl=SHI, p=".")]),
 SEN(5, "If he misses more than that through fainting, he does not make them up.", "Baygınlık yüzünden bundan fazlası geçerse kaza etmez.",
 [IN(("fa",)), VERB("فَاتَتْهُ", "fata", "mt", g=["hollow-verbs"], enc="هُ", encref=MN, doer_after=True, cl=SHART), BIN("بِالْإِغْمَاءِ", "ighma", HG("فَاتَتْهُ", "pass him by", "fâtet'e")), NOUN("أَكْثَرُ", "akthar", "fail", dipt="wasf"), PREPT("مِنْ", "min", HG("أَكْثَرُ", "more", "ekseru'ya")), DHALIKA(S_J("مِنْ"), p="،"), LAM(), D("يَقْضِ", "qada-verb", "ujy", MN, g=["naqis-verbs"], cl=JAWAB_J, p=".")]),
]
CHAPS = [S1, S2, S3]
NEW, V = new_of(CHAPS)
NEW.update({
 "akhfad": NN("أَخْفَض", "خ ف ض", "lower (the form of more: ism tafḍīl)", "daha alçak (ism-i tafdîl)", 4), "istalqa": NV("اِسْتَلْقَى", "ل ق ي", "X", "to lie down on one's back", "sırtüstü yatmak", level=4),
 "mustalqi": NN("مُسْتَلْقٍ", "ل ق ي", "lying down (ism fāʿil of اِسْتَلْقَى)", "yatan (اِسْتَلْقَى'nın ism-i fâili)", 4), "hajib-eyebrow": NN("حَاجِب", "ح ج ب", "an eyebrow", "kaş", 3), "ighma": NN("إِغْمَاء", "غ م ي", "fainting, a swoon (maṣdar)", "baygınlık, bayılma (masdar)", 5),
})
V["istalqa"] = LIKE("istasqa", [("س(?=[َُِْ]ق)", "ل")], masdar="اِسْتِلْقَاء", ismFail="مُسْتَلْقٍ", ismMaful=None, majhulMazi=None, majhulMudari=None, note="نَاقِصٌ مِنَ الِاسْتِفْعَالِ، لَازِمٌ: اِسْتَلْقَى عَلَى ظَهْرِهِ يَسْتَلْقِي.")
GLOSS_HERE = {
 "ima": ("nodding: bowing the head as a sign, in place of a movement (maṣdar of أَوْمَأَ)", "îmâ: hareket yerine baş eğerek işaret (أَوْمَأَ'nın masdarı)"), "awmaa": ("to nod, to make a sign with the head", "îmâ etmek, başıyla işaret etmek"), "taadhdhara": ("to become impossible (for: ʿalā)", "mümkün olmamak (عَلَى ile: -e)"),
 "qiyam": ("standing (in the prayer)", "kıyam, ayakta durma"), "ruku": ("bowing (in the prayer)", "rükû"), "sujud": ("prostrating (in the prayer)", "secde"), "quud": ("sitting (maṣdar)", "oturma (masdar)"), "qaid": ("sitting", "oturarak"), "qaim": ("standing", "ayakta"), "marid": ("a sick man", "hasta"), "sahih": ("sound, healthy", "sağlam, sıhhatli"),
 "salla": ("to pray, to perform the prayer", "namaz kılmak"), "salat": ("the prayer", "namaz"), "rakaa": ("to bow (in the prayer)", "rükû etmek"), "sajada": ("to prostrate", "secde etmek"), "jaala": ("to make; to put", "yapmak; koymak"), "janb-ant": ("a side, a flank", "yan, böğür"), "zahr": ("the back", "sırt"), "akhkhara": ("to put off, to delay", "ertelemek, geciktirmek"), "wajh": ("a face", "yüz"),
 "lazima": ("to be binding on", "gerekmek, lâzım olmak"), "jaaza": ("to be allowed, valid (fiqh)", "caiz olmak (fıkıh)"), "atamma": ("to complete", "tamamlamak"), "istanafa": ("to begin anew", "yeniden başlamak"), "ughmiya": ("(passive) to faint: أُغْمِيَ عَلَيْهِ «he fainted»", "(meçhul) bayılmak: أُغْمِيَ عَلَيْهِ «bayıldı»"), "hadatha": ("to befall, to occur", "başına gelmek, meydana gelmek"),
 "qada-verb": ("to make up (a missed prayer) (fiqh)", "kaza etmek (kaçan namazı) (fıkıh)"), "fata": ("to pass (someone) by: of a prayer, to be missed", "geçmek, kaçmak (namaz için)"), "duna": ("below, fewer than", "-den az, -in altında"), "sahha": ("to recover, to be well", "iyileşmek"), "akthar": ("more (ism tafḍīl)", "daha çok (ism-i tafdîl)"),
}
MANIFEST = manifest_fiqh(SLUG, "quduri", 4, {"ar": "صَلَاةُ الْمَرِيضِ", "en": "The Prayer of the Sick", "tr": "Hastanın Namazı"},
 {"en": "A whole short chapter of al-Qudūrī's Mukhtaṣar: he who cannot stand sits, he who cannot bow nods, he who cannot sit lies down", "tr": "Kudûrî'nin Muhtasar'ından kısa bir bâbın tamamı: ayakta duramayan oturur, eğilemeyen îmâ eder, oturamayan yatar"},
 ("بَابُ صَلَاةِ الْمَرِيضِ، ص ٣٦", "Bāb ṣalāt al-marīḍ, p. 36 (Shamela p. 26)", "Bâbü salâti'l-marîz, s. 36 (Şâmile s. 26)"),
 ("الْبَابُ كُلُّهُ: مِنْ «إِذَا تَعَذَّرَ» إِلَى «لَمْ يَقْضِ»", "the whole chapter, from «When standing becomes impossible» to «he does not make them up»", "bâbın tamamı: «ayakta duramaz olunca»dan «kaza etmez»e kadar"),
 fixes=[("رجله", "رِجْلَيْهِ", "Jawhara 1:80, Lubāb 1:100"), ("بعينه", "بِعَيْنَيْهِ", "Jawhara 1:80, Lubāb 1:100")], witness=("jawhara", "lubab"),
 hoca=[("al-Jawhara 1:80 and al-Lubāb 1:101 have one sentence more, after «إن لم يستطع القعود»: «ومن صلى قاعدا يركع ويسجد لمرض به ثم صح بنى على صلاته قائما» («he who prays sitting, for an illness, and then recovers, goes on from there standing»). This print leaves it out; it was NOT added", "Cevhere 1:80 ve Lübâb 1:101'de «إن لم يستطع القعود»dan sonra bir cümle daha vardır: «ومن صلى قاعدا يركع ويسجد لمرض به ثم صح بنى على صلاته قائما» («hastalıktan oturarak kılan, iyileşirse ayakta devam eder»). Bu baskıda yoktur; EKLENMEMİŞTİR"),
       ("«فإن صلى بإيماء» is this print's; al-Jawhara and al-Lubāb have «فإن صلى بعض صلاته بإيماء», and this is the sense translated", "«فإن صلى بإيماء» bu baskınındır; Cevhere'de ve Lübâb'da «فإن صلى بعض صلاته بإيماء»dir ve tercüme bu anlamdadır"),
       ("«أخر الصلاة»: whether he makes the prayers up when they pass a day and a night is a matter the commentators differ on (al-Jawhara 1:80); the matn says only that he puts them off", "«أخر الصلاة»: geciken namazlar bir gün bir geceyi aşarsa kaza edilip edilmeyeceğinde şârihler ihtilaf eder (Cevhere 1:80); metin yalnız ertelendiğini söyler")])
finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE=GLOSS_HERE, LEMMA_HERE={}, V_NEW=V, FIX=[("رجله", "رجليه", 1), ("بعينه", "بعينيه", 1)])
