#!/usr/bin/env python3
"""A sentence of ʿAbd al-Fattāḥ Abū Ghudda at the end of a story (v495-ULA): content/quote495.json, read by the build.

    python3 tools/quote495.py --check     one sentence a story, each once, at most six; every letter stands in the source file in that order;
                                          words of his left out at the head, in the middle or at the end are marked «…»; a slip we mended is told in the foot
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FOLD = str.maketrans("أإآٱى", "ااااي")


def words(t):
    """letters only: no vowels, no marks, hamza seats and the dotless ya folded (the copy writes «ان» and «فى»)"""
    return re.sub(r"[^\u0621-\u064A]+", " ", re.sub(r"[\u064B-\u0652\u0670]", "", t).translate(FOLD)).split()


def check(d, root=ROOT):
    bad, at, par = [], set(), set()
    src = dict(re.findall(r"^§(\d+) (.+)$", (root / "research/sources/abu-ghudda-khatima-src.txt").read_text(encoding="utf-8"), re.M))
    E = d["entries"]
    if len(E) > 6:
        bad.append(f"{len(E)} quotations, six at most")
    for e in E:
        s, p, have = e["at"], str(e["par"]), words(src.get(str(e["par"]), ""))
        if s in at or p in par:
            bad.append(f"{s} §{p}: a story or a sentence twice")
        at.add(s); par.add(p)
        if not (root / "content/samples" / s / "manifest.json").exists():
            bad.append(f"{s}: no such story")
        for old, new in e.get("fix", ()):
            have = [new if w == old else w for w in have]
        i, parts = 0, [w for w in map(words, e["ar"].split("…")) if w]
        for l in ("ar", "en", "tr"):
            t = e.get(l, "").strip()
            if parts and (have[:len(parts[0])] != parts[0]) != t.startswith("…") or parts and (have[-len(parts[-1]):] != parts[-1]) != t.endswith("…"):
                bad.append(f"{s} §{p}: his sentence is cut at its head or its end and «…» does not say so ({l})")
        for part in parts:
            j = next((k for k in range(i, len(have) - len(part) + 1) if have[k:k + len(part)] == part), None)
            if j is None:
                bad.append(f"{s} §{p}: not his letters: {' '.join(part)[:60]}"); break
            i = j + len(part)
        if not all(e.get(l, "").strip() and "{par}" in d["foot"][l] and "{old}" in d["slip"][l] and "{new}" in d["slip"][l] for l in ("en", "tr")):
            bad.append(f"{s}: English, Turkish and his name are needed")
    return bad


def data(root=ROOT):
    """{story: what the page draws under it}; stops the build when something does not hold."""
    d = json.loads((root / "content/quote495.json").read_text(encoding="utf-8")); bad = check(d, root)
    if bad:
        raise SystemExit("tools/quote495.py: " + "; ".join(bad))
    foot = lambda e, l: d["foot"][l].replace("{par}", str(e["par"])) + "".join(d["slip"][l].replace("{old}", a).replace("{new}", b) for a, b in e.get("fix", ()))
    return {e["at"]: {"ar": e["ar"], "en": e["en"], "tr": e["tr"], "by": {l: foot(e, l) for l in ("en", "tr")}} for e in d["entries"]}


if __name__ == "__main__":
    if sys.argv[1:] != ["--check"]:
        raise SystemExit(__doc__)
    print(len(data()), "quotations, 0 faults")
