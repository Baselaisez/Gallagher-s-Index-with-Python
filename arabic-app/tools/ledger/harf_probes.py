"""v368-M (tag mughni368) — the two particle books as FEEDERS: shared by jana_ledger.py and mughni_ledger.py.

  auto_jana(toc) / auto_mughni(toc) — for every listed sense with a prose example or an āya of the book's own, a probe
      {id, s: the example's letters as printed, w: the word that carries the particle}; verse is not probed (reason kept).
  judge(row concept, line, …) — what the engine's line for that word says about the sense:
      applied   the line names the sense, alone;
      offered   it names it beside another face («أو …»);
      by sense  the line is right on the grammar (the concept's «cls») and the sense is one only the MEANING decides
                (content/rules/harf_concepts.json, s = 1): left to the reader, honestly;
      open ⚠    the line is silent on a sense the letters decide, or says another;
      unprobed  no example the engines can read (a verse, a single word, no example).
A probe typed as printed (no vowels) that misses is still ⚠, flagged `as_typed` — a hand probe with OUR vowels (jana_probes.json /
mughni_probes.json, `sv`, never shown) overrides it."""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HAR = re.compile(r'[ً-ْٰـ]')
def key(s): return re.sub(r'[أإآٱ]', 'ا', HAR.sub('', s)).replace('ى', 'ي').replace('ة', 'ه')
def bare(s): return HAR.sub('', s)
OFF = re.compile(r'(^|[^ء-ي])(او|وقيل|ويجوز)([^ء-ي]|$)')
STOP = set("كان كل كتبت كذا كما كيف كم كي كلا كانت كنت بل بعد بين بعض بلي لا لم لن لو لكن ليس ليت لعل لما لولا لوما في فلان فلا وقد ولا وما وان ولم ولو ولكن الا ان او ام اي اذا اذ الي انما اما".split())
PROCL = {"ب": "ب", "ل": "ل", "ك": "ك", "ف": "ف", "و": "و", "س": "س", "ت": "ت"}

def concepts():
    C = json.load(open(os.path.join(ROOT, "content/rules/harf_concepts.json"), encoding="utf-8"))["concepts"]
    R = [(c, re.compile(c[1])) for c in C]
    def of(label):
        k = key(label)
        if not k.strip(): return None
        for c, rx in R:
            if rx.search(k): return c
        return None
    return of

def find_w(form, s):
    """the word of example s that carries the particle `form` (letters): the word itself (a leading و / ف / ل / ا allowed), a word that
    wears it (ب ل ك ف و س ت as proclitics; إنّ / كأنّ / لعلّ … with a pronoun), or the hamza's word."""
    f = key(form); ws = [w for w in re.split(r'\s+', bare(s).strip()) if w]
    ks = [key(re.sub(r'[^ء-ي]', '', w)) for w in ws]
    hz = form[0] if form[:1] in "أإ" else ""     # the hamza's seat keeps إنْ and أنْ apart (both e-texts write it)
    def seat(w):
        m = re.match(r'^[وفل]?([أإ])', w); return (not hz) or (not m) or m.group(1) == hz
    for forms in ([f], [f.replace(" ", "")]):
        for w, k in zip(ws, ks):
            if (k in forms or (len(k) > len(f) and k[1:] in forms and k[0] in "وفلا")) and seat(w): return w
    if f in ("ان", "كان", "لعل", "ليت", "لكن", "من", "عن", "في", "الي", "علي", "مع", "حتي", "رب", "الا"):
        for w, k in zip(ws, ks):
            m = re.match(r'^[وف]?(' + f + r')(ه|ها|هم|هما|هن|ك|كم|كما|كن|ي|ني|نا|ما)$', k)
            if m and seat(w): return w
        if f in ("الي", "علي"):
            for w, k in zip(ws, ks):
                if re.match(r'^[وف]?' + f[:-1] + r'ي(ه|ها|هم|هما|هن|ك|كم|كما|كن|نا)?$', k): return w
    if f == "ا":       # the hamza
        for w, k in zip(ws, ks):
            if re.match(r'^ا', k) and re.match(r'^[أآ]', w) and len(k) > 2: return w
    if f in PROCL:
        for w, k in zip(ws, ks):
            if k.startswith(f) and len(k) >= 3 and k not in STOP: return w
            if len(k) >= 4 and k[0] in "وف" and k[1:].startswith(f) and f not in "وف" and k[1:] not in STOP: return w
    return None

def jana_example(line):
    """al-Janā's own example in an item's line: the first « " … " » (an āya or a quoted sentence), else what follows «نحو / كقولك»."""
    m = re.search(r'"\s*([^"]{3,120}?)\s*"', line)
    if m: return m.group(1).strip()
    m = re.search(r'(?:نحو|كقولك|تقول|كقولهم)\s*:?\s*([^.،:؛"]{4,80})[.،]', line)
    return m.group(1).strip() if m else None

_JORD = re.compile(r'(?:^|(?<=[.:] ))و?(?:الأول|الثاني|الثالث|الرابع|الخامس|السادس|السابع|الثامن|التاسع|العاشر|الحادي عشر|الثاني عشر|الثالث عشر|الرابع عشر|القسم \S+)\s*:', re.M)
def jana_window(src, e, line):
    """the item's own text in the source: its line and what follows to the next «الثاني: …» of the book (at most 700 characters)."""
    a = src.find(f'=== p. {e["pages"][0]} ('); q = src.find(line, max(a, 0))
    if q < 0: return line
    t = src[q + len(line):q + len(line) + 700]; t = re.sub(r'=== p\. [^\n]*===', ' ', t)
    m = _JORD.search(t); t = t[:m.start()] if m else t
    return line + " " + t.replace("\n", " ")

def auto_jana(toc, skip=(), src=None):
    out = []
    if src is None: src = open(os.path.join(ROOT, "research/sources/al-jana-al-dani-src.txt"), encoding="utf-8").read()
    for e in toc["harfs"]:
        for k, r in enumerate(e["enumerations"]):
            if r["kind"] != "senses": continue
            for it in r["items"]:
                i = f'{e["id"]}.{k}.{it["n"]}'
                if i in skip: continue
                ex = jana_example(it["line"]) or jana_example(jana_window(src, e, it["line"]))
                if not ex: out.append({"id": i, "why": "no prose example or āya in the item's text"}); continue
                if ex not in src: out.append({"id": i, "why": "the example spans a line break"}); continue
                if len(ex.split()) < 2: out.append({"id": i, "why": "a single word"}); continue
                w = find_w(e["form"], ex)
                if not w: out.append({"id": i, "why": "the particle's word not found in the example"}); continue
                out.append({"id": i, "s": ex, "w": w})
    return out

def auto_mughni(toc, skip=()):
    out = []
    for e in toc["entries"]:
        for r in e["enumerations"]:
            if r["kind"] != "senses": continue
            for it in r["items"]:
                i = f'{e["id"]}.{r["k"]}.{it["n"]}'
                if i in skip: continue
                sh = it.get("shahid")
                if not sh: out.append({"id": i, "why": "no shāhid cut for the item"}); continue
                if sh["kind"] == "verse": out.append({"id": i, "why": "a verse"}); continue
                ex = bare(sh["ar"] + (" " + sh["cont"] if sh.get("cont") else ""))
                if len(ex.split()) < 2: out.append({"id": i, "why": "a single word"}); continue
                w = find_w(e["form"], ex)
                if not w: out.append({"id": i, "why": "the particle's word not found in the example"}); continue
                out.append({"id": i, "s": ex, "w": w})
    return out

def judge(c, res, re_hand=None):
    """(status, warn) for a probe's result res = {k, line}; c = the row's concept (or None); re_hand = a hand probe's own key."""
    if res["k"] < 0: return "unprobed", False, "the engine split the example otherwise (word not found)"
    line = res["line"]; rx = re_hand or (c[4] if c else "")
    if rx and re.search(rx, line): return ("offered" if OFF.search(line) else "applied"), False, ""
    if c and c[5]:
        if not c[6] or re.search(c[6], line): return "by sense", False, ""
        return "open", True, "the line does not give the particle's class"
    if not rx: return "unprobed", False, "no key of ours for this sense (the label is not in the concept table)"
    return "open", True, ""
