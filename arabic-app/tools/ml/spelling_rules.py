# -*- coding: utf-8 -*-
"""(v374-ML) THE OWNER'S FOUR SPELLING RULES (2026-12-23), counted in any vowelled words, and the same word written his way.

  1  the connecting alif carries no vowel, the sentence's first word included       اِسْمٌ → اسْمٌ
  2  no sukun on a long-vowel letter; none on the article's lam before a sun letter  فِيْ → فِي · الْشَّمْسُ → الشَّمْسُ
  3  fathatan sits on the letter before alif / alif maqsura                          كِتَاباً → كِتَابًا
  4  no dagger alif                                                                  هٰذَا → هَذَا

An alif with a vowel is the connecting one when the next letter has a sukun or a shadda, or it opens the article; any other is a hamza the
source left out (اَنَا) or a vowel typed one letter late (لاَ): counted apart («1h»), not rewritten. A left-out hamza before a sukun (اَوْ) looks
like the connecting alif, so in hand-typed text rule 1 is an upper bound. A lam before a sun letter WITHOUT a shadda is a root letter (الْتَقَى): no break.

  python3 spelling_rules.py rows FILE.jsonl …   the training rows: words («vow») and letter classes («diac»), per source
  python3 spelling_rules.py page ROWS.json …    the page tool's stored rows: its gold («g») and the page's answer («o»)
"""
import collections, json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

SUN = "تثدذرزسشصضطظلن"; H = "[َُِ]"; PRE = "^(?:[وف]َ?)?(?:[بك][َِ]?)?"
R1 = re.compile("(ا)" + H + "(?=[ء-ي](?:%s?ّ|ّ|ْ)|ل[%s]%s?ّ)" % (H, SUN, H)); R1H = re.compile("ا" + H)
R2A = re.compile("(ُو|ِ[يى]|ا|َى)ْ"); R2B = re.compile("(%sا%s?ل|^(?:[وف]َ?)?لِل)ْ(?=[%s](?:%s?ّ|ّ))" % (PRE, H, SUN, H))
R3 = re.compile("([اى])ً"); R4 = re.compile("ٰ")


def order(w):   # shadda before the vowel, as the rules above read it either way
    import unicodedata
    return unicodedata.normalize("NFC", w)


def breaks(w):
    """→ the rules the written word breaks: a list out of 1, 1h, 2, 2l, 3, 4"""
    w = order(w); r = []
    if R1.search(w): r.append("1")
    if R1H.search(R1.sub("\\1", w)): r.append("1h")
    if R2A.search(w): r.append("2")
    if R2B.search(w): r.append("2l")
    if R3.search(w): r.append("3")
    if R4.search(w): r.append("4")
    return r


def owner_form(w):
    """the same word in the owner's spelling; a hamza left out is not guessed"""
    w = order(w); w = R1.sub("\\1", w); w = R2B.sub("\\1", R2A.sub("\\1", w)); w = R3.sub("ً\\1", w)
    w = re.sub("([اى])ٰ", "\\1", w)                                  # هُدَىٰ: the letter itself is the long vowel
    return order(re.sub("َ?(ّ?)َ?ٰ", "َ\\1", w))


def cmd_rows(files):
    import ft_data as D, ft_train as F, sinav as X
    key = lambda c: None if c is None else F.DKEYI[F.DIAC.index(c)]
    for f in files:
        N = collections.defaultdict(collections.Counter); left = collections.defaultdict(collections.Counter)
        for l in open(f, encoding="utf-8"):
            r = json.loads(l); c = N[r["source"]]; c["rows"] += 1; hit = set()
            for i, v in enumerate(r["vow"]):
                if not v: continue
                b = breaks(v); c["words"] += 1; hit.update(b)
                for x in b: c["w" + x] += 1
                y = owner_form(v); c["score changes"] += X.norm(v) != X.norm(y) or X.ending(v) != X.ending(y)
                if set(breaks(y)) - {"1h"}: c["not repaired"] += 1
                d = r["diac"][i]
                if not d: continue
                c["letters"] += sum(x is not None for x in d)
                e = D.diac_of(y) if y != order(v) else d
                if e is None or len(e) != len(d): c["label lost"] += 1; continue
                c["end changes"] += D.end_class(v, ()) != D.end_class(y, ())
                ch = [(p, q) for p, q in zip(d, e) if p != q and p is not None]; c["letters class"] += len(ch); c["letters key"] += sum(key(p) != key(q) for p, q in ch)
                c["words key"] += any(key(p) != key(q) for p, q in ch)
                for p, q in ch: left[r["source"]][p, q] += 1
            for x in hit: c["r" + x] += 1
        print("\n" + f); show(N, True)
        for s, c in left.items(): print("  %-14s letter classes that would change: %s" % (s, dict(("%s→%s" % k, v) for k, v in c.most_common(8))))


def show(N, labels):
    K = ("1", "1h", "2", "2l", "3", "4"); print("  %-14s %7s %8s  %s" % ("", "rows", "words", "  ".join("%13s" % ("rule " + k) for k in K)) + "   (rows / words that break it)")
    for s, c in N.items():
        print("  %-14s %7d %8d  %s" % (s, c["rows"], c["words"], "  ".join("%13s" % ("%d / %d" % (c["r" + k], c["w" + k])) for k in K)))
        print("  %-14s norm/ending would change %d · not repaired %d%s" % ("", c["score changes"], c["not repaired"],
              " · letters %d, class changes %d, KEY changes %d (in %d words), label lost %d, ending label changes %d" % (c["letters"], c["letters class"], c["letters key"], c["words key"], c["label lost"], c["end changes"]) if labels else ""))


def cmd_page(files):
    import sinav as X
    for f in files:
        N = collections.defaultdict(collections.Counter)
        for r in json.loads(pathlib.Path(f).read_text(encoding="utf-8")):
            for k, s in (("g", "gold"), ("o", "page")):
                c = N[s]; c["rows"] += 1; hit = set()
                for w in r["w"]:
                    v = w.get(k) or ""
                    if not re.search("[ً-ْٰ]", v): continue
                    b = breaks(v); c["words"] += 1; hit.update(b); y = owner_form(v)
                    for x in b: c["w" + x] += 1
                    c["score changes"] += X.norm(v) != X.norm(y) or X.ending(v) != X.ending(y); c["not repaired"] += bool(set(breaks(y)) - {"1h"})
                for x in hit: c["r" + x] += 1
        print("\n" + "/".join(pathlib.Path(f).parts[-2:])); show(N, False)


if __name__ == "__main__": {"rows": cmd_rows, "page": cmd_page}[sys.argv[1]](sys.argv[2:])
