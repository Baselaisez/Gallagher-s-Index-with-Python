# -*- coding: utf-8 -*-
"""ft_export.py — (v371-M) what it would take to SHIP the fine-tuned model: export to ONNX, quantise the weights to 8 bits, and
measure — the file sizes, the time of one sentence on ONE CPU thread (onnxruntime), and how often the 8-bit model's ending differs
from the full model's. A measurement tool only: nothing here is wired into the app, and no weight file belongs in the repository.

  python tools/ml/ft_export.py --work WORK --base BASE --run RUN [--rows WORK/dev.jsonl] [--n 300] [--threads 1]
        → RUN/onnx/model.onnx (float32) · RUN/onnx/model.int8.onnx (dynamic quantisation of the MatMul / Gemm weights) · RUN/onnx/export.json

Inputs of the graph: input_ids, attention_mask (a window of sub-tokens), first, last (the sub-token index of each word's first and last
piece) → end (n words × 8), role (n words × 26). The tokenizer (vocab.txt, 30,000 word pieces) is needed beside it.
Needs: torch, transformers, onnx, onnxruntime (+ onnxscript for the newer exporter).
"""
import argparse, json, os, pathlib, statistics, sys, time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ft_train as F


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--work", required=True); ap.add_argument("--base", required=True); ap.add_argument("--run", required=True)
    ap.add_argument("--rows"); ap.add_argument("--n", type=int, default=300); ap.add_argument("--threads", type=int, default=1); A = ap.parse_args()
    import numpy as np, torch, onnxruntime as ort
    from transformers import BertTokenizer
    from onnxruntime.quantization import quantize_dynamic, QuantType
    torch.set_num_threads(A.threads); dev = torch.device("cpu")
    tok = BertTokenizer.from_pretrained(A.base, do_lower_case=False); P = F.Pieces(tok, 128)
    model, m = F.load_run(A.run, A.base, torch, dev); model.eval(); tasks = m["tasks"]

    class Wrap(torch.nn.Module):
        def __init__(s, t): super().__init__(); s.t = t
        def forward(s, input_ids, attention_mask, first, last):
            e, r = s.t(input_ids, attention_mask, first, last); return tuple(x for x in (e, r) if x is not None)
    rows = F.read_rows(A.rows or os.path.join(A.work, "dev.jsonl")); rows = [r for r in rows if 4 <= len(r["words"]) <= 40][::max(1, len(rows) // A.n)][:A.n]
    S = F.make_samples(rows, P, tasks, train=False)
    ex = F.collate([S[0]], tok.pad_token_id, torch)[:4]; out = pathlib.Path(A.run) / "onnx"; out.mkdir(parents=True, exist_ok=True); f32 = str(out / "model.onnx"); f8 = str(out / "model.int8.onnx")
    names = ["end", "role"] if len(tasks) == 2 else tasks; dyn = {"input_ids": {0: "b", 1: "t"}, "attention_mask": {0: "b", 1: "t"}, "first": {0: "b", 1: "w"}, "last": {0: "b", 1: "w"}}
    wrap = Wrap(model).eval()   # the wrapper too: the exporter puts back the mode it found, and a wrapper left in training mode would switch the dropout on again
    try: torch.onnx.export(wrap, ex, f32, input_names=list(dyn), output_names=names, dynamic_axes=dict(dyn, **{n: {0: "b", 1: "w"} for n in names}), opset_version=17, dynamo=False); how = "torch.onnx.export (TorchScript exporter), opset 17"
    except Exception as e1:
        from torch.export import Dim
        b, t, w = Dim("b", min=1, max=64), Dim("t", min=3, max=512), Dim("w", min=1, max=256)
        torch.onnx.export(wrap, ex, f32, input_names=list(dyn), output_names=names, dynamo=True, dynamic_shapes=({0: b, 1: t}, {0: b, 1: t}, {0: b, 1: w}, {0: b, 1: w}), external_data=False); how = "torch.onnx.export (dynamo) after: " + str(e1)[:120]
    model.eval(); quantize_dynamic(f32, f8, weight_type=QuantType.QInt8)
    so = ort.SessionOptions(); so.intra_op_num_threads = A.threads; so.inter_op_num_threads = 1
    res = {"exporter": how, "onnxruntime": ort.__version__, "torch": torch.__version__, "threads": A.threads, "sentences": len(S), "load_1min": os.getloadavg()[0],
           "words_per_sentence": round(sum(len(s[1]) for s in S) / len(S), 1), "subtokens_per_sentence": round(sum(len(s[0]) for s in S) / len(S), 1)}
    preds = {}
    for name, f in (("float32", f32), ("int8", f8)):
        sess = ort.InferenceSession(f, so, providers=["CPUExecutionProvider"]); ts = []; pe = []
        for k, s in enumerate(S + S[:5]):
            ids, att, first, last = (x.numpy() for x in F.collate([s], tok.pad_token_id, torch)[:4]); t0 = time.perf_counter()
            o = sess.run(None, {"input_ids": ids, "attention_mask": att, "first": first, "last": last}); dt = time.perf_counter() - t0
            if k >= 5 and k < len(S) + 5 - 5: ts.append(dt * 1000)
            if k < len(S): pe.append(o[0][0].argmax(-1).tolist())
        preds[name] = pe; ts.sort()
        res[name] = {"file_MB": round(os.path.getsize(f) / 1e6, 1), "ms_per_sentence_median": round(statistics.median(ts), 1), "ms_p90": round(ts[int(0.9 * len(ts))], 1), "ms_mean": round(sum(ts) / len(ts), 1)}
    # torch itself, for reference, and the agreement of the three on the ending of each word
    ts = []; pt = []
    with torch.no_grad():
        for s in S:
            b = F.collate([s], tok.pad_token_id, torch)[:4]; t0 = time.perf_counter(); e = model(*b)[0]; ts.append((time.perf_counter() - t0) * 1000); pt.append(e[0].argmax(-1).tolist())
    res["torch_float32"] = {"ms_per_sentence_median": round(statistics.median(ts), 1)}
    n = sum(len(x) for x in pt); res["words"] = n
    res["ending_same_as_torch"] = {k: round(100.0 * sum(a == b for x, y in zip(pt, preds[k]) for a, b in zip(x, y)) / n, 2) for k in preds}
    gold = [[F.END.index(e) if e in F.END else -1 for e in r["end"]] for r in rows]; own = [[i for i, t in enumerate(s[7]) if t] for s in S]
    if all(len(s[1]) == len(r["words"]) for s, r in zip(S, rows)):   # one window per row: accuracy of each against the gold
        ng = sum(1 for g in gold for x in g if x >= 0)
        res["ending_accuracy"] = {k: round(100.0 * sum(1 for g, p in zip(gold, v) for a, b in zip(g, p) if a >= 0 and a == b) / max(1, ng), 2) for k, v in dict(preds, torch=pt).items()}; res["words_with_gold"] = ng
    (out / "export.json").write_text(json.dumps(res, indent=1)); print(json.dumps(res, indent=1))


if __name__ == "__main__": main()
