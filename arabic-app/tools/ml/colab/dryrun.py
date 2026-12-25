# -*- coding: utf-8 -*-
"""(v373-ML) The three Colab notebooks run HERE, end to end, as the owner's «Run all» would run them — on a CPU, with a few steps — so
that the files he sends back are known before he sends them. Nothing is trained for real: the figures of a dry run are a toy model's.

  python3 tools/ml/colab/dryrun.py --bundle qissa_ft_bundle_v372.zip --python VENV/bin/python --base BASE_DIR --out DIR
         [--steps 3] [--dev-cap 20] [--twice]

What it does: a folder DIR/content is the notebook's working folder (Colab's /content) and DIR/drive is «Google Drive»; a stub
`google.colab` (drive.mount links the Drive folder, files.upload refuses, files.download prints) is put first on the path. Each code cell of
train_v2 → distill → export_onnx is executed in order in ONE interpreter per notebook (as a kernel would), with only these changes, each
printed: the GPU check passes on a CPU (the cell's own `if not torch.cuda.is_available()` → `if False`; export's ALLOW_CPU = True); a
`!pip` line is skipped (the venv given has the packages); the base model is the local folder BASE_DIR (no download); the training's
`--epochs N` becomes `--max-steps STEPS` and gets `--dev-cap DEV_CAP` (the evaluation that picks the kept step reads a few DEV rows); the
Drive paths point into DIR. The DEV predictions, the calibration, the agreement and the ONNX export read the WHOLE DEV, as on Colab.
--twice runs every notebook a second time, as after a cut session: each seed and student must say «already done» and the zips come
out again. At the end the three zips are copied to DIR/return/ — the mock of what the owner sends back (tools/ml/ft_intake.py reads it).
"""
import argparse, json, os, pathlib, re, shutil, signal, subprocess, sys, textwrap, time, zipfile

HERE = pathlib.Path(__file__).resolve().parent
NOTEBOOKS = ["train_v2.ipynb", "distill.ipynb", "export_onnx.ipynb", "teach_v2.ipynb", "round3.ipynb", "round4.ipynb", "final_test.ipynb"]
ZIPS = ["qissa_run_v372.zip", "qissa_students_v372.zip", "qissa_onnx_v372.zip", "qissa_final_test_v372.zip", "qissa_students_v373.zip", "qissa_silver_v373.zip", "qissa_round3_students_v374.zip", "qissa_round4_student_v377.zip", "qissa_round4_teacher_v377.zip", "qissa_round3_teacher_v374.zip", "qissa_final_test_v374.zip"]

STUB = '''
import os
class _Drive:
    def mount(self, path, **k):
        d = os.environ["DRYRUN_DRIVE"]
        if os.path.abspath(path) != os.path.abspath(d): raise RuntimeError("dry run: drive.mount(%r) — the notebook should mount the path its ROOT names" % path)
        os.makedirs(os.path.join(d, "MyDrive"), exist_ok=True); print("[dry run] Drive mounted at", d)
class _Files:
    def upload(self): raise RuntimeError("[dry run] files.upload(): the notebook asked for a file it should have found in Drive")
    def download(self, f): print("[dry run] files.download(%s) — %d bytes" % (f, os.path.getsize(f)))
drive = _Drive(); files = _Files()
'''

RUNNER = '''
import json, os, sys, traceback
os.environ.setdefault("MPLBACKEND", "Agg"); sys.path.insert(0, os.getcwd())   # a notebook kernel imports from its working folder
cells = json.load(open(sys.argv[1], encoding="utf-8")); ns = {"__name__": "__main__"}
for i, src in cells:
    print("\\n[dry run] ── cell %d ──" % i, flush=True)
    try: exec(compile(src, "<cell %d>" % i, "exec"), ns)
    except SystemExit as e:
        print("[dry run] cell %d stopped: %s" % (i, e), flush=True); sys.exit(10 + i)
    except Exception:
        traceback.print_exc(); print("[dry run] cell %d FAILED" % i, flush=True); sys.exit(10 + i)
print("\\n[dry run] every cell ran", flush=True)
'''


def cells_of(nb, A, root, drive):
    """the notebook's code cells, each with the dry run's changes applied and listed"""
    d = json.load(open(HERE / nb, encoding="utf-8")); out = []; changes = []
    for i, c in enumerate(d["cells"]):
        if c["cell_type"] != "code": continue
        src = "".join(c["source"]); s0 = src
        lines = []
        for ln in src.split("\n"):
            if ln.lstrip().startswith("!"): changes.append("cell %d: skipped %r" % (i, ln.strip())); lines.append("pass  # " + ln.strip())
            else: lines.append(ln)
        src = "\n".join(lines)
        src = src.replace("if not torch.cuda.is_available() and not ALLOW_CPU:", "if False:").replace("if not torch.cuda.is_available():", "if False:")
        src = src.replace("ALLOW_CPU = False", "ALLOW_CPU = True").replace("print('GPU:', torch.cuda.get_device_name(0), '| torch', torch.__version__)", "print('GPU: none — the dry run is on a CPU', '| torch', torch.__version__)")
        src = src.replace("'/content/drive/MyDrive/qissa_ft_v372'", repr(str(drive / "MyDrive" / "qissa_ft_v372"))).replace("drive.mount('/content/drive')", "drive.mount(%r)" % str(drive))
        src = src.replace("'/content/qissa_ft_v372'", repr(str(root / "qissa_ft_v372")))
        src = src.replace("BASE = 'CAMeL-Lab/bert-base-arabic-camelbert-ca'", "BASE = %r" % str(pathlib.Path(A.base).resolve()))
        for kv in (A.set or []):   # (v373) a setting cell's value for the dry run: NAME=VALUE
            k, v = kv.split("=", 1); src = re.sub(r"(?m)^%s = [^#\n]*" % re.escape(k), "%s = %s   " % (k, v), src)
        src = re.sub(r"'--epochs', '\d+'", "'--max-steps', '%d', '--dev-cap', '%d', '--threads', '%d'" % (A.steps, A.dev_cap, A.threads), src)
        if src != s0:
            for a, b in zip(s0.split("\n"), src.split("\n")):
                if a != b: changes.append("cell %d: %s  →  %s" % (i, a.strip()[:110], b.strip()[:110]))
        out.append((i, src))
    return out, changes


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--bundle", required=True); ap.add_argument("--python", required=True); ap.add_argument("--base", required=True)
    ap.add_argument("--out", required=True); ap.add_argument("--steps", type=int, default=3); ap.add_argument("--dev-cap", type=int, default=20)
    ap.add_argument("--threads", type=int, default=4); ap.add_argument("--twice", action="store_true"); ap.add_argument("--only", default="", help="notebook names to run (default: all)")
    ap.add_argument("--set", action="append", help="(v373) NAME=VALUE for a notebook's settings cell (teach_v2: SILVER_MINUTES, TRANSFER_ROWS, STUDENT_STEPS)")
    ap.add_argument("--teach-bundle", default="", help="(v373) a MOCK teach bundle: runs teach_v2.ipynb")
    ap.add_argument("--exam-csv", default="", help="(v374) a MADE-UP exam csv (made_up….csv: id, alan, harekeli, harekesiz): runs final_test.ipynb too; round 2 must REFUSE the second read")
    ap.add_argument("--r3-bundle", default="", help="(v374) a TINY round 3 bundle (ft_round3.py build --tiny): runs round3.ipynb")
    ap.add_argument("--r4-bundle", default="", help="(v377) a TINY round 4 bundle (ft_round4.py build --tiny): runs round4.ipynb; --cut works for it too")
    ap.add_argument("--cut", default="", help="(v374) NAME: kill round3.ipynb as soon as this run's checkpoint is in Drive, as a lost session would, then run it again")
    A = ap.parse_args()
    out = pathlib.Path(A.out).resolve(); content = out / "content"; drive = out / "drive"; stub = out / "stub" / "google" / "colab"
    for p in (content, drive / "MyDrive" / "qissa_ft_v372", stub, out / "return"): p.mkdir(parents=True, exist_ok=True)
    (out / "stub" / "google" / "__init__.py").write_text(""); (stub / "__init__.py").write_text(STUB)
    shutil.copy(A.bundle, drive / "MyDrive" / "qissa_ft_v372" / "qissa_ft_bundle_v372.zip")   # the owner puts the bundle in Drive (README, step 1)
    if A.exam_csv:
        if not os.path.basename(A.exam_csv).startswith("made_up"): sys.exit("a dry run takes a made-up csv only, named made_up….csv (never the owner's sentences)")
    if A.r3_bundle:
        with zipfile.ZipFile(A.r3_bundle) as z:
            if not json.loads(z.read("manifest.json")).get("tiny"): sys.exit("a dry run takes a TINY round 3 bundle")
        shutil.copy(A.r3_bundle, drive / "MyDrive" / "qissa_ft_v372" / "qissa_round3_v374.zip")
    if A.r4_bundle:
        with zipfile.ZipFile(A.r4_bundle) as z:
            if not json.loads(z.read("manifest.json")).get("tiny"): sys.exit("a dry run takes a TINY round 4 bundle")
        shutil.copy(A.r4_bundle, drive / "MyDrive" / "qissa_ft_v372" / "qissa_round4_v377.zip")
    if A.teach_bundle: shutil.copy(A.teach_bundle, drive / "MyDrive" / "qissa_ft_v372" / "qissa_teach_v373.zip")
    (out / "runner.py").write_text(RUNNER)
    env = dict(os.environ, PYTHONPATH=str(out / "stub"), DRYRUN_DRIVE=str(drive), MPLBACKEND="Agg", PYTHONUNBUFFERED="1")
    report = []
    for rnd in ((1, 2) if A.twice else (1,)):
        for nb in NOTEBOOKS:
            if A.only and nb not in A.only.split(","): continue
            if nb == "final_test.ipynb" and not A.exam_csv: continue
            if nb == "teach_v2.ipynb" and not A.teach_bundle: continue
            if nb == "round3.ipynb" and not A.r3_bundle: continue
            if nb == "round4.ipynb" and not A.r4_bundle: continue
            cells, changes = cells_of(nb, A, content, drive)
            if rnd == 1: print("── %s: the dry run's changes\n   " % nb + "\n   ".join(changes), flush=True)
            cf = out / ("cells_%s.json" % nb.replace(".ipynb", "")); cf.write_text(json.dumps(cells, ensure_ascii=False))
            log = out / ("%s.run%d.log" % (nb.replace(".ipynb", ""), rnd))
            print("▶ round %d · %s (log %s)" % (rnd, nb, log), flush=True)
            if nb in ("round3.ipynb", "round4.ipynb") and A.cut and rnd == 1:
                ck = drive / "MyDrive" / "qissa_ft_v372" / nb.replace(".ipynb", "") / A.cut / "ckpt.pt"
                with open(out / nb.replace(".ipynb", ".cut.log"), "w") as lf:
                    p = subprocess.Popen([A.python, str(out / "runner.py"), str(cf)], cwd=content, env=env, stdout=lf, stderr=subprocess.STDOUT, start_new_session=True)
                    while p.poll() is None and not ck.exists(): time.sleep(0.2)
                    if p.poll() is None: os.killpg(p.pid, signal.SIGKILL); p.wait(); print("   cut while %s was training (its checkpoint is in Drive)" % A.cut, flush=True)
            if nb == "final_test.ipynb": shutil.copy(A.exam_csv, content / "sinav_60.csv")
            with open(log, "w") as lf:
                p = subprocess.run([A.python, str(out / "runner.py"), str(cf)], cwd=content, env=env, stdout=lf, stderr=subprocess.STDOUT)
            tail = log.read_text(errors="replace").splitlines()[-6:]
            report.append({"round": rnd, "notebook": nb, "rc": p.returncode, "log": str(log), "tail": tail})
            print("   rc %d\n   " % p.returncode + "\n   ".join(tail), flush=True)
            if nb == "final_test.ipynb" and rnd == 2:   # the second read must be refused
                ok = p.returncode != 0 and "REDDEDİLDİ" in log.read_text(errors="replace")
                report[-1]["expected"] = "refused the second read"; print("   second read refused as it must be" if ok else "   !! the second read was NOT refused", flush=True)
                if not ok: (out / "dryrun.json").write_text(json.dumps(report, indent=1, ensure_ascii=False)); sys.exit(9)
                continue
            if p.returncode: (out / "dryrun.json").write_text(json.dumps(report, indent=1, ensure_ascii=False)); sys.exit(p.returncode)
    R = drive / "MyDrive" / "qissa_ft_v372"
    for z in ZIPS:
        if (R / z).exists():
            shutil.copy(R / z, out / "return" / z)
            with zipfile.ZipFile(R / z) as zz: report.append({"zip": z, "bytes": (R / z).stat().st_size, "members": [(i.filename, i.file_size) for i in zz.infolist()]})
        else: report.append({"zip": z, "missing": True})
    (out / "dryrun.json").write_text(json.dumps(report, indent=1, ensure_ascii=False))
    for r in report:
        if "zip" in r: print(r["zip"], "MISSING" if r.get("missing") else "%d bytes: %s" % (r["bytes"], ", ".join(m for m, _ in r["members"])))
    print("the mock of what the owner sends back:", out / "return")


if __name__ == "__main__": main()
