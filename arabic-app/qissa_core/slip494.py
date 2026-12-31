"""(v494-CUM) The closed rules of «Cümleme bak», the check of a sentence the learner typed. Twin of Slip494 in prototype/reader.html; both read
content/rules/slip494.json and must give the same verdict on every sentence of qissa_core/tests/fixtures/slip494.json.

A rule names ONE word, ONE reason and the word it is held against. It speaks only where the gender, the number or the verb is known from a list; what
is not known is passed over in silence. Nothing here judges meaning or style, and nothing found never means «right».

    line(words, rows, cut)   the plain facts of each word, from what the page's analyzer says of it (rows)
    find(facts, ask)         the matters, in the order of the words: {r, i, j, kind, x}
    defend(facts, i)         may the ending the learner wrote stand? Zabt492 blames an ending only where this is False
    write(fact, case)        the learner's word with the sign of another case"""
import json, re, unicodedata
from pathlib import Path

FILE = Path(__file__).resolve().parents[1] / "content/rules/slip494.json"
LISTS = ["fem", "both", "manTa", "nameM", "nameF", "beingF", "beingM", "humPl", "humPlF", "thingPl", "adj", "colM", "colF", "masc", "thingF", "place"]


class Data:
    def __init__(self, d):
        for k, v in d.items(): setattr(self, k, frozenset(v) if isinstance(v, list) else v)

    def known(self, c): return any(c in getattr(self, k) for k in LISTS) or bool(re.search(r"..ة$", c)) and c[:-1] in self.adj


_d = None


def data():
    global _d
    if _d is None: _d = Data(json.loads(FILE.read_text(encoding="utf-8")))
    return _d


def nfc(w): return unicodedata.normalize("NFC", str(w or ""))
def key(w): return re.sub("[أإآٱ]", "ا", re.sub("[\u064B-\u065F\u0670\u0640]", "", nfc(w)))
def vkey(l): l = nfc(l).split(" ")[0]; return key(l) + ("+" if "\u0651" in l else "")


PRON = {"هو": [0], "هي": [3], "هما": [1, 4], "هم": [2], "هن": [5], "انا": [12], "نحن": [13], "انت": [6, 9], "انتما": [7, 10], "انتم": [8], "انتن": [11]}
THIS = {"هذا": "m", "ذلك": "m", "ذاك": "m", "هذه": "f", "تلك": "f", "هؤلاء": "p", "اولئك": "p"}
WHO = {"الذي": "m", "التي": "f", "الذين": "p"}
NUM = {"ثلاث", "اربع", "خمس", "ست", "سبع", "ثماني", "ثمان", "تسع", "عشر"}
KANA = {"كان": 0, "كانت": 3, "كانوا": 2, "كنا": 13, "ليس": 0, "ليست": 3, "ليسوا": 2, "لسنا": 13}
ENC = re.compile("([\u064E-\u0650\u0652])\u0651?(?:ه[\u064F\u0650]|ه\u064Eا|ه[\u064F\u0650]م(?:[\u0652\u064F]|\u064Eا)?|ه[\u064F\u0650]ن[\u064E\u0651]*|ك[\u064E\u0650]|ك\u064Fم(?:[\u0652\u064F]|\u064Eا)?|ك\u064Fن[\u064E\u0651]*|ن\u064Eا|ن\u0650ي)\\Z")
TALK = re.compile(r"^(?:نحو|كقولك|قولك|قولهم|مبتدا|مرفوع|منصوب|مجرور|مضاف|(?:ال)?مضارع|(?:ال)?مفعول|تنوين|اعراب|كزيد|اصله|ساكن|ال(?:همزة|خاء|تاء|ياء|واو|الف|نون|ميم|باء|سين|هاء|لام|فاء|كاف))$")
JAR = re.compile(r"^(?:من|الى|على|عن|في)$")
NEAR = re.compile(r"^(?:مع|عند|امام|خلف|وراء|فوق|تحت|بين|بعد|قبل|حول|قرب|دون|لدى)$")
INNA = re.compile(r"^(?:ان|كان|لكن|ليت|لعل|لان|بان)$")
SAY = re.compile(r"^(?:قال|اجاب|صاح|نادى|ذكر|زعم|روى|حكى|سال|قيل|انشد|هتف|رد)\+?$")
PRAISE = re.compile("^(?:نعم|بئس|حب)")
VOWEL = re.compile("[\u064B-\u0650]")
TWO = "[\u064B-\u0652]"


def has(p, s): return re.search(p, s) is not None


class Fact:
    """What is known of one word. k: v n p x · pk the kind of a built word · al the article · e the joined pronoun · s sure · bd a cut before it · j «وَ/فَ» · jp a joined
    jarr letter · t i the verb's tense and person · l the lemma · po pl the glossary's part of speech, a broken plural · kn a sister of كَانَ · lz tr dt what
    the verb takes · wk a weak-final verb · c the bare core · c5 the case of a five-noun · b a sentence typed without vowels"""
    __slots__ = "w k pk al e s bd j jp t i l po pl kn lz tr dt wk c c5 b".split()

    def __init__(self, **a):
        for n in self.__slots__: setattr(self, n, "" if n in ("w", "k", "pk", "e", "t", "l", "po", "c", "c5") else 0)
        self.i = -1; self.lz = None
        for n, v in a.items(): setattr(self, n, v)


def fact(w, r, n, bd):
    D = data(); kind = r.get("k") or ""; g = lambda k: r.get(k)
    o = Fact(w=re.sub("[^\u0621-\u0652\u0670\u0671]", "", nfc(w)), k="v" if kind.startswith("verb") else "n" if kind.startswith("noun") else "p" if kind == "particle" else "x", pk=g("pk") or "", e=g("enc") or "", s=1 if g("s") else 0, bd=1 if bd else 0)
    c = key(o.w); cell = g("c"); rl = g("l") or ""; tense = (cell or [""])[0] or ""
    alw = has("^(?:[وف]\u064E?)?(?:[بك][\u064E\u0650]?)?[اٱ]ل|^(?:[وف]\u064E?)?ل\u0650?ل", o.w)
    o.al = 1 if alw and (g("al") or has("^(?:[وف]\u064E?)?(?:[بك]|ل\u0650?ل)", o.w)) else 0
    if o.al and not g("al") and not has("^(?:[وف])?(?:[بك]ال|لل)....", c): o.al = 0
    if o.pk == "kana" or o.k == "v" and (has("^[وف]?(?:كان|ليس)", c) or has("^(?:كان|ليس|صار|اصبح|امسى|بات)$", key(rl))): o.kn = 1
    nl = key(re.split(r"[ (]", str(n.get("l") or ""))[0]) if n else ""; lem = re.sub("^ال(?=...)", "", nl); seg = g("seg") or []
    known = lambda x: bool(x) and (x == lem or x == nl or alw and x.startswith("ال") or D.known(x) or D.known(re.sub("ا$", "", x)))
    if has("\u064B\u0651?ا$|ا\u064B$", o.w) and o.k == "n" and c[:-1] == lem: c = lem
    if has("^[وف]\u064E", o.w) and len(c) > 2 and not (o.k == "n" and lem == c) and (len(seg) > 1 and has("^[وف]$", seg[0]) or o.k == "v" and not has("^[وف]", key(rl)) or o.k == "n" and not o.pk and lem != c and (known(c[1:]) or lem and lem[0] != c[0] or alw and has("^[بلك]ال|^لل", c[1:]))): o.j = 1; c = c[1:]
    if o.k == "v" and not o.j and has("^[وف][يتن]", c) and not VOWEL.search(o.w) and len(c) > 4: o.j = 1; c = c[1:]
    if o.k == "n" and not o.pk and (g("fj") or c.startswith("لل") and len(c) > 2 and not has(TWO, o.w) or has("^[بلك]", c) and has("^(?:[وف]\u064E)?[بلك][\u0650\u064E]", o.w) and len(c) > 2 and lem != c and (has("^(?:[بك]ال|لل)", c) and alw or known(c[1:]) and (not lem or lem == c[1:] or D.known(c[1:])) or lem and lem[0] != c[0] and (lem[0] == c[1] or n.get("vp")))):
        o.jp = 1
        if c.startswith("لل") and (alw or not has(TWO, o.w)) and lem != c[1:] and c[1:] not in D.nameM: c = "ال" + c[2:]; o.al = 1
        else: c = c[1:]; o.al = 1 if alw and c.startswith("ال") and len(c) > 4 else 0
    if o.k == "v" and not tense.startswith("majhul"):
        m = re.search("([\u064E-\u0650])\\Z", o.w); last = m[1] if m else ""; name = c in D.nameM or c in D.nameF
        if name and has("^(?:mudari|amr)", tense) or last and last != "\u064E" and tense.startswith("mazi") and not c.endswith("ت") and D.known(c) or has("^(?:بنت|ارض|امير|نور|ظل)$", c) and last or not rl and (D.known(c) or c.endswith("ات") and c[:-2] + "ة" in D.thingF):
            o.k = "n"; o.po = "propn" if name else "noun"; o.s = 1; cell = None; tense = ""; rl = c; o.l = c
    if o.k == "v" and not o.s and rl and cell and VOWEL.search(o.w) and has("^(?:mazi|mudari)$", tense): o.s = 1
    if o.k == "v":
        o.l = vkey(rl)
        if has("[اىيو]$", re.sub(TWO, "", nfc(rl))): o.wk = 1
        if cell: o.t = cell[0] or ""; o.i = cell[1] if len(cell) > 1 and cell[1] is not None else -1
        o.lz = 1 if g("lz") or o.l in D.lazim else 0; o.tr = 1 if g("tr") or o.l in D.trans else 0; o.dt = 1 if g("dt") else 0
    else:
        if c.startswith("ال") and o.al: c = c[2:]
        if o.e and len(c) > len(o.e) and c.endswith(key(o.e)): c = c[:-len(key(o.e))]
        if has("\u064B\u0651?ا$|ا\u064B$", o.w) and c != lem: c = re.sub("ا$", "", c)
        if n and not o.l: o.l = lem; o.po = n.get("p") or ""; o.pl = 1 if n.get("vp") else 0
    if c.endswith("ت") and o.e and D.known(c[:-1] + "ة"): c = c[:-1] + "ة"
    if has("[ؤئ]$", c) and o.e: c = c[:-1] + "ء"
    m = re.search("^(?:[وف]\u064E)?أ\u064E([بخ])[\u064E\u064F\u0650]?([واي])(ه|ك|نا)", o.w) if o.k == "n" and not o.pk else None
    if m and not has("^(?:ابوا|اخوا)", c): o.c5 = {"و": "r", "ا": "a", "ي": "j"}[m[2]]; o.e = o.e or c[3:]; c = "ا" + m[1]
    if o.k == "n" and not o.pk and not o.e and not o.al and len(c) > 2 and c.endswith("ي") and (o.w.endswith("\u0650ي") or not has(TWO, o.w)) and not D.known(c):
        h = re.sub("ئ$", "ء", c[:-1]); ht = re.sub("ت$", "ة", h)
        if NEAR.search(h) or D.known(h) and not has("^(?:عرب|ذهب|خشب|حديد|زجاج|يوم|شهر|عالم|علم|مدرس|محل|دول)$", h) or D.known(ht) and h.endswith("ت") or h in D.trade: o.e = "ي"; c = ht if D.known(ht) else h
    if o.kn and o.k == "v" and o.i < 0 and c in KANA: o.i = KANA[c]; o.t = "mazi"; o.s = 1
    o.c = c
    if o.k == "n" and not o.e and not o.al and not o.pk:
        m = ENC.search(o.w)
        if m and m[1] != "\u0652" and not c.endswith("ني") and len(c) >= 3:
            e = key(m[0]); h = c[:-len(e)]; ht = re.sub("ت$", "ة", h)
            if len(h) >= 2 and o.l != c and (o.l == h or h.endswith("ات") or o.l == ht or NEAR.search(h) or D.known(ht) or len(h) == 2 or not n and (h in D.masc or h in D.beingM or h in D.beingF or h in D.fem)): o.e = e; o.c = h[:-1] + "ة" if h.endswith("ت") and D.known(h[:-1] + "ة") else h
    return o


def line(W, R, cut=None):
    D = data(); F = [fact(w, R[i], R[i].get("n"), i and cut and cut[i]) for i, w in enumerate(W)]
    for i, f in enumerate(F):
        p = F[i - 1] if i else None; n = F[i + 1] if i + 1 < len(F) else None; c = key(f.w)
        if f.k != "n" or f.pk or f.al or f.jp or f.e or not has("^[ء-ي]\u064E[ء-ي][\u064E\u0650][ء-ي]\u064E\\Z", f.w) or D.known(c) or NEAR.search(c) or has("[كه]$", c): continue
        nx = state(n) if n and n.k == "n" and not n.pk else "-"; free = not f.l or i == 0 and has("\u0650.\u064E\\Z", f.w) and n and nx not in ("", "-") or c[0] == "ف" and f.j and len(f.c) == 2 and p and state(p) == "r"
        if free and "j" not in nx and (not p or p.k == "p" and p.pk != "jarr" and not INNA.search(p.c) or p.k == "n" and not mudaf(p) and state(p) != "j"):
            f.k = "v"; f.t = "mazi"; f.i = 0; f.j = 0; f.c = f.l = c; f.s = 1; f.po = ""; f.lz = int(c in D.lazim); f.tr = int(c in D.trans); f.dt = 0
    if not any(VOWEL.search(w) for w in W):
        for f in F:
            f.b = 1
            if f.k == "v" and not f.kn and not (has("^(?:mudari|mansub|majzum)", f.t) and has("^[يتن]", f.c) or f.l in D.lazim or f.l in D.trans or SAY.search(f.l) or f.l in D.need) or f.k == "v" and not f.kn and f.i == 1 and D.known(re.sub("ا$", "", f.c)): f.s = 0
    return F


def who(f):
    if f.k != "v" or f.i < 0 or f.t.startswith("amr"): return []
    i = f.i; now = re.search("mudari|mansub|majzum", f.t, re.I)
    if i == 0 and has("^[وف]?\u064E?أ\u064Eي[\u064E\u064F]", f.w) or f.b and f.c.startswith("اا"): return [0]
    if now and i == 0 and has("^[تان]", f.c): return {"ت": [3, 6], "ا": [12], "ن": [13]}[f.c[0]]
    if now: return [3, 6] if i in (3, 6) else [4, 7, 10] if i in (4, 7, 10) else [i]
    bare = not has(TWO, f.w)
    if f.e: return [i]
    if bare and i == 0 and has("^[اتن]", f.c): return {"ا": [0, 12], "ت": [0, 3, 6], "ن": [0, 13]}[f.c[0]]
    b = re.sub("[^\u0621-\u0652]", "", f.w)
    if b.endswith("ت"): return [3, 6, 9, 12]
    if b.endswith("ت\u0650"): return [3, 9]
    if b.endswith("ت\u0652"): return [3]
    if b.endswith("نا"): return [0, 13] if i == 13 else [i]
    if b.endswith("ن") and i == 5: return [0, 5]
    return [i]


# (v495-AD) «ـون» that belongs to the word: زَيْتُون، قَانُون، مَجْنُون are single nouns and take the three vowels; الْوَلَدَانِ is a dual though the glossary has وِلْدَان
ONE = re.compile("^(?:زيتون|قانون|ليمون|صابون|مجنون|مسجون|طاعون|كمون|مضمون|مخزون|مدفون|ملعون|عربون|كانون|مليون|بليون|تلفزيون|تلفون|ماعون|هارون|قارون|فرعون|زبون|حلزون|عرجون|ميمون|مامون|خلدون|حمدون|سعدون|جيحون|سيحون|مديون|معجون|غليون|شمعون|افلاطون|بطليون)$")
NUN = re.compile("^(?:(?:عشر|ثلاث|اربع|خمس|ست|سبع|ثمان|تسع|سن|بن|اهل|ارض|عالم|علي|مئ|مائ|ذو|اول)ون)$")
def one(f): return f.c.endswith("ون") and not NUN.search(f.c) and (ONE.search(f.c) is not None or f.l == f.c and not data().known(f.c[:-2]) or has("م\u064E.\u0652.\u064Fون", f.w) or has("ون[\u064B-\u064D\u064F\u0650]ا?\\Z", f.w))
def own5(w, l):
    """The page's ``Slip494.own5``: «ـون» with a fatḥa that is the word's own (الْعُيُونَ) is a naṣb, no sound plural's rafʿ (asked by the Qawāʿid checker)."""
    w = re.sub("[«»،.:!؟]", "", nfc(w or ""))
    if not has("\u064Fون\u064E\\Z", w): return ""
    f = Fact(); f.w = w; f.c = re.sub("^[وف]?[بك]?ال(?=...)", "", key(w)); f.l = re.sub("^ال(?=...)", "", key(re.split(r"[()\s]", l or "")[0]))
    return "nasb" if has("(?:^|[ء-ي\u0652\u0651])[ء-ي]\u0651?\u064F[ء-ي]\u064Fون\u064E\\Z", w) and len(f.c) == 4 or one(f) else ""
def dual(f): return f.c.endswith("ان") and len(f.c) >= 5 and f.l != f.c and data().known(f.c[:-2]) and not data().known(f.c) and has("\u064Eان\u0650?\\Z", f.w) and not has("[ء-ي][\u064F\u0650](?:[ء-ي]\u0652|[ء-ي]?\u0651|[وي])[ء-ي]?\u064E?ان\u0650?\\Z", f.w)
# «تِسْعَةَ عَشَرَ»: a compound number is built on the fatḥa and may be the doer
def teen(F, k): return k + 1 < len(F) and F[k].k == "n" and F[k + 1].c.startswith("عشر") and len(F[k + 1].c) < 5 and not F[k + 1].al and (re.sub("ة$", "", F[k].c) in NUM or has("^(?:احد|احدى|اثن[اي]|اثنت[اي])$", F[k].c))


def state(f):
    if f.k != "n" or f.pk: return ""
    w, c = f.w, f.c
    if has("^(?:امس|يومئذ|حينئذ|(?:(?:ا?ل)?ل)?ذين|الان|حيث|هنا|هناك|قط|كيف|اين|متى)$", c): return ""
    if f.c5: return f.c5
    if f.e:
        m = ENC.search(w); return "" if not m or m[1] == "\u0652" or c.endswith("ا") else "r" if m[1] == "\u064F" else "a" if m[1] == "\u064E" else "aj" if c.endswith("ات") else "j"
    if has("ون\u064E?\\Z", w) and len(c) >= 5 and not one(f): return "r"
    if has("\u0650\u0651?ين\u064E?\\Z", w) and len(c) >= 4: return "aj"
    if has("ي\u0652ن\u0650?\\Z", w) and len(c) >= 4 and f.l != c: return "aj"
    if w.endswith("ان\u0650") and len(c) >= 5: return "r" if dual(f) else "rj" if f.pl else ("rj" if has("^ا..ان$", c) else "j") if f.l == c else "r" if f.l else "rj"
    m = re.search("([\u064B-\u0650])\u0651?[اى]?\\Z", w)
    if not m: return ""
    v = m[1]
    if "ى" in w[-2:] or w.endswith("ا") and v != "\u064B" or has("[اى]$", f.l) and v == "\u064B" and len(f.l) <= 4: return ""
    if v in "\u064F\u064C": return "r"
    at = c.endswith("ات") and len(c) >= 4
    if v == "\u064D": return "rj" if weak(f) else "aj" if at else "j"
    if v == "\u0650": return "aj" if at else "j"
    return "a" if v == "\u064B" or f.al else "aj" if two(f) else "a"


def tan(f): return has("[\u064B-\u064D]", f.w[-3:])
WEAK = re.compile("^(?:قاض|واد|راع|داع|ماش|ليال|معان|ثان|ماض|باق|غال|عال|خال|محام|ناد|جار|اد|ايد|اراض|هاد|ساع|بان|رام|عاص|كاف|صاف|واف|راض|اه|ملاه|نواه|جوار|حواش|اسام|تراض|مساو|مفت|مشتر|مصل|متق|مستو|مناد|مرب|مغن|معط|مهتد|معتد|معاد)$")
def weak(f): return has("[يى]$", f.l) or bool(WEAK.search(f.c)) or len(f.c) <= 2


def two(f):
    D, c = data(), f.c
    return f.po == "propn" or c in D.nameM or c in D.nameF or c in D.colM or has("^ا..[ء-ي]$", c) or c.endswith("اء") or c.endswith("ان") or has("^م?..?ا..?ي?.$", c) or bool(f.pl) or has("[اى]$", c) or not f.l


def name(f): D = data(); return f.po == "propn" or f.c in D.nameM or f.c in D.nameF
def definite(f): return bool(f.al or f.e or name(f) or f.pk in ("pron", "ishara"))


class Sex:
    def __init__(self, g="", n="", h=0): self.g, self.n, self.h = g, n, h


def sex(f):
    D, c, l = data(), f.c, f.l
    if f.k != "n" or f.pk: return Sex()
    if c == "رجل": return Sex("f", "s") if "رِجْ" in f.w else Sex("m", "s", 1)
    if c in D.humPl: return Sex("m", "p", 1)
    if c in D.humPlF: return Sex("f", "p", 1)
    if c in D.thingPl: return Sex("f", "t")
    if c in D.nameF and not f.e and not (f.al or tan(f) and re.sub("ة$", "", c) in D.adj): return Sex("f", "s", 1)
    if c in D.nameM and not f.al and not f.e: return Sex("m", "s", 1)
    if c in D.manTa: return Sex("m", "s", 1)
    if c in D.both or l in D.both and not f.pl: return Sex()
    if c.endswith("ون") and len(c) >= 5 and l != c and not one(f): return Sex("m", "p", 1)
    if c.endswith("ين") and len(c) >= 5 and l != c: return Sex("m", "p", 1) if "\u0650ين" in f.w else Sex()
    if c.endswith("ان") and len(c) >= 5 and l and l != c: return Sex()
    if c.endswith("ات") and len(c) >= 5:
        t = c[:-2] + "ة"; return Sex("f", "t") if t in D.thingF else Sex("f", "p", 1) if t in D.beingF else Sex("f", "t") if l and l != c and l.endswith("ة") else Sex()
    if f.pl: return Sex()
    if c.endswith("ة") or c in D.colF or c in D.fem: return Sex("f", "s", int(c in D.beingF))
    if c.endswith("ت") and f.e and c[:-1] + "ة" in D.beingF: return Sex("f", "s", 1)
    if c.endswith("ت") and f.e and l.endswith("ة"): return Sex("f", "s")
    if c in D.beingM: return Sex("m", "s", 1)
    if c in D.masc or c in D.adj or c in D.colM: return Sex("m", "s")
    return Sex()


def adj(f):
    if f.k != "n" or f.pk or f.e: return ""
    D, c = data(), f.c
    if c in D.colF: return "f"
    if c in D.colM: return "m"
    if c.endswith("ة"): return "f" if c[:-1] in D.adj or c.endswith("ية") and c[:-2] in D.adj else ""
    if c in D.adj: return "m"
    if (has("^م..و.$", c) and has("^(?:ال|[وف]\u064E)*\u0652?مَ[ء-ي]ْ[ء-ي]ُو", re.sub("^(?:[وف]َ)?ال[\u0651\u0652]?", "", f.w)) or f.po == "adj" and len(c) > 3 and not f.pl and not has("^ا..[ء-ي]$|^..و.$|ى$|اء$|ان$", c)) and not D.known(c): return "m"
    return ""


KUN = re.compile("^(?:[وف]?[بلك]?(?:اب|ابو|ابا|ابي|ذو|ذا|ذي|ذات|عبد)|كل)$")
def mudaf(f): return f.k == "n" and not f.al and not f.e and not tan(f) and (not f.pk or f.pk == "istif-ism") and not has("^(?:هنا|هناك|امس|الان|غدا)$", f.c) and not has("[وي]ن$", f.c)


def jarr_ok(F, i, d=0):
    f = F[i]; p = F[i - 1] if i > 0 else None
    if f.jp or f.pk == "waw": return True
    if d > 6: return False
    if not p: return bool(f.j)
    if has("^(?:[وف]?(?:اثن|ثن)ت?[اي]|كلت?[اي])$", p.c) or has("^(?:ا?بن|بنت|ابنة)$", f.c) and name(p) and state(p) == "aj": return p.k != "n" or not name(p) or jarr_ok(F, i - 1, d + 1)   # (v495-AD) as the page
    if p.k == "v" and not p.kn and not PRAISE.search(p.l): return False
    if p.k == "p":
        if p.pk == "jarr" or has("^(?:حتى|منذ|مذ|رب|خلا|عدا|حاشا|يا|كاين|سوى|غير)$", p.c): return True
    elif p.k == "x": return True
    if f.bd: return False
    if p.k == "n" and not f.j and mudaf(p) and not p.pk: return p.c == "اسماء" or not (p.c in data().nameM or p.c in data().nameF) or not any(q.k == "v" for q in F[:i - 1])
    if p.k == "n" and not f.j and KUN.search(p.c): return True
    if p.k == "n" and has("^(?:كم|اي|ايما|لدى|لدن)$", p.c): return True
    if any(q.k == "p" and has("^(?:يا|رب)$", q.c) for q in F[:i]): return True
    if weak(f) and tan(f): return True
    join = f.j or p.k == "p" and has("^(?:او|ثم|بل|لا|ام|و|ف|حتى|اما|الا|اي)$", p.c)
    for q in range(i - 1, -1, -1):
        g = F[q]
        if g.k == "v" and g.s and not join: return False
        if g.k != "n": continue
        st = state(g)
        if join:
            if "j" in st or not st and (g.e or g.pk) and jarr_ok(F, q, d + 1): return True
            continue
        like = (g.al or g.e or name(g) or g.pk or mudaf(g)) if f.al else not g.al and not g.e if tan(f) else True
        if "j" in st and like and jarr_ok(F, q, d + 1): return True
        if not st and like and (g.e or g.pk or weak(g) or not VOWEL.search(g.w[-3:])) and jarr_ok(F, q, d + 1): return True
    return False


def at(F, i): return F[i] if 0 <= i < len(F) else None


def asks(F, i):
    p, f, n, g = at(F, i - 1), F[i], at(F, i + 1), at(F, i - 2)
    if f.jp and not (n and n.c.startswith("عشر")) and not has("^(?:[وف]\u064E?)?ل[\u064E]", f.w) and has("^(?:[وف]\u064E?)?[بلك][\u064E\u0650]?", f.w): return "letter"
    if not p or f.bd: return ""
    if p.k == "p" and p.pk == "jarr" and not p.e and JAR.search(p.c) and not p.w.startswith("مَ"): return "letter"
    if p.k != "n" or p.al or p.e or p.pk or tan(p) or not state(p) or not p.l or p.po == "propn" or g and g.k == "p" and has("^(?:يا|لا)$", g.c): return ""
    if NEAR.search(p.c) and "إ" not in p.w and state(p) != "r": return "mudaf"
    if two(p) or has("^(?:قبل|بعد|حيث|كل|اي|غير|مثل|اكثر|كم|عل|هات|[وف]?(?:حيهل|بله|رويد))$", p.c) or has("^ا..[ء-ي]$", p.c) or adj(p): return ""
    return "mudaf" if p.s and p.po == "noun" and f.al and not f.j and not f.c.endswith("ية") else ""


def own495(F, i):
    """(v495-AD) the raised word after a noun in nasb is the khabar of inna or a late doer, not its naat; a name takes no indefinite naat (the page: Slip494.own495)"""
    f, p = F[i], F[i - 1]
    if name(p) and not f.al or any(q.k == "p" and INNA.search(q.c) for q in F[:max(i - 1, 0)]): return True
    v = i - 2
    while v >= 0 and F[v].k != "v": v -= 1
    if v < 0 or F[v].kn: return False
    w = who(F[v])
    return not w or any(x < 6 for x in w) and not any(q.k == "n" and "r" in state(q) for q in F[v + 1:i - 1])


# «كَانَ الطُّلَّابُ مُجْتَهِدُونَ»: the khabar of kāna in the wāw or the alif of rafʿ
def many495(f): return not f.al and not f.e and (has("\u064Fونَ\\Z", f.w) and len(f.c) >= 5 and not one(f) or f.w.endswith("\u064Eان\u0650") and len(f.c) >= 5 and state(f) == "r")
def adj495(f): b = f.c[:-2]; D = data(); return b in D.adj or b in D.trade or f.l == b and (f.po == "adj" or has("^(?:م..?.|.ا..)$", b)) or has("^(?:م..?.|.ا..)$", b) and has("^(?:م\u064F|[ء-ي]\u064Eا[ء-ي]\u0650)", f.w)


def ending(F, i):
    f = F[i]; st = state(f)
    if not st: return None
    p, nx, g, a, tn = at(F, i - 1), at(F, i + 1), at(F, i - 2), asks(F, i), tan(f)
    if a and "j" not in st and not f.e and not (tn and st == "a" and has("^(?:غالب|مثل|ايض|دائم|ابد|جد|كثير|قليل)$", f.c)) and (f.al or tn) and not (a == "letter" and (f.po == "propn" and not f.al and not (tn and st == "r" and f.l == f.c) or has("^[وف]?ك.*(?:ون|ان)$", key(f.w)))): return "jarr", a
    if NEAR.search(f.c) and "إ" not in f.w and not f.al and not tn and st == "r" and nx and not nx.bd and nx.k == "n" and not nx.j and (nx.al or nx.e) and "j" in state(nx): return "nasb", "zarf"
    if not p or f.bd: return None
    D = data()
    if p.k == "p" and INNA.search(p.c) and not p.e and ("\u0651" in p.w or has("^(?:ليت|لعل)$", p.c)) and st == "r" and (f.al or tn): return "nasb", "inna"
    if p.k == "n" and not p.al and not p.e and not f.j and not f.jp and not f.al and not f.e and tn and st in ("r", "j") and not adj(f) and sex(f).n != "p" and (D.known(f.c) or f.po == "noun" and f.l == f.c) and (has("^(?:عشر|ثلاث|اربع|خمس|ست|سبع|ثمان|تسع)(?:ون|ين)$", p.c) or has("^عشرة?$", p.c) and not tan(p) and g and (has("^(?:احد|احدى|اثن[اي]|اثنت[اي])$", g.c) or re.sub("ة$", "", g.c) in NUM and state(g) == "a")): return "nasb", "count"   # what is counted after twenty to ninety, eleven to nineteen
    wh = who(p); only = not any(k != i and q.k == "n" and not q.pk and state(q) == "r" for k, q in enumerate(F))
    if p.k == "v" and p.kn and not p.e and f.al and not f.j and st == "a" and only and wh and all(x in (0, 3, 9) for x in wh) and nx and i + 2 >= len(F) and nx.k == "n" and not nx.pk and state(nx) == "a" and tan(nx): return "raf", "kanaIsm"
    if i == 1 and p.k == "n" and not p.pk and p.al and state(p) == "r" and not f.j and st == "a" and tn and adj(f) and not any(q.k == "v" or q.k == "x" or k > 1 and state(q) == "r" or q.k == "p" and q.pk != "jarr" for k, q in enumerate(F)): return "raf", "khabar"
    if p.k == "v" and not p.e and not p.kn and p.s and not f.j and len(wh) == 1 and wh[0] >= 6 and st == "r" and not f.e and (f.al or tn and not adj(f) and D.known(f.c)) and not SAY.search(p.l) and not p.t.startswith("majhul"): return "nasb", "object"
    if p.k == "v" and p.s and not p.e and not p.kn and not f.j and not f.jp and not D.known(p.c) and not has("^(?:سيما|اولو|اولي|ساقا)$", p.c) and not (g and g.k == "p" and (INNA.search(g.c) or g.pk == "jarr")) and st == "j" and not f.e and (f.al or tn and not weak(f)) and not adj(f) and not PRAISE.search(p.l) and not (p.t.startswith("mudari") and p.c[0] == "ا") and not (g and g.k == "v" and not p.j) and not (has("^[بلك]", f.c) and f.l != f.c) and (D.known(f.c) or f.al and f.l == f.c or all(x > 5 for x in wh)) and wh: return ("nasb" if all(x > 5 for x in wh) else ""), "object"
    q = g
    if q and q.k == "v" and q.s and q.tr and not q.e and not q.kn and not q.t.startswith("majhul") and not SAY.search(q.l) and any(x in (0, 3) for x in who(q)) and p.k == "n" and not p.bd and sex(p).h and sex(p).n == "s" and state(p) == "r" and (p.al or name(p)) and not f.j and st == "r" and (f.al or tn) and not adj(f) and not sex(f).h and (f.c in D.masc or f.c in D.place or f.c in D.thingF) and f.c not in D.time and not nx: return "nasb", "object"
    many = many495(f)
    if p.k == "v" and p.kn and not p.e and not f.j and st == "r" and many and adj495(f) and wh and all(x in (2, 5, 1, 4, 12, 13) for x in wh): return "nasb", "kana"
    if g and g.k == "v" and g.kn and not g.e and all(x in (0, 3) for x in who(g)) and p.k == "n" and state(p) == "r" and (p.al or name(p) or p.e) and not p.bd and not f.j and st == "r" and (tn and adj(f) or many and adj495(f)) and not any(q.k == "n" and state(q) == "a" for q in F[i + 1:]): return "nasb", "kana"
    if g and g.k == "p" and INNA.search(g.c) and not g.e and "\u0651" in g.w and p.k == "n" and not p.pk and state(p) == "a" and p.al and st == "a" and tn and adj(f) and not any(q.k != "p" and not (q.k == "n" and state(q) == "j") for q in F[i + 1:]): return "raf", "innaKhabar"
    if p.k == "n" and not p.pk and not p.e and not f.j and not has("^[وف]?\u064E?ل\u064E", f.w) and adj(f) and not adj(p) and not (g and g.k == "n" and mudaf(g)) and not (state(p) == "j" and st != "a") and not (state(p) == "j" and not f.al):
        sp = state(p)
        if len(sp) == 1 and len(st) == 1 and sp != st and (tan(p) and tn or p.al and f.al) and not any(q.kn or q.k == "p" and has("^(?:ما|لا|يا)$", q.c) for q in F[:i]):
            z = sex(p); v = any(q.k in "vx" for q in F[:i - 1])
            if z.g == adj(f) and z.n != "p" and ((st == "a" and not v or st == "j" and not jarr_ok(F, i)) if sp == "r" else (st == "r" and not own495(F, i) or st == "j" and not jarr_ok(F, i)) if sp == "a" else False if st == "r" and p.al and not v else st != "a"): return {"r": "raf", "a": "nasb", "j": "jarr"}[sp], "naat"
    return None


def noun(q): return bool(q) and q.k == "n" and not q.pk


def defend(F, i):
    f = F[i]; st = state(f); D = data(); S, N, any3 = state, noun, (0, 3)
    if not st or f.k != "n": return True
    if ending(F, i): return False
    if weak(f) and tan(f): return True
    p, n, g, tn = at(F, i - 1), at(F, i + 1), at(F, i - 2), tan(f); vi = i - 1
    while vi >= 0 and F[vi].k not in ("v", "x"): vi -= 1
    v = F[vi] if vi >= 0 else None; w = who(v) if v else []
    third = v and not v.e and ("ليس" in (v.c or key(v.w)) or w and any(x in any3 for x in w)); passive = v and v.t.startswith("majhul"); mid = F[vi + 1:i]
    raf = any(N(q) and S(q) == "r" and (q.al or q.e or name(q) or tan(q)) for q in mid)
    loose = p and not f.bd and not f.j and N(p) and not p.al and not p.e and not tan(p) and S(p) and not name(p) and not adj(p) and p.c != "كل" and not (g and g.k == "p" and g.c == "لا") and not has("^(?:قبل|بعد|غير)$", p.c) and not has("^ا..[ء-ي]$", p.c) and not has("..ا[ءن]$", p.c)
    if loose and f.al and "j" not in st and not adj(f): return False
    if st == "j": return jarr_ok(F, i)
    front = any(q.k == "p" and not has("^(?:هل|لن|لم|ما|قد|لقد|سوف)$", q.c) for q in F[:i])
    like = p and N(p) and not f.bd and not f.j and not p.e and adj(f) and not adj(p) and (tan(p) and tn or tan(p) and not f.al and two(f) or p.al and f.al)
    if st == "a":
        if f.al and i == 1 and p.pk == "ishara" and not any(q.k == "v" for q in F): return False
        if like and S(p) == "r" and (f.al or not any(q.k == "v" or q.kn for q in F)): return False
        if i == 0 and not f.j and (f.al or n and N(n) and not n.j and ("j" in S(n) or n.e) and not tn) and any(N(q) and S(q) == "r" for q in F[1:]) and not any(q.k == "v" and any(x > 5 for x in who(q)) for q in F): return False
        if tn and not v and not front and i and all(N(q) and S(q) or q.pk == "jarr" or q.jp for q in F[:i]) and any(q.pk == "jarr" for q in F[:i]) and not adj(f) and not any(k != i and N(q) and S(q) == "r" and not adj(q) for k, q in enumerate(F)): return False
        if p and p.e and adj(f) and f.al and not v and i == 1: return False
        if v and third and vi == i - 1 and not f.j and not f.bd:
            cut = next((k for k in range(i + 1, len(F)) if F[k].bd or F[k].k == "v"), len(F)); rest = F[i + 1:cut]; z = sex(f); o = next((q for q in rest if N(q)), None); late = any(N(q) and S(q) == "r" and not q.j and not adj(q) for q in rest) or any(teen(rest, k) for k in range(len(rest)))
            if has("ليس|كان", key(v.w)): return not (f.al and any(N(q) and S(q) == "a" and tn != tan(q) for q in rest))
            if late: return True
            if passive and not v.dt and (f.al or name(f)): return False
            if v.lz and not v.tr and not has("^(?!سافر|هاجر)[ء-ي]ا[ء-ي][ء-ي]$", v.l) and (f.al or name(f)) and f.c not in D.place and f.c not in D.time: return False
            if any(N(q) and q.j and S(q) == "r" and (q.al or name(q)) for q in rest) and name(f): return False
            if z.h and z.n and o and not v.dt and not o.j and not adj(o) and o.c not in D.time and not o.jp and not (o.e and S(o) == "j") and (o.e or S(o) == "a" and (o.al or o.c in D.masc or sex(o).g)) and not has("^(?:نفس|كل|جميع)$", o.c): return False
        return True
    if st == "r":
        if like and S(p) == "a" and not own495(F, i): return False
        if like and S(p) == "j" and v and not v.kn and not any(N(q) and (S(q) == "r" or not S(q)) and not q.jp and sex(q).g == adj(f) for q in F[vi + 1:max(i - 1, vi + 1)]): return False
        if v and v.tr and vi == i - 1 and not v.e and w == [0] and tn and not sex(f).h and (f.c in D.thingF or f.c in D.masc) and vi > 0 and N(F[vi - 1]) and sex(F[vi - 1]).h: return False
        if f.al == 0 and not tn and n and not n.bd and N(n) and n.al and S(n) == "j" and p and p.k == "p" and p.c == "يا": return False
        if f.j and p and N(p) and S(p) == "a" and tan(p) and tn and (not n or n.k == "p" and n.pk == "jarr") and not adj(f): return False
        if p and p.kn != 1 and g and g.kn and N(p) and S(p) == "r" and tn and adj(f) and not any(N(q) and S(q) == "a" for q in F[i + 1:]): return False
        if v and not v.kn and not v.e and not SAY.search(v.l) and not passive and not f.j and not f.bd and not adj(f) and not front:
            if len(w) == 1 and w[0] >= 6 and (v.s or vi == i - 1) and all(q.k != "p" for q in mid): return not (tn or f.al or n and N(n) and S(n) == "j")
            if third and raf and (tn or f.al or f.e or D.known(f.c)) and (v.tr or v.dt or v.lz == 0 or tn and not sex(f).g) and all(N(q) for q in mid) and not name(f) and not (sex(f).h and not v.dt): return False
        return True
    return True


def this(f): return THIS.get(re.sub("^[وف]?[بل]?(?=هذ|هؤ|ذل|ذا|تل|اول)", "", f.c), "") if f and f.k == "n" and f.pk == "ishara" else ""


def asked(f):
    if f.pk == "pron": return PRON.get(f.c) or PRON.get(re.sub("^[وف]", "", f.c)) or []
    z = sex(f)
    if not z.g: return []
    if z.n == "p": return ([2] if has("ون$|ين$", f.c) else [2, 3]) if z.g == "m" else [5, 3]
    return [3, 5] if z.n == "t" else [0] if z.g == "m" else [3]


def head(F, i):
    f, p = at(F, i), at(F, i - 1)
    if not f or f.k != "n" or f.jp or f.j and i: return False
    if not i or f.bd: return True
    return p.k == "p" and (INNA.search(p.c) is not None and not p.e or has("^(?:هل|لكن|ثم)$", p.c)) or bool(p.kn) and not p.e and i == 1


FIVE = (1, 2, 4, 7, 8, 9, 10)


def mood(f):
    w = f.w
    if f.e and f.i in (0, 3, 6, 12, 13):
        m = ENC.search(w); return {"\u064F": "u", "\u064E": "a", "\u0652": "o"}.get(m[1], "") if m and not f.wk else ""
    if f.e or has("^.ك$", f.c) or f.wk and not has("[ويى]\\Z", w) and f.i not in FIVE: return ""
    if has("\u0651[\u064E-\u0650]?\\Z|[\u064E-\u0650]\u0651\\Z", w): return "d"
    if f.i in FIVE: return "n" if has("[ويا]\u0652?ن[\u064E\u0650]?\\Z", w) else "x" if has("[ويا]\u0652?ا?\\Z", w) else ""
    if f.i in (5, 11): return ""
    m = re.search("([\u064E\u064F\u0650\u0652])\\Z", w)
    return "" if not m else "d" if "\u0651" in w[-2:] and m[1] == "\u064E" else {"\u064F": "u", "\u064E": "a", "\u0650": "i", "\u0652": "o"}[m[1]]


ENDS = {"letter": "jarr", "count": "countMany"}
LORDS = "وزير|رئيس|استاذ|قاض|ملك|امير"


def find(F, ask=False):
    D = data(); out = []; S, N = state, noun; V = lambda q: bool(q) and q.k == "v"; vow = lambda w: VOWEL.search(w) is not None
    opened = lambda q: not S(q) or "r" in S(q); L = len(F)
    def put(r, i, j, x=None, kind="fault"): out.append(dict({"r": r, "i": i, "j": j, "kind": kind}, **({"x": x} if x else {})))
    if any(TALK.search(re.sub("^[وف](?=ال|اصل|نحو|ساكن)", "", key(q.w))) or q.c == "يقال" and any(has("^[وف]?لا$", h.c) for h in F) or has("^[ايتن]?فعل$", q.c) and (q.t.startswith("majhul") or q.k == "v" and sum(has("^[ايتن]?فعل$", h.c) for h in F) > 1) for q in F): return out
    plainAll = not any(vow(x.w) for x in F)
    def doer_after(k): return any(N(q) and not q.j and not q.jp and ((not adj(q) or not tan(q)) if S(q) == "r" else not S(q) and h == 0 and bool(q.e and not vow(q.w) or sex(q).h and plainAll)) for h, q in enumerate(F[k + 1:]))
    for i, f in enumerate(F):
        p, n, n2, n3, g2 = at(F, i - 1), at(F, i + 1), at(F, i + 2), at(F, i + 3), at(F, i - 2)
        w = who(f); z = sex(f) if N(f) else Sex(); st = S(f); tn = tan(f); nb = n and not n.bd
        # 1, 2: the verb before its doer
        if V(f) and f.s and w and not f.e and nb and N(n) and not n.jp and not n.j and not (p and p.k == "p" and p.pk == "nida"):
            y = sex(n); sn = S(n); sure = sn == "r" and (n.al or name(n) or y.h or tan(n)) or not sn and not n.e and (n.al or name(n)) and f.lz or not sn and n.e and y.h and (f.lz or f.l == "جاء" or n2 and N(n2) and S(n2) == "a" and n2.al and not f.dt)
            if y.g and sure and not (n2 and n2.al and has("^(?:دين|دولة|اسلام)$", n2.c)):  # «نُورُ الدِّينِ»: a man
                if w == [0] and y.g == "f" and y.h and y.n == "s" and not has("^(?:نعم|بئس|حب|ليس)", f.l): put("verbSex", i, i + 1, {"to": 3})
                elif all(x in (3, 6, 9) for x in w) and y.g == "m" and y.n == "s" and not (f.b and not y.h) and not (n2 and N(n2) and not n.al and not n.e and not tan(n) and not name(n)) and not (f.kn and not y.h): put("verbSex", i, i + 1, {"to": 0})
                elif w in ([2], [5]) and y.n == "p" and (n.al or n.e or name(n)): put("verbMany", i, i + 1, {"to": 0 if y.g == "m" else 3})
                elif w == [2] and y.n == "s" and y.h and not f.kn: put("verbMany", i, i + 1, {"to": 0 if y.g == "m" else 3})
        # 3, 8: the verb after its subject
        if f.k == "n" and not (f.pk == "pron" and "\u0651" in re.sub("^[وف]", "", f.w) and not has("^[وف]?\u064E?[هإ]", f.w)) and not (f.c == "مال" and f.e) and (f.pk == "pron" or head(F, i) and z.g and definite(f)):
            k = i + 1; q = at(F, k); many = f.pk != "pron" and q and q.j and N(q) and z.h and sex(q).h
            if many: k += 1
            q = at(F, k)
            if f.pk != "pron" and q and N(q) and adj(q) and q.al and f.al and S(q) == st: k += 1
            while at(F, k) and F[k].k == "p" and has("^(?:لا|لم|لن|سوف|قد|ما)$", F[k].c) and k < i + 3: k += 1
            v = at(F, k); a = [1, 2] if many else asked(f); nx = at(F, k + 1); la = F[k - 1].c == "لا"
            if V(v) and v.s and not (v.b and (f.pk != "pron" or (a[0] if a else 99) < 6) and v.c[:1] == "ا") and not (v.b and (v.i == 13 and not v.c.startswith("ن") or f.pk == "pron" and i and p.k != "p")) and not (v.kn and nx and nx.k == "p" and nx.pk != "jarr") and not has("^[يتن]?(?:نبغي|جوز|مكن|جب|كفي)$", v.c) and not (la and has("[\u0652]\\Z|وا\\Z|ي\\Z", v.w)) and not v.bd and not v.j and not v.e and not (la and v.t.startswith("mazi")) and a and not (f.pk == "pron" and p and V(p) and not p.kn) and not (f.pk == "pron" and i and not (p.k == "p" or p.bd or f.bd or V(p) and p.kn) and a[0] in (0, 1, 2, 3, 4, 5)) and (f.pk == "pron" or opened(f) or p and p.k == "p" and INNA.search(p.c)):
                u = who(v)
                if u and not any(x in a for x in u) and not doer_after(k) and not (v.t.startswith("majhul") and nx and (nx.pk == "jarr" or nx.jp or nx.k == "p")):
                    num = lambda x: 1 if x in (0, 3, 6, 9, 12) else 2 if x in (1, 4, 7, 10) else 3
                    if f.pk == "pron" and a[0] != 12 and u[0] == 12 and v.t.startswith("mudari") and nx and not (nx.pk == "jarr" and nx.c != "من") and not (N(nx) and S(nx) == "a"): pass
                    elif f.pk == "pron" or all(x > 5 for x in u): put("person", k, i, {"to": a[0]})
                    else: put("verbOne" if num(u[0]) != num(a[0]) and not (z.n == "t" and u[0] == 0) else "verbSex2", k, i, {"to": a[0]})
        # 4: the adjective and the khabar
        if N(f) and z.g and nb and N(n) and not n.j and not n.jp:
            g = adj(n); sn = S(n); same = (st == sn or len(st) > 1 and sn in st or len(sn) > 1 and st in sn) if st and sn else (not st and not sn or bool(f.e)); few = has("^(?:كثير|قليل)$", n.c)
            own = n2 and N(n2) and (n2.e or S(n2) == "r" and not adj(n2)) and not n2.j; inside = p and N(p) and not p.al and not p.e and not tan(p) and not f.j or p and p.pk == "istif-ism"
            bad = g and (g != z.g if z.n == "s" else g == "m" and not few if z.n == "t" else g == "m" and not few and not has("^(?:ناس|كثير)$", f.c))
            bn = n.b and (few or n.c in D.nameM and not n.al); bare2 = not vow(f.w + n.w); to = {"to": "f" if z.n == "t" else z.g}
            naat = n.al if f.al or f.e else tn and tan(n) or bare2 and not n.al and not f.e and not name(f)
            if bad and not bn and not own and not inside and not adj(f) and not (z.h and name(f)):
                if naat and same and not (z.n == "p" and f.e): put("adjMany" if z.n == "p" else "adjSex", i + 1, i, to)
                elif not n.al and definite(f) and head(F, i) and ("r" in sn and tan(n) or not sn and not vow(n.w) or p and p.kn and sn == "a" and tan(n)) and (opened(f) or p and p.k == "p") and not (not sn and n2 and N(n2)): put("khabarMany" if z.n == "p" else "khabarSex", i + 1, i, to)
            elif bad and not bn and not own and name(f) and not n.al and head(F, i) and (sn == "r" and tan(n) or not sn and not vow(n.w) or p and p.kn and sn == "a"): put("khabarSex", i + 1, i, {"to": z.g})
            t = re.sub("ة$", "", n.c)
            if not g and z.h and z.n == "s" and not n.al and not n.e and (name(f) or f.e or f.al) and head(F, i) and t in D.trade and not has("^(?:" + LORDS + "|صديق|جار)$", t) and (z.g == "f") == (t == n.c) and (sn == "r" and tan(n) or not sn and not vow(n.w) or p and p.kn and sn == "a"): put("khabarSex", i + 1, i, {"to": z.g})
        # «الْجَرِيدَةُ عَلَى الطَّاوِلَةِ قَدِيمٌ»
        if N(f) and z.g and z.n == "s" and head(F, i) and (f.al or f.e) and nb and n.k == "p" and n.pk == "jarr" and L == i + 4 and N(n2) and (n2.al or n2.e) and N(n3) and S(n3) == "r" and tan(n3) and not n3.j:
            g = adj(n3)
            if g and g != z.g: put("khabarSex", i + 3, i, {"to": z.g})
        # «بَيْتُ الْبِنْتِ كَبِيرَةٌ»: the khabar goes with the first word
        if N(f) and z.g and z.n == "s" and head(F, i) and not f.al and not f.e and not tn and not name(f) and nb and N(n) and (n.al and S(n) == "j" or n.e) and n2 and N(n2) and not n2.al and not n2.j and not n2.jp and S(n2) == "r" and tan(n2) and not (n3 and N(n3) and not n3.jp):
            g = adj(n2)
            if g and g != z.g and not has("^(?:كل|بعض|جميع|اكثر|احد|ام|اب|ابن|بنت|ابنة|نفس|غير|مثل|اي)$", f.c): put("khabarSex", i + 2, i, {"to": z.g})
        if f.pk == "pron" and has("^[وف]?(?:هو|هي)$", f.c) and nb and N(n) and not n.al and not n.jp and not (n2 and N(n2) and not n2.jp and not n2.j) and (not p or p.bd or f.bd):
            g = adj(n) or (("f" if n.c.endswith("ة") else "m") if re.sub("ة$", "", n.c) in D.trade else ""); me = "m" if f.c.endswith("هو") else "f"
            if g and g != me and (S(n) == "r" and tan(n) or not vow(n.w)) and not (me == "f" and has("^(?:" + LORDS + ")$", n.c)): put("khabarSex", i + 1, i, {"to": me})
        # «نَحْنُ طَالِبٌ», «أَنْتِ مُعَلِّمٌ»
        if f.pk == "pron" and nb and N(n) and not n.al and not n.e and not n.jp and not n.j and not has("^[وف]?(?:هو|هي)$", f.c) and (not p or p.bd or f.bd) and not (n2 and N(n2) and not n2.jp and not n2.j and not (adj(n2) and tan(n2))) and (S(n) == "r" and tan(n) or not vow(n.w)):
            a = (PRON.get(f.c) or [None])[0]; t = re.sub("ة$", "", n.c); y = sex(n); one = not has("^(?:كثير|قليل)ة?$", n.c) and (y.n == "s" and y.h and not name(n) or adj(n) or t in D.trade); g = "f" if n.c.endswith("ة") else "m"; me = "m" if f.w.endswith("ت\u064E") else "f"
            if a in (2, 5, 8, 11, 13) and one and n.c not in D.humPl: put("khabarMany", i + 1, i, {"to": "m" if a in (2, 8, 13) else "f"})
            elif a in (6, 9) and one and f.c == "انت" and has("ت[\u064E\u0650]\\Z", f.w) and me != g and n.c not in D.manTa and not (g == "m" and has("^(?:" + LORDS + ")$", n.c)): put("khabarSex", i + 1, i, {"to": me})
            elif a in (6, 9, 12) and y.n == "p": put("khabarOne", i + 1, i)
        # «يَا الْوَلَدُ»
        if f.k == "p" and f.c == "يا" and nb and N(n) and n.al and not has("^(?:له|ل)$", n.c) and not key(n.w).endswith("لله"): put("yaAl", i, i + 1)
        # «أُحِبُّ أَقْرَأُ»: the verb of wanting wants أَنْ
        if V(f) and f.s and not f.e and has(r"^(?:احب|اراد|استطاع)\+?$", f.l) and nb and V(n) and n.s and not n.j and has("^(?:mudari|mansub)", n.t) and any(x in w for x in who(n)): put("an", i + 1, i)
        # a present verb with no word before it that takes its raf away
        if V(f) and f.s and has("^(?:mudari|mansub|majzum)", f.t) and not f.e and not f.j and w and not any(q.k != "n" or q.pk and q.pk != "pron" and q.pk != "ishara" or q.jp for q in F[:i]) and i < 3 and (i == 0 or head(F, i - 1) or p.pk == "pron" or i == 2 and head(F, 0)):
            m = "" if not has("^[يتأن]", f.w) or p and (has("^ا?بن$", p.c) or not opened(p) and not p.pk) else mood(f)
            if m == "x" and f.i in (2, 8, 9) and has("^[يت]", f.c) or (m == "a" or m == "o" and not (n and n.al)) and not has("^[وف]", f.c) and L > 1: put("noMood", i, i, {"to": "n" if m == "x" else "u"})
        # 5: this and that, who
        th = this(f)
        if th and nb and N(n) and not n.j and not n.jp:
            y = sex(n); con = n.al or n.e and i == 0 and L <= 3 and not n2 and (n.c in D.thingF or n.c in D.masc or y.h) or S(n) == "r" and i == 0 and n.c in D.thingF and not n.e or y.h and not adj(n) or tan(n) and S(n) == "r" and i == 0 and n.c not in D.idea and (n.c in D.masc or n.c in D.thingF or n.c in D.fem or n.c in D.place or y.n == "t" or n.c.endswith("ة") and n.l and n.s) or not vow(n.w) and i == 0 and (n.c in D.masc or n.c in D.thingF)
            if y.g and con:
                want = y.g if y.n == "s" else "f" if y.n == "t" else "p"
                if want != th and not (p and V(p) and name(n)) and not (p and N(p) and mudaf(p) and S(n) and S(n) != "j") and not (th == "f" and y.n == "p"): put("this", i, i + 1, {"to": want})
        wq = WHO.get(re.sub("^[وف]?(?=ال)", "", f.c), "") if f.pk == "mawsul" else ""
        if wq and p and N(p) and not f.bd and p.al and not (g2 and N(g2) and not g2.al and not g2.e):
            y = sex(p)
            if y.g and not adj(p) and (y.h or D.known(p.c)) and not (g2 and V(g2) and SAY.search(g2.l)):
                want = y.g if y.n == "s" else "f" if y.n == "t" else "p" if y.g == "m" else ""
                if want and want != wq and not (y.n == "p" and wq == "f"): put("who", i, i - 1, {"to": want})
        # 6: لَمْ, لَنْ and the mood
        m0 = re.search("^[وف]?ا?(لم|لن)$", f.c) if f.k == "p" or f.pk == "istif-ism" else None; lm = m0[1] if m0 else ""; plain = not vow(f.w)
        if (lm and "ل\u0650" not in f.w or has("^(?:[وف]?سوف)$", f.c) and f.k == "p") and nb and V(n) and n.s and not n.j and not (n.e and n.t.startswith("mazi")):
            m = mood(n); want = {"لم": "o", "لن": "a"}.get(lm, "u"); past = n.t.startswith("mazi")
            if past and not (plain and (ask or not has("^(?:لم|لن)$", f.c) or has("^[تنا]", n.c))) and not (has("^[تنا]", n.c) and n.w.endswith("\u0652") and not n.w.endswith("ت\u0652")) and (not has("^[يتنا]", n.c) or n.c[:1] == n.l[:1]): put("lamPast", i + 1, i, {"to": want})
            elif past and not (plain and ask) and has("^[تنا]", n.c) and has("[\u064E\u064F]?[تو][\u064F\u0652]?ا?\\Z", n.w) and vow(n.w): put("lamPast", i + 1, i, {"to": want})
            elif has("^(?:mudari|mansub|majzum)", n.t) and lm:
                if m in ("n", "u") or want == "o" and m == "a" or want == "a" and m == "o" and n2 and not n2.bd: put("mood", i + 1, i, {"to": want})
                elif want == "o" and not n.e and n.i in (0, 3, 6, 12, 13) and (has("[يى]\\Z|\u064Fو\\Z", n.w) or has("[ويا]\u0652?[ء-ي]\u0652\\Z", n.w) and not has("[\u064E][وي]\u0652?[ء-ي]\u0652\\Z", n.w)): put("mood", i + 1, i, {"to": want})
        if f.k == "p" and has("^(?:ان|كي|لكي)$", f.c) and not f.e and has("ن\u0652?\\Z|ي\u0652?\\Z", f.w) and "\u0651" not in f.w and nb and V(n) and n.s and not n.e and n.t.startswith("mudari") and mood(n) in ("u", "n") and (f.c != "ان" or p and V(p) and has("^(?:اراد|احب|استطاع|رجا|طلب|امر|رغب|وعد|حاول|ود|خاف|رفض|قرر)", p.l) and "أ" in f.w): put("mood", i + 1, i, {"to": "a"})
        # 7: the ending of a noun
        if N(f):
            if f.al and tn and not f.c.startswith("الله"): put("alTan", i, i)
            else:
                e = ending(F, i)
                if e: put(ENDS.get(e[1], e[1]), i, i - 1, {"to": e[0]})
            if f.c5 and f.c5 != "a" and p and V(p) and p.s and not p.e and not p.kn and not f.bd and not f.j and who(p) and all(x > 5 for x in who(p)) and not SAY.search(p.l): put("object", i, i - 1, {"to": "nasb"})
            if f.c5 and f.c5 != "j" and p and not p.e and not f.bd and (p.k == "p" and p.pk == "jarr" and JAR.search(p.c) and not p.w.startswith("مَ") or N(p) and NEAR.search(p.c) and "إ" not in p.w): put("jarr", i, i - 1, {"to": "jarr"})
            if p and N(p) and tan(p) and not f.bd and f.al and st == "j" and not f.jp and not f.j and not weak(p) and not adj(p) and not adj(f) and "j" not in S(p) and not jarr_ok(F, i): put("mudafTan", i - 1, i)
            if p and N(p) and p.al and not p.e and not f.bd and f.al and st == "j" and not f.jp and not f.j and not adj(p) and not adj(f) and D.known(p.c) and D.known(f.c) and S(p) in ("r", "a") and not (g2 and V(g2) and not g2.e and any(x in (0, 3) for x in who(g2))) and not jarr_ok(F, i): put("mudafAl", i - 1, i)
            if adj(f) and p and N(p) and not f.bd and not f.j and not f.jp and not p.e and not name(p) and not adj(p) and sex(p).g and sex(p).n == "s" and adj(f) == sex(p).g:
                if f.al and tan(p) and S(p) == st: put("naatAl", i, i - 1, {"to": 0})
                elif not f.al and tn and p.al and st == "j" and S(p) == "j" and not (n and not n.bd and N(n) and not n.jp):
                    lone = not n and not any(q.k != "n" or q.pk or S(q) == "r" for q in F[1:i]) and N(F[0]) and S(F[0]) == "r" and adj(f) == sex(F[0]).g
                    if lone: put("khabar", i, 0, {"to": "raf"})
                    else: put("naatAl", i, i - 1, {"to": 1})
            if adj(f) and tn and nb and N(n) and not n.j and not n.jp and tan(n) and not n.al and S(n) == st and (n.c in D.masc or n.c in D.thingF) and not adj(n) and not (p and N(p) and not f.bd and tan(p)) and not f.j and adj(f) == sex(n).g: put("adjFirst", i, i + 1)
            num = re.sub("ة$", "", f.c)
            if has("^(?:عشر|ثلاث|اربع|خمس|ست|سبع|ثمان|تسع)(?:ون|ين)$", f.c) and not f.e and not f.al and not (p and N(p) and not f.bd and not f.j and sex(p).n in ("p", "t")) and nb and N(n) and not n.al and not n.e and not n.j and not n.jp and sex(n).n in ("p", "t"): put("countMany", i + 1, i)
            if num in NUM and not f.al and not f.e and not tn and nb and N(n) and not n.al and not n.e:
                y = sex(n); teen = p and N(p) and (f.c.startswith("عشر") or re.sub("ة$", "", p.c) in NUM)
                if not teen and not n.pl and S(n) not in ("r", "a") and (n.l != "" or D.known(n.c)) and y.n == "s" and (n.c in D.masc or n.c in D.thingF or y.h) and n.c not in D.both: put("countOne", i + 1, i)
                if S(n) not in ("r", "a"):
                    if n.c in D.both: l = ""
                    elif n.c in D.plF: l = "f"
                    elif n.c in D.thingPl: l = "m"
                    elif y.n == "p": l = y.g
                    elif n.pl and n.l: l = "" if n.l in D.both else "f" if n.l.endswith("ة") and n.l not in D.manTa or n.l in D.fem else "m" if n.l in D.masc or n.l in D.beingM else ""
                    else: l = "f" if n.c.endswith("ات") and (n.c[:-2] + "ة" in D.beingF or n.c[:-2] + "ة" in D.thingF) else ""
                    if l and (l == "f") == f.c.endswith("ة"): put("number", i, i + 1, {"to": "f" if l == "m" else "m"})
        # 9: the verb and its letter
        q = D.need.get(f.l) if V(f) else None
        if q and f.s and not f.e and w and not f.t.startswith("majhul") and nb:
            k = i + 1; bare = plainAll; own = all(x not in (0, 3) for x in w) or bare and len(w) == 4 and has("^(?:ذهب|سافر|رجع|عاد)$", f.l) and N(n) and n.c in D.place
            if not own and N(n) and (S(n) == "r" or bare and sex(n).h and n.al) and (n.al or n.e or name(n) or tan(n)) or not own and N(n) and n.e and sex(n).h: k += 1; own = True
            x = at(F, k)
            if own and N(x) and not x.bd and not x.j and not x.jp and x.c not in D.time and not adj(x) and not (p and p.pk == "mawsul"):
                sx = S(x); here = x.c in D.place; y = sex(x); nx = at(F, k + 1); obj = here and (x.al or x.c in D.city or tan(x) or x.e or name(x) or nx and N(nx) and nx.al)
                if (y.h and not bare and "a" in sx and (x.al or name(x) or x.e) and not (nx and (N(nx) or nx.c == "الى"))) if q.get("h") else obj if q.get("go") else (not bare and ("a" in sx or sx == "r" and k == i + 1 and x.al) and not (x.e and not y.h) and (x.l or x.c) != f.l.replace("+", "") and (x.al or x.c in D.masc or here or y.h or x.c.endswith("ة") and y.g and x.c not in D.idea) or x.e and x.c not in D.idea and y.h and k > i and any(u > 5 for u in w)): put("letter", i, k, {"to": q["l"], "n": q["n"], "of": q["of"], "bare": q["obj"]})
    # the order of words: a remark
    if 3 <= L <= 7:
        f, v, b = F[0], F[-1], F[1]
        if f.k == "n" and V(v) and v.s and not v.e and (f.pk == "pron" or N(f) and (S(f) == "r" or f.e and not S(f)) and definite(f)) and any(x in asked(f) for x in who(v)) and all(N(q) and S(q) != "r" and not q.j or q.pk == "jarr" and q.c == "الى" for q in F[1:-1]) and not any(q.k == "p" and q.pk != "jarr" for q in F) and (b.pk == "jarr" or N(b) and S(b) == "a"): put("order", L - 1, 1, None, "remark")
    verb = {x for m in out if has("^(?:verb|letter|person)", m["r"]) for x in (m["i"], m["j"])}; seen = set(); res = []
    for m in sorted((m for m in out if not (m["r"] in ("object", "naat", "mudaf") and m["i"] in verb)), key=lambda m: (m["i"], m["kind"] == "remark")):
        if m["i"] not in seen: seen.add(m["i"]); res.append(m)
    return res


def write(f, k):
    w = f.w; T = {"raf": "\u064F\u064C", "nasb": "\u064E\u064B", "jarr": "\u0650\u064D"}.get(k)
    if not T or f.k != "n": return ""
    if f.c5: return re.sub("([بخ])[\u064E\u064F\u0650]?[واي]\u0652?(\u0647[\u064F\u0650])?", lambda m: m[1] + {"raf": "\u064Fو", "nasb": "\u064Eا", "jarr": "\u0650ي"}[k] + (("ه\u0650" if k == "jarr" else "ه\u064F") if m[2] else ""), w, count=1)
    if has("\u064Fونَ?\\Z", w) and len(f.c) >= 5 and not one(f): return w if k == "raf" else re.sub("\u064Fون(\u064E?)\\Z", "\u0650ين\\1", w)
    if has("\u0650\u0651?ينَ?\\Z", w) and len(f.c) >= 5 and f.l != f.c: return re.sub("\u0650(\u0651?)ين(\u064E?)\\Z", "\u064F\\1ون\\2", w) if k == "raf" else w
    if has("ي\u0652نِ?\\Z", w) and len(f.c) >= 4 and f.l != f.c: return re.sub("ي\u0652ن(\u0650?)\\Z", "ان\\1", w) if k == "raf" else w
    if w.endswith("انِ") and len(f.c) >= 5 and (not f.pl or dual(f)) and f.l != f.c: return w if k == "raf" else re.sub("ان(\u0650?)\\Z", "ي\u0652ن\\1", w)
    fem = f.c.endswith("ات") and len(f.c) >= 4 and k == "nasb"
    if f.e:
        m = ENC.search(w)
        if not m or m[1] == "\u0652": return ""
        v = "\u0650" if fem else T[0]; return w[:m.start()] + v + re.sub("^(\u0651?ه)[\u064F\u0650]", "\\1" + ("\u0650" if v == "\u0650" else "\u064F"), m[0][1:])
    m = re.search("^(.*[ء-ي])([\u064B-\u0650])(\u0651?)([اى]?)\\Z", w)
    if not m or m[4] == "ى": return ""
    tn = tan(f)
    if tn and weak(f) and not m[3]: return ""
    v = ("\u064D" if tn else "\u0650") if fem else "\u064E" if k == "jarr" and not tn and not f.al and name(f) else T[1 if tn else 0]
    return m[1] + v + m[3] + ("ا" if tn and v == "\u064B" and not has("ة$|اء$|أ$", m[1]) else "")
