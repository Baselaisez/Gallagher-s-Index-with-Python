#!/usr/bin/env python3
"""The conjugator's two interpreters, read on the page's own paradigms (v371-P, round 2) — the sibling of tools/lamiyya_agree.py.

The smoke check «v371-P — the conjugator's twins agree» builds, in the page, every root of the shelf (every glossary root
`sarfClassX` classifies) through Form I's six bābs and Forms II–X with `sarfDerive`, and the passive the Sarf lab draws
(`conjMajhul368`'s two lists), and writes one JSON line per (root, form, bāb): {"root", "form", "bab", "d", "p"} — d the paradigm
(every key: the cells, the governed cells, the participles, the maṣdar, the wazn, the note, the alternatives), p [māḍī, muḍāriʿ] or null.
This script builds the same with qissa_core/core_grammar/sarf/tasrif and compares them key by key (strings in NFC).

    python3 tools/tasrif_agree.py FILE.jsonl            → JSON {n, same, differ, by_key, by_class, first}
    python3 tools/tasrif_agree.py --demo «ق و ل» I 1     → the Python paradigm of one root
"""
import json, os, sys, unicodedata

APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, APP)
from qissa_core.core_grammar.sarf.tasrif import Conjugator  # noqa: E402


def canon(x):
    if isinstance(x, str):
        return unicodedata.normalize("NFC", x)
    if isinstance(x, list):
        return [canon(y) for y in x]
    if isinstance(x, dict):
        return {k: canon(v) for k, v in x.items()}
    return x


def compare(lines):
    C = Conjugator()
    out = {"n": 0, "same": 0, "differ": 0, "by_key": {}, "by_class": {}, "first": []}
    for ln in lines:
        if not ln.strip():
            continue
        it = json.loads(ln)
        out["n"] += 1
        cls = C.classifier.classify(it["root"])
        d = C.derive(cls, it["form"], it["bab"])
        p = C.passive(cls, it["form"], d) if cls is not None and d.get("ok") else None
        got = {"d": canon(d), "p": canon([list(p[0]), list(p[1])]) if p else None}
        want = {"d": canon(it["d"]), "p": canon(it["p"])}
        if got == want:
            out["same"] += 1
            continue
        out["differ"] += 1
        keys = sorted(set(want["d"]) | set(got["d"]))
        bad = [k for k in keys if want["d"].get(k) != got["d"].get(k)] + (["passive"] if want["p"] != got["p"] else [])
        for k in bad:
            out["by_key"][k] = out["by_key"].get(k, 0) + 1
        c = (cls.type if cls else "none") + "|" + it["form"]
        out["by_class"][c] = out["by_class"].get(c, 0) + 1
        if len(out["first"]) < 12:
            k = bad[0]
            out["first"].append({"root": it["root"], "form": it["form"], "bab": it["bab"], "key": k,
                                 "page": want["p"] if k == "passive" else want["d"].get(k), "py": got["p"] if k == "passive" else got["d"].get(k)})
    return out


def main():
    if "--demo" in sys.argv:
        i = sys.argv.index("--demo")
        root, form, bab = sys.argv[i + 1], sys.argv[i + 2], int(sys.argv[i + 3])
        print(json.dumps(Conjugator().conjugate(root, form, bab), ensure_ascii=False, indent=1))
        return
    src = open(sys.argv[1], encoding="utf-8") if len(sys.argv) > 1 and sys.argv[1] != "-" else sys.stdin
    json.dump(compare(src), sys.stdout, ensure_ascii=False)


if __name__ == "__main__":
    main()
