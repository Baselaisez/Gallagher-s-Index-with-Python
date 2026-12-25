#!/usr/bin/env python3
"""The case engine's two interpreters, token by token (v371-P, round 3) — the first naḥw twin's agreement tool.

The smoke check «v371-P — the case engine's twins agree» runs, in the page, SentenceAnalyzer.analyze on every authored sentence of the
shelf and CaseEngine.claim on every token. It writes one JSON line per sentence: {id, rows, claims, o, g, sg}.
* rows   the analyzer's rows (the fields the claim reads); claims: the page's answers;
* o      per token, the answers of the other engines the claim consults, not twinned yet (see qissa_core/core_grammar/nahw/case.py);
* g      per token, the second gauge: {al: the row is aligned with the token, h: the case the AUTHORED iʿrāb line names (the page's
         CaseEngine.humanCase, as the page's own engineCheck reads it), ar: that line};
* sg     per token, SignEngine.classify: {w, opt (as SignEngine.audit builds it), c (the page's answer), mv (MamnuEngine.verdict's answers)}.
The first line is {head: true, MABNI, JARR}: the two closed lists. This script claims and classifies the same tokens with qissa_core.

    python3 tools/case_agree.py FILE.jsonl [--hoca OUT.json]
      → JSON {sentences, tokens, same, differ, page_err, by_stage, by_family, differ_by_family, first,
              sign: {n, same, differ, page_err, by_class, first},
              gauge: {judged, agree, disagree, rate, by_pair, by_family}}

A family is the governor the page's decision engine names for the token (Murib._decidePure's rule, read in o.pure): «the jarr letter and
the iḍāfa», «inna and kāna», «the moods», «the verb's seats», «the followers»; the claim itself reads the written ending (see case.py).
With --hoca, the places where the twin (= the page) and the authored line disagree are written out for the hoca list.
"""
import json, os, sys

APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, APP)
from qissa_core.core_grammar.nahw.case import CaseEngine, Laws, Row  # noqa: E402
from qissa_core.core_grammar.nahw.sign import SignClassifier  # noqa: E402

FAMILY = {
    "jarr & idafa": ("jarr", "mudafIlayh", "rubba"),
    "inna & kana": ("innaIsm", "innaKhabar", "kanaIsm", "kanaKhabar", "laJins"),
    "moods": ("nasbVerb", "jazm", "shart", "nahy", "mood-unseen"),
    "verb seats": ("fail", "naib", "naibFail", "maful", "maful2", "mafulMutlaq", "mafulLah", "zarf", "hal", "tamyiz", "mustathna",
                   "istithna", "munada", "munadaMudaf"),
    "nominal clause": ("mubtada", "khabar"),
    "followers": ("atf", "nat", "naat", "badal", "tawkid", "atfBayan"),
}
RULE_FAMILY = {r: f for f, rs in FAMILY.items() for r in rs}


def family(row, o):
    p = (o or {}).get("pure")
    rule = p.get("rule") if isinstance(p, dict) else None
    if rule == "raf":   # the decision engine's «raf»: the muḍāriʿ's own rafʿ (no governor), or a noun's
        return "moods" if str(row.get("kind") or "").startswith("verb") else "other"
    return RULE_FAMILY.get(rule, "built / other" if rule else "no rule")


def key(c):
    if not c:
        return None
    return [c.get("k"), c.get("by"), c.get("v"), c.get("why370")]


def bump(d, k, n=1):
    d[k] = d.get(k, 0) + n


def twins():
    """(v373-TWIN) the lexicon and the ẓarf reading as twins: the token oracle's nn / zarf / endV fields come from them.
    (v380-OOP) and the diptote's (nahw/mamnu380.py): the oracle's ``mamnu`` field and the sign classifier's question."""
    import importlib.util
    from qissa_core.core_grammar.nahw.istilah import Istilah
    from qissa_core.core_grammar.nahw.mamnu380 import MamnuEngine
    from qissa_core.core_grammar.nahw.noun_lexicon import NounLexicon
    from qissa_core.core_grammar.nahw.vouch380 import VerbVouch
    from qissa_core.core_grammar.nahw.zarf import ZarfReader
    from qissa_core.core_grammar.sarf.corpus_index import VerbIndex
    spec = importlib.util.spec_from_file_location("build_prototype", os.path.join(APP, "tools", "build_prototype.py"))
    bp = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(bp)
    tr = bp.load_irab_tr()
    stories = [bp.build_story(p, tr) for p in bp.discover()]
    lx = NounLexicon.from_stories(stories, Istilah.load())
    return lx, ZarfReader(), MamnuEngine(lx, VerbVouch(VerbIndex.from_stories(stories, lx)))


def compare(lines, hoca=None, tw=None):
    eng = sign = None
    out = {"sentences": 0, "tokens": 0, "same": 0, "differ": 0, "page_err": 0, "by_stage": {}, "by_family": {}, "differ_by_family": {}, "first": [],
           "sign": {"n": 0, "same": 0, "differ": 0, "page_err": 0, "by_class": {}, "first": []},
           "gauge": {"judged": 0, "agree": 0, "disagree": 0, "by_pair": {}, "by_family": {}}}
    S, G = out["sign"], out["gauge"]
    for ln in lines:
        if not ln.strip():
            continue
        d = json.loads(ln)
        if d.get("head"):
            eng = CaseEngine(Laws(frozenset(d["MABNI"]), frozenset(d["JARR"])))
            sign = SignClassifier(frozenset(d["MABNI"]), diptotes=tw[2] if tw is not None else None)
            continue
        if "rows" not in d:
            continue
        out["sentences"] += 1
        if d.get("rw"):   # (v372-ENG) a row moved while the page read its claims ONCE — no claim may rewrite a row: the check fails on any
            out["rewritten"] = out.get("rewritten", 0) + 1
        rows = [Row(r) for r in d["rows"]]
        if tw is not None:
            from qissa_core.core_grammar.nahw.token_oracle import TwinTokenOracle
            T = out.setdefault("twins", {"tokens": 0, "nn": 0, "zarf": 0, "endV": 0, "mamnu": 0, "differ": {}, "first": []})
            d["o"] = [TwinTokenOracle(o or {}, d["rows"][i], *tw) for i, o in enumerate(d["o"])]
            for o in d["o"]:
                T["tokens"] += 1
                T["nn"] += len(o._o.get("nn") or {})
                T["zarf"] += "zarf" in o._o
                T["endV"] += "endV" in o._o
                T["mamnu"] += "mamnu" in o._o
                for k, xs in o.compare().items():
                    T["differ"][k] = T["differ"].get(k, 0) + len(xs)
                    if len(T["first"]) < 12:
                        T["first"].append({"id": d["id"], "field": k, "x": xs[0]})
        mine = []
        for i, pc in enumerate(d["claims"]):
            out["tokens"] += 1
            o = d["o"][i] or {}
            fam = family(d["rows"][i], o)
            bump(out["by_family"], fam)
            if isinstance(pc, dict) and "err" in pc:
                out["page_err"] += 1
                mine.append(None)
                continue
            st = eng.stage_of(rows, i, o, d["o"])
            bump(out["by_stage"], st)
            pyc = eng.claim(rows, i, o, d["o"])
            mine.append(pyc)
            if key(pc) == key(pyc.as_page() if pyc else None):
                out["same"] += 1
                continue
            out["differ"] += 1
            bump(out["differ_by_family"], fam)
            if len(out["first"]) < 15:
                out["first"].append({"id": d["id"], "i": i, "w": d["rows"][i].get("w"), "kind": d["rows"][i].get("kind"), "stage": st, "family": fam,
                                     "page": pc, "py": pyc.as_page() if pyc else None})
        # the sign classes under the claim
        for x in d.get("sg") or []:
            S["n"] += 1
            pc = x.get("c")
            if isinstance(pc, dict) and "err" in pc:
                S["page_err"] += 1
                continue
            py = sign.classify(x.get("w"), x.get("opt") or {}, x.get("mv") or {})
            bump(S["by_class"], (pc or {}).get("cls") or "none")
            if pc == py:
                S["same"] += 1
            else:
                S["differ"] += 1
                if len(S["first"]) < 15:
                    S["first"].append({"id": d["id"], "w": x.get("w"), "opt": x.get("opt"), "page": pc, "py": py})
        # the second gauge: the twin's claim against the case the authored line names (judged where both speak and the row is aligned)
        for i, gx in enumerate(d.get("g") or []):
            if not gx or not gx.get("al") or i >= len(mine):
                continue
            c, h = mine[i], gx.get("h")
            if not c or not h:
                continue
            G["judged"] += 1
            fam = family(d["rows"][i], d["o"][i])
            F = G["by_family"].setdefault(fam, {"judged": 0, "agree": 0})
            F["judged"] += 1
            if c.k == h:
                G["agree"] += 1
                F["agree"] += 1
                continue
            G["disagree"] += 1
            bump(G["by_pair"], c.k + "→" + h)
            if hoca is not None:
                hoca.append({"id": d["id"], "i": i, "w": d["rows"][i].get("w"), "claim": c.as_page(), "line": h, "family": fam,
                             "stage": eng.stage_of(rows, i, d["o"][i] or {}, d["o"]), "ar": gx.get("ar")})
    for F in G["by_family"].values():
        F["rate"] = round(1000 * F["agree"] / F["judged"]) / 10 if F["judged"] else None
    G["rate"] = round(1000 * G["agree"] / G["judged"]) / 10 if G["judged"] else None
    return out


def main():
    args = sys.argv[1:]
    hoca_out = None
    if "--hoca" in args:
        k = args.index("--hoca")
        hoca_out = args[k + 1]
        del args[k:k + 2]
    tw = None
    if "--twins" in args:
        args.remove("--twins")
        tw = twins()
    src = open(args[0], encoding="utf-8") if args and args[0] != "-" else sys.stdin
    hoca = [] if hoca_out else None
    res = compare(src, hoca, tw)
    if hoca_out:
        with open(hoca_out, "w", encoding="utf-8") as fh:
            json.dump(hoca, fh, ensure_ascii=False, indent=0)
    json.dump(res, sys.stdout, ensure_ascii=False)


if __name__ == "__main__":
    main()
