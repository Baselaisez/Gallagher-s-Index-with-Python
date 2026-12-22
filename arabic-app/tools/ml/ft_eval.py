# -*- coding: utf-8 -*-
"""ft_eval.py — (v371-M) the fine-tuned model AGAINST THE ENGINES, the way it would be used: the rule engines stay the authority.

  · where the engine is CERTAIN (tier «certain») it decides — the model is not asked;
  · where it is likely / open, the model RANKS THE ENGINE'S OWN CANDIDATES (its first choice and the other vowellings it offers) by the
    ending each one carries, and never puts a reading the engine did not offer; it leaves the first choice only when its preference
    is at least TAU stronger — a TAU per tier, chosen on DEV; «never» = that tier keeps the engine's first choice;
  · as a CHECKER it raises a flag where its own best ending (any of the eight) differs from the engine's first choice with
    probability ≥ THETA — the flag is scored against the gold: precision = flagged words the engine really had wrong, recall = the
    share of the engine's wrong words it flagged. THETA is chosen on the «likely» words (the tier whose answer is shown as it is).

  python3 -I tools/ml/ft_eval.py records --work WORK                       # WORK/engine_in_{dev,test}.jsonl for tools/ml/ft_engine.js --run
  python3 -I tools/ml/ft_eval.py dev  --work WORK --run RUN [--out DIR]    # every DEV part; chooses TAU and THETA on DEV → RUN/frozen.json
  python3 -I tools/ml/ft_eval.py dev  --work WORK --run RUN --pred-name pred_dev.int8.jsonl --use-frozen   # a quantised reader of the same run, DEV only
  python3 -I tools/ml/ft_eval.py test --work WORK --run RUN --final        # the owner's TEST records with the frozen choices — sums only
  python3 -I tools/ml/ft_eval.py engine --work WORK --split dev|test [--out F.txt]   # the ENGINE alone from a dump (no model): two pages side by side

(v372-FT) Round 2 adds, every choice on DEV and frozen in RUN/frozen.json before any TEST read (pre-registered R4, PROGRESS.md):
  · CALIBRATED probabilities: RUN/calib.json (tools/ml/ft_calib.py fit) scales each head's probabilities (--no-calib: the raw ones);
  · TAU_ROLE — the model's top role replaces the engine's on a word whose engine role is not «certain» when p(top) − p(engine's role)
    ≥ tau_role (p = 0 for a silent engine); grid 0 .1 .2 .3 .5 .7 .9 never; the best macro role accuracy over the DEV sources with
    gold roles; a tie → the larger tau;
  · TAU_WORD — the per-letter DIACRITIC head ranks the engine's WHOLE candidates (per tier open / likely): a candidate's posterior =
    softmax over the candidates of Σ_letters log p(its class, in the key space sukūn = no mark, dagger = fatḥa); the first choice is left
    when post(best) − post(first) ≥ tau_w; grid 0 .1 .2 .3 .5 .7 never; the best macro whole-word accuracy over the DEV sources; a tie →
    the larger tau. «Model alone (diac)» = each letter's best class, the word built from them;
  · CASE: the engine's case and the model alone, against the gold case;
  certain words are never touched — ending, whole word or role.
Needs: WORK/{dev,test}.jsonl + hosts.json (tools/ml/ft_data.py build), WORK/engine_{dev,test}.jsonl (ft_engine.js --run: the page of the
commit it was run on), RUN/pred_{dev,test}.jsonl (tools/ml/ft_train.py predict). No torch here.
THE TEST FIREWALL: `test` prints and writes aggregates only — no id, no word; it reads RUN/frozen.json (it refuses to choose
anything) and appends a line to RUN/test_reads.log each time it is run: the count of reads is part of the report.
"""
import argparse, collections, json, math, os, pathlib, sys, time

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "ml"))
import tashkil_common as C
import ft_data as D
import ft_calib as K

END = D.END_CLASSES; ROLE = D.ROLES
TAUS = [0.0, 0.1, 0.2, 0.3, 0.5, 0.7]; THETAS = [0.0, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.98]
TAUS_ROLE = [0.0, 0.1, 0.2, 0.3, 0.5, 0.7, 0.9]; TAUS_WORD = [0.0, 0.1, 0.2, 0.3, 0.5, 0.7]
DIAC = D.DIAC; DKEY = {"o": "-", "e": "a", "ae": "a", "Sae": "Sa"}; DKEYI = [DIAC.index(DKEY.get(c, c)) for c in DIAC]
_DMARKS = {v: "".join(sorted(k)) for k, v in D._DMAP.items()}


def normv(w):
    """a vowelled word for the whole-word comparison: the app's dress, no sukūn, the dagger alif as a fatḥa (tools/owner_sentences.js normV)"""
    w = D.clean(w)
    try: w = C.canon(w)
    except Exception: pass
    return C.nfc(w.replace(C.SU, "").replace(C.FA + C.DG, C.FA).replace(C.DG, C.FA))


def load(work, run, split, pred_name=None):
    work = pathlib.Path(work); rows = D.read_jsonl(work / (split + ".jsonl")); hosts = set(json.loads((work / "hosts.json").read_text(encoding="utf-8")))
    eng = {r["id"]: r for r in D.read_jsonl(work / ("engine_%s.jsonl" % split))}
    pf = pathlib.Path(run) / (pred_name or "pred_%s.jsonl" % split) if run else None
    pred = {r["id"]: r for r in D.read_jsonl(pf)} if pf and pf.exists() else {}
    T = {} if (not run or getattr(load, "no_calib", False)) else K.load_T(run)
    if T: pred = {k: K.calibrate_row(v, T) for k, v in pred.items()}
    load.T = T
    return rows, eng, pred, hosts


def diac_classes(v):
    """a vowelled word → its letters and the KEY class index of each (None where the marks are no class), in the app's dress"""
    v = D.clean(v)
    try: cv = C.canon(v)
    except Exception: return None, None
    L = C.per_letter(cv); out = []
    for c, m in L:
        k = D._DMAP.get(frozenset(m)) if len(set(m)) == len(m) else None
        out.append(DKEYI[DIAC.index(k)] if k else None)
    return "".join(c for c, _ in L), out


def cand_logp(w, c):
    """Σ_letters log p(the candidate's key class) under the diac head, or None (the candidate's letters are not the word's)"""
    pd = w["pd"]; letters, ks = diac_classes(c)
    if not pd or letters != w["bare"]: return None
    s = 0.0
    for j, k in enumerate(ks):
        if j >= len(pd) or not pd[j]: continue
        if k is None: return None
        s += math.log(max(1e-9, sum(p for i, p in enumerate(pd[j]) if DKEYI[i] == k)))
    return s


def diac_alone(w):
    """the word the diac head writes alone: each letter's best key class"""
    pd = w["pd"]
    if not pd: return None
    out = []
    for j, ch in enumerate(w["bare"]):
        if j < len(pd) and pd[j]:
            ks = [0.0] * len(DIAC)
            for i, p in enumerate(pd[j]): ks[DKEYI[i]] += p
            out.append(ch + _DMARKS[DIAC[max(range(len(ks)), key=lambda i: ks[i])]])
        else: out.append(ch)
    return C.nfc("".join(out))


def words_of(rows, eng, pred, hosts):
    """one record per word that can be judged: gold, the engine's candidates, the model's probabilities"""
    out = []; skip = collections.Counter()
    for r in rows:
        e = eng.get(r["id"]); p = pred.get(r["id"])
        if not e: skip["rows the engine dump lacks"] += 1; continue
        if len(e["words"]) != len(r["words"]) or any(D.fold(a["bare"]) != D.fold(b) for a, b in zip(e["words"], r["words"])): skip["rows the labs split differently (not judged)"] += 1; continue
        for i, w in enumerate(r["words"]):
            x = e["words"][i]; cands = [c for c in [x.get("out") or ""] + list(x.get("alts") or []) if c]
            ce = [D.end_class(c, hosts) for c in cands]
            out.append({"part": r["source"] + ((" · " + r["genre"]) if r.get("genre") and r["source"] in ("dev-side",) else ""), "src": r["source"], "gold": r["end"][i], "vow": r["vow"][i],
                        "cands": cands, "ce": ce, "tier": x.get("tier") or "none", "pe": (p["end"][i] if p and p.get("end") else None), "pr": (p["role"][i] if p and p.get("role") else None),
                        "grole": r["role"][i], "erole": x.get("role") or "", "eralts": x.get("roleAlts") or [], "rtier": x.get("roleTier") or "none",
                        "bare": D.bare(w), "pd": (p["diac"][i] if p and p.get("diac") else None), "pc": (p["case"][i] if p and p.get("case") else None),
                        "gcase": (r.get("case") or [None] * len(r["words"]))[i], "ecase": x.get("case") or ""})
    return out, skip


NEVER = 9.0   # a TAU no probability gap reaches: the tier keeps the engine's first choice


def rank(w, tau):
    """the ending the engine + model ranking gives, and the index of the candidate that carries it. tau = {"open": t, "likely": t}"""
    ce = w["ce"]
    if not ce: return None, -1
    if w["tier"] == "certain" or w["pe"] is None or ce[0] is None and all(c is None for c in ce): return ce[0], 0
    tau = tau.get(w["tier"], tau["open"]) if isinstance(tau, dict) else tau
    if tau >= NEVER: return ce[0], 0
    P = lambda c: w["pe"][END.index(c)] if c in END else -1.0
    best = 0
    for k in range(1, len(ce)):
        if ce[k] is not None and P(ce[k]) > P(ce[best]): best = k
    if best and P(ce[best]) - P(ce[0]) < tau: best = 0
    return ce[best], best


def rank_word(w, tau_w):
    """the index of the engine's candidate the diac head chooses (0 = the engine's first), tau_w = {"open": t, "likely": t}"""
    if w["tier"] == "certain" or not w["pd"] or len(w["cands"]) < 2: return 0
    t = tau_w.get(w["tier"], tau_w.get("open", NEVER)) if isinstance(tau_w, dict) else tau_w
    if t >= NEVER: return 0
    lp = [cand_logp(w, c) for c in w["cands"]]
    if lp[0] is None or all(x is None for x in lp[1:]): return 0
    m = max(x for x in lp if x is not None); ex = [math.exp(x - m) if x is not None else 0.0 for x in lp]; z = sum(ex); post = [e / z for e in ex]
    best = max(range(len(post)), key=lambda k: (post[k], -k))
    return best if best and post[best] - post[0] >= t else 0


def role_pick(w, tau_r):
    """the role the engine + model give: the engine's unless the model's top role is tau_r stronger (never on a certain engine role)"""
    e = w["erole"]
    if w["pr"] is None or w["rtier"] == "certain" or tau_r >= NEVER: return e
    m = ROLE[max(range(len(ROLE)), key=lambda j: w["pr"][j])]
    if m == e: return e
    pe = w["pr"][ROLE.index(e)] if e in ROLE else 0.0
    return m if w["pr"][ROLE.index(m)] - pe >= tau_r else e


def support(w):
    """(v373-ML) THE SUPPORT-ONLY RULE, as the app may apply a model («Which source decides», owner 2026-12-04): the engine's first choice is
    ALWAYS the one shown first; a word the engine marks CERTAIN is never touched; on a word the engine leaves undecided (likely, open) or on
    which it is silent, the model may OFFER one candidate beside it, named as the model's — for the ending and the whole word only a
    candidate the ENGINE itself offered (the model can never put a reading of its own), for the role the model's top role (the engine's
    role tier not certain, or no engine role). No threshold: every offer is counted, the useless ones too (an offer beside a right first).
    → {"end": index of the offered engine candidate or None, "word": index or None, "role": the offered role or None}"""
    o = {"end": None, "word": None, "role": None}
    ce = w["ce"]
    if ce and w["tier"] != "certain" and w["pe"] is not None:
        P = lambda c: w["pe"][END.index(c)] if c in END else -1.0
        b = max(range(len(ce)), key=lambda k: (P(ce[k]) if ce[k] is not None else -2.0, -k))
        if b and ce[b] is not None and ce[b] != ce[0]: o["end"] = b
    if w["cands"] and w["tier"] != "certain" and w["pd"] and len(w["cands"]) > 1:
        lp = [cand_logp(w, c) for c in w["cands"]]
        if any(x is not None for x in lp[1:]):
            b = max(range(len(lp)), key=lambda k: (lp[k] if lp[k] is not None else -1e18, -k))
            if b and lp[b] is not None and normv(w["cands"][b]) != normv(w["cands"][0]): o["word"] = b
    if w["pr"] is not None and w["rtier"] != "certain":
        m = ROLE[max(range(len(ROLE)), key=lambda j: w["pr"][j])]
        if m != w["erole"]: o["role"] = m
    return o


def score(W, tau, theta, tau_r=NEVER, tau_w=NEVER):
    """sums over a list of words → dict"""
    s = collections.Counter()
    for w in W:
        g = w["gold"]
        if g is None: continue
        ce = w["ce"]; e0 = ce[0] if ce else None; t = w["tier"]; s["n"] += 1; s["n:" + t] += 1
        s["eng"] += e0 == g; s["eng:" + t] += e0 == g
        s["offered"] += g in ce; s["offered:" + t] += g in ce
        c, k = rank(w, tau); s["rank"] += c == g; s["rank:" + t] += c == g
        so = support(w); oe = so["end"]   # (v373-ML) the support-only rule: the first stays the engine's, the model offers
        if oe is not None:
            s["sup end offers"] += 1; s["sup end offer right"] += ce[oe] == g; s["sup end offer beside right"] += e0 == g
            s["sup audit certain touched"] += t == "certain"; s["sup audit outside the engine's offers"] += not (0 <= oe < len(ce))
        s["sup end first or offer"] += e0 == g or (oe is not None and ce[oe] == g)
        if k > 0: s["moved"] += 1; s["moved right→wrong"] += (e0 == g); s["moved wrong→right"] += (c == g)
        if w["pe"] is not None:
            m = max(range(len(END)), key=lambda j: w["pe"][j]); s["model alone"] += END[m] == g; s["model alone:" + t] += END[m] == g
            wrong = e0 != g; flag = END[m] != e0 and w["pe"][m] >= theta
            for tt in ("all", t):
                s["chk n:" + tt] += 1; s["chk wrong:" + tt] += wrong; s["chk flag:" + tt] += flag; s["chk hit:" + tt] += flag and wrong
        # the whole word: the candidate that carries the chosen ending against the gold's vowelling (where the source wrote the whole word)
        if w["vow"] and w["cands"]:
            gv = normv(w["vow"]); s["word n"] += 1; s["word eng"] += normv(w["cands"][0]) == gv; s["word rank"] += normv(w["cands"][max(k, 0)]) == gv
            s["word offered"] += any(normv(c) == gv for c in w["cands"])
            if w["pd"]:
                kw = rank_word(w, tau_w); s["word diac n"] += 1; s["word diac rank"] += normv(w["cands"][kw]) == gv; s["word diac moved"] += kw > 0
                al = diac_alone(w); s["word diac alone"] += bool(al) and normv(al) == gv
                s["word diac eng"] += normv(w["cands"][0]) == gv
                ow = so["word"]; first_ok = normv(w["cands"][0]) == gv
                s["sup word first or offer"] += first_ok or (ow is not None and normv(w["cands"][ow]) == gv)
                if ow is not None: s["sup word offers"] += 1; s["sup word offer right"] += normv(w["cands"][ow]) == gv; s["sup word offer beside right"] += first_ok; s["sup audit certain touched"] += t == "certain"
    # ── the role head (a first figure: the engine's first role, the model alone, the model ranking the engine's own roles)
    for w in W:
        g = w["grole"]
        if g is None or g not in ROLE: continue
        s["role n"] += 1; e = w["erole"]; s["role eng"] += e == g; s["role eng silent"] += not e
        s["role offered"] += g in [c for c in [e] + list(w["eralts"]) if c in ROLE]   # (v373-ML) the engine's ceiling, counted on every word (was: only where the model read it)
        orl = support(w)["role"]; s["sup role first or offer"] += e == g or orl == g
        if orl is not None: s["sup role offers"] += 1; s["sup role offer right"] += orl == g; s["sup role offer beside right"] += e == g; s["sup audit certain touched"] += w["rtier"] == "certain"
        pick = e   # (v373-ML) the combinations count every word; where the model did not read the word they are the engine's answer
        if w["pr"] is not None:
            m = ROLE[max(range(len(ROLE)), key=lambda j: w["pr"][j])]; s["role model alone"] += m == g
            cs = [c for c in [e] + list(w["eralts"]) if c in ROLE]
            if cs and w["rtier"] != "certain": pick = max(cs, key=lambda c: (w["pr"][ROLE.index(c)], -cs.index(c)))
        s["role rank"] += pick == g
        s["role overrule"] += role_pick(w, tau_r) == g; s["role overruled"] += role_pick(w, tau_r) != e
    # ── the case head (v372): the engine's case and the model alone
    for w in W:
        g = w["gcase"]
        if g not in D.CASES: continue
        s["case n"] += 1; s["case eng"] += w["ecase"] == g
        if w["pc"] is not None: s["case model alone"] += D.CASES[max(range(len(D.CASES)), key=lambda j: w["pc"][j])] == g
    return s


def pct(a, b): return "%5.2f %% (%d / %d)" % (100.0 * a / b, a, b) if b else "—"


def sign_p(b, c):
    """exact two-sided sign test (McNemar) on the words the ranking moved: b wrong→right, c right→wrong"""
    import math
    n = b + c
    if not n: return 1.0
    k = min(b, c); from fractions import Fraction; return min(1.0, float(Fraction(2 * sum(math.comb(n, i) for i in range(k + 1)), 2 ** n)))


def lines_for(name, s, theta):
    L = ["%s — %d words with a written ending" % (name, s["n"])]
    if not s["n"]: return L
    L.append("   ending, all words        engine first %s · engine + ranking %s · right or offered %s · model alone %s" % (pct(s["eng"], s["n"]), pct(s["rank"], s["n"]), pct(s["offered"], s["n"]), pct(s["model alone"], s["n"])))
    for t in ("certain", "likely", "open", "none"):
        n = s["n:" + t]
        if n: L.append("     tier %-8s %6d      engine first %s · engine + ranking %s · offered %s · model alone %s" % (t, n, pct(s["eng:" + t], n), pct(s["rank:" + t], n), pct(s["offered:" + t], n), pct(s["model alone:" + t], n)))
    L.append("   ranking moved %d words off the engine's first choice: wrong→right %d, right→wrong %d (net %+d; exact sign test p = %.2g)" % (s["moved"], s["moved wrong→right"], s["moved right→wrong"], s["moved wrong→right"] - s["moved right→wrong"], sign_p(s["moved wrong→right"], s["moved right→wrong"])))
    if s["word n"]: L.append("   whole word (%d written whole)   engine first %s · engine + ranking %s · right or offered %s" % (s["word n"], pct(s["word eng"], s["word n"]), pct(s["word rank"], s["word n"]), pct(s["word offered"], s["word n"])))
    for tt in ("all", "likely", "open", "certain"):
        n = s["chk n:" + tt]
        if n: L.append("   checker θ=%.2f, tier %-7s  engine wrong %d of %d · flags %d · precision %s · recall %s" % (theta, tt, s["chk wrong:" + tt], n, s["chk flag:" + tt], pct(s["chk hit:" + tt], s["chk flag:" + tt]), pct(s["chk hit:" + tt], s["chk wrong:" + tt])))
    if s["word diac n"]: L.append("   whole word by the DIAC head (%d)   engine first %s · diac ranking the engine's candidates %s (moved %d) · diac alone %s" % (s["word diac n"], pct(s["word diac eng"], s["word diac n"]), pct(s["word diac rank"], s["word diac n"]), s["word diac moved"], pct(s["word diac alone"], s["word diac n"])))
    if s["role n"] and "role overrule" in s: L.append("   role, the model may overrule (tau_role)   %s (overruled %d)" % (pct(s["role overrule"], s["role n"]), s["role overruled"]))
    if s["case n"]: L.append("   case (%d words with a gold case)   engine %s · model alone %s" % (s["case n"], pct(s["case eng"], s["case n"]), pct(s["case model alone"], s["case n"])))
    if s["n"] and "sup end first or offer" in s:
        L.append("   SUPPORT-ONLY (the app's rule: the engine's first stays first; the model offers one engine candidate beside a likely / open word)")
        L.append("      ending      first (= the engine's) %s · first or the model's offer %s · offers %d, right %d, beside a right first %d" % (pct(s["eng"], s["n"]), pct(s["sup end first or offer"], s["n"]), s["sup end offers"], s["sup end offer right"], s["sup end offer beside right"]))
        if s["word diac n"]: L.append("      whole word  first %s · first or the model's offer %s · offers %d, right %d, beside a right first %d" % (pct(s["word diac eng"], s["word diac n"]), pct(s["sup word first or offer"], s["word diac n"]), s["sup word offers"], s["sup word offer right"], s["sup word offer beside right"]))
        if s["role n"]: L.append("      role        first %s · first or the model's offer %s · offers %d, right %d, beside a right first %d" % (pct(s["role eng"], s["role n"]), pct(s["sup role first or offer"], s["role n"]), s["sup role offers"], s["sup role offer right"], s["sup role offer beside right"]))
        L.append("      audit: certain words touched %d · readings outside the engine's offers %d (both must be 0)" % (s["sup audit certain touched"], s["sup audit outside the engine's offers"]))
    if s["role n"]: L.append("   role (%d words with a gold role)   engine first %s (silent %d) · engine + ranking %s · right or offered %s · model alone %s" % (s["role n"], pct(s["role eng"], s["role n"]), s["role eng silent"], pct(s["role rank"], s["role n"]), pct(s["role offered"], s["role n"]), pct(s["role model alone"], s["role n"])))
    return L


def cmd_records(A):
    work = pathlib.Path(A.work)
    for n in ("dev", "test"):
        if not (work / (n + ".jsonl")).exists(): print("no WORK/%s.jsonl — skipped" % n); continue
        with open(work / ("engine_in_%s.jsonl" % n), "w", encoding="utf-8") as o:
            for r in D.read_jsonl(work / (n + ".jsonl")): o.write(json.dumps({"id": r["id"], "arabic": r.get("text") or " ".join(r["words"])}, ensure_ascii=False) + "\n")
    print("records written: WORK/engine_in_dev.jsonl, WORK/engine_in_test.jsonl")


def cmd_engine(A):
    """the ENGINE alone on a split, from an engine dump (no model, no row shown): to set two pages side by side. Rows the dump lacks are counted, not judged."""
    rows, eng, _, hosts = load(A.work, None, A.split); W, skip = words_of(rows, eng, {}, hosts); G = collections.defaultdict(list)
    for r in rows:
        if r["id"] in eng: G[r["source"] if A.split == "dev" else (r.get("genre") or r["source"])].append(r)
    L = ["v371-M — the ENGINE ALONE on «%s» of %s, dump %s (%s)" % (A.split, os.path.basename(os.path.normpath(A.work)), "engine_%s.jsonl" % A.split, time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime())),
         "rows %d, in the dump %d, words judged %d, %s" % (len(rows), sum(len(v) for v in G.values()), len(W), dict(skip) or "every row of the dump aligned"), ""]
    res = {}
    for name, rs in [("ALL of the split", [r for v in G.values() for r in v])] + sorted(G.items()):
        ws, _ = words_of(rs, eng, {}, hosts); s = score(ws, NEVER, 1.0); res[name] = dict(s)
        L.append("%s — %d records, %d words with a written ending" % (name, len(rs), s["n"]))
        if not s["n"]: continue
        L.append("   ending: engine first %s · right or offered %s" % (pct(s["eng"], s["n"]), pct(s["offered"], s["n"])))
        for t in ("certain", "likely", "open", "none"):
            if s["n:" + t]: L.append("     tier %-8s %6d   engine first %s · offered %s" % (t, s["n:" + t], pct(s["eng:" + t], s["n:" + t]), pct(s["offered:" + t], s["n:" + t])))
        if s["word n"]: L.append("   whole word: engine first %s · right or offered %s" % (pct(s["word eng"], s["word n"]), pct(s["word offered"], s["word n"])))
        if s["role n"]: L.append("   role: engine first %s (silent %d) · right or offered %s" % (pct(s["role eng"], s["role n"]), s["role eng silent"], pct(sum(1 for w in ws if w["grole"] in ROLE and w["grole"] in [w["erole"]] + list(w["eralts"])), s["role n"])))
    if A.out: pathlib.Path(A.out).write_text("\n".join(L) + "\n", encoding="utf-8"); pathlib.Path(A.out).with_suffix(".json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
    print("\n".join(L))


def compare_table(res):
    """(v373-ML) THE MODEL AGAINST THE ENGINES, one line a DEV source and head: the engine's first choice, the model alone, the
    pre-registered R4 combination (the model re-ranks the engine's candidates on likely / open words), the support-only rule (the engine's
    first stays first; «+ offer» = right first or right model offer), and what the engine offers at all (the ceiling of any ranking)."""
    P = lambda a, b: ("%6.2f" % (100.0 * a / b)) if b else "     —"
    L = ["── THE MODEL AGAINST THE ENGINES ON DEV (per cent of the words judged; R4 = the pre-registered ranking; support = the app's rule)",
         "   %-20s %-6s %7s  %6s %6s %6s %6s %6s" % ("source", "head", "n", "engine", "model", "R4", "+offer", "ceil.")]
    for name, s in res.items():
        nm = [name]; first = lambda: nm.pop() if nm else ""
        if s.get("n"): L.append("   %-20s %-6s %7d  %s %s %s %s %s" % (first(), "ending", s.get("n", 0), P(s.get("eng", 0), s.get("n", 0)), P(s.get("model alone", 0), s.get("n", 0)), P(s.get("rank", 0), s.get("n", 0)), P(s.get("sup end first or offer", 0), s.get("n", 0)), P(s.get("offered", 0), s.get("n", 0))))
        n = s.get("word diac n", 0)
        if n: L.append("   %-20s %-6s %7d  %s %s %s %s %s" % (first(), "word", n, P(s.get("word diac eng", 0), n), P(s.get("word diac alone", 0), n), P(s.get("word diac rank", 0), n), P(s.get("sup word first or offer", 0), n), P(s.get("word offered", 0), s.get("word n", 0))))
        n = s.get("role n", 0)
        if n: L.append("   %-20s %-6s %7d  %s %s %s %s %s" % (first(), "role", n, P(s.get("role eng", 0), n), P(s.get("role model alone", 0), n), P(s.get("role overrule", 0), n), P(s.get("sup role first or offer", 0), n), P(s.get("role offered", 0), n)))
        n = s.get("case n", 0)
        if n: L.append("   %-20s %-6s %7d  %s %s %s %s %s" % (first(), "case", n, P(s.get("case eng", 0), n), P(s.get("case model alone", 0), n), "     —", "     —", "     —"))
    bad = sum(s.get("sup audit certain touched", 0) + s.get("sup audit outside the engine's offers", 0) for s in res.values())
    L.append("   support-only audit over every source: %d certain words touched or readings put outside the engine's offers (must be 0)" % bad)
    compare_table.bad = bad
    return L


def by_part(W):
    P = collections.defaultdict(list)
    for w in W: P[w["part"]].append(w)
    return P


def cmd_dev(A):
    rows, eng, pred, hosts = load(A.work, A.run, "dev", A.pred_name); W, skip = words_of(rows, eng, pred, hosts); P = by_part(W); srcs = collections.defaultdict(list)
    for w in W: srcs[w["src"]].append(w)
    L = ["v371-M — DEV: the engine alone against engine + model ranking, and the model as a checker (%s)" % time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime()),
         "run: %s" % A.run, "rows %d, words judged %d, %s" % (len(rows), len(W), dict(skip) or "every row aligned"), ""]
    # ── the choices, on DEV only (each the best MACRO figure over the four DEV sources, so that each register counts once):
    #    TAU per tier = the ending accuracy of the ranking on that tier's words (NEVER = the tier keeps the engine's first choice);
    #    THETA = the F1 of the flags on LIKELY words (design B: the model's disagreement with a «likely» engine answer raises a flag)
    macro = lambda f: sum(f(ws) for ws in srcs.values()) / len(srcs)
    def acc(ws, tier, t):
        s = score([w for w in ws if w["tier"] == tier], {"open": t, "likely": t}, 1.0); return s["rank"] / max(1, s["n"])
    def f1(ws, th):
        s = score(ws, NEVER, th); hit = s["chk hit:likely"]; fl = s["chk flag:likely"]; wr = s["chk wrong:likely"]
        p = hit / fl if fl else 0.0; r = hit / wr if wr else 0.0; return 2 * p * r / (p + r) if p + r else 0.0
    tau = {}; ta = {}
    for tier in ("open", "likely"):
        ta[tier] = {t: macro(lambda ws: acc(ws, tier, t)) for t in TAUS + [NEVER]}; tau[tier] = max(TAUS + [NEVER], key=lambda t: (ta[tier][t], t))
    tf = {t: macro(lambda ws: f1(ws, t)) for t in THETAS}; theta = max(THETAS, key=lambda t: (tf[t], t))
    # (v372 R4) TAU_ROLE over the DEV sources with gold roles; TAU_WORD per tier over the DEV sources with whole words and diac predictions
    rsrc = {k: ws for k, ws in srcs.items() if any(w["grole"] in ROLE and w["pr"] is not None for w in ws)}
    def racc(ws, t): s = score(ws, NEVER, 1.0, tau_r=t); return s["role overrule"] / max(1, s["role n"])
    tr = {t: (sum(racc(ws, t) for ws in rsrc.values()) / len(rsrc) if rsrc else 0.0) for t in TAUS_ROLE + [NEVER]}
    tau_r = max(TAUS_ROLE + [NEVER], key=lambda t: (tr[t], t)) if rsrc else NEVER
    wsrc = {k: ws for k, ws in srcs.items() if any(w["pd"] and w["vow"] for w in ws)}
    def wacc(ws, tier, t): s = score([w for w in ws if w["tier"] == tier], NEVER, 1.0, tau_w={"open": t, "likely": t}); return s["word diac rank"] / max(1, s["word diac n"])
    tw = {}; tau_w = {}
    for tier in ("open", "likely"):
        tw[tier] = {t: (sum(wacc(ws, tier, t) for ws in wsrc.values()) / len(wsrc) if wsrc else 0.0) for t in TAUS_WORD + [NEVER]}
        tau_w[tier] = max(TAUS_WORD + [NEVER], key=lambda t: (tw[tier][t], t)) if wsrc else NEVER
    if A.use_frozen:   # another reader of the same run (a quantised file, a student): scored with the choices already frozen, which stay as they are
        Fz = json.loads((pathlib.Path(A.run) / "frozen.json").read_text()); tau, theta = Fz["tau"], Fz["theta"]; tau_r = Fz.get("tau_role", NEVER); tau_w = Fz.get("tau_word", {"open": NEVER, "likely": NEVER})
        L.append("(scored with the run's FROZEN choices — tau %s, theta %.2f, tau_role %s, tau_word %s; the lines below show what this reader would have chosen, for information)" % (json.dumps(tau), theta, tau_r, json.dumps(tau_w)))
    L += ["TAU — how much stronger the model's preference must be to leave the engine's first choice (macro ending accuracy of the tier over the DEV sources; «never» = the tier keeps the engine's choice):"]
    for tier in ("open", "likely"): L.append("   %-6s " % tier + "  ".join(("τ=%.1f" % t if t < NEVER else "never") + " %.4f" % ta[tier][t] for t in TAUS + [NEVER]) + "   → chosen " + ("τ = %.1f" % tau[tier] if tau[tier] < NEVER else "NEVER (the model does not re-rank this tier)"))
    L += ["THETA — the checker's threshold (macro F1 of the flags on LIKELY words):", "   " + "  ".join("θ=%.2f %.3f" % (t, tf[t]) for t in THETAS) + "   → chosen θ = %.2f" % theta]
    nv = lambda t: ("%.1f" % t) if t < NEVER else "never"
    L += ["TAU_ROLE — the model's role replaces a non-certain engine role (macro role accuracy over %s):" % ", ".join(sorted(rsrc)) if rsrc else "TAU_ROLE — no DEV source with gold roles and role predictions: never",
          "   " + "  ".join("τr=%s %.4f" % (nv(t), tr[t]) for t in TAUS_ROLE + [NEVER]) + "   → chosen %s" % nv(tau_r)]
    for tier in ("open", "likely"):
        if wsrc: L.append("TAU_WORD %-6s (the diac head ranks the engine's whole candidates; macro whole-word accuracy) " % tier + "  ".join("τw=%s %.4f" % (nv(t), tw[tier][t]) for t in TAUS_WORD + [NEVER]) + "   → chosen %s" % nv(tau_w[tier]))
    L += ["calibration: %s" % (json.dumps(load.T) if load.T else "none (raw probabilities)"), ""]
    res = {}
    for name in sorted(srcs): s = score(srcs[name], tau, theta, tau_r, tau_w); res[name] = dict(s); L += lines_for(name, s, theta) + [""]
    L += compare_table(res) + [""]
    L.append("── dev-side by genre");
    for name in sorted(P):
        if name.startswith("dev-side ·"): s = score(P[name], tau, theta, tau_r, tau_w); res[name] = dict(s); L += lines_for(name, s, theta)[:2]
    L += ["", "── the checker at every θ, all DEV sources pooled, by the engine's tier (flags · precision = flagged words the engine had wrong · recall = the engine's wrong words flagged)"]
    for tt in ("likely", "open", "certain"):
        for th in THETAS:
            s = score(W, tau, th)
            L.append("   %-7s θ=%.2f  engine wrong %5d of %6d · flags %5d · precision %s · recall %s" % (tt, th, s["chk wrong:" + tt], s["chk n:" + tt], s["chk flag:" + tt], pct(s["chk hit:" + tt], s["chk flag:" + tt]), pct(s["chk hit:" + tt], s["chk wrong:" + tt])))
    out = pathlib.Path(A.out or A.run); out.mkdir(parents=True, exist_ok=True)
    if pred and not A.use_frozen and not A.pred_name: (pathlib.Path(A.run) / "frozen.json").write_text(json.dumps({"tau": tau, "theta": theta, "tau_role": tau_r, "tau_word": tau_w, "calibration": load.T, "chosen_on": "DEV (macro over the DEV sources; v372 R4)", "made": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}))
    tag = "" if not A.pred_name else "." + A.pred_name.replace("pred_dev.", "").replace(".jsonl", "")
    (out / ("eval_dev%s.txt" % tag)).write_text("\n".join(L) + "\n", encoding="utf-8"); (out / ("eval_dev%s.json" % tag)).write_text(json.dumps({"tau": tau, "theta": theta, "tau_role": tau_r, "tau_word": tau_w, "taus": ta, "thetas": tf, "taus_role": {str(k): v for k, v in tr.items()}, "taus_word": {k: {str(a): b for a, b in v.items()} for k, v in tw.items()}, "calibration": load.T, "parts": res}, ensure_ascii=False, indent=1))
    print("\n".join(L))
    if getattr(compare_table, "bad", 0): print("!! the support-only audit failed: a certain word was touched or a reading put that the engine did not offer"); sys.exit(3)
    if A.rows:   # DEV rows may be read (never the test's)
        with open(A.rows, "w", encoding="utf-8") as o:
            for w in W: o.write(json.dumps({k: w[k] for k in ("part", "gold", "vow", "cands", "ce", "tier")} | {"rank": rank(w, tau)[0], "model": (END[max(range(len(END)), key=lambda j: w["pe"][j])] if w["pe"] else None)}, ensure_ascii=False) + "\n")


def cmd_test(A):
    if not A.final: print("the TEST records are read once, at the end: pass --final (and say so in the report)"); sys.exit(2)
    fz = pathlib.Path(A.run) / "frozen.json"
    if not fz.exists(): print("no RUN/frozen.json — run `dev` first: nothing is chosen on the test"); sys.exit(2)
    F = json.loads(fz.read_text()); tau, theta = F["tau"], F["theta"]; tau_r = F.get("tau_role", NEVER); tau_w = F.get("tau_word", {"open": NEVER, "likely": NEVER})
    if F.get("calibration") is not None and F.get("calibration") != K.load_T(A.run): print("!! RUN/calib.json changed after the choices were frozen"); sys.exit(2)
    rows, eng, pred, hosts = load(A.work, A.run, "test"); W, skip = words_of(rows, eng, pred, hosts)
    if not pred: print("no RUN/pred_test.jsonl"); sys.exit(2)
    logf = pathlib.Path(A.run) / "test_reads.log"; n = (len(logf.read_text().splitlines()) if logf.exists() else 0) + 1
    with open(logf, "a") as o: o.write("%s read %d\n" % (time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), n))
    L = ["v371-M — the owner's TEST records (read %d of this run; τ = %s and θ = %.2f frozen on DEV; sums only)" % (n, json.dumps(tau), theta), "run: %s" % A.run,
         "records %d, words judged %d, not judged: %s" % (len(rows), len(W), dict(skip) or "none"), ""]
    res = {}
    s = score(W, tau, theta, tau_r, tau_w); res["owner-test (both batches)"] = dict(s); L += lines_for("owner-test (both batches)", s, theta) + [""]
    gs = collections.defaultdict(list)
    for r in rows: gs[r.get("genre") or ""].append(r["id"])
    for g, ids in sorted(gs.items()):
        ids = set(ids); sub_rows = [r for r in rows if r["id"] in ids]; ws, _ = words_of(sub_rows, eng, pred, hosts); s = score(ws, tau, theta, tau_r, tau_w); res[g] = dict(s); L += lines_for(g, s, theta) + [""]
    out = pathlib.Path(A.out or A.run); (out / "eval_test.txt").write_text("\n".join(L) + "\n", encoding="utf-8"); (out / "eval_test.json").write_text(json.dumps({"tau": tau, "theta": theta, "read": n, "parts": res}, ensure_ascii=False, indent=1))
    print("\n".join(L))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["records", "dev", "test", "engine"]); ap.add_argument("--work", required=True); ap.add_argument("--run"); ap.add_argument("--out"); ap.add_argument("--split", choices=["dev", "test"], default="dev")
    ap.add_argument("--rows", help="dev only: one line per judged word (for reading the DEV errors)"); ap.add_argument("--final", action="store_true")
    ap.add_argument("--pred-name", help="dev only: another prediction file of the run (RUN/pred_dev.<variant>.jsonl from ft_export.py --pred-dev)"); ap.add_argument("--use-frozen", action="store_true", help="dev only: score with RUN/frozen.json as it stands")
    ap.add_argument("--no-calib", action="store_true", help="read the raw probabilities (RUN/calib.json not applied)")
    A = ap.parse_args(); load.no_calib = A.no_calib
    if A.cmd == "test" and (A.rows or A.pred_name or A.use_frozen): print("the test takes no option but --final: its rows are never written and it is read with the run's own predictions"); sys.exit(2)
    if A.pred_name and not A.use_frozen: print("--pred-name goes with --use-frozen (the run's choices are made once, on its own predictions)"); sys.exit(2)
    {"records": cmd_records, "dev": cmd_dev, "test": cmd_test, "engine": cmd_engine}[A.cmd](A)
