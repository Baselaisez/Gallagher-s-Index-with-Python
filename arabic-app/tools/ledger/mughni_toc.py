#!/usr/bin/env python3
"""v368-M (tag mughni368) — content/rules/toc_mughni.json: the structure of Ibn Hishām's «مغني اللبيب عن كتب الأعاريب» (Shamela 6972).

  python3 -I tools/ledger/mughni_toc.py

  * the WHOLE book: its eight bābs with their Shamela / printed pages and the section headings the e-text keeps;
  * Bāb 1 (the mufradāt) in depth: every entry the book heads (101), its first line, and every enumeration the book makes for it
    («أحدها … والثاني …», nested as the book nests them); kind «senses» when the line that opens the run speaks of معان / أوجه /
    أقسام / أنواع / مواضع …, else «other» (rulings, differences, conditions). Each item: the book's label, its line, and ONE shāhid
    of the book's own (the first āya, verse or prose example in the item);
  * Bāb 2 (the sentences) in depth: the divisions (اسمية / فعلية / ظرفية, صغرى / كبرى), the seven kinds with no maḥall and the seven
    with one, each with the book's line and its first example.

Every Arabic string is cut from research/sources/mughni-al-labib-src.txt itself (asserted here and by the smoke check «v368-M»): the
e-text's letters AND its own mechanical vowels, untouched. form_v (the entry's vowelled form) is OURS, review pending."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mughni_common import ROOT, SRC, BABS, lines, babs, entries, runs, fold, key, bare, printed
OUT = os.path.join(ROOT, "content/rules/toc_mughni.json")
SENSE_INTRO = re.compile(r'(وجها|معان|معني|اقسام|قسمان|قسمين|اوجه|وجهين|وجهان|انواع|نوعان|نوعين|ضربان|ضربين|مواضع|حالات|واوان|اقسامها)')
NOT_SENSE = re.compile(r'(تحالف|^وفيه (\S+ )?(اوجه|وجهان)|اعاريب|قراءه|البيت|قوله تعالي|\{|محتمله|تحتمل|نظر في|اختلف|جوز|خرج|زعم قوم|جواب|اجيب|فرقا|فرق |مذاهب|اقوال|يفترق|تفترق|تخالف|ويفترقان|الفرق|تنفرد|ينفرد|شروط|احكام|امور|امران|مسائل|بدليل|يرده|مردود|اعترض|لوجهين|من وجهين|يدل)')
LABEL_STOP = re.compile(r' (?:نحو|كقوله|كقولك|كقول|كقولهم|وذلك|وهي|وهو|ذكره|ذكرها|اثبت|اثبته|اثبتها|قاله|قالها|قال|قيل|كما|ومعناه|ومعناها|'
                        r'وتسمي|وحقيقته|فيقتضي|وهذه|وربما|اي|نقله|زعم|نص|ومنه|تقول|فتعطف|ولا|وقد|وزيادتها|بدليل|عند|علي ان|والي هذا|'
                        r'فقيل|ولم|اما|ثم|فذهب|فيوصف|فتدل|فتدخل|وتدخل|فتختص|نقلت|دخولها|وجعل|وخالف|وجميع|ومعناهما|واليه|حكي|حكاه|والاصل|فتعرب|وتفيد|لما|مستدلا|وتقع|وتختص|ولها|وله|وفي|فتكون|فيكون|وتكون|ويكون|فتقع|فلا|وليس|واختلف|وشرطها|وشرطه|ك|فان|لان|اذا|ان لم)(?= |$)')
EX_MARK = re.compile(r'(?:^| )(?:و?نحو|كقولك|تقول|كقولهم|و?قولهم|و?قولك|يقال|ك)(?= )')
EX_STOP = re.compile(r' (?:و?نحو|اي|وقوله|وقول|وقيل|وقال|قال|وذلك|وهي|وهو|ومنه|وانما|واذا|واما|وقد|وزعم|فقيل|فان|لان|قاله|ذكره|بدليل|اذ|علي|الايه|خلافا|'
                     r'عند|بمعني|اثبت|فيمن|ولا|وفي|ومن|ومثله|ولهذا|ثم|وليس|في قول|حكاه|وكذا|وكذلك|فاما|واجاز|ولو|ولم|وان|بالرفع|بالنصب|بالجر|'
                     r'تريد|كما|فهذه|فهذا|وهذا|وهذه|اذا|والاصل|والتقدير|والمعني|قيل|واما|فقيل|فان|فهي|فهو|فلا|فقد|فيكون|فتكون|فلذلك|فلهذا|فذهب|فقال|فزعم|فالجواب|فمن|فعلي|فليس|فالاول|فالاولي|بتقدير|وقولهم|وقولك|ويقال|قاله|قالها|ذكر|ذكرها|حكاه|حكاها|نقله|رواه|انتهي|بمنزله)(?= |$)')
NEG_EX = re.compile(r'(يمتنع|لا يجوز|لا يقال|لا تقول|لحن|ولا يصح|لا يصح)')
OVR = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "mughni_shahid_overrides.json"), encoding="utf-8"))["rows"]
def override(L, oid, a, z, cur):
    """the hand-corrected shāhid of row oid, cut from L[a:z] (letters found, the file's own characters kept)."""
    if oid not in OVR: return cur
    v = OVR[oid]
    if v is None: return None
    parts = v if isinstance(v, list) else [v]; got = []
    for q in parts:
        kq = key(q); hit = None
        for i in range(a, z):
            f, mp = fold(L[i][2]); j = f.find(kq)
            if j >= 0:
                kind = "aya" if (f.rfind("{", 0, j) > f.rfind("}", 0, j)) else "prose"
                hit = (L[i][2][mp[j]:mp[j + len(kq) - 1] + 1], L[i][0], kind); a = i; break
        assert hit, ("override not in the item's text", oid, q)
        got.append(hit)
    sh = {"kind": got[0][2], "ar": got[0][0].strip(), "page": got[0][1], "by_hand": True}
    if len(got) > 1: sh["cont"] = got[1][0].strip(); sh["cont_page"] = got[1][1]
    return sh
VERSE = re.compile(r'^\s*(?:و?[0-9٠-٩]+ - )?\(')

def cut(t, cap=260):
    """t cut at a word boundary near cap; never inside an āya's braces."""
    t = t.strip()
    if len(t) <= cap: return t
    c = t.rfind(" ", 0, cap)
    o, cl = t.rfind("{", 0, c), t.rfind("}", 0, c)
    if o > cl:                                   # the cut falls inside { … }
        e = t.find("}", c)
        c = e + 1 if 0 <= e < cap + 90 else o
    return t[:c].rstrip()

def label(t):
    """the sense's name: the item's words up to the first «نحو / كقوله / وهي …» (letters decide), at most seven words."""
    f, mp = fold(t); m = LABEL_STOP.search(" " + f)
    e = (m.start() - 0) if m else len(f)
    e = max(0, e - 1) if m else e
    ws = f[:e].split(" ")
    if len(ws) > 7: e = len(" ".join(ws[:7]))
    b = f.find("{")
    if 0 <= b < e: e = b
    for _ in range(3):                           # «موافقة عند», «بمعنى إلا في الاستثناء»: the name does not end on a connective
        if not re.search(r'(?:^| )(موافقه|مرادفه|بمعني|بمنزله|معني|في|من|او|ان|بعد|بين|مع|علي|كان|واو|و)$', f[:e].strip()): break
        nx = re.match(r'\s*\S+', f[e:])
        if not nx or "{" in nx.group(0): break
        e += nx.end()
    if re.fullmatch(r'\s*(كقوله|قسمان|من اوجه|من وجهي|قول \S+.*)?\s*', f[:e]): e = 0
    if not f[:e].strip():                        # the item opens with «وهو / وهي …»: its first five words
        e = len(" ".join(f.split(" ")[:6])); b = f.find("{")
        if 0 <= b < e: e = b
    return t[:mp[e]].strip()

def shahid(texts):
    """the first āya {…}, verse line or prose example in the item's text (a list of (page, line-text) pieces)."""
    for pi, (p, t) in enumerate(texts):
        if pi > 0 and VERSE.match(bare(t)):
            return {"kind": "verse", "ar": t.strip(), "page": p}
        f, mp = fold(t)
        a = f.find("{"); m = EX_MARK.search(f)
        if a >= 0 and (not m or a <= m.end() + 1 or a < m.start()):
            e = f.find("}", a)
            if e > a: return {"kind": "aya", "ar": t[mp[a] + 1:mp[e]].strip(), "page": p}
        if m and NEG_EX.search(f[max(0, m.start() - 28):m.start() + 1]): m = None      # «فيمتنع نحو …», «لا يقال …»: what is NOT said
        if m:
            s = m.end() + 1; rest = f[s:]
            q = re.match(r'(?:قوله تعالي |قوله سبحانه |قوله عز وجل )', rest)
            if q: s += q.end(); rest = f[s:]
            if rest.startswith("{") or rest.startswith("("):
                e = f.find("}" if rest[0] == "{" else ")", s)
                if e > s: return {"kind": "aya", "ar": t[mp[s] + 1:mp[e]].strip(), "page": p}
                continue
            e = len(rest)
            for st in EX_STOP.finditer(" " + rest):
                if key(st.group(0).strip()) == "واما" and " اما " in " " + rest[:max(0, st.start() - 1)] + " ": continue   # «إما … وإما …» is the example
                e = max(st.start() - 1, 0); break
            ws = rest[:e].split(" ")
            if len(ws) > 9: e = len(" ".join(ws[:9]))
            b = rest.find("{");
            if 0 <= b < e: e = b
            ex = t[mp[s]:mp[s + e]].strip()
            if len(key(ex).split()) >= 2: return {"kind": "prose", "ar": ex, "page": p}
        if a >= 0:
            e = f.find("}", a)
            if e > a: return {"kind": "aya", "ar": t[mp[a] + 1:mp[e]].strip(), "page": p}
    return None

def item_texts(L, it, lim):
    """the item's own text: [(page, text)] from its ordinal to the next item of its run (or lim), at most 6 lines."""
    out = []; stop = it["stop"] if it["stop"] is not None else lim
    for i in range(it["idx"], min(stop + (1 if it.get("stop_pos") else 0), it["idx"] + 6, lim)):
        t = L[i][2]
        a = it["end"] if i == it["idx"] else 0
        z = it["stop_pos"] if (i == it["stop"] and it.get("stop_pos")) else len(t)
        if i == it["stop"] and not it.get("stop_pos"): break
        if z > a: out.append((L[i][0], t[a:z]))
    return out

def build_runs(L, a, z, a_at=0, eid=""):
    R = runs(L, a, z, a_at); out = []
    for r in R:
        intro = ""
        if r["intro"] is not None:
            intro = L[r["intro"]][2].strip()
            if r["intro"] == a and a_at: intro = L[a][2][a_at:].strip().lstrip("[").strip()
            if len(intro) > 220:
                c = intro.find(" ", len(intro) - 220); intro = intro[c + 1:] if c >= 0 else intro[-220:]
        kf = key(intro)
        kind = "senses" if (SENSE_INTRO.search(kf) and not NOT_SENSE.search(kf) and len(r["items"]) >= 2) else "other"
        # a list deep inside a discussion (its parent is not itself a list of senses) is the discussion's, not the particle's
        if kind == "senses" and r["parent"] is not None and (out[r["parent"]]["kind"] != "senses" or r["depth"] > 2) and "معان" not in kf: kind = "other"
        lim = z
        if r["parent"] is not None:
            pit = R[r["parent"]]["items"][r["parent_item"]]
            if pit["stop"] is not None: lim = pit["stop"] + (1 if pit.get("stop_pos") else 0)
        items = []
        for it in r["items"]:
            tx = item_texts(L, it, lim)
            first = tx[0][1] if tx else ""
            full = L[it["idx"]][2][it["pos"]:(it["stop_pos"] if (it["stop"] == it["idx"] and it.get("stop_pos")) else None)]
            lab = label(first)
            if re.fullmatch(r'(كقوله|قول \S+.*|من كقول)', key(lab)): lab = ""
            x = {"n": it["n"], "label": lab, "line": cut(full), "page": L[it["idx"]][0], "printed": printed(L[it["idx"]][0])}
            sh = override(L, f'{eid}.{r["k"]}.{it["n"]}', it["idx"], min(lim, (it["stop"] if it["stop"] is not None else lim) + 1, it["idx"] + 14), shahid(tx))
            if sh: sh["printed"] = printed(sh["page"]); x["shahid"] = sh
            items.append(x)
        out.append({"k": r["k"], "parent": r["parent"], "parent_item": r["parent_item"], "depth": r["depth"], "intro": intro, "kind": kind, "items": items})
    return out

# Bāb 2 — the section headings (letters) and the two sevens
B2_SECTIONS = ["شرح الجمله وبيان ان الكلام اخص منها لا مرادف لها", "انقسام الجمله الي اسميه وفعليه وظرفيه", "انقسام الجمله الي صغري وكبري",
               "انقسام الكبري الي ذات وجه وذات وجهين", "الجمل التي لا محل لها من الاعراب", "الجمل التي لها محل من الاعراب",
               "حكم الجمل بعد المعارف وبعد النكرات"]
B2_ORD = re.compile(r'^\s*(?:[0-9٠-٩]+ - )?(?:و?الجمله (الاولي|الثانيه|الثالثه|الرابعه|الخامسه|السادسه|السابعه)|ف(الاولي))(?= )')
B2_N = {"الاولي": 1, "الثانيه": 2, "الثالثه": 3, "الرابعه": 4, "الخامسه": 5, "السادسه": 6, "السابعه": 7}
# definitions the book gives in prose inside Bāb 2 (the folded first words of the sentence; the line is cut from there)
B2_DEFS = [("jumla", "والجمله عباره عن الفعل وفاعله"), ("kalam", "الكلام هو القول المفيد بالقصد"),
           ("ismiyya", "فالاسميه هي التي صدرها اسم"), ("filiyya", "والفعليه هي التي صدرها فعل"), ("zarfiyya", "والظرفيه هي المصدره بظرف او مجرور"),
           ("kubra", "الكبري هي الاسميه التي خبرها جمله"), ("sughra", "والصغري هي المبنيه علي المبتدا"),
           ("nine", "هذا الذي ذكرته من انحصار الجمل التي لها محل في سبع جار علي ما قرروا والحق انها تسع")]
# section headings of bābs 3–8: a line that IS one of these (letters), or opens with «الجهة / النوع / القاعدة + ordinal»
SEC_EQ = """ذكر حكمهما في التعلق|هل يتعلقان بالفعل الناقص|هل يتعلقان بالفعل الجامد|هل يتعلقان باحرف المعاني|ذكر ما لا يتعلق من حروف الجر|حكمهما بعد المعارف والنكرات|حكم المرفوع بعدهما|ما يجب فيه تعلقهما بمحذوف|هل المتعلق الواجب الحذف فعل او وصف|كيفيه تقديره باعتبار المعني|ما يعرف به الاسم من الخبر|ما يعرف به الفاعل من المفعول|ما افترق فيه عطف البيان والبدل|ما افترق فيه اسم الفاعل والصفه المشبهه|ما افترق فيه الحال والتمييز وما اجتمعا فيه|اقسام الحال|مسوغات الابتداء بالنكره|اقسام العطف|عطف الخبر علي الانشاء وبالعكس|عطف الاسميه علي الفعليه وبالعكس|العطف علي معمولي عاملين|المواضع التي يعود الضمير فيها علي ما تاخر لفظا ورتبه|شرح حال الضمير المسمي فصلا وعمادا|روابط الجمله بما هي خبر عنه|الاشياء التي تحتاج الي الرابط|الامور التي يكتسبها الاسم بالاضافه|الامور التي لا يكون الفعل معها الا قاصرا|الامور التي يتعدي بها الفعل القاصر|باب المبتدا|باب كان وما جري مجراها|باب المنصوبات المتشابهه|باب الاستثناء|باب اعراب الفعل|باب الموصول|باب التوابع|باب حروف الجر|باب في مسائل مفرده|خاتمه|ذكر شروطه وهي ثمانيه|بيان انه قد يظن ان الشيء من باب الحذف وليس منه|بيان مكان المقدر|بيان مقدار المقدر|بيان كيفيه التقدير|ذكر اماكن من الحذف يتمرن بها المعرب""".split("|")
SEC_RE = re.compile(r'^(?:[0-9٠-٩]+ - )?(?:(?:و?الجهه|و?النوع|القاعده) (?:الاولي|الثانيه|الثالثه|الرابعه|الخامسه|السادسه|السابعه|الثامنه|التاسعه|العاشره|الحاديه عشره|'
                    r'الاول|الثاني|الثالث|الرابع|الخامس|السادس|السابع|الثامن|التاسع|العاشر|الحادي عشر|الثاني عشر|الثالث عشر|الرابع عشر|الخامس عشر|السادس عشر)(?: عشر)?(?= |$)|حذف \S+(?: \S+){0,4}$)')

def main():
    L = lines(); src = open(SRC, encoding="utf-8").read(); B = babs(L)
    out = {"source": "research/sources/mughni-al-labib-src.txt", "book": "مغني اللبيب عن كتب الأعاريب", "author": "ابن هشام الأنصاري (ت ٧٦١ هـ)",
           "shamela": 6972, "tag": "mughni368", "review": "pending",
           "note": "Every Arabic string is the e-text's own (letters and its mechanical vowels), cut from the source file. form_v is OURS "
                   "(review pending). Printed page = Shamela page + 11 (to p. 196) / + 12 (from p. 197).",
           "babs": [], "entries": [], "bab2": {}}
    # ── the eight bābs
    for n, a, z in B:
        title = L[a][2].strip(); sub = L[a + 1][2].strip()
        if key(sub) in ("من كتاب", "من الكتاب"): sub = L[a + 2][2].strip()
        secs = []
        if n >= 3:
            for i in range(a + 2, z):
                t = L[i][2].strip(); k = key(t)
                if k in SEC_EQ or (SEC_RE.match(k) and not (k.startswith("حذف") and n != 5)):
                    secs.append({"ar": cut(t, 110), "page": L[i][0], "printed": printed(L[i][0])})
        out["babs"].append({"n": n, "ar": title, "title": sub, "listed": BABS[n - 1][1], "pages": [L[a][0], L[z - 1][0]],
                            "printed": [printed(L[a][0]), printed(L[z - 1][0])], "lines": z - a, "sections": secs})
    # ── Bāb 1
    E = entries(L, B[0])
    for k, e in enumerate(E):
        a, z, at = e["start"], e["end"], e["at"]
        if e["heading_line"]:
            hi = a + 1; head = cut(L[hi][2]) if hi < z else ""
            # a second short line continues the opening («أم» / «على أربعة أوجه»)
            if hi + 1 < z and len(bare(L[hi][2])) < 40 and not VERSE.match(bare(L[hi + 1][2])): head2 = cut(L[hi + 1][2])
            else: head2 = ""
        else:
            t = L[a][2][at:]
            if e["end"] == a or (z == a + 0): pass
            if e.get("end_at") and e["end"] == a: t = L[a][2][at:e["end_at"]]
            t = t.strip().lstrip("[").strip()
            head = cut(t).rstrip("[").strip(); head2 = ""
        z2 = z + (1 if e.get("end_at") else 0)
        R = build_runs(L, a, max(z, a + 1), at, f"M{k + 1}") if z > a else []
        ent = {"id": f"M{k + 1}", "title": e["title"], "form": e["form"], "form_v": e["form_v"], "chapter": e["chapter"],
               "pages": [L[a][0], L[max(a, z - 1)][0]], "printed": [printed(L[a][0]), printed(L[max(a, z - 1)][0])],
               "head": head, "enumerations": R}
        if head2: ent["head2"] = head2
        sh = None
        if not any(r["kind"] == "senses" for r in R):       # no list of senses: one shāhid for the entry itself
            tx = [(L[i][0], L[i][2][(at if i == a else 0):]) for i in range(a, min(max(z, a + 1), a + 8))]
            sh = override(L, ent["id"] + ".h", a, min(max(z, a + 1), a + 12), shahid(tx))
            if sh: sh["printed"] = printed(sh["page"]); ent["shahid"] = sh
        if not e["heading_line"]: ent["note"] = "the e-text has no heading line for this entry; placed by the book's own first words"
        out["entries"].append(ent)
    # ── Bāb 2
    n2, a2, z2 = B[1]
    secs = []; kinds = {"none": [], "has": []}; cur = None
    for i in range(a2 + 2, z2):
        t = L[i][2].strip(); k = key(t)
        if k in B2_SECTIONS:
            secs.append({"ar": t, "page": L[i][0], "printed": printed(L[i][0]), "idx": i})
            cur = "none" if "لا محل" in k else "has" if "لها محل" in k else None
            continue
        m = B2_ORD.match(k)
        if cur and m:
            n = B2_N[m.group(1) or m.group(2)]
            if n == len(kinds[cur]) + 1: kinds[cur].append({"n": n, "idx": i})
    assert len(kinds["none"]) == 7 and len(kinds["has"]) == 7, (len(kinds["none"]), len(kinds["has"]))
    for which in ("none", "has"):
        ks = kinds[which]
        for j, x in enumerate(ks):
            i = x["idx"]; t = L[i][2]
            f, mp = fold(t); m = re.match(r'^\s*(?:[0-9٠-٩]+ - )?', f); t0 = t[mp[m.end()]:]
            f0, mp0 = fold(t0); mm = re.match(r'^(?:و?الجمله \S+|ف\S+) ', f0)
            lab = label(t0[mp0[mm.end()]:]) if mm else label(t0)
            lim = ks[j + 1]["idx"] if j + 1 < len(ks) else next((s["idx"] for s in secs if s["idx"] > i), z2)
            tx = [(L[q][0], L[q][2]) for q in range(i, min(lim, i + 8))]
            x.update({"label": lab, "line": cut(t0, 300), "page": L[i][0], "printed": printed(L[i][0]), "pages_to": L[lim - 1][0]})
            sh = override(L, f'b2.{which}.{x["n"]}', i, min(lim, i + 12), shahid(tx))
            if sh: sh["printed"] = printed(sh["page"]); x["shahid"] = sh
            x["n_lines"] = lim - i; del x["idx"]
    defs = {}
    for nm, anc in B2_DEFS:
        for i in range(a2, z2):
            f, mp = fold(L[i][2]); q = f.find(anc)
            if q >= 0:
                defs[nm] = {"line": cut(L[i][2][mp[q]:], 300), "page": L[i][0], "printed": printed(L[i][0])}; break
        assert nm in defs, nm
    for s in secs: del s["idx"]
    out["bab2"] = {"sections": secs, "defs": defs, "no_mahall": kinds["none"], "has_mahall": kinds["has"]}
    # ── proofs: every Arabic string is a substring of the source file
    bad = 0
    def chk(s, where):
        nonlocal bad
        if s and s not in src: bad += 1; print("NOT IN SOURCE", where, s[:90])
    for b in out["babs"]:
        chk(b["ar"], "bab"); chk(b["title"], "bab")
        for s in b["sections"]: chk(s["ar"], "sec")
    for e in out["entries"]:
        chk(e["head"], e["id"]); chk(e.get("head2"), e["id"])
        if e.get("shahid"): chk(e["shahid"]["ar"], e["id"])
        for r in e["enumerations"]:
            chk(r["intro"], e["id"])
            for it in r["items"]:
                chk(it["label"], e["id"]); chk(it["line"], e["id"])
                if it.get("shahid"): chk(it["shahid"]["ar"], e["id"])
    for s in out["bab2"]["sections"]: chk(s["ar"], "b2")
    for d in out["bab2"]["defs"].values(): chk(d["line"], "b2def")
    for w in ("no_mahall", "has_mahall"):
        for x in out["bab2"][w]:
            chk(x["label"], w); chk(x["line"], w)
            if x.get("shahid"): chk(x["shahid"]["ar"], w); chk(x["shahid"].get("cont"), w)
    S = [(e, r, it) for e in out["entries"] for r in e["enumerations"] if r["kind"] == "senses" for it in r["items"]]
    out["counts"] = {"babs": 8, "entries": len(out["entries"]), "entries_with_senses": len({e["id"] for e, _, _ in S}),
                     "enumerations": sum(len(e["enumerations"]) for e in out["entries"]),
                     "sense_runs": sum(1 for e in out["entries"] for r in e["enumerations"] if r["kind"] == "senses"),
                     "sense_items": len(S), "sense_items_top": sum(1 for _, r, _ in S if r["depth"] == 0),
                     "with_shahid": sum(1 for _, _, it in S if it.get("shahid")),
                     "shahid_kinds": {k: sum(1 for _, _, it in S if (it.get("shahid") or {}).get("kind") == k) for k in ("aya", "verse", "prose")},
                     "bab2_no_mahall": 7, "bab2_has_mahall": 7, "sections_3_8": sum(len(b["sections"]) for b in out["babs"])}
    assert bad == 0, bad
    json.dump(out, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(OUT, json.dumps(out["counts"], ensure_ascii=False), os.path.getsize(OUT))
if __name__ == "__main__": main()
