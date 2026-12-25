#!/usr/bin/env python3
"""v368-Q (tag qatr368) — Sharḥ Qaṭr al-Nadā as a FEEDER: content/rules/coverage_qatr.json, on the model of jana_ledger.py (v365-N).

  python3 -I tools/ledger/qatr_ledger.py             # probe in prototype/reader.html (jana_prove.js / jana_probe.js) and write
  python3 -I tools/ledger/qatr_ledger.py --no-prove  # reuse tools/ledger/.qatr-proof-cache.json

Rows: every rule of the map (content/rules/toc_qatr.json — the matn cut into rule sentences, id Q<run>.<n>), with the book's words.
Probes (tools/ledger/qatr_probes.json, chosen by hand): the book's OWN example — its letters proved a run of words of the source, the
source's words kept as `s` — with OUR vowels (`sv`, review pending) through SentenceAnalyzer + Murib.line; the line of the word `w`
must name what the rule teaches (`re`, letters folded). A rule may have several probes. Status:
    applied  — every probe's line names it, alone;
    offered  — it names it beside another face («أو …», «ويجوز …»): the engine offers the book's reading among its faces;
    open ⚠   — on some probe the engine is silent on it or says another thing (`got` kept): the engine does not yet carry the rule;
    unprobed — no example of the book typed here (a definition, a list of words, a rule of spelling or of pause, a verse).
"""
import json, os, re, subprocess, sys
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import qatr_common as C
TOC, PRB = os.path.join(ROOT, "content/rules/toc_qatr.json"), os.path.join(HERE, "qatr_probes.json")
OUT, CACHE = os.path.join(ROOT, "content/rules/coverage_qatr.json"), os.path.join(HERE, ".qatr-proof-cache.json")
OFF = re.compile(r'(^|[^ء-ي])(او|وقيل|ويجوز)([^ء-ي]|$)')
def main():
    prove = "--no-prove" not in sys.argv
    toc, P = json.load(open(TOC, encoding="utf-8")), json.load(open(PRB, encoding="utf-8"))["rows"]
    ids = {r["id"] for r in toc["rules"]}; assert all(p["id"] in ids for p in P), [p["id"] for p in P if p["id"] not in ids]
    allt = [t for r in C.runs() if r["kind"] != "heading" for t in r["toks"]]
    rp = {r["id"]: r["page"] for r in toc["rules"]}; ks = [C.key(w) for w, _ in allt]
    for p in P:   # the occurrence nearest the rule's own page (the example under its rule, not a namesake elsewhere in the book)
        w = C.key(C.HAR.sub("", p["sv"])).split(); n = len(w); hits = []
        for i in range(len(allt) - n + 1):
            if ks[i + 1:i + n] == w[1:] and (ks[i] == w[0] or (len(ks[i]) == len(w[0]) + 1 and ks[i][0] in "وفك" and ks[i][1:] == w[0])): hits.append(i)
        assert hits, ("the probe's letters are not in the source", p["id"], p["sv"])
        i = min(hits, key=lambda i: (abs(allt[i][1] - rp[p["id"]]), i)); p["s"] = " ".join(x for x, _ in allt[i:i + n]); p["page"] = allt[i][1]
        if ks[i] != w[0]: p["pre"] = ks[i][0]
    pin = [{"s": p["sv"], "w": p["w"]} for p in P]
    if prove:
        tmp = os.path.join(HERE, ".qatr-probes.json"); json.dump(pin, open(tmp, "w", encoding="utf-8"), ensure_ascii=False)
        subprocess.run(["node", os.path.join(HERE, "jana_prove.js"), tmp, CACHE], check=True); os.unlink(tmp)
    res = json.load(open(CACHE, encoding="utf-8")); assert len(res) == len(pin), "proof cache is stale: run without --no-prove"
    err = [(p["id"], v["all"][:120]) for p, v in zip(P, res) if v.get("all", "").startswith("ERR ")]   # the probe itself failed (jana_probe.js): that is no «open» rule
    if err: sys.exit(f"qatr_ledger: {len(err)} of {len(res)} probes failed in the page, nothing written: {err[:3]}")
    rows = []
    for r in toc["rules"]:
        row = {"id": r["id"], "bab": r["bab"], "ar": r["ar"], "page": r["page"], "printed": r["printed"]}
        mine = [(k, p) for k, p in enumerate(P) if p["id"] == r["id"]]
        if not mine: row["status"] = "unprobed"; rows.append(row); continue
        row["probes"] = []; bad = off = False
        for k, p in mine:
            v = res[k]; ok = v["k"] >= 0 and re.search(p["re"], v["line"]) is not None
            row["probes"].append({"s": p["s"], "sv": p["sv"], "page": p["page"], "w": p["w"], "re": p["re"], "ok": ok, "got": v["line"][:240]})
            bad = bad or not ok; off = off or (ok and OFF.search(v["line"]) is not None)
        if bad: row["status"], row["warn"] = "open", True
        else: row["status"] = "offered" if off else "applied"
        rows.append(row)
    c = Counter(("open ⚠" if r.get("warn") else r["status"]) for r in rows)
    doc = {"book": "Sharḥ Qaṭr al-Nadā wa-ball al-ṣadā (Ibn Hishām) — Shamela 6970", "source_file": "research/sources/sharh-qatr-al-nada-src.txt",
           "built_by": "tools/ledger/qatr_ledger.py", "tag": "qatr368", "about": __doc__.split("\n\n", 1)[1].strip(),
           "counts": dict(sorted(c.items())), "rows_total": len(rows), "probes": len(P), "rules_probed": len({p["id"] for p in P}), "entries": rows}
    json.dump(doc, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(rows), json.dumps(doc["counts"], ensure_ascii=False))
if __name__ == "__main__": main()
