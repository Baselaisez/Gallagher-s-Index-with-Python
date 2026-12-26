#!/usr/bin/env python3
"""(v491-EMB) content/lessons491.json — the first sittings in the order of the Emsile and the Binâ, read against the engine and the tales.

    python3 tools/lessons491.py --check      every rule below; exit 1 with the list where one fails

  1  a verb form is given as {root, bab, cell}; `s`, the form as it is written, must be what the Conjugator builds for that cell (the
     masdar of a bare verb is heard, not built: it must be the masdar the shelf's own dictionary gives for that root and bab);
  2  a sentence is given as {st, ch, sen, from, to}; the tokens must exist, and it may not touch a line content/rules/verse_sentences.json lists as a
     verse (a story that list does not know is refused too: run tools/verse_sentences.py first);
  3  a question has two to four different options and exactly ONE right one, and the right one is worked out here from the cells or the tokens,
     never taken from the file; the hint does not write the answer;
  4  nothing is asked that was not shown: a form stands in this sitting's tale, rule or worked lines, or in an earlier sitting; a new root may be asked only
     under a pattern already shown, with a form of it standing in the question as `base` (a `door` question gives the pair itself); the Arabic words inside our own sentences follow the same rule;
  5  at most 45 words stand before the learner acts (an action: a covered line, a gap, a question);
     (v492-ILK) `more`: verbs from which the page makes further questions of the same rules (a repeated round, a like question, the two later proofs):
     every form the engine's, nine meanings in both languages, and for every sitting at least ten of them that stand nowhere in it; the lines about the
     form that was chosen speak only of what that sitting has shown;
     (v493-EMS) the four commands and the fourteen persons: `cell` may be liya, amr, m0…m13, z0…z13 (the engine's order of persons; m past, z present); a
     form that is said of two persons («هِيَ تَنْصُرُ», «أَنْتَ تَنْصُرُ») is asked only with its pronoun; `tales` are small tales of our own that stand in no
     shelf, st "@id": every verb in them is an engine cell too, every word has its meaning in both languages; every sitting ends with `find`, one line
     of a shelf story, never a verse, in which the page's own reading of the story's verb tables finds today's form;
  6  every text is there in Turkish and in English;  7  the file says it waits for the hoca (pending-scholarly-review).
What it cannot see: whether a rule is well put, and whether a meaning is right. That is the hoca's.
"""
import glob, json, re, sys
from functools import lru_cache
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path: sys.path.insert(0, str(ROOT))
from qissa_core.core_grammar.sarf.tasrif import Conjugator
from qissa_core import mana492
sys.path.insert(0, str(Path(__file__).resolve().parent))
import hoca492
ROWS = [(None, "mazi"), (None, "mudari"), (None, "masdar"), (None, "fail"), (None, "maful"), ("لَمْ", "majzum"), ("لَمَّا", "majzum"), ("مَا", "mudari"), ("لَا", "mudari"), ("لَنْ", "mansub")]
KEYS = ("mazi", "mudari", "masdar", "fail", "maful", "lam", "lamma", "ma", "la", "lan")
# (v493-EMS) after the ten: the four commands, then the persons of the past (m) and of the present (z) in the engine's order: 0 he 1 they two 2 they 3 she 4 they two f. 5 they f. 6 you 7 you two 8 you pl. 9 you f. 11 you f. pl. 12 I 13 we (10, «you two» of women, is written and said as 7)
PERS = [i for i in range(14) if i != 10]; PRO = {0: "هُوَ", 1: "هُمَا", 2: "هُمْ", 3: "هِيَ", 4: "هُمَا", 5: "هُنَّ", 6: "أَنْتَ", 7: "أَنْتُمَا", 8: "أَنْتُمْ", 9: "أَنْتِ", 11: "أَنْتُنَّ", 12: "أَنَا", 13: "نَحْنُ"}
CMD = ("liya", "laya", "emr", "nahy")
ROWS += [(None, "liya"), ("لَا", "majzum"), (None, "amr"), ("لَا", "majzum2")] + [(None, t + str(i)) for t in "mz" for i in PERS]
KEYS += CMD + tuple(t + str(i) for t in "mz" for i in PERS); ROWKEY = dict(zip(ROWS, KEYS)); new = lambda k: k in KEYS[10:]
GOV = {p: c for p, c in ROWS if p}; SMALL = {"فَهُوَ", "وَذَاكَ"} | set(GOV) | set(PRO.values())
END = {"un": "\u064C", "an": "\u064B" + "ا"}; MARKS = {"\u064E": "a", "\u064F": "u", "\u0650": "i", "\u0652": "0"}
AR = re.compile("[\u0621-\u0652\u0670]+"); LIMIT = 45


@lru_cache(None)
def cells(root, bab):
    p = Conjugator().conjugate(root, "I", bab); p = dict(p)
    if not p.get("ok"): return {}
    o = {c: (p[c][0] if isinstance(p[c], (list, tuple)) else p[c]) for c in ("mazi", "mudari", "majzum", "mansub", "fail", "maful", "majzum2", "amr") if p.get(c)}
    for t, c in (("m", "mazi"), ("z", "mudari")): o.update({f"{t}{i}": p[c][i] for i in PERS})
    if o.get("majzum"): o["liya"] = "لِ" + o["majzum"]
    return o


@lru_cache(None)
def heard():
    """(he did, he does) -> the masdars the shelf's dictionaries give for that bare verb"""
    out = {}
    for f in glob.glob(str(ROOT / "content/samples/*/morphology.json")):
        for v in json.loads(Path(f).read_text(encoding="utf-8"))["verbs"].values():
            if v.get("masdar") and v.get("mazi") and v.get("mudari"):
                out.setdefault((v["mazi"][0], v["mudari"][0]), set()).update(x.strip() for x in v["masdar"].split("/"))
    return out


def written(f):
    if f["cell"] == "masdar":
        c = cells(f["root"], f["bab"]); m = sorted(heard().get((c.get("mazi"), c.get("mudari")), ())); b = m[0] if len(m) == 1 else None
    else: b = cells(f["root"], f["bab"]).get(f["cell"])
    if b is None: return None
    return b + END[f["end"]] if f.get("end") else b


@lru_cache(None)
def chapter(st, ch):
    if st[:1] == "@":          # (v493-EMS) a small tale of our own, written in lessons491.json itself
        T = own_tales().get(st[1:]); return {s["id"]: [dict({"surface": {"full": w["s"]}, "pos": "verb" if w.get("v") else "word", "punctAfter": w.get("p", ""), "grammar": [], "lex": ""}, own=w) for w in s["w"]] for s in T["parts"][ch - 1]} if T and 0 < ch <= len(T["parts"]) else None
    p = ROOT / f"content/samples/{st}/chapters/{ch}.json"
    return {s["id"]: s["tokens"] for s in json.loads(p.read_text(encoding="utf-8"))["sentences"]} if p.exists() else None


OWN = {}          # the small tales of the file that is being read (check, resolved and index put them there)


def own_tales(): return OWN


def take(D):
    OWN.clear(); OWN.update(D.get("tales") or {}); chapter.cache_clear(); whole.cache_clear(); return D


@lru_cache(None)
def whole(st, ch):
    if st[:1] == "@": return {s["id"]: {"id": s["id"], "tokens": chapter(st, ch)[s["id"]], "translation": {"tr": s["tr"], "en": s["en"]}} for s in own_tales()[st[1:]]["parts"][ch - 1]}
    return {s["id"]: s for s in json.loads((ROOT / f"content/samples/{st}/chapters/{ch}.json").read_text(encoding="utf-8"))["sentences"]}


def verses(): return json.loads((ROOT / "content/rules/verse_sentences.json").read_text(encoding="utf-8"))["st"]


words = lambda t: len([w for w in t.split() if re.search(r"\w", w)])
isref = lambda o: isinstance(o, dict) and "sen" in o
isform = lambda o: isinstance(o, dict) and "root" in o and "cell" in o
bare = lambda t: {t["surface"]["full"]} | ({t["surface"]["full"][2:]} if t["pos"] == "verb" and t["surface"]["full"][:2] in ("وَ", "فَ") else set())
last = lambda s: MARKS.get(re.sub("\u0651", "", s)[-1:])
mid = lambda s, n: MARKS.get(re.findall("[ء-ي]\u0651?([\u064E-\u0652])", s)[n])


def walk(o, at=""):
    yield at, o
    for k, v in (o.items() if isinstance(o, dict) else enumerate(o) if isinstance(o, list) else ()): yield from walk(v, f"{at}.{k}" if at else str(k))


def verse_or_missing(st, ch, sen, a=None, b=None):
    c = chapter(st, ch)
    if c is None or sen not in c: return f"no sentence {st} {ch}:{sen}"
    if a is not None and not (isinstance(a, int) and isinstance(b, int) and 0 <= a <= b < len(c[sen])): return f"no tokens {a}–{b} in {st} {ch}:{sen}"
    if st[:1] == "@": return None          # our own words: no verse
    v = verses()
    if st not in v: return f"the verse list does not know {st}"
    if sen in v[st].get(str(ch), "").split(): return f"{st} {ch}:{sen} is a verse"


def line(ar):
    """a line of parts -> [(key, text)], key = (small word before it, cell) for a form"""
    out = []; p = None
    for x in ar if isinstance(ar, list) else [ar]:
        if isform(x): out.append(((p if p in GOV else None, x["cell"]), x["s"])); p = None
        elif "p" in x: p = x["p"]; out.append((None, p))
        else:
            out += [(None, t["surface"]["full"]) for t in chapter(x["st"], x["ch"])[x["sen"]][x["from"]:x["to"] + 1]]
    return out


def right_ones(q):
    """the places of every right option, worked out from the cells or the tokens"""
    k = q["k"]; o = q.get("opts", [])
    if k == "kim": f = line(q["ar"])[-1][0][1]; return [i for i, x in enumerate(o) if PRO[int(x["cell"][1:])] == PRO[int(f[1:])]]          # (v493-EMS) whose form is it: the pronoun
    if k == "bas": w = MARKS[q["ar"][-1]["s"][1]]; return [i for i, x in enumerate(o) if x["mark"] == w]          # … and the vowel its first letter has
    key = lambda x: [a for a, _ in line(x) if a][-1:]
    if k == "g2f": w = (q["want"].get("p"), q["want"]["cell"]); return [i for i, x in enumerate(o) if key(x) == [w]]
    if k == "f2g": w = key(q["ar"]); return [i for i, x in enumerate(o) if w == [(x.get("p"), x["cell"])]]
    if k == "fill": w = line(q["ar"])[q["gap"]][1]; w = {w, w[2:]} if w[:2] in ("وَ", "فَ") and isref(q["ar"][0]) else {w}; return [i for i, x in enumerate(o) if line(x)[-1][1] in w]
    if k == "end": w = last(line(q["ar"])[-1][1]); return [i for i, x in enumerate(o) if x["mark"] == w]
    if k == "door":
        d = lambda x: (mid(x[0]["s"], 1), mid(x[1]["s"], 2)); return [i for i, x in enumerate(o) if d(x) == d(q["ar"])]
    if k == "who":
        r = q["ar"][0]; t = chapter(r["st"], r["ch"])[r["sen"]]; span = range(r["from"], r["to"] + 1)
        noun = [i for i in span if t[i]["pos"] == "noun"]
        if q["by"] == "doer": hit = [i for i in noun if "fail" in t[i]["grammar"]][:1]
        elif q["by"] == "done": hit = [i for i in noun if "maful-bihi" in t[i]["grammar"]]
        elif q["by"] == "told": hit = [i for i in span if t[i]["surface"]["full"].startswith("لِلْ") and t[r["from"]]["lex"] == "qala"]          # «he said to the …»
        else: hit = []
        w = [(r["st"], r["ch"], r["sen"], i) for i in hit]
        return [i for i, x in enumerate(o) if (x["st"], x["ch"], x["sen"], x["from"]) in w and x["from"] == x["to"]]
    raise KeyError(k)


def check(D=None):
    D = take(D or json.loads((ROOT / "content/lessons491.json").read_text(encoding="utf-8"))); bad = []; asked = 0
    if D.get("review") != "pending-scholarly-review": bad.append("review: pending-scholarly-review is missing")
    for at, o in walk(D):
        if not isinstance(o, dict): continue
        if ("tr" in o) != ("en" in o) or any(k in o and not str(o[k]).strip() for k in ("tr", "en")): bad.append(f"{at}: a language is missing")
        if isref(o):
            e = verse_or_missing(o["st"], o["ch"], o["sen"], o.get("from"), o.get("to"))
            if e: bad.append(f"{at}: {e}")
        if isform(o) and (written(o) is None or o.get("s") != written(o)): bad.append(f"{at}: {o.get('s')} is not the {o['cell']} of {o['root']} (bab {o['bab']}): {written(o)}")
        if set(o) == {"p"} and o["p"] not in SMALL: bad.append(f"{at}: «{o['p']}» is no small word of the recitation")
    bad += own_check(D)
    if bad: return D, bad, asked          # what follows reads the references
    seen, patt = set(SMALL), set()        # written words shown · patterns (small word, cell) shown
    for st in D.get("before", []):
        for f in sorted((ROOT / f"content/samples/{st}/chapters").glob("*.json")): seen |= {w for s in chapter(st, int(f.stem)).values() for t in s for w in bare(t)}

    def texts(o, own=()):
        for at, x in walk(o):
            if isinstance(x, dict) and "tr" in x:
                for l in ("tr", "en"):
                    for w in AR.findall(re.sub("[\u0621-\u0652]+ـ|ـ[\u0621-\u0652]+", " ", x[l])):
                        if len(re.sub("[\u064B-\u0652]", "", w)) > 1 and w not in seen and w not in own: yield f"{at}.{l}: «{w}» was not shown before"

    def show(ar):
        for a, s in line(ar):
            seen.add(s)
            if a: patt.add(a)

    def question(q, at):
        own = set(); known = {x["root"] for x in q.get("base", [])}
        for b in q.get("base", []): own.add(b["s"])
        if q["k"] == "door" and q["ar"][0]["s"] in seen: known.add(q["ar"][0]["root"])          # its past was met; the pair is given, only its door is asked
        if q["k"] == "order":
            if len(q["items"]) < 3: bad.append(f"{at}: fewer than three to order")
            p = [ROWS.index(next(a for a, _ in line(x) if a)) for x in q["items"]]
            if p != sorted(set(p)): bad.append(f"{at}: not the order of the rows")
            opts = q["items"]
        else:
            opts = q["opts"]; r = right_ones(q)
            if not 2 <= len(opts) <= 4: bad.append(f"{at}: {len(opts)} options")
            if len(r) != 1: bad.append(f"{at}: {len(r)} right options")
            elif r[0] != q.get("right"): bad.append(f"{at}: `right` says {q.get('right')}, the forms say {r[0]}")
            for l in ("tr", "en"):
                f = [x[l] if "tr" in x else " ".join(s for _, s in line(x)) for x in map(lambda x: x if isinstance(x, dict) else {"_": x}, opts)] if all(isinstance(x, dict) and "tr" in x for x in opts) else [" ".join(s for _, s in line(x)) for x in opts]
                if len(set(f)) != len(f): bad.append(f"{at}: two options read the same")
            if len(r) == 1 and not (isinstance(opts[r[0]], dict) and "tr" in opts[r[0]]):
                w = line(opts[r[0]])[-1][1]
                if any(w in AR.findall(q["hint"][l]) for l in ("tr", "en")): bad.append(f"{at}: the hint writes the answer")
        for i, x in walk([q.get("ar", []), [y for y in opts if not (isinstance(y, dict) and "tr" in y)]]):
            if isform(x):
                own.add(x["s"])
                pats = {a for a in patt if a[1] == x["cell"]}
                if q["k"] in ("f2g", "kim") and isinstance(q["ar"], list) and x in q["ar"] and (x["cell"][0] in "mz" and x["cell"][1:].isdigit()):          # a form said of two persons
                    twin = [a[1] for a in patt if a[1][0] == x["cell"][0] and a[1][1:].isdigit() and a[1] != x["cell"] and cells(x["root"], x["bab"]).get(a[1]) == x["s"]]
                    if twin and not any("p" in y and y["p"] == PRO[int(x["cell"][1:])] for y in q["ar"]) and not (q["k"] == "kim" and not any(y["cell"] in twin for y in opts)): bad.append(f"{at}: {x['s']} is said of two persons and stands without its pronoun")
                if x["s"] not in seen and not (x["root"] in known and pats): bad.append(f"{at}: {x['s']} was not shown before")
            elif isref(x):
                w = {s for _, s in line(x)}; own |= w
                if not w <= seen: bad.append(f"{at}: the sentence {x['st']} {x['ch']}:{x['sen']} was not read before")
        for x in opts:
            if isinstance(x, dict) and "cell" in x and "tr" in x and not any(a[1] == x["cell"] for a in patt): bad.append(f"{at}: the meaning of «{x['cell']}» was not shown before")
        for l in ("tr", "en"):
            if words(q["ask"][l]) > LIMIT: bad.append(f"{at}: {words(q['ask'][l])} words before the learner acts ({l})")
        for f in ("ask", "hint", "tell"):
            if not q.get(f): bad.append(f"{at}: no {f}")
        bad.extend(f"{at}.{e}" for e in texts(q, own))

    ids = set()
    for u in D["units"]:
        for s in u["sittings"]:
            at = f"{u['id']}/{s['id']}"
            if s["id"] in ids: bad.append(f"{at}: id twice")
            ids.add(s["id"])
            for f in ("tale", "rule", "worked", "qs", "terms", "hook", "say", "min", "find"):
                if not s.get(f): bad.append(f"{at}: no {f}")
            for i, q in enumerate(s.get("recall", [])): question(q, f"{at} recall {i + 1}"); asked += 1
            t = s["tale"]; c = chapter(t["st"], t["ch"]); sen = list(c or {})
            if not c or t["from"] not in c or t["to"] not in c: bad.append(f"{at}: the tale's span does not exist"); continue
            for x in sen[sen.index(t["from"]):sen.index(t["to"]) + 1]:
                e = verse_or_missing(t["st"], t["ch"], x)
                if e: bad.append(f"{at}: {e}")
                seen |= {w for k in c[x] for w in bare(k)}
            show(s["rule"]["ar"]); n = {l: words(s["rule"][l]) for l in ("tr", "en")}; top = dict(n)
            for w in s["worked"]:
                for l in n: n[l] += words(w[l]); top[l] = max(top[l], n[l])
                show(w["ar"])
                if "gap" in w or w.get("cover"): n = dict.fromkeys(n, 0)
                if "gap" in w and not 0 <= w["gap"] < len(w["ar"]): bad.append(f"{at}: the gap is outside the line")
            for l in top:
                if top[l] > LIMIT: bad.append(f"{at}: {top[l]} words before the learner acts ({l})")
            bad.extend(f"{at} {k}.{e}" for k in ("rule", "worked") for e in texts(s[k]))
            if len(s["qs"]) < 6: bad.append(f"{at}: fewer than six questions")
            for i, q in enumerate(s["qs"]): question(q, f"{at} question {i + 1}"); asked += 1
            bad.extend(f"{at} {k}.{e}" for k in ("hook", "say") for e in texts(s[k]))
            if s.get("find"):
                r = s["find"]["at"]
                if r["st"][:1] == "@": bad.append(f"{at}: the line to find is no line of the shelf"); continue
                hit = found(s["find"]); toks = [t["surface"]["full"] for t in chapter(r["st"], r["ch"])[r["sen"]]]
                bad.extend(f"{at}: a meaning for {w}, which is not in the line" for w in s["find"].get("gl") or {} if w not in toks)
                for w in line_words(s["find"]):          # the meaning he sees when he touches a wrong word: whole, and never the very word of the question
                    for n, l in ((1, "tr"), (2, "en")):
                        if len(w) < 2: continue
                        if w[n].count("(") != w[n].count(")") or not w[n].strip(): bad.append(f"{at}: «{w[n]}» is no meaning of {w[0]}")
                        if w[n] in re.findall("«([^»]+)»", s["find"]["ask"][l]) and not re.search(ACT[l], s["find"]["ask"][l].split("».")[-1]): bad.append(f"{at}: the question asks for «{w[n]}», and that is {w[0]} too")
                if not hit: bad.append(f"{at}: today's form does not stand in the line")
                own = {w for t in chapter(r["st"], r["ch"])[r["sen"]] for w in bare(t)}
                for l in ("tr", "en"):
                    if any(w in own for w in AR.findall(s["find"]["ask"][l])): bad.append(f"{at}: the question writes the word to be found")
                bad.extend(f"{at} find.{e}" for e in texts(s["find"], own))
    M = D.get("more") or {}; names = [s["id"] for u in D["units"] for s in u["sittings"]]; rows = []
    if not M: bad.append("more: the verbs for further questions are missing"); return D, bad, asked
    for v in M["verbs"]:
        at = f"more {v['root']}"
        if len(v["tr"]) != 9 or len(v["en"]) != 5 or not all(v["en"]) or not all(x for i, x in enumerate(v["tr"]) if i != 4): bad.append(f"{at}: a meaning is missing")
        elif len(set(filter(None, v["tr"]))) != len([x for x in v["tr"] if x]): bad.append(f"{at}: two meanings read the same")
        if any(f is None for i, f in enumerate(verb(v)["f"]) if KEYS[i] != "masdar" and (KEYS[i] != "maful" or v["tr"][4])): bad.append(f"{at}: the engine does not build it")
    if len({v["root"] for v in M["verbs"]}) != len(M["verbs"]): bad.append("more: a root twice")
    known = {v["root"] for v in M["verbs"]}; lost = {x["root"] for _, x in walk(D["units"]) if isform(x)} - known
    if lost: bad.append(f"more: roots of the sittings without meanings: {sorted(lost)}")
    if set(M["rows"]) != set(names) or set(M["focus"]) != set(names): bad.append("more: a sitting without its rows")
    else:
        for s in (s for u in D["units"] for s in u["sittings"]):
            rows += M["rows"][s["id"]]; own = roots(s); at = f"more {s['id']}"
            if not M["focus"][s["id"]] or not set(M["focus"][s["id"]]) <= set(rows): bad.append(f"{at}: a proof on a form that was not shown")
            for k in M["focus"][s["id"]]:
                n = [v for v in M["verbs"] if v["root"] not in own and (k != "maful" or v["tr"][4]) and (s["id"] != "b1" or v["bab"] < 4)]
                if len(n) < 10: bad.append(f"{at}: only {len(n)} other verbs for «{k}»")
    if set(KEYS) - set(M["why"]) or set(KEYS) - set(M["hint"]): bad.append("more: a form without its line")
    forms = {f for v in M["verbs"] for f in verb(v)["f"] if f} - {"نَاصِرٌ", "مَنْصُورٌ", "فَتَحَ", "ضَرَبَ", "نَصَرَ"}
    for k in ("why", "hint"):
        for a, x in M[k].items():
            for l in ("tr", "en"):
                if not x.get(l): bad.append(f"more {k} {a}: a language is missing")
                elif any(w in forms for w in AR.findall(x[l])): bad.append(f"more {k} {a}: it writes an answer")
                elif words(x[l]) > 20: bad.append(f"more {k} {a}: long")
    return D, bad, asked


ACT = {"tr": "işe|fiile", "en": "act |verb|they do|it does"}          # «touch what he does»: then the pronoun beside it is no answer


def own_check(D):
    """(v493-EMS) the small tales of our own: every verb the engine's, every word with its meaning in both languages, 60 to 90 words a tale over its parts at most five sentences more than one page"""
    bad = []
    for id, T in (D.get("tales") or {}).items():
        for l in ("tr", "en", "ar"):
            if not T.get(l): bad.append(f"@{id}: no title ({l})")
        for n, part in enumerate(T["parts"], 1):
            for s in part:
                at = f"@{id} {n}:{s['id']}"
                if not s.get("tr") or not s.get("en"): bad.append(f"{at}: no translation")
                for w in s["w"]:
                    if not w.get("tr") or not w.get("en"): bad.append(f"{at}: {w['s']} without a meaning")
                    if w.get("v"):
                        r, b, c = w["v"]; f = all_cells(r, b).get(c)
                        if f is None or w.get("pre", "") + f + w.get("suf", "") != w["s"]: bad.append(f"{at}: {w['s']} is not the {c} of {r}: {f}")
                    elif re.sub("^وَ", "", w["s"]) not in ("نَحْنُ", "تَحْتَ") and re.match("(?:وَ|فَ)?(?:[يتن]َ[\u0621-\u064A]ْ)", w["s"]): bad.append(f"{at}: {w['s']} looks like a verb and names no cell")
                for a, b in zip(s["w"], s["w"][1:]):          # إِذَنْ at the head of an answer, straight before a verb of what is to come, makes it manṣūb: «إِذَنْ نَفْتَحَ». No sitting teaches that, so no tale says it
                    if re.sub("^[وف]َ", "", a["s"]) in ("إِذَنْ", "إِذًا") and not a.get("p") and (b.get("v") or ["", 0, ""])[2][:1] == "z": bad.append(f"{at}: «{a['s']} {b['s']}»: the verb would be manṣūb")
    return bad


@lru_cache(None)
def all_cells(root, bab):
    """the engine's cells; for a weak verb it does not build, the forms the shelf's own dictionaries give (they are read by the same rule)"""
    c = cells(root, bab)
    if c: return c
    for f in sorted(glob.glob(str(ROOT / "content/samples/*/morphology.json"))):
        for v in json.loads(Path(f).read_text(encoding="utf-8"))["verbs"].values():
            if " ".join(v.get("root", "").split()) == root and len(v.get("mazi") or []) == 14 and not re.match("أَ[^\u064E]ْ", v["mazi"][0]): return dict({f"m{i}": v["mazi"][i] for i in PERS}, **{f"z{i}": v["mudari"][i] for i in PERS if len(v.get("mudari") or []) == 14})
    return {}


@lru_cache(None)
def tables(st): return json.loads((ROOT / f"content/samples/{st}/morphology.json").read_text(encoding="utf-8"))["verbs"]


def keys_of(st, toks, i):
    """which of the forms a sitting teaches a word of the shelf is, by the story's own verb tables: a set of KEYS (m0 is mazi too, z0 is mudari too)"""
    t = toks[i]; T = tables(st); w = t["surface"]["full"]; ws = {w} | ({w[2:]} if w[:2] in ("وَ", "فَ") else set())
    seg = [x.get("lex") for x in t.get("segments", []) if x.get("pos") == "verb"]; v = T.get(t["lex"]) or next((T[x] for x in seg if x in T), None); o = set()
    prev = re.sub("^[وف]َ", "", toks[i - 1]["surface"]["full"]) if i else ""
    if v:
        for c, k in (("mazi", "m"), ("mudari", "z")):
            for n, f in enumerate(v.get(c) or []):
                if f in ws and n != 10: o.add(k + str(n))
                if f in ws and n == 10: o.add(k + "7")
        if prev in ("مَا", "لَا") and "z0" in o: o.add({"مَا": "ma", "لَا": "la"}[prev])
        J = {"لَمْ": "lam", "لَمَّا": "lamma", "لَا": "laya"}
        if v.get("majzum") in ws and prev in J: o.add(J[prev])
        if v.get("mansub") in ws and prev == "لَنْ": o.add("lan")
        if v.get("majzum2") in ws and prev == "لَا": o.add("nahy")
        if v.get("majzum") and "لِ" + v["majzum"] in ws: o.add("liya")
        plain = lambda f: re.sub("^ا[\u064E-\u0650]", "ا", f)
        if v.get("amr") and plain(v["amr"][0]) in {plain(x) for x in ws} and "أمر" in re.sub("[\u064B-\u0652]", "", json.dumps(t.get("irab", ""), ensure_ascii=False)): o.add("emr")
    for x in MORE_VERBS:
        c = cells(*x)
        for k in ("fail", "maful"):
            if c.get(k) and c[k] + END["un"] in ws: o.add(k)
    if "m0" in o: o.add("mazi")
    if "z0" in o: o.add("mudari")
    return o


MORE_VERBS = [("ك ت ب", 1), ("ن ص ر", 1), ("ف ت ح", 3), ("ج ل س", 2), ("ق ط ع", 3), ("ح م ل", 2)]


def found(f):
    """the places in the line, from its first word, where a form of `want` stands"""
    r = f["at"]; t = chapter(r["st"], r["ch"])[r["sen"]]; return [i - r["from"] for i in range(r["from"], r["to"] + 1) if keys_of(r["st"], t, i) & set(f["want"])]


def taps(f):
    """… and the small word in front of it («لَمْ يَخْرُجْ»): it is a part of the form, a tap on it is right too"""
    r = f["at"]; t = chapter(r["st"], r["ch"])[r["sen"]]; hit = found(f)
    return sorted(set(hit) | {i - 1 for i in hit if i and re.sub("^[وف]َ", "", t[r["from"] + i - 1]["surface"]["full"]) in GOV and keys_of(r["st"], t, r["from"] + i) & set(f["want"]) & {"lam", "lamma", "ma", "la", "lan", "laya", "nahy"}})


def roots(s):
    """the roots that stand in a sitting's rule, worked lines and questions: a later proof uses none of them"""
    return {x["root"] for _, x in walk([s["rule"], s["worked"], s["qs"], s.get("recall", [])]) if isform(x)}


def verb(v):
    """a verb of `more`, its ten forms and their meanings in the order of KEYS (null: the engine or the dictionary gives none, or it is not asked)"""
    t = v["tr"]; b, s, p, pp, ing = v["en"]; c = cells(v["root"], v["bab"]); m = written({"root": v["root"], "bab": v["bab"], "cell": "masdar", "end": "an"})
    if m and re.search("\u0629", m): m = None          # a masdar in ة ends another way
    un = lambda k: c[k] + END["un"] if c.get(k) else None
    neg = lambda w, k: f"{w} {c[k]}" if c.get(k) else None
    if c.get("amr") is None: raise ValueError(f"no command of {v['root']}")
    P = persons(v)
    return {"r": v["root"], "b": v["bab"], "f": [c.get("mazi"), c.get("mudari"), m, un("fail"), un("maful") if t[4] else None, neg("لَمْ", "majzum"), neg("لَمَّا", "majzum"), neg("مَا", "mudari"), neg("لَا", "mudari"), neg("لَنْ", "mansub"),
                  c.get("liya"), neg("لَا", "majzum"), c.get("amr"), neg("لَا", "majzum2")] + [c.get(k) for k in KEYS[14:]],
            "tr": [t[0], t[1], t[2], t[3], t[4] or None, t[5], "henüz " + t[5], t[6], f"{t[7]}, {t[8]}", "kesinlikle " + t[8]] + P["tr"],
            "en": [f"he {p}", f"he {s}", ing, f"one who {s}", (f"what is {pp}" if v.get("thing") else f"one who is {pp}") if t[4] else None, f"he did not {b}", f"he has not {pp} yet", f"he does not {b} now" if v.get("state") else f"he is not {ing}", f"he does not {b}, he will not {b}", f"he will never {b}"] + P["en"]}


WHO = {"tr": {0: "o (erkek)", 1: "o ikisi (erkek)", 2: "onlar (erkekler)", 3: "o (kadın)", 4: "o ikisi (kadın)", 5: "onlar (kadınlar)", 6: "sen (erkek)", 7: "ikiniz", 8: "siz (erkekler)", 9: "sen (kadın)", 11: "siz (kadınlar)", 12: "ben", 13: "biz"},
       "en": {0: "he", 1: "the two of them (men)", 2: "they (men)", 3: "she", 4: "the two of them (women)", 5: "they (women)", 6: "you (a man)", 7: "the two of you", 8: "you all (men)", 9: "you (a woman)", 11: "you all (women)", 12: "I", 13: "we"}}


def persons(v):
    """(v493-EMS) the meanings of the four commands and of the persons, put on by rule from the verb's own nine and five words: «etti» → «ettiler, ettin, ettiniz, ettim, ettik»"""
    t = v["tr"]; b, s, p, pp, ing = v["en"]; hi = lambda w: {"a": "ı", "ı": "ı", "e": "i", "i": "i", "o": "u", "u": "u", "ö": "ü", "ü": "ü"}[re.findall("[aıeioöuü]", w)[-1]]; lar = lambda w: "lar" if hi(w) in "ıu" else "ler"
    past, now = t[0], t[1]; i, j = hi(past), hi(now); stem = re.sub("m[ae]k$", "", re.sub(r" \(.*", "", t[2])); no = re.sub("z$", "", t[7]); sin = lambda w: w + "s" + hi(w) + "n"
    m = {2: past + lar(past), 5: past + lar(past), 6: past + "n", 7: past + "n" + i + "z", 8: past + "n" + i + "z", 9: past + "n", 11: past + "n" + i + "z", 12: past + "m", 13: past + "k"}
    z = {2: now + lar(now), 5: now + lar(now), 6: now + "s" + j + "n", 7: now + "s" + j + "n" + j + "z", 8: now + "s" + j + "n" + j + "z", 9: now + "s" + j + "n", 11: now + "s" + j + "n" + j + "z", 12: now + j + "m", 13: now + j + "z"}
    W = WHO["tr"]; E = WHO["en"]
    return {"tr": [sin(stem), sin(no), stem, no] + [f"{W[k]} {m.get(k, past)}" for k in PERS] + [f"{W[k]} {z.get(k, now)}" for k in PERS],
            "en": [f"let him {b}", f"let him not {b}", f"{b}!", f"do not {b}!"] + [f"{E[k]} {p}" for k in PERS] + [f"{E[k]} {s if k in (0, 3) else b}" for k in PERS]}


def index(D):
    """(v491-DRS) what the road and Today's card say of a sitting before its text is there: ids, names, minutes, the line that leads to it (the one the sitting before it ended with)"""
    take(D); out = []; lead = None; seen = hoca492.cevap()["lessons"]          # (v494-HCV-M) the sittings the hoca has read
    for u in D["units"]:
        ss = []
        for s in u["sittings"]:
            ss.append(dict({k: s[k] for k in ("id", "tr", "en", "min")}, st=s["tale"]["st"], ch=s["tale"]["ch"], **({"day": s["day"]} if s.get("day") else {}), **({"t": {k: own_tales()[s["tale"]["st"][1:]][k] for k in ("tr", "en")}} if s["tale"]["st"][:1] == "@" else {}), **({"lead": lead} if lead else {}), **({"read": 1} if s["id"] in seen else {}))); lead = {k: s["hook"][k] for k in ("tr", "en")}
        out.append({"id": u["id"], "tr": u["tr"], "en": u["en"], "sittings": ss})
    return out


GL = {}


def meaning(st, lex):
    if st not in GL: GL[st] = json.loads((ROOT / f"content/samples/{st}/glossary.json").read_text(encoding="utf-8"))["entries"]
    return GL[st].get(lex) or {}


def token(st, ch, sen, i):
    """(v492-FIL) a verb says what it means where it stands: «yardım etti» under نَصَرَ, never «yardım etmek»; where the engine is silent, the dictionary's form"""
    x = whole(st, ch)[sen]; t = x["tokens"][i]
    if "own" in t: return [t["surface"]["full"] + t.get("punctAfter", ""), t["own"]["tr"], t["own"]["en"]]
    verb = next((k for k in t.get("segments", []) if k.get("pos") == "verb"), t)["lex"]
    m = mana492.of(t, x, i, meaning(st, verb)) or {}
    parts = [meaning(st, x["lex"]) for x in t.get("segments", []) if x.get("lex")] or [meaning(st, t["lex"])]
    now = meaning(st, verb)
    # one meaning of a noun or a verb, all of a small word's («hayır; değil»), without the grammar in brackets: the full entry is the word card's
    short = lambda p, l: re.sub(r"\s*\([^)]*\)", "", (lambda s: re.split(r";(?![^()]*\))", s)[0] if p.get("pos") in ("noun", "verb", "adj") else s)((p.get("gloss") or {}).get(l, ""))).strip(" ,;")
    return [t["surface"]["full"] + t.get("punctAfter", "")] + [" + ".join(x for x in ((p is now and m.get(l)) or short(p, l) for p in parts) if x) for l in ("tr", "en")]


def span(r): return [token(r["st"], r["ch"], r["sen"], i) for i in range(r["from"], r["to"] + 1)]


def line_words(f):
    """the words of a line to be found, each with what it means: `gl` says what it means in this line, else the dictionary"""
    o = span(f["at"]); G = f.get("gl") or {}
    for w in o:
        g = G.get(AR.match(w[0]).group())
        if g: w[1:] = [g["tr"], g["en"]]
    return o


def cue(D, t, r):
    """what stands beside an empty place of a table: the meaning, for without it nobody can know which of the forms to say"""
    r = r if isinstance(r, list) else [r]; p = r[0].get("p") if len(r) > 1 else None; m = verb(next(v for v in D["more"]["verbs"] if (v["root"], v["bab"]) == (t["root"], t["bab"])))
    i = next(i for i, (q, c) in enumerate(ROWS) if c == r[-1]["cell"] and q == p); return [m["tr"][i], m["en"][i]]


def resolved(D):
    """(v491-DRS) the sittings as the page draws them: every form and every reference written out, so a sitting needs no story's body. A word of a tale is
    [as written, meaning tr, meaning en]; in the rule and the worked lines the letters that carry the pattern stand between [ and ]."""
    take(D)

    def shown(f, how):
        s = f["s"]
        if how == "last": return re.sub("([\u0621-\u064A][\u064B-\u0652]+)$", r"[\1]", s)
        if how == "mid": n = {"mazi": 1, "mudari": 2}[f["cell"]]; m = list(re.finditer("[\u0621-\u064A][\u064B-\u0652]*", s))[n]; return s[:m.start()] + "[" + m.group() + "]" + s[m.end():]
        if how == "end": return ("[لِ]" + s[2:] if f["cell"] == "liya" else s)[:-2] + "[" + s[-2:] + "]"          # «let him, let him not»: the end is what he looks at, and the لِـ
        if f["cell"] not in ("mudari", "fail", "maful", "liya", "amr", "majzum2") and not new(f["cell"]): return s
        roots = list(f["root"].split()); out = ""                                        # the letters that are not of the three
        front = {"liya": 2, "amr": 1, "majzum2": 1}.get(f["cell"], 1 if f["cell"][0] == "z" else 0)          # (v493-EMS) what stands in front is never one of the three, not even the ن of نَنْصُرُ
        for m in re.finditer("[\u0621-\u064A][\u064B-\u0652]*", s):
            if front: front -= 1; out += "[" + m.group() + "]"; continue
            if roots and m.group()[0] == roots[0]: roots.pop(0); out += m.group()
            else: out += "[" + m.group() + "]"
        return out.replace("][", "")

    def parts(ar, how=None):
        out = []
        for x in ar:
            if isref(x): out += span(x)
            else: out.append([x["p"] if "p" in x and "cell" not in x else shown(x, how) if how else x["s"]])
        return out

    text = lambda o: {k: o[k] for k in ("tr", "en")}
    full_line = lambda r: whole(r["st"], r["ch"])[r["sen"]]["translation"]

    def question(q):
        o = {k: q[k] for k in ("k", "gap", "right") if k in q}; o.update({k: text(q[k]) for k in ("ask", "hint", "tell")})
        if q.get("ar"): o["ar"] = parts(q["ar"])
        if q["k"] == "fill" and isref(q["ar"][0]) and not o["ar"][q["gap"]][0].startswith(("وَا", "فَا")) and o["ar"][q["gap"]][0][:2] in ("وَ", "فَ") and not any(line(x)[-1][1] == re.sub("[^\u0621-\u0652]+$", "", o["ar"][q["gap"]][0]) for x in q["opts"]):          # (v493-EMS) «فَدَفَعُوا»: the letter in front stays on the page, the gap is the verb alone
            w = o["ar"][q["gap"]]; o["ar"][q["gap"]:q["gap"] + 1] = [[w[0][:2] + "ـ"], [w[0][2:]] + w[1:]]; o["gap"] += 1
        one = lambda x: " ".join(p[0] for p in parts(x if isinstance(x, list) else [x]))
        if q["k"] == "order": o["items"] = [one(x) for x in q["items"]]
        elif q["k"] == "kim": o["opts"] = [{"ar": PRO[int(x["cell"][1:])], "tr": WHO["tr"][int(x["cell"][1:])], "en": WHO["en"][int(x["cell"][1:])]} for x in q["opts"]]
        elif q["k"] == "who": o["opts"] = [dict(text(x), ar=re.sub(r"[^\u0621-\u0670]+$", "", span(x)[0][0])) for x in q["opts"]]
        else: o["opts"] = [text(x) if isinstance(x, dict) and "tr" in x else one(x) for x in q["opts"]]
        return o

    late = [s["id"] for u in D["units"] for s in u["sittings"]]; late = set(late[late.index(next(i for i in late if "lan" in D["more"]["rows"][i])):])          # from here on لَنْ is known

    def marked(q, sid):
        """(v492-ILK) `row` and `v`, the form that is asked and its root; `w`, for every option the line about that very form: [line, root], or [line] alone"""
        k = q["k"]; o = {}; key = lambda x: next((ROWKEY[a] for a, _ in reversed(line(x)) if a), None); root = lambda x: next((y["root"] for _, y in walk(x) if isform(y)), None)
        if k == "order": ks = [key(x) for x in q["items"]]; return {"row": None, **({"keys": ks} if any(map(new, ks)) else {})}
        mark = {"0": "e0", "u": "eu2" if sid in late else "eu", "a": "ea2" if sid in late else "ea"}; r = q["right"]; w = []
        if k in ("g2f", "f2g", "fill"):
            x = q["ar"] if k == "f2g" else q["opts"][r]; prev = line(q["ar"])[q["gap"] - 1][1] if k == "fill" and q["gap"] else None
            o["v"] = root(x); o["row"] = ROWKEY[(prev, x["cell"])] if prev in GOV else key(x)
        if k in ("kim", "bas"): o["v"] = root(q["ar"]); o["row"] = key(q["ar"])
        if k == "end": o["v"] = root(q["ar"]); o["row"] = key(q["ar"])
        if k == "door": o["v"] = root(q["ar"]); o["row"] = "mudari"
        for i, x in enumerate(q["opts"]):
            if i == r: w.append(None)
            elif k == "end": w.append(["p" + x["mark"] if o["row"][0] == "m" and new(o["row"]) else "cu" if new(o["row"]) and x["mark"] == "u" else mark[x["mark"]]])
            elif k == "bas": w.append(["b" + x["mark"]])
            elif k == "kim": w.append([x["cell"], o["v"]])
            elif k == "door": w.append([f"d{x[0]['bab']}"])
            elif k == "f2g": w.append([ROWKEY[(x.get("p"), x["cell"])], o["v"]])
            elif k == "fill" and new(o["row"]): w.append([ROWKEY.get((prev if prev in GOV else None, x[-1]["cell"] if isinstance(x, list) else x["cell"])) or key(x), root(x)])
            elif k == "fill" and prev in GOV: w.append([mark[last(line(x)[-1][1])]])
            elif k == "who":
                a = q["ar"][0]; t = chapter(a["st"], a["ch"])[a["sen"]]; i2 = x["from"] if (x["st"], x["ch"], x["sen"]) == (a["st"], a["ch"], a["sen"]) and a["from"] <= x["from"] <= a["to"] else None
                w.append(["out"] if i2 is None else ["says" if q["by"] == "told" else "doer"] if "fail" in t[i2]["grammar"] else ["out"])
            else: w.append(["verb" if root(x) != o["v"] and k == "fill" else key(x), root(x)])
        return dict(o, w=w)

    units = []; seen = hoca492.cevap()["lessons"]
    for u in D["units"]:
        ss = []
        for s in u["sittings"]:
            t = s["tale"]; c = chapter(t["st"], t["ch"]); ids = list(c); full = whole(t["st"], t["ch"])
            how = "mid" if u["id"] == "bina" else "last" if s["id"] in ("e3", "e4") else "end" if s["id"] == "e6" else "added"
            o = {k: s[k] for k in ("id", "tr", "en", "min")}; o.update({"read": 1} if s["id"] in seen else {})
            o["tale"] = dict(st=t["st"], ch=t["ch"], sens=[dict(text(full[i]["translation"]), id=i, w=[token(t["st"], t["ch"], i, k) for k in range(len(c[i]))]) for i in ids[ids.index(t["from"]):ids.index(t["to"]) + 1]])
            o["rule"] = dict(text(s["rule"]), ar=parts(s["rule"]["ar"], how)); o["worked"] = [dict(text(w), ar=parts(w["ar"], how), **{k: w[k] for k in ("cover", "gap") if k in w}) for w in s["worked"]]
            if s.get("table"): o["table"] = dict(text(s["table"]), base=cells(s["table"]["root"], s["table"]["bab"])["mazi"], rows=[" ".join(p[0] for p in parts(r if isinstance(r, list) else [r])) for r in s["table"]["rows"]], say=[cue(D, s["table"], r) for r in s["table"]["rows"]])
            f = s["find"]; r = f["at"]; o["find"] = dict(ask=text(f["ask"]), tell=text(f["tell"]), st=r["st"], ch=r["ch"], id=r["sen"], w=line_words(f), ok=taps(f), tr=full_line(r)["tr"], en=full_line(r)["en"])
            for i in o["find"]["ok"]: o["find"]["w"][i] = o["find"]["w"][i][:1]   # the word to be found carries no gloss: the shelf's belongs to its sentence («سَمِعُوا: dinlemediler»); `tell` says what it means
            if s.get("day"): o["day"] = s["day"]
            if t["st"][:1] == "@": o["tale"]["t"] = {k: own_tales()[t["st"][1:]][k] for k in ("tr", "en")}
            for k in ("recall", "qs"): o[k] = [dict(question(q), **marked(q, s["id"])) for q in s.get(k, [])]
            o["roots"] = sorted(roots(s))
            o["terms"] = s["terms"]; o["hook"] = text(s["hook"]); o["say"] = text(s["say"]); ss.append(o)
        units.append(dict(text(u), id=u["id"], sittings=ss))
    M = D["more"]; return {"v": D["v"], "review": D["review"], "units": units, "more": {"verbs": [verb(v) for v in M["verbs"]], **{k: M[k] for k in ("rows", "focus", "why", "hint")}, "who": {str(i): [PRO[i], WHO["tr"][i], WHO["en"][i]] for i in PERS}}, "next": rich(D)}


def rich(D):
    """(v493-EMS) the stories that show what the lessons taught: free stories of levels 1 and 2, those with the most verbs in a learnt form first -> [id, level, how many]. A verse is not counted."""
    learnt = {k for r in D["more"]["rows"].values() for k in r}; v = verses(); out = []
    for p in sorted((ROOT / "content/samples").glob("*/manifest.json")):
        m = json.loads(p.read_text(encoding="utf-8")); st = p.parent.name
        if m.get("level") not in (1, 2) or m.get("access") != "free": continue
        n = 0
        for c in m["chapters"]:
            skip = (v.get(m["id"]) or v.get(st, {})).get(str(c["n"]), "").split()
            for sid, toks in (chapter(st, c["n"]) or {}).items():
                if sid not in skip: n += sum(1 for i, t in enumerate(toks) if (t["pos"] == "verb" or any(x.get("pos") == "verb" for x in t.get("segments", []))) and keys_of(st, toks, i) & learnt)
        if n: out.append([m["id"], m["level"], n])
    return sorted(out, key=lambda x: (x[1], -x[2], x[0]))


PAIR = re.compile("((?:[\u0621-\u0652\u0670]+ )*)([\u0621-\u0652\u0670]+) ([^\u0621-\u0652\u0670.;:!?()«»]+)"); FINITE = {"tr": re.compile("(?:[dt][ıiuü](?:lar|ler)?|[ıiuüae]r(?:lar|ler)?|m[ae]z(?:lar|ler)?|yor|c[ae]k)$"), "en": re.compile("^(?:he|she|it|they) ")}


def agree(D):
    """(v492-FIL, ders-f1) the lesson's own words against its small glosses -> (words compared, faults): a verb the rule or a line explains («نَصَرَ yardım etti»)
    may not stand in the same sitting, in the tale or under a question, with another meaning; and no finished verb of a tale or a «who» question shows an infinitive"""
    n, bad = 0, []
    for u in resolved(D)["units"]:
        for s in u["sittings"]:
            pairs = {}
            for path, o in walk(s):
                if isinstance(o, dict) and isinstance(o.get("tr"), str):
                    for l in ("tr", "en"):
                        for run, a, w in PAIR.findall(o.get(l) or ""):
                            a = (run.split() or [""])[-1] + " " + a
                            for x in w.split(","):          # «açmaz, açmayacak»: either will do
                                x = x.strip()
                                if FINITE[l].search(x) and len(x.split()) <= 4: pairs.setdefault((a, l), set()).add(re.sub("^(?:he|she|it) ", "", x.replace(" never ", " not ")))
            rows = [y["w"] for y in s["tale"]["sens"]] + [q["ar"] for k in ("recall", "qs") for q in s[k] if q["k"] == "who" and q.get("ar")]
            for x, y in ((x, row[i - 1][0] if i else "") for row in rows for i, x in enumerate(row)):
                a = re.sub("[^\u0621-\u0652\u0670]+$", "", x[0]); y = re.sub("^[وف]\u064E", "", y); y = y if y in GOV else ""
                if re.search("[\u064B-\u064D]$", a) or a in GOV or a[2:] in GOV: continue          # nouns and the small words themselves
                for i, l in ((1, "tr"), (2, "en")):
                    want = pairs.get((y + " " + a, l)) or pairs.get((y + " " + re.sub("^[وف]\u064E", "", a), l))
                    if not want: continue
                    n += 1; have = {z.strip() for p in x[i].split(" + ") for z in p.split(",")}
                    if not want & have: bad.append(f"{s['id']}: {a} is «{'/'.join(sorted(want))}» in the lesson and «{x[i]}» under the word")
    return n, bad


if __name__ == "__main__":
    if "--check" not in sys.argv: print(__doc__); sys.exit(0)
    D, bad, asked = check(); told, odd = agree(D); bad += odd; n = sum(len(u["sittings"]) for u in D["units"])
    print(f"lessons491: {n} sittings, {asked} questions, {told} glosses held to the lesson's own words · {'; '.join(bad) if bad else 'ok'}"); sys.exit(1 if bad else 0)
