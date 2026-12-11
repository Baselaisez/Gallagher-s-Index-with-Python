"""stories365_common — the kit of the v365 middle-length stories (v365-S1, tag stories365a; S2 may import it).

Packages `suwar-<slug>`: RECEIVED text from «صور من حياة الصحابة» لعبد الرحمن رأفت الباشا (ت ١٤٠٦ هـ / ١٩٨٦ م), Shamela book 30089; the
cached book is research/sources/suwar-min-hayat-al-sahaba-src.txt (tools/authoring/suwar_src.py, `python3 -I`). The script
tools/authoring/author_<slug>.py is the package's source of truth; it writes the sentences with the Ṭabaqāt DSL (tabaqat_common: NOUN,
VERB, PART, PREPT, PRON_J, H …) and calls `finish()` here, which first runs `guard()`:
  * each sentence's LETTERS are a substring of the book's matn (vowels, punctuation, footnote markers out — the house proof), and
  * the e-text is FULLY VOWELLED, so each token is compared, vowel for vowel, with the word of the matn it stands for: every difference
    must be declared in the package's OURS list (the vowel we add or change, with the reason) — an undeclared difference stops the write,
    a declared one that does not occur stops it too.
Only the author's text is authored: the hashiya (the book's word glosses) and the footnote markers «(١)» are left out.
The owner's statement about the rights is recorded verbatim and dated in all three attributions (PERMISSION_*).
"""
import inspect, pathlib, sys, re, json, unicodedata
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from tabaqat_common import *          # noqa: F401,F403 — the DSL and the house helpers
from tabaqat_common import ROOT, LEVEL_NAME, N
import khasais_common as _kc

_src = inspect.getsource(_kc.finish).replace('"khasais-"', '"suwar-"').replace("Khaṣāʾiṣ reading", "Ṣuwar package")
_ns = dict(_kc.__dict__); exec(compile(_src, __file__ + ":finish", "exec"), _ns); _finish = _ns["finish"]

SRC = ROOT / "research/sources/suwar-min-hayat-al-sahaba-src.txt"
SOURCE_AR = "«صُوَرٌ مِنْ حَيَاةِ الصَّحَابَةِ» لِعَبْدِ الرَّحْمٰنِ رَأْفَت الْبَاشَا (ت ١٤٠٦ هـ / ١٩٨٦ م)، الْمُجَلَّدُ الْأَوَّلُ (الشَّامِلَةُ ٣٠٠٨٩)"
SOURCE_EN = "«Ṣuwar min ḥayāt al-ṣaḥāba» by ʿAbd al-Raḥmān Raʾfat al-Bāshā (d. 1406 AH / 1986), vol. 1 (Shamela book 30089)"
SOURCE_TR = "Abdurrahman Ra'fet el-Bâşâ'nın (ö. 1406/1986) «Suver min hayâti's-sahâbe» adlı eseri, 1. cilt (Şâmile kitap 30089)"
PERMISSION_EN = "PERMISSION — the project owner's statement, in his words (2026-11-30): «Copyright is not problem he has bestowed the rights to the ummah.» "
PERMISSION_TR = ("İZİN — proje sahibinin kendi sözleriyle beyanı (2026-11-30): «Copyright is not problem he has bestowed the rights to the ummah.» "
                 "(Türkçesi: «Telif hakkı sorun değil; o, haklarını ümmete bağışlamıştır.») ")
PERMISSION_AR = "الْإِذْنُ: قَالَ صَاحِبُ الْمَشْرُوعِ (٢٠٢٦-١١-٣٠) بِلَفْظِهِ: «Copyright is not problem he has bestowed the rights to the ummah.» "
REVIEW = "pending-scholarly-review"

# ---- the source and the proof -------------------------------------------------------------------------------------------
_HDR = re.compile(r"=== p\. (\d+) \((\d+):(\d+)\) \[([^\]]*)\] ===")
FOOT = re.compile(r"\s*\([٠-٩]+\)")
def matn_pages():
    """{shamela page: (volume, printed page, heading, matn text)} — NFC, footnote markers «(١)» dropped, the hashiya never read"""
    P, cur, inh = {}, None, False
    for l in unicodedata.normalize("NFC", SRC.read_text(encoding="utf-8")).split("\n"):
        m = _HDR.match(l)
        if m: cur = int(m.group(1)); P[cur] = [m.group(2), m.group(3), m.group(4), []]; inh = False; continue
        if cur is None or not l.strip() or l.startswith("#"): continue
        if l.startswith("--- hashiya"): inh = True; continue
        if not inh: P[cur][3].append(FOOT.sub("", l).strip())
    return {p: (v[0], v[1], v[2], "\n".join(v[3])) for p, v in P.items()}
MARKS = "ًٌٍَُِّْٰ"
def fold(s):
    """letters only (vowels, shadda, dagger alif, tatweel, punctuation, digits and spaces dropped; alif and hamza seats kept apart)"""
    return re.sub("[^ء-ي]", "", re.sub("[ً-ْٰـ]", "", unicodedata.normalize("NFC", s)))
def vow(w):
    """a word's letters and marks only, NFC (the form the vowel proof compares)"""
    return unicodedata.normalize("NFC", re.sub("[^ء-يً-ْٰ]", "", w))
def guard(CHAPS, pages, OURS):
    """the letters proof and the vowel proof (see the module doc); `pages` the Shamela pages the package spans; OURS = {token form: (e-text
    form, why-en)}; returns the list of declared differences found"""
    P = matn_pages()
    text = "\n".join(P[p][3] for p in pages)
    F = fold(text)
    words = [w for w in (vow(x) for x in re.split(r"\s+", text)) if fold(w)]
    WF = [fold(w) for w in words]
    bad, found, at = [], {}, 0
    for S in CHAPS:
        for s in S:
            toks = [t["surface"]["full"] for t in s["tokens"]]
            if fold("".join(toks)) not in F: bad.append((s["id"], "letters not in the matn")); continue
            tf = [fold(x) for x in toks]
            # the sentence's run of words, in order, from where the last one ended
            hit = next((i for i in range(at, len(WF) - len(tf) + 1) if WF[i:i + len(tf)] == tf), None)
            if hit is None: bad.append((s["id"], "words not a run of the matn after the previous sentence")); continue
            at = hit + len(tf)
            for x, w in zip(toks, words[hit:hit + len(tf)]):
                if vow(x) == w: continue
                d = OURS.get(N(x))
                if d and vow(d[0]) == w: found[N(x)] = w; continue
                bad.append((s["id"], "vowels differ from the e-text, undeclared: %s / e-text %s" % (x, w)))
    unused = [k for k in OURS if k not in found]
    assert not bad, bad
    assert not unused, ("declared vowel differences that do not occur", unused)
    return sorted(found.items())

# ---- the manifest -------------------------------------------------------------------------------------------------------
def manifest(SLUG, level, title, subtitle, companion, where, span, ours=(), kept=(), hoca=(), cuts=(), published="2026-11-30"):
    """the RECEIVED-text attribution in three languages: the book, the companion's chapter, the printed and Shamela pages, the span,
    the e-text's own vowels kept and ours declared one by one, what is kept as printed, the cuts at the print's pauses, the points left
    for the hoca, NO correction, the owner's permission — `companion`, `where`, `span` are (en, tr, ar)"""
    def lst(xs, i, sep="; "): return sep.join(x[i] for x in xs)
    o_en = ("OUR VOWELS (the only places where the package differs from the e-text's vowelling): " + lst(ours, 0) + ". ") if ours else "The e-text's vowelling is kept on EVERY word; no vowel is ours. "
    o_tr = ("BİZE AİT HAREKELER (paketin e-metnin harekesinden ayrıldığı yerler yalnız bunlardır): " + lst(ours, 1) + ". ") if ours else "E-metnin harekesi HER kelimede korunmuştur; bize ait hareke yoktur. "
    o_ar = ("وَمَا ضَبَطْنَاهُ نَحْنُ: " + lst(ours, 2, "؛ ") + ". ") if ours else "وَضَبْطُ النَّصِّ الْإِلِكْتُرُونِيِّ مُبْقًى عَلَى كُلِّ كَلِمَةٍ. "
    k_en = ("KEPT AS PRINTED: " + lst(kept, 0) + ". ") if kept else ""
    k_tr = ("BASKIDAKİ GİBİ BIRAKILANLAR: " + lst(kept, 1) + ". ") if kept else ""
    k_ar = ("وَأُبْقِيَ كَمَا طُبِعَ: " + lst(kept, 2, "؛ ") + ". ") if kept else ""
    c_en = ("The print's long sentences are cut at the print's own pauses, no word moved or dropped: " + lst(cuts, 0) + ". ") if cuts else ""
    c_tr = ("Baskının uzun cümleleri baskının kendi duraklarında bölünmüştür; hiçbir kelime yer değiştirmemiş, düşmemiştir: " + lst(cuts, 1) + ". ") if cuts else ""
    h_en = ("LEFT FOR THE SCHOLAR: " + lst(hoca, 0) + ". ") if hoca else ""
    h_tr = ("HOCAYA BIRAKILANLAR: " + lst(hoca, 1) + ". ") if hoca else ""
    h_ar = ("وَتُرِكَ لِلْعَالِمِ الْمُرَاجِعِ " + str(len(hoca)) + " مَوَاضِعَ مَذْكُورَةٌ فِي الْإِنْكِلِيزِيَّةِ وَالتُّرْكِيَّةِ. ") if hoca else ""
    return {
     "id": SLUG, "storyGroup": SLUG, "title": title, "subtitle": subtitle,
     "level": level, "levelName": LEVEL_NAME[level], "version": "0.1.0", "published": published, "access": "free",
     "attribution": {
      "en": ("The RECEIVED text, verbatim — the author's own prose — from " + SOURCE_EN + ", the chapter on " + companion[0] + ", " + where[0] + ": "
             + span[0] + ". The whole e-text is research/sources/suwar-min-hayat-al-sahaba-src.txt (built by tools/authoring/suwar_src.py). ONLY the "
             "author's text is here: the book's footnotes (word glosses) and their markers are left out. VOWELLING: the e-text is fully vowelled and "
             "its vowels are KEPT as given (a check compares every word); " + o_en + "A vowel we could not settle would be left unwritten. "
             + c_en + k_en + "NO correction was made to the text. " + h_en + PERMISSION_EN
             + "The English and Turkish translations and every iʿrāb line are ours; the whole awaits a scholar's review."),
      "tr": ("LAFZIYLA AKTARILAN metin — müellifin kendi nesri: " + SOURCE_TR + ", " + companion[1] + " bölümü, " + where[1] + ": " + span[1]
             + ". Elektronik metnin tamamı research/sources/suwar-min-hayat-al-sahaba-src.txt dosyasındadır (tools/authoring/suwar_src.py ile kuruldu). "
             "Burada YALNIZCA müellifin metni vardır: kitabın dipnotları (kelime açıklamaları) ve işaretleri alınmamıştır. HAREKE: elektronik metin "
             "tam harekelidir ve harekeleri olduğu gibi KORUNMUŞTUR (bir kontrol her kelimeyi karşılaştırır); " + o_tr
             + "Kesinleştiremediğimiz bir hareke yazılmadan bırakılırdı. " + c_tr + k_tr + "Metinde HİÇBİR düzeltme yapılmamıştır. " + h_tr + PERMISSION_TR
             + "İngilizce ve Türkçe tercümeler ile bütün i'râb satırları bize aittir; metnin tamamı bir âlimin incelemesini beklemektedir."),
      "ar": ("نَصٌّ مَنْقُولٌ بِلَفْظِهِ مِنْ " + SOURCE_AR + "، مِنْ فَصْلِ «" + companion[2] + "»، " + where[2] + ": " + span[2] + ". وَلَيْسَ هُنَا "
             "إِلَّا كَلَامُ الْمُؤَلِّفِ، وَتُرِكَتْ حَوَاشِي الْكِتَابِ وَأَرْقَامُهَا. الضَّبْطُ: النَّصُّ الْإِلِكْتُرُونِيُّ مَضْبُوطٌ بِالشَّكْلِ التَّامِّ فَأُبْقِيَ ضَبْطُهُ "
             "كَمَا هُوَ؛ " + o_ar + k_ar + "وَلَمْ يُصَحَّحْ فِي النَّصِّ شَيْءٌ. " + h_ar + PERMISSION_AR
             + "وَالتَّرْجَمَتَانِ الْإِنْكِلِيزِيَّةُ وَالتُّرْكِيَّةُ وَالْإِعْرَابُ مِنْ عَمَلِنَا، وَالنَّصُّ كُلُّهُ يَنْتَظِرُ مُرَاجَعَةَ الْعَالِمِ."),
      "reviewStatus": REVIEW,
     },
    }

def finish(SLUG, TITLES, CHAPS, NEW_GLOSS, MANIFEST, GLOSS_HERE=None, V_NEW=None, pages=(), OURS=None, **kw):
    """guard() first, then the Khaṣāʾiṣ / Ṭabaqāt finish with the sibling prefix `suwar-` (a key a sibling Ṣuwar package coined may be
    reused by its sibling for the same lemma; any other holder of a NEW key stops the write)"""
    found = guard(CHAPS, pages, OURS or {})
    print("vowel proof:", len(found), "declared difference(s)", found)
    return _finish(SLUG, TITLES, CHAPS, NEW_GLOSS, MANIFEST, GLOSS_HERE, V_NEW=V_NEW, **kw)

# ---- small helpers for these stories -----------------------------------------------------------------------------------
def QALA(full="قَالَ", ref=None, p=":", pre=(), kind="m", hid="هُوَ"):
    """قَالَ / فَقَالَ / قَالَتْ … with its hidden doer named; what follows is its maqūl"""
    k = {"m": "m", "mt": "mt", "mw": "mw"}[kind]
    if kind == "mw":
        return VERB(full, "qala", "mw", g=["hollow-verbs"], note=(("، يَعُودُ عَلَى " + ref[0]) if ref and ref[0] else "", (" (" + ref[1] + ")") if ref else "", (" (" + ref[2] + ")") if ref else ""), cl=QALA_W, p=p, pre=pre)
    return VERB(full, "qala", k, g=["hollow-verbs"], hid=("هِيَ" if kind == "mt" else hid), ref=ref, cl=QALA_W, p=p, pre=pre)

DIPT_WHY["tanith-ujma"] = ("لِلْعَلَمِيَّةِ وَالتَّأْنِيثِ مَعَ الْعُجْمَةِ — وَهُوَ ثُلَاثِيٌّ سَاكِنُ الْوَسَطِ، فَالْعُجْمَةُ أَوْجَبَتْ مَنْعَهُ",
                           "a feminine foreign place-name: three letters with a quiet middle, but being foreign it must be barred",
                           "alemiyet ve te'nîs ile ucmet — orta harfi sâkin üç harfli, fakat yabancı olduğu için gayr-i munsarif olması gerekir")
VK.update({
 "pu": ("فِعْلٌ مُضَارِعٌ مَبْنِيٌّ لِلْمَجْهُولِ مَرْفُوعٌ لِتَجَرُّدِهِ مِنَ النَّاصِبِ وَالْجَازِمِ وَعَلَامَةُ رَفْعِهِ الضَّمَّةُ", "A present verb in the passive, in raf' (nothing puts it in nasb or jazm), by the ḍamma", "Meçhul muzâri, nâsıb ve câzimden boş olduğu için merfû, damme ile"),
 "us-hatta": ("فِعْلٌ مُضَارِعٌ مَنْصُوبٌ بِـ«أَنْ» مُضْمَرَةٍ وُجُوبًا بَعْدَ «حَتَّى» وَعَلَامَةُ نَصْبِهِ الْفَتْحَةُ", "A present verb in nasb by an أَنْ that must stay unspoken after حَتَّى, by the fatḥa", "«Hattâ»dan sonra vücûben gizli «en» ile mansûb muzâri, fetha ile"),
 "us-lam": ("فِعْلٌ مُضَارِعٌ مَنْصُوبٌ بِـ«أَنْ» مُضْمَرَةٍ جَوَازًا بَعْدَ لَامِ التَّعْلِيلِ وَعَلَامَةُ نَصْبِهِ الْفَتْحَةُ", "A present verb in nasb by an أَنْ that may stay unspoken after the lām of purpose, by the fatḥa", "Ta'lîl lâmından sonra cevâzen gizli «en» ile mansûb muzâri, fetha ile"),
 "amr-mid": ("فِعْلُ أَمْرٍ مَبْنِيٌّ عَلَى السُّكُونِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ وُجُوبًا تَقْدِيرُهُ: أَنْتَ", "An imperative built on sukūn; its doer is the hidden «you», necessarily", "Sükûn üzere mebnî emir; fâili vücûben gizli «ente»"),
})
def MUNADA(full, lex, en_name, tr_name, p=None, pos="propn"):
    """a called name, single and definite: built on the ḍamma in the seat of nasb"""
    return PART(full, lex, "مُنَادًى مُفْرَدٌ عَلَمٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ نَصْبٍ.",
                "Called (munādā): a single proper name, built on ḍamma in the seat of nasb — «" + en_name + "».",
                "Münâdâ: müfred alem, damme üzere mebnî, mahallen mansûb — «" + tr_name + "».",
                ["al-mabni-ghayr-al-lazim-al-maqtu-an-al-idafa-wal-munada"], p=p, pos=pos)
def NAAM(p=None):
    return PART("نَعَمْ", "naam", "حَرْفُ جَوَابٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا مَحَلَّ لَهُ مِنَ الْإِعْرَابِ.", "نَعَمْ «yes», the particle of answer; it has no seat.", "«Neam» cevap harfi; mahalli yoktur.", [], p=p)
def BAL(p=None):
    return PART("بَلْ", "bal", "حَرْفُ إِضْرَابٍ وَابْتِدَاءٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا مَحَلَّ لَهُ — وَالْجُمْلَةُ بَعْدَهُ مُسْتَأْنَفَةٌ.", "بَلْ «nay, rather», turning from what was said; a fresh clause follows.", "«Bel» idrâb harfi; ardından yeni bir cümle gelir.", [], p=p)
def THUMMA(p=None):
    return PART("ثُمَّ", "thumma", "حَرْفُ عَطْفٍ يُفِيدُ التَّرْتِيبَ مَعَ التَّرَاخِي مَبْنِيٌّ عَلَى الْفَتْحِ.", "ثُمَّ «then», conjoining with order and an interval.", "«Sümme» terâhî ile tertîb bildiren atıf harfi.", ["atf-nasaq"], p=p)
def LA(p=None):
    return PART("لَا", "la-nafiya", "حَرْفُ نَفْيٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا عَمَلَ لَهُ.", "لَا negates; it governs nothing here.", "«Lâ» nefy harfi; burada amel etmez.", ["la-nafiya"], p=p)
def FA_IDHA(full="فَإِذَا", p=None):
    a = ("الْفَاءُ عَاطِفَةٌ، وَإِذَا لِلْمُفَاجَأَةِ حَرْفٌ مَبْنِيٌّ عَلَى السُّكُونِ لَا مَحَلَّ لَهُ (وَهُوَ ظَرْفٌ عِنْدَ قَوْمٍ) — وَلَا تَلِيهَا إِلَّا الْجُمْلَةُ الِاسْمِيَّةُ.")
    return tok(full, "idha", "part", ["al-kinayat-wal-zuruf-al-mabniyya"], a, "The fa conjoins; إِذَا of surprise («and there…») — a particle with no seat (an adverb for some); only a nominal clause follows it.",
               "Fâ atıf; «izâ» mufâcee (ansızınlık) içindir — mahalli olmayan harf (bazılarına göre zarf); ardından yalnız isim cümlesi gelir.", punct=p,
               segments=[seg("فَ", "fa", "conj"), seg("إِذَا", "idha", "part")])
def ISHARA_J(full, lex, hang, p=None, pre=(), fem_kaf=False):
    """ذَلِكَ / ذَلِكِ / هَذَا after a jarr letter: built, in the seat of jarr"""
    k = (" — وَالْكَافُ لِلْخِطَابِ مَكْسُورَةٌ لِخِطَابِ الْمُؤَنَّثِ", " — the kāf of address is kasra-voweled: a woman is addressed", " — hitap kâfı kesreli: bir kadına hitap ediliyor") if fem_kaf else ("", "", "")
    return PART(full, lex, "اسْمُ إِشَارَةٍ مَبْنِيٌّ فِي مَحَلِّ جَرٍّ" + k[0] + "، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ " + hang[0] + ".",
                "A demonstrative, built, in the seat of jarr" + k[1] + "; the phrase hangs on " + hang[1] + ".",
                "İşaret ismi, mebnî, mahallen mecrûr" + k[2] + "; câr-mecrûr " + hang[2] + " müteallik.", ["asma-al-ishara-wa-sighuha"], p=p, pre=pre, pos="pron")

import tabaqat_common as _tq
def PART(full, lex, ar, en, tr, g=(), p=None, pre=(), enc=None, pos="part", s=None, spos=None):
    """the Ṭabaqāt PART, except that a line which itself names its fused وَ / فَ / بِ (it opens «الْوَاوُ …», «الْفَاءُ …», «الْبَاءُ …») is not
    given the prefix's words a second time (the audit of 2026-11-30 caught «الْوَاوُ اسْتِئْنَافِيَّةٌ، وَأَيْنَ الْوَاوُ اسْتِئْنَافِيَّةٌ …»)"""
    if pre and ar.startswith(("الْوَاوُ", "الْفَاءُ", "الْبَاءُ", "اللَّامُ")):
        return X(full, lex, pos, list(g), ar, en, tr, p=p, pre=tuple(k.split("-")[0] for k in pre), enc=enc, s=s, spos=spos)
    return _tq.PART(full, lex, ar, en, tr, g=g, p=p, pre=pre, enc=enc, pos=pos, s=s, spos=spos)
