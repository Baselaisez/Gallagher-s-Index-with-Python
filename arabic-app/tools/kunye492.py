#!/usr/bin/env python3
"""v492-KAY — what the reader is told about where a text comes from.

`content/kunye492.json` holds, set by hand, the kind of every text (asil: the book's own words; yeniden: a retelling in our words; bizim: written by us), the
work, the page, whose vowels it carries and what was changed. The manifests' `attribution` stays as it is: it is the workshop's record, with file names and
sentence numbers. `about()` turns the two into what a page shows: one line under the title (`l`), six short lines (`r`) and the long note, said to a reader (`en`,
`tr`, `ar`). `tools/build_prototype.py` calls it; a note that still speaks of a file, a project owner or a sentence «s11» stops the build.

    python3 tools/kunye492.py            check all packages (exit 1 with the list of faults)
    python3 tools/kunye492.py show ID    print what the reader sees of one text
"""
import glob, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILE = ROOT / "content" / "kunye492.json"
LANGS = ("tr", "en")
MONTHS = {"tr": "Ocak Şubat Mart Nisan Mayıs Haziran Temmuz Ağustos Eylül Ekim Kasım Aralık".split(),
          "en": "January February March April May June July August September October November December".split()}
PATH = r"(?:(?:research|content|tools|docs|prototype)/[\w./*-]*[\w*]|[\w*-]+\.(?:txt|jsonl?|docx?|pdf|py|md|html|js))(?::\d+(?:[-–]\d+)?)?"
SN = r"s\d+[a-z]?"
SLIST = rf"{SN}(?:\s*(?:[-–,;/]|ve|and|ile|to|\+)\s*{SN})*"


def data():
    return json.loads(FILE.read_text(encoding="utf-8"))


def day(iso, lang):
    y, m, d = (int(x) for x in iso.split("-"))
    return f"{d} {MONTHS[lang][m - 1]} {y}"


# ---------- the long note, said to a reader ----------
WHOLE = {
    "tr": [
        (rf"Pasajın aynısı {PATH}, şâhit {PATH} dosyasındadır\.", "Pasajın ve şâhidinin aynısını kaynağıyla birlikte saklıyoruz."),
        (rf"Pasajın aynısı,? (?:Şâmile sayfasıyla, |sayfasıyla, )?{PATH} dosyasındadır(?: \({PATH} dosyasından\))?\.", "Pasajın aynısını sayfa numarasıyla saklıyoruz."),
        (rf"Elektronik metnin tamamı {PATH} dosyasındadır(?: \({PATH} ile kuruldu\))?\.", "Elektronik metnin tamamını saklıyoruz."),
        (rf"(?P<h>[Pp])asajlar {PATH} dosyasındadır:", r"\g<h>asajları kaynağıyla saklıyoruz:"),
        (rf"Bu parça (\d{{4}}-\d\d-\d\d)'da lafzıyla alındı \(v\d+-\w+, {PATH}\) ve v\d+-\w+'d[ae] tahlil edildi\.", lambda m: f"Bu parça {day(m[1], 'tr')}'da kitaptan lafzıyla alındı ve ondan sonra tahlil edildi."),
        (r"\s*reviewStatus: pending-scholarly-review\.?", " Bir hocanın onayını bekliyor."),
        (r"İZİN — proje sahibinin kendi sözleriyle beyanı \((\d{4}-\d\d-\d\d)\):", lambda m: f"İZİN: uygulamanın sahibinin kendi sözleriyle beyanı ({day(m[1], 'tr')}):"),
        (r"[Pp]roje sahibinin verdiği Karaçi baskısından", "Karaçi baskısından"),
        (r"Proje sahibi", "Uygulamanın sahibi"), (r"proje sahibi", "uygulamanın sahibi"),
        (r" ?[(,;]? ?v358-T emsali", ""),
    ],
    "en": [
        (rf"The exact passage is in {PATH}, the witness in {PATH}\.", "We keep the exact passage and its witness with their source."),
        (rf"The exact passage(?:, with its (?:Shamela )?page,)? is in {PATH}(?: \(from {PATH}\))?\.", "We keep the exact passage with its page number."),
        (rf"The whole e-text is {PATH}(?: \(built by {PATH}\))?\.", "We keep the whole e-text."),
        (rf"the passages are in {PATH}:", "we keep the passages with their source:"),
        (rf"The span was imported verbatim on (\d{{4}}-\d\d-\d\d) \(v\d+-\w+, {PATH}\) and analysed in v\d+-\w+\.", lambda m: f"The passage was taken word for word from the book on {day(m[1], 'en')} and analysed after that."),
        (r"\s*reviewStatus: pending-scholarly-review\.?", " It awaits a scholar's review."),
        (r"PERMISSION — the project owner's statement, in his words \((\d{4}-\d\d-\d\d)\):", lambda m: f"PERMISSION: the statement of the app's owner, in his words ({day(m[1], 'en')}):"),
        (r"The project owner", "The app's owner"), (r"the project owner", "the app's owner"),
        (r"the page images the owner uploaded", "page images of the print"), (r"the owner's supplied page", "that page"),
        (r" ?[(,;]? ?(?:after )?the v358-T precedent", ""),
    ],
}
TR_CASE = {"deki": "cümledeki", "daki": "cümledeki", "teki": "cümledeki", "taki": "cümledeki", "de": "cümlede", "da": "cümlede", "te": "cümlede", "ta": "cümlede", "in": "cümlenin", "ın": "cümlenin", "un": "cümlenin", "ün": "cümlenin",
           "nin": "cümlenin", "nın": "cümlenin", "nun": "cümlenin", "nün": "cümlenin", "e": "cümleye", "a": "cümleye", "ye": "cümleye", "ya": "cümleye", "den": "cümleden", "dan": "cümleden", "ten": "cümleden", "tan": "cümleden",
           "i": "cümleyi", "ı": "cümleyi", "u": "cümleyi", "ü": "cümleyi", "yi": "cümleyi", "yı": "cümleyi", "yu": "cümleyi", "yü": "cümleyi", "le": "cümleyle", "la": "cümleyle", "yle": "cümleyle", "yla": "cümleyle"}


def numbers(t, lang):
    """The sentence numbers of the workshop: a bracket that holds nothing else goes; the rest is said in words."""
    bare = rf"\s*[(\[](?:(?:aslında |yani |i\.e\. |see |bkz\. |sentences? |cümle(?:ler)? )?{SLIST}(?:\s*[,;]\s*)?)+[)\]]"
    t = re.sub(bare, "", t)
    def num(s):
        s = re.sub(r"(\d)\s*[-–]\s*s?(\d)", r"\1–\2", re.sub(r"\bs(\d+)([a-z]?)", r"\1\2", s))
        return re.sub(r"\s*/\s*", ", ", s)
    if lang == "tr":
        def one(m):
            n = num(m["l"]); many = bool(re.search(r"[–,]| ve | ile ", n)); c = TR_CASE.get((m["c"] or "").lower(), "cümle")
            c = c.replace("cümle", "cümleler", 1) if many else c
            c = c.replace("cümlelerye", "cümlelere").replace("cümleleryi", "cümleleri").replace("cümlelernin", "cümlelerin").replace("cümlelerde", "cümlelerde").replace("cümleleryle", "cümlelerle")
            return (f"{m['b']}. bölüm, " if m["b"] else "") + f"{n}. {c}"
        return re.sub(rf"(?:\b(?P<b>\d+):)?\b(?P<l>{SN}(?:(?:\s*[-–/]\s*|, | ve ){SN})*)(?:['’](?P<c>[a-zıüöçşğ]+))?", one, t)
    def one(m):
        n = num(m["l"]); many = bool(re.search(r"[–,]| and ", n))
        return (f"chapter {m['b']}, " if m["b"] else "") + ("sentences " if many else "sentence ") + n
    return re.sub(rf"(?:\b(?:sentences? )?(?P<b>\d+):)?\b(?P<l>{SN}(?:(?:\s*[-–/]\s*|, | and ){SN})*)", one, t)


def reader_note(text, lang, fixes=()):
    t = text
    for old, new in fixes:
        if old not in t:
            raise ValueError(f"a correction no longer meets its place: «{old[:80]}»")
        t = t.replace(old, new)
    for rx, to in WHOLE.get(lang, ()):
        t = re.sub(rx, to, t)
    # a file named in passing: «(file)», «(file, …)», «SOURCE: file — …»
    t = re.sub(rf"\s*\({PATH}\)", "", t); t = re.sub(rf"\({PATH}[,;] ", "(", t); t = re.sub(rf"((?:KAYNAK|SOURCE): ){PATH}(?: —|,) ", r"\1", t)
    if lang in LANGS:
        t = numbers(t, lang)
    return re.sub(r"[ \t]{2,}", " ", re.sub(r"\s+([.,;:])(?=\s|$)", r"\1", t)).strip()


# what must not stand in a note a reader sees
BAD = [("a file", re.compile(PATH)), ("the project owner", re.compile(r"proje(?:nin)? sahib|project owner|For the owner|Sahibine:|\bthe owner uploaded|the owner's (?:upload|supplied)", re.I)),
       ("a sentence number", re.compile(rf"(?<![\w’'])s\d+\b")), ("a workshop word", re.compile(r"reviewStatus|\bv\d{3}-\w+|LLM")),
       ("a ban on the text", re.compile(r"dağıtılamaz|(?:must|may) not be (?:distributed|published)|لَا يُنْشَرُ"))]   # the owner put these books here on 25 Dec 2026: no language may still forbid them (the Arabic note did)


def faults(text):
    return [f"{n}: «…{text[max(0, m.start() - 30):m.end() + 30]}…»" for n, rx in BAD for m in [rx.search(text)] if m]


# ---------- the line and the six lines ----------
def about(sid, attribution, D, seal=None):
    s = D["stories"].get(sid)
    if not s:   # a package built alone (a user's upload): its note, without a line; a full build stops at check()
        return {l: reader_note(t, l) for l, t in attribution.items()}
    w = D["works"].get(s.get("w"), {}); out = {k: v for k, v in attribution.items() if k == "ar"}
    line, rows = {}, {}
    for l in LANGS:
        T = D["texts"][l]; work = s.get("line_" + l) or w.get(l, ""); page = s.get("p_" + l, "")
        short = page.split(",")[0] + {"tr": " ve başka yerler", "en": " and elsewhere"}[l] if s.get("w") == "kuran" and page.count(",") >= 2 else page   # the line under the title; the six lines name every place
        by, ed = s.get("by_" + l) or w.get("by_" + l, ""), s.get("ed_" + l) or w.get("ed_" + l, "")
        read = seal_line(D, seal, l) if seal else T["wait"]
        line[l] = " · ".join(x for x in (T["kind"][s["k"]].upper() if l == "en" else T["kind"][s["k"]].replace("i", "İ").upper(), ", ".join(x for x in (work, short) if x), read) if x)
        rows[l] = [work, by, "; ".join(x for x in (ed, page) if x), T["c"][s["c"]], T["v"][s["v"]], (T["seal"].format(name=seal["name"], date=day(seal["date"], l)) if seal.get("show", True) else read + ".") if seal else T["unread"]]
        note = s.get("note_" + l)
        raw = note if note else attribution.get(l, "")
        out[l] = reader_note(raw, l, s.get("fix_" + l, ()))
    out["k"] = {"t": s["k"], "l": line, "r": rows}
    return out


def seal_line(D, seal, lang):
    return D["texts"][lang]["read"].format(name=seal["name"], date=day(seal["date"], lang))


def packages():
    for p in sorted(glob.glob(str(ROOT / "content/samples/*/manifest.json")) + glob.glob(str(ROOT / "content/user-uploads/*/manifest.json"))):
        m = json.loads(Path(p).read_text(encoding="utf-8")); yield m["id"], m


def check(D=None):
    D = D or data(); bad, n = [], {"asil": 0, "yeniden": 0, "bizim": 0}; seen = set()
    for sid, m in packages():
        seen.add(sid); s = D["stories"].get(sid)
        if not s: bad.append(f"{sid}: no kind set"); continue
        if s.get("k") not in n: bad.append(f"{sid}: unknown kind {s.get('k')}"); continue
        n[s["k"]] += 1
        if s.get("w") and s["w"] not in D["works"]: bad.append(f"{sid}: unknown work {s['w']}"); continue
        if s["k"] == "asil" and (s["c"] in ("retold", "retold2", "ours", "gather") or not s.get("w")): bad.append(f"{sid}: a received text needs its work, and is not «{s['c']}»")
        if s["k"] == "yeniden" and s["c"] not in ("retold", "retold2") or s["k"] == "bizim" and s["c"] not in ("ours", "gather"): bad.append(f"{sid}: kind {s['k']} with change {s['c']}")
        # the note's own first words must not say another kind
        head = (m["attribution"].get("tr") or m["attribution"].get("en", ""))[:160]
        if re.search(r"LAFZIYLA AKTARILAN|MERVÎ", head) and s["k"] != "asil" or re.search(r"YENİDEN ANLATIM", head) and s["k"] != "yeniden": bad.append(f"{sid}: the note's first words do not say «{s['k']}»")
        try: a = about(sid, {k: v for k, v in m["attribution"].items() if k in ("ar", "en", "tr")}, D)
        except (ValueError, KeyError) as e: bad.append(f"{sid}: {e}"); continue
        for l in LANGS:
            if not a[l]: bad.append(f"{sid} {l}: no note")
            for t in [a[l], a["k"]["l"][l], *a["k"]["r"][l]]: bad += [f"{sid} {l}: {x}" for x in faults(t)]
            words = len(" ".join(a["k"]["r"][l]).split())
            if words > 60: bad.append(f"{sid} {l}: the six lines have {words} words, 60 at most")
            if len(a["k"]["l"][l]) > 110: bad.append(f"{sid} {l}: the line has {len(a['k']['l'][l])} letters")
        bad += [f"{sid} ar: {x}" for x in faults(a.get("ar", ""))]
    bad += [f"{x}: in {FILE.name}, but there is no such package" for x in D["stories"] if x not in seen]
    return bad, n


if __name__ == "__main__":
    if sys.argv[1:2] == ["show"]:
        D = data(); m = dict(packages())[sys.argv[2]]; print(json.dumps(about(sys.argv[2], m["attribution"], D), ensure_ascii=False, indent=1)); sys.exit()
    bad, n = check(); print("\n".join(bad)); print(f"{sum(n.values())} texts: {n['asil']} original, {n['yeniden']} retold, {n['bizim']} ours; {len(bad)} faults"); sys.exit(1 if bad else 0)
