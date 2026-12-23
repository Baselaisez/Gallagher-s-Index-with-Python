"""Author content/samples/fiqh-al-khawkha — «الْخَوْخَةُ وَالْجَارُ», on the shelf «الْفِقْه» (v376-FQH).

RECEIVED TEXT, VERBATIM: al-Ṣaymarī (d. 436), Akhbār Abī Ḥanīfa wa-Aṣḥābih, ʿĀlam al-Kutub 1985, p. 31 (Shamela 6651, p. 17), among «ذكر المسائل
المستحسنة من استخراج أبي حنيفة». One report whole, with its isnād: research/sources/fiqh-al-khawkha-src.txt. A man may not open a window in his own
wall because the neighbour objects; Abū Ḥanīfa shows him the way round the judge.
Run: python3 tools/authoring/author_fiqh_al_khawkha.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from fiqh376_common import *

SLUG = "fiqh-al-khawkha"
R = ("الرَّجُلِ", "the man", "adam"); N_ = ("الْجَارِ", "the neighbour", "komşu"); IL = ("ابْنِ أَبِي لَيْلَى", "Ibn Abī Laylā", "İbn Ebî Leylâ")
KW = ("الْخَوْخَةِ", "the window", "pencere"); HT = ("الْحَائِطِ", "the wall", "duvar"); IM = ("ابْنِ الْمُبَارَكِ", "Ibn al-Mubārak", "İbnü'l-Mübârek"); MK = ("مُكْرَمٍ", "Mukram", "Mükrem")
TITLES = [{"ar": "الْخَوْخَةُ وَالْجَارُ", "en": "The Window and the Neighbour", "tr": "Pencere ve Komşu"}]
def TO_JUDGE(hang): return [PREPT("إِلَى", "ila", hang)] + IBN_ABI_LAYLA()
def MNA(): return VERB("فَمَنَعَهُ", "manaa", "m", hid="هُوَ", ref=IL, enc="هُ", encref=R, pre=("fa",))
def BROUGHT_HIM(full="فَأَتَى", hid=True):
    return [VERB(full, "ata", "ma", g=["naqis-verbs", "mahmuz-verbs"], pre=("fa",), **({"hid": "هُوَ", "ref": N_} if hid else {"doer_after": True})),
            PRON_J("بِهِ", "bi", "هِ", HG("أَتَى", "came", "etâ'ya"), ref=R, role=("، وَالْبَاءُ لِلتَّعْدِيَةِ: جَاءَ بِهِ", "; the ba carries the verb over: «brought him»", "; bâ ta'diye içindir: «onu getirdi»"))]
MA_SH = lambda: MA_M(S_MF, g=("maful-bihi",))
SHITA = lambda: VERB("شِئْتَ", "shaa", "mta", g=["hollow-verbs", "mahmuz-verbs"], cl=SILA)
S1 = [
 SEN(1, "Abū Ḥafṣ told us; he said: Mukram related to us; he said: Aḥmad related to us; he said: al-Ḥimmānī related to us; he said:", "Bize Ebû Hafs haber verdi; dedi ki: Bize Mükrem anlattı; dedi ki: Bize Ahmed anlattı; dedi ki: Bize Himmânî anlattı; dedi ki:",
 [ISNAD_AKHBARANA(), *ISN_ABU("حَفْصٍ", "hafs"), QALA_HID(("أَبِي حَفْصٍ", "Abū Ḥafṣ", "Ebû Hafs")),
  THANA(), NAME("مُكْرَمٌ", "mukram-name", "fail"), QALA_HID(MK),
  THANA(), NAME("أَحْمَدُ", "ahmad", "fail", dipt="wazn"), QALA_HID(("أَحْمَدَ", "Aḥmad", "Ahmed")),
  THANA(), NAME("الْحِمَّانِيُّ", "himmani", "fail"), QALA_HID(("الْحِمَّانِيِّ", "al-Ḥimmānī", "Himmânî"))]),
 SEN(2, "I heard Ibn al-Mubārak say:", "İbnü'l-Mübârek'i şöyle derken işittim:",
 [VERB("سَمِعْتُ", "samia", "mtu", cl=MAQ), NOUN("ابْنَ", "ibn", "maful", mudaf=True), NAME("الْمُبَارَكِ", "mubarak-name", "mi"),
  VERB("يَقُولُ", "qala", "u", g=["hollow-verbs"], hid="هُوَ", ref=IM, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ مِنِ «ابْنِ»، وَمَا بَعْدَهَا مَقُولُ الْقَوْلِ", "; the clause is a ḥāl of «Ibn», in the seat of nasb; what follows is what is said", "; cümle «İbn»den hâl, mahallen mansûb; sonrası mekūlü'l-kavl"), p=":")]),
 SEN(3, "A man asked Abū Ḥanīfa about a small window he wanted to open in a wall of his, in his house.", "Bir adam Ebû Hanîfe'ye, evindeki bir duvarında açmak istediği küçük bir pencereyi sordu.",
 [VERB("سَأَلَ", "saala", "m", g=["mahmuz-verbs"], doer_after=True, cl=MAQ), NOUN("رَجُلٌ", "rajul", "fail"),
  NOUN("أَبَا", "ab", "maful", sign="5", mudaf=True), NAME("حَنِيفَةَ", "hanifa", "mi", dipt="tanith"),
  PREPT("عَنْ", "an", HG("سَأَلَ", "asked", "seele'ye")), NOUN("خَوْخَةٍ", "khawkha", "majr", by="عَنْ"),
  VERB("أَرَادَ", "arada", "m", form="form-iv-verbs", g=["hollow-verbs", "jumla-sifa"], hid="هُوَ", ref=R, cl=SIFA("خَوْخَةٍ", "a window", "havha")),
  AN_M(), VERB("يَفْتَحَهَا", "fataha", "us", hid="هُوَ", ref=R, enc="هَا", encref=KW, cl=MAS("مَفْعُولُ «أَرَادَ»", "is the object of «wanted»", "«erâde»nin mef'ûlü")),
  PREPT("فِي", "fi", HG("يَفْتَحَ", "open", "yeftehu'ya")), NOUN("حَائِطٍ", "hait", "majr", by="فِي"),
  PRON_J("لَهُ", "li", "هُ", HM("نَعْتٍ لِـ«حَائِطٍ»", "naʿt of «a wall»", "«hâit»in na'tına"), ref=R),
  PREPT("فِي", "fi", HM("نَعْتٍ ثَانٍ لِـ«حَائِطٍ»", "second naʿt of «a wall»", "«hâit»in ikinci na'tına")), NOUN("دَارِهِ", "dar", "majr", by="فِي", enc="هِ", ref=R, p=".")]),
 SEN(4, "He said: Open what you like, but do not look in upon your neighbour.", "Dedi ki: Dilediğini aç; ama komşunun mahremine bakma.",
 [QALA_HID(AH, pre=("fa",)), VERB("افْتَحْ", "fataha", "amr", cl=MAQ), MA_SH(), SHITA(),
  LA_NAHY(("wa",)), VERB("تَطَّلِعْ", "ittalaa", "un", form="form-viii-verbs", hid="أَنْتَ", ref=R), PREPT("عَلَى", "ala", HG("تَطَّلِعْ", "look in", "tettali'a")), NOUN("جَارِكَ", "jar", "majr", by="عَلَى", enc="كَ", ref=R, p=".")]),
 SEN(5, "Then his neighbour brought him to Ibn Abī Laylā, who forbade him to do it.", "Komşusu onu İbn Ebî Leylâ'ya götürdü; o da adamı bundan menetti.",
 [*BROUGHT_HIM(hid=False), NOUN("جَارُهُ", "jar", "fail", enc="هُ", ref=R), *TO_JUDGE(HG("أَتَى", "came", "etâ'ya")), MNA(), PRON_J("مِنْهُ", "min", "هُ", HG("مَنَعَ", "forbade", "menea'ya"), ref=("فَتْحِ الْخَوْخَةِ", "opening the window", "pencere açmak"), p=".")]),
 SEN(6, "He complained to Abū Ḥanīfa, who said: Then open a door in it.", "Adam Ebû Hanîfe'ye dert yandı; o dedi ki: Öyleyse oraya bir kapı aç.",
 [VERB("فَشَكَا", "shaka", "ma", g=["naqis-verbs"], hid="هُوَ", ref=R, pre=("fa",)), *BY_AH("إِلَى", "ila", HG("شَكَا", "complained", "şekâ'ya")), QALA_HID(AH),
  VERB("فَافْتَحْ", "fataha", "amr", pre=("fa-fasiha",), cl=MAQ), PRON_J("فِيهِ", "fi", "هِ", HG("افْتَحْ", "open", "ifteh'e"), ref=HT), NOUN("بَابًا", "bab", "maful", p=".")]),
 SEN(7, "He came to open the door, and the neighbour brought him to Ibn Abī Laylā, who forbade him.", "Adam kapıyı açmaya geldi; komşusu onu İbn Ebî Leylâ'ya götürdü, o da onu menetti.",
 [VERB("فَجَاءَ", "jaa", "m", g=["hollow-verbs", "mahmuz-verbs"], hid="هُوَ", ref=R, pre=("fa",)),
  VERB_LI("لِيَفْتَحَ", "fataha", R, HG("جَاءَ", "came", "câe'ye")), NOUN("الْبَابَ", "bab", "maful"),
  *BROUGHT_HIM(), *TO_JUDGE(HG("أَتَى", "came", "etâ'ya")), LEXP(MNA(), ".")]),
 SEN(8, "Abū Ḥanīfa said: What is your wall worth? He said: Three dinars.", "Ebû Hanîfe dedi ki: Duvarının değeri ne kadar? Dedi ki: Üç dinar.",
 [QALA_HID(AH, pre=("fa",)),
  PART("كَمْ", "kam", "اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ خَبَرٌ مُقَدَّمٌ، وَتَمْيِيزُهُ مَحْذُوفٌ: كَمْ دِينَارًا.", "كَمْ «how much?», a question noun built on sukūn, in the seat of raf' as the khabar, placed first; what it counts is left out: «how many dinars».", "«Kem» — «ne kadar?»: soru ismi, sükûn üzere mebnî, mahallen merfû, öne alınmış haber; temyîzi mahzûf: «kaç dinar».", ["al-istifham", "al-kinayat-wal-zuruf-al-mabniyya", "mubtada-khabar"], pos="pron"),
  NOUN("قِيمَةُ", "qima-value", "mubtm", mudaf=True), NOUN("حَائِطِكَ", "hait", "mi", enc="كَ", ref=R, p="؟"), QALA_HID(R),
  NOUN("ثَلَاثَةُ", "thalatha", "khmh", mudaf=True, g=("asma-al-adad-fil-kafiya",), note=("، تَقْدِيرُهُ: قِيمَتُهُ ثَلَاثَةُ", ": «(its worth is) three»", ": «(değeri) üç»")), NOUN("دَنَانِيرَ", "dinar", "mi", dipt="muntaha", g=("jam-taksir",), p=".")]),
 SEN(9, "He said: They are yours, and I owe them; go and pull down the wall from its beginning to its end.", "Dedi ki: O senindir, borcu bana ait; git, duvarı başından sonuna kadar yık.",
 [QALA_HID(AH), HUWA(("قِيمَةِ الْحَائِطِ", "the wall's price", "duvarın bedeli"), w="هِيَ", cl=MAQ),
  PRON_J("لَكَ", "li", "كَ", HM("خَبَرٍ", "khabar", "habere"), ref=R), PRON_J("عَلَيَّ", "ala", "يَّ", HM("خَبَرٍ ثَانٍ، أَيْ: وَاجِبَةٌ عَلَيَّ", "second khabar: «owed by me»", "ikinci habere: «bana borçtur»"), ref=AH, p="،"),
  VERB("وَاذْهَبْ", "dhahaba", "amr", pre=("wa",)), VERB("فَاهْدِمِ", "hadama", "amr", pre=("fa",), note=("، وَحُرِّكَ آخِرُهُ بِالْكَسْرِ لِالْتِقَاءِ السَّاكِنَيْنِ", "; its sukūn turned to kasra before the next sukūn", "; iki sâkin karşılaştığı için sonu kesrelendi")), NOUN("الْحَائِطَ", "hait", "maful"),
  PREPT("مِنْ", "min", HG("اهْدِمْ", "pull down", "ihdim'e")), NOUN("أَوَّلِهِ", "awwal", "majr", by="مِنْ", enc="هِ", ref=HT), PREPT("إِلَى", "ila", HG("اهْدِمْ", "pull down", "ihdim'e")), NOUN("آخِرِهِ", "akhir", "majr", by="إِلَى", enc="هِ", ref=HT, p=".")]),
 SEN(10, "He came to it and set about pulling it down; the neighbour tried to stop him and brought him to Ibn Abī Laylā.", "Adam duvara geldi, yıkmaya koyuldu; komşusu ona engel oldu ve onu İbn Ebî Leylâ'ya götürdü.",
 [VERB("فَجَاءَهُ", "jaa", "m", g=["hollow-verbs", "mahmuz-verbs"], hid="هُوَ", ref=R, pre=("fa",), enc="هُ", encref=HT),
  VERB("يَهْدِمُهُ", "hadama", "u", g=["al-hal-jumla-wa-rabituha"], hid="هُوَ", ref=R, enc="هُ", encref=HT, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ مِنَ الْفَاعِلِ", "; the clause is a ḥāl of the doer, in the seat of nasb", "; cümle fâilden hâl, mahallen mansûb")),
  VERB("فَمَنَعَهُ", "manaa", "m", hid="هُوَ", ref=N_, enc="هُ", encref=R, pre=("fa",)), *BROUGHT_HIM(), *TO_JUDGE(HG("أَتَى", "came", "etâ'ya"))[:-1], NAME("لَيْلَى", "layla-alam", "mi", dipt="alif", sign="maq", p=".")]),
 SEN(11, "He said: He is pulling down his own wall, and you ask me to stop him from that?", "İbn Ebî Leylâ dedi ki: Kendi duvarını yıkıyor, sen de benden onu bundan menetmemi mi istiyorsun?",
 [QALA_HID(IL, pre=("fa",)), VERB("يَهْدِمُ", "hadama", "u", hid="هُوَ", ref=R, cl=MAQ), NOUN("حَائِطَهُ", "hait", "maful", enc="هُ", ref=R, p="،"),
  VERB("وَتَسْأَلُنِي", "saala", "u", g=["mahmuz-verbs"], hid="أَنْتَ", ref=N_, pre=("wa",), enc="نِي", encref=IL, note=("، وَالنُّونُ لِلْوِقَايَةِ", "; the nūn is the guard", "; nûn vikâye içindir")),
  AN_M(), VERB("أَمْنَعَهُ", "manaa", "us", hid="أَنَا", ref=IL, enc="هُ", encref=R, cl=MAS("مَفْعُولٌ ثَانٍ لِـ«تَسْأَلُ»", "is the second object of «ask»", "«tes'elü»nün ikinci mef'ûlü")),
  PREPT("مِنْ", "min", HG("أَمْنَعَ", "stop", "emnea'ya")), DHALIKA(S_J("مِنْ"), p="؟")]),
 SEN(12, "Go and pull it down, and do as you like.", "Git, onu yık; dilediğini yap.",
 [VERB("اذْهَبْ", "dhahaba", "amr"), VERB("فَاهْدِمْهُ", "hadama", "amr", pre=("fa",), enc="هُ", encref=HT), VERB("وَاصْنَعْ", "sanaa", "amr", pre=("wa",)), MA_SH(), LEXP(SHITA(), ".")]),
 SEN(13, "The man said: Then why did you put me to trouble, and stop me from opening a small window, when that was easier for me?", "Adam dedi ki: Öyleyse niçin beni yordun, küçük bir pencere açmama engel oldun? Hâlbuki o bana daha kolaydı.",
 [QALA_HID(R),
  PART("فَلِمَ", "lima", "اللَّامُ حَرْفُ جَرٍّ، وَ«مَا» اسْمُ اسْتِفْهَامٍ حُذِفَتْ أَلِفُهُ لِدُخُولِ الْجَارِّ مَبْنِيٌّ فِي مَحَلِّ جَرٍّ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«عَنَّى».", "لِمَ «why?»: the lām of jarr and the question «mā», whose alif drops after it, in the seat of jarr; the phrase hangs on «troubled».", "«Lime» — «niçin?»: lâm cer harfi, soru «mâ»sının elifi düşmüştür, mahallen mecrûr; câr-mecrûr «annâ»ya müteallik.", ["al-istifham", "huruf-jarr"], pre=("fa-fasiha",), pos="pron"),
  VERB("عَنَّيْتَنِي", "anna-trouble", "mta", form="form-ii-verbs", g=["naqis-verbs"], enc="نِي", encref=R, note=("، وَالنُّونُ لِلْوِقَايَةِ", "; the nūn is the guard", "; nûn vikâye içindir")),
  VERB("وَمَنَعْتَنِي", "manaa", "mta", pre=("wa",), enc="نِي", encref=R, note=("، وَالنُّونُ لِلْوِقَايَةِ", "; the nūn is the guard", "; nûn vikâye içindir")),
  PREPT("مِنْ", "min", HG("مَنَعْتَ", "stopped", "mena'te'ye")), NOUN("فَتْحِ", "fath", "majr", by="مِنْ", mudaf=True), NOUN("خَوْخَةٍ", "khawkha", "mi", note=("، مِنْ إِضَافَةِ الْمَصْدَرِ إِلَى مَفْعُولِهِ", " — the maṣdar annexed to its object", " — masdarın mef'ûlüne izâfeti"), p="،"),
  KANA("وَكَانَ", "m", after="ذَلِكَ", pre=("wa-hal",), cl=(" — وَالْجُمْلَةُ حَالِيَّةٌ", "; the clause is a ḥāl", "; cümle hâldir")),
  DHALIKA(("فِي مَحَلِّ رَفْعٍ اسْمُ «كَانَ»", "in the seat of raf' as the noun of kāna", "mahallen merfû «kâne»nin ismi")), NOUN("أَهْوَنَ", "ahwan", "khk", dipt="wasf", g=("ism-tafdil",)), PRON_J("عَلَيَّ", "ala", "يَّ", HG("أَهْوَنَ", "easier", "ehven'e"), ref=R, p="؟")]),
 SEN(14, "He said: When he goes to one who shows him my mistake, what am I to do, once the mistake is plain?", "İbn Ebî Leylâ dedi ki: Bana hatamı gösteren birine gidiyorsa ne yapayım, hata ortaya çıkınca?",
 [QALA_HID(IL), IDHA(), KANA("كَانَ", "m", hid="هُوَ", ref=R, cl=SHI),
  VERB("يَذْهَبُ", "dhahaba", "u", hid="هُوَ", ref=R, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ خَبَرُ «كَانَ»", "; the clause is the khabar of kāna, in the seat of nasb", "; cümle «kâne»nin haberi, mahallen mansûb")),
  PREPT("إِلَى", "ila", HG("يَذْهَبُ", "goes", "yezhebu'ya")), MAN_M(S_J("إِلَى"), g=("huruf-jarr",)),
  VERB("يَدُلُّهُ", "dalla", "u", g=["doubled-verbs"], hid="هُوَ", ref=("«مَنْ»", "«one who»", "«men»"), enc="هُ", encref=R, cl=SILA),
  PREPT("عَلَى", "ala", HG("يَدُلُّ", "shows", "yedüllü'ye")), NOUN("خَطَأِي", "khata", "majr", by="عَلَى", sign="ya", enc="ي", ref=IL, note=(" — وَرُسِمَ «خَطَأِي» كَمَا فِي النَّصِّ، وَالْمَشْهُورُ «خَطَئِي»", " — written خَطَأِي as the text has it; the usual spelling is خَطَئِي", " — metindeki gibi خَطَأِي yazıldı; yaygın imlâ خَطَئِي'dir"), p="،"),
  PART("فَكَيْفَ", "kayfa", "اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ نَصْبٍ حَالٌ مِنْ فَاعِلِ «أَصْنَعُ».", "كَيْفَ «how?», a question noun built on fatḥa, in the seat of nasb as a ḥāl of the doer of «I do».", "«Keyfe» — «nasıl?»: soru ismi, fetha üzere mebnî; «esneu»nun fâilinden hâl, mahallen mansûb.", ["al-istifham", "hal"], pre=("fa-jaw",), pos="noun"),
  VERB("أَصْنَعُ", "sanaa", "u", hid="أَنَا", ref=IL, cl=JWI), IDHA(hang=True), VERB("تَبَيَّنَ", "tabayyana", "m", form="form-v-verbs", doer_after=True, cl=SHI), NOUN("الْخَطَأُ", "khata", "fail", p="؟")]),
]
CHAPS = [S1]
NEW, V = new_of(CHAPS)
GLOSS_HERE = {
 "ittalaa": ("to look in upon, to see into (with ʿalā)", "içeriye, mahremine bakmak (عَلَى ile)"),
 "qima-value": ("the value, the price (of a thing)", "değer, bedel"),
 "ahwan": ("easier (elative of هَيِّن)", "daha kolay (هَيِّن'in ism-i tafdîli)"),
 "fath": ("opening (maṣdar of فَتَحَ)", "açma, açış (فَتَحَ'nın masdarı)"),
 "ahmad": ("Aḥmad — here the Aḥmad from whom Mukram relates, Ibn al-Mughallis al-Ḥimmānī", "Ahmed — burada Mükrem'in rivayet ettiği Ahmed, İbnü'l-Muğallis el-Himmânî"),
 "hafs": ("Ḥafṣ — in the kunya of al-Ṣaymarī's teacher Abū Ḥafṣ ʿUmar ibn Ibrāhīm al-Muqriʾ", "Hafs — Saymerî'nin hocası Ebû Hafs Ömer b. İbrâhim el-Mukrî'nin künyesinde"),
}
MANIFEST = manifest_fiqh(SLUG, "saymari", 3, {"ar": "الْخَوْخَةُ وَالْجَارُ", "en": "The Window and the Neighbour", "tr": "Pencere ve Komşu"},
 {"en": "The judge will not let a man open a window in his own wall. Abū Ḥanīfa's advice: ask for more, then pull the whole wall down", "tr": "Kadı, adamın kendi duvarında pencere açmasına izin vermez. Ebû Hanîfe'nin tavsiyesi: önce kapı iste, sonra duvarı yık"},
 ("ص ٣١، تَحْتَ «ذِكْرِ الْمَسَائِلِ الْمُسْتَحْسَنَةِ مِنِ اسْتِخْرَاجِ أَبِي حَنِيفَةَ»", "p. 31 (Shamela p. 17), under «the fine questions Abū Ḥanīfa solved»", "s. 31 (Şâmile s. 17), «Ebû Hanîfe'nin çözdüğü güzel meseleler» başlığı altında"),
 ("خَبَرٌ وَاحِدٌ تَامٌّ بِإِسْنَادِهِ، مِنْ «أَخْبَرَنَا أَبُو حَفْصٍ» إِلَى «إِذَا تَبَيَّنَ الْخَطَأُ»", "one report whole, with its isnād, from «Abū Ḥafṣ told us» to «once the mistake is plain»", "isnadıyla birlikte tam bir haber, «Bize Ebû Hafs haber verdi»den «hata ortaya çıkınca»ya kadar"),
 kind="story", printed="part", spelt=[("اراد", "أَرَادَ"), ("ان", "أَنْ"), ("ابي", "أَبِي")],
 hoca=[("«عنيتني» is read عَنَّيْتَنِي «you put me to trouble» (Form II)", "«عنيتني» kelimesi عَنَّيْتَنِي «beni yordun» okunmuştur (II. bâb)"),
       ("who speaks in «Then why did you put me to trouble …»: read as the owner of the wall", "«Öyleyse niçin beni yordun …» sözünün sahibi: duvarın sahibi olarak okunmuştur"),
       ("in «فجاءه يهدمه» both pronouns are read of the wall", "«فجاءه يهدمه»deki iki zamir duvara döndürülmüştür"),
       ("«يذهب إلى من يدله على خطأي»: Ibn Abī Laylā's answer is read as said of the owner, before those present", "«يذهب إلى من يدله على خطأي»: İbn Ebî Leylâ'nın bu sözü, duvar sahibi hakkında orada bulunanlara söylenmiş okunmuştur")])
finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE=GLOSS_HERE, V_NEW=V)
