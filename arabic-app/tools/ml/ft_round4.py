# -*- coding: utf-8 -*-
"""(v377-ML) Colab round 4: vowelled classical text for BREADTH beside our own rows. The owner opened it on 2026-12-23 (research/data-licences-2026-12.md, last section).

  python3 -I tools/ml/ft_round4.py pick  --corpus C.jsonl [C2.jsonl …] --quality Q.json [Q2.json …] --classes E.json [E2.json …] --round3 DIR --out PICK.jsonl [--rows 240000]
  python3 -I tools/ml/ft_round4.py build --round3 DIR --pick PICK.jsonl --out DIR [--tiny]
  python ft_round4.py audit --dir r4                      (the notebook, BEFORE any training; it stops on any finding)
  python ft_round4.py report --root R4 --dir r4 [--old RUN]  (the notebook: the table; s6 of round 3 beside it when it lies in the Drive)

THE CHOICE OF ROWS, fixed before any figure of round 4 was seen (what a row teaches, never what a measuring set lacks; no measuring set is read here but as a wall):
 1. A BOOK below the floor gives no vowels: round 2's teacher, which read no page of the dump, must agree with the book on >= FLOOR_W of its fully written words and
    on >= FLOOR_E of its endings (200 words a book).
 2. A WORD whose vowelling only one book writes, against 20 or more writings of another vowelling, is not taught (its label is empty). An unwritten mark is no label.
 3. A form is NEW when our own rows hold it at most twice, and TRUSTED when two books write it, and it has at least a tenth of the writings of its letters.
 4. Passes k = 1, 2, … K over the pieces in hash order: a piece is taken if it holds a trusted new form that fewer than k pieces taken before hold. So every form comes
    first once, then again. Until the rows are full; a genre stops at its share, a book at BOOK rows. A passage is taken once.
 5. The walls: every measuring set by six-word runs (round 3's digests), round 3's selection set, and SEL_BOOKS whole books, held out here and read at the end.
 6. Our own rows stay the main source: they are all in, and they are repeated (REPEAT) so that they come back all through the training.
"""
import argparse, array, collections, gzip, hashlib, json, os, pathlib, re, sys, time, zipfile
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import ft_round3 as R3

FLOOR_W, FLOOR_E = 0.75, 0.88; K = 4; BOOK = 3000; SEED = 377
SHARE = {"fiqh": .27, "hadith": .15, "tafsir": .13, "tarikh": .13, "adab": .15, "sira": .08, "aqida": .06, "nahw": .05, "shir": .01, "other": .01}
SEL_GENRES = ("fiqh", "hadith", "adab", "tarikh", "tafsir", "sira"); SEL_ROWS = 60          # one book a genre, 60 pieces of it
LICENSE = "Shamela 4 dump, classical matn (public domain), the edition's vowels by the owner's ruling of 2026-12-23"
BM = (1 << 20) - 1; REPEAT = "owner=18,owner-irab=2,shelf=6,quran-roles=6,iarab-quran=6,iarab-hadith=6,iarab-verse=6"
MARKS = re.compile("[\u064b-\u0652\u0670]"); LET = re.compile("[\u0621-\u064a]"); PRE = re.compile("^[\u0648\u0641]?(?:\u0627\u0644)?(?=.{3})")
def h01(s): return int(hashlib.sha1(("r4|" + s).encode("utf-8")).hexdigest()[:12], 16) / 16 ** 12
def h64(s): return int.from_bytes(hashlib.blake2b(s.encode("utf-8"), digest_size=8).digest(), "little", signed=True)


def form(v):
    """(letters, letters with the marks inside) of a written word: without a leading wa-/fa- and article, without the mark of its last letter, the ending being syntax; None if a mark inside is missing"""
    L = []; M = []
    for ch in v:
        if LET.match(ch) and ch != "\u0640": L.append(ch); M.append("")
        elif L and MARKS.match(ch): M[-1] += ch
    if len(L) < 3: return None
    b = "".join(L); a = PRE.match(b); a = a.end() if a else 0; M = ["".join(sorted(m)) for m in M]
    if a and a < len(M): M[a] = M[a].replace("\u0651", "") if b[a] in "\u062a\u062b\u062f\u0630\u0631\u0632\u0633\u0634\u0635\u0636\u0637\u0638\u0644\u0646" and b[:a].endswith("\u0627\u0644") else M[a]
    inner = M[a:-1]
    if not any(inner): return None
    return b[a:], b[a:] + "|" + ",".join(m.replace("\u0652", "") for m in inner)


def pieces(files):
    for fi, f in enumerate(files):
        with open(f, "rb") as h:
            while True:
                o = h.tell(); l = h.readline()
                if not l: break
                if l.strip(): yield fi, o, json.loads(l)


def cmd_pick(A):
    import ft_data as D, tk369 as T, shamela373 as X
    t0 = time.time(); rep = collections.OrderedDict(); d3 = pathlib.Path(A.round3); Q = {}; EC = {}
    for p in A.quality: Q.update(json.loads(pathlib.Path(p).read_text(encoding="utf-8")))
    for p in A.classes: EC.update({k: v["cls"] for k, v in json.loads(pathlib.Path(p).read_text(encoding="utf-8")).items()})
    good = {b for b, c in Q.items() if c.get("wn", 0) >= 50 and c["wa"] / c["wn"] >= FLOOR_W and c.get("ea", 0) / max(1, c.get("en", 0)) >= FLOOR_E}
    rep["books_read"] = len(Q); rep["books_below_the_floor"] = sorted(set(Q) - good, key=int)
    own = collections.Counter()
    for r in R3.rows_of(d3 / "work/train.jsonl"):
        for v in r["vow"]:
            f = v and form(v)
            if f: own[h64(f[1])] += 1
    # 1 · every written form: how often, and whether by more than one book
    n = {}; bare = collections.Counter(); memo = {}; words = 0; out = json.loads(pathlib.Path(A.held).read_text(encoding="utf-8"))["books"] if A.held else (); H = array.array("d"); size = collections.Counter()
    def fm(v):
        x = memo.get(v)
        if x is None:
            f = form(v); x = (h64(f[0]), h64(f[1])) if f else 0
            if len(memo) < 400000: memo[v] = x
        return x
    for fi, o, r in pieces(A.corpus):
        b = str(r["b"])
        if b not in good or b in out: continue
        words += len(r["w"]); size[(r["g"], b)] += 1
        for v in r["w"]:
            x = fm(v)
            if x:
                y = n.get(x[1]); bare[x[0]] += 1               # one number a form: how often << 20 | the only book that writes it (0 = several)
                n[x[1]] = 1 << 20 | r["b"] if y is None else y + (1 << 20) if y & BM in (0, r["b"]) else (y >> 20) + 1 << 20
    print("forms", len(n), "words", words, round(time.time() - t0), "s", flush=True)
    rep["words_above_the_floor"] = words; rep["written_forms"] = len(n)
    trusted = lambda x: n[x[1]] & BM == 0 and (n[x[1]] >> 20) * 10 >= bare[x[0]] and own.get(x[1], 0) <= 2
    odd = lambda x: x[1] in n and n[x[1]] & BM != 0 and bare[x[0]] - (n[x[1]] >> 20) >= 20
    sel = {}                                            # whole books held out: per genre the first book by hash among those of 400-6,000 pieces
    if A.held: sel = json.loads(pathlib.Path(A.held).read_text(encoding="utf-8"))["books"]       # the books of idea W's clean set (w-rule-2026-12-23.txt), chosen by the same hash
    for g in SEL_GENRES if not A.held else ():
        c = sorted((b for (g_, b), k in size.items() if g_ == g and 400 <= k <= 6000), key=lambda b: h01("sel|" + b))
        if c: sel[c[0]] = g
    rep["held_out_books"] = sel
    raw = (d3 / "wall.bin").read_bytes(); W = {raw[i:i + 8] for i in range(0, len(raw), 8)}
    for r in R3.rows_of(d3 / "work/dev.jsonl"): W.update(R3.dig(x) for x in R3.items(r["words"]))
    W |= more(A)
    for p in A.eval_rows:                               # measuring rows that round 3's wall does not know (the fresh chains)
        for r in R3.rows_of(p): W.update(R3.dig(x) for x in R3.items(r["words"]))
    import ft_iarab372 as I
    # 2 · the trusted new forms of each piece, in flat arrays
    ids = {}; flat = array.array("i"); start = array.array("i", [0]); off = array.array("q"); fil = array.array("b"); gen = array.array("b"); bk = array.array("i"); GN = list(SHARE); held = collections.defaultdict(list)
    for fi, o, r in pieces(A.corpus):
        b = str(r["b"])
        if b in sel: held[b].append((h01("%s|%s" % (b, r["k"])), fi, o)); continue
        if b not in good: continue
        q = {ids.setdefault(x[1], len(ids)) for x in map(fm, r["w"]) if x and trusted(x)}
        if not q: continue
        flat.extend(q); start.append(len(flat)); off.append(o); fil.append(fi); gen.append(GN.index(r["g"]) if r["g"] in GN else GN.index("other")); bk.append(r["b"]); H.append(h01("%s|%s" % (b, r["k"])))
    print("trusted new forms", len(ids), "pieces with one", len(off), round(time.time() - t0), "s", flush=True); rep["trusted_new_forms"] = len(ids); rep["pieces_with_one"] = len(off)
    fh = [open(f, "rb") for f in A.corpus]; hosts = set(json.loads(pathlib.Path(A.hosts).read_text(encoding="utf-8"))); st = collections.Counter(); seen = set()
    def row(i_f, o, split, source):
        fh[i_f].seek(o); r = json.loads(fh[i_f].readline()); ws = X.tidy(r["w"])
        if not ws: st["cut at a page's edge"] += 1; return None
        ws = [D.clean(T.clean_tok(w)) for w in ws]; ws = [w for w in ws if D.bare(w)]; bw = [D.bare(w) for w in ws]
        if len(bw) < 4: st["shorter than four words"] += 1; return None
        s = h64(" ".join(bw))
        if s in seen: st["a passage taken already"] += 1; return None
        if R3.hit(bw, W) or I.locked_hit(bw): st["walled"] += 1; return None
        vow = [w if MARKS.search(w) else None for w in ws]; diac = []; end = []
        for w, v in zip(bw, vow):
            x = v and fm(v)
            if x and odd(x): st["words whose vowelling stands alone against 20 others (no label)"] += 1; v = None
            dd = D.diac_of(v) if v else None; diac.append(dd if dd and len(dd) == len(w) else None); end.append(D.end_class(v, hosts) if v else None)
        if sum(1 for q in diac if q and any(x is not None for x in q)) < 3: st["fewer than three labelled words"] += 1; return None
        seen.add(s)
        return {"id": "sh:%d:%s:%s" % (r["b"], r.get("p"), r["k"]), "source": source, "split": split, "group": "b%d" % r["b"], "genre": r["g"], "edition_class": EC.get(str(r["b"]), "unknown"), "license": LICENSE, "ship": True,
                "teach": ["end", "diac"], "words": bw, "vow": [v if v else None for v in vow], "end": end, "diac": diac}
    out = open(A.out, "w", encoding="utf-8"); nw = collections.Counter(); W2 = set()
    for b, q in held.items():
        k = 0
        for _, fi, o in sorted(q):
            r = row(fi, o, "dev", "sel-shamela")
            if r: out.write(json.dumps(r, ensure_ascii=False) + "\n"); k += 1; W2.update(R3.dig(x) for x in R3.items(r["words"]))
            if k >= SEL_ROWS: break
        rep.setdefault("held_out_rows", {})[b] = k
    W |= W2; order = sorted(range(len(off)), key=lambda i: H[i]); have = array.array("i", [0]) * len(ids); gc = collections.Counter(); bc = collections.Counter(); gone = bytearray(len(off)); total = 0; per = []
    for k in range(1, K + 1):
        m = 0
        for i in order:
            if total >= A.rows: break
            if gone[i] or gc[gen[i]] >= SHARE[GN[gen[i]]] * A.rows or bc[bk[i]] >= BOOK: continue
            q = flat[start[i]:start[i + 1]]
            if min(have[x] for x in q) >= k: continue
            r = row(fil[i], off[i], "train", "shamela"); gone[i] = 1
            if not r: continue
            out.write(json.dumps(r, ensure_ascii=False) + "\n"); total += 1; m += 1; gc[gen[i]] += 1; bc[bk[i]] += 1; nw[r["edition_class"]] += len(r["words"]); nw["words"] += len(r["words"])
            for x in q: have[x] += 1
        per.append(m); print("pass", k, m, "rows", total, round(time.time() - t0), "s", flush=True)
    out.close()
    rep.update(rows=total, rows_a_pass=per, words=nw["words"], words_by_edition_class={k: v for k, v in nw.items() if k != "words"}, rows_by_genre={GN[g]: v for g, v in gc.most_common()}, books=len(bc), new_forms_taught=sum(1 for x in have if x),
               new_forms_taught_twice=sum(1 for x in have if x > 1), left_out=dict(st), rule={"floor_word": FLOOR_W, "floor_ending": FLOOR_E, "passes": K, "book": BOOK, "share": SHARE, "seed": "r4|"})
    pathlib.Path(A.out + ".report.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(rep, ensure_ascii=False, indent=1))


IRAB = "the owner's TRAIN records (irab2): classical prose, only the marks it prints"
VERSE = "verses quoted as evidence, with the offices a classical author states (d. 855 H, public domain); their vowels as the dump prints them, by the owner's rulings of 2026-12-23"
ALLOWED = dict(R3.ALLOWED, shamela=LICENSE, **{"owner-irab": IRAB, "iarab-verse": VERSE})


VERSE_OUT = {"ay:2007555"}


def verse_rows(path):
    """v379-FED's rows (word → office → case, stated in the book itself): partial labels. A word with two analyses says nothing; no ending is taught, for a verse may bend it to its rhyme"""
    import ft_data as D, ft_iarab372 as I
    out = []
    for r in R3.rows_of(path):
        assert r["split"] == "train" and r["genre"] == "verse", "a record that is not a TRAIN verse"
        lab = {w["i"]: w for w in r["words"] if w.get("role") and not w.get("alt")}; W = []
        for i, t in enumerate(r["text"].split()):
            v = D.clean(t); b = D.bare(v); w = lab.get(i) or {}
            if not b: continue
            d = D.diac_of(v) if MARKS.search(v) else None; noun = w.get("cls") == "noun"; ro = w.get("role") if noun else None; assert ro is None or ro in D.ROLES, ro
            W.append((b, d if d and len(d) == len(b) else None, ro, I.CASE.get(w.get("case") or "") if noun else None))
        if len(W) < 4 or r["id"] in VERSE_OUT: continue            # under four words no wall can speak for it; the other verse does not stand in the book as it is written in the row
        if any(x[2] for x in W): out.append({"id": r["id"], "source": "iarab-verse", "split": "train", "group": "verse:%s" % r["shamela_dump"], "license": VERSE, "ship": True, "teach": ["role", "case", "diac"], "words": [x[0] for x in W], "end": [None] * len(W), "role": [x[2] for x in W], "case": [x[3] for x in W], "diac": [x[1] for x in W]})
    return out


def irab_rows(path):
    """the owner's irab2 TRAIN records as half-vowelled TEXT: a printed mark is a label, an unwritten one is none; no ending is taught and no role is read out of the prose (many of
    its phrases are verses of walled suras, too short for the six-word wall: a role read from them could be the answer of a measuring set)"""
    import ft_data as D
    out = []
    for r in R3.rows_of(path):
        assert r["split"] == "train", "a record that is not TRAIN"
        for k, t in enumerate(x for x in re.split("[.؛:«»()\\[\\]\"﴿﴾]+", r["arabic"]) if x.strip()):
            v = [D.clean(w) for w in t.split()]; v = [w for w in v if D.bare(w)]; ws = [D.bare(w) for w in v]
            if len(ws) < 4: continue
            for a in range(0, len(ws), 40):
                w, x = ws[a:a + 40], v[a:a + 40]; d = [D.diac_of(y) if MARKS.search(y) else None for y in x]; d = [z if z and len(z) == len(y) else None for z, y in zip(d, w)]
                if len(w) >= 4 and any(d): out.append({"id": "%s.%d.%d" % (r["id"], k, a), "source": "owner-irab", "split": "train", "group": r["id"], "license": IRAB, "ship": True, "teach": ["diac"], "words": w, "end": [None] * len(w), "diac": d})
    return out


def right_roles(T):
    """round 3's rows from the books on hadith, by a rule on the word itself: «من» with no written vowel and with words before it cannot be shown to be مَنْ, so a noun's office on it is
    withheld (five were مِنْ), and «هو / هي» is never a verb (one was). The word stays in its row without that label; a row left with no label goes"""
    out = []; n = 0
    for r in T:
        if r["source"] == "iarab-hadith":
            W = r["words"]; ro = list(r["role"]); ca = list(r.get("case") or [None] * len(W)); d = r.get("diac") or [None] * len(W); k = n
            for i, w in enumerate(W):
                if (w == "من" and i and ro[i] not in (None, "particle") and not d[i]) or (w in ("هو", "هي", "وهو", "وهي", "فهو", "فهي") and ro[i] == "verb"): ro[i] = ca[i] = None; n += 1
            if n > k:
                r = dict(r, role=ro, **({"case": ca} if r.get("case") else {}))
                if not any(ro) and not any(ca) and not any(x for x in d if x): continue
        out.append(r)
    return out, n


def more(A):
    """digests that stay on our side (--extra-wall: the exam, the TEST rows of the later sets, the fresh chains): the bundle says how many, never which"""
    raw = pathlib.Path(A.extra_wall).read_bytes() if A.extra_wall else b""; assert len(raw) % 8 == 0
    return {raw[i:i + 8] for i in range(0, len(raw), 8)}


def cmd_build(A):
    d3 = pathlib.Path(A.round3); out = pathlib.Path(A.out); (out / "work").mkdir(parents=True, exist_ok=True); man3 = json.loads((d3 / "manifest.json").read_text(encoding="utf-8")); assert not man3["tiny"]
    T, wrong = right_roles(R3.rows_of(d3 / "work/train.jsonl")); S = list(R3.rows_of(d3 / "work/dev.jsonl")); P = list(R3.rows_of(A.pick)); assert all(r["source"] in R3.ALLOWED for r in T)
    if A.irab: T += irab_rows(A.irab)
    if A.verse: T += verse_rows(A.verse)
    raw = (d3 / "wall.bin").read_bytes(); G = {raw[i:i + 8] for i in range(0, len(raw), 8)}
    for p in A.eval_rows: G.update(R3.dig(x) for r in R3.rows_of(p) for x in R3.items(r["words"]))
    H = [r for r in P if r["split"] == "dev"]; GS = {R3.dig(x) for r in S + H for x in R3.items(r["words"])}; GX = more(A)
    assert not any(R3.hit(r["words"], GX - GS) for r in P if r["split"] == "train"), "a picked row behind the extra wall"
    n0 = len(T); T = [r for r in T if not any(R3.hit(r["words"], g) for g in (G, GS, GX))]; lost = n0 - len(T); B = []; gb = {r["group"] for r in H}; wall = 0
    for r in R3.rows_of(d3 / "bare.jsonl.gz"):          # letters only, as in round 3, without the held-out books
        if r["group"] in gb or any(R3.hit(r["words"], g) for g in (GS, G, GX)): wall += 1; continue
        B.append(r)
        if len(B) >= (600 if A.tiny else A.transfer): break
    X = [r for r in P if r["split"] == "train"]
    for r in X + H: r.pop("vow", None)
    T.sort(key=lambda r: R3.h01(r["id"])); T, X, S = (T[:300], X[:600], sorted(S, key=lambda r: R3.h01(r["id"]))[:100] + H[:60]) if A.tiny else (T, X, S + H)
    for name, R in (("train", T + X), ("dev", S)): (out / "work" / (name + ".jsonl")).write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in R), encoding="utf-8")
    with gzip.open(out / "bare.jsonl.gz", "wt", encoding="utf-8") as o:
        for r in B: o.write(json.dumps(r, ensure_ascii=False) + "\n")
    (out / "wall.bin").write_bytes(b"".join(sorted(G)))
    if A.old:                                           # round 2's student s6 on the same selection rows, read on our side
        P6 = {r["id"]: r for r in R3.rows_of(A.old)}; assert all(r["id"] in P6 for r in S), "s6 has not read every selection row"
        (out / "s6_pred_dev.jsonl").write_text("".join(json.dumps(P6[r["id"]]) + "\n" for r in S), encoding="utf-8")
    for f in list(R3.SCRIPTS) + ["ft_round4.py"]: (out / f).write_bytes((HERE / f).read_bytes())
    cnt = lambda R: {s: [sum(1 for r in R if r["source"] == s), sum(len(r["words"]) for r in R if r["source"] == s)] for s in sorted({r["source"] for r in R})}
    rp = pathlib.Path(A.pick + ".report.json"); man = {"made": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "kind": "round 4 (v377)" + (" TINY: a check of the notebook" if A.tiny else ""), "tiny": bool(A.tiny), "gpl_rows": 0, "test_rows": 0,
           "train_rows_words": cnt(T + X), "selection_rows_words": cnt(S), "transfer_rows": len(B), "offices_withheld_by_the_rule_on_the_word": wrong, "own_rows_dropped_for_the_held_out_books": lost, "transfer_rows_dropped": wall, "wall_digests": len(G), "extra_wall_digests": len(GX), "repeat": REPEAT, "pick": json.loads(rp.read_text(encoding="utf-8")) if rp.exists() else {}}
    man["sha256"] = {str(p.relative_to(out)): R3.sha256(p) for p in sorted(out.rglob("*")) if p.is_file() and p.name != "manifest.json" and p.suffix != ".zip" and "__pycache__" not in p.parts}
    (out / "manifest.json").write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding="utf-8"); z = out / "qissa_round4_v377.zip"
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zz:
        for k in list(man["sha256"]) + ["manifest.json"]: zz.write(out / k, k)
    print(json.dumps({k: v for k, v in man.items() if k not in ("sha256", "pick")}, ensure_ascii=False, indent=1)); print(z, os.path.getsize(z), R3.sha256(z))


def cmd_audit(A):
    d = pathlib.Path(A.dir); man = json.loads((d / "manifest.json").read_text(encoding="utf-8")); bad = []; t0 = time.time()
    def check(name, finding):
        print("  %-7s %s%s" % ("TAMAM" if not finding else "HATA", name, "" if not finding else " — " + str(finding)[:400]), flush=True)
        if finding: bad.append(name)
    check("dosyalar gönderdiğimizle aynı (sha256)", [k for k, v in man["sha256"].items() if not (d / k).exists() or R3.sha256(d / k) != v])
    check("pakette test dosyası yok", [p.name for p in d.rglob("*") if p.is_file() and p.suffix != ".py" and "__pycache__" not in p.parts and "test" in p.name.lower()])
    T = list(R3.rows_of(d / "work/train.jsonl")); S = list(R3.rows_of(d / "work/dev.jsonl")); B = list(R3.rows_of(d / "bare.jsonl.gz")); back = dict({v: k for k, v in R3.SEL.items()}, **{"sel-shamela": "shamela"})
    check("TEST satırı yok", sum(1 for r in T + S + B if r.get("split") == "test" or "test" in str(r["source"])) + man["test_rows"])
    check("her satırın kaynağı ve lisansı izin listesinde", sum(1 for r in T if ALLOWED.get(r["source"]) != r["license"]) + sum(1 for r in S if ALLOWED.get(back.get(r["source"])) != r["license"]))
    check("GPL / Tashkeela satırı yok", sum(1 for r in T + S if re.search("GPL|Tashkeela|dev-side", r["license"] + r["source"])))
    check("telifli iʿrāb kitabının görev etiketi yok", sum(1 for r in T + S if r["source"] in ("quran-roles", "sel-quran") and (r.get("role") or r.get("case"))))
    check("harekesiz satırlar yalnız harf", sum(1 for r in B if not all(R3.LETTERS.match(w) for w in r["words"]) or set(r) != {"id", "source", "split", "group", "words"}))
    check("klasik satırların kaynak kanıtı var (kitap, sayfa)", sum(1 for r in T + S if r["source"] in ("shamela", "sel-shamela") and not re.match(r"sh:\d+:[^:]+:", r["id"])))
    raw = (d / "wall.bin").read_bytes(); G = {raw[i:i + 8] for i in range(0, len(raw), 8)}
    check("kilitli / TEST / DEV cümlesi yok (%d parmak izi)" % len(G), sum(1 for r in T + S + B if R3.hit(r["words"], G)) or (0 if len(G) > 1000 else "duvar boş"))
    GS = {R3.dig(x) for r in S for x in R3.items(r["words"])}; hb = {r["group"] for r in S if r["source"] == "sel-shamela"}
    check("seçim kümesi eğitimden bütün olarak ayrı", sum(1 for r in T + B if R3.hit(r["words"], GS)) + sum(1 for r in T + B if r.get("group") in hb))
    own = sum(len(r["words"]) for r in T if r["source"] != "shamela"); check("medrese kitapları ve sizin cümleleriniz yerinde", 0 if own > (1000 if man["tiny"] else 60000) else "kendi satırlarımız eksik: %d kelime" % own)
    res = {"ok": not bad, "findings": bad, "train": len(T), "selection": len(S), "transfer": len(B), "made": man["made"], "seconds": round(time.time() - t0, 1)}
    print("DENETİM: eğitim %d (klasik %d) · seçim %d · harekesiz %d satır · %.0f sn" % (len(T), sum(r["source"] == "shamela" for r in T), len(S), len(B), time.time() - t0))
    if A.out: pathlib.Path(A.out).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    if bad: sys.exit("DENETİM DURDURDU: eğitim başlamadı. Yukarıdaki satırları bize gönderin.")


def cmd_fit(A):
    """the LARGEST batch first: one whole step (forward, back, optimizer) of the teacher and of the distillation on the widest windows of the data, and the evaluation's double batch. The first
    size that stays below the limit is written down, once: a session that goes on later takes the same size, or its checkpoint would count other batches"""
    out = pathlib.Path(A.out)
    if out.exists(): print("parti boyu daha önce seçilmiş:", out.read_text(encoding="utf-8")); return
    import gc, resource, types, torch, ft_train as F, ft_distill as FD
    from transformers import BertTokenizer
    dev = torch.device("cuda" if torch.cuda.is_available() else "cpu"); amp = dev.type == "cuda"; P = F.Pieces(BertTokenizer.from_pretrained(A.base, do_lower_case=False), 128); tasks = ["end", "role", "case", "diac"]
    S = F.make_samples(F.read_rows(os.path.join(A.work, "train.jsonl"), None), P, tasks, train=True)
    TR = [{"id": r["id"], "source": "transfer", "split": "train", "words": r["words"]} for _, r in zip(range(A.transfer), R3.rows_of(A.bare))]; S += F.make_samples(TR, P, tasks, train=False)
    n = min(len(S), 2 * max(A.sizes)); wide = lambda key: sorted(range(len(S)), key=lambda i: -key(S[i]))[:n]
    A1, A2, A3 = wide(lambda x: len(x["ids"])), wide(lambda x: len(x["first"])), wide(lambda x: max((len(c) for c in x["chars"]), default=0))      # most pieces, most words, longest word: together they pad a batch to the widest there can be
    def batch(k): L = list(dict.fromkeys(A2[:max(1, k // 4)] + A3[:1] + A1))[:k]; return [t.to(dev) if torch.is_tensor(t) else {h: v.to(dev) for h, v in t.items()} for t in F.collate([S[i] for i in L], 0, torch, tasks)]
    top = lambda: torch.cuda.max_memory_reserved() / 2 ** 30 if amp else resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 2 ** 20
    def step(model, loss_of):
        opt = torch.optim.AdamW(model.parameters(), lr=1e-9); sc = torch.amp.GradScaler(enabled=amp)
        for _ in range(2):                              # the second step holds the optimizer's own state as well
            with torch.autocast(device_type=dev.type, enabled=amp): loss = loss_of()
            opt.zero_grad(set_to_none=True); sc.scale(loss).backward(); sc.step(opt); sc.update()
    def ce(logits, y): return sum(torch.nn.functional.cross_entropy(l.float().reshape(-1, l.shape[-1]), y[h].reshape(-1), ignore_index=-100, reduction="sum") for h, l in zip(tasks, logits)) / 1000
    def one(k):
        g = {}; *x, y = batch(k); g["shape"] = {"windows": int(x[0].shape[0]), "pieces": int(x[0].shape[1]), "words": int(x[2].shape[1]), "letters": int(x[4].shape[2])}
        t = F.build_model(A.base, 0, tasks, torch).to(dev).train(); step(t, lambda: ce(t(*x), y)); g["teacher_step"] = top()
        with torch.no_grad(), torch.autocast(device_type=dev.type, enabled=amp): t.eval(); t.zero_grad(set_to_none=True); t(*batch(2 * k)[:-1])
        g["double_batch_read"] = top(); arch = FD.arch_of(types.SimpleNamespace(student="s6")); s_ = F.build_model(A.base, 0, tasks, torch, arch).to(dev).train(); FD.init_from_teacher(s_, t, arch, torch)
        def kd():
            with torch.no_grad(): to, th = t(*x, hidden=True)
            so, sh = s_(*x, hidden=True); return ce(so, y) + sum((a.float() - b.float()).pow(2).mean() for a, b in zip(so, to)) + sum((sh[i + 1].float() - th[j + 1].float()).pow(2).mean() for i, j in enumerate(arch["keep"]))
        step(s_, kd); g["distill_step"] = top(); return g
    for k in sorted(A.sizes, reverse=True):
        try: g = one(k)
        except torch.cuda.OutOfMemoryError: g = None
        gc.collect()
        if amp: torch.cuda.empty_cache(); torch.cuda.reset_peak_memory_stats()
        m = max(v for h, v in g.items() if h != "shape") if g else None; print("parti %d: %s" % (k, "sığmadı" if g is None else "en çok %.1f GB %s" % (m, json.dumps({h: round(v, 2) if h != "shape" else v for h, v in g.items()}))), flush=True)
        if g and (m <= A.limit or not amp):
            out.write_text(json.dumps({"bs": k, "peak_gb": round(m, 2), "device": str(dev), "parts": {h: v for h, v in g.items()}}), encoding="utf-8"); print("seçilen parti boyu:", k); return
    sys.exit("PROVA DURDURDU: en küçük parti bile ekran kartı belleğine sığmadı. Yukarıdaki satırları gönderin.")


def words_right(rows, pred):
    """per source: words, endings and whole words right (every letter that carries a gold mark)"""
    import ft_train as F
    P = {r["id"]: r for r in R3.rows_of(pred)}; c = collections.defaultdict(collections.Counter); am = lambda p: max(range(len(p)), key=p.__getitem__)
    for r in rows:
        p = P[r["id"]]; k = c[r["source"]]
        for i, d in enumerate(r["diac"]):
            e = r["end"][i]
            if e and p["end"][i]: k["en"] += 1; k["ea"] += F.LABELS["end"][am(p["end"][i])] == e
            if not d or not p["diac"][i] or len(p["diac"][i]) != len(d) or not any(x is not None for x in d): continue
            k["wn"] += 1; k["wa"] += all(x is None or F.LABELS["diac"][am(q)] == x for x, q in zip(d, p["diac"][i]))
    return c


def cmd_report(A):
    root = pathlib.Path(A.root); d = pathlib.Path(A.dir); S = list(R3.rows_of(d / "work/dev.jsonl")); runs = [("öğretmen", root / "teacher/pred_dev.jsonl"), ("yeni öğrenci s7", root / "s7/pred_dev.jsonl"), ("eski öğrenci s6", pathlib.Path(A.old) if A.old else None)]
    res = {}; L = ["Seçim kümesi (eğitimde yok). Tam kelime % · son hareke %", ""]
    for name, p in runs:
        if not p or not p.exists(): L.append("%-18s (dosyası yok)" % name); continue
        c = words_right(S, p); res[name] = {s: dict(k) for s, k in c.items()}
        for s, k in sorted(c.items()): L.append("%-18s %-18s %6.2f · %6.2f   (%d kelime)" % (name, s, 100 * k["wa"] / max(1, k["wn"]), 100 * k["ea"] / max(1, k["en"]), k["wn"]))
    L += ["", "s6 kendi satırlarımızın seçim bölümlerini eğitiminde görmüştü; adil karşılaştırma klasik kitaplardır (sel-shamela): ikisi de onların harekesini görmedi.", "Karar burada verilmez: s7'nin s6'nın yerine geçip geçmeyeceğini bizim ölçüm kümelerimiz gösterir (kural önceden yazıldı)."]
    for f in root.glob("time_*.json"): res[f.stem] = json.loads(f.read_text())
    (root / "round4.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); (root / "round4.txt").write_text("\n".join(L) + "\n", encoding="utf-8"); print("\n".join(L))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("pick"); s.add_argument("--corpus", nargs="+", required=True); s.add_argument("--quality", nargs="+", required=True); s.add_argument("--classes", nargs="+", required=True); s.add_argument("--hosts", required=True)
    s.add_argument("--round3", required=True); s.add_argument("--out", required=True); s.add_argument("--rows", type=int, default=240000); s.add_argument("--eval-rows", nargs="*", default=[]); s.add_argument("--held", default=""); s.add_argument("--extra-wall", default="")
    s = sub.add_parser("build"); s.add_argument("--round3", required=True); s.add_argument("--pick", required=True); s.add_argument("--out", required=True); s.add_argument("--irab", default="", help="the owner's irab2 TRAIN records alone"); s.add_argument("--verse", default="", help="iarab379_ayni_train.jsonl"); s.add_argument("--eval-rows", nargs="*", default=[]); s.add_argument("--extra-wall", default=""); s.add_argument("--old", default=""); s.add_argument("--transfer", type=int, default=250000); s.add_argument("--tiny", action="store_true")
    s = sub.add_parser("audit"); s.add_argument("--dir", required=True); s.add_argument("--out", default="")
    s = sub.add_parser("report"); s.add_argument("--root", required=True); s.add_argument("--dir", required=True); s.add_argument("--old", default="")
    s = sub.add_parser("fit"); s.add_argument("--work", required=True); s.add_argument("--base", required=True); s.add_argument("--bare", required=True); s.add_argument("--out", required=True); s.add_argument("--sizes", type=int, nargs="+", default=[32, 24, 16, 8])
    s.add_argument("--limit", type=float, default=13.5); s.add_argument("--transfer", type=int, default=250000)
    A = ap.parse_args(); {"fit": cmd_fit, "pick": cmd_pick, "build": cmd_build, "audit": cmd_audit, "report": cmd_report}[A.cmd](A)
