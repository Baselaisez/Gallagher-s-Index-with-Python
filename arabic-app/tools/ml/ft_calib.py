# -*- coding: utf-8 -*-
"""ft_calib.py — (v372-FT) temperature scaling of the fine-tuned model, ONE temperature per head, fitted on DEV; no torch, no numpy (it
reads the probabilities `ft_train.py predict` writes: softmax(z / T) = p^(1/T) renormalised, so the logits are not needed).

  python3 -I tools/ml/ft_calib.py fit   --work WORK --run RUN [--pred pred_dev.jsonl]   → RUN/calib.json + RUN/calib.txt
  python3 -I tools/ml/ft_calib.py apply --run RUN --pred F.jsonl --out G.jsonl          → the same predictions, calibrated (for a reader)

THE RULE (pre-registered, v372 R3): the DEV rows are cut in two by sha1("v372-cal|" + id): half A (first hex digit < 8) FITS, half B
REPORTS. T = the minimum of the negative log-likelihood of the gold class on half A over the grid 0.25 … 5.00 (step 0.05), refined by a
golden-section search within ± 0.05 of the best grid point. ECE = Σ_bins (n_b / n) · |accuracy_b − confidence_b| over 15 equal bins of the
top-1 probability; reported before / after on half B (held out from the fit) and on all DEV. The units: a word with a gold ending (end), a
gold role (role), a gold case (case); a LETTER with a gold diacritic class (diac). tools/ml/ft_eval.py then reads every probability of the
run through these temperatures (unless --no-calib): TAU, THETA and the role / word thresholds are chosen on CALIBRATED probabilities.
"""
import argparse, hashlib, json, math, pathlib, sys

HEADS = ["end", "role", "case", "diac"]
LAB = {"end": ["a", "u", "i", "an", "un", "in", "o", "-"],
       "role": ["mubtada", "khabar", "fail", "naib", "maful", "mutlaq", "lah", "maah", "zarf", "ismKana", "khabarKana", "ismInna", "khabarInna",
                "mudafIlayh", "majrur", "nat", "atf", "badal", "hal", "tamyiz", "tawkid", "munada", "mustathna", "noun", "verb", "particle"],
       "case": ["marfu", "mansub", "majrur", "majzum", "mabni", "mabni:marfu", "mabni:mansub", "mabni:majrur", "mabni:majzum"],
       "diac": ["-", "a", "u", "i", "o", "an", "un", "in", "S", "Sa", "Su", "Si", "San", "Sun", "Sin", "e", "ae", "Sae"]}
FLOOR = 1e-6


def read_jsonl(p): return [json.loads(l) for l in pathlib.Path(p).read_text(encoding="utf-8").splitlines() if l.strip()]
def half(i): return "A" if int(hashlib.sha1(("v372-cal|" + i).encode("utf-8")).hexdigest()[0], 16) < 8 else "B"


def scale(p, T):
    """p^(1/T), renormalised (= softmax of the logits divided by T)"""
    if p is None or T == 1.0: return p
    lg = [math.log(max(x, FLOOR)) / T for x in p]; m = max(lg); e = [math.exp(x - m) for x in lg]; s = sum(e)
    return [x / s for x in e]


def pairs(rows, preds, head):
    """[(probabilities, gold index, half)] — the units of the head"""
    by = {r["id"]: r for r in preds}; out = []; L = LAB[head]
    for r in rows:
        p = by.get(r["id"])
        if not p or not p.get(head): continue
        hf = half(r["id"]); gold = r.get(head) or []
        for i, g in enumerate(gold):
            q = p[head][i] if i < len(p[head]) else None
            if q is None or g is None: continue
            if head == "diac":
                for j, x in enumerate(g):
                    if x in L and j < len(q) and q[j]: out.append((q[j], L.index(x), hf))
            elif g in L: out.append((q, L.index(g), hf))
    return out


def nll(P, T): return -sum(math.log(max(scale(p, T)[g], FLOOR)) for p, g, _ in P) / max(1, len(P))


def ece(P, T, bins=15):
    B = [[0, 0.0, 0.0] for _ in range(bins)]
    for p, g, _ in P:
        q = scale(p, T); k = max(range(len(q)), key=lambda j: q[j]); c = q[k]; b = min(bins - 1, int(c * bins)); B[b][0] += 1; B[b][1] += c; B[b][2] += (k == g)
    n = sum(b[0] for b in B)
    return sum(abs(b[2] - b[1]) for b in B if b[0]) / max(1, n)


def fit_T(P):
    grid = [round(0.25 + 0.05 * k, 2) for k in range(96)]; best = min(grid, key=lambda t: (nll(P, t), t))
    a, b = max(0.05, best - 0.05), best + 0.05; g = (math.sqrt(5) - 1) / 2
    for _ in range(20):
        c, d = b - g * (b - a), a + g * (b - a)
        if nll(P, c) < nll(P, d): b = d
        else: a = c
    t = round((a + b) / 2, 4)
    return t if nll(P, t) <= nll(P, best) else best


def cmd_fit(A):
    run = pathlib.Path(A.run); rows = read_jsonl(pathlib.Path(A.work) / "dev.jsonl"); preds = read_jsonl(run / A.pred)
    res = {"rule": "v372 R3 — one T per head, NLL on DEV half A (sha1('v372-cal|'+id) first hex < 8), grid 0.25..5.00 step 0.05 + golden refine; ECE 15 bins on half B and all DEV",
           "pred": A.pred, "T": {}, "heads": {}}
    L = ["v372 — calibration of %s (temperature per head; fitted on DEV half A, reported on half B and on all DEV)" % run, ""]
    for h in HEADS:
        P = pairs(rows, preds, h)
        if not P: continue
        PA = [x for x in P if x[2] == "A"]; PB = [x for x in P if x[2] == "B"]
        if not PA: continue
        T = fit_T(PA); res["T"][h] = T
        d = {"units_A": len(PA), "units_B": len(PB), "T": T, "nll_B_before": round(nll(PB, 1.0), 4), "nll_B_after": round(nll(PB, T), 4),
             "ece_B_before": round(ece(PB, 1.0), 4), "ece_B_after": round(ece(PB, T), 4), "ece_all_before": round(ece(P, 1.0), 4), "ece_all_after": round(ece(P, T), 4)}
        res["heads"][h] = d
        L.append("  %-5s T = %.3f   units A %d / B %d   ECE half B %.4f → %.4f   all DEV %.4f → %.4f   NLL half B %.4f → %.4f" % (
            h, T, len(PA), len(PB), d["ece_B_before"], d["ece_B_after"], d["ece_all_before"], d["ece_all_after"], d["nll_B_before"], d["nll_B_after"]))
    (run / "calib.json").write_text(json.dumps(res, indent=1)); (run / "calib.txt").write_text("\n".join(L) + "\n", encoding="utf-8"); print("\n".join(L))


def load_T(run):
    f = pathlib.Path(run) / "calib.json"
    return json.loads(f.read_text())["T"] if f.exists() else {}


def calibrate_row(p, T):
    """a prediction row → the same row with every probability scaled by its head's T"""
    out = dict(p)
    for h, t in T.items():
        if not p.get(h): continue
        if h == "diac": out[h] = [[scale(q, t) if q else q for q in v] if v else v for v in p[h]]
        else: out[h] = [scale(v, t) if v else v for v in p[h]]
    return out


def cmd_apply(A):
    T = load_T(A.run)
    with open(A.out, "w", encoding="utf-8") as o:
        for p in read_jsonl(A.pred): o.write(json.dumps(calibrate_row(p, T)) + "\n")
    print("calibrated with", T, "→", A.out)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["fit", "apply"]); ap.add_argument("--work"); ap.add_argument("--run", required=True)
    ap.add_argument("--pred", default="pred_dev.jsonl"); ap.add_argument("--out"); A = ap.parse_args()
    if A.cmd == "fit" and "test" in A.pred: print("calibration is fitted on DEV only"); sys.exit(2)
    {"fit": cmd_fit, "apply": cmd_apply}[A.cmd](A)
