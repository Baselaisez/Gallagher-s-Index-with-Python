"""al-Nadwī, al-Sīra al-Nabawiyya — chapter 139: «إسلام خديجة رضي الله عنها وأخلاقها», Shamela p. 174, printed p. 183: the whole
section under the editor's bracketed heading (the heading not shown) — Khadīja believed, the first to believe, and stood by him.
«وآمنت به خديجة …» to «… وتهوّن عليه أمر الناس.» v373-SRC, round 7."""
from sira_common import *
import json as _json

N_ = 139
TITLE = {"ar": "إِسْلَامُ خَدِيجَةَ رَضِيَ اللهُ عَنْهَا وَأَخْلَاقُهَا",
         "en": "Khadīja's Islam (may Allah be pleased with her) and Her Character",
         "tr": "Hz. Hatice'nin (radıyallâhu anhâ) Müslüman Oluşu ve Ahlâkı"}
META = {"pages": "183", "en": "Khadīja believed in him — the first to believe in Allah and His Messenger — and stood by him, supporting him, making him firm, easing his burden and making light for him what people did (s1–s2)",
        "tr": "Hz. Hatice ona iman etti — Allah'a ve Resûlüne ilk iman eden oydu — ve onun yanında durdu; ona destek oldu, onu sebatlı kıldı, yükünü hafifletti ve insanların tavrını ona kolaylaştırdı (s1–s2)"}
KH = ("خَدِيجَةَ", "Khadīja", "Hatice")
NB = ("النَّبِيِّ", "the Prophet", "Peygamber")
HOCA = [("ch. 139 s2: «وَكَانَتْ بِجِوَارِهِ، تُؤَازِرُهُ، وَتُثَبِّتُهُ …» — «بِجِوَارِهِ» read as the predicate of «كَانَ» and «تُؤَازِرُهُ» with the clauses conjoined to it as further predicates; a ḥāl is also read",
         "Bölüm 139 s2: «ve kânet bi-civârihî, tüâziruhû, ve tüsebbituhû …» — «bi-civârihî» kâne'nin haberi, «tüâziruhû» ve ona ma'tûf cümleler diğer haberler okundu; hâl okunuşu da var")]
LEFT = []
def V_SHE(full, lex, g, en, tr, form, pre=("wa",), enc="هُ", first=False):
    """تُؤَازِرُهُ / وَتُثَبِّتُهُ … — a present in raf', the hidden «she», «him» its object (or, enc=None, no object)"""
    w = ("الْوَاوُ عَاطِفَةٌ، وَ", "The waw conjoins; ", "Vâv atıf; ") if pre else ("", "", "")
    o = ("، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ يَعُودُ عَلَى النَّبِيِّ", "; «him» (the Prophet) its object", "; «hû» (Peygamber) mef'ûl") if enc else ("", "", "")
    k = (" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ خَبَرٌ ثَانٍ لِـ«كَانَ»", "; the clause is a second predicate of kāna", "; cümle kâne'nin ikinci haberi") if first else (" — وَالْجُمْلَةُ مَعْطُوفَةٌ عَلَيْهَا", "; conjoined to it", "; ona ma'tûf")
    stem = N(full)[2:] if pre else N(full)
    return T(full, lex, "verb", [form, "mudari-marfu", "kana-wa-akhawatuha", *g] + (["maful-bihi"] if enc else []),
             w[0] + "فِعْلٌ مُضَارِعٌ مَرْفُوعٌ بِالضَّمَّةِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هِيَ" + o[0] + k[0] + ".",
             w[1] + "«" + en + "», a present verb in raf'; its doer the hidden «she»" + o[1] + k[1] + ".", w[2] + "«" + tr + "» merfû muzâri; fâili gizli «hiye»" + o[2] + k[2] + ".",
             segs=([("وَ", "wa", "conj")] if pre else []) + ([(stem[:-2], lex, "verb"), ("هُ", "pron-3ms", "pron")] if enc else [(stem, lex, "verb")]))
S = [
 SEN(1, "And Khadīja believed in him; she was the first who believed in Allah and His Messenger;", "Hz. Hatice ona iman etti; Allah'a ve Resûlüne ilk iman eden oydu;",
 [T("وَآمَنَتْ", "amana", "verb", ["form-iv-verbs", "mahmuz-verbs"], "الْوَاوُ اسْتِئْنَافِيَّةٌ، وَآمَنَ فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالتَّاءُ لِلتَّأْنِيثِ، وَفَاعِلُهُ بَعْدَهُ — وَأَصْلُهُ: أَأْمَنَ، قُلِبَتِ الْهَمْزَةُ الثَّانِيَةُ أَلِفًا.",
    "The waw opens a fresh sentence; «believed», a past verb (Form IV), the ta of the feminine; its doer follows — from أَأْمَنَ: the second hamza became alif.", "Vâv isti'nâfiyye; «iman etti» mâzî (IV. bâb), te'nîs tâsı; fâili sonra gelir — aslı «e'mene»: ikinci hemze elife döndü.", pre=("wa",)),
  JP("بِهِ", "bi", "هِ", ("آمَنَتْ", "believed", "âmenet"), NB, "in him", "ona"),
  T("خَدِيجَةُ", "khadija", "propn", ["fail", "mamnu-min-sarf"], "فَاعِلٌ مَرْفُوعٌ بِالضَّمَّةِ بِلَا تَنْوِينٍ لِأَنَّهُ مَمْنُوعٌ مِنَ الصَّرْفِ لِلْعَلَمِيَّةِ وَالتَّأْنِيثِ.",
    "The doer, in raf' without tanwin (a diptote: a feminine proper name): «Khadīja».", "Fâil, tenvinsiz merfû (alemiyyet ve te'nîs: gayr-i munsarif): «Hatice».", p="،"),
  T("فَكَانَتْ", "kana", "verb", ["kana-wa-akhawatuha", "hollow-verbs"], "الْفَاءُ عَاطِفَةٌ، وَكَانَ فِعْلٌ مَاضٍ نَاقِصٌ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالتَّاءُ لِلتَّأْنِيثِ، وَاسْمُهَا ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هِيَ، يَعُودُ عَلَى خَدِيجَةَ.",
    "The fa conjoins; the defective past verb «was», the ta of the feminine; its noun the hidden «she» (Khadīja).", "Fâ atıf; nâkıs mâzî «idi», te'nîs tâsı; ismi gizli «hiye» (Hatice).", pre=("fa",)),
  T("أَوَّلَ", "awwal", "noun", ["kana-wa-akhawatuha", "idafa-definiteness"], "خَبَرُ «كَانَ» مَنْصُوبٌ بِالْفَتْحَةِ، مُضَافٌ.", "The predicate of kāna, in nasb, annexed: «the first (of)».", "Kâne'nin haberi, mansûb, muzâf: «ilki»."),
  T("مَنْ", "man-mawsula", "pron", ["ism-mawsul", "idafa-definiteness"], "اسْمٌ مَوْصُولٌ بِمَعْنَى «الَّذِي» مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ.", "«Who» (= the one who), a relative noun, built, in the seat of jarr as the second term.", "«Men» ism-i mevsûl, mebnî, mahallen mecrûr muzâfun ileyh."),
  T("آمَنَ", "amana", "verb", ["form-iv-verbs", "mahmuz-verbs"], "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى «مَنْ» — وَالْجُمْلَةُ صِلَةُ «مَنْ» لَا مَحَلَّ لَهَا.",
    "A past verb «believed»; its doer the hidden «he» (who, by its word) — the ṣila of man, with no seat.", "Mâzî «iman etti»; fâili gizli «hüve» («men», lafzına göre) — «men»in sılası, mahalli yoktur."),
  T("بِاللهِ", "bi", "prep", ["huruf-jarr"], "الْبَاءُ حَرْفُ جَرٍّ، وَلَفْظُ الْجَلَالَةِ مَجْرُورٌ بِالْبَاءِ وَعَلَامَةُ جَرِّهِ الْكَسْرَةُ" + J("بِـ«آمَنَ»") + ".",
    "The ba, a jarr letter; the name of Allah in jarr — the phrase hangs on «believed».", "Bâ cer harfi; lafza-i celâl mecrûr — câr-mecrûr «âmene»ye müteallik.", segs=[("بِ", "bi", "prep"), ("اللهِ", "allah", "propn")]),
  T("وَبِرَسُولِهِ", "bi", "prep", ["huruf-jarr", "atf-nasaq", "al-bariz-al-muttasil"], "الْوَاوُ عَاطِفَةٌ، وَالْبَاءُ حَرْفُ جَرٍّ، وَرَسُولِ مَجْرُورٌ بِالْبَاءِ، مُضَافٌ، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ يَعُودُ عَلَى اللهِ — وَالْجَارُّ وَالْمَجْرُورُ مَعْطُوفٌ عَلَى «بِاللهِ».",
    "The waw conjoins; the ba, a jarr letter; «His Messenger» in jarr, annexed to «His» (Allah) — the phrase is conjoined to «in Allah».", "Vâv atıf; bâ cer harfi; «Resûl» mecrûr, «hû»ya (Allah) muzâf — câr-mecrûr «billâhi»ye ma'tûf.",
    p="،", segs=[("وَ", "wa", "conj"), ("بِ", "bi", "prep"), ("رَسُولِ", "rasul", "noun"), ("هِ", "pron-3ms", "pron")])]),
 SEN(2, "and she was at his side, supporting him, making him firm, lightening his load and making light for him what people did.", "ve onun yanındaydı; ona destek olur, onu sebatlı kılar, yükünü hafifletir ve insanların tavrını ona kolaylaştırırdı.",
 [T("وَكَانَتْ", "kana", "verb", ["kana-wa-akhawatuha", "hollow-verbs", "atf-nasaq"], "الْوَاوُ عَاطِفَةٌ، وَكَانَ فِعْلٌ مَاضٍ نَاقِصٌ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالتَّاءُ لِلتَّأْنِيثِ، وَاسْمُهَا ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هِيَ، يَعُودُ عَلَى خَدِيجَةَ.",
    "The waw conjoins; the defective past verb «was», the ta of the feminine; its noun the hidden «she» (Khadīja).", "Vâv atıf; nâkıs mâzî «idi», te'nîs tâsı; ismi gizli «hiye» (Hatice).", pre=("wa",)),
  T("بِجِوَارِهِ", "bi", "prep", ["huruf-jarr", "kana-wa-akhawatuha", "al-bariz-al-muttasil"], "الْبَاءُ حَرْفُ جَرٍّ، وَجِوَارِ مَجْرُورٌ بِالْبَاءِ وَعَلَامَةُ جَرِّهِ الْكَسْرَةُ، مُضَافٌ، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ يَعُودُ عَلَى النَّبِيِّ" + J("بِمَحْذُوفٍ خَبَرِ «كَانَ»") + ".",
    "The ba, a jarr letter; «his side» in jarr, annexed to «his» (the Prophet) — the phrase stands for an omitted predicate of kāna: «at his side».", "Bâ cer harfi; «civâr» mecrûr, «hû»ya (Peygamber) muzâf — câr-mecrûr kâne'nin mahzûf haberine müteallik: «yanında».",
    p="،", pre=("bi",), enc="هِ", s="jiwar", spos="noun"),
  V_SHE("تُؤَازِرُهُ", "azara-iii", ["mahmuz-verbs"], "supports him", "destek olur", "form-iii-verbs", pre=(), first=True),
  V_SHE("وَتُثَبِّتُهُ", "thabbata", [], "makes him firm", "sebatlı kılar", "form-ii-verbs"),
  V_SHE("وَتُخَفِّفُ", "khaffafa", ["doubled-verbs"], "lightens", "hafifletir", "form-ii-verbs", enc=None),
  JP("عَنْهُ", "an", "هُ", ("تُخَفِّفُ", "lightens", "tuhaffifu"), NB, "for him", "ondan", p="،"),
  V_SHE("وَتُهَوِّنُ", "hawwana", ["hollow-verbs"], "makes light", "kolaylaştırır", "form-ii-verbs", enc=None),
  JP("عَلَيْهِ", "ala", "هِ", ("تُهَوِّنُ", "makes light", "tühevvinu"), NB, "for him", "ona"),
  T("أَمْرَ", "amr", "noun", ["maful-bihi", "idafa-definiteness"], "مَفْعُولٌ بِهِ مَنْصُوبٌ بِالْفَتْحَةِ، مُضَافٌ.", "The object, in nasb, annexed: «the matter (of)».", "Mef'ûlün bih, mansûb, muzâf: «işi»."),
  T("النَّاسِ", "nas", "noun", ["idafa-definiteness"], "مُضَافٌ إِلَيْهِ مَجْرُورٌ بِالْكَسْرَةِ.", "The second term, in jarr: «people».", "Muzâfun ileyh, mecrûr: «insanlar».", p=".")]),
]
# the punctuation the print sets between the verbs
for t in S[1]["tokens"]:
    if t["surface"]["full"] in ("تُؤَازِرُهُ", "وَتُثَبِّتُهُ"): t["punctAfter"] = "،"
NEW = {"azara-iii": NV("آزَرَ", "أ ز ر", "III", "to support, to stand by (someone) (آزَرَهُ يُؤَازِرُهُ)", "desteklemek, yanında durmak", level=4),
       "hawwana": NV("هَوَّنَ", "ه و ن", "II", "to make light, to make easy (هَوَّنَ عَلَيْهِ الْأَمْرَ)", "hafifletmek, kolaylaştırmak", level=4)}
def _stored(key, pkg):
    return _json.loads(_json.dumps(_json.loads((ROOT / "content/samples" / pkg / "morphology.json").read_text(encoding="utf-8"))["verbs"][key], ensure_ascii=False))
_az = _stored("akhadha-iii", "al-usul-al-munifa")
for _c in ("mazi", "mudari", "amr", "mansub", "majzum", "majzum2", "majhulMazi", "majhulMudari"):
    _f = lambda x: x.replace("خ", "ز").replace("ذ", "ر")
    _az[_c] = [_f(x) for x in _az[_c]] if isinstance(_az[_c], list) else _f(_az[_c])
_az.update({"masdar": "مُؤَازَرَة", "ismFail": "مُؤَازِر", "ismMaful": "مُؤَازَر", "note": "آزَرَهُ يُؤَازِرُهُ مُؤَازَرَةً: عَاوَنَهُ وَقَوَّاهُ — مَهْمُوزُ الْفَاءِ عَلَى فَاعَلَ."})
assert _az["mazi"][0] == "آزَرَ" and _az["mudari"][0] == "يُؤَازِرُ" and _az["majhulMazi"] == "أُوزِرَ", (_az["mazi"][:2], _az["majhulMazi"])
V = {"azara-iii": _az,
     "hawwana": SG.derived(SG.B2, SG.W2, "ُ", "هَوَّن", "هَوِّن", "هَوِّن", "تَهْوِين", "مُهَوِّن", "مُهَوَّن", "هُوِّنَ", "يُهَوَّنُ", "هَوَّنَ عَلَيْهِ الْأَمْرَ: سَهَّلَهُ وَخَفَّفَهُ — مُتَعَدٍّ.")}
GLOSS_HERE = {"khaffafa": ("to lighten, to ease (خَفَّفَ عَنْهُ); (grammar) to drop the shadda of إِنَّ / أَنَّ", "hafifletmek («haffefe anhu»); (nahiv) inne / enne'nin şeddesini kaldırmak")}
