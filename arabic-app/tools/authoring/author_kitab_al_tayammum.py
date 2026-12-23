"""Author content/samples/kitab-al-tayammum — «التَّيَمُّمُ», on the shelf «الْفِقْه» (v376-FQH, stage two).

RECEIVED TEXT, VERBATIM: al-Qudūrī (d. 428), al-Mukhtaṣar, ed. ʿUwayḍa, DKI 1997, pp. 15–16 (Shamela 124336, pp. 5–6): how tayammum is made, with
what, what breaks it and what is prayed with it. research/sources/kitab-al-tayammum-src.txt; vowels checked against al-Jawhara 1:21–24.
Run: python3 tools/authoring/author_kitab_al_tayammum.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from fiqh376_common import *

SLUG = "kitab-al-tayammum"
T = ("الْمُتَيَمِّمِ", "the one making tayammum", "teyemmüm eden"); MA = ("«مَا»", "«what»", "«mâ»"); MN = ("«مَنْ»", "«one who»", "«men»"); TY = ("التَّيَمُّمِ", "the tayammum", "teyemmüm"); SH = ("«شَيْءٍ»", "«thing»", "«şey»")
TITLES = [{"ar": "ضَرْبَتَانِ", "en": "Two Strokes on the Earth", "tr": "İki Vuruş"}, {"ar": "بِمَ يَجُوزُ؟", "en": "With What Is It Valid?", "tr": "Ne ile Yapılır?"}, {"ar": "إِذَا وُجِدَ الْمَاءُ", "en": "When Water Is Found", "tr": "Su Bulununca"}]
def DO(full, lex, kind, **kw): return VERB(full, lex, kind, hid="هُوَ", ref=kw.pop("ref", MN), **kw)
def T_(full, lex, **kw): return NOUN(full, lex, "atf", "jarr", pre=("wa",), of=("التُّرَابِ", "soil", "toprak"), **kw)
S1 = [
 SEN(1, "Tayammum is two strokes: with one he wipes his face, and with the other his arms up to the elbows.", "Teyemmüm iki vuruştur: biriyle yüzünü, diğeriyle dirseklere kadar kollarını mesheder.",
 [NOUN("وَالتَّيَمُّمُ", "tayammum", "mubt", pre=("wa-isti",)), NOUN("ضَرْبَتَانِ", "darba", "khabar", sign="du", g=("al-muthanna",), p=":"), DO("يَمْسَحُ", "masaha", "u", ref=T), NOUN("بِإِحْدَاهُمَا", "ihda", "majr", pre=("bi",), sign="maq", enc="هُمَا", ref=("الضَّرْبَتَيْنِ", "the two strokes", "iki vuruş"), note=JN(HG("يَمْسَحُ", "wipes", "yemsehu'ya"))), NOUN("وَجْهَهُ", "wajh", "maful", enc="هُ", ref=T, p="،"),
  NOUN("وَبِالْأُخْرَى", "ukhra", "majr", pre=("wa", "bi"), sign="maq", note=JN(HG("يَمْسَحُ", "wipes", "yemsehu'ya"))), NOUN("يَدَيْهِ", "yad", "atf", "nasb", of=("وَجْهَهُ", "his face", "yüzünü"), sign="du", enc="هِ", ref=T, g=("al-muthanna",)), PREPT("إِلَى", "ila", HG("يَمْسَحُ", "wipes", "yemsehu'ya")), NOUN("الْمِرْفَقَيْنِ", "marfiq", "majr", by="إِلَى", sign="du", g=("al-muthanna",), p=".")]),
 SEN(2, "Tayammum for major impurity and for minor impurity is the same.", "Cünüplük için de hades için de teyemmüm aynıdır.",
 [NOUN("وَالتَّيَمُّمُ", "tayammum", "mubt", pre=("wa-isti",)), PREPT("مِنَ", "min", HG("التَّيَمُّمُ", "the tayammum", "teyemmüme")), NOUN("الْجَنَابَةِ", "janaba", "majr", by="مِنْ"), NOUN("وَالْحَدَثِ", "hadath-impurity", "atf", "jarr", pre=("wa",), of=("الْجَنَابَةِ", "the major impurity", "cünüplük")), NOUN("سَوَاءٌ", "sawa", "khabar", p=".")]),
]
S2 = [
 SEN(1, "According to Abū Ḥanīfa and Muḥammad, tayammum is valid with everything that is of the kind of the earth,", "Ebû Hanîfe ve Muhammed'e göre teyemmüm, yer cinsinden olan her şeyle caizdir;",
 [VERB("وَيَجُوزُ", "jaaza", "u", g=["hollow-verbs"], pre=("wa-isti",), doer_after=True), NOUN("التَّيَمُّمُ", "tayammum", "fail"), Z("عِنْدَ", "inda", hang=HG("يَجُوزُ", "is valid", "yecûzü'ye")), *ABU_HANIFA(), WA_MUHAMMAD("jarr", ("أَبِي حَنِيفَةَ", "Abū Ḥanīfa", "Ebû Hanîfe")), NOUN("بِكُلِّ", "kull", "majr", pre=("bi",), mudaf=True, note=JN(HG("يَجُوزُ", "is valid", "yecûzü'ye"))), MA_M(S_MI),
  KANA("كَانَ", "m", hid="هُوَ", ref=MA, cl=SILA), PREPT("مِنْ", "min", HM("خَبَرِ «كَانَ»", "khabar of kāna", "«kâne»nin haberine")), NOUN("جِنْسِ", "jins", "majr", by="مِنْ", mudaf=True), NOUN("الْأَرْضِ", "ard", "mi", p="،")]),
 SEN(2, "such as soil, sand, stone, gypsum, quicklime, kohl and orpiment.", "toprak, kum, taş, alçı, kireç, sürme ve zırnık gibi.",
 [NOUN("كَالتُّرَابِ", "turab", "majr", pre=("ka",), note=JN(HM("خَبَرٍ لِمُبْتَدَإٍ مَحْذُوفٍ، أَيْ: وَذٰلِكَ", "khabar of an omitted mubtadaʾ: «that is»", "bir mübtedânın («o») haberine"))), T_("وَالرَّمْلِ", "raml"), T_("وَالْحَجَرِ", "hajar"), T_("وَالْجِصِّ", "jiss"), T_("وَالنُّورَةِ", "nura"), T_("وَالْكُحْلِ", "kuhl"), T_("وَالزِّرْنِيخِ", "zirnikh", p=".")]),
 SEN(3, "Abū Yūsuf, Allah have mercy on him, said: it is valid only with soil and sand.", "Ebû Yûsuf (Allah ona rahmet etsin) dedi ki: yalnız toprak ve kumla caizdir.",
 [VERB("وَقَالَ", "qala", "m", g=["hollow-verbs"], pre=("wa-isti",), doer_after=True), *ABU_YUSUF(), *RAHIMAHU(ABY, p=":"), LA(), DO("يَجُوزُ", "jaaza", "u", g=["hollow-verbs"], ref=TY, cl=MAQ), ILLA_H(), NOUN("بِالتُّرَابِ", "turab", "majr", pre=("bi",), note=JN(HG("يَجُوزُ", "is valid", "yecûzü'ye"))), T_("وَالرَّمْلِ", "raml"), NOUN("خَاصَّةً", "khassatan", "hal", p=".")]),
 SEN(4, "Intention is obligatory in tayammum, recommended in the ablution.", "Niyet teyemmümde farz, abdestte müstehaptır.",
 [NOUN("وَالنِّيَّةُ", "niyya", "mubt", pre=("wa-isti",)), NOUN("فَرْضٌ", "fard", "khabar"), PREPT("فِي", "fi", HG("فَرْضٌ", "obligatory", "farz'a")), NOUN("التَّيَمُّمِ", "tayammum", "majr", by="فِي", p="،"), NOUN("مُسْتَحَبَّةٌ", "mustahabb", "khabar", note=KH2), PREPT("فِي", "fi", HG("مُسْتَحَبَّةٌ", "recommended", "müstehabbe'ye")), NOUN("الْوُضُوءِ", "wudu", "majr", by="فِي", p=".")]),
]
S3 = [
 SEN(1, "Everything that breaks the ablution breaks tayammum.", "Abdesti bozan her şey teyemmümü de bozar.",
 [VERB("وَيَنْقُضُ", "naqada-hr", "u", pre=("wa-isti",), doer_after=True), NOUN("التَّيَمُّمَ", "tayammum", "maful", note=("، مُقَدَّمٌ عَلَى الْفَاعِلِ", ", placed before the doer", ", fâilden önce gelmiştir")), NOUN("كُلُّ", "kull", "fail", mudaf=True), NOUN("شَيْءٍ", "shay", "mi"), DO("يَنْقُضُ", "naqada-hr", "u", ref=SH, cl=SIFA("شَيْءٍ", "thing", "şey'in")), NOUN("الْوُضُوءَ", "wudu", "maful", p=".")]),
 SEN(2, "Seeing water breaks it too, when he is able to use it.", "Kullanabildiği takdirde suyu görmek de onu bozar.",
 [VERB("وَيَنْقُضُهُ", "naqada-hr", "u", pre=("wa",), enc="هُ", encref=TY, doer_after=True), NOUN("أَيْضًا", "aydan", "mm", note=("، لِفِعْلٍ مَحْذُوفٍ تَقْدِيرُهُ: آضَ", ", of an omitted verb «āḍa», returned", ", mahzûf «âda» fiilinin")), NOUN("رُؤْيَةُ", "ruya", "fail", mudaf=True), NOUN("الْمَاءِ", "ma-water", "mi"), IDHA(hang=True), DO("قَدَرَ", "qadara-able", "m", ref=T, cl=SHI), PREPT("عَلَى", "ala", HG("قَدَرَ", "is able", "kadera'ya")), NOUN("اسْتِعْمَالِهِ", "istimal", "majr", by="عَلَى", enc="هِ", ref=("الْمَاءِ", "the water", "su"), p=".")]),
 SEN(3, "Tayammum is valid only with clean earth.", "Teyemmüm ancak temiz toprakla caizdir.",
 [LA(("wa-isti",)), VERB("يَجُوزُ", "jaaza", "u", g=["hollow-verbs"], doer_after=True), NOUN("التَّيَمُّمُ", "tayammum", "fail"), ILLA_H(), NOUN("بِصَعِيدٍ", "said-earth", "majr", pre=("bi",), note=JN(HG("يَجُوزُ", "is valid", "yecûzü'ye"))), NOUN("طَاهِرٍ", "tahir", "naat", "jarr", of=("صَعِيدٍ", "earth", "saîd"), p=".")]),
 SEN(4, "It is recommended for one who does not find water, but hopes to find it at the end of the time, that he delay the prayer to the end of the time.", "Su bulamayan, fakat vaktin sonunda bulacağını uman kimsenin namazı vaktin sonuna bırakması müstehaptır.",
 [VERB("وَيُسْتَحَبُّ", "istahabba", "pu", form="form-x-verbs", g=["doubled-verbs", "naib-al-fail"], pre=("wa-isti",), note=("، وَنَائِبُ الْفَاعِلِ الْمَصْدَرُ الْمُؤَوَّلُ مِنْ «أَنْ يُؤَخِّرَ»", "; its deputy doer is the maṣdar clause «that he delay»", "; nâib-i fâili «en yuahhıra» te'vîlî masdarıdır")), PM("لِمَنْ", ("لِ", "مَنْ"), "li", HG("يُسْتَحَبُّ", "is recommended", "yüstehabbü'ye"), en="for one who", tr="kimse için ki"), LA(), DO("يَجِدُ", "wajada", "u", g=["mithal-verbs"], cl=SILA), NOUN("الْمَاءَ", "ma-water", "maful"),
  HUWA(MN, pre=("wa-hal",), cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ", "; the clause is a ḥāl, in the seat of nasb", "; cümle hâldir, mahallen mansûb")), DO("يَرْجُو", "raja", "uw", g=["naqis-verbs"], cl=KH("«هُوَ»", "«he»", "«hüve»nin")), AN_M(), DO("يَجِدَهُ", "wajada", "us", g=["mithal-verbs"], enc="هُ", encref=("الْمَاءِ", "the water", "su"), cl=MAS("مَفْعُولٌ بِهِ لِـ«يَرْجُو»", "is the object of «hopes»", "«yercû»nun mef'ûlü")), PREPT("فِي", "fi", HG("يَجِدَ", "find", "yecide'ye")), NOUN("آخِرِ", "akhir", "majr", by="فِي", mudaf=True), NOUN("الْوَقْتِ", "waqt", "mi"),
  AN_M(), DO("يُؤَخِّرَ", "akhkhara", "us", form="form-ii-verbs", g=["mahmuz-verbs"], cl=MAS("نَائِبُ فَاعِلِ «يُسْتَحَبُّ»", "is the deputy doer of «is recommended»", "«yüstehabbü»nün nâib-i fâili")), NOUN("الصَّلَاةَ", "salat", "maful"), PREPT("إِلَى", "ila", HG("يُؤَخِّرَ", "delay", "yuahhıra'ya")), NOUN("آخِرِ", "akhir", "majr", by="إِلَى", mudaf=True), NOUN("الْوَقْتِ", "waqt", "mi", p=".")]),
 SEN(5, "If he finds water, he makes the ablution with it and prays; if not, he makes tayammum.", "Su bulursa onunla abdest alıp kılar; bulamazsa teyemmüm eder.",
 [IN(("fa",)), DO("وَجَدَ", "wajada", "m", g=["mithal-verbs"], cl=SHART), NOUN("الْمَاءَ", "ma-water", "maful"), DO("تَوَضَّأَ", "tawaddaa", "m", form="form-v-verbs", g=["mahmuz-verbs"], cl=JAWAB), PRON_J("بِهِ", "bi", "هِ", HG("تَوَضَّأَ", "makes the ablution", "tevaddaa'ya"), ref=("الْمَاءِ", "the water", "su")), DO("وَصَلَّى", "salla", "ma", form="form-ii-verbs", g=["naqis-verbs"], pre=("wa",), p="،"), WA_ILLA(("يَجِدْهُ", "and if he does not find it", "bulamazsa")), DO("تَيَمَّمَ", "tayammama", "m", form="form-v-verbs", cl=JAWAB, p=".")]),
 SEN(6, "With his tayammum he prays whatever he wishes of obligatory and voluntary prayers.", "Teyemmümüyle dilediği kadar farz ve nafile namaz kılar.",
 [DO("وَيُصَلِّي", "salla", "uy", form="form-ii-verbs", g=["naqis-verbs"], pre=("wa-isti",), ref=T), NOUN("بِتَيَمُّمِهِ", "tayammum", "majr", pre=("bi",), enc="هِ", ref=T, note=JN(HG("يُصَلِّي", "prays", "yusallî'ye"))), MA_M(S_MF), DO("شَاءَ", "shaa", "m", g=["hollow-verbs", "mahmuz-verbs"], ref=T, cl=SILA), PREPT("مِنَ", "min", HM("حَالٍ مِنْ «مَا»", "ḥāl of «what»", "«mâ»dan hâle")), NOUN("الْفَرَائِضِ", "farida", "majr", by="مِنْ", g=("jam-taksir",)), NOUN("وَالنَّوَافِلِ", "nafila", "atf", "jarr", pre=("wa",), of=("الْفَرَائِضِ", "the obligatory prayers", "farzlar"), g=("jam-taksir",), p=".")]),
]
CHAPS = [S1, S2, S3]
NEW, V = new_of(CHAPS)
GLOSS_HERE = {**HERE_IMAMS,
 "darba": ("a stroke, a strike (here of the palms on the earth)", "vuruş (burada avuçları toprağa vurma)"), "fard": ("obligatory: it cannot be left out (fiqh)", "farz: terk edilemeyen (fıkıh)"), "naqada-hr": ("to break, to undo (here the ablution)", "bozmak (burada abdesti)"), "istahabba": ("(passive) to be recommended (fiqh)", "(meçhul) müstehap olmak (fıkıh)"),
 "jaaza": ("to be valid, allowed (يَجُوزُ)", "caiz olmak, geçerli olmak (يَجُوزُ)"), "wudu": ("the ablution before prayer", "abdest"), "niyya": ("intention", "niyet"), "farida": ("an obligatory prayer (pl. فَرَائِض)", "farz namaz (ç. فَرَائِض)"), "nafila": ("a voluntary prayer (pl. نَوَافِل)", "nafile namaz (ç. نَوَافِل)"), "jins": ("kind, genus", "cins, tür"), "yad": ("hand; here the arm to the elbow", "el; burada dirseğe kadar kol"), "aydan": ("also, too", "de, da; ayrıca"),
}
MANIFEST = manifest_fiqh(SLUG, "quduri", 4, {"ar": "التَّيَمُّمُ", "en": "Tayammum: Clean Earth for Water", "tr": "Teyemmüm"},
 {"en": "From al-Qudūrī's Mukhtaṣar: how it is made, with what, what breaks it, and what is prayed with it", "tr": "Kudûrî'nin Muhtasar'ından: nasıl ve ne ile yapılır, onu ne bozar, onunla ne kılınır"},
 ("بَابُ التَّيَمُّمِ، ص ١٥–١٦", "Bāb al-tayammum, pp. 15–16 (Shamela pp. 5–6)", "Bâbü't-teyemmüm, s. 15–16 (Şâmile s. 5–6)"),
 ("مَوْضِعٌ وَاحِدٌ مُتَّصِلٌ، مِنْ «وَالتَّيَمُّمُ ضَرْبَتَانِ» إِلَى «وَالنَّوَافِلِ»", "one continuous span, from «Tayammum is two strokes» to «voluntary prayers»", "tek ve kesintisiz bir parça: «Teyemmüm iki vuruştur»dan «nafileler»e kadar"),
 left=("مَنْ يَتَيَمَّمُ قَبْلَهُ، وَالتَّيَمُّمُ لِلْجِنَازَةِ وَالْعِيدِ وَالْجُمُعَةِ بَعْدَهُ", "who may make tayammum before it, and tayammum for the funeral, the feast and the Friday prayer after it", "öncesinde kimin teyemmüm edeceği; sonrasında cenaze, bayram ve cuma için teyemmüm"),
 witness=("jawhara",),
 hoca=[("«لمن لا يجد الماء» is this print's; al-Jawhara has «لمن لم يجد»; and it has «ذراعيه» where this print has «يديه»", "«لمن لا يجد الماء» bu baskınındır; Cevhere'de «لمن لم يجد»dir; bu baskının «يديه» dediği yerde Cevhere «ذراعيه» der")])
finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE=GLOSS_HERE, LEMMA_HERE={"marfiq": "مِرْفَق", "farida": "فَرِيضَة", "nafila": "نَافِلَة"}, V_NEW=V)
