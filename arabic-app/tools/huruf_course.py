#!/usr/bin/env python3
"""v371-S — the Ḥurūf al-Maʿānī course: a lesson per particle, from Mughnī al-labīb's first part (al-mufradāt) and the shelf's own particle
data (al-Janā al-dānī's 97 rows, the Harfler page), with the engine's reading of each particle on the stories → content/rules/huruf_course.json.

    python3 tools/huruf_course.py                      # probe the shelf in the page (tools/huruf_course_probe.js), then build
    python3 tools/huruf_course.py --probe <file.json>  # reuse a probe run (the raw records are several MB: kept in scratch, not committed)

Nothing is typed that a file holds: Mughnī's lines are toc_mughni.json's (cut from research/sources/mughni-al-labib-src.txt, the e-text's
mechanical vowels as it has them), al-Janā's are toc_jana.json's, the senses' names are the concept table's (harf_concepts.json, ours, pending),
the story sentences, their translations and their authored iʿrāb lines are the packages'. OURS, marked pending-scholarly-review: the lesson set and
its order, the face → concept table below, and the short explanation of each particle (content/rules/huruf_course_text.json, en + tr).

What a lesson says about the ENGINE, per sense (concept): «reads» — on at least one story token the engine's own line (Murib.line on the sentence
as the story writes it, or WujuhEngine's face) and the AUTHORED line both name it; «meaning» — the concept table marks it «only the meaning
decides» and the engine does not name it; «silent» — the engine never names it on the shelf. Counts per particle: tokens, the engine names a
sense, it agrees with the author, it names another sense than the author (contra). «Kendini dene» asks only where the engine can prove the
answer: a token whose engine line and authored line name the SAME single sense, the other options being senses the engine also reads on the shelf."""
import json, os, re, subprocess, sys, unicodedata
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, "ledger"))
from mughni_join import concepts, PAIRS  # noqa: E402
OUT = os.path.join(ROOT, "content/rules/huruf_course.json")
TEXT = os.path.join(ROOT, "content/rules/huruf_course_text.json")
SCR = "/tmp/claude-0/-home-user-Gallagher-s-Index-with-Python/612c64cf-e6b9-547d-9c53-f32b7b6377b6/scratchpad/v371/s/w"
def H(s): return re.sub('[ً-ْٰـ]', '', unicodedata.normalize('NFC', s or '')).replace('أ', 'ا').replace('إ', 'ا').replace('آ', 'ا').replace('ٱ', 'ا').replace('ى', 'ي').replace('ة', 'ه')
# ── the lessons: Mughnī's entry, how the particle sits in a token. The 28 the owner named first (the letters Mughnī opens with), then the
#    most frequent on the shelf; ORDER = the shelf's count (measured by the probe), the named ones first.
W = lambda m, forms, **k: {"m": m, "how": "word", "forms": forms, **k}
CL = lambda m, letter, irab: {"m": m, "how": "clitic", "letter": letter, "irab": irab}
LESSONS = [CL("M1", "ا", "الهمزه"), W("M6", ["ان"], hamza="إ", shadda=False), W("M7", ["ان"], hamza="أ", shadda=False), W("M8", ["ان"], hamza="إ", shadda=True, pron=True),
           W("M9", ["ان"], hamza="أ", shadda=True, pron=True), {"m": "M11", "how": "al", "forms": []}, W("M19", ["الي"], pron=True), W("M23", ["اذ"], hamza="إ"),
           W("M25", ["اذا"], hamza="إ"), W("M29", ["بل"]), W("M34", ["ثم"], vowel="ُ"), W("M39", ["حتي"]), CL("M56", "ف", "الفاء"), W("M57", ["في"], pron=True),
           W("M58", ["قد"], vowel="َ"), W("M61", ["كي", "لكي", "كيلا", "لكيلا"]), CL("M70", "ل", "اللام"), W("M71", ["لا"]), W("M76", ["لم"], vowel="َ"), W("M78", ["لن"]),
           W("M81", ["لكن"], shadda=True, pron=True), W("M82", ["لكن"], shadda=False), W("M84", ["ما"]), W("M85", ["من"], vowel="ِ", pron=True), W("M86", ["من"], vowel="َ"),
           W("M95", ["هل"]), CL("M97", "و", "الواو"), W("M101", ["يا"])]
NAMED = [x["m"] for x in LESSONS]
EXTRA = [CL("M27", "ب", "الباء"), W("M48", ["علي"], pron=True), W("M15", ["او"], hamza="أ"), CL("M60", "ك", "الكاف"), W("M49", ["عن"], pron=True),
         W("M17", ["الا"], hamza="إ", shadda=True), W("M77", ["لما"], shadda=True), W("M13", ["اما"], hamza="أ", shadda=True), W("M73", ["لو"])]
# ── WujuhEngine's faces → our concepts (OURS, pending): the engine's own name is shown beside the concept's
FACE = {"in": {"shart": "shart", "nafiya": "nafy", "mukhaffafa": "mukhaffafa", "zaida": "zaida"},
        "an": {"masdariyya": "masdariyya", "mukhaffafa": "mukhaffafa", "tafsiriyya": "mufassira", "zaida": "zaida"},
        "law": {"imtina": "shart", "mustaqbal": "shart", "masdariyya": "masdariyya", "tamanni": "tamanni", "taqlil": "taqlil"},
        "idha": {"shartiyya": "shart", "mufajaa": "mufajaa"}, "idh": {"zarf": "zarf_madi", "mufajaa": "mufajaa", "talil": "sabab"},
        "lamma": {"hiniyya": "tawqit", "jazima": "nafy", "istithna": "illa"},
        "la": {"nafiya": "nafy", "nahiya": "nahy", "zaida": "zaida", "jins": "amila_inna", "atifa": "jam", "jawab": "jawab"},
        "lawla": {"imtinaWujud": "imtina", "ard": "ard", "tawbikh": "tandim", "nafy": "nafy"},
        "man": {"shart": "shart", "mawsul": "mawsul", "istifham": "istifham"},
        "ma": {"mawsula": "mawsul", "shartiyya": "shart", "istifham": "istifham", "taajjub": "taajjub", "nafiya": "nafy", "hijaziyya": "amila_laysa",
               "masdariyya": "masdariyya", "zarfiyya": "masdariyya", "kaffa": "kaffa", "zaida": "zaida"},
        "qad": {"tahqiq": "tahqiq", "tawaqqu": "tawaqqu", "taqrib": "taqrib", "taqlil": "taqlil", "taqlilQ": "taqlil", "takthir": "takthir", "ism": "hasb", "ismFil": "ism_fil"},
        "lakin": {"amila": "tawkid_nasb", "ibtida": "ibtidaiyya", "atifa": "jam"}, "bal": {"atf": "idrab", "ibtida": "ibtidaiyya"},
        "hatta": {"jarr": "intiha", "nasb": "ila_an", "atf": "jam", "ibtida": "ibtidaiyya"}, "amma": {"tafsil": "tafsil"},
        "waw": {"atf": "jam", "istinaf": "istinaf", "hal": "hal", "maiyya": "mafulmaah", "qasam": "qasam", "rubba": "rubb", "zaida": "zaida"},
        "ayy": {"nida": "nida", "istifham": "istifham", "shart": "shart", "mawsul": "mawsul", "tafsir": "mufassira"}}
# concepts the table has no row for (OURS, pending): لا of forbidding, the jazm of لم, the article's kinds
LOCAL = [["nahy", "طلب الترك|النهي|ناهيه", "forbidding (lā of nahy)", "nehiy (nâhiye lâ)", "ناهيه|نهي", 0, ""],
         ["jazm", "جزم", "jussive: it puts the verb in jazm", "cezm eder", "جزم", 0, ""]]
# the particle's own class, as an iʿrāb line names it (OURS): a preposition's «حرف جر», لَمْ's jazm …
PREP = ["jarr"]
CLASS = {"M19": PREP, "M48": PREP, "M49": PREP, "M57": PREP, "M85": PREP, "M27": PREP, "M60": PREP + ["tashbih"], "M70": PREP + ["amr", "sabab", "jawab"],
         "M76": ["nafy", "jazm"], "M78": ["nafy"], "M8": ["tawkid_nasb"], "M9": ["tawkid_nasb"], "M81": ["tawkid_nasb"], "M34": ["jam"], "M15": ["jam"],
         "M101": ["nida"], "M95": ["istifham"], "M17": ["illa"], "M13": ["tafsil"], "M56": ["jam", "rabita", "sabab", "istinaf"], "M1": ["istifham", "nida"],
         "M11": ["tarif", "mawsul", "zaida"], "M61": ["masdariyya", "sabab"], "M29": ["idrab"], "M58": ["tahqiq"]}
# an iʿrāb line says «عاطفة» as often as «حرف عطف»: the concept's letters are widened for READING lines only (OURS)
ALIAS = {"jam": "عطف|عاطف", "nafy": "نفي|نافي", "hal": "حال", "istinaf": "استئناف|مستانف"}
CLITIC_NAME = {"M97": "الواو", "M56": "الفاء", "M27": "الباء", "M70": "اللام", "M60": "الكاف", "M1": "الهمزه", "M11": "ال"}
def part(line, m):
    """the clause of an iʿrāb line that speaks of this particle"""
    h = H(line)
    if m in CLITIC_NAME and m != "M11":
        nm = CLITIC_NAME[m]; k = h.find(nm)
        if k < 0: return ""
        seg = h[k:]; nx = re.search(r"\sو(?!او)[ء-ي]", seg[len(nm):])   # «الْفَاءُ عَاطِفَةٌ وَلَمَّا ظَرْفٌ»: the next word's clause is not the clitic's
        z = min([x for x in (seg.find("،"), seg.find("؛"), seg.find("."), (nx.start() + len(nm)) if nx else -1) if x > 0] or [len(seg)]); return seg[:z]
    if m == "M11":
        k = h.find("«ال»"); return h[k:k + 40].split("،")[0] if k >= 0 else ""
    if re.match(r"^ال(واو|فاء|باء|لام|كاف|همزه)\s", h) and "،" in h: h = h[h.find("،") + 1:].strip()   # «الْفَاءُ وَاقِعَةٌ فِي جَوَابِ …، حَرْفُ تَوْكِيدٍ»: the clitic's clause is not the word's
    z = h.find("،"); return h[:z] if z > 0 else h
def main():
    t0 = json.load(open(os.path.join(ROOT, "content/rules/toc_mughni.json"), encoding="utf-8")); ME = {e["id"]: e for e in t0["entries"]}
    tj = json.load(open(os.path.join(ROOT, "content/rules/toc_jana.json"), encoding="utf-8")); JE = {e["id"]: e for e in tj["harfs"]}
    C, of = concepts(); C = [list(c) for c in C] + LOCAL
    for c in C:
        if c[0] in ALIAS: c[4] = ALIAS[c[0]]
    CI = {c[0]: c for c in C}; CRE = {c[0]: re.compile(c[4]) for c in C if c[4]}
    text = json.load(open(TEXT, encoding="utf-8"))
    L = LESSONS + EXTRA
    pf = next((sys.argv[i + 1] for i, a in enumerate(sys.argv) if a == "--probe"), None)
    if not pf:
        pf = os.path.join(SCR, "huruf_probe.json"); tf = os.path.join(SCR, "huruf_targets.json")
        json.dump({"lessons": L}, open(tf, "w", encoding="utf-8"), ensure_ascii=False)
        subprocess.run(["node", os.path.join(HERE, "huruf_course_probe.js"), tf, pf], check=True)
    recs, sens = [], {}
    for f in pf.split(","):   # several runs may be joined (a lesson re-probed alone replaces its records)
        P = json.load(open(f, encoding="utf-8")); ms = {r["m"] for r in P["recs"]}
        recs = [r for r in recs if r["m"] not in ms] + P["recs"]; sens.update(P["sens"])
    by = defaultdict(list)
    for r in recs: by[r["m"]].append(r)
    count = {m: len(v) for m, v in by.items()}
    units = []
    for spec in L:
        m = spec["m"]; e = ME[m]; jids = PAIRS.get(m, [])
        # the senses: Mughnī's own lists (kind «senses»), else al-Janā's
        ms = [(f'{m}.{r["k"]}.{it["n"]}', it) for r in e["enumerations"] if r["kind"] == "senses" for it in r["items"]]
        js = [(f'{j}.{k}.{it["n"]}', it) for j in jids for k, r in enumerate(JE[j]["enumerations"]) if r["kind"] == "senses" for it in r["items"]]
        cand = set()
        for _, it in ms + js:
            c = of(it["label"])
            if c: cand.add(c)
        key = None
        for r in by[m]:
            if r.get("f") and (spec["how"] == "word" or (m == "M97" and r["f"].startswith("waw:"))): key = r["f"].split(":")[0]; break
        if key and key in FACE: cand |= set(FACE[key].values())
        # concepts any line of this particle names on the shelf (engine or author), in the table's order
        seen_c = Counter()
        rows = []
        for r in by[m]:
            ep, ap = part(r["e"], m), part(r["a"], m)
            ec = set(c for c in CRE if CRE[c].search(ep)) if ep else set()
            ac = set(c for c in CRE if CRE[c].search(ap)) if ap else set()
            if r.get("f") and spec["how"] != "word" and not (m == "M97" and r["f"].startswith("waw:")): r = {**r, "f": None}   # a face of the HOST word (فَمَا's مَا) is not the clitic's
            if r.get("f"):
                k, f = r["f"].split(":", 1); mc = FACE.get(k, {}).get(f)
                if mc: ec = {mc}
                fa = r.get("fa")
                if fa: ac2 = {FACE.get(k, {}).get(x) for x in fa} - {None}; ac = ac2 or ac
            rows.append((r, ec, ac)); seen_c.update(ec | ac)
        order = [c[0] for c in C]
        # the lesson's sense set: the books' senses' concepts, the engine's faces for the word, and the particle's own class (CLASS) — never a
        # concept that only some other word's clause on the same line happens to name
        cand |= set(CLASS.get(m, []))
        use = [c for c in order if c in cand]
        S = {c: {"auth": 0, "eng": 0, "both": 0, "contra": 0, "ex": []} for c in use}
        stat = Counter()
        for r, ec, ac in rows:
            ec &= set(use); ac &= set(use); stat["tokens"] += 1
            if r["e"] or r.get("f"): stat["read"] += 1
            if ec: stat["eng"] += 1
            for c in ac: S[c]["auth"] += 1
            for c in ec: S[c]["eng"] += 1
            if ec and ac:
                if ec & ac:
                    stat["agree"] += 1
                    for c in ec & ac: S[c]["both"] += 1; S[c]["ex"].append(r)
                else:
                    stat["contra"] += 1
                    for c in ac: S[c]["contra"] += 1
        def pick(lst, n):
            out, st = [], set()
            for r in sorted(lst, key=lambda r: (sens[r["k"].rsplit(":", 1)[0]]["n"], r["k"])):
                sk = r["k"].split(":")[0]
                if sk in st or sens[r["k"].rsplit(":", 1)[0]]["n"] > 22: continue
                st.add(sk); out.append(r)
                if len(out) >= n: break
            return out
        senses = []
        for c in use:
            x = S[c]; cc = CI[c]
            eng = "reads" if x["both"] else ("meaning" if cc[5] == 1 else "silent")
            senses.append({"c": c, "en": cc[2], "tr": cc[3], "eng": eng, "auth": x["auth"], "engn": x["eng"], "both": x["both"], "contra": x["contra"],
                           "m": [i for i, it in ms if of(it["label"]) == c], "j": [i for i, it in js if of(it["label"]) == c],
                           "ex": [{"k": r["k"], "w": r["w"], "a": r["a"][:240], **({"f": r["f"]} if r.get("f") else {"e": r["e"][:200]})} for r in pick(x["ex"], 3)]})
        readable = [s["c"] for s in senses if s["eng"] == "reads"]
        quiz = []
        if len(readable) >= 2:
            pool = [r for r, ec, ac in rows if len(ec & set(use)) == 1 and (ec & set(use)) == (ac & set(use)) and next(iter(ec)) in readable]
            # one question per readable sense in turn, short sentences, distinct sentences
            got, used = [], set()
            per = {c: pick([r for r, ec, ac in rows if r in pool and c in ec], 4) for c in readable}
            for k in range(4):
                for c in readable:
                    if len(per[c]) > k and per[c][k]["k"].rsplit(":", 1)[0] not in used:
                        r = per[c][k]; used.add(r["k"].rsplit(":", 1)[0]); got.append({"k": r["k"], "w": r["w"], "key": c, "a": r["a"][:240], "opts": [o for o in readable if o != c][:3], **({"f": r["f"]} if r.get("f") else {"e": r["e"][:200]})})
            quiz = got[:10]
        mi = [{"id": i, "label": it["label"], "line": it["line"], "p": it["printed"], **({"sh": {"ar": it["shahid"]["ar"], "kind": it["shahid"]["kind"], "p": it["shahid"]["printed"]}} if it.get("shahid") else {})} for i, it in ms]
        ji = [{"id": i, "label": it["label"], "line": it["line"], "p": it["printed"]} for i, it in js]
        tx = text.get(m) or {}
        units.append({"m": m, "named": m in NAMED, "form": e.get("form_v") or e["form"], "title": e["title"], "pages": e["printed"], "head": e["head"], "j": jids,
                      "n": count.get(m, 0), "stat": dict(stat), "senses": senses, "mi": mi, "ji": ji, "q": quiz, "en": tx.get("en", ""), "tr": tx.get("tr", "")})
    units.sort(key=lambda u: (not u["named"], -u["n"]))
    for k, u in enumerate(units): u["id"] = "H%d" % (k + 1)
    need = sorted({x["k"].rsplit(":", 1)[0] for u in units for s in u["senses"] for x in s["ex"]} | {x["k"].rsplit(":", 1)[0] for u in units for x in u["q"]})
    doc = {"about": __doc__.split("\n\n", 1)[1].strip()[:900], "tag": "s371", "review": "pending-scholarly-review",
           "source": {"mughni": "research/sources/mughni-al-labib-src.txt (Shamela 6972) via content/rules/toc_mughni.json", "jana": "research/sources/al-jana-al-dani-src.txt (Shamela 26099) via content/rules/toc_jana.json"},
           "shelf": sorted(([m, n] for m, n in count.items()), key=lambda x: -x[1]),
           "counts": {"lessons": len(units), "named": sum(1 for u in units if u["named"]), "senses": sum(len(u["senses"]) for u in units),
                      "reads": sum(1 for u in units for s in u["senses"] if s["eng"] == "reads"), "meaning": sum(1 for u in units for s in u["senses"] if s["eng"] == "meaning"),
                      "silent": sum(1 for u in units for s in u["senses"] if s["eng"] == "silent"), "examples": sum(len(s["ex"]) for u in units for s in u["senses"]),
                      "questions": sum(len(u["q"]) for u in units), "with_quiz": sum(1 for u in units if u["q"]), "tokens": len(recs)},
           "concepts": {c: [CI[c][2], CI[c][3], CI[c][5], CI[c][4]] for c in sorted({s["c"] for u in units for s in u["senses"]})},
           "face": FACE, "clitic": CLITIC_NAME,
           "sentences": {k: sens[k] for k in need}, "units": units}
    json.dump(doc, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=0, separators=(",", ":"))
    print(OUT, json.dumps(doc["counts"]), os.path.getsize(OUT))
if __name__ == "__main__": main()
