#!/usr/bin/env python3
"""(v376-LLM) THE SECOND READING of the exam's iʿrāb lines, written on 2026-12-23, before any result of a GPU run existed.
  python3 tools/llm/edu_second.py --panel edu_panel.jsonl [--pred before=before.jsonl after=after.jsonl]

Why: edu_eval's «wrong» also counts a line that differs from the authored one only in what it says of the governor, of the word class or of a clause. Much of that is no
mistake: a line that names no governor is read as «built», «لفظ الجلالة فاعل» and «فاعل — لفظ الجلالة» are read as different clauses. The rule engine's short lines suffer most.
Here only three things count: the word's OFFICE, its STATE (with its place, where both name one) and its SIGN.
  right  the line names the office and the state the authored line names, both the same, and contradicts no sign
  wrong  the line contradicts one of the three
It does NOT see a particle's job (لا that denies against لا that forbids) nor the governor. It decides what we do next; it never changes GEÇTİ / KALDI: that bar was fixed before."""
import argparse, collections, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import edu_eval as V, iarab_eval as E  # noqa: E402

CORE = ("role", "case", "sign")


JARR = {"particle", "majrur"}      # «لَهُ», «بِالْحَقِّ»: the letter and its noun are one written word; «ḥarf jarr», «jārr wa-majrūr» and «majrūr» describe the same thing


def differs(k, g, p):
    """both lines speak and they do not agree. A built word's place («fī maḥall naṣb») that one of them leaves out is silence, not a mistake; a built word «in the place of jarr» agrees with «jarr»"""
    if g is None or p is None: return False
    if k == "role" and {g, p} == JARR: return False
    if k == "case":
        if "mabni" in (g[0], p[0]) and g[0] != p[0]: b, o = (g, p) if g[0] == "mabni" else (p, g); return b[1] != o[0]
        return g[0] != p[0] or bool(g[1] and p[1] and g[1] != p[1])
    return not E.same(k, g, p)


def second(rows, preds):
    """→ {id: (right, [the fields it contradicts])}"""
    rows = [r for r in rows if r["id"] in preds]; reads = E.compare(rows, preds)["_reads"]; out = {}
    for i, (g, p) in reads.items():
        has = {k: (E.fval(g, k), E.fval(p, k)) for k in E.FIELDS}; ro = set(has["role"]); bad = [k for k in CORE if differs(k, *has[k])]
        if ro and ro <= JARR and "case" in bad and all(c is None or c[0] in ("jarr", "mabni", "harf") and c[1] in ("", "jarr") for c in has["case"]): bad.remove("case")      # the letter is built, its noun in jarr: each line speaks of its own half
        silent = [k for k in ("role", "case") if has[k][0] is not None and has[k][1] is None]; out[i] = (bool(preds[i].strip()) and not bad and not silent, bad)
    return out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--panel", required=True); ap.add_argument("--pred", nargs="*", default=[]); A = ap.parse_args()
    R = [r for r in V.rd(A.panel) if r["task"] == "irab"]; P = {"rule engine": {r["id"]: r.get("engine_line") or "" for r in R}, "copying the old line": {r["id"]: r.get("nn_line") or "" for r in R}}
    for x in A.pred: n, f = x.split("=", 1); P[n] = {d["id"]: d["pred"] for d in V.rd(f)}
    S = {n: second(R, p) for n, p in P.items()}; print("THE SECOND READING — office, state and sign only, %d questions" % len(R))
    for n, s in S.items():
        first, _ = V.irab(R, P[n]); k = len(s) or 1
        print("  %-22s right %5.1f %%  wrong %5.1f %%   (the exam's own count: right %5.1f %%, wrong %5.1f %%)   %s" % (n, 100 * sum(v[0] for v in s.values()) / k, 100 * sum(bool(v[1]) for v in s.values()) / k, 100 * sum(bool(v[0]) for v in first.values()) / k, 100 * sum(bool(v[1]) for v in first.values()) / k, dict(collections.Counter(x for v in s.values() for x in v[1]))))
    for x in A.pred:
        n = x.split("=", 1)[0]
        for q in ("rule engine", "copying the old line"):
            ids = [i for i in S[n] if i in S[q]]; up, down, p = V.sign_p({i: S[q][i][0] for i in ids}, {i: S[n][i][0] for i in ids}, ids); print("  %s against %s: better in %d, worse in %d questions, p = %.4f" % (n, q, up, down, p))


if __name__ == "__main__": main()
