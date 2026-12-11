# -*- coding: utf-8 -*-
"""ft_export.py — (v371-M) what it would take to SHIP the fine-tuned model: export to ONNX, make it smaller in several ways, and
measure each — the file size, the time of one sentence on ONE CPU thread (onnxruntime), how often its ending differs from the full
model's, and its accuracy. A measurement tool only: nothing here is wired into the app, and no weight file belongs in the repository.

  python tools/ml/ft_export.py --work WORK --base BASE --run RUN [--n 300] [--threads 1] [--variants LIST] [--pred-dev LIST] [--keep LIST]
        → RUN/onnx/export.json (+ the .onnx files of --keep; the others are deleted after they are measured)

  the variants (--variants, default: all but «static»):
    float32      the exported graph as it is — the reference (must give PyTorch's own endings)
    fp16w        the weights STORED in half precision and cast back to float32 when the file is loaded: half the file, float32 arithmetic
    int8         dynamic quantisation of the MatMul / Gemm weights to 8 bits, one scale per tensor (the naive one)
    int8pc       the same with one scale per output channel
    int8head     int8, but the two heads and the last encoder layer keep their float weights
    int8pchead   int8pc with the same parts kept float
    static       static quantisation (QDQ, per channel, activations calibrated on 64 TRAIN sentences) — slow to make; try it explicitly
  --pred-dev int8pc,fp16w    also read the WHOLE DEV with those variants → RUN/pred_dev.<variant>.jsonl, in the format of
                `ft_train.py predict`: `ft_eval.py dev --pred-name pred_dev.<variant>.jsonl --use-frozen` then scores the engine + ranking
                with the small model (DEV only; the frozen choices are not touched).

Inputs of the graph: input_ids, attention_mask (a window of sub-tokens), first, last (the sub-token index of each word's first and last
piece) → end (n words × 8), role (n words × 26). The tokenizer (vocab.txt, 30,000 word pieces) is needed beside it.
Needs: torch, transformers, onnx, onnxruntime.
"""
import argparse, gzip, json, os, pathlib, statistics, sys, time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ft_train as F

ALL = ["float32", "fp16w", "int8", "int8pc", "int8head", "int8pchead"]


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


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--work", required=True); ap.add_argument("--base", required=True); ap.add_argument("--run", required=True)
    ap.add_argument("--rows"); ap.add_argument("--n", type=int, default=300); ap.add_argument("--threads", type=int, default=1)
    ap.add_argument("--variants", default=",".join(ALL)); ap.add_argument("--pred-dev", default=""); ap.add_argument("--keep", default=""); A = ap.parse_args()
    import numpy as np, onnx, torch, onnxruntime as ort
    from transformers import BertTokenizer
    from onnxruntime.quantization import quantize_dynamic, quantize_static, QuantType, QuantFormat, CalibrationDataReader
    torch.set_num_threads(A.threads); dev = torch.device("cpu"); variants = [v for v in A.variants.split(",") if v]; keep = set(A.keep.split(",")) | set(A.pred_dev.split(","))
    tok = BertTokenizer.from_pretrained(A.base, do_lower_case=False); P = F.Pieces(tok, 128); pad = tok.pad_token_id
    model, m = F.load_run(A.run, A.base, torch, dev); model.eval(); tasks = m["tasks"]

    class Wrap(torch.nn.Module):
        def __init__(s, t): super().__init__(); s.t = t
        def forward(s, input_ids, attention_mask, first, last):
            e, r = s.t(input_ids, attention_mask, first, last); return tuple(x for x in (e, r) if x is not None)
    allrows = F.read_rows(A.rows or os.path.join(A.work, "dev.jsonl")); rows = [r for r in allrows if 4 <= len(r["words"]) <= 40]; rows = rows[::max(1, len(rows) // A.n)][:A.n]
    S = F.make_samples(rows, P, tasks, train=False)
    ex = F.collate([S[0]], pad, torch)[:4]; out = pathlib.Path(A.run) / "onnx"; out.mkdir(parents=True, exist_ok=True); f32 = str(out / "model.float32.onnx")
    names = ["end", "role"] if len(tasks) == 2 else tasks; dyn = {"input_ids": {0: "b", 1: "t"}, "attention_mask": {0: "b", 1: "t"}, "first": {0: "b", 1: "w"}, "last": {0: "b", 1: "w"}}
    wrap = Wrap(model).eval()   # the wrapper too: the exporter puts back the mode it found, and a wrapper left in training mode would switch the dropout on again
    try: torch.onnx.export(wrap, ex, f32, input_names=list(dyn), output_names=names, dynamic_axes=dict(dyn, **{n: {0: "b", 1: "w"} for n in names}), opset_version=17, dynamo=False); how = "torch.onnx.export (TorchScript exporter), opset 17"
    except Exception as e1:
        from torch.export import Dim
        b, t, w = Dim("b", min=1, max=64), Dim("t", min=3, max=512), Dim("w", min=1, max=256)
        torch.onnx.export(wrap, ex, f32, input_names=list(dyn), output_names=names, dynamo=True, dynamic_shapes=({0: b, 1: t}, {0: b, 1: t}, {0: b, 1: w}, {0: b, 1: w}), external_data=False); how = "torch.onnx.export (dynamo) after: " + str(e1)[:120]
    model.eval()
    # the «head» variants keep float: every MatMul / Gemm from the first node that reads a NAMED weight of the last encoder layer on
    # (the exporter renames MatMul weights, so the place is found by the layer's bias / LayerNorm names, then by position in the graph)
    g = onnx.load(f32, load_external_data=False).graph; nlayer = model.bert.config.num_hidden_layers
    tail = {i.name for i in g.initializer if (".layer.%d." % (nlayer - 1)) in i.name}
    cut = next((k for k, nd in enumerate(g.node) if any(i in tail for i in nd.input)), None)
    MM = ("MatMul", "Gemm"); start = None if cut is None else max([k for k, nd in enumerate(g.node) if nd.op_type in MM and k < cut] or [cut])   # the layer's first MatMul stands just before its bias
    keep_float = [nd.name for k, nd in enumerate(g.node) if start is not None and k >= start and nd.op_type in MM]

    def make(v, f):
        if v == "fp16w": fp16_weights(f32, f, onnx, np)
        elif v in ("int8", "int8pc", "int8head", "int8pchead"):
            quantize_dynamic(f32, f, weight_type=QuantType.QInt8, per_channel="pc" in v, nodes_to_exclude=keep_float if "head" in v else None, extra_options={"MatMulConstBOnly": True})
        elif v == "static":
            tr = F.read_rows(os.path.join(A.work, "train.jsonl"), {"shelf", "owner"}); tr = [r for r in tr if 6 <= len(r["words"]) <= 30]; tr = tr[::max(1, len(tr) // 64)][:64]; ST = F.make_samples(tr, P, tasks, train=False)
            class Reader(CalibrationDataReader):
                def __init__(s): s.it = iter(ST)
                def get_next(s):
                    x = next(s.it, None)
                    if x is None: return None
                    ids, att, first, last = (y.numpy() for y in F.collate([x], pad, torch)[:4]); return {"input_ids": ids, "attention_mask": att, "first": first, "last": last}
            quantize_static(f32, f, Reader(), quant_format=QuantFormat.QDQ, per_channel=True, weight_type=QuantType.QInt8, activation_type=QuantType.QUInt8, op_types_to_quantize=["MatMul", "Gemm"], extra_options={"MatMulConstBOnly": True})
        else: raise ValueError("unknown variant " + v)

    so = ort.SessionOptions(); so.intra_op_num_threads = A.threads; so.inter_op_num_threads = 1
    res = {"exporter": how, "onnxruntime": ort.__version__, "torch": torch.__version__, "threads": A.threads, "sentences": len(S), "load_1min_start": round(os.getloadavg()[0], 1),
           "words_per_sentence": round(sum(len(s[1]) for s in S) / len(S), 1), "subtokens_per_sentence": round(sum(len(s[0]) for s in S) / len(S), 1), "matmul_kept_float_in_head_variants": len(keep_float),
           "matmul_in_graph": sum(1 for nd in g.node if nd.op_type in ("MatMul", "Gemm")), "variants": {}}
    pt = []
    with torch.no_grad():
        for s in S: pt.append(model(*F.collate([s], pad, torch)[:4])[0][0].argmax(-1).tolist())
    gold = [[F.END.index(e) if e in F.END else -1 for e in r["end"]] for r in rows]; one = all(len(s[1]) == len(r["words"]) for s, r in zip(S, rows))
    n = sum(len(x) for x in pt); ng = sum(1 for gg in gold for x in gg if x >= 0); res["words"] = n; res["words_with_gold"] = ng
    acc = lambda pr: round(100.0 * sum(1 for gg, p in zip(gold, pr) for a, b in zip(gg, p) if a >= 0 and a == b) / max(1, ng), 2) if one else None
    res["torch_ending_accuracy"] = acc(pt)
    softmax = lambda x: (lambda e: e / e.sum(-1, keepdims=True))(np.exp(x - x.max(-1, keepdims=True)))
    for v in variants:
        f = f32 if v == "float32" else str(out / ("model.%s.onnx" % v)); t0 = time.time()
        try:
            if v != "float32": make(v, f)
            sess = ort.InferenceSession(f, so, providers=["CPUExecutionProvider"])
        except Exception as e: res["variants"][v] = {"failed": str(e)[:300]}; print(v, "FAILED", str(e)[:200], flush=True); continue
        made = time.time() - t0; ts = []; pe = []
        for k, s in enumerate(S + S[:5]):
            ids, att, first, last = (x.numpy() for x in F.collate([s], pad, torch)[:4]); t1 = time.perf_counter()
            o = sess.run(None, {"input_ids": ids, "attention_mask": att, "first": first, "last": last}); dt = time.perf_counter() - t1
            if 5 <= k < len(S): ts.append(dt * 1000)
            if k < len(S): pe.append(o[0][0].argmax(-1).tolist())
        ts.sort(); raw = open(f, "rb").read()
        res["variants"][v] = {"file_MB": round(len(raw) / 1e6, 1), "gzip_MB": round(len(gzip.compress(raw, 1)) / 1e6, 1), "ms_per_sentence_median": round(statistics.median(ts), 1), "ms_p90": round(ts[int(0.9 * len(ts))], 1),
                              "ending_same_as_torch_pct": round(100.0 * sum(a == b for x, y in zip(pt, pe) for a, b in zip(x, y)) / n, 2), "ending_accuracy": acc(pe), "seconds_to_make": round(made, 1), "load_1min": round(os.getloadavg()[0], 1)}
        del raw; print(v, json.dumps(res["variants"][v]), flush=True)
        if v in A.pred_dev.split(","):   # the whole DEV with this variant, in ft_train.py predict's format
            SD = F.make_samples(allrows, P, tasks, train=False); nE = [[None] * len(r["words"]) for r in allrows]; nR = [[None] * len(r["words"]) for r in allrows]; t1 = time.time()
            for s in SD:
                ids, att, first, last = (x.numpy() for x in F.collate([s], pad, torch)[:4]); o = sess.run(None, {"input_ids": ids, "attention_mask": att, "first": first, "last": last})
                pe_ = softmax(o[0][0].astype(np.float64)); pr_ = softmax(o[1][0].astype(np.float64)) if len(o) > 1 else None; ri = s[5]; a = s[6][0]
                for j, tk in enumerate(s[7]):
                    if tk: nE[ri][a + j] = [round(float(x), 4) for x in pe_[j]]; nR[ri][a + j] = [round(float(x), 4) for x in pr_[j]] if pr_ is not None else None
            with open(pathlib.Path(A.run) / ("pred_dev.%s.jsonl" % v), "w", encoding="utf-8") as o_:
                for r, pe_, pr_ in zip(allrows, nE, nR): o_.write(json.dumps({"id": r["id"], "end": pe_, "role": pr_}) + "\n")
            res["variants"][v]["dev_rows_predicted"] = len(allrows); res["variants"][v]["dev_predict_seconds"] = round(time.time() - t1, 1); print("  whole DEV with", v, "in %.0f s" % (time.time() - t1), flush=True)
        del sess
        if v != "float32" and v not in keep: os.remove(f)
    if "float32" not in keep and os.path.exists(f32): os.remove(f32)
    (out / "export.json").write_text(json.dumps(res, indent=1)); print(json.dumps(res, indent=1))


if __name__ == "__main__": main()
