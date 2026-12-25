"""Author content/samples/fiqh-la-arju-al-janna — «لَا أَرْجُو الْجَنَّةَ», on the shelf «الْفِقْه» (v376-FQH).

RECEIVED TEXT, VERBATIM: Zayn al-Dīn Ibn Nujaym (d. 970), al-Ashbāh wa-l-Naẓāʾir, Dār al-Kutub al-ʿIlmiyya 1999, p. 366 (Shamela 1666, p. 354), in the
seventh fann, the anecdotes and letters. The riddle whole: research/sources/fiqh-la-arju-al-janna-src.txt. The e-text is vowelled.
Run: python3 tools/authoring/author_fiqh_la_arju_al_janna.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from fiqh376_common import *

SLUG = "fiqh-la-arju-al-janna"
IM = ("الْإِمَامِ", "the Imam, Abū Ḥanīfa", "İmam, Ebû Hanîfe"); SP = ("«مَنْ»", "the one who said it", "«men», sözü söyleyen"); R = ("الرَّجُلِ", "this man", "bu adam"); Q = ("السَّائِلِ", "the one who asked", "soran")
TITLES = [{"ar": "لَا أَرْجُو الْجَنَّةَ", "en": "I Do Not Hope for Paradise", "tr": "Cenneti Ummuyorum"}]
KHD = ATFJ("يَرْجُو", "he hopes", "yercû")
ATQ = ATFJ("لَا أَرْجُو", "I do not hope", "lâ ercû")
def ALLAH_MF(p=None): return tok("اللَّهَ", "allah", "propn", ["maful-bihi"], "لَفْظُ الْجَلَالَةِ مَفْعُولٌ بِهِ مَنْصُوبٌ بِالْفَتْحَةِ.", "The name of God, the object, in nasb by the fatḥa.", "Lafza-i celâl, mef'ûlün bih, fetha ile mansûb.", punct=p)
def LA_ATF(): return PART("لَا", "la-atifa", "حَرْفُ عَطْفٍ يُثْبِتُ لِمَا قَبْلَهُ وَيَنْفِي عَمَّا بَعْدَهُ مَبْنِيٌّ عَلَى السُّكُونِ.", "لَا «not», here a conjunction: it affirms what came before and denies what follows.", "«Lâ» — burada atıf harfi: öncesini ispat, sonrasını nefyeder.", ["atf-nasaq"], pos="conj")
def ME(full, lex, kind, **kw): return VERB(full, lex, kind, hid="أَنَا", ref=SP, **kw)
def HE(full, lex, kind, **kw): return VERB(full, lex, kind, hid="هُوَ", ref=R, **kw)
def BILA(full, pre, h): return PART(full, "bila", ("الْبَاءُ حَرْفُ جَرٍّ، وَ«لَا» نَافِيَةٌ بِمَعْنَى «غَيْرِ» لَا تَمْنَعُ عَمَلَ الْجَارِّ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ " + h[0] + "."), "The ba is a jarr letter; «not», in the sense of «without», does not stop it governing; the phrase hangs on " + h[1] + ".", "Bâ cer harfi; «lâ» «-sız» anlamında nefy harfidir, cerre engel olmaz; câr-mecrûr " + h[2] + " müteallik.", ["huruf-jarr", "la-nafiya"], pre=pre, pos="prep")
HS = HG("أُصَلِّي", "I pray", "usallî'ye")
S1 = [
 SEN(1, "The Imam (Allah, exalted is He, have mercy on him) was asked about one who said:", "İmam'a (yüce Allah ona rahmet etsin) şöyle diyen biri soruldu:",
 [VERB("وَسُئِلَ", "saala", "p", g=["mahmuz-verbs", "naib-al-fail"], pre=("wa-isti",), doer_after=True), NOUN("الْإِمَامُ", "imam", "naib"),
  VERB("رَحِمَهُ", "rahima", "m", g=["jumla-mutarida"], enc="هُ", encref=IM, doer_after=True, cl=(" — وَالْجُمْلَةُ دُعَائِيَّةٌ مُعْتَرِضَةٌ لَا مَحَلَّ لَهَا", "; a supplication set in between, with no seat", "; araya giren dua cümlesi, mahalli yoktur")), ALLAH_FAIL(), TAALA(),
  PM("عَمَّنْ", ("عَ", "مَّنْ"), "an", HG("سُئِلَ", "was asked", "süile'ye"), en="about one who", tr="şunu diyen kimse hakkında"),
  VERB("قَالَ", "qala", "m", g=["hollow-verbs"], hid="هُوَ", ref=("«مَنْ»", "«one who»", "«men»"), cl=(SILA[0] + "، وَمَا بَعْدَهُ مَقُولُ الْقَوْلِ", SILA[1] + "; what follows is what is said", SILA[2] + "; sonrası mekūlü'l-kavl"), p=":")]),
 SEN(2, "I do not hope for Paradise, I do not fear the Fire, and I do not fear Allah, exalted is He;", "Cenneti ummuyorum, cehennemden korkmuyorum, yüce Allah'tan da korkmuyorum;",
 [LA(), ME("أَرْجُو", "raja", "uw", g=["naqis-verbs"], cl=MAQ), NOUN("الْجَنَّةَ", "janna", "maful", p="،"), LA(("wa",)), ME("أَخَافُ", "khafa", "u", g=["hollow-verbs"], cl=ATQ), NOUN("النَّارَ", "nar", "maful", p="،"),
  LA(("wa",)), ME("أَخَافُ", "khafa", "u", g=["hollow-verbs"], cl=ATQ), ALLAH_MF(), TAALA(p="،")]),
 SEN(3, "I eat carrion, and I pray with no reciting, no bowing and no prostrating;", "leş yerim; okumadan, rükûsuz ve secdesiz namaz kılarım;",
 [ME("وَآكُلُ", "akala", "u", g=["mahmuz-verbs"], pre=("wa",), cl=ATQ), NOUN("الْمَيْتَةَ", "mayta", "maful", p="،"), ME("وَأُصَلِّي", "salla", "uy", form="form-ii-verbs", g=["naqis-verbs"], pre=("wa",), cl=ATQ),
  BILA("بِلَا", (), HS), NOUN("قِرَاءَةٍ", "qiraa", "majr", by="بِلَا"), BILA("وَبِلَا", ("wa",), HS), NOUN("رُكُوعٍ", "ruku", "majr", by="بِلَا"), NOUN("وَسُجُودٍ", "sujud", "atf", "jarr", pre=("wa",), of=("رُكُوعٍ", "bowing", "rükû"), p="،")]),
 SEN(4, "I bear witness to what I have not seen, I hate the truth and I love the trial.", "görmediğim şeye şahitlik ederim, hakkı sevmem, fitneyi severim.",
 [ME("وَأَشْهَدُ", "shahida", "u", pre=("wa",), cl=ATQ), PM("بِمَا", ("بِ", "مَا"), "bi", HG("أَشْهَدُ", "bear witness", "eşhedü'ye"), w="ma", en="to what", tr="şeye ki"),
  LAM(), ME("أَرَهُ", "raa", "ujalif", g=["naqis-verbs", "mahmuz-verbs"], enc="هُ", encref=("«مَا»", "«what»", "«mâ»"), cl=SILA, p="،"),
  ME("وَأُبْغِضُ", "abghada", "u", form="form-iv-verbs", pre=("wa",), cl=ATQ), NOUN("الْحَقَّ", "haqq", "maful"), ME("وَأُحِبُّ", "ahabba", "u", form="form-iv-verbs", g=["doubled-verbs"], pre=("wa",), cl=ATQ), NOUN("الْفِتْنَةَ", "fitna", "maful", p=".")]),
 SEN(5, "His companions said: This man's case is a hard one.", "Öğrencileri dedi ki: Bu adamın işi zor.",
 [QALA_AFTER(pre=("fa",)), NOUN("أَصْحَابُهُ", "sahib", "fail", enc="هُ", ref=IM, g=("jam-taksir",), p=":"), NOUN("أَمْرُ", "amr", "mubt", mudaf=True), ISHARA_T("هٰذَا", "hadha", S_MI[0], S_MI[1], S_MI[2]), NOUN("الرَّجُلِ", "rajul", "badal", "jarr", of=("هٰذَا", "this", "hâzâ")), NOUN("مُشْكِلٌ", "mushkil", "khabar", p=".")]),
 SEN(6, "The Imam said: This man hopes for Allah, not for Paradise; he fears Allah, not the Fire;", "İmam dedi ki: Bu adam cenneti değil Allah'ı umar; cehennemden değil Allah'tan korkar;",
 [QALA_AFTER(pre=("fa",)), NOUN("الْإِمَامُ", "imam", "fail", p=":"), ISHARA_T("هٰذَا", "hadha", S_MB[0], S_MB[1], S_MB[2], g=("mubtada-khabar",)), NOUN("الرَّجُلُ", "rajul", "badal", "raf", of=("هٰذَا", "this", "hâzâ")),
  HE("يَرْجُو", "raja", "uw", g=["naqis-verbs"], cl=KH("«هٰذَا»", "«this»", "«hâzâ»nın")), ALLAH_MF(), LA_ATF(), NOUN("الْجَنَّةَ", "janna", "atf", "nasb", of=("لَفْظِ الْجَلَالَةِ", "«Allah»", "lafza-i celâl"), p="،"),
  HE("وَيَخَافُ", "khafa", "u", g=["hollow-verbs"], pre=("wa",), cl=KHD), ALLAH_MF(), LA_ATF(), NOUN("النَّارَ", "nar", "atf", "nasb", of=("لَفْظِ الْجَلَالَةِ", "«Allah»", "lafza-i celâl"), p="،")]),
 SEN(7, "he does not fear any wrong from Allah, exalted is He, in His punishing;", "yüce Allah'ın azabında bir zulüm olacağından korkmaz;",
 [LA(("wa",)), HE("يَخَافُ", "khafa", "u", g=["hollow-verbs"], cl=KHD), NOUN("الظُّلْمَ", "zulm", "maful"), PREPT("مِنَ", "min", HM("حَالٍ مِنَ «الظُّلْمِ»", "ḥāl of «wrong»", "«zulm»den hâle"), role=("، وَحُرِّكَتْ نُونُهُ بِالْفَتْحِ لِالْتِقَاءِ السَّاكِنَيْنِ", ", its nūn moved by fatḥa before the next sukūn", ", nûnu iki sâkin sebebiyle fethalı")), ALLAH_MI_J(), TAALA(),
  PREPT("فِي", "fi", HG("يَخَافُ", "fear", "yehâfu'ya")), NOUN("عَذَابِهِ", "adhab", "majr", by="فِي", enc="هِ", ref=("اللهِ", "Allah", "Allah"), p="،")]),
 SEN(8, "he eats fish and locusts; he prays over the bier;", "balık ve çekirge yer; cenaze namazı kılar;",
 [HE("وَيَأْكُلُ", "akala", "u", g=["mahmuz-verbs"], pre=("wa",), cl=KHD), NOUN("السَّمَكَ", "samak", "maful"), NOUN("وَالْجَرَادَ", "jarad", "atf", "nasb", pre=("wa",), of=("السَّمَكَ", "fish", "balık"), p="،"),
  HE("وَيُصَلِّي", "salla", "uy", form="form-ii-verbs", g=["naqis-verbs"], pre=("wa",), cl=KHD), PREPT("عَلَى", "ala", HG("يُصَلِّي", "prays", "yusallî'ye")), NOUN("الْجِنَازَةِ", "janaza", "majr", by="عَلَى", p="،")]),
 SEN(9, "he bears witness that Allah is one; he hates death, and it is a truth;", "Allah'ın birliğine şahitlik eder; ölümü sevmez, o ise haktır;",
 [HE("وَيَشْهَدُ", "shahida", "u", pre=("wa",), cl=KHD), NOUN("بِالتَّوْحِيدِ", "tawhid", "majr", pre=("bi",), note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«يَشْهَدُ»", "; the phrase hangs on «bears witness»", "; câr-mecrûr «yeşhedü»ye müteallik"), p="،"),
  HE("وَيُبْغِضُ", "abghada", "u", form="form-iv-verbs", pre=("wa",), cl=KHD), NOUN("الْمَوْتَ", "mawt", "maful"), HUWA(("الْمَوْتِ", "death", "ölüm"), pre=("wa-hal",), g=("al-hal-jumla-wa-rabituha",)), NOUN("حَقٌّ", "haqq", "khabar", p="،")]),
 SEN(10, "and he loves wealth and children, and they are a trial.", "malı ve evlâdı sever, onlar ise fitnedir.",
 [HE("وَيُحِبُّ", "ahabba", "u", form="form-iv-verbs", g=["doubled-verbs"], pre=("wa",), cl=KHD), NOUN("الْمَالَ", "mal", "maful"), NOUN("وَالْوَلَدَ", "walad", "atf", "nasb", pre=("wa",), of=("الْمَالَ", "wealth", "mal"), p="،"),
  HUWA(("الْمَالِ وَالْوَلَدِ", "wealth and children", "mal ile evlât"), pre=("wa-hal",), w="هُمَا", g=("al-hal-jumla-wa-rabituha",)), NOUN("فِتْنَةٌ", "fitna", "khabar", p=".")]),
 SEN(11, "Then the one who had asked stood up, kissed his head and said: I bear witness that you are a vessel of knowledge.", "Bunun üzerine soran kalktı, onun başını öptü ve dedi ki: Şahitlik ederim ki sen ilim için bir kapsın.",
 [VERB("فَقَامَ", "qama", "m", g=["hollow-verbs"], pre=("fa",), doer_after=True), NOUN("السَّائِلُ", "sail", "fail"), VERB("وَقَبَّلَ", "qabbala", "m", form="form-ii-verbs", hid="هُوَ", ref=Q, pre=("wa",)), NOUN("رَأْسَهُ", "ras", "maful", enc="هُ", ref=IM), QALA_HID(Q, pre=("wa",)),
  VERB("أَشْهَدُ", "shahida", "u", hid="أَنَا", ref=Q, cl=MAQ), ANNA("أَنَّكَ", enc="كَ", ref=IM), NOUN("لِلْعِلْمِ", "ilm", "majr", pre=("li",), note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِمَحْذُوفٍ حَالٍ مِنْ «وِعَاءٌ»", "; the phrase hangs on an omitted ḥāl of «vessel»", "; câr-mecrûr «viâün»den mahzûf hâle müteallik")), NOUN("وِعَاءٌ", "wia", "khinna-anna", p=".")]),
]
CHAPS = [S1]
NEW, V = new_of(CHAPS)
GLOSS_HERE = {
 "sujud": ("prostration (a maṣdar)", "secde (masdar)"),
 "imam": ("a leader, a master of the law; «the Imam» in Ḥanafī books is Abū Ḥanīfa", "önder, mezhep imamı; Hanefî kitaplarında «el-İmâm» Ebû Hanîfe'dir"),
 "salla": ("to pray, to perform the prayer (with ʿalā: over the dead)", "namaz kılmak (عَلَى ile: cenaze namazı)"),
 "qiraa": ("reciting the Qurʾān (in the prayer)", "(namazda) Kur'an okuma, kıraat"),
 "mushkil": ("difficult, hard to make out", "müşkil, anlaşılması zor"),
 "haqq": ("truth, what is sure to be", "hak, gerçek, kesin olan"),
 "sahib": ("a companion; an imam's pupil", "arkadaş; bir imamın öğrencisi"),
 "janaza": ("a bier, a funeral (jināza / janāza)", "cenaze, tabut (cinâze / cenâze)"),
}
MANIFEST = manifest_fiqh(SLUG, "ashbah", 3, {"ar": "لَا أَرْجُو الْجَنَّةَ", "en": "I Do Not Hope for Paradise", "tr": "Cenneti Ummuyorum"},
 {"en": "A man says eight things that sound like unbelief. Abū Ḥanīfa finds the good sense in each", "tr": "Bir adam küfür gibi duyulan sekiz söz söyler. Ebû Hanîfe her birinin doğru anlamını bulur"},
 ("الْفَنُّ السَّابِعُ فِي الْحِكَايَاتِ وَالْمُرَاسَلَاتِ، ص ٣٦٦", "the seventh fann, on the anecdotes and letters, p. 366 (Shamela p. 354)", "yedinci fen (hikâyeler ve mektuplaşmalar), s. 366 (Şâmile s. 354)"),
 ("مِنْ «وَسُئِلَ الْإِمَامُ» إِلَى «أَنَّكَ لِلْعِلْمِ وِعَاءٌ»، وَتُرِكَ «(انْتَهَى)»", "from «The Imam was asked» to «you are a vessel of knowledge»; the closing sign «(end)» is left out", "«İmam'a soruldu»dan «ilim için bir kapsın»a kadar; kapanış işareti «(intehâ)» alınmamıştır"),
 kind="story", printed=True,
 left=("مَا بَعْدَهُ مِنْ «آخِرِ الظَّهِيرِيَّةِ»: جَوَابُ مُحَمَّدِ بْنِ الْفَضْلِ أَنَّ قَوْلَ «لَا أَخَافُ النَّارَ وَلَا أَرْجُو الْجَنَّةَ» غَلَطٌ", "the next paragraph, from the end of al-Ẓahīriyya, where Muḥammad ibn al-Faḍl calls the plain saying «I do not fear the Fire nor hope for Paradise» a mistake", "hemen sonraki paragraf: Zahîriyye'nin sonundan, Muhammed b. el-Fazl'ın «cehennemden korkmam, cenneti ummam» sözünü hata saydığı cevap"),
 extra=("وَهُوَ لُغْزٌ يُحْمَلُ فِيهِ الْكَلَامُ عَلَى أَحْسَنِ مَعَانِيهِ، لَا كَلَامٌ يُقْتَدَى بِهِ. وَضَبَطَتِ النُّسْخَةُ «مِنْ اللَّهِ» وَ«أَنَّك» فَكُتِبَا «مِنَ اللَّهِ» وَ«أَنَّكَ». ",
  "It is a riddle in which words are given their best meaning, not a way of speaking to copy. The print's «مِنْ اللَّهِ» and «أَنَّك» are written «مِنَ اللَّهِ» and «أَنَّكَ». ",
  "Bu, sözün en güzel anlamına yorulduğu bir bilmecedir; taklit edilecek bir konuşma tarzı değildir. Baskıdaki «مِنْ اللَّهِ» ve «أَنَّك» burada «مِنَ اللَّهِ» ve «أَنَّكَ» yazılmıştır. "),
 hoca=[("whether the riddle should carry al-Faḍlī's answer beside it on the shelf", "bilmecenin yanında Fazlî'nin cevabının da verilip verilmeyeceği")])
finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE=GLOSS_HERE, V_NEW=V, CHANGED=[("مِنْ", "مِنَ")])
