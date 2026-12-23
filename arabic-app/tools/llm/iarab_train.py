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
import re, argparse, glob, hashlib, json, math, os, pathlib, random, sys, time, zipfile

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


def cmd_train(A):
    import torch
    from peft import LoraConfig, get_peft_model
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
    lcfg = LoraConfig(r=A.r, lora_alpha=2 * A.r, lora_dropout=0.05, bias="none", task_type="CAUSAL_LM",
                      target_modules=["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"])
    model = get_peft_model(model, lcfg); model.print_trainable_parameters()

    class DS(torch.utils.data.Dataset):
        def __len__(self): return len(X)
        def __getitem__(self, i): return X[i]

    big = [1] * A.accum
    def collate(b):
        n = max(len(x["input_ids"]) for x in b); pad = tok.pad_token_id
        if A.probe and big: big.pop(); n = A.max_len      # the quick proof: the first step is as large as the largest the training can meet, so that memory runs out here or not at all
        ids = [x["input_ids"] + [pad] * (n - len(x["input_ids"])) for x in b]
        lab = [x["labels"] + [-100] * (n - len(x["labels"])) for x in b]
        att = [[1] * len(x["input_ids"]) + [0] * (n - len(x["input_ids"])) for x in b]
        return {"input_ids": torch.tensor(ids), "labels": torch.tensor(lab), "attention_mask": torch.tensor(att)}

    class Speed(TrainerCallback):   # measured tokens a second and the time left — printed, and kept in RUN/speed.jsonl
        def __init__(self): self.t0 = None; self.s0 = 0
        def on_step_begin(self, args, state, control, **kw):
            if self.t0 is None or (A.probe and state.global_step == 1): self.t0 = time.time(); self.s0 = state.global_step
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
            with open(out / "speed.jsonl", "a") as f: f.write(json.dumps(rec) + "\n")

    gpu = torch.cuda.is_available()
    args = TrainingArguments(output_dir=str(out), per_device_train_batch_size=A.bs, gradient_accumulation_steps=A.accum, learning_rate=A.lr,
                             num_train_epochs=A.epochs, max_steps=A.max_steps if A.max_steps else -1, lr_scheduler_type="cosine", warmup_steps=A.warmup,
                             logging_steps=A.log_every, save_steps=A.save_every, save_total_limit=2, report_to="none", fp16=bool(gpu and (A.qlora or A.fp16)),
                             gradient_checkpointing=bool(A.qlora or A.gc), optim="paged_adamw_8bit" if A.qlora else "adamw_torch", seed=372,
                             dataloader_num_workers=0, logging_nan_inf_filter=False, remove_unused_columns=False, use_cpu=not gpu)
    class InOrder(Trainer):
        def _get_train_sampler(self, *a, **k): return torch.utils.data.SequentialSampler(self.train_dataset)
    tr = (InOrder if A.train_file else Trainer)(model=model, args=args, train_dataset=DS(), data_collator=collate, callbacks=[Speed()])
    def whole(c):      # (v376-LLM) a checkpoint cut off while Drive was writing it is passed over: the one before it is used
        try: json.load(open(os.path.join(c, "trainer_state.json"))); return all(os.path.getsize(os.path.join(c, f)) > 0 for f in ("optimizer.pt", "scheduler.pt", "adapter_model.safetensors"))
        except (OSError, ValueError): print("!! an unfinished checkpoint is passed over:", c, flush=True); return False
    last = [c for c in sorted(glob.glob(str(out / "checkpoint-*")), key=lambda p: int(p.rsplit("-", 1)[1])) if whole(c)]
    print("resuming from", last[-1] if last else "(the start)", flush=True)
    try: tr.train(resume_from_checkpoint=last[-1] if last else None)
    except torch.cuda.OutOfMemoryError as e: print("!! out of GPU memory:", str(e)[:200], flush=True); os._exit(4)
    if gpu: print("most GPU memory used: %.1f GB of %.1f GB" % (torch.cuda.max_memory_reserved() / 1e9, torch.cuda.get_device_properties(0).total_memory / 1e9), flush=True)
    model.save_pretrained(str(out / "adapter")); tok.save_pretrained(str(out / "adapter"))
    (out / "args.json").write_text(json.dumps({k: v for k, v in vars(A).items() if k != "func"}, indent=1))
    with open(out / "log.jsonl", "w") as f:
        for h in tr.state.log_history: f.write(json.dumps(h) + "\n")
    print("adapter →", out / "adapter", flush=True)


# ── generate ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────
def cmd_generate(A):
    import torch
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
    dev = next(model.parameters()).device; t0 = time.time(); SH = {}
    if A.shots:      # worked examples from TRAIN: same task, form and language as the row
        for x in read_jsonl(A.shots_from):
            L = SH.setdefault((x["task"], x["form"], x["lang"]), [])
            if len(L) < A.shots and len(x["output"]) < 600: L.append(x)
    shots = lambda r: SH.get((r["task"], r.get("form"), r.get("lang")), [])
    todo.sort(key=lambda r: len(r.get("user") or "") + (300 if r["task"] == "irab" else 0))      # like lengths together
    with open(A.out, "a", encoding="utf-8") as f:
        for k in range(0, len(todo), A.bs):
            part = todo[k:k + A.bs]; enc = tok([chat_prompt(tok, r, A.with_engine, shots(r)) for r in part], return_tensors="pt", padding=True, add_special_tokens=False).to(dev)
            with torch.no_grad():
                g = model.generate(**enc, max_new_tokens=A.max_new, do_sample=False, pad_token_id=tok.pad_token_id, eos_token_id=tok.eos_token_id)
            for r, seq in zip(part, g[:, enc["input_ids"].shape[1]:]):
                f.write(json.dumps({"id": r["id"], "pred": tok.decode(seq, skip_special_tokens=True).strip()}, ensure_ascii=False) + "\n")
            f.flush()
            if (k // A.bs) % 10 == 0: print("  %d / %d · %.0f s" % (min(k + A.bs, len(todo)), len(todo), time.time() - t0), flush=True)


def cmd_export(A):
    run = pathlib.Path(A.run)
    with zipfile.ZipFile(A.out, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted((run / "adapter").glob("*")): z.write(p, "adapter/" + p.name)
        for n in ("args.json", "log.jsonl", "speed.jsonl"):
            if (run / n).exists(): z.write(run / n, n)
    print("adapter zip →", A.out, "%.1f MB" % (os.path.getsize(A.out) / 1e6))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("train", "generate"):
        s = sub.add_parser(name); s.add_argument("--data", required=True); s.add_argument("--base", required=True); s.add_argument("--max-hours", type=float, default=0, help="stop and save after so many hours"); s.add_argument("--probe", action="store_true", help="pad the first step to --max-len (memory test); that step is not in the speed"); s.add_argument("--revision", help="the exact commit of the base model on the hub"); s.add_argument("--qlora", action="store_true")
        s.add_argument("--with-engine", action="store_true"); s.add_argument("--threads", type=int, default=0)
        s.add_argument("--fp16", action="store_true"); s.add_argument("--gc", action="store_true")
    t = sub.choices["train"]; t.add_argument("--train-file"); t.add_argument("--out", required=True); t.add_argument("--rules", action="store_true"); t.add_argument("--train-rows", type=int, default=0)
    t.add_argument("--epochs", type=float, default=1.0); t.add_argument("--max-steps", type=int, default=0); t.add_argument("--bs", type=int, default=4)
    t.add_argument("--accum", type=int, default=4); t.add_argument("--lr", type=float, default=2e-4); t.add_argument("--r", type=int, default=16)
    t.add_argument("--max-len", type=int, default=512); t.add_argument("--save-every", type=int, default=200); t.add_argument("--log-every", type=int, default=10)
    t.add_argument("--warmup", type=int, default=30)
    g = sub.choices["generate"]; g.add_argument("--run"); g.add_argument("--rows", required=True); g.add_argument("--out", required=True)
    g.add_argument("--limit", type=int, default=0); g.add_argument("--bs", type=int, default=8); g.add_argument("--max-new", type=int, default=200)
    g.add_argument("--shots", type=int, default=0); g.add_argument("--shots-from")
    e = sub.add_parser("export"); e.add_argument("--run", required=True); e.add_argument("--out", required=True)
    A = ap.parse_args(); {"train": cmd_train, "generate": cmd_generate, "export": cmd_export}[A.cmd](A)
