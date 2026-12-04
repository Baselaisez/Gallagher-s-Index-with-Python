#!/usr/bin/env python3
"""v368-M (tag mughni368) — the two particle books as FEEDERS, built together in ONE page session:

  python3 -I tools/ledger/harf_ledger.py             # probe in prototype/reader.html (mughni_prove.js / mughni_probe.js) and write
  python3 -I tools/ledger/harf_ledger.py --no-prove  # reuse tools/ledger/.harf-proof-cache.json

  content/rules/coverage_jana.json   — al-Janā al-dānī (v365-N's ledger, same ids and row shape; now every sense with a prose example
                                       or an āya of the book's own is probed, not only the 60 hand probes);
  content/rules/coverage_mughni.json — Mughnī al-labīb: «bab1» the senses of Bāb 1 (ids M<entry>.<run>.<n>), «bab2» the book's own
                                       examples of the seven sentences with no maḥall and the seven with one, against
                                       JumlaMahallEngine (owned by the naḥw lane: its misses are handed over, not fixed here).

Statuses (tools/ledger/harf_probes.py): applied · offered · by sense · open ⚠ · unprobed. A hand probe (jana_probes.json,
mughni_probes.json: the book's example with OUR vowels, `sv`, never shown, review pending) overrides the automatic one (the example
typed as printed, no vowels: `as_typed`)."""
import json, os, re, subprocess, sys
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import harf_probes as hp
R = lambda p: os.path.join(ROOT, p)
CACHE = os.path.join(HERE, ".harf-proof-cache.json")
CLEAN = lambda s: re.sub(r'\s+', ' ', re.sub(r'[،:.؛"!?؟]', ' ', s)).strip()

def main():
    prove = "--no-prove" not in sys.argv
    tj = json.load(open(R("content/rules/toc_jana.json"), encoding="utf-8")); tm = json.load(open(R("content/rules/toc_mughni.json"), encoding="utf-8"))
    jsrc = open(R("research/sources/al-jana-al-dani-src.txt"), encoding="utf-8").read()
    msrc = open(R("research/sources/mughni-al-labib-src.txt"), encoding="utf-8").read(); mkey = hp.key(msrc)
    JP = json.load(open(os.path.join(HERE, "jana_probes.json"), encoding="utf-8"))["rows"]
    MPf = os.path.join(HERE, "mughni_probes.json"); MP = json.load(open(MPf, encoding="utf-8"))["rows"] if os.path.exists(MPf) else []
    B2 = json.load(open(os.path.join(HERE, "mughni_b2_probes.json"), encoding="utf-8"))["rows"]
    of = hp.concepts()
    aj = hp.auto_jana(tj, skip={p["id"] for p in JP}, src=jsrc); am = hp.auto_mughni(tm, skip={p["id"] for p in MP})
    assert all(p["s"] in jsrc for p in JP) and all(hp.key(p["s"]) in mkey for p in MP)
    for p in B2: assert all(hp.key(s) in mkey for s in p["s"] + [p["book"]]), p["id"]
    sets = {"jana_hand": [{"s": p["sv"], "w": p["w"]} for p in JP], "jana_auto": [{"s": CLEAN(x["s"]), "w": x["w"]} for x in aj if "s" in x],
            "mughni_hand": [{"s": p["sv"], "w": p["w"]} for p in MP], "mughni_auto": [{"s": CLEAN(x["s"]), "w": x["w"]} for x in am if "s" in x],
            "b2": [{"s": p["sv"], "at": p["at"]} for p in B2], "b2_typed": [{"s": " ".join(p["s"]), "at": p["at"]} for p in B2]}
    if prove:
        tmp = os.path.join(HERE, ".harf-probes.json"); json.dump(sets, open(tmp, "w", encoding="utf-8"), ensure_ascii=False)
        subprocess.run(["node", os.path.join(HERE, "mughni_prove.js"), tmp, CACHE], check=True); os.unlink(tmp)
    res = json.load(open(CACHE, encoding="utf-8"))
    assert all(len(res[k]) == len(sets[k]) for k in sets), "proof cache is stale: run without --no-prove"

    def ledger(rows, hand, hres, auto, ares):
        byh = {p["id"]: (p, hres[k]) for k, p in enumerate(hand)}
        ok = [x for x in auto if "s" in x]; bya = {x["id"]: (x, ares[k]) for k, x in enumerate(ok)}; why = {x["id"]: x["why"] for x in auto if "s" not in x}
        for r in rows:
            c = of(r["label"]) if r["label"] and not r["label"].startswith("(") else None
            r["concept"] = c[0] if c else None
            if r["id"] in byh:
                p, v = byh[r["id"]]; st, warn, note = hp.judge(c, v, p["re"])
                r["probe"] = {"s": p["s"], "sv": p["sv"], "w": p["w"], "re": p["re"], "got": v["line"][:240], "by": "hand"}
            elif r["id"] in bya:
                x, v = bya[r["id"]]; st, warn, note = hp.judge(c, v)
                if st == "open":      # typed as printed (no vowels) the engine did not name it: not a fair probe — only OUR vowels decide a ⚠
                    st, warn, note = "unprobed", False, "typed as printed (no vowels) the engine does not name the sense — not vowelled by hand yet"
                r["probe"] = {"s": x["s"], "sv": CLEAN(x["s"]), "w": x["w"], "re": (c[4] if c else ""), "got": v["line"][:240], "by": "auto", "as_typed": True}
            else:
                st, warn, note = "unprobed", False, why.get(r["id"], "")
            r["status"] = st
            if warn: r["warn"] = True
            if note: r["note"] = note
        return rows

    # ── al-Janā
    rows = []; byp = {p["id"] for p in JP}
    for e in tj["harfs"]:
        has = False
        for k, r in enumerate(e["enumerations"]):
            if r["kind"] != "senses": continue
            for it in r["items"]:
                has = True; rows.append({"id": f'{e["id"]}.{k}.{it["n"]}', "harf": e["id"], "form": e["form"], "chapter": e["chapter"],
                                         "label": it["label"], "ar": it["line"], "page": it["page"], "printed": it["printed"]})
        if not has or f'{e["id"]}.h' in byp:
            rows.append({"id": f'{e["id"]}.h', "harf": e["id"], "form": e["form"], "chapter": e["chapter"], "label": "(the ḥarf's first line)",
                         "ar": e["head"], "page": e["pages"][0], "printed": e["printed"][0]})
    ids = {r["id"] for r in rows}; assert all(p["id"] in ids for p in JP), [p["id"] for p in JP if p["id"] not in ids]
    assert all(r["ar"] in jsrc for r in rows)
    rows = ledger(rows, JP, res["jana_hand"], aj, res["jana_auto"])
    cj = Counter(("open ⚠" if r.get("warn") else r["status"]) for r in rows)
    doc = {"book": "al-Janā al-dānī fī ḥurūf al-maʿānī (al-Murādī) — Shamela 26099", "source_file": "research/sources/al-jana-al-dani-src.txt",
           "built_by": "tools/ledger/harf_ledger.py (v368-M; v365-N's jana_ledger.py now calls it)", "tag": "jana365", "about": __doc__.split("\n\n", 1)[1].strip(),
           "counts": dict(sorted(cj.items())), "rows_total": len(rows), "probed": sum(1 for r in rows if r.get("probe")),
           "probed_by_hand": len(JP), "entries": rows}
    json.dump(doc, open(R("content/rules/coverage_jana.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("jana", len(rows), json.dumps(doc["counts"], ensure_ascii=False))

    # ── Mughnī, Bāb 1
    rows = []
    for e in tm["entries"]:
        for r in e["enumerations"]:
            if r["kind"] != "senses": continue
            for it in r["items"]:
                rows.append({"id": f'{e["id"]}.{r["k"]}.{it["n"]}', "entry": e["id"], "form": e["form"], "label": it["label"], "ar": it["line"],
                             "page": it["page"], "printed": it["printed"]})
    assert all(r["ar"] in msrc for r in rows)
    rows = ledger(rows, MP, res["mughni_hand"], am, res["mughni_auto"])
    cm = Counter(("open ⚠" if r.get("warn") else r["status"]) for r in rows)
    # ── Mughnī, Bāb 2 against JumlaMahallEngine
    b2 = []
    for k, p in enumerate(B2):
        v, vt = res["b2"][k], res["b2_typed"][k]
        def verdict(x):
            hits = [j for j in (x.get("jm") or []) if "lo" in j and j["lo"] <= p["at"] <= (j["hi"] if j.get("hi") is not None else j["lo"])]
            at = [j for j in hits if j["lo"] == p["at"] or j.get("i") == p["at"]] or hits
            return at[0] if at else None
        def ok(j):
            seat = (j or {}).get("seat") or ""; mah = (j or {}).get("mahall") or "none"
            return bool(re.search(p["seat"], seat)) and (mah == p["mahall"] or (p["mahall"] == "none" and mah == "none"))
        j = verdict(v); jt = verdict(vt)
        row = {"id": p["id"], "kind": p["kind"], "book": p["book"], "s": p["s"], "sv": p["sv"], "at": p["at"], "want": {"seat": p["seat"], "mahall": p["mahall"]},
               "got": {"rule": (j or {}).get("rule"), "seat": (j or {}).get("seat"), "mahall": (j or {}).get("mahall"), "alt": (j or {}).get("alt")},
               "got_typed": {"rule": (jt or {}).get("rule"), "seat": (jt or {}).get("seat"), "mahall": (jt or {}).get("mahall")},
               "word_line": v.get("line", "")[:200], "jline": v.get("jline", ""), "all": v.get("all", "")}
        if ok(j): row["status"] = "offered" if (j or {}).get("alt") else "applied"
        elif j is None and p["mahall"] == "none" and re.search(p["seat"], ""): row["status"] = "applied"; row["note"] = "the engine gives the clause no maḥall (it is silent), as the book"
        elif j is None: row["status"] = "open"; row["warn"] = True; row["note"] = "the engine is silent"
        else: row["status"] = "open"; row["warn"] = True; row["note"] = "the engine says another"
        row["typed_ok"] = ok(jt) or (jt is None and p["mahall"] == "none" and bool(re.search(p["seat"], "")))
        b2.append(row)
    cb = Counter(("open ⚠" if r.get("warn") else r["status"]) for r in b2)
    doc = {"book": "Mughnī al-labīb ʿan kutub al-aʿārīb (Ibn Hishām) — Shamela 6972", "source_file": "research/sources/mughni-al-labib-src.txt",
           "built_by": "tools/ledger/harf_ledger.py", "tag": "mughni368", "about": __doc__.split("\n\n", 1)[1].strip(),
           "bab1": {"counts": dict(sorted(cm.items())), "rows_total": len(rows), "probed": sum(1 for r in rows if r.get("probe")), "probed_by_hand": len(MP), "entries": rows},
           "bab2": {"engine": "JumlaMahallEngine", "counts": dict(sorted(cb.items())), "rows_total": len(b2),
                    "typed_ok": sum(1 for r in b2 if r["typed_ok"]), "entries": b2}}
    json.dump(doc, open(R("content/rules/coverage_mughni.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("mughni bab1", len(rows), json.dumps(doc["bab1"]["counts"], ensure_ascii=False))
    print("mughni bab2", len(b2), json.dumps(doc["bab2"]["counts"], ensure_ascii=False), "typed ok", doc["bab2"]["typed_ok"])
if __name__ == "__main__": main()
