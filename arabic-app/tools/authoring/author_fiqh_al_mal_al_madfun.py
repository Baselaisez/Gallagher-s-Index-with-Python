"""Author content/samples/fiqh-al-mal-al-madfun — «الْمَالُ الْمَدْفُونُ», on the shelf «الْفِقْه» (v376-FQH).

RECEIVED TEXT, VERBATIM: al-Ṣaymarī (d. 436), Akhbār Abī Ḥanīfa wa-Aṣḥābih, ʿĀlam al-Kutub 1985, p. 39 (Shamela 6651, p. 25), the second of its two
reports of buried money. One report whole, with its isnād: research/sources/fiqh-al-mal-al-madfun-src.txt.
Run: python3 tools/authoring/author_fiqh_al_mal_al_madfun.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from fiqh376_common import *

SLUG = "fiqh-al-mal-al-madfun"
R = ("الرَّجُلِ", "the man", "adam"); ML = ("الْمَالِ", "the money", "mal"); SHT = ("الشَّيْطَانِ", "Satan", "şeytan"); MW = ("الْمَوْضِعِ", "the place", "yer")
TITLES = [{"ar": "الْمَالُ الْمَدْفُونُ", "en": "The Buried Money", "tr": "Gömülen Mal"}]
def AYYU(full, case_ar, case_en, case_tr): return PART(full, "ayy", "اسْمُ اسْتِفْهَامٍ مُعْرَبٌ " + case_ar + "، مُضَافٌ.", "A question noun «which?», declined, " + case_en + "; annexed.", "Soru ismi «hangi?», mu'rab, " + case_tr + "; muzâf.", ["al-istifham", "idafa-definiteness"], pos="pron")
S1 = [
 SEN(1, "Abū ʿAbd Allāh Aḥmad ibn Muḥammad al-Ṣayrafī told us; he said: ʿAlī ibn ʿAmr al-Ḥarīrī related to us; he said:", "Bize Ebû Abdullah Ahmed b. Muhammed es-Sayrafî haber verdi; dedi ki: Bize Ali b. Amr el-Harîrî anlattı; dedi ki:",
 [ISNAD_AKHBARANA(), NOUN("أَبُو", "ab", "fail", sign="5", mudaf=True), NAME("عَبْدِ", "abd", "mi", mudaf=True), ALLAH_MI(),
  NAME("أَحْمَدُ", "ahmad", "badal", "raf", dipt="wazn", of=("أَبُو عَبْدِ اللهِ", "Abū ʿAbd Allāh", "Ebû Abdullah")), BN("raf", ("أَحْمَدُ", "Aḥmad", "Ahmed")), NAME("مُحَمَّدٍ", "muhammad", "mi"),
  NAME("الصَّيْرَفِيُّ", "sayrafi", "naat", "raf", of=("أَحْمَدُ", "Aḥmad", "Ahmed")), QALA_HID(("أَحْمَدَ", "Aḥmad", "Ahmed")),
  THANA(), NAME("عَلِيُّ", "ali", "fail"), BN("raf", ("عَلِيُّ", "ʿAlī", "Ali")), NAME("عَمْرٍو", "amr-name", "mi"), NAME("الْحَرِيرِيُّ", "hariri", "naat", "raf", of=("عَلِيُّ", "ʿAlī", "Ali")), QALA_HID(("عَلِيٍّ", "ʿAlī", "Ali"))]),
 SEN(2, "Abū al-Qāsim ibn Kaʾs al-Nakhaʿī related to us; he said: Asbāṭ ibn Muḥammad related to us; he said: Namir ibn Jidār related to us, from al-Ḥasan ibn Ziyād; he said:", "Bize Ebü'l-Kāsım b. Ke's en-Nehaî anlattı; dedi ki: Bize Esbât b. Muhammed anlattı; dedi ki: Bize Nemir b. Cidâr, Hasan b. Ziyâd'dan anlattı; dedi ki:",
 [THANA(), NOUN("أَبُو", "ab", "fail", sign="5", mudaf=True), NAME("الْقَاسِمِ", "qasim", "mi"), BN("raf", ("أَبُو الْقَاسِمِ", "Abū al-Qāsim", "Ebü'l-Kāsım")), NAME("كَأْسٍ", "kas-name", "mi"),
  NAME("النَّخَعِيُّ", "nakhai", "naat", "raf", of=("أَبُو الْقَاسِمِ", "Abū al-Qāsim", "Ebü'l-Kāsım")), QALA_HID(("أَبِي الْقَاسِمِ", "Abū al-Qāsim", "Ebü'l-Kāsım")),
  THANA(), NAME("أَسْبَاطُ", "asbat", "fail"), BN("raf", ("أَسْبَاطُ", "Asbāṭ", "Esbât")), NAME("مُحَمَّدٍ", "muhammad", "mi"), QALA_HID(("أَسْبَاطٍ", "Asbāṭ", "Esbât")),
  THANA(), NAME("نَمِرُ", "namir-name", "fail"), BN("raf", ("نَمِرُ", "Namir", "Nemir")), NAME("جِدَارٍ", "jidar-name", "mi"),
  AN("عَنِ", hang=HM("حَالٍ، أَيْ: رَاوِيًا عَنْهُ", "ḥāl: «relating from him»", "hâle: «ondan rivayetle»")), NAME("الْحَسَنِ", "hasan-name", "majr", by="عَنْ"), BN("jarr", ("الْحَسَنِ", "al-Ḥasan", "Hasan")), NAME("زِيَادٍ", "ziyad-name", "mi"), QALA_HID(("الْحَسَنِ", "al-Ḥasan", "Hasan"))]),
 SEN(3, "A man buried his money in a place, then forgot which place he had buried it in.", "Bir adam malını bir yere gömdü, sonra hangi yere gömdüğünü unuttu.",
 [VERB("دَفَنَ", "dafana", "m", doer_after=True, cl=MAQ), NOUN("رَجُلٌ", "rajul", "fail"), NOUN("مَالَهُ", "mal", "maful", enc="هُ", ref=R), PREPT("فِي", "fi", HG("دَفَنَ", "buried", "defene'ye")), NOUN("مَوْضِعٍ", "mawdi", "majr", by="فِي", p="،"),
  THUMMA(), VERB("نَسِيَ", "nasiya", "m", g=["naqis-verbs"], hid="هُوَ", ref=R),
  AYYU("أَيَّ", "مَنْصُوبٌ بِالْفَتْحَةِ عَلَى الظَّرْفِيَّةِ الْمَكَانِيَّةِ مُتَعَلِّقٌ بِـ«دَفَنَ»", "in nasb by the fatḥa as an adverb of place, hanging on «he buried»", "yer zarfı olarak fetha ile mansûb, «defene»ye müteallik"), NOUN("مَوْضِعٍ", "mawdi", "mi"),
  VERB("دَفَنَهُ", "dafana", "m", hid="هُوَ", ref=R, enc="هُ", encref=ML, cl=(" — وَالْجُمْلَةُ الِاسْتِفْهَامِيَّةُ فِي مَحَلِّ نَصْبٍ مَفْعُولُ «نَسِيَ» الْمُعَلَّقِ عَنِ الْعَمَلِ", "; the question-clause is in the seat of nasb as the object of «forgot», which it holds off from governing the word", "; soru cümlesi, amelden ta'lîk edilen «nesiye»nin mef'ûlü olarak mahallen mansûb"), p=".")]),
 SEN(4, "He looked for it and did not come upon it.", "Aradı, fakat bulamadı.",
 [VERB("فَطَلَبَهُ", "talaba", "m", hid="هُوَ", ref=R, enc="هُ", encref=ML, pre=("fa",)), LAM(("fa",)), VERB("يَقَعْ", "waqaa", "uj", g=["mithal-verbs"], hid="هُوَ", ref=R, note=(" — وَ«وَقَعَ عَلَى الشَّيْءِ»: وَجَدَهُ", " — «to fall upon a thing» is to find it", " — «vakaa ale'ş-şey'»: bulmak")), PRON_J("عَلَيْهِ", "ala", "هِ", HG("يَقَعْ", "come upon", "yekaʿ'a"), ref=ML, p=".")]),
 SEN(5, "So he came to Abū Ḥanīfa and complained to him.", "Bunun üzerine Ebû Hanîfe'ye geldi, ona derdini anlattı.",
 [VERB("فَجَاءَ", "jaa", "m", g=["hollow-verbs", "mahmuz-verbs"], hid="هُوَ", ref=R, pre=("fa",)), *BY_AH("إِلَى", "ila", HG("جَاءَ", "came", "câe'ye")), VERB("فَشَكَا", "shaka", "ma", g=["naqis-verbs"], hid="هُوَ", ref=R, pre=("fa",)), PRON_J("إِلَيْهِ", "ila", "هِ", HG("شَكَا", "complained", "şekâ'ya"), ref=AH, p=".")]),
 SEN(6, "Abū Ḥanīfa said to him: This is no question of law, that I should find a device for you;", "Ebû Hanîfe ona dedi ki: Bu bir fıkıh meselesi değil ki sana bir çare bulayım;",
 [QALA_AFTER(pre=("fa",)), PRON_J("لَهُ", "li", "هُ", HG("قَالَ", "said", "kāle'ye"), ref=R), NOUN("أَبُو", "ab", "fail", sign="5", mudaf=True), NAME("حَنِيفَةَ", "hanifa", "mi", dipt="tanith", p=":"),
  VERB("لَيْسَ", "laysa", "m", g=["kana-wa-akhawatuha"], note=("، نَاقِصٌ جَامِدٌ، وَاسْمُهُ «هٰذَا»", ", defective and frozen; its noun is «this»", ", nâkıs ve câmid; ismi «hâzâ»"), cl=MAQ),
  ISHARA_T("هٰذَا", "hadha", "فِي مَحَلِّ رَفْعٍ اسْمُ «لَيْسَ»", "in the seat of raf' as the noun of laysa", "mahallen merfû «leyse»nin ismi"),
  NOUN("بِفِقْهٍ", "fiqh", "majr", pre=("bi",), note=(" لَفْظًا مَنْصُوبٌ مَحَلًّا خَبَرُ «لَيْسَ»، وَالْبَاءُ زَائِدَةٌ لِلتَّوْكِيدِ", " in the wording, in nasb by its seat as the khabar of laysa; the ba is extra, for emphasis", " lafzan, mahallen mansûb «leyse»nin haberi; bâ te'kîd için zâiddir"), p="،"),
  VERB("فَأَحْتَالَ", "ihtala", "usf", form="form-viii-verbs", g=["hollow-verbs", "nawasib-wa-jawazim-al-mudari"], hid="أَنَا", ref=AH, pre=("fa-sabab",)), PRON_J("لَكَ", "li", "كَ", HG("أَحْتَالَ", "find a device", "ahtâle'ye"), ref=R, p="،")]),
 SEN(7, "but go, and pray tonight until the morning, and you will remember which place you buried it in.", "ama git, bu gece sabaha kadar namaz kıl; hangi yere gömdüğünü hatırlayacaksın.",
 [PART("وَلَكِنِ", "lakin", "حَرْفُ اسْتِدْرَاكٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا عَمَلَ لَهُ، وَحُرِّكَ بِالْكَسْرِ لِالْتِقَاءِ السَّاكِنَيْنِ.", "لَكِنْ «but», which puts the matter right and governs nothing; its sukūn turned to kasra before the next sukūn.", "«Lâkin» — istidrâk harfi, amel etmez; iki sâkin karşılaştığı için kesrelendi.", ["aw-imma-am-la-bal-lakin-fil-kafiya"], pre=("wa",)),
  VERB("اذْهَبْ", "dhahaba", "amr"), VERB("فَصَلِّ", "salla", "amr-ilal", form="form-ii-verbs", g=["naqis-verbs"], pre=("fa",)), NOUN("اللَّيْلَةَ", "layla", "zarf", note=("، مُتَعَلِّقٌ بِـ«صَلِّ»", "; it hangs on «pray»", "; «salli»ye müteallik")), PREPT("إِلَى", "ila", HG("صَلِّ", "pray", "salli'ye")), NOUN("الْغَدِ", "ghad", "majr", by="إِلَى", p="،"),
  PART("فَإِنَّكَ", "inna", "الْفَاءُ لِلتَّعْلِيلِ، وَإِنَّ حَرْفُ تَوْكِيدٍ وَنَصْبٍ، وَالْكَافُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ فِي مَحَلِّ نَصْبٍ اسْمُهَا.", "The fa gives the reason; إِنَّ «indeed», and «you» its noun, in the seat of nasb.", "Fâ ta'lîl içindir; «inne» te'kîd harfi, kâf ismi, mahallen mansûb.", ["inna-wa-akhawatuha", "al-bariz-al-muttasil"], pre=("fa",), enc="كَ"),
  tok("سَتَذْكُرُ", "dhakara", "verb", ["thulathi-mujarrad-babs", "mudari-marfu"], "السِّينُ حَرْفُ اسْتِقْبَالٍ، وَتَذْكُرُ فِعْلٌ مُضَارِعٌ مَرْفُوعٌ وَعَلَامَةُ رَفْعِهِ الضَّمَّةُ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: أَنْتَ — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ «إِنَّ».",
      "The sīn points to the future; a present verb in raf' by the ḍamma, its doer the hidden «you»; the clause is the khabar of inna, in the seat of raf'.", "Sîn gelecek içindir; damme ile merfû muzâri, fâili gizli «ente»; cümle «inne»nin haberi, mahallen merfû.", segments=[seg("سَ", SIN_LEX, "part"), seg("تَذْكُرُ", "dhakara", "verb")]),
  AYYU("أَيُّ", "مَرْفُوعٌ بِالضَّمَّةِ مُبْتَدَأٌ", "in raf' by the ḍamma as the mubtadaʾ", "damme ile merfû mübtedâ"), NOUN("مَوْضِعٍ", "mawdi", "mi"),
  VERB("دَفَنْتَهُ", "dafana", "mta", enc="هُ", encref=ML, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ «أَيُّ»، وَجُمْلَةُ الِاسْتِفْهَامِ فِي مَحَلِّ نَصْبٍ مَفْعُولُ «تَذْكُرُ»", "; the clause is the khabar of «which», in the seat of raf'; the whole question is the object of «remember», in the seat of nasb", "; cümle «eyyü»nün haberi, mahallen merfû; soru cümlesi «tezküru»nün mef'ûlü, mahallen mansûb")),
  PRON_J("فِيهِ", "fi", "هِ", HG("دَفَنْتَ", "buried", "defente'ye"), ref=MW, p=".")]),
 SEN(8, "The man did so; and he had stood in prayer less than a quarter of the night when he remembered which place it was.", "Adam öyle yaptı; gecenin dörtte birinden az namaz kılmıştı ki hangi yer olduğunu hatırladı.",
 [VERB("فَفَعَلَ", "faala", "m", pre=("fa",), doer_after=True), NOUN("الرَّجُلُ", "rajul", "fail", p="،"), LAM(("fa",)), VERB("يَقُمْ", "qama", "uj", g=["hollow-verbs"], hid="هُوَ", ref=R), ILLA_H(),
  NOUN("أَقَلَّ", "aqall", "zarf", dipt="wasf", g=("ism-tafdil", "istithna-mufarragh"), note=("، نَابَ عَنِ الظَّرْفِ: زَمَنًا أَقَلَّ، مُتَعَلِّقٌ بِـ«يَقُمْ»", "; it stands for the adverb: «a time less than …», hanging on «stood»", "; zarfın yerine geçmiştir: «daha az bir zaman»; «yekum»a müteallik")),
  PREPT("مِنْ", "min", HG("أَقَلَّ", "less", "ekalle'ye")), NOUN("رُبُعِ", "rubu", "majr", by="مِنْ", mudaf=True), NOUN("اللَّيْلِ", "layl", "mi"),
  PART("حَتَّى", "hatta", "حَرْفُ ابْتِدَاءٍ وَغَايَةٍ مَبْنِيٌّ عَلَى السُّكُونِ، وَالْجُمْلَةُ بَعْدَهُ لَا مَحَلَّ لَهَا.", "حَتَّى «until, when», the letter that opens a clause and marks the limit; the clause after it has no seat.", "«Hattâ» — ibtidâ ve gâye harfi; sonraki cümlenin mahalli yoktur.", ["ila-hatta-fi-wal-ba-fil-kafiya"]),
  VERB("ذَكَرَ", "dhakara", "m", hid="هُوَ", ref=R), AYYU("أَيُّ", "مَرْفُوعٌ بِالضَّمَّةِ خَبَرٌ لِمُبْتَدَإٍ مَحْذُوفٍ، أَيْ: أَيُّ مَوْضِعٍ هُوَ — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ مَفْعُولُ «ذَكَرَ»", "in raf' by the ḍamma as the khabar of an omitted mubtadaʾ — «which place it was»; the clause is the object of «remembered», in the seat of nasb", "damme ile merfû, mahzûf mübtedânın haberi — «hangi yer olduğu»; cümle «zekera»nın mef'ûlü, mahallen mansûb"), NOUN("مَوْضِعٍ", "mawdi", "mi", p=".")]),
 SEN(9, "He came to Abū Ḥanīfa and told him.", "Ebû Hanîfe'ye geldi, ona haber verdi.",
 [VERB("فَجَاءَ", "jaa", "m", g=["hollow-verbs", "mahmuz-verbs"], hid="هُوَ", ref=R, pre=("fa",)), *BY_AH("إِلَى", "ila", HG("جَاءَ", "came", "câe'ye")), VERB("فَأَخْبَرَهُ", "akhbara", "m", form="form-iv-verbs", hid="هُوَ", ref=R, enc="هُ", encref=AH, pre=("fa",), p=".")]),
 SEN(10, "He said: I knew that Satan would not leave you to pray your night through without reminding you.", "Dedi ki: Şeytanın seni, hatırlatmadan bütün gece namaz kılmaya bırakmayacağını bilmiştim.",
 [QALA_HID(AH, pre=("fa",)), QAD(), VERB("عَلِمْتُ", "alima", "mtu", cl=MAQ), ANNA(cl=(" — وَالْمَصْدَرُ الْمُؤَوَّلُ سَدَّ مَسَدَّ مَفْعُولَيْ «عَلِمَ»", "; the maṣdar it makes stands for the two objects of «knew»", "; te'vîlî masdar «alime»nin iki mef'ûlünün yerini tutar")), NOUN("الشَّيْطَانَ", "shaytan", "isminna-anna"),
  LA(), VERB("يَدَعُكَ", "da-leave", "u", g=["mithal-verbs"], hid="هُوَ", ref=SHT, enc="كَ", encref=R, cl=KH_AN),
  VERB("تُصَلِّي", "salla", "uy", form="form-ii-verbs", g=["naqis-verbs", "al-hal-jumla-wa-rabituha"], hid="أَنْتَ", ref=R, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ مِنَ الْكَافِ", "; the clause is a ḥāl of «you», in the seat of nasb", "; cümle kâf'tan hâl, mahallen mansûb")),
  NOUN("لَيْلَتَكَ", "layla", "zarf", enc="كَ", ref=R), HATTA(HG("يَدَعُ", "leave", "yedeu'ya")), VERB("يُذَكِّرَكَ", "dhakkara", "ush", form="form-ii-verbs", hid="هُوَ", ref=SHT, enc="كَ", encref=R, p=".")]),
 SEN(11, "Alas for you! Why did you not finish your night, in thanks to Allah, exalted is He?", "Vah sana! Yüce Allah'a şükür olarak geceni tamamlasaydın ya!",
 [NOUN("وَيْحَكَ", "wayh", "mm", enc="كَ", ref=R, note=(" — بِفِعْلٍ مَحْذُوفٍ وُجُوبًا، وَهِيَ كَلِمَةُ تَرَحُّمٍ وَعِتَابٍ", " — of a verb always left out: a word of pity and reproach", " — fiili vücûben mahzûf; acıma ve sitem sözü"), p="،"),
  PART("فَهَلَّا", "halla", "حَرْفُ تَنْدِيمٍ وَتَحْضِيضٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "هَلَّا with a past verb: «why did you not …?», a reproach for what was let go.", "«Hellâ» — mâzî ile: «… -seydin ya!», kaçırılan şey için sitem.", ["al-tahdid-wa-qad-wal-istifham-fil-kafiya"], pre=("fa",)),
  VERB("أَتْمَمْتَ", "atamma", "mta", form="form-iv-verbs", g=["doubled-verbs"]), NOUN("لَيْلَتَكَ", "layla", "maful", enc="كَ", ref=R), NOUN("شُكْرًا", "shukr", "maflah"),
  tok("لِلَّهِ", "li", "prep", ["huruf-jarr"], "اللَّامُ حَرْفُ جَرٍّ، وَلَفْظُ الْجَلَالَةِ اسْمٌ مَجْرُورٌ بِالْكَسْرَةِ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«شُكْرًا».", "The lam is a jarr letter; the name of God is in jarr by the kasra; the phrase hangs on «thanks».", "Lâm cer harfi; lafza-i celâl kesre ile mecrûr; câr-mecrûr «şükran»a müteallik.", segments=[seg("لِ", "li", "prep"), seg("لَّهِ", "allah", "propn")]),
  TAALA(p="؟")]),
]
CHAPS = [S1]
NEW, V = new_of(CHAPS)
GLOSS_HERE = {
 "fiqh": ("fiqh: the knowledge of the law's rulings", "fıkıh: şer'î hükümlerin bilgisi"),
 "ihtala": ("to find a device, a lawful way out", "çare bulmak, meşrû bir çıkış yolu aramak"),
 "dhakara": ("to remember", "hatırlamak"), "waqaa": ("to fall; (with ʿalā) to come upon, to find", "düşmek; (عَلَى ile) rastlamak, bulmak"),
 "salla": ("to pray, to perform the prayer", "namaz kılmak"),
 "ahmad": ("Aḥmad — here Aḥmad ibn Muḥammad al-Ṣayrafī, al-Ṣaymarī's teacher", "Ahmed — burada Saymerî'nin hocası Ahmed b. Muhammed es-Sayrafî"),
 "ali": ("ʿAlī — here ʿAlī ibn ʿAmr al-Ḥarīrī, a transmitter", "Ali — burada râvî Ali b. Amr el-Harîrî"),
 "hariri": ("al-Ḥarīrī — a nisba (silk); here of the transmitter ʿAlī ibn ʿAmr", "el-Harîrî — nisbe (ipek); burada râvî Ali b. Amr'ın nisbesi"),
 "qasim": ("al-Qāsim — in the kunya of Abū al-Qāsim ibn Kaʾs al-Nakhaʿī, the judge", "el-Kāsım — Kadı Ebü'l-Kāsım b. Ke's en-Nehaî'nin künyesinde"),
 "hasan-name": ("al-Ḥasan — here al-Ḥasan ibn Ziyād al-Luʾluʾī (d. 204), Abū Ḥanīfa's companion", "el-Hasan — burada Ebû Hanîfe'nin öğrencisi Hasan b. Ziyâd el-Lü'lüî (ö. 204)"),
 "ziyad-name": ("Ziyād — here the father of al-Ḥasan ibn Ziyād", "Ziyâd — burada Hasan b. Ziyâd'ın babası"),
}
MANIFEST = manifest_fiqh(SLUG, "saymari", 3, {"ar": "الْمَالُ الْمَدْفُونُ", "en": "The Buried Money", "tr": "Gömülen Mal"},
 {"en": "A man has forgotten where he buried his money. Abū Ḥanīfa tells him to pray all night, and says why it worked", "tr": "Bir adam malını nereye gömdüğünü unutmuştur. Ebû Hanîfe ona bütün gece namaz kılmasını söyler ve bunun neden işe yaradığını açıklar"},
 ("ص ٣٩، تَحْتَ «ذِكْرِ الْمَسَائِلِ الْمُسْتَحْسَنَةِ مِنِ اسْتِخْرَاجِ أَبِي حَنِيفَةَ»", "p. 39 (Shamela p. 25), under «the fine questions Abū Ḥanīfa solved»", "s. 39 (Şâmile s. 25), «Ebû Hanîfe'nin çözdüğü güzel meseleler» başlığı altında"),
 ("خَبَرٌ وَاحِدٌ تَامٌّ بِإِسْنَادِهِ، مِنْ «أَخْبَرَنَا أَبُو عَبْدِ اللهِ أَحْمَدُ» إِلَى «شُكْرًا لِلَّهِ تَعَالَى»", "one report whole, with its isnād, from «Abū ʿAbd Allāh Aḥmad told us» to «in thanks to Allah, exalted is He»", "isnadıyla birlikte tam bir haber, «Bize Ebû Abdullah Ahmed haber verdi»den «Allah'a şükür olarak»a kadar"),
 kind="story", printed="part", spelt=[("احْمَد", "أَحْمَدُ"), ("ان", "أَنَّ")],
 hoca=[("the names «نمر بن جدار» and «ابن كأس» are vowelled Namir ibn Jidār and Ibn Kaʾs as the letters stand; the print has misprints", "«نمر بن جدار» ve «ابن كأس» adları harflerine göre Nemir b. Cidâr ve İbn Ke's harekelenmiştir; baskıda dizgi hataları vardır"),
       ("«يذكرك» is read يُذَكِّرَكَ (Form II); يُذْكِرَكَ (Form IV) is possible", "«يذكرك» kelimesi يُذَكِّرَكَ (II. bâb) okunmuştur; يُذْكِرَكَ (IV. bâb) da mümkündür"),
       ("«أي موضع دفنه» is read in nasb as an adverb, «أي موضع دفنته فيه» and «ذكر أي موضع» in raf'", "«أي موضع دفنه» zarf olarak mansûb, «أي موضع دفنته فيه» ve «ذكر أي موضع» merfû okunmuştur")])
finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE=GLOSS_HERE, V_NEW=V)
