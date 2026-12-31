"""(v495-KLV) The one judge of a typed word. Twin of Yaz495 (cut, judge) in prototype/reader.html; the lines it says are the page's alone.

    judge(want, got, cells, loose)
        want   the word asked for, fully vowelled          got    what was typed
        cells  [(key, form)], what it may be taken for     loose  a hamza typed on a bare alif is no fault either
      ("ok", miss)                                         right; miss: vowels were left out
      (kind, i, want, got, cells, near)                    letter: the first letter that is another one; mark: the letters are right and a typed vowel is wrong;
                                                           need: the vowel left out at i is what tells this form from another

    What is left out is never a fault; what is typed must be right. Record: tests/fixtures/yaz495.json (tools/yaz_page495.js).
"""
import re
import unicodedata
from functools import lru_cache

AN, A, SHADDA, SUKUN = "\u064B", "\u064E", "\u0651", "\u0652"
_MARK = re.compile("[\u064B-\u0652]")
_NOT = "\u0640\u06E5\u06E6"                          # the stroke, the small waw and ya
_KEYS = str.maketrans("\u06CC\u06A9", "يك")      # the ye and the kaf of a Persian or Urdu keyboard
_ALIF = "اأإآ"


@lru_cache(maxsize=20000)
def cut(word):
    """the word as ((letter, its vowel, 1 with a shadda), ...)"""
    out = []
    for c in unicodedata.normalize("NFC", (word or "").translate(_KEYS)):
        if _MARK.match(c):
            if not out:
                continue
            if c == SHADDA:
                out[-1][2] = 1
            elif c not in out[-1][1]:
                out[-1][1] += c
        elif unicodedata.category(c)[0] in "LN" and c not in _NOT:    # a letter that is not Arabic is still a letter, and a wrong one
            out.append(["ا" if c == "\u0671" else c, "", 0])
    if len(out) > 1:
        p, e = out[-2:]
        if e[0] in "اى" and e[1] == AN and p[1] in ("", A):
            p[1], e[1] = AN, ""
    return tuple(tuple(x) for x in out)


def same(a, b, loose=False):
    return a[0] == b[0] or (a[0] in _ALIF and (b[0] == "ا" or bool(loose) and b[0] in _ALIF))


def letters(a, b, loose=False):
    """the first letter that differs, or -1"""
    for i in range(max(len(a), len(b))):
        if i >= len(a) or i >= len(b) or not same(a[i], b[i], loose):
            return i
    return -1


def has(a, i):
    """the vowel of letter i: "" where it carries none, None where the text does not say"""
    c, v, s = a[i]
    n = a[i + 1] if i + 1 < len(a) else None
    if v:
        return v
    if s or not any(x[1] for x in a):
        return None
    if i == 0 and c == "ا":
        return A if n and n[0] == "ل" else None
    return "" if c in "اويى" or (c == "ل" and n and n[2]) else None


def wrong(a, i, g):
    h = has(a, i)
    if h is None:
        return None
    for c in g[1]:
        if c != h and not (h == "" and c == SUKUN):
            return h, c
    return ("", SHADDA) if g[2] and not a[i][2] else None


def bad(a, b):
    for i in range(len(a)):
        w = wrong(a, i, b[i])
        if w:
            return i, w
    return None


def tell(forms):
    """the letter whose vowel tells forms with the same letters apart; -1: they are written alike"""
    count = [len({(f[i][1], f[i][2]) for f in forms}) for i in range(len(forms[0]))]
    for ok in (lambda n: n == len(forms), lambda n: n > 1):
        for i in reversed(range(len(count))):
            if ok(count[i]):
                return i
    return -1


def judge(want, got, cells=(), loose=False):
    a, b = cut(want), cut(got)
    like = [(k, c) for k, c in ((k, cut(f)) for k, f in cells) if letters(c, b, loose) < 0]
    fit = [(k, c) for k, c in like if all(x[1:] == y[1:] for x, y in zip(c, b))] or [(k, c) for k, c in like if not bad(c, b)]

    def answer(kind, i, w, g):
        return kind, i, w, g, [k for k, _ in fit], [] if fit else [k for k, _ in like]

    i = letters(a, b, loose)
    if i >= 0:
        return answer("letter", i, a[i][0] if i < len(a) else "", b[i][0] if i < len(b) else "")
    x = bad(a, b)
    if x:
        return answer("mark", x[0], *x[1])
    if any(c != a for _, c in fit):
        t = tell(list(dict.fromkeys([a, *(c for _, c in fit)])))
        return answer("need", t, a[t][1], b[t][1])
    return "ok", any((v and not b[i][1] and not (i == 0 and c == "ا")) or (s and not b[i][2]) for i, (c, v, s) in enumerate(a))


def line(r):
    """the answer as the record writes it"""
    if r[0] == "ok":
        return "ok miss" if r[1] else "ok"
    return "|".join([r[0], str(r[1]), r[2], r[3], ",".join(map(str, r[4])), ",".join(map(str, r[5]))])
