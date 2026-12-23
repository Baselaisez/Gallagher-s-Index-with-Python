#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/eval/iarab379.py — v379-FED: «word → office → case → governor» rows from classical iʿrāb books of the Shamela dump, by RULE.

  ayni    Badr al-Dīn al-ʿAynī (d. 855 H), «المقاصد النحوية في شرح شواهد شروح الألفية» (dump 5225): each shāhid is a verse, and its
          section «الإعراب» goes through it word by word («قوله: "دليلًا": مفعول ثان لتخذت»).
  farid   al-Muntajab al-Hamadhānī (d. 643 H), «الكتاب الفريد في إعراب القرآن المجيد» (dump 8404). The verse is NOT taken from the
          book: the text is the project's own copy (content/eval/roles_train.jsonl), TRAIN sūras only.

  python3 -I tools/eval/iarab379.py ayni|farid PAGES.jsonl TOC.jsonl --out ROWS.jsonl [--wall W]     one JSON line a sentence, the row form
          of iarab372_*_train.jsonl + book, genre, page; a word: {i, w, cls, role, case, gov, src:[{book, page, phrase}]}, or {alt:[…]}.
  python3 -I tools/eval/iarab379.py sample ROWS.jsonl --n 100 --seed S                               the hand sheet

A row is one word the author NAMES and gives an office in the very next words. Not read: a word standing twice in the sentence, an office
of two words together, a clause's office. A hedge, a second view, «يروى» → the word goes into `alt` with no role. Gates: iarab372_common.gate
(the word's own letters and vowels must not refute the office). `case` is the case the office demands, `caseSaid` where the author says it.
The pages are data: run with `python3 -I`; whole books are never committed."""
import argparse, bisect, collections, hashlib, json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools/eval")); sys.path.insert(0, str(ROOT / "tools/ml"))
import iarab372_common as C
H, letters = C.H, C.letters
_shown = C.shown_case
def shown_case(w):
    """as iarab372_common, but a dual or a sound plural does not show its case by the vowel of its nūn («اثْنَيْنِ» is not jarr)"""
    v = re.sub("[ۖ-ۭ]", "", w)
    if len(letters(w)) >= 5 and re.search("(?:َيْنِ|ِينَ|ِيْنَ|انِ|َيْن|ِين)$", v): return None
    if len(letters(w)) >= 5 and re.search("ُو?ْ?نَ$", v) and letters(w).endswith("ون"): return "raf"
    return _shown(w)
C.shown_case = shown_case
A, B = C.A, C.B
BOOKS = {"ayni": (5225, "العيني، المقاصد النحوية", "verse"), "farid": (8404, "المنتجب الهمذاني، الكتاب الفريد", "quran")}
VERSION = "v379-1"

# ── the page ────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
FN = re.compile(r"\(?¬[0-9٠-٩]+\)?|\((?:[0-9٠-٩]{1,3})\)(?!﴾)")
def clean(b, keep_no=False):
    b = re.sub(r"<span[^>]*data-type=.title.[^>]*>(.*?)</span>", lambda m: "\r§%s§\r" % re.sub("<[^>]+>|[\r\n]", " ", m.group(1)), b or "", flags=re.S)
    b = re.sub(r"<[^>]+>", " ", b)
    b = re.sub(r"\(?¬[0-9٠-٩]+\)?" if keep_no else FN, "", b)
    return b.replace("\n", "\r")
def book_text(path, keep_no=False):
    """→ (the whole text, [start offset], [(vol, page, shamela page)])"""
    P = sorted((json.loads(l) for l in open(path, encoding="utf-8") if l.strip()), key=lambda p: p["shamela_page_id"])
    t, off, pg = [], [], []; n = 0
    for p in P:
        x = clean(p["body"], keep_no) + " "; off.append(n); pg.append((p.get("part"), p.get("page_num"), p["shamela_page_id"])); t.append(x); n += len(x)
    return "".join(t), off, pg
def page_at(off, pg, i):
    v, p, s = pg[bisect.bisect_right(off, i) - 1]; return "%s:%s" % (v, p) if v else str(p)

# ── the statement ───────────────────────────────────────────────────────────────────────────────────────────────────────────────
KW = "كان|كانت|يكون|تكون|يكن|تكن|ليس|ليست|لست|صار|اصبح|اصبحت|امسي|امست|اضحي|ظل|ظلت|بات|زال|يزال|دام|كاد|كادت|يكاد|عسي|اوشك|يوشك|ما|لا|لات"
IW = "ان|لكن|كان|لعل|ليت|لا"
MAP = [(r"المفعوليه", "المفعول به"), (r"علي الحاليه", "علي الحال"), (r"علي الفاعليه", "علي انه فاعل"), (r"علي المصدريه", "علي المصدر"), (r"علي التعليل", "علي انه مفعول له"),
       (r"مفعول (?:نائب|ناب|ينوب|قام) (?:عن|مناب|مقام) الفاعل", "نائب فاعل"), (r"مفعول (?:به )?لم يسم فاعله", "نائب فاعل"), (r"مفعول (?:به )?ما لم يسم فاعله", "نائب فاعل"), (r"مفعول (?:اقيم|قائم) مقام الفاعل", "نائب فاعل"),
       (r"علي النداء", "علي انه منادي"), (r"علي التمييز", "علي التمييز"), (r"مرفوع بالابتداء", "رفع بالابتداء"), (r"علي الابتداء", "بالابتداء")]
LEAD = {"كلام", "اضافي", "اسم", "مرفوع", "منصوب", "مجرور", "نصب", "رفع", "جر", "بالنصب", "بالرفع", "بالجر", "علي", "انه", "انها", "لانه", "لانها", "وهو", "وهي", "هو", "هي", "ايضا", "وقع", "في", "محل", "موضع", "موصوله", "موصول", "النصب", "الرفع", "الجر", "مضاف"}
CLAUSE = re.compile(r"^(?:و?هي |و?هو )?(?:جمله|الجمله|جار ومجرور|الجار|يتعلق|متعلق|تعلق|اي |فعل وفاعل|فعل ومفعول|مبتدا وخبر|ابتداء وخبر|مبتدا وخبره|فعل وفاعله)")
def reads(st, ctx):
    """the statement after the named word → {'role','at','end','ref'} | {'cls':'verb'} | None. ctx: 'kana' | 'inna' | 'mub' | None, what «اسمه / خبره» speaks of"""
    b = re.sub(r"\s+", " ", re.sub("[^ء-ي\\s«»،,.:؛()\"]", " ", H(st))).strip(" :،,؛")
    b = re.split(r"[.؛]", b)[0]; b = re.sub(r"^(?:هنا |ههنا |هاهنا |ايضا )?(?:ب(?:ال)?(?:نصب|رفع|جر|خفض)\s*[،:]?\s*)(?=[ء-ي])(?!ب|الاضاف|الابتدا|الفاعل|المفعول|النون)", "", b); b = re.sub(r"^(?:انتصابه|وانتصابه|انتصب) ", "نصب ", b)
    for x, y in MAP: b = re.sub(x, y, b)
    b = re.sub(r"^((?:كلام اضافي )?(?:مرفوع |منصوب )?(?:لانه |علي انه )?)(مفعول|فاعل)(?:ها|هما|هم)(?=[^ء-ي]|$)", r"\1\2ه", b)
    if re.match(r"(?:هو )?فعل (?:ماض|مضارع|امر|مستقبل)" + B, b) or re.match(r"جمله من الفعل والفاعل", b): return {"cls": "verb", "at": 0}
    if CLAUSE.match(b): return None
    if re.match(r"(?:كلام اضافي )?(?:مرفوع (?:لانه|علي انه) )?اسم(?:ه|ها)" + B, b):
        if ctx == "kana": return {"cls": "noun", "role": "ismKana", "gov": "ctx", "b": b}
        if ctx == "inna": return {"cls": "noun", "role": "ismInna", "gov": "ctx", "b": b}
        return None
    if re.match(r"(?:كلام اضافي )?(?:ال)?خبر(?:ه|ها)?" + B + r"(?! (?:ل|ال|مبتدا|بعد|ان|" + KW + "))", b):
        r = {"kana": "khabarKana", "inna": "khabarInna", "mub": "khabar"}.get(ctx)
        return {"cls": "noun", "role": r, "gov": "ctx", "b": b} if r else None
    if re.match(r"(?:كلام اضافي )?خبر بعد خبر", b):
        r = {"kana": "khabarKana", "inna": "khabarInna", "mub": "khabar"}.get(ctx); return {"cls": "noun", "role": r, "gov": "ctx", "b": b} if r else None
    if re.match(r"(?:جمع|بفتح|بضم|بكسر|بالفتح|بالضم|بالكسر|بتشديد|بتخفيف|اي|بالجر|بالرفع|بالنصب)" + B + r"[^،,]{0,40}[،,]\s*و?", b): b = re.sub(r"^[^،,]*[،,]\s*و?(?=[ء-ي])", "", b)
    best = None
    for k, rx in C.CLAIMS:
        m = rx.search(b)
        if m and (best is None or m.start() < best[1]): best = (k, m.start(), m.end())
    if not best: return None
    pre = re.sub("[^ء-ي ]", " ", b[:best[1]]).split()
    if len(pre) > 5 or any(w not in LEAD for w in pre) or re.search("[،,.:؛]", b[:best[1]]): return None
    if re.match(r"\s*(?:ال)?(?:ضمير|مضمر|مستتر|محذوف|مقدر)", b[best[2]:]) and best[0] not in ("khabar", "maful"): return None
    if best[0] == "mubtada" and re.match(r"\s*و(?:ال)?خبر(?! ه)" + B, b[best[2]:]): return None
    if re.match(r"(?:و?ال)?(?:مفعول|خبر|فاعل|مبتدا)(?:ه|ها)?(?: به| الاول| الثاني)? (?:محذوف|مضمر|مقدر|مستتر)", b[best[1]:].strip()) and "خبر مبتدا" not in b[:best[2] + 8]: return None      # «المفعول محذوف»: the office of what is NOT there
    if best[0] == "maful" and re.match(r"\s*(?:ال|لل|بال)?قول", b[best[2]:]): return None
    return {"cls": "noun", "role": best[0], "b": b, "at": best[1], "end": best[2]}
def said_case(b):
    for c, rx in C.CASEW:
        m = rx.search(b)
        if m and len(b[:m.start()].split()) <= 4: return c
GOV = {"fail": r"فاعل (?:ل|ب)?(?:قوله )?«?([ء-ي]{2,})", "maful": r"مفعول(?: به)?(?: اول| ثان| ثاني| ثالث| الاول| الثاني)? ل(?:قوله )?«?([ء-ي]{2,})", "naib": r"فاعل ل(?:قوله )?«?([ء-ي]{2,})", "khabar": r"خبر (?:ل|عن )(?:قوله )?«?([ء-ي]{2,})",
       "atf": r"علي (?:قوله )?«?([ء-ي]{2,})", "nat": r"(?:صفه|نعت) ل(?:قوله )?«?([ء-ي]{2,})", "badal": r"بدل من (?:قوله )?«?([ء-ي]{2,})", "hal": r"حال من (?:قوله )?«?([ء-ي]{2,})", "ismKana": r"اسم «?([ء-ي]{2,})", "khabarKana": r"خبر «?([ء-ي]{2,})",
       "ismInna": r"اسم «?([ء-ي]{2,})", "khabarInna": r"خبر «?([ء-ي]{2,})", "tawkid": r"(?:توكيد|تاكيد) ل(?:قوله )?«?([ء-ي]{2,})", "zarf": r"ظرف ل(?:قوله )?«?([ء-ي]{2,})", "lah": r"مفعول له ل«?([ء-ي]{2,})", "mutlaq": r"مصدر (?:مؤكد )?ل«?([ء-ي]{2,})"}
WHO = re.compile(A + r"(?:قال|وقال|وعند|عند|ذهب|وذهب|زعم|وزعم|اختار|وروي|روي|ويروي|يروي|ورواه|قلت|تقديرها|المشهور)" + B)
TWO = re.compile(A + r"(?:يحتمل|ويحتمل|تحتمل|محتمل|يجوز|ويجوز|وجهان|وجهين|اوجه|وجوه|قيل|وقيل|ويروي|يروي|وروي|روي|قرئ|وقرئ|قراءه|لك ان|ولك|ان شئت|والثاني|احدهما|والاولي|الاصح|والاصح|فيكون|وعلي هذا|وتكون|او" + B + r" (?:علي|بدل|نعت|صفه|حال|خبر|مبتدا|عطف|مفعول|ظرف|تمييز|مصدر|منصوب|مرفوع|يكون|تكون))" + B)
def where(ws, x, ctx=None):
    """the ONE place of the named word in the sentence; its own prefix may be left out by the author"""
    s = letters(x)
    if len(s) < 2: return None
    L = [letters(w) for w in ws]; hit = [i for i, l in enumerate(L) if l == s]
    if not hit and len(s) >= 3: hit = [i for i, l in enumerate(L) if l in ("و" + s, "ف" + s, "ا" + s)]
    return hit[0] if len(hit) == 1 else None
def label(ws, x, st, whole, ctx, page, book, last_verb, mub, stats, more=""):
    """one named word → (index, entry) or None"""
    w1 = x.split()
    if len(w1) >= 2 and not re.match(r"[\s:،؛]*كلام إضافي", st) or len(w1) > 5: return None      # several words: only an annexation named whole («كلام إضافي»), and the office is its first word's
    r = reads(st, ctx)
    if r is None: return None
    i = where(ws, w1[0])
    if i is None: stats["the named word stands nowhere, or twice, in the sentence"] += 1; return None
    if len(w1) >= 2 and [letters(w) for w in ws[i + 1:i + len(w1)]] != [letters(w) for w in w1[1:]]: return None
    ph = "«%s» " % x + re.split(r"[.؛\r]", st)[0].strip(" :،"); ph = " ".join(re.sub(r"\s+", " ", ph).split()[:16])
    src = {"book": book, "page": page, "phrase": ph}
    if r["cls"] == "verb":
        cl, why = C.gate({"cls": "verb", "phrase": ph, "named": "quoted"}, ws[i], ws[i - 1] if i else None)
        return (i, {"cls": "verb", "src": [src]}) if cl else None
    if r["role"] in ("ismInna", "khabarInna") and "بأن" in st[:60] and "اسم" not in st[:60]: stats["«بأن» may be the maṣdar's أَنْ: not read"] += 1; return None
    role0 = r["role"]; c = {"cls": "noun", "role": r["role"], "phrase": ph, "named": "quoted", "pre": "", "at": 0}
    if len(w1) >= 2 or "كلام إضافي" in st[:25]: c["muDaf"] = True
    sc = said_case(r["b"]);
    if sc: c["case"] = sc
    if role0 in ("nat", "mutlaq") and re.search(A + r"(?:صفه|نعت|وصف) (?:ل|ل)?ل?(?:ال)?(?:مصدر|ظرف|زمان|مكان)", r["b"]): stats["«صفة لمصدر محذوف»: naʿt or mafʿūl muṭlaq → alt"] += 1; return i, {"cls": "noun", "alt": ["mutlaq", "nat"], "src": [src]}
    g, why = C.gate(c, ws[i], ws[i - 1] if i else None)
    if g is None: stats["gate: " + why] += 1; return None
    role = g["role"]; e = {"cls": "noun", "role": role}
    if TWO.search(H(whole)) or g.get("alt") or TWO.search(H(more)): stats["two views, or a hedge"] += 1; return i, {"cls": "noun", "alt": [role], "src": [src]}
    need = C.CASE_OF.get(role)
    if sc and need and sc != need and role not in ("khabar",): stats["the author's case is not the office's"] += 1; return None
    e["case"] = need or sc or C.shown_case(ws[i])
    if e["case"] is None: e.pop("case")
    if sc: e["caseSaid"] = True
    gv = None; m = re.search(GOV.get(role, "$^"), r["b"])
    if r.get("gov") == "ctx": gv = mub
    elif m:
        k = where(ws, m.group(1)); k = where(ws, m.group(1)[1:]) if k is None and m.group(1)[0] in "لب" else k; gv = (k, ws[k]) if k is not None and k != i else None
    elif role in ("maful", "fail", "naib") and re.search(A + r"(?:مفعوله|فاعله)" + B, r["b"]) and last_verb and 0 < i - last_verb[0] <= 4: gv = last_verb
    if role in ("ismKana", "khabarKana") and gv and gv[0] is not None and re.search("كَ?أ", gv[1]): role = e["role"] = {"ismKana": "ismInna", "khabarKana": "khabarInna"}[role]; e["case"] = C.CASE_OF[role]; e.pop("caseSaid", None)
    if role in ("atf", "nat", "badal", "tawkid") and not sc and (re.search("اتٍ?ِ?$", re.sub("[ۖ-ۭ]", "", ws[i])) or re.search("[ء-ي]ّ?َ$", ws[i]) and not re.match("^[وفبلك]?َ?ِ?(?:ال|ٱل)", ws[i])): e.pop("case", None)      # ـاتٍ is naṣb or jarr, and a bare fatḥa may be the jarr of a diptote: the ending alone does not say
    if role == "munada" and C.shown_case(ws[i]) == "raf": e.pop("case", None); e["mabni"] = "damm"
    if role == "mudafIlayh" and i: gv = (i - 1, ws[i - 1])
    if role == "mubtada": e["gov"] = {"w": "الابتداء"}
    elif gv and gv[0] is not None and gv[0] != i: e["of" if role in ("nat", "atf", "badal", "tawkid", "hal") else "gov"] = {"i": gv[0], "w": gv[1]}      # a follower's head and the ḥāl's owner are not its governor
    e["src"] = [src]; return i, e
def merge(row, i, e, stats):
    old = row["lab"].get(i)
    if old is None: row["lab"][i] = e; return
    if e["cls"] != "noun" or old["cls"] != "noun": return
    a = set(old.get("alt", [])) | ({old["role"]} if "role" in old else set()); b = set(e.get("alt", [])) | ({e["role"]} if "role" in e else set())
    if a == b and "role" in old and "role" in e: return
    row["lab"][i] = {"cls": "noun", "alt": sorted(a | b), "src": old["src"] + e["src"]}; stats["one word given two offices → alt"] += 1
HAND = {("ay:1692047", 4): "gov"}      # read by hand: «عَوْنُ الله ألمَرْءَ» — the object is the maṣdar's, not the verb صحّ's; al-ʿAynī only says «مفعوله»
def finish(row):
    lab = row.pop("lab"); [lab[i].pop(k, None) for (d, i), k in HAND.items() if d == row["id"] and i in lab]; row["words"] = [dict({"i": i, "w": w}, **lab.get(i, {})) for i, w in enumerate(row["text"].split())]; row["n"] = len(row["words"])
    return row if any(x.get("role") for x in row["words"]) else None

# ── al-ʿAynī ────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
PART = set("لا لم لن قد ما ان لما اذا اذ لو هل الا كما ثم حتي كي ليس هو هي هما هم هن انا نحن انت انتم من اي".split())
KANAW = set("كان كانت يكون تكون يكن تكن ليس ليست لست كنت كنا كانوا صار اصبح اصبحت امسي امست اضحي ظل ظلت بات زال يزال دام كاد كادت يكاد عسي".split())
QUO = re.compile(r'"([^"\r]{1,40})"|﴿([^﴾\r]{1,40})﴾|(?<![ء-ي])\(([^()\r0-9٠-٩]{2,30})\)')
RUL = re.compile(r"(?:^|[\s،؛.:])[وف]?(انتصاب|نصب|رفع|ارتفاع|جر|انجرار|خفض)\s*(?:قوله)?\s*:?\s*$")
OPENS = re.compile(r"(?:^|[،؛.:\r﴾])\s*(?:و|ف|وكذا|وأما|فأما|ثم)?\s*$|(?:^|[\s،؛.:\r])(?:و|ف)?قوله\s*(?:تعالى|عز وجل|﷿|سبحانه|جل ذكره|جل وعز)?\s*:?\s*$|\s[وف]\s?$")
def subjects(t):
    """[(start, end, the word(s), «نصب / رفع» standing before it, group)] — a quotation is a SUBJECT only where a statement can begin: after a stop, «قوله», «و»;
    after «على, لـ, بـ, من …» it is what the statement speaks of (its governor), and stays inside the statement"""
    out = []
    for m in QUO.finditer(t):
        b = t[max(0, m.start() - 40):m.start()]; r = RUL.search(b); x = re.sub(r"\([٠-٩]+\)", " ", m.group(1) or m.group(2) or m.group(3)).strip()
        if re.search(r"(?:(?:على|من|عن|في|إلى|هو|وهو|وهي|هي|نحو|مثل|بين|مع|بعد|قبل|كما|إن|أن) (?:في )?|[\s،؛.:](?:و?[لبك]))قول(?:ه|ها|هم|ك|نا|ي)?\s*(?:تعالى|﷿)?\s*:?\s*$", b): continue
        if r: out.append((m.start(), m.end(), x, "نصب" if r.group(1) in ("انتصاب", "نصب") else "رفع" if r.group(1) in ("رفع", "ارتفاع") else "جر", m.lastindex))
        elif OPENS.search(b): out.append((m.start(), m.end(), x, "", m.lastindex))
    return out
def ayni(path, toc, stats):
    t, off, pg = book_text(path); out = []
    heads = [(m.start(), m.end(), m.group(1)) for m in re.finditer(r"§([^§]*)§", t)]
    for n, (a, z, ttl) in enumerate(heads):
        if "الشاهد" not in ttl: continue
        end = heads[n + 1][0] if n + 1 < len(heads) else len(t); blk = t[z:end]; stats["shawahid"] += 1
        m = re.search(r"\r\s*أقول", blk)
        if not m: stats["no «أقول»"] += 1; continue
        lines = [re.sub(r"\s+", " ", re.sub(r"\[[^\]]*\]", " ", x)).strip() for x in blk[:m.start()].split("\r")]
        lines = [re.sub(r"^[،,\s(]+|^[0-9٠-٩]+\s*-\s*", "", x) for x in lines]; lines = [x for x in lines if len(letters(x)) > 6]
        if not lines or len(lines) > 3: stats["the verse is not read"] += 1; continue
        if any(".." in x for x in lines) or not any("…" in x for x in lines):      # half a verse: the whole one stands in the poem he quotes below
            half = max(("".join(C.lw(h)) for x in lines for h in re.split("…", x)), key=len)
            full = [q.group(1) for q in re.finditer(r"\r\s*[0-9٠-٩]+\s*-\s*([^\r]*…[^\r]*)", blk[m.start():]) if len(half) > 10 and half in "".join(C.lw(q.group(1))) and ".." not in q.group(1)]
            if full: lines = [re.sub(r"\s+", " ", full[0])]; stats["half verses completed from his own quotation of the poem"] += 1
        verse = re.sub(r"\.{2,}", " ", re.sub("[…؟!:«»\"،,()\\[\\]]", " ", " ".join(lines))).split(); ws = [w for w in verse if letters(w)]
        if not 3 <= len(ws) <= 40: stats["the verse is not read"] += 1; continue
        g = re.search(r"\r\s*(?:الإعراب|الاعراب)\s*:?", blk)
        if not g: stats["no section «الإعراب»"] += 1; continue
        e = re.search(r"\r\s*(?:و?الاستشهاد|الاستشهاد فيه|والاستشهاد)", blk[g.end():]); sec = blk[g.end(): g.end() + e.start() if e else len(blk)]
        base = z + g.end(); row = {"id": "ay:%s" % (z,), "book": "ayni", "shamela_dump": 5225, "genre": "verse", "page": page_at(off, pg, base), "head": re.sub(r"\s+", " ", ttl).strip(), "split": "train", "text": " ".join(ws), "lab": {}}
        stats["verses with an iʿrāb section"] += 1
        S = [x for x in subjects(sec) if x[4] == 1]; ctx = None; lastv = None; who = None
        for k, (s0, s1, x, rul, _) in enumerate(S):
            nx = S[k + 1][0] if k + 1 < len(S) else len(sec); st = sec[s1:nx]; st = rul + " " + st.lstrip(" :") if rul else st; hs = H(st); lx = letters(x); i = where(ws, x.split()[0]) if x.split() else None
            tail = re.search(r"\r|\.", sec[nx:]); whole = st
            # the sentences elsewhere in the section that speak of the word again
            more = " ".join(q for q in re.split(r"[.\r]", sec) if '"%s"' % x in q and TWO.search(H(q)))
            if re.match("^[وف]?َ?كَ?أ", x) and letters(x).endswith("كان"): ctx = "inna"; who = (i, ws[i]) if i is not None else None      # «كأن» and «كان» have the same letters here
            elif re.match(r"[\s:،]*(?:من |فعل من )?(?:الافعال الناقصه|افعال الناقصه|افعال المقاربه)", hs) or re.sub("^[وف]", "", lx) in KANAW: ctx = "kana"; who = (i, ws[i]) if i is not None else None
            elif re.match(r"[\s:،]*(?:حرف )?من الحروف المشبهه", hs) or re.match("^[وف]?(?:ان|لكن|لعل|ليت|كان)$", lx) and re.search("^[وف]?َ?(?:إ|لع|لي|لك|ك)", x) and "حروف المشبه" in hs: ctx = "inna"; who = (i, ws[i]) if i is not None else None
            v = label(ws, x, st, whole, ctx, page_at(off, pg, base + s0), "ayni", lastv, who, stats, more); rr = reads(st, ctx)
            if rr and rr.get("role") == "mubtada" and v is None: ctx = "mub"; who = None
            elif re.match(r"[\s:،]*(?:كلام اضافي )?اسم (?:«?" + KW + ")" + B, hs): ctx = "kana"; who = None
            if re.match(r"[\s:،]*(?:فعل|جمله من الفعل|جمله فعليه|جمله وقعت|جمله في محل)", hs):      # the verb now spoken of: the first word of the phrase that is no particle
                xs = x.split(); q = next((j for j, w in enumerate(xs) if re.sub("^[وف]", "", letters(w)) not in PART), None); iv = where(ws, xs[q]) if q is not None else None
                if iv is None and q and i is not None and i + q < len(ws) and letters(ws[i + q]) == letters(xs[q]): iv = i + q
                lastv = (iv, ws[iv]) if iv is not None else None
            elif v is None or not (v[1].get("role") or v[1].get("alt")): lastv = None      # a statement not read stands between: «فاعله» may be another verb's
            if v is None: continue
            merge(row, v[0], v[1], stats)
            if "mubtada" in (v[1].get("role"), *(v[1].get("alt") or [])): ctx = "mub"; who = (v[0], ws[v[0]])
        r = finish(row)
        if r: out.append(r)
    return out

# ── al-Farīd ────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
HEADQ = re.compile(r"﴿([^﴾]*\([٠-٩]+\)[^﴾]*)﴾\s*:?")
QSUB = re.compile(r"(?:﴿([^﴾]{1,40})﴾|(?<![ء-ي])\(([^()\r0-9٠-٩]{2,30})\))")
def farid(path, toc, stats):
    t, off, pg = book_text(path, keep_no=True)
    V = {}; tr = set(json.loads((ROOT / "content/eval/roles_split.json").read_text(encoding="utf-8"))["split"]["train"])
    for l in (ROOT / "content/eval/roles_train.jsonl").read_text(encoding="utf-8").splitlines():
        r = json.loads(l)
        if r["sura"] in tr: V[(r["sura"], r["aya"])] = r["text"].split()
    names = json.loads((ROOT / "content/eval/roles_split.json").read_text(encoding="utf-8"))["suras"]; N = {H(v["name"]).replace("سوره ", "").strip(): int(k) for k, v in names.items()}
    import iarab372_quran as Q
    titles = [(m.start(), Q.sura_of_title(m.group(1), {int(k): v["name"] for k, v in names.items()}), m.group(1)) for m in re.finditer(r"§([^§]*)§", t) if "سورة" in m.group(1) or "سُورَة" in m.group(1)]
    stats["sūra titles"] = len(titles); stats["sūra titles read"] = sum(1 for x in titles if x[1]); rows = {}
    heads = [(m.start(), m.end(), [int(x.translate(C.AD)) for x in re.findall(r"\(([٠-٩]+)\)", m.group(1))], m.group(1)) for m in HEADQ.finditer(t)]
    for n, (a, z, ay, txt) in enumerate(heads):
        k = bisect.bisect_right([x[0] for x in titles], a) - 1
        if k < 0 or not titles[k][1]: stats["passages with no sūra"] += 1; continue
        su = titles[k][1]; s2 = next((x[1] for x in titles[k + 1:] if x[1]), 114); end = min(heads[n + 1][0] if n + 1 < len(heads) else len(t), titles[k + 1][0] if k + 1 < len(titles) else len(t))
        hq = {C.skel(w) for w in re.sub(r"\([٠-٩]+\)", " ", txt).split() if letters(w)}
        near = [(sum(1 for h in hq if h in {C.skel(w) for w in V[(u, ay[0])]}), -abs(u - su), u) for u in range(su, min(max(s2, su) + 1, 115)) if ay and (u, ay[0]) in V]      # a sūra whose title the dump's contents do not name
        if near and max(near)[0] >= 2 and max(near)[2] != su: su = max(near)[2]; stats["passages placed by their words in a sūra with no title"] += 1
        if su not in tr: stats["passages of a sūra that is not TRAIN: not read"] += 1; continue
        ay = sorted(set(ay)); ay = list(range(ay[0], ay[-1] + 1)) if ay and ay[-1] - ay[0] < 12 else ay
        W = [(y, i, w) for y in ay for i, w in enumerate(V.get((su, y), []))]
        # the heading must BE these verses: two thirds of its words
        hw = {letters(w) for w in re.sub(r"\([٠-٩]+\)", " ", txt).split()} - {""}; vw = {letters(w) for _, _, w in W}; sk = {C.skel(w) for _, _, w in W}
        if not W or sum(1 for h in hw if h in vw or C.skel(h) in sk) < 0.66 * len(hw): stats["the heading is not the verse of our copy"] += 1; continue
        stats["passages read"] += 1; blk = t[z:end]; cur = None
        S = [x for x in subjects(blk) if x[4] in (2, 3)]
        L = [C.skel(w) for _, _, w in W]
        for j, (s0, s1, x, rul, grp) in enumerate(S):
            q = grp == 2
            xs = [C.skel(w) for w in x.split() if letters(w)]
            if q and len(xs) >= 2:      # a quotation: the words now spoken of
                at = [i for i in range(len(L) - len(xs) + 1) if L[i:i + len(xs)] == xs]
                if len(at) == 1: cur = (at[0], at[0] + len(xs))
                elif re.search(r"(?:قوله|وقوله)[^\r]{0,10}$", blk[max(0, s0 - 16):s0]): cur = None
            if len(xs) not in (1,): continue
            nx = len(blk)
            for u in S[j + 1:]:
                nx = u[0]; break
            par = blk.find("\r", s1); par = len(blk) if par < 0 else par
            st = blk[s1:min(nx, par)]; st = rul + " " + st.lstrip(" :") if rul else st
            # the whole paragraph after the word is searched for a second view
            whole = blk[s1:par]; more = blk[max(blk.rfind("\r", 0, s0), 0):s0][-90:]
            cand = [i for i in range(len(L)) if C.same_word(W[i][2], x) or (len(letters(x)) >= 3 and letters(W[i][2]) in ("و" + letters(x), "ف" + letters(x)))]
            full = [i for i in range(len(L)) if letters(W[i][2]) == letters(x)]; same = [i for i in full if C.shown_case(W[i][2]) == C.shown_case(x)]
            if len(cand) != 1: cand = same if len(same) == 1 else full or cand      # the same letters and the same ending before the loose likeness
            if len(cand) > 1 and cur: cand = [i for i in cand if cur[0] <= i < cur[1]]
            if len(cand) != 1: stats["the named word stands nowhere, or twice, in the passage"] += 1; continue
            y, wi, w = W[cand[0]]; ws = V[(su, y)]; key = (su, y)
            # the vowels of the named word must be the verse's (another reading is not this text)
            a1, a2 = C.shown_case(x), C.shown_case(w)
            if a1 and a2 and a1 != a2: stats["another reading's vowel"] += 1; continue
            if len([v for v in ws if letters(v) == letters(w)]) > 1: stats["the word stands twice in its verse"] += 1; continue
            v = label(ws, w, st, whole, None, page_at(off, pg, z + s0), "farid", None, None, stats, more)
            if v is None: continue
            v[1]["src"][0]["phrase"] = re.sub("^«[^»]*»", "«%s»" % x, v[1]["src"][0]["phrase"])
            row = rows.setdefault(key, {"id": "fa:%d:%d" % key, "book": "farid", "shamela_dump": 8404, "genre": "quran", "sura": su, "aya": y, "page": page_at(off, pg, a), "split": "train", "text": " ".join(ws), "lab": {}})
            merge(row, v[0], v[1], stats)
    return [r for r in (finish(x) for x in rows.values()) if r]

# ── the walls ───────────────────────────────────────────────────────────────────────────────────────────────────────────────────
def wall(rows, work, digests, mldir, stats):
    if mldir: sys.path.insert(0, mldir)
    import shamela373 as X, ft_iarab372 as I
    G = set()
    if digests:
        import ft_round3 as R3
        raw = open(digests, "rb").read(); G = {raw[i:i + 8] for i in range(0, len(raw), 8)}
    Wd, g6, short, n = X.text_walls(work); keep = []
    for r in rows:
        ws = r["text"].split(); q = r["genre"] == "quran"
        why = (None if q else X.wall_hit(ws, Wd, g6, short)) or I.locked_hit(ws) or ("the digests of round 3" if G and R3.hit([re.sub("[^ء-غف-ي]", "", C.bare(w)) for w in ws], G) else None)
        if why: stats["walled: " + str(why).split(" · ")[0]] += 1
        else: keep.append(r)
    return keep
def table(rows):
    c = collections.Counter(); a = collections.Counter(); g = collections.Counter()
    for r in rows:
        for w in r["words"]:
            if w.get("role"): c[w["role"]] += 1; g[w["role"]] += "gov" in w
            for x in w.get("alt", []): a[x] += 1
    print("%d sentences, %d words with one office, %d with a governor, %d kept as alt" % (len(rows), sum(c.values()), sum(g.values()), sum(1 for r in rows for w in r["words"] if w.get("alt"))))
    print("  " + " · ".join("%s %d (alt %d)" % (k, v, a[k]) for k, v in c.most_common()))
def main():
    P = argparse.ArgumentParser(); P.add_argument("cmd"); P.add_argument("files", nargs="*"); P.add_argument("--out"); P.add_argument("--work"); P.add_argument("--digests"); P.add_argument("--ml"); P.add_argument("--n", type=int, default=100); P.add_argument("--seed", default="v379")
    A_ = P.parse_args()
    if A_.cmd == "sample":
        R = [json.loads(l) for l in open(A_.files[0], encoding="utf-8")]; L = [(r, w) for r in R for w in r["words"] if w.get("role")]
        L.sort(key=lambda x: hashlib.sha256(("%s|%s|%d" % (A_.seed, x[0]["id"], x[1]["i"])).encode()).hexdigest())
        for k, (r, w) in enumerate(L[:A_.n], 1): print("%3d [%s p.%s] %s\n    %d «%s» %s/%s gov=%s | %s" % (k, r["id"], w["src"][0]["page"], r["text"], w["i"], w["w"], w["role"], w.get("case"), (w.get("gov") or {}).get("w"), w["src"][0]["phrase"]))
        return
    st = collections.Counter(); rows = {"ayni": ayni, "farid": farid}[A_.cmd](A_.files[0], A_.files[1] if len(A_.files) > 1 else None, st)
    table(rows)
    if A_.work: rows = wall(rows, A_.work, A_.digests, A_.ml, st); print("after the walls:"); table(rows)
    for k, v in st.most_common(): print("  %6d  %s" % (v, k))
    if A_.out: open(A_.out, "w", encoding="utf-8").write("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
if __name__ == "__main__": main()
