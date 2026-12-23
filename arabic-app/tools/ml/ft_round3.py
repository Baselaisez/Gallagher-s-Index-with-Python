# -*- coding: utf-8 -*-
"""(v374-ML) Colab round 3 (tools/ml/colab/round3.ipynb): a teacher that has never seen the SELECTION set, and the 6-layer student trained
4.3 x longer from it. This file makes the bundle on our side and travels in it for the notebook's audit, bars and report.

  python3 -I tools/ml/ft_round3.py build --work WORK --bare bare_v373.jsonl.gz --books shamela373_books.json --out DIR [--tiny] [--extra-wall D.bin]
  python3 -I tools/ml/ft_round3.py digests --csv FILE --column harekesiz --out D.bin   (whoever may open FILE: keyed digests of its four-word
                                                          runs; prints a count; for --extra-wall, which stays on our side: not in the bundle)
  python ft_round3.py audit --dir r3                      (the notebook, BEFORE any training; it stops on any finding)
  python ft_round3.py bars --work r3/work --run RUN       (the notebook: each head's certain bar, on the selection set)
  python ft_round3.py report --root R3 --work r3/work     (the notebook: the table, and the rule written below)

WHY THIS RUN (evidence, round 2): s6's key rose .7957 -> .8610 up to its last step (7,000), at 1.37 passes; its teacher stands at .9009. The
rate falls to zero at the last step, so a rise there is no proof that more steps help: hence the 7,000-step control. Round 2's transfer
cap took the FIRST 150,000 rows of a file in book order: 46 of 236 books. Here the rows are in hash order, from every book.
THE SELECTION SET is carved from TRAIN material only, by hash, whole units: whole stories / books of the shelf (each <= 4,500 words), whole
suras (each <= 1,500 words; the same suras leave both Quran sources), whole owner records, whole hadiths, about 10 % of each source's words. A TRAIN or transfer
row sharing six words with it (or a whole 4-5-word item) is dropped. Step, temperature and bar are chosen THERE; typed DEV, the owner's DEV
slice and devside are not in the bundle. Limit: round 2's teacher had read these rows, which is why this round trains its own teacher.
RIGHTS: allow-list below. No GPL row (round 2's dev.jsonl carried 2,750 devside rows, Tashkeela's, for the step choice: none here), no
vowelled text of v373-CORP (letters only), and the 2006 irab book's role / case labels are taken out of the Quran rows, not only unused.
THE RULE, written before the run: the long student is this round's student if its key on the selection set is not below the control's; else
the control. One seed each (374): no seed is chosen. Whether it replaces the v373 student is decided on our side, by report on the measuring
sets once, and by the owner's new sentences in final_test.ipynb.
"""
import argparse, collections, gzip, hashlib, json, os, pathlib, re, sys, time, zipfile

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
KEY = b"qissa-r3"; SEED = 374; SHARE = 0.10; UNIT_MAX = {"shelf": 4500, "quran": 1500}; TRANSFER = 450000
SEL = {"shelf": "sel-shelf", "quran-roles": "sel-quran", "iarab-quran": "sel-iarab-quran", "iarab-hadith": "sel-iarab-hadith", "owner": "sel-owner"}
ALLOWED = {"shelf": "own (the stories' authored analysis)", "owner": "own (the owner's gold)", "quran-roles": "text: the Quran's own words and vowels; no label of any book",
           "iarab-quran": "text: the Qurʾān; labels: classical iʿrāb books (authors d. 338–756 H) — public domain",
           "iarab-hadith": "ḥadīth text and labels as quoted and stated by classical authors (d. 616–911 H) — public domain; the editions' notes are not used"}
SCRIPTS = ["ft_train.py", "ft_distill.py", "ft_calib.py", "ft_final_test.py", "ft_round3.py", "sinav.py"]
LETTERS = re.compile("^[ء-غف-ي]+$")
MINN = 300; TARGET = 0.995


def rows_of(p):
    op = gzip.open if str(p).endswith(".gz") else open
    with op(p, "rt", encoding="utf-8") as f:
        for l in f:
            if l.strip(): yield json.loads(l)
def sha256(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def h01(s): return int(hashlib.sha1(("r3|" + s).encode("utf-8")).hexdigest()[:12], 16) / 16 ** 12
def fold(words): return [x for x in (re.sub("[أإآ]", "ا", re.sub("[^ء-ي]", "", w)).replace("ى", "ي") for w in words) if x]   # = ft_data.fold on bare words
def dig(s): return hashlib.blake2b(s.encode("utf-8"), digest_size=8, key=KEY).digest()
def items(words):
    """what a protected text puts behind the wall: its six-word runs, and a 4-5-word text whole"""
    f = fold(words)
    return [" ".join(f[i:i + 6]) for i in range(len(f) - 5)] if len(f) >= 6 else ([" ".join(f)] if len(f) >= 4 else [])
def hit(words, G):
    f = fold(words)
    return any(dig(" ".join(f[i:i + n])) in G for n in (6, 5, 4) for i in range(len(f) - n + 1))
def unit(r):
    """the whole unit a row belongs to: never cut between training and selection"""
    s = r["source"]
    if s in ("quran-roles", "iarab-quran"): return "quran|" + r["group"]
    if s == "iarab-hadith": return "hadith|" + ":".join(r["id"].split(":")[:3])
    return s + "|" + (r["id"] if s == "owner" else r["group"])


def cmd_build(A):
    import ft_data as D, ft_iarab372 as I
    work = pathlib.Path(A.work); out = pathlib.Path(A.out); (out / "work").mkdir(parents=True, exist_ok=True); rep = {}
    T = [r for r in rows_of(work / "train.jsonl") if r.get("ship")]
    if any(r["source"] not in ALLOWED or r["split"] != "train" or "GPL" in r["license"] for r in T): sys.exit("!! a row outside the allow-list")
    for r in T:   # the 2006 book's labels leave the file
        if r["source"] == "quran-roles": r["license"] = ALLOWED["quran-roles"]; r["teach"] = ["end", "diac"]; r.pop("role", None); r.pop("case", None)
    # the wall: owner TEST, every DEV text, devside, every non-TRAIN sura (ft_data.build_wall) + the locked vowel set: by machine, as digests
    W, n = D.build_wall(work, with_owner_all=False); G = {dig(x) for x in W.g6} | {dig(x) for x in W.short}
    for fn in ("locked_vowel.jsonl", "devside_vowel.jsonl"):
        for r in rows_of(D.ROOT / "content/eval" / fn): G.update(dig(x) for x in items(D.bare(w) for w in r["text"].split()))
    for fn in ("locked_roles371.jsonl", "roles371_open.jsonl"):   # as shamela373.py: read by the machine, only digests are kept
        for r in rows_of(D.ROOT / "content/eval" / fn): G.update(dig(x) for x in items(D.bare(w) for w in (r.get("text", "").split() or [x["w"] for x in r.get("words", [])])))
    raw = pathlib.Path(A.extra_wall).read_bytes() if A.extra_wall else b""; GX = {raw[i:i + 8] for i in range(0, len(raw), 8)}; n0 = len(T)
    T = [r for r in T if not hit(r["words"], GX)]; rep["extra_wall"] = {"digests": len(GX), "labelled_rows_dropped": n0 - len(T)}; xw = 0
    n0 = len(T); T = [r for r in T if not hit(r["words"], G) and not I.locked_hit(r["words"])]; rep["labelled_rows_dropped_by_the_wall"] = n0 - len(T)
    # the selection set: whole units in hash order until 10 % of the source's words
    size = collections.defaultdict(collections.Counter)
    for r in T: size[unit(r).split("|")[0]][unit(r)] += len(r["words"])
    take = set()
    for kind, c in size.items():
        goal = SHARE * sum(c.values()); got = 0
        for u in sorted(c, key=h01):
            if got >= goal: break
            if c[u] > UNIT_MAX.get(kind, 10 ** 9): continue
            if got + c[u] > 1.3 * goal: continue
            take.add(u); got += c[u]
        rep.setdefault("selection_share", {})[kind] = [got, sum(c.values()), sum(1 for u in c if u in take), len(c)]
    dev = [dict(r, source=SEL[r["source"]], split="dev") for r in T if unit(r) in take]; T = [r for r in T if unit(r) not in take]
    GS = {dig(x) for r in dev for x in items(r["words"])}; n0 = len(T); T = [r for r in T if not hit(r["words"], GS)]; rep["train_rows_dropped_for_the_selection_set"] = n0 - len(T)
    # the transfer rows: letters only, hash order (every book), walled again against the selection set
    books = {"b" + str(b["book_id"]) for b in json.loads(pathlib.Path(A.books).read_text(encoding="utf-8"))["list"]}; pick = []; wall = 0
    allr = [(h01(r["id"]), r) for r in rows_of(A.bare)]; allr.sort(key=lambda x: x[0])
    for _, r in allr:
        if len(pick) >= (600 if A.tiny else TRANSFER): break
        if GX and hit(r["words"], GX): xw += 1; continue
        if hit(r["words"], G) or hit(r["words"], GS) or I.locked_hit(r["words"]): wall += 1; continue
        assert r["group"] in books and all(LETTERS.match(w) for w in r["words"]), r["id"]
        pick.append({"id": r["id"], "source": "bare", "split": "train", "group": r["group"], "words": r["words"]})
    rep["transfer_rows_dropped_by_the_walls"] = wall; rep["extra_wall"]["transfer_rows_dropped"] = xw
    if A.tiny: T = sorted(T, key=lambda r: h01(r["id"]))[:400]; dev = sorted(dev, key=lambda r: h01(r["id"]))[:150]
    for name, R in (("train", T), ("dev", dev)): (out / "work" / (name + ".jsonl")).write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in R), encoding="utf-8")
    with gzip.open(out / "bare.jsonl.gz", "wt", encoding="utf-8") as o:
        for r in pick: o.write(json.dumps(r, ensure_ascii=False) + "\n")
    (out / "wall.bin").write_bytes(b"".join(sorted(G)))
    for f in SCRIPTS: (out / f).write_bytes((HERE / f).read_bytes())
    cnt = lambda R: {s: [sum(1 for r in R if r["source"] == s), sum(len(r["words"]) for r in R if r["source"] == s)] for s in sorted({r["source"] for r in R})}
    man = {"made": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "kind": "round 3 (v374)" + (" TINY: a check of the notebook" if A.tiny else ""), "tiny": bool(A.tiny), "gpl_rows": 0, "test_rows": 0,
           "train_rows_words": cnt(T), "selection_rows_words": cnt(dev), "selection_units": sorted(u for u in take if not u.startswith("owner")), "transfer_rows": len(pick), "transfer_words": sum(len(r["words"]) for r in pick),
           "transfer_books": len({r["group"] for r in pick}), "wall_digests": len(G), "built": rep}
    man["sha256"] = {str(p.relative_to(out)): sha256(p) for p in sorted(out.rglob("*")) if p.is_file() and p.name != "manifest.json" and p.suffix != ".zip"}
    (out / "manifest.json").write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding="utf-8")
    z = out / "qissa_round3_v374.zip"
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zz:
        for k in list(man["sha256"]) + ["manifest.json"]: zz.write(out / k, k)
    print(json.dumps({k: v for k, v in man.items() if k not in ("sha256", "selection_units")}, ensure_ascii=False, indent=1)); print(z, os.path.getsize(z))


def cmd_digests(A):
    import csv
    with open(A.csv, encoding="utf-8-sig", newline="") as f: R = [fold(r[A.column].split()) for r in csv.DictReader(f)]
    D = {dig(" ".join(f[i:i + 4])) for f in R for i in range(len(f) - 3)}; pathlib.Path(A.out).write_bytes(b"".join(sorted(D))); print("%d rows → %d digests" % (len(R), len(D)))


def cmd_audit(A):
    d = pathlib.Path(A.dir); man = json.loads((d / "manifest.json").read_text(encoding="utf-8")); bad = []; t0 = time.time()
    def check(name, finding):
        print("  %-7s %s%s" % ("TAMAM" if not finding else "HATA", name, "" if not finding else " — " + str(finding)), flush=True)
        if finding: bad.append(name)
    check("dosyalar gönderdiğimizle aynı (sha256)", [k for k, v in man["sha256"].items() if not (d / k).exists() or sha256(d / k) != v])
    data = [p for p in d.rglob("*") if p.is_file() and p.suffix != ".py" and "__pycache__" not in p.parts]
    check("pakette test dosyası yok", [p.name for p in data if "test" in p.name.lower()])
    T = list(rows_of(d / "work/train.jsonl")); S = list(rows_of(d / "work/dev.jsonl")); B = list(rows_of(d / "bare.jsonl.gz")); back = {v: k for k, v in SEL.items()}
    check("TEST satırı yok", sum(1 for r in T + S + B if r.get("split") == "test" or "test" in str(r["source"])) + man["test_rows"])
    check("her satırın kaynağı ve lisansı izin listesinde", sum(1 for r in T if ALLOWED.get(r["source"]) != r["license"]) + sum(1 for r in S if ALLOWED.get(back.get(r["source"])) != r["license"]))
    check("GPL / Tashkeela satırı yok", sum(1 for r in T + S if re.search("GPL|Tashkeela|dev-side", r["license"] + r["source"])))
    check("telifli iʿrāb kitabının görev etiketi yok", sum(1 for r in T + S if r["source"] in ("quran-roles", "sel-quran") and (r.get("role") or r.get("case"))))
    check("klasik kitaplar yalnız harf (editör harekesi yok)", sum(1 for r in B if not all(LETTERS.match(w) for w in r["words"]) or set(r) != {"id", "source", "split", "group", "words"}))
    raw = (d / "wall.bin").read_bytes(); G = {raw[i:i + 8] for i in range(0, len(raw), 8)}
    check("kilitli / TEST / DEV cümlesi yok (%d parmak izi)" % len(G), sum(1 for r in T + S + B if hit(r["words"], G)) or (0 if len(G) > 1000 else "duvar boş"))
    U = {unit(r) for r in T}; GS = {dig(x) for r in S for x in items(r["words"])}
    check("seçim kümesi eğitimden bütün olarak ayrı", sum(1 for r in S if unit(dict(r, source=back[r["source"]])) in U) + sum(1 for r in T + B if hit(r["words"], GS)))
    res = {"ok": not bad, "findings": bad, "train": len(T), "selection": len(S), "transfer": len(B), "made": man["made"], "seconds": round(time.time() - t0, 1)}
    print("DENETİM: eğitim %d · seçim %d · harekesiz %d satır · %.0f sn" % (len(T), len(S), len(B), time.time() - t0))
    if A.out: pathlib.Path(A.out).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    if bad: sys.exit("DENETİM DURDURDU: eğitim başlamadı. Yukarıdaki satırları bize gönderin.")


def cmd_bars(A):
    """each head's certain bar on the selection set (calibrated): ft_final_test's grid and 99.5 %, and at least 300 answers at or above it"""
    import ft_final_test as FT, ft_calib as K
    run = pathlib.Path(A.run); dev = list(rows_of(pathlib.Path(A.work) / "dev.jsonl")); th = FT.thresholds(dev, list(rows_of(run / "pred_dev.jsonl")), K.load_T(run))
    for h, d in th.items():
        ok = [float(t) for t, (a, n) in d["dev"].items() if n >= MINN and a / n >= TARGET]; d["threshold"] = min(ok) if ok else None
    (run / "bars.json").write_text(json.dumps({"set": "round 3 selection set", "target": TARGET, "min_answers": MINN, "heads": th}, indent=1)); print("  kesin eşikleri:", {h: d["threshold"] for h, d in th.items()})


def cmd_report(A):
    root = pathlib.Path(A.root); res = {}
    for k in ("teacher", "s6_long", "s6_short"):
        L = list(rows_of(root / k / "log.jsonl")); b = max(L, key=lambda x: (x["key"], -x["step"])); res[k] = {"step": b["step"], "of": L[-1]["step"], "key": b["key"], "macro": b["macro"], "dev": b["dev"], "curve": [[x["step"], x["key"]] for x in L]}
    keep = "s6_long" if res["s6_long"]["key"] >= res["s6_short"]["key"] else "s6_short"
    out = {"rule": "the long student unless its key is below the control's", "kept": keep, "runs": res, "minutes": {p.stem[5:]: json.loads(p.read_text())["minutes"] for p in sorted(root.glob("time_*.json"))}}
    (root / "round3.json").write_text(json.dumps(out, indent=1))
    L = ["SEÇİM KÜMESİ (yalnız eğitim malzemesinden ayrıldı; bir test değildir)", "  %-9s %14s %8s %7s %7s %7s %7s" % ("", "adım", "anahtar", "son", "görev", "hâl", "hareke")]
    for k, r in res.items(): L.append("  %-9s %6d / %-6d %8.4f " % (k, r["step"], r["of"], r["key"]) + " ".join("%7.2f" % (100 * r["macro"].get(h, 0)) for h in ("end", "role", "case", "diac")))
    L += ["  tutulan öğrenci: %s (kural eğitimden önce yazıldı)" % keep, "  süre (dakika): " + " · ".join("%s %s" % kv for kv in out["minutes"].items())]; (root / "round3.txt").write_text("\n".join(L) + "\n", encoding="utf-8"); print("\n".join(L))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build"); [b.add_argument(x, required=True) for x in ("--work", "--bare", "--books", "--out")]; b.add_argument("--tiny", action="store_true"); b.add_argument("--extra-wall", default="")
    g = sub.add_parser("digests"); [g.add_argument(x, required=True) for x in ("--csv", "--column", "--out")]
    a = sub.add_parser("audit"); a.add_argument("--dir", required=True); a.add_argument("--out", default="")
    c = sub.add_parser("bars"); c.add_argument("--work", required=True); c.add_argument("--run", required=True)
    r = sub.add_parser("report"); r.add_argument("--root", required=True); r.add_argument("--work", default="")
    A = ap.parse_args(); {"build": cmd_build, "digests": cmd_digests, "audit": cmd_audit, "bars": cmd_bars, "report": cmd_report}[A.cmd](A)
