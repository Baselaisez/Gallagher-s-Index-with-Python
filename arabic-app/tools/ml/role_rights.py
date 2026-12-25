# -*- coding: utf-8 -*-
"""(v491-MOD) WHO TAUGHT THE ROLE HEAD? The page shows the small model's office, so the proof stands here, made from the very rows and arguments of the training:

  python3 -I tools/ml/role_rights.py --bundle qissa_ft_bundle_v372.zip --teacher RUN/args.json --student SRUN/args.json [--write research/ft-model/role-rights-v491.txt]

The role labels of the source «quran-roles» come from a book in copyright (Dār al-Ṣaḥāba 2006). They may measure; they may not teach. Shown:
  1 · the rows in the bundle are the committed split's (tools/ml/ft_split.json, sha256) and the teacher's own count of rows is theirs (the owner's three times, --repeat)
  2 · the bundle's trainer, ASKED row by row (ft_train.row_heads, with the arguments of the run), lets no «quran-roles» row teach role or case
  3 · the student: the same windows, the same function, and beside them the teacher's probabilities and letters without any label
Any of it not so: exit 1, and the office may not be shown."""
import argparse, collections, hashlib, json, pathlib, re, sys, zipfile
ROOT = pathlib.Path(__file__).resolve().parents[2]


def main():
    ap = argparse.ArgumentParser(); [ap.add_argument("--" + k, required=k != "write") for k in ("bundle", "teacher", "student", "write")]; A = ap.parse_args(); bad = []; L = []
    say = lambda *x: (L.append(" ".join(map(str, x))), print(L[-1])); need = lambda ok, t: (say(("  yes  " if ok else "  NO   ") + t), bad.append(t) if not ok else None)
    z = zipfile.ZipFile(A.bundle); b = z.read("work/train.jsonl"); R = [json.loads(l) for l in b.decode("utf-8").splitlines()]; T, S = (json.loads(pathlib.Path(p).read_text(encoding="utf-8")) for p in (A.teacher, A.student)); split = json.loads((ROOT / "tools/ml/ft_split.json").read_text(encoding="utf-8"))["files"]["train"]
    src = z.read("ft_train.py").decode("utf-8"); ns = {}; exec(re.search(r"^def row_heads\(.*?^(?=\S)", src, re.S | re.M).group(0), ns); heads = ns["row_heads"]      # the bundle's own function, nothing else of the file
    a = T["args"]; tasks = a["tasks"].split(","); rs, cs = ((set(a[k].split(",")) if a[k] else None) for k in ("role_sources", "case_sources")); sha = hashlib.sha256(b).hexdigest(); by = collections.Counter(r["source"] for r in R)
    say("v491-MOD — who taught the role head of the student s6 and of its teacher seed372 (tools/ml/role_rights.py)"); say(""); say("rows of the bundle: %d, sha256 %s; the bundle's trainer sha256 %s" % (len(R), sha, hashlib.sha256(src.encode()).hexdigest()[:16]))
    say("  %-14s %6s %12s %16s   %s" % ("source", "rows", "role labels", "of them taught", "heads the row may teach")); taught = collections.Counter()
    for s in sorted(by):
        n = t = 0; H = collections.Counter()
        for r in R:
            if r["source"] != s: continue
            h = heads(r, tasks, rs, cs); k = sum(x is not None for x in r.get("role") or []); n += k; t += k if "role" in h else 0; H[",".join(x for x in tasks if x in h)] += 1
        taught[s] = t; say("  %-14s %6d %12d %16d   %s" % (s, by[s], n, t, dict(H)))
    q = [heads(r, tasks, rs, cs) for r in R if r["source"] == "quran-roles"]; say(""); rep = dict(x.split("=") for x in a["repeat"].split(",") if x); seen = {s: n * int(rep.get(s, 1)) for s, n in by.items()}
    need(sha == split["sha256"] and len(R) == split["rows"], "the rows are those of tools/ml/ft_split.json (sha256, %d rows)" % split["rows"]); need(dict(by) == T["by_source"] and sum(seen.values()) == T["train_rows"], "the teacher's own args.json counts exactly these rows, source by source, and %d with the owner's %s times" % (T["train_rows"], rep.get("owner", 1)))
    need(len(q) > 0 and all(h == {"end", "diac"} for h in q), "every «quran-roles» row (%d) teaches the ending and the vowels only" % len(q)); need(taught["quran-roles"] == 0, "role labels of the book in copyright that reach a loss: %d" % taught["quran-roles"])
    d = z.read("ft_distill.py").decode("utf-8"); s = S["args"]; need("F.make_samples(" in d and not re.search(r"role_sources\s*=\s*[^N]", d), "the student's program makes its rows with the same function (ft_distill.py: F.make_samples)")
    need(S["windows"] - s["transfer_cap"] == T["windows"], "the student's windows: %d = the teacher's %d + %d of bare letters without any label" % (S["windows"], T["windows"], s["transfer_cap"])); need(s["teacher"].endswith(pathlib.Path(a["out"]).name) and s["sources"] == a["sources"] == "ship", "its teacher is that run (%s), its sources «ship»" % pathlib.Path(a["out"]).name)
    say(""); say("What the role head did learn from: %s role labels — the stories' own analysis, the owner's gold, and classical books in the public domain (d. 338–911 H)." % format(sum(taught.values()), ","))
    say("What the book in copyright did do: the DEV sūras' labels were COUNTED against the answers — to choose the step that is kept, the temperature of the head, and here the limit .9. No label of it was ever a target.")
    say("RESULT: %s" % ("the office may be shown." if not bad else "NOT SHOWN: " + "; ".join(bad)))
    if A.write: pathlib.Path(A.write).write_text("\n".join(L) + "\n", encoding="utf-8")
    return 1 if bad else 0


if __name__ == "__main__": sys.exit(main())
