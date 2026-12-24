#!/usr/bin/env python3
"""The verb index's two interpreters, word by word (v380-OOP).

``RootFinder.fromCorpus`` (prototype/reader.html) against ``VerbIndex`` (qissa_core/core_grammar/sarf/corpus_index.py). The questions are
made HERE from the shelf, so that the twin can be asked them again with no page at hand; the page answers them once:

    python3 tools/verb_agree380.py --questions Q             the questions, one a line: word TAB expected tense TAB 1 behind a pronoun
    node tools/verb_page380.js Q OUT                         the page's answers (its head says how to ask it without a browser)
    python3 tools/verb_agree380.py OUT Q [--fixture F]       the comparison → JSON {verbs, questions, differ, beside, first, …}
    python3 tools/verb_agree380.py --hash                    the twin alone, against the fixture's hash over ALL answers (about a minute, 600 MB)

What is compared: the index entry for entry (lexeme, root, lemma, form, bāb, gloss, and the bare skeletons it is found by); the shelf's
weights by lexeme and by lemma; the verbs of two objects; the candidate spellings; every answer whole (which entry, which cell with every
field the page writes on it, the refused passive); builtShadow168. The order rule is taken from the page's own head line: a page with
v378-FIX is held against ``MostRecitedFirst``, one without against ``ShelfOrder``.
"""
import hashlib, json, os, re, resource, sys, time

APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, APP)
sys.path.insert(0, os.path.join(APP, "tools"))
FIXTURE = os.path.join(APP, "qissa_core", "tests", "fixtures", "verb_page380.json")
_TAIL = re.compile("[\u064b-\u0652]+$")
_PRON = re.compile("^(.{2,}?)(هما|كما|هم|هن|كم|كن|ها|نا|ني|ه|ك|ي)$")
#: the words the page's own comments argue about, one for each branch of the walk
BATTERY = ("سَلْ دَعَا وَدَعَا وَدَعَاهَا وَعَدَ فَوَعَدَهُمْ وَعَدَا عَدَا أَرَى أَعْطِنَا أَذْهَبَ أَذْهَبْ اسْمُ وَاسْمُ اسْمُهُ اسم ربك وربك رَبَكَ فاربكوا عمي أعاده أعاد يعطاه "
           "ركب رَكِبَ نور مر سافر انطلق نُجِدْ نُجْدِدْ بِبَاءِ بِأَحْمَدَ حَيًّا حَيٌّ هذين هذان وهذين فيه فيها فيما في وفى يدعون أول للأسد أسد ندم قيل قِيلُ طَلَبُ طَلَبَ "
           "تَقْرِنَّ لَيَقُولُنَّ أُخْرِجْنَا أُبْدِلَتْ أُبْدِلَا أُبْدِلُوا أُعِدَّتْ مُدَّتْ دُعُوا بُلِّغْتَهَا نُشِرْنَ قُدِرَا أَضَعِ يَضَعِ تُشَبَّهَ يُضَمُّ وَدَّ وَدُّوا وَاخْشَوْنِ تَخْشَوُا جَاؤُوا "
           "رَآهُ آخُذُ يَطَّيَّرُ تَذَّكَّرُونَ فَلْيَدْعُ لْيَضْرِبْ أَتَاكَا وَأْمُرْ فَأْتُوا وَارْفِقْ ضَرَبْتُمُوهُ رَوَاهُ رَأَوْهُ يُكَذِّبُوكَ أَخُوكَ خُذُوهُ صَلُّوا غَفَلْ نَقِيُّ نَقِي لِأُمَّتِهِ سعيه نفيه نفى سعى").split()


def words_of(sts):
    """Every written word of the shelf in its order, each once: whole, plain and bare, and the forms of its segments."""
    W = {}
    for st in sts:
        if st["id"].lower().startswith("kanal"):
            continue
        for ch in st["chapters"]:
            for sen in ch["sentences"]:
                for tok in sen.get("tokens") or []:
                    s = tok["s"]
                    for v in (s.values() if isinstance(s, dict) else (s,)):
                        W.setdefault(v)
                    for g in tok.get("segments") or []:
                        W.setdefault(g.get("form"))
    return [w for w in W if isinstance(w, str) and w and "\t" not in w and "\n" not in w]


def questions(sts):
    """[(word, expected tense or "", behind a pronoun)] — deterministic: the same shelf, the same list."""
    from qissa_core.core_grammar.nahw.text import strip_ar
    Q, W = {}, words_of(sts)

    def ask(w, prefer="", pron=False):
        if w:
            Q.setdefault((w, prefer, pron))

    for w in BATTERY:
        for t in ("", "mazi", "mudari", "amr"):
            ask(w, t)
        ask(w, "", True)
    for i, w in enumerate(W):
        ask(w)
        if i % 4 == 0:
            ask(w, ("mudari", "mazi", "mudari", "amr")[i // 4 % 4])
        m = _PRON.match(strip_ar(w))
        if m:
            ask(m.group(1), "", True)
            ask(m.group(1))
        if i % 9 == 0:
            b, s = strip_ar(w), _TAIL.sub("", w)
            for x in ("وَ" + w, "فَ" + w, "لِ" + w, "و" + b, "ف" + b, s, s + "ُ", s + "ِ", s + "َهُ", b + "ها", b + "وا"):
                ask(x)
    cells = {}
    for st in sts:
        for m in (st.get("morph") or {}).values():
            for k in ("amr", "mazi", "mudari"):
                for f in m.get(k) or []:
                    cells.setdefault(f)
            for k in ("mansub", "majzum", "majzum2", "majhulMazi", "majhulMudari"):
                if isinstance(m.get(k), str):
                    cells.setdefault(m[k])
    for i, f in enumerate(c for c in cells if isinstance(c, str) and c):
        if i % 6 == 0:
            ask(f)
            ask(strip_ar(f))
        if i % 24 == 0:
            ask(f, "mudari")
            ask(f, "mazi")
    return list(Q)


def order_of(head):
    """The order rule the page has, by its own head line."""
    from qissa_core.core_grammar.sarf.corpus_index import MostRecitedFirst, ShelfOrder
    on = [bool(head.get(k)) for k in ("order378", "cells378", "gloss378")]
    if any(on) != all(on):
        raise SystemExit("the page has only a part of v378-FIX: " + json.dumps(head))
    return MostRecitedFirst() if all(on) else ShelfOrder()


def index_of(sts, order):
    from qissa_core.core_grammar.nahw.istilah import Istilah
    from qissa_core.core_grammar.nahw.noun_lexicon import NounLexicon
    from qissa_core.core_grammar.sarf.corpus_index import VerbIndex
    return VerbIndex.from_stories(sts, NounLexicon.from_stories(sts, Istilah.load()), order)


class Places:
    """An answer as the page's script writes it: [the first entry of the index that says the same of itself, the cell, the refused passive]."""

    def __init__(self, ix):
        self.of, first = {}, {}
        for i, e in enumerate(ix.entries):
            self.of[id(e)] = first.setdefault((e.lemma, e.root, id(e.gloss), e.bab, e.form), i)

    def say(self, hit):
        return None if hit is None else [self.of[id(hit.entry)], hit.cell.as_page(), 1 if hit.refused_passive else 0]


def canon(answer):
    return json.dumps(answer, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def fnv(s):
    x = 2166136261
    for ch in s:
        x = ((x ^ ord(ch)) * 16777619) & 0xFFFFFFFF
    return x


def read(path):
    """The page's answers: {letter: [JSON, …]} by the first letter of the line."""
    out = {k: [] for k in "HIFLDACS"}
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            if line[:1] in out and line[1:2] in "[{n\"":
                out[line[0]].append(json.loads(line[1:]))
    return out


#: the rarer roads of an answer, each kept in the unit tests' record
ROADS = ("also", "derived", "amrTwin", "waqf", "twin", "itlaq", "itlaqAlt", "gov")


def compare(out_path, q_path, fixture=None, first_n=12):
    from noun_agree373 import stories
    from qissa_core.core_grammar.sarf.written_word import WrittenWord
    page, t0 = read(out_path), time.time()
    head = page["H"][0]
    with open(q_path, encoding="utf-8") as fh:
        qs = [ln.rstrip("\n").split("\t") for ln in fh if ln.strip("\n")]
    sts = stories()
    t1 = time.time()
    order = order_of(head)
    ix = index_of(sts, order)
    t2 = time.time()
    Z = {"order": order.name, "verbs": [head["verbs"], len(ix)], "questions": [len(page["A"]), len(qs)], "verb": 0, "none": 0, "page_err": 0, "differ": 0, "first": [], "beside": {}}

    def beside(what, pairs):
        n = [0, 0]
        for a, b in pairs:
            n[0] += 1
            if a != b:
                n[1] += 1
                if n[1] <= 4:
                    Z["first"].append({"what": what, "page": a, "py": b})
        Z["beside"][what] = n

    def skel(e):
        b = e.paradigm.skeletons()
        return [len(b), fnv("|".join(b))]

    beside("index", zip(page["I"], ([e.lex, e.root, e.lemma, e.form, e.bab, e.gloss] + skel(e) for e in ix.entries)))
    beside("weight by lexeme", [(dict(page["F"][0]), ix.weight.lexemes)])
    beside("weight by lemma", [(dict(page["L"][0]), ix.weight.lemmas)])
    beside("verbs of two objects", [(page["D"][0], [i for i, e in enumerate(ix.entries) if ix.takes_two_objects(e)])])
    beside("spellings", ((c, list(WrittenWord(w).spellings)) for w, c in page["C"]))
    pl, H, fix, roads, tenses = Places(ix), hashlib.sha256(), [], {}, {}
    beside("refused past", ((s, pl.say(ix.refused_past(w))) for w, s in page["S"]))
    t3 = time.time()
    for n, ((w, prefer, pron), a) in enumerate(zip(qs, page["A"])):
        if a == "err":
            Z["page_err"] += 1
            continue
        hit = ix.lookup(w, prefer or None, pron == "1")
        mine = pl.say(hit)
        Z["none" if a is None else "verb"] += 1
        if a is not None:
            tenses[a[1]["tense"]] = tenses.get(a[1]["tense"], 0) + 1
        H.update((canon(a) + "\n").encode())
        if mine != a:
            Z["differ"] += 1
            if Z["differ"] <= first_n:
                Z["first"].append({"q": [w, prefer, pron], "page": [ix.entries[a[0]].lex] + a[1:] if a else a, "py": [hit.entry.lex] + mine[1:] if hit else None})
        mine_roads = [r for r in ROADS if a and r in a[1]] + (["ref378"] if a and a[2] else []) + (["expected"] if prefer else []) + (["pronoun"] if pron == "1" else [])
        if fixture and (n % 400 == 0 or w in BATTERY and not prefer or any(roads.get(r, 0) < 40 for r in mine_roads)):
            for r in mine_roads:
                roads[r] = roads.get(r, 0) + 1
            fix.append([w, prefer, int(pron), None if a is None else [ix.entries[a[0]].lex] + a[1:]])
    Z.update(tenses=tenses, sha256=H.hexdigest(), seconds={"stories": round(t1 - t0, 1), "index and nouns": round(t2 - t1, 1), "beside": round(t3 - t2, 1), "answers": round(time.time() - t3, 1)},
             peak_mb=round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024))
    if fixture:
        with open(fixture, "w", encoding="utf-8") as fh:
            fh.write('{"head":%s,"questions":%d,"sha256":"%s","roads":%s,"answers":[\n' % (canon(head), len(qs), Z["sha256"], canon(roads)))
            fh.write(",\n".join(canon(x) for x in fix) + "\n]}\n")
        Z["fixture"] = len(fix)
    print(json.dumps(Z, ensure_ascii=False))
    good = Z["differ"] == 0 and Z["page_err"] == 0 and not any(b for _, b in Z["beside"].values()) and Z["verbs"][0] == Z["verbs"][1] and Z["questions"][0] == Z["questions"][1]
    return 0 if good else 1


def rehash():
    """The twin alone on every question of the shelf, against the hash of the page's answers in the unit tests' record."""
    from noun_agree373 import stories
    with open(FIXTURE, encoding="utf-8") as fh:
        rec = json.load(fh)
    sts = stories()
    ix = index_of(sts, order_of(rec["head"]))
    pl, H, qs = Places(ix), hashlib.sha256(), questions(sts)
    for w, prefer, pron in qs:
        H.update((canon(pl.say(ix.lookup(w, prefer or None, pron))) + "\n").encode())
    same = H.hexdigest() == rec["sha256"] and len(qs) == rec["questions"]
    print(json.dumps({"questions": [rec["questions"], len(qs)], "same": same}))
    return 0 if same else 1


def main(argv):
    if argv[1:2] == ["--questions"]:
        from noun_agree373 import stories
        qs = questions(stories())
        with open(argv[2], "w", encoding="utf-8") as fh:
            fh.write("".join("%s\t%s\t%d\n" % (w, p, r) for w, p, r in qs))
        print(json.dumps({"questions": len(qs)}))
        return 0
    if argv[1:2] == ["--hash"]:
        return rehash()
    return compare(argv[1], argv[2], argv[argv.index("--fixture") + 1] if "--fixture" in argv else None)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
