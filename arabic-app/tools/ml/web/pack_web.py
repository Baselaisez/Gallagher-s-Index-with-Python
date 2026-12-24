#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""(v377-ML) THE MODEL FILES OF THE HOSTED COPY → prototype/model/, each named by its content, and their list in the page.

  python3 tools/ml/web/pack_web.py table --model L.json --lists tools/ml/names374.txt
        second-<h>.bin   the second table of the vowelling prior (gzip of the JSON New374.D takes; two_tables374.data)
  VENV/python tools/ml/web/pack_web.py net --trial DIR [--ort DIST] [--was] | worker | books --file P.gz          (net needs onnx; DIR = ft_export.py --web: model.onnx, meta.json, vocab.txt)
        net-<h>.bin      the student with the heads the page reads (HEADS: the vowels and, since v491, the word's office): gzip of «Q377», the length of a JSON header, the header, vocab.txt, the ONNX file
        --was            the net and the worker of the release before are named under «was» in the page's line: a device that has them goes on with them until its owner takes the new ones
                         (they are not kept here; the server keeps its older files). Without --ort the run-time stays as it is.
        rt-<h>.bin       onnxruntime-web's WebAssembly (MIT), gzip      ort-<h>.js   its module, as published      worker-<h>.js   ft_web.js + harekele_worker.js
  python3 tools/ml/web/pack_web.py books --file P.gz                     books-<h>.bin   the books' count (tools/ml/books377.py pack)
  python3 tools/ml/web/pack_web.py --check
        the page's line MODEL377 names exactly the files that are there, with their sizes, and every name is its content's
The files are fetched by the page alone (never by an install, never on data-saver) and kept in the cache «qissa-model». gzip inside, so no host packs
them again; a browser without DecompressionStream does as today."""
import argparse, gzip, hashlib, json, pathlib, re, struct, sys
WEB = pathlib.Path(__file__).resolve().parent; APP = WEB.parents[2]; OUT = APP / "prototype/model"; PAGE = APP / "prototype/reader.html"
LINE = re.compile(r"^const MODEL377 = (\{.*\});", re.M)
NAME = re.compile(r"(second|net|rt|ort|worker|books)-([0-9a-f]{10})\.(bin|js)")
gz = lambda b: gzip.compress(b, 9, mtime=0)
HEADS = ("diac", "role")


def put(files, stem, ext, b):
    OUT.mkdir(exist_ok=True)
    for f in OUT.glob(stem + "-*"): f.unlink()
    n = "%s-%s.%s" % (stem, hashlib.sha256(b).hexdigest()[:10], ext); (OUT / n).write_bytes(b); files[stem] = ["model/" + n, len(b)]; print("%-28s %9d bytes" % (n, len(b))); return n


def page_line(files=None):
    s = PAGE.read_text(encoding="utf-8"); m = LINE.search(s)
    if not m: sys.exit("!! reader.html has no line «const MODEL377 = {…};»")
    if files is None: return json.loads(m.group(1))
    PAGE.write_text(s[:m.start(1)] + json.dumps(files, separators=(",", ":")) + s[m.end(1):], encoding="utf-8")


def worker(files):
    """the worker is its two sources and the name of the run-time beside it: made again whenever one of the sources changes"""
    o = files["ort"][0].split("/")[1]; put(files, "worker", "js", ('import * as ort from "./%s";\n' % o + (WEB / "ft_web.js").read_text(encoding="utf-8") + "const FtWeb = self.FtWeb;\n" + (WEB / "harekele_worker.js").read_text(encoding="utf-8")).encode())


def net(A, files):
    import onnx, onnx.utils
    T = pathlib.Path(A.trial); meta = json.loads((T / "meta.json").read_text(encoding="utf-8")); tmp = pathlib.Path(A.trial) / "model.heads.onnx"; heads = list(HEADS)
    m = onnx.load(str(T / "model.onnx")); onnx.utils.extract_model(str(T / "model.onnx"), str(tmp), [i.name for i in m.graph.input], heads, check_model=False)
    q = onnx.load(str(tmp)); q.doc_string = ""; q.metadata_props.clear()
    for nd in q.graph.node: nd.doc_string = ""; nd.metadata_props.clear() if hasattr(nd, "metadata_props") else None
    del q.graph.value_info[:]; x = q.SerializeToString(); tmp.unlink(); v = (T / "vocab.txt").read_bytes()
    keep = {k: meta[k] for k in ("chars", "maxc", "maxp", "max_len", "cls", "sep", "pad", "unk", "variant")}
    keep.update(tasks=heads, labels={k: meta["labels"][k] for k in heads}, calibration_T={k: meta["calibration_T"][k] for k in heads})
    if A.was: files["was"] = {k: files[k] for k in ("net", "worker")}
    h = json.dumps({"meta": keep, "vocab": len(v), "onnx": len(x)}, ensure_ascii=False, separators=(",", ":")).encode()
    print("onnx %d → %d bytes with the heads %s" % ((T / "model.onnx").stat().st_size, len(x), ", ".join(heads))); put(files, "net", "bin", gz(b"Q377" + struct.pack("<I", len(h)) + h + v + x))
    if A.ort: D = pathlib.Path(A.ort); put(files, "rt", "bin", gz((D / "ort-wasm-simd-threaded.wasm").read_bytes())); put(files, "ort", "js", re.sub(rb"\n//# sourceMappingURL=.*\s*$", b"\n", (D / "ort.wasm.bundle.min.mjs").read_bytes()))
    worker(files)


def check():
    F = page_line(); was = F.pop("was", {}); bad = []; have = {"model/" + f.name for f in OUT.iterdir()} if OUT.exists() else set()
    for k, (n, size) in F.items():
        f = APP / "prototype" / n; m = NAME.fullmatch(f.name)
        if not f.exists() or not m or m.group(1) != k: bad.append(n + ": not there, or not such a name"); continue
        b = f.read_bytes()
        if len(b) != size or hashlib.sha256(b).hexdigest()[:10] != m.group(2): bad.append(n + ": not the content its name says")
        if k == "worker":
            t = b.decode(); parts = [(WEB / "ft_web.js").read_text(encoding="utf-8"), (WEB / "harekele_worker.js").read_text(encoding="utf-8"), F["ort"][0].split("/")[1]]
            if not all(p in t for p in parts): bad.append(n + ": older than its sources (run net again)")
    for k, (n, size) in was.items():
        m = NAME.fullmatch(n[6:])
        if k not in ("net", "worker") or not m or m.group(1) != k or n == F[k][0]: bad.append(n + ": «was» names the files of the release before, under other names")
    bad += ["%s: named by nothing" % n for n in sorted(have - {n for n, _ in F.values()})]
    print("\n".join(bad) if bad else "model files: %d, %d bytes, as the page names them" % (len(F), sum(s for _, s in F.values()))); return 1 if bad else 0


if __name__ == "__main__":
    if "--check" in sys.argv: sys.exit(check())
    p = argparse.ArgumentParser(); sub = p.add_subparsers(dest="cmd", required=True); a = sub.add_parser("table"); a.add_argument("--model", required=True); a.add_argument("--lists", required=True)
    a = sub.add_parser("net"); a.add_argument("--trial", required=True); a.add_argument("--ort"); a.add_argument("--was", action="store_true"); sub.add_parser("worker"); a = sub.add_parser("books"); a.add_argument("--file", required=True); A = p.parse_args(); files = page_line()
    if A.cmd == "table":
        sys.path.insert(0, str(WEB.parent)); import two_tables374 as TT; N, F = (x.split('"')[1] for x in TT.rd(A.lists).split("; ")); put(files, "second", "bin", gz(json.dumps(dict(TT.data(A.model), names=N, fixed=F), ensure_ascii=False, separators=(",", ":")).encode()))
    elif A.cmd == "worker": worker(files)
    elif A.cmd == "books": put(files, "books", "bin", pathlib.Path(A.file).read_bytes())
    else: net(A, files)
    page_line(files)
