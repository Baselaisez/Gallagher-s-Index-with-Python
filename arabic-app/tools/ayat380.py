#!/usr/bin/env python3
"""ayat380.py (v380-ID) — which sentences of the shelf hold a verse, for «Read without vowels»: such a sentence always keeps its vowels.

Most verses on the shelf stand in the text without any sign, so they are FOUND: a run of words that stands in the Qurʾān in the same order. Only
letters are compared (no vowels, no alif, no hamza seat), and the net is wide on purpose: a tale's own words that happen to stand in a verse keep their
vowels too, which costs nothing. The Qurʾān is Tanzil's «simple clean» text as tools/ml/ft_data.py writes it (WORK/quran_bare.jsonl: {"s","a","t"});
nothing of it is written into the page: only chapter and sentence numbers are.

    python3 tools/ayat380.py --quran WORK/quran_bare.jsonl            # writes content/ayat380.json and the block __AYAT380__ of the page
    python3 tools/ayat380.py --quran WORK/quran_bare.jsonl --check    # exit 1 when either differs from the shelf
    python3 tools/ayat380.py --quran … --list qisas-al-nabiyyin-2     # what is kept there and why
    python3 tools/ayat380.py --text                                   # needs no Qurʾān (the suite runs it): exit 1 when a story it read has other words now

A sentence is kept when it holds: three words in a row of the Qurʾān · the verse signs ﴿ ﴾ ۝ · «قال الله», «قوله تعالى» and their kind · in the prophets' stories also two words
that stand there twice at most («فصبر جميل»).
A story is in the list («h», six characters of its fingerprint: id and number of sentences) only when it was read by this tool. Books of grammar,
rhetoric, creed, uṣūl and the sermons are left out on purpose: they cite pieces of verses two words long that no count can tell from the author's
own words. A story whose fingerprint is not in «h» (a new one, a changed one) is not offered without vowels until this tool has run again.
"""
import argparse, collections, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGE, OUT = ROOT / "prototype" / "reader.html", ROOT / "content" / "ayat380.json"
BOOKS = re.compile(r"^(al-kafiya|al-maqamat-birgivi|al-usul-al-munifa|aqaid-ahl-al-sunna|bad-al-amali|izhar-al-asrar|marah-al-arwah|mukhtasar-al-manar|shudhur-al-dhahab|"
                   r"talkhis-al-miftah|tasrif-al-izzi|min-muqaddimat-|khasais-)")
PROPHETS = re.compile(r"^(adam-|ashab-al-|ayyub-|dawud-|dhu-al-qarnayn|habil-|hud-|luqman-|musa|nuh-|qarun-|qisas-al-nabiyyin|sahib-al-jannatayn|salih-|shuayb-|sulayman-|yunus-|zakariyya-)")
SAID = re.compile(r"قوله تعالي|قال تعالي|قول[ه]? الله|قال الله|يقول الله|عز وجل|جل وعلا|القران الكريم")
VOWELS = re.compile("[\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06ed\u0640]")


def fold(w):
    w = re.sub("[أإآٱاء]", "", VOWELS.sub("", w)).replace("ى", "ي").replace("ة", "ه").replace("ؤ", "و").replace("ئ", "ي")
    return re.sub("[^\u0621-\u064a]", "", w)


def fnv(s):   # the page's fnv344
    h = 0x811C9DC5
    for c in s:
        h = ((h ^ ord(c)) * 0x01000193) & 0xFFFFFFFF
    return "%08x" % h


class Quran:
    def __init__(self, path):
        q = [f for l in open(path, encoding="utf8") for f in map(fold, json.loads(l)["t"].split()) if f]
        if len(q) < 77000:
            sys.exit("not the whole Qurʾān: %d words" % len(q))
        self.n = {k: collections.Counter(zip(*(q[i:] for i in range(k)))) for k in (2, 3)}

    def why(self, toks, prophets):
        w = [f for t in toks for f in map(fold, t["surface"]["full"].split()) if f]
        run = lambda k: [i for i in range(len(w) - k + 1) if tuple(w[i:i + k]) in self.n[k]]
        if run(3):
            return "three words"
        signs = "".join(str(t.get(k) or "") for t in toks for k in ("quoteBefore", "quoteAfter", "punctAfter"))
        if re.search("[﴿﴾۝]", signs):
            return "verse signs"
        plain = re.sub("[أإآٱ]", "ا", VOWELS.sub("", " ".join(t["surface"]["full"] for t in toks))).replace("ى", "ي")
        if SAID.search(plain):
            return "said to be"
        if prophets and any(self.n[2][tuple(w[i:i + 2])] <= 2 and min(len(w[i]), len(w[i + 1])) > 2 for i in run(2)):
            return "two words"
        return ""


def text(files):   # a story's words sentence by sentence, vowels aside: a verse that moves to another sentence changes it, a corrected vowel does not
    rows = []
    for f in files:
        ch = json.loads(f.read_text(encoding="utf8"))
        rows += ["%s|%s|%s" % (ch.get("chapter", ch.get("n")), s["id"], " ".join(fold(t["surface"]["full"]) for t in s["tokens"])) for s in ch["sentences"]]
    return fnv("\n".join(rows))


def packages():
    for m in sorted([*(ROOT / "content/samples").glob("*/manifest.json"), *(ROOT / "content/user-uploads").glob("*/manifest.json")]):
        yield json.loads(m.read_text(encoding="utf8"))["id"], sorted((m.parent / "chapters").glob("*.json"))


def build(quran, show=None):
    kept, scan, stat, words = {}, [], [], {}
    for sid, files in packages():
        if BOOKS.match(sid):
            continue
        rows, total = [], 0
        for f in files:
            ch = json.loads(f.read_text(encoding="utf8")); ids = []
            for s in ch["sentences"]:
                total += 1
                why = quran.why(s["tokens"], bool(PROPHETS.match(sid)))
                if why:
                    if not re.fullmatch(r"s\d+", s["id"]):
                        sys.exit("sentence id %s in %s" % (s["id"], sid))
                    ids.append(s["id"][1:])
                if show == sid:
                    print(ch.get("chapter", ch.get("n")), s["id"], why or "-", " ".join(t["surface"]["full"] for t in s["tokens"]))
            if ids:
                rows.append("%s:%s" % (ch.get("chapter", ch.get("n")), ",".join(ids)))
        k = sum(len(r.split(":")[1].split(",")) for r in rows)
        stat.append((sid, k, total))
        if 2 * k > total:
            continue   # most of it would stand with its vowels: nothing to read without them
        scan.append(fnv("%s|%d" % (sid, total))[-6:]); words[sid] = text(files)
        if rows:
            kept[sid] = " ".join(rows)
    return {"h": "".join(sorted(scan)), "q": kept}, stat, words


def dump(d):
    return json.dumps(d, ensure_ascii=False, separators=(",", ":"), sort_keys=True)


def check_text():
    d = json.loads(OUT.read_text(encoding="utf8")); words, now = d.pop("t"), dict(packages())
    bad = [sid for sid, h in words.items() if sid not in now or text(now[sid]) != h]
    page = ("const AYAT380 = " + dump(d) + ";\n").encode() in PAGE.read_bytes()
    print("%d stories, words changed since the verses were found: %s; page %s" % (len(words), ", ".join(bad) or "none", "as built" if page else "DIFFERS"))
    if bad or not page:
        sys.exit("run tools/ayat380.py --quran … again: a verse may stand in another sentence now")


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--quran"); ap.add_argument("--check", action="store_true"); ap.add_argument("--list"); ap.add_argument("--text", action="store_true")
    a = ap.parse_args()
    if a.text:
        return check_text()
    if not a.quran:
        ap.error("--quran or --text")
    d, stat, words = build(Quran(a.quran), a.list)
    if a.list:
        return
    js = dump(d); full = dump({**d, "t": words})   # «t», the words of each story, stays out of the page
    A, B = b"// __AYAT380_START__\n", b"// __AYAT380_END__\n"
    page = PAGE.read_bytes(); i, j = page.find(A), page.find(B)
    if i < 0 or j < i:
        sys.exit("the page has no block __AYAT380__")
    block = b"const AYAT380 = " + js.encode() + b";\n"
    same = (page[i + len(A):j] == block, OUT.exists() and OUT.read_text(encoding="utf8") == full + "\n")
    print("%d stories read, %d offered, %d sentences keep their vowels, %d bytes" % (len(stat), len(d["h"]) // 6, sum(k for _, k, _ in stat), len(js)))
    print("not offered, more than half is kept: " + (", ".join("%s %d/%d" % x for x in stat if 2 * x[1] > x[2]) or "none"))
    if a.check:
        print("page %s, content/ayat380.json %s" % tuple("as built" if x else "DIFFERS" for x in same)); sys.exit(0 if all(same) else 1)
    PAGE.write_bytes(page[:i + len(A)] + block + page[j:]); OUT.write_text(full + "\n", encoding="utf8")


if __name__ == "__main__":
    main()
