"""Author content/samples/suwar-bal-uqimu-maak — «بَلْ أُقِيمُ مَعَكَ» (v365-S1, tag stories365a), Level 3 (measured by the v358 index; see the
manifest and CLAUDE.md «v365-S1»).

RECEIVED TEXT: ʿAbd al-Raḥmān Raʾfat al-Bāshā, «صور من حياة الصحابة» (Shamela 30089), vol. 1, the chapter «زيد بن حارثة», printed
pp. 213–214 (Shamela pp. 208–209): two consecutive whole sections of the book, «وَفِي مَوْسِمٍ مِنْ مَوَاسِمِ الْحَجِّ …» to «… يُفَارِقُهُ أَبَدًا.»
(213 words), in three chapters: the first section; the second up to the father's «لَقَدْ أَنْصَفْتَ …»; the choice. The e-text is fully
vowelled; its vowels are kept (the guard compares every word) except ONE vowel of ours, declared in OURS («فِلْذَةَ»). The print's round
brackets around the Prophet's words are kept (quoteBefore / quoteAfter «(» «)»). Run: python3 tools/authoring/author_suwar_bal_uqimu_maak.py
"""
import pathlib, sys, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stories365_common import *
from tabaqat_common import NT

SLUG = "suwar-bal-uqimu-maak"
ZYD = ("زَيْدٍ", "Zayd", "Zeyd"); HRT = ("حَارِثَةَ", "Ḥāritha", "Hârise"); MHD = ("مُحَمَّدٍ", "Muḥammad", "Muhammed")
NAFAR = ("النَّفَرِ مِنْ قَوْمِ زَيْدٍ", "the band of Zayd's people", "Zeyd'in kavminden olan grup"); TWO = ("حَارِثَةَ وَكَعْبٍ", "Ḥāritha and Kaʿb", "Hârise ile Ka'b")
ME = ("زَيْدٍ الْمُتَكَلِّمِ", "Zayd, the speaker", "konuşan Zeyd"); MEP = ("مُحَمَّدٍ الْمُتَكَلِّمِ", "Muḥammad, the speaker", "konuşan Muhammed")
SON = ("ابْنِهِمَا", "their son", "oğulları")
def H_(ar, en, tr): return ("بِـ«" + ar + "»", "«" + en + "»", "«" + tr + "»ya")
SILA = (" — وَالْجُمْلَةُ صِلَةُ الْمَوْصُولِ لَا مَحَلَّ لَهَا", "; the clause is the relative's ṣila, with no seat", "; cümle sıla, mahalli yok")
SHART = (" — فِي مَحَلِّ جَزْمٍ فِعْلُ الشَّرْطِ", "; the verb of the condition, in the seat of jazm", "; şart fiili, mahallen meczûm")
JAWAB = (" — فِي مَحَلِّ جَزْمٍ جَوَابُ الشَّرْطِ", "; the answer of the condition, in the seat of jazm", "; şartın cevabı, mahallen meczûm")
LAMMA_J = (" — وَالْجُمْلَةُ جَوَابُ «لَمَّا» لَا مَحَلَّ لَهَا", "; the clause answers لَمَّا and has no seat", "; cümle «lemmâ»nın cevabı, mahalli yok")
VK.update({
 "u5a": ("فِعْلٌ مُضَارِعٌ مَرْفُوعٌ وَعَلَامَةُ رَفْعِهِ ثُبُوتُ النُّونِ لِأَنَّهُ مِنَ الْأَفْعَالِ الْخَمْسَةِ، وَأَلِفُ الِاثْنَيْنِ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ فَاعِلٌ",
         "A present verb in raf' by the nūn that stays (one of the five verbs); the alif of the two is its doer, in the seat of raf'",
         "Nûnun sübûtuyla merfû muzâri (ef'âl-i hamse); tesniye elifi fâildir, mahallen merfû"),
})
def Q(toks, a=None, b=None):
    """the print's round brackets around the Prophet's words: «(» before the first token, «)» (with what follows it) after the last"""
    if a is not None: toks[a]["quoteBefore"] = "("
    if b is not None: toks[b]["quoteAfter"] = ")."
    return toks
def LAMMA(pre=()):
    return PART(("فَ" if pre == ("fa",) else "وَ" if pre == ("wa",) else "") + "لَمَّا", "lamma",
                "حَرْفُ وُجُودٍ لِوُجُودٍ مَبْنِيٌّ عَلَى السُّكُونِ (وَهُوَ عِنْدَ قَوْمٍ ظَرْفٌ بِمَعْنَى «حِينَ»)، يَقْتَضِي جُمْلَتَيْنِ.",
                "لَمَّا «when», the particle of one thing on another's coming to be (an adverb «at the time» for some); it takes two clauses.",
                "«Lemmâ» vücûd li-vücûd harfi (bazılarına göre «hîne» anlamında zarf); iki cümle ister.", ["al-kinayat-wal-zuruf-al-mabniyya"], pre=pre)
def MAA(full, enc, hang, p=None):
    """مَعَهُ / مَعَكَ / مَعَهُمَا / مَعِي — the ẓarf مَعَ with its pronoun"""
    nm = {"ي": ("الْيَاءُ", "me"), "كَ": ("الْكَافُ", "you"), "هُ": ("الْهَاءُ", "him"), "هُمَا": ("هُمَا", "the two")}[enc]
    return PART(full, "maa", "ظَرْفُ مَكَانٍ مَنْصُوبٌ مُتَعَلِّقٌ " + hang[0] + "، مُضَافٌ، وَ" + nm[0] + " ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ.",
                "مَعَ «with», an adverb of place in nasb, hanging on " + hang[1] + ", annexed to the pronoun («" + nm[1] + "»).",
                "«Mea» mekân zarfı, mansûb, " + hang[2] + " müteallik, muzâf; zamir muzâfun ileyh.", ["maful-fih", "al-bariz-al-muttasil"], enc=enc, pos="noun", p=p)
def QALA2(full, pre=(), p=":"):
    """قَالَا / فَقَالَا (and the print's «فَقَالا»): the alif of the two is the doer; what follows is the maqūl"""
    return VERB(full, "qala", "mA", g=["hollow-verbs"], pre=pre, note=("، يَعُودُ عَلَى حَارِثَةَ وَكَعْبٍ", " (Ḥāritha and Kaʿb)", " (Hârise ile Ka'b)"), cl=QALA_W, p=p)
def BIMA(hang, aid, full="بِمَا", p=None):
    return X(full, "bi", "prep", ["huruf-jarr", "ism-mawsul"],
             "الْبَاءُ حَرْفُ جَرٍّ، وَمَا اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ " + hang[0] + "، وَالْعَائِدُ مَحْذُوفٌ (أَيْ: " + aid + ").",
             "The ba «with/of» and the relative مَا «what», in the seat of jarr; the phrase hangs on " + hang[1] + "; the returning pronoun is left unsaid.",
             "Bâ cer harfi ve ism-i mevsûl «mâ», mahallen mecrûr; câr-mecrûr " + hang[2] + " müteallik; âid zamir mahzûf.", p=p, pre=("bi",), s="ma-mawsula", spos="pron")
def MA_HIJ(full, pre_ar, pre_en, pre_tr, g0):
    return X(full, "ma-hijaziyya", "part", g0 + ["ma-la-mushabbaha"],
             pre_ar + "وَمَا حَرْفُ نَفْيٍ يَعْمَلُ عَمَلَ «لَيْسَ» (الْحِجَازِيَّةُ) مَبْنِيٌّ عَلَى السُّكُونِ.",
             pre_en + "مَا that negates and works like لَيْسَ (the Ḥijāzī مَا).", pre_tr + "«mâ» nefy harfi, «leyse» gibi amel eder (Hicâzî «mâ»).", pre=("fa" if full.startswith("فَ") else "wa",))
def ANA_ISM(p=None):
    return PART("أَنَا", "ana", "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ اسْمُ «مَا».", "«I», a detached pronoun, built, in the seat of raf' as the noun of مَا.",
                "«Ene» munfasıl zamir, mahallen merfû, «mâ»nın ismi.", ["ma-la-mushabbaha", "al-mabni-wal-mudmar"], pos="pron", p=p)
def BILLADHI():   # (v365 merge, 2026-11-30) the house style for a BUILT word after the extra bāʾ (Marāḥ s2/s3 «و«ما» اسم موصول مبني على السكون في محل نصب خبر «ليس»»): its place only — «في محل جر لفظا» named a lafẓī case a built word does not have
    return X("بِالَّذِي", "bi", "prep", ["huruf-jarr", "ism-mawsul", "ma-la-mushabbaha"],
             "الْبَاءُ حَرْفُ جَرٍّ زَائِدٌ لِتَوْكِيدِ النَّفْيِ، وَالَّذِي اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ خَبَرُ «مَا».",
             "The ba is extra, strengthening the denial; الَّذِي «the one who», a relative noun, built (the extra ba leaves a built word as it is), in the seat of nasb as the predicate of مَا.",
             "Bâ nefyi pekiştiren zâid cer harfi; «ellezî» ism-i mevsûl, mebnî, mahallen mansûb, «mâ»nın haberi.", pre=("bi",), s="alladhi", spos="pron")
def FA_IN(full):
    pre = ("الْفَاءُ اسْتِئْنَافِيَّةٌ، وَ", "The fa resumes; ", "Fâ isti'nâf içindir; ") if full.startswith("فَ") else ("الْوَاوُ عَاطِفَةٌ، وَ", "The waw conjoins; ", "Vâv atıf; ")
    return X(full, "in-shartiyya", "part", ["in-shartiyya"],
             pre[0] + "إِنْ حَرْفُ شَرْطٍ جَازِمٌ مَبْنِيٌّ عَلَى السُّكُونِ، وَحُرِّكَ بِالْكَسْرِ لِالْتِقَاءِ السَّاكِنَيْنِ.",
             pre[1] + "إِنْ «if», the particle of condition that puts two verbs in jazm, voweled with kasra before the following sukūn.",
             pre[2] + "«in» şart harfi, iki fiili cezmeder; iki sâkin karşılaştığı için kesreli.", pre=("fa" if full.startswith("فَ") else "wa",))
def IN_(full="إِنْ", pre=()):
    if pre:
        return X(full, "in-shartiyya", "part", ["in-shartiyya", "atf-nasaq"], "الْوَاوُ عَاطِفَةٌ، وَإِنْ حَرْفُ شَرْطٍ جَازِمٌ مَبْنِيٌّ عَلَى السُّكُونِ.",
                 "The waw conjoins; إِنْ «if», the particle of condition that puts two verbs in jazm.", "Vâv atıf; «in» şart harfi, iki fiili cezmeder.", pre=pre)
    return PART(full, "in-shartiyya", "حَرْفُ شَرْطٍ جَازِمٌ مَبْنِيٌّ عَلَى السُّكُونِ.", "إِنْ «if», the particle of condition that puts two verbs in jazm.", "«In» şart harfi, iki fiili cezmeder.", ["in-shartiyya"])
DIPT_WHY["alam-muntaha"] = ("لِلْعَلَمِيَّةِ وَشَبَهِ الْعُجْمَةِ: عَلَمٌ عَلَى زِنَةِ مُنْتَهَى الْجُمُوعِ، وَهُوَ مِثَالُ ابْنِ عَقِيلٍ «كَشَرَاحِيلَ»",
                             "a proper name on the furthest plural pattern (proper name and likeness to the foreign) — Ibn ʿAqīl's own example is «شراحيل»",
                             "alemiyet ve ucmete benzerlik: müntehe'l-cumû' veznindeki alem — İbn Akîl'in kendi misali «şerâhîl»dir")
SHI = (" — فِي مَحَلِّ جَزْمٍ فِعْلُ الشَّرْطِ، وَمَفْعُولُهُ مَحْذُوفٌ (أَيْ: إِنْ شِئْتَ ذَلِكَ)", "; the verb of the condition, in the seat of jazm; its object is left unsaid («if you wish (it)»)",
       "; şart fiili, mahallen meczûm; mef'ûlü mahzûf («dilersen (bunu)»)")

TITLES = [{"ar": "إِذَا هُمْ بِزَيْدٍ وَجْهًا لِوَجْهٍ", "en": "There they were, face to face with Zayd", "tr": "Bir de baktılar ki Zeyd'le yüz yüzeler"},
          {"ar": "فَخَيِّرُوهُ بَيْنِي وَبَيْنَكُمْ", "en": "Give him the choice between me and you", "tr": "Onu benimle sizin aranızda serbest bırakın"},
          {"ar": "بَلْ أُقِيمُ مَعَكَ", "en": "Rather, I will stay with you", "tr": "Bilakis, senin yanında kalırım"}]
S1 = [
 SEN(1, "In one of the seasons of the pilgrimage, a band of Zayd's people made for the Sacred House,", "Hac mevsimlerinden birinde Zeyd'in kavminden bir grup Beytü'l-Harâm'a yöneldi;",
 [PREPT("وَفِي", "fi", H_("قَصَدَ", "made for", "kasade"), pre=("wa-isti",)), NOUN("مَوْسِمٍ", "mawsim", "majr", by="فِي"),
  PREPT("مِنْ", "min", ("بِمَحْذُوفٍ نَعْتٍ لِـ«مَوْسِمٍ»", "an omitted adjective of «a season»", "«mevsimin»in mahzûf sıfatına"), ("، لِلتَّبْعِيضِ", " of part", " (teb'îz)")),
  NOUN("مَوَاسِمِ", "mawsim", "majr", mudaf=True, by="مِنْ", note=(" — جَمْعُ مَوْسِمٍ، مَمْنُوعٌ مِنَ الصَّرْفِ عَلَى صِيغَةِ مُنْتَهَى الْجُمُوعِ، وَجُرَّ بِالْكَسْرَةِ لِإِضَافَتِهِ", " — plural of «season», a furthest-pattern plural, takes kasra here because annexed", " — «mevsim»in çoğulu, müntehe'l-cumû'; muzâf olduğu için kesreli")),
  NOUN("الْحَجِّ", "hajj", "mi"),
  VERB("قَصَدَ", "qasada", "m", doer_after=True), NOUN("الْبَيْتَ", "bayt", "maful", note=(" — وَالْمُرَادُ الْكَعْبَةُ", " — the Kaʿba", " — Kâbe kastedilir")),
  NOUN("الْحَرَامَ", "haram", "naat", "nasb", of=("الْبَيْتَ", "the House", "Beyt")),
  NOUN("نَفَرٌ", "nafar-group", "fail", note=(" — وَأُخِّرَ عَنِ الْمَفْعُولِ", " — placed after the object", " — mef'ûlden sonra gelmiş")),
  PREPT("مِنْ", "min", ("بِمَحْذُوفٍ نَعْتٍ لِـ«نَفَرٌ»", "an omitted adjective of «a band»", "«neferun»un mahzûf sıfatına")), NOUN("قَوْمِ", "qawm", "majr", mudaf=True, by="مِنْ"),
  NAME("زَيْدٍ", "zayd-ibn-haritha", "mi", p="،")]),
 SEN(2, "and while they were going round the Ancient House, there they were, face to face with Zayd;", "Beyt-i Atîk'i tavaf ederlerken bir de baktılar ki Zeyd'le yüz yüzeler;",
 [tok("وَفِيمَا", "fi", "prep", ["huruf-jarr", "anwa-ma", "atf-nasaq"],
      "الْوَاوُ عَاطِفَةٌ، وَفِي حَرْفُ جَرٍّ، وَمَا حَرْفٌ مَصْدَرِيٌّ، وَالْمَصْدَرُ الْمُؤَوَّلُ مِنْ «مَا» وَمَا بَعْدَهَا فِي مَحَلِّ جَرٍّ بِـ«فِي» (أَيْ: فِي أَثْنَاءِ طَوَافِهِمْ)، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِمَا فِي «إِذَا» مِنْ مَعْنَى الْمُفَاجَأَةِ.",
      "The waw conjoins; فِي «in» with the masdar-making مَا: «in (the time of) their going round» — the phrase hangs on the sense of surprise in إِذَا.",
      "Vâv atıf; «fî» cer harfi, «mâ» masdariyye: «tavafları sırasında» — câr-mecrûr «izâ»daki ansızınlık anlamına müteallik.",
      segments=[seg("وَ", "wa", "conj"), seg("فِي", "fi", "prep"), seg("مَا", "ma-masdariyya", "part")]),
  X("كَانُوا", "kana", "verb", ["kana-wa-akhawatuha", "hollow-verbs"],
    "فِعْلٌ مَاضٍ نَاقِصٌ مَبْنِيٌّ عَلَى الضَّمِّ لِاتِّصَالِهِ بِوَاوِ الْجَمَاعَةِ، وَالْوَاوُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ اسْمُ «كَانَ»، يَعُودُ عَلَى النَّفَرِ — وَالْجُمْلَةُ صِلَةُ «مَا» الْمَصْدَرِيَّةِ لَا مَحَلَّ لَهَا.",
    "A defective past verb built on ḍamma because the waw of the group is attached; the waw («they», the band) is the noun of kāna — the clause is the ṣila of the masdar-making مَا.",
    "Nâkıs mâzî, cemaat vâvı bitiştiği için damme üzere mebnî; vâv (onlar, grup) «kâne»nin ismi — cümle masdariyye «mâ»nın sılası."),
  VERB("يَطُوفُونَ", "tafa", "u5", g=["hollow-verbs", "afal-khamsa"], cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ خَبَرُ «كَانَ»", "; the clause is the predicate of kāna, in the seat of nasb", "; cümle «kâne»nin haberi, mahallen mansûb")),
  NOUN("بِالْبَيْتِ", "bayt", "majr", pre=("bi",), note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«يَطُوفُونَ»", " — the phrase hangs on «going round»", " — câr-mecrûr «yetûfûne»ye müteallik")),
  NOUN("الْعَتِيقِ", "atiq-noble", "naat", "jarr", of=("الْبَيْتِ", "the House", "Beyt"), p="،"),
  PART("إِذَا", "idha", "حَرْفُ مُفَاجَأَةٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا مَحَلَّ لَهُ (وَهُوَ ظَرْفٌ عِنْدَ قَوْمٍ) — وَلَا تَلِيهِ إِلَّا الْجُمْلَةُ الِاسْمِيَّةُ.",
       "إِذَا of surprise («and there…») — a particle with no seat (an adverb for some); only a nominal clause follows it.", "«İzâ» mufâcee (ansızınlık) içindir — mahalli olmayan harf (bazılarına göre zarf); ardından yalnız isim cümlesi gelir.",
       ["al-kinayat-wal-zuruf-al-mabniyya"]),
  PART("هُمْ", "hum", "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ، يَعُودُ عَلَى النَّفَرِ.", "«They» (the band), a detached pronoun, built, in the seat of raf' as the mubtadaʾ.",
       "«Hüm» (grup) munfasıl zamir, mahallen merfû mübtedâ.", ["mubtada-khabar", "al-mabni-wal-mudmar"], pos="pron"),
  NAME("بِزَيْدٍ", "zayd-ibn-haritha", "majr", pre=("bi",), note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِمَحْذُوفٍ خَبَرٍ لِـ«هُمْ»", " — the phrase hangs on an omitted khabar of «they»", " — câr-mecrûr «hüm»ün mahzûf haberine müteallik")),
  NOUN("وَجْهًا", "wajh", "hal", note=(" — مِنَ الضَّمِيرِ الْمُسْتَتِرِ فِي الْخَبَرِ الْمَحْذُوفِ؛ وَهُوَ جَامِدٌ مُؤَوَّلٌ بِمُشْتَقٍّ (أَيْ: مُتَقَابِلِينَ)، كَقَوْلِهِمْ: كَلَّمْتُهُ فَاهُ إِلَى فِيَّ",
       " — of the pronoun hidden in the omitted khabar; a noun that is not derived, taken as one («facing each other»), as in «I spoke to him, his mouth to my mouth»",
       " — mahzûf haberdeki gizli zamirden; câmid, müştak te'vîliyle («karşı karşıya»), «kellemtuhû fâhu ilâ fiyye» gibi")),
  NOUN("لِوَجْهٍ", "wajh", "majr", pre=("li",), note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِمَحْذُوفٍ نَعْتٍ لِـ«وَجْهًا» (أَيْ: مُقَابِلًا لِوَجْهٍ)", " — the phrase hangs on an omitted adjective of «face» («facing a face»)", " — câr-mecrûr «vechen»in mahzûf sıfatına müteallik («bir yüze karşı»)"), p="،")]),
 SEN(3, "they knew him and he knew them, they asked him and he asked them;", "onlar onu tanıdı, o da onları tanıdı; onlar ona sordu, o da onlara sordu;",
 [VERB("فَعَرَفُوهُ", "arafa", "mw", pre=("fa",), enc="هُ", encref=ZYD), VERB("وَعَرَفَهُمْ", "arafa", "m", pre=("wa",), enc="هُمْ", encref=NAFAR, hid="هُوَ", ref=ZYD),
  VERB("وَسَأَلُوهُ", "saala", "mw", pre=("wa",), enc="هُ", encref=ZYD, g=["mahmuz-verbs"]),
  VERB("وَسَأَلَهُمْ", "saala", "m", pre=("wa",), enc="هُمْ", encref=NAFAR, hid="هُوَ", ref=ZYD, g=["mahmuz-verbs"], p="،")]),
 SEN(4, "and when they had finished their rites and gone back to their homes, they told Ḥāritha what they had seen and related to him what they had heard.",
     "menâsiklerini bitirip yurtlarına dönünce gördüklerini Hârise'ye haber verdiler, duyduklarını ona anlattılar.",
 [LAMMA(("wa",)), VERB("قَضَوْا", "qada-verb", "mwa", g=["naqis-verbs"]),
  NOUN("مَنَاسِكَهُمْ", "mansik", "maful", enc="هُمْ", ref=NAFAR, note=(" — جَمْعُ مَنْسَكٍ، وَلَمْ يُنَوَّنْ لِإِضَافَتِهِ", " — plural of «rite»", " — «mensek»in çoğulu")),
  VERB("وَعَادُوا", "ada-return", "mw", pre=("wa",), g=["hollow-verbs"]), PREPT("إِلَى", "ila", H_("عَادُوا", "went back", "âdû")),
  NOUN("دِيَارِهِمْ", "dar", "majr", enc="هِمْ", ref=NAFAR, by="إِلَى", note=(" — جَمْعُ دَارٍ", " — plural of «abode»", " — «dâr»ın çoğulu")),
  VERB("أَخْبَرُوا", "akhbara", "mw", form="form-iv-verbs", cl=LAMMA_J), NAME("حَارِثَةَ", "haritha-ibn-shurahil", "maful", dipt="tanith", note=(" — أَبَا زَيْدٍ", " — Zayd's father", " — Zeyd'in babası")),
  BIMA(H_("أَخْبَرُوا", "told", "ahberû"), "رَأَوْهُ"), VERB("رَأَوْا", "raa", "mwa", g=["mahmuz-verbs", "naqis-verbs"], cl=SILA),
  VERB("وَحَدَّثُوهُ", "haddatha", "mw", form="form-ii-verbs", pre=("wa",), enc="هُ", encref=HRT),
  BIMA(H_("حَدَّثُوا", "related", "haddesû"), "سَمِعُوهُ"), VERB("سَمِعُوا", "samia", "mw", cl=SILA, p=".")]),
]
S2 = [
 SEN(5, "How quickly Ḥāritha made ready his riding-camel, and took of wealth enough to ransom the piece of his liver and the coolness of his eye,",
     "Hârise ne çabuk binek devesini hazırladı ve ciğerparesini, gözünün nurunu kurtaracak kadar mal yüklendi;",
 [PART("فَمَا", "ma-taajjub", "الْفَاءُ اسْتِئْنَافِيَّةٌ، وَمَا التَّعَجُّبِيَّةُ نَكِرَةٌ تَامَّةٌ بِمَعْنَى «شَيْءٌ» مَبْنِيَّةٌ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ.",
       "The fa resumes; the مَا of wonder («how …!»), an indefinite noun meaning «something», built, in the seat of raf' as the mubtadaʾ.",
       "Fâ isti'nâf içindir; taaccüb «mâ»sı, «bir şey» anlamında nekre, mebnî, mahallen merfû mübtedâ.", ["mubtada-khabar", "anwa-ma", "fil-al-taajjub-fil-kafiya"], pre=("fa",), pos="pron"),
  X("أَسْرَعَ", "asraa", "verb", ["form-iv-verbs", "fil-al-taajjub-fil-kafiya", "mubtada-khabar"],
    "فِعْلٌ مَاضٍ جَامِدٌ لِإِنْشَاءِ التَّعَجُّبِ (مَا أَفْعَلَهُ) مَبْنِيٌّ عَلَى الْفَتْحِ، وَفَاعِلُهُ ضَمِيرٌ مُسْتَتِرٌ وُجُوبًا تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى «مَا» — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ «مَا».",
    "A past verb that does not change, making the wonder (مَا أَفْعَلَهُ), built on fatḥa; its doer is the hidden «it» (the مَا) — the clause is the predicate of مَا.",
    "Taaccüb için câmid mâzî (mâ ef'alehû), fetha üzere mebnî; fâili vücûben gizli «hüve» («mâ»ya döner) — cümle «mâ»nın haberi."),
  PART("أَنْ", "an-masdariyya", "حَرْفٌ مَصْدَرِيٌّ مَبْنِيٌّ عَلَى السُّكُونِ — وَالْمَصْدَرُ الْمُؤَوَّلُ مِنْ «أَنْ» وَمَا بَعْدَهَا فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«أَسْرَعَ» (أَيْ: مَا أَسْرَعَ إِعْدَادَهُ)، وَهُوَ الْمُتَعَجَّبُ مِنْهُ.",
       "أَنْ, the masdar-maker — أَنْ with its clause («his making ready») is the object of «how quick», the thing wondered at.", "«En» masdar harfi — «en» ve sonrası («hazırlaması») «esra'a»nın mef'ûlü, kendisine taaccüb edilen.", ["an-masdariyya", "masdar"]),
  VERB("أَعَدَّ", "aadda", "m", form="form-iv-verbs", g=["doubled-verbs"], doer_after=True, cl=(" — وَالْجُمْلَةُ صِلَةُ «أَنْ» لَا مَحَلَّ لَهَا", "; the clause is the ṣila of أَنْ, with no seat", "; cümle «en»in sılası, mahalli yok")),
  NAME("حَارِثَةُ", "haritha-ibn-shurahil", "fail", dipt="tanith"), NOUN("رَاحِلَتَهُ", "rahila", "maful", enc="هُ", ref=HRT, p="،"),
  VERB("وَحَمَلَ", "hamala", "m", pre=("wa",), hid="هُوَ", ref=HRT, note=(" — مَعْطُوفٌ عَلَى «أَعَدَّ»", " — conjoined to «made ready»", " — «e'adde»ye ma'tûf")),
  PREPT("مِنَ", "min", ("بِمَحْذُوفٍ حَالٍ مِنْ «مَا»", "an omitted ḥāl of «what»", "«mâ»dan mahzûf hâle"), ("، بَيَانِيَّةٌ، وَحُرِّكَتْ بِالْفَتْحِ لِالْتِقَاءِ السَّاكِنَيْنِ", " explaining, voweled with fatḥa before the sukūn", " (beyân; iki sâkin yüzünden fethalı)")),
  NOUN("الْمَالِ", "mal", "majr", by="مِنَ"),
  PART("مَا", "ma-mawsula", "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«حَمَلَ».", "مَا «what», a relative noun, built, in the seat of nasb as the object of «took».", "«Mâ» ism-i mevsûl, mebnî, mahallen mansûb, «hamele»nin mef'ûlü.", ["ism-mawsul", "maful-bihi"], pos="pron"),
  VERB("يَفْدِي", "fada-tf", "uy", g=["naqis-verbs"], hid="هُوَ", ref=HRT, cl=SILA), PRON_J("بِهِ", "bi", "هِ", H_("يَفْدِي", "ransom", "yefdî"), ref=("«مَا»، وَهُوَ الْعَائِدُ", "«what» — the returning pronoun", "«mâ»ya; âid zamir")),
  NOUN("فِلْذَةَ", "fildha", "maful", mudaf=True, note=(" — وَفِلْذَةُ الْكَبِدِ: الْقِطْعَةُ مِنْهَا، كِنَايَةٌ عَنِ الْوَلَدِ", " — «the piece of the liver», a figure for one's child", " — «ciğer parçası», evlattan kinâye")),
  NOUN("الْكَبِدِ", "kabid", "mi", p="،"),
  NOUN("وَقُرَّةَ", "qurra", "atf", "nasb", pre=("wa",), mudaf=True, of=("فِلْذَةَ", "the piece", "parça"), note=(" — وَقُرَّةُ الْعَيْنِ: مَا تَقَرُّ بِهِ الْعَيْنُ، كِنَايَةٌ أُخْرَى عَنِ الْوَلَدِ", " — «the coolness of the eye», another figure for one's child", " — «göz aydınlığı», yine evlattan kinâye")),
  NOUN("الْعَيْنِ", "ayn-eye", "mi", p="،")]),
 SEN(6, "and he took his brother Kaʿb with him, and the two set off together, pressing on towards Mecca …", "kardeşi Ka'b'ı da yanına aldı; ikisi birlikte, yolu hızlandırarak Mekke'ye doğru yola koyuldular …",
 [VERB("وَصَحِبَ", "sahiba", "m", pre=("wa",), hid="هُوَ", ref=HRT, note=(" — مَعْطُوفٌ عَلَى «أَعَدَّ»", " — conjoined to «made ready»", " — «e'adde»ye ma'tûf")),
  MAA("مَعَهُ", "هُ", H_("صَحِبَ", "took", "sahibe")), NOUN("أَخَاهُ", "akh", "maful", sign="5", enc="هُ", ref=HRT),
  NAME("كَعْبًا", "kab-ibn-shurahil", "badal", "nasb", of=("أَخَاهُ", "his brother", "kardeşi"), p="،"),
  VERB("وَانْطَلَقَا", "intalaqa", "mA", form="form-vii-verbs", pre=("wa",), note=("، يَعُودُ عَلَى حَارِثَةَ وَكَعْبٍ", " (Ḥāritha and Kaʿb)", " (Hârise ile Ka'b)")),
  tok("مَعًا", "maan", "adv", ["hal"], "حَالٌ مَنْصُوبٌ بِالْفَتْحَةِ (أَيْ: مُجْتَمِعَيْنِ).", "A ḥāl in nasb: «together».", "Hâl, mansûb: «birlikte»."),
  VERB("يُغِذَّانِ", "aghadhdha", "u5a", form="form-iv-verbs", g=["doubled-verbs", "afal-khamsa"], cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ ثَانِيَةٌ مِنْ أَلِفِ «انْطَلَقَا»", "; the clause is a second ḥāl of the two who set off, in the seat of nasb", "; cümle «intalekâ»nın elifinden ikinci hâl, mahallen mansûb")),
  NOUN("السَّيْرَ", "sayr", "maful"),
  PART("نَحْوَ", "nahw", "ظَرْفُ مَكَانٍ مَنْصُوبٌ بِالْفَتْحَةِ مُتَعَلِّقٌ بِـ«يُغِذَّانِ»، مُضَافٌ.", "نَحْوَ «towards», an adverb of place in nasb, hanging on «pressing on», annexed.", "«Nahve» mekân zarfı, mansûb, «yugizzâni»ye müteallik, muzâf.", ["maful-fih"], pos="noun"),
  NAME("مَكَّةَ", "makka", "mi", dipt="tanith", p=" …")]),
 SEN(7, "When they reached it, they came in to Muḥammad ibn ʿAbd Allāh and said to him:", "Oraya varınca Muhammed b. Abdullah'ın yanına girdiler ve ona dediler ki:",
 [LAMMA(("fa",)), VERB("بَلَغَاهَا", "balagha", "mA", enc="هَا", encref=("مَكَّةَ", "Mecca", "Mekke")),
  VERB("دَخَلَا", "dakhala", "mA", cl=LAMMA_J), PREPT("عَلَى", "ala", H_("دَخَلَا", "came in", "dehalâ")),
  NAME("مُحَمَّدِ", "muhammad", "majr", by="عَلَى", note=NT), BN("jarr", ("مُحَمَّدِ", "Muḥammad", "Muhammed")),
  NOUN("عَبْدِ", "abd", "mi", mudaf=True, note=(" — وَهُوَ مَعَ مَا بَعْدَهُ اسْمُ أَبِيهِ: عَبْدُ اللهِ", " — with what follows, his father's name: ʿAbd Allāh", " — sonrakiyle birlikte babasının adı: Abdullah")),
  ALLAH_MI(), QALA2("وَقَالَا", pre=("wa",), p=None), PRON_J("لَهُ", "li", "هُ", H_("قَالَا", "said", "kâlâ"), ref=MHD, p=":")]),
 SEN(8, "O son of ʿAbd al-Muṭṭalib, you are God's neighbours: you free the captive, feed the hungry and come to the rescue of the distressed …",
     "Ey Abdülmuttalib'in oğlu, siz Allah'ın komşularısınız; esiri kurtarır, açı doyurur, dertliye yardıma koşarsınız …",
 [YA(), NOUN("بْنَ", "ibn", "munada", mudaf=True, note=(" — مُنَادًى مُضَافٌ، وَكُتِبَ بِلَا أَلِفٍ كَمَا فِي النَّصِّ", " — an annexed called noun, written without its alif as the text has it", " — muzâf münâdâ; metindeki gibi elifsiz yazılmış")),
  NOUN("عَبْدِ", "abd", "mi", mudaf=True), NAME("الْمُطَّلِبِ", "muttalib", "mi", p="،"),
  PART("أَنْتُمْ", "antum", "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ.", "«You» (plural), a detached pronoun, built, in the seat of raf' as the mubtadaʾ.", "«Entüm» munfasıl zamir, mahallen merfû mübtedâ.", ["mubtada-khabar", "al-mabni-wal-mudmar"], pos="pron"),
  NOUN("جِيرَانُ", "jar", "khabar", mudaf=True, note=(" — جَمْعُ جَارٍ", " — plural of «neighbour»", " — «câr»ın çoğulu")), ALLAH_MI("،"),
  VERB("تَفُكُّونَ", "fakka", "u5", g=["doubled-verbs", "afal-khamsa"], cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرٌ ثَانٍ لِـ«أَنْتُمْ»", "; the clause is a second khabar of «you», in the seat of raf'", "; cümle «entüm»ün ikinci haberi, mahallen merfû")),
  NOUN("الْعَانِيَ", "ani-captive", "maful", sign="manq", note=(" — وَالْعَانِي: الْأَسِيرُ", " — the captive", " — esir"), p="،"),
  VERB("وَتُطْعِمُونَ", "atama", "u5", form="form-iv-verbs", pre=("wa",), g=["afal-khamsa"]), NOUN("الْجَائِعَ", "jai", "maful", p="،"),
  VERB("وَتُغِيثُونَ", "aghatha", "u5", form="form-iv-verbs", pre=("wa",), g=["hollow-verbs", "afal-khamsa"]), NOUN("الْمَلْهُوفَ", "malhuf", "maful", p=" …")]),
 SEN(9, "We have come to you about our son who is with you, and we have brought you of wealth what is enough for him …", "Yanındaki oğlumuz için sana geldik ve sana onun için yetecek kadar mal getirdik …",
 [PART("وَقَدْ", "qad", "حَرْفُ تَحْقِيقٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "قَدْ, the particle of assurance.", "«Kad» tahkîk harfi.", ["qad-harf"], pre=("wa-isti",)),
  VERB("جِئْنَاكَ", "jaa", "mna", enc="كَ", encref=MHD, g=["hollow-verbs", "mahmuz-verbs"]),
  PREPT("فِي", "fi", H_("جِئْنَا", "have come", "ci'nâ"), ("، لِلسَّبَبِيَّةِ (أَيْ: فِي شَأْنِ)", " of cause («about»)", " (sebep: «hakkında»)")),
  NOUN("ابْنِنَا", "ibn", "majr", enc="نَا", ref=TWO, by="فِي"),
  PART("الَّذِي", "alladhi", "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ نَعْتٌ لِـ«ابْنِنَا».", "الَّذِي «who», a relative noun, built, in the seat of jarr, describing «our son».", "«Ellezî» ism-i mevsûl, mebnî, mahallen mecrûr, «ibninâ»nın sıfatı.", ["ism-mawsul", "naat-sifa"], pos="pron"),
  PART("عِنْدَكَ", "inda", "ظَرْفُ مَكَانٍ مَنْصُوبٌ مُتَعَلِّقٌ بِمَحْذُوفٍ تَقْدِيرُهُ: اسْتَقَرَّ، وَالْجُمْلَةُ صِلَةُ الْمَوْصُولِ؛ مُضَافٌ، وَالْكَافُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ.",
       "عِنْدَ «with», an adverb of place in nasb hanging on an omitted «is», which makes the ṣila; annexed to «you».", "«İnde» mekân zarfı, mansûb, mahzûf «istekarra»ya müteallik, sıla; «ke»ye muzâf.", ["maful-fih", "al-bariz-al-muttasil"], enc="كَ", pos="noun", p="،"),
  VERB("وَحَمَلْنَا", "hamala", "mna", pre=("wa",)), PRON_J("إِلَيْكَ", "ila", "كَ", H_("حَمَلْنَا", "brought", "hamelnâ"), ref=MHD),
  PREPT("مِنَ", "min", ("بِمَحْذُوفٍ حَالٍ مِنْ «مَا»", "an omitted ḥāl of «what»", "«mâ»dan mahzûf hâle"), ("، بَيَانِيَّةٌ، وَحُرِّكَتْ بِالْفَتْحِ لِالْتِقَاءِ السَّاكِنَيْنِ", " explaining, voweled with fatḥa before the sukūn", " (beyân; iki sâkin yüzünden fethalı)")),
  NOUN("الْمَالِ", "mal", "majr", by="مِنَ"),
  PART("مَا", "ma-mawsula", "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«حَمَلْنَا».", "مَا «what», a relative noun, built, in the seat of nasb as the object of «brought».", "«Mâ» ism-i mevsûl, mebnî, mahallen mansûb, «hamelnâ»nın mef'ûlü.", ["ism-mawsul", "maful-bihi"], pos="pron"),
  VERB("يَفِي", "wafa-suffice", "uy", g=["mithal-verbs", "naqis-verbs"], hid="هُوَ", ref=("«مَا»، وَهُوَ الْعَائِدُ", "«what» — the returning pronoun", "«mâ»ya; âid zamir"), cl=SILA),
  PRON_J("بِهِ", "bi", "هِ", H_("يَفِي", "is enough", "yefî"), ref=("الِابْنِ (أَيْ: بِفِدَائِهِ)", "the son — for his ransom", "oğul — fidyesi için"), p=" …")]),
 SEN(10, "So be gracious to us, and release him to us for whatever ransom you wish.", "Bize lütfet ve dilediğin fidye karşılığında onu bize bırak.",
 [VERB("فَامْنُنْ", "manna", "amr", pre=("fa-isti",), g=["doubled-verbs"], note=(" — جَاءَ بِفَكِّ الْإِدْغَامِ، وَهُوَ جَائِزٌ فِي أَمْرِ الْمُضَعَّفِ", " — the doubling is undone, as the imperative of a doubled verb allows", " — idgâm çözülmüş; muzaaf fiilin emrinde caizdir")),
  PRON_J("عَلَيْنَا", "ala", "نَا", H_("امْنُنْ", "be gracious", "umnun"), ref=TWO, p="،"),
  VERB("وَفَادِهِ", "fada-ransom", "amr-ilal", form="form-iii-verbs", pre=("wa",), enc="هِ", encref=SON, g=["naqis-verbs"]),
  PRON_J("لَنَا", "li", "نَا", H_("فَادِ", "release for ransom", "fâdi"), ref=TWO),
  BIMA(H_("فَادِ", "release for ransom", "fâdi"), "تَشَاؤُهُ"),
  VERB("تَشَاءُ", "shaa", "u", g=["hollow-verbs", "mahmuz-verbs"], hid="أَنْتَ", ref=MHD, cl=SILA, p=".")]),
 SEN(11, "Muḥammad said: (And who is your son whom you two mean?).", "Muhammed dedi ki: (Kastettiğiniz oğlunuz kim?).",
 Q([VERB("فَقَالَ", "qala", "m", g=["hollow-verbs"], pre=("fa",), doer_after=True, cl=QALA_W), NAME("مُحَمَّدٌ", "muhammad", "fail", p=":"),
  PART("وَمَنِ", "man-istifham", "اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ — وَحُرِّكَ بِالْكَسْرِ لِالْتِقَاءِ السَّاكِنَيْنِ — فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ.",
       "مَنْ «who?», a question noun, built (voweled with kasra before the sukūn), in the seat of raf' as the mubtadaʾ.", "«Men» soru ismi, mebnî (iki sâkin yüzünden kesreli), mahallen merfû mübtedâ.", ["al-istifham", "mubtada-khabar"], pre=("wa-isti",), pos="pron"),
  NOUN("ابْنُكُمَا", "ibn", "khabar", enc="كُمَا", ref=TWO),
  PART("الَّذِي", "alladhi", "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ نَعْتٌ لِـ«ابْنُكُمَا».", "الَّذِي «whom», a relative noun, built, in the seat of raf', describing «your son».", "«Ellezî» ism-i mevsûl, mebnî, mahallen merfû, «ibnukumâ»nın sıfatı.", ["ism-mawsul", "naat-sifa"], pos="pron"),
  VERB("تَعْنِيَانِ", "ana-mean", "u5a", g=["naqis-verbs", "afal-khamsa"], cl=(" — وَالْجُمْلَةُ صِلَةُ الْمَوْصُولِ لَا مَحَلَّ لَهَا، وَالْعَائِدُ مَحْذُوفٌ (أَيْ: تَعْنِيَانِهِ)", "; the clause is the ṣila, with no seat; the returning «him» is left unsaid", "; cümle sıla, mahalli yok; âid zamir mahzûf"), p="؟")], 2, -1)),
 SEN(12, "They said: Your servant, Zayd ibn Ḥāritha.", "Dediler ki: Kölen Zeyd b. Hârise.",
 [QALA2("فَقَالَا", pre=("fa",)),
  NOUN("غُلَامُكَ", "ghulam", "khmh", enc="كَ", ref=MHD, note=(" — تَقْدِيرُهُ: هُوَ غُلَامُكَ", " — «(he is) your servant»", " — «(o) senin kölendir»")),
  NAME("زَيْدُ", "zayd-ibn-haritha", "badal", "raf", of=("غُلَامُكَ", "your servant", "kölen"), note=NT), BN("raf", ("زَيْدُ", "Zayd", "Zeyd")),
  NAME("حَارِثَةَ", "haritha-ibn-shurahil", "mi", dipt="tanith", p=".")]),
 SEN(13, "He said: (And would you two have a mind for what is better than the ransom?).", "Dedi ki: (Fidyeden daha hayırlı olan bir şeye ne dersiniz?).",
 Q([QALA("فَقَالَ", MHD, pre=("fa",)),
  PART("وَهَلْ", "hal-istifham", "الْوَاوُ اسْتِئْنَافِيَّةٌ، وَهَلْ حَرْفُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا مَحَلَّ لَهُ.", "The waw resumes; هَلْ asks a yes-or-no question.", "Vâv isti'nâf içindir; «hel» soru harfi.", ["al-istifham"], pre=("wa-isti",)),
  PRON_J("لَكُمَا", "li", "كُمَا", ("بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ، وَالْمُبْتَدَأُ مَحْذُوفٌ تَقْدِيرُهُ: رَغْبَةٌ", "an omitted khabar placed first; the mubtadaʾ, «a wish», is left unsaid", "önce gelmiş mahzûf habere; mübtedâ («bir istek») mahzûf"), ref=TWO),
  tok("فِيمَا", "fi", "prep", ["huruf-jarr", "ism-mawsul"],
      "فِي حَرْفُ جَرٍّ، وَمَا اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِالْمُبْتَدَإِ الْمَحْذُوفِ (أَيْ: هَلْ لَكُمَا رَغْبَةٌ فِيمَا …).",
      "فِي «in» with the relative مَا «what», in the seat of jarr; the phrase hangs on the unsaid mubtadaʾ («a wish for what …»).", "«Fî» cer harfi ve ism-i mevsûl «mâ», mahallen mecrûr; câr-mecrûr mahzûf mübtedâya müteallik («… şeye bir isteğiniz»).",
      segments=[seg("فِي", "fi", "prep"), seg("مَا", "ma-mawsula", "pron")]),
  PART("هُوَ", "huwa", "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ، يَعُودُ عَلَى «مَا».", "«It» (the «what»), a detached pronoun, built, in the seat of raf' as the mubtadaʾ.", "«Hüve» («mâ»ya döner) munfasıl zamir, mahallen merfû mübtedâ.", ["mubtada-khabar", "al-mabni-wal-mudmar"], pos="pron"),
  NOUN("خَيْرٌ", "khayr", "khabar", g=["ism-tafdil"], note=(" — اسْمُ تَفْضِيلٍ حُذِفَتْ هَمْزَتُهُ لِكَثْرَةِ الِاسْتِعْمَالِ — وَالْجُمْلَةُ صِلَةُ «مَا» لَا مَحَلَّ لَهَا", " — an elative whose hamza dropped with much use — the clause is the ṣila of «what»", " — çok kullanıldığı için hemzesi düşen ism-i tafdîl — cümle «mâ»nın sılası")),
  PREPT("مِنَ", "min", H_("خَيْرٌ", "better", "hayr"), ("، وَحُرِّكَتْ بِالْفَتْحِ لِالْتِقَاءِ السَّاكِنَيْنِ", " voweled with fatḥa before the sukūn", " (iki sâkin yüzünden fethalı)")),
  NOUN("الْفِدَاءِ", "fida", "majr", by="مِنَ", p="؟")], 1, -1)),
 SEN(14, "They said: And what is it?!", "Dediler ki: O nedir?!",
 [QALA2("فَقَالَا", pre=("fa",)),
  PART("وَمَا", "ma-istifham", "الْوَاوُ اسْتِئْنَافِيَّةٌ، وَمَا اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ.", "The waw resumes; مَا «what?», a question noun, built, in the seat of raf' as the mubtadaʾ.", "Vâv isti'nâf içindir; «mâ» soru ismi, mahallen merfû mübtedâ.", ["al-istifham", "mubtada-khabar"], pre=("wa-isti",), pos="pron"),
  PART("هُوَ", "huwa", "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ خَبَرٌ.", "«It», a detached pronoun, built, in the seat of raf' as the khabar.", "«Hüve» munfasıl zamir, mahallen merfû haber.", ["mubtada-khabar", "al-mabni-wal-mudmar"], pos="pron", p="؟!")]),
 SEN(15, "He said: (I will call him for you; then give him the choice between me and you;", "Dedi ki: (Onu sizin için çağırayım; siz de onu benimle sizin aranızda muhayyer bırakın;",
 Q([QALA("فَقَالَ", MHD, pre=("fa",)),
  VERB("أَدْعُوهُ", "daa", "uw", g=["naqis-verbs"], enc="هُ", encref=ZYD, hid="أَنَا", ref=MEP),
  PRON_J("لَكُمْ", "li", "كُمْ", H_("أَدْعُو", "call", "ed'û"), ref=("الْمُخَاطَبِينَ", "those addressed", "muhataplar"), p="،"),
  VERB("فَخَيِّرُوهُ", "khayyara", "amrw", form="form-ii-verbs", pre=("fa",), enc="هُ", encref=ZYD),
  PART("بَيْنِي", "bayna", "ظَرْفُ مَكَانٍ مَنْصُوبٌ بِالْفَتْحَةِ الْمُقَدَّرَةِ عَلَى مَا قَبْلَ يَاءِ الْمُتَكَلِّمِ مُتَعَلِّقٌ بِـ«خَيِّرُوا»، مُضَافٌ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ.",
       "بَيْنَ «between», an adverb of place in nasb (the fatḥa estimated before the ya of the speaker), hanging on «give the choice», annexed to «me».",
       "«Beyne» mekân zarfı, mansûb (hareke mütekellim yâsından öncekinde takdîrî), «hayyirû»ya müteallik, «ben»e muzâf.", ["maful-fih", "ya-al-mutakallim"], enc="ي", pos="noun"),
  PART("وَبَيْنَكُمْ", "bayna", "مَعْطُوفٌ عَلَى «بَيْنِي» مَنْصُوبٌ بِالْفَتْحَةِ، مُضَافٌ، وَكُمْ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ.",
       "conjoined to «between me», in nasb, annexed to «you».", "«beynî»ye ma'tûf, mansûb, «küm»e muzâf.", ["maful-fih", "atf-nasaq"], pre=("wa",), enc="كُمْ", pos="noun", p="؛")], 1, None)),
 SEN(16, "if he chooses you, he is yours without any wealth, and if he chooses me, then I am not — by God — one to turn away from someone who chooses him).",
     "sizi seçerse mal olmaksızın sizindir; beni seçerse — vallahi — ben, kendisini seçeni geri çevirecek biri değilim).",
 Q([FA_IN("فَإِنِ"),
  VERB("اخْتَارَكُمْ", "ikhtara", "m", form="form-viii-verbs", g=["hollow-verbs"], enc="كُمْ", encref=("الْمُخَاطَبِينَ", "those addressed", "muhataplar"), hid="هُوَ", ref=ZYD, cl=SHART),
  PART("فَهُوَ", "huwa", "الْفَاءُ رَابِطَةٌ لِجَوَابِ الشَّرْطِ، وَهُوَ ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ، يَعُودُ عَلَى زَيْدٍ — وَالْجُمْلَةُ فِي مَحَلِّ جَزْمٍ جَوَابُ الشَّرْطِ.",
       "The fa binds the answer of the condition; «he» (Zayd), a detached pronoun in the seat of raf' as the mubtadaʾ — the clause is the answer, in the seat of jazm.",
       "Fâ şartın cevabını bağlar; «hüve» (Zeyd) munfasıl zamir, mahallen merfû mübtedâ — cümle şartın cevabı, mahallen meczûm.", ["al-fa-fi-jawab-al-shart", "mubtada-khabar", "al-mabni-wal-mudmar"], pre=("fa",), pos="pron"),
  PRON_J("لَكُمْ", "li", "كُمْ", ("بِمَحْذُوفٍ خَبَرٍ", "an omitted khabar", "mahzûf habere"), ref=("الْمُخَاطَبِينَ", "those addressed", "muhataplar")),
  NOUN("بِغَيْرِ", "ghayr", "majr", pre=("bi",), mudaf=True, note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِمَحْذُوفٍ حَالٍ مِنَ الضَّمِيرِ الْمُسْتَتِرِ فِي الْخَبَرِ", " — the phrase hangs on an omitted ḥāl of the pronoun hidden in the khabar", " — câr-mecrûr haberdeki gizli zamirden mahzûf hâle müteallik")),
  NOUN("مَالٍ", "mal", "mi", p="،"),
  FA_IN("وَإِنِ"),
  X("اخْتَارَنِي", "ikhtara", "verb", ["form-viii-verbs", "hollow-verbs", "ya-al-mutakallim", "al-bariz-al-muttasil"],
    "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ جَزْمٍ فِعْلُ الشَّرْطِ، وَالنُّونُ لِلْوِقَايَةِ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى زَيْدٍ.",
    "A past verb built on fatḥa, the verb of the condition in the seat of jazm; the nūn guards it and the ya («me») is its object; its doer is the hidden «he» (Zayd).",
    "Fetha üzere mebnî mâzî, şart fiili, mahallen meczûm; nûn vikâye, yâ (beni) mef'ûl; fâili gizli «hüve» (Zeyd).", enc="نِي"),
  MA_HIJ("فَمَا", "الْفَاءُ رَابِطَةٌ لِجَوَابِ الشَّرْطِ، ", "The fa binds the answer of the condition; ", "Fâ şartın cevabını bağlar; ", ["al-fa-fi-jawab-al-shart"]),
  ANA_ISM(p=" —"),
  tok("وَاللهِ", "allah", "propn", ["huruf-al-qasam-fil-kafiya", "huruf-jarr"],
      "الْوَاوُ حَرْفُ قَسَمٍ وَجَرٍّ، وَلَفْظُ الْجَلَالَةِ مُقْسَمٌ بِهِ مَجْرُورٌ بِالْكَسْرَةِ — وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِفِعْلٍ مَحْذُوفٍ تَقْدِيرُهُ: أُقْسِمُ، وَجُمْلَةُ الْقَسَمِ مُعْتَرِضَةٌ لَا مَحَلَّ لَهَا.",
      "The waw of the oath, a jarr letter; the name of God is sworn by, in jarr — the phrase hangs on an omitted «I swear»; the oath is set in between and has no seat.",
      "Kasem vâvı, cer harfi; lafza-i celâl kendisiyle yemin edilen, mecrûr — gizli «uksimu»ya müteallik; kasem cümlesi mu'teriza, mahalli yok.", punct=" —",
      segments=[seg("وَ", "wa-qasam", "part"), seg("اللهِ", "allah", "propn")]),
  BILLADHI(),
  VERB("يَرْغَبُ", "raghiba", "u", hid="هُوَ", ref=("«الَّذِي»، وَهُوَ الْعَائِدُ", "«the one who» — the returning pronoun", "«ellezî»ye; âid zamir"), cl=SILA),
  tok("عَمَّنْ", "an", "prep", ["huruf-jarr", "ism-mawsul"],
      "عَنْ حَرْفُ جَرٍّ أُدْغِمَتْ نُونُهُ فِي مِيمِ «مَنْ»، وَمَنْ اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«يَرْغَبُ».",
      "عَنْ «from», its nūn merged into the mīm of مَنْ «the one who», a relative noun in the seat of jarr; the phrase hangs on «turn away».",
      "«An» cer harfi, nûnu «men»in mîmine idgâm edilmiş; «men» ism-i mevsûl, mahallen mecrûr; câr-mecrûr «yerğabu»ya müteallik."),
  VERB("يَخْتَارُهُ", "ikhtara", "u", form="form-viii-verbs", g=["hollow-verbs"], enc="هُ", encref=("«الَّذِي»", "«the one who» (the speaker)", "«ellezî» (konuşan)"), hid="هُوَ",
       ref=("«مَنْ»، وَهُوَ الْعَائِدُ", "«someone who» — the returning pronoun", "«men»e; âid zamir"), cl=(" — وَالْجُمْلَةُ صِلَةُ «مَنْ» لَا مَحَلَّ لَهَا؛ وَجُمْلَةُ «فَمَا أَنَا … بِالَّذِي يَرْغَبُ …» فِي مَحَلِّ جَزْمٍ جَوَابُ الشَّرْطِ",
       "; the clause is the ṣila of مَنْ, with no seat — and «then I am not … one who turns away …» is the answer of the condition, in the seat of jazm",
       "; cümle «men»in sılası, mahalli yok — «femâ ene … billezî yerğabu …» cümlesi şartın cevabı, mahallen meczûm"))], None, -1)),
 SEN(17, "They said: You have been fair, and more than fair.", "Dediler ki: İnsaf ettin, insafta da ileri gittin.",
 [QALA2("فَقَالَا", pre=("fa",)),
  tok("لَقَدْ", "qad", "part", ["qad-harf", "al-qasam-wal-shart-fil-kafiya"],
      "اللَّامُ وَاقِعَةٌ فِي جَوَابِ قَسَمٍ مَحْذُوفٍ، وَقَدْ حَرْفُ تَحْقِيقٍ مَبْنِيٌّ عَلَى السُّكُونِ — وَالْجُمْلَةُ بَعْدَهُمَا جَوَابُ الْقَسَمِ لَا مَحَلَّ لَهَا مِنَ الْإِعْرَابِ.",
      "The lam answers an unspoken oath; قَدْ is the particle of assurance — what follows answers the oath and has no seat.", "Lâm mahzûf kasemin cevabındadır; «kad» tahkîk harfi — sonrası kasemin cevabı, mahalli yok.",
      segments=[seg("لَ", "lam-qasam", "part"), seg("قَدْ", "qad", "part")]),
  VERB("أَنْصَفْتَ", "ansafa", "mta", form="form-iv-verbs"), VERB("وَبَالَغْتَ", "balagha-exaggerate", "mta", form="form-iii-verbs", pre=("wa",)),
  PREPT("فِي", "fi", H_("بَالَغْتَ", "went far", "bâlağte")), NOUN("الْإِنْصَافِ", "insaf", "majr", by="فِي", p=".")], ),
]
S3 = [
 SEN(18, "Muḥammad called Zayd and said: (Who are these two?).", "Muhammed, Zeyd'i çağırdı ve dedi ki: (Bu ikisi kim?).",
 Q([VERB("فَدَعَا", "daa", "ma", pre=("fa",), g=["naqis-verbs"], doer_after=True), NAME("مُحَمَّدٌ", "muhammad", "fail"), NAME("زَيْدًا", "zayd-ibn-haritha", "maful"),
  QALA("وَقَالَ", MHD, pre=("wa",)),
  PART("مَنْ", "man-istifham", "اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ.", "مَنْ «who?», a question noun, built, in the seat of raf' as the mubtadaʾ.", "«Men» soru ismi, mebnî, mahallen merfû mübtedâ.", ["al-istifham", "mubtada-khabar"], pos="pron"),
  PART("هَذَانِ", "hadhani", "اسْمُ إِشَارَةٍ لِلْمُثَنَّى فِي مَحَلِّ رَفْعٍ خَبَرٌ (وَهُوَ عِنْدَ كَثِيرِينَ مُعْرَبٌ إِعْرَابَ الْمُثَنَّى، مَرْفُوعٌ بِالْأَلِفِ).",
       "هَذَانِ «these two», the dual demonstrative, in the seat of raf' as the khabar (for many it is declined like a dual: raf' by the alif).", "«Hâzâni» tesniye işaret ismi, mahallen merfû haber (birçoklarına göre tesniye gibi mu'rab: elif ile merfû).",
       ["asma-al-ishara-wa-sighuha", "mubtada-khabar"], pos="pron", p="؟")], 4, -1)),
 SEN(19, "He said: This is my father, Ḥāritha ibn Shurāḥīl, and this is my uncle, Kaʿb.", "Dedi ki: Bu babam Hârise b. Şürahîl, bu da amcam Ka'b.",
 [QALA("قَالَ", ZYD),
  ISHARA_T("هَذَا", "hadha", "فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ", "in the seat of raf' as the mubtadaʾ", "mahallen merfû mübtedâ", g=["mubtada-khabar"]),
  NOUN("أَبِي", "ab", "khabar", sign="ya", enc="ي", note=(" — وَلَمْ يُعْرَبْ بِالْحُرُوفِ لِإِضَافَتِهِ إِلَى يَاءِ الْمُتَكَلِّمِ", " — not declined by letters, being annexed to the ya of the speaker", " — mütekellim yâsına muzâf olduğu için harflerle i'râb edilmez")),
  NAME("حَارِثَةُ", "haritha-ibn-shurahil", "badal", "raf", dipt="tanith", of=("أَبِي", "my father", "babam")), BN("raf", ("حَارِثَةُ", "Ḥāritha", "Hârise")),
  NAME("شُرَاحِيلَ", "shurahil", "mi", dipt="alam-muntaha", p="،"),
  ISHARA_T("وَهَذَا", "hadha", "فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ", "in the seat of raf' as the mubtadaʾ", "mahallen merfû mübtedâ", g=["mubtada-khabar"], pre=("wa",)),
  NOUN("عَمِّي", "amm-uncle", "khabar", sign="ya", enc="ي"),
  NAME("كَعْبٌ", "kab-ibn-shurahil", "badal", "raf", of=("عَمِّي", "my uncle", "amcam"), p=".")]),
 SEN(20, "He said: (I have given you the choice: if you wish, you go with them, and if you wish, you stay with me).", "Dedi ki: (Seni muhayyer bıraktım: dilersen onlarla gidersin, dilersen yanımda kalırsın).",
 Q([QALA("فَقَالَ", MHD, pre=("fa",)), QAD(),
  VERB("خَيَّرْتُكَ", "khayyara", "mtu", form="form-ii-verbs", enc="كَ", encref=ZYD, p=":"),
  IN_(), VERB("شِئْتَ", "shaa", "mta", g=["hollow-verbs", "mahmuz-verbs"], cl=SHI),
  VERB("مَضَيْتَ", "mada", "mta", g=["naqis-verbs"], cl=JAWAB), MAA("مَعَهُمَا", "هُمَا", H_("مَضَيْتَ", "go", "madayte"), p="،"),
  IN_("وَإِنْ", pre=("wa",)), VERB("شِئْتَ", "shaa", "mta", g=["hollow-verbs", "mahmuz-verbs"], cl=SHI),
  VERB("أَقَمْتَ", "aqama", "mta", form="form-iv-verbs", g=["hollow-verbs"], cl=JAWAB), MAA("مَعِي", "ي", H_("أَقَمْتَ", "stay", "akamte"))], 1, -1)),
 SEN(21, "He said — without delay or hesitation —: Rather, I will stay with you.", "O da — hiç gecikmeden ve tereddüt etmeden — dedi ki: Bilakis, senin yanında kalırım.",
 [QALA("فَقَالَ", ZYD, pre=("fa",), p=" —"),
  PREPT("فِي", "fi", ("بِمَحْذُوفٍ حَالٍ مِنْ فَاعِلِ «قَالَ»", "an omitted ḥāl of the doer of «said»", "«kâle»nin fâilinden mahzûf hâle")),
  NOUN("غَيْرِ", "ghayr", "majr", mudaf=True, by="فِي"), NOUN("إِبْطَاءٍ", "ibta", "mi"),
  PART("وَلَا", "la-nafiya", "الْوَاوُ عَاطِفَةٌ، وَلَا زَائِدَةٌ لِتَوْكِيدِ النَّفْيِ الَّذِي فِي «غَيْرِ».", "The waw conjoins; لَا is extra, strengthening the denial in «without».", "Vâv atıf; «lâ», «gayr»daki nefyi pekiştiren zâid.", ["la-nafiya", "atf-nasaq"], pre=("wa",)),
  NOUN("تَرَدُّدٍ", "taraddud", "atf", "jarr", of=("إِبْطَاءٍ", "delay", "gecikme"), p=" —:"),
  BAL(), VERB("أُقِيمُ", "aqama", "u", form="form-iv-verbs", g=["hollow-verbs"], hid="أَنَا", ref=ME),
  MAA("مَعَكَ", "كَ", H_("أُقِيمُ", "stay", "ukîmu"), p=".")]),
 SEN(22, "His father said: Woe to you, Zayd! Do you choose slavery over your father and your mother?!", "Babası dedi ki: Yazık sana ey Zeyd! Köleliği babana ve annene tercih mi ediyorsun?!",
 [VERB("فَقَالَ", "qala", "m", g=["hollow-verbs"], pre=("fa",), doer_after=True, cl=QALA_W), NOUN("أَبُوهُ", "ab", "fail", sign="5", enc="هُ", ref=ZYD, p=":"),
  tok("وَيْحَكَ", "wayh", "noun", ["maful-mutlaq", "al-bariz-al-muttasil"],
      "مَفْعُولٌ مُطْلَقٌ لِفِعْلٍ مَحْذُوفٍ وُجُوبًا مَنْصُوبٌ بِالْفَتْحَةِ، مُضَافٌ، وَالْكَافُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ — وَهِيَ كَلِمَةُ تَرَحُّمٍ وَتَوَجُّعٍ.",
      "An absolute object of a verb that must stay unsaid, in nasb, annexed to «you» — a word of pity and reproach («woe to you!»).",
      "Vücûben mahzûf bir fiilin mef'ûl-i mutlakı, mansûb, «ke»ye muzâf — acıma ve sitem sözü («yazık sana!»).", segments=[seg("وَيْحَ", "wayh", "noun"), seg("كَ", "pron-2ms", "pron")]),
  YA(), MUNADA("زَيْدُ", "zayd-ibn-haritha", "Zayd", "Zeyd", p="،"),
  tok("أَتَخْتَارُ", "ikhtara", "verb", ["form-viii-verbs", "hollow-verbs", "al-istifham"],
      "الْهَمْزَةُ لِلِاسْتِفْهَامِ الْإِنْكَارِيِّ، وَتَخْتَارُ فِعْلٌ مُضَارِعٌ مَرْفُوعٌ لِتَجَرُّدِهِ مِنَ النَّاصِبِ وَالْجَازِمِ وَعَلَامَةُ رَفْعِهِ الضَّمَّةُ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ وُجُوبًا تَقْدِيرُهُ: أَنْتَ، يَعُودُ عَلَى زَيْدٍ.",
      "The hamza asks in reproach; «choose», a present verb in raf' by the ḍamma; its doer is the hidden «you» (Zayd).", "Hemze inkârî istifhâm içindir; «tahtâru» merfû muzâri, damme ile; fâili vücûben gizli «ente» (Zeyd).",
      segments=[seg("أَ", "hamza-istifham", "part"), seg("تَخْتَارُ", "ikhtara", "verb")]),
  NOUN("الْعُبُودِيَّةَ", "ubudiyya", "maful"), PREPT("عَلَى", "ala", H_("تَخْتَارُ", "choose", "tahtâru"), ("، بِمَعْنَى التَّفْضِيلِ (أَيْ: تُؤْثِرُهَا عَلَى)", " of preference («over»)", " (tercih: «-e karşı»)")),
  NOUN("أَبِيكَ", "ab", "majr", sign="5", enc="كَ", ref=ZYD, by="عَلَى"),
  NOUN("وَأُمِّكَ", "umm", "atf", "jarr", pre=("wa",), enc="كَ", ref=ZYD, of=("أَبِيكَ", "your father", "baban"), p="؟!.")]),
 SEN(23, "He said: I have seen something in this man, and I am not one who will ever leave him.", "Dedi ki: Ben bu adamda bir şey gördüm; ben onu asla bırakacak biri değilim.",
 [QALA("فَقَالَ", ZYD, pre=("fa",)),
  tok("إِنِّي", "inna", "part", ["inna-wa-akhawatuha", "al-bariz-al-muttasil"],
      "إِنَّ حَرْفُ تَوْكِيدٍ وَنَصْبٍ مُشَبَّهٌ بِالْفِعْلِ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ اسْمُ «إِنَّ».",
      "إِنَّ, the particle of emphasis that puts its noun in nasb; the ya («I») is its noun.", "«İnne» te'kîd ve nasb harfi; yâ (ben) onun ismi.", segments=[seg("إِنِّ", "inna", "part"), seg("ي", "pron-1s", "pron")]),
  VERB("رَأَيْتُ", "raa", "mtu", g=["mahmuz-verbs", "naqis-verbs"], cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ «إِنَّ»", "; the clause is the predicate of إِنَّ, in the seat of raf'", "; cümle «inne»nin haberi, mahallen merfû")),
  PREPT("مِنْ", "min", ("بِمَحْذُوفٍ حَالٍ مِنْ «شَيْئًا» (نَعْتٌ تَقَدَّمَ عَلَى النَّكِرَةِ فَأُعْرِبَ حَالًا)", "an omitted ḥāl of «something» (an adjective put before its indefinite noun becomes a ḥāl)", "«şey'en»den mahzûf hâle (nekreden önce gelen sıfat hâl olur)")),
  ISHARA_J("هَذَا", "hadha", ("بِمَحْذُوفٍ حَالٍ مِنْ «شَيْئًا»", "an omitted ḥāl of «something»", "«şey'en»den mahzûf hâle")),
  NOUN("الرَّجُلِ", "rajul", "badal", "jarr", of=("هَذَا", "this", "bu")), NOUN("شَيْئًا", "shay", "maful", p="،"),
  MA_HIJ("وَمَا", "الْوَاوُ عَاطِفَةٌ، ", "The waw conjoins; ", "Vâv atıf; ", ["atf-nasaq"]), ANA_ISM(), BILLADHI(),
  VERB("يُفَارِقُهُ", "faraqa", "u", form="form-iii-verbs", enc="هُ", encref=("هَذَا الرَّجُلِ", "this man", "bu adam"), hid="هُوَ", ref=("«الَّذِي»، وَهُوَ الْعَائِدُ", "«the one who» — the returning pronoun", "«ellezî»ye; âid zamir"), cl=SILA),
  tok("أَبَدًا", "abadan", "noun", ["maful-fih"], "ظَرْفُ زَمَانٍ مَنْصُوبٌ بِالْفَتْحَةِ مُتَعَلِّقٌ بِـ«يُفَارِقُ».", "An adverb of time in nasb, hanging on «leave»: «ever».", "Zaman zarfı, mansûb, «yufârık»a müteallik: «asla».", punct=".")]),
]
CHAPS = [S1, S2, S3]
for _i, _s in enumerate([x for S in CHAPS for x in S], 1): _s["id"] = "s%d" % _i

def PARA(key, fields_map, bab, wazn, note, **over):
    """a stored paradigm with its radicals moved: only the FORM fields are rewritten (the bāb / wazn / note strings keep their own letters)"""
    import re
    for f in sorted((ROOT / "content/samples").glob("*/morphology.json")):
        v = json.loads(f.read_text(encoding="utf-8")).get("verbs", {})
        if key in v: src = v[key]; break
    out = {}
    for k, val in src.items():
        if k in ("bab", "wazn", "note"): continue
        out[k] = [fields_map(x) for x in val] if isinstance(val, list) else fields_map(val)
    out.update({"bab": bab, "wazn": wazn, "note": note}); out.update(over)
    return out
def _sub(pairs):
    def f(s):
        for a, b in pairs: s = s.replace(a, b)
        return s
    return f
V_NEW = {
 "aghadhdha": PARA("aadda", lambda s: s.translate(str.maketrans({"ع": "غ", "د": "ذ"})), "الْبَابُ الرَّابِعُ: أَفْعَلَ يُفْعِلُ إِفْعَالًا — مُضَاعَفٌ", "أَفْعَلَ يُفْعِلُ",
                   "أَغَذَّ السَّيْرَ يُغِذُّهُ إِغْذَاذًا: أَسْرَعَ فِيهِ — مُضَاعَفٌ عَلَى أَفْعَلَ مِثْلُ أَعَدَّ يُعِدُّ."),
 "fada-ransom": PARA("nada", _sub([("نَاد", "فَاد"), ("نُود", "فُود"), ("نِدَاء", "فِدَاء")]), "الثُّلَاثِيُّ الْمَزِيدُ: فَاعَلَ يُفَاعِلُ — نَاقِصٌ", "فَاعَلَ يُفَاعِلُ",
                     "فَادَى الْأَسِيرَ يُفَادِيهِ مُفَادَاةً وَفِدَاءً: أَطْلَقَهُ وَأَخَذَ فِدْيَتَهُ — نَاقِصٌ مِنْ بَابِ الْمُفَاعَلَةِ، وَأَمْرُهُ «فَادِ» بِحَذْفِ الْيَاءِ."),
 "wafa-suffice": PARA("waqa", lambda s: s.replace("ق", "ف"), "مِنْ بَابِ ضَرَبَ يَضْرِبُ — لَفِيفٌ مَفْرُوقٌ", "فَعَلَ يَفْعِلُ",
                      "وَفَى الشَّيْءُ يَفِي وَفَاءً: تَمَّ وَكَثُرَ، وَوَفَى بِهِ: كَفَاهُ — لَفِيفٌ مَفْرُوقٌ مِثْلُ وَقَى يَقِي.", masdar="وَفَاء", ismMaful="مَوْفِيّ"),
}
NEW_GLOSS = {
 "zayd-ibn-haritha": NP("زَيْد", "Zayd ibn Ḥāritha al-Kalbī, the Companion — the Prophet's freedman, for a time called Zayd ibn Muḥammad", "Zeyd b. Hârise el-Kelbî, sahâbî — Peygamber'in âzatlısı; bir süre «Zeyd b. Muhammed» diye çağrıldı", level=2),
 "haritha-ibn-shurahil": NP("حَارِثَة", "Ḥāritha ibn Shurāḥīl al-Kalbī — the father of Zayd ibn Ḥāritha", "Hârise b. Şürahîl el-Kelbî — Zeyd b. Hârise'nin babası", level=2),
 "kab-ibn-shurahil": NP("كَعْب", "Kaʿb ibn Shurāḥīl — Ḥāritha's brother, the uncle of Zayd ibn Ḥāritha", "Ka'b b. Şürahîl — Hârise'nin kardeşi, Zeyd b. Hârise'nin amcası", level=2),
 "shurahil": NP("شُرَاحِيل", "Shurāḥīl — the father of Ḥāritha (Zayd ibn Ḥāritha's grandfather)", "Şürahîl — Hârise'nin babası (Zeyd b. Hârise'nin dedesi)", level=3),
 "nafar-group": NN("نَفَر", "ن ف ر", "a band of men (from three to ten)", "(üç ile on arası) erkeklerden oluşan topluluk", level=3),
 "fildha": NN("فِلْذَة", "ف ل ذ", "a piece cut off (of liver, of gold); فِلْذَةُ الْكَبِدِ: one's own child", "kesilmiş parça; fildetü'l-kebid: ciğerparesi, evlat", level=4),
 "kabid": NN("كَبِد", "ك ب د", "the liver; the inmost self", "karaciğer; insanın içi, yüreği", level=3),
 "ani-captive": NN("عَانٍ", "ع ن و", "a captive (الْعَانِي: الْأَسِيرُ)", "esir", level=5),
 "wayh": NN("وَيْح", "و ي ح", "woe! — a word of pity and reproach (وَيْحَكَ: woe to you)", "yazık! — acıma ve sitem sözü (veyhake: yazık sana)", level=4),
 "ibta": NN("إِبْطَاء", "ب ط أ", "slowness, delay (masdar of أَبْطَأَ, Form IV)", "gecikme, ağır davranma (ebta'e'nin masdarı)", level=3),
 "aghadhdha": NV("أَغَذَّ", "غ ذ ذ", "IV", "to hasten; أَغَذَّ السَّيْرَ: to press on with the journey", "acele etmek; yürüyüşü hızlandırmak", level=5),
 "fada-ransom": NV("فَادَى", "ف د ي", "III", "to release (a captive) for a ransom, to ransom", "(esiri) fidye alarak salıvermek, fidye ile kurtarmak", level=4),
 "wafa-suffice": NV("وَفَى", "و ف ي", "I", "to be enough, to suffice (وَفَى بِهِ); to be complete", "yetmek, yeterli olmak (vefâ bihî); tam olmak", level=3),
}
GLOSS_HERE = {
 "muhammad": ("Muḥammad ibn ʿAbd Allāh — the Prophet, here before his mission", "Muhammed b. Abdullah — Peygamber, burada nübüvvetten önce"),
 "abd": ("a servant, a slave; in names, عَبْدُ اللهِ, عَبْدُ الْمُطَّلِبِ", "kul, köle; isimlerde Abdullah, Abdülmuttalib"),
 "qasada": ("to head for, to make for (a place); to intend", "(bir yere) yönelmek; kastetmek"),
 "atiq-noble": ("old, ancient; noble — الْبَيْتُ الْعَتِيقُ: the Ancient House, the Kaʿba", "eski, kadîm; asil — el-Beytü'l-atîk: Kâbe"),
 "mansik": ("a rite; a place of rite or sacrifice — مَنَاسِكُ الْحَجِّ: the rites of the pilgrimage", "ibadet, kurban yeri — menâsikü'l-hac: haccın menâsiki"),
 "dar": ("a dwelling, an abode; a people's home (pl. دِيَار)", "ev, yurt (çoğ. diyâr)"),
 "jar": ("a neighbour (pl. جِيرَان)", "komşu (çoğ. cîrân)"),
 "fakka": ("to undo, to loose; فَكَّ الْعَانِيَ: to free the captive", "çözmek; esiri kurtarmak"),
 "manna": ("to grant a favour (مَنَّ عَلَيْهِ: to be gracious to him)", "lütufta bulunmak (menne aleyh)"),
 "mada": ("to go, to go on one's way; (of time) to pass", "gitmek, yoluna devam etmek; (zaman) geçmek"),
}
OURS = {N("فِلْذَةَ"): ("فَلِذَةَ", "the vowels of the fāʾ and the lām"), N("الْكَبِدِ"): ("الكَبِدِ", "the sukūn of the article"), N("فَقَالَا"): ("فَقَالا", "the fatḥa on the lām")}
MANIFEST = manifest(SLUG, 3, {"ar": "بَلْ أُقِيمُ مَعَكَ", "en": "Rather, I will stay with you", "tr": "Bilakis, senin yanında kalırım"},
  {"ar": "زَيْدُ بْنُ حَارِثَةَ", "en": "Zayd ibn Ḥāritha chooses", "tr": "Zeyd b. Hârise'nin tercihi"},
  ("Zayd ibn Ḥāritha («زيد بن حارثة»)", "Zeyd b. Hârise («زيد بن حارثة»)", "زيد بن حارثة"),
  ("printed pp. 213–214 (Shamela pp. 208–209)", "matbû s. 213–214 (Şâmile s. 208–209)", "ص ٢١٣–٢١٤ (الشَّامِلَةُ ص ٢٠٨–٢٠٩)"),
  ("two consecutive sections of the book, whole: «وَفِي مَوْسِمٍ مِنْ مَوَاسِمِ الْحَجِّ …» to «… بِمَا سَمِعُوا.» and «فَمَا أَسْرَعَ أَنْ أَعَدَّ حَارِثَةُ رَاحِلَتَهُ …» to «… يُفَارِقُهُ أَبَدًا.», in three chapters (the first section; the second up to the father's «لَقَدْ أَنْصَفْتَ …»; the choice)",
   "kitabın art arda iki kısmı, tam olarak: «وَفِي مَوْسِمٍ مِنْ مَوَاسِمِ الْحَجِّ …» – «… بِمَا سَمِعُوا.» ve «فَمَا أَسْرَعَ أَنْ أَعَدَّ حَارِثَةُ رَاحِلَتَهُ …» – «… يُفَارِقُهُ أَبَدًا.»; üç bölüm (ilk kısım; ikincisi babanın «لَقَدْ أَنْصَفْتَ …» sözüne kadar; tercih)",
   "قِسْمَانِ مُتَتَالِيَانِ مِنَ الْكِتَابِ بِتَمَامِهِمَا فِي ثَلَاثَةِ فُصُولٍ"),
  ours=[("«فِلْذَةَ» (s5): kasra on the fāʾ and sukūn on the lām (the e-text has فَلِذَةَ, which is no word; the lexicon's word is الْفِلْذَةُ «the piece cut off», فِلْذَةُ الْكَبِدِ «one's child»)",
         "«فِلْذَةَ» (s5): fâda kesre, lâmda sükûn (e-metinde فَلِذَةَ — böyle bir kelime yok; lügatteki kelime الْفِلْذَةُ «kesilmiş parça», فِلْذَةُ الْكَبِدِ «evlat»)",
         "كَسْرُ الْفَاءِ وَسُكُونُ اللَّامِ فِي «فِلْذَةَ»"),
        ("«الْكَبِدِ» (s5): the sukūn on the lām of the article (the e-text has الكَبِدِ, the mark left off)", "«الْكَبِدِ» (s5): harf-i tarif lâmında sükûn (e-metinde الكَبِدِ, işaret konmamış)", "سُكُونُ لَامِ «الْكَبِدِ»"),
        ("«فَقَالَا» (s12): the fatḥa on the lām (the e-text has فَقَالا, the mark left off; it writes «فَقَالَا» in s14 and s17)", "«فَقَالَا» (s12): lâmda fetha (e-metinde فَقَالا, işaret konmamış; s14 ve s17'de «فَقَالَا» yazar)", "فَتْحَةُ اللَّامِ فِي «فَقَالَا»")],
  kept=[("«يَا بْنَ عَبْدِ الْمُطَّلِبِ» (s8) with ابن written without its alif after the call", "«يَا بْنَ عَبْدِ الْمُطَّلِبِ» (s8), nidâdan sonra ibn elifsiz", "«يَا بْنَ» بِلَا أَلِفٍ"),
        ("the print's round brackets around the Prophet's words (s11, s13, s15–16, s18, s20), its dashes (shown as —), «…» and «؟!.»", "baskının Peygamber'in sözlerini çevreleyen yuvarlak parantezleri (s11, s13, s15–16, s18, s20), çizgileri (— olarak), «…» ve «؟!.»", "عَلَامَاتُ التَّرْقِيمِ")],
  hoca=[("«فِلْذَةَ» — the vowels are ours, against the e-text's فَلِذَةَ", "«فِلْذَةَ» — harekeler bizim; e-metin فَلِذَةَ"),
        ("«شُرَاحِيلَ» — barred from tanwin as the e-text vowels it (fatḥa in jarr), for the reason Ibn ʿAqīl gives with this very name («كَشَرَاحِيلَ», ʿalamiyya and likeness to the foreign); but he vowels its shīn with fatḥa (the furthest-plural pattern) where the e-text has ḍamma «شُ» — the e-text's ḍamma is kept", "«شُرَاحِيلَ» — e-metnin harekesiyle gayr-i munsarif (cerde fetha), İbn Akîl'in tam bu isimle verdiği sebeple (alemiyet ve ucmete benzerlik); fakat o şîni fethalı okur (müntehe'l-cumû' vezni), e-metinde ise dammeli «şu» — e-metnin dammesi korundu"),
        ("«وَفِيمَا كَانُوا يَطُوفُونَ … إِذَا هُمْ بِزَيْدٍ»: مَا read as the masdar-maker and the phrase hung on the surprise in إِذَا (the way بَيْنَمَا … إِذَا is parsed)", "«وَفِيمَا كَانُوا يَطُوفُونَ … إِذَا هُمْ بِزَيْدٍ»: «mâ» masdariyye okundu ve câr-mecrûr «izâ»daki ansızınlığa bağlandı (بَيْنَمَا … إِذَا gibi)"),
        ("«وَجْهًا لِوَجْهٍ» read as a ḥāl taken as derived («facing»), like «كَلَّمْتُهُ فَاهُ إِلَى فِيَّ»", "«وَجْهًا لِوَجْهٍ» müştak te'vîliyle hâl okundu («karşı karşıya»), «كَلَّمْتُهُ فَاهُ إِلَى فِيَّ» gibi"),
        ("«وَحَمَلَ …» and «وَصَحِبَ …» conjoined to «أَعَدَّ» inside the wonder «فَمَا أَسْرَعَ أَنْ …» (a fresh narrative is the other reading)", "«وَحَمَلَ …» ve «وَصَحِبَ …» taaccüb içindeki «أَعَدَّ»ye ma'tûf okundu (yeni bir anlatım da olabilir)"),
        ("«وَهَلْ لَكُمَا فِيمَا هُوَ خَيْرٌ …»: the mubtadaʾ is unsaid («رَغْبَةٌ»), as in «هَلْ لَكَ إِلَى أَنْ تَزَكَّى»", "«وَهَلْ لَكُمَا فِيمَا هُوَ خَيْرٌ …»: mübtedâ mahzûf («رَغْبَةٌ»), «هَلْ لَكَ إِلَى أَنْ تَزَكَّى» gibi"),
        ("«مَا يَفِي بِهِ» — the هِ read as the son (enough for his ransom)", "«مَا يَفِي بِهِ» — «hi» oğula (fidyesine yetecek) döndürüldü")],
  cuts=[("s1/s2 at «،» after «زَيْدٍ», s2/s3 at «،» after «لِوَجْهٍ», s3/s4 at «،» after «وَسَأَلَهُمْ», s5/s6 at «،» after «الْعَيْنِ», s15/s16 at «؛» inside the Prophet's words",
         "s1/s2 «زَيْدٍ»den sonraki «،»de, s2/s3 «لِوَجْهٍ»den sonraki «،»de, s3/s4 «وَسَأَلَهُمْ»den sonraki «،»de, s5/s6 «الْعَيْنِ»den sonraki «،»de, s15/s16 Peygamber'in sözü içindeki «؛»de", "")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW_GLOSS, MANIFEST, GLOSS_HERE, V_NEW=V_NEW, pages=range(208, 210), OURS=OURS)
