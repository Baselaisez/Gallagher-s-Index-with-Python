"""Author content/samples/sabr-asad-wa-al-maa — Asad ibn al-Furāt at the door of Muḥammad ibn al-Ḥasan (v494-SAF).

RECEIVED TEXT, VERBATIM: Abū Bakr al-Mālikī, Riyāḍ al-nufūs 1:258 (Shamela 148883, page 290): research/sources/sabr-asad-wa-al-maa-src.txt.
Two reports that stand one after the other on the page: chapter 1 and chapter 2.
Run: python3 tools/authoring/author_sabr_asad_wa_al_maa.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from sabr494_common import *

SLUG = "sabr-asad-wa-al-maa"
TITLES = [{"ar": "قَدَحٌ فِيهِ مَاءٌ", "en": "A Cup of Water", "tr": "Bir Tas Su"}, {"ar": "مَاءُ السَّبِيلِ", "en": "Water for the Wayfarer", "tr": "Sebil Suyu"}]
AS = ("أَسَدٍ", "Asad", "Esed"); SU = ("سُلَيْمَانَ", "Sulaymān", "Süleyman"); MU = ("مُحَمَّدِ بْنِ الْحَسَنِ", "Muḥammad ibn al-Ḥasan", "Muhammed b. el-Hasan"); WA = ("الْمَاءِ", "the water", "su")
CUP = ("الْقَدَحِ", "the cup", "tas"); WHAT = ("«مَا»", "«what»", "«mâ»"); SER = ("الْخَادِمِ", "the servant", "hizmetçi"); MAN = ("«إِنْسَانٍ»", "the man", "«insân»"); PUR = ("الصُّرَّةِ", "the purse", "kese"); NAF = ("النَّفَقَةِ", "the money", "para"); MAW = ("«مَوْلَايَ»", "«my master»", "«mevlâye»"); ML = ("الدَّرَاهِمِ", "the money", "para")
def MUHAMMAD(role, case=None, lex="muhammad", form=None, by=None, p=None):
    c = case or {"majr": "jarr", "mi": "jarr", "fail": "raf"}[role]
    f = {"raf": "مُحَمَّدُ", "jarr": "مُحَمَّدِ"}[c]
    return [NAME(f, "muhammad", role, c, by=by, note=(" — وَحُذِفَ تَنْوِينُهُ لِوَصْفِهِ بِـ«ابْنٍ»", " — it loses its tanwin because «son of» describes it", " — «oğlu» ile vasıflandığı için tenvini düşer")), *IBN_BN(c, "الْحَسَنِ", "hasan-name", (f, "Muḥammad", "Muhammed"), pos="propn", p=p)]
def MUH_LI(p=None):
    return [NAME("لِمُحَمَّدِ", "muhammad", "majr", pre=("li",), note=ADD((" — وَحُذِفَ تَنْوِينُهُ لِوَصْفِهِ بِـ«ابْنٍ»", " — it loses its tanwin because «son of» describes it", " — «oğlu» ile vasıflandığı için tenvini düşer"), HG(hg("قَالَ", "said", "«kāle»ye")))), *IBN_BN("jarr", "الْحَسَنِ", "hasan-name", ("مُحَمَّدِ", "Muḥammad", "Muhammed"), pos="propn", p=p)]
AN_KH = (" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ «أَنَّ»", "; the clause is the predicate of أَنَّ, in the seat of raf'", "; cümle enne'nin haberi olarak mahallen merfû")
def ANNAHU(full, enc, ref, seat): return INNA_P(full, "anna", enc=enc, ref=ref, cl=seat)

S1 = [
 SEN(1, "Sulaymān ibn Sālim related from Asad that he said to Muḥammad ibn al-Ḥasan:", "Süleyman b. Sâlim, Esed'den aktardı: Esed, Muhammed b. el-Hasan'a şöyle demiş:",
 [VERB("ذَكَرَ", "dhakara", "m", doer_after=True), NAME("سُلَيْمَانُ", "sulayman", "fail", dipt="nun", g=["mamnu-min-sarf"]), *IBN_BN("raf", "سَالِمٍ", "salim-name", ("سُلَيْمَانُ", "Sulaymān", "Süleyman"), pos="propn"),
  AN("عَنْ", hg("ذَكَرَ", "related", "«zekere»ye")), NAME("أَسَدٍ", "asad-furat", "majr", by="عَنْ"), ANNAHU("أَنَّهُ", "هُ", AS, (" — وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«ذَكَرَ»", "; the maṣdar it makes is the object of «related»", "; oluşan masdar «zekere»nin mef'ûlüdür")),
  VERB("قَالَ", "qala", "m", g=["hollow-verbs"], hid="هُوَ", ref=AS, cl=AN_KH), *MUH_LI(p=":")]),
 SEN(2, "«I am a stranger with little money; there is little to be heard from you, and those who ask it are many.", "«Ben garibim, harçlığım az. Senden dinleme imkânı az, isteyen ise çok.",
 [INNA_P("إِنِّي", "inna", enc="ي", ref=AS, cl=MAQUL_N), NOUN("غَرِيبٌ", "gharib", "khinna"), NOUN("قَلِيلُ", "qalil", "khinna", mudaf=True, g=["idafa-lafziyya"], note=(" — خَبَرٌ ثَانٍ", " — a second predicate", " — ikinci haber")), NOUN("النَّفَقَةِ", "nafaqa", "mi", p="،"),
  NOUN("وَالسَّمَاعُ", "samaa", "mubt", pre=("wa",)), PRON_J("مِنْكَ", "min", "كَ", hg("السَّمَاعُ", "hearing", "«es-semâ»a"), MU), NOUN("نَزْرٌ", "nazr", "khabar", p="،"),
  NOUN("وَالطَّلَبُ", "talab", "mubt", pre=("wa",)), NOUN("عِنْدَكَ", "inda", "zarf", "nasb", enc="كَ", ref=MU, note=(" — مُتَعَلِّقٌ بِـ«الطَّلَبُ»", " — it hangs on «asking»", " — «et-taleb»e müteallik")), NOUN("كَثِيرٌ", "kathir", "khabar", p=".")]),
 SEN(3, "What can I do?»", "Ne yapabilirim?»",
 [PART("فَمَا", "ma-istifham", "اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ خَبَرٌ مُقَدَّمٌ.", "«What?», a question noun, built on sukūn, in the seat of raf' as the khabar, placed first.", "Soru ismi «mâ», sükûn üzere mebnî, öne alınmış haber, mahallen merfû.", ["al-istifham"], pre=("fa",), pos="pron"),
  NOUN("حِيلَتِي", "hila", "mubtm", sign="ya", enc="ي", ref=AS, g=["ya-al-mutakallim"], p="؟")]),
 SEN(4, "He said to me: «Hear with the Iraqis by day, and the night I have set apart for you alone;", "Bana dedi ki: «Gündüz Iraklılarla birlikte dinle; geceyi ise yalnız sana ayırdım.",
 [QALA_HID(MU, pre=("fa",), p=None), PRON_J("لِي", "li", "ي", hg("قَالَ", "said", "«kāle»ye"), AS, p=":"), VERB("اسْمَعْ", "samia", "amr", g=["imperative-amr"], cl=MAQUL), NOUN("مَعَ", "maa", "zarf", "nasb", mudaf=True, note=(" — مُتَعَلِّقٌ بِـ«اسْمَعْ»", " — it hangs on «hear»", " — «isma'»a müteallik")),
  NOUN("الْعِرَاقِيِّينَ", "iraqi", "mi", sign="smp", g=["ism-mansub", "jam-mudhakkar-salim"]), NOUN("بِالنَّهَارِ", "nahar", "majr", pre=("bi",), note=HG(hg("اسْمَعْ", "hear", "«isma'»a")), p="،"),
  PART("وَقَدْ", "qad", "حَرْفُ تَحْقِيقٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "قَدْ, the particle of assurance.", "«Kad» tahkîk harfi.", ["qad-harf"], pre=("wa",)), VERB("جَعَلْتُ", "jaala", "mtu"), PRON_J("لَكَ", "li", "كَ", hg("جَعَلْتُ", "set apart", "«cealtü»ye"), AS), NOUN("اللَّيْلَ", "layl", "maful"),
  NOUN("وَحْدَكَ", "wahda", "hal", enc="كَ", ref=AS, note=(" — مِنَ الْكَافِ فِي «لَكَ»", " — of the «you» in «for you»", " — «leke»deki «sen»den"), p=".")]),
 SEN(5, "come and spend the night at my house, and I will read it to you.»", "Gelir, geceyi yanımda geçirirsin; ben de sana dinletirim.»",
 [VERB("فَتَأْتِي", "ata", "uy", g=["naqis-verbs", "mahmuz-verbs"], hid="أَنْتَ", ref=AS, pre=("fa",)), VERB("فَتَبِيتُ", "bata", "u", g=["hollow-verbs"], hid="أَنْتَ", ref=AS, pre=("fa",)),
  NOUN("عِنْدِي", "inda", "zarf", "nasb", sign="ya", enc="ي", ref=MU, note=(" — مُتَعَلِّقٌ بِـ«تَبِيتُ»", " — it hangs on «spend the night»", " — «tebîtü»ye müteallik"), p="،"),
  VERB("وَأُسْمِعُكَ", "asmaa-tf", "u", form="form-iv-verbs", enc="كَ", encref=AS, hid="أَنَا", ref=MU, pre=("wa",), p=".")]),
 SEN(6, "He said: So I used to spend the night at his house, and I was in a room in his covered gallery, while he lived in the upper storey; and he would come down to me.",
     "Esed dedi ki: Geceleri onun evinde kalırdım. Ben üstü örtülü sofasındaki bir odadaydım, o ise üst katta otururdu; yanıma inerdi.",
 [QALA_HID(AS), KANA("فَكُنْتُ", "mtu", pre=("fa",)), VERB("أَبِيتُ", "bata", "u", g=["hollow-verbs"], hid="أَنَا", ref=AS, cl=KH_KANA), NOUN("عِنْدَهُ", "inda", "zarf", "nasb", enc="هُ", ref=MU, note=(" — مُتَعَلِّقٌ بِـ«أَبِيتُ»", " — it hangs on «spend the night»", " — «ebîtü»ye müteallik"), p="،"),
  KANA("وَكُنْتُ", "mtu", pre=("wa",)), PREPT("فِي", "fi", KHM("خَبَرِ كَانَ", "predicate of kāna", "kâne'nin haberine")), NOUN("بَيْتٍ", "bayt", "majr", by="فِي"), PREPT("فِي", "fi", KHM("نَعْتٍ لِـ«بَيْتٍ»", "adjective of «a room»", "«beyt»in na'tına")), NOUN("سَقِيفَتِهِ", "saqifa", "majr", by="فِي", enc="هِ", ref=MU, p="،"),
  KANA("وَكَانَ", "m", ("هُوَ", MU), pre=("wa",)), VERB("يَسْكُنُ", "sakana", "u", hid="هُوَ", ref=MU, cl=KH_KANA), NOUN("الْعُلْوَ", "ulw", "maful", p="،"),
  KANA("فَكَانَ", "m", ("هُوَ", MU), pre=("fa",)), VERB("يَنْزِلُ", "nazala", "u", hid="هُوَ", ref=MU, cl=KH_KANA), PRON_J("إِلَيَّ", "ila", "يَّ", hg("يَنْزِلُ", "come down", "«yenzilü»ye"), AS, p=".")]),
 SEN(7, "He would set before him a cup with water in it, then begin to read.", "Önüne, içinde su bulunan bir tas koyar, sonra okumaya başlardı.",
 [VERB("وَيَجْعَلُ", "jaala", "u", hid="هُوَ", ref=MU, pre=("wa",)), NOUN("بَيْنَ", "bayna", "zarf", "nasb", mudaf=True, note=(" — مُتَعَلِّقٌ بِـ«يَجْعَلُ»", " — it hangs on «set»", " — «yec'alü»ye müteallik")), NOUN("يَدَيْهِ", "yad", "mi", sign="du", enc="هِ", ref=MU, g=["al-muthanna"]),
  NOUN("قَدَحًا", "qadah", "maful"), PRON_J("فِيهِ", "fi", "هِ", KHM("خَبَرٍ مُقَدَّمٍ", "predicate, placed first", "öne alınmış habere"), CUP), NOUN("الْمَاءُ", "ma-water", "mubtm", note=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ نَعْتٌ لِـ«قَدَحًا»", "; the clause is an adjective of «a cup», in the seat of nasb", "; cümle «tas»in na'tı, mahallen mansûb"), g=["jumla-sifa"], p="،"),
  THUMMA(), VERB("يَأْخُذُ", "akhadha", "u", g=["mahmuz-verbs"], hid="هُوَ", ref=MU), PREPT("فِي", "fi", hg("يَأْخُذُ", "begin", "«ye'huzü»ye")), NOUN("الْقِرَاءَةِ", "qiraa", "majr", by="فِي", g=["masdar"], p=".")]),
 SEN(8, "When the night grew long for him and he saw me doze, he would fill his hand and sprinkle my face with it, and I would wake.", "Gece uzayıp da uyukladığımı görünce avucunu suyla doldurup yüzüme serper, ben de uyanırdım.",
 [IDHA_SH(pre=("fa",)), VERB("طَالَ", "tala-long", "m", g=["hollow-verbs"], doer_after=True, cl=IDHA_SHART), PRON_J("عَلَيْهِ", "ala", "هِ", hg("طَالَ", "grew long", "«tâle»ye"), MU), NOUN("اللَّيْلُ", "layl", "fail"),
  VERB("وَرَآنِي", "raa", "ma", g=["naqis-verbs", "mahmuz-verbs"], enc="نِي", encref=AS, hid="هُوَ", ref=MU, note=WIQAYA, pre=("wa",)), QAD(), VERB("نَعَسْتُ", "naasa", "mtu", cl=HALCL, p="،"),
  VERB("مَلَأَ", "malaa", "m", g=["mahmuz-verbs"], hid="هُوَ", ref=MU, cl=JAWAB_IDHA), NOUN("يَدَهُ", "yad", "maful", enc="هُ", ref=MU), VERB("وَنَضَحَ", "nadaha", "m", hid="هُوَ", ref=MU, pre=("wa",)), PRON_J("بِهِ", "bi", "هِ", hg("نَضَحَ", "sprinkle", "«nedaha»ya"), WA),
  PREPT("فِي", "fi", hg("نَضَحَ", "sprinkle", "«nedaha»ya")), NOUN("وَجْهِي", "wajh", "majr", by="فِي", sign="ya", enc="ي", ref=AS, g=["ya-al-mutakallim"], p="،"), VERB("فَأَنْتَبِهُ", "intabaha", "u", form="form-viii-verbs", hid="أَنَا", ref=AS, pre=("fa",), p=".")]),
 SEN(9, "That was my way and his way, until I had finished all that I wanted to hear from him.", "Ondan dinlemek istediklerimin hepsini bitirinceye kadar benim de onun da hâlimiz böyleydi.",
 [KANA("وَكَانَ", "m", "after", pre=("wa",)), ISHARA_T("ذٰلِكَ", "dhalika", "فِي مَحَلِّ رَفْعٍ اسْمُ كَانَ", "in the seat of raf', the noun of kāna", "mahallen merfû, kâne'nin ismi", built="الْفَتْحِ"), NOUN("دَأْبِي", "dab", "khk", sign="ya", enc="ي", ref=AS, g=["ya-al-mutakallim"]), NOUN("وَدَأْبَهُ", "dab", "atf", "nasb", enc="هُ", ref=MU, pre=("wa",)),
  HATTA_IBT(), VERB("أَتَيْتُ", "ata", "mtu", g=["naqis-verbs", "mahmuz-verbs"], note=(" — وَ«أَتَى عَلَى الشَّيْءِ»: فَرَغَ مِنْهُ", " — «to come upon a thing» means to finish it", " — «etâ alâ»: bitirdi")), PREPT("عَلَى", "ala", hg("أَتَيْتُ", "finished", "«eteytü»ye")),
  MA_L("فِي مَحَلِّ جَرٍّ بِـ«عَلَى»", "«alâ» ile mahallen mecrûr", "in the seat of jarr after عَلَى"), VERB("أُرِيدُ", "arada", "u", form="form-iv-verbs", g=["hollow-verbs"], hid="أَنَا", ref=AS, cl=SILA_),
  PREPT("مِنَ", "min", KHM("حَالٍ مِنْ «مَا»", "ḥāl of «what»", "«mâ»nın hâline")), NOUN("السَّمَاعِ", "samaa", "majr", by="مِنْ"), PRON_J("عَلَيْهِ", "ala", "هِ", hg("السَّمَاعِ", "hearing", "«es-semâ»a"), MU, p=".")]),
]
S2 = [
 SEN(1, "Asad, God the Exalted have mercy on him, said: One day I was sitting in Muḥammad ibn al-Ḥasan's circle when a man called out: «Water, free for all!»", "Esed (Allah teâlâ ona rahmet etsin) dedi ki: Bir gün Muhammed b. el-Hasan'ın ders halkasında oturuyordum; derken biri «Sebil suyu!» diye seslendi.",
 [QALA_AFTER(), NAME("أَسَدٌ", "asad-furat", "fail"), VERB("رَحِمَهُ", "rahima", "m", enc="هُ", encref=AS, doer_after=True, g=["jumla-mutarida"], cl=(" — وَالْجُمْلَةُ دُعَاءٌ مُعْتَرِضٌ لَا مَحَلَّ لَهَا", "; the prayer is set in between and has no seat", "; dua araya girmiştir, mahalli yoktur")), ALLAH_FAIL(), TAALA(p=":"),
  KANA("وَكُنْتُ", "mtu", pre=("wa",)), NOUN("يَوْمًا", "yawm", "zarf", "nasb"), NOUN("جَالِسًا", "jalis-sitting", "khk", g=["ism-fail"]), PREPT("فِي", "fi", hg("جَالِسًا", "sitting", "«câlisen»e")), NOUN("حَلْقَةِ", "halqa", "majr", by="فِي", mudaf=True), *MUHAMMAD("mi", p="،"),
  HATTA_IBT(), VERB("صَاحَ", "saha-shout", "m", g=["hollow-verbs"], doer_after=True), NOUN("صَائِحٌ", "saih", "fail", g=["ism-fail"], p=":"), NOUN("الْمَاءُ", "ma-water", "mubt", note=(" — وَالْجُمْلَةُ مَحْكِيَّةٌ بِـ«صَاحَ»", "; the clause is what the man called out", "; cümle, seslenenin sözüdür («sâha» ile hikâye edilir)")), NOUN("لِلسَّبِيلِ", "sabil", "majr", pre=("li",), note=HG(KHM("خَبَرٍ", "predicate", "habere")), p="!")]),
 SEN(2, "I got up at once and drank some of the water, then came back to the circle.", "Hemen kalkıp o sudan içtim, sonra halkaya geri döndüm.",
 [VERB("فَقُمْتُ", "qama", "mtu", g=["hollow-verbs"], pre=("fa",)), NOUN("مُبَادِرًا", "mubadir", "hal", g=["ism-fail"]), VERB("فَشَرِبْتُ", "shariba", "mtu", pre=("fa",)), PREPT("مِنَ", "min", hg("شَرِبْتُ", "drank", "«şeribtü»ye")), NOUN("الْمَاءِ", "ma-water", "majr", by="مِنْ", p="،"),
  THUMMA(), VERB("رَجَعْتُ", "rajaa", "mtu"), PREPT("إِلَى", "ila", hg("رَجَعْتُ", "came back", "«raca'tü»ye")), NOUN("الْحَلْقَةِ", "halqa", "majr", by="إِلَى", p=".")]),
 SEN(3, "Muḥammad ibn al-Ḥasan said to me: «Maghribī, you drank the wayfarers' water?»", "Muhammed b. el-Hasan bana, «Ey Mağribli, sebil suyundan mı içtin?» dedi.",
 [QALA_AFTER(pre=("fa",)), PRON_J("لِي", "li", "ي", hg("قَالَ", "said", "«kāle»ye"), AS), *MUHAMMAD("fail", p=":"), YA(), CALLED("مَغْرِبِيُّ", "maghribi", indef=True, g=["ism-mansub"], p="،"),
  VERB("شَرِبْتَ", "shariba", "mta", note=(" — وَالْكَلَامُ اسْتِفْهَامٌ حُذِفَتْ هَمْزَتُهُ", " — it is a question whose hamza is left out", " — hemzesi düşürülmüş bir sorudur"), cl=MAQUL), NOUN("مَاءَ", "ma-water", "maful", mudaf=True), NOUN("السَّبِيلِ", "sabil", "mi", p="؟")]),
 SEN(4, "I said: «God keep you well, I am a wayfarer too.»", "«Allah işini düzeltsin, ben de bir yolcuyum» dedim.",
 [VERB("فَقُلْتُ", "qala", "mtu", g=["hollow-verbs"], pre=("fa",), cl=QALA_W, p=":"), VERB("أَصْلَحَكَ", "aslaha", "m", form="form-iv-verbs", enc="كَ", encref=MU, doer_after=True, cl=(" — وَالْجُمْلَةُ دُعَائِيَّةٌ لَا مَحَلَّ لَهَا مِنَ الْإِعْرَابِ", "; the clause is a prayer and has no seat", "; cümle duadır, i'râbdan mahalli yoktur")), ALLAH_FAIL(p="،"),
  PART("وَأَنَا", "ana", "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ.", "«I», a detached pronoun, built on sukūn, in the seat of raf' as the mubtadaʾ.", "«Ene» munfasıl zamir, sükûn üzere mebnî, mübtedâ, mahallen merfû.", ["mubtada-khabar"], pre=("wa-isti",), pos="pron"), NOUN("ابْنُ", "ibn", "khabar", mudaf=True), NOUN("سَبِيلٍ", "sabil", "mi", p=".")]),
 SEN(5, "He said: Then I left; and when night came, there was a man knocking at the door.", "Dedi ki: Sonra ayrıldım. Gece olunca bir de baktım ki biri kapıyı çalıyor.",
 [QALA_HID(AS), THUMMA(), VERB("انْصَرَفْتُ", "insarafa", "mtu", form="form-vii-verbs", p="،"), LAMMA(), KANA("كَانَ", "m", ("هُوَ", ("الْوَقْتِ الْمَفْهُومِ مِنَ الْكَلَامِ", "the time, understood from the sentence", "sözden anlaşılan vakit")), cl=LAMMA_SHART),
  NOUN("عِنْدَ", "inda", "zarf", "nasb", mudaf=True, note=(" — مُتَعَلِّقٌ بِمَحْذُوفٍ خَبَرِ كَانَ", " — it hangs on the omitted predicate of kāna", " — kâne'nin mahzûf haberine müteallik")), NOUN("اللَّيْلِ", "layl", "mi"),
  PART("إِذَا", "idha", "حَرْفُ مُفَاجَأَةٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا مَحَلَّ لَهُ — وَالْجُمْلَةُ بَعْدَهُ جَوَابُ «لَمَّا».", "إِذَا of surprise, «and there…», a particle with no seat; the clause after it answers «when».", "«İzâ» ansızınlık (mufâcee) harfi, mahalli yoktur; sonraki cümle «lemmâ»nın cevabıdır.", ["al-kinayat-wal-zuruf-al-mabniyya"]),
  ANTA("أَنَا", "ana", AS), NOUN("بِإِنْسَانٍ", "insan", "majr", pre=("bi",), note=HG(KHM("خَبَرِ «أَنَا»", "predicate of «I»", "«ene»nin haberine"))), VERB("يَدُقُّ", "daqqa", "u", g=["doubled-verbs"], hid="هُوَ", ref=MAN, cl=NAAT_JARR), NOUN("الْبَابَ", "bab", "maful", p=".")]),
 SEN(6, "I went out to him, and it was Muḥammad ibn al-Ḥasan's servant.", "Çıkıp ona baktım; meğer Muhammed b. el-Hasan'ın hizmetçisiymiş.",
 [VERB("فَخَرَجْتُ", "kharaja", "mtu", pre=("fa",)), PRON_J("إِلَيْهِ", "ila", "هِ", hg("خَرَجْتُ", "went out", "«haractü»ye"), MAN, p="،"), FA_IDHA(), NOUN("خَادِمُ", "khadim", "khmh", mudaf=True, note=(" — تَقْدِيرُهُ: هُوَ", " — understood: «he (is)»", " — takdiri: «hüve»")), *MUHAMMAD("mi", p=".")]),
 SEN(7, "He said: «My master sends you greetings and says to you: ‹Only today did I learn that you are a wayfarer.", "Dedi ki: «Efendim sana selâm söylüyor ve diyor ki: ‹Yolcu olduğunu ancak bugün öğrendim.",
 [QALA_HID(SER, pre=("fa",)), NOUN("مَوْلَايَ", "mawla", "mubt", sign="maq", enc="يَ", ref=SER, g=["ism-maqsur-manqus", "ya-al-mutakallim"]), VERB("يَقْرَأُ", "qaraa", "u", g=["mahmuz-verbs"], hid="هُوَ", ref=MAW, cl=KH_MUB_CL), PRON_J("عَلَيْكَ", "ala", "كَ", hg("يَقْرَأُ", "sends", "«yakrau»ya"), AS), NOUN("السَّلَامَ", "salam", "maful"),
  VERB("وَيَقُولُ", "qala", "u", g=["hollow-verbs"], hid="هُوَ", ref=MAW, pre=("wa",), cl=QALA_W), PRON_J("لَكَ", "li", "كَ", hg("يَقُولُ", "says", "«yekūlü»ye"), AS, p=":"), MA_NAFIYA(), VERB("عَلِمْتُ", "alima", "mtu", cl=MAQUL),
  ANNAHU("أَنَّكَ", "كَ", AS, (" — وَالْمَصْدَرُ الْمُؤَوَّلُ سَدَّ مَسَدَّ مَفْعُولَيْ «عَلِمْتُ»", "; the maṣdar it makes stands for the two objects of «learn»", "; oluşan masdar «alimtü»nün iki mef'ûlünün yerini tutar")), NOUN("ابْنُ", "ibn", "khinna-anna", mudaf=True), NOUN("سَبِيلٍ", "sabil", "mi"),
  LINK(ILLA_HASR(), "istithna-mufarragh"), PREPT("فِي", "fi", hg("عَلِمْتُ", "learned", "«alimtü»ye")), NOUN("يَوْمِي", "yawm", "majr", by="فِي", sign="ya", enc="ي", ref=MU, g=["ya-al-mutakallim"], p=".")]),
 SEN(8, "Take this money, and use it for your needs.›»", "Bu harçlığı al, ihtiyacın için ondan yararlan.›»",
 [VERB("فَخُذْ", "akhadha", "amr", g=["imperative-amr", "mahmuz-verbs"], pre=("fa-fas",)), HADHIHI("فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ", "in the seat of nasb, the object", "mahallen mansûb mef'ûlün bih"), NOUN("النَّفَقَةَ", "nafaqa", "badal", "nasb", of=("هَذِهِ", "this", "hâzihî"), p="،"),
  VERB("فَاسْتَعِنْ", "istaana", "amr", form="form-x-verbs", g=["imperative-amr", "hollow-verbs"], pre=("fa",)), PRON_J("بِهَا", "bi", "هَا", hg("اسْتَعِنْ", "use", "«istein»e"), NAF), PREPT("عَلَى", "ala", hg("اسْتَعِنْ", "use", "«istein»e")), NOUN("حَاجَتِكَ", "haja", "majr", by="عَلَى", enc="كَ", ref=AS, p=".")]),
 SEN(9, "Then he handed me a heavy purse. I said to myself: «These are all dirhams,» and I was glad of it.", "Sonra bana ağır bir kese verdi. İçimden «Bunların hepsi dirhemdir» dedim ve buna sevindim.",
 [THUMMA(), VERB("دَفَعَ", "dafaa", "m", hid="هُوَ", ref=SER), PRON_J("إِلَيَّ", "ila", "يَّ", hg("دَفَعَ", "handed", "«defea»ya"), AS), NOUN("صُرَّةً", "surra", "maful"), NOUN("ثَقِيلَةً", "thaqil", "naat", "nasb", of=("صُرَّةً", "a purse", "surra"), p="،"),
  VERB("فَقُلْتُ", "qala", "mtu", g=["hollow-verbs"], pre=("fa",), cl=QALA_W), PREPT("فِي", "fi", hg("قُلْتُ", "said", "«kultü»ye")), NOUN("نَفْسِي", "nafs", "majr", by="فِي", sign="ya", enc="ي", ref=AS, g=["ya-al-mutakallim"], p=":"),
  HADHIHI("فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ", "in the seat of raf' as the mubtadaʾ", "mübtedâ, mahallen merfû"), NOUN("كُلُّهَا", "kull", "tawkid", "raf", enc="هَا", ref=ML), NOUN("دَرَاهِمُ", "dirham", "khabar", dipt="muntaha", g=["jam-taksir", "mamnu-min-sarf"], p="،"),
  VERB("فَفَرِحْتُ", "fariha", "mtu", pre=("fa",)), PRON_J("بِهَا", "bi", "هَا", hg("فَرِحْتُ", "was glad", "«ferihtü»ye"), PUR, p=".")]),
 SEN(10, "When I went into my lodging I opened it — and in it were eighty dinars!", "Kaldığım yere girince keseyi açtım; bir de baktım ki içinde seksen dinar var!",
 [LAMMA(), VERB("دَخَلْتُ", "dakhala", "mtu", cl=LAMMA_SHART), NOUN("مَنْزِلِي", "manzil", "maful", sign="ya", enc="ي", ref=AS, note=(" (عَلَى التَّوَسُّعِ، وَقِيلَ: ظَرْفُ مَكَانٍ)", " (by extension; some call it an adverb of place)", " (genişletme yoluyla; mekân zarfı diyen de vardır)"), g=["ya-al-mutakallim"]),
  VERB("فَتَحْتُهَا", "fataha", "mtu", enc="هَا", encref=PUR, cl=JAWAB_LAMMA, p="،"), FA_IDHA(), PRON_J("فِيهَا", "fi", "هَا", KHM("خَبَرٍ مُقَدَّمٍ", "predicate, placed first", "öne alınmış habere"), PUR), NOUN("ثَمَانُونَ", "thamanun", "mubtm", sign="bn", g=["asma-al-adad-fil-kafiya"]), NOUN("دِينَارًا", "dinar", "tamyiz", p="!")]),
]
NEW = {
 "asad-furat": NP("أَسَد", "Asad — Asad ibn al-Furāt (d. 213 AH), a scholar of Qayrawān who travelled to Medina and Iraq to learn", "Esed — Esed b. el-Furât (ö. 213), ilim için Medine'ye ve Irak'a giden Kayrevanlı âlim", level=3),
 "iraqi": NN("عِرَاقِيّ", "ع ر ق", "an Iraqi, one from Iraq", "Iraklı", 2),
 "nazr": NN("نَزْر", "ن ز ر", "little, scanty", "az, pek az", 4),
 "saqifa": NN("سَقِيفَة", "س ق ف", "a covered place, a roofed porch or gallery", "üstü örtülü yer, sofa, sundurma", 4),
 "ulw": NN("عُلْو", "ع ل و", "the upper storey, the top part", "üst kat, yukarısı", 4),
 "naasa": NV("نَعَسَ", "ن ع س", "I", "to doze, to grow sleepy", "uyuklamak, uykusu gelmek", 3),
 "mubadir": NN("مُبَادِر", "ب د ر", "hurrying, quick to act", "hemen davranan, acele eden", 3),
}
V_NEW = {"naasa": SG.sound1("fataha", "نَعَس", "نْعَس", "اِنْعَس", "نُعَاس", "نَاعِس", None, None, None, "مِنْ بَابِ فَتَحَ؛ وَ«نَعَسَ يَنْعُسُ» لُغَةٌ. وَهُوَ لَازِمٌ: نَعَسَ الرَّجُلُ: قَارَبَ النَّوْمَ.")}
CHANGED = []
MANIFEST = manifest376(SLUG, 3, {"ar": "أَسَدٌ وَالْمَاءُ", "en": "Asad and the Water", "tr": "Esed ve Su"},
 {"ar": "طَالِبُ عِلْمٍ غَرِيبٌ وَأُسْتَاذُهُ", "en": "A Student Far from Home and His Teacher", "tr": "Gurbetteki Talebe ile Hocası"}, "riyad",
 ("ج ١، ص ٢٥٨، تَرْجَمَةُ أَسَدِ بْنِ الْفُرَاتِ", "vol. 1, p. 258, the life of Asad ibn al-Furāt", "c. 1, s. 258, Esed b. el-Furât'ın hayatı"),
 ("خَبَرَانِ مُتَتَالِيَانِ: مِنْ «ذَكَرَ سُلَيْمَانُ بْنُ سَالِمٍ» إِلَى «مِنَ السَّمَاعِ عَلَيْهِ»، ثُمَّ إِلَى «ثَمَانُونَ دِينَارًا»", "two reports that follow each other: from «Sulaymān ibn Sālim related» to «hear from him», then on to «eighty dinars»", "art arda iki haber: «Zekera Süleymânü'bnü Sâlim»den «mine's-semâi aleyh»e, oradan da «semânûne dînârâ»ya kadar"),
 vow="none", changed=CHANGED,
 left=("مَا قَبْلَ الْخَبَرَيْنِ وَمَا بَعْدَهُمَا مِنَ التَّرْجَمَةِ", "the rest of the life before and after", "hayatın öncesi ve sonrası"),
 extra=SERIES(2, ("٤٥", "45"), ("وَمُحَمَّدُ بْنُ الْحَسَنِ هُوَ الشَّيْبَانِيُّ صَاحِبُ أَبِي حَنِيفَةَ (ت ١٨٩ هـ). ", "Muḥammad ibn al-Ḥasan is al-Shaybānī, the pupil of Abū Ḥanīfa (d. 189 AH). ", "Muhammed b. el-Hasan, Ebû Hanîfe'nin talebesi eş-Şeybânî'dir (ö. 189). ")),
 hoca=[("«وَالطَّلَبُ عِنْدَكَ كَثِيرٌ» read as the maṣdar «asking»; it may also be the plural of «طَالِبٌ», «those who ask», and Abū Ghudda gives «الطَّلَبَةُ»", "«ve't-talebü indeke kesîr» masdar («istek») olarak okundu; «tâlib»in çoğulu («isteyenler») da olabilir; Ebû Gudde'de «et-talebe» geçer"), ("the vowels of the whole passage, which is printed bare", "tamamı harekesiz basılan pasajın harekeleri")])
GLOSS_HERE = {"idha": ("when, whenever; of surprise: and there…!", "-dığı zaman; ansızlık bildirirken: bir de bakmış ki"), "bab": ("a door", "kapı"), "muhammad": ("Muḥammad — Muḥammad ibn al-Ḥasan al-Shaybānī (d. 189 AH), the teacher in this story", "Muhammed — bu hikâyedeki hoca: Muhammed b. el-Hasan eş-Şeybânî (ö. 189)"), "hasan-name": ("al-Ḥasan — a man's name: here the teacher's father", "el-Hasan — erkek adı: burada hocanın babası"),
 "sulayman": ("Sulaymān — Sulaymān ibn Sālim, who tells the story", "Süleyman — haberi anlatan Süleyman b. Sâlim"), "salim-name": ("Sālim — a man's name", "Sâlim — erkek adı"), "samaa": ("hearing (a text from a teacher)", "(hocadan) dinleme"), "talab": ("asking, seeking", "isteme, talep"),
 "asmaa-tf": ("to let someone hear, to read to him", "dinletmek, işittirmek"), "akhadha": ("to take; to begin (أَخَذَ فِي)", "almak; başlamak (أَخَذَ فِي)"), "jaala": ("to make, to set", "yapmak, koymak, ayırmak"), "qiraa": ("reading", "okuma"), "dab": ("habit, constant way", "âdet, değişmeyen hâl"), "ata": ("to come; to finish (أَتَى عَلَى)", "gelmek; bitirmek (أَتَى عَلَى)"),
 "nadaha": ("to sprinkle", "su serpmek"), "gharib": ("a stranger, far from home", "garip, gurbette olan"), "hila": ("a way out, a means", "çare"), "halqa": ("a circle of students", "ders halkası"), "sabil": ("way; water set out for anyone; ابْنُ سَبِيلٍ: a wayfarer", "yol; herkese verilen sebil suyu; ابْنُ سَبِيلٍ: yolcu"),
 "aslaha": ("to put right, to keep well", "düzeltmek, iyi etmek"), "daqqa": ("to knock", "(kapıyı) çalmak"), "mawla": ("master", "efendi"), "qaraa": ("to read; قَرَأَ عَلَيْهِ السَّلَامَ: to pass on greetings", "okumak; قَرَأَ عَلَيْهِ السَّلَامَ: selâm söylemek"), "istaana": ("to seek help; to make use of (بِهِ)", "yardım istemek; yararlanmak (بِهِ)"),
 "nafaqa": ("money to live on", "harçlık, geçim parası"), "thaqil": ("heavy", "ağır"), "manzil": ("lodging, house", "kalınan yer, ev"), "insarafa": ("to go away", "ayrılıp gitmek"), "sakana": ("to live in", "oturmak, bir evde yaşamak"), "alima": ("to know, to learn", "bilmek, öğrenmek"), "tala-long": ("to be long", "uzamak, uzun sürmek"),
 "insan": ("a person", "insan, biri"), "dafaa": ("to hand over (إِلَى)", "vermek, teslim etmek (إِلَى)"), "bayt": ("a room, a house", "oda, ev"), "intabaha": ("to wake up", "uyanmak"), "dhakara": ("to relate, to mention", "anlatmak, zikretmek"), "nafs": ("self", "kendi, iç"), "qama": ("to get up", "kalkmak"), "rahima": ("to have mercy on", "rahmet etmek"), "wahda": ("alone", "tek başına"), "arada": ("to want", "istemek"), "bata": ("to spend the night", "gecelemek")}
if __name__ == "__main__":
    finish(SLUG, TITLES, [S1, S2], NEW, MANIFEST, GLOSS_HERE, V_NEW=V_NEW, CHANGED=CHANGED)
