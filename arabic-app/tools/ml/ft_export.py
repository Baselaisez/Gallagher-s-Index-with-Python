# -*- coding: utf-8 -*-
"""ft_export.py — (v371-M; v372-FT) what it would take to SHIP the fine-tuned model (the 12-layer teacher or a distilled student): export
to ONNX, make it smaller, and measure each file — its size, the time of one sentence on ONE CPU thread (onnxruntime), how often its top
class differs from PyTorch's (each head; diac per letter), and its ending accuracy. A measurement tool: nothing here is wired into the
app, and no weight file belongs in the repository.

  python tools/ml/ft_export.py --work WORK --base BASE --run RUN [--n 300] [--threads 1] [--variants LIST] [--pred-dev LIST] [--keep LIST]
                               [--web DIR --web-variant int8pc --web-n 200]
        → RUN/onnx/export.json (+ the .onnx files of --keep; the others are deleted after they are measured)
        → (--web) DIR/model.onnx, vocab.txt, meta.json, vectors.json: what tools/ml/web/index.html loads and compares with

  the variants (--variants, default: all but «static»):
    float32      the exported graph as it is — the reference (must give PyTorch's own classes)
    fp16w        the weights STORED in half precision, cast back to float32 when the file is loaded: half the file, float32 arithmetic
    int8         dynamic quantisation to 8 bits of the MatMul weights and the Gather tables, one scale per tensor (the naive one)
    int8pc       the same with one scale per output channel
    int8head     int8, but the heads and the last encoder layer keep their float weights;  int8pchead: the same with int8pc
    int8_rr / int8pc_rr / int8head_rr / int8pchead_rr
                 (v380) the same four with reduce_range: the weights in 7 bits, onnxruntime's remedy for an x86 CPU WITHOUT VNNI, whose 8-bit
                 kernel adds two products in 16 bits and may saturate — try explicitly. Judge a file by «same_top_as_torch_pct» on such a CPU
                 (the owner's Colab) AND on ours; export.json's «cpu» says which kind measured it. 7 bits may cost a little accuracy
    w4 / w8      (v372) WEIGHT-ONLY quantisation (MatMulNBits, 4 / 8 bits in blocks of 32; the word-piece table too at 4 bits): float32
                 arithmetic, so no activation is rounded — try explicitly
    static       static quantisation (QDQ, per channel, activations calibrated on 64 TRAIN sentences) — slow to make; try it explicitly
  (v372: the quantised ops are MatMul and Gather — what v371's graphs held; the diac head's small Conv stays float, so the same file
  runs in onnxruntime-web.)
  --pred-dev int8pc,fp16w    also read the WHOLE DEV with those variants → RUN/pred_dev.<variant>.jsonl in the format of
                `ft_train.py predict`: `ft_eval.py dev --pred-name pred_dev.<variant>.jsonl --use-frozen` scores it (DEV only).

THE GRAPH: inputs input_ids, attention_mask (a window of sub-tokens), first, last (the sub-token index of each word's first and last
piece) and, with the diac head, chars (letter ids, words × letters) and ctok (the sub-token index of each letter's piece) → one output
per head: end (words × 8), role (× 26), case (× 9), diac (words × letters × 18) — logits. The tokenizer (vocab.txt) is needed beside it.
THE WEB VECTORS (v372 R6): the first --web-n DEV rows of 4–40 words in sha1(id) order; for each, the windows' inputs and the classes and
probabilities Python onnxruntime gives with the SAME file — tools/ml/web/index.html must reproduce both.
Needs: torch, transformers, onnx, onnxruntime.
"""
import argparse, gzip, hashlib, json, os, pathlib, platform, shutil, statistics, sys, time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ft_train as F

ALL = ["float32", "fp16w", "int8", "int8pc", "int8head", "int8pchead"]
QOPS = ["MatMul", "Gather"]
INT8 = [v + r for r in ("", "_rr") for v in ("int8", "int8pc", "int8head", "int8pchead")]


def cpu_kind(info=None):
    """the CPU an 8-bit file was measured on: its name and the flags that decide which integer kernel runs (no VNNI: 16-bit sums, may saturate)"""
    if info is None:
        try: info = pathlib.Path("/proc/cpuinfo").read_text(encoding="utf-8", errors="replace")
        except OSError: info = ""
    get = lambda k: next((l.split(":", 1)[1].strip() for l in info.splitlines() if l.split(":", 1)[0].strip() == k and ":" in l), "")
    fl = sorted(x for x in get("flags").split() if x == "avx2" or x.startswith("avx512") or "vnni" in x or x == "amx_int8")
    return {"name": get("model name") or platform.processor() or platform.machine(), "flags": fl, "vnni": any("vnni" in x for x in fl)}


def fp16_weights(src, dst, onnx, np):
    """every large float32 initializer stored as float16 behind a Cast back to float32 (onnxruntime folds the cast when it loads the file)"""
    from onnx import numpy_helper, helper, TensorProto
    m = onnx.load(src); g = m.graph; new = []; casts = []
    for init in g.initializer:
        if init.data_type == TensorProto.FLOAT and int(np.prod(init.dims or [1])) >= 4096:
            a = numpy_helper.to_array(init).astype(np.float16); h = numpy_helper.from_array(a, init.name + "__f16"); new.append(h)
            casts.append(helper.make_node("Cast", [h.name], [init.name], to=TensorProto.FLOAT, name="cast_" + init.name))
        else: new.append(init)
    del g.initializer[:]; g.initializer.extend(new)
    nodes = list(g.node); del g.node[:]; g.node.extend(casts + nodes); onnx.save(m, dst)


def run_max_len(m):
    """the window the run was trained with (ft_train / ft_distill store it; a run older than that had 128). The page cuts by meta.json's value: it must be this one"""
    return int(m.get("max_len") or 128)


def feeds(s, pad, torch, tasks):
    ids, att, first, last, chars, ctok, _ = F.collate([s], pad, torch, tasks)
    d = {"input_ids": ids.numpy(), "attention_mask": att.numpy(), "first": first.numpy(), "last": last.numpy()}
    if "diac" in tasks: d["chars"] = chars.numpy(); d["ctok"] = ctok.numpy()
    return d


def softmax(x, np):
    e = np.exp(x - x.max(-1, keepdims=True)); return e / e.sum(-1, keepdims=True)


def ort_rows(sess, S, rows, pad, torch, tasks, np):
    """the whole rows through an onnxruntime session, each word from the window that owns it → {head: per row per word: probabilities}"""
    P = {h: [[None] * len(r["words"]) for r in rows] for h in tasks}
    for s in S:
        o = dict(zip(tasks, sess.run(tasks, feeds(s, pad, torch, tasks)))); a = s["span"][0]
        for j, t in enumerate(s["take"]):
            if not t: continue
            for h in tasks:
                v = softmax(o[h][0][j].astype(np.float64), np)
                P[h][s["ri"]][a + j] = [[float(x) for x in q] for q in v[:len(s["chars"][j])]] if h == "diac" else [float(x) for x in v]
    return P


def top(P):
    """{head: per row per word: the top class (diac: a list per letter)}"""
    return {h: [[(([F.argmax(q) for q in p]) if h == "diac" else F.argmax(p)) if p is not None else None for p in row] for row in v] for h, v in P.items()}


def same_rate(A_, B_):
    """{head: % of units (words; diac letters) whose top class is the same}"""
    out = {}
    for h in A_:
        n = k = 0
        for ra, rb in zip(A_[h], B_[h]):
            for a, b in zip(ra, rb):
                if a is None or b is None: continue
                if h == "diac":
                    for x, y in zip(a, b): n += 1; k += x == y
                else: n += 1; k += a == b
        out[h] = round(100.0 * k / max(1, n), 3)
    return out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--work", required=True); ap.add_argument("--base", required=True); ap.add_argument("--run", required=True)
    ap.add_argument("--rows"); ap.add_argument("--n", type=int, default=300); ap.add_argument("--threads", type=int, default=1)
    ap.add_argument("--variants", default=",".join(ALL), help="comma list; default %s; also: %s, w4, w8, static" % (",".join(ALL), ", ".join(v for v in INT8 if v.endswith("_rr")))); ap.add_argument("--pred-dev", default=""); ap.add_argument("--keep", default="")
    ap.add_argument("--web", default="", help="write the web trial's files to this folder"); ap.add_argument("--web-variant", default="int8pc"); ap.add_argument("--web-n", type=int, default=200)
    A = ap.parse_args()
    import numpy as np, onnx, torch, onnxruntime as ort
    from transformers import BertTokenizer
    from onnxruntime.quantization import quantize_dynamic, quantize_static, QuantType, QuantFormat, CalibrationDataReader
    A.base = F.ensure_base(A.base)
    torch.set_num_threads(A.threads); dev = torch.device("cpu"); variants = [v for v in A.variants.split(",") if v]
    keep = set(A.keep.split(",")) | set(A.pred_dev.split(",")) | ({A.web_variant} if A.web else set())
    if A.web and A.web_variant not in variants: variants.append(A.web_variant)
    model, m = F.load_run(A.run, A.base, torch, dev); model.eval(); tasks = model.tasks; withc = "diac" in tasks
    tok = BertTokenizer.from_pretrained(A.base, do_lower_case=False); P = F.Pieces(tok, run_max_len(m)); pad = tok.pad_token_id

    class Wrap(torch.nn.Module):
        def __init__(s, t): super().__init__(); s.t = t
        def forward(s, input_ids, attention_mask, first, last, chars=None, ctok=None):
            return s.t(input_ids, attention_mask, first, last, chars, ctok)
    allrows = F.read_rows(A.rows or os.path.join(A.work, "dev.jsonl"))
    assert not any(r.get("split") == "test" for r in allrows), "export is measured on DEV"
    rows = [r for r in allrows if 4 <= len(r["words"]) <= 40]; rows = rows[::max(1, len(rows) // A.n)][:A.n]
    S = F.make_samples(rows, P, tasks, train=False)
    ex0 = feeds(S[0], pad, torch, tasks); ex = tuple(torch.from_numpy(ex0[k]) for k in ex0)
    out = pathlib.Path(A.run) / "onnx"; out.mkdir(parents=True, exist_ok=True); f32 = str(out / "model.float32.onnx")
    inames = list(ex0); dyn = {"input_ids": {0: "b", 1: "t"}, "attention_mask": {0: "b", 1: "t"}, "first": {0: "b", 1: "w"}, "last": {0: "b", 1: "w"}}
    if withc: dyn.update({"chars": {0: "b", 1: "w", 2: "c"}, "ctok": {0: "b", 1: "w", 2: "c"}})
    odyn = {h: ({0: "b", 1: "w", 2: "c"} if h == "diac" else {0: "b", 1: "w"}) for h in tasks}
    wrap = Wrap(model).eval()   # the wrapper too: the exporter puts back the mode it found
    try: torch.onnx.export(wrap, ex, f32, input_names=inames, output_names=tasks, dynamic_axes=dict(dyn, **odyn), opset_version=17, dynamo=False); how = "torch.onnx.export (TorchScript exporter), opset 17"
    except Exception as e1:
        from torch.export import Dim
        b, t, w, c = Dim("b", min=1, max=64), Dim("t", min=3, max=512), Dim("w", min=1, max=256), Dim("c", min=1, max=F.MAXC)
        shapes = [{0: b, 1: t}, {0: b, 1: t}, {0: b, 1: w}, {0: b, 1: w}] + ([{0: b, 1: w, 2: c}, {0: b, 1: w, 2: c}] if withc else [])
        torch.onnx.export(wrap, ex, f32, input_names=inames, output_names=tasks, dynamo=True, dynamic_shapes=tuple(shapes), external_data=False); how = "torch.onnx.export (dynamo) after: " + str(e1)[:120]
    model.eval()
    g = onnx.load(f32, load_external_data=False).graph; nlayer = model.bert.config.num_hidden_layers
    tail = {i.name for i in g.initializer if (".layer.%d." % (nlayer - 1)) in i.name}
    cut = next((k for k, nd in enumerate(g.node) if any(i in tail for i in nd.input)), None)
    MM = ("MatMul", "Gemm"); start = None if cut is None else max([k for k, nd in enumerate(g.node) if nd.op_type in MM and k < cut] or [cut])
    keep_float = [nd.name for k, nd in enumerate(g.node) if start is not None and k >= start and nd.op_type in MM]

    def make(v, f):
        if v == "fp16w": fp16_weights(f32, f, onnx, np)
        elif v in INT8:
            quantize_dynamic(f32, f, weight_type=QuantType.QInt8, per_channel="pc" in v, reduce_range=v.endswith("_rr"), op_types_to_quantize=QOPS, nodes_to_exclude=keep_float if "head" in v else None, extra_options={"MatMulConstBOnly": True})
        elif v in ("w4", "w8"):   # (v372) WEIGHT-ONLY quantisation (MatMulNBits, blocks of 32, symmetric): the activations stay float32
            from onnxruntime.quantization.matmul_nbits_quantizer import MatMulNBitsQuantizer
            q = MatMulNBitsQuantizer(onnx.load(f32), bits=int(v[1]), block_size=32, is_symmetric=True, op_types_to_quantize=("MatMul", "Gather"), quant_axes=(("MatMul", 0), ("Gather", 1)))
            q.process(); q.model.save_model_to_file(f, use_external_data_format=False)
        elif v == "static":
            tr = F.read_rows(os.path.join(A.work, "train.jsonl"), {"shelf", "owner"}); tr = [r for r in tr if 6 <= len(r["words"]) <= 30]; tr = tr[::max(1, len(tr) // 64)][:64]; ST = F.make_samples(tr, P, tasks, train=False)
            class Reader(CalibrationDataReader):
                def __init__(s): s.it = iter(ST)
                def get_next(s):
                    x = next(s.it, None); return None if x is None else feeds(x, pad, torch, tasks)
            quantize_static(f32, f, Reader(), quant_format=QuantFormat.QDQ, per_channel=True, weight_type=QuantType.QInt8, activation_type=QuantType.QUInt8, op_types_to_quantize=["MatMul", "Gemm"], extra_options={"MatMulConstBOnly": True})
        else: raise ValueError("unknown variant " + v)

    so = ort.SessionOptions(); so.intra_op_num_threads = A.threads; so.inter_op_num_threads = 1
    res = {"exporter": how, "onnxruntime": ort.__version__, "torch": torch.__version__, "cpu": cpu_kind(), "threads": A.threads, "sentences": len(S), "load_1min_start": round(os.getloadavg()[0], 1),
           "arch": m.get("arch"), "params": sum(p.numel() for p in model.parameters()), "tasks": tasks,
           "words_per_sentence": round(sum(len(s["first"]) for s in S) / len(S), 1), "subtokens_per_sentence": round(sum(len(s["ids"]) for s in S) / len(S), 1),
           "matmul_kept_float_in_head_variants": len(keep_float), "matmul_in_graph": sum(1 for nd in g.node if nd.op_type in MM), "variants": {}}
    with torch.no_grad(): PT = top(F.infer(model, S, rows, 1, pad, dev, torch))
    gold = [[F.END.index(e) if e in F.END else -1 for e in r["end"]] for r in rows]; ng = sum(1 for gg in gold for x in gg if x >= 0); res["words_with_gold"] = ng
    acc = lambda pe: round(100.0 * sum(1 for gg, p in zip(gold, pe) for a, b in zip(gg, p) if a >= 0 and a == b) / max(1, ng), 2)
    if "end" in tasks: res["torch_ending_accuracy"] = acc(PT["end"])
    for v in variants:
        f = f32 if v == "float32" else str(out / ("model.%s.onnx" % v)); t0 = time.time()
        try:
            if v != "float32": make(v, f)
            sess = ort.InferenceSession(f, so, providers=["CPUExecutionProvider"])
        except Exception as e: res["variants"][v] = {"failed": str(e)[:300]}; print(v, "FAILED", str(e)[:200], flush=True); continue
        made = time.time() - t0; ts = []
        for k, s in enumerate(S[:5] + S):
            fd = feeds(s, pad, torch, tasks); t1 = time.perf_counter(); sess.run(None, fd); dt = time.perf_counter() - t1
            if k >= 5: ts.append(dt * 1000)
        PO = top(ort_rows(sess, S, rows, pad, torch, tasks, np))
        ts.sort(); raw = open(f, "rb").read()
        res["variants"][v] = {"file_MB": round(len(raw) / 1e6, 2), "gzip_MB": round(len(gzip.compress(raw, 6)) / 1e6, 2), "ms_per_sentence_median": round(statistics.median(ts), 2), "ms_p90": round(ts[int(0.9 * len(ts))], 2),
                              "same_top_as_torch_pct": same_rate(PT, PO), "ending_accuracy": acc(PO["end"]) if "end" in PO else None, "seconds_to_make": round(made, 1), "load_1min": round(os.getloadavg()[0], 1)}
        del raw; print(v, json.dumps(res["variants"][v]), flush=True)
        if v in A.pred_dev.split(","):   # the whole DEV with this variant, in ft_train.py predict's format
            SD = F.make_samples(allrows, P, tasks, train=False); t1 = time.time(); PD = ort_rows(sess, SD, allrows, pad, torch, tasks, np)
            with open(pathlib.Path(A.run) / ("pred_dev.%s.jsonl" % v), "w", encoding="utf-8") as o_:
                for ri, r in enumerate(allrows):
                    d = {"id": r["id"]}
                    for h in tasks: d[h] = [([[round(x, 4) for x in q] for q in p] if h == "diac" else [round(x, 4) for x in p]) if p else None for p in PD[h][ri]]
                    o_.write(json.dumps(d) + "\n")
            res["variants"][v]["dev_rows_predicted"] = len(allrows); res["variants"][v]["dev_predict_seconds"] = round(time.time() - t1, 1); print("  whole DEV with", v, "in %.0f s" % (time.time() - t1), flush=True)
        if A.web and v == A.web_variant: web_files(A, f, sess, allrows, P, pad, torch, tasks, np, tok, m)
        del sess
        if v != "float32" and v not in keep: os.remove(f)
    if "float32" not in keep and os.path.exists(f32): os.remove(f32)
    (out / "export.json").write_text(json.dumps(res, indent=1)); print(json.dumps(res, indent=1))


def web_files(A, f, sess, allrows, P, pad, torch, tasks, np, tok, m):
    """the web trial's folder: the model, the vocabulary, what the page needs to read the graph, and the vectors (R6)"""
    d = pathlib.Path(A.web); d.mkdir(parents=True, exist_ok=True); shutil.copyfile(f, d / "model.onnx"); shutil.copyfile(os.path.join(A.base, "vocab.txt"), d / "vocab.txt")
    T = {}
    cf = pathlib.Path(A.run) / "calib.json"
    if cf.exists(): T = json.loads(cf.read_text())["T"]
    meta = {"tasks": tasks, "labels": {h: F.LABELS[h] for h in tasks}, "chars": "".join(F.CHARS), "maxc": F.MAXC, "maxp": F.MAXP, "max_len": run_max_len(m),
            "cls": tok.cls_token_id, "sep": tok.sep_token_id, "pad": pad, "unk": tok.unk_token_id, "arch": m.get("arch"), "calibration_T": T,
            "model_sha256": hashlib.sha256((d / "model.onnx").read_bytes()).hexdigest(), "model_bytes": (d / "model.onnx").stat().st_size, "variant": A.web_variant}
    assert meta["max_len"] == P.max + 2, "the vectors were cut by another window than meta.json names"
    (d / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1))
    rows = sorted([r for r in allrows if 4 <= len(r["words"]) <= 40], key=lambda r: hashlib.sha1(r["id"].encode("utf-8")).hexdigest())[:A.web_n]
    S = F.make_samples(rows, P, tasks, train=False); PR = ort_rows(sess, S, rows, pad, torch, tasks, np); TP = top(PR)
    vec = []
    for ri, r in enumerate(rows):
        wins = [{"span": list(s["span"]), "ids": s["ids"], "first": s["first"], "last": s["last"], "chars": s["chars"], "ctok": s["ctok"], "take": s["take"]} for s in S if s["ri"] == ri]
        vec.append({"id": r["id"], "words": r["words"], "windows": wins, "top": {h: TP[h][ri] for h in tasks},
                    "prob": {h: [([[round(x, 6) for x in q] for q in p] if h == "diac" else [round(x, 6) for x in p]) for p in PR[h][ri]] for h in tasks}})
    import onnxruntime
    (d / "vectors.json").write_text(json.dumps({"rule": "v372 R6: the first %d DEV rows of 4-40 words by sha1(id); Python onnxruntime %s on model.onnx" % (A.web_n, onnxruntime.__version__), "rows": vec}, ensure_ascii=False))
    print("web files → %s (%d sentences)" % (d, len(vec)), flush=True)


if __name__ == "__main__": main()
