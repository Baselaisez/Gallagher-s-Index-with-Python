"""Author content/samples/bayan-yawm-al-id — the feast day is like the Day of Rising (v379-STO).

RECEIVED TEXT, VERBATIM: Ibn al-Jawzī, Ṣayd al-khāṭir (Shamela 12028), item 359, pp. 480–481; two places inside it are left out, each marked «[…]»:
research/sources/bayan-yawm-al-id-src.txt.
Run: python3 tools/authoring/author_bayan_yawm_al_id.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stories379_common import *

SLUG = "bayan-yawm-al-id"
PEOPLE = ("النَّاسِ", "the people", "insanlar"); DEAD = ("الْمَوْتَى", "the dead", "ölüler"); WHO = ("مَنْ", "the one who", "«men»"); UNJUST = ("الظَّلَمَةِ", "the unjust", "zalimler")
MANN = ("فُلَانٍ", "so-and-so", "filan")
FI = lambda h, **k: PREPT("فِي", "fi", h, **k)
TITLES = [{"ar": "يَوْمُ الْعِيدِ", "en": "The Day of the Feast", "tr": "Bayram Günü"}]
SAID = (" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ نَائِبُ فَاعِلِ «يُقَالُ»", "; what is said is the deputy doer of «it is said»", "; söylenen cümle «yukâlü»nün nâib-i fâilidir")
S1 = [
 SEN(1, "I saw the people on the day of the feast, and I likened the sight to the Rising.", "Bayram günü insanları gördüm ve bu hâli kıyamete benzettim.",
 [VERB("رَأَيْتُ", "raa", "mtu", g=["naqis-verbs", "mahmuz-verbs"]), NOUN("النَّاسَ", "nas", "maful"), NOUN("يَوْمَ", "yawm", "zarf", mudaf=True), NOUN("الْعِيدِ", "id", "mi", p="،"),
  VERB("فَشَبَّهْتُ", "shabbaha", "mtu", form="form-ii-verbs", pre=("fa",)), NOUN("الْحَالَ", "hal-state", "maful"), NOUN("بِالْقِيَامَةِ", "qiyama", "majr", pre=("bi",), note=HG(hg("شَبَّهْتُ", "I likened", "«şebbehtü»ye")), p=":")]),
 SEN(2, "For when they woke from their sleep, they came out to their feast as the dead come out of their graves to their gathering.", "Çünkü uykularından uyanınca, ölülerin kabirlerinden mahşerlerine çıkması gibi bayramlarına çıktılar.",
 [INNA_P("فَإِنَّهُمْ", "inna", enc="هُمْ", ref=PEOPLE, pre=("fa-taleel",)), LAMMA(pre=()), VERB("انْتَبَهُوا", "intabaha", "mw", form="form-viii-verbs"),
  PREPT("مِنْ", "min", hg("انْتَبَهُوا", "they woke", "«intebehû»ya")), NOUN("نَوْمِهِمْ", "nawm", "majr", by="مِنْ", enc="هِمْ", ref=PEOPLE, p="،"),
  VERB("خَرَجُوا", "kharaja", "mw", cl=(" — وَالْجُمْلَةُ جَوَابُ «لَمَّا»، وَلَمَّا وَجَوَابُهَا فِي مَحَلِّ رَفْعٍ خَبَرُ «إِنَّ»", "; it answers «when», and «when» with its answer is the predicate of إِنَّ", "; «lemmâ»nın cevabıdır; «lemmâ» ile cevabı inne'nin haberidir")),
  PREPT("إِلَى", "ila", hg("خَرَجُوا", "they came out", "«haracû»ya")), NOUN("عِيدِهِمْ", "id", "majr", by="إِلَى", enc="هِمْ", ref=PEOPLE),
  KAF_N("كَخُرُوجِ", "khuruj", KHM("مَفْعُولٍ مُطْلَقٍ، وَالتَّقْدِيرُ: خُرُوجًا كَخُرُوجِ الْمَوْتَى", "absolute object («a coming out like …»)", "mef'ûl-i mutlaka («... çıkışı gibi bir çıkışla»)"), mudaf=True), NOUN("الْمَوْتَى", "mawta", "mi", sign="maq"),
  PREPT("مِنْ", "min", hg("خُرُوجِ", "the coming out", "«hurûc»a")), NOUN("قُبُورِهِمْ", "qabr", "majr", by="مِنْ", enc="هِمْ", ref=DEAD),
  PREPT("إِلَى", "ila", hg("خُرُوجِ", "the coming out", "«hurûc»a")), NOUN("حَشْرِهِمْ", "hashr", "majr", by="إِلَى", enc="هِمْ", ref=DEAD, p=".")]),
 SEN(3, "Among them is one whose adornment and whose mount are the finest there are; among them the one between; among them the despised.", "Kiminin süsü en son derecede, bineği de öyledir; kimi orta hâllidir, kimi de hor görülendir.",
 [PRON_J("فَمِنْهُمْ", "min", "هُمْ", FIRST, ref=PEOPLE, pre=("fa",)), MAN_MAWSUL("مَنْ", *MUBT_LATE),
  NOUN("زِينَتُهُ", "zina", "mubt", enc="هُ", ref=WHO), NOUN("الْغَايَةُ", "ghaya", "khabar", note=SILA_JUMLA, p="،"),
  NOUN("وَمَرْكَبُهُ", "markab", "mubt", enc="هُ", ref=WHO, pre=("wa",)), NOUN("النِّهَايَةُ", "nihaya", "khabar", p="،"),
  PRON_J("وَمِنْهُمُ", "min", "هُمُ", FIRST, ref=PEOPLE, pre=("wa",)), NOUN("الْمُتَوَسِّطُ", "mutawassit", "mubtm", p="،"),
  PRON_J("وَمِنْهُمُ", "min", "هُمُ", FIRST, ref=PEOPLE, pre=("wa",)), NOUN("الْمَرْذُولُ", "mardhul", "mubtm", p="،")]),
 SEN(4, "And so will the states of the people be on the Day of Rising.", "Kıyamet günü insanların hâlleri de böyledir.",
 [PREPT("وَعَلَى", "ala", FIRST, pre=("wa-isti",)), HADHA("فِي مَحَلِّ جَرٍّ بِـ«عَلَى»", "in the seat of jarr after عَلَى", "«alâ» ile mahallen mecrûr", g=["huruf-jarr"]),
  NOUN("أَحْوَالُ", "hal-state", "mubtm", mudaf=True), NOUN("النَّاسِ", "nas", "mi"), NOUN("يَوْمَ", "yawm", "zarf", mudaf=True), NOUN("الْقِيَامَةِ", "qiyama", "mi", p=GAP)]),
 SEN(5, "Some people are trodden on in the crush of the feast; so too the unjust: the people will tread on them with their feet at the Rising.", "İnsanlardan bayram kalabalığında çiğnenenler olur; zalimler de öyledir: kıyamette insanlar onları ayaklarıyla çiğner.",
 [PREPT("وَمِنَ", "min", FIRST, pre=("wa-isti",)), NOUN("النَّاسِ", "nas", "majr", by="مِنْ"), MAN_MAWSUL("مَنْ", *MUBT_LATE), VERB("يُدَاسُ", "dasa", "pu", g=["hollow-verbs", "naib-al-fail"], hid="هُوَ", ref=WHO, cl=SILA_JUMLA),
  FI(hg("يُدَاسُ", "is trodden on", "«yüdâsü»ye")), NOUN("زَحْمَةِ", "zahma", "majr", by="فِي", mudaf=True), NOUN("الْعِيدِ", "id", "mi", p="،"),
  KADHALIKA("وَكَذَلِكَ", pre=("wa",)), NOUN("الظَّلَمَةُ", "zalim", "mubtm", p="،"),
  VERB("يَطَؤُهُمُ", "watia", "u", g=["mithal-verbs", "mahmuz-verbs"], enc="هُمُ", encref=UNJUST, doer_after=True, cl=(" — وَالْجُمْلَةُ تَفْسِيرٌ لِمَا قَبْلَهَا لَا مَحَلَّ لَهَا مِنَ الْإِعْرَابِ", "; the clause explains the one before it and has no seat", "; cümle öncekini açıklar, i'râbdan mahalli yoktur")),
  NOUN("النَّاسُ", "nas", "fail"), NOUN("بِأَقْدَامِهِمْ", "qadam", "majr", pre=("bi",), enc="هِمْ", ref=PEOPLE, note=HG(hg("يَطَؤُهُمُ", "tread on them", "«yetauhüm»e"))),
  FI(hg("يَطَؤُهُمُ", "tread on them", "«yetauhüm»e")), NOUN("الْقِيَامَةِ", "qiyama", "majr", by="فِي", p=GAP)]),
 SEN(6, "Banners are spread at the feast; so will the banners of the godfearing be at the Rising.", "Bayramda sancaklar açılmıştır; kıyamette takvâ sahiplerinin sancakları da öyledir.",
 [NOUN("وَالْأَعْلَامُ", "alam-banner", "mubt", pre=("wa-isti",)), NOUN("مَنْشُورَةٌ", "manshur-spread", "khabar"), FI(hg("مَنْشُورَةٌ", "spread", "«menşûratün»e")), NOUN("الْعِيدِ", "id", "majr", by="فِي", p="،"),
  KADHALIKA(), NOUN("أَعْلَامُ", "alam-banner", "mubtm", mudaf=True), NOUN("الْمُتَّقِينَ", "muttaqi", "mi", sign="smp"), FI(KHM("حَالٍ مِنَ «الْأَعْلَامِ»", "ḥāl of «the banners»", "«a'lâm»ın hâline")), NOUN("الْقِيَامَةِ", "qiyama", "majr", by="فِي", p="،")]),
 SEN(7, "The horn is sounded; so is the servant's state told aloud, and it is said:", "Boru çalınır; kulun hâli de öylece ilân edilir ve denilir ki:",
 [NOUN("وَالْبُوقُ", "buq", "mubt", pre=("wa",)), VERB("يُضْرَبُ", "daraba", "pu", g=["naib-al-fail"], hid="هُوَ", ref=("الْبُوقِ", "the horn", "boru"), cl=KH_MUB_CL, p="،"),
  KADHALIKA(first=False), VERB("يُخْبَرُ", "akhbara", "pu", g=["naib-al-fail"], form="form-iv-verbs", note=("، وَنَائِبُ الْفَاعِلِ الْجَارُّ وَالْمَجْرُورُ بَعْدَهُ", "; its deputy doer is the phrase after it", "; nâib-i fâili sonrasındaki câr-mecrûrdur")),
  NOUN("بِحَالِ", "hal-state", "majr", pre=("bi",), mudaf=True, note=(" — وَالْجَارُّ وَالْمَجْرُورُ نَائِبُ فَاعِلٍ", "; the phrase is the deputy doer", "; câr-mecrûr nâib-i fâildir")), NOUN("الْعَبْدِ", "abd", "mi", p="،"),
  tok("فَيُقَالُ", "qala", "verb", ["naib-al-fail", "hollow-verbs"], "الْفَاءُ عَاطِفَةٌ، وَيُقَالُ فِعْلٌ مُضَارِعٌ مَبْنِيٌّ لِلْمَجْهُولِ مَرْفُوعٌ وَعَلَامَةُ رَفْعِهِ الضَّمَّةُ، وَنَائِبُ الْفَاعِلِ الْجُمْلَةُ الْمَحْكِيَّةُ بَعْدَهُ.",
      "The fa joins; yuqālu is a present verb in the passive, in raf' by the ḍamma; its deputy doer is what is said after it.", "Fâ atıf; «yukâlü» meçhul muzâri, damme ile merfû; nâib-i fâili sonrasında nakledilen sözdür.", punct=":", segments=[{"form": "فَ", "lex": "fa", "pos": "part"}, {"form": "يُقَالُ", "lex": "qala", "pos": "verb"}])]),
 SEN(8, "«People of the standing-place! So-and-so has been blessed with a blessedness after which there is no wretchedness;", "«Ey mahşer halkı! Filan öyle bir saadete ermiştir ki ondan sonra bedbahtlık yoktur;",
 [YA(), NOUN("أَهْلَ", "ahl", "munada", mudaf=True), NOUN("الْمَوْقِفِ", "mawqif", "mi", p="!"),
  INNA_P("إِنَّ", "inna"), NOUN("فُلَانًا", "fulan", "isminna"), QAD(), VERB("سَعِدَ", "saida", "m", hid="هُوَ", ref=MANN, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ «إِنَّ»", "; the clause is the predicate of إِنَّ, in the seat of raf'", "; cümle inne'nin haberi olarak mahallen merfû")),
  NOUN("سَعَادَةً", "saada", "mm"), LA_JINS(), ISM_LA("شَقَاوَةَ", "shaqawa"),
  NOUN("بَعْدَهَا", "bada", "zarf", enc="هَا", ref=("السَّعَادَةِ", "the blessedness", "saadet"), note=(" — مُتَعَلِّقٌ بِمَحْذُوفٍ خَبَرِ «لَا»، وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ نَعْتٌ لِـ«سَعَادَةً»", "; it hangs on the omitted predicate of لَا; the clause is an adjective of «blessedness», in the seat of nasb", "; «lâ»nın mahzûf haberine müteallik; cümle «seâdeten»in na'tı olarak mahallen mansûb"), p="،")]),
 SEN(9, "and so-and-so has been wretched with a wretchedness after which there is no blessedness.»", "filan da öyle bir bedbahtlığa düşmüştür ki ondan sonra saadet yoktur.»",
 [INNA_P("وَإِنَّ", "inna", pre=("wa",)), NOUN("فُلَانًا", "fulan", "isminna"), QAD(), VERB("شَقِيَ", "shaqiya", "m", g=["naqis-verbs"], hid="هُوَ", ref=MANN, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ «إِنَّ»", "; the clause is the predicate of إِنَّ, in the seat of raf'", "; cümle inne'nin haberi olarak mahallen merfû")),
  NOUN("شَقَاوَةً", "shaqawa", "mm"), LA_JINS(), ISM_LA("سَعَادَةَ", "saada"),
  NOUN("بَعْدَهَا", "bada", "zarf", enc="هَا", ref=("الشَّقَاوَةِ", "the wretchedness", "bedbahtlık"), note=(" — مُتَعَلِّقٌ بِمَحْذُوفٍ خَبَرِ «لَا»، وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ نَعْتٌ لِـ«شَقَاوَةً»", "; it hangs on the omitted predicate of لَا; the clause is an adjective of «wretchedness», in the seat of nasb", "; «lâ»nın mahzûf haberine müteallik; cümle «şekâveten»in na'tı olarak mahallen mansûb"), p=GAP)]),
]
NEW = {
 "mawta": NN("مَوْتَى", "م و ت", "the dead (plural of مَيِّت)", "ölüler (مَيِّت'in çoğulu)", level=3),
 "mardhul": NN("مَرْذُول", "ر ذ ل", "despised, held cheap", "hor görülen, değersiz sayılan", level=5),
 "zahma": NN("زَحْمَة", "ز ح م", "a crush, a press of people", "izdiham, kalabalık", level=4),
 "manshur-spread": NN("مَنْشُور", "ن ش ر", "spread out, unfurled", "açılmış, yayılmış", level=4),
 "buq": NN("بُوق", "ب و ق", "a horn, a trumpet", "boru, borazan", level=4),
 "dasa": NV("دَاسَ", "د و س", "I", "to tread on, to trample", "çiğnemek, basmak", level=4),
}
if "muttaqi" not in KNOWN379: NEW["muttaqi"] = NN("مُتَّقٍ", "و ق ي", "godfearing, one who guards himself (pl. مُتَّقُونَ)", "takvâ sahibi, sakınan (ç. مُتَّقُونَ)", level=3)
V_NEW = {"dasa": LIKE("qala", [("ق", "د"), ("ل", "س")], masdar="دَوْس", ismFail="دَائِس", ismMaful="مَدُوس", note="أَجْوَفُ وَاوِيٌّ مِنْ بَابِ نَصَرَ: دَاسَ الشَّيْءَ يَدُوسُهُ: وَطِئَهُ بِرِجْلِهِ.")}
GLOSS_HERE = {"alam-banner": ("a banner (pl. أَعْلَام)", "sancak, bayrak (ç. أَعْلَام)"), "intabaha": ("to wake up", "uyanmak"), "daraba": ("to strike; of a horn: to sound", "vurmak; boru için: çalmak"),
              "zalim": ("one who does wrong to others (pl. ظَلَمَة)", "zalim (ç. ظَلَمَة)")}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 4, TITLES[0],
    {"ar": "رَأَى الْعِيدَ فَذَكَرَ الْقِيَامَةَ", "en": "He saw the feast and thought of the Rising", "tr": "Bayramı gördü, kıyameti andı"},
    "sayd", ("ص ٤٨٠–٤٨١، الْفِقْرَاتُ ١٥٨٥ وَ١٥٨٦ وَ١٥٨٨ (صَفْحَتَا الشَّامِلَةِ ٧٨٨–٧٨٩)", "pp. 480–481, items 1585, 1586 and 1588 (Shamela pp. 788–789)", "s. 480–481, 1585, 1586 ve 1588. maddeler (Şâmile s. 788–789)"),
    ("مِنْ «رَأَيْتُ النَّاسَ يَوْمَ الْعِيدِ» إِلَى «لَا سَعَادَةَ بَعْدَهَا»، وَمَا تُرِكَ فِي أَثْنَائِهِ مُعَلَّمٌ عَلَيْهِ بِـ«[…]»", "from «رأيت الناس يوم العيد» to «لا سعادة بعدها»; the two places left out inside it are marked «[…]» in the text, so the shortened text is not the author's own sequence", "«رأيت الناس يوم العيد»den «لا سعادة بعدها»ye; içinden çıkarılan iki yer metinde «[…]» ile gösterildi: kısaltılmış metin müellifin kendi sıralaması değildir"),
    corrections=[], kept=[("مَرْكَبُهُ", "«ومركبة» of the print, read as the noun with its pronoun, beside «زينته»", "baskıdaki «ومركبة», «زينته» ile yan yana zamirli isim olarak okundu")],
    left=("تُرِكَ بَعْدَ «يَوْمَ الْقِيَامَةِ» مَا اسْتَشْهَدَ بِهِ مِنَ الْقُرْآنِ وَالْحَدِيثِ، وَبَعْدَ «فِي الْقِيَامَةِ» الْفِقْرَةُ ١٥٨٧ وَفِيهَا حَدِيثٌ وَآيَةٌ، وَبَعْدَ آخِرِ النَّصِّ الْفِقْرَةُ ١٥٨٩",
          "after «يوم القيامة» the author quotes the Qurʾān (Maryam) and a ḥadīth; after «بأقدامهم في القيامة» comes item 1587 with a ḥadīth and a verse; after the end, item 1589. None of these is given here",
          "«يوم القيامة»den sonra müellif Kur'an'dan (Meryem) ve bir hadisten nakil yapar; «بأقدامهم في القيامة»den sonra içinde hadis ve âyet bulunan 1587. madde gelir; sondan sonra 1589. madde vardır. Bunlar burada verilmedi"),
    hoca=[("the crier's words «إن فلانًا قد سعد سعادة …» echo a report about the weighing of deeds; the text gives them as what «is said», with no chain, and so does this package", "münâdînin «إن فلانًا قد سعد سعادة …» sözleri amellerin tartılması hakkındaki bir rivayete telmihtir; metin bunu senetsiz olarak «denilir» diye verir, bu paket de öyle"),
          ("the likeness is the author's own reflection and does not say how the Rising will be beyond what the texts say", "benzetme müellifin kendi tefekkürüdür; kıyamet hakkında nasların ötesinde bir haber değildir")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE, V_NEW=V_NEW)
