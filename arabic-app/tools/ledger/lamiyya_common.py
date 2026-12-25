"""v371-S — Baḥraq's «فتح الأقفال وحل الإشكال بشرح لامية الأفعال» (al-Sharḥ al-Kabīr on Ibn Mālik's Lāmiyyat al-Afʿāl, Shamela 133416):
the cut shared by the ledger (lamiyya_ledger.py) and its check. Nothing here is typed Arabic: every verse and every ruling sentence is
cut from research/sources/lamiyyat-al-afal-bahraq-src.txt by line number and by its own parentheses.

The e-text quotes the matn in «( … ... … )» — a whole bayt, or a hemistich with the other half dotted out («.. .. ..») where the
commentary takes the verse in pieces. The commentator also quotes his OWN lines («وقد نظمت ذلك فقلت», «فقلت») and other poets' verses
(«قال الشاعر», «كقوله»). An ANCHOR is a quote of the matn: a quote whose last hemistich keeps the qaṣīda's rhyme (ـلا / ـلى), or a dotted
hemistich of one, that is not a shāhid; its RULING is the commentary that follows, to the next anchor; its first sentence is stored."""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, "research/sources/lamiyyat-al-afal-bahraq-src.txt")
HAR = re.compile('[ً-ْٰـ]')
def bare(s): return HAR.sub('', s).replace('أ', 'ا').replace('إ', 'ا').replace('آ', 'ا').replace('ٱ', 'ا').replace('ى', 'ي').replace('ة', 'ه')
def letters(s): return re.sub(r'[^ء-ي]', '', bare(s))
QUOTE = re.compile(r'\(([^()]{4,260}?\.\.\.[^()]{0,260}?)\)')
# the book's five bābs, by the Shamela heading the page carries (the order of the book)
BABS = [("intro", "مقدمة المؤلف"), ("mujarrad", "باب أبنية الفعل المجرد وتصاريفه"), ("mazid", "باب أبنية الفعل المزيد فيه"),
        ("fail", "باب أبنية أسماء الفاعلين والمفعولين"), ("masadir", "باب أبنية المصادر"), ("mafal", "باب المفعل والمفعل")]
def lines():
    """[(line no, shamela page, printed page, section, text, in_hashiya)] for every text line of the source."""
    out, p, pr, sec, hs = [], None, None, "", False
    for i, l in enumerate(open(SRC, encoding="utf-8").read().split("\n"), 1):
        m = re.match(r'^=== p\. (\d+) \(([^)]*)\) \[(.*)\] ===$', l)
        if m: p, pr, sec, hs = int(m.group(1)), m.group(2), m.group(3), False; continue
        if l.startswith("--- hashiya ---"): hs = True; continue
        if not l.strip() or l.startswith("# "): continue
        out.append((i, p, pr, sec, l, hs))
    return out
def halves(q):
    a, b = q.split("...", 1)
    real = lambda h: [w for w in h.split() if letters(w)]
    return a, b, real(a), real(b)
def rhymes(q):
    if "..." not in q: q = q + " ..."
    a, b, ra, rb = halves(q)
    tail = letters(b if rb else a)
    return bool(re.search(r'(لا|لي)$', tail))
NAZM = re.compile(r'نظمت|فقلت|وقلت\s*:?\s*$|وقد قلت|ذيلت|وزدت')
SHAHID = re.compile(r'قال الشاعر|كقوله|كقول|قول الشاعر|وقوله تعالى|وأنشد|أنشده|ومنه قوله|كما قال|قال الآخر|وقال آخر|قول الآخر')
def anchors():
    """The matn's anchors in book order: {id, line, k, ar (the quote verbatim), page, printed, section, bab, by: matn | nazm}."""
    L = lines(); out, seen, bab = [], set(), "intro"
    for idx, (i, p, pr, sec, l, hs) in enumerate(L):
        for b, title in BABS:
            if sec == title or ("[[" + title + "]]") in l: bab = b
        if hs: continue
        k = 0
        # a hemistich of the matn the e-text prints without its parentheses, or in parentheses without the «...»: a short line (or quote)
        # in the qaṣīda's rhyme that is not a heading, a note or a sentence of the commentary (no colon)
        extra = [m for m in re.finditer(r'\(([^()]{8,200})\)', l) if "..." not in m.group(1) and len([w for w in m.group(1).split() if letters(w)]) >= 3
                 and rhymes(m.group(1) + " ...") and not SHAHID.search(l[max(0, m.start() - 60):m.start()]) and not re.search(r'تمنها|تعالى', l[max(0, m.start() - 30):m.end()])]
        whole = ("(" not in l and len(l.strip()) <= 120 and ":" not in l and not l.lstrip().startswith("[") and rhymes(l + " ..."))
        for m in extra:
            q = m.group(1); key = letters(q)
            if key in seen: continue
            seen.add(key); k += 1
            out.append({"id": f"lam:L{i}" + (f".{k}" if k > 1 else ""), "line": i, "ar": q.strip(), "page": p, "printed": pr, "section": sec, "bab": bab, "by": "matn"})
        if whole and letters(l) not in seen:
            seen.add(letters(l)); k += 1
            out.append({"id": f"lam:L{i}" + (f".{k}" if k > 1 else ""), "line": i, "ar": l.strip().rstrip(")").strip(), "page": p, "printed": pr, "section": sec, "bab": bab, "by": "matn"})
        for m in QUOTE.finditer(l):
            q = m.group(1); a, b2, ra, rb = halves(q)
            if len(ra) + len(rb) < 3: continue
            before = l[max(0, m.start() - 90):m.start()]
            prev = L[idx - 1][4][-90:] if idx and not before.strip() else ""
            ctx = before + " " + prev
            if SHAHID.search(ctx[-60:]): continue
            ok = rhymes(q) or (not rb and idx + 1 < len(L) and QUOTE.search(L[idx + 1][4]) is not None)
            if not ok: continue
            key = letters(q)
            if key in seen: continue
            seen.add(key); k += 1
            by = "nazm" if NAZM.search(ctx[-70:]) else "matn"
            # the commentator's own lines run on: a quote-only line right after one of his is his too
            if by == "matn" and not before.strip() and out and out[-1]["by"] == "nazm" and out[-1]["line"] in (i - 1, i - 2) and re.fullmatch(r'\s*(\([^()]*\)\s*)+', l): by = "nazm"
            out.append({"id": f"lam:L{i}" + (f".{k}" if k > 1 else ""), "line": i, "ar": q.strip(), "page": p, "printed": pr, "section": sec,
                        "bab": bab, "by": by})
    out.sort(key=lambda a: (a["line"], a["id"]))
    # the commentary span of each anchor: to the next anchor (matn lines only, notes left out)
    for n, a in enumerate(out):
        a["to"] = (out[n + 1]["line"] if n + 1 < len(out) else L[-1][0] + 1) - 1
    return out
def ruling(a, L=None):
    """The ruling's first sentence: the text after the anchor's quote (same line) or the next matn line, cut at the first full stop,
    ≤ 360 characters, verbatim. Returns (text, line)."""
    L = L or lines()
    for (i, p, pr, sec, l, hs) in L:
        if i < a["line"] or i > a["to"] or hs: continue
        t = l
        if i == a["line"]:
            q = t.find("(" + a["ar"]); t = t[q + len(a["ar"]) + 2:] if q >= 0 else ""
        t = QUOTE.sub("", t).strip()
        if len(letters(t)) < 12: continue
        m = re.search(r'^(.{20,360}?[.؛])(?:\s|$)', t)
        return ((m.group(1) if m else t[:360]).strip(), i)
    return ("", None)
