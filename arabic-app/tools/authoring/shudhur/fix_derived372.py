#!/usr/bin/env python3
"""v372-OPS — the Shudhūr package's DERIVED layers, re-derived where they drifted from the validator's rules.

    python3 tools/authoring/shudhur/fix_derived372.py            # every chapter of content/samples/shudhur-al-dhahab
    python3 tools/authoring/shudhur/fix_derived372.py 45 46      # only these chapters (merge_bina.py calls it on what it appends)
    python3 tools/authoring/shudhur/fix_derived372.py --check    # report, write nothing; exit 1 if anything would change

What it may change, and nothing else:
  1. surface.bare := strip_diacritics(surface.full) — the validator's own function (tools/validate_content.py), imported, not
     copied. The builder (pkg_from_engine.py) strips a different set (it keeps the Qurʾānic maddah U+0653 and hamza U+0654 and
     drops the tatweel), so a Qurʾān token written in the muṣḥaf's spelling came out with marks left in its bare layer
     (ٱبتلىٓ, وقالوٓا۟ …). Only when strip(full) == strip(smart): a token whose two vowelled layers disagree is left for a human.
  2. a segment with an empty «form» gets the form segfix_bina.json records for that token (the chain must spell the surface).
  3. a segment's lex missing from the package glossary takes the shelf's entry (the first package that owns it, as merge_bina
     does for a token's lex) — merge_bina looked at token lexes only, so a segment key set by segfix (pron-2fs) was never added.
The received text (surface.full / smart), the iʿrāb and the translations are never touched.
"""
import json, os, sys, glob, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
PKG = os.path.join(ROOT, "content/samples/shudhur-al-dhahab")

_spec = importlib.util.spec_from_file_location("validate_content", os.path.join(ROOT, "tools/validate_content.py"))
_vc = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_vc)
strip = _vc.strip_diacritics

J = lambda p: json.load(open(p, encoding="utf-8"))
def W(p, d): open(p, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n")


def fix(chapters=None, check=False, pkg=PKG):
    man = J(os.path.join(pkg, "manifest.json"))
    ns = chapters or [c["n"] for c in man["chapters"]]
    sf_path = os.path.join(HERE, "segfix_bina.json")
    SF = J(sf_path) if os.path.exists(sf_path) else {}
    changes, seg_lex = [], set()
    for n in ns:
        f = os.path.join(pkg, "chapters", f"{n}.json")
        if not os.path.exists(f): continue
        C = J(f); dirty = False
        for s in C["sentences"]:
            for i, t in enumerate(s["tokens"]):
                where = f"{n}:{s['id']}:{i}"
                sur = t.get("surface") or {}
                full, smart, bare = sur.get("full", ""), sur.get("smart", ""), sur.get("bare", "")
                if full and strip(full) == strip(smart or full) and bare != strip(full):
                    changes.append(f"{where} bare {bare!r} -> {strip(full)!r}"); sur["bare"] = strip(full); dirty = True
                segs = t.get("segments") or []
                if any(not sg.get("form") for sg in segs):
                    fixed = SF.get(where)
                    fixed = fixed.get("segments") if isinstance(fixed, dict) else fixed
                    if fixed and all(x.get("form") for x in fixed) and "".join(x["form"] for x in fixed) == full:
                        changes.append(f"{where} segments {[x.get('form') for x in segs]} -> {[x['form'] for x in fixed]}")
                        t["segments"] = fixed; segs = fixed; dirty = True
                    else:
                        changes.append(f"{where} UNFIXED: a segment has no form and segfix_bina.json has no spelling chain for it")
                for sg in segs:
                    if sg.get("lex"): seg_lex.add(sg["lex"])
        if dirty and not check: W(f, C)
    gpath = os.path.join(pkg, "glossary.json"); g = J(gpath); gadd = []
    for k in sorted(seg_lex - set(g["entries"])):
        for gf in sorted(glob.glob(os.path.join(ROOT, "content/samples/*/glossary.json"))):
            e = J(gf)["entries"].get(k)
            if e:
                g["entries"][k] = e; gadd.append(f"glossary + {k} (from {os.path.basename(os.path.dirname(gf))})"); break
        else:
            gadd.append(f"glossary: {k} UNFIXED — no package owns it")
    if gadd and not check and any(x.startswith("glossary +") for x in gadd): W(gpath, g)
    return changes + gadd


if __name__ == "__main__":
    check = "--check" in sys.argv
    ns = [int(x) for x in sys.argv[1:] if x.isdigit()] or None
    out = fix(ns, check)
    for line in out: print(line)
    print(f"{len(out)} change(s){' (check: nothing written)' if check else ''}")
    sys.exit(1 if (check and out) or any("UNFIXED" in x for x in out) else 0)
