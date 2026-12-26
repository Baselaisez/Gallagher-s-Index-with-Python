#!/usr/bin/env python3
"""(v494-HCV-N) What the page needs to answer the hoca in the «Neden» chains, from content/neden494.json: which nouns are singular and which are broken plurals where the dictionary does not say, and what governs a ẓarf where its line does not say.

    python3 tools/neden494.py --check     does every ẓarf of the table still stand where it was read, and its governor with it?

The build calls page(): it stops when a word of the table has moved, for the page would name a wrong governor. Mend the entry then: read the sentence, and write its word, its governor and their places anew (or take the entry away: the page then keeps its general words)."""
import json, sys, unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hoca492

ROOT = Path(__file__).resolve().parent.parent
FILE = ROOT / "content" / "neden494.json"
WHY = {"soylenmemis": "H", "cevap": "A", "cevabi": "J", "belirsiz": "B"}   # an unspoken word · its unspoken answer · its answer, spoken, but no verb of this sentence · read two ways, so said in general words


def _tokens():
    """story id → {(chapter number, sentence id): [surface forms]}, read once a story."""
    seen = {}

    def of(sid):
        if sid not in seen:
            try: files = sorted((hoca492.folder(sid) / "chapters").glob("*.json"))
            except (SystemExit, StopIteration, FileNotFoundError, KeyError): files = []
            seen[sid] = {(f.stem, s["id"]): [unicodedata.normalize("NFC", t["surface"]["full"]) for t in s["tokens"]] for f in files for s in json.loads(f.read_text(encoding="utf-8"))["sentences"]}
        return seen[sid]
    return of


def faults(d):
    out, of, had = [], _tokens(), set()
    for name in ("tekil", "coklu", "belirsiz"):
        for w in d[name]:
            if not w or w != w.strip() or " " in w: out.append(f"{name}: «{w}» is no single word")
            if w in had: out.append(f"{name}: «{w}» stands in two lists")
            had.add(w)
    keys = set()
    for e in d["zarf"]:
        at = f"{e['story']} {e['chapter']} {e['sentence']} {e['token']}"; toks = of(e["story"]).get((str(e["chapter"]), e["sentence"]))
        if at in keys: out.append(f"{at}: twice")
        keys.add(at)
        if not toks: out.append(f"{at}: no such sentence"); continue
        if e["token"] >= len(toks) or toks[e["token"]] != e["word"]: out.append(f"{at}: «{e['word']}» does not stand there")
        elif isinstance(e["amil"], int):
            if e["amil"] >= len(toks) or toks[e["amil"]] != e["amil_word"] or e["amil"] == e["token"]: out.append(f"{at}: its governor «{e['amil_word']}» does not stand there")
        elif e["amil"] not in WHY: out.append(f"{at}: «{e['amil']}» says nothing")
    return out


def page():
    d = json.loads(FILE.read_text(encoding="utf-8")); bad = faults(d)
    if bad: raise ValueError("content/neden494.json: " + "; ".join(bad[:6]))
    z = {}
    for e in d["zarf"]: z.setdefault(e["story"], []).append(f"{e['chapter']}.{e['sentence']}.{e['token']}={WHY.get(e['amil'], e['amil'])}")
    return {"sg": " ".join(d["tekil"]), "br": " ".join(d["coklu"]), "any": " ".join(d["belirsiz"]), "z": {k: " ".join(v) for k, v in z.items()}}


if __name__ == "__main__":
    d = json.loads(FILE.read_text(encoding="utf-8")); bad = faults(d)
    for x in bad[:40]: print(x)
    print(f"{len(d['tekil'])} singular, {len(d['coklu'])} broken plural, {len(d['belirsiz'])} left open; {len(d['zarf'])} ẓarfs in {len({e['story'] for e in d['zarf']})} stories ({sum(isinstance(e['amil'], int) for e in d['zarf'])} with their governor named), {len(bad)} faults"); sys.exit(1 if bad else 0)
