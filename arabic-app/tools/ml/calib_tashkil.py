# -*- coding: utf-8 -*-
"""calib_tashkil.py — who decides a typed word's vowels, the engine or the trained prior, and how sure the answer is: a table measured
on DEV-side text only (never on the locked set).

  python3 tools/ml/calib_tashkil.py <rows.json> [<rows.json> …] [--weights 1,1,3] [--holdout <file name>] [--write] [--min 60] [--consensus 20]

Each rows file is `node tools/eval_locked_vowel.js --set devside|--file <set> --no-jumla --rows <file>` run with the page in observe
mode (QISSA_T369=observe: Tashkil369 changes nothing and hangs its reading beside the engine's on every word). For a word the page
names the RELATION of the two readings and a list of keys, most specific first:
     relation | the engine's source | its rule | margins of the frame and ending models | how the table reached the word, its frequency
and four candidate answers: E the engine's own · C the corpus's · EM the engine's frame with the model's ending · CE the corpus's
frame with the engine's ending. This script counts, per key, how often each candidate is the source's own vowelling, keeps the best
candidate of every key seen ≥ `--min` times (the engine on a tie: it stays the judge where it knows), and writes
     calib.full[key] = [candidate, right ‰]          calib.tiers = [certain ≥, likely ≥]
into content/models/tashkil369.json. The page takes the most specific key the table holds. «certain» is a key whose chosen
candidate was right ≥ 99.5 % of ≥ 300 times; the tiers' precision and coverage printed here are TWO-FOLD (table fitted on the even
sentences, measured on the odd ones, and the reverse) — the in-sample figure is not reported.
"""
import collections, json, math, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
args = sys.argv[1:]
def opt(name, default):
    if name in args:
        i = args.index(name); v = args[i + 1]; del args[i:i + 2]; return v
    return default
WRITE = "--write" in args
if WRITE: args.remove("--write")
MIN = int(opt("--min", "60")); WEIGHTS = [float(x) for x in opt("--weights", "").split(",") if x]
HOLD = [x for x in opt("--holdout", "").split(",") if x]
CERT = float(opt("--certain", "0.995")); CERT_N = int(opt("--certain-n", "300")); LIKELY = float(opt("--likely", "0.88"))
CONS = int(opt("--consensus", "0"))
MODEL = opt("--model", "")   # (v373-ML) the model file the table is written into (default content/models/tashkil369.json)
OPTS = ["E", "C", "EM", "CE"]


def load(files):
    data = []
    for k, f in enumerate(files):
        wt = WEIGHTS[k] if k < len(WEIGHTS) else 1.0
        for si, o in enumerate(json.load(open(f, encoding="utf-8"))):
            for w in o.get("w", []):
                if w.get("c", 0) < 2 or not w.get("cx") or not w["cx"].get("keys"): continue
                cx = w["cx"]; e = 1 if w["ok"] else 0
                r = [e, -1, -1, -1] if cx.get("rel") == "none" else [e, w.get("cok", -1), w.get("emok", -1), w.get("ceok", -1)]
                avail = [True] + [x >= 0 for x in r[1:]]
                right = [x if x >= 0 else e for x in r]
                data.append((k, si, cx["keys"], right, avail, wt, o.get("g", "")))
    return data


def load_end(files):
    """the endings-mode rows (o.pw): per word its keys and whether the engine's / the model's ending is the source's"""
    data = []
    for k, f in enumerate(files):
        wt = WEIGHTS[k] if k < len(WEIGHTS) else 1.0
        for si, o in enumerate(json.load(open(f, encoding="utf-8"))):
            for w in o.get("pw", []):
                data.append((k, si, w["keys"], [w["eok"], w["cok"], w["eok"], w["eok"]], [True, True, False, False], wt, ""))
    return data


def fit(rows):
    st = collections.defaultdict(lambda: [0.0, [0.0] * 4, [0.0] * 4])
    per = collections.defaultdict(lambda: [0.0, [0.0] * 4])   # (key, source file) → n, right per candidate: the consensus test
    for k, si, keys, right, avail, wt, g in rows:
        for lv, key in enumerate(keys):
            s = st[key]; s[0] += wt
            q = per[(key, k)]; q[0] += 1
            for j in range(4):
                if avail[j]: s[1][j] += wt * right[j]; s[2][j] += wt
                q[1][j] += right[j]
    srcs = sorted(set(r[0] for r in rows))
    table = {}
    for key, (n, r, av) in st.items():
        last = key.count("|") <= 1
        if n < (MIN if not last else 1): continue
        # a candidate must be available on every word of the key to be chosen for it (else it would silently fall back to E)
        best = 0
        for j in (1, 2, 3):
            if av[j] >= 0.98 * n and r[j] > r[best] + 0.004 * n:
                # CONSENSUS (--consensus N): the engine stays the judge unless the candidate is at least as good on EVERY source file
                # that holds ≥ N words of the key — a key the corpus wins on classical prose but loses on the app's own register stays E
                if CONS and any(per[(key, k)][0] >= CONS and per[(key, k)][1][j] < per[(key, k)][1][0] for k in srcs): continue
                best = j
        table[key] = [OPTS[best], r[best] / n, n]
    return table


def apply(table, rows):
    out = []
    for k, si, keys, right, avail, wt, g in rows:
        ch = ("E", 0.5, 0)
        for key in keys:
            if key in table: ch = table[key]; break
        j = OPTS.index(ch[0])
        if not avail[j]: j = 0
        tier = "certain" if (ch[1] >= CERT and ch[2] >= CERT_N) else "likely" if ch[1] >= LIKELY else "open"
        out.append((k, right[0], right[j], tier, wt, g, any(right[x] for x in range(4) if avail[x])))
    return out


def show(name, res, files):
    for k in sorted(set(r[0] for r in res)):
        R = [r for r in res if r[0] == k]; n = len(R)
        e = sum(r[1] for r in R); f = sum(r[2] for r in R); anyr = sum(1 for r in R if r[6])
        line = "  %-28s n %6d  engine %.2f %% → policy %.2f %%  (best of the four candidates %.2f %%)" % (pathlib.Path(files[k]).name[:28], n, 100 * e / n, 100 * f / n, 100 * anyr / n)
        for t in ("certain", "likely", "open"):
            T = [r for r in R if r[3] == t]
            if T: line += "  %s %.2f %% of %d (%.1f %%)" % (t, 100 * sum(r[2] for r in T) / len(T), len(T), 100 * len(T) / n)
        print(name, line)


def main():
    files = [a for a in args if not a.startswith("--")]
    rows = load(files)
    print("words with whole-word gold and a judged reading: %d (from %d files)" % (len(rows), len(files)))
    A = [r for r in rows if r[1] % 2 == 0]; B = [r for r in rows if r[1] % 2 == 1]
    res = apply(fit(A), B) + apply(fit(B), A)
    show("two-fold:", res, files)
    if HOLD:   # fitted on every other file, measured on this one — no sentence of it is seen by the table
        for hk, f in enumerate(files):
            if pathlib.Path(f).name in HOLD: show("held out:", apply(fit([r for r in rows if r[0] != hk]), [r for r in rows if r[0] == hk]), files)
    T = fit(rows)
    cnt = collections.Counter(v[0] for v in T.values())
    print("table: %d keys — chosen candidate by key: %s" % (len(T), dict(cnt)))
    by_rel = collections.defaultdict(lambda: [0, 0, 0])
    for r in apply(T, rows): pass
    erows = load_end(files); ET = {}
    if erows:
        EA = [r for r in erows if r[1] % 2 == 0]; EB = [r for r in erows if r[1] % 2 == 1]
        eres = apply(fit(EA), EB) + apply(fit(EB), EA)
        for k in sorted(set(r[0] for r in eres)):
            R = [r for r in eres if r[0] == k]
            print("endings mode, two-fold: %-24s n %6d  engine's ending %.2f %% → policy %.2f %%  (either right %.2f %%)" % (pathlib.Path(files[k]).name[:24], len(R), 100 * sum(r[1] for r in R) / len(R), 100 * sum(r[2] for r in R) / len(R), 100 * sum(1 for r in R if r[6]) / len(R)))
        ET = fit(erows); print("endings table: %d keys — %s" % (len(ET), dict(collections.Counter(v[0] for v in ET.values()))))
    if WRITE:
        p = pathlib.Path(MODEL) if MODEL else ROOT / "content/models/tashkil369.json"; m = json.loads(p.read_text(encoding="utf-8"))
        full = {}
        for key, (o, pr, n) in T.items():
            # too few sightings to be called certain — or short of the bar itself: (v374) 0.9949 was written as 995 by the rounding and became
            # «certain» (same|lexicon|jarr|1h|-f: 586 of 589 on the clean files, 98.4 % on the measuring sets); the bar is the stated one now
            pr2 = pr if (pr >= CERT and n >= CERT_N) else min(pr, CERT - 0.001)
            full[key] = [o, int(round(1000 * pr2))]
        m["calib"] = {"full": full, "endings": {key: [o, int(round(1000 * pr))] for key, (o, pr, n) in ET.items()}, "tiers": [CERT, LIKELY], "fitted_on": [pathlib.Path(f).name for f in files], "min": MIN, "consensus": CONS,
                      "twofold": {pathlib.Path(files[k]).name: {"n": len([r for r in res if r[0] == k]), "engine": sum(r[1] for r in res if r[0] == k), "policy": sum(r[2] for r in res if r[0] == k),
                                  "certain": [sum(r[2] for r in res if r[0] == k and r[3] == "certain"), sum(1 for r in res if r[0] == k and r[3] == "certain")]} for k in sorted(set(r[0] for r in res))}}
        p.write_text(json.dumps(m, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print("wrote calib into", p, "(%d keys)" % len(full))


main()
