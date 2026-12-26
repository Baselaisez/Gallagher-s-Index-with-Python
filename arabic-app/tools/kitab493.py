#!/usr/bin/env python3
"""(v493-KIT) How much of a text's running words does a beginner know? Counted for the first steps, for the small book, for the stories of level 1.

    python3 tools/kitab493.py --check           the book's rules (below) and the choice of the first story; prints each page's figure; exit 1 where one fails
    python3 tools/kitab493.py --count [FILE]    the stories of level 1 by the share of their running words the first steps teach (FILE: another first_steps.json)
    python3 tools/kitab493.py --words [N]       the words the stories of level 1 use most, and which of them the steps and the book teach
    python3 tools/kitab493.py --sheet           writes research/kitab493-hoca.md, the sheet for the hoca

A running word is one token of the text. It is KNOWN when its dictionary word (the vowelled lemma of the token's own part, not of a letter written onto it) was laid out with
its meaning in a step, in a step's closing line, or as a new word of a page. «all of it» asks more: the small words written onto it (وَ, فَ, بِ, an attached pronoun) were laid
out as well. The second figure is the one the book and the first story are held to. A name with a sense in brackets, لَا (النَّاهِيَة), is another word than لَا.

The book (content/kitab493.json), a page after each step:
  1  at least 90 % of a page's running words were taught before the page; the others are its new words, one or two, and stand under it;
  2  four to six lines; every surface has its meaning in English and Turkish and is built from its word by rule (article, ending, attached pronoun, persons of the past);
  3  nothing written onto a word is met before a step showed it, or before the page's own note does;
  4  no dagger alif, no vowel on a bare alif, no word of a verse or a ḥadīth question here: it is our own tale;
  5  the steps' own story (their closing lines) is the story of level 1 whose running words they teach best.
"""
import functools, json, re, sys, unicodedata
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import first_steps as FS  # noqa: E402
NEED, AIM = 90, 80
TAN = "\u064B\u064C\u064D"; V3 = {"u": "\u064F", "a": "\u064E", "i": "\u0650"}
norm = lambda s: re.sub("[\u064B-\u0650]$", "", s.replace("\u0670", "").replace("ـ", "").strip())
bare = lambda s: re.sub("[\u064B-\u0652\u0670ـ]", "", s)
words_of = lambda s: [re.sub("[^\u0621-\u0652\u0670]", "", w) for w in s.split()]


def small(seg): return seg["pos"], bare(seg["form"])
def parts(t, gl):
    """(the lemma of the token's own word, the small words written onto it)"""
    S = t.get("segments") or []
    if len(S) < 2: return norm(gl[t["lex"]]["lemma"]), []
    own = next((s for s in S if s["pos"] in ("noun", "verb")), None) or max(S, key=lambda s: len(bare(s["form"])))
    return norm(gl[own["lex"]]["lemma"]), [small(s) for s in S if s is not own]


@functools.lru_cache(maxsize=None)
def story(sid):
    p = ROOT / "content/samples" / sid; gl = json.loads((p / "glossary.json").read_text(encoding="utf-8"))["entries"]
    return [(ch, s["id"], [(*parts(t, gl), t["surface"]["full"]) for t in s["tokens"]]) for ch in sorted((p / "chapters").glob("*.json"), key=lambda f: int(re.sub(r"\D", "", f.stem) or 0)) for s in json.loads(ch.read_text(encoding="utf-8"))["sentences"]]


def level1():
    for m in sorted((ROOT / "content/samples").glob("*/manifest.json")):
        d = json.loads(m.read_text(encoding="utf-8"))
        if d.get("level") == 1: yield d["id"], d["title"]


def taught(D):
    """for each step what it lays out: {lemma: 2 asked in a question | 1 shown with its meaning}, the small words, and the closing words nobody explained"""
    W, F, V, LN, M = (D[k] for k in ("words", "forms", "verbs", "lines", "dem")); out, know, sm = [], {}, set()
    for s in D["steps"]:
        P = {f"${k}{i}": w for k, v in s["pool"].items() for i, w in enumerate(v)}; here = {}
        def put(ar, q): here[norm(ar)] = max(here.get(norm(ar), 0), q)
        for it in s["items"]:
            q = 1 if it["k"] in ("card", "see", "say") else 2
            for x, r in [(it.get("f") or it.get("w"), q)] + [((y[0] if isinstance(y, list) else y), 1) for y in it.get("x", [])]:
                if it.get("f"):
                    if not isinstance(x, str) or "." not in x: continue
                    f = F[re.sub(r"^\$\w+", lambda m: P[m[0]], x)]; b = f["b"]
                    if b in LN: put(V["dhahaba" if f["t"] == "vi" else LN[b]["v"]]["ar"], r); put(W[LN[b]["s"]]["ar"], r); put(W[LN[b]["o"]]["ar"], r)
                    else: put((W.get(b) or V[b])["ar"], r)
                    if f.get("p"): put(f["p"], r)
                    if f["t"] in FS.PRO: sm.add(("pron", bare(FS.PRO[f["t"]])))
                    if f["t"] == "d": put(f["ar"].split()[0], r)
                elif x in M: put(M[x]["ar"], r)
                else:
                    w = W[P.get(x, x)]; put(w["ar"], r)
                    if it.get("far") is not None: put(next(v["ar"] for v in M.values() if v["g"] == w["g"] and v["far"] == it["far"]), r)
        e = s["end"]; toks = next(t for ch, sid, t in story(e["st"]) if ch.stem.lstrip("0") == str(e["ch"]) and sid == e["sen"])[e["from"]:e["to"] + 1]; said = {bare(x["ar"]) for x in e["w"]}; dumb = []
        for l, a, full in toks:
            glossed = any(g in (bare(full), re.sub("^[وفب]", "", bare(full))) or bare(full).endswith(g) for g in said)
            if l not in know and l not in here and not glossed: dumb.append(full)
            put(l, 1); sm |= set(a)
        know.update({k: max(v, know.get(k, 0)) for k, v in here.items()}); out.append((s["id"], dict(know), set(sm), dumb))
    return out


def cover(toks, know, sm):
    n = len(toks); a = sum(l in know for l, _, _ in toks); b = sum(l in know and set(x) <= sm for l, x, _ in toks); q = sum(know.get(l, 0) == 2 for l, _, _ in toks)
    return {"n": n, "lemma": 100 * a / n, "all": 100 * b / n, "asked": 100 * q / n}


def ranking(D, book=None):
    _, know, sm, _ = taught(D)[-1]; know = dict(know)
    if book: know.update({norm(book["words"][k][0]): 2 for p in book["pages"] for k in p["new"] if norm(book["words"][k][0]) not in know})
    return sorted(((sid, ti, cover([t for _, _, s in story(sid) for t in s], know, sm)) for sid, ti in level1()), key=lambda x: -x[2]["all"])


# ---- the forms of the book, by rule
def surfaces(ar, noun):
    """every surface the book may give this word: {surface: the small words in it}"""
    w = norm(ar); out = {}; NP = {"ي": ("i", "ي"), "ك": ("u", "كَ"), "ه": ("a", "هُ")}
    if noun:
        for st in (w, w + "\u064Eة" if not w.endswith("ة") else None):
            if not st: continue
            al = ("ال" + st[0] + "\u0651" + st[1:]) if st[0] in FS.SUN else "الْ" + st
            for v in V3.values(): out[st + v] = out[al + v] = ()
            for t in TAN: out[st + (t + "ا" if t == "\u064B" and not st.endswith("ة") else t)] = ()
            if not st.endswith("ة"):
                for p, (v, f) in NP.items(): out[st + V3[v] + f] = (("pron", p),)
                out[st + V3["u"] + "هُ"] = (("pron", "ه"),)
    else:
        v = ar; out = {v: (), v + "تْ": (), v + "تِ": ()}
        if v[-1] == "\u064E": s = v[:-1] + "\u0652"; out |= {s + "تُ": (), s + "تَ": (), s + "تُكَ": (("pron", "ك"),)}
        if v == "أَرَادَ": out["أُرِيدُ"] = ()
    out = {unicodedata.normalize("NFC", k): x for k, x in out.items()}   # one order of a vowel and a shadda
    return {**out, **{"وَ" + k: (("conj", "و"), *x) for k, x in out.items()}}
VERBS = "jaa masha qala saha arada dahika samia dakhala kharaja taraka raa khafa kana dhahaba nama".split()
FIXED = "hadha dhalika hadhihi tilka ana anta man tahta fi ila min in thumma hal la ya jiddan kayfa".split()


def check(B=None, D=None):
    B = B or json.loads((ROOT / "content/kitab493.json").read_text(encoding="utf-8")); D = D or json.loads((ROOT / "content/first_steps.json").read_text(encoding="utf-8")); bad, rows = [], []; T = taught(D); W = B["words"]; mine, used, seen = {}, set(), set()
    sf = {k: {W[k][0]: (), "وَ" + W[k][0]: (("conj", "و"),)} if k in FIXED else surfaces(W[k][0], k not in VERBS) for k in W}
    bad += [f"{sid}: the closing line has «{x}», which nobody explained" for sid, _, _, dumb in T for x in dumb]
    if [p["step"] for p in B["pages"]] != [s["id"] for s in D["steps"]]: bad.append("a page for each step, in their order"); return B, D, bad, rows
    for f, (k, en, tr) in B["forms"].items():
        if f not in sf[k]: bad.append(f"«{f}» is no form of {W[k][0]}")
        if not (en and tr): bad.append(f"«{f}»: a meaning")
    for i, (p, (sid, know, sm, _)) in enumerate(zip(B["pages"], T)):
        at = f"page {i + 1}"; tk = []
        for l in p["lines"]:
            if not (l["en"] and l["tr"]): bad.append(f"{at}: a line without its English or Turkish")
            for f in words_of(l["ar"]):
                if f not in B["forms"]: bad.append(f"{at}: «{f}» has no meaning"); continue
                k = B["forms"][f][0]; used.add(k); seen.add(f); at2 = sf[k].get(f, ())
                tk.append((k, norm(W[k][0]), at2, f))
                if not set(at2) <= sm: bad.append(f"{at}: «{f}» has something written onto it that no step showed yet")
        dark = [k for k, l, _, _ in tk if l not in know and l not in mine]; pct = 100 * (len(tk) - len(dark)) / max(1, len(tk)); rows.append((i + 1, sid, len(tk), len(dark), pct, p["new"]))
        if pct < NEED: bad.append(f"{at}: {pct:.1f} % of its running words are known, {NEED} is the least")
        if set(dark) != set(p["new"]) or not 1 <= len(p["new"]) <= 2: bad.append(f"{at}: its new words are {sorted(set(dark))}, under it stand {p['new']}")
        if not 4 <= len(p["lines"]) <= 6: bad.append(f"{at}: four to six lines")
        if p.get("note") and not (p["note"]["en"] and p["note"]["tr"]): bad.append(f"{at}: its note")
        mine.update({norm(W[k][0]): 1 for k in p["new"]})
    t = json.dumps(B, ensure_ascii=False)
    if re.search("\u0670|ٱ|ا[\u064B-\u0652]", t.replace("\u064Bا", "")): bad.append("a dagger alif, a waṣla sign or a vowel on a bare alif")
    if set(W) != used: bad.append(f"words nobody reads: {sorted(set(W) - used)}")
    if set(B["forms"]) != seen: bad.append(f"forms nobody reads: {sorted(set(B['forms']) - seen)}")
    if B.get("review") != "pending-scholarly-review": bad.append("the hoca has not signed it: review must say so")
    R = ranking(D, B); tale = D["steps"][0]["end"]["st"]
    if R[0][0] != tale: bad.append(f"the steps tell «{tale}», but they prepare «{R[0][0]}» better ({R[0][2]['all']:.1f} %)")
    return B, D, bad, rows


def pages(rows): return "\n".join(f"  page {n}  {sid:<11} {k:>3} words, {d} new · {pct:5.1f} % known · {' '.join(new)}" for n, sid, k, d, pct, new in rows)


OPEN = """1. «بَيْتٌ» için temiz tek ev resmimiz yok; adımlarda iki evli bir sokak resmi duruyor. Yeter mi?
2. «إِنْ خَرَجْتَ سَرِيعًا، تَرَكْتُكَ» (7. sayfa): şart cümlesini, ilk hikâyenin «إِنْ تَرَكْتَنِي، خَدَمْتُكَ يَوْمًا» cümlesine hazırlık diye koyduk. Bu kadar erken mi? Sayfanın notu yeter mi?
3. «وَضَحِكَتِ النَّاقَةُ» (9. sayfa): sondaki تْ, ال önünde تِ oldu. Sayfanın notu bunu söylüyor: doğru ve yeterli mi?
4. «يَا مَلِكَ الْغَابَةِ», «يَا بَابُ», «يَا فَأْرُ»: seslenmenin iki hâli var, sayfada kaidesi söylenmiyor.
5. «وَأَنَا صَغِيرٌ جِدًّا» sözünü Türkçede «ben ise çok küçüğüm» diye çevirdik.
6. Adımlardan çıkan kelimeler: كِتَابٌ, حِمَارٌ, كَتَبَ, فَتَحَ. Yerlerine فَأْرٌ, بَيْتٌ, فَمٌ, خَرَجَ geldi. Eskileri öğrenmiş olan kartlarını olduğu gibi tutuyor.
7. Kitapta iʿrab satırı yok, yalnız anlam var. İmzalanırsa eklenebilir.
8. «رَأَى الْفَأْرُ الْأَسَدَ، وَرَأَى الْأَسَدُ الْفَأْرَ» (7. sayfa): fare o sırada hâlâ aslanın ağzında. Adımın cümlesini tekrar etsin diye böyle; masal içinde tabii mi?
"""


def sheet(B, D, rows):
    W, F = B["words"], B["forms"]; o = [f"# İlk Kitabım: «{B['title']['ar']}» ({B['title']['tr']})", "", "Hoca onayı bekliyor (`pending-scholarly-review`). Masalı biz yazdık; bir kitaptan alınmadı. Bu sayfayı `python3 tools/kitab493.py --sheet` yazar, elle değiştirilmez.", "", "Bakılacak olan: Arapça doğru ve tabii mi, her son hareke yerinde mi, anlamlar tutuyor mu, kelime sırası yeni başlayana uyar mı.", ""]
    for p, (n, sid, k, d, pct, _) in zip(B["pages"], rows):
        s = next(s for s in D["steps"] if s["id"] == sid); o += [f"## {n}. sayfa (adım: {s['tr']}; {k} kelime, %{pct:.1f} önceden öğretilmiş)", "", "| | Arapça | Türkçe | İngilizce | Doğru / düzeltme |", "|---|---|---|---|---|"] + [f"| {n}.{i} | {l['ar']} | {l['tr']} | {l['en']} | |" for i, l in enumerate(p["lines"], 1)]
        o += ["", "Yeni kelimeler: " + ", ".join(f"{W[x][0]} ({W[x][2]})" for x in p["new"]) + "."] + (["", "Sayfanın notu: " + p["note"]["tr"]] if p.get("note") else []) + [""]
    o += ["## Kelimeler ve sayfadaki hâlleri", "", "| Kelime | Türkçe | İngilizce | Metindeki hâlleri |", "|---|---|---|---|"] + [f"| {a} | {tr} | {en} | " + ", ".join(f"{f} «{x[2]}»" for f, x in F.items() if x[0] == k) + " |" for k, (a, en, tr) in W.items()]
    return "\n".join(o + ["", "## Hocaya sorular", "", OPEN])


if __name__ == "__main__":
    a = sys.argv[1:] or ["--check"]; D = json.loads(Path(a[1] if a[0] == "--count" and len(a) > 1 else ROOT / "content/first_steps.json").read_text(encoding="utf-8"))
    if a[0] == "--check":
        B, D, bad, rows = check(); print(pages(rows)); r = [x for x in ranking(D, B) if x[0] == D["steps"][0]["end"]["st"]][0][2]
        print(f"kitab493: first story {r['all']:.1f} % known with the small words, {r['lemma']:.1f} % by the word alone · {'; '.join(bad) if bad else 'ok'}"); sys.exit(1 if bad else 0)
    if a[0] == "--count":
        for nm, book in (("the steps alone", None), ("the steps and the book", json.loads((ROOT / "content/kitab493.json").read_text(encoding="utf-8")))):
            if len(a) > 1 and book: continue
            R = ranking(D, book); xs = sorted(x[2]["all"] for x in R); print(f"{nm}: {len(R)} stories, median {xs[len(xs) // 2]:.1f} %")
            for sid, ti, c in R[:8] + [x for x in R[8:] if x[0] in ("al-asad-wa-al-far", "al-ghurab-wa-jaruh", "al-ghurab-wa-al-jarra")]: print(f"  {c['all']:5.1f} % all of it · {c['lemma']:5.1f} % the word · {c['asked']:5.1f} % asked · {c['n']:>4} words  {sid}")
    if a[0] == "--words":
        from collections import Counter
        B = json.loads((ROOT / "content/kitab493.json").read_text(encoding="utf-8")); know = taught(D)[-1][1]; mine = {norm(B["words"][k][0]) for p in B["pages"] for k in p["new"]}; c, st = Counter(), Counter()
        for sid, _ in level1(): L = [t[0] for _, _, s in story(sid) for t in s]; c.update(L); st.update(set(L))
        for l, n in c.most_common(int(a[1]) if len(a) > 1 else 60): print(f"{n:>5} {st[l]:>3} stories  {l:<14} {'step' if l in know else 'book' if l in mine else ''}")
    if a[0] == "--sheet":
        B, D, bad, rows = check(); (ROOT / "research/kitab493-hoca.md").write_text(sheet(B, D, rows), encoding="utf-8"); print("research/kitab493-hoca.md · " + ("; ".join(bad) or "ok"))
