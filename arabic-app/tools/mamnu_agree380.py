#!/usr/bin/env python3
"""The diptote's two interpreters, word by word (v380-OOP).

tools/mamnu_page380.js asks the page's ``MamnuEngine.verdict`` every written word of the shelf under each option its callers use; this script
builds the twin (qissa_core/core_grammar/nahw/mamnu380.py) from the stories as tools/build_prototype.py builds them, asks it the same and
compares the verdicts field for field, the plural's and the adjective's readings (jam380.py, sifa380.py), both languages of ``explain``, and
``SignEngine.classify`` on every token with the diptote asked of the twin (sign.py, no record).

    python3 tools/mamnu_agree380.py FILE.jsonl [--first N] [--fixture OUT.json [--every K]]
      → JSON {index, tables, <part>: {asked, differ, first}, vouch: {asked, differ}, seconds, rss_mb}
"""
import hashlib, json, os, resource, sys, time

APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, APP)
sys.path.insert(0, os.path.join(APP, "tools"))

OPT = {"propn", "pos", "root", "mudaf", "rubba", "wasf"}


def read(path):
    out = {"c": [], "q": [], "x": [], "sub": [], "sg": [], "vouch": [], "codes": []}
    with open(path, encoding="utf-8") as f:
        for ln in f:
            if not ln.startswith("{"):
                continue
            try:
                d = json.loads(ln)
            except ValueError:
                continue
            if d.get("head"):
                out["head"] = d
            elif "c" in d:
                out["c"].append([d["c"], d["o"] or {}, d["v"]])
            elif "done" in d:
                out["done"] = d
            else:
                for k in ("q", "x", "sub", "sg", "vouch", "codes"):
                    if k in d:
                        out[k].extend(d[k])
    return out


def code(v):
    """The page's code of a verdict (mamnu_page380.js)."""
    if v is None:
        return None
    return "|".join(str(x) for x in ("+".join(v.causes), int(v.barred), int(v.sure), v.exit or "", int(v.mabni), v.jarr, -1 if v.propn is None else int(v.propn),
                                     int(v.unsure_wazn)))


def main(argv):
    path, n1 = argv[1], int(argv[argv.index("--first") + 1]) if "--first" in argv else 12
    P = read(path)
    from noun_agree373 import stories
    from qissa_core.core_grammar.nahw import mamnu380 as M
    from qissa_core.core_grammar.nahw.istilah import Istilah
    from qissa_core.core_grammar.nahw.jam380 import SHAPES
    from qissa_core.core_grammar.nahw.noun_lexicon import NounLexicon
    from qissa_core.core_grammar.nahw.sifa380 import HEARD, DerivedShape
    from qissa_core.core_grammar.nahw.sign import SignClassifier
    from qissa_core.core_grammar.nahw.vouch380 import VerbVouch
    from qissa_core.core_grammar.sarf.corpus_index import VerbIndex
    H, codes = P["head"], {n: k for n, k, _ in P["codes"]}
    rss = lambda: resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024   # noqa: E731
    r0, t0 = rss(), time.time()
    st = stories()
    t1, r1 = time.time(), rss()
    lx = NounLexicon.from_stories(st, Istilah.load())
    tl, rl = time.time(), rss()
    vouch = VerbVouch(VerbIndex.from_stories(st, lx))
    tv, rv = time.time(), rss()
    E = M.MamnuEngine(lx, vouch)
    t2, r2 = time.time(), rss()
    Z = {"index": [H["index"], len(lx.index)]}
    Z["tables"] = {
        "cause": {k: v["ar"] for k, v in H["CAUSE"].items()} == {k: c.ar for k, c in M.CAUSES.items()}
        and all(H["CAUSE"][k]["en"] == c.en and H["CAUSE"][k]["tr"] == c.tr for k, c in M.CAUSES.items()),
        "exit": all(H["EXIT"].get(k, {}).get("ar") == e.ar and H["EXIT"][k]["en"] == e.en and H["EXIT"][k]["tr"] == e.tr for k, e in M.EXITS.items())
        and set(H["EXIT"]) == set(M.EXITS),
        "names": set(H["FEM"]) == M.FEM_NAMES and set(H["FOREIGN"]) == M.FOREIGN and set(H["TARKIB"]) == M.COMPOUNDS and set(H["ADL"]) == M.TURNED_NUMBERS,
        "muntaha": [[k, sg] for k, _, _, sg in H["MUNTAHA"]] == [[s.key, list(s.singulars)] for s in SHAPES],
        "samai": [[k, list(w)] for k, _, w in H["SAMAI"]] == [[k, list(w)] for k, _, w in HEARD]}
    keep = {}

    def part(name, rows, mine, page):
        z = Z[name] = {"asked": 0, "differ": 0, "first": []}
        for r in rows:
            a, b = mine(r), page(r)
            z["asked"] += 1
            if a != b:
                z["differ"] += 1
                if len(z["first"]) < n1:
                    z["first"].append([r[:2], {"page": b, "py": a}])
        return z
    num = lambda c: None if c == -1 else codes.get(c, c)   # noqa: E731
    V = lambda w, o: code(E.verdict(w, **{k: v for k, v in o.items() if k in OPT}))   # noqa: E731
    QO = ({}, {"propn": True}, {"propn": False})
    part("book", P["c"], lambda r: V(r[0], r[1]), lambda r: num(r[2]))
    part("words", P["q"], lambda r: [V(r[0], o) for o in QO], lambda r: [num(c) for c in r[1:]])
    part("turned", P["x"], lambda r: V(r[0], r[1]), lambda r: num(r[2]))
    part("plural", P["sub"], lambda r: (lambda j: [j.shape.key, int(j.sure), int(j.whole_singular)] if j else 0)(E.plurals.read(r[0])),
         lambda r: [r[1][0], r[1][1], r[1][3]] if isinstance(r[1], list) else r[1])
    part("adjective", P["sub"], lambda r: (lambda s: [s.wazn or "", "+".join(s.kinds)])(DerivedShape.read(r[0])), lambda r: r[2])
    sign = SignClassifier(frozenset(H["MABNI"]), diptotes=E)
    part("sign", P["sg"], lambda r: sign.classify(r[0], dict(r[1])), lambda r: r[2])
    t3 = time.time()
    part("vouch", P["vouch"], lambda r: vouch(r[0]), lambda r: r[1])
    t4 = time.time()
    fresh = M.MamnuEngine(lx, vouch)
    for w, *_ in P["q"]:
        fresh.verdict(w)
    t5 = time.time()
    first = {}
    for w, *_ in P["q"]:
        for o in QO:
            v = E.verdict(w, **o)
            first.setdefault(code(v), v)
    for w, o, _ in P["x"] + P["c"]:
        v = E.verdict(w, **{k: x for k, x in o.items() if k in OPT})
        first.setdefault(code(v), v)
    part("explain", [c for c in P["codes"] if c[1] in first], lambda c: {g: first[c[1]].explain(g) for g in ("en", "tr")}, lambda c: c[2])
    Z["explain"]["unseen"] = sum(c[1] not in first for c in P["codes"])
    asked = 3 * len(P["q"]) + len(P["x"]) + len(P["c"])
    Z["seconds"] = {"stories": round(t1 - t0, 1), "lexicon": round(tl - t1, 2), "verb_index": round(tv - tl, 2), "diptote": round(t2 - tv, 4),
                    "all_parts": round(t3 - t2, 1), "vouch": round(t4 - t3, 1), "one_verdict_us": round(1e6 * (t5 - t4) / max(1, len(P["q"]))), "verdicts": asked}
    Z["rss_mb"] = {"start": r0, "stories": r1, "lexicon": rl, "verb_index": rv, "diptote": r2, "end": rss()}
    if "--fixture" in argv:
        out, every = argv[argv.index("--fixture") + 1], int(argv[argv.index("--every") + 1]) if "--every" in argv else 60
        lines = ["%s\t%s" % (r[0], " ".join(str(num(c)) for c in r[1:])) for r in P["q"]]
        seen, pick = set(), []
        for i, r in enumerate(P["q"]):
            new = [c for c in r[1:] if c not in seen]
            seen.update(new)
            if new or i % every == 0:
                pick.append([r[0]] + r[1:])
        turned = [r for i, r in enumerate(P["x"]) if i % (every * 5) == 0 or (r[2] not in seen and not seen.add(r[2]))]
        used = {c for r in pick for c in r[1:]} | {r[2] for r in turned + P["c"]}
        signs = [r for i, r in enumerate(P["sg"]) if r[2] and (i % (every * 8) == 0 or (r[2]["cls"] == "mamnu" and i % 12 == 0))]
        fx = {"what": "MamnuEngine.verdict on the page (tools/mamnu_page380.js): a sample of the shelf's words, the book examples, turned words, tokens of SignEngine.classify",
              "index": H["index"], "all": {"words": len(P["q"]), "sha256": hashlib.sha256("\n".join(lines).encode()).hexdigest()}, "mabni": H["MABNI"],
              "codes": [c for c in P["codes"] if c[0] in used], "words": pick, "turned": turned, "book": P["c"], "sign": signs}
        with open(out, "w", encoding="utf-8") as f:
            json.dump(fx, f, ensure_ascii=False, separators=(",", ":"))
            f.write("\n")
        Z["fixture"] = {"words": len(pick), "turned": len(turned), "book": len(P["c"]), "sign": len(signs)}
    print(json.dumps(Z, ensure_ascii=False, indent=1))
    return 0 if all(Z[k]["differ"] == 0 for k in ("book", "words", "turned", "plural", "adjective", "sign", "vouch", "explain")) and all(Z["tables"].values()) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
