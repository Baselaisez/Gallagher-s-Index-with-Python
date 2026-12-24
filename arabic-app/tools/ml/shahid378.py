#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""(v377-QWD) The witness counts: which vowelled forms the classical books show for a bare word, in the same grammatical slot.

    shahid378.py table OUT.txt COUNTS.tsv [NMIN BOOKS SHARE]     the page's packed table (seen NMIN times, by BOOKS books, SHARE of the word)
    shahid378.py count OUT.tsv CORPUS.jsonl [MORE.jsonl …]     one pass over each source (tools/ml/shamela373.py: rows of `export` or of `extract`)

The sources are texts of the Shamela dump behind the walls of v373-CORP; Tashkeela's own files are not read, and a row whose book is one of
the twelve works our measuring sets are made of («tk_split» dev or locked) stops the run: a set must not be measured on its own books.
A word counts only when every letter that can carry a mark has one (an unwritten mark is unknown, never a sukun); its last vowel is taken
off: the witness speaks of the word's inside, the ending belongs to the nahw engines. The slot is the page's own function
(qissa_core/core_grammar/shahid378.py)."""
import collections, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from qissa_core.core_grammar.shahid378 import after, bare, before, pack, stem


def count(out, *sources):
    memo = {}; C = {}; n = kept = 0; books = set()
    for src in sources:
        sel = pathlib.Path(src).with_name("selected.json"); split = {b["book_id"]: b.get("tk_split") for b in json.loads(sel.read_text(encoding="utf-8"))} if sel.exists() else {}
        for l in open(src, encoding="utf-8"):
            r = json.loads(l); ws = r.get("words") or r.get("w")
            if not ws: continue
            bk = r["book"] if "book" in r else r["b"]; sp = r.get("tk_split") if "book" in r else split[bk]          # the plug's rows say it themselves, the extractor's in the list beside them
            assert sp not in ("dev", "locked"), "a measuring set's own book: %s" % bk
            books.add(bk); W = []
            for w in ws:
                x = memo.get(w)
                if x is None: b = bare(w); s = stem(w); x = memo[w] = ((b, s) if s else None, before(b), after(b))
                W.append(x)
            n += len(W); k = "start"; m = len(W) - 1
            for i, x in enumerate(W):
                if x[0]:
                    kept += 1; y = x[0] + (k + (W[i + 1][2] if i < m else ""),); c = C.get(y)
                    if c is None: C[y] = [1, {bk}]
                    else:
                        c[0] += 1
                        if len(c[1]) < 20: c[1].add(bk)
                k = x[1]
    by = collections.defaultdict(set); al = collections.Counter()
    for (b, s, _), (m, _b) in C.items(): by[b].add(s); al[b] += m
    with open(out, "w", encoding="utf-8") as f:
        for (b, s, k), (m, bs) in sorted(C.items()):
            if al[b] > 2: f.write("%s\t%s\t%s\t%d\t%s\n" % (b, s, k, m, ",".join(map(str, sorted(bs)))))
    print("books", len(books), "words", n, "counted", kept, "bare forms", len(by), "seen three times", sum(v > 2 for v in al.values()), "with two readings", sum(len(v) > 1 for v in by.values()))


def table(out, tsv, nmin="3", books="2", share="0.004"):
    rows = (l.rstrip("\n").split("\t") for l in open(tsv, encoding="utf-8")); t = pack(((b, s, k, int(n), bs.split(",")) for b, s, k, n, bs in rows), int(nmin), int(books), float(share))
    pathlib.Path(out).write_text(t, encoding="utf-8"); print("words", t.count("\n") + 1, "readings", t.count("."), "bytes", len(t.encode()))


if __name__ == "__main__":
    {"count": count, "table": table}[sys.argv[1]](*sys.argv[2:])
