#!/usr/bin/env python3
"""v365-A (alf365) — the record of every token whose engine reading was corrected in an appended Shudhūr chapter (engine training evidence).
    python3 tools/authoring/shudhur/corrections_bina.py <draft-pkg built WITHOUT the chapter's fixes> <n> <kinds.json>
Writes/refreshes the chapter's lines in research/shudhur-engine-corrections-alf365.jsonl: where, surface, the engine's key/pos/line, the author's, the kind."""
import json, sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
OUT = os.path.join(ROOT, "research/shudhur-engine-corrections-alf365.jsonl")
draft, n, kinds = sys.argv[1], int(sys.argv[2]), json.load(open(sys.argv[3], encoding="utf-8"))
D = json.load(open(f"{draft}/chapters/{n}.json", encoding="utf-8")); A = json.load(open(os.path.join(ROOT, f"content/samples/shudhur-al-dhahab/chapters/{n}.json"), encoding="utf-8"))
rows = [json.loads(l) for l in open(OUT, encoding="utf-8")] if os.path.exists(OUT) else []
rows = [r for r in rows if not r["where"].startswith(f"{n}:")]
for sd, sa in zip(D["sentences"], A["sentences"]):
    for i, (td, ta) in enumerate(zip(sd["tokens"], sa["tokens"])):
        assert td["surface"]["full"] == ta["surface"]["full"]
        if td["irab"]["ar"] == ta["irab"]["ar"] and td.get("lex") == ta.get("lex"): continue
        w = f"{n}:{sa['id']}:{i}"
        rows.append({"where": w, "surface": ta["surface"]["full"], "engine": {"lex": td.get("lex"), "pos": td.get("pos"), "ar": td["irab"]["ar"]},
                     "author": {"lex": ta.get("lex"), "pos": ta.get("pos"), "ar": ta["irab"]["ar"]}, "kind": kinds.get(w) or "follows from a neighbouring correction (the builder re-templated this line from the corrected context)"})   # (v368-Sh) a token the author did not touch but whose templated line moved
open(OUT, "w", encoding="utf-8").write("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
print(n, sum(1 for r in rows if r["where"].startswith(f"{n}:")), "corrections;", len(rows), "in all")
