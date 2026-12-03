# -*- coding: utf-8 -*-
"""tashkil_extract.py — ONE pass over the TRAIN books of Tashkeela (tools/ml/corpus_split.json): what the trainers read.

  /usr/bin/python3 -I tools/ml/tashkil_extract.py --raw <downloads> --pylib <pyarrow dir> --out <scratch dir> [--every 6]

Writes into <scratch dir> (never into the repository — the corpus's text is not ours to ship):
  lex.tsv          bare word <TAB> vowelled form <TAB> count   (every fully vowelled word of the train books, forms seen ≥ 2 times)
  sents.txt        one run of words in `every` (seeded by position): the vowelled tokens, a «،» «؛» «:» still attached — the trainers' text
  extract.json     counts: books, runs, words, what was dropped and why

A run (the words between two strong stops) is DROPPED whole when it shares six consecutive words (letters only, hamza seats folded) with
a sentence of content/eval/locked_vowel.jsonl, devside_vowel.jsonl, typed_sentences.jsonl or a story of the app — or holds a shorter
one of those sentences whole. So no training sentence overlaps a test sentence by six words, and no sentence of ours sits in training.
LOCKED and DEV-side books are not opened at all. The locked file is read here by the machine only (its n-grams); nothing of it is printed.
"""
import argparse, collections, glob, json, os, pathlib, re, sys, time

ap = argparse.ArgumentParser()
ap.add_argument("--raw", required=True); ap.add_argument("--pylib", default=""); ap.add_argument("--out", required=True)
ap.add_argument("--every", type=int, default=6); ap.add_argument("--limit-books", type=int, default=0)
A = ap.parse_args()
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "ml"))
if A.pylib: sys.path.insert(0, A.pylib)
import tk369 as T
import tashkil_common as C


def test_grams():
    g = {4: set(), 5: set(), 6: set()}
    def add(words):
        f = [re.sub("[^ء-ي]", "", T.fold(T.clean_tok(w))) for w in words]; f = [x for x in f if x]
        if len(f) >= 6:
            for i in range(len(f) - 5): g[6].add(" ".join(f[i:i + 6]))
        elif len(f) >= 4: g[len(f)].add(" ".join(f))
    for fn in ("locked_vowel.jsonl", "devside_vowel.jsonl"):
        for line in (ROOT / "content/eval" / fn).read_text(encoding="utf-8").splitlines():
            if line.strip(): add(json.loads(line)["text"].split())
    for line in (ROOT / "content/eval/typed_sentences.jsonl").read_text(encoding="utf-8").splitlines():
        if line.strip():
            r = json.loads(line); add(((r.get("expect") or {}).get("vowelled") or r.get("text") or "").split())
    pk = sorted(p for p in (ROOT / "content/samples").iterdir() if p.is_dir())
    up = ROOT / "content/user-uploads"
    if up.exists(): pk += sorted(p for p in up.iterdir() if p.is_dir())
    for p in pk:
        for cf in sorted((p / "chapters").glob("*.json")):
            try: ch = json.loads(cf.read_text(encoding="utf-8"))
            except Exception: continue
            for sen in ch.get("sentences", []): add([(t.get("surface") or {}).get("full") or "" for t in sen.get("tokens", [])])
    return g


def main():
    import pyarrow.parquet as pq
    split = json.loads((ROOT / "tools/ml/corpus_split.json").read_text(encoding="utf-8"))["books"]
    G = test_grams(); G6, G5, G4 = G[6], G[5], G[4]
    print("test n-grams: 6-grams %d, whole 5-word sentences %d, 4-word %d" % (len(G6), len(G5), len(G4)), flush=True)
    os.makedirs(A.out, exist_ok=True)
    lex = collections.defaultdict(collections.Counter)
    st = collections.Counter(); sents = open(os.path.join(A.out, "sents.txt"), "w", encoding="utf-8")
    fold_cache = {}; canon_cache = {}
    def fold(w):
        v = fold_cache.get(w)
        if v is None: v = fold_cache[w] = re.sub("[^ء-ي]", "", T.fold(w))
        return v
    t0 = time.time(); nb = 0
    for f in sorted(glob.glob(os.path.join(A.raw, "tashkeela", "*.parquet"))):
        for b in pq.ParquetFile(f).iter_batches(batch_size=1, columns=["book", "text"]):
            name = T.book_name(b.column(0)[0].as_py())
            if split[name]["split"] != "train": continue
            nb += 1
            if A.limit_books and nb > A.limit_books: break
            text = b.column(1)[0].as_py(); st["books"] += 1; k = 0
            for u in T.units(text):
                st["runs"] += 1; n = len(u)
                ws = [T.clean_tok(t) for t in u]; fo = [fold(w) for w in ws]
                hit = False
                if n >= 6:
                    for i in range(n - 5):
                        if " ".join(fo[i:i + 6]) in G6: hit = True; break
                if not hit and n >= 5 and G5:
                    for i in range(n - 4):
                        if " ".join(fo[i:i + 5]) in G5: hit = True; break
                if not hit and n >= 4 and G4:
                    for i in range(n - 3):
                        if " ".join(fo[i:i + 4]) in G4: hit = True; break
                if hit: st["runs dropped (shares words with a test or a story)"] += 1; st["words dropped"] += n; continue
                st["words"] += n; out = []
                for t, w in zip(u, ws):
                    c = canon_cache.get(w)
                    if c is None:
                        code = T.wcode(w); cw = C.canon(w) if code else ""
                        c = canon_cache[w] = (code, cw, T.bare(cw) if cw else T.bare(w))
                        if len(canon_cache) > 4_000_000: canon_cache.clear()
                    code, cw, bw = c
                    if code == 2: lex[bw][cw] += 1; st["fully vowelled words"] += 1
                    elif code == 1: st["ending unwritten"] += 1
                    else: st["partly vowelled"] += 1
                    out.append((cw if code == 2 else ("?" + (cw or w))) + t[len(w):])
                k += 1
                if n >= 3 and k % A.every == 0: sents.write(" ".join(out) + "\n"); st["sampled runs"] += 1; st["sampled words"] += n
            print("  %-60s %6.0f s  words %d" % (name[:60], time.time() - t0, st["words"]), flush=True)
    sents.close()
    with open(os.path.join(A.out, "lex.tsv"), "w", encoding="utf-8") as o:
        nk = nf = 0
        for bw in sorted(lex):
            ok = [(v, c) for v, c in lex[bw].items() if c >= 2]
            if not ok: continue
            nk += 1
            for v, c in sorted(ok, key=lambda x: -x[1]): o.write("%s\t%s\t%d\n" % (bw, v, c)); nf += 1
    st["lexicon keys"] = nk; st["lexicon forms"] = nf; st["seconds"] = int(time.time() - t0)
    json.dump(dict(st), open(os.path.join(A.out, "extract.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(dict(st), ensure_ascii=False))


main()
