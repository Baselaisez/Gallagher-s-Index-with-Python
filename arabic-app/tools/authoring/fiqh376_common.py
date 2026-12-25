"""fiqh376_common — the kit of v376-FQH: RECEIVED Ḥanafī fiqh on the shelf «الْفِقْه».

Two families of packages, each ONE contiguous span of a classical book, saved first as research/sources/<slug>-src.txt:

  matn     kitab-al-luqata · kitab-al-mawat · kitab-al-sawm-al-hilal · kitab-al-qada — al-Qudūrī's Mukhtaṣar (d. 428), Shamela 124336
  stories  fiqh-al-khawkha · fiqh-sittumiat-dinar · fiqh-al-mal-al-madfun — al-Ṣaymarī (d. 436), Shamela 6651;
           fiqh-la-arju-al-janna — Ibn Nujaym (d. 970), al-Ashbāh, Shamela 1666

What it adds to the import kit (imports371_common — the token DSL):
  span guard      the package's words EQUAL the source file's, one for one; a declared correction (FIX, each on a named witness) is applied to
                  the source's word first, and nothing else may differ — in a hamza's seat or a dotted hāʾ either, which are listed (SPELT)
  layers          printed vowels are kept (al-Ashbāh's e-text is vowelled; al-Qudūrī's and al-Ṣaymarī's are bare, so every vowel is ours)
  own()           the owner's spelling rules for new content (2026-12): no dagger alif — «هَذَا، ذَلِكَ، لَكِنْ، اللَّهُ، لِلَّهِ»
  manifest_fiqh() the attribution, with the line every fiqh package carries: the school's text as received; a ruling is asked of a scholar
  the conditional's helpers (IN, IDHA, MAN_SH …), kāna's (KANA), and the clause seats fiqh prose lives on

RULES: the text is never retold, joined or silently corrected; a case not settled by the grammar is named in the attribution or the hoca list.
"""
import inspect, json, pathlib, re, sys, unicodedata
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import khasais_common as _kc
import tabaqat_common as _tc
from imports371_common import *          # noqa: F401,F403
from imports371_common import ROOT, fold, own_letter, _words, _split, span_text, tokens_of, LEVEL_NAME, REVIEW
from tabaqat_common import VK, ROLE, PRE_TXT, HID_NAME, _pre_txt, _lc, _pf, ENC_TXT, PRON_AR, IBN_SAD  # noqa: F401
import sarf_gen as SG

# ---- three corrections of the shared token DSL, for this kit's texts only (the shared kits' own texts are left as they are) ----
_tc.SIGN["manqy"] = {"raf": ("بِالضَّمَّةِ الْمُقَدَّرَةِ عَلَى الْيَاءِ لِلثِّقَلِ", " (the vowel estimated on the ya)", " (hareke yâ üzerinde takdîrî)"),
                     "nasb": ("بِالْفَتْحَةِ الظَّاهِرَةِ", "", ""),
                     "jarr": ("بِالْكَسْرَةِ الْمُقَدَّرَةِ عَلَى الْيَاءِ لِلثِّقَلِ", " (the vowel estimated on the ya)", " (hareke yâ üzerinde takdîrî)")}
_NOUN371 = NOUN                            # noqa: F405
_TENS = re.compile(r"^(?:[وفبلك]?(?:ال)?|لل)(?:عشر|ثلاث|أربع|خمس|ست|سبع|ثمان|تسع)(?:ون|ين)$")
def NOUN(full, *a, **k):                   # noqa: F811
    """NOUN of the shared kit, with: a manqūṣ whose yāʾ is WRITTEN («الثَّانِي») estimated on the yāʾ, not on a dropped one; the tens
    («عِشْرُونَ») attached to the sound plural, not one of them; the joined noun joined «عَلَى» its word."""
    b = re.sub("[\u064b-\u0652\u0670]", "", full)
    if k.get("sign") == "manq" and b.endswith("ي"): k["sign"] = "manqy"
    if k.get("sign") == "smp" and _TENS.match(b): k["sign"] = "bn"
    t = _NOUN371(full, *a, **k)
    if isinstance(t, dict) and isinstance(t.get("irab"), dict): t["irab"]["ar"] = t["irab"]["ar"].replace("مَعْطُوفٌ لِـ«", "مَعْطُوفٌ عَلَى «")
    return t
def NAME(full, lex, role, case=None, **k): return NOUN(full, lex, role, case, pos="propn", **k)   # noqa: F811  (the shared NAME calls the shared NOUN)

SLUGS376 = ("kitab-al-luqata", "kitab-al-mawat", "kitab-al-sawm-al-hilal", "kitab-al-qada",
            "fiqh-al-khawkha", "fiqh-sittumiat-dinar", "fiqh-al-mal-al-madfun", "fiqh-la-arju-al-janna",
            # stage two: the worship chapters of al-Qudūrī
            "kitab-al-wudu", "kitab-al-tayammum", "kitab-al-salat-al-mawaqit", "kitab-al-salat-al-shurut", "kitab-al-zakat", "kitab-al-sawm-al-udhr",
            # stage three: the authority books with their reasons — al-Hidāya and al-Ikhtiyār
            "fiqh-hidaya-niyyat-al-wudu", "fiqh-hidaya-waqt-al-zuhr", "fiqh-hidaya-khata-al-zakat", "fiqh-hidaya-al-luqata", "fiqh-hidaya-al-wadia", "fiqh-hidaya-al-ariya",
            "fiqh-mukhtar-al-sulh", "fiqh-mukhtar-al-waqf",
            # stage four: al-Mukhtār itself, the matn, for the student's first authority text
            "fiqh-mukhtar-al-tarawih", "fiqh-mukhtar-al-sawm", "fiqh-mukhtar-al-akl", "fiqh-mukhtar-al-adhan", "fiqh-mukhtar-al-miyah",
            # stage five: three contracts of trust in the matn of al-Mukhtār
            "fiqh-mukhtar-al-luqata", "fiqh-mukhtar-al-ariya", "fiqh-mukhtar-al-wadia",
            # stage six (v491-STA): the prayer of the sick, al-Qudūrī; its script sets its own date
            "kitab-al-salat-al-marid")
PUBLISHED = "2026-12-23"

_src = inspect.getsource(_kc.finish).replace('p.startswith("khasais-")', "p in SLUGS376").replace("Khaṣāʾiṣ reading", "v376-FQH package")
assert _src.count("p in SLUGS376") == 3, "the finish's sibling test moved"
_ns = dict(_kc.__dict__); _ns["SLUGS376"] = SLUGS376
exec(compile(_src, __file__ + ":finish", "exec"), _ns); _ffinish = _ns["finish"]

# ---- the owner's spelling -----------------------------------------------------------------------------------------------
def own_s(x):
    x = unicodedata.normalize("NFC", x)
    x = re.sub("(?<![\u0621-\u064a])((?:[وفبت][\u064e\u0650])?ا)ل(?:ل[\u064b-\u0652\u0670]*)ه(?=[\u064e-\u0650])", lambda m: m.group(1) + "للَّه", x)
    x = re.sub("(?<![\u0621-\u064a])لِل[\u064b-\u0652\u0670]*هِ(?![\u0621-\u064a])", "لِلَّهِ", x)
    x = x.replace("ىٰ", "ى").replace("ٰ", "َ")
    x = re.sub("\u064e\u064e+", "\u064e", unicodedata.normalize("NFC", x))
    return unicodedata.normalize("NFC", x)
def own(o):
    """the four rules on every Arabic string this kit writes: tokens, segments, iʿrāb lines, titles, the attribution"""
    if isinstance(o, str): return own_s(o)
    if isinstance(o, list): return [own(i) for i in o]
    if isinstance(o, tuple): return tuple(own(i) for i in o)
    if isinstance(o, dict): return {k: own(v) for k, v in o.items()}
    return o

# ---- the span guard --------------------------------------------------------------------------------------------------------
def guard(slug, CHAPS, fix=()):
    """fix = [(printed word, the word now, which occurrence of the printed word — 1, 2 …)] — every declared correction; returns (n, our vowels, spelt, changed)"""
    src, mine = _words(span_text(slug)), tokens_of(CHAPS)
    for a, b, k in fix:
        at = [i for i, x in enumerate(src) if x == a]
        assert len(at) >= k, ("the correction's place", a, at)
        src[at[k - 1]] = b
    if [fold(x) for x in src] != [fold(x) for x in mine]:
        import difflib
        A, B = [fold(x) for x in src], [fold(x) for x in mine]
        raise AssertionError(("the package's words are not the span's", slug,
                              [(op, A[i:j], B[k:l]) for op, i, j, k, l in difflib.SequenceMatcher(a=A, b=B, autojunk=False).get_opcodes() if op != "equal"][:8]))
    spelt, changed, ours = [], [], 0
    for a, b in zip(src, mine):
        A, B = _split(a), _split(b)
        if [x[0] for x in A] != [x[0] for x in B]: spelt.append((a, b))
        for (la, ma), (lb, mb) in zip(A, B):
            if ma == mb or lb == "ا": continue
            if fold(a) in ("الله", "لله", "والله") : continue
            if set(ma) <= set(mb): ours += 1; continue
            changed.append((a, b, la, ma, mb))
    return len(src), ours, spelt, changed

WORDS5 = {"fiqh-mukhtar-al-tarawih", "fiqh-mukhtar-al-sawm", "fiqh-mukhtar-al-akl", "fiqh-mukhtar-al-adhan", "fiqh-mukhtar-al-miyah",
          "fiqh-mukhtar-al-luqata", "fiqh-mukhtar-al-ariya", "fiqh-mukhtar-al-wadia", "kitab-al-salat-al-marid"}
def words5(x):
    """The shared kit's English says «conjoined to the word before to «X»» and «An adjective (naʿt) «X»»; and «لِلصَّلَوَاتِ» names its noun «وَلصَّلَوَاتِ».
    The new packages say it rightly; the older ones (61 packages) are not touched here: their iʿrāb text is guarded."""
    if isinstance(x, list): return [words5(y) for y in x]
    if isinstance(x, dict): return {k: words5(v) for k, v in x.items()}
    if not isinstance(x, str): return x
    x = x.replace("conjoined to the word before to «", "conjoined to «").replace("An adjective (naʿt) «", "An adjective (naʿt) of «").replace("««", "«").replace("»»", "»")
    return re.sub("اللَّامُ حَرْفُ جَرٍّ، وَل(?=[\u0621-\u064a][\u064b-\u0650]?\u0651)", "اللَّامُ حَرْفُ جَرٍّ، وَال", x)
def finish(SLUG, TITLES, CHAPS, NEW_GLOSS, MANIFEST, GLOSS_HERE=None, LEMMA_HERE=None, V_NEW=None, FIX=(), CHANGED=()):
    assert SLUG in SLUGS376, SLUG
    if SLUG in WORDS5: CHAPS[:] = words5(CHAPS)
    CHAPS[:] = own(CHAPS)
    for sid, i, a, b in own_letter(CHAPS): print("  own letter", sid, i, "«" + a[:40] + "…» →", "«" + b[:40] + "…»")
    n, ours, spelt, changed = guard(SLUG, CHAPS, FIX)
    assert [(a, own_s(b)) for a, b, *_ in changed] == [tuple(own(c)) for c in CHANGED], ("a printed vowel was changed and is not declared", changed)
    print(SLUG, "— the span guard:", n, "words are the source's, in order;", len(FIX), "declared corrections; spelt:", spelt)
    # a prose line must not carry the kit's own spellings either
    return _ffinish(SLUG, own(TITLES), CHAPS, own(NEW_GLOSS), own(MANIFEST), own(GLOSS_HERE or {}), LEMMA_HERE, V_NEW)

# ---- the books --------------------------------------------------------------------------------------------------------------
BOOKS = {
 "quduri": ("«الْمُخْتَصَرُ» لِأَبِي الْحُسَيْنِ أَحْمَدَ بْنِ مُحَمَّدٍ الْقُدُورِيِّ الْحَنَفِيِّ (ت ٤٢٨ هـ)، بِتَحْقِيقِ كَامِلِ مُحَمَّدِ عُوَيْضَةَ، دَارُ الْكُتُبِ الْعِلْمِيَّةِ، ط ١، ١٤١٨ هـ / ١٩٩٧ م (الشَّامِلَةُ ١٢٤٣٣٦)",
            "al-Qudūrī's «Mukhtaṣar» (Abū al-Ḥusayn Aḥmad b. Muḥammad, d. 428 AH / 1037), the first matn of the Ḥanafī school, ed. Kāmil Muḥammad Muḥammad ʿUwayḍa, Dār al-Kutub al-ʿIlmiyya, 1st ed. 1418 / 1997 (Shamela book 124336)",
            "Kudûrî'nin «el-Muhtasar»ı (Ebü'l-Hüseyn Ahmed b. Muhammed, ö. 428 / 1037), Hanefî mezhebinin ilk metni; nşr. Kâmil Muhammed Muhammed Uveyda, Dârü'l-Kütübi'l-İlmiyye, 1. bs., 1418 / 1997 (Şâmile kitap 124336)"),
 "saymari": ("«أَخْبَارُ أَبِي حَنِيفَةَ وَأَصْحَابِهِ» لِأَبِي عَبْدِ اللهِ الْحُسَيْنِ بْنِ عَلِيٍّ الصَّيْمَرِيِّ (ت ٤٣٦ هـ)، عَالَمُ الْكُتُبِ، بَيْرُوتُ، ط ٢، ١٤٠٥ هـ / ١٩٨٥ م (الشَّامِلَةُ ٦٦٥١)",
             "al-Ṣaymarī's «Akhbār Abī Ḥanīfa wa-Aṣḥābih» (Abū ʿAbd Allāh al-Ḥusayn b. ʿAlī, the Ḥanafī judge, d. 436 AH / 1045), ʿĀlam al-Kutub, Beirut, 2nd ed. 1405 / 1985 (Shamela book 6651, which warns that this reissue has misprints)",
             "Saymerî'nin «Ahbâru Ebî Hanîfe ve ashâbih»i (Ebû Abdullah el-Hüseyn b. Ali, Hanefî kadısı, ö. 436 / 1045), Âlemü'l-Kütüb, Beyrut, 2. bs., 1405 / 1985 (Şâmile kitap 6651; Şâmile bu baskıda dizgi hataları bulunduğunu bildirir)"),
 "ashbah": ("«الْأَشْبَاهُ وَالنَّظَائِرُ عَلَى مَذْهَبِ أَبِي حَنِيفَةَ النُّعْمَانِ» لِزَيْنِ الدِّينِ ابْنِ نُجَيْمٍ (ت ٩٧٠ هـ)، دَارُ الْكُتُبِ الْعِلْمِيَّةِ، ط ١، ١٤١٩ هـ / ١٩٩٩ م (الشَّامِلَةُ ١٦٦٦)",
            "Ibn Nujaym's «al-Ashbāh wa-l-Naẓāʾir» (Zayn al-Dīn b. Ibrāhīm, d. 970 AH / 1563), notes by Zakariyyā ʿUmayrāt, Dār al-Kutub al-ʿIlmiyya, 1st ed. 1419 / 1999 (Shamela book 1666)",
            "İbn Nüceym'in «el-Eşbâh ve'n-nezâir»i (Zeynüddîn b. İbrâhim, ö. 970 / 1563), hâşiye: Zekeriyyâ Umeyrât, Dârü'l-Kütübi'l-İlmiyye, 1. bs., 1419 / 1999 (Şâmile kitap 1666)"),
}
FATWA = ("وَهٰذَا نَصُّ الْمَذْهَبِ الْحَنَفِيِّ كَمَا وَرَدَ، يُقْرَأُ هُنَا لِتَعَلُّمِ الْعَرَبِيَّةِ، وَلَيْسَ فَتْوَى؛ فَمَنْ نَزَلَتْ بِهِ مَسْأَلَةٌ سَأَلَ عَنْهَا عَالِمًا. ",
         "THIS IS THE ḤANAFĪ TEXT AS RECEIVED, read here to learn Arabic. It is not a fatwa: for a ruling on your own case, ask a scholar. ",
         "BU, HANEFÎ METNİNİN GELDİĞİ HÂLİDİR; burada Arapça öğrenmek için okunur. Fetva değildir: kendi meselenin hükmünü bir âlime sor. ")
WIT = {"jawhara": ("«الْجَوْهَرَةُ النَّيِّرَةُ» لِلْحَدَّادِيِّ (ت ٨٠٠ هـ)، الْمَطْبَعَةُ الْخَيْرِيَّةُ ١٣٢٢ هـ (الشَّامِلَةُ ٢١٥٩٦)", "al-Ḥaddādī's commentary «al-Jawhara al-nayyira» (d. 800), al-Maṭbaʿa al-Khayriyya, 1322 (Shamela 21596)",
                   "Haddâdî'nin şerhi «el-Cevheretü'n-neyyire» (ö. 800), el-Matbaatü'l-Hayriyye, 1322 (Şâmile 21596)"),
       "lubab": ("«اللُّبَابُ» لِلْمَيْدَانِيِّ (ت ١٢٩٨ هـ) (الشَّامِلَةُ ٢١٤٩٦)", "al-Maydānī's commentary «al-Lubāb» (d. 1298) (Shamela 21496)", "Meydânî'nin şerhi «el-Lübâb» (ö. 1298) (Şâmile 21496)")}
# ---- (stage five) the open points read once more beside ten Hanafi books in the Shamela dump (owner's ruling, 2026-12-23): a point a book settles is closed with its place ----
WB = {"Jawhara": ("al-Ḥaddādī (d. 800), al-Jawhara al-nayyira, al-Maṭbaʿa al-Khayriyya 1322", 21596), "ʿInāya": ("al-Bābartī (d. 786), al-ʿInāya, al-Ḥalabī", 9403),
 "Fatḥ": ("Ibn al-Humām (d. 861), Fatḥ al-qadīr, al-Ḥalabī", 21744), "Tabyīn": ("al-Zaylaʿī (d. 743), Tabyīn al-ḥaqāʾiq, with al-Shalabī's marginalia", 23023),
 "Badāʾiʿ": ("al-Kāsānī (d. 587), Badāʾiʿ al-ṣanāʾiʿ", 8183), "Baḥr": ("Ibn Nujaym (d. 970), al-Baḥr al-rāʾiq", 12227), "Majmaʿ": ("Shaykhī-zāde (d. 1078), Majmaʿ al-anhur", 21644),
 "Hindiyya": ("al-Fatāwā al-Hindiyya", 21640), "Radd": ("Ibn ʿĀbidīn (d. 1252), Radd al-muḥtār, al-Ḥalabī", 21613), "Mabsūṭ": ("al-Sarakhsī (d. 483), al-Mabsūṭ", 5423),
 "Lubāb": ("al-Maydānī (d. 1298), al-Lubāb", 21496), "Taṣḥīḥ": ("Ibn Quṭlūbughā (d. 879), al-Taṣḥīḥ wa-l-tarjīḥ, ed. Ḍiyāʾ Yūnus, DKI 1423 / 2003", 985), "Ikhtiyār": ("al-Mawṣilī (d. 683), al-Ikhtiyār", 1066)}
# slug → {number of the point in the script's hoca list: (en, tr)}
SETTLED = {
 "fiqh-hidaya-al-ariya": {0: ("al-Atqānī allows both: nasb with «mā» as a relative noun, as read here, and raf' with «mā» as maṣdariyya (al-Shalabī on Tabyīn 5:88)", "Atkānî ikisine de izin verir: burada okunduğu gibi «mâ» ism-i mevsûl ile mansûb, «mâ» masdariyye ile merfû (Şelebî, Tabyîn hâşiyesi 5:88)"),
   1: ("so Jawhara 1:352 «فَيَرْجِعُ عَلَيْهِ», and ʿInāya 9:14", "Jawhara 1:352 «فَيَرْجِعُ عَلَيْهِ» ve ʿInāya 9:14 böyledir")},
 "fiqh-hidaya-al-luqata": {1: ("raf', as ʿInāya 6:119 vowels it: «يَضْمَنُ»", "merfû: ʿInāya 6:119 «يَضْمَنُ» harekeler")},
 "fiqh-hidaya-al-wadia": {0: ("Form II: the same words are vowelled «فَلَوْ ضَمَّنَّاهُ لَامْتَنَعَ النَّاسُ» in Tabyīn 3:192 and Fatḥ 5:291", "tef'îl bâbı: aynı söz Tabyīn 3:192 ve Fatḥ 5:291'de «فَلَوْ ضَمَّنَّاهُ لَامْتَنَعَ النَّاسُ» diye harekelidir"),
   1: ("so ʿInāya 8:487 in words", "ʿInāya 8:487 açıkça böyle söyler")},
 "fiqh-hidaya-khata-al-zakat": {0: ("the print's letters are kept, and the passive «يُبْتَنَى» is the commoner in these books (Ikhtiyār 1:58, 2:34, and 130 places in all against 51 of the active)", "baskının harfleri korundu; bu kitaplarda meçhul «يُبْتَنَى» daha çoktur (Ikhtiyār 1:58, 2:34; toplam 130 yer, malum 51 yer)"),
   1: ("a matter of spelling: ʿInāya 2:276 writes «لَا يُجْزِيهِ» with the hamza eased; the same Form IV verb", "yalnız imlâ: ʿInāya 2:276 hemzeyi hafifleterek «لَا يُجْزِيهِ» yazar; aynı if'âl fiilidir")},
 "fiqh-hidaya-niyyat-al-wudu": {0: ("nasb: ʿInāya 1:33–34 says that «ويرتب» is joined to «ويستوعب» and that all of it is said of what is recommended; the raf' is its e-text's", "mansûb: ʿInāya 1:33–34 «ويرتب»in «ويستوعب»ye ma'tûf olduğunu ve sözün müstehap hakkında olduğunu söyler; merfû hareke e-metnindir"),
   1: ("«غَسْلًا» with fatḥa: Ikhtiyār 1:7 on this very proof", "fetha ile «غَسْلًا»: Ikhtiyār 1:7, aynı delilde")},
 "fiqh-mukhtar-al-waqf": {0: ("raf': Jawhara 1:333, ʿInāya 6:203, Fatḥ 6:203, Tabyīn 3:325 and Baḥr 5:202 all vowel «وَالتَّصَدُّقُ بِالْمَنْفَعَةِ»", "merfû: Jawhara 1:333, ʿInāya 6:203, Fatḥ 6:203, Tabyīn 3:325 ve Baḥr 5:202 hepsi «وَالتَّصَدُّقُ بِالْمَنْفَعَةِ» harekeler")},
 "fiqh-mukhtar-al-adhan": {2: ("so Hindiyya 1:53 «لِغَيْرِ الصَّلَوَاتِ الْخَمْسِ وَالْجُمُعَةِ», and ʿInāya 1:240", "Hindiyya 1:53 «لِغَيْرِ الصَّلَوَاتِ الْخَمْسِ وَالْجُمُعَةِ» ve ʿInāya 1:240 böyledir")},
 "fiqh-mukhtar-al-akl": {1: ("Majmaʿ 2:524 has the same «لِئَلَّا يَسْتَحِيَ الضَّيْفُ»; Hindiyya 5:336 writes «يَسْتَحْيِيَ»: both forms are sound", "Majmaʿ 2:524'te de «لِئَلَّا يَسْتَحِيَ الضَّيْفُ»; Hindiyya 5:336 «يَسْتَحْيِيَ» yazar: iki şekil de doğrudur"),
   3: ("raf' also in Hindiyya 5:336, which quotes the passage: «وَحَرَامٌ، وَهُوَ الْأَكْلُ فَوْقَ الشِّبَعِ»", "Pasajı aktaran Hindiyya 5:336'da da merfû: «وَحَرَامٌ، وَهُوَ الْأَكْلُ فَوْقَ الشِّبَعِ»")},
 "fiqh-mukhtar-al-miyah": {2: ("jarr: Jawhara 1:16 «إلَّا جِلْدَ الْخِنْزِيرِ وَالْآدَمِيِّ», ʿInāya 1:92–93", "mecrûr: Jawhara 1:16 «إلَّا جِلْدَ الْخِنْزِيرِ وَالْآدَمِيِّ», ʿInāya 1:92–93")},
 "fiqh-mukhtar-al-tarawih": {1: ("the wording is the ḥadīth's own: «فَصَلُّوهَا مَا بَيْنَ الْعِشَاءِ إلَى طُلُوعِ الْفَجْرِ» (Jawhara 1:57, ʿInāya 1:224, Tabyīn 1:81), and it bears out the jarr of «الْعِشَاءِ»", "bu, hadisin kendi lafzıdır: «فَصَلُّوهَا مَا بَيْنَ الْعِشَاءِ إلَى طُلُوعِ الْفَجْرِ» (Jawhara 1:57, ʿInāya 1:224, Tabyīn 1:81); «الْعِشَاءِ»nin mecrûr oluşunu da doğrular")},
 "fiqh-mukhtar-al-luqata": {0: ("the same words are vowelled «وَأَيُّهُمَا ضَمِنَ لَا يَرْجِعُ» in Majmaʿ 1:706, Tabyīn 4:251, Baḥr 5:166 and Radd 4:280", "aynı söz Majmaʿ 1:706, Tabyīn 4:251, Baḥr 5:166 ve Radd 4:280'de «وَأَيُّهُمَا ضَمِنَ لَا يَرْجِعُ» diye harekelidir")},
 "fiqh-mukhtar-al-ariya": {0: ("so the commentary 3:57 and Majmaʿ 2:348 in words", "şerh 3:57 ve Majmaʿ 2:348 açıkça böyle söyler"), 1: ("Tabyīn 5:86 has the word that is left out: «إلَّا أَنْ يَكُونَ ذَلِكَ خِلَافًا إلَى خَيْرٍ»", "Tabyīn 5:86 düşen kelimeyi verir: «إلَّا أَنْ يَكُونَ ذَلِكَ خِلَافًا إلَى خَيْرٍ»")},
 "fiqh-mukhtar-al-wadia": {0: ("the same case is told as «عَادَ إلَى الِاعْتِرَافِ» in Jawhara 1:348 and Hindiyya 4:352, and in Taṣḥīḥ p. 301", "aynı mesele Jawhara 1:348, Hindiyya 4:352 ve Taṣḥīḥ s. 301'de «عَادَ إلَى الِاعْتِرَافِ» diye anlatılır")},
 "kitab-al-luqata": {0: ("so Jawhara 1:357, ʿInāya 6:126, Tabyīn 3:305 and Majmaʿ 1:707", "Jawhara 1:357, ʿInāya 6:126, Tabyīn 3:305 ve Majmaʿ 1:707 böyledir"),
   1: ("active in Jawhara 1:357 and Majmaʿ 1:707; ʿInāya 6:126 has the passive", "Jawhara 1:357 ve Majmaʿ 1:707'de malum; ʿInāya 6:126'da meçhul"),
   2: ("the matn in Lubāb 2:211 has «الرجل» too; Jawhara 1:357 has «رجل»", "Lubāb 2:211'deki metinde de «الرجل»; Jawhara 1:357'de «رجل»")},
 "kitab-al-mawat": {0: ("with shadda in Tabyīn 6:35 and Baḥr 8:239, and in the words of ʿInāya 10:72 («فَإِذَا حَجَّرَ أَرْضًا»)", "Tabyīn 6:35 ve Baḥr 8:239'da, ʿInāya 10:72'nin kendi sözünde de («فَإِذَا حَجَّرَ أَرْضًا») şeddeli")},
 "kitab-al-qada": {0: ("Fatḥ 7:252 quotes al-Qudūrī's words with nasb, «وَيَكُونَ»", "Fatḥ 7:252 Kudûrî'nin sözünü mansûb aktarır: «وَيَكُونَ»"), 1: ("raf' also in ʿInāya 7:264: «يُسَلَّمُ إلَيْهِ»", "ʿInāya 7:264'te de merfû: «يُسَلَّمُ إلَيْهِ»"),
   2: ("the matn has the yāʾ of the active in Lubāb 4:80 and Taṣḥīḥ p. 444 as well; the commentators ʿInāya 7:266 and Fatḥ 7:266 have the passive «يُنَادَى»", "metin Lubāb 4:80 ve Taṣḥīḥ s. 444'te de malumun yâsıyladır; ʿInāya 7:266 ve Fatḥ 7:266 meçhul «يُنَادَى» der"),
   3: ("a condition of preference in the matn of Kanz as well (Tabyīn 4:176) and in Fatḥ 7:256", "Kenz metninde de (Tabyīn 4:176) ve Fatḥ 7:256'da evleviyet şartıdır")},
 "kitab-al-sawm-al-hilal": {0: ("the kāna stands in the open in Jawhara 1:137 and ʿInāya 2:322: «رَجُلًا كَانَ أَوْ امْرَأَةً»", "kâne Jawhara 1:137 ve ʿInāya 2:322'de açıkça vardır: «رَجُلًا كَانَ أَوْ امْرَأَةً»")},
 "kitab-al-sawm-al-udhr": {0: ("the matn in Lubāb 1:170 has the tanwīn, «رمضانٌ آخر»; ʿInāya 2:354 and Badāʾiʿ 2:104 leave it off", "Lubāb 1:170'teki metinde tenvinlidir: «رمضانٌ آخر»; ʿInāya 2:354 ve Badāʾiʿ 2:104 tenvinsizdir"),
   1: ("the matn in Lubāb 1:170 has these words and no more", "Lubāb 1:170'teki metin de tam böyledir")},
 "kitab-al-wudu": {0: ("nasb: ʿInāya 1:33–34 explains all three as recommended and joined; the raf' is the e-texts'", "mansûb: ʿInāya 1:33–34 üçünü de müstehap ve ma'tûf diye açıklar; merfû hareke e-metinlerindir"), 1: ("raf': ʿInāya 1:17 and Fatḥ 1:17", "merfû: ʿInāya 1:17 ve Fatḥ 1:17"),
   2: ("al-Hidāya's matn (ʿInāya 1:20) has «الإناء» and no «ثلاثا»; the print is kept", "Hidâye metninde (ʿInāya 1:20) «الإناء» vardır, «ثلاثا» yoktur; baskı korundu")},
 "kitab-al-tayammum": {0: ("the matn in Lubāb 1:31 and 1:33 has both words as here; ʿInāya 1:125 has «يَدَيْهِ» too", "Lubāb 1:31 ve 1:33'teki metin iki yerde de buradaki gibidir; ʿInāya 1:125'te de «يَدَيْهِ»")},
 "kitab-al-salat-al-mawaqit": {0: ("the matn in Lubāb 1:55 has «وقت الصبح» too", "Lubāb 1:55'teki metinde de «وقت الصبح»")},
 "kitab-al-salat-al-shurut": {0: ("the matn in Lubāb 1:64 has «بإخبار» too", "Lubāb 1:64'teki metinde de «بإخبار»"), 1: ("«أَيِّ جِهَةٍ قَدَرَ» in ʿInāya 1:270, Tabyīn 1:101 and Baḥr 1:302", "ʿInāya 1:270, Tabyīn 1:101 ve Baḥr 1:302'de «أَيِّ جِهَةٍ قَدَرَ»"),
   2: ("«وَبَنَى عَلَيْهَا» in Lubāb 1:64 and Hindiyya 1:64", "Lubāb 1:64 ve Hindiyya 1:64'te «وَبَنَى عَلَيْهَا»")},
 "kitab-al-zakat": {0: ("«بماله» stands in Lubāb 1:137 and ʿInāya 2:160, so the sense translated is sure; nothing was added to the text", "«بماله» Lubāb 1:137 ve ʿInāya 2:160'ta vardır, tercüme edilen anlam kesindir; metne bir şey eklenmedi"),
   1: ("raf' in Jawhara 1:122 and ʿInāya 2:209", "Jawhara 1:122 ve ʿInāya 2:209'da merfû"), 2: ("ʿInāya 2:169 and Fatḥ 2:169 have the active participle in both places", "ʿInāya 2:169 ve Fatḥ 2:169 iki yerde de ism-i fâildir")},
}
# which view the scholars of the school hold the stronger, in the words of the book that gives the preferences on al-Qudūrī; never ours
PREF = {
 "fiqh-hidaya-waqt-al-zuhr": ("مِثْلَانِ: «وَهُوَ الْمُخْتَارُ» وَ«الصَّحِيحُ عَنْ أَبِي حَنِيفَةَ» (التَّصْحِيحُ ص ١٥٣)، وَفِي رَدِّ الْمُحْتَارِ ١: ٣٥٩ نَقْلُ الْقَوْلِ بِالْمِثْلِ أَيْضًا",
   "two shadows: «the chosen view», «the sound one from Abū Ḥanīfa» (Taṣḥīḥ p. 153). Radd 1:359 gives also the words of al-Ṭaḥāwī («we take the one shadow») and of al-Fayḍ («people act on it today and the fatwa is by it»), and answers that this does not make it the school's view; it holds best not to delay the noon prayer past one shadow nor pray the afternoon prayer before two",
   "iki misil: «muhtâr olan», «Ebû Hanîfe'den sahih olan» (Taṣḥīḥ s. 153). Radd 1:359, Tahâvî'nin («bir misli alırız») ve el-Feyz'in («bugün halkın ameli budur, fetva da bununladır») sözlerini de nakleder ve bunun mezhebin görüşü olduğunu göstermediğini söyler; en güzeli öğleyi bir misilden sonraya bırakmamak, ikindiyi iki misilden önce kılmamaktır der"),
 "fiqh-hidaya-khata-al-zakat": ("لَا إِعَادَةَ: «جَوَابُ ظَاهِرِ الرِّوَايَةِ» (التَّصْحِيحُ ص ٢٠١)", "no second payment: «the answer of the manifest transmission», followed by al-Maḥbūbī and al-Nasafī (Taṣḥīḥ p. 201)", "yeniden verilmez: «zâhirü'r-rivâyenin cevabı»; Mahbûbî ve Nesefî bunu izler (Taṣḥīḥ s. 201)"),
 "fiqh-hidaya-al-luqata": ("«وَالصَّحِيحُ قَوْلُ أَبِي حَنِيفَةَ» (التَّصْحِيحُ ص ٣٠٥)", "«and the sound view is Abū Ḥanīfa's» (al-Isbījābī, in Taṣḥīḥ p. 305)", "«sahih olan Ebû Hanîfe'nin görüşüdür» (İsbîcâbî; Taṣḥīḥ s. 305)"),
 "fiqh-mukhtar-al-waqf": ("الْفَتْوَى عَلَى قَوْلِ أَبِي يُوسُفَ وَمُحَمَّدٍ (التَّصْحِيحُ ص ٢٨٨–٢٨٩)، بِخِلَافِ مَا عَلَيْهِ الْمَتْنُ هُنَا",
   "NOT the view this matn is written by: «the fatwa in waqf is by the view of Abū Yūsuf and Muḥammad»; the mashāyikh of Balkh took Abū Yūsuf's, those of Bukhārā Muḥammad's (Taṣḥīḥ pp. 288–289)",
   "bu metnin yazıldığı görüş DEĞİL: «vakıfta fetva Ebû Yûsuf ile Muhammed'in görüşüne göredir»; Belh meşâyihi Ebû Yûsuf'unkini, Buhârâ meşâyihi Muhammed'inkini almıştır (Taṣḥīḥ s. 288–289)"),
 "kitab-al-salat-al-mawaqit": ("آخِرُ الظُّهْرِ مِثْلَانِ «وَهُوَ الْمُخْتَارُ» (التَّصْحِيحُ ص ١٥٣)؛ وَالشَّفَقُ الْبَيَاضُ عِنْدَ ابْنِ قُطْلُوبُغَا، وَنَقَلَ عَنْ غَيْرِهِ أَنَّ الْفَتْوَى عَلَى الْحُمْرَةِ (ص ١٥٤–١٥٦)",
   "the noon prayer ends at two shadows, «the chosen view» (Taṣḥīḥ p. 153); the shafaq: others say «the fatwa is on the redness», Ibn Quṭlūbughā answers that the whiteness is sounder (Taṣḥīḥ pp. 154–156)",
   "öğle iki misilde biter, «muhtâr olan» (Taṣḥīḥ s. 153); şafak: başkaları «fetva kızıllık üzerinedir» der, İbn Kutluboğa beyazlığın daha sahih olduğu cevabını verir (Taṣḥīḥ s. 154–156)"),
 "kitab-al-zakat": ("مَا زَادَ عَلَى الْمِئَتَيْنِ: «الصَّحِيحُ قَوْلُ أَبِي حَنِيفَةَ» (التَّصْحِيحُ ص ١٩٨)", "on what is above two hundred dirhams: «the sound view is Abū Ḥanīfa's» (Taṣḥīḥ p. 198)", "iki yüz dirhemi aşan kısımda: «sahih olan Ebû Hanîfe'nin görüşüdür» (Taṣḥīḥ s. 198)"),
 "kitab-al-mawat": ("إِذْنُ الْإِمَامِ: اخْتَارَ قَوْلَ أَبِي حَنِيفَةَ الْبُرْهَانِيُّ وَالنَّسَفِيُّ (التَّصْحِيحُ ص ٣١١)", "on the ruler's leave: al-Burhānī, al-Nasafī and others chose Abū Ḥanīfa's view (Taṣḥīḥ p. 311)", "imamın izni konusunda: Burhânî, Nesefî ve başkaları Ebû Hanîfe'nin görüşünü seçmiştir (Taṣḥīḥ s. 311)"),
}
def witness_note(SLUG, hoca):
    """→ (the points still open, the note's sentences on what the books settled and which view they prefer)"""
    import re as _re
    st = SETTLED.get(SLUG, {}); pf = PREF.get(SLUG)
    openp = [h for i, h in enumerate(hoca) if i not in st]
    if not st and not pf: return list(hoca), ("", "", "")
    txt = " ".join(v[0] for v in st.values()) + " " + (pf[1] if pf else "")
    used = [k for k in WB if k in txt]
    books = "; ".join("%s = %s (Shamela book %d)" % (k, WB[k][0], WB[k][1]) for k in used)
    ar = ("وَحُسِمَ مِنْ مَوَاضِعِ النَّظَرِ " + str(len(st)) + " بِشَوَاهِدَ مِنْ كُتُبِ الْمَذْهَبِ مَذْكُورَةٍ فِي الْإِنْكِلِيزِيَّةِ وَالتُّرْكِيَّةِ. " if st else "") + ("التَّرْجِيحُ فِي كُتُبِ الْمَذْهَبِ: " + pf[0] + ". " if pf else "")
    en = ("SETTLED ON THE BOOKS: " + "; ".join(hoca[i][0] + " → " + v[0] for i, v in sorted(st.items())) + ". " if st else "") + ("THE VIEW THE SCHOOL'S BOOKS PREFER: " + pf[1] + ". " if pf else "") + "Witnesses: " + books + ". "
    tr = ("KİTAPLARLA KAPANANLAR: " + "; ".join(hoca[i][1] + " → " + v[1] for i, v in sorted(st.items())) + ". " if st else "") + ("MEZHEP KİTAPLARININ TERCİHİ: " + pf[2] + ". " if pf else "") + "Şâhitler: " + books + ". "
    return openp, (ar, en, tr)

def manifest_fiqh(SLUG, book, level, title, subtitle, where, span, left=None, fixes=(), spelt=(), witness=(), hoca=(), extra=("", "", ""), kind="matn", printed=False):
    """where = (ar, en, tr) the chapter and page; span = (ar, en, tr); left = what follows or stands before that is not taken; fixes = [(printed, now, witness)]"""
    B = BOOKS[book]
    j = lambda xs: "؛ ".join(xs)
    ws_ar, ws_en, ws_tr = (" وَ".join(WIT[w][0] for w in witness), " and ".join(WIT[w][1] for w in witness), " ve ".join(WIT[w][2] for w in witness))
    if fixes:
        fx = [f"«{a}» → «{b}» ({w})" for a, b, w in fixes]
        c = ("التَّصْحِيحُ: فِي النَّصِّ الْإِلِكْتُرُونِيِّ أَخْطَاءٌ طِبَاعِيَّةٌ صُحِّحَتْ عَلَى شَاهِدٍ مُسَمًّى هُوَ " + ws_ar + "، وَلَمْ يُصَحَّحْ غَيْرُهَا: " + j([f"«{a}» ← «{b}»" for a, b, w in fixes]) + ". ",
             "CORRECTIONS (e-text → now), each a misprint corrected on a named witness, " + ws_en + ", and nothing else: " + "; ".join(fx) + ". ",
             "DÜZELTMELER (elektronik metin → şimdi); her biri adı geçen bir şâhide dayanan dizgi hatasıdır, " + ws_tr + ": " + "; ".join(fx) + ". ")
    else: c = ("وَلَمْ يُصَحَّحْ فِي النَّصِّ لَفْظٌ. ", "NO word of the text was corrected. ", "Metnin HİÇBİR kelimesi düzeltilmemiştir. ")
    sp = ("", "", "")
    if spelt:
        l = "، ".join(f"«{a}» ← «{b}»" for a, b in spelt)
        sp = ("وَرُسِمَتِ الْهَمَزَاتُ وَنُقَطُ التَّاءِ الْمَرْبُوطَةِ الَّتِي أَسْقَطَهَا النَّصُّ الْإِلِكْتُرُونِيُّ: " + l + ". ",
              "SPELLING ONLY — hamzas and the dots of tāʾ marbūṭa which the e-text drops are written: " + l + ". ",
              "YALNIZ İMLÂ — elektronik metnin düşürdüğü hemzeler ve tâ-i merbûta noktaları yazılmıştır: " + l + ". ")
    v = (("النَّصُّ الْإِلِكْتُرُونِيُّ مَضْبُوطٌ، فَأُبْقِيَ ضَبْطُهُ وَأُتِمَّ. ", "The e-text is vowelled; its vowels are kept and completed. ", "Elektronik metin harekelidir; harekeleri korunmuş ve tamamlanmıştır. ") if printed is True else
         ("النَّصُّ الْإِلِكْتُرُونِيُّ مَضْبُوطٌ بَعْضُهُ، فَأُبْقِيَ مَا فِيهِ مِنَ الضَّبْطِ، وَسَائِرُهُ مِنْ عَمَلِنَا. ", "The e-text is only partly vowelled; what it has is kept, and every other vowel is ours. ", "Elektronik metin kısmen harekelidir; var olan harekeler korunmuş, geri kalanların hepsi bizim eklememizdir. ") if printed == "part" else
         ("وَالنَّصُّ الْإِلِكْتُرُونِيُّ غَيْرُ مَضْبُوطٍ، فَالضَّبْطُ مِنْ عَمَلِنَا، مُقَابَلًا كَلِمَةً كَلِمَةً بِنَصِّ «الْهِدَايَةِ» الْمَضْبُوطِ فِي «الْعِنَايَةِ» لِلْبَابَرْتِيِّ (ت ٧٨٦ هـ)، مَطْبَعَةُ الْحَلَبِيِّ ١٣٨٩ هـ / ١٩٧٠ م (الشَّامِلَةُ ٩٤٠٣). ",
          "The e-text is unvowelled: the vowels are ours, compared word by word with the vowelled text of al-Hidāya printed with al-Bābartī's commentary «al-ʿInāya» (d. 786), al-Ḥalabī 1389 / 1970 (Shamela 9403). ",
          "Elektronik metin harekesizdir: harekeler bize aittir; Bâbertî'nin «el-İnâye» şerhiyle (ö. 786) basılan harekeli Hidâye metniyle (el-Halebî 1389 / 1970, Şâmile 9403) kelime kelime karşılaştırılmıştır. ") if printed == "inaya" else
         ("وَالنَّصُّ الْإِلِكْتُرُونِيُّ غَيْرُ مَضْبُوطٍ، فَالضَّبْطُ مِنْ عَمَلِنَا، مُقَابَلًا كَلِمَةً كَلِمَةً بِمَتْنِ الْجَوْهَرَةِ الْمَضْبُوطِ. ", "The e-text is unvowelled: the vowels are ours, compared word by word with al-Jawhara, whose text of the matn is vowelled. ", "Elektronik metin harekesizdir: harekeler bize aittir; Kudûrî'nin metnini harekeli veren Cevhere ile kelime kelime karşılaştırılmıştır. "))
    lf = ("", "", "") if not left else ("وَمَا لَمْ يُؤْخَذْ: " + left[0] + ". ", "NOT TAKEN: " + left[1] + ". ", "ALINMAYAN: " + left[2] + ". ")
    hz = ("", "", "")
    hoca, wn = witness_note(SLUG, hoca)
    extra = tuple(extra[i] + wn[i] for i in range(3))
    if hoca: hz = ("وَتُرِكَ لِلْعَالِمِ الْمُرَاجِعِ " + str(len(hoca)) + " مَوَاضِعَ مَذْكُورَةٌ فِي الْإِنْكِلِيزِيَّةِ وَالتُّرْكِيَّةِ. ", "LEFT FOR THE SCHOLAR: " + "; ".join(h[0] for h in hoca) + ". ", "HOCAYA BIRAKILANLAR: " + "; ".join(h[1] for h in hoca) + ". ")
    return {"id": SLUG, "storyGroup": SLUG, "title": title, "subtitle": subtitle, "level": level, "levelName": LEVEL_NAME[level], "version": "0.1.0",
     "published": PUBLISHED, "access": "free",
     "attribution": {
      "ar": "نَصٌّ مَنْقُولٌ بِلَفْظِهِ مِنْ " + B[0] + "، " + where[0] + ": " + span[0] + ". " + FATWA[0] + v[0] + c[0] + sp[0] + lf[0] + extra[0] + hz[0] + "وَالتَّرْجَمَتَانِ الْإِنْكِلِيزِيَّةُ وَالتُّرْكِيَّةُ وَالْإِعْرَابُ مِنْ عَمَلِنَا، وَالنَّصُّ كُلُّهُ يَنْتَظِرُ مُرَاجَعَةَ الْعَالِمِ.",
      "en": "The RECEIVED text, verbatim, from " + B[1] + ", " + where[1] + ": " + span[1] + ". " + FATWA[1] + "The exact passage, with its page, is in research/sources/" + SLUG + "-src.txt. " + v[1] + c[1] + sp[1] + lf[1] + extra[1] + hz[1] + "The English and Turkish translations and every iʿrāb line are ours; the whole awaits a scholar's review.",
      "tr": "LAFZIYLA AKTARILAN metin: " + B[2] + ", " + where[2] + ": " + span[2] + ". " + FATWA[2] + "Pasajın aynısı, sayfasıyla, research/sources/" + SLUG + "-src.txt dosyasındadır. " + v[2] + c[2] + sp[2] + lf[2] + extra[2] + hz[2] + "İngilizce ve Türkçe tercümeler ile bütün i'râb satırları bize aittir; metnin tamamı bir âlimin incelemesini beklemektedir.",
      "reviewStatus": REVIEW}}

# ---- kinds of verb this prose needs ------------------------------------------------------------------------------------------
_us = lambda ar, en, tr: ("فِعْلٌ مُضَارِعٌ مَنْصُوبٌ بِـ«أَنْ» مُضْمَرَةً " + ar + " وَعَلَامَةُ نَصْبِهِ الْفَتْحَةُ", "A present verb in nasb by an «an» hidden after " + en + ", by the fatḥa", tr + " gizli «en» ile mansûb muzâri, fetha ile")
VK.update({
 "ush": _us("وُجُوبًا بَعْدَ «حَتَّى»", "ḥattā", "«Hattâ»dan sonra"),
 "usl": _us("جَوَازًا بَعْدَ لَامِ التَّعْلِيلِ", "the lām of purpose", "Ta'lîl lâmından sonra"),
 "usf": _us("وُجُوبًا بَعْدَ فَاءِ السَّبَبِيَّةِ الْوَاقِعَةِ بَعْدَ النَّفْيِ", "the fāʾ of consequence that follows a negation", "Nefiyden sonraki sebebiyye fâsından sonra"),
 "u5s": ("فِعْلٌ مُضَارِعٌ مَنْصُوبٌ بِـ«أَنْ» وَعَلَامَةُ نَصْبِهِ حَذْفُ النُّونِ لِأَنَّهُ مِنَ الْأَفْعَالِ الْخَمْسَةِ، وَالْوَاوُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ فَاعِلٌ",
         "A present verb in nasb after أَنْ, by dropping the nūn (one of the five verbs); the waw is its doer, in the seat of raf'", "«En» ile mansûb muzâri, nûnun düşmesiyle (ef'âl-i hamse); vâv fâildir, mahallen merfû"),
 "un": ("فِعْلٌ مُضَارِعٌ مَجْزُومٌ بِلَا النَّاهِيَةِ وَعَلَامَةُ جَزْمِهِ السُّكُونُ", "A present verb in jazm after the lā that forbids, by the sukūn", "Nehiy «lâ»sıyla meczûm muzâri, sükûn ile"),
 "ujk": ("فِعْلٌ مُضَارِعٌ مَجْزُومٌ بِـ«لَمْ» وَعَلَامَةُ جَزْمِهِ السُّكُونُ، وَحُرِّكَ بِالْكَسْرِ لِالْتِقَاءِ السَّاكِنَيْنِ", "A present verb in jazm after لَمْ, by a sukūn turned to kasra before the next sukūn", "«Lem» ile meczûm muzâri; iki sâkin karşılaştığı için kesre ile harekelendi"),
 "ujalif": ("فِعْلٌ مُضَارِعٌ مَجْزُومٌ بِـ«لَمْ» وَعَلَامَةُ جَزْمِهِ حَذْفُ حَرْفِ الْعِلَّةِ", "A present verb in jazm after لَمْ, by dropping its weak letter", "«Lem» ile meczûm muzâri, illet harfinin düşmesiyle"),
 "pu": ("فِعْلٌ مُضَارِعٌ مَبْنِيٌّ لِلْمَجْهُولِ مَرْفُوعٌ وَعَلَامَةُ رَفْعِهِ الضَّمَّةُ", "A present verb in the passive, in raf' by the ḍamma", "Meçhul muzâri, damme ile merfû"),
 "puj": ("فِعْلٌ مُضَارِعٌ مَبْنِيٌّ لِلْمَجْهُولِ مَجْزُومٌ بِـ«لَمْ» وَعَلَامَةُ جَزْمِهِ السُّكُونُ", "A present verb in the passive, in jazm after لَمْ, by the sukūn", "Meçhul muzâri, «lem» ile meczûm, sükûn ile"),
 "pujk": ("فِعْلٌ مُضَارِعٌ مَبْنِيٌّ لِلْمَجْهُولِ مَجْزُومٌ بِـ«لَمْ» وَعَلَامَةُ جَزْمِهِ السُّكُونُ، وَحُرِّكَ بِالْكَسْرِ لِالْتِقَاءِ السَّاكِنَيْنِ", "A present verb in the passive, in jazm after لَمْ, its sukūn turned to kasra before the next sukūn", "Meçhul muzâri, «lem» ile meczûm; iki sâkin karşılaştığı için kesre ile harekelendi"),
})
PRE_TXT["fa-jaw"] = ("الْفَاءُ رَابِطَةٌ لِجَوَابِ الشَّرْطِ، وَ", "The fa ties the answer to its condition; ", "Fâ cevabı şarta bağlar; ")
PRE_TXT["fa-fasiha"] = ("الْفَاءُ فَصِيحَةٌ، وَ", "The fa opens the answer to an unspoken condition; ", "Fâ fasîhadır (gizli şartın cevabı); ")
PRE_TXT["fa-tafsil"] = ("الْفَاءُ لِلتَّفْصِيلِ، وَ", "The fa spells the matter out; ", "Fâ tafsil içindir; ")
# ---- clause seats
SHART = (" — وَهُوَ فِعْلُ الشَّرْطِ فِي مَحَلِّ جَزْمٍ", "; it is the condition's verb, in the seat of jazm", "; şart fiilidir, mahallen meczûm")
JAWAB = (" — وَهُوَ جَوَابُ الشَّرْطِ فِي مَحَلِّ جَزْمٍ", "; it is the condition's answer, in the seat of jazm", "; şartın cevabıdır, mahallen meczûm")
SHART_J = (" — وَالْجُمْلَةُ فِعْلُ الشَّرْطِ", "; the clause is the condition", "; cümle şarttır")
JAWAB_J = (" — وَالْجُمْلَةُ جَوَابُ الشَّرْطِ", "; the clause is the condition's answer", "; cümle şartın cevabıdır")
JAWAB_F = (" — وَالْجُمْلَةُ الِاسْمِيَّةُ فِي مَحَلِّ جَزْمٍ جَوَابُ الشَّرْطِ", "; the nominal clause is the condition's answer, in the seat of jazm", "; isim cümlesi şartın cevabı, mahallen meczûm")
SHI = (" — وَالْجُمْلَةُ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ بَعْدَ «إِذَا»", "; the clause is annexed to «idhā», in the seat of jarr", "; cümle «izâ»nın muzâfun ileyhi, mahallen mecrûr")
JWI = (" — وَالْجُمْلَةُ جَوَابُ «إِذَا» لَا مَحَلَّ لَهَا", "; the clause is the answer of «idhā» and has no seat", "; cümle «izâ»nın cevabıdır, mahalli yoktur")
SILA = (" — وَالْجُمْلَةُ صِلَةُ الْمَوْصُولِ لَا مَحَلَّ لَهَا", "; the clause completes the relative noun and has no seat", "; cümle ism-i mevsûlün sılasıdır, mahalli yoktur")
MAQ = (" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ مَقُولُ الْقَوْلِ", "; the clause is what is said, in the seat of nasb", "; cümle mekūlü'l-kavl, mahallen mansûb")
def SIFA(ar, en, tr, c="جَرٍّ", ce="jarr", ct="mecrûr"): return (" — وَالْجُمْلَةُ فِي مَحَلِّ " + c + " نَعْتٌ لِـ«" + ar + "»", "; the clause is an adjective of «" + en + "», in the seat of " + ce, "; cümle «" + tr + "»in sıfatı, mahallen " + ct)
def KH(of, en, tr): return (" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ " + of, "; the clause is the predicate of " + en + ", in the seat of raf'", "; cümle " + tr + " haberi, mahallen merfû")
KH_AN = KH("«أَنَّ»", "«anna»", "«enne»nin")
def ATFJ(ar, en, tr): return (" — وَالْجُمْلَةُ مَعْطُوفَةٌ عَلَى جُمْلَةِ «" + ar + "»", "; the clause is conjoined to «" + en + "»", "; cümle «" + tr + "» cümlesine ma'tûf")
def MAS(ar, en, tr): return (" — وَالْمَصْدَرُ الْمُؤَوَّلُ " + ar, "; the maṣdar it makes " + en, "; te'vîlî masdar " + tr)
# ---- particles
def _wf3(pre): return "".join({"wa": "وَ", "fa": "فَ"}[k.split("-")[0]] for k in pre)
def IN(pre=(), note=("", "", ""), full="إِنْ"):
    k = "، وَحُرِّكَ بِالْكَسْرِ لِالْتِقَاءِ السَّاكِنَيْنِ" if full == "إِنِ" else ""
    return PART(_wf3(pre) + full, "in-shartiyya", "حَرْفُ شَرْطٍ جَازِمٌ مَبْنِيٌّ عَلَى السُّكُونِ" + k + note[0] + ".", "إِنْ «if», the particle of condition that puts its verbs in jazm" + note[1] + ".", "«İn» — cezmeden şart harfi" + note[2] + ".", ["in-shartiyya", "al-majzum-wal-shart-wal-jaza"], pre=pre)
def IDHA(pre=(), note=("", "", ""), hang=None):
    if hang: a, e, t = ("ظَرْفُ زَمَانٍ مُسْتَقْبَلٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ، مُضَافٌ إِلَى الْجُمْلَةِ بَعْدَهُ، وَجَوَابُهُ مَحْذُوفٌ دَلَّ عَلَيْهِ مَا قَبْلَهُ", "إِذَا «if, when», an adverb of future time annexed to the clause after it; its answer is left out, shown by what came before", "«İzâ» — gelecek zaman zarfı, sonraki cümleye muzâf; cevabı mahzûf, öncesi ona delâlet eder")
    else: a, e, t = ("ظَرْفٌ لِمَا يُسْتَقْبَلُ مِنَ الزَّمَانِ مُتَضَمِّنٌ مَعْنَى الشَّرْطِ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ، مُضَافٌ إِلَى جُمْلَةِ الشَّرْطِ، مَنْصُوبٌ بِجَوَابِهِ", "إِذَا «when, if», an adverb of future time carrying a condition: annexed to the condition's clause, and put in nasb by its answer", "«İzâ» — şart anlamı taşıyan gelecek zaman zarfı; şart cümlesine muzâf, cevabıyla mansûb")
    return PART(_wf3(pre) + "إِذَا", "idha", a + note[0] + ".", e + note[1] + ".", t + note[2] + ".", ["idha-shartiyya", "maful-fih"], pre=pre)
def MAN_SH(pre=(), full="مَنْ"):
    k = "، وَحُرِّكَ بِالْكَسْرِ لِالْتِقَاءِ السَّاكِنَيْنِ" if full == "مَنِ" else ""
    return PART(_wf3(pre) + full, "man-shartiyya", "اسْمُ شَرْطٍ جَازِمٌ مَبْنِيٌّ عَلَى السُّكُونِ" + k + " فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ، وَالْخَبَرُ جُمْلَتَا الشَّرْطِ وَالْجَوَابِ.", "مَنْ «whoever», a noun of condition that puts its verbs in jazm, in the seat of raf' as the mubtadaʾ; condition and answer are its khabar.",
                "«Men» — «kim … -se»: cezmeden şart ismi, mahallen merfû mübtedâ; haberi şart ve cevap cümleleridir.", ["in-shartiyya", "mubtada-khabar"], pre=pre, pos="pron")
def MAN_M(seat, pre=(), g=(), full="مَنْ", p=None):
    return PART(full, "man-mawsula", "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ " + seat[0] + ".", "مَنْ «who», a relative noun, built, " + seat[1] + ".", "«Men» — «kimse ki»: ism-i mevsûl, mebnî, " + seat[2] + ".", ["ism-mawsul"] + list(g), pre=pre, pos="pron", p=p)
def MA_M(seat, full="مَا", pre=(), g=(), p=None):
    return PART(full, "ma-mawsula", "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ " + seat[0] + ".", "مَا «what, that which», a relative noun, built, " + seat[1] + ".", "«Mâ» — «şey ki»: ism-i mevsûl, mebnî, " + seat[2] + ".", ["ism-mawsul"] + list(g), pre=pre, pos="pron", p=p)
S_KH = ("فِي مَحَلِّ رَفْعٍ خَبَرٌ", "in the seat of raf' as the khabar", "mahallen merfû haber")
S_MB = ("فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ", "in the seat of raf' as the mubtadaʾ", "mahallen merfû mübtedâ")
S_FA = ("فِي مَحَلِّ رَفْعٍ فَاعِلٌ", "in the seat of raf' as the doer", "mahallen merfû fâil")
S_MF = ("فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ", "in the seat of nasb as the object", "mahallen mansûb mef'ûlün bih")
S_MI = ("فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ", "in the seat of jarr, the second term", "mahallen mecrûr muzâfun ileyh")
def S_J(h): return ("فِي مَحَلِّ جَرٍّ بِـ«" + h + "»", "in the seat of jarr after «" + h + "»", "«" + h + "» ile mahallen mecrûr")
def AN_M(cl=("", "", "")): return PART("أَنْ", "an-masdariyya", "حَرْفٌ مَصْدَرِيٌّ وَنَصْبٍ مَبْنِيٌّ عَلَى السُّكُونِ" + cl[0] + ".", "The maṣdar-making أَنْ, which puts the verb in nasb" + cl[1] + ".", "Masdar ve nasb harfi «en»" + cl[2] + ".", ["an-masdariyya", "nawasib-wa-jawazim-al-mudari"])
def HATTA(hang): return PART("حَتَّى", "hatta", "حَرْفُ غَايَةٍ وَجَرٍّ مَبْنِيٌّ عَلَى السُّكُونِ، وَ«أَنْ» مُضْمَرَةٌ بَعْدَهُ، وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ جَرٍّ بِهِ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ " + hang[0] + ".", "حَتَّى «until», a letter of the limit and of jarr; an «an» is hidden after it, and the maṣdar they make is in its jarr — the phrase hangs on " + hang[1] + ".", "«Hattâ» — gâyet ve cer harfi; sonrasında gizli «en» vardır, te'vîlî masdar onunla mahallen mecrûr; câr-mecrûr " + hang[2] + " müteallik.", ["huruf-jarr", "nawasib-al-mudari-fil-kafiya"], pos="part")
def AW(full="أَوْ"):
    k = "، وَحُرِّكَ بِالْكَسْرِ لِالْتِقَاءِ السَّاكِنَيْنِ" if full == "أَوِ" else ""
    return PART(full, "aw", "حَرْفُ عَطْفٍ مَبْنِيٌّ عَلَى السُّكُونِ" + k + ".", "أَوْ «or», a conjunction.", "«Ev» — «ya da»: atıf harfi.", ["atf-nasaq"])
def THUMMA(): return PART("ثُمَّ", "thumma", "حَرْفُ عَطْفٍ لِلتَّرْتِيبِ مَعَ التَّرَاخِي مَبْنِيٌّ عَلَى الْفَتْحِ.", "ثُمَّ «then», a conjunction: one thing after another, with a gap.", "«Sümme» — «sonra»: arada zaman bırakan sıra atfı.", ["atf-nasaq"])
def LAM(pre=()): return PART(_wf3(pre) + "لَمْ", "lam-jazima", "حَرْفُ نَفْيٍ وَجَزْمٍ وَقَلْبٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "لَمْ «did not», which denies, puts the verb in jazm and turns it to the past.", "«Lem» — nefy, cezm ve kalb harfi.", ["lam-jazim"], pre=pre)
def LA(pre=(), full="لَا", p=None): return PART(_wf3(pre) + full, "la-nafiya", "حَرْفُ نَفْيٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا عَمَلَ لَهُ.", "لَا «not», which denies the verb and governs nothing.", "«Lâ» — nefy harfi, amel etmez.", ["la-nafiya"], pre=pre, p=p)
def LA_J(pre=(), cl=("", "", "")): return PART(_wf3(pre) + "لَا", "la-nafiya", "نَافِيَةٌ لِلْجِنْسِ تَعْمَلُ عَمَلَ «إِنَّ» مَبْنِيَّةٌ عَلَى السُّكُونِ" + cl[0] + ".", "The لَا that denies the whole kind: «there is no …»; it governs like inna" + cl[1] + ".", "Cinsi nefyeden «lâ» — «hiç … yoktur»; «inne» gibi amel eder" + cl[2] + ".", ["la-nafiya-lil-jins"], pre=pre)
def LA_NAHY(pre=()): return PART(_wf3(pre) + "لَا", "la-nahiya", "حَرْفُ نَهْيٍ وَجَزْمٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "The لَا that forbids, which puts the verb in jazm: «do not …».", "Nehiy ve cezm «lâ»sı: «… -me».", ["la-nahiya"], pre=pre)
def ILLA_H(): return PART("إِلَّا", "illa", "أَدَاةُ حَصْرٍ لَا عَمَلَ لَهَا — وَالِاسْتِثْنَاءُ مُفَرَّغٌ لِتَقَدُّمِ النَّفْيِ، فَمَا بَعْدَهَا يَأْخُذُ إِعْرَابَهُ مِنْ مَوْقِعِهِ.", "إِلَّا «except, only», which governs nothing: the exception is emptied (mufarragh) after the denial, so what follows takes the case of its own seat.", "«İllâ» — hasr edatı, amel etmez; nefiyden sonra istisnâ müferrağdır, sonrası kendi mevkiinin i'râbını alır.", ["istithna-mufarragh", "istithna"])
def ANNA(full="أَنَّ", enc=None, ref=("", "", ""), cl=("", "", ""), pre=()):
    if enc: return PART(full, "anna", "حَرْفُ تَوْكِيدٍ وَنَصْبٍ، وَ" + PRON_AR.get(enc, enc) + " ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ فِي مَحَلِّ نَصْبٍ اسْمُ «أَنَّ»" + ("، يَعُودُ عَلَى " + ref[0] if ref[0] else "") + cl[0] + ".", "أَنَّ «that», a particle of emphasis; the attached pronoun is its noun, in the seat of nasb" + (" (" + ref[1] + ")" if ref[1] else "") + cl[1] + ".", "«Enne» — te'kîd ve nasb harfi; bitişik zamir ismi, mahallen mansûb" + (" (" + ref[2] + ")" if ref[2] else "") + cl[2] + ".", ["inna-wa-akhawatuha", "al-bariz-al-muttasil", "mawadi-fath-anna"], enc=enc, pre=pre)
    return PART(full, "anna", "حَرْفُ تَوْكِيدٍ وَنَصْبٍ مَبْنِيٌّ عَلَى الْفَتْحِ" + cl[0] + ".", "أَنَّ «that», a particle of emphasis which puts its noun in nasb" + cl[1] + ".", "«Enne» — te'kîd ve nasb harfi" + cl[2] + ".", ["inna-wa-akhawatuha", "mawadi-fath-anna"], pre=pre)
def HUWA(ref, pre=(), w="هُوَ", cl=("", "", ""), g=(), role=S_MB):
    lx = {"هُوَ": "huwa", "هِيَ": "hiya", "هُمَا": "huma"}[w]; b = {"هُوَ": "الْفَتْحِ", "هِيَ": "الْفَتْحِ", "هُمَا": "السُّكُونِ"}[w]; h = HID_NAME[w]
    return PART(_wf3(pre) + w, lx, "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى " + b + " " + role[0] + "، يَعُودُ عَلَى " + ref[0] + cl[0] + ".", "«" + h[0] + "» (" + ref[1] + "), a detached pronoun, built, " + role[1] + cl[1] + ".", "«" + h[1] + "» (" + ref[2] + "), munfasıl zamir, mebnî, " + role[2] + cl[2] + ".", ["al-mabni-wal-mudmar", "mubtada-khabar"] + list(g), pre=pre, pos="pron")
def DHALIKA(seat, pre=(), g=(), p=None): return PART("ذَلِكَ", "dhalika", "اسْمُ إِشَارَةٍ لِلْبَعِيدِ مَبْنِيٌّ عَلَى السُّكُونِ، وَاللَّامُ لِلْبُعْدِ وَالْكَافُ لِلْخِطَابِ، " + seat[0] + ".", "ذَلِكَ «that», a demonstrative for what is far, built, " + seat[1] + ".", "«Zâlike» — uzak için işaret ismi, mebnî, " + seat[2] + ".", ["asma-al-ishara"] + list(g), pos="pron", p=p)
def KANA(full, k, ref=None, hid=None, after=None, cl=("", "", ""), pre=(), p=None, enc=None):
    """kāna: k a VK kind, its noun the hidden pronoun `hid` or the noun `after` it (the word)"""
    a, e, t = VK[k]
    a = a.replace("فِعْلٌ مَاضٍ", "فِعْلٌ مَاضٍ نَاقِصٌ").replace("فِعْلٌ مُضَارِعٌ", "فِعْلٌ مُضَارِعٌ نَاقِصٌ").replace("فِي مَحَلِّ رَفْعٍ فَاعِلٌ", "فِي مَحَلِّ رَفْعٍ اسْمُهُ")
    e = e.replace("A past verb", "A defective past verb").replace("A present verb", "A defective present verb").replace("is its doer", "is its noun")
    t = t.replace("mâzî", "nâkıs mâzî").replace("muzâri", "nâkıs muzâri").replace("vâv fâildir", "vâv ismidir")
    r = ref or ("", "", "")
    if hid: a += "، وَاسْمُهُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: " + hid + ("، يَعُودُ عَلَى " + r[0] if r[0] else ""); e += "; its noun is the hidden «" + HID_NAME[hid][0] + "»" + (" (" + r[1] + ")" if r[1] else ""); t += "; ismi gizli «" + HID_NAME[hid][1] + "»" + (" (" + r[2] + ")" if r[2] else "")
    if after: a += "، وَاسْمُهُ «" + after + "»"; e += "; its noun is «" + after + "»"; t += "; ismi «" + after + "»"
    pa, pe, pt = _pre_txt(pre, full, enc)
    return X(full, "kana", "verb", ["kana-wa-akhawatuha", "hollow-verbs"], pa + a + cl[0] + ".", _lc(pe, e + cl[1]) + ".", pt + t + cl[2] + ".", p=p, pre=_pf(pre))
def Z(full, lex, mudaf=True, hang=None, enc=None, ref=None, p=None, pre=(), note=("", "", "")):
    """a ẓarf (عِنْدَ، قَبْلَ، دُونَ، بَيْنَ) in nasb, annexed; hang = what it hangs on"""
    n = tuple(x + y for x, y in zip(("، مُتَعَلِّقٌ " + hang[0], "; it hangs on " + hang[1], "; " + hang[2] + " müteallik") if hang else ("", "", ""), note))
    return NOUN(full, lex, "zarf", mudaf=mudaf, enc=enc, ref=ref, p=p, pre=pre, note=n)
def ABU_HANIFA(case="jarr", lead="mi", p=None, pre=(), by=None):
    w = {"raf": "أَبُو", "nasb": "أَبَا", "jarr": "أَبِي"}[case]
    return [NOUN(_wf3(pre) + w, "ab", lead, case, sign="5", mudaf=True, pre=pre, by=by, note=(" — وَ«أَبُو حَنِيفَةَ» كُنْيَةُ الْإِمَامِ النُّعْمَانِ بْنِ ثَابِتٍ (ت ١٥٠ هـ)", " — «Abū Ḥanīfa» is the kunya of the imam al-Nuʿmān b. Thābit (d. 150)", " — «Ebû Hanîfe» İmam Nu'mân b. Sâbit'in künyesidir (ö. 150)")),
            NAME("حَنِيفَةَ", "hanifa", "mi", dipt="tanith", p=p)]
def IBN_ABI_LAYLA(by="إِلَى", p=None):
    return [NOUN("ابْنِ", "ibn", "majr", mudaf=True, by=by, note=(" — وَهُوَ مُحَمَّدُ بْنُ عَبْدِ الرَّحْمٰنِ بْنِ أَبِي لَيْلَى قَاضِي الْكُوفَةِ (ت ١٤٨ هـ)", " — Muḥammad b. ʿAbd al-Raḥmān Ibn Abī Laylā, judge of Kūfa (d. 148)", " — Kûfe kadısı Muhammed b. Abdurrahman İbn Ebî Leylâ (ö. 148)")),
            NOUN("أَبِي", "ab", "mi", sign="5", mudaf=True), NAME("لَيْلَى", "layla-alam", "mi", dipt="alif", sign="maq", p=p)]
THANA_NOTE = ("«ثَنَا» رَمْزٌ فِي الْكِتَابَةِ لِـ«حَدَّثَنَا»، وَالْقَارِئُ يَنْطِقُ بِهَا تَامَّةً", "«thanā» is the scribes' short form of «ḥaddathanā» — «he related to us»; the reader says it in full", "«senâ», «haddesenâ»nın yazıdaki kısaltmasıdır — «bize anlattı»; okuyan tamamını söyler")
def THANA(cl=("", "", "")):
    return tok("ثَنَا", "haddatha", "verb", ["form-ii-verbs", "al-bariz-al-muttasil", "maful-bihi"], THANA_NOTE[0] + ": فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَنَا ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ، وَالْفَاعِلُ بَعْدَهُ" + cl[0] + ".",
               THANA_NOTE[1] + ": a past verb built on fatḥa; «nā» («us») is its object, in the seat of nasb; its doer follows" + cl[1] + ".", THANA_NOTE[2] + ": fetha üzere mebnî mâzî; «nâ» (bize) mef'ûlün bih, mahallen mansûb; fâili sonra gelir" + cl[2] + ".", segments=[seg("ثَ", "haddatha", "verb"), seg("نَا", "pron-1p", "pron")])
def QALA_ISN(ref): return QALA_HID(ref, p=None)
SIN_LEX = "sa"
def TAALA(p=None, of=("لَفْظِ الْجَلَالَةِ", "the Name", "lafza-i celâl")):
    """«تَعَالَى» after the Name: a praise set in between"""
    return tok("تَعَالَى", "taala", "verb", ["form-vi-verbs", "naqis-verbs", "jumla-mutarida"],
        "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ الْمُقَدَّرِ عَلَى الْأَلِفِ لِلتَّعَذُّرِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى اللهِ — وَالْجُمْلَةُ ثَنَاءٌ مُعْتَرِضٌ لَا مَحَلَّ لَهَا.",
        "«exalted is He»: a past verb built on a fatḥa estimated on the alif, its doer the hidden «He» (God); the praise is set in between and has no seat.",
        "«yücedir»: elif üzerinde takdîrî fetha üzere mebnî mâzî, fâili gizli «hüve» (Allah); araya giren senâ cümlesi, mahalli yoktur.", punct=p)
def LEXP(t, p): t["punctAfter"] = p; return t
def VERB_LI(full, lex, ref, hang, enc=None, encref=None, hid="هُوَ", pre=(), g=(), form=None, sg="لِ", p=None):
    """لِيَفْعَلَ: the lām of purpose on its verb (the token is the lām's, its stem the verb's)"""
    a, e, t = VK["usl"]
    if enc: x = ENC_TXT(enc, "nasb", encref); a, e, t = a + x[0], e + x[1], t + x[2]
    if hid is None: a += "، وَالْفَاعِلُ بَعْدَهُ"; e += "; its doer follows"; t += "; fâili sonradır"
    else: a += "، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: " + hid + "، يَعُودُ عَلَى " + ref[0]; e += "; its doer is the hidden «" + HID_NAME[hid][0] + "» (" + ref[1] + ")"; t += "; fâili gizli «" + HID_NAME[hid][1] + "» (" + ref[2] + ")"
    stem = full[len(sg):-len(enc)] if enc else full[len(sg):]
    segs = [seg(sg, "lam-taleel", "part"), seg(stem, lex, "verb")] + ([seg(enc, PRON[enc], "pron")] if enc else [])
    return tok(full, lex, "verb", [form or "thulathi-mujarrad-babs", "lam-taleel", "nawasib-wa-jawazim-al-mudari"] + list(g) + (["al-bariz-al-muttasil"] if enc else []),
               "اللَّامُ حَرْفُ تَعْلِيلٍ وَجَرٍّ، وَ" + stem + " " + a + " — وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ جَرٍّ بِاللَّامِ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ " + hang[0] + ".",
               "The lam of purpose, a jarr letter; " + e[0].lower() + e[1:] + "; the maṣdar it makes is in jarr after the lam, hanging on " + hang[1] + ".",
               "Ta'lîl lâmı cer harfidir; " + t + "; te'vîlî masdar lâm ile mahallen mecrûr, câr-mecrûr " + hang[2] + " müteallik.", punct=p, segments=segs)
def LEX(t, lex): t["lex"] = lex; return t

# ---- short hands of the authors ------------------------------------------------------------------------------------------------
def HG(w, en, tr):
    """hangs on the word w: HG("خَرَجَ", "went out", "harece'ye")"""
    return ("بِـ«" + w + "»", "«" + en + "»", tr)
def HM(ar, en, tr):
    """hangs on an omitted khabar / naʿt / ḥāl: HM("خَبَرٍ", "khabar", "habere")"""
    return ("بِمَحْذُوفٍ " + ar, "an omitted " + en, "mahzûf " + tr)
AH = ("أَبِي حَنِيفَةَ", "Abū Ḥanīfa", "Ebû Hanîfe")
def ISN_ABU(name_ar, key, p=None, **kw):
    """«أَبُو …» as the doer of أَخْبَرَنَا / ثَنَا"""
    return [NOUN("أَبُو", "ab", "fail", sign="5", mudaf=True), NAME(name_ar, key, "mi", p=p, **kw)]
def BY_AH(prep, key, hang, g=()):
    """a jarr letter and «أَبِي حَنِيفَةَ»"""
    return [PREPT(prep, key, hang)] + [NOUN("أَبِي", "ab", "majr", sign="5", mudaf=True, by=prep), NAME("حَنِيفَةَ", "hanifa", "mi", dipt="tanith")]
def MUHAMMAD_SON(case, of, last, p=None): return [BN(case, of)] + last

# ---- the new keys (a key is a global claim; the technical terms are glossed in the FIQH sense, from the two commentaries J and L) -----------
#      J = al-Jawhara al-nayyira (1:355 = vol. 1 p. 355) · L = al-Lubāb
NEW376 = {
 # lost property — J 1:355: «اسم لما يلتقط من المال»، بتحريك القاف وإسكانها
 "luqata": NN("لُقَطَة", "ل ق ط", "lost property that someone finds and picks up (fiqh; also luqṭa)", "yitik, buluntu: birinin bulup yerden aldığı sahipsiz mal (fıkıh; «lukta» da denir)", 4),
 "multaqit": NN("مُلْتَقِط", "ل ق ط", "the finder, who picks up lost property (ism fāʿil of اِلْتَقَطَ)", "buluntuyu alan kişi, mültekıt (اِلْتَقَطَ'nın ism-i fâili)", 4),
 "iltiqat": NN("اِلْتِقَاط", "ل ق ط", "picking up, taking what is found (maṣdar, Form VIII)", "yerden alma, buluntuyu alma (masdar, VIII. bâb)", 4),
 "mutabarri": NN("مُتَبَرِّع", "ب ر ع", "one who gives freely, with no claim to be paid back (fiqh)", "karşılıksız veren, teberru eden: verdiğini geri isteyemez (fıkıh)", 5),
 "ujra": NN("أُجْرَة", "أ ج ر", "hire, a wage", "ücret, kira bedeli", 3),
 "ajbara": NV("أَجْبَرَ", "ج ب ر", 4, "to compel, to force (أَجْبَرَهُ عَلَى)", "zorlamak, mecbur etmek (أَجْبَرَهُ عَلَى)", 4),
 # dead land — J 1:362–365, L 2:218–221
 "mawat": NN("مَوَات", "م و ت", "dead land: land no one uses, for want of water or excess of it (fiqh)", "ölü arazi (mevât): su kesildiği ya da bastığı için yararlanılmayan toprak (fıkıh)", 4),
 "inqita": NN("اِنْقِطَاع", "ق ط ع", "being cut off, failing (maṣdar, Form VII)", "kesilme (masdar, VII. bâb)", 4),
 "adi-ancient": NN("عَادِيّ", "ع و د", "ancient, long ruined — as if since the people of ʿĀd (fiqh, of land)", "çok eski, kadîm harabe — sanki Âd kavminden kalma (arazi için, fıkıh)", 6),
 "amir-land": NN("عَامِر", "ع م ر", "built-up or tilled land, the opposite of mawāt (fiqh)", "mamur yer: imarlı ya da ekili arazi, mevâtın zıddı (fıkıh)", 4),
 "dhimmi": NN("ذِمِّيّ", "ذ م م", "a non-Muslim living under the pact of protection (fiqh)", "zimmî: İslâm ülkesinde himaye ahdiyle yaşayan gayrimüslim (fıkıh)", 4),
 "hajjara-mark": NV("حَجَّرَ", "ح ج ر", 2, "to mark land out with stones, as a sign that one claims it (fiqh)", "araziyi taşlarla çevirip işaretlemek, sahiplenme alâmeti koymak (tahcîr, fıkıh)", 6),
 "amara-land": NV("عَمَرَ", "ع م ر", 1, "to bring land under cultivation, to build it up (يَعْمُرُ)", "araziyi imar etmek, ekip biçilir hâle getirmek (يَعْمُرُ)", 4),
 "matrah": NN("مَطْرَح", "ط ر ح", "a place where things are thrown down (ism makān)", "bir şeyin atıldığı, bırakıldığı yer (ism-i mekân)", 4),
 "hasida": NN("حَصِيدَة", "ح ص د", "a harvested crop (pl. حَصَائِد)", "biçilmiş ekin (ç. حَصَائِد)", 5),
 "barriyya": NN("بَرِّيَّة", "ب ر ر", "open country, the steppe", "kır, bozkır, çöl", 3),
 "harim-precinct": NN("حَرِيم", "ح ر م", "the ground around a well or spring that belongs to it (fiqh)", "bir kuyunun ya da pınarın çevresindeki, ona ait alan (harîm, fıkıh)", 5),
 "atan-camels": NN("عَطَن", "ع ط ن", "the place by the water where camels kneel; a well drawn by hand for them (fiqh)", "develerin su başında çöktüğü yer; onlar için elle su çekilen kuyu (fıkıh)", 6),
 "nadih": NN("نَاضِح", "ن ض ح", "a camel that draws water from a well", "kuyudan su çeken deve", 6),
 # the crescent — J 1:137
 "shaban": NP("شَعْبَان", "Shaʿbān, the month before Ramadan", "Şâban, Ramazan'dan önceki ay", 2),
 "ghamma-hide": NV("غَمَّ", "غ م م", 1, "to cover, to hide; غُمَّ الْهِلَالُ عَلَيْهِمْ: the crescent was hidden from them", "örtmek; غُمَّ الْهِلَالُ عَلَيْهِمْ: hilâl onlara görünmedi", 5),
 # the judge — J 2:240–242, L 4:77–81
 "muwalla": NN("مُوَلًّى", "و ل ي", "the one appointed to an office (ism mafʿūl of وَلَّى)", "bir göreve tayin edilen kişi (وَلَّى'nın ism-i mef'ûlü)", 5),
 "hayf": NN("حَيْف", "ح ي ف", "injustice, leaning to one side in a judgement", "haksızlık, hükümde bir tarafa meyletme", 5),
 "qallada-appoint": NV("قَلَّدَ", "ق ل د", 2, "to invest someone with an office (two objects)", "birine görev vermek, tayin etmek (iki mef'ûl alır)", 5),
 "diwan": NN("دِيوَان", "د و ن", "a register; the court's file of deeds and records (fiqh)", "defter, sicil; mahkemenin belge ve kayıtları (fıkıh)", 4),
 "itarafa": NV("اِعْتَرَفَ", "ع ر ف", 8, "to admit, to acknowledge (اِعْتَرَفَ بِـ)", "itiraf etmek, kabul etmek (اِعْتَرَفَ بِـ)", 3),
 "mazul": NN("مَعْزُول", "ع ز ل", "removed from office; the outgoing judge (ism mafʿūl)", "görevden alınmış; önceki kadı (ism-i mef'ûl)", 4),
 "istazhara": NV("اِسْتَظْهَرَ", "ظ ه ر", 10, "to make sure, to take precautions in a matter (with في)", "işi sağlama almak, ihtiyatlı davranmak (في ile)", 6),
 "irtifa-yield": NN("اِرْتِفَاع", "ر ف ع", "the yield, the revenue of an endowment or land (fiqh)", "vakfın ya da arazinin geliri, hâsılatı (fıkıh)", 6),
 "mahram": NN("مَحْرَم", "ح ر م", "a relative so close that marriage is barred", "evlenilmesi haram olan yakın akraba, mahrem", 4),
 "muhadah": NN("مُهَادَاة", "ه د ي", "giving presents to one another (maṣdar, Form III)", "hediyeleşme (masdar, III. bâb)", 5),
 "dayyafa": NV("ضَيَّفَ", "ض ي ف", 2, "to take in as a guest, to host", "misafir etmek, ağırlamak", 3),
 "sarra-whisper": NV("سَارَّ", "س ر ر", 3, "to speak to someone in secret, to whisper", "biriyle gizlice konuşmak, fısıldaşmak", 5),
 # the stories
 "khawkha": NN("خَوْخَة", "خ و خ", "a small opening in a wall, that lets in light; a small door", "duvarda ışık alan küçük açıklık, pencere; küçük kapı", 6),
 "hait": NN("حَائِط", "ح و ط", "a wall", "duvar", 2),
 "himmani": NP("الْحِمَّانِيّ", "al-Ḥimmānī — a nisba to Ḥimmān of Tamīm; a Kūfan transmitter", "el-Himmânî — Temîm'in Himmân koluna nisbe; Kûfeli bir râvî", 6),
 "mukram-name": NP("مُكْرَم", "Mukram — a man's name; Mukram ibn Aḥmad, the judge", "Mükrem — erkek adı; Kadı Mükrem b. Ahmed", 6),
 "anna-trouble": NV("عَنَّى", "ع ن ي", 2, "to put someone to trouble, to tire him", "yormak, zahmete sokmak", 5),
 "bazzaz": NP("الْبَزَّاز", "al-Bazzāz, the cloth-merchant (a nisba)", "el-Bezzâz, kumaş tüccarı (nisbe)", 5),
 "malih-name": NP("مَلِيح", "Malīḥ — a man's name; the son of Wakīʿ", "Melîh — erkek adı; Vekî'in oğlu", 6),
 "sufyan-waki": NP("سُفْيَان", "Sufyān — here Sufyān ibn Wakīʿ, the son of Wakīʿ", "Süfyân — burada Vekî'in oğlu Süfyân b. Vekî'", 5),
 "khallafa": NV("خَلَّفَ", "خ ل ف", 2, "to leave behind (at death)", "(ölünce) geride bırakmak", 3),
 "sudus": NN("سُدُس", "س د س", "a sixth", "altıda bir", 3),
 "asbat": NP("أَسْبَاط", "Asbāṭ — a man's name; Asbāṭ ibn Muḥammad, a Kūfan transmitter", "Esbât — erkek adı; Kûfeli râvî Esbât b. Muhammed", 6),
 "namir-name": NP("نَمِر", "Namir — a man's name («leopard»)", "Nemir — erkek adı («pars»)", 6),
 "jidar-name": NP("جِدَار", "Jidār — a man's name («wall»)", "Cidâr — erkek adı («duvar»)", 6),
 "kas-name": NP("كَأْس", "Kaʾs — a man's name («cup»), in Ibn Kaʾs al-Nakhaʿī", "Ke's — erkek adı («kadeh»); İbn Ke's en-Nehaî'nin adında", 6),
 "mayta": NN("مَيْتَة", "م و ت", "an animal dead without slaughter, carrion", "leş, kesilmeden ölmüş hayvan", 3),
 "ruku": NN("رُكُوع", "ر ك ع", "bowing in the prayer (maṣdar)", "rükû, namazda eğilme (masdar)", 1),
 "jarad": NN("جَرَاد", "ج ر د", "locusts (a collective noun)", "çekirge (cins ismi)", 2),
}
_n = lambda **k: k
V376 = {
 "ajbara": lambda: LIKE("akhbara", [("خ", "ج")], masdar="إِجْبَار", ismFail="مُجْبِر", ismMaful="مُجْبَر", note="مُتَعَدٍّ: أَجْبَرَهُ عَلَى الْأَمْرِ."),
 "hajjara-mark": lambda: LIKE("arrafa", [("ع", "ح"), ("ر", "ج"), ("ف", "ر")], masdar="تَحْجِير", ismFail="مُحَجِّر", ismMaful="مُحَجَّر", note="حَجَّرَ الْأَرْضَ: وَضَعَ الْأَحْجَارَ حَوْلَهَا عَلَامَةً."),
 "amara-land": lambda: LIKE("nazara", [("(?<![\u0621-\u064a]َ)نَظَ", "عَمَ"), ("نْظُ", "عْمُ"), ("نُظِ", "عُمِ"), ("نْظَ", "عْمَ")], masdar="عِمَارَة", ismFail="عَامِر", ismMaful="مَعْمُور", note="عَمَرَ الْأَرْضَ يَعْمُرُهَا: زَرَعَهَا وَبَنَاهَا."),
 "ghamma-hide": lambda: LIKE("dalla", [("د", "غ"), ("ل", "م")], masdar="غَمّ", ismFail="غَامّ", ismMaful="مَغْمُوم", note="مُضَاعَفٌ مُتَعَدٍّ؛ وَغُمَّ الْهِلَالُ عَلَيْهِمْ: سُتِرَ فَلَمْ يَرَوْهُ."),
 "qallada-appoint": lambda: LIKE("arrafa", [("ع", "ق"), ("ر", "ل"), ("ف", "د")], masdar="تَقْلِيد", ismFail="مُقَلِّد", ismMaful="مُقَلَّد", note="مُتَعَدٍّ إِلَى مَفْعُولَيْنِ: قَلَّدَهُ الْقَضَاءَ."),
 "itarafa": lambda: SG.derived("الْبَابُ الثَّامِنُ: اِفْتَعَلَ يَفْتَعِلُ اِفْتِعَالًا", "اِفْتَعَلَ يَفْتَعِلُ", "َ", "اِعْتَرَف", "عْتَرِف", "اِعْتَرِف", "اِعْتِرَاف", "مُعْتَرِف", "مُعْتَرَف", "اُعْتُرِفَ", "يُعْتَرَفُ", "يَتَعَدَّى بِالْبَاءِ: اِعْتَرَفَ بِالْحَقِّ."),
 "istazhara": lambda: LIKE("istaghraqa", [("غ", "ظ"), ("ر", "ه"), ("ق", "ر")], masdar="اِسْتِظْهَار", ismFail="مُسْتَظْهِر", ismMaful="مُسْتَظْهَر", note="اِسْتَظْهَرَ فِي الْأَمْرِ: اِحْتَاطَ لَهُ."),
 "dayyafa": lambda: LIKE("arrafa", [("ع", "ض"), ("ر", "ي")], masdar="تَضْيِيف", ismFail="مُضَيِّف", ismMaful="مُضَيَّف", note="أَجْوَفُ يَائِيٌّ صَحَّتْ يَاؤُهُ فِي التَّفْعِيلِ: ضَيَّفَ يُضَيِّفُ."),
 "sarra-whisper": lambda: LIKE("saabba-ant", [("ب", "ر")], masdar="مُسَارَّة / سِرَار", ismFail="مُسَارّ", note="مُضَاعَفٌ مِنَ الْمُفَاعَلَةِ: يُدْغَمُ الْمِثْلَانِ — سَارَّ يُسَارُّ، وَيُفَكُّ مَعَ ضَمِيرِ الرَّفْعِ الْمُتَحَرِّكِ: سَارَرْتُ."),
 "anna-trouble": lambda: LIKE("salla", [("ص", "ع"), ("ل", "ن")], masdar="تَعْنِيَة", ismFail="مُعَنٍّ", note="نَاقِصٌ مِنَ التَّفْعِيلِ: عَنَّى يُعَنِّي — تُقَدَّرُ الْحَرَكَةُ عَلَى يَائِهِ."),
 "khallafa": lambda: LIKE("arrafa", [("ع", "خ"), ("ر", "ل")], masdar="تَخْلِيف", ismFail="مُخَلِّف", ismMaful="مُخَلَّف", note="خَلَّفَ الْمَيِّتُ مَالًا: تَرَكَهُ بَعْدَهُ."),
}
def new_of(CHAPS):
    """(the new keys this package uses, their paradigms)"""
    used = {x for S in CHAPS for s in S for t in s["tokens"] for x in [t["lex"]] + [g["lex"] for g in t.get("segments", [])]}
    return {k: v for k, v in NEW376.items() if k in used}, {k: f() for k, f in V376.items() if k in used}
def ALLAH_MI_J(p=None):
    """the Name in jarr after a letter"""
    return tok("اللَّهِ", "allah", "propn", ["huruf-jarr"], "لَفْظُ الْجَلَالَةِ اسْمٌ مَجْرُورٌ بِالْكَسْرَةِ.", "The name of God, in jarr after the letter, by the kasra.", "Lafza-i celâl, harfle kesre üzere mecrûr.", punct=p)
def JN(h):
    """the note of a noun that carries its own jarr letter: what the phrase hangs on"""
    return ("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ " + h[0], "; the phrase hangs on " + h[1], "; câr-mecrûr " + h[2] + " müteallik")
KHM = HM("خَبَرٍ مُقَدَّمٍ", "khabar, placed first", "öne alınmış habere")
S_ISMK = ("فِي مَحَلِّ رَفْعٍ اسْمُ «كَانَ»", "in the seat of raf' as the noun of kāna", "mahallen merfû «kâne»nin ismi")
WASL = ("، وَهِيَ وَصْلِيَّةٌ وَجَوَابُهَا مَحْذُوفٌ دَلَّ عَلَيْهِ مَا قَبْلَهَا", "; here «even if»: its answer is left out, shown by what came before", "; burada vasliyye «-se bile»: cevabı mahzûf, öncesi ona delâlet eder")
DZ = ("، وَجَوَابُهُ مَحْذُوفٌ دَلَّ عَلَيْهِ مَا قَبْلَهُ", "; its answer is left out, shown by what came before", "; cevabı mahzûf, öncesi ona delâlet eder")
VK["usha"] = ("فِعْلٌ مُضَارِعٌ مَنْصُوبٌ بِـ«أَنْ» مُضْمَرَةٍ بَعْدَ «حَتَّى» وَعَلَامَةُ نَصْبِهِ الْفَتْحَةُ الْمُقَدَّرَةُ عَلَى الْأَلِفِ لِلتَّعَذُّرِ", "A present verb in nasb by an «an» hidden after ḥattā, by a fatḥa estimated on the alif", "«Hattâ»dan sonra gizli «en» ile mansûb muzâri, elif üzerinde takdîrî fetha ile")
def PM(full, sg, key, hang, w="man", pre=(), en="from one who", tr="kimseden", p=None):
    """a jarr letter and a relative noun in one word: لِمَنْ، مِمَّنْ، مِمَّا، بِمَا، عَمَّنْ — sg = (letter's form, noun's form), key = the letter's key"""
    n = {"man": ("مَنْ", "man-mawsula"), "ma": ("مَا", "ma-mawsula")}[w]
    L = {"li": "اللَّامُ", "min": "مِنْ", "bi": "الْبَاءُ", "an": "عَنْ", "ala": "عَلَى", "ka": "الْكَافُ", "fi": "فِي"}[key]
    LE = {"li": "the lam", "min": "مِنْ", "bi": "the ba", "an": "عَنْ", "fi": "فِي"}[key]; LT = {"li": "Lâm", "min": "«Min»", "bi": "Bâ", "an": "«An»", "fi": "«Fî»"}[key]
    idg = ("، أُدْغِمَتْ نُونُهُ فِي الْمِيمِ", ", its nūn merged into the mīm", ", nûnu mîme idgam edilmiştir") if key in ("min", "an") else ("", "", "")
    pa, pe, pt = _pre_txt(pre, full, None)
    ps = [seg({"wa": "وَ", "fa": "فَ"}[k.split("-")[0]], k.split("-")[0], "conj") for k in pre]
    return tok(full, n[1], "pron", ["huruf-jarr", "ism-mawsul"],
               pa + L + " حَرْفُ جَرٍّ" + idg[0] + "، وَ«" + n[0] + "» اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ " + hang[0] + ".",
               "«" + en + "»: " + LE + " is a jarr letter" + idg[1] + "; " + n[0] + " is a relative noun, built, in the seat of jarr; the phrase hangs on " + hang[1] + ".",
               "«" + tr + "»: " + LT + " cer harfi" + idg[2] + "; «" + {"man": "men", "ma": "mâ"}[w] + "» ism-i mevsûl, mebnî, mahallen mecrûr; câr-mecrûr " + hang[2] + " müteallik.", punct=p, segments=ps + [seg(sg[0], key, "prep"), seg(sg[1], n[1], "pron")])
def WA_ILLA(v=("يَجِئْ", "and if he does not come", "gelmezse")):
    """«وَإِلَّا»: إِنْ + لَا, the condition's verb left out; v = that verb, named (ar, en, tr)"""
    return tok("وَإِلَّا", "in-shartiyya", "part", ["in-shartiyya", "la-nafiya", "atf-nasaq"], "الْوَاوُ عَاطِفَةٌ، وَ«إِلَّا» أَصْلُهَا «إِنْ لَا»: إِنْ حَرْفُ شَرْطٍ جَازِمٌ أُدْغِمَتْ نُونُهُ فِي «لَا» النَّافِيَةِ، وَفِعْلُ الشَّرْطِ مَحْذُوفٌ، أَيْ: وَإِنْ لَا " + v[0] + ".",
               "The waw conjoins; إِلَّا here is إِنْ «if» and لَا «not», the nūn merged into the lām; the condition's verb is left out: «" + v[1] + "».", "Vâv atıf harfi; «illâ» burada «in lâ»dır: şart harfi «in»in nûnu nefy «lâ»sına idgam edilmiştir; şart fiili mahzûftur: «" + v[2] + "».",
               segments=[seg("وَ", "wa", "conj"), seg("إِ", "in-shartiyya", "part"), seg("لَّا", "la-nafiya", "part")])
def SAIDAN(p=None):
    return tok("فَصَاعِدًا", "said-rising", "noun", ["hal", "atf-nasaq"], "الْفَاءُ عَاطِفَةٌ، وَصَاعِدًا حَالٌ مَنْصُوبٌ بِالْفَتْحَةِ، وَعَامِلُهُ مَحْذُوفٌ وُجُوبًا، أَيْ: فَذَهَبَ الْعَدَدُ صَاعِدًا.", "The fa conjoins; «rising» is a ḥāl in nasb by the fatḥa, its governor always left out: «and the number goes on, rising» — «and upward».",
               "Fâ atıf harfi; «sâiden» fetha ile mansûb hâl, âmili vücûben mahzûf: «ve daha yukarısı».", punct=p, segments=[seg("فَ", "fa", "conj"), seg("صَاعِدًا", "said-rising", "noun")])
V376["laqqana"] = lambda: LIKE("arrafa", [("ع", "ل"), ("ر", "ق"), ("ف", "ن")], masdar="تَلْقِين", ismFail="مُلَقِّن", ismMaful="مُلَقَّن", note="مُتَعَدٍّ إِلَى مَفْعُولَيْنِ: لَقَّنَهُ الْحُجَّةَ.")
def ALLAH_WAL():
    """«وَاللَّهُ (أَعْلَمُ)»: the closing words of a chapter"""
    return tok("وَاللَّهُ", "allah", "propn", ["mubtada-khabar"], "الْوَاوُ اسْتِئْنَافِيَّةٌ، وَلَفْظُ الْجَلَالَةِ مُبْتَدَأٌ مَرْفُوعٌ بِالضَّمَّةِ.", "The waw opens a new clause; the name of God is the mubtadaʾ, in raf' by the ḍamma.", "Vâv isti'nâfiyyedir; lafza-i celâl damme ile merfû mübtedâ.", segments=[seg("وَ", "wa", "conj"), seg("اللَّهُ", "allah", "propn")])

# ==== stage two: the worship chapters =============================================================================================
VK["u5d"] = ("فِعْلٌ مُضَارِعٌ مَرْفُوعٌ وَعَلَامَةُ رَفْعِهِ ثُبُوتُ النُّونِ لِأَنَّهُ مِنَ الْأَفْعَالِ الْخَمْسَةِ، وَالْأَلِفُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ فَاعِلٌ", "A present verb in raf' by keeping its nūn (one of the five verbs); the alif of the two is its doer, in the seat of raf'", "Muzâri, nûnun kalmasıyla merfû (ef'âl-i hamse); tesniye elifi fâildir, mahallen merfû")
VK["mAt"] = ("فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالتَّاءُ تَاءُ التَّأْنِيثِ حُرِّكَتْ بِالْفَتْحِ لِمُنَاسَبَةِ الْأَلِفِ، وَأَلِفُ الِاثْنَتَيْنِ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ فَاعِلٌ", "A past verb built on fatḥa; the tāʾ of the feminine takes a fatḥa before the alif, and the alif of the two women is its doer, in the seat of raf'", "Fetha üzere mebnî mâzî; te'nîs tâsı eliften önce fethalanmıştır, tesniye elifi fâildir, mahallen merfû")
VK["mk"] = ("فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالتَّاءُ تَاءُ التَّأْنِيثِ السَّاكِنَةُ حُرِّكَتْ بِالْكَسْرِ لِالْتِقَاءِ السَّاكِنَيْنِ", "A past verb built on fatḥa; the silent tāʾ of the feminine takes a kasra before the next sukūn", "Fetha üzere mebnî mâzî; sâkin te'nîs tâsı iki sâkin karşılaştığı için kesre almıştır")
VK["ujy"] = ("فِعْلٌ مُضَارِعٌ مَجْزُومٌ بِـ«لَمْ» وَعَلَامَةُ جَزْمِهِ حَذْفُ حَرْفِ الْعِلَّةِ، وَالْكَسْرَةُ قَبْلَهُ دَلِيلٌ عَلَيْهِ", "A present verb in jazm after لَمْ, by dropping its weak letter; the kasra before it shows it was a yāʾ", "«Lem» ile meczûm muzâri, illet harfinin düşmesiyle; önceki kesre onun yâ olduğunu gösterir")
KM = ("الْمَاءِ", "the water", "su"); PRY = ("الصَّلَاةِ", "the prayer", "namaz")
def LAYSA(full="لَيْسَ", after=None, pre=(), cl=("", "", ""), ref=None):
    """laysa: its noun `after` it (the word)"""
    pa, pe, pt = _pre_txt(pre, full, None)
    return X(full, "laysa", "verb", ["kana-wa-akhawatuha"], pa + "فِعْلٌ مَاضٍ نَاقِصٌ جَامِدٌ مَبْنِيٌّ عَلَى الْفَتْحِ، وَاسْمُهُ «" + after + "»" + cl[0] + ".", _lc(pe, "A defective past verb with no other tense, built on fatḥa, «is not»; its noun is «" + after + "»" + cl[1]) + ".", pt + "çekimsiz nâkıs mâzî «değildir», fetha üzere mebnî; ismi «" + after + "»" + cl[2] + ".", pre=_pf(pre))
def ABU_YUSUF(p=None, atf=False):
    """«أَبُو يُوسُفَ», the doer of قَالَ"""
    return [NOUN("أَبُو", "ab", "fail", sign="5", mudaf=True, note=(" — وَ«أَبُو يُوسُفَ» الْقَاضِي يَعْقُوبُ بْنُ إِبْرَاهِيمَ صَاحِبُ أَبِي حَنِيفَةَ (ت ١٨٢ هـ)", " — «Abū Yūsuf» is the judge Yaʿqūb b. Ibrāhīm, Abū Ḥanīfa's companion (d. 182)", " — «Ebû Yûsuf», Ebû Hanîfe'nin talebesi kadı Ya'kûb b. İbrâhim'dir (ö. 182)")),
            NAME("يُوسُفَ", "yusuf", "mi", dipt="ujma", p=p)]
def WA_MUHAMMAD(case, of, p=None):
    full = {"raf": "وَمُحَمَّدٌ", "jarr": "وَمُحَمَّدٍ"}[case]
    return NAME(full, "muhammad", "atf", case, pre=("wa",), of=of, p=p, note=(" — وَهُوَ مُحَمَّدُ بْنُ الْحَسَنِ الشَّيْبَانِيُّ (ت ١٨٩ هـ)", " — Muḥammad b. al-Ḥasan al-Shaybānī (d. 189)", " — Muhammed b. el-Hasen eş-Şeybânî (ö. 189)"))
ABY = ("أَبُو يُوسُفَ", "Abū Yūsuf", "Ebû Yûsuf")
HERE_IMAMS = {"yusuf": ("Yūsuf — here in «Abū Yūsuf», the judge (d. 182), Abū Ḥanīfa's companion", "Yûsuf — burada «Ebû Yûsuf»un adında: kadı (ö. 182), Ebû Hanîfe'nin talebesi"), "muhammad": ("Muḥammad ibn al-Ḥasan al-Shaybānī (d. 189), Abū Ḥanīfa's companion", "Muhammed b. el-Hasen eş-Şeybânî (ö. 189), Ebû Hanîfe'nin talebesi")}
def MA_ZARF(seat=("", "", "")):
    """مَا of duration before a verb: «مَا لَمْ …» as long as … not"""
    return PART("مَا", "ma-masdariyya", "حَرْفٌ مَصْدَرِيٌّ ظَرْفِيٌّ مَبْنِيٌّ عَلَى السُّكُونِ" + seat[0] + ".", "مَا «as long as», which makes a maṣdar standing for a stretch of time" + seat[1] + ".", "«Mâ» — masdariyye zarfiyye: «… -dığı sürece»" + seat[2] + ".", ["masdar", "maful-fih"])
NEW376.update({
 # purity — J 1:4–7, 21–25
 "tahara": NN("طَهَارَة", "ط ه ر", "purification: being clean for the prayer, by water or by earth (fiqh)", "taharet: namaz için temizlik, suyla ya da toprakla (fıkıh)", 3),
 "ghasl": NN("غَسْل", "غ س ل", "washing: letting water run over a limb (maṣdar)", "yıkama: suyu uzvun üzerinden akıtma (masdar)", 3),
 "kab-ankle": NN("كَعْب", "ك ع ب", "the ankle-bone that stands out at the side of the foot", "ayak bileğinin yanındaki çıkıntılı kemik, topuk kemiği", 3),
 "istayqaza": NV("اِسْتَيْقَظَ", "ي ق ظ", 10, "to wake up (مِنْ: from)", "uyanmak (مِنْ ile)", 2),
 "mutawaddi": NN("مُتَوَضِّئ", "و ض أ", "one who makes the ablution, or who has it (ism fāʿil of تَوَضَّأَ)", "abdest alan, abdestli olan (تَوَضَّأَ'nın ism-i fâili)", 3),
 "siwak": NN("سِوَاك", "س و ك", "cleaning the teeth with a twig; the twig itself", "misvakla diş temizliği; misvak", 3),
 "madmada": NN("مَضْمَضَة", "م ض م ض", "rinsing the mouth with water (maṣdar)", "mazmaza: ağza su alıp çalkalama (masdar)", 4),
 "takhlil": NN("تَخْلِيل", "خ ل ل", "passing the wet fingers through the beard or between the fingers (maṣdar, Form II)", "hilâlleme: ıslak parmakları sakalın ya da parmakların arasından geçirme (masdar, II. bâb)", 5),
 "istawaba": NV("اِسْتَوْعَبَ", "و ع ب", 10, "to take in the whole of, to cover entirely", "tamamını kaplamak, bütününü kuşatmak", 4),
 "maymana": NN("مَيْمَنَة", "ي م ن", "the right side (pl. مَيَامِن)", "sağ taraf (ç. مَيَامِن)", 4),
 "tayammum": NN("تَيَمُّم", "ي م م", "wiping face and arms with clean earth when there is no water to use (fiqh)", "teyemmüm: su bulunmadığında temiz toprakla yüzü ve kolları meshetme (fıkıh)", 3),
 "tayammama": NV("تَيَمَّمَ", "ي م م", 5, "to make tayammum: to purify oneself with clean earth (fiqh)", "teyemmüm etmek: temiz toprakla temizlenmek (fıkıh)", 3),
 "janaba": NN("جَنَابَة", "ج ن ب", "major ritual impurity, lifted by bathing (fiqh)", "cünüplük: gusül gerektiren hükmî kirlilik (fıkıh)", 4),
 "hadath-impurity": NN("حَدَث", "ح د ث", "minor ritual impurity, lifted by the ablution (fiqh)", "hades: abdesti gerektiren hükmî kirlilik (fıkıh)", 4),
 "jiss": NN("جِصّ", "ج ص ص", "gypsum, plaster", "alçı", 4),
 "nura": NN("نُورَة", "ن و ر", "quicklime", "kireç", 5),
 "zirnikh": NN("زِرْنِيخ", "ز ر ن خ", "orpiment, a yellow arsenic mineral", "zırnık, sarı arsenik taşı", 6),
 "mustahabb": NN("مُسْتَحَبّ", "ح ب ب", "recommended: rewarded if done, not blamed if left (fiqh; ism mafʿūl)", "müstehap: yapılınca sevabı olan, bırakılınca kınanmayan (fıkıh; ism-i mef'ûl)", 3),
 "said-earth": NN("صَعِيد", "ص ع د", "the face of the earth: soil, dust (of tayammum)", "yeryüzü, toprak (teyemmümde)", 4),
 "tahir": NN("طَاهِر", "ط ه ر", "clean, pure (adjective)", "temiz, pak (sıfat)", 2),
 "tawaddaa": NV("تَوَضَّأَ", "و ض أ", 5, "to make the ablution", "abdest almak", 2),
 # the times — J 1:41–43
 "mutarid": NN("مُعْتَرِض", "ع ر ض", "lying across, spread sideways (ism fāʿil of اِعْتَرَضَ)", "enine yayılan (اِعْتَرَضَ'nın ism-i fâili)", 4),
 "zuhr": NN("ظُهْر", "ظ ه ر", "noon; the midday prayer", "öğle; öğle namazı", 2),
 "zala-pass": NV("زَالَ", "ز و ل", 1, "to pass, to move away; زَالَتِ الشَّمْسُ: the sun passed its highest point (يَزُولُ)", "geçmek, ayrılmak; زَالَتِ الشَّمْسُ: güneş tepe noktasını geçti (يَزُولُ)", 3),
 "asr-prayer": NN("عَصْر", "ع ص ر", "the late afternoon; the afternoon prayer", "ikindi; ikindi namazı", 2),
 "maghrib-prayer": NN("مَغْرِب", "غ ر ب", "sunset; the sunset prayer", "akşam; akşam namazı", 2),
 "tajil-hasten": NN("تَعْجِيل", "ع ج ل", "hastening, doing early (maṣdar, Form II)", "acele etme, erken yapma (masdar, II. bâb)", 3),
 "gharaba-set": NV("غَرَبَ", "غ ر ب", 1, "to set (of the sun; يَغْرُبُ)", "(güneş) batmak (يَغْرُبُ)", 2),
 "shafaq": NN("شَفَق", "ش ف ق", "the glow in the sky after sunset", "şafak: gün battıktan sonra gökteki aydınlık", 3),
 "witr": NN("وِتْر", "و ت ر", "the witr: the odd-numbered prayer of the night", "vitir: tek rekâtlı gece namazı", 3),
 "isfar": NN("إِسْفَار", "س ف ر", "waiting till the morning grows light (maṣdar, Form IV; with bi)", "ortalığın aydınlanmasını bekleme (masdar, IV. bâb; بِ ile)", 5),
 "ibrad-cool": NN("إِبْرَاد", "ب ر د", "waiting for the cool of the day (maṣdar, Form IV; with bi)", "serinliği bekleme (masdar, IV. bâb; بِ ile)", 5),
 "sayf-summer": NN("صَيْف", "ص ي ف", "summer", "yaz", 1),
 "shita": NN("شِتَاء", "ش ت و", "winter", "kış", 1),
 "awtara": NV("أَوْتَرَ", "و ت ر", 4, "to pray the witr", "vitir namazını kılmak", 4),
 # the prayer — J 1:48–50
 "tahrima": NN("تَحْرِيمَة", "ح ر م", "the opening «Allāhu akbar», after which what is outside the prayer is barred (fiqh)", "iftitah tekbiri: ondan sonra namaz dışı işler haram olur (fıkıh)", 4),
 "qibla": NN("قِبْلَة", "ق ب ل", "the qibla: the direction of the Kaʿba", "kıble: Kâbe yönü", 2),
 "hadra-presence": NN("حَضْرَة", "ح ض ر", "presence; بِحَضْرَتِهِ: with him, near him", "huzur; بِحَضْرَتِهِ: yanında", 4),
 "istadara": NV("اِسْتَدَارَ", "د و ر", 10, "to turn round", "dönmek", 4),
 "qada-sitting": NN("قَعْدَة", "ق ع د", "a sitting (in the prayer)", "oturuş, ka'de (namazda)", 3),
 "tashahhud": NN("تَشَهُّد", "ش ه د", "the words of witness said while sitting in the prayer", "teşehhüd: namazda oturunca okunan şehadet sözleri, tahiyyat", 3),
 # alms — J 1:114–115, 122
 "nisab": NN("نِصَاب", "ن ص ب", "the least amount on which zakāt is due (fiqh)", "nisap: zekâtın gerektiği en az miktar (fıkıh)", 3),
 "azl-apart": NN("عَزْل", "ع ز ل", "setting apart (maṣdar)", "ayırma (masdar)", 4),
 # the fast — J 1:142–143
 "aftara": NV("أَفْطَرَ", "ف ط ر", 4, "to break the fast, not to fast", "orucu açmak, oruç tutmamak", 2),
 "istadarra": NV("اِسْتَضَرَّ", "ض ر ر", 10, "to be harmed (بِـ: by)", "zarar görmek (بِـ ile)", 5),
 "tabaa-follow": NV("تَابَعَ", "ت ب ع", 3, "to do one after another without a break", "ara vermeden peş peşe yapmak", 4),
})
_B10 = ("بَابُ الِاسْتِفْعَالِ: اِسْتَفْعَلَ يَسْتَفْعِلُ", "اِسْتَفْعَلَ يَسْتَفْعِلُ", "َ"); _B5 = ("بَابُ التَّفَعُّلِ: تَفَعَّلَ يَتَفَعَّلُ", "تَفَعَّلَ يَتَفَعَّلُ", "َ")
V376.update({
 "istayqaza": lambda: SG.derived(*_B10, "اِسْتَيْقَظ", "سْتَيْقِظ", "اِسْتَيْقِظ", "اِسْتِيقَاظ", "مُسْتَيْقِظ", note="مِثَالٌ يَائِيٌّ مِنَ الِاسْتِفْعَالِ، لَازِمٌ: اِسْتَيْقَظَ مِنْ نَوْمِهِ."),
 "istawaba": lambda: SG.derived(*_B10, "اِسْتَوْعَب", "سْتَوْعِب", "اِسْتَوْعِب", "اِسْتِيعَاب", "مُسْتَوْعِب", "مُسْتَوْعَب", "اُسْتُوعِبَ", "يُسْتَوْعَبُ", "مِثَالٌ وَاوِيٌّ مِنَ الِاسْتِفْعَالِ: قُلِبَتْ وَاوُهُ يَاءً فِي الْمَصْدَرِ — اِسْتِيعَابٌ."),
 "tayammama": lambda: SG.derived(*_B5, "تَيَمَّم", "تَيَمَّم", "تَيَمَّم", "تَيَمُّم", "مُتَيَمِّم", note="تَيَمَّمَ الصَّعِيدَ: قَصَدَهُ، ثُمَّ خُصَّ بِالْمَسْحِ بِهِ."),
 "tawaddaa": lambda: SG.derived(*_B5, "تَوَضَّأ", "تَوَضَّأ", "تَوَضَّأ", "تَوَضُّؤ", "مُتَوَضِّئ", note="مَهْمُوزُ اللَّامِ مِنَ التَّفَعُّلِ، لَازِمٌ: تَوَضَّأَ لِلصَّلَاةِ."),
 "zala-pass": lambda: LIKE("qala", [("ق", "ز")], masdar="زَوَال", ismFail="زَائِل", ismMaful=None, majhulMazi=None, majhulMudari=None, note="أَجْوَفُ وَاوِيٌّ لَازِمٌ: زَالَ يَزُولُ — وَهُوَ غَيْرُ «مَا زَالَ يَزَالُ» أُخْتِ «كَانَ»."),
 "gharaba-set": lambda: LIKE("talaa", [("ط", "غ"), ("ل", "ر"), ("ع", "ب")], masdar="غُرُوب", ismFail="غَارِب", note="غَرَبَتِ الشَّمْسُ تَغْرُبُ: غَابَتْ."),
 "awtara": lambda: SG.derived("بَابُ الْإِفْعَالِ: أَفْعَلَ يُفْعِلُ", "أَفْعَلَ يُفْعِلُ", "ُ", "أَوْتَر", "وتِر", "أَوْتِر", "إِيتَار", "مُوتِر", note="مِثَالٌ وَاوِيٌّ: أَوْتَرَ يُوتِرُ إِيتَارًا."),
 "istadara": lambda: LIKE("istaqama", [("ق", "د"), ("(?<!تُ)م", "ر")], masdar="اِسْتِدَارَة", ismFail="مُسْتَدِير", note="أَجْوَفُ مِنَ الِاسْتِفْعَالِ: اِسْتَدَارَ يَسْتَدِيرُ."),
 "aftara": lambda: LIKE("akhbara", [("خ", "ف"), ("ب", "ط")], masdar="إِفْطَار", ismFail="مُفْطِر", ismMaful=None, majhulMazi=None, majhulMudari=None, note="أَفْطَرَ الصَّائِمُ: تَرَكَ الصَّوْمَ أَوْ قَطَعَهُ."),
 "istadarra": lambda: LIKE("istahabba", [("ح", "ض"), ("ب", "ر")], masdar="اِسْتِضْرَار", ismFail="مُسْتَضِرّ", ismMaful=None, majhulMazi=None, majhulMudari=None, note="مُضَاعَفٌ عَلَى اِسْتَفْعَلَ: اِسْتَضَرَّ بِالشَّيْءِ."),
 "tabaa-follow": lambda: LIKE("jawaza3", [("ج", "ت"), ("و(?=[َِْ]ز)", "ب"), ("ز", "ع")], masdar="مُتَابَعَة", ismFail="مُتَابِع", ismMaful="مُتَابَع", majhulMazi="تُوبِعَ", note="تَابَعَ الصَّوْمَ: وَالَى بَيْنَ أَيَّامِهِ."),
})

def RAHIMAHU(ref, p=None):
    """«رَحِمَهُ اللَّهُ»: a prayer set in between"""
    return [VERB("رَحِمَهُ", "rahima", "m", enc="هُ", encref=ref, doer_after=True, g=["jumla-mutarida"], cl=(" — وَالْجُمْلَةُ دُعَاءٌ مُعْتَرِضٌ لَا مَحَلَّ لَهَا", "; the prayer «Allah have mercy on him» is set in between and has no seat", "; «Allah ona rahmet etsin» duası araya giren cümledir, mahalli yoktur")), LEXP(ALLAH_FAIL(), p)]
KH2 = ("، وَهُوَ خَبَرٌ ثَانٍ", "; a second khabar", "; ikinci haber")
def IDHA_KH(what=("", "", "")):
    """«إِذَا» stripped of the condition, the khabar: «أَوَّلُ وَقْتِ الظُّهْرِ إِذَا زَالَتِ الشَّمْسُ»"""
    return PART("إِذَا", "idha", "ظَرْفُ زَمَانٍ مُجَرَّدٌ مِنْ مَعْنَى الشَّرْطِ، مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ خَبَرٌ" + what[0] + "، مُضَافٌ إِلَى الْجُمْلَةِ بَعْدَهُ.", "إِذَا «when», here an adverb of time without a condition: built, in the seat of raf' as the khabar" + what[1] + ", annexed to the clause after it.", "«İzâ» — burada şart anlamı taşımayan zaman zarfı: mebnî, mahallen merfû haber" + what[2] + "; sonraki cümleye muzâf.", ["maful-fih", "mubtada-khabar"])
def MA_WAQT():
    """«مَا لَمْ …» as the khabar of a time: the maṣdar it makes stands for a stretch of time"""
    return MA_ZARF((" — وَالْمَصْدَرُ الْمُؤَوَّلُ نَائِبٌ عَنْ ظَرْفِ الزَّمَانِ، مُتَعَلِّقٌ بِمَحْذُوفٍ خَبَرٍ", "; the maṣdar it makes stands in for an adverb of time and hangs on an omitted khabar", "; te'vîlî masdar zaman zarfının yerini tutar, mahzûf habere müteallik"))
WQ_MA = (" — وَالْجُمْلَةُ صِلَةُ «مَا» الْمَصْدَرِيَّةِ لَا مَحَلَّ لَهَا", "; the clause completes «mā» and has no seat", "; cümle masdariyye «mâ»nın sılasıdır, mahalli yoktur")
def MA_SH(pre=()):
    """«مَا زَادَ … فَـ»: the conditional mā, the mubtadaʾ"""
    return PART(_wf3(pre) + "مَا", "ma-shartiyya", "اسْمُ شَرْطٍ جَازِمٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ، وَالْخَبَرُ جُمْلَتَا الشَّرْطِ وَالْجَوَابِ.", "مَا «whatever», a noun of condition that puts its verbs in jazm, in the seat of raf' as the mubtadaʾ; condition and answer are its khabar.",
                "«Mâ» — «ne … -se»: cezmeden şart ismi, mahallen merfû mübtedâ; haberi şart ve cevap cümleleridir.", ["in-shartiyya", "mubtada-khabar"], pre=pre, pos="pron")
def MA_MSD(what=("", "", "")):
    """«مَا» that makes a maṣdar of the verb after it: «بَعْدَ مَا صَلَّى»"""
    return PART("مَا", "ma-masdariyya", "حَرْفٌ مَصْدَرِيٌّ مَبْنِيٌّ عَلَى السُّكُونِ" + what[0] + ".", "مَا that makes a maṣdar of the verb after it" + what[1] + ".", "Masdariyye «mâ»: sonraki fiille masdar olur" + what[2] + ".", ["masdar"])
def ALLATI(seat): return PART("الَّتِي", "allati", "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ " + seat[0] + ".", "«which», a feminine relative noun, built, " + seat[1] + ".", "«ki o» (müennes): ism-i mevsûl, mebnî, " + seat[2] + ".", ["ism-mawsul", "naat-sifa"], pos="pron")
VK["mAtd"] = ("فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ الْمُقَدَّرِ عَلَى الْأَلِفِ الْمَحْذُوفَةِ لِالْتِقَاءِ السَّاكِنَيْنِ، وَالتَّاءُ تَاءُ التَّأْنِيثِ، وَأَلِفُ الِاثْنَتَيْنِ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ فَاعِلٌ", "A past verb built on a fatḥa that stands on its dropped alif; the tāʾ is the feminine's, and the alif of the two women is its doer, in the seat of raf'", "Düşen elifi üzerindeki mukadder fetha üzere mebnî mâzî; tâ te'nîs tâsıdır, tesniye elifi fâildir, mahallen merfû")

# ==== stage three: al-Hidāya and al-Ikhtiyār — a chapter with its reasons («لِأَنَّ …»، «وَلَنَا …»، «بِخِلَافِ …») =============================================
BOOKS.update({
 "hidaya": ("«الْهِدَايَةُ فِي شَرْحِ بِدَايَةِ الْمُبْتَدِي» لِبُرْهَانِ الدِّينِ عَلِيِّ بْنِ أَبِي بَكْرٍ الْمَرْغِينَانِيِّ (ت ٥٩٣ هـ)، بِتَصْحِيحِ طَلَالِ يُوسُفَ، دَارُ إِحْيَاءِ التُّرَاثِ الْعَرَبِيِّ، بَيْرُوتُ، ط ١، ١٤٢٥ هـ / ٢٠٠٤ م (الشَّامِلَةُ ١١٨٢٠)",
            "al-Marghīnānī's «al-Hidāya» (Burhān al-Dīn ʿAlī b. Abī Bakr, d. 593 AH / 1197), his own commentary on his matn «Bidāyat al-mubtadī», corrected by Ṭalāl Yūsuf, Dār Iḥyāʾ al-Turāth al-ʿArabī, Beirut, 1st ed. 1425 / 2004 (Shamela book 11820)",
            "Mergīnânî'nin «el-Hidâye»si (Burhâneddîn Ali b. Ebî Bekr, ö. 593 / 1197), kendi metni «Bidâyetü'l-mübtedî»nin şerhi; tashih: Talâl Yûsuf, Dâru İhyâi't-Türâsi'l-Arabî, Beyrut, 1. bs., 1425 / 2004 (Şâmile kitap 11820)"),
 "ikhtiyar": ("«الِاخْتِيَارُ لِتَعْلِيلِ الْمُخْتَارِ» لِعَبْدِ اللَّهِ بْنِ مَحْمُودٍ الْمَوْصِلِيِّ (ت ٦٨٣ هـ)، مَطْبَعَةُ الْحَلَبِيِّ، الْقَاهِرَةُ، ١٣٥٦ هـ / ١٩٣٧ م (الشَّامِلَةُ ١٠٦٦)",
              "al-Mawṣilī's «al-Ikhtiyār li-taʿlīl al-Mukhtār» (ʿAbd Allāh b. Maḥmūd, d. 683 AH / 1284), his own commentary on his matn «al-Mukhtār», Maṭbaʿat al-Ḥalabī, Cairo, 1356 / 1937 (Shamela book 1066; its modern editor's notes are not used)",
              "Mevsılî'nin «el-İhtiyâr li-ta'lîli'l-Muhtâr»ı (Abdullah b. Mahmûd, ö. 683 / 1284), kendi metni «el-Muhtâr»ın şerhi; Matbaatü'l-Halebî, Kahire, 1356 / 1937 (Şâmile kitap 1066; bugünkü nâşirin notları alınmamıştır)"),
})
RANK = {
 "hidaya": ("وَ«الْهِدَايَةُ» مِنَ الْكُتُبِ الْمُعْتَمَدَةِ فِي الْمَذْهَبِ، وَمَتْنُهَا يَجْمَعُ مَسَائِلَ «الْمُخْتَصَرِ» لِلْقُدُورِيِّ وَ«الْجَامِعِ الصَّغِيرِ» لِمُحَمَّدِ بْنِ الْحَسَنِ؛ وَالْفَتْوَى تُطْلَبُ مِنْ عَالِمٍ. ",
            "RANK: al-Hidāya is one of the books the school relies on; its matn gathers the questions of al-Qudūrī's Mukhtaṣar and of Muḥammad b. al-Ḥasan's al-Jāmiʿ al-ṣaghīr. A fatwa is asked from a scholar. ",
            "MERTEBESİ: el-Hidâye mezhebin mu'temed kitaplarındandır; metni, Kudûrî'nin Muhtasar'ı ile Muhammed b. el-Hasen'in el-Câmiu's-sagîr'inin meselelerini toplar. Fetva bir âlimden istenir. "),
 "ikhtiyar": ("وَ«الْمُخْتَارُ» مِنَ الْمُتُونِ الْأَرْبَعَةِ الْمُعْتَمَدَةِ عِنْدَ الْمُتَأَخِّرِينَ مِنَ الْحَنَفِيَّةِ، وَ«الِاخْتِيَارُ» شَرْحُ صَاحِبِهِ عَلَيْهِ؛ وَالْفَتْوَى تُطْلَبُ مِنْ عَالِمٍ. ",
              "RANK: al-Mukhtār is one of the «four matns» the later Ḥanafīs rely on, and al-Ikhtiyār is its author's own commentary. A fatwa is asked from a scholar. ",
              "MERTEBESİ: el-Muhtâr, sonraki Hanefîlerin dayandığı «dört metin»den biridir; el-İhtiyâr da müellifinin kendi şerhidir. Fetva bir âlimden istenir. "),
}
def extra3(book, hadith=None, diff=None):
    """the rank line, the ḥadīths' places with the takhrīj's judgement, and the difference of the imams with the view the book prefers"""
    h, d = hadith or ("", "", ""), diff or ("", "", "")
    return tuple(RANK[book][i] + (("الْأَحَادِيثُ وَالْآثَارُ: ", "THE ḤADĪTHS AND REPORTS: ", "HADİSLER VE ESERLER: ")[i] + h[i] + ". " if h[i] else "") + (("الْخِلَافُ: ", "THE DIFFERENCE: ", "İHTİLÂF: ")[i] + d[i] + ". " if d[i] else "") for i in range(3))

VK["pu5"] = ("فِعْلٌ مُضَارِعٌ مَبْنِيٌّ لِلْمَجْهُولِ مَرْفُوعٌ وَعَلَامَةُ رَفْعِهِ ثُبُوتُ النُّونِ لِأَنَّهُ مِنَ الْأَفْعَالِ الْخَمْسَةِ، وَالْوَاوُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ نَائِبُ فَاعِلٍ", "A present verb in the passive, in raf' by its standing nūn (one of the five verbs); the waw is its deputy doer, in the seat of raf'", "Meçhul muzâri, sübût-i nûn ile merfû (ef'âl-i hamse); vâv nâib-i fâildir, mahallen merfû")
VK["pua"] = ("فِعْلٌ مُضَارِعٌ مَبْنِيٌّ لِلْمَجْهُولِ مَرْفُوعٌ وَعَلَامَةُ رَفْعِهِ الضَّمَّةُ الْمُقَدَّرَةُ عَلَى الْأَلِفِ لِلتَّعَذُّرِ", "A present verb in the passive, in raf' by a ḍamma estimated on the alif", "Meçhul muzâri, elif üzerinde takdîrî damme ile merfû")
VK["u5kay"] = ("فِعْلٌ مُضَارِعٌ مَنْصُوبٌ بَعْدَ «كَيْ» وَعَلَامَةُ نَصْبِهِ حَذْفُ النُّونِ لِأَنَّهُ مِنَ الْأَفْعَالِ الْخَمْسَةِ، وَالْوَاوُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ فَاعِلٌ", "A present verb in nasb after kay, by dropping its nūn (one of the five verbs); the waw is its doer, in the seat of raf'", "«Key»den sonra mansûb muzâri, nûnun hazfi ile (ef'âl-i hamse); vâv fâildir, mahallen merfû")
def _own_lead(t, stem):
    """after a fused وَ / فَ the particle's own letters are explained, not the whole word: «وَلِأَنَّ اللَّامُ …» → «وَاللَّامُ …»"""
    t["irab"]["ar"] = t["irab"]["ar"].replace(stem + " ", "", 1); return t
def LI_ANNA(hang, pre=(), enc=None, ref=("", "", ""), cl=("", "", "")):
    """«لِأَنَّ» (with its fused وَ / فَ and its pronoun): the lām of cause and أَنَّ in one word, as the whole shelf writes it"""
    body = "أَنَّ" + (enc or ""); la, le, lt = "", "", ""
    for k in pre: la, le, lt = la + PRE_TXT[k][0], le + PRE_TXT[k][1], lt + PRE_TXT[k][2]
    pr = ("، وَ" + PRON_AR.get(enc, enc) + " ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ فِي مَحَلِّ نَصْبٍ اسْمُهَا" + ("، يَعُودُ عَلَى " + ref[0] if ref[0] else ""), "; the attached pronoun is its noun, in the seat of nasb" + (" (" + ref[1] + ")" if ref[1] else ""), "; bitişik zamir ismidir, mahallen mansûb" + (" (" + ref[2] + ")" if ref[2] else "")) if enc else ("", "", "")
    segs = [seg(*PF[k.split("-")[0]]) for k in pre] + [seg("لِ", "li", "prep"), seg("أَنَّ", "anna", "part")] + ([seg(enc, PRON[enc], "pron")] if enc else [])
    return tok(_wf3(pre) + "لِ" + body, "lianna", "part", ["huruf-jarr", "inna-wa-akhawatuha", "mawadi-fath-anna"] + (["al-bariz-al-muttasil"] if enc else []),
        la + "اللَّامُ حَرْفُ جَرٍّ لِلتَّعْلِيلِ، وَ«أَنَّ» حَرْفُ تَوْكِيدٍ وَنَصْبٍ" + pr[0] + " — وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ جَرٍّ بِاللَّامِ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ " + hang[0] + cl[0] + ".",
        le + "«because»: the lam of cause, a jarr letter, and أَنَّ «that», which puts its noun in nasb" + pr[1] + "; the maṣdar it makes is in jarr after the lam, hanging on " + hang[1] + cl[1] + ".",
        lt + "«çünkü»: ta'lîl lâmı cer harfidir, «enne» te'kîd ve nasb harfidir" + pr[2] + "; te'vîlî masdar lâm ile mahallen mecrûr, câr-mecrûr " + hang[2] + " müteallik" + cl[2] + ".", segments=segs)
MH = (" — وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ مُؤَخَّرٌ", "; the maṣdar it makes is the mubtadaʾ, placed after its khabar", "; te'vîlî masdar mahallen merfû, sona bırakılmış mübtedâdır")
MF = (" — وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ", "; the maṣdar it makes is the object, in the seat of nasb", "; te'vîlî masdar mahallen mansûb mef'ûlün bih")
MFA = (" — وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ رَفْعٍ فَاعِلٌ", "; the maṣdar it makes is the doer, in the seat of raf'", "; te'vîlî masdar mahallen merfû fâildir")
HNF = ("أَئِمَّتِنَا الْحَنَفِيَّةِ", "us, the Ḥanafīs", "biz Hanefîler")
SAHIB2 = ("أَبِي يُوسُفَ وَمُحَمَّدٍ", "Abū Yūsuf and Muḥammad", "Ebû Yûsuf ile Muhammed")
def WALANA(): return PRON_J("وَلَنَا", "li", "نَا", KHM, ref=HNF, pre=("wa-isti",), role=(" — أَيْ: وَدَلِيلُنَا", " — «our proof is»", " — «bizim delilimiz»"))
def BIKHILAF(full="بِخِلَافِ", pre=()): return NOUN(full, "khilaf", "majr", pre=("bi",), mudaf=True, note=tuple(a + b for a, b in zip(JN(HM("حَالٍ", "ḥāl", "hâle")), ("، أَيْ: حَالَ كَوْنِهِ مُخَالِفًا", ": «unlike»", ": «-in aksine»"))))
def SARA(full, k, **kw):
    """صَارَ, the sister of kāna, by KANA's own wording"""
    t = KANA(full, k, **kw); t["lex"] = "sara"
    for g in t.get("segments", []):
        if g["lex"] == "kana": g["lex"] = "sara"
    return t
def KH_SARA(what="khabar of ṣāra"): return JN(HM("خَبَرِ «صَارَ»", "khabar of ṣāra", "«sâra»nın haberine"))
def AMMA(pre=()): return PART(_wf3(pre) + "أَمَّا", "amma", "حَرْفُ شَرْطٍ وَتَفْصِيلٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "أَمَّا «as for …», a particle of condition and of detail; its answer takes the fa.", "«Emmâ» — «… gelince»: şart ve tafsil harfi; cevabı fâ alır.", ["amma-tafsiliyya"], pre=pre)
FA_AMMA = ("الْفَاءُ رَابِطَةٌ لِجَوَابِ «أَمَّا»، وَ", "The fa ties the answer of أَمَّا; ", "Fâ «emmâ»nın cevabını bağlar; "); PRE_TXT["fa-amma"] = FA_AMMA
def BAL(): return PART("بَلْ", "bal", "حَرْفُ إِضْرَابٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا عَمَلَ لَهُ، يَنْتَقِلُ بِهِ الْكَلَامُ إِلَى مَا هُوَ أَقْوَى.", "بَلْ «rather, what is more», which moves the speech on to something stronger; it governs nothing.", "«Bel» — «hattâ»: sözü daha kuvvetlisine geçiren idrâb harfi, amel etmez.", ["aw-imma-am-la-bal-lakin-fil-kafiya"])
def LAKINNA(full, enc, ref, pre=("wa",), cl=("", "", "")):
    return PART(full, "lakinna", "حَرْفُ اسْتِدْرَاكٍ وَنَصْبٍ، وَ" + PRON_AR.get(enc, enc) + " ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ فِي مَحَلِّ نَصْبٍ اسْمُ «لَكِنَّ»، يَعُودُ عَلَى " + ref[0] + cl[0] + ".", "لَكِنَّ «but», a sister of inna that sets a thought right; the attached pronoun is its noun, in the seat of nasb (" + ref[1] + ")" + cl[1] + ".", "«Lâkinne» — «fakat»: istidrâk ve nasb harfi; bitişik zamir ismi, mahallen mansûb (" + ref[2] + ")" + cl[2] + ".", ["inna-wa-akhawatuha", "al-bariz-al-muttasil"], pre=pre, enc=enc)
def INNA_E(full, enc, ref, pre=("fa-isti",), cl=("", "", "")):
    return PART(full, "inna", "حَرْفُ تَوْكِيدٍ وَنَصْبٍ، وَ" + PRON_AR.get(enc, enc) + " ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ فِي مَحَلِّ نَصْبٍ اسْمُ «إِنَّ»، يَعُودُ عَلَى " + ref[0] + cl[0] + ".", "إِنَّ, a particle of emphasis; the attached pronoun is its noun, in the seat of nasb (" + ref[1] + ")" + cl[1] + ".", "«İnne» — te'kîd ve nasb harfi; bitişik zamir ismi, mahallen mansûb (" + ref[2] + ")" + cl[2] + ".", ["inna-wa-akhawatuha", "al-bariz-al-muttasil"], pre=pre, enc=enc)
def KADHALIKA(hang, pre=("wa",), p=None):
    """«وَكَذَلِكَ»: the kāf of likeness and the demonstrative in its jarr"""
    la, le, lt = ("", "", "")
    for k in pre: la, le, lt = la + PRE_TXT[k][0], le + PRE_TXT[k][1], lt + PRE_TXT[k][2]
    return tok(_wf3(pre) + "كَذَلِكَ", "dhalika", "pron", ["huruf-jarr", "asma-al-ishara"], la + "الْكَافُ حَرْفُ جَرٍّ وَتَشْبِيهٍ، وَ«ذَلِكَ» اسْمُ إِشَارَةٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ بِالْكَافِ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ " + hang[0] + ".",
        le + "«likewise»: the kaf of likeness, a jarr letter, and ذَلِكَ, a demonstrative in the seat of jarr after it; the phrase hangs on " + hang[1] + ".", lt + "«böylece»: teşbih kâfı cer harfidir, «zâlike» işaret ismi, kâf ile mahallen mecrûr; câr-mecrûr " + hang[2] + " müteallik.",
        punct=p, segments=[seg(*PF[k.split("-")[0]]) for k in pre] + [seg("كَ", "ka", "prep"), seg("ذَلِكَ", "dhalika", "pron")])
def SALAWAT_SALAM(p=None):
    """«عَلَيْهِ الصَّلَاةُ وَالسَّلَامُ»: a prayer set in between"""
    J = (" — وَالْجُمْلَةُ دُعَاءٌ مُعْتَرِضٌ لَا مَحَلَّ لَهَا", " — the prayer is set in between and has no seat", " — dua cümlesi araya girmiştir, mahalli yoktur")
    return [PRON_J("عَلَيْهِ", "ala", "هِ", KHM, ref=("النَّبِيِّ", "the Prophet", "Peygamber")), NOUN("الصَّلَاةُ", "salat", "mubtm", note=J), NOUN("وَالسَّلَامُ", "salam", "atf", "raf", pre=("wa",), of=("الصَّلَاةُ", "blessing", "salât"), p=p)]
def ALAYHI_SALAM(ref, p=None):
    return [PRON_J("عَلَيْهِ", "ala", "هِ", KHM, ref=ref), NOUN("السَّلَامُ", "salam", "mubtm", p=p, note=(" — وَالْجُمْلَةُ دُعَاءٌ مُعْتَرِضٌ لَا مَحَلَّ لَهَا", " — the prayer «peace be on him» is set in between and has no seat", " — «selâm ona» duası araya girmiştir, mahalli yoktur"))]
def RADIYA_ANHU(ref, p=None):
    return [VERB("رَضِيَ", "radiya", "m", g=["naqis-verbs", "jumla-mutarida"], doer_after=True, cl=(" — وَالْجُمْلَةُ دُعَاءٌ مُعْتَرِضٌ لَا مَحَلَّ لَهَا", "; the prayer «may God be pleased with him» is set in between and has no seat", "; «Allah ondan razı olsun» duası araya girmiştir, mahalli yoktur")), ALLAH_FAIL(), PRON_J("عَنْهُ", "an", "هُ", HG("رَضِيَ", "be pleased", "radıye'ye"), ref=ref, p=p)]
def RAHIMAHUMA(ref, p=None):
    return [VERB("رَحِمَهُمَا", "rahima", "m", enc="هُمَا", encref=ref, doer_after=True, g=["jumla-mutarida"], cl=(" — وَالْجُمْلَةُ دُعَاءٌ مُعْتَرِضٌ لَا مَحَلَّ لَهَا", "; the prayer «Allah have mercy on them both» is set in between and has no seat", "; «Allah ikisine rahmet etsin» duası araya girmiştir, mahalli yoktur")), LEXP(ALLAH_FAIL(), p)]
def RAHIMAHU_T(ref, p=None): return RAHIMAHU(ref) + [TAALA(p)]
SAW3 = SALLA
def LI_ABI_HANIFA(hang=KHM):
    """«وَلِأَبِي حَنِيفَةَ»: «Abū Ḥanīfa's proof is»"""
    return [NOUN("وَلِأَبِي", "ab", "majr", "jarr", sign="5", mudaf=True, pre=("wa-isti", "li"), note=tuple(a + b for a, b in zip(JN(hang), ("، أَيْ: وَدَلِيلُهُ", ": «his proof is»", ": «delili şudur»")))), NAME("حَنِيفَةَ", "hanifa", "mi", dipt="tanith")]
def LAHUMA(full="وَلَهُمَا", pre=("wa-isti",), ref=SAHIB2): return PRON_J(full, "li", "هُمَا", KHM, ref=ref, pre=pre, role=(" — أَيْ: وَدَلِيلُهُمَا", " — «their proof is»", " — «ikisinin delili»"))
_FAB4 = ("بَابُ الْإِفْعَالِ: أَفْعَلَ يُفْعِلُ", "أَفْعَلَ يُفْعِلُ", "ُ"); _B6 = ("بَابُ التَّفَاعُلِ: تَفَاعَلَ يَتَفَاعَلُ", "تَفَاعَلَ يَتَفَاعَلُ", "َ")
NEW376.update({
 "tathlith": NN("تَثْلِيث", "ث ل ث", "doing a thing three times (maṣdar, Form II; fiqh, of washing)", "üçleme: bir işi üç kez yapma (masdar, II. bâb; fıkıhta yıkama için)", 5),
 "maghsul": NN("مَغْسُول", "غ س ل", "what is washed: the limbs that are washed in the ablution, not wiped (ism mafʿūl)", "yıkanan: abdestte meshedilmeyip yıkanan uzuv (ism-i mef'ûl)", 4),
 "qurba-act": NN("قُرْبَة", "ق ر ب", "an act of drawing near to God, done for reward (fiqh)", "kurbet: Allah'a yaklaşmak için, sevap umarak yapılan iş (fıkıh)", 5),
 "abrada-cool": NV("أَبْرَدَ", "ب ر د", 4, "to come into the cool of the day; أَبْرِدُوا بِالظُّهْرِ: pray the noon prayer when the heat has broken", "serinliğe girmek; أَبْرِدُوا بِالظُّهْرِ: öğleyi hararet kırılınca kılın", 5),
 "fayh": NN("فَيْح", "ف ي ح", "the spreading, the blast of heat", "yayılma; sıcağın yalımı, kaynayışı", 6),
 "taarada": NV("تَعَارَضَ", "ع ر ض", 6, "to conflict, to stand one against another (of proofs)", "çelişmek, birbirine karşı durmak (deliller için), teâruz etmek", 5),
 "inqada-elapse": NV("اِنْقَضَى", "ق ض ي", 7, "to come to an end, to run out", "sona ermek, bitmek", 4),
 "ajzaa": NV("أَجْزَأَ", "ج ز أ", 4, "to be enough, to count as having done the duty (fiqh)", "yetmek, borcu düşürmek: ibadetin yerine geçmesi (fıkıh)", 5),
 "man-sulami": {**NP("مَعْن", "Maʿn — here Maʿn b. Yazīd al-Sulamī, a Companion, as his father and grandfather were", "Ma'n — burada Ma'n b. Yezîd es-Sülemî: babası ve dedesi gibi sahâbî", 4)},
 "tasadaqa": NV("تَصَادَقَ", "ص د ق", 6, "to bear each other out, to agree that a thing was so", "birbirini doğrulamak, bir şey üzerinde sözleri uymak", 5),
 "tasaduq": NN("تَصَادُق", "ص د ق", "bearing each other out (maṣdar, Form VI)", "birbirini doğrulama (masdar, VI. bâb)", 5),
 "hisba": NN("حِسْبَة", "ح س ب", "doing good for God's reward alone (from اِحْتَسَبَ)", "hisbe: karşılığı yalnız Allah'tan bekleyerek iyilik etme (اِحْتَسَبَ'den)", 5),
 "muda": NN("مُودَع", "و د ع", "the one with whom a deposit is left (ism mafʿūl of أَوْدَعَ; fiqh)", "emanet bırakılan kimse, müdâ (أَوْدَعَ'nın ism-i mef'ûlü; fıkıh)", 5),
 "mustawda": NN("مُسْتَوْدَع", "و د ع", "the one asked to keep a deposit (ism mafʿūl of اِسْتَوْدَعَ)", "kendisinden emaneti saklaması istenen kimse (اِسْتَوْدَعَ'nın ism-i mef'ûlü)", 5),
 "mughill": NN("مُغِلّ", "غ ل ل", "one who is false to his trust (ism fāʿil of أَغَلَّ)", "hain, emanete ihanet eden (أَغَلَّ'nin ism-i fâili)", 6),
 "istida-wadia": NN("اِسْتِيدَاع", "و د ع", "leaving a thing in someone's keeping (maṣdar, Form X)", "emanet bırakma, saklanmasını isteme (masdar, X. bâb)", 5),
 "taattala": NV("تَعَطَّلَ", "ع ط ل", 5, "to come to a stop, to be left undone", "aksamak, işlemez hâle gelmek", 4),
 "iltazama": NV("اِلْتَزَمَ", "ل ز م", 8, "to take upon oneself, to bind oneself to", "üstlenmek, iltizam etmek", 4),
 "mulazama": NN("مُلَازَمَة", "ل ز م", "staying with a thing and not leaving it (maṣdar, Form III)", "bir şeyden ayrılmama, sürekli yanında durma (masdar, III. bâb)", 5),
 "istishab": NN("اِسْتِصْحَاب", "ص ح ب", "taking (a thing) along with one (maṣdar, Form X)", "yanında götürme (masdar, X. bâb)", 6),
 "gharasa": NV("غَرَسَ", "غ ر س", 1, "to plant (a tree)", "(ağaç) dikmek", 3),
 "ghars": NN("غَرْس", "غ ر س", "planting; what is planted, trees", "dikme; dikilen ağaç", 3),
 "muir": NN("مُعِير", "ع و ر", "the lender of a thing for use (ism fāʿil of أَعَارَ; fiqh)", "ödünç (âriyet) veren, muîr (أَعَارَ'nın ism-i fâili; fıkıh)", 5),
 "iara": NN("إِعَارَة", "ع و ر", "lending a thing for use, without a price (maṣdar, Form IV; fiqh)", "karşılıksız kullanmaya verme, iâre (masdar, IV. bâb; fıkıh)", 5),
 "waqqata": NV("وَقَّتَ", "و ق ت", 2, "to set a time for a thing", "vakit tayin etmek, süre koymak", 4),
 "mughtarr": NN("مُغْتَرّ", "غ ر ر", "one who deceived himself, who relied on what was not said (ism fāʿil of اِغْتَرَّ)", "kendi kendine aldanan (اِغْتَرَّ'nin ism-i fâili)", 6),
 "khulf": NN("خُلْف", "خ ل ف", "breaking (a promise)", "(sözden) caymak, sözünde durmama", 4),
 "quduri": NP("الْقُدُورِيّ", "al-Qudūrī — Abū al-Ḥusayn Aḥmad b. Muḥammad (d. 428), author of the Mukhtaṣar", "Kudûrî — Ebü'l-Hüseyn Ahmed b. Muhammed (ö. 428), el-Muhtasar'ın müellifi", 3),
 "mukhtasar-book": NN("مُخْتَصَر", "خ ص ر", "an abridged book, a short handbook; al-Mukhtaṣar: al-Qudūrī's", "muhtasar, kısa el kitabı; el-Muhtasar: Kudûrî'nin kitabı", 3),
 "mizaj": NN("مِزَاج", "م ز ج", "the constitution, the balance of the body's humours", "mizaç: bedendeki karışımların dengesi", 5),
 "aqlaa": NV("أَقْلَعَ", "ق ل ع", 4, "to give up, to desist (عَنْ: from)", "vazgeçmek, bırakmak (عَنْ: -den)", 4),
 "tashajur": NN("تَشَاجُر", "ش ج ر", "quarrelling with one another (maṣdar, Form VI)", "birbiriyle çekişme (masdar, VI. bâb)", 5),
 "tanazu": NN("تَنَازُع", "ن ز ع", "contending with one another (maṣdar, Form VI)", "niza, birbiriyle çekişme (masdar, VI. bâb)", 5),
 "mansha": NN("مَنْشَأ", "ن ش أ", "the place a thing grows from, its origin", "menşe, bir şeyin doğduğu yer", 5),
 "mathar": NN("مَثَار", "ث و ر", "the place from which a thing is stirred up", "bir şeyin koptuğu, kabardığı yer", 6),
 "hallala": NV("حَلَّلَ", "ح ل ل", 2, "to make lawful", "helâl kılmak", 3),
 "amass": NN("أَمَسّ", "م س س", "more pressing (elative; of need)", "daha ivedi, daha şiddetli (ism-i tafdîl; ihtiyaç için)", 6),
 "itfa": NN("إِطْفَاء", "ط ف أ", "putting out (a fire) (maṣdar, Form IV)", "söndürme (masdar, IV. bâb)", 4),
 "thaira": NN("ثَائِرَة", "ث و ر", "a flare of anger, hostility that breaks out", "kabaran öfke, kopan düşmanlık", 6),
 "tajwiz": NN("تَجْوِيز", "ج و ز", "allowing, holding valid (maṣdar, Form II)", "caiz görme, geçerli sayma (masdar, II. bâb)", 5),
 "muaqada": NN("مُعَاقَدَة", "ع ق د", "a contract made between two sides (maṣdar, Form III)", "iki tarafın yaptığı akit (masdar, III. bâb)", 5),
 "khalil-ibrahim": NP("الْخَلِيل", "al-Khalīl, «the friend (of God)» — the Prophet Ibrāhīm", "el-Halîl, «(Allah'ın) dostu» — Hz. İbrâhîm", 3),
 "jarin": NN("جَارٍ", "ج ر ي", "running, going on (ism fāʿil of جَرَى)", "akan, süregelen (جَرَى'nın ism-i fâili)", 3),
})
V376.update({
 "abrada-cool": lambda: SG.derived(*_FAB4, "أَبْرَد", "بْرِد", "أَبْرِد", "إِبْرَاد", "مُبْرِد", note="أَبْرَدَ بِالصَّلَاةِ: أَخَّرَهَا إِلَى انْكِسَارِ الْحَرِّ."),
 "taarada": lambda: SG.derived(*_B6, "تَعَارَض", "تَعَارَض", "تَعَارَض", "تَعَارُض", "مُتَعَارِض", note="لَازِمٌ: تَعَارَضَ الدَّلِيلَانِ."),
 "tasadaqa": lambda: SG.derived(*_B6, "تَصَادَق", "تَصَادَق", "تَصَادَق", "تَصَادُق", "مُتَصَادِق", note="لِلْمُشَارَكَةِ: تَصَادَقَ الرَّجُلَانِ عَلَى الْأَمْرِ."),
 "inqada-elapse": lambda: LIKE("injala", [("ج", "ق"), ("ل", "ض")], masdar="اِنْقِضَاء", ismFail="مُنْقَضٍ", note="نَاقِصٌ مِنَ الِانْفِعَالِ، لَازِمٌ: اِنْقَضَى الْوَقْتُ يَنْقَضِي."),
 "ajzaa": lambda: LIKE("anbaa", [("ن(?=ْب|َب)", "ج"), ("ب", "ز")], masdar="إِجْزَاء", ismFail="مُجْزِئ", ismMaful=None, majhulMazi=None, majhulMudari=None, note="مَهْمُوزُ اللَّامِ مِنَ الْإِفْعَالِ: أَجْزَأَهُ الشَّيْءُ: كَفَاهُ وَسَقَطَ بِهِ الْوَاجِبُ."),
 "taattala": lambda: SG.derived(*_B5, "تَعَطَّل", "تَعَطَّل", "تَعَطَّل", "تَعَطُّل", "مُتَعَطِّل", note="لَازِمٌ: تَعَطَّلَ الْأَمْرُ: وَقَفَ."),
 "iltazama": lambda: SG.derived("الْبَابُ الثَّامِنُ: اِفْتَعَلَ يَفْتَعِلُ اِفْتِعَالًا", "اِفْتَعَلَ يَفْتَعِلُ", "َ", "اِلْتَزَم", "لْتَزِم", "اِلْتَزِم", "اِلْتِزَام", "مُلْتَزِم", "مُلْتَزَم", "اُلْتُزِمَ", "يُلْتَزَمُ", "مُتَعَدٍّ: اِلْتَزَمَ الْحِفْظَ."),
 "gharasa": lambda: LIKE("daraba", [("ض", "غ"), ("ب", "س")], masdar="غَرْس", ismFail="غَارِس", ismMaful="مَغْرُوس", note="غَرَسَ الشَّجَرَةَ يَغْرِسُهَا."),
 "waqqata": lambda: LIKE("arrafa", [("ع", "و"), ("ر", "ق"), ("ف", "ت"), ("تْت", "تّ")], masdar="تَوْقِيت", ismFail="مُوَقِّت", ismMaful="مُوَقَّت", note="مُتَعَدٍّ: وَقَّتَ الْعَارِيَّةَ: جَعَلَ لَهَا وَقْتًا."),
 "aqlaa": lambda: SG.derived(*_FAB4, "أَقْلَع", "قْلِع", "أَقْلِع", "إِقْلَاع", "مُقْلِع", note="يَتَعَدَّى بِـ«عَنْ»: أَقْلَعَ عَنِ الذَّنْبِ."),
 "hallala": lambda: LIKE("arrafa", [("ع", "ح"), ("ر", "ل"), ("ف", "ل")], masdar="تَحْلِيل", ismFail="مُحَلِّل", ismMaful="مُحَلَّل", note="مُضَاعَفٌ مِنَ التَّفْعِيلِ: حَلَّلَهُ: جَعَلَهُ حَلَالًا."),
})
def YA_NIDA(pre=()): return PART(_wf3(pre) + "يَا", "ya-nida", "حَرْفُ نِدَاءٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "يَا «O», the particle of the call.", "Nidâ harfi «yâ».", ["vocative-munada"], pre=pre)
def MUNADA(full, lex, p=None):
    """a single proper name called on: built on ḍamma in the seat of nasb"""
    return tok(full, lex, "propn", ["vocative-munada", "al-mabni-ghayr-al-lazim-al-maqtu-an-al-idafa-wal-munada"], "مُنَادًى مُفْرَدٌ عَلَمٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ نَصْبٍ.", "The one called on: a single proper name, built on ḍamma, in the seat of nasb.", "Münâdâ: müfred alem, damme üzere mebnî, mahallen mansûb.", punct=p)
def LAW(pre=()): return PART(_wf3(pre) + "لَوْ", "law", "حَرْفُ شَرْطٍ غَيْرُ جَازِمٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "لَوْ «if», a particle of condition that puts nothing in jazm.", "«Lev» — cezm etmeyen şart harfi.", ["huruf-al-shart-fil-kafiya"], pre=pre)
SHL = (" — وَالْجُمْلَةُ شَرْطُ «لَوْ» لَا مَحَلَّ لَهَا", "; the clause is the condition of «law» and has no seat", "; cümle «lev»in şartıdır, mahalli yoktur")
JWL = (" — وَالْجُمْلَةُ جَوَابُ «لَوْ» لَا مَحَلَّ لَهَا", "; the clause is the answer of «law» and has no seat", "; cümle «lev»in cevabıdır, mahalli yoktur")
JRF = (" — وَالْجُمْلَةُ جَوَابُ الشَّرْطِ، وَرُفِعَ الْمُضَارِعُ لِأَنَّ الشَّرْطَ مَاضٍ فِي الْمَعْنَى", "; the clause is the answer of the condition; the verb may stay in raf' because the condition is past in sense", "; cümle şartın cevabıdır; şart anlamca mâzî olduğundan muzâri merfû kalabilir")
NEW376["qal-uproot"] = NN("قَلْع", "ق ل ع", "uprooting, pulling out (maṣdar)", "sökme, yerinden çıkarma (masdar)", 4)
def PMX(full, sg, key, hang, w="ma", pre=(), en="what", tr="şey", p=None):
    """PM with a fused وَ / فَ: the letter itself is explained («وَاللَّامُ …»), not the whole word"""
    t = PM(full, sg, key, hang, w=w, pre=pre, en=en, tr=tr, p=p); return _own_lead(t, full[2:]) if pre else t
GHAYR_NAAT = lambda full, of, case="jarr", p=None: NOUN(full, "ghayr", "naat", case, mudaf=True, of=of, p=p)
def KADHA(pre=(), note=("", "", "")):
    """«فَكَذَا»: like that — the kāf of likeness and the demonstrative, written as one"""
    return PART(_wf3(pre) + "كَذَا", "kadha", "الْكَافُ حَرْفُ تَشْبِيهٍ وَ«ذَا» اسْمُ إِشَارَةٍ" + note[0] + ".", "«so too»: the kaf of likeness and the demonstrative ذَا" + note[1] + ".", "«böylece»: teşbih kâfı ile işaret ismi «zâ»" + note[2] + ".", ["asma-al-ishara", "huruf-jarr"], pre=pre, pos="pron")
HAYTHU = lambda: PART("حَيْثُ", "haythu", "ظَرْفٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ نَصْبٍ، مُضَافٌ إِلَى الْجُمْلَةِ بَعْدَهُ، وَفِيهِ هُنَا مَعْنَى التَّعْلِيلِ.", "حَيْثُ, an adverb built on ḍamma in the seat of nasb, annexed to the clause after it; here it gives the reason: «in that, since».", "«Haysü» — damme üzere mebnî zarf, mahallen mansûb, sonraki cümleye muzâf; burada sebep bildirir: «…-dığı için».", ["maful-fih", "al-mabni-wal-mudmar"], pos="noun")
MIH = (" — وَالْجُمْلَةُ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ", "; the clause is annexed to the adverb, in the seat of jarr", "; cümle zarfın muzâfun ileyhi, mahallen mecrûr")
RELNOUN = lambda full, of, seat, ref, p=None: PART(full, "alladhi", "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ " + seat[0] + " نَعْتٌ لِـ«" + of[0] + "».", "«that, which», a relative noun, built, in the seat of " + seat[1] + " as an adjective of «" + of[1] + "».", "«ki o»: ism-i mevsûl, mebnî, «" + of[2] + "»nin sıfatı olarak " + seat[2] + ".", ["ism-mawsul", "naat-sifa"], p=p, pos="pron")
SEAT_JARR = ("جَرٍّ", "jarr", "mahallen mecrûr"); SEAT_RAF = ("رَفْعٍ", "raf'", "mahallen merfû"); SEAT_NASB = ("نَصْبٍ", "nasb", "mahallen mansûb")
JWLU = (" — وَالْجُمْلَةُ جَوَابُ «لَوْ» لَا مَحَلَّ لَهَا، وَجَاءَ مُضَارِعًا بِلَا لَامٍ", "; the clause is the answer of «law»: here a present verb, without the lām", "; cümle «lev»in cevabıdır; burada lâmsız muzâri gelmiştir")
KHKN = (" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ خَبَرُ «كَانَ»", "; the clause is the khabar of kāna, in the seat of nasb", "; cümle «kâne»nin haberi, mahallen mansûb")
def YUQALU(pre=(), nb=("الْجُمْلَةِ بَعْدَهُ", "the words after it", "sonraki cümle"), p=None):
    """«يُقَالُ:» — the words quoted stand where the deputy doer stands"""
    return VERB(_wf3(pre) + "يُقَالُ", "qala", "pu", g=["hollow-verbs", "naib-al-fail"], pre=pre, doer_after=True, note=("، وَنَائِبُ الْفَاعِلِ مَا بَعْدَهُ مِنَ الْقَوْلِ", "; the words said after it are its deputy doer", "; nâib-i fâili sonraki sözdür"), p=p)
NBQ = (" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ نَائِبُ فَاعِلِ «يُقَالُ»", "; the clause is the deputy doer of «is said», in the seat of raf'", "; cümle «yukālü»nün nâib-i fâili, mahallen merfû")
MU = ("الْمُصَنِّفِ — أَيْ: قَالَ فِي الْمُخْتَارِ", "the author, in al-Mukhtār", "müellif, el-Muhtâr'da")

# ---- stage four: al-Mukhtār, the matn itself ------------------------------------------------------------------------------------
# The author's signs — a letter in brackets that names who differs — and the bare heading «فَصْلٌ» are not words of the sentence: the span
# guard (and the smoke check) compare the text without them; each package's about note names every sign and the imam it stands for.
import imports371_common as _ic
_ic.EDITOR_REFS.update({k: r"\((?:سم ف|سم|ف|م|س|ز)\)|(?m:^فَصْلٌ$)" for k in SLUGS376 if k.startswith("fiqh-mukhtar-al-") and k not in ("fiqh-mukhtar-al-sulh", "fiqh-mukhtar-al-waqf")})
BOOKS["mukhtar"] = ("«الْمُخْتَارُ لِلْفَتْوَى» لِعَبْدِ اللَّهِ بْنِ مَحْمُودٍ الْمَوْصِلِيِّ (ت ٦٨٣ هـ)، وَهُوَ الْمَتْنُ الْمَطْبُوعُ فِي أَعْلَى صَفَحَاتِ شَرْحِهِ «الِاخْتِيَارُ لِتَعْلِيلِ الْمُخْتَارِ»، مَطْبَعَةُ الْحَلَبِيِّ، الْقَاهِرَةُ، ١٣٥٦ هـ / ١٩٣٧ م (الشَّامِلَةُ ١٠٦٦)",
    "al-Mawṣilī's «al-Mukhtār lil-fatwā» (ʿAbd Allāh b. Maḥmūd, d. 683 AH / 1284), the matn printed at the head of the pages of his own commentary «al-Ikhtiyār li-taʿlīl al-Mukhtār», Maṭbaʿat al-Ḥalabī, Cairo, 1356 / 1937 (Shamela book 1066; its modern editor's notes and headings are not used)",
    "Mevsılî'nin «el-Muhtâr li'l-fetvâ»sı (Abdullah b. Mahmûd, ö. 683 / 1284), kendi şerhi «el-İhtiyâr li-ta'lîli'l-Muhtâr»ın sayfa başlarında basılan metin; Matbaatü'l-Halebî, Kahire, 1356 / 1937 (Şâmile kitap 1066; bugünkü nâşirin notları ve başlıkları alınmamıştır)")
RANK["mukhtar"] = ("وَ«الْمُخْتَارُ» مِنَ الْمُتُونِ الْأَرْبَعَةِ الْمُعْتَمَدَةِ عِنْدَ الْمُتَأَخِّرِينَ مِنَ الْحَنَفِيَّةِ، اخْتَارَ فِيهِ مُؤَلِّفُهُ قَوْلَ أَبِي حَنِيفَةَ؛ وَالْفَتْوَى تُطْلَبُ مِنْ عَالِمٍ. ",
    "RANK: al-Mukhtār is one of the «four matns» the later Ḥanafīs rely on; its author chose Abū Ḥanīfa's view in it (his own words, 1:6). A fatwa is asked from a scholar. ",
    "MERTEBESİ: el-Muhtâr, sonraki Hanefîlerin dayandığı «dört metin»den biridir; müellifi onda Ebû Hanîfe'nin görüşünü seçmiştir (kendi sözü, 1:6). Fetva bir âlimden istenir. ")
SIGNS = ("وَفِي الْمَتْنِ حُرُوفٌ بَيْنَ قَوْسَيْنِ هِيَ رُمُوزُ الْمُؤَلِّفِ لِمَنْ خَالَفَ (١: ٦): (ف) الشَّافِعِيُّ، (س) أَبُو يُوسُفَ، (م) مُحَمَّدٌ، (سم) هُمَا، (ز) زُفَرُ؛ أُخْرِجَتْ مِنَ الْجُمْلَةِ وَبُيِّنَتْ هُنَا. ",
         "THE AUTHOR'S SIGNS: in the matn a letter in brackets names who differs (his key, 1:6): (ف) al-Shāfiʿī, (س) Abū Yūsuf, (م) Muḥammad, (سم) the two, (ز) Zufar. They are taken out of the sentence and told here. ",
         "MÜELLİFİN RUMUZLARI: metinde parantez içindeki harf farklı düşüneni gösterir (anahtarı 1:6): (ف) Şâfiî, (س) Ebû Yûsuf, (م) Muhammed, (سم) ikisi, (ز) Züfer. Cümleden çıkarılmış ve burada açıklanmıştır. ")
def extra4(diff, hadith=None, stop=None, slips=None):
    """the extra of a matn package: rank, signs, the differences, the ḥadīths' places, where the passage stops and why, the print's slips of vowelling"""
    a = extra3("mukhtar", hadith, diff); z = ("", "", "")
    L = [("مَوْضِعُ الْوَقْفِ: ", "WHERE THE PASSAGE STOPS: ", "PASAJIN BİTTİĞİ YER: "), ("سَبْقُ الضَّبْطِ فِي الْمَطْبُوعِ: ", "SLIPS OF VOWELLING IN THE PRINT: ", "BASKIDAKİ HAREKE SEHİVLERİ: ")]
    return tuple(a[i] + SIGNS[i] + (L[0][i] + (stop or z)[i] + ". " if stop else "") + (L[1][i] + (slips or z)[i] + ". " if slips else "") for i in range(3))
def ILLA_E(note=("", "", "")): return PART("إِلَّا", "illa", "أَدَاةُ اسْتِثْنَاءٍ مَبْنِيَّةٌ عَلَى السُّكُونِ" + note[0] + ".", "إِلَّا «except», the particle of exception" + note[1] + ".", "«İllâ» — «hariç»: istisnâ edatı" + note[2] + ".", ["istithna"])
def IDHA_T(): return PART("إِذَا", "idha", "ظَرْفُ زَمَانٍ مُجَرَّدٌ مِنْ مَعْنَى الشَّرْطِ، مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ عَلَى الِاسْتِثْنَاءِ، مُضَافٌ إِلَى الْجُمْلَةِ بَعْدَهُ.", "إِذَا «when», here an adverb of time without a condition: built, in the seat of nasb as what is excepted, annexed to the clause after it.", "«İzâ» — burada şart anlamı taşımayan zaman zarfı: mebnî, istisnâ üzere mahallen mansûb; sonraki cümleye muzâf.", ["maful-fih", "istithna"])
def HATTA_M(): return PART("حَتَّى", "hatta", "حَرْفُ غَايَةٍ وَابْتِدَاءٍ مَبْنِيٌّ عَلَى السُّكُونِ، وَمَا بَعْدَهُ جُمْلَةٌ مُسْتَأْنَفَةٌ لَا مَحَلَّ لَهَا.", "حَتَّى «until», here before a past verb: it marks the limit and opens a new clause, which has no seat.", "«Hattâ» — burada mâzî fiilden önce: gâyet ve ibtidâ harfi; sonrası isti'nâf cümlesidir, mahalli yoktur.", ["huruf-jarr"], pos="part")
def LIALLA(hang):
    """«لِئَلَّا»: the lām of purpose, the maṣdar-making أَنْ and the lā that denies, in one word"""
    return tok("لِئَلَّا", "li", "prep", ["lam-taleel", "an-masdariyya", "la-nafiya"], "اللَّامُ حَرْفُ جَرٍّ لِلتَّعْلِيلِ، وَ«أَنْ» حَرْفٌ مَصْدَرِيٌّ وَنَصْبٍ أُدْغِمَتْ نُونُهُ فِي لَامِ «لَا»، وَ«لَا» نَافِيَةٌ — وَالْمَصْدَرُ الْمُؤَوَّلُ مَجْرُورٌ بِاللَّامِ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ " + hang[0] + ".",
        "«so that … not»: the lam of purpose, a jarr letter, the maṣdar-making أَنْ, its nūn merged into the lām of لَا, and لَا that denies; the maṣdar they make is in jarr after the lam, hanging on " + hang[1] + ".", "«… -mesin diye»: ta'lîl lâmı cer harfidir, masdar ve nasb harfi «en»in nûnu «lâ»nın lâmına idgâm edilmiştir, «lâ» nefy içindir; te'vîlî masdar lâm ile mecrûr, câr-mecrûr " + hang[2] + " müteallik.",
        segments=[seg("لِ", "li", "prep"), seg("ئَلْ", "an-masdariyya", "part"), seg("لَا", "la-nafiya", "part")])
def KHMN(ar, en, tr): return HM("خَبَرِ «" + ar + "»", "khabar of «" + en + "»", "«" + tr + "»nin haberine")
_K7 = "بَابُ الِانْفِعَالِ: اِنْفَعَلَ يَنْفَعِلُ", "اِنْفَعَلَ يَنْفَعِلُ", "َ"
NEW376.update({
 "tarwiha": NN("تَرْوِيحَة", "ر و ح", "a tarwīḥa: four rakʿas of the tarāwīḥ prayer, then a rest (pl. تَرْوِيحَات / تَرَاوِيح)", "tervîha: terâvihin dört rek'atı ve ardından dinlenme (ç. تَرْوِيحَات / تَرَاوِيح)", 4),
 "taslima": NN("تَسْلِيمَة", "س ل م", "one closing salām of a prayer (noun of one time)", "bir selâm: namazı bitiren tek selâm verme (masdar-ı merre)", 4),
 "kusuf": NN("كُسُوف", "ك س ف", "an eclipse, of the sun", "güneş tutulması", 4),
 "khusuf": NN("خُسُوف", "خ س ف", "an eclipse, of the moon", "ay tutulması", 4),
 "furada": NN("فُرَادَى", "ف ر د", "singly, one by one, each alone", "tek tek, ayrı ayrı", 4),
 "nafl": NN("نَفْل", "ن ف ل", "a deed over and above what is due (fiqh)", "nâfile: farz ve vâcipten fazlası (fıkıh)", 3),
 "tashriq": NN("تَشْرِيق", "ش ر ق", "(أَيَّامُ التَّشْرِيقِ) the three days after the Feast of Sacrifice, when the meat was dried in the sun", "(أَيَّامُ التَّشْرِيقِ) kurban bayramının ilk gününden sonraki üç gün; et güneşte kurutulurdu", 4),
 "indafaa": NV("اِنْدَفَعَ", "د ف ع", 7, "to be driven off, to be averted", "defedilmek, savulmak", 4),
 "majur": NN("مَأْجُور", "أ ج ر", "rewarded, for which there is a wage from God", "ecir verilen, sevap kazandıran", 4),
 "sahula-be": NV("سَهُلَ", "س ه ل", 1, "to be easy (عَلَى: for)", "kolay olmak (عَلَى ile)", 3),
 "mubah": NN("مُبَاح", "ب و ح", "free, allowed: no reward and no sin in it (fiqh)", "mübah: yapılmasında sevap da günah da olmayan (fıkıh)", 4),
 "taqawwi": NN("تَقَوٍّ (التَّقَوِّي)", "ق و ي", "gathering strength (maṣdar, Form V)", "kuvvetlenme (V. bab masdarı)", 4),
 "makhmasa": NN("مَخْمَصَة", "خ م ص", "severe hunger, starvation", "şiddetli açlık", 5),
 "tadawi": NN("تَدَاوٍ (التَّدَاوِي)", "د و ي", "taking medicine, seeking a cure (maṣdar, Form VI)", "tedavi olma, ilâç kullanma (VI. bab masdarı)", 4),
 "adhan": NN("أَذَان", "أ ذ ن", "the call to prayer", "ezan", 2),
 "tarji": NN("تَرْجِيع", "ر ج ع", "in the call to prayer: saying the two testimonies low, then again aloud (fiqh)", "terci': ezanda iki şehâdeti önce alçak, sonra yüksek sesle tekrar etmek (fıkıh)", 5),
 "rattala": NV("رَتَّلَ", "ر ت ل", 2, "to recite slowly, giving each word its due", "tane tane, ağır ağır okumak", 4),
 "hadara-recite": NV("حَدَرَ", "ح د ر", 1, "to recite quickly, running the words on", "hızlıca, ardı ardına okumak", 5),
 "talhin": NN("تَلْحِين", "ل ح ن", "singing the words so that they are drawn out of shape", "sözü nağmeyle bozacak kadar uzatarak okuma", 5),
 "hayya-come": NN("حَيَّ", "ح ي ي", "come! (a verb-noun: حَيَّ عَلَى «come to»)", "haydi, gel! (ism-i fiil: حَيَّ عَلَى «…'e gel»)", 3),
 "faita": NN("فَائِتَة", "ف و ت", "a prayer whose time has passed (fiqh)", "fâite: vakti geçmiş namaz (fıkıh)", 4),
 "mukth": NN("مُكْث", "م ك ث", "standing still, staying", "durma, bekleme", 5),
 "ushnan": NN("أُشْنَان", "أ ش ن", "ushnān: a salt plant whose ash was used for washing", "çöven, üşnân: külüyle temizlik yapılan bitki", 6),
 "madd-flood": NN("مَدّ", "م د د", "a flood, the swelling of a river", "sel, taşkın", 5),
 "khall": NN("خَلّ", "خ ل ل", "vinegar", "sirke", 4),
 "zafaran": NN("زَعْفَرَان", "ز ع ف ر", "saffron", "safran", 4),
 "rakid": NN("رَاكِد", "ر ك د", "standing, still (of water)", "durgun (su)", 4),
 "najasa": NN("نَجَاسَة", "ن ج س", "filth that bars from the prayer; being impure (fiqh)", "necâset: namaza engel olan pislik; necis olma (fıkıh)", 3),
 "mai": NN("مَائِيّ", "م و ه", "of water, watery (nisba)", "suya ait, suda olan (ism-i mensûb)", 5),
 "baud": NN("بَعُوض", "ب ع ض", "gnats, mosquitoes (collective)", "sivrisinek (topluluk ismi)", 4),
 "baqq": NN("بَقّ", "ب ق ق", "bugs (collective)", "tahtakurusu, küçük böcek (topluluk ismi)", 6),
 "dabagha": NV("دَبَغَ", "د ب غ", 1, "to tan (a hide)", "(deriyi) tabaklamak", 5),
 "tahura": NV("طَهُرَ", "ط ه ر", 1, "to be clean, to become pure", "temiz olmak, temizlenmek", 3),
 "infasala": NV("اِنْفَصَلَ", "ف ص ل", 7, "to part, to come away (عَنْ: from)", "ayrılmak (عَنْ ile)", 4),
})
V376.update({
 "indafaa": lambda: SG.derived(*_K7, "اِنْدَفَع", "نْدَفِع", "اِنْدَفِع", "اِنْدِفَاع", "مُنْدَفِع", note="لَازِمٌ، مُطَاوِعُ دَفَعَ: دَفَعْتُهُ فَانْدَفَعَ."),
 "infasala": lambda: SG.derived(*_K7, "اِنْفَصَل", "نْفَصِل", "اِنْفَصِل", "اِنْفِصَال", "مُنْفَصِل", note="لَازِمٌ، مُطَاوِعُ فَصَلَ: فَصَلْتُهُ فَانْفَصَلَ."),
 "sahula-be": lambda: LIKE("kabura", [("ك", "س"), ("ب", "ه"), ("ر", "ل")], masdar="سُهُولَة", ismFail="سَهْل", ismMaful=None, majhulMazi=None, majhulMudari=None, note="لَازِمٌ: سَهُلَ عَلَيْهِ الْأَمْرُ. وَالصِّفَةُ مِنْهُ: سَهْلٌ."),
 "tahura": lambda: LIKE("kabura", [("ك", "ط"), ("ب", "ه")], masdar="طَهَارَة", ismFail="طَاهِر", ismMaful=None, majhulMazi=None, majhulMudari=None, note="لَازِمٌ: طَهُرَ الثَّوْبُ. وَالْوَصْفُ مِنْهُ: طَاهِرٌ."),
 "rattala": lambda: LIKE("arrafa", [("ر", "ت"), ("ع", "ر"), ("ف", "ل")], masdar="تَرْتِيل", ismFail="مُرَتِّل", ismMaful="مُرَتَّل", note="رَتَّلَ الْقُرْآنَ: تَرَسَّلَ فِي قِرَاءَتِهِ."),
 "hadara-recite": lambda: LIKE("nazara", [("ن(?=[َُْ]?ظ)", "ح"), ("ظ", "د")], masdar="حَدْر", ismFail="حَادِر", ismMaful="مَحْدُور", note="حَدَرَ فِي الْقِرَاءَةِ يَحْدُرُ: أَسْرَعَ."),
 "dabagha": lambda: LIKE("manaa", [("م(?=[َُِْ]?ن)", "د"), ("ن(?=[َُِْ]?ع)", "ب"), ("ع", "غ")], masdar="دَبْغ / دِبَاغ", ismFail="دَابِغ", ismMaful="مَدْبُوغ", note="دَبَغَ الْجِلْدَ يَدْبَغُهُ، وَيَدْبُغُهُ أَيْضًا."),
})
VK["pujalif"] = ("فِعْلٌ مُضَارِعٌ مَبْنِيٌّ لِلْمَجْهُولِ مَجْزُومٌ بِـ«لَمْ» وَعَلَامَةُ جَزْمِهِ حَذْفُ حَرْفِ الْعِلَّةِ", "A present verb in the passive, in jazm after لَمْ, by dropping its weak letter", "Meçhul muzâri, «lem» ile meczûm, illet harfinin düşmesiyle")
NEW376["ada-beyond"] = NV("عَدَا", "ع د و", 1, "to go beyond, to pass over; مَا عَدَاهُ «all but it»", "geçmek, ötesine geçmek; مَا عَدَاهُ «onun dışındakiler»", 5)
V376["ada-beyond"] = lambda: LIKE("ada-run", [], note="عَدَاهُ يَعْدُوهُ: جَاوَزَهُ؛ وَ«مَا عَدَاهُ»: مَا سِوَاهُ.")

# ==== stage five: lost property, the loan for use and the deposit in the matn of al-Mukhtār ===================================================
_K8 = "الْبَابُ الثَّامِنُ: اِفْتَعَلَ يَفْتَعِلُ اِفْتِعَالًا", "اِفْتَعَلَ يَفْتَعِلُ", "َ"
NEW376.update({
 "nawa-stone": NN("نَوًى (النَّوَى)", "ن و ي", "date-stones (collective; one: نَوَاة)", "hurma çekirdeği (topluluk ismi; teki: نَوَاة)", 4),
 "rumman": NN("رُمَّان", "ر م ن", "pomegranates (collective)", "nar (topluluk ismi)", 3),
 "hasad-harvest": NN("حَصَاد", "ح ص د", "the harvest, reaping", "hasat, ekin biçme", 4),
 "hasd": NN("حَصْد", "ح ص د", "reaping (maṣdar)", "biçme (masdar)", 5),
 "dalla-beast": NN("ضَالَّة", "ض ل ل", "a stray beast (fiqh; pl. ضَوَالّ)", "dâlle: yolunu kaybetmiş hayvan (fıkıh; ç. ضَوَالّ)", 5),
 "aara": NV("أَعَارَ", "ع و ر", 4, "to lend (a thing) for use, without a price (fiqh)", "(bir şeyi) karşılıksız kullanmaya vermek, ödünç vermek (fıkıh)", 4),
 "mustajir-hire": NN("مُسْتَأْجِر", "أ ج ر", "one who hires a thing, a tenant (ism fāʿil of اِسْتَأْجَرَ)", "kiracı, kiralayan (اِسْتَأْجَرَ'nin ism-i fâili)", 4),
 "mustamil": NN("مُسْتَعْمِل", "ع م ل", "one who uses a thing (ism fāʿil of اِسْتَعْمَلَ)", "kullanan (اِسْتَعْمَلَ'nin ism-i fâili)", 4),
 "tamayyaza": NV("تَمَيَّزَ", "م ي ز", 5, "to be distinct, to be told apart", "ayrılmak, ayırt edilmek", 4),
 "iqtasama": NV("اِقْتَسَمَ", "ق س م", 8, "to divide (a thing) between them", "(bir şeyi) aralarında bölüşmek", 4),
 "nakala": NV("نَكَلَ", "ن ك ل", 1, "(عَنْ) to draw back from; (عَنِ الْيَمِينِ) to refuse the oath (fiqh)", "(عَنْ) …'den geri durmak; (عَنِ الْيَمِينِ) yeminden kaçınmak (fıkıh)", 6),
 "makil": NN("مَكِيل", "ك ي ل", "what is sold by measure, such as wheat (fiqh)", "mekîl: ölçekle alınıp satılan, buğday gibi (fıkıh)", 5),
 "mawzun": NN("مَوْزُون", "و ز ن", "what is sold by weight, such as silver (fiqh)", "mevzûn: tartıyla alınıp satılan, gümüş gibi (fıkıh)", 5),
})
V376.update({
 "aara": lambda: LIKE("aqama", [("ق", "ع"), ("(?<!تُ)م", "ر")], masdar="إِعَارَة", ismFail="مُعِير", ismMaful="مُعَار", note="مُتَعَدٍّ إِلَى مَفْعُولَيْنِ: أَعَارَهُ الشَّيْءَ."),
 "tamayyaza": lambda: LIKE("tasaddaqa", [("ص", "م"), ("د", "ي"), ("ق", "ز")], masdar="تَمَيُّز", ismFail="مُتَمَيِّز", note="لَازِمٌ، مُطَاوِعُ مَيَّزَ: مَيَّزْتُهُ فَتَمَيَّزَ."),
 "iqtasama": lambda: SG.derived(*_K8, "اِقْتَسَم", "قْتَسِم", "اِقْتَسِم", "اِقْتِسَام", "مُقْتَسِم", "مُقْتَسَم", "اُقْتُسِمَ", "يُقْتَسَمُ", "مُتَعَدٍّ، وَفِيهِ مَعْنَى الْمُشَارَكَةِ: اِقْتَسَمُوا الْمَالَ."),
 "nakala": lambda: LIKE("nazara", [("ظ", "ك"), ("ر", "ل")], masdar="نُكُول", ismFail="نَاكِل", ismMaful=None, majhulMazi=None, majhulMudari=None, note="لَازِمٌ: نَكَلَ عَنِ الْيَمِينِ يَنْكُلُ، مِنْ بَابِ نَصَرَ، وَفِيهِ لُغَةٌ مِنْ بَابِ عَلِمَ."),
})
NEW376.update({
 "istikhdam-serve": NN("اِسْتِخْدَام", "خ د م", "putting to service, making (someone) serve (maṣdar)", "hizmette kullanma, hizmet ettirme (masdar)", 5),
})
# «إِنْ» after its answer: «تَصَدَّقَ بِهَا إِنْ شَاءَ»
IN_LATE = ("، وَجَوَابُهَا مَحْذُوفٌ دَلَّ عَلَيْهِ مَا قَبْلَهَا", "; its answer is left out, shown by what came before", "; cevabı mahzûftur, öncesi ona delâlet eder")
JWN = (" — وَالْجُمْلَةُ الِاسْمِيَّةُ جَوَابُ «إِذَا» لَا مَحَلَّ لَهَا", "; the nominal clause is the answer of «idhā» and has no seat", "; isim cümlesi «izâ»nın cevabıdır, mahalli yoktur")
def LEAVE(p=None): return MAS("مُبْتَدَأٌ مُؤَخَّرٌ", "is the mubtadaʾ, placed after its khabar", "haberinden sonraya alınmış mübtedâ")
