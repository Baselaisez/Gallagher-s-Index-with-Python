#!/usr/bin/env python3
"""(v379-BAL) content/likeness_steps.json — the first steps of the balāgha course, read against the stories they come from.

    python3 tools/likeness_steps.py --check      every rule below; exit 1 with the list where one fails

  1  a sentence is the story's own tokens, letter for letter, from a story of level 1–2; its parts put together give it back;
  2  a likeness has an image, and a tool unless it is said without one (step 4); a sentence offered as «no likeness» has neither, and says why it is none;
  3  a question has two to four different options and exactly one right one; every wrong one has its own reason; what it asks was shown before it;
  4  two new screens never follow each other;
  5  the right option is the longest (or as long as the longest) in at most half of the questions whose options are texts, in each language: length must not give it away;
  6  the Qur'an stands only at a step's end (`end.quran`) or in the quiet step, in no question; every text is there in English and Turkish.
  7  a quiet step (`quiet`) has no question: its lines are verses (`verses`), letter and vowel as in the project's own copy (content/eval/roles_train.jsonl), each with the book that speaks of it;
"""
import json, re, sys, unicodedata
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
ROLES = {"thing", "tool", "image", "point"}


def check():
    D = json.loads((ROOT / "content/likeness_steps.json").read_text(encoding="utf-8")); bad = []; S = D["sentences"]; C = {}
    def story(e, at):
        try:
            p = ROOT / "content/samples" / e["st"]
            if json.loads((p / "manifest.json").read_text(encoding="utf-8"))["level"] not in (1, 2): bad.append(f"{at}: not a story of level 1–2")
            k = (e["st"], e["ch"]); C[k] = C.get(k) or json.loads((p / f"chapters/{e['ch']}.json").read_text(encoding="utf-8"))["sentences"]
            return " ".join(t["surface"]["full"] for t in next(x for x in C[k] if x["id"] == e["sen"])["tokens"][e["from"]:e["to"] + 1])
        except Exception as x: bad.append(f"{at}: {x!r}"); return ""
    def two(o, at):
        if not (o.get("en") and o.get("tr")): bad.append(f"{at}: a text without its English or Turkish")
    for k, s in S.items():
        got = "".join(("" if i == 0 or s["p"][i - 1].get("j") else " ") + p["t"] for i, p in enumerate(s["p"])); w = story(s, k); two(s, k); R = [p["r"] for p in s["p"] if p.get("r")]
        if got != w: bad.append(f"{k}: «{got}» but the story has «{w}»")
        if set(R) - ROLES or len(R) != len(set(R)): bad.append(f"{k}: roles {R}")
        if ("tool" in R and "image" not in R) or ("image" in R) == ("no" in s): bad.append(f"{k}: a likeness needs an image, a sentence without one needs its «no»")
        if "no" in s: two(s["no"], k)
        for m in s.get("pic", []):
            if not list((ROOT / "content/covers").glob(m + ".*")): bad.append(f"{k}: no picture «{m}»")
    V = D.get("verses", {}); norm = lambda t: re.sub("\u064E(?=\u0651?[اى])", "", re.sub("\u064Bا", "ا\u064B", unicodedata.normalize("NFC", t)))   # the two ways of writing one vowel
    if V:
        own = {}
        for l in (ROOT / "content/eval/roles_train.jsonl").open(encoding="utf-8"):
            for w in {v["ref"] for v in V.values()}:
                if '"sura": %s, "aya": %s,' % tuple(w.split(":")) in l: own.setdefault(w, []).append(json.loads(l)["text"])
    if set(V) & set(S): bad.append(f"a verse and a sentence of one name: {set(V) & set(S)}")
    for k, v in V.items():
        two(v, k); t = "".join(("" if i == 0 or v["p"][i - 1].get("j") else " ") + p["t"] for i, p in enumerate(v["p"]))
        if not any(norm(t) in norm(l) for l in own.get(v["ref"], [])): bad.append(f"{k}: «{t}» is not {v['ref']} in the project's copy")
    seen, asked, longest, texts = set(), 0, {"en": 0, "tr": 0}, 0
    for st in D["steps"]:
        new = 0; two(st, st["id"]); two(st["aim"], st["id"])
        if st.get("quiet"):
            for i, it in enumerate(st["items"]):
                if it["k"] != "see" or it["s"] not in V: bad.append(f"{st['id']} {i + 1}: only verses, nothing asked")
                two(it["note"], st["id"]); two(it["book"], st["id"])
            two(st["end"]["say"], st["id"]); continue
        if any(it["s"] in V for it in st["items"]): bad.append(f"{st['id']}: a verse beside questions")
        for i, it in enumerate(st["items"]):
            at = f"{st['id']} {i + 1}"; s = S[it["s"]]; R = {p["r"] for p in s["p"] if p.get("r")}; k = it["k"]
            if it.get("note"): two(it["note"], at)
            if k == "see":
                if new: bad.append(f"{at}: a second new thing before a question")
                new = 1; seen |= R; continue
            if k == "names":      # the terms, each under the part already shown; the one not shown yet says where it comes
                new = 0; Rn = [r["r"] for r in it["rows"]]
                if set(Rn) != ROLES or not R <= set(Rn): bad.append(f"{at}: the four names")
                for r in it["rows"] + [it["later"], it["book"], it["book"]["from"]]: two(r, at)
                if re.sub("[\u064B-\u0652]", "", it["book"]["ar"]) != it["book"]["print"]: bad.append(f"{at}: the book's letters are not the print's")
                continue
            new = 0; asked += 1
            if k == "part":
                o = [it["ask"]] + it["x"]
                if set(o) - R: bad.append(f"{at}: «{set(o) - R}» is not in the sentence")
                if it["ask"] not in seen: bad.append(f"{at}: «{it['ask']}» was not shown before")
            elif k in ("pick", "spoken"):
                o = [it["s"]] + it["x"]; r = "image" if k == "pick" else "point"
                if r not in R or any(r in {p.get("r") for p in S[x]["p"]} for x in it["x"]): bad.append(f"{at}: not exactly one right option")
            elif k == "bare":     # the same likeness with and without its word: the one without is asked for
                o = [it["s"]] + it["x"]; one = lambda x, r: next((p["t"] for p in S[x]["p"] if p.get("r") == r), "")
                if "tool" in R or "image" not in R or any(not one(x, "tool") or one(x, "thing") != one(it["s"], "thing") for x in it["x"]): bad.append(f"{at}: not the same likeness with and without its word")
            elif k in ("plain", "lost", "share"):
                o = [x["en"] for x in it["o"]]
                if sum(bool(x.get("ok")) for x in it["o"]) != 1: bad.append(f"{at}: not exactly one right option")
                for x in it["o"]:
                    two(x, at)
                    if not x.get("ok") or "why" in x: two(x.get("why") or {}, at + " why")
                texts += 1; ok = next((x for x in it["o"] if x.get("ok")), it["o"][0])
                for l in longest: longest[l] += len(ok[l]) == max(len(x[l]) for x in it["o"])
                if k == "lost": two(it["plain"], at)
            else: bad.append(f"{at}: kind «{k}»"); continue
            if not 2 <= len(o) <= 4 or len(set(o)) != len(o): bad.append(f"{at}: options")
        e = st["end"]; two(e["say"], st["id"]); q = e.get("quran")
        if q:
            two(q, st["id"]); w = story(q, st["id"] + " quran")
            if w != q["ar"]: bad.append(f"{st['id']}: the Qur'an line is «{w}» in the story")
            if any(s["st"] == q["st"] and s["ch"] == q["ch"] and s["sen"] == q["sen"] for s in S.values()): bad.append(f"{st['id']}: a Qur'an line inside a question")
        if e.get("book"): two(e["book"], st["id"]); two(e["book"]["from"], st["id"])
        if st.get("name"): two(st["name"], st["id"])
    for l, n in longest.items():
        if n * 2 > texts: bad.append(f"the right option is the longest in {n} of {texts} text questions ({l})")
    print(f"likeness_steps: the right option is the longest in {longest['en']} (en) and {longest['tr']} (tr) of {texts} text questions")
    t = json.dumps(D, ensure_ascii=False)
    if re.search("\u0670|ٱ|ا[\u064B-\u0652]", t): bad.append("a dagger alif, a waṣla sign or a vowel on a bare alif")
    return D, bad, asked


if __name__ == "__main__":
    D, bad, n = check(); print(f"likeness_steps: {len(D['steps'])} steps, {n} questions, {len(D['sentences'])} sentences · {'; '.join(bad) if bad else 'ok'}"); sys.exit(1 if bad else 0)
