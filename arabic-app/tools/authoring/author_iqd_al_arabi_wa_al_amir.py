"""Author content/samples/iqd-al-arabi-wa-al-amir — «فَأَنْتَ إِذًا أَمِيرُ الْمُؤْمِنِينَ!», shelf «الْأَخْبَار وَالتَّرَاجِم» (v365-S2, tag stories365b).

RECEIVED TEXT: Ibn ʿAbd Rabbih, al-ʿIqd al-farīd (Dār al-Kutub al-ʿIlmiyya 1404; Shamela 23789), «قولهم في النوادر والملح», vol. 4 p. 67
(Shamela p. 1163): the two akhbār al-Shaybānī tells of a Bedouin and a ruler, each WHOLE with its short attribution «الشيباني قال:» —
Abū al-ʿAbbās (al-Saffāḥ) and the Bedouin at al-Anbār; al-Ḥajjāj and the Bedouin who did not know him — one chapter each, in the book's order.
The exact passage: research/sources/iqd-al-arabi-wa-al-amir-src.txt. No correction. Every vowel is ours.
Run: python3 tools/authoring/author_iqd_al_arabi_wa_al_amir.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stories365b_common import *

SLUG = "iqd-al-arabi-wa-al-amir"
PASSAGE = save_passage(SLUG, "iqd", [(1163, "الشيباني قال: خرج أبو العباس", "وأمر بتخلية سبيله.")],
  "# «العقد الفريد» لابن عبد ربه (ت ٣٢٨ هـ)، ط دار الكتب العلمية ١٤٠٤ هـ — Shamela 23789, p. 1163 = vol. 4, printed p. 67, «قولهم في النوادر والملح».\n"
  "# The two akhbār of al-Shaybānī, verbatim from research/sources/al-iqd-al-farid-src.txt (the e-text's letters and its few shaddas); the package iqd-al-arabi-wa-al-amir.")

SH = ("الشَّيْبَانِيِّ", "al-Shaybānī", "Şeybânî")
AA = ("أَبِي الْعَبَّاسِ", "Abū al-ʿAbbās", "Ebü'l-Abbas")
AR = ("الْأَعْرَابِيِّ", "the Bedouin", "bedevî")
HJ = ("الْحَجَّاجِ", "al-Ḥajjāj", "Haccâc")
KH_CL = (" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ الْمُبْتَدَإِ، وَمَا بَعْدَهَا مَقُولُ الْقَوْلِ", "; the clause is the khabar, in the seat of raf'; what follows is what is said",
         "; cümle mübtedânın haberi, mahallen merfû; sonrası mekūlü'l-kavl")
def QH(ref, p=":", pre=()): return QALA_HID(ref, p=p, pre=pre)
def SHAYBANI():
    return [NAME("الشَّيْبَانِيُّ", "shaybani-rawi", "mubt", note=(" — نِسْبَةٌ، وَهُوَ رَاوِي الْخَبَرِ", " — a nisba: the narrator of the report", " — nisbe: haberin râvisi")),
            VERB("قَالَ", "qala", "m", g=["hollow-verbs"], hid="هُوَ", ref=SH, cl=KH_CL, p=":")]
def MIN(taq, p=None):
    return PREPT("مِنْ", "min", H("بِمَحْذُوفٍ خَبَرٍ لِمُبْتَدَإٍ مَحْذُوفٍ، تَقْدِيرُهُ: " + taq[0], "an omitted khabar of an omitted mubtadaʾ: «" + taq[1] + "»",
                 "mahzûf bir mübtedânın mahzûf haberine — takdiri: «" + taq[2] + "»"), p=p)
def KIN(role, p=None): return NAME("كِنَانَةَ", "kinana", role, dipt="tanith", p=p)
def QUR(role, p=None): return NAME("قُرَيْشٍ", "quraysh", role, p=p)
def WALAD(role, p=None): return [NOUN("وَلَدِ", "walad", role, mudaf=True), NAME("عَبْدِ", "abd", "mi", mudaf=True), NAME("الْمُطَّلِبِ", "muttalib", "mi", p=p)]
def AYY(): return NOUN("أَيِّ", "ayy", "majr", pos="pron", mudaf=True, g=["al-istifham"], note=(" — اسْمُ اسْتِفْهَامٍ مُعْرَبٌ", " — the declining interrogative «which»", " — mu'rab soru ismi «hangi»"))
def ABGHAD(): return NOUN("أَبْغَضِ", "abghad", "majr", mudaf=True, g=["ism-tafdil"], note=(" — اسْمُ تَفْضِيلٍ", " — an elative «most hateful»", " — ism-i tafdîl «en sevilmeyen»"))
def ILA(): return PREPT("إِلَى", "ila", H("بِـ«أَبْغَضِ»", "«most hateful»", "«ebgad»a"))
def FA_ANTA():
    return PART("فَأَنْتَ", "anta", "الْفَاءُ اسْتِئْنَافِيَّةٌ، وَأَنْتَ ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ.",
                "The fa resumes; «you» — a detached pronoun built on fatḥa, in the seat of raf' as the mubtadaʾ.", "Fâ isti'nâf içindir; «sen» — fetha üzere mebnî munfasıl zamir, mübtedâ olarak mahallen merfû.",
                ["mubtada-khabar", "al-mabni-wal-mudmar"], pre=("fa",), pos="pron")
def IDHAN(): return PART("إِذًا", "idhan", "حَرْفُ جَوَابٍ وَجَزَاءٍ مُهْمَلٌ (لَمْ يَلِهِ مُضَارِعٌ يَنْصِبُهُ).", "«then» — the particle of answer and consequence, here governing nothing.", "«o hâlde» — cevap ve cezâ harfi, burada amel etmez.")
def NAAM(): return PART("نَعَمْ", "naam", "حَرْفُ جَوَابٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "«yes» — the answer particle.", "«evet» — cevap harfi.", p=".")
def FAMIN(): return PREPT("فَمِنْ", "min", H("بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ، تَقْدِيرُهُ: فَمِنْ أَيِّهِمْ أَنْتَ", "an omitted, fronted khabar: «then of which of them are you?»", "öne alınmış mahzûf habere — takdiri: «sen hangisindensin?»"),
                          pre=("fa-isti",))
def KH_ANTA(): return H("بِمَحْذُوفٍ خَبَرٍ لِلْمُبْتَدَإِ «أَنْتَ»", "an omitted khabar of «you»", "«ente»nin mahzûf haberine")

TITLES = [{"ar": "مِنْ أَبْغَضِ كِنَانَةَ إِلَى كِنَانَةَ", "en": "Of the most hated of Kināna to Kināna", "tr": "Kinâne'nin Kinâne'ye en sevimsizi"},
          {"ar": "السِّرُّ الَّذِي بَيْنِي وَبَيْنَكَ", "en": "The secret between you and me", "tr": "Seninle benim aramdaki sır"}]
S1 = [
 SEN(1, "Al-Shaybānī said:", "Şeybânî dedi ki:", SHAYBANI()),
 SEN(2, "Abū al-ʿAbbās, the Commander of the Faithful, went out on an outing at al-Anbār,", "Mü'minlerin emîri Ebü'l-Abbas, Enbâr'da gezintiye çıktı;",
 [VERB("خَرَجَ", "kharaja", "m", doer_after=True), NOUN("أَبُو", "ab", "fail", sign="5", mudaf=True), NAME("الْعَبَّاسِ", "abbas-saffah", "mi"),
  NOUN("أَمِيرُ", "amir", "badal", "raf", mudaf=True, of=("أَبُو الْعَبَّاسِ", "Abū al-ʿAbbās", "Ebü'l-Abbas")), NOUN("الْمُؤْمِنِينَ", "mumin", "mi", sign="smp"),
  NOUN("مُتَنَزِّهًا", "mutanazzih", "hal", note=(" مِنْ «أَبُو الْعَبَّاسِ» — اسْمُ فَاعِلٍ مِنْ «تَنَزَّهَ»: خَرَجَ إِلَى الْخَلَاءِ لِلنُّزْهَةِ", " of «Abū al-ʿAbbās» — the active participle of تَنَزَّهَ: going out into the open for pleasure",
       " («Ebü'l-Abbas»tan) — «tenezzehe»nin ism-i fâili: gezintiye çıkan")),
  NAME("بِالْأَنْبَارِ", "anbar-town", "majr", pre=("bi",), note=(" — وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«مُتَنَزِّهًا»", "; the phrase hangs on «on an outing»", "; câr-mecrûr «mütenezzihen»e müteallik"), p="،")]),
 SEN(3, "and he went deep into his outing and drew away from his companions;", "gezintisinde iyice uzaklaştı ve adamlarından ayrıldı;",
 [VERB("فَأَمْعَنَ", "amana-persist", "m", form="form-iv-verbs", hid="هُوَ", ref=AA, pre=("fa",)), PREPT("فِي", "fi", H("بِـ«أَمْعَنَ»", "«went deep»", "«em'ane»ye")),
  NOUN("نُزْهَتِهِ", "nuzha", "majr", enc="هِ", ref=AA),
  VERB("وَانْتَبَذَ", "intabadha", "m", form="form-viii-verbs", hid="هُوَ", ref=AA, pre=("wa",)), PREPT("مِنْ", "min", H("بِـ«انْتَبَذَ»", "«drew away»", "«intebeze»ye")),
  NOUN("أَصْحَابِهِ", "sahib", "majr", enc="هِ", ref=AA, note=(" — جَمْعُ صَاحِبٍ", " — plural of صَاحِب", " — sâhib'in çoğulu"), p="؛")]),
 SEN(4, "and he came upon a Bedouin's tent, and the Bedouin said to him: Of whom is the man?", "derken bir bedevînin çadırına vardı. Bedevî ona: Adam kimlerden? dedi.",
 [VERB("فَوَافَى", "lb-wafa", "ma", form="form-iii-verbs", g=["naqis-verbs"], hid="هُوَ", ref=AA, pre=("fa",)), NOUN("خِبَاءً", "khiba", "maful"),
  NOUN("لِأَعْرَابِيٍّ", "arabi-bedouin", "majr", pre=("li",), note=(" — وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِمَحْذُوفٍ نَعْتٍ لِـ«خِبَاءً»", "; the phrase hangs on an omitted adjective of «a tent»", "; câr-mecrûr «hibâen»in mahzûf na'tına müteallik"), p="،"),
  QALA_AFTER(pre=("fa",)), PRON_J("لَهُ", "li", "هُ", H("بِـ«قَالَ»", "«said»", "«kâle»ye"), ref=AA), NOUN("الْأَعْرَابِيُّ", "arabi-bedouin", "fail", p=":"),
  tok("مِمَّنِ", "man-istifham", "pron", ["huruf-jarr", "al-istifham"],
      "مِنْ حَرْفُ جَرٍّ، وَمَنْ اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ — وَحُرِّكَ بِالْكَسْرِ لِالْتِقَاءِ السَّاكِنَيْنِ — فِي مَحَلِّ جَرٍّ، وَأُدْغِمَتِ النُّونُ فِي الْمِيمِ؛ وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ.",
      "مِنْ «of», a jarr letter, with مَنْ «whom?», an interrogative built on sukūn (moved to kasra before the next sukūn), in the seat of jarr, the nūn merged into the mīm — the phrase hangs on an omitted, fronted khabar.",
      "«min» cer harfi; «men» sükûn üzere mebnî soru ismi (iki sâkin karşılaştığı için kesre aldı), mahallen mecrûr; nûn mîme idgâm edildi — câr-mecrûr öne alınmış mahzûf habere müteallik.",
      segments=[seg("مِ", "min", "prep"), seg("مَّنِ", "man-istifham", "pron")]),
  NOUN("الرَّجُلُ", "rajul", "mubtm", p="؟")]),
 SEN(5, "He said: Of Kināna.", "Dedi ki: Kinâne'den.", [QH(AA), MIN(("أَنَا مِنْ كِنَانَةَ", "I am of Kināna", "ben Kinâne'denim")), KIN("majr", ".")]),
 SEN(6, "He said: Of which Kināna?", "Dedi ki: Kinâne'nin hangisinden?", [QH(AR), MIN(("أَنْتَ مِنْ أَيِّ كِنَانَةَ", "you are of which Kināna", "sen Kinâne'nin hangisindensin")), AYY(), KIN("mi", "؟")]),
 SEN(7, "He said: Of the most hated of Kināna to Kināna.", "Dedi ki: Kinâne'nin Kinâne'ye en sevimsizinden.",
 [QH(AA), MIN(("أَنَا مِنْ أَبْغَضِ كِنَانَةَ", "I am of the most hated of Kināna", "ben Kinâne'nin en sevimsizindenim")), ABGHAD(), KIN("mi"), ILA(), KIN("majr", ".")]),
 SEN(8, "He said: Then you are of Quraysh!", "Dedi ki: O hâlde sen Kureyş'tensin!", [QH(AR), FA_ANTA(), IDHAN(), PREPT("مِنْ", "min", KH_ANTA()), QUR("majr", "!")]),
 SEN(9, "He said: Yes.", "Dedi ki: Evet.", [QH(AA), NAAM()]),
 SEN(10, "He said: Then of which Quraysh!", "Dedi ki: Peki Kureyş'in hangisinden!", [QH(AR), FAMIN(), AYY(), QUR("mi", "!")]),
 SEN(11, "He said: Of the most hated of Quraysh to Quraysh.", "Dedi ki: Kureyş'in Kureyş'e en sevimsizinden.",
 [QH(AA), MIN(("أَنَا مِنْ أَبْغَضِ قُرَيْشٍ", "I am of the most hated of Quraysh", "ben Kureyş'in en sevimsizindenim")), ABGHAD(), QUR("mi"), ILA(), QUR("majr", "،")]),
 SEN(12, "He said: Then you are of the sons of ʿAbd al-Muṭṭalib!", "Dedi ki: O hâlde sen Abdülmuttalib oğullarındansın!", [QH(AR), FA_ANTA(), IDHAN(), PREPT("مِنْ", "min", KH_ANTA()), *WALAD("majr", "!")]),
 SEN(13, "He said: Yes.", "Dedi ki: Evet.", [QH(AA), NAAM()]),
 SEN(14, "He said: Then of which of the sons of ʿAbd al-Muṭṭalib?", "Dedi ki: Peki Abdülmuttalib oğullarının hangisinden?", [QH(AR), FAMIN(), AYY(), *WALAD("mi", "؟")]),
 SEN(15, "He said: Of the most hated of the sons of ʿAbd al-Muṭṭalib to the sons of ʿAbd al-Muṭṭalib.", "Dedi ki: Abdülmuttalib oğullarının Abdülmuttalib oğullarına en sevimsizinden.",
 [QH(AA), MIN(("أَنَا مِنْ أَبْغَضِ وَلَدِ عَبْدِ الْمُطَّلِبِ", "I am of the most hated of the sons of ʿAbd al-Muṭṭalib", "ben Abdülmuttalib oğullarının en sevimsizindenim")), ABGHAD(), *WALAD("mi"), ILA(), *WALAD("majr", ".")]),
 SEN(16, "He said: Then you are the Commander of the Faithful — peace be upon you, O Commander of the Faithful!", "Dedi ki: O hâlde sen mü'minlerin emîrisin; selâm sana ey mü'minlerin emîri!",
 [QH(AR), FA_ANTA(), IDHAN(), NOUN("أَمِيرُ", "amir", "khabar", mudaf=True), NOUN("الْمُؤْمِنِينَ", "mumin", "mi", sign="smp", p="،"),
  NOUN("السَّلَامُ", "salam", "mubt", note=(" — وَالْجُمْلَةُ دُعَائِيَّةٌ", " — a clause of greeting and prayer", " — dua cümlesi")),
  PRON_J("عَلَيْكَ", "ala", "كَ", H("بِمَحْذُوفٍ خَبَرٍ", "an omitted khabar", "mahzûf habere"), ref=AA), YA(),
  NOUN("أَمِيرَ", "amir", "munada", mudaf=True, note=(" — مُنَادًى مُضَافٌ", " — a called noun that is annexed", " — muzâf münâdâ")), NOUN("الْمُؤْمِنِينَ", "mumin", "mi", sign="smp", p="!")]),
 SEN(17, "And he leapt up to him; and he liked what he saw of him and ordered a gift for him.", "Bedevî yerinden fırlayıp ona doğru atıldı; o da gördüğünü beğendi ve ona bir ödül verilmesini emretti.",
 [VERB("وَوَثَبَ", "wathaba", "m", hid="هُوَ", ref=AR, pre=("wa",)), PRON_J("إِلَيْهِ", "ila", "هِ", H("بِـ«وَثَبَ»", "«leapt»", "«vesebe»ye"), ref=AA, p="،"),
  VERB("فَاسْتَحْسَنَ", "istahsana", "m", form="form-x-verbs", hid="هُوَ", ref=AA, pre=("fa",)),
  PART("مَا", "ma-mawsula", "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«اسْتَحْسَنَ».", "«what» — a relative noun built on sukūn, in the seat of nasb as the object of «liked».",
       "«şeyi» — sükûn üzere mebnî ism-i mevsûl, «istahsene»nin mef'ûlü olarak mahallen mansûb.", ["ism-mawsul", "maful-bihi"], pos="pron"),
  VERB("رَأَى", "raa", "ma", g=["mahmuz-verbs", "naqis-verbs"], hid="هُوَ", ref=AA, cl=(" — وَالْجُمْلَةُ صِلَةُ الْمَوْصُولِ لَا مَحَلَّ لَهَا، وَالْعَائِدُ مَحْذُوفٌ: رَآهُ", "; the clause is the relative's ṣila, with no seat; the returning pronoun is left out («saw it»)", "; cümle sıla, mahalli yok; âid mahzûf («onu gördü»)")),
  PRON_J("مِنْهُ", "min", "هُ", H("بِـ«رَأَى»", "«saw»", "«reâ»ya"), ref=AR),
  VERB("وَأَمَرَ", "amara-command", "m", hid="هُوَ", ref=AA, pre=("wa",)), PRON_J("لَهُ", "li", "هُ", H("بِـ«أَمَرَ»", "«ordered»", "«emera»ya"), ref=AR),
  NOUN("بِجَائِزَةٍ", "jaiza", "majr", pre=("bi",), note=(" — وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«أَمَرَ»", "; the phrase hangs on «ordered»", "; câr-mecrûr «emera»ya müteallik"), p=".")]),
]
S2 = [
 SEN(18, "Al-Shaybānī said:", "Şeybânî dedi ki:", SHAYBANI()),
 SEN(19, "Al-Ḥajjāj went out hunting at al-Madīna,", "Haccâc Medine'de ava çıktı;",
 [VERB("خَرَجَ", "kharaja", "m", doer_after=True), NAME("الْحَجَّاجُ", "hajjaj-ibn-yusuf", "fail"),
  NOUN("مُتَصَيِّدًا", "mutasayyid", "hal", note=(" مِنَ «الْحَجَّاجُ» — اسْمُ فَاعِلٍ مِنْ «تَصَيَّدَ»: طَالِبًا لِلصَّيْدِ", " of «al-Ḥajjāj» — the active participle of تَصَيَّدَ: out to hunt", " («Haccâc»tan) — «tesayyede»nin ism-i fâili: avlanmak üzere")),
  NOUN("بِالْمَدِينَةِ", "madina", "majr", pre=("bi",), note=(" — وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«خَرَجَ»", "; the phrase hangs on «went out»", "; câr-mecrûr «harece»ye müteallik"), p="،")]),
 SEN(20, "and he stopped by a Bedouin pasturing camels of his,", "ve kendine ait develeri otlatan bir bedevînin yanında durdu;",
 [VERB("فَوَقَفَ", "waqafa", "m", g=["mithal-verbs"], hid="هُوَ", ref=HJ, pre=("fa",)), PREPT("عَلَى", "ala", H("بِـ«وَقَفَ»", "«stopped»", "«vakafe»ye")), NOUN("أَعْرَابِيٍّ", "arabi-bedouin", "majr"),
  VERB("يَرْعَى", "raa-graze", "ua", g=["naqis-verbs"], hid="هُوَ", ref=AR, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ جَرٍّ نَعْتٌ لِـ«أَعْرَابِيٍّ»", "; the clause describes «a Bedouin», in the seat of jarr", "; cümle «a'râbiyyin»in na'tı, mahallen mecrûr")),
  NOUN("إِبِلًا", "ibil", "maful"), PRON_J("لَهُ", "li", "هُ", H("بِمَحْذُوفٍ نَعْتٍ لِـ«إِبِلًا»", "an omitted adjective of «camels»", "«ibilen»in mahzûf na'tına"), ref=AR, p="،")]),
 SEN(21, "and he said to him: O Bedouin, how have you found the conduct of your governor al-Ḥajjāj?", "ona: Ey bedevî, emîriniz Haccâc'ın gidişatını nasıl buldun? dedi.",
 [QALA_AFTER(pre=("fa",)) if False else VERB("فَقَالَ", "qala", "m", g=["hollow-verbs"], hid="هُوَ", ref=HJ, cl=QALA_W, pre=("fa",)),
  PRON_J("لَهُ", "li", "هُ", H("بِـ«قَالَ»", "«said»", "«kâle»ye"), ref=AR, p=":"), YA(),
  NOUN("أَعْرَابِيُّ", "arabi-bedouin", "munada", "raf", note=(" — مُنَادًى نَكِرَةٌ مَقْصُودَةٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ نَصْبٍ", " — an intended indefinite called noun, built on ḍamma in the seat of nasb", " — nekre-i maksûde münâdâ, damme üzere mebnî, mahallen mansûb"), p="،"),
  PART("كَيْفَ", "kayfa", "اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ نَصْبٍ حَالٌ، أَوْ مَفْعُولٌ بِهِ ثَانٍ إِنْ جُعِلَتْ «رَأَى» قَلْبِيَّةً.", "«how?» — an interrogative noun built on fatḥa, in the seat of nasb as a ḥāl (or as the second object if «found» is taken as a verb of the heart).",
       "«nasıl?» — fetha üzere mebnî soru ismi, hâl olarak mahallen mansûb («reâ» kalbî sayılırsa ikinci mef'ûl).", ["al-istifham", "hal"], pos="noun"),
  VERB("رَأَيْتَ", "raa", "mta", g=["mahmuz-verbs", "naqis-verbs"]), NOUN("سِيرَةَ", "sira", "maful", mudaf=True), NOUN("أَمِيرِكُمُ", "amir", "mi", enc="كُمُ", ref=("أَهْلِ النَّاحِيَةِ", "the people of the place", "oranın halkı")),
  NAME("الْحَجَّاجِ", "hajjaj-ibn-yusuf", "badal", "jarr", of=("أَمِيرِكُمُ", "your governor", "emîriniz"), p="؟")]),
 SEN(22, "The Bedouin said to him: A tyrant, an oppressor! May God not grant him life!", "Bedevî ona dedi ki: Zorba, zalim! Allah ona ömür vermesin!",
 [QALA_AFTER(), PRON_J("لَهُ", "li", "هُ", H("بِـ«قَالَ»", "«said»", "«kâle»ye"), ref=HJ), NOUN("الْأَعْرَابِيُّ", "arabi-bedouin", "fail", p=":"),
  NOUN("غَشُومٌ", "ghashum", "khmh", note=(" — تَقْدِيرُهُ: هُوَ غَشُومٌ؛ صِيغَةُ مُبَالَغَةٍ مِنْ «غَشَمَ»: ظَلَمَ", " — understood «he is a tyrant»; an intensive form of غَشَمَ «to treat with violence»", " — takdiri «o zorbadır»; «gaşeme»den mübalağa sîgası")),
  NOUN("ظَلُومٌ", "zalum", "khabar", note=(" ثَانٍ — صِيغَةُ مُبَالَغَةٍ مِنْ «ظَلَمَ»", ", a second one — an intensive form of ظَلَمَ", " (ikinci haber) — «zaleme»den mübalağa sîgası"), p="!"),
  PART("لَا", "la-nafiya", "حَرْفُ نَفْيٍ لِلدُّعَاءِ مَبْنِيٌّ عَلَى السُّكُونِ.", "«not» — the negation of a prayer.", "«lâ» — beddua için nefy harfi.", ["la-nafiya"]),
  VERB("حَيَّاهُ", "hayya", "ma", form="form-ii-verbs", g=["naqis-verbs"], enc="هُ", encref=HJ, doer_after=True, note=(" — وَالْجُمْلَةُ دُعَائِيَّةٌ لَا مَحَلَّ لَهَا", "; a clause of prayer, with no seat", "; dua cümlesi, mahalli yok")),
  ALLAH_FAIL(p="!")]),
 SEN(23, "He said: Then why have you not complained of him to the Commander of the Faithful, ʿAbd al-Malik?", "Dedi ki: Peki onu mü'minlerin emîri Abdülmelik'e niçin şikâyet etmediniz?",
 [VERB("فَقَالَ", "qala", "m", g=["hollow-verbs"], hid="هُوَ", ref=HJ, cl=QALA_W, pre=("fa",), p=":"),
  tok("فَلِمَ", "ma-istifham", "pron", ["al-istifham", "huruf-jarr"],
      "الْفَاءُ اسْتِئْنَافِيَّةٌ، وَاللَّامُ حَرْفُ جَرٍّ، وَمَا اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ، حُذِفَتْ أَلِفُهَا لِدُخُولِ الْجَارِّ؛ وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«شَكَوْتُمُوهُ».",
      "The fa resumes; «why?» — the jarr lām on the interrogative mā, whose alif drops after a preposition; the phrase hangs on «complained of him».",
      "Fâ isti'nâf içindir; «niçin?» — istifhâm mâ'sı üzerinde cer lâmı; harf-i cerden sonra elifi düşer; câr-mecrûr «şekevtümûhu»ya müteallik.",
      segments=[seg("فَ", "fa", "conj"), seg("لِ", "li", "prep"), seg("مَ", "ma-istifham", "pron")]),
  PART("لَا", "la-nafiya", "حَرْفُ نَفْيٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "«not» — the negation (here before a past verb).", "«lâ» nefy harfi (burada mâzîden önce).", ["la-nafiya"]),
  VERB("شَكَوْتُمُوهُ", "shaka", "mtum", g=["naqis-verbs"], enc="هُ", encref=HJ, note=(" — وَالْوَاوُ لِإِشْبَاعِ ضَمَّةِ الْمِيمِ لَمَّا اتَّصَلَ بِهَا الضَّمِيرُ", "; the waw lengthens the mīm's ḍamma before the attached pronoun", "; zamir bitişince mîmin ötresi vâv ile uzatıldı")),
  PREPT("إِلَى", "ila", H("بِـ«شَكَوْتُمُوهُ»", "«complained of him»", "«şekevtümûhu»ya")), NOUN("أَمِيرِ", "amir", "majr", mudaf=True), NOUN("الْمُؤْمِنِينَ", "mumin", "mi", sign="smp"),
  NAME("عَبْدِ", "abd", "badal", "jarr", mudaf=True, of=("أَمِيرِ الْمُؤْمِنِينَ", "the Commander of the Faithful", "mü'minlerin emîri")), NAME("الْمَلِكِ", "malik-abd-al-malik", "mi", p="؟")]),
 SEN(24, "He said: Then he is more unjust and more tyrannical!", "Dedi ki: O, daha zalim ve daha zorbadır!",
 [QH(AR), NOUN("فَأَظْلَمُ", "azlam", "khmh", dipt="wasf", pre=("fa-isti",), g=["ism-tafdil"], note=(" — تَقْدِيرُهُ: فَهُوَ أَظْلَمُ؛ اسْمُ تَفْضِيلٍ", " — understood «then he is more unjust»; an elative", " — takdiri «o daha zalimdir»; ism-i tafdîl")),
  NOUN("وَأَغْشَمُ", "aghsham", "atf", "raf", dipt="wasf", pre=("wa",), g=["ism-tafdil"], of=("أَظْلَمُ", "more unjust", "ezlem"), note=(" — اسْمُ تَفْضِيلٍ مِنْ «غَشَمَ»", " — an elative of غَشَمَ", " — «gaşeme»den ism-i tafdîl"), p="!")]),
 SEN(25, "And while he was so, the horsemen suddenly surrounded him,", "O böyleyken birden atlılar onu kuşattı;",
 [NOUN("فَبَيْنَا", "bayna-a", "zarf", pre=("fa-isti",), note=(" — «بَيْنَ» أُشْبِعَتْ فَتْحَتُهَا فَصَارَتْ أَلِفًا، ظَرْفُ زَمَانٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ، مُضَافٌ إِلَى الْجُمْلَةِ بَعْدَهُ، مُتَعَلِّقٌ بِجَوَابِهِ «أَحَاطَتْ»",
       " — بَيْنَ with its fatḥa drawn out into an alif: an adverb of time built on sukūn in the seat of nasb, annexed to the clause after it and hanging on its answer «surrounded»",
       " — fethası uzatılıp elife dönmüş «beyne»: sükûn üzere mebnî zaman zarfı, mahallen mansûb; sonraki cümleye muzâf, cevabı «ehâtat»a müteallik")),
  PART("هُوَ", "huwa", "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ، يَعُودُ عَلَى الْأَعْرَابِيِّ.", "«he» (the Bedouin) — a detached pronoun built on fatḥa, in the seat of raf' as the mubtadaʾ.",
       "«o» (bedevî) — fetha üzere mebnî munfasıl zamir, mübtedâ olarak mahallen merfû.", ["mubtada-khabar", "al-mabni-wal-mudmar"], pos="pron"),
  PART("كَذَلِكَ", "kadhalika", "الْكَافُ حَرْفُ جَرٍّ لِلتَّشْبِيهِ، وَذَا اسْمُ إِشَارَةٍ فِي مَحَلِّ جَرٍّ، وَاللَّامُ لِلْبُعْدِ، وَالْكَافُ لِلْخِطَابِ — وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِمَحْذُوفٍ خَبَرٍ لِـ«هُوَ».",
       "«so, like that» — the kāf of likeness, a jarr letter, on the demonstrative ذَا (with the lām of distance and the kāf of address); the phrase hangs on an omitted khabar of «he».",
       "«öyle» — teşbih kâfı (cer harfi) ve işaret ismi «zâ» (uzaklık lâmı ve hitap kâfıyla); câr-mecrûr «hüve»nin mahzûf haberine müteallik.", ["huruf-jarr", "asma-al-ishara-wa-sighuha"]),
  PART("إِذْ", "idh", "إِذِ الْفُجَائِيَّةُ مَبْنِيَّةٌ عَلَى السُّكُونِ، تَقَعُ فِي جَوَابِ «بَيْنَا».", "«when suddenly» — the إِذْ of surprise, built on sukūn, which comes in the answer of بَيْنَا.",
       "«derken birden» — mufâcee «iz»i, sükûn üzere mebnî; «beynâ»nın cevabında gelir.", ["maful-fih"]),
  VERB("أَحَاطَتْ", "ahata", "mt", form="form-iv-verbs", g=["hollow-verbs"], doer_after=True), PRON_J("بِهِ", "bi", "هِ", H("بِـ«أَحَاطَتْ»", "«surrounded»", "«ehâtat»a"), ref=AR),
  NOUN("الْخَيْلُ", "khayl", "fail", note=(" — وَالْمُرَادُ الْفُرْسَانُ", " — meaning the horsemen", " — atlılar kastedilir"), p="،")]),
 SEN(26, "and al-Ḥajjāj pointed to the Bedouin, and he was seized and carried off;", "Haccâc bedevîyi işaret etti; o da yakalanıp götürüldü;",
 [VERB("فَأَوْمَأَ", "awmaa", "m", form="form-iv-verbs", g=["mahmuz-verbs"], doer_after=True, pre=("fa",)), NAME("الْحَجَّاجُ", "hajjaj-ibn-yusuf", "fail"),
  PREPT("إِلَى", "ila", H("بِـ«أَوْمَأَ»", "«pointed»", "«evmee»ye")), NOUN("الْأَعْرَابِيِّ", "arabi-bedouin", "majr", p="،"),
  VERB("فَأُخِذَ", "akhadha", "p", g=["mahmuz-verbs", "al-majhul-fil-kafiya"], hid="هُوَ", ref=AR, pre=("fa",)),
  VERB("وَحُمِلَ", "hamala", "p", g=["al-majhul-fil-kafiya"], hid="هُوَ", ref=AR, pre=("wa",), p="؛")]),
 SEN(27, "and when he came to be with him he said: Who is this?", "Onunla birlikte olunca: Bu kim? dedi.",
 [PART("فَلَمَّا", "lamma", "الْفَاءُ عَاطِفَةٌ، وَلَمَّا ظَرْفٌ بِمَعْنَى «حِينَ» مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ، مُتَعَلِّقٌ بِجَوَابِهِ، مُضَافٌ إِلَى الْجُمْلَةِ بَعْدَهُ.",
       "The fa conjoins; لَمَّا «when», an adverb built on sukūn in the seat of nasb, hanging on its answer and annexed to the clause after it.",
       "Fâ atıf; «lemmâ» («-ınca»), sükûn üzere mebnî zarf, mahallen mansûb; cevabına müteallik, sonraki cümleye muzâf.", ["maful-fih"], pre=("fa",)),
  VERB("صَارَ", "sara", "m", form="kana-wa-akhawatuha", g=["hollow-verbs"], hid="هُوَ", ref=AR, note=(" — مِنْ أَخَوَاتِ كَانَ، وَاسْمُهُ مُسْتَتِرٌ", " — a sister of kāna; its noun is hidden", " — kâne'nin kardeşi; ismi gizli")),
  NOUN("مَعَهُ", "maa", "zarf", enc="هُ", ref=HJ, note=(" — مُتَعَلِّقٌ بِمَحْذُوفٍ خَبَرِ «صَارَ»", " — hanging on the omitted predicate of «came to be»", " — «sâra»nın mahzûf haberine müteallik")),
  VERB("قَالَ", "qala", "m", g=["hollow-verbs"], hid="هُوَ", ref=AR, cl=(" — وَالْجُمْلَةُ جَوَابُ «لَمَّا» لَا مَحَلَّ لَهَا", "; the clause answers «when», with no seat", "; cümle «lemmâ»nın cevabı, mahalli yok"), p=":"),
  PART("مَنْ", "man-istifham", "اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ.", "«who?» — an interrogative noun built on sukūn, in the seat of raf' as the mubtadaʾ.", "«kim?» — sükûn üzere mebnî soru ismi, mübtedâ olarak mahallen merfû.", ["al-istifham", "mubtada-khabar"], pos="pron"),
  ISHARA_T("هَذَا", "hadha", "فِي مَحَلِّ رَفْعٍ خَبَرٌ", "in the seat of raf' as the khabar", "haber olarak mahallen merfû", p="؟")]),
 SEN(28, "They said to him: Al-Ḥajjāj!", "Ona dediler ki: Haccâc!",
 [QALU(("الْفُرْسَانِ", "the horsemen", "atlılar"), p=None), PRON_J("لَهُ", "li", "هُ", H("بِـ«قَالُوا»", "«said»", "«kâlû»ya"), ref=AR, p=":"),
  NAME("الْحَجَّاجُ", "hajjaj-ibn-yusuf", "khmh", note=(" — تَقْدِيرُهُ: هُوَ الْحَجَّاجُ", " — understood «he is al-Ḥajjāj»", " — takdiri «o Haccâc'tır»"), p="!")]),
 SEN(29, "So he moved his mount until he was close to him, then he called out to him: O Ḥajjāj!", "Bunun üzerine bineğini sürüp ona yaklaştı, sonra ona seslendi: Ey Haccâc!",
 [VERB("فَحَرَّكَ", "harraka", "m", form="form-ii-verbs", hid="هُوَ", ref=AR, pre=("fa",)), NOUN("دَابَّتَهُ", "dabba", "maful", enc="هُ", ref=AR),
  PART("حَتَّى", "hatta", "حَرْفُ ابْتِدَاءٍ وَغَايَةٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "«until» — a particle of the limit, opening a new clause.", "«-e kadar» — gâye ve ibtidâ harfi.", ["hatta-uses"] if False else []),
  VERB("صَارَ", "sara", "m", form="kana-wa-akhawatuha", g=["hollow-verbs"], hid="هُوَ", ref=AR, note=(" — مِنْ أَخَوَاتِ كَانَ، وَاسْمُهُ مُسْتَتِرٌ", " — a sister of kāna; its noun is hidden", " — kâne'nin kardeşi; ismi gizli")),
  NOUN("بِالْقُرْبِ", "qurb", "majr", pre=("bi",), note=(" — وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِمَحْذُوفٍ خَبَرِ «صَارَ»", "; the phrase hangs on the omitted predicate of «was»", "; câr-mecrûr «sâra»nın mahzûf haberine müteallik")),
  PRON_J("مِنْهُ", "min", "هُ", H("بِـ«الْقُرْبِ»", "«closeness»", "«el-kurb»e"), ref=HJ, p="،"),
  PART("ثُمَّ", "thumma", "حَرْفُ عَطْفٍ لِلتَّرْتِيبِ مَعَ التَّرَاخِي مَبْنِيٌّ عَلَى الْفَتْحِ.", "«then» — a conjunction of order after an interval.", "«sonra» — terâhî ile tertip için atıf harfi.", ["atf-nasaq"]),
  VERB("نَادَاهُ", "nada", "ma", form="form-iii-verbs", g=["naqis-verbs"], enc="هُ", encref=HJ, hid="هُوَ", ref=AR, p=":"), YA(),
  NAME("حَجَّاجُ", "hajjaj-ibn-yusuf", "munada", "raf", note=(" — مُنَادًى عَلَمٌ مُفْرَدٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ نَصْبٍ", " — a single proper name called, built on ḍamma in the seat of nasb", " — müfred alem münâdâ, damme üzere mebnî, mahallen mansûb"), p="!")]),
 SEN(30, "He said: What do you wish, O Bedouin?", "Dedi ki: Ne istiyorsun ey bedevî?",
 [QH(HJ), PART("مَا", "ma-istifham", "اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ مُقَدَّمٌ لِـ«تَشَاءُ».", "«what?» — an interrogative noun built on sukūn, in the seat of nasb as the fronted object of «wish».",
       "«ne?» — sükûn üzere mebnî soru ismi, «teşâu»nun öne alınmış mef'ûlü olarak mahallen mansûb.", ["al-istifham", "maful-bihi"], pos="pron"),
  VERB("تَشَاءُ", "shaa", "u", g=["hollow-verbs", "mahmuz-verbs"], hid="أَنْتَ", ref=AR), YA(),
  NOUN("أَعْرَابِيُّ", "arabi-bedouin", "munada", "raf", note=(" — مُنَادًى نَكِرَةٌ مَقْصُودَةٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ نَصْبٍ", " — an intended indefinite called noun, built on ḍamma in the seat of nasb", " — nekre-i maksûde münâdâ, damme üzere mebnî, mahallen mansûb"), p="؟")]),
 SEN(31, "He said: The secret between you and me — I would like it to stay hidden!", "Dedi ki: Seninle benim aramdaki sır — gizli kalmasını isterim!",
 [QH(AR), NOUN("السِّرُّ", "sirr", "mubt"),
  PART("الَّذِي", "alladhi", "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ نَعْتٌ لِـ«السِّرُّ».", "«which» — a relative noun built on sukūn, in the seat of raf' as an adjective of «the secret».",
       "«ki o» — sükûn üzere mebnî ism-i mevsûl, «es-sirru»nun na'tı olarak mahallen merfû.", ["ism-mawsul", "naat-sifa"], pos="pron"),
  NOUN("بَيْنِي", "bayna", "zarf", enc="ي", ref=AR, note=(" — مُتَعَلِّقٌ بِمَحْذُوفٍ صِلَةٍ تَقْدِيرُهُ: اسْتَقَرَّ", " — hanging on an omitted ṣila, «(which) lies»", " — takdiri «istekarra» olan mahzûf sılaya müteallik")),
  NOUN("وَبَيْنَكَ", "bayna", "atf", "nasb", enc="كَ", ref=HJ, pre=("wa",), of=("بَيْنِي", "between me", "benim aram")),
  VERB("أُحِبُّ", "ahabba", "u", form="form-iv-verbs", g=["doubled-verbs"], hid="أَنَا", ref=AR, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ «السِّرُّ»، وَالرَّابِطُ الضَّمِيرُ الْمُسْتَتِرُ فِي «يَكُونَ»", "; the clause is the khabar of «the secret», bound to it by the hidden pronoun in «be»", "; cümle «es-sirru»nun haberi, mahallen merfû; râbıt «yekûne»deki gizli zamir")),
  PART("أَنْ", "an-masdariyya", "حَرْفٌ مَصْدَرِيٌّ وَنَصْبٍ مَبْنِيٌّ عَلَى السُّكُونِ — وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«أُحِبُّ».", "أَنْ, the masdar-making particle that puts the present verb in nasb — the masdar it makes is the object of «I would like».",
       "«en»: masdar ve nasb harfi — te'vil edilen masdar «uhibbu»nun mef'ûlü, mahallen mansûb.", ["an-masdariyya", "nawasib-wa-jawazim-al-mudari"]),
  VERB("يَكُونَ", "kana", "us", form="kana-wa-akhawatuha", g=["hollow-verbs"], note=(" — نَاقِصٌ، وَاسْمُهُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى السِّرِّ", "; defective, its noun the hidden «it» (the secret)", "; nâkıs, ismi gizli «hüve» (sır)")),
  NOUN("مَكْتُومًا", "maktum", "khk", note=(" — اسْمُ مَفْعُولٍ مِنْ «كَتَمَ»", " — the passive participle of كَتَمَ «to hide»", " — «keteme»den ism-i mef'ûl"), p="!")]),
 SEN(32, "He said: And al-Ḥajjāj laughed and ordered that he be let go.", "Dedi ki: Haccâc güldü ve onun serbest bırakılmasını emretti.",
 [QH(SH), VERB("فَضَحِكَ", "dahika", "m", doer_after=True, pre=("fa",)), NAME("الْحَجَّاجُ", "hajjaj-ibn-yusuf", "fail"),
  VERB("وَأَمَرَ", "amara-command", "m", hid="هُوَ", ref=HJ, pre=("wa",)),
  NOUN("بِتَخْلِيَةِ", "takhliya", "majr", pre=("bi",), mudaf=True, note=(" — مَصْدَرُ «خَلَّى»؛ وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«أَمَرَ»", " — the maṣdar of خَلَّى «to leave free»; the phrase hangs on «ordered»", " — «hallâ»nın masdarı; câr-mecrûr «emera»ya müteallik")),
  NOUN("سَبِيلِهِ", "sabil", "mi", enc="هِ", ref=AR, p=".")]),
]
CHAPS = [S1, S2]
NEW_GLOSS = {
 "shaybani-rawi": NP("الشَّيْبَانِيّ", "al-Shaybānī — the narrator Ibn ʿAbd Rabbih cites by this nisba for these two reports (not named further there)", "Şeybânî — İbn Abdirabbih'in bu iki haberi nisbesiyle naklettiği râvi (orada başka adı verilmez)", level=3),
 "abbas-saffah": NP("الْعَبَّاس", "al-ʿAbbās — in the kunya Abū al-ʿAbbās of the first ʿAbbāsid caliph, ʿAbd Allāh al-Saffāḥ (d. 136 AH)", "Abbas — ilk Abbâsî halifesi Abdullah es-Seffâh'ın (ö. 136) künyesi Ebü'l-Abbas'ta", level=3),
 "mutanazzih": NN("مُتَنَزِّه", "ن ز ه", "going out for pleasure, on an outing (active participle of تَنَزَّهَ)", "gezintiye çıkan (tenezzehe'nin ism-i fâili)", level=5),
 "anbar-town": NP("الْأَنْبَار", "al-Anbār — a town on the Euphrates, al-Saffāḥ's seat", "Enbâr — Fırat kıyısında bir şehir, Seffâh'ın merkezi", level=4),
 "nuzha": NN("نُزْهَة", "ن ز ه", "an outing, a pleasure trip", "gezinti", level=4),
 "intabadha": NV("اِنْتَبَذَ", "ن ب ذ", "VIII", "to draw apart, to withdraw (مِنْ: from)", "ayrılıp uzaklaşmak", level=5),
 "abghad": NN("أَبْغَض", "ب غ ض", "more hateful, most hated (elative)", "daha sevimsiz, en sevilmeyen (ism-i tafdîl)", level=4),
 "istahsana": NV("اِسْتَحْسَنَ", "ح س ن", "X", "to find good, to like", "güzel bulmak, beğenmek", level=4),
 "jaiza": NN("جَائِزَة", "ج و ز", "a gift, a reward (given by a ruler)", "câize, hediye, ödül", level=4),
 "hajjaj-ibn-yusuf": NP("الْحَجَّاج", "al-Ḥajjāj ibn Yūsuf al-Thaqafī, the Umayyad governor (d. 95 AH)", "Haccâc b. Yûsuf es-Sekafî, Emevî valisi (ö. 95)", level=3),
 "mutasayyid": NN("مُتَصَيِّد", "ص ي د", "out hunting (active participle of تَصَيَّدَ)", "avlanmaya çıkmış (tesayyede'nin ism-i fâili)", level=5),
 "ghashum": NN("غَشُوم", "غ ش م", "tyrannical, violent (intensive)", "zorba (mübalağa)", level=6),
 "zalum": NN("ظَلُوم", "ظ ل م", "most unjust, an oppressor (intensive)", "çok zalim (mübalağa)", level=5),
 "malik-abd-al-malik": NP("الْمَلِك", "al-Malik «the King» (a name of God) — in the name ʿAbd al-Malik ibn Marwān, the Umayyad caliph (d. 86 AH)", "el-Melik (Allah'ın ismi) — Emevî halifesi Abdülmelik b. Mervân'ın (ö. 86) adında", level=3),
 "azlam": NN("أَظْلَم", "ظ ل م", "more unjust (elative)", "daha zalim (ism-i tafdîl)", level=4),
 "aghsham": NN("أَغْشَم", "غ ش م", "more tyrannical (elative)", "daha zorba (ism-i tafdîl)", level=6),
 "bayna-a": NN("بَيْنَا", "ب ي ن", "while (بَيْنَ with its alif of drawing-out, annexed to a clause)", "iken (işbâ' elifli «beyne», cümleye muzâf)", level=5),
 "maktum": NN("مَكْتُوم", "ك ت م", "hidden, kept secret (passive participle of كَتَمَ)", "gizli tutulan (ketem'in ism-i mef'ûlü)", level=4),
 "takhliya": NN("تَخْلِيَة", "خ ل و", "leaving free; تَخْلِيَةُ سَبِيلِهِ: letting him go", "serbest bırakma", level=5),
}
GLOSS_HERE = {"kinana": ("Kināna — the tribe, named after Kināna ibn Khuzayma, the Prophet's forefather", "Kinâne — Peygamber'in atası Kinâne b. Huzeyme'nin adını taşıyan kabile"),
              "sirr": ("a secret", "sır"), "khayl": ("horses; (here) horsemen", "atlar; (burada) atlılar")}
V_NEW = {"intabadha": SG.derived(SG.B8, SG.W8, "َ", "اِنْتَبَذ", "نْتَبِذ", "اِنْتَبِذ", "اِنْتِبَاذ", "مُنْتَبِذ", "مُنْتَبَذ", "اُنْتُبِذَ", "يُنْتَبَذُ", "اِنْتَبَذَ مِنْهُمْ: تَنَحَّى عَنْهُمْ وَاعْتَزَلَ"),
         "istahsana": SG.derived(SG.B10, SG.W10, "َ", "اِسْتَحْسَن", "سْتَحْسِن", "اِسْتَحْسِن", "اِسْتِحْسَان", "مُسْتَحْسِن", "مُسْتَحْسَن", "اُسْتُحْسِنَ", "يُسْتَحْسَنُ", "اِسْتَحْسَنَهُ: عَدَّهُ حَسَنًا")}
MANIFEST = manifest(SLUG, 4, {"ar": "فَأَنْتَ إِذًا أَمِيرُ الْمُؤْمِنِينَ!", "en": "Then You Are the Commander of the Faithful!", "tr": "O Hâlde Sen Mü'minlerin Emîrisin!"},
  {"ar": "أَعْرَابِيَّانِ وَأَمِيرَانِ", "en": "Two Bedouins and two rulers", "tr": "İki bedevî ve iki emîr"}, "iqd",
  "the chapter «قولهم في النوادر والملح» (witty and rare reports), vol. 4, printed p. 67 (Shamela p. 1163)", "«قولهم في النوادر والملح» bölümü (nükteli haberler), cilt 4, matbû s. 67 (Şâmile s. 1163)",
  "بَابُ «قَوْلِهِمْ فِي النَّوَادِرِ وَالْمُلَحِ»، الْجُزْءُ ٤، ص ٦٧ (الشَّامِلَةُ ص ١١٦٣)",
  "the two akhbār of al-Shaybānī, each whole with its attribution, from «الشيباني قال: خرج أبو العباس» to «وأمر بتخلية سبيله.», one chapter each in the book's order",
  "Şeybânî'nin iki haberi, her biri râvisiyle tam, «الشيباني قال: خرج أبو العباس»dan «وأمر بتخلية سبيله.»ye kadar; kitaptaki sırayla her biri bir bölüm",
  "خَبَرَا الشَّيْبَانِيِّ كَامِلَيْنِ بِإِسْنَادِهِمَا، كُلُّ خَبَرٍ فِي فَصْلٍ",
  kept=[("«فَمِنْ أَيِّ قُرَيْشٍ!» بِعَلَامَةِ التَّعَجُّبِ", "«فمن أي قريش!» with the e-text's exclamation mark after a question", "«فمن أي قريش!» soru cümlesinden sonra e-metnin ünlem işaretiyle")],
  hoca=[("«فَأَظْلَمُ وَأَغْشَمُ!» read as two elatives, the khabar of an understood «he» (ʿAbd al-Malik is worse still); the passive «فَأُظْلَمَ وَأُغْشَمَ» («so that I be wronged») is the other possible reading",
          "«فَأَظْلَمُ وَأَغْشَمُ!» iki ism-i tafdîl, takdir edilen «o»nun haberi olarak okundu (Abdülmelik daha da kötü); meçhul «فَأُظْلَمَ وَأُغْشَمَ» («zulme uğrayayım diye») öbür ihtimal"),
         ("«أَبُو الْعَبَّاسِ أَمِيرُ الْمُؤْمِنِينَ» identified as al-Saffāḥ (the setting is al-Anbār, his seat)", "«Ebü'l-Abbas mü'minlerin emîri» Seffâh olarak tanındı (olay onun merkezi Enbâr'da)"),
         ("«بِالْمَدِينَةِ» rendered «at al-Madīna» (Medina), the book's usual sense", "«بِالْمَدِينَةِ» kitabın alışılmış kullanımıyla «Medine'de» diye çevrildi"),
         ("«صَارَ مَعَهُ / صَارَ بِالْقُرْبِ مِنْهُ»: صَارَ taken as kāna's sister with the adverbial as its predicate (complete «came» is also said)", "«صَارَ مَعَهُ / صَارَ بِالْقُرْبِ مِنْهُ»: «sâra» kâne'nin kardeşi, zarf haberi olarak alındı (tam fiil «geldi» de denir)")],
  left_en="the akhbār before and after on the same page (Yūsuf ibn ʿUmar's Bedouin governor, from «الأصمعي قال: ولّى يوسف بن عمر» on)",
  left_tr="aynı sayfada önceki ve sonraki haberler («الأصمعي قال: ولّى يوسف بن عمر» ile başlayan Yûsuf b. Ömer'in bedevî valisi vd.)",
  left_ar="مَا قَبْلَهُمَا وَمَا بَعْدَهُمَا مِنَ الْأَخْبَارِ فِي الصَّفْحَةِ نَفْسِهَا")
if __name__ == "__main__":
    letters_guard(SLUG, CHAPS)
    finish(SLUG, TITLES, CHAPS, NEW_GLOSS, MANIFEST, GLOSS_HERE, V_NEW=V_NEW)
