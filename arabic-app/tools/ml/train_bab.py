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

(v371-E, 2026-12-10) MORE TRAINING DATA, the one idea not tried. The held-out folds stay the 819 package roots (the same shuffles), the extra roots
go to TRAINING only, and the source rule decides what may be added (CLAUDE.md «Which source decides»). Measured with a numpy twin of train()
(scratch v371/e/bab/bx.py — the same full-batch updates; it reproduces 61.42 / 61.54 exactly), first guess / top-2:
                                                          gate's shuffle (7)   three shuffles (7 / 11 / 23)
    the 819 package roots alone (v370)                    61.42 / 82.05        61.54 / 82.13   (61.42, 61.05, 62.15)
    (a) + 88 roots the shelf attests (SHIPS)              61.78 / 82.42        62.27 / 82.54   (61.78, 61.90, 63.13)
    (a) + (b) camel's calima-msa-r13 Form-I verbs         62.52 / 83.88        61.87 / 83.88   (62.52, 61.66, 61.42)   — 1,300 more roots
(a) is tools/ml/bab_attest.py → content/models/bab_attested.json: the books' cited past–present pairs («نَصَرَ يَنْصُرُ» in Marāḥ, the Emālī
sheets, the Shāfiya …), the packages' Form-I tokens, and the SURE past and present forms of the shelf's running text (a past with its verbal
suffix «فَعَلْتُ / فَعِلُوا / فَعُلَتْ», a present «يَفْعُلُ / تَفْعِلُونَ» — never «أَفْعَلُ», Form IV's past) — both tenses vowelled for the same root,
one vowel on each side (or four in five of at least three votes). On the 315 package roots the same roads also reach they agree 307 times
(97.5 %; sound 222 / 229, defective 58 / 59, hamzated 21 / 21, assimilated 6 / 6); the 8 that differ (نَصَبَ يَنْصِبُ، غَدَرَ يَغْدِرُ … — two
main sources) are listed for the hoca, the package's bāb kept. A 70-root first cut (no defective roots) measured 62.15 / 62.72: the 18 added
since are right on their own evidence and the difference is the shuffle's noise (one shuffle's error ≈ 1.7 points) — nothing was chosen on the
score. Weighting the attested rows ×2 (61.90 / 61.58) was tried and dropped.
(b) is tools/ml/camel_verbs.py (build-time only, writes to scratch): calima-msa-r13 is GPL v2 and the owner has not decided whether anything
derived from it may ship — so the shipped model is (a) alone. camel helps the second guess (top-2 +1.3) more than the first; where its bāb
differs from a package paradigm (32 roots) or an attested one (7) the main source stands and the root is on the hoca's list
(research/bab-camel-hoca-v371.md), never applied. `train()` is unchanged; `--no-attested` measures without (a). The refit re-reads the shelf's
attestations first (bab_attest.main_quiet), so bab_attested.json never lags the corpus; `--sig` folds its rows into the corpus signature.

(v371-B, 2026-12-11, the owner's decision) TEN SHUFFLES, THE MEAN PINNED. The gate read one shuffle (seed 7), and one shuffle's standard error is
about 1.7 points: the shelf grew 819 → 832 package roots and seed 7 fell 61.8 → 59.9 while the ten-shuffle mean moved 61.95 → 61.38 (v371-L's numpy
twin). The cross-validation now runs ten fixed shuffles, SEEDS below (7 first, then 11, 23, 1, 2, 3, 5, 13, 17, 19 — v371-L's) with the same 5 folds,
features, attested training rows and package-root held-out folds; heldOut.acc / top2 / confusion stay seed 7's (every earlier figure comparable) and
heldOut.shuffles carries each shuffle, the mean and the sd. On 832 roots + 86 attested, first guess / top-2 per seed: 59.86/81.85, 61.54/82.45,
62.62/82.81, 61.66/82.57, 62.02/82.21, 60.82/81.25, 60.22/81.25, 63.10/83.05, 60.22/81.97, 61.78/81.85 — mean 61.38 ± 1.08 / 82.13 ± 0.61 (the twin's
figures exactly; 819 roots: 61.95 ± 0.91 / 82.54 ± 0.57). The smoke check «v368-ML» pins the mean. The weights that ship are unchanged (the final fit
still trains on the seed-7 order). The 50 fold fits run on up to 4 processes (BAB_JOBS=1 → serially; the same numbers): a refit or `--check` takes
about 4.7 minutes on 4 cores (was 1.8 for one shuffle), about 15 minutes serially.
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
def corpus_sig(data, att=()):
    s = "|".join(sorted("".join(r[0]) + ":" + r[1] for r in data))
    if att: s += "#att:" + "|".join(sorted("".join(r[0]) + ":" + r[1] for r in att))   # (v371-E) the attested training rows are part of what the model was fitted on
    return hashlib.sha1(s.encode("utf-8")).hexdigest()[:12]

# (v371-E) MORE TRAINING DATA from the MAIN sources only: the Form-I bābs the shelf attests (tools/ml/bab_attest.py → content/models/
# bab_attested.json — the stories' tokens and the books' cited past–present pairs), for roots no package paradigm labels. They are added
# to TRAINING only; the held-out folds stay the package roots, so the figure is comparable with every earlier one. «--no-attested» measures
# without them. No outside library's data is read here (the source rule; camel's calima-msa-r13 is GPL v2 and not shipped).
ATTESTED = ROOT / "content/models/bab_attested.json"
def load_attested(data, fresh=False):
    if "--no-attested" in sys.argv: return []
    if fresh:
        import bab_attest; bab_attest.main_quiet()
    if not ATTESTED.exists(): return []
    known = {r[0] for r in data}
    return [(tuple(r["root"].split()), r["bab"]) for r in json.loads(ATTESTED.read_text(encoding="utf-8"))["rows"] if tuple(r["root"].split()) not in known]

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

# (v371-B, 2026-12-11, the owner's decision) the held-out figure over TEN fixed shuffles of the same 5 folds: seed 7 first (the old
# gate's, still reported as heldOut.acc / top2 / confusion, so every earlier number stays comparable), then the nine v371-L measured
# with its numpy twin. The gate pins the MEAN (heldOut.shuffles.meanAcc / meanTop2): one shuffle's standard error is about 1.7 points.
SEEDS = [7, 11, 23, 1, 2, 3, 5, 13, 17, 19]

def _fold_job(job):
    """one training of the cross-validation: (training rows, held-out rows) → for each held-out row (true bāb, best, second)"""
    tr, test = job
    W = train(tr); out = []
    for root, bab in test:
        pr = predict(W, root); o = sorted(pr, key=pr.get, reverse=True)
        out.append((bab, o[0], o[1]))
    return out

def _run_jobs(jobs):
    """the 50 fold fits are independent and deterministic: run them on up to 4 processes (BAB_JOBS=1 → serially);
    the result is the same number for number either way"""
    import os
    nj = int(os.environ.get("BAB_JOBS", "0") or 0) or min(4, os.cpu_count() or 1)
    if nj > 1:
        try:
            import multiprocessing as mp
            with mp.get_context("fork").Pool(nj) as pool: return pool.map(_fold_job, jobs, chunksize=1)
        except (ImportError, OSError, ValueError):
            pass
    return [_fold_job(j) for j in jobs]

def main():
    data = load()
    if "--sig" in sys.argv:
        att = load_attested(data)
        print(json.dumps({"roots": len(data), "sig": corpus_sig(data, att)})); return
    sys.path.insert(0, str(ROOT / "tools/ml"))
    att = load_attested(data, fresh=not (TRIPLE or CW or "--check" in sys.argv))   # the refit re-reads the shelf's attestations first (bab_attest.py), so the file never lags the corpus
    sig = {"roots": len(data), "sig": corpus_sig(data, att)}
    K = 5; base = [(r[0], r[1]) for r in data]; order = {}; jobs = []
    for s in SEEDS:
        p = list(base); random.seed(s); random.shuffle(p); order[s] = p
        folds = [p[i::K] for i in range(K)]
        for k in range(K): jobs.append(([q for j in range(K) if j != k for q in folds[j]] + att, folds[k]))
    pairs = order[SEEDS[0]]                     # the seed-7 order: the final fit trains on it exactly as before
    res = _run_jobs(jobs)
    each = []; conf = {b: {c: 0 for c in BABS} for b in BABS}
    for si, s in enumerate(SEEDS):
        rows = [x for k in range(K) for x in res[si * K + k]]
        hit = sum(1 for y, b1, b2 in rows if y == b1); t2 = sum(1 for y, b1, b2 in rows if y in (b1, b2)); n = len(rows)
        each.append((s, hit, t2, n))
        if s == SEEDS[0]:
            for y, b1, b2 in rows: conf[y][b1] += 1
    s0, hit, top2, n = each[0]
    accs = [round(100 * h / m, 2) for _, h, _, m in each]; t2s = [round(100 * t / m, 2) for _, _, t, m in each]
    import statistics
    shuffles = {"seeds": SEEDS, "acc": accs, "top2": t2s,
                "meanAcc": round(statistics.mean(100 * h / m for _, h, _, m in each), 2), "meanTop2": round(statistics.mean(100 * t / m for _, _, t, m in each), 2),
                "sdAcc": round(statistics.stdev(100 * h / m for _, h, _, m in each), 2), "sdTop2": round(statistics.stdev(100 * t / m for _, _, t, m in each), 2)}
    counts = {b: sum(1 for _, x in pairs if x == b) for b in BABS}
    majority = max(counts.values()) / len(pairs)
    W = train(pairs + att)
    model = {"babs": BABS, "features": sorted({k for b in BABS for k in W[b]}), "weights": {b: {k: round(v, 4) for k, v in W[b].items() if abs(v) > 1e-4} for b in BABS},
             "trainedOn": len(pairs) + len(att), "attested": len(att), "corpus": sig, "counts": counts, "heldOut": {"folds": K, "n": n, "acc": round(100 * hit / n, 1), "top2": round(100 * top2 / n, 1), "majority": round(100 * majority, 1), "confusion": conf, "seed": SEEDS[0], "shuffles": shuffles},
             "note": "multinomial logistic regression over radical one-hots and radical classes (no class weights); 5-fold held-out on the package roots (acc / top2 / confusion: the seed-7 shuffle; shuffles: ten fixed shuffles, their mean and sd); trained also on the Form-I bābs the shelf attests (bab_attested.json); evidence, not a rule"}
    text = json.dumps(model, ensure_ascii=False, indent=1)
    out = ROOT / "content/models/bab_model.json"
    ten = f"ten shuffles {shuffles['meanAcc']} ± {shuffles['sdAcc']} (top-2 {shuffles['meanTop2']} ± {shuffles['sdTop2']}); seed 7 {model['heldOut']['acc']}% (top-2 {model['heldOut']['top2']}%)"
    if TRIPLE or CW:
        print(f"measured only, nothing written: {len(pairs)} roots, held-out {ten}" + (" · class triple" if TRIPLE else "") + (" · class weights 0.45, L2 0.008" if CW else "")); return
    if "--check" in sys.argv:
        was = out.read_text(encoding="utf-8") if out.exists() else ""
        if was != text:
            print(f"DRIFT: the shipped bab model no longer matches a fresh fit (fresh: {len(pairs)} roots, held-out {ten}). The corpus or the trainer changed — run the refit chain:\n  {REFIT}")
            sys.exit(1)
        print(f"bab model unchanged — {len(pairs)} roots, held-out {ten}")
        return
    out.write_text(text, encoding="utf-8")
    print(f"bab model: {len(pairs)} roots (+{len(att)} attested, training only), held-out {ten}, majority {model['heldOut']['majority']}%")
    print("each shuffle (seed: acc / top-2):", "  ".join(f"{s}: {a} / {t}" for s, a, t in zip(SEEDS, accs, t2s)))
    print("counts", counts)
    for b in BABS: print(" ", b, conf[b])

if __name__ == "__main__": main()
