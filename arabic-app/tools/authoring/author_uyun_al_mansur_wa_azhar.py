"""Author content/samples/uyun-al-mansur-wa-azhar — the caliph who paid a man to stay away, and the man who always came back (night380).

RECEIVED TEXT, VERBATIM: Ibn ʿAbd Rabbih, al-ʿIqd al-farīd 1:216 (Shamela 23789, p. 219), one report without its chain and the editor's heading:
research/sources/uyun-al-mansur-wa-azhar-src.txt; a second book's text: research/sources/uyun-al-mansur-wa-azhar-witness.txt.
Run: python3 tools/authoring/author_uyun_al_mansur_wa_azhar.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from uyun380_common import *

SLUG = "uyun-al-mansur-wa-azhar"
MA = ("أَبِي جَعْفَرٍ الْمَنْصُورِ", "Abū Jaʿfar al-Manṣūr", "Ebû Ca'fer el-Mansûr"); AZ = ("أَزْهَرَ", "Azhar", "Ezher")
SON = ("مُحَمَّدٍ", "Muḥammad, his son", "oğlu Muhammed"); MONEY = ("الِاثْنَيْ عَشَرَ أَلْفًا", "the twelve thousand", "on iki bin"); PR = ("الدُّعَاءِ", "the prayer", "dua")
WE = ("، وَ«نَا» لِتَعْظِيمِ الْخَلِيفَةِ نَفْسَهُ", " (the caliph's «we» for himself)", " (halifenin kendisi için «biz»i)")
TITLES = [{"ar": "الْمَنْصُورُ وَأَزْهَرُ: الزِّيَارَةُ الْأُولَى وَالثَّانِيَةُ", "en": "Al-Manṣūr and Azhar: The First Two Visits", "tr": "Mansûr ile Ezher: İlk İki Ziyaret"},
          {"ar": "دُعَاءٌ غَيْرُ مُسْتَجَابٍ", "en": "A Prayer Not Answered", "tr": "Kabul Olunmayan Dua"}]
def AZHAR_Q(p): return [YA(), CALLED("أَزْهَرُ", "azhar-name", p=p)]
def WHAT_BROUGHT():
    """«مَا جَاءَ بِكَ يَا أَزْهَرُ؟»"""
    return [MA_Q(), VERB("جَاءَ", "jaa", "m", g=["hollow-verbs", "mahmuz-verbs"], hid="هُوَ", ref=("«مَا»", "«what»", "«mâ»"), cl=ADD(KH_MUBT, (" «مَا»", " of «what»", " («mâ»)"))),
            PRON_J("بِكَ", "bi", "كَ", hg("جَاءَ", "brought (came with)", "«câe»ye"), ref=AZ), *AZHAR_Q("؟")]
def HAL_(full, lex, p=None, of=None, g=(), **k): return NOUN(full, lex, "hal", g=["ism-fail"] + list(g), p=p, **k)
def IT_FALLS(mind):
    """«إِنَّهُ يَقَعُ فِي خَلَدِي أَنَّكَ جِئْتَ طَالِبًا»"""
    return [PART("إِنَّهُ", "inna", "إِنَّ حَرْفُ تَوْكِيدٍ وَنَصْبٍ، وَالْهَاءُ ضَمِيرُ الشَّأْنِ مُتَّصِلٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ نَصْبٍ اسْمُهَا" + MAQUL_N[0] + ".",
                 "إِنَّ, the particle of emphasis; the attached «it» is the pronoun of the matter (it points to no one: the clause after it explains it), its noun in the seat of nasb" + MAQUL_N[1] + ".",
                 "İnne te'kîd ve nasb harfi; «hû» şe'n zamiridir (kimseye dönmez, sonraki cümle onu açıklar), ismi olarak mahallen mansûb" + MAQUL_N[2] + ".",
                 ["inna-wa-akhawatuha", "al-bariz-al-muttasil", "mawadi-al-munfasil-wa-damir-al-fasl-wal-shan", "mawadi-kasr-inna"], enc="هُ"),
            VERB("يَقَعُ", "waqaa", "u", g=["mithal-verbs"], note=("، وَالْفَاعِلُ الْمَصْدَرُ الْمُؤَوَّلُ مِنْ «أَنَّكَ جِئْتَ»", "; its doer is the maṣdar made by «that you have come»", "; fâili «enneke ci'te»den oluşan masdardır"), cl=KH_INNA),
            PREPT("فِي", "fi", hg("يَقَعُ", "falls", "«yekau»ya")), *mind,
            INNA_P("أَنَّكَ", "anna", enc="كَ", ref=AZ, cl=(" — وَالْمَصْدَرُ الْمُؤَوَّلُ مِنْهَا وَمِنْ خَبَرِهَا فِي مَحَلِّ رَفْعٍ فَاعِلُ «يَقَعُ»", "; the maṣdar it makes with its predicate is the doer of «falls», in the seat of raf'", "; haberiyle oluşturduğu masdar «yekau»nun fâili olarak mahallen merfû")),
            VERB("جِئْتَ", "jaa", "mta", g=["hollow-verbs", "mahmuz-verbs"], cl=KH_ANNA), HAL_("طَالِبًا", "talib", p=".")]
def ONLY(full, lex):
    """«مَا جِئْتُ إِلَّا مُسَلِّمًا»"""
    return [QALA_HID(AZ), MA_NAFIYA(), VERB("جِئْتُ", "jaa", "mtu", g=["hollow-verbs", "mahmuz-verbs"], cl=MAQUL), ILLA_HASR(), HAL_(full, lex, g=["istithna-mufarragh"], p=".")]
def ORDERED(p="،", pre=False):
    """«قَدْ أَمَرْنَا لَكَ بِاثْنَيْ عَشَرَ أَلْفًا»"""
    q = PART("وَقَدْ", "qad", "حَرْفُ تَحْقِيقٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "قَدْ, the particle of assurance.", "«Kad» tahkîk harfi.", ["qad-harf"], pre=("wa-isti",)) if pre else QAD()
    return [q, VERB("أَمَرْنَا", "amara-command", "mna", g=["mahmuz-verbs"], note=WE, cl=None if pre else MAQUL), PRON_J("لَكَ", "li", "كَ", hg("أَمَرْنَا", "we have ordered", "«emernâ»ya"), ref=AZ),
            *TWELVE_THOUSAND(hg("أَمَرْنَا", "we have ordered", "«emernâ»ya"), p=p)]
def DONT_COME(fa="fa"):
    """«فَلَا تَأْتِنَا طَالِبًا»"""
    return [PART("فَلَا", "la-nahiya", "حَرْفُ نَهْيٍ وَجَزْمٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "لَا forbids, and puts the verb in jazm.", "«Lâ» nehiy ve cezm harfi.", ["la-nahiya"], pre=(fa,)),
            VERB("تَأْتِنَا", "ata", "unh-ilal", g=["mahmuz-verbs", "naqis-verbs"], hid="أَنْتَ", ref=AZ, enc="نَا", encref=MA)]
def NOR(full, lex, p=None):
    """«وَلَا مُسَلِّمًا»: لَا repeats the forbidding"""
    return [PART("وَلَا", "la-nafiya", "حَرْفٌ زَائِدٌ لِتَوْكِيدِ النَّهْيِ مَبْنِيٌّ عَلَى السُّكُونِ.", "لَا is added here to strengthen the «do not» before it; it governs nothing.", "«Lâ» önceki nehyi pekiştirmek için zâiddir, amel etmez.", ["atf-nasaq"], pre=("wa",)),
            NOUN(full, lex, "atf", "nasb", of=("طَالِبًا", "asking", "isteyerek"), g=["ism-fail"], p=p)]
def GO():
    return VERB("وَاذْهَبْ", "dhahaba", "amr", g=["imperative-amr"], pre=("wa",))
def TOOK(p=None):
    return VERB("فَأَخَذَهَا", "akhadha", "m", g=["mahmuz-verbs"], hid="هُوَ", ref=AZ, enc="هَا", encref=MONEY, pre=("fa",), p=p)
def CAME_TO_HIM(p):
    return VERB("أَتَاهُ", "ata", "ma", g=["mahmuz-verbs", "naqis-verbs"], hid="هُوَ", ref=AZ, enc="هُ", encref=MA, cl=JAWAB_LAMMA, p=p)
MIND_CALIPH = [NOUN("خَلَدِ", "khalad", "majr", by="فِي", mudaf=True), *AMIR_MUMININ("mi", note=("، وَيَعْنِي نَفْسَهُ", " (he means himself)", " (kendisini kasteder)"))]
def MIND_MINE(): return [NOUN("خَلَدِي", "khalad", "majr", by="فِي", sign="ya", enc="ي", ref=MA, g=["ya-al-mutakallim"])]
S1 = [
 SEN(1, "In the days of the Umayyads, when Abū Jaʿfar al-Manṣūr entered Basra, he entered it in hiding.", "Ebû Ca'fer el-Mansûr, Ümeyyeoğulları günlerinde Basra'ya girdiği zaman gizlenerek girerdi.",
 [KANA("كَانَ", "m", ism="after"), NAME("أَبُو", "ab", "ismk", sign="5", mudaf=True), NAME("جَعْفَرٍ", "jafar", "mi"),
  NAME("الْمَنْصُورُ", "mansur-caliph", "badal", "raf", of=("أَبُو جَعْفَرٍ", "Abū Jaʿfar", "Ebû Ca'fer")),
  NOUN("أَيَّامَ", "yawm", "zarf", mudaf=True, g=["jam-taksir"], note=("، مُتَعَلِّقٌ بِـ«كَانَ»، وَهُوَ جَمْعُ يَوْمٍ", "; it hangs on «used to»; the plural of يَوْم", "; «kâne»ye müteallik; yevm'in cem'i")),
  NOUN("بَنِي", "banu", "mi", sign="bn", mudaf=True), NAME("أُمَيَّةَ", "umayya", "mi", dipt="tanith"),
  PART("إِذَا", "idha", "ظَرْفٌ لِمَا يُسْتَقْبَلُ مِنَ الزَّمَانِ مُتَضَمِّنٌ مَعْنَى الشَّرْطِ، مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ، مُتَعَلِّقٌ بِجَوَابِهِ — وَجُمْلَةُ الشَّرْطِ وَجَوَابِهِ فِي مَحَلِّ نَصْبٍ خَبَرُ كَانَ.",
       "«When» — an adverb of time carrying a condition, built, in the seat of nasb, hanging on its answer; the condition and its answer together are the predicate of كَانَ, in the seat of nasb.",
       "«-dığında» — şart anlamı taşıyan zaman zarfı, mebnî, mahallen mansûb; cevabına müteallik; şart ile cevabı birlikte kâne'nin haberi olarak mahallen mansûb.", ["idha-shartiyya", "maful-fih", "kana-wa-akhawatuha"]),
  VERB("دَخَلَ", "dakhala", "m", hid="هُوَ", ref=MA, cl=IDHA_SHART), NAME("الْبَصْرَةَ", "basra", "maful"),
  VERB("دَخَلَ", "dakhala", "m", hid="هُوَ", ref=MA, cl=JAWAB_IDHA), HAL_("مُسْتَتِرًا", "mustatir", p=".")]),
 SEN(2, "He used to sit in the circle of Azhar al-Sammān, the scholar of ḥadīth.", "Hadis âlimi Ezher es-Semmân'ın ders halkasında otururdu.",
 [KANA("فَكَانَ", "m", ism=("هُوَ", MA), pre=("fa",)), VERB("يَجْلِسُ", "jalasa", "u", hid="هُوَ", ref=MA, cl=KH_KANA), PREPT("فِي", "fi", hg("يَجْلِسُ", "sit", "«yeclisü»ye")), NOUN("حَلْقَةِ", "halqa", "majr", by="فِي", mudaf=True),
  NAME("أَزْهَرَ", "azhar-name", "mi", dipt="wazn"), NAME("السَّمَّانِ", "samman", "naat", "jarr", of=("أَزْهَرَ", "Azhar", "Ezher")), NOUN("الْمُحَدِّثِ", "muhaddith", "naat", "jarr", of=("أَزْهَرَ", "Azhar", "Ezher"), g=["ism-fail"], note=("، نَعْتٌ ثَانٍ", ", a second one", ", ikinci na't"), p=".")]),
 SEN(3, "When the caliphate came to him, Azhar came to see him.", "Hilâfet kendisine geçince Ezher onun huzuruna geldi.",
 [LAMMA(), VERB("أَفْضَتِ", "afda", "mtd", g=["naqis-verbs"], form="form-iv-verbs", doer_after=True, note=("، وَكُسِرَتِ التَّاءُ لِالْتِقَاءِ السَّاكِنَيْنِ", "; the ta takes a kasra where two quiescent letters meet", "; iki sâkin karşılaştığı için tâ kesrelenmiştir"), cl=JARR_LAMMA),
  NOUN("الْخِلَافَةُ", "khilafa", "fail"), PRON_J("إِلَيْهِ", "ila", "هِ", hg("أَفْضَتْ", "came", "«efdat»a"), ref=MA),
  VERB("قَدِمَ", "qadima", "m", doer_after=True, cl=JAWAB_LAMMA), PRON_J("عَلَيْهِ", "ala", "هِ", hg("قَدِمَ", "came", "«kadime»ye"), ref=MA), NAME("أَزْهَرُ", "azhar-name", "fail", dipt="wazn", p=".")]),
 SEN(4, "He welcomed him and had him sit near.", "O da onu güzelce karşıladı ve yakınına aldı.",
 [VERB("فَرَحَّبَ", "rahhaba", "m", form="form-ii-verbs", hid="هُوَ", ref=MA, pre=("fa",)), BIH("بِهِ", hg("رَحَّبَ", "welcomed", "«rahhabe»ye"), AZ),
  VERB("وَقَرَّبَهُ", "qarraba", "m", form="form-ii-verbs", hid="هُوَ", ref=MA, enc="هُ", encref=AZ, pre=("wa",), p=".")]),
 SEN(5, "He said to him: «What do you need, Azhar?»", "Ona: «İhtiyacın nedir, ey Ezher?» dedi.",
 [QALA_HID(MA, p=None, pre=("wa",)), PRON_J("لَهُ", "li", "هُ", hg("قَالَ", "said", "«kāle»ye"), ref=AZ, p=":"), MA_Q(), NOUN("حَاجَتُكَ", "haja", "khabar", enc="كَ", ref=AZ), *AZHAR_Q("؟")]),
 SEN(6, "He said: «My house is falling down, and I owe four thousand dirhams.", "Dedi ki: «Evim yıkılmak üzere, dört bin dirhem de borcum var.",
 [QALA_HID(AZ), NOUN("دَارِي", "dar", "mubt", sign="ya", enc="ي", ref=AZ, g=["ya-al-mutakallim"]), NOUN("مُتَهَدِّمَةٌ", "mutahaddim", "khabar", g=["ism-fail"], p="،"),
  tok("وَعَلَيَّ", "ala", "prep", ["huruf-jarr", "al-bariz-al-muttasil", "ya-al-mutakallim", "atf-nasaq"], "الْوَاوُ عَاطِفَةٌ، وَ«عَلَى» حَرْفُ جَرٍّ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ جَرٍّ، يَعُودُ عَلَى أَزْهَرَ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ.",
      "«and I owe» (upon me): the waw conjoins; عَلَى is a jarr letter, and the ya («me», Azhar) an attached pronoun in the seat of jarr; the phrase hangs on an omitted khabar, placed first.",
      "«üzerimde … (borç) var»: vâv atıf; «alâ» cer harfi; yâ (ben, Ezher) bitişik zamir, mahallen mecrûr; câr-mecrûr mahzûf, öne alınmış habere müteallik.", segments=[seg("وَ", "wa", "conj"), seg("عَلَيَّ", "ala", "prep")]),
  NOUN("أَرْبَعَةُ", "arbaa", "mubtm", mudaf=True, g=["asma-al-adad-fil-kafiya"]), NOUN("آلَافِ", "alf", "mi", mudaf=True, g=["jam-taksir", "asma-al-adad-fil-kafiya"], note=(" — جَمْعُ أَلْفٍ", " — the plural of أَلْف", " — elf'in cem'i")), NOUN("دِرْهَمٍ", "dirham", "mi", p=".")]),
 SEN(7, "And I would like my son Muḥammad to marry and bring his wife home.»", "Oğlum Muhammed'in de evlenip eşini eve getirmesini isterim.»",
 [VERB("وَأُرِيدُ", "arada", "u", g=["hollow-verbs"], form="form-iv-verbs", hid="أَنَا", ref=AZ, pre=("wa",)),
  PART("لَوْ", "law", "حَرْفٌ مَصْدَرِيٌّ فِيهِ مَعْنَى التَّمَنِّي مَبْنِيٌّ عَلَى السُّكُونِ — وَالْمَصْدَرُ الْمُؤَوَّلُ مِنْهُ وَمِمَّا بَعْدَهُ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«أُرِيدُ».",
       "لَوْ here is «that, if only»: a particle of wishing that makes a maṣdar — the maṣdar it makes with what follows is the object of «I would like», in the seat of nasb.", "«Lev» burada temennî bildiren masdar harfidir («keşke»); sonrasıyla oluşturduğu masdar «ürîdü»nün mef'ûlü olarak mahallen mansûb.", ["maful-bihi"]),
  PART("أَنَّ", "anna", "حَرْفُ تَوْكِيدٍ وَنَصْبٍ وَمَصْدَرِيٌّ — وَالْمَصْدَرُ الْمُؤَوَّلُ مِنْهَا وَمِنْ خَبَرِهَا فِي مَحَلِّ رَفْعٍ فَاعِلٌ لِفِعْلٍ مَحْذُوفٍ تَقْدِيرُهُ: ثَبَتَ.",
       "أَنَّ «that», a particle of emphasis that puts its noun in nasb and makes a maṣdar; that maṣdar is the doer of a verb left out after لَوْ, «it came true».", "«Enne» te'kîd, nasb ve masdar harfi; haberiyle oluşturduğu masdar, «lev»den sonra mahzûf «sebete» fiilinin fâili olarak mahallen merfû.", ["inna-wa-akhawatuha", "mawadi-fath-anna", "hadhf-wa-taqdir"]),
  NOUN("ابْنِي", "ibn", "isminna-anna", sign="ya", enc="ي", ref=AZ, g=["ya-al-mutakallim"]), NAME("مُحَمَّدًا", "muhammad", "badal", "nasb", of=("ابْنِي", "my son", "oğlum")),
  VERB("بَنَى", "bana", "ma", g=["naqis-verbs"], hid="هُوَ", ref=SON, cl=KH_ANNA), NOUN("بِعِيَالِهِ", "iyal", "majr", pre=("bi",), enc="هِ", ref=SON, note=HG(hg("بَنَى", "brought home", "«benâ»ya")), p=".")]),
 SEN(8, "So he gave him twelve thousand.", "Bunun üzerine ona on iki bin ihsan etti.",
 [VERB("فَوَصَلَهُ", "wasala", "m", g=["mithal-verbs"], hid="هُوَ", ref=MA, enc="هُ", encref=AZ, pre=("fa",)), *TWELVE_THOUSAND(hg("وَصَلَ", "gave", "«vesale»ye"), p=".")]),
 SEN(9, "He said: «We have met your need, Azhar; so do not come to us asking.»", "Ve dedi ki: «İhtiyacını giderdik, ey Ezher; artık bize bir şey istemeye gelme.»",
 [  QALA_HID(MA, pre=("wa",)), QAD(), VERB("قَضَيْنَا", "qada-verb", "mna", g=["naqis-verbs"], note=WE, cl=MAQUL), NOUN("حَاجَتَكَ", "haja", "maful", enc="كَ", ref=AZ), *AZHAR_Q("؛"), *DONT_COME("fa-fas"), HAL_("طَالِبًا", "talib", p=".")]),
 SEN(10, "He took it and went on his way.", "O da parayı alıp yola çıktı.", [TOOK(), VERB("وَارْتَحَلَ", "irtahala", "m", form="form-viii-verbs", hid="هُوَ", ref=AZ, pre=("wa",), p=".")]),
 SEN(11, "A year later he came to him again.", "Bir yıl sonra yine ona geldi.", [*THUMMA_KANA(), CAME_TO_HIM(".")]),
 SEN(12, "When Abū Jaʿfar saw him, he said: «What has brought you, Azhar?»", "Ebû Ca'fer onu görünce: «Seni buraya getiren nedir, ey Ezher?» dedi.",
 [LAMMA(), VERB("رَآهُ", "raa", "ma", g=["mahmuz-verbs", "naqis-verbs"], doer_after=True, enc="هُ", encref=AZ, cl=JARR_LAMMA), NAME("أَبُو", "ab", "fail", sign="5", mudaf=True), NAME("جَعْفَرٍ", "jafar", "mi"),
  VERB("قَالَ", "qala", "m", g=["hollow-verbs"], hid="هُوَ", ref=MA, cl=ADD(JAWAB_LAMMA, ("، وَمَا بَعْدَهَا مَقُولُ الْقَوْلِ", "; what follows is what is said", "; sonrası mekūlü'l-kavldir")), p=":"), *WHAT_BROUGHT()]),
 SEN(13, "He said: «I have come to you to greet you.»", "«Sana selâm vermeye geldim» dedi.",
 [QALA_HID(AZ), VERB("جِئْتُكَ", "jaa", "mtu", g=["hollow-verbs", "mahmuz-verbs"], enc="كَ", encref=MA, cl=MAQUL), HAL_("مُسَلِّمًا", "musallim", p=".")]),
 SEN(14, "He said: «Something tells the Commander of the Faithful that you have come to ask.»", "Dedi ki: «Müminlerin emîrinin gönlüne, senin bir şey istemeye geldiğin doğuyor.»", [QALA_HID(MA), *IT_FALLS(MIND_CALIPH)]),
 SEN(15, "He said: «I have come only to greet you.»", "«Ancak selâm vermeye geldim» dedi.", ONLY("مُسَلِّمًا", "musallim")),
 SEN(16, "He said: «We have ordered twelve thousand for you.", "Dedi ki: «Sana on iki bin verilmesini emrettik.", [QALA_HID(MA), *ORDERED(p=".")]),
 SEN(17, "Go, and do not come to us to ask, nor to greet us.»", "Git; bize artık ne istemeye gel ne de selâm vermeye.»",
 [GO(), *DONT_COME(), HAL_("طَالِبًا", "talib"), *NOR("مُسَلِّمًا", "musallim", p=".")]),
 SEN(18, "He took it and went off.", "O da parayı alıp gitti.", [TOOK(), VERB("وَمَضَى", "mada", "ma", g=["naqis-verbs"], hid="هُوَ", ref=AZ, pre=("wa",), p=".")]),
]
S2 = [
 SEN(1, "A year later he came to him.", "Bir yıl sonra yine ona geldi.", [*THUMMA_KANA(), CAME_TO_HIM(".")]),
 SEN(2, "He said: «What has brought you, Azhar?»", "Mansûr: «Seni buraya getiren nedir, ey Ezher?» dedi.",
 [QALA_HID(MA, pre=("fa",)), *WHAT_BROUGHT()]),
 SEN(3, "He said: «I have come to visit you in your illness.»", "«Hastalığında seni yoklamaya geldim» dedi.", [QALA_HID(AZ), VERB("أَتَيْتُ", "ata", "mtu", g=["mahmuz-verbs", "naqis-verbs"], cl=MAQUL), HAL_("عَائِدًا", "aid", p=".")]),
 SEN(4, "He said: «Something tells me that you have come to ask.»", "Dedi ki: «İçime, senin bir şey istemeye geldiğin doğuyor.»", [QALA_HID(MA), *IT_FALLS(MIND_MINE())]),
 SEN(5, "He said: «I have come only to visit you.»", "«Ancak seni yoklamaya geldim» dedi.", ONLY("عَائِدًا", "aid")),
 SEN(6, "He said: «We have ordered twelve thousand for you.", "Dedi ki: «Sana on iki bin verilmesini emrettik.", [QALA_HID(MA), *ORDERED(p=".")]),
 SEN(7, "Go, and do not come to us to ask, nor to greet us, nor to visit us.»", "Git; bize artık ne istemeye, ne selâm vermeye, ne de yoklamaya gel.»",
 [GO(), *DONT_COME(), HAL_("طَالِبًا", "talib"), *NOR("مُسَلِّمًا", "musallim"), *NOR("عَائِدًا", "aid", p=".")]),
 SEN(8, "He took it and went away.", "O da parayı alıp ayrıldı.", [TOOK(), VERB("وَانْصَرَفَ", "insarafa", "m", form="form-vii-verbs", hid="هُوَ", ref=AZ, pre=("wa",), p=".")]),
 SEN(9, "When the year had passed, there he was again.", "Yıl geçince yine çıkageldi.",
 [LAMMA(), VERB("مَضَتِ", "mada", "mtd", g=["naqis-verbs"], doer_after=True, note=("، وَكُسِرَتِ التَّاءُ لِالْتِقَاءِ السَّاكِنَيْنِ", "; the ta takes a kasra where two quiescent letters meet", "; iki sâkin karşılaştığı için tâ kesrelenmiştir"), cl=JARR_LAMMA), NOUN("السَّنَةُ", "sana", "fail"),
  VERB("أَقْبَلَ", "aqbala", "m", form="form-iv-verbs", hid="هُوَ", ref=AZ, cl=JAWAB_LAMMA, p=".")]),
 SEN(10, "He said to him: «What has brought you, Azhar?»", "Mansûr ona: «Seni buraya getiren nedir, ey Ezher?» dedi.",
 [QALA_HID(MA, p=None, pre=("fa",)), PRON_J("لَهُ", "li", "هُ", hg("قَالَ", "said", "«kāle»ye"), ref=AZ, p=":"), *WHAT_BROUGHT()]),
 SEN(11, "He said: «A prayer that I used to hear you say, Commander of the Faithful: I have come to write it down.»", "Dedi ki: «Ettiğini işittiğim bir dua vardı, ey müminlerin emîri; onu yazmaya geldim.»",
 [QALA_HID(AZ), NOUN("دُعَاءٌ", "dua", "mubt", note=("، وَجَازَ الِابْتِدَاءُ بِالنَّكِرَةِ لِأَنَّهَا وُصِفَتْ" + MAQUL_N[0], "; an indefinite may open the sentence because it is described" + MAQUL_N[1], "; nekre, vasıflandığı için mübtedâ olabilmiştir" + MAQUL_N[2])),
  KANA("كُنْتُ", "mtu", cl=NAAT_RAF), VERB("أَسْمَعُكَ", "samia", "u", hid="أَنَا", ref=AZ, enc="كَ", encref=MA, cl=KH_KANA),
  VERB("تَدْعُو", "daa", "uw", g=["naqis-verbs"], hid="أَنْتَ", ref=MA, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ مِنَ الْكَافِ", "; the clause is a ḥāl of «you», in the seat of nasb", "; cümle «sen» zamirinden hâl olarak mahallen mansûb")),
  BIH("بِهِ", hg("تَدْعُو", "pray", "«ted'û»ya"), PR), YA(), *AMIR_MUMININ(p="،"),
  VERB("جِئْتُ", "jaa", "mtu", g=["hollow-verbs", "mahmuz-verbs"], cl=ADD(KH_MUBT, (" «دُعَاءٌ»", " of «a prayer»", " («duâün»)"))),
  VERB("لِأَكْتُبَهُ", "kataba", "uslam", g=["lam-taleel"], hid="أَنَا", ref=AZ, enc="هُ", encref=PR, note=("، وَاللَّامُ وَمَا بَعْدَهَا مُتَعَلِّقَانِ بِـ«جِئْتُ»", "; the lam and what follows it hang on «I have come»", "; lâm ve sonrası «ci'tü»ye müteallik"), pre=("li-taleel",), p=".")]),
 SEN(12, "Abū Jaʿfar laughed and said: «It is a prayer that is not answered.", "Ebû Ca'fer güldü ve dedi ki: «O, kabul olunmayan bir duadır.",
 [VERB("فَضَحِكَ", "dahika", "m", doer_after=True, pre=("fa",)), NAME("أَبُو", "ab", "fail", sign="5", mudaf=True), NAME("جَعْفَرٍ", "jafar", "mi"), QALA_HID(MA, pre=("wa",)),
  INNA_P("إِنَّهُ", "inna", enc="هُ", ref=PR, cl=MAQUL_N), NOUN("دُعَاءٌ", "dua", "khinna"), NOUN("غَيْرُ", "ghayr", "naat", "raf", of=("دُعَاءٌ", "a prayer", "bir dua"), mudaf=True), NOUN("مُسْتَجَابٍ", "mustajab", "mi", g=["ism-maful"], p=".")]),
 SEN(13, "For I prayed to God with it that I might not see you, and He did not answer me.", "Çünkü ben Allah'a, seni görmeyeyim diye o dua ile yalvardım; ama duamı kabul etmedi.",
 [tok("وَذَلِكَ", "dhalika", "pron", ["mubtada-khabar", "asma-al-ishara-wa-sighuha"], "الْوَاوُ اسْتِئْنَافِيَّةٌ، وَ«ذَا» اسْمُ إِشَارَةٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ، وَاللَّامُ لِلْبُعْدِ، وَالْكَافُ حَرْفُ خِطَابٍ.",
      "«and that is (because)»: the waw resumes; the demonstrative ذَا is the mubtadaʾ, built, in the seat of raf'; the lam marks distance and the kaf addresses the listener.", "«bu da şundandır»: vâv isti'nâf; «zâ» işaret ismi, mebnî, mübtedâ olarak mahallen merfû; lâm uzaklık, kâf hitap içindir.",
      segments=[seg("وَ", "wa", "conj"), seg("ذَلِكَ", "dhalika", "pron")]),
  INNA_P("أَنِّي", "anna", enc="ي", ref=MA, cl=(" — وَالْمَصْدَرُ الْمُؤَوَّلُ مِنْهَا وَمِنْ خَبَرِهَا فِي مَحَلِّ رَفْعٍ خَبَرُ «ذَلِكَ»", "; the maṣdar it makes with its predicate is the khabar of «that», in the seat of raf'", "; haberiyle oluşturduğu masdar «zâlike»nin haberi olarak mahallen merfû")),
  QAD(), VERB("دَعَوْتُ", "daa", "mtu", g=["naqis-verbs"], cl=KH_ANNA), tok("اللَّهَ", "allah", "propn", ["maful-bihi"], "لَفْظُ الْجَلَالَةِ مَفْعُولٌ بِهِ مَنْصُوبٌ بِالْفَتْحَةِ.", "The name of God, the object, in nasb.", "Lafza-i celâl, mef'ûlün bih, mansûb."),
  BIH("بِهِ", hg("دَعَوْتُ", "I prayed", "«deavtü»ye"), PR),
  tok("أَلَّا", "an-masdariyya", "part", ["an-masdariyya", "la-nafiya", "badal"], "«أَنْ» حَرْفٌ مَصْدَرِيٌّ وَنَصْبٍ أُدْغِمَتْ نُونُهُ فِي «لَا» النَّافِيَةِ — وَالْمَصْدَرُ الْمُؤَوَّلُ مِنْهُ وَمِنَ الْفِعْلِ بَعْدَهُ فِي مَحَلِّ جَرٍّ بَدَلٌ مِنَ الْهَاءِ فِي «بِهِ».",
      "«that … not»: أَنْ, which puts the verb in nasb and makes a maṣdar of it, its nūn merged into لَا «not»; the maṣdar is in the seat of jarr as a substitute for «it» in «بِهِ».", "«-memek»: «en» masdar ve nasb harfi, nûnu nefiy «lâ»sına idgâm edilmiştir; fiille oluşturduğu masdar «bihî»deki zamirden bedel olarak mahallen mecrûr."),
  VERB("أَرَاكَ", "raa", "usama", g=["mahmuz-verbs", "naqis-verbs"], hid="أَنَا", ref=MA, enc="كَ", encref=AZ),
  LAM_J(pre=("fa",)), VERB("يَسْتَجِبْ", "istajaba", "uj", g=["hollow-verbs"], form="form-x-verbs", hid="هُوَ", ref=("اللَّهِ", "God", "Allah"), note=("، وَحُذِفَتْ يَاؤُهُ لِالْتِقَاءِ السَّاكِنَيْنِ", "; its ya is dropped where two quiescent letters met", "; iki sâkin karşılaştığı için yâsı düşmüştür")),
  tok("لِي", "li", "prep", ["huruf-jarr", "al-bariz-al-muttasil", "ya-al-mutakallim"], "اللَّامُ حَرْفُ جَرٍّ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ، يَعُودُ عَلَى أَبِي جَعْفَرٍ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«يَسْتَجِبْ».",
      "The lam is a jarr letter with the attached «me» (Abū Jaʿfar) in the seat of jarr; the phrase hangs on «grant».", "Lâm cer harfi; yâ (ben, Ebû Ca'fer) mahallen mecrûr; câr-mecrûr «yestecib»e müteallik.", punct=".", segments=[seg("لِ", "li", "prep"), seg("ي", "pron-1s", "pron")])]),
 SEN(14, "We have ordered twelve thousand for you.", "Sana on iki bin verilmesini emrettik.", [*ORDERED(pre=True, p=".")]),
 SEN(15, "And come whenever you like: I am at my wits' end with you.»", "Ne zaman istersen de gel: Seninle başa çıkmaya çarem kalmadı.»",
 [tok("وَتَعَالَ", "taala-come", "part", ["imperative-amr", "atf-nasaq"], "الْوَاوُ عَاطِفَةٌ، وَ«تَعَالَ» فِعْلُ أَمْرٍ جَامِدٌ مَبْنِيٌّ عَلَى حَذْفِ حَرْفِ الْعِلَّةِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ وُجُوبًا تَقْدِيرُهُ: أَنْتَ.",
      "The waw conjoins; تَعَالَ «come!» is an imperative found in this one shape only, built on the dropping of its weak letter; its doer is the hidden «you», necessarily.", "«ve» + «teâle» yalnız bu şekilde kullanılan câmid emir fiili, illet harfinin hazfi üzere mebnî; fâili vücûben gizli «ente».",
      segments=[seg("وَ", "wa", "conj"), seg("تَعَالَ", "taala-come", "part")]),
  PART("مَتَى", "mata", "اسْمُ شَرْطٍ جَازِمٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ ظَرْفُ زَمَانٍ، مُتَعَلِّقٌ بِـ«شِئْتَ» — وَجَوَابُ الشَّرْطِ مَحْذُوفٌ دَلَّ عَلَيْهِ «تَعَالَ».", "«whenever», a noun of condition that governs jazm, an adverb of time in the seat of nasb, hanging on «you like»; its answer is left out: «come» shows it.",
       "«ne zaman … -sen», cezmeden şart ismi, zaman zarfı olarak mahallen mansûb, «şi'te»ye müteallik; cevabı mahzûftur, «teâle» ona delâlet eder.", ["maful-fih", "al-majzum-wal-shart-wal-jaza", "hadhf-wa-taqdir"], pos="part"),
  VERB("شِئْتَ", "shaa", "mtas", g=["hollow-verbs", "mahmuz-verbs"], p="،"),
  PART("فَقَدْ", "qad", "حَرْفُ تَحْقِيقٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "قَدْ, the particle of assurance.", "«Kad» tahkîk harfi.", ["qad-harf"], pre=("fa-tal",)),
  VERB("أَعْيَتْنِي", "aya4-amr", "mtd", g=["naqis-verbs", "ya-al-mutakallim"], form="form-iv-verbs", doer_after=True, enc="نِي", encref=MA, note=WIQAYA), PRON_J("فِيكَ", "fi", "كَ", hg("أَعْيَتْ", "has failed", "«a'yet»e"), ref=AZ), NOUN("الْحِيلَةُ", "hila", "fail", p=".")]),
]
NEW = {
 "azhar-name": NP("أَزْهَر", "Azhar — Azhar ibn Saʿd al-Sammān of Basra, a scholar of ḥadīth of the second century AH", "Ezher — Basralı hadis âlimi Ezher b. Sa'd es-Semmân (hicrî ikinci asır)", level=2),
 "samman": NN("سَمَّان", "س م ن", "a seller of ghee and butter; here a man's by-name", "yağcı, sadeyağ satan; burada bir kişinin lakabı", level=4),
 "mutahaddim": NN("مُتَهَدِّم", "ه د م", "falling down, in ruins (active participle of Form V)", "yıkılmakta olan, harap (tefe''ül bâbının ism-i fâili)", level=4),
 "khalad": NN("خَلَد", "خ ل د", "the mind, the heart (وَقَعَ فِي خَلَدِي: it came to my mind)", "gönül, zihin (وَقَعَ فِي خَلَدِي: içime doğdu)", level=5),
 "musallim": NN("مُسَلِّم", "س ل م", "greeting, giving the salām (active participle of سَلَّمَ)", "selâm veren (سَلَّمَ'nin ism-i fâili)", level=2),
}
GLOSS_HERE = {
 "mada": ("to go off, to go on one's way; (of time) to pass", "gitmek, yoluna devam etmek; (zaman) geçmek"),
 "ghayr": ("not, un- (before a noun); other than", "olmayan, değil (isimden önce); -den başkası"),
 "jafar": ("Jaʿfar — here in the kunya Abū Jaʿfar, the caliph al-Manṣūr", "Ca'fer — burada halife Mansûr'un künyesinde: Ebû Ca'fer"),
 "mustatir": ("hidden, in hiding", "gizli, gizlenen"),
 "wasala": ("to give someone a gift (وَصَلَهُ بِمَالٍ); to arrive", "ihsanda bulunmak, hediye vermek (وَصَلَهُ بِمَالٍ); varmak"),
 "bana": ("to build; بَنَى بِهَا: he brought his wife home", "yapmak, bina etmek; بَنَى بِهَا: eşini evine getirdi, gerdeğe girdi"),
 "iyal": ("household, those a man provides for; here the son's wife", "ev halkı, geçimi üstlenilenler; burada oğlun eşi"),
 "talib": ("asking, one who asks for something; a student", "isteyen, talep eden; öğrenci"),
 "aid": ("visiting a sick man (عَادَ الْمَرِيضَ); returning", "hasta ziyaret eden (عَادَ الْمَرِيضَ); dönen"),
 "insarafa": ("to go away, to leave (Form VII)", "ayrılıp gitmek (infiâl bâbı)"),
 "aqbala": ("to come up, to come forward (Form IV)", "çıkagelmek, yönelmek (if'âl)"),
 "afda": ("to come to, to pass to someone (Form IV; with إِلَى)", "(birine) geçmek, ulaşmak (if'âl; إِلَى ile)"),
 "aya4-amr": ("to defeat, to be too hard for (Form IV)", "âciz bırakmak, zor gelmek (if'âl)"),
 "law": ("if only, that (after a verb of wishing); if", "keşke, -mesini (istek fiilinden sonra); eğer"),
}
CHAPS = [S1, S2]
MANIFEST = manifest376(SLUG, 3, {"ar": "الْمَنْصُورُ وَأَزْهَرُ", "en": "Al-Manṣūr and Azhar", "tr": "Mansûr ile Ezher"},
    {"ar": "الْخَلِيفَةُ وَالزَّائِرُ الَّذِي لَا يَنْقَطِعُ", "en": "The caliph and the visitor who would not stop coming", "tr": "Halife ve gelmekten vazgeçmeyen ziyaretçi"},
    "iqd", ("الْجُزْءُ ١، ص ٢١٦ (صَفْحَةُ الشَّامِلَةِ ٢١٩)", "vol. 1, p. 216 (Shamela p. 219)", "c. 1, s. 216 (Şâmile s. 219)"),
    ("خَبَرٌ وَاحِدٌ مِنْ «كَانَ أَبُو جَعْفَرٍ الْمَنْصُورُ» إِلَى «فَقَدْ أَعْيَتْنِي فِيكَ الْحِيلَةُ»", "one report, from «كان أبو جعفر المنصور» to «فقد أعيتني فيك الحيلة»", "«كان أبو جعفر المنصور»dan «فقد أعيتني فيك الحيلة»ya kadar bir haber"),
    kept=[("«أَرْبَعَةُ آلَافِ دِرْهَمٍ»، وَفِي «التَّذْكِرَةِ الْحَمْدُونِيَّةِ» «دِينَارٍ»", "«أربعة آلاف درهم», where al-Tadhkira al-Ḥamdūniyya has «دينار»", "«أربعة آلاف درهم»; et-Tezkiretü'l-Hamdûniyye'de «دينار»"),
          ("«لَوْ أَنَّ ابْنِي مُحَمَّدًا بَنَى بِعِيَالِهِ»، وَفِي «التَّذْكِرَةِ» «أَنْ أُزَوِّجَ مُحَمَّدًا ابْنِي»", "«لو أن ابني محمدا بنى بعياله», where al-Tadhkira has «أن أزوّج محمدا ابني»", "«لو أن ابني محمدا بنى بعياله»; et-Tezkire'de «أن أزوّج محمدا ابني»")],
    left=("الْإِسْنَادُ («إِبْرَاهِيمُ بْنُ أَحْمَدَ عَنِ الشَّيْبَانِيِّ قَالَ») وَعُنْوَانُ الصَّفْحَةِ وَرَقْمُ الْحَاشِيَةِ", "the chain that opens the report («إبراهيم بن أحمد عن الشيباني قال»), the page's heading, and one footnote mark after «بعياله»", "haberin başındaki isnad («إبراهيم بن أحمد عن الشيباني قال»), sayfanın başlığı ve «بعياله»den sonraki dipnot işareti"),
    extra=("وَالْخَبَرُ أَيْضًا فِي «التَّذْكِرَةِ الْحَمْدُونِيَّةِ» ٨ / ٢٤٥ بِلَفْظٍ قَرِيبٍ. وَكُتِبَ «باثنى» فِي النَّصِّ بِغَيْرِ نَقْطٍ فَقُرِئَ «بِاثْنَيْ». ",
           "THE REPORT: a tale of the books of adab about the caliph al-Manṣūr (d. 158 AH), not a ḥadīth; al-Tadhkira al-Ḥamdūniyya 8:245 has it in close wording (research/sources/" + SLUG + "-witness.txt). The e-text writes «باثنى» with an undotted ya; it is read «باثني». ",
           "HABER: halife Mansûr (ö. 158) hakkında edep kitaplarının bir hikâyesidir, hadis değildir; et-Tezkiretü'l-Hamdûniyye 8:245'te yakın lafızla geçer (research/sources/" + SLUG + "-witness.txt). Elektronik metin «باثنى»yı noktasız yâ ile yazar; «باثني» okundu. "),
    hoca=[("the joke turns on a prayer that was not answered, and on a scholar of ḥadīth who keeps asking a caliph for money: is it fit to be told to students as it stands?", "nükte, kabul olunmayan bir duaya ve halifeden durmadan para isteyen bir hadis âlimine dayanır: Talebeye bu hâliyle anlatılması uygun mudur?"),
          ("1 s7 «لو أن ابني محمدا بنى بعياله»: لَوْ taken as the maṣdar-making لَوْ of wishing, أَنَّ and its clause as the doer of an omitted «ثبت»; «عيال» taken as the son's wife", "1 s7 «لو أن ابني محمدا بنى بعياله»: «lev» temennî bildiren masdar harfi, «enne» ve sılası mahzûf «sebete»nin fâili alındı; «عيال» oğlun eşi anlaşıldı"),
          ("2 s3 «عائدا» taken as visiting the sick, not «returning»", "2 s3 «عائدا» «dönerek» değil, «hasta ziyaretine gelerek» anlaşıldı"),
          ("2 s11 «دعاء» read in raf' as a mubtadaʾ with «جئت لأكتبه» as its khabar; it can also be the doer of an omitted «جاء بي»; «تدعو» taken as a ḥāl, not a second object", "2 s11 «دعاء» merfû, haberi «جئت لأكتبه» olan mübtedâ okundu; mahzûf «جاء بي»nin fâili de olabilir; «تدعو» ikinci mef'ûl değil hâl alındı"),
          ("2 s13 «ألا أراك» taken as a substitute for the pronoun in «به»; it can also hang on an omitted ba; «يستجب» read as an active, its doer God; the passive «يُسْتَجَبْ لِي» is also possible, the print is unvowelled", "2 s13 «ألا أراك» «به»deki zamirden bedel alındı; mahzûf bir bâ ile de olabilir; «يستجب» fâili Allah olan ma'lûm fiil okundu; meçhul «يُسْتَجَبْ لِي» de mümkündür, baskı harekesizdir"),
          ("the hidden doer of «كان» in «فلما كان بعد سنة» taken as «the matter», كَانَ being a full verb", "«فلما كان بعد سنة»de «kâne» tâm fiil, gizli fâili «iş» alındı")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE)
