#!/usr/bin/env python3
"""sources_proof_v373.py [--json OUT.json] — every story on the shelf whose text is RECEIVED (its attribution does not open «ORIGINAL»), proved
sentence by sentence against the source text(s) in research/sources (v373-SRC; the v371-A / v372-STO span-guard pattern made shelf-wide).

The source files of a story: every research/sources/<file> its attribution names, every file whose name starts with the story's id, and the
WITNESSES below (a print fetched in v373-SRC for a story whose received text was not in research/sources). A file's text is read without its
«#» comment lines, its «=== p. … ===» page headers and its «--- hashiya ---» blocks (the editor's notes); a «--- matn (marked) ---» block is
read only where the witness is declared MARKED (a commentary's own marked matn).

For each sentence: its letters (vowels, shadda, tatweel, punctuation, digits and spaces dropped; hamza seats, alif maqṣūra, tāʾ marbūṭa folded
— the lenient fold) are looked for in the sources' letters. «whole» = found; otherwise the best window of the source by the sentence's
first words, and the share of its words found there in order: «near» (≥ 80 %, the divergences listed word by word) or «not found».
NOTHING is changed: where a story and its source differ, the story's received wording stands and the difference is listed for the owner.
Run with `python3 -I` from arabic-app/.
"""
import json, glob, os, re, sys, unicodedata, difflib
APP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(APP, "research/sources")
WITNESSES = {   # story id → [(file, marked?)] — the prints fetched in v373-SRC
    "al-kafiya": [("al-kafiya-matn-shamela-src.txt", False)],
    "shudhur-al-dhahab": [("shudhur-al-dhahab-matn-shamela-src.txt", False)],
    "mukhtasar-al-manar": [("khulasat-al-afkar-mukhtasar-al-manar-src.txt", True)],
    "kitab-al-buyu": [("mukhtasar-al-quduri-src.txt", False)],
    "kitab-al-kaffarat": [("mukhtasar-al-quduri-src.txt", False)],
    "wasiyyat-abi-yusuf-L5": [("ashbah-ibn-nujaym-wasiyya-abi-yusuf-src.txt", False)],
    "talkhis-al-miftah": [("bughyat-al-idah-talkhis-src.txt", False)],
}
def fold(s):
    s = unicodedata.normalize("NFC", s)
    s = re.sub("[\u064b-\u0652\u0670\u0640\u0653-\u065f\u06d6-\u06ed]", "", s).replace("\u0671", "\u0627")
    s = re.sub("[أإآ]", "ا", s).replace("ى", "ي").replace("ة", "ه").replace("ؤ", "و").replace("ئ", "ي").replace("ء", "")
    return re.sub("[^\u0621-\u064a]", "", s)
_cache = {}
def text(f, marked=False):
    if (f, marked) in _cache: return _cache[(f, marked)]
    keep, mode = [], "body"
    for l in open(os.path.join(SRC, f), encoding="utf-8", errors="replace").read().split("\n"):
        if l.startswith("==="): mode = "body"; continue
        if l.startswith("--- hashiya"): mode = "h"; continue
        if l.startswith("--- matn (marked)"): mode = "m"; continue
        if l.startswith("#"): continue
        if (marked and mode == "m") or (not marked and mode == "body"): keep.append(l)
    t = "\n".join(keep)
    _cache[(f, marked)] = (fold(t), [w for w in (fold(x) for x in t.split()) if w])
    return _cache[(f, marked)]
def proof_story(d, m):
    sid = m["id"]; att = json.dumps(m.get("attribution", {}), ensure_ascii=False)
    files = sorted({f for f in re.findall(r"research/sources/([\w\-\.]+\.(?:txt|md|json|jsonl))", att)} |
                   {f for f in os.listdir(SRC) if f.startswith(sid + "-") or f.startswith(sid + ".")})
    files = [(f, False) for f in files if os.path.isfile(os.path.join(SRC, f))] + WITNESSES.get(sid, [])
    F = "".join(text(f, mk)[0] for f, mk in files); W = [w for f, mk in files for w in text(f, mk)[1]]
    rows = []
    for cf in sorted(glob.glob(os.path.join(d, "chapters/*.json")), key=lambda p: int(re.sub(r"\D", "", os.path.basename(p)) or 0)):
        c = json.load(open(cf, encoding="utf-8"))
        for s in c["sentences"]:
            ws = [w for w in (fold(t["surface"]["full"]) for t in s["tokens"]) if w]
            if not ws: continue
            if "".join(ws) in F: rows.append({"ch": c["chapter"], "s": s["id"], "share": 1.0}); continue
            best, n = (0.0, []), len(ws)
            cands = [i for i, w in enumerate(W) if w == ws[0] or (n > 1 and w == ws[1])][:400]
            for i in cands:
                win = W[max(0, i - 2): i + n + 4]
                sm = difflib.SequenceMatcher(None, ws, win, autojunk=False)
                r = sum(b.size for b in sm.get_matching_blocks()) / n
                if r > best[0]:
                    ops = [(tag, " ".join(ws[a:b]), " ".join(win[c2:e])) for tag, a, b, c2, e in sm.get_opcodes() if tag != "equal"]
                    while ops and ops[0][0] == "insert": ops = ops[1:]
                    while ops and ops[-1][0] == "insert": ops = ops[:-1]
                    best = (r, ops)
            row = {"ch": c["chapter"], "s": s["id"], "share": round(best[0], 3), "translation": s["translation"]["en"][:140]}
            if best[0] >= 0.8: row["story_vs_source"] = best[1][:8]
            rows.append(row)
    whole = sum(1 for r in rows if r["share"] == 1.0); near = sum(1 for r in rows if 0.8 <= r["share"] < 1); nf = len(rows) - whole - near
    return {"id": sid, "sources": [f + (" (marked matn)" if mk else "") for f, mk in files], "sentences": len(rows), "whole": whole, "near": near,
            "not_found": nf, "rows": [r for r in rows if r["share"] < 1.0] if files else "no source text in research/sources"}
if __name__ == "__main__":
    out = []
    for mf in sorted(glob.glob(os.path.join(APP, "content/samples/*/manifest.json"))):
        m = json.load(open(mf, encoding="utf-8")); en = (m.get("attribution") or {}).get("en", "")
        if "ORIGINAL" in en[:60] or "An original" in en[:40]: continue
        out.append(proof_story(os.path.dirname(mf), m))
        r = out[-1]
        print("%-44s %4d sentences  whole %4d  near %3d  not found %4d  %s" % (r["id"], r["sentences"], r["whole"], r["near"], r["not_found"], ", ".join(r["sources"])[:80]))
    if "--json" in sys.argv:
        json.dump(out, open(sys.argv[sys.argv.index("--json") + 1], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
