"""faraj380_common — three short tales of relief after hardship from the qadi Abū ʿAlī al-Muḥassin al-Tanūkhī (d. 384 AH), each ONE received passage:

  faraj-al-arabiyya-wa-al-barad   al-Faraj baʿd al-shidda 1:181    faraj-al-kis-wa-al-sariya   al-Faraj 3:93    faraj-al-qurud-wa-al-qalanis   Nishwār al-muḥāḍara 2:347

The kit is v376-STO's (stories376_common.py), untouched: the span guard, the vowels guard and the owner's four spelling rules are its own. Added here:
the two books, this batch's slugs (the kit asks for them before it writes), and the few wordings the tales need. Sources: research/sources/faraj-*-src.txt.
"""
import stories376_common as _k
from stories376_common import *            # noqa: F401,F403
from stories376_common import _ns, ROOT, VK
from tabaqat_common import PRE_TXT
from stories365_common import THUMMA, FA_IDHA      # noqa: F401
from fiqh376_common import MAN_M                    # noqa: F401

SLUGS380 = ("faraj-al-arabiyya-wa-al-barad", "faraj-al-kis-wa-al-sariya", "faraj-al-qurud-wa-al-qalanis")
_k.SLUGS376 = tuple(_k.SLUGS376) + SLUGS380; _ns["SLUGS376"] = _k.SLUGS376
_k.BOOK.update({
 "faraj": ("«الْفَرَجُ بَعْدَ الشِّدَّةِ» لِلْقَاضِي أَبِي عَلِيٍّ الْمُحَسِّنِ بْنِ عَلِيٍّ التَّنُوخِيِّ (ت ٣٨٤ هـ)، بِتَحْقِيقِ عَبُّودٍ الشَّالْجِيِّ، دَارُ صَادِرٍ، بَيْرُوتُ ١٣٩٨ هـ / ١٩٧٨ م، خَمْسَةُ أَجْزَاءٍ، كَمَا فِي الْمَكْتَبَةِ الشَّامِلَةِ (كِتَابٌ ١٢٨٢٨)",
           "«al-Faraj baʿd al-shidda» (Relief after Hardship) by the qadi Abū ʿAlī al-Muḥassin ibn ʿAlī al-Tanūkhī (d. 384 AH), ed. ʿAbbūd al-Shāljī, Dār Ṣādir, Beirut 1398 AH / 1978, 5 vols (Shamela book 12828, «ترقيم الكتاب موافق للمطبوع»)",
           "Kadı Ebû Ali el-Muhassin b. Ali et-Tenûhî'nin (ö. 384) «el-Ferec ba'de'ş-şidde» (Sıkıntıdan Sonra Ferahlık) adlı eseri, thk. Abbûd eş-Şâlcî, Dâru Sâdır, Beyrut 1398 / 1978, 5 cilt (Şâmile kitap 12828, «ترقيم الكتاب موافق للمطبوع»)"),
 "nishwar": ("«نِشْوَارُ الْمُحَاضَرَةِ وَأَخْبَارُ الْمُذَاكَرَةِ» لِلْقَاضِي أَبِي عَلِيٍّ الْمُحَسِّنِ بْنِ عَلِيٍّ التَّنُوخِيِّ (ت ٣٨٤ هـ)، ١٣٩١ هـ، ثَمَانِيَةُ أَجْزَاءٍ، كَمَا فِي الْمَكْتَبَةِ الشَّامِلَةِ (كِتَابٌ ١٠٢٧٥)",
             "«Nishwār al-muḥāḍara wa-akhbār al-mudhākara» (Table-talk) by the qadi Abū ʿAlī al-Muḥassin ibn ʿAlī al-Tanūkhī (d. 384 AH), 1391 AH, 8 vols (Shamela book 10275, «ترقيم الكتاب موافق للمطبوع»)",
             "Kadı Ebû Ali el-Muhassin b. Ali et-Tenûhî'nin (ö. 384) «Nişvârü'l-muhâdara ve ahbârü'l-müzâkere» (sohbet hikâyeleri) adlı eseri, 1391, 8 cilt (Şâmile kitap 10275, «ترقيم الكتاب موافق للمطبوع»)"),
})
VK["ptu"] = ("فِعْلٌ مَاضٍ مَبْنِيٌّ لِلْمَجْهُولِ مَبْنِيٌّ عَلَى السُّكُونِ لِاتِّصَالِهِ بِتَاءِ الْمُتَكَلِّمِ، وَالتَّاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ رَفْعٍ نَائِبُ فَاعِلٍ",
             "A past verb in the passive, built on sukūn because the speaker's ta is attached; the ta («I») is its deputy doer, in the seat of raf'",
             "Mütekellim tâsı bitiştiği için sükûn üzere mebnî meçhul mâzî; tâ (ben) nâib-i fâildir, mahallen merfû")
VK["mtus"] = ("فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى السُّكُونِ لِاتِّصَالِهِ بِتَاءِ الْفَاعِلِ فِي مَحَلِّ جَزْمٍ جَوَابُ الشَّرْطِ، وَالتَّاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ رَفْعٍ فَاعِلٌ",
              "A past verb built on sukūn because the doer's ta is attached, in the seat of jazm as the answer of the condition; the ta («I») is its doer, in the seat of raf'",
              "Fâil tâsı bitiştiği için sükûn üzere mebnî mâzî, şartın cevabı olarak mahallen meczûm; tâ (ben) fâildir, mahallen merfû")
PRE_TXT["fa-tal"] = ("الْفَاءُ تَعْلِيلِيَّةٌ، وَ", "The fa gives the reason; ", "Fâ ta'lîl içindir; ")
WIQAYA = ("، وَالنُّونُ لِلْوِقَايَةِ", "; the nūn guards the verb's ending", "; nûn vikâye içindir")
QUOTE1 = (" — وَالْجُمْلَةُ وَمَا بَعْدَهَا فِي مَحَلِّ نَصْبٍ مَقُولُ الْقَوْلِ", "; the sentence and what follows it are what is said, in the seat of nasb", "; cümle ve sonrası mekūlü'l-kavl olarak mahallen mansûb")
def HATTA_IBT(p=None):
    """حَتَّى before a past verb: it opens a clause and says how far the act went; it governs nothing"""
    return PART("حَتَّى", "hatta", "حَرْفُ غَايَةٍ وَابْتِدَاءٍ مَبْنِيٌّ عَلَى السُّكُونِ، دَخَلَ عَلَى الْمَاضِي فَلَا عَمَلَ لَهُ.", "حَتَّى «until», opening a clause and giving the limit; before a past verb it governs nothing.",
                "«Hattâ» gâye ve ibtidâ harfi; mâzînin başında geldiği için amel etmez.", ["ila-hatta-fi-wal-ba-fil-kafiya"], p=p)
def BADAL_I(full, lex, case, p=None):
    """the noun after a demonstrative: its badal, in the same case"""
    c = {"raf": ("مَرْفُوعٌ بِالضَّمَّةِ", "raf'", "merfû"), "nasb": ("مَنْصُوبٌ بِالْفَتْحَةِ", "nasb", "mansûb"), "jarr": ("مَجْرُورٌ بِالْكَسْرَةِ", "jarr", "mecrûr")}[case]
    return tok(full, lex, "noun", ["badal", "asma-al-ishara-wa-sighuha"], "بَدَلٌ مِنِ اسْمِ الْإِشَارَةِ " + c[0] + ".", "A substitute (badal) for the demonstrative, in " + c[1] + " like it.", "İşaret isminden bedel, " + c[2] + ".", punct=p)
def ALLAH_MAFUL(p=None):
    return tok("اللَّهَ", "allah", "propn", ["maful-bihi"], "لَفْظُ الْجَلَالَةِ مَفْعُولٌ بِهِ مَنْصُوبٌ بِالْفَتْحَةِ.", "The name of God, the object, in nasb.", "Lafza-i celâl, mef'ûlün bih, mansûb.", punct=p)
def NEG_MA(full, pre=()):
    return PART(full, "ma-nafiya", "مَا حَرْفُ نَفْيٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا عَمَلَ لَهُ." if not pre else "حَرْفُ نَفْيٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا عَمَلَ لَهُ.", "مَا negates; it governs nothing.", "«Mâ» nefy harfi, amel etmez.", ["anwa-ma"], pre=pre)
PRE_TXT["wa-itir"] = ("الْوَاوُ اعْتِرَاضِيَّةٌ، وَ", "The waw opens a sentence set in between; ", "Vâv i'tirâziyye; ")
MOVED_T = ("، وَحُرِّكَتِ التَّاءُ بِالْكَسْرِ لِالْتِقَاءِ السَّاكِنَيْنِ", "; the ta takes a kasra because two sukūns meet", "; iki sâkin karşılaştığı için tâ kesrelendi")
def MA_ZARF(full, enc, ref, pre=(), p=None):
    """مَعَ with a pronoun, the fronted predicate"""
    return NOUN(full, "maa", "zarf", enc=enc, ref=ref, pre=pre, p=p, note=("، مُتَعَلِّقٌ بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ", "; it hangs on an omitted predicate placed first", "; mahzûf öne alınmış habere müteallik"))
def SENT_NAAT(ar, en, tr):
    """the note of a mubtadaʾ whose sentence is an adjective in raf' of the word named"""
    return (" — وَالْجُمْلَةُ مِنَ الْمُبْتَدَأِ وَالْخَبَرِ فِي مَحَلِّ رَفْعٍ نَعْتٌ لِـ«" + ar + "»", "; the sentence it makes with its predicate is an adjective of «" + en + "», in the seat of raf'", "; haberiyle kurduğu cümle " + tr + " na'tı olarak mahallen merfû")

_finish = finish
def finish(SLUG, TITLES, CHAPS, *a, NOTES=None, **k):
    """the kit's finish(), after two wordings of the shared kit are made whole («An adjective (naʿt) of «…»»; one small letter after a semicolon) and أَنَّ is linked to
    the lesson of its fatḥa; NOTES = {lex: {field: value}}: a stored paradigm's note, set to the use the verb has in this tale (this package's morphology.json only)"""
    import json, re
    for S in CHAPS:
        for s in S:
            for t in s["tokens"]:
                t["irab"]["en"] = re.sub("; (The|A|An) (?=[a-z])", lambda m: "; " + m.group(1).lower() + " ", t["irab"]["en"].replace("An adjective (naʿt) «", "An adjective (naʿt) of «"))
                if t["lex"] == "anna" and "mawadi-fath-anna" not in t["grammar"]: t["grammar"].append("mawadi-fath-anna")
    out = _finish(SLUG, TITLES, CHAPS, *a, **k)
    if NOTES:
        f = ROOT / "content/samples" / SLUG / "morphology.json"; raw = f.read_text(encoding="utf-8"); m = json.loads(raw)
        for lex, d in NOTES.items(): m["verbs"][lex].update(d)
        ind = 1 if raw.startswith("{\n \"") else 2
        f.write_text(json.dumps(m, ensure_ascii=False, indent=ind) + ("\n" if raw.endswith("\n") else ""), encoding="utf-8")
    return out
