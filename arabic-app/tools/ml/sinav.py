# -*- coding: utf-8 -*-
"""(v374-ML) THE SENTENCE EXAM: the owner's new, unused sentences (a csv: id, alan, harekeli, harekesiz, …), read once a release candidate.
They were written by an AI assistant, checked and confirmed by the owner on 2026-12-23.
This file prints TOTALS ONLY: no word, no id; an error is its type and line. The page tool's outputs hold words, so they stay in --out.

  python3 sinav.py models --csv X.csv --readers NAME=RUN@WORK,… --base BASE --root ROOT [--alternates A.json] [--force-rerun]
        the models ALONE (the notebook final_test.ipynb and our side): bars chosen before the csv is opened, one read, then totals
  python3 sinav.py all --csv X.csv --alternates A.json --pages NAME=PAGE[:off],… --readers … --base BASE --root ROOT --log RUNS.log --go
        our side: every page and every model in ONE pass; refused when the log holds a START or DONE of this csv's sha256
  python3 sinav.py check --rows ROWS.json …     the comparison below against the page tool's own stored verdicts (never on the exam)

COMPARISON = tools/eval_locked_vowel.js (norm, ending, liaison, lightEnd), ported: `check` proves it word by word. An alternate (A.json:
{id: {word: [second forms]}}; «word» = the vowelled or bare word, or its place, --alt-base 0|1) counts as the gold does. CERTAIN: a page's
own tier; a model's word whose smallest letter probability reaches its bar (ft_final_test.thresholds: 99.5 % on its selection rows).
TWO TABLES: STRICT (the owner's vowels only) is the headline; the one with his accepted second readings belongs to the error analysis. Nothing is
decided from the choice between them.
INTERVALS: sentence bootstrap, 10,000 draws, seed 374; the difference to the first page is paired. With ~519 words an interval is about
+-4 points: no conclusion is drawn from less than that.
"""
import argparse, collections, csv, hashlib, json, os, pathlib, random, re, subprocess, sys, time, unicodedata

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
PUNCT = "[«»،.:!؟؛\"()\\[\\]{}]"
nfc = lambda s: unicodedata.normalize("NFC", str(s or ""))
KNOWN = {"fiqh": "fiqh", "fıkıh": "fiqh", "fikih": "fiqh", "fıkıh metni": "fiqh", "günlük": "everyday", "gunluk": "everyday", "everyday": "everyday"}


def norm(w):
    s = re.sub("[ۖ-ۭٓ]", "", re.sub(PUNCT, "", nfc(w).replace("ـ", "")))
    s = re.sub("إ(?![ً-ِ])", "إِ", s)
    s = s.replace("اً", "ًا").replace("ىً", "ًى")
    s = re.sub("([ء-ي])اَ", "\\1َا", s); s = re.sub("([ء-ي])[ىي]ِ(?![ء-ي])", "\\1ِي", s); s = re.sub("([ء-ي])وُ(?![ء-يً-ّ])", "\\1ُو", s)
    s = re.sub("([ء-ي])ا", lambda m: m.group(0) if (m.group(1) == "و" and m.start() + 2 == len(m.string)) or m.group(1) == "ا" else m.group(1) + "َا", s)
    s = re.sub("([ً-ْ])ا[َُِ]", "\\1ا", s); s = re.sub("^ا[َُِ](?=[ء-ي](?:[ً-ِ]?ّ|ْ|(?![ً-ْ])))", "ا", s)
    s = re.sub("[أإآ]", "ا", s.replace("ٱ", "ا")).replace("ْ", "")
    s = s.replace("ىٰ", "ى"); s = re.sub("َ?ٰ", "َ", s).replace("ََ", "َ").replace("ى", "ي")
    return nfc(re.sub("^([ء-ي])([ً-ِ]?)ّ", "\\1\\2", s))


def ending(w):
    n = norm(w); m = re.search("(ً)(ّ?)([اي]?)$", n) or re.search("([ٌ-ِ])(ّ?)$", n)
    return m.group(1) if m else ""


raw = lambda w: re.sub("[«»،.:!؟؛\"()\\[\\]{}ـ]", "", nfc(w))
no_end = lambda w: bool(re.search("(?:ْ|[ء-ي])$", raw(w)))
light_end = lambda g: bool(re.search("[ء-هي]ا$", raw(g)))
bare = lambda t: re.sub("[ً-ْٰـ]", "", nfc(t))
words = lambda t: re.sub("[«»،.:!؟؛]", " ", nfc(t)).split()


def liaison(g, o, nx):
    if not re.match("[اٱ]", raw(nx)): return False
    G, O = raw(g), raw(o); v = O if no_end(G) and not no_end(O) else G if no_end(O) and not no_end(G) else ""
    m = re.search("([َُِ])$", v)
    if not m: return False
    bl = re.sub("[ً-ْٰ]", "", v)
    if m.group(1) == "َ" and not re.match("^[وف]?من$", bl): return False
    if m.group(1) == "ُ" and not re.search("(?:هم|كم|تم)$", bl): return False
    return re.sub("[َُِ]$", "", norm(G)) == re.sub("[َُِ]$", "", norm(O))


def judge(g, o, nx=None):
    """→ (whole word right, ending right or None where the gold writes none)"""
    lia = norm(g) != norm(o) and nx is not None and liaison(g, o, nx); eg = ending(g)
    return norm(g) == norm(o) or lia, (lia or ending(o) == eg) if eg else None


def letters(g, o):
    """→ (letters right, letters) of the gold word, in the comparison's own spelling (norm): a letter is right when its marks are the gold's; another skeleton = none right"""
    split = lambda w: [x for x in re.findall("[^\u064b-\u0652\u0670][\u064b-\u0652\u0670]*", norm(w))]; G, O = split(g), split(o)
    return (sum(sorted(a) == sorted(b) for a, b in zip(G, O)) if [a[0] for a in G] == [b[0] for b in O] else 0), len(G)


NAMES = {"َ": "a", "ُ": "u", "ِ": "i", "ً": "an", "ٌ": "un", "ٍ": "in", "": "none"}


def kind(g, o, nx=None):
    """the KIND of a wrong word, one each: no answer · other letters · ending only (gold→answer) · inside only (a shadda / vowels) · both"""
    if not o or not re.search("[ً-ْٰ]", o): return "no answer or no vowels"
    G, O = norm(g), norm(o)
    if bare(G) != bare(O): return "other letters"
    stem = lambda w: re.sub("[ً-ِ](?=ّ?[اي]?$)", "", w); e = ending(g) != ending(o); i = stem(G) != stem(O)
    if e and not i: return "ending only: %s for %s" % (NAMES.get(ending(o), "?"), NAMES.get(ending(g), "?"))
    if i and re.sub("ّ", "", stem(G)) == re.sub("ّ", "", stem(O)): what = "a shadda"
    else: what = "vowels"
    return ("inside and ending: " if e else "inside only: ") + what


def load(path, alt, base):
    with open(path, encoding="utf-8-sig", newline="") as f: R = [{"id": r["id"], "g": r["alan"], "w": words(r["harekeli"])} for r in csv.DictReader(f)]
    A = json.loads(pathlib.Path(alt).read_text(encoding="utf-8")) if alt else {}; ids = {str(r["id"]) for r in R}; lost = sum(len(v) for k, v in A.items() if k not in ids and not k.startswith("_")); n = 0
    names = {}; num = [(r["w"], int(k), [v] if isinstance(v, str) else list(v)) for r in R for k, v in (A.get(str(r["id"])) or {}).items() if re.fullmatch("[0-9]+", k)]
    if num and base < 0:   # places counted from 0 or from 1? the count under which the second forms have the word's own letters
        fit = [sum(0 <= k - b < len(W) and any(bare(x) == bare(W[k - b]) for x in v) for W, k, v in num) / len(num) for b in (0, 1)]; base = int(fit[1] > fit[0])
        if fit[base] < .8 or fit[1 - base] >= .5: raise SystemExit("REFUSED: the alternates' places fit neither count (%.2f, %.2f); nothing was scored" % tuple(fit))
    if all(re.search("-[FG][0-9]+$", str(r["id"])) for r in R):
        for r in R: r["g"] = "half " + re.search("-([FG])[0-9]+$", str(r["id"])).group(1)
    for r in R:
        r["alt"] = [[] for _ in r["w"]]; r["g"] = names.setdefault(r["g"], r["g"] if str(r["g"]).startswith("half ") else KNOWN.get(str(r["g"]).strip().lower(), "group %d" % (len(names) + 1)))
        for k, forms in (A.get(str(r["id"])) or {}).items():
            at = [int(k) - base] if re.fullmatch("[0-9]+", k) else ([i for i, x in enumerate(r["w"]) if norm(x) == norm(k)] or [i for i, x in enumerate(r["w"]) if bare(x) == bare(k)])
            if not at or not 0 <= at[0] < len(r["w"]): lost += 1; continue
            for i in at: r["alt"][i] += [forms] if isinstance(forms, str) else list(forms)
            n += 1
    if lost: raise SystemExit("REFUSED: %d alternates have no word in the file (check --alt-base); nothing was scored" % lost)
    print("exam: %d sentences, %d words, %d words with a second accepted form" % (len(R), sum(len(r["w"]) for r in R), n)); return R


def tables(R, systems):
    """the two tables, strict first → {"strict": …, "with_second_readings": …, "missing": …}"""
    print("\n===== STRICT: the owner's vowels only (the headline) ====="); a = table(R, systems, False)
    print("\n===== WITH ACCEPTED SECOND READINGS (for the error analysis only) ====="); b = table(R, systems, True)
    return {"strict": a["totals"], "with_second_readings": b["totals"], "missing": a["missing"]}


def table(R, systems, second):
    """second = count the accepted second readings too
    systems = {name: {id: [(form, certain?)]}} → per sentence counts → totals with intervals; the first system is the paired reference"""
    cell = {}; missing = {}
    for name, out in systems.items():
        for r in R:
            c = collections.Counter(); o = out.get(str(r["id"])); W = r["w"]
            if o is None or len(o) != len(W): missing[name] = missing.get(name, 0) + 1; o = [("", False)] * len(W)
            for i, (form, sure) in enumerate(o):
                if light_end(W[i]): continue
                nx = W[i + 1] if i + 1 < len(W) else None; ok, e = judge(W[i], form, nx); lr, ln = letters(W[i], form)
                for a in (r["alt"][i] if second else ()):
                    ok2, e2 = judge(a, form, nx)
                    if ok2: ok = True; e = e if e is None else True
                    lr = max(lr, letters(a, form)[0]) if letters(a, form)[1] == ln else lr
                if ok: lr = ln
                else: c["k|" + kind(W[i], form, nx)] += 1
                c["n"] += 1; c["l"] += lr; c["ln"] += ln; c["ok"] += ok; c["c"] += bool(sure); c["cw"] += bool(sure) and not ok
                if e is not None: c["en"] += 1; c["e"] += e
            cell[name, str(r["id"])] = c
    res = {}; first = next(iter(systems))
    for g in ["all"] + sorted({r["g"] for r in R}):
        I = [str(r["id"]) for r in R if g in ("all", r["g"])]; rnd = random.Random(374); draws = [rnd.choices(range(len(I)), k=len(I)) for _ in range(10000)]
        def ci(name, a, b, ref=None):
            v = [(cell[name, i][a] - (cell[ref, i][a] if ref else 0), cell[name, i][b]) for i in I]; d = []
            for q in draws: y = sum(v[j][1] for j in q); d.append(100.0 * sum(v[j][0] for j in q) / y if y else 0.0)
            d.sort(); return [round(d[250], 2), round(d[9749], 2)]
        for name in systems:
            s = sum((cell[name, i] for i in I), collections.Counter()); p = lambda a, b: round(100.0 * s[a] / s[b], 2) if s[b] else None
            res.setdefault(g, {})[name] = {"sentences": len(I), "words": s["n"], "word": p("ok", "n"), "word_ci": ci(name, "ok", "n"), "ending": p("e", "en"), "ending_ci": ci(name, "e", "en"), "endings": s["en"], "right": {"word": [s["ok"], s["n"]], "ending": [s["e"], s["en"]], "letter": [s["l"], s["ln"]]}, "kinds": {k[2:]: v for k, v in sorted(s.items(), key=lambda t: -t[1]) if k.startswith("k|")},
                                           "certain": s["c"], "certain_wrong": s["cw"], "word_minus_first_ci": None if name == first else ci(name, "ok", "n", first)}
    for g, d in res.items():
        print("\n%s: %d sentences, %d words" % (g, d[first]["sentences"], d[first]["words"])); print("  %-12s %-24s %-24s %-14s %s" % ("", "whole word", "ending", "certain wrong", "word, difference to %s" % first))
        for name, x in d.items(): print("  %-12s %6.2f [%5.2f, %5.2f]    %6.2f [%5.2f, %5.2f]    %3d / %-6d  %s" % (name, x["word"], *x["word_ci"], x["ending"] or 0, *x["ending_ci"], x["certain_wrong"], x["certain"],
            "" if name == first else "%+.2f [%+.2f, %+.2f]" % (x["word"] - d[first]["word"], *x["word_minus_first_ci"])))
        for name, x in d.items(): print("  %-12s %s" % (name, " · ".join("%s %d / %d (%.2f)" % (h, a, b, 100.0 * a / max(1, b)) for h, (a, b) in x["right"].items())))
        for name, x in d.items(): print("  %-12s wrong words by kind: %s" % (name, ", ".join("%s %d" % t for t in x["kinds"].items()) or "none"))
    if missing: print("  sentences with no aligned answer (counted wrong): %s" % missing)
    print("\nAn interval here is about +-4 points: a smaller difference is no finding."); return {"totals": res, "missing": missing}


def model_forms(R, readers, work, base, out, q):
    """the models alone: bars first (from their selection rows), then the predictions → {name: {id: [(form, certain)]}}"""
    import ft_final_test as FT, ft_calib as K
    marks = {"-": "", "a": "َ", "u": "ُ", "i": "ِ", "o": "ْ", "an": "ً", "un": "ٌ", "in": "ٍ", "e": "ٰ", "ae": "َٰ"}
    def mark(c): return "ّ" + marks[{"": "-"}.get(c[1:], c[1:])] if c[0] == "S" else marks[c]
    rows = pathlib.Path(out) / "exam_rows.jsonl"; rows.write_text("".join(json.dumps({"id": str(r["id"]), "source": "owner-test", "split": "test", "words": [bare(w) for w in r["w"]]}, ensure_ascii=False) + "\n" for r in R), encoding="utf-8"); res = {}
    for name, run in readers.items():
        p = pathlib.Path(out) / ("pred_%s.jsonl" % name)
        run_quiet([sys.executable, str(HERE / "ft_train.py"), "predict", "--work", work or ".", "--base", base, "--run", run, "--rows", str(rows), "--out", str(p), "--final-test"], p.with_suffix(".log")); T = K.load_T(run); d = {}
        for x in FT.read_jsonl(p):
            x = K.calibrate_row(x, T); W = next(r["w"] for r in R if str(r["id"]) == x["id"]); o = []
            for w, pr in zip(W, x["diac"]):
                form = ""; lo = 1.0
                for j, ch in enumerate(bare(w)):
                    if not pr or j >= len(pr) or not pr[j]: lo = 0.0; form += ch; continue
                    kp = FT.key_probs(pr[j]); k = FT.argmax(kp); lo = min(lo, kp[k]); form += ch + mark(FT.LAB["diac"][k])
                o.append((nfc(form), q[name] is not None and lo >= q[name]))
            d[x["id"]] = o
        res[name] = d
    rows.unlink(); return res


def run_quiet(cmd, log, env=None):
    with open(log, "w") as f: p = subprocess.run(cmd, stdout=f, stderr=subprocess.STDOUT, env=env)
    if p.returncode: raise SystemExit("a step stopped (code %d); its log stays in the exam's own folder" % p.returncode)


def readers_of(s, work):
    """NAME=RUN[@WORK] → runs, and each model's certain bar for a whole word, chosen on WORK/dev.jsonl before the exam is opened"""
    import ft_final_test as FT, ft_calib as K
    runs = {}; q = {}
    for x in (s or "").split(","):
        if not x: continue
        k, v = x.split("=", 1); runs[k], _, w = v.partition("@"); q[k] = FT.thresholds(FT.read_jsonl(pathlib.Path(w or work) / "dev.jsonl"), FT.read_jsonl(pathlib.Path(runs[k]) / "pred_dev.jsonl"), K.load_T(runs[k]))["word"]["threshold"]
    return runs, q
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def cmd_models(A):
    root = pathlib.Path(A.root); root.mkdir(parents=True, exist_ok=True); done = root / "final_test_DONE"; stamp = lambda: time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    if done.exists() and not A.force_rerun: raise SystemExit("REFUSED / REDDEDİLDİ: the exam was already read (final_test_DONE). A second read is not a test.")
    runs, q = readers_of(A.readers, A.work); fz = {"readers": {k: {"model.pt": sha(pathlib.Path(v) / "model.pt"), "certain_bar": q[k]} for k, v in runs.items()}, "exam_sha256": sha(A.csv), "made": stamp(), "reads_before": 1 if done.exists() else 0}
    (root / "final_test_freeze.json").write_text(json.dumps(fz, indent=1)); print("frozen before the exam is opened:", {k: v["certain_bar"] for k, v in fz["readers"].items()})
    R = load(A.csv, A.alternates, A.alt_base); tmp = root / "exam_tmp"; tmp.mkdir(exist_ok=True); res = tables(R, model_forms(R, runs, A.work, A.base, tmp, q))
    for p in tmp.iterdir(): p.unlink()
    tmp.rmdir(); (root / "final_test.json").write_text(json.dumps(dict(res, freeze=fz), indent=1)); done.write_text(stamp())


def hybrid(page, model, how):
    """no free number. H1: the page's «certain» words stay, every other word is the model's; H2: «certain» and «likely» stay. Certain = the page's own certain words"""
    keep = {"H1": ("certain",), "H2": ("certain", "likely")}[how]; out = {}
    for i, P in page.items():
        Q = model.get(i); out[i] = [(o, t == "certain") if t in keep or Q is None or len(Q) != len(P) else (Q[k][0], False) for k, (o, t) in enumerate(P)]
    return out


CLOSE = 3.5   # nats; chosen on three open sets for the fourth, each in turn (3.5, 3.5, 3.5, 4.0), and on all four
SIGN = {"\u064e": "a", "\u064f": "u", "\u0650": "i", "\u064b": "an", "\u064c": "un", "\u064d": "in", "\u0652": "o", "\u0670": "e"}


def stem(v):
    """a vowelled word → (its letters, the key class of each letter of its stem: all but the last mark, and the fatḥatān before a closing alif)"""
    import ft_final_test as FT
    L, C = [], []
    for ch in nfc(v):
        if "\u0621" <= ch <= "\u064a" and ch != "\u0640": L.append(ch); C.append(["", ""])
        elif not C: continue
        elif ch == "\u0651": C[-1][0] = "S"
        elif ch in SIGN and not (SIGN[ch] == "e" and C[-1][1]): C[-1][1] = SIGN[ch]
    c = [FT.DKEY.get(s + m or "-", s + m or "-").replace("Se", "Sa") for s, m in C]
    return "".join(L), c[:-2 if len(c) > 2 and L[-1] in "اى" and c[-1] == "-" and c[-2] in ("an", "San") else -1]


WEIGHT, SLOTW = 2.0, 10.0   # idea W: the weight of the books' log share, and how many words the count anywhere is worth against the count in the slot (chosen on the open sets)
FRAME = {"-": "-", "a": "a", "u": "u", "i": "i", "=": "S", "A": "Sa", "U": "Su", "I": "Si"}; PRON = re.compile("(?:هما|كما|هم|هن|كم|كن|ها|نا|ه|ك)$")


def counted(w, S, K, free, E, D):
    """idea W («the books' count»): E = [(frame, times in this slot, times anywhere)] of the bare word w (qissa_core shahid378 ask); K = the classes so far, free = the
    model's own. The inside of the word with the highest log p(model) + WEIGHT · log share is laid in; the last letter's mark, the fatḥatān before a closing alif and the vowel before an
    attached pronoun stay: they are endings. A reading of the page taken in place of the model's free one keeps the free one's weight. On a tie the word stays as it is."""
    import math
    n = len(w); m = PRON.search(w) if n > 3 else None; keep = {n - 1} | ({m.start() - 1} if m else set()) | ({n - 2} if n > 2 and w[-1] in "اى" and D[K[-2]] in ("an", "San") else set()); H = {}
    pos = [j for j in range(n) if j not in keep]; ix = {c: D.index(x) for c, x in FRAME.items()}; inside = lambda k: tuple(k[j] for j in pos); lp = lambda s: sum(math.log(max(S[j][x], 1e-9)) for j, x in zip(pos, s))
    for f, a, b in E:
        if len(f) == n and all(c in ix for c in f): h = H.setdefault(inside([ix[c] for c in f]), [0, 0]); h[0] += a; h[1] += b
    if not H: return K
    N = sum(h[1] for h in H.values()); NS = sum(h[0] for h in H.values()); a = inside(K); best = None
    for s in [a] + [s for s in H if s != a]:
        c = H.get(s, (0, 0)); v = (max(lp(a), lp(inside(free))) if s == a else lp(s)) + WEIGHT * math.log((c[0] + SLOTW * (c[1] + .5) / (N + 1)) / (NS + SLOTW))
        if best is None or v > best[0]: best = (v, s)
    K = list(K)
    for j, x in zip(pos, best[1]): K[j] = x
    return K


def listed(words, probs, offers, t=CLOSE, counts=None):
    """idea A («the page's list»): the model's form of each bare word, its stem taken from the readings the page itself offers (offers[i], its own first; None =
    free) when the best of them lies within t nats of the free stem. probs = the letters' calibrated probabilities. The last letter's mark stays the model's.
    counts[i] = the books' counts of the word (None = not asked): idea W on top, counted() above.
    ft_web.js forms() is the same, step for step (harekele_equal.py)"""
    import math, ft_final_test as FT
    D = FT.LAB["diac"]; marks = {"-": "", "a": "َ", "u": "ُ", "i": "ِ", "o": "ْ", "an": "ً", "un": "ٌ", "in": "ٍ", "e": "ٰ", "ae": "َٰ"}
    mark = lambda c: "ّ" + marks[c[1:] or "-"] if c[0] == "S" else marks[c]; out = []
    for w, pr, of, E in zip(words, probs, offers, counts or [None] * len(words)):
        S = [FT.key_probs(q) if q else None for q in pr or []]; S += [None] * (len(w) - len(S)); K = [None if s is None else FT.argmax(s) for s in S]; free = list(K)
        if of and len(w) > 1 and None not in K:
            lp = lambda k: sum(math.log(max(S[j][x], 1e-9)) for j, x in enumerate(k)); C = []
            for v in of:
                b, c = stem(v) if re.search("[ً-ْٰ]", v) else ("", [])
                if b == w and all(x in D for x in c): C.append([D.index(x) for x in c])
            if C:
                k = max(C, key=lp)
                if lp(K[:len(k)]) - lp(k) <= t: K[:len(k)] = k
        if E and len(w) > 1 and None not in K: K = counted(w, S, K, free, E, D)
        out.append(nfc("".join(ch + ("" if k is None else mark(D[k])) for ch, k in zip(w, K))))
    return out


def sheet(path, R, systems):
    """every word with every system's answer, for the owner: holds the exam's words, so it is written beside the exam only"""
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f); w.writerow(["id", "place", "gold", "second_readings"] + [x for n in systems for x in (n, n + ": strict", n + ": with second readings", n + ": certain", n + ": kind of error")])
        for r in R:
            for i, g in enumerate(r["w"]):
                nx = r["w"][i + 1] if i + 1 < len(r["w"]) else None; row = [r["id"], i + 1, g, " / ".join(r["alt"][i])]
                for n, out in systems.items():
                    o = out.get(str(r["id"])); form, sure = o[i] if o and len(o) == len(r["w"]) else ("", False); ok = judge(g, form, nx)[0]; ok2 = ok or any(judge(a, form, nx)[0] for a in r["alt"][i])
                    row += [form, "not counted" if light_end(g) else int(ok), "not counted" if light_end(g) else int(ok2), int(bool(sure)), "" if ok or light_end(g) else kind(g, form, nx)]
                w.writerow(row)


def cmd_all(A):
    log = pathlib.Path(A.log); root = pathlib.Path(A.root); h = sha(A.csv)
    if not A.go: raise SystemExit("REFUSED: --go is given only after the coordinator's word")
    if log.exists() and any(h in l and l.startswith(("START", "DONE")) for l in log.read_text(encoding="utf-8").splitlines()): raise SystemExit("REFUSED: the log already names this exam: it is read once a release candidate")
    pages = dict(x.split("=", 1) for x in A.pages.split(",") if x); runs, q = readers_of(A.readers, A.work); root.mkdir(parents=True, exist_ok=True)
    head = {"at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "exam_sha256": h, "scorer": sha(__file__), "pages": {k: sha(v.split(":")[0]) for k, v in pages.items()}, "models": {k: sha(pathlib.Path(v) / "model.pt") for k, v in runs.items()}, "bars": q, "alternates_sha256": sha(A.alternates) if A.alternates else None, "command": " ".join(sys.argv)}
    with open(log, "a", encoding="utf-8") as f: f.write("START " + json.dumps(head) + "\n")
    R = load(A.csv, A.alternates, A.alt_base); rows = root / "exam.jsonl"; sysm = {}; tier = {}
    rows.write_text("".join(json.dumps({"id": str(r["id"]), "genre": r["g"], "text": " ".join(r["w"]), "code": "2" * len(r["w"])}, ensure_ascii=False) + "\n" for r in R), encoding="utf-8")
    for name, pg in pages.items():
        file, _, mode = pg.partition(":"); o = root / (name + ".rows.json")
        run_quiet(["node", str(HERE.parent / "eval_locked_vowel.js"), "--file", str(rows), "--no-jumla", "--rows", str(o), "--json", str(root / (name + ".json"))], root / (name + ".log"), dict(os.environ, READER=file, QISSA_T369=mode or "on"))
        tier[name] = {str(r["id"]): [(w["o"], w["t"]) for w in r["w"]] for r in json.loads(o.read_text(encoding="utf-8"))}; sysm[name] = {i: [(o_, t == "certain") for o_, t in v] for i, v in tier[name].items()}
    M = model_forms(R, runs, A.work, A.base, root, q) if runs else {}; sysm.update(M)
    for x in filter(None, A.hybrids.split(",")): n, v = x.split("=", 1); v, how = v.split(":"); pg, md = v.split("+"); sysm[n] = hybrid(tier[pg], M[md], how)
    sysm = {n: sysm[n] for n in (A.score.split(",") if A.score else sysm)}   # a part of a hybrid that is not named is never scored
    if A.sheet: sheet(A.sheet, R, sysm)
    res = tables(R, sysm); (root / "totals.json").write_text(json.dumps(dict(res, head=head), indent=1))
    with open(log, "a", encoding="utf-8") as f: f.write("DONE " + json.dumps({"at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "exam_sha256": h, "totals": res}) + "\n")


def cmd_check(A):
    c = collections.Counter()
    for f in A.rows:
        for r in json.loads(pathlib.Path(f).read_text(encoding="utf-8")):
            W = r["w"]
            for i, x in enumerate(W):
                if not x or "g" not in x: continue
                ok, e = judge(x["g"], x["o"], W[i + 1]["g"] if i + 1 < len(W) and W[i + 1] else None); c["words"] += 1; c["word verdict differs"] += ok != x["ok"]; c["ending verdict differs"] += (-1 if e is None else int(e)) != x["e"]
    print(dict(c)); sys.exit(1 if c["word verdict differs"] or c["ending verdict differs"] else 0)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    for n in ("models", "all"):
        p = sub.add_parser(n); p.add_argument("--csv", required=True); p.add_argument("--readers", default=""); p.add_argument("--base", default=""); p.add_argument("--work", default=""); p.add_argument("--root", required=True)
        p.add_argument("--alternates", default=""); p.add_argument("--alt-base", type=int, default=-1); p.add_argument("--force-rerun", action="store_true"); p.add_argument("--pages", default=""); p.add_argument("--log", default=""); p.add_argument("--hybrids", default="", help="NAME=PAGE+READER:H1|H2,…"); p.add_argument("--score", default="", help="only these systems, the first is the baseline"); p.add_argument("--sheet", default=""); p.add_argument("--go", action="store_true")
    k = sub.add_parser("check"); k.add_argument("--rows", nargs="+", required=True); A = ap.parse_args()
    try: {"models": cmd_models, "all": cmd_all, "check": cmd_check}[A.cmd](A)
    except SystemExit: raise
    except BaseException as e:   # never a traceback: it could show a sentence
        t = e.__traceback__
        while t.tb_next: t = t.tb_next
        print("stopped: %s at line %d of %s" % (type(e).__name__, t.tb_lineno, os.path.basename(t.tb_frame.f_code.co_filename))); sys.exit(1)
