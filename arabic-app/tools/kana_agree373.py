#!/usr/bin/env python3
"""DabtEngine.kanaGate327's two interpreters, call by call (v373-TWIN).

tools/kana_page373.js records every call of the pass in which NasikhGate names a sister; this script runs the twin
(qissa_core/core_grammar/nahw/kana_gate.py ``KanaGate``) on the same rows, the same decision state and the same ``out`` and compares
``out`` after the pass, entry for entry (rule, k, head, gate327), and whether the pass threw.

    python3 tools/kana_agree373.py FILE.jsonl [--first N] [--fixture OUT.jsonl [--every K]]
      → JSON {records, calls, sentences, renamed: {gate327 rule: n}, threw, differ, first}
"""
import json, os, sys

APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, APP)
from qissa_core.core_grammar.nahw.kana_gate import KanaGate, PassThrew  # noqa: E402


def po(o):
    return None if o is None else {k: o.get(k) for k in ("rule", "k", "head", "gate327")}


def main(argv):
    first_n = int(argv[argv.index("--first") + 1]) if "--first" in argv else 10
    every = int(argv[argv.index("--every") + 1]) if "--every" in argv else 25
    G = KanaGate()
    Z = {"records": 0, "calls": 0, "sentences": 0, "renamed": {}, "threw": 0, "differ": 0, "first": []}
    fix = []
    with open(argv[1], encoding="utf-8") as fh:
        for ln in fh:
            d = json.loads(ln)
            if d.get("tail"):
                Z["calls"], Z["sentences"] = d["calls"], d["sentences"]
                continue
            Z["records"] += 1
            out = [dict(o) if o is not None else None for o in d["before"]]
            threw = False
            try:
                G.apply(d["rows"], out, d.get("orig"), d.get("punct"))
            except PassThrew:
                threw = True
            mine = [po(o) for o in out]
            changed = False
            for a, b in zip(d["before"], d["after"]):
                if a != b and b and b.get("gate327"):
                    Z["renamed"][b["rule"]] = Z["renamed"].get(b["rule"], 0) + 1
                    changed = True
            Z["threw"] += 1 if d.get("threw") else 0
            if mine != d["after"] or threw != bool(d.get("threw")):
                Z["differ"] += 1
                if len(Z["first"]) < first_n:
                    Z["first"].append({"words": [r["w"] if r else None for r in d["rows"]], "page": d["after"], "py": mine, "threw": [d.get("threw"), threw]})
            if "--fixture" in argv and ((changed and (Z["records"] % every == 0 or len(fix) < 30)) or d.get("threw") or (not changed and Z["records"] % (8 * every) == 0)):
                fix.append(ln)
    if "--fixture" in argv:
        with open(argv[argv.index("--fixture") + 1], "w", encoding="utf-8") as f:
            f.writelines(fix)
        Z["fixture"] = len(fix)
    print(json.dumps(Z, ensure_ascii=False))
    return 0 if Z["differ"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
