# -*- coding: utf-8 -*-
"""iarab_sft.py — (v372-LLM) the supervised data of the iʿrāb-line model: (sentence + marked word [+ the engines' analysis] → the AUTHORED
iʿrāb line), split BY STORY, walled, with a report. A second, smaller task: (course rule id + its matn → the course's EN / TR explanation).

  python3 tools/llm/iarab_sft.py build --work WORK [--engine WORK/engine_shelf.jsonl] [--tokenizer DIR]
      → WORK/iarab_{train,dev,test}.jsonl · WORK/rules_{train,dev,test}.jsonl          (scratch: never committed)
      → tools/llm/iarab_split.json                                                    (the split: story groups per side, seed, counts, hashes)
      → research/llm/iarab-data-v372.txt                                              (sizes, token lengths, role shares, what each wall dropped)
  python3 tools/llm/iarab_sft.py bundle --work WORK --out qissa_iarab_bundle.zip      (what the owner uploads to the Colab notebook)

Inputs (prepared once): WORK/quran_bare.jsonl (`tools/ml/ft_data.py quran`, Tanzil — the sūra wall), WORK/engine_shelf.jsonl
(`node tools/llm/iarab_engine.js`, optional: the engines' analysis per word), WORK/claims_shelf.jsonl (written here through
`node tools/llm/iarab_read.js --read-sentences`: what the app's readers read in each authored line — the role / case / sign / governor shares).

THE SOURCE — main sources only: every authored sentence of content/samples (the shelf's packages; content/user-uploads is NOT read). Every
package is still `pending-scholarly-review`: each row carries `review` (from the manifest) so a later filter can keep the hoca-approved only.
The owner's sentences and the eval sets are never a source; the locked sets are never opened.

THE SPLIT — by STORY GROUP (a manifest's storyGroup; siblings travel together), seed «v372-LLM» (sha1 order): a group of ≥ 3,000 words (the
long matns and Qiṣaṣ) is TRAIN by rule; the others are drawn in that order into TEST until it holds ≥ 10 % of the shelf's words, then into
DEV until ≥ 6 %. A held-out story is never trained on.

THE WALLS — applied to whole sentences, before any row is made:
  1. the eval firewall of v371-M, reused as it stands (tools/ml/ft_data.py build_wall): a sentence is dropped from EVERY side when it shares
     six consecutive words (letters only, hamza seats folded) with an owner record (all 200 — by machine only, nothing printed), typed_sentences,
     devside_vowel, roles_dev or a verse of a DEV / RETIRED sūra (Tanzil), or holds a whole 4–5-word item of them, or has the same bare text;
     plus here: fawaid_typed and roles371_open (the open twin of the locked role set). The report gives counts and reasons only.
  2. the walls between the sides, by 5-grams: a DEV sentence that shares five consecutive words with a TEST sentence is dropped; a TRAIN
     sentence that shares five with a DEV or TEST sentence is dropped (a sentence of under five words: the same bare text). Proved again on
     the written files.
A row (task A): {id, task:"irab", story, package, split, review, level, words:[{full, punct?, qb?, qa?}], i, word, output, engine|null,
                 claim:{role, case, sign, gov}} — `claim` is what the app's readers read in the authored line (the evaluator's gold).
A row (task B): {id, task:"rule", source, unit, split, review, rule, example, lang, output}.
"""
import argparse, collections, glob, hashlib, importlib.util, json, os, pathlib, random, re, statistics, subprocess, sys, zipfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import iarab_prompt as P  # noqa: E402
sys.path.insert(0, str(ROOT)); from qissa_core.lahn491 import any_in as lahn491   # (v491-STA) a sentence that quotes a mistake on purpose teaches it: it stays out  # noqa: E402

SEED = "v372-LLM"
BIG = 3000
TEST_SHARE, DEV_SHARE = 0.10, 0.06
CAP_SAME_LINE = 40        # TRAIN only: one (word, line) pair is kept at most this often (seeded) — «حَرْفُ جَرٍّ …» on في would otherwise be thousands
_MARK = re.compile("[\u064B-\u065F\u0670\u0640\u06D6-\u06ED]")


def sha(s): return hashlib.sha1(s.encode("utf-8")).hexdigest()


def ft_data():
    spec = importlib.util.spec_from_file_location("ft_data", str(ROOT / "tools/ml/ft_data.py")); m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m); return m


def fold(w):
    w = _MARK.sub("", str(w or "")).replace("ٱ", "ا")
    w = re.sub("[^\u0621-\u064A]", "", w)
    return re.sub("[أإآ]", "ا", w).replace("ى", "ي")


def grams5(words):
    f = [x for x in (fold(w) for w in words) if x]
    return {" ".join(f[i:i + 5]) for i in range(len(f) - 4)}, " ".join(f)


# ── the shelf ─────────────────────────────────────────────────────────────────────────────────────────────────────────────────
def shelf():
    for pdir in sorted(p for p in (ROOT / "content/samples").iterdir() if p.is_dir()):
        man = json.loads((pdir / "manifest.json").read_text(encoding="utf-8"))
        att = man.get("attribution") if isinstance(man.get("attribution"), dict) else {}
        review = att.get("reviewStatus") or man.get("review") or "unknown"
        group = man.get("storyGroup") or man["id"]
        for cf in sorted((pdir / "chapters").glob("*.json"), key=lambda x: (len(x.stem), x.stem)):
            ch = json.loads(cf.read_text(encoding="utf-8"))
            for sen in ch.get("sentences", []):
                if lahn491(sen): continue
                toks = sen.get("tokens", [])
                words = []
                for t in toks:
                    w = {"full": (t.get("surface") or {}).get("full", "")}
                    if t.get("punctAfter"): w["punct"] = t["punctAfter"]
                    if t.get("quoteBefore"): w["qb"] = 1
                    if t.get("quoteAfter"): w["qa"] = 1
                    words.append(w)
                yield {"id": "%s:%s:%s" % (man["id"], cf.stem, sen.get("id")), "package": man["id"], "story": group, "review": review,
                       "level": man.get("level"), "words": words, "lines": [((t.get("irab") or {}).get("ar") or "") for t in toks],
                       "tl": {k: [((t.get("irab") or {}).get(k) or "") for t in toks] for k in ("tr", "en")}}   # (v376-LLM) the shelf's own EN / TR line of each word


def claims(sents, work):
    """the app's readers on every authored line (node tools/llm/iarab_read.js --read-sentences), cached by the lines' hash"""
    key = sha(json.dumps([s["lines"] for s in sents], ensure_ascii=False) + (HERE / "line_readers.js").read_text(encoding="utf-8"))[:16]
    out = pathlib.Path(work) / ("claims_shelf_%s.jsonl" % key)
    if not out.exists():
        inp = pathlib.Path(work) / "claims_in.jsonl"
        inp.write_text("".join(json.dumps({"id": s["id"], "sentence": [{"full": w["full"], "ar": a} for w, a in zip(s["words"], s["lines"])]},
                                          ensure_ascii=False) + "\n" for s in sents), encoding="utf-8")
        r = subprocess.run(["node", str(HERE / "iarab_read.js"), "--read-sentences", str(inp), "--out", str(out)])
        if r.returncode: sys.exit("!! iarab_read.js --read-sentences failed")
    return {d["id"]: d["claims"] for d in (json.loads(l) for l in out.read_text(encoding="utf-8").splitlines() if l.strip())}


def engine_rows(path):
    if not path or not os.path.exists(path): return {}
    E = {}
    for l in open(path, encoding="utf-8"):
        if l.strip():
            d = json.loads(l)
            if "w" in d: E[d["id"]] = d["w"]
    return E


# ── the split ─────────────────────────────────────────────────────────────────────────────────────────────────────────────────
def split_groups(sents):
    n = collections.Counter(); [n.update({s["story"]: len(s["words"])}) for s in sents]
    total = sum(n.values()); side = {}
    for g, k in n.items():
        if k >= BIG: side[g] = "train"
    order = sorted((g for g in n if g not in side), key=lambda g: sha(SEED + "|" + g))
    t = d = 0
    for g in order:
        if t < TEST_SHARE * total: side[g] = "test"; t += n[g]
        elif d < DEV_SHARE * total: side[g] = "dev"; d += n[g]
        else: side[g] = "train"
    return side, n, total


# ── task B: the course explanations ───────────────────────────────────────────────────────────────────────────────────────────
def rule_rows():
    R = []
    alf = json.loads((ROOT / "content/rules/alfiyya_course.json").read_text(encoding="utf-8"))
    alt = json.loads((ROOT / "content/rules/alfiyya_course_text.json").read_text(encoding="utf-8"))
    V = alf["verses"]
    for uid, u in alt["units"].items():
        for x in u.get("x", []):
            a, b = x["v"]; ex = " / ".join(V[str(v)]["ar"] for v in range(a, b + 1) if str(v) in V)
            for lang in ("en", "tr"):
                if x.get(lang): R.append({"source": "alfiyya", "unit": uid, "rule": "alfiyya:%s:v%d-%d" % (uid, a, b), "example": ex, "lang": lang,
                                          "output": x[lang], "review": alt.get("review", "pending-scholarly-review")})
    izm = {it["id"]: it for it in json.loads((ROOT / "content/rules/izhar_map.json").read_text(encoding="utf-8"))["items"]}
    izt = json.loads((ROOT / "content/rules/izhar_course_text.json").read_text(encoding="utf-8"))
    for uid, u in izt["units"].items():
        it = izm.get(uid) or {}; ex = ((it.get("pkg") or {}).get("ar")) or ((it.get("matn") or {}).get("text")) or (it.get("item") or "")
        for lang in ("en", "tr"):
            if u.get(lang): R.append({"source": "izhar", "unit": uid, "rule": "izhar:%s %s" % (uid, it.get("item", "")), "example": ex, "lang": lang,
                                      "output": u[lang], "review": izt.get("review", "pending-scholarly-review")})
    hc = json.loads((ROOT / "content/rules/huruf_course.json").read_text(encoding="utf-8"))
    ht = json.loads((ROOT / "content/rules/huruf_course_text.json").read_text(encoding="utf-8"))
    HU = {u["m"]: u for u in hc["units"]}; S = hc.get("sentences") or {}
    for mid, u in ht.items():
        if not (isinstance(u, dict) and mid.startswith("M")): continue
        h = HU.get(mid) or {}; ex = ""
        for se in h.get("senses", []):
            for e in se.get("ex", []) or []:
                k = e if isinstance(e, str) else (e.get("id") if isinstance(e, dict) else None)
                if k and k in S: ex = S[k]["ar"]; break
            if ex: break
        if not ex: ex = (h.get("form") or "") + " — " + (h.get("head") or "")
        for lang in ("en", "tr"):
            if u.get(lang): R.append({"source": "huruf", "unit": mid, "rule": "huruf:%s %s" % (mid, h.get("form", "")), "example": ex, "lang": lang,
                                      "output": u[lang], "review": ht.get("review", "pending-scholarly-review")})
    units = sorted({(r["source"], r["unit"]) for r in R}, key=lambda k: sha(SEED + "|rule|" + k[0] + "|" + k[1]))
    side = {}
    for j, k in enumerate(units):
        q = j % 10; side[k] = "test" if q == 0 else "dev" if q == 1 else "train"
    for r in R: r["split"] = side[(r["source"], r["unit"])]; r["task"] = "rule"; r["id"] = "%s:%s:%s:%s" % (r["source"], r["unit"], r["rule"].split(":")[-1].split(" ")[0], r["lang"])
    return R


# ── build ─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
def cmd_build(A):
    work = pathlib.Path(A.work); work.mkdir(parents=True, exist_ok=True); rep = []; say = lambda *x: (rep.append(" ".join(str(y) for y in x)), print(*x))
    sents = list(shelf()); C = claims(sents, work); E = engine_rows(A.engine)
    side, gn, total = split_groups(sents)
    say("v372-LLM — the iʿrāb-line model's data (tools/llm/iarab_sft.py build), seed «%s»" % SEED, "")
    say("THE SHELF: %d packages, %d story groups, %d sentences, %d words (content/samples; content/user-uploads not read)"
        % (len({s["package"] for s in sents}), len(gn), len(sents), total))
    say("  review status of the packages:", dict(collections.Counter(s["review"] for s in {x["package"]: x for x in sents}.values())))
    # 1 · the eval firewall
    FD = ft_data(); W, wn = FD.build_wall(str(work))
    for f in ("fawaid_typed", "roles371_open"):
        for r in FD.read_jsonl(ROOT / "content/eval" / (f + ".jsonl")): W.add((r.get("text") or "").split(), "DEV (%s)" % f, r.get("id")); wn["%s records" % f] += 1
    say("", "WALL 1 — the eval firewall (ft_data.build_wall of v371-M + fawaid_typed + roles371_open):")
    for k, v in wn.items(): say("  %-70s %6d" % (k, v))
    drop1 = collections.Counter(); keep = []
    for s in sents:
        h = W.hit([w["full"] for w in s["words"]])
        if h: drop1[(side[s["story"]], h)] += 1; continue
        keep.append(s)
    for (sd, why), v in sorted(drop1.items()): say("  dropped %-6s %-52s %5d" % (sd, why, v))
    # 2 · the walls between the sides
    G = {"test": [set(), set()], "dev": [set(), set()]}
    for s in keep:
        sd = side[s["story"]]
        if sd in G: g, whole = grams5([w["full"] for w in s["words"]]); G[sd][0].update(g); G[sd][1].add(whole)
    drop2 = collections.Counter(); final = []
    for s in keep:
        sd = side[s["story"]]; g, whole = grams5([w["full"] for w in s["words"]])
        against = ["test"] if sd == "dev" else ["dev", "test"] if sd == "train" else []
        hit = next((o for o in against if (g & G[o][0]) or (len(whole.split()) < 5 and whole in G[o][1])), None)
        if hit: drop2[(sd, hit)] += 1; continue
        final.append(s)
    say("", "WALL 2 — five consecutive words shared between the sides (whole text for a sentence under five words):")
    for (sd, o), v in sorted(drop2.items()): say("  dropped from %-5s (shares with %s) %6d sentences" % (sd, o, v))
    # rows
    rows = collections.defaultdict(list); align = collections.Counter()
    for s in final:
        sd = side[s["story"]]; cl = C.get(s["id"]) or []; ew = E.get(s["id"])
        ok = ew is not None and len(ew) == len(s["words"]) and all(fold(a.get("w")) == fold(b["full"]) for a, b in zip(ew, s["words"]))
        align["sentences with the engines' analysis aligned" if ok else "sentences without an aligned analysis"] += 1
        for i, (w, line) in enumerate(zip(s["words"], s["lines"])):
            if not line.strip(): continue
            e = None
            if ok: e = {k: ew[i].get(k) for k in P.ENGINE_KEYS if ew[i].get(k) not in (None, "")}
            c = cl[i] if i < len(cl) and cl[i] else {}
            rows[sd].append({"id": "%s#%d" % (s["id"], i), "task": "irab", "story": s["story"], "package": s["package"], "split": sd, "review": s["review"],
                             "level": s["level"], "words": s["words"], "i": i, "word": w["full"], "output": line.strip(), "engine": e,
                             "claim": {"role": c.get("role", ""), "case": c.get("case", ""), "sign": c.get("sign"), "gov": c.get("gov")}})
    # TRAIN: a (word, line) pair repeated more than CAP_SAME_LINE times is thinned, seeded
    before = len(rows["train"]); seen = collections.Counter(); thin = []
    for r in sorted(rows["train"], key=lambda r: sha(SEED + "|cap|" + r["id"])):
        k = (fold(r["word"]), r["output"]); seen[k] += 1
        if seen[k] <= CAP_SAME_LINE: thin.append(r)
    rows["train"] = sorted(thin, key=lambda r: r["id"])
    say("", "ROWS (one per word with an authored line):", "  sentences aligned with the engines' analysis:", dict(align))
    say("  TRAIN thinned: a (word, line) pair kept at most %d times — %d → %d rows" % (CAP_SAME_LINE, before, len(rows["train"])))
    # proof on the written sides: no 5-gram crosses
    gs = {sd: set().union(*[grams5([w["full"] for w in r["words"]])[0] for r in {x["id"].split("#")[0]: x for x in rows[sd]}.values()]) for sd in ("train", "dev", "test")}
    stories = {sd: {r["story"] for r in rows[sd]} for sd in rows}
    say("", "PROOF on the rows written: 5-grams train∩test %d · train∩dev %d · dev∩test %d; story groups shared between sides: %d"
        % (len(gs["train"] & gs["test"]), len(gs["train"] & gs["dev"]), len(gs["dev"] & gs["test"]),
           len((stories["train"] & stories["test"]) | (stories["train"] & stories["dev"]) | (stories["dev"] & stories["test"]))))
    # task B
    RB = rule_rows(); rb = collections.defaultdict(list); [rb[r["split"]].append(r) for r in RB]
    # write
    hashes = {}
    for sd in ("train", "dev", "test"):
        for name, data in (("iarab", rows[sd]), ("rules", rb[sd])):
            f = work / ("%s_%s.jsonl" % (name, sd)); txt = "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in data)
            f.write_text(txt, encoding="utf-8"); hashes[f.name] = {"rows": len(data), "sha1": sha(txt)}
    # report: sizes, roles, lengths
    say("", "SIZES (task A — iʿrāb lines):")
    for sd in ("train", "dev", "test"):
        R = rows[sd]; say("  %-5s %6d rows · %4d sentences · %3d story groups · with engine analysis %5.1f %%" % (sd, len(R), len({r["id"].split("#")[0] for r in R}),
                         len({r["story"] for r in R}), 100.0 * sum(1 for r in R if r["engine"]) / max(1, len(R))))
    say("  TEST story groups:", ", ".join(sorted(stories["test"])))
    say("  DEV story groups:", ", ".join(sorted(stories["dev"])))
    say("", "THE ROLE each authored line names (Yaqin369.read — the app's reader; share of rows):")
    allr = sorted({r["claim"]["role"] or "(none)" for sd in rows for r in rows[sd]}, key=lambda k: -sum(1 for r in rows["train"] if (r["claim"]["role"] or "(none)") == k))
    say("  %-12s %8s %8s %8s" % ("role", "train", "dev", "test"))
    for k in allr:
        say("  %-12s %7.2f%% %7.2f%% %7.2f%%" % ((k,) + tuple(100.0 * sum(1 for r in rows[sd] if (r["claim"]["role"] or "(none)") == k) / max(1, len(rows[sd])) for sd in ("train", "dev", "test"))))
    say("", "WHAT THE READERS READ in the authored lines (share of rows, all sides): case %.1f %% · sign statement %.1f %% · governor %.1f %%"
        % tuple(100.0 * sum(1 for sd in rows for r in rows[sd] if f(r)) / max(1, sum(len(rows[sd]) for sd in rows)) for f in
                (lambda r: r["claim"]["case"], lambda r: r["claim"]["sign"], lambda r: r["claim"]["gov"])))
    say("", "SIZES (task B — the course explanations): " + " · ".join("%s %d" % (sd, len(rb[sd])) for sd in ("train", "dev", "test"))
        + " — by source: " + str(dict(collections.Counter(r["source"] for r in RB))))
    if A.tokenizer:
        from tokenizers import Tokenizer
        tok = Tokenizer.from_file(os.path.join(A.tokenizer, "tokenizer.json"))
        def L(t): return len(tok.encode(t).ids)
        say("", "TOKEN LENGTHS (tokenizer %s; prompt = system + user text, no chat-template tokens; output = the line):" % os.path.basename(A.tokenizer.rstrip("/")))
        for name, data, fe in (("A plain", rows["train"], False), ("A + engine", rows["train"], True), ("A dev", rows["dev"], False), ("B rules", rb["train"], False)):
            rs = data[:: max(1, len(data) // 4000)]
            pl = [L(" ".join(m["content"] for m in P.messages(r, fe))) for r in rs]; ol = [L(r["output"]) for r in rs]
            q = lambda v, p: sorted(v)[int(p * (len(v) - 1))]
            say("  %-10s (%d sampled) prompt median %d · p95 %d · max %d | output median %d · p95 %d · max %d | ≈ %.1f M tokens a pass"
                % (name, len(rs), q(pl, .5), q(pl, .95), max(pl), q(ol, .5), q(ol, .95), max(ol), (statistics.mean(pl) + statistics.mean(ol)) * len(data) / 1e6))
    man = {"_": "v372-LLM — the split of the iʿrāb-line model (tools/llm/iarab_sft.py build). By story group, seed %s; groups of ≥ %d words are TRAIN by rule; TEST ≥ %d %%, DEV ≥ %d %% of the shelf's words; walls: the v371-M eval firewall, then 5-grams between the sides. Main sources only (content/samples)." % (SEED, BIG, TEST_SHARE * 100, DEV_SHARE * 100),
           "seed": SEED, "groups": {sd: sorted(g for g, v in side.items() if v == sd) for sd in ("train", "dev", "test")},
           "group_words": dict(sorted(gn.items())), "files": hashes, "dropped_wall1": {"%s · %s" % k: v for k, v in drop1.items()},
           "dropped_wall2": {"%s ← %s" % k: v for k, v in drop2.items()}, "cap_same_line": CAP_SAME_LINE,
           "rule_units": {sd: sorted({"%s:%s" % (r["source"], r["unit"]) for r in rb[sd]}) for sd in ("train", "dev", "test")}}
    (HERE / "iarab_split.json").write_text(json.dumps(man, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    out = ROOT / "research/llm/iarab-data-v372.txt"; out.parent.mkdir(parents=True, exist_ok=True); out.write_text("\n".join(rep) + "\n", encoding="utf-8")
    print("→", out, "·", HERE / "iarab_split.json")


def cmd_bundle(A):
    """the zip for the Colab notebook: the scripts, TRAIN and DEV of both tasks, TEST of both tasks WITHOUT their outputs (the inputs only)"""
    work = pathlib.Path(A.work)
    with zipfile.ZipFile(A.out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in ("iarab_prompt.py", "iarab_train.py", "iarab_eval.py", "line_readers.js", "iarab_read.js"): z.write(HERE / f, "qissa_llm/" + f)
        for name in ("iarab", "rules"):
            for sd in ("train", "dev"): z.write(work / ("%s_%s.jsonl" % (name, sd)), "qissa_llm/data/%s_%s.jsonl" % (name, sd))
            rows = [json.loads(l) for l in (work / ("%s_test.jsonl" % name)).read_text(encoding="utf-8").splitlines() if l.strip()]
            for r in rows: r.pop("output", None); r.pop("claim", None)
            z.writestr("qissa_llm/data/%s_test_inputs.jsonl" % name, "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    print("bundle →", A.out, "%.1f MB" % (os.path.getsize(A.out) / 1e6))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build"); b.add_argument("--work", required=True); b.add_argument("--engine"); b.add_argument("--tokenizer")
    z = sub.add_parser("bundle"); z.add_argument("--work", required=True); z.add_argument("--out", required=True)
    A = ap.parse_args(); {"build": cmd_build, "bundle": cmd_bundle}[A.cmd](A)
