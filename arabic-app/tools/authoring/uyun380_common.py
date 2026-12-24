"""uyun380_common — three short tales of justice, wit and generosity, much of each in dialogue, ONE received passage from each of three books of adab:

  uyun-umar-wa-al-hulla        Ibn Qutayba, ʿUyūn al-akhbār 1:118
  uyun-al-mansur-wa-azhar      Ibn ʿAbd Rabbih, al-ʿIqd al-farīd 1:216
  uyun-ibn-jafar-wa-al-ghulam  al-Ibshīhī, al-Mustaṭraf p. 170

The kit is v376-STO's (stories376_common.py), untouched: the span guard, the vowels guard and the owner's four spelling rules are its own. Added here:
the three books, this batch's slugs (the kit asks for them before it writes), and the few wordings the tales need. Sources: research/sources/uyun-*-src.txt,
witnesses: research/sources/uyun-*-witness.txt.
"""
import stories376_common as _k
from stories376_common import *            # noqa: F401,F403
from stories376_common import _ns, ROOT, VK
from tabaqat_common import PRE_TXT
from stories365_common import THUMMA       # noqa: F401

SLUGS_UYUN = ("uyun-umar-wa-al-hulla", "uyun-al-mansur-wa-azhar", "uyun-ibn-jafar-wa-al-ghulam")
_k.SLUGS376 = tuple(sorted(set(_k.SLUGS376) | set(SLUGS_UYUN))); _ns["SLUGS376"] = _k.SLUGS376
_k.BOOK.update({
 "uyun": ("«عُيُونُ الْأَخْبَارِ» لِأَبِي مُحَمَّدٍ عَبْدِ اللَّهِ بْنِ مُسْلِمِ بْنِ قُتَيْبَةَ الدِّينَوَرِيِّ (ت ٢٧٦ هـ)، دَارُ الْكُتُبِ الْعِلْمِيَّةِ، بَيْرُوتُ، ١٤١٨ هـ (الشَّامِلَةُ ٢٣٧٩٠)",
          "«ʿUyūn al-akhbār» (the choicest reports) by Abū Muḥammad ʿAbd Allāh ibn Muslim Ibn Qutayba al-Dīnawarī (d. 276 AH), Dār al-Kutub al-ʿIlmiyya, Beirut 1418 AH, 4 vols (Shamela book 23790, «ترقيم الكتاب موافق للمطبوع»)",
          "Ebû Muhammed Abdullah b. Müslim İbn Kuteybe ed-Dîneverî'nin (ö. 276) «Uyûnü'l-ahbâr» (seçme haberler) adlı eseri, Dârü'l-Kütübi'l-İlmiyye, Beyrut 1418, 4 cilt (Şâmile kitap 23790, «ترقيم الكتاب موافق للمطبوع»)"),
 "iqd": ("«الْعِقْدُ الْفَرِيدُ» لِأَبِي عُمَرَ أَحْمَدَ بْنِ مُحَمَّدِ بْنِ عَبْدِ رَبِّهِ الْأَنْدَلُسِيِّ (ت ٣٢٨ هـ)، دَارُ الْكُتُبِ الْعِلْمِيَّةِ، بَيْرُوتُ، ط ١، ١٤٠٤ هـ (الشَّامِلَةُ ٢٣٧٨٩)",
         "«al-ʿIqd al-farīd» (the unique necklace) by Abū ʿUmar Aḥmad ibn Muḥammad Ibn ʿAbd Rabbih al-Andalusī (d. 328 AH), Dār al-Kutub al-ʿIlmiyya, Beirut, 1st ed. 1404 AH, 8 vols (Shamela book 23789, «ترقيم الكتاب موافق للمطبوع»); the headings on the page are the editor's and are not taken",
         "Ebû Ömer Ahmed b. Muhammed İbn Abdirabbih el-Endelüsî'nin (ö. 328) «el-Ikdü'l-ferîd» (eşsiz gerdanlık) adlı eseri, Dârü'l-Kütübi'l-İlmiyye, Beyrut, 1. bs., 1404, 8 cilt (Şâmile kitap 23789, «ترقيم الكتاب موافق للمطبوع»); sayfadaki başlıklar nâşirindir, alınmadı"),
 "mustatraf": ("«الْمُسْتَطْرَفُ فِي كُلِّ فَنٍّ مُسْتَظْرَفٍ» لِشِهَابِ الدِّينِ مُحَمَّدِ بْنِ أَحْمَدَ الْأَبْشِيهِيِّ (ت ٨٥٠ هـ، وَقِيلَ ٨٥٢)، بِتَحْقِيقِ سَعِيدٍ مُحَمَّدٍ اللَّحَّامِ، عَالَمُ الْكُتُبِ، بَيْرُوتُ، ط ١، ١٤١٩ هـ (الشَّامِلَةُ ٢٣٨٠٢)",
               "«al-Mustaṭraf fī kull fann mustaẓraf» (rare things from every fine art) by Shihāb al-Dīn Muḥammad ibn Aḥmad al-Ibshīhī (d. 850, or 852 AH), ed. Saʿīd Muḥammad al-Laḥḥām, ʿĀlam al-Kutub, Beirut, 1st ed. 1419 AH, 522 pp. (Shamela book 23802, «ترقيم الكتاب موافق للمطبوع»)",
               "Şihâbüddîn Muhammed b. Ahmed el-İbşîhî'nin (ö. 850 veya 852) «el-Müstatraf fî külli fennin müstazraf» (her güzel sanattan nadide parçalar) adlı eseri, thk. Saîd Muhammed el-Lahhâm, Âlemü'l-Kütüb, Beyrut, 1. bs., 1419, 522 s. (Şâmile kitap 23802, «ترقيم الكتاب موافق للمطبوع»)"),
})
# ---- openings of a line ---------------------------------------------------------------------------------------------------
PRE_TXT["wa-itirad"] = ("الْوَاوُ اعْتِرَاضِيَّةٌ، وَ", "The waw sets a remark in between; ", "Vâv i'tirâziyyedir; ")
PRE_TXT["fa-amma"] = ("الْفَاءُ رَابِطَةٌ لِجَوَابِ «أَمَّا»، وَ", "The fa ties the answer to أَمَّا; ", "Fâ «emmâ»nın cevabını bağlar; ")
PRE_TXT["fa-tal"] = ("الْفَاءُ تَعْلِيلِيَّةٌ، وَ", "The fa gives the reason; ", "Fâ ta'lîl içindir; ")
# ---- verb shapes ----------------------------------------------------------------------------------------------------------
VK.update({
 "ujt": ("فِعْلٌ مُضَارِعٌ مَجْزُومٌ لِوُقُوعِهِ فِي جَوَابِ الطَّلَبِ وَعَلَامَةُ جَزْمِهِ السُّكُونُ", "A present verb in jazm because it answers a command, by the sukūn", "Talebin (emrin) cevabı olduğu için meczûm muzâri, sükûn ile"),
 "unh-ilal": ("فِعْلٌ مُضَارِعٌ مَجْزُومٌ بِـ«لَا» النَّاهِيَةِ وَعَلَامَةُ جَزْمِهِ حَذْفُ حَرْفِ الْعِلَّةِ", "A present verb in jazm after the لَا that forbids, by the dropped weak letter", "Nehiy «lâ»sı ile meczûm muzâri, cezmi illet harfinin hazfiyle"),
 "mtas": ("فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى السُّكُونِ لِاتِّصَالِهِ بِتَاءِ الْفَاعِلِ فِي مَحَلِّ جَزْمٍ فِعْلُ الشَّرْطِ، وَالتَّاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ فَاعِلٌ",
          "A past verb built on sukūn because the doer's ta is attached, in the seat of jazm as the verb of the condition; the ta («you») is its doer, in the seat of raf'",
          "Fâil tâsı bitiştiği için sükûn üzere mebnî mâzî, şart fiili olarak mahallen meczûm; tâ (sen) fâildir, mahallen merfû"),
 "usama": ("فِعْلٌ مُضَارِعٌ مَنْصُوبٌ بِـ«أَنْ» وَعَلَامَةُ نَصْبِهِ الْفَتْحَةُ الْمُقَدَّرَةُ عَلَى الْأَلِفِ لِلتَّعَذُّرِ", "A present verb in nasb after أَنْ, by a fatḥa estimated on the alif", "«En» ile mansûb muzâri, elif üzerinde takdîrî fetha ile"),
})
JAWAB_LAMMA = (" — وَالْجُمْلَةُ جَوَابُ «لَمَّا» لَا مَحَلَّ لَهَا مِنَ الْإِعْرَابِ", "; the clause answers «when» and has no seat", "; cümle «lemmâ»nın cevabıdır, mahalli yoktur")
JARR_LAMMA = (" — وَالْجُمْلَةُ فِي مَحَلِّ جَرٍّ بِإِضَافَةِ «لَمَّا» إِلَيْهَا", "; the clause is in the seat of jarr, annexed to «when»", "; cümle «lemmâ»ya muzâfun ileyh olarak mahallen mecrûr")
KH_INNA = (" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ «إِنَّ»", "; the clause fills the seat of raf' as the predicate of إِنَّ", "; cümle inne'nin haberi olarak mahallen merfû")
KH_KANA = (" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ خَبَرُ «كَانَ»", "; the clause fills the seat of nasb as the predicate of كَانَ", "; cümle kâne'nin haberi olarak mahallen mansûb")
KH_MUBT = (" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ الْمُبْتَدَأِ", "; the clause fills the seat of raf' as the khabar", "; cümle mübtedânın haberi olarak mahallen merfû")
WIQAYA = ("، وَالنُّونُ لِلْوِقَايَةِ", "; the nūn guards the verb's ending", "; nûn vikâye içindir")
# ---- small tokens ---------------------------------------------------------------------------------------------------------
def RADIYA(name, taala=False, p=None):
    """«رَضِيَ اللَّهُ (تَعَالَى) عَنْهُ»: the prayer set in between; `name` (ar, en, tr) = for whom"""
    out = [tok("رَضِيَ", "radiya", "verb", ["thulathi-mujarrad-babs", "naqis-verbs", "jumla-mutarida"],
               "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالْفَاعِلُ بَعْدَهُ — وَالْجُمْلَةُ دُعَاءٌ مُعْتَرِضٌ لَا مَحَلَّ لَهَا.",
               "A past verb built on fatḥa; its doer follows; the prayer «may God be pleased with him» is set in between and has no seat.",
               "Fetha üzere mebnî mâzî; fâili sonra gelir; «Allah ondan razı olsun» duası araya girmiştir, mahalli yoktur."), ALLAH_FAIL()]
    if taala: out.append(TAALA())
    return out + [PRON_J("عَنْهُ", "an", "هُ", hg("رَضِيَ", "be pleased", "«radıye»ye"), ref=name, p=p)]
def TAALA(p=None):
    """«تَعَالَى» after the Name"""
    return tok("تَعَالَى", "taala", "verb", ["form-vi-verbs", "naqis-verbs", "jumla-mutarida"],
               "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ الْمُقَدَّرِ عَلَى الْأَلِفِ لِلتَّعَذُّرِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى اللَّهِ — وَالْجُمْلَةُ ثَنَاءٌ مُعْتَرِضٌ لَا مَحَلَّ لَهَا.",
               "«exalted is He»: a past verb built on a fatḥa estimated on the alif, its doer the hidden «He» (God); the praise is set in between and has no seat.",
               "«yücedir»: elif üzerinde takdîrî fetha üzere mebnî mâzî, fâili gizli «hüve» (Allah); araya giren senâ cümlesi, mahalli yoktur.", punct=p)
def LIANNAKA(ref):
    """«لِأَنَّكَ»: because you"""
    return tok("لِأَنَّكَ", "lianna", "part", ["huruf-jarr", "inna-wa-akhawatuha", "mawadi-fath-anna", "al-bariz-al-muttasil"],
               "اللَّامُ حَرْفُ جَرٍّ لِلتَّعْلِيلِ، وَ«أَنَّ» حَرْفُ تَوْكِيدٍ وَنَصْبٍ، وَالْكَافُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ فِي مَحَلِّ نَصْبٍ اسْمُهَا، يَعُودُ عَلَى " + ref[0] + " — وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ جَرٍّ بِاللَّامِ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِمَحْذُوفٍ تَقْدِيرُهُ: لَا نَسْمَعُ.",
               "«because you»: the lam of cause, a jarr letter, and أَنَّ «that», which puts its noun in nasb; the attached «you» (" + ref[1] + ") is its noun, in the seat of nasb; the maṣdar it makes is in jarr after the lam, hanging on an unsaid «we will not listen».",
               "«çünkü sen»: ta'lîl lâmı cer harfidir, «enne» te'kîd ve nasb harfidir; bitişik zamir (" + ref[2] + ") ismi, mahallen mansûb; te'vîlî masdar lâm ile mahallen mecrûr, câr-mecrûr söylenmemiş «dinlemeyiz»e müteallik.",
               segments=[seg("لِ", "li", "prep"), seg("أَنَّ", "anna", "part"), seg("كَ", "pron-2ms", "pron")])
def ABU_ABDALLAH(p=None):
    """«أَبَا عَبْدِ اللَّهِ» after يَا"""
    return [NOUN("أَبَا", "ab", "munada", sign="5", mudaf=True), NOUN("عَبْدِ", "abd", "mi", mudaf=True), ALLAH_MI(p)]
def ABD_CALLED(p=None): return [NOUN("عَبْدَ", "abd", "munada", mudaf=True), ALLAH_MI(p)]
def BIH(full, hang, ref, p=None): return PRON_J(full, "bi", "هِ", hang, ref=ref, p=p)

def CALLED(full, lex, p=None, g=(), indef=False, pos="propn"):
    """a single name called («يَا أَزْهَرُ»), or an indefinite meant for one («يَا غُلَامُ»): built on ḍamma"""
    k = ("نَكِرَةٌ مَقْصُودَةٌ", "an indefinite meant for one person", "kastedilmiş nekre") if indef else ("مُفْرَدٌ عَلَمٌ", "a single proper name", "müfred alem")
    return tok(full, lex, "noun" if indef else pos, ["vocative-munada"] + list(g), "مُنَادًى " + k[0] + " مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ نَصْبٍ.",
               "Called (munādā), " + k[1] + ": built on ḍamma, in the seat of nasb.", "Münâdâ, " + k[2] + ": damme üzere mebnî, mahallen mansûb.", punct=p)
def ILLA_HASR(p=None):
    return PART("إِلَّا", "illa", "أَدَاةُ حَصْرٍ مَبْنِيَّةٌ عَلَى السُّكُونِ لَا عَمَلَ لَهَا — وَالِاسْتِثْنَاءُ مُفَرَّغٌ.", "إِلَّا restricts here and governs nothing (an exception with nothing before it to except from).",
                "«İllâ» burada hasr içindir, amel etmez (müferrağ istisnâ).", ["istithna-mufarragh"], p=p)
def THUMMA_KANA(hal=None):
    """«فَلَمَّا كَانَ بَعْدَ سَنَةٍ»: كَانَ is a full verb (as faraj-al-qurud's line has it)"""
    return [LAMMA(), VERB("كَانَ", "kana", "m", g=["hollow-verbs", "al-fil-al-tamm-wal-naqis"], hid="هُوَ", ref=("مَا يُفْهَمُ مِنَ السِّيَاقِ: الْأَمْرُ", "«the matter», understood from the context", "sözün gelişinden anlaşılan «iş»"),
                          note=(" — وَ«كَانَ» هُنَا تَامَّةٌ بِمَعْنَى «حَدَثَ»", "; كَانَ is a full verb here: «happened»", "; «kâne» burada tâmdır: «oldu»"), cl=JARR_LAMMA),
            NOUN("بَعْدَ", "bada", "zarf", mudaf=True, note=("، مُتَعَلِّقٌ بِـ«كَانَ»", "; it hangs on «happened»", "; «kâne»ye müteallik")), NOUN("سَنَةٍ", "sana", "mi")]
def TWELVE_THOUSAND(hang, p=None):
    """«بِاثْنَيْ عَشَرَ أَلْفًا»"""
    return [NOUN("بِاثْنَيْ", "ithnan", "majr", pre=("bi",), sign="mulh", g=["asma-al-adad-fil-kafiya", "al-mabni-al-lazim-al-murakkab-al-adadi-wa-bayta-bayta-wa-ithna-ashar"],
                 note=ADD((" — وَهُوَ الْجُزْءُ الْأَوَّلُ مِنَ الْعَدَدِ، وَ«عَشَرَ» قَامَ مَقَامَ نُونِهِ", "; it is the first half of the number «twelve», عَشَرَ standing where its nūn was", "; «on iki» sayısının ilk cüzüdür, «aşera» nûnunun yerini tutar"), HG(hang))),
            tok("عَشَرَ", "ashar", "noun", ["asma-al-adad-fil-kafiya", "al-mabni-al-lazim-al-murakkab-al-adadi-wa-bayta-bayta-wa-ithna-ashar"], "الْجُزْءُ الثَّانِي مِنَ الْعَدَدِ، مَبْنِيٌّ عَلَى الْفَتْحِ لَا مَحَلَّ لَهُ مِنَ الْإِعْرَابِ.",
                "The second half of the number, built on fatḥa; it has no seat.", "Sayının ikinci cüzü, fetha üzere mebnî; i'râbdan mahalli yoktur."),
            NOUN("أَلْفًا", "alf", "tamyiz", g=["asma-al-adad-fil-kafiya"], note=(" — وَتَمْيِيزُ الْعَدَدِ مِنْ أَحَدَ عَشَرَ إِلَى تِسْعَةٍ وَتِسْعِينَ مُفْرَدٌ مَنْصُوبٌ", " — what is counted from eleven to ninety-nine is singular and in nasb", " — on birden doksan dokuza kadar sayıların temyîzi müfred ve mansûbdur"), p=p)]

_finish = _k.finish
def finish(SLUG, TITLES, CHAPS, *a, **k):
    """the kit's finish(), after one wording of the shared kit is made whole: «An adjective (naʿt) of «…»», as the house's own bn-line has it"""
    for S in CHAPS:
        for s in S:
            for t in s["tokens"]:
                t["irab"]["en"] = t["irab"]["en"].replace("An adjective (naʿt) «", "An adjective (naʿt) of «")
                for lang in ("en", "tr"):  # a line that opens with a small letter (the lam of purpose)
                    if "a" <= t["irab"][lang][0] <= "z": t["irab"][lang] = t["irab"][lang][0].upper() + t["irab"][lang][1:]
                if t["lex"] == "anna" and "mawadi-fath-anna" not in t["grammar"]: t["grammar"].append("mawadi-fath-anna")
    return _finish(SLUG, TITLES, CHAPS, *a, **k)
from tabaqat_common import SIGN
SIGN["mulh"] = {"jarr": ("بِالْيَاءِ لِأَنَّهُ مُلْحَقٌ بِالْمُثَنَّى", " by the ya (treated as a dual)", " (yâ ile; tesniyeye mülhak)")}
SIGN["manqy"] = {"raf": ("بِالضَّمَّةِ الْمُقَدَّرَةِ عَلَى الْيَاءِ لِلثِّقَلِ", " (the vowel estimated on the ya)", " (hareke yâ üzerinde takdîrî)"), "nasb": ("بِالْفَتْحَةِ الظَّاهِرَةِ", "", ""),
                 "jarr": ("بِالْكَسْرَةِ الْمُقَدَّرَةِ عَلَى الْيَاءِ لِلثِّقَلِ", " (the vowel estimated on the ya)", " (hareke yâ üzerinde takdîrî)")}
