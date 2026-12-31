#!/usr/bin/env python3
"""(v379-BEG) content/rules/verse_sentences.json — which sentences of the library hold words of the Qurʾān.

    python3 tools/verse_sentences.py --quran quran_bare.jsonl     read every sentence again (the file: tools/ml/ft_data.py quran, Tanzil simple-clean, CC BY 3.0)
    python3 tools/verse_sentences.py --check                      every id still stands in its chapter; says which packages have not been read yet

A game that puts ANOTHER ending on a word (gHarakat, gWaqf) takes no word from these sentences, for any level: a verse is not altered, not even as a
wrong answer. Only ids are kept here, no text. A sentence is taken when three or more words in a row stand so, letter for letter without vowels, in one
sūra; a sentence of two words when both do; and where the translation names sūra and āya. That takes some ordinary sentences too («لم يكن له»): it is meant to — a game has thousands of others.
A package that has not been read gives these two games nothing until this has run again.
"""
import argparse, collections, hashlib, json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; OUT = ROOT / "content/rules/verse_sentences.json"


def bare(s):
    s = re.sub("[\u0670\u064B-\u065F\u0640\u06D6-\u06ED]", "", s); s = re.sub("[أإآٱ]", "ا", s)
    return re.sub("[^\u0621-\u064A]", "", s.replace("ى", "ي").replace("ؤ", "و").replace("ئ", "ي").replace("ة", "ه"))


def packages():
    return sorted(p.parent for d in ("samples", "user-uploads") for p in (ROOT / "content" / d).glob("*/manifest.json"))


def sid(p):
    """(v495) the page knows a story by the id in its manifest, not by its folder: in three packages of Abū Ḥanīfa's counsels they differ, and the games asked nothing of them"""
    return json.loads((p / "manifest.json").read_text(encoding="utf-8"))["id"]


def chapters(p):
    return [json.loads(f.read_text(encoding="utf-8")) for f in sorted((p / "chapters").glob("*.json"))]


def words(s):
    return [w for w in (bare(t["surface"]["full"]) for t in s["tokens"]) if w]


def cites(s):   # the translation names sūra and āya («(12:19)», «4/128»): a verse too short for the rule above
    return bool(re.search(r"\b\d{1,3}\s?[:/]\s?\d{1,3}\b", " ".join(map(str, (s.get("translation") or {}).values()))))


def main():
    a = argparse.ArgumentParser(); a.add_argument("--quran"); a.add_argument("--check", action="store_true"); A = a.parse_args()
    if A.quran:
        raw = Path(A.quran).read_bytes(); sura = collections.defaultdict(list)
        for l in raw.decode("utf-8").splitlines():
            r = json.loads(l); sura[r["s"]] += [w for w in map(bare, r["t"].split()) if w]
        G = {n: {tuple(w[i:i + n]) for w in sura.values() for i in range(len(w) - n + 1)} for n in (2, 3)}
        out, n, tot = {}, 0, 0
        for p in packages():
            m = {}
            for c in chapters(p):
                ids = []
                for s in c["sentences"]:
                    w = words(s); tot += 1
                    if any(tuple(w[i:i + 3]) in G[3] for i in range(len(w) - 2)) or (len(w) == 2 and tuple(w) in G[2]) or cites(s): ids.append(s["id"])
                if ids: m[str(c.get("n", c.get("chapter")))] = " ".join(ids); n += len(ids)
            out[sid(p)] = m
        OUT.write_text(json.dumps({"v": 1, "note": "tools/verse_sentences.py: sentences that hold three or more words of the Qurʾān in a row, or whose translation names sūra and āya; ids only. An empty entry = read, none found.",
            "source": {"name": "Tanzil Quran Text (simple-clean), tanzil.net, CC BY 3.0", "sha256": hashlib.sha256(raw).hexdigest()}, "n": n, "st": out}, ensure_ascii=False, separators=(",", ":")).replace('},"', '},\n"') + "\n", encoding="utf-8")
        print(f"verse_sentences: {n} of {tot} sentences in {sum(1 for m in out.values() if m)} of {len(out)} packages")
    D = json.loads(OUT.read_text(encoding="utf-8"))["st"]; bad = []; new = []
    for p in packages():
        k = sid(p)
        if k not in D: new.append(k); continue
        have = {str(c.get("n", c.get("chapter"))): {s["id"] for s in c["sentences"]} for c in chapters(p)}
        bad += [f"{k} {c}: {i}" for c, ids in D[k].items() for i in ids.split() if i not in have.get(c, ())]
    print("verse_sentences:", "stale " + "; ".join(bad[:10]) if bad else "ok", f"· {len(new)} packages not read yet: {', '.join(new[:8])}" if new else ""); return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
