#!/usr/bin/env python3
"""The six reading gates' two interpreters, answer by answer (v372-OOP).

The smoke check «v372-OOP — the reading gates' twins agree» has the page analyze every authored sentence of the shelf, the Qawāʿid
checker's seeds and controls, the probe sentences and wrong sentences made from the shelf, and record EVERY answer of the six reading
gates on those rows (tools/gates_page372.js), with what they consulted of engines that have no twin. This script asks the Python twins
(qissa_core/core_grammar/nahw/{idafa,shart,taqdim,nasikh,nida,zarf}.py) the same questions on the same rows and compares.

    python3 tools/gates_agree372.py FILE.jsonl [--write-tables] [--first N] [--fixture OUT.jsonl]
      → JSON {sentences, by_kind, answers, differ, oracle_miss, page_err, unsettled,
              gate: {<question>: {n, differ, nonempty}}, first: [...], tables: [...]}

``gate`` keys: chain · notChain · hasAl · isDef (IdafaEngine) · shart · mshart (ShartEngine.read, Murib._shart) · taqdim · fam · nasikh
(NasikhGate.family / read) · nida · ending · tarkhim · nadb (NidaEngine) · zarf · endV · timeZ (TaalluqEngine's ẓarf reading).
An answer «differs» when the twin's value is not the page's (both as JSON), or one side threw and the other did not. ``oracle_miss``
counts the questions a twin put to an engine with no twin that the page never put — a different road; it fails the check like a difference.
``--write-tables`` rewrites qissa_core/core_grammar/nahw/gate_tables.py from the dump's head (the page's own tables).
``--fixture`` writes the unit tests' record (qissa_core/tests/fixtures/gates_page.jsonl): the first sentence of every branch the census names,
every seed and control, and the transitivity verdicts of their verbs (the ledger itself the test mines from the shelf).
"""
import json, os, pprint, sys

APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, APP)
TABLES = os.path.join(APP, "qissa_core", "core_grammar", "nahw", "gate_tables.py")
TABLE_KEYS = ("IDAFA_FIVE", "FIVE_NOUNS", "SHART_ADAT", "SHART_DOC", "TAQDIM_DOC", "NASIKH_LEMMA", "NASIKH_COND", "KANA_FORMS", "NIDA_PARTICLES",
              "NIDA_KIND", "NIDA_SIGN", "NIDA_WHY", "NIDA_MARKS", "IRAB_MABNI", "ZARF328", "TAALLUQ_JARR", "PRON328", "TIME328",
              "FUSED_PARTICLES", "FUSED_ENCLITICS", "FUSED_JARR_HEAD", "FUSED_ZARF_HEAD")
GATES = ("chain", "notChain", "hasAl", "isDef", "shart", "mshart", "taqdim", "fam", "nasikh", "nida", "ending", "tarkhim", "nadb", "zarf", "endV", "timeZ")


def write_tables(tables):
    out = ['"""The reading gates\' own tables — GENERATED from prototype/reader.html, never edited by hand (v372-OOP).',
           "",
           "``python3 tools/gates_agree372.py DUMP.jsonl --write-tables`` rewrites this file from the head line of a dump of tools/gates_page372.js:",
           "IdafaEngine.FIVE and RootFinder.FIVE_NOUNS, ShartEngine.ADAT / DOC, TaqdimEngine.DOC, NasikhGate.LEMMA / COND and DabtEngine.KANA_FORMS,",
           "NidaEngine.PARTICLES / KIND / SIGN / WHY / MARKS and IrabSign.MABNI, TaalluqEngine.ZARF328 / JARR / PRON328 / TIME328, SentenceAnalyzer's",
           "PARTICLES (the keys) / ENCLITICS / JARR_HEAD / ZARF_HEAD (v373-TWIN: fusedJarr). The doctrines are",
           "the page's, character for character. The agreement tool compares this file with the page on every run.",
           '"""', "", "# flake8: noqa", ""]
    for k in TABLE_KEYS:
        out.append(k + " = " + pprint.pformat(tables[k], width=150, sort_dicts=False))
        out.append("")
    with open(TABLES, "w", encoding="utf-8") as fh:
        fh.write("\n".join(out))


def main(argv):
    path = argv[1]
    first_n = int(argv[argv.index("--first") + 1]) if "--first" in argv else 12
    with open(path, encoding="utf-8") as fh:
        head = json.loads(fh.readline())
    if "--write-tables" in argv:
        write_tables(head["tables"])
    if "--fixture" in argv:
        n = write_fixture(path, argv[argv.index("--fixture") + 1])
        print(json.dumps({"fixture": n}))
        return
    from qissa_core.core_grammar.nahw import gate_tables as GT
    from qissa_core.core_grammar.nahw.idafa import IdafaReader
    from qissa_core.core_grammar.nahw.nasikh import NasikhGate
    from qissa_core.core_grammar.nahw.nida import NidaReader
    from qissa_core.core_grammar.nahw.oracle import EngineError, OracleMiss, RecordedOracle
    from qissa_core.core_grammar.nahw.shart import ShartReader
    from qissa_core.core_grammar.nahw.taqdim import TaqdimReader
    from qissa_core.core_grammar.nahw.zarf import ZarfReader

    tables = [k for k in TABLE_KEYS if json.loads(json.dumps(getattr(GT, k, None), ensure_ascii=False)) != head["tables"].get(k)]
    # (v373-TWIN) --twin-nouns: the lexicon (nahw/noun_lexicon.py) and the fused jarr letter (nahw/fused.py) are the twins', not the
    # record's; every recorded nn and fj answer is also compared with the twin's directly
    LX = None
    if "--twin-nouns" in argv:
        from qissa_core.core_grammar.nahw.istilah import Istilah
        from qissa_core.core_grammar.nahw.fused import FusedJarr
        from qissa_core.core_grammar.nahw.lexicon_oracle import LexiconGateOracle
        from qissa_core.core_grammar.nahw.noun_lexicon import NounLexicon
        LX, FJ = NounLexicon.from_stories(stories(), Istilah.load()), FusedJarr()
    ID, SH, TQ, NS, ND, ZR = IdafaReader(), ShartReader(), TaqdimReader(), NasikhGate(), NidaReader(), ZarfReader()
    R = {"sentences": 0, "by_kind": {}, "answers": 0, "differ": 0, "oracle_miss": 0, "page_err": 0, "unsettled": 0, "skipped": 0,
         "gate": {g: {"n": 0, "differ": 0, "nonempty": 0} for g in GATES}, "first": [], "tables": tables, "asked": {}, "census": {}}
    if LX is not None:
        R["nn_twin"] = {"n": 0, "differ": 0, "first": []}
        R["fj_twin"] = {"n": 0, "differ": 0, "first": []}

    def norm(x):
        return json.loads(json.dumps(x, ensure_ascii=False))

    def cmp(d, gate, key, page, twin_fn):
        """One answer: ``page`` is the dump's {v} / {err}; the twin is called now."""
        G = R["gate"][gate]
        G["n"] += 1
        R["answers"] += 1
        try:
            mine = {"v": norm(twin_fn())}
        except OracleMiss as e:
            R["oracle_miss"] += 1
            mine = {"miss": str(e)}
        except EngineError as e:
            mine = {"err": str(e)}
        if "err" in page:
            R["page_err"] += 1
        same = ("err" in page and "err" in mine) or ("v" in page and "v" in mine and page["v"] == mine["v"])
        if "v" in page and page["v"] not in (None, False, [], "none"):
            G["nonempty"] += 1
        if not same:
            G["differ"] += 1
            R["differ"] += 1
            if len(R["first"]) < first_n:
                R["first"].append({"id": d["id"], "gate": gate, "key": key, "page": page, "py": mine})

    lazim_line = None
    with open(path, encoding="utf-8") as fh:
        fh.readline()
        for ln in fh:
            d = json.loads(ln)
            if d.get("lazim"):
                lazim_line = d
                continue
            if d.get("skip"):
                R["skipped"] += 1
                continue
            R["sentences"] += 1
            R["by_kind"][d.get("kind")] = R["by_kind"].get(d.get("kind"), 0) + 1
            if "err" in d:
                R["page_err"] += 1
                continue
            if not d.get("still", True):
                R["unsettled"] += 1
            rows, out, text = d["rows"], d["out"], d["text"]
            orc = rec = RecordedOracle(d.get("oracle"))
            if LX is not None:
                orc = LexiconGateOracle(rec, LX, FJ)
                for k, e in ((d.get("oracle") or {}).get("fj") or {}).items():
                    mine_fj = {"v": FJ.read(k) is not None}
                    R["fj_twin"]["n"] += 1
                    if e != mine_fj:
                        R["fj_twin"]["differ"] += 1
                        if len(R["fj_twin"]["first"]) < first_n:
                            R["fj_twin"]["first"].append({"q": k, "page": e, "py": mine_fj})
                for k, e in ((d.get("oracle") or {}).get("nn") or {}).items():
                    h = LX.lookup(k)
                    mine_nn = {"v": {"pos": h.pos or ""} if h is not None else None}
                    R["nn_twin"]["n"] += 1
                    if e != mine_nn:
                        R["nn_twin"]["differ"] += 1
                        if len(R["nn_twin"]["first"]) < first_n:
                            R["nn_twin"]["first"].append({"q": k, "page": e, "py": mine_nn})
            words = [str(r.get("w") or "") for r in rows]
            cmp(d, "chain", "", out["chain"], lambda: [c.as_page() for c in ID.chain(rows, orc)])
            for i in range(len(rows)):
                cmp(d, "notChain", i, out["notChain"][i], lambda: ID.not_chain(rows, i))
                cmp(d, "hasAl", i, out["hasAl"][i], lambda: ID.has_al(words[i]))
                cmp(d, "isDef", i, out["isDef"][i], lambda: ID.is_definite(words[i]))
                cmp(d, "fam", i, out["fam"][i], lambda: NS.family(rows[i]))
                cmp(d, "nasikh", i, out["nasikh"][i], lambda: (lambda g: g.as_page() if g else None)(NS.read(rows, i)))
                cmp(d, "ending", i, out["ending"][i], lambda: ND.ending(words[i]))
                if out["tarkhim"][i] is not None:
                    cmp(d, "tarkhim", i, out["tarkhim"][i], lambda: ND.tarkhim(rows[i].get("w")))
                    cmp(d, "nadb", i, out["nadb"][i], lambda: ND.nadb(rows[i].get("w")))
                cmp(d, "zarf", i, out["zarf"][i], lambda: (lambda z: z.as_page() if z else None)(ZR.base(rows[i])))
                cmp(d, "endV", i, out["endV"][i], lambda: ZR.end_vowel(rows[i]))
                cmp(d, "timeZ", i, out["timeZ"][i], lambda: ZR.time_zarf(rows[i]))
            cmp(d, "shart", "", out["shart"], lambda: [f.as_page() for f in SH.read(rows, orc)])
            cmp(d, "mshart", "", out["mshart"], lambda: [f.as_page() for f in SH.murib_shart(rows, orc)])
            cmp(d, "taqdim", "", out["taqdim"], lambda: [f.as_page() for f in TQ.read(rows, orc)])
            for s, page in out["nida"].items():
                cmp(d, "nida", s, page, lambda: ND.read(s, orc))
            census(R["census"], out)
            for k, v in rec.asked.items():
                R["asked"][k] = R["asked"].get(k, 0) + v
            if LX is not None:
                for k, v in orc.asked.items():
                    R["asked"]["twin " + k] = R["asked"].get("twin " + k, 0) + v
    if lazim_line is not None:
        R["lazim"] = lazim_agree(lazim_line, first_n)
        R["differ"] += R["lazim"]["differ"]
        R["oracle_miss"] += R["lazim"]["oracle_miss"]
    if LX is not None:
        R["differ"] += R["nn_twin"]["differ"] + R["fj_twin"]["differ"]
    print(json.dumps(R, ensure_ascii=False))


def write_fixture(src, dst, per_branch=1):
    """The unit tests' record: the head, the sentence that first shows each branch of the census and every seed and control,
    and the lazim line cut to the verdicts of those sentences' verbs plus 60 more (qissa_core/tests/fixtures/gates_page.jsonl)."""
    seen, keep, lemmas = {}, [], set()
    with open(src, encoding="utf-8") as fh:
        head = fh.readline()
        for ln in fh:
            d = json.loads(ln)
            if d.get("lazim"):
                lz = d
                continue
            if d.get("skip") or "err" in d:
                continue
            C = {}
            census(C, d["out"])
            new = [(k, v) for k, vs in C.items() for v in vs if seen.get((k, v), 0) < per_branch]
            if new or d.get("kind") in ("seed", "control"):
                for kv in new:
                    seen[kv] = seen.get(kv, 0) + 1
                keep.append(ln)
                lemmas |= {r["lemma"] for r in d["rows"] if str(r.get("kind") or "").startswith("verb") and r.get("lemma")}
    extra = sorted(lz["verdicts"])[:60]
    lemmas |= set(extra)
    cut = {"lazim": True, "ledger": {}, "why": {k: v for k, v in lz["why"].items() if k.split("\u0001")[0] in lemmas},
           "verdicts": {k: v for k, v in lz["verdicts"].items() if k in lemmas},
           "held": {k: v for k, v in lz["held"].items() if k.split("\u0001")[0] in lemmas}, "oracle": lz["oracle"]}
    with open(dst, "w", encoding="utf-8") as out:
        out.write(head)
        out.writelines(keep)
        out.write(json.dumps(cut, ensure_ascii=False, separators=(",", ":")) + "\n")
    return len(keep)


def census(C, out):
    """What the page answered, by branch — so the 0 is read against the branches the set reaches."""
    def add(k, v):
        C.setdefault(k, {})
        C[k][v] = C[k].get(v, 0) + 1
    for c in out["chain"].get("v") or []:
        add("chain length", str(c["to"] - c["from"] + 1))
    for f in out["shart"].get("v") or []:
        add("shart", f["key"] + "/" + f["mark"] + ("/" + f["nukta"] if f["nukta"] else ""))
    for f in out["taqdim"].get("v") or []:
        add("taqdim", f["kind"])
    for g in out["nasikh"]:
        if g.get("v"):
            add("nasikh", g["v"]["fam"] + "/" + g["v"]["by"])
    for v in out["nida"].values():
        x = v.get("v")
        if x:
            add("nida", (x.get("kind") + "/" + x.get("sign")) if x.get("ok") else ("refused/" + x.get("reason")))
    for z in out["zarf"]:
        if z.get("v"):
            add("zarf", "time" if z["v"].get("time") is True else ("pron" if z["v"]["hasPron"] else "bare"))


def stories():
    """The shelf as tools/build_prototype.py builds it for the page (STORIES), in its order."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("build_prototype", os.path.join(APP, "tools", "build_prototype.py"))
    bp = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(bp)
    tr = bp.load_irab_tr()
    return [bp.build_story(p, tr) for p in bp.discover()]


def lazim_agree(d, first_n):
    """LazimEngine: the ledger mined from the shelf, entry for entry, and the verdicts on every verb the analyzer met."""
    from qissa_core.core_grammar.nahw.lazim import TransitivityLedger, key
    from qissa_core.core_grammar.nahw.oracle import EngineError, OracleMiss
    fcr = (d.get("oracle") or {}).get("fcr") or {}
    Z = {"keys": 0, "uses": 0, "why": 0, "verdicts": 0, "held": 0, "differ": 0, "oracle_miss": 0, "first": [], "by": {}}

    def root_of(f):
        e = fcr.get(f)
        if e is None:
            raise OracleMiss("fcr " + f)
        if "err" in e:
            raise EngineError("fcr " + f)
        return e.get("v")

    T = TransitivityLedger.from_stories(stories(), root_of)
    mine = {k: [[u.s, u.obj, u.doer, u.dit, u.both] for u in v] for k, v in T.ledger.items()}

    def bad(what, k, page, py):
        Z["differ"] += 1
        if len(Z["first"]) < first_n:
            Z["first"].append({"what": what, "key": k, "page": page, "py": py})

    page_l = d["ledger"]
    Z["keys"], Z["uses"] = len(page_l), sum(len(v) for v in page_l.values())
    for k in set(page_l) | set(mine):
        if sorted(map(tuple, page_l.get(k, []))) != sorted(map(tuple, mine.get(k, []))):
            bad("ledger", k, len(page_l.get(k, [])), len(mine.get(k, [])))
    for k, page in d["why"].items():
        lemma, root = k.split("\u0001")
        Z["why"] += 1
        try:
            py = {"v": T.lazim_why(lemma, None, root)}
        except OracleMiss as e:
            Z["oracle_miss"] += 1
            py = {"miss": str(e)}
        if page != json.loads(json.dumps(py, ensure_ascii=False)):
            bad("lazimWhy", k, page, py)
        v = (page.get("v") or {}).get("by") or "-"
        Z["by"][v] = Z["by"].get(v, 0) + 1
    for lemma, page in d["verdicts"].items():
        Z["verdicts"] += 1
        py = {"key": key(lemma), "of": T.of(lemma).as_page(), "transitive": T.transitive(lemma), "takesObject": T.takes_object(lemma),
              "seatsObject": T.seats_object(lemma), "ditransitive": T.ditransitive(lemma)}
        if page != py:
            bad("verdicts", lemma, page, py)
    for k, page in d["held"].items():
        lemma, text = k.split("\u0001")
        Z["held"] += 1
        py = T.of(lemma, text).as_page()
        if page != py:
            bad("held", k, page, py)
    return Z


if __name__ == "__main__":
    main(sys.argv)
