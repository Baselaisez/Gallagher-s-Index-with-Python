# -*- coding: utf-8 -*-
"""(v374-ML) THE LISTS OF THE SECOND TABLE'S GUARD (class Asma374 in second_prior374.js), from the shelf's authored tokens and the glossaries only.

  python3 tools/ml/asma374.py [--out FILE]      prints the counts, the size and the sha256; writes «static N = …; static F = …;»

N: the stems of the tokens and glossary entries marked «propn», with their flags: a = the same letters are also another word on the shelf (then
   it counts as a name only in a nasab: after ابن / بن / بنت / أبو / أبا / أبي / أم, or before بن / ابن / بنت); d = a proven diptote (an authored
   jarr with a fatḥa, or a glossary note, and never a tanwīn).
F: the fixed words: particles, prepositions, pronouns, conjunctions and the family of the Name, seen at least 5 times with ONE authored form and
   not also a glossary lemma of another part of speech.
No measuring set and no list of losses is read here. The comparison's own dress of a word is sinav.norm."""
import argparse, collections, glob, hashlib, json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "tools" / "ml"))
import sinav as X

PRO = [("و", "َ"), ("ف", "َ"), ("ب", "ِ"), ("ل", "ِ"), ("ك", "َ")]; letters = lambda s: len(re.sub("[^ء-ي]", "", s))


def split(w):
    """→ (the proclitics and the article as bare letters, the rest with its marks)"""
    n = X.norm(w); pre = ""
    for _ in range(2):
        for c, v in PRO:
            if n.startswith(c + v) and letters(n) > 3: n = n[2:]; pre += c; break
    m = re.match("اَ?ل", n)
    if m and letters(n) > 4: n = re.sub("^([ء-ي])ّ", "\\1", n[m.end():]); pre += "ال"
    return pre, n


def stem(n):
    if X.bare(n) == "عمرو": return re.sub("ر[ً-ْ]?(و)[ً-ْ]?$", "ر\\1", n)   # its case vowel sits before the wāw
    m = re.search("(ً)(ّ?)([اي]?)$", n)
    if m: return n[:m.start()] + m.group(2) + m.group(3)
    m = re.search("([ٌ-ِ])(ّ?)$", n); return n[:m.start()] + m.group(2) if m else n


def build():
    names, other = collections.defaultdict(set), collections.defaultdict(set); dip, tan = set(), set(); fixed = collections.defaultdict(collections.Counter)
    forms, lemma, raw = collections.defaultdict(set), set(), {}; first = lambda s: X.words(re.split("[(،,/]", s or "")[0])[:1]
    for f in sorted(glob.glob(str(ROOT / "content/samples/*/chapters/*.json"))):
        for s in json.loads(pathlib.Path(f).read_text(encoding="utf-8")).get("sentences", []):
            for t in s.get("tokens", []):
                if t.get("lahn"): continue   # (v491-STA) a mistake quoted on purpose is no form of the word
                W = X.words((t.get("surface") or {}).get("full") or "")
                if len(W) != 1: continue
                w = W[0]; pre, n = split(w); st = stem(n); b = X.bare(w); forms[b].add(X.norm(w))
                if t.get("pos") == "propn":
                    names[X.bare(st)].add(st); ir = X.bare((t.get("irab") or {}).get("ar") or "")
                    if re.search("[ًٌٍ]", n): tan.add(st)
                    elif n.endswith("َ") and "مجرور" in ir and "ال" not in pre: dip.add(st)
                else: other[X.bare(st)].add(st)
                if t.get("pos") in ("prep", "part", "pron", "conj") or re.search("الل[َّ]*ه|لل[َّ]*ه", b): fixed[b][X.norm(w)] += 1; raw.setdefault(b, X.nfc(w))
    for f in sorted(glob.glob(str(ROOT / "content/samples/*/glossary.json"))):
        for e in json.loads(pathlib.Path(f).read_text(encoding="utf-8")).values():
            if not isinstance(e, dict): continue
            if e.get("pos") == "propn":
                for w in first(e.get("lemma")):
                    st = stem(split(w)[1]); names[X.bare(st)].add(st)
                    if re.search("diptote|munsarif", json.dumps(e.get("gloss") or {})) and "triptote" not in json.dumps(e): dip.add(st)
            else:
                for k in ("lemma", "plural"):
                    for w in first(e.get(k)): st = stem(X.norm(w)); other[X.bare(st)].add(st)
            if e.get("pos") in ("noun", "verb", "adj"): lemma.update(X.bare(w) for w in first(e.get("lemma")))
    flag = lambda b, s: ("a" if other[b] - {s} else "") + ("d" if s in dip - tan else "")
    N = [(s + " " + flag(b, s)).strip() for b in sorted(names) for s in sorted(names[b])]
    F = [raw[b] for b, c in sorted(fixed.items()) if len(forms[b]) == 1 and len(c) == 1 and sum(c.values()) >= 5 and not lemma & {b, b[:-1] if b.endswith("ا") else b}]
    return N, F


if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("--out"); A = a.parse_args(); N, F = build(); out = 'static N = "%s"; static F = "%s";' % ("|".join(N), "|".join(F))
    if A.out: pathlib.Path(A.out).write_text(out, encoding="utf-8")
    print(len(N), "names,", len(F), "fixed words,", len(out.encode()), "bytes, sha256", hashlib.sha256(out.encode()).hexdigest())
