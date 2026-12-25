# -*- coding: utf-8 -*-
"""content/eval/typed_sentences.jsonl — the held-out set for what a user TYPES (v368, the owner 2026-12-03: «check their codes for non-story
sentences which will be given by users for vowelling, iʿrāb, taṣrīf»).

Every line is one sentence or example that stands in NO story package, cut VERBATIM out of a grammar book's file under research/sources/
— the book's own examples and shawāhid, with the vowels the book prints (the answer key for vowelling). Nothing is composed and nothing
is corrected: a line is a maximal run of fully vowelled Arabic words inside one source line, and `--verify` proves each one a substring
of its file again and absent from every story.

The record is the shared one (agent «nahw» made the file and holds the ROLE half — tools/eval_typed.js's header; its lines stand first, untouched):
  {"id": "ml:<file>:<line>#k", "text": "<as printed>", "vowelled": true, "source": {"book", "file", "line"}, "verse": bool, "by": "ml",
   "kind": "example" | "aya" | "verse" | "verb",
   "expect": {"vowelled": "<as printed>"}                              for a sentence
   "expect": {"verb": {"word", "root": "خ ر ج", "form": "IV"}}          for a cell of a ṣarf table (its row names the form, its column the root)

  python3 tools/build_typed_eval.py            → rewrites the lines whose "by" is "ml" (lines appended by another hand are kept, after them)
  python3 tools/build_typed_eval.py --verify   → every line: verbatim in its source, in no story; exit 1 otherwise
Kinds: «aya» where the source line sets the run in braces or names «تعالى» just before it; «verse» where the line carries a hemistich
mark; «example» otherwise (prose first in the file).
"""
import collections, json, pathlib, re, sys, unicodedata
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "content/eval/typed_sentences.jsonl"
SRC = ROOT / "research/sources"
# the grammar books (and their class notes) that print their examples vowelled; (file, most lines taken)
BOOKS = [("kafiya-ibn-hajib-sual-cevap.txt", 150), ("mensubat.txt", 60), ("izhar-amil-mamul-irab.txt", 40), ("molla-cami-sual-cevap.txt", 30),
         ("qawaid-al-irab-ibn-hisham-matn.txt", 30), ("sharh-ibn-aqil-src.txt", 80), ("sharh-al-kafiya-al-shafiya-ibn-malik-src.txt", 90),
         ("maqsud-sarf.txt", 40), ("al-khasais-ibn-jinni-src.txt", 40), ("awamil-birgivi-ottoman.txt", 15)]
MARK = re.compile("[ً-ْٰ]")
def bare(s): return re.sub("[^ء-ي ]", "", MARK.sub("", s))
def fold(s): return re.sub("[أإآٱ]", "ا", bare(s))
WORD = "[ء-ْٰٱ]+"
RUN = re.compile("(?:" + WORD + "[ ،]+){2,}" + WORD)

def story_blob():
    out = []
    pk = sorted(p for p in (ROOT / "content/samples").iterdir() if p.is_dir()) + [ROOT / "content/user-uploads/deeds-are-by-intentions"]
    for p in pk:
        for cf in sorted((p / "chapters").glob("*.json")):
            for sen in json.loads(cf.read_text(encoding="utf-8")).get("sentences", []):
                out.append(" ".join(bare((t.get("surface") or {}).get("full") or "") for t in sen.get("tokens", [])))
    return re.sub(" +", " ", fold(" | ".join(out)))

def full(w):
    L = len(re.findall("[ء-ي]", w)); M = len(re.findall("[ً-ْ]", w))
    return L >= 1 and not MARK.match(w) and (M >= max(1, 0.6 * L) or (L <= 2 and M >= 1))

def runs(line):
    for m in RUN.finditer(line):
        cur = []; start = None; pos = m.start()
        for piece in re.finditer(WORD + "|[ ،]+", m.group(0)):
            w = piece.group(0)
            if re.match("[ ،]", w): continue
            if full(w):
                if not cur: start = pos + piece.start()
                cur.append((w, pos + piece.end()))
            else:
                if len(cur) >= 3: yield start, cur[-1][1]
                cur = []
        if len(cur) >= 3: yield start, cur[-1][1]

def sentences(blob):
    seen = set(); rows = []
    for fname, cap in BOOKS:
        text = (SRC / fname).read_text(encoding="utf-8", errors="ignore"); got = 0
        for ln, line in enumerate(text.split("\n"), 1):
            if got >= cap: break
            for a, b in runs(line):
                s = line[a:b]; ws = s.split()
                n = len(re.split("[ ،]+", s))
                if n < 3 or n > 16: continue
                letters = len(re.findall("[ء-ي]", s))
                if letters / n < 2.6 or re.search("(^| )[ً-ْ]", s): continue        # an OCR spray of single letters is no sentence
                if not re.search("[ً-ِ]$", unicodedata.normalize("NFC", s)) and not re.search("[اىويْ]$", s): continue   # the last word carries its ending
                f = re.sub(" +", " ", fold(s)).strip()
                if f in seen or f in blob: continue
                seen.add(f)
                before = line[max(0, a - 30):a]
                kind = "verse" if (" ... " in line or "*" in line or "…" in line) else "aya" if (re.search("[{﴿(]\\s*$", before) and re.search("^\\s*[}﴾)]", line[b:b + 3] or " ")) or "تعالى" in before or "تَعَالَى" in before else "example"
                rows.append({"kind": kind, "text": s, "source": fname, "line": ln, "expect": {"vowelled": s}}); got += 1
                if got >= cap: break
    return rows

def verbs():
    """the transfer drill's cells: the row names the form, the column the root (research/sources/bablara-nakil-12-wazn.txt)"""
    f = "bablara-nakil-12-wazn.txt"; lines = (SRC / f).read_text(encoding="utf-8").split("\n"); out = []
    FORM = {"اَفْعَلَ": "IV", "فَعَّلَ": "II", "فَاعَلَ": "III", "اِنْفَعَلَ": "VII", "اِفْتَعَلَ": "VIII", "تَفَعَّلَ": "V", "تَفَاعَلَ": "VI", "اِسْتَفْعَلَ": "X"}
    ROOTS = ["ن ع م", "ح س ب", "ح س ن", "و ج ل", "ع ل م", "ذ ه ب", "ف ت ح", "ج ل س", "ض ر ب", "خ ر ج", "ن ص ر"]
    for ln, line in enumerate(lines, 1):
        cells = [c.strip() for c in line.split("|")]
        if len(cells) != 12 or cells[-1] not in FORM: continue
        for c, root in zip(cells[:-1], ROOTS):
            if re.sub("[^ء-ي]", "", c).count(root.split()[0]) == 0: continue
            out.append({"kind": "verb", "text": c, "source": f, "line": ln, "expect": {"root": root, "form": FORM[cells[-1]]}})
    return out

def verify(rows, blob):
    bad = []
    cache = {}
    for r in rows:
        t = cache.get(r["source"]) or cache.setdefault(r["source"], (SRC / r["source"]).read_text(encoding="utf-8", errors="ignore").split("\n"))
        if r["line"] > len(t) or r["text"] not in t[r["line"] - 1]: bad.append((r["id"], "not verbatim in its source line"))
        elif r["kind"] != "verb" and re.sub(" +", " ", fold(r["text"])).strip() in blob: bad.append((r["id"], "also stands in a story"))
    return bad

BOOK = {"kafiya-ibn-hajib-sual-cevap.txt": "al-Kāfiya (suʾāl–jawāb)", "mensubat.txt": "al-Manṣūbāt (class notes)", "izhar-amil-mamul-irab.txt": "Iẓhār al-Asrār (ʿāmil–maʿmūl)",
        "molla-cami-sual-cevap.txt": "Mullā Jāmī (suʾāl–jawāb)", "qawaid-al-irab-ibn-hisham-matn.txt": "Qawāʿid al-Iʿrāb", "sharh-ibn-aqil-src.txt": "Sharḥ Ibn ʿAqīl",
        "sharh-al-kafiya-al-shafiya-ibn-malik-src.txt": "Sharḥ al-Kāfiya al-Shāfiya", "maqsud-sarf.txt": "al-Maqṣūd", "al-khasais-ibn-jinni-src.txt": "al-Khaṣāʾiṣ",
        "awamil-birgivi-ottoman.txt": "al-ʿAwāmil (Birgivī)", "bablara-nakil-12-wazn.txt": "the transfer drill (12 scales)"}
def record(r, k):
    """the shared shape (tools/eval_typed.js's header): this hand adds expect.vowelled (a sentence) or expect.verb (a ṣarf table's cell)"""
    src = {"book": BOOK.get(r["source"], r["source"]), "file": "research/sources/" + r["source"], "line": r["line"]}
    e = {"verb": {"word": r["text"], "root": r["expect"]["root"], "form": r["expect"]["form"]}} if r["kind"] == "verb" else {"vowelled": r["text"]}
    return {"id": "ml:%s:%d#%d" % (r["source"].rsplit(".", 1)[0], r["line"], k), "text": r["text"], "vowelled": True, "source": src, "verse": r["kind"] == "verse", "kind": r["kind"], "expect": e, "by": "ml"}

def main():
    blob = story_blob()
    if "--verify" in sys.argv:
        rows = [json.loads(l) for l in OUT.read_text(encoding="utf-8").split("\n") if l.strip()]
        mine = [{"id": r["id"], "kind": r.get("kind"), "text": r["text"], "source": r["source"]["file"].split("/")[-1], "line": r["source"]["line"]} for r in rows if r.get("by") == "ml"]
        bad = verify(mine, blob)
        if bad: print("typed_sentences.jsonl:", len(bad), "bad «ml» lines:", bad[:8]); sys.exit(1)
        print(f"typed_sentences.jsonl: {len(rows)} lines; the {len(mine)} by «ml» each verbatim in its source and in no story — " + ", ".join(f"{k} {v}" for k, v in collections.Counter(r['kind'] for r in mine).most_common())); return
    mine = sentences(blob); mine.sort(key=lambda r: {"example": 0, "aya": 1, "verse": 2}[r["kind"]]); mine += verbs()
    seen = collections.Counter(); out = []
    for r in mine:
        key = (r["source"], r["line"]); out.append(record(r, seen[key])); seen[key] += 1
    others = [l for l in OUT.read_text(encoding="utf-8").split("\n") if l.strip() and json.loads(l).get("by") != "ml"] if OUT.exists() else []
    OUT.write_text("".join(l + "\n" for l in others) + "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in out), encoding="utf-8")   # another hand's lines first, byte for byte
    print(f"wrote {len(out)} lines by «ml» after {len(others)} kept: " + ", ".join(f"{k} {v}" for k, v in collections.Counter(r['kind'] for r in out).most_common()))

if __name__ == "__main__": main()
