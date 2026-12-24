#!/usr/bin/env python3
"""What each of the seven passages bayan-* feeds (v380-STO): research/bayan-feeds-380.json, one row a passage.

  notes     the grammar notes its words lead to: id, level, how many words of the passage, how many words of the REST of the shelf, the first places
  bayan     the ruling sentences of the likenesses (research/bayan-passages-379.json «rules»), how many likenesses each decides
  engines   what the engines of the built reader say of the passage: agreements, silences, contradictions, the words each rule spoke of, and the likeness engine beside our labels
  offices   offices the authored line names that are rare on the shelf, with their places: ground for a new rule or a probe

  faults    where an engine is wrong on the passage (verdict E of the audit), with the book's line that settles it: work for QWD and RUL

    python3 tools/authoring/bayan_feeds380.py [--reads feeds.json]     writes the table; without --reads the engines' part is kept as it stands
    python3 tools/authoring/bayan_feeds380.py --check                  exit 1 when notes, bayan, offices or faults no longer match the packages
Places are chapter:sentence:word, words counted from 1. The passages are for development: they are in no measure and in no training set.
"""
import collections, json, pathlib, re, sys, unicodedata

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "research" / "bayan-feeds-380.json"
N = lambda x: unicodedata.normalize("NFC", x)
RARE = 700      # a note that fewer words of the shelf lead to is named with all its places
OFFICES = [
    ("idha of surprise", "حَرْفُ مُفَاجَأَةٍ"), ("bayna-ma and its answer", "بَيْنَمَا|وَ«مَا» زَائِدَةٌ، وَالْجُمْلَةُ الِاسْمِيَّةُ"), ("noun of the la that denies the kind", "النَّافِيَةِ لِلْجِنْسِ (مَبْنِيٌّ|مَنْصُوب)"),
    ("jussive in the answer of a command", "فِي جَوَابِ الطَّلَبِ"), ("called noun", "مُنَادًى"), ("tamyiz", "تَمْيِيزٌ"), ("absolute object", "مَفْعُولٌ مُطْلَقٌ"), ("one of the five nouns", "الْأَسْمَاءِ الْخَمْسَةِ"),
    ("object of a doer-noun", "لِاسْمِ الْفَاعِلِ «"), ("object of a masdar", "لِلْمَصْدَرِ"), ("clause as adjective", "الْجُمْلَةُ[^،]*نَعْت"), ("clause as hal", "الْجُمْلَةُ[^،]*حَالٌ"),
    ("jarr phrase hung on an omitted hal", "بِمَحْذُوفٍ حَالٍ"), ("jarr phrase hung on an omitted khabar", "بِمَحْذُوفٍ خَبَر"), ("substitute", "بَدَلٌ"), ("deputy of the doer", "نَائِبُ فَاعِلٍ"),
    ("condition with man or mata", "اسْمُ شَرْطٍ"), ("diptote", "الصَّرْفِ"), ("two readings named in the line", "وَقِيلَ")]

# (passage, audit places, what the engine does, what the line says, file, line, from, to): the words are copied from the file by script
FAULTS = [
    ("al-rajul-fi-al-bir", ["1:s8:9"], "reads the clause after this إِذَا as annexed to it", "it is the إِذَا of surprise after «بَيْنَمَا»: it wants no answer and nothing is annexed to it", "mughni-al-labib", 897, "أن تكون للمفاجأة", "لا الاستقبال"),
    ("al-rajul-fi-al-bir", ["1:s5:9"], "takes «فَاهُ» for a sound noun with fatha", "with no mim, «فو» is one of the six nouns: nasb by the alif", "sharh-ibn-aqil", 451, "زوال الميم منه", "ونظرت إلى فيه"),
    ("al-rajul-fi-al-bir", ["1:s8:1"], "gives «بَيْنَمَا» tanwin and calls it a mubtada", "the zarf «بين» with an extra ma, annexed to the clause", "mughni-al-labib", 3481, "وقيل ما زائدة", "إلى الجملة"),
    ("al-rajul-fi-al-bir", ["2:s3:10"], "makes the adjective of a jarr noun the khabar of kana", "an adjective follows the noun it describes", "sharh-ibn-aqil", 7776, "النعت يجب فيه", "في إعرابه"),
    ("al-ilm-wa-al-amal", ["1:s6:1", "1:s6:5"], "raises the verb: the command stands before a full stop", "the answer of a command, the fa dropped: jussive", "sharh-qatr-al-nada", 325, "فإن سقطت الفاء", "تعالوا أتل"),
    ("yawm-al-id", ["1:s8:10", "1:s9:7"], "joins the noun of la to the word before it and gives it tanwin", "the noun of the la that denies the kind, single: built on fatha", "sharh-qatr-al-nada", 764, "وان كان اسمها", "لا رجل"),
    ("jurh-al-lisan", ["1:s9:5"], "hangs the zarf on «مَعَاشِرَ», a noun with no sense of a verb", "a zarf hangs on a verb or what is like it", "mughni-al-labib", 4787, "لا بد من تعلقهما", "يشير إلى معناه"),
    ("shajarat-al-sana", ["1:s4:6"], "hangs the zarf on the verb of the sentence before", "the same rule: its own verb «يَتَبَيَّنُ» stands after it", "mughni-al-labib", 4787, "لا بد من تعلقهما", "يشير إلى معناه"),
    ("jurh-al-lisan", ["1:s9:10"], "gives the third joined noun nasb after two in jarr", "joined to «الْحِقْدِ»; one chain, one case", None, 0, "", ""),
    ("kalimat-ibn-hazm", ["1:s3:3"], "joins «وَالْحَلْوَاءَ» to the jarr phrase", "joined to «الْعَسَلَ», the object of the masdar", None, 0, "", "")]


def cite(f, n, a, z):
    """the words of a source line between two bare anchors, as the file has them"""
    p = "research/sources/%s-src.txt" % f; l = re.sub(r"\s+", " ", (ROOT / p).read_text(encoding="utf-8").split("\n")[n - 1])
    at = [i for i, c in enumerate(l) if not re.match("[\u064b-\u0652\u0640]", c)]; b = "".join(l[i] for i in at)
    i = b.index(a); j = b.index(z, i) + len(z); return {"file": p, "line": n, "ar": l[at[i]:at[j - 1] + 1]}


def faults(name):
    J = {r["key"]: r["verdict"] for r in json.loads((ROOT / "research" / "story-audit-triage-delta-sto376.json").read_text(encoding="utf-8"))["records"]}
    out = []
    for st, at, does, says, f, n, a, z in FAULTS:
        if "bayan-" + st != name: continue
        for k in at: assert J["%s:%s" % (name, k)] == "E", k
        out.append(dict(at=at, engine_does=does, right=says, **({"book": cite(f, n, a, z)} if f else {})))
    return out


def words(d):
    for p in sorted((d / "chapters").glob("*.json"), key=lambda p: int(p.stem)):
        c = json.loads(p.read_text(encoding="utf-8"))
        for s in c["sentences"]:
            for i, t in enumerate(s["tokens"], 1):
                yield "%s:%s:%d" % (p.stem, s["id"], i), t


def build():
    S = ROOT / "content" / "samples"
    G = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in (ROOT / "content" / "grammar").glob("*.json")}
    rest = collections.Counter()
    for d in S.iterdir():
        if (d / "chapters").is_dir() and not d.name.startswith("bayan-"):
            for _, t in words(d): rest.update(set(t.get("grammar") or ()))
    B = json.loads((ROOT / "research" / "bayan-passages-379.json").read_text(encoding="utf-8"))
    rows = []
    for d in sorted(S.glob("bayan-*")):
        at, off, n = collections.defaultdict(list), collections.OrderedDict(), 0
        for k, t in words(d):
            n += 1; w = k + " " + t["surface"]["full"]
            for g in t.get("grammar") or (): at[g].append(w)
            for name, r in OFFICES:
                if re.search(N(r), N(t["irab"]["ar"])): off.setdefault(name, []).append(w)
        notes = [dict(id=g, level=G[g]["level"], words=len(v), rest_of_shelf=rest[g], at=v if rest[g] < RARE else v[:3]) for g, v in sorted(at.items(), key=lambda q: (rest[q[0]], q[0]))]
        c = collections.Counter(x for r in B["records"] if r["story"] == d.name for x in r["rule"])
        rows.append(dict(passage=d.name, words=n, notes=notes, bayan=dict(c.most_common()), offices=off, faults=faults(d.name)))
    return rows


def likeness(st, r):
    """the tashbih engine beside our labels (both sides of every label are ours and wait for a scholar): a label is found when a frame of its sentence begins its image where the label does"""
    L = [x for x in json.loads((ROOT / "research" / "bayan-passages-379.json").read_text(encoding="utf-8"))["records"] if x["story"] == st and x["kind"] == "tashbih"]
    fr = {s["id"]: (s["text"].split(), (s.get("tashbih") or {}).get("frames", [])) for s in r["sen"]}; used = set()
    o = dict(labelled=len(L), found=0, missed=[], differs=[], unlabelled=[])
    for x in L:
        b, y = x["mushabbah_bihi"], x["type"]; k = "%d:%s" % (x["chapter"], b["sentence"]); at = "%s:%d %s" % (k, b["from"] + 1, b["ar"].split()[0])
        j = next((j for j, f in enumerate(fr[k][1]) if f["bihi"] and b["from"] <= f["bihi"][0] <= b["to"]), None)
        if j is None: o["missed"].append(dict(at=at, adat=y["adat"])); continue
        f = fr[k][1][j]; used.add((k, j)); o["found"] += 1; d = []
        if f["bihi"] != list(range(b["from"], b["to"] + 1)): d.append("image")
        if bool(f["mufassal"]) != (y["wajh"] == "mufassal"): d.append("wajh")
        if bool(f["tamthil"]) != bool(y["tamthili"]): d.append("tamthili")
        if d: o["differs"].append(dict(at=at, on=d))
    for k, (W, F) in fr.items():
        o["unlabelled"] += ["%s:%d %s" % (k, f["bihi"][0] + 1, W[f["bihi"][0]]) for j, f in enumerate(F) if (k, j) not in used and f["bihi"]]
    return o


def engines(f):
    """the reads of the built page, in short: one entry a rule that spoke"""
    R = json.loads(pathlib.Path(f).read_text(encoding="utf-8")); out = {}
    for st, r in R.items():
        e = dict(audit={a["id"]: [a.get("agree"), a.get("silent"), a.get("contra")] for a in r["audit"] if not a.get("err")}, rules=collections.OrderedDict())
        for s in r["sen"]:
            W = s["text"].split()
            def put(name, i): e["rules"].setdefault(name, []).append("%s:%d %s" % (s["id"], i, W[i - 1] if 0 < i <= len(W) else ""))
            for m in ("full", "bare"):
                for i, q, *_ in s.get("nahw_" + m) or (): put("Nahw374.%s%s" % (q, "" if m == "full" else " (typed without marks)"), i)
                for i, q, *_ in s.get("kal_" + m) or (): put("Kalima374.%s%s" % (q, "" if m == "full" else " (typed without marks)"), i)
            for q, v in (s.get("sh336") or {}).items():
                for i in v: put("Sh336Engine." + q, i)
        out[st] = dict(e, likeness=likeness(st, r))
    return out


def main(a):
    rows = build(); old = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {"rows": []}
    kept = {r["passage"]: r.get("engines") for r in old["rows"]}
    if "--check" in a:
        bad = [r["passage"] for r in rows if {k: v for k, v in next((o for o in old["rows"] if o["passage"] == r["passage"]), {}).items() if k != "engines"} != json.loads(json.dumps(r))]
        print("bayan-feeds-380: %s" % ("ok, %d rows" % len(rows) if not bad else "does not match: " + ", ".join(bad))); return 1 if bad else 0
    if "--reads" in a: kept = engines(a[a.index("--reads") + 1])
    for r in rows:
        if kept.get(r["passage"]): r["engines"] = kept[r["passage"]]
    note = "What each passage bayan-* feeds. Built by tools/authoring/bayan_feeds380.py (its head explains the fields). «audit»: [agrees, silent, contradicts] of each engine's own audit; the contradictions are judged one by one in research/story-audit-triage-delta-sto376.json. For development only: the passages are in no measure and in no training set."
    OUT.write_text(json.dumps(dict(wave="v380-STO", note=note, rows=rows), ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", OUT.name, len(rows), "rows"); return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
