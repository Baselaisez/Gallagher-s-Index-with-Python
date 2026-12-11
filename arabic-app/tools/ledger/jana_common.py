"""v365-N (tag jana365) — al-Janā al-dānī: reading research/sources/al-jana-al-dani-src.txt into its ḥarfs (shared by jana_toc.py and
jana_ledger.py). The LETTERS are the witness: key() folds harakāt and alif forms (as shudhur2_common)."""
import re, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, "research/sources/al-jana-al-dani-src.txt")
HAR = re.compile(r'[ً-ْٰـ]')
def key(s): return re.sub(r'[أإآٱ]', 'ا', HAR.sub('', s)).replace('ى', 'ي').replace('ة', 'ه')
NOT_HARF = re.compile(r'^(تنبيه|تنبه|مسأل|فائدة|فرع)')
CHAPTERS = [("الباب الأول", "في الأحادي", 1), ("الباب الثاني", "في الثنائي", 2), ("الباب الثالث", "في الثلاثي", 3),
            ("الباب الرابع", "في الرباعي", 4), ("الباب الخامس", "في الخماسي", 5)]
# the Shamela table's ḥarf titles (the nav «فصول الكتاب»), which the e-text writes as a heading line, bracketed or bare
TITLES = """الهمزة|التاء|السين|الشين|الفاء|الكاف|اللام|الميم|النون|الهاء|الواو|الألف|الياء|إذ|أل|أم|إن المكسورة الهمزة|أن المفتوحة الهمزة|أو|آ|أي بفتح الهمزة|إي بكسر الهمزة|بل|ذا|عن|في|قد|كم|كي|لم|لن|لو|لا|مذ|مع|من|من بضم الميم|ما|هل|ها|هو وهي وهم|وا|وي|يا|أجل|إذن|ألا|إلى|أما|إن|أن المفتوحة الهمزة|أنا وأنت وأنت|أي بالمد|أيا|بجل|بلى|بله|ثم|جلل|جير|خلا|رب|سوف|عدا|عسى|على|كما|لات|ليت|ليس|منذ|متى|نعم|نحن وهما وهن|هيا|إذ ما|ألا بفتح الهمزة والتشديد|إلا بكسر الهمزة والتشديد|أمتا بفتح الهمزة|إما بكسر الهمزة|أنتم|إيا في إياك وأخواته|أيمن المستعمل في القسم|حتى|حاشا|كأن|كلا|لعل|لكن|لما|لولا|لوما|مهما|هلا|أنتما وأنتن""".split("|")
# a ḥarf whose heading the e-text dropped: (after the heading of, the book's own first words of the ḥarf)
DROPPED = [("الهمزة", "الباء", "الباء حرف مختص بالاسم، ملازم لعمل الجر.")]

def lines():
    """[(shamela page, printed page, line)] for every text line."""
    out = []; p = pr = None
    for l in open(SRC, encoding="utf-8").read().split("\n"):
        m = re.match(r'=== p\. (\d+) \(([^)]*)\)', l)
        if m: p, pr = int(m.group(1)), m.group(2); continue
        if p is not None and l.strip() and l.strip() != "--- hashiya ---": out.append((p, pr, l))
    return out

def harfs():
    """the book's ḥarfs in order: dict(name, chapter, start index, end index) over lines()."""
    L = lines(); heads = []; ch = 0
    for i, (p, pr, l) in enumerate(L):
        s = l.strip()
        for a, b, n in CHAPTERS:
            if s == a and i + 1 < len(L) and L[i + 1][2].strip() == b: ch = n
        b = s.strip("[]").strip()
        if ch and b in TITLES and not NOT_HARF.match(b) and (s.startswith("[") or s == b):
            heads.append({"title": b, "chapter": ch, "start": i})
        for after, title, first in DROPPED:
            if s.startswith(first): heads.append({"title": title, "chapter": ch, "start": i, "dropped_heading": True})
    for k, h in enumerate(heads):
        h["end"] = (heads[k + 1]["start"] if k + 1 < len(heads) else len(L))
        # a chapter heading inside the span closes it
        for j in range(h["start"] + 1, h["end"]):
            if any(L[j][2].strip() == a for a, _, _ in CHAPTERS): h["end"] = j; break
    return L, heads

ORDS = ["الأول", "الثاني", "الثالث", "الرابع", "الخامس", "السادس", "السابع", "الثامن", "التاسع", "العاشر", "الحادي عشر",
        "الثاني عشر", "الثالث عشر", "الرابع عشر", "الخامس عشر", "السادس عشر", "السابع عشر", "الثامن عشر", "التاسع عشر", "العشرون"]
ORD_RE = re.compile(r'(?:^|(?<=[:.] ))(?:و(?!الأول))?(' + "|".join(sorted(ORDS, key=len, reverse=True)) + r')\s*:\s*')   # «والثاني:» too
def ordinals(L, h):
    """every «<ordinal>:» that opens a line, or follows «: » / «. » inside one, in the ḥarf's span: [(line idx, char pos, n)]"""
    out = []
    for i in range(h["start"], h["end"]):
        for m in ORD_RE.finditer(L[i][2]):
            out.append((i, m.start(), ORDS.index(m.group(1)) + 1, m.end()))
    return out
