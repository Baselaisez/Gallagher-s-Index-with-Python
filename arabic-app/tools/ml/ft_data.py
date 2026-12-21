# -*- coding: utf-8 -*-
"""ft_data.py — (v371-M) the data of the app's OWN fine-tuned model: train / dev / test, every row tagged with its source, the split
manifest and the leakage report. One command builds it (the two before it prepare the downloaded support data once):

  python3 -I tools/ml/ft_data.py quran     --raw DL/quran     --work WORK     # Tanzil «simple-clean» (CC BY 3.0) → WORK/quran_bare.jsonl
  python3 -I tools/ml/ft_data.py tashkeela --raw DL/tashkeela --work WORK [--target 60000] [--done-dir DIR]
                                                                               # a SAMPLE of the TRAIN books → WORK/tashkeela_sample.jsonl
  python3    tools/ml/ft_data.py build     --work WORK [--no-tashkeela] [--no-roles] [--second-check F.jsonl …] [--artefacts F.json …]
        → WORK/train.jsonl · dev.jsonl · test.jsonl · hosts.json   (scratch: never committed — Tashkeela is GPL-2.0, the test is the owner's)
        → tools/ml/ft_split.json                                   (the manifest: sources, counts, the owner DEV slice's ids, file hashes)
        → research/ft-model/leakage-v371.json + .txt               (what was dropped from training and why; the final proof pass)
  python3    tools/ml/ft_data.py bundle    --work WORK --out qissa_ft_bundle.zip [--sources shelf,quran-roles,owner[,tashkeela]]
        → the zip for a GPU notebook (tools/ml/ft_colab.ipynb): ft_train.py + train.jsonl + dev.jsonl. The TEST is never in it.

THE SPLIT (nothing is invented here — every cut is one the project already made):
  TRAIN   shelf           every authored sentence of content/samples + content/user-uploads (the stories' own vowels, iʿrāb lines read
                          by the page's Yaqin369.read through tools/ml/ft_engine.js — MAIN source)
          quran-roles     content/eval/roles_train.jsonl — the TRAIN sūras of content/eval/roles_split.json (v369-T, seed 369); the
                          verse's own vowels give the ending, the iʿrāb book's labels the role (rights: see CLAUDE.md «v369-T roles»)
          owner           the owner's TRAIN records of content/eval/owner_sentences.jsonl (HIS split) less the DEV slice; a field he or
                          the second check holds as doubtful is absent from the gold and stays unlabelled
          tashkeela       a sample of the TRAIN books of tools/ml/corpus_split.json (v369-vowel, seed 369) — endings only, GPL-2.0
  DEV     dev-typed       content/eval/typed_sentences.jsonl (v368/v369's DEV) — the records that carry a vowelled gold
          dev-roles       content/eval/roles_dev.jsonl — the DEV sūras, the graded verses (4–25 words, not held by the app)
          dev-side        content/eval/devside_vowel.jsonl — the DEV-side books / sūras of v369-vowel
          owner-dev       a slice of the owner's TRAIN records: the first 15 of each batch (set) by sha1("v371-M|" + id)
  TEST    owner-test      the owner's TEST records of every set (HIS split). Read by tools/ml/ft_eval.py only, at the end.
          iarab-quran     (v372-DATA) content/eval/iarab372_quran_train.jsonl — classical iʿrāb books' ROLE labels on TRAIN-sūra verses (partial;
                          the ending is masked: the verse is already a `quran-roles` row)   ·   iarab-hadith — iarab372_hadith_train.jsonl
                          (ḥadīth stretches with the roles four classical books state; partial). DEV: dev-iarab-quran, dev-iarab-hadith.
                          The locked ḥadīth test (locked_hadith372.jsonl) is not opened: its hashed five-word windows wall every source.
  The LOCKED sets (content/eval/locked_*.jsonl) are NOT opened by this tool. What protects them: their sūras are excluded by NUMBER
  (roles_split.json: every sūra that is not a TRAIN sūra — the dev tier and the tier that was «locked» until 2026-12-11 and is
  «retired» since (v371-R); the same 17 sūras are still the Qurʾān part of the locked VOWELLING set, `vowel_locked`. The verses'
  letters come from Tanzil, not from a locked file) and their Tashkeela books by TITLE (corpus_split.json: locked and dev books are
  never opened). The retired role set (content/eval/roles_retired369.jsonl) is NOT a training or dev source of the model: retiring
  it changed the wording here, not the wall. The fresh locked role set (content/eval/locked_roles371.jsonl, v371-R) is another
  text altogether (no Qurʾān verse) and is not opened here either.

THE FIREWALL (applied to every training source, then proved on the written file): a training item is DROPPED when it
  · shares six consecutive words (letters only, hamza seats folded) with a TEST record, any of the 200 owner records it is not itself,
    a DEV item, or a verse of a DEV / RETIRED (formerly LOCKED) sūra;  · or holds a whole TEST / DEV item of 4–5 words;  · or has the same bare text.
The report lists counts and the ids of dropped TRAINING items only — never a test word; where the collision is with a TEST record
even the training item's id is withheld (it would point at the test's text).

A row:  {"id", "source", "split", "group", "license", "words": [bare …], "vow": [vowelled | null …], "end": [class | null …],
         "role": [role | null …], "case": [case | null …]}
  end   = the mark in the case / mood SLOT of the word (tools/ml/tashkil_common.py: the last letter's — or the host's, before a joined
          pronoun): a u i an un in o (sukūn) or «-» (the word ends in a long vowel: no mark); null where the source did not write it.
  role  = the app's role inventory (Yaqin369.ROLE_LBL) — noun offices, «verb», «particle»; null where the source names none.
"""
import argparse, collections, glob, hashlib, json, os, pathlib, random, re, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "ml"))
import tk369 as T
import tashkil_common as C
import ft_iarab372 as I372   # (v372-DATA) the classical iʿrāb corpora: sources, licences, the hashed wall of the locked ḥadīth test

SEED = "v371-M"
END_CLASSES = ["a", "u", "i", "an", "un", "in", "o", "-"]
ROLES = ["mubtada", "khabar", "fail", "naib", "maful", "mutlaq", "lah", "maah", "zarf", "ismKana", "khabarKana", "ismInna", "khabarInna",
         "mudafIlayh", "majrur", "nat", "atf", "badal", "hal", "tamyiz", "tawkid", "munada", "mustathna", "noun", "verb", "particle"]
LICENSE = {"shelf": "own (the stories' authored analysis)", "owner": "own (the owner's gold)", "quran-roles": "text: the Qurʾān; role labels: «إعراب القرآن الكريم» Dār al-Ṣaḥāba 2006, in copyright — the owner decides",
           "tashkeela": "GPL-2.0 (experiments only; nothing derived from it ships)", "dev-typed": "own", "dev-roles": "as quran-roles", "dev-side": "Tashkeela GPL-2.0 / Tanzil CC BY 3.0 (measure only)"}
LICENSE.update(I372.LICENSE)
_SMALL = re.compile("[ۖ-ۭؐ-ًؚـ-ٰٓ-ٟ‌-‏]")
_NONAR = re.compile("[^ء-غف-يً-ْٰٱ]")
DEMO = {"ذلك", "تلك", "اولئك", "هنالك", "هناك", "ذاك", "كذلك", "لذلك", "فذلك", "وذلك", "وتلك", "فتلك", "واولئك", "فاولئك", "بذلك", "وكذلك", "فكذلك", "ولذلك", "فلذلك", "ذلكم", "تلكم", "اولئكم"}


def clean(w):
    """a token as a typist's word: Arabic letters and their marks only (ٱ → ا; tatweel, the muṣḥaf's small marks, punctuation dropped)"""
    return _NONAR.sub("", C.nfc(str(w or "")).replace("ٱ", "ا").replace("ـ", ""))


def bare(w): return C.MARK.sub("", clean(w))
def fold(w): return re.sub("[أإآ]", "ا", bare(w)).replace("ى", "ي")
def sha(s): return hashlib.sha1(s.encode("utf-8")).hexdigest()


def end_class(v, hosts, implicit=False):
    """the slot mark of a vowelled word (None = the source did not write it)"""
    v = clean(v)
    if not C.MARK.search(v): return None
    try: v = C.canon(v)
    except Exception: return None
    isdemo = fold(v) in DEMO
    host, pron = (v, "") if isdemo else C.split_pron(v, lambda hb: hb in hosts)
    L = C.per_letter(host); i, cls = C.slot_of(L)
    if pron and cls not in ("a", "u", "i"): L = C.per_letter(v); i, cls = C.slot_of(L)
    if cls: return cls
    if not L: return None
    c, m = L[-1]
    if c in (C.ALIF, C.AMAQ, C.WAW, C.YA) and not m: return "-"
    if implicit and not m: return "o"
    return None


def grams(words, n=6):
    f = [x for x in (fold(w) for w in words) if x]
    return [" ".join(f[i:i + n]) for i in range(len(f) - n + 1)], f


class Wall:
    """the exclusion sets of the firewall: 6-grams, whole short items (4–5 words) and whole bare texts, each with the side it protects"""
    def __init__(self): self.g6 = {}; self.short = {}; self.whole = {}
    def add(self, words, side, own=None):
        g, f = grams(words)
        if not f: return
        for x in g: self.g6.setdefault(x, (side, own))
        if 4 <= len(f) <= 5: self.short.setdefault(" ".join(f), (side, own))
        self.whole.setdefault(" ".join(f), (side, own))
    def hit(self, words, own=None):
        """the side a training item collides with, or None. `own` = an id the item may share with (an owner record is not its own leak)"""
        g, f = grams(words)
        if not f: return None
        s = self.whole.get(" ".join(f))
        if s and s[1] != own: return s[0] + " · same text"
        for x in g:
            s = self.g6.get(x)
            if s and (own is None or s[1] != own): return s[0] + " · six words"
        if self.short:
            for n in (4, 5):
                for i in range(len(f) - n + 1):
                    s = self.short.get(" ".join(f[i:i + n]))
                    if s and (own is None or s[1] != own): return s[0] + " · holds a whole short item"
        return None


def read_jsonl(p): return [json.loads(l) for l in pathlib.Path(p).read_text(encoding="utf-8").splitlines() if l.strip()]


def owner_records():
    R = read_jsonl(ROOT / "content/eval/owner_sentences.jsonl"); tr = [r for r in R if r.get("split") == "train"]; dev = set()
    for batch in sorted({r["id"].split("-")[0] for r in tr}):
        ids = sorted((r["id"] for r in tr if r["id"].split("-")[0] == batch), key=lambda i: sha(SEED + "|" + i)); dev.update(ids[:15])
    return R, dev


def apply_checks(R, second_files, artefact_files, rep):
    """a SECOND CHECK that the gold file does not yet carry (a set whose gold was written before its check), on TRAIN records only,
    exactly as tools/owner_sentences_score.py applies one: C = an error the owner missed → the checker's answer is the gold (where
    the scorer's own readers can read it; else the field is held) · D / E = held for the owner's ruling → the field is NOT a label.
    The artefact list (a typed word that carries the SOURCE's vowels but no ending, so the «gold» is the typed form): the full form
    the second checker confirmed is written in. Only vowelling, role and case are touched — the fields this model trains on."""
    if not second_files and not artefact_files: return R
    sys.path.insert(0, str(ROOT / "tools")); import owner_sentences_sheet as SH
    by = {r["id"]: r for r in R}; c = collections.Counter(); files = {}
    def rows_of(f):
        L = read_jsonl(f) if str(f).endswith(".jsonl") else json.loads(pathlib.Path(f).read_text(encoding="utf-8")); files[os.path.basename(str(f))] = hashlib.sha256(pathlib.Path(f).read_bytes()).hexdigest()[:16]; return L
    def word(x):
        r = by.get(x.get("id"))
        if r is None or x.get("word_no") is None: return None
        if r.get("split") != "train": c["rows of a record that is not TRAIN — not read"] += 1; return None
        W = r["expect"]["words"]; i = int(x["word_no"]) - 1
        return W[i] if 0 <= i < len(W) else None
    def hold(w, key, why): w.pop(key, None); w.setdefault("status", {})[key] = why
    for f in second_files or []:
        for x in rows_of(f):
            cls = x.get("class"); fld = {"hareke": "vowelled", "görev": "role", "hal": "case"}.get(x.get("field"))
            if cls not in ("C", "D", "E") or not fld: continue
            w = word(x)
            if w is None: continue
            mine = C.nfc(str(x.get("mine") or "")).strip()
            if cls in ("D", "E"): hold(w, fld, "held (second check %s)" % cls); c["%s %s held" % (fld, cls)] += 1; continue
            if fld == "vowelled": ok = bool(C.MARK.search(mine)) and "/" not in mine and " " not in mine and fold(mine) == fold(w["typed"]); val = clean(mine)
            elif fld == "role": val = SH.read_role(mine); ok = val is not None
            else: val = SH.read_case(mine); ok = val is not None
            if ok: w[fld] = val; w.setdefault("status", {})[fld] = "second check C (the checker's answer)"; c["%s C applied" % fld] += 1
            else: hold(w, fld, "held (second check C, not readable)"); c["%s C not readable — held" % fld] += 1
    for f in artefact_files or []:
        for x in rows_of(f):
            if x.get("field") != "hareke": continue
            w = word(x)
            if w is None: continue
            mine = C.nfc(str(x.get("mine") or "")).strip()
            if C.MARK.search(mine) and "/" not in mine and " " not in mine and fold(mine) == fold(w["typed"]): w["vowelled"] = clean(mine); w.setdefault("status", {})["vowelled"] = "source-vowel artefact: the confirmed full form"; c["artefact words given their confirmed full form"] += 1
            else: hold(w, "vowelled", "held (source-vowel artefact)"); c["artefact words held"] += 1
    rep["second_check"] = {"files": files, "counts": dict(c)}
    return R


def quran_side():
    d = json.loads((ROOT / "content/eval/roles_split.json").read_text(encoding="utf-8")); sp = d["split"]
    side = {int(s): k for k, v in sp.items() for s in v}
    # (v371-R) the wall is «every sūra that is not TRAIN»: all 114 sūras carry a tier, and the vowelling half's locked sūras are behind it
    assert sorted(side) == list(range(1, 115)), "roles_split.json: a sūra without a tier"
    assert all(side[int(s)] != "train" for s in d.get("vowel_locked", [])), "roles_split.json: a vowel-locked sūra in TRAIN"
    return side


def build_wall(work, with_owner_all=True):
    """→ (wall, counts). Sides: TEST, OWNER (the other owner records — for the Tashkeela filter: all 200), DEV, QURAN-DEV, QURAN-RETIRED (the tier called LOCKED until 2026-12-11: the same 17 sūras, the same wall)"""
    W = Wall(); n = collections.Counter(); R, devids = owner_records()
    for r in R:
        if r.get("split") == "test": W.add([x["typed"] for x in r["expect"]["words"]], "TEST (owner)", r["id"]); n["owner test records"] += 1
    for r in R:
        if r["id"] in devids: W.add([x["typed"] for x in r["expect"]["words"]], "DEV (owner slice)", r["id"]); n["owner dev-slice records"] += 1
    for r in read_jsonl(ROOT / "content/eval/typed_sentences.jsonl"):
        W.add(((r.get("expect") or {}).get("vowelled") or r.get("text") or "").split(), "DEV (typed_sentences)", r["id"]); n["DEV typed records"] += 1
    for r in read_jsonl(ROOT / "content/eval/devside_vowel.jsonl"): W.add(r["text"].split(), "DEV (devside_vowel)", r["id"]); n["DEV-side records"] += 1
    for r in read_jsonl(ROOT / "content/eval/roles_dev.jsonl"): W.add([x["w"] for x in r["words"]], "DEV (roles_dev)", r["id"]); n["DEV role verses"] += 1
    qf = pathlib.Path(work) / "quran_bare.jsonl"
    if qf.exists():
        side = quran_side()
        for r in read_jsonl(qf):
            k = side.get(r["s"])
            if k != "train": W.add(r["t"].split(), "QURAN-%s sūra" % k.upper(), "q%d:%d" % (r["s"], r["a"])); n["verses of %s sūras (Tanzil)" % k] += 1
    else: n["!! quran_bare.jsonl missing — the sūra wall is NOT up"] += 1
    for i, ws in I372.wall_items(): W.add(ws, "DEV (iarab372_hadith_dev)", i); n["DEV ḥadīth iʿrāb items (v372)"] += 1
    n["LOCKED ḥadīth test: hashed five-word windows (hadith372_wall.json; the file is not opened)"] = len(I372.locked_grams())
    if with_owner_all:
        for r in R:
            if r.get("split") == "train" and r["id"] not in devids: W.add([x["typed"] for x in r["expect"]["words"]], "OWNER (train record)", r["id"]); n["owner train records (wall for outside corpora)"] += 1
    return W, n


# ── quran ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
def cmd_quran(A):
    import pyarrow.parquet as pq
    out = pathlib.Path(A.work) / "quran_bare.jsonl"; rows = []
    for f in sorted(glob.glob(os.path.join(A.raw, "*.parquet"))):
        t = pq.read_table(f, columns=["surah", "ayah", "arabic-text-simple-clean"]).to_pylist()
        rows += [{"s": int(r["surah"]), "a": int(r["ayah"]), "t": " ".join(bare(w) for w in r["arabic-text-simple-clean"].split())} for r in t]
    rows.sort(key=lambda r: (r["s"], r["a"])); seen = set(); rows = [r for r in rows if (r["s"], r["a"]) not in seen and not seen.add((r["s"], r["a"]))]
    out.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    print("quran: %d verses of %d sūras → %s" % (len(rows), len({r["s"] for r in rows}), out))
    if len(rows) != 6236: print("!! expected 6236 verses"); sys.exit(1)


# ── tashkeela ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────
def cmd_tashkeela(A):
    import pyarrow.parquet as pq
    split = json.loads((ROOT / "tools/ml/corpus_split.json").read_text(encoding="utf-8"))["books"]
    train = {n: b for n, b in split.items() if b["split"] == "train"}
    tot = sum(b["chars"] ** 0.5 for b in train.values()); quota = {n: A.target * b["chars"] ** 0.5 / tot for n, b in train.items()}
    W, wn = build_wall(A.work); print("wall:", dict(wn), flush=True)
    work = pathlib.Path(A.work); parts = work / "tk_parts"; parts.mkdir(parents=True, exist_ok=True); st = collections.Counter()
    for f in sorted(glob.glob(os.path.join(A.raw, "*.parquet"))):
        tag = os.path.basename(f).split("-of-")[0]; pf = parts / (tag + ".jsonl")
        if (parts / (tag + ".done")).exists(): print("  %s already sampled" % tag); continue
        o = open(pf, "w", encoding="utf-8"); t0 = time.time()
        for b in pq.ParquetFile(f).iter_batches(batch_size=1, columns=["book", "text"]):
            name = T.book_name(b.column(0)[0].as_py())
            if name not in train: st["books not opened (dev / locked / unknown)"] += 1; continue
            text = b.column(1)[0].as_py(); rate = min(1.0, quota[name] / max(1.0, len(text) / 110.0)); k = kept = 0
            for u in T.units(text):
                for p in T.pieces(u, 4, 30):
                    k += 1
                    if int(sha("%s|%s|%d" % (SEED, name, k))[:8], 16) / 0xffffffff >= rate: continue
                    ws = [T.clean_tok(t) for t in p]
                    if sum(1 for w in ws if T.wcode(w) == 2) < 0.8 * len(ws): st["pieces passed over (under 80 % of words fully vowelled)"] += 1; continue
                    h = W.hit(ws) or I372.locked_hit(ws)
                    if h: st["pieces dropped: " + h] += 1; continue
                    o.write(json.dumps({"book": name, "genre": train[name]["genre"], "k": k, "words": ws}, ensure_ascii=False) + "\n"); kept += 1
            st["books sampled"] += 1; st["pieces"] += kept; print("  %-56s %6d of %8d pieces  %5.0f s" % (name[:56], kept, k, time.time() - t0), flush=True)
        o.close(); (parts / (tag + ".done")).write_text(json.dumps(dict(st), ensure_ascii=False));
        if A.done_dir: os.makedirs(A.done_dir, exist_ok=True); open(os.path.join(A.done_dir, "part%d.done" % int(tag.split("-")[-1])), "w").write("ok")
    done = sorted(parts.glob("*.done"))
    rows = [l for p in sorted(parts.glob("*.jsonl")) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]
    (work / "tashkeela_sample.jsonl").write_text("\n".join(rows) + "\n", encoding="utf-8")
    books = collections.Counter(json.loads(l)["book"] for l in rows); words = sum(len(json.loads(l)["words"]) for l in rows)
    meta = {"source": "huggingface.co/datasets/community-datasets/tashkeela (GPL-2.0)", "split": "tools/ml/corpus_split.json — TRAIN books only", "seed": SEED, "target": A.target,
            "parts": len(done), "pieces": len(rows), "words": words, "books": len(books), "counts": dict(st)}
    (work / "tashkeela_sample.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(meta, ensure_ascii=False))


# ── build ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
def shelf_sentences():
    pk = sorted(p for p in (ROOT / "content/samples").iterdir() if p.is_dir()); up = ROOT / "content/user-uploads"
    if up.exists(): pk += sorted(p for p in up.iterdir() if p.is_dir())
    for p in pk:
        for cf in sorted((p / "chapters").glob("*.json"), key=lambda x: (len(x.stem), x.stem)):
            ch = json.loads(cf.read_text(encoding="utf-8"))
            for sen in ch.get("sentences", []): yield p.name, "%s:%s:%s" % (p.name, cf.stem, sen.get("id")), sen.get("tokens", [])


def page_roles(lines, work):
    """the authored iʿrāb lines read by the page (Yaqin369.read): cached in WORK by the lines' and the page's hash"""
    key = sha(json.dumps(lines, ensure_ascii=False) + str((ROOT / "prototype/reader.html").stat().st_size))[:16]
    cf = pathlib.Path(work) / ("shelf_roles_%s.json" % key)
    if not cf.exists():
        lf = pathlib.Path(work) / "shelf_lines.json"; lf.write_text(json.dumps(lines, ensure_ascii=False), encoding="utf-8")
        env = dict(os.environ); env.setdefault("NODE_PATH", "/opt/node-tools/node_modules")
        r = subprocess.run(["node", str(ROOT / "tools/ml/ft_engine.js"), "--read-lines", str(lf), "--out", str(cf)], env=env)
        if r.returncode: print("!! ft_engine.js --read-lines failed"); sys.exit(1)
    return json.loads(cf.read_text(encoding="utf-8"))


def cmd_build(A):
    work = pathlib.Path(A.work); work.mkdir(parents=True, exist_ok=True)
    R, devids = owner_records(); W, wn = build_wall(work, with_owner_all=False); Wout, _ = build_wall(work, with_owner_all=True); rep0 = {}
    R = apply_checks(R, A.second_check, A.artefacts, rep0)
    if any(k.startswith("!!") for k in wn) and not A.no_quran_wall: print("!! WORK/quran_bare.jsonl is missing: run the `quran` step (or pass --no-quran-wall and say so)"); sys.exit(1)
    # ── the vocabulary of hosts (a joined pronoun is split only from a word the MAIN sources hold)
    hosts = set(); shelf = list(shelf_sentences())
    for _, _, toks in shelf:
        for t in toks:
            sg = t.get("segments") or []
            if sg and sg[-1].get("pos") == "pron": hosts.add(bare("".join(x.get("form") or "" for x in sg[:-1])))
            else: hosts.add(bare((t.get("surface") or {}).get("full") or ""))
    for r in read_jsonl(ROOT / "content/eval/roles_train.jsonl"): hosts.update(bare(x["w"]) for x in r["words"])
    for r in R:
        if r.get("split") == "train" and r["id"] not in devids: hosts.update(bare(x["typed"]) for x in r["expect"]["words"])
    hosts.discard(""); (work / "hosts.json").write_text(json.dumps(sorted(hosts), ensure_ascii=False), encoding="utf-8")
    E = lambda v, implicit=False: end_class(v, hosts, implicit) if v else None
    rep = {"made": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "wall": dict(wn), "sources": {}, "dropped_train_ids": {}}; rep.update(rep0); guard = collections.Counter()
    train, dev, test = [], [], []

    def row(id, source, split, group, words, vow, role=None, case=None, implicit=False, end=None):
        n = len(words); vow = [v or None for v in vow]
        return {"id": id, "source": source, "split": split, "group": group, "license": LICENSE.get(source, "own"), "words": words, "vow": vow,
                "end": end or [E(v, implicit) for v in vow], "role": role or [None] * n, "case": case or [None] * n}

    def take(rows, source, wall, own_of=lambda r: None):
        c = collections.Counter(); c["items"] = len(rows); drop = []; seen = collections.Counter()
        for r in rows:
            seen[r["id"]] += 1
            if seen[r["id"]] > 1: r["id"] += "#%d" % seen[r["id"]]; c["ids the source repeats (numbered)"] += 1
            if not r["words"]: c["empty"] += 1; continue
            h = wall.hit(r["words"], own_of(r)) or I372.locked_hit(r["words"])
            if h: c["dropped: " + h] += 1; drop.append(r["id"] if not h.startswith("TEST") else "(a TEST collision: id withheld)"); continue
            train.append(r); c["kept"] += 1; c["words"] += len(r["words"]); c["words with an ending"] += sum(1 for e in r["end"] if e); c["words with a role"] += sum(1 for e in r["role"] if e)
        rep["sources"][source] = dict(c); rep["dropped_train_ids"][source] = drop if source != "tashkeela" else len(drop)

    # ── TRAIN · shelf
    lines = sorted({(t.get("irab") or {}).get("ar") or "" for _, _, toks in shelf for t in toks})
    rd = {} if A.no_roles else dict(zip(lines, page_roles(lines, work)))
    rows = []
    for story, sid, toks in shelf:
        ws, vs, ro, ca = [], [], [], []
        for t in toks:
            full = clean((t.get("surface") or {}).get("full") or ""); b = bare(full)
            if not b: continue
            x = rd.get((t.get("irab") or {}).get("ar") or "") or {}
            ws.append(b); vs.append(full); ro.append(x.get("role") or None); ca.append(x.get("case") or None)
        rows.append(row(sid, "shelf", "train", story, ws, vs, ro, ca))
    take(rows, "shelf", W)
    # ── TRAIN · the role corpus outside the stories (train sūras)
    CASE = {"raf": "marfu", "nasb": "mansub", "jarr": "majrur", "jazm": "majzum"}
    def role_row(r, source, split):
        ws, vs, ro, ca = [], [], [], []
        for x in r["words"]:
            v = clean(x["w"]); b = bare(v)
            if not b: continue
            ws.append(b); vs.append(v if C.MARK.search(v) else None)
            ro.append((x.get("role") or None) if x.get("cls") == "noun" else (x.get("cls") if x.get("cls") in ("verb", "particle") else None))
            ca.append(CASE.get(x.get("case") or x.get("mood") or "") or None)
        return row(r["id"], source, split, "sura %d" % r["sura"], ws, vs, ro, ca)
    take([role_row(r, "quran-roles", "train") for r in read_jsonl(ROOT / "content/eval/roles_train.jsonl")], "quran-roles", W)
    # ── the owner's records
    def owner_row(r, source, split):
        X = r["expect"]["words"]; ws = [bare(x["typed"]) for x in X]; vs = [x.get("vowelled") for x in X]; en = [E(v) for v in vs]
        for i, x in enumerate(X):   # a typed word that carries (the source's) vowels but not every mark stands in the gold as it was typed: an ending it
            # does NOT write must not become the label «-» (no mark) just because its last letter is ا و ي ى; a mark it does write stays a label
            if en[i] == "-" and (x.get("status") or {}).get("vowelled") == "typed by the owner" and T.wcode(clean(vs[i])) < 2:
                en[i] = None; guard[source + ": «no mark» not taken from a half-vowelled typed word"] += 1
        return dict(row(r["id"], source, split, r["id"].split("-")[0], ws, vs, [x.get("role") or None for x in X], [x.get("case") or None for x in X], end=en), text=r["text"])
    take([owner_row(r, "owner", "train") for r in R if r.get("split") == "train" and r["id"] not in devids], "owner", W, own_of=lambda r: r["id"])
    # ── TRAIN · (v372-DATA) the classical iʿrāb corpora: partial ROLE labels (a word the books do not speak of is masked)
    iq, ih = I372.train_rows(row, clean, bare, C.MARK)
    take(iq, "iarab-quran", W); take(ih, "iarab-hadith", W)
    # ── TRAIN · Tashkeela sample (support; endings only)
    tk = work / "tashkeela_sample.jsonl"
    if tk.exists() and not A.no_tashkeela:
        rows = []
        for l in tk.read_text(encoding="utf-8").splitlines():
            if not l.strip(): continue
            r = json.loads(l); vs = [clean(w) for w in r["words"]]; vs = [v for v in vs if bare(v)]
            rows.append(row("tk:%s:%d" % (sha(r["book"])[:8], r["k"]), "tashkeela", "train", r["book"], [bare(v) for v in vs], [v if T.wcode(v) >= 1 else None for v in vs]))
        take(rows, "tashkeela", Wout)
    else: rep["sources"]["tashkeela"] = {"items": 0, "note": "not built (no WORK/tashkeela_sample.jsonl, or --no-tashkeela)"}
    # ── DEV
    for r in read_jsonl(ROOT / "content/eval/typed_sentences.jsonl"):
        v = (r.get("expect") or {}).get("vowelled")
        if not v or r.get("kind") == "verb": continue
        vs = [clean(w) for w in v.split()]; vs = [x for x in vs if bare(x)]
        dev.append(dict(row(r["id"], "dev-typed", "dev", r.get("kind") or "", [bare(x) for x in vs], vs), genre=r.get("kind") or ""))
    for r in read_jsonl(ROOT / "content/eval/devside_vowel.jsonl"):
        vs = [clean(w) for w in r["text"].split()]; vs = [x for x in vs if bare(x)]; imp = (r.get("source") or {}).get("corpus") == "tanzil-simple"
        dev.append(dict(row(r["id"], "dev-side", "dev", (r.get("source") or {}).get("book") or "", [bare(x) for x in vs], vs, implicit=imp), genre=r.get("genre") or ""))
    for r in read_jsonl(ROOT / "content/eval/roles_dev.jsonl"):
        if r.get("inapp") or not (4 <= r.get("n", 0) <= 25): continue
        dev.append(dict(role_row(r, "dev-roles", "dev"), genre="quran"))
    dev += I372.dev_rows(row, clean, bare, C.MARK)
    for r in R:
        if r["id"] in devids: dev.append(dict(owner_row(r, "owner-dev", "dev"), genre="owner " + r["id"].split("-")[0]))
        elif r.get("split") == "test": test.append(dict(owner_row(r, "owner-test", "test"), genre="owner " + r["id"].split("-")[0]))
    # ── the proof pass on what is written: no training row collides with TEST / DEV / the sūras; no outside-corpus row with any owner record
    bad = collections.Counter()
    for r in train:
        h = (Wout if r["source"] == "tashkeela" else W).hit(r["words"], r["id"] if r["source"] == "owner" else None) or I372.locked_hit(r["words"])
        if h: bad[r["source"] + " → " + h] += 1
    ids = collections.Counter(r["id"] for r in train + dev + test); dup = [i for i, c in ids.items() if c > 1]
    rep["proof"] = {"training rows re-checked": len(train), "collisions left": dict(bad), "ids in two splits or twice": len(dup),
                    "owner test ids in train / dev": sum(1 for r in train + dev if r["id"] in {x["id"] for x in test})}
    ok = not bad and not dup and not rep["proof"]["owner test ids in train / dev"]
    # ── write
    files = {}
    for name, rows in (("train", train), ("dev", dev), ("test", test)):
        p = work / (name + ".jsonl"); p.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
        by = collections.Counter(); wd = collections.Counter(); en = collections.Counter(); rl = collections.Counter()
        for r in rows: by[r["source"]] += 1; wd[r["source"]] += len(r["words"]); en[r["source"]] += sum(1 for e in r["end"] if e); rl[r["source"]] += sum(1 for e in r["role"] if e)
        files[name] = {"sha256": hashlib.sha256(p.read_bytes()).hexdigest(), "rows": len(rows), "by_source": {s: {"rows": by[s], "words": wd[s], "endings": en[s], "roles": rl[s]} for s in sorted(by)}}
    endc = collections.Counter(e for r in train for e in r["end"] if e); rolc = collections.Counter(e for r in train for e in r["role"] if e)
    sets = collections.defaultdict(lambda: collections.Counter())
    for name, rows in (("train", train), ("dev", dev), ("test", test)):
        for r in rows:
            if r["source"].startswith("owner"): sets[r["id"].split("-")[0]][name + " records"] += 1; sets[r["id"].split("-")[0]][name + " words"] += len(r["words"]); sets[r["id"].split("-")[0]][name + " endings"] += sum(1 for e in r["end"] if e)
    rep["owner_sets"] = {k: dict(v) for k, v in sorted(sets.items())}; rep["guards"] = dict(guard)
    man = {"_": "v371-M — the split of the app's own fine-tuned model (tools/ml/ft_data.py build). TRAIN: the shelf, the role corpus' TRAIN sūras (roles_split.json), the owner's TRAIN records less the DEV slice, a Tashkeela sample of the TRAIN books (corpus_split.json). DEV: typed_sentences (vowelled gold), devside_vowel, roles_dev (graded verses), the owner DEV slice. TEST: the owner's TEST records. The locked sets are not opened; the retired role set (v371-R) is no source.",
           "seed": SEED, "commit_page_bytes": (ROOT / "prototype/reader.html").stat().st_size, "end_classes": END_CLASSES, "roles": ROLES,
           "owner_dev_slice": sorted(devids), "owner_test": sorted(r["id"] for r in test), "owner_sets": rep["owner_sets"], "second_check": rep.get("second_check"), "files": files, "train_end_classes": dict(endc.most_common()), "train_roles": dict(rolc.most_common()),
           "hosts": len(hosts), "licenses": LICENSE, "tashkeela_sample": json.loads((work / "tashkeela_sample.json").read_text(encoding="utf-8")) if (work / "tashkeela_sample.json").exists() and not A.no_tashkeela else None}
    if not A.dry: (ROOT / "tools/ml/ft_split.json").write_text(json.dumps(man, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    rd_ = ROOT / "research/ft-model"
    if not A.dry: rd_.mkdir(parents=True, exist_ok=True)
    if not A.dry: (rd_ / "leakage-v371.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    L = ["v371-M — LEAKAGE REPORT of the fine-tuning data (tools/ml/ft_data.py build, %s)" % rep["made"], "",
         "The wall (what a training item must not touch):"] + ["  %-62s %7d" % (k, v) for k, v in rep["wall"].items()] + ["", "Training sources (items in → dropped by reason → kept):"]
    for s, c in rep["sources"].items():
        L.append("  " + s); L += ["    %-58s %8s" % (k, v) for k, v in c.items()]
    L += ["", "The owner's records by set (records / words / words with an ending label):"] + ["  %-8s %s" % (k, "  ".join("%s %d" % kv for kv in sorted(v.items()))) for k, v in rep["owner_sets"].items()]
    if rep.get("second_check"): L += ["", "A second check applied here (TRAIN records only; the gold file does not carry it yet): " + ", ".join("%s (sha256 %s…)" % kv for kv in rep["second_check"]["files"].items())] + ["  %-62s %7d" % kv for kv in sorted(rep["second_check"]["counts"].items())]
    if guard: L += [""] + ["  %-62s %7d" % kv for kv in sorted(guard.items())]
    L += ["", "Proof pass on the written train.jsonl:"] + ["  %-62s %s" % (k, v) for k, v in rep["proof"].items()]
    L += ["", "Files:"] + ["  %-6s %6d rows  %s" % (n, f["rows"], "  ".join("%s %d rows / %d words / %d endings / %d roles" % (s, x["rows"], x["words"], x["endings"], x["roles"]) for s, x in f["by_source"].items())) for n, f in files.items()]
    L += ["", "RESULT: " + ("CLEAN — no training row shares six words, a whole short item or its bare text with a TEST or DEV item or a DEV / RETIRED (formerly LOCKED) sūra." if ok else "NOT CLEAN — see «collisions left».")]
    if not A.dry: (rd_ / "leakage-v371.txt").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))
    if not ok: sys.exit(1)


def cmd_bundle(A):
    """the zip the owner uploads to a GPU notebook: the trainer, train.jsonl (the sources asked for) and dev.jsonl — NEVER the test"""
    import zipfile
    work = pathlib.Path(A.work); srcs = set(A.sources.split(",")); n = collections.Counter()
    tr = [l for l in (work / "train.jsonl").read_text(encoding="utf-8").splitlines() if l.strip() and json.loads(l)["source"] in srcs]
    for l in tr: n[json.loads(l)["source"]] += 1
    dv = (work / "dev.jsonl").read_text(encoding="utf-8")
    assert not any(json.loads(l)["split"] != "train" for l in tr) and "owner-test" not in dv
    readme = "Qissa — fine-tuning bundle (tools/ml/ft_data.py bundle, %s)\ntrain.jsonl: %s\ndev.jsonl: the DEV parts (no TEST record is in this file or anywhere in the bundle)\n%s\nRun: see tools/ml/ft_colab.ipynb\n" % (
        time.strftime("%Y-%m-%d", time.gmtime()), dict(n), "CONTAINS Tashkeela text (GPL-2.0): a model trained on it is an experiment, not a shippable file." if "tashkeela" in n else "Main sources only (the stories, the owner's records, Qurʾān verses).")
    with zipfile.ZipFile(A.out, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("work/train.jsonl", "\n".join(tr) + "\n"); z.writestr("work/dev.jsonl", dv); z.writestr("README.txt", readme)
        z.write(ROOT / "tools/ml/ft_train.py", "ft_train.py")
    print("bundle → %s (%.1f MB): %s; dev rows %d; the test is not in it" % (A.out, os.path.getsize(A.out) / 1e6, dict(n), len(dv.splitlines())))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    q = sub.add_parser("quran"); q.add_argument("--raw", required=True); q.add_argument("--work", required=True)
    t = sub.add_parser("tashkeela"); t.add_argument("--raw", required=True); t.add_argument("--work", required=True); t.add_argument("--target", type=int, default=60000); t.add_argument("--done-dir", default="")
    b = sub.add_parser("build"); b.add_argument("--work", required=True); b.add_argument("--no-tashkeela", action="store_true"); b.add_argument("--no-roles", action="store_true"); b.add_argument("--no-quran-wall", action="store_true"); b.add_argument("--dry", action="store_true")
    b.add_argument("--second-check", action="append", help="a second_check_train.jsonl the gold file does not carry yet (TRAIN rows): C applied, D / E held"); b.add_argument("--artefacts", action="append", help="the list of typed words that carry source vowels but no ending (TRAIN rows are read)")
    z = sub.add_parser("bundle"); z.add_argument("--work", required=True); z.add_argument("--out", required=True); z.add_argument("--sources", default="shelf,quran-roles,owner")
    A = ap.parse_args(); {"quran": cmd_quran, "tashkeela": cmd_tashkeela, "build": cmd_build, "bundle": cmd_bundle}[A.cmd](A)
