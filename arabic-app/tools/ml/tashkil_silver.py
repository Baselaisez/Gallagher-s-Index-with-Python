# -*- coding: utf-8 -*-
"""(v373-ML) SILVER VOWELS for the clean prior: bare public-domain classical text vowelled by the owner's OWN fine-tuned model (run v372:
trained on the main bundle — the shelf, his TRAIN records, the Qurʾān's vowels, the classical iʿrāb plugs; 0 GPL rows; base CAMeLBERT-CA,
Apache-2.0), keeping only the words it is sure of. Nothing here reads a Tashkeela file or text taken from one.

  python3 -I tools/ml/tashkil_silver.py build  --work WORK --out OUT [--units 24000]    → OUT/silver_rows.jsonl (bare words, for ft_train.py predict)
  python ft_train.py predict --work WORK --base BASE --run TEACHER --rows OUT/silver_rows.jsonl --out OUT/silver_pred.jsonl
  python3 -I tools/ml/tashkil_silver.py thresh --work WORK_WITHOUT_DEVSIDE --run TEACHER   → the confidence bar, chosen on DEV (no dev-side row)
  python3 -I tools/ml/tashkil_silver.py decode --out OUT --run TEACHER --t T --clean CLEAN_DIR  → OUT/{lex.tsv, sents.txt, extract.json}: CLEAN + silver

THE TEXT (research/sources, the matn only — every page's «--- hashiya ---» part, the editor's, is cut, and the editor's introduction
section «مقدمة التحقيق» left out): Ibn Saʿd (d. 230 H) «الطبقات الكبرى» — narrative prose with isnāds, the register of the Ṭabaqāt stories;
al-Bakrī (d. 487 H) «فصل المقال في شرح كتاب الأمثال» — adab; Ibn Jinnī (d. 392 H) «الخصائص» — grammar prose. Read BARE (every mark
dropped), cut into runs at the strong stops, 4–40 words.
THE WALL (machine only, nothing printed): a run is dropped when it shares six consecutive words (letters only, hamza seats folded) — or
holds a whole 4–5-word one — with the locked vowel set, the DEV-side twin, the DEV typed sentences, ANY sentence of the shelf (the measure
shelf_holdB must stay unseen, and a story's own sentence must not come back as silver), or any DEV / TEST row of WORK (the owner's records
among them).
THE CONFIDENCE (pre-registered): a word is kept when EVERY letter's best class (the diac head, its temperature refitted on DEV without
dev-side) has probability ≥ t; t = the smallest of 0.50 … 0.99 at which the kept DEV words (no dev-side row) are whole-word right ≥ 98 %.
A word below the bar enters the sentence file as «?bare» (the trainers skip it), as a partly vowelled word of a print does.
"""
import argparse, collections, hashlib, json, math, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "ml"))
import tk369 as T
import tashkil_common as C
import ft_data as D
import ft_calib as K

SRC = ["tabaqat-ibn-sad-src.txt", "fasl-al-maqal-bakri-src.txt", "al-khasais-ibn-jinni-src.txt"]
DIAC = K.LAB["diac"]; DKEY = {"o": "-", "e": "a", "ae": "a", "Sae": "Sa"}; DKEYI = [DIAC.index(DKEY.get(c, c)) for c in DIAC]
_DMARKS = {v: "".join(sorted(k)) for k, v in D._DMAP.items()}
GRID = [0.5, 0.6, 0.7, 0.8, 0.85, 0.9, 0.93, 0.95, 0.97, 0.98, 0.99]; TARGET = 0.98


def fold6(words): return [x for x in (re.sub("[^ء-ي]", "", T.fold(T.clean_tok(w))) for w in words) if x]


def grams(work):
    g = {4: set(), 5: set(), 6: set()}
    def add(words):
        f = fold6(words)
        if len(f) >= 6:
            for i in range(len(f) - 5): g[6].add(" ".join(f[i:i + 6]))
        elif len(f) >= 4: g[len(f)].add(" ".join(f))
    for fn in ("locked_vowel.jsonl", "devside_vowel.jsonl"):
        for line in (ROOT / "content/eval" / fn).read_text(encoding="utf-8").splitlines():
            if line.strip(): add(json.loads(line)["text"].split())
    for line in (ROOT / "content/eval/typed_sentences.jsonl").read_text(encoding="utf-8").splitlines():
        if line.strip(): r = json.loads(line); add(((r.get("expect") or {}).get("vowelled") or r.get("text") or "").split())
    for p in sorted((ROOT / "content/samples").iterdir()):
        for cf in sorted((p / "chapters").glob("*.json")) if (p / "chapters").is_dir() else []:
            for sen in json.loads(cf.read_text(encoding="utf-8")).get("sentences", []): add([(t.get("surface") or {}).get("full") or "" for t in sen.get("tokens", [])])
    for fn in ("dev.jsonl", "test.jsonl"):   # by machine: the rows' words go into the wall, nothing is shown
        f = pathlib.Path(work) / fn
        if f.exists():
            for line in f.read_text(encoding="utf-8").splitlines():
                if line.strip(): add(json.loads(line)["words"])
    return g


def hit(fo, G):
    n = len(fo)
    if n >= 6 and any(" ".join(fo[i:i + 6]) in G[6] for i in range(n - 5)): return True
    for k in (5, 4):
        if n >= k and any(" ".join(fo[i:i + k]) in G[k] for i in range(n - k + 1)): return True
    return False


def matn(path):
    """the matn of every page: the text before «--- hashiya ---», the editor's introduction left out"""
    out = []; keep = True; skip_sec = False
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("#"): continue
        if line.startswith("=== p."): keep = True; skip_sec = "مقدمة التحقيق" in line; continue
        if line.startswith("--- hashiya"): keep = False; continue
        if keep and not skip_sec and line.strip() and not re.search("[A-Za-z]", line): out.append(line)
    return "\n".join(out)


def cmd_build(A):
    G = grams(A.work); st = collections.Counter(); units = []
    for fn in SRC:
        text = re.sub(r"[\(\[]\s*\d+\s*[\)\]]", " ", matn(ROOT / "research/sources" / fn))   # the footnote numbers
        for u in T.units(text):
            ws = [re.sub("[^ء-ي]", "", D.bare(T.clean_tok(t))) for t in u]; ws = [w for w in ws if w]
            st["runs " + fn] += 1
            if not 4 <= len(ws) <= 40: st["runs outside 4–40 words"] += 1; continue
            if hit(fold6(ws), G): st["runs dropped by the wall"] += 1; continue
            units.append((hashlib.sha1(("v373-silver|" + fn + "|" + " ".join(ws)).encode("utf-8")).hexdigest(), fn, ws))
    seen = set(); rows = []
    for h, fn, ws in sorted(units):
        k = " ".join(ws)
        if k in seen: continue
        seen.add(k); rows.append({"id": "sv:" + h[:16], "source": "silver", "split": "train", "group": fn.replace("-src.txt", ""), "words": ws})
        if len(rows) >= A.units: break
    st["rows"] = len(rows); st["words"] = sum(len(r["words"]) for r in rows)
    st.update({"rows " + g: c for g, c in collections.Counter(r["group"] for r in rows).items()})
    out = pathlib.Path(A.out); out.mkdir(parents=True, exist_ok=True)
    (out / "silver_rows.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    (out / "silver_build.json").write_text(json.dumps(dict(st), ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(dict(st), ensure_ascii=False, indent=1))


def word_of(bare, pd):
    """the diac head's word: each letter with its best key class → (vowelled word, the smallest letter probability)"""
    if not pd: return None, 0.0, []
    out = []; lo = 1.0; keys = []
    for j, ch in enumerate(bare):
        if j >= len(pd) or not pd[j]: return None, 0.0, []
        ks = [0.0] * len(DIAC)
        for i, p in enumerate(pd[j]): ks[DKEYI[i]] += p
        b = max(range(len(ks)), key=lambda i: ks[i]); lo = min(lo, ks[b]); keys.append(b); out.append(ch + _DMARKS[DIAC[b]])
    return C.nfc("".join(out)), lo, keys


def cmd_thresh(A):
    rows = K.read_jsonl(pathlib.Path(A.work) / "dev.jsonl"); assert not any(r["source"] == "dev-side" for r in rows), "dev-side rows (Tashkeela books) may not choose the bar"
    Tm = K.load_T(A.run); preds = {p["id"]: K.calibrate_row(p, Tm) for p in K.read_jsonl(pathlib.Path(A.run) / "pred_dev.jsonl")}
    xs = []
    for r in rows:
        p = preds.get(r["id"])
        if not p or not p.get("diac"): continue
        for i, w in enumerate(r["words"]):
            g = (r.get("diac") or [None] * len(r["words"]))[i]
            if not g or len(g) != len(w) or any(x is None for x in g) or len(w) > 20: continue
            v, lo, keys = word_of(w, p["diac"][i])
            if v is None: continue
            ok = keys == [DKEYI[DIAC.index(x)] if x in DIAC else -1 for x in g]
            xs.append((lo, ok, r["source"]))
    L = []; pick = None
    for t in GRID:
        k = [ok for lo, ok, _ in xs if lo >= t]; pr = sum(k) / len(k) if k else 0
        L.append("t %.2f  kept %6d of %6d (%.1f %%)  whole-word right %.2f %%" % (t, len(k), len(xs), 100 * len(k) / len(xs), 100 * pr))
        if pick is None and k and pr >= TARGET: pick = t
    res = {"t": pick, "target": TARGET, "units": len(xs), "temperatures": Tm, "by_source": dict(collections.Counter(s for _, _, s in xs)), "grid": L}
    (pathlib.Path(A.run) / "silver_thresh.json").write_text(json.dumps(res, ensure_ascii=False, indent=1)); print("\n".join(L)); print("chosen t =", pick)


def cmd_decode(A):
    out = pathlib.Path(A.out); clean = pathlib.Path(A.clean); Tm = K.load_T(A.run)
    rows = {r["id"]: r for r in K.read_jsonl(out / "silver_rows.jsonl")} if not A.colab else {}; st = collections.Counter(json.loads((clean / "extract.json").read_text(encoding="utf-8")))
    lex = collections.defaultdict(collections.Counter)
    for line in (clean / "lex.tsv").read_text(encoding="utf-8").splitlines():
        b, v, c = line.split("\t"); lex[b][v] += int(c)
    sents = (clean / "sents.txt").read_text(encoding="utf-8").splitlines(); add = []
    def preds():
        if A.colab:   # (v373) teach_v2.ipynb's silver: per word the letters' classes and the smallest letter probability, already calibrated
            import glob, gzip
            bare = {}
            import gzip as _g
            with (_g.open(A.colab_rows, "rt", encoding="utf-8") if A.colab_rows.endswith(".gz") else open(A.colab_rows, encoding="utf-8")) as f:
                for l in f:
                    if l.strip(): r = json.loads(l); bare[r["id"]] = r
            rows.clear(); rows.update(bare)
            for fn in sorted(glob.glob(str(pathlib.Path(A.colab) / "silver_*.jsonl.gz"))):
                with gzip.open(fn, "rt", encoding="utf-8") as f:
                    for l in f:
                        if l.strip(): yield json.loads(l)
        else:
            for p in K.read_jsonl(out / "silver_pred.jsonl"): yield p
    for p in preds():
        r = rows.get(p["id"])
        if not r: continue
        if A.colab:
            toks = []
            for w, (cl, lo) in zip(r["words"], p["w"]):
                cs = cl.split(",") if cl else []
                v = C.nfc("".join(ch + _DMARKS[c] for ch, c in zip(w, cs))) if len(cs) == len(w) else None
                code = T.wcode(v) if v else 0
                if v and lo >= A.t and code == 2: cw = C.canon(v); lex[T.bare(cw)][cw] += 1; toks.append(cw); st["silver words kept"] += 1
                else: toks.append("?" + w); st["silver words below the bar"] += 1
            add.append(" ".join(toks)); st["silver runs"] += 1; st["silver words"] += len(toks); continue
        if not p.get("diac"): continue
        p = K.calibrate_row(p, Tm); toks = []
        for i, w in enumerate(r["words"]):
            v, lo, _ = word_of(w, p["diac"][i]) if i < len(p["diac"]) else (None, 0.0, [])
            code = T.wcode(v) if v else 0
            if v and lo >= A.t and code == 2:
                cw = C.canon(v); lex[T.bare(cw)][cw] += 1; toks.append(cw); st["silver words kept"] += 1
            else: toks.append("?" + w); st["silver words below the bar"] += 1
        add.append(" ".join(toks)); st["silver runs"] += 1; st["silver words"] += len(toks)
    # the clean runs keep their places (k % 33 == 32 stays the same held-out set); the silver runs follow them
    (out / "sents.txt").write_text("\n".join(sents + add) + "\n", encoding="utf-8")
    with open(out / "lex.tsv", "w", encoding="utf-8") as o:
        for bw in sorted(lex):
            for v, c in sorted(lex[bw].items(), key=lambda x: -x[1]): o.write("%s\t%s\t%d\n" % (bw, v, c))
    st["sampled runs"] = len(sents) + len(add); st["sampled words"] = st["sampled words"] + st["silver words"]; st["words"] = st["sampled words"]; st["lexicon keys"] = len(lex)
    st["silver t"] = A.t; st["corpus"] = "the clean corpus + silver vowels of PD classical matn (Ibn Saʿd, al-Bakrī, Ibn Jinnī) by the owner's model v372 — no GPL data"
    (out / "extract.json").write_text(json.dumps(dict(st), ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(dict(st), ensure_ascii=False, indent=1))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["build", "thresh", "decode"]); ap.add_argument("--work"); ap.add_argument("--out"); ap.add_argument("--run")
    ap.add_argument("--units", type=int, default=24000); ap.add_argument("--t", type=float, default=0.95); ap.add_argument("--clean"); ap.add_argument("--colab", default="", help="(v373) teach_v2's silver folder (silver_*.jsonl.gz)"); ap.add_argument("--colab-rows", default="", help="the bare set it read (bare_v373.jsonl.gz)")
    A = ap.parse_args(); {"build": cmd_build, "thresh": cmd_thresh, "decode": cmd_decode}[A.cmd](A)
