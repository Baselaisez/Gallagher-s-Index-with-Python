# -*- coding: utf-8 -*-
"""ft_distill.py — (v372-FT) a PHONE-SIZE student distilled from the 12-layer teacher (tools/ml/ft_train.py): the same heads, the same
input (the bare sentence), the same windows; fewer layers, a narrower feed-forward block and a low-rank word-piece table, so that the
8-bit file fits a web app. The teacher's probabilities (and, optionally, its hidden states) teach the student on the TRAIN rows, beside
the gold labels the rows may teach.

  python tools/ml/ft_distill.py train --work WORK --base BASE --teacher RUN --out SRUN --student s4|s6 [options]   # resumable
  python tools/ml/ft_distill.py agree --work WORK --base BASE --teacher RUN --student SRUN [--rows WORK/dev.jsonl]   → SRUN/agree_dev.json
  then: ft_train.py predict --run SRUN … · ft_export.py --run SRUN … (a student's model.pt loads like any run's)

THE STUDENTS (pre-registered, v372 R5):
  s4  4 layers = the teacher's layers 2, 5, 8, 11 (0-based); feed-forward 1,536 of 3,072 neurons; word-piece table of rank 128
  s6  6 layers = the teacher's layers 1, 3, 5, 7, 9, 11; feed-forward 896; rank 128 (amended from 1,024 before any trained student
      existed: that file measured 30.23 MB in 8 bits, over the 30 MB target; 896 → 28.9 MB)
  (custom: --layers L --ffn F --emb-rank R --keep i,j,…). INITIALISED FROM THE TEACHER: each kept layer copied (attention whole; the
  feed-forward neurons with the largest |w_in|·|w_out| kept), the word-piece table by its truncated SVD, the position / type embeddings,
  the norms and all four heads copied.
THE LOSS: for each head h, w_h · [alpha · T² · KL(teacher_T ‖ student_T) + (1 − alpha) · CE(gold)] (diac: per letter; a gold label only where
  the row may teach it, ft_train.row_heads), + beta · the mean squared distance of the student's layer i to the teacher's kept layer
  (--beta 0 = logits only). Defaults: T 2, alpha 0.7, beta 1.0 (hidden states on), the teacher's loss weights.
THE STEP KEPT: the same R1 key as the teacher's (ft_train.py), the student alone on DEV.
Checkpoint / resume / no step on a label-less batch: as ft_train.py (scaler, RNG states and the position are saved).
"""
import argparse, collections, json, math, os, pathlib, random, sys, time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ft_train as F

STUDENTS = {"s4": {"layers": 4, "ffn": 1536, "emb_rank": 128, "keep": [2, 5, 8, 11]},
            "s6": {"layers": 6, "ffn": 896, "emb_rank": 128, "keep": [1, 3, 5, 7, 9, 11]}}


def arch_of(A):
    if A.student in STUDENTS: a = dict(STUDENTS[A.student])
    else: a = {"layers": A.layers, "ffn": A.ffn, "emb_rank": A.emb_rank, "keep": [int(x) for x in A.keep.split(",")]}
    assert len(a["keep"]) == a["layers"], "--keep names one teacher layer per student layer"
    a["name"] = A.student; return a


def init_from_teacher(student, teacher, arch, torch):
    """copy what can be copied; prune and factorise what must shrink (module docstring)"""
    ts, ss = teacher.bert, student.bert
    with torch.no_grad():
        W = ts.embeddings.word_embeddings.weight.float(); r = int(arch["emb_rank"])
        if r:
            U, S, V = torch.svd_lowrank(W, q=r + 8, niter=4); U, S, V = U[:, :r], S[:r], V[:, :r]
            ss.embeddings.word_embeddings.emb.weight.copy_(U * S); ss.embeddings.word_embeddings.proj.weight.copy_(V)
        else: ss.embeddings.word_embeddings.weight.copy_(W)
        for n in ("position_embeddings", "token_type_embeddings", "LayerNorm"): getattr(ss.embeddings, n).load_state_dict(getattr(ts.embeddings, n).state_dict())
        Fn = int(arch["ffn"])
        for i, k in enumerate(arch["keep"]):
            tl, sl = ts.encoder.layer[k], ss.encoder.layer[i]
            sl.attention.load_state_dict(tl.attention.state_dict())
            wi, bi = tl.intermediate.dense.weight, tl.intermediate.dense.bias; wo = tl.output.dense.weight
            imp = wi.norm(dim=1) * wo.norm(dim=0); idx = imp.topk(Fn).indices.sort().values
            sl.intermediate.dense.weight.copy_(wi[idx]); sl.intermediate.dense.bias.copy_(bi[idx])
            sl.output.dense.weight.copy_(wo[:, idx]); sl.output.dense.bias.copy_(tl.output.dense.bias); sl.output.LayerNorm.load_state_dict(tl.output.LayerNorm.state_dict())
        student.heads.load_state_dict(teacher.heads.state_dict())
        if student.diac is not None and teacher.diac is not None: student.diac.load_state_dict(teacher.diac.state_dict())


def save_student(path, student, arch, A, extra):
    import torch
    st = student.state_dict(); st = {k: (v.half() if A.half and v.is_floating_point() else v) for k, v in st.items()}
    tmp = str(path) + ".tmp"
    torch.save(dict({"state": st, "full_state": True, "freeze": 0, "tasks": student.tasks, "end": F.END, "role": F.ROLE, "case": F.CASE, "diac": F.DIAC,
                     "chars": "".join(F.CHARS), "maxc": F.MAXC, "maxp": F.MAXP, "base": A.base_name, "arch": arch, "max_len": A.max_len, "teacher": A.teacher}, **extra), tmp)
    os.replace(tmp, path)


def kd(lg_s, lg_t, mask, T, torch):
    """T² · KL(teacher ‖ student) at temperature T over the masked positions (mean)"""
    if not mask.any(): return None
    s = torch.log_softmax(lg_s[mask].float() / T, -1); t = torch.softmax(lg_t[mask].float() / T, -1)
    return (T * T) * torch.sum(t * (torch.log(t.clamp_min(1e-9)) - s), -1).mean()


def agreement(PT, PS, rows):
    """top-1 agreement of the student with the teacher, per head (diac: per letter), on every DEV word both read"""
    c = collections.defaultdict(lambda: [0, 0])
    for h in PS:
        if h not in PT: continue
        for ri in range(len(rows)):
            for a, b in zip(PT[h][ri], PS[h][ri]):
                if a is None or b is None: continue
                if h == "diac":
                    for x, y in zip(a, b): c[h][1] += 1; c[h][0] += F.argmax(x) == F.argmax(y)
                else: c[h][1] += 1; c[h][0] += F.argmax(a) == F.argmax(b)
    return {h: {"same": v[0], "n": v[1], "pct": round(100.0 * v[0] / max(1, v[1]), 2)} for h, v in c.items()}


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["train", "agree"])
    ap.add_argument("--work", required=True); ap.add_argument("--base", required=True); ap.add_argument("--teacher", required=True); ap.add_argument("--out"); ap.add_argument("--student", default="s4")
    ap.add_argument("--layers", type=int, default=4); ap.add_argument("--ffn", type=int, default=1536); ap.add_argument("--emb-rank", type=int, default=128); ap.add_argument("--keep", default="2,5,8,11")
    ap.add_argument("--sources", default="ship"); ap.add_argument("--epochs", type=float, default=6); ap.add_argument("--max-steps", type=int, default=0); ap.add_argument("--bs", type=int, default=32)
    ap.add_argument("--lr", type=float, default=1e-4); ap.add_argument("--lr-head", type=float, default=5e-4); ap.add_argument("--max-len", type=int, default=128)
    ap.add_argument("--T", type=float, default=2.0); ap.add_argument("--alpha", type=float, default=0.7); ap.add_argument("--beta", type=float, default=1.0)
    ap.add_argument("--repeat", default="owner=3"); ap.add_argument("--weights", default="end=1,role=0.5,case=0.5,diac=0.5"); ap.add_argument("--select", default=F.SELECT)
    ap.add_argument("--save-every", type=int, default=200); ap.add_argument("--eval-every", type=int, default=0); ap.add_argument("--dev-cap", type=int, default=0)
    ap.add_argument("--seed", type=int, default=371); ap.add_argument("--threads", type=int, default=0); ap.add_argument("--half", action="store_true"); ap.add_argument("--stop-after", type=int, default=0)
    ap.add_argument("--rows", help="agree: the rows read (default WORK/dev.jsonl)")
    ap.add_argument("--transfer", default="", help="(v373) a BARE transfer set (jsonl or .gz: {id, words}, no label): the teacher alone teaches these windows")
    ap.add_argument("--transfer-cap", type=int, default=0, help="(v373) at most this many transfer rows (0 = all)")
    ap.add_argument("--dev-exclude", default="", help="(v373) DEV sources left out of the step choice, e.g. dev-side (Tashkeela books)"); A = ap.parse_args()
    import numpy as np, torch
    from transformers import BertTokenizer
    if A.threads: torch.set_num_threads(A.threads)
    A.base_name = A.base; A.base = F.ensure_base(A.base)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu"); amp = device.type == "cuda"
    tok = BertTokenizer.from_pretrained(A.base, do_lower_case=False); P = F.Pieces(tok, A.max_len); pad = tok.pad_token_id
    teacher, tm = F.load_run(A.teacher, A.base, torch, device); teacher.eval(); tasks = teacher.tasks
    for p in teacher.parameters(): p.requires_grad = False

    if A.cmd == "agree":
        rows = F.read_rows(A.rows or os.path.join(A.work, "dev.jsonl"))
        assert not any(r.get("split") == "test" for r in rows), "agreement is measured on DEV"
        student, sm = F.load_run(A.out or A.student, A.base, torch, device); S = F.make_samples(rows, P, tasks, train=False)
        t0 = time.time(); PT = F.infer(teacher, S, rows, A.bs, pad, device, torch, amp); t1 = time.time(); PS = F.infer(student, S, rows, A.bs, pad, device, torch, amp); t2 = time.time()
        res = {"rows": len(rows), "agreement": agreement(PT, PS, rows), "teacher_alone": F.dev_scores(rows, PT), "student_alone": F.dev_scores(rows, PS),
               "teacher_s": round(t1 - t0, 1), "student_s": round(t2 - t1, 1), "student_arch": sm.get("arch")}
        sel = F.parse_kv(A.select); res["teacher_key"] = F.select_key(res["teacher_alone"], sel, tasks)[0]; res["student_key"] = F.select_key(res["student_alone"], sel, tasks)[0]
        out = pathlib.Path(A.out or A.student); (out / "agree_dev.json").write_text(json.dumps(res, indent=1)); print(json.dumps({k: v for k, v in res.items() if not k.endswith("alone")}, indent=1)); return

    arch = arch_of(A); out = pathlib.Path(A.out); out.mkdir(parents=True, exist_ok=True)
    random.seed(A.seed); np.random.seed(A.seed); torch.manual_seed(A.seed)
    rows = F.read_rows(os.path.join(A.work, "train.jsonl"), None if A.sources == "ship" else set(A.sources.split(",")))
    if A.sources == "ship": rows = [r for r in rows if r.get("ship", r["source"] in ("shelf", "owner", "quran-roles"))]
    assert all(r["split"] == "train" for r in rows)
    rep = dict(x.split("=") for x in A.repeat.split(",") if x); by = collections.defaultdict(list)
    for r in rows: by[r["source"]].append(r)
    rows = [r for s in sorted(by) for r in by[s] * int(rep.get(s, 1))]
    dev = F.read_rows(os.path.join(A.work, "dev.jsonl"))
    if A.dev_cap:
        seen = collections.Counter(); dev = [r for r in sorted(dev, key=lambda r: r["id"]) if seen[r["source"]] < A.dev_cap and not seen.update([r["source"]])]
    if A.dev_exclude: dev = [r for r in dev if r["source"] not in set(A.dev_exclude.split(","))]
    S = F.make_samples(rows, P, tasks, train=True); SD = F.make_samples(dev, P, tasks, train=False); n_lab = len(S)
    if A.transfer:   # (v373) the transfer windows: no gold, so every word the window owns is taught by the teacher's probabilities alone
        import gzip
        op = gzip.open if A.transfer.endswith(".gz") else open; TR = []
        with op(A.transfer, "rt", encoding="utf-8") as f:
            for l in f:
                if not l.strip(): continue
                r = json.loads(l); assert r.get("split", "train") == "train" and r.get("source") != "owner-test", "a transfer row that is not TRAIN"
                TR.append({"id": r["id"], "source": "transfer", "split": "train", "words": r["words"]})
                if A.transfer_cap and len(TR) >= A.transfer_cap: break
        S = S + F.make_samples(TR, P, tasks, train=False)
    print(json.dumps({"labelled_windows": n_lab, "transfer_windows": len(S) - n_lab, "dev_rows": len(dev), "dev_excluded": A.dev_exclude}), flush=True)
    student = F.build_model(A.base, 0, tasks, torch, arch).to(device); init_from_teacher(student, teacher, arch, torch)
    enc = [p for n, p in student.named_parameters() if n.startswith("bert.")]; head = [p for n, p in student.named_parameters() if not n.startswith("bert.")]
    opt = torch.optim.AdamW([{"params": enc, "lr": A.lr}, {"params": head, "lr": A.lr_head}], weight_decay=0.01)
    per_epoch = len(F.batches(S, A.bs, seed=0)); nb = A.max_steps or int(per_epoch * A.epochs); warm = max(1, int(0.06 * nb))
    sched = torch.optim.lr_scheduler.LambdaLR(opt, lambda s: (s + 1) / warm if s < warm else max(0.0, (nb - s) / max(1, nb - warm)))
    scaler = torch.amp.GradScaler(enabled=amp); step = pos = skipped = 0; best = (-1.0, 0); ck = out / "ckpt.pt"; Wt = F.parse_kv(A.weights); SEL = F.parse_kv(A.select)
    nparams = sum(p.numel() for p in student.parameters())
    meta = {"args": {k: v for k, v in vars(A).items()}, "arch": arch, "student_params": nparams, "teacher_params": sum(p.numel() for p in teacher.parameters()), "windows": len(S),
            "steps_per_epoch": per_epoch, "total_steps": nb, "select_rule": "R1 (ft_train.py), the student alone"}
    if ck.exists():
        c = torch.load(ck, map_location="cpu", weights_only=True); student.load_state_dict(c["state"]); opt.load_state_dict(c["opt"]); sched.load_state_dict(c["sched"])
        if c.get("scaler"): scaler.load_state_dict(c["scaler"])
        F.set_rng_state(c["rng"], torch, np); step, pos, skipped, best = c["step"], c["pos"], c["skipped"], tuple(c["best"]); print("resumed at step %d" % step, flush=True)
    else: (out / "args.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1))
    print(json.dumps({k: v for k, v in meta.items() if k != "args"}), flush=True)
    lossf = torch.nn.CrossEntropyLoss(ignore_index=-100); log = open(out / "log.jsonl", "a", encoding="utf-8")

    def save_ckpt():
        tmp = str(ck) + ".tmp"
        torch.save({"state": student.state_dict(), "opt": opt.state_dict(), "sched": sched.state_dict(), "scaler": scaler.state_dict(), "rng": F.rng_state(torch, np),
                    "step": step, "pos": pos, "skipped": skipped, "best": list(best)}, tmp); os.replace(tmp, ck)

    def evaluate(loss_avg):
        nonlocal best
        PS = F.infer(student, SD, dev, A.bs * 2, pad, device, torch, amp); sc = F.dev_scores(dev, PS); key, mac = F.select_key(sc, SEL, tasks); student.train()
        rec = {"step": step, "epoch": round(pos / per_epoch, 3), "loss": round(loss_avg, 4), "key": round(key, 5), "macro": {h: round(v, 5) for h, v in mac.items()}, "dev": sc, "time": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
        log.write(json.dumps(rec) + "\n"); log.flush(); print(json.dumps({k: v for k, v in rec.items() if k != "dev"}), flush=True)
        if key > best[0]: best = (key, step); save_student(out / "model.pt", student, arch, A, {"step": step, "key": key, "macro": mac, "seed": A.seed, "select": A.select})

    student.train(); run_loss = 0.0; run_n = 0; ev = A.eval_every or per_epoch; Tk = A.T
    while pos < nb:
        ep = pos // per_epoch; order = F.batches(S, A.bs, seed=A.seed * 1000 + ep)
        for b in order[pos - ep * per_epoch:]:
            ids, att, first, last, chars, ctok, y = F.collate([S[i] for i in b], pad, torch, tasks)
            x = [t.to(device) for t in (ids, att, first, last, chars, ctok)]; y = {h: v.to(device) for h, v in y.items()}
            # the positions the teacher speaks for: every word the window owns (diac: its letters)
            own = torch.zeros(first.shape, dtype=torch.bool)
            for i, k in enumerate(b):
                for j, t in enumerate(S[k]["take"]): own[i, j] = t
            own = own.to(device); lm = (x[4] > 0) & own.unsqueeze(-1)
            with torch.no_grad(), torch.autocast(device_type=device.type, enabled=amp):
                tout, ths = teacher(*x, hidden=A.beta > 0)
            with torch.autocast(device_type=device.type, enabled=amp):
                sout, shs = student(*x, hidden=A.beta > 0); loss = 0.0
                for h, ls, lt in zip(tasks, sout, tout):
                    m = lm if h == "diac" else own; k_ = kd(ls, lt, m, Tk, torch); part = 0.0
                    if k_ is not None: part = part + A.alpha * k_
                    if (y[h] != -100).any(): part = part + (1 - A.alpha) * lossf(ls.float().reshape(-1, len(F.LABELS[h])), y[h].reshape(-1))
                    if torch.is_tensor(part): loss = loss + Wt.get(h, 1.0) * part
                if A.beta > 0:
                    am = x[1].bool()
                    for i, k in enumerate(arch["keep"]): loss = loss + A.beta / len(arch["keep"]) * torch.nn.functional.mse_loss(shs[i + 1][am].float(), ths[k + 1][am].float())
            pos += 1
            if not torch.is_tensor(loss): skipped += 1
            else:
                opt.zero_grad(set_to_none=True); scaler.scale(loss).backward(); scaler.unscale_(opt); torch.nn.utils.clip_grad_norm_(enc + head, 1.0); scaler.step(opt); scaler.update(); sched.step()
                step += 1; run_loss += loss.item(); run_n += 1
                if step % 20 == 0: print("step %d / %d  loss %.4f" % (step, nb, run_loss / run_n), flush=True)
            if pos % ev == 0 or pos == nb: evaluate(run_loss / max(1, run_n)); run_loss = 0.0; run_n = 0; save_ckpt()
            elif pos % A.save_every == 0: save_ckpt()
            if A.stop_after and step >= A.stop_after: save_ckpt(); print("stopped after %d steps (--stop-after)" % step); return
            if pos >= nb: break
    print("done: best DEV key %.4f at step %d → %s (%d weights; teacher %d)" % (best[0], best[1], out / "model.pt", nparams, meta["teacher_params"]))


if __name__ == "__main__": main()
