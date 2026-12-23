#!/usr/bin/env python3
"""tools/eval/notes379.py — (v379-FED) what each grammar note has, and which are the weakest. Reads content/ only and changes nothing.

Four questions a note, fixed before the first count (2026-12-23):
  page      a classical SOURCE NAMED WITH ITS PLACE (page, vol:page, or the line of our own source file); and, apart, a STATEMENT quoted from it
            («…», four Arabic words or more) somewhere in the note
  low       an example taken from a story of level 1–3
  mistake   a common mistake with wrong ≠ right and its reason in English and in Turkish
  plain     the FIRST sentence of `plain.en`: 20 words or fewer, and no term of grammar that the note's own title does not name
and, with them: how many tokens (and stories) of level 1–3 point at the note, and whether each story example still stands in its story.

  python3 tools/eval/notes379.py [--json OUT] [--top 40] [--check]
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
CLITIC = "وفبكل"
def stands(q, T):
    """The words of q stand side by side in the words T (both bare); T's first word may carry a one-letter clitic more («وَالْجُبْنُ» for «الْجُبْنُ»)."""
    w = bare(q).split(); n = len(w)
    return any(T[i + 1:i + n] == w[1:] and (T[i] == w[0] or (T[i][:1] in CLITIC and T[i][1:] == w[0])) for i in range(len(T) - n + 1))
def pieces(ar):
    """What an example quotes: cut at «… — / *» and the stops; guillemets do not cut; what stands in brackets is ours, not the book's."""
    return [q.strip() for q in re.split("[—–…*/|→؛:.!؟،﴿﴾\"]", re.sub(r"\([^()]*\)|\[[^\[\]]*\]", " ", ar).replace("«", "").replace("»", "")) if bare(q)]
def sentences():
    out = {}
    for m in (ROOT / "content/samples").glob("*/manifest.json"):
        d = out[json.loads(m.read_text(encoding="utf-8"))["id"]] = {}
        for c in sorted((m.parent / "chapters").glob("*.json"), key=lambda c: int(c.stem)):
            for s in json.loads(c.read_text(encoding="utf-8")).get("sentences", []): d[int(c.stem), s["id"]] = bare(" ".join(k["surface"]["full"] for k in s.get("tokens", []) if isinstance(k.get("surface"), dict))).split()
    return out
def astray(e, W):
    """Why the story example e does not stand in its story today (None: it does). W: sentences()."""
    if e["sourceStory"] not in W: return "no such story"
    D = W[e["sourceStory"]]; run = [w for v in D.values() for w in v]; P = pieces(e["ar"]); gone = [q for q in P if not stands(q, run)]
    if gone or not P: return "not in the story: " + " / ".join(gone)
    if e.get("sentence") and not any(stands(q, v) for (c, s), v in D.items() if s == e["sentence"] and e.get("chapter") in (None, c) for q in P): return "not in the sentence it names"
def measure():
    N, S, link, st = read(); out = []; W = sentences()
    for i, n in N.items():
        src = n.get("classicalSources") or []; rest = [x for x in strings({k: v for k, v in n.items() if k not in ("examples", "commonMistakes", "title")})]
        ex = [e for e in n["examples"] if e.get("sourceStory")]; low = [e for e in ex if S.get(e["sourceStory"], (9,))[0] <= 3]
        gone = [e["ar"] for e in ex if astray(e, W)]
        good = [m for m in n["commonMistakes"] if m.get("wrong") and m.get("wrong") != m.get("right") and all((m.get("why") or {}).get(l) for l in ("en", "tr"))]
        f = first(n["plain"].get("en", "")); ttl = n["title"].get("en", "").lower(); terms = sorted({t.group(0).lower() for t in TERMS.finditer(f) if t.group(0).lower()[:4] not in ttl})
        said = [x for x in n.get("statement") or [] if x.get("ar") and x.get("book")]   # (v379-FED 2) the book's own sentence, with its book and page
        r = {"id": i, "level": n["level"], "group": n["group"], "page": any(x.get("page") for x in said) or any(PAGE.search(x) for x in src) or any(re.search(r"(?<![\u0621-\u064a])ص\s*[\d٠-٩]+", x) for x in rest), "line": any(LINE.search(x) for x in src),
             "statement": bool(said) or any(len(re.findall("[\u0621-\u064a]{2,}", bare(q))) >= 4 for x in rest for q in QUOTE.findall(x)), "examples": len(n["examples"]), "fromStory": len(ex), "low": len(low), "gone": len(gone), "goneText": gone,
             "mistakes": len(good), "first": f, "firstWords": len(f.split()), "terms": terms, "tokens13": link[i], "stories13": len(st[i])}
        r["miss"] = [k for k, bad in (("page", not (r["page"] or r["line"])), ("statement", not r["statement"]), ("low", not r["low"]), ("mistake", not good), ("plain", r["firstWords"] > 20 or bool(terms))) if bad]
        out.append(r)
    return out, {g: c for g, c in link.items() if g not in N}
MARKS = {"izhar": re.compile(r"\[([٠-٩]+)\]"), "izzi": re.compile(r"# page (\d+)"), "marah": re.compile(r"# page (\d+)"), "qawaid": re.compile(r"\[p\. (\d+)\]"), "": re.compile(r"=== p\. (\d+) \(([^)]*)\)")}
def printed(L, k, f):
    """The page mark that governs line k (from 0) of a source file: its page as the book prints it, or, where the file does not know it, volume and Shāmila page."""
    rx = next((MARKS[b] for b in ("izhar", "izzi", "marah", "qawaid") if b in f), MARKS[""])
    for i in range(k, -1, -1):
        m = rx.match(L[i])
        if m and "?" in m.groups()[-1]: return m.group(2).split("/")[0] + ":" + m.group(1) + " (الشاملة)"
        if m: return "".join(str("٠١٢٣٤٥٦٧٨٩".find(c)) if c in "٠١٢٣٤٥٦٧٨٩" else c for c in m.groups()[-1])
QUANT = (("some", r"\b(?:some|a few)\b", r"\b(?:bazı|kimi|birkaç)\b"), ("many", r"\bmany\b", r"\b(?:birçok|birçoğu)\b"), ("most", r"\b(?:most|usually|mostly)\b", r"\bçoğu\b"), ("all", r"\b(?:all|every|always|each)\b", r"\b(?:bütün|her|hep|hepsi|daima)\b"),
         ("never", r"\bnever\b", r"\bhiç\b"), ("may be", r"\b(?:can|may|sometimes)\b", r"\bbazen\b|(?:abil|ebil)|\w+(?:ama|eme)z\b|zaman zaman"))
def first_line(n):
    """The rules the two readers of the first thirty left us (coordinator, 2026-12-23): what a machine can see of them. → the faults of `plain`."""
    bad = []; en, tr = (n["plain"][g].lower() for g in ("en", "tr")); own = lambda t: re.sub("«[^»]*»", " ", t)
    for k, e, t in QUANT:
        if k == "all" and "«hepsi»" in tr: continue
        if bool(re.search(e, own(en))) != bool(re.search(t, own(tr))): bad.append("EN and TR differ in «%s»" % k)
    if re.search(r"\b(?:sonu\w*|kelimenin içi|eklenir|söylenmeyebilir|yazılma\w*|yazılamaz)\b", own(tr)) and "arapça" not in tr and not re.search("[\u0621-\u064a]", tr): bad.append("a rule of Arabic told as a rule of Turkish")
    return bad
COLON = re.compile("[\u0621-\u0652\u0670\u0640]»?\\s*[:;]\\s*«?[\u0621-\u0652\u0670\u0640]")   # an Arabic word, a colon, an Arabic word: the colon jumps into the right-to-left run
PAIR = re.compile("[\u0621-\u0652]\\s*,\\s*[\u0621-\u0652\u0640]+(?:['’]\\w+)?\\s*«")   # two Arabic words with a comma and then a gloss: one right-to-left run, and the gloss lands beside the wrong word
def check():
    """EVERY story example of EVERY note stands in its story, in the sentence it names (`astray`); every `statement` stands letter for letter at the line and page it names (note marks of the edition apart; «…» where words are left out; `read` where a
    slip of the source file is read otherwise, with its witness), and every example of these notes that names a sentence of a level 1–3 story stands there;
    a statement cut before the end of its sentence says so with «…»; the first line is short, free of terms and says the same in both languages. → the faults."""
    bad = []; one = lambda s: re.sub(r"\s+", " ", s).strip(); T = {}; ids = collections.defaultdict(set); N, S, _, _ = read()
    where = {json.loads(m.read_text(encoding="utf-8"))["id"]: m.parent for m in (ROOT / "content/samples").glob("*/manifest.json")}
    W = sentences(); bad += [(i, astray(e, W), e["sourceStory"], e["ar"][:80]) for i, n in N.items() for e in n["examples"] if e.get("sourceStory") and astray(e, W)]
    runs = lambda t: collections.Counter(re.findall(r"[\u0621-\u064a\u0671][\u0621-\u0652\u0670\u0671\u0640]*", t))
    for i, n in N.items():   # (v379-FED) what is shown to the Turkish and to the English reader stands in his language: the governor's line, the two sides of a common mistake
        if re.search(r"[A-Za-z]{3}", n.get("amil") or ""):
            if not n.get("amilTr"): bad.append((i, "the governor's line has no Turkish", n["amil"][:60]))
            elif runs(n["amil"]) != runs(n["amilTr"]): bad.append((i, "the governor's line: another Arabic in the Turkish", n["id"]))
        for k, m in enumerate(n.get("commonMistakes") or []):
            for f in ("wrong", "right"):
                if re.search(r"[A-Za-zçğıöşüâîû]{2}", m[f]) and not m.get(f + "En"): bad.append((i, "no English for the Turkish side of a mistake", k, m[f][:60]))
                elif m.get(f + "En") and runs(m[f]) != runs(m[f + "En"]): bad.append((i, "another Arabic in the English side of a mistake", k, dict(runs(m[f]) - runs(m[f + "En"])), dict(runs(m[f + "En"]) - runs(m[f]))))
    for i, n in N.items():
        if not n.get("statement"): continue
        for x in n["statement"]:
            f, l = x["source"].rsplit(":", 1); a, z = (l.split("-") + [l])[:2]; L = T.setdefault(f, (ROOT / f).read_text(encoding="utf-8").split("\n")); t = one(" ".join(L[int(a) - 1:int(z)]))
            ar, r = one(x["ar"]), x.get("read"); ar = ar.replace(r["read"], r["print"]) if r else ar; parts = [one(q) for q in ar.split("…") if q.strip()]; ok = False
            for t2 in (re.sub(r"\s*\([٠-٩]+\)|(?<=[\u0621-\u0652])[٠-٩]+", "", t), t):
                at = 0
                for q in parts:
                    at = t2.find(q, at) + len(q) if t2.find(q, at) >= 0 else -1
                    if at < 0: break
                if at >= 0: ok = True; break
            if not ok: bad.append((i, "not at its line", x["source"], t2[:80]))
            elif not ar.endswith("…") and not re.match(r"\s*(?:$|[.؛:»\"﴾])", t2[at:]) and not re.search(r"[.؛:]$", ar) and one(t2[at:])[:1] in "،,و" and not x.get("whole"): bad.append((i, "cut without «…»", x["id"], t2[at:at + 40]))
            if r and not (r.get("why") and r["read"] in x["ar"]): bad.append((i, "a reading without its witness", x["id"]))
            if printed(L, int(a) - 1, f) != x["page"]: bad.append((i, "another page", x["page"], printed(L, int(a) - 1, f)))
            if not (x.get("en") and x.get("tr") and x.get("book") and x.get("id")): bad.append((i, "not whole", x.get("id")))
            if len({ar.count("…"), x["en"].count("…"), x["tr"].count("…")} - {0}) and not ("…" in x["en"] and "…" in x["tr"]) and "…" in ar: bad.append((i, "«…» not in the translation", x["id"]))
            ids[x["id"]].add(x["ar"])
        low = 0
        for e in n["examples"]:
            if not e.get("sentence") or not e.get("chapter") or S.get(e.get("sourceStory"), (9,))[0] > 3: continue
            D = json.loads((where[e["sourceStory"]] / "chapters" / ("%s.json" % e["chapter"])).read_text(encoding="utf-8")); s = [s for s in D["sentences"] if s["id"] == e["sentence"]]
            if not s or e["ar"] not in " ".join(k["surface"]["full"] for k in s[0]["tokens"]): bad.append((i, "not in the story", e["sourceStory"], e["sentence"]))
            else: low += 1
            bad += [(i, "a colon between two Arabic words", g, e[g]) for g in ("en", "tr") if e.get("chapter") and COLON.search(e.get(g) or "")]
            bad += [(i, "two Arabic words run together before a gloss", g, e[g]) for g in ("en", "tr") if PAIR.search(e.get(g) or "")]
        if not low: bad.append((i, "no example from a level 1–3 story"))
        for g in ("en", "tr"):
            h = [q for q in (n.get("explanation") or {}).get(g, "").split("\n\n")[:3]]
            if n["plain"][g] in h or len(set(h)) < len(h): bad.append((i, "the first line stands again in the explanation", g, h))
            if COLON.search(n["plain"][g]): bad.append((i, "a colon between two Arabic words", g, n["plain"][g]))
            if len([w for w in n["plain"][g].split() if re.search(r"\w", w)]) > 16: bad.append((i, "first line long", g))
        if [t for t in TERMS.findall(n["plain"]["en"]) if t.lower() != "tanwin"]: bad.append((i, "a term in the first line", n["plain"]["en"]))
        bad += [(i, b, n["plain"]["en"], n["plain"]["tr"]) for b in first_line(n)]
    return bad + [("", "one id, two sentences", k) for k, v in ids.items() if len(v) > 1]
def main():
    P = argparse.ArgumentParser(); P.add_argument("--json"); P.add_argument("--check", action="store_true", help="the statements and the examples of the notes that carry `statement`"); P.add_argument("--top", type=int, default=30); A = P.parse_args()
    if A.check: b = check(); print("\n".join(map(str, b)) or "every statement stands at its line and page, every level 1–3 example in its sentence"); raise SystemExit(bool(b))
    R, lost = measure(); n = len(R)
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
