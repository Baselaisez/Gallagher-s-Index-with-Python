#!/usr/bin/env python3
"""v372-ENG — «the decision's twins agree»: the page's dump (tools/decide_page372.js) against the typed twins.

  python3 tools/decide_agree.py DUMP.jsonl [--fixture OUT.jsonl [--every N]]

* ``g`` lines — ``NasikhGate.read`` on every row of every authored sentence, against qissa_core/core_grammar/nahw/nasikh.py (no oracle);
* ``d`` lines — the decision's contract (qissa_core/core_grammar/nahw/decision.py ``DecisionKeeper``) replaying the page's own readings:
  the six answers (asked, asked again, asked on a copy, asked a third time, asked after a foreign note, asked once more), the rows it
  leaves, and its counts (kept / fresh / redone / readings) must be the page's.

Prints one JSON object (the smoke check reads it); exit 1 on a disagreement. ``--fixture`` writes a small record for the unit tests
(every N-th ``d`` line and the ``g`` lines that hold a verb of kāna's family).
"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from qissa_core.core_grammar.nahw.case import Row  # noqa: E402
from qissa_core.core_grammar.nahw.decision import DecisionKeeper, DecisionRow, ReadingMiss, RecordedReading  # noqa: E402
from qissa_core.core_grammar.nahw.nasikh import NasikhGate  # noqa: E402


def gate_line(gate, d, out):
    rows = [Row(r) for r in d["rows"]]
    for i, pg in enumerate(d["gate"]):
        out["gate_rows"] += 1
        if isinstance(pg, dict) and "err" in pg:
            out["page_err"] += 1
            continue
        mine = gate.read(rows, i)
        mine = mine.as_page() if mine else None
        if pg is not None:
            out["gates"] += 1
            out["by"][pg.get("by")] = out["by"].get(pg.get("by"), 0) + 1
        if mine == pg:
            continue
        out["gate_differ"] += 1
        if len(out["first"]) < 12:
            out["first"].append({"id": d["id"], "i": i, "w": d["rows"][i].get("w"), "page": pg, "py": mine})


def replay(d):
    """→ (answers, final snapshot, counts) of the twin for one ``d`` line, or raises ReadingMiss"""
    tbl = d["tbl"]
    st = lambda ix: [tbl[k] for k in ix]  # noqa: E731
    keeper = DecisionKeeper(RecordedReading([(st(b), a, st(n)) for b, a, n in d["passes"]]))
    rows = [DecisionRow(s) for s in st(d["rows0"])]
    ans = [keeper.decide(rows), keeper.decide(rows), keeper.decide([r.copy() for r in rows]), keeper.decide(rows)]
    note = next(t["__foreign372"] for t in tbl if "__foreign372" in t)   # the foreign note, as the page recorded it
    rows[0].fields["__foreign372"] = note
    ans += [keeper.decide(rows), keeper.decide(rows)]
    c = keeper.counts
    return ans, [r.fields for r in rows], [c.kept, c.fresh, c.redo, c.passes]


def decision_line(d, out):
    out["decisions"] += 1
    out["modes"][d["mode"]] = out["modes"].get(d["mode"], 0) + 1
    try:
        ans, final, counts = replay(d)
    except ReadingMiss:
        out["never_read"] += 1
        if len(out["first"]) < 12:
            out["first"].append({"id": d["id"], "mode": d["mode"], "what": "a state the page never read"})
        return
    out["calls"] += len(ans)
    out["passes"] += counts[3]
    out["pass_hist"][str(counts[3])] = out["pass_hist"].get(str(counts[3]), 0) + 1
    bad = [k for k, (a, b) in enumerate(zip(ans, d["calls"])) if a != b]
    page_final = [d["tbl"][k] for k in d["final"]]
    if bad or final != page_final or counts != d["stat"]:
        out["decide_differ"] += 1
        if len(out["first"]) < 12:
            out["first"].append({"id": d["id"], "mode": d["mode"], "answers": bad, "rows": final != page_final, "counts": [counts, d["stat"]]})


def main(argv):
    path = argv[1]
    fixture = argv[argv.index("--fixture") + 1] if "--fixture" in argv else None
    every = int(argv[argv.index("--every") + 1]) if "--every" in argv else 40
    out = {"sentences": 0, "gate_rows": 0, "gates": 0, "gate_differ": 0, "page_err": 0, "by": {}, "decisions": 0, "calls": 0, "passes": 0,
           "pass_hist": {}, "modes": {}, "decide_differ": 0, "never_read": 0, "first": []}
    gate = None
    keep = []
    seen = set()
    nd = 0
    with open(path, encoding="utf8") as f:
        for ln in f:
            if not ln.strip():
                continue
            d = json.loads(ln)
            if d.get("head"):
                gate = NasikhGate(frozenset(d["KANA"]))
                keep.append(ln)
                continue
            if d.get("g") and "rows" in d:
                out["sentences"] += 1
                gate_line(gate, d, out)
                if fixture and any(g for g in d["gate"]):   # one sentence for every rule the gate names, and every 60th that holds a verb of the family
                    bys = {g.get("by") for g in d["gate"] if g}
                    if (bys - seen) or len(keep) % 60 == 0 or sum(1 for k in keep if '"g"' in k[:8]) < 6:
                        seen |= bys
                        keep.append(ln)
            elif d.get("d"):
                decision_line(d, out)
                nd += 1
                if fixture and nd % every == 0:
                    keep.append(ln)
    if fixture:
        with open(fixture, "w", encoding="utf8") as f:
            f.writelines(keep)
    print(json.dumps(out, ensure_ascii=False))
    return 1 if (out["gate_differ"] or out["decide_differ"] or out["never_read"]) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
