# -*- coding: utf-8 -*-
"""BUILD-TIME ONLY — the verbs of camel_tools' MSA database (calima-msa-r13): root, form, and the Form-I bāb, written to a SCRATCH file.

Licence: calima-msa-r13 is GPL v2 and the owner has not decided whether anything derived from it may ship. This tool therefore never writes
inside the repository: its output path must lie outside it (the default is $QISSA_SCRATCH/camel_verbs.json, else the system temp dir), and
nothing it writes is read by the reader, the content packages or a shipped model. The source rule (CLAUDE.md «Which source decides»):
camel is SUPPORT — it may offer a candidate; where its bāb disagrees with a main source (a package paradigm, a bāb the shelf attests) the main
source stands and the disagreement goes to the hoca's list, never applied.

How a row is read (the database's own fields):
  lex «كَتَب-u_1»        — a Form-I verb: the past lemma, then the present's ʿayn vowel(s) after «-» (Form II–X lemmas carry none)
  root «ق.#.ل»           — «#» marks a weak or hamzated radical; the letter is recovered from the stems' patterns («1ُو3» → و, «1َأَ3» → ء)
  pattern of the stems   — the past's ʿayn vowel: the lemma's own (فَعَل / فَعِل / فَعُل; «رَضِي» → i), for a hollow verb the bāb follows the present
                           (u → naṣara, i → ḍaraba, a → samiʿa), for a geminate the open past stem («مَدَد» → a)
  Forms II–X             — the active past stem's pattern with its vowels dropped («12ّ3» II, «1ا23» III, «أ123» IV, «ت12ّ3» V …)

  python3 -I tools/ml/camel_verbs.py [--db PATH] [--out PATH]      → the scratch list + a one-line summary
  python3 -I tools/ml/camel_verbs.py --report [--out PATH] [--attested content/models/bab_attested.json]
                                                                    → the comparison with the shelf (lexicon, package paradigms, the ṣarf books)
"""
import collections, json, os, pathlib, re, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
DB = pathlib.Path(os.path.expanduser("~/.camel_tools/data/morphology_db/calima-msa-r13/morphology.db"))
VOWELS = re.compile("[ً-ِْٰ]")   # every mark but the shadda
HAMZA = set("ءأإآؤئ")
BAB_OF = {("a", "u"): "nasara", ("a", "i"): "daraba", ("a", "a"): "fataha", ("i", "a"): "samia", ("u", "u"): "karuma", ("i", "i"): "hasiba"}
FORMS = [("I", r"^123$"), ("II", r"^12ّ3$"), ("III", r"^1ا23$"), ("IV", r"^[أا]123$"), ("V", r"^ت12ّ3$"), ("VI", r"^ت1ا23$"), ("VII", r"^ا?ن123$"),
         ("VIII", r"^ا?1[تطد]23$"), ("IX", r"^ا?123ّ$"), ("X", r"^ا?ست123$")]


def arg(name, default=None):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


def out_path():
    p = pathlib.Path(arg("--out") or os.path.join(os.environ.get("QISSA_SCRATCH") or tempfile.gettempdir(), "camel_verbs.json")).resolve()
    if ROOT in p.parents or p == ROOT:
        sys.exit("refused: the camel list may not be written inside the repository (licence pending) — give --out a scratch path")
    return p


def vowel_of(seg):
    m = re.search("[َُِ]", seg or ""); return {"َ": "a", "ِ": "i", "ُ": "u"}.get(m.group(0)) if m else None


def units(w):
    out = []
    for ch in w or "":
        if "ً" <= ch <= "ْ" or ch == "ٰ":
            if out: out[-1][1] += ch
        elif "ء" <= ch <= "ي": out.append([ch, ""])
    return out


def read_db(path):
    lexes = collections.defaultdict(list)
    with open(path, encoding="utf-8") as fh:
        on = False
        for line in fh:
            if line.startswith("###"): on = line.startswith("###STEMS"); continue
            if not on or "pos:verb" not in line: continue
            f = dict(x.split(":", 1) for x in line.rstrip("\n").split("\t")[2].split(" ") if ":" in x)
            lexes[f.get("lex", "")].append({k: f.get(k, "") for k in ("diac", "asp", "vox", "root", "pattern", "gloss")})
    return lexes


def resolve_root(stems):
    r = (stems[0].get("root") or "").split(".")
    if len(r) != 3: return None
    seen = [collections.Counter() for _ in range(3)]
    WEAK = HAMZA | set("وي")
    for s in stems:
        p = VOWELS.sub("", s.get("pattern") or "").replace("ّ", "").replace("ٱ", "")
        if len(p) == 3:
            for j in range(3):
                if r[j] == "#" and not p[j].isdigit(): seen[j][p[j]] += 1
            continue
        # a derived stem: the weak radical stands next to the digits of the strong ones (before «2» for the first, between «1» and «3» for the second, after «2» for the third)
        for j in range(3):
            if r[j] != "#": continue
            if j == 0 and "2" in p:
                for ch in reversed(p[:p.index("2")]):
                    if ch in WEAK: seen[0][ch] += 1; break
            elif j == 1 and "1" in p and "3" in p and p.index("1") < p.index("3"):
                for ch in p[p.index("1") + 1:p.index("3")]:
                    if ch in WEAK: seen[1][ch] += 1; break
            elif j == 2 and "2" in p:
                tail = p[p.index("2") + 1:]
                if tail and tail[0] in WEAK | set("ى"): seen[2][tail[0]] += 1
    out = []
    for j in range(3):
        if r[j] != "#": out.append(r[j]); continue
        c = seen[j]
        if any(x in HAMZA for x in c): out.append("أ")
        elif c.get("و"): out.append("و")
        elif c.get("ي") or c.get("ى"): out.append("ي")
        elif c.get("ا"): out.append("و" if j == 2 else None)
        else: out.append(None)
    return tuple(out) if all(out) else None


def form_of_lemma(lex, root):
    """the form read off the lemma itself: the root's letters in their template (weak and hamzated radicals may change or drop)"""
    lemma = re.sub(r"(-[aiu]+)?_\d+$", "", lex)
    sk = VOWELS.sub("", lemma).lstrip("ٱا")
    def cls(c, j):
        if c in HAMZA or c == "أ": return "[ءأإآؤئاي]"
        if c in "وي": return "[وياى]?"
        return re.escape(c)
    c1, c2, c3 = (cls(root[j], j) for j in range(3))
    T = [("X", f"ست{c1}{c2}{c3}"), ("VIII", f"(?:{c1}[تطد]|تّ){c2}{c3}"), ("VII", f"ن{c1}{c2}{c3}"), ("IX", f"{c1}{c2}{c3}ّ"), ("V", f"ت{c1}{c2}ّ{c3}"), ("VI", f"ت{c1}ا{c2}{c3}"),
         ("II", f"{c1}{c2}ّ{c3}"), ("III", f"{c1}ا{c2}{c3}"), ("IV", f"[أا]{c1}{c2}{c3}")]
    for name, rx in T:
        if re.fullmatch(rx, sk): return name
    return None


def form_of(stems):
    best = None
    for s in stems:
        if s.get("asp") != "p" or s.get("vox") != "a": continue
        p = VOWELS.sub("", s.get("pattern") or "")
        if not re.search(r"\d", p): continue
        if best is None or len(p) > len(best): best = p
    if not best: return None
    if re.search(r"4", best): return "Q"
    best = best.replace("ٱ", "ا")
    for name, rx in FORMS:
        if re.match(rx, best): return name
    return None


def form1_bab(lex, stems, root):
    m = re.match(r"^(.+)-([aiu]+)_\d+$", lex)
    if not m: return None, None
    lemma, pres = m.group(1), m.group(2)
    if len(pres) != 1: return None, "two presents " + pres
    u = units(lemma)
    if root[1] in "وي" and len(u) == 3 and u[1][0] == "ا":   # hollow: the bāb follows the present
        return {"u": "nasara", "i": "daraba", "a": "samia"}[pres], None
    if root[1] == root[2] and len(u) == 2:   # geminate: the open past stem «مَدَد»
        pv = None
        for s in stems:
            if s.get("asp") == "p" and s.get("vox") == "a":
                uu = units(s.get("diac"))
                if len(uu) == 3 and uu[1][0] == uu[2][0]: pv = vowel_of(uu[1][1]); break
        if not pv: return None, "geminate past hidden"
        return BAB_OF.get((pv, pres)), None if BAB_OF.get((pv, pres)) else f"pair {pv}/{pres}"
    if len(u) < 2: return None, "short lemma"
    pv = vowel_of(u[1][1])
    if not pv: return None, "past vowel hidden"
    b = BAB_OF.get((pv, pres))
    return b, None if b else f"pair {pv}/{pres}"


def extract(path):
    lexes = read_db(path)
    rows, skipped = [], collections.Counter()
    for lex, stems in lexes.items():
        root = resolve_root(stems)
        if not root: skipped["root"] += 1; continue
        form = "I" if re.match(r"^.+-[aiu]+_\d+$", lex) else (form_of(stems) or form_of_lemma(lex, root))
        if not form: skipped["form"] += 1; continue
        row = {"lex": lex, "root": " ".join(root), "form": form, "gloss": stems[0].get("gloss", "")}
        if form == "I":
            b, why = form1_bab(lex, stems, root)
            if b: row["bab"] = b
            else: skipped["bab: " + (why or "?")] += 1
        rows.append(row)
    return rows, skipped


def norm(r):
    return " ".join("أ" if x in HAMZA else x for x in r.split())


def report(rows):
    sys.path.insert(0, str(ROOT / "tools/ml")); import train_bab as TB
    pkg = {norm(" ".join(r[0])): r[1] for r in TB.load()}
    att = {}
    ap = pathlib.Path(arg("--attested") or ROOT / "content/models/bab_attested.json")
    if ap.exists(): att = {norm(r["root"]): r["bab"] for r in json.loads(ap.read_text(encoding="utf-8"))["rows"]}
    lexroots, verbroots, forms_shelf = set(), set(), collections.defaultdict(set)
    for gp in sorted((ROOT / "content/samples").glob("*/glossary.json")):
        for e in json.loads(gp.read_text(encoding="utf-8"))["entries"].values():
            r = (e.get("root") or "").split()
            if len(r) != 3: continue
            lexroots.add(norm(" ".join(r)))
            if e.get("pos") == "verb": verbroots.add(norm(" ".join(r))); forms_shelf[norm(" ".join(r))].add(e.get("form") or "?")
    paradigm = set(pkg)
    cam_roots = collections.defaultdict(set); cam_bab = collections.defaultdict(collections.Counter)
    for r in rows:
        k = norm(r["root"]); cam_roots[k].add(r["form"])
        if r.get("bab"): cam_bab[k][r["bab"]] += 1
    allc = set(cam_roots)
    new_lex = sorted(allc - lexroots); new_verb = sorted(allc - verbroots - paradigm)
    f1 = {k for k in allc if "I" in cam_roots[k]}
    dis_pkg, dis_att = [], []
    for k, c in cam_bab.items():
        if k in pkg and pkg[k] not in c: dis_pkg.append({"root": k, "main": pkg[k], "mainSource": "package paradigm (morphology.json)", "camel": sorted(c)})
        if k in att and att[k] not in c: dis_att.append({"root": k, "main": att[k], "mainSource": "attested on the shelf (tools/ml/bab_attest.py)", "camel": sorted(c)})
    return {"camelVerbs": len(rows), "camelRoots": len(allc), "camelFormIRoots": len(f1), "camelFormIWithBab": len(cam_bab),
            "byForm": dict(collections.Counter(r["form"] for r in rows)),
            "shelf": {"lexiconRoots": len(lexroots), "verbRoots": len(verbroots), "paradigmRoots": len(paradigm), "attestedRoots": len(att)},
            "rootsNotInShelfLexicon": len(new_lex), "verbRootsTheSarfLabDoesNotKnow": len(new_verb),
            "formIRootsTheSarfLabDoesNotKnow": len(f1 - verbroots - paradigm),
            "formIBabRootsNew": len([k for k in cam_bab if k not in pkg and k not in att]),
            "disagreeWithPackage": dis_pkg, "disagreeWithAttested": dis_att,
            "agreeWithPackage": sum(1 for k, c in cam_bab.items() if k in pkg and pkg[k] in c),
            "agreeWithAttested": sum(1 for k, c in cam_bab.items() if k in att and att[k] in c),
            "sampleNew": new_verb[:40]}


def main():
    o = out_path()
    if "--report" in sys.argv:
        rows = json.loads(o.read_text(encoding="utf-8"))["rows"]
        rep = report(rows); rp = o.with_name("camel_verbs_report.json"); rp.write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
        print(json.dumps({k: v for k, v in rep.items() if not isinstance(v, list)}, ensure_ascii=False)); print("disagree with package", len(rep["disagreeWithPackage"]), "with attested", len(rep["disagreeWithAttested"]), "→", rp); return
    rows, skipped = extract(arg("--db") or DB)
    o.write_text(json.dumps({"source": "calima-msa-r13 (GPL v2) — SUPPORT only, scratch, not shipped", "rows": rows, "skipped": dict(skipped)}, ensure_ascii=False, indent=0), encoding="utf-8")
    print(f"camel verbs: {len(rows)} lexes ({sum(1 for r in rows if r['form'] == 'I')} Form I, {sum(1 for r in rows if r.get('bab'))} with a bāb) → {o}; skipped {dict(skipped)}")


if __name__ == "__main__":
    main()
