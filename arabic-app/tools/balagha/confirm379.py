# -*- coding: utf-8 -*-
"""(v379-BAL) Which examples stand in several books, and do the books say the same figure?  confirm379.py rows.jsonl out.jsonl
One example = one verse (its first line, letters without the weak ones) or one Qurʾān run (sūra:āya) or one phrase. `by` = the AUTHORS who give it this kind (two books of one
author are one voice), `schools` = their traditions (books379.BOOKS: a commentary on the Talkhīṣ repeats the Talkhīṣ), `other` = the kinds others give it: kept, not settled."""
import collections, json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import books379 as K
def k1(w): return re.sub("[ءئؤ]", "", re.sub("[ويا]", "", w)) or w
def keys(r):
    """a verse may be met by either hemistich of its first line"""
    if r["form"] == "quran": a = r["text"].split("-")[0].split(":"); return ["q%s:%s" % (a[0], a[1])]
    if r["form"] == "prose": return ["p" + "".join(k1(w) for w in K.fold(r["text"]).split())]
    out = []
    for l in r["text"].split(" / "):
        for h in l.split(" … "):
            w = K.fold(h).split()
            if len(w) >= 3: out.append("v" + "".join(k1(x) for x in w))
    return out[:4]
def main():
    R = [json.loads(l) for l in open(sys.argv[1], encoding="utf-8")]; up = {}
    def find(x):
        while up.setdefault(x, x) != x: x = up[x]
        return x
    for i, r in enumerate(R):
        ks = keys(r) or ["r%d" % i]
        for q in ks: up[find(q)] = find(ks[0])
        r["_k"] = ks[0]
    G = collections.defaultdict(list)
    for r in R: r["ex"] = find(r.pop("_k")); G[r["ex"]].append(r)
    for g in G.values():
        for r in g:
            if "kind" not in r: r["by"] = 0; continue
            same = [x for x in g if x.get("kind") == r["kind"]]
            r["by"] = len({K.BOOKS[x["sid"]][1] for x in same}); r["schools"] = len({K.BOOKS[x["sid"]][4] for x in same}); r["other"] = sorted({x["kind"] for x in g if x.get("kind") not in (None, r["kind"])})
    with open(sys.argv[2], "w", encoding="utf-8") as o:
        for r in R: o.write(json.dumps(r, ensure_ascii=False) + "\n")
    E = collections.defaultdict(lambda: collections.Counter())
    for r in R:
        if "kind" in r: E[r["kind"]][r["ex"]] = max(E[r["kind"]][r["ex"]], r["by"])
    print("examples", len(G), "rows", len(R)); print({k: [len(v), sum(1 for x in v.values() if x > 1), sum(1 for x in v.values() if x > 2)] for k, v in sorted(E.items(), key=lambda z: -len(z[1]))})
if __name__ == "__main__": main()
