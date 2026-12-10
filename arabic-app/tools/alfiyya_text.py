#!/usr/bin/env python3
"""v371-X — the Alfiyya course's explanations (content/rules/alfiyya_course_text.json): validate them against the course and stamp the pages.

    python3 tools/alfiyya_text.py                 # validate; stamp each run's page (p) from the course file; rewrite the JSON
    python3 tools/alfiyya_text.py --import DIR    # first rebuild the JSON from hand-written batch files DIR/b*.txt
                                                  # (lines «U07», «S ¦ en ¦ tr» = the unit's summary, «115-117 ¦ en ¦ tr» = a run of verses)

The texts are OURS (en + tr, pending-scholarly-review): per unit a summary, and per RUN of verse groups one or two sentences that say what
those verses rule — an explanation that follows Ibn ʿAqīl's sharḥ, not a translation of it. A run starts on a verse group's first verse and
ends on a group's last verse (alfiyya_course.json `vg`); the runs of a unit cover every verse once, in order. `p` = Ibn ʿAqīl's page for the
run: the first group's explaining sentence's page (`rp`), else the first verse's page — stamped here, never typed."""
import glob, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
COURSE = os.path.join(ROOT, "content/rules/alfiyya_course.json"); TEXT = os.path.join(ROOT, "content/rules/alfiyya_course_text.json")
ABOUT = ("v371-X — the Alfiyya course's explanations, en + tr: per unit a summary (sum) and, per run of verse groups, what the verses say (x: v = "
         "first and last verse, p = Ibn ʿAqīl's page for the run, stamped by tools/alfiyya_text.py). OUR words about the book's content, following "
         "Ibn ʿAqīl's sharḥ; an explanation, not a translation of the sharḥ. Where the schools differ the sides are named.")
def read_batches(d):
    out = {}; cur = None
    for f in sorted(glob.glob(os.path.join(d, "b*.txt"))):
        for ln in open(f, encoding="utf-8").read().split("\n"):
            ln = ln.strip()
            if not ln: continue
            if re.fullmatch(r"U\d\d", ln): cur = ln; out[cur] = {"sum": None, "x": []}; continue
            a, en, tr = [p.strip() for p in ln.split("¦")]
            if a == "S": out[cur]["sum"] = {"en": en, "tr": tr}
            else:
                m = re.fullmatch(r"(\d+)(?:-(\d+))?", a); out[cur]["x"].append({"v": [int(m.group(1)), int(m.group(2) or m.group(1))], "en": en, "tr": tr})
    return out
def check(units, C):
    err = []; U = {u["id"]: u for u in C["units"]}
    for uid in U:
        if uid not in units: err.append(uid + ": no text")
    for uid, t in units.items():
        u = U.get(uid)
        if not u: err.append(uid + ": no such unit"); continue
        starts = {g["v"][0]: g for g in u["vg"]}; ends = {g["v"][-1] for g in u["vg"]}; exp = u["vg"][0]["v"][0]
        if not (t.get("sum") and t["sum"].get("en") and t["sum"].get("tr")): err.append(uid + ": summary not bilingual")
        for it in t["x"]:
            a, b = it["v"]
            if a != exp or a not in starts or b not in ends: err.append("%s: run %d-%d does not sit on the verse groups (expected a start at %d)" % (uid, a, b, exp))
            if not (it.get("en") and it.get("tr")): err.append("%s: run %d not bilingual" % (uid, a))
            g = starts.get(a); it["p"] = (g or {}).get("rp") or C["verses"][str(a)]["page"]
            exp = b + 1
        if exp != u["vg"][-1]["v"][-1] + 1: err.append("%s: the runs end at %d, the unit at %d" % (uid, exp - 1, u["vg"][-1]["v"][-1]))
    return err
def main():
    C = json.load(open(COURSE, encoding="utf-8"))
    if "--import" in sys.argv: units = read_batches(sys.argv[sys.argv.index("--import") + 1])
    else: units = json.load(open(TEXT, encoding="utf-8"))["units"]
    err = check(units, C)
    if err:
        print("\n".join(err[:30])); sys.exit(1)
    doc = {"about": ABOUT, "review": "pending-scholarly-review", "tag": "x371",
           "counts": {"units": len(units), "runs": sum(len(t["x"]) for t in units.values()), "verses": sum(it["v"][1] - it["v"][0] + 1 for t in units.values() for it in t["x"])},
           "units": {k: units[k] for k in sorted(units)}}
    json.dump(doc, open(TEXT, "w", encoding="utf-8"), ensure_ascii=False, indent=0, separators=(",", ":"))
    print(TEXT, json.dumps(doc["counts"]), os.path.getsize(TEXT))
if __name__ == "__main__": main()
