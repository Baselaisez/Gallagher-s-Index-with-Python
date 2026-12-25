#!/usr/bin/env python3
"""v368-M (tag mughni368) — content/rules/join_harf.json: Mughnī al-labīb's Bāb 1 joined, particle by particle, to al-Janā al-dānī's map.

  python3 -I tools/ledger/mughni_join.py

For every particle both books head (PAIRS, by hand: the hamza's seat and the shadda keep إنْ / إنّ, أَمَا / أمّا … apart), the two
books' SENSES are set side by side through content/rules/harf_concepts.json (OURS, review pending — what each book's own label says):
    agree   — both books list the sense (their names may differ: «التعليل» / «السببية» — both names are kept, never merged);
    m_only  — Mughnī lists it, al-Janā's list for this particle does not («Mughnī adds»);
    j_only  — al-Janā lists it, Mughnī's does not;
    unpaired — a listed item our concept table does not name (shown under its own book, claimed for neither side).
A book that makes NO list for the particle is not compared (rows stay under the book that has them, kind «list in one book»).
Disputes are NOT inferred: tools/ledger/harf_khilaf.json (by hand) gives the rows where a book speaks of a khilāf, each side's sentence
cut from its own source file and proved here. Nothing in this file is composed: ids point into toc_mughni.json / toc_jana.json."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mughni_common import ROOT, SRC, key, fold, lines, printed
JSRC = os.path.join(ROOT, "research/sources/al-jana-al-dani-src.txt")
OUT = os.path.join(ROOT, "content/rules/join_harf.json")
PAIRS = {"M1": ["J1"], "M2": ["J21"], "M3": ["J55"], "M4": ["J46"], "M5": ["J47"], "M6": ["J18"], "M7": ["J19"], "M8": ["J51"], "M9": ["J52"],
         "M10": ["J17"], "M11": ["J16"], "M12": ["J50"], "M13": ["J80"], "M14": ["J81"], "M15": ["J20"], "M16": ["J48"], "M17": ["J79"],
         "M18": ["J78"], "M19": ["J49"], "M20": ["J23"], "M21": ["J22"], "M23": ["J15"], "M24": ["J77"], "M26": ["J84"], "M27": ["J2"],
         "M28": ["J56"], "M29": ["J24"], "M30": ["J57"], "M32": ["J58"], "M33": ["J3"], "M34": ["J59"], "M36": ["J61"], "M37": ["J60"],
         "M38": ["J86"], "M39": ["J85"], "M41": ["J62"], "M42": ["J63"], "M43": ["J4"], "M44": ["J64"], "M47": ["J65"], "M48": ["J67"],
         "M49": ["J26"], "M51": ["J66"], "M56": ["J6"], "M57": ["J27"], "M58": ["J28"], "M60": ["J7"], "M61": ["J30"], "M62": ["J29"],
         "M65": ["J88"], "M66": ["J87"], "M70": ["J8"], "M71": ["J34"], "M72": ["J69"], "M73": ["J33"], "M74": ["J92"], "M75": ["J93"],
         "M76": ["J31"], "M77": ["J91"], "M78": ["J32"], "M79": ["J70"], "M80": ["J89"], "M81": ["J96"], "M82": ["J90"], "M83": ["J71"],
         "M84": ["J39"], "M85": ["J37"], "M87": ["J94"], "M88": ["J36"], "M89": ["J73"], "M90": ["J72", "J35"], "M91": ["J10"], "M92": ["J74"],
         "M93": ["J11"], "M94": ["J41"], "M95": ["J40"], "M96": ["J42"], "M97": ["J12"], "M98": ["J43"], "M99": ["J13"], "M100": ["J14"],
         "M101": ["J45"]}

def concepts():
    C = json.load(open(os.path.join(ROOT, "content/rules/harf_concepts.json"), encoding="utf-8"))["concepts"]
    R = [(c[0], re.compile(c[1])) for c in C]
    def of(label):
        k = key(label)
        if not k.strip(): return None
        for cid, rx in R:
            if rx.search(k): return cid
        return None
    return C, of

def main():
    tm = json.load(open(os.path.join(ROOT, "content/rules/toc_mughni.json"), encoding="utf-8"))
    tj = json.load(open(os.path.join(ROOT, "content/rules/toc_jana.json"), encoding="utf-8"))
    C, of = concepts(); msrc = open(SRC, encoding="utf-8").read(); jsrc = open(JSRC, encoding="utf-8").read()
    ME = {e["id"]: e for e in tm["entries"]}; JE = {e["id"]: e for e in tj["harfs"]}
    def m_items(e): return [(f'{e["id"]}.{r["k"]}.{it["n"]}', it) for r in e["enumerations"] if r["kind"] == "senses" for it in r["items"]]
    def j_items(e): return [(f'{e["id"]}.{k}.{it["n"]}', it) for k, r in enumerate(e["enumerations"]) if r["kind"] == "senses" for it in r["items"]]
    pairs = []; tot = {"agree": 0, "agree_names_differ": 0, "m_only": 0, "j_only": 0, "unpaired_m": 0, "unpaired_j": 0}
    for mid, jids in PAIRS.items():
        m = ME[mid]; mi = m_items(m); ji = [x for j in jids for x in j_items(JE[j])]
        row = {"m": mid, "j": jids, "m_n": len(mi), "j_n": len(ji), "rows": []}
        if not mi or not ji:
            row["kind"] = "both head it; " + ("neither lists senses" if not mi and not ji else "only Mughnī lists senses" if mi else "only al-Janā lists senses")
            pairs.append(row); continue
        mc = {}; jc = {}; mu = []; ju = []
        for i, it in mi:
            c = of(it["label"]); (mc.setdefault(c, []).append(i) if c else mu.append(i))
        for i, it in ji:
            c = of(it["label"]); (jc.setdefault(c, []).append(i) if c else ju.append(i))
        lab_m = {i: key(it["label"]) for i, it in mi}; lab_j = {i: key(it["label"]) for i, it in ji}
        order = [c[0] for c in C]
        for c in sorted(set(mc) | set(jc), key=order.index):
            a, b = mc.get(c, []), jc.get(c, [])
            if a and b:
                same = any(re.sub(r'^(ان (تكون|يكون) )?(ال|لل)?', '', lab_m[x]).split(" ")[0] == re.sub(r'^(ان (تكون|يكون) )?(ال|لل)?', '', lab_j[y]).split(" ")[0] for x in a for y in b)
                row["rows"].append({"c": c, "kind": "agree", "names_differ": not same, "m": a, "j": b})
                tot["agree"] += 1; tot["agree_names_differ"] += 0 if same else 1
            elif a: row["rows"].append({"c": c, "kind": "m_only", "m": a, "j": []}); tot["m_only"] += 1
            else: row["rows"].append({"c": c, "kind": "j_only", "m": [], "j": b}); tot["j_only"] += 1
        row["unpaired_m"] = mu; row["unpaired_j"] = ju; tot["unpaired_m"] += len(mu); tot["unpaired_j"] += len(ju)
        row["kind"] = "compared"
        pairs.append(row)
    # ── the khilāf rows (by hand), each side cut from its own source file
    K = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "harf_khilaf.json"), encoding="utf-8"))["rows"]
    L = lines(); khilaf = []
    pg = {}
    for i, (p, pr, l) in enumerate(L): pg.setdefault(p, []).append(i)
    for k in K:
        m = ME[k["m"]]; j = JE[k["j"]]; kq = key(k["m_ar"]); hit = None
        for p in range(m["pages"][0], m["pages"][1] + 1):
            for i in pg.get(p, []):
                f, mp = fold(L[i][2]); q = f.find(kq)
                if q >= 0: hit = (L[i][2][mp[q]:mp[q + len(kq) - 1] + 1], p); break
            if hit: break
        assert hit, ("khilāf: Mughnī's sentence not in the entry", k["id"])
        r = {"id": k["id"], "m": k["m"], "j": k["j"], "kind": k["kind"], "concept": k["concept"], "m_ar": hit[0], "m_page": hit[1], "m_printed": printed(hit[1]),
             "en": k["en"], "tr": k["tr"]}
        if k["j_ar"] == "@intro":
            run = next(r2 for r2 in j["enumerations"] if r2["kind"] == "senses"); r["j_ar"] = run["intro"]; r["j_page"] = run["items"][0]["page"]
        elif k["j_ar"] == "@only":
            pr = next(x for x in pairs if x["m"] == k["m"]); r["j_items"] = [i for x in pr["rows"] if x["kind"] == "j_only" for i in x["j"]] + pr.get("unpaired_j", [])
            r["j_ar"] = ""; r["j_page"] = j["pages"][0]
        else:
            # al-Janā's sentence inside the ḥarf's pages
            a = jsrc.find(f'=== p. {j["pages"][0]} ('); z = jsrc.find(f'=== p. {j["pages"][1] + 1} ('); z = len(jsrc) if z < 0 else z
            q = jsrc.find(k["j_ar"], a, z); assert q >= 0, ("khilāf: al-Janā's sentence not in the ḥarf", k["id"])
            r["j_ar"] = k["j_ar"]; r["j_page"] = int(re.findall(r'=== p\. (\d+) \(', jsrc[:q])[-1])
        assert r["m_ar"] in msrc and (not r["j_ar"] or r["j_ar"] in jsrc)
        khilaf.append(r)
    paired_j = {j for js in PAIRS.values() for j in js}
    doc = {"about": __doc__.split("\n\n", 1)[1].strip(), "tag": "mughni368", "review": "pending",
           "pairs": pairs, "khilaf": khilaf,
           "m_only_entries": [e["id"] for e in tm["entries"] if e["id"] not in PAIRS],
           "j_only_harfs": [e["id"] for e in tj["harfs"] if e["id"] not in paired_j],
           "counts": {"pairs": len(pairs), "compared": sum(1 for p in pairs if p["kind"] == "compared"), **tot, "khilaf": len(khilaf),
                      "khilaf_dispute": sum(1 for k in khilaf if k["kind"] == "dispute"),
                      "m_only_entries": len(tm["entries"]) - len(PAIRS), "j_only_harfs": len(tj["harfs"]) - len(paired_j)}}
    json.dump(doc, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(OUT, json.dumps(doc["counts"], ensure_ascii=False), os.path.getsize(OUT))
if __name__ == "__main__": main()
