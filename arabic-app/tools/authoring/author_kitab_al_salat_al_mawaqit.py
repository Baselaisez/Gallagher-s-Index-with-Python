"""Author content/samples/kitab-al-salat-al-mawaqit — «أَوْقَاتُ الصَّلَاةِ», on the shelf «الْفِقْه» (v376-FQH, stage two).

RECEIVED TEXT, VERBATIM: al-Qudūrī (d. 428), al-Mukhtaṣar, ed. ʿUwayḍa, DKI 1997, pp. 23–24 (Shamela 124336, pp. 13–14): the times of the prayers,
and when each is best prayed. research/sources/kitab-al-salat-al-mawaqit-src.txt; vowels checked against al-Jawhara 1:41–43.
Run: python3 tools/authoring/author_kitab_al_salat_al_mawaqit.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from fiqh376_common import *

SLUG = "kitab-al-salat-al-mawaqit"
PR = ("الصَّلَاةِ", "the prayer", "namaz"); SHAF = ("الشَّفَقُ", "the evening glow", "şafak"); FJ = ("الْفَجْرُ", "the dawn", "fecir"); MN = ("«مَنْ»", "«one who»", "«men»")
TITLES = [{"ar": "الصُّبْحُ وَالظُّهْرُ", "en": "Dawn and Noon", "tr": "Sabah ve Öğle"}, {"ar": "مِنَ الْعَصْرِ إِلَى الْوِتْرِ", "en": "From Afternoon to Witr", "tr": "İkindiden Vitre"}, {"ar": "مَتَى يُسْتَحَبُّ؟", "en": "The Best Time for Each", "tr": "Hangi Vakit Müstehap?"}]
def FIRST(w, lex, pre="وَ", **kw):
    """«وَأَوَّلُ وَقْتِ X»"""
    return [NOUN(pre + "أَوَّلُ", "awwal", "mubt", pre=("wa-isti",) if pre else (), mudaf=True), NOUN("وَقْتِ", "waqt", "mi", mudaf=True), NOUN(w, lex, "mi", **kw)]
def LAST(p=None):
    """«وَآخِرُ وَقْتِهَا»"""
    return [NOUN("وَآخِرُ", "akhir", "mubt", pre=("wa",), mudaf=True), NOUN("وَقْتِهَا", "waqt", "mi", enc="هَا", ref=PR)]
def V_(full, lex, kind, **kw): return VERB(full, lex, kind, doer_after=True, **kw)
def SAR(full="صَارَ"):
    return X(full, "sara", "verb", ["kana-wa-akhawatuha", "hollow-verbs"], "فِعْلٌ مَاضٍ نَاقِصٌ مَبْنِيٌّ عَلَى الْفَتْحِ، وَاسْمُهُ «ظِلُّ»" + SHI[0] + ".", "A defective past verb, sister of kāna, «became»; its noun is «shadow»" + SHI[1] + ".", "Nâkıs mâzî («kâne»nin kardeşi, «oldu»); ismi «gölge»" + SHI[2] + ".")
def SHADOW(): return [SAR(), NOUN("ظِلُّ", "zill", "ismk", mudaf=True), NOUN("كُلِّ", "kull", "mi", mudaf=True), NOUN("شَيْءٍ", "shay", "mi")]
SHY = ("«شَيْءٍ»", "«thing»", "«şey»")
S1 = [
 SEN(1, "The first of the time of the morning prayer is when the second dawn rises: it is the whiteness that spreads across the horizon.", "Sabah namazı vaktinin başı ikinci fecrin doğduğu andır; bu, ufukta enine yayılan aydınlıktır.",
 [*FIRST("الصُّبْحِ", "subh", pre=""), IDHA_KH(), V_("طَلَعَ", "talaa", "m", cl=SHI), NOUN("الْفَجْرُ", "fajr", "fail"), NOUN("الثَّانِي", "thani", "naat", "raf", of=("الْفَجْرُ", "the dawn", "fecir"), sign="manq", p="،"), HUWA(FJ, pre=("wa-isti",)), NOUN("الْبَيَاضُ", "bayad", "khabar"), NOUN("الْمُعْتَرِضُ", "mutarid", "naat", "raf", of=("الْبَيَاضُ", "the whiteness", "aydınlık")), PREPT("فِي", "fi", HG("الْمُعْتَرِضُ", "spreading across", "muʿterid'e")), NOUN("الْأُفُقِ", "ufuq", "majr", by="فِي", p=".")]),
 SEN(2, "The last of its time is as long as the sun has not risen.", "Vaktinin sonu, güneş doğmadığı sürecedir.",
 [*LAST(), MA_WAQT(), LAM(), V_("تَطْلُعِ", "talaa", "ujk", cl=WQ_MA), NOUN("الشَّمْسُ", "shams", "fail", p=".")]),
 SEN(3, "The first of the time of the noon prayer is when the sun passes its height.", "Öğle vaktinin başı, güneşin tepeden meylettiği andır.",
 [*FIRST("الظُّهْرِ", "zuhr"), IDHA_KH(), V_("زَالَتِ", "zala-pass", "mk", g=["hollow-verbs"], cl=SHI), NOUN("الشَّمْسُ", "shams", "fail", p=".")]),
 SEN(4, "The last of its time, according to Abū Ḥanīfa, is when the shadow of everything becomes twice its length, apart from the shadow at noon.", "Vaktinin sonu, Ebû Hanîfe'ye göre, zeval gölgesi hariç her şeyin gölgesinin iki katı olduğu andır.",
 [*LAST(), Z("عِنْدَ", "inda", hang=HM("حَالٍ", "ḥāl", "hâle")), *ABU_HANIFA(), IDHA_KH(), *SHADOW(), NOUN("مِثْلَيْهِ", "mithl", "khk", sign="du", enc="هِ", ref=SHY, g=("al-muthanna",), note=("، خَبَرُ «صَارَ»", ", the predicate of «ṣāra»", ", «sâra»nın haberi"), p="،"), NOUN("سِوَى", "siwa", "mustathna", sign="maq", mudaf=True), NOUN("فَيْءِ", "fay-shade", "mi", mudaf=True), NOUN("الزَّوَالِ", "zawal", "mi", p=".")]),
 SEN(5, "Abū Yūsuf and Muḥammad said: when the shadow of everything becomes its own length.", "Ebû Yûsuf ve Muhammed dediler ki: her şeyin gölgesi bir katı olduğunda.",
 [VERB("وَقَالَ", "qala", "m", g=["hollow-verbs"], pre=("wa-isti",), doer_after=True), *ABU_YUSUF(), WA_MUHAMMAD("raf", ABY, p=":"), IDHA_KH((" لِمُبْتَدَإٍ مَحْذُوفٍ، أَيْ: آخِرُ وَقْتِهَا", " of an omitted mubtadaʾ, «the last of its time»", " (mübtedâsı mahzûf: «vaktinin sonu»)")), *SHADOW(), NOUN("مِثْلَهُ", "mithl", "khk", enc="هُ", ref=SHY, note=("، خَبَرُ «صَارَ»", ", the predicate of «ṣāra»", ", «sâra»nın haberi"), p=".")]),
]
S2 = [
 SEN(1, "The first of the time of the afternoon prayer is when the time of the noon prayer goes out, on either of the two views; the last of its time is as long as the sun has not set.", "İkindi vaktinin başı, her iki görüşe göre de öğle vaktinin çıktığı andır; sonu, güneş batmadığı sürecedir.",
 [*FIRST("الْعَصْرِ", "asr-prayer"), IDHA_KH(), V_("خَرَجَ", "kharaja", "m", cl=SHI), NOUN("وَقْتُ", "waqt", "fail", mudaf=True), NOUN("الظُّهْرِ", "zuhr", "mi"), PREPT("عَلَى", "ala", HG("خَرَجَ", "goes out", "harace'ye")), NOUN("الْقَوْلَيْنِ", "qawl", "majr", by="عَلَى", sign="du", g=("al-muthanna",), p="،"), *LAST(), MA_WAQT(), LAM(), V_("تَغْرُبِ", "gharaba-set", "ujk", cl=WQ_MA), NOUN("الشَّمْسُ", "shams", "fail", p=".")]),
 SEN(2, "The first of the time of the sunset prayer is when the sun sets; the last of its time is as long as the evening glow has not gone.", "Akşam vaktinin başı güneşin battığı andır; sonu, şafak kaybolmadığı sürecedir.",
 [*FIRST("الْمَغْرِبِ", "maghrib-prayer"), IDHA_KH(), V_("غَرَبَتِ", "gharaba-set", "mk", cl=SHI), NOUN("الشَّمْسُ", "shams", "fail", p="،"), *LAST(), MA_WAQT(), LAM(), V_("يَغِبِ", "ghaba", "ujk", g=["hollow-verbs"], cl=WQ_MA), NOUN("الشَّفَقُ", "shafaq", "fail", p=".")]),
 SEN(3, "The glow is the whiteness that is in the horizon after the redness, according to Abū Ḥanīfa.", "Şafak, Ebû Hanîfe'ye göre kızıllıktan sonra ufukta kalan aydınlıktır.",
 [HUWA(SHAF, pre=("wa-isti",)), NOUN("الْبَيَاضُ", "bayad", "khabar"), PART("الَّذِي", "alladhi", "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ نَعْتٌ لِـ«الْبَيَاضُ».", "«that», a relative noun, built, in the seat of raf' as the adjective of «the whiteness».", "«ki o»: ism-i mevsûl, mebnî, mahallen merfû, «el-beyâd»ın na'tı.", ["ism-mawsul", "naat-sifa"], pos="pron"), PREPT("فِي", "fi", HM("صِلَةِ الْمَوْصُولِ", "clause that completes «that»", "sıla cümlesine")), NOUN("الْأُفُقِ", "ufuq", "majr", by="فِي"), Z("بَعْدَ", "bada", hang=HM("صِلَةِ الْمَوْصُولِ", "clause that completes «that»", "sıla cümlesine")), NOUN("الْحُمْرَةِ", "humra", "mi"), Z("عِنْدَ", "inda", hang=HM("حَالٍ", "ḥāl", "hâle")), *ABU_HANIFA(p=".")]),
 SEN(4, "Abū Yūsuf and Muḥammad said: it is the redness.", "Ebû Yûsuf ve Muhammed dediler ki: o, kızıllıktır.",
 [VERB("وَقَالَ", "qala", "m", g=["hollow-verbs"], pre=("wa-isti",), doer_after=True), *ABU_YUSUF(), WA_MUHAMMAD("raf", ABY, p=":"), HUWA(SHAF, cl=MAQ), NOUN("الْحُمْرَةُ", "humra", "khabar", p=".")]),
 SEN(5, "The first of the time of the night prayer is when the glow is gone; the last of its time is as long as the dawn has not risen.", "Yatsı vaktinin başı şafağın kaybolduğu andır; sonu, fecir doğmadığı sürecedir.",
 [*FIRST("الْعِشَاءِ", "isha-evening"), IDHA_KH(), V_("غَابَ", "ghaba", "m", g=["hollow-verbs"], cl=SHI), NOUN("الشَّفَقُ", "shafaq", "fail", p="،"), *LAST(), MA_WAQT(), LAM(), V_("يَطْلُعِ", "talaa", "ujk", cl=WQ_MA), NOUN("الْفَجْرُ", "fajr", "fail", p=".")]),
 SEN(6, "The first of the time of the witr is after the night prayer; the last of its time is as long as the dawn has not risen.", "Vitir vaktinin başı yatsıdan sonradır; sonu, fecir doğmadığı sürecedir.",
 [*FIRST("الْوِتْرِ", "witr"), Z("بَعْدَ", "bada", hang=HM("خَبَرٍ", "khabar", "habere")), NOUN("الْعِشَاءِ", "isha-evening", "mi", p="،"), *LAST(), MA_WAQT(), LAM(), V_("يَطْلُعِ", "talaa", "ujk", cl=WQ_MA), NOUN("الْفَجْرُ", "fajr", "fail", p=".")]),
]
AS = ("الْإِسْفَارُ", "waiting for the light", "aydınlanmayı bekleme")
def A_(full, lex, **kw): return NOUN(full, lex, "atf", "raf", pre=("wa",), of=AS, **kw)
S3 = [
 SEN(1, "It is recommended to pray the dawn prayer when it has grown light, and the noon prayer when it has cooled in summer and early in winter;", "Sabahı ortalık aydınlanınca, öğleyi yazın serinlikte, kışın ise erken kılmak müstehaptır;",
 [VERB("وَيُسْتَحَبُّ", "istahabba", "pu", form="form-x-verbs", g=["doubled-verbs", "naib-al-fail"], pre=("wa-isti",), doer_after=True), NOUN("الْإِسْفَارُ", "isfar", "naib"), NOUN("بِالْفَجْرِ", "fajr", "majr", pre=("bi",), note=JN(HG("الْإِسْفَارُ", "waiting for the light", "isfâr'a"))), A_("وَالْإِبْرَادُ", "ibrad-cool"), NOUN("بِالظُّهْرِ", "zuhr", "majr", pre=("bi",), note=JN(HG("الْإِبْرَادُ", "waiting for the cool", "ibrâd'a"))), PREPT("فِي", "fi", HG("الْإِبْرَادُ", "waiting for the cool", "ibrâd'a")), NOUN("الصَّيْفِ", "sayf-summer", "majr", by="فِي"),
  A_("وَتَقْدِيمُهَا", "taqdim", enc="هَا", ref=("صَلَاةِ الظُّهْرِ", "the noon prayer", "öğle namazı")), PREPT("فِي", "fi", HG("تَقْدِيمُ", "bringing it forward", "takdîm'e")), NOUN("الشِّتَاءِ", "shita", "majr", by="فِي", p="،")]),
 SEN(2, "to delay the afternoon prayer as long as the sun has not changed, to hasten the sunset prayer, and to delay the night prayer to before a third of the night.", "ikindiyi güneş değişmediği sürece geciktirmek, akşamda acele etmek, yatsıyı da gecenin üçte birinden öncesine kadar geciktirmek de öyle.",
 [A_("وَتَأْخِيرُ", "takhir", mudaf=True), NOUN("الْعَصْرِ", "asr-prayer", "mi"), MA_ZARF((" — وَالْمَصْدَرُ الْمُؤَوَّلُ ظَرْفٌ مُتَعَلِّقٌ بِـ«تَأْخِيرُ»", "; the maṣdar it makes is an adverb of time and hangs on «delaying»", "; te'vîlî masdar zarftır, «te'hîr»e müteallik")), LAM(), V_("تَتَغَيَّرِ", "taghayyara", "ujk", form="form-v-verbs", cl=WQ_MA), NOUN("الشَّمْسُ", "shams", "fail", p="،"), A_("وَتَعْجِيلُ", "tajil-hasten", mudaf=True), NOUN("الْمَغْرِبِ", "maghrib-prayer", "mi", p="،"),
  A_("وَتَأْخِيرُ", "takhir", mudaf=True), NOUN("الْعِشَاءِ", "isha-evening", "mi"), PREPT("إِلَى", "ila", HG("تَأْخِيرُ", "delaying", "te'hîr'e")), MA_M(S_J("إِلَى")), Z("قَبْلَ", "qabla", hang=HM("صِلَةِ الْمَوْصُولِ", "clause that completes «what»", "sıla cümlesine")), NOUN("ثُلُثِ", "thuluth", "mi", mudaf=True), NOUN("اللَّيْلِ", "layl", "mi", p=".")]),
 SEN(3, "For the witr it is recommended, for one accustomed to praying at night, that he delay the witr to the end of the night.", "Vitirde, gece namazına alışkın olan kimsenin vitri gecenin sonuna bırakması müstehaptır.",
 [VERB("وَيُسْتَحَبُّ", "istahabba", "pu", form="form-x-verbs", g=["doubled-verbs", "naib-al-fail"], pre=("wa-isti",), note=("، وَنَائِبُ الْفَاعِلِ الْمَصْدَرُ الْمُؤَوَّلُ مِنْ «أَنْ يُؤَخِّرَ»", "; its deputy doer is the maṣdar clause «that he delay»", "; nâib-i fâili «en yuahhıra» te'vîlî masdarıdır")), PREPT("فِي", "fi", HG("يُسْتَحَبُّ", "is recommended", "yüstehabbü'ye")), NOUN("الْوِتْرِ", "witr", "majr", by="فِي"), PM("لِمَنْ", ("لِ", "مَنْ"), "li", HG("يُسْتَحَبُّ", "is recommended", "yüstehabbü'ye"), en="for one who", tr="kimse için ki"), VERB("يَأْلَفُ", "alifa", "u", g=["mahmuz-verbs"], hid="هُوَ", ref=MN, cl=SILA), NOUN("صَلَاةَ", "salat", "maful", mudaf=True), NOUN("اللَّيْلِ", "layl", "mi"),
  AN_M(), VERB("يُؤَخِّرَ", "akhkhara", "us", form="form-ii-verbs", g=["mahmuz-verbs"], hid="هُوَ", ref=MN, cl=MAS("نَائِبُ فَاعِلِ «يُسْتَحَبُّ»", "is the deputy doer of «is recommended»", "«yüstehabbü»nün nâib-i fâili")), NOUN("الْوِتْرَ", "witr", "maful"), PREPT("إِلَى", "ila", HG("يُؤَخِّرَ", "delay", "yuahhıra'ya")), NOUN("آخِرِ", "akhir", "majr", by="إِلَى", mudaf=True), NOUN("اللَّيْلِ", "layl", "mi", p=".")]),
 SEN(4, "If he is not sure of waking, he prays the witr before sleep.", "Uyanacağına güvenmezse vitri uyumadan önce kılar.",
 [IN(("fa",)), LAM(), VERB("يَثِقْ", "wathiqa", "uj", g=["mithal-verbs"], hid="هُوَ", ref=MN, cl=SHART_J), NOUN("بِالِانْتِبَاهِ", "intibah", "majr", pre=("bi",), note=JN(HG("يَثِقْ", "is sure", "yesık'e"))), VERB("أَوْتَرَ", "awtara", "m", form="form-iv-verbs", g=["mithal-verbs"], hid="هُوَ", ref=MN, cl=JAWAB), Z("قَبْلَ", "qabla", hang=HG("أَوْتَرَ", "prays the witr", "evtera'ya")), NOUN("النَّوْمِ", "nawm", "mi", p=".")]),
]
CHAPS = [S1, S2, S3]
NEW, V = new_of(CHAPS)
GLOSS_HERE = {**HERE_IMAMS,
 "subh": ("the morning; the dawn prayer", "sabah; sabah namazı"), "fajr": ("the dawn; the dawn prayer", "fecir, tan; sabah namazı"), "thani": ("second; the second dawn is the true one", "ikinci; ikinci fecir gerçek fecirdir"), "isha-evening": ("nightfall; the night prayer", "yatsı; yatsı namazı"), "ghaba": ("to disappear, to be gone (يَغِيبُ)", "kaybolmak (يَغِيبُ)"),
 "fay-shade": ("the shadow after noon; «fayʾ al-zawāl»: the shadow a thing has when the sun is at its height", "öğleden sonraki gölge; «fey'ü'z-zevâl»: güneş tepedeyken var olan gölge"), "zawal": ("the sun's passing its highest point", "zeval: güneşin tepe noktasını geçmesi"), "qawl": ("a view, a saying (fiqh)", "görüş, söz (fıkıh)"), "istahabba": ("(passive) to be recommended (fiqh)", "(meçhul) müstehap olmak (fıkıh)"),
 "taghayyara": ("to change (of the sun: when the eye can look at it)", "değişmek (güneş: göz ona bakabildiğinde)"), "mithl": ("the like; here: once its length", "benzer; burada: bir katı"), "intibah": ("waking up", "uyanma"), "alifa": ("to be used to", "alışmak"), "taqdim": ("bringing forward, doing early", "öne alma"), "takhir": ("delaying", "geciktirme"), "humra": ("redness", "kızıllık"), "bayad": ("whiteness", "beyazlık, aydınlık"),
}
MANIFEST = manifest_fiqh(SLUG, "quduri", 4, {"ar": "أَوْقَاتُ الصَّلَاةِ", "en": "The Times of Prayer", "tr": "Namaz Vakitleri"},
 {"en": "From al-Qudūrī's Mukhtaṣar: when each prayer begins and ends, told by sun, shadow and sky", "tr": "Kudûrî'nin Muhtasar'ından: her namaz ne zaman girer, ne zaman çıkar; güneş, gölge ve gökle"},
 ("كِتَابُ الصَّلَاةِ، ص ٢٣–٢٤", "Kitāb al-ṣalāt, pp. 23–24 (Shamela pp. 13–14)", "Kitâbü's-salât, s. 23–24 (Şâmile s. 13–14)"),
 ("مَوْضِعٌ وَاحِدٌ مُتَّصِلٌ، مِنْ «أَوَّلُ وَقْتِ الصُّبْحِ» إِلَى «قَبْلَ النَّوْمِ»", "one continuous span, from «The first of the time of the morning prayer» to «before sleep»", "tek ve kesintisiz bir parça: «Sabah namazı vaktinin başı»ndan «uyumadan önce»ye kadar"),
 fixes=[("لت تتطلع", "لَمْ تَطْلُعِ", "Jawhara 1:41"), ("فربت", "غَرَبَتِ", "Jawhara 1:42"), ("ف الأفق", "فِي الْأُفُقِ", "Jawhara 1:42")], witness=("jawhara",),
 hoca=[("«وقت الصبح» is this print's; al-Jawhara has «وقت الفجر»", "«وقت الصبح» bu baskınındır; Cevhere'de «وقت الفجر»dir"), ("«إذا» after «أول وقت …» is read as an adverb in the seat of the khabar, without a condition", "«أول وقت …»den sonraki «إذا», şart anlamı taşımayan, haber mahallinde zarf olarak okunmuştur")])
finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE=GLOSS_HERE, V_NEW=V, FIX=[("لت", "لم", 1), ("تتطلع", "تطلع", 1), ("فربت", "غربت", 1), ("ف", "في", 1)])
