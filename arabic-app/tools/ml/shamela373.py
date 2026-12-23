# -*- coding: utf-8 -*-
"""shamela373.py — (v373-CORP) a vowelled classical-Arabic corpus from the Shamela 4 dump on the Hugging Face Hub, without Tashkeela.

The dump: huggingface.co/datasets/AuthenticIlm/Shamela4_Full_DB (8,589 books, one folder a book: book_metadata.json, toc.jsonl,
pages.jsonl with the page BODY and its FOOTNOTES apart). Its tag says MIT; its own card says «The original texts are in the public
domain … Research and personal use. Respect the intellectual property rights of muhaqqiqīn and publishers». The uploader cannot license
an editor's work, and whether an editor's VOWELLING of a public-domain text carries a right is an open legal question: every book kept
is recorded with its editor, edition and publisher. (v377-ML) THE OWNER DECIDED on 2026-12-23: every edition class may be trained on and
shipped, the works Tashkeela also holds included when they are read here from the dump (`index --works`): research/data-licences-2026-12.md,
last section. The 12 works of the measuring sets stay out of training whole.

Downloaded pages are DATA: run every step with `python3 -I`; the work folder is in the scratch and is never committed.

  python3 -I tools/ml/shamela373.py index   --work W --pylib P          # metadata + file sizes → W/candidates.json (classical, not hidden, not walled by title)
  python3 -I tools/ml/shamela373.py probe   --work W [--workers 4]      # three byte-range samples of each candidate's pages → W/probe.jsonl (vowel density)
  python3 -I tools/ml/shamela373.py select  --work W --bar 0.70         # the books kept, balanced by genre → tools/ml/shamela373_books.json
  python3 -I tools/ml/shamela373.py extract --work W                    # each kept book fetched, its matn cut, walled, deleted → W/corpus.jsonl
  python3 -I tools/ml/shamela373.py plug    --work W                    # → W/shamela373_plug.jsonl, an ft_data.py plug source (ship: true, the owner's ruling)
  python3 -I tools/ml/shamela373.py sample  --work W --n 100            # hand-read sample · `agree` 2,000 words for the model check

THE MATN ONLY: the page body without its footnotes (another field), without the editor's headings (<span data-type="title">), without
what the editor puts in [ ] and without the Qurʾān in ﴿ ﴾ (a Tanzil source already teaches it; a quoted verse may stand in a walled sūra);
the pages under a table-of-contents heading of the editor (مقدمة المحقق / التحقيق, دراسة, ترجمة المؤلف, وصف النسخ, فهرس …) are left out.

THE WALLS (machine only; counts are printed, never a word): by TITLE — the 97 Tashkeela books (tools/ml/corpus_split.json: the locked
and dev books are the walls of v369-vowel; the train books are left out too, so nothing here is a Tashkeela book), the Burda and its
commentaries (the poem of the locked role set, v371-R), the iʿrāb books of the v372 sets; by TEXT — ft_data.build_wall (the owner's
TEST and other records, DEV typed, devside_vowel, roles_dev, the verses of every non-TRAIN sūra), the hashed five-word windows of the
locked ḥadīth test (ft_iarab372.locked_hit), and the six-word windows of locked_vowel.jsonl, devside_vowel.jsonl, typed_sentences.jsonl,
roles371_open / locked_roles371.jsonl and the shelf — read by the machine, as tools/ml/tashkil_extract.py reads them; nothing printed.
"""
import argparse, collections, concurrent.futures as CF, hashlib, json, os, pathlib, random, re, sys, time, urllib.error, urllib.parse, urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "ml"))
import tk369 as T

REPO = "AuthenticIlm/Shamela4_Full_DB"
REV = "07554bee488a12955dd5231d08487ae7ce767d1e"           # the snapshot read (2026-05-19); pinned so a re-run reads the same files
API = "https://huggingface.co/api/datasets/%s/tree/%s/" % (REPO, REV)
RES = "https://huggingface.co/datasets/%s/resolve/%s/" % (REPO, REV)
UA = {"User-Agent": "corpus-builder/1.0"}
SEED = "v373-CORP"
CLASSICAL = 1300            # the main author died by 1300 H (≈ 1883 CE): long out of any copyright of his own

# Shamela category → the genre balanced here (None: not taken — modern catalogues, journals, indexes; the Qurʾān sciences that quote the muṣḥaf)
GENRE = {1: "aqida", 2: "aqida", 3: "tafsir", 4: "tafsir", 5: None, 6: "hadith", 7: "hadith", 8: "hadith", 9: "hadith", 10: "hadith",
         11: "fiqh", 12: "fiqh", 13: "other", 14: "fiqh", 15: "fiqh", 16: "fiqh", 17: "fiqh", 18: "fiqh", 19: "fiqh", 20: "fiqh", 21: "fiqh",
         22: "fiqh", 23: "adab", 24: "sira", 25: "tarikh", 26: "tarikh", 27: "tarikh", 28: "tarikh", 29: "nahw", 30: "nahw", 31: "nahw",
         32: "adab", 33: "nahw", 34: "shir", 35: "nahw", 36: "adab", 37: None, 38: "other", 39: "adab", 40: "other"}
# titles walled: the poem of the locked role set and its commentaries; the iʿrāb books the v372 sets were read from (their labels are DEV / LOCKED)
# (v369-vowel) the Shamela prints whose sentences are in the LOCKED vowel set (tools/eval/build_locked_vowel.py SHAMELA), by id and by title;
# (v371-R) the Burda's iʿrāb books; (v372-DATA) the iʿrāb books of the ḥadīth / Qurʾān sets (their DEV and LOCKED tiers came from them)
WALL_IDS = {10018, 6987, 6961, 149873, 149871, 149483, 17904, 9779, 23652, 13237, 5538, 22928, 23587, 7001, 14299, 98123, 150600}
WALL_TITLE = re.compile("النحو الواضح|اللمع في العربية|الجمل في النحو|قيس بن الخطيم|عامر بن الطفيل|سلامة بن جندل|الهذليين|البردة|بردة|الكواكب الدرية|إعراب ما يشكل من ألفاظ الحديث|عقود الزبرجد|شواهد التوضيح|العدة في إعراب العمدة|إعراب ثلاثين سورة|مشكل إعراب القرآن|التبيان في إعراب القرآن|إعراب القرآن")
EDITOR_TOC = re.compile("مقدم[ةه] (ال)?(محقق|تحقيق|التحقيق|الناشر|المعتني|المراجع|الطبعة|المصحح)|المقدمة التحقيقية|قسم الدراسة|الدراسة|دراسة|ترجمة (ال)?مؤلف|ترجمة المصنف|التعريف ب|وصف (ال)?نسخ|النسخ الخطية|صور (من )?(ال)?مخطوط|منهج (ال)?تحقيق|عملي في|عملنا في|فهرس|الفهارس|المصادر والمراجع|ثبت المراجع|كلمة (ال)?ناشر|تقديم|تقريظ|بين يدي")


def get(url, rng=None, tries=4):
    h = dict(UA)
    if rng: h["Range"] = "bytes=%d-%d" % rng
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=120) as r: return r.read()
        except Exception as e:
            if k == tries - 1: raise
            time.sleep(3 * (k + 1))


def q(path): return urllib.parse.quote(path)


def norm_title(s):
    s = T.fold(re.sub("[^ء-ي ]", " ", T.nfc(s or ""))); return " ".join(s.split())


def tashkeela_titles():
    sp = json.loads((ROOT / "tools/ml/corpus_split.json").read_text(encoding="utf-8"))["books"]
    return {norm_title(n): b["split"] for n, b in sp.items()}


def tk_wall(title, tk, author="", death=None):
    """a Shamela title that names a Tashkeela book (the whole Tashkeela title inside it, or it inside the Tashkeela one when long), or, whatever
    the wording, the same WORK by its author and naming words (v377-ML: tk_works.py; three books had walked through under another wording)"""
    import tk_works
    w = tk_works.work(title, author, death)
    if w: return tk[norm_title(w)]
    t = norm_title(title)
    for n, s in tk.items():
        if len(n) < 6: continue
        if n in t or (len(t) >= 10 and t in n): return s
    return None


def betaka(txt):
    """the bibliographic card → editor, edition, publisher (as written; «» where the card names none)"""
    out = {}
    for line in re.split("[\r\n]+", txt or ""):
        m = re.match(r"\s*(المحقق|تحقيق|حققه|المحققون|دراسة وتحقيق|اعتنى به|ضبطه|ضبط|المعتني|الطبعة|الناشر|عدد الأجزاء|عدد الصفحات)\s*[:：]\s*(.+)", line)
        if m:
            k = {"تحقيق": "المحقق", "حققه": "المحقق", "المحققون": "المحقق", "دراسة وتحقيق": "المحقق", "اعتنى به": "المحقق", "المعتني": "المحقق", "ضبطه": "المحقق", "ضبط": "المحقق"}.get(m.group(1), m.group(1))
            out.setdefault(k, m.group(2).strip())
    return {"editor": out.get("المحقق", ""), "edition": out.get("الطبعة", ""), "publisher": out.get("الناشر", ""), "volumes": out.get("عدد الأجزاء", "")}


# ── index ────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
def cmd_index(A):
    if A.pylib: sys.path.insert(0, A.pylib)
    import pyarrow.parquet as pq
    W = pathlib.Path(A.work); (W / "dl").mkdir(parents=True, exist_ok=True)
    mp = W / "dl" / "book_metadata.parquet"
    if not mp.exists(): mp.write_bytes(get(RES + "_meta/book_metadata.parquet"))
    meta = pq.read_table(str(mp)).to_pylist()
    sizes = {}
    sz = W / "sizes.json"
    if sz.exists(): sizes = json.loads(sz.read_text(encoding="utf-8"))
    else:
        cats = sorted({x["path"] for x in json.loads(get(API)) if x["type"] == "directory" and not x["path"].startswith("_")})
        part = W / "sizes_part"; part.mkdir(exist_ok=True)
        for c in cats:
            pf = part / (hashlib.sha1(c.encode()).hexdigest()[:10] + ".json")
            if pf.exists(): sizes.update(json.loads(pf.read_text(encoding="utf-8"))); continue
            url = API + q(c) + "?recursive=true"; got = {}
            while url:
                for k in range(12):   # the Hub's API answers 429 when asked too fast: wait and ask again
                    try:
                        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
                            body = r.read(); link = r.headers.get("Link") or ""
                        break
                    except urllib.error.HTTPError as e:
                        if e.code != 429 or k == 11: raise
                        time.sleep(30 + 30 * k)
                for x in json.loads(body):
                    if x["path"].endswith("/pages.jsonl"): got[x["path"]] = (x.get("lfs") or {}).get("size") or x["size"]
                m = re.search(r'<([^>]+)>;\s*rel="next"', link); url = m.group(1) if m else None; time.sleep(2)
            pf.write_text(json.dumps(got, ensure_ascii=False), encoding="utf-8"); sizes.update(got)
            print("  %-40s %6d files so far" % (c, len(sizes)), flush=True)
        sz.write_text(json.dumps(sizes, ensure_ascii=False), encoding="utf-8")
    by_id = {}
    for p, s in sizes.items():
        bid = int(p.split("/")[1].split("__")[0]); by_id[bid] = (p, s)
    tk = tashkeela_titles(); c = collections.Counter(); out = []
    for x in meta:
        c["books"] += 1
        if x["is_hidden"]: c["hidden"] += 1; continue
        if x["book_type_label"] not in ("كتاب", "رسالة", "مخطوطة"): c["not a book (journal, lessons, thesis)"] += 1; continue
        d = x["main_author_death_hijri"]
        if d is None or d > CLASSICAL: c["author not classical (death > %d H or unknown)" % CLASSICAL] += 1; continue
        g = GENRE.get(x["category_id"])
        if g is None: c["category not taken (%s)" % x["category_name_ar"]] += 1; continue
        if x["shamela_id"] in WALL_IDS or WALL_TITLE.search(x["title_ar"] or ""): c["walled by id / title (the locked vowel set's Shamela prints, the Burda, the v372 iʿrāb books)"] += 1; continue
        s = tk_wall(x["title_ar"], tk, x["main_author_name_ar"], d)
        if A.works and not s: continue
        if s and not A.works: c["walled by title: a Tashkeela %s book" % s] += 1; continue
        if s: c["a work of Tashkeela's list: %s" % s] += 1
        if x["book_id"] not in by_id: c["no pages file"] += 1; continue
        p, size = by_id[x["book_id"]]
        b = betaka(x["betaka_text"])
        out.append({"book_id": x["book_id"], "shamela_id": x["shamela_id"], "title": x["title_ar"], "author": x["main_author_name_ar"], "death": d,
                    "category": x["category_name_ar"], "genre": g, "path": p, "size": size, **b, **({"tk_split": s, "tk_work": __import__("tk_works").work(x["title_ar"], x["main_author_name_ar"], d)} if A.works else {})})
        c["candidates"] += 1
    (W / "candidates.json").write_text(json.dumps(out, ensure_ascii=False, indent=0), encoding="utf-8")
    print(json.dumps(dict(c), ensure_ascii=False, indent=1)); print("bytes of candidates: %.1f GB" % (sum(x["size"] for x in out) / 1e9))


# ── the matn of a page ───────────────────────────────────────────────────────────────────────────────────────────────────────────
_SPAN = re.compile(r"<span[^>]*data-type=.title.[^>]*>.*?</span>", re.S)
_TAG = re.compile(r"<[^>]+>")
_FN = re.compile(r"\(?¬[0-9٠-٩]+\)?|\([0-9٠-٩]+\)")
_BR = re.compile(r"\[[^\]]{0,400}\]")
_QUR = re.compile(r"﴿[^﴾]{0,2000}﴾")
_HON = re.compile("[ﷺ﵁-﵏ﷀ-﷿]")
_PG = re.compile("⦗[^⦘]{0,20}⦘")
LETTER = re.compile("[ء-غف-يٱ]")
MARKS = re.compile("[ً-ْٰ]")


def matn(body):
    t = _SPAN.sub("\r", body or ""); t = _QUR.sub(" ﴾ ", t); t = _BR.sub(" | ", t); t = _TAG.sub(" ", t); t = _PG.sub(" ", t); t = _FN.sub(" ", t); t = _HON.sub(" ", t)
    return t


def density(text):
    """→ (letters that may carry a mark, letters that carry one, words, fully vowelled words (tk369.wcode = 2))"""
    nl = nm = nw = n2 = 0
    for tok in re.findall("[ء-غف-يٱً-ْٰـ]+", text):
        L = T.per_letter(T.nfc(tok))
        if not L: continue
        nw += 1; n2 += T.wcode(tok) == 2
        for i, (ch, m) in enumerate(L):
            if ch in "اىآٱ": continue
            nl += 1; nm += bool(m)
    return nl, nm, nw, n2


# ── probe ────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
def probe_one(x, chunk=60000):
    size = x["size"]; url = RES + q(x["path"]); st = [0, 0, 0, 0]; pages = 0; at = []
    offs = [0] if size <= 3 * chunk else [int(size * f) for f in (0.2, 0.5, 0.8)]
    for o in offs:
        raw = get(url, (o, min(size - 1, o + chunk - 1))).decode("utf-8", "ignore")
        lines = raw.split("\n")
        if o: lines = lines[1:]
        if o + chunk < size: lines = lines[:-1]
        for l in lines:
            try: p = json.loads(l)
            except Exception: continue
            d = density(matn(p.get("body"))); pages += 1
            for i in range(4): st[i] += d[i]
    return {"book_id": x["book_id"], "pages": pages, "letters": st[0], "marked": st[1], "words": st[2], "full": st[3],
            "lr": round(st[1] / st[0], 4) if st[0] else 0, "wr": round(st[3] / st[2], 4) if st[2] else 0}


def cmd_probe(A):
    W = pathlib.Path(A.work); C = json.loads((W / "candidates.json").read_text(encoding="utf-8"))
    pf = W / "probe.jsonl"; done = set()
    if pf.exists(): done = {json.loads(l)["book_id"] for l in pf.read_text(encoding="utf-8").splitlines() if l.strip()}
    todo = [x for x in C if x["book_id"] not in done]; print("probe: %d done, %d to go" % (len(done), len(todo)), flush=True)
    o = open(pf, "a", encoding="utf-8"); t0 = time.time(); k = 0
    with CF.ThreadPoolExecutor(A.workers) as ex:
        fut = {ex.submit(probe_one, x): x for x in todo}
        for f in CF.as_completed(fut):
            k += 1
            try: o.write(json.dumps(f.result(), ensure_ascii=False) + "\n"); o.flush()
            except Exception as e: print("  !! %s: %s" % (fut[f]["book_id"], str(e)[:80]), flush=True)
            if k % 200 == 0: print("  %d / %d  %.0f s" % (k, len(todo), time.time() - t0), flush=True)
    o.close()


# ── select ───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
CAP = {"hadith": 2_500_000, "fiqh": 2_500_000, "tafsir": 2_000_000, "tarikh": 2_000_000, "adab": 2_000_000, "nahw": 2_000_000,
       "sira": 2_000_000, "aqida": 1_500_000, "shir": 500_000, "other": 300_000}      # words kept per genre: no genre drowns the rest
BOOK_CAP = 250_000                                                                     # words kept per book


def cmd_select(A):
    W = pathlib.Path(A.work); C = {x["book_id"]: x for x in json.loads((W / "candidates.json").read_text(encoding="utf-8"))}
    P = [json.loads(l) for l in (W / "probe.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    keep = [dict(C[p["book_id"]], probe_lr=p["lr"], probe_wr=p["wr"]) for p in P if p["book_id"] in C and p["words"] >= 300 and p["lr"] >= A.bar]
    keep.sort(key=lambda x: hashlib.sha1(("%s|%d" % (SEED, x["book_id"])).encode()).hexdigest())   # the order books are read in: seeded, not by size
    (W / "selected.json").write_text(json.dumps(keep, ensure_ascii=False, indent=0), encoding="utf-8")
    c = collections.Counter(x["genre"] for x in keep); b = collections.Counter()
    for x in keep: b[x["genre"]] += x["size"]
    print("selected %d books (page-sample letter coverage ≥ %.2f): %s" % (len(keep), A.bar, {g: (c[g], "%.0f MB" % (b[g] / 1e6)) for g in sorted(c)}))


# ── the walls ────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
def _f(w): return re.sub("[^ء-ي]", "", T.fold(T.clean_tok(w)))


def text_walls(work):
    """(ft_data's Wall, the extra n-gram sets, counts). The locked files are read by the machine for their n-grams only."""
    import ft_data as D
    Wd, n = D.build_wall(work, with_owner_all=True)
    g6, short = set(), set(); c = collections.Counter()
    def add(words, what):
        f = [x for x in (_f(w) for w in words) if x]
        if len(f) >= 6: g6.update(" ".join(f[i:i + 6]) for i in range(len(f) - 5))
        elif len(f) >= 4: short.add(" ".join(f))
        c[what] += 1
    ev = ROOT / "content/eval"
    for fn in ("locked_vowel.jsonl", "devside_vowel.jsonl"):
        for l in (ev / fn).read_text(encoding="utf-8").splitlines():
            if l.strip(): add(json.loads(l)["text"].split(), fn)
    for fn in ("locked_roles371.jsonl", "roles371_open.jsonl"):
        for l in (ev / fn).read_text(encoding="utf-8").splitlines():
            if l.strip():
                r = json.loads(l); add(r.get("text", "").split() or [x["w"] for x in r.get("words", [])], fn)
    for l in (ev / "typed_sentences.jsonl").read_text(encoding="utf-8").splitlines():
        if l.strip(): r = json.loads(l); add(((r.get("expect") or {}).get("vowelled") or r.get("text") or "").split(), "typed_sentences.jsonl")
    pk = sorted(p for p in (ROOT / "content/samples").iterdir() if p.is_dir()); up = ROOT / "content/user-uploads"
    if up.exists(): pk += sorted(p for p in up.iterdir() if p.is_dir())
    for p in pk:
        for cf in sorted((p / "chapters").glob("*.json")):
            try: ch = json.loads(cf.read_text(encoding="utf-8"))
            except Exception: continue
            for sen in ch.get("sentences", []): add([(t.get("surface") or {}).get("full") or "" for t in sen.get("tokens", [])], "shelf sentences")
    n = dict(n); n.update({"n-gram wall: " + k: v for k, v in c.items()}); n["n-gram wall: six-word windows"] = len(g6); n["n-gram wall: whole 4–5-word items"] = len(short)
    return Wd, g6, short, n


def wall_hit(ws, Wd, g6, short):
    import ft_iarab372 as I
    f = [x for x in (_f(w) for w in ws) if x]
    for i in range(len(f) - 5):
        if " ".join(f[i:i + 6]) in g6: return "six words with a locked / dev-side / DEV / role-test / shelf sentence"
    for k in (4, 5):
        for i in range(len(f) - k + 1):
            if " ".join(f[i:i + k]) in short: return "holds a whole short locked / dev-side / DEV / shelf item"
    return Wd.hit([T.clean_tok(w) for w in ws]) or I.locked_hit([T.clean_tok(w) for w in ws])


# ── extract ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
def fetch(url, dest):
    for k in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=300) as r, open(dest, "wb") as o:
                while True:
                    b = r.read(1 << 20)
                    if not b: break
                    o.write(b)
            return
        except Exception:
            if k == 3: raise
            time.sleep(5 * (k + 1))


def editor_pages(toc):
    """the toc → (sorted page ids of headings, flagged?) : a heading of the editor, and everything under it, is not matn"""
    by = {t["title_id"]: t for t in toc}; memo = {}
    def flag(t):
        k = t["title_id"]
        if k in memo: return memo[k]
        memo[k] = False; v = bool(EDITOR_TOC.search(t.get("title_text") or ""))
        if not v and t.get("parent_id") in by: v = flag(by[t["parent_id"]])
        memo[k] = v; return v
    L = sorted(((t["page_id"] or 0), flag(t)) for t in toc)
    return [p for p, _ in L], [f for _, f in L]


def cmd_extract(A):
    import bisect
    W = pathlib.Path(A.work); sel = json.loads((W / "selected.json").read_text(encoding="utf-8"))
    tmp = W / "tmp"; tmp.mkdir(exist_ok=True)
    Wd, g6, short, wn = text_walls(W); print("walls:", json.dumps(wn, ensure_ascii=False), flush=True)
    out = W / "corpus.jsonl"; booksf = W / "books_done.jsonl"
    done = {}
    if booksf.exists():
        for l in booksf.read_text(encoding="utf-8").splitlines():
            if l.strip(): r = json.loads(l); done[r["book_id"]] = r
    have = collections.Counter(); seen = set(); cap = {g: 10 ** 9 for g in CAP} if A.no_genre_cap else CAP; t00 = time.time()
    for r in done.values(): have[r["genre"]] += r["words_kept"]
    if A.seen:   # the passages of an earlier work folder: none is taken twice
        for l in open(A.seen, encoding="utf-8"):
            if l.strip(): seen.add(hashlib.sha1(" ".join(_f(w) for w in json.loads(l)["w"]).encode()).hexdigest()[:16])
    if out.exists():
        for l in out.read_text(encoding="utf-8").splitlines():
            if l.strip(): seen.add(hashlib.sha1(" ".join(_f(w) for w in json.loads(l)["w"]).encode()).hexdigest()[:16])
    o = open(out, "a", encoding="utf-8"); ob = open(booksf, "a", encoding="utf-8"); tot = collections.Counter()
    for x in sel:
        g = x["genre"]
        if x["book_id"] in done or have[g] >= cap[g]: continue
        if A.seconds and time.time() - t00 > A.seconds: print("time is up: the same command goes on from here", flush=True); break
        if x["size"] > A.max_bytes: tot["books passed over: pages file larger than --max-bytes"] += 1; continue
        t0 = time.time(); pf = tmp / "pages.jsonl"; tf = tmp / "toc.jsonl"
        try:
            fetch(RES + q(x["path"]), pf)
            try: fetch(RES + q(x["path"].replace("/pages.jsonl", "/toc.jsonl")), tf); toc = [json.loads(l) for l in tf.read_text(encoding="utf-8").splitlines() if l.strip()]
            except Exception: toc = []
        except Exception as e:
            print("  !! %d: %s" % (x["book_id"], str(e)[:80]), flush=True); continue
        tp, tfl = editor_pages(toc); c = collections.Counter(); kept = []; room = min(A.book_cap, cap[g] - have[g]); share = min(1, 1.15 * A.book_cap / x["est"]) if A.spread and x.get("est") else 1
        for l in pf.open(encoding="utf-8"):
            if not l.strip(): continue
            p = json.loads(l); c["pages"] += 1
            if share < 1 and int(hashlib.sha1(("%s|%d|%s" % (SEED, x["book_id"], p.get("page_id"))).encode()).hexdigest()[:8], 16) / 2 ** 32 >= share: c["pages passed over: the book's share is drawn from its whole length"] += 1; continue
            pid = p.get("page_id") or 0; i = bisect.bisect_right(tp, pid) - 1
            if tp and (i < 0 or tfl[i]): c["pages under an editor's heading (or before the first heading)"] += 1; continue
            text = matn(p.get("body")); nl, nm, nw, n2 = density(text)
            if not nl or nm / nl < A.bar: c["pages under the bar"] += 1; continue
            c["pages kept"] += 1; k = 0
            for u in T.units(text):
                for pc in T.pieces(u, 4, 25):
                    k += 1; c["pieces"] += 1
                    if sum(1 for w in pc if T.wcode(T.clean_tok(w)) == 2) < 0.8 * len(pc): c["pieces under 80 % fully vowelled words"] += 1; continue
                    h = hashlib.sha1(" ".join(_f(w) for w in pc).encode()).hexdigest()[:16]
                    if h in seen: c["pieces already in the corpus (same letters)"] += 1; continue
                    hit = wall_hit(pc, Wd, g6, short)
                    if hit: c["dropped: " + hit.split(" · ")[0]] += 1; continue
                    seen.add(h); kept.append({"b": x["book_id"], "g": g, "p": p.get("page_num"), "k": "%s.%d" % (pid, k), "w": pc}); c["words kept"] += len(pc)
                    if c["words kept"] >= room: break
                if c["words kept"] >= room: break
            if c["words kept"] >= room: break
        for r in kept: o.write(json.dumps(r, ensure_ascii=False) + "\n")
        o.flush(); have[g] += c["words kept"]
        rec = {k: x[k] for k in ("book_id", "shamela_id", "title", "author", "death", "category", "genre", "editor", "edition", "publisher")}
        rec.update({"pages": c["pages"], "pages_kept": c["pages kept"], "pieces_kept": len(kept), "words_kept": c["words kept"], "counts": dict(c)})
        ob.write(json.dumps(rec, ensure_ascii=False) + "\n"); ob.flush()
        for k, v in c.items(): tot[k] += v
        pf.unlink(missing_ok=True); tf.unlink(missing_ok=True)
        print("  %-7d %-8s %-48s %6d pages %8d words  %5.0f s   [%s %d]" % (x["book_id"], g, x["title"][:48], c["pages kept"], c["words kept"], time.time() - t0, g, have[g]), flush=True)
    o.close(); ob.close()
    print(json.dumps({"by genre": dict(have), "this run": dict(tot)}, ensure_ascii=False, indent=1))


# ── the rights position of the EDITION (from the bibliographic card only; «unknown» where it does not say) ─────────────────────────
OLD_CE = 1955                       # printed by 1955, or every named editor dead by 1955 (life + 70 in 2026)
_DIG = str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789")
_EDV = re.compile("حقق|تحقيق|حقه|علق|تعليق|ضبط|صحح|تصحيح|اعتن|عني|خرج|راجع|دراسة|شرح|قدم|جمعه|رتبه|المحقق|إشراف|مراجعة")


def _years(line):
    """the years a line names, as CE (a number 1200–1460 is hijri: × 0.970 + 622)"""
    out = []
    for m in re.finditer(r"(?<!\d)(\d{4})(?!\d)", line.translate(_DIG)):
        y = int(m.group(1))
        if 1200 <= y <= 1460: out.append(round(y * 0.970 + 622))
        elif 1800 <= y <= 2030: out.append(y)
    return out


def edition_class(card, publisher_field=""):
    """→ {cls: a | b | c | unknown, why, editors, editors_dead_by, print_year}. a = an old print (≤ 1955) or every named editor dead 70+ years;
    b = no editor named and no publisher (the card is bare), or the text is Shamela's / Jawāmiʿ al-Kalim's own typing of a manuscript;
    c = a named editor or a publisher of a print after 1955; unknown = what the card leaves open (no year, no editor's death date)"""
    eds, deaths, years = [], [], []; pub = ""
    for line in re.split("[\r\n]+", card or ""):
        l = line.strip()
        if not l or l.startswith(("الكتاب", "المؤلف", "عدد", "[", "*", "-")): continue
        k, _, v = l.partition(":")
        if l.startswith("الناشر"): pub = v.strip(); years += _years(v); continue
        if l.startswith("الطبعة"): years += _years(v); continue
        if l.startswith("تنبيه") or re.match(r"^[0-9٠-٩]", l):
            if re.search("طبع|طبعة|المطبعة", l): years += _years(l)
            continue
        if v and _EDV.search(k) and len(k) < 60:
            eds.append(v.strip())
            for m in re.finditer(r"\[(?:ت\s*)?([0-9٠-٩]{4})\s*هـ?\]", v): deaths.append(int(m.group(1).translate(_DIG)))
    pub = pub or publisher_field or ""
    pr = min(years) if years else None
    own = bool(re.search("جوامع الكلم|المكتبة الشاملة|موقع ", pub)) and not eds
    all_dead = bool(eds) and len(deaths) >= len(eds) and max(deaths) * 0.970 + 622 <= OLD_CE
    if pr is not None and pr <= OLD_CE: c, why = "a", "printed %d" % pr
    elif all_dead: c, why = "a", "every named editor dead by %d" % OLD_CE
    elif own: c, why = "b", "Shamela / Jawāmiʿ al-Kalim's own typing (no editor named)"
    elif not eds and not pub and pr is None: c, why = "b", "the card names no editor, no publisher, no year"
    elif pr is not None: c, why = "c", "printed %d%s" % (pr, ", editor named" if eds else ", publisher only")
    else: c, why = "unknown", "no year on the card" + (", the editor's death not stated" if eds else ", publisher only")
    return {"cls": c, "why": why, "editors": eds, "print_year": pr, "editor_deaths_h": deaths}


def cmd_classes(A):
    if A.pylib: sys.path.insert(0, A.pylib)
    import pyarrow.parquet as pq
    W = pathlib.Path(A.work); M = {x["book_id"]: x for x in pq.read_table(str(W / "dl" / "book_metadata.parquet")).to_pylist()}
    B = [json.loads(l) for l in (W / "books_done.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    out = {b["book_id"]: edition_class(M[b["book_id"]]["betaka_text"], b.get("publisher", "")) for b in B}
    (W / "edition_class.json").write_text(json.dumps(out, ensure_ascii=False, indent=0), encoding="utf-8")
    c = collections.Counter(); w = collections.Counter(); g = collections.defaultdict(collections.Counter)
    for b in B:
        if b["words_kept"] <= 0: continue
        k = out[b["book_id"]]["cls"]; c[k] += 1; w[k] += b["words_kept"]; g[k][b["genre"]] += b["words_kept"]
    for k in sorted(c): print("  %-8s %3d books %10d words   %s" % (k, c[k], w[k], dict(sorted(g[k].items()))))


# ── plug · sample · agree ────────────────────────────────────────────────────────────────────────────────────────────────────────
LICENSE_TAG = ("Shamela 4 dump (huggingface.co/datasets/AuthenticIlm/Shamela4_Full_DB, tagged MIT; its card: research and personal use, "
               "respect the editors' and publishers' rights): classical matn, authors d. ≤ 1300 H — public domain; the editions' vowelling "
               "is the editors'; the owner ruled on 2026-12-23 that it may be trained on and shipped (research/data-licences-2026-12.md, last section)")


SUKUN = "\u0652"


def tidy(ws):
    """a piece as it is taught → its tokens, or None. (1) a token with a tatweel is a word cut at a page's edge: the piece is left out;
    (2) a CLOSING sukūn before a word that opens with the hamza of waṣl — the article or a plain alif («لَوْ اشْتَرَى», «مِنْ الْآخِرَةِ», «أُقِيمَتْ الْجَمَاعَةُ») is the print's habit, not
    the reading (the waṣl takes a vowel): that one mark is taken off, so the word's ending is unwritten (masked), never taught wrong"""
    if any("ـ" in w for w in ws): return None
    out = list(ws)
    for i in range(len(out) - 1):
        nx = T.clean_tok(out[i + 1])
        if nx[:1] in ("ا", "ٱ") and T.clean_tok(out[i]).endswith(SUKUN):     # a plain alif opening the next word: the hamza of waṣl
            core = T.clean_tok(out[i]); tail = out[i][len(core):]; out[i] = core[:-1] + tail
    return out


# books read and then left out by hand, with the reason (the author's death date is not the text's)
EXCLUDE = {4708: "«رباعيات الخيام»: the Arabic is a modern translation of the Persian quatrains, not the author's text"}


def read_corpus(W, raw=False):
    R = [json.loads(l) for l in (pathlib.Path(W) / "corpus.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    if raw: return R
    R = [r for r in R if r["b"] not in EXCLUDE]
    out = []
    for r in R:
        w = tidy(r["w"])
        if w: out.append(dict(r, w=w))
    return out


def cmd_plug(A):
    W = pathlib.Path(A.work); R = read_corpus(W); out = W / "shamela373_plug.jsonl"
    meta = {"source": "shamela373", "license": LICENSE_TAG, "ship": True, "teach": ["end", "diac"], "split": "train", "implicit": False,
            "note": "v373-CORP: fully vowelled pages (≥ %.0f %% of the letters that take a mark carry one) of classical books, matn only, walled; "
                    "pieces of 4–25 words with ≥ 80 %% of their words fully vowelled; books: tools/ml/shamela373_books.json. ship=true by the "
                    "owner's ruling of 2026-12-23." % (100 * A.bar)}
    with open(out, "w", encoding="utf-8") as o:
        o.write(json.dumps({"_meta": meta}, ensure_ascii=False) + "\n")
        E = json.loads((W / "edition_class.json").read_text(encoding="utf-8")) if (W / "edition_class.json").exists() else {}
        for r in R: o.write(json.dumps({"id": "%d:%s" % (r["b"], r["k"]), "group": str(r["b"]), "genre": r["g"], "edition_class": (E.get(str(r["b"])) or {}).get("cls", "unknown"),
                                        "words": [{"w": T.clean_tok(w)} for w in r["w"]]}, ensure_ascii=False) + "\n")
    print("plug: %d records, %d words → %s" % (len(R), sum(len(r["w"]) for r in R), out))


def draw(R, n_words=None, n=None, seed="sample"):
    """a sample spread evenly over the genres (seeded): n pieces, or pieces until n_words words"""
    by = collections.defaultdict(list)
    for r in R: by[r["g"]].append(r)
    for g in by: by[g].sort(key=lambda r: hashlib.sha1(("%s|%s|%d|%s" % (SEED, seed, r["b"], r["k"])).encode()).hexdigest())
    out, i, w = [], 0, 0; G = sorted(by)
    while (n is None or len(out) < n) and (n_words is None or w < n_words):
        g = G[i % len(G)]; k = i // len(G); i += 1
        if k < len(by[g]): out.append(by[g][k]); w += len(by[g][k]["w"])
        if i > 10 * (n or 0) + 10 * (n_words or 0): break
    return out


def cmd_sample(A):
    R = read_corpus(A.work); S = draw(R, n=A.n, seed=A.seed)
    for j, r in enumerate(S, 1): print("%3d  [%s %d p.%s]  %s" % (j, r["g"], r["b"], r["p"], " ".join(r["w"])))


def cmd_agree(A):
    """2,000 words → WORK/agree_rows.jsonl in ft_data's row form (no labels but end + diac), for `ft_train.py predict`; then `--score`"""
    import ft_data as D
    W = pathlib.Path(A.work); hosts = set(json.loads(pathlib.Path(A.hosts).read_text(encoding="utf-8")))
    if A.score:
        rows = [json.loads(l) for l in (W / (A.name + "_rows.jsonl")).read_text(encoding="utf-8").splitlines() if l.strip()]
        P = {json.loads(l)["id"]: json.loads(l) for l in pathlib.Path(A.score).read_text(encoding="utf-8").splitlines() if l.strip()}
        DI = D.DIAC; KEY = {"o": "-", "e": "a", "ae": "a", "Sae": "Sa"}; ki = lambda c: KEY.get(c, c)
        c = collections.Counter(); byg = collections.defaultdict(collections.Counter); dis = []
        for r in rows:
            p = P.get(r["id"]) or {}
            for j, w in enumerate(r["words"]):
                g = r.get("genre") or ""; d = r["diac"][j]; pd = (p.get("diac") or [None] * len(r["words"]))[j]
                e = r["end"][j]; pe = (p.get("end") or [None] * len(r["words"]))[j]
                if e and pe: ok = D.END_CLASSES[max(range(len(pe)), key=lambda i: pe[i])] == e; c["end n"] += 1; c["end agree"] += ok; byg[g]["end n"] += 1; byg[g]["end agree"] += ok
                if not d or not pd or len(pd) != len(d): continue
                full = all(x is not None for x in d); wok = True
                for jj, x in enumerate(d):
                    if x is None or not pd[jj]: continue
                    ks = collections.Counter()
                    for i, q in enumerate(pd[jj]): ks[ki(DI[i])] += q
                    hit = ks.most_common(1)[0][0] == ki(x); c["letters"] += 1; c["letters agree"] += hit; wok = wok and hit
                if full:
                    c["whole words"] += 1; c["whole words agree"] += wok; byg[g]["words"] += 1; byg[g]["agree"] += wok
                    if not wok: dis.append(r["vow"][j])
        pc = lambda a, b: "%.2f %% (%d / %d)" % (100.0 * a / b, a, b) if b else "—"
        print("%s: whole word %s · letters %s · ending %s" % (A.name, pc(c["whole words agree"], c["whole words"]), pc(c["letters agree"], c["letters"]), pc(c["end agree"], c["end n"])))
        for g in sorted(byg): print("   %-8s whole word %s · ending %s" % (g, pc(byg[g]["agree"], byg[g]["words"]), pc(byg[g]["end agree"], byg[g]["end n"])))
        (W / (A.name + "_disagree.json")).write_text(json.dumps(dis, ensure_ascii=False), encoding="utf-8"); return
    if A.devside:   # the Tashkeela side of the comparison: devside_vowel.jsonl (DEV, readable), its non-Qurʾān genres
        L = [json.loads(l) for l in (ROOT / "content/eval/devside_vowel.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
        R = [{"b": 0, "g": r["genre"], "k": r["id"], "p": 0, "w": r["text"].split()} for r in L if r["genre"] != "quran"]
    else: R = read_corpus(W)
    S = draw(R, n_words=A.words, seed="agree"); E = lambda v: D.end_class(v, hosts) if v else None; rows = []
    for r in S:
        ws = [D.clean(T.clean_tok(w)) for w in r["w"]]; ws = [w for w in ws if D.bare(w)]
        vow = [w if D.C.MARK.search(w) else None for w in ws]; words = [D.bare(w) for w in ws]
        diac = [d if d and len(d) == len(b) else None for d, b in zip((D.diac_of(v) if v else None for v in vow), words)]
        rows.append({"id": "%s:%s" % (r["b"], r["k"]), "source": "agree", "split": "dev", "genre": r["g"], "words": words, "vow": vow, "end": [E(v) for v in vow],
                     "role": [None] * len(words), "case": [None] * len(words), "diac": diac, "teach": ["end", "diac"], "ship": False})
    (W / (A.name + "_rows.jsonl")).write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    print("%s: %d rows, %d words → %s" % (A.name, len(rows), sum(len(r["words"]) for r in rows), W / (A.name + "_rows.jsonl")))


def cmd_export(A):
    """the walled corpus for the ML agent: one row a piece, with its book and the edition's rights class (ship: true, the owner's ruling)"""
    W = pathlib.Path(A.work); E = json.loads((W / "edition_class.json").read_text(encoding="utf-8")); R = read_corpus(W); c = collections.Counter(); n = 0
    with open(A.out, "w", encoding="utf-8") as o:
        o.write(json.dumps({"_meta": {"source": "shamela373", "license": LICENSE_TAG, "ship": True, "teach": ["end", "diac"], "split": "train",
                                      "edition_class": "a = printed ≤ 1955 or every named editor dead by 1955 · b = no editor named / Shamela's or Jawāmiʿ al-Kalim's own typing · c = a named editor or a publisher of a print after 1955 · unknown = the card does not say",
                                      "books": "tools/ml/shamela373_books.json"}}, ensure_ascii=False) + "\n")
        for r in R:
            k = E[str(r["b"])]["cls"]; c[k] += len(r["w"]); n += 1
            o.write(json.dumps({"id": "%d:%s" % (r["b"], r["k"]), "book": r["b"], "genre": r["g"], "edition_class": k, "page": r["p"], "words": [T.clean_tok(w) for w in r["w"]]}, ensure_ascii=False) + "\n")
    print("export: %d pieces, %d words → %s · by edition class %s" % (n, sum(c.values()), A.out, dict(sorted(c.items()))))


def cmd_books(A):
    """the book list that is committed: tools/ml/shamela373_books.json (metadata and counts — no text)"""
    W = pathlib.Path(A.work); B = [json.loads(l) for l in (W / "books_done.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    E = json.loads((W / "edition_class.json").read_text(encoding="utf-8"))
    B = [dict(b, edition_class=E[str(b["book_id"])]["cls"], edition_why=E[str(b["book_id"])]["why"]) for b in B if b["words_kept"] > 0 and b["book_id"] not in EXCLUDE]
    g = collections.Counter(); gb = collections.Counter(); ec = collections.defaultdict(collections.Counter)
    for b in B: ec[b["edition_class"]]["books"] += 1; ec[b["edition_class"]]["words"] += b["words_kept"]; ec[b["edition_class"]][b["genre"]] += b["words_kept"]
    for b in B: g[b["genre"]] += b["words_kept"]; gb[b["genre"]] += 1
    out = {"_": "v373-CORP — the books of the shamela373 plug source (tools/ml/shamela373.py). Text is not here: the corpus stays in the scratch. "
                "editor / edition / publisher as the Shamela card writes them; the editors' vowelling is used by the owner's ruling of 2026-12-23.",
           "snapshot": {"repo": REPO, "revision": REV}, "bar": A.bar, "books": len(B), "words": sum(g.values()),
           "by_genre": {k: {"books": gb[k], "words": g[k]} for k in sorted(g)}, "by_edition_class": {k: dict(v) for k, v in sorted(ec.items())},
           "excluded": {str(k): v for k, v in EXCLUDE.items()},
           "list": [{k: b[k] for k in ("book_id", "shamela_id", "title", "author", "death", "genre", "editor", "edition", "publisher", "edition_class", "edition_why", "pages", "pages_kept", "words_kept")} for b in sorted(B, key=lambda b: (b["genre"], b["book_id"]))]}
    (ROOT / "tools/ml/shamela373_books.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: out[k] for k in ("books", "words", "by_genre", "by_edition_class")}, ensure_ascii=False))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("index"); s.add_argument("--work", required=True); s.add_argument("--pylib", default=""); s.add_argument("--works", action="store_true", help="(v377-ML) ONLY the works that Tashkeela also holds, read here from the dump (the owner's ruling of 2026-12-23)")
    s = sub.add_parser("probe"); s.add_argument("--work", required=True); s.add_argument("--workers", type=int, default=4)
    s = sub.add_parser("select"); s.add_argument("--work", required=True); s.add_argument("--bar", type=float, default=0.70)
    s = sub.add_parser("extract"); s.add_argument("--work", required=True); s.add_argument("--bar", type=float, default=0.70); s.add_argument("--max-bytes", type=int, default=600_000_000); s.add_argument("--book-cap", type=int, default=BOOK_CAP); s.add_argument("--no-genre-cap", action="store_true")
    s.add_argument("--spread", action="store_true", help="a book over its cap gives pages from its whole length, not its first ones (needs `est` in selected.json)"); s.add_argument("--seen", default=""); s.add_argument("--seconds", type=int, default=0)
    s = sub.add_parser("plug"); s.add_argument("--work", required=True); s.add_argument("--bar", type=float, default=0.70)
    s = sub.add_parser("books"); s.add_argument("--work", required=True); s.add_argument("--bar", type=float, default=0.70)
    s = sub.add_parser("sample"); s.add_argument("--work", required=True); s.add_argument("--n", type=int, default=100); s.add_argument("--seed", default="hand")
    s = sub.add_parser("agree"); s.add_argument("--work", required=True); s.add_argument("--hosts", required=True); s.add_argument("--words", type=int, default=2000)
    s.add_argument("--name", default="agree"); s.add_argument("--devside", action="store_true"); s.add_argument("--score", default="")
    s = sub.add_parser("export"); s.add_argument("--work", required=True); s.add_argument("--out", required=True)
    s = sub.add_parser("classes"); s.add_argument("--work", required=True); s.add_argument("--pylib", default="")
    A = ap.parse_args(); {"classes": cmd_classes, "export": cmd_export, "index": cmd_index, "probe": cmd_probe, "select": cmd_select, "extract": cmd_extract, "plug": cmd_plug, "books": cmd_books,
                          "sample": cmd_sample, "agree": cmd_agree}[A.cmd](A)
