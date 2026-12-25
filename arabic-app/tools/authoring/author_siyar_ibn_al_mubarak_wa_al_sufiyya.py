"""Author content/samples/siyar-ibn-al-mubarak-wa-al-sufiyya — «الطَّسْتُ وَالْمِنْدِيلُ», on the shelf «الْأَخْبَار وَالتَّرَاجِم» (v371-A, batch 2).

RECEIVED TEXT, VERBATIM: al-Dhahabī, Siyar aʿlām al-nubalāʾ (the Risāla edition as Shamela 10906 carries it), the entry on ʿAbd Allāh ibn
al-Mubārak (no. 112), vol. 8 p. 385: ONE contiguous run — al-Ḥākim's report through ʿUmar ibn Ḥafṣ al-Ṣūfī of Ibn al-Mubārak's journey with the
Ṣūfīs, «قَالَ الحَاكِمُ: أَخْبَرَنِي» … «لِلْغَازِي فِي نَفَقَتِهِ». Imported verbatim in v371-I. The print's vowels are kept — «عَشْرَةَ» with sukūn on
the shīn among them (KEPT and remarked on); the footnote mark «(١)» is dropped.
Run: python3 tools/authoring/author_siyar_ibn_al_mubarak_wa_al_sufiyya.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from imports371_common import *

SLUG = "siyar-ibn-al-mubarak-wa-al-sufiyya"
IM = ("ابْنِ الْمُبَارَكِ", "Ibn al-Mubārak", "İbnü'l-Mübârek")
UH = ("عُمَرَ بْنِ حَفْصٍ", "ʿUmar ibn Ḥafṣ", "Ömer b. Hafs")
SF = ("الصُّوفِيَّةِ", "the Ṣūfīs", "sûfîler")
TS = ("الطَّسْتِ", "the basin", "leğen")
RJ = ("الرَّجُلِ", "the man", "adam")
def SAYER(ar, en, tr): return (" — وَالْقَائِلُ " + ar, " — " + en + " speaking", " — söyleyen " + tr)
def JAALA(ism_ar, ism_en, ism_tr, hidden=True):
    """فَجَعَلَ, the verb of setting about (a sister of kāda)"""
    tail = (("وَاسْمُهُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى " + ism_ar, "its noun the hidden «he» (" + ism_en + ")", "ismi gizli «hüve» (" + ism_tr + ")") if hidden
            else ("وَاسْمُهُ بَعْدَهُ", "its noun follows", "ismi sonra gelir"))
    return tok("فَجَعَلَ", "jaala", "verb", ["afal-al-muqaraba", "kana-wa-akhawatuha"],
        "الْفَاءُ عَاطِفَةٌ، وَجَعَلَ فِعْلٌ مَاضٍ نَاقِصٌ مِنْ أَفْعَالِ الشُّرُوعِ مَبْنِيٌّ عَلَى الْفَتْحِ، " + tail[0] + "، وَخَبَرُهُ الْجُمْلَةُ الْمُضَارِعِيَّةُ بَعْدَهُ.",
        "The fa conjoins; جَعَلَ here is a defective verb of beginning («set about»), built on fatḥa; " + tail[1] + "; its predicate is the present-tense clause after it.",
        "Fâ atıf; «ceale» burada şurû' fiili (nâkıs): «…maya koyuldu», fetha üzere mebnî; " + tail[2] + "; haberi sonraki muzâri cümlesi.",
        segments=[seg("فَ", "fa", "conj"), seg("جَعَلَ", "jaala", "verb")])
KH_JAALA = (" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ خَبَرُ «جَعَلَ»", "; the clause is the predicate of «set about», in the seat of nasb", "; cümle «ceale»nin haberi, mahallen mansûb")
ROLE["ismjaala"] = ("اسْمُ «جَعَلَ»", "The noun (ism) of «set about»", "«Ceale»nin ismi", ["afal-al-muqaraba", "kana-wa-akhawatuha"], "raf")   # (v371-L)
TITLES = [{"ar": "الطَّسْتُ وَالْمِنْدِيلُ", "en": "The basin and the cloth", "tr": "Leğen ve mendil"}]
S1 = [
 SEN(1, "Al-Ḥākim said: Muḥammad ibn Aḥmad ibn ʿUmar told me; Muḥammad ibn al-Mundhir related to us; ʿUmar ibn Saʿīd al-Ṭāʾī related to me; ʿUmar ibn Ḥafṣ al-Ṣūfī related to us at Manbij; he said:",
     "el-Hâkim dedi ki: Bana Muhammed b. Ahmed b. Ömer haber verdi; bize Muhammed b. el-Münzir anlattı; bana Ömer b. Saîd et-Tâî anlattı; bize Ömer b. Hafs es-Sûfî Menbic'de anlattı; dedi ki:",
 [QALA_AFTER(), NOUN("الْحَاكِمُ", "hakim-ruler", "fail", note=(" — لَقَبُ أَبِي عَبْدِ اللهِ النَّيْسَابُورِيِّ", " — the by-name of Abū ʿAbd Allāh al-Naysābūrī", " — Ebû Abdullah en-Nîsâbûrî'nin lakabı"), p=":"),
  AKHBARANI(note=SAYER("الْحَاكِمُ", "al-Ḥākim", "el-Hâkim")),
  NAME("مُحَمَّدُ", "muhammad", "fail", note=NT), BN("raf", ("مُحَمَّدُ", "Muḥammad", "Muhammed")),
  NAME("أَحْمَدَ", "ahmad", "mi", dipt="wazn"), BN("jarr", ("أَحْمَدَ", "Aḥmad", "Ahmed")), NAME("عُمَرَ", "umar", "mi", dipt="adl", p="،"),
  ISNAD_HADDATHANA(), NAME("مُحَمَّدُ", "muhammad", "fail", note=NT), BN("raf", ("مُحَمَّدُ", "Muḥammad", "Muhammed")), NAME("الْمُنْذِرِ", "mundhir-name", "mi", p="،"),
  HADDATHANI(), NAME("عُمَرُ", "umar", "fail", dipt="adl"), BN("raf", ("عُمَرُ", "ʿUmar", "Ömer")), NAME("سَعِيدٍ", "said-name", "mi"),
  NOUN("الطَّائِيُّ", "tai-nisba", "naat", "raf", of=("عُمَرُ", "ʿUmar", "Ömer"), note=(" — نِسْبَةٌ إِلَى طَيِّئٍ", " — a nisba to Ṭayyiʾ", " — Tayy'e nisbet"), p="،"),
  ISNAD_HADDATHANA(), NAME("عُمَرُ", "umar", "fail", dipt="adl"), BN("raf", ("عُمَرُ", "ʿUmar", "Ömer")), NAME("حَفْصٍ", "hafs", "mi"),
  NOUN("الصُّوفِيُّ", "sufi", "naat", "raf", of=("عُمَرُ", "ʿUmar", "Ömer")),
  NAME("بِمَنْبِجَ", "manbij", "majr", pre=("bi",), dipt="ujma",
       note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«حَدَّثَنَا»: حَدَّثَهُمْ بِهَا", " — the phrase hangs on «related to us»: he told them there", " — câr-mecrûr «haddesenâ»ya müteallik: onlara orada anlattı"), p="،"),
  QALA_HID(UH)]),
 SEN(2, "Ibn al-Mubārak left Baghdad making for al-Maṣṣīṣa, and the Ṣūfīs went along with him.",
     "İbnü'l-Mübârek Massîsa'ya gitmek üzere Bağdat'tan çıktı; sûfîler de ona yoldaş oldu.",
 [VERB("خَرَجَ", "kharaja", "m", doer_after=True, cl=(" — وَالْجُمْلَةُ مَقُولُ الْقَوْلِ", "; the clause is what is said", "; cümle mekūlü'l-kavl")),
  NOUN("ابْنُ", "ibn", "fail", mudaf=True), NAME("الْمُبَارَكِ", "mubarak-name", "mi"),
  PREPT("مِنْ", "min", H("بِـ«خَرَجَ»", "«left»", "«harace»ye")), NAME("بَغْدَادَ", "baghdad", "majr", by="مِنْ", dipt="ujma"),
  VERB("يُرِيدُ", "arada", "u", form="form-iv-verbs", g=["hollow-verbs"], hid="هُوَ", ref=IM,
       cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ مِنَ «ابْنُ الْمُبَارَكِ»", "; the clause is a ḥāl of «Ibn al-Mubārak», in the seat of nasb", "; cümle «İbnü'l-Mübârek»ten hâl, mahallen mansûb")),
  NAME("الْمَصِّيصَةَ", "massisa", "maful", p="،"),
  VERB("فَصَحِبَهُ", "sahiba", "m", enc="هُ", encref=IM, doer_after=True, pre=("fa",)), NOUN("الصُّوفِيَّةُ", "sufiyya", "fail", p=".")]),
 SEN(3, "He said to them: You are men with self-respect, who shrink from having money spent on you. Boy! Bring the basin.",
     "Onlara dedi ki: Sizler onurlu kimselersiniz, üzerinize harcanmasından çekinirsiniz. Ey çocuk! Leğeni getir.",
 [QALA_HID(IM, p=None, pre=("fa",)), PRON_J("لَهُمْ", "li", "هُمْ", H("بِـ«قَالَ»", "«said»", "«kâle»ye"), ref=SF, p=":"),
  PART("أَنْتُمْ", "antum", "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ.", "«you», a detached pronoun built on sukūn, the mubtadaʾ in the seat of raf'.",
       "«Entum» munfasıl zamir, sükûn üzere mebnî, mahallen merfû mübtedâ.", ["mubtada-khabar"], pos="pron"),
  PRON_J("لَكُمْ", "li", "كُمْ", H("بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ", "an omitted predicate, put first", "öne alınmış mahzûf habere"), ref=SF),
  NOUN("أَنْفُسٌ", "nafs", "mubtm", note=(" — جَمْعُ نَفْسٍ، أَيْ: عِزَّةُ نَفْسٍ؛ وَالْجُمْلَةُ مِنْهُ وَمِنْ خَبَرِهِ فِي مَحَلِّ رَفْعٍ خَبَرُ «أَنْتُمْ»", " — plural of nafs: «souls», that is, self-respect; this clause is the predicate of «you», in the seat of raf'",
                                          " — nefs'in çoğulu: izzet-i nefis; bu cümle «entum»un haberi, mahallen merfû")),
  VERB("تَحْتَشِمُونَ", "ihtashama", "u5", form="form-viii-verbs",
       cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرٌ ثَانٍ لِـ«أَنْتُمْ»", "; the clause is a second predicate of «you», in the seat of raf'", "; cümle «entum»un ikinci haberi, mahallen merfû")),
  PART("أَنْ", "an-masdariyya", "حَرْفٌ مَصْدَرِيٌّ وَنَصْبٍ — وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ نَصْبٍ بِنَزْعِ الْخَافِضِ: تَحْتَشِمُونَ مِنْ أَنْ يُنْفَقَ.",
       "أَنْ, which makes a maṣdar and puts the verb in nasb — the maṣdar is in nasb with its jarr letter dropped («shrink from …»).",
       "«En» masdar ve nasb harfi — masdar, harf-i cerrin hazfiyle mansûb («…mesinden çekinirsiniz»).", ["an-masdariyya", "hadhf-al-jarr"]),
  tok("يُنْفَقَ", "anfaqa", "verb", ["form-iv-verbs", "al-majhul-fil-kafiya", "naib-al-fail"],
      "فِعْلٌ مُضَارِعٌ مَبْنِيٌّ لِلْمَجْهُولِ مَنْصُوبٌ بِـ«أَنْ» وَعَلَامَةُ نَصْبِهِ الْفَتْحَةُ، وَنَائِبُ الْفَاعِلِ الْجَارُّ وَالْمَجْرُورُ بَعْدَهُ.",
      "A present verb in the passive, in nasb after أَنْ by the fatḥa; its deputy doer is the jarr phrase after it.",
      "Meçhul muzâri, «en» ile fetha ile mansûb; nâib-i fâili sonraki câr-mecrûr."),
  PRON_J("عَلَيْكُمْ", "ala", "كُمْ", H("بِـ«يُنْفَقَ»، وَهُمَا فِي مَحَلِّ رَفْعٍ نَائِبُ فَاعِلٍ", "«be spent», and stands as its deputy doer, in the seat of raf'", "«yünfeka»ya; ikisi nâib-i fâil, mahallen merfû"), ref=SF, p="،"),
  YA(), NOUN("غُلَامُ", "ghulam", "munada", note=(" — نَكِرَةٌ مَقْصُودَةٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ نَصْبٍ", " — an indefinite made definite by the call, built on ḍamma in the seat of nasb", " — nekre-i maksûde, damme üzere mebnî, mahallen mansûb"), p="!"),
  tok("هَاتِ", "hati", "noun", ["ism-fil", "asma-al-afal-wal-aswat-wal-murakkabat"],
      "اسْمُ فِعْلِ أَمْرٍ بِمَعْنَى «أَعْطِ» مَبْنِيٌّ عَلَى الْكَسْرِ، وَفَاعِلُهُ ضَمِيرٌ مُسْتَتِرٌ وُجُوبًا تَقْدِيرُهُ: أَنْتَ — وَالصَّحِيحُ عِنْدَ ابْنِ هِشَامٍ أَنَّهُ فِعْلُ أَمْرٍ لِاتِّصَالِ يَاءِ الْمُخَاطَبَةِ بِهِ (هَاتِي).",
      "A noun-verb of command meaning «give», built on kasra; its doer is the hidden «you», necessarily — Ibn Hishām holds it a true imperative, since the ya of the woman addressed attaches to it (hātī).",
      "«Ver» anlamında emir ism-i fiili, kesre üzere mebnî; fâili vücûben gizli «ente» — İbn Hişâm'a göre muhâtaba yâsı (hâtî) bitiştiği için gerçek emir fiilidir."),
  NOUN("الطَّسْتَ", "tast", "maful", note=(" — مَفْعُولٌ بِهِ لِـ«هَاتِ»", " — the object of «bring»", " — «hâti»nin mef'ûlü"), p=".")]),
 SEN(4, "He threw a cloth over it, then said: Let every man of you put what he has under the cloth.",
     "Üzerine bir mendil attı, sonra dedi ki: Her biriniz yanında ne varsa mendilin altına atsın.",
 [VERB("فَأَلْقَى", "alqa", "ma", form="form-iv-verbs", g=["naqis-verbs"], hid="هُوَ", ref=IM, pre=("fa",)),
  PRON_J("عَلَيْهِ", "ala", "هِ", H("بِـ«أَلْقَى»", "«threw»", "«elkā»ya"), ref=TS),
  NOUN("مِنْدِيلًا", "mindil", "maful", p="،"),
  PART("ثُمَّ", "thumma", "حَرْفُ عَطْفٍ لِلتَّرْتِيبِ وَالتَّرَاخِي مَبْنِيٌّ عَلَى الْفَتْحِ.", "ثُمَّ «then», a conjunction of order with an interval.", "«Sümme» tertip ve terâhî için atıf harfi.", ["atf-nasaq"]),
  QALA_HID(IM),
  VERB("يُلْقِي", "alqa", "uy", form="form-iv-verbs", g=["naqis-verbs"], doer_after=True,
       note=(" — خَبَرٌ لَفْظًا أَمْرٌ مَعْنًى: لِيُلْقِ", " — a statement in form, a command in meaning: «let him put»", " — lafzen haber, mânen emir: «atsın»")),
  NOUN("كُلُّ", "kull", "fail", mudaf=True), NOUN("رَجُلٍ", "rajul", "mi"),
  PRON_J("مِنْكُمْ", "min", "كُمْ", H("بِمَحْذُوفٍ نَعْتٍ لِـ«رَجُلٍ»", "an omitted adjective of «man»", "«racül»ün mahzûf na'tına"), ref=SF),
  NOUN("تَحْتَ", "tahta", "zarf", mudaf=True, note=(" — ظَرْفُ مَكَانٍ مُتَعَلِّقٌ بِـ«يُلْقِي»", " — an adverb of place hanging on «put»", " — «yulkî»ye müteallik mekân zarfı")), NOUN("الْمِنْدِيلِ", "mindil", "mi"),
  PART("مَا", "ma-mawsula", "اسْمٌ مَوْصُولٌ بِمَعْنَى «الَّذِي» مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«يُلْقِي».", "A relative noun «what», built on sukūn, the object of «put», in the seat of nasb.",
       "«Ellezî» anlamında ism-i mevsûl «mâ», sükûn üzere mebnî, «yulkî»nin mef'ûlü, mahallen mansûb.", ["ism-mawsul"], pos="pron"),
  NOUN("مَعَهُ", "maa", "zarf", enc="هُ", ref=("كُلِّ رَجُلٍ", "each man", "her adam"),
       note=(" — ظَرْفٌ مُتَعَلِّقٌ بِمَحْذُوفٍ صِلَةٍ: مَا اسْتَقَرَّ مَعَهُ", " — an adverb hanging on an omitted relative clause: «what is with him»", " — mahzûf sılaya müteallik zarf: «yanında bulunan»"), p=".")]),
 SEN(5, "And a man would put in ten dirhams, and another twenty,",
     "Biri on dirhem atmaya başladı, öteki yirmi;",
 [JAALA("", "", "", hidden=False), NOUN("الرَّجُلُ", "rajul", "ismjaala"),   # (v371-L) the noun after a verb of beginning is its ISM, not a doer (Shudhūr, afʿāl al-muqāraba): the line said «فَاعِلٌ … وَهُوَ اسْمُ جَعَلَ»
  VERB("يُلْقِي", "alqa", "uy", form="form-iv-verbs", g=["naqis-verbs"], hid="هُوَ", ref=RJ, cl=KH_JAALA),
  NOUN("عَشْرَةَ", "ashara", "maful", mudaf=True, g=["asma-al-adad-fil-kafiya"],
       note=(" — كَذَا ضُبِطَتْ فِي الطَّبْعَةِ بِسُكُونِ الشِّينِ فَأُبْقِيَتْ، وَهِيَ لُغَةٌ، وَالْمَشْهُورُ «عَشَرَةَ» بِفَتْحِهَا", " — so the print vowels it, with sukūn on the shīn, and it is kept: a dialect form; the common one is «ʿasharata»",
             " — baskı şîni sükûnla harekeler, öyle bırakıldı: bir lehçe; meşhuru fethalı «aşerate»")),
  NOUN("دَرَاهِمَ", "dirham", "mi", dipt="muntaha", g=["jam-taksir"], note=(" — جَمْعُ دِرْهَمٍ، وَهُوَ تَمْيِيزُ الْعَدَدِ", " — plural of dirham; it specifies the number", " — dirhem'in çoğulu; sayının temyîzi"), p="،"),
  NOUN("وَالرَّجُلُ", "rajul", "atf", "raf", pre=("wa",), of=("الرَّجُلُ", "the man", "er-racül"), note=(" — أَيْ: وَالْآخَرُ", " — that is, «and another»", " — yani «öteki»")),
  VERB("يُلْقِي", "alqa", "uy", form="form-iv-verbs", g=["naqis-verbs"], hid="هُوَ", ref=RJ,
       cl=(" — وَالْجُمْلَةُ مَعْطُوفَةٌ عَلَى خَبَرِ «جَعَلَ»", "; the clause is conjoined to the predicate of «set about»", "; cümle «ceale»nin haberine ma'tûf")),
  NOUN("عِشْرِينَ", "ishrun", "maful", sign="smp", g=["asma-al-adad-fil-kafiya"],
       note=(" — مُلْحَقٌ بِجَمْعِ الْمُذَكَّرِ السَّالِمِ، وَتَمْيِيزُهُ مَحْذُوفٌ: عِشْرِينَ دِرْهَمًا", " — declined like the sound masculine plural; its specifier is left out: «twenty (dirhams)»",
             " — cem-i müzekker sâlime mülhak; temyîzi mahzûf: «yirmi (dirhem)»"), p="،")]),
 SEN(6, "and he spent on them as far as al-Maṣṣīṣa. Then he said: This is frontier country; so let us share out what is left.",
     "Massîsa'ya kadar onlara harcadı. Sonra dedi ki: Burası nefîr (cihad) diyarıdır; kalanı paylaşalım.",
 [VERB("فَأَنْفَقَ", "anfaqa", "m", form="form-iv-verbs", hid="هُوَ", ref=IM, pre=("fa",)),
  PRON_J("عَلَيْهِمْ", "ala", "هِمْ", H("بِـ«أَنْفَقَ»", "«spent»", "«enfaka»ya"), ref=SF),
  PREPT("إِلَى", "ila", H("بِـ«أَنْفَقَ»", "«spent»", "«enfaka»ya")), NAME("الْمَصِّيصَةِ", "massisa", "majr", p="،"),
  PART("ثُمَّ", "thumma", "حَرْفُ عَطْفٍ لِلتَّرْتِيبِ وَالتَّرَاخِي مَبْنِيٌّ عَلَى الْفَتْحِ.", "ثُمَّ «then», a conjunction of order with an interval.", "«Sümme» tertip ve terâhî için atıf harfi.", ["atf-nasaq"]),
  QALA_HID(IM),
  HADHIHI("مُبْتَدَأٌ", "the mubtadaʾ", "mübtedâ"),
  NOUN("بِلَادُ", "bilad", "khabar", mudaf=True), NOUN("نَفِيرٍ", "nafir", "mi", note=(" — أَيْ: أَرْضُ الثُّغُورِ يُنْفَرُ مِنْهَا إِلَى الْغَزْوِ", " — that is, frontier land from which men go out to fight", " — yani gazaya çıkılan serhat toprağı"), p="،"),
  VERB("فَنَقْسِمُ", "qasama", "u", hid="نَحْنُ", ref=("ابْنِ الْمُبَارَكِ وَأَصْحَابِهِ", "Ibn al-Mubārak and his companions", "İbnü'l-Mübârek ve arkadaşları"), pre=("fa",)),
  PART("مَا", "ma-mawsula", "اسْمٌ مَوْصُولٌ بِمَعْنَى «الَّذِي» مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«نَقْسِمُ».", "A relative noun «what», built on sukūn, the object of «share out», in the seat of nasb.",
       "İsm-i mevsûl «mâ», sükûn üzere mebnî, «naksimu»nun mef'ûlü, mahallen mansûb.", ["ism-mawsul"], pos="pron"),
  VERB("بَقِيَ", "baqiya", "m", g=["naqis-verbs"], hid="هُوَ", ref=("مَا", "«what»", "«mâ»"), cl=SILA_, p=".")]),
 SEN(7, "And he set about giving a man twenty dinars, and the man would say: O Abū ʿAbd al-Raḥmān! I gave only twenty dirhams.",
     "Ve her adama yirmi dinar vermeye koyuldu; adam da: Ey Ebû Abdurrahman! Ben yalnızca yirmi dirhem vermiştim, derdi.",
 [JAALA("ابْنِ الْمُبَارَكِ", "Ibn al-Mubārak", "İbnü'l-Mübârek"),
  VERB("يُعْطِي", "ata-give", "uy", form="form-iv-verbs", g=["naqis-verbs"], hid="هُوَ", ref=IM, cl=KH_JAALA),
  NOUN("الرَّجُلَ", "rajul", "maful"),
  NOUN("عِشْرِينَ", "ishrun", "maful2", sign="smp", g=["asma-al-adad-fil-kafiya"], note=(" — مُلْحَقٌ بِجَمْعِ الْمُذَكَّرِ السَّالِمِ", " — declined like the sound masculine plural", " — cem-i müzekker sâlime mülhak")),
  NOUN("دِينَارًا", "dinar", "tamyiz", p="،"),
  VERB("فَيَقُولُ", "qala", "u", g=["hollow-verbs"], hid="هُوَ", ref=RJ, pre=("fa",), cl=QALA_W, p=":"),
  YA(), NOUN("أَبَا", "ab", "munada", sign="5", mudaf=True), NOUN("عَبْدِ", "abd", "mi", mudaf=True), NAME("الرَّحْمٰنِ", "rahman", "mi", p="!"),
  PART("إِنَّمَا", "innama", "كَافَّةٌ وَمَكْفُوفَةٌ لِلْحَصْرِ: إِنَّ وَمَا الْكَافَّةُ، لَا عَمَلَ لَهَا.", "إِنَّمَا «only», inna with the mā that stops its work: a particle of restriction governing nothing.",
       "«İnnemâ» hasr edatı: «inne» ve onu amelden alıkoyan «mâ»; amel etmez.", ["innama-kaffa"]),
  VERB("أَعْطَيْتُ", "ata-give", "mtu", form="form-iv-verbs", g=["naqis-verbs"], note=(" — وَمَفْعُولُهُ الْأَوَّلُ مَحْذُوفٌ: أَعْطَيْتُكَ", " — its first object left out: «(gave you)»", " — birinci mef'ûlü mahzûf: «sana verdim»")),
  NOUN("عِشْرِينَ", "ishrun", "maful2", sign="smp", g=["asma-al-adad-fil-kafiya"], note=(" — مُلْحَقٌ بِجَمْعِ الْمُذَكَّرِ السَّالِمِ", " — declined like the sound masculine plural", " — cem-i müzekker sâlime mülhak")),
  NOUN("دِرْهَمًا", "dirham", "tamyiz", p=".")]),
 SEN(8, "And he would say: And what do you find strange in God's blessing the man who goes out to fight, in what he spends?",
     "O da derdi ki: Allah'ın gazinin harcamasına bereket vermesini neden yadırgıyorsun?",
 [VERB("فَيَقُولُ", "qala", "u", g=["hollow-verbs"], hid="هُوَ", ref=IM, pre=("fa",), cl=QALA_W, p=":"),
  PART("وَمَا", "ma-istifham", "الْوَاوُ اسْتِئْنَافِيَّةٌ، وَمَا اسْمُ اسْتِفْهَامٍ إِنْكَارِيٌّ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ مُقَدَّمٌ لِـ«تُنْكِرُ».",
       "The waw resumes; مَا «what?», a question noun asking in reproach, built on sukūn, the fronted object of «find strange», in the seat of nasb.",
       "Vâv isti'nâf; «mâ» inkârî soru ismi, sükûn üzere mebnî, «tunkiru»nun öne alınmış mef'ûlü, mahallen mansûb.", ["al-istifham", "khuruj-al-istifham"], pre=("wa",), pos="pron"),
  VERB("تُنْكِرُ", "ankara", "u", form="form-iv-verbs", hid="أَنْتَ", ref=RJ),
  PART("أَنْ", "an-masdariyya", "حَرْفٌ مَصْدَرِيٌّ وَنَصْبٍ — وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ نَصْبٍ بَدَلٌ مِنْ «مَا».", "أَنْ, which makes a maṣdar and puts the verb in nasb — the maṣdar is a badal of «what», in the seat of nasb.",
       "«En» masdar ve nasb harfi — masdar «mâ»dan bedel, mahallen mansûb.", ["an-masdariyya", "badal"]),
  VERB("يُبَارِكَ", "baraka-bless", "us", form="form-iii-verbs", doer_after=True), ALLAH_FAIL(),
  NOUN("لِلْغَازِي", "ghazi", "majr", pre=("li",), sign="manq", note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«يُبَارِكَ»", " — the phrase hangs on «bless»", " — câr-mecrûr «yubârike»ye müteallik")),
  PREPT("فِي", "fi", H("بِـ«يُبَارِكَ»", "«bless»", "«yubârike»ye")), NOUN("نَفَقَتِهِ", "nafaqa", "majr", enc="هِ", ref=("الْغَازِي", "the fighter", "gazi"), p=".")]),
]
CHAPS = [S1]
NEW_GLOSS = {
 "sufi": NN("صُوفِيّ", "ص و ف", "a Ṣūfī (as a by-name: al-Ṣūfī)", "sûfî (lakap olarak: es-Sûfî)", level=5),
 "manbij": NP("مَنْبِج", "Manbij — a town of northern Syria, near the Euphrates", "Menbic — Fırat yakınında, kuzey Suriye'de bir şehir", level=5),
 "massisa": NP("الْمَصِّيصَة", "al-Maṣṣīṣa — a frontier town (thaghr) on the Jayḥān, in Cilicia (Mopsuestia)", "Massîsa — Ceyhan üzerinde bir serhat şehri (Misis)", level=5),
 "tast": NN("طَسْت", "ط س ت", "a basin, a large bowl (a Persian loan)", "leğen, büyük tas (Farsçadan)", level=5),
 "mindil": NN("مِنْدِيل", "ن د ل", "a cloth, a kerchief", "mendil, örtü", level=5),
}
GLOSS_HERE = {"nafir": ("the call to arms; the body of men who go out to fight", "sefer çağrısı, nefîr; savaşa çıkan topluluk"),   # (v371-J) the key's first holder's gloss (siyar-ibn-al-mubarak), as this package was built; a later holder's own gloss no longer wins the tie
              "hakim-ruler": ("al-Ḥākim — here the by-name of Abū ʿAbd Allāh al-Naysābūrī (d. 405 AH), the ḥadīth master", "el-Hâkim — burada hadis hâfızı Ebû Abdullah en-Nîsâbûrî'nin (ö. 405) lakabı"),
              "muhammad": ("Muḥammad — here Muḥammad ibn Aḥmad ibn ʿUmar and Muḥammad ibn al-Mundhir", "Muhammed — burada Muhammed b. Ahmed b. Ömer ve Muhammed b. el-Münzir"),
              "ahmad": ("Aḥmad — here the father of Muḥammad ibn Aḥmad", "Ahmed — burada Muhammed b. Ahmed'in babası"),
              "umar": ("ʿUmar — a diptote name; here three men of the isnād", "Ömer — gayr-i munsarif ad; burada isnaddaki üç kişi"),
              "said-name": ("Saʿīd — here the father of ʿUmar ibn Saʿīd al-Ṭāʾī", "Saîd — burada Ömer b. Saîd et-Tâî'nin babası"),
              "hafs": ("Ḥafṣ — here the father of ʿUmar ibn Ḥafṣ al-Ṣūfī", "Hafs — burada Ömer b. Hafs es-Sûfî'nin babası"),
              "rahman": ("al-Raḥmān — «the All-Merciful»; here in the kunya «Abū ʿAbd al-Raḥmān» (Ibn al-Mubārak)", "er-Rahmân — burada «Ebû Abdurrahman» künyesinde (İbnü'l-Mübârek)"),
              "nafs": ("soul, self; here (plural) self-respect", "nefis; burada (çoğul) izzet-i nefis"),
              "jaala": ("to make, to set; with a present verb after it, to set about doing", "yapmak, koymak; ardından muzâri gelince bir işe koyulmak")}
_bad, OURS = siyar_layers(SLUG, CHAPS)
assert not _bad, ("a printed vowel changed", _bad)
WDIFF = witness_diff(SLUG)
HOCA = [("«عَشْرَةَ دَرَاهِمَ» — the print's sukūn on the shīn; KEPT as printed (a dialect form; the common one is عَشَرَة)", "«aşrate derâhime» — baskıdaki şîn sükûnu; baskıdaki gibi bırakıldı (lehçe; meşhuru aşerate)"),
        ("«تَحْتَشِمُونَ» taken as a second predicate of «أَنْتُمْ»; a fresh clause is also possible", "«tahteşimûne» «entum»un ikinci haberi alındı; yeni cümle de olabilir"),
        ("«هَاتِ» analysed on the shelf's key as a noun-verb of command; Ibn Hishām holds it an imperative", "«hâti» rafın anahtarına göre emir ism-i fiili tahlil edildi; İbn Hişâm emir fiili sayar"),
        ("«فَأَلْقَى عَلَيْهِ مِنْدِيلًا» — the doer taken as Ibn al-Mubārak (the servant is the other reading)", "«fe-elkā aleyhi mendîlen» — fâil İbnü'l-Mübârek alındı (hizmetçi de olabilir)"),
        ("«وَمَا تُنْكِرُ أَنْ يُبَارِكَ» — مَا taken as a question in reproach with the maṣdar its badal; مَا as negation («you do not deny …») is the other reading", "«ve mâ tunkiru en yubârike» — «mâ» inkârî soru, masdar ondan bedel alındı; olumsuzluk «mâ»sı («inkâr etmezsin») da olabilir"),
        ("the witness has «إنما أعطيت درهمًا» without «عِشْرِينَ»; the Risāla's «عِشْرِينَ دِرْهَمًا» is kept and the difference left for the scholar", "şâhit baskıda «إنما أعطيت درهمًا» «ışrîne»siz; Risâle'nin «ışrîne dirhemen»i korundu, fark hocaya bırakıldı")]
MANIFEST = manifest_siyar(SLUG, 4, {"ar": "الطَّسْتُ وَالْمِنْدِيلُ", "en": "The Basin and the Cloth", "tr": "Leğen ve Mendil"},
  {"ar": "ابْنُ الْمُبَارَكِ وَالصُّوفِيَّةُ", "en": "Ibn al-Mubārak and the Ṣūfīs", "tr": "İbnü'l-Mübârek ve sûfîler"},
  "the entry on ʿAbd Allāh ibn al-Mubārak (no. 112)", "Abdullah b. el-Mübârek maddesi (no. 112)", "تَرْجَمَةُ عَبْدِ اللهِ بْنِ الْمُبَارَكِ (رَقْمُ ١١٢)", 8, "385", "vol. 7, p. 368",
  "from «قَالَ الحَاكِمُ: أَخْبَرَنِي» to «لِلْغَازِي فِي نَفَقَتِهِ» — al-Ḥākim's report of Ibn al-Mubārak's journey with the Ṣūfīs",
  "«قَالَ الحَاكِمُ: أَخْبَرَنِي»den «لِلْغَازِي فِي نَفَقَتِهِ»ye kadar — el-Hâkim'in, İbnü'l-Mübârek'in sûfîlerle yolculuğuna dair rivayeti",
  "مِنْ «قَالَ الْحَاكِمُ: أَخْبَرَنِي» إِلَى «لِلْغَازِي فِي نَفَقَتِهِ»", OURS, WDIFF, hoca=HOCA,
  kept=[("«عَشْرَةَ» بِسُكُونِ الشِّينِ", "«عَشْرَةَ» with sukūn on the shīn — the print's own vowel, remarked on in the iʿrāb", "«عَشْرَةَ» şîn sükûnuyla — baskının harekesi, i'râbda not edildi")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW_GLOSS, MANIFEST, GLOSS_HERE)
