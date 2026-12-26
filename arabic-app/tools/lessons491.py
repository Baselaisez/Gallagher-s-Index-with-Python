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
KEYS = ("mazi", "mudari", "masdar", "fail", "maful", "lam", "lamma", "ma", "la", "lan"); ROWKEY = dict(zip(ROWS, KEYS))
GOV = {p: c for p, c in ROWS if p}; SMALL = {"فَهُوَ", "وَذَاكَ"} | set(GOV)
END = {"un": "\u064C", "an": "\u064B" + "ا"}; MARKS = {"\u064E": "a", "\u064F": "u", "\u0650": "i", "\u0652": "0"}
AR = re.compile("[\u0621-\u0652\u0670]+"); LIMIT = 45


@lru_cache(None)
def cells(root, bab):
    p = Conjugator().conjugate(root, "I", bab); p = dict(p)
    return {c: (p[c][0] if isinstance(p[c], (list, tuple)) else p[c]) for c in ("mazi", "mudari", "majzum", "mansub", "fail", "maful") if p.get(c)} if p.get("ok") else {}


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
    p = ROOT / f"content/samples/{st}/chapters/{ch}.json"
    return {s["id"]: s["tokens"] for s in json.loads(p.read_text(encoding="utf-8"))["sentences"]} if p.exists() else None


@lru_cache(None)
@lru_cache(None)
def whole(st, ch): return {s["id"]: s for s in json.loads((ROOT / f"content/samples/{st}/chapters/{ch}.json").read_text(encoding="utf-8"))["sentences"]}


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
    key = lambda x: [a for a, _ in line(x) if a][-1:]
    if k == "g2f": w = (q["want"].get("p"), q["want"]["cell"]); return [i for i, x in enumerate(o) if key(x) == [w]]
    if k == "f2g": w = key(q["ar"]); return [i for i, x in enumerate(o) if w == [(x.get("p"), x["cell"])]]
    if k == "fill": w = line(q["ar"])[q["gap"]][1]; return [i for i, x in enumerate(o) if line(x)[-1][1] == w]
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
    D = D or json.loads((ROOT / "content/lessons491.json").read_text(encoding="utf-8")); bad = []; asked = 0
    if D.get("review") != "pending-scholarly-review": bad.append("review: pending-scholarly-review is missing")
    for at, o in walk(D):
        if not isinstance(o, dict): continue
        if ("tr" in o) != ("en" in o) or any(k in o and not str(o[k]).strip() for k in ("tr", "en")): bad.append(f"{at}: a language is missing")
        if isref(o):
            e = verse_or_missing(o["st"], o["ch"], o["sen"], o.get("from"), o.get("to"))
            if e: bad.append(f"{at}: {e}")
        if isform(o) and (written(o) is None or o.get("s") != written(o)): bad.append(f"{at}: {o.get('s')} is not the {o['cell']} of {o['root']} (bab {o['bab']}): {written(o)}")
        if set(o) == {"p"} and o["p"] not in SMALL: bad.append(f"{at}: «{o['p']}» is no small word of the recitation")
    if bad: return D, bad, asked          # what follows reads the references
    seen, patt = set(SMALL), set()        # written words shown · patterns (small word, cell) shown
    for st in D.get("before", []):
        for f in sorted((ROOT / f"content/samples/{st}/chapters").glob("*.json")): seen |= {w for s in chapter(st, int(f.stem)).values() for t in s for w in bare(t)}

    def texts(o, own=()):
        for at, x in walk(o):
            if isinstance(x, dict) and "tr" in x:
                for l in ("tr", "en"):
                    for w in AR.findall(re.sub("[\u0621-\u0652]+ـ", " ", x[l])):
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
            for f in ("tale", "rule", "worked", "qs", "terms", "hook", "say", "min"):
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


def roots(s):
    """the roots that stand in a sitting's rule, worked lines and questions: a later proof uses none of them"""
    return {x["root"] for _, x in walk([s["rule"], s["worked"], s["qs"], s.get("recall", [])]) if isform(x)}


def verb(v):
    """a verb of `more`, its ten forms and their meanings in the order of KEYS (null: the engine or the dictionary gives none, or it is not asked)"""
    t = v["tr"]; b, s, p, pp, ing = v["en"]; c = cells(v["root"], v["bab"]); m = written({"root": v["root"], "bab": v["bab"], "cell": "masdar", "end": "an"})
    if m and re.search("\u0629", m): m = None          # a masdar in ة ends another way
    un = lambda k: c[k] + END["un"] if c.get(k) else None
    neg = lambda w, k: f"{w} {c[k]}" if c.get(k) else None
    return {"r": v["root"], "b": v["bab"], "f": [c.get("mazi"), c.get("mudari"), m, un("fail"), un("maful") if t[4] else None, neg("لَمْ", "majzum"), neg("لَمَّا", "majzum"), neg("مَا", "mudari"), neg("لَا", "mudari"), neg("لَنْ", "mansub")],
            "tr": [t[0], t[1], t[2], t[3], t[4] or None, t[5], "henüz " + t[5], t[6], f"{t[7]}, {t[8]}", "kesinlikle " + t[8]],
            "en": [f"he {p}", f"he {s}", ing, f"one who {s}", (f"what is {pp}" if v.get("thing") else f"one who is {pp}") if t[4] else None, f"he did not {b}", f"he has not {pp} yet", f"he does not {b} now" if v.get("state") else f"he is not {ing}", f"he does not {b}, he will not {b}", f"he will never {b}"]}


def index(D):
    """(v491-DRS) what the road and Today's card say of a sitting before its text is there: ids, names, minutes, the line that leads to it (the one the sitting before it ended with)"""
    out = []; lead = None; seen = hoca492.cevap()["lessons"]          # (v494-HCV-M) the sittings the hoca has read
    for u in D["units"]:
        ss = []
        for s in u["sittings"]:
            ss.append(dict({k: s[k] for k in ("id", "tr", "en", "min")}, st=s["tale"]["st"], ch=s["tale"]["ch"], **({"lead": lead} if lead else {}), **({"read": 1} if s["id"] in seen else {}))); lead = {k: s["hook"][k] for k in ("tr", "en")}
        out.append({"id": u["id"], "tr": u["tr"], "en": u["en"], "sittings": ss})
    return out


def resolved(D):
    """(v491-DRS) the sittings as the page draws them: every form and every reference written out, so a sitting needs no story's body. A word of a tale is
    [as written, meaning tr, meaning en]; in the rule and the worked lines the letters that carry the pattern stand between [ and ]."""
    gl = {}

    def meaning(st, lex):
        if st not in gl: gl[st] = json.loads((ROOT / f"content/samples/{st}/glossary.json").read_text(encoding="utf-8"))["entries"]
        return gl[st].get(lex) or {}

    def token(st, ch, sen, i):
        """(v492-FIL) a verb says what it means where it stands: «yardım etti» under نَصَرَ, never «yardım etmek»; where the engine is silent, the dictionary's form"""
        x = whole(st, ch)[sen]; t = x["tokens"][i]
        verb = next((k for k in t.get("segments", []) if k.get("pos") == "verb"), t)["lex"]
        m = mana492.of(t, x, i, meaning(st, verb)) or {}
        parts = [meaning(st, x["lex"]) for x in t.get("segments", []) if x.get("lex")] or [meaning(st, t["lex"])]
        now = meaning(st, verb)
        # one meaning of a noun or a verb, all of a small word's («hayır; değil»), without the grammar in brackets: the full entry is the word card's
        short = lambda p, l: re.sub(r"\s*\([^)]*\)", "", (lambda s: s.split(";")[0] if p.get("pos") in ("noun", "verb", "adj") else s)((p.get("gloss") or {}).get(l, ""))).strip(" ,;")
        return [t["surface"]["full"] + t.get("punctAfter", "")] + [" + ".join(x for x in ((p is now and m.get(l)) or short(p, l) for p in parts) if x) for l in ("tr", "en")]

    def span(r): return [token(r["st"], r["ch"], r["sen"], i) for i in range(r["from"], r["to"] + 1)]

    def shown(f, how):
        s = f["s"]
        if how == "last": return re.sub("([\u0621-\u064A][\u064B-\u0652]+)$", r"[\1]", s)
        if how == "mid": n = {"mazi": 1, "mudari": 2}[f["cell"]]; m = list(re.finditer("[\u0621-\u064A][\u064B-\u0652]*", s))[n]; return s[:m.start()] + "[" + m.group() + "]" + s[m.end():]
        if f["cell"] not in ("mudari", "fail", "maful"): return s
        roots = list(f["root"].split()); out = ""                                        # the letters that are not of the three
        for m in re.finditer("[\u0621-\u064A][\u064B-\u0652]*", s):
            if roots and m.group()[0] == roots[0]: roots.pop(0); out += m.group()
            else: out += "[" + m.group() + "]"
        return out

    def parts(ar, how=None):
        out = []
        for x in ar:
            if isref(x): out += span(x)
            else: out.append([x["p"] if "p" in x and "cell" not in x else shown(x, how) if how else x["s"]])
        return out

    text = lambda o: {k: o[k] for k in ("tr", "en")}

    def question(q):
        o = {k: q[k] for k in ("k", "gap", "right") if k in q}; o.update({k: text(q[k]) for k in ("ask", "hint", "tell")})
        if q.get("ar"): o["ar"] = parts(q["ar"])
        one = lambda x: " ".join(p[0] for p in parts(x if isinstance(x, list) else [x]))
        if q["k"] == "order": o["items"] = [one(x) for x in q["items"]]
        elif q["k"] == "who": o["opts"] = [dict(text(x), ar=re.sub(r"[^\u0621-\u0670]+$", "", span(x)[0][0])) for x in q["opts"]]
        else: o["opts"] = [text(x) if isinstance(x, dict) and "tr" in x else one(x) for x in q["opts"]]
        return o

    late = [s["id"] for u in D["units"] for s in u["sittings"]]; late = set(late[late.index(next(i for i in late if "lan" in D["more"]["rows"][i])):])          # from here on لَنْ is known

    def marked(q, sid):
        """(v492-ILK) `row` and `v`, the form that is asked and its root; `w`, for every option the line about that very form: [line, root], or [line] alone"""
        k = q["k"]; o = {}; key = lambda x: next((ROWKEY[a] for a, _ in reversed(line(x)) if a), None); root = lambda x: next((y["root"] for _, y in walk(x) if isform(y)), None)
        if k == "order": return {"row": None}
        mark = {"0": "e0", "u": "eu2" if sid in late else "eu", "a": "ea2" if sid in late else "ea"}; r = q["right"]; w = []
        if k in ("g2f", "f2g", "fill"):
            x = q["ar"] if k == "f2g" else q["opts"][r]; prev = line(q["ar"])[q["gap"] - 1][1] if k == "fill" and q["gap"] else None
            o["v"] = root(x); o["row"] = ROWKEY[(prev, x["cell"])] if prev in GOV else key(x)
        if k == "end": o["v"] = root(q["ar"]); o["row"] = key(q["ar"])
        if k == "door": o["v"] = root(q["ar"]); o["row"] = "mudari"
        for i, x in enumerate(q["opts"]):
            if i == r: w.append(None)
            elif k == "end": w.append([mark[x["mark"]]])
            elif k == "door": w.append([f"d{x[0]['bab']}"])
            elif k == "f2g": w.append([ROWKEY[(x.get("p"), x["cell"])], o["v"]])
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
            t = s["tale"]; c = chapter(t["st"], t["ch"]); ids = list(c); full = {x["id"]: x for x in json.loads((ROOT / f"content/samples/{t['st']}/chapters/{t['ch']}.json").read_text(encoding="utf-8"))["sentences"]}
            how = "mid" if u["id"] == "bina" else "last" if s["id"] in ("e3", "e4") else "added"
            o = {k: s[k] for k in ("id", "tr", "en", "min")}; o.update({"read": 1} if s["id"] in seen else {})
            o["tale"] = dict(st=t["st"], ch=t["ch"], sens=[dict(text(full[i]["translation"]), id=i, w=[token(t["st"], t["ch"], i, k) for k in range(len(c[i]))]) for i in ids[ids.index(t["from"]):ids.index(t["to"]) + 1]])
            o["rule"] = dict(text(s["rule"]), ar=parts(s["rule"]["ar"], how)); o["worked"] = [dict(text(w), ar=parts(w["ar"], how), **{k: w[k] for k in ("cover", "gap") if k in w}) for w in s["worked"]]
            if s.get("table"): o["table"] = dict(text(s["table"]), rows=[" ".join(p[0] for p in parts(r if isinstance(r, list) else [r])) for r in s["table"]["rows"]])
            for k in ("recall", "qs"): o[k] = [dict(question(q), **marked(q, s["id"])) for q in s.get(k, [])]
            o["roots"] = sorted(roots(s))
            o["terms"] = s["terms"]; o["hook"] = text(s["hook"]); o["say"] = text(s["say"]); ss.append(o)
        units.append(dict(text(u), id=u["id"], sittings=ss))
    M = D["more"]; return {"v": D["v"], "review": D["review"], "units": units, "more": {"verbs": [verb(v) for v in M["verbs"]], **{k: M[k] for k in ("rows", "focus", "why", "hint")}}}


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
