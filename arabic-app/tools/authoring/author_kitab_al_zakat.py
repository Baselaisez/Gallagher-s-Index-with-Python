"""Author content/samples/kitab-al-zakat — «الزَّكَاةُ», on the shelf «الْفِقْه» (v376-FQH, stage two).

RECEIVED TEXT, VERBATIM: al-Qudūrī (d. 428), al-Mukhtaṣar, ed. ʿUwayḍa, DKI 1997, pp. 51 and 56 (Shamela 124336, pp. 41 and 46): zakāt and debt, zakāt and
intention, and the zakāt of silver. research/sources/kitab-al-zakat-src.txt; vowels checked against al-Jawhara 1:114–115 and 122.
Run: python3 tools/authoring/author_kitab_al_zakat.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from fiqh376_common import *

SLUG = "kitab-al-zakat"
MN = ("«مَنْ»", "«whoever»", "«men»"); ZK = ("الزَّكَاةِ", "the zakāt", "zekât"); DR = ("الدَّرَاهِمِ", "the dirhams", "dirhemler"); MA = ("«مَا»", "«whatever»", "«mâ»")
TITLES = [{"ar": "الزَّكَاةُ وَالدَّيْنُ", "en": "Zakat and Debt", "tr": "Zekât ve Borç"}, {"ar": "الزَّكَاةُ وَالنِّيَّةُ", "en": "Zakat and Intention", "tr": "Zekât ve Niyet"}, {"ar": "زَكَاةُ الْفِضَّةِ", "en": "The Zakat of Silver", "tr": "Gümüşün Zekâtı"}]
def DO(full, lex, kind, **kw): return VERB(full, lex, kind, hid="هُوَ", ref=MN, **kw)
S1 = [
 SEN(1, "Whoever has a debt that takes in all he owns owes no zakāt.", "Üzerinde, malını kuşatan bir borç bulunan kimseye zekât gerekmez.",
 [MAN_SH(("wa-isti",)), KANA("كَانَ", "m", after="دَيْنٌ", cl=SHART), PRON_J("عَلَيْهِ", "ala", "هِ", HM("خَبَرِ «كَانَ» مُقَدَّمٍ", "khabar of kāna, placed first", "«kâne»nin öne alınmış haberine"), ref=MN), NOUN("دَيْنٌ", "dayn", "ismk"), VERB("يُحِيطُ", "ahata", "u", form="form-iv-verbs", g=["hollow-verbs"], hid="هُوَ", ref=("الدَّيْنِ", "the debt", "borç"), cl=SIFA("دَيْنٌ", "debt", "deyn", "رَفْعٍ", "raf'", "merfû"), p="،"),
  LA_J(("fa-jaw",), JAWAB_F), ISM_LA("زَكَاةَ", "zakat"), PRON_J("عَلَيْهِ", "ala", "هِ", HM("خَبَرِ «لَا»", "khabar of lā", "«lâ»nın haberine"), ref=MN, p=".")]),
 SEN(2, "If what he owns is more than the debt, he gives zakāt on what is left over, when it reaches the niṣāb.", "Malı borcundan fazlaysa, artanın zekâtını, nisaba ulaştığında verir.",
 [IN(("wa",)), KANA("كَانَ", "m", after="مَالُهُ", cl=SHART), NOUN("مَالُهُ", "mal", "ismk", enc="هُ", ref=MN), NOUN("أَكْثَرَ", "akthar", "khk", dipt="wasf"), PREPT("مِنَ", "min", HG("أَكْثَرَ", "more", "eksera'ya")), NOUN("الدَّيْنِ", "dayn", "majr", by="مِنْ", p="،"), DO("زَكَّى", "zakka", "ma", form="form-ii-verbs", g=["naqis-verbs"], cl=JAWAB), NOUN("الْفَاضِلَ", "fadil", "maful"), IDHA(hang=True), VERB("بَلَغَ", "balagha", "m", hid="هُوَ", ref=("الْفَاضِلِ", "what is left over", "artan"), cl=SHI), NOUN("نِصَابًا", "nisab", "maful", p=".")]),
]
S2 = [
 SEN(1, "Paying the zakāt is valid only with an intention that goes with the paying, or goes with the setting apart of the amount that is due.", "Zekâtı ödemek ancak ödemeyle birlikte olan ya da vacip miktarı ayırmayla birlikte olan bir niyetle caizdir.",
 [LA(("wa-isti",)), VERB("يَجُوزُ", "jaaza", "u", g=["hollow-verbs"], doer_after=True), NOUN("أَدَاءُ", "adaa", "fail", mudaf=True), NOUN("الزَّكَاةِ", "zakat", "mi"), ILLA_H(), NOUN("بِنِيَّةٍ", "niyya", "majr", pre=("bi",), note=JN(HG("يَجُوزُ", "is valid", "yecûzü'ye"))), NOUN("مُقَارِنَةٍ", "muqarin", "naat", "jarr", of=("نِيَّةٍ", "intention", "niyet")), NOUN("لِلْأَدَاءِ", "adaa", "majr", pre=("li",), note=JN(HG("مُقَارِنَةٍ", "going with", "mukârine'ye"))),
  AW(), NOUN("مُقَارِنَةٍ", "muqarin", "atf", "jarr", of=("مُقَارِنَةٍ", "going with", "birlikte olan")), NOUN("لِعَزْلِ", "azl-apart", "majr", pre=("li",), mudaf=True, note=JN(HG("مُقَارِنَةٍ", "going with", "mukârine'ye"))), NOUN("مِقْدَارِ", "miqdar", "mi", mudaf=True), NOUN("الْوَاجِبِ", "wajib", "mi", p=".")]),
 SEN(2, "Whoever gives away all he owns in charity, without intending zakāt, is free of its obligation.", "Zekâta niyet etmeden malının tamamını sadaka olarak veren kimseden zekâtın farzı düşer.",
 [MAN_SH(("wa",)), DO("تَصَدَّقَ", "tasaddaqa", "m", form="form-v-verbs", cl=SHART), NOUN("بِجَمِيعِ", "jami", "majr", pre=("bi",), mudaf=True, note=JN(HG("تَصَدَّقَ", "gives in charity", "tesaddeka'ya"))), NOUN("مَالِهِ", "mal", "mi", enc="هِ", ref=MN), LAM(("wa",)), DO("يَنْوِ", "nawa", "ujy", g=["naqis-verbs"]), NOUN("الزَّكَاةَ", "zakat", "maful", p="،"), VERB("سَقَطَ", "saqata", "m", doer_after=True, cl=JAWAB), NOUN("فَرْضُهَا", "fard", "fail", enc="هَا", ref=ZK), PRON_J("عَنْهُ", "an", "هُ", HG("سَقَطَ", "falls", "sekata'ya"), ref=MN, p=".")]),
]
def TWOH(role): return NOUN("مِائَتَيْ", "mia", role, sign="du", mudaf=True, g=("al-muthanna", "asma-al-adad-fil-kafiya"))
S3 = [
 SEN(1, "There is no zakāt in what is under two hundred dirhams.", "İki yüz dirhemden az olanda zekât yoktur.",
 [LAYSA(after="صَدَقَةٌ"), PM("فِيمَا", ("فِي", "مَا"), "fi", HM("خَبَرِ «لَيْسَ» مُقَدَّمٍ", "khabar of laysa, placed first", "«leyse»nin öne alınmış haberine"), w="ma", en="in what", tr="şeyde ki"), Z("دُونَ", "duna", hang=HM("صِلَةِ الْمَوْصُولِ", "clause that completes «what»", "sıla cümlesine")), TWOH("mi"), NOUN("دِرْهَمٍ", "dirham", "mi"), NOUN("صَدَقَةٌ", "sadaqa", "ismk", note=("، وَهُوَ اسْمُ «لَيْسَ» مُؤَخَّرٌ", ", the delayed noun of laysa", ", «leyse»nin sona kalan ismi"), p=".")]),
 SEN(2, "When they are two hundred dirhams and a year has passed over them, five dirhams are due on them.", "İki yüz dirhem olup üzerinden bir yıl geçince, onda beş dirhem vardır.",
 [IDHA(("fa",)), KANA("كَانَتْ", "mt", hid="هِيَ", ref=DR, cl=SHI), TWOH("khk"), NOUN("دِرْهَمٍ", "dirham", "mi"), VERB("وَحَالَ", "hala", "m", g=["hollow-verbs"], pre=("wa",), doer_after=True), PRON_J("عَلَيْهَا", "ala", "هَا", HG("حَالَ", "has passed", "hâle'ye"), ref=DR), NOUN("الْحَوْلُ", "hawl-year", "fail", p="،"),
  PRON_J("فَفِيهَا", "fi", "هَا", KHM, ref=DR, pre=("fa-jaw",)), NOUN("خَمْسَةُ", "khamsa", "mubtm", mudaf=True, g=("asma-al-adad-fil-kafiya",)), NOUN("دَرَاهِمَ", "dirham", "mi", dipt="muntaha", g=("jam-taksir",), p=".")]),
 SEN(3, "Nothing is due on what is over, until it reaches forty dirhams: then there is one dirham on it.", "Fazlasında, kırk dirheme ulaşıncaya kadar bir şey yoktur; o zaman onda bir dirhem olur.",
 [LA_J(("wa",)), ISM_LA("شَيْءَ", "shay"), PREPT("فِي", "fi", HM("خَبَرِ «لَا»", "khabar of lā", "«lâ»nın haberine")), NOUN("الزِّيَادَةِ", "ziyada", "majr", by="فِي"), HATTA(HM("خَبَرِ «لَا»", "khabar of lā", "«lâ»nın haberine")), VERB("تَبْلُغَ", "balagha", "ush", hid="هِيَ", ref=("الزِّيَادَةِ", "what is over", "fazlası")), NOUN("أَرْبَعِينَ", "arbaun", "maful", sign="bn", g=("asma-al-adad-fil-kafiya",)), NOUN("دِرْهَمًا", "dirham", "tamyiz", p="،"),
  KANA("فَيَكُونُ", "u", after="دِرْهَمٌ", pre=("fa-isti",)), PRON_J("فِيهَا", "fi", "هَا", HM("خَبَرِ «يَكُونُ» مُقَدَّمٍ", "khabar of yakūn, placed first", "«yekûnü»nün öne alınmış haberine"), ref=("الزِّيَادَةِ", "what is over", "fazlası")), NOUN("دِرْهَمٌ", "dirham", "ismk", p=".")]),
 SEN(4, "Then in every forty dirhams there is one dirham.", "Sonra her kırk dirhemde bir dirhem vardır.",
 [THUMMA(), PREPT("فِي", "fi", KHM), NOUN("كُلِّ", "kull", "majr", by="فِي", mudaf=True), NOUN("أَرْبَعِينَ", "arbaun", "mi", sign="bn", g=("asma-al-adad-fil-kafiya",)), NOUN("دِرْهَمًا", "dirham", "tamyiz"), NOUN("دِرْهَمٌ", "dirham", "mubtm", p=".")]),
 SEN(5, "Abū Yūsuf and Muḥammad said: whatever is over two hundred, its zakāt is by its share.", "Ebû Yûsuf ve Muhammed dediler ki: iki yüzü aşan ne olursa, zekâtı kendi hesabına göredir.",
 [VERB("وَقَالَ", "qala", "m", g=["hollow-verbs"], pre=("wa-isti",), doer_after=True), *ABU_YUSUF(), WA_MUHAMMAD("raf", ABY, p=":"), MA_SH(), VERB("زَادَ", "zada", "m", g=["hollow-verbs"], hid="هُوَ", ref=MA, cl=SHART), PREPT("عَلَى", "ala", HG("زَادَ", "is over", "zâde'ye")), NOUN("الْمِائَتَيْنِ", "mia", "majr", by="عَلَى", sign="du", g=("al-muthanna",), p="،"),
  NOUN("فَزَكَاتُهُ", "zakat", "mubt", pre=("fa-jaw",), enc="هُ", ref=MA, note=JAWAB_F), NOUN("بِحِسَابِهِ", "hisab", "majr", pre=("bi",), enc="هِ", ref=MA, note=JN(HM("خَبَرٍ", "khabar", "habere")), p=".")]),
]
CHAPS = [S1, S2, S3]
NEW, V = new_of(CHAPS)
GLOSS_HERE = {**HERE_IMAMS,
 "zakat": ("zakāt: the share of one's wealth that is due to the poor each year (fiqh)", "zekât: her yıl malın fakirlere verilmesi gereken payı (fıkıh)"), "sadaqa": ("here the zakāt; lit. alms", "burada zekât; asl. sadaka"), "hala": ("(of a year) to pass over (يَحُولُ)", "(yıl) üzerinden geçmek (يَحُولُ)"), "ahata": ("to take in on every side, to equal all (one owns)", "her yandan kuşatmak, (malın) tamamını tutmak"), "fadil": ("what is left over (ism fāʿil of فَضَلَ)", "artan (فَضَلَ'nin ism-i fâili)"), "zakka": ("to give the zakāt of", "zekâtını vermek"),
 "dirham": ("dirham, a silver coin and weight (pl. دَرَاهِم)", "dirhem, gümüş para ve ağırlık (ç. دَرَاهِم)"), "adaa": ("paying, discharging a duty", "ödeme, eda"), "muqarin": ("going together with, at the same time", "birlikte, aynı anda olan"), "wajib": ("what is due (fiqh)", "vacip olan, verilmesi gereken (fıkıh)"), "fard": ("obligation: what cannot be left out (fiqh)", "farz: terk edilemeyen (fıkıh)"), "hisab": ("reckoning; bi-ḥisābih: in proportion", "hesap; bi-hisâbih: kendi oranında"), "ziyada": ("what is over, an increase", "fazlalık, artan"), "jaaza": ("to be valid, allowed (يَجُوزُ)", "caiz olmak, geçerli olmak (يَجُوزُ)"), "duna": ("under, less than", "-den az"), "niyya": ("intention", "niyet"), "zada": ("to be more, to go over (ʿalā)", "fazla olmak, aşmak (عَلَى ile)"), "mia": ("a hundred; dual: two hundred", "yüz; tesniyesi: iki yüz"),
}
MANIFEST = manifest_fiqh(SLUG, "quduri", 4, {"ar": "الزَّكَاةُ", "en": "Zakat: Debt, Intention, Silver", "tr": "Zekât: Borç, Niyet, Gümüş"},
 {"en": "From al-Qudūrī's Mukhtaṣar: what a debt does to zakāt, why the intention matters, and how silver is counted", "tr": "Kudûrî'nin Muhtasar'ından: borç zekâtı nasıl etkiler, niyet neden gerekir, gümüş nasıl hesaplanır"},
 ("كِتَابُ الزَّكَاةِ وَبَابُ زَكَاةِ الْفِضَّةِ، ص ٥١ وَ٥٦", "Kitāb al-zakāt and Bāb zakāt al-fiḍḍa, pp. 51 and 56 (Shamela pp. 41 and 46)", "Kitâbü'z-zekât ve Bâbü zekâti'l-fıdda, s. 51 ve 56 (Şâmile s. 41 ve 46)"),
 ("ثَلَاثَةُ مَوَاضِعَ: «وَمَنْ كَانَ عَلَيْهِ دَيْنٌ … نِصَابًا»، وَ«وَلَا يَجُوزُ أَدَاءُ الزَّكَاةِ … عَنْهُ»، وَ«لَيْسَ فِيمَا دُونَ … بِحِسَابِهِ»", "three spans: «Whoever has a debt … the niṣāb», «Paying the zakāt … its obligation», «There is no zakāt in what is under … by its share»", "üç parça: «Üzerinde borç bulunan … nisab», «Zekâtı ödemek … farzı düşer», «İki yüz dirhemden az … hesabına göredir»"),
 left=("مَنْ تَجِبُ عَلَيْهِ (وَفِيهِ ذِكْرُ الرِّقِّ)، وَمَا لَا زَكَاةَ فِيهِ، وَزَكَاةُ الْإِبِلِ وَالْبَقَرِ وَالْغَنَمِ، وَزَكَاةُ الذَّهَبِ", "on whom it is due (the passage speaks of slavery), what bears no zakāt, camels, cattle and sheep, and gold", "kime vacip olduğu (kölelikten söz eden yer), zekât düşmeyen şeyler, deve, sığır ve koyun, altın"),
 fixes=[("بينة", "بِنِيَّةٍ", "Jawhara 1:115")], witness=("jawhara",),
 hoca=[("«دين يحيط» stands without «بماله» in this print; al-Jawhara has «يحيط بماله», and the translation follows that sense", "bu baskıda «دين يحيط», «بماله» olmadan durur; Cevhere'de «يحيط بماله»dir ve tercüme bu anlamı izler"),
       ("«فيكون فيها» is read in raf' as a new statement, as al-Jawhara vowels it; nasb by conjunction to «تبلغ» is possible", "«فيكون فيها» Cevhere'nin harekesiyle yeni cümle olarak merfû okunmuştur; «تبلغ»ye atıfla nasb da mümkündür"),
       ("al-Jawhara vowels the second «مقارنة» with a fatḥa on the rāʾ; both are read here as the active participle", "Cevhere ikinci «مقارنة»yi râ'nın fethasıyla harekeler; burada ikisi de ism-i fâil okunmuştur")])
finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE=GLOSS_HERE, V_NEW=V, FIX=[("بينة", "بنية", 1)])
