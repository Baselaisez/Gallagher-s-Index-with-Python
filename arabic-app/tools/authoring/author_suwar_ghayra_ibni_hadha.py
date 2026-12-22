"""Author content/samples/suwar-ghayra-ibni-hadha — «غَيْرَ ابْنِي هَذَا», on the shelf «الْأَخْبَار وَالتَّرَاجِم» (v373-SRC, round 7).

RECEIVED TEXT: ʿAbd al-Raḥmān Raʾfat al-Bāshā, «صور من حياة الصحابة» (Shamela 30089), vol. 1, the chapter «أنس بن مالك الأنصاري», printed p. 15
(Shamela p. 10): one whole section of the book, «مَا كَادَ الرَّسُولُ الْكَرِيمُ ﷺ يَسْتَقِرُّ بِالْمَدِينَةِ …» to «… وَضَمَّهُ إِلَى أَهْلِهِ.» — Umm Anas brings her
little son to the Prophet. The e-text is fully vowelled; its vowels are kept (the guard compares every word; no vowel of ours). The print's signs
«ﷺ» and «﵊» (one character each, not words) ride after the word they follow, as printed; its quotation marks round the mother's name are kept.
NOT SHELVED (v373-SRC round 7): the Ṣuwar series' rule (smoke «v365-S1»: one or two whole sections, 180–320 tokens in 2–4 chapters) does not
take this 72-token section, and the sections after it carry e-text misprints — parked for the owner's decision. Its guard passes (no vowel of
ours). Run, once the owner decides: python3 tools/authoring/author_suwar_ghayra_ibni_hadha.py --shelve
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stories365_common import *
import sarf_gen as SG

SLUG = "suwar-ghayra-ibni-hadha"
NB = ("النَّبِيِّ", "the Prophet", "Peygamber"); UM = ("أُمِّ أَنَسٍ", "Anas's mother", "Enes'in annesi"); AN_ = ("أَنَسٍ", "Anas", "Enes")
def H_(ar, en, tr): return ("بِـ«" + ar + "»", "«" + en + "»", "«" + tr + "»ya")
TITLES = [{"ar": "غَيْرَ ابْنِي هَذَا", "en": "None but This Son of Mine", "tr": "Bu Oğlumdan Başka"}]
S1 = [
 SEN(1, "Hardly had the noble Messenger ﷺ settled in Medina when al-Ghumayṣāʾ bint Milḥān, Anas's mother, came to him,", "Yüce Resûl ﷺ Medine'ye daha yerleşir yerleşmez, Enes'in annesi «Gumeysâ bint Milhân» ona geldi;",
 [PART("مَا", "ma-nafiya", "حَرْفُ نَفْيٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا عَمَلَ لَهُ.", "مَا «not», a negation that governs nothing.", "«Mâ» nefy harfi, amel etmez.", ["anwa-ma"]),
  PART("كَادَ", "kada", "فِعْلٌ مَاضٍ نَاقِصٌ مِنْ أَفْعَالِ الْمُقَارَبَةِ مَبْنِيٌّ عَلَى الْفَتْحِ، يَرْفَعُ الِاسْمَ وَيَنْصِبُ الْخَبَرَ.",
       "A defective past verb of nearness «was about to», built on fatḥa; it raises its noun and its predicate is in nasb.", "Mukâraba fiillerinden nâkıs mâzî «neredeyse … idi», fetha üzere mebnî; ismini ref', haberini nasb eder.",
       ["afal-al-muqaraba", "hollow-verbs"], pos="verb"),
  PART("الرَّسُولُ", "rasul", "اسْمُ «كَادَ» مَرْفُوعٌ بِالضَّمَّةِ.", "The noun of kāda, in raf': «the Messenger».", "Kâde'nin ismi, merfû: «Resûl».", ["afal-al-muqaraba"], pos="noun"),
  NOUN("الْكَرِيمُ", "karim", "naat", "raf", of=("الرَّسُولُ", "the Messenger", "Resûl"), p=" ﷺ"),
  VERB("يَسْتَقِرُّ", "istaqarra", "u", form="form-x-verbs", g=["doubled-verbs", "afal-al-muqaraba"], hid="هُوَ", ref=("الرَّسُولِ", "the Messenger", "Resûl"),
       cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ خَبَرُ «كَادَ»", "; the clause is the predicate of kāda, in the seat of nasb", "; cümle kâde'nin haberi, mahallen mansûb")),
  NOUN("بِالْمَدِينَةِ", "madina", "majr", pre=("bi",), note=(" — وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«يَسْتَقِرُّ»", " — the phrase hangs on «settle»", " — câr-mecrûr «yestekırru»ya müteallik"), p="؛"),
  PART("حَتَّى", "hatta", "حَرْفُ ابْتِدَاءٍ مَبْنِيٌّ عَلَى السُّكُونِ — وَ«مَا كَادَ … حَتَّى …»: لَمْ يَكَدْ يَفْعَلُ حَتَّى كَانَ كَذَا.",
       "حَتَّى opening a clause — «hardly … when …».", "«Hattâ» ibtidâ harfi — «… eder etmez …».", ["ila-hatta-fi-wal-ba-fil-kafiya"]),
  VERB("جَاءَتْهُ", "jaa", "mt", g=["hollow-verbs", "mahmuz-verbs"], enc="هُ", encref=NB, doer_after=True,
       cl=(" — وَالْجُمْلَةُ بَعْدَ «حَتَّى» ابْتِدَائِيَّةٌ لَا مَحَلَّ لَهَا", "; the clause after ḥattā opens anew and has no seat", "; «hattâ»dan sonraki cümle ibtidâiyye, mahalli yoktur")),
  NAME("الْغُمَيْصَاءُ", "ghumaysa", "fail", dipt="alif"),
  NOUN("بِنْتُ", "bint", "naat", "raf", mudaf=True, of=("الْغُمَيْصَاءُ", "al-Ghumayṣāʾ", "Gumeysâ")),
  NAME("مِلْحَانَ", "milhan", "mi", dipt="nun"),
  NOUN("أُمُّ", "umm", "badal", "raf", mudaf=True, of=("الْغُمَيْصَاءُ", "al-Ghumayṣāʾ", "Gumeysâ")),
  NAME("أَنَسٍ", "anas", "mi", p="،")]),
 SEN(2, "and with her was her little boy,", "yanında küçük oğlu vardı;",
 [PART("وَكَانَ", "kana", "فِعْلٌ مَاضٍ نَاقِصٌ مَبْنِيٌّ عَلَى الْفَتْحِ — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ.", "the defective past verb «was» — the clause is a ḥāl.", "nâkıs mâzî «idi» — cümle hâl.",
       ["kana-wa-akhawatuha", "hollow-verbs"], pre=("wa-hal",), pos="verb"),
  PART("مَعَهَا", "maa", "ظَرْفُ مَكَانٍ مَنْصُوبٌ مُتَعَلِّقٌ بِمَحْذُوفٍ خَبَرِ «كَانَ» مُقَدَّمٍ، مُضَافٌ، وَهَا ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ.",
       "مَعَ «with», an adverb in nasb standing for the predicate of kāna put first, annexed to «her».", "«Mea» mekân zarfı, mansûb; öne alınmış mahzûf kâne haberine müteallik, «hâ» zamirine muzâf.",
       ["maful-fih", "kana-wa-akhawatuha", "al-bariz-al-muttasil"], enc="هَا", pos="noun"),
  NOUN("غُلَامُهَا", "ghulam", "ismk", enc="هَا", ref=UM, note=(" — مُؤَخَّرٌ", " — put last", " — sonraya bırakılmış")),
  NOUN("الصَّغِيرُ", "saghir", "naat", "raf", of=("غُلَامُهَا", "her boy", "oğlu"), p="،")]),
 SEN(3, "he hurrying before her, his two locks swinging on his forehead …", "o, annesinin önünde koşuyor, iki perçemi alnında sallanıyordu …",
 [PART("وَهُوَ", "huwa", "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ، يَعُودُ عَلَى الْغُلَامِ.", "«he» (the boy), a detached pronoun, built, in the seat of raf' as the mubtadaʾ.",
       "«hüve» (çocuk) munfasıl zamir, mebnî, mahallen merfû mübtedâ.", ["al-hal-jumla-wa-rabituha", "al-mabni-wal-mudmar"], pre=("wa-hal",), pos="pron"),
  VERB("يَسْعَى", "saa-verb", "ua", g=["naqis-verbs"], hid="هُوَ", ref=("الْغُلَامِ", "the boy", "çocuk"), cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ الْمُبْتَدَإِ، وَجُمْلَةُ «وَهُوَ يَسْعَى» حَالٌ", "; the clause is the predicate, and «he hurrying» a ḥāl", "; cümle haber, «ve hüve yes'â» cümlesi hâl")),
  NOUN("بَيْنَ", "bayna", "zarf", mudaf=True, note=(" — ظَرْفُ مَكَانٍ مُتَعَلِّقٌ بِـ«يَسْعَى»", " — an adverb of place; it hangs on «hurrying»", " — mekân zarfı; «yes'â»ya müteallik")),
  NOUN("يَدَيْهَا", "yad", "mi", sign="du", enc="هَا", ref=UM, note=(" — وَحُذِفَتْ نُونُهُ لِلْإِضَافَةِ", " — its nūn dropped for the annexation", " — izâfet için nûnu düştü"), p="،"),
  NOUN("وَذُؤَابَتاهُ", "dhuaba", "mubt", sign="du", pre=("wa-hal",), enc="هُ", ref=("الْغُلَامِ", "the boy", "çocuk"), note=(" — وَحُذِفَتْ نُونُهُ لِلْإِضَافَةِ", " — its nūn dropped for the annexation", " — izâfet için nûnu düştü")),
  X("تَنُوسَانِ", "nasa-swing", "verb", ["hollow-verbs", "afal-khamsa"], "فِعْلٌ مُضَارِعٌ مَرْفُوعٌ بِثُبُوتِ النُّونِ لِأَنَّهُ مِنَ الْأَفْعَالِ الْخَمْسَةِ، وَأَلِفُ الِاثْنَيْنِ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ فَاعِلٌ — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ الْمُبْتَدَإِ، وَالْجُمْلَةُ الِاسْمِيَّةُ حَالٌ ثَانِيَةٌ.",
    "A present verb in raf' by the nūn that stays (one of the five verbs) «swing»; the alif of the two its doer — the predicate, and the nominal clause a second ḥāl.",
    "Nûnun sübûtuyla merfû muzâri «sallanırlar» (ef'âl-i hamse); tesniye elifi fâil — cümle haber, isim cümlesi ikinci hâl."),
  PREPT("عَلَى", "ala", H_("تَنُوسَانِ", "swing", "tenûsâni")),
  NOUN("جَبِينِهِ", "jabin", "majr", by="عَلَى", enc="هِ", ref=("الْغُلَامِ", "the boy", "çocuk"), p=" …")]),
 SEN(4, "Then she greeted the Prophet ﵊ and said:", "Sonra Peygamber'e ﵊ selâm verdi ve şöyle dedi:",
 [THUMMA(),
  X("حَيَّتِ", "hayya", "verb", ["form-ii-verbs", "naqis-verbs"], "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ الْمُقَدَّرِ عَلَى الْأَلِفِ الْمَحْذُوفَةِ لِالْتِقَاءِ السَّاكِنَيْنِ، وَالتَّاءُ لِلتَّأْنِيثِ وَكُسِرَتْ لِالْتِقَاءِ السَّاكِنَيْنِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هِيَ، يَعُودُ عَلَى أُمِّ أَنَسٍ.",
    "A past verb «greeted», built on a fatḥa estimated on the alif dropped before the ta; the ta of the feminine, given kasra before the article; its doer the hidden «she» (Anas's mother).",
    "Mâzî «selâm verdi», düşen elif üzerinde takdîrî fetha üzere mebnî; te'nîs tâsı, harf-i târiften önce kesre aldı; fâili gizli «hiye» (Enes'in annesi)."),
  NOUN("النَّبِيَّ", "nabi", "maful", p=" ﵊"),
  QALA("وَقَالَتْ", UM, pre=("wa",), kind="mt", hid="هِيَ")]),
 SEN(5, "O Messenger of Allah … there is no man or woman of the Anṣār left who has not brought you a gift,", "Ey Allah'ın Resûlü … Ensâr'dan sana bir hediye getirmemiş ne bir erkek ne bir kadın kaldı;",
 [YA(),
  NOUN("رَسُولَ", "rasul", "munada", mudaf=True, note=(" — مُنَادًى مُضَافٌ", " — a called noun that is annexed", " — muzâf münâdâ")),
  tok("اللَّهِ", "allah", "propn", ["idafa-definiteness"], "لَفْظُ الْجَلَالَةِ مُضَافٌ إِلَيْهِ مَجْرُورٌ بِالْكَسْرَةِ.", "The name of Allah, the second term of the iḍāfa, in jarr.", "Lafza-i celâl, muzâfun ileyh, mecrûr.", punct=" …"),
  PART("لَمْ", "lam-jazima", "حَرْفُ نَفْيٍ وَجَزْمٍ وَقَلْبٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "لَمْ «did not», a particle of negation and jazm that turns the present to the past.", "«Lem» — nefy, cezm ve kalb harfi.", ["lam-jazim"]),
  VERB("يَبْقَ", "baqiya", "uj", g=["naqis-verbs", "lam-jazim"], doer_after=True, note=(" — وَعَلَامَةُ جَزْمِهِ حَذْفُ حَرْفِ الْعِلَّةِ (الْأَلِفِ)", " — its jazm shown by dropping the weak letter (the alif)", " — cezmi illet harfinin (elif) hazfiyledir")),
  NOUN("رَجُلٌ", "rajul", "fail"),
  PART("وَلَا", "la-nafiya", "حَرْفٌ زَائِدٌ لِتَأْكِيدِ النَّفْيِ مَبْنِيٌّ عَلَى السُّكُونِ.", "لَا, extra, stressing the negation.", "«Lâ» nefyi te'kîd için zâid harf.", ["la-nafiya", "atf-nasaq"], pre=("wa",)),
  NOUN("امْرَأَةٌ", "imraa", "atf", "raf", of=("رَجُلٌ", "a man", "erkek")),
  PREPT("مِنَ", "min", H("بِمَحْذُوفٍ نَعْتٍ لِـ«رَجُلٌ» وَمَا عُطِفَ عَلَيْهِ", "an omitted adjective of «a man» and what is conjoined to it", "«racülün» ve ma'tûfunun mahzûf sıfatına")),
  NOUN("الْأَنْصَارِ", "ansar", "majr", by="مِنْ"),
  PART("إِلَّا", "illa", "أَدَاةُ حَصْرٍ لَا عَمَلَ لَهَا — وَالِاسْتِثْنَاءُ مُفَرَّغٌ مِنْ عُمُومِ الْأَحْوَالِ.", "إِلَّا «but», governing nothing — the exception is emptied from all states.", "«İllâ» hasr edatı — ahvâlin umumundan müferrağ istisna.",
       ["istithna-mufarragh", "istithna"]),
  PART("وَقَدْ", "qad", "حَرْفُ تَحْقِيقٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "قَدْ, a particle of realisation.", "«Kad» tahkîk harfi.", ["qad-harf", "al-hal-jumla-wa-rabituha"], pre=("wa-hal",)),
  VERB("أَتْحَفَكَ", "atkhafa", "m", form="form-iv-verbs", hid="هُوَ", ref=("كُلِّ وَاحِدٍ مِنْهُمْ", "each of them", "her biri"), enc="كَ", encref=NB,
       cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ", "; the clause is a ḥāl", "; cümle hâl")),
  NOUN("بِتُحْفَةٍ", "tuhfa", "majr", pre=("bi",), note=(" — وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«أَتْحَفَكَ»", " — the phrase hangs on «brought you»", " — câr-mecrûr «etḥafeke»ye müteallik"), p="،")]),
 SEN(6, "and I find nothing to give you but this son of mine …", "ben de sana hediye edecek bu oğlumdan başka bir şey bulamıyorum …",
 [tok("وَإِنِّي", "inna", "part", ["inna-wa-akhawatuha", "al-bariz-al-muttasil"], "الْوَاوُ عَاطِفَةٌ، وَإِنَّ حَرْفُ تَوْكِيدٍ وَنَصْبٍ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ فِي مَحَلِّ نَصْبٍ اسْمُهَا — وَالْجُمْلَةُ بَعْدَهَا خَبَرُهَا فِي مَحَلِّ رَفْعٍ.",
      "The waw conjoins; إِنَّ, a particle of emphasis; the speaker's ya its noun — the clause after it is its predicate.", "Vâv atıf; «inne» te'kîd ve nasb harfi; mütekellim yâsı ismi — sonraki cümle haberi.",
      segments=[seg("وَ", "wa", "conj"), seg("إِنِّ", "inna", "part"), seg("ي", "pron-1s", "pron")]),
  LA(),
  VERB("أَجِدُ", "wajada", "u", g=["mithal-verbs"], hid="أَنَا"),
  PART("مَا", "ma-mawsula", "اسْمٌ مَوْصُولٌ بِمَعْنَى «الَّذِي» مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ.", "«what» (= that which), a relative noun, built, in the seat of nasb as the object.", "«Mâ» («ellezî» anlamında) ism-i mevsûl, mebnî, mahallen mansûb mef'ûlün bih.", ["ism-mawsul"], pos="pron"),
  VERB("أُتْحِفُكَ", "atkhafa", "u", form="form-iv-verbs", hid="أَنَا", enc="كَ", encref=NB, cl=(" — وَالْجُمْلَةُ صِلَةُ «مَا» لَا مَحَلَّ لَهَا", "; the ṣila of «mā», with no seat", "; «mâ»nın sılası, mahalli yoktur")),
  PRON_J("بِهِ", "bi", "هِ", H_("أُتْحِفُكَ", "give you", "ütḥifüke"), ref=("«مَا»", "«what» — the returning pronoun", "«mâ» — âid zamir")),
  PART("غَيْرَ", "ghayr", "مَنْصُوبٌ عَلَى الِاسْتِثْنَاءِ بِالْفَتْحَةِ، مُضَافٌ — وَيَجُوزُ أَنْ يَكُونَ بَدَلًا مِنْ «مَا».", "«but», in nasb as the excepted, annexed — a badal of «mā» is also read.",
       "«Gayra» istisna üzere mansûb, muzâf — «mâ»dan bedel olması da câizdir.", ["istithna", "al-mustathna-badaluhu-wa-jarruh-wa-ghayr-wa-illa"], pos="noun"),
  NOUN("ابْنِي", "ibn", "mi", sign="ya", enc="ي", ref=("الْمُتَكَلِّمَةِ", "the speaker", "konuşan")),
  PART("هَذَا", "hadha", "اسْمُ إِشَارَةٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ بَدَلٌ مِنْ «ابْنِي».", "«this», a demonstrative, built, in the seat of jarr as a badal of «my son».", "«Hâzâ» işaret ismi, mebnî, mahallen mecrûr «ibnî»den bedel.",
       ["asma-al-ishara-wa-sighuha", "badal"], pos="pron", p=" …")]),
 SEN(7, "So take him, and let him serve you as long as you wish …", "Onu al, dilediğin sürece sana hizmet etsin …",
 [tok("فَخُذْهُ", "akhadha", "verb", ["imperative-amr", "al-bariz-al-muttasil", "maful-bihi"], "الْفَاءُ عَاطِفَةٌ، وَخُذْ فِعْلُ أَمْرٍ مَبْنِيٌّ عَلَى السُّكُونِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ وُجُوبًا تَقْدِيرُهُ: أَنْتَ، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ — وَأَصْلُ «خُذْ»: اُؤْخُذْ، حُذِفَتْ فَاؤُهُ تَخْفِيفًا.",
      "The fa conjoins; «take», an imperative built on sukūn; its doer the hidden «you»; «him» its object — خُذْ is اُؤْخُذْ with its first radical dropped for lightness.",
      "Fâ atıf; «huz» sükûn üzere mebnî emir; fâili gizli «ente»; zamir mef'ûlün bih — «huz» aslı «u'huz», fâ'ü'l-fiil hafiflik için düştü.",
      punct="،", segments=[seg("فَ", "fa", "conj"), seg("خُذْ", "akhadha", "verb"), seg("هُ", "pron-3ms", "pron")]),
  tok("فَلْيَخْدِمْكَ", "khadama-serve", "verb", ["lam-amr", "al-bariz-al-muttasil", "maful-bihi"], "الْفَاءُ عَاطِفَةٌ، وَاللَّامُ لَامُ الْأَمْرِ، وَيَخْدِمْ فِعْلٌ مُضَارِعٌ مَجْزُومٌ بِلَامِ الْأَمْرِ وَعَلَامَةُ جَزْمِهِ السُّكُونُ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى أَنَسٍ، وَالْكَافُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ — وَسُكِّنَتِ اللَّامُ بَعْدَ الْفَاءِ.",
      "The fa conjoins; the lam of command; «let him serve» in jazm by it, by sukūn; its doer the hidden «he» (Anas); «you» its object — the lam takes sukūn after the fa.",
      "Fâ atıf; emir lâmı; «yahdim» emir lâmıyla sükûnla meczûm; fâili gizli «hüve» (Enes); «ke» mef'ûlün bih — lâm fâdan sonra sükûn aldı.",
      segments=[seg("فَ", "fa", "conj"), seg("لْ", "lam-amr", "part"), seg("يَخْدِمْ", "khadama-serve", "verb"), seg("كَ", "pron-2ms", "pron")]),
  PART("مَا", "ma-masdariyya", "حَرْفٌ مَصْدَرِيٌّ ظَرْفِيٌّ مَبْنِيٌّ عَلَى السُّكُونِ.", "مَا of the maṣdar and of time «as long as».", "Masdariyye ve zarfiyye «mâ»sı «… sürece».", ["anwa-ma"]),
  VERB("شِئْتَ", "shaa", "mta", g=["hollow-verbs", "mahmuz-verbs"], cl=(" — وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ نَصْبٍ نَائِبٌ عَنْ ظَرْفِ الزَّمَانِ: مُدَّةَ مَشِيئَتِكَ", "; the maṣdar it makes stands for an adverb of time: «for as long as you wish»", "; te'vîlî masdar zaman zarfı yerinde: «dilediğin müddetçe»"), p=" …")]),
 SEN(8, "The Prophet ﷺ was glad of the little boy and smiled; he stroked his head with his noble hand, touched his locks with his gentle fingertips, and took him into his household.", "Peygamber ﷺ küçük çocuğa sevindi, güler yüz gösterdi; mübarek eliyle başını okşadı, nazik parmak uçlarıyla perçemine dokundu ve onu ailesine kattı.",
 [VERB("فَهَشَّ", "hashsha", "m", g=["doubled-verbs"], doer_after=True, pre=("fa",)),
  NOUN("النَّبِيُّ", "nabi", "fail", p=" ﷺ"),
  NOUN("لِلْفَتَى", "fata-youth", "majr", pre=("li",), sign="maq", note=(" — وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«هَشَّ»", " — the phrase hangs on «was glad»", " — câr-mecrûr «heşşe»ye müteallik")),
  NOUN("الصَّغِيرِ", "saghir", "naat", "jarr", of=("الْفَتَى", "the boy", "çocuk")),
  VERB("وَبَشَّ", "bashsha", "m", g=["doubled-verbs"], hid="هُوَ", ref=NB, pre=("wa",), p="،"),
  VERB("وَمَسَحَ", "masaha", "m", hid="هُوَ", ref=NB, pre=("wa",)),
  NOUN("رَأْسَهُ", "ras", "maful", enc="هُ", ref=AN_),
  NOUN("بِيَدِهِ", "yad", "majr", pre=("bi",), enc="هِ", ref=NB, note=(" — وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«مَسَحَ»", " — the phrase hangs on «stroked»", " — câr-mecrûr «meseha»ya müteallik")),
  NOUN("الشَّرِيفَةِ", "sharif", "naat", "jarr", of=("يَدِهِ", "his hand", "eli"), p="،"),
  VERB("وَمَسَّ", "massa", "m", g=["doubled-verbs"], hid="هُوَ", ref=NB, pre=("wa",)),
  NOUN("ذُؤَابَتَهُ", "dhuaba", "maful", enc="هُ", ref=AN_),
  NOUN("بِأَنَامِلِهِ", "anmula", "majr", pre=("bi",), enc="هِ", ref=NB, note=(" — جَمْعُ أُنْمُلَةٍ عَلَى صِيغَةِ مُنْتَهَى الْجُمُوعِ، وَجُرَّ بِالْكَسْرَةِ لِإِضَافَتِهِ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«مَسَّ»",
       " — the plural of «fingertip» on the furthest plural pattern, in jarr by the kasra because it is annexed; the phrase hangs on «touched»", " — «ünmüle»nin müntehe'l-cumû' çoğulu, muzâf olduğu için kesreyle mecrûr; câr-mecrûr «messe»ye müteallik")),
  NOUN("النَّدِيَّةِ", "nadiyy", "naat", "jarr", of=("أَنَامِلِهِ", "his fingertips", "parmak uçları"), p="،"),
  VERB("وَضَمَّهُ", "damma-verb", "m", g=["doubled-verbs"], hid="هُوَ", ref=NB, enc="هُ", encref=AN_, pre=("wa",)),
  PREPT("إِلَى", "ila", H_("ضَمَّهُ", "took him", "dammehû")),
  NOUN("أَهْلِهِ", "ahl", "majr", by="إِلَى", enc="هِ", ref=NB, p=".")]),
]
S1[0]["tokens"][8]["quoteBefore"] = '"'; S1[0]["tokens"][10]["quoteAfter"] = '"'
assert S1[0]["tokens"][8]["surface"]["full"] == "الْغُمَيْصَاءُ" and S1[0]["tokens"][10]["surface"]["full"] == "مِلْحَانَ"
CHAPS = [S1]
NEW_GLOSS = {
 "ghumaysa": NP("الْغُمَيْصَاء", "al-Ghumayṣāʾ (Umm Sulaym) bint Milḥān — the mother of Anas ibn Mālik", "el-Gumeysâ (Ümmü Süleym) bint Milhân — Enes b. Mâlik'in annesi", level=3),
 "milhan": NP("مِلْحَان", "Milḥān — the father of Umm Sulaym", "Milhân — Ümmü Süleym'in babası", level=4),
 "dhuaba": NN("ذُؤَابَة", "ذ أ ب", "a lock of hair hanging from the head (dual ذُؤَابَتَانِ)", "perçem, baştan sarkan saç örgüsü (tesniye: zuâbetân)", level=4),
 "nasa-swing": NV("نَاسَ", "ن و س", "I", "to swing, to dangle (نَاسَ يَنُوسُ)", "sallanmak, sarkıp oynamak (nâse yenûsu)", level=5),
 "atkhafa": NV("أَتْحَفَ", "ت ح ف", "IV", "to give (someone) a gift, to present (أَتْحَفَهُ بِكَذَا)", "hediye etmek, armağan sunmak", level=4),
 "tuhfa": NN("تُحْفَة", "ت ح ف", "a gift, a present (pl. تُحَف)", "hediye, armağan (çoğ. tuhaf)", level=3),
 "hashsha": NV("هَشَّ", "ه ش ش", "I", "to be glad, to welcome warmly (هَشَّ لَهُ يَهَشُّ)", "sevinmek, güler yüzle karşılamak", level=5),
 "bashsha": NV("بَشَّ", "ب ش ش", "I", "to smile, to show a cheerful face (بَشَّ يَبَشُّ)", "güler yüz göstermek", level=5),
 "nadiyy": NN("نَدِيّ", "ن د ي", "moist, soft and gentle", "nemli, yumuşak ve nazik", level=5),
}
def _like(key, sub_first, subs):
    for f in sorted((ROOT / "content/samples").glob("*/morphology.json")):
        v = json.loads(f.read_text(encoding="utf-8")).get("verbs", {})
        if key in v:
            out = json.loads(json.dumps(v[key], ensure_ascii=False))
            def s(x):
                x = x.replace(sub_first[0], sub_first[1], 1)
                for a, b in subs: x = x.replace(a, b)
                return x
            for c in ("mazi", "mudari", "amr", "mansub", "majzum", "majzum2", "majhulMazi", "majhulMudari"):
                if c in out: out[c] = [s(x) for x in out[c]] if isinstance(out[c], list) else s(out[c])
            return out
    raise KeyError(key)
_h = _like("massa", ("م", "ه"), [("س", "ش")]); _h.update({"masdar": "هَشَاشَة", "ismFail": "هَشّ", "ismMaful": None, "note": "مُضَاعَفٌ مِنْ بَابِ سَمِعَ: هَشَّ لَهُ يَهَشُّ هَشَاشَةً: فَرِحَ بِهِ — هَشِشْتُ."}); _h.pop("ismMaful")
_b = _like("massa", ("م", "ب"), [("س", "ش")]); _b.update({"masdar": "بَشَاشَة", "ismFail": "بَشّ", "note": "مُضَاعَفٌ مِنْ بَابِ سَمِعَ: بَشَّ يَبَشُّ بَشَاشَةً: أَظْهَرَ الْبِشْرَ — بَشِشْتُ."}); _b.pop("ismMaful", None)
for _x, _w in ((_h, "هَشَّ"), (_b, "بَشَّ")):
    assert _x["mazi"][0] == _w and _x["mazi"][7].endswith("تُمَا"), _x["mazi"]
V_NEW = {"hashsha": _h, "bashsha": _b,
         "nasa-swing": SG.hollow1("nasara", "أَجْوَفُ وَاوِيٌّ", "نَاس", "نُس", "نُوس", "نُس", "نُوس", "نُس", "نَوْس", "نَائِس", None, None, None, "نَاسَ الشَّيْءُ يَنُوسُ نَوْسًا: تَحَرَّكَ مُتَدَلِّيًا — لَازِمٌ."),
         "atkhafa": SG.derived(SG.B4, SG.W4, "ُ", "أَتْحَف", "تْحِف", "أَتْحِف", "إِتْحَاف", "مُتْحِف", "مُتْحَف", "أُتْحِفَ", "يُتْحَفُ", "أَتْحَفَهُ بِكَذَا: أَهْدَاهُ إِلَيْهِ تُحْفَةً — مُتَعَدٍّ.")}
GLOSS_HERE = {"anas": ("Anas — Anas ibn Mālik, a boy of ten when his mother gave him to the Prophet's service", "Enes — Enes b. Mâlik; annesi onu Peygamber'in hizmetine verdiğinde on yaşında bir çocuk"),
              "madina": ("a city; الْمَدِينَةُ: Medina, the Prophet's city", "şehir; «el-Medîne»: Medine, Peygamber'in şehri"),
              "anmula": ("a fingertip (pl. أَنَامِل)", "parmak ucu (çoğ. enâmil)"),
              "dhuaba": None}
GLOSS_HERE.pop("dhuaba")
MANIFEST = manifest(SLUG, 2, TITLES[0],
  {"ar": "أُمُّ أَنَسٍ تُهْدِي ابْنَهَا الصَّغِيرَ لِيَخْدُمَ النَّبِيَّ", "en": "Anas's mother gives her little son to serve the Prophet", "tr": "Enes'in annesi küçük oğlunu Peygamber'e hizmet etsin diye hediye eder"},
  ("Anas ibn Mālik al-Anṣārī («أنس بن مالك الأنصاري»)", "Enes b. Mâlik el-Ensârî («أنس بن مالك الأنصاري»)", "أنس بن مالك الأنصاري"),
  ("printed p. 15 (Shamela p. 10)", "matbû s. 15 (Şâmile s. 10)", "ص ١٥ (الشَّامِلَةُ ص ١٠)"),
  ("one whole section of the book, «مَا كَادَ الرَّسُولُ الْكَرِيمُ ﷺ يَسْتَقِرُّ بِالْمَدِينَةِ …» to «… وَضَمَّهُ إِلَى أَهْلِهِ.», in one chapter",
   "kitabın tam bir kısmı, «مَا كَادَ الرَّسُولُ الْكَرِيمُ ﷺ يَسْتَقِرُّ بِالْمَدِينَةِ …» – «… وَضَمَّهُ إِلَى أَهْلِهِ.», tek bölüm", "قِسْمٌ وَاحِدٌ مِنَ الْكِتَابِ بِتَمَامِهِ فِي فَصْلٍ وَاحِدٍ"),
  kept=[("the print's signs «ﷺ» (after «الْكَرِيمُ» and «النَّبِيُّ») and «﵊» (after «النَّبِيَّ»), one character each, ride after the word as printed; its quotation marks round «الْغُمَيْصَاءُ بِنْتُ مِلْحَانَ»; its «…»",
          "baskının «ﷺ» («الْكَرِيمُ» ve «النَّبِيُّ»den sonra) ve «﵊» («النَّبِيَّ»den sonra) işaretleri, birer harf, basıldığı gibi kelimeden sonra durur; «الْغُمَيْصَاءُ بِنْتُ مِلْحَانَ» etrafındaki tırnaklar; «…»",
          "عَلَامَتَا «ﷺ» وَ«﵊» وَعَلَامَتَا التَّنْصِيصِ وَالنُّقَطُ")],
  hoca=[("«مَا كَادَ … يَسْتَقِرُّ بِالْمَدِينَةِ؛ حَتَّى جَاءَتْهُ …» — «حَتَّى» read as opening a clause (hardly … when); «كَادَ» the verb of nearness with «الرَّسُولُ» its noun and «يَسْتَقِرُّ» its predicate",
          "«mâ kâde … yestekırru bi'l-Medîne; hattâ câethü …» — «hattâ» ibtidâ (… eder etmez) okundu; «kâde» mukâraba fiili, ismi «er-Resûl», haberi «yestekırru»"),
         ("«غَيْرَ ابْنِي» — read as the excepted in nasb (the clause before it complete: «I find nothing to give you»); a badal of «مَا» is also read", "«gayra ibnî» — istisna üzere mansûb okundu; «mâ»dan bedel de okunur"),
         ("«مَا شِئْتَ» — the maṣdar-and-time «مَا» (as long as you wish); the relative «what you wish» is also possible", "«mâ şi'te» — masdariyye-zarfiyye «mâ» (dilediğin sürece); mevsûl «dilediğini» de mümkündür"),
         ("«وَذُؤَابَتاهُ» — the e-text writes no fatḥa on the tāʾ before the dual alif; kept as given", "«ve zuâbetâhu» — e-metin tesniye elifinden önceki tâya fetha koymaz; olduğu gibi korundu")],
  cuts=[("s1/s2 at «،» after «أَنَسٍ», s2/s3 at «،» after «الصَّغِيرُ», s3/s4 at «…», s5/s6 at «،» after «بِتُحْفَةٍ», s6/s7 and s7/s8 at «…»",
         "s1/s2 «أَنَسٍ»ten sonraki «،»de, s2/s3 «الصَّغِيرُ»den sonra, s3/s4 «…»de, s5/s6 «بِتُحْفَةٍ»dan sonra, s6/s7 ve s7/s8 «…»de", "")],
  published="2026-12-22")
if __name__ == "__main__":
    assert "--shelve" in sys.argv, "parked for the owner (see the module doc); pass --shelve to write the package"
    finish(SLUG, TITLES, CHAPS, NEW_GLOSS, MANIFEST, GLOSS_HERE, V_NEW=V_NEW, pages=range(10, 11), OURS={})
