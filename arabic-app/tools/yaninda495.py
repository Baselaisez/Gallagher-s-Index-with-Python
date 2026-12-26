#!/usr/bin/env python3
"""What stands beside a sentence (v495-HCV): content/yaninda495.json, read by the build.

    python3 tools/yaninda495.py --check     every place exists, the hoca's words are his answer's letters, a weak mark says what the story's own source note says
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILE = ROOT / "content" / "yaninda495.json"
KINDS = ("hoca", "zayif", "rical")


def check(d, root=ROOT):
    bad, seen = [], set()
    ledger = {e["id"]: e for e in json.loads((root / "content" / "hoca494_cevap.json").read_text(encoding="utf-8"))["entries"]}
    for e in d["entries"]:
        i, at = e.get("id"), e.get("at") or []
        if e.get("kind") not in KINDS:
            bad.append(f"{i}: kind {e.get('kind')}")
        if not at or not all((e.get(k) or "").strip() for k in ("tr", "en")):
            bad.append(f"{i}: a place, Turkish and English are needed")
        if not set(e.get("open", [])) <= set(at):
            bad.append(f"{i}: open names a place that is not in at")
        for p in at:
            story, ch, sid = (p.split(":") + ["", ""])[:3]
            f = root / "content" / "samples" / story / "chapters" / f"{ch}.json"
            if p in seen:
                bad.append(f"{i}: {p} twice")
            seen.add(p)
            if not f.exists() or not any(s["id"] == sid for s in json.loads(f.read_text(encoding="utf-8"))["sentences"]):
                bad.append(f"{i}: no sentence {p}")
                continue
            if e.get("kind") == "zayif":   # the grade and who gave it are the note's, not ours
                a = json.loads((root / "content" / "samples" / story / "manifest.json").read_text(encoding="utf-8"))["attribution"]
                for lang, word in (("tr", "ZAYIF"), ("en", "WEAK")):
                    who, where = e[lang].rstrip(")").split(" (")
                    if not all(x in a[lang] for x in (word, who, where)):
                        bad.append(f"{i}: the source note of {story} does not say this ({lang})")
        if e.get("kind") == "hoca" and e.get("tr") != (ledger.get(i) or {}).get("words"):
            bad.append(f"{i}: not the hoca's own words, letter for letter")
    return bad


def data(root=ROOT):
    """{story:ch:sentence: what the page draws}; stops the build when something does not hold."""
    d = json.loads((root / "content" / "yaninda495.json").read_text(encoding="utf-8"))
    bad = check(d, root)
    if bad:
        raise SystemExit("tools/yaninda495.py: " + "; ".join(bad[:8]))
    return {p: {"k": e["kind"], "tr": e["tr"], "en": e["en"], **({"ar": e["ar"]} if e.get("ar") else {}), **({"o": 1} if p in e.get("open", []) else {})}
            for e in d["entries"] for p in e["at"]}


if __name__ == "__main__":
    if sys.argv[1:] != ["--check"]:
        raise SystemExit(__doc__)
    print(len(data()), "sentences, 0 faults")
