# -*- coding: utf-8 -*-
"""(v373-ML) THE FINAL TEST in the owner's notebook (tools/ml/colab/final_test.ipynb): the MODEL ALONE against his TEST gold, read once.
No torch here (the predictions come from `ft_train.py predict --final-test`); it travels in the sealed test bundle that
`ft_data.py testbundle` writes. Four steps, each refusing what the one before it did not leave:

  python3 ft_final_test.py freeze --root ROOT --work work --readers teacher=RUN,s4=RUN,s6=RUN --bundle qissa_test_bundle_v372.zip
      BEFORE the test file is opened: for every reader the sha256 of model.pt, calib.json and pred_dev.jsonl, the kept seed (seeds.json),
      the sealed bundle's sha256, and each head's CERTAIN threshold chosen on DEV (below) → ROOT/final_test_freeze.json. A freeze that is
      already there must match the files as they are now (a model changed after its freeze is refused).
  python3 ft_final_test.py unseal --root ROOT --bundle qissa_test_bundle_v372.zip --out sealed_test [--force-rerun]
      the freeze must exist and match; ROOT/final_test_DONE must NOT exist (a second read is refused; --force-rerun allows it and the
      score is then marked «not a single read», with the count of reads); the rows' sha256 must equal the bundle's manifest → sealed_test/test.jsonl
  (the notebook then runs `ft_train.py predict --final-test` for each reader → ROOT/final_test/pred_test_<reader>.jsonl)
  python3 ft_final_test.py score --root ROOT --rows sealed_test/test.jsonl [--force-rerun]
      the freeze is checked again; the scores (aggregates only: no id, no word) → ROOT/final_test/final_test.{json,txt}; ROOT/final_test_DONE.

WHAT IS SCORED (the model ALONE; the engines against the model on TEST is our side's, `ft_intake.py --final-test`, once):
  per reader (teacher, s4, s6), for all TEST records and per batch (the record's group): the ENDING, the ROLE, the CASE (top class against
  the gold), the LETTER vowels (each letter's class in the key space: sukūn = no mark, dagger = fatḥa), the WHOLE WORD (every letter
  right), the SENTENCE (every judged word of the record right: by ending, and by whole word); and CERTAIN-PRECISION — of the answers whose
  calibrated probability reaches the head's threshold, how many are wrong, and how many words that covers. The threshold is chosen on
  DEV before the test is opened: the smallest of 0.50 … 0.999 at which the DEV answers at or above it are right ≥ 99.5 % of the time
  (Yaqin369's «certain» bar); none reaching it → «no certain tier» for that head.
Nothing computed here feeds back into training, calibration or the choice of seed: those were made on DEV and are frozen above.
"""
import argparse, collections, hashlib, json, os, pathlib, sys, time, zipfile

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ft_calib as K   # noqa: E402

LAB = K.LAB; HEADS = ["end", "role", "case", "diac"]
DKEY = {"o": "-", "e": "a", "ae": "a", "Sae": "Sa"}; DKEYI = [LAB["diac"].index(DKEY.get(c, c)) for c in LAB["diac"]]
MAXC = 20; TARGET = 0.995
GRID = [0.5, 0.6, 0.7, 0.8, 0.85, 0.9, 0.93, 0.95, 0.97, 0.98, 0.99, 0.995, 0.999]


def die(m): print("REFUSED: " + m); sys.exit(2)
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest() if pathlib.Path(p).exists() else None
def read_jsonl(p): return [json.loads(l) for l in pathlib.Path(p).read_text(encoding="utf-8").splitlines() if l.strip()]
def argmax(v): return max(range(len(v)), key=lambda j: v[j])


def key_probs(q):
    s = [0.0] * len(LAB["diac"])
    for j, p in enumerate(q): s[DKEYI[j]] += p
    return s


def units(rows, preds):
    """per record: per word the judged units → {head: (right, p_top)} ; diac → per letter and the whole word"""
    by = {p["id"]: p for p in preds}; out = []
    for r in rows:
        p = by.get(r["id"]); n = len(r["words"]); rec = {"group": r.get("group") or r.get("genre") or r.get("source") or "", "words": []}
        if not p: out.append(dict(rec, missing=True)); continue
        for i in range(n):
            w = {}
            for h in ("end", "role", "case"):
                g = (r.get(h) or [None] * n)[i]; q = (p.get(h) or [None] * n)[i] if p.get(h) else None
                if g in LAB[h] and q: k = argmax(q); w[h] = (LAB[h][k] == g, q[k])
            g = (r.get("diac") or [None] * n)[i]; q = (p.get("diac") or [None] * n)[i] if p.get("diac") else None
            if g and len(g) != len(r["words"][i]): g = None   # (v373, as ft_train 771f985f) marks that do not line up with the letters are no label
            if g and q:
                g = g[:MAXC]; L = []
                for j, x in enumerate(g):
                    if x in LAB["diac"] and j < len(q) and q[j]: kp = key_probs(q[j]); k = argmax(kp); L.append((k == DKEYI[LAB["diac"].index(x)], kp[k]))
                if L: w["letters"] = L
                if L and all(x is not None for x in g) and len(L) == len(g): w["word"] = (all(ok for ok, _ in L), min(pp for _, pp in L))
            rec["words"].append(w)
        out.append(rec)
    return out


def thresholds(rows, preds, T):
    """each head's CERTAIN threshold on DEV (calibrated): the smallest grid value whose answers at or above it are right ≥ 99.5 %"""
    U = units(rows, [K.calibrate_row(p, T) for p in preds]); res = {}
    for h in ("end", "role", "case", "word"):
        xs = [w[h] for r in U if not r.get("missing") for w in r["words"] if h in w]; pick = None; info = {}
        for t in GRID:
            c = [ok for ok, pp in xs if pp >= t]
            info[str(t)] = [sum(c), len(c)]
            if pick is None and c and sum(c) / len(c) >= TARGET: pick = t
        res[h] = {"threshold": pick, "dev": info, "dev_units": len(xs)}
    return res


def cmd_freeze(A):
    root = pathlib.Path(A.root); fz = root / "final_test_freeze.json"; readers = dict(x.split("=", 1) for x in A.readers.split(",") if x)
    seeds = root / "seeds" / "seeds.json"; kept = json.loads(seeds.read_text())["best"] if seeds.exists() else None
    now = {"readers": {k: {"run": v, "model.pt": sha(pathlib.Path(v) / "model.pt"), "calib.json": sha(pathlib.Path(v) / "calib.json"), "pred_dev.jsonl": sha(pathlib.Path(v) / "pred_dev.jsonl")} for k, v in readers.items()},
           "kept_seed_run": kept, "seeds.json": sha(seeds), "test_bundle": sha(A.bundle)}
    for k, v in now["readers"].items():
        if not v["model.pt"]: die("%s has no model.pt (%s)" % (k, v["run"]))
        if not v["calib.json"] or not v["pred_dev.jsonl"]: die("%s has no calibration / DEV predictions yet: run its notebook to the end first" % k)
    if "teacher" in readers and kept and os.path.normpath(readers["teacher"]) != os.path.normpath(kept): die("the teacher given (%s) is not the kept seed (%s)" % (readers["teacher"], kept))
    if fz.exists():
        was = json.loads(fz.read_text())
        for k in ("readers", "kept_seed_run", "seeds.json", "test_bundle"):
            if was.get(k) != now[k]: die("the files changed after the freeze (%s): a model frozen for the test may not change — the test would no longer be its first read" % k)
        print("freeze exists and matches:", fz); return
    dev = read_jsonl(pathlib.Path(A.work) / "dev.jsonl"); th = {}
    for k, v in readers.items(): th[k] = thresholds(dev, read_jsonl(pathlib.Path(v) / "pred_dev.jsonl"), K.load_T(v))
    now.update({"thresholds": th, "target": TARGET, "made": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                "rule": "frozen BEFORE the test file is opened; thresholds chosen on DEV (calibrated, the smallest grid value with DEV precision ≥ 99.5 %)"})
    fz.write_text(json.dumps(now, indent=1)); print("frozen before the test →", fz)
    for k, t in th.items(): print("  %-8s certain thresholds (DEV): %s" % (k, {h: d["threshold"] for h, d in t.items()}))


def check_freeze(root):
    fz = root / "final_test_freeze.json"
    if not fz.exists(): die("no final_test_freeze.json: the kept run is frozen before the test is opened (run the freeze cell)")
    F = json.loads(fz.read_text())
    for k, v in F["readers"].items():
        for f in ("model.pt", "calib.json", "pred_dev.jsonl"):
            if sha(pathlib.Path(v["run"]) / f) != v[f]: die("%s/%s changed after the freeze" % (k, f))
    return F


def reads(root): f = root / "final_test_reads.log"; return len(f.read_text().splitlines()) if f.exists() else 0


def cmd_unseal(A):
    root = pathlib.Path(A.root); F = check_freeze(root)
    if (root / "final_test_DONE").exists() and not A.force_rerun:
        die("the final test was already read (%s). A second read is not a test: pass FORCE_RERUN = True only knowing the score then no longer counts as a single read" % (root / "final_test_DONE"))
    if sha(A.bundle) != F["test_bundle"]: die("the test bundle is not the one recorded in the freeze")
    with zipfile.ZipFile(A.bundle) as z:
        man = json.loads(z.read("test_manifest.json")); data = z.read("sealed/test.jsonl")
    if hashlib.sha256(data).hexdigest() != man["sha256"]: die("the sealed rows' sha256 differs from the manifest")
    out = pathlib.Path(A.out); out.mkdir(parents=True, exist_ok=True); (out / "test.jsonl").write_bytes(data)
    with open(root / "final_test_unseal.log", "a") as o: o.write("%s unsealed%s\n" % (time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), " FORCE_RERUN" if A.force_rerun else ""))
    print("unsealed %d rows (%s%s) → %s" % (man["rows"], man["kind"], "" if not man.get("mock") else " — MOCK", out / "test.jsonl"))


def pct(a, b): return "%6.2f %% (%d / %d)" % (100.0 * a / b, a, b) if b else "—"


def score_reader(rows, preds, T, th):
    U = units(rows, [K.calibrate_row(p, T) for p in preds]); parts = collections.defaultdict(list)
    for r in U: parts["ALL"].append(r); parts[r["group"]].append(r)
    res = {}
    for name, R in parts.items():
        s = collections.Counter(); s["records"] = len(R); s["records without predictions"] = sum(1 for r in R if r.get("missing"))
        for r in R:
            if r.get("missing"): continue
            for h in ("end", "word"):
                js = [w[h][0] for w in r["words"] if h in w]
                if js and len(js) == len(r["words"]): s["sentence n:" + h] += 1; s["sentence right:" + h] += all(js)
            for w in r["words"]:
                for h in ("end", "role", "case", "word"):
                    if h not in w: continue
                    ok, pp = w[h]; s["n:" + h] += 1; s["right:" + h] += ok
                    t = (th.get(h) or {}).get("threshold")
                    if t is not None and pp >= t: s["certain n:" + h] += 1; s["certain wrong:" + h] += not ok
                for ok, _ in w.get("letters", []): s["n:letter"] += 1; s["right:letter"] += ok
        res[name] = dict(s)
    return res


def cmd_score(A):
    root = pathlib.Path(A.root); F = check_freeze(root)
    if (root / "final_test_DONE").exists() and not A.force_rerun: die("the final test was already scored: a second read is not a test (FORCE_RERUN)")
    rows = read_jsonl(A.rows)
    if not all(r.get("split") == "test" for r in rows): die("these rows are not the sealed TEST rows")
    n_read = reads(root) + 1; out = root / "final_test"; out.mkdir(parents=True, exist_ok=True)   # a READ is a score seen: a crash before this line is no read
    with open(root / "final_test_reads.log", "a") as o: o.write("%s scored (read %d)%s\n" % (time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), n_read, " FORCE_RERUN" if A.force_rerun else ""))
    mock = all(str(r["id"]).startswith("mock-") for r in rows)
    L = ["v373 — the FINAL TEST: the model ALONE against the owner's TEST gold (%s; read %d%s)" % (time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), n_read,
         "" if n_read <= 1 else " — NOT A SINGLE READ: FORCE_RERUN was used, this score no longer counts as a test"), "%d TEST records%s; frozen %s" % (len(rows), " — MOCK (train rows renamed: a check of the notebook, not a score)" if mock else "", F["made"]), ""]
    res = {"read": n_read, "single_read": n_read <= 1, "mock": mock, "freeze": F["made"], "readers": {}}
    for k, v in F["readers"].items():
        pf = out / ("pred_test_%s.jsonl" % k)
        if not pf.exists(): L.append("%s: no predictions (%s) — not scored" % (k, pf.name)); continue
        r = score_reader(rows, read_jsonl(pf), K.load_T(v["run"]), F["thresholds"][k]); res["readers"][k] = {"parts": r, "pred_sha256": sha(pf)}
        for name in ["ALL"] + sorted(x for x in r if x != "ALL"):
            s = r[name]; L.append("%-8s %-16s records %d" % (k, name, s["records"]) + (" (%d without predictions)" % s["records without predictions"] if s["records without predictions"] else ""))
            for h, lab in (("end", "ending"), ("role", "role"), ("case", "case"), ("letter", "letter vowels"), ("word", "whole word")):
                if s.get("n:" + h): L.append("   %-14s %s" % (lab, pct(s["right:" + h], s["n:" + h])) + ("   certain (p ≥ %s on DEV): %d answers = %.1f %% of the words, %d wrong (precision %s)" % (
                    F["thresholds"][k][h]["threshold"], s.get("certain n:" + h, 0), 100.0 * s.get("certain n:" + h, 0) / s["n:" + h], s.get("certain wrong:" + h, 0),
                    pct(s.get("certain n:" + h, 0) - s.get("certain wrong:" + h, 0), s.get("certain n:" + h, 0))) if h in F["thresholds"][k] and F["thresholds"][k][h]["threshold"] is not None else ("   certain: no tier (no DEV threshold reaches 99.5 %)" if h in F["thresholds"][k] else "")))
            for h, lab in (("end", "by ending"), ("word", "by whole word")):
                if s.get("sentence n:" + h): L.append("   sentence %-13s %s" % (lab, pct(s["sentence right:" + h], s["sentence n:" + h])))
        L.append("")
    L.append("The engines against the model on these records is computed on our side, once, from the predictions in this folder (ft_intake.py --final-test).")
    (out / "final_test.json").write_text(json.dumps(res, indent=1)); (out / "final_test.txt").write_text("\n".join(L) + "\n", encoding="utf-8")
    (root / "final_test_DONE").write_text(json.dumps({"made": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "read": n_read, "single_read": n_read <= 1, "mock": mock}))
    print("\n".join(L))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["freeze", "unseal", "score"]); ap.add_argument("--root", required=True)
    ap.add_argument("--work"); ap.add_argument("--readers", default=""); ap.add_argument("--bundle"); ap.add_argument("--out"); ap.add_argument("--rows")
    ap.add_argument("--force-rerun", action="store_true"); A = ap.parse_args()
    {"freeze": cmd_freeze, "unseal": cmd_unseal, "score": cmd_score}[A.cmd](A)
