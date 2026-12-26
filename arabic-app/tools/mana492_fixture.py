#!/usr/bin/env python3
"""(v492-FIL) writes qissa_core/tests/fixtures/mana492.json: the cases both twins of the verb-meaning engine must answer alike (qissa_core/mana492.py, Mana492 in
the page). One case of every form the shelf has (kind, person, not, passive) and two of every reason to be silent, the shortest sentences first.

    python3 tools/mana492_fixture.py           write the file
    python3 tools/mana492_fixture.py --count   the whole shelf: how many verbs say what they mean here, by level, and why the others are silent"""
import collections
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from qissa_core import mana492  # noqa: E402

OUT = ROOT / "qissa_core/tests/fixtures/mana492.json"


def shelf():
    """(story, level, chapter, sentence, place, token, entry) of every verb"""
    for d in sorted((ROOT / "content/samples").iterdir()):
        if not (d / "glossary.json").exists() or not (d / "manifest.json").exists():
            continue
        E, lv = json.loads((d / "glossary.json").read_text(encoding="utf-8"))["entries"], json.loads((d / "manifest.json").read_text(encoding="utf-8")).get("level")
        for f in sorted((d / "chapters").glob("*.json")):
            for s in json.loads(f.read_text(encoding="utf-8"))["sentences"]:
                for i, t in enumerate(s["tokens"]):
                    if t.get("pos") == "verb":
                        yield d.name, lv, f.stem, s, i, t, E.get(t["lex"])


def small(t):
    """what the engine reads of a token, in the page's own spelling"""
    o = {"s": {"full": t["surface"]["full"]}, "lex": t["lex"], "pos": t.get("pos"), "irab": {"ar": (t.get("irab") or {}).get("ar", "")}}
    if t.get("punctAfter"):
        o["punctAfter"] = t["punctAfter"]
    if t.get("segments"):
        o["segments"] = [{"form": x["form"], "lex": x["lex"]} for x in t["segments"]]
    if t.get("lahn"):
        o["lahn"] = t["lahn"]
    return o


def main():
    count, box = collections.Counter(), collections.defaultdict(list)
    for st, lv, ch, s, i, t, e in shelf():
        r = mana492.of(t, s, i, e, why=True)
        low = "1-2" if lv <= 2 else "3+"
        count[low, "all"] += 1
        if not r:
            continue
        if "silent" in r:
            count[low, "silent: " + r["silent"]] += 1
            key, n = r["silent"], 2
        else:
            count[low, "said"] += 1
            count[low, "said: " + r["kind"] + (" not" if r["neg"] else "") + (" passive" if r["f"]["v"] == "pas" else "")] += 1
            key, n = (r["kind"], r["neg"], r["f"]["v"], mana492.GROUP[r["f"]["p"]], bool(r.get("own")), bool(r.get("cant")), r["tr"] and "celâllen" in r["tr"], r["tr"] and "rahmet et" in r["tr"]), 1
        box[key].append((len(s["tokens"]), st, ch, s, i, e, r, n))
    if "--count" in sys.argv:
        for low in ("1-2", "3+"):
            print(low, " · ".join(f"{k[1]} {v}" for k, v in count.most_common() if k[0] == low))
        return
    out = []
    for key in sorted(box, key=str):
        for _, st, ch, s, i, e, r, n in sorted(box[key], key=lambda x: x[:3] + (x[3]["id"], x[4]))[:box[key][0][7]]:
            T = s["translation"]
            a = max(0, i - 15)      # nothing further back is asked for in these cases
            assert mana492.of(s["tokens"][i], dict(s, tokens=s["tokens"][a:i + 7]), i - a, e, why=True).get("silent", 0) == r.get("silent", 0)
            out.append({"at": f"{st} {ch}:{s['id']}:{i}", "i": i - a, "tokens": [small(t) for t in s["tokens"][a:i + 7]], "translation": {"tr": T.get("tr"), "en": T.get("en")},
                        "entry": {k: e[k] for k in ("lemma", "root", "gloss") if e.get(k)}, **({"silent": r["silent"]} if "silent" in r else {"tr": r["tr"], "en": r["en"], "kind": r["kind"]})})
    OUT.write_text(json.dumps({"note": "written by tools/mana492_fixture.py; both twins answer these alike", "cases": out}, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    print(len(out), "cases", OUT.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
