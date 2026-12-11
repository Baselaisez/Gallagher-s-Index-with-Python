# -*- coding: utf-8 -*-
"""build_locked_vowel.py — the LOCKED vowelling test (v369-T1) and its DEV-side twin, cut by a seeded script out of whole books that
are in no training split and that no feeder of the app used.

  /usr/bin/python3 -I tools/eval/build_locked_vowel.py --raw <dir of downloads> --pylib <dir holding pyarrow> [--write]

  content/eval/locked_vowel.jsonl   LOCKED. Built ONCE (2026-12-03). Nobody reads it: this script and tools/eval_locked_vowel.js print
                                    aggregates only (by genre, by error class); no failing sentence is ever displayed; no rule or weight
                                    is fitted to it. If you find yourself looking at a line of it, stop and say so.
  content/eval/devside_vowel.jsonl  the same cut from the DEV-side books and sūras: the certainty tiers are calibrated on it; read it freely.
  tools/ml/corpus_split.json        every Tashkeela book's genre and split (train / dev / locked), drawn by tools/ml/tk369.split_books.

Genres and sources (gold = the source's own vowels; `code` says per word what the source wrote: 2 whole word, 1 the stem only, 0 partly):
  quran    whole sūras — the LOCKED sūras of content/eval/roles_split.json (`vowel_locked`: the tier both v369-T agents shared; the
           role half retired it on 2026-12-11, v371-R — for this set the sūras stay locked), the Tanzil «simple»
           text (tanzil.net, CC BY 3.0, via huggingface.co/datasets/nazimali/quran); a verse of 4–25 words, or a longer verse's
           stretches between two pause marks
  hadith · adab · usul · fiqh   LOCKED books of Tashkeela (GPL-2.0; huggingface.co/datasets/community-datasets/tashkeela)
  grammar  «النحو الواضح» (Shamela 10018), Ibn Jinnī's «اللمع في العربية» (Shamela 6987), «الجمل في النحو» (Shamela 6961): the
           examples these prints vowel — a sentence counts where ≥ 3 words and ≥ 30 % of its words are fully vowelled (only those words
           are graded)
  verse    the dīwāns of Qays b. al-Khaṭīm (Shamela 149873), ʿĀmir b. al-Ṭufayl (149871), Salāma b. Jandal (149483) and the first
           420 pages of «ديوان الهذليين» (17904): one bayt a line; the same 3-word / 30 % rule (these prints vowel lightly)
  msa      SadeedDiac-25's modern half (454 written paragraphs + 146 of WikiNews; Misraj AI, CC BY-NC-SA 4.0,
           huggingface.co/datasets/Misraj/SadeedDiac-25) — evaluation only

A sentence is 4–25 words between two strong stops (tools/ml/tk369.units / pieces), kept when ≥ 80 % of its words are fully vowelled
(grammar: see above), dropped when it shares five consecutive words with a story of the app or with content/eval/typed_sentences.jsonl
(or, shorter than five words, stands whole in them). Sampling: random.Random(369), a quota per genre, even over the genre's books.
"""
import argparse, collections, glob, html, json, os, pathlib, random, re, sys

ap = argparse.ArgumentParser()
ap.add_argument("--raw", required=True); ap.add_argument("--pylib", default=""); ap.add_argument("--write", action="store_true")
ap.add_argument("--roles-split", default="")
A = ap.parse_args()
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "ml"))
if A.pylib: sys.path.insert(0, A.pylib)
import tk369 as T

QUOTA = {"quran": 600, "hadith": 600, "adab": 700, "usul": 350, "fiqh": 500, "grammar": 500, "verse": 500, "msa": 600}
SHAMELA = {"grammar": [("10018", "النحو الواضح في قواعد اللغة العربية"), ("6987", "اللمع في العربية لابن جني"), ("6961", "الجمل في النحو")],
           "verse": [("149873", "ديوان قيس بن الخطيم"), ("149871", "ديوان عامر بن الطفيل"), ("149483", "ديوان سلامة بن جندل"), ("17904", "ديوان الهذليين")]}


def story_ngrams():
    """the app's own sentences and the DEV set, folded: five-word windows + the whole blob (for a shorter candidate)"""
    sents = []
    pk = sorted(p for p in (ROOT / "content/samples").iterdir() if p.is_dir())
    up = ROOT / "content/user-uploads"
    if up.exists(): pk += sorted(p for p in up.iterdir() if p.is_dir())
    for p in pk:
        for cf in sorted((p / "chapters").glob("*.json")):
            try: ch = json.loads(cf.read_text(encoding="utf-8"))
            except Exception: continue
            for sen in ch.get("sentences", []):
                ws = [T.fold((t.get("surface") or {}).get("full") or "") for t in sen.get("tokens", [])]
                sents.append([re.sub("[^ء-ي]", "", w) for w in ws if re.sub("[^ء-ي]", "", w)])
    for line in (ROOT / "content/eval/typed_sentences.jsonl").read_text(encoding="utf-8").splitlines():
        if not line.strip(): continue
        r = json.loads(line); t = (r.get("expect") or {}).get("vowelled") or r.get("text") or ""
        sents.append([x for x in (re.sub("[^ء-ي]", "", T.fold(w)) for w in t.split()) if x])
    grams = set(); blob = []
    for ws in sents:
        blob.append(" ".join(ws))
        for i in range(len(ws) - 4): grams.add(" ".join(ws[i:i + 5]))
    return grams, " | ".join(blob)


def ours(words, grams, blob):
    f = [re.sub("[^ء-ي]", "", T.fold(T.clean_tok(w))) for w in words]
    if len(f) < 5: return (" ".join(f)) in blob
    return any(" ".join(f[i:i + 5]) in grams for i in range(len(f) - 4))


def cand(toks, min_full=0.8, min_n=0, implicit=False):
    codes = [T.wcode(T.clean_tok(t), implicit) for t in toks]
    n2 = sum(1 for c in codes if c == 2)
    if n2 < max(min_n, min_full * len(toks)): return None
    return "".join(str(c) for c in codes)


def tashkeela_books(want):
    """yield (title, text) for the titles in `want`"""
    import pyarrow.parquet as pq
    for f in sorted(glob.glob(os.path.join(A.raw, "tashkeela", "*.parquet"))):
        pf = pq.ParquetFile(f)
        for b in pf.iter_batches(batch_size=1, columns=["book", "text"]):
            n = T.book_name(b.column(0)[0].as_py())
            if want is None or n in want: yield n, b.column(1)[0].as_py()


def book_sizes():
    import pyarrow.parquet as pq, pyarrow.compute as pc
    out = {}
    for f in sorted(glob.glob(os.path.join(A.raw, "tashkeela", "*.parquet"))):
        for b in pq.ParquetFile(f).iter_batches(batch_size=1, columns=["book", "text"]):
            out[T.book_name(b.column(0)[0].as_py())] = pc.utf8_length(b.column(1))[0].as_py()
    return out


def shamela_pages(bid):
    d = os.path.join(A.raw, "shamela", "b" + bid)
    fs = sorted(glob.glob(os.path.join(d, "p*.html")), key=lambda f: int(re.search(r"p(\d+)\.html$", f).group(1)))
    for f in fs:
        s = open(f, encoding="utf-8").read()
        m = re.search(r'<div class="nass[^"]*" data-page-id="(\d+)" data-page-num="(\d+)">(.*?)</div>\s*<div id="appended_pages">', s, re.S)
        if not m: continue
        body = m.group(3).split("<hr>", 1)[0]
        paras = re.findall(r"<p(?: [^>]*)?>(.*?)</p>", body, re.S)
        out = []
        for x in paras:
            x = re.sub(r'<a href="#p\d+" class="btn_tag[^>]*>.*?</a>', "", x, flags=re.S)
            x = re.sub(r"<br\s*/?>", "\n", x); x = html.unescape(re.sub(r"<[^>]+>", "", x)).replace(" ", " ")
            out.append(x)
        yield int(re.search(r"p(\d+)\.html$", f).group(1)), "\n".join(out)


def build(split_name, split, roles):
    grams, blob = story_ngrams()
    rng = random.Random(T.SEED if split_name == "locked" else T.SEED + 1)
    pools = collections.defaultdict(lambda: collections.defaultdict(list))   # genre → book → [(locus, toks, code)]
    stats = collections.Counter()
    # Tashkeela
    want = {n for n, v in split.items() if v["split"] == split_name}
    for name, text in tashkeela_books(want):
        g = split[name]["genre"]; pos = 0
        for u in T.units(text):
            for p in T.pieces(u):
                stats["cand:" + g] += 1
                c = cand(p)
                if not c: stats["partly:" + g] += 1; continue
                if ours(p, grams, blob): stats["ours:" + g] += 1; continue
                pools[g][name].append((str(stats["cand:" + g]), p, c, {"corpus": "tashkeela", "book": name}))
    # the Qurʾān
    suras = set(roles[split_name])
    for line in open(os.path.join(A.raw, "quran", "quran_simple.jsonl"), encoding="utf-8"):
        r = json.loads(line)
        if r["s"] not in suras: continue
        t = r["t"].replace("ـ", "")
        if r["a"] == 1 and r["s"] not in (1, 9): t = re.sub(r"^بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ\s*", "", t)
        segs = [T.QMARK.sub("", x).replace("۞", "").replace("۩", "").split() for x in re.split("[ۖ-ۜ]", t)]
        whole = [w for s in segs for w in s]
        outs = [whole] if 4 <= len(whole) <= 25 else [s for s in segs if 4 <= len(s) <= 25] if len(whole) > 25 else []
        for k, p in enumerate(outs):
            stats["cand:quran"] += 1
            if not all(T.WORD.match(w) for w in p): stats["odd:quran"] += 1; continue
            c = cand(p, implicit=True)
            if not c: stats["partly:quran"] += 1; continue
            if ours(p, grams, blob): stats["ours:quran"] += 1; continue
            pools["quran"]["%d" % r["s"]].append(("%d:%d#%d" % (r["s"], r["a"], k), p, c, {"corpus": "tanzil-simple", "book": "sura %d" % r["s"]}))
    if split_name == "locked":
        for g, books in SHAMELA.items():
            for bid, title in books:
                for pno, text in shamela_pages(bid):
                    if g == "verse": text = re.sub(r"[ \t]*(?:…|\.{2,}|\*+|[ \t]{3,})[ \t]*", " ", text)
                    for u in T.units(text):
                        for p in T.pieces(u):
                            stats["cand:" + g] += 1
                            c = cand(p, 0.3, 3)
                            if not c: stats["partly:" + g] += 1; continue
                            if ours(p, grams, blob): stats["ours:" + g] += 1; continue
                            pools[g][title].append(("p. %d" % pno, p, c, {"corpus": "shamela", "book": title, "shamela": int(bid)}))
        import pyarrow.parquet as pq
        for k, r in enumerate(pq.read_table(os.path.join(A.raw, "sadeed", "sadeed.parquet")).to_pylist()):
            if r["filename"] not in ("Our-Benchmark.csv", "WikiNewsTruth.txt"): continue
            for u in T.units(r["output"]):
                for p in T.pieces(u):
                    stats["cand:msa"] += 1
                    c = cand(p)
                    if not c: stats["partly:msa"] += 1; continue
                    if ours(p, grams, blob): stats["ours:msa"] += 1; continue
                    pools["msa"][r["filename"]].append(("row %d" % k, p, c, {"corpus": "SadeedDiac-25", "book": r["filename"]}))
    out = []; seen = set()
    for g in QUOTA:
        books = sorted(pools[g]);
        if not books: continue
        for b in books:   # one text once per genre
            uniq = []
            for it in pools[g][b]:
                key = " ".join(T.fold(T.clean_tok(w)) for w in it[1])
                if key in seen: stats["twice:" + g] += 1; continue
                seen.add(key); uniq.append(it)
            pools[g][b] = uniq
        per = QUOTA[g] // len(books); take = []
        for b in books:
            its = pools[g][b]; rng.shuffle(its); take.append(its[:per]); pools[g][b] = its[per:]
        rest = [it for b in books for it in pools[g][b]]; rng.shuffle(rest)
        chosen = [it for t in take for it in t]; chosen += rest[:max(0, QUOTA[g] - len(chosen))]
        for k, (locus, p, c, src) in enumerate(chosen):
            src = dict(src); src["locus"] = locus
            out.append({"id": "%s:%s:%04d" % ("lv" if split_name == "locked" else "dv", g, k), "genre": g, "text": " ".join(p), "code": c, "source": src, "by": "ml369"})
            stats["kept:" + g] += 1; stats["words:" + g] += len(p); stats["full:" + g] += c.count("2")
            stats["book:" + g + ":" + src["book"]] += 1
    return out, stats


def main():
    sizes = book_sizes()
    split = T.split_books(sizes)
    sp = ROOT / "tools/ml/corpus_split.json"
    if A.write: sp.write_text(json.dumps({"seed": T.SEED, "source": "huggingface.co/datasets/community-datasets/tashkeela (GPL-2.0)", "books": split}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    rs = json.loads(pathlib.Path(A.roles_split or (ROOT / "content/eval/roles_split.json")).read_text(encoding="utf-8"))
    roles = {k: [int(x) for x in rs["split"][k]] for k in ("train", "dev")}; roles["locked"] = [int(x) for x in rs["vowel_locked"]]   # (v371-R) the role half retired these 17 sūras on 2026-12-11; for the vowelling set they are locked as before
    print("split:", {k: sum(1 for v in split.values() if v["split"] == k) for k in ("train", "dev", "locked")})
    for k in ("locked", "dev"):
        print(" ", k, "books:", "; ".join("%s (%s, %d)" % (n, v["genre"], v["chars"]) for n, v in sorted(split.items()) if v["split"] == k))
        print(" ", k, "sūras:", roles[k])
    for name, fn in (("locked", "locked_vowel.jsonl"), ("dev", "devside_vowel.jsonl")):
        out, st = build(name, split, roles)
        print("==", name, "sentences", len(out), "words", sum(st[k] for k in st if k.startswith("words:")), "fully vowelled words", sum(st[k] for k in st if k.startswith("full:")))
        for g in QUOTA:
            if st["cand:" + g]:
                print("   %-8s candidates %6d · partly vowelled %6d · ours %4d · twice %4d · kept %4d (words %5d, whole-word gold %5d)" % (g, st["cand:" + g], st["partly:" + g], st["ours:" + g], st["twice:" + g], st["kept:" + g], st["words:" + g], st["full:" + g]))
        print("   by book:", "; ".join("%s %d" % (k[5:], v) for k, v in sorted(st.items()) if k.startswith("book:")))
        if A.write:
            p = ROOT / "content/eval" / fn
            if name == "locked" and p.exists(): print("   locked_vowel.jsonl exists — it is built ONCE and is not rewritten"); continue
            p.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in out), encoding="utf-8")
            print("   wrote", p)


main()
