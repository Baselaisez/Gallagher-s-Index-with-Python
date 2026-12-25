#!/usr/bin/env python3
"""v380-LEX — the store of the classical lexica: content/rules/mujam380.json, and the shelf's glossaries held against it.

  python3 tools/mujam380.py build --rows DIR            the extracts (verbs-a, verbs-b, nouns, plurals-c, lahn .jsonl; one fact a row, with
                                                        its quote and page; plurals-c = the further plurals of a list «وَالْجَمْعُ … وَ …») → content/rules/mujam380.json
  python3 tools/mujam380.py --check                     the store alone: its counts, its list of khilāf and its size hold
  python3 tools/mujam380.py measure --rows DIR --out F  how much of the shelf the lexica attest, and every glossary entry that differs from
                                                        them (F, markdown). The glossaries are read, never written.

The rows were read off the pages (the Shamela dump named in tools/ml/shamela373.py). What the build decides, and nothing more:
* ONE ENTRY A LEMMA: a verb under its root, a noun under every root its articles give it. A lemma the print leaves without (all) its vowels joins the one vowelled lemma of the store it can be
  read as — same letters, vowels that agree, no other root — and its witness is marked «~»; where two fit, or none, it stays its own entry.
* a row the extraction itself doubts (print_doubt, print_suspect) or that names no bāb (outside the six) is left out, and counted.
* the grades stay the rows' own: stated (no letter), vowels (v), inferred (i). A quote is kept in the store only where the lexica disagree and
  in the laḥn list; the others are found again by the page.
The store is NOT read by the page (tools/build_prototype.py); qissa_core/core_grammar/sarf/mujam380.py reads it.
"""
import argparse, collections, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from qissa_core.core_grammar.sarf import mujam380 as M   # noqa: E402
from qissa_core.core_grammar.sarf.bab import ShelfIndex, attested, nfc, root_key   # noqa: E402

OUT = ROOT / "content/rules/mujam380.json"
LIMIT = 1_500_000
#           code: (book id in the dump, Shamela id, title, author, died AH, voice, more than one volume)
BOOKS = {"M": (4518, 12145, "المصباح المنير", "الفيومي", 770, "M", True), "R": (6059, 23193, "مختار الصحاح", "الرازي", 666, "R", False),
         "G": (2990, 8459, "المغرب في ترتيب المعرب", "المطرزي", 610, "G", False), "D": (3312, 9263, "معجم ديوان الأدب", "الفارابي", 350, "D", True),
         "S": (2659, 7508, "إصلاح المنطق", "ابن السكيت", 244, "S", False), "F": (8034, 96608, "الفصيح", "ثعلب", 291, "F", False),
         "H": (4350, 11724, "إسفار الفصيح", "أبو سهل الهروي", 433, "F", True), "T": (94, 99, "المذكر والمؤنث", "ابن التستري الكاتب", 361, "T", False),
         "B": (2494, 7002, "البلغة في الفرق بين المذكر والمؤنث", "أبو البركات الأنباري", 577, "B", False),
         "N": (5436, 17819, "المذكر والمؤنث", "أبو بكر ابن الأنباري", 328, "N", True), "W": (5157, 14565, "المقصور والممدود", "ابن ولاد", 332, "W", False),
         "Q": (5635, 20949, "المقصور والممدود", "أبو علي القالي", 356, "Q", False)}
CODE = {b[0]: c for c, b in BOOKS.items()} | {"معجم ديوان الأدب": "D", "إصلاح المنطق": "S", "الفصيح": "F", "إسفار الفصيح": "H"}
BAB = {"nasara": 1, "daraba": 2, "fataha": 3, "samia": 4, "karuma": 5, "hasiba": 6}
FORMS = {"plural", "unit_noun", "masdar", "sifa"}   # the kinds whose value is itself a word
GRADE = {"stated": "", "vowels": "v", "inferred": "i"}
NOTE = ("What twelve classical lexica say of a word, one entry a lemma, each fact with every author and page (v380-LEX; tools/mujam380.py builds it, "
        "qissa_core/core_grammar/sarf/mujam380.py reads it). Not wired into the page. Witness: book letter, [volume:]page[-page], grade (none = the author "
        "says it, v = his printed vowels show it, i = inferred by the extraction: no proof), ~ = his print does not vowel the word (or the form it names) fully; then ¦note¦quote. "
        "Note «by bab» on a masdar of R: he names the model verb only, which by his own preface (p. 9) gives the masdar too. "
        "bab: 1 nasara, 2 daraba, 3 fataha, 4 samia, 5 hasuna, 6 hasiba. unit_noun: the lemma is the unit noun, the value its collective. gender: m, f, both; f~m mostly feminine, both>f either, the feminine better. The dump's "
        "vowels of M and B look machine-made in part: a lone «v» of theirs is weak. Two voices that share no value of an exclusive kind = khilaf; F and its commentary H are one voice.")


def rows_of(folder, name):
    with open(pathlib.Path(folder) / (name + ".jsonl"), encoding="utf-8") as f:
        return [json.loads(line) for line in f]


def ref(r, tilde=False, note="", quote=""):
    """the witness string of a row (the grammar: NOTE)"""
    c = CODE[r["book"]]
    vol = f"{r['vol']}:" if BOOKS[c][6] and r["vol"] else ""
    to = f"-{r['page_to']}" if r.get("page_to") else ""
    w = f"{c}{vol}{r['page']}{to}{GRADE[r['confidence']]}{'~' if tilde else ''}"
    return (w + "¦" + note.replace("¦", " ") + ("¦" + quote if quote else "")).rstrip("¦")


def display_root(root):
    """the root as the shelf writes it: letters apart, a hamza as أ"""
    return " ".join(re.sub("[ءإؤئآ]", "أ", c) for c in root.split()) if root else ""


VOWELLED = re.compile("[\u064b-\u0652]")


def fully(lemma):
    """every letter but the last wears a mark, a long vowel's letter and the letter before an alif excepted"""
    u = M.units(lemma)
    for i, (c, m) in enumerate(u[:-1]):
        if m or c in "اآى" or (c in "وي" and i and set(u[i - 1][1]) & {"\u064f", "\u0650"}):
            continue
        return False
    return bool(u) and bool(VOWELLED.search(lemma))


def same_root(a, b):
    """one root, an author's «و/ي» standing for either letter"""
    def either(x):
        return {root_key(x.replace("و/ي", c)) for c in "وي"}
    return bool(either(a) & either(b))


def in_word(root, lemma):
    """the strong radicals stand in the noun in their order; else the article only mentions it (إِعْصَار under ر و ح)"""
    word = "".join(c + (c if "\u0651" in m else "") for c, m in M.units(lemma))
    word = re.sub("[أإؤئآ]", "ء", word)
    k = 0
    for c in re.sub("[وي/ء]", "", root_key(root)):
        k = word.find(c, k) + 1
        if not k:
            return False
    return True


def spelling(word):
    u = M.units(word)
    return u[:-1] + ((u[-1][0], "\u0651" if "\u0651" in u[-1][1] else ""),) if u else ()


def join_values(values):
    """the plurals (maṣdars …) of one word: one spelling for each, and a form printed without its vowels joins the only vowelled one it fits"""
    out, first = {}, {}
    for v in sorted(values, key=lambda v: not fully(v)):
        fits = [first[spelling(v)]] if spelling(v) in first else [] if fully(v) else [w for w in out if fully(w) and M.compatible(v, w)]
        home = fits[0] if len(fits) == 1 else v
        first.setdefault(spelling(v), home)
        for w, n in values[v].items():
            if not fully(v) and home != v and not w.endswith("~"):
                w += "~"
            at = out.setdefault(home, {})
            at[w] = join(at.get(w, ""), n)
    return out


def join(a, b):
    return a if not b or b in a else "; ".join(x for x in (a, b) if x)


def note_of(r):
    """the author's own restriction (a sense, a dialect, a school); the extraction's English remarks on headings are no part of it"""
    n = r.get("note") or ""
    if n.startswith(("stands under", "chapter:", "the feminine stands", "the verb itself")):
        n = ""
    v = r["value"] if isinstance(r["value"], dict) else {}
    extra = [n, other_vowels(r), "dialect" if r.get("dialect") or v.get("lugha") else "", str(v.get("dialect") or ""), str(v.get("qualifier") or ""), str(v.get("said_by") or "")]
    if "quoted by the author" in (r.get("by") or ""):
        extra.append(r["by"])
    if "the model stands for" in (r.get("by") or ""):
        extra.append("by bab")
    return "; ".join(x for x in extra if x)


def other_vowels(r):
    """the singular the author compares a three-letter noun to, when it is vowelled otherwise: his plural is then of the word's other form
    («وتفتح الطاء … فيجمع على أسطار مثل سبب وأسباب», printed under سَطْر), or the dump's vowels are not his"""
    models = [M.units(x) for x in (r.get("model") or "").split("/")]
    def vowels(u):
        return tuple(m for _, m in u[:-1])
    u, v = M.units(r["lemma"] or ""), M.units(r["value"]) if isinstance(r["value"], str) else ()
    fit = [a for a, b in zip(models, models[1:]) if len(a) == len(u) == 3 and len(b) == len(v)]
    if r["kind"] != "plural" or not fit or u[1][0] in "اوي" or "" in vowels(u) or any(vowels(a) == vowels(u) for a in fit):
        return ""
    return "like " + r["model"].strip()


# ---- what an independent reading of the twelve books found wrong in the extraction (v490). Every line was read on its page.
# the bāb printed there is another verb's of the same article: (book, volume, page, lemma)
NOT_ITS_BAB = {("G", 356, "فَرَشَ"), ("G", 284, "ضَلَعَ"), ("G", 441, "نَتُجَ"), ("M1", 7, "أَخِذَ"), ("M1", 74, "تَرَجَ"), ("M1", 155, "حَنَا"), ("M1", 211, "ذَوِيَ"), ("M2", 408, "عَزَلَ"),
               ("M2", 433, "عَنَقَ"), ("M2", 486, "فَاضَ"), ("M2", 576, "مَغِصَ"), ("M2", 592, "نَتَفَ"), ("M2", 613, "نَعَشَ")}
# no headword at all: prose, a line of verse or a heading of the Dīwān al-adab
NOT_A_VERB = {("D2", 139, "هَذَنَ"), ("D2", 157, "غَنَمَ"), ("D2", 183, "مَعَنَ"), ("D2", 197, "نَحَنَ"), ("D2", 199, "زَعَمَ"), ("D2", 204, "سَفَنَ"), ("D2", 218, "ذَلَكَ"), ("D2", 222, "هَذَهَ"),
              ("D2", 256, "هَذِهَ"), ("D3", 248, "وَحَدَ"), ("D3", 256, "وَلَمَ"), ("D4", 219, "أَعُلَ")}
NOT_ITS_PLURAL = {("سَاج", "سَاجَات")}      # of سَاجَة; ten more were stitched across «…», and no inferred plural is taken from such a quote
# the verb that keeps its wāw or yāʾ (عَوِجَ يَعْوَجُ عَوَجًا فَهُوَ أَعْوَجُ), entered under the hollow one
SOUND = {("عَاجَ", "ع و ج"), ("كَاعَ", "ك و ع"), ("حَاصَ", "ح و ص"), ("حَارَ", "ح و ر"), ("حَالَ", "ح و ل"), ("خَاصَ", "خ و ص"), ("خَافَ", "خ ي ف"), ("جَادَ", "ج ي د"), ("جَافَ", "ج و ف"),
         ("سَادَ", "س و د"), ("شَاهَ", "ش و ه"), ("عَارَ", "ع و ر"), ("مَالَ", "م ي ل"), ("هَاشَ", "ه و ش")}
MARKS = "[\u064b-\u0652]*"


def place(r):
    c = CODE[r["book"]]
    return c + (str(r["vol"]) if BOOKS[c][6] and r["vol"] else ""), r["page"], nfc(r["lemma"] or "")


def ends_in_ta(word):
    return re.search("ة" + MARKS + "$", nfc(word or "")) is not None


def mend(r, left):
    """a row as the check of v490 leaves it, or None: the words of the books are not touched, only what the extraction made of them"""
    k, v = r["kind"], r["value"]
    if place(r) in NOT_A_VERB:
        left["no headword (prose, verse, heading)"] += 1; return None
    if k in ("bab", "past_vowel") and place(r) in NOT_ITS_BAB:
        left["the bab of another verb"] += 1; return None
    if k == "prep" and r["confidence"] == "inferred":        # one in seven is an adjunct of place or time, or a cross-reference: no word on government
        left["preposition, inferred"] += 1; return None
    if k == "plural" and r["confidence"] == "inferred" and "…" in r["quote"] or k == "plural" and (nfc(r["lemma"]), nfc(v)) in NOT_ITS_PLURAL:
        left["plural, inferred across a gap"] += 1; return None
    if k == "unit_noun" and not ends_in_ta(r["lemma"]):       # the lemma is always the unit noun, the value its collective
        return {**r, "lemma": v, "value": r["lemma"]} if ends_in_ta(v) else {**r, "kind": "plural"}
    if (nfc(r["lemma"] or ""), display_root(r["root"])) in SOUND:
        c1, w, c3 = display_root(r["root"]).split()
        letter = c1 + "\u064e" + w + "\u064e" + c3                                    # عَوَج
        if k == "bab" and r.get("bab", BAB.get(v.get("bab") if isinstance(v, dict) else None)) == 4 or k == "masdar" and re.fullmatch(letter + MARKS, nfc(str(v))) or \
                k == "sifa" and re.match("أَ" + c1 + "\u0652" + w + "\u064e" + c3, nfc(str(v))):
            left["(moved: the verb that keeps its waw or ya)"] += 1
            return {**r, "lemma": c1 + "\u064e" + w + "\u0650" + c3 + "\u064e"}
    return r


def mended(rs, left):
    return [x for x in (mend(r, left) for r in rs) if x]


def facts_of(r, left):
    """a row → (kind, value) or None"""
    k, v = r["kind"], r["value"]
    if isinstance(v, dict) and v.get("print_doubt"):
        left["print_doubt"] += 1; return None
    if r.get("print_suspect"):
        left["print_suspect"] += 1; return None
    if k == "bab":
        b = r["bab"] if "bab" in r else BAB.get(v["bab"])
        if b is None:
            left["bab outside the six"] += 1; return None
        return "bab", str(b)
    if k == "past_vowel":
        return "past", v["past"]
    if k == "derived" and r["confidence"] == "inferred":   # the longest and the weakest kind: a gloss that only stands beside the form
        left["derived, inferred gloss"] += 1; return None
    if k == "derived":
        return "derived", r["relation"] + ": " + v
    if k == "trans" and r.get("also"):
        return "trans", "لَازِمٌ وَمُتَعَدٍّ"
    return k, nfc(v)


def build(folder):
    left, rows = collections.Counter(), collections.defaultdict(list)
    pairs, lahn = [], []
    for r in mended(rows_of(folder, "verbs-a") + rows_of(folder, "verbs-b"), left):
        if r["kind"] in ("faala_afala", "faala2_afala"):
            v = r["value"]
            pairs.append({"root": display_root(r["root"]), "first": v.get("form1") or v.get("form2"), "fourth": v["form4"], "rel": v["relation"], "w": ref(r, note=note_of(r))})
            continue
        kv = facts_of(r, left)
        if kv:
            rows["verb"].append((display_root(r["root"]), nfc(r["lemma"] or ""), False, kv, r))
    for r in mended(rows_of(folder, "nouns") + rows_of(folder, "plurals-c"), left):
        kv = facts_of(r, left)
        if kv:
            rows["noun"].append((display_root(r["root"]), nfc(r["lemma"]), r.get("root_by") == "lookup", kv, r))
    for r in rows_of(folder, "lahn"):
        v = r["value"]
        lahn.append({"say": v["say"], "not": v["not"], "type": v["type"], "who": v["who"], "w": ref(r, note=v.get("note") or "", quote=r["quote"])})

    # pos → (root, lemma) → facts. A verb is told apart by its root; a noun is one entry whatever articles it stands in, and keeps their roots.
    store, quotes, roots = {"verb": {}, "noun": {}}, {}, collections.defaultdict(lambda: collections.defaultdict(set))
    first = {}   # one spelling for a word its prints mark alike («مِنًى»، «مِنَى»)
    for pos in rows:
        rows[pos] = [(root, first.setdefault((pos, root_key(root) if pos == "verb" else "", spelling(lemma)), lemma) if lemma else "", lk, kv, r) for root, lemma, lk, kv, r in rows[pos]]
    full = collections.defaultdict(lambda: collections.defaultdict(set))   # bare → the fully vowelled nouns → the roots they stand under
    for root, lemma, _, _, _ in rows["noun"]:
        if fully(lemma):
            full[M.bare(lemma)][lemma].add(root)
    for pos, rs in rows.items():
        for root, lemma, looked, (kind, value), r in rs:
            tilde = pos == "noun" and (not fully(lemma) or r.get("lemma_vowels") == "partial")
            home = lemma
            if tilde:
                fits = [w for w in full.get(M.bare(lemma), ()) if M.compatible(lemma, w)]
                known = {x for w in fits for x in full[M.bare(lemma)][w] if x}
                if len(fits) == 1 and (not root or not known or any(same_root(root, x) for x in known)):
                    home = fits[0]; left["(joined: unvowelled lemma)"] += 1
            key = (root if pos == "verb" else "", home)
            if pos == "noun" and root:
                if in_word(root, home):
                    roots[home]["looked" if looked else "author"].add(root)
                else:
                    left["(article root that is not the noun's)"] += 1
            w = ref(r, tilde)
            at = store[pos].setdefault(key, {}).setdefault(kind, {}).setdefault(value, {})
            at[w] = join(at.get(w, ""), note_of(r))
            quotes.setdefault((pos, *key, kind, value, w), r["quote"])
    for e in (e for es in store.values() for e in es.values()):
        for kind in FORMS & e.keys():
            e[kind] = join_values(e[kind])
    out, where = {"verb": {}, "noun": {}}, {}
    for pos in store:
        for (root, lemma), e in sorted(store[pos].items(), key=lambda x: (root_key(x[0][0]), x[0][1])):
            new = {kind: {value: [w + ("¦" + n if n else "") for w, n in sorted(best(ws).items(), key=lambda x: (BOOKS[x[0][0]][4], x[0]))]
                          for value, ws in sorted(e[kind].items())} for kind in sorted(e)}
            shown = root
            if pos == "noun":
                rs = roots[lemma]["author"] or roots[lemma]["looked"]
                shown = "|".join(sorted(rs, key=root_key))
                if rs and not roots[lemma]["author"]:
                    new["looked_up"] = 1
            out[pos].setdefault(shown, {})[lemma] = new
            where[(pos, shown, lemma)] = root
    out["noun"] = dict(sorted(out["noun"].items(), key=lambda x: root_key(x[0])))
    data = {"id": "mujam380", "review": "pending-scholarly-review", "note": NOTE,
            "books": {c: {"title": b[2], "author": b[3], "death": b[4], "shamela": b[1], "voice": b[5]} for c, b in BOOKS.items()},
            "left_out": dict(sorted(left.items())), "store": {**out, "pairs": pairs, "lahn": lahn}}
    # the khilāf: the reader's own judgement, then the quotes of those facts
    m = M.Mujam(data)
    kh = khilaf(m)
    for pos, root, lemma, kind in kh:
        for value, ws in out[pos][root][lemma][kind].items():
            out[pos][root][lemma][kind][value] = [w + ("¦" if "¦" in w else "¦¦") + quotes[(pos, where[(pos, root, lemma)], lemma, kind, value, w.split("¦")[0])] for w in ws]
    data["khilaf"] = kh
    data["counts"] = counts(M.Mujam(data))
    return data


def best(ws):
    """one page, one grade: the strongest"""
    out, seen = {}, {}
    for w in sorted(ws, key=lambda w: "vi".find(w.rstrip("~")[-1]) if w.rstrip("~")[-1] in "vi" else -1):
        page = re.sub("[vi]?~?$", "", w)
        if page in seen:
            out[seen[page]] = join(out[seen[page]], ws[w])
            continue
        seen[page] = w; out[w] = ws[w]
    return out


def khilaf(m):
    return [[e.pos, e.root, e.lemma, k] for e in m.entries for k in sorted(M.EXCLUSIVE) if e.khilaf(k)]


def counts(m):
    c = collections.Counter()
    for e in m.entries:
        c[e.pos + " entries"] += 1
        for f in e.facts:
            c[f"{f.kind} facts"] += 1
            c[f"{f.kind} confirmed"] += f.confirmed
            c[f"{f.kind} inferred only"] += not f.attested
    c["pairs"], c["lahn"] = len(m._pairs), len(m._lahn)
    return dict(sorted(c.items()))


# ---------------------------------------------------------------- the shelf against the lexica

BAB_AR = {"1": "نَصَرَ", "2": "ضَرَبَ", "3": "فَتَحَ", "4": "سَمِعَ", "5": "حَسُنَ", "6": "حَسِبَ"}


def shelf():
    """every glossary entry of every package, with the paradigm the package gives it"""
    for pkg in ShelfIndex.packages(ROOT / "content"):
        mp = pkg / "morphology.json"
        morph = json.loads(mp.read_text(encoding="utf-8")).get("verbs", {}) if mp.is_file() else {}
        for lex, e in json.loads((pkg / "glossary.json").read_text(encoding="utf-8"))["entries"].items():
            yield pkg.name, lex, e, morph.get(lex)


def form_one(e):
    """the glossary's own word for the form; where it says none, the shape of a bare triliteral past"""
    form, u = e.get("form") or e.get("bab"), M.units(e["lemma"])
    if form:
        return form in ("I", "1")
    return " " not in e["lemma"] and bool(u) and u[0][0] != "آ" and (len(u) == 3 and "\u0651" not in u[1][1] or len(u) == 2 and "\u0651" in u[1][1])


def heads(lemma):
    """a glossary noun as the lexica print it: without its bracketed twin and its article"""
    return M.without_article(re.sub(r"\s*\(.*", "", lemma).strip())


def measure(m):
    """→ (the figures, the differences): each difference is a dict {kind, root, lemma, shelf, at (package:key …), said (facts of the lexica)}"""
    verbs, nouns, plurals, diffs, c = {}, {}, {}, [], collections.Counter()
    for pkg, lex, e, morph in shelf():
        root, lemma, at = M.root_of(e.get("root") or ""), nfc(e["lemma"]), f"{pkg}:{lex}"
        if e["pos"] == "verb" and form_one(e):
            verbs.setdefault((root, lemma), []).append((at, e, morph))
        elif e["pos"] in ("noun", "adj") and " " not in heads(lemma):
            nouns.setdefault((root, heads(lemma)), []).append((at, e))
            for p in re.split("[/،,]", e.get("plural") or ""):
                if p.strip() and " " not in p.strip() and VOWELLED.search(p):
                    plurals.setdefault((root, heads(lemma), M.without_article(p.strip())), []).append((at, e))

    def differ(kind, root, lemma, said, held, places):
        diffs.append({"kind": kind, "root": root, "lemma": lemma, "shelf": said, "said": held, "at": [x[0] for x in places], "gloss": places[0][1]["gloss"].get("en", "")})

    for (root, lemma), places in verbs.items():
        c["verbs"] += 1; c["verb entries"] += len(places)
        es = m.verbs(root, lemma)
        stated = [f for x in es for f in x.of("bab")]
        c["verbs found"] += bool(es); c["verbs with a bab"] += bool(stated); c["verb entries with a bab"] += len(places) * bool(stated)
        c["verbs with a bab two voices give"] += any(f.confirmed for f in stated); c["verbs with a masdar"] += bool(m.masdars(root, lemma))
        if not es:
            others = [f for x in m.verbs(root) if M.bare(x.lemma) == M.bare(lemma) for f in x.of("bab")]
            if others:
                differ("past", root, lemma, lemma, others, places)
        babs = {}
        for x in places:
            a = attested(x[2]) if x[2] else None
            if a and a.form == "I" and a.bab:
                babs.setdefault(str(a.bab), []).append(x)
        for b, xs in babs.items():
            c["paradigms"] += 1; c["paradigms the lexica can judge"] += bool(stated)
            if stated and b not in {f.value for f in stated}:
                differ("bab", root, lemma, b, stated, xs)
            c["paradigms confirmed (their bab stated)"] += b in {f.value for f in stated}
    for (root, lemma), places in nouns.items():
        c["nouns"] += 1; c["noun entries"] += len(places)
        es = [x for x in m.words("noun", lemma) if not x.root or not root or any(same_root(root, r) for r in x.root.split("|"))]
        c["nouns found"] += bool(es); c["noun entries found"] += len(places) * bool(es)
        forms = not es and any(M.compatible(lemma, f.value) for x in m.verbs(root) for k in ("masdar", "sifa") for f in x.of(k)) if root else False
        c["nouns found only as a masdar or sifa of their verb"] += forms
        for k in ("gender", "plural", "maqsur_mamdud", "diptote"):
            c[f"nouns with {k}"] += any(x.of(k) for x in es)
    for (root, lemma, plural), places in plurals.items():
        c["plurals"] += 1
        es = [x for x in m.words("noun", lemma) if not x.root or not root or any(same_root(root, r) for r in x.root.split("|"))]
        held = [f for x in es for f in x.of("plural")]
        ok = [f for f in held if M.compatible(plural, f.value)]
        c["plurals attested"] += bool(ok); c["plurals two voices give"] += any(f.confirmed for f in ok); c["plurals of a noun with none in the lexica"] += not held
        if held and not ok:
            differ("plural", root, lemma, plural, held, places)
    words = [("verb", k[0], k[1], v) for k, v in verbs.items()] + [("noun", k[0], k[1], v) for k, v in nouns.items()] + [("plural of " + k[1], k[0], k[2], v) for k, v in plurals.items()]
    for what, root, form, places in words:
        if fully(form):
            for r in m.lahn(form):
                diffs.append({"kind": "lahn", "root": root, "lemma": form, "shelf": what, "said": [r], "at": [x[0] for x in places], "gloss": places[0][1]["gloss"].get("en", "")})
    return dict(c), diffs


def report(figures, diffs, folder):
    """the differences as markdown, the quote of each witness taken from the rows"""
    quotes = collections.defaultdict(list)
    for name in ("verbs-a", "verbs-b", "nouns", "plurals-c", "lahn") if folder else ():
        for r in rows_of(folder, name):
            kv = facts_of(r, collections.Counter()) if name != "lahn" else None
            if kv:
                quotes[(CODE[r["book"]], r["page"], kv[0])].append((nfc(r["lemma"] or ""), kv[1], r["quote"]))

    def quote(f, w):
        fit = [q for lemma, value, q in quotes[(w.source.code, w.page, f.kind)]
               if M.compatible(lemma, f.lemma) and (value == f.value or f.kind in FORMS and M.compatible(value, f.value))]
        return f" «{fit[0]}»" if fit else ""

    titles = (("lahn", "Forms a lexicon forbids («do not say»)"), ("past", "Form I verbs whose past vowel the lexica do not know"), ("bab", "Paradigms whose bāb no lexicon gives"),
              ("plural", "Plurals the lexica do not print under the word (they print others)"))
    out = ["# The shelf's glossaries against the lexica (v380-LEX) — for the coordinator; nothing was changed", "", *(f"- {k}: {v}" for k, v in figures.items()), ""]
    for kind, title in titles:
        ds = sorted((d for d in diffs if d["kind"] == kind), key=lambda d: (-max(len(getattr(f, "voices", ())) for f in d["said"]), d["root"]))
        out += [f"## {title} — {len(ds)}", ""]
        for d in ds:
            shown = f"bāb {BAB_AR[d['shelf']]}" if kind == "bab" else d["shelf"]
            out.append(f"- **{d['lemma']}** ({d['root']}; {d['gloss'][:60]}) — shelf: {shown} · {', '.join(d['at'][:4])}{f' +{len(d_at) - 4}' if len(d_at := d['at']) > 4 else ''}")
            for f in d["said"]:
                if kind == "lahn":
                    out.append(f"  - say {f.say}, not {' / '.join(f.wrong)} [{f.type}] — {f.witness.cite} «{f.witness.quote}»"); continue
                value = f"{f.lemma} {BAB_AR[f.value]}" if f.kind == "bab" else f.value
                out.append(f"  - {value} — " + "; ".join(w.cite + (f" ({w.note})" if w.note else "") + quote(f, w) for w in f.witnesses if w.how != "inferred"))
        out.append("")
    return "\n".join(out)


def dump(data):
    return json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n"


def check():
    text = OUT.read_text(encoding="utf-8")
    data = json.loads(text)
    m = M.Mujam(data)
    bad = [n for n, ok in (("size", len(text.encode("utf-8")) < LIMIT), ("khilaf", khilaf(m) == data["khilaf"]), ("counts", counts(m) == data["counts"]),
                           ("spelling of the file", dump(data) == text)) if not ok]
    print("mujam380:", "FAIL " + ", ".join(bad) if bad else f"OK — {len(m.entries)} entries, {len(data['khilaf'])} khilaf, {len(text.encode('utf-8'))} bytes")
    return 1 if bad else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", nargs="?", choices=("build", "measure")); ap.add_argument("--rows"); ap.add_argument("--out"); ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    if a.check:
        return check()
    if a.cmd == "build":
        data = build(a.rows); text = dump(data)
        print(len(text.encode("utf-8")), "bytes;", data["counts"], data["left_out"], len(data["khilaf"]), "khilaf")
        if len(text.encode("utf-8")) >= LIMIT:
            print("too large, not written"); return 1
        OUT.write_text(text, encoding="utf-8")
        return 0
    if a.cmd == "measure":
        figures, diffs = measure(M.Mujam.load(OUT))
        for k, v in figures.items():
            print(f"{v:6d}  {k}")
        print(collections.Counter(d["kind"] for d in diffs))
        if a.out:
            pathlib.Path(a.out).write_text(report(figures, diffs, a.rows), encoding="utf-8")
        return 0
    ap.print_help(); return 2


if __name__ == "__main__":
    sys.exit(main())
