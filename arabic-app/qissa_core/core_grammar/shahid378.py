# -*- coding: utf-8 -*-
"""(v377-QWD) The witness: which vowelled forms the classical books show for a bare word in the same grammatical slot. Twin of the page's Shahid378.

It ranks the readings an OPEN word already has, or keeps silent. It adds no reading, touches no ending and makes nothing certain;
a word the madrasa rules decided is never asked about."""
import math
import re
import unicodedata

MARKS = re.compile("[\u064B-\u0652\u0670\u0640]")
NOT_AR = re.compile("[^ء-ي]")
SETS = {
    "jarr": "من الى إلى على عن في حتى منذ رب", "zarf": "عند بعد قبل بين تحت فوق دون مع غير كل بعض سوى نحو مثل", "lam": "لم لما", "nasb": "ان أن لن كي لكي لئلا ألا",
    "la": "لا ما", "inna": "إن انه إنه لان لأن كأن لكن ليت لعل", "kana": "كان كانت يكون تكون كانوا ليس ليست صار صارت اصبح أصبح", "qad": "قد لقد سوف",
    "ya": "يا ايها أيها", "rel": "الذي التي الذين", "iza": "اذا إذا لو اذ إذ", "qala": "قال قالت قالوا يقول قلت",
}
CLASS = {w: k for k, v in SETS.items() for w in v.split()}
AL = re.compile("(?:[وف]?[بك]?ال|[وف]?لل)..")


def bare(w):
    return NOT_AR.sub("", MARKS.sub("", unicodedata.normalize("NFC", w or "").replace("ٱ", "ا")))


def before(prev):
    return "start" if not prev else CLASS.get(prev) or (prev[0] in "وف" and CLASS.get(prev[1:])) or ("al" if AL.match(prev) else "o")


def after(nxt):
    return "+" if nxt[:2] == "ال" and len(nxt) > 3 else ""


def slot(prev, nxt):
    """The slot between two bare neighbours: the class of the word before, and «+» when a word with «ال» follows."""
    return before(prev) + after(nxt)


def stem(w):
    """The word without its last vowel, one spelling for all books (no sukun written); '' when a letter inside lacks its mark."""
    u = []
    for c in unicodedata.normalize("NFC", w or "").replace("ٱ", "ا").replace("\u0640", "").replace("\u0670", ""):
        if "ء" <= c <= "ي": u.append([c, "", False])
        elif not u: return ""
        elif c == "\u0651": u[-1][2] = True
        elif "\u064B" <= c <= "\u0652": u[-1][1] = c
        else: return ""
    if len(u) < 2: return ""
    end = len(u) - 1
    if u[end][0] in "اى" and (u[end - 1][1] == "\u064B" or u[end][1] == "\u064B"): u[end][1] = ""; end -= 1      # كِتَابًا: the seat of the tanwin
    out = ""
    for i, (c, v, d) in enumerate(u):
        if i >= end: out += c + ("\u0651" if d else ""); continue
        p = u[i - 1] if i else ("", "", False)
        if v and v != "\u0652": out += c + ("\u0651" if d else "") + v; continue
        if d: return ""
        if not v:
            long = c in "اى" or c == "و" and p[1] == "\u064F" or c == "ي" and p[1] == "\u0650"
            lam = c == "ل" and (p[0] == "ا" and not p[1] and i < 4 or u[i + 1][2] and u[i + 1][0] == "ل")      # «ال»: assimilated, or a sukun many prints leave out
            if not (long or lam or c == "ا"): return ""
        out += c
    return out


PRON = re.compile("(?:هما|كما|هم|هن|كم|كن|ها|نا|ه|ك)$")
CLOSED = set(CLASS) | set("من هل هو هي هم ثم اي أي او أو ام أم بل نعم اما أما انما إنما كم".split())
CODE = {"\u064E": "a", "\u064F": "u", "\u0650": "i", "\u064B": "f", "\u064C": "n", "\u064D": "k", "": "-"}
SLOTS = {k + p: chr(97 + 2 * i + j) if 2 * i + j < 26 else chr(39 + 2 * i + j) for i, k in enumerate(["start", "o", "al", *SETS]) for j, p in enumerate(("", "+"))}


def closed(b):
    return b in CLOSED or b[:1] in "وف" and b[1:] in CLOSED


def frame(st):
    """The stem's marks, one character a letter (capital = with a shadda, «=» a shadda alone). The vowel before an attached pronoun is the word's
    ending («قَوْلُهُ / قَوْلِهِ»): it is left out, the ending belongs to the nahw engines."""
    if not st: return ""
    u = []
    for c in st:
        if "ء" <= c <= "ي": u.append([c, "", False])
        elif c == "\u0651": u[-1][2] = True
        else: u[-1][1] = c
    b = "".join(x[0] for x in u); m = PRON.search(b) if len(b) > 3 else None
    if m: u[m.start() - 1][1] = ""
    return "".join("=" if d and not v else CODE[v].upper() if d else CODE[v] for _, v, d in u)


def level(n):
    """A count in half steps of log2, one character (0-9 a-z): 1 → 0, 2 → 2, 1000 → k."""
    q = min(35, round(2 * math.log2(n))); return chr(48 + q) if q < 10 else chr(87 + q)


def count(c):
    return 2 ** ((ord(c) - (48 if c < "a" else 87)) / 2)


def pack(rows, nmin=3, books=2, share=0.004):
    """rows (bare, stem, slot, n, books) → the page's table, one sorted line a word: «bare TAB frame.TOTAL[slot level …] …», commonest first."""
    T = {}
    for b, st, k, n, bs in rows:
        if closed(b) or len(b) < 2: continue
        f = frame(st)
        if not f: continue
        e = T.setdefault(b, {}).setdefault(f, [0, set(), {}]); e[0] += n; e[1] |= set(bs); e[2][k] = e[2].get(k, 0) + n
    out = []
    for b in sorted(T):
        E = {f: e for f, e in T[b].items() if len(e[1]) >= books}; N = sum(e[0] for e in E.values())
        if N < nmin: continue
        E = sorted(((f, e) for f, e in E.items() if e[0] >= share * N), key=lambda x: (-x[1][0], x[0]))
        many = len(E) > 1
        out.append(b + "\t" + " ".join(f + "." + level(e[0]) + ("".join(SLOTS[k] + level(e[2][k]) for k in sorted(e[2]) if e[2][k] > 1) if many else "") for f, e in E))
    return "\n".join(out)


class Shahid378:
    K, PMIN, NMIN, RATIO = 30, 0.7, 10, 30      # chosen on one half of our own shelf (of equals the most cautious), reported on the other: CLAUDE.md «v377-QWD»

    def __init__(self, table):
        self.t = dict(l.split("\t") for l in table.split("\n")) if table else {}

    def ask(self, b, k=""):
        """{frame: (count in the slot, count anywhere)} of a bare word; {} = the books are silent. A word the table does not hold is asked for without its
        joined waw / fa', which then stands before the frame («a»). No count in a slot = nothing different was seen there, not «never written»."""
        if b not in self.t and len(b) > 3 and b[0] in "وف": return {"a" + f: n for f, n in self.ask(b[1:], k).items()} if b[1:] in self.t else {}
        out = {}; c = SLOTS.get(k, "")
        for x in (self.t.get(b) or "").split():
            f, q = x.split("."); s = [count(q[i + 1]) for i in range(1, len(q), 2) if q[i] == c]; out[f] = (s[0] if s else 0, count(q[0]))
        return out

    def pick(self, b, k, forms):
        """The place in `forms` (the page's own list, first = shown) of the reading the books show here, 0 = keep the first."""
        if closed(b) or len(forms) < 2: return 0
        E = self.ask(b, k); fr = [frame(stem(x)) for x in forms]
        if not E or not fr[0]: return 0
        N = sum(n for _, n in E.values()); S = sum(s for s, _ in E.values())
        if N < self.NMIN: return 0
        p = [((E[f][0] + self.K * E[f][1] / N) / (S + self.K) if f in E else 0) for f in fr]; j = max(range(len(p)), key=lambda i: (p[i], -i))
        return j if j and fr[j] != fr[0] and p[j] >= self.PMIN and p[j] >= self.RATIO * p[0] else 0
