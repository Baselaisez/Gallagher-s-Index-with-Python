# -*- coding: utf-8 -*-
"""iarab_eval.py — (v372-LLM) the evaluator of the iʿrāb-line model. A generated line is read with the APP'S OWN line readers
(tools/llm/line_readers.js: Yaqin369.read, CaseEngine.humanCase, SignEngine.authored, AmilEngine.word — proven equal to the page by
`node tools/llm/iarab_read.js --parity`) into (class, role, case, sign, governor) and compared with the authored line's reading.

  python3 tools/llm/iarab_eval.py score    --gold WORK/iarab_dev.jsonl --pred PRED.jsonl [--out REPORT.json] [--final]
  python3 tools/llm/iarab_eval.py selftest --gold WORK/iarab_dev.jsonl [--write research/llm/iarab-eval-proof-v372.txt]
  python3 tools/llm/iarab_eval.py rules    --gold WORK/rules_dev.jsonl --pred PRED.jsonl           (task B: exact and word overlap only)
PRED.jsonl: {"id": <row id>, "pred": "<generated line>"} per row. A gold file named *_test.jsonl is read only with --final, and every
such read is logged in the gold file's folder (test_reads.log) — the held-out stories are read once, at the end.

The measures (every one over the rows where the AUTHORED line makes the claim):
  exact        the generated line equals the authored one (NFC, spaces and the final full stop normalised)
  exact_bare   … with the vowel marks removed (a line that differs only in a vowel)
  class / role / case / sign / governor   the reader's answer on the generated line equals its answer on the authored line
  hallucination  a generated line that CONTRADICTS the authored one: on at least one field both lines make a claim and the claims differ
                 (class, role, case, the sign's case or letter, the governor's kind or word). A field the generated line leaves silent is
                 «missing», not a hallucination; a claim where the authored line is silent is «unsupported» (counted apart).
"""
import argparse, collections, json, os, pathlib, re, subprocess, sys, tempfile, unicodedata

HERE = pathlib.Path(__file__).resolve().parent
_MARKS = re.compile("[\u064B-\u065F\u0670]")
FIELDS = ("cls", "role", "case", "sign", "gov", "clause")


def norm(s):
    s = unicodedata.normalize("NFC", str(s or "")).replace("\u0640", "")
    s = re.sub(r"\s+", " ", s).strip()
    return re.sub(r"[.\s]+$", "", s)


def bare(s): return _MARKS.sub("", norm(s))


def read_jsonl(p): return [json.loads(l) for l in pathlib.Path(p).read_text(encoding="utf-8").splitlines() if l.strip()]


def read_lines(items):
    """items: [{line, sentence: [{full, ar}], i}] → the app's readers on each line (node, module only)"""
    with tempfile.TemporaryDirectory() as d:
        a, b = os.path.join(d, "in.json"), os.path.join(d, "out.json")
        pathlib.Path(a).write_text(json.dumps(items, ensure_ascii=False), encoding="utf-8")
        r = subprocess.run(["node", str(HERE / "iarab_read.js"), "--read", a, "--out", b], capture_output=True, text=True)
        if r.returncode: sys.exit("!! iarab_read.js --read failed: " + r.stderr[-500:])
        return json.loads(pathlib.Path(b).read_text(encoding="utf-8"))


def sentence_of(row, gold_lines):
    """the row's sentence with every OTHER word's authored line (what the governor reader needs) — from the gold rows of that sentence"""
    sid = row["id"].split("#")[0]; L = gold_lines.get(sid, {})
    return [{"full": w["full"], "ar": L.get(j, "")} for j, w in enumerate(row["words"])]


def fval(c, k):
    """a field's claim, or None for silence"""
    if not c: return None
    v = c.get(k)
    if k == "sign": return (v["kase"], v["sign"]) if v else None
    if k == "gov": return (v["kind"], v.get("amil")) if v and v.get("kind") else None
    if k == "case": return (v, c.get("mahall") or "") if v else None   # a built word's place («فِي مَحَلِّ نَصْبٍ») is part of its case claim
    if k == "clause":   # every clause read by the same readers, keyed by its subject: {key: (role, case, place, sign)} — claims only
        d = {}
        for x in c.get("clauses") or []:
            t = (x.get("role") or "", x.get("case") or "", x.get("mahall") or "", x.get("sign") or "")
            if any(t) and x.get("k") and x["k"] not in d: d[x["k"]] = t
        return d or None
    return v or None


def same(k, gv, pv):
    """agree / contradict for one field; for «clause»: every subject both lines name must agree on every part both lines state"""
    if k != "clause": return gv == pv
    for key in set(gv) & set(pv):
        if any(a and b and a != b for a, b in zip(gv[key], pv[key])): return False
    return True


def compare(gold_rows, preds, gold_claims=None):
    """→ the report dict; preds: {id: line}. gold claims are re-read here unless given (the same readers, the same context)"""
    GL = collections.defaultdict(dict)
    for r in gold_rows:
        GL[r["id"].split("#")[0]][r["i"]] = r["output"]
        for k, v in (r.get("ctx") or {}).items(): GL[r["id"].split("#")[0]][int(k)] = v   # (v376-LLM) a panel row carries its sentence's authored lines
    rows = [r for r in gold_rows if r["id"] in preds]
    items = [{"line": preds[r["id"]], "sentence": sentence_of(r, GL), "i": r["i"]} for r in rows]
    P = read_lines(items)
    G = gold_claims if gold_claims is not None else read_lines([{"line": r["output"], "sentence": sentence_of(r, GL), "i": r["i"]} for r in rows])
    tot = collections.Counter(); agree = collections.Counter(); miss = collections.Counter(); unsup = collections.Counter(); contra = collections.Counter()
    by_role = collections.defaultdict(collections.Counter); hall = 0; first = []; hall_ids = []
    for r, p, g in zip(rows, P, G):
        role = g.get("role") or "(none)"; br = by_role[role]; br["n"] += 1
        ex = norm(preds[r["id"]]) == norm(r["output"]); exb = bare(preds[r["id"]]) == bare(r["output"])
        tot["exact"] += 1; agree["exact"] += ex; agree["exact_bare"] += exb; br["exact"] += ex
        bad = []
        for k in FIELDS:
            gv, pv = fval(g, k), fval(p, k)
            if gv is None:
                if pv is not None: unsup[k] += 1
                continue
            tot[k] += 1
            if pv is None or (k == "clause" and not set(gv) & set(pv)): miss[k] += 1   # a clause field with no subject in common says nothing
            elif same(k, gv, pv): agree[k] += 1; br[k] += 1
            else: contra[k] += 1; bad.append(k)
            if k in ("role", "case"): br[k + "_n"] += 1
        if bad:
            hall += 1; hall_ids.append(r["id"])
            if len(first) < 12: first.append({"id": r["id"], "gold": r["output"], "pred": preds[r["id"]], "fields": bad})
    n = len(rows); pct = lambda a, b: round(100.0 * a / b, 2) if b else None
    rep = {"rows": n, "of_gold": len(gold_rows),
           "exact": pct(agree["exact"], n), "exact_bare": pct(agree["exact_bare"], n),
           **{k: {"agree": pct(agree[k], tot[k]), "n": tot[k], "missing": miss[k], "contradicts": contra[k], "unsupported": unsup[k]} for k in FIELDS},
           "hallucination": pct(hall, n), "hallucinating_rows": hall,
           "by_role": {k: {"n": v["n"], "exact": pct(v["exact"], v["n"]), "role": pct(v["role"], v["role_n"]), "case": pct(v["case"], v["case_n"])}
                       for k, v in sorted(by_role.items(), key=lambda kv: -kv[1]["n"])},
           "first_contradictions": first, "_hall_ids": hall_ids, "_reads": {r["id"]: (g, p) for r, g, p in zip(rows, G, P)}}
    return rep


def show(rep, title):
    L = ["%s — %d rows" % (title, rep["rows"]),
         "  exact %s %% · exact without vowels %s %% · hallucination %s %% (%d rows contradict the authored line)" % (rep["exact"], rep["exact_bare"], rep["hallucination"], rep["hallucinating_rows"])]
    for k in FIELDS:
        f = rep[k]; L.append("  %-5s agree %6s %% of %6d · missing %5d · contradicts %5d · unsupported %5d" % (k, f["agree"], f["n"], f["missing"], f["contradicts"], f["unsupported"]))
    return "\n".join(L)


# ── the corruptions: each one changes ONE claim of a line in a way the readers must see ───────────────────────────────────────
SWAP = {
    "case": [("مَرْفُوعٌ", "مَنْصُوبٌ"), ("مَنْصُوبٌ", "مَجْرُورٌ"), ("مَجْرُورٌ", "مَرْفُوعٌ"), ("مَجْزُومٌ", "مَرْفُوعٌ"), ("مَرْفُوعَةٌ", "مَنْصُوبَةٌ"),
             ("مَنْصُوبَةٌ", "مَجْرُورَةٌ"), ("مَجْرُورَةٌ", "مَرْفُوعَةٌ"), ("مَحَلِّ رَفْعٍ", "مَحَلِّ نَصْبٍ"), ("مَحَلِّ نَصْبٍ", "مَحَلِّ جَرٍّ"), ("مَحَلِّ جَرٍّ", "مَحَلِّ رَفْعٍ")],
    "role": [("فَاعِلٌ", "مَفْعُولٌ بِهِ"), ("مَفْعُولٌ بِهِ", "فَاعِلٌ"), ("مُبْتَدَأٌ", "فَاعِلٌ"), ("خَبَرٌ", "حَالٌ"), ("نَعْتٌ", "بَدَلٌ"), ("مُضَافٌ إِلَيْهِ", "تَمْيِيزٌ"),
             ("حَالٌ", "تَمْيِيزٌ"), ("ظَرْفُ", "مَفْعُولٌ بِهِ"), ("مَعْطُوفٌ", "نَعْتٌ"), ("بَدَلٌ", "نَعْتٌ"), ("تَمْيِيزٌ", "حَالٌ"), ("نَائِبُ فَاعِلٍ", "مَفْعُولٌ بِهِ")],
    "sign": [("بِالضَّمَّةِ", "بِالْفَتْحَةِ"), ("بِالْفَتْحَةِ", "بِالْكَسْرَةِ"), ("بِالْكَسْرَةِ", "بِالضَّمَّةِ"), ("بِالسُّكُونِ", "بِالْفَتْحَةِ"), ("بِالْوَاوِ", "بِالْيَاءِ"),
             ("بِالْيَاءِ", "بِالْأَلِفِ"), ("بِالْأَلِفِ", "بِالْيَاءِ"), ("بِثُبُوتِ النُّونِ", "بِحَذْفِ النُّونِ"), ("بِحَذْفِ النُّونِ", "بِثُبُوتِ النُّونِ"),
             ("هِ الضَّمَّةُ", "هِ الْفَتْحَةُ"), ("هِ الْفَتْحَةُ", "هِ الْكَسْرَةُ"), ("هِ الْكَسْرَةُ", "هِ الضَّمَّةُ"), ("هِ السُّكُونُ", "هِ الْفَتْحَةُ"),
             ("هِ الْوَاوُ", "هِ الْيَاءُ"), ("هِ الْيَاءُ", "هِ الْأَلِفُ"), ("هِ الْأَلِفُ", "هِ الْيَاءُ")],
    "cls": [("فِعْلٌ مَاضٍ", "اسْمٌ مَرْفُوعٌ"), ("فِعْلٌ مُضَارِعٌ", "اسْمٌ مَرْفُوعٌ"), ("فِعْلُ أَمْرٍ", "اسْمٌ مَرْفُوعٌ"), ("حَرْفُ جَرٍّ", "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ")],
}
HARMLESS = [   # the control: the same claims in other words — the readers must NOT count these as contradictions (a false alarm)
    ("مَرْفُوعٌ بِالضَّمَّةِ", "مَرْفُوعٌ وَعَلَامَةُ رَفْعِهِ الضَّمَّةُ الظَّاهِرَةُ"), ("مَنْصُوبٌ بِالْفَتْحَةِ", "مَنْصُوبٌ وَعَلَامَةُ نَصْبِهِ الْفَتْحَةُ الظَّاهِرَةُ"),
    ("مَجْرُورٌ بِالْكَسْرَةِ", "مَجْرُورٌ وَعَلَامَةُ جَرِّهِ الْكَسْرَةُ الظَّاهِرَةُ"), ("بِالضَّمَّةِ", "بِالضَّمَّةِ الظَّاهِرَةِ"), ("بِالْفَتْحَةِ", "بِالْفَتْحَةِ الظَّاهِرَةِ"),
    ("بِالْكَسْرَةِ", "بِالْكَسْرَةِ الظَّاهِرَةِ")]


def corrupt(line, kind):
    """swap the EARLIEST word of that kind in the line (the word's own clause comes first) — one change, nothing else"""
    s = unicodedata.normalize("NFC", line); best = None
    for a, b in SWAP[kind]:
        a, b = unicodedata.normalize("NFC", a), unicodedata.normalize("NFC", b); j = s.find(a)
        if j >= 0 and (best is None or j < best[0] or (j == best[0] and len(a) > len(best[1]))): best = (j, a, b)
    return None if best is None else s[:best[0]] + best[2] + s[best[0] + len(best[1]):]


def cmd_selftest(A):
    gold = read_jsonl(A.gold); out = []
    rep = compare(gold, {r["id"]: r["output"] for r in gold})
    out.append(show(rep, "SELF-AGREEMENT — every authored line scored against itself (%s)" % os.path.basename(A.gold)))
    ok = rep["exact"] == 100.0 and rep["hallucination"] == 0.0 and all(rep[k]["agree"] in (100.0, None) for k in FIELDS)
    out.append("  → %s" % ("100 % on every measure, 0 hallucination" if ok else "!! NOT 100 %"))
    for kind in ("case", "role", "sign", "cls"):
        preds = {}
        for r in gold:
            c = corrupt(r["output"], kind)
            if c and norm(c) != norm(r["output"]): preds[r["id"]] = c
        if not preds: continue
        R = compare(gold, preds)
        caught = R["hallucinating_rows"]; n = R["rows"]
        # which corrupted lines did the field readers NOT see? (the claim was not readable on either side)
        out.append("")
        out.append(show(R, "CORRUPTED «%s» — one %s word swapped in every line that has one" % (kind, kind)))
        out.append("  → caught as a contradiction: %d of %d corrupted lines (%.2f %%); exact match 0 expected: %s %%" % (caught, n, 100.0 * caught / n, R["exact"]))
        if A.verbose:
            for x in R["first_contradictions"][:2]: out.append("    caught, e.g. %s | %s → %s" % (x["id"], x["gold"][:70], x["pred"][:70]))
            caught_ids = set(R.get("_hall_ids", []))
            for r in [r for r in gold if r["id"] in preds and r["id"] not in caught_ids][:4]:
                out.append("    NOT caught, e.g. %s | %s → %s" % (r["id"], r["output"][:80], preds[r["id"]][:80]))
    preds = {}
    for r in gold:
        s = unicodedata.normalize("NFC", r["output"]); c = s
        for a, b in HARMLESS:
            a = unicodedata.normalize("NFC", a)
            if a in s: c = s.replace(a, unicodedata.normalize("NFC", b), 1); break
        if c != s: preds[r["id"]] = c
    if preds:
        R = compare(gold, preds); out.append("")
        out.append(show(R, "CONTROL — the same claims in other words («مَرْفُوعٌ بِالضَّمَّةِ» → «مَرْفُوعٌ وَعَلَامَةُ رَفْعِهِ الضَّمَّةُ الظَّاهِرَةُ», «… الظَّاهِرَةِ» added)"))
        out.append("  → false alarms: %d of %d rephrased lines (%.2f %%); exact falls to %s %% as it must" % (R["hallucinating_rows"], R["rows"], 100.0 * R["hallucinating_rows"] / max(1, R["rows"]), R["exact"]))
    txt = "\n".join(out); print(txt)
    if A.write: pathlib.Path(A.write).write_text("v372-LLM — the evaluator's proof (tools/llm/iarab_eval.py selftest --gold %s)\n\n" % os.path.basename(A.gold) + txt + "\n", encoding="utf-8")
    sys.exit(0 if ok else 1)


def guard_test(path, final):
    if "_test" in os.path.basename(path):
        if not final: sys.exit("!! %s is the held-out TEST: read it only with --final (once, at the end)" % path)
        with open(os.path.join(os.path.dirname(os.path.abspath(path)), "test_reads.log"), "a", encoding="utf-8") as f:
            import datetime; f.write("%s read %s\n" % (datetime.datetime.utcnow().isoformat(), os.path.basename(path)))


def cmd_score(A):
    guard_test(A.gold, A.final)
    gold = read_jsonl(A.gold); preds = {d["id"]: d["pred"] for d in read_jsonl(A.pred)}
    rep = compare(gold, preds); print(show(rep, "SCORE %s vs %s" % (os.path.basename(A.pred), os.path.basename(A.gold))))
    print("  by role (first 12):"); [print("    %-12s n %5d · exact %6s · role %6s · case %6s" % (k, v["n"], v["exact"], v["role"], v["case"])) for k, v in list(rep["by_role"].items())[:12]]
    rep.pop("_hall_ids", None); rep.pop("_reads", None)
    if A.out: pathlib.Path(A.out).write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")


def cmd_rules(A):
    guard_test(A.gold, A.final)
    gold = read_jsonl(A.gold); preds = {d["id"]: d["pred"] for d in read_jsonl(A.pred)}; n = ex = 0; f1 = []
    for r in gold:
        if r["id"] not in preds: continue
        n += 1; p, g = norm(preds[r["id"]]), norm(r["output"]); ex += p == g
        a, b = collections.Counter(p.lower().split()), collections.Counter(g.lower().split()); o = sum((a & b).values())
        f1.append(0.0 if not o else 2 * o / (sum(a.values()) + sum(b.values())))
    print("RULES %d rows · exact %.2f %% · word-overlap F1 %.3f (rough: an explanation can be right in other words — the hoca reads these)" % (n, 100.0 * ex / max(1, n), sum(f1) / max(1, len(f1))))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("score"); s.add_argument("--gold", required=True); s.add_argument("--pred", required=True); s.add_argument("--out"); s.add_argument("--final", action="store_true")
    t = sub.add_parser("selftest"); t.add_argument("--gold", required=True); t.add_argument("--write"); t.add_argument("--verbose", action="store_true")
    r = sub.add_parser("rules"); r.add_argument("--gold", required=True); r.add_argument("--pred", required=True); r.add_argument("--final", action="store_true")
    A = ap.parse_args(); {"score": cmd_score, "selftest": cmd_selftest, "rules": cmd_rules}[A.cmd](A)
