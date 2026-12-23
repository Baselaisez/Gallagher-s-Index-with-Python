"""Author content/samples/fiqh-sittumiat-dinar — «سِتُّمِائَةِ دِينَارٍ», on the shelf «الْفِقْه» (v376-FQH).

RECEIVED TEXT, VERBATIM: al-Ṣaymarī (d. 436), Akhbār Abī Ḥanīfa wa-Aṣḥābih, ʿĀlam al-Kutub 1985, p. 34 (Shamela 6651, p. 20), among «ذكر المسائل
المستحسنة من استخراج أبي حنيفة». One report whole, with its isnād: research/sources/fiqh-sittumiat-dinar-src.txt. A riddle of the shares of
inheritance: 600 dinars, and the dead man's sister gets one.
Run: python3 tools/authoring/author_fiqh_sittumiat_dinar.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from fiqh376_common import *

SLUG = "fiqh-sittumiat-dinar"
W = ("الْمَرْأَةِ", "the woman", "kadın"); WK = ("وَكِيعٍ", "Wakīʿ", "Vekî'"); BRO = ("الْأَخِ", "her brother", "kardeşi"); DWD = ("دَاوُدَ", "Dāwūd", "Dâvûd")
TITLES = [{"ar": "سِتُّمِائَةِ دِينَارٍ", "en": "Six Hundred Dinars", "tr": "Altı Yüz Dinar"}]
def BALA(): return PART("بَلَى", "bala-yes", "حَرْفُ جَوَابٍ يُبْطِلُ النَّفْيَ فِي «أَلَيْسَ» مَبْنِيٌّ عَلَى السُّكُونِ، وَالْمَعْنَى: بَلَى، خَلَّفَهُمْ.", "بَلَى «yes, he did», the answer that undoes the negation in «did he not»; built on sukūn.", "«Belâ» — «evet, bıraktı»: «eleyse»deki nefyi bozan cevap harfi, sükûn üzere mebnî.", ["la-nafiya"], p=".")
S1 = [
 SEN(1, "ʿAbd Allāh ibn Muḥammad al-Bazzāz told us; he said: Mukram related to us; he said: Aḥmad related to us; he said:", "Bize Abdullah b. Muhammed el-Bezzâz haber verdi; dedi ki: Bize Mükrem anlattı; dedi ki: Bize Ahmed anlattı; dedi ki:",
 [ISNAD_AKHBARANA(),
  NAME("عَبْدُ", "abd", "fail", mudaf=True), ALLAH_MI(),
  BN("raf", ("عَبْدُ اللهِ", "ʿAbd Allāh", "Abdullah")), NAME("مُحَمَّدٍ", "muhammad", "mi"), NAME("الْبَزَّازُ", "bazzaz", "naat", "raf", of=("عَبْدُ اللهِ", "ʿAbd Allāh", "Abdullah")),
  QALA_HID(("عَبْدِ اللهِ", "ʿAbd Allāh", "Abdullah")),
  THANA(), NAME("مُكْرَمٌ", "mukram-name", "fail"), QALA_HID(("مُكْرَمٍ", "Mukram", "Mükrem")),
  THANA(), NAME("أَحْمَدُ", "ahmad", "fail", dipt="wazn"), QALA_HID(("أَحْمَدَ", "Aḥmad", "Ahmed"))]),
 SEN(2, "Malīḥ and Sufyān, the two sons of Wakīʿ, related to us from Wakīʿ; he said:", "Bize Vekî'in iki oğlu Melîh ile Süfyân, Vekî'den anlattı; dedi ki:",
 [THANA(), NAME("مَلِيحٌ", "malih-name", "fail"), NAME("وَسُفْيَانُ", "sufyan-waki", "atf", "raf", pre=("wa",), dipt="nun"),
  NOUN("ابْنَا", "ibn", "naat", "raf", sign="du", mudaf=True, of=("مَلِيحٌ وَسُفْيَانُ", "Malīḥ and Sufyān", "Melîh ile Süfyân"), g=("al-muthanna",), note=("، وَحُذِفَتْ نُونُهُ لِلْإِضَافَةِ", "; its nūn dropped for the annexation", "; izâfet için nûnu düştü")),
  NAME("وَكِيعٍ", "waki", "mi"),
  AN(hang=HM("حَالٍ، أَيْ: رَاوِيَيْنِ عَنْهُ", "ḥāl: «relating from him»", "hâle: «ondan rivayetle»")), NAME("وَكِيعٍ", "waki", "majr", by="عَنْ"), QALA_HID(WK)]),
 SEN(3, "We were with Abū Ḥanīfa when a woman came to him.", "Ebû Hanîfe'nin yanındaydık; ona bir kadın geldi.",
 [KUNNA(),
  Z("عِنْدَ", "inda", hang=HM("خَبَرِ «كَانَ»", "khabar of kāna", "«kâne»nin haberine")), NOUN("أَبِي", "ab", "mi", sign="5", mudaf=True), NAME("حَنِيفَةَ", "hanifa", "mi", dipt="tanith"),
  VERB("وَأَتَتْهُ", "ata", "mt", g=["naqis-verbs", "mahmuz-verbs"], enc="هُ", encref=AH, pre=("wa",), doer_after=True, note=("، وَحُذِفَتْ أَلِفُهُ لِالْتِقَاءِ السَّاكِنَيْنِ", "; its alif dropped before the still ta", "; sâkin tâ'dan önce elifi düştü")),
  NOUN("امْرَأَةٌ", "imraa", "fail", p=".")]),
 SEN(4, "She said: My brother has died and left six hundred dinars, and they have given me one single dinar of it.", "Dedi ki: Kardeşim öldü, altı yüz dinar bıraktı; bana ondan tek bir dinar verdiler.",
 [QALAT_HID(W, pre=("fa",)),
  VERB("مَاتَ", "mata-die", "m", g=["hollow-verbs"], doer_after=True, cl=MAQ),
  NOUN("أَخِي", "akh", "fail", sign="ya", enc="ي", ref=W, g=("ya-al-mutakallim",)),
  VERB("وَخَلَّفَ", "khallafa", "m", form="form-ii-verbs", hid="هُوَ", ref=BRO, pre=("wa",)),
  NOUN("سِتَّمِائَةِ", "sittumia", "maful", mudaf=True, g=("asma-al-adad-fil-kafiya",), note=("، وَنُصِبَ صَدْرُهُ «سِتَّ» وَجُرَّ «مِائَةِ» بِالْإِضَافَةِ", "; the first part «six» takes the nasb, «hundred» is in jarr by annexation", "; nasb ilk parça «sitte»dedir, «mie» izâfetle mecrûrdur")),
  NOUN("دِينَارٍ", "dinar", "mi", g=("tamyiz",), note=("، وَهُوَ تَمْيِيزُ الْعَدَدِ", " — the counted thing", " — sayılan şey (temyîz)"), p="،"),
  VERB("فَأَعْطَوْنِي", "aata", "mwa", form="form-iv-verbs", g=["naqis-verbs"], pre=("fa",), enc="نِي", encref=W, note=("، وَالنُّونُ لِلْوِقَايَةِ، وَالْيَاءُ مَفْعُولُهُ الْأَوَّلُ", "; the nūn is the guard; «me» is its first object", "; nûn vikâye içindir; yâ birinci mef'ûlü")),
  PRON_J("مِنْهَا", "min", "هَا", HM("حَالٍ مِنْ «دِينَارًا»", "ḥāl of «a dinar»", "«dînâran»dan hâle"), ref=("السِّتِّمِائَةِ", "the six hundred", "altı yüz")),
  NOUN("دِينَارًا", "dinar", "maful2"), NOUN("وَاحِدًا", "wahid", "naat", "nasb", of=("دِينَارًا", "a dinar", "dinar"), p=".")]),
 SEN(5, "He said: And who divided your shares? She said: Dāwūd al-Ṭāʾī.", "Dedi ki: Peki, mirasınızı kim taksim etti? Dedi ki: Dâvûd et-Tâî.",
 [QALA_HID(AH), PART("وَمَنْ", "man-istifham", "اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ.", "A question noun «who?», built on sukūn, in the seat of raf' as the mubtadaʾ.", "Soru ismi «men» — «kim?», sükûn üzere mebnî, mahallen merfû mübtedâ.", ["al-istifham", "mubtada-khabar"], pre=("wa-isti",), pos="pron"),
  VERB("قَسَمَ", "qasama", "m", hid="هُوَ", ref=("«مَنْ»", "«who»", "«men»"), cl=KH("«مَنْ»", "«who»", "«men»in")),
  NOUN("فَرِيضَتَكُمْ", "farida", "maful", enc="كُمْ", ref=("الْوَرَثَةِ", "the heirs", "mirasçılar"), p="؟"),
  QALAT_HID(W),
  NAME("دَاوُدُ", "dawud", "khmh", dipt="ujma", note=("، تَقْدِيرُهُ: قَاسِمُهَا دَاوُدُ، أَوْ فَاعِلٌ لِفِعْلٍ مَحْذُوفٍ: قَسَمَهَا دَاوُدُ", ": «(its divider is) Dāwūd», or the doer of an omitted «divided it»", ": «(onu bölen) Dâvûd'dur», ya da mahzûf «kasemehâ»nın fâili")),
  NOUN("الطَّائِيُّ", "tai-nisba", "naat", "raf", of=("دَاوُدُ", "Dāwūd", "Dâvûd"), p=".")]),
 SEN(6, "He said: It is your due.", "Dedi ki: O, senin hakkındır.",
 [QALA_HID(AH), HUWA(("الدِّينَارِ", "the dinar", "dinar")), NOUN("حَقُّكِ", "haqq", "khabar", enc="كِ", ref=W, p=".")]),
 SEN(7, "Did your brother not leave two daughters? She said: Yes.", "Kardeşin iki kız bırakmadı mı? Dedi ki: Evet.",
 [PART("أَلَيْسَ", "laysa", "الْهَمْزَةُ لِلِاسْتِفْهَامِ التَّقْرِيرِيِّ، وَلَيْسَ فِعْلٌ مَاضٍ نَاقِصٌ جَامِدٌ مَبْنِيٌّ عَلَى الْفَتْحِ، وَاسْمُهُ ضَمِيرُ شَأْنٍ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ.", "The hamza asks for a yes; لَيْسَ «is it not», a frozen defective past verb whose noun is a hidden pronoun of the matter.", "Hemze takrîr sorusudur; «leyse» câmid nâkıs mâzî; ismi gizli şân zamiridir.", ["al-istifham", "kana-wa-akhawatuha"], pre=("a",), pos="verb"),
  VERB("خَلَّفَ", "khallafa", "m", form="form-ii-verbs", doer_after=True, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ خَبَرُ «لَيْسَ»", "; the clause is the khabar of laysa, in the seat of nasb", "; cümle «leyse»nin haberi, mahallen mansûb")),
  NOUN("أَخُوكِ", "akh", "fail", sign="5", enc="كِ", ref=W, g=("five-nouns",)),
  NOUN("بِنْتَيْنِ", "bint", "maful", sign="du", g=("al-muthanna",), p="؟"), QALAT_HID(W), BALA()]),
 SEN(8, "He said: And a mother? She said: Yes. He said: And a wife? She said: Yes.", "Dedi ki: Bir de anne? Dedi ki: Evet. Dedi ki: Bir de eş? Dedi ki: Evet.",
 [QALA_HID(AH), NOUN("وَأُمًّا", "umm", "atf", "nasb", pre=("wa",), of=("بِنْتَيْنِ", "two daughters", "iki kız"), p="؟"), QALAT_HID(W), BALA(),
  QALA_HID(AH), NOUN("وَزَوْجَةً", "zawja", "atf", "nasb", pre=("wa",), of=("بِنْتَيْنِ", "two daughters", "iki kız"), p="؟"), QALAT_HID(W), BALA()]),
 SEN(9, "He said: And twelve brothers, and one sister? She said: Yes.", "Dedi ki: Bir de on iki erkek kardeş ile bir kız kardeş? Dedi ki: Evet.",
 [QALA_HID(AH), NOUN("وَاثْنَيْ", "ithnan", "atf", "nasb", pre=("wa",), sign="du", of=("بِنْتَيْنِ", "two daughters", "iki kız"), g=("asma-al-adad-fil-kafiya", "al-muthanna"), note=("، وَهُوَ صَدْرُ الْعَدَدِ الْمُرَكَّبِ، مُلْحَقٌ بِالْمُثَنَّى، وَحُذِفَتْ نُونُهُ", "; the first part of the compound number, declined like a dual, its nūn dropped", "; mürekkeb sayının ilk parçası, tesniyeye mülhak, nûnu düşmüştür")),
  tok("عَشَرَ", "ashar", "noun", ["asma-al-adad-fil-kafiya", "al-mabni-al-lazim-al-murakkab-al-adadi-wa-bayta-bayta-wa-ithna-ashar"], "جُزْءٌ ثَانٍ مِنَ الْعَدَدِ الْمُرَكَّبِ مَبْنِيٌّ عَلَى الْفَتْحِ لَا مَحَلَّ لَهُ مِنَ الْإِعْرَابِ.", "The second part of the compound number, built on fatḥa; it has no seat of its own.", "Mürekkeb sayının ikinci parçası, fetha üzere mebnî; i'râbdan mahalli yoktur."),
  NOUN("أَخًا", "akh", "tamyiz"), NOUN("وَأُخْتًا", "ukht", "atf", "nasb", pre=("wa",), of=("اثْنَيْ عَشَرَ", "twelve", "on iki")), NOUN("وَاحِدَةً", "wahid", "naat", "nasb", of=("أُخْتًا", "a sister", "kız kardeş"), p="؟"),
  QALAT_HID(W), BALA()]),
 SEN(10, "He said: Then the daughters have the two thirds, four hundred; the mother has the sixth, a hundred;", "Dedi ki: Öyleyse kızların üçte iki hakkı vardır: dört yüz; annenin altıda bir hakkı vardır: yüz;",
 [QALA_HID(AH),
  PART("فَإِنَّ", "inna", "حَرْفُ تَوْكِيدٍ وَنَصْبٍ مَبْنِيٌّ عَلَى الْفَتْحِ.", "إِنَّ «indeed», a particle of emphasis that puts its noun in nasb.", "«İnne» — te'kîd ve nasb harfi.", ["inna-wa-akhawatuha"], pre=("fa-tafsil",)),
  NOUN("لِلْبَنَاتِ", "bint", "majr", pre=("li",), g=("jam-muannath-salim",), note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِمَحْذُوفٍ خَبَرِ «إِنَّ» مُقَدَّمٍ", "; the phrase hangs on the omitted khabar of inna, placed first", "; câr-mecrûr «inne»nin öne alınmış mahzûf haberine müteallik")),
  NOUN("الثُّلُثَيْنِ", "thuluth", "isminnam", sign="du", g=("al-muthanna",)),
  NOUN("أَرْبَعَمِائَةٍ", "arbaumia", "badal", "nasb", of=("الثُّلُثَيْنِ", "the two thirds", "üçte iki"), g=("asma-al-adad-fil-kafiya",), note=("، وَالنَّصْبُ عَلَى صَدْرِهِ «أَرْبَعَ»، وَ«مِائَةٍ» مَجْرُورٌ بِالْإِضَافَةِ", "; the nasb is on its first part «four»; «hundred» is in jarr by annexation", "; nasb ilk parça «erbaa»dadır, «mie» izâfetle mecrûrdur"), p="،"),
  NOUN("وَلِلْأُمِّ", "umm", "majr", pre=("wa", "li"), note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ", "; the phrase hangs on an omitted khabar, placed first", "; câr-mecrûr öne alınmış mahzûf habere müteallik")),
  NOUN("السُّدُسُ", "sudus", "mubtm"), NOUN("مِائَةٌ", "mia", "badal", "raf", of=("السُّدُسُ", "the sixth", "altıda bir"), p="،")]),
 SEN(11, "and the wife has seventy-five.", "eşin de yetmiş beşi vardır.",
 [NOUN("وَلِلْمَرْأَةِ", "imraa", "majr", pre=("wa", "li"), note=(" — وَالْمُرَادُ الزَّوْجَةُ، وَلَهَا الثُّمُنُ — وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ", " — the wife is meant, whose share is the eighth — the phrase hangs on an omitted khabar, placed first", " — maksat eştir, payı sekizde birdir — câr-mecrûr öne alınmış mahzûf habere müteallik")),
  NOUN("خَمْسَةٌ", "khamsa", "mubtm", g=("asma-al-adad-fil-kafiya",)), NOUN("وَسَبْعُونَ", "sabun", "atf", "raf", sign="smp", pre=("wa",), of=("خَمْسَةٌ", "five", "beş"), g=("asma-al-adad-fil-kafiya",), p=".")]),
 SEN(12, "Twenty-five remain: the brothers have twenty-four, two dinars for each brother; so you have one dinar.", "Yirmi beş kalır: erkek kardeşlerin yirmi dördü vardır, her kardeşe iki dinar; öyleyse sana bir dinar.",
 [VERB("وَيَبْقَى", "baqiya", "ua", g=["naqis-verbs"], pre=("wa",), doer_after=True),
  NOUN("خَمْسٌ", "khams", "fail", g=("asma-al-adad-fil-kafiya",)), NOUN("وَعِشْرُونَ", "ishrun", "atf", "raf", sign="smp", pre=("wa",), of=("خَمْسٌ", "five", "beş"), g=("asma-al-adad-fil-kafiya",), p=":"),
  NOUN("لِلْإِخْوَةِ", "akh", "majr", pre=("li",), g=("jam-taksir",), note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ", "; the phrase hangs on an omitted khabar, placed first", "; câr-mecrûr öne alınmış mahzûf habere müteallik")),
  NOUN("أَرْبَعَةٌ", "arbaa", "mubtm", g=("asma-al-adad-fil-kafiya",)), NOUN("وَعِشْرُونَ", "ishrun", "atf", "raf", sign="smp", pre=("wa",), of=("أَرْبَعَةٌ", "four", "dört"), g=("asma-al-adad-fil-kafiya",), p="،"),
  NOUN("لِكُلِّ", "kull", "majr", pre=("li",), mudaf=True, note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ", "; the phrase hangs on an omitted khabar, placed first", "; câr-mecrûr öne alınmış mahzûf habere müteallik")),
  NOUN("أَخٍ", "akh", "mi"), NOUN("دِينَارَانِ", "dinar", "mubtm", sign="du", g=("al-muthanna",), p="،"),
  PRON_J("فَلَكِ", "li", "كِ", HM("خَبَرٍ مُقَدَّمٍ", "khabar, placed first", "öne alınmış habere"), ref=W, pre=("fa",)), NOUN("دِينَارٌ", "dinar", "mubtm", p=".")]),
]
CHAPS = [S1]
NEW, V = new_of(CHAPS)
GLOSS_HERE = {
 "farida": ("a share fixed by law in an inheritance; here the division of the estate (fiqh)", "mirasta payı belirlenmiş hisse; burada mirasın taksimi (fıkıh)"),
 "dawud": ("Dāwūd — here Dāwūd al-Ṭāʾī (d. 165), Abū Ḥanīfa's companion", "Dâvûd — burada Ebû Hanîfe'nin öğrencisi Dâvûd et-Tâî (ö. 165)"),
 "haqq": ("a right, one's due", "hak, birine düşen pay"),
 "ahmad": ("Aḥmad — here the Aḥmad from whom Mukram relates, Ibn al-Mughallis al-Ḥimmānī", "Ahmed — burada Mükrem'in rivayet ettiği Ahmed, İbnü'l-Muğallis el-Himmânî"),
 "muhammad": ("Muḥammad — here the father of ʿAbd Allāh al-Bazzāz", "Muhammed — burada Abdullah el-Bezzâz'ın babası"),
}
MANIFEST = manifest_fiqh(SLUG, "saymari", 3, {"ar": "سِتُّمِائَةِ دِينَارٍ", "en": "Six Hundred Dinars", "tr": "Altı Yüz Dinar"},
 {"en": "A woman's brother left six hundred dinars and she was given one. Abū Ḥanīfa works out who the heirs must be", "tr": "Bir kadının kardeşi altı yüz dinar bırakmış, ona bir dinar verilmiştir. Ebû Hanîfe mirasçıları tek tek bulur"},
 ("ص ٣٤، تَحْتَ «ذِكْرِ الْمَسَائِلِ الْمُسْتَحْسَنَةِ مِنِ اسْتِخْرَاجِ أَبِي حَنِيفَةَ»", "p. 34 (Shamela p. 20), under «the fine questions Abū Ḥanīfa solved»", "s. 34 (Şâmile s. 20), «Ebû Hanîfe'nin çözdüğü güzel meseleler» başlığı altında"),
 ("خَبَرٌ وَاحِدٌ تَامٌّ بِإِسْنَادِهِ، مِنْ «أَخْبَرَنَا عَبْدُ اللهِ بْنُ مُحَمَّدٍ الْبَزَّازُ» إِلَى «فَلَكِ دِينَارٌ»", "one report whole, with its isnād, from «ʿAbd Allāh ibn Muḥammad al-Bazzāz told us» to «so you have one dinar»", "isnadıyla birlikte tam bir haber, «Bize Abdullah b. Muhammed el-Bezzâz haber verdi»den «öyleyse sana bir dinar»a kadar"),
 kind="story", printed="part", spelt=[("فان", "فَإِنَّ")],
 extra=("وَالْحِسَابُ: لِلْبِنْتَيْنِ الثُّلُثَانِ ٤٠٠، وَلِلْأُمِّ السُّدُسُ ١٠٠، وَلِلزَّوْجَةِ الثُّمُنُ ٧٥، وَالْبَاقِي ٢٥: لِكُلِّ أَخٍ دِينَارَانِ وَلِلْأُخْتِ دِينَارٌ. ",
  "THE SUM: two daughters, two thirds = 400; the mother, a sixth = 100; the wife, an eighth = 75; the 25 left go to twelve brothers at two each and the sister at one (400 + 100 + 75 + 24 + 1 = 600). ",
  "HESAP: iki kız üçte iki = 400; anne altıda bir = 100; eş sekizde bir = 75; kalan 25'in 24'ü ikişerden on iki kardeşe, 1'i kız kardeşe (400 + 100 + 75 + 24 + 1 = 600). "),
 hoca=[("«وأما» is read وَأُمًّا «and a mother»", "«وأما» kelimesi وَأُمًّا «bir de anne» okunmuştur"),
       ("«السدس مائة» is read in raf', with the raf' of «وسبعون» after it, though it could follow «الثلثين» in nasb", "«السدس مائة» sonraki «وسبعون» gibi merfû okunmuştur; «الثلثين»e uyarak mansûb da olabilirdi"),
       ("the isnād runs through Aḥmad, whom the same book elsewhere calls Ibn Mughallis; the ḥadīth critics' view of him is left to the hoca", "isnad, aynı kitabın başka yerde İbn Muğallis dediği Ahmed'den geçer; münekkitlerin onun hakkındaki görüşü hocaya bırakılmıştır")])
finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE=GLOSS_HERE, V_NEW=V)
