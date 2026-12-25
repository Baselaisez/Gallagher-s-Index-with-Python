"""imports371_common — the kit of v371-A: the story spans IMPORTED verbatim on 2026-12-10 (v371-I; research/story-imports-2026-12-10.json)
made into packages. Two books: Ibn Saʿd's «الطبقات الكبرى» (ids tabaqat-*, the shelf «مِنَ الطَّبَقَاتِ الْكُبْرَى») and al-Dhahabī's «سير أعلام
النبلاء» (ids siyar-*, the shelf «الْأَخْبَار وَالتَّرَاجِم»).

Everything of the Ṭabaqāt kit (tools/authoring/tabaqat_common.py — the token DSL NOUN / VERB / PART / PREPT / PRON_J / NAME / BN / AN / QALA_* …)
is re-exported unchanged. What this kit adds:

  finish()          the Khaṣāʾiṣ / Ṭabaqāt finish with the SIBLING set narrowed to the 29 import slugs: a key one of these packages coins may be
                    reused by another of them for the same lemma; a key any OLDER package holds is reused as it is (never re-declared, never edited)
  the span guard    the package's letters, all its tokens in order with the vowels stripped, EQUAL the imported span's letters (not «are found in» —
                    equal): no word moved, added or dropped. The span is research/sources/<slug>-src.txt, the file v371-I saved كما هو.
  siyar_layers()    for a Siyar span (the Risāla print carries part of its vowels): every vowel the print writes is kept — only the shelf's declared
                    spelling normalisations (as siyar-ibn-al-mubarak, v333) may touch one; the vowels the package ADDS are returned word by word, so
                    the attribution lists them (the script asserts its list against them: the note cannot drift from the text).
  witness_diff()    the Risāla span word by word against the Dār al-Ḥadīth print (research/sources/<slug>-witness.txt): every difference of letters is
                    returned and RECORDED in the attribution — never resolved silently; the package keeps the Risāla text.
  manifest_tabaqat() / manifest_siyar()   the three-language attribution of a received text (the Ṭabaqāt one is tabaqat_common.manifest).

RULES (v333 / v358-T, carried): the received text is never changed; an unvowelled letter gets the vowel the lexicon and the grammar give it,
and the manifest says every such vowel is ours; a vowel we cannot settle is LEFT UNWRITTEN and listed «for the hoca»; the isnād stays whole;
honorifics are tokens as written; every package is pending-scholarly-review.
"""
import inspect, json, pathlib, re, sys, unicodedata, difflib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import khasais_common as _kc
import tabaqat_common as _tc
from tabaqat_common import *          # noqa: F401,F403 — the DSL and the house wordings
from tabaqat_common import ROOT, OUT_ROOT, N, PF, _pre_txt, _pf, _lc

IMPORTS = json.loads((ROOT / "research/story-imports-2026-12-10.json").read_text(encoding="utf-8"))
BY_SLUG = {s["slug"]: s for s in IMPORTS["stories"]}
SLUGS = tuple(sorted(BY_SLUG))
PUBLISHED = "2026-12-10"

_src = inspect.getsource(_kc.finish).replace('p.startswith("khasais-")', "p.startswith(SLUGS)").replace("Khaṣāʾiṣ reading", "v371-A import package")
assert _src.count("p.startswith(SLUGS)") == 3, "the finish's sibling test moved"
_ns = dict(_kc.__dict__); _ns["SLUGS"] = SLUGS
exec(compile(_src, __file__ + ":finish", "exec"), _ns); _finish = _ns["finish"]

# ---- letters ----------------------------------------------------------------------------------------------------------
DIA = re.compile("[ً-ْٰ]")
def fold(s):
    """the letters only: no vowels, one alif, one yāʾ, one hāʾ, the hamza seats folded, nothing but Arabic letters"""
    s = DIA.sub("", unicodedata.normalize("NFC", s)).replace("ـ", "")
    s = re.sub("[أإآٱ]", "ا", s).replace("ى", "ي").replace("ة", "ه").replace("ؤ", "و").replace("ئ", "ي")
    return re.sub("[^ء-ي]", "", s)
def span_text(slug):
    """the imported span: the text lines of research/sources/<slug>-src.txt (headers, «--- span …» lines and «[…]» left out)"""
    out = []
    for l in (ROOT / "research/sources" / (slug + "-src.txt")).read_text(encoding="utf-8").split("\n"):
        if not l.strip() or l.startswith("#") or l.startswith("--- span") or l.strip() == "[…]": continue
        out.append(l)
    return "\n".join(out)
def witness_text(slug):
    out = []
    for l in (ROOT / "research/sources" / (slug + "-witness.txt")).read_text(encoding="utf-8").split("\n"):
        if not l.strip() or l.startswith("#") or l.strip() == "[…]": continue
        out.append(l.replace("ﷺ", " صلى الله عليه وسلم ").replace("﵀", " رحمه الله "))   # the witness's taṣliya / taraḥḥum signs read as their words (batch 2; no batch-1 witness has them)
    return "\n".join(out)
def _words(text):
    """the span's words as printed (footnote marks «(١)», hyphens and bare punctuation out; a word keeps its own vowels)"""
    text = unicodedata.normalize("NFC", re.sub(r"\([٠-٩0-9]+\)", " ", text))
    out = []
    for w in text.split():
        w = re.sub("^[^ء-ي]+|[^ء-يً-ْٰ]+$", "", w)
        if fold(w): out.append(w)
    return out
def tokens_of(CHAPS): return [t["surface"]["full"] for S in CHAPS for s in S for t in s["tokens"]]
def span_guard(slug, CHAPS):
    """the package's letters EQUAL the span's — token by token against the span's words"""
    src, mine = [fold(w) for w in _words(span_text(slug))], [fold(w) for w in tokens_of(CHAPS)]
    if src != mine:
        sm = difflib.SequenceMatcher(a=src, b=mine, autojunk=False)
        diffs = [(op, src[i1:i2], mine[j1:j2]) for op, i1, i2, j1, j2 in sm.get_opcodes() if op != "equal"]
        raise AssertionError(("the package's words are not the span's", slug, diffs[:6]))
    return len(src)

# ---- the Siyar's two vowelling layers -----------------------------------------------------------------------------------
def _split(w):
    """[(letter, its marks)] — the marks NFC-ordered"""
    out = []
    for ch in unicodedata.normalize("NFC", w):
        if DIA.match(ch) and out: out[-1] = (out[-1][0], out[-1][1] + ch)
        elif not DIA.match(ch): out.append((ch, ""))
    return [(l, "".join(sorted(m))) for l, m in out]
def siyar_layers(slug, CHAPS):
    """returns (changed, ours): `changed` = letters whose PRINTED vowel the package altered beyond the declared normalisations (must be empty);
    `ours` = [(token, 'letter+marks …')] for each word where the package vowels a letter the print leaves bare, or adds a shadda / sukūn to it"""
    src, mine = _words(span_text(slug)), tokens_of(CHAPS)
    assert len(src) == len(mine), (slug, len(src), len(mine))
    changed, ours = [], []
    for a, b in zip(src, mine):
        A, B = _split(a), _split(b)
        assert [x[0] for x in A] == [x[0] for x in B], ("letters differ", a, b)
        ed = []
        for i, ((la, ma), (lb, mb)) in enumerate(zip(A, B)):
            if ma == mb: continue
            nxt = A[i + 1] if i + 1 < len(A) else ("", "")
            if la == "ا" and ma in ("َ", "ً", "َّ") and mb == "": continue                                   # لاَ → لَا ، حَدِيْثاً → حَدِيثًا
            if nxt[0] == "ا" and nxt[1] in ("َ", "ً", "َّ") and "".join(sorted(ma + nxt[1])) == mb: continue   # the alif's fatḥa / tanwīn / shadda sits on the letter before it
            if la in "وي" and ma == "ْ" and mb == "" and i > 0 and ("ُ" in B[i - 1][1] or "ِ" in B[i - 1][1]): continue   # no sukūn on a madd letter
            if ma == "َ" and mb == "ٰ": continue                                                              # the dagger alif (هٰذَا)
            if fold(a) in ("الله", "لله", "والله", "فالله", "بالله", "تالله"): continue                       # the Name in the shelf's spelling
            if ma == "" and la == "ل" and i >= 1 and A[i - 1][0] == "ا" and mb == "ْ": continue              # the qamarī article's sukūn (الْ)
            if ma == "" and la == "ب" and fold(a) == "بن" and mb == "ْ": continue                             # بْن
            if set(ma) <= set(mb): ed.append(lb + "".join(c for c in mb if c not in ma)); continue           # a vowel / shadda / sukūn ADDED (the print's kept)
            changed.append((a, b, la, ma, mb))
        if ed: ours.append((unicodedata.normalize("NFC", b), " ".join(ed)))
    return changed, ours
def ours_note(ours):
    """the editorial layer as the attribution words it: «word (letters)» …"""
    seen, out = set(), []
    for w, e in ours:
        if (w, e) in seen: continue
        seen.add((w, e)); out.append(f"{w} ({e})")
    return "، ".join(out)

def witness_diff(slug):
    """[(Risāla words, witness words)] — every place the two prints differ in LETTERS (vowels, punctuation and footnote marks aside)"""
    a, b = [fold(w) for w in _words(span_text(slug))], [fold(w) for w in _words(witness_text(slug))]
    aw, bw = _words(span_text(slug)), _words(witness_text(slug))
    out = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=a, b=b, autojunk=False).get_opcodes():
        if op == "equal": continue
        if "".join(a[i1:i2]) == "".join(b[j1:j2]): continue          # the same letters cut into words differently (يا بني / يابني)
        out.append((" ".join(DIA.sub("", w) for w in aw[i1:i2]) or "—", " ".join(DIA.sub("", w) for w in bw[j1:j2]) or "—"))
    return out

# ---- the finish ------------------------------------------------------------------------------------------------------
def own_letter(CHAPS):
    """(v371-J) a line that names its fused وَ / فَ ITSELF keeps only its own words. The kit opens a line with the prefix's function and the stem
    («الْوَاوُ عَاطِفَةٌ، وَلَا …», PRE_TXT of `pre`); where the author also wrote the letter's function into the line («الْوَاوُ حَالِيَّةٌ، وَلَا حَرْفُ نَفْيٍ»)
    the line named ONE letter twice — often with two functions («عَاطِفَةٌ» and «حَالِيَّةٌ»), which no book allows — and where the author wrote the
    stem again («وَقَدْ قَدْ حَرْفُ تَحْقِيقٍ») the word stood twice. The kit's opening gives way to the author's (ar / en / tr together), and a doubled
    stem is written once. Returns [(sentence id, token index, old ar, new ar)]."""
    D = re.compile("[\u064b-\u0652\u0670]")
    out = []
    for S in CHAPS:
        for s in S:
            for i, t in enumerate(s["tokens"]):
                ir = t.get("irab") or {}
                ar = ir.get("ar", "")
                for k in ("wa", "fa", "wa-isti", "fa-isti", "wa-hal", "fa-sabab"):
                    pa, pe, pt = PRE_TXT[k]
                    if not ar.startswith(pa): continue
                    stem, _, rest = ar[len(pa):].partition(" ")
                    if re.match("ال(واو|فاء)\\s", D.sub("", rest)):
                        ir["ar"] = rest
                        if ir.get("en", "").startswith(pe): e = ir["en"][len(pe):]; ir["en"] = e[:1].upper() + e[1:]
                        if ir.get("tr", "").startswith(pt): ir["tr"] = ir["tr"][len(pt):]
                    elif rest.startswith(stem + " "):
                        ir["ar"] = pa + stem + " " + rest[len(stem) + 1:]
                    else:
                        break
                    out.append((s["id"], i, ar, ir["ar"]))
                    break
    return out

def finish(SLUG, TITLES, CHAPS, NEW_GLOSS, MANIFEST, GLOSS_HERE=None, LEMMA_HERE=None, V_NEW=None):
    assert SLUG in BY_SLUG, ("not one of the 29 imported spans", SLUG)
    for sid, i, a, b in own_letter(CHAPS): print("  own letter", sid, i, "«" + a[:40] + "…» →", "«" + b[:40] + "…»")
    n = span_guard(SLUG, CHAPS)
    print(SLUG, "— the span guard: the package's", n, "words are the imported span's, in order")
    return _finish(SLUG, TITLES, CHAPS, NEW_GLOSS, MANIFEST, GLOSS_HERE, LEMMA_HERE, V_NEW)

# ---- the manifests ---------------------------------------------------------------------------------------------------
def manifest_tabaqat(SLUG, level, title, subtitle, section, where_en, where_tr, where_ar, span_en, span_tr, span_ar, **kw):
    """tabaqat_common.manifest, dated this wave, with the import named"""
    kw.setdefault("published", PUBLISHED)
    ex = (" The span was imported verbatim on 2026-12-10 (v371-I, research/story-imports-2026-12-10.json) and analysed in v371-A. ",
          " Bu parça 2026-12-10'da lafzıyla alındı (v371-I, research/story-imports-2026-12-10.json) ve v371-A'da tahlil edildi. ",
          "وَنُقِلَ هٰذَا الْمَقْطَعُ بِلَفْظِهِ فِي ١٠-١٢-٢٠٢٦ ثُمَّ حُلِّلَ. ")
    kw["extra_en"] = kw.get("extra_en", "") + ex[0]; kw["extra_tr"] = kw.get("extra_tr", "") + ex[1]; kw["extra_ar"] = kw.get("extra_ar", "") + ex[2]
    return _tc.manifest(SLUG, level, title, subtitle, section, where_en, where_tr, where_ar, span_en, span_tr, span_ar, **kw)

SIYAR_AR = "«سِيَرُ أَعْلَامِ النُّبَلَاءِ» لِشَمْسِ الدِّينِ الذَّهَبِيِّ (ت ٧٤٨ هـ)، طَبْعَةُ مُؤَسَّسَةِ الرِّسَالَةِ كَمَا فِي الْمَكْتَبَةِ الشَّامِلَةِ (الْكِتَابُ ١٠٩٠٦)"
SIYAR_EN = "Siyar Aʿlām al-Nubalāʾ by Shams al-Dīn al-Dhahabī (d. 748 AH), the Muʾassasat al-Risāla edition as al-Maktaba al-Shāmila carries it (book 10906)"
SIYAR_TR = "Şemseddin ez-Zehebî'nin (ö. 748) «Siyeru a'lâmi'n-nübelâ» adlı eseri, Müessesetü'r-Risâle baskısı, el-Mektebetü'ş-Şâmile'deki hâliyle (kitap 10906)"
WIT_EN = "the Dār al-Ḥadīth print (Cairo; Shamela book 22669)"
WIT_TR = "Dârü'l-Hadîs baskısı (Kahire; Şâmile kitap 22669)"
LEVEL_NAME = _tc.LEVEL_NAME
def manifest_siyar(SLUG, level, title, subtitle, entry_en, entry_tr, entry_ar, vol, pages, wvol_pages, span_en, span_tr, span_ar, ours, wdiff,
                   hoca=(), kept=(), dropped_en="", dropped_tr="", extra_en="", extra_tr="", extra_ar="", isnad=True):
    """the attribution of a Siyar span: ONE contiguous run of al-Dhahabī's lines; the print's vowels kept (normalised only to the shelf's
    spelling), the vowels we add listed by word; the witness compared word by word, each difference recorded and the Risāla text kept"""
    o = ours_note(ours)
    if wdiff:
        wl = "; ".join(f"«{a}» (Risāla) / «{b}» (Dār al-Ḥadīth)" for a, b in wdiff)
        wl_tr = "; ".join(f"«{a}» (Risâle) / «{b}» (Dârü'l-Hadîs)" for a, b in wdiff)
        wit_en = f"THE WITNESS: compared word for word with {WIT_EN}, {wvol_pages}, the span differs in {len(wdiff)} place(s): {wl}. The Risāla reading is kept in each and the difference is left for the scholar; nothing was corrected. "
        wit_tr = f"ŞÂHİT: {WIT_TR}, {wvol_pages} ile kelime kelime karşılaştırıldı; metin {len(wdiff)} yerde ayrılıyor: {wl_tr}. Her birinde Risâle okuyuşu korundu, fark hocaya bırakıldı; hiçbir düzeltme yapılmadı. "
        wit_ar = f"وَقُوبِلَ الْمَقْطَعُ كَلِمَةً كَلِمَةً بِطَبْعَةِ دَارِ الْحَدِيثِ، فَاخْتَلَفَتْ فِي {len(wdiff)} مَوْضِعٍ ذُكِرَتْ فِي الْإِنْكِلِيزِيَّةِ وَالتُّرْكِيَّةِ، وَأُبْقِيَتْ قِرَاءَةُ الرِّسَالَةِ وَلَمْ يُصَحَّحْ شَيْءٌ. "
    else:
        wit_en = f"THE WITNESS: compared word for word with {WIT_EN}, {wvol_pages}, the span has the same words (vowels and punctuation aside). NO correction was made to the text. "
        wit_tr = f"ŞÂHİT: {WIT_TR}, {wvol_pages} ile kelime kelime karşılaştırıldı; kelimeler aynıdır (hareke ve noktalama hariç). Metinde HİÇBİR düzeltme yapılmamıştır. "
        wit_ar = "وَقُوبِلَ الْمَقْطَعُ كَلِمَةً كَلِمَةً بِطَبْعَةِ دَارِ الْحَدِيثِ فَاتَّفَقَتْ أَلْفَاظُهُمَا، وَلَمْ يُصَحَّحْ فِي النَّصِّ شَيْءٌ. "
    kept_en = ("KEPT AS PRINTED: " + "; ".join(k[1] for k in kept) + ". ") if kept else ""
    kept_tr = ("BASKIDAKİ GİBİ BIRAKILANLAR: " + "; ".join(k[2] for k in kept) + ". ") if kept else ""
    kept_ar = ("وَأُبْقِيَ كَمَا طُبِعَ: " + "؛ ".join(k[0] for k in kept) + ". ") if kept else ""
    hz_en = "LEFT FOR THE SCHOLAR: " + "; ".join(h[0] for h in hoca) + ". " if hoca else ""
    hz_tr = "HOCAYA BIRAKILANLAR: " + "; ".join(h[1] for h in hoca) + ". " if hoca else ""
    hz_ar = "وَتُرِكَ لِلْعَالِمِ الْمُرَاجِعِ " + str(len(hoca)) + " مَوَاضِعَ مَذْكُورَةٌ فِي الْإِنْكِلِيزِيَّةِ وَالتُّرْكِيَّةِ. " if hoca else ""
    is_en = "The isnād is kept as the book gives it. " if isnad else ""
    is_tr = "İsnad kitapta olduğu gibi korunmuştur. " if isnad else ""
    is_ar = "وَالْإِسْنَادُ مَذْكُورٌ كَمَا هُوَ فِي الْكِتَابِ. " if isnad else ""
    vow_en = ("TWO VOWELLING LAYERS: the edition is vowelled, though not on every letter. Its vowels are kept, normalised only to the shelf's spelling "
              "(no sukūn on a madd letter, the fatḥa or tanwīn of an alif set on the letter before it, the sukūn on the lām of the qamarī article and on "
              "the bāʾ of «بْن», the dagger alif of «هٰذَا», the Name written «الله»). Where the edition leaves a letter bare the vowel is OURS: "
              + (o if o else "none") + ". ")
    vow_tr = ("İKİ HAREKE KATMANI: baskı harekelidir ama her harfte değil. Baskının harekeleri korunmuş, yalnızca rafın imlâsına uydurulmuştur "
              "(medd harfinde sükûn yok; elifin fethası ya da tenvini önceki harfte; kamerî harf-i târifin lâmında ve «بْن»in bâsında sükûn; «هٰذَا»nın "
              "hançerî elifi; Lafza-i celâl «الله»). Baskının harekesiz bıraktığı harfteki hareke BİZİMDİR: " + (o if o else "yok") + ". ")
    vow_ar = ("الضَّبْطُ: الطَّبْعَةُ مَضْبُوطَةٌ ضَبْطًا غَيْرَ تَامٍّ، فَأُبْقِيَ ضَبْطُهَا وَلَمْ يُغَيَّرْ إِلَّا إِلَى رَسْمِ الْمَكْتَبَةِ، وَمَا تَرَكَتْهُ بِلَا شَكْلٍ فَحَرَكَتُهُ مِنْ ضَبْطِنَا "
              "وَهُوَ مَذْكُورٌ فِي الْإِنْكِلِيزِيَّةِ وَالتُّرْكِيَّةِ كَلِمَةً كَلِمَةً. ")
    drop_en = "The punctuation is the editor's; his footnote marks are dropped and his footnotes not used" + ((" — " + dropped_en) if dropped_en else "") + ". "
    drop_tr = "Noktalama naşirindir; dipnot işaretleri atılmış, dipnotları kullanılmamıştır" + ((" — " + dropped_tr) if dropped_tr else "") + ". "
    imp_en = "The span was imported verbatim on 2026-12-10 (v371-I, research/story-imports-2026-12-10.json) and analysed in v371-A. "
    imp_tr = "Bu parça 2026-12-10'da lafzıyla alındı (v371-I, research/story-imports-2026-12-10.json) ve v371-A'da tahlil edildi. "
    return {
     "id": SLUG, "storyGroup": SLUG, "title": title, "subtitle": subtitle,
     "level": level, "levelName": LEVEL_NAME[level], "version": "0.1.0", "published": PUBLISHED, "access": "free",
     "attribution": {
      "ar": "نَصٌّ مَنْقُولٌ بِلَفْظِهِ مِنْ " + SIYAR_AR + "، " + entry_ar + "، الْجُزْءُ " + str(vol) + "، ص " + pages + ": " + span_ar + ". " + is_ar + vow_ar + wit_ar + kept_ar + extra_ar + hz_ar
            + "وَالتَّرْجَمَتَانِ الْإِنْكِلِيزِيَّةُ وَالتُّرْكِيَّةُ وَالْإِعْرَابُ مِنْ عَمَلِنَا، وَالنَّصُّ كُلُّهُ يَنْتَظِرُ مُرَاجَعَةَ الْعَالِمِ.",
      "en": "The RECEIVED text, verbatim, from " + SIYAR_EN + ", " + entry_en + ", vol. " + str(vol) + ", printed p" + ("p. " if "–" in pages else ". ") + pages + ": " + span_en
            + ". ONE contiguous span of al-Dhahabī's lines, nothing taken out of its middle. The exact passage is in research/sources/" + SLUG + "-src.txt, the witness in research/sources/" + SLUG + "-witness.txt. "
            + is_en + vow_en + wit_en + kept_en + drop_en + extra_en + imp_en + hz_en + "The English and Turkish translations and every iʿrāb line are ours; the whole awaits a scholar's review.",
      "tr": "LAFZIYLA AKTARILAN metin: " + SIYAR_TR + ", " + entry_tr + ", cilt " + str(vol) + ", matbû s. " + pages + ": " + span_tr
            + ". Zehebî'nin satırlarından KESİNTİSİZ tek parça; ortasından bir şey alınmamıştır. Pasajın aynısı research/sources/" + SLUG + "-src.txt, şâhit research/sources/" + SLUG + "-witness.txt dosyasındadır. "
            + is_tr + vow_tr + wit_tr + kept_tr + drop_tr + extra_tr + imp_tr + hz_tr + "İngilizce ve Türkçe tercümeler ile bütün i'râb satırları bize aittir; metnin tamamı bir âlimin incelemesini beklemektedir.",
      "reviewStatus": REVIEW,
     },
    }

# ---- small wordings the batch needs often -------------------------------------------------------------------------------
def MA_NAFIYA(p=None, pre=()):
    return PART(("وَ" if pre == ("wa",) else "") + "مَا", "ma-nafiya", "حَرْفُ نَفْيٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا عَمَلَ لَهُ.", "مَا negates; it governs nothing.", "«Mâ» nefy harfi, amel etmez.", ["anwa-ma"], p=p, pre=pre)
def LA_NAFIYA(p=None, pre=()):
    return PART(("فَ" if pre == ("fa",) else "وَ" if pre == ("wa",) else "") + "لَا", "la-nafiya", "حَرْفُ نَفْيٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا عَمَلَ لَهُ.", "لَا negates the verb; it governs nothing.", "«Lâ» nefy harfi, amel etmez.", ["la-nafiya"], p=p, pre=pre)
def HADHIHI(seat_ar, seat_en, seat_tr, p=None, g=()):
    return ISHARA_T("هٰذِهِ", "hadhihi", seat_ar, seat_en, seat_tr, built="الْكَسْرِ", p=p, g=g)
def HADHA(seat_ar, seat_en, seat_tr, p=None, g=(), pre=()):
    return ISHARA_T(("بِ" if pre == ("bi",) else "") + "هٰذَا", "hadha", seat_ar, seat_en, seat_tr, p=p, g=g, pre=pre)
def AMIR_MUMININ(role="munada", case=None, p=None, pre=(), note=("", "", "")):
    """«أَمِيرَ الْمُؤْمِنِينَ» — two tokens"""
    case = case or ROLE[role][4]
    full = {"raf": "أَمِيرُ", "nasb": "أَمِيرَ", "jarr": "أَمِيرِ"}[case]
    return [NOUN(full, "amir", role, case, mudaf=True, pre=pre, note=note), NOUN("الْمُؤْمِنِينَ", "mumin", "mi", sign="smp", p=p)]
KH_ANNA = (" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ أَنَّ", "; the clause fills the seat of raf' as the predicate of أَنَّ", "; cümle enne'nin haberi olarak mahallen merfû")
def ANNA_ISNAD(verb=("يُحَدِّثُ", "he related", "anlatır")):
    """أَنَّ after the last link of an isnād: the maṣdar it makes is the object of an understood verb of telling (tabaqat-ahad-ahad's line)"""
    return PART("أَنَّ", "anna", "حَرْفُ تَوْكِيدٍ وَنَصْبٍ مُشَبَّهٌ بِالْفِعْلِ — وَالْمَصْدَرُ الْمُؤَوَّلُ مَفْعُولٌ بِهِ لِفِعْلٍ مَحْذُوفٍ تَقْدِيرُهُ: " + verb[0] + " أَنَّ.",
        "أَنَّ «that», which puts its noun in nasb — the maṣdar it makes is the object of an understood «" + verb[1] + "».",
        "«Enne» te'kîd ve nasb harfi — masdar, mahzûf «" + verb[2] + "» fiilinin mef'ûlü.", ["inna-wa-akhawatuha", "hadhf-wa-taqdir"])
def INNI(cl=("", "", ""), p=None):
    """إِنِّي: inna and the speaker's ya, its noun"""
    return PART("إِنِّي", "inna", "إِنَّ حَرْفُ تَوْكِيدٍ وَنَصْبٍ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ اسْمُهَا" + cl[0] + ".",
        "إِنَّ, the particle of emphasis; the ya «I» is its noun in the seat of nasb" + cl[1] + ".", "İnne te'kîd harfi; yâ (ben) ismi, mahallen mansûb" + cl[2] + ".",
        ["inna-wa-akhawatuha", "al-bariz-al-muttasil", "ya-al-mutakallim"], p=p, enc="ي")
def MAN_Q(seat=("مُبْتَدَأٌ", "the mubtadaʾ", "mübtedâ"), p=None):
    return PART("مَنْ", "man-istifham", "اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ " + seat[0] + ".", "A question noun «who?», built on sukūn, in the seat of raf' as " + seat[1] + ".",
        "Soru ismi «men», sükûn üzere mebnî, mahallen merfû " + seat[2] + ".", ["al-istifham", "mubtada-khabar"], p=p, pos="pron")
def MA_Q(seat=("مُبْتَدَأٌ", "the mubtadaʾ", "mübtedâ"), p=None, case="رَفْعٍ", case_en="raf'", case_tr="merfû"):
    return PART("مَا", "ma-istifham", "اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ " + case + " " + seat[0] + ".", "A question noun «what?», built on sukūn, in the seat of " + case_en + " as " + seat[1] + ".",
        "Soru ismi «mâ», sükûn üzere mebnî, mahallen " + case_tr + " " + seat[2] + ".", ["al-istifham"], p=p, pos="pron")
def AYYUHA(of=("", "", ""), p=None):
    return tok("أَيُّهَا", "ayyuha", "noun", ["vocative-munada", "huruf-tanbih"],
        "«أَيُّ» مُنَادًى نَكِرَةٌ مَقْصُودَةٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ نَصْبٍ، وَحَرْفُ النِّدَاءِ مَحْذُوفٌ، وَ«هَا» حَرْفُ تَنْبِيهٍ.",
        "«أَيُّ» is a vocative, an intended indefinite, built on ḍamma in the seat of nasb, the calling particle left out; «هَا» is a particle of attention.",
        "«Eyyu» kastedilmiş nekre münâdâ, damme üzere mebnî, mahallen mansûb; nidâ harfi mahzûf; «hâ» tenbîh harfidir.", punct=p,
        segments=[seg("أَيُّ", "ayyuha", "noun"), seg("هَا", "ha-tanbih", "part")])
def AYY_NAAT(full, lex, p=None):
    """the noun with the article after أَيُّهَا: a naʿt of «أَيُّ», in raf' following its wording"""
    return tok(full, lex, "noun", ["naat-sifa", "vocative-munada"], "نَعْتٌ لِـ«أَيُّ» مَرْفُوعٌ بِالضَّمَّةِ تَبَعًا لِلَفْظِهِ.",
        "An adjective (naʿt) of «ayyu», in rafʿ by the ḍamma, following its wording.", "«eyyü» lafzının na'tı, lafzına tâbi olarak damme ile merfû.", punct=p)
ROLE["isminna-anna"] = ("اسْمُ أَنَّ", "The noun of anna", "Enne'nin ismi", ["inna-wa-akhawatuha"], "nasb")
ROLE["khinna-anna"] = ("خَبَرُ أَنَّ", "The predicate of anna", "Enne'nin haberi", ["inna-wa-akhawatuha"], "raf")
def AKHBARANI(note=("", "", ""), pre=()):
    """أَخْبَرَنِي: the nūn that guards, the speaker's yāʾ its object, the doer after it"""
    full = ("وَ" if pre else "") + "أَخْبَرَنِي"
    segs = ([seg("وَ", "wa", "conj")] if pre else []) + [seg("أَخْبَرَ", "akhbara", "verb"), seg("نِي", "pron-1s", "pron")]
    w = ("الْوَاوُ عَاطِفَةٌ، وَأَخْبَرَ ", "The waw conjoins; a", "«ve» + ") if pre else ("", "A", "")
    return tok(full, "akhbara", "verb", ["form-iv-verbs", "ya-al-mutakallim", "al-bariz-al-muttasil", "maful-bihi"],
        w[0] + "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالنُّونُ لِلْوِقَايَةِ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ، وَالْفَاعِلُ بَعْدَهُ" + note[0] + ".",
        w[1] + " past verb built on fatḥa; the nūn guards it and the ya («me») is its object, in the seat of nasb; its doer follows" + note[1] + ".",
        w[2] + "Fetha üzere mebnî mâzî; nûn vikâye içindir, yâ (bana) mef'ûlün bih, mahallen mansûb; fâili sonra gelir" + note[2] + ".", segments=segs)
HEAD_DH = (" — لِفِعْلٍ مَحْذُوفٍ تَقْدِيرُهُ: قَالَ؛ هٰكَذَا يَخْتَصِرُ الذَّهَبِيُّ: يَذْكُرُ الرَّاوِيَ ثُمَّ يَسُوقُ قَوْلَهُ",
           " — of a verb left unsaid, «said»: al-Dhahabī's shorthand — he names the transmitter and goes straight to his words",
           " — hazfedilmiş «dedi» fiilinin; Zehebî'nin ihtisar tarzı: râvîyi anar, sonra doğrudan sözünü nakleder")
def KUNNA(cl=("", "", ""), p=None, pre=()):
    """كُنَّا: kāna with «nā», its noun"""
    full = ("وَ" if pre == ("wa",) else "فَ" if pre == ("fa",) else "") + "كُنَّا"
    pa, pe, pt = _pre_txt(pre, full, "نَا")
    return X(full, "kana", "verb", ["kana-wa-akhawatuha", "hollow-verbs", "al-bariz-al-muttasil"],
        pa + "فِعْلٌ مَاضٍ نَاقِصٌ مَبْنِيٌّ عَلَى السُّكُونِ لِاتِّصَالِهِ بِـ«نَا»، وَنَا ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ اسْمُ كَانَ" + cl[0] + ".",
        _lc(pe, "A defective past verb built on sukūn because «nā» is attached; «nā» («we») is its noun, in the seat of raf'" + cl[1] + "."),
        pt + "«nâ» bitiştiği için sükûn üzere mebnî nâkıs mâzî; «nâ» (biz) ismi, mahallen merfû" + cl[2] + ".", p=p, pre=_pf(pre), enc="نَا")
ROLE["mustathna"] = ("مُسْتَثْنًى", "The excepted term", "Müstesnâ", ["istithna"], "nasb")
_CELLS = ("mazi", "mudari", "amr", "mansub", "majzum", "majzum2", "majhulMazi", "majhulMudari")
def LIKE(key, subs, **over):
    """a new verb's paradigm from a stored one of the same bāb and class: only the conjugation CELLS are rewritten, each radical in its seat
    (subs = [(regex, replacement)] — written on the radicals with their marks, so the suffixes «تُمَا / تُمْ» and the bāb's own text stay as they
    are; FROM_PARADIGM's letter swap would rewrite them too); the masdar, participles and note are given by `over`"""
    for f in sorted((ROOT / "content/samples").glob("*/morphology.json")):
        v = json.loads(f.read_text(encoding="utf-8")).get("verbs", {})
        if key in v:
            out = json.loads(json.dumps(v[key], ensure_ascii=False))
            def sub(x):
                for a, b in subs: x = re.sub(a, b, x)
                return x
            for c in _CELLS:
                if c in out: out[c] = [sub(x) for x in out[c]] if isinstance(out[c], list) else sub(out[c])
            for k2, v2 in over.items():
                if v2 is None: out.pop(k2, None)
                else: out[k2] = v2
            return out
    raise KeyError(key)
def SEGLEX(t, i, lex):
    """set the lex of a token's i-th segment (the lam of an oath's answer is «lam-qasam», not the opening lam PF gives)"""
    t["segments"][i]["lex"] = lex
    for k in ("en", "tr"): t["irab"][k] = t["irab"][k].replace("; The lam", "; the lam").replace("; Lâm", "; lâm")
    return t
def BI_HADHA(seat_ar, seat_en, seat_tr, p=None):
    """بِهٰذَا: the ba and the demonstrative in jarr"""
    return PART("بِهٰذَا", "bi", "الْبَاءُ حَرْفُ جَرٍّ، وَهٰذَا اسْمُ إِشَارَةٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ" + seat_ar + ".",
        "The ba is a jarr letter; «this», a demonstrative, built, in the seat of jarr" + seat_en + ".", "Bâ cer harfi; «hâzâ» işaret ismi, mebnî, mahallen mecrûr" + seat_tr + ".",
        ["huruf-jarr", "asma-al-ishara-wa-sighuha"], pre=("bi",), s="hadha", spos="pron", p=p)
PRON.update({"يَ": "pron-1s"}); PRON_AR.update({"يَ": "الْيَاءُ"})
PRON.update({"كِ": "pron-2fs"}); PRON_AR.update({"كِ": "الْكَافُ"})
def ISM_LA(full, lex, p=None, note=("", "", "")):
    """the noun of the لَا that denies the kind: built on fatḥa in the seat of nasb"""
    return tok(full, lex, "noun", ["la-nafiya-lil-jins"],
        "اسْمُ لَا النَّافِيَةِ لِلْجِنْسِ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ نَصْبٍ، لِأَنَّهُ مُفْرَدٌ نَكِرَةٌ" + note[0] + ".",
        "The noun of the لَا that denies the kind: built on fatḥa, in the seat of nasb — a single indefinite noun, so it takes no tanwin" + note[1] + ".",
        "Cinsi nefyeden lâ'nın ismi: müfred nekre olduğu için fetha üzere mebnî, mahallen mansûb" + note[2] + ".", punct=p)

# ---- batch 2: a Qurʾān verse, ḥadīth or athar inside a span (the manifest's «quran_hadith», its reference given exactly) ----------------
QH_KIND = {"athar": ("أَثَرٌ", "an athar (a saying of an early authority)", "bir eser (selefin sözü)"),
           "hadith": ("حَدِيثٌ", "a ḥadīth (the Prophet's words)", "bir hadis (Peygamber'in sözü)"),
           "quran": ("آيَاتٌ مِنَ الْقُرْآنِ", "Qurʾān", "Kur'ân âyetleri")}
def QH(slug, i=0):
    """(note on the quotation's first token, attribution extras (en, tr, ar), hoca entry) for the i-th «quran_hadith» of the import entry —
    the reference is the manifest's, verbatim; the quoted wording stays letter for letter as received"""
    e = BY_SLUG[slug]["quran_hadith"][i]
    k = QH_KIND[e["kind"]]
    note = (" — وَمِنْ هُنَا " + k[0] + " دَاخِلَ الْخَبَرِ، لَفْظُهُ كَمَا وَرَدَ، وَمَرْجِعُهُ مَذْكُورٌ فِي الْإِنْكِلِيزِيَّةِ",
            " — here begins " + k[1] + " inside the khabar, its wording as received; reference: " + e["ref"],
            " — haberin içindeki " + k[2] + " buradan başlar, lafzı geldiği gibidir; kaynak: " + e["ref"])
    extra = ("QURʾĀN / ḤADĪTH INSIDE: " + k[1] + " — «" + e["text"] + "»; reference: " + e["ref"] + ". Its wording is kept letter for letter as received. ",
             "İÇİNDEKİ KUR'ÂN / HADİS: " + k[2] + " — «" + e["text"] + "»; kaynak: " + e["ref"] + ". Lafzı harfi harfine geldiği gibi korunmuştur. ",
             "وَفِي الْخَبَرِ " + k[0] + ": «" + e["text"] + "»، أُبْقِيَ لَفْظُهُ كَمَا وَرَدَ حَرْفًا حَرْفًا، وَمَرْجِعُهُ مَذْكُورٌ فِي الْإِنْكِلِيزِيَّةِ. ")
    hoca = ("«" + e["text"] + "» — TO BE CHECKED: " + e["ref"], "«" + e["text"] + "» — KONTROL EDİLECEK: " + e["ref"])
    return note, extra, hoca

# ---- v372-STO: the last spans (Qurʾān quoted with the edition's references, the istiʿādha, allusions) -----------------------------
QH_KIND.update({"istiadha": ("الِاسْتِعَاذَةُ", "the formula of seeking refuge (istiʿādha)", "istiâze"),
                "hadith-allusion": ("إِشَارَةٌ إِلَى حَدِيثٍ", "an allusion to a ḥadīth", "bir hadise işaret"),
                "quran-allusion": ("إِشَارَةٌ إِلَى آيَةٍ", "an allusion to a Qurʾān verse", "bir âyete işaret")})
# The edition's Qurʾān references printed inside a Ṭabaqāt span («… مُنْذِرِينَ» الدخان: ١ - ٣.) are the editor's, not Ibn Saʿd's: a
# package that declares its pattern here leaves them out, and the span guard compares the span WITHOUT them (the smoke check the same).
EDITOR_REFS = {"tabaqat-uways-ala-shatt-al-furat": r"(?<=»)\s*الدخان:\s*[٠-٩]+(?:\s*-\s*[٠-٩]+)?\s*\.?"}
_span_text0 = span_text
def span_text(slug):
    t = _span_text0(slug)
    return re.sub(EDITOR_REFS[slug], " ", t) if slug in EDITOR_REFS else t
VK["mtd"] = ("فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ الْمُقَدَّرِ عَلَى الْأَلِفِ الْمَحْذُوفَةِ لِالْتِقَاءِ السَّاكِنَيْنِ، وَالتَّاءُ تَاءُ التَّأْنِيثِ السَّاكِنَةُ",
             "A past verb built on a fatḥa estimated on the alif, dropped where two quiescent letters met; the ta marks the feminine",
             "İki sâkin karşılaştığı için düşen elif üzerinde takdîrî fetha üzere mebnî mâzî; tâ te'nîs tâsıdır")
