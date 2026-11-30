#!/usr/bin/env python3
"""v365-N (tag jana365) — al-Janā al-dānī as a FEEDER: content/rules/coverage_jana.json, on the model of shudhur2_ledger.py (v360-Sh).

  python3 -I tools/ledger/jana_ledger.py             # probe in prototype/reader.html (jana_prove.js / jana_probe.js) and write
  python3 -I tools/ledger/jana_ledger.py --no-prove  # reuse tools/ledger/.jana-proof-cache.json

Rows: every SENSE the book enumerates for a ḥarf (content/rules/toc_jana.json, enumerations of kind «senses»: id J<ḥarf>.<run>.<n>), and
the ḥarf's first line (J<ḥarf>.h) where the book makes no such list or a probe asks for it. Each row carries the book's line verbatim.
Probes (tools/ledger/jana_probes.json, chosen by hand): the book's own example as printed (`s`, proved a substring of the source) and the
same words with OUR vowels (`sv`, never shown, review pending) through SentenceAnalyzer + Murib.line; the particle's line must name the
sense (`re`, letters folded). Status:
    applied  — the vowelled example's line names the sense, alone;
    offered  — it names it beside another face («أو …»): the letters do not decide, the engine offers it among its faces;
    open ⚠   — the engine is silent on the sense or says another (`got` kept);
    unprobed — no example of the book typed here (a verse, a shāhid line, a single word, or a sense of meaning the letters cannot show).
"""
import json, os, re, subprocess, sys
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
TOC, PRB = os.path.join(ROOT, "content/rules/toc_jana.json"), os.path.join(HERE, "jana_probes.json")
OUT, CACHE = os.path.join(ROOT, "content/rules/coverage_jana.json"), os.path.join(HERE, ".jana-proof-cache.json")
SRC = os.path.join(ROOT, "research/sources/al-jana-al-dani-src.txt")
OFF = re.compile(r'(^|[^ء-ي])(او|وقيل|ويجوز)([^ء-ي]|$)')
def main():
    prove = "--no-prove" not in sys.argv
    toc, P = json.load(open(TOC, encoding="utf-8")), json.load(open(PRB, encoding="utf-8"))["rows"]
    src = open(SRC, encoding="utf-8").read(); byp = {p["id"]: p for p in P}
    rows = []
    for e in toc["harfs"]:
        has = False
        for k, r in enumerate(e["enumerations"]):
            if r["kind"] != "senses": continue
            for it in r["items"]:
                has = True; rows.append({"id": f'{e["id"]}.{k}.{it["n"]}', "harf": e["id"], "form": e["form"], "chapter": e["chapter"],
                                         "label": it["label"], "ar": it["line"], "page": it["page"], "printed": it["printed"]})
        if not has or f'{e["id"]}.h' in byp:
            rows.append({"id": f'{e["id"]}.h', "harf": e["id"], "form": e["form"], "chapter": e["chapter"], "label": "(the ḥarf's first line)",
                         "ar": e["head"], "page": e["pages"][0], "printed": e["printed"][0]})
    ids = {r["id"] for r in rows}
    assert all(p["id"] in ids for p in P), [p["id"] for p in P if p["id"] not in ids]
    assert all(r["ar"] in src for r in rows) and all(p["s"] in src for p in P)
    pin = []
    for p in P: pin += [{"s": p["sv"], "w": p["w"]}, {"s": p["s"], "w": p["w"]}]
    if prove:
        tmp = os.path.join(HERE, ".jana-probes.json"); json.dump(pin, open(tmp, "w", encoding="utf-8"), ensure_ascii=False)
        subprocess.run(["node", os.path.join(HERE, "jana_prove.js"), tmp, CACHE], check=True); os.unlink(tmp)
    res = json.load(open(CACHE, encoding="utf-8")); assert len(res) == len(pin), "proof cache is stale: run without --no-prove"
    for r in rows:
        p = byp.get(r["id"])
        if not p:
            r["status"] = "unprobed"; continue
        k = P.index(p); v, pr = res[2 * k], res[2 * k + 1]
        ok = v["k"] >= 0 and re.search(p["re"], v["line"]) is not None
        r["probe"] = {"s": p["s"], "sv": p["sv"], "w": p["w"], "re": p["re"], "got": v["line"][:240], "printed_ok": pr["k"] >= 0 and re.search(p["re"], pr["line"]) is not None}
        if not ok: r["status"], r["warn"] = "open", True
        else: r["status"] = "offered" if OFF.search(v["line"]) else "applied"
        if "زائده لتوكيد" in v["line"] or "حرف نداء" in v["line"]: pass
    c = Counter(("open ⚠" if r.get("warn") else r["status"]) for r in rows)
    doc = {"book": "al-Janā al-dānī fī ḥurūf al-maʿānī (al-Murādī) — Shamela 26099", "source_file": "research/sources/al-jana-al-dani-src.txt",
           "built_by": "tools/ledger/jana_ledger.py", "tag": "jana365", "about": __doc__.split("\n\n", 1)[1].strip(),
           "counts": dict(sorted(c.items())), "rows_total": len(rows), "probed": len(P), "entries": rows}
    json.dump(doc, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(rows), json.dumps(doc["counts"], ensure_ascii=False))
if __name__ == "__main__": main()
