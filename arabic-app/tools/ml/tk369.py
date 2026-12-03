# -*- coding: utf-8 -*-
"""tk369.py — what the v369 vowelling tools share: the corpus split by BOOK, the sentence cutter, the «is this word fully vowelled» test.
No file is read at import. Run every tool that reads a downloaded file with `python3 -I` (downloads are untrusted data).

The corpus is Tashkeela (T. Zerrouki & A. Balla, «Tashkeela: Novel corpus of Arabic vocalized texts», Data in Brief 11, 2017; GPL-2.0),
taken from huggingface.co/datasets/community-datasets/tashkeela (97 Shamela books, one row each, ≈ 620 M characters). Nothing of it is
shipped as text: the app carries counts and weights derived from the TRAIN books only (tools/ml/train_tashkil.py).

The split is drawn here, once, by title and a seeded shuffle — before any book was opened:
  genre lists by title (ḥadīth / adab = classical prose, sīra, raqāʾiq / uṣūl / fiqh = the rest);
  random.Random(369).shuffle(each list of books of 0.2–8 M characters); the first k are LOCKED, the next k DEV-side, the rest TRAIN.
LOCKED books are never read by a person and no weight is fitted to them; DEV-side books calibrate the certainty tiers and may be read.
"""
import random, re, unicodedata

MARKS = "ً-ْٰ"
MARK = re.compile("[" + MARKS + "]")
LET = "ء-غف-يٱ"
WORD = re.compile("^[" + LET + MARKS + "ـ]+$")
QMARK = re.compile("[ۖ-ۭؕ-ؚ]")      # the muṣḥaf's small marks
SEED = 369

HADITH = ["موطأ مالك", "صحيح مسلم", "مسند أحمد", "مستخرج أبي عوانة", "الآحاد والمثاني", "تقريب الأسانيد وترتيب المسانيد",
          "السنن الكبرى للبيهقي وفي ذيله الجوهر النقي", "إتحاف المهرة لابن حجر"]
ADAB = ["أدب الدنيا والدين", "الآداب الشرعية", "المدخل للعبدري", "الزواجر عن اقتراف الكبائر", "غذاء الألباب في شرح منظومة الآداب",
        "سيرة ابن هشام", "مغازي الواقدي", "الروض الأنف", "تاريخ الإسلام 1 و 2 المشكول", "صحيفة السجادية", "أخلاق حملة القرأن",
        "مبعث النبى صلى الله عليه وسلم", "فضائل مجالس الذكر", "الاعتصام."]
USUL = ["التقرير والتحبير", "حاشية العطار على شرح الجلال المحلي على جمع الجوامع", "أنوار البروق في أنواع الفروق", "الأشباه والنظائر",
        "القواعد لابن رجب", "الورقات في أصول الفقه", "كشف الأسرار", "إعلام الموقعين عن رب العالمين",
        "غمز عيون البصائر في شرح الأشباه والنظائر", "البحر المحيط", "متن سلم الوصول إلى علم الأصول", "نخبة الفكر",
        "شرح مختصر في أصول العقائد الدينية"]
K_LOCKED = {"hadith": 1, "adab": 2, "usul": 1, "fiqh": 2}
SIZE = (200_000, 8_000_000)


def book_name(path):
    """the row's `book` field → the title"""
    n = path.split("::")[0].split("texts.txt/")[-1]
    return re.sub(r"\.txt$", "", n).strip()


def genre_of(name):
    if name in HADITH: return "hadith"
    if name in ADAB: return "adab"
    if name in USUL: return "usul"
    return "fiqh"


def split_books(sizes):
    """sizes: {title: characters} → {title: {"genre", "split"}}. Deterministic: sorted titles, one seeded shuffle per genre."""
    out = {n: {"genre": genre_of(n), "split": "train", "chars": sizes[n]} for n in sizes}
    for g in ("hadith", "adab", "usul", "fiqh"):
        pool = sorted(n for n in sizes if genre_of(n) == g and SIZE[0] <= sizes[n] <= SIZE[1])
        random.Random(SEED).shuffle(pool)
        k = K_LOCKED[g]
        for n in pool[:k]: out[n]["split"] = "locked"
        for n in pool[k:2 * k]: out[n]["split"] = "dev"
    return out


def nfc(s): return unicodedata.normalize("NFC", s)
def bare(w): return MARK.sub("", w).replace("ـ", "")
def fold(w): return re.sub("[أإآٱ]", "ا", bare(w)).replace("ى", "ي")


def per_letter(w):
    out = []
    for ch in w:
        if ch == "ـ": continue
        if MARK.match(ch):
            if out: out[-1][1] += ch
        else: out.append([ch, ""])
    return out


def wcode(w, implicit=False):
    """2 = every letter that needs a mark has one (the word counts for «whole word»); 1 = only the ending is unwritten (counts for
    «stem»); 0 = partly vowelled (not counted). A letter needs no mark when it is ا / ى / آ / ٱ, an unmarked «إ» (the seat says
    kasra), a و / ي after a vowelled letter (the long vowel, or a diphthong whose sukūn the print leaves out), the letter before
    an alif (its fatḥa), or the article's lām. implicit=True (the Tanzil text): an unmarked consonant is a sukūn by that text's own convention."""
    L = per_letter(nfc(w).replace("اً", "ًا").replace("ىً", "ًى")); n = len(L)
    if not n: return 0
    miss = []
    for i, (c, m) in enumerate(L):
        if m: continue
        pm = L[i - 1][1] if i else ""
        if c in "اىآٱإ": continue
        if c in "وي" and i and pm and "ْ" not in pm: continue
        if i + 1 < n and L[i + 1][0] == "ا" and not L[i + 1][1] and not (c == "و" and i + 2 == n): continue   # the fatḥa before an alif
        if c == "ل" and i and i + 1 < n and "ّ" in L[i + 1][1] and L[i - 1][0] in "اٱل": continue
        if c == "ل" and i and L[i - 1][0] in "اٱ" and not L[i - 1][1] and all(x[0] in "وفبكل" for x in L[:i - 1]) and i <= 3: continue   # the article's lām
        if implicit and i: continue
        miss.append(i)
    if not any(m for _, m in L): return 0
    if not miss: return 2
    if miss == [n - 1] or (miss == [n - 2] and L[n - 1][0] in "اى"): return 1
    return 0


STRONG = re.compile(r"[.\n\r؟?!{}()\[\]«»\"“”0-9٠-٩a-zA-Z*=/|\\<>#_…]+")
WEAKSEP = re.compile(r"[،؛:,;\-–—]")


def units(text):
    """a book's text → runs of words between strong stops (a full stop, a line end, a bracket, a figure). Each run is a list of
    tokens; a token is a word with any «،» «؛» «:» that followed it still attached, as a typist writes it."""
    for raw in STRONG.split(text):
        toks = []
        for t in raw.split():
            core = WEAKSEP.sub("", t)
            if not core:
                if toks and not WEAKSEP.search(toks[-1][-1]) and t[0] in "،؛:,;": toks[-1] += {",": "،", ";": "؛"}.get(t[0], t[0])
                continue
            m = re.match(r"^([،؛:,;\-–—]*)(.*?)([،؛:,;\-–—]*)$", t)
            w = m.group(2)
            if not WORD.match(w) or WEAKSEP.search(w):
                if toks: yield toks
                toks = []; continue
            tail = m.group(3)[:1]; tail = {",": "،", ";": "؛"}.get(tail, tail) if tail in "،؛:,;" else ""
            toks.append(w + tail)
        if toks: yield toks


def pieces(toks, lo=4, hi=25):
    """a run → sentences of lo…hi words: the run itself if it fits, else its clauses between «،» «؛» «:», neighbours joined while they fit"""
    if lo <= len(toks) <= hi: yield toks; return
    if len(toks) < lo: return
    cl = []; cur = []
    for t in toks:
        cur.append(t)
        if WEAKSEP.search(t[-1]): cl.append(cur); cur = []
    if cur: cl.append(cur)
    acc = []
    for c in cl:
        if len(acc) + len(c) <= hi: acc += c
        else:
            if lo <= len(acc) <= hi: yield acc
            acc = c if len(c) <= hi else []
    if lo <= len(acc) <= hi: yield acc


def clean_tok(t): return WEAKSEP.sub("", t)


def ngrams(words, n):
    f = [fold(clean_tok(w)) for w in words]
    return [" ".join(f[i:i + n]) for i in range(len(f) - n + 1)]
