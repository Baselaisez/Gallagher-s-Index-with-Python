# -*- coding: utf-8 -*-
"""train_tashkil.py — the corpus half of the v369 vowelling: a table of frames and two small hashed linear models, from the TRAIN books
of Tashkeela only (tools/ml/tashkil_extract.py wrote <work>/lex.tsv and <work>/sents.txt).

  /usr/bin/python3 -I tools/ml/train_tashkil.py --work <scratch> --pylib <numpy dir> [--keys 90000] [--tokens 6000000] [--write]

  1. THE TABLE  bare word → its frames (tools/ml/tashkil_common.frame_of): pattern, how often, which slot marks the corpus shows on it.
     Keys by frequency (`--keys`); a frame is kept at ≥ 2 % of its word and ≥ 3 sightings, four at most.
  2. THE FRAME MODEL  which frame, where a word has several (عَلِمَ / عُلِمَ / عِلْم: noun or verb, active or passive — one decision):
     score(frame) = 4·log2(share) + Σ w[crc32(feature · frame)] — an averaged perceptron over hashed features (the neighbours' letters,
     the previous word's frame and slot, punctuation, position).
  3. THE ENDING MODEL  which slot mark (a u i an un in o): score(class) = Σ W[crc32(feature)][class], an averaged perceptron over the
     word's letters and frame, the neighbours' letters, the two previous slot marks — read left to right; only the marks the corpus
     shows on that frame are candidates.
  Both are written as 6-bit weights, one character each (no decoding on the page: a weight is read with charCodeAt).
  `--write` writes content/models/tashkil369.json: {"v", "corpus", "table", "frame": {"bits", "w"}, "ending": {"bits", "w"}, "heldout"}.
The held-out figure printed (and stored) is on every 33rd sampled run, which no weight saw; the DEV-side books and the LOCKED
set are measured through the page (tools/eval_locked_vowel.js).
"""
import argparse, collections, json, math, os, pathlib, sys, time, zlib

ap = argparse.ArgumentParser()
ap.add_argument("--work", required=True); ap.add_argument("--pylib", default=""); ap.add_argument("--keys", type=int, default=90000)
ap.add_argument("--tokens", type=int, default=6_000_000); ap.add_argument("--epochs", type=int, default=2)
ap.add_argument("--fbits", type=int, default=17); ap.add_argument("--ebits", type=int, default=16); ap.add_argument("--write", action="store_true")
ap.add_argument("--stage", default="all")
ap.add_argument("--corpus-name", default="Tashkeela (train books of tools/ml/corpus_split.json)"); ap.add_argument("--licence", default="GPL-2.0")
ap.add_argument("--write-to", default="", help="(v373) write the model here (e.g. research/ml/…); --write = content/models/tashkil369.json")
ap.add_argument("--min-seen", type=int, default=3, help="a frame is kept at ≥ this many sightings (v369: 3)")
A = ap.parse_args()
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "ml"))
if A.pylib: sys.path.insert(0, A.pylib)
import numpy as np
import tk369 as T
import tashkil_common as C

SL = C.SLOTS; SLI = {s: i for i, s in enumerate(SL)}
crc = zlib.crc32


def load_lex():
    lex = collections.defaultdict(list); tot = collections.Counter()
    with open(os.path.join(A.work, "lex.tsv"), encoding="utf-8") as f:
        for line in f:
            b, v, c = line.rstrip("\n").split("\t"); c = int(c); lex[b].append((v, c)); tot[b] += c
    return lex, tot


def make_table(lex, tot):
    is_host = lambda b: tot.get(b, 0) >= 5 or (b.endswith("ت") and tot.get(b[:-1] + "ة", 0) >= 5)
    table = {}; fcache = {}; rare = make_table.rare = set()
    keys = [b for b, _ in tot.most_common(A.keys)]
    for b in keys:
        fr = collections.defaultdict(lambda: [0, collections.Counter()])
        for v, c in lex[b]:
            r = C.frame_of(v, is_host); fcache[v] = r
            if not r or len(r[0]) != len(b): continue
            fr[r[0]][0] += c
            if r[1]: fr[r[0]][1][r[1]] += c
        n = sum(x[0] for x in fr.values())
        if not n: continue
        out = []
        for pat, (c, sl) in sorted(fr.items(), key=lambda x: -x[1][0])[:4]:
            if out and (c < A.min_seen or c < 0.02 * n): continue
            mask = 0
            for s, k in sl.items():
                if k >= max(2, 0.005 * c) or k == max(sl.values()): mask |= 1 << SLI[s]
            if ("_" in pat or "=" in pat) and not mask: continue
            out.append((pat, c, mask))
        if out:
            table[b] = out
            if sum(x[1] for x in out) < 0.997 * n: rare.add(b)   # readings left out of the table (each under 2 %): the word has rivals the page cannot name
    return table, is_host, fcache


def table_text(table):
    """key TAB pat mask(2 hex) logcount(2 base36: round(4·log2 c)) [SPACE …] [SPACE !] — sorted by key (the page finds a key by
    bisection); a closing «!» says the corpus shows further, rarer readings of the word that the table does not hold"""
    b36 = "0123456789abcdefghijklmnopqrstuvwxyz"
    lines = []
    for b in sorted(table):
        fs = []
        for pat, c, mask in table[b]:
            q = min(36 * 36 - 1, int(round(4 * math.log2(max(1, c)))))
            fs.append("%s%02x%s%s" % (pat, mask, b36[q // 36], b36[q % 36]))
        lines.append(b + "\t" + " ".join(fs) + (" !" if b in getattr(make_table, "rare", ()) else ""))
    return "\n".join(lines)


class Sent:
    __slots__ = ("b", "pat", "cls", "punct", "full")


def read_sents(table, fcache, is_host, limit):
    """the sampled runs → per word: bare letters, its frame (None when the print left the word partly vowelled or the frame is not in
    the table), slot class, the punctuation after it"""
    out = []; n = 0
    path = os.path.join(A.work, "sents.txt"); size = os.path.getsize(path)
    total = json.load(open(os.path.join(A.work, "extract.json"), encoding="utf-8")).get("sampled words") or size // 16
    ratio = min(1.0, limit / max(1, total))   # runs taken evenly through the file, so the sample spans every book
    with open(path, encoding="utf-8") as f:
        for ln, line in enumerate(f):
            if int((ln + 1) * ratio) == int(ln * ratio): continue
            toks = line.split()
            S = []
            for t in toks:
                w = T.clean_tok(t); p = t[len(w):] if t.startswith(w) else ""
                part = w.startswith("?")
                if part: w = w[1:]
                b = C.bare(w); r = None
                if not part:
                    r = fcache.get(w)
                    if r is None and w not in fcache: r = fcache[w] = C.frame_of(w, is_host)
                    if r and len(r[0]) != len(b): r = None
                S.append((b, r[0] if r else None, r[1] if r else None, p))
            out.append(S); n += len(S)
            if n >= limit: break
    return out


def h(s, mask): return crc(s.encode("utf-8")) & mask


def ctx(S, i, prev_cls, prev2_cls, prev_pat):
    """the context features of word i that do not depend on its own frame (shared by both models)"""
    b0 = S[i][0]; n = len(S)
    bm1 = S[i - 1][0] if i >= 1 else "^"; bm2 = S[i - 2][0] if i >= 2 else "^"
    bp1 = S[i + 1][0] if i + 1 < n else "$"; bp2 = S[i + 2][0] if i + 2 < n else "$"
    pm1 = S[i - 1][3] if i >= 1 else ""; p0 = S[i][3]
    return b0, bm1, bm2, bp1, bp2, pm1, p0, prev_cls or "-", prev2_cls or "-", prev_pat or "-"


def frame_feats(c, pat):
    b0, bm1, bm2, bp1, bp2, pm1, p0, c1, c2, pp = c
    co = pat[:3] + ("_" if ("_" in pat or "=" in pat) else "x") + str(min(len(pat), 7))
    return ["w|" + b0 + "|" + pat, "m1|" + bm1 + "|" + pat, "p1|" + bp1 + "|" + pat, "m1w|" + bm1 + "|" + b0 + "|" + pat, "p1w|" + bp1 + "|" + b0 + "|" + pat,
            "c1|" + c1 + "|" + pat, "pp|" + pp + "|" + co, "m1c|" + bm1 + "|" + co, "p1c|" + bp1 + "|" + co, "m2c|" + bm2 + "|" + co, "p2c|" + bp2 + "|" + co,
            "c1c|" + c1 + "|" + co, "pu|" + pm1 + "|" + co, "pu0|" + p0 + "|" + co, "m1s|" + bm1[-2:] + "|" + co, "p1s|" + bp1[:2] + "|" + co, "bias|" + co,
            "ppw|" + pp + "|" + b0 + "|" + pat, "m2|" + bm2 + "|" + pat, "p2|" + bp2 + "|" + pat, "c12|" + c1 + "|" + c2 + "|" + co, "m1p1|" + bm1 + "|" + bp1 + "|" + co,
            "m1f|" + bm1[:2] + "|" + co, "p1e|" + bp1[-2:] + "|" + co]


def end_feats(c, pat):
    b0, bm1, bm2, bp1, bp2, pm1, p0, c1, c2, pp = c
    al0 = "1" if (b0.startswith("ال") or b0[1:3] == "ال" or b0.startswith("لل")) else "0"
    al1 = "1" if (bp1.startswith("ال") or bp1[1:3] == "ال" or bp1.startswith("لل")) else "0"
    return ["b", "w|" + b0, "pat|" + pat, "m1|" + bm1, "m2|" + bm2, "p1|" + bp1, "p2|" + bp2, "s1|" + b0[-1:], "s2|" + b0[-2:], "s3|" + b0[-3:],
            "f1|" + b0[:1], "f2|" + b0[:2], "f3|" + b0[:3], "c1|" + c1, "c12|" + c1 + "|" + c2, "pp|" + pp, "pu|" + pm1, "pu0|" + p0,
            "m1w|" + bm1 + "|" + b0, "m1pat|" + bm1 + "|" + pat, "c1pat|" + c1 + "|" + pat, "pppat|" + pp + "|" + pat, "wp1|" + b0 + "|" + bp1,
            "al|" + al0 + al1 + "|" + c1, "m1al|" + bm1 + "|" + al0, "p1f|" + bp1[:2] + "|" + pat, "m1s|" + bm1[-2:] + "|" + pat, "m2m1|" + bm2 + "|" + bm1,
            "c1s2|" + c1 + "|" + b0[-2:] + "|" + al0, "m1c1|" + bm1 + "|" + c1, "patp1|" + pat + "|" + bp1, "len|" + str(min(len(b0), 8)) + "|" + al0,
            "m1p1|" + bm1 + "|" + bp1, "p1p2|" + bp1 + "|" + bp2, "p1e|" + bp1[-2:] + "|" + pat, "m1f|" + bm1[:2] + "|" + pat, "c2pat|" + c2 + "|" + pat, "wm2|" + b0 + "|" + bm2]


def train(sents, table):
    FM = (1 << A.fbits) - 1; EM = (1 << A.ebits) - 1
    fw = np.zeros(1 << A.fbits, dtype=np.float32); fsum = np.zeros_like(fw); fts = np.zeros(1 << A.fbits, dtype=np.int32)
    ew = np.zeros((1 << A.ebits, 7), dtype=np.float32); esum = np.zeros_like(ew); ets = np.zeros(1 << A.ebits, dtype=np.int32)
    tr = [x for k, x in enumerate(sents) if k % 33 != 32]; ho = [x for k, x in enumerate(sents) if k % 33 == 32]   # every 33rd run is held out
    step = 0; t0 = time.time()
    prior = {b: [4 * math.log2(c / sum(x[1] for x in fs)) for _, c, _ in fs] for b, fs in table.items()}
    def run(data, learn):
        nonlocal step
        st = collections.Counter()
        for S in data:
            c1 = c2 = pp = None
            for i, (b, pat, cls, p) in enumerate(S):
                fs = table.get(b)
                if pat is None or fs is None: c2, c1, pp = c1, None, None; continue
                cx = ctx(S, i, c1, c2, pp)
                pats = [x[0] for x in fs]
                gold = pats.index(pat) if pat in pats else -1
                # the frame
                if len(fs) > 1:
                    idx = [np.fromiter((h(f, FM) for f in frame_feats(cx, q)), dtype=np.int64) for q in pats]
                    sc = [prior[b][k] + float(fw[ix].sum()) for k, ix in enumerate(idx)]
                    best = max(range(len(sc)), key=sc.__getitem__)
                    if gold >= 0:
                        st["frame n"] += 1; st["frame ok"] += best == gold; st["frame prior ok"] += gold == 0
                        if learn and best != gold:
                            step += 1
                            for ix, d in ((idx[gold], 1.0), (idx[best], -1.0)):
                                fsum[ix] += fw[ix] * (step - fts[ix]); fts[ix] = step; np.add.at(fw, ix, d)
                    use = pat if learn else pats[best]
                else: use = pats[0]
                # the ending — on the gold frame while learning, on the chosen frame when measuring
                fr = pat if learn else use
                if cls and gold >= 0 and (learn or fr == pat):
                    ix = np.fromiter((h(f, EM) for f in end_feats(cx, fr)), dtype=np.int64)
                    sc = ew[ix].sum(0)
                    mask = fs[gold][2] if learn else fs[pats.index(fr)][2]
                    cand = [k for k in range(7) if mask >> k & 1] or list(range(7))
                    best = max(cand, key=lambda k: sc[k]); g = SLI[cls]
                    st["end n"] += 1; st["end ok"] += best == g
                    if learn and best != g:
                        step += 1
                        esum[ix] += ew[ix] * (step - ets[ix])[:, None]; ets[ix] = step
                        np.add.at(ew, (ix, g), 1.0); np.add.at(ew, (ix, best), -1.0)
                    pred_cls = SL[best]
                elif cls and not learn: st["end n"] += 1; pred_cls = None   # the wrong frame: the ending is wrong with it
                else: pred_cls = cls or None
                if not learn:
                    st["word n"] += 1; st["word ok"] += (use == pat and (not cls or pred_cls == cls))
                c2 = c1; c1 = (cls if learn else pred_cls) or "x"; pp = fr
        return st
    for ep in range(A.epochs):
        st = run(tr, True)
        print("epoch %d: %s  (%.0f s)" % (ep + 1, {k: int(v) for k, v in st.items()}, time.time() - t0), flush=True)
    # the averaged weights
    fsum += fw * (step - fts)[...]; esum += ew * (step - ets)[:, None]
    fa = fsum / max(1, step); ea = esum / max(1, step)
    fw[:] = fa; ew[:] = ea
    st = run(ho, False)
    print("held out (every 33rd sampled run): %s" % {k: int(v) for k, v in st.items()}, flush=True)
    return fa, ea, dict((k, int(v)) for k, v in st.items())


def q6(w):
    """6-bit weights, one character each: code 48 + (q + 31), q in −31…31; the scale is stored beside them"""
    m = float(np.abs(w).max()) or 1.0
    s = np.percentile(np.abs(w[w != 0]), 99.9) if (w != 0).any() else 1.0
    q = np.clip(np.rint(w / s * 31), -31, 31).astype(np.int8)
    return "".join(map(chr, (q.ravel() + 79).tolist())), float(s / 31)


def main():
    lex, tot = load_lex()
    table, is_host, fcache = make_table(lex, tot)
    tt = table_text(table)
    nfr = sum(len(v) for v in table.values()); amb = sum(1 for v in table.values() if len(v) > 1)
    cov = sum(tot[b] for b in table) / max(1, sum(tot.values()))
    print("table: %d keys, %d frames, %d keys with several frames; %.2f %% of the train books' fully vowelled words; %d bytes, gzip %d" % (len(table), nfr, amb, 100 * cov, len(tt.encode()), len(zlib.compress(tt.encode(), 9))), flush=True)
    if A.stage == "table": return
    if A.stage == "retable":   # the table alone, into a model already trained (the frames kept are the same: only the «!» marks change)
        out = pathlib.Path(A.work) / "tashkil369.json"; m = json.loads(out.read_text(encoding="utf-8")); m["table"] = tt
        out.write_text(json.dumps(m, ensure_ascii=False, separators=(",", ":")), encoding="utf-8"); print("table replaced in", out, "— words with rarer readings left out:", len(make_table.rare)); return
    sents = read_sents(table, fcache, is_host, A.tokens)
    print("sampled runs read: %d (%d words)" % (len(sents), sum(len(s) for s in sents)), flush=True)
    fa, ea, held = train(sents, table)
    fs, fscale = q6(fa); es, escale = q6(ea)
    ex = json.load(open(os.path.join(A.work, "extract.json"), encoding="utf-8"))
    model = {"v": 1, "corpus": {"name": A.corpus_name, "licence": A.licence, "books": ex.get("books"), "words": ex.get("words"), "trained_words": sum(len(s) for s in sents)},
             "slots": SL, "table": tt, "frame": {"bits": A.fbits, "scale": fscale, "w": fs}, "ending": {"bits": A.ebits, "scale": escale, "w": es}, "heldout": held}
    raw = json.dumps(model, ensure_ascii=False, separators=(",", ":"))
    print("model: %d bytes, gzip %d (table %d, frame weights %d, ending weights %d gzip)" % (len(raw.encode()), len(zlib.compress(raw.encode(), 9)), len(zlib.compress(tt.encode(), 9)), len(zlib.compress(fs.encode(), 9)), len(zlib.compress(es.encode(), 9))), flush=True)
    out = pathlib.Path(A.write_to) if A.write_to else (ROOT / "content/models/tashkil369.json") if A.write else pathlib.Path(A.work) / "tashkil369.json"
    out.write_text(raw, encoding="utf-8"); print("wrote", out)


main()
