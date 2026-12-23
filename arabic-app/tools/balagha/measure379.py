# -*- coding: utf-8 -*-
"""(v379-BAL) THE FIXED MEASURE of the figure reading.  measure379.py rows2.jsonl OUTDIR [--write content/eval/balagha379_held.json]

Written down BEFORE any engine or model was changed or trained on the new rows. Rows come from extract379.py + confirm379.py.
GRADES  A = two authors at least put the example under the same figure and this author's words point at it; B = one author, his words point at it.
        (hand-read sample, seed 3792, 60 each: A 56 right, B 50.) Rows that only stand in a chapter, blamed examples and rows under four words are out.
HELD    four whole books: al-Rummānī, al-ʿAskarī, Ibn Rashīq, al-ʿAbbāsī (Maʿāhid, his own «والشاهد فيه»). One item = one example; gold = every figure a held book
        gives it; `lenient` = also what the other books give it. A training row is thrown out when it is a held example (either hemistich, or the same verse
        of the Qurʾān) or shares four words in a row with one.
KINDS   scored: at least 5 held and 15 training examples.
MEASURES (fixed)
 M1 model: top-1, top-3, macro-F1 over the scored kinds, against the simple guess (the three commonest training kinds), 2,000 bootstrap draws over items.
    It stays on the page only if top-3 beats the simple guess by 10 points at least, the lower end of the 95 % interval of the difference is above 0, and what is
    SHOWN (its own bar) is right 80 of 100 times. Else it comes off the page.
 M2 rule engines: per figure, how many held examples of it the engine names (recall) and how often a claim falls on an example no book gives that figure (false
    claims per 100 other examples); «certain» claims apart. Controls: the sentences of the stories of levels 1-3. A new rule may not add a false certain claim.
 M3 course: notes a level-3 reader can open; sentences of level 1-3 stories marked with a figure, its reason and its book; terms explained before use."""
import collections, json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import books379 as K
from confirm379 import keys, k1
MINH, MINT = 5, 15
def grade(r):
    if not r.get("kind") or r.get("bad") or r.get("short") or r["form"] == "prose" or not r["cue"]: return None
    return "A" if r["by"] > 1 or r["book"] == "abbasi" else "B"
def split(R):
    H = collections.defaultdict(lambda: dict(gold=set(), rows=[], len=set())); g4 = set()
    for r in R:
        if r["role"] != "held": continue
        if r["form"] != "quran":
            w = [k1(x) for x in K.fold(r["text"]).split()]; g4 |= {tuple(w[i:i + 4]) for i in range(len(w) - 3)}
        if grade(r): h = H[r["ex"]]; h["gold"].add(r["kind"]); h["rows"].append(r)
    heldex = {r["ex"] for r in R if r["role"] == "held"}; T = []; drop = 0
    for r in R:
        if r["role"] != "train" or not grade(r): continue
        w = [k1(x) for x in K.fold(r["text"]).split()] if r["form"] != "quran" else []
        if r["ex"] in heldex or any(tuple(w[i:i + 4]) in g4 for i in range(len(w) - 3)): drop += 1; continue
        T.append(r)
    for r in R:
        if r["ex"] in H and r.get("kind"): H[r["ex"]]["len"].add(r["kind"])
    ct = collections.Counter(); seen = set()
    for r in T:
        if (r["ex"], r["kind"]) not in seen: seen.add((r["ex"], r["kind"])); ct[r["kind"]] += 1
    ch = collections.Counter(k for h in H.values() for k in h["gold"])
    KS = sorted(k for k in ch if ch[k] >= MINH and ct[k] >= MINT)
    return H, T, KS, ch, ct, drop
DEV = ("usama", "ibn-abi-al-isba", "subki", "dasuqi", "jurjani-asrar")   # whole TRAINING books on which rules and models are tried between two readings of the held set
def dev(T, KS, out):
    """work set: the examples of the DEV books (as in the held set, one item = one example); `lenient` = what any training book gives it. The held books are not looked at."""
    I = collections.defaultdict(lambda: dict(gold=set(), rows=[])); L = collections.defaultdict(set)
    for r in T:
        L[r["ex"]] |= {r["kind"]}
        if r["book"] in DEV: I[r["ex"]]["gold"].add(r["kind"]); I[r["ex"]]["rows"].append(r)
    items = [dict(id=v["rows"][0]["id"], form=v["rows"][0]["form"], text=v["rows"][0]["text"], gold=sorted(v["gold"]), lenient=sorted(L[x] | v["gold"]), grade=grade(v["rows"][0]), ex=x, book=v["rows"][0]["book"]) for x, v in sorted(I.items()) if v["gold"] & set(KS)]
    simple = [k for k, _ in collections.Counter(r["kind"] for r in T if r["book"] not in DEV).most_common() if k in KS][:3]
    pathlib.Path(out).write_text(json.dumps(dict(kinds=KS, simple=simple, items=items), ensure_ascii=False), encoding="utf-8"); print("dev", len(items), "simple", simple)
def main():
    R = [json.loads(l) for l in open(sys.argv[1], encoding="utf-8")]; H, T, KS, ch, ct, drop = split(R)
    items = {x: h for x, h in H.items() if h["gold"] & set(KS)}; top3 = [k for k, _ in ct.most_common() if k in KS][:3]
    print("held examples", len(H), "scored", len(items), "training rows", len(T), "dropped as held", drop, "kinds", len(KS))
    print("kind held/train:", {k: (ch[k], ct[k]) for k in sorted(KS, key=lambda k: -ch[k])})
    print("simple guess", top3, "top-1 %.1f top-3 %.1f" % (100 * sum(top3[0] in h["gold"] for h in items.values()) / len(items), 100 * sum(bool(set(top3) & h["gold"]) for h in items.values()) / len(items)))
    out = pathlib.Path(sys.argv[2]); out.mkdir(exist_ok=True)
    if "--dev" in sys.argv: return dev(T, KS, sys.argv[sys.argv.index("--dev") + 1])
    with open(out / "held.jsonl", "w", encoding="utf-8") as o:
        for x, h in sorted(items.items()):
            r = sorted(h["rows"], key=lambda r: (grade(r), r["id"]))[0]
            o.write(json.dumps(dict(id=r["id"], form=r["form"], text=r["text"], gold=sorted(h["gold"]), lenient=sorted(h["len"]), grade=grade(r), book=r["book"], page="%s:%s" % (r["vol"], r["page"])), ensure_ascii=False) + "\n")
    with open(out / "train.jsonl", "w", encoding="utf-8") as o:
        for r in T: o.write(json.dumps(r, ensure_ascii=False) + "\n")
    if "--write" in sys.argv:
        rows = [json.loads(l) for l in open(out / "held.jsonl", encoding="utf-8")]
        head = dict(note="v379-BAL: the fixed measure of the figure reading; see tools/balagha/measure379.py. Never a training row. form quran = sura:aya:word-sura:aya:word", kinds=KS, simple=top3)
        pathlib.Path(sys.argv[sys.argv.index("--write") + 1]).write_text(json.dumps(head, ensure_ascii=False)[:-1] + ', "items": [\n' + ",\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n]}\n", encoding="utf-8")
if __name__ == "__main__": main()
