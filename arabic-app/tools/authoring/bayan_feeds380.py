#!/usr/bin/env python3
"""What each of the seven passages bayan-* feeds (v380-STO): research/bayan-feeds-380.json, one row a passage.

  notes     the grammar notes its words lead to: id, level, how many words of the passage, how many words of the REST of the shelf, the first places
  bayan     the ruling sentences of the likenesses (research/bayan-passages-379.json «rules»), how many likenesses each decides
  engines   what the engines of the built reader say of the passage: agreements, silences, contradictions, and the words each rule spoke of
  offices   offices the authored line names that are rare on the shelf, with their places: ground for a new rule or a probe

    python3 tools/authoring/bayan_feeds380.py [--reads feeds.json]     writes the table; without --reads the engines' part is kept as it stands
    python3 tools/authoring/bayan_feeds380.py --check                  exit 1 when notes, bayan or offices no longer match the packages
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
        rows.append(dict(passage=d.name, words=n, notes=notes, bayan=dict(c.most_common()), offices=off))
    return rows


def engines(f):
    """the reads of the built page, in short: one entry a rule that spoke"""
    R = json.loads(pathlib.Path(f).read_text(encoding="utf-8")); out = {}
    for st, r in R.items():
        e = dict(audit={a["id"]: [a.get("agree"), a.get("silent"), a.get("contra")] for a in r["audit"] if not a.get("err")}, rules=collections.OrderedDict())
        for s in r["sen"]:
            W = s["text"].split()
            def put(name, i): e["rules"].setdefault(name, []).append("%s:%d %s" % (s["id"], i, W[i - 1] if 0 < i <= len(W) else ""))
            for m in ("full", "bare"):
                for i, q in s.get("nahw_" + m) or (): put("Nahw374.%s%s" % (q, "" if m == "full" else " (typed without marks)"), i)
                for i, q in s.get("kal_" + m) or (): put("Kalima374.%s%s" % (q, "" if m == "full" else " (typed without marks)"), i)
            for q, v in (s.get("sh336") or {}).items():
                for i in v: put("Sh336Engine." + q, i)
        out[st] = e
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
