"""What a verb means where it stands (v492-FIL): «yardım etti», «did not help», not only «yardım etmek». The Python twin of ``Mana492`` in prototype/reader.html;
both read content/rules/mana492.json and qissa_core/tests/fixtures/mana492.json holds them to the same answers.

``of(token, sentence, i, entry)`` -> {tr, en, sure, kind, why, ...} or None. Three witnesses, all of them written by an author, none of them guessed:
  the form    the vowels of the word and its authored iʿrāb line give the tense, the voice, the person and what governs it;
  the gloss   the dictionary's infinitive gives the stem; Turkish and English endings are put on by rule;
  the line    the sentence's own translation says which sense («gelmek; (bâ ile) getirmek») and which of the presents («ediyor», «eder»), and it has a veto:
              where it speaks of another tense or of the opposite, nothing is said.
Silent means: the caller shows the dictionary form, as before. Standard library only.
"""
import json
import re
from pathlib import Path

FILE = Path(__file__).resolve().parent.parent / "content/rules/mana492.json"
_D = None


def data():
    global _D
    if _D is None:
        _D = json.loads(FILE.read_text(encoding="utf-8"))
    return _D


# ── Arabic ────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
def bare(s):
    return re.sub("[\u064b-\u065f\u0670\u0640\u06d6-\u06ed]", "", s or "")


def neat(s):
    """one spelling for the eye of a rule: no tatwīl, the shadda before its vowel, waṣl as a plain alif"""
    s = re.sub("[\u0640\u06d6-\u06ed]", "", s or "").replace("\u0671", "ا")
    return re.sub("([\u064b-\u0650\u0652])\u0651", "\u0651\\1", s)


OBJ = re.compile("(?:هَ?ا|ه[ُِ]مَ?ا|ه[ُِ]م[ُْ]?|ه[ُِ]نَّ|ه[ُِ]?|كُمَ?ا|كُم[ُْ]?|كُنَّ|ك[َِ]?|نِيَ?|نَا)$")
_A, _U, _I, _N, _S = "\u064e", "\u064f", "\u0650", "\u0652", "\u0651"


def host(tok):
    """the verb with what hangs on its end, what stands in front of it cut off -> (string, [segments in front])"""
    seg = tok.get("segments") or []
    k = next((n for n, x in enumerate(seg) if x.get("lex") == tok.get("lex")), -1)
    full = neat((tok.get("surface") or {}).get("full") or "")
    front = seg[:k] if k > 0 else []
    if front:
        cut = "".join(neat(x.get("form") or "") for x in front)
        if full.startswith(cut):
            full = full[len(cut):]
        elif bare(full).startswith(bare(cut)):   # the letters agree, a vowel does not
            n, j = len(bare(cut)), 0
            while j < len(full) and (n > 0 or bare(full[j]) == ""):
                n -= 1 if bare(full[j]) else 0
                j += 1
            full = full[j:]
        else:
            return None, front
    return full, front


def loose(h, a, t, lemma):
    """a word without segments whose line names a letter in front of it: that letter cut off -> (string, [letters])"""
    out = []
    while h and len(out) < 2:
        c = h[0]
        name = {"و": "الواو", "ف": "الفاء", "ل": "اللام|لام", "س": "السين"}.get(c)
        if not name or not re.search(name, a) or (t == "mazi" and bare(lemma)[:1] == c) or (t == "mudari" and c in "يتأنآ"):
            break
        h = re.sub("^." + "[\u064b-\u0652]*", "", h)
        out.append(c)
    return h, out


def said(a):
    """the hidden doer the line names: 0 he · 3 she · 6 you · 12 I · 13 we"""
    m = re.search("تقدير[هة]\\s*[:ا]?\\s*[«\"(:]*\\s*(هو|هي|أنت|أنا|نحن)(?![ء-ي])", a)
    return {"هو": 0, "هي": 3, "أنت": 6, "أنا": 12, "نحن": 13}[m.group(1)] if m else None


def person(h, tense, a, lemma):
    """0 he 1 they two 2 they 3 she 4 they two f. 5 they f. 6 you 7 you two 8 you pl. 9 you f. 11 you f. pl. 12 I 13 we — or None where two readings are open"""
    s = said(a)
    e = h.rstrip()
    if tense == "mazi":
        if "نون النسوة" in bare(a) and e.endswith("نَا"):
            return 5        # طُلِينَا at the end of a line of verse: the alif only draws the vowel out
        o = OBJ.search(e)
        for x, had in ([(e[:o.start()], True)] if o and o.start() > 2 else []) + [(e, False)]:
            if had and o.group(0) == "نَا" and re.search("[" + _N + _S + "]$|[ِ]ي$", x) and (not re.search("تْ$", x) or bare(lemma)[-1:] == "ت" and not re.search("تَتْ$", x)):
                continue   # كَتَبْنَا: the nā is the doer
            p = _mazi(x, a, had)
            if p is not None:
                return p if s is None or s == p or (s == 0 and p == 0) else None
        return None
    if tense == "mudari":
        c = bare(e)[:1]
        o = OBJ.search(e)
        x = e[:o.start()] if o and o.start() > 2 and not re.search("[ِا]$|ي[ِ]?$", e[:o.start()][-1:] if o.group(0) == "نَا" else "") else e
        if re.search("نون التوكيد|نون توكيد", a):
            x = re.sub("(?:نَّ|نِّ|نْ|نَّا)$", "", x)
            if re.search(_U + "$", x):
                return {"ي": 2, "ت": 8}.get(c)
            if re.search(_I + "$", x):
                return 9 if c == "ت" else None
            if re.search("ا$", x):
                return None
            return {"أ": 12, "ا": 12, "ن": 13, "ي": 0}.get(c) if c != "ت" else (s if s in (3, 6) else None)
        plural = re.search("(?:ُون?َ?|َوْنَ?|ُوا|َوْا|َوُا|و[َُ]?ا)$", x)
        if plural and re.search("و$", x) and not re.search("واو الجماعة|الواو (?:ضمير|فاعل)|والواو|بثبوت النون|حذف النون|الأفعال الخمسة", a):
            plural = None                     # يَدْعُو, no plural
        if re.search("ُو$", x) and s is not None:
            plural = None
        if plural and (re.search("و[َُ]$", x) or re.search("ُونَ$", x) and bare(lemma)[-1:] == "ن" and not re.search("نون$", bare(x))):
            plural = None                     # أَنْ يَدْعُوَ, أَنْ يَكُونَ: the last letter of the verb itself
        if c == "ي":
            if s == 0:
                return 0
            if plural:
                return 2
            if re.search("َا(?:نِ)?$", x) and re.search("ألف الاثنين|والألف|الألف (?:ضمير|فاعل)|بثبوت النون|حذف النون|الأفعال الخمسة", a):
                return 1
            if re.search("نَ$", x) and re.search("نون النسوة|والنون (?:ضمير|فاعل)|مبني على السكون", a):
                return 5
            if re.search("بثبوت النون|حذف النون|واو الجماعة|ألف الاثنين|نون النسوة|الأفعال الخمسة", a):
                return 2 if re.search("واو الجماعة", a) else None
            return 0
        if c == "ت":
            if s in (3, 6):
                return s
            if plural:
                return 8
            if re.search("ياء المخاطبة", a) or re.search("ِينَ$", x) and re.search("بثبوت النون|الأفعال الخمسة", a):
                return 9
            if re.search("ِي$", x) and re.search("حذف النون|الأفعال الخمسة", a):
                return 9
            if re.search("نون النسوة", a) and re.search("نَ$", x) and not re.search("الغائبات|للغائب", a):
                return 11
            if re.search("بثبوت النون|حذف النون|ألف الاثنين|نون النسوة|الأفعال الخمسة|واو الجماعة|مبني على السكون", a):
                return None
            return 3 if re.search("هي(?![ء-ي])|الفاعل بعده|الفاعل ظاهر|فاعله بعده|وفاعله|التأنيث|للغائبة", a) else -3   # -3: «she» or «you», the line does not say
        if c in "أآإ" and s in (None, 12):
            return 12
        if c == "ن" and s in (None, 13):
            return 13
        return None
    if tense == "amr":
        o = OBJ.search(e)
        x = e[:o.start()] if o and o.start() > 1 else e
        if re.search("نون النسوة", a):
            return 11
        if re.search("ياء المخاطبة|والياء (?:ضمير|فاعل)", a):
            return 9
        if re.search("ألف الاثنين|والألف (?:ضمير|فاعل)", a):
            return 7
        if re.search("واو الجماعة|والواو (?:ضمير|فاعل)", a) or re.search("[ُو]وا$|َوْا$|ُوا$", x):
            return 8 if s is None else None
        if re.search("حذف النون", a):
            return 8 if re.search("و$", x) else None
        return 6 if s in (None, 6) else None
    return None


def _mazi(x, a, had):
    if re.search("تّ?ُمَا$", x):
        return 7
    if re.search("تّ?ُم[ُْ]?و?$", x):
        return 8
    if re.search("تّ?ُنَّ$", x):
        return 11
    if re.search("(?:" + _N + "|" + _S + "|ِي)نَا$|نَّا$", x):
        return 13
    if re.search("تّ?ُ$", x):
        return 12
    if re.search("(?:" + _N + "|ِي|ُو)تَ$|تَّ$", x):
        return 6
    if re.search("(?:" + _N + "|ِي|ُو)تِ$|تِّ$", x):
        return 9
    if re.search("ت[" + _N + _I + "]$", x) and not re.search("تاء الفاعل", a):
        return 3
    if re.search("تَا$", x) and re.search("ألف الاثنين|والألف", a) and not re.search("تاء الفاعل|للإشباع|للإطلاق", a):
        return 4
    if re.search("(?:ُو|َوْ|َوُ|ُّو)ا?$", x) and not re.search("و[" + _A + "]$", x):
        return 2
    if re.search("(?:" + _N + "|ِي)نَ$|نَّ$", x) and re.search("نون النسوة|النون (?:ضمير|فاعل)", a):
        return 5
    if re.search("َا$|يَا$", x) and re.search("ألف الاثنين|والألف (?:ضمير|فاعل|هي)|الألف (?:ضمير|فاعل)", a):
        return 1
    if re.search("نون النسوة|واو الجماعة|ألف الاثنين|ضمير متصل[^،.]*فاعل", a) and not had:
        return None
    if re.search("[" + _A + "]$|[اىآ]$", x):
        return 0
    return None


GOV = {"لم", "لما", "لن", "أن", "كي", "لكي", "حتى", "إن", "من", "مهما", "ألا", "أينما", "حيثما"}
COND = re.compile("^(?:و|ف|ل)?(?:إن|إذا|لو|لولا|من|ما|مهما|كلما|أينما|حيثما|إذما|متى|لئن|وإن|فإن|أيما)$")


def _root(h, entry):
    """do the strong letters of the entry's root stand in the word, in their order? قُلْ under قَلَّ is another verb"""
    R = bare(entry.get("root") or "").split()
    if len(R) != 3 or bare(entry.get("lemma")) in ("كان", "ادخر", "ائتم"):
        return True
    w, S, j = bare(h), [c for c in R if c not in "اويءأإؤئى"], 0
    if bare(entry.get("lemma")) == "ونى" and "نه" in w:
        return False    # نَهَاهُمْ
    if re.match("^.ا.$", bare(entry.get("lemma"))) and h[:1] == R[0] and h[1:4] == "َ" + R[2] + "َ":
        return False    # خَلَتْ is no خَالَتْ
    for c in w:
        if j < len(S) and c == S[j]:
            j += 1
    if len(S) > 1 and S[-1] == S[-2] and j == len(S) - 1:
        return S[-1] + _S in h
    return j == len(S)


def form(tok, toks, i, entry):
    """what the word and its line say of themselves: {t, v, p, m(ood), by(governor), neg, ctx} or a string that says why not"""
    a = bare((tok.get("irab") or {}).get("ar") or "")
    h, front = host(tok)
    if not h:
        return "front"
    lemma = neat((entry or {}).get("lemma") or "")
    cited = bool(re.search("محكي|قصد لفظه|على الحكاية|لفظ مراد", a))
    t = None
    m = re.search("فعل (ماض|مضارع|أمر|الأمر)", a) or re.search("(?:^|[،—] ?و?)(ماض|مضارع|أمر)(?= )", a.split("(")[0])
    if m and not (cited and m.start() > 60):
        t = {"ماض": "mazi", "مضارع": "mudari"}.get(m.group(1), "amr")
    if t is None and bare(lemma) == "ليس" and not cited:
        t = "mazi"
    ls = []
    if not front and t and not cited:
        h, ls = loose(h, a, t, lemma)
        if not h:
            return "front"
    if t == "mudari" and not cited and re.match("^أَ[تني][َُ]", h) and bare(lemma)[:1] != h[2]:
        h = h[2:]       # أَنَعْمَلُ: the asking hamza is no «I»
        if h[:1] == "ت" and said(a) is None:
            return "person"     # أَتُؤْمِنُ: you, or she?
    first = bare(h)[:1]
    if cited:   # a word quoted as a word: only its own vowels speak
        if t is None:
            k = h
            for _ in range(2):          # أَعْطَيْتُكَهُ: the pronouns off its end first
                o = OBJ.search(k)
                k = k[:o.start()] if o and o.start() > 4 else k
                if _ and o and o.start() > 4:
                    return "cited"      # two pronouns on one end: whose verb it is, is not read off
            if h == lemma.split(" ")[0]:
                t = "mazi"
            elif re.search("ْتُ$|ِيتُ$", k) and not re.search("تَ$", lemma):      # «أَعْطَيْتُ» is no present
                t = "mazi"
            elif first in "يتأن" and first and re.search(_U + "$", k):
                t = "mudari"
        if t is None:
            return "cited"
    if t is None:
        return "no tense"
    if not cited and not _root(h, entry):
        return "another verb"
    if t == "mudari" and first not in "يتأنآ":
        return "line and word differ"
    pas = bool(re.search("مبني للمجهول|للمجهول|لم يسم فاعله|مبني للمفعول|بني للمجهول", a.split("—")[0]))
    vow = re.match("^[ء-ي]" + _S + "?" + _U, h)
    # said after the dash, or only by «وَنَائِبُ الْفَاعِلِ»: the vowels must agree
    pas = pas or bool(re.search("للمجهول|ونائب (?:ال)?فاعل", a) and (vow or (t == "mazi" and re.match("^[ء-ي]" + _I + "ي", h))))
    if t == "mazi" and bool(vow) != pas and not re.match("^ا", h):
        # قُلْتُ: a hollow verb's own ḍamma before a person's ending
        if pas or not re.match("^(?:.ا|آ).$", bare(lemma)) or not re.match("^[ء-ي]" + _U + "[ء-ي]" + _S + "?" + "[" + _N + _S + "]", h):
            if pas and re.match("^[ء-ي]" + _I, h):
                pass   # قِيلَ
            else:
                return "voice"
    if t == "mudari" and pas and not vow:
        return "voice"
    if t == "mudari" and not pas and vow and re.match("^[ء-ي]" + _U + "[ء-ي][" + _N + "]?[ء-ي]?" + _S + "?[" + _A + "]", h) and re.search("نائب", a):
        return "voice"
    p = person(h, t, a, lemma)
    if cited and p is None and t == "mudari":
        p = {"ي": 0, "أ": 12, "ن": 13, "ت": 3 if re.search("[ُىوي]$", h) else None}.get(first)
    if t == "mazi" and p in (1, 2, 4, 5) and i + 1 < len(toks) and re.match("(?:لفظ الجلالة،? ?)?(?:نائب )?(?:ال)?فاعل", bare((toks[i + 1].get("irab") or {}).get("ar"))):
        p = None        # its doer stands after it: such a verb is in the singular
    if p == -3:
        nx = bare((toks[i + 1].get("irab") or {}).get("ar") or "") if i + 1 < len(toks) else ""
        p = 3 if re.match("(?:نائب )?(?:ال)?فاعل|اسم «?(?:كان|تكون|تكن)", nx) else -3
    if p is None:
        return "person"
    f = {"t": t, "v": "pas" if pas else "act", "p": p, "m": "", "by": "", "neg": False, "cited": cited, "a": a}
    prev = [bare((x.get("surface") or {}).get("full") or "") for x in toks[:i]]
    pa = [bare((x.get("irab") or {}).get("ar") or "") for x in toks[:i]]
    w, wa = (prev[-1], pa[-1]) if prev else ("", "")
    fl = [bare(x.get("form") or "") for x in front] + ls
    ask = any(x.get("lex") == "hamza-istifham" for x in front)
    if re.match("^أ(?:لم|لا|ما|لن)$", w):
        w, ask = w[1:], True
    w = re.sub("^[وف](?=(?:لم|لن|لا|ما|لما|قد|سوف|كي|لكي|أن|ألا|أفلا)$)", "", w)
    if cited:
        if t == "mudari" and not re.search("[" + _U + "ويىا]$|ن[" + _A + _I + "]$", h):
            return "cited mood"
        if w in ("لم", "لن", "لا", "ما", "لما", "قد", "سوف", "لو", "ولو", "فلو", "إذا"):
            return "cited after a particle"
        return f
    dua = bool(re.search("دعاء|الدعاء|دعائي", a))
    if t == "mazi":
        root = bare(lemma)
        nx = " ".join(bare((x.get("surface") or {}).get("full") or "") for x in toks[i + 1:i + 4])
        if dua:
            f["by"] = "dua"
        elif root in ("صلى", "رضي", "رحم", "عز", "جل", "كرم") and p == 0 and re.match("الله(?: تعالى)?(?: |$)", nx) and (root in ("رحم", "كرم") or re.search("(?:^| )(?:علي|عن)", nx)) or root == "سلم" and _S in neat(lemma) and "صلى" in [bare(re.sub("^و", "", x)) for x in prev[-10:]]:
            f["by"] = "dua?"
        if w == "ما":
            if re.search("ناف|نفي", wa):
                f["neg"], f["by"] = True, "ما"
            elif not re.search("موصول|مصدري|شرط|استفهام|كاف", wa):
                return "ما"
        elif w in ("لا", "أن", "ألا", "هلا") and not (w == "أن" and dua):        # «أَنْ غَضِبَ اللهُ عَلَيْهَا» is a duʿāʾ of its own
            return w
        elif w == "قد":
            f["by"] = f["by"] or "قد"
    elif t == "mudari":
        seg = a
        if re.search("نون التوكيد|نون توكيد", seg):
            f["m"] = "tawkid"
        elif re.search("مجزوم|جزم", seg) and not re.search("مرفوع", seg.split("،")[0]):
            f["m"] = "jazm"
        elif re.search("منصوب", seg) and not re.search("مرفوع", seg.split("—")[0]):
            f["m"] = "nasb"
        elif re.search("مرفوع|ثبوت النون|تجرده", seg) or p in (5, 11):
            f["m"] = "raf"
        elif w not in GOV and not fl[-1:] == ["ل"] and re.search("[" + _U + "ويى]$|ن[" + _A + _I + "]$", re.sub(OBJ.pattern, "", h) if OBJ.search(h) else h):
            f["m"] = "raf"
        else:
            return "mood"
        neg_w = re.search("ناف|نفي", wa)
        if f["m"] == "jazm":
            if w in ("لم",):
                f["by"], f["neg"] = "لم", True
            elif w == "لما":
                f["by"], f["neg"] = "لما", True
            elif w == "لا" and re.search("ناه|نهي|الناهية", wa + seg):
                f["by"], f["neg"] = "نهي", True
            elif any(x.get("lex") == "lam-amr" for x in front) or re.search("لام الأمر|بلام الأمر|بلام أمر", seg):
                f["by"] = "لام"
            elif re.search("شرط|جواب|الطلب", seg):
                f["by"] = "شرط"
            else:
                return "jazm"
        elif f["m"] == "nasb":
            if re.search("معطوف", seg):
                return "nasb by ʿaṭf"
            if w == "لن":
                f["by"], f["neg"] = "لن", True
            elif w in ("كي", "لكي") or any(x in ("ل", "لِ") for x in fl):
                if re.search("الجحود|جحود", seg):
                    return "jahd"
                f["by"] = "كي"
            elif w == "أن" and _S in neat(toks[i - 1]["surface"]["full"]):
                return "nasb"       # after أَنَّ there stands no verb: a noun taken for one
            elif w == "أن" or (w in ("ألا", "لا") and re.search("ناف|نفي|أن", wa) and not re.search("حتى", seg) and prev[-2:-1] != ["حتى"]):
                f["by"], f["neg"] = "أن", w != "أن"
            else:
                return "nasb"
        elif f["m"] == "raf":
            if w in ("لا", "ما", "أفلا", "ألا"):
                if w in ("لا", "ما") and (neg_w or re.search("لا النافية|ما النافية", seg)):
                    f["by"], f["neg"] = w, True
                elif w == "ما" and re.search("موصول|مصدري|استفهام|كاف|شرط", wa):
                    pass
                else:
                    return "لا/ما"
            elif w == "سوف" or any(x == "س" for x in fl):
                f["by"] = "س"
            elif w in ("لم", "لن") and p in (5, 11):       # لَنْ يَنْصُرْنَ: built, so its line has no «مَنْصُوبٌ»
                f["by"], f["neg"] = w, True
            elif w in ("أن", "كي", "لكي", "حتى") and p in (5, 11):
                return "nasb"
            elif w == "قد":
                return "قد"
            if not f["by"] or f["neg"]:
                k = _kana(tok, toks, i, a)
                if k == "?":
                    return "a sister of kāna"
                if k:
                    f["by"] = "كان"
        elif f["m"] == "tawkid":
            if w == "لا" and re.search("ناه|نهي", wa + seg):
                f["by"], f["neg"] = "نهي", True
            elif any(x == "ل" for x in fl):
                f["by"] = "س"
            else:
                return "tawkid"
        if ask and f["by"] in ("لم",):
            f["ask"] = True
    f["has"] = any(re.search("خبر", y) and re.search("مقدم|تقدم", y) and not re.search("المبتد", y) for y in [bare((x.get("irab") or {}).get("ar") or "") for x in toks[i + 1:i + 3]])
    f["yok"] = 2 if f["has"] else _far(toks, i)
    f["ctx"] = _ctx(a, toks, i)
    return f


def _far(toks, i):
    """(ogr-076) laysa, then a preposition or a ẓarf, and only then its noun: «لَيْسَ عَلَيْكُمْ جُنَاحٌ» is «yok»; the bāʾ of «لَيْسَ بِكَافِرٍ» stands on the khabar and is only «değil»"""
    y = [bare((x.get("irab") or {}).get("ar") or "") for x in toks[i + 1:i + 7]]
    if not y or not re.match("^(?:«[^»]*» )?(?:(?:ال)?[ء-ي]+ )?حرف جر|^ظرف|^جار ومجرور", y[0]) or re.match("^الباء", y[0]):
        return 0
    end = next((n for n, x in enumerate(y) if n and re.match("^الواو|^فعل ماض (?:ناقص|جامد)", x)), len(y))      # its noun stands in its own clause: «لَيْسَ كَوُجُوهِ خَلْقِهِ وَهُوَ خَالِقُ …» has none
    return 2 if any(re.search("اسم «?(?:كان|ليس)", x) for x in y[1:end]) else 0 if re.match("^الكاف", y[0]) else 1


BI = {"أتى", "جاء", "ذهب", "رجع", "عاد", "مضى", "قام"}   # with bāʾ «to come» is «to bring»: said only where the line itself uses the sense shown


def _bi(toks, i):
    for x in toks[i + 1:i + 4]:
        if x.get("pos") == "verb":
            return False
        g = x.get("segments") or []
        if (g and bare(g[0].get("form")) == "ب") or re.match("^(?:حرف جر،? ?)?(?:ال)?باء|^جار ومجرور[^،.]*الباء", bare((x.get("irab") or {}).get("ar"))):
            return True
    return False


def _ctx(a, toks, i):
    """does the verb stand in an if-sentence? «لَمَّا» is no if: what follows it has happened"""
    own = re.search("شرط|جواب (?:إن|إذا|لو|من|الطلب|«)|جواب|محل جزم", a)
    near, d = None, 0
    for x in reversed(toks[:i]):
        d += 1
        w, y = bare((x.get("surface") or {}).get("full") or ""), bare((x.get("irab") or {}).get("ar") or "")
        if d > 14 or re.search("[.:؛!؟]", x.get("punctAfter") or ""):
            break
        if re.match("^(?:و|ف)?لما$", w):
            return False
        if re.search("ناسخ|مشبه|توكيد ونصب|حرف نصب|موصول|استفهام", y):
            continue
        if re.match("^[وف]?إذا$", w) and not re.search("مفاجأ|فجائ", y) or (COND.match(w) and re.search("شرط|لما يستقبل|امتناع|جازم|وصلي", y)) or (re.search("شرط", y) and not re.search("جواب|فعل ", y)):
            near = w
            break
    if re.match("^(?:و|ف)?لو", near or "") or (own and re.search("(?:^|[^ء-ي])لو(?![ء-ي])", a)):
        return "law"       # «if … had»: Turkish -sAydI, English a past; no form of ours
    return bool(near) or bool(own)


KANA_LEX = re.compile("^ك[اُ]?ا?ن")


def _kana(tok, toks, i, a):
    """is this present the khabar of a kāna in the past? «yes» only where the word's own line says so; «?» for its sisters"""
    m = re.search("خبر (?:ثان )?(?:ل)?[«(]?\\s*(كان[وتا]?ا?|كنت|كنا|كنتم|كانت|كانوا|كن|صار|أصبح|ليس|زال|كاد|ظل|بات|أمسى|جعل|طفق|أخذ|عسى|ما زال|يزال|يكون|يكن|تكن|تكون|أضحى|دام|أوشك|شرع)", a)
    if m is None:
        # the line may only say «khabar»: the kāna is then the nearest verb before it
        if not re.search("محل نصب،? ?خبر|خبرها?،? في محل نصب|في محل نصب خبر", a):
            return ""
        for x in reversed(toks[:i]):
            if x.get("pos") == "verb":
                return "كان" if x.get("lex") == "kana" and re.search("فعل ماض", bare((x.get("irab") or {}).get("ar") or "")) else "?"
        return "?"
    if not re.match("ك(?:ان|ن)", m.group(1)) or m.group(1) == "كاد":
        return "?"
    for x in reversed(toks[:i]):
        if x.get("lex") == "kana":
            xa = bare((x.get("irab") or {}).get("ar") or "")
            return "كان" if re.search("فعل ماض", xa) and not re.search("شرط", xa) else "?"
    return "?"


# ── the dictionary's infinitives ──────────────────────────────────────────────────────────────────────────────────────────────────────────
def pieces(t):
    """[(group, text)]: cut at ; and , and / and a dash, never inside brackets or «»"""
    out, cur, depth, g = [], "", 0, 0
    for j, c in enumerate(t or ""):
        if c in "(«[":
            depth += 1
        if c in ")»]":
            depth -= 1
        if depth <= 0 and (c in ";,/" or (c in "—–:=" and cur.strip())):
            out.append((g, cur))
            cur = ""
            if c in ";—–:=":
                g += 1
            if c in "—–:=":
                break
            continue
        cur += c
    out.append((g, cur))
    return out


def senses(entry, lang):
    """[{g, s(tem), pas, need, alt}] — s is «yardım et» / «go out»; need: a sense that holds only with a preposition; pas: only for the passive"""
    out = []
    for g, raw in pieces(((entry or {}).get("gloss") or {}).get(lang) or ""):
        lead = " ".join(re.findall("^\\s*((?:\\([^)]*\\)\\s*)+)", raw))
        s = re.sub("\\s+", " ", re.sub("\\([^)]*\\)", " ", raw)).strip()
        if lang == "tr":
            m = re.match("^([a-zçğıöşüâîûāīūA-ZÇĞİÖŞÜ'’ -]*?[a-zçğıöşüâîû])(m[ea]k)$", s)
            if not m or re.search("(?:^| )(?:birbirine|yahut|veya|ya da)(?: |$)", s):
                continue
            x = {"g": g, "s": m.group(1).strip(), "alt": False}
            if x["s"].split(" ")[-1] in ("", "m"):
                continue
        else:
            m = re.match("^(to )?([a-zA-Zāīūēōḥṣḍṭẓʿʾ' -]+)$", s)
            if not m or (not m.group(1) and not out):
                continue
            x = {"g": g, "s": m.group(2).strip(), "alt": not m.group(1)}
            if x["s"].split(" ")[0] in data()["nov"] or (re.search(" (?:and|or) ", x["s"]) and not re.match("be |.*(?:to and fro|ease and|tanwīn)", x["s"])):
                continue   # no verb in front, or two verbs of which only one would move
            if re.search("(?:^| )(?:someone|something|one)$", x["s"]):
                x["s"] = re.sub(" (?:someone|something|one)$", "", x["s"])
        x["pas"] = bool(re.search("meçhul|passive", lead))
        # «(burada)» is one story's sense; «to subsist (بِ: in)» holds with that preposition
        x["need"] = bool(re.search("ile|with|[ء-ي]|burada|here", lead) or re.search("\\([ء-ي][ًٌٍَُِّْ]*\\s*:", raw)) and not x["pas"]
        x["nar"] = bool(lead or (lang == "en" and re.search("\\((?:coins?|a word)\\b", raw))) and not x["pas"]        # «(sikke) basmak», «(sözü) birine söylemek»: one object's sense
        out.append(x)
    return out


# ── Turkish ───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
def low(s):
    return (s or "").replace("İ", "i").replace("I", "ı").lower()


V = "aeıioöuüâîû"


def _last(s):
    return next((c for c in reversed(s) if c in V), "e")


def _hi(s):
    v = _last(s)
    return "ı" if v in "aıâ" else "u" if v in "ouû" else "ü" if v in "öü" else "i"


def _ha(s):
    return "a" if _last(s) in "aıouâû" else "e"


def add(s, tpl):
    """the ending on the stem: A, I, D follow the vowel and the consonant before them; (y) stands only after a vowel; ? drops the vowel after one"""
    if tpl.startswith("(y)"):
        s, tpl = s + ("y" if s[-1] in V else ""), tpl[3:]
    for c in tpl:
        s += _ha(s) if c == "A" else _hi(s) if c == "I" else ("t" if s[-1] in "fstkçşhp" else "d") if c == "D" else c
    return s


class Tr:
    """the forms of one Turkish verb; `s` may be several words, only the last one moves"""

    def __init__(self, stem, pas=False, cant=False):
        self.cant = cant        # (ogr-081) «bulamadı», not «bulmadı»
        w = stem.split(" ")
        self.pre, self.w = (" ".join(w[:-1]) + " ") if len(w) > 1 else "", w[-1]
        D = data()
        self.soft = self.w in ("et", "git", "güt", "tat", "dit") or self.w in D["et"]
        self.no = bool(re.search("^.*[%s].*m[ae]$" % V, self.w))   # «kabul etmemek»: the dictionary's own «not»
        if self.no:
            self.w = self.w[:-2]
            self.soft = self.w in ("et", "git") or self.w in D["et"]
        self.dead = pas and self.w == "ol"   # «mahsûs olmak» has no passive
        if pas:
            x = self.w
            if x in D["pas"]:
                x = D["pas"][x]
            elif x[-1] in V:
                x += "n"
            elif x[-1] == "l":
                x = add(x, "In")
            else:
                x = add(self.v(), "Il")
            self.w, self.soft = x, False

    def v(self):
        """the stem before a vowel"""
        if self.soft:
            return self.w[:-1] + "d"
        return self.w

    def y(self):
        return {"de": "di", "ye": "yi"}.get(self.w, self.v())

    def neg(self):
        return add(self.y(), "(y)AmA") if self.cant else add(self.w, "mA")

    def yor(self, neg=False):
        x = self.neg() if neg else self.y()
        if x[-1] in "ae":
            x = x[:-1]
            x = x + (_hi(x) if any(c in V for c in x) else "i")
        elif x[-1] not in V:
            x = add(x, "I")
        return x + "yor"

    def aor(self):
        x = self.v()
        if x[-1] in V:
            return x + "r"
        many = sum(c in V for c in x) > 1 and not (self.w in data()["et"])
        return add(x, "Ir" if many or (self.w in data()["ir"]) else "Ar")

    def say(self, kind, p=0, neg=False):
        if self.dead or (neg and self.no):
            return None
        neg = neg or self.no
        n = GROUP[p]   # 0 o · 2 onlar · 3 sen · 4 siz · 5 ben · 6 biz
        P1 = {0: "", 2: "lAr", 3: "n", 4: "nIz", 5: "m", 6: "k"}[n]          # after -di, -se
        P2 = {0: "", 2: "lAr", 3: "sIn", 4: "sInIz", 5: "Im", 6: "Iz"}[n]      # after -yor, -er, -ecek
        b = self.neg() if neg else self.w
        if kind in ("past", "notyet"):
            r = add(add(b, "DI"), P1)
            if kind == "notyet":
                return "henüz " + self.pre + r
        elif kind == "yor":
            r = add(self.yor(neg), P2)
        elif kind == "aor":
            if neg:
                r = {5: add(b, "m"), 6: add(b, "yIz")}.get(n) or add(b + "z", P2)
            else:
                r = add(self.aor(), P2)
        elif kind == "fut":
            x = add(b if neg else self.y(), "(y)AcAk")
            r = add(x[:-1] + "ğ", P2) if n in (5, 6) else add(x, P2)
        elif kind == "yordu":
            x = self.yor(neg)
            r = add(add(x, "lAr"), "DI") if n == 2 else add(add(x, "DI"), P1)
        elif kind == "aordu":
            x = b + "z" if neg else self.aor()
            r = add(add(x, "lAr"), "DI") if n == 2 else add(add(x, "DI"), P1)
        elif kind == "imp":
            r = b if n == 3 else add(b if neg else {"de": "de", "ye": "yi"}.get(self.w, self.v()), "(y)In") if n == 4 else None
        elif kind == "opt":
            r = {0: lambda: add(b, "sIn"), 2: lambda: add(b, "sInlAr"), 5: lambda: add(b if neg else self.y(), "(y)AyIm"), 6: lambda: add(b if neg else self.y(), "(y)AlIm")}.get(n, lambda: None)()
        elif kind == "cond":
            x = b + "z" if neg else self.aor()
            r = add(add(x, "lAr"), "sA") if n == 2 else add(add(x, "sA"), P1)
        elif kind == "irr":
            r = add(add(b, "sA"), P1)
        elif kind == "kay":
            r = add(b, "mAk") + " için"
        elif kind == "inf":
            r = add(b, "mAk")
        elif kind == "ownkay":    # (ogr-073) its doer is another: «bıraksın diye», «yardım etmesi»
            r = {3: lambda: add(b if neg else self.y(), "(y)AsIn"), 4: lambda: add(b if neg else self.y(), "(y)AsInIz")}.get(n, lambda: self.say("opt", p, neg and not self.no)[len(self.pre):])() + " diye"
        elif kind == "owninf":
            r = add(add(b, "mA"), {0: "sI", 2: "lArI", 3: "n", 4: "nIz", 5: "m", 6: "mIz"}[n])
        else:
            r = None
        return self.pre + r if r else None


_Y = "[ıiuü]"
_E = "[ae]"
_PER = "(?:%sm|%sz|s%sn(?:%sz)?|l%sr|m|n|k|n%sz)?" % (_Y, _Y, _Y, _Y, _E, _Y)
REST = [(k, re.compile("^(?:y?%sbil|y?%s(?=m%s|m%syor))?(?P<n>m%s|m%s(?=yor))?(?:%s)$" % (_E, _E, _E, _Y, _E, _Y, x))) for k, x in [
    ("past", "[dt]%s%s" % (_Y, _PER)),
    ("mis", "m%sş(?:t%s)?%s(?:t%sr)?" % (_Y, _Y, _PER, _Y)),
    ("yor", "y?%s?yor%s(?:dur)?" % (_Y, _PER)),
    ("yordu", "y?%s?yor(?:lar)?(?:d%s|muş)%s" % (_Y, _Y, _PER)),
    ("fut", "y?%sc%s[kğ]%s(?:t%sr)?" % (_E, _E, _PER, _Y)),
    ("opt", "s%sn(?:l%sr)?|y?%sy%sm|y?%sl%sm" % (_Y, _E, _E, _Y, _E, _Y)),
    ("cond", "(?:%s?r|z|m%sş|yor)?s%s%s" % ("[aeıiuü]", _Y, _E, _PER)),
    ("hyp", "(?:%s?r|z|m%sş|yor)?s%syd%s%s" % ("[aeıiuü]", _Y, _E, _Y, _PER)),
    ("imp", "|y?%sn(?:%sz)?" % (_Y, _Y)),
    ("oth", "(?:y?%sp|y?%sr%sk|y?%snc%s|%s?rken|yorken|y?%sn.*|d%s[ğk].*|m%s[ks].*|m%sy%s.*|y?%sc%sğ.*|m%ss%s.*|m%sd%sn|m%sş.*|m%sl%s.*|y?%s?ş.*|r%sk)" % (_Y, _E, _E, _Y, _E, _Y, _E, _Y, _E, _E, _E, _E, _E, _E, _Y, _E, _E, _Y, _E, _E, _Y, _E)),
]]
AOR = re.compile("^(?:y?%sbil)?(?:[aeıiuü]?r)%s$" % (_E, _PER))
AORN = re.compile("^(?:y?%s)?m%s(?:z%s|m|y%sz)$" % (_E, _E, _PER, _Y))
AORDU = re.compile("^(?:y?%sbil)?(?:[aeıiuü]?r|m%sz)(?:l%sr)?(?:d%s|m%sş)%s$" % (_E, _E, _E, _Y, _Y, _PER))


def who(kind, rest):
    """0 o · 2 onlar · 3 sen · 4 siz · 5 ben · 6 biz, read off the end of a finite form"""
    if re.search("l%sr(?:d%s|s%s)?$" % (_E, _Y, _E), rest):
        return 2
    if kind in ("past", "cond", "hyp", "yordu", "aordu"):
        return 4 if re.search("n%sz$" % _Y, rest) else 3 if re.search("n$", rest) else 5 if re.search("m$", rest) else 6 if re.search("k$", rest) else 0
    if kind == "opt":
        return 5 if re.search("m$", rest) and re.search("y%sm$" % _Y, rest) else 6 if re.search("l%sm$" % _Y, rest) else 0
    if kind == "imp":
        return 4 if rest.endswith("z") or re.search("n$", rest) else 3
    if kind == "oth":
        return 0
    return 4 if re.search("s%sn%sz$" % (_Y, _Y), rest) else 3 if re.search("s%sn$" % _Y, rest) else 6 if re.search("%sz$" % _Y, rest) else 5 if re.search("m$", rest) else 0


def kinds(rest):
    """what an ending can be: {(kind, negative, person)}"""
    out = set()
    if AOR.match(rest):
        out.add(("aor", False, who("aor", rest)))
    if AORN.match(rest):
        out.add(("aor", True, who("aor", rest)))
    if AORDU.match(rest):
        out.add(("aordu", bool(re.search("m%sz" % _E, rest)), who("aordu", rest)))
    for k, r in REST:
        m = r.match(rest)
        if m:
            out.add((k, bool(m.group("n")), who(k, rest)))
    return out


def words(t):
    return [x for x in re.split("[^a-zçğıöşüâîûāīūḥṣḍṭẓʿʾ'’-]+", low(t).replace("’", "'")) if x]


LIGHT = {"et", "ol", "kıl"}   # too light to be a witness without the word before them


def flat(s):
    return s.replace("â", "a").replace("î", "i").replace("û", "u").replace("ā", "a").replace("ī", "i").replace("ū", "u").replace("'", "")


def _rests(s, pas, tr):
    """what stands after the stem in every word of the line that carries it: [[rest, …], …]"""
    v = Tr(s, pas)
    pre = [flat(low(x)) for x in v.pre.split()]
    ws = [flat(x) for x in words(tr)]
    st = flat(low(v.w))
    var = {st: None}
    if v.soft:
        var[flat(low(v.v()))] = None
    if st in ("de", "ye"):
        var[st[0] + "i"] = "y"
    elif st[-1] in "ae":
        var[st[:-1]] = "yor"
    out = []
    for j, w in enumerate(ws):
        hit = []
        if w in ("yiyecek", "içecek", "giyecek", "yakacak"):
            continue   # food, drink, clothes, fuel: nouns
        for b, only in var.items():
            if w.startswith(b):
                rest = w[len(b):]
                if only == "yor" and not re.match("^%syor" % _Y, rest):
                    continue
                if only == "y" and not rest.startswith("y"):
                    continue
                hit.append(rest)
        if not hit:
            continue
        if pre:
            back = ws[max(0, j - 4):j]
            if not all(any(b.startswith(x[:max(3, len(x) - 1)]) for b in back) for x in pre[-1:]):
                continue
        elif st in LIGHT:
            continue
        out.append(hit)
    return out


def seen_tr(s, pas, tr):
    """does the line use this Turkish verb, and in which kinds"""
    out = {k for hit in _rests(s, pas, tr) for r in hit for k in kinds(r)}
    if [flat(x) for x in words(tr)].count("ne") > 1:   # «ne yaratır ne işitir»: the verb is bare, the sense is «not»
        out |= {(k, True, w) for k, n, w in out}
    return out


CANT = re.compile("^y?%sm(?:%s|%s(?=yor))" % (_E, _E, _Y))


def cannot(s, pas, tr):
    """(ogr-081) does the line say «bulamadı» of this very verb?"""
    return any(CANT.match(r) and any(n for k, n, w in kinds(r) if k != "oth") for hit in _rests(s, pas, tr) for r in hit)


NOM = {0: "s[ıi]", 2: "(?:l[ae]r|s)[ıi]", 3: "n(?![ıi]z)", 4: "n[ıi]z", 5: "m(?![ıi]z)", 6: "m[ıi]z"}


def another(s, pas, tr, p, kind):
    """(ogr-073) how the line says a verb after أَنْ or لِ: 1 «yardım etmesi», «bıraksın diye», it has a doer of its own · -1 «yıkmak» · 0 the line says neither"""
    own = re.compile("^(?:y?[ae]bil)?(?:m[ae])?m[ae]%s(?:$|[ıiaend])" % NOM[GROUP[p]])
    R = [r for hit in _rests(s, pas, tr) for r in hit]
    if any(own.match(r) for r in R) or kind == "kay" and "diye" in words(tr) and any(k == "opt" for r in R for k, n, w in kinds(r)):
        return 1
    return -1 if any(re.match("^(?:y?[ae]bil)?(?:m[ae])?m[ae](?:k|y[ıiae]$)", r) for r in R) else 0


def own_doer(f, toks, i):
    """(ogr-073) the doer of a verb after أَنْ or لِ is surely another than that of the verb it hangs on: 2 its own doer stands after it · 1 the persons differ · 0 nothing proves it"""
    if i + 1 < len(toks) and re.match("^(?:لفظ الجلالة،? ?)?(?:نائب )?(?:ال)?فاعل|^اسم «?(?:كان|يكون|تكون)", bare((toks[i + 1].get("irab") or {}).get("ar") or "")):
        return 2
    if f.get("open") or f["p"] == 0 and re.search("ُونِ$", neat(toks[i]["surface"]["full"])):
        return 0
    for j in range(i - 1, max(-1, i - 7), -1):
        x, z = toks[j], bare((toks[j - 1].get("surface") or {}).get("full")) if j else ""
        if re.search("[.!؟؛:]", x.get("punctAfter") or "") or re.match("^[وف]?ه[وي]$", bare((x.get("surface") or {}).get("full"))):
            return 0
        if x.get("pos") != "verb":
            continue
        a = bare((x.get("irab") or {}).get("ar") or "")
        m = re.search("فعل (ماض|مضارع|أمر|الأمر)", a)
        if re.match("^[وف]?ال(?:ذي|تي|ذين|لاتي|لذان|لتان)$", z) or any(re.match("^(?:الواو|الفاء)", bare((y.get("irab") or {}).get("ar") or "")) for y in toks[j + 1:i]):
            return 0        # a verb of a clause of its own is not the one أَنْ hangs on
        if x.get("lex") in data()["one"] or not m or re.search("للمجهول|نائب|محكي|معترضة", a):
            return 0
        t = {"ماض": "mazi", "مضارع": "mudari"}.get(m.group(1), "amr")
        h, front = host(x)
        if h and not front:
            h = loose(h, a, t, "")[0]
        p = person(h, t, a, "") if h else None
        side = {0: 0, 2: 0, 3: 1, 4: 1, 5: 2, 6: 2}
        return 1 if p is not None and p != -3 and side[GROUP[p]] != side[GROUP[f["p"]]] else 0
    return 0


# ── English ───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
def en_past(v):
    D = data()
    if v in D["en"]:
        return D["en"][v][0]
    if v.endswith("e"):
        return v + "d"
    if re.search("[^aeiou]y$", v):
        return v[:-1] + "ied"
    if v in D["dbl"] or re.search("^[^aeiou]*[aeiou][^aeiouwxy]$", v) or re.search("^qu[aeiou][^aeiouwxy]$", v):
        return v + v[-1] + "ed"
    return v + "ed"


def en_pp(v):
    return data()["en"][v][1] if v in data()["en"] else en_past(v)


def en_ing(v):
    if v in ("lie", "die", "tie", "vie"):
        return v[:-2] + "ying"
    if re.search("[^eoy]e$", v) and v != "be":
        return v[:-1] + "ing"
    if v in data()["dbl"] or v in ("begin", "forget", "beget", "beset") or re.search("^[^aeiou]*[aeiou][^aeiouwxy]$", v) or re.search("^qu[aeiou][^aeiouwxy]$", v):
        return v + v[-1] + "ing"
    return v + "ing"


def en_s(v):
    if v == "have":
        return "has"
    if re.search("(?:s|sh|ch|x|z|o)$", v):
        return v + "es"
    if re.search("[^aeiou]y$", v):
        return v[:-1] + "ies"
    return v + "s"


SELF = {0: "himself his", 3: "herself her", 12: "myself my", 13: "ourselves our", 1: "themselves their", 2: "themselves their", 4: "themselves their", 5: "themselves their"}


def en_say(s, kind, p=0, neg=False, pas=False, ing=False, cant=False, shown=False):
    if "one" in s:
        a, b = SELF.get(p, "yourself your").split(" ")
        s = re.sub("(^| )one's(?= |$)", "\\g<1>" + b, s.replace("oneself", a))
    w = s.split(" ")
    v, rest = w[0], (" " + " ".join(w[1:])) if len(w) > 1 else ""
    if pas:
        if v in ("be", "have", "lie", "stay"):
            return None
        rest = re.sub("^ (?:someone|something)(?= )", "", rest)
        v, rest = "be", " " + ("born" if v == "bear" and not rest else en_pp(v)) + rest
    sub = {0: "", 3: "", 1: "they ", 2: "they ", 4: "they ", 5: "they ", 12: "I ", 13: "we "}.get(p, "you ")
    one = p in (0, 3)
    no = " not" if neg else ""
    was = "was" if one or p == 12 else "were"
    is_ = "is" if one else "am" if p == 12 else "are"
    does = "does" if one else "do"
    if cant:        # (ogr-081)
        return sub + ("could not " if kind == "past" else ("has" if one else "have") + " not yet been able to " if kind == "notyet" else "cannot ") + v + rest
    if kind == "owninf":    # (ogr-073) a doer that stands after the verb is not named a second time
        return "for " + ("…" if shown else {0: "him", 3: "her", 13: "us", 12: "me"}.get(p, "them" if p in (1, 2, 4, 5) else "you")) + no + " to " + v + rest
    if kind == "ownkay":
        return "so that " + ("…" if shown else {0: "he", 3: "she", 13: "we", 12: "I"}.get(p, "they" if p in (1, 2, 4, 5) else "you")) + " " + re.sub("^(?:they|you|I|we) ", "", en_say(" ".join([v] + rest.split()), "aor", p, neg))
    if kind == "past":
        return sub + (was + no + rest if v == "be" else "did not " + v + rest if neg else en_past(v) + rest)
    if kind == "notyet":
        return sub + ("has" if one else "have") + " not " + en_pp(v) + rest + " yet"
    if kind == "aor" or kind == "cond":
        return sub + (is_ + no + rest if v == "be" else does + " not " + v + rest if neg else (en_s(v) if one else v) + rest)
    if kind == "yor":
        if v == "be":
            return sub + is_ + no + rest
        return sub + is_ + no + " " + en_ing(v) + rest
    if kind == "fut":
        return sub + "will" + no + " " + v + rest
    if kind in ("yordu", "aordu"):
        if ing and v != "be":
            return sub + was + no + " " + en_ing(v) + rest
        return sub + ("did not use to " if neg else "used to ") + v + rest
    if kind == "imp":
        return ("do not " if neg else "") + v + rest + "!"
    if kind == "opt":
        o = {0: "him", 3: "her", 13: "us", 12: "me"}.get(p, "them")
        return "let " + o + (" not" if neg else "") + " " + v + rest
    if kind == "dua":
        o = {0: "he", 3: "she", 13: "we", 12: "I"}.get(p, "they")
        return "may " + o + no + " " + v + rest
    if kind == "irr":
        return sub + (("were" if v == "be" else "did not " + v if neg else en_past(v))) + rest
    if kind in ("kay", "inf"):
        return ("not " if neg else "") + "to " + v + rest
    return None


def seen_en(s, en):
    """{kind} in which the English line uses this verb: past pres base ing pp"""
    w = s.lower().split(" ")
    v = w[0]
    ws = words(en)
    F = {"base": {v}, "pres": {en_s(v)}, "ing": {en_ing(v)}, "past": {en_past(v)}, "pp": {en_pp(v)}}
    if v == "be":
        F = {"base": {"be"}, "pres": {"is", "are", "am", "'s"}, "past": {"was", "were"}, "pp": {"been"}, "ing": {"being"}}
    if v == "bear":
        F["pp"] |= {"born"}
    out = set()
    for j, x in enumerate(ws):
        k = {n for n, f in F.items() if x in f}
        if k and (len(w) == 1 or w[1] in ws[j + 1:j + 5]):
            if ws[max(0, j - 2):j] and "used" in ws[max(0, j - 2):j]:
                k = {"used"}
            out |= k
    return out


# ── the answer ────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
PASTLIKE = {"past", "mis", "yordu", "aordu", "oth"}
GROUP = {0: 0, 3: 0, 1: 2, 2: 2, 4: 2, 5: 2, 6: 3, 9: 3, 7: 4, 8: 4, 10: 4, 11: 4, 12: 5, 13: 6}


def _god(f, toks, i, T):
    """(ogr-079) is it God's wrath? His name is the doer after the verb, or the hidden «he» of a line that says «gazap» and names Him before"""
    x = toks[i + 1] if i + 1 < len(toks) else {}
    if re.match("^الله$", bare((x.get("surface") or {}).get("full")).replace("\u0671", "ا")) and re.search("فاعل", bare((x.get("irab") or {}).get("ar") or "")):
        return True
    return f["p"] == 0 and said(f["a"]) == 0 and "gazap" in low(T.get("tr")) and any(re.match("^الله$", bare((y.get("surface") or {}).get("full")).replace("\u0671", "ا")) for y in toks[:i])


def pick(f, W, E):
    """the kind, or None where nothing is said; W: how the Turkish line uses this very verb, E: the English one"""
    neg, by, t, p = f["neg"], f["by"], f["t"], f["p"]
    fin = {k for k, n, w in W if n == neg and k != "imp"}
    anti = bool(W) and not any(n == neg for k, n, w in W)
    if f["cited"]:
        return {"mazi": "past", "mudari": "aor", "amr": "imp"}[t]
    if by == "dua?":
        by = "" if fin & {"past", "mis"} else "dua"
    if by == "dua":
        return "dua" if p in (0, 3, 2) and (not fin or "opt" in fin) else None
    if t == "amr":
        return "imp"
    if t == "mazi":
        if anti:
            return None
        if f["ctx"]:
            c = [k for k in ("cond", "past", "aor", "yor", "fut") if k in fin]
            return c[0] if len(c) == 1 and (c[0], f["ctx"]) != ("cond", "law") else None
        if not W and E and not E & {"past", "pp", "ing", "used", "base"}:
            return None
        return "past" if not fin or fin & PASTLIKE else None
    if by == "لم":
        if f.get("ask"):
            return None if anti or not fin & {"past", "mis"} else "past"
        if f["ctx"] and not {("past", True), ("mis", True)} & {x[:2] for x in W}:
            return None
        return None if anti or (fin and not fin & PASTLIKE) else "past"
    if by == "لما":
        return None if anti else "notyet"
    if by == "نهي":
        return "imp" if GROUP[p] in (3, 4) else "opt"
    if by == "لام":
        return "opt" if GROUP[p] not in (3, 4) else None
    if by == "شرط":
        c = [k for k in ("cond", "fut", "aor", "yor", "opt") if (k, False) in {x[:2] for x in W}]
        return c[0] if len(c) == 1 and c[0] in ("cond", "fut", "aor") else None
    if by == "لن":
        return None if anti or (fin and not fin & {"fut", "aor", "oth"}) else "fut"
    if by == "س":
        return None if anti or (fin and not fin & {"fut", "aor", "oth", "yor"}) else "fut"
    if by == "كي":
        return "kay"
    if by == "أن":
        return "inf"
    if by == "كان":
        if anti or (fin and not fin & (PASTLIKE | {"yor", "aor"})):
            return None
        return "aordu" if fin & {"aordu", "aor"} and not fin & {"yordu", "yor"} else "yordu"
    # the plain present
    if anti:
        return None
    if f["ctx"] and not fin & {"yor", "aor", "fut"}:
        return None
    for k in ("yor", "aor", "fut", "yordu", "aordu"):
        if k in fin:
            return k
    if fin and not fin & {"oth"}:
        return None
    if not fin and E and not E & {"pres", "base", "ing"}:
        return None
    return "yor" if by == "ما" else "aor"


PRO = {3: "you your yours yourself", 4: "you your yours yourselves", 5: "i me my mine myself", 6: "we us our ours ourselves"}


def pron_ok(p, tok, T):
    """«I», «we», «you» must stand somewhere in the English line; a line that quotes the Arabic word itself is not asked"""
    n = GROUP[p]
    en = T.get("en") or ""
    if n not in PRO or not en or bare((tok.get("surface") or {}).get("full")) in bare((T.get("tr") or "") + en):
        return True
    ws = {x.split("'")[0] for x in words(en.replace("I", "i"))}
    return bool(ws & set((PRO[n] + (" let" if n == 6 else " thou thee thy" if n in (3, 4) else "")).split()))


def person_ok(p, W, kind):
    """does the line's own ending allow this person? A verb before another («inanmıyor ve korkmuyorsun») may stand without it"""
    g = {w for k, n, w in W if k not in ("oth", "imp")}
    n = GROUP[p]
    if (kind == "imp" and any(k == "imp" for k, _, _ in W)) or (kind == "past" and n in (0, 2) and any(k == "oth" for k, _, _ in W)):
        return True   # «Dileyen inansın … dilersem»: the participle is this very word
    return not g or n in g or (n in (0, 2) and g & {0, 2}) or (n in (3, 4) and g & {3, 4}) or (n in (5, 6) and g & {5, 6}) or (n not in (0, 2) and g == {0})


IDI = {0: "", 2: "ler", 3: "n", 4: "niz", 5: "m", 6: "k"}


def _nasikh(f, sen, entry):
    """kāna and laysa: the two verbs whose Turkish is no verb"""
    n = GROUP[f["p"]]
    sub = {0: "", 2: "they ", 3: "you ", 4: "you ", 5: "I ", 6: "we "}[n]
    lay = bare(entry.get("lemma")) == "ليس"
    if lay:
        t = low((sen.get("translation") or {}).get("tr"))      # 1: our line names no noun for it, so the Turkish must leave no doubt
        if f["p"] in (0, 3) and f.get("yok") and re.search("(?:^|[^a-zçğıöşü])yok(?:tur|tu|muş)?(?![a-zçğıöşü])", t) and (f["yok"] == 2 or "değil" not in t):
            return {"tr": "yok", "en": "there is no", "kind": "aor", "neg": True}
        return {"tr": "değil" + {0: "", 2: "ler", 3: "sin", 4: "siniz", 5: "im", 6: "iz"}[n], "en": sub + {0: "is", 5: "am"}.get(n, "are") + " not", "kind": "aor", "neg": True}
    by, was = f["by"], "was" if n in (0, 5) else "were"
    if f["cited"]:
        return {"tr": "idi" + IDI[n], "en": sub + was, "kind": "past", "neg": False} if f["t"] == "mazi" else None
    if f["ctx"] or by[:3] == "dua" or (f["neg"] and f.get("then")):
        return None     # «tanımıyordu» holds the whole of لَمْ يَكُنْ يَعْرِفُ: «değildi» beside it would say no twice
    if f["t"] == "mazi" or by == "لم":
        if f["p"] in (0, 3) and f.get("has") and re.search("yok(?:tu|muş)" if f["neg"] else "var(?:dı|mış)", low((sen.get("translation") or {}).get("tr"))):
            return {"tr": "yoktu" if f["neg"] else "vardı", "en": "there was no" if f["neg"] else "there was", "kind": "past", "neg": f["neg"]}
        if f["neg"]:
            return {"tr": "değildi" + IDI[n], "en": sub + was + " not", "kind": "past", "neg": True}
        return {"tr": "idi" + IDI[n], "en": sub + was, "kind": "past", "neg": False}
    return "ol"


def of(tok, sen, i=None, entry=None, why=False):
    """tok: a token of a chapter; sen: its sentence {tokens, translation}; i: its place there; entry: the dictionary's entry of tok.lex;
    why: say the reason of a silence ({"silent": …}) instead of None"""
    toks = sen.get("tokens") or []
    if i is None:
        i = toks.index(tok)
    if not entry or tok.get("lahn"):
        return None
    if tok.get("pos") != "verb":
        return None
    f = form(tok, toks, i, entry)
    if isinstance(f, str):
        return {"silent": f} if why else None
    T = sen.get("translation") or {}
    lem = bare(entry.get("lemma"))
    open_p = f["p"] == -3   # «she» or «you»: only the line can tell
    if open_p:
        f["p"] = 3
    if lem in ("كان", "ليس") and not open_p and not re.search("تام[ةا]?(?![ء-ي])", f["a"]):
        f["then"] = i + 1 < len(toks) and toks[i + 1].get("pos") == "verb"
        r = _nasikh(f, sen, entry)
        if r != "ol":
            if not r:
                return {"silent": "kāna here", "f": f} if why else None
            return dict(r, sure=True, f=f)
        entry = {"lemma": entry["lemma"], "gloss": {"tr": "olmak", "en": "to be"}}
    if re.search("زال|^يزال|نعم$|بئس$|عسى$|حبذا|كاد$|ليس$|^تعالى$|ينبغي|^هات$", lem) and lem != "أزال" or lem == "دام" and i and re.search("^[وف]?ما$", bare(toks[i - 1]["surface"]["full"])) or re.search("تعجب", f["a"]):
        return {"silent": "frozen", "f": f} if why else None
    pas = f["v"] == "pas"
    own = bool(re.match("^[ء-ي]ُ", neat(entry.get("lemma") or "")))
    if own and not pas:
        return {"silent": "a passive lemma", "f": f} if why else None
    own = own and pas   # a verb the dictionary itself gives in the passive: its gloss is already what is suffered
    out, G = {}, {}
    # (ogr-080) an idol is not served with «ibadet»: where the line says «tap-», so does the card; God's own name after the verb keeps «kulluk»
    tap = lem == "عبد" and any(re.match("tap(?!ın[ağ]|u|taz)", x) for x in words(T.get("tr"))) and not (i + 1 < len(toks) and re.match("^(?:الله|لله|الرحمن|رب)", bare(toks[i + 1]["surface"]["full"]).replace("\u0671", "ا")) and any(
        re.search("(?:^|[^a-zçğıöşüâîû])" + x["s"].split(" ")[0], low(T.get("tr"))) for x in senses(entry, "tr")))
    god = lem in ("غضب", "سخط") and _god(f, toks, i, T)
    for lang in ("tr", "en"):
        S = [x for x in senses(entry, lang) if x["pas"] <= pas and not (f["by"][:3] == "dua" and x["s"] in ("namaz kıl", "pray", "perform the prayer", "selâm ver", "greet"))]
        if lang == "tr" and len(S) > 1:
            S = [x for x in S if x["s"] != "et"]    # «-den etmek»: its first half was cut off with the bracket
        # «illet harfini değiştir», «alter its weak letter»: with an object of its own the gloss has no passive
        S = [x for x in S if not (pas and not x["pas"] and not own and re.search("[ıiuü]n[ıiuü] \\S+$" if lang == "tr" else "^(?!give )\\S+ (?:its|an?|the) ", x["s"]))]
        if lang == "tr" and tap:
            S = [{"g": -1, "s": "tap", "alt": False, "pas": False, "need": False, "nar": False}]
        if lang == "tr" and god:        # (ogr-079) the hoca's own words for God's wrath; the second one only as he said it
            S = [{"g": 0, "s": x, "alt": False, "pas": False, "need": False, "nar": False} for x in ["celâllen"] + (["gadabını câlib ol"] if f["t"] == "mazi" and f["by"][:3] != "dua" else [])]
        for x in S:
            x["p"] = pas and not x["pas"] and not own
            x["W"] = seen_tr(x["s"], x["p"], T.get("tr")) if lang == "tr" else seen_en(x["s"], T.get("en"))
            if lang == "tr" and x["p"] and not x["W"]:
                x["A"] = seen_tr(x["s"], False, T.get("tr"))
        G[lang] = S
    ng = {l: max([x["g"] for x in S], default=-1) + 1 for l, S in G.items()}

    def choose(S, other, same):
        hit = [x for x in S if x["W"]]
        if hit:
            return hit[:1]
        if same and other:
            S2 = [x for x in S if x["g"] in {y["g"] for y in other}]
            S = S2 or S
        if pas and any(x["pas"] for x in S):
            S = [x for x in S if x["pas"]]
        rest = [x for x in S if not x["need"] and not x["alt"]]
        rest = [x for x in rest if not x["nar"]] or rest
        return [x for x in rest if x["s"] != "will" or len(rest) == 1][:3]
    same = ng["tr"] == ng["en"] and ng["tr"] > 1
    htr, hen = [x for x in G["tr"] if x["W"]], [x for x in G["en"] if x["W"]]
    if lem in BI and not htr and _bi(toks, i):
        return {"silent": "the bāʾ may turn the verb", "f": f} if why else None
    if lem == "تاب" and any(re.match("^(?:على|علي[هكن]?(?:م|ما|ا|نا)?)$", bare(x["surface"]["full"])) for x in toks[i + 1:i + 4]):
        return {"silent": "tāba ʿalā", "f": f} if why else None     # God's turning to the servant is no «repenting»
    if lem == "صلى" and f["by"][:3] != "dua" and not re.search("namaz", str(((entry or {}).get("gloss") or {}).get("tr"))) and not any(re.match("^(?:الله|على|علي[هكن]?(?:م|ما|ا|نا)?)$", bare(x["surface"]["full"])) for x in toks[i + 1:i + 3]):
        return {"silent": "a prayer or a blessing", "f": f} if why else None
    after = [bare(x["surface"]["full"]) for x in toks[i + 1:i + 5]]
    if not htr and lem in data()["oteki"] and _S not in neat(entry.get("lemma")) and re.search("(?:^|[^a-zçğıöşüâîû])(?:" + data()["oteki"][lem] + ")", low(T.get("tr"))):
        return {"silent": "another use of the verb", "f": f} if why else None     # «he drove him to it» is no carrying, «she bore her» no putting: the line says which
    if lem == "حمل" and any(re.match("^(?:على|علي[هكن]?(?:م|ما|ا|نا)?)$", x) for x in after[:3]):
        z = {l: [x for x in G[l] if x["s"] == s] for l, s in (("tr", "bir lafzı ötekine hamlet"), ("en", "construe one wording by another"))}
        if z["tr"] and z["en"] and not (htr and htr[0]["s"] != z["tr"][0]["s"]):      # ḥaml ʿalā, the grammarians' word
            G = {"tr": [dict(z["tr"][0], s="hamlet")], "en": [dict(z["en"][0], s="construe")]}
    if lem == "قدر" and not htr and not any(re.search("güç|yapabil", x["s"]) for x in G["tr"]) and _S not in tok["surface"]["full"] and any(re.match("^(?:على|علي[هكن]?(?:م|ما|ا|نا)?|أن)$", x) for x in after):
        return {"silent": "to be able, or to decree", "f": f} if why else None
    if lem == "صرف" and not htr and not hen and any(re.match("^عن(?:ه|ها|هم|ك|ي|نا)?$", x) for x in after):
        return {"silent": "to turn away, or to decline", "f": f} if why else None
    if pas and not htr and re.search("(?:^|[^ء-ي])" + re.sub("^[وف](?=...)", "", bare(tok["surface"]["full"])) + "\\s*:", bare(str(((entry or {}).get("gloss") or {}).get("tr")))):
        return {"silent": "the dictionary gives this form a sense of its own", "f": f} if why else None
    if lem == "دعا" and not htr and (re.search("(?:هم|كم|ك)$", bare(tok["surface"]["full"])) or "إلى" in after[:3]):
        G["tr"], G["en"] = [x for x in G["tr"] if x["s"] != "dua et"] or G["tr"], [dict(x, alt=False) for x in G["en"] if x["s"] != "pray"] or G["en"]      # to call men to a thing
    if lem == "دعا" and htr[:1] and htr[0]["s"] == "çağır":
        G["en"] = [dict(x, alt=False) for x in G["en"] if x["s"] != "pray"] or G["en"]
    tr = choose(G["tr"], hen[:1], same)
    en = choose(G["en"], htr[:1], same)
    W, WE = (tr[0]["W"] if tr else set()), (en[0]["W"] if en else set())
    if open_p:
        g = {w for k, n, w in W if k not in ("oth", "imp")} | ({3} if ("imp", f["neg"]) in {x[:2] for x in W} and f["by"] == "نهي" else set())
        f["open"] = True
        if f["by"] in ("أن", "كي") and (len(g) != 1 or not g & {0, 3}):
            f["p"] = 3      # the infinitive names nobody
        elif len(g) != 1 or not g & {0, 3}:
            return {"silent": "she or you", "f": f} if why else None
        else:
            f["p"] = 3 if g == {0} else 6
    if re.search("الشروع|شروع", f["a"]) and not re.search("başla", " ".join(x["s"] for x in tr)):
        return {"silent": "an auxiliary", "f": f} if why else None
    kind = pick(f, W, WE)
    if tap and not kind and not (f["by"] == "كان" and not any(not n for k, n, w in W)):
        W = set()       # the «tap-» of the line is another one's: «taptıklarınıza tapmam»
        kind = pick(f, W, WE)
    if kind and not person_ok(f["p"], W, kind) and not f["cited"] and kind not in ("inf", "kay"):
        return {"silent": "another person", "f": f, "W": sorted(W)} if why else None
    if kind and kind not in ("imp", "inf", "kay") and not f["cited"] and not pron_ok(f["p"], tok, T):
        return {"silent": "nobody of that person in the line", "f": f} if why else None
    if not kind:
        return {"silent": "the line says otherwise", "f": f, "W": sorted(W), "E": sorted(WE)} if why else None
    if pas and kind in ("imp", "opt", "cond"):
        return {"silent": "passive " + kind} if why else None
    if pas and f["p"] not in (0, 3) and not htr:
        return {"silent": "whose passive"} if why else None
    p = f["p"]

    def join(xs):
        return ", ".join(dict.fromkeys(x for x in xs if x)) or None
    k2 = "opt" if kind == "dua" else kind
    if kind == "dua" and lem == "رحم" and tr:      # (ogr-075) the duʿāʾ has one word on the whole shelf
        tr = [dict(tr[0], s="rahmet et", p=False)]
    cant = f["neg"] and f["by"] in ("ما", "لم", "لما") and kind in ("past", "notyet", "yor", "aor") and any(cannot(x["s"], x["p"], T.get("tr")) for x in tr)
    shown = False
    if kind in ("inf", "kay"):
        L, d = [another(x["s"], x["p"], T.get("tr"), p, kind) for x in tr], own_doer(f, toks, i)
        shown, d = d == 2, d if d != 1 or pron_ok(p, tok, T) else 0
        if 1 in L or d and -1 not in L:
            k2 = "own" + kind
    bang = "!" if kind == "imp" else ""
    out["tr"] = join(((Tr(x["s"], x["p"], cant).say(k2, p, f["neg"]) or "") + bang) if Tr(x["s"], x["p"], cant).say(k2, p, f["neg"]) else None for x in tr)
    if out["tr"] and f["by"] == "لن" and kind == "fut":
        out["tr"] = "kesinlikle " + out["tr"]       # (ogr-031) لَنْ makes the «not» firm, it does not make it last for ever: no «asla»
    if kind == "dua" and lem in ("صلى", "سلم") and _S in neat(entry.get("lemma")):
        out["tr"] = Tr("salât eyle" if lem == "صلى" else "selâm eyle").say("opt", p, f["neg"])     # (ogr-074)
    ing = bool(en and "ing" in en[0]["W"] and "used" not in en[0]["W"])
    out["en"] = join(en_say(x["s"], "aor" if kind == "yor" and not ing else k2 if k2[:3] == "own" else kind, p, f["neg"], x["p"], ing, cant, shown) for x in en)
    if not out["tr"] and not out["en"]:
        return {"silent": "no infinitive", "f": f} if why else None
    return dict(out, sure=True, kind=kind, neg=f["neg"], f=f, w=bool(htr or hen), **({"cant": True} if cant else {}), **({"own": True} if k2[:3] == "own" else {}))
