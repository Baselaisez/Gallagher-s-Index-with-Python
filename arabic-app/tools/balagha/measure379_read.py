# -*- coding: utf-8 -*-
"""(v379-BAL) counts the claims engines379.js wrote:  measure379_read.py OUT.json  → M1 (the page's model) and M2 (the rule engines) of measure379.py.
recall = held examples of the figure that the engine names; false = claims on held examples to which NO book gives that figure, per 100 of them (a figure no
book mentions may still be there: an upper bound); plain = claims per 100 plain story sentences of levels 1-3 (the same caveat); c = the claims marked certain."""
import collections, json, pathlib, random, sys
E = json.loads((pathlib.Path(sys.argv[3]) if sys.argv[2:3] == ["--dev"] else pathlib.Path(__file__).resolve().parents[2] / "content/eval/balagha379_held.json").read_text(encoding="utf-8")); G = {r["id"]: r for r in E["items"]}
O = json.load(open(sys.argv[1], encoding="utf-8")); H = [o for o in O if o["set"] == "held" and o["id"] in G]; C = [o for o in O if o["set"] == "control"]
def kind(e, k):
    k = k if isinstance(k, str) else ""
    if e == "TashbihEngine": return "tashbih"
    if e == "MajazEngine": return {"istiara": "istiara", "makniyya": "istiara", "takhyiliyya": "istiara", "aqli": "majaz-aqli"}.get(k)
    return {"KinayaEngine": "kinaya", "HadhfEngine": "hadhf", "QasrEngine": "qasr", "TaqdimEngine": "taqdim", "IstifhamEngine": "istifham", "WaslEngine": "wasl-fasl"}.get(e) or k or None
def claims(o, sure): return {kind(c[0], c[1]) for c in o["claims"] if isinstance(c[1], str) and c[1] != "ERR" and not c[1].endswith("~faint") and (not sure or c[3] == 1)} - {None}
print("items", len(H), "of", len(G), "controls", len(C), "engine errors", sum(c[1] == "ERR" for o in O for c in o["claims"]))
gold = lambda o: set(G[o["id"]]["gold"]); wide = lambda o: set(G[o["id"]]["lenient"]) | gold(o); allk = {k for o in H for k in claims(o, False)}
for k in E["kinds"]:
    P = [o for o in H if k in gold(o)]; N = [o for o in H if k not in wide(o)]; row = []
    for s in (False, True): row.append("%3d/%-3d false %4.1f plain %4.1f" % (sum(k in claims(o, s) for o in P), len(P), 100 * sum(k in claims(o, s) for o in N) / len(N), 100 * sum(k in claims(o, s) for o in C) / len(C)))
    if k in allk: print("%-16s any %s | certain %s" % (k, *row))
print("no engine names:", " ".join(k for k in E["kinds"] if k not in allk))
hit = lambda s: sum(bool(claims(o, s) & gold(o)) for o in H); wrong = lambda s: sum(bool(claims(o, s) - wide(o)) for o in H)
print("any claim right: %d of %d (%.1f), with a claim no book gives: %d; certain: right %d, not given %d; plain sentences with a certain claim: %d of %d" % (hit(False), len(H), 100 * hit(False) / len(H), wrong(False), hit(True), wrong(True), sum(bool(claims(o, True)) for o in C), len(C)))
if not any(o["model"] for o in H): sys.exit()
t3 = [[p["kind"] for p in (o["model"] or {}).get("probs", [])] for o in H]; a = [bool(set(t[:3]) & gold(o)) for t, o in zip(t3, H)]; b = [bool(set(E["simple"]) & gold(o)) for o in H]; n = len(H)
random.seed(379); D = []
for _ in range(2000):
    I = [random.randrange(n) for _ in range(n)]; D.append(100 * sum(a[i] - b[i] for i in I) / n)
D.sort(); own = {k for t in t3 for k in t}; I = [i for i, o in enumerate(H) if gold(o) & own]
print("MODEL top-1 %.1f top-3 %.1f | simple guess top-3 %.1f | difference 95 %%: %.1f .. %.1f" % (100 * sum(t[:1] != [] and t[0] in gold(o) for t, o in zip(t3, H)) / n, 100 * sum(a) / n, 100 * sum(b) / n, D[50], D[1949]))
print("  only the %d items whose figure the model knows: top-3 %.1f" % (len(I), 100 * sum(a[i] for i in I) / len(I)))
CT = json.loads((pathlib.Path(__file__).resolve().parents[2] / "content/models/figure_model.json").read_text(encoding="utf-8")).get("counts") or {}      # the page's own gate: shown368
S = [({p["kind"] for p in o["model"]["probs"][:3] if CT.get(p["kind"], 0) >= 5 and p["p"] >= .5}, o) for o in H if o["shown"]]
print("  shown on %d held items (%d names), a name right on %d, on %d a book gives one; on %d of %d plain sentences" % (len(S), sum(len(k) for k, _ in S), sum(bool(k & gold(o)) for k, o in S), sum(bool(k & wide(o)) for k, o in S), sum(bool(o["shown"]) for o in C), len(C)))
