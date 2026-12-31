"""sira_common — the kit of the ONE package `al-sira-al-nabawiyya-nadwi` (v359-S): al-Nadwī's «السيرة النبوية», one story in parts.

THE BOOK: Abū al-Ḥasan ʿAlī al-Ḥasanī al-Nadwī (1333–1420 AH), «السيرة النبوية», Dār Ibn Kathīr, Damascus–Beirut, 12th ed. 2004,
767 pp., with notes by Sayyid ʿAbd al-Mājid al-Ghawrī (Shamela 9914; research/sources/al-sira-al-nabawiyya-nadwi-src.txt, built by
tools/authoring/sira_src.py). The owner (2026-11-27): «This is a new story (make it ONE story with many parts; do not cut it into
different stories)» and «I do have the permission of al-Nadwī. And al-Nadwī bestowed all his Arabic teaching materials of this kind on
the whole Islamic world; his family holds no copyright.» — recorded in the attribution in his words (PERMISSION_*).

ONE PACKAGE, CHAPTERS APPENDED IN PARTS. tools/authoring/author_al_sira_al_nabawiyya_nadwi.py is the package's source of truth: it
imports the chapter modules `sira_ch<N>.py` listed in CHAPTER_IDS (in the book's order) and calls `finish()`. THE CHAPTER-ID SCHEME
(decided in v359-S, append-only — saved progress, the teacher's verdicts and the audit key on package:chapter:sentence:token):
  * chapters 1–100 are RESERVED for what precedes the Prophet's life in the book: al-Nadwī's own preface(s) and «الفصل الأول: مدخل إلى
    السيرة النبوية» (about forty headed sections). They are not authored yet; when they are, they take 1, 2, 3 … in the book's order.
  * chapter 101 is the first paragraph of «الفصل الثاني: من الولادة الكريمة إلى البعثة العظيمة», and every later chapter takes the
    next number, in the book's order, with no gap: a later wave APPENDS (102, 103 … then Faṣl 3 …) and never renumbers.
  * one chapter = one of al-Nadwī's own headed sections; a long section is cut at a paragraph into parts that keep its heading
    («… (٢)»). The square-bracketed headings of the print are the editor's (his preface: «بين المعقوفتين») and are not shown.
CHAPTER_IDS is the ledger; `finish()` refuses a chapter list that does not extend it, and the smoke check «v359 — al-Nadwī's Sīra is
ONE story» pins the same ledger.

RULES (v333, carried, and the brief's): only al-Nadwī's own text is authored — the editor's footnotes, his lineage tree (Shamela pp.
146–148) and his bracketed headings are another man's work and are never shown; the text is never retold, re-ordered or silently
corrected; the e-text's received marks (it carries only the shadda) are KEPT, every other vowel is ours and declared; a vowel not
certain from the lexicon and the grammar is left unwritten and listed for the hoca; Qurʾān and ḥadīth quoted inside stay as printed
(letters and received marks), honorifics as printed.
"""
import pathlib, sys, json, re, unicodedata
from collections import Counter
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from khasais_common import *          # noqa: F401,F403 — tok, seg, X, SEN, NOTE, NN/NV/NP, the house wordings …
from amthal_common import ROOT, OUT_ROOT, N, PRON, PRON_AR

SLUG = "al-sira-al-nabawiyya-nadwi"
SRC = ROOT / "research/sources/al-sira-al-nabawiyya-nadwi-src.txt"
FIRST_LIFE = 101                         # chapters 1–100 reserved for the preface and Faṣl 1

# THE LEDGER — append-only. (n, the heading in the print's letters, the Shamela page the chapter opens on)
CHAPTER_IDS = [
    (101, "من الولادة الكريمة إلى البعثة العظيمة", 149),
    (102, "ولادته الكريمة ونسبه الزكي", 149),
    (103, "ولادته الكريمة ونسبه الزكي", 150),
    (104, "ولادته الكريمة ونسبه الزكي", 151),
    (105, "ولادته الكريمة ونسبه الزكي", 152),
    (106, "ولادته الكريمة ونسبه الزكي", 154),
    (107, "وفاة عبد الله وآمنة وعبد المطلب وكفالة أبي طالب", 154),
    (108, "وفاة عبد الله وآمنة وعبد المطلب وكفالة أبي طالب", 155),
    (109, "قصة الراهب بحيرى", 156),
    (110, "قصة الراهب بحيرى", 156),
    (111, "قصة الراهب بحيرى", 157),
    (112, "قصة الراهب بحيرى", 157),
    # (v371-N, round 3) appended:
    (113, "مثال غريب من التعصب الديني والإمعان في الافتراض والتخمين", 158),
    (114, "مثال غريب من التعصب الديني والإمعان في الافتراض والتخمين", 158),
    (115, "مثال غريب من التعصب الديني والإمعان في الافتراض والتخمين", 159),
    (116, "مثال غريب من التعصب الديني والإمعان في الافتراض والتخمين", 160),
    (117, "مثال غريب من التعصب الديني والإمعان في الافتراض والتخمين", 161),
    (118, "مثال غريب من التعصب الديني والإمعان في الافتراض والتخمين", 162),
    (119, "مثال غريب من التعصب الديني والإمعان في الافتراض والتخمين", 162),
    (120, "زواجه صلى الله عليه وسلم من خديجة", 163),
    (121, "زواجه صلى الله عليه وسلم من خديجة", 164),
    (122, "زواجه صلى الله عليه وسلم من خديجة", 165),
    (123, "زواجه صلى الله عليه وسلم من خديجة", 165),
    (124, "زواجه صلى الله عليه وسلم من خديجة", 166),
    (125, "زواجه صلى الله عليه وسلم من خديجة", 166),
    # (v371-N2, round 4) appended:
    (126, "زواجه صلى الله عليه وسلم من خديجة", 167),
    (127, "قلق غامض وعدم ترقب لنبوة أو رسالة", 167),
    (128, "قلق غامض وعدم ترقب لنبوة أو رسالة", 168),
    # (v372-STO, round 5) appended — Faṣl 3 begins:
    (129, "العهد المكي من البعثة إلى الهجرة", 170),
    (130, "العهد المكي من البعثة إلى الهجرة", 170),
    (131, "العهد المكي من البعثة إلى الهجرة", 171),
    # (v373-SRC, round 6) appended:
    (132, "مبعثه صلى الله عليه وسلم", 171),
    (133, "في بيت خديجة رضي الله عنها", 172),
    # (v373-SRC, round 7) appended:
    (134, "في بيت خديجة رضي الله عنها", 172),
    (135, "في بيت خديجة رضي الله عنها", 172),
    (136, "بين يدي ورقة بن نوفل", 173),
    (137, "بين يدي ورقة بن نوفل", 173),
    (138, "بين يدي ورقة بن نوفل", 173),
    (139, "إسلام خديجة رضي الله عنها وأخلاقها", 174),
    (140, "إسلام علي بن أبي طالب، وزيد بن حارثة رضي الله عنهما", 174),
    # (v495-NDW, round 8) appended:
    (141, "إسلام أبي بكر بن أبي قحافة وفضله في الدعوة إلى الإسلام", 174),
    (142, "إسلام أشراف من قريش", 175),
    (143, "الدعوة جهارا على جبل الصفا", 175),
    (144, "الدعوة جهارا على جبل الصفا", 176),
    (145, "الدعوة جهارا على جبل الصفا", 176),
    (146, "الحكمة البليغة في الدعوة والتعليم", 176),
    (147, "إظهار قومه العداوة وحدب أبي طالب عليه", 177),
    (148, "بين رسول الله صلى الله عليه وسلم وأبي طالب", 178),
    (149, "بين رسول الله صلى الله عليه وسلم وأبي طالب", 178),   # his own section goes on; the editor's bracketed heading quotes the weak report, and that is no title of ours
]

PERMISSION_EN = ("PERMISSION — the project owner's statement, in his words (2026-11-27): «I do have the permission of al-Nadwī. And "
                 "al-Nadwī bestowed all his Arabic teaching materials of this kind on the whole Islamic world; his family holds no copyright.» ")
PERMISSION_TR = ("İZİN — proje sahibinin kendi sözleriyle beyanı (2026-11-27): «I do have the permission of al-Nadwī. And al-Nadwī bestowed "
                 "all his Arabic teaching materials of this kind on the whole Islamic world; his family holds no copyright.» (Türkçesi: «Nedvî'nin "
                 "iznine sahibim. Nedvî bu türden bütün Arapça öğretim malzemesini bütün İslâm âlemine bağışlamıştır; ailesinin telif hakkı yoktur.») ")
PERMISSION_AR = ("الْإِذْنُ: قَالَ صَاحِبُ الْمَشْرُوعِ (٢٠٢٦-١١-٢٧) بِلَفْظِهِ: «I do have the permission of al-Nadwī. And al-Nadwī bestowed all his "
                 "Arabic teaching materials of this kind on the whole Islamic world; his family holds no copyright.» ")

# ---- the source: al-Nadwī's matn, page by page --------------------------------------------------------------------------
_HDR = re.compile(r"=== p\. (\d+) \((\d+)\)(?: \[(.*)\])? ===")
def matn_pages():
    """{shamela page: (printed page, [paragraphs of the matn])} — footnote markers «N» dropped, the hashiya never read"""
    P, cur, inh = {}, None, False
    for l in SRC.read_text(encoding="utf-8").split("\n"):
        m = _HDR.match(l)
        if m: cur = int(m.group(1)); P[cur] = (m.group(2), []); inh = False; continue
        if cur is None or not l.strip() or l.startswith("#"): continue
        if l.startswith("--- hashiya"): inh = True; continue
        if not inh: P[cur][1].append(re.sub(r"\s*«[٠-٩]+»\s*", " ", l).strip())
    return P

def fold(s):
    """letters only — the guard's fold (vowels, shadda, tatweel, punctuation, digits and spaces dropped; alif/hamza seats kept apart)"""
    s = unicodedata.normalize("NFC", s)
    return re.sub("[^ء-ي]", "", re.sub("[ً-ْٰـ]", "", s))

def received_shadda_ok(token_full, src_word):
    """every shadda the print sets on a letter is on the same letter of the token"""
    def units(w):
        out = []
        for ch in unicodedata.normalize("NFD", w):
            if "ء" <= ch <= "ي": out.append([ch, ""])
            elif ch in "ًٌٍَُِّْٰ" and out: out[-1][1] += ch
        return out
    a, b = units(token_full), units(src_word)
    if [x[0] for x in a] != [x[0] for x in b]: return False
    return all(("ّ" not in y[1]) or ("ّ" in x[1]) for x, y in zip(a, b))

def guard(CHAPS):
    """each sentence's letters a substring of the matn of the pages its chapter spans (vowels stripped), and every received shadda
    kept — the same proof the smoke check makes on the built package"""
    P = matn_pages()
    text = " ".join(" ".join(P[p][1]) for p in sorted(P))
    F = fold(text)
    words = [w for w in re.split(r"[\s\-–—«»\"()\[\]،؛:.!؟?,]+", text) if fold(w)]
    W = {}
    for w in words: W.setdefault(fold(w), set()).add(w)
    bad = []
    for n, S in CHAPS:
        for s in S:
            L = fold("".join(t["surface"]["full"] + t.get("punctAfter", "") for t in s["tokens"]))
            if L not in F: bad.append((n, s["id"], "letters"))
            for t in s["tokens"]:
                f = fold(t["surface"]["full"])
                cands = W.get(f, set())
                if not cands: bad.append((n, s["id"], "word not in the matn: " + t["surface"]["full"])); continue
                if not any(received_shadda_ok(t["surface"]["full"], w) for w in cands):
                    bad.append((n, s["id"], "received shadda dropped: " + t["surface"]["full"] + " / " + "|".join(sorted(cands))))
    assert not bad, bad
    return True

# ---- the shelf's own helpers ----------------------------------------------------------------------------------------------
def SAW(p=None, wa_hal=False):
    """«صَلَّى اللهُ عَلَيْهِ وَسَلَّمَ» after the Prophet's name — four tokens, a prayer set in the sentence with no seat of its own"""
    J = " — وَالْجُمْلَةُ دُعَائِيَّةٌ مُعْتَرِضَةٌ لَا مَحَلَّ لَهَا مِنَ الْإِعْرَابِ"
    return [
     tok("صَلَّى", "salla", "verb", ["form-ii-verbs", "naqis-verbs", "jumla-mutarida"],
         "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ الْمُقَدَّرِ عَلَى الْأَلِفِ لِلتَّعَذُّرِ، لَفْظُهُ خَبَرٌ وَمَعْنَاهُ الدُّعَاءُ" + J + ".",
         "«may (Allah) bless» — a past verb built on an estimated fatha (on the alif); a statement in form, a prayer in meaning; the prayer is set in the sentence and has no seat.",
         "«salât etsin» — elif üzerinde takdîrî fetha ile mebnî mâzî; lafzı haber, anlamı duâdır; duâ cümlesi ara cümledir, i'râbdan mahalli yoktur."),
     tok("اللهُ", "allah", "propn", ["fail"], "لَفْظُ الْجَلَالَةِ فَاعِلٌ مَرْفُوعٌ بِالضَّمَّةِ.", "«Allah» — the doer, in raf'.", "«Allah» — lafza-i celâl, fâil, merfû."),
     X("عَلَيْهِ", "ala", "prep", ["huruf-jarr", "al-bariz-al-muttasil"],
       "حَرْفُ جَرٍّ، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الْكَسْرِ فِي مَحَلِّ جَرٍّ يَعُودُ عَلَى النَّبِيِّ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«صَلَّى».",
       "«upon him» — a jarr letter with the pronoun (the Prophet) in the seat of jarr; the phrase hangs on «bless».",
       "«onun üzerine» — cer harfi; zamir (Peygamber'e döner) mahallen mecrûr; câr-mecrûr «sallâ»ya müteallik.", enc="هِ"),
     X("وَسَلَّمَ", "sallama", "verb", ["atf-nasaq", "form-ii-verbs"],
       "الْوَاوُ عَاطِفَةٌ، وَسَلَّمَ فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى اللهِ — وَالْجُمْلَةُ مُعْتَرِضَةٌ مِثْلُ «صَلَّى» الْمَعْطُوفَةِ عَلَيْهَا، لَا مَحَلَّ لَهَا مِنَ الْإِعْرَابِ.",
       "The waw conjoins; «and grant (him) peace» — a past verb built on fatha; its doer is the hidden «He» (Allah); conjoined to «bless», the clause is part of the same parenthesis and has no seat.",
       "Vâv atıf; «ve selâm versin» — fetha üzere mebnî mâzî; fâili gizli «hüve» (Allah); «sallâ»ya ma'tûf olup onun gibi ara cümledir, i'râbdan mahalli yoktur.", p=p, pre=("wa",))]

def QUOTE(toks, kind="hadith"):
    """a quoted saying: the print's «…»; the first token tagged as received speech"""
    toks[0]["quoteBefore"] = "«"; toks[-1]["quoteAfter"] = "»"
    toks[0].setdefault("grammar", []).insert(0, "al-iqtibas-wal-tadmin")
    return toks

LEVEL = 5
SOURCE_AR = "«السِّيرَةُ النَّبَوِيَّةُ» لِأَبِي الْحَسَنِ عَلِيٍّ الْحَسَنِيِّ النَّدْوِيِّ (١٣٣٣–١٤٢٠ هـ)، دَارُ ابْنِ كَثِيرٍ، ط ١٢، ٢٠٠٤ (الشَّامِلَةُ ٩٩١٤)"
SOURCE_EN = ("«al-Sīra al-Nabawiyya» by Abū al-Ḥasan ʿAlī al-Ḥasanī al-Nadwī (1333–1420 AH), Dār Ibn Kathīr, Damascus–Beirut, 12th ed. 2004, "
             "767 pp., with notes by Sayyid ʿAbd al-Mājid al-Ghawrī (Shamela book 9914)")
SOURCE_TR = ("Ebü'l-Hasan Ali el-Hasenî en-Nedvî'nin (1333–1420) «es-Sîretü'n-Nebeviyye» adlı eseri (Dâru İbn Kesîr, Dımaşk–Beyrut, 12. bs., "
             "2004, 767 s.; Seyyid Abdülmâcid el-Gavrî'nin notlarıyla; Şâmile kitap 9914)")

def manifest(chapters_meta, hoca=(), left=(), extra=("", "", "")):
    """the package's manifest: the RECEIVED-text attribution in three languages, the parts read so far (each chapter with its printed
    pages), the chapter-id scheme, what is left out and why, the vowelling, the points left for the hoca and the owner's permission"""
    K = len(chapters_meta)
    last = chapters_meta[-1]
    inner = lambda m: m['title']['ar'].replace("«", "‹").replace("»", "›")              # a name quoted inside a quoted title (ch. 143–145: «الصفا»)
    parts_en = "; ".join(f"ch. {m['n']} «{inner(m)}» (printed pp. {m['pages']}): {m['en']}" for m in chapters_meta)
    parts_tr = "; ".join(f"Bölüm {m['n']} «{inner(m)}» (matbû s. {m['pages']}): {m['tr']}" for m in chapters_meta)
    parts_ar = "؛ ".join(f"الْفَصْلُ {m['n']} «{inner(m)}» (ص {m['pages']})" for m in chapters_meta)
    hz_en = ("LEFT FOR THE SCHOLAR: " + "; ".join(h[0] for h in hoca) + ". ") if hoca else ""
    hz_tr = ("HOCAYA BIRAKILANLAR: " + "; ".join(h[1] for h in hoca) + ". ") if hoca else ""
    hz_ar = ("وَتُرِكَ لِلْعَالِمِ الْمُرَاجِعِ " + str(len(hoca)) + " مَوَاضِعَ مَذْكُورَةٌ فِي الْإِنْكِلِيزِيَّةِ وَالتُّرْكِيَّةِ. ") if hoca else ""
    lf_en = ("LEFT OUT INSIDE THE SPAN, each declared: " + "; ".join(x[0] for x in left) + ". ") if left else ""
    lf_tr = ("ARALIKTA ALINMAYANLAR (her biri bildirilerek): " + "; ".join(x[1] for x in left) + ". ") if left else ""
    return {
     "id": SLUG, "storyGroup": SLUG,
     "title": {"ar": "السِّيرَةُ النَّبَوِيَّةُ", "en": "The Life of the Prophet (al-Nadwī)", "tr": "Siyer-i Nebî (Nedvî)"},
     "subtitle": {"ar": "لِأَبِي الْحَسَنِ عَلِيٍّ الْحَسَنِيِّ النَّدْوِيِّ",
                  "en": "Abū al-Ḥasan ʿAlī al-Nadwī's Sīra, in parts — the first part: from the noble birth onward",
                  "tr": "Ebü'l-Hasan Ali en-Nedvî'nin Siyer'i, kısım kısım — ilk kısım: mübarek doğumdan itibaren"},
     "level": LEVEL, "levelName": "Advanced", "version": "0.1.0", "published": "2026-11-27", "access": "free",
     "attribution": {
      "en": ("The RECEIVED text, verbatim — al-Nadwī's own prose — from " + SOURCE_EN + ". The whole e-text is research/sources/"
             "al-sira-al-nabawiyya-nadwi-src.txt (built by tools/authoring/sira_src.py). ONE STORY IN PARTS: this package is the whole book "
             "as one story, read in instalments; it now holds " + str(K) + " chapters from «الفصل الثاني: من الولادة الكريمة إلى البعثة العظيمة» "
             "(printed pp. 157–" + last["pages"].split("–")[-1] + "), and the story continues in later parts in the book's order. CHAPTER NUMBERS: "
             "chapters 1–100 are reserved for al-Nadwī's preface and «الفصل الأول: مدخل إلى السيرة النبوية» (the world before Islam), not yet "
             "read; the Prophet's life begins at chapter 101 and each later section takes the next number, so a chapter's number never changes. "
             "Each chapter is one of al-Nadwī's own headed sections (a long one cut at a paragraph keeps its heading with a part number). The parts "
             "read so far: " + parts_en + ". ONLY al-Nadwī's text is here: the editor's footnotes, his lineage tree (printed pp. 154–156, «من إضافات "
             "المحقق») and his square-bracketed headings are another man's work and are left out. VOWELLING: the e-text carries only the shadda, "
             "which is kept wherever it stands; EVERY other vowel is ours (editorial), as is the division of the print's long sentences at its own "
             "pauses (no word moved); a vowel we could not settle is left unwritten and listed below. Qurʾān and ḥadīth quoted inside keep the "
             "print's letters; the honorifics are as printed. NO correction was made to the text. " + lf_en + extra[0] + hz_en + PERMISSION_EN +
             "The English and Turkish translations and every iʿrāb line are ours; the whole awaits a scholar's review."),
      "tr": ("LAFZIYLA AKTARILAN metin — Nedvî'nin kendi nesri: " + SOURCE_TR + ". Elektronik metnin tamamı research/sources/"
             "al-sira-al-nabawiyya-nadwi-src.txt dosyasındadır (tools/authoring/sira_src.py ile kuruldu). KISIM KISIM TEK HİKÂYE: bu paket kitabın "
             "tamamıdır, tek hikâye olarak bölüm bölüm okunur; şimdi «الفصل الثاني: من الولادة الكريمة إلى البعثة العظيمة» faslından " + str(K) +
             " bölüm içerir (matbû s. 157–" + last["pages"].split("–")[-1] + ") ve hikâye kitabın sırasıyla sonraki kısımlarda devam eder. BÖLÜM "
             "NUMARALARI: 1–100 arası Nedvî'nin mukaddimesine ve «الفصل الأول: مدخل إلى السيرة النبوية» faslına (İslâm'dan önceki dünya) ayrılmıştır, "
             "henüz okunmadı; Peygamber'in hayatı 101. bölümle başlar ve sonraki her kısım bir sonraki numarayı alır; bir bölümün numarası hiç "
             "değişmez. Her bölüm Nedvî'nin kendi başlıklı kısımlarından biridir (uzun olan bir paragrafta bölünür, başlığını kısım numarasıyla "
             "korur). Şimdiye kadar okunanlar: " + parts_tr + ". Burada YALNIZCA Nedvî'nin metni vardır: muhakkikin dipnotları, nesep ağacı (matbû "
             "s. 154–156, «من إضافات المحقق») ve köşeli parantezli başlıkları başka birinin emeğidir ve alınmamıştır. HAREKE: elektronik metin yalnız "
             "şeddeyi taşır; şedde bulunduğu her yerde korunmuştur; diğer HER hareke bize aittir (editoryal); baskının uzun cümlelerinin kendi "
             "duraklarında bölünmesi de öyle (hiçbir kelimenin yeri değişmedi); kesinleştiremediğimiz hareke yazılmamış ve aşağıda sayılmıştır. "
             "İçinde geçen âyet ve hadisler baskının harfleriyle, salavat baskıdaki gibidir. Metinde HİÇBİR düzeltme yapılmamıştır. " + lf_tr +
             extra[1] + hz_tr + PERMISSION_TR + "İngilizce ve Türkçe tercümeler ile bütün i'râb satırları bize aittir; metnin tamamı bir âlimin "
             "incelemesini beklemektedir."),
      "ar": ("نَصٌّ مَنْقُولٌ بِلَفْظِهِ مِنْ " + SOURCE_AR + "، قِصَّةٌ وَاحِدَةٌ تُقْرَأُ أَجْزَاءً، وَهٰذَا أَوَّلُهَا: مِنَ «الْفَصْلِ الثَّانِي: مِنَ الْوِلَادَةِ "
             "الْكَرِيمَةِ إِلَى الْبَعْثَةِ الْعَظِيمَةِ»: " + parts_ar + "؛ وَتَتْلُوهُ الْأَجْزَاءُ عَلَى تَرْتِيبِ الْكِتَابِ. وَالْفُصُولُ مِنْ ١ إِلَى ١٠٠ مَحْفُوظَةٌ "
             "لِمُقَدِّمَةِ الْمُؤَلِّفِ وَلِلْفَصْلِ الْأَوَّلِ. وَلَيْسَ هُنَا إِلَّا كَلَامُ النَّدْوِيِّ، وَتُرِكَتْ حَوَاشِي الْمُحَقِّقِ وَشَجَرَتُهُ وَعَنَاوِينُهُ الَّتِي بَيْنَ "
             "الْمَعْقُوفَتَيْنِ. الضَّبْطُ: لَيْسَ فِي النَّصِّ الْإِلِكْتُرُونِيِّ مِنَ الشَّكْلِ إِلَّا الشَّدَّةُ فَأُبْقِيَتْ، وَكُلُّ حَرَكَةٍ غَيْرُهَا مِنْ ضَبْطِنَا نَحْنُ؛ وَمَا "
             "لَمْ نَقْطَعْ بِضَبْطِهِ تُرِكَتْ حَرَكَتُهُ غَيْرَ مَكْتُوبَةٍ. وَلَمْ يُصَحَّحْ فِي النَّصِّ شَيْءٌ. " + extra[2] + hz_ar + PERMISSION_AR +
             "وَالتَّرْجَمَتَانِ الْإِنْكِلِيزِيَّةُ وَالتُّرْكِيَّةُ وَالْإِعْرَابُ مِنْ عَمَلِنَا، وَالنَّصُّ كُلُّهُ يَنْتَظِرُ مُرَاجَعَةَ الْعَالِمِ."),
      "reviewStatus": REVIEW,
     },
    }

def finish(CHAPS, metas, NEW_GLOSS, MANIFEST, **kw):
    """write the package: chapters numbered from 101 by the ledger, glossary and morphology by the proverbs' finish (every key by
    lemma identity on the shelf, every new key checked free), then the chapter files renamed to their ledger numbers"""
    ns = [n for n, S in CHAPS]
    assert ns == [x[0] for x in CHAPTER_IDS[:len(ns)]], ("the chapters must be the ledger's prefix, in order", ns)
    assert ns == list(range(FIRST_LIFE, FIRST_LIFE + len(ns))), ("no gap after 101", ns)
    for (n, S), m in zip(CHAPS, metas):
        led = dict((x[0], x) for x in CHAPTER_IDS)[n]
        assert fold(m["title"]["ar"]) == fold(led[1]), ("the heading is the ledger's", n, m["title"]["ar"])
    guard(CHAPS)
    TITLES = [m["title"] for m in metas]
    return _write(CHAPS, TITLES, NEW_GLOSS, MANIFEST, **kw)

# (v495-NDW) THE CHAPTERS UP TO `KEPT` ARE TAKEN AS THEY STAND ON THE SHELF. Since v373 the hoca's approved mends went into the package's JSON itself (words of
# chapters 117 and 120, some glosses and paradigms), and later packages hold keys the Sīra coined: a rebuild from the modules would undo the first and stops
# on the second. So the installed files of those chapters are written back byte for byte, every glossary entry and paradigm they use is the installed one,
# and only the later chapters are built from their modules. A later wave raises KEPT when its own chapters have been read and mended on the shelf.
KEPT = 140
def _write(CHAPS, TITLES, NEW_GLOSS, MANIFEST, GLOSS_HERE=None, V_NEW=None):
    GLOSS_HERE, V_NEW = GLOSS_HERE or {}, V_NEW or {}
    SAMPLES, PKG = ROOT / "content/samples", OUT_ROOT / SLUG
    load = lambda f: json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    lid = lambda e: re.sub("[ً-ٰ]", "", unicodedata.normalize("NFC", e.get("lemma", "")))
    keys = lambda S: {x["lex"] for s in S for t in s["tokens"] for x in [t, *t.get("segments", [])]}
    kept = {n: (SAMPLES / SLUG / f"chapters/{n}.json").read_bytes() for n, S in CHAPS if n <= KEPT}
    old_g, old_v = load(SAMPLES / SLUG / "glossary.json")["entries"], load(SAMPLES / SLUG / "morphology.json")["verbs"]
    old = set().union(*(keys(json.loads(b)["sentences"]) for b in kept.values()))
    GLOSS, VERBS = {k: e for k, e in old_g.items() if k in old}, {k: v for k, v in old_v.items() if k in old}
    assert old <= set(GLOSS), sorted(old - set(GLOSS))
    G = {d.name: load(d / "glossary.json").get("entries", {}) for d in sorted(SAMPLES.iterdir()) if d.name != SLUG and not d.name.startswith("hadith-sira-") and (d / "glossary.json").exists()}
    M = {p: load(SAMPLES / p / "morphology.json").get("verbs", {}) for p in G}
    new = set().union(*(keys(S) for n, S in CHAPS if n > KEPT)) if any(n > KEPT for n, S in CHAPS) else set()
    for n, S in CHAPS:
        if n > KEPT: S[:] = _tidy(S)
    clash = sorted(k for g in LATE_GLOSS for k in g if k in old)
    assert not clash, ("the kept chapters use this key: a new sense needs a key of its own", clash)
    for k in sorted(new - old):
        if k in NEW_GLOSS:
            hit = [p for p in G if k in G[p] and lid(G[p][k]) != lid(NEW_GLOSS[k])]
            assert not hit, ("a key is a global claim — taken", k, hit)
            GLOSS[k] = NEW_GLOSS[k]
        else:
            holders = [(p, G[p][k]) for p in G if k in G[p]]
            assert holders, ("no entry on the shelf and none in NEW", k)
            best = Counter(lid(e) for p, e in holders).most_common(1)[0][0]; group = [(p, e) for p, e in holders if lid(e) == best]
            gl = Counter(json.dumps(e.get("gloss"), ensure_ascii=False, sort_keys=True) for p, e in group).most_common(1)[0][0]
            GLOSS[k] = json.loads(json.dumps(next(e for p, e in group if json.dumps(e.get("gloss"), ensure_ascii=False, sort_keys=True) == gl)))
            if k in GLOSS_HERE: GLOSS[k]["gloss"] = {"en": GLOSS_HERE[k][0], "tr": GLOSS_HERE[k][1]}
        if GLOSS[k].get("pos") == "verb":
            VERBS[k] = V_NEW.get(k) or next(M[p][k] for p in G if k in M[p] and lid(G[p].get(k, {})) == lid(GLOSS[k]))
    late = {k for m in LATE_NEW for k in m}
    assert not (late - new), ("unused new keys", sorted(late - new)); assert not (late & old), ("a new key the kept chapters hold", sorted(late & old))
    (PKG / "chapters").mkdir(parents=True, exist_ok=True)
    for f in (PKG / "chapters").glob("*.json"): f.unlink()
    for n, S in CHAPS:
        b = kept.get(n) or json.dumps({"chapter": n, "sentences": S}, ensure_ascii=False, indent=1).encode()
        (PKG / f"chapters/{n}.json").write_bytes(b)
    man = dict(MANIFEST); man.setdefault("id", SLUG); man.setdefault("storyGroup", SLUG)
    man["chapters"] = [{"n": n, "title": t} for (n, S), t in zip(CHAPS, TITLES)]
    was = load(SAMPLES / SLUG / "manifest.json")
    for k in was:                                    # what later waves set on the shelf (published, reviewed, …) stays
        if k not in man: man[k] = was[k]
    for name, d in (("manifest", man), ("glossary", {"entries": GLOSS}), ("morphology", {"verbs": VERBS})):
        (PKG / f"{name}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print(SLUG, "chapters", len(CHAPS), "of them kept", len(kept), "gloss", len(GLOSS), "verbs", len(VERBS), "new keys", len(set(GLOSS) - old), "->", PKG)
    return PKG

LATE_NEW, LATE_GLOSS = [], []   # the NEW and GLOSS_HERE dictionaries of the chapters after KEPT (the driver fills them)
def _tidy(S):
    """the proverbs' finish does the same: a derived verb carries its own form's page and not the trilateral one; no segment opens on a bare mark"""
    DERIVED = {"form-ii-verbs", "form-iii-verbs", "form-iv-verbs", "form-v-verbs", "form-vi-verbs", "form-vii-verbs", "form-viii-verbs", "form-x-verbs", "rubai-babs"}
    for s in S:
        for t in s["tokens"]:
            if DERIVED & set(t.get("grammar", [])) and "thulathi-mujarrad-babs" in t["grammar"]: t["grammar"].remove("thulathi-mujarrad-babs")
            for x in t.get("segments", []): x["form"] = x["form"].lstrip("ًٌٍَُِّْ")
    return S

def T(full, lex, pos, g, ar, en, tr, p=None, pre=(), enc=None, s=None, spos=None, segs=None):
    """one token (khasais_common.X) — or with its segments given whole (`segs`: [(form, lex, pos), …]) for shapes X does not cut"""
    if segs:
        return tok(full, lex, pos, g, ar, en, tr, punct=p, segments=[seg(*x) for x in segs])
    return X(full, lex, pos, g, ar, en, tr, p=p, pre=pre, enc=enc, s=s, spos=spos)

def VW(full, lex, g, ar, en, tr, p=None, pre=None):
    """a past verb with the waw of the group (كَانُوا، زَهِدُوا): the house cut — stem + «ا» (pron-3mp); `pre` a fused وَ / فَ"""
    rest, segs = N(full), []
    if pre: segs.append((pre[0], pre[1], "conj")); rest = rest[len(pre[0]):]
    segs += [(rest[:-1], lex, "verb"), ("ا", "pron-3mp", "pron")]
    return T(full, lex, "verb", g, ar, en, tr, p=p, segs=segs)

def Q(toks, kind="hadith"):
    """the print's quotation marks «…» round a span (a quoted saying or the print's own marks round a name)"""
    toks[0]["quoteBefore"] = "«"; toks[-1]["quoteAfter"] = "»"
    if kind in ("hadith", "quran"): toks[0].setdefault("grammar", []).insert(0, "al-iqtibas-wal-tadmin")
    return toks

# ---- helpers shared by the chapter modules (from ch104/105, v359-S round 2) ------------------------------------------------
J = lambda s: "، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ " + s
D = {"raf": "مَرْفُوعٌ بِالضَّمَّةِ", "nasb": "مَنْصُوبٌ بِالْفَتْحَةِ", "jarr": "مَجْرُورٌ بِالْكَسْرَةِ"}
CE = {"raf": "raf'", "nasb": "nasb", "jarr": "jarr"}; CT = {"raf": "merfû", "nasb": "mansûb", "jarr": "mecrûr"}
def NA(full, lex, of, case, en, tr, p=None, g=()):
    return T(full, lex, "noun", ["naat-sifa", *g], "نَعْتٌ لِـ«" + of + "» " + D[case] + ".", "An adjective of «" + en[0] + "», in " + CE[case] + ": «" + en[1] + "».", "«" + tr[0] + "»nin na'tı, " + CT[case] + ": «" + tr[1] + "».", p=p)
def MI(full, lex, en, tr, p=None, g=(), note=("", "", "")):
    return T(full, lex, "noun", ["idafa-definiteness", *g], "مُضَافٌ إِلَيْهِ مَجْرُورٌ بِالْكَسْرَةِ" + note[0] + ".", "The second term of the idafa, in jarr: «" + en + "»" + note[1] + ".", "Muzâfun ileyh, mecrûr: «" + tr + "»" + note[2] + ".", p=p)
def P_(full, lex="fi", en="in", tr="-de"):
    return T(full, lex, "prep", ["huruf-jarr"], "حَرْفُ جَرٍّ.", "A jarr letter: «" + en + "».", "Cer harfi: «" + tr + "».")
def MJ(full, lex, by, hang, en, tr, p=None, g=(), mudaf=False, enc=None, extra=("", "", "")):
    m = ("، مُضَافٌ", ", annexed", ", muzâf") if mudaf else ("", "", "")
    if enc:
        m = ("، مُضَافٌ، وَ" + PRON_AR.get(enc, enc) + " ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ" + extra[0], ", annexed to the pronoun" + extra[1], ", muzâf; zamir muzâfun ileyh" + extra[2])
    return T(full, lex, "noun", ["huruf-jarr", *g], "مَجْرُورٌ بِـ«" + by + "» وَعَلَامَةُ جَرِّهِ الْكَسْرَةُ" + m[0] + J(hang[0]) + ".", "In jarr after " + by + m[1] + " — the phrase hangs on " + hang[1] + ": «" + en + "».",
             "«" + tr[1] + "» ile mecrûr" + m[2] + " — câr-mecrûr " + hang[2] + " müteallik: «" + tr[0] + "».", p=p, enc=enc)
def JP(full, lex, enc, hang, who, en, tr, p=None):
    """a jarr letter with an attached pronoun, hanging on a verb"""
    return T(full, lex, "prep", ["huruf-jarr", "al-bariz-al-muttasil"], "حَرْفُ جَرٍّ، وَ" + PRON_AR.get(enc, enc) + " ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ جَرٍّ يَعُودُ عَلَى " + who[0] + J("بِـ«" + hang[0] + "»") + ".",
             "A jarr letter with «" + who[1] + "» — the phrase hangs on «" + hang[1] + "»: «" + en + "».", "Cer harfi; zamir (" + who[2] + ") mahallen mecrûr — câr-mecrûr «" + hang[2] + "»e müteallik: «" + tr + "».", p=p, enc=enc)

# ---- helpers for the chapters from 113 on (v371-N, round 3; appended — nothing above changed) -----------------------------
def ALLAH_J(p=None):
    """«اللهِ» the second term of an idafa (رَسُولِ اللهِ، بِنَصْرِ اللهِ)"""
    return T("اللهِ", "allah", "propn", ["idafa-definiteness"], "لَفْظُ الْجَلَالَةِ مُضَافٌ إِلَيْهِ مَجْرُورٌ بِالْكَسْرَةِ.",
             "The name of Allah, the second term of the idafa, in jarr.", "Lafza-i celâl, muzâfun ileyh, mecrûr.", p=p)
SIGN_AR = {"raf": "مَرْفُوعٌ بِالضَّمَّةِ", "nasb": "مَنْصُوبٌ بِالْفَتْحَةِ", "jarr": "مَجْرُورٌ بِالْكَسْرَةِ",
           "raf-waw": "مَرْفُوعٌ وَعَلَامَةُ رَفْعِهِ الْوَاوُ لِأَنَّهُ جَمْعُ مُذَكَّرٍ سَالِمٌ", "nasb-ya": "مَنْصُوبٌ وَعَلَامَةُ نَصْبِهِ الْيَاءُ لِأَنَّهُ جَمْعُ مُذَكَّرٍ سَالِمٌ",
           "jarr-ya": "مَجْرُورٌ وَعَلَامَةُ جَرِّهِ الْيَاءُ لِأَنَّهُ جَمْعُ مُذَكَّرٍ سَالِمٌ", "nasb-kasra": "مَنْصُوبٌ وَعَلَامَةُ نَصْبِهِ الْكَسْرَةُ لِأَنَّهُ جَمْعُ مُؤَنَّثٍ سَالِمٌ",
           "jarr-fatha": "مَجْرُورٌ وَعَلَامَةُ جَرِّهِ الْفَتْحَةُ نِيَابَةً عَنِ الْكَسْرَةِ لِأَنَّهُ مَمْنُوعٌ مِنَ الصَّرْفِ"}
SIGN_EN = {"raf": "raf'", "nasb": "nasb", "jarr": "jarr", "raf-waw": "raf' by the waw (a sound masculine plural)", "nasb-ya": "nasb by the ya (a sound masculine plural)",
           "jarr-ya": "jarr by the ya (a sound masculine plural)", "nasb-kasra": "nasb by the kasra (a sound feminine plural)", "jarr-fatha": "jarr by the fatha (a diptote)"}
SIGN_TR = {"raf": "merfû", "nasb": "mansûb", "jarr": "mecrûr", "raf-waw": "vâv ile merfû (cem-i müzekker-i sâlim)", "nasb-ya": "yâ ile mansûb (cem-i müzekker-i sâlim)",
           "jarr-ya": "yâ ile mecrûr (cem-i müzekker-i sâlim)", "nasb-kasra": "kesre ile mansûb (cem-i müennes-i sâlim)", "jarr-fatha": "fetha ile mecrûr (gayr-i munsarif)"}
def ATF(full, lex, of, case, en, tr, p=None, g=(), mudaf=False, enc=None, note=("", "", ""), conj=("wa", "الْوَاوُ عَاطِفَةٌ", "The waw conjoins", "Vâv atıf")):
    """a noun conjoined by a fused وَ (or فَ / ثُمَّ given in `conj`) to «of», with its case sign; `mudaf` / `enc` as in MJ"""
    k, car, cen, ctr = conj
    stem = N(full)[2:] if k in ("wa", "fa") else N(full)
    m = ("", "", "")
    if mudaf: m = ("، مُضَافٌ", ", annexed", ", muzâf")
    if enc: m = ("، مُضَافٌ، وَ" + PRON_AR.get(enc, enc) + " ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ", ", annexed to the pronoun", ", muzâf; zamir muzâfun ileyh")
    return T(full, lex, "noun", ["atf-nasaq", *g], car + "، وَ" + stem + " مَعْطُوفٌ عَلَى «" + of[0] + "» " + SIGN_AR[case] + m[0] + note[0] + ".",
             cen + "; «" + en + "» is conjoined to «" + of[1] + "», in " + SIGN_EN[case] + m[1] + note[1] + ".",
             ctr + "; «" + tr + "» «" + of[2] + "»e ma'tûf, " + SIGN_TR[case] + m[2] + note[2] + ".", p=p, pre=(k,) if k in ("wa", "fa") else (), enc=enc)
def NA2(full, lex, of, case, en, tr, p=None, g=()):
    """an adjective with any case sign of SIGN_AR (NA with the plural and diptote signs)"""
    return T(full, lex, "noun", ["naat-sifa", *g], "نَعْتٌ لِـ«" + of + "» " + SIGN_AR[case] + ".", "An adjective of «" + en[0] + "», in " + SIGN_EN[case] + ": «" + en[1] + "».",
             "«" + tr[0] + "»nin na'tı, " + SIGN_TR[case] + ": «" + tr[1] + "».", p=p)
