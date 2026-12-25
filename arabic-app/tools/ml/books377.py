#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""(v377-ML) THE BOOKS' COUNT, one list for the engines (Shahid378) and for harekele (sinav.counted): how the classical books of the Shamela dump vowel a bare word.

  books377.py count OUT.txt CORPUS.jsonl [MORE …] [--wall D.bin] [--held HELD.json]
                                                                          counts over tools/ml/shamela373.py's rows; a piece that shares six words with a measuring row (D.bin: their digests) is left
                                                                          out; --held leaves its books out too, and every piece that shares six words with a drawn one
  books377.py pack  OUT.txt.gz COUNT.txt                                  the file the page loads (≤ 400 KB gzip, or it refuses)
  books377.py --check                                                     the page's file unpacks to itself, holds no broken line and is inside its size

The key, the slot, the frame and the levels are qissa_core/core_grammar/shahid378.py's. Read: books of the dump by the owner's rulings of 2026-12-23 (research/data-licences-2026-12.md);
the 12 works of the measuring sets are not among them, Tashkeela's files are not read. What is kept (research/ft-model/w-rule-2026-12-23.txt): a word written MIN times, a reading in two books and
at least 1 % of its word; «و/ف + word» only when the word alone has other readings (ask() goes through the word alone); a slot only where another reading leads there.
The file is text in four runs (words · frames · levels · slots), one line a word: words share their beginning with the word before; a frame leaves out the «no vowel» of ا ى آ and of the last letter."""
import argparse, collections, gzip, json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent; APP = HERE.parents[1]; sys.path[:0] = [str(APP), str(HERE)]
MIN, SHARE, SEEN, LEAD, BUDGET = 6, .01, 8, 1.5, 400 * 1024; BM = (1 << 20) - 1; DUMB = "اىآ"


def count(A):
    """one number a key: its times and its first book (0 = more than one): 32 M words in about 600 MB"""
    import re; import ft_round3 as R3; from qissa_core.core_grammar import shahid378 as SH
    H = json.loads(pathlib.Path(A.held).read_text(encoding="utf-8")) if A.held else {"books": {}, "digests": []}; W = {bytes.fromhex(x) for x in H["digests"]}; raw = pathlib.Path(A.wall).read_bytes() if A.wall else b""; W |= {raw[i:i + 8] for i in range(0, len(raw), 8)}; not_ar = re.compile("[^ء-ي]")
    C = {}; memo = {}; walled = n = 0; books = set()
    for f in A.corpus:
        sel = pathlib.Path(f).with_name("selected.json"); split = {b["book_id"]: b.get("tk_split") for b in json.loads(sel.read_text(encoding="utf-8"))} if sel.exists() else {}
        for l in open(f, encoding="utf-8"):
            r = json.loads(l); b = r["b"]
            if str(b) in H["books"]: continue
            assert split.get(b) not in ("dev", "locked"), "a measuring set's own book: %s" % b
            if W and R3.hit([not_ar.sub("", w) for w in r["w"]], W): walled += 1; continue
            X = []; books.add(b)
            for w in r["w"]:
                x = memo.get(w)
                if x is None:
                    u = SH.bare(w); s = SH.stem(w); x = (u + "\t" + s if s else None, SH.before(u), SH.after(u))
                    if len(memo) < 700000: memo[w] = x
                X.append(x)
            n += len(X); k = "start"; m = len(X) - 1
            for i, x in enumerate(X):
                if x[0]: y = x[0] + "\t" + k + (X[i + 1][2] if i < m else ""); c = C.get(y); C[y] = 1 << 20 | b if c is None else c + (1 << 20) if c & BM in (0, b) else (c >> 20) + 1 << 20
                k = x[1]
    def rows():
        for y in sorted(C): w, s, k = y.split("\t"); c = C[y]; yield w, s, k, c >> 20, (c & BM,) if c & BM else ("x", "y")
    pathlib.Path(A.out).write_text(SH.pack(rows(), 3, 2, .004), encoding="utf-8"); print(json.dumps({"books": len(books), "words": n, "keys": len(C), "pieces_walled": walled, "held": sorted(H["books"])}))


def select(T):
    """the counted table (text) → {word: [(frame, level, slots)]} that is kept"""
    from qissa_core.core_grammar.shahid378 import count as cnt
    S = {}
    for l in T.split("\n"):
        w, v = l.split("\t"); e = [(f, q[0], q[1:]) for f, q in (x.split(".") for x in v.split())]; N = sum(cnt(q) for _, q, _ in e)
        if N < MIN: continue
        e = [x for x in e if cnt(x[1]) >= SHARE * N]
        if len(e) > 1:
            P = [{s[i]: s[i + 1] for i in range(0, len(s), 2)} for _, _, s in e]; keep = []
            for k in sorted(set().union(*P)):
                c = [cnt(p[k]) if k in p else 0 for p in P]; m = max(c)
                if m >= SEEN and c.index(m) and m > LEAD * c[0]: keep.append(k)
            e = [(f, q, "".join(k + p[k] for k in keep if k in p)) for (f, q, _), p in zip(e, P)]
        else: e = [(e[0][0], e[0][1], "")]
        S[w] = e
    def spare(w, e):
        b = S.get(w[1:]) if len(w) > 3 and w[0] in "وف" else None; return bool(b) and e[0][0] == "a" + b[0][0] and {x[0][1:] for x in e} <= {x[0] for x in b}
    return {w: e for w, e in S.items() if not spare(w, e)}


def text(S): return "\n".join(w + "\t" + " ".join("%s.%s%s" % x for x in S[w]) for w in sorted(S))


def runs(w):
    """the word's letters in runs: [(start, end, silent)], silent = ا ى آ and the last letter, whose marks are written (after «'») only when one of them has a vowel"""
    R = []; n = len(w) - 1
    for i, ch in enumerate(w):
        s = ch in DUMB or i == n
        if R and R[-1][2] == s: R[-1][1] = i + 1
        else: R.append([i, i + 1, s])
    return R


def squeeze(S):
    a, b, c, d = [], [], [], []; last = ""
    for w in sorted(S):
        k = 0
        while k < min(len(w), len(last)) and w[k] == last[k]: k += 1
        a.append(chr(48 + k) + w[k:]); last = w; e = S[w]; R = runs(w)
        b.append(" ".join("".join(f[i:j] if not s else "'" + f[i:j] if f[i:j].strip("-") else "" for i, j, s in R) for f, _, _ in e))
        c.append("".join(q for _, q, _ in e)); d.append("|".join(s for _, _, s in e) if any(s for _, _, s in e) else "")
    return "\x01".join("\n".join(x) for x in (a, b, c, d))


def unsqueeze(t):
    """twin of the page's Kutub377.open"""
    a, b, c, d = (x.split("\n") for x in t.split("\x01")); last = ""; out = []
    for x, fs, q, s in zip(a, b, c, d):
        w = last[:ord(x[0]) - 48] + x[1:]; last = w; R = runs(w); s = s.split("|") if s else []; v = []
        for i, f in enumerate(fs.split(" ")):
            g = ""; j = 0
            for u, z, quiet in R:
                if quiet and f[j:j + 1] != "'": g += "-" * (z - u); continue
                j += quiet; g += f[j:j + z - u]; j += z - u
            v.append(g + "." + q[i] + (s[i] if s else ""))
        out.append(w + "\t" + " ".join(v))
    return "\n".join(out)


def pack(A):
    S = select(pathlib.Path(A.counts).read_text(encoding="utf-8")); t = squeeze(S); assert unsqueeze(t) == text(S); b = gzip.compress(t.encode(), 9, mtime=0); print(len(S), "words", len(b), "bytes gzip")
    if len(b) > BUDGET: sys.exit("!! over the budget of %d bytes" % BUDGET)
    pathlib.Path(A.out).write_bytes(b)


def check():
    import re
    F = json.loads(re.search(r"^const MODEL377 = (\{.*\});", (APP / "prototype/reader.html").read_text(encoding="utf-8"), re.M)[1]); b = (APP / "prototype" / F["books"][0]).read_bytes(); T = unsqueeze(gzip.decompress(b).decode()); L = T.split("\n")
    bad = [l for l in L if not re.fullmatch(r"[ء-ي]{2,}\t(?:[-=auifnkAUIFNK]+\.[0-9a-z](?:[^ ][0-9a-z])*(?: |$))+", l) or any(len(x.split(".")[0]) != len(l.split("\t")[0]) for x in l.split("\t")[1].split(" "))]
    ws = [l.split("\t")[0] for l in L]; ok = not bad and ws == sorted(set(ws)) and len(b) <= BUDGET; print("the books' count: %d words, %d bytes gzip, %d broken lines%s" % (len(L), len(b), len(bad), "" if ok else "  FAIL")); return 0 if ok else 1


if __name__ == "__main__":
    if "--check" in sys.argv: sys.exit(check())
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True); s = sub.add_parser("count"); s.add_argument("out"); s.add_argument("corpus", nargs="+"); s.add_argument("--held", default=""); s.add_argument("--wall", default="")
    s = sub.add_parser("pack"); s.add_argument("out"); s.add_argument("counts"); A = ap.parse_args(); {"count": count, "pack": pack}[A.cmd](A)
