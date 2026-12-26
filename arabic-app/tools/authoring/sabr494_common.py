"""sabr494_common — the series «Âlimlerin sabrı / The patience of the scholars» (v494-SAF): six reports, each ONE received passage of a classical book.

  sabr-al-samaka                 al-Dhahabī, Siyar 13:266                 Ibn Abī Ḥātim in Egypt: no time to cook a fish
  sabr-al-bukhari-wa-al-siraj    al-Khaṭīb, Tārīkh Baghdād 2:332          al-Bukhārī lights his lamp fifteen times in a night
  sabr-jabir-wa-al-bair          al-Bukhārī, al-Adab al-mufrad no. 970    Jābir travels a month for one ḥadīth (the ḥadīth itself is not given)
  sabr-asad-wa-al-maa            al-Mālikī, Riyāḍ al-nufūs 1:258          Asad ibn al-Furāt, a cup of water and a purse
  sabr-al-ghazali-wa-al-lusus    al-Subkī, Ṭabaqāt 6:195                  the robbers and the notes
  sabr-ibn-tahir-wa-al-dirham    al-Dhahabī, Siyar 19:367                 the last dirham, swallowed

The subject is Abū Ghudda's («صفحات من صبر العلماء», 2nd ed. 1394/1974): every manifest names the place in his book; the LETTERS are the first source's and
none of his own prose is copied. The kit is v376-STO's over v380's (ilm380_common.py), untouched: the span guard, the vowels guard, the spelling rules.
Added: the five books, the two prayer signs read as their words, and SERIES() — the line every package of the series says about it.
"""
import json, re
import ilm380_common as _u
from ilm380_common import *               # noqa: F401,F403
from ilm380_common import _k, _ns, ROOT, VK
from uyun380_common import JAWAB_LAMMA, JARR_LAMMA, KH_INNA, KH_KANA, KH_MUBT, RADIYA, TAALA, CALLED, ILLA_HASR      # noqa: F401
from nukat491_common import LINK          # noqa: F401

LIST = json.loads((ROOT / "research/stories494saf.json").read_text(encoding="utf-8"))
SLUGS494 = tuple(LIST["slugs"])
_k.SLUGS376 = tuple(sorted(set(_k.SLUGS376) | set(SLUGS494) | set(LIST["easy"]))); _ns["SLUGS376"] = _k.SLUGS376
_k.PUBLISHED = "2026-12-25"

_span1 = _k.span_text
def _span(slug):
    """the signs read as the words they stand for; a mark that runs into the next word is a space; the variant the print sets between two dashes («- فابتاع -») is not a word of the text"""
    return _span1(slug).replace("﵄", " رضي الله عنهما ").replace("- فابتاع -", " ").replace("سقيفته-وكان", "سقيفته وكان").replace("العلو-فكان", "العلو فكان").replace("».ثم", "». ثم")
_k.span_text = _span; _k.guard.__globals__["span_text"] = _span

_k.BOOK.update({
 "siyar": ("«سِيَرُ أَعْلَامِ النُّبَلَاءِ» لِشَمْسِ الدِّينِ مُحَمَّدِ بْنِ أَحْمَدَ الذَّهَبِيِّ (ت ٧٤٨ هـ)، مُؤَسَّسَةُ الرِّسَالَةِ، ط ٣، ١٤٠٥ هـ / ١٩٨٥ م (الشَّامِلَةُ ١٠٩٠٦)",
           "«Siyar aʿlām al-nubalāʾ» (Lives of the Noble) by Shams al-Dīn Muḥammad ibn Aḥmad al-Dhahabī (d. 748 AH), Muʾassasat al-Risāla, 3rd ed. 1405 AH / 1985, 23 vols (Shamela book 10906)",
           "Şemsüddîn Muhammed b. Ahmed ez-Zehebî'nin (ö. 748) «Siyeru a'lâmi'n-nübelâ» (Seçkinlerin Hayatları) adlı eseri, Müessesetü'r-Risâle, 3. bs., 1405 / 1985, 23 cilt (Şâmile kitap 10906)"),
 "tbaghdad": ("«تَارِيخُ بَغْدَادَ» لِأَبِي بَكْرٍ أَحْمَدَ بْنِ عَلِيٍّ الْخَطِيبِ الْبَغْدَادِيِّ (ت ٤٦٣ هـ)، بِتَحْقِيقِ بَشَّارٍ عَوَّادٍ مَعْرُوفٍ، دَارُ الْغَرْبِ الْإِسْلَامِيِّ، ط ١، ١٤٢٢ هـ / ٢٠٠٢ م (الشَّامِلَةُ ٧٣٦)",
              "«Tārīkh Baghdād» by Abū Bakr Aḥmad ibn ʿAlī al-Khaṭīb al-Baghdādī (d. 463 AH), ed. Bashshār ʿAwwād Maʿrūf, Dār al-Gharb al-Islāmī, 1st ed. 1422 AH / 2002 (Shamela book 736)",
              "Ebû Bekr Ahmed b. Ali el-Hatîb el-Bağdâdî'nin (ö. 463) «Târîhu Bağdâd» adlı eseri, thk. Beşşâr Avvâd Ma'rûf, Dârü'l-Garbi'l-İslâmî, 1. bs., 1422 / 2002 (Şâmile kitap 736)"),
 "adabmufrad": ("«الْأَدَبُ الْمُفْرَدُ» لِمُحَمَّدِ بْنِ إِسْمَاعِيلَ الْبُخَارِيِّ (ت ٢٥٦ هـ)، بِتَحْقِيقِ سَمِيرِ بْنِ أَمِينٍ الزُّهَيْرِيِّ، مَكْتَبَةُ الْمَعَارِفِ، الرِّيَاضُ، ط ١، ١٤١٩ هـ / ١٩٩٨ م (الشَّامِلَةُ ٩٦٤٧)",
                 "«al-Adab al-mufrad» by Muḥammad ibn Ismāʿīl al-Bukhārī (d. 256 AH), ed. Samīr ibn Amīn al-Zuhayrī, Maktabat al-Maʿārif, Riyadh, 1st ed. 1419 AH / 1998 (Shamela book 9647)",
                 "Muhammed b. İsmâil el-Buhârî'nin (ö. 256) «el-Edebü'l-müfred» adlı eseri, thk. Semîr b. Emîn ez-Züheyrî, Mektebetü'l-Maârif, Riyad, 1. bs., 1419 / 1998 (Şâmile kitap 9647)"),
 "riyad": ("«رِيَاضُ النُّفُوسِ فِي طَبَقَاتِ عُلَمَاءِ الْقَيْرَوَانِ وَإِفْرِيقِيَّةَ» لِأَبِي بَكْرٍ عَبْدِ اللَّهِ بْنِ مُحَمَّدٍ الْمَالِكِيِّ (ت بَعْدَ ٤٥٣ هـ)، بِتَحْقِيقِ بَشِيرٍ الْبَكُّوشِ، دَارُ الْغَرْبِ الْإِسْلَامِيِّ، ط ٢، ١٤١٤ هـ / ١٩٩٤ م (الشَّامِلَةُ ١٤٨٨٨٣)",
           "«Riyāḍ al-nufūs» (on the scholars of Qayrawān and Ifrīqiya) by Abū Bakr ʿAbd Allāh ibn Muḥammad al-Mālikī (d. after 453 AH), ed. Bashīr al-Bakkūsh, Dār al-Gharb al-Islāmī, 2nd ed. 1414 AH / 1994, 2 vols (Shamela book 148883)",
           "Ebû Bekr Abdullah b. Muhammed el-Mâlikî'nin (ö. 453'ten sonra) «Riyâzü'n-nüfûs» (Kayrevan ve İfrîkıye âlimleri) adlı eseri, thk. Beşîr el-Bekkûş, Dârü'l-Garbi'l-İslâmî, 2. bs., 1414 / 1994, 2 cilt (Şâmile kitap 148883)"),
 "subki": ("«طَبَقَاتُ الشَّافِعِيَّةِ الْكُبْرَى» لِتَاجِ الدِّينِ عَبْدِ الْوَهَّابِ بْنِ عَلِيٍّ السُّبْكِيِّ (ت ٧٧١ هـ)، بِتَحْقِيقِ مَحْمُودٍ الطَّنَاحِيِّ وَعَبْدِ الْفَتَّاحِ الْحُلْوِ، هَجَرُ، ط ٢، ١٤١٣ هـ (الشَّامِلَةُ ٦٧٣٩)",
           "«Ṭabaqāt al-Shāfiʿiyya al-kubrā» by Tāj al-Dīn ʿAbd al-Wahhāb ibn ʿAlī al-Subkī (d. 771 AH), ed. Maḥmūd al-Ṭanāḥī and ʿAbd al-Fattāḥ al-Ḥulw, Hajar, 2nd ed. 1413 AH, 10 vols (Shamela book 6739)",
           "Tâcüddîn Abdülvehhâb b. Ali es-Sübkî'nin (ö. 771) «Tabakātü'ş-Şâfiiyyeti'l-kübrâ» adlı eseri, thk. Mahmûd et-Tanâhî ve Abdülfettâh el-Hulv, Hecer, 2. bs., 1413, 10 cilt (Şâmile kitap 6739)"),
})
_k.PUNCT["subki"] = _k.PUNCT["adhkiya"]

# the e-text of the fish, of Jābir and of the dirham bears its vowels on most of its letters: the kit's «part» («most letters are bare») would not be true of them
_k.VOW["most"] = ("الضَّبْطُ: النَّصُّ الْإِلِكْتُرُونِيُّ مَضْبُوطٌ فِي أَكْثَرِهِ، فَأُبْقِيَ مَا ضُبِطَ فِيهِ إِلَّا مَا ذُكِرَ، وَمَا تَرَكَهُ بِلَا شَكْلٍ فَمِنْ ضَبْطِنَا نَحْنُ، وَكَذَلِكَ تَقْطِيعُ الْجُمَلِ. ",
                   "VOWELLING: the e-text is vowelled for the most part. The vowels it prints are kept, set in the app's spelling, but for those named here; the letters it leaves bare are vowelled by us (editorial), and the division into sentences is ours. ",
                   "HAREKE: elektronik metnin çoğu harekelidir. Bastığı harekeler, burada adı geçenler dışında, uygulamanın imlâsıyla korunmuştur; harekesiz bıraktığı harflerin harekesi ve cümlelere bölme bize aittir (editoryal). ")

def SERIES(janib, no, more=("", "", ""), easy=False):
    """what a package says about the series; `janib`, `no` = the place of the event in Abū Ghudda's book; `easy`: a retelling, whose words are ours"""
    ab = {1: "الْأَوَّلِ", 2: "الثَّانِي", 6: "السَّادِسِ"}[janib]
    a = "الْجَانِبِ " + ab + "، الْخَبَرِ " + no[0]; e = f"part (jānib) {janib}, no. " + no[1]; t = f"{janib}. bölüm (cânib), " + no[1] + ". haber"
    w = (("وَقَدْ أُخِذَتْ مِنَ الْمَصْدَرِ الْأَوَّلِ لَا مِنْ كِتَابِهِ. ", "the event is taken from the first source, not from his book, and the telling is ours. ", "Olay onun kitabından değil, ilk kaynağından alınmıştır; anlatım bizimdir. ") if easy
         else ("وَأَلْفَاظُ النَّصِّ مِنَ الْمَصْدَرِ الْأَوَّلِ. ", "the words come from the first source, not from him. ", "Metinler ondan değil, ilk kaynaklarındandır. "))
    return ("وَهَذِهِ السِّلْسِلَةُ فِي مَوْضُوعِ كِتَابِ عَبْدِ الْفَتَّاحِ أَبِي غُدَّةَ «صَفَحَاتٌ مِنْ صَبْرِ الْعُلَمَاءِ» (ط ٢، حَلَبُ ١٣٩٤ هـ)، وَالْحَادِثَةُ عِنْدَهُ فِي " + a + "، " + w[0] + more[0],
            "THE SERIES «The patience of the scholars» follows the subject of ʿAbd al-Fattāḥ Abū Ghudda's «Ṣafaḥāt min ṣabr al-ʿulamāʾ» (2nd ed., Aleppo 1394/1974), where this event stands in " + e + "; " + w[1] + more[1],
            "«ÂLİMLERİN SABRI» dizisi, Abdülfettâh Ebû Gudde'nin «Safahât min sabri'l-ulemâ» (2. bs., Halep 1394/1974) kitabının konusunu izler; olay onda şuradadır: " + t + ". " + w[2] + more[2])

def whole(CHAPS):
    """wordings of the shared kits made whole, in our packages only: «An adjective (naʿt) of «…»», and the Turkish order «kâne'nin mahzûf haberine»"""
    for S in CHAPS:
        for s in S:
            for t in s["tokens"]:
                i = t["irab"]; i["en"] = i["en"].replace("An adjective (naʿt) «", "An adjective (naʿt) of «"); x = i["tr"].replace("««", "«").replace("»»", "»")
                x = re.sub("mahzûf (kâne'nin|enne'nin|«[^»]+»(?:n?[iıuü]n)) (öne alınmış )?(haberine|na'tına|hâline)", lambda m: m[1] + " " + (m[2] or "") + "mahzûf " + m[3], x)
                i["tr"] = x.replace("mahzûf öne alınmış habere", "öne alınmış mahzûf habere")
_fin = _u.finish
def finish(SLUG, TITLES, CHAPS, *a, **k):
    whole(CHAPS)
    return _fin(SLUG, TITLES, CHAPS, *a, **k)

MURAKKAB = "al-mabni-al-lazim-al-murakkab-al-adadi-wa-bayta-bayta-wa-ithna-ashar"
def NUM_TEEN(first, lex, whole, seat, en, tr, g=()):
    """«خَمْسَ عَشْرَةَ» beside a feminine noun: the two halves of one number; `seat` (ar, en, tr) of the whole"""
    return [PART(first, lex, "الْجُزْءُ الْأَوَّلُ مِنَ الْعَدَدِ الْمُرَكَّبِ «" + whole + "» الْمَبْنِيِّ عَلَى فَتْحِ الْجُزْأَيْنِ " + seat[0] + " — وَذُكِّرَ لِأَنَّ الْمَعْدُودَ مُؤَنَّثٌ.",
                 "The first half of the compound number «" + en + "», built on the fatḥa of both halves, " + seat[1] + " — without the ta, because what is counted is feminine.",
                 "«" + tr + "» mürekkep sayısının ilk cüzü; iki cüz de fetha üzere mebnî, " + seat[2] + " — sayılan müennes olduğu için tâ'sızdır.", ["asma-al-adad-fil-kafiya", MURAKKAB] + list(g), pos="noun"),
            PART("عَشْرَةَ", "ashara", "الْجُزْءُ الثَّانِي مِنَ الْعَدَدِ الْمُرَكَّبِ مَبْنِيٌّ عَلَى الْفَتْحِ لَا مَحَلَّ لَهُ — وَجَاءَ بِالتَّاءِ مُوَافِقًا لِلْمَعْدُودِ الْمُؤَنَّثِ.",
                 "The second half of the compound number, built on fatḥa, with no seat — it has the ta, agreeing with the feminine noun counted.", "Mürekkep sayının ikinci cüzü, fetha üzere mebnî, mahalli yoktur — müennes sayılana uyarak tâ'lıdır.", ["asma-al-adad-fil-kafiya", MURAKKAB], pos="noun")]
