# -*- coding: utf-8 -*-
"""Train the BAB MODEL: predict the Form-I bab (nasara / daraba / fataha / samia / karuma / hasiba) of a
sound-or-weak triliteral root from its three radicals — learned from every Form-I paradigm the packages
store. A multinomial logistic regression over one-hot radical features (letter × position, the weak-letter
and hamza flags, the guttural-second/third flags that pull to fataha, the geminate flag), trained with
plain gradient descent in numpy-free Python; 5-fold cross-validation reports the held-out accuracy the
Learning lab shows. The model is EVIDENCE for the Sarf lab when the corpus is silent — never a rule.

  python3 tools/ml/train_bab.py            → content/models/bab_model.json  (weights + held-out report)
  python3 tools/ml/train_bab.py --check    → refit and compare with the shipped file; exit 1 on drift (the release gate)

  python3 tools/ml/train_bab.py --sig      → the corpus signature only (no training): what the shipped model's "corpus" must equal

  python3 tools/ml/train_bab.py --triple   → MEASURE the class triple (cls:GSW) on top; --cw → the tempered class weights (0.45) and L2 0.008
                                              (both print, and write nothing)

(v365-F fix365) the owner's list asked for the radicals' CLASSES beside the one-hots — a guttural in second/third place (gutt23),
waw / ya first, hamza second, guttural first, the mithal-wawi with a guttural (وَهَبَ يَهَبُ against وَعَدَ يَعِدُ), the two lafīf
shapes, labial / sonorant / emphatic second and third radicals, the geminate with a guttural first, the class triple and pair
(cls:GSW, c23:SW) — with L2 0.008 and class weights tempered by an exponent of 0.45. As specified it measured 59.3 / 79.6 against
61.3 / 80.5 on 796 roots (one shuffle) and was held back.

(v368-ML) WHY, and what ships. Measured again on 807 roots under THREE shuffles of the 5 folds (seeds 7, 11, 23; scratch x_bab.py),
first guess / top-2, mean of the three:
    the one-hots alone (shipped until now)                 60.76 / 79.60   (61.34, 60.10, 60.84 — the shuffle alone moves it 1.2 points)
    the list as specified (features + L2 0.008 + weights)  60.14 / 79.22
    the same without the class weights                     61.46 / 80.17
    the features without the triple, L2 0.003 (SHIPS)      61.92 / 80.34   (62.83, 61.21, 61.71)
    … the same with L2 0.008 and the class weights         60.88 / 79.72
The class FEATURES were never the loss; the tempered class WEIGHTS are: they double the guesses of the rare bābs (samiʿa 27 → 56
guesses, ḥasiba 0 → 5, karuma 0 → 3 at seed 7) and pay for them in the two large ones — وَجَدَ and وَأَدَ go to ḥasiba, عَبَسَ / حَرَمَ / غَمَسَ
to samiʿa (24 roots lost, 21 won; over three shuffles −1.3 points). So the owner's features ship, the weights do not. The class
TRIPLE is left out for its bytes, not its score (343 sparse cells for 807 roots: the model file's gzip 3.2 → 9.9 KB inside the
core slice, against 4.9 KB without it; with it and L2 0.008: 61.46 / 80.17). One shuffle's standard error on 807 roots is about
1.7 points: every figure above is inside it — «not lower» is what is claimed, not «better».
BabModel.feats() in reader.html mirrors feats() below exactly.

(v370-Sh, 2026-12-04) The roots are 819 now (807 at v368-ML; 14 are held by Shudhūr alone: نبذ سجن جلد ندر ذلل فغر ظرف شحو حقد
حجو تخذ خلف حدد لصق) and the same fit falls to 61.05 / 80.9 over the three shuffles (60.68, 61.05, 61.42; the
gate's shuffle 60.7). Tried on 819 roots (scratch v370/sh/bx*.py, means of seeds 7 / 11 / 23): the pair features r2r3 61.05, c12 + c13
61.0, a neighbour back-off on r2r3 60.80, naive Bayes and NB + LR ensembles ≤ 60.8, no first-radical one-hot 59.2, L2 0.002 / 0.005
61.25 / 61.34 — and TRAINING TO CONVERGENCE: 400 passes at 0.15 stopped short (the loss still falling); 1200 passes at 0.45 (SHIPS)
61.54 / 82.13 (61.42, 61.05, 62.15 — no shuffle lower than before), 1600 → 61.46, 2000 → 61.42. Still inside one shuffle's error:
«not lower», as above. The gate's 62.8 was the 807-root shuffle (62.83); on 819 roots no honest change found here reaches it.
"""
import hashlib, json, math, pathlib, random, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
DIA = re.compile("[ً-ْٰ]")
LETTERS = list("ءابتثجحخدذرزسشصضطظعغفقكلمنهويى")
GUTT = set("ءهعحغخ")
LAB = set("بمفو"); SON = set("لرنم"); EMPH = set("صضطظ")
TRIPLE = "--triple" in sys.argv; CW = "--cw" in sys.argv   # measurement switches (v368-ML): the class triple; the class weights + L2 0.008
L2 = 0.008 if CW else 0.003; CW_EXP = 0.45 if CW else 0.0

def cls(c):
    if c == "ء": return "A"
    if c in "وي": return "W"
    if c in GUTT: return "G"
    if c in EMPH: return "E"
    if c in "بمف": return "L"
    if c in "لرن": return "N"
    return "S"
BABS = ["nasara", "daraba", "fataha", "samia", "karuma", "hasiba"]
WAZN_BAB = {"فَعَلَ يَفْعُلُ": "nasara", "فَعَلَ يَفْعِلُ": "daraba", "فَعَلَ يَفْعَلُ": "fataha", "فَعِلَ يَفْعَلُ": "samia", "فَعُلَ يَفْعُلُ": "karuma", "فَعِلَ يَفْعِلُ": "hasiba"}

def bare(s): return DIA.sub("", s or "").replace("ـ", "")

# (v368-ML) the refit chain a stale model is answered with, and the corpus the model was fitted on in a line: the roots and their
# bābs, hashed. `--sig` prints the corpus's signature without training (under a second) — the smoke suite compares it with the
# signature the shipped model carries, so a model left behind by a content wave fails by name instead of by seven speed checks.
REFIT = "python3 tools/build_prototype.py && node tools/gen_irab_model.js && python3 tools/build_prototype.py && node tools/gen_drills.js && python3 -m qissa_core.ml_engine && python3 tools/ml/train_bab.py && node tools/ml/figure_feats.js > content/models/figure_feats.json && python3 tools/ml/train_figures.py && python3 tools/build_prototype.py"
def corpus_sig(data):
    return hashlib.sha1("|".join(sorted("".join(r[0]) + ":" + r[1] for r in data)).encode("utf-8")).hexdigest()[:12]

def load():
    rows = []
    for gp in sorted((ROOT / "content/samples").glob("*/glossary.json")):
        pkg = gp.parent
        mp = pkg / "morphology.json"
        if not mp.exists(): continue
        gl = json.loads(gp.read_text(encoding="utf-8"))["entries"]
        mo = json.loads(mp.read_text(encoding="utf-8"))["verbs"]
        for lex, e in mo.items():
            w = e.get("wazn", "")
            bab = next((b for k, b in WAZN_BAB.items() if w.startswith(k)), None)
            if not bab: continue
            g = gl.get(lex) or {}
            root = (g.get("root") or "").split()
            if len(root) != 3: continue
            rows.append((tuple(root), bab, lex, e.get("mazi", [""])[0]))
    # one vote per root: the same root in two packages is one datum
    seen = {}; out = []
    for r in rows:
        if r[0] in seen: continue
        seen[r[0]] = 1; out.append(r)
    return out

def feats(root):
    f = {"bias": 1.0}
    r1, r2, r3 = root
    for i, c in enumerate((r1, r2, r3)):
        f[f"L{i}:{c}"] = 1.0
    if r2 in GUTT: f["gutt2"] = 1.0
    if r3 in GUTT: f["gutt3"] = 1.0
    if r1 in "وي": f["weak1"] = 1.0
    if r2 in "وي": f["weak2"] = 1.0
    if r3 in "وي": f["weak3"] = 1.0
    if r1 == "ء": f["hamza1"] = 1.0
    if r3 == "ء": f["hamza3"] = 1.0
    if r2 == r3: f["gem"] = 1.0
    if r2 == "و": f["w2"] = 1.0
    if r2 == "ي": f["y2"] = 1.0
    if r3 == "و": f["w3"] = 1.0
    if r3 == "ي": f["y3"] = 1.0
    # (v368-ML) the radicals' classes — the owner's list (v365-F), shipped without the triple and without class weights: see the module note
    if r2 in GUTT or r3 in GUTT: f["gutt23"] = 1.0
    if r1 == "و": f["w1"] = 1.0
    if r1 == "ي": f["y1"] = 1.0
    if r2 == "ء": f["hamza2"] = 1.0
    if r1 in GUTT: f["gutt1"] = 1.0
    if r1 == "و" and (r2 in GUTT or r3 in GUTT): f["w1_gutt"] = 1.0
    if r2 in "وي" and r3 in "وي": f["lafif_maqrun"] = 1.0
    if r1 in "وي" and r3 in "وي": f["lafif_mafruq"] = 1.0
    if r2 in LAB: f["lab2"] = 1.0
    if r3 in LAB: f["lab3"] = 1.0
    if r2 in SON: f["son2"] = 1.0
    if r3 in SON: f["son3"] = 1.0
    if r2 in EMPH: f["emph2"] = 1.0
    if r3 in EMPH: f["emph3"] = 1.0
    if r2 == r3 and r1 in GUTT: f["gem_gutt1"] = 1.0
    if TRIPLE: f["cls:" + cls(r1) + cls(r2) + cls(r3)] = 1.0
    f["c23:" + cls(r2) + cls(r3)] = 1.0
    return f

def train(data, epochs=1200, lr=0.45, l2=L2, cw_exp=CW_EXP):   # (v370-Sh) to convergence: was 400 / 0.15
    W = {b: {} for b in BABS}
    n = len(data)
    # tempered class weights: (n / (K · count))^cw_exp over the bābs present in this training set
    cnt = {b: sum(1 for _, x in data if x == b) for b in BABS}; K0 = sum(1 for b in BABS if cnt[b])
    cw = {b: ((n / (K0 * cnt[b])) ** cw_exp if cnt[b] else 1.0) for b in BABS}
    for ep in range(epochs):
        grad = {b: {} for b in BABS}
        for root, bab in data:
            f = feats(root)
            scores = {b: sum(W[b].get(k, 0.0) * v for k, v in f.items()) for b in BABS}
            m = max(scores.values()); ex = {b: math.exp(scores[b] - m) for b in BABS}; z = sum(ex.values())
            for b in BABS:
                p = ex[b] / z; y = 1.0 if b == bab else 0.0
                for k, v in f.items(): grad[b][k] = grad[b].get(k, 0.0) + cw[bab] * (p - y) * v
        for b in BABS:
            for k, gv in grad[b].items():
                W[b][k] = W[b].get(k, 0.0) - lr * (gv / n + l2 * W[b].get(k, 0.0))
    return W

def predict(W, root):
    f = feats(root)
    scores = {b: sum(W[b].get(k, 0.0) * v for k, v in f.items()) for b in BABS}
    m = max(scores.values()); ex = {b: math.exp(scores[b] - m) for b in BABS}; z = sum(ex.values())
    return {b: ex[b] / z for b in BABS}

def main():
    data = load()
    if "--sig" in sys.argv:
        print(json.dumps({"roots": len(data), "sig": corpus_sig(data)})); return
    sig = {"roots": len(data), "sig": corpus_sig(data)}
    random.seed(7); random.shuffle(data)
    pairs = [(r[0], r[1]) for r in data]
    K = 5; folds = [pairs[i::K] for i in range(K)]
    hit = 0; n = 0; conf = {b: {c: 0 for c in BABS} for b in BABS}; top2 = 0
    for k in range(K):
        test = folds[k]; tr = [p for j in range(K) if j != k for p in folds[j]]
        W = train(tr)
        for root, bab in test:
            pr = predict(W, root); best = max(pr, key=pr.get); n += 1
            if best == bab: hit += 1
            if bab in sorted(pr, key=pr.get, reverse=True)[:2]: top2 += 1
            conf[bab][best] += 1
    counts = {b: sum(1 for _, x in pairs if x == b) for b in BABS}
    majority = max(counts.values()) / len(pairs)
    W = train(pairs)
    model = {"babs": BABS, "features": sorted({k for b in BABS for k in W[b]}), "weights": {b: {k: round(v, 4) for k, v in W[b].items() if abs(v) > 1e-4} for b in BABS},
             "trainedOn": len(pairs), "corpus": sig, "counts": counts, "heldOut": {"folds": K, "n": n, "acc": round(100 * hit / n, 1), "top2": round(100 * top2 / n, 1), "majority": round(100 * majority, 1), "confusion": conf},
             "note": "multinomial logistic regression over radical one-hots and radical classes (no class weights); 5-fold held-out; evidence, not a rule"}
    text = json.dumps(model, ensure_ascii=False, indent=1)
    out = ROOT / "content/models/bab_model.json"
    if TRIPLE or CW:
        print(f"measured only, nothing written: {len(pairs)} roots, held-out {model['heldOut']['acc']}% (top-2 {model['heldOut']['top2']}%)" + (" · class triple" if TRIPLE else "") + (" · class weights 0.45, L2 0.008" if CW else "")); return
    if "--check" in sys.argv:
        was = out.read_text(encoding="utf-8") if out.exists() else ""
        if was != text:
            print(f"DRIFT: the shipped bab model no longer matches a fresh fit (fresh: {len(pairs)} roots, held-out {model['heldOut']['acc']}%). The corpus or the trainer changed — run the refit chain:\n  {REFIT}")
            sys.exit(1)
        print(f"bab model unchanged — {len(pairs)} roots, held-out {model['heldOut']['acc']}% (top-2 {model['heldOut']['top2']}%)")
        return
    out.write_text(text, encoding="utf-8")
    print(f"bab model: {len(pairs)} roots, held-out acc {model['heldOut']['acc']}% (top-2 {model['heldOut']['top2']}%, majority {model['heldOut']['majority']}%)")
    print("counts", counts)
    for b in BABS: print(" ", b, conf[b])

if __name__ == "__main__": main()
