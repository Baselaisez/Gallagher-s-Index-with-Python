"""Author content/samples/hayat-ibn-rawaha-yajlis — «اجْلِسُوا», on the shelf «الْأَخْبَار وَالتَّرَاجِم» (v373-SRC).

RECEIVED TEXT, VERBATIM: al-Kāndhlawī, Ḥayāt al-Ṣaḥāba (ed. Bashshār ʿAwwād Maʿrūf, al-Risāla 1999; Shamela 8528), vol. 3 pp. 66–67, bāb 9
«باب الخروج عن الشهوات النفسانية»: ONE paragraph, the compiler's «وأخرج ابن عساكر عن عبد الرحمن بن أبي ليلى أن عبد الله بن رواحة …» to his source
line «… بسند الصحيح، كما في الإصابة.» Imported verbatim in v371-H: research/sources/hayat-ibn-rawaha-yajlis-src.txt. The e-text's vowels are
kept (hayat373_common.finish proves it and lists the vowels we add).
Run: python3 tools/authoring/author_hayat_ibn_rawaha_yajlis.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from hayat373_common import *

SLUG = "hayat-ibn-rawaha-yajlis"
IR = ("عَبْدِ اللهِ بْنِ رَوَاحَةَ", "ʿAbd Allāh ibn Rawāḥa", "Abdullah b. Revâha")
NB = ("النَّبِيِّ", "the Prophet", "Peygamber")
KH = (" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ الْمُبْتَدَإِ، وَجُمْلَةُ «وَهُوَ …» فِي مَحَلِّ نَصْبٍ حَالٌ", "; the clause is the predicate, and «while he …» a ḥāl", "; cümle haber, «ve hüve …» cümlesi hâl")
TITLES = [{"ar": "اجْلِسُوا", "en": "Sit Down", "tr": "Oturun"}]
S1 = [
 SEN(1, "Ibn ʿAsākir reported from ʿAbd al-Raḥmān ibn Abī Laylā that ʿAbd Allāh ibn Rawāḥa (may Allah be pleased with him) came to the Prophet (peace and blessings be upon him) one day while he was giving the sermon;",
     "İbn Asâkir, Abdurrahman b. Ebû Leylâ'dan şunu rivayet etti: Abdullah b. Revâha (Allah ondan razı olsun) bir gün Peygamber (sallallâhu aleyhi ve sellem) hutbe okurken ona geldi;",
 [AKHRAJA(),
  NOUN("ابْنُ", "ibn", "fail", mudaf=True),
  NAME("عَسَاكِرَ", "asakir", "mi", dipt="muntaha"),
  AN(hang=H("بِـ«أَخْرَجَ»", "«reported»", "«ahrace»ye")),
  NOUN("عَبْدِ", "abd", "majr", by="عَنْ", mudaf=True),
  NAME("الرَّحْمٰنِ", "rahman", "mi"),
  BN("jarr", ("عَبْدِ الرَّحْمٰنِ", "ʿAbd al-Raḥmān", "Abdurrahman")),
  NOUN("أَبِي", "ab", "mi", sign="5", mudaf=True),
  NAME("لَيْلَى", "layla-alam", "mi", sign="maq", dipt="alif"),
  PART("أَنَّ", "anna", "حَرْفُ تَوْكِيدٍ وَنَصْبٍ مَبْنِيٌّ عَلَى الْفَتْحِ — وَ«أَنَّ» وَمَا بَعْدَهَا فِي تَأْوِيلِ مَصْدَرٍ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«أَخْرَجَ» (أَخْرَجَ خَبَرَ أَنَّهُ أَتَى …).",
       "أَنَّ «that», a particle of emphasis — with what follows it makes a maṣdar, the object of «reported» (he reported that he came …).", "«Enne» te'kîd ve nasb harfi — sonrasıyla masdar te'vîlinde, «ahrace»nin mef'ûlü.",
       ["inna-wa-akhawatuha", "mawadi-fath-anna"]),
  NOUN("عَبْدَ", "abd", "isminna", mudaf=True),
  ALLAH_MI(),
  BN("nasb", ("عَبْدَ اللهِ", "ʿAbd Allāh", "Abdullah")),
  NAME("رَوَاحَةَ", "rawaha", "mi", dipt="tanith"),
  *RADI("هُ"),
  VERB("أَتَى", "ata", "ma", g=["naqis-verbs", "mahmuz-verbs"], hid="هُوَ", ref=IR, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ «أَنَّ»", "; the clause is the predicate of anna", "; cümle «enne»nin haberi")),
  NOUN("النَّبِيَّ", "nabi", "maful"),
  *SALLA(),
  NOUN("ذَاتَ", "dhat", "zarf", mudaf=True, note=(" — نَائِبٌ عَنْ ظَرْفِ الزَّمَانِ لِإِضَافَتِهِ إِلَيْهِ، مُتَعَلِّقٌ بِـ«أَتَى»", " — standing for the adverb of time it is annexed to; it hangs on «came»", " — muzâf olduğu zaman zarfının yerini tutar; «etâ»ya müteallik")),
  NOUN("يَوْمٍ", "yawm", "mi"),
  PART("وَهُوَ", "huwa", "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ، يَعُودُ عَلَى النَّبِيِّ.", "«he» (the Prophet), a detached pronoun, built, in the seat of raf' as the mubtadaʾ.",
       "«hüve» (Peygamber) munfasıl zamir, mebnî, mahallen merfû mübtedâ.", ["al-hal-jumla-wa-rabituha", "al-mabni-wal-mudmar"], pre=("wa-hal",), pos="pron"),
  VERB("يَخْطُبُ", "khataba-sermon", "u", hid="هُوَ", ref=NB, cl=KH, p="،")]),
 SEN(2, "and he heard him saying: «Sit down!», so he sat down where he was, outside the mosque, until the Prophet (peace and blessings be upon him) finished his sermon;",
     "onun «Oturun!» dediğini işitti ve Peygamber (sallallâhu aleyhi ve sellem) hutbesini bitirinceye kadar mescidin dışında olduğu yere oturdu;",
 [VERB("فَسَمِعَهُ", "samia", "m", enc="هُ", encref=NB, hid="هُوَ", ref=IR, pre=("fa",)),
  PART("وَهُوَ", "huwa", "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ، يَعُودُ عَلَى النَّبِيِّ.", "«he» (the Prophet), a detached pronoun, built, in the seat of raf' as the mubtadaʾ.",
       "«hüve» (Peygamber) munfasıl zamir, mebnî, mahallen merfû mübtedâ.", ["al-hal-jumla-wa-rabituha", "al-mabni-wal-mudmar"], pre=("wa-hal",), pos="pron"),
  VERB("يَقُولُ", "qala", "u", g=["hollow-verbs"], hid="هُوَ", ref=NB, cl=KH, p=":"),
  VERB("اجْلِسُوا", "jalasa", "amrw", g=["imperative-amr", "al-iqtibas-wal-tadmin"], cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ مَقُولُ الْقَوْلِ", "; the clause is what is said", "; cümle mekūlü'l-kavl")),
  VERB("فَجَلَسَ", "jalasa", "m", hid="هُوَ", ref=IR, pre=("fa",)),
  NOUN("مَكَانَهُ", "makan", "zarf", enc="هُ", ref=IR, note=(" — ظَرْفُ مَكَانٍ مُتَعَلِّقٌ بِـ«جَلَسَ»", " — an adverb of place; it hangs on «sat»", " — mekân zarfı; «celese»ye müteallik")),
  NOUN("خَارِجًا", "kharij", "hal", note=(" — مِنْ فَاعِلِ «جَلَسَ»", " — of the doer of «sat»", " — «celese»nin fâilinden")),
  AN("عَنِ", hang=H("بِـ«خَارِجًا»", "«outside»", "«hâricen»e")),
  NOUN("الْمَسْجِدِ", "masjid", "majr", by="عَنْ"),
  PART("حَتَّى", "hatta", "حَرْفُ غَايَةٍ وَابْتِدَاءٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "حَتَّى «until», a particle of the limit opening a clause.", "«Hattâ» — gâye ve ibtidâ harfi.", ["ila-hatta-fi-wal-ba-fil-kafiya"]),
  VERB("فَرَغَ", "faragha", "m", doer_after=True, cl=(" — وَالْجُمْلَةُ بَعْدَ «حَتَّى» ابْتِدَائِيَّةٌ لَا مَحَلَّ لَهَا", "; the clause after ḥattā opens anew and has no seat", "; «hattâ»dan sonraki cümle ibtidâiyye, mahalli yoktur")),
  NOUN("النَّبِيُّ", "nabi", "fail"),
  *SALLA(),
  PREPT("مِنْ", "min", H("بِـ«فَرَغَ»", "«finished»", "«ferağa»ya")),
  NOUN("خُطْبَتِهِ", "khutba", "majr", by="مِنْ", enc="هِ", ref=NB, p="،")]),
 SEN(3, "and that reached the Prophet (peace and blessings be upon him), and he said to him: «May Allah increase you in eagerness to obey Allah and to obey His Messenger.»",
     "bu, Peygamber'e (sallallâhu aleyhi ve sellem) ulaştı; ona: «Allah, Allah'a ve Resûlüne itaat hususundaki hırsını artırsın» dedi.",
 [VERB("فَبَلَغَ", "balagha", "m", doer_after=True, pre=("fa",)),
  ISHARA_T("ذٰلِكَ", "dhalika", "فِي مَحَلِّ رَفْعٍ فَاعِلٌ، وَاللَّامُ لِلْبُعْدِ، وَالْكَافُ لِلْخِطَابِ", "in the seat of raf' as the doer", "mahallen merfû fâil", built="الْفَتْحِ", g=["fail"]),
  NOUN("النَّبِيَّ", "nabi", "maful"),
  *SALLA(),
  QALA_HID(NB, p=None, pre=("fa",)),
  PRON_J("لَهُ", "li", "هُ", H("بِـ«قَالَ»", "«said»", "«kâle»ye"), ref=IR, p=":"),
  VERB("زَادَكَ", "zada", "m", g=["hollow-verbs", "mafulayn"], enc="كَ", encref=IR, doer_after=True,
       cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ مَقُولُ الْقَوْلِ، وَهِيَ دُعَاءٌ فِي صُورَةِ الْإِخْبَارِ", "; the clause is what is said — a prayer in the form of a statement", "; cümle mekūlü'l-kavl — haber sûretinde duâ")),
  ALLAH_FAIL(),
  NOUN("حِرْصًا", "hirs", "maful2"),
  PREPT("عَلَى", "ala", H("بِـ«حِرْصًا»", "«eagerness»", "«hırsan»a")),
  NOUN("طَوَاعِيَةِ", "tawaiya", "majr", by="عَلَى", mudaf=True),
  ALLAH_MI(),
  NOUN("وَطَوَاعِيَةِ", "tawaiya", "atf", "jarr", mudaf=True, pre=("wa",), of=("طَوَاعِيَةِ", "obedience", "itaat")),
  NOUN("رَسُولِهِ", "rasul", "mi", enc="هِ", ref=("اللهِ", "Allah", "Allah"), p=".")]),
 SEN(4, "So it is in the Kanz.", "Kenz'de böyledir.",
 KADHA_FI("الْكَنْزِ", "kanz", "al-Muttaqī al-Hindī's «Kanz al-ʿummāl»", "el-Müttakî el-Hindî'nin «Kenzü'l-ummâl»i")),
 SEN(5, "Al-Bayhaqī also reported the like of it from ʿAbd al-Raḥmān, with a sound chain, as it is in the Iṣāba.", "Beyhakî de benzerini Abdurrahman'dan sahih bir senetle rivayet etti; «el-İsâbe»de olduğu gibi.",
 [VERB("وَأَخْرَجَهُ", "akhraja", "m", form="form-iv-verbs", enc="هُ", encref=("الْخَبَرِ", "the report", "haber"), doer_after=True, pre=("wa-isti",)),
  NAME("الْبَيْهَقِيُّ", "bayhaqi", "fail"),
  NOUN("أَيْضًا", "aydan", "mm", note=(" — لِفِعْلٍ مَحْذُوفٍ، وَالْمَعْنَى: كَذٰلِكَ", " — of a dropped verb: «likewise»", " — mahzûf fiilin; anlamı: «böylece»")),
  NOUN("نَحْوَهُ", "nahw", "hal", enc="هُ", ref=("الْخَبَرِ", "the report", "haber"), note=(" — وَالنَّحْوُ هُنَا: الْمِثْلُ", " — naḥw here means «the like»", " — «nahv» burada: benzeri")),
  AN(hang=H("بِـ«أَخْرَجَهُ»", "«reported it»", "«ahracehû»ya")),
  NOUN("عَبْدِ", "abd", "majr", by="عَنْ", mudaf=True),
  NAME("الرَّحْمٰنِ", "rahman", "mi"),
  NOUN("بِسَنَدِ", "sanad", "majr", pre=("bi",), mudaf=True, note=(" — وَأُضِيفَ الْمَوْصُوفُ إِلَى صِفَتِهِ (أَيْ: بِسَنَدٍ صَحِيحٍ)، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«أَخْرَجَهُ»",
       " — the noun annexed to its own adjective (that is, «with a sound chain»); the phrase hangs on «reported it»", " — mevsûf sıfatına muzâf (yani «sahih bir senetle»); câr-mecrûr «ahracehû»ya müteallik")),
  NOUN("الصَّحِيحِ", "sahih", "mi", p="،"),
  PART("كَمَا", "kama", "الْكَافُ حَرْفُ جَرٍّ وَتَشْبِيهٍ، وَمَا اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ بِالْكَافِ — وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِمَحْذُوفٍ حَالٍ.",
       "The kaf, a jarr letter of likeness, with مَا «what», a relative in the seat of jarr: «as (it is) in …» — the phrase stands for an omitted ḥāl.",
       "Kâf teşbih ve cer harfi; «mâ» ism-i mevsûl, mahallen mecrûr: «… olduğu gibi» — câr-mecrûr mahzûf hâle müteallik.", ["huruf-jarr", "ism-mawsul"]),
  PREPT("فِي", "fi", H("بِمَحْذُوفٍ صِلَةٍ لِـ«مَا» (أَيْ: كَالَّذِي هُوَ فِي …)", "an omitted ṣila of «mā» (like what is in …)", "«mâ»nın mahzûf sılasına")),
  NAME("الْإِصَابَةِ", "isaba-book", "majr", by="فِي", note=(" — أَيْ: «الْإِصَابَةُ فِي تَمْيِيزِ الصَّحَابَةِ» لِابْنِ حَجَرٍ", " — that is, Ibn Ḥajar's «al-Iṣāba fī tamyīz al-ṣaḥāba»", " — yani İbn Hacer'in «el-İsâbe fî temyîzi's-sahâbe»si"), p=".")]),
]
S1[1]["tokens"][3]["quoteBefore"] = "«"; S1[1]["tokens"][3]["quoteAfter"] = "»"
assert S1[1]["tokens"][3]["surface"]["full"] == "اجْلِسُوا"
_z = [i for i, t in enumerate(S1[2]["tokens"]) if t["surface"]["full"] == "زَادَكَ"][0]
S1[2]["tokens"][_z]["quoteBefore"] = "«"; S1[2]["tokens"][-1]["quoteAfter"] = "»"
QN, QX, QHOCA = HQH(SLUG)
mark_qh(S1[2]["tokens"][_z], QN)
NEW = {
 "asakir": NP("عَسَاكِر", "ʿAsākir — in «Ibn ʿAsākir», the historian of Damascus (d. 571 AH), author of «Tārīkh Dimashq»", "Asâkir — «İbn Asâkir» adında, Dımaşk tarihçisi (ö. 571), «Târîhu Dımaşk»ın yazarı", level=5),
 "rawaha": NP("رَوَاحَة", "Rawāḥa — in «ʿAbd Allāh ibn Rawāḥa», the Anṣārī Companion and poet, martyred at Muʾta", "Revâha — «Abdullah b. Revâha» adında, Mûte'de şehid düşen Ensârî sahâbî ve şair", level=4),
 "bayhaqi": NP("الْبَيْهَقِيّ", "al-Bayhaqī — Abū Bakr al-Bayhaqī (d. 458 AH), the ḥadīth master of Nishapur", "el-Beyhakî — Ebû Bekir el-Beyhakî (ö. 458), Nîşâbur'un hadis hâfızı", level=5),
 "sanad": NN("سَنَد", "س ن د", "a chain of transmitters (isnād)", "senet, râviler zinciri (isnad)", level=4),
 "isaba-book": NP("الْإِصَابَة", "al-Iṣāba — Ibn Ḥajar's «al-Iṣāba fī tamyīz al-ṣaḥāba», the dictionary of the Companions", "el-İsâbe — İbn Hacer'in «el-İsâbe fî temyîzi's-sahâbe»si, sahâbe sözlüğü", level=5),
 "tawaiya": NN("طَوَاعِيَة", "ط و ع", "obedience, willing compliance", "itaat, gönülden boyun eğiş", level=5),
}
GLOSS_HERE = {"layla-alam": ("Laylā — a name; here in the kunya «Abū Laylā», the father of ʿAbd al-Raḥmān", "Leylâ — bir isim; burada Abdurrahman'ın babasının künyesi «Ebû Leylâ»da"),
              "hirs": ("eagerness, avid desire (حِرْصًا عَلَى: eagerness for)", "hırs, şiddetli istek («hırsan alâ»: … hususunda hırs)"),
              "kanz": ("al-Kanz — al-Muttaqī al-Hindī's «Kanz al-ʿummāl», a great ḥadīth collection (kanz: a treasure)", "el-Kenz — el-Müttakî el-Hindî'nin büyük hadis derlemesi «Kenzü'l-ummâl» (kenz: hazine)"),
              "kharij": ("outside (ism fāʿil of خَرَجَ); خَارِجًا عَنِ الْمَسْجِدِ: outside the mosque", "dışarıda («harece»nin ism-i fâili); «hâricen ani'l-mescid»: mescidin dışında")}
CHAPS = [S1]
OURS = layers(SLUG, CHAPS)
MANIFEST = manifest_hayat(SLUG, 6, TITLES[0],
    {"ar": "سَمِعَ ابْنُ رَوَاحَةَ النَّبِيَّ يَقُولُ: «اجْلِسُوا» فَجَلَسَ مَكَانَهُ خَارِجَ الْمَسْجِدِ", "en": "Ibn Rawāḥa heard the Prophet say «Sit down!» and sat where he stood, outside the mosque",
     "tr": "İbn Revâha Peygamber'in «Oturun!» dediğini işitti ve mescidin dışında olduğu yere oturdu"},
    "the compiler's «وأخرج ابن عساكر عن عبد الرحمن بن أبي ليلى أن عبد الله بن رواحة …» to his source line «… بسند الصحيح، كما في الإصابة.» — ʿAbd Allāh ibn Rawāḥa obeys the word «Sit down!» at once",
    "derleyicinin «وأخرج ابن عساكر عن عبد الرحمن بن أبي ليلى أن عبد الله بن رواحة …» sözünden kaynak satırı «… بسند الصحيح، كما في الإصابة.»ya kadar — Abdullah b. Revâha «Oturun!» sözüne hemen uyar",
    "مِنْ قَوْلِهِ «وَأَخْرَجَ ابْنُ عَسَاكِرَ عَنْ عَبْدِ الرَّحْمٰنِ بْنِ أَبِي لَيْلَى» إِلَى قَوْلِهِ «كَمَا فِي الْإِصَابَةِ»",
    OURS,
    hoca=[("s1: «أَنَّ عَبْدَ اللهِ …» after the chain read as the object of «أَخْرَجَ» (a maṣdar: he reported that …); a dropped «بِ» is also read", "s1: senetten sonraki «enne Abdallâh …» «ahrace»nin mef'ûlü okundu (masdar: … olduğunu rivayet etti); düşmüş bir «bi» de okunur"),
          ("s3: «زَادَكَ اللهُ حِرْصًا» — «حِرْصًا» the second object of «زَادَ» (it takes two); a tamyīz is also read", "s3: «zâdekallâhu hırsan» — «hırsan» «zâde»nin ikinci mef'ûlü (iki mef'ûl alır); temyîz de okunur"),
          ("s5: «بِسَنَدِ الصَّحِيحِ» — the e-text's article kept: the noun annexed to its adjective (the Kūfans allow it, as «صَلَاةُ الْأُولَى»); the usual phrase is «بِسَنَدٍ صَحِيحٍ» — not corrected", "s5: «bi-senedi's-sahîh» — metnin harf-i târifi korundu: mevsûf sıfatına muzâf (Kûfeliler câiz görür, «salâtü'l-ûlâ» gibi); yaygın ifade «bi-senedin sahîh»tir — düzeltilmedi"),
          ("s4–s5: «كَذَا فِي الْكَنْزِ» and «كَمَا فِي الْإِصَابَةِ» — the compiler's source lines; «الْكَنْزِ» read as the name of al-Muttaqī's «Kanz al-ʿummāl» (jarr by the kasra, the article on it)", "s4–s5: «kezâ fi'l-Kenz» ve «kemâ fi'l-İsâbe» — derleyicinin kaynak satırları; «el-Kenz» el-Müttakî'nin «Kenzü'l-ummâl»inin adı okundu")],
    kept=[("«بسند الصحيح» بِأَلْ", "«بسند الصحيح» with the article (s5)", "«بسند الصحيح» harf-i târifle (s5)")], extra_en=QX[0], extra_tr=QX[1], extra_ar=QX[2])
MANIFEST["attribution"]["en"] = MANIFEST["attribution"]["en"].replace("LEFT FOR THE SCHOLAR: ", "LEFT FOR THE SCHOLAR: " + QHOCA[0] + "; ")
MANIFEST["attribution"]["tr"] = MANIFEST["attribution"]["tr"].replace("HOCAYA BIRAKILANLAR: ", "HOCAYA BIRAKILANLAR: " + QHOCA[1] + "; ")
finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE=GLOSS_HERE, OURS=OURS)
