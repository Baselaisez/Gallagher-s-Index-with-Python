# -*- coding: utf-8 -*-
"""Train the FIGURE PREDICTOR: which badiʿ figure(s) a sentence carries, from the surface features the reader's
FigurePredictor.feats() computes (tools/ml/figure_feats.js dumps them). One-vs-rest logistic regression per kind with L2,
plain gradient descent, numpy-free. Graded HELD-OUT BY CHAPTER (leave-one-chapter-out over every chapter that carries
authored frames): top-3 hit rate (the authored kind is among the model's three best), micro precision/recall at 0.5.
The model is a shortlist beside the engine's exact reading — evidence, never a rule.

  python3 tools/ml/train_figures.py [content/models/figure_feats.json]  → content/models/figure_model.json
  python3 tools/ml/train_figures.py --sig     → the labelled corpus's signature only (no training)
  python3 tools/ml/train_figures.py --check   → refit and compare with the shipped file; exit 1 on drift (the release gate)

(v368-ML) WHAT 103 LABELLED SENTENCES CAN CARRY. 32 kinds, 21 of them met in three sentences or fewer (ten in ONE): the held-out
top-3 is 22.3 % against 20.4 % for always naming the three commonest kinds of the training fold ("majorityTop3" in the model's
report) — two sentences of 103 — and F1 is 10 (recall 6.1 %). The data cannot carry a 32-way shortlist. The page therefore shows a kind only where the model met it in at
least five framed sentences AND now gives it 0.5 or more (FigurePredictor.badge), says so beside it, and shows nothing otherwise;
the exact reading stays BadiEngine's. More framed sentences are the remedy, not a different estimator.

(v365-F fix365) each kind's POSITIVES are weighted by sqrt(negatives / positives) for that kind, capped at 6: a figure met in
three sentences out of two hundred was learned as «never» (recall 2.6%); the square root and the cap keep the rare kinds from
being inflated into false alarms.
"""
import hashlib, json, math, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
SRC = pathlib.Path(ARGS[0]) if ARGS else ROOT / "content/models/figure_feats.json"
POS_CAP = 6.0
# (v368-ML) the refit chain, and the labelled sentences the model was fitted on as one line (the page computes the same line from
# the stories it holds — FigurePredictor.corpusSig368 — so a model left behind by a content wave is named in the smoke suite)
REFIT = "python3 tools/build_prototype.py && node tools/gen_irab_model.js && python3 tools/build_prototype.py && node tools/gen_drills.js && python3 -m qissa_core.ml_engine && python3 tools/ml/train_bab.py && node tools/ml/figure_feats.js > content/models/figure_feats.json && python3 tools/ml/train_figures.py && python3 tools/build_prototype.py"
def corpus_sig(rows):
    lab = sorted(r["story"] + ":" + str(r["ch"]) + ":" + str(r["sen"]) + "=" + ",".join(sorted(r["labels"])) for r in rows if r["labels"])
    return {"sentences": len(rows), "labelled": len(lab), "sig": hashlib.sha1("|".join(lab).encode("utf-8")).hexdigest()[:12]}

def train(rows, kinds, epochs=300, lr=0.2, l2=0.002, pos_cap=POS_CAP):
    W = {k: {} for k in kinds}; n = len(rows)
    pw = {}
    for k in kinds:
        pk = sum(1 for r in rows if k in r["labels"]); nk = len(rows) - pk
        pw[k] = min(pos_cap, math.sqrt(nk / max(1, pk)))
    for ep in range(epochs):
        grad = {k: {} for k in kinds}
        for r in rows:
            f = r["feats"]; labs = set(r["labels"])
            for k in kinds:
                z = sum(W[k].get(a, 0.0) * v for a, v in f.items())
                pz = 1.0 / (1.0 + math.exp(-max(-30, min(30, z)))); y = 1.0 if k in labs else 0.0
                cw = pw[k] if y else 1.0
                for a, v in f.items(): grad[k][a] = grad[k].get(a, 0.0) + cw * (pz - y) * v
        for k in kinds:
            for a, g in grad[k].items(): W[k][a] = W[k].get(a, 0.0) - lr * (g / n + l2 * W[k].get(a, 0.0))
    return W

def predict(W, kinds, f):
    out = {}
    for k in kinds:
        z = sum(W[k].get(a, 0.0) * v for a, v in f.items()); out[k] = 1.0 / (1.0 + math.exp(-max(-30, min(30, z))))
    return out

def main():
    d = json.loads(SRC.read_text(encoding="utf-8")); kinds = d["kinds"]; rows = d["rows"]
    sig = corpus_sig(rows)
    if "--sig" in sys.argv:
        print(json.dumps(sig)); return
    pos = [r for r in rows if r["labels"]]; neg = [r for r in rows if not r["labels"]]
    # (v372-INT2) the negatives are the unframed sentences FIRST by the hash of their own key (story:chapter:sentence), not the first of a seeded
    # shuffle of the shelf's list: a shuffle re-deals every place when one sentence is added anywhere (131 sentences of eight new stories changed
    # 286 of the 309), so a content wave with no figure in it moved the held-out score (24 → 21 of 103). Keyed on its own identity a sentence
    # stays in or out whatever else the shelf holds; a new sentence enters only by ranking in (6 of 309 for those 131). The same uniform
    # sample, the same size (three per positive); the held-out positives are not touched.
    neg = sorted(neg, key=lambda r: hashlib.sha1(f"{r['story']}:{r['ch']}:{r['sen']}".encode("utf-8")).hexdigest())[: max(len(pos) * 3, 60)]
    data = pos + neg
    chapters = sorted({(r["story"], r["ch"]) for r in pos})
    hit3 = 0; n3 = 0; tp = fp = fn = 0; base3 = 0
    for chk in chapters:
        test = [r for r in data if (r["story"], r["ch"]) == chk and r["labels"]]
        tr = [r for r in data if (r["story"], r["ch"]) != chk]
        # (v368-ML) the baseline the shortlist must beat to mean anything: always naming the three commonest kinds of the training fold
        cnt = {}
        for r in tr:
            for k in r["labels"]: cnt[k] = cnt.get(k, 0) + 1
        maj = sorted(cnt, key=lambda k: (-cnt[k], kinds.index(k)))[:3]
        base3 += sum(1 for r in test if any(k in maj for k in r["labels"]))
        W = train(tr, kinds)
        for r in test:
            pr = predict(W, kinds, r["feats"]); top3 = sorted(pr, key=pr.get, reverse=True)[:3]
            n3 += 1; hit3 += 1 if any(k in top3 for k in r["labels"]) else 0
            for k in kinds:
                y = k in r["labels"]; yh = pr[k] >= 0.5
                tp += 1 if (y and yh) else 0; fp += 1 if (yh and not y) else 0; fn += 1 if (y and not yh) else 0
    prec = tp / (tp + fp) if tp + fp else 0.0; rec = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * prec * rec / (prec + rec) if prec + rec else 0.0
    W = train(data, kinds)
    counts = {k: sum(1 for r in pos if k in r["labels"]) for k in kinds}
    model = {"kinds": kinds, "features": sorted({a for k in kinds for a in W[k]}),
             "weights": {k: {a: round(v, 4) for a, v in W[k].items() if abs(v) > 1e-4} for k in kinds},
             "trainedOn": len(data), "corpus": sig, "positives": len(pos), "negatives": len(neg), "counts": counts,
             "heldOut": {"byChapter": len(chapters), "n": n3, "top3": round(100 * hit3 / n3, 1) if n3 else 0.0, "majorityTop3": round(100 * base3 / n3, 1) if n3 else 0.0, "precision": round(100 * prec, 1), "recall": round(100 * rec, 1), "f1": round(100 * f1, 1)},
             "note": "one-vs-rest logistic regression over surface features, positives weighted sqrt(neg/pos) capped at 6; negatives three per positive, first by the hash of their key; held out by chapter; a shortlist, never a rule"}
    text = json.dumps(model, ensure_ascii=False, indent=1); out = ROOT / "content/models/figure_model.json"
    if "--check" in sys.argv:
        was = out.read_text(encoding="utf-8") if out.exists() else ""
        if was != text:
            print(f"DRIFT: the shipped figure model no longer matches a fresh fit (fresh: {len(pos)} labelled, top-3 {model['heldOut']['top3']}%). The corpus, the features or the trainer changed — run the refit chain:\n  {REFIT}"); sys.exit(1)
        print(f"figure model unchanged — {len(pos)} labelled sentences, top-3 {model['heldOut']['top3']}% (always naming the three commonest kinds: {model['heldOut']['majorityTop3']}%), F1 {model['heldOut']['f1']}%"); return
    out.write_text(text, encoding="utf-8")
    print(f"figure model: {len(pos)} labelled sentences (+{len(neg)} without a figure), {len(chapters)} chapters held out in turn: top-3 {model['heldOut']['top3']}% (the three commonest kinds alone: {model['heldOut']['majorityTop3']}%), P {model['heldOut']['precision']}% R {model['heldOut']['recall']}% F1 {model['heldOut']['f1']}%")
    print("counts", {k: v for k, v in counts.items() if v})

if __name__ == "__main__": main()
