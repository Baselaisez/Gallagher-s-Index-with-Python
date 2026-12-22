#!/usr/bin/env python3
"""Qawaid373's two interpreters, sentence by sentence (v373-TWIN).

tools/qawaid_page373.js records, for every sentence of its set, the analyzer's rows, decide's out with Qawaid373 off (``before``) and after
``Qawaid373.apply`` (``after``). This script applies the twin (qissa_core/core_grammar/nahw/qawaid373.py) to the same rows and ``before`` and
compares with ``after`` word for word.

    python3 tools/qawaid_agree373.py FILE.jsonl [--first N] [--fixture OUT.json]
      → JSON {sentences, words, renamed: {A1: n}, differ, page_err, first: [...], controls: {text: [renamed indices]}}

``--fixture`` writes the unit tests' record (qissa_core/tests/fixtures/qawaid373_page.json): the first 40 sentences where the page renamed a word
and every 40th after, the controls, and every 60th other sentence that holds «أَمَّا / أَمَا / إِمَّا».
"""
import json, os, re, sys

APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, APP)
from qissa_core.core_grammar.nahw.qawaid373 import Qawaid373  # noqa: E402


def main(argv):
    path = argv[1]
    first_n = int(argv[argv.index("--first") + 1]) if "--first" in argv else 10
    Z = {"sentences": 0, "words": 0, "renamed": {}, "differ": 0, "page_err": 0, "first": [], "controls": {}}
    fix, amma_n, ren_n = [], 0, 0
    controls = []
    with open(path, encoding="utf-8") as fh:
        for ln in fh:
            d = json.loads(ln)
            if d.get("head"):
                controls = d.get("controls") or []
                continue
            Z["sentences"] += 1
            if "err" in d:
                Z["page_err"] += 1
                continue
            rows, before, after = d["rows"], d["before"], d["after"]
            out = [{"rule": b} for b in before]
            q = Qawaid373()
            fr = d.get("framed") or {}

            def framed(i, fr=fr):
                if str(i) not in fr:
                    raise KeyError("framed %d not recorded" % i)
                return bool(fr[str(i)])
            q.apply(rows, out, framed)
            mine = [({"rule": o["rule"], "q373": o["q373"]} if o.get("q373") else o.get("rule")) for o in out]
            Z["words"] += len(rows)
            for x in after:
                if isinstance(x, dict):
                    Z["renamed"][x["q373"]] = Z["renamed"].get(x["q373"], 0) + 1
            if mine != after:
                Z["differ"] += 1
                if len(Z["first"]) < first_n:
                    Z["first"].append({"text": d["text"], "page": after, "py": mine})
            if d["text"] in controls:
                Z["controls"][d["text"]] = [i for i, x in enumerate(after) if isinstance(x, dict)]
            renamed = any(isinstance(x, dict) for x in after)
            has_amma = re.search("[اأإ]م[َّ]*ا", d["text"]) is not None
            if renamed:
                ren_n += 1
            if "--fixture" in argv and ((renamed and (ren_n <= 40 or ren_n % 40 == 0)) or d["text"] in controls or (not renamed and has_amma and (amma_n := amma_n + 1) % 60 == 0)):
                fix.append(d)
    if "--fixture" in argv:
        with open(argv[argv.index("--fixture") + 1], "w", encoding="utf-8") as f:
            json.dump({"controls": controls, "sentences": fix}, f, ensure_ascii=False, separators=(",", ":"))
            f.write("\n")
        Z["fixture"] = len(fix)
    print(json.dumps(Z, ensure_ascii=False))
    return 0 if Z["differ"] == 0 and Z["page_err"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
