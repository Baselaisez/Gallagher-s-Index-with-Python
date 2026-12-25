#!/usr/bin/env python3
"""v368-Q (tag qatr368) — the MAP of Ibn Hishām's «شرح قطر الندى وبل الصدى»: content/rules/toc_qatr.json.

  python3 -I tools/ledger/qatr_toc.py

Every bāb (the 91 section titles of the e-text, in the book's order, with its pages), and under it its RULES: the matn — Qaṭr al-Nadā
itself — cut by hand (tools/ledger/qatr_rules.txt) into rule sentences, each the SOURCE's own words (found by their letters in
research/sources/sharh-qatr-al-nada-src.txt; the e-text's vowels are mechanical and are kept as they stand). The cuts leave nothing
out: the rules of a run, joined, ARE the run (asserted). Each rule carries its Shamela / printed page, the book's examples and shawāhid
chosen for it (each found in the rule's own matn or in the sharḥ under it: `in`; kind `q` Qurʾān, `v` verse, `` a made example),
our en / tr gloss (review: pending), and the bāb's link to the Alfiyya course unit, the Iẓhār course item and the Shudhūr rules.
CARD: which rule a word's iʿrāb line points at (our reading of the line's term, review pending) — the card «قطر الندى»."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import qatr_common as C
OUT = os.path.join(ROOT, "content/rules/toc_qatr.json"); RULES = os.path.join(HERE, "qatr_rules.txt")
# bāb (words of its title) → the Alfiyya course unit, the Iẓhār course item, the Shudhūr rules (ids of content/rules/coverage_shudhur.json)
LINKS = [("تعريف الكلمه", "U02", "", None), ("علامات الاسم", "U02", "", None), ("انقسام الاسم", "U03", "", [1, 31]), ("اقسام الفعل", "U02", "", None),
         ("الفعل الماضي", "U03", "", [6, 11]), ("فعل الامر", "U03", "", [1, 5]), ("الفعل المضارع", "U03", "", None), ("الحرف وعلاماته", "U02", "", None),
         ("تعريف الكلام", "U02", "", None), ("انواع الاعراب", "U03", "I-C01", None), ("السته", "U03", "I-C04", None), ("المثني وجمع", "U04", "I-C05", None),
         ("ما لا ينصرف", "U52", "", None), ("الافعال الخمسه", "U04", "I-C10", None), ("اقسامه وعلامات", "U04", "I-C09", None),
         ("رفع الفعل المضارع", "U53", "I-A60", [90, 90]), ("نواصب الفعل", "U53", "I-B22", [149, 169]), ("جوازم الفعل", "U54", "I-B25", [186, 199]),
         ("ما يجزم فعل واحد", "U54", "I-A35", [186, 199]), ("ما يجزم فعلين", "U54", "I-A39", [186, 199]), ("النكره", "U05", "", [32, 33]),
         ("المعرفه واقسامها", "U05", "", [34, 35]), ("الضمير البارز", "U05", "", [34, 35]), ("القسم الثاني العلم", "U06", "", [36, 37]),
         ("اسم الاشاره", "U07", "", [38, 39]), ("اسم الموصول", "U08", "", [40, 43]), ("صله الموصول", "U08", "", [40, 43]),
         ("القسم الخامس ذو الاداه", "U09", "", [44, 47]), ("القسم السادس المضاف", "", "", [48, 48]), ("المبتدا والخبر", "U10", "I-B03", [64, 69]),
         ("نواسخ المبتدا", "U11", "I-B07", [70, 74]), ("كان واخواتها", "U11", "I-B07", [70, 74]), ("ما النافيه", "U12", "I-A29", [77, 81]),
         ("لا النافيه", "U12", "I-A30", [77, 81]), ("لات النافيه", "U12", "", [77, 81]), ("ان واخواتها", "U14", "I-A21", [82, 86]),
         ("لا النافيه للجنس", "U15", "I-A27", [87, 89]), ("ظن واخواتها", "U16", "", [200, 210]), ("الفاعل", "U18", "I-B01", [49, 50]),
         ("نائب الفاعل", "U19", "I-B02", [51, 54]), ("الاشتغال", "U20", "", None), ("التنازع", "U22", "", None), ("المفعول وانواعه", "U21", "I-B11", [91, 94]),
         ("المفعول به", "U21", "I-B11", [91, 94]), ("المنادي", "U45", "", [95, 98]), ("تابع المنادي", "U45", "", None), ("ترخيم", "U48", "", None),
         ("المستغاث", "U47", "", None), ("النادب والمندوب", "U47", "", None), ("المفعول المطلق", "U23", "I-B10", [99, 101]),
         ("المفعول له", "U24", "I-B13", [102, 103]), ("المفعول فيه", "U24", "I-B12", [104, 106]), ("المفعول معه", "U25", "I-B14", [107, 109]),
         ("الحال", "U27", "I-B15", [111, 114]), ("التمييز", "U28", "I-B16", [115, 118]), ("التمييز نوعان", "U28", "I-B16", [115, 118]),
         ("المسثني بالا", "U26", "I-B17", [119, 131]), ("المستثني بغير", "U26", "I-B17", [119, 131]), ("مخفوضات الاسماء", "U29", "I-B23", [170, 177]),
         ("حروف الجر", "U29", "I-B23", [170, 177]), ("بالاضافه", "U30", "I-B24", [178, 183]), ("ما يعمل عمل الفعل", "U50", "", None),
         ("الاول اسم الفعل", "U50", "", None), ("الثاني المصدر", "U32", "I-A55", None), ("الثالث اسم الفاعل", "U33", "I-A51", None),
         ("امثله المبالغه", "U33", "", None), ("الخامس اسم المفعول", "U33", "I-A52", None), ("الصفه المشبهه", "U36", "I-A53", None),
         ("السابع التفضيل", "U39", "I-A54", None), ("التوابع", "U40", "", None), ("الاول النعت", "U40", "I-B26", None), ("الثاني التوكيد", "U41", "I-B28", None),
         ("الثالث العطف", "U42", "I-B30", None), ("عطف النسق", "U43", "I-B27", None), ("الخامس البدل", "U44", "I-B29", None), ("السادس العدد", "U57", "", None),
         ("موانع صرف", "U52", "", None), ("السابع التعجب", "U37", "", None), ("الوقف", "U66", "", None), ("همزه الوصل", "U69", "", None)]
# the card: [a pattern on the iʿrāb line (letters, key()-folded), rule (run, k)] — first match first; ours, review pending
CARD = [(r"اسم «?لا»? النافيه للجنس|اسم لا النافيه للجنس", (62, 1)), (r"نائب فاعل", (67, 1)), (r"(^|[^ء-ي])فاعل($|[^ء-ي])(?!.*اسم فاعل)", (65, 1)),
        (r"اسم «?(كان|ليس|صار|اصبح|امسي|اضحي|ظل|بات|ما زال|ما دام)|خبر «?(كان|ليس|صار|اصبح|امسي|اضحي|ظل|بات|ما زال|ما دام)", (42, 1)),
        (r"اسم «?(ان|لكن|كان|ليت|لعل)»? |خبر «?(ان|لكن|ليت|لعل)»?", (53, 2)), (r"مبتدا", (32, 1)), (r"خبر", (32, 1)),
        (r"مفعول مطلق", (84, 1)), (r"مفعول (لاجله|له)", (85, 1)), (r"مفعول فيه|ظرف (زمان|مكان)", (86, 1)), (r"مفعول معه", (87, 1)),
        (r"مفعول به", (72, 1)), (r"(^|[^ء-ي])حال($|[^ء-ي])", (89, 1)), (r"تمييز", (92, 1)), (r"مستثني", (94, 1)),
        (r"منادي.*(مبني|في محل نصب)", (75, 1)), (r"منادي", (74, 1)), (r"مضاف اليه", (97, 1)), (r"(نعت|صفه)($|[^ء-ي])", (106, 1)),
        (r"توكيد لفظي", (110, 1)), (r"توكيد", (111, 1)), (r"عطف بيان", (113, 1)), (r"(^|[^ء-ي])بدل($|[^ء-ي])", (126, 1)), (r"معطوف", (118, 1)),
        (r"فعل ماض", (5, 2)), (r"فعل امر", (5, 5)), (r"فعل مضارع منصوب ب«?لن", (20, 1)), (r"فعل مضارع مجزوم ب«?لم»?($|[^ء-ي])", (24, 3)),
        (r"فعل مضارع مرفوع", (19, 1)), (r"اسم مجرور|مجرور ب", (96, 1))]

def main():
    R = C.runs(); PR = C.printed(); matn = [r for r in R if r["kind"] == "matn"]; heads = [r for r in R if r["kind"] == "heading"]
    hk = lambda r: C.key(re.sub(r'[\[\]()]', '', r["text"])).strip()
    pagesAll = sorted(PR)
    babs = []
    for k, h in enumerate(heads):
        nxt = heads[k + 1]["p"] if k + 1 < len(heads) else pagesAll[-1]
        babs.append({"id": f"B{k + 1}", "title": re.sub(r'[\[\]]', '', h["text"]).strip(), "pages": [h["p"], max(h["p"], nxt)],
                     "printed": [PR[h["p"]], PR[max(h["p"], nxt)]], "rules": []})
    for b in babs:
        hit = [l for l in LINKS if l[0] in C.key(b["title"])]
        if hit:
            l = max(hit, key=lambda x: len(x[0])); b["links"] = {k: v for k, v in (("alfiyya", l[1]), ("izhar", l[2]), ("shudhur", l[3])) if v}
    # the sharḥ under each matn run: every sharh run up to the next matn run
    idx = {id(r): i for i, r in enumerate(R)}; under = {}
    for n, m in enumerate(matn):
        j = idx[id(m)] + 1; u = []
        while j < len(R) and R[j]["kind"] != "matn":
            if R[j]["kind"] == "sharh": u += R[j]["toks"]
            j += 1
        under[n + 1] = u
    cur = -1; pend = []; cutpos = {}; lost = []
    for ln in open(RULES, encoding="utf-8").read().split("\n"):
        if not ln.strip() or ln.startswith("#"): continue
        if ln.startswith("@"):
            f = C.key(ln[1:].strip()); nb = next((k for k in range(cur + 1, len(babs)) if f in hk(heads[k])), None)
            assert nb is not None, ("no heading after the last for", ln); cur = nb; continue
        parts = [x.strip() for x in ln.split("|")]; assert len(parts) == 5 and re.fullmatch(r'M\d+', parts[0]), ln
        n = int(parts[0][1:]); toks = matn[n - 1]["toks"]
        if parts[1] == "^": i = 0; assert n not in cutpos, ("two ^ in run", n)
        else:
            assert n in cutpos, ("the run's first rule must be ^", ln); i = C.find_at(parts[1], toks, cutpos[n][-1] + 1); assert i > 0, ("first words not found", ln)
        cutpos.setdefault(n, []).append(i); pend.append((n, len(cutpos[n]), i, cur, parts))
    assert sorted(cutpos) == list(range(1, len(matn) + 1)), ("runs with no rule", [n for n in range(1, len(matn) + 1) if n not in cutpos])
    rules = []
    for n, k, i, bi, parts in pend:
        toks = matn[n - 1]["toks"]; cp = cutpos[n]; j = cp[k] if k < len(cp) else len(toks)
        ar = " ".join(w for w, _ in toks[i:j]); p = toks[i][1]
        exs = []
        for e in [x.strip() for x in parts[4].split(";") if x.strip()]:
            kind = ""; m = re.match(r'([qv]):\s*(.*)', e)
            if m: kind, e = m.group(1), m.group(2)
            where = "matn"; src = toks[i:j]; a, pre = C.find_ex(e, src)
            if a < 0: src = toks; a, pre = C.find_ex(e, src)
            if a < 0: where = "sharh"; src = under[n]; a, pre = C.find_ex(e, src)
            if a < 0: lost.append((f"Q{n}.{k}", e)); continue
            L = len(C.key(e).split()); x = {"t": " ".join(w for w, _ in src[a:a + L]), "p": src[a][1], "in": where, "k": kind}
            if pre: x["pre"] = pre
            exs.append(x)
        r = {"id": f"Q{n}.{k}", "run": n, "bab": babs[bi]["id"], "ar": ar, "page": p, "printed": PR[p], "en": parts[2], "tr": parts[3], "examples": exs}
        rules.append(r); babs[bi]["rules"].append(r["id"])
    for n in cutpos:   # nothing of the matn is left out
        assert " ".join(r["ar"] for r in rules if r["run"] == n) == matn[n - 1]["text"], n
    ids = {r["id"] for r in rules}
    card = [[rx, f"Q{a}.{b}"] for rx, (a, b) in CARD]; assert all(c[1] in ids for c in card), [c for c in card if c[1] not in ids]
    if lost: print("examples NOT in the rule's matn or its sharḥ (dropped):", json.dumps(lost, ensure_ascii=False))
    nex = sum(len(r["examples"]) for r in rules)
    doc = {"source": "research/sources/sharh-qatr-al-nada-src.txt", "book": "شرح قطر الندى وبل الصدى", "author": "ابن هشام الأنصاري (ت ٧٦١ هـ)",
           "shamela": 6970, "tag": "qatr368", "review": "pending", "built_by": "tools/ledger/qatr_toc.py",
           "note": __doc__.split("\n\n", 2)[2].strip(),
           "counts": {"babs": len(babs), "babs_with_rules": sum(1 for b in babs if b["rules"]), "matn_runs": len(matn), "rules": len(rules),
                      "examples": nex, "shawahid_quran": sum(1 for r in rules for e in r["examples"] if e["k"] == "q"),
                      "shawahid_verse": sum(1 for r in rules for e in r["examples"] if e["k"] == "v"),
                      "examples_from_sharh": sum(1 for r in rules for e in r["examples"] if e["in"] == "sharh")},
           "babs": babs, "rules": rules, "card": card}
    json.dump(doc, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(doc["counts"], ensure_ascii=False), os.path.getsize(OUT))
if __name__ == "__main__": main()
