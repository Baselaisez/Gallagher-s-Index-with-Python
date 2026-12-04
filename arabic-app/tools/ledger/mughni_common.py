"""v368-M (tag mughni368) — Mughnī al-labīb: reading research/sources/mughni-al-labib-src.txt into its eight bābs, Bāb 1's entries (the
mufradāt) and their enumerations (shared by mughni_toc.py, mughni_join.py and the ledgers). The e-text carries MECHANICAL vowels and no
punctuation: the LETTERS are the witness — fold() drops harakāt and folds the alif forms, and keeps a map back to the file's own characters,
so every stored line is cut from the file itself (an exact substring)."""
import re, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, "research/sources/mughni-al-labib-src.txt")
HAR = re.compile(r'[ً-ْٰـ]')
def key(s): return re.sub(r'[أإآٱ]', 'ا', HAR.sub('', s)).replace('ى', 'ي').replace('ة', 'ه')
def bare(s): return HAR.sub('', s)

def fold(s):
    """(folded text, map: folded index → index in s). Harakāt / tatwīl dropped, alif forms → ا, ى → ي, ة → ه."""
    out = []; mp = []
    for i, c in enumerate(s):
        if HAR.match(c): continue
        if c in 'أإآٱ': c = 'ا'
        elif c == 'ى': c = 'ي'
        elif c == 'ة': c = 'ه'
        out.append(c); mp.append(i)
    mp.append(len(s))
    return ''.join(out), mp

def lines():
    """[(shamela page, printed page, line)] for every text line of the matn (the e-text has no ḥāshiya)."""
    out = []; p = pr = None
    for l in open(SRC, encoding="utf-8").read().split("\n"):
        m = re.match(r'=== p\. (\d+) \(([^)]*)\)', l)
        if m: p, pr = int(m.group(1)), m.group(2); continue
        if p is not None and l.strip() and l.strip() != "--- hashiya ---": out.append((p, pr, l))
    return out

def printed(p):
    """the Shamela edition's printed page of a Shamela page: +11 to p. 196, +12 from p. 197 (the page divs say so; p. 5's «1316» is the
    e-text's slip for 16)."""
    return p + (11 if p <= 196 else 12)

BABS = [("الباب الاول", "في تفسير المفردات وذكر أحكامها"), ("الباب الثاني", "في تفسير الجمل وذكر أقسامها وأحكامها"),
        ("الباب الثالث", "في ذكر ما يتردد بين المفردات والجمل وهو الظرف والجار والمجرور وذكر أحكامهما"),
        ("الباب الرابع", "في ذكر أحكام يكثر دورها ويقبح بالمعرب جهلها"),
        ("الباب الخامس", "في ذكر الأوجه التي يدخل على المعرب الخلل من جهتها"),
        ("الباب السادس", "في التحذير من أمور اشتهرت بين المعربين والصواب خلافها"),
        ("الباب السابع", "في كيفية الإعراب"), ("الباب الثامن", "في ذكر أمور كلية يتخرج عليها ما لا ينحصر من الصور الجزئية")]

def babs(L):
    """the eight bābs: the line that IS «الباب …» (after the muqaddima's list, pp. 2–3) → [(n, start idx, end idx)]"""
    st = []
    for i, (p, pr, l) in enumerate(L):
        if p < 6: continue
        k = key(l.strip())
        for n, (a, _) in enumerate(BABS):
            if k == a and len(st) == n: st.append(i)
    assert len(st) == 8, st
    return [(n + 1, st[n], st[n + 1] if n + 1 < 8 else len(L)) for n in range(8)]

# ── Bāb 1: the entries. (title as the book heads it [letters], form, form_v [OURS], kind, anchor, mode)
#   anchor = the folded first words of the entry; mode «=» the line IS the anchor, «^» the line starts with it, «~» it stands inside a
#   line (the e-text ran the heading into the text). kind: h = ḥarf, i = ism, hi = both, f = fiʿl / mixed (as the book's first line says).
ENTRIES = [
 ("الألف المفردة", "أ", "أَ", "^", "الالف المفرده تاتي علي وجهين"),
 ("آ بالمد", "آ", "آ", "~", "ابالمد حرف لنداء البعيد"),
 ("أيا", "أيا", "أَيَا", "~", "ايا حرف كذلك"),
 ("أجل", "أجل", "أَجَلْ", "~", "اجل بسكون اللام حرف جواب"),
 ("إذن", "إذن", "إِذَنْ", "=", "اذن"),
 ("إن المكسورة الخفيفة", "إن", "إِنْ", "=", "ان المكسوره الخفيفه"),
 ("أن المفتوحة الهمزة الساكنة النون", "أن", "أَنْ", "=", "ان المفتوحه الهمزه الساكنه النون"),
 ("إن المكسورة المشددة", "إن", "إِنَّ", "=", "ان المكسوره المشدده"),
 ("أن المفتوحة المشددة النون", "أن", "أَنَّ", "=", "ان المفتوحه المشدده النون"),
 ("أم", "أم", "أَمْ", "=", "ام"),
 ("أل", "أل", "أَلْ", "=", "ال"),
 ("أما بالفتح والتخفيف", "أما", "أَمَا", "=", "اما بالفتح والتخفيف"),
 ("أما بالفتح والتشديد", "أما", "أَمَّا", "=", "اما بالفتح والتشديد"),
 ("إما المكسورة المشددة", "إما", "إِمَّا", "=", "اما المكسوره المشدده"),
 ("أو", "أو", "أَوْ", "=", "او"),
 ("ألا بفتح الهمزة والتخفيف", "ألا", "أَلَا", "=", "الا بفتح الهمزه والتخفيف"),
 ("إلا بالكسر والتشديد", "إلا", "إِلَّا", "=", "الا بالكسر والتشديد"),
 ("ألا بالفتح والتشديد", "ألا", "أَلَّا", "=", "الا بالفتح والتشديد"),
 ("إلى", "إلى", "إِلَى", "=", "الي"),
 ("إي بالكسر والسكون", "إي", "إِي", "=", "اي بالكسر والسكون"),
 ("أي بالفتح والسكون", "أي", "أَيْ", "=", "اي بالفتح والسكون"),
 ("أي بفتح الهمزة وتشديد الياء", "أي", "أَيّ", "=", "اي بفتح الهمزه وتشديد الياء"),
 ("إذ", "إذ", "إِذْ", "=", "اذ"),
 ("إذ ما", "إذ ما", "إِذْ مَا", "=", "اذ ما"),
 ("إذا", "إذا", "إِذَا", "=", "اذا"),
 ("ايمن", "ايمن", "ايْمُنُ", "=", "ايمن"),
 ("الباء المفردة", "ب", "بِ", "^", "الباء المفرده حرف جر"),
 ("بجل", "بجل", "بَجَلْ", "=", "بجل"),
 ("بل", "بل", "بَلْ", "=", "بل"),
 ("بلى", "بلى", "بَلَى", "=", "بلي"),
 ("بيد", "بيد", "بَيْدَ", "=", "بيد"),
 ("بله", "بله", "بَلْهَ", "=", "بله"),
 ("التاء المفردة", "ت", "تَ", "^", "التاء المفرده محركه"),
 ("ثم", "ثم", "ثُمَّ", "^", "ثم ويقال فيها فم"),
 ("ثم بالفتح", "ثم", "ثَمَّ", "=", "ثم بالفتح"),
 ("جير", "جير", "جَيْرِ", "^", "جير بالكسر علي اصل التقاء الساكنين"),
 ("جلل", "جلل", "جَلَلْ", "=", "جلل"),
 ("حاشا", "حاشا", "حَاشَا", "^", "حاشا علي ثلاثه اوجه"),
 ("حتى", "حتى", "حَتَّى", "=", "حتي"),
 ("حيث", "حيث", "حَيْثُ", "=", "حيث"),
 ("خلا", "خلا", "خَلَا", "^", "خلا علي وجهين"),
 ("رب", "رب", "رُبَّ", "^", "رب حرف جر خلافا للكوفيين"),
 ("السين المفردة", "س", "سَ", "^", "السين المفرده حرف يختص بالمضارع"),
 ("سوف", "سوف", "سَوْفَ", "=", "سوف"),
 ("سي", "سي", "سِيّ", "=", "سي"),
 ("سواء", "سواء", "سَوَاء", "=", "سواء"),
 ("عدا", "عدا", "عَدَا", "^", "عدا مثل خلا فيما ذكرناه"),
 ("على", "على", "عَلَى", "=", "علي"),
 ("عن", "عن", "عَنْ", "=", "عن"),
 ("عوض", "عوض", "عَوْضُ", "=", "عوض"),
 ("عسى", "عسى", "عَسَى", "=", "عسي"),
 ("عل بلام خفيفة", "عل", "عَلُ", "=", "عل بلام خفيفه"),
 ("عل بلام مشددة مفتوحة أو مكسورة", "عل", "عَلَّ", "=", "عل بلام مشدده مفتوحه او مكسوره"),
 ("عند", "عند", "عِنْدَ", "=", "عند"),
 ("غير", "غير", "غَيْر", "^", "غير اسم ملازم للاضافه في المعني"),
 ("الفاء المفردة", "ف", "فَ", "^", "الفاء المفرده حرف مهمل"),
 ("في", "في", "فِي", "=", "في"),
 ("قد", "قد", "قَدْ", "^", "قد علي وجهين حرفيه وستاتي واسميه"),
 ("قط", "قط", "قَطُّ", "=", "قط"),
 ("الكاف المفردة", "ك", "كَ", "^", "الكاف المفرده جاره وغيرها"),
 ("كي", "كي", "كَيْ", "=", "كي"),
 ("كم", "كم", "كَمْ", "=", "كم"),
 ("كأي", "كأي", "كَأَيٍّ", "=", "كاي"),
 ("كذا", "كذا", "كَذَا", "=", "كذا"),
 ("كلا", "كلا", "كَلَّا", "=", "كلا"),
 ("كأن", "كأن", "كَأَنَّ", "=", "كان"),
 ("كل", "كل", "كُلّ", "=", "كل"),
 ("كلا وكلتا", "كلا وكلتا", "كِلَا وَكِلْتَا", "=", "كلا وكلتا"),
 ("كيف", "كيف", "كَيْفَ", "=", "كيف"),
 ("اللام المفردة", "ل", "لِ", "^", "اللام المفرده ثلاثه اقسام"),
 ("لا", "لا", "لَا", "=", "لا"),
 ("لات", "لات", "لَاتَ", "=", "لات"),
 ("لو", "لو", "لَوْ", "=", "لو"),
 ("لولا", "لولا", "لَوْلَا", "=", "لولا"),
 ("لوما", "لوما", "لَوْمَا", "=", "لوما"),
 ("لم", "لم", "لَمْ", "=", "لم"),
 ("لما", "لما", "لَمَّا", "=", "لما"),
 ("لن", "لن", "لَنْ", "=", "لن"),
 ("ليت", "ليت", "لَيْتَ", "=", "ليت"),
 ("لعل", "لعل", "لَعَلَّ", "=", "لعل"),
 ("لكن مشددة النون", "لكن", "لَكِنَّ", "=", "لكن مشدده النون"),
 ("لكن ساكنة النون", "لكن", "لَكِنْ", "=", "لكن ساكنه النون"),
 ("ليس", "ليس", "لَيْسَ", "=", "ليس"),
 ("ما", "ما", "مَا", "^", "ما تاتي علي وجهين اسميه وحرفيه"),
 ("من", "من", "مِنْ", "=", "من"),
 ("من", "من", "مَنْ", "=", "من"),
 ("مهما", "مهما", "مَهْمَا", "=", "مهما"),
 ("مع", "مع", "مَعَ", "=", "مع"),
 ("متى", "متى", "مَتَى", "=", "متي"),
 ("منذ ومذ", "منذ ومذ", "مُنْذُ وَمُذْ", "=", "منذ ومذ"),
 ("النون المفردة", "ن", "", "^", "النون المفرده تاتي علي اربعه اوجه"),
 ("نعم", "نعم", "نَعَمْ", "=", "نعم"),
 ("الهاء المفردة", "ه", "", "^", "الهاء المفرده علي خمسه اوجه"),
 ("ها", "ها", "هَا", "=", "ها"),
 ("هل", "هل", "هَلْ", "=", "هل"),
 ("هو", "هو", "هُوَ", "=", "هو"),
 ("الواو المفردة", "و", "وَ", "^", "الواو المفرده انتهي مجموع ما ذكر من اقسامها"),
 ("وا", "وا", "وَا", "=", "وا"),
 ("الألف", "ا", "", "^", "والمراد هنا الحرف الهاوي"),
 ("الياء المفردة", "ي", "", "^", "الياء المفرده تاتي علي ثلاثه اوجه"),
 ("يا", "يا", "يَا", "^", "حرف موضوع البعيد لنداء"),
]
# the book's letter chapters inside Bāb 1 («حرف الباء» …), each a line of its own
HARF_CH = re.compile(r'^حرف (الالف|الباء|التاء|الثاء|الجيم|الحاء المهمله|الخاء المعجمه|الراء|السين المهمله|العين المهمله|الغين المعجمه|الفاء|القاف|الكاف|اللام|الميم|النون|الهاء|الواو|الياء)$')

def entries(L, b1):
    """Bāb 1's entries in order: dict(title, form, form_v, start, end, at [char offset of the entry's first word in its line], chapter)."""
    _, a, z = b1; out = []; i = a; ch = ""
    chap_at = {j: m.group(1) for j in range(a, z) for m in [HARF_CH.match(key(L[j][2].strip()))] if m}
    for (title, form, fv, mode, anc) in ENTRIES:
        hit = None
        j = i
        while j < z:
            f, mp = fold(L[j][2]); fs = f.strip()
            if mode == "=" and fs == anc: hit = (j, 0); break
            if mode == "^" and fs.startswith(anc): hit = (j, 0); break
            if mode == "~":
                k = f.replace("[", "").find(anc)
                if k >= 0:
                    # map back over the dropped «[»
                    kk = 0; seen = 0
                    for kk, c in enumerate(f):
                        if c == "[": continue
                        if seen == k: break
                        seen += 1
                    hit = (j, mp[kk]); break
            j += 1
        assert hit, ("entry not found", title, anc)
        out.append({"title": title, "form": form, "form_v": fv, "start": hit[0], "at": hit[1], "heading_line": mode == "="})
        i = hit[0] if mode == "~" else hit[0] + 1
    for k, e in enumerate(out):
        nxt = out[k + 1] if k + 1 < len(out) else None
        e["end"] = nxt["start"] if nxt else z
        e["end_at"] = nxt["at"] if (nxt and nxt["at"]) else 0     # the next entry starts INSIDE the line `end` at this offset
        # a letter-chapter heading closes the span
        for j in range(e["start"] + 1, e["end"]):
            if j in chap_at: e["end"] = j; e["end_at"] = 0; break
        cs = [c for j, c in chap_at.items() if j <= e["start"]]
        e["chapter"] = sorted(((j, c) for j, c in chap_at.items() if j <= e["start"]))[-1][1] if cs else ""
    return out

ORD1 = [("فاحدها", "m"), ("فاحدهما", "m"), ("احدها", "m"), ("احدهما", "m"), ("اولها", "m"), ("اولهما", "m"), ("الاول", "m"), ("احداها", "f"), ("احداهما", "f"), ("الاولي", "f")]
ORDN = [["الثاني", "الثانيه"], ["الثالث", "الثالثه"], ["الرابع", "الرابعه"], ["الخامس", "الخامسه"], ["السادس", "السادسه"], ["السابع", "السابعه"],
        ["الثامن", "الثامنه"], ["التاسع", "التاسعه"], ["العاشر", "العاشره"], ["الحادي عشر", "الحاديه عشره"], ["الثاني عشر", "الثانيه عشره"],
        ["الثالث عشر", "الثالثه عشره"], ["الرابع عشر", "الرابعه عشره"], ["الخامس عشر", "الخامسه عشره"], ["السادس عشر", "السادسه عشره"],
        ["السابع عشر", "السابعه عشره"], ["الثامن عشر", "الثامنه عشره"], ["التاسع عشر", "التاسعه عشره"], ["العشرون", None],
        ["الحادي والعشرون", "الحاديه والعشرون"], ["الثاني والعشرون", "الثانيه والعشرون"]]
_alts = [(w, 1, g) for w, g in ORD1] + [(w, n + 2, g) for n, ws in enumerate(ORDN) for w, g in zip(ws, "mf") if w]
_alts.sort(key=lambda x: -len(x[0]))
_W = "|".join(w for w, _, _ in _alts)
# a line that opens with an ordinal: an optional counter «٣ - » / «٢ - و ٣ », an optional wāw / fāʾ (the e-text once writes «واالثاني»)
_NOUN = r'(?:(?:الوجه|النوع|القسم|الموضع|المعني|الضرب|الحاله|الامر) )?'
ORD_RE = re.compile(r'^(?P<c>\s*(?:[0-9٠-٩]+ - (?:و [0-9٠-٩]+ )?)?)(?P<w>وا(?=ال)|[وف])?' + _NOUN + '(?P<o>' + _W + r')(?= |$)')
CNT_RE = re.compile(r'^\s*([0-9٠-٩]{1,2}) - (?!\()')
_DIG = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")
LIST_INTRO = re.compile(r'(معان|اقسام|اوجه|وجهين|وجهان|وجها|انواع|نوعان|حالات)')
ORD_IN = re.compile(r' (و)(' + _W + r')(?= )')
_N = {w: (n, g) for w, n, g in _alts}
def ordinal(line):
    """(n, char offset in the line where the item starts [after a «N - » counter], offset after the ordinal, gender) if the line opens
    with an ordinal. A FIRST item never carries a wāw / fāʾ («والأولى أن …» = it is better; «فالأول كقوله» looks back)."""
    f, mp = fold(line); m = ORD_RE.match(f)
    if not m:
        c = CNT_RE.match(f)                      # «٢ - واستفهامية …»: a bare counter (gender «c»); the caller decides if it is a list
        return (int(c.group(1).translate(_DIG)), mp[c.end()], mp[c.end()], "c") if c else None
    n, g = _N[m.group("o")]
    if n == 1 and m.group("w"): return None
    return n, mp[m.end("c")], mp[m.end("o")], g

NUMW = {"وجهين": 2, "وجهان": 2, "قسمين": 2, "قسمان": 2, "نوعين": 2, "نوعان": 2, "ضربين": 2, "ضربان": 2, "معنيان": 2, "معنيين": 2, "امرين": 2, "امران": 2,
        "ثلاثه": 3, "ثلاث": 3, "اربعه": 4, "اربع": 4, "خمسه": 5, "خمس": 5, "سته": 6, "ست": 6, "سبعه": 7, "سبع": 7, "ثمانيه": 8, "ثمان": 8, "تسعه": 9, "تسع": 9,
        "عشره": 10, "عشر": 10}
def declared(intro):
    """the count a run's opening line declares («على أربعة أوجه» → 4; «لأربعة عشر معنى» → 14), or 0."""
    k = key(intro); ws = k.split()
    for i, w in enumerate(ws):
        w = re.sub(r'^[لبو]', '', w) if w not in NUMW else w
        if w in NUMW:
            n = NUMW[w]
            if n >= 3 and i + 1 < len(ws) and ws[i + 1] in ("عشر", "عشره"): return n + 10
            if w in ("عشر", "عشره") and i > 0: continue
            return n
    if "اثني عشر" in k or "اثنا عشر" in k: return 12
    if "احد عشر" in k or "احدي عشره" in k: return 11
    if "اثنان وعشرون" in k: return 22
    return 0

def inline_next(line, after, n, g):
    """«… والثالث …» INSIDE a line that itself opened with the item before it (the e-text ran two items together): the offset of the
    wāw and of the end of the ordinal, if the ordinal n (same gender) stands after char offset `after`."""
    f, mp = fold(line)
    for m in ORD_IN.finditer(f):
        nn, gg = _N[m.group(2)]
        if nn == n and gg == g and mp[m.start(1)] > after: return mp[m.start(1)], mp[m.end(2)]
    return None

def runs(L, a, z, a_at=0, z_at=0):
    """the enumerations in L[a:z] (nested): each run = {k, parent run, parent item, depth, intro idx, gender, items: [{n, idx, pos, end,
    stop idx, stop pos}]}. An item continues its run when its number is the next (or the one after: the book joins «الثاني والثالث»)
    and its gender is the run's; its text runs to the next item of ITS run."""
    out = []; stack = []
    for i in range(a, z):
        line = L[i][2]
        if i == z - 1 and z_at: pass
        o = ordinal(line)
        if not o: continue
        n, pos, end, g = o
        if i == a and pos < a_at: continue
        if g == "c":                             # a bare counter opens a list only under a line that announces one; continues only its own
            if n == 1 and not (i - 1 >= a and LIST_INTRO.search(key(L[i - 1][2])) and len(L[i - 1][2]) < 200): continue
            if n > 1 and not (stack and any(r["g"] == "c" and r["items"][-1]["n"] == n - 1 for r in stack)): continue
        if n == 1:
            # a run that has reached the count its opening line declared is closed
            while stack and stack[-1].get("decl") and stack[-1]["items"][-1]["n"] >= stack[-1]["decl"]: stack.pop()
            r = {"k": len(out), "decl": declared(L[i - 1][2]) if i - 1 >= a else 0, "intro": i - 1 if i - 1 >= a else None, "depth": len(stack), "g": g,
                 "parent": stack[-1]["k"] if stack else None, "parent_item": len(stack[-1]["items"]) - 1 if stack else None,
                 "items": [{"n": 1, "idx": i, "pos": pos, "end": end}]}
            out.append(r); stack.append(r)
        else:
            d = len(stack) - 1
            while d >= 0 and not (stack[d]["g"] == g and stack[d]["items"][-1]["n"] < n <= stack[d]["items"][-1]["n"] + (1 if g == "c" else 2)): d -= 1
            if d < 0: continue
            del stack[d + 1:]
            stack[d]["items"].append({"n": n, "idx": i, "pos": pos, "end": end})
        # two items run together on one line
        r = stack[-1]
        while True:
            if r["g"] == "c": break
            last = r["items"][-1]; nx = inline_next(line, last["end"], last["n"] + 1, r["g"])
            if not nx: break
            r["items"].append({"n": last["n"] + 1, "idx": i, "pos": nx[0], "end": nx[1]})
    for r in out:
        for k, it in enumerate(r["items"]):
            nx = r["items"][k + 1] if k + 1 < len(r["items"]) else None
            it["stop"] = nx["idx"] if nx else None; it["stop_pos"] = nx["pos"] if nx else None
    return out
