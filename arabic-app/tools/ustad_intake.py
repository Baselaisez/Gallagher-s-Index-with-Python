#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/ustad_intake.py — the owner's own sentences come in (v494-SIN, part D). It splits BEFORE anybody reads, checks the form of every line and prints COUNTS ONLY.

  python3 tools/ustad_intake.py FILE.txt --check        the form of the lines, nothing written
  python3 tools/ustad_intake.py FILE.txt [--batch 2]    splits and writes

ONE LINE = ONE SENTENCE (tabs do as well as «|»; empty lines, lines that begin with # and numbers like «12.» in front are passed over):
  sentence | doğru                                      [| iʿrāb]
  sentence | yanlış | the wrong word | its correction   [| iʿrāb]
  The correction may hold more than one word (a missing letter: «الْمَدْرَسَةِ» → «إِلَى الْمَدْرَسَةِ»). iʿrāb = «word: office» pairs parted by «؛», «;» or «،», Arabic or Turkish names.
THE SPLIT  half open, half closed, by groups: a faulty sentence and its mended form fall on the same side. Order = sha256(seed | group); a group that an earlier batch
  placed keeps its side. A group that we have already seen (our lists, the shelf) can be no exam: it goes to the open half and is counted.
WRITES  content/eval/ustad494/owner-open.jsonl      to develop on
        content/eval/locked_ustad494.jsonl          CLOSED: opened by nobody, read only by `node tools/ustad_exam.js --list … --closed`
        …_rejects.jsonl beside each                 lines whose form is not right; those of the closed half stay closed
        content/eval/ustad494/split.json            hashes only: sides, and the wall that keeps both halves out of every training set (tools/ml/ft_data.py)
  A batch is written once: a second call of the same batch is refused. No line, word or number of a line is printed."""
import argparse, collections, hashlib, json, pathlib, re, sys, unicodedata

ROOT = pathlib.Path(__file__).resolve().parents[1]
SEED = "v494-SIN owner"
MARKS = re.compile("[\u064b-\u0652\u0670\u0640\u06d6-\u06ed]")
SIGNS = re.compile("[«»\"“”()،؛:.!؟?…]")
ARABIC = re.compile("[\u0600-\u06ff]")
RIGHT = {"doğru", "dogru", "d", "صحيح", "صواب"}
WRONG = {"yanlış", "yanlis", "y", "خطأ", "خطا"}
# names that never stand in a faulty sentence before a learner (the owner's word of 26 Dec): such a row serves the count, never a screen
ADAB = re.compile(r"(?:^| )[وفبلك]?(?:الله|لله|محمد|احمد|الرسول|النبي|رسول|نبي|جبريل|ميكائيل|اسرافيل|ابراهيم|موسى|موسي|عيسى|عيسي|نوح|ادم|يوسف|يعقوب|اسحاق|اسماعيل|داود|سليمان|ايوب|يونس|زكريا|يحيى|يحيي|هارون|لوط|هود|صالح|شعيب|ابو بكر|ابي بكر|عمر|عثمان|علي|فاطمه|خديجه|عائشه|حمزه|بلال|خالد|زيد|مريم)(?= |$)")
OFFICES = [("mudafIlayh", "مضاف اليه|muzafun ileyh|muzafün ileyh"), ("naib", "نائب|naib"), ("ismKana", r"اسم (?:كان|يكون|ليس|اصبح|صار)|(?:kane|kâne|leyse)\S* ismi"), ("khabarKana", r"خبر (?:كان|يكون|ليس|اصبح|صار)|(?:kane|kâne|leyse)\S* haberi"),
           ("ismInna", r"اسم (?:ان|لكن|كان|لعل|ليت)|inne\S* ismi"), ("khabarInna", r"خبر (?:ان|لكن|لعل|ليت)|inne\S* haberi"), ("mutlaq", "مفعول مطلق|mutlak"), ("lah", "مفعول له|مفعول لاجله|leh"), ("maah", "مفعول معه|maah"),
           ("zarf", "ظرف|مفعول فيه|zarf"), ("fail", r"فاعل|f[aâ]il"), ("maful", "مفعول|mef.?[uû]l"), ("mubtada", "مبتدا|m[uü]bteda"), ("khabar", "خبر|haber"), ("majrur", "مجرور|اسم مجرور|mecr[uû]r"),
           ("nat", "نعت|صفه|s[ıi]fat|na.?t"), ("hal", r"حال|h[aâ]l\b"), ("tamyiz", "تمييز|temy[iî]z"), ("badal", "بدل|bedel"), ("tawkid", "توكيد|te.?k[iî]d"), ("atf", "معطوف|ma.?t[uû]f"), ("munada", "منادى|منادي|m[uü]n[aâ]d[aâ]"), ("mustathna", "مستثنى|مستثني|m[uü]stesn[aâ]")]
NOT_NOUN = re.compile("فعل|حرف|fiil|harf")


def fold(t): return re.sub("[أإآٱ]", "ا", MARKS.sub("", unicodedata.normalize("NFC", t))).replace("ى", "ي").replace("ة", "ه")
def respect(t): return ADAB.search(" " + re.sub("[أإآٱ]", "ا", MARKS.sub("", unicodedata.normalize("NFC", t))).replace("ة", "ه") + " ")   # «على» is not the name «علي»: the dotless yāʾ stays
def clean(t): return re.sub(r"\s+", " ", SIGNS.sub(" ", unicodedata.normalize("NFC", t))).strip()
def sha(t, n=64): return hashlib.sha256(t.encode("utf-8")).hexdigest()[:n]
def key(t): return fold(clean(t))
def wall_hash(text): return sha("ustad494 wall|" + key(text), 20)


def irab(text, words):
    """«word: office» pairs → offices beside the words, or None where they cannot be laid on the sentence without a guess"""
    out = [None] * len(words); at = 0; n = 0
    for part in re.split("[؛;،\n]", text):
        m = re.match(r"\s*([^:=]+?)\s*[:=]\s*(.+)$", part)
        if not m: continue
        w = key(m.group(1)); i = next((k for k in range(at, len(words)) if key(words[k]) == w), None)
        if i is None: return None
        at = i + 1; s = fold(m.group(2)).lower()
        if NOT_NOUN.search(s) and not re.search("فاعل|مفعول", s): n += 1; continue
        o = next((c for c, p in OFFICES if re.search(p.replace("ة", "ه").replace("ى", "ي"), s)), None)
        if not o: return None
        out[i] = o; n += 1
    return out if n else None


def line(l):
    """one line → (row, None) or (None, reason). The row has no side and no id yet"""
    l = re.sub(r"^\s*\d+\s*[.)\-]\s*", "", unicodedata.normalize("NFC", l.replace("\ufeff", "").replace("\u200f", "").replace("\u200e", "")))
    P = [x.strip() for x in re.split(r"[|\t｜]", l)]
    while P and not P[-1]: P.pop()
    if len(P) < 2: return None, "no mark «doğru» or «yanlış»"
    s = clean(P[0]); w = s.split(); lab = P[1].replace("İ", "i").replace("I", "ı").lower().strip(" .")
    if not s or not ARABIC.search(s) or re.search("[A-Za-zÇĞİÖŞÜçğıöşü0-9]", s): return None, "the sentence is not plain Arabic"
    if len(w) < 2: return None, "one word only"
    if len(w) > 40: return None, "over 40 words"
    r = dict(sentence=s, words=w, slip=None, by="owner")
    if lab in RIGHT: rest = P[2:]
    elif lab in WRONG:
        if len(P) < 3 or not P[2]: return None, "a faulty sentence without its wrong word"
        bad = clean(P[2]).split(); L = len(bad); at = [i for i in range(len(w) - L + 1) if w[i:i + L] == bad] or [i for i in range(len(w) - L + 1) if [key(x) for x in w[i:i + L]] == [key(x) for x in bad]]
        if not bad or not at: return None, "the wrong word is not in the sentence"
        if len(at) > 1: return None, "the wrong word stands twice"
        fix = clean(P[3]) if len(P) > 3 else ""
        if fix and fix == " ".join(w[at[0]:at[0] + L]): return None, "the correction is the wrong word again"
        r["slip"] = dict(word=at[0], also=list(range(at[0] + 1, at[0] + L)), kind="owner"); rest = P[4:]
        if fix: r["slip"]["right"] = fix; r["mended"] = " ".join(w[:at[0]] + [fix] + w[at[0] + L:])
    else: return None, "no mark «doğru» or «yanlış»"
    t = " ؛ ".join(x for x in rest if x)
    if t:
        r["irab"] = t; o = irab(t, w)
        if o: r["office"] = o
    if r["slip"] and respect(s): r["noShow"] = True
    return r, None


def seen_keys():
    K = set()
    for f in sorted((ROOT / "content/eval/ustad494").glob("*.jsonl")):
        if f.name.startswith(("owner-", "RUNS")): continue
        for l in f.read_text(encoding="utf-8").splitlines():
            if l.strip(): K.add(key(json.loads(l)["sentence"]))
    for f in sorted((ROOT / "content/samples").glob("*/chapters/*.json")):
        for s in json.loads(f.read_text(encoding="utf-8")).get("sentences") or []:
            K.add(key(" ".join((t.get("surface") or {}).get("full", "") if isinstance(t.get("surface"), dict) else str(t.get("surface") or "") for t in s.get("tokens") or [])))
    return K


def split(rows, sides, seen):
    """rows (each with .group) → side of every group. Known groups keep their side; seen ones are open; the rest is dealt out by turns in the order of their hashes, faulty groups and right ones apart"""
    G = collections.defaultdict(list)
    for r in rows: G[r["group"]].append(r)
    out = {}; new = {True: [], False: []}
    for g, R in G.items():
        h = sha(SEED + "|" + g)
        if h in sides: out[g] = sides[h]
        elif g in seen or any(key(r["sentence"]) in seen for r in R): out[g] = "open"
        else: new[any(r["slip"] for r in R)].append((h, g))
    for k in (True, False):
        for i, (h, g) in enumerate(sorted(new[k])): out[g] = ("closed", "open")[(i + (not k)) % 2]
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(); ap.add_argument("file"); ap.add_argument("--check", action="store_true"); ap.add_argument("--batch", type=int, default=1); ap.add_argument("--root", default=str(ROOT), help="for the tests"); A = ap.parse_args(argv)
    out = pathlib.Path(A.root) / "content/eval"; tag = "" if A.batch == 1 else "-%d" % A.batch
    raw = pathlib.Path(A.file).read_bytes()
    for enc in ("utf-8-sig", "utf-16"):
        try: text = raw.decode(enc); break
        except UnicodeError: text = None
    if text is None: raise SystemExit("the file is not UTF-8 text (a .txt saved as UTF-8 is needed)")
    L = [l for l in text.splitlines() if l.strip() and not l.lstrip("\ufeff ").startswith("#")]; rows = []; bad = collections.Counter(); rejects = []; twice = 0; at = {}
    for l in L:
        r, why = line(l)
        if why: bad[why] += 1; rejects.append(dict(line=l, why=why, group=key(re.split(r"[|\t｜]", l)[0]), slip=None, sentence=l)); continue
        k = r["sentence"]; r["group"] = key(r.get("mended") or r["sentence"])
        if k in at:
            same = bool(at[k]["slip"]) == bool(r["slip"])
            if same: twice += 1; continue
            bad["the same sentence called right and wrong"] += 1; at[k]["clash"] = True; rejects.append(dict(line=l, why="called right and wrong", group=r["group"], slip=None, sentence=k)); continue
        at[k] = r; rows.append(r)
    rows = [r for r in rows if not r.pop("clash", False)]
    P = out / "ustad494/split.json"; led = json.loads(P.read_text(encoding="utf-8")) if P.exists() else {"_": "v494-SIN — hashes only. groups: sha256(seed|group) → side; wall: sentences that no training set may hold; batches: the files read", "seed": SEED, "groups": {}, "wall": [], "lens": [], "batches": []}
    seen = seen_keys(); side = split(rows + rejects, led["groups"], seen)
    n = lambda s, f=lambda r: True: sum(1 for r in rows if side[r["group"]] == s and f(r)); say = print
    say("lines %d · accepted %d · twice in the file %d · form not right %d" % (len(L), len(rows), twice, sum(bad.values())))
    for k, v in bad.most_common(): say("  %-46s %d" % (k, v))
    say("%-8s %9s %7s %8s %16s %12s %15s" % ("half", "sentences", "right", "faulty", "with correction", "with iʿrāb", "offices read"))
    for s in ("open", "closed"): say("%-8s %9d %7d %8d %16d %12d %15d" % (s, n(s), n(s, lambda r: not r["slip"]), n(s, lambda r: r["slip"]), n(s, lambda r: r["slip"] and r["slip"].get("right")), n(s, lambda r: r.get("irab")), n(s, lambda r: r.get("office"))))
    say("seen by us before, so open: %d · without any vowel sign: %d · faulty with a name of respect (never shown to a learner): %d" % (sum(1 for r in rows if r["group"] in seen or key(r["sentence"]) in seen), sum(1 for r in rows if not MARKS.search(r["sentence"])), sum(1 for r in rows if r.get("noShow"))))
    if A.check: say("only checked: nothing was written"); return 0
    F = {"open": out / ("ustad494/owner-open%s.jsonl" % tag), "closed": out / ("locked_ustad494%s.jsonl" % tag)}
    if any(f.exists() for f in F.values()): raise SystemExit("REFUSED: batch %d is written already (a new file of his: --batch %d)" % (A.batch, A.batch + 1))
    if not rows: raise SystemExit("no line could be read: nothing was written")
    (out / "ustad494").mkdir(parents=True, exist_ok=True); order = sorted(rows, key=lambda r: sha(SEED + "|row|" + r["sentence"])); hs = {}
    for s, f in F.items():
        R = [r for r in order if side[r["group"]] == s]
        f.write_text("".join(json.dumps(dict(id="owner%s-%s:%d" % (tag, s, i + 1), **{k: v for k, v in r.items() if k != "group"}, seen=s == "open"), ensure_ascii=False) + "\n" for i, r in enumerate(R)), encoding="utf-8"); hs[s] = hashlib.sha256(f.read_bytes()).hexdigest()
        J = [x for x in rejects if side[x["group"]] == s]
        if J: f.with_name(f.stem + "_rejects.jsonl").write_text("".join(json.dumps(dict(line=x["line"], why=x["why"]), ensure_ascii=False) + "\n" for x in J), encoding="utf-8")
    led["groups"].update({sha(SEED + "|" + g): s for g, s in side.items()}); led["wall"] = sorted(set(led["wall"]) | {wall_hash(t) for r in rows for t in (r["sentence"], r.get("mended")) if t})
    led["lens"] = sorted(set(led["lens"]) | {len(key(t).split()) for r in rows for t in (r["sentence"], r.get("mended")) if t})
    led["batches"].append({"batch": A.batch, "file_sha256": hashlib.sha256(raw).hexdigest(), "open": n("open"), "closed": n("closed"), "sha256": hs}); P.write_text(json.dumps(led, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    say("written: %s, %s (closed: nobody opens it), split.json" % tuple(str(f.relative_to(out)) for f in F.values())); say("closed half sha256 %s" % hs["closed"])
    say("his own file still holds both halves: do not open it, keep it out of the repository"); return 0


if __name__ == "__main__": sys.exit(main())
