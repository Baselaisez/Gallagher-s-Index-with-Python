#!/usr/bin/env python3
"""The Qawāʿid checker's two interpreters, ledger line by ledger line (v371-Q).

The smoke check «v371-Q — the Qawāʿid checker's twins agree» has the page audit every authored sentence of the shelf, every seeded wrong
sentence and every book control (tools/qawaid_page371.js): one JSON line per sentence — the analyzer's rows, the page's final ledger
(``QawaidEngine.audit`` after Qawaid368's extra checks and review and Qawaid371's checks), and the answers of the engines the audit
consulted that have no Python twin. This script audits the same sentences with qissa_core.core_grammar.nahw.qawaid and compares.

    python3 tools/qawaid_agree.py FILE.jsonl [--fa OUT.json] [--no-compat] [--write-tables] [--fixture OUT.jsonl]
      → JSON {sentences, shelf, seeds, controls, lines, differ, page_err, oracle_miss, first,
              family: {base, extra368, review, feeders371: {n, differ}},        # the proof, family by family
              alarms, excused, excuses_used, rules_fired, clauses_fired,
              seeds_caught, seeds_missed, controls_silent, controls_loud,
              shelf_alarms, shelf_alarm_sentences, shelf_by_rule,
              claims: {n, differ}, sign: {n, differ}, fused: {n, differ},    # the twins and the checker's own word test under the audit
              tables: [...], swallowed, compat: {...}}

A sentence «differs» when its two ledgers are not the same list: the same rules on the same words, in the same order, each with the same
verdict (kept / alarm / excused by the same excuse) and the same «said» and «want». ``family`` splits the comparison: the base audit's
lines before the review; the extra checks' lines; the review's answer for each alarm; the feeder checks' lines.
``--write-tables`` rewrites qissa_core/core_grammar/nahw/qawaid/page_tables.py from the dump's head (the page's own tables).
``--fixture`` writes the unit tests' record (qissa_core/tests/fixtures/qawaid_page.jsonl) from a dump made with --seeds-only.
``--no-compat`` audits with QawaidChecker(page_compat=False) and reports where that changes a verdict (it is expected to differ).
``--gates`` (v373-TWIN) audits with ``qawaid.GateEngines``: the six reading gates answered by their twins (nahw/idafa, shart, taqdim, nida,
nasikh, zarf) on the four outside answers the dump records under ``log.gate``, and the lexicon by its twin (nahw/noun_lexicon.py) — the record's
chain / notChain / zarf / shart / mshart / taqdim / nida / nasikh / nn / nidx answers are then never read (``asked`` shows what was).
"""
import json, os, pprint, sys

APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, APP)
TABLES = os.path.join(APP, "qissa_core", "core_grammar", "nahw", "qawaid", "page_tables.py")
TABLE_KEYS = ("RULES", "EXCUSES", "EXTRA", "CHECKS371", "SEEDS", "CONTROLS368", "CONTROLS371", "ZARF", "SAY334", "META", "ADJ_ART", "META_VERB",
              "TOOL", "COMPOUND")
MORE = ("by", "head", "soft", "letter", "num", "mudafIlayh")


def write_tables(tables):
    out = ['"""The page\'s own tables of the Qawāʿid checker — GENERATED from prototype/reader.html, never edited by hand.',
           "",
           "``python3 tools/qawaid_agree.py DUMP.jsonl --write-tables`` rewrites this file from the head line of a dump of",
           "tools/qawaid_page371.js: QawaidEngine.RULES (with Qawaid371's four), Qawaid368.RULES (the 43 excuses and the v370 block's 8) and",
           "EXTRA, Qawaid371.CHECKS, the seeds and the controls, the closed lists (QawaidEngine.ZARF, Murib.SAY334, Qawaid368's META …).",
           "Citations are the page's, character for character. The agreement tool compares this file with the page on every run.",
           '"""', "", "# flake8: noqa", ""]
    for k in TABLE_KEYS:
        out.append(k + " = " + pprint.pformat(tables[k], width=150, sort_dicts=False))
        out.append("")
    with open(TABLES, "w", encoding="utf-8") as fh:
        fh.write("\n".join(out))


def write_fixture(src, dst):
    """The unit tests' record: the dump's lines, cut to what the twin reads and the page's ledger (empty row fields left out)."""
    keep = ("id", "text", "seed", "rows", "claims", "o", "log", "fused", "nidx", "audit", "rewritten")
    with open(src, encoding="utf-8") as fh, open(dst, "w", encoding="utf-8") as out:
        for ln in fh:
            d = json.loads(ln)
            if d.get("head"):
                out.write(json.dumps({"head": True, "MABNI": d["MABNI"], "JARR": d["JARR"]}, ensure_ascii=False, separators=(",", ":")) + "\n")
                continue
            if d.get("skip"):
                continue
            d = {k: d[k] for k in keep if d.get(k) is not None}
            d["rows"] = [{k: v for k, v in r.items() if k == "sure" or v not in (None, False, [], "")} for r in d["rows"]]
            out.write(json.dumps(d, ensure_ascii=False, separators=(",", ":")) + "\n")


def norm(c):
    """A ledger line as both sides write it: undefined and null are one."""
    o = {"rule": c.get("rule"), "i": c.get("i"), "w": c.get("w"), "ok": bool(c.get("ok")), "said": c.get("said"), "want": c.get("want")}
    for k in MORE + ("excused", "extra368", "extra371"):
        if c.get(k) is not None:
            o[k] = c[k]
    return o


def fam(c):
    return "extra368" if c.get("extra368") else "feeders371" if c.get("extra371") else "base"


def before_review(c):
    o = {k: v for k, v in c.items() if k != "excused"}
    if c.get("excused"):
        o["ok"] = False
    return o


def bump(d, k, n=1):
    d[k] = d.get(k, 0) + n


def gate_twins():
    """(v373-TWIN) --gates: the reading gates and the lexicon answered by their twins (qawaid.GateEngines over the record)."""
    import importlib.util
    from qissa_core.core_grammar.nahw.istilah import Istilah
    from qissa_core.core_grammar.nahw.noun_lexicon import NounLexicon
    spec = importlib.util.spec_from_file_location("build_prototype", os.path.join(APP, "tools", "build_prototype.py"))
    bp = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(bp)
    tr = bp.load_irab_tr()
    return NounLexicon.from_stories([bp.build_story(p, tr) for p in bp.discover()], Istilah.load())


def compare(lines, compat=True, fa=None, lexicon=None):
    from qissa_core.core_grammar.nahw.case import CaseEngine, Laws
    from qissa_core.core_grammar.nahw.sign import SignClassifier
    from qissa_core.core_grammar.nahw.qawaid import OracleMiss, QawaidChecker, RecordedEngines, Registry, sentence_of
    from qissa_core.core_grammar.nahw.qawaid import page_tables as T
    out = {"sentences": 0, "shelf": 0, "seeds": 0, "controls": 0, "probes": 0, "probe_alarms": 0, "perturbed": 0, "perturbed_alarms": 0, "perturbed_excused": 0, "lines": 0, "differ": 0, "page_err": 0, "oracle_miss": 0, "first": [],
           "family": {k: {"n": 0, "differ": 0} for k in ("base", "extra368", "review", "feeders371")},
           "alarms": 0, "excused": 0, "excuses_used": {}, "rules_fired": {}, "alarms_by_rule": {},
           "seeds_caught": 0, "seeds_missed": [], "controls_silent": 0, "controls_loud": [],
           "shelf_alarms": 0, "shelf_alarm_sentences": 0, "shelf_by_rule": {},
           "claims": {"n": 0, "differ": 0, "first": []}, "sign": {"n": 0, "differ": 0, "first": []}, "fused": {"n": 0, "differ": 0, "first": []},
           "tables": [], "swallowed": 0, "rewritten": 0, "rewritten_changed": 0, "rewritten_list": [], "asked": {}}
    laws = case = sign = checker = None
    registry = Registry.default()
    out["tables"].extend(registry.problems())
    for ln in lines:
        if not ln.strip():
            continue
        d = json.loads(ln)
        if d.get("head"):
            laws = Laws(frozenset(d["MABNI"]), frozenset(d["JARR"]))
            case, sign = CaseEngine(laws), SignClassifier(laws.mabni)
            checker = QawaidChecker(registry, page_compat=compat)
            for k in TABLE_KEYS if "tables" in d else ():
                if json.dumps(d["tables"].get(k), ensure_ascii=False) != json.dumps(getattr(T, k, None), ensure_ascii=False):
                    out["tables"].append("the page's %s is not page_tables.%s (regenerate with --write-tables and port the change)" % (k, k))
            continue
        if d.get("skip"):
            continue
        out["sentences"] += 1
        kind = ("seeds" if d["id"].startswith("seed ") else "controls" if d["id"].startswith("control") else "probes" if d["id"].startswith("probe ")
                else "perturbed" if d["id"].endswith(" ~") else "shelf")
        out[kind] += 1
        if "rows" not in d or d.get("aerr") or not d.get("audit"):
            out["page_err"] += 1
            continue
        page = [norm(c) for c in d["audit"]["checks"]]
        if d.get("rewritten"):
            # an engine the audit consults rewrote a row while the page's audit read the rows: the twin reads the settled rows, and the
            # page's FIRST ledger (the rows changing under it) must be the settled one — else the page's verdict depends on the moment
            R = d["rewritten"]
            out["rewritten"] += 1
            first = [norm(c) for c in ((R.get("firstAudit") or {}).get("checks") or [])]
            if first != page or not R.get("still") or R.get("firstErr"):
                out["rewritten_changed"] += 1
            out["rewritten_list"].append({"id": d["id"], "rows": R.get("rows"), "was": R.get("was"), "now": [{"w": d["rows"][i].get("w"), "kind": d["rows"][i].get("kind")} for i in R.get("rows") or []],
                                          "first_ledger_same": first == page})
        sentence, eng = sentence_of(d), RecordedEngines(d, laws, case, sign)
        rec_eng, gorc = eng, None
        if lexicon is not None:
            from qissa_core.core_grammar.nahw.lexicon_oracle import LexiconGateOracle
            from qissa_core.core_grammar.nahw.oracle import RecordedOracle
            from qissa_core.core_grammar.nahw.qawaid import GateEngines
            from qissa_core.core_grammar.nahw.fused import FusedJarr
            gorc = RecordedOracle((d.get("log") or {}).get("gate"))
            eng = GateEngines(rec_eng, d["rows"], LexiconGateOracle(gorc, lexicon, FusedJarr()), lexicon=lexicon)
        # the twins under the audit, on these rows: the claim against the page's own, the checker's word test against the page's
        for i, pc in enumerate(d["claims"]):
            out["claims"]["n"] += 1
            pk = (pc or {}).get("k") if not (isinstance(pc, dict) and "err" in pc) else None
            if eng.claim(i).k != pk:
                out["claims"]["differ"] += 1
                if len(out["claims"]["first"]) < 5:
                    out["claims"]["first"].append({"id": d["id"], "i": i, "w": d["rows"][i].get("w"), "page": pc, "py": eng.claim(i).k})
        s0 = checker.reading(sentence, RecordedEngines(d, laws, case, sign))
        for i, w in enumerate(sentence.words):
            out["fused"]["n"] += 1
            try:
                mine = s0.fused(w)
            except OracleMiss as e:
                mine = "miss " + str(e)
            page_f = d.get("fusedPage") or d["fused"]
            if mine != d["fused"][i] or d["fused"][i] != page_f[i]:
                out["fused"]["differ"] += 1
                if len(out["fused"]["first"]) < 5:
                    out["fused"]["first"].append({"id": d["id"], "i": i, "w": w.w, "page0": d["fused"][i], "page": page_f[i], "py": mine})
        n_sw = len(checker.swallowed)
        try:
            audit = checker.audit(sentence, eng)
            mine = [norm(c) for c in audit.as_page()]
        except OracleMiss as e:
            out["oracle_miss"] += 1
            out["differ"] += 1
            if len(out["first"]) < 12:
                out["first"].append({"id": d["id"], "text": d.get("text"), "oracle_miss": str(e)})
            continue
        out["swallowed"] += len(checker.swallowed) - n_sw
        for k, v in rec_eng.asked.items():
            bump(out["asked"], k, v)
        if gorc is not None:
            for k, v in gorc.asked.items():
                bump(out["asked"], "gate " + k, v)
        out["sign"]["n"] += rec_eng.asked.get("sign", 0)
        out["sign"]["differ"] += len(rec_eng.sign_differs)
        out["sign"]["first"].extend(rec_eng.sign_differs[:max(0, 5 - len(out["sign"]["first"]))])
        out["lines"] += len(page)
        # the families
        F = out["family"]
        for name in ("base", "extra368", "feeders371"):
            a = [before_review(c) for c in page if fam(c) == name]
            b = [before_review(c) for c in mine if fam(c) == name]
            F[name]["n"] += len(a)
            if a != b:
                F[name]["differ"] += 1
        ra = [(c["rule"], c["i"], c.get("excused")) for c in page if fam(c) == "base" and (not c["ok"] or c.get("excused"))]
        rb = [(c["rule"], c["i"], c.get("excused")) for c in mine if fam(c) == "base" and (not c["ok"] or c.get("excused"))]
        F["review"]["n"] += len(ra)
        if ra != rb:
            F["review"]["differ"] += 1
        if page != mine:
            out["differ"] += 1
            if len(out["first"]) < 12:
                pa = [c for c in page if c not in mine]
                pb = [c for c in mine if c not in page]
                out["first"].append({"id": d["id"], "text": d.get("text"), "page_only": pa[:4], "py_only": pb[:4], "order_only": not pa and not pb})
        # the counts (the twin's own ledger; equal to the page's where nothing differs)
        al = [c for c in mine if not c["ok"]]
        out["alarms"] += len(al)
        for c in mine:
            bump(out["rules_fired"], c["rule"])
            if c.get("excused"):
                out["excused"] += 1
                bump(out["excuses_used"], c["excused"])
        for c in al:
            bump(out["alarms_by_rule"], c.get("extra368") or c.get("extra371") or c["rule"])
        if kind == "seeds":
            if any(c["rule"] == d.get("seed") for c in al):
                out["seeds_caught"] += 1
            else:
                out["seeds_missed"].append(d.get("text"))
        elif kind == "controls":
            if al:
                out["controls_loud"].append(d.get("text"))
            else:
                out["controls_silent"] += 1
        elif kind == "probes":
            out["probe_alarms"] += len(al)
        elif kind == "perturbed":
            out["perturbed_alarms"] += len(al)
            out["perturbed_excused"] += sum(1 for c in mine if c.get("excused"))
        else:
            out["shelf_alarms"] += len(al)
            out["shelf_alarm_sentences"] += 1 if al else 0
            for c in al:
                bump(out["shelf_by_rule"], c.get("extra368") or c.get("extra371") or c["rule"])
                if fa is not None:
                    fa.append({"id": d["id"], "text": d.get("text"), "rule": c["rule"], "i": c["i"], "w": c["w"], "said": c.get("said"), "want": c.get("want"),
                               "source": c.get("extra368") or c.get("extra371")})
    if checker is not None:
        out["clauses_fired"] = dict(sorted(checker.fired.items()))
        out["clauses_never"] = sorted("%s@%d" % (x.id, c.rank) for x in registry.excuses for c in x.clauses() if "%s@%d" % (x.id, c.rank) not in checker.fired)
        out["rules_never"] = [r.id for r in registry.checks if r.id not in out["rules_fired"]] + [r.id for r in registry.extras + registry.feeders if r.id not in out["alarms_by_rule"]]
    return out


def main():
    args = sys.argv[1:]
    fa_out = None
    if "--fa" in args:
        k = args.index("--fa")
        fa_out = args[k + 1]
        del args[k:k + 2]
    compat = "--no-compat" not in args
    args = [a for a in args if a != "--no-compat"]
    if "--write-tables" in args:
        args.remove("--write-tables")
        with open(args[0], encoding="utf-8") as fh:
            write_tables(json.loads(fh.readline())["tables"])
        print("wrote", TABLES)
        return
    if "--fixture" in args:
        k = args.index("--fixture")
        write_fixture(args[0], args[k + 1])
        print("wrote", args[k + 1])
        return
    lexicon = None
    if "--gates" in args:
        args.remove("--gates")
        lexicon = gate_twins()
    src = open(args[0], encoding="utf-8") if args and args[0] != "-" else sys.stdin
    fa = [] if fa_out else None
    res = compare(src, compat, fa, lexicon)
    if fa_out:
        with open(fa_out, "w", encoding="utf-8") as fh:
            json.dump(fa, fh, ensure_ascii=False, indent=0)
    json.dump(res, sys.stdout, ensure_ascii=False)


if __name__ == "__main__":
    main()
