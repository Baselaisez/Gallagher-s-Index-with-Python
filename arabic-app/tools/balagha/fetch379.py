# -*- coding: utf-8 -*-
"""(v379-BAL) the balāgha books of books379.py, page files from the pinned Shamela dump, into a scratch folder (~40 MB; never into the repo).
  python3 -I tools/balagha/fetch379.py OUTDIR SIZES.json     SIZES.json = the dump's file list (path → bytes), as shamela373.py writes it"""
import json, pathlib, sys, time
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parent), str(pathlib.Path(__file__).resolve().parents[1] / "ml")]
import books379 as K, shamela373 as H
out = pathlib.Path(sys.argv[1]); by = {int(p.split("/")[1].split("__")[0]): p for p in json.load(open(sys.argv[2]))}
for b in K.BOOKS:
    d = out / str(b); d.mkdir(parents=True, exist_ok=True)
    for f in ("book_metadata.json", "toc.jsonl", "pages.jsonl"):
        if (d / f).exists(): continue
        x = H.get(H.RES + H.q(by[b].replace("pages.jsonl", f))); (d / (f + ".t")).write_bytes(x); (d / (f + ".t")).rename(d / f); time.sleep(.5)
    print(b, sum(p.stat().st_size for p in d.iterdir()), flush=True)
