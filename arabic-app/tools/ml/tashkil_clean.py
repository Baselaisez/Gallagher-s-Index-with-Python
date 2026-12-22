# -*- coding: utf-8 -*-
"""(v373-ML) THE CLEAN CORPUS for Tashkil369's prior — shippable sources only, nothing derived from GPL data (the owner, 2026-12-22: «keep
on with option 1 … permissive data»). What tools/ml/tashkil_extract.py wrote from Tashkeela (GPL-2.0), written here from:
  · the shelf's stories — their authored vowels (ours), sentence by sentence from content/samples (the surface and its punctuation);
  · the Qurʾān's own vowels — the TRAIN sūras' verses (the role corpus' text as tools/ml/ft_data.py build holds it: «quran-roles»).
Which items may be read is decided by WORK/train.jsonl (tools/ml/ft_data.py build): only the shelf sentences and verses that passed ITS wall
(no six words shared with an owner TEST record, a DEV item, a DEV-side sentence, a verse of a DEV or retired (formerly locked) sūra) are
taken. On top, the n-gram wall tashkil_extract.py applies is applied again (machine only, nothing printed): a run sharing six words with
content/eval/locked_vowel.jsonl, devside_vowel.jsonl or typed_sentences.jsonl, or holding a 4–5-word one of them whole, is dropped.
HELD OUT, written as measure files in the devside shape ({id, genre, text, code}) for `node tools/eval_locked_vowel.js --file`:
  · shelf_hold.jsonl — every shelf sentence whose sha1("v373-shelf|" + id) starts below «4» (a quarter): never trained on;
  · owner_train.jsonl — the owner's TRAIN records (WORK/train.jsonl «owner»): never trained on (his register, measured clean);
  · trainside.jsonl — every 33rd training run, the one train_tashkil.py holds out (k % 33 == 32): the calibration's train-side file.

  python3 -I tools/ml/tashkil_clean.py --work WORK --out OUT      → OUT/{lex.tsv, sents.txt, extract.json, shelf_hold.jsonl, owner_train.jsonl, trainside.jsonl}
then  python3 tools/ml/train_tashkil.py --work OUT --corpus-name … --licence … [--write-to FILE]
"""
import argparse, collections, hashlib, json, os, pathlib, re, sys

ap = argparse.ArgumentParser(); ap.add_argument("--work", required=True); ap.add_argument("--out", required=True)
ap.add_argument("--sources", default="shelf,quran-roles")
ap.add_argument("--corp", default="", help="(v373, EXPERIMENT only) v373-CORP's vowelled Shamela matn (corpus.jsonl) added — ship:false: the editors' vowels")
ap.add_argument("--corp-classes", default="", help="edition classes taken from --corp (e.g. a,b); empty = all"); A = ap.parse_args()
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "ml"))
import tk369 as T
import tashkil_common as C


def test_grams():
    """tashkil_extract.py's wall without the stories (the stories are the training text here): the locked set, the DEV-side twin and the
    DEV typed sentences, by machine — 6-grams of each, and the 4–5-word ones whole"""
    g = {4: set(), 5: set(), 6: set()}
    def add(words):
        f = [re.sub("[^ء-ي]", "", T.fold(T.clean_tok(w))) for w in words]; f = [x for x in f if x]
        if len(f) >= 6:
            for i in range(len(f) - 5): g[6].add(" ".join(f[i:i + 6]))
        elif len(f) >= 4: g[len(f)].add(" ".join(f))
    for fn in ("locked_vowel.jsonl", "devside_vowel.jsonl"):
        for line in (ROOT / "content/eval" / fn).read_text(encoding="utf-8").splitlines():
            if line.strip(): add(json.loads(line)["text"].split())
    for line in (ROOT / "content/eval/typed_sentences.jsonl").read_text(encoding="utf-8").splitlines():
        if line.strip():
            r = json.loads(line); add(((r.get("expect") or {}).get("vowelled") or r.get("text") or "").split())
    return g


def hit(fo, G):
    n = len(fo)
    for k in (6, 5, 4):
        if k == 6 and n >= 6 and any(" ".join(fo[i:i + 6]) in G[6] for i in range(n - 5)): return True
        if k < 6 and n >= k and G[k] and any(" ".join(fo[i:i + k]) in G[k] for i in range(n - k + 1)): return True
    return False


def held(i): return hashlib.sha1(("v373-shelf|" + i).encode("utf-8")).hexdigest()[0] < "4"


def rec(i, genre, toks):
    t = " ".join(toks); return {"id": i, "genre": genre, "text": t, "code": "".join(str(T.wcode(T.clean_tok(w))) for w in t.split()), "by": "ml373"}


def main():
    out = pathlib.Path(A.out); out.mkdir(parents=True, exist_ok=True); srcs = set(A.sources.split(","))
    rows = [json.loads(l) for l in (pathlib.Path(A.work) / "train.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    assert all(r["split"] == "train" for r in rows)
    keep = {r["id"] for r in rows if r["source"] == "shelf"}
    G = test_grams(); st = collections.Counter(); runs = []; hold = []; owner = []
    # the shelf: the sentences ft_data's wall kept, read from the packages with their punctuation
    for p in sorted((ROOT / "content/samples").iterdir()):
        if not (p / "chapters").is_dir() or "shelf" not in srcs: continue
        for cf in sorted((p / "chapters").glob("*.json"), key=lambda f: int(f.stem) if f.stem.isdigit() else 0):
            ch = json.loads(cf.read_text(encoding="utf-8")); n = ch.get("chapter")
            for sen in ch.get("sentences", []):
                i = "%s:%s:%s" % (p.name, n, sen["id"])
                if i not in keep: st["shelf sentences outside ft_data's wall (not read)"] += 1; continue
                toks = [((t.get("surface") or {}).get("full") or "") + (t.get("punctAfter") or "") for t in sen.get("tokens", []) if (t.get("surface") or {}).get("full")]
                if held(i): hold.append(rec(i, "shelf", toks)); st["shelf sentences held out (shelf_hold.jsonl)"] += 1; continue
                for u in T.units(" ".join(toks)): runs.append(("shelf", u))
                st["shelf sentences trained"] += 1
    for r in rows:
        if r["source"] == "quran-roles" and "quran-roles" in srcs:
            v = [x for x in (r.get("vow") or []) if x]
            if len(v) == len(r["words"]): runs.append(("quran", v)); st["verses trained"] += 1
            else: st["verses without every word vowelled (not read)"] += 1
        elif r["source"] == "owner":
            owner.append(rec(r["id"], "owner " + (r.get("group") or ""), [v or w for v, w in zip(r.get("vow") or [None] * len(r["words"]), r["words"])]))
    if A.corp:   # walled again here against the shelf and WORK's DEV / TEST rows too (tashkil_silver.grams), machine only
        import tashkil_silver as SV
        G2 = SV.grams(A.work); cls = set(x for x in A.corp_classes.split(",") if x)
        with open(A.corp, encoding="utf-8") as f:
            for l in f:
                r = json.loads(l)
                if "_meta" in r or (cls and r.get("edition_class") not in cls): continue
                for u in T.units(" ".join(r["words"])):
                    if SV.hit(SV.fold6(u), G2): st["corp runs dropped by the wall (shelf, DEV, TEST, locked, devside, typed)"] += 1; continue
                    runs.append(("corp", u))
        st["corp classes"] = A.corp_classes or "all"
    lex = collections.defaultdict(collections.Counter); trainside = []; k = 0
    with open(out / "sents.txt", "w", encoding="utf-8") as so:
        for src, u in runs:
            ws = [T.clean_tok(t) for t in u]; fo = [re.sub("[^ء-ي]", "", T.fold(w)) for w in ws]
            if hit([x for x in fo if x], G): st["runs dropped by the test wall (%s)" % src] += 1; continue
            outw = []
            for t, w in zip(u, ws):
                code = T.wcode(w); cw = C.canon(w) if code else ""
                bw = T.bare(cw) if cw else T.bare(w)
                if code == 2: lex[bw][cw] += 1; st["fully vowelled words"] += 1
                outw.append((cw if code == 2 else ("?" + (cw or w))) + t[len(w):])
            if len(u) < 3: continue
            if k % 33 == 32 and src != "corp": trainside.append(rec("ts:%d" % k, "trainside " + src, u))
            so.write(" ".join(outw) + "\n"); k += 1; st["sampled runs"] += 1; st["sampled words"] += len(u); st["words " + src] += len(u)
    with open(out / "lex.tsv", "w", encoding="utf-8") as o:
        for bw in sorted(lex):
            for v, c in sorted(lex[bw].items(), key=lambda x: -x[1]): o.write("%s\t%s\t%d\n" % (bw, v, c))
    st["lexicon keys"] = len(lex); st["words"] = st["sampled words"]
    for name, L in (("shelf_hold.jsonl", hold), ("owner_train.jsonl", owner), ("trainside.jsonl", trainside)):
        (out / name).write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in L), encoding="utf-8"); st["written " + name] = len(L)
    st["corpus"] = "the shelf's authored vowels (ours) + the Qurʾān's own vowels (TRAIN sūras) — no GPL data"
    (out / "extract.json").write_text(json.dumps(dict(st), ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(dict(st), ensure_ascii=False, indent=1))


main()
