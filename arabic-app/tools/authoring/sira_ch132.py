"""al-Nadwī, al-Sīra al-Nabawiyya — chapter 132: «مبعثه صلى الله عليه وسلم», Shamela pp. 171–172, printed pp. 180–181: al-Nadwī's own
heading «مبعثه- صلى الله عليه وسلم-:» and the whole of its section — the promised day in Ramaḍān, the angel at Ḥirāʾ, «اقرأ» three times
with the Prophet's own words («فأخذني فغطّني …», ʿĀʾisha's ḥadīth, al-Bukhārī no. 3), al-ʿAlaq 96:1–5 as the print gives it, and the
paragraph that closes the section on p. 172 («وكان ذلك أوّل يوم من أيام النبوّة، وأول وحي من القرآن»). His next heading is «في بيت
خديجة- رضي الله عنها-:» (chapter 133). v373-SRC, round 6.

The print's own marks: the e-text carries only the shadda in al-Nadwī's prose (kept; every other vowel is ours) and prints the Qurʾān
vowelled — those vowels are KEPT, completed in the house way only (the fatḥa before a long alif: «الْإِنْسانَ» → «الْإِنْسَانَ», «ما» →
«مَا»). The editor's verse locator «[العلق: ١- ٥]» (his square brackets, as his preface says) and the footnote marks «٣» «٤» «١» are
another man's and are not shown; the numerals of al-Nadwī's date gloss and the verse numbers ride as printed (no tokens)."""
from sira_common import *

N_ = 132
TITLE = {"ar": "مَبْعَثُهُ صَلَّى اللهُ عَلَيْهِ وَسَلَّمَ",
         "en": "His Mission (peace and blessings be upon him)",
         "tr": "Peygamberliğinin Başlaması (sallallâhu aleyhi ve sellem)"}
META = {"pages": "180–181", "en": "the promised day came in Ramaḍān, in his forty-first year; the angel came to him at Ḥirāʾ and said «Read!», and he said «I am not one who reads»; three times the angel pressed him and let him go, then gave him the first five verses of al-ʿAlaq — the first day of prophethood and the first revelation of the Qurʾān (s1–s9)",
        "tr": "vaadedilen gün Ramazan'da, kırk birinci yaşında geldi; melek Hirâ'da ona gelip «Oku!» dedi, o da «Ben okuma bilen biri değilim» dedi; melek onu üç kez sıkıp bıraktı, sonra Alak sûresinin ilk beş âyetini getirdi — nübüvvetin ilk günü ve Kur'an'ın ilk vahyi (s1–s9)"}
HOCA = [("ch. 132 s1: «وَكَانَ فِي إِحْدَى الْمَرَّاتِ إِذْ جَاءَهُ …» — «كَانَ» read as the defective verb, its noun the hidden «he» (the Prophet) and the phrase its predicate, «إِذْ» the إِذْ of surprise (a particle for some, an adverb for others); «كَانَ» complete («it happened») is also read",
         "Bölüm 132 s1: «ve kâne fî ihde'l-merrât iz câehû …» — «kâne» nâkıs okundu, ismi gizli «hüve» (Peygamber), haberi câr-mecrûr; «iz» müfâcee «iz»i (kimine göre harf, kimine göre zarf); tam «kâne» («oldu») de okunur"),
        ("ch. 132 s2: al-Nadwī's date gloss «(١٧ مِنْ رَمَضَانَ، فِي السَّنَةِ الْحَادِيَةِ وَالْأَرْبَعِينَ مِنْ مِيلَادِهِ، الْمُوَافِقِ ٦ أُغُسْطُسَ ٦١٠ م)» — the numeral «١٧» read as a badal of «رَمَضَانَ» (the seventeenth day, built), and so «الْمُوَافِقِ» in jarr as its adjective; read as a separate clause («هُوَ ١٧ …») it is «الْمُوَافِقُ»; «أُغُسْطُسَ» (a Roman month, foreign: a diptote) vowelled by us",
         "Bölüm 132 s2: Nedvî'nin tarih açıklaması «(١٧ min Ramazân …, el-muvâfiki ٦ Ağustos ٦١٠ m)» — «١٧» rakamı «Ramazân»dan bedel (on yedinci gün, mebnî) okundu, «el-muvâfik» de onun sıfatı olarak mecrûr; ayrı cümle («hüve ١٧ …») okunursa «el-muvâfiku» olur; «Uğustus» (Rûmî ay adı, a'cemî: gayr-i munsarif) harekesi bizim"),
        ("ch. 132 s3–s5: «بِقَارِىءٍ» — the print's old spelling of «بِقَارِئٍ» (the hamza written after a dotless ya, as «بُدِىءَ» in ch. 131), its letters kept; «مَا أَنَا بِقَارِئٍ» read with «مَا» the Ḥijāzī negation, «أَنَا» its noun and «قَارِئٍ» its predicate after the extra bāʾ («I am not one who reads»); «مَا» as the question («what shall I read?») is also explained in the commentaries",
         "Bölüm 132 s3–s5: «bi-kâriin» — baskının «bi-kâriin»i noktasız yâdan sonra hemzeyle yazan eski imlâsı (131. bölümdeki «büdie» gibi), harfleri korundu; «mâ ene bi-kâriin»de «mâ» Hicâzî nefy, «ene» ismi, «kâriin» zâid bâdan sonra haberi («ben okuma bilen biri değilim»); şerhlerde «mâ»nın soru («ne okuyayım?») olduğu da anlatılır"),
        ("ch. 132 s4–s5: «حَتَّى بَلَغَ مِنِّي الْجَهْدُ» — «الْجَهْدُ» the doer (the strain reached its utmost in me); the ḥadīth is also read «الْجَهْدَ» (he — the angel — reached the utmost of my strength), and «الْجُهْدُ» with ḍamma; the print leaves it bare",
         "Bölüm 132 s4–s5: «hattâ beleğa minni'l-cehdu» — «el-cehdu» fâil (zorlanma bende son haddine vardı); hadis «el-cehde» (melek gücümün sonuna vardı) ve «el-cuhdu» şeklinde de okunur; baskı harekesiz bırakır"),
        ("ch. 132 s4: the Prophet's words open with the print's «… «فَأَخَذَنِي» and the print sets no closing mark before the verses; the opening mark is kept as printed and none is added", "Bölüm 132 s4: Peygamber'in sözleri baskının «… «fe-ehazenî» işaretiyle açılır, âyetlerden önce kapanış işareti yoktur; açılış işareti basıldığı gibi korundu, yenisi eklenmedi"),
        ("ch. 132 s7–s8: al-ʿAlaq 96:1–5 — «بِاسْمِ رَبِّكَ» read as an omitted ḥāl («beginning with the name of your Lord», al-ʿUkbarī, al-Tibyān; the extra bāʾ is his other reading); «الَّذِي خَلَقَ» an adjective of «رَبِّكَ» (al-Naḥḥās); the second «خَلَقَ» and the second «عَلَّمَ» read as a badal of the relative clause before them; «وَرَبُّكَ الْأَكْرَمُ» a mubtadaʾ and its predicate in the place of a ḥāl (Makkī, Mushkil); «الَّذِي عَلَّمَ بِالْقَلَمِ» an adjective of «رَبُّكَ» (al-Naḥḥās: «نعت للذي الأول»), a second predicate also read; «الْإِنْسَانَ مَا لَمْ يَعْلَمْ» the two objects (al-Naḥḥās)",
         "Bölüm 132 s7–s8: Alak 96:1–5 — «bi-ismi rabbike» mahzûf hâl okundu («Rabbinin adıyla başlayarak», Ukberî, et-Tibyân; zâid bâ onun diğer okuyuşudur); «ellezî halaka» «rabbike»nin sıfatı (Nehhâs); ikinci «halaka» ve ikinci «allema» önceki sıla cümlesinden bedel okundu; «ve rabbüke'l-ekram» mübtedâ-haber, hâl yerinde (Mekkî, Müşkil); «ellezî alleme bi'l-kalem» «rabbüke»nin sıfatı (Nehhâs: «نعت للذي الأول»), ikinci haber de okunur; «el-insâne mâ lem ya'lem» iki mef'ûl (Nehhâs)")]
LEFT = [("ch. 132: the editor's verse locator «[العلق: ١- ٥]» after the verses (his square brackets) and the footnote marks «٣» «٤» (p. 171) and «١» (p. 172) with his notes are not al-Nadwī's and are left out; the numerals «١٧», «٦», «٦١٠ م» of al-Nadwī's own date gloss and the verse numbers «(١)» … «(٤)» ride as printed (no tokens: numerals and the abbreviation of «ميلادية»)",
         "Bölüm 132: âyetlerden sonraki naşirin âyet künyesi «[العلق: ١- ٥]» (köşeli parantezleri) ile «٣» «٤» (s. 171) ve «١» (s. 172) dipnot işaretleri ve notları Nedvî'nin değildir, alınmadı; Nedvî'nin kendi tarih açıklamasındaki «١٧», «٦», «٦١٠ م» rakamları ve «(١)» … «(٤)» âyet numaraları basıldığı gibi durur (token değil: rakam ve «mîlâdiyye» kısaltması)")]

KANA_AR = "فِعْلٌ مَاضٍ نَاقِصٌ مَبْنِيٌّ عَلَى الْفَتْحِ"
IMP = lambda p=None, tail=("", "", ""), pre_q=False: T("اقْرَأْ", "qaraa", "verb", (["al-iqtibas-wal-tadmin"] if pre_q else []) + ["al-amr-wa-wujuhuh", "mahmuz-verbs"],
    "فِعْلُ أَمْرٍ مَبْنِيٌّ عَلَى السُّكُونِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ وُجُوبًا تَقْدِيرُهُ: أَنْتَ" + tail[0] + ".",
    "An imperative «read!», built on sukūn; its doer the hidden «you»" + tail[1] + ".", "Emir «oku!», sükûn üzere mebnî; fâili gizli «ente»" + tail[2] + ".", p=p)
MAQUL = (" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ مَقُولُ الْقَوْلِ", " — the clause is what is said, in the seat of nasb", " — cümle mekûlü'l-kavl, mahallen mansûb")
def QALA(who, p=":", pre=False):
    ar = ("الْفَاءُ عَاطِفَةٌ، وَقَالَ " if pre else "") + "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى " + who[0] + "."
    en = ("The fa conjoins; " if pre else "") + "a past verb «said»; its doer the hidden «he» (" + who[1] + ")."
    tr = ("Fâ atıf; " if pre else "") + "mâzî «dedi»; fâili gizli «hüve» (" + who[2] + ")."
    return T("فَقَالَ" if pre else "قَالَ", "qala", "verb", ["hollow-verbs"] + (["atf-nasaq"] if pre else []), ar, en[0].upper() + en[1:], tr, p=p, pre=("fa",) if pre else ())
MALAK = ("الْمَلَكِ", "the angel", "melek")
NABI = ("النَّبِيِّ", "the Prophet", "Peygamber")
def MA_ANA(p="،"):
    return [T("مَا", "ma-hijaziyya", "part", ["ma-la-mushabbaha"], "«مَا» نَافِيَةٌ تَعْمَلُ عَمَلَ «لَيْسَ» (الْحِجَازِيَّةُ)، حَرْفٌ مَبْنِيٌّ عَلَى السُّكُونِ.",
              "«not» — the negation that governs like «لَيْسَ» (the Ḥijāzī mā).", "«Mâ» — «leyse» gibi amel eden nefy (Hicâzî mâ)."),
            T("أَنَا", "ana", "pron", ["ma-la-mushabbaha", "al-mabni-wal-mudmar"], "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ اسْمُ «مَا».",
              "«I» — a detached pronoun, built, in the seat of raf' as the noun of mā.", "«Ene» — munfasıl zamir, mebnî, mahallen merfû «mâ»nın ismi."),
            T("بِقَارِىءٍ", "bi", "prep", ["ma-la-mushabbaha", "huruf-al-ziyada-fil-kafiya", "ism-fail"],
              "الْبَاءُ حَرْفُ جَرٍّ زَائِدٌ، وَقَارِىءٍ مَجْرُورٌ لَفْظًا بِالْبَاءِ الزَّائِدَةِ مَنْصُوبٌ مَحَلًّا خَبَرُ «مَا»" + MAQUL[0] + "؛ وَرُسِمَ «قَارِىءٍ» عَلَى الرَّسْمِ الْقَدِيمِ لِـ«قَارِئٍ».",
              "The extra ba; «one who reads» is in jarr by it in form and in nasb in its seat as the predicate of mā" + MAQUL[1] + "; «قَارِىءٍ» is the old spelling of قَارِئٍ.",
              "Zâid bâ; «kâriin» lafzen zâid bâ ile mecrûr, mahallen mansûb «mâ»nın haberi" + MAQUL[2] + "; «kâriin» eski imlâdır.", p=p, pre=("bi",), s="qari-reader", spos="noun")]
def AKHADHANI():
    return T("فَأَخَذَنِي", "akhadha", "verb", ["atf-nasaq", "ya-al-mutakallim", "maful-bihi"],
             "الْفَاءُ عَاطِفَةٌ، وَأَخَذَ فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى الْمَلَكِ، وَالنُّونُ لِلْوِقَايَةِ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ.",
             "The fa conjoins; «he took (hold of) me» — a past verb; its doer the hidden «he» (the angel); the nūn of protection, and the speaker's ya the object.",
             "Fâ atıf; «beni tuttu» — mâzî; fâili gizli «hüve» (melek); vikâye nûnu, mütekellim yâsı mef'ûlün bih.", pre=("fa",), enc="نِي")
def GHATTANI(p=None):
    return T("فَغَطَّنِي", "ghatta", "verb", ["atf-nasaq", "doubled-verbs", "ya-al-mutakallim", "maful-bihi"],
             "الْفَاءُ عَاطِفَةٌ، وَغَطَّ فِعْلٌ مَاضٍ مُضَاعَفٌ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى الْمَلَكِ، وَالنُّونُ لِلْوِقَايَةِ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ.",
             "The fa conjoins; «and pressed me hard» — a doubled past verb; its doer the hidden «he» (the angel); the nūn of protection, and the speaker's ya the object.",
             "Fâ atıf; «ve beni sıkıca sıktı» — muzâaf mâzî; fâili gizli «hüve» (melek); vikâye nûnu, mütekellim yâsı mef'ûlün bih.", p=p, pre=("fa",), enc="نِي")
def HATTA_BALAGHA():
    return [T("حَتَّى", "hatta", "part", ["ila-hatta-fi-wal-ba-fil-kafiya"], "حَرْفُ غَايَةٍ وَابْتِدَاءٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "حَتَّى «until», a particle of the limit opening a clause.", "«Hattâ» — gâye ve ibtidâ harfi."),
            T("بَلَغَ", "balagha", "verb", ["thulathi-mujarrad-babs"], "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ — وَالْجُمْلَةُ بَعْدَ «حَتَّى» ابْتِدَائِيَّةٌ لَا مَحَلَّ لَهَا.",
              "A past verb «reached» — the clause after ḥattā opens anew and has no seat.", "Mâzî «vardı» — «hattâ»dan sonraki cümle ibtidâiyye, mahalli yoktur."),
            T("مِنِّي", "min", "prep", ["huruf-jarr", "ya-al-mutakallim", "al-bariz-al-muttasil"],
              "«مِنْ» حَرْفُ جَرٍّ، وَالنُّونُ لِلْوِقَايَةِ أُدْغِمَتْ فِي نُونِ «مِنْ»، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ جَرٍّ — وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«بَلَغَ».",
              "مِنْ «from» with the nūn of protection merged into its own nūn and the speaker's ya in the seat of jarr — the phrase hangs on «reached»: «in me».",
              "«Min» cer harfi, vikâye nûnu onun nûnuna idgâm edildi, mütekellim yâsı mahallen mecrûr — câr-mecrûr «beleğa»ya müteallik: «bende»."),
            T("الْجَهْدُ", "juhd", "noun", ["fail"], "فَاعِلٌ مَرْفُوعٌ بِالضَّمَّةِ.", "The doer, in raf': «the strain» (it reached its utmost in me).", "Fâil, merfû: «zorlanma» (bende son haddine vardı).", p="،")]
def THUMMA_ARSALANI():
    return [T("ثُمَّ", "thumma", "part", ["atf-nasaq"], "حَرْفُ عَطْفٍ لِلتَّرْتِيبِ مَعَ التَّرَاخِي.", "ثُمَّ «then», a conjunction of order with an interval.", "«Sümme» — terâhî ile tertîb bildiren atıf harfi."),
            T("أَرْسَلَنِي", "arsala", "verb", ["form-iv-verbs", "ya-al-mutakallim", "maful-bihi"],
              "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى الْمَلَكِ، وَالنُّونُ لِلْوِقَايَةِ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ.",
              "A past verb «he let me go»; its doer the hidden «he» (the angel); the nūn of protection, and the speaker's ya the object.",
              "Mâzî «beni bıraktı»; fâili gizli «hüve» (melek); vikâye nûnu, mütekellim yâsı mef'ûlün bih.", p="،", enc="نِي")]
def FAQULTU():
    return T("فَقُلْتُ", "qala", "verb", ["atf-nasaq", "hollow-verbs", "fail"],
             "الْفَاءُ عَاطِفَةٌ، وَقُلْتُ فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى السُّكُونِ لِاتِّصَالِهِ بِتَاءِ الْفَاعِلِ، وَحُذِفَتْ عَيْنُهُ لِالْتِقَاءِ السَّاكِنَيْنِ، وَالتَّاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ رَفْعٍ فَاعِلٌ.",
             "The fa conjoins; «I said» — a past verb built on sukūn before the doer's ta (its middle letter dropped where two quiescents met); the ta «I» is the doer.",
             "Fâ atıf; «dedim» — fâil tâsına bitiştiği için sükûn üzere mebnî mâzî (iki sâkin buluşunca aynı düştü); tâ «ben» fâil.", p=":", pre=("fa",))
def IMP_Q(p="،"):
    return IMP(p=p, tail=MAQUL)

S = [
 SEN(1, "And on one of those times there came to him the day promised for his mission;", "Ve bir defasında, risaleti için vaadedilen gün ona geldi;",
 [T("وَكَانَ", "kana", "verb", ["kana-wa-akhawatuha", "hollow-verbs"], "الْوَاوُ اسْتِئْنَافِيَّةٌ، وَكَانَ " + KANA_AR + "، وَاسْمُهُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى النَّبِيِّ.",
    "The waw resumes; the defective past verb «was»; its noun the hidden «he» (the Prophet).", "Vâv isti'nâf içindir; nâkıs mâzî «idi»; ismi gizli «hüve» (Peygamber).", pre=("wa",)),
  P_("فِي", "fi", "on", "-de"),
  T("إِحْدَى", "ihda", "noun", ["huruf-jarr", "idafa-definiteness", "ism-maqsur-manqus"], "مَجْرُورٌ بِـ«فِي» وَعَلَامَةُ جَرِّهِ الْكَسْرَةُ الْمُقَدَّرَةُ عَلَى الْأَلِفِ لِلتَّعَذُّرِ، مُضَافٌ" + J("بِمَحْذُوفٍ خَبَرِ «كَانَ»") + ".",
    "In jarr after fī by a kasra estimated on the alif, annexed: «one of» — the phrase stands for the omitted predicate of kāna.", "«Fî» ile elif üzerinde takdîrî kesreyle mecrûr, muzâf: «birinde» — câr-mecrûr kâne'nin mahzûf haberine müteallik."),
  MI("الْمَرَّاتِ", "marra-once", "the times", "defalar"),
  T("إِذْ", "idh", "noun", ["al-ghayat-wa-baqiyyat-al-zuruf-al-mabniyya", "al-kinayat-wal-zuruf-al-mabniyya"], "إِذْ لِلْمُفَاجَأَةِ، مَبْنِيٌّ عَلَى السُّكُونِ: حَرْفٌ لَا مَحَلَّ لَهُ عِنْدَ قَوْمٍ، وَظَرْفٌ عِنْدَ آخَرِينَ.",
    "The إِذْ of surprise («when, all at once»), built on sukūn — a particle with no seat for some grammarians, an adverb for others.", "Müfâcee «iz»i («derken»), sükûn üzere mebnî — kimine göre mahalli olmayan harf, kimine göre zarf."),
  T("جَاءَهُ", "jaa", "verb", ["hollow-verbs", "mahmuz-verbs", "al-bariz-al-muttasil", "maful-bihi"], "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ مُقَدَّمٌ، يَعُودُ عَلَى النَّبِيِّ.",
    "A past verb «came (to) him»; the attached «him» (the Prophet) is the object put first.", "Mâzî «ona geldi»; bitişik zamir (Peygamber) öne alınmış mef'ûlün bih.", enc="هُ"),
  T("الْيَوْمُ", "yawm", "noun", ["fail"], "فَاعِلٌ مُؤَخَّرٌ مَرْفُوعٌ بِالضَّمَّةِ.", "The doer, put last, in raf': «the day».", "Sonraya bırakılmış fâil, merfû: «gün»."),
  NA("الْمَوْعُودُ", "mawud", "الْيَوْمُ", "raf", ("the day", "promised"), ("gün", "vaadedilen"), g=("ism-maful",)),
  T("لِبِعْثَتِهِ", "li", "prep", ["huruf-jarr", "idafa-definiteness", "al-bariz-al-muttasil"], "اللَّامُ حَرْفُ جَرٍّ، وَبِعْثَةِ مَجْرُورٌ بِاللَّامِ وَعَلَامَةُ جَرِّهِ الْكَسْرَةُ، مُضَافٌ، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ" + J("بِـ«الْمَوْعُودُ»") + ".",
    "The lam «for», a jarr letter; «his mission» in jarr, annexed to the pronoun — the phrase hangs on «promised».", "Lâm cer harfi; «bi'set» mecrûr, zamire muzâf — câr-mecrûr «el-mev'ûd»a müteallik: «risaleti için».", p="،", pre=("li",), enc="هِ", s="bitha", spos="noun")]),
 SEN(2, "that was in Ramaḍān (the 17th of Ramaḍān, in the forty-first year from his birth, corresponding to 6 August 610 CE), in wakefulness and full awareness;", "bu, Ramazan'da (Ramazan'ın 17'si, doğumunun kırk birinci yılı, 6 Ağustos 610'a denk gelen gün), uyanıkken ve tam bir şuurla oldu;",
 [T("وَكَانَ", "kana", "verb", ["kana-wa-akhawatuha", "hollow-verbs"], "الْوَاوُ اسْتِئْنَافِيَّةٌ، وَكَانَ " + KANA_AR + ".", "The waw resumes; the defective past verb «was».", "Vâv isti'nâf içindir; nâkıs mâzî «idi».", pre=("wa",)),
  T("ذٰلِكَ", "dhalika", "pron", ["asma-al-ishara-wa-sighuha", "kana-wa-akhawatuha"], "اسْمُ إِشَارَةٍ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ اسْمُ «كَانَ»، وَاللَّامُ لِلْبُعْدِ، وَالْكَافُ لِلْخِطَابِ.",
    "«That», a demonstrative, built, in the seat of raf' as the noun of kāna.", "«Zâlike» işaret ismi, mebnî, mahallen merfû kâne'nin ismi."),
  P_("فِي", "fi", "in", "-de"),
  T("رَمَضَانَ", "ramadan", "propn", ["huruf-jarr", "mamnu-min-sarf"], "مَجْرُورٌ بِـ«فِي» وَعَلَامَةُ جَرِّهِ الْفَتْحَةُ نِيَابَةً عَنِ الْكَسْرَةِ لِأَنَّهُ مَمْنُوعٌ مِنَ الصَّرْفِ لِلْعَلَمِيَّةِ وَزِيَادَةِ الْأَلِفِ وَالنُّونِ" + J("بِمَحْذُوفٍ خَبَرِ «كَانَ»") + " — وَالْعَدَدُ الْمَكْتُوبُ بِالْأَرْقَامِ بَعْدَهُ فِي الْقَوْسَيْنِ (١٧: السَّابِعَ عَشَرَ) بَدَلٌ مِنْهُ.",
    "In jarr after fī by the fatḥa standing for the kasra (a diptote: a proper name with the added alif and nūn): «Ramaḍān» — the phrase stands for the predicate of kāna; the numeral in the brackets after it (17: the seventeenth) is a badal of it.",
    "«Fî» ile kesre yerine fetha ile mecrûr (alemiyyet ve elif-nûn ziyadesi: gayr-i munsarif): «Ramazân» — câr-mecrûr kâne'nin mahzûf haberine müteallik; parantezdeki rakam (١٧: on yedinci) ondan bedeldir.", p=" (١٧"),
  P_("مِنْ", "min", "of", "-den"),
  T("رَمَضَانَ", "ramadan", "propn", ["huruf-jarr", "mamnu-min-sarf"], "مَجْرُورٌ بِـ«مِنْ» وَعَلَامَةُ جَرِّهِ الْفَتْحَةُ نِيَابَةً عَنِ الْكَسْرَةِ لِأَنَّهُ مَمْنُوعٌ مِنَ الصَّرْفِ" + J("بِمَحْذُوفٍ نَعْتٍ لِلْعَدَدِ قَبْلَهُ") + ".",
    "In jarr after min by the fatḥa standing for the kasra (a diptote) — the phrase stands for an omitted adjective of the numeral before it: «(the 17th) of Ramaḍān».", "«Min» ile kesre yerine fetha ile mecrûr (gayr-i munsarif) — câr-mecrûr önceki rakamın mahzûf sıfatına müteallik: «Ramazân'ın (17'si)».", p="،"),
  P_("فِي", "fi", "in", "-de"),
  MJ("السَّنَةِ", "sana", "فِي", ("بِمَحْذُوفٍ نَعْتٍ ثَانٍ لِلْعَدَدِ", "an omitted second adjective of the numeral", "rakamın mahzûf ikinci sıfatına"), "the year", ("yıl", "fî")),
  NA("الْحَادِيَةِ", "hadi-ordinal", "السَّنَةِ", "jarr", ("the year", "first (of forty-one)"), ("yıl", "birinci (kırk birinci)"), g=("asma-al-adad-fil-kafiya",)),
  T("وَالْأَرْبَعِينَ", "arbaun", "noun", ["atf-nasaq", "asma-al-adad-fil-kafiya", "jam-mudhakkar-salim"], "الْوَاوُ عَاطِفَةٌ، وَالْأَرْبَعِينَ مَعْطُوفٌ عَلَى «الْحَادِيَةِ» مَجْرُورٌ وَعَلَامَةُ جَرِّهِ الْيَاءُ لِأَنَّهُ مُلْحَقٌ بِجَمْعِ الْمُذَكَّرِ السَّالِمِ.",
    "The waw conjoins; «and forty» is conjoined to «first», in jarr by the ya (a noun treated like the sound masculine plural): «the forty-first».", "Vâv atıf; «el-erbaîn» «el-hâdiye»ye ma'tûf, yâ ile mecrûr (cem-i müzekker-i sâlime mülhak): «kırk birinci».", pre=("wa",)),
  P_("مِنْ", "min", "from", "-den"),
  MJ("مِيلَادِهِ", "milad", "مِنْ", ("بِمَحْذُوفٍ نَعْتٍ لِـ«السَّنَةِ»", "an omitted adjective of «the year»", "«es-sene»nin mahzûf sıfatına"), "his birth", ("doğumu", "min"), p="،", enc="هِ"),
  T("الْمُوَافِقِ", "muwafiq", "noun", ["naat-sifa", "ism-fail", "idafa-definiteness"], "نَعْتٌ لِلْعَدَدِ «١٧» (أَيِ: الْيَوْمِ السَّابِعَ عَشَرَ) مَجْرُورٌ بِالْكَسْرَةِ تَبَعًا لِمَحَلِّهِ، مُضَافٌ، وَالْعَدَدُ «٦» بَعْدَهُ مُضَافٌ إِلَيْهِ.",
    "An adjective of the numeral 17 (the seventeenth day), in jarr after its seat, annexed — the numeral 6 after it is its second term: «corresponding to (the 6th of)».", "«١٧» rakamının (on yedinci gün) sıfatı, mahalline tâbi olarak mecrûr, muzâf — sonraki «٦» rakamı muzâfun ileyh: «(6'sına) denk gelen».", p=" ٦"),
  T("أُغُسْطُسَ", "ughustus", "propn", ["idafa-definiteness", "mamnu-min-sarf"], "مُضَافٌ إِلَيْهِ لِلْعَدَدِ «٦» قَبْلَهُ مَجْرُورٌ وَعَلَامَةُ جَرِّهِ الْفَتْحَةُ نِيَابَةً عَنِ الْكَسْرَةِ لِأَنَّهُ مَمْنُوعٌ مِنَ الصَّرْفِ لِلْعَلَمِيَّةِ وَالْعُجْمَةِ — اسْمُ شَهْرٍ رُومِيٍّ.",
    "The second term of the numeral 6 before it, in jarr by the fatḥa standing for the kasra (a diptote: a foreign proper name): «August», a Roman month.", "Önceki «٦» rakamının muzâfun ileyhi, kesre yerine fetha ile mecrûr (alemiyyet ve ucmet: gayr-i munsarif): «Ağustos», bir Rûmî ay.", p=" ٦١٠ م)"),
  P_("فِي", "fi", "in", "-de"),
  MJ("يَقَظَةٍ", "yaqaza", "فِي", ("بِمَحْذُوفٍ خَبَرٍ ثَانٍ لِـ«كَانَ»", "an omitted second predicate of kāna", "kâne'nin mahzûf ikinci haberine"), "wakefulness", ("uyanıklık", "fî")),
  ATF("وَوَعْيٍ", "wai-awareness", ("يَقَظَةٍ", "wakefulness", "uyanıklık"), "jarr", "and awareness", "ve şuur", p="،")]),
 SEN(3, "and the angel came to him while he was at Ḥirāʾ, and said: «Read!» He said: «I am not one who reads»,", "melek, o Hirâ'da iken ona geldi ve «Oku!» dedi. O: «Ben okuma bilen biri değilim» dedi;",
 [T("فَجَاءَهُ", "jaa", "verb", ["atf-nasaq", "hollow-verbs", "mahmuz-verbs", "al-bariz-al-muttasil", "maful-bihi"], "الْفَاءُ عَاطِفَةٌ، وَجَاءَ فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ مُقَدَّمٌ، يَعُودُ عَلَى النَّبِيِّ.",
    "The fa conjoins; «came (to) him» — a past verb; the attached «him» (the Prophet) is the object put first.", "Fâ atıf; «ona geldi» — mâzî; bitişik zamir (Peygamber) öne alınmış mef'ûlün bih.", pre=("fa",), enc="هُ"),
  T("الْمَلَكُ", "malak", "noun", ["fail"], "فَاعِلٌ مُؤَخَّرٌ مَرْفُوعٌ بِالضَّمَّةِ.", "The doer, put last, in raf': «the angel».", "Sonraya bırakılmış fâil, merfû: «melek»."),
  T("وَهُوَ", "huwa", "pron", ["al-hal-jumla-wa-rabituha", "anwa-al-waw", "al-mabni-wal-mudmar"], "الْوَاوُ حَالِيَّةٌ، وَهُوَ ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ، يَعُودُ عَلَى النَّبِيِّ.",
    "The waw of the state; «he» (the Prophet), a detached pronoun, built, in the seat of raf' as the mubtadaʾ.", "Hâl vâvı; «hüve» (Peygamber) munfasıl zamir, mebnî, mahallen merfû mübtedâ.", pre=("wa",)),
  T("بِحِرَاءٍ", "bi", "prep", ["huruf-jarr", "al-hal-jumla-wa-rabituha"], "الْبَاءُ حَرْفُ جَرٍّ بِمَعْنَى «فِي»، وَحِرَاءٍ مَجْرُورٌ بِالْبَاءِ وَعَلَامَةُ جَرِّهِ الْكَسْرَةُ" + J("بِمَحْذُوفٍ خَبَرِ الْمُبْتَدَإِ") + "، وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ.",
    "The ba «at», a jarr letter; «Ḥirāʾ» in jarr — the phrase stands for the predicate, and the clause is a ḥāl: «while he was at Ḥirāʾ».", "Bâ «fî» anlamında cer harfi; «Hirâ» mecrûr — câr-mecrûr mahzûf habere müteallik, cümle hâl: «o Hirâ'da iken».", p="،", pre=("bi",), s="hira", spos="propn"),
  QALA(MALAK, pre=True),
  IMP_Q(),
  QALA(NABI),
  *MA_ANA()]),
 SEN(4, "The Messenger of Allah (peace and blessings be upon him) said: «Then he took hold of me and pressed me hard, until the strain reached its utmost in me; then he let me go and said: Read! I said: I am not one who reads.", "Resûlullah (sallallâhu aleyhi ve sellem) şöyle dedi: «Beni tutup sıkıca sıktı, öyle ki zorlanma bende son haddine vardı; sonra beni bıraktı ve: Oku! dedi. Ben: Okuma bilen biri değilim, dedim.",
 [T("قَالَ", "qala", "verb", ["hollow-verbs"], "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ.", "A past verb «said».", "Mâzî «dedi»."),
  T("رَسُولُ", "rasul", "noun", ["fail", "idafa-definiteness"], "فَاعِلٌ مَرْفُوعٌ بِالضَّمَّةِ، مُضَافٌ.", "The doer, in raf', annexed: «the Messenger of».", "Fâil, merfû, muzâf: «Resûlü»."),
  ALLAH_J(),
  *SAW(p=":"),
  AKHADHANI(),
  GHATTANI(p="،"),
  *HATTA_BALAGHA(),
  *THUMMA_ARSALANI(),
  QALA(MALAK, pre=True),
  IMP(p="،", tail=MAQUL),
  FAQULTU(),
  *MA_ANA()]),
 SEN(5, "Then he took hold of me and pressed me hard a second time, until the strain reached its utmost in me; then he let me go and said: Read! I said: I am not one who reads.", "Beni tutup ikinci kez sıkıca sıktı, öyle ki zorlanma bende son haddine vardı; sonra beni bıraktı ve: Oku! dedi. Ben: Okuma bilen biri değilim, dedim.",
 [AKHADHANI(),
  GHATTANI(),
  T("الثَّانِيَةَ", "thaniya", "noun", ["maful-mutlaq"], "نَائِبٌ عَنِ الْمَفْعُولِ الْمُطْلَقِ مَنْصُوبٌ بِالْفَتْحَةِ — صِفَةٌ لِمَصْدَرٍ مَحْذُوفٍ: الْغَطَّةَ الثَّانِيَةَ.",
    "Standing for the absolute object, in nasb — the adjective of an omitted maṣdar: «(the) second (pressing)».", "Mef'ûl-i mutlak yerine geçen, mansûb — mahzûf masdarın sıfatı: «ikinci (sıkış)».", p="،"),
  *HATTA_BALAGHA(),
  *THUMMA_ARSALANI(),
  QALA(MALAK, pre=True),
  IMP(p="،", tail=MAQUL),
  FAQULTU(),
  *MA_ANA()]),
 SEN(6, "Then he took hold of me and pressed me hard a third time; then he let me go and said:", "Beni tutup üçüncü kez sıkıca sıktı; sonra beni bıraktı ve şöyle dedi:",
 [AKHADHANI(),
  GHATTANI(),
  T("الثَّالِثَةَ", "thalitha", "noun", ["maful-mutlaq"], "نَائِبٌ عَنِ الْمَفْعُولِ الْمُطْلَقِ مَنْصُوبٌ بِالْفَتْحَةِ — صِفَةٌ لِمَصْدَرٍ مَحْذُوفٍ: الْغَطَّةَ الثَّالِثَةَ.",
    "Standing for the absolute object, in nasb — the adjective of an omitted maṣdar: «(the) third (pressing)».", "Mef'ûl-i mutlak yerine geçen, mansûb — mahzûf masdarın sıfatı: «üçüncü (sıkış)».", p="،"),
  *THUMMA_ARSALANI(),
  QALA(MALAK, pre=True)]),
 SEN(7, "Read in the name of your Lord, who created (1); He created man from clinging clots (2);", "Yaratan Rabbinin adıyla oku (1); O, insanı alaktan yarattı (2);",
 [IMP(tail=(" — وَالْآيَاتُ فِي مَحَلِّ نَصْبٍ مَقُولُ الْقَوْلِ", " — the verses are what is said, in the seat of nasb", " — âyetler mekûlü'l-kavl, mahallen mansûb"), pre_q=True),
  T("بِاسْمِ", "bi", "prep", ["huruf-jarr", "idafa-definiteness", "hal"], "الْبَاءُ حَرْفُ جَرٍّ، وَاسْمِ مَجْرُورٌ بِالْبَاءِ وَعَلَامَةُ جَرِّهِ الْكَسْرَةُ، مُضَافٌ" + J("بِمَحْذُوفٍ حَالٍ مِنْ فَاعِلِ «اقْرَأْ»: مُبْتَدِئًا بِاسْمِ رَبِّكَ") + "؛ وَقِيلَ: الْبَاءُ زَائِدَةٌ.",
    "The ba, a jarr letter; «the name of» in jarr, annexed — the phrase stands for an omitted ḥāl of the doer of «read»: «beginning with the name of your Lord»; the ba is also called extra.", "Bâ cer harfi; «ism» mecrûr, muzâf — câr-mecrûr «ikra'»nın fâilinden mahzûf hâle müteallik: «Rabbinin adıyla başlayarak»; bânın zâid olduğu da söylenir.", pre=("bi",), s="ism", spos="noun"),
  T("رَبِّكَ", "rabb", "noun", ["idafa-definiteness", "al-bariz-al-muttasil"], "مُضَافٌ إِلَيْهِ مَجْرُورٌ بِالْكَسْرَةِ، مُضَافٌ، وَالْكَافُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ.",
    "The second term, in jarr, itself annexed to the pronoun «your»: «your Lord».", "Muzâfun ileyh, mecrûr; kendisi de zamire muzâf: «Rabbin».", enc="كَ"),
  T("الَّذِي", "alladhi", "pron", ["ism-mawsul", "naat-sifa"], "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ نَعْتٌ لِـ«رَبِّكَ».", "«Who», a relative noun, built, in the seat of jarr as the adjective of «your Lord».", "«Ellezî» ism-i mevsûl, mebnî, mahallen mecrûr «rabbike»nin sıfatı."),
  T("خَلَقَ", "khalaqa", "verb", ["thulathi-mujarrad-babs", "hadhf-al-maful"], "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى «الَّذِي» — وَالْجُمْلَةُ صِلَةُ الْمَوْصُولِ لَا مَحَلَّ لَهَا، وَمَفْعُولُهُ مَحْذُوفٌ لِلتَّعْمِيمِ: خَلَقَ كُلَّ شَيْءٍ.",
    "A past verb «created»; its doer the hidden «He» — the ṣila of the relative, with no seat; its object is left out to take in everything.", "Mâzî «yarattı»; fâili gizli «hüve» — mevsûlün sılası, mahalli yoktur; mef'ûlü umum için hazfedildi: her şeyi yarattı.", p=" (١)"),
  T("خَلَقَ", "khalaqa", "verb", ["thulathi-mujarrad-babs", "badal"], "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ — وَالْجُمْلَةُ بَدَلٌ مِنْ جُمْلَةِ الصِّلَةِ قَبْلَهَا (أَوْ تَفْسِيرٌ لَهَا) لَا مَحَلَّ لَهَا.",
    "A past verb «He created»; its doer the hidden «He» — the clause is a badal of the ṣila before it (or explains it), with no seat.", "Mâzî «yarattı»; fâili gizli «hüve» — cümle önceki sıla cümlesinden bedel (ya da onun tefsiri), mahalli yoktur."),
  T("الْإِنْسَانَ", "insan", "noun", ["maful-bihi"], "مَفْعُولٌ بِهِ مَنْصُوبٌ بِالْفَتْحَةِ.", "The object, in nasb: «man».", "Mef'ûlün bih, mansûb: «insan»."),
  P_("مِنْ", "min", "from", "-den"),
  MJ("عَلَقٍ", "alaq-clot", "مِنْ", ("بِـ«خَلَقَ»", "«created»", "«halaka»ya"), "clinging clots", ("alaka", "min"), p=" (٢)")]),
 SEN(8, "Read! And your Lord is the Most Generous (3), who taught by the pen (4); He taught man what he did not know.", "Oku! Rabbin en cömert olandır (3); O, kalemle öğretendir (4); insana bilmediğini öğretti.",
 [IMP(tail=(" — وَالْجُمْلَةُ مُسْتَأْنَفَةٌ لَا مَحَلَّ لَهَا", " — the clause begins anew and has no seat", " — cümle müste'nefe, mahalli yoktur")),
  T("وَرَبُّكَ", "rabb", "noun", ["mubtada-khabar", "al-hal-jumla-wa-rabituha", "al-bariz-al-muttasil"], "الْوَاوُ حَالِيَّةٌ، وَرَبُّ مُبْتَدَأٌ مَرْفُوعٌ بِالضَّمَّةِ، مُضَافٌ، وَالْكَافُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ.",
    "The waw of the state; «your Lord» the mubtadaʾ, in raf', annexed to the pronoun.", "Hâl vâvı; «rabbüke» mübtedâ, merfû, zamire muzâf.", pre=("wa",), enc="كَ"),
  T("الْأَكْرَمُ", "akram-amr", "adj", ["mubtada-khabar", "ism-tafdil", "al-hal-jumla-wa-rabituha"], "خَبَرُ الْمُبْتَدَإِ مَرْفُوعٌ بِالضَّمَّةِ — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ مِنْ فَاعِلِ «اقْرَأْ».",
    "The predicate, in raf': «the Most Generous» — the clause is a ḥāl of the doer of «read».", "Haber, merfû: «en cömert» — cümle «ikra'»nın fâilinden hâl, mahallen mansûb.", p=" (٣)"),
  T("الَّذِي", "alladhi", "pron", ["ism-mawsul", "naat-sifa"], "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ نَعْتٌ لِـ«رَبُّكَ».", "«Who», a relative noun, built, in the seat of raf' as the adjective of «your Lord».", "«Ellezî» ism-i mevsûl, mebnî, mahallen merfû «rabbüke»nin sıfatı."),
  T("عَلَّمَ", "allama", "verb", ["form-ii-verbs", "hadhf-al-maful"], "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى «الَّذِي» — وَالْجُمْلَةُ صِلَةُ الْمَوْصُولِ لَا مَحَلَّ لَهَا، وَمَفْعُولَاهُ مَحْذُوفَانِ.",
    "A past verb «taught»; its doer the hidden «He» — the ṣila of the relative, with no seat; its two objects are left out.", "Mâzî «öğretti»; fâili gizli «hüve» — mevsûlün sılası, mahalli yoktur; iki mef'ûlü hazfedildi."),
  T("بِالْقَلَمِ", "bi", "prep", ["huruf-jarr"], "الْبَاءُ حَرْفُ جَرٍّ لِلِاسْتِعَانَةِ، وَالْقَلَمِ مَجْرُورٌ بِالْبَاءِ وَعَلَامَةُ جَرِّهِ الْكَسْرَةُ" + J("بِـ«عَلَّمَ»") + ".",
    "The ba of the means, a jarr letter; «the pen» in jarr — the phrase hangs on «taught».", "İstiâne bâsı, cer harfi; «el-kalem» mecrûr — câr-mecrûr «alleme»ye müteallik.", p=" (٤)", pre=("bi",), s="qalam", spos="noun"),
  T("عَلَّمَ", "allama", "verb", ["form-ii-verbs", "mafulayn", "badal"], "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ — وَالْجُمْلَةُ بَدَلٌ مِنْ جُمْلَةِ الصِّلَةِ قَبْلَهَا لَا مَحَلَّ لَهَا.",
    "A past verb «He taught»; its doer the hidden «He» — the clause is a badal of the ṣila before it, with no seat.", "Mâzî «öğretti»; fâili gizli «hüve» — cümle önceki sıla cümlesinden bedel, mahalli yoktur."),
  T("الْإِنْسَانَ", "insan", "noun", ["mafulayn", "maful-bihi"], "مَفْعُولٌ بِهِ أَوَّلُ مَنْصُوبٌ بِالْفَتْحَةِ.", "The first object, in nasb: «man».", "Birinci mef'ûl, mansûb: «insan»."),
  T("مَا", "ma-mawsula", "pron", ["ism-mawsul", "mafulayn"], "اسْمٌ مَوْصُولٌ بِمَعْنَى «الَّذِي» مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ ثَانٍ.", "«What» (= that which), a relative noun, built, in the seat of nasb as the second object.", "«Mâ» («ellezî» anlamında) ism-i mevsûl, mebnî, mahallen mansûb ikinci mef'ûl."),
  T("لَمْ", "lam-jazima", "part", ["lam-jazim"], "حَرْفُ نَفْيٍ وَجَزْمٍ وَقَلْبٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "لَمْ «did not», a particle of negation and jazm that turns the present to the past.", "«Lem» — nefy, cezm ve kalb harfi."),
  T("يَعْلَمْ", "alima", "verb", ["lam-jazim", "thulathi-mujarrad-babs"], "فِعْلٌ مُضَارِعٌ مَجْزُومٌ بِـ«لَمْ» وَعَلَامَةُ جَزْمِهِ السُّكُونُ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى الْإِنْسَانِ — وَالْجُمْلَةُ صِلَةُ «مَا» لَا مَحَلَّ لَهَا، وَالْعَائِدُ مَحْذُوفٌ: لَمْ يَعْلَمْهُ.",
    "A present verb in jazm after lam, by sukūn «he did not know»; its doer the hidden «he» (man) — the ṣila of mā, with no seat; the returning pronoun is left out (did not know it).", "Muzâri, «lem» ile sükûnla meczûm «bilmedi»; fâili gizli «hüve» (insan) — «mâ»nın sılası, mahalli yoktur; âid zamir hazfedildi.", p=".")]),
 SEN(9, "That was the first day of the days of prophethood, and the first revelation of the Qurʾān.", "Bu, nübüvvet günlerinin ilk günü ve Kur'an'ın ilk vahyiydi.",
 [T("وَكَانَ", "kana", "verb", ["kana-wa-akhawatuha", "hollow-verbs"], "الْوَاوُ اسْتِئْنَافِيَّةٌ، وَكَانَ " + KANA_AR + ".", "The waw resumes; the defective past verb «was».", "Vâv isti'nâf içindir; nâkıs mâzî «idi».", pre=("wa",)),
  T("ذٰلِكَ", "dhalika", "pron", ["asma-al-ishara-wa-sighuha", "kana-wa-akhawatuha"], "اسْمُ إِشَارَةٍ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ اسْمُ «كَانَ»، وَاللَّامُ لِلْبُعْدِ، وَالْكَافُ لِلْخِطَابِ.",
    "«That», a demonstrative, built, in the seat of raf' as the noun of kāna.", "«Zâlike» işaret ismi, mebnî, mahallen merfû kâne'nin ismi."),
  T("أَوَّلَ", "awwal", "noun", ["kana-wa-akhawatuha", "idafa-definiteness"], "خَبَرُ «كَانَ» مَنْصُوبٌ بِالْفَتْحَةِ، مُضَافٌ.", "The predicate of kāna, in nasb, annexed: «the first of».", "Kâne'nin haberi, mansûb, muzâf: «ilki»."),
  MI("يَوْمٍ", "yawm", "day", "gün"),
  P_("مِنْ", "min", "of", "-den"),
  MJ("أَيَّامِ", "yawm", "مِنْ", ("بِمَحْذُوفٍ نَعْتٍ لِـ«يَوْمٍ»", "an omitted adjective of «day»", "«yevm»in mahzûf sıfatına"), "the days of", ("günleri", "min"), mudaf=True),
  MI("النُّبُوَّةِ", "nubuwwa", "prophethood", "nübüvvet", p="،"),
  ATF("وَأَوَّلَ", "awwal", ("أَوَّلَ", "the first of", "ilki"), "nasb", "and the first of", "ve ilki", mudaf=True),
  MI("وَحْيٍ", "wahy", "revelation", "vahiy"),
  T("مِنَ", "min", "prep", ["huruf-jarr"], "حَرْفُ جَرٍّ، وَحُرِّكَ بِالْفَتْحِ لِالْتِقَاءِ السَّاكِنَيْنِ.", "A jarr letter «of», voweled with fatḥa before the article.", "«-den» — cer harfi; iki sâkin buluştuğu için fetha ile harekelendi."),
  MJ("الْقُرْآنِ", "quran", "مِنْ", ("بِمَحْذُوفٍ نَعْتٍ لِـ«وَحْيٍ»", "an omitted adjective of «revelation»", "«vahy»in mahzûf sıfatına"), "the Qurʾān", ("Kur'an", "min"), p=".")]),
]
# the print's «…» opens the Prophet's words on «فَأَخَذَنِي» (s4) and sets no closing mark before the verses
S[3]["tokens"][7]["quoteBefore"] = "«"
S[3]["tokens"][7].setdefault("grammar", []).insert(0, "al-iqtibas-wal-tadmin")
assert S[3]["tokens"][7]["surface"]["full"] == "فَأَخَذَنِي"

NEW = {
 "wai-awareness": NN("وَعْي", "و ع ي", "awareness, full consciousness (the maṣdar of وَعَى)", "şuur, idrak («vaâ»nın masdarı)", level=5),
 "ughustus": NP("أُغُسْطُس", "August — the eighth month of the Roman (Julian / Gregorian) year", "Ağustos — Rûmî (Julyen / Gregoryen) yılın sekizinci ayı", level=4),
 "ghatta": NV("غَطَّ", "غ ط ط", "I", "to press hard, to squeeze (doubled: غَطَّ يَغُطُّ)", "sıkıca sıkmak, bastırmak (muzâaf: gatta yegutt)", level=5),
 "alaq-clot": NN("عَلَق", "ع ل ق", "clinging clots (of blood) — the plural of عَلَقَة, the clot that clings in the womb", "alaka, kan pıhtıları («alaka»nın çoğulu)", level=5),
}
_madda = None
for _f in sorted((ROOT / "content/samples").glob("*/morphology.json")):
    _v = json.loads(_f.read_text(encoding="utf-8")).get("verbs", {})
    if "madda" in _v: _madda = _v["madda"]; break
def _gh(x):
    """مَدَّ → غَطَّ: the first «م» is the first radical (no suffix precedes it), every «د» a radical"""
    return x.replace("م", "غ", 1).replace("د", "ط")
_g = json.loads(json.dumps(_madda, ensure_ascii=False))
for _c in ("mazi", "mudari", "amr", "mansub", "majzum", "majzum2", "majhulMazi", "majhulMudari"):
    _g[_c] = [_gh(x) for x in _g[_c]] if isinstance(_g[_c], list) else _gh(_g[_c])
_g.update({"masdar": "غَطّ", "ismFail": "غَاطّ", "ismMaful": "مَغْطُوط", "note": "مُضَاعَفٌ مِنْ بَابِ نَصَرَ: غَطَّهُ يَغُطُّهُ غَطًّا: عَصَرَهُ عَصْرًا شَدِيدًا — غَطَطْتُ، يَغْطُطْنَ."})
assert _g["mazi"][0] == "غَطَّ" and _g["mudari"][0] == "يَغُطُّ" and _g["mazi"][7] == "غَطَطْتُمَا" and _g["amr"][5] == "اُغْطُطْنَ", _g
V = {"ghatta": _g}
GLOSS_HERE = {"hadi-ordinal": ("first — as the first part of a compound ordinal: الْحَادِيَةُ وَالْأَرْبَعُونَ, the forty-first", "birinci — bileşik sıra sayısının ilk parçası: el-hâdiye ve'l-erbaûn, kırk birinci"),
              "qari-reader": ("one who reads; مَا أَنَا بِقَارِئٍ: I am not one who (can) read", "okuyan; «mâ ene bi-kâriin»: ben okuma bilen biri değilim"),
              "juhd": ("hardship, strain; بَلَغَ مِنِّي الْجَهْدُ: the strain reached its utmost in me", "meşakkat, zorlanma; «beleğa minni'l-cehdu»: zorlanma bende son haddine vardı")}
