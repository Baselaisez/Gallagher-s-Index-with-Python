#!/usr/bin/env python3
"""v365-N (tag jana365) — content/rules/toc_jana.json: every ḥarf al-Murādī's «الجنى الداني» treats, by its five bābs (the number of
letters), with its Shamela / printed pages, its first line, and the ENUMERATIONS the book makes for it («الأول: … الثاني: …»), each
item with the book's verbatim line. Every line is a substring of research/sources/al-jana-al-dani-src.txt (asserted here and by the
smoke check «v365-N»). Run with `python3 -I tools/ledger/jana_toc.py`. The vowelled form `form_v` is OURS (review: pending)."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jana_common import ROOT, SRC, harfs, ordinals, key, ORDS
OUT = os.path.join(ROOT, "content/rules/toc_jana.json")
CH = {1: "الباب الأول في الأحادي", 2: "الباب الثاني في الثنائي", 3: "الباب الثالث في الثلاثي", 4: "الباب الرابع في الرباعي",
      5: "الباب الخامس في الخماسي"}
# the ḥarf as written in a sentence (letters), from the book's heading; the bāb (letter count) decides the shadda. form_v is OURS.
FORM = {"الهمزة": ("أ", "أَ"), "الباء": ("ب", "بِ"), "التاء": ("ت", "تَ"), "السين": ("س", "سَ"), "الشين": ("ش", ""), "الفاء": ("ف", "فَ"),
        "الكاف": ("ك", "كَ"), "اللام": ("ل", "لِ"), "الميم": ("م", ""), "النون": ("ن", ""), "الهاء": ("ه", ""), "الواو": ("و", "وَ"),
        "الألف": ("ا", ""), "الياء": ("ي", ""), "إن المكسورة الهمزة": ("إن", "إِنْ"), "أن المفتوحة الهمزة@2": ("أن", "أَنْ"),
        "أي بفتح الهمزة": ("أي", "أَيْ"), "إي بكسر الهمزة": ("إي", "إِي"), "من بضم الميم": ("من", "مُنْ"), "إن@3": ("إن", "إِنَّ"),
        "أن المفتوحة الهمزة@3": ("أن", "أَنَّ"), "أي بالمد": ("آي", "آيْ"), "ألا بفتح الهمزة والتشديد": ("ألا", "أَلَّا"),
        "إلا بكسر الهمزة والتشديد": ("إلا", "إِلَّا"), "أمتا بفتح الهمزة": ("أما", "أَمَّا"), "إما بكسر الهمزة": ("إما", "إِمَّا"),
        "إيا في إياك وأخواته": ("إيا", "إِيَّا"), "أيمن المستعمل في القسم": ("أيمن", "أَيْمُنُ"), "لكن@4": ("لكن", "لَكِنْ"),
        "لكن@5": ("لكن", "لَكِنَّ"), "إذ ما": ("إذ ما", "إِذْ مَا"), "لما": ("لما", "لَمَّا"), "ألا": ("ألا", "أَلَا"), "أما": ("أما", "أَمَا"),
        "إذ": ("إذ", "إِذْ"), "أل": ("أل", "أَلْ"), "أم": ("أم", "أَمْ"), "أو": ("أو", "أَوْ"), "آ": ("آ", "آ"), "بل": ("بل", "بَلْ"),
        "ذا": ("ذا", "ذَا"), "عن": ("عن", "عَنْ"), "في": ("في", "فِي"), "قد": ("قد", "قَدْ"), "كم": ("كم", "كَمْ"), "كي": ("كي", "كَيْ"),
        "لم": ("لم", "لَمْ"), "لن": ("لن", "لَنْ"), "لو": ("لو", "لَوْ"), "لا": ("لا", "لَا"), "مذ": ("مذ", "مُذْ"), "مع": ("مع", "مَعَ"),
        "من": ("من", "مِنْ"), "ما": ("ما", "مَا"), "هل": ("هل", "هَلْ"), "ها": ("ها", "هَا"), "وا": ("وا", "وَا"), "وي": ("وي", "وَيْ"),
        "يا": ("يا", "يَا"), "أجل": ("أجل", "أَجَلْ"), "إذن": ("إذن", "إِذَنْ"), "إلى": ("إلى", "إِلَى"), "أيا": ("أيا", "أَيَا"),
        "بجل": ("بجل", "بَجَلْ"), "بلى": ("بلى", "بَلَى"), "بله": ("بله", "بَلْهَ"), "ثم": ("ثم", "ثُمَّ"), "جلل": ("جلل", ""),
        "جير": ("جير", ""), "خلا": ("خلا", "خَلَا"), "رب": ("رب", "رُبَّ"), "سوف": ("سوف", "سَوْفَ"), "عدا": ("عدا", "عَدَا"),
        "عسى": ("عسى", "عَسَى"), "على": ("على", "عَلَى"), "كما": ("كما", "كَمَا"), "لات": ("لات", "لَاتَ"), "ليت": ("ليت", "لَيْتَ"),
        "ليس": ("ليس", "لَيْسَ"), "منذ": ("منذ", "مُنْذُ"), "متى": ("متى", "مَتَى"), "نعم": ("نعم", "نَعَمْ"), "هيا": ("هيا", "هَيَا"),
        "حتى": ("حتى", "حَتَّى"), "حاشا": ("حاشا", "حَاشَا"), "كأن": ("كأن", "كَأَنَّ"), "كلا": ("كلا", "كَلَّا"), "لعل": ("لعل", "لَعَلَّ"),
        "لولا": ("لولا", "لَوْلَا"), "لوما": ("لوما", "لَوْمَا"), "مهما": ("مهما", "مَهْمَا"), "هلا": ("هلا", "هَلَّا"),
        "هو وهي وهم": ("هو وهي وهم", ""), "أنا وأنت وأنت": ("أنا وأنت وأنت", ""), "نحن وهما وهن": ("نحن وهما وهن", ""),
        "أنتم": ("أنتم", ""), "أنتما وأنتن": ("أنتما وأنتن", "")}
SENSE_INTRO = re.compile(r'(معان|معنى|معنيان|معنيين|أقسام|قسم|أوجه|وجه|أنواع|نوع|ضرب|مواضع|موضع|حال|أصول)')

DIV_RE = re.compile(r'(?:^|(?<=\. ))((?:فأما|وأما) ((?:\S+ ){0,3}?\S+) (?=ف\S)|(?:والقسم|القسم) \S+(?: \S+)?: ([^.:،]{2,40}))')
DIV_SKIP = {"السماع", "القياس", "الكسر", "الفتح", "قوله", "قولهم", "نحو", "إذا", "إذ", "من", "مع", "في", "الذي", "التي", "ما", "وجه", "جعله", "قول", "هذا", "ذلك", "كون", "البصريون", "الكوفيون", "سيبويه", "الحديث", "الثاني", "الوقف", "النيابة", "المعنوي", "المضارع", "الماضي", "الجر", "اللام", "لام"}
DIV_HARF = {"واو", "باء", "تاء", "كاف", "لام", "فاء", "نون", "هاء", "سين", "ميم"}

QISM_RE = re.compile(r'^القسم (الثاني|الثالث) من قسمي \S+: ')
def sentence(t, a, cap=320):
    """the book's sentence from a: to the first «. » (or the line's end), cut at the last «،» before cap."""
    e = t.find(". ", a); e = len(t) if e < 0 else e + 1
    s = t[a:e].rstrip()
    if len(s) > cap:
        c = s.rfind("،", 0, cap); s = s[:c if c > 40 else cap].rstrip()
    return s

def label(t, a):
    m = re.match(r'([^.:؛]{1,70}?)(?:[.:؛]|$)', t[a:]); return (m.group(1) if m else t[a:a + 60]).strip(" ،")

def main():
    L, H = harfs(); src = open(SRC, encoding="utf-8").read()
    out = {"source": "research/sources/al-jana-al-dani-src.txt", "book": "الجنى الداني في حروف المعاني", "author": "ابن أم قاسم المرادي (ت ٧٤٩ هـ)",
           "shamela": 26099, "tag": "jana365", "review": "pending",
           "note": "Lines are the e-text's letters verbatim (unvowelled). form_v is OURS (review pending); empty where not a single "
                   "particle to vowel. enumerations: every «الأول: … الثاني: …» run of the ḥarf, in the book's order; kind «senses» when "
                   "the sentence that opens it speaks of معان / أقسام / أوجه / مواضع …, else «other» (conditions, opinions).",
           "chapters": [{"n": n, "ar": CH[n]} for n in CH], "harfs": []}
    for k, h in enumerate(H):
        t = h["title"]; ch = h["chapter"]
        form, fv = FORM.get(f"{t}@{ch}") or FORM.get(t) or (t, "")
        s0 = h["start"] + (0 if h.get("dropped_heading") else 1)
        p0, pr0 = L[s0][0], L[s0][1]; p1, pr1 = L[h["end"] - 1][0], L[h["end"] - 1][1]
        head = sentence(L[s0][2], 0)
        runs = []; cur = None
        for (i, pos, n, end) in ordinals(L, h):
            if n == 1 or cur is None or not (cur["items"][-1]["n"] < n <= cur["items"][-1]["n"] + 2):
                if n != 1: continue
                line = L[i][2]
                # the sentence that opens the run: from the previous «. » (or the line's start) to the ordinal; else the line above
                a = line.rfind(". ", 0, max(0, pos - 2)); intro = line[(a + 2 if a >= 0 else 0):pos].strip()
                if not intro and i > h["start"]:
                    prev = L[i - 1][2]; a = prev.rfind(". ", 0, max(0, len(prev) - 2)); intro = prev[(a + 2 if a >= 0 else 0):].strip()
                intro = intro[-240:].strip()
                cur = {"intro": intro, "kind": "senses" if SENSE_INTRO.search(intro) else "other", "items": []}; runs.append(cur)
            line = L[i][2]
            cur["items"].append({"n": n, "label": label(line, end), "line": sentence(line, pos), "page": L[i][0], "printed": L[i][1]})
        # (v368-M) a second division the book opens in prose, after pages of the first, where the e-text keeps no «والثاني:» —
        # «القسم الثاني من قسمي لولا: أن تكون حرف تحضيض،» (p. 587): it joins the run its «الأول:» opened («حرف له قسمان:»)
        for i in range(h["start"], h["end"]):
            m = QISM_RE.match(L[i][2])
            if not m: continue
            n = ORDS.index(m.group(1)) + 1
            for r in runs:
                if r["kind"] == "senses" and r["items"][-1]["n"] == n - 1 and "قسم" in r["intro"]:
                    r["items"].append({"n": n, "label": label(L[i][2], m.end()), "line": sentence(L[i][2], 0).rstrip("،"), "page": L[i][0], "printed": L[i][1],
                                       "note": "the book's own heading line of this division (no «والثاني:» in the e-text)"}); break
        for r in runs:
            if len(r["items"]) < 2: r["kind"] = "other" if r["kind"] != "senses" else r["kind"]
        divs = []   # the book's prose divisions: «فأما لا النافية فلها …», «وأما المصدرية فقسمان», «القسم الثاني: حتى العاطفة»
        for i in range(h["start"], h["end"]):
            line = L[i][2]
            for m in DIV_RE.finditer(line):
                lab = (m.group(2) or m.group(3) or "").strip(" ،:")
                ws = lab.split()
                if not ws or len(ws) > 4 or ws[0] in DIV_SKIP or (len(ws) == 1 and key(ws[0]) == key(form)): continue
                if m.group(2) and not (key(form) in [key(w) for w in ws] or ws[0].startswith("ال") or ws[0] == "غير" or key(ws[0]) in DIV_HARF): continue
                divs.append({"label": lab, "line": sentence(line, m.start(1)), "page": L[i][0], "printed": L[i][1]})
        e = {"id": f"J{k + 1}", "title": t, "form": form, "form_v": fv, "chapter": ch, "pages": [p0, p1], "printed": [pr0, pr1],
             "head": head, "divisions": divs, "enumerations": runs}
        if h.get("dropped_heading"): e["note"] = "the e-text dropped this ḥarf's heading; placed by the book's own first line"
        out["harfs"].append(e)
    # proofs
    bad = 0
    for e in out["harfs"]:
        for s in [e["head"]] + [x["line"] for x in e["divisions"]] + [r["intro"] for r in e["enumerations"]] + [it["line"] for r in e["enumerations"] for it in r["items"]]:
            if s and s not in src: bad += 1; print("NOT IN SOURCE", e["id"], s[:80])
    n_s = sum(len(r["items"]) for e in out["harfs"] for r in e["enumerations"] if r["kind"] == "senses")
    out["counts"] = {"harfs": len(out["harfs"]), "by_chapter": {str(c): sum(1 for e in out["harfs"] if e["chapter"] == c) for c in CH},
                     "sense_items": n_s, "divisions": sum(len(e["divisions"]) for e in out["harfs"]), "enumerations": sum(len(e["enumerations"]) for e in out["harfs"]),
                     "harfs_with_senses": sum(1 for e in out["harfs"] if any(r["kind"] == "senses" for r in e["enumerations"]))}
    assert bad == 0
    json.dump(out, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(OUT, out["counts"], os.path.getsize(OUT))
if __name__ == "__main__": main()
