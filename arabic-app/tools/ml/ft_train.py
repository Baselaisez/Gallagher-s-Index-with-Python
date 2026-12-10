# -*- coding: utf-8 -*-
"""ft_train.py — (v371-M) the app's OWN fine-tuned model: a classical-Arabic encoder (CAMeLBERT-CA, Apache-2.0) with two word-level
heads — the case / mood ENDING of each word (8 classes: a u i an un in o -) and its ROLE (the app's role inventory) — trained on the
rows tools/ml/ft_data.py builds. Plain PyTorch + transformers; the same file runs a small pilot on a CPU and the full training on a GPU.

  python tools/ml/ft_train.py train   --work WORK --base BASE --out RUN [options]      # resumable: run the same line again
  python tools/ml/ft_train.py predict --work WORK --base BASE --run RUN --rows WORK/dev.jsonl --out RUN/pred_dev.jsonl

  BASE = a folder holding config.json, vocab.txt and pytorch_model.bin of CAMeL-Lab/bert-base-arabic-camelbert-ca (or that name, to
         let transformers download it — on Colab / Kaggle).
  --sources shelf,quran-roles,owner[,tashkeela]   which training sources are read (the row's "source"); tashkeela is GPL-2.0 —
         a model trained with it is an EXPERIMENT, not a shippable file (CLAUDE.md «Which source decides», «v371-M»).
  --tasks end,role        the heads trained (a row's null label is ignored)
  --role-sources shelf,owner   the sources whose ROLE labels are used (the role corpus outside the stories has its labels from a book
         in copyright: with this option its verses teach the ENDING only, from the Qurʾān's own vowels)
  --freeze N              embeddings and the first N encoder layers are frozen (CPU pilot: 8; GPU: 0)
  --epochs / --max-steps  the budget;  --bs  --lr (encoder)  --lr-head  --max-len (sub-tokens a window holds)
  --repeat owner=3        a source read k times an epoch (the owner's records are few and are the register we serve)
  --cap tashkeela=20000   at most that many rows of a source (seeded choice)
  --save-every N          a checkpoint (the trainable weights + the optimizer) every N steps → RUN/ckpt.pt; a restart continues from it
  --seed 371              python / numpy / torch seeds and the order of every epoch

What is written to RUN: args.json · log.jsonl (a line per evaluation: step, loss, DEV accuracy of the model ALONE by source) ·
ckpt.pt (resume) · model.pt (the best step on DEV: the trainable weights, the heads, the label lists, the name of the base).
The INPUT of the model is always the BARE sentence (no vowels) — what a user types. A word's vector is the mean of its first and last
sub-token; a row longer than a window is read in overlapping windows and each word is taken from the window where it stands deepest.
TEST rows are never read by `train`. The comparison with the engines is tools/ml/ft_eval.py (no torch needed there).
"""
import argparse, collections, hashlib, json, math, os, pathlib, random, sys, time

END = ["a", "u", "i", "an", "un", "in", "o", "-"]
ROLE = ["mubtada", "khabar", "fail", "naib", "maful", "mutlaq", "lah", "maah", "zarf", "ismKana", "khabarKana", "ismInna", "khabarInna",
        "mudafIlayh", "majrur", "nat", "atf", "badal", "hal", "tamyiz", "tawkid", "munada", "mustathna", "noun", "verb", "particle"]


def read_rows(path, sources=None):
    out = []
    with open(path, encoding="utf-8") as f:
        for l in f:
            if not l.strip(): continue
            r = json.loads(l)
            if sources is None or r["source"] in sources: out.append(r)
    return out


class Pieces:
    """word → sub-token ids (cached); a row → windows of whole words"""
    def __init__(self, tok, max_len):
        self.tok = tok; self.max = max_len - 2; self.cache = {}; self.unk = tok.unk_token_id
    def ids(self, w):
        v = self.cache.get(w)
        if v is None:
            v = self.tok.convert_tokens_to_ids(self.tok.tokenize(w)) or [self.unk]
            if len(v) > 24: v = v[:24]
            self.cache[w] = v
        return v
    def windows(self, words):
        """[(a, b)] word spans that fit a window; consecutive spans overlap by about a third so that every word has context on both sides"""
        L = [len(self.ids(w)) for w in words]; n = len(words); out = []; a = 0
        while a < n:
            b = a; s = 0
            while b < n and s + L[b] <= self.max: s += L[b]; b += 1
            if b == a: b = a + 1
            out.append((a, b))
            if b >= n: break
            a = max(a + 1, b - max(1, (b - a) // 3))
        return out
    def owner_window(self, spans, n):
        """for each word, the index of the window in which it stands deepest (farthest from a cut edge)"""
        best = [0] * n; depth = [-1] * n
        for k, (a, b) in enumerate(spans):
            for i in range(a, b):
                d = min(i - a if a > 0 else 10 ** 6, b - 1 - i if b < n else 10 ** 6)
                if d > depth[i]: depth[i] = d; best[i] = k
        return best
    def encode(self, words):
        ids = [self.tok.cls_token_id]; first = []; last = []
        for w in words:
            p = self.ids(w); first.append(len(ids)); ids += p; last.append(len(ids) - 1)
        ids.append(self.tok.sep_token_id)
        return ids, first, last


def make_samples(rows, P, tasks, train=True, role_sources=None):
    """one sample per window: (ids, first, last, end labels, role labels, row index, span, take-mask)"""
    E = {c: i for i, c in enumerate(END)}; R = {c: i for i, c in enumerate(ROLE)}; S = []
    for ri, r in enumerate(rows):
        W = r["words"]
        if not W: continue
        spans = P.windows(W); own = P.owner_window(spans, len(W))
        for k, (a, b) in enumerate(spans):
            ids, first, last = P.encode(W[a:b])
            ye = [E.get(x, -100) if x is not None else -100 for x in r["end"][a:b]]
            yr = [R.get(x, -100) if x is not None else -100 for x in r["role"][a:b]]
            if train and role_sources is not None and r["source"] not in role_sources: yr = [-100] * (b - a)   # this source teaches endings only
            take = [own[i] == k for i in range(a, b)]
            if train:   # a word is trained on once: in the window that owns it
                ye = [y if t else -100 for y, t in zip(ye, take)]; yr = [y if t else -100 for y, t in zip(yr, take)]
            S.append((ids, first, last, ye, yr, ri, (a, b), take))
    return S


def collate(batch, pad, torch):
    n = len(batch); T = max(len(x[0]) for x in batch); Wn = max(len(x[1]) for x in batch)
    ids = torch.full((n, T), pad, dtype=torch.long); att = torch.zeros((n, T), dtype=torch.long)
    first = torch.zeros((n, Wn), dtype=torch.long); last = torch.zeros((n, Wn), dtype=torch.long)
    ye = torch.full((n, Wn), -100, dtype=torch.long); yr = torch.full((n, Wn), -100, dtype=torch.long)
    for i, (x, f, l, e, r, _, _, _) in enumerate(batch):
        ids[i, :len(x)] = torch.tensor(x); att[i, :len(x)] = 1
        first[i, :len(f)] = torch.tensor(f); last[i, :len(l)] = torch.tensor(l); ye[i, :len(e)] = torch.tensor(e); yr[i, :len(r)] = torch.tensor(r)
    return ids, att, first, last, ye, yr


def build_model(base, freeze, tasks, torch):
    from transformers import BertModel
    nn = torch.nn

    class Tagger(nn.Module):
        def __init__(self):
            super().__init__()
            self.bert = BertModel.from_pretrained(base, add_pooling_layer=False)
            H = self.bert.config.hidden_size; self.nfreeze = freeze
            self.drop = nn.Dropout(0.1)
            self.end = nn.Linear(H, len(END)) if "end" in tasks else None
            self.role = nn.Linear(H, len(ROLE)) if "role" in tasks else None
            for p in self.bert.embeddings.parameters(): p.requires_grad = freeze == 0
            for k, layer in enumerate(self.bert.encoder.layer):
                for p in layer.parameters(): p.requires_grad = k >= freeze
        def train(self, mode=True):
            super().train(mode)
            if self.nfreeze:   # the frozen part never drops out
                self.bert.embeddings.eval()
                for layer in self.bert.encoder.layer[:self.nfreeze]: layer.eval()
            return self
        def encode(self, ids, att):
            # the public forward only (no library internals: the same file must run on whatever transformers a GPU notebook has). A frozen
            # layer costs no backward pass: its weights and its input ask for no gradient, so autograd records nothing below the first trained layer.
            return self.bert(input_ids=ids, attention_mask=att).last_hidden_state
        def forward(self, ids, att, first, last):
            h = self.encode(ids, att); idx = lambda t: t.unsqueeze(-1).expand(-1, -1, h.size(-1))
            w = self.drop((h.gather(1, idx(first)) + h.gather(1, idx(last))) * 0.5)
            return (self.end(w) if self.end is not None else None), (self.role(w) if self.role is not None else None)
        def trainable_state(self):
            keep = {n for n, p in self.named_parameters() if p.requires_grad}
            return {k: v for k, v in self.state_dict().items() if k in keep}
    return Tagger()


def batches(samples, bs, seed=None):
    """length-bucketed batches; seeded order (None = by length, for inference)"""
    idx = list(range(len(samples)))
    if seed is None: idx.sort(key=lambda i: len(samples[i][0])); return [idx[i:i + bs] for i in range(0, len(idx), bs)]
    rnd = random.Random(seed); rnd.shuffle(idx); out = []
    for i in range(0, len(idx), bs * 50):
        chunk = sorted(idx[i:i + bs * 50], key=lambda j: len(samples[j][0])); bb = [chunk[j:j + bs] for j in range(0, len(chunk), bs)]; rnd.shuffle(bb); out += bb
    return out


def infer(model, samples, rows, bs, pad, device, torch, amp=False):
    """→ per row: end probabilities [[8] per word], role probabilities [[26] per word] (None for a head not trained)"""
    model.eval(); nE = [None] * len(rows); nR = [None] * len(rows)
    for ri, r in enumerate(rows): nE[ri] = [None] * len(r["words"]); nR[ri] = [None] * len(r["words"])
    with torch.no_grad():
        for b in batches(samples, bs):
            batch = [samples[i] for i in b]; ids, att, first, last, _, _ = collate(batch, pad, torch)
            with torch.autocast(device_type=device.type, enabled=amp):
                le, lr = model(ids.to(device), att.to(device), first.to(device), last.to(device))
            pe = le.float().softmax(-1).cpu() if le is not None else None; pr = lr.float().softmax(-1).cpu() if lr is not None else None
            for i, (_, f, _, _, _, ri, (a, _), take) in enumerate(batch):
                for j, t in enumerate(take):
                    if not t: continue
                    if pe is not None: nE[ri][a + j] = pe[i, j].tolist()
                    if pr is not None: nR[ri][a + j] = pr[i, j].tolist()
    return nE, nR


def dev_scores(rows, pE, pR):
    """the model ALONE on DEV: accuracy of the top class, by source"""
    c = collections.defaultdict(lambda: [0, 0, 0, 0])
    for r, pe, pr in zip(rows, pE, pR):
        for k in (r["source"], "ALL"):
            for i in range(len(r["words"])):
                if r["end"][i] is not None and pe[i] is not None: c[k][1] += 1; c[k][0] += END[max(range(len(END)), key=lambda j: pe[i][j])] == r["end"][i]
                if r["role"][i] is not None and pr[i] is not None and r["role"][i] in ROLE: c[k][3] += 1; c[k][2] += ROLE[max(range(len(ROLE)), key=lambda j: pr[i][j])] == r["role"][i]
    return {k: {"end": [v[0], v[1]], "role": [v[2], v[3]]} for k, v in sorted(c.items())}


def load_run(run, base, torch, device):
    m = torch.load(os.path.join(run, "model.pt"), map_location="cpu", weights_only=True)
    model = build_model(base, m["freeze"], m["tasks"], torch); miss = model.load_state_dict({k: v.float() for k, v in m["state"].items()}, strict=False)
    assert not miss.unexpected_keys, miss.unexpected_keys
    return model.to(device), m


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["train", "predict"])
    ap.add_argument("--work", required=True); ap.add_argument("--base", required=True); ap.add_argument("--out"); ap.add_argument("--run"); ap.add_argument("--rows")
    ap.add_argument("--sources", default="shelf,quran-roles,owner"); ap.add_argument("--tasks", default="end,role"); ap.add_argument("--freeze", type=int, default=0)
    ap.add_argument("--epochs", type=float, default=3); ap.add_argument("--max-steps", type=int, default=0); ap.add_argument("--bs", type=int, default=32)
    ap.add_argument("--lr", type=float, default=5e-5); ap.add_argument("--lr-head", type=float, default=1e-3); ap.add_argument("--max-len", type=int, default=128)
    ap.add_argument("--role-sources", default="", help="the sources whose ROLE labels are trained on (default: every source read)")
    ap.add_argument("--repeat", default="owner=3"); ap.add_argument("--cap", default=""); ap.add_argument("--role-weight", type=float, default=0.5)
    ap.add_argument("--save-every", type=int, default=200); ap.add_argument("--eval-every", type=int, default=0, help="0 = at the end of each epoch")
    ap.add_argument("--dev-cap", type=int, default=0, help="rows of each DEV source read at an evaluation during training (0 = all)")
    ap.add_argument("--seed", type=int, default=371); ap.add_argument("--threads", type=int, default=0); ap.add_argument("--device", default="auto"); ap.add_argument("--half", action="store_true", help="save model.pt in half precision")
    A = ap.parse_args()
    import numpy as np, torch
    from transformers import BertTokenizer
    if A.threads: torch.set_num_threads(A.threads)
    device = torch.device(("cuda" if torch.cuda.is_available() else "cpu") if A.device == "auto" else A.device); amp = device.type == "cuda"
    tok = BertTokenizer.from_pretrained(A.base, do_lower_case=False); P = Pieces(tok, A.max_len); pad = tok.pad_token_id

    if A.cmd == "predict":
        model, m = load_run(A.run, A.base, torch, device); rows = read_rows(A.rows); S = make_samples(rows, P, m["tasks"], train=False)
        t0 = time.time(); pE, pR = infer(model, S, rows, A.bs, pad, device, torch, amp); dt = time.time() - t0
        with open(A.out, "w", encoding="utf-8") as o:
            for r, pe, pr in zip(rows, pE, pR):
                o.write(json.dumps({"id": r["id"], "end": [[round(x, 4) for x in p] if p else None for p in pe], "role": [[round(x, 4) for x in p] if p else None for p in pr]}) + "\n")
        print("predicted %d rows / %d words in %.1f s (%.1f ms a row) → %s" % (len(rows), sum(len(r["words"]) for r in rows), dt, 1000 * dt / max(1, len(rows)), A.out)); return

    tasks = A.tasks.split(","); out = pathlib.Path(A.out); out.mkdir(parents=True, exist_ok=True)
    random.seed(A.seed); np.random.seed(A.seed); torch.manual_seed(A.seed)
    srcs = set(A.sources.split(",")); rows = read_rows(os.path.join(A.work, "train.jsonl"), srcs)
    assert all(r["split"] == "train" for r in rows), "a row that is not TRAIN is in train.jsonl"
    cap = dict(x.split("=") for x in A.cap.split(",") if x); rep = dict(x.split("=") for x in A.repeat.split(",") if x)
    by = collections.defaultdict(list)
    for r in rows: by[r["source"]].append(r)
    rows = []
    for s in sorted(by):
        L = by[s]
        if s in cap and len(L) > int(cap[s]): random.Random(A.seed).shuffle(L); L = L[:int(cap[s])]
        rows += L * int(rep.get(s, 1))
    dev = read_rows(os.path.join(A.work, "dev.jsonl"))
    if A.dev_cap:
        seen = collections.Counter(); d2 = []
        for r in sorted(dev, key=lambda r: hashlib.sha1(r["id"].encode()).hexdigest()):
            if seen[r["source"]] < A.dev_cap: seen[r["source"]] += 1; d2.append(r)
        devq = d2
    else: devq = dev
    S = make_samples(rows, P, tasks, train=True, role_sources=set(A.role_sources.split(",")) if A.role_sources else None); SD = make_samples(devq, P, tasks, train=False)
    model = build_model(A.base, A.freeze, tasks, torch).to(device)
    enc = [p for n, p in model.named_parameters() if p.requires_grad and n.startswith("bert.")]; head = [p for n, p in model.named_parameters() if p.requires_grad and not n.startswith("bert.")]
    opt = torch.optim.AdamW([{"params": enc, "lr": A.lr}, {"params": head, "lr": A.lr_head}], weight_decay=0.01)
    per_epoch = math.ceil(len(S) / A.bs); total = A.max_steps or int(per_epoch * A.epochs); warm = max(1, int(0.06 * total))
    sched = torch.optim.lr_scheduler.LambdaLR(opt, lambda s: (s + 1) / warm if s < warm else max(0.0, (total - s) / max(1, total - warm)))
    scaler = torch.amp.GradScaler(enabled=amp); step = 0; best = (-1.0, 0); ck = out / "ckpt.pt"
    meta = {"args": vars(A), "train_rows": len(rows), "windows": len(S), "by_source": {s: len(by[s]) for s in sorted(by)}, "steps_per_epoch": per_epoch, "total_steps": total,
            "trainable_params": sum(p.numel() for p in enc + head), "torch": torch.__version__, "device": str(device)}
    if ck.exists():
        c = torch.load(ck, map_location="cpu", weights_only=True); model.load_state_dict(c["state"], strict=False); opt.load_state_dict(c["opt"]); sched.load_state_dict(c["sched"])
        step = c["step"]; best = tuple(c["best"]); print("resumed at step %d (best DEV %.4f at %d)" % (step, best[0], best[1]), flush=True)
    else: (out / "args.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1))
    print(json.dumps({k: v for k, v in meta.items() if k != "args"}), flush=True)
    lossf = torch.nn.CrossEntropyLoss(ignore_index=-100); log = open(out / "log.jsonl", "a", encoding="utf-8")

    def save_ckpt():
        tmp = str(ck) + ".tmp"; torch.save({"state": model.trainable_state(), "opt": opt.state_dict(), "sched": sched.state_dict(), "step": step, "best": list(best)}, tmp); os.replace(tmp, ck)

    def evaluate(loss_avg):
        nonlocal best
        t = time.time(); pE, pR = infer(model, SD, devq, A.bs * 2, pad, device, torch, amp); sc = dev_scores(devq, pE, pR); model.train()
        e = sc["ALL"]["end"]; r = sc["ALL"]["role"]; key = (e[0] / max(1, e[1]) if "end" in tasks else r[0] / max(1, r[1]))
        # the step kept = the best MACRO ending accuracy over the DEV sources (each register counts once)
        parts = [v["end"][0] / v["end"][1] for k, v in sc.items() if k != "ALL" and v["end"][1]] if "end" in tasks else [v["role"][0] / v["role"][1] for k, v in sc.items() if k != "ALL" and v["role"][1]]
        key = sum(parts) / max(1, len(parts))
        rec = {"step": step, "epoch": round(step / per_epoch, 3), "loss": round(loss_avg, 4), "dev_macro": round(key, 5), "dev": sc, "eval_s": round(time.time() - t, 1), "time": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
        log.write(json.dumps(rec) + "\n"); log.flush(); print(json.dumps(rec), flush=True)
        if key > best[0]:
            best = (key, step); st = model.trainable_state()
            if A.half: st = {k: v.half() for k, v in st.items()}
            tmp = str(out / "model.pt") + ".tmp"; torch.save({"state": st, "freeze": A.freeze, "tasks": tasks, "end": END, "role": ROLE, "base": "CAMeL-Lab/bert-base-arabic-camelbert-ca", "max_len": A.max_len, "step": step, "dev_macro": key, "sources": sorted(srcs)}, tmp); os.replace(tmp, out / "model.pt")

    model.train(); t0 = time.time(); run_loss = 0.0; run_n = 0; ev = A.eval_every or per_epoch
    while step < total:
        ep = step // per_epoch; order = batches(S, A.bs, seed=A.seed * 1000 + ep)
        for b in order[step - ep * per_epoch:]:
            ids, att, first, last, ye, yr = (x.to(device) for x in collate([S[i] for i in b], pad, torch))
            with torch.autocast(device_type=device.type, enabled=amp):
                le, lr = model(ids, att, first, last); loss = 0.0
                if le is not None and (ye != -100).any(): loss = loss + lossf(le.float().view(-1, len(END)), ye.view(-1))
                if lr is not None and (yr != -100).any(): loss = loss + A.role_weight * lossf(lr.float().view(-1, len(ROLE)), yr.view(-1))
            if not torch.is_tensor(loss): step += 1; sched.step(); continue
            opt.zero_grad(set_to_none=True); scaler.scale(loss).backward(); scaler.unscale_(opt); torch.nn.utils.clip_grad_norm_(enc + head, 1.0); scaler.step(opt); scaler.update(); sched.step()
            step += 1; run_loss += loss.item(); run_n += 1
            if step % 20 == 0: print("step %d / %d  loss %.4f  %.2f s/step  lr %.2e" % (step, total, run_loss / run_n, (time.time() - t0) / run_n, sched.get_last_lr()[0]), flush=True)
            if step % ev == 0 or step == total: evaluate(run_loss / max(1, run_n)); run_loss = 0.0; run_n = 0; t0 = time.time(); save_ckpt()
            elif step % A.save_every == 0: save_ckpt()
            if step >= total: break
    print("done: best DEV macro %.4f at step %d → %s" % (best[0], best[1], out / "model.pt"))


if __name__ == "__main__": main()
