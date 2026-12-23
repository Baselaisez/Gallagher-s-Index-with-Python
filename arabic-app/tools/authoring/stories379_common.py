"""stories379_common — the kit of v379-STO: received passages rich in likening (ids bayan-*), for the course in balāgha.

The machinery is v376-STO's (stories376_common.py: the span guard, the vowel rule, the owner's spelling, the attribution); this file only gives it
its own list of packages (research/stories379.json), its own books, and GAP: the mark «[…]» a sentence ends with where words of the author's page
are left out after it — the reader sees the gap in the text itself, not in the note alone.
"""
import json, re, unicodedata
import stories376_common as _k
from stories376_common import *            # noqa: F401,F403
from stories376_common import _ns, ROOT, VK, PRE_TXT
SLUGS379 = tuple(sorted(json.loads((ROOT / "research/stories379.json").read_text(encoding="utf-8"))["slugs"]))
_k.SLUGS376 = SLUGS379; _ns["SLUGS376"] = SLUGS379
GAP = ". […]"
_k.BOOK.update({
 "asrar": ("«أَسْرَارِ الْبَلَاغَةِ» لِأَبِي بَكْرٍ عَبْدِ الْقَاهِرِ بْنِ عَبْدِ الرَّحْمَنِ الْجُرْجَانِيِّ (ت ٤٧١ هـ)، قَرَأَهُ وَعَلَّقَ عَلَيْهِ مَحْمُودُ مُحَمَّدِ شَاكِرٍ، مَطْبَعَةُ الْمَدَنِيِّ بِالْقَاهِرَةِ وَدَارُ الْمَدَنِيِّ بِجُدَّةَ (الشَّامِلَةُ ٨١٨٧)",
            "«Asrār al-balāgha» by Abū Bakr ʿAbd al-Qāhir ibn ʿAbd al-Raḥmān al-Jurjānī (d. 471 AH), ed. Maḥmūd Muḥammad Shākir, al-Madanī, Cairo and Jeddah (Shamela book 8187, «ترقيم الكتاب موافق للمطبوع»); only the author's words are taken, no note of the print",
            "Ebû Bekr Abdülkāhir b. Abdirrahmân el-Cürcânî'nin (ö. 471) «Esrârü'l-belâğa» adlı eseri, nşr. Mahmûd Muhammed Şâkir, el-Medenî, Kahire ve Cidde (Şâmile kitap 8187, «ترقيم الكتاب موافق للمطبوع»); yalnızca müellifin sözleri alındı, baskının dipnotu alınmadı"),
 "fawaid": ("«الْفَوَائِدِ» لِأَبِي عَبْدِ اللَّهِ مُحَمَّدِ بْنِ أَبِي بَكْرٍ ابْنِ قَيِّمِ الْجَوْزِيَّةِ (ت ٧٥١ هـ)، بِتَحْقِيقِ مُحَمَّدٍ عُزَيْرٍ شَمْسٍ، دَارُ عَطَاءَاتِ الْعِلْمِ وَدَارُ ابْنِ حَزْمٍ، ط ٤، ١٤٤٠ هـ / ٢٠١٩ م (الشَّامِلَةُ ٢١٢)",
            "«al-Fawāʾid» by Abū ʿAbd Allāh Muḥammad ibn Abī Bakr Ibn Qayyim al-Jawziyya (d. 751 AH), ed. Muḥammad ʿUzayr Shams, Dār ʿAṭāʾāt al-ʿIlm (Riyadh) and Dār Ibn Ḥazm (Beirut), 4th ed. 1440 AH / 2019 (Shamela book 212, «ترقيم الكتاب موافق للمطبوع»); only the author's words are taken, no heading and no note of the print",
            "Ebû Abdillâh Muhammed b. Ebî Bekr İbn Kayyim el-Cevziyye'nin (ö. 751) «el-Fevâid» adlı eseri, thk. Muhammed Uzeyr Şems, Dâru Atââti'l-İlm (Riyad) ve Dâru İbn Hazm (Beyrut), 4. bs., 1440 / 2019 (Şâmile kitap 212, «ترقيم الكتاب موافق للمطبوع»); yalnızca müellifin sözleri alındı, baskının başlığı ve dipnotu alınmadı"),
 "ibnhazm": ("«الْأَخْلَاقِ وَالسِّيَرِ فِي مُدَاوَاةِ النُّفُوسِ» لِأَبِي مُحَمَّدٍ عَلِيِّ بْنِ أَحْمَدَ ابْنِ حَزْمٍ (ت ٤٥٦ هـ)، دَارُ الْآفَاقِ الْجَدِيدَةِ، بَيْرُوتُ، ط ٢، ١٣٩٩ هـ / ١٩٧٩ م (الشَّامِلَةُ ٦٨٧٤)",
             "«al-Akhlāq wa-l-siyar fī mudāwāt al-nufūs» (characters and ways, on healing the soul) by Abū Muḥammad ʿAlī ibn Aḥmad Ibn Ḥazm (d. 456 AH), Dār al-Āfāq al-Jadīda, Beirut, 2nd ed. 1399 AH / 1979 (Shamela book 6874, «ترقيم الكتاب موافق للمطبوع»)",
             "Ebû Muhammed Ali b. Ahmed İbn Hazm'ın (ö. 456) «el-Ahlâk ve's-siyer fî müdâvâti'n-nüfûs» adlı eseri, Dârü'l-Âfâkı'l-Cedîde, Beyrut, 2. bs., 1399 / 1979 (Şâmile kitap 6874, «ترقيم الكتاب موافق للمطبوع»)"),
 "sayd": ("«صَيْدِ الْخَاطِرِ» لِأَبِي الْفَرَجِ عَبْدِ الرَّحْمَنِ بْنِ عَلِيٍّ ابْنِ الْجَوْزِيِّ (ت ٥٩٧ هـ)، بِعِنَايَةِ حَسَنٍ الْمَسَّاحِيِّ سُوَيْدَانَ، دَارُ الْقَلَمِ، دِمَشْقُ، ط ١، ١٤٢٥ هـ / ٢٠٠٤ م (الشَّامِلَةُ ١٢٠٢٨)",
          "«Ṣayd al-khāṭir» (what the mind has caught) by Abū al-Faraj ʿAbd al-Raḥmān ibn ʿAlī Ibn al-Jawzī (d. 597 AH), ed. Ḥasan al-Masāḥī Suwaydān, Dār al-Qalam, Damascus, 1st ed. 1425 AH / 2004 (Shamela book 12028, «ترقيم الكتاب موافق للمطبوع»); the heading on the page, the item numbers and the footnotes are the editor's and are not taken",
          "Ebü'l-Ferec Abdurrahman b. Ali İbnü'l-Cevzî'nin (ö. 597) «Saydü'l-hâtır» adlı eseri, haz. Hasan el-Mesâhî Süveydân, Dârü'l-Kalem, Dımaşk, 1. bs., 1425 / 2004 (Şâmile kitap 12028, «ترقيم الكتاب موافق للمطبوع»); sayfadaki başlık, madde numaraları ve dipnotlar nâşirindir, alınmadı"),
 "atwaq": ("«أَطْوَاقِ الذَّهَبِ فِي الْمَوَاعِظِ وَالْخُطَبِ» لِجَارِ اللَّهِ مَحْمُودِ بْنِ عُمَرَ الزَّمَخْشَرِيِّ (ت ٥٣٨ هـ)، مَطْبَعَةُ نُخْبَةِ الْأَخْبَارِ، ١٣٠٤ هـ (الشَّامِلَةُ ٢٧٧)",
           "«Aṭwāq al-dhahab fī l-mawāʿiẓ wa-l-khuṭab» (collars of gold) by Jār Allāh Maḥmūd ibn ʿUmar al-Zamakhsharī (d. 538 AH), Maṭbaʿat Nukhbat al-Akhbār, 1304 AH (Shamela book 277, «ترقيم الكتاب موافق للمطبوع»); the titles over the maqālas are not the author's and are not taken",
           "Cârullah Mahmûd b. Ömer ez-Zemahşerî'nin (ö. 538) «Atvâku'z-zeheb fi'l-mevâiz ve'l-hutab» (altın gerdanlıklar) adlı eseri, Matbaatü Nuhbeti'l-Ahbâr, 1304 (Şâmile kitap 277, «ترقيم الكتاب موافق للمطبوع»); makalelerin üstündeki başlıklar müellifin değildir, alınmadı"),
 "kalila": ("«كَلِيلَةَ وَدِمْنَةَ» لِعَبْدِ اللَّهِ ابْنِ الْمُقَفَّعِ (ت ١٤٢ هـ)، الْمَطْبَعَةُ الْأَمِيرِيَّةُ بِبُولَاقَ، الْقَاهِرَةُ، ط ١٧، ١٣٥٥ هـ / ١٩٣٦ م (الشَّامِلَةُ ٢٦٥٣٧)",
            "«Kalīla wa-Dimna» by ʿAbd Allāh Ibn al-Muqaffaʿ (d. 142 AH), al-Maṭbaʿa al-Amīriyya, Būlāq, Cairo, 17th ed. 1355 AH / 1936 (Shamela book 26537, «ترقيم الكتاب موافق للمطبوع»)",
            "Abdullah İbnü'l-Mukaffa'nın (ö. 142) «Kelîle ve Dimne» adlı eseri, el-Matbaatü'l-Emîriyye, Bulak, Kahire, 17. bs., 1355 / 1936 (Şâmile kitap 26537, «ترقيم الكتاب موافق للمطبوع»)"),
})

from amthal_common import PRON as _PRON, PRON_AR as _PRON_AR          # noqa: E402
_PRON.update({"هُنَّ": "pron-3fp", "هِنَّ": "pron-3fp"}); _PRON_AR.update({"هُنَّ": "هُنَّ", "هِنَّ": "هُنَّ"})
# ---- words these passages use again and again ----------------------------------------------------------------------------
_k.NAQ["u"] = ("فِعْلٌ مُضَارِعٌ نَاقِصٌ مَرْفُوعٌ وَعَلَامَةُ رَفْعِهِ الضَّمَّةُ", "An incomplete present verb in raf' by the ḍamma", "Nâkıs muzâri, damme ile merfû")
_k.NAQ["us"] = ("فِعْلٌ مُضَارِعٌ نَاقِصٌ مَنْصُوبٌ بِـ«أَنْ» وَعَلَامَةُ نَصْبِهِ الْفَتْحَةُ", "An incomplete present verb in nasb after أَنْ, by the fatḥa", "«En» ile mansûb nâkıs muzâri, fetha ile")
_k.NAQ["lamr"] = ("فِعْلٌ مُضَارِعٌ نَاقِصٌ مَجْزُومٌ بِلَامِ الْأَمْرِ وَعَلَامَةُ جَزْمِهِ السُّكُونُ", "An incomplete present verb in jazm after the lam of command, by the sukūn", "Emir lâmı ile meczûm nâkıs muzâri, sükûn ile")
_k.NAQ["mA"] = ("فِعْلٌ مَاضٍ نَاقِصٌ مَبْنِيٌّ عَلَى الْفَتْحِ، وَأَلِفُ الِاثْنَيْنِ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ اسْمُهُ", "An incomplete past verb, built on fatḥa; the alif of the two is its noun, in the seat of raf'", "Nâkıs mâzî, fetha üzere mebnî; tesniye elifi ismi, mahallen merfû")
PRE_TXT["fa-kama"] = ("الْفَاءُ رَابِطَةٌ لِمَا فِي «كَمَا» مِنْ مَعْنَى الشَّرْطِ، وَ", "The fa ties what follows to «just as», which has the sense of a condition; ", "Fâ, «kemâ»daki şart anlamı sebebiyle sonrasını bağlar; ")
PRE_TXT.setdefault("fa-taleel", ("الْفَاءُ لِلتَّعْلِيلِ، وَ", "The fa gives the reason; ", "Fâ ta'lîl (sebep) içindir; "))
def KAF_N(full, lex, hang, **k):
    """a noun with the kāf of likening fused before it; `hang` as in KHM / hg"""
    return NOUN(full, lex, "majr", pre=tuple(k.pop("before", ())) + ("ka",), note=ADD(k.pop("note", ("", "", "")), HG(hang)), **k)
def MAN_SH(full="مَنْ", pre=(), p=None):
    return PART(full, "man", "اسْمُ شَرْطٍ جَازِمٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ، وَخَبَرُهُ جُمْلَةُ الشَّرْطِ (وَقِيلَ: جَوَابُهُ).", "«whoever» — a noun of condition, built on sukūn, in the seat of raf' as the mubtadaʾ; its predicate is the clause of the condition (some say: the answer).",
                "«kim ... ise» — cezmeden şart ismi, sükûn üzere mebnî, mübtedâ olarak mahallen merfû; haberi şart cümlesidir (cevabıdır da denmiştir).", ["mubtada-khabar"], p=p, pre=pre, pos="pron")
def JAWAB_MAN(): return (" — وَالْجُمْلَةُ فِي مَحَلِّ جَزْمٍ جَوَابُ الشَّرْطِ", "; the sentence is the answer of the condition, in the seat of jazm", "; cümle şartın cevabı olarak mahallen meczûm")
def LA_N(full="لَا", pre=(), p=None):
    """لَا before a noun, governing nothing"""
    return PART(full, "la-nafiya", "حَرْفُ نَفْيٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا عَمَلَ لَهُ.", "لَا, the particle of negation; it governs nothing here.", "«Lâ» nefiy harfi; burada amel etmez.", ["la-nafiya"], p=p, pre=pre)
def IDHA_F(full, pre=("fa-isti",), p=None):
    """إِذَا of surprise"""
    return PART(full, "idha", "حَرْفُ مُفَاجَأَةٍ مَبْنِيٌّ عَلَى السُّكُونِ، لَا مَحَلَّ لَهُ مِنَ الْإِعْرَابِ (وَقِيلَ: ظَرْفٌ).", "إِذَا «and there!» — the particle of surprise, built; it has no seat (some call it an adverb).", "«bir de ne görsün» — müfâcee (ansızınlık) harfi, mebnî, mahalli yoktur (zarf olduğu da söylenmiştir).", ["idha-shartiyya"], p=p, pre=pre)
def ALLAH(full, role_ar, en, tr, g, p=None):
    return tok(full, "allah", "propn", g, "لَفْظُ الْجَلَالَةِ " + role_ar + ".", "The name of God, " + en + ".", "Lafza-i celâl, " + tr + ".", punct=p)
def QAD_W(p=None): return PART("وَقَدْ", "qad", "حَرْفُ تَحْقِيقٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "قَدْ, the particle of assurance.", "«Kad» tahkîk harfi.", ["qad-harf"], pre=("wa-isti",), p=p)
VK.update({
 "uj-talab": ("فِعْلٌ مُضَارِعٌ مَجْزُومٌ فِي جَوَابِ الطَّلَبِ وَعَلَامَةُ جَزْمِهِ حَذْفُ حَرْفِ الْعِلَّةِ", "A present verb in jazm as the answer of the command, by the dropped weak letter", "Talebin cevabı olarak meczûm muzâri, cezmi illet harfinin hazfiyle"),
 "puj": ("فِعْلٌ مُضَارِعٌ مَبْنِيٌّ لِلْمَجْهُولِ مَجْزُومٌ بِـ«لَمْ» وَعَلَامَةُ جَزْمِهِ السُّكُونُ", "A present verb in the passive, in jazm after لَمْ, by the sukūn", "«Lem» ile meczûm meçhul muzâri, sükûn ile"),
 "mst": ("فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ جَزْمٍ فِعْلُ الشَّرْطِ، وَالتَّاءُ تَاءُ التَّأْنِيثِ السَّاكِنَةُ", "A past verb built on fatḥa, in the seat of jazm as the verb of the condition; the ta marks the feminine", "Fetha üzere mebnî mâzî, şart fiili olarak mahallen meczûm; tâ te'nîs tâsı"),
 "msA": ("فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ جَزْمٍ فِعْلُ الشَّرْطِ، وَأَلِفُ الِاثْنَيْنِ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ فَاعِلٌ", "A past verb built on fatḥa, in the seat of jazm as the verb of the condition; the alif of the two is its doer, in the seat of raf'", "Fetha üzere mebnî mâzî, şart fiili olarak mahallen meczûm; tesniye elifi fâil, mahallen merfû"),
 "mj": ("فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ جَزْمٍ جَوَابُ الشَّرْطِ", "A past verb built on fatḥa, in the seat of jazm as the answer of the condition", "Fetha üzere mebnî mâzî, şartın cevabı olarak mahallen meczûm"),
})
_k.NAQ["mjt"] = ("فِعْلٌ مَاضٍ نَاقِصٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ جَزْمٍ جَوَابُ الشَّرْطِ، وَالتَّاءُ تَاءُ التَّأْنِيثِ السَّاكِنَةُ", "An incomplete past verb built on fatḥa, in the seat of jazm as the answer of the condition; the ta marks the feminine", "Fetha üzere mebnî nâkıs mâzî, şartın cevabı olarak mahallen meczûm; tâ te'nîs tâsı")
SILA_JUMLA = (" — وَالْجُمْلَةُ صِلَةُ الْمَوْصُولِ لَا مَحَلَّ لَهَا مِنَ الْإِعْرَابِ", "; the clause completes the relative and has no seat", "; cümle sıladır, i'râbdan mahalli yoktur")
def MATA_SH(full="مَتَى", pre=(), p=None):
    return PART(full, "mata", "اسْمُ شَرْطٍ جَازِمٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ ظَرْفُ زَمَانٍ مُتَعَلِّقٌ بِفِعْلِ الشَّرْطِ.", "«whenever» — a noun of condition, built on sukūn, in the seat of nasb as an adverb of time; it hangs on the verb of the condition.",
                "«ne zaman ... ise» — cezmeden şart ismi, sükûn üzere mebnî, zaman zarfı olarak mahallen mansûb; şart fiiline müteallik.", ["maful-fih"], p=p, pre=pre, pos="pron")
def MAN_MAWSUL(full, seat, en, tr, pre=(), p=None):
    return PART(full, "man-mawsula", "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ " + seat + ".", "«the one who», a relative, built on sukūn, " + en + ".", "«... kimse», ism-i mevsûl, sükûn üzere mebnî, " + tr + ".", ["ism-mawsul"], p=p, pre=pre, pos="pron")
MUBT_LATE = ("فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ مُؤَخَّرٌ", "in the seat of raf' as the mubtadaʾ placed after its predicate", "muahhar mübtedâ olarak mahallen merfû")
FIRST = ("بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ", "an omitted predicate placed first", "mahzûf mukaddem habere")
def KADHALIKA(full="كَذَلِكَ", pre=(), p=None, first=True):
    return PART(full, "kadhalika", "الْكَافُ حَرْفُ جَرٍّ لِلتَّشْبِيهِ، وَ«ذَلِكَ» اسْمُ إِشَارَةٍ فِي مَحَلِّ جَرٍّ بِهَا، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ " + ("بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ." if first else "بِمَحْذُوفٍ مَفْعُولٍ مُطْلَقٍ، وَالتَّقْدِيرُ: إِخْبَارًا كَذَلِكَ."),
                "«so» — the kaf of likening with a demonstrative in the seat of jarr; the phrase hangs on " + ("an omitted predicate placed first." if first else "an omitted absolute object («a telling like that»)."),
                "«öyle» — teşbîh kâfı ile mahallen mecrûr işaret ismi; câr-mecrûr " + ("mahzûf mukaddem habere müteallik." if first else "mahzûf mef'ûl-i mutlaka müteallik («öyle bir haber verişle»)."), ["huruf-jarr", "tashbih"], p=p, pre=pre)
def LA_JINS(full="لَا", p=None):
    return PART(full, "la-nafiya-lil-jins", "نَافِيَةٌ لِلْجِنْسِ تَعْمَلُ عَمَلَ «إِنَّ».", "لَا that denies the whole kind; it governs as إِنَّ does.", "Cinsi nefyeden «lâ»; inne gibi amel eder.", ["la-nafiya-lil-jins"], p=p)
def _known():
    import glob
    k = {}
    for f in glob.glob(str(ROOT / "content/samples/*/glossary.json")):
        if any("/" + s + "/" in f for s in SLUGS379): continue
        for a, b in json.loads(open(f, encoding="utf-8").read()).get("entries", {}).items(): k.setdefault(a, b.get("lemma", ""))
    return k
KNOWN379 = _known()
def LIYAKUN(full, ref, cl=("", "", ""), p=None):
    """فَلْيَكُنْ: the tying fa, the lam of command, and the verb in jazm"""
    return tok(full, "kana", "verb", ["kana-wa-akhawatuha", "hollow-verbs", "lam-amr"], "الْفَاءُ رَابِطَةٌ لِجَوَابِ الشَّرْطِ، وَاللَّامُ لَامُ الْأَمْرِ سُكِّنَتْ بَعْدَ الْفَاءِ، وَ" + _k.NAQ["lamr"][0] + "، وَاسْمُهُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى " + ref[0] + cl[0] + ".",
               "The fa ties the answer to the condition; the lam is the lam of command, made quiescent after the fa; an incomplete present verb in jazm after it, by the sukūn; its noun is the hidden «he» (" + ref[1] + ")" + cl[1] + ".",
               "Fâ şartın cevabını bağlar; lâm emir lâmıdır, fâdan sonra sâkin kılınmıştır; onunla meczûm nâkıs muzâri, sükûn ile; ismi gizli «hüve» (" + ref[2] + ")" + cl[2] + ".", punct=p,
               segments=[{"form": "فَ", "lex": "fa", "pos": "conj"}, {"form": "لْ", "lex": "lam-amr", "pos": "part"}, {"form": full[4:], "lex": "kana", "pos": "verb"}])
def ALLADHI(full, lex, case, of, sign=("مَبْنِيٌّ عَلَى السُّكُونِ", "built on sukūn", "sükûn üzere mebnî"), p=None):
    AR, EN, TR = {"nasb": ("نَصْبٍ", "nasb", "mansûb"), "jarr": ("جَرٍّ", "jarr", "mecrûr"), "raf": ("رَفْعٍ", "raf'", "merfû")}[case]
    return PART(full, lex, "اسْمٌ مَوْصُولٌ " + sign[0] + " فِي مَحَلِّ " + AR + " نَعْتٌ لِـ«" + of[0] + "».", "«which», a relative noun, " + sign[1] + ", in the seat of " + EN + " as an adjective of «" + of[1] + "».",
                "«ki o», ism-i mevsûl, " + sign[2] + ", «" + of[2] + "»nin na'tı olarak mahallen " + TR + ".", ["ism-mawsul", "naat-sifa"], pos="pron", p=p)
def BAYNAMA(full, pre=("fa",), p=None):
    return PART(full, "baynama", "«بَيْنَ» ظَرْفُ زَمَانٍ مَنْصُوبٌ بِالْفَتْحَةِ، وَ«مَا» زَائِدَةٌ، وَالْجُمْلَةُ الِاسْمِيَّةُ بَعْدَهُ فِي مَحَلِّ جَرٍّ بِالْإِضَافَةِ (وَقِيلَ: «مَا» كَافَّةٌ فَلَا مَحَلَّ لِلْجُمْلَةِ).",
                "«while» — بَيْنَ is an adverb of time in nasb and مَا is extra; the nominal sentence after it is in the seat of jarr, annexed to it (or مَا stops the annexation, and the sentence has no seat).",
                "«-iken» — «beyne» mansûb zaman zarfı, «mâ» zâid; sonrasındaki isim cümlesi muzâfun ileyh olarak mahallen mecrûr («mâ» kâffe sayılırsa cümlenin mahalli yoktur).", ["maful-fih", "anwa-ma"], p=p, pre=pre, pos="noun")
def HUMA_W(full, ref, extra, lex="huma", b="السُّكُونِ", pre=("wa-hal",)):
    return PART(full, lex, "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى " + b + " فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ، يَعُودُ عَلَى " + ref[0] + extra[0] + ".", "A detached pronoun, built, in the seat of raf' as the mubtadaʾ (" + ref[1] + ")" + extra[1] + ".",
                "Munfasıl zamir, mebnî, mübtedâ olarak mahallen merfû (" + ref[2] + ")" + extra[2] + ".", ["mubtada-khabar", "al-mabni-wal-mudmar"], pre=pre, pos="pron")
_finish = finish
def _tidy(SLUG_CHAPS):
    """the part-by-part lines (كَمَا، كَذَلِكَ، بَيْنَمَا) open with the part, not with the whole word again"""
    for S in SLUG_CHAPS:
        for s in S:
            for x in s["tokens"]:
                a = x["irab"]["ar"]
                for u, v in (("وَكَمَا الْكَافُ", "وَالْكَافُ"), ("وَكَذَلِكَ الْكَافُ", "وَالْكَافُ"), ("وَبَيْنَمَا «بَيْنَ»", "وَ«بَيْنَ»"), ("لِـ«الضَّمِيرِ الْمُسْتَتِرِ فِي «هَاجَتْ»»", "عَلَى الضَّمِيرِ الْمُسْتَتِرِ فِي «هَاجَتْ»"), ("عَلَى «الضَّمِيرِ الْمُسْتَتِرِ فِي «هَاجَتْ»»", "عَلَى الضَّمِيرِ الْمُسْتَتِرِ فِي «هَاجَتْ»"), ("حَالٌ مِنْ ا", "حَالٌ مِنَ ا"), ("نَاصِبٌ مِنْ ا", "نَاصِبٌ مِنَ ا")): a = a.replace(u, v)
                x["irab"]["ar"] = a
                if x["surface"]["full"].startswith("لِ") and a.startswith("فِعْلٌ مُضَارِعٌ مَنْصُوبٌ بِـ«أَنْ» مُضْمَرَةً بَعْدَ لَامِ"):   # the lām of purpose is named, as elsewhere on the shelf
                    i = x["irab"]; i["ar"] = "اللَّامُ لَامُ التَّعْلِيلِ حَرْفُ جَرٍّ، وَ" + x["surface"]["full"][2:] + " " + a; i["en"] = "The lām of purpose, a jarr letter; " + i["en"]; i["tr"] = "Lâm ta'lîl içindir, cer harfi; " + i["tr"]
                x["irab"]["en"] = x["irab"]["en"].replace("; The kaf", "; the kaf"); x["irab"]["tr"] = x["irab"]["tr"].replace("; Kâf", "; kâf")
                x["irab"]["en"] = x["irab"]["en"].replace("«the hidden doer of «are stirred up»»", "«the hidden doer» of «are stirred up»"); x["irab"]["tr"] = x["irab"]["tr"].replace("««hâcet»teki gizli zamir»", "«hâcet»teki gizli zamir")
                if x["surface"]["full"].rstrip("ِ").endswith("ي") and "الْيَاءِ الْمَحْذُوفَةِ" in a:   # the ya is written: الْبَانِي، الْأَفَاعِي
                    i = x["irab"]; i["ar"] = a.replace("الْيَاءِ الْمَحْذُوفَةِ لِلثِّقَلِ", "الْيَاءِ لِلثِّقَلِ"); i["en"] = i["en"].replace("the dropped ya", "the ya"); i["tr"] = i["tr"].replace("düşen yâ", "yâ")
def _nfc(x): return unicodedata.normalize("NFC", x)
_LINKS = [("مُفَاجَأ", "al-kinayat-wal-zuruf-al-mabniyya"), ("جَوَابِ الطَّلَبِ", "jawab-al-talab"), ("الْأَسْمَاءِ الْخَمْسَةِ", "five-nouns"), ("الصَّرْفِ", "mamnu-min-sarf"),
          ("الْجُمْلَةُ[^،]*نَعْت", "jumla-sifa"), ("الْجُمْلَةُ[^،]*حَالٌ", "al-hal-jumla-wa-rabituha"), ("لِاسْمِ الْفَاعِلِ «", "shurut-amal-ism-al-fail"), ("لِلْمَصْدَرِ", "imal-al-masdar")]
def _links(SLUG, CHAPS):
    """(v380-STO) a passage's word leads to the grammar note of the office its own line names, and the word that carries a likeness to the note of the likeness
    (the particle, or the image where the particle is dropped; the lent word of an istiʿāra): research/bayan-passages-379.json"""
    if not SLUG.startswith("bayan-"): return
    def add(x, g):
        if g not in x["grammar"]: x["grammar"].append(g)
    S = {}
    for n, c in enumerate(CHAPS, 1):
        for j, s in enumerate(c, 1):
            S[n, "s%d" % j] = s["tokens"]
            for x in s["tokens"]:
                a = _nfc(x["irab"]["ar"])
                for r, g in _LINKS:
                    if re.search(_nfc(r), a): add(x, g)
                if _nfc("مُفَاجَأ") in a and "idha-shartiyya" in x["grammar"]: x["grammar"].remove("idha-shartiyya")   # the إِذَا of surprise is no condition
    f = ROOT / "research" / "bayan-passages-379.json"
    for r in json.loads(f.read_text(encoding="utf-8"))["records"] if f.exists() else ():
        if r["story"] != SLUG: continue
        q = r["lafz"] if r["kind"] == "istiara" else r["adat"] or r["mushabbah_bihi"]; x = S[r["chapter"], q["sentence"]][q["from"]]
        y = r["type"]
        for g in (["tashbih"] if r["kind"] != "istiara" else ["majaz-murakkab"] if y["istiara"] == "tamthiliyya" else ["istiara"] + ["istiara-tabaiyya"] * y["tabaiyya"]): add(x, g)
def finish(SLUG, TITLES, CHAPS, *a, **k):
    _tidy(CHAPS); _links(SLUG, CHAPS); return _finish(SLUG, TITLES, CHAPS, *a, **k)
def KH_YZL(full, lex, n=""):
    x = NOUN(full, lex, "khk"); w = {"": ("", "", ""), 2: (" ثَانٍ", " a second", " ikinci"), 3: (" ثَالِثٌ", " a third", " üçüncü")}[n]
    x["irab"] = {"ar": "خَبَرٌ" + w[0] + " لِـ«يَزَلْ» مَنْصُوبٌ بِالْفَتْحَةِ.", "en": ("The predicate of «went on», in nasb by the fatḥa." if not n else "A" + w[1][2:] + " predicate of «went on», in nasb by the fatḥa."), "tr": "«Yezel»in" + (w[2] or "") + " haberi, fetha ile mansûb."}
    return x
