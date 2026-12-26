#!/usr/bin/env python3
"""(v379-BEG) content/first_steps.json — the beginners' first steps, read against the library they come from.

    python3 tools/first_steps.py --check      every rule below; exit 1 with the list where one fails

  1  a word stands in the glossary of a story of level 1–2 under the same spelling and gender, and has its picture in content/covers;
  2  «this / that is …» = the demonstrative of the word's own gender + the word, letter for letter; no dagger alif, no vowel on a connecting alif;
  3  a question has two to four different options and exactly one right one; what it uses was shown on a screen before it;
  4  one new thing at a time: between two screens that bring something new there is at least one question;
  5  the closing sentence is the story's own tokens, letter for letter; every text is there in English and Turkish;
     (v491-DRS) all the closing sentences come from ONE story, told in parts: each has «tell» (what happened) and «hook» (what comes next);
     a written word («wr») is one single word, shown on a screen before it;
  7  a changed form (ال, tanwin, an attached pronoun, a person of the past verb, a line of verb, doer and done-to) is built here again from its word by rule and must be the one written out; an ending
     asked for is asked among forms that share the rest of the word; a form is asked only after its kind had a screen of its own;
  8  (v493-KIT) a word whose picture is empty is never asked or offered by its picture, only by its meaning; the steps are read a second time with the pools they had
     before («pool0», «was»: the old words a learner's cards still ask), and every rule holds there too; the shorter closing line («end0») is the story's own as well;
  6  the page draws near and far with a dot and a dotted line only: no person, face, hand or silhouette (the owner's picture rule);
"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
TAN = re.compile("[\u064B-\u064D]$")


def l12():
    for m in sorted((ROOT / "content/samples").glob("*/manifest.json")):
        d = json.loads(m.read_text(encoding="utf-8"))
        if d.get("level") in (1, 2):
            yield m.parent


SUN = "تثدذرزسشصضطظلن"
PRO = {"h": "هُ", "ha": "هَا", "ka": "كَ", "i": "ي"}; PRE = {"fi": "فِي", "ila": "إِلَى", "ala": "عَلَى"}; VOW = {"u": "\u064F", "a": "\u064E", "i": "\u0650"}; PER = {"v3m": "", "v3f": "تْ", "v2m": "تَ", "v2f": "تِ", "v1": "تُ"}


def form(t, w, near, verb):
    """the form of kind t, built by rule from the word (nominative, tanwin) or from the verb's «he did»"""
    if verb: b = w[:-1]; return w + PER[t] if t in ("v3m", "v3f") else b + "\u0652" + PER[t]
    if t == "t": return w
    if t == "q": return near
    al = ("ال" + w[0] + "\u0651" + w[1:-1] if w[0] in SUN else "الْ" + w[:-1]) + "\u064F"
    if t == "l": return al
    if t in PRE: return PRE[t] + " " + al[:-1] + "\u0650"
    if t == "d": return near.split()[0] + " " + al
    return w[:-1] + ("\u0650" if t == "i" else "\u064F") + PRO[t]


def before(D, s):
    """the step as it was before its words changed: its old pool, and the old words where a question names one"""
    m = lambda x: x if not isinstance(x, str) else re.sub(r"^\w+", lambda k: D["was"].get(k[0], k[0]), x)
    d = lambda x: [m(x[0]), x[1]] if isinstance(x, list) else m(x)
    return dict(s, pool=s.get("pool0") or s["pool"], end=dict(s["end"], **(s.get("end0") or {})), items=[dict(i, **{k: ([d(x) for x in i[k]] if k == "x" else m(i[k])) for k in ("w", "f", "x") if k in i}) for i in s["items"]])


def check(D=None):
    D = D or json.loads((ROOT / "content/first_steps.json").read_text(encoding="utf-8")); bad = []; W, M = D["words"], D["dem"]
    pk = {p.name: p for p in l12()}; gl = {}
    for p in pk.values():
        for k, e in json.loads((p / "glossary.json").read_text(encoding="utf-8"))["entries"].items():
            gl.setdefault(k, []).append(e)
    dem = {(v["g"], v["far"]): v["ar"] for v in M.values()}
    if len(dem) != 4: bad.append("dem: four forms expected")
    for k, w in W.items():
        es = gl.get(w["lex"], [])
        if not any(TAN.sub("", e["lemma"]).rstrip("\u064F") == TAN.sub("", w["ar"]) for e in es): bad.append(f"{k}: {w['ar']} is not the lemma of «{w['lex']}» in a story of level 1–2 ({[e['lemma'] for e in es][:3]})")
        if any((e.get("gender") or w["g"])[0] != w["g"] for e in es): bad.append(f"{k}: gender")
        if w["pic"] and not list((ROOT / "content/covers").glob(w["pic"] + ".*")): bad.append(f"{k}: no picture «{w['pic']}»")
        if (w["g"] == "f") != ("ة" in w["ar"]): bad.append(f"{k}: the steps say «feminine = ة», this word breaks it")
        if w["near"] != dem[w["g"], 0] + " " + w["ar"] or w["far"] != dem[w["g"], 1] + " " + w["ar"]: bad.append(f"{k}: near/far")
        for l in ("en", "tr"):
            if not w.get(l): bad.append(f"{k}: {l}")
    F, V, LN = D["forms"], D["verbs"], D["lines"]
    for k, v in V.items():
        if not any(e["lemma"] == v["ar"] for e in gl.get(v["lex"], [])): bad.append(f"{k}: {v['ar']} is no verb of a story of level 1–2")
    for k, f in F.items():
        if f["b"] in LN:   # verb, doer, done-to: the doer ends in ḍamma, the other in fatḥa, whichever stands first; the doer is masculine (the verb is «he did»)
            q = LN[f["b"]]; a, b = form("l", W[q["s"]]["ar"], "", 0), form("l", W[q["o"]]["ar"], "", 0)[:-1] + "\u064E"
            if k != f["b"] + "." + f["t"] or f["ar"] != {"vs": f"{V[q['v']]['ar']} {a} {b}", "vo": f"{V[q['v']]['ar']} {b} {a}", "vi": f"{V['dhahaba']['ar']} {a} {PRE['ila']} {b[:-1]}\u0650"}[f["t"]] or f["d"] != a or W[q["s"]]["g"] != "m" or q["s"] == q["o"]: bad.append(f"{k}: {f['ar']} is not what the rule gives")
            if not (f.get("en") and f.get("tr")): bad.append(f"{k}: a text")
            continue
        w = W.get(f["b"]) or V[f["b"]]
        if k != f["b"] + "." + f["t"] or f["ar"] != form(f["t"], w["ar"], w.get("near", ""), f["b"] in V): bad.append(f"{k}: {f['ar']} is not what the rule gives")
        if f.get("p") != PRE.get(f["t"]): bad.append(f"{k}: the small word in front")
        if "s" in f and f["s"].rstrip("ـ") + f["e"].lstrip("ـ") != f["ar"]: bad.append(f"{k}: stem + ending")
        if f["t"] in PRO and "ة" in w["ar"]: bad.append(f"{k}: ة before a pronoun needs a step of its own")
        if not (f.get("en") and f.get("tr")): bad.append(f"{k}: a text")
    for l in ("en", "tr"):
        if len({f[l] for f in F.values()}) != len(F): bad.append("two forms with one meaning")
    if len({w["tr"] for w in W.values()}) != len(W) or len({w["en"] for w in W.values()}) != len(W): bad.append("two words with one meaning")
    if set(D["fresh"]) != {k for T in (W, V) for k, x in T.items() if not x.get("old")} - {b for s in D["steps"] for b in re.findall(r"\w+", json.dumps([before(D, s)["pool"], before(D, s)["items"]]))}: bad.append("fresh: the words the older steps did not have")
    nopic = {k for k, w in W.items() if not w["pic"]}; gone = {k for T in (W, V, LN) for k, x in T.items() if x.get("old")}
    for s, was in [(s, 0) for s in D["steps"]] + [(before(D, s), 1) for s in D["steps"]]:
        if s["id"] == D["steps"][0]["id"]: met, dm, kinds = set(), set(), {"q"}
        if not was and gone & ({x for v in s["pool"].values() for x in v} | set(re.findall(r'"(\w+)(?:\.\w+)?"', json.dumps([[i.get("w"), i.get("f"), i.get("x")] for i in s["items"]])))): bad.append(f"{s['id']}: an old word in the new steps")
        P = {f"${k}{i}": w for k, v in s["pool"].items() for i, w in enumerate(v)}; g = lambda x: W[P.get(x, x)]["g"]; n = 0; fk = lambda x: F[re.sub(r"^\$\w+", lambda m: P[m[0]], x)]
        for i, it in enumerate(s["items"]):
            at = f"{s['id']} {i + 1}"; k = it["k"]
            if "f" in it:
                f = fk(it["f"])
                if k == "card":
                    if n: bad.append(f"{at}: a second new thing before a question")
                    n = 1; kinds.add(f["t"]); continue
                n = 0
                if k == "wr":   # (v491-DRS) typed, not chosen: one word, met before; in a line it is the word at «at»
                    if (f["b"] in LN) != ("at" in it) or " " in (f["ar"].split()[it["at"]] if "at" in it else f["ar"]): bad.append(f"{at}: one word is written, not a line")
                    if f["t"] not in kinds or (f["b"] in W and f["b"] not in met): bad.append(f"{at}: what is written was not shown before")
                    continue
                if k == "end":   # one word of a line shown before, its own ending and one or two of the other two; the line stands there with its meaning
                    w = f["ar"].split()[it["at"]]; r = next((v for v, c in VOW.items() if w[-1] == c), None)
                    if not r or not w.startswith("ال") or r in it["x"] or not 1 <= len(it["x"]) <= 2 or len(set(it["x"])) != len(it["x"]) or not set(it["x"]) <= set(VOW): bad.append(f"{at}: the endings")
                    if f["t"] not in kinds or "end-" + str(r) not in s["why"]: bad.append(f"{at}: its kind or its line")
                    if f["b"] in W and f["b"] not in met: bad.append(f"{at}: the word «{f['b']}» was not shown before")
                    continue
                os = [f] + [fk(x) for x in it["x"]]
                if any(o["b"] == f["b"] and {o["t"], f["t"]} == {"vs", "vo"} for o in os[1:]): bad.append(f"{at}: two right answers (the same event in the other order)")
                if not 2 <= len(os) <= 4 or len({o["ar"] for o in os}) != len(os): bad.append(f"{at}: options")
                if k == "fin" and (len({o.get("s") for o in os}) != 1 or not all(o.get("e") for o in os)): bad.append(f"{at}: the endings do not share a stem")
                bad += [f"{at}: «{o['ar']}» — its kind was not shown before" for o in os if o["t"] not in kinds]
                bad += [f"{at}: no line for a wrong answer («{f['t']}»)" for o in os[1:] if (f.get("d") or o["t"] != f["t"]) and f["t"] not in s["why"]]
                bad += [f"{at}: the word «{o['b']}» was not shown before" for o in os if (o["b"] in W and o["b"] not in met) or (o["b"] in LN and not {LN[o["b"]]["s"], LN[o["b"]]["o"]} <= met)]
                continue
            w, far = it["w"], it.get("far"); W[P.get(w, w)]
            if P.get(w, w) in nopic and k != "see" or (k in ("w2p", "s2p") and nopic & {P.get(y, y) for x in it["x"] for y in (x if isinstance(x, list) else [x]) if isinstance(y, str)}): bad.append(f"{at}: a word without a picture is asked by its picture")
            if k in ("see", "say"):
                new = (it.get("new") or w) if k == "say" else (it.get("mark") if it.get("known") else w)
                if n: bad.append(f"{at}: a second new thing before a question")
                n = 1
                if k == "say":
                    d = next(x for x, v in M.items() if v["g"] == g(w) and v["far"] == far)
                    if it.get("new") and it["new"] != d: bad.append(f"{at}: new «{it['new']}» but the sentence has «{d}»")
                    if it.get("new") and P.get(w, w) not in met and w not in met: bad.append(f"{at}: the word and the demonstrative are both new")
                    if not it.get("new") and d not in dm: bad.append(f"{at}: «{d}» is not taught yet")
                    dm.add(d)
                met |= {w, P.get(w, w)}; continue
            if k == "wr":
                n = 0
                if w not in met: bad.append(f"{at}: «{w}» was not shown before")
                continue
            n = 0; X = it["x"]; need = [w]
            if not 1 <= len(X) <= 3: bad.append(f"{at}: options")
            if k == "dem":
                right = next(x for x, v in M.items() if v["g"] == g(w) and v["far"] == far); os = [right] + X
                if any(x not in dm for x in os): bad.append(f"{at}: a demonstrative not taught yet")
            elif k in ("s2p", "p2s"):
                os = [(w, far)] + [tuple(x) for x in X]; need += [x[0] for x in X]
                if any(next(d for d, v in M.items() if v["g"] == g(a) and v["far"] == b) not in dm for a, b in os): bad.append(f"{at}: a demonstrative not taught yet")
            else:
                os = [w] + X; need += [] if k == "w2p" else X   # a picture among the choices needs no word
                if k == "ta" and (g(w) != "f" or any(g(x) == "f" for x in X)): bad.append(f"{at}: two feminine words")
            if len(set(map(str, os))) != len(os): bad.append(f"{at}: the same option twice")
            bad += [f"{at}: «{x}» was not shown before" for x in need if x not in met]
        met |= set(P.values()); e = s["end"]; c = pk.get(e["st"])
        try:
            sen = next(x for x in json.loads((c / f"chapters/{e['ch']}.json").read_text(encoding="utf-8"))["sentences"] if x["id"] == e["sen"]); ts = sen["tokens"][e["from"]:e["to"] + 1]
            got = " ".join(t["surface"]["full"] + (t.get("punctAfter") or "" if t is not ts[-1] else "") for t in ts) + (ts[-1].get("punctAfter") or "" if e["ar"][-1] in "!؟" else "")
            if got != e["ar"]: bad.append(f"{s['id']}: the closing words are «{got}» in the story")
        except Exception as x: bad.append(f"{s['id']}: closing sentence {x!r}")
        for o in [s, *s.get("why", {}).values(), s["aim"], e, e.get("tell") or {}, e.get("hook") or {}, *e["w"], *[i["note"] for i in s["items"] if i.get("note")], *([s["name"]] if s.get("name") else [])]:
            if not (o.get("en") and o.get("tr")): bad.append(f"{s['id']}: a text without its English or Turkish")
    tales = sorted({s["end"]["st"] for s in D["steps"]})
    if len(tales) != 1: bad.append(f"the closing sentences come from {len(tales)} stories, not one: {', '.join(tales)}")
    if not re.search(r"const Adim379 = \{\s*N: %d," % len(D["steps"]), (ROOT / "prototype/reader.html").read_text(encoding="utf-8")): bad.append("Adim379.N in the page is not the number of the steps")
    t = json.dumps(D, ensure_ascii=False)
    if re.search("\u0670|ٱ|ا[\u064B-\u0652]", t): bad.append("a dagger alif, a waṣla sign or a vowel on a bare alif")
    page = (ROOT / "prototype/reader.html").read_text(encoding="utf-8"); m = re.search(r"^  scene\(w, far.*$", page, re.M); own = "".join(re.findall(r"v379-BEG BEGIN.*?v379-BEG END", page, re.S))
    if not m or set(re.findall(r"<(\w+)", re.search(r"<svg.*?</svg>", m[0])[0])) != {"svg", "line", "circle"}: bad.append("a near/far scene holds more than a dot and a dotted line")
    if re.search(r"<path|speaker|il-(man|person|figure|hand)|silhouette", re.sub(r"/\*.*?\*/", "", own, flags=re.S)): bad.append("a drawn figure in the steps' own block")
    return D, bad


if __name__ == "__main__":
    D, bad = check(); print(f"first_steps: {len(D['steps'])} steps, {sum(len(s['items']) for s in D['steps'])} screens, {len(D['words'])} words · {'; '.join(bad) if bad else 'ok'}"); sys.exit(1 if bad else 0)
