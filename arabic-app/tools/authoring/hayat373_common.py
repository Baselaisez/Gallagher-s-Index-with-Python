"""hayat373_common — the kit of v373-SRC: the story spans of al-Kāndhlawī's «حياة الصحابة» IMPORTED verbatim on 2026-12-10 (v371-H;
research/story-imports-hayat-2026-12-10.json, one span per research/sources/hayat-<slug>-src.txt) made into packages (ids hayat-*, the shelf
«الْأَخْبَار وَالتَّرَاجِم»).

Everything of the import kit (tools/authoring/imports371_common.py — the Ṭabaqāt token DSL, the span guard, the two vowelling layers) is
re-exported unchanged; what this kit adds:

  finish()          the Khaṣāʾiṣ / Ṭabaqāt finish with the SIBLING set the 25 Ḥayāt slugs: a key one of these packages coins may be reused by
                    another of them for the same lemma; a key any OLDER package holds is reused as it is (never re-declared, never edited).
                    Before writing: the span guard (the package's words, vowels stripped, EQUAL the imported span's, one for one) and the
                    layers (every vowel the e-text prints is kept, normalised only as the shelf spells; every vowel we add is listed).
  manifest_hayat()  the three-language attribution of a Ḥayāt span: the book, the compiler, the edition, Shamela 8528 and its pages, the bāb and
                    the heading before the span, the compiler's «أخرج …» and his source line («كذا في …») kept, the classical sources he names,
                    the two vowelling layers, what is kept as printed, the points for the hoca.

RULES (v333 / v358-T / v371-A, carried): the received text is never changed; an unvowelled letter gets the vowel the lexicon and the grammar give
it, and the manifest names every such vowel ours; a vowel we cannot settle is LEFT UNWRITTEN and listed «for the hoca»; the compiler's source
line stays whole; honorifics are tokens as written; every package is pending-scholarly-review.
"""
import inspect, json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import khasais_common as _kc
import imports371_common as _ic
from imports371_common import *          # noqa: F401,F403 — the DSL, the span guard, the layers
from imports371_common import ROOT, span_guard, siyar_layers, ours_note, own_letter, _words, span_text

HAYAT = json.loads((ROOT / "research/story-imports-hayat-2026-12-10.json").read_text(encoding="utf-8"))
H_BY = {s["slug"]: s for s in HAYAT["stories"]}
H_SLUGS = tuple(sorted(H_BY))
PUBLISHED = "2026-12-22"

_src = inspect.getsource(_kc.finish).replace('p.startswith("khasais-")', "p.startswith(H_SLUGS)").replace("Khaṣāʾiṣ reading", "Ḥayāt package")
assert _src.count("p.startswith(H_SLUGS)") == 3, "the finish's sibling test moved"
_ns = dict(_kc.__dict__); _ns["H_SLUGS"] = H_SLUGS
exec(compile(_src, __file__ + ":finish", "exec"), _ns); _hfinish = _ns["finish"]

def finish(SLUG, TITLES, CHAPS, NEW_GLOSS, MANIFEST, GLOSS_HERE=None, LEMMA_HERE=None, V_NEW=None, OURS=None):
    assert SLUG in H_BY, ("not one of the 25 imported Ḥayāt spans", SLUG)
    for sid, i, a, b in own_letter(CHAPS): print("  own letter", sid, i, "«" + a[:40] + "…» →", "«" + b[:40] + "…»")
    n = span_guard(SLUG, CHAPS)
    changed, ours = siyar_layers(SLUG, CHAPS)
    assert not changed, ("a printed vowel was changed", changed[:5])
    if OURS is not None:
        assert ours_note(ours) == OURS, ("the attribution's list of our vowels is not the text's", ours_note(ours))
    print(SLUG, "— the span guard: the package's", n, "words are the imported span's, in order; the printed vowels kept")
    return _hfinish(SLUG, TITLES, CHAPS, NEW_GLOSS, MANIFEST, GLOSS_HERE, LEMMA_HERE, V_NEW)

def layers(SLUG, CHAPS):
    """the vowels we add, as the attribution lists them (an author script passes the result to manifest_hayat and to finish)"""
    changed, ours = siyar_layers(SLUG, CHAPS)
    assert not changed, ("a printed vowel was changed", changed[:5])
    return ours_note(ours)

BOOK_AR = ("«حَيَاةُ الصَّحَابَةِ» لِمُحَمَّدِ يُوسُفَ الْكَانْدَهْلَوِيِّ (ت ١٣٨٤ هـ)، بِتَحْقِيقِ الدُّكْتُورِ بَشَّارٍ عَوَّادٍ مَعْرُوفٍ، مُؤَسَّسَةُ الرِّسَالَةِ، بَيْرُوتُ، "
           "ط ١، ١٤٢٠ هـ / ١٩٩٩ م (الشَّامِلَةُ ٨٥٢٨)")
BOOK_EN = ("«Ḥayāt al-Ṣaḥāba» by Muḥammad Yūsuf al-Kāndhlawī (d. 1384 AH / 1965), edited, vowelled and annotated by Dr Bashshār ʿAwwād Maʿrūf, "
           "Muʾassasat al-Risāla, Beirut, 1st ed. 1420 AH / 1999 (Shamela book 8528, «ترقيم الكتاب موافق للمطبوع»)")
BOOK_TR = ("Muhammed Yûsuf el-Kândehlevî'nin (ö. 1384 / 1965) «Hayâtü's-sahâbe» adlı eseri (thk. Dr. Beşşâr Avvâd Ma'rûf, Müessesetü'r-Risâle, "
           "Beyrut, 1. bs., 1420 / 1999; Şâmile kitap 8528, «ترقيم الكتاب موافق للمطبوع»)")

def manifest_hayat(SLUG, level, title, subtitle, span_en, span_tr, span_ar, ours, hoca=(), kept=(), extra_en="", extra_tr="", extra_ar=""):
    """the attribution of a Ḥayāt span — ONE contiguous run of the compiler's paragraphs, from his «أخرج …» to the end of his source line"""
    e = H_BY[SLUG]
    vol, page = e["vol_page"].split(":")
    pp = ", ".join(str(x) for x in e["shamela_pages"])
    kept_en = ("KEPT AS PRINTED: " + "; ".join(k[1] for k in kept) + ". ") if kept else ""
    kept_tr = ("BASKIDAKİ GİBİ BIRAKILANLAR: " + "; ".join(k[2] for k in kept) + ". ") if kept else ""
    kept_ar = ("وَأُبْقِيَ كَمَا طُبِعَ: " + "؛ ".join(k[0] for k in kept) + ". ") if kept else ""
    hz_en = "LEFT FOR THE SCHOLAR: " + "; ".join(h[0] for h in hoca) + ". " if hoca else ""
    hz_tr = "HOCAYA BIRAKILANLAR: " + "; ".join(h[1] for h in hoca) + ". " if hoca else ""
    hz_ar = "وَتُرِكَ لِلْعَالِمِ الْمُرَاجِعِ " + str(len(hoca)) + " مَوَاضِعَ مَذْكُورَةٌ فِي الْإِنْكِلِيزِيَّةِ وَالتُّرْكِيَّةِ. " if hoca else ""
    named = " · ".join(e["sources_named"])
    hb = e.get("heading_before_span") or ""
    vow_en = ("TWO VOWELLING LAYERS: the e-text is vowelled here and there (the editor's). Its vowels are kept, normalised only to the shelf's spelling "
              "(no sukūn on a madd letter, the fatḥa or tanwīn of an alif set on the letter before it, the sukūn on the lām of the qamarī article and on "
              "the bāʾ of «بْن», the dagger alif of «هٰذَا», the Name written «الله»). Every other vowel is OURS: " + (ours or "none") + ". ")
    vow_tr = ("İKİ HAREKE KATMANI: elektronik metin yer yer harekelidir (naşirin). Bu harekeler korunmuş, yalnızca rafın imlâsına uydurulmuştur "
              "(medd harfinde sükûn yok; elifin fethası ya da tenvini önceki harfte; kamerî harf-i târifin lâmında ve «بْن»in bâsında sükûn; «هٰذَا»nın "
              "hançerî elifi; Lafza-i celâl «الله»). Diğer bütün harekeler BİZİMDİR: " + (ours or "yok") + ". ")
    vow_ar = ("الضَّبْطُ: النَّصُّ الْإِلِكْتُرُونِيُّ مَضْبُوطٌ فِي مَوَاضِعَ، فَأُبْقِيَ ضَبْطُهُ وَلَمْ يُغَيَّرْ إِلَّا إِلَى رَسْمِ الْمَكْتَبَةِ، وَمَا سِوَاهُ فَمِنْ ضَبْطِنَا "
              "وَهُوَ مَذْكُورٌ فِي الْإِنْكِلِيزِيَّةِ وَالتُّرْكِيَّةِ كَلِمَةً كَلِمَةً. ")
    src_en = ("THE COMPILER'S OWN LINES are part of the span, as this book quotes: «أخرج …» naming who reported the narration and, at its end, the "
              "later collection he took it from («كذا في …»). The classical sources named: " + named + " (" + e["classical_sources"] + "). ")
    src_tr = ("DERLEYİCİNİN KENDİ SATIRLARI metnin parçasıdır; bu kitap böyle nakleder: rivayeti kimin tahrîc ettiğini bildiren «أخرج …» ve sonunda "
              "onu aldığı sonraki eser («كذا في …»). Adı geçen klasik kaynaklar: " + named + " (" + e["classical_sources"] + "). ")
    imp_en = "The span was imported verbatim on 2026-12-10 (v371-H, research/story-imports-hayat-2026-12-10.json) and analysed in v373-SRC. "
    imp_tr = "Bu parça 2026-12-10'da lafzıyla alındı (v371-H, research/story-imports-hayat-2026-12-10.json) ve v373-SRC'de tahlil edildi. "
    return {
     "id": SLUG, "storyGroup": SLUG, "title": title, "subtitle": subtitle,
     "level": level, "levelName": LEVEL_NAME[level], "version": "0.1.0", "published": PUBLISHED, "access": "free",
     "attribution": {
      "ar": ("نَصٌّ مَنْقُولٌ بِلَفْظِهِ مِنْ " + BOOK_AR + "، الْجُزْءُ " + vol + "، ص " + page + "، مِنْ «" + e["bab"] + "»: " + span_ar + ". "
             "وَكَلَامُ الْمُؤَلِّفِ فِي أَوَّلِ الْخَبَرِ وَآخِرِهِ («أَخْرَجَ …» وَ«كَذَا فِي …») مِنْ نَصِّهِ فَأُبْقِيَ. " + vow_ar + "وَلَمْ يُصَحَّحْ فِي النَّصِّ شَيْءٌ. "
             + kept_ar + extra_ar + hz_ar + "وَالتَّرْجَمَتَانِ الْإِنْكِلِيزِيَّةُ وَالتُّرْكِيَّةُ وَالْإِعْرَابُ مِنْ عَمَلِنَا، وَالنَّصُّ كُلُّهُ يَنْتَظِرُ مُرَاجَعَةَ الْعَالِمِ."),
      "en": ("The RECEIVED text, verbatim, from " + BOOK_EN + ", vol. " + vol + ", printed p. " + page + " (Shamela p. " + pp + "), «" + e["bab"] + "»" + (", after the heading «" + hb + "»" if hb else "") + ": " + span_en + ". ONE contiguous span of the compiler's paragraphs, nothing taken out of its middle. "
             "The exact passage, with its Shamela page, is in research/sources/" + SLUG + "-src.txt. " + src_en + vow_en
             + "NO correction was made to the text; the e-text has no footnotes. " + kept_en + extra_en + imp_en + hz_en
             + "The English and Turkish translations and every iʿrāb line are ours; the whole awaits a scholar's review."),
      "tr": ("LAFZIYLA AKTARILAN metin: " + BOOK_TR + ", cilt " + vol + ", matbû s. " + page + " (Şâmile s. " + pp + "), «" + e["bab"] + "»" + (", «" + hb + "» başlığından sonra" if hb else "") + ": " + span_tr + ". Derleyicinin paragraflarından KESİNTİSİZ tek parça; ortasından bir şey "
             "alınmamıştır. Pasajın aynısı, Şâmile sayfasıyla, research/sources/" + SLUG + "-src.txt dosyasındadır. " + src_tr + vow_tr
             + "Metinde HİÇBİR düzeltme yapılmamıştır; elektronik metnin dipnotu yoktur. " + kept_tr + extra_tr + imp_tr + hz_tr
             + "İngilizce ve Türkçe tercümeler ile bütün i'râb satırları bize aittir; metnin tamamı bir âlimin incelemesini beklemektedir."),
      "reviewStatus": REVIEW,
     },
    }

# ---- the compiler's opening and close ------------------------------------------------------------------------------------
def AKHRAJA(pre=("wa-isti",)):
    """«وَأَخْرَجَ» — the compiler's «(and) X reported it (with his isnād)»; its doer follows"""
    return VERB("وَأَخْرَجَ", "akhraja", "m", form="form-iv-verbs", doer_after=True, pre=pre,
                note=(" — وَ«أَخْرَجَ» هُنَا: رَوَى الْحَدِيثَ بِإِسْنَادِهِ فِي كِتَابِهِ", " — «akhraja» here: reported the narration with his chain in his book",
                      " — «ahrace» burada: rivayeti kendi kitabında senediyle naklettı"))
def RADI(enc="هُ", p=None, taala=False):
    """«رَضِيَ اللهُ (تَعَالَى) عَنْهُ / عَنْهَا / عَنْهُمَا» — a supplication set in between, with no seat"""
    J = " — وَالْجُمْلَةُ دُعَائِيَّةٌ مُعْتَرِضَةٌ لَا مَحَلَّ لَهَا مِنَ الْإِعْرَابِ"
    out = [tok("رَضِيَ", "radiya", "verb", ["thulathi-mujarrad-babs", "naqis-verbs", "jumla-mutarida"],
               "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، لَفْظُهُ خَبَرٌ وَمَعْنَاهُ الدُّعَاءُ" + J + ".",
               "«may (Allah) be pleased» — a past verb built on fatḥa, a statement in form and a prayer in meaning; set in between, it has no seat.",
               "«razı olsun» — fetha üzere mebnî mâzî, lafzı haber anlamı duâ; araya girmiştir, mahalli yoktur."),
           ALLAH_FAIL()]
    if taala:
        out.append(tok("تَعَالَى", "taala", "verb", ["form-vi-verbs", "naqis-verbs", "jumla-mutarida"],
                       "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ الْمُقَدَّرِ عَلَى الْأَلِفِ لِلتَّعَذُّرِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى اللهِ — وَالْجُمْلَةُ مُعْتَرِضَةٌ لِلتَّعْظِيمِ لَا مَحَلَّ لَهَا.",
                       "«exalted is He» — a past verb built on a fatḥa estimated on the alif; its doer the hidden «He» (Allah) — set in between for reverence, with no seat.",
                       "«yücedir» — elif üzerinde takdîrî fetha üzere mebnî mâzî; fâili gizli «hüve» (Allah) — ta'zîm için ara cümle, mahalli yoktur."))
    nm = {"هُ": ("him", "ondan"), "هَا": ("her", "ondan"), "هُمَا": ("them both", "ikisinden")}[enc]
    out.append(PRON_J("عَنْ" + enc, "an", enc, H("بِـ«رَضِيَ»", "«be pleased»", "«radıye»ye"), p=p))
    return out
def KADHA_FI(book_full, book_lex, en, tr, p=".", dipt=None, sign=None):
    """the compiler's close «كَذَا فِي الْكِتَابِ» — «so (it is) in …»: the phrase stands for an omitted khabar of an omitted mubtadaʾ"""
    return [tok("كَذَا", "kadha", "part", ["asma-al-ishara-wa-sighuha", "mubtada-khabar", "hadhf-wa-taqdir"],
                "الْكَافُ حَرْفُ تَشْبِيهٍ وَجَرٍّ، وَذَا اسْمُ إِشَارَةٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ — وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ، وَالْمُبْتَدَأُ مَحْذُوفٌ: الْخَبَرُ كَذَا (مَرْوِيٌّ) فِي كِتَابِ كَذَا.",
                "«so, thus» — the kaf of likening with «this», in the seat of jarr; the phrase stands for a predicate put first, the mubtadaʾ left out: «(the report is) thus in …».",
                "«böyle» — teşbih kâfı ve «zâ» işaret ismi, mahallen mecrûr; câr-mecrûr öne alınmış mahzûf habere müteallik, mübtedâ mahzûf: «(haber) … kitabında böyledir»."),
            PREPT("فِي", "fi", H("بِمَحْذُوفٍ حَالٍ أَوْ بِمَا تَعَلَّقَ بِهِ «كَذَا»", "an omitted ḥāl, or what «so» hangs on", "mahzûf hâle ya da «kezâ»nın müteallikine")),
            NOUN(book_full, book_lex, "majr", by="فِي", pos="propn", p=p, dipt=dipt, sign=sign,
                 note=(" — اسْمُ الْكِتَابِ الَّذِي نَقَلَ مِنْهُ الْمُؤَلِّفُ", " — the book the compiler took it from: " + en, " — derleyicinin naklettiği kitap: " + tr))]

# ---- a Qurʾān verse or ḥadīth inside a span (the import's «quran_hadith», its reference given exactly) ----------------------------
def HQH(slug, i=0):
    """(note on the quotation's first token, attribution extras (en, tr, ar), hoca entry) for the i-th «quran_hadith» of the Ḥayāt import entry —
    the reference is the import manifest's, verbatim; the quoted wording stays letter for letter as received (imports371_common.QH, for this book)"""
    e = H_BY[slug]["quran_hadith"][i]
    k = QH_KIND[e["kind"]]
    note = (" — وَمِنْ هُنَا " + k[0] + " دَاخِلَ الْخَبَرِ، لَفْظُهُ كَمَا وَرَدَ، وَمَرْجِعُهُ مَذْكُورٌ فِي الْإِنْكِلِيزِيَّةِ",
            " — here begins " + k[1] + " inside the report, its wording as received; reference: " + e["ref"],
            " — haberin içindeki " + k[2] + " buradan başlar, lafzı geldiği gibidir; kaynak: " + e["ref"])
    extra = ("QURʾĀN / ḤADĪTH INSIDE: " + k[1] + " — «" + e["text"].strip("«» ") + "»; reference: " + e["ref"] + ". Its wording is kept letter for letter as received. ",
             "İÇİNDEKİ KUR'ÂN / HADİS: " + k[2] + " — «" + e["text"].strip("«» ") + "»; kaynak: " + e["ref"] + ". Lafzı harfi harfine geldiği gibi korunmuştur. ",
             "وَفِي الْخَبَرِ " + k[0] + ": «" + e["text"].strip("«» ") + "»، أُبْقِيَ لَفْظُهُ كَمَا وَرَدَ حَرْفًا حَرْفًا، وَمَرْجِعُهُ مَذْكُورٌ فِي الْإِنْكِلِيزِيَّةِ. ")
    hoca = ("«" + e["text"].strip("«» ") + "» — TO BE CHECKED: " + e["ref"], "«" + e["text"].strip("«» ") + "» — KONTROL EDİLECEK: " + e["ref"])
    return note, extra, hoca
def mark_qh(tok_, note):
    """the quotation's first token: the received-speech tag and the reference in its iʿrāb (the v371-A shape)"""
    if "al-iqtibas-wal-tadmin" not in tok_.get("grammar", []): tok_.setdefault("grammar", []).insert(0, "al-iqtibas-wal-tadmin")
    ir = tok_["irab"]
    for j, k in enumerate(("ar", "en", "tr")):
        x = ir[k].rstrip(".")
        ir[k] = x + note[j] + "."
    return tok_
