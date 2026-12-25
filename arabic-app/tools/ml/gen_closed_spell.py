# -*- coding: utf-8 -*-
"""The CLOSED-CLASS SPELLING TABLE — how the shelf itself writes its particles, pronouns and their fused forms («وَهُوَ», «ذٰلِكَ»,
«وَقَدْ», «لِأَنَّهُ», «فَلَمَّا» …), counted off every authored token. A typed, unvowelled word of the closed class has ONE spelling in
nearly every case; the vowelling engine used to rebuild these words from the open lexicon and got «ذُلّكَ» (ذُلّ + كَ), «وَقَدَّ», «كُمَا»,
«وهو» (left bare): 4,933 of its 25,343 full-vowel misses on the shelf (v368-ML). The table is the corpus's own majority, nothing composed:

  an entry  bare letters → spelling[|other spelling …]   (and  ~letters-without-hamza → the entry's key, where only one shelf form folds to them)   exists when the form stands ≥ MIN times, ≥ CLS of them tagged part / prep / pron / conj / adv,
  and one spelling carries ≥ DOM of them — the dagger alif counted with the fatḥa (هٰذَا ~ هَذَا: one word, the shelf's majority is
  written), and a closing sukūn with the helping vowel it takes before a waṣl (مِنْ ~ مِنَ, قَدْ ~ قَدِ, هُمْ ~ هُمُ: the sukūn form is
  stored; Closed368 in reader.html writes the helping vowel where the next word opens on the article).

  python3 tools/ml/gen_closed_spell.py            → prints the table's line (the value of Closed368.T in prototype/reader.html)
  python3 tools/ml/gen_closed_spell.py --write    → rewrites that line in prototype/reader.html
  python3 tools/ml/gen_closed_spell.py --check    → exit 1 when an entry of the page's table is no longer the shelf's majority spelling
                                                    (new forms the shelf now has are reported, not failed: run --write to take them)
The forms with two live spellings (أَنْ / أَنَّ, إِنْ / إِنَّ, مِنْ / مَنْ, لَمَّا / لِمَا, أَمْ / أُمّ …) are NOT here: DabtEngine.preVowel reads them from the
words around them.
"""
import collections, json, pathlib, re, sys, unicodedata
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
READER = ROOT / "prototype/reader.html"
MIN, CLS, DOM = 4, 0.97, 0.85
CLOSED = {"part", "prep", "pron", "conj", "adv"}
MARK = re.compile("[ً-ْٰ]")
def bare(s): return MARK.sub("", s)

def tokens():
    pk = sorted(p for p in (ROOT / "content/samples").iterdir() if p.is_dir()) + [ROOT / "content/user-uploads/deeds-are-by-intentions"]
    for p in pk:
        for cf in sorted((p / "chapters").glob("*.json")):
            for sen in json.loads(cf.read_text(encoding="utf-8")).get("sentences", []):
                for t in sen.get("tokens", []):
                    yield t.get("pos") or "", unicodedata.normalize("NFC", re.sub("[«»،.:!؟؛*\"]", "", (t.get("surface") or {}).get("full") or ""))

def table():
    pos_of = collections.defaultdict(collections.Counter); forms = collections.defaultdict(collections.Counter)
    for pos, w in tokens():
        if not w or "ـ" in w or not MARK.search(w) or re.search("[^ء-ْٰ]", w): continue
        b = bare(w); pos_of[b][pos] += 1; forms[b][w] += 1
    out = {}
    for b, c in forms.items():
        tot = sum(c.values())
        if tot < MIN or sum(v for p, v in pos_of[b].items() if p in CLOSED) / tot < CLS: continue
        have = set(c)
        def canon(w):   # the waṣl twin and the dagger twin of one spelling
            w2 = w[:-1] + "ْ" if re.search("[ء-ي][َُِ]$", w) and (w[:-1] + "ْ") in have else w
            return w2.replace("َٰ", "ٰ").replace("ٰ", "َ")
        groups = collections.defaultdict(collections.Counter)
        for w, n in c.items():
            w2 = w[:-1] + "ْ" if re.search("[ء-ي][َُِ]$", w) and (w[:-1] + "ْ") in have else w
            groups[canon(w)][w2] += n
        key, g = max(groups.items(), key=lambda kv: sum(kv[1].values()))
        if sum(g.values()) / tot < DOM: continue
        # a second spelling the shelf really uses (≥ 2 tokens and ≥ 2 %) rides behind a bar: where the engine itself answers with it, it stands
        alts = [h.most_common(1)[0][0] for k2, h in sorted(groups.items(), key=lambda kv: -sum(kv[1].values())) if k2 != key and sum(h.values()) >= 2 and sum(h.values()) / tot >= 0.02]
        out[b] = "|".join([g.most_common(1)[0][0]] + alts)
    # a word typed WITHOUT its hamza (الى، اذا، لانه): the table form it can only be — «folded» letters that one shelf form (of any class,
    # ≥ 2 tokens) owns alone or by the share an entry needs (0.85); «اما» (أَمَّا / أَمَا / إِمَّا) and «ان» have several and are left to the engine
    fold = lambda b: re.sub("[أإآ]", "ا", b)
    owners = collections.defaultdict(dict)
    for b, c in forms.items():
        if sum(c.values()) >= 2: owners[fold(b)][b] = sum(c.values())
    for b in list(out):
        f = fold(b); tot = sum(owners[f].values())
        if f != b and f not in owners[f] and owners[f].get(b, 0) >= DOM * tot: out["~" + f] = b   # the one form, or the same share of the tokens an entry needs («الا»: إِلَّا against أَلَا)
    return dict(sorted(out.items()))

def line(t): return "  static T = " + json.dumps(t, ensure_ascii=False, separators=(",", ":")) + ";   /* GENERATED by tools/ml/gen_closed_spell.py — do not edit by hand */"

def page_table():
    for l in READER.open(encoding="utf-8"):
        if l.startswith("  static T = {") and "gen_closed_spell.py" in l:
            return json.loads(l[len("  static T = "):l.index(";   /* GENERATED")]), l
    return None, None

def main():
    t = table()
    if "--check" in sys.argv:
        was, _ = page_table()
        if was is None: print("no Closed368.T line in prototype/reader.html"); sys.exit(1)
        bad = {b: (s, t.get(b)) for b, s in was.items() if b in t and t[b] != s}
        gone = [b for b in was if b not in t]
        if bad:
            print("DRIFT: the shelf's majority spelling moved for " + ", ".join(f"{b}: page «{s}» shelf «{n}»" for b, (s, n) in bad.items()) + " — run `python3 tools/ml/gen_closed_spell.py --write`."); sys.exit(1)
        new = [b for b in t if b not in was]
        print(f"closed-class spellings unchanged — {len(was)} forms" + (f"; {len(new)} new forms on the shelf (take them with --write)" if new else "") + (f"; {len(gone)} no longer dominant (kept)" if gone else ""))
        return
    if "--write" in sys.argv:
        was, old = page_table()
        if old is None: print("no Closed368.T line in prototype/reader.html"); sys.exit(1)
        src = READER.read_text(encoding="utf-8"); assert src.count(old) == 1
        READER.write_text(src.replace(old, line(t) + "\n"), encoding="utf-8"); print(f"wrote {len(t)} forms into prototype/reader.html"); return
    print(line(t))

if __name__ == "__main__": main()
