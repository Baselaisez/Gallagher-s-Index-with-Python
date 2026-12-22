#!/usr/bin/env python3
"""The noun lexicon's two interpreters, word by word (v373-TWIN).

tools/noun_page373.js asks the page's ``RootFinder.nounFromCorpus`` every written word of the shelf, the words turned, and every glossary
lemma; this script builds the twin (qissa_core/core_grammar/nahw/noun_lexicon.py ``NounLexicon``) from the stories as
tools/build_prototype.py builds them for the page and the grammarians' table (``Istilah``), asks it the same words and compares the answers
field for field (lemma, gloss, root, pos, verbal, via, viaPlural, plural, viaDual, wazn, the alternates' lemmas, the twin's lemma).

    python3 tools/noun_agree373.py FILE.jsonl [--first N] [--fixture OUT.json [--every K]]
      → JSON {index: [page, twin], questions, nouns, none, page_err, differ, by_via, first: [...]}

``--fixture`` writes the unit tests' record (qissa_core/tests/fixtures/noun_page.json): every K-th question (600), its answer, and every
the first 150 answers of each rarer road (a dual, a plural, a twin, an alternate, the grammarians' table).
"""
import json, os, sys, time

APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, APP)


def stories():
    """The shelf as tools/build_prototype.py builds it for the page (STORIES), in its order."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("build_prototype", os.path.join(APP, "tools", "build_prototype.py"))
    bp = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(bp)
    tr = bp.load_irab_tr()
    return [bp.build_story(p, tr) for p in bp.discover()]


def lexicon():
    from qissa_core.core_grammar.nahw.istilah import Istilah
    from qissa_core.core_grammar.nahw.noun_lexicon import NounLexicon
    return NounLexicon.from_stories(stories(), Istilah.load())


def read(path):
    head, qs, recs = None, [], {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue
            d = json.loads(line)
            if d.get("head"):
                head = d
            elif "rec" in d:
                recs[d["rec"]] = d["v"]
            else:
                qs.append((d["q"], d["r"]))
    return head, qs, recs


def main(argv):
    path = argv[1]
    first_n = int(argv[argv.index("--first") + 1]) if "--first" in argv else 12
    t0 = time.time()
    head, qs, recs = read(path)
    lx = lexicon()
    t1 = time.time()
    Z = {"index": [head["index"], len(lx.index)], "questions": len(qs), "nouns": 0, "none": 0, "page_err": 0, "differ": 0, "by_via": {}, "first": []}
    fix, roads = [], {}
    every = int(argv[argv.index("--every") + 1]) if "--every" in argv else 600
    for i, (q, r) in enumerate(qs):
        if r == "err":
            Z["page_err"] += 1
            continue
        page = recs[r] if r != -1 else None
        hit = lx.lookup(q)
        py = hit.as_page() if hit is not None else None
        if page is None:
            Z["none"] += 1
        else:
            Z["nouns"] += 1
            via = page.get("via", "") + ("+plural" if page.get("viaPlural") else "") + ("+dual" if page.get("viaDual") else "")
            Z["by_via"][via] = Z["by_via"].get(via, 0) + 1
        if py != page:
            Z["differ"] += 1
            if len(Z["first"]) < first_n:
                Z["first"].append({"q": q, "page": page, "py": py})
        if "--fixture" in argv:
            road = None if not page else ("istilah" if page.get("via") != "corpus" else "dual" if page.get("viaDual") else "plural" if page.get("viaPlural")
                                          else "twin" if page.get("twin") else "alts" if page.get("alts") else None)
            if i % every == 0 or (road and roads.get(road, 0) < 150):
                if road:
                    roads[road] = roads.get(road, 0) + 1
                fix.append([q, page])
    Z["seconds"] = {"build": round(t1 - t0, 1), "ask": round(time.time() - t1, 1)}
    if "--fixture" in argv:
        out = argv[argv.index("--fixture") + 1]
        with open(out, "w", encoding="utf-8") as f:
            json.dump({"index": head["index"], "answers": fix}, f, ensure_ascii=False, separators=(",", ":"))
            f.write("\n")
        Z["fixture"] = len(fix)
    print(json.dumps(Z, ensure_ascii=False))
    return 0 if Z["differ"] == 0 and Z["index"][0] == Z["index"][1] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
