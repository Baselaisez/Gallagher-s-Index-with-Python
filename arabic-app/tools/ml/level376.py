# -*- coding: utf-8 -*-
"""level376.py — (v376-LLM) can a small network tell how HARD an unseen Arabic text is, better than one line of arithmetic?

  python3 tools/ml/level376.py [--write research/llm/level-v376.txt]        needs numpy; about a minute on one core

Label: the level (1–6) its editor gave each story package — the only difficulty label the project has today; no learner has rated anything.
Features: what any pasted text has, letters only (no authored analysis): words a sentence (mean, longest tenth), letters a word, share of different
words, share of words outside the N most frequent ones of the TRAINING stories (N = 200, 1000), share of words with a joined «و / ف / ب / ل / ال»,
share of long words, sentences in the text.
Test: 20 random splits by story group, a fifth of the groups held out each time; word frequencies, scaling and weights come from the other
four fifths only. Measured: mean absolute error in levels, the share within one level, and rank correlation; the difference with a 95 % interval over the splits.
"""
import argparse, collections, glob, json, pathlib, re, sys
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
bare = lambda s: re.sub("[^ء-ي]", "", re.sub("[\u064B-\u065F\u0670\u0640]", "", s)).replace("أ", "ا").replace("إ", "ا").replace("آ", "ا")


def load():
    P = []
    for m in sorted(glob.glob(str(ROOT / "content/samples/*/manifest.json"))):
        man = json.loads(pathlib.Path(m).read_text(encoding="utf-8")); S = []
        for c in sorted(pathlib.Path(m).parent.glob("chapters/*.json")): S += [[bare(t["surface"]["full"]) for t in s["tokens"]] for s in json.loads(c.read_text(encoding="utf-8")).get("sentences", [])]
        P.append((man.get("storyGroup") or man["id"], man["level"], [[w for w in s if w] for s in S if s]))
    return P


def feats(S, top):
    W = [w for s in S for w in s]; n = len(W); L = np.array([len(s) for s in S]); W3 = W[:300]
    return [np.log(L.mean()), np.log(np.percentile(L, 90)), np.mean([len(w) for w in W]), len(set(W3)) / len(W3), np.mean([w not in top[200] for w in W]), np.mean([w not in top[1000] for w in W]),
            np.mean([w[:1] in "وفبل" for w in W]), np.mean([w.startswith("ال") for w in W]), np.mean([len(w) >= 7 for w in W]), np.log(len(S))]


def ridge(X, y, lam):
    A = np.c_[X, np.ones(len(X))]; R = lam * np.eye(A.shape[1]); R[-1, -1] = 0; w = np.linalg.solve(A.T @ A + R, A.T @ y); return lambda Z: np.c_[Z, np.ones(len(Z))] @ w


def net(X, y, rng, hid=8, steps=1500, lr=.01, wd=.02):
    """one hidden layer (10 → 8 → 1, 97 numbers), five of them averaged, Adam, weight decay"""
    M = []
    for _ in range(5):
        p = [rng.normal(0, .3, (X.shape[1], hid)), np.zeros(hid), rng.normal(0, .3, hid), np.array(y.mean())]; m = [np.zeros_like(q) for q in p]; v = [np.zeros_like(q) for q in p]
        for t in range(1, steps + 1):
            h = np.tanh(X @ p[0] + p[1]); e = (h @ p[2] + p[3] - y) / len(y); d = np.outer(e, p[2]) * (1 - h * h); g = [X.T @ d + wd * p[0] / 10, d.sum(0), h.T @ e + wd * p[2] / 10, e.sum()]
            for k in range(4): m[k] = .9 * m[k] + .1 * g[k]; v[k] = .999 * v[k] + .001 * g[k] ** 2; p[k] = p[k] - lr * (m[k] / (1 - .9 ** t)) / (np.sqrt(v[k] / (1 - .999 ** t)) + 1e-8)
        M.append(p)
    return lambda Z: np.mean([np.tanh(Z @ p[0] + p[1]) @ p[2] + p[3] for p in M], 0)


def rank(a, b):
    r = lambda x: np.argsort(np.argsort(x)); return np.corrcoef(r(a + 1e-9 * np.arange(len(a))), r(b))[0, 1]


def main(A):
    P = load(); G = sorted({p[0] for p in P}); y = np.array([p[1] for p in P], float); o = []; say = lambda *x: (o.append(" ".join(map(str, x))), print(*x)); R = collections.defaultdict(list)
    say("v376-LLM — the difficulty of an unseen text (tools/ml/level376.py): %d packages, %d story groups, levels %s" % (len(P), len(G), dict(sorted(collections.Counter(p[1] for p in P).items()))))
    for k in range(20):
        rng = np.random.default_rng(376 + k); te = set(rng.permutation(G)[:len(G) // 5]); I = np.array([p[0] not in te for p in P]); c = collections.Counter(w for p, i in zip(P, I) if i for s in p[2] for w in s); top = {n: {w for w, _ in c.most_common(n)} for n in (200, 1000)}
        X = np.array([feats(p[2], top) for p in P]); mu, sd = X[I].mean(0), X[I].std(0) + 1e-9; X = (X - mu) / sd
        M = {"always the middle level": lambda Z: np.full(len(Z), np.median(y[I])), "words a sentence, one line": ridge(X[I][:, :1], y[I], .1), "words a sentence + rare words": ridge(X[I][:, [0, 5]], y[I], 1), "all ten features, a straight line": ridge(X[I], y[I], 5), "small network (10-8-1, five averaged)": net(X[I], y[I], rng)}
        for n, f in M.items(): Z = X[~I][:, :1] if "one line" in n else X[~I][:, [0, 5]] if "rare" in n else X[~I]; q = np.clip(f(Z), 1, 6); d = np.abs(q - y[~I]); R[n].append((d.mean(), (d <= 1).mean(), rank(q, y[~I]) if q.std() > 1e-9 else 0))
    say("  %-40s %12s %14s %10s" % ("method", "mean error", "within a level", "rank corr."))
    for n, v in R.items(): v = np.array(v); say("  %-40s %12.2f %13.1f%% %10.2f" % (n, v[:, 0].mean(), 100 * v[:, 1].mean(), v[:, 2].mean()))
    a = np.array(R["small network (10-8-1, five averaged)"])[:, 0]
    for n in list(R)[1:4]: d = np.array(R[n])[:, 0] - a; q = np.percentile(d, [2.5, 97.5]); say("  the network's error is smaller than «%s» by %.3f levels (95 %% of the splits: %.3f … %.3f); better in %d of 20 splits" % (n, d.mean(), q[0], q[1], (d > 0).sum()))
    if A.write: pathlib.Path(A.write).write_text("\n".join(o) + "\n", encoding="utf-8")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--write"); main(ap.parse_args())
