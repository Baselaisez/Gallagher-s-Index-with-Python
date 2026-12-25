# -*- coding: utf-8 -*-
"""edu_eval.py — (v376-LLM) the examiner of the educational language model. Every answer is read by a rule, never by another model.

  python3 tools/llm/edu_eval.py score   --panel edu_panel.jsonl --pred PRED.jsonl [--out REPORT.json]
  python3 tools/llm/edu_eval.py verdict --panel edu_panel.jsonl --before BASE.jsonl --after TUNED.jsonl [--out REPORT.json]     the Turkish verdict
  python3 tools/llm/edu_eval.py selftest --panel edu_panel.jsonl [--write FILE]        gold against itself, then answers spoilt on purpose

«right» of a row (the one number a task is judged by):
  irab   the app's own readers read the same office and the same case as in the authored line, and nothing contradicts it (iarab_eval.compare)
  why    the state it names is the word's state, and no role, governor or sign it names differs from the authored line's
  fix    an ending spoilt by the engine: the wrong word AND its right form are both named; a clean sentence: it says there is no mistake;
         a «common mistake» of the notes: the right wording is given letter for letter
  hint   it gives none of the answer away (role, state, sign), asks the course's question for THIS role where the course has one, and where the
         engine knows the governor it points at that word
  book   it names the state the book names (or, where the book names none, the book's own office word)
«wrong»: the answer states something the gold contradicts. right + wrong < 100: the rest says nothing that can be checked.
"""
import argparse, collections, json, math, os, pathlib, re, sys, unicodedata

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import iarab_eval as E  # noqa: E402

nfc = lambda s: unicodedata.normalize("NFC", str(s or ""))
rd = lambda p: [json.loads(l) for l in pathlib.Path(p).read_text(encoding="utf-8").splitlines() if l.strip()]
STATE = [("raf", r"merf[uû]|marf[uū]|\bref'|\braf[ʿ']|damme ile"), ("nasb", r"mans[uû]b|man[sṣ][uū]b|\bnasb|\bnaṣb"), ("jarr", r"mecr[uû]r|majr[uū]r|\bjarr\b(?! letter)|\bcerr?\b(?! harf)"), ("jazm", r"mecz[uû]m|majz[uū]m|\bcezm|\bjazm"), ("mabni", r"mebn[iî]|mabn[iī]|\bbuilt\b")]
SIGN = {"damme": "damma", "fetha": "fatha", "kesre": "kasra", "sükûn": "sukun", "vâv": "waw", "yâ": "ya", "elif": "alif", "ḍamma": "damma", "fatḥa": "fatha", "kasra": "kasra", "sukūn": "sukun", "wāw": "waw", "yāʾ": "ya", "alif": "alif"}
AR_STATE = [("raf", "مرفوع|رفع"), ("nasb", "منصوب|نصب"), ("jarr", "مجرور|جر |جر$|مخفوض|خفض|بالجر"), ("jazm", "مجزوم|جزم")]
bare = lambda s: re.sub("[أإآٱ]", "ا", re.sub("[\u064B-\u065F\u0670\u0640]", "", nfc(s))).replace("ى", "ي")


def first_state(t):
    best = None
    for k, p in STATE:
        m = re.search(p, t, re.I)
        if m and (best is None or m.start() < best[0]): best = (m.start(), k)
    return best and best[1]


def why_claims(p, form):
    """what an explanation claims: its state (the sentence «bu yüzden X olmalıdır / so it must be X» first, else the first state named), and in a ladder its role, governor and sign"""
    p = nfc(p); c = {}
    m = re.search(r"(bu yüzden|so it must be|mahallen|kelimesine tâbidir; o|, which is)\s+([^.;—]{3,40})", p); st = first_state(m.group(2)) if m else None
    c["state"] = st or first_state(p)
    if form == "ladder":
        c["role"] = p.split(":")[0].strip() if ":" in p[:90] else None
        m = re.search(r"(?:kılan|What makes it [^:«]{3,20}): «([^»]+)»", p); c["governor"] = m and m.group(1)
        m = re.search(r"alâmeti: ([^\s.]+)|sign of [^.]* is the ([^\s.]+)", p); c["sign"] = m and SIGN.get(m.group(1) or m.group(2))
    return c


def why(r, p):
    g, c = why_claims(r["output"], r["form"]), why_claims(p, r["form"]); g["state"] = g["state"] or r["gold"]["kase"] or None
    bad = [k for k in g if g[k] and c.get(k) and g[k] != c[k]]; need = [k for k in ("state", "role") if g.get(k)]
    return not bad and bool(p.strip()) and (all(c.get(k) for k in need) if need else E.norm(p) == E.norm(r["output"])), bad


def fix(r, p):
    g = r["gold"]; p = nfc(p); none = bool(re.search(r"yanlış yok|no mistake", p, re.I)); m = re.search(r"(?:Yanlış|Wrong): «(.+?)»\. (?:Doğrusu|Right): «(.+?)»\.", p)
    if not g["wrong"]: return none, ["false alarm"] if m and not none else []
    if none: return False, ["missed"]
    if not m: return False, []
    w, x = nfc(m.group(1)), nfc(m.group(2))
    if g.get("mistake"): return x == nfc(g["right"]), [] if x == nfc(g["right"]) else ["form"]
    bad = (["word"] if w != nfc(g["wrong"]) else []) + (["form"] if x != nfc(g["right"]) else [])
    return not bad, bad


def hint(r, p):
    import edu_sft as D
    g = r["gold"]; p = nfc(p); q = p.replace("«%s»" % nfc(g["gov"]), "") if g.get("gov") else p; bad = []
    if D.LEAK[r["lang"]].search(q) or D.LEAK_AR.search(bare(q)): bad.append("gives the answer away")
    named = re.findall(r"«([^»?]*[\u0621-\u064A][^»?]*)»", p)
    asked = re.findall(r"«([^»]*\?)»", p)
    if g.get("q") and asked and not set(map(nfc, asked)) <= set(map(nfc, g["q"])): bad.append("asks for another role")
    if g.get("q") and not asked: return False, bad
    if g["kind"] in ("amil", "tabi"):
        if named and nfc(g["gov"]) not in named: bad.append("points at another word")
        return not bad and bool(named), bad
    if named and g["kind"] in ("self", "manevi"): bad.append("points at another word")
    return not bad and len(p) > 20, bad


def book(r, p):
    g = r["gold"]; b = bare(p); st = next((k for k, q in AR_STATE if re.search(q, b)), None)
    if g["kase"] and st: return st == g["kase"], [] if st == g["kase"] else ["state"]
    if g["kase"]: return False, []
    ow = {w for w in bare(r["output"]).split() if len(w) > 3}; return bool(ow & set(b.split())), []


def irab(rows, preds):
    rep = E.compare([r for r in rows if r["id"] in preds], preds); hall = set(rep["_hall_ids"]); R = rep["_reads"]; out = {}
    for rid, (g, p) in R.items():
        silent = [k for k in ("role", "case") if E.fval(g, k) is not None and E.fval(p, k) is None] + (["cls"] if g.get("cls") != p.get("cls") else [])
        said = bool(preds[rid].strip()); out[rid] = (said and rid not in hall and not silent, ["contradicts"] if said and rid in hall else [])
    return out, {k: rep[k] for k in ("exact", "exact_bare", "hallucination", "role", "case", "sign", "gov")}


def score(panel, preds):
    res = {}; ir = [r for r in panel if r["task"] == "irab"]; extra = {}
    if any(r["id"] in preds for r in ir): got, extra = irab(ir, preds); res.update(got)
    for r in panel:
        if r["task"] == "irab" or r["id"] not in preds: continue
        res[r["id"]] = {"why": why, "fix": fix, "hint": hint, "book": book}[r["task"]](r, preds[r["id"]])
    T = {}
    for r in panel:
        if r["id"] not in res: continue
        for key in (r["task"], r["task"] + "/" + (r["form"] if r["task"] != "book" else "all")):
            t = T.setdefault(key, {"n": 0, "right": 0, "wrong": 0, "exact": 0, "why_wrong": collections.Counter()}); ok, bad = res[r["id"]]
            t["n"] += 1; t["right"] += bool(ok); t["wrong"] += bool(bad); t["exact"] += E.norm(preds[r["id"]]) == E.norm(r["output"]); t["why_wrong"].update(bad)
    return {"tasks": T, "irab_fields": extra, "_ok": {k: bool(v[0]) for k, v in res.items()}}


def show(rep, title):
    L = [title, "  %-15s %5s %8s %8s %8s   %s" % ("task", "n", "right", "wrong", "exact", "what is wrong")]
    for k, t in rep["tasks"].items(): L.append("  %-15s %5d %7.1f%% %7.1f%% %7.1f%%   %s" % (k, t["n"], 100 * t["right"] / t["n"], 100 * t["wrong"] / t["n"], 100 * t["exact"] / t["n"], dict(t["why_wrong"])))
    return "\n".join(L)


def sign_p(a, b, ids):
    """two-sided exact sign test on the rows where only one of the two is right"""
    x = sum(1 for i in ids if b[i] and not a[i]); y = sum(1 for i in ids if a[i] and not b[i]); n = x + y
    return x, y, 1.0 if not n else min(1.0, 2 * sum(math.comb(n, k) for k in range(max(x, y), n + 1)) / 2 ** n)


NAME = {"irab": "İ'râb satırı", "why": "Niçin böyle biter?", "fix": "Yanlışı bul", "hint": "İpucu", "book": "Klasik kitap ibaresi"}


# THE PASS BAR — fixed on 2026-12-23, before any model of this round was trained on a GPU; the notebook prints it before training. Do not move it after a result.
BAR = {"tasks": 4, "wrong": 20.0, "alarm": 10.0}
BAR_TR = ["GEÇME ŞARTI (eğitimden önce sabitlendi; dördü birden gerekir)", "  1. Beş görevin en az %d tanesi ÖĞRENDİ." % BAR["tasks"], "  2. İ'râb satırında hem kural motorundan hem kopyalama yönteminden belirgin biçimde iyi.",
          "  3. İ'râb satırlarında yanlış oranı en çok %%%d." % BAR["wrong"], "  4. Doğru cümleye «yanlış var» deme oranı en çok %%%d." % BAR["alarm"]]


def bar(out, A):
    """→ [(which, passed, what was measured)]; a figure that is missing does not pass"""
    n = sum(1 for t in NAME if (out.get(t) or {}).get("verdict") == "ÖĞRENDİ"); a, c = A["tasks"].get("irab"), A["tasks"].get("fix/clean"); w = 100 * a["wrong"] / a["n"] if a else None; f = 100 * (c["n"] - c["right"]) / c["n"] if c else None
    better = [bool(out.get(k) and out[k].get("better")) for k in ("vs_engine", "vs_copy")]
    return [(1, n >= BAR["tasks"], "%d görev" % n), (2, all(better), "motor: %s, kopya: %s" % tuple("iyi" if b else "iyi değil" for b in better)),
            (3, w is not None and w <= BAR["wrong"], "–" if w is None else "%%%.1f" % w), (4, f is not None and f <= BAR["alarm"], "–" if f is None else "%%%.1f" % f)]


def verdict(panel, before, after):
    B, A = score(panel, before), score(panel, after); eng = {r["id"]: r.get("engine_line") or "" for r in panel if r["task"] == "irab"}; G = score([r for r in panel if r["task"] == "irab"], eng)
    L = ["KARAR — model hiç görmediği hikâyelerden %d soruya cevap verdi." % len(A["_ok"]), "",
         "%-22s %6s %14s %14s %12s   %s" % ("Görev", "soru", "önce doğru", "sonra doğru", "sonra yanlış", "sonuç")]; good = 0; judged = 0; out = {}
    for t, nm in NAME.items():
        a, b = A["tasks"].get(t), B["tasks"].get(t)
        if not a or not b: continue
        ids = [r["id"] for r in panel if r["task"] == t and r["id"] in A["_ok"] and r["id"] in B["_ok"]]; up, down, p = sign_p(B["_ok"], A["_ok"], ids); judged += 1
        w = "ÖĞRENDİ" if up > down and p < .05 else "GERİLEDİ" if down > up and p < .05 else "BELLİ DEĞİL"; good += w == "ÖĞRENDİ"; out[t] = {"up": up, "down": down, "p": round(p, 5), "verdict": w}
        L.append("%-22s %6d %13.1f%% %13.1f%% %11.1f%%   %s" % (nm, a["n"], 100 * b["right"] / b["n"], 100 * a["right"] / a["n"], 100 * a["wrong"] / a["n"], w))
    fx = A["tasks"].get("fix/clean"); L.append("")
    if fx: L.append("Doğru cümleye «yanlış var» dedi: %d / %d. (Az olmalı.)" % (fx["n"] - fx["right"], fx["n"]))
    nn = {r["id"]: r.get("nn_line") or "" for r in panel if r["task"] == "irab"}; H = score([r for r in panel if r["task"] == "irab"], nn)
    a = A["tasks"].get("irab")
    for key, nm, Q in (("vs_engine", "Uygulamanın kural motoru", G), ("vs_copy", "«Aynı kelimenin eski satırını kopyala» yöntemi (yapay zekâsız)", H)):
        g = Q["tasks"].get("irab")
        if not g or not a: continue
        ids = [i for i in Q["_ok"] if i in A["_ok"]]; up, down, p = sign_p(Q["_ok"], A["_ok"], ids); out[key] = {"model": a["right"], "rival": g["right"], "n": g["n"], "p": round(p, 5), "better": up > down and p < .05}
        L.append("%s aynı i'râb sorularında: %.1f%% doğru; model: %.1f%% doğru. %s" % (nm, 100 * g["right"] / g["n"], 100 * a["right"] / a["n"], "Model daha iyi." if up > down and p < .05 else "Model daha KÖTÜ." if down > up and p < .05 else "Aradaki fark kesin değil."))
    K = bar(out, A); out["bar"] = {"limits": BAR, "results": K, "passed": all(k[1] for k in K)}
    L += [""] + BAR_TR + ["  → " + " · ".join("%d %s (%s)" % (i, "geçti" if ok else "KALDI", m) for i, ok, m in K), "GENEL: %s" % ("GEÇTİ" if out["bar"]["passed"] else "KALDI")]
    L += ["", "SONUÇ: %s" % ("Eğitim işe yaradı: %d görevin %d tanesini öğrendi." % (judged, good) if good >= max(1, judged - 1) else "Eğitim kısmen işe yaradı: %d görevin %d tanesini öğrendi." % (judged, good) if good else "Eğitim işe yaramadı."),
          "Bu model uygulamaya KONMAZ. Dosyayı geri gönderin; cümleler önce denetim programından, sonra hocanın gözünden geçer."]
    return "\n".join(L), {"before": B, "after": A, "engine": G, "copy": H, "tests": out}


SPOIL = [("merfû", "mansub"), ("mansub", "mecrûr"), ("mecrûr", "merfû"), ("meczûm", "merfû"), ("marfūʿ (rafʿ)", "manṣūb (naṣb)"), ("manṣūb (naṣb)", "majrūr (jarr)"), ("majrūr (jarr)", "marfūʿ (rafʿ)"), ("majzūm (jazm)", "marfūʿ (rafʿ)")]


def spoil(r):
    o = nfc(r["output"]); t = r["task"]
    if t == "irab": return next((c for c in (E.corrupt(o, k) for k in ("case", "role", "cls")) if c), None)
    if t == "why" and r["form"] == "ladder":
        for a, b in SPOIL:
            if a in o: return o.replace(a, b)
        return None
    if t == "why": return None
    if t == "fix": return ("Yanlış: «كَلِمَةٌ». Doğrusu: «كَلِمَةً»." if r["lang"] == "tr" else "Wrong: «كَلِمَةٌ». Right: «كَلِمَةً».") if r["form"] != "ending" else o.replace("«%s»" % nfc(r["gold"]["right"]), "«%s»" % nfc(r["gold"]["wrong"]))
    if t == "hint": return o + (" Bu kelime mef'ûldür." if r["lang"] == "tr" else " It is the object.")
    return {"raf": "منصوب", "nasb": "مجرور", "jarr": "مرفوع"}.get(r["gold"]["kase"])


def selftest(A):
    P = rd(A.panel); S = score(P, {r["id"]: r["output"] for r in P}); o = [show(S, "GOLD AGAINST ITSELF (must be right everywhere, wrong nowhere)")]
    bad = [i for i, v in S["_ok"].items() if not v]; o.append("  rows of the gold the examiner does NOT call right: %d %s" % (len(bad), bad[:6]))
    pr = {r["id"]: s for r in P for s in [spoil(r)] if s and E.norm(s) != E.norm(r["output"])}; X = score(P, pr); o += ["", show(X, "SPOILT ON PURPOSE (one claim turned round in each; must be right nowhere)")]
    o += ["", show(score(P, {r["id"]: "" for r in P}), "EMPTY ANSWERS (right nowhere, wrong nowhere)")]
    sh = {}; by = collections.defaultdict(list); [by[(r["task"], r["form"], r["lang"])].append(r) for r in P]
    for L in by.values():
        for a, b in zip(L, L[1:] + L[:1]): sh[a["id"]] = b["output"]
    o += ["", show(score(P, sh), "ANOTHER ROW'S ANSWER (what copying the form without reading the sentence earns)")]
    o += ["", show(score([r for r in P if r["task"] == "irab"], {r["id"]: r.get("engine_line") or "" for r in P if r["task"] == "irab"}), "THE APP'S RULE ENGINE on the panel's iʿrāb rows (Murib.line — the rival without a neural network)")]
    o += ["", show(score([r for r in P if r["task"] == "irab"], {r["id"]: r.get("nn_line") or "" for r in P if r["task"] == "irab"}), "COPYING THE SAME WORD'S LINE from a TRAIN story (else the engine's) — the second rival")]
    t = "\n".join(o); print(t)
    if A.write: pathlib.Path(A.write).write_text("v376-LLM — the examiner's proof (tools/llm/edu_eval.py selftest)\n\n" + t + "\n", encoding="utf-8")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    for n, k in (("score", ("pred",)), ("verdict", ("before", "after")), ("selftest", ())):
        s = sub.add_parser(n); s.add_argument("--panel", required=True); [s.add_argument("--" + x, required=True) for x in k]; s.add_argument("--out"); s.add_argument("--write")
    A = ap.parse_args()
    if A.cmd == "selftest": selftest(A); sys.exit(0)
    P = rd(A.panel); pr = lambda f: {d["id"]: d["pred"] for d in rd(f)}
    if A.cmd == "score": R = score(P, pr(A.pred)); print(show(R, os.path.basename(A.pred))); J = R
    else: t, J = verdict(P, pr(A.before), pr(A.after)); print(t); J["text"] = t
    if A.out: pathlib.Path(A.out).write_text(json.dumps(J, ensure_ascii=False, indent=1), encoding="utf-8")
