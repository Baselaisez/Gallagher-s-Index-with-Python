# -*- coding: utf-8 -*-
"""The Form-I bābs the MAIN sources attest, for the bāb model's training set (v371-E, the owner's source rule).

The bāb model (tools/ml/train_bab.py) learns from the 819 roots whose Form-I paradigm a package stores (morphology.json). Many more
Form-I verbs are attested in the shelf itself — the stories' vowelled text and the madrasa books' own pages — with BOTH their past and
their present vowelled. This tool reads them, by two roads, and writes content/models/bab_attested.json:

  pairs   — a past and its present cited side by side, as the ṣarf books cite a verb («نَصَرَ يَنْصُرُ»، «عَلِمَ يَعْلَمُ»): in the books' source
            texts (research/sources/*.txt — Marāḥ, al-Maqṣūd, the ʿIzzī sheets, Shudhūr, the Mughnī …) and in the packages' sentences;
  tokens  — a Form-I verb of the packages' glossaries (form «I», three radicals) whose tokens show the ʿayn vowel of the past AND of the
            present (the active voice: «فَعَلَ / فَعِلَ / فَعُلَ», «يَفْعُلُ / يَفْعِلُ / يَفْعَلُ» and the imperative «اُفْعُلْ / اِفْعِلْ / اِفْعَلْ»).

Every root is tagged by its road(s) and the places that attest it. A root whose votes disagree (two past vowels, two present vowels) is
left out and listed. The two vowels give the bāb (فَعَلَ يَفْعُلُ → nasara … فَعِلَ يَفْعِلُ → ḥasiba); a pair the six bābs do not hold is left
out. Roots the packages already label are NOT added (the model's held-out folds stay the 819 package roots); for them the tool reports
how often the attested bāb equals the package's — the road's own precision.

The source rule (owner, CLAUDE.md «Which source decides»): this file is MAIN-source data only. No outside library is read here.

  python3 tools/ml/bab_attest.py            → content/models/bab_attested.json (+ a report on stdout)
  python3 tools/ml/bab_attest.py --check    → exit 1 if the file would change (the corpus or this tool moved)
"""
import collections, glob, json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "tools/ml"))
import train_bab as TB   # noqa: E402

FATHA, DAMMA, KASRA, SUKUN, SHADDA = "َ", "ُ", "ِ", "ْ", "ّ"
DIAC = set("ًٌٍَُِّْٰ")
HAMZA = set("ءأإآؤئ")
VOW = {FATHA: "a", KASRA: "i", DAMMA: "u"}
BAB_OF = {("a", "u"): "nasara", ("a", "i"): "daraba", ("a", "a"): "fataha", ("i", "a"): "samia", ("u", "u"): "karuma", ("i", "i"): "hasiba"}
OUT = ROOT / "content/models/bab_attested.json"


def units(w):
    """the word as (letter, diacritics) units; tatweel and the dagger alif dropped"""
    w = re.sub("[ـ«»\"“”()\\[\\]،.:!؟؛,]", "", w or "")
    out = []
    for ch in w:
        if ch in DIAC:
            if out: out[-1][1] += ch
        elif "ء" <= ch <= "ي":
            out.append([ch, ""])
    return [(a, b) for a, b in out]


def same(a, b):
    return a == b or (a in HAMZA and b in HAMZA)


def vowel(d):
    vs = [VOW[c] for c in d if c in VOW]
    return vs[0] if len(vs) == 1 else None


def strip_clitics(u, present):
    """the readings with 0, 1 or 2 proclitics taken off (وَ، فَ; and لَ / سَ before a present)"""
    yield u
    k = 0
    while k < 2 and len(u) > k + 3:
        a, d = u[k]
        if a in "وف" and d == FATHA or (present and a in "لس" and d in (FATHA, KASRA)):
            k += 1; yield u[k:]
        else:
            break


def past_vowel(w, root):
    """the ʿayn vowel of an ACTIVE past of a sound / hamzated / defective / assimilated root: C1َ C2V C3 …"""
    c1, c2, c3 = root
    for u in strip_clitics(units(w), False):
        if len(u) < 3: continue
        (a1, d1), (a2, d2), (a3, d3) = u[0], u[1], u[2]
        if not (same(a1, c1) and same(a2, c2) and d1.replace(SHADDA, "") == FATHA): continue
        if c3 in "وي":   # defective: رَمَى / دَعَا (a, the alif), رَضِيَ / سَرُوَ (the vowel on C2 before the yāʾ / wāw)
            v = vowel(d2)
            if v == "a" and a3 in "اىي" and not d3: return "a"
            if v in ("i", "u") and same(a3, c3) or (v == "i" and a3 == "ي"): return v
            continue
        if not same(a3, c3) or SHADDA in d2: continue
        v = vowel(d2)
        if v: return v
    return None


def pres_vowel(w, root):
    """the ʿayn vowel of an ACTIVE present (prefix with the fatḥa) or of the imperative (اُفْعُلْ / اِفْعِلْ / اِفْعَلْ)"""
    c1, c2, c3 = root
    for u in strip_clitics(units(w), True):
        if len(u) < 3: continue
        a0, d0 = u[0]
        if a0 in "يتنأ" and d0 == FATHA:
            rest = u[1:]
            if c1 == "و" and len(rest) >= 2 and same(rest[0][0], c2) and not same(rest[0][0], "و"):   # assimilated: يَعِدُ — the wāw dropped
                v = vowel(rest[0][1]); return v if v else None
            if len(rest) < 3: continue
            (a1, d1), (a2, d2), (a3, d3) = rest[0], rest[1], rest[2]
            if not (same(a1, c1) and same(a2, c2) and SUKUN in d1): continue
            if c3 in "وي":   # يَرْمِي (i), يَدْعُو (u), يَرْضَى (a)
                v = vowel(d2)
                if v == "i" and a3 == "ي" or v == "u" and a3 == "و" or v == "a" and a3 in "اىي": return v
                continue
            if not same(a3, c3): continue
            v = vowel(d2)
            if v: return v
        elif a0 == "ا" and len(u) >= 4 and c1 not in "وي" and not same(c1, "ء"):   # the imperative: its hamza takes the ʿayn's vowel class
            (a1, d1), (a2, d2), (a3, d3) = u[1], u[2], u[3]
            if same(a1, c1) and SUKUN in d1 and same(a2, c2) and (same(a3, c3) or c3 in "وي") and SUKUN in (d3 or SUKUN):
                v = vowel(d2)
                if v and (v == "u") == (DAMMA in d0 or not d0): return v
    return None


END_PAST = re.compile(r"^(?:ت|تما|تم|تن|تنَّ|نا|ن|وا|ا|تا|تْ)?(?:ه|ها|هم|هما|هن|ك|كم|كما|كن|ني|نا)?$")
END_PRES = re.compile(r"^(?:ون|ين|ان|ن|ا|و)?(?:ه|ها|هم|هما|هن|ك|كم|كما|كن|ني|نا)?$")
SOUND = lambda c: c not in "اوىيآ"


def text_past(w):
    """a SURE active past in running text: C1َ C2V C3 + a verbal suffix («فَعَلْتُ»، «فَعِلُوا»، «فَعُلَتْ») — no noun ends so"""
    u = units(w)
    for k in (0, 1):
        if k and not (u and u[0][0] in "وف" and u[0][1] == FATHA): break
        v = u[k:]
        if len(v) < 4: continue
        (a1, d1), (a2, d2), (a3, d3) = v[0], v[1], v[2]
        if not (SOUND(a1) and SOUND(a2) and SOUND(a3)) or d1 != FATHA or SHADDA in d2 + d3: continue
        rest = "".join(x[0] for x in v[3:])
        if not ((SUKUN in d3 and rest[:1] in ("ت", "ن") or rest.startswith("وا") and DAMMA in d3 or rest.startswith("ت") and FATHA in d3 and SUKUN in v[3][1]) and END_PAST.match(rest)): continue
        pv = vowel(d2)
        if pv: return norm_root((a1, a2, a3)), pv
    return None


def text_past_weak(w):
    """a SURE past of a defective root with its suffix: «رَمَيْتُ»، «دَعَوْنَا» (the ʿayn's fatḥa before the wāw / yāʾ with sukūn), «رَضِيتُ»، «نَسِينَا» (its kasra
    before the yāʾ); of an assimilated root: «وَعَدْتُ» (C1 the wāw with the fatḥa) — read by text_past"""
    u = units(w)
    for k in (0, 1):
        if k and not (u and u[0][0] in "وف" and u[0][1] == FATHA): break
        v = u[k:]
        if len(v) < 4: continue
        (a1, d1), (a2, d2), (a3, d3) = v[0], v[1], v[2]
        if not (SOUND(a1) and SOUND(a2)) or d1 != FATHA or a3 not in "وي" or SHADDA in d2: continue
        rest = "".join(x[0] for x in v[3:])
        if not (rest[:1] in ("ت", "ن") and END_PAST.match(rest)): continue
        pv = vowel(d2)
        if pv == "a" and SUKUN in d3: return norm_root((a1, a2, a3)), "a"
        if pv == "i" and a3 == "ي" and FATHA not in d3 and KASRA not in d3 and DAMMA not in d3: return norm_root((a1, a2, a3)), "i"
    return None


def text_pres_weak(w):
    """a SURE present of a defective root, its last radical written and only an attached pronoun after it: «يَرْمِي»، «يَدْعُو»، «يَرْضَى»، «يَرْمِيهِ»"""
    u = units(w)
    for k in (0, 1):
        if k and not (u and u[0][0] in "وفلس" and u[0][1] in (FATHA, KASRA)): break
        v = u[k:]
        if len(v) < 4 or v[0][0] not in "يت" or v[0][1] != FATHA: continue
        (a1, d1), (a2, d2), (a3, d3) = v[1], v[2], v[3]
        if not (SOUND(a1) and SOUND(a2)) or SUKUN not in d1 or SHADDA in d2: continue
        rest = "".join(x[0] for x in v[4:])
        if not re.match(r"^(?:ه|ها|هم|هما|هن|ك|كم|كما|كن|ني|نا)?$", rest): continue
        qv = vowel(d2)
        if qv == "i" and a3 == "ي" and not (FATHA in d3 and not rest): return norm_root((a1, a2, "ي")), "i"
        if qv == "u" and a3 == "و": return norm_root((a1, a2, "و")), "u"
        if qv == "a" and a3 in "ىا" and not rest: return (norm_root((a1, a2, "ي")), "a")   # يَرْضَى، يَخْشَى — the yāʾ class (the wāw class has no «يَفْعَلُ» but «يَسْرُو»)
    return None


def text_pres(w):
    """a SURE active present in running text: يَ / تَ + C1ْ + C2V + C3 + an ending («يَنْصُرُ»، «تَعْلَمُونَ») — Form IV's «أَفْعَلَ» is never read as one"""
    u = units(w)
    for k in (0, 1):
        if k and not (u and u[0][0] in "وفلس" and u[0][1] in (FATHA, KASRA)): break
        v = u[k:]
        if len(v) < 4 or v[0][0] not in "يت" or v[0][1] != FATHA: continue
        (a1, d1), (a2, d2), (a3, d3) = v[1], v[2], v[3]
        if not (SOUND(a1) and SOUND(a2) and SOUND(a3)) or SUKUN not in d1 or SHADDA in d2 + d3: continue
        if not END_PRES.match("".join(x[0] for x in v[4:])): continue
        qv = vowel(d2)
        if qv: return norm_root((a1, a2, a3)), qv
    return None


def norm_root(r):
    return tuple("أ" if x in HAMZA else x for x in r)


def pair_root(w1, w2):
    """a past 3ms and its present 3ms side by side: «نَصَرَ يَنْصُرُ» → (root, past vowel, present vowel)"""
    u1, u2 = units(w1), units(w2)
    if len(u1) != 3 or len(u2) != 4: return None
    (a1, d1), (a2, d2), (a3, d3) = u1
    if a1 in "اوىي" or a2 in "اوىي" or a3 in "اوىي" or d1 != FATHA: return None
    if u2[0][0] != "ي" or u2[0][1] != FATHA: return None
    root = (a1, a2, a3)
    pv, qv = vowel(d2), pres_vowel(w2, root)
    if not pv or not qv or SHADDA in d2: return None
    if not (same(u2[1][0], a1) and same(u2[2][0], a2) and same(u2[3][0], a3)): return None
    return norm_root(root), pv, qv


def sentences():
    for cp in sorted((ROOT / "content/samples").glob("*/chapters/*.json")):
        pkg = cp.parent.parent.name
        try: ch = json.loads(cp.read_text(encoding="utf-8"))
        except Exception: continue
        for sn in ch.get("sentences", []):
            yield pkg, cp.stem, sn


def main_quiet():
    a = sys.argv; sys.argv = [a[0]]
    try:
        import io, contextlib
        with contextlib.redirect_stdout(io.StringIO()): main()
    finally: sys.argv = a


def main():
    pkg_rows = TB.load(); known = {norm_root(r[0]): r[1] for r in pkg_rows}
    votes = collections.defaultdict(lambda: {"past": collections.Counter(), "pres": collections.Counter(), "src": collections.Counter(), "at": []})
    # road 1 — the packages' Form-I glossary verbs, by their tokens
    gl = {}
    for gp in sorted((ROOT / "content/samples").glob("*/glossary.json")):
        try: gl[gp.parent.name] = json.loads(gp.read_text(encoding="utf-8"))["entries"]
        except Exception: pass
    for pkg, chn, sn in sentences():
        toks = sn.get("tokens", [])
        for ti, t in enumerate(toks):
            e = gl.get(pkg, {}).get(t.get("lex") or "")
            if not e or t.get("lahn") or e.get("pos") != "verb" or e.get("form") != "I": continue
            root = tuple((e.get("root") or "").split())
            if len(root) != 3 or root[1] in "وي" and root[2] not in "وي" or root[1] == root[2]: continue   # hollow and geminate: their vowels hide
            w = (t.get("surface") or {}).get("full") or ""
            r = norm_root(root); pv = past_vowel(w, root); qv = None if pv else pres_vowel(w, root)
            if pv: votes[r]["past"][pv] += 1; votes[r]["src"]["tokens"] += 1; votes[r]["at"].append(f"{pkg}:{chn}:{sn.get('id')}:{ti + 1} {w}")
            if qv: votes[r]["pres"][qv] += 1; votes[r]["src"]["tokens"] += 1; votes[r]["at"].append(f"{pkg}:{chn}:{sn.get('id')}:{ti + 1} {w}")
        # road 2a — a past and its present cited side by side in a sentence
        ws = [(t.get("surface") or {}).get("full") or "" for t in toks]
        for k in range(len(ws) - 1):
            p = pair_root(ws[k], ws[k + 1])
            if p: r, pv, qv = p; votes[r]["past"][pv] += 1; votes[r]["pres"][qv] += 1; votes[r]["src"]["pairs"] += 1; votes[r]["at"].append(f"{pkg}:{chn}:{sn.get('id')} {ws[k]} {ws[k + 1]}")
    # road 2b — the books' source texts
    for sp in sorted((ROOT / "research/sources").glob("*.txt")):
        txt = sp.read_text(encoding="utf-8", errors="ignore")
        ws = re.findall(r"[ء-يً-ْٰ]+", txt)
        for k in range(len(ws) - 1):
            p = pair_root(ws[k], ws[k + 1])
            if p: r, pv, qv = p; votes[r]["past"][pv] += 1; votes[r]["pres"][qv] += 1; votes[r]["src"]["pairs"] += 1; votes[r]["at"].append(f"{sp.name} {ws[k]} {ws[k + 1]}")
    # road 3 — the sure past and present forms of running text (the books' pages and the stories), sound and hamzated roots
    def text_votes(ws, where):
        for w in ws:
            a = text_past(w) or text_past_weak(w)
            if a: r, pv = a; votes[r]["past"][pv] += 1; votes[r]["src"]["text"] += 1; votes[r]["at"].append(f"{where} {w}"); continue
            b = text_pres(w) or text_pres_weak(w)
            if b: r, qv = b; votes[r]["pres"][qv] += 1; votes[r]["src"]["text"] += 1; votes[r]["at"].append(f"{where} {w}")
    for pkg, chn, sn in sentences():
        text_votes([(t.get("surface") or {}).get("full") or "" for t in sn.get("tokens", []) if not (gl.get(pkg, {}).get(t.get("lex") or "") or {}).get("pos") in ("noun", "propn", "adj")], f"{pkg}:{chn}:{sn.get('id')}")
    for sp in sorted((ROOT / "research/sources").glob("*.txt")):
        text_votes(re.findall(r"[\u0621-\u064a\u064b-\u0652\u0670]+", sp.read_text(encoding="utf-8", errors="ignore")), sp.name)
    added, ambiguous, odd, agree, disagree = [], [], [], 0, []; agreeMaj = collections.Counter(); byCls = collections.defaultdict(collections.Counter)
    for r, v in sorted(votes.items()):
        if not v["past"] or not v["pres"]: continue
        def side(c):   # one vowel, or one that holds at least four in five of at least three votes (a stray passive, plural or misprint outvoted)
            (top, k), = c.most_common(1); return top if len(c) == 1 or (k >= 3 and k >= 0.8 * sum(c.values())) else None
        pv, qv = side(v["past"]), side(v["pres"])
        if not pv or not qv: ambiguous.append({"root": " ".join(r), "past": dict(v["past"]), "pres": dict(v["pres"]), "at": v["at"][:6]}); continue
        if len(v["past"]) > 1 or len(v["pres"]) > 1: v["src"]["majority"] += 1
        bab = BAB_OF.get((pv, qv))
        if not bab: odd.append({"root": " ".join(r), "past": dict(v["past"]), "pres": dict(v["pres"]), "at": v["at"][:4]}); continue
        if r in known:
            cls = "defective" if r[2] in "وي" else "assimilated" if r[0] in "وي" else "hamzated" if "أ" in r else "sound"; byCls[cls][known[r] == bab] += 1
            if known[r] == bab: agree += 1; agreeMaj[bool(v["src"].get("majority"))] += 1
            else: disagree.append({"root": " ".join(r), "package": known[r], "attested": bab, "majority": bool(v["src"].get("majority")), "at": v["at"][:4]})
            continue
        added.append({"root": " ".join(r), "bab": bab, "src": sorted(v["src"]), "n": sum(v["src"].values()), "at": v["at"][:3]})
    model = {"note": "Form-I bābs the shelf attests (the stories' tokens and the books' cited past–present pairs) for roots no package paradigm labels — MAIN-source training rows for the bāb model (tools/ml/bab_attest.py; the source rule: no outside library)",
             "roots": len(added), "bySrc": dict(collections.Counter("+".join(a["src"]) for a in added)), "byBab": dict(collections.Counter(a["bab"] for a in added)),
             "precisionOnPackageRoots": {"agree": agree, "disagree": len(disagree), "agreeByMajority": agreeMaj[True], "disagreeByMajority": sum(1 for d in disagree if d["majority"]), "byClass": {k: {"agree": v[True], "disagree": v[False]} for k, v in sorted(byCls.items())}}, "rows": added, "ambiguous": ambiguous, "unknownPair": odd, "disagreeWithPackage": disagree}
    text = json.dumps(model, ensure_ascii=False, indent=1)
    if "--check" in sys.argv:
        was = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
        if was != text: print("DRIFT: bab_attested.json would change — run python3 tools/ml/bab_attest.py, then the refit chain"); sys.exit(1)
        print("bab_attested.json unchanged"); return
    OUT.write_text(text, encoding="utf-8")
    print(f"attested roots added: {len(added)} {model['bySrc']} {model['byBab']}; on the package roots: agree {agree}, disagree {len(disagree)}; ambiguous {len(ambiguous)}, unknown pair {len(odd)}")


if __name__ == "__main__":
    main()
