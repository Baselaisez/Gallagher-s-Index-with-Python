#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""(v377-ML) the words the page shows against tools/ml/sinav.py's combination, word for word:  harekele_equal.py OUT.jsonl  (harekele_test.js --lines)
The letters' probabilities the worker gave go through ft_calib.calibrate_row, sinav.listed (the page's own readings of an open word) and sinav.hybrid H2;
the answer must be the words chosen. A word the page gives no tier (the muṣḥaf's own spelling, restored letter by letter) stays the page's; sinav has no
such case, so these are counted by themselves. Rows without «page» (worker_run.js --raw) are held to listed() alone."""
import gzip, json, pathlib, struct, sys
ML = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ML)); import ft_calib as K, sinav as X
F = json.loads(next(l for l in (ML.parents[1] / "prototype/reader.html").read_text(encoding="utf-8").splitlines() if l.startswith("const MODEL377 = "))[17:].rstrip(";"))
b = gzip.decompress((ML.parents[1] / "prototype" / F["net"][0]).read_bytes()[:]); T = json.loads(b[8:8 + struct.unpack("<I", b[4:8])[0]])["meta"]["calibration_T"]
n = bad = none = model = forms = chose = 0
for l in pathlib.Path(sys.argv[1]).read_text(encoding="utf-8").splitlines():
    r = json.loads(l); d = K.calibrate_row({"diac": r["diac"]}, T)["diac"]; A = X.listed(r["bare"], d, r["offers"], counts=r.get("counts")); free = X.listed(r["bare"], d, [None] * len(d)); forms += sum(a != m for a, m in zip(A, r["model"])); chose += sum(a != f for a, f in zip(A, free))
    if "page" not in r: n += len(A); model += sum(o is not None for o in r["offers"]); continue
    H = X.hybrid({r["id"]: [tuple(x) for x in r["page"]]}, {r["id"]: [(f, False) for f in A]}, "H2")[r["id"]]
    for (o, t), (h, _), s in zip(r["page"], H, r["shown"]):
        n += 1; model += t == "open"
        if not t: none += 1; bad += s != o; continue
        bad += s != h
print("words %d, of them the model's %d (%d changed by the page's list), without a tier %d; forms that differ %d, shown words that differ %d" % (n, model, chose, none, forms, bad)); sys.exit(1 if bad or forms or not n else 0)
