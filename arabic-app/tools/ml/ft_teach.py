# -*- coding: utf-8 -*-
"""(v373-ML) The owner's GPU for the two things this CPU cannot do, both from BARE public-domain matn (tools/ml/colab/teach_v2.ipynb):
(a) the students distilled again on the labelled rows PLUS a bare transfer set (ft_distill.py --transfer), and (b) the teacher's SILVER:
it vowels the bare set and writes each word with its confidence; the file comes back for the clean Tashkil prior (tools/ml/tashkil_silver.py).

  python3 -I tools/ml/ft_teach.py bare --corpus CORPUS.jsonl --work WORK --out bare.jsonl.gz [--max-words N]   (OUR side: the transfer set)
  python ft_teach.py silver --work work --base BASE --run TEACHER --rows bare.jsonl.gz --out DIR [--minutes 60] [--calib calib_nodevside.json]
                                                                                           (the notebook: resumable by chunk, in Drive)
THE BARE SET. v373-CORP chose its books from a vowelled dump of Shamela (CLAUDE.md «v373-CORP»); THIS FILE CARRIES LETTERS ONLY — every
mark is stripped, so no editor's vowelling travels in it, and the editors'-rights question of the vowels does not arise for it (the
words are the classical authors'). Runs are cut at the strong stops, 4–40 words. The WALL (machine only, nothing printed): a run sharing six
consecutive words — or holding a whole 4–5-word one — with the locked vowel set, the DEV-side twin, the DEV typed sentences, any sentence
of the shelf, or any DEV / TEST row of WORK is dropped (tashkil_silver.grams, the same wall as the CPU silver).
THE SILVER. Per word: the diac head's best class per letter → the vowelled word, and the smallest letter probability (calibrated with the
temperatures fitted on DEV WITHOUT dev-side — `--calib`). Written gzip, one line a run: {"id", "g", "w": [["a,o,un", p], …]} — each letter's class (ft_train.DIAC; the letters are the
bare set's own); the bar
(0.93, chosen on DEV without dev-side) is applied on OUR side, so the file keeps every word.
"""
import argparse, gzip, hashlib, json, os, pathlib, re, sys, time

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))


def cmd_bare(A):
    import tk369 as T, ft_data as D, tashkil_silver as SV
    G = SV.grams(A.work); n = w = drop = 0; seen = set()
    with open(A.corpus, encoding="utf-8") as f, gzip.open(A.out, "wt", encoding="utf-8") as o:
        for l in f:
            r = json.loads(l)
            if "_meta" in r: continue
            for u in T.units(" ".join(r.get("words") or r.get("w") or [])):
                ws = [re.sub("[^ء-ي]", "", D.bare(T.clean_tok(t))) for t in u]; ws = [x for x in ws if x]
                if not 4 <= len(ws) <= 40: continue
                if SV.hit(SV.fold6(ws), G): drop += 1; continue
                k = hashlib.sha1(" ".join(ws).encode("utf-8")).hexdigest()[:16]
                if k in seen: continue
                seen.add(k); o.write(json.dumps({"id": "bare:%s" % k, "source": "bare", "split": "train", "group": "b%s" % (r.get("book") or r.get("b")), "words": ws}, ensure_ascii=False) + "\n")
                n += 1; w += len(ws)
            if A.max_words and w >= A.max_words: break
    man = {"rows": n, "words": w, "dropped_by_the_wall": drop, "letters_only": True, "made": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "note": "bare letters of PD classical matn (v373-CORP's books); every mark stripped; walled against locked / devside / DEV / TEST / the shelf by machine"}
    pathlib.Path(A.out + ".manifest.json").write_text(json.dumps(man, ensure_ascii=False, indent=1)); print(json.dumps(man, ensure_ascii=False))


def cmd_silver(A):
    import numpy as np, torch
    import ft_train as F, ft_calib as K
    from transformers import BertTokenizer
    base = F.ensure_base(A.base); device = torch.device("cuda" if torch.cuda.is_available() else "cpu"); amp = device.type == "cuda"
    if A.threads: torch.set_num_threads(A.threads)
    tok = BertTokenizer.from_pretrained(base, do_lower_case=False); P = F.Pieces(tok, 128); pad = tok.pad_token_id
    model, m = F.load_run(A.run, base, torch, device)
    Tm = json.loads(pathlib.Path(A.calib).read_text())["T"] if A.calib else K.load_T(A.run)
    DIAC = F.DIAC; out = pathlib.Path(A.out); out.mkdir(parents=True, exist_ok=True); t0 = time.time()
    op = gzip.open if A.rows.endswith(".gz") else open
    def chunks():
        buf = []
        with op(A.rows, "rt", encoding="utf-8") as f:
            for l in f:
                if not l.strip(): continue
                r = json.loads(l); assert r.get("split", "train") != "test" and r.get("source") != "owner-test", "a TEST row in the bare set"
                buf.append(r)
                if len(buf) >= A.chunk: yield buf; buf = []
        if buf: yield buf
    done = words = 0
    for ci, rows in enumerate(chunks()):
        f = out / ("silver_%05d.jsonl.gz" % ci)
        if f.exists(): done += 1; continue   # resumable: a chunk written is a chunk done
        if A.minutes and (time.time() - t0) / 60 > A.minutes: print("time budget reached (%d min): %d chunks this session" % (A.minutes, done), flush=True); break
        S = F.make_samples(rows, P, model.tasks, train=False); PR = F.infer(model, S, rows, A.bs, pad, device, torch, amp)
        tmp = str(f) + ".tmp"
        with gzip.open(tmp, "wt", encoding="utf-8") as o:
            for ri, r in enumerate(rows):
                W = []
                for i, w in enumerate(r["words"]):
                    pd = PR["diac"][ri][i] if "diac" in PR else None
                    if not pd: W.append(["", 0.0]); continue
                    pd = [K.scale(q, Tm.get("diac", 1.0)) if q else q for q in pd]; cl = []; lo = 1.0
                    for j, ch in enumerate(w):
                        if j >= len(pd) or not pd[j]: cl = None; break
                        ks = [0.0] * len(DIAC)
                        for k, p in enumerate(pd[j]): ks[F.DKEYI[k]] += p
                        b = max(range(len(ks)), key=lambda k: ks[k]); lo = min(lo, ks[b]); cl.append(DIAC[b])
                    W.append([",".join(cl), round(lo, 4)] if cl else ["", 0.0])
                o.write(json.dumps({"id": r["id"], "g": r.get("group"), "w": W}, ensure_ascii=False) + "\n"); words += len(W)
        os.replace(tmp, f); done += 1
        print("chunk %d: %d rows, %.0f min so far, %d words this session" % (ci, len(rows), (time.time() - t0) / 60, words), flush=True)
    print("silver: %d chunks written in this session; %d words" % (done, words))


def cmd_bundle(A):
    """qissa_teach_v373.zip: teach/ = the four scripts (this tree's), bare/bare_v373.jsonl.gz, manifest.json (hashes, sizes, the note)"""
    import zipfile
    files = ["ft_train.py", "ft_distill.py", "ft_calib.py", "ft_teach.py"]; man = json.loads(pathlib.Path(A.rows + ".manifest.json").read_text())
    man.update({"kind": "teach_v2 bundle (v373): BARE letters only — no vowel mark of any edition, no TEST row, no GPL row", "made": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                "sha256": {f: hashlib.sha256((HERE / f).read_bytes()).hexdigest() for f in files}, "bare_sha256": hashlib.sha256(pathlib.Path(A.rows).read_bytes()).hexdigest()})
    with zipfile.ZipFile(A.out, "w", zipfile.ZIP_STORED) as z:
        for f in files: z.write(HERE / f, f)
        z.write(A.rows, "bare/bare_v373.jsonl.gz"); z.writestr("manifest.json", json.dumps(man, ensure_ascii=False, indent=1))
    print("teach bundle → %s (%.1f MB): %d rows, %d words" % (A.out, os.path.getsize(A.out) / 1e6, man["rows"], man["words"]))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["bare", "silver", "bundle"]); ap.add_argument("--corpus"); ap.add_argument("--work"); ap.add_argument("--out", required=True)
    ap.add_argument("--max-words", type=int, default=0); ap.add_argument("--base"); ap.add_argument("--run"); ap.add_argument("--rows"); ap.add_argument("--calib", default="")
    ap.add_argument("--minutes", type=float, default=0); ap.add_argument("--chunk", type=int, default=4000); ap.add_argument("--bs", type=int, default=64); ap.add_argument("--threads", type=int, default=0)
    A = ap.parse_args(); {"bare": cmd_bare, "silver": cmd_silver, "bundle": cmd_bundle}[A.cmd](A)
