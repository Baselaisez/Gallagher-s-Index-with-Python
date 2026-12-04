"""v368-Q (tag qatr368) — Sharḥ Qaṭr al-Nadā: reading research/sources/sharh-qatr-al-nada-src.txt (shared by qatr_toc.py and
qatr_ledger.py). The e-text's vowels are mechanical: the LETTERS are the witness — key() folds harakāt, the alif forms, ى and ة
(as shudhur2_common / jana_common). find() gives back the SOURCE's own words for a run of letters."""
import re, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, "research/sources/sharh-qatr-al-nada-src.txt")
HAR = re.compile(r'[ً-ْٰـ]')
def key(s): return re.sub(r'[أإآٱ]', 'ا', HAR.sub('', s)).replace('ى', 'ي').replace('ة', 'ه')

def pages():
    """[dict(p, printed, section, lines=[(kind, text)])] — kind: matn / sharh / heading."""
    out = []; cur = None; kind = "sharh"; resume = "sharh"
    for l in open(SRC, encoding="utf-8").read().split("\n"):
        m = re.match(r'=== p\. (\d+) \(([^)]*)\) \[(.*)\] ===$', l)
        if m:
            cur = {"p": int(m.group(1)), "printed": m.group(2), "section": m.group(3), "lines": []}; out.append(cur); kind = resume = "sharh"; continue
        if cur is None or not l.strip(): continue
        m = re.match(r'--- (matn|sharh|heading) ---$', l)
        if m:
            if m.group(1) == "heading": resume = kind if kind != "heading" else resume
            kind = m.group(1); continue
        cur["lines"].append((kind, l))
        if kind == "heading": kind = resume
    return out

def runs():
    """the book as runs in order: [dict(kind, p (first page), section, text, toks=[(word, shamela page)])] — a matn run is everything from
    a «ص» to the next «ش» (across pages and headings; the mark itself is not in `text`), a sharh run likewise; a heading is its own run."""
    out = []; last = None
    for pg in pages():
        for kind, t in pg["lines"]:
            ws = t.split(); opens = ws[0] in ("ص", "ش")
            if kind == "heading":
                out.append({"kind": kind, "p": pg["p"], "section": pg["section"], "toks": [(w, pg["p"]) for w in ws]}); continue
            if last is None or last["kind"] != kind or opens:
                last = {"kind": kind, "p": pg["p"], "section": pg["section"], "toks": []}; out.append(last)
            last["toks"] += [(w, pg["p"]) for w in (ws[1:] if opens else ws)]
    out = [r for r in out if r["toks"]]
    for r in out: r["text"] = " ".join(w for w, _ in r["toks"]); r["p"] = r["toks"][0][1]
    return out

def printed():
    """shamela page → the edition's printed page"""
    return {pg["p"]: pg["printed"] for pg in pages()}

def find_at(want, toks, start=0):
    """index of the first run of words in toks[start:] whose letters are `want`'s (whole words), or -1"""
    ks = [key(w) for w, _ in toks]; w = key(want).split(); n = len(w)
    for i in range(start, len(toks) - n + 1):
        if ks[i:i + n] == w: return i
    return -1

def find(letters, text):
    """the substring of `text` whose letters (key) are `letters` (whole words), or None. Blank runs / line breaks count as one blank."""
    toks = text.split(); ks = [key(t) for t in toks]; want = key(letters).split()
    n = len(want)
    for i in range(len(toks) - n + 1):
        if ks[i:i + n] == want: return " ".join(toks[i:i + n])
    return None

def find_ex(want, toks):
    """(index, pre) — as find_at; failing that, the same words with the book's و / ف / ك joined to the first (pre = that letter)."""
    i = find_at(want, toks)
    if i >= 0: return i, ""
    ks = [key(w) for w, _ in toks]; w = key(want).split(); n = len(w)
    for i in range(len(toks) - n + 1):
        if ks[i + 1:i + n] == w[1:] and len(ks[i]) == len(w[0]) + 1 and ks[i][0] in "وفك" and ks[i][1:] == w[0]: return i, ks[i][0]
    return -1, ""
