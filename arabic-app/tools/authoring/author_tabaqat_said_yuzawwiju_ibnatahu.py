"""Author content/samples/tabaqat-said-yuzawwiju-ibnatahu — «ابْنَةُ سَعِيدِ بْنِ الْمُسَيَّبِ», the shelf «مِنَ الطَّبَقَاتِ الْكُبْرَى» (v371-A, batch 2).

RECEIVED TEXT: Ibn Saʿd, al-Ṭabaqāt al-kubrā (ed. ʿAṭā; Shamela 1686), the Successors, Saʿīd ibn al-Musayyib's entry, vol. 5 pp. 104–105 (Shamela
pp. 1532–1533): ʿImrān al-Khuzāʿī's khabar whole, isnād included — «حدثنا محمد بن سعد» … «ثم بنى بها.». Imported verbatim in v371-I.
The exact passage: research/sources/tabaqat-said-yuzawwiju-ibnatahu-src.txt. No correction. Every vowel is ours. The e-text's «صلى» (the command
to a woman) is written صَلِّي and its «إلي» إِلَيَّ — the same letters, ى and ي being one letter in the e-text (the v358-T precedent, «على» → عَلَيَّ).
Run: python3 tools/authoring/author_tabaqat_said_yuzawwiju_ibnatahu.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from imports371_common import *
from tabaqat_common import _lc

SLUG = "tabaqat-said-yuzawwiju-ibnatahu"
AKH = H("بِـ«أَخْبَرَنَا»", "«told us»", "«ahberanâ»ya")
SA = ("سَعِيدِ بْنِ الْمُسَيّبِ", "Saʿīd ibn al-Musayyib", "Saîd b. el-Müseyyeb")
BT = ("ابْنَتِهِ", "his daughter", "kızı")
SH = ("الشَّابِّ", "the young man", "genç")
UM = ("أُمِّ الشَّابِّ", "the young man's mother", "gencin annesi")
IMR = ("عِمْرَانَ الْخُزَاعِيِّ", "ʿImrān al-Khuzāʿī", "İmrân el-Huzâî")
MUSAYYIB_NOTE = (" — وَتُرِكَتْ حَرَكَةُ يَائِهِ: يُقَالُ الْمُسَيَّبُ وَالْمُسَيِّبُ، وَيُرْوَى أَنَّ سَعِيدًا كَانَ يَكْرَهُ الْفَتْحَ",
                 " — the vowel of its ya is left: al-Musayyab and al-Musayyib are both said, and Saʿīd is reported to have disliked the fatḥa",
                 " — yâsının harekesi bırakıldı: Müseyyeb ve Müseyyib ikisi de söylenir; Saîd'in fethayı sevmediği rivayet edilir")
RAK = lambda p=None: NOUN("رَكْعَتَيْنِ", "raka", "maful", sign="du", note=(" — مُثَنَّى رَكْعَةٍ", " — dual of rakʿa", " — rek'at'ın tesniyesi"), p=p)
def SHE_PAST(full, lex, stem, en_stem, tr_stem, g, cl=("", "", ""), pre=(), enc=None, encref=None, hid_ref=None, p=None, doer_after=False):
    """a defective (alif-final) past verb with the ta of the feminine: the alif dropped before it (صَلَّتْ، رَأَتْ)"""
    pa = "الْفَاءُ عَاطِفَةٌ، وَ" + stem + " " if pre == ("fa",) else ""
    pe = "The fa conjoins; " if pre == ("fa",) else ""
    pt = "Fâ atıf; " if pre == ("fa",) else ""
    ea = ("، وَ" + PRON_AR.get(enc, "") + " ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ" + ((" يَعُودُ عَلَى " + encref[0]) if encref else "")) if enc else ""
    ee = ("; the attached pronoun (" + encref[1] + ") is its object" if encref else "; the attached pronoun is its object") if enc else ""
    et = ("; bitişik zamir (" + encref[2] + ") mef'ûl" if encref else "; bitişik zamir mef'ûl") if enc else ""
    r = hid_ref or ("", "", "")
    da = ("، وَالْفَاعِلُ بَعْدَهُ", "; its doer follows", "; fâili sonra gelir") if doer_after else None
    segs = ([seg("فَ", "fa", "conj")] if pre == ("fa",) else []) + [seg(stem, lex, "verb")] + ([seg(enc, PRON[enc], "pron")] if enc else [])
    return tok(full, lex, "verb", g,
        pa + "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ الْمُقَدَّرِ عَلَى الْأَلِفِ الْمَحْذُوفَةِ لِالْتِقَاءِ السَّاكِنَيْنِ، وَالتَّاءُ لِلتَّأْنِيثِ" + ea
        + (da[0] if da else "، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هِيَ" + (("، يَعُودُ عَلَى " + r[0]) if r[0] else "")) + cl[0] + ".",
        _lc(pe, en_stem + ", a past verb built on a fatḥa estimated on the alif, dropped where two quiescent letters met; the ta marks the feminine" + ee
            + (da[1] if da else "; its doer is the hidden «she»" + ((" (" + r[1] + ")") if r[1] else "")) + cl[1] + "."),
        pt + tr_stem + " — iki sâkin karşılaşınca düşen elif üzerinde takdîrî fetha üzere mebnî mâzî; tâ te'nîs içindir" + et
        + (da[2] if da else "; fâili gizli «hiye»" + ((" (" + r[2] + ")") if r[2] else "")) + cl[2] + ".", segments=segs, punct=p)
TITLES = [{"ar": "ابْنَةُ سَعِيدِ بْنِ الْمُسَيّبِ", "en": "The daughter of Saʿīd ibn al-Musayyib", "tr": "Saîd b. el-Müseyyeb'in kızı"}]
S1 = [
 SEN(1, "Muḥammad ibn Saʿd told us; he said: ʿAmr ibn ʿĀṣim told us; he said: Sallām ibn Miskīn told us; he said: ʿImrān ibn ʿAbd Allāh al-Khuzāʿī told us; he said:",
     "Bize Muhammed b. Sa'd anlattı; dedi ki: Bize Amr b. Âsım haber verdi; dedi ki: Bize Sellâm b. Miskîn haber verdi; dedi ki: Bize İmrân b. Abdullah el-Huzâî haber verdi; dedi ki:",
 [VERB("حَدَّثَنَا", "haddatha", "m", form="form-ii-verbs", enc="نَا", doer_after=True,
       note=(" — وَالْقَائِلُ رَاوِي الْكِتَابِ عَنِ ابْنِ سَعْدٍ", " — the speaker is the book's transmitter from Ibn Saʿd", " — söyleyen, kitabı İbn Sa'd'dan rivayet eden râvi")),
  NAME("مُحَمَّدُ", "muhammad", "fail", note=NT), BN("raf", ("مُحَمَّدُ", "Muḥammad", "Muhammed")), NAME("سَعْدٍ", "sad-name", "mi"),
  QALA_HID(("مُحَمَّدِ بْنِ سَعْدٍ", "Muḥammad ibn Saʿd", "Muhammed b. Sa'd")),
  ISNAD_AKHBARANA(), NAME("عَمْرُو", "amr-name", "fail", note=NT), BN("raf", ("عَمْرُو", "ʿAmr", "Amr")), NAME("عَاصِمٍ", "asim-name", "mi"),
  QALA_HID(("عَمْرِو بْنِ عَاصِمٍ", "ʿAmr ibn ʿĀṣim", "Amr b. Âsım")),
  ISNAD_AKHBARANA(), NAME("سَلَّامُ", "sallam-name", "fail", note=NT), BN("raf", ("سَلَّامُ", "Sallām", "Sellâm")), NAME("مِسْكِينٍ", "miskin-name", "mi"),
  QALA_HID(("سَلَّامِ بْنِ مِسْكِينٍ", "Sallām ibn Miskīn", "Sellâm b. Miskîn")),
  ISNAD_AKHBARANA(), NAME("عِمْرَانُ", "imran", "fail", dipt="nun"), BN("raf", ("عِمْرَانُ", "ʿImrān", "İmrân")), NOUN("عَبْدِ", "abd", "mi", mudaf=True), ALLAH_MI(),
  NOUN("الْخُزَاعِيُّ", "khuzai", "naat", "raf", of=("عِمْرَانُ", "ʿImrān", "İmrân"), note=(" — نِسْبَةٌ إِلَى خُزَاعَةَ", " — a nisba to Khuzāʿa", " — Huzâa'ya nisbet")),
  QALA_HID(IMR)]),
 SEN(2, "Saʿīd ibn al-Musayyib gave a daughter of his in marriage to a young man of Quraysh;",
     "Saîd b. el-Müseyyeb bir kızını Kureyş'ten bir gence nikâhladı;",
 [VERB("زَوَّجَ", "zawwaja", "m", form="form-ii-verbs", doer_after=True, cl=(" — وَالْجُمْلَةُ مَقُولُ الْقَوْلِ", "; the clause is what is said", "; cümle mekūlü'l-kavl")),
  NAME("سَعِيدُ", "said-name", "fail", note=NT), BN("raf", ("سَعِيدُ", "Saʿīd", "Saîd")), NAME("الْمُسَيّبِ", "musayyab", "mi", note=MUSAYYIB_NOTE),
  NOUN("بِنْتًا", "bint", "maful"),
  PRON_J("لَهُ", "li", "هُ", H("بِمَحْذُوفٍ نَعْتٍ لِـ«بِنْتًا»", "an omitted adjective of «a daughter»", "«binten»in mahzûf na'tına"), ref=SA),
  PREPT("مِنْ", "min", H("بِـ«زَوَّجَ»", "«gave in marriage»", "«zevvece»ye")), NOUN("شَابٍّ", "shabb", "majr"),
  PREPT("مِنْ", "min", H("بِمَحْذُوفٍ نَعْتٍ لِـ«شَابٍّ»", "an omitted adjective of «a young man»", "«şâbbin»in mahzûf na'tına")), NAME("قُرَيْشٍ", "quraysh", "majr", by="مِنْ", p="؛")]),
 SEN(3, "and when evening came for her, he said to her: Gather your clothes about you and follow me.",
     "akşam olunca ona dedi ki: Elbiseni üstüne topla ve beni takip et.",
 [PART("فَلَمَّا", "lamma", "ظَرْفٌ بِمَعْنَى «حِينَ» مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ، مُضَافٌ إِلَى الْجُمْلَةِ بَعْدَهُ، مُتَعَلِّقٌ بِجَوَابِهِ «قَالَ».",
       "«when», an adverb built on sukūn in the seat of nasb, annexed to the clause after it; it hangs on its answer, «said».",
       "«-ınca» anlamında zarf, sükûn üzere mebnî, mahallen mansûb; sonraki cümleye muzâf, cevabı «kâle»ye müteallik.", ["maful-fih"], pre=("fa",)),
  SHE_PAST("أَمْسَتْ", "amsa", "أَمْسَتْ", "«she reached the evening»", "«akşama girdi»", ["naqis-verbs", "form-iv-verbs"], hid_ref=BT,
           cl=(" — وَهُوَ هُنَا تَامٌّ بِمَعْنَى: دَخَلَتْ فِي الْمَسَاءِ؛ وَالْجُمْلَةُ فِي مَحَلِّ جَرٍّ بِإِضَافَةِ لَمَّا إِلَيْهَا", "; here complete, «she entered the evening»; the clause is in the seat of jarr, annexed to لَمَّا",
               "; burada tâm: «akşama girdi»; cümle «lemmâ»ya muzâfun ileyh, mahallen mecrûr")),
  QALA_HID(SA, p=None), PRON_J("لَهَا", "li", "هَا", H("بِـ«قَالَ»", "«said»", "«kâle»ye"), ref=BT, p=":"),
  tok("شُدِّي", "shadda", "verb", ["doubled-verbs", "al-bariz-al-muttasil"],
      "فِعْلُ أَمْرٍ مَبْنِيٌّ عَلَى حَذْفِ النُّونِ، وَيَاءُ الْمُخَاطَبَةِ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ فَاعِلٌ.",
      "An imperative built on dropping the nūn; the ya of the woman addressed is its doer, in the seat of raf'.",
      "Nûnun hazfi üzere mebnî emir; muhâtaba yâsı fâil, mahallen merfû.", segments=[seg("شُدِّ", "shadda", "verb"), seg("ي", "pron-2fs", "pron")]),
  PRON_J("عَلَيْكِ", "ala", "كِ", H("بِـ«شُدِّي»", "«gather»", "«şuddî»ye"), ref=BT),
  NOUN("ثِيَابَكِ", "thawb", "maful", enc="كِ", ref=BT, note=(" — جَمْعُ ثَوْبٍ", " — plural of thawb", " — sevb'in çoğulu")),
  tok("وَاتْبَعِينِي", "ittabaa", "verb", ["form-viii-verbs", "al-bariz-al-muttasil", "ya-al-mutakallim"],
      "الْوَاوُ عَاطِفَةٌ، وَاتْبَعِي فِعْلُ أَمْرٍ مَبْنِيٌّ عَلَى حَذْفِ النُّونِ، وَيَاءُ الْمُخَاطَبَةِ فَاعِلٌ، وَالنُّونُ لِلْوِقَايَةِ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ.",
      "The waw conjoins; «follow», an imperative built on dropping the nūn; the ya of the woman addressed is its doer, the nūn guards it, and the ya («me») is its object.",
      "Vâv atıf; «ittebi'î» nûnun hazfi üzere mebnî emir; muhâtaba yâsı fâil, nûn vikâye, yâ (beni) mef'ûl.",
      segments=[seg("وَ", "wa", "conj"), seg("اتْبَعِي", "ittabaa", "verb"), seg("نِي", "pron-1s", "pron")], punct=".")]),
 SEN(4, "He said: So she gathered her clothes about her; then he said to her: Pray two rakʿas.",
     "Dedi ki: O da elbisesini üstüne topladı; sonra ona: İki rek'at namaz kıl, dedi.",
 [QALA_HID(IMR, p=None), VERB("فَشَدَّتْ", "shadda", "mt", g=["doubled-verbs"], hid="هِيَ", ref=BT, pre=("fa",)),
  PRON_J("عَلَيْهَا", "ala", "هَا", H("بِـ«شَدَّتْ»", "«gathered»", "«şeddet»e"), ref=BT),
  NOUN("ثِيَابَهَا", "thawb", "maful", enc="هَا", ref=BT, p="،"),
  PART("ثُمَّ", "thumma", "حَرْفُ عَطْفٍ لِلتَّرْتِيبِ وَالتَّرَاخِي مَبْنِيٌّ عَلَى الْفَتْحِ.", "ثُمَّ «then», a conjunction of order with an interval.", "«Sümme» tertip ve terâhî için atıf harfi.", ["atf-nasaq"]),
  QALA_HID(SA, p=None), PRON_J("لَهَا", "li", "هَا", H("بِـ«قَالَ»", "«said»", "«kâle»ye"), ref=BT, p=":"),
  tok("صَلِّي", "salla", "verb", ["form-ii-verbs", "naqis-verbs", "al-bariz-al-muttasil"],
      "فِعْلُ أَمْرٍ مَبْنِيٌّ عَلَى حَذْفِ النُّونِ، وَيَاءُ الْمُخَاطَبَةِ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ رَفْعٍ فَاعِلٌ — وَفِي النَّصِّ الْإِلِكْتُرُونِيِّ «صلى» بِالْأَلِفِ الْمَقْصُورَةِ، فَكُتِبَ بِالْحُرُوفِ نَفْسِهَا.",
      "An imperative built on dropping the nūn; the ya of the woman addressed is its doer — the e-text writes «صلى» with alif maqṣūra, written here with the same letters.",
      "Nûnun hazfi üzere mebnî emir; muhâtaba yâsı fâil — e-metin «صلى» diye elif-i maksûre ile yazar, aynı harflerle yazıldı.",
      segments=[seg("صَلِّ", "salla", "verb"), seg("ي", "pron-2fs", "pron")]),
  RAK(p=".")]),
 SEN(5, "She prayed two rakʿas, and he too prayed two rakʿas.",
     "O iki rek'at kıldı; kendisi de iki rek'at kıldı.",
 [SHE_PAST("فَصَلَّتْ", "salla", "صَلَّتْ", "«she prayed»", "«kıldı»", ["form-ii-verbs", "naqis-verbs"], pre=("fa",), hid_ref=BT), RAK(p="،"),
  VERB("وَصَلَّى", "salla", "ma", form="form-ii-verbs", g=["naqis-verbs"], hid="هُوَ", ref=SA, pre=("wa",)),
  PART("هُوَ", "huwa", "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ تَوْكِيدٌ لِلضَّمِيرِ الْمُسْتَتِرِ فِي «صَلَّى».", "«he», a detached pronoun built on fatḥa, stressing the hidden pronoun of «prayed», in the seat of raf'.",
       "«Hüve» munfasıl zamir, «sallâ»daki gizli zamirin te'kîdi, mahallen merfû.", ["tawkid"], pos="pron"),
  RAK(p=".")]),
 SEN(6, "Then he sent for her husband, put her hand in his hand, and said: Go off with her.",
     "Sonra kocasına haber gönderdi, kızın elini onun eline koydu ve: Onu alıp götür, dedi.",
 [PART("ثُمَّ", "thumma", "حَرْفُ عَطْفٍ لِلتَّرْتِيبِ وَالتَّرَاخِي مَبْنِيٌّ عَلَى الْفَتْحِ.", "ثُمَّ «then», a conjunction of order with an interval.", "«Sümme» tertip ve terâhî için atıf harfi.", ["atf-nasaq"]),
  VERB("أَرْسَلَ", "arsala", "m", form="form-iv-verbs", hid="هُوَ", ref=SA),
  PREPT("إِلَى", "ila", H("بِـ«أَرْسَلَ»", "«sent»", "«ersele»ye")), NOUN("زَوْجِهَا", "zawj", "majr", enc="هَا", ref=BT, p="،"),
  VERB("فَوَضَعَ", "wadaa", "m", hid="هُوَ", ref=SA, pre=("fa",)), NOUN("يَدَهَا", "yad", "maful", enc="هَا", ref=BT),
  PREPT("فِي", "fi", H("بِـ«وَضَعَ»", "«put»", "«vada'a»ya")), NOUN("يَدِهِ", "yad", "majr", enc="هِ", ref=SH, p="،"),
  QALA_HID(SA, pre=("wa",)), VERB("انْطَلِقْ", "intalaqa", "amr", form="form-vii-verbs"),
  PRON_J("بِهَا", "bi", "هَا", H("بِـ«انْطَلِقْ»: انْطَلَقَ بِهِ ذَهَبَ بِهِ", "«go off»: انْطَلَقَ بِ to go off with", "«intalık»a: «intalaka bihî» onu alıp gitmek"), ref=BT, p=".")]),
 SEN(7, "He took her to his house, and when his mother saw her she said: Who is this?",
     "Onu evine götürdü; annesi onu görünce: Bu kim? dedi.",
 [VERB("فَذَهَبَ", "dhahaba", "m", hid="هُوَ", ref=SH, pre=("fa",)),
  PRON_J("بِهَا", "bi", "هَا", H("بِـ«ذَهَبَ»: ذَهَبَ بِهِ أَخَذَهُ مَعَهُ", "«went»: ذَهَبَ بِ to take along", "«zehebe»ye: «zehebe bihî» onu götürmek"), ref=BT),
  PREPT("إِلَى", "ila", H("بِـ«ذَهَبَ»", "«went»", "«zehebe»ye")), NOUN("مَنْزِلِهِ", "manzil", "majr", enc="هِ", ref=SH, p="،"),
  PART("فَلَمَّا", "lamma", "ظَرْفٌ بِمَعْنَى «حِينَ» مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ، مُضَافٌ إِلَى الْجُمْلَةِ بَعْدَهُ، مُتَعَلِّقٌ بِجَوَابِهِ «قَالَتْ».",
       "«when», an adverb built on sukūn in the seat of nasb, annexed to the clause after it; it hangs on its answer, «she said».",
       "«-ınca» anlamında zarf, sükûn üzere mebnî, mahallen mansûb; sonraki cümleye muzâf, cevabı «kâlet»e müteallik.", ["maful-fih"], pre=("fa",)),
  SHE_PAST("رَأَتْهَا", "raa", "رَأَتْ", "«she saw»", "«gördü»", ["naqis-verbs", "mahmuz-verbs", "al-bariz-al-muttasil"], enc="هَا", encref=BT, doer_after=True),
  NOUN("أُمُّهُ", "umm", "fail", enc="هُ", ref=SH, note=(" — وَالْجُمْلَةُ فِي مَحَلِّ جَرٍّ بِإِضَافَةِ لَمَّا إِلَيْهَا", " — the clause is in the seat of jarr, annexed to لَمَّا", " — cümle «lemmâ»ya muzâfun ileyh, mahallen mecrûr")),
  QALAT_HID(UM), MAN_Q(),
  HADHIHI("خَبَرٌ", "the khabar", "haber", p="؟")]),
 SEN(8, "He said: My wife, the daughter of Saʿīd ibn al-Musayyib; he gave her to me.",
     "Dedi ki: Karım, Saîd b. el-Müseyyeb'in kızı; onu bana verdi.",
 [QALA_HID(SH),
  NOUN("امْرَأَتِي", "imraa", "khabar", sign="ya", enc="ي", ref=SH, note=(" — لِمُبْتَدَإٍ مَحْذُوفٍ: هِيَ امْرَأَتِي", " — of an omitted mubtadaʾ: «she is my wife»", " — mahzûf mübtedânın: «o benim karım»")),
  NOUN("ابْنَةُ", "ibna-ant", "badal", "raf", mudaf=True, of=("امْرَأَتِي", "my wife", "karım")),
  NAME("سَعِيدِ", "said-name", "mi", note=NT), BN("jarr", ("سَعِيدِ", "Saʿīd", "Saîd")), NAME("الْمُسَيّبِ", "musayyab", "mi", note=MUSAYYIB_NOTE, p="،"),
  VERB("دَفَعَهَا", "dafaa", "m", enc="هَا", encref=BT, hid="هُوَ", ref=SA,
       cl=(" — وَالْجُمْلَةُ مُسْتَأْنَفَةٌ لَا مَحَلَّ لَهَا", "; a fresh clause, with no seat", "; yeni cümle, mahalli yoktur")),
  PRON_J("إِلَيَّ", "ila", "يَّ", H("بِـ«دَفَعَ» — وَفِي النَّصِّ الْإِلِكْتُرُونِيِّ «إلي»", "«gave» — the e-text writes «إلي»", "«defea»ya — e-metinde «إلي»"), ref=SH, p=".")]),
 SEN(9, "She said: Then my face is forbidden to your face if you go in to her before I have done for her the good things that are done for the women of Quraysh.",
     "Dedi ki: Kureyş kadınlarına yapılan güzel şeyleri ona yapmadan onunla gerdeğe girersen, yüzüm yüzüne haramdır.",
 [QALAT_HID(UM),
  PART("فَإِنَّ", "inna", "إِنَّ حَرْفُ تَوْكِيدٍ وَنَصْبٍ مُشَبَّهٌ بِالْفِعْلِ مَبْنِيٌّ عَلَى الْفَتْحِ — وَالْجُمْلَةُ مَقُولُ الْقَوْلِ.", "إِنَّ «indeed», which puts its noun in nasb — the sentence is what is said.",
       "«İnne» te'kîd ve nasb harfi — cümle mekūlü'l-kavl.", ["inna-wa-akhawatuha"], pre=("fa-isti",)),
  NOUN("وَجْهِي", "wajh", "isminna", sign="ya", enc="ي", ref=UM),
  PREPT("مِنْ", "min", H("بِـ«حَرَامٌ»", "«forbidden»", "«harâmun»a")), NOUN("وَجْهِكَ", "wajh", "majr", enc="كَ", ref=SH),
  NOUN("حَرَامٌ", "haram-fiqh", "khinna", note=(" — كِنَايَةٌ عَنِ الْقَطِيعَةِ: لَا أَرَاكَ وَلَا تَرَانِي", " — a way of saying «we are parted: I shall not see you, nor you me»", " — kesin ayrılık kinayesi: «ne ben seni görürüm ne sen beni»")),
  PART("إِنْ", "in-shartiyya", "حَرْفُ شَرْطٍ جَازِمٌ مَبْنِيٌّ عَلَى السُّكُونِ، وَجَوَابُهُ مَحْذُوفٌ دَلَّ عَلَيْهِ مَا قَبْلَهُ.", "إِنْ «if», the conditional particle that puts verbs in jazm; its answer is left out, what comes before showing it.",
       "«İn» câzim şart harfi; cevabı mahzûf, öncesi ona delâlet eder.", ["in-shartiyya"]),
  VERB("أَفْضَيْتَ", "afda", "mta", form="form-iv-verbs", g=["naqis-verbs"], note=(" — فِي مَحَلِّ جَزْمٍ فِعْلُ الشَّرْطِ", " — in the seat of jazm as the condition", " — şart fiili olarak mahallen meczûm")),
  PRON_J("إِلَيْهَا", "ila", "هَا", H("بِـ«أَفْضَيْتَ»", "«go in»", "«efdayte»ye"), ref=BT),
  PART("حَتَّى", "hatta", "حَرْفُ غَايَةٍ وَجَرٍّ، وَبَعْدَهُ «أَنْ» مُضْمَرَةٌ تَنْصِبُ الْمُضَارِعَ — وَالْمَصْدَرُ الْمُؤَوَّلُ مَجْرُورٌ بِـ«حَتَّى»، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«أَفْضَيْتَ».",
       "حَتَّى «until», a jarr letter with أَنْ understood after it, putting the verb in nasb; the phrase hangs on «go in».", "«Hattâ» gâye ve cer harfi; ardından gizli «en» muzâriyi nasbeder; câr-mecrûr «efdayte»ye müteallik.",
       ["ila-hatta-fi-wal-ba-fil-kafiya"]),
  VERB("أَصْنَعَ", "sanaa", "us", hid="أَنَا", ref=UM, note=(" — مَنْصُوبٌ بِأَنْ مُضْمَرَةٍ بَعْدَ «حَتَّى»", " — in nasb by أَنْ understood after حَتَّى", " — «hattâ»dan sonra gizli «en» ile mansûb")),
  PRON_J("بِهَا", "bi", "هَا", H("بِـ«أَصْنَعَ»", "«do»", "«asnea»ya"), ref=BT),
  NOUN("صَالِحَ", "salih-fit", "maful", mudaf=True, note=(" — مِنْ إِضَافَةِ الصِّفَةِ إِلَى الْمَوْصُوفِ: مَا يُصْنَعُ الصَّالِحَ", " — an adjective annexed to what it describes: «the good of what is done»", " — sıfatın mevsûfa izafesi: «yapılanın iyisi»")),
  PART("مَا", "ma-mawsula", "اسْمٌ مَوْصُولٌ بِمَعْنَى «الَّذِي» مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ.", "A relative noun «what», built on sukūn, the second term of the iḍāfa, in the seat of jarr.",
       "İsm-i mevsûl «mâ», sükûn üzere mebnî, muzâfun ileyh, mahallen mecrûr.", ["ism-mawsul"], pos="pron"),
  tok("يُصْنَعُ", "sanaa", "verb", ["thulathi-mujarrad-babs", "al-majhul-fil-kafiya", "naib-al-fail"],
      "فِعْلٌ مُضَارِعٌ مَبْنِيٌّ لِلْمَجْهُولِ مَرْفُوعٌ بِالضَّمَّةِ، وَنَائِبُ الْفَاعِلِ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى «مَا» — وَالْجُمْلَةُ صِلَةُ الْمَوْصُولِ لَا مَحَلَّ لَهَا.",
      "A present verb in the passive, in raf' by the ḍamma; its deputy doer is the hidden «it» («what») — the clause is the relative's ṣila, with no seat.",
      "Meçhul muzâri, damme ile merfû; nâib-i fâili gizli «hüve» («mâ») — cümle sıla, mahalli yoktur."),
  NOUN("بِنِسَاءِ", "nisa", "majr", pre=("bi",), mudaf=True, note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«يُصْنَعُ»", " — the phrase hangs on «is done»", " — câr-mecrûr «yusnau»ya müteallik")),
  NAME("قُرَيْشٍ", "quraysh", "mi", p=".")]),
 SEN(10, "He said: So he handed her over to his mother, who made her ready; then he went in to her.",
     "Dedi ki: Bunun üzerine onu annesine teslim etti; annesi onu hazırladı; sonra onunla gerdeğe girdi.",
 [QALA_HID(IMR, p=None), VERB("فَدَفَعَهَا", "dafaa", "m", enc="هَا", encref=BT, hid="هُوَ", ref=SH, pre=("fa",)),
  PREPT("إِلَى", "ila", H("بِـ«دَفَعَ»", "«handed over»", "«defea»ya")), NOUN("أُمِّهِ", "umm", "majr", enc="هِ", ref=SH, p="،"),
  VERB("فَأَصْلَحَتْ", "aslaha", "mt", form="form-iv-verbs", hid="هِيَ", ref=UM, pre=("fa",)),
  PRON_J("إِلَيْهَا", "ila", "هَا", H("بِـ«أَصْلَحَتْ»", "«made ready»", "«aslahat»a"), ref=BT, p="،"),
  PART("ثُمَّ", "thumma", "حَرْفُ عَطْفٍ لِلتَّرْتِيبِ وَالتَّرَاخِي مَبْنِيٌّ عَلَى الْفَتْحِ.", "ثُمَّ «then», a conjunction of order with an interval.", "«Sümme» tertip ve terâhî için atıf harfi.", ["atf-nasaq"]),
  VERB("بَنَى", "bana", "ma", g=["naqis-verbs"], hid="هُوَ", ref=SH),
  PRON_J("بِهَا", "bi", "هَا", H("بِـ«بَنَى»: بَنَى بِامْرَأَتِهِ دَخَلَ بِهَا", "«went in»: بَنَى بِ to take one's bride", "«benâ»ya: «benâ bihâ» gerdeğe girmek"), ref=BT, p=".")]),
]
CHAPS = [S1]
NEW_GLOSS = {
 "sallam-name": NP("سَلَّام", "Sallām — a man's name (here Sallām ibn Miskīn al-Azdī of Baṣra)", "Sellâm — erkek adı (burada Basralı Sellâm b. Miskîn el-Ezdî)"),
 "miskin-name": NP("مِسْكِين", "Miskīn — a man's name (here the father of Sallām ibn Miskīn)", "Miskîn — erkek adı (burada Sellâm b. Miskîn'in babası)"),
 "khuzai": NN("خُزَاعِيّ", "خ ز ع", "al-Khuzāʿī — a nisba to the tribe of Khuzāʿa", "el-Huzâî — Huzâa kabilesine nisbet", level=5),
}
GLOSS_HERE = {"muhammad": ("Muḥammad — here Muḥammad ibn Saʿd, the author", "Muhammed — burada müellif Muhammed b. Sa'd"),
              "sad-name": ("Saʿd — here the father of Muḥammad ibn Saʿd, the author", "Sa'd — burada müellif Muhammed b. Sa'd'ın babası"),
              "amr-name": ("ʿAmr — here ʿAmr ibn ʿĀṣim al-Kilābī of Baṣra", "Amr — burada Basralı Amr b. Âsım el-Kilâbî"),
              "asim-name": ("ʿĀṣim — here the father of ʿAmr ibn ʿĀṣim", "Âsım — burada Amr b. Âsım'ın babası"),
              "imran": ("ʿImrān — here ʿImrān ibn ʿAbd Allāh al-Khuzāʿī", "İmrân — burada İmrân b. Abdullah el-Huzâî"),
              "said-name": ("Saʿīd — here Saʿīd ibn al-Musayyib, the Successor of Medina", "Saîd — burada Medineli tâbiî Saîd b. el-Müseyyeb"),
              "musayyab": ("al-Musayyab / al-Musayyib — Saʿīd's father; the vowel of the ya is disputed", "Müseyyeb / Müseyyib — Saîd'in babası; yânın harekesi ihtilaflı"),
              "salla": ("to pray (a prayer)", "namaz kılmak"),
              "shadda": ("to tighten; شَدَّتْ عَلَيْهَا ثِيَابَهَا: she gathered her clothes about her", "sıkmak; «şeddet aleyhâ siyâbehâ»: elbisesini üstüne topladı"),
              "zawj": ("spouse; here her husband", "eş; burada kocası"),
              "afda": ("to reach; أَفْضَى إِلَى امْرَأَتِهِ: to go in to one's wife", "ulaşmak; «efdâ ilâ imraetihî»: karısıyla gerdeğe girmek"),
              "aslaha": ("to put right; أَصْلَحَتْ إِلَيْهَا: she made her ready (for her husband)", "düzeltmek; «aslahat ileyhâ»: onu (kocasına) hazırladı"),
              "bana": ("to build; بَنَى بِامْرَأَتِهِ: to take one's bride, consummate the marriage", "bina etmek; «benâ bi-imraetihî»: gerdeğe girmek"),
              "salih-fit": ("good, proper; صَالِحُ مَا يُصْنَعُ: the good things that are done", "iyi, uygun; «sâlihu mâ yusnau»: yapılanların iyisi")}
HOCA = [("«حَدَّثَنَا مُحَمَّدُ بْنُ سَعْدٍ» — the speaker taken as the transmitter of the Ṭabaqāt from Ibn Saʿd", "«haddesenâ Muhammedu bnu Sa'd» — söyleyen, Tabakāt'ı İbn Sa'd'dan rivayet eden râvi alındı"),
        ("«أَمْسَتْ» read as complete («she reached the evening»), its doer the daughter", "«emset» tâm okundu («akşama girdi»), fâili kız"),
        ("«صَلِّي» written for the e-text's «صلى» (ى/ي one letter in the e-text; the v358-T precedent)", "e-metnin «صلى»sı için «sallî» yazıldı (e-metinde ى/ي tek harf; v358-T emsali)"),
        ("«رَكْعَتَيْنِ» taken as the object; a mafʿūl muṭlaq standing for the maṣdar (the count of the act) is the other view", "«rek'ateyn» mef'ûlün bih alındı; masdar yerine geçen mef'ûl-i mutlak (fiilin sayısı) olduğu da söylenir"),
        ("«فَإِنَّ وَجْهِي مِنْ وَجْهِكَ حَرَامٌ» — the fa taken as resumptive; the answer of «إِنْ أَفْضَيْتَ» left out, the sentence before showing it", "«fe-inne vechî min vechike harâmun» — fâ isti'nâfiyye alındı; «in efdayte»nin cevabı mahzûf, önceki cümle delâlet eder"),
        ("«صَالِحَ مَا يُصْنَعُ» — an adjective annexed to what it describes", "«sâliha mâ yusnau» — sıfatın mevsûfa izafesi")]
MANIFEST = manifest_tabaqat(SLUG, 4, {"ar": "ابْنَةُ سَعِيدِ بْنِ الْمُسَيّبِ", "en": "The Daughter of Saʿīd ibn al-Musayyib", "tr": "Saîd b. el-Müseyyeb'in Kızı"},
  {"ar": "عُرْسٌ بِلَا تَكَلُّفٍ", "en": "A wedding without fuss", "tr": "Külfetsiz bir düğün"}, "tabiun",
  "Saʿīd ibn al-Musayyib's entry, vol. 5, printed pp. 104–105 (Shamela pp. 1532–1533)", "Saîd b. el-Müseyyeb maddesi, cilt 5, matbû s. 104–105 (Şâmile s. 1532–1533)",
  "تَرْجَمَةُ سَعِيدِ بْنِ الْمُسَيّبِ، الْجُزْءُ ٥، ص ١٠٤–١٠٥ (الشَّامِلَةُ ص ١٥٣٢–١٥٣٣)",
  "ʿImrān al-Khuzāʿī's khabar whole, from «حدثنا محمد بن سعد» to «ثم بنى بها.»", "İmrân el-Huzâî'nin haberinin tamamı, «حدثنا محمد بن سعد»den «ثم بنى بها.»ya kadar",
  "خَبَرُ عِمْرَانَ الْخُزَاعِيِّ كُلُّهُ، مِنْ «حَدَّثَنَا مُحَمَّدُ بْنُ سَعْدٍ» إِلَى «ثُمَّ بَنَى بِهَا»",
  kept=[("«صلى» وَ«إلي» بِالْأَلِفِ الْمَقْصُورَةِ كَمَا فِي النَّصِّ الْإِلِكْتُرُونِيِّ، وَكُتِبَا «صَلِّي» وَ«إِلَيَّ» بِالْحُرُوفِ نَفْسِهَا", "the e-text's «صلى» and «إلي» (ى for ي) are written صَلِّي and إِلَيَّ — the same letters", "e-metnin «صلى» ve «إلي» yazımı aynı harflerle صَلِّي ve إِلَيَّ yazıldı")],
  hoca=HOCA)
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW_GLOSS, MANIFEST, GLOSS_HERE, LEMMA_HERE={"musayyab": "الْمُسَيّب"})
