# -*- coding: utf-8 -*-
"""ft_train.py — the app's OWN fine-tuned model: a classical-Arabic encoder (CAMeLBERT-CA, Apache-2.0) with word-level heads, trained on
the rows tools/ml/ft_data.py builds. Plain PyTorch + transformers; the same file runs a small proof on a CPU and the full training on a GPU.
(v371-M: two heads, ending and role. v372-FT, round 2: + the CASE head and the per-letter DIACRITIC head, masked multi-task; the fixes of
the round-1 review; the checkpoint choice by a pre-registered weighted macro; seeds. Calibration: tools/ml/ft_calib.py; students:
tools/ml/ft_distill.py; the notebooks: tools/ml/colab/.)

  python tools/ml/ft_train.py train   --work WORK --base BASE --out RUN [options]      # resumable: run the same line again
  python tools/ml/ft_train.py predict --work WORK --base BASE --run RUN --rows WORK/dev.jsonl --out RUN/pred_dev.jsonl
  python tools/ml/ft_train.py seeds   --runs RUN_A,RUN_B,RUN_C --out DIR              # mean ± sd per DEV source and head; the run kept

  BASE = a folder holding config.json, vocab.txt and pytorch_model.bin of CAMeL-Lab/bert-base-arabic-camelbert-ca (or that name, to let
         transformers download it — on Colab). model.pt records the BASE it was trained from (v372: was a fixed name).

THE HEADS (--tasks, default end,role,case,diac; a null label is ignored — every head is MASKED where its label is missing):
  end   the mark in the case / mood slot (8 classes: a u i an un in o -)        — a word vector (mean of its first and last sub-token)
  role  the app's role inventory (26)                                           — the word vector
  case  marfu mansub majrur majzum mabni mabni:<place> (9)                      — the word vector
  diac  one class per LETTER (18: - a u i o an un in S Sa Su Si San Sun Sin e ae Sae — shadda «S», dagger alif «e»): each letter's
        embedding + its position + the sub-token that holds it + the word vector, three residual 1-D convolutions over the word's letters
        (kernel 3) → the class. It lets the model choose a whole vowelled word (فَعَلَ / فُعِلَ, عِلْم / عَلَم), not only its ending.
WHO TEACHES WHAT: a v372 row carries «teach» (ft_data.py: the role corpus teaches end + diac only — its role / case labels come from a book
  in copyright); a v371 row without it: end + diac from every source, role from --role-sources, case from shelf,owner (--case-sources).
  --role-sources / --case-sources, when given, narrow a v372 row too.

THE CHECKPOINT KEPT (pre-registered, v372 R1; written in args.json): at every evaluation, key = Σ_h w_h · macro_h / Σ_h w_h over the trained
  heads that have DEV labels, macro_h = the mean over the DEV sources holding labels of h of the model's accuracy alone there (end / role /
  case: the word's top class; diac: the WHOLE word — every labelled letter right, in the key space where sukūn = no mark and the dagger alif
  = fatḥa, as the whole-word comparison of ft_eval.py reads them). w = --select (default end=1,role=0.5,case=0.25,diac=0.5). The best key
  is kept; a tie keeps the earlier step.

THE FIXES OF ROUND 1 (v372): the base's name is the one trained (was fixed text); the checkpoint holds the GradScaler and every RNG state
  (python, numpy, torch, CUDA) and the position in the epoch, so a resumed run continues the same run; a batch without a label makes no
  optimizer step and no scheduler step (windows with no label are left out of training; a batch that still has none is skipped and
  counted); the step kept weighs every trained head (R1 above).

Other options: --freeze N (embeddings + first N layers frozen: CPU 8, GPU 0) · --epochs / --max-steps · --bs · --lr (encoder) · --lr-head ·
  --max-len (sub-tokens a window holds) · --repeat owner=3 · --cap SRC=N · --weights end=1,role=0.5,case=0.5,diac=0.5 (loss weights) ·
  --save-every N · --eval-every N (0 = each epoch) · --dev-cap N · --seed · --init-from RUN (start from a run's model.pt) · --half.
What is written to RUN: args.json · log.jsonl (one line per evaluation: step, loss, DEV accuracy of the model ALONE by source and head, the
key) · ckpt.pt (resume) · model.pt (the kept step: the trainable weights, the heads, the label lists, the base, the arch).
The INPUT is always the BARE sentence (no vowels) — what a user types. A row longer than a window is read in overlapping windows and each
word is taken from the window where it stands deepest. TEST rows: `train` refuses them; `predict` reads them only with --final-test.
"""
import argparse, collections, hashlib, json, math, os, pathlib, random, sys, time
os.environ.setdefault("HF_HUB_DISABLE_XET", "1")   # the hub's plain download (the Xet store is not reachable from every network); before any hub import

END = ["a", "u", "i", "an", "un", "in", "o", "-"]
ROLE = ["mubtada", "khabar", "fail", "naib", "maful", "mutlaq", "lah", "maah", "zarf", "ismKana", "khabarKana", "ismInna", "khabarInna",
        "mudafIlayh", "majrur", "nat", "atf", "badal", "hal", "tamyiz", "tawkid", "munada", "mustathna", "noun", "verb", "particle"]
CASE = ["marfu", "mansub", "majrur", "majzum", "mabni", "mabni:marfu", "mabni:mansub", "mabni:majrur", "mabni:majzum"]
DIAC = ["-", "a", "u", "i", "o", "an", "un", "in", "S", "Sa", "Su", "Si", "San", "Sun", "Sin", "e", "ae", "Sae"]
DKEY = {"o": "-", "e": "a", "ae": "a", "Sae": "Sa"}          # the whole-word comparison's dress: sukūn = no mark, dagger alif = fatḥa
DKEYI = [DIAC.index(DKEY.get(c, c)) for c in DIAC]
LABELS = {"end": END, "role": ROLE, "case": CASE, "diac": DIAC}
HEADS = ["end", "role", "case", "diac"]
CHARS = [chr(c) for c in range(0x621, 0x63B)] + [chr(c) for c in range(0x641, 0x64B)]   # the letters a bare word can hold (ft_data.clean)
CHAR_ID = {c: i + 2 for i, c in enumerate(CHARS)}                                         # 0 = padding, 1 = another sign
MAXC = 20                                                                                  # letters of a word the diac head reads
MAXP = 24                                                                                  # sub-tokens of a word kept
SELECT = "end=1,role=0.5,case=0.25,diac=0.5"


def ensure_base(base):
    """a local folder with config.json, vocab.txt and model.safetensors: a hub name is downloaded once to ./base_<name>; the hub's file of
    CAMeLBERT-CA is a pre-zip pickle that transformers 5 refuses under weights_only, so its encoder is re-saved as safetensors (the official
    repository's own weights, read once with weights_only=False; the masked-LM head is not kept)"""
    if os.path.isdir(base) and os.path.exists(os.path.join(base, "model.safetensors")): return base
    import torch
    if not os.path.isdir(base):
        from huggingface_hub import snapshot_download
        local = "base_" + base.replace("/", "_")
        base = snapshot_download(base, local_dir=local, allow_patterns=["config.json", "vocab.txt", "tokenizer_config.json", "special_tokens_map.json", "*.safetensors", "pytorch_model.bin"])
    if not os.path.exists(os.path.join(base, "model.safetensors")):
        from safetensors.torch import save_file
        sd = torch.load(os.path.join(base, "pytorch_model.bin"), map_location="cpu", weights_only=False)
        save_file({k: v.clone().contiguous() for k, v in sd.items() if not k.startswith("cls.")}, os.path.join(base, "model.safetensors"), metadata={"format": "pt"})
    return base


def read_rows(path, sources=None):
    out = []
    with open(path, encoding="utf-8") as f:
        for l in f:
            if not l.strip(): continue
            r = json.loads(l)
            if sources is None or r["source"] in sources: out.append(r)
    return out


def wordpiece(word, vocab, unk="[UNK]", max_chars=100):
    """BERT's WordPiece on ONE bare word (greedy longest match, «##» on a continuation) — the reference the web runtime
    (tools/ml/web/ft_web.js) ports; equal to transformers' BertTokenizer on the letters-only words this model reads (checked)"""
    if len(word) > max_chars: return [unk]
    out = []; a = 0
    while a < len(word):
        b = len(word); cur = None
        while a < b:
            s = word[a:b] if a == 0 else "##" + word[a:b]
            if s in vocab: cur = s; break
            b -= 1
        if cur is None: return [unk]
        out.append(cur); a = b
    return out


def char_map(pieces, w, unk="[UNK]"):
    """the piece (index in the word's pieces) that holds each letter of w; every letter → 0 when the pieces do not spell the word"""
    txt = [p[2:] if p.startswith("##") else p for p in pieces]
    if not txt or pieces == [unk] or not w.startswith("".join(txt)): return [0] * len(w)
    m = [k for k, t in enumerate(txt) for _ in t]
    return m + [len(txt) - 1] * (len(w) - len(m))


class Pieces:
    """word → sub-token ids and the sub-token that holds each letter (cached); a row → windows of whole words"""
    def __init__(self, tok, max_len):
        self.tok = tok; self.max = max_len - 2; self.cache = {}; self.unk = tok.unk_token_id
    def word(self, w):
        v = self.cache.get(w)
        if v is None:
            ps = self.tok.tokenize(w)[:MAXP]; ids = self.tok.convert_tokens_to_ids(ps) or [self.unk]
            v = (ids, char_map(ps, w)[:MAXC], [CHAR_ID.get(c, 1) for c in w[:MAXC]]); self.cache[w] = v
        return v
    def ids(self, w): return self.word(w)[0]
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
        """→ ids, first, last (sub-token index of each word's first and last piece), chars (letter ids per word), ctok (the absolute
        sub-token index of each letter's piece)"""
        ids = [self.tok.cls_token_id]; first = []; last = []; chars = []; ctok = []
        for w in words:
            p, cmap, cid = self.word(w); first.append(len(ids)); ctok.append([len(ids) + k for k in cmap]); chars.append(cid); ids += p; last.append(len(ids) - 1)
        ids.append(self.tok.sep_token_id)
        return ids, first, last, chars, ctok


def row_heads(r, tasks, role_sources=None, case_sources=None):
    """the heads a TRAIN row may teach"""
    if "teach" in r: h = set(r["teach"])
    else:
        h = {"end", "diac"}
        if role_sources is None or r["source"] in role_sources: h.add("role")
        if r["source"] in (case_sources or {"shelf", "owner"}): h.add("case")
    if role_sources is not None and r["source"] not in role_sources: h.discard("role")
    if case_sources is not None and r["source"] not in case_sources: h.discard("case")
    return h & set(tasks)


def labels_of(r, h, n): return r.get(h) or [None] * n


def make_samples(rows, P, tasks, train=True, role_sources=None, case_sources=None):
    """one sample per window: dict(ids, first, last, chars, ctok, y={head: labels}, ri, span, take). Training leaves out a window none of
    whose words carries a label it may teach (v372: such a window made a step without an update)"""
    IX = {h: {c: i for i, c in enumerate(LABELS[h])} for h in HEADS}; S = []; dropped = 0
    for ri, r in enumerate(rows):
        W = r["words"]
        if not W: continue
        spans = P.windows(W); own = P.owner_window(spans, len(W)); teach = row_heads(r, tasks, role_sources, case_sources) if train else set(tasks)
        for k, (a, b) in enumerate(spans):
            ids, first, last, chars, ctok = P.encode(W[a:b]); take = [own[i] == k for i in range(a, b)]; y = {}
            for h in ("end", "role", "case"):
                if h not in tasks: continue
                y[h] = [IX[h].get(x, -100) if (x is not None and h in teach) else -100 for x in labels_of(r, h, len(W))[a:b]]
            if "diac" in tasks:
                lab = labels_of(r, "diac", len(W)); y["diac"] = []
                for i in range(a, b):
                    d = (lab[i] if "diac" in teach else None) or [None] * len(W[i])
                    if len(d) != len(W[i]): d = [None] * len(W[i])   # (v373) marks that do not line up with the letters are no label
                    y["diac"].append([IX["diac"].get(x, -100) if x is not None else -100 for x in d[:MAXC]])
            if train:   # a word is trained on once: in the window that owns it
                for h in y: y[h] = [(v if t else (-100 if h != "diac" else [-100] * len(v))) for v, t in zip(y[h], take)]
                has = any(v != -100 for h in ("end", "role", "case") if h in y for v in y[h]) or any(x != -100 for v in y.get("diac", []) for x in v)
                if not has: dropped += 1; continue
            S.append({"ids": ids, "first": first, "last": last, "chars": chars, "ctok": ctok, "y": y, "ri": ri, "span": (a, b), "take": take})
    make_samples.dropped = dropped
    return S


def collate(batch, pad, torch, tasks):
    n = len(batch); T = max(len(x["ids"]) for x in batch); Wn = max(len(x["first"]) for x in batch)
    C = max(1, max((len(c) for x in batch for c in x["chars"]), default=1))
    ids = torch.full((n, T), pad, dtype=torch.long); att = torch.zeros((n, T), dtype=torch.long)
    first = torch.zeros((n, Wn), dtype=torch.long); last = torch.zeros((n, Wn), dtype=torch.long)
    chars = torch.zeros((n, Wn, C), dtype=torch.long); ctok = torch.zeros((n, Wn, C), dtype=torch.long)
    y = {h: torch.full((n, Wn), -100, dtype=torch.long) for h in ("end", "role", "case") if h in tasks}
    if "diac" in tasks: y["diac"] = torch.full((n, Wn, C), -100, dtype=torch.long)
    for i, x in enumerate(batch):
        ids[i, :len(x["ids"])] = torch.tensor(x["ids"]); att[i, :len(x["ids"])] = 1
        first[i, :len(x["first"])] = torch.tensor(x["first"]); last[i, :len(x["last"])] = torch.tensor(x["last"])
        for j, (c, t) in enumerate(zip(x["chars"], x["ctok"])):
            if c: chars[i, j, :len(c)] = torch.tensor(c); ctok[i, j, :len(t)] = torch.tensor(t)
        for h in y:
            if h == "diac":
                for j, v in enumerate(x["y"]["diac"]):
                    if v: v = v[:C]; y["diac"][i, j, :len(v)] = torch.tensor(v)
            else: y[h][i, :len(x["y"][h])] = torch.tensor(x["y"][h])
    return ids, att, first, last, chars, ctok, y


def build_model(base, freeze, tasks, torch, arch=None):
    """the teacher (arch None: the base as it is) or a STUDENT (arch = {layers, ffn, emb_rank}: built from the base's config, its weights
    filled by tools/ml/ft_distill.py or by a saved model.pt)"""
    from transformers import BertModel, BertConfig
    nn = torch.nn

    class FactEmb(nn.Module):
        """a word-piece table of rank r (V × r, then r × H): the student's embedding at a fraction of the size"""
        def __init__(s, V, r, H, pad):
            super().__init__(); s.emb = nn.Embedding(V, r, padding_idx=pad); s.proj = nn.Linear(r, H, bias=False)
        def forward(s, ids): return s.proj(s.emb(ids))

    class DiacHead(nn.Module):
        def __init__(s, H, d=192):
            super().__init__()
            s.cemb = nn.Embedding(len(CHARS) + 2, d, padding_idx=0); s.pos = nn.Embedding(MAXC, d); s.ptok = nn.Linear(H, d); s.pword = nn.Linear(H, d)
            s.convs = nn.ModuleList([nn.Conv1d(d, d, 3, padding=1) for _ in range(3)]); s.norm = nn.LayerNorm(d); s.out = nn.Linear(d, len(DIAC)); s.d = d
        def forward(s, h, w, chars, ctok):
            B, Wn, Cn = chars.shape; d = s.d
            ht = s.ptok(h).gather(1, ctok.reshape(B, Wn * Cn, 1).expand(-1, -1, d)).reshape(B, Wn, Cn, d)
            pos = torch.arange(Cn, device=chars.device).clamp(max=MAXC - 1)
            x = s.cemb(chars) + s.pos(pos).reshape(1, 1, Cn, d) + ht + s.pword(w).unsqueeze(2)
            m = (chars > 0).to(x.dtype).reshape(B * Wn, 1, Cn); x = x.reshape(B * Wn, Cn, d).transpose(1, 2)
            for cv in s.convs: x = x + torch.nn.functional.gelu(cv(x * m))
            return s.out(s.norm(x.transpose(1, 2)).reshape(B, Wn, Cn, d))

    class Tagger(nn.Module):
        def __init__(self):
            super().__init__()
            if arch:
                cfg = BertConfig.from_pretrained(base); cfg.num_hidden_layers = int(arch["layers"]); cfg.intermediate_size = int(arch["ffn"])
                self.bert = BertModel(cfg, add_pooling_layer=False)
                if arch.get("emb_rank"): self.bert.embeddings.word_embeddings = FactEmb(cfg.vocab_size, int(arch["emb_rank"]), cfg.hidden_size, cfg.pad_token_id)
            else: self.bert = BertModel.from_pretrained(base, add_pooling_layer=False)
            H = self.bert.config.hidden_size; self.nfreeze = freeze; self.tasks = [h for h in HEADS if h in tasks]
            self.drop = nn.Dropout(0.1)
            self.heads = nn.ModuleDict({h: nn.Linear(H, len(LABELS[h])) for h in ("end", "role", "case") if h in tasks})
            self.diac = DiacHead(H) if "diac" in tasks else None
            for p in self.bert.embeddings.parameters(): p.requires_grad = freeze == 0
            for k, layer in enumerate(self.bert.encoder.layer):
                for p in layer.parameters(): p.requires_grad = k >= freeze
        def train(self, mode=True):
            super().train(mode)
            if self.nfreeze:   # the frozen part never drops out
                self.bert.embeddings.eval()
                for layer in self.bert.encoder.layer[:self.nfreeze]: layer.eval()
            return self
        def encode(self, ids, att, hidden=False):
            # the public forward only (no library internals: the same file must run on whatever transformers a GPU notebook has)
            o = self.bert(input_ids=ids, attention_mask=att, output_hidden_states=hidden)
            return (o.last_hidden_state, o.hidden_states) if hidden else o.last_hidden_state
        def forward(self, ids, att, first, last, chars=None, ctok=None, hidden=False):
            """→ the logits of the trained heads in HEADS order (end, role, case: B × W × k; diac: B × W × C × 18) [, hidden states]"""
            h = self.encode(ids, att, hidden); hs = None
            if hidden: h, hs = h
            idx = lambda t: t.unsqueeze(-1).expand(-1, -1, h.size(-1))
            w = self.drop((h.gather(1, idx(first)) + h.gather(1, idx(last))) * 0.5)
            out = tuple(self.diac(h, w, chars, ctok) if t == "diac" else self.heads[t](w) for t in self.tasks)
            return (out, hs) if hidden else out
        def trainable_state(self):
            keep = {n for n, p in self.named_parameters() if p.requires_grad}
            return {k: v for k, v in self.state_dict().items() if k in keep}
    return Tagger()


def batches(samples, bs, seed=None):
    """length-bucketed batches; seeded order (None = by length, for inference). The NUMBER of batches depends on len(samples) and bs only"""
    idx = list(range(len(samples)))
    if seed is None: idx.sort(key=lambda i: len(samples[i]["ids"])); return [idx[i:i + bs] for i in range(0, len(idx), bs)]
    rnd = random.Random(seed); rnd.shuffle(idx); out = []
    for i in range(0, len(idx), bs * 50):
        chunk = sorted(idx[i:i + bs * 50], key=lambda j: len(samples[j]["ids"])); bb = [chunk[j:j + bs] for j in range(0, len(chunk), bs)]; rnd.shuffle(bb); out += bb
    return out


def run_heads(model, ids, att, first, last, chars, ctok):
    return dict(zip(model.tasks, model(ids, att, first, last, chars, ctok)))


def infer(model, samples, rows, bs, pad, device, torch, amp=False):
    """→ {head: per row, per word: probabilities (diac: a list per letter)}; a head not trained is absent"""
    model.eval(); P = {h: [[None] * len(r["words"]) for r in rows] for h in model.tasks}
    with torch.no_grad():
        for b in batches(samples, bs):
            batch = [samples[i] for i in b]; ids, att, first, last, chars, ctok, _ = collate(batch, pad, torch, model.tasks)
            with torch.autocast(device_type=device.type, enabled=amp):
                out = run_heads(model, *(x.to(device) for x in (ids, att, first, last, chars, ctok)))
            pr = {h: v.float().softmax(-1).cpu() for h, v in out.items()}
            for i, x in enumerate(batch):
                a = x["span"][0]
                for j, t in enumerate(x["take"]):
                    if not t: continue
                    for h, v in pr.items():
                        P[h][x["ri"]][a + j] = v[i, j, :len(x["chars"][j])].tolist() if h == "diac" else v[i, j].tolist()
    return P


def argmax(v): return max(range(len(v)), key=lambda j: v[j])


def key_probs(letter_probs):
    """a letter's probabilities in the key space (sukūn = no mark, dagger = fatḥa): the classes of one key summed"""
    s = [0.0] * len(DIAC)
    for j, p in enumerate(letter_probs): s[DKEYI[j]] += p
    return s


def dev_scores(rows, P):
    """the model ALONE on DEV: accuracy by source and head → {source: {head: [right, n]}} (+ «diac_letter»)"""
    c = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0]))
    for ri, r in enumerate(rows):
        n = len(r["words"])
        for k in (r["source"], "ALL"):
            for i in range(n):
                for h in ("end", "role", "case"):
                    g = labels_of(r, h, n)[i]
                    if h in P and g in LABELS[h] and P[h][ri][i] is not None: c[k][h][1] += 1; c[k][h][0] += LABELS[h][argmax(P[h][ri][i])] == g
                gold = labels_of(r, "diac", n)[i]
                if "diac" in P and gold and len(gold) == len(r["words"][i]) and P["diac"][ri][i] is not None:
                    gold = gold[:MAXC]; pr = P["diac"][ri][i]; ok = True; nl = 0
                    for j, g in enumerate(gold):
                        if g not in DIAC or j >= len(pr): continue
                        nl += 1; hit = argmax(key_probs(pr[j])) == DKEYI[DIAC.index(g)]; c[k]["diac_letter"][1] += 1; c[k]["diac_letter"][0] += hit; ok = ok and hit
                    if nl and all(g is not None for g in gold): c[k]["diac"][1] += 1; c[k]["diac"][0] += ok
    return {k: {h: list(v) for h, v in d.items()} for k, d in sorted(c.items())}


def select_key(sc, weights, tasks):
    """the pre-registered R1 key (module docstring) → (key, {head: macro})"""
    mac = {}
    for h in tasks:
        parts = [v[h][0] / v[h][1] for k, v in sc.items() if k != "ALL" and h in v and v[h][1]]
        if parts: mac[h] = sum(parts) / len(parts)
    ws = {h: weights.get(h, 0.0) for h in mac if weights.get(h, 0.0) > 0}
    return (sum(ws[h] * mac[h] for h in ws) / sum(ws.values()) if ws else 0.0), mac


def load_run(run, base, torch, device, path=None):
    m = torch.load(path or os.path.join(run, "model.pt"), map_location="cpu", weights_only=True)
    model = build_model(base, m.get("freeze", 0), m["tasks"], torch, m.get("arch")); state = {k: v.float() for k, v in m["state"].items()}
    if "heads.end.weight" not in state and "end.weight" in state:   # a v371 model.pt (its heads were the attributes «end» / «role»)
        state = {("heads." + k if k.split(".")[0] in ("end", "role") else k): v for k, v in state.items()}
    miss = model.load_state_dict(state, strict=False)
    assert not miss.unexpected_keys, miss.unexpected_keys
    if m.get("full_state"): assert not [k for k in miss.missing_keys if "position_ids" not in k], miss.missing_keys
    return model.to(device), m


def parse_kv(s): return {k: float(v) for k, v in (x.split("=") for x in s.split(",") if x)}


def rng_state(torch, np):
    st = {"py": random.getstate(), "torch": torch.get_rng_state()}
    ns = np.random.get_state(); st["np"] = [ns[0], torch.tensor(ns[1].astype("int64")), int(ns[2]), int(ns[3]), float(ns[4])]
    if torch.cuda.is_available(): st["cuda"] = torch.cuda.get_rng_state_all()
    return st


def set_rng_state(st, torch, np):
    py = st["py"]; random.setstate((py[0], tuple(py[1]), py[2]))
    torch.set_rng_state(st["torch"]); n = st["np"]; np.random.set_state((n[0], n[1].numpy().astype("uint32"), n[2], n[3], n[4]))
    if "cuda" in st and torch.cuda.is_available(): torch.cuda.set_rng_state_all(st["cuda"])


def cmd_seeds(A):
    """several seeds → mean ± sd (sample) of the model alone per DEV source and head at each seed's KEPT step; the run with the best key
    (R2) is named; the curves (key and macro per head at every evaluation) → DIR/seeds.json + seeds.txt + curves.tsv"""
    import statistics as ST
    runs = [r for r in A.runs.split(",") if r]; res = {}; curves = []
    for r in runs:
        L = [json.loads(l) for l in open(os.path.join(r, "log.jsonl"), encoding="utf-8") if l.strip()]
        if not L: continue
        res[r] = max(L, key=lambda x: (x.get("key", x.get("dev_macro", 0)), -x["step"]))
        for x in L: curves.append((r, x["step"], x.get("epoch"), x.get("loss"), x.get("key", x.get("dev_macro")), json.dumps(x.get("macro", {}))))
    L = ["v372 — seeds: the model ALONE at each seed's kept step (R1 key), mean ± sd over %d runs" % len(res), ""]
    cells = collections.defaultdict(list)
    for r, x in res.items():
        L.append("  %-40s kept step %5d (epoch %s)  key %.4f" % (os.path.basename(os.path.normpath(r)), x["step"], x.get("epoch"), x.get("key", x.get("dev_macro", 0))))
        for src, d in x["dev"].items():
            for h, (a, n) in d.items():
                if n: cells[(src, h)].append(a / n)
    L.append("")
    for (src, h), v in sorted(cells.items()):
        L.append("  %-12s %-12s mean %6.2f %%  sd %5.2f  (%s)" % (src, h, 100 * ST.mean(v), 100 * ST.stdev(v) if len(v) > 1 else 0.0, " · ".join("%.2f" % (100 * x) for x in v)))
    best = max(res, key=lambda r: (res[r].get("key", res[r].get("dev_macro", 0)), -runs.index(r))) if res else None
    L += ["", "KEPT (R2: the best key among the kept steps): %s" % best]
    out = pathlib.Path(A.out); out.mkdir(parents=True, exist_ok=True)
    (out / "seeds.txt").write_text("\n".join(L) + "\n", encoding="utf-8")
    (out / "seeds.json").write_text(json.dumps({"runs": runs, "kept": {r: {"step": x["step"], "key": x.get("key")} for r, x in res.items()}, "best": best,
                                                "cells": {"%s|%s" % k: v for k, v in cells.items()}}, indent=1))
    (out / "curves.tsv").write_text("run\tstep\tepoch\tloss\tkey\tmacro\n" + "".join("\t".join(str(c) for c in row) + "\n" for row in curves))
    print("\n".join(L))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["train", "predict", "seeds"])
    ap.add_argument("--work"); ap.add_argument("--base"); ap.add_argument("--out"); ap.add_argument("--run"); ap.add_argument("--rows"); ap.add_argument("--runs", default="")
    ap.add_argument("--sources", default="shelf,quran-roles,owner", help="the TRAIN sources read («ship» = every row whose licence lets a model ship)")
    ap.add_argument("--tasks", default="end,role,case,diac"); ap.add_argument("--freeze", type=int, default=0)
    ap.add_argument("--epochs", type=float, default=3); ap.add_argument("--max-steps", type=int, default=0); ap.add_argument("--bs", type=int, default=32)
    ap.add_argument("--lr", type=float, default=5e-5); ap.add_argument("--lr-head", type=float, default=1e-3); ap.add_argument("--max-len", type=int, default=128)
    ap.add_argument("--role-sources", default="", help="narrow the sources whose ROLE labels are trained on"); ap.add_argument("--case-sources", default="", help="narrow the sources whose CASE labels are trained on")
    ap.add_argument("--repeat", default="owner=3"); ap.add_argument("--cap", default=""); ap.add_argument("--role-weight", type=float, default=None, help="(v371) = --weights role=X")
    ap.add_argument("--weights", default="end=1,role=0.5,case=0.5,diac=0.5", help="loss weight of each head"); ap.add_argument("--select", default=SELECT, help="the pre-registered weights of the kept-step key (R1)")
    ap.add_argument("--save-every", type=int, default=200); ap.add_argument("--eval-every", type=int, default=0, help="0 = at the end of each epoch")
    ap.add_argument("--dev-cap", type=int, default=0, help="rows of each DEV source read at an evaluation during training (0 = all)")
    ap.add_argument("--seed", type=int, default=371); ap.add_argument("--threads", type=int, default=0); ap.add_argument("--device", default="auto"); ap.add_argument("--half", action="store_true", help="save model.pt in half precision")
    ap.add_argument("--init-from", default="", help="a RUN whose model.pt the training starts from"); ap.add_argument("--final-test", action="store_true", help="predict: allow TEST rows (the single final read, on our side — never in a notebook)")
    ap.add_argument("--stop-after", type=int, default=0, help="(proof) leave the loop after this many optimizer steps, as a lost session would")
    A = ap.parse_args()
    if A.cmd == "seeds": return cmd_seeds(A)
    import numpy as np, torch
    base_name = A.base; A.base = ensure_base(A.base)
    from transformers import BertTokenizer
    if A.threads: torch.set_num_threads(A.threads)
    device = torch.device(("cuda" if torch.cuda.is_available() else "cpu") if A.device == "auto" else A.device); amp = device.type == "cuda"
    tok = BertTokenizer.from_pretrained(A.base, do_lower_case=False); P = Pieces(tok, A.max_len); pad = tok.pad_token_id

    if A.cmd == "predict":
        rows = read_rows(A.rows)
        if any(r.get("split") == "test" or r.get("source") == "owner-test" for r in rows) and not A.final_test:
            print("!! these rows hold TEST records: the test is read once, on our side, with --final-test (never in a notebook)"); sys.exit(2)
        model, m = load_run(A.run, A.base, torch, device); S = make_samples(rows, P, model.tasks, train=False)
        t0 = time.time(); PR = infer(model, S, rows, A.bs, pad, device, torch, amp); dt = time.time() - t0
        rnd = lambda v: [round(x, 4) for x in v]
        with open(A.out, "w", encoding="utf-8") as o:
            for ri, r in enumerate(rows):
                d = {"id": r["id"]}
                for h in model.tasks: d[h] = [([rnd(q) for q in p] if h == "diac" else rnd(p)) if p else None for p in PR[h][ri]]
                o.write(json.dumps(d) + "\n")
        print("predicted %d rows / %d words in %.1f s (%.1f ms a row) → %s" % (len(rows), sum(len(r["words"]) for r in rows), dt, 1000 * dt / max(1, len(rows)), A.out)); return

    tasks = [h for h in HEADS if h in A.tasks.split(",")]; out = pathlib.Path(A.out); out.mkdir(parents=True, exist_ok=True)
    random.seed(A.seed); np.random.seed(A.seed); torch.manual_seed(A.seed)
    rows = read_rows(os.path.join(A.work, "train.jsonl"), None if A.sources == "ship" else set(A.sources.split(",")))
    if A.sources == "ship": rows = [r for r in rows if r.get("ship", r["source"] in ("shelf", "owner", "quran-roles"))]
    assert all(r["split"] == "train" for r in rows), "a row that is not TRAIN is in train.jsonl"
    srcs = sorted({r["source"] for r in rows})
    cap = dict(x.split("=") for x in A.cap.split(",") if x); rep = dict(x.split("=") for x in A.repeat.split(",") if x)
    by = collections.defaultdict(list)
    for r in rows: by[r["source"]].append(r)
    rows = []
    for s in sorted(by):
        L = by[s]
        if s in cap and len(L) > int(cap[s]): random.Random(A.seed).shuffle(L); L = L[:int(cap[s])]
        rows += L * int(rep.get(s, 1))
    dev = read_rows(os.path.join(A.work, "dev.jsonl"))
    assert not any(r.get("split") == "test" or r["source"] == "owner-test" for r in dev), "a TEST row in dev.jsonl"
    if A.dev_cap:
        seen = collections.Counter(); d2 = []
        for r in sorted(dev, key=lambda r: hashlib.sha1(r["id"].encode()).hexdigest()):
            if seen[r["source"]] < A.dev_cap: seen[r["source"]] += 1; d2.append(r)
        devq = d2
    else: devq = dev
    rs = set(A.role_sources.split(",")) if A.role_sources else None; cs = set(A.case_sources.split(",")) if A.case_sources else None
    S = make_samples(rows, P, tasks, train=True, role_sources=rs, case_sources=cs); no_label = make_samples.dropped; SD = make_samples(devq, P, tasks, train=False)
    model = build_model(A.base, A.freeze, tasks, torch).to(device)
    if A.init_from:
        m0 = torch.load(os.path.join(A.init_from, "model.pt"), map_location="cpu", weights_only=True); st0 = {k: v.float() for k, v in m0["state"].items()}
        if "end.weight" in st0: st0 = {("heads." + k if k.split(".")[0] in ("end", "role") else k): v for k, v in st0.items()}
        model.load_state_dict(st0, strict=False)
    enc = [p for n, p in model.named_parameters() if p.requires_grad and n.startswith("bert.")]; head = [p for n, p in model.named_parameters() if p.requires_grad and not n.startswith("bert.")]
    opt = torch.optim.AdamW([{"params": enc, "lr": A.lr}, {"params": head, "lr": A.lr_head}], weight_decay=0.01)
    per_epoch = len(batches(S, A.bs, seed=0)); nb = A.max_steps or int(per_epoch * A.epochs); total = nb; warm = max(1, int(0.06 * total))
    sched = torch.optim.lr_scheduler.LambdaLR(opt, lambda s: (s + 1) / warm if s < warm else max(0.0, (total - s) / max(1, total - warm)))
    scaler = torch.amp.GradScaler(enabled=amp); step = 0; pos = 0; skipped = 0; best = (-1.0, 0); ck = out / "ckpt.pt"
    W = parse_kv(A.weights)
    if A.role_weight is not None: W["role"] = A.role_weight
    SEL = parse_kv(A.select)
    meta = {"args": vars(A), "train_rows": len(rows), "windows": len(S), "windows_without_a_label_left_out": no_label, "by_source": {s: len(by[s]) for s in sorted(by)},
            "steps_per_epoch": per_epoch, "total_steps": total, "trainable_params": sum(p.numel() for p in enc + head), "torch": torch.__version__, "device": str(device),
            "loss_weights": W, "select_rule": "R1: key = sum_h w_h*macro_h / sum_h w_h over the trained heads with DEV labels; w = %s; a tie keeps the earlier step" % A.select}
    if ck.exists():
        c = torch.load(ck, map_location="cpu", weights_only=True); model.load_state_dict(c["state"], strict=False); opt.load_state_dict(c["opt"]); sched.load_state_dict(c["sched"])
        if c.get("scaler"): scaler.load_state_dict(c["scaler"])
        if c.get("rng"): set_rng_state(c["rng"], torch, np)
        step = c["step"]; pos = c.get("pos", c["step"]); skipped = c.get("skipped", 0); best = tuple(c["best"])
        print("resumed at step %d, batch %d (best DEV key %.4f at %d)" % (step, pos, best[0], best[1]), flush=True)
    else: (out / "args.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1))
    print(json.dumps({k: v for k, v in meta.items() if k != "args"}), flush=True)
    lossf = torch.nn.CrossEntropyLoss(ignore_index=-100); log = open(out / "log.jsonl", "a", encoding="utf-8")

    def save_ckpt():
        tmp = str(ck) + ".tmp"
        torch.save({"state": model.trainable_state(), "opt": opt.state_dict(), "sched": sched.state_dict(), "scaler": scaler.state_dict(), "rng": rng_state(torch, np),
                    "step": step, "pos": pos, "skipped": skipped, "best": list(best)}, tmp); os.replace(tmp, ck)

    def evaluate(loss_avg):
        nonlocal best
        t = time.time(); PR = infer(model, SD, devq, A.bs * 2, pad, device, torch, amp); sc = dev_scores(devq, PR); model.train()
        key, mac = select_key(sc, SEL, tasks)
        rec = {"step": step, "epoch": round(pos / per_epoch, 3), "loss": round(loss_avg, 4), "key": round(key, 5), "macro": {h: round(v, 5) for h, v in mac.items()},
               "dev_macro": round(mac.get("end", key), 5), "dev": sc, "skipped_batches": skipped, "eval_s": round(time.time() - t, 1), "time": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
        log.write(json.dumps(rec) + "\n"); log.flush(); print(json.dumps({k: v for k, v in rec.items() if k != "dev"}), flush=True)
        if key > best[0]:
            best = (key, step); st = model.trainable_state()
            if A.half: st = {k: v.half() for k, v in st.items()}
            tmp = str(out / "model.pt") + ".tmp"
            torch.save({"state": st, "freeze": A.freeze, "tasks": tasks, "end": END, "role": ROLE, "case": CASE, "diac": DIAC, "chars": "".join(CHARS), "maxc": MAXC, "maxp": MAXP,
                        "base": base_name, "base_dir": A.base, "arch": None, "max_len": A.max_len, "step": step, "key": key, "macro": mac, "dev_macro": mac.get("end", key), "sources": srcs, "seed": A.seed,
                        "select": A.select}, tmp); os.replace(tmp, out / "model.pt")

    model.train(); t0 = time.time(); run_loss = 0.0; run_n = 0; ev = A.eval_every or per_epoch
    while pos < nb:
        ep = pos // per_epoch; order = batches(S, A.bs, seed=A.seed * 1000 + ep)
        for b in order[pos - ep * per_epoch:]:
            ids, att, first, last, chars, ctok, y = collate([S[i] for i in b], pad, torch, tasks)
            ids, att, first, last, chars, ctok = (x.to(device) for x in (ids, att, first, last, chars, ctok)); y = {h: v.to(device) for h, v in y.items()}
            with torch.autocast(device_type=device.type, enabled=amp):
                out_ = run_heads(model, ids, att, first, last, chars, ctok); loss = 0.0
                for h, lg in out_.items():
                    if (y[h] != -100).any(): loss = loss + W.get(h, 1.0) * lossf(lg.float().reshape(-1, len(LABELS[h])), y[h].reshape(-1))
            pos += 1
            if not torch.is_tensor(loss): skipped += 1   # no label in this batch: no optimizer step, no scheduler step (v372)
            else:
                opt.zero_grad(set_to_none=True); scaler.scale(loss).backward(); scaler.unscale_(opt); torch.nn.utils.clip_grad_norm_(enc + head, 1.0); scaler.step(opt); scaler.update(); sched.step()
                step += 1; run_loss += loss.item(); run_n += 1
                if step % 20 == 0: print("step %d / %d  loss %.4f  %.2f s/step  lr %.2e" % (step, total, run_loss / run_n, (time.time() - t0) / run_n, sched.get_last_lr()[0]), flush=True)
            if pos % ev == 0 or pos == nb: evaluate(run_loss / max(1, run_n)); run_loss = 0.0; run_n = 0; t0 = time.time(); save_ckpt()
            elif pos % A.save_every == 0: save_ckpt()
            if A.stop_after and step >= A.stop_after: save_ckpt(); print("stopped after %d steps (--stop-after): run the same line again to continue" % step); return
            if pos >= nb: break
    print("done: best DEV key %.4f at step %d → %s (batches without a label skipped: %d)" % (best[0], best[1], out / "model.pt", skipped))


if __name__ == "__main__": main()
