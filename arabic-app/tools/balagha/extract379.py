# -*- coding: utf-8 -*-
"""(v379-BAL) figure → example → book:page → the author's words, cut from the balāgha books of the Shamela dump.

  python3 -I tools/balagha/extract379.py --dl DIR --quran quran_bare.jsonl --out rows.jsonl [--wall wall.bin] [--ml DIR_OF_ML_TOOLS]

DIR holds one folder a book (toc.jsonl, pages.jsonl); it stays in the scratch. The text is DATA. What is taken: the page body, letters and vowels
as printed; footnotes are another field and are not read; note marks («١», (٢)) are cut. A chapter's figure comes from books379.py.
A row = one example: a verse (lines with « ... »), a Qurʾān quotation (the longest run of the project's own copy; stored as sūra:āya and words i–j,
never as the print's text), or a phrase after a cue («كقولك», «نحو»). `cue` = the author's own words tie it to the figure; `loose` = it merely stands
in the chapter; `bad` = he blames it (عيب، قبيح، فساد). The Maʿāhid is read apart: there each verse has its own «والشاهد فيه …».
Walled rows (evaluation sets, by digest) are dropped by machine and only counted."""
import argparse, collections, hashlib, json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import books379 as K
SPAN = re.compile(r'<span[^>]*id=toc-(\d+)[^>]*>'); TAG = re.compile("<[^>]+>")
NOTE = re.compile(r"\s*(?:«[0-9٠-٩]+»|\([0-9٠-٩]+\)|(?<=[ء-يً-ْ\"”»؟!.،])[0-9٠-٩]{1,2}(?=[\s.:،؛\"]|$))")
AR = re.compile("[ء-ي]"); DROP = {"باب", "تنبيهات", "تنبيه", "مدخل", "فصل", ""}
CONT = re.compile("^(و?من |و?مثال|امثله|و?اقسام|ضرباه|وجهاه|احسن|كثرته|الضرب|القسم|الوجه|الحكم|البحث|المطلب|النوع|الطرف|المرتبه|التقسيم|الكيفيه|الصوره|المثال|التعريف|المذهب|النكته|التنبيه|الفصل (الاول|الثاني|الثالث|الرابع|الخامس) في (الطرفين|الوجه|الغرض|الاحوال|الاداه)|و?باعتبار|وقد يعود|اما |او |والثاني|الاولي|الثاني|الثالثه|طرفاه|ووجه|\\[?(علاقه|اعتبار ما|انواع|اقسام|اغراض)|دقيقه في الوجه|فهي باعتبار|وهي باعتبار|والاستعاره)")
RESET = re.compile("المسند|الاسناد|^الفن|خاتم|^الباب|علم المعاني|علم البيان|علم البديع|الانشاء|الطلب|السرق|الحقيقه|الوضع|متعلقات|المحسنات|الجامع$|^تذنيب|قد يطلق|^لو |الشرط|القاعده الرابعه|الجزء|الامتحان|الافتتاح")
BADT = re.compile("عيب|عيوب|فساد|قبح|قبيح")
STRONG = re.compile("(كقول|كما قال|مثل قول|مثل قول|ومثل|مثاله|مثال ذلك|ومنه|ومنها|من ذلك|نحو|فمن |ومن (امثل|شواهد|احسن|بديع|جيد|لطيف|غريب|مليح|محاسن|مستحسن|لطائف|عجيب|شعر|ال)|بديعي|بيت |الشاهد|قوله|وقول|قول |وكذلك|وانشد)")
WEAK = re.compile("(ترجم|ولد |توفي|مات |اخباره|دخل علي|حكي ان|يحكي|كتب الي|اجتمع|فاجاب|مطلعها|اولها|بعده|قبله|بعدها|قبلها|يليه|المعارض|يجيب|عارض|معني البيت|روايه|روي |ومنها\\s*:?$)")
BADI = re.compile("بديعيه|بديعيتي|بيت (الشيخ )?(صفي|العز|عز|ابن حجه|المقري|العلوي|الطبري|بديع)")
BADX = re.compile("(و?من (عيوب|معيب|قبيح|رديء|ردئ|بارد|سيء|فاسد)|و?مما (عيب|يعاب|قبح|انكر)|عيب علي|ومن بعيد الاستعار|المستهجن|القبيح)")

def stream(d):
    T = {}
    for l in open(d / "toc.jsonl", encoding="utf-8"): t = json.loads(l); T[t["shamela_title_id"]] = t["title_text"]
    out, pos, marks, secs = [], 0, [], []
    P = [json.loads(l) for l in open(d / "pages.jsonl", encoding="utf-8")]
    P.sort(key=lambda p: p["shamela_page_id"])      # two books (2458, 8407) come from the dump with ~100 pages out of order each
    for p in P:
        marks.append((pos, p["part"], p["page_num"], p["shamela_page_id"])); body = p["body"]; last = 0
        for m in TAG.finditer(body):
            out.append(body[last:m.start()]); pos += m.start() - last; last = m.end(); s = SPAN.match(m.group(0))
            if s: secs.append((pos, int(s.group(1)), T.get(int(s.group(1)), "")))
        out.append(body[last:] + "\r"); pos += len(body) - last + 1
    return "".join(out), marks, secs

def chapters(b, d):
    """→ text, page marks, [(start, end, kind, heading, blamed)]"""
    t, marks, secs = stream(d); S = []
    for p, k, n in secs:
        n = n.strip()
        if K.fold(n) in DROP: continue
        j = p
        while j > 0 and t[j - 1] in " *[(«-–.ـ0123456789٠١٢٣٤٥٦٧٨٩": j -= 1
        if j > 0 and t[j - 1] != "\r":            # a heading matched inside a sentence by the dump's maker: look for its own line, else leave it out
            q = t.find("\r" + n, p, p + 9000)
            if q < 0: continue
            p = q + 1
        S.append((p, k, n))
    S.sort(); ov = K.OVER.get(b, {}); tree = b in K.TREE; out = []; cur = None; bad = False; on = True
    lo, hi = K.RANGE.get(b, (0, 10 ** 9))
    for i, (p, k, n) in enumerate(S):
        e = S[i + 1][0] if i + 1 < len(S) else len(t); f = K.fold(n)
        if k in ov: cur = ov[k]; bad = bool(BADT.search(f))
        else:
            x = K.by_name(n); sub = [v for r, v in K.SUB if re.search(r, re.sub("^و", "", f).strip())] if tree else []
            if sub: x = sub[0]
            if not x and b in K.RESET and (re.search(K.RESET[b], f) or re.search(K.RESET[b], n)): cur = None; bad = False; continue
            if x: cur = x; bad = bool(BADT.search(f))
            elif CONT.search(f) and cur: bad = bool(BADT.search(f))
            elif tree and not RESET.search(f): pass
            else: cur = None; bad = False
        if cur and lo <= k <= hi: out.append((p, e, cur, n, bad))
    return t, marks, out

class Quran:
    def __init__(self, path):
        self.w = []; self.raw = []; self.at = []; self.ix = collections.defaultdict(list)
        for l in open(path, encoding="utf-8"):
            r = json.loads(l)
            for i, w in enumerate(r["t"].split()): self.w.append(self.f(w)); self.raw.append(w); self.at.append((r["s"], r["a"], i))
        self.pos = {a: i for i, a in enumerate(self.at)}
        for i in range(len(self.w) - 1): self.ix[(self.w[i], self.w[i + 1])].append(i)
    @staticmethod
    def f(w): return re.sub("[ويا]", "", K.fold(w).replace(" ", "").replace("ء", "").replace("ئ", "").replace("ؤ", "")) or K.fold(w)
    def longest(self, W):
        """the longest run from W[0]: → (words matched, start) ; both orthographies are compared without the weak letters"""
        F = [self.f(w) for w in W]; best = (0, None); k = 0
        if len(F) < 2: return best
        for s in self.ix.get((F[0], F[1]), ()):
            k = 2
            while k < len(F) and s + k < len(self.w) and self.w[s + k] == F[k]: k += 1
            if k > best[0]: best = (k, s)
        return best

def page_of(marks, p):
    lo, hi = 0, len(marks) - 1
    while lo < hi:
        m = (lo + hi + 1) // 2
        if marks[m][0] <= p: lo = m
        else: hi = m - 1
    return marks[lo]
def clean(s): return " ".join(NOTE.sub("", s.replace("\x0c", " ")).split())
def words(s): return [w for w in re.split(r"\s+", re.sub(r"[^ء-ْٰٱ\s]", " ", s)) if AR.search(w)]
HEMI = re.compile(r"^\W*(.{6,90}?)\s*(?:\.\.\.|=|\*)\s*(.{6,110}?)\W*$")
def verse(line, eq):
    l = clean(re.sub("//.*?//", "", line)); m = HEMI.match(l)
    if not m or ("=" in l and not eq): return None
    a, z = m.group(1).strip(" ()\"«»-"), m.group(2).strip(" ()\"«».-،")
    a = re.sub(r"^[0-9٠-٩]+\s*-\s*\(?", "", a)
    n, k = len(words(a)), len(words(z))
    return (a, z) if 2 <= n <= 10 and 2 <= k <= 11 else None
QCUE = re.compile("(تعالى|سبحانه|﷿|﷾|عز وجل|التنزيل|جلّ? وعلا|عزّ? من قائل|القرآن|الآية)")
PCUE = re.compile("(?:كقولك|كقولهم|كما تقول|كقولنا|مثل قولك|مثل قولهم|نحو قولك|نحو قولهم|نحو)\\s*:?\\s*[\"«(]\\s*([^\r\".،؛:()»﴿]{5,70})[\"»)]")      # the print's own quotation marks on both sides: without them a cut runs into the author's sentence

def rows_of(b, d, Q):
    t, marks, C = chapters(b, d); key = K.BOOKS[b][0]; eq = b == 1862; seen = set()
    def put(p, kind, form, text, intro, com, head, bad, **x):
        m = page_of(marks, p)
        if int(m[2] or 0) >= K.CUT.get((b, kind), 10 ** 9): return None
        f = K.fold(intro); h = K.fold(com)[:60]
        cue = bool(BADI.search(f)) or bool(STRONG.search(f[-70:])) and not WEAK.search(f[-90:])
        r = dict(book=key, sid=b, vol=m[1], page=m[2], spage=m[3], kind=kind, head=head, form=form, text=text, intro=intro[-140:], comment=com[:260], cue=cue,
                 bad=bad or bool(BADX.search(f[-80:])), **x)
        k = (kind, K.fold(text)[:50] or text)
        if k in seen: return None
        seen.add(k); return r
    for s, e, kind, head, bad in C:
        lines = []; p = s
        for l in t[s:e].split("\r"): lines.append((p, l)); p += len(l) + 1
        lines = [(p, l) for p, l in lines if l.strip()]; i = 0; prose = head; first = True
        while i < len(lines):
            v = verse(lines[i][1], eq)
            if v:
                j = i; V = []
                while j < len(lines) and verse(lines[j][1], eq): V.append(verse(lines[j][1], eq)); j += 1
                nxt = clean(lines[j][1]) if j < len(lines) else ""
                r = put(lines[i][0], kind, "verse", " / ".join(a + " … " + z for a, z in V[:4]), clean(prose), nxt, head, bad, lines=len(V))
                if r: yield r
                i = j; prose = nxt if j < len(lines) else ""; continue
            raw = lines[i][1]; prose = raw; txt = clean(raw)
            # the Qurʾān: from each word after a cue or an opening bracket, the longest run of the project's copy, three words at least (two inside ﴿ ﴾)
            toks = [(m.start(), m.group(0)) for m in re.finditer(r"[ء-ْٰٱ]+", raw)]; k = 0
            while k < len(toks) - 1:
                before = raw[max(0, toks[k][0] - 60):toks[k][0]]; br = bool(re.search(r"﴿\W*$", before)); cu = bool(QCUE.search(before))
                if br or cu:
                    n, at = Q.longest([w for _, w in toks[k:k + 60]])
                    if n >= (2 if br else 3 if 'عالى' in before[-14:] else 4) and at is not None:
                        end = toks[k + n - 1][0] + len(toks[k + n - 1][1]); x, y = Q.at[at], Q.at[at + n - 1]
                        r = put(lines[i][0] + toks[k][0], kind, "quran", "%d:%d:%d-%d:%d:%d" % (x + y), clean(raw[:toks[k][0]]), clean(raw[end:]), head, bad, words=n)
                        if r: yield r
                        k += n; continue
                k += 1
            for m in PCUE.finditer(raw):
                x = clean(m.group(1)); w = words(x)
                if 2 <= len(w) <= 9 and Q.longest(w)[0] < 3 and "تعالى" not in x and "قول" not in x:
                    r = put(lines[i][0] + m.start(1), kind, "prose", x, clean(raw[:m.start(1)]), clean(raw[m.end():]), head, bad)
                    if r: yield r
            i += 1

# ── the Maʿāhid: number - (verse) … «والشاهد فيه» + the author's word for it (kinds: books379.MAAHID)
def maahid(d, Q):
    t, marks, _ = stream(d); N = [(m.start(), m) for m in re.finditer(r"(?:^|\r)\s*([0-9٠-٩]{1,3}) - (\([^\r]+)", t)]
    for i, (p, m) in enumerate(N):
        e = N[i + 1][0] if i + 1 < len(N) else len(t); blk = t[p:e]; s = re.search("و?َ?ا?ل?ْ?شَّ?اهِ?د[^\r]{0,12}(فِي|فيه)", blk)
        if not s: s = re.search("شَّاهِد", blk)
        V = []
        for l in t[m.start(2):e].split("\r")[:6]:
            v = verse(l, False)
            if v: V.append(v)
            elif V or not l.startswith("("): break
        mk = page_of(marks, m.start(2)); com = clean(blk[s.start():s.start() + 420].split("\r\r")[0]) if s else ""
        no = int(m.group(1)); pg = (no, int(mk[2] or 0)); k = K.MAAHID_P[pg] if pg in K.MAAHID_P else K.MAAHID.get(no)
        yield dict(book="abbasi", sid=2458, vol=mk[1], page=mk[2], spage=mk[3], no=int(m.group(1)), form="verse", text=" / ".join(a + " … " + z for a, z in V) or clean(m.group(2)), comment=com, cue=bool(s), **({"kind": k} if k else {}))

def main():
    ap = argparse.ArgumentParser(); [ap.add_argument(x) for x in ("--dl", "--quran", "--out", "--wall", "--ml")]; A = ap.parse_args()
    Q = Quran(A.quran); n = collections.Counter(); hit = None
    if A.wall:
        sys.path.insert(0, A.ml); import ft_round3 as R, ft_iarab372 as I
        raw = pathlib.Path(A.wall).read_bytes(); G = {raw[i:i + 8] for i in range(0, len(raw), 8)}
        if I.locked_grams() is None or not G: sys.exit("!! the wall is not up")
        hit = lambda w: R.hit(w, G) or bool(I.locked_hit(w))
    with open(A.out, "w", encoding="utf-8") as o:
        for b, meta in K.BOOKS.items():
            d = pathlib.Path(A.dl) / str(b)
            for r in (maahid(d, Q) if b == 2458 else rows_of(b, d, Q)):
                if r["form"] == "quran":
                    x = [int(v) for v in re.split("[:-]", r["text"])]; lo = Q.pos[(x[0], x[1], x[2])]; W = [w for w in Q.raw[lo:lo + r["words"]]]
                else: W = re.sub("[^ء-ي ]", " ", re.sub("[ً-ْٰـ]", "", r["text"].replace("ٱ", "ا"))).split()
                if hit and hit(W): n["walled " + r["form"]] += 1; continue
                if len(W) < 4: r["short"] = True      # a wall cannot see so short a text: never a training row
                r["role"] = meta[5]; r["id"] = r["book"] + ":" + hashlib.sha1(("%s|%s|%s" % (r.get("kind"), r["spage"], K.fold(r["text"]) or r["text"])).encode()).hexdigest()[:10]
                n[r["book"]] += 1; o.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(json.dumps(n, ensure_ascii=False))
if __name__ == "__main__": main()
