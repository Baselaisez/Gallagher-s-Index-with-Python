# -*- coding: utf-8 -*-
"""(v373-ML) The owner's three Colab files IN: unpack, check, lay out, then the model against the engines on DEV — one command.

  python3 -I tools/ml/ft_intake.py --work WORK --zips DIR_WITH_THE_THREE_ZIPS --out OUT
          (or --run-zip F --students-zip F --onnx-zip F)

WORK is the folder the bundle was built from (`ft_data.py build`): its dev.jsonl and hosts.json, plus engine_dev.jsonl — the engines'
candidates for the DEV rows on the page of the commit compared with (`ft_eval.py records` + `node tools/ml/ft_engine.js --run`).
What it does, in order (it stops at the first failure and says why):
  1 · unpacks qissa_run_v372.zip, qissa_students_v372.zip, qissa_onnx_v372.zip into OUT/{run,students,onnx} — a member whose path leaves
      its folder is refused; the members the notebooks write are checked (a missing one is named);
  2 · THE TEST WALL: no member is a test file, no prediction row is outside WORK/dev.jsonl's ids, no row says split «test» — a file that
      breaks it is refused, not read further;
  3 · the readers: the teacher (OUT/run/run_v372), the students s4 / s6 (OUT/students/sN), and each student's 8-bit file (its
      pred_dev.int8pc.jsonl from the ONNX zip, put beside the student's own calibration);
  4 · `ft_eval.py dev` on each: the teacher and the students choose their own τ / θ on DEV (frozen.json in their folder); an 8-bit file
      is scored with its student's frozen choices (--use-frozen); every reader's report is OUT/<reader>/eval_dev*.txt;
  5 · prints ONE comparison — per reader, DEV source and head: the engine first, the model alone, the pre-registered R4 ranking, the
      support-only rule (the engine's first stays first; the model offers), the ceiling — and the seeds, the agreement with the
      teacher, the files' sizes and speed. The support-only audit must be 0 for every reader (a certain word never touched, no
      reading outside the engine's offers).
The TEST records are NOT read here: their one read is `ft_eval.py test --final`, after this, on the reader the owner chooses.
"""
import argparse, json, pathlib, subprocess, sys, zipfile

ML = pathlib.Path(__file__).resolve().parent
EXPECT = {
    "qissa_run_v372.zip": ["run_v372/model.pt", "run_v372/args.json", "run_v372/log.jsonl", "run_v372/calib.json", "run_v372/pred_dev.jsonl", "seeds/seeds.json", "seeds/seeds.txt"],
    "qissa_students_v372.zip": ["%s/%s" % (s, f) for s in ("s4", "s6") for f in ("model.pt", "args.json", "log.jsonl", "agree_dev.json", "calib.json", "pred_dev.jsonl")],
    "qissa_onnx_v372.zip": ["%s/%s" % (s, f) for s in ("s4", "s6") for f in ("export.json", "pred_dev.int8pc.jsonl")] + ["web_%s/%s" % (s, f) for s in ("s4", "s6") for f in ("model.onnx", "vocab.txt", "meta.json", "vectors.json")],
}
FOLDER = {"qissa_run_v372.zip": "run", "qissa_students_v372.zip": "students", "qissa_onnx_v372.zip": "onnx"}


def die(msg): print("!! " + msg); sys.exit(2)


def unpack(zf, dest):
    dest.mkdir(parents=True, exist_ok=True); names = []
    with zipfile.ZipFile(zf) as z:
        for i in z.infolist():
            p = (dest / i.filename).resolve()
            if not str(p).startswith(str(dest.resolve()) + "/") and p != dest.resolve(): die("%s: the member %r leaves its folder — refused" % (zf.name, i.filename))
            names.append(i.filename)
        z.extractall(dest)
    return names


def read_jsonl(p):
    with open(p, encoding="utf-8") as f: return [json.loads(l) for l in f if l.strip()]


def wall(out, dev_ids):
    """no test file, no row outside DEV, no row marked test — in every unpacked file"""
    n = 0
    for p in sorted(out.rglob("*")):
        if not p.is_file(): continue
        rel = str(p.relative_to(out))
        if "test" in p.name.lower() and p.suffix in (".jsonl", ".json"): die("THE TEST WALL: a test file came back: %s" % rel)
        if p.suffix == ".jsonl" and p.name.startswith("pred_"):
            for r in read_jsonl(p):
                n += 1
                if r.get("split") == "test" or r.get("source") == "owner-test": die("THE TEST WALL: a TEST row in %s" % rel)
                if r.get("id") not in dev_ids: die("THE TEST WALL: %s holds a row that is not a DEV row (not read further)" % rel)
    return n


def coverage(pf, dev_ids):
    ids = {r["id"] for r in read_jsonl(pf)}; return len(ids & dev_ids), len(dev_ids)


def evaluate(work, run, out, pred_name=None):
    cmd = [sys.executable, "-I", str(ML / "ft_eval.py"), "dev", "--work", str(work), "--run", str(run), "--out", str(out)]
    if pred_name: cmd += ["--pred-name", pred_name, "--use-frozen"]
    p = subprocess.run(cmd, capture_output=True, text=True)
    (out / ("ft_eval%s.log" % ("." + pred_name if pred_name else ""))).write_text(p.stdout + p.stderr, encoding="utf-8")
    if p.returncode: print(p.stdout[-3000:] + p.stderr[-3000:]); die("ft_eval.py dev failed on %s%s (rc %d)" % (run, " · " + pred_name if pred_name else "", p.returncode))
    tag = "" if not pred_name else "." + pred_name.replace("pred_dev.", "").replace(".jsonl", "")
    return json.loads((out / ("eval_dev%s.json" % tag)).read_text(encoding="utf-8")), p.stdout


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--work", required=True); ap.add_argument("--out", required=True); ap.add_argument("--zips")
    for k in ("run", "students", "onnx"): ap.add_argument("--%s-zip" % k)
    ap.add_argument("--final-test", help="(v373) qissa_final_test_v372.zip from final_test.ipynb: after the DEV step, THE ONE read of the engines against the model on TEST")
    ap.add_argument("--tag", default="v372", help="(v374) the round in the zips' names; v373 = teach_v2.ipynb's students (no run zip: the teacher is v372's)")
    A = ap.parse_args(); work = pathlib.Path(A.work); out = pathlib.Path(A.out); out.mkdir(parents=True, exist_ok=True)
    if A.tag != "v372":   # the same members under the round's own name
        for d in (EXPECT, FOLDER):
            for k in list(d): d[k.replace("v372", A.tag)] = d.pop(k)
    RZ, SZ, OZ = ("qissa_%s_%s.zip" % (k, A.tag) for k in ("run", "students", "onnx"))
    if A.final_test: return final_test(A, work, out)
    for f in ("dev.jsonl", "hosts.json", "engine_dev.jsonl"):
        if not (work / f).exists(): die("WORK/%s is missing (%s)" % (f, "the engines' DEV dump: ft_eval.py records + node tools/ml/ft_engine.js --run" if f.startswith("engine") else "ft_data.py build"))
    if (work / "test.jsonl").exists(): print("note: WORK holds test.jsonl — not read here (its one read is ft_eval.py test --final)")
    dev_ids = {r["id"] for r in read_jsonl(work / "dev.jsonl")}
    zips = {}
    for z, k in ((RZ, "run"), (SZ, "students"), (OZ, "onnx")):
        p = getattr(A, k + "_zip") or (pathlib.Path(A.zips) / z if A.zips else None)
        if p and pathlib.Path(p).exists(): zips[z] = pathlib.Path(p)
    if RZ not in zips and not (A.tag != "v372" and SZ in zips): die("%s not found (--zips DIR or --run-zip F)" % RZ)
    L = ["v373-ML — the owner's Colab files against the engines on DEV", "work: %s · out: %s" % (work, out), ""]
    for z, p in zips.items():
        names = unpack(p, out / FOLDER[z]); miss = [m for m in EXPECT[z] if m not in names]
        if miss: die("%s lacks %s" % (z, ", ".join(miss)))
        L.append("unpacked %-26s %9.1f MB · %d members · every expected member present" % (z, p.stat().st_size / 1e6, len(names)))
    n = wall(out, dev_ids); L.append("TEST wall: %d prediction rows read, every one a DEV row; no test file, no TEST row" % n)
    readers = [("teacher", out / "run" / "run_v372", None)] if RZ in zips else []
    if SZ in zips:
        for s in ("s4", "s6"):
            readers.append((s, out / "students" / s, None))
            src = out / "onnx" / s / "pred_dev.int8pc.jsonl"
            if src.exists():
                (out / "students" / s / "pred_dev.int8pc.jsonl").write_bytes(src.read_bytes()); readers.append((s + " int8pc", out / "students" / s, "pred_dev.int8pc.jsonl"))
    res = {}; bad = 0
    for name, run, pn in readers:
        c = coverage(run / (pn or "pred_dev.jsonl"), dev_ids)
        r, _ = evaluate(work, run, run if not pn else run, pn); res[name] = r
        bad += sum(v.get("sup audit certain touched", 0) + v.get("sup audit outside the engine's offers", 0) for v in r["parts"].values())
        L.append("%-12s DEV rows predicted %d / %d · τ %s · θ %.2f · τ_role %s · τ_word %s · calibration %s" % (name, c[0], c[1], json.dumps(r["tau"]), r["theta"], r["tau_role"], json.dumps(r["tau_word"]), "yes" if r.get("calibration") else "none"))
    P = lambda a, b: ("%6.2f" % (100.0 * a / b)) if b else "     —"
    L += ["", "── THE MODEL AGAINST THE ENGINES ON DEV (per cent; engine = the engine's first choice; R4 = the pre-registered ranking; +offer = the",
          "   support-only rule: the engine's first stays first, right first or right model offer; ceil. = right among what the engine offers)",
          "   %-12s %-16s %-6s %7s  %6s %6s %6s %6s %6s" % ("reader", "source", "head", "n", "engine", "model", "R4", "+offer", "ceil.")]
    for name, r in res.items():
        for src, s in sorted(r["parts"].items()):
            if src.startswith("dev-side ·"): continue
            rows = [("ending", s.get("n", 0), "eng", "model alone", "rank", "sup end first or offer", "offered", "n"),
                    ("word", s.get("word diac n", 0), "word diac eng", "word diac alone", "word diac rank", "sup word first or offer", "word offered", "word n"),
                    ("role", s.get("role n", 0), "role eng", "role model alone", "role overrule", "sup role first or offer", "role offered", "role n"),
                    ("case", s.get("case n", 0), "case eng", "case model alone", None, None, None, None)]
            for head, n, e, m, rk, sp, ce, cn in rows:
                if n: L.append("   %-12s %-16s %-6s %7d  %s %s %s %s %s" % (name, src, head, n, P(s.get(e, 0), n), P(s.get(m, 0), n), P(s.get(rk, 0), n) if rk else "     —", P(s.get(sp, 0), n) if sp else "     —", P(s.get(ce, 0), s.get(cn, 0)) if ce else "     —"))
    L.append("   support-only audit, every reader and source: %d (must be 0)" % bad)
    sd = out / "run" / "seeds" / "seeds.txt"
    if sd.exists(): L += ["", "── the seeds (the trainer's own DEV figures of the model alone)"] + ["   " + x for x in sd.read_text(encoding="utf-8").splitlines() if x.strip()][:40]
    for s in ("s4", "s6"):
        ag = out / "students" / s / "agree_dev.json"
        if ag.exists(): L.append("%s agreement with the teacher on DEV: %s" % (s, json.dumps(json.loads(ag.read_text()).get("agreement"))))
        ex = out / "onnx" / s / "export.json"
        if ex.exists():
            E = json.loads(ex.read_text())
            for v, d in (E.get("variants") or {}).items():
                L.append("%s %-8s %s" % (s, v, json.dumps({k: d.get(k) for k in ("mb", "mb_gzip", "ms_median", "ms_p90", "same_top_as_torch", "same_top") if k in d})))
    (out / "intake.txt").write_text("\n".join(L) + "\n", encoding="utf-8"); (out / "intake.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
    print("\n".join(L))
    if bad: die("the support-only audit failed (%d)" % bad)
    print("\nNext (only when the owner has chosen the reader): the ONE read of the TEST records — `ft_eval.py records` + ft_engine.js for the TEST rows, `ft_train.py predict --final-test`, `ft_eval.py test --final`.")


def final_test(A, work, out):
    """the engines against the model on the owner's TEST records — ONCE, with each reader's choices frozen on DEV (RUN/frozen.json from the
    DEV step above); ft_eval.py test counts its own reads (RUN/test_reads.log). Needs WORK/test.jsonl and WORK/engine_test.jsonl (the
    engines' TEST dump: ft_eval.py records + ft_engine.js — by machine). Prints sums only."""
    for f in ("test.jsonl", "engine_test.jsonl"):
        if not (work / f).exists(): die("WORK/%s is missing (the engines' TEST dump is made by machine: ft_eval.py records + node tools/ml/ft_engine.js --run)" % f)
    ft = out / "final_test"; unpack(pathlib.Path(A.final_test), ft)
    D = json.loads((ft / "final_test_DONE").read_text()) if (ft / "final_test_DONE").exists() else {}
    if D.get("mock"): die("a MOCK final test (train rows renamed) — not read against the owner's TEST")
    print("the notebook's own read: %s" % ("single" if D.get("single_read") else "NOT a single read (FORCE_RERUN) — say so beside every figure"))
    readers = {"teacher": out / "run" / "run_v372", "s4": out / "students" / "s4", "s6": out / "students" / "s6"}; L = []
    for k, run in readers.items():
        pf = ft / "final_test" / ("pred_test_%s.jsonl" % k)
        if not pf.exists() or not (run / "frozen.json").exists(): continue
        (run / "pred_test.jsonl").write_bytes(pf.read_bytes())
        p = subprocess.run([sys.executable, "-I", str(ML / "ft_eval.py"), "test", "--work", str(work), "--run", str(run), "--final"], capture_output=True, text=True)
        L.append("── %s\n%s" % (k, p.stdout.strip())); (out / ("final_test_%s.txt" % k)).write_text(p.stdout, encoding="utf-8")
        if p.returncode: die("ft_eval.py test failed on %s: %s" % (k, p.stderr[-2000:]))
    print("\n".join(L))


if __name__ == "__main__": main()
