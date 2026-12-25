# -*- coding: utf-8 -*-
"""What the store of the classical lexica (content/rules/mujam380.json) gives the BAB MODEL (tools/ml/train_bab.py) — v380-BAB.

  python3 tools/ml/bab_mujam380.py outside            1. the shipped model on roots it never saw (inference only)
  python3 tools/ml/bab_mujam380.py folds --out DIR    2. the held-out folds with and without the lexica as teachers (trains: use the night lane)
  python3 tools/ml/bab_mujam380.py lookup [ROOT …]    3. how many shelf verbs move from «guess» to «stated»; with roots: what a learner would see
  python3 tools/ml/bab_mujam380.py fit --out FILE     the candidate model of arm B (trains one fit; never writes content/models)

THE COMPARISON, fixed before any figure was seen (commit 66304778; later commits add only results and repairs, which they name):
* A root is one datum. Roots are compared by mujam380.root_of (every hamza one letter). «New» = in no row of the package paradigms and in no row
  of bab_attested.json. A lexicon root is a teacher or a test item only if its authors give it ONE bāb; «inferred» facts are never read.
* 1 OUTSIDE. Main set: new roots with one bāb that two independent voices give. Second: all new roots with one bāb. Third, lenient: all new roots, a hit
  = any bāb an author gives. The model is asked as the page asks it (BabModel.predict: every hamza → «ء»). Against it: (g1) the training majority,
  always naṣara; (g2) the school rule, first line that fits: guttural 2nd/3rd → fataḥa; doubled → naṣara; wāw first → ḍaraba; wāw 2nd/3rd → naṣara;
  yāʾ 2nd/3rd → ḍaraba; else naṣara. Intervals: root bootstrap, 10,000 draws, seed 380, 95 %, paired for differences.
* 2 FOLDS. train_bab's own: the package roots, ten shuffles (SEEDS), five folds, its features, epochs, rate and L2. Extra rows go to training only and
  never hold a package root. Arms: A = package + attested (today's recipe). B = A + the main set of 1 (confirmed). C = A + the second set (one voice too).
  N = A with one hamza letter in training and test (the page asks with «ء», the trainer learns «أ»). BN = B + N. A-page = A trained as today, asked as the page asks.
  PRIMARY: B − A, first guess, each root's hits averaged over the ten shuffles, paired root bootstrap. PROVEN only if the interval's lower end is above 0.
  All else is secondary and uncorrected: top-2, C, N, BN, A-page, the bābs one by one.
* 2b (secondary) the main set of 1 in five folds (seed 7): package + attested + the other four fifths, against the shipped model on the same roots.
* The candidate is arm B whatever comes out. Nothing here replaces content/models/bab_model.json.

RESULTS (23 Dec 2026; 860 package roots + 121 attested; the shipped model was fitted on 855 + 122). THE GAIN OF B IS NOT PROVEN.
* 1, 832 confirmed new roots: the model 64.8 [61.5, 68.0], top-2 84.7; always naṣara 34.5; the school rule 54.0; model − rule +10.8 [7.7, 13.9]. By bāb: naṣara
  246 / 287, ḍaraba 184 / 231, fataḥa 90 / 107, samiʿa 19 / 176, karuma 0 / 30, ḥasiba 0 / 1. One voice too, 1,716 roots: 60.7 (rule 50.8). Lenient, 2,343: 67.6 (58.0).
* 2, first guess / top-2, mean of ten shuffles; difference from A with its interval:
    A  62.91 / 83.34      B  63.36 / 84.74   +0.45 [−1.24, 2.12] / +1.4 [−0.1, 2.9]      C  61.52 / 84.58   −1.4 [−3.4, 0.6] / +1.2 [−0.5, 3.0]
    N  62.96 / 83.95      BN 63.55 / 85.39   +0.6 [−1.2, 2.4] / +2.0 [0.5, 3.6]          asked as the page asks: A 63.44 / 83.78, B 63.44 / 85.19, difference 0.0 [−1.7, 1.6] / +1.4 [−0.05, 2.8]
  B finds more of samiʿa (12 → 21 %) and pays in ḍaraba and fataḥa. The «أ» / «ء» mismatch of trainer and page costs nothing measurable (N − A-page −0.5 [−1.0, 0.0]).
* 2b: shipped 64.8 → 67.0, +2.2 [0.0, 4.3] (lower end 0.00: not above it).
* 3: 871 of 879 shelf verbs are recited already; of the 8 guesses 2 become stated (كَرِهَ، هَذَى), 6 stay (4 frozen verbs, 2 of Form IV filed as I). Of the 2,292
  roots a learner can meet on the shelf 1,433 are guesses today: 1,074 become a dictionary's answer, 359 stay. Outside the shelf: 1,377 roots more.
"""
import argparse, collections, functools, gzip, importlib.util, json, os, pathlib, random, sys

for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np   # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools/ml")]
import train_bab as T   # noqa: E402
from qissa_core.core_grammar.sarf.bab import BabLookup, ShelfIndex, attested   # noqa: E402
from qissa_core.core_grammar.sarf.mujam380 import Mujam, compatible, root_of   # noqa: E402

KEY = {str(i + 1): b for i, b in enumerate(T.BABS)}   # the store's bāb number → the model's name
WAZN = {b: w for w, b in T.WAZN_BAB.items()}
DRAWS = 10_000


def one_hamza(root):
    """the root as the page hands it to the model"""
    return tuple("ء" if c in "أإآؤئ" else "ي" if c == "ى" else c.replace("ـ", "") for c in root)


def as_trained(key):
    """a root key in the spelling most package rows have: the hamza «أ»"""
    return tuple(key.replace("ء", "أ"))


@functools.lru_cache(None)
def mujam():
    return Mujam.load(ROOT / "content/rules/mujam380.json")


@functools.lru_cache(None)
def lexica():
    """root key → its bāb facts (inferred ones left out)"""
    out = collections.defaultdict(list)
    for e in mujam().entries:
        if e.pos == "verb":
            out[root_of(e.root)] += e.of("bab")
    return {k: v for k, v in out.items() if v and len(k) == 3}


@functools.lru_cache(None)
def shelf_rows():
    data = [(r[0], r[1]) for r in T.load()]
    return data, T.load_attested([(r,) for r, _ in data])


def new_roots():
    """→ (confirmed, one bāb, every new root): root key → bāb, bāb, set of bābs"""
    data, att = shelf_rows()
    seen = {root_of("".join(r)) for r, _ in data + att} | {root_of(r["root"]) for r in json.loads(T.ATTESTED.read_text(encoding="utf-8"))["rows"]}
    new = {k: v for k, v in sorted(lexica().items()) if k not in seen}
    one = {k: KEY[v[0].value] for k, v in new.items() if len({f.value for f in v}) == 1}
    return {k: b for k, b in one.items() if any(f.confirmed for f in new[k])}, one, {k: {KEY[f.value] for f in v} for k, v in new.items()}


def school_rule(key):
    a, b, c = key
    if b in T.GUTT or c in T.GUTT: return "fataha"
    if b == c: return "nasara"
    if a == "و": return "daraba"
    if "و" in (b, c): return "nasara"
    if "ي" in (b, c): return "daraba"
    return "nasara"


def interval(d):
    """the mean of d (percent) and its 95 % root-bootstrap interval"""
    d = np.asarray(d, float); rng = np.random.default_rng(380)
    m = np.concatenate([d[rng.integers(0, len(d), (500, len(d)))].mean(1) for _ in range(DRAWS // 500)])
    return tuple(round(100 * float(x), 2) for x in (d.mean(), *np.percentile(m, [2.5, 97.5])))


def show(d):
    return "{:.1f} [{:.1f}, {:.1f}]".format(*interval(d))


# ---- 1

def outside():
    W = json.loads((ROOT / "content/models/bab_model.json").read_text(encoding="utf-8"))["weights"]
    def ask(k):
        p = T.predict(W, one_hamza(k)); return sorted(p, key=p.get, reverse=True), max(p.values())
    conf, one, every = new_roots()
    for name, items in (("MAIN: confirmed, one bāb", conf), ("one bāb, one voice too", one), ("lenient: any bāb given", every)):
        ks = list(items); gold = [items[k] if isinstance(items[k], set) else {items[k]} for k in ks]; got = [ask(k) for k in ks]
        hit = {"model": [g[0][0] in y for g, y in zip(got, gold)], "model top-2": [bool(set(g[0][:2]) & y) for g, y in zip(got, gold)],
               "g1 majority": ["nasara" in y for y in gold], "g2 school rule": [school_rule(k) in y for k, y in zip(ks, gold)]}
        print(f"{name}: {len(ks)} roots")
        for n, h in hit.items(): print(f"  {n:15} {show(h)}")
        m = np.array(hit["model"], float)
        print(f"  model − g1 {show(m - hit['g1 majority'])} · model − g2 {show(m - hit['g2 school rule'])}")
        if items is every: continue
        print("  by bāb: right / roots (guessed so often)   school rule right")
        for b in T.BABS:
            at = [i for i, k in enumerate(ks) if items[k] == b]
            print(f"    {b:8}{sum(hit['model'][i] for i in at):4} / {len(at):4} ({sum(g[0][0] == b for g in got)})   {sum(hit['g2 school rule'][i] for i in at)}")
        for lo, hi in ((0, .5), (.5, .7), (.7, .85), (.85, 1.01)):
            at = [i for i, g in enumerate(got) if lo <= g[1] < hi]
            if at: print(f"    the model says {lo:.2f}–{min(hi, 1):.2f}: {len(at):4} roots, right {100 * sum(hit['model'][i] for i in at) / len(at):.0f} %")
        hz = [i for i, k in enumerate(ks) if "ء" in k]
        print(f"    roots with a hamza: {len(hz)}, model {100 * m[hz].mean():.1f}, rule {100 * np.mean([hit['g2 school rule'][i] for i in hz]):.1f}")


# ---- 2: train_bab.train for many training sets at once (the same full-batch updates; `folds` proves one fit against the original)

def train_many(rows, masks, epochs=1200, lr=0.45, l2=T.L2):
    """rows: [(root, bāb)], masks: (sets, rows) of 0/1 → (feature index, weights [feature, set, bāb])"""
    fs = [T.feats(r) for r, _ in rows]
    index = {k: i for i, k in enumerate(sorted({k for f in fs for k in f}))}
    X = np.zeros((len(rows), len(index)), np.float32)
    for i, f in enumerate(fs):
        for k in f: X[i, index[k]] = 1.0
    S, K = len(masks), len(T.BABS)
    M = np.asarray(masks, np.float32).T[:, :, None]; n = M.sum(0)[None]          # rows × sets × 1
    Y = np.zeros((len(rows), 1, K), np.float32); Y[np.arange(len(rows)), 0, [T.BABS.index(b) for _, b in rows]] = 1.0
    W = np.zeros((len(index), S, K), np.float32)
    for _ in range(epochs):
        Z = (X @ W.reshape(len(index), -1)).reshape(len(rows), S, K); Z -= Z.max(2, keepdims=True); np.exp(Z, Z); Z /= Z.sum(2, keepdims=True)
        W -= lr * ((X.T @ ((Z - Y) * M).reshape(len(rows), -1)).reshape(W.shape) / n + l2 * W)
    return index, W


def score(index, W, root):
    """→ sets × bābs, for one root"""
    at = [index[k] for k in T.feats(root) if k in index]
    return W[at].sum(0)


def cross(rows, folds, extra, train_as=lambda r: r, ask_as=None):
    """rows in folds (each a list of row numbers) + extra rows for training → for every fold and row held out: the bābs best first"""
    allrows = [(train_as(r), b) for r, b in rows + extra]
    masks = np.ones((len(folds), len(allrows)))
    for i, f in enumerate(folds): masks[i, f] = 0
    index, W = train_many(allrows, masks)
    out = []
    for i, f in enumerate(folds):
        out.append({j: [[T.BABS[b] for b in np.argsort(-score(index, W, way(rows[j][0]))[i], kind="stable")] for way in (ask_as or [train_as])] for j in f})
    return out, (index, W)


def seed_folds(n, seed, k=5):
    p = list(range(n)); random.seed(seed); random.shuffle(p)
    return [p[i::k] for i in range(k)]


def hits(rows, out, way, top):
    h = np.zeros(len(rows)); c = np.zeros(len(rows))
    for f in out:
        for j, o in f.items(): h[j] += rows[j][1] in o[way][:top]; c[j] += 1
    return h / c


def folds(folder, arms):
    data, att = shelf_rows(); conf, one, _ = new_roots()
    fs = [f for s in T.SEEDS for f in seed_folds(len(data), s)]
    B, C = ([(as_trained(k), b) for k, b in d.items()] for d in (conf, one))
    plan = {"A": (att, lambda r: r, [lambda r: r, one_hamza]), "B": (att + B, lambda r: r, [lambda r: r, one_hamza]), "C": (att + C, lambda r: r, [lambda r: r, one_hamza]),
            "N": (att, one_hamza, [one_hamza]), "BN": (att + B, one_hamza, [one_hamza])}
    folder = pathlib.Path(folder); folder.mkdir(parents=True, exist_ok=True)
    for name in arms:
        if name == "2b":
            keys = list(conf); rows = [(as_trained(k), conf[k]) for k in keys]
            out, _ = cross(rows, seed_folds(len(rows), 7), data + att, one_hamza)
            res = {"keys": keys, "hit": hits(rows, out, 0, 1).tolist(), "top2": hits(rows, out, 0, 2).tolist()}
        else:
            extra, tr, ask = plan[name]
            out, (index, W) = cross(data, fs, extra, tr, ask)
            if name == "A":   # the twin against train_bab.train itself, one fold (epochs cut: the original is slow)
                small = [r for j, r in enumerate(data) if j not in set(fs[0])] + att
                own = T.train(small, epochs=40); ix, w = train_many(small, np.ones((1, len(small))), epochs=40)
                print("twin of train_bab.train, 40 passes, largest difference of a weight:", max(abs(w[i, 0, b] - own[bb].get(k, 0)) for k, i in ix.items() for b, bb in enumerate(T.BABS)))
            res = {"extra": len(extra), "acc": [], "top2": [], "hit": [], "hit2": [], "guess": {}}
            for w in range(len(ask)):
                res["hit"].append(hits(data, out, w, 1).tolist()); res["hit2"].append(hits(data, out, w, 2).tolist())
                per = [[np.mean([data[j][1] in o[w][:t] for f in out[5 * i:5 * i + 5] for j, o in f.items()]) for i in range(len(T.SEEDS))] for t in (1, 2)]
                res["acc"].append([round(100 * float(x), 2) for x in per[0]]); res["top2"].append([round(100 * float(x), 2) for x in per[1]])
            res["guess"] = dict(collections.Counter(o[0][0] for f in out for o in f.values()))
        (folder / f"bab-folds-{name}.json").write_text(json.dumps(res, ensure_ascii=False), encoding="utf-8")
        print("done", name, flush=True)


def report(folder):
    data, _ = shelf_rows(); R = {p.stem[10:]: json.loads(p.read_text(encoding="utf-8")) for p in pathlib.Path(folder).glob("bab-folds-*.json")}
    print(f"{len(data)} package roots, ten shuffles of five folds")
    A = R["A"]
    rows = [("A", A, 0), ("A-page", A, 1)] + [(n, R[n], 0) for n in ("B", "C", "N", "BN") if n in R] + [(n + "-page", R[n], 1) for n in ("B", "C") if n in R]
    for name, r, w in rows:
        a, t = np.array(r["acc"][w]), np.array(r["top2"][w])
        print(f"  {name:7} +{r['extra']:4} rows  first {a.mean():.2f} ± {a.std(ddof=1):.2f}  top-2 {t.mean():.2f} ± {t.std(ddof=1):.2f}   minus A: first {show(np.array(r['hit'][w]) - A['hit'][0])}, "
              f"top-2 {show(np.array(r['hit2'][w]) - A['hit2'][0])}; better on {int((np.array(r['acc'][w]) > A['acc'][0]).sum())} of 10 shuffles")
    if "N" in R: print("  N − A-page (what the page would gain from one hamza letter):", show(np.array(R["N"]["hit"][0]) - A["hit"][1]))
    if "BN" in R: print("  BN − N:", show(np.array(R["BN"]["hit"][0]) - R["N"]["hit"][0]), " BN − A-page:", show(np.array(R["BN"]["hit"][0]) - A["hit"][1]))
    print("  right by bāb, percent (guesses / ten):", {n: {b: f"{100 * np.mean([h for h, d in zip(r['hit'][w], data) if d[1] == b]):.0f} ({r['guess'].get(b, 0) / 10:.0f})" for b in T.BABS} for n, r, w in rows if w == 0})
    if "2b" in R:
        W = json.loads((ROOT / "content/models/bab_model.json").read_text(encoding="utf-8"))["weights"]; conf = new_roots()[0]; ks = R["2b"]["keys"]
        old = np.array([max((p := T.predict(W, one_hamza(k))), key=p.get) == conf[k] for k in ks], float); new = np.array(R["2b"]["hit"]); rule = np.array([school_rule(k) == conf[k] for k in ks], float)
        print(f"  2b, {len(ks)} lexicon roots: shipped {show(old)}, with the other four fifths {show(new)}, difference {show(new - old)}; minus the school rule {show(new - rule)}")
        print("     by bāb, percent:", {b: f"{100 * old[at].mean():.0f} → {100 * new[at].mean():.0f}" for b in T.BABS if (at := [i for i, k in enumerate(ks) if conf[k] == b])})


def fit(path):
    data, att = shelf_rows(); conf = new_roots()[0]
    random.seed(T.SEEDS[0]); random.shuffle(data := list(data))
    rows = data + att + [(as_trained(k), b) for k, b in conf.items()]
    index, W = train_many(rows, np.ones((1, len(rows))))
    model = {"note": "CANDIDATE of tools/ml/bab_mujam380.py (arm B: package + attested + the bābs two classical lexica give); not shipped, evidence and not a rule; pending-scholarly-review",
             "babs": T.BABS, "features": sorted(index), "trainedOn": len(rows), "attested": len(att), "lexica": len(conf),
             "weights": {b: {k: round(float(W[i, 0, j]), 4) for k, i in sorted(index.items()) if abs(W[i, 0, j]) > 1e-4} for j, b in enumerate(T.BABS)}}
    if ROOT in pathlib.Path(path).resolve().parents: sys.exit("the candidate stays outside the tree")
    pathlib.Path(path).write_text(json.dumps(model, ensure_ascii=False, indent=1), encoding="utf-8")
    print("candidate:", path, len(rows), "rows")


# ---- 3: look it up, then guess

def answer(root, shelf, past=None):
    """The bāb of a root by the first rung that has one: «recited» (a paradigm of the shelf), «stated» (an author's words; ``agreed``: two independent
    voices), «printed» (only his vowels show it), and only then «guess». The dictionaries' rows are given beside the shelf's too: they may differ from it. ``past``: only the verbs of the root that can be this one (عَسَى is not عَسِيَ)."""
    key = root_of(root); rows = []
    for f in lexica().get(key, ()):
        if past and not compatible(past, f.lemma): continue
        ws = [w for w in f.witnesses if w.how != "inferred"]
        rows.append({"verb": f.lemma, "bab": KEY[f.value], "wazn": WAZN[KEY[f.value]], "agreed": f.confirmed, "how": "stated" if any(w.how == "stated" for w in ws) else "printed",
                     "cite": [w.cite for w in ws]})
    rec = [{"verb": x.mazi, "present": x.mudari, "bab": KEY[str(x.bab)]} for x in shelf.of(key)]
    rung = "recited" if rec else "stated" if any(r["how"] == "stated" for r in rows) else "printed" if rows else "guess"
    return {"root": key, "rung": rung, "shelf": rec, "lexica": rows, "differ": bool(rec and rows) and not {r["bab"] for r in rec} & {r["bab"] for r in rows}}


def lookup(roots):
    shelf = BabLookup(ShelfIndex.from_content(ROOT / "content"))
    if roots:
        for r in roots: print(json.dumps(answer(r, shelf), ensure_ascii=False, indent=1))
        return
    spec = importlib.util.spec_from_file_location("mujam380_tool", ROOT / "tools/mujam380.py"); tool = importlib.util.module_from_spec(spec); spec.loader.exec_module(tool)
    verbs, roots_of_shelf, own = {}, set(), collections.defaultdict(bool)
    for _, _, e, morph in tool.shelf():
        key = root_of(e.get("root") or "")
        if len(key) != 3: continue
        roots_of_shelf.add(key)
        if e["pos"] == "verb" and tool.form_one(e):
            k = (key, tool.nfc(e["lemma"])); verbs[k] = 1
            a = attested(morph) if morph else None; own[k] |= bool(a and a.form == "I" and a.bab)
    def count(asked, name):
        c, left = collections.Counter(), []
        for key, past in asked:
            a = answer(key, shelf, past); n = len({r["bab"] for r in a["lexica"]})
            c[a["rung"]] += 1; c["differ"] += a["differ"]
            if a["rung"] == "guess": left.append(past or key)
            elif a["rung"] != "recited": c["one bāb, two voices" if n == 1 and any(r["agreed"] for r in a["lexica"]) else "one bāb, one voice" if n == 1 else "several bābs"] += 1
        print(f"{name}: {len(asked)}\n   recited by the shelf already {c['recited']} (the dictionaries give another bāb only: {c['differ']})\n   a guess today {len(asked) - c['recited']} → stated {c['stated']}, printed vowels only {c['printed']}, still a guess {c['guess']}")
        print("   of the moved:", {k: c[k] for k in ("one bāb, two voices", "one bāb, one voice", "several bābs")}, "\n   still a guess:", " ".join(left[:30]), "…" if len(left) > 30 else "")
    print("Form I verbs with a paradigm of their own:", sum(own[k] for k in verbs), "of", len(verbs))
    count(list(verbs), "Form I verbs of the shelf's glossaries (distinct root + lemma, the dictionary asked for that verb)")
    count([(k, None) for k in sorted(roots_of_shelf)], "all three-letter roots of the shelf's glossaries (a learner may type any)")
    count([(k, None) for k in sorted(lexica().keys() - roots_of_shelf)], "roots of the dictionaries that stand in no glossary of the shelf")
    # the bytes: root → [bāb digits, one witness for each]
    table = {k: ["".join(f.value for f in v), [f"{w.source.code}{w.vol or ''}:{w.page}" for f in v for w in [next(w for w in f.witnesses if w.how != "inferred")]]] for k, v in lexica().items()}
    raw = json.dumps(table, ensure_ascii=False, separators=(",", ":")).encode(); print(f"a table root → bābs with one page each: {len(table)} roots, {len(raw)} bytes, gzip {len(gzip.compress(raw, 9))}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="do", required=True)
    sub.add_parser("outside"); p = sub.add_parser("folds"); p.add_argument("--out", required=True); p.add_argument("--arms", default="A,B,C,N,BN,2b"); p.add_argument("--report", action="store_true")
    p = sub.add_parser("lookup"); p.add_argument("roots", nargs="*"); p = sub.add_parser("fit"); p.add_argument("--out", required=True)
    a = ap.parse_args()
    if a.do == "outside": outside()
    elif a.do == "folds": report(a.out) if a.report else folds(a.out, a.arms.split(","))
    elif a.do == "lookup": lookup(a.roots)
    else: fit(a.out)
