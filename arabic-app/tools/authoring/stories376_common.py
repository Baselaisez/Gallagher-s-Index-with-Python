"""stories376_common — the kit of v376-STO: short classical stories and proverb tales, each ONE received passage (or two, declared) cut verbatim
from a printed book as al-Maktaba al-Shāmila carries it, and made into a package:

  adhkiya-*  Ibn al-Jawzī (d. 597), «كتاب الأذكياء» (Shamela 6938)                    → the shelf of short tales
  mathal-*   the tale behind a proverb, from al-Maydānī's «مجمع الأمثال» (12929), Abū ʿUbayd's «الأمثال» (135), al-Bakrī's «فصل المقال» (1025)
             → the shelf «أَمْثَالُ الْعَرَبِ»; each says in one line WHEN the proverb is used (SAID; content/rules/amthal_index.json «additions»)

The token DSL is the Ṭabaqāt / import kit's, re-exported unchanged (imports371_common.py). What this kit adds:

  finish()       the house finish with the SIBLING set this wave's slugs; before writing:
                 · the span guard — the package's letters EQUAL the saved span's, word by word, but for the CORRECTIONS the attribution lists;
                 · the vowels — every vowel the e-text prints is kept, except those the author script names (CHANGED), and the manifest says so;
                 · the owner's four spelling rules (2026-12) on every string of the package: no vowel on a connecting alif, no sukūn on a madd
                   letter or on the lām of «ال» before a sun letter, fatḥatān before its alif, NO dagger alif («هَذَا», «لَكِنْ», «اللَّهُ»).
  manifest376()  the three-language attribution of a received passage: book, author, edition, page, span, vowels, corrections, what is kept as
                 printed, what stands around the span, the proverb's occasion of use, the points left for the hoca.

RULES (v333 / v358-T / v371-A, carried): the received text is never retold, joined or silently corrected; a correction needs a named witness; a
vowel we cannot settle is named for the hoca; every package is pending-scholarly-review.
"""
import inspect, json, pathlib, re, sys, unicodedata
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import khasais_common as _kc
from imports371_common import *          # noqa: F401,F403 — the DSL and the house wordings
from imports371_common import _pre_txt, _pf, _lc, HID_NAME, ROOT, fold, _words, _split, span_text, own_letter, difflib, DIA, VK, PRON, PRON_AR

SLUGS376 = tuple(sorted(json.loads((ROOT / "research/stories376.json").read_text(encoding="utf-8"))["slugs"]))
PUBLISHED = "2026-12-23"

_src = inspect.getsource(_kc.finish).replace('p.startswith("khasais-")', "p in SLUGS376").replace("Khaṣāʾiṣ reading", "v376-STO package")
assert _src.count("p in SLUGS376") == 3, "the finish's sibling test moved"
_ns = dict(_kc.__dict__); _ns["SLUGS376"] = SLUGS376
exec(compile(_src, __file__ + ":finish", "exec"), _ns); _hfinish = _ns["finish"]

# ---- the owner's spelling (four rules, December 2026) ---------------------------------------------------------------------
SUN = "تثدذرزسشصضطظلن"
def spell(x):
    """the dagger alif written as the fatḥa it stands on, the Name «اللَّه»; nothing else is touched"""
    if not isinstance(x, str): return x
    x = unicodedata.normalize("NFC", x)
    x = x.replace("َٰ", "َ").replace("ّٰ", "َّ").replace("ٰ", "َ")
    x = re.sub("(?<![ء-ي])((?:[وفبتكأ][َِ])?)(ا?)لله(?=[ًٌٍَُِْ]?)", lambda m: m.group(1) + (m.group(2) + "للَّه" if m.group(2) else "لِلَّه"), x)
    x = x.replace("لِلله", "لِلَّه"); x = re.sub("(?<![ء-ي])((?:[وف]َ)?)لِلهِ(?![ء-ي])", lambda m: m.group(1) + "لِلَّهِ", x)
    return unicodedata.normalize("NFC", x)
def spell_all(o):
    if isinstance(o, str): return spell(o)
    if isinstance(o, list): return [spell_all(v) for v in o]
    if isinstance(o, dict): return {k: (v if k == "bare" else spell_all(v)) for k, v in o.items()}
    return o
def spelling_faults(w):
    """the four rules, checked on one written word"""
    out = []
    if "ٰ" in w: out.append("dagger alif")
    if re.search("ٱ", w): out.append("waṣl sign")
    if re.search("اً", w): out.append("fatḥatān on the alif")
    if re.search("[ُ]وْ|[ِ]يْ|[َ]اْ", w): out.append("sukūn on a madd letter")
    if re.match("(?:[وفبك][َِ])*الْ[" + SUN + "]ّ", w): out.append("sukūn on the lām before a sun letter")
    if re.match("(?:[وفبك][َِ])*ا[َُِ]", w): out.append("vowel on a connecting alif")
    return out

# ---- finish ------------------------------------------------------------------------------------------------------------
def guard(SLUG, CHAPS, CORR=()):
    """letters: the package's = the span's, but for the corrections [(e-text word, our word)], each used exactly as listed"""
    src = _words(span_text(SLUG)); mine = [t["surface"]["full"] for S in CHAPS for s in S for t in s["tokens"]]
    left = list(CORR); fixed = []
    for w in src:
        k = next((c for c in left if DIA.sub("", c[0]) == DIA.sub("", w)), None)
        if k: left.remove(k); w = k[1]
        fixed.append(w)
    assert not left, ("a correction that is not in the text", left)
    a, b = [fold(w) for w in fixed], [fold(w) for w in mine]
    if a != b:
        d = [(op, a[i1:i2], b[j1:j2]) for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=a, b=b, autojunk=False).get_opcodes() if op != "equal"]
        raise AssertionError(("the package's words are not the span's", SLUG, d[:8]))
    return src, fixed, mine
def vowels(fixed, mine):
    """[(printed word, our word)] wherever a vowel the e-text prints is not the one we write (the declared spelling normalisations aside)"""
    ch = []
    for a, b in zip(fixed, mine):
        A, B = _split(a), _split(b)
        if [x[0] for x in A] != [x[0] for x in B]:      # a hamza seat / tāʾ marbūṭa the e-text leaves undotted: letters equal under fold
            if len(A) != len(B): ch.append((a, b)); continue
        for i, ((la, ma), (lb, mb)) in enumerate(zip(A, B)):
            if set(ma) <= set(mb): continue
            nxt = A[i + 1] if i + 1 < len(A) else ("", "")
            if la == "ا" and ma in ("َ", "ً", "َّ") and i and set(ma) <= set(B[i - 1][1]): continue      # the alif's fatḥa / tanwīn belongs to the letter before it
            if la in "وي" and ma == "ْ" and mb == "": continue                                        # no sukūn on a madd letter
            if la == "ا" and i == 0 or (la == "ا" and i == 1 and A[0][0] in "وف"): continue            # a connecting alif carries no vowel
            ch.append((a, b)); break
    return ch

POLISH = {   # the shared kit's wordings, said the way the grammar books say them (this wave's packages only)
 "ar": [("اسْمٌ بِـ(«[^»]*») مَجْرُورٌ بِ(ال[^\\s،—.]*)ِ(?=[\\s،—.]|$)", "اسْمٌ مَجْرُورٌ بِـ\\1 وَعَلَامَةُ جَرِّهِ \\2ُ"), ("(وَعَلَامَةُ جَرِّهِ الْكَسْرَةُ الْمُقَدَّرَة)ِ", "\\1ُ"), ("مَعْطُوفٌ لِـ«", "مَعْطُوفٌ عَلَى «"), ("بَدَلٌ لِـ«", "بَدَلٌ مِنْ «"),
        ("(، )وَل(?=[ء-ي])", "\\1وَال"), ("(، )وَيلَ(?= )", "\\1وَقِيلَ")],
 "en": [("([Cc])onjoined to the word before to «", "\\1onjoined to «"), ("ubstitute \\(badal\\) «", "ubstitute (badal) for «"), ("mphasis \\(tawkīd\\) «", "mphasis (tawkīd) of «")],
}
def polish(CHAPS):
    for S in CHAPS:
        for s in S:
            for t in s["tokens"]:
                for l, rules in POLISH.items():
                    for a, b in rules: t["irab"][l] = re.sub(a, b, t["irab"][l])
def finish(SLUG, TITLES, CHAPS, NEW_GLOSS, MANIFEST, GLOSS_HERE=None, LEMMA_HERE=None, V_NEW=None, CORR=(), CHANGED=()):
    assert SLUG in SLUGS376, ("not in research/stories376.json", SLUG)
    CHAPS[:] = spell_all(CHAPS)
    for sid, i, a, b in own_letter(CHAPS): print("  own letter", sid, i, "«" + a[:40] + "…» →", "«" + b[:40] + "…»")
    polish(CHAPS)
    src, fixed, mine = guard(SLUG, CHAPS, CORR)
    ch = [(a, b) for a, b in vowels(fixed, mine)]
    assert sorted(set(ch)) == sorted(set((unicodedata.normalize("NFC", a), unicodedata.normalize("NFC", b)) for a, b in CHANGED)), ("vowels of the e-text we do not keep — name them in CHANGED", ch)
    bad = [(w, spelling_faults(w)) for w in mine if spelling_faults(w)]
    assert not bad, ("the owner's spelling rules", bad)
    print(SLUG, "— the span guard:", len(src), "words, in order;", len(CORR), "correction(s);", len(ch), "printed vowel(s) not kept")
    return _hfinish(SLUG, spell_all(TITLES), CHAPS, NEW_GLOSS, spell_all(MANIFEST), GLOSS_HERE, LEMMA_HERE, V_NEW)

# ---- the books --------------------------------------------------------------------------------------------------------
BOOK = {
 "hamqa": ("«أَخْبَارُ الْحَمْقَى وَالْمُغَفَّلِينَ» لِأَبِي الْفَرَجِ عَبْدِ الرَّحْمَنِ بْنِ عَلِيِّ ابْنِ الْجَوْزِيِّ (ت ٥٩٧ هـ)، دَارُ الْفِكْرِ اللُّبْنَانِيُّ، ط ١، ١٤١٠ هـ / ١٩٩٠ م (الشَّامِلَةُ ١١٠٦٨)",
           "«Akhbār al-Ḥamqā wa-l-Mughaffalīn» (tales of fools and simpletons) by Abū al-Faraj ʿAbd al-Raḥmān ibn ʿAlī Ibn al-Jawzī (d. 597 AH), Dār al-Fikr al-Lubnānī, 1st ed. 1410 AH / 1990 (Shamela book 11068, «ترقيم الكتاب موافق للمطبوع»); the headings on the page are the editor's and are not taken",
           "Ebü'l-Ferec Abdurrahman b. Ali İbnü'l-Cevzî'nin (ö. 597) «Ahbârü'l-Hamkâ ve'l-Mugaffelîn» (ahmaklar ve dalgınlar) adlı eseri, Dârü'l-Fikri'l-Lübnânî, 1. bs., 1410 / 1990 (Şâmile kitap 11068, «ترقيم الكتاب موافق للمطبوع»); sayfadaki başlıklar nâşirindir, alınmadı"),
 "askari": ("«جَمْهَرَةُ الْأَمْثَالِ» لِأَبِي هِلَالٍ الْحَسَنِ بْنِ عَبْدِ اللَّهِ الْعَسْكَرِيِّ (ت نَحْوَ ٣٩٥ هـ)، دَارُ الْفِكْرِ، بَيْرُوتُ (الشَّامِلَةُ ٦٨٩٧)",
            "«Jamharat al-amthāl» by Abū Hilāl al-Ḥasan ibn ʿAbd Allāh al-ʿAskarī (d. c. 395 AH), Dār al-Fikr, Beirut, 2 vols (Shamela book 6897, which gives the volume but not the printed page)",
            "Ebû Hilâl el-Hasen b. Abdillâh el-Askerî'nin (ö. 395 civarı) «Cemheretü'l-emsâl» adlı eseri, Dârü'l-Fikr, Beyrut, 2 cilt (Şâmile kitap 6897; cildi verir, basılı sayfayı vermez)"),
 "adhkiya": ("«كِتَابُ الْأَذْكِيَاءِ» لِأَبِي الْفَرَجِ عَبْدِ الرَّحْمَنِ بْنِ عَلِيِّ ابْنِ الْجَوْزِيِّ (ت ٥٩٧ هـ)، مَكْتَبَةُ الْغَزَالِيِّ (الشَّامِلَةُ ٦٩٣٨)",
             "«Kitāb al-Adhkiyāʾ» (the quick-witted) by Abū al-Faraj ʿAbd al-Raḥmān ibn ʿAlī Ibn al-Jawzī (d. 597 AH), Maktabat al-Ghazālī, 245 pp. (Shamela book 6938, «ترقيم الكتاب موافق للمطبوع»)",
             "Ebü'l-Ferec Abdurrahman b. Ali İbnü'l-Cevzî'nin (ö. 597) «Kitâbü'l-Ezkiyâ» (zekiler) adlı eseri, Mektebetü'l-Gazâlî, 245 s. (Şâmile kitap 6938, «ترقيم الكتاب موافق للمطبوع»)"),
 "maydani": ("«مَجْمَعُ الْأَمْثَالِ» لِأَبِي الْفَضْلِ أَحْمَدَ بْنِ مُحَمَّدٍ الْمَيْدَانِيِّ (ت ٥١٨ هـ)، بِتَحْقِيقِ مُحَمَّدٍ مُحْيِي الدِّينِ عَبْدِ الْحَمِيدِ، دَارُ الْمَعْرِفَةِ، بَيْرُوتُ (الشَّامِلَةُ ١٢٩٢٩)",
             "«Majmaʿ al-amthāl» by Abū al-Faḍl Aḥmad ibn Muḥammad al-Maydānī (d. 518 AH), ed. Muḥammad Muḥyī al-Dīn ʿAbd al-Ḥamīd, Dār al-Maʿrifa, Beirut, 2 vols (Shamela book 12929, «ترقيم الكتاب موافق للمطبوع»)",
             "Ebü'l-Fazl Ahmed b. Muhammed el-Meydânî'nin (ö. 518) «Mecmau'l-emsâl» adlı eseri (thk. Muhammed Muhyiddin Abdülhamîd, Dârü'l-Ma'rife, Beyrut, 2 cilt; Şâmile kitap 12929, «ترقيم الكتاب موافق للمطبوع»)"),
 "abuubayd": ("«كِتَابُ الْأَمْثَالِ» لِأَبِي عُبَيْدٍ الْقَاسِمِ بْنِ سَلَّامٍ (ت ٢٢٤ هـ)، بِتَحْقِيقِ عَبْدِ الْمَجِيدِ قَطَامِشَ، دَارُ الْمَأْمُونِ لِلتُّرَاثِ، ط ١، ١٤٠٠ هـ / ١٩٨٠ م (الشَّامِلَةُ ١٣٥)",
              "«Kitāb al-Amthāl» by Abū ʿUbayd al-Qāsim ibn Sallām (d. 224 AH), ed. ʿAbd al-Majīd Qaṭāmish, Dār al-Maʾmūn li-l-Turāth, 1st ed. 1400 AH / 1980 (Shamela book 135, «ترقيم الكتاب موافق للمطبوع»)",
              "Ebû Ubeyd el-Kāsım b. Sellâm'ın (ö. 224) «Kitâbü'l-Emsâl» adlı eseri (thk. Abdülmecîd Katâmiş, Dârü'l-Me'mûn li't-Türâs, 1. bs., 1400 / 1980; Şâmile kitap 135, «ترقيم الكتاب موافق للمطبوع»)"),
 "bakri": ("«فَصْلُ الْمَقَالِ فِي شَرْحِ كِتَابِ الْأَمْثَالِ» لِأَبِي عُبَيْدٍ الْبَكْرِيِّ (ت ٤٨٧ هـ)، بِتَحْقِيقِ إِحْسَانَ عَبَّاسٍ، مُؤَسَّسَةُ الرِّسَالَةِ، بَيْرُوتُ، ط ١، ١٩٧١ م (الشَّامِلَةُ ١٠٢٥)",
           "«Faṣl al-maqāl fī sharḥ Kitāb al-amthāl» by Abū ʿUbayd al-Bakrī (d. 487 AH), his commentary on Abū ʿUbayd al-Qāsim ibn Sallām's Book of Proverbs, ed. Iḥsān ʿAbbās, Muʾassasat al-Risāla, Beirut, 1st ed. 1971 (Shamela book 1025)",
           "Ebû Ubeyd el-Bekrî'nin (ö. 487) «Faslü'l-makāl fî şerhi Kitâbi'l-Emsâl» adlı eseri (Ebû Ubeyd el-Kāsım b. Sellâm'ın emsâl kitabının şerhi; thk. İhsan Abbas, Müessesetü'r-Risâle, Beyrut, 1. bs., 1971; Şâmile kitap 1025)"),
}
VOW = {
 "none": ("الضَّبْطُ: النَّصُّ الْإِلِكْتُرُونِيُّ خَالٍ مِنَ الشَّكْلِ، فَكُلُّ حَرَكَةٍ هُنَا مِنْ ضَبْطِنَا نَحْنُ، وَكَذَلِكَ تَقْطِيعُ الْجُمَلِ. ",
          "VOWELLING: the e-text is unvowelled (but for a tanwīn here and there, kept), so EVERY vowel in this package is ours (editorial), as is the division into sentences. ",
          "HAREKE: elektronik metin harekesizdir (yer yer bir tenvin dışında; o korunmuştur); bu paketteki HER hareke bize aittir (editoryal), cümlelere bölme de öyle. "),
 "part": ("الضَّبْطُ: النَّصُّ الْإِلِكْتُرُونِيُّ مَضْبُوطٌ فِي مَوَاضِعَ دُونَ مَوَاضِعَ، فَأُبْقِيَ مَا ضُبِطَ فِيهِ إِلَّا مَا ذُكِرَ، وَمَا سِوَاهُ فَمِنْ ضَبْطِنَا نَحْنُ، وَكَذَلِكَ تَقْطِيعُ الْجُمَلِ. ",
          "VOWELLING: the e-text is vowelled only in part (most letters are bare). The vowels it prints are kept, set in the app's spelling; EVERY OTHER vowel is ours (editorial), as is the division into sentences. ",
          "HAREKE: elektronik metin yalnızca kısmen harekelidir (harflerin çoğu harekesizdir). Bastığı harekeler, uygulamanın imlâsıyla korunmuştur; DİĞER BÜTÜN harekeler bize aittir (editoryal), cümlelere bölme de öyle. "),
}
PUNCT = {"adhkiya": (" The e-text has no punctuation at all: every mark here is ours. ", " Elektronik metinde hiç noktalama yoktur: buradaki her işaret bizimdir. ", " وَلَيْسَ فِي النَّصِّ الْإِلِكْتُرُونِيِّ تَرْقِيمٌ، فَعَلَامَاتُهُ هُنَا مِنَّا. ")}
def manifest376(SLUG, level, title, subtitle, book, where, span, vow="part", corrections=(), witness=("", "", ""), changed=(), kept=(), hoca=(),
                left=("", "", ""), said=None, extra=("", "", "")):
    """where / span / left / witness / extra are (ar, en, tr); `said` = (en, tr): the occasion of the proverb; hoca = [(en, tr)]; kept = [(ar, en, tr)]"""
    b, v = BOOK[book], VOW[vow]; pn = PUNCT.get(book, ("", "", ""))
    if corrections:
        l1 = "؛ ".join(f"«{a}» ← «{c}»" for a, c in corrections); l2 = "; ".join(f"«{a}» → «{c}»" for a, c in corrections)
        cor = (f"التَّصْحِيحُ: صُحِّحَ مِنْ أَخْطَاءِ النَّصِّ الْإِلِكْتُرُونِيِّ مَا يَلِي عَلَى شَاهِدٍ هُوَ {witness[0]}، وَلَمْ يُصَحَّحْ شَيْءٌ غَيْرُهُ: {l1}. ",
               f"CORRECTIONS (e-text → now), each made against a named witness and nothing else — {witness[1]}: {l2}. ",
               f"DÜZELTMELER (elektronik metin → şimdi); her biri yalnızca adı geçen bir şâhide dayanır — {witness[2]}: {l2}. ")
    else: cor = ("وَلَمْ يُصَحَّحْ فِي النَّصِّ شَيْءٌ. ", "NO correction was made to the text. ", "Metinde HİÇBİR düzeltme yapılmamıştır. ")
    chg = ("", "", "")
    if changed:
        l2 = "; ".join(f"«{a}» → «{c}»" for a, c in changed)
        chg = ("وَخُولِفَ ضَبْطُ النَّصِّ الْإِلِكْتُرُونِيِّ فِي: " + l2.replace(";", "؛") + ". ", "The e-text's vowel is NOT kept in: " + l2 + ". ", "Elektronik metnin harekesi şuralarda KORUNMADI: " + l2 + ". ")
    kp = tuple((h + "؛ ".join(k[i] for k in kept) + ". ") if kept else "" for i, h in enumerate(("وَأُبْقِيَ كَمَا طُبِعَ: ", "KEPT AS PRINTED: ", "BASKIDAKİ GİBİ BIRAKILANLAR: ")))
    lf = tuple((h + left[i] + ". ") if left[i] else "" for i, h in enumerate(("وَمَا تُرِكَ: ", "AROUND THE SPAN (not taken): ", "PARÇANIN ÇEVRESİ (alınmadı): ")))
    sd = (("", " WHEN IT IS SAID: " + said[0] + " ", " NE ZAMAN SÖYLENİR: " + said[1] + " ") if said else ("", "", ""))
    hz = ("", "", "")
    if hoca: hz = ("وَتُرِكَ لِلْعَالِمِ الْمُرَاجِعِ مَا هُوَ مَذْكُورٌ فِي الْإِنْكِلِيزِيَّةِ وَالتُّرْكِيَّةِ. ",
                   "LEFT FOR THE SCHOLAR: " + "; ".join(h[0] for h in hoca) + ". ", "HOCAYA BIRAKILANLAR: " + "; ".join(h[1] for h in hoca) + ". ")
    sq = lambda s: re.sub(" {2,}", " ", s)
    return {
     "id": SLUG, "storyGroup": SLUG, "title": title, "subtitle": subtitle, "level": level, "levelName": LEVEL_NAME[level], "version": "0.1.0",
     "published": PUBLISHED, "access": "free",
     "attribution": {
      "ar": sq("نَصٌّ مَنْقُولٌ بِلَفْظِهِ مِنْ " + b[0] + "، " + where[0] + ": " + span[0] + ". " + v[0] + pn[2] + chg[0] + cor[0] + kp[0] + lf[0] + extra[0] + hz[0]
               + "وَالتَّرْجَمَتَانِ الْإِنْكِلِيزِيَّةُ وَالتُّرْكِيَّةُ وَالْإِعْرَابُ مِنْ عَمَلِنَا، وَالنَّصُّ كُلُّهُ يَنْتَظِرُ مُرَاجَعَةَ الْعَالِمِ."),
      "en": sq("The RECEIVED text, verbatim, from " + b[1] + ", " + where[1] + ": " + span[1] + ". The exact passage, with its Shamela page, is in research/sources/" + SLUG + "-src.txt. "
               + v[1] + pn[0] + chg[1] + cor[1] + kp[1] + lf[1] + sd[1] + extra[1] + hz[1] + "The English and Turkish translations and every iʿrāb line are ours; the whole awaits a scholar's review."),
      "tr": sq("LAFZIYLA AKTARILAN metin: " + b[2] + ", " + where[2] + ": " + span[2] + ". Pasajın aynısı, Şâmile sayfasıyla, research/sources/" + SLUG + "-src.txt dosyasındadır. "
               + v[2] + pn[1] + chg[2] + cor[2] + kp[2] + lf[2] + sd[2] + extra[2] + hz[2] + "İngilizce ve Türkçe tercümeler ile bütün i'râb satırları bize aittir; metnin tamamı bir âlimin incelemesini beklemektedir."),
      "reviewStatus": REVIEW,
     },
    }

# ---- verb shapes the import kit lacks -----------------------------------------------------------------------------------
VK.update({
 "amry": ("فِعْلُ أَمْرٍ مَبْنِيٌّ عَلَى حَذْفِ النُّونِ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ فَاعِلٌ",
          "An imperative built on dropping the nūn; the ya of the addressed woman («you», fem.) is its doer", "Nûnun hazfi üzere mebnî emir; muhâtaba yâsı (sen, dişil) fâildir"),
 "amrA": ("فِعْلُ أَمْرٍ مَبْنِيٌّ عَلَى حَذْفِ النُّونِ، وَأَلِفُ الِاثْنَيْنِ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ فَاعِلٌ",
          "An imperative built on dropping the nūn; the alif of the two is its doer", "Nûnun hazfi üzere mebnî emir; tesniye elifi fâildir"),
 "unhy": ("فِعْلٌ مُضَارِعٌ مَجْزُومٌ بِـ«لَا» النَّاهِيَةِ وَعَلَامَةُ جَزْمِهِ حَذْفُ النُّونِ لِأَنَّهُ مِنَ الْأَفْعَالِ الْخَمْسَةِ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ فَاعِلٌ",
          "A present verb in jazm after the لَا that forbids, by the dropped nūn (one of the five verbs); the ya («you», fem.) is its doer",
          "Nehiy «lâ»sı ile meczûm muzâri, cezmi nûnun hazfiyle (ef'âl-i hamse); muhâtaba yâsı fâildir"),
 "mti": ("فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى السُّكُونِ لِاتِّصَالِهِ بِتَاءِ الْفَاعِلِ، وَالتَّاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الْكَسْرِ فِي مَحَلِّ رَفْعٍ فَاعِلٌ",
         "A past verb built on sukūn because the doer's ta is attached; the ta («you», fem.) is its doer, in the seat of raf'",
         "Fâil tâsı bitiştiği için sükûn üzere mebnî mâzî; tâ (sen, dişil) fâildir, mahallen merfû"),
 "mtuma": ("فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى السُّكُونِ لِاتِّصَالِهِ بِضَمِيرِ الرَّفْعِ الْمُتَحَرِّكِ، وَتُمَا ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ فَاعِلٌ",
           "A past verb built on sukūn because a moving raf' pronoun is attached; تُمَا («you two») is its doer, in the seat of raf'",
           "Harekeli ref zamiri bitiştiği için sükûn üzere mebnî mâzî; «tümâ» (ikiniz) fâildir, mahallen merfû"),
 "u5A": ("فِعْلٌ مُضَارِعٌ مَرْفُوعٌ وَعَلَامَةُ رَفْعِهِ ثُبُوتُ النُّونِ لِأَنَّهُ مِنَ الْأَفْعَالِ الْخَمْسَةِ، وَأَلِفُ الِاثْنَيْنِ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ فَاعِلٌ",
         "A present verb in raf' by the nūn that stays (one of the five verbs); the alif of the two is its doer, in the seat of raf'",
         "Nûnun sübûtuyla merfû muzâri (ef'âl-i hamse); tesniye elifi fâildir, mahallen merfû"),
 "uslam": ("فِعْلٌ مُضَارِعٌ مَنْصُوبٌ بِـ«أَنْ» مُضْمَرَةً بَعْدَ لَامِ التَّعْلِيلِ وَعَلَامَةُ نَصْبِهِ الْفَتْحَةُ", "a present verb in nasb by a hidden أَنْ after the lam of purpose, by the fatḥa",
           "ta'lîl lâmından sonra gizli «en» ile mansûb muzâri, fetha ile"),
 "ushatta": ("فِعْلٌ مُضَارِعٌ مَنْصُوبٌ بِـ«أَنْ» مُضْمَرَةً بَعْدَ «حَتَّى» وَعَلَامَةُ نَصْبِهِ الْفَتْحَةُ", "A present verb in nasb by a hidden أَنْ after حَتَّى, by the fatḥa",
             "«Hattâ»dan sonra gizli «en» ile mansûb muzâri, fetha ile"),
 "usfa": ("فِعْلٌ مُضَارِعٌ مَنْصُوبٌ بِـ«أَنْ» مُضْمَرَةً بَعْدَ فَاءِ السَّبَبِيَّةِ الْمَسْبُوقَةِ بِالنَّفْيِ وَعَلَامَةُ نَصْبِهِ الْفَتْحَةُ", "a present verb in nasb by a hidden أَنْ after the fa of consequence, which follows a negation; by the fatḥa",
          "nefiyden sonra gelen sebebiyye fâsının ardından gizli «en» ile mansûb muzâri, fetha ile"),
})
PRE_TXT["fa-sab"] = ("الْفَاءُ فَاءُ السَّبَبِيَّةِ، وَ", "The fa of consequence; ", "Sebebiyye fâsı; ")
PRE_TXT["fa-jaw"] = ("الْفَاءُ رَابِطَةٌ لِجَوَابِ الشَّرْطِ، وَ", "The fa ties the answer to the condition; ", "Fâ şartın cevabını bağlar; ")
PRE_TXT["fa-fas"] = ("الْفَاءُ الْفَصِيحَةُ، وَ", "The fa that shows a condition left unsaid; ", "Fâ-i fasîha (söylenmemiş şartı gösterir); ")
SHART_JAZM = (" — وَالْجُمْلَةُ فِي مَحَلِّ جَزْمٍ فِعْلُ الشَّرْطِ", "; it is the verb of the condition, in the seat of jazm", "; şart fiili olarak mahallen meczûm")
JAWAB_SHART = (" — وَالْجُمْلَةُ جَوَابُ الشَّرْطِ", "; the clause answers the condition", "; cümle şartın cevabıdır")
IDHA_SHART = (" — وَالْجُمْلَةُ فِي مَحَلِّ جَرٍّ بِإِضَافَةِ إِذَا إِلَيْهَا", "; the clause is in the seat of jarr, annexed to إِذَا", "; cümle izâ'ya muzâfun ileyh olarak mahallen mecrûr")
JAWAB_IDHA = (" — وَالْجُمْلَةُ جَوَابُ إِذَا لَا مَحَلَّ لَهَا مِنَ الْإِعْرَابِ", "; the clause is the answer of إِذَا and has no seat of its own", "; cümle izâ'nın cevabıdır, i'râbdan mahalli yoktur")
KH_ANNA = (" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ أَنَّ", "; the clause fills the seat of raf' as the predicate of أَنَّ", "; cümle enne'nin haberi olarak mahallen merfû")
NAAT_RAF = (" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ نَعْتٌ", "; the clause is an adjective in the seat of raf'", "; cümle na't olarak mahallen merfû")
NAAT_JARR = (" — وَالْجُمْلَةُ فِي مَحَلِّ جَرٍّ نَعْتٌ", "; the clause is an adjective in the seat of jarr", "; cümle na't olarak mahallen mecrûr")
KH_FIL = (" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ خَبَرُ «جَعَلَ»", "; the clause fills the seat of nasb as the predicate of «began»", "; cümle «başladı» fiilinin haberi olarak mahallen mansûb")
def LAMMA(p=None, pre=("fa",)):
    return PART({("fa",): "فَلَمَّا", ("wa",): "وَلَمَّا", (): "لَمَّا"}[tuple(pre)], "lamma", "ظَرْفُ زَمَانٍ بِمَعْنَى حِينَ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ، يَتَضَمَّنُ مَعْنَى الشَّرْطِ وَيَتَعَلَّقُ بِجَوَابِهِ.",
        "«When» — an adverb of time in the sense of «at the time that», built, in the seat of nasb; it carries the sense of a condition and hangs on its answer.",
        "«-ınca» — «hîn» anlamında zaman zarfı, mebnî, mahallen mansûb; şart anlamı taşır, cevabına mütealliktir.", ["maful-fih"], p=p, pre=pre)
def IDHA_SH(pre=(), p=None):
    return PART({(): "إِذَا", ("fa",): "فَإِذَا", ("fa-isti",): "فَإِذَا"}[tuple(pre)], "idha", "ظَرْفٌ لِمَا يُسْتَقْبَلُ مِنَ الزَّمَانِ مُتَضَمِّنٌ مَعْنَى الشَّرْطِ، مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ، مُتَعَلِّقٌ بِجَوَابِهِ.",
        "«When» — an adverb of future time carrying a condition, built, in the seat of nasb; it hangs on its answer.", "«-dığında» — şart anlamı taşıyan gelecek zaman zarfı, mebnî, mahallen mansûb; cevabına müteallik.",
        ["idha-shartiyya", "maful-fih"], p=p, pre=pre)
def AN_M(seat=("", "", ""), p=None):
    return PART("أَنْ", "an-masdariyya", "حَرْفٌ مَصْدَرِيٌّ وَنَصْبٍ مَبْنِيٌّ عَلَى السُّكُونِ — وَالْمَصْدَرُ الْمُؤَوَّلُ مِنْهُ وَمِنَ الْفِعْلِ بَعْدَهُ " + seat[0] + ".",
        "أَنْ, a particle that puts the verb in nasb and turns it into a maṣdar — the maṣdar it makes with the verb after it is " + seat[1] + ".",
        "«En», fiili nasb edip masdara çeviren harf — sonrasındaki fiille yaptığı masdar " + seat[2] + ".", ["an-masdariyya"], p=p)
def LAM_J(pre=(), p=None):
    return PART({(): "لَمْ", ("wa",): "وَلَمْ", ("fa",): "فَلَمْ"}[tuple(pre)], "lam-jazima", "حَرْفُ نَفْيٍ وَجَزْمٍ وَقَلْبٍ مَبْنِيٌّ عَلَى السُّكُونِ.",
        "لَمْ denies the verb, puts it in jazm and turns its time to the past.", "«Lem» fiili nefyeder, cezmeder ve zamanını geçmişe çevirir.", ["lam-jazim"], p=p, pre=pre)
def HG(h):
    """a note: what the jarr phrase whose letter is fused into the noun hangs on"""
    return (" — وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ " + h[0], "; the phrase hangs on " + h[1], "; câr-mecrûr " + h[2] + " müteallik")
NAQ = {"m": ("فِعْلٌ مَاضٍ نَاقِصٌ مَبْنِيٌّ عَلَى الْفَتْحِ", "An incomplete past verb, built on fatḥa", "Nâkıs mâzî, fetha üzere mebnî"),
       "mtu": ("فِعْلٌ مَاضٍ نَاقِصٌ مَبْنِيٌّ عَلَى السُّكُونِ، وَالتَّاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ رَفْعٍ اسْمُهُ",
               "An incomplete past verb, built on sukūn; the ta («I») is its noun, in the seat of raf'", "Nâkıs mâzî, sükûn üzere mebnî; tâ (ben) ismi, mahallen merfû"),
       "uj": ("فِعْلٌ مُضَارِعٌ نَاقِصٌ مَجْزُومٌ بِـ«لَمْ» وَعَلَامَةُ جَزْمِهِ السُّكُونُ", "An incomplete present verb in jazm after لَمْ, by the sukūn", "«Lem» ile meczûm nâkıs muzâri, sükûn ile"),
       "ushatta": ("فِعْلٌ مُضَارِعٌ نَاقِصٌ مَنْصُوبٌ بِـ«أَنْ» مُضْمَرَةً بَعْدَ «حَتَّى» وَعَلَامَةُ نَصْبِهِ الْفَتْحَةُ", "An incomplete present verb in nasb by a hidden أَنْ after حَتَّى, by the fatḥa",
                   "«Hattâ»dan sonra gizli «en» ile mansûb nâkıs muzâri, fetha ile")}
def KANA(full, kind="m", ism=None, pre=(), lex="kana", p=None, cl=("", "", ""), g=()):
    """كَانَ and صَارَ: `ism` None (attached, in the line), «after», or (pronoun, (ar, en, tr)) — hidden"""
    a, e, t = NAQ[kind]
    if ism == "after": a, e, t = a + "، وَاسْمُهُ بَعْدَهُ", e + "; its noun follows", t + "; ismi sonra gelir"
    elif ism:
        he, ht = HID_NAME[ism[0]]
        a += "، وَاسْمُهُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: " + ism[0] + "، يَعُودُ عَلَى " + ism[1][0]; e += "; its noun is the hidden «" + he + "» (" + ism[1][1] + ")"; t += "; ismi gizli «" + ht + "» (" + ism[1][2] + ")"
    pa, pe, pt = _pre_txt(pre, full, None)
    return X(full, lex, "verb", ["kana-wa-akhawatuha", "hollow-verbs"] + list(g), pa + a + cl[0] + ".", _lc(pe, e + cl[1]) + ".", pt + t + cl[2] + ".", p=p, pre=_pf(pre))
def INNA_P(full, key, enc=None, ref=None, pre=(), cl=("", "", ""), p=None):
    """إِنَّ / أَنَّ / لَعَلَّ, with its attached noun or its noun after it (key: inna, anna, laalla)"""
    A = {"inna": ("حَرْفُ تَوْكِيدٍ وَنَصْبٍ", "إِنَّ, the particle of emphasis, puts its noun in nasb", "«İnne» te'kîd ve nasb harfi"),
         "anna": ("حَرْفُ تَوْكِيدٍ وَنَصْبٍ وَمَصْدَرِيٌّ", "أَنَّ «that», a particle of emphasis that puts its noun in nasb and makes a maṣdar of its clause", "«Enne» te'kîd, nasb ve masdar harfi"),
         "laalla": ("حَرْفُ تَرَجٍّ وَنَصْبٍ", "لَعَلَّ, the particle of hoping, puts its noun in nasb", "«Lealle» tereccî ve nasb harfi")}[key]
    a, e, t = A
    if enc: 
        r = ref or ("", "", "")
        a += "، وَ" + PRON_AR.get(enc, enc) + " ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ فِي مَحَلِّ نَصْبٍ اسْمُهَا" + (("، يَعُودُ عَلَى " + r[0]) if r[0] else "")
        e += "; the attached pronoun is its noun, in the seat of nasb" + ((" (" + r[1] + ")") if r[1] else ""); t += "; bitişik zamir ismi, mahallen mansûb" + ((" (" + r[2] + ")") if r[2] else "")
    return PART(full, key, a + cl[0] + ".", e + cl[1] + ".", t + cl[2] + ".", ["inna-wa-akhawatuha"] + (["al-bariz-al-muttasil"] if enc else []), p=p, pre=pre, enc=enc)
def HUWA(full, pre=(), ref=("", "", ""), p=None, lex="huwa", extra=("", "", "")):
    """a detached pronoun as the mubtadaʾ"""
    b = {"huwa": "الْفَتْحِ", "ana": "السُّكُونِ", "anta": "الْفَتْحِ"}[lex]
    return PART(full, lex, "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى " + b + " فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ" + (("، يَعُودُ عَلَى " + ref[0]) if ref[0] else "") + extra[0] + ".",
                "A detached pronoun, built, in the seat of raf' as the mubtadaʾ" + ((" (" + ref[1] + ")") if ref[1] else "") + extra[1] + ".",
                "Munfasıl zamir, mebnî, mübtedâ olarak mahallen merfû" + ((" (" + ref[2] + ")") if ref[2] else "") + extra[2] + ".", ["mubtada-khabar", "al-mabni-wal-mudmar"], p=p, pre=pre, pos="pron")
HAL_WAW = (" — وَجُمْلَةُ الْمُبْتَدَأِ وَالْخَبَرِ فِي مَحَلِّ نَصْبٍ حَالٌ", "; the sentence it opens is a ḥāl, in the seat of nasb", "; açtığı isim cümlesi hâl olarak mahallen mansûb")
MAQUL_N = (" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ مَقُولُ الْقَوْلِ", "; the sentence is what is said, in the seat of nasb", "; cümle mekūlü'l-kavl olarak mahallen mansûb")
def ADD(*n):
    """several notes joined"""
    return tuple("".join(x[i] for x in n) for i in range(3))
def hg(ar, en, tr): return ("بِـ«" + ar + "»", "«" + en + "»", tr)      # what a phrase hangs on: (the Arabic word, its English, the Turkish dative)
def KHM(ar="خَبَرٍ", en="predicate", tr="habere"): return ("بِمَحْذُوفٍ " + ar, "an omitted " + en, "mahzûf " + tr)
VK.update({
 "uj-ilal": ("فِعْلٌ مُضَارِعٌ مَجْزُومٌ بِـ«لَمْ» وَعَلَامَةُ جَزْمِهِ حَذْفُ حَرْفِ الْعِلَّةِ", "A present verb in jazm after لَمْ, by the dropped weak letter", "«Lem» ile meczûm muzâri, cezmi illet harfinin hazfiyle"),
 "pu": ("فِعْلٌ مُضَارِعٌ مَبْنِيٌّ لِلْمَجْهُولِ مَرْفُوعٌ وَعَلَامَةُ رَفْعِهِ الضَّمَّةُ", "A present verb in the passive, in raf' by the ḍamma", "Meçhul muzâri, damme ile merfû"),
 "pua": ("فِعْلٌ مُضَارِعٌ مَبْنِيٌّ لِلْمَجْهُولِ مَرْفُوعٌ وَعَلَامَةُ رَفْعِهِ الضَّمَّةُ الْمُقَدَّرَةُ عَلَى الْأَلِفِ لِلتَّعَذُّرِ", "A present verb in the passive, in raf', the ḍamma estimated on the alif", "Meçhul muzâri, elif üzerinde takdîrî damme ile merfû"),
 "mAt": ("فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ الْمُقَدَّرِ عَلَى الْأَلِفِ الْمَحْذُوفَةِ لِالْتِقَاءِ السَّاكِنَيْنِ، وَالتَّاءُ تَاءُ التَّأْنِيثِ حُرِّكَتْ لِمُنَاسَبَةِ الْأَلِفِ، وَأَلِفُ الِاثْنَيْنِ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ فَاعِلٌ",
         "A past verb built on a fatḥa estimated on the dropped alif; the ta marks the feminine, moved because of the alif after it; the alif of the two is its doer, in the seat of raf'",
         "Düşen elif üzerinde takdîrî fetha üzere mebnî mâzî; tâ te'nîs tâsı, elif sebebiyle harekelendi; tesniye elifi fâildir, mahallen merfû"),
})
def HATTA_JARR(p=None):
    return PART("حَتَّى", "hatta", "حَرْفُ غَايَةٍ وَجَرٍّ مَبْنِيٌّ عَلَى السُّكُونِ، وَالْمَصْدَرُ الْمُؤَوَّلُ مِنْ «أَنْ» الْمُضْمَرَةِ وَالْفِعْلِ بَعْدَهَا فِي مَحَلِّ جَرٍّ بِهَا.", "حَتَّى «until», a jarr letter of the limit; the maṣdar made by the hidden أَنْ and the verb after it is in the seat of jarr.",
                "«Hattâ» gâye ve cer harfi; gizli «en» ile sonrasındaki fiilden oluşan masdar mahallen mecrûrdur.", ["ila-hatta-fi-wal-ba-fil-kafiya"], p=p)
def MA_L(seat, tr_seat, en_seat, full="مَا", p=None):
    return PART(full, "ma-mawsula", "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ " + seat + ".", "«what», a relative, built on sukūn, " + en_seat + ".", "«Mâ» ism-i mevsûl, sükûn üzere mebnî, " + tr_seat + ".", ["ism-mawsul"], p=p, pos="pron")
def BUNAYYA(p=None):
    return tok("بُنَيَّ", "bunayy", "noun", ["vocative-munada", "ya-al-mutakallim", "idafa-definiteness"], "مُنَادًى مُضَافٌ مَنْصُوبٌ بِفَتْحَةٍ مُقَدَّرَةٍ، وَالْيَاءُ الْمُدْغَمَةُ ضَمِيرُ الْمُتَكَلِّمِ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ.",
        "«my little son» — called and annexed, in nasb by an estimated fatḥa; the merged ya of the speaker is the second term, in the seat of jarr.", "«oğulcuğum» — muzâf münâdâ, takdîrî fetha ile mansûb; idgâm edilmiş mütekellim yâsı mahallen mecrûr muzâfun ileyh.", punct=p)

# ---- batch 2 --------------------------------------------------------------------------------------------------------------
def ANTA(full, lex, ref, p=None, extra=("", "", "")):
    """أَنْتُمْ / هُمَا / هِيَ / أَنَا … as a mubtadaʾ, its «built on» given by the word"""
    b = {"ُ": "الضَّمِّ", "َ": "الْفَتْحِ"}.get(full[-1], "السُّكُونِ")
    return PART(full, lex, "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى " + b + " فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ، يَعُودُ عَلَى " + ref[0] + extra[0] + ".",
                "A detached pronoun, built, in the seat of raf' as the mubtadaʾ (" + ref[1] + ")" + extra[1] + ".", "Munfasıl zamir, mebnî, mübtedâ olarak mahallen merfû (" + ref[2] + ")" + extra[2] + ".",
                ["mubtada-khabar", "al-mabni-wal-mudmar"], p=p, pos="pron")
def AY(p=None):
    return PART("أَيْ", "ay-tafsir", "حَرْفُ تَفْسِيرٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "«that is» — the particle of explanation.", "«yani» — tefsîr harfi.", ["atf-bayan"], p=p)
def QILA(ref, pre=("fa",)):
    """قِيلَ … its deputy doer is the sentence said"""
    pa, pe, pt = _pre_txt(pre, "قِيلَ", None)
    return X("فَقِيلَ" if pre else "قِيلَ", "qala", "verb", ["naib-al-fail", "hollow-verbs"], pa + "فِعْلٌ مَاضٍ مَبْنِيٌّ لِلْمَجْهُولِ مَبْنِيٌّ عَلَى الْفَتْحِ، وَنَائِبُ الْفَاعِلِ الْجُمْلَةُ الْمَحْكِيَّةُ بَعْدَهُ.",
             _lc(pe, "A past verb in the passive, built on fatḥa; its deputy doer is the sentence quoted after it."), pt + "Meçhul mâzî, fetha üzere mebnî; nâib-i fâili sonrasında nakledilen cümledir.", pre=_pf(pre))
def ASLUHU(p=None):
    """«وَأَصْلُهُ أَنَّ …» — how the books of proverbs open a tale"""
    return [NOUN("وَأَصْلُهُ", "asl", "mubt", enc="هُ", ref=("الْمَثَلِ", "the proverb", "darbımesel"), pre=("wa-isti",)),
            PART("أَنَّ", "anna", "حَرْفُ تَوْكِيدٍ وَنَصْبٍ وَمَصْدَرِيٌّ — وَالْمَصْدَرُ الْمُؤَوَّلُ مِنْهَا وَمِنْ جُمْلَتِهَا فِي مَحَلِّ رَفْعٍ خَبَرُ «أَصْلُهُ».", "أَنَّ «that», a particle of emphasis that puts its noun in nasb and makes a maṣdar of its clause — here the predicate of «its origin», in the seat of raf'.",
                 "«Enne» te'kîd, nasb ve masdar harfi — cümlesiyle yaptığı masdar «aslühû»nun haberi olarak mahallen merfû.", ["inna-wa-akhawatuha", "mubtada-khabar"])]
def YUDRAB(p=None):
    """«يُضْرَبُ مَثَلًا لِلرَّجُلِ» — for whom the proverb is said"""
    return [VERB("يُضْرَبُ", "daraba", "pu", hid="هُوَ", ref=("الْمَثَلِ", "the proverb", "darbımesel")), NOUN("مَثَلًا", "mathal", "hal"),
            NOUN("لِلرَّجُلِ", "rajul", "majr", pre=("li",), note=HG(hg("يُضْرَبُ", "is struck (as a proverb)", "«yudrabü»ye")))]
def LIMA(p=None):
    return PART("لِمَ", "lima", "اللَّامُ حَرْفُ جَرٍّ، وَ«مَ» اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ فِي مَحَلِّ جَرٍّ، حُذِفَتْ أَلِفُهُ لِدُخُولِ حَرْفِ الْجَرِّ عَلَيْهِ.", "«why?» — the lam is a jarr letter, and «مَ» the question noun مَا in the seat of jarr, its alif dropped because a jarr letter has come upon it.",
                "«niçin?» — lâm cer harfi; «me» soru ismi «mâ»dır, mahallen mecrûr, cer harfi girdiği için elifi düşmüştür.", ["al-istifham", "huruf-jarr"], p=p, pos="pron")
def HAMZA_Q(full, lex, ar, en, tr, g, p=None):
    """أَلَا / أَلَمْ: the question hamza on a negation"""
    return PART(full, lex, ar, en, tr, ["al-istifham"] + list(g), p=p, pre=("a",))
def KHABAR_ANNA(of): return (" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ «أَنَّ»", "; the clause is the predicate of أَنَّ, in the seat of raf'", "; cümle enne'nin haberi olarak mahallen merfû")
PRE_TXT.setdefault("a", ("الْهَمْزَةُ لِلِاسْتِفْهَامِ، وَ", "The hamza asks; ", "Hemze soru içindir; "))
NAAT_NASB = (" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ نَعْتٌ", "; the clause is an adjective in the seat of nasb", "; cümle na't olarak mahallen mansûb")
VK.update({
 "usatfa": ("فِعْلٌ مُضَارِعٌ مَعْطُوفٌ عَلَى الْمَنْصُوبِ قَبْلَهُ مَنْصُوبٌ وَعَلَامَةُ نَصْبِهِ الْفَتْحَةُ الْمُقَدَّرَةُ عَلَى الْأَلِفِ لِلتَّعَذُّرِ", "A present verb conjoined to the one in nasb before it, in nasb by a fatḥa estimated on the alif",
            "Önceki mansûba ma'tûf muzâri, elif üzerinde takdîrî fetha ile mansûb"),
 "ms": ("فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ جَزْمٍ فِعْلُ الشَّرْطِ", "A past verb built on fatḥa, in the seat of jazm as the verb of the condition", "Fetha üzere mebnî mâzî, şart fiili olarak mahallen meczûm"),
 "unh": ("فِعْلٌ مُضَارِعٌ مَجْزُومٌ بِـ«لَا» النَّاهِيَةِ وَعَلَامَةُ جَزْمِهِ السُّكُونُ", "A present verb in jazm after the لَا that forbids, by the sukūn", "Nehiy «lâ»sı ile meczûm muzâri, sükûn ile"),
 "u5n": ("فِعْلٌ مُضَارِعٌ مَنْصُوبٌ بِـ«أَنْ» وَعَلَامَةُ نَصْبِهِ حَذْفُ النُّونِ لِأَنَّهُ مِنَ الْأَفْعَالِ الْخَمْسَةِ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ فَاعِلٌ",
         "A present verb in nasb after أَنْ, by the dropped nūn (one of the five verbs); the ya («you», fem.) is its doer", "«En» ile mansûb muzâri, nasbı nûnun hazfiyle (ef'âl-i hamse); muhâtaba yâsı fâildir"),
 "unhyA": ("فِعْلٌ مُضَارِعٌ مَجْزُومٌ بِلَامِ الْأَمْرِ وَعَلَامَةُ جَزْمِهِ السُّكُونُ", "A present verb in jazm after the lam of command, by the sukūn", "Emir lâmı ile meczûm muzâri, sükûn ile"),
})
NAQ["mt"] = ("فِعْلٌ مَاضٍ نَاقِصٌ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالتَّاءُ تَاءُ التَّأْنِيثِ", "An incomplete past verb, built on fatḥa; the ta marks the feminine", "Nâkıs mâzî, fetha üzere mebnî; tâ te'nîs tâsı")
NAQ["p"] = NAQ["m"]
DIPT_WHY["wasfnun"] = ("لِلْوَصْفِيَّةِ وَزِيَادَةِ الْأَلِفِ وَالنُّونِ", "an adjective ending in added -ān", "vasfiyyet ve ziyâde elif-nûn")
