"""stories365b_common — the kit of the v365-S2 middle-length stories (tag `stories365b`): one received account each for Levels 4, 5, 6,
from «العقد الفريد» لابن عبد ربه (ids `iqd-*`) and «الكامل في اللغة والأدب» للمبرد (ids `kamil-*`), on the shelf «الْأَخْبَار وَالتَّرَاجِم».

It is the Ṭabaqāt kit (`tabaqat_common`: the token DSL NOUN / VERB / PART / PREPT / PRON_J …, the house wordings) with three changes:
  * `finish()` is the Khaṣāʾiṣ finish with the sibling prefixes `iqd-` / `kamil-` (a key a sibling package of this wave coined may be reused by
    its sibling for the same lemma; any other holder of a NEW key stops the write — a key is a global claim);
  * `manifest()` names the book (BOOKS), its volume and printed page and its Shamela page, and declares the e-text's own scattered marks;
  * `save_passage()` writes the exact passage first as research/sources/<slug>-src.txt (verbatim from the book's source file, which
    tools/authoring/stories365b_src.py builds from the cached Shamela pages).
RULES (v333, carried): never retold, re-ordered or silently corrected; every vowel ours and declared; an uncertain vowel left UNWRITTEN and
listed «for the hoca»; honorifics are tokens as the text writes them.
"""
import inspect, pathlib, sys, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import khasais_common as _kc
import tabaqat_common as _tc
from tabaqat_common import *            # noqa: F401,F403
from tabaqat_common import ROOT, OUT_ROOT, N, PRE, SG, _wf, VOWEL_AR, VOWEL_EN, VOWEL_TR, REVIEW, LEVEL_NAME   # noqa: F401

_src = inspect.getsource(_kc.finish).replace('"khasais-"', '("iqd-", "kamil-")').replace("Khaṣāʾiṣ reading", "v365-S2 package")
_ns = dict(_kc.__dict__); exec(compile(_src, __file__ + ":finish", "exec"), _ns); finish = _ns["finish"]

BOOKS = {
 "iqd": {"file": "al-iqd-al-farid-src.txt", "shamela": "23789",
   "ar": "«الْعِقْدُ الْفَرِيدُ» لِابْنِ عَبْدِ رَبِّهِ الْأَنْدَلُسِيِّ (ت ٣٢٨ هـ)، دَارُ الْكُتُبِ الْعِلْمِيَّةِ، بَيْرُوتُ، الطَّبْعَةُ الْأُولَى ١٤٠٤ هـ (الشَّامِلَةُ، الْكِتَابُ ٢٣٧٨٩)",
   "en": "«al-ʿIqd al-farīd» by Ibn ʿAbd Rabbih al-Andalusī (Abū ʿUmar Aḥmad ibn Muḥammad, d. 328 AH), Dār al-Kutub al-ʿIlmiyya, Beirut, 1st ed. 1404 AH, 8 vols (Shamela book 23789)",
   "tr": "İbn Abdirabbih el-Endelüsî'nin (Ebû Ömer Ahmed b. Muhammed, ö. 328) «el-İkdü'l-ferîd» adlı eseri (Dârü'l-Kütübi'l-İlmiyye, Beyrut, 1. bs. 1404, 8 cilt; Şâmile kitap 23789)"},
 "kamil": {"file": "al-kamil-al-mubarrad-src.txt", "shamela": "8505",
   "ar": "«الْكَامِلُ فِي اللُّغَةِ وَالْأَدَبِ» لِأَبِي الْعَبَّاسِ مُحَمَّدِ بْنِ يَزِيدَ الْمُبَرِّدِ (ت ٢٨٥ هـ)، بِتَحْقِيقِ مُحَمَّدٍ أَبِي الْفَضْلِ إِبْرَاهِيمَ، دَارُ الْفِكْرِ الْعَرَبِيِّ، الْقَاهِرَةُ، الطَّبْعَةُ الثَّالِثَةُ ١٤١٧ هـ / ١٩٩٧ م (الشَّامِلَةُ، الْكِتَابُ ٨٥٠٥)",
   "en": "«al-Kāmil fī al-lugha wa-al-adab» by Abū al-ʿAbbās Muḥammad ibn Yazīd al-Mubarrad (d. 285 AH), ed. Muḥammad Abū al-Faḍl Ibrāhīm, Dār al-Fikr al-ʿArabī, Cairo, 3rd ed. 1417 AH / 1997, 4 vols (Shamela book 8505)",
   "tr": "Müberred'in (Ebü'l-Abbas Muhammed b. Yezîd, ö. 285) «el-Kâmil fi'l-luga ve'l-edeb» adlı eseri (thk. Muhammed Ebü'l-Fazl İbrâhim, Dârü'l-Fikri'l-Arabî, Kahire, 3. bs. 1417/1997, 4 cilt; Şâmile kitap 8505)"},
}
MARKS_EN = "The e-text sets a few shaddas of its own; where one falls on its letter the token keeps it, and where it falls on another letter the token follows the grammar and the place is listed for the scholar. "
MARKS_TR = "Elektronik metin kendi başına birkaç şedde koyar; doğru harfteyse kelimede korunur, başka bir harfteyse kelime nahve uyar ve yer hocaya bırakılanlarda gösterilir. "
MARKS_AR = "وَفِي النَّصِّ الْإِلِكْتُرُونِيِّ شَدَّاتٌ قَلِيلَةٌ مِنْ وَضْعِهِ: مَا وَقَعَ مِنْهَا عَلَى حَرْفِهِ أُبْقِيَ، وَمَا وَقَعَ عَلَى غَيْرِ حَرْفِهِ ذُكِرَ لِلْعَالِمِ الْمُرَاجِعِ. "

def manifest(SLUG, level, title, subtitle, book, where_en, where_tr, where_ar, span_en, span_tr, span_ar, kept=(), hoca=(), left_en="", left_tr="",
             left_ar="", extra_en="", extra_tr="", extra_ar="", published="2026-11-30"):
    """the RECEIVED-text attribution in three languages: the book, volume, printed page and Shamela page, the span, the short attribution
    kept, the vowelling declared ours, NO correction, what is kept as printed, what is left out between the spans, the points for the hoca"""
    B = BOOKS[book]
    kept_ar = ("وَأُبْقِيَ كَمَا هُوَ فِي النَّصِّ: " + "؛ ".join(k[0] for k in kept) + ". ") if kept else ""
    kept_en = ("KEPT AS PRINTED: " + "; ".join(k[1] for k in kept) + ". ") if kept else ""
    kept_tr = ("BASKIDAKİ GİBİ BIRAKILANLAR: " + "; ".join(k[2] for k in kept) + ". ") if kept else ""
    lf_ar = ("وَمَا تُرِكَ: " + left_ar + ". ") if left_ar else ""
    lf_en = ("LEFT OUT (between or around the spans): " + left_en + ". ") if left_en else ""
    lf_tr = ("ALINMAYANLAR (parçaların arasında veya çevresinde): " + left_tr + ". ") if left_tr else ""
    hz_en = "LEFT FOR THE SCHOLAR: " + "; ".join(h[0] for h in hoca) + ". " if hoca else ""
    hz_tr = "HOCAYA BIRAKILANLAR: " + "; ".join(h[1] for h in hoca) + ". " if hoca else ""
    hz_ar = "وَتُرِكَ لِلْعَالِمِ الْمُرَاجِعِ " + str(len(hoca)) + " مَوَاضِعَ مَذْكُورَةٌ فِي الْإِنْكِلِيزِيَّةِ وَالتُّرْكِيَّةِ. " if hoca else ""
    return {
     "id": SLUG, "storyGroup": SLUG, "title": title, "subtitle": subtitle,
     "level": level, "levelName": LEVEL_NAME[level], "version": "0.1.0", "published": published, "access": "free",
     "attribution": {
      "ar": "نَصٌّ مَنْقُولٌ بِلَفْظِهِ مِنْ " + B["ar"] + "، " + where_ar + ": " + span_ar + ". وَالْإِسْنَادُ مَذْكُورٌ كَمَا هُوَ فِي الْكِتَابِ. " + VOWEL_AR + MARKS_AR
            + "وَلَمْ يُصَحَّحْ فِي النَّصِّ شَيْءٌ. " + kept_ar + lf_ar + extra_ar + hz_ar
            + "وَالتَّرْجَمَتَانِ الْإِنْكِلِيزِيَّةُ وَالتُّرْكِيَّةُ وَالْإِعْرَابُ مِنْ عَمَلِنَا، وَالنَّصُّ كُلُّهُ يَنْتَظِرُ مُرَاجَعَةَ عَالِمٍ.",
      "en": "The RECEIVED text, verbatim, from " + B["en"] + ", " + where_en + ": " + span_en + ". The exact passage is in research/sources/" + SLUG
            + "-src.txt (from research/sources/" + B["file"] + "). The isnād is kept as the book gives it. " + VOWEL_EN + MARKS_EN
            + "NO correction was made to the text. " + kept_en + lf_en + extra_en + hz_en
            + "The English and Turkish translations and every iʿrāb line are ours; the whole awaits a scholar's review.",
      "tr": "LAFZIYLA AKTARILAN metin: " + B["tr"] + ", " + where_tr + ": " + span_tr + ". Pasajın aynısı research/sources/" + SLUG
            + "-src.txt dosyasındadır (research/sources/" + B["file"] + " dosyasından). İsnad kitapta olduğu gibi korunmuştur. " + VOWEL_TR + MARKS_TR
            + "Metinde HİÇBİR düzeltme yapılmamıştır. " + kept_tr + lf_tr + extra_tr + hz_tr
            + "İngilizce ve Türkçe tercümeler ile bütün i'râb satırları bize aittir; metnin tamamı bir âlimin incelemesini beklemektedir.",
      "reviewStatus": REVIEW,
     },
    }

def _matn(book):
    """the book file's matn per Shamela page (hashiya out)"""
    out, cur, keep = {}, None, False
    for l in (ROOT / "research/sources" / BOOKS[book]["file"]).read_text(encoding="utf-8").split("\n"):
        m = re.match(r"=== p\. (\d+) ", l)
        if m: cur = int(m.group(1)); out[cur] = []; keep = True; continue
        if l == "--- hashiya ---": keep = False; continue
        if keep and cur is not None: out[cur].append(l)
    return {p: "\n".join(v) for p, v in out.items()}

def save_passage(SLUG, book, spans, head):
    """spans: [(page, first words, last words)] — each span cut verbatim out of the book file's matn (it may run onto the next page) and
    written to research/sources/<SLUG>-src.txt under a provenance header; returns the spans' text"""
    M = _matn(book); pages = sorted(M); out = []
    for p, a, b in spans:
        run = "\n".join(M[q] for q in pages if q >= p)
        i = run.index(a); j = run.index(b, i) + len(b)
        out.append(run[i:j])
    body = ("\n…\n").join(out)
    (ROOT / "research/sources" / (SLUG + "-src.txt")).write_text(head.rstrip("\n") + "\n\n" + body + "\n", encoding="utf-8")
    return out

def letters_guard(SLUG, CHAPS):
    """every sentence's letters (harakāt, punctuation and spaces off; أ إ آ ٱ → ا, ى → ي, ة → ه, ؤ → و, ئ → ي) inside the saved passage"""
    def fold(s):
        s = N(s); s = re.sub("[ً-ْٰـ]", "", s); s = re.sub("[أإآٱ]", "ا", s)
        return re.sub("[^ء-ي]", "", s.replace("ى", "ي").replace("ة", "ه").replace("ؤ", "و").replace("ئ", "ي"))
    src = fold((ROOT / "research/sources" / (SLUG + "-src.txt")).read_text(encoding="utf-8").split("\n\n", 1)[1])
    bad = [s["id"] for S in CHAPS for s in S if fold("".join(t["surface"]["full"] for t in s["tokens"])) not in src]
    assert not bad, ("letters not the book's", SLUG, bad)

def PARADIGM_FROM(key, letters, note=None, **override):
    """a new verb's paradigm from a stored one of the same bāb and class: the radicals are put in their seats in the CELLS only (the bāb,
    wazn and note labels are the model's / ours, never letter-swapped — FROM_PARADIGM swaps the whole entry); `override` replaces cells
    the model's class does not share (e.g. أَخَذَ's irregular amr خُذْ)"""
    import json as _j
    for f in sorted((ROOT / "content/samples").glob("*/morphology.json")):
        v = _j.loads(f.read_text(encoding="utf-8")).get("verbs", {})
        if key in v:
            tr = str.maketrans(letters); out = {}
            for k, x in v[key].items():
                if k in ("bab", "wazn", "note"): out[k] = x
                else: out[k] = _j.loads(_j.dumps(x, ensure_ascii=False).translate(tr))
            out.pop("note", None)
            if note: out["note"] = note
            out.update(override)
            return out
    raise KeyError(key)

# two verb kinds the Ṭabaqāt table lacks (appended in memory only; tabaqat_common is not edited): the passive present in raf' (its hidden pronoun
# is then the DEPUTY doer — VERB() switches the wording for kinds beginning with «p»), and the weak-final present in jazm by the dropped letter
_tc.VK["pu"] = ("فِعْلٌ مُضَارِعٌ مَبْنِيٌّ لِلْمَجْهُولِ مَرْفُوعٌ لِتَجَرُّدِهِ مِنَ النَّاصِبِ وَالْجَازِمِ وَعَلَامَةُ رَفْعِهِ الضَّمَّةُ", "A present verb in the passive, in raf' (nothing puts it in nasb or jazm), by the ḍamma",
                "Meçhul muzâri, nâsıb ve câzimden uzak olduğu için damme ile merfû")
_tc.VK["uj-ilal"] = ("فِعْلٌ مُضَارِعٌ مَجْزُومٌ وَعَلَامَةُ جَزْمِهِ حَذْفُ حَرْفِ الْعِلَّةِ (الْأَلِفِ) مِنْ آخِرِهِ", "A present verb in jazm, shown by the weak letter (the alif) dropped from its end",
                     "Meczûm muzâri; cezm alâmeti sonundaki illet harfinin (elif) düşmesi")

def CELLS(e, fn):
    """apply fn to every cell of a paradigm (bāb / wazn / note untouched) — for the assimilations a letter swap cannot see
    (مَتَتْتُ → مَتَتُّ, سَمِنْنَ → سَمِنَّ: the swapped radical meets a suffix of the same letter)"""
    import json as _j, unicodedata as _u
    out = {}
    for k, x in e.items():
        out[k] = x if k in ("bab", "wazn", "note") else _j.loads(_u.normalize("NFC", fn(_u.normalize("NFC", _j.dumps(x, ensure_ascii=False)))))
    return out
