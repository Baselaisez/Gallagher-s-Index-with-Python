# -*- coding: utf-8 -*-
"""edu_intake.py — (v491-MOD) THE OWNER'S TRAINING RESULT IN (edu2_sonuc.zip), read the same way whoever sends it and whatever it says.

  python3 -I tools/llm/edu_intake.py ZIP [--keep DIR] [--out NEWDIR] [--no-page]        exit 0 read to the end · 2 damaged or refused · 3 the two verdicts differ · 4 the run is not whole
  python3 -I tools/llm/edu_intake.py --marks "1+ 2- 3? …" --key OUT/key/blind_key.json       the teacher's marks against the key
  python3 -I tools/llm/edu_intake.py --selftest [--keep DIR]                                  six fake zips (the engine's own answers, the copying, damaged, odd, forged, cut short)

DIR (--keep, by default /home/user/qissa-keep/edu376) holds edu_panel.jsonl — the 600 DEV questions, sha256 PANEL below, the same file the notebook has — and
panel_facts.jsonl (edu_gate.py facts --rows edu_panel.jsonl). The steps are those of research/llm/day-after-v376.md, in its order:
  1 · the zip is data, never code: only the names the notebook writes are unpacked, one by one, into a NEW empty folder; a path, a link, a doubled name, a
      name not on the list or a file too large is refused; Python runs isolated (-I), so nothing beside the zip can be imported
  2 · is the run whole: rows trained, the pinned revision, the loss in the last third, cut short or not, 600 answers before and after
  3 · the verdict anew from the 600 answers with edu_eval.BAR, beside the notebook's own: any difference stops the reading
  4 · the second reading (edu_second), the wrong lines by kind, the gate (edu_gate), and a 95 % interval (Wilson) beside every share
  5 · a blind sheet of 60 lines for a teacher: 20 of the model, 20 of the engine, 20 authored; the key in a folder of its own
The bar is not moved here, the TEST rows are not opened here, and nothing here puts a model into the app."""
import sys, os, pathlib
if not sys.flags.isolated: os.execv(sys.executable, [sys.executable, "-I", os.path.abspath(__file__)] + sys.argv[1:])
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.dont_write_bytecode = True
import argparse, collections, hashlib, html, json, math, random, re, shutil, stat, tempfile, zipfile, zlib  # noqa: E402
import edu_eval as V, edu_second as S2, edu_gate as G, iarab_eval as E  # noqa: E402

PANEL = "6fc3c8c13d40b6fcb86beb239b889407f38c7ba1751fc16bf7aea79eaa94d72e"
BASE, REV = "Qwen/Qwen3-1.7B", "70d244cc86ccca08cf5af4e1e306ecf908b1ad5e"      # cell 3 of tools/llm/colab/edu_llm.ipynb
STEP = 16      # rows a training step (edu_colab.STEP)
NAMES = re.compile(r"(before|after|speed|log)\.jsonl|(plan|plan_refused|measured|bar|args|verdict)\.json|karar\.txt|(before|train|train_memory|after|verdict|memory_(fp16|qlora|cpu)|quick_[a-z0-9-]{2,12})\.log")
LARGE = re.compile(r"(adapter|checkpoint-\d+)/[\w.-]+")      # the trained part (edu2_return.zip): named, never unpacked here
JUNK = re.compile(r"__MACOSX/.*|(.*/)?\.DS_Store|[\w-]+/")      # what a Mac adds when it packs a folder again
MOST, ALL = 40_000_000, 120_000_000
nfc = V.nfc


class Stop(Exception):
    def __init__(self, code, why): super().__init__(why); self.code = code


def wilson(k, n, z=1.959964):
    if not n: return None
    p = k / n; d = 1 + z * z / n; m = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d; return 100 * max(0, m - h), 100 * min(1, m + h)


def share(k, n): return "–" if not n else "%5.1f %% (%d of %d; 95 %%: %.1f–%.1f)" % ((100 * k / n, k, n) + wilson(k, n))


# ── 1 ─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
def unpack(zf, dest):
    """the known files of the zip into dest (made here, must not exist) → [names], [what was left packed]"""
    zf = pathlib.Path(zf)
    if not zf.is_file(): raise Stop(2, "there is no such file: %s" % zf)
    try: z = zipfile.ZipFile(zf)
    except (zipfile.BadZipFile, OSError, ValueError, EOFError) as e: raise Stop(2, "DAMAGED: this is no whole zip file (%s). Nothing was unpacked. Ask for the file again: Drive, qissa_edu/out/edu2_sonuc.zip" % e)
    with z:
        L = z.infolist(); left = [i.filename for i in L if JUNK.fullmatch(i.filename)]; L = [i for i in L if not JUNK.fullmatch(i.filename)]
        top = {i.filename.split("/")[0] for i in L if "/" in i.filename and not LARGE.fullmatch(i.filename)}; pre = ""
        if len(top) == 1 and re.fullmatch(r"[\w-]{1,40}", next(iter(top))) and all(i.filename.startswith(next(iter(top)) + "/") for i in L): pre = next(iter(top)) + "/"      # packed again as a folder
        want = {}; total = 0
        for i in L:
            n = i.filename[len(pre):]
            if stat.S_ISLNK(i.external_attr >> 16): raise Stop(2, "REFUSED: %r is a link, not a file" % i.filename)
            if LARGE.fullmatch(n): left.append(i.filename); continue
            if not NAMES.fullmatch(n): raise Stop(2, "REFUSED: %r is not a name the notebook writes. Nothing was unpacked" % i.filename[:120])
            if n in want: raise Stop(2, "REFUSED: %r stands in the zip twice" % n)
            if i.flag_bits & 1: raise Stop(2, "REFUSED: %r has a password" % n)
            total += i.file_size; want[n] = i
            if i.file_size > MOST or total > ALL: raise Stop(2, "REFUSED: %r is too large (%d bytes)" % (n, i.file_size))
        data = {}
        for n, i in want.items():
            try:
                with z.open(i) as f: b = f.read(MOST + 1)
            except (zipfile.BadZipFile, zlib.error, OSError, EOFError, NotImplementedError) as e: raise Stop(2, "DAMAGED: %s inside the zip cannot be read (%s). Nothing was unpacked. Ask for the file again" % (n, e))
            if len(b) != i.file_size: raise Stop(2, "DAMAGED: %s has not the length the zip gives. Nothing was unpacked" % n)
            data[n] = b
    dest.mkdir(parents=True)      # FileExistsError if it is there: never into a used folder
    for n, b in data.items(): (dest / n).write_bytes(b)
    return sorted(data), left


def js(D, n):
    p = D / n
    if not p.exists(): return None
    try: return json.loads(p.read_text(encoding="utf-8"))
    except ValueError as e: raise Stop(2, "DAMAGED: %s is no JSON (%s)" % (n, e))


def jl(D, n):
    p = D / n; L = []
    if not p.exists(): return None
    try: T = p.read_text(encoding="utf-8").splitlines()
    except UnicodeDecodeError as e: raise Stop(2, "DAMAGED: %s is no UTF-8 text (%s)" % (n, e))
    for k, l in enumerate(T):
        if not l.strip(): continue
        try: d = json.loads(l)
        except ValueError: raise Stop(2, "DAMAGED: line %d of %s is cut or broken" % (k + 1, n))
        if not isinstance(d, dict): raise Stop(2, "DAMAGED: line %d of %s is no record" % (k + 1, n))
        L.append(d)
    return L


def answers(D, n, P):
    L = jl(D, n)
    if L is None: return None
    have = {}; ids = {r["id"] for r in P}
    for d in L:
        if not isinstance(d.get("id"), str) or not isinstance(d.get("pred"), str): raise Stop(2, "DAMAGED: a row of %s has no id or no answer" % n)
        if d["id"] not in ids: raise Stop(2, "REFUSED: %s answers a question that is not in the panel: %r" % (n, d["id"][:80]))
        if d["id"] in have and have[d["id"]] != d["pred"]: raise Stop(2, "REFUSED: %s answers %r twice, differently" % (n, d["id"]))
        have[d["id"]] = d["pred"]
    return have


# ── 2 ─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
def losses(D):
    """[(step, loss)] — of a run that was resumed, the last record of each step"""
    d = {}
    for n in ("speed.jsonl", "log.jsonl"):
        for r in jl(D, n) or []:
            if isinstance(r.get("loss"), (int, float)) and isinstance(r.get("step"), int): d[r["step"]] = float(r["loss"])
    return sorted(d.items())


def last_third(L):
    """does the loss still fall in the last third? least squares over it → (word, change over the third, t)"""
    X = L[-(len(L) // 3):]
    if len(X) < 6: return None
    n = len(X); mx = sum(a for a, _ in X) / n; my = sum(b for _, b in X) / n; sxx = sum((a - mx) ** 2 for a, _ in X); b = sum((a - mx) * (y - my) for a, y in X) / sxx
    e = sum((y - my - b * (a - mx)) ** 2 for a, y in X); se = math.sqrt(e / (n - 2) / sxx) if e > 1e-15 else 1e-12; t = b / se; return "STILL FALLING" if t < -2 else "RISING" if t > 2 else "FLAT", b * (X[-1][0] - X[0][0]), t


def run_facts(D, say):
    plan, me, ar, bar = js(D, "plan.json") or {}, js(D, "measured.json") or {}, js(D, "args.json") or {}, js(D, "bar.json"); log = (D / "train.log").read_text(encoding="utf-8", errors="replace") if (D / "train.log").exists() else ""; warn = []
    sp = [r for r in jl(D, "speed.jsonl") or [] if isinstance(r.get("step"), int) and isinstance(r.get("of"), int)]; stop = re.findall(r"!! time is up: stopped at step (\d+) of (\d+)", log)
    step, of = map(int, stop[-1]) if stop else (max((r["step"] for r in sp), default=0), sp[-1]["of"] if sp else 0); m = re.findall(r"train examples (\d+)", log); rows = int(m[-1]) if m else plan.get("rows") or 0; done = "adapter →" in log
    if done and not stop: step = of or step      # the last lines of a finished run may fall between two log lines
    say("  rows planned            %s of the %s in the package" % (plan.get("rows", "?"), plan.get("of_rows", "?"))); say("  rows trained            %s (step %s of %s, %d rows a step)" % (min(rows, step * STEP) if rows else step * STEP, step or "?", of or "?", STEP))
    say("  mode                    %s%s" % (plan.get("mode", "?"), " — changed on the way: " + plan["mode_changed"] if plan.get("mode_changed") else ""))
    used = re.findall(r"base model revision: (\w{40})", log); used = used[-1] if used else plan.get("revision_used") or me.get("revision_used"); asked = ar.get("revision") or plan.get("revision_asked") or me.get("revision_asked"); base = ar.get("base") or plan.get("base")
    ok = base == BASE and used == REV and asked == REV; say("  base model              %s · revision asked %s · used %s → %s" % (base or "?", asked or "?", used or "?", "the pinned one" if ok else "!! NOT THE PINNED ONE (%s @ %s)" % (BASE, REV)))
    if not ok: warn.append("the base model or its revision is not the pinned one, or the files do not say")
    L = losses(D); third = last_third(L)
    if third:
        a = lambda q: sum(y for _, y in q) / len(q); k = len(L) // 3; say("  loss                    first third %.3f · middle %.3f · last third %.3f → in the last third %s (change %.3f, t = %.1f)" % (a(L[:k]), a(L[k:-k]), a(L[-k:]), third[0], third[1], third[2]))
    else: say("  loss                    too few records (%d) to read a slope" % len(L)); warn.append("the loss cannot be read")
    say("  end of the training     %s" % ("CUT SHORT BY THE CLOCK at step %d of %d (the model was saved; this is allowed)" % (step, of) if stop else "to the last step" if done else "NOT FINISHED: no saved adapter is reported in train.log"))
    if bar is not None and bar.get("bar") != V.BAR: raise Stop(3, "the bar written in Colab before the exam (%s) is not edu_eval.BAR (%s)" % (bar.get("bar"), V.BAR))
    if bar is not None and bar.get("trained"): warn.append("bar.json says the bar was written down when the training had already finished")
    return {"rows_trained": min(rows, step * STEP) if rows else step * STEP, "step": step, "of": of, "revision_ok": ok, "loss_last_third": third and third[0], "cut_short": bool(stop), "finished": done, "warnings": warn}


# ── 3 ─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
def compare(mine, theirs, at=""):
    """every place where two JSON values differ (floats to 1e-9)"""
    if isinstance(mine, dict) and isinstance(theirs, dict): return [x for k in sorted(set(mine) | set(theirs)) for x in (compare(mine[k], theirs[k], at + "/" + k) if k in mine and k in theirs else [at + "/" + k + (": only in the notebook's" if k in theirs else ": not in the notebook's")])]
    if isinstance(mine, list) and isinstance(theirs, list): return [x for a, b, k in zip(mine, theirs, range(len(mine))) for x in compare(a, b, "%s/%d" % (at, k))] if len(mine) == len(theirs) else [at + ": another length"]
    if isinstance(mine, float) or isinstance(theirs, float):
        try: return [] if abs(mine - theirs) < 1e-9 else ["%s: here %s, in the notebook %s" % (at, mine, theirs)]
        except TypeError: pass
    return [] if mine == theirs else ["%s: here %s, in the notebook %s" % (at, str(mine)[:80], str(theirs)[:80])]


# ── 4 ─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
def kinds(R, preds, F, say, name):
    rep = E.compare(R, preds); C = collections.Counter(); T = collections.defaultdict(lambda: [0, 0])
    sec = S2.second(R, preds)
    for r in R:
        i = r["id"]; g, p = rep["_reads"][i]
        for k in E.FIELDS:
            a, b = E.fval(g, k), E.fval(p, k)
            if a is not None and b is not None and not (k == "clause" and not set(a) & set(b)) and not E.same(k, a, b): C[k] += 1
        f = F.get(i.split("#")[0]) or {}; t = f["t"][int(r["i"])].get("tier", "?") if f.get("al") and int(r["i"]) < len(f["t"]) else "?"; T[t][0] += 1; T[t][1] += bool(sec[i][1])
    say("  %-22s what the line says otherwise than the authored one: %s" % (name, dict(C.most_common()) or "nothing"))
    if F: say("  %-22s wrong in office, state or sign, by the engine's certainty of the word: %s" % ("", " · ".join("%s %s" % (t, share(T[t][1], T[t][0])) for t in ("certain", "likely", "open", "?") if t in T)))


def readings(P, after, F, FX, say):
    R = [r for r in P if r["task"] == "irab"]; Q = {"the model": after, "the rule engine": {r["id"]: r.get("engine_line") or "" for r in R}, "copying the old line": {r["id"]: r.get("nn_line") or "" for r in R}}
    Q = {n: {r["id"]: p.get(r["id"], "") for r in R} for n, p in Q.items()}; S = {}; J = {}
    say("  THE SECOND READING: office, state and sign alone (edu_second), %d questions" % len(R))
    for n, p in Q.items():
        S[n] = S2.second(R, p); X, _ = V.irab(R, p); k = len(R); a, b, c, d = sum(v[0] for v in S[n].values()), sum(bool(v[1]) for v in S[n].values()), sum(bool(v[0]) for v in X.values()), sum(bool(v[1]) for v in X.values())
        say("  %-22s right %s · wrong %s" % (n, share(a, k), share(b, k))); say("  %-22s the exam's count: right %s · wrong %s" % ("", share(c, k), share(d, k))); J[n] = {"second_right": 100 * a / k, "second_wrong": 100 * b / k, "exam_right": 100 * c / k, "exam_wrong": 100 * d / k, "n": k}
    ids = [r["id"] for r in R]
    for q in ("the rule engine", "copying the old line"):
        up, down, p = V.sign_p({i: S[q][i][0] for i in ids}, {i: S["the model"][i][0] for i in ids}, ids); say("  the model against %s: better in %d, worse in %d questions, p = %.4f" % (q, up, down, p)); J["against " + q] = [up, down, p]
    say(""); say("  THE WRONG LINES BY KIND"); [kinds(R, Q[n], F, say, n) for n in Q]
    if F:
        say(""); say("  THE GATE (edu_gate; plain = fit to be looked at, strict = an engine confirms all of it)"); T = [r for r in P if r["task"] in ("irab", "why", "hint", "fix") and r["form"] not in ("questions", "mistake")]; [r.setdefault("ctx", {}) for r in T if r["task"] == "irab"]
        for t in ("irab", "why", "hint", "fix"):
            B = [r for r in T if r["task"] == t]; bad = {k for k, v in S["the model"].items() if v[1]} if t == "irab" else {r["id"] for r in B} - {k for k, v in V.score(B, after)["_ok"].items() if v}
            for st in (False, True):
                if st and t == "hint": continue
                g = G.check(B, after, F, FX, st); ok = {k for k, v in g.items() if v[0]}; why = collections.Counter(x for v in g.values() for x in v[1]); say("  %-5s %-6s passes %s · %s among them: %d · refused for %s" % (t, "strict" if st else "plain", share(len(ok), len(B)), "wrong in office, state or sign" if t == "irab" else "not right", len(ok & bad), dict(why.most_common(6)) or "nothing"))
        if FX is None: say("  (fix: the corrected sentences were not read by the engines: --no-page, or the page did not open)")
    else: say("  THE GATE was not asked: no panel_facts.jsonl in the kept folder")
    return J


# ── 5 ─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
SHEET = """<!doctype html><html lang="tr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>İ'râb satırları</title><style>
body{font:16px/1.5 system-ui,sans-serif;max-width:46rem;margin:0 auto;padding:1rem;color:#1c1a17;background:#fff}h1{font-size:1.35rem}ol{padding:0;list-style:none}li{border-top:1px solid #bbb;padding:.8rem 0;break-inside:avoid}
.a{direction:rtl;font:1.45rem/2.1 "Amiri","Scheherazade New","Noto Naskh Arabic",serif}.l{background:#f4f1ea;padding:.2rem .7rem;border-radius:.4rem}mark{background:#ffe9a8;padding:0 .15em;border-bottom:2px solid #7a5a00}label{display:inline-block;min-height:44px;line-height:44px;padding:0 .9rem 0 .2rem}input{width:1.15rem;height:1.15rem;vertical-align:middle}
textarea{width:100%;height:7rem;font:1rem monospace}button{font:inherit;min-height:44px;padding:0 1.2rem}b.n{display:inline-block;min-width:2.2rem}@media print{button,textarea,.p{display:none}}</style>
<h1>İ'râb satırları: doğru mu?</h1><p>60 cümle. Her birinde <mark>işaretli</mark> kelimenin i'râbı yazılıdır. Satırları farklı kaynaklar yazdı; hangisini kimin yazdığı burada söylenmez. Yalnız satırın <b>doğru</b> olup olmadığına bakın: kısa olması yanlış değildir.
<br><i>EN: is the iʿrāb line of the marked word right? A short line is not a wrong one. Who wrote which line is not said here.</i></p><p class="p">Bitince alttaki düğmeye basın, çıkan yazıyı gönderin.</p><ol>%s</ol><p><button onclick="document.querySelector('textarea').value=[...document.querySelectorAll('li')].map((l,i)=>(i+1)+((l.querySelector('input:checked')||{}).value||'.')).join(' ')">Sonucu yaz</button></p><textarea readonly aria-label="Sonuç"></textarea></html>
"""


def sheet(P, after, out, seed):
    """60 different questions, 20 of each writer, the kinds of word shared out evenly among the three"""
    R = [r for r in P if r["task"] == "irab"]; W = (("model", lambda r: after[r["id"]]), ("engine", lambda r: r.get("engine_line") or ""), ("authored", lambda r: r["output"])); rnd = random.Random(seed); by = collections.defaultdict(list)
    for r in R:
        if all(f(r).strip() for _, f in W): c = r.get("claim") or {}; by[c.get("role") if c.get("role") in ("verb", "particle") else "noun"].append(r)
    L = []
    for k in sorted(by): rnd.shuffle(by[k]); L += by[k]
    if len(L) < 60: raise Stop(4, "only %d questions have a line of all three writers: no sheet of 60" % len(L))
    L = [L[k * len(L) // 60] for k in range(60)]; X = [(r, W[k % 3][0], W[k % 3][1](r)) for k, r in enumerate(L)]; rnd.shuffle(X); H = []; K = []
    for n, (r, who, line) in enumerate(X, 1):
        line = re.sub(r"[.\s]+$", "", nfc(line)); s = " ".join(("<mark>%s</mark>" if j == int(r["i"]) else "%s") % html.escape(nfc(w["full"])) + html.escape(w.get("punct") or "") for j, w in enumerate(r["words"]))
        H.append('<li><b class="n">%d</b><div class="a" lang="ar">%s</div><div class="a l" lang="ar">%s</div>%s</li>' % (n, s, html.escape(line), "".join('<label><input type="radio" name="q%d" value="%s"> %s</label>' % (n, v, t) for v, t in (("+", "Doğru"), ("-", "Yanlış"), ("?", "Emin değilim")))))
        K.append({"n": n, "who": who, "id": r["id"], "word": r["word"], "line": line})
    (out / "sheet").mkdir(); (out / "key").mkdir(); (out / "sheet/irab_60.html").write_text(SHEET.replace("%s", "\n".join(H)), encoding="utf-8"); (out / "key/blind_key.json").write_text(json.dumps(K, ensure_ascii=False, indent=1), encoding="utf-8"); return K


def marks(txt, key):
    M = {int(a): b for a, b in re.findall(r"(\d+)\s*([+\-?.])", txt)}; K = json.loads(pathlib.Path(key).read_text(encoding="utf-8"))
    if set(M) != {k["n"] for k in K}: print("!! the marks do not name lines 1 to %d, each once" % len(K)); return 2
    for w in ("model", "engine", "authored"):
        c = collections.Counter(M[k["n"]] for k in K if k["who"] == w); n = sum(c.values()); print("  %-9s right %s · wrong %d · not sure %d · not marked %d · the wrong ones: %s" % (w, share(c["+"], n), c["-"], c["?"], c["."], [k["n"] for k in K if k["who"] == w and M[k["n"]] == "-"]))
    return 0


# ── the whole reading ─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
def panel(keep):
    f = keep / "edu_panel.jsonl"
    if not f.exists() or hashlib.sha256(f.read_bytes()).hexdigest() != PANEL: raise Stop(2, "%s is not there or not the panel of the exam (sha256 %s…)" % (f, PANEL[:12]))
    return V.rd(f)


def intake(zf, keep, out, page=True, show=print):
    rep = []; J = {}
    def say(*a): t = " ".join(map(str, a)); rep.append(t); show(t)
    P = panel(keep); b = pathlib.Path(zf).read_bytes() if pathlib.Path(zf).is_file() else b""; sha = hashlib.sha256(b).hexdigest(); out = out or keep / ("in-" + sha[:10])
    if out.exists(): raise Stop(2, "%s is there already: this file was read before. Give --out NEWDIR to read it again" % out)
    say("THE OWNER'S FILE: %s · %d bytes · sha256 %s" % (pathlib.Path(zf).name, len(b), sha)); say(""); say("1 · UNPACKED as data"); names, left = unpack(zf, out / "raw"); say("  %d files into %s: %s" % (len(names), out / "raw", ", ".join(names)))
    if left: say("  left packed: %s" % ", ".join(left)[:300])
    try:
        D = out / "raw"; say(""); say("2 · IS THE RUN WHOLE?"); J["run"] = run_facts(D, say); before, after = answers(D, "before.jsonl", P), answers(D, "after.jsonl", P); say("  answers                 before %s, after %s, of %d" % (len(before or {}), len(after or {}), len(P)))
        for w in J["run"]["warnings"]: say("  !! " + w)
        if before is None or after is None or len(before) < len(P) or len(after) < len(P): raise Stop(4, "THE RUN IS NOT WHOLE: there is nothing to judge yet. He goes on from cell 1 of the notebook; finished work is kept")
        empty = sum(not v.strip() for v in after.values())
        if empty: say("  empty answers           %d" % empty)
        say(""); say("3 · THE VERDICT ANEW, from the answers"); text, mine = V.verdict(P, before, after); (out / "verdict_here.txt").write_text(text + "\n", encoding="utf-8"); say("\n".join("  | " + l for l in text.split("\n"))); theirs = js(D, "verdict.json")
        if theirs is None: raise Stop(4, "the notebook's own verdict.json is not in the file: cell 7 did not end. The verdict above is ours alone")
        theirs_text = theirs.pop("text", None); d = compare(json.loads(json.dumps(mine)), theirs) + ([] if theirs_text == text else ["the text of the verdict"])
        if d: say("  !! THE TWO VERDICTS DIFFER in %d places:" % len(d)); [say("     " + x[:200]) for x in d[:12]]; raise Stop(3, "THE VERDICTS DIFFER: the notebook's is not what these answers give. Nothing more is read until this is explained")
        say("  the notebook's own verdict: the same, figure for figure (%s)" % ("GEÇTİ" if mine["tests"]["bar"]["passed"] else "KALDI")); J["verdict"] = mine["tests"]
        say(""); say("  THE INTERVALS (95 %)"); [say("  %-14s right %s · wrong %s" % (k, share(t["right"], t["n"]), share(t["wrong"], t["n"]))) for k, t in mine["after"]["tasks"].items()]; c = mine["after"]["tasks"].get("fix/clean"); c and say("  a right sentence called wrong: %s" % share(c["n"] - c["right"], c["n"]))
        say(""); say("4 · THE SECOND READING, THE KINDS OF MISTAKE, THE GATE"); f = keep / "panel_facts.jsonl"; F = G.load_facts(f) if f.exists() else {}; FX = None
        if page and F:
            try: fx = G.corrected([r for r in P if r["task"] == "fix" and r["form"] != "mistake"], after); G.facts(fx, out / "fixed_facts.jsonl"); FX = G.load_facts(out / "fixed_facts.jsonl")
            except (SystemExit, OSError, ValueError) as e: say("  (the page did not open: %s)" % e)
        J["second"] = readings(P, after, F, FX, say); say(""); say("5 · THE BLIND SHEET"); sheet(P, after, out, sha); say("  %s — 60 lines for the teacher" % (out / "sheet/irab_60.html")); say("  %s — the key: not to be sent with it" % (out / "key/blind_key.json"))
        say(""); say("WHAT NEXT: research/llm/day-after-v376.md, the part «%s». The bar stays; the TEST stories stay closed; the model does not go into the app." % ("GEÇTİ" if mine["tests"]["bar"]["passed"] else "KALDI")); return J
    except Stop as e: say(""); say("!! " + str(e)); raise
    finally: (out / "report.txt").write_text("\n".join(rep) + "\n", encoding="utf-8"); (out / "report.json").write_text(json.dumps(J, ensure_ascii=False, indent=1), encoding="utf-8")


def fake(d, P, which, clock=False):
    """a file like the owner's: the iʿrāb answers of a rival, the other answers those of the panel; the logs in the words of iarab_train.py"""
    after = {r["id"]: r["output"] if r["task"] != "irab" else r.get(which) or "" for r in P}; before = {r["id"]: "" for r in P}; W = lambda A: "".join(json.dumps({"id": k, "pred": v}, ensure_ascii=False) + "\n" for k, v in A.items()); t, J = V.verdict(P, before, after); J["text"] = t
    st = [{"step": k * 20, "of": 2400, "loss": round(1.9 / (1 + k / 9) + .004 * (-1) ** k, 4)} for k in range(1, 101)]; jj = lambda L: "".join(json.dumps(x) + "\n" for x in L)
    plan = {"mode": "fp16", "bs": 8, "rows": 38400, "of_rows": 72655, "base": BASE, "revision_asked": REV, "revision_used": REV}
    return {"before.jsonl": W(before), "after.jsonl": W(after), "verdict.json": json.dumps(J, ensure_ascii=False, indent=1), "karar.txt": t, "plan.json": json.dumps(plan), "args.json": json.dumps({"base": BASE, "revision": REV, "bs": 8, "accum": 2}), "bar.json": json.dumps({"bar": V.BAR, "written": "2026-12-24", "trained": False}),
            "speed.jsonl": jj(st), "log.jsonl": jj(st), "train.log": "base model revision: %s\ntrain examples 38400 (skipped 12)\n!! time is up: stopped at step 2000 of 2400\nadapter → x\n" % REV}


def selftest(keep):
    P = panel(keep); bad = []; T = pathlib.Path(tempfile.mkdtemp(prefix="intake-")); quiet = lambda *a: None
    def ok(name, cond, got=""): print(("ok   " if cond else "FAIL ") + name + (" · " + str(got) if got != "" else "")); bad.extend([] if cond else [name])
    def pack(name, F, extra=None):
        with zipfile.ZipFile(T / name, "w", zipfile.ZIP_DEFLATED) as z: [z.writestr(n, b) for n, b in list(F.items()) + list((extra or {}).items())]
        return T / name
    def stops(name, zf, code, word):
        try: intake(zf, keep, T / ("o-" + name), False, quiet); ok(name, False, "it went through")
        except Stop as e: ok(name, e.code == code and word in str(e), "exit %d: %s" % (e.code, str(e)[:110]))
        return T / ("o-" + name)
    try:
        E1 = fake(T, P, "engine_line"); J = intake(pack("engine.zip", E1), keep, T / "o1", False, quiet); m = J["second"]["the model"]; f = lambda m: "%.1f / %.1f / %.1f / %.1f" % (m["exam_right"], m["exam_wrong"], m["second_right"], m["second_wrong"])
        ok("the engine's own answers: 55.0 % right in the exam, 91.0 / 5.5 in the second reading", f(m) == "55.0 / 42.0 / 91.0 / 5.5", f(m)); ok("  its run is read: 32,000 rows, the pinned revision, cut short by the clock, the loss still falling", (J["run"]["rows_trained"], J["run"]["revision_ok"], J["run"]["cut_short"], J["run"]["loss_last_third"]) == (32000, True, True, "STILL FALLING"), J["run"])
        K = json.loads((T / "o1/key/blind_key.json").read_text(encoding="utf-8")); H = (T / "o1/sheet/irab_60.html").read_text(encoding="utf-8"); ok("  the sheet: 60 different questions, 20 of each writer, no writer named", collections.Counter(k["who"] for k in K) == {"model": 20, "engine": 20, "authored": 20} and len({k["id"] for k in K}) == 60 and H.count("<li>") == 60 and not re.search("engine|authored|model", H), dict(collections.Counter(k["who"] for k in K)))
        J = intake(pack("copy.zip", fake(T, P, "nn_line")), keep, T / "o2", False, quiet); m = J["second"]["the model"]; ok("the copying's answers: 58.5 % and 84.0 / 13.5", f(m) == "58.5 / 41.0 / 84.0 / 13.5", f(m))
        b = (T / "engine.zip").read_bytes(); (T / "half.zip").write_bytes(b[:len(b) // 2]); o = stops("half of the file", T / "half.zip", 2, "DAMAGED"); ok("  and nothing was unpacked", not (o / "raw").exists())
        c = bytearray(b); i = len(b) // 3; c[i:i + 40] = bytes(x ^ 0x5A for x in c[i:i + 40]); (T / "bits.zip").write_bytes(bytes(c)); stops("forty bytes spoilt in the middle", T / "bits.zip", 2, "DAMAGED")
        for n, x in (("a path out of the folder", "../x.py"), ("an absolute path", "/tmp/x.json"), ("a program", "json.py"), ("a test file", "edu_test.jsonl")): stops(n, pack("odd.zip", E1, {x: "x"}), 2, "REFUSED")
        stops("a line cut in after.jsonl", pack("cut.zip", dict(E1, **{"after.jsonl": E1["after.jsonl"][:-9]})), 2, "DAMAGED")
        v = json.loads(E1["verdict.json"]); v["after"]["tasks"]["irab"]["right"] += 1; stops("one figure of the notebook's verdict changed", pack("forged.zip", dict(E1, **{"verdict.json": json.dumps(v, ensure_ascii=False)})), 3, "DIFFER")
        stops("a training that did not end", pack("short.zip", {k: x for k, x in E1.items() if k not in ("after.jsonl", "verdict.json", "karar.txt")}), 4, "NOT WHOLE"); J = intake(pack("mac.zip", {"edu2_sonuc/" + k: x for k, x in E1.items()}, {"__MACOSX/._x": "x"}), keep, T / "o3", False, quiet); ok("packed again as a folder on a Mac: read all the same", J["second"]["the model"]["exam_right"] == 55.0)
    finally: shutil.rmtree(T, ignore_errors=True)
    print("%s" % ("all as expected" if not bad else "%d FAILED" % len(bad))); return 1 if bad else 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="reads the owner's edu2_sonuc.zip"); ap.add_argument("zip", nargs="?"); ap.add_argument("--keep", type=pathlib.Path, default=pathlib.Path("/home/user/qissa-keep/edu376")); ap.add_argument("--out", type=pathlib.Path); ap.add_argument("--no-page", action="store_true"); ap.add_argument("--selftest", action="store_true"); ap.add_argument("--marks"); ap.add_argument("--key")
    A = ap.parse_args()
    if A.marks: sys.exit(marks(A.marks, A.key))
    try:
        if A.selftest: sys.exit(selftest(A.keep))
        if not A.zip: ap.error("give the zip file")
        intake(A.zip, A.keep, A.out, not A.no_page)
    except Stop as e: print("!! " + str(e), file=sys.stderr); sys.exit(e.code)
