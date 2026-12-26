"""«Zamanın değeri / The worth of time», stories 1–3 (v494-ZEM): the pen for a dinar, ʿUbayd and his sister, Sulaym and the worn pen.
Each: chapter 1 = our easy retelling, chapter 2 = the book's own words, held letter by letter to research/sources/<slug>-src.txt."""
import sys
from zaman494_common import *
only = sys.argv[1:]
def go(slug): return not only or slug in only
def NO_HOLLOW(t):
    """KANA() marks its verb hollow, as كَانَ is; جَعَلَ is a sound verb"""
    t["grammar"] = ["thulathi-mujarrad-babs" if x == "hollow-verbs" else x for x in t["grammar"]]; return t

# ---- 1 · the pen for a dinar ----------------------------------------------------------------------------------------------
MU = ("مُحَمَّدٍ", "Muḥammad", "Muhammed")
if go("zaman-qalam-bi-dinar"):
    BIKANDI = {"bikandi": NP("الْبِيكَنْدِيّ", "al-Bīkandī — «of Bīkand», a town near Bukhārā (Muḥammad ibn Salām, d. 225 AH, one of al-Bukhārī's teachers)", "el-Bîkendî — Buhârâ yakınındaki Bîkend'den (Muhammed b. Selâm, ö. 225; Buhârî'nin hocalarından)"),
               "salam-name": NP("سَلَام", "Salām — a man's name (with one light lām), the father of Muḥammad al-Bīkandī", "Selâm — erkek adı (tek lâm ile); Muhammed el-Bîkendî'nin babası")}
    retell("zaman-qalam-bi-dinar", 2, {"ar": "قَلَمٌ بِدِينَارٍ", "en": "A pen for a dinar", "tr": "Bir dinara bir kalem"},
      {"ar": "انْكَسَرَ الْقَلَمُ فِي الدَّرْسِ", "en": "The pen broke in the middle of the sitting", "tr": "Ders ortasında kalem kırıldı"},
      "siyar", ("ج ١٠ ص ٦٢٩", "vol. 10, p. 629", "c. 10, s. 629"),
      ("the report tells the broken pen, the cry and the pens that flew to him; his wealth is al-Dhahabī's remark on the same page. The narrator's question, the line on time passing while the pen is broken, the line on gold and reed, the words «time is short» and the last two sentences are ours; so is calling him a seeker of knowledge. The report does not say what the shaykh was teaching, who gave the pen or who took the dinar, and neither do we. Its chain (al-Samarqandī from al-Karmīnī) was not traced, so we say nothing of its soundness.",
       "kırılan kalem, yapılan ilan ve ona uçan kalemler haberdendir; malının çokluğu aynı sayfada Zehebî'nin sözüdür. Anlatanın sorusu, kalem kırıkken geçen vakit cümlesi, altın ile kamış cümlesi, «vakit azdır» sözü ve son iki cümle bize aittir; ona ilim talebesi diyen de biziz. Haber, hocanın ne okuttuğunu, kalemi kimin verdiğini, dinarı kimin aldığını söylemez; biz de söylemeyiz. Senedi (es-Semerkandî'den, o da el-Kermînî'den) araştırılıp bulunamadı; onun için sıhhati hakkında bir şey demiyoruz."),
      [("Muḥammad ibn Salām sat in the sitting of a shaykh.", "Muhammed b. Selâm bir hocanın meclisinde oturdu.",
        [V("جَلَسَ", "jalasa"), NM("مُحَمَّدُ", "muhammad", "fail", note=NT), BN_("raf", MU), NM("سَلَامٍ", "salam-name", "mi"), J("فِي", "مَجْلِسِ", "majlis", H("جَلَسَ", "sat"), mudaf=True), I("شَيْخٍ.", "shaykh")]),
       ("He was a seeker of knowledge, and in his hand was a pen.", "O bir ilim talebesiydi; elinde de bir kalem vardı.",
        [P("هُوَ", "huwa", MU), K("طَالِبُ", "talib", mudaf=True), I("عِلْمٍ،", "ilm"), J("فِي", "يَدِهِ", "yad", HKM, pre="wa", enc="هِ", ref=MU), ML("قَلَمٌ.", "qalam")]),
       ("The pen broke!", "Kalem kırıldı!", [V("انْكَسَرَ", "inkasara"), F("الْقَلَمُ!", "qalam")]),
       ("What does he do now?", "Şimdi ne yapacak?", [MADHA(), V("يَفْعَلُ", "faala", MU, k="u"), ALAN(H("يَفْعَلُ", "does"), p="؟")]),
       ("Time is passing, and the pen is broken!", "Vakit geçiyor, kalem ise kırık!",
        [M("الْوَقْتُ", "waqt"), V("يَذْهَبُ،", "dhahaba", ("الْوَقْتِ", "time", "vakit"), k="u", cl=KH_MUBT), M("الْقَلَمُ", "qalam", pre="wa"), K("مَكْسُورٌ!", "maksur")]),
       ("He said: Call out: a pen for a dinar!", "Dedi ki: «Bir kalem, bir dinara!» diye seslenin!",
        [Q(MU), V("نَادُوا:", "nada", "-", k="amrw", cl=MAQUL), M("قَلَمٌ", "qalam", note=ADD((" — وَجَازَ الِابْتِدَاءُ بِالنَّكِرَةِ عَلَى تَقْدِيرِ نَعْتٍ: قَلَمٌ مِنْ أَقْلَامِكُمْ", "; an indefinite may open the sentence because an adjective is understood: «a pen of your pens»", "; «kalemlerinizden bir kalem» diye bir sıfat takdir edildiği için nekre mübtedâ olabilir"), MAQUL_N)), JF("bi", "دِينَارٍ!", "dinar", HK)]),
       ("The dinar is of gold, and the pen is of reed!", "Dinar altından, kalem ise kamıştan!",
        [M("الدِّينَارُ", "dinar"), J("مِنْ", "ذَهَبٍ،", "dhahab-gold", HK), M("الْقَلَمُ", "qalam", pre="wa"), J("مِنْ", "قَصَبٍ!", "qasab-ant", HK)]),
       ("The people heard, and the pens flew to him!", "İnsanlar duydu; kalemler ona uçuverdi!",
        [V("سَمِعَ", "samia"), F("النَّاسُ،", "nas"), V("طَارَتْ", "tara", pre="fa"), JP("إِلَيْهِ", "هِ", H("طَارَ", "flew"), MU), F("الْأَقْلَامُ!", "qalam")]),
       ("He had much wealth, but time is short.", "Malı çoktu; ama vakit azdır.",
        [JP("لَهُ", "هُ", HKM, MU), ML("مَالٌ", "mal"), A("كَثِيرٌ،", "kathir", "raf", ("مَالٌ", "wealth", "mal")), LAN(), n_("الْوَقْتَ", "waqt", "ismlakinna", "nasb"), n_("قَلِيلٌ.", "qalil", "khlakinna", "raf")]),
       ("The worth of the pen is small, and the worth of time is great.", "Kalemin değeri azdır, vaktin değeri büyüktür.",
        [M("قِيمَةُ", "qima-value", mudaf=True), I("الْقَلَمِ", "qalam"), K("قَلِيلَةٌ،", "qalil"), M("قِيمَةُ", "qima-value", pre="wa", mudaf=True), I("الْوَقْتِ", "waqt"), K("كَبِيرَةٌ.", "kabir")]),
       ("The dinar comes back, and time does not come back.", "Dinar geri gelir, vakit geri gelmez.",
        [M("الدِّينَارُ", "dinar"), V("يَرْجِعُ،", "rajaa", ("الدِّينَارِ", "the dinar", "dinar"), k="u", cl=KH_MUBT), M("الْوَقْتُ", "waqt", pre="wa"), LA_NAFIYA(), V("يَرْجِعُ.", "rajaa", ("الْوَقْتِ", "time", "vakit"), k="u", cl=KH_MUBT)])],
      page="32", new=BIKANDI,
      note=("وَالْفَصْلُ الثَّانِي لَفْظُ الْكِتَابِ نَفْسُهُ. ", "THE WORDS OF THE BOOK: chapter 2 is the book's own text, letter for letter; only a few marks of punctuation are ours. ", "KİTABIN SÖZÜ: 2. bölüm harfi harfine kitabın kendi metnidir; yalnız birkaç noktalama işareti bizdendir. "),
      more=("وَهُنَاكَ «كَانَ الشَّيْخُ يُمْلِي» وَ«تَطَايَرَتْ»، وَلَيْسَ ذَلِكَ فِي الْمَصْدَرِ. ", "(That book writes that the shaykh «was dictating» and the pens «تطايرت»; the source has neither.) ", "(O kitapta hocanın «imlâ ettirdiği» ve «تطايرت» sözü geçer; kaynakta ikisi de yoktur.) "),
      vow2=("وَضَبْطُ الْفَصْلِ الثَّانِي ضَبْطُ الْكِتَابِ. ", "the vowels of chapter 2 are the book's own", "2. bölümün harekeleri kitabındır"),
      text_title=CH2, text=[
       ("The pen of Muḥammad ibn Salām al-Bīkandī broke in the sitting of a shaykh,", "Muhammed b. Selâm el-Bîkendî'nin kalemi bir hocanın meclisinde kırıldı;",
        [V("انْكَسَرَ", "inkasara"), F("قَلَمُ", "qalam", mudaf=True), NM("مُحَمَّدِ", "muhammad", "mi", note=NT), BN_("jarr", MU), NM("سَلَامٍ", "salam-name", "mi"), NAME("الْبِيكَنْدِيِّ", "bikandi", "naat", "jarr", of=MU), J("فِي", "مَجْلِسِ", "majlis", H("انْكَسَرَ", "broke"), mudaf=True), I("شَيْخٍ،", "shaykh")]),
       ("so he ordered that it be called out: «A pen for a dinar!»", "bunun üzerine «Bir dinara bir kalem!» diye seslenilmesini emretti;",
        [V("أَمَرَ", "amara-command", MU, pre="fa"), AN_M(("فِي مَحَلِّ نَصْبٍ بِنَزْعِ الْخَافِضِ: أَمَرَ بِأَنْ يُنَادَى", "in the seat of nasb, its jarr letter dropped: «he ordered that»", "düşen cer harfiyle mahallen mansûbdur («emretti ki»)")),
         VERB("يُنَادَى", "nada", "usam", g=["naib-al-fail", "naqis-verbs"], p=":", form="form-iii-verbs", cl=("، وَنَائِبُ الْفَاعِلِ الْجُمْلَةُ الْمَحْكِيَّةُ بَعْدَهُ", "; the quoted sentence after it stands for the deputy doer", "; nâib-i fâili ondan sonraki hikâye edilen cümledir")),
         M("قَلَمٌ", "qalam", note=(" — وَجَازَ الِابْتِدَاءُ بِالنَّكِرَةِ عَلَى تَقْدِيرِ نَعْتٍ: قَلَمٌ مِنْ أَقْلَامِكُمْ، وَالْجُمْلَةُ مَحْكِيَّةٌ فِي مَحَلِّ رَفْعٍ نَائِبُ فَاعِلِ «يُنَادَى»", "; an indefinite may open the sentence because an adjective is understood («a pen of your pens»); the quoted sentence is in the seat of raf', the deputy doer of «be called out»", "; «kalemlerinizden bir kalem» diye bir sıfat takdir edildiği için nekre mübtedâ olabilir; hikâye edilen cümle «يُنَادَى» fiilinin nâib-i fâili olarak mahallen merfû")), JF("bi", "دِينَارٍ،", "dinar", HK)]),
       ("and the pens flew to him.", "kalemler ona uçuverdi.",
        [V("طَارَتْ", "tara", pre="fa"), JP("إِلَيْهِ", "هِ", H("طَارَ", "flew"), MU), F("الْأَقْلَامُ.", "qalam")])])

# ---- 2 · ʿUbayd and his sister ---------------------------------------------------------------------------------------------
UB = ("عُبَيْدٍ", "ʿUbayd", "Ubeyd"); SIS = ("الْأُخْتِ", "the sister", "kız kardeş")
if go("zaman-ubayd-wa-ukhtuhu"):
    THIRTY = lambda hang, p=None: fix_(n_("ثَلَاثِينَ", "thalathun", "zarf", "nasb", sign="bn", note=(" — مُتَعَلِّقٌ " + hang[0], " — it hangs on " + hang[1], " — " + hang[2] + " müteallik")), ("ظَرْفٌ مَنْصُوبٌ", "نَائِبٌ عَنْ ظَرْفِ الزَّمَانِ مَنْصُوبٌ"))
    YEAR = lambda full: n_(full, "sana", "tamyiz", "nasb")
    P_ = {"alqama-feed": PARA("akhraja", {"خ": "ل", "ر": "ق", "ج": "م"})}
    retell("zaman-ubayd-wa-ukhtuhu", 2, {"ar": "عُبَيْدٌ وَأُخْتُهُ", "en": "ʿUbayd and his sister", "tr": "Ubeyd ile kız kardeşi"},
      {"ar": "ثَلَاثُونَ سَنَةً وَالْقَلَمُ فِي يَدِهِ", "en": "Thirty years with the pen in his hand", "tr": "Otuz yıl, kalem elinde"},
      "jami", ("ج ٢ ص ١٧٨، رَقْم ١٥٤٢", "vol. 2, p. 178, no. 1542", "c. 2, s. 178, no. 1542"),
      ("the report is one sentence in ʿUbayd's own mouth: thirty years, at night, his sister put the food in his mouth while he wrote. That he was a scholar of Kufa is from the Siyar (11:458). The question, the coming of the food, the order of the scene and the last sentence are ours. The report names neither the sister nor what he wrote. One man in its chain (Muḥammad ibn Ibrāhīm ibn Nāṣiḥ) was not traced.",
       "haber, Ubeyd'in ağzından tek cümledir: otuz yıl boyunca geceleri o yazarken lokmayı ağzına kız kardeşi verirdi. Kûfeli bir âlim olduğu Siyer'dendir (11:458). Soru, yemeğin gelmesi, sahnenin sırası ve son cümle bize aittir. Haber ne kız kardeşin adını ne de Ubeyd'in ne yazdığını söyler. Senedindeki bir râvi (Muhammed b. İbrâhîm b. Nâsıh) araştırılıp bulunamadı."),
      [("ʿUbayd ibn Yaʿīsh was a scholar from Kufa, and he had a sister.", "Ubeyd b. Yaîş, Kûfeli bir âlimdi; bir de kız kardeşi vardı.",
        [NM("عُبَيْدُ", "ubayd-name", "mubt", note=NT), BN_("raf", UB), NM("يَعِيشَ", "yaish-name", "mi", dipt="wazn"), K("عَالِمٌ", "alim-scholar"), J("مِنَ", "الْكُوفَةِ،", "kufa", HA("عَالِمٌ")), JP("لَهُ", "هُ", HKM, UB, pre="wa"), ML("أُخْتٌ.", "ukht")]),
       ("At night he sits and writes.", "Geceleyin oturur, yazar.",
        [J("فِي", "اللَّيْلِ", "layl", H("يَجْلِسُ", "sits")), V("يَجْلِسُ", "jalasa", UB, k="u"), V("يَكْتُبُ.", "kataba", UB, k="u", pre="wa")]),
       ("The food came, and ʿUbayd was writing.", "Yemek geldi; Ubeyd ise yazıyordu.",
        [V("حَضَرَ", "hadara"), F("الطَّعَامُ،", "taam"), HALIYA(M("عُبَيْدٌ", "ubayd-name", pre="wa", pos="propn")), V("يَكْتُبُ.", "kataba", UB, k="u", cl=KH_MUBT)]),
       ("The pen is in his hand, so how does he eat?", "Kalem elinde; peki nasıl yiyecek?",
        [M("الْقَلَمُ", "qalam"), J("فِي", "يَدِهِ،", "yad", HK, enc="هِ", ref=UB), ISTIF("كَيْفَ", "kayfa", "اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ نَصْبٍ حَالٌ", "كَيْفَ «how?» is a question noun, built on fatḥa, in the seat of nasb as a ḥāl", "«Keyfe» soru ismi, fetha üzere mebnî, hâl olarak mahallen mansûb", g=["hal"], pre="fa"), V("يَأْكُلُ؟", "akala", UB, k="u")]),
       ("His sister puts the food in his mouth while he writes!", "O yazarken kız kardeşi yemeği ağzına veriyor!",
        [M("أُخْتُهُ", "ukht", enc="هُ", ref=UB), V("تَضَعُ", "wadaa", SIS, k="u", hid="هِيَ", cl=KH_MUBT), O("الطَّعَامَ", "taam"), J("فِي", "فَمِهِ،", "fam", H("تَضَعُ", "puts"), enc="هِ", ref=UB), HALIYA(P("هُوَ", "huwa", UB, pre="wa")), V("يَكْتُبُ!", "kataba", UB, k="u", cl=KH_MUBT)]),
       ("He eats, and he does not leave the pen.", "Yemeğini yiyor, kalemi de bırakmıyor.",
        [V("يَأْكُلُ", "akala", UB, k="u"), LA_NAFIYA(pre=("wa",)), V("يَتْرُكُ", "taraka", UB, k="u"), O("الْقَلَمَ.", "qalam")]),
       ("How many years? Thirty years!", "Kaç yıl? Otuz yıl!",
        [ISTIF("كَمْ", "kam", "اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ ظَرْفُ زَمَانٍ لِفِعْلٍ مَحْذُوفٍ: كَمْ سَنَةً فَعَلَ ذَلِكَ", "كَمْ «how many?» — a question noun built on sukūn, in the seat of nasb as the time of an omitted verb: «how many years did he do so?»", "«Kem» — «kaç?»: soru ismi, sükûn üzere mebnî; mahzûf bir fiilin zamanı olarak mahallen mansûb: «kaç yıl böyle yaptı?»", g=["maful-fih"]), YEAR("سَنَةً؟"), THIRTY(("بِفِعْلٍ مَحْذُوفٍ", "an omitted verb", "mahzûf bir fiile")), YEAR("سَنَةً!")]),
       ("ʿUbayd said: I have not eaten with my hand at night for thirty years.", "Ubeyd dedi ki: «Otuz yıl geceleri kendi elimle yemek yemedim.»",
        [Q(), NM("عُبَيْدٌ:", "ubayd-name", "fail"), MN(), V("أَكَلْتُ", "akala", "-", k="mtu", cl=MAQUL), JF("bi", "يَدِي", "yad", H("أَكَلْتُ", "I ate"), sign="ya", enc="ي", ref=UB), J("فِي", "اللَّيْلِ", "layl", H("أَكَلْتُ", "I ate")), THIRTY(H("أَكَلْتُ", "I ate")), YEAR("سَنَةً.")]),
       ("It was ʿUbayd who wrote, and his sister was with him in every line.", "Yazan Ubeyd'di; ama her satırda kız kardeşi de onunlaydı.",
        [M("عُبَيْدٌ", "ubayd-name", pos="propn"), V("كَتَبَ،", "kataba", UB, cl=KH_MUBT), M("أُخْتُهُ", "ukht", pre="wa", enc="هُ", ref=UB), Z("مَعَهُ", "maa", HK, mudaf=False, enc="هُ", ref=UB), J("فِي", "كُلِّ", "kull", HK, mudaf=True), I("سَطْرٍ.", "satr-line")])],
      page="32-33", vnew=P_,
      new={"yaish-name": NP("يَعِيش", "Yaʿīsh — a man's name; the father of ʿUbayd (d. 229 AH)", "Yaîş — erkek adı; Ubeyd'in (ö. 229) babası"),
           "satr-line": NN("سَطْر", "س ط ر", "a line of writing (pl. سُطُور)", "yazı satırı (ç. سُطُور)", 2, plural="سُطُور"),
           "alqama-feed": NV("أَلْقَمَ", "ل ق م", 4, "to put a bite of food into someone's mouth (Form IV; from لُقْمَة «a bite»)", "ağzına lokma vermek (if'âl bâbı; لُقْمَة «lokma»dan)", 5)},
      note=("وَالْفَصْلُ الثَّانِي لَفْظُ الْكِتَابِ نَفْسُهُ، وَالسَّامِعُ عَمَّارُ بْنُ رَجَاءٍ. ", "THE WORDS OF THE BOOK: chapter 2 is the book's own text, the hearer being ʿAmmār ibn Rajāʾ; we write يَعِيشَ without the print's tanwīn (يَعِيشٍ), as al-Dhahabī vowels it (Siyar 11:459), for it is a name on the measure of a verb. ", "KİTABIN SÖZÜ: 2. bölüm kitabın kendi metnidir; işiten Ammâr b. Recâ'dır. Baskıdaki tenvinli «يَعِيشٍ» yerine «يَعِيشَ» yazdık: Zehebî böyle harekeler (Siyer 11:459), çünkü fiil vezninde bir addır. "),
      more=("وَفِيهِ «أَكْتُبُ الْحَدِيثَ»، وَفِي الْمَصْدَرِ «أَكْتُبُ» فَقَطْ. ", "(That book writes «I was writing the ḥadīth»; the source has only «I was writing».) ", "(O kitapta «hadis yazarken» denir; kaynakta yalnız «yazarken» vardır.) "),
      vow2=("وَضَبْطُ الْفَصْلِ الثَّانِي ضَبْطُ الْكِتَابِ إِلَّا مَا ذُكِرَ. ", "the vowels of chapter 2 are the book's own, but for the one named above", "2. bölümün harekeleri, yukarıda anılan biri dışında, kitabındır"),
      chg=[("يَعِيشٍ", "يَعِيشَ")], text_title=CH2, text=[
       ("I heard ʿUbayd ibn Yaʿīsh say:", "Ubeyd b. Yaîş'in şöyle dediğini işittim:",
        [VERB("سَمِعْتُ", "samia", "mtu", note=(" — وَهُوَ عَمَّارُ بْنُ رَجَاءٍ", " — ʿAmmār ibn Rajāʾ", " — konuşan Ammâr b. Recâ")), NM("عُبَيْدَ", "ubayd-name", "maful", note=NT), BN_("nasb", UB), NM("يَعِيشَ", "yaish-name", "mi", dipt="wazn"), V("يَقُولُ:", "qala", UB, k="u", cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ", "; the clause is a ḥāl, in the seat of nasb", "; cümle hâl olarak mahallen mansûb"))]),
       ("«For thirty years I did not eat with my own hand» — he means at night —", "«Otuz yıl oldu, kendi elimle yemek yemedim» (geceleri demek istiyor);",
        [V("أَقَمْتُ", "aqama", "-", k="mtu", cl=MAQUL), THIRTY(H("أَقَمْتُ", "I stayed")), YEAR("سَنَةً"), MN(), V("أَكَلْتُ", "akala", "-", k="mtu", cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ مِنْ تَاءِ «أَقَمْتُ»", "; the clause is a ḥāl of the «I» of «I stayed», in the seat of nasb", "; cümle «أَقَمْتُ» fiilindeki tâdan hâl olarak mahallen mansûb")), JF("bi", "يَدِي،", "yad", H("أَكَلْتُ", "I ate"), sign="ya", enc="ي", ref=UB),
         V("يَعْنِي", "ana-mean", UB, k="uy", note=(" — وَالْكَلَامُ لِلرَّاوِي", " — the teller's own word", " — bu söz râvinindir")), JF("bi", "اللَّيْلِ؛", "layl", ("بِـ«أَكَلْتُ» مُقَدَّرَةٍ: مَا أَكَلْتُ بِيَدِي بِاللَّيْلِ", "an understood «I ate»: «I did not eat with my hand at night»", "takdir edilen «أَكَلْتُ» fiiline («geceleyin elimle yemedim»)"))]),
       ("«my sister used to put the food in my mouth while I wrote.»", "«ben yazarken lokmayı ağzıma kız kardeşim verirdi.»",
        [KANA("كَانَتْ", "mt", "after"), n_("أُخْتِي", "ukht", "ismk", "raf", sign="ya", enc="ي", ref=UB), VERB("تُلْقِمُنِي", "alqama-feed", "u", hid="هِيَ", ref=SIS, enc="نِي", encref=UB, note=WIQAYA, cl=KH_KANA, form="form-iv-verbs"), HALIYA(P("أَنَا", "ana", UB, pre="wa")), V("أَكْتُبُ.", "kataba", UB, k="u", hid="أَنَا", cl=KH_MUBT)])])

# ---- 3 · Sulaym and the worn pen -------------------------------------------------------------------------------------------
SU = ("سُلَيْمٍ", "Sulaym", "Süleym"); MM = ("الْمُؤَمَّلِ", "al-Muʾammal", "Müemmel")
if go("zaman-sulaym-wa-al-qalam"):
    KATHIRAN = lambda full: n_(full, "kathir", "nmm", "nasb")
    P_ = {"hafiya-pen": PARA("radiya", {"ر": "ح", "ض": "ف"}, masdar="حَفًا (الْحَفَا)", ismFail="حَافٍ (الْحَافِي)", ismMaful=None, majhulMazi=None, majhulMudari=None, note="لَازِمٌ، نَاقِصٌ مِنْ بَابِ سَمِعَ: حَفِيَ الْقَلَمُ يَحْفَى حَفًا، إِذَا رَقَّ سِنُّهُ مِنْ كَثْرَةِ الْكِتَابَةِ."), "qatta-pen": PARA("radda", {"ر": "ق", "د": "ط"})}
    retell("zaman-sulaym-wa-al-qalam", 2, {"ar": "سُلَيْمٌ وَالْقَلَمُ", "en": "Sulaym and his pen", "tr": "Süleym ile kalemi"},
      {"ar": "مَاذَا يَقُولُ وَهُوَ يُصْلِحُ الْقَلَمَ؟", "en": "What is he saying while he mends the pen?", "tr": "Kalemi onarırken ne söylüyor?"},
      "tabyin", ("ص ٢٦٣", "p. 263", "s. 263"),
      ("the report tells the worn pen, the mending, the moving lips and what they meant; that he read and copied much, and let no time pass without use, is said just before it on the same page. The knife, the questions and the two sentences on hand and tongue and on the short moment are ours.",
       "körelen kalem, onarma, kıpırdayan dudaklar ve bunun ne demek olduğu haberdendir; çok okuyup çok yazdığı ve hiçbir vakti faydasız geçirmediği aynı sayfada hemen önce söylenir. Bıçak, sorular, el ile dil ve kısacık an üzerine olan iki cümle bize aittir."),
      [("Sulaym was a scholar; he wrote much and read much.", "Süleym bir âlimdi; çok yazar, çok okurdu.",
        [NM("سُلَيْمٌ", "sulaym-razi", "mubt"), K("عَالِمٌ،", "alim-scholar"), V("يَكْتُبُ", "kataba", SU, k="u"), KATHIRAN("كَثِيرًا"), V("يَقْرَأُ", "qaraa", SU, k="u", pre="wa"), KATHIRAN("كَثِيرًا.")]),
       ("One day he wrote until the pen was worn down.", "Bir gün yazdı, yazdı; kalemin ucu köreldi.",
        [V("كَتَبَ", "kataba", SU), Z("يَوْمًا", "yawm", H("كَتَبَ", "wrote"), mudaf=False), V("حَفِيَ", "hafiya-pen", pre="fa"), F("الْقَلَمُ.", "qalam")]),
       ("He took the knife and mended the pen.", "Bıçağı aldı, kalemi düzeltti.",
        [V("أَخَذَ", "akhadha", SU), O("السِّكِّينَ،", "sikkin"), V("أَصْلَحَ", "aslaha", SU, pre="wa"), O("الْقَلَمَ.", "qalam")]),
       ("A man whose name was al-Muʾammal saw him.", "Adı Müemmel olan bir adam onu gördü.",
        [V("رَآهُ", "raa", enc="هُ", encref=SU), F("رَجُلٌ", "rajul"), M("اسْمُهُ", "ism-name", enc="هُ", ref=("الرَّجُلِ", "the man", "adam")), NM("الْمُؤَمَّلُ.", "muammal-name", "khabar", note=(" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ نَعْتٌ لِـ«رَجُلٌ»", "; the sentence describes «a man», in the seat of raf'", "; cümle «رَجُلٌ» kelimesinin na'tı olarak mahallen merfû"))]),
       ("Sulaym is mending the pen, and he is moving his lips!", "Süleym kalemi düzeltiyor, bir yandan da dudaklarını kıpırdatıyor!",
        [NM("سُلَيْمٌ", "sulaym-razi", "mubt"), V("يُصْلِحُ", "aslaha", SU, k="u", cl=KH_MUBT), O("الْقَلَمَ،", "qalam"), HALIYA(P("هُوَ", "huwa", SU, pre="wa")), V("يُحَرِّكُ", "harraka", SU, k="u", cl=KH_MUBT), n_("شَفَتَيْهِ!", "shafa-lip", "maful", "nasb", sign="du", enc="هِ", ref=SU)]),
       ("What is he saying? Is he talking?", "Ne diyor? Konuşuyor mu?",
        [MADHA(), V("يَقُولُ؟", "qala", SU, k="u"), HAL_(), V("يَتَكَلَّمُ؟", "takallama", SU, k="u")]),
       ("The man understood: Sulaym is reading!", "Adam anladı: Süleym okuyor!",
        [V("عَلِمَ", "alima"), F("الرَّجُلُ:", "rajul"), NM("سُلَيْمٌ", "sulaym-razi", "mubt"), V("يَقْرَأُ!", "qaraa", SU, k="u", cl=KH_MUBT)]),
       ("The hand works, and the tongue reads.", "El çalışıyor, dil okuyor.",
        [M("الْيَدُ", "yad"), V("تَعْمَلُ،", "amila", ("الْيَدِ", "the hand", "el"), k="u", hid="هِيَ", cl=KH_MUBT), M("اللِّسَانُ", "lisan", pre="wa"), V("يَقْرَأُ.", "qaraa", ("اللِّسَانِ", "the tongue", "dil"), k="u", cl=KH_MUBT)]),
       ("He does not leave any time empty.", "Hiçbir vakti boş bırakmaz.",
        [P("هُوَ", "huwa", SU), LA_NAFIYA(), V("يَتْرُكُ", "taraka", SU, k="u", cl=KH_MUBT), O("وَقْتًا", "waqt"), A("فَارِغًا.", "farigh", "nasb", ("وَقْتًا", "a time", "vakit"))]),
       ("The short moment is time too.", "Kısacık an da vakittir.",
        [M("اللَّحْظَةُ", "lahza"), A("الْقَصِيرَةُ", "qasir", "raf", ("اللَّحْظَةُ", "the moment", "an")), K("وَقْتٌ", "waqt"), n_("أَيْضًا.", "aydan", "mm", "nasb")])],
      page="50-51", vnew=P_, here={"iza": ("over against; here: at the same time as (بِإِزَاءِ)", "karşısında; burada: ile aynı sırada (بِإِزَاءِ)")},
      new={"sulaym-razi": NP("سُلَيْم", "Sulaym — Abū al-Fatḥ Sulaym ibn Ayyūb al-Rāzī (d. 447 AH), a Shāfiʿī scholar", "Süleym — Ebü'l-Feth Süleym b. Eyyûb er-Râzî (ö. 447), Şâfiî âlimi"),
           "muammal-name": NP("الْمُؤَمَّل", "al-Muʾammal — al-Muʾammal ibn al-Ḥasan, who saw Sulaym and told of it", "el-Müemmel — el-Müemmel b. el-Hasan; Süleym'i gören ve anlatan kişi"),
           "hafiya-pen": NV("حَفِيَ", "ح ف ي", 1, "to be worn thin, to grow blunt — here a pen's nib; (elsewhere) to go barefoot", "aşınmak, körelmek — burada kalemin ucu; (başka yerde) yalınayak olmak", 4),
           "qatta-pen": NV("قَطَّ", "ق ط ط", 1, "to trim the nib of a pen across, to cut crosswise (doubled: قَطَّ يَقُطُّ)", "kalemin ucunu kesip düzeltmek, enine kesmek (muzâaf: قَطَّ يَقُطُّ)", 5),
           "farigh": NN("فَارِغ", "ف ر غ", "empty; free, with nothing to do (ism fāʿil of فَرَغَ)", "boş; işsiz, boşta (فَرَغَ'nin ism-i fâili)", 2)},
      note=("وَالْفَصْلُ الثَّانِي لَفْظُ الْكِتَابِ نَفْسُهُ، وَالرَّاوِي شَيْخُ ابْنِ عَسَاكِرَ أَبُو الْفَرَجِ الْإِسْفَرَايِينِيُّ. ", "THE WORDS OF THE BOOK: chapter 2 is the book's own text (the teller is Ibn ʿAsākir's shaykh Abū al-Faraj al-Isfarāyīnī); the e-text leaves many of its vowels out and those are ours, «فَعَلِمَ» read in the active among them. ", "KİTABIN SÖZÜ: 2. bölüm kitabın kendi metnidir (anlatan, İbn Asâkir'in hocası Ebü'l-Ferec el-İsferâyînî'dir). Dijital metin birçok harekeyi yazmaz; onları biz koyduk, ma'lûm okuduğumuz «فَعَلِمَ» de bunlardandır. "),
      more=("وَفِي ذَلِكَ الْكِتَابِ أَنَّهُ كَانَ يَذْكُرُ اللَّهَ، وَفِي الْمَصْدَرِ «يَقْرَأُ». ", "(That book explains the moving lips as remembrance of God; the source says that he was reading.) ", "(O kitap dudakların kıpırdamasını zikir diye açıklar; kaynak ise «okuyordu» der.) "),
      vow2=("وَضَبْطُ الْفَصْلِ الثَّانِي ضَبْطُ الْكِتَابِ فِيمَا ضَبَطَهُ، وَسَائِرُهُ مِنَّا. ", "chapter 2 keeps the vowels the book prints, and the rest of them are ours", "2. bölümde kitabın yazdığı harekeler korunmuştur, kalanı bizdendir"),
      text_title=CH2, text=[
       ("And al-Muʾammal ibn al-Ḥasan told me that he saw Sulaym when his pen had worn down,", "El-Müemmel b. el-Hasan da bana anlattı: Süleym'i, kalemi körelmişken görmüş;",
        [HADDATHANI(pre=("wa",)), NM("الْمُؤَمَّلُ", "muammal-name", "fail"), BN_("raf", MM), NM("الْحَسَنِ", "hasan-name", "mi"), INNA_P("أَنَّهُ", "anna", "هُ", MM, cl=(" — وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ ثَانٍ لِـ«حَدَّثَ»", "; the maṣdar it makes is the second object of «told», in the seat of nasb", "; müevvel masdar «حَدَّثَ» fiilinin ikinci mef'ûlü olarak mahallen mansûb")), V("رَأَى", "raa", MM, cl=KH_ANNA), NM("سُلَيْمًا", "sulaym-razi", "maful"), V("حَفِيَ", "hafiya-pen", cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ عَلَى تَقْدِيرِ «قَدْ»", "; the clause is a ḥāl with قَدْ understood, in the seat of nasb", "; cümle, «قَدْ» takdiriyle hâl olarak mahallen mansûb")), JP("عَلَيْهِ", "هِ", H("حَفِيَ", "wore down"), SU), F("الْقَلَمُ،", "qalam")]),
       ("and that until he had trimmed it he went on moving his lips;", "onu yontup düzeltinceye kadar dudaklarını kıpırdatıp durmuş;",
        [PART("فَإِلَى", "ila", "حَرْفُ جَرٍّ يُفِيدُ انْتِهَاءَ الْغَايَةِ، وَالْجَارُّ وَالْمَجْرُورُ بَعْدَهُ مُتَعَلِّقَانِ بِـ«يُحَرِّكُ».", "إِلَى «until» is a jarr letter for the end of a stretch; the phrase hangs on «moving».", "«İlâ» gâyenin sonunu bildiren cer harfi; câr-mecrûr «يُحَرِّكُ» fiiline müteallik.", ["huruf-jarr"], pre=("fa",), pos="prep"),
         tok("أَنْ", "an-masdariyya", "part", ["an-masdariyya"], "حَرْفٌ مَصْدَرِيٌّ مَبْنِيٌّ عَلَى السُّكُونِ — وَالْمَصْدَرُ الْمُؤَوَّلُ مِنْهُ وَمِنَ الْفِعْلِ الْمَاضِي بَعْدَهُ فِي مَحَلِّ جَرٍّ بِـ«إِلَى».", "أَنْ, a particle that turns the verb into a maṣdar — the maṣdar it makes with the past verb after it is in the seat of jarr after إِلَى.", "«En» masdar harfi — sonrasındaki mâzî fiille yaptığı masdar «ilâ» ile mahallen mecrûrdur."),
         V("قَطَّهُ", "qatta-pen", SU, enc="هُ", encref=("الْقَلَمِ", "the pen", "kalem")),
         NO_HOLLOW(KANA("جَعَلَ", "m", ("هُوَ", SU), lex="jaala")), V("يُحَرِّكُ", "harraka", SU, k="u", cl=KH_FIL), n_("شَفَتَيْهِ،", "shafa-lip", "maful", "nasb", sign="du", enc="هِ", ref=SU)]),
       ("so he understood that he was reading alongside his mending of the pen,", "bundan anlamış ki kalemi düzeltirken bir yandan okuyor,",
        [V("عَلِمَ", "alima", MM, pre="fa"), INNA_P("أَنَّهُ", "anna", "هُ", SU, cl=(" — وَالْمَصْدَرُ الْمُؤَوَّلُ سَدَّ مَسَدَّ مَفْعُولَيْ «عَلِمَ»", "; its clause fills the place of the two objects of «knew»", "; cümlesi «عَلِمَ» fiilinin iki mef'ûlünün yerini tutar")), V("يَقْرَأُ", "qaraa", SU, k="u", cl=KH_ANNA), JF("bi", "إِزَاءِ", "iza", H("يَقْرَأُ", "reading"), mudaf=True), I("إِصْلَاحِهِ", "islah", enc="هِ", ref=SU, note=(" — مِنْ إِضَافَةِ الْمَصْدَرِ إِلَى فَاعِلِهِ", " — a maṣdar annexed to its doer", " — masdar fâiline muzâftır")), n_("الْقَلَمَ،", "qalam", "maful", "nasb", note=(" — مَفْعُولُ الْمَصْدَرِ «إِصْلَاحِ»", " — of the maṣdar «mending»", " — «إِصْلَاح» masdarının mef'ûlü"), g=("imal-al-masdar",))]),
       ("lest any time should pass over him while he was idle — or as he said it.", "üzerinden boş bir vakit geçmesin diye. Yahut nasıl dediyse öyle.",
        [LILA(H("يَقْرَأُ", "reading")), V("يَمْضِيَ", "mada", k="usla"), JP("عَلَيْهِ", "هِ", H("يَمْضِيَ", "pass"), SU), F("زَمَانٌ", "zaman"), HALIYA(P("هُوَ", "huwa", SU, pre="wa")), K("فَارِغٌ،", "farigh"),
         PART("أَوْ", "aw", "حَرْفُ عَطْفٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "«or», a conjunction.", "«yahut», atıf harfi.", ["atf-nasaq"]),
         PART("كَمَا", "kama", "الْكَافُ حَرْفُ تَشْبِيهٍ وَجَرٍّ، وَ«مَا» مَصْدَرِيَّةٌ، وَالْمَصْدَرُ الْمُؤَوَّلُ مِنْهَا وَمِنَ الْفِعْلِ بَعْدَهَا مَجْرُورٌ بِالْكَافِ — أَيْ: قَالَ هَذَا أَوْ مِثْلَ قَوْلِهِ.", "The kaf likens and is a jarr letter; مَا turns the verb after it into a maṣdar, in jarr after the kaf — «he said this, or something like it».", "Kâf teşbih ve cer harfi; «mâ» masdariyye, sonrasındaki fiille yaptığı masdar kâf ile mecrûr — «böyle dedi, yahut buna benzer bir şey».", ["huruf-jarr"]),
         V("قَالَ.", "qala", MM)])])
