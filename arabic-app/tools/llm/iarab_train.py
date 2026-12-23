# -*- coding: utf-8 -*-
"""iarab_train.py — (v372-LLM) LoRA / QLoRA fine-tuning of the iʿrāb-line model, and generation with it. ONE script for the Colab notebook
(tools/llm/colab/finetune_iarab.ipynb, a T4 GPU, 4-bit) and for the CPU smoke run here (a tiny model, a handful of steps, no 4-bit).

  python tools/llm/iarab_train.py train    --data DIR --base MODEL --out RUN [--qlora] [--with-engine] [--rules] [--train-rows N]
                                           [--epochs 1 | --max-steps N] [--bs 4] [--accum 4] [--lr 2e-4] [--r 16] [--max-len 512]
                                           [--save-every 200] [--threads n]
        resumable: the same line again continues from the last checkpoint in RUN (Drive keeps RUN between Colab sessions)
  python tools/llm/iarab_train.py generate --data DIR --base MODEL --run RUN --rows FILE.jsonl --out PRED.jsonl [--qlora] [--with-engine]
                                           [--limit N] [--bs 8] [--max-new 200]
        greedy; resumable (ids already in PRED are skipped); PRED rows = {"id", "pred"} — what tools/llm/iarab_eval.py score reads
  python tools/llm/iarab_train.py export   --run RUN --out ADAPTER.zip       the LoRA adapter only (a few tens of MB), with its args

(v376-LLM) for the educational data (tools/llm/edu_sft.py): --train-file FILE takes the rows IN THE FILE'S ORDER (any prefix keeps the task mix),
--fp16 trains the frozen base in half precision without the 4-bit library, --gc turns gradient checkpointing on, batches hold rows of like length,
a loss that is not a number stops the run at once (exit 3), out of memory leaves with exit 4 (the notebook then tries the next mode), and
`generate --shots N --shots-from FILE` shows an UNTRAINED model N worked examples of the same task first (a fair baseline).

DIR holds iarab_train.jsonl / iarab_dev.jsonl (and rules_*.jsonl) as tools/llm/iarab_sft.py writes them. The prompt is tools/llm/iarab_prompt.py's,
the loss is on the line only (the prompt's tokens are masked), the text is prompt + line + the tokenizer's end-of-sequence token.
"""
import re, argparse, glob, hashlib, json, math, os, pathlib, random, shutil, sys, time, zipfile

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import iarab_prompt as P  # noqa: E402


def read_jsonl(p): return [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]


def sha(s): return hashlib.sha1(s.encode("utf-8")).hexdigest()


def chat_prompt(tok, row, with_engine, shots=()):
    msgs = P.messages(row, with_engine)
    for x in reversed(shots): msgs[1:1] = [P.messages(x, with_engine)[1], {"role": "assistant", "content": P.target(x)}]
    try: return tok.apply_chat_template(msgs, add_generation_prompt=True, tokenize=False, enable_thinking=False)
    except TypeError: return tok.apply_chat_template(msgs, add_generation_prompt=True, tokenize=False)


def commit_of(A):
    """the exact commit of the base model that was read (the hub keeps every version in a folder named after it); None for a folder on this machine"""
    if os.path.isdir(A.base): return None
    from transformers.utils import cached_file
    m = re.search(r"snapshots[/\\]([0-9a-f]{40})", cached_file(A.base, "config.json", revision=A.revision) or ""); return m and m.group(1)


def load_model(A, train):
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer
    tok = AutoTokenizer.from_pretrained(A.base, revision=A.revision)
    if tok.pad_token is None: tok.pad_token = tok.eos_token
    kw = {}
    if A.qlora:
        from transformers import BitsAndBytesConfig
        kw["quantization_config"] = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4", bnb_4bit_use_double_quant=True,
                                                       bnb_4bit_compute_dtype=torch.float16)
        kw["device_map"] = {"": 0}; kw["dtype"] = torch.float16
    elif A.fp16:
        kw["dtype"] = torch.float16; kw["device_map"] = {"": 0} if torch.cuda.is_available() else None
    else:
        kw["dtype"] = torch.float32
    model = AutoModelForCausalLM.from_pretrained(A.base, revision=A.revision, **kw); A.base_commit = commit_of(A); print("base model revision:", A.base_commit or "(a folder on this machine)", flush=True)
    if A.qlora and train:
        from peft import prepare_model_for_kbit_training
        model = prepare_model_for_kbit_training(model, use_gradient_checkpointing=True)
    elif train and A.gc: model.enable_input_require_grads()
    return tok, model


# ── train ─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
def build_examples(tok, rows, A):
    X = []; skipped = 0
    for r in rows:
        p = chat_prompt(tok, r, A.with_engine); t = P.target(r) + tok.eos_token
        pi = tok(p, add_special_tokens=False)["input_ids"]; ti = tok(t, add_special_tokens=False)["input_ids"]
        if len(pi) + len(ti) > A.max_len: skipped += 1; continue
        X.append({"input_ids": pi + ti, "labels": [-100] * len(pi) + ti})
    return X, skipped


def whole_tensors(p):
    """a .safetensors file that is all there: its own header says how long it must be (a file cut off while it was written is shorter)"""
    try:
        with open(p, "rb") as f: n = int.from_bytes(f.read(8), "little"); H = json.loads(f.read(n))
        return os.path.getsize(p) == 8 + n + max([v["data_offsets"][1] for k, v in H.items() if k != "__metadata__"] or [0]) and len(H) > 0
    except (OSError, ValueError, KeyError, MemoryError, OverflowError): return False


def finished(run):
    """the ONE test for «this run has a trained adapter»: the folder alone proves nothing"""
    a = pathlib.Path(run) / "adapter"
    try: return (a / "adapter_config.json").stat().st_size > 0 and whole_tensors(a / "adapter_model.safetensors")
    except OSError: return False


def whole(c, loud=True):
    """a checkpoint cut off while it was written is passed over: the one before it is used"""
    try: json.load(open(os.path.join(c, "trainer_state.json"))); ok = all(os.path.getsize(os.path.join(c, f)) > 0 for f in ("optimizer.pt", "scheduler.pt")) and whole_tensors(os.path.join(c, "adapter_model.safetensors"))
    except (OSError, ValueError): ok = False
    if not ok and loud: print("!! an unfinished checkpoint is passed over:", c, flush=True)
    return ok


def drop(d):
    """a folder on Drive: its files are cut to nothing first, because what is deleted there lies in the bin and still counts"""
    d = pathlib.Path(d)
    try:
        for f in d.rglob("*"):
            if f.is_file(): open(f, "wb").close()
    except OSError: pass
    shutil.rmtree(d, ignore_errors=True)


def put(src, dst, tries=1, show=print):
    """machine → Drive. A Drive that does not answer never stops the work: → False, and it is tried again at the next save"""
    src, dst = pathlib.Path(src), pathlib.Path(dst)
    for k in range(tries):
        try:
            if src.is_dir(): t = dst.with_name("yarim-" + dst.name); drop(t); shutil.copytree(src, t, copy_function=shutil.copyfile); drop(dst); os.rename(t, dst)
            else: shutil.copyfile(src, dst)
            return True
        except OSError as e: err = e
        if k < tries - 1: time.sleep(20)
    show("!! Drive did not take %s: %s" % (src.name, str(err)[:120]), flush=True); return False


ckpts = lambda d: sorted(glob.glob(os.path.join(str(d), "checkpoint-*")), key=lambda p: int(p.rsplit("-", 1)[1]))


def make_batch(b, pad, all_logits=False):
    """rows → tensors. A score for every word of the vocabulary (151,936) is made only at the places where an answer is learned: the same loss as with
    scores everywhere, but far less memory (the prompt's places were scored and thrown away)"""
    import torch
    n = max(len(x["input_ids"]) for x in b); fill = lambda k, v: torch.tensor([x[k] + [v] * (n - len(x[k])) for x in b])
    B = {"input_ids": fill("input_ids", pad), "labels": fill("labels", -100), "attention_mask": torch.tensor([[1] * len(x["input_ids"]) + [0] * (n - len(x["input_ids"])) for x in b])}
    if all_logits: return B
    nxt = torch.nn.functional.pad(B["labels"], (0, 1), value=-100)[:, 1:]; keep = nxt != -100
    return {**B, "logits_to_keep": keep, "shift_labels": nxt[keep]}


def lora(A):
    from peft import LoraConfig
    return LoraConfig(r=A.r, lora_alpha=2 * A.r, lora_dropout=0.05, bias="none", task_type="CAUSAL_LM", target_modules=["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"])


def lines(p):
    """the rows of a big file one by one (the training file is 197 MB: as a list it takes about 1 GB)"""
    with open(p, encoding="utf-8") as f:
        for l in f:
            if l.strip(): yield json.loads(l)


def largest(tok, A, n):
    """the n longest rows of the whole training file that fit --max-len, and the n with the longest answers (both by tokens; the longest by letters are looked at)"""
    from itertools import islice
    from heapq import nlargest
    size = lambda r: len(r.get("user") or "") + len(r["output"]) + (400 if r["task"] == "irab" else 0)
    X, _ = build_examples(tok, nlargest(40 * n, lines(A.train_file), key=size) + nlargest(20 * n, lines(A.train_file), key=lambda r: len(r["output"])) + list(islice(lines(A.train_file), 1000)), A); ans = lambda x: sum(l != -100 for l in x["labels"])
    return sorted(X, key=lambda x: -len(x["input_ids"]))[:n], sorted(X, key=lambda x: (-ans(x), -len(x["input_ids"])))[:n], ans


def cmd_memory(A):
    """before anything else: the largest batches of the data, one step forward and back, then answers to the longest questions of the exam; → the batch sizes that fit"""
    import torch, gc
    from accelerate import Accelerator
    from peft import get_peft_model
    if A.threads: torch.set_num_threads(A.threads)
    gpu = torch.cuda.is_available(); tok, model = load_model(A, train=True); model = get_peft_model(model, lora(A)); long, wordy, ans = largest(tok, A, 8); full = torch.cuda.get_device_properties(0).total_memory / 1e9 if gpu else 0
    print("  bellek: verideki en uzun satır %d parça, en uzun cevap %d parça" % (len(long[0]["input_ids"]), ans(wordy[0])), flush=True)
    acc = Accelerator(mixed_precision="fp16" if gpu else "no"); opt = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad], lr=0.0, weight_decay=0.0); model, opt = acc.prepare(model, opt); raw = acc.unwrap_model(model); raw.config.use_cache = False; found = {}
    def trial(name, work):
        """→ GB at the peak, or None: out of memory"""
        gc.collect()
        if gpu: torch.cuda.empty_cache(); torch.cuda.reset_peak_memory_stats()
        try: work(); peak = torch.cuda.max_memory_reserved() / 1e9 if gpu else 0.0
        except torch.cuda.OutOfMemoryError: peak = None
        opt.zero_grad(set_to_none=True); ok = peak is not None and peak <= .92 * full or not gpu
        print("  bellek: %s: %s" % (name, "ölçülemedi (GPU yok), çalıştı" if not gpu else "sığmadı" if peak is None else "en çok %.1f GB / %.1f GB%s" % (peak, full, "" if ok else ", çok sıkışık")), flush=True); return peak, ok
    def step(bs):
        for rows in (long, wordy):
            loss = model(**{k: v.to(acc.device) for k, v in make_batch(rows[:bs], tok.pad_token_id, A.all_logits).items()}).loss; acc.backward(loss)
        opt.step(); opt.zero_grad(set_to_none=True); assert math.isfinite(float(loss.detach().float())), "the loss is not a number"
    for ckpt, bs in ([(True, 8), (True, 4), (True, 2)] if A.qlora else [(False, 1)] if A.small else [(False, 8), (False, 4), (True, 8), (True, 4), (False, 2), (True, 2)]):
        if ckpt: raw.enable_input_require_grads(); raw.gradient_checkpointing_enable()
        else: raw.gradient_checkpointing_disable()
        raw.train(); peak, ok = trial("eğitim, %d satır birden%s" % (bs, ", az bellekli yol" if ckpt else ""), lambda: step(bs))
        if ok: found.update(gc=ckpt, bs=bs, train_gb=peak); break
    raw.gradient_checkpointing_disable(); raw.eval(); raw.config.use_cache = True; tok.padding_side = "left"; P_ = read_jsonl(A.rows); SH = {}
    for x in lines(A.train_file):
        L = SH.setdefault((x["task"], x["form"], x["lang"]), [])
        if len(L) < 2 and len(x["output"]) < 600: L.append(x)
    T = sorted((chat_prompt(tok, r, False, SH.get((r["task"], r.get("form"), r.get("lang")), [])) for r in P_), key=len)[-16:]
    def write(bs):
        e = tok(T[-bs:], return_tensors="pt", padding=True, add_special_tokens=False).to(acc.device)
        with torch.no_grad(): raw.generate(**e, max_new_tokens=A.max_new, min_new_tokens=A.max_new, do_sample=False, pad_token_id=tok.pad_token_id, eos_token_id=tok.eos_token_id)
    for bs in (2,) if A.small else (16, 8, 4, 2):
        peak, ok = trial("cevap yazma, %d soru birden" % bs, lambda: write(bs))
        if ok: found.update(gen_bs=bs, gen_gb=peak); break
    print("memory: " + json.dumps(found), flush=True)


def cmd_train(A):
    import torch
    from peft import get_peft_model
    from transformers import Trainer, TrainingArguments, TrainerCallback
    if A.threads: torch.set_num_threads(A.threads)
    out = pathlib.Path(A.out); out.mkdir(parents=True, exist_ok=True)
    if A.train_file:      # the file is in training order: only the rows of this run are read
        from itertools import islice
        with open(A.train_file, encoding="utf-8") as f: rows = [json.loads(l) for l in islice((l for l in f if l.strip()), A.train_rows or None)]
    else: rows = read_jsonl(os.path.join(A.data, "iarab_train.jsonl"))
    if not A.train_file and A.train_rows and A.train_rows < len(rows): rows = sorted(rows, key=lambda r: sha("v372-LLM|rows|" + r["id"]))[:A.train_rows]
    if A.rules and os.path.exists(os.path.join(A.data, "rules_train.jsonl")): rows += read_jsonl(os.path.join(A.data, "rules_train.jsonl"))
    random.Random(372).shuffle(rows)
    tok, model = load_model(A, train=True)
    X, skipped = build_examples(tok, rows, A)
    ntok = sum(len(x["input_ids"]) for x in X)
    if A.train_file:      # rows of like length side by side (less padding): inside blocks of 64 batches, then the batches are shuffled again
        rng = random.Random(376); X2 = []
        for k in range(0, len(X), 64 * A.bs):
            blk = sorted(X[k:k + 64 * A.bs], key=lambda x: len(x["input_ids"])); bt = [blk[j:j + A.bs] for j in range(0, len(blk), A.bs)]; tail = bt.pop() if len(bt[-1]) < A.bs else None
            rng.shuffle(bt); X2 += [x for b in bt + ([tail] if tail else []) for x in b]
        X = X2
    print("train examples %d (skipped %d longer than %d tokens) · %.2f M tokens a pass" % (len(X), skipped, A.max_len, ntok / 1e6), flush=True)
    model = get_peft_model(model, lora(A)); model.print_trainable_parameters()

    class DS(torch.utils.data.Dataset):
        def __len__(self): return len(X)
        def __getitem__(self, i): return X[i]

    collate = lambda b: make_batch(b, tok.pad_token_id, A.all_logits)

    class Speed(TrainerCallback):   # measured tokens a second and the time left — printed, and kept in RUN/speed.jsonl
        def __init__(self): self.t0 = None; self.s0 = 0
        def on_step_begin(self, args, state, control, **kw):
            if self.t0 is None: self.t0 = time.time(); self.s0 = state.global_step
        def on_step_end(self, args, state, control, **kw):      # a time limit: whatever the speed turns out to be, the run ends with a saved adapter
            if A.max_hours and time.time() - self.t0 > A.max_hours * 3600 and state.global_step < state.max_steps and not control.should_training_stop:
                A.stopped_at = [state.global_step, state.max_steps]; control.should_training_stop = True; print("!! time is up: stopped at step %d of %d" % tuple(A.stopped_at), flush=True)
        def on_log(self, args, state, control, logs=None, **kw):
            if logs and "loss" in logs and (not math.isfinite(float(logs["loss"])) or (float(logs["loss"]) == 0.0 and state.global_step > 1)):
                print("!! the loss is not a number (%s) — the run stops here" % logs["loss"], flush=True); os._exit(3)
            if self.t0 is None or state.global_step <= self.s0: return
            dt = time.time() - self.t0; steps = state.global_step - self.s0; per = dt / steps
            tps = steps * args.per_device_train_batch_size * args.gradient_accumulation_steps * (ntok / max(1, len(X))) / dt
            left = (state.max_steps - state.global_step) * per
            rec = {"step": state.global_step, "of": state.max_steps, "s_per_step": round(per, 2), "tokens_per_s": round(tps), "hours_left": round(left / 3600, 2), **(logs or {})}
            print("  speed:", json.dumps(rec), flush=True)
            try:
                with open(out / "speed.jsonl", "a") as f: f.write(json.dumps(rec) + "\n")
            except OSError: pass

    class Mirror(TrainerCallback):      # training writes on the machine; after each save the checkpoint is copied to Drive, and only the last two stay there
        def on_save(self, args, state, control, **kw):
            n = "checkpoint-%d" % state.global_step
            if not A.mirror or not (out / n).is_dir() or not put(out / n, pathlib.Path(A.mirror) / n): return
            print("saved to Drive: step %d of %d" % (state.global_step, state.max_steps), flush=True)
            for c in ckpts(A.mirror)[:-2]: drop(c)

    gpu = torch.cuda.is_available()
    args = TrainingArguments(output_dir=str(out), per_device_train_batch_size=A.bs, gradient_accumulation_steps=A.accum, learning_rate=A.lr,
                             num_train_epochs=A.epochs, max_steps=A.max_steps if A.max_steps else -1, lr_scheduler_type="cosine", warmup_steps=A.warmup,
                             logging_steps=A.log_every, save_steps=A.save_every, save_total_limit=2, report_to="none", fp16=bool(gpu and (A.qlora or A.fp16)),
                             gradient_checkpointing=bool(A.qlora or A.gc), optim="paged_adamw_8bit" if A.qlora else "adamw_torch", seed=372,
                             dataloader_num_workers=0, logging_nan_inf_filter=False, remove_unused_columns=False, use_cpu=not gpu)
    class InOrder(Trainer):
        def _get_train_sampler(self, *a, **k): return torch.utils.data.SequentialSampler(self.train_dataset)
    tr = (InOrder if A.train_file else Trainer)(model=model, args=args, train_dataset=DS(), data_collator=collate, callbacks=[Speed(), Mirror()])
    if A.mirror:      # after a disconnect the machine is empty: the newest whole checkpoint comes back from Drive
        here = max([int(c.rsplit("-", 1)[1]) for c in ckpts(out) if whole(c, False)] or [0])
        for c in reversed(ckpts(A.mirror)):
            if int(c.rsplit("-", 1)[1]) <= here: break
            if whole(c): shutil.rmtree(out / os.path.basename(c), ignore_errors=True); shutil.copytree(c, out / os.path.basename(c), copy_function=shutil.copyfile); break
    last = [c for c in ckpts(out) if whole(c)]
    print("resuming from", last[-1] if last else "(the start)", flush=True)
    try: tr.train(resume_from_checkpoint=last[-1] if last else None)
    except torch.cuda.OutOfMemoryError as e: print("!! out of GPU memory:", str(e)[:200], flush=True); os._exit(4)
    if gpu: print("most GPU memory used: %.1f GB of %.1f GB" % (torch.cuda.max_memory_reserved() / 1e9, torch.cuda.get_device_properties(0).total_memory / 1e9), flush=True)
    model.save_pretrained(str(out / "adapter")); tok.save_pretrained(str(out / "adapter"))
    (out / "args.json").write_text(json.dumps({k: v for k, v in vars(A).items() if k != "func"}, indent=1))
    with open(out / "log.jsonl", "w") as f:
        for h in tr.state.log_history: f.write(json.dumps(h) + "\n")
    print("adapter →", out / "adapter", flush=True)
    if A.mirror and not put(out / "adapter", pathlib.Path(A.mirror) / "adapter", 4): sys.exit(5)


# ── generate ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────
def cmd_generate(A):
    t00 = time.time(); import torch
    from peft import PeftModel
    if A.threads: torch.set_num_threads(A.threads)
    tok, model = load_model(A, train=False)
    if A.run: model = PeftModel.from_pretrained(model, os.path.join(A.run, "adapter"))
    model.eval(); tok.padding_side = "left"
    rows = read_jsonl(A.rows)
    if A.limit: rows = rows[:A.limit]
    done = set()
    if os.path.exists(A.out): done = {json.loads(l)["id"] for l in open(A.out, encoding="utf-8") if l.strip()}
    todo = [r for r in rows if r["id"] not in done]; print("generate: %d rows (%d already in %s)" % (len(todo), len(done), A.out), flush=True)
    dev = next(model.parameters()).device; SH = {}
    if A.shots:      # worked examples from TRAIN: same task, form and language as the row
        for x in lines(A.shots_from):
            L = SH.setdefault((x["task"], x["form"], x["lang"]), [])
            if len(L) < A.shots and len(x["output"]) < 600: L.append(x)
    shots = lambda r: SH.get((r["task"], r.get("form"), r.get("lang")), [])
    todo.sort(key=lambda r: len(r.get("user") or "") + (300 if r["task"] == "irab" else 0))      # like lengths together
    t0 = time.time()
    with open(A.out, "a", encoding="utf-8") as f:
        for k in range(0, len(todo), A.bs):
            part = todo[k:k + A.bs]; enc = tok([chat_prompt(tok, r, A.with_engine, shots(r)) for r in part], return_tensors="pt", padding=True, add_special_tokens=False).to(dev)
            with torch.no_grad():
                g = model.generate(**enc, max_new_tokens=A.max_new, do_sample=False, pad_token_id=tok.pad_token_id, eos_token_id=tok.eos_token_id)
            for r, seq in zip(part, g[:, enc["input_ids"].shape[1]:]):
                f.write(json.dumps({"id": r["id"], "pred": tok.decode(seq, skip_special_tokens=True).strip()}, ensure_ascii=False) + "\n")
            f.flush()
            if (k // A.bs) % 10 == 0: print("  %d / %d · %.0f s" % (min(k + A.bs, len(todo)), len(todo), time.time() - t0), flush=True)
    print("generate seconds: %.1f · loading: %.1f" % (time.time() - t0, t0 - t00), flush=True)


def cmd_export(A):
    run = pathlib.Path(A.run)
    with zipfile.ZipFile(A.out, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted((run / "adapter").glob("*")): z.write(p, "adapter/" + p.name)
        for n in ("args.json", "log.jsonl", "speed.jsonl"):
            if (run / n).exists(): z.write(run / n, n)
    print("adapter zip →", A.out, "%.1f MB" % (os.path.getsize(A.out) / 1e6))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("train", "generate", "memory"):
        s = sub.add_parser(name); s.add_argument("--data", required=True); s.add_argument("--base", required=True); s.add_argument("--max-hours", type=float, default=0, help="stop and save after so many hours"); s.add_argument("--all-logits", action="store_true", help="scores at every position, as before (only to compare)"); s.add_argument("--revision", help="the exact commit of the base model on the hub"); s.add_argument("--qlora", action="store_true")
        s.add_argument("--with-engine", action="store_true"); s.add_argument("--threads", type=int, default=0)
        s.add_argument("--fp16", action="store_true"); s.add_argument("--gc", action="store_true")
    t = sub.choices["train"]; t.add_argument("--train-file"); t.add_argument("--out", required=True); t.add_argument("--rules", action="store_true"); t.add_argument("--train-rows", type=int, default=0)
    t.add_argument("--epochs", type=float, default=1.0); t.add_argument("--max-steps", type=int, default=0); t.add_argument("--bs", type=int, default=4)
    t.add_argument("--accum", type=int, default=4); t.add_argument("--lr", type=float, default=2e-4); t.add_argument("--r", type=int, default=16)
    t.add_argument("--max-len", type=int, default=512); t.add_argument("--save-every", type=int, default=200); t.add_argument("--log-every", type=int, default=10)
    t.add_argument("--warmup", type=int, default=30); t.add_argument("--mirror", help="a folder on Drive: checkpoints and the adapter are copied there")
    g = sub.choices["generate"]; g.add_argument("--run"); g.add_argument("--rows", required=True); g.add_argument("--out", required=True)
    g.add_argument("--limit", type=int, default=0); g.add_argument("--bs", type=int, default=8); g.add_argument("--max-new", type=int, default=200)
    g.add_argument("--shots", type=int, default=0); g.add_argument("--shots-from")
    m = sub.choices["memory"]; m.add_argument("--train-file", required=True); m.add_argument("--rows", required=True); m.add_argument("--max-len", type=int, default=640); m.add_argument("--max-new", type=int, default=200); m.add_argument("--r", type=int, default=16); m.add_argument("--small", action="store_true", help="only the smallest sizes (rehearsal)")
    e = sub.add_parser("export"); e.add_argument("--run", required=True); e.add_argument("--out", required=True)
    A = ap.parse_args(); {"train": cmd_train, "generate": cmd_generate, "memory": cmd_memory, "export": cmd_export}[A.cmd](A)
