"""v371-F — al-Jāmī's «الفوائد الضيائية» (research/sources/fawaid-diyaiyya-jami-src.txt): the cut shared by the toc, the ledger and the check.
The commentary is MAMZŪJ: Ibn al-Ḥājib's matn runs inside it between “ … ”, a word or a phrase at a time. Joining the quotes in order gives
the matn back; a Kāfiya line of the shelf (the story al-kafiya, coverage_kafiya.json) is found in that joined stream by its letters, and the
commentary between its quotes and the next line's is Jāmī's on it. Nothing here is typed: every string is cut from the source file."""
import os, re, json
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, "research/sources/fawaid-diyaiyya-jami-src.txt")
HAR = re.compile('[ً-ْٰـ]')
def fold(s):
    s = HAR.sub('', s).replace('أ', 'ا').replace('إ', 'ا').replace('آ', 'ا').replace('ٱ', 'ا').replace('ى', 'ي').replace('ة', 'ه').replace('ؤ', 'ء').replace('ئ', 'ء')
    return re.sub(r'[^ء-ي ]+', ' ', s)
def words(s): return fold(s).split()
EDITION_FROM = "1:163"   # the study ends, the edited text (Jāmī's preface) begins on vol. 1 p. 163
def pages():
    """[(run, 'v:p', [lines])] of the edited text only"""
    out, cur, on = [], None, False
    for l in open(SRC, encoding="utf-8").read().split("\n"):
        m = re.match(r'^=== p\. (\d+) \((\d+:\d+)\) \[\] ===$', l)
        if m:
            on = on or m.group(2) == EDITION_FROM
            cur = (int(m.group(1)), m.group(2), []) if on else None
            if cur: out.append(cur)
            continue
        if cur and l.strip(): cur[2].append(l)
    return out
QUOTE = re.compile(r'“\s*(.*?)\s*”', re.S)
def stream():
    """the matn as Jāmī quotes it: (Q — the folded words of every quote in order, M — for each word: (page index, line index, char offset of
    the quote's end in that line)), plus the pages"""
    P = pages(); Q, M = [], []
    for pi, (run, vp, L) in enumerate(P):
        for li, l in enumerate(L):
            for m in QUOTE.finditer(l):
                for w in words(m.group(1)): Q.append(w); M.append((pi, li, m.end()))
    return Q, M, P
def find(ws, Q, start=0, need=None):
    """the first index i ≥ start where the words ws (folded) run in Q (all of them, or the first `need`)"""
    if not ws: return -1
    k = need or len(ws)
    for i in range(start, len(Q) - k + 1):
        if Q[i] == ws[0] and Q[i:i + k] == ws[:k]: return i
    return -1
def norm(w): return w[1:] if len(w) > 3 and w[0] in 'وف' else w
def best(ws, Q, Qn=None, min_score=0.6):
    """the window of Q where the line's words (a leading و / ف set aside) run in order, other quotes allowed between (≤ half the line's
    length again): (start, end, score) of the best, or None. Qn: Q normalised once."""
    Qn = Qn or [norm(x) for x in Q]
    ws = [norm(w) for w in ws if w not in ('و', 'ف')]
    if len(ws) < 2: return None
    best_ = None
    for i, q in enumerate(Qn):
        if q != ws[0]: continue
        j, hit, last = i + 1, 1, i
        lim = i + int(len(ws) * 1.6) + 3
        for w in ws[1:]:
            k = j
            while k < min(len(Qn), lim) and Qn[k] != w: k += 1
            if k < min(len(Qn), lim): hit += 1; last = k; j = k + 1
        sc = hit / len(ws)
        if sc >= min_score and (not best_ or sc > best_[2]): best_ = (i, last, sc)
        if sc == 1: break
    return best_
def text_stream():
    """every word of the edited text, folded, with (page index, line index) — the matn is found in the TEXT, not only between “ ”, because
    the e-text's quotes are not reliable (a gloss sometimes sits inside them, a matn word outside)"""
    P = pages(); T, M = [], []
    for pi, (run, vp, L) in enumerate(P):
        for li, l in enumerate(L):
            for w in words(l): T.append(norm(w)); M.append((pi, li))
    return T, M, P
def locate(ws, T, pos=None):
    """the best place of a Kāfiya line (its words, in order, Jāmī's glosses allowed between: span ≤ 3 × the line) → (start, end, score)"""
    ws = [norm(w) for w in ws if w not in ('و', 'ف')]
    if 'نحو' in ws[3:]: ws = ws[:ws.index('نحو', 3)]          # the ruling, not its example: Jāmī glosses the example in his own words
    ws = ws[:14]                                              # a long line is found by its head
    if len(ws) < 2: return None
    if pos is None:
        pos = {}
        for i, w in enumerate(T): pos.setdefault(w, []).append(i)
    anc = max(range(len(ws)), key=lambda k: (len(ws[k]), -len(pos.get(ws[k], []))))
    L = len(ws); out = None
    for p in pos.get(ws[anc], []):
        lo = max(0, p - 12 * L - 10); hi = min(len(T), p + 12 * L + 10)
        for s0 in range(lo, p + 1):
            if T[s0] not in ws[:3] and s0 != p: continue
            j, hit, first, last = s0, 0, None, None
            for w in ws:
                k = j
                while k < hi and T[k] != w: k += 1
                if k < hi: hit += 1; first = k if first is None else first; last = k; j = k + 1
            if first is None: continue
            sc = hit / L - 0.001 * (last - first)
            if not out or sc > out[2]: out = (first, last, sc)
    return out if out and out[2] >= 0.7 else None
