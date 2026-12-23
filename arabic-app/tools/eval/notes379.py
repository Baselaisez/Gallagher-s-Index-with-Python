#!/usr/bin/env python3
"""tools/eval/notes379.py — (v379-FED) what each grammar note has, and which are the weakest. Reads content/ only and changes nothing.

Four questions a note, fixed before the first count (2026-12-23):
  page      a classical SOURCE NAMED WITH ITS PLACE (page, vol:page, or the line of our own source file); and, apart, a STATEMENT quoted from it
            («…», four Arabic words or more) somewhere in the note
  low       an example taken from a story of level 1–3
  mistake   a common mistake with wrong ≠ right and its reason in English and in Turkish
  plain     the FIRST sentence of `plain.en`: 20 words or fewer, and no term of grammar that the note's own title does not name
and, with them: how many tokens (and stories) of level 1–3 point at the note, and whether each story example still stands in its story.

  python3 tools/eval/notes379.py [--json OUT] [--top 40]
"""
import argparse, collections, json, pathlib, re, unicodedata
ROOT = pathlib.Path(__file__).resolve().parents[2]
PAGE = re.compile(r"(?:(?<![\u0621-\u064a])(?:ص|صـ|صفحة)\s*\.?\s*[\d٠-٩]+)|[\d٠-٩]+\s*[:/]\s*[\d٠-٩]+|\bpp?\.\s*\d+")
LINE = re.compile(r"(?<![\u0621-\u064a])س\s*[\d٠-٩]+|src\.txt")
QUOTE = re.compile(r"«([^«»]*)»")
TERMS = re.compile(r"\b(?:mans?ub|manṣūb|marfuʿ?|marfūʿ|majrur|majrūr|majzum|majzūm|nasb|naṣb|raf[ʿ'’]|jarr|jazm|i[ʿ'’]?r[aā]b|maf[ʿ'’]?[uū]l|f[aā][ʿ'’]il|mubtada[ʾ'’]?|khabar|hal|ḥāl|tamy[iī]z|i[dḍ][aā]fa|mu[dḍ][aā]f|mu[dḍ][aā]ri[ʿ'’]?|m[aā][dḍ][iī]|ma[sṣ]dar|mu[ʿ'’]rab|mabn[iī]|[ʿ'’]?a[tṭ]f|badal|na[ʿ'’]t|tawk[iī]d|musnad|isn[aā]d|[ʿ'’][aā]mil|ajwaf|n[aā]qi[sṣ]|mith[aā]l|laf[iī]f|insh[aā][ʾ'’]?|qa[sṣ]r|taqd[iī]r|ma[hḥ]all|jumla|[zẓ]arf|b[aā]bs?|wazn|accusative|nominative|genitive|jussive|nakira|ma[ʿ'’]rifa|tanw[iī]n|diptote|kin[aā]ya|maj[aā]z)(?![\wʿʾ])", re.I)
def bare(s): return re.sub(r"\s+", " ", re.sub("[^\u0621-\u064a ]", " ", re.sub("[\u0622\u0623\u0625\u0671]", "\u0627", re.sub("[\u0610-\u061a\u0640\u064b-\u065f\u0670\u06d6-\u06ed]", "", unicodedata.normalize("NFC", s))))).strip()
def strings(x):
    if isinstance(x, str): yield x
    elif isinstance(x, dict):
        for v in x.values(): yield from strings(v)
    elif isinstance(x, list):
        for v in x: yield from strings(v)
def first(s): return re.split(r"(?<=[.!?:;])\s|\s[—–]\s", s.strip())[0]
def read():
    N = {}; S = {}; link = collections.Counter(); st = collections.defaultdict(set)
    for f in sorted((ROOT / "content/grammar").glob("*.json")): n = json.loads(f.read_text(encoding="utf-8")); N[n["id"]] = n
    for m in sorted((ROOT / "content/samples").glob("*/manifest.json")):
        d = json.loads(m.read_text(encoding="utf-8")); t = []
        for c in sorted((m.parent / "chapters").glob("*.json")):
            for s in json.loads(c.read_text(encoding="utf-8")).get("sentences", []):
                t.append(" ".join(k["surface"]["full"] for k in s.get("tokens", []) if isinstance(k.get("surface"), dict)))
                if d["level"] <= 3:
                    for k in s.get("tokens", []):
                        for g in k.get("grammar") or []: link[g] += 1; st[g].add(d["id"])
        S[d["id"]] = (d["level"], bare(" ".join(t)))
    return N, S, link, st
def measure():
    N, S, link, st = read(); out = []
    for i, n in N.items():
        src = n.get("classicalSources") or []; rest = [x for x in strings({k: v for k, v in n.items() if k not in ("examples", "commonMistakes", "title")})]
        ex = [e for e in n["examples"] if e.get("sourceStory")]; low = [e for e in ex if S.get(e["sourceStory"], (9,))[0] <= 3]
        gone = [e["ar"] for e in ex if e["sourceStory"] not in S or not any(len(bare(q).split()) >= min(2, len(bare(e["ar"]).split())) and bare(q) in S[e["sourceStory"]][1] for q in re.split("[—–؛،.…:؟!/«»()]", e["ar"]))]
        good = [m for m in n["commonMistakes"] if m.get("wrong") and m.get("wrong") != m.get("right") and all((m.get("why") or {}).get(l) for l in ("en", "tr"))]
        f = first(n["plain"].get("en", "")); ttl = n["title"].get("en", "").lower(); terms = sorted({t.group(0).lower() for t in TERMS.finditer(f) if t.group(0).lower()[:4] not in ttl})
        r = {"id": i, "level": n["level"], "group": n["group"], "page": any(PAGE.search(x) for x in src) or any(re.search(r"(?<![\u0621-\u064a])ص\s*[\d٠-٩]+", x) for x in rest), "line": any(LINE.search(x) for x in src),
             "statement": any(len(re.findall("[\u0621-\u064a]{2,}", bare(q))) >= 4 for x in rest for q in QUOTE.findall(x)), "examples": len(n["examples"]), "fromStory": len(ex), "low": len(low), "gone": len(gone), "goneText": gone,
             "mistakes": len(good), "first": f, "firstWords": len(f.split()), "terms": terms, "tokens13": link[i], "stories13": len(st[i])}
        r["miss"] = [k for k, bad in (("page", not (r["page"] or r["line"])), ("statement", not r["statement"]), ("low", not r["low"]), ("mistake", not good), ("plain", r["firstWords"] > 20 or bool(terms))) if bad]
        out.append(r)
    return out, {g: c for g, c in link.items() if g not in N}
def main():
    P = argparse.ArgumentParser(); P.add_argument("--json"); P.add_argument("--top", type=int, default=30); A = P.parse_args(); R, lost = measure(); n = len(R)
    print("%d notes; %d of them pointed at by a token of a level 1–3 story" % (n, sum(1 for r in R if r["tokens13"])))
    for who, L in (("all", R), ("pointed at from level 1–3", [r for r in R if r["tokens13"]]), ("of level 1–3 themselves", [r for r in R if r["level"] <= 3])):
        c = collections.Counter(k for r in L for k in r["miss"])
        print("  %-28s %3d · no source with its place %d (page %d, line of our file only %d) · no statement quoted %d · neither %d · no example from a level 1–3 story %d · no common mistake %d · first line not plain %d (over 20 words %d, a term unexplained %d)" % (
            who, len(L), c["page"], sum(r["page"] for r in L), sum(r["line"] and not r["page"] for r in L), c["statement"], sum("page" in r["miss"] and "statement" in r["miss"] for r in L), c["low"], c["mistake"], c["plain"], sum(r["firstWords"] > 20 for r in L), sum(bool(r["terms"]) for r in L)))
        print("  %-28s missing: %s" % ("", " · ".join("%d of the five: %d" % (k, v) for k, v in sorted(collections.Counter(len(r["miss"]) for r in L).items()))))
    print("  story examples no longer standing in their story: %d of %d, in %d notes" % (sum(r["gone"] for r in R), sum(r["fromStory"] for r in R), sum(bool(r["gone"]) for r in R)))
    if lost: print("  !! tokens of level 1–3 point at notes that do not exist: %s" % lost)
    print("\nthe weakest first (missing most, then most pointed at from level 1–3):")
    for r in sorted(R, key=lambda r: (not r["tokens13"], -len(r["miss"]), -r["tokens13"]))[:A.top]: print("  %-44s L%d %-7s %-36s tokens %4d in %3d stories" % (r["id"], r["level"], r["group"], ",".join(r["miss"]), r["tokens13"], r["stories13"]))
    if A.json: pathlib.Path(A.json).write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8")
if __name__ == "__main__": main()
