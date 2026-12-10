#!/usr/bin/env python3
"""v371-F — al-Jāmī's «الفوائد الضيائية» joined to the Kāfiya on the shelf, by script → content/rules/toc_fawaid.json, coverage_fawaid.json,
fawaid_ilal.json (the «Neden?» proposals), content/eval/fawaid_typed.jsonl (the ML export) and research/book-coverage-2026-12-10.fawaid.md.

    python3 tools/ledger/fawaid_ledger.py            # prove Jāmī's examples in the page (tools/ledger/fawaid_prove.js), then write
    python3 tools/ledger/fawaid_ledger.py --no-prove # reuse tools/ledger/.fawaid-proof-cache.json

The pattern of v352-A (Ibn ʿAqīl ↔ the Alfiyya). One row per rule row of content/rules/coverage_kafiya.json (the Kāfiya's matn as the shelf holds
it, story al-kafiya); each is LOCATED in Jāmī's text (tools/ledger/fawaid_common.locate: the line's words in order, Jāmī's glosses between,
accepted at a score ≥ 0.85 starting on the line's head — a shelf line in the Ottoman notebook's own wording is honestly «not located»). For a
located row: Jāmī's ruling (the paragraph where the matn begins, cut at a sentence end, verbatim), its page (vol:page as printed), his examples
(parenthesised Arabic in the span), his reasons (sentences with لأن / لكون / لئلا / إذ لو …), the khilāf he names (عند سيبويه / الكوفيين / خلافا …).
Status, in this order: the Kāfiya ledger's own (joined — applied / noted / not-automatable / open, inherited, not re-proved) — then, per located
row, Jāmī's printed examples through SentenceAnalyzer + Murib.line on the row's ROLE (a term the Kāfiya line names): «applied» when the engine names
it on Jāmī's example, «open» when it does not (the examples are UNVOWELLED in the e-text: a miss is not a ⚠ — v368-M's rule); «⚠» only where a
probe vowelled by hand (fawaid_hand_probes.json, our vowels, never shown) still misses. Nothing here is typed Arabic but those hand probes."""
import json, os, re, subprocess, sys
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import fawaid_common as F
ROOT = F.ROOT
OUT = os.path.join(ROOT, "content/rules/coverage_fawaid.json"); TOC = os.path.join(ROOT, "content/rules/toc_fawaid.json")
ILAL = os.path.join(ROOT, "content/rules/fawaid_ilal.json"); ML = os.path.join(ROOT, "content/eval/fawaid_typed.jsonl")
MD = os.path.join(ROOT, "research/book-coverage-2026-12-10.fawaid.md"); CACHE = os.path.join(HERE, ".fawaid-proof-cache.json")
HAND = os.path.join(HERE, "fawaid_hand_probes.json")
BOOK = "al-Fawāʾid al-Ḍiyāʾiyya (al-Jāmī)"
# a section head of the e-text is a paragraph that is ONE quote; these are not heads (a gloss, a sentence, a list item) — read by hand
NOT_HEAD = {"والثاني", "متصل ومنقطع، فالمتصل: هو المخرج", "هو ما اشتمل /٤٣/أ على علم المفعولية", "والياء مفتوحة أو ساكنة", "وبعض الظروف",
            "ما وضع لشيء لا بعينه", "مثل: ولا أرى", "للاستدراك", "والعوض", "والمقابلة"}
# the role a Kāfiya line names → what an engine's iʿrāb line says when it names it (letters folded; OURS, pending)
ROLE = [("نائب|ما لم يسم فاعله", "نائب"), ("اسم الفاعل", "اسم فاعل"), ("اسم المفعول", "اسم مفعول"), ("الصفه المشبهه", "صفه مشبهه"), ("اسم التفضيل", "تفضيل"),
        ("المفعول المطلق|مفعول مطلق", "مطلق"), ("المفعول له|مفعول له", "لاجله|مفعول له"), ("المفعول معه|مفعول معه", "معه"), ("المفعول فيه|الظرف|ظرف", "ظرف|فيه"),
        ("المفعول به|مفعول به|مفعوليها|المتعدي", "مفعول به"), ("المستثني|الاستثناء", "مستثني|استثناء"), ("المنادي", "منادي"), ("التمييز", "تمييز"), ("الحال", "حال"),
        ("الفاعل|فاعل", "فاعل"), ("المبتدا", "مبتدا"), ("الخبر|خبر", "خبر"), ("المضمر|ضمير", "ضمير"), ("الاشاره", "اشاره"), ("الموصول", "موصول"),
        ("التعجب", "تعجب"), ("نعم وبءس|المدح", "مدح|ذم"), ("الماضي", "ماض"), ("المضارع", "مضارع"), ("الامر", "امر"), ("الناقصه|كان", "كان|ناقص"),
        ("المقاربه", "مقاربه"), ("حروف الجر|الجر", "جر"), ("المجرور|الاضافه|المضاف", "مضاف|مجرور"), ("العطف", "عطف|معطوف"), ("التاكيد|التوكيد", "توكيد|تاكيد"),
        ("البدل", "بدل"), ("النعت|الصفه", "نعت|صفه"), ("المثني", "مثني"), ("المجموع|الجمع", "جمع"), ("العلم", "علم"), ("المعرفه", "معرفه|علم|ضمير"),
        ("النكره", "نكره"), ("المصدر", "مصدر"), ("العدد", "عدد|تمييز"), ("المءنث", "مءنث|تانيث"), ("الكافه", "كافه"), ("الحرف", "حرف")]
# words that make a parenthesised fragment a TERM (a name, a definition), not an example sentence (OURS)
TERMS = set(F.norm(w) for w in F.words("اسم أسماء الاسم الأسماء فعل الفعل أفعال الأفعال حرف الحرف حروف الحروف معنى دل يدل الصفة المشبهة التعجب العدد الجر الإعراب الاعراب المبني المعرب مضاف المضاف المقاربة الناقصة التفضيل الفاعل المفعول لواحقه مكسورة نون مانع التقديم أشير أنبه الكلمتين"))
REASON = re.compile(r"(لأن|لأنه|لأنها|لأنهما|لكونه|لكونها|لكون|لئلا|إذ لو|لعدم|لامتناع|لاستلزام)")
KHILAF = re.compile(r"(عند سيبويه|عند الأخفش|عند الكوفيين|عند البصريين|عند الكسائي|عند الفراء|عند المبرد|خلافا ل|وقال الرضي|وذهب [^ ]+ إلى|والمذهب|وفيه خلاف|اختلفوا)")
PAREN = re.compile(r"\(([^()]{4,60})\)")
def sentence_at(line, k=0, lo=90, hi=420):
    """a verbatim sentence of the line from char k: cut at «.» / «؛» after ≥ lo chars, else ≤ hi chars at a word end"""
    t = line[k:]
    m = re.search(r"^(.{%d,%d}?[.؛])(?:\s|$)" % (lo, hi), t, re.S)
    if m: return m.group(1).strip()
    t = t[:hi]; return (t[:t.rfind(" ")] if len(t) == hi and " " in t else t).strip()
def toc():
    P = F.pages(); H = []
    for pi, (run, vp, L) in enumerate(P):
        for li, l in enumerate(L):
            m = re.fullmatch(r"\s*“\s*\(?([^“”]{2,40}?)\)?\s*”\s*:?\s*", l)
            if m and m.group(1).strip() not in NOT_HEAD: H.append({"n": len(H) + 1, "ar": m.group(1).strip(), "line": l, "page": vp, "run": run})
    for k, h in enumerate(H): h["to"] = H[k + 1]["page"] if k + 1 < len(H) else "2:412"
    return H
def main():
    T, M, P = F.text_stream(); pos = {}
    for i, w in enumerate(T): pos.setdefault(w, []).append(i)
    K = json.load(open(os.path.join(ROOT, "content/rules/coverage_kafiya.json"), encoding="utf-8"))["entries"]
    H = toc(); json.dump({"book": BOOK, "source": "research/sources/fawaid-diyaiyya-jami-src.txt", "generated_by": "tools/ledger/fawaid_ledger.py",
                         "review": "pending-scholarly-review", "note": "the Kāfiya's sections as the e-text heads them: a paragraph that is one “ … ” quote; the ten that are a gloss, a sentence or a list item are left out by hand (NOT_HEAD). Known limit: a section whose head the e-text runs into a sentence (الفاعل، المعرب …) has no row of its own.",
                         "sections": H}, open(TOC, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    rows, probes = [], []
    for e in K:
        ws = [F.norm(w) for w in F.words(e["ar"]) if w not in ("و", "ف")]
        b = F.locate(F.words(e["ar"]), T, pos)
        r = {"id": "F:" + e["id"], "kafiya": e["id"], "kafiya_ar": e["ar"], "kafiya_status": e["status"], "carried_by": [{"kafiya": e["id"]}] + [{"note": c[5:]} for c in e.get("carried_by", []) if isinstance(c, str) and c.startswith("note:")]}
        L = min(len(ws), 14)
        if not (b and b[2] >= 0.85 and T[b[0]] in ws[:2] and (b[1] - b[0]) <= 10 * L):
            r.update({"located": False, "status": e["status"], "why": "not located in Jāmī's text: the shelf's line is the Ottoman notebook's wording, or Jāmī quotes the matn otherwise"})
            rows.append(r); continue
        (p0, l0), (p1, l1) = M[b[0]], M[b[1]]
        run, vp, lines = P[p0]
        # the span's lines (from the head's line to the last matched word's line, at most 8 lines)
        span = []
        for pi in range(p0, p1 + 1):
            for li, l in enumerate(P[pi][2]):
                if (pi, li) >= (p0, l0) and (pi, li) <= (p1, l1): span.append((P[pi][1], l))
        span = span[:8]
        rule = sentence_at(lines[l0])
        ex = []
        for vp2, l in span:
            for m in PAREN.finditer(l):
                x = m.group(1).strip()
                if re.search(r"[0-9٠-٩/]|^(أي|يعني)\b", x) or len(F.words(x)) < 2 or not re.search("[ء-ي]", x): continue
                xw = [F.norm(w) for w in F.words(x)]
                if all(w in ws for w in xw) or any(w in TERMS for w in xw): continue   # a term or the matn itself, not an example
                if x not in [y["s"] for y in ex]: ex.append({"s": x, "page": vp2})
        ex = ex[:4]
        reasons = []
        for vp2, l in span:
            for sm in re.finditer(r"[^.؛]*" + REASON.pattern + r"[^.؛]*[.؛]?", l):
                s = sm.group(0).strip()
                if 25 <= len(s) <= 300 and s not in [x["ar"] for x in reasons]: reasons.append({"ar": s, "page": vp2})
        kh = []
        near = [(P[pi][1], l) for pi in range(p0, min(len(P), max(p1, p0) + 2)) for l in P[pi][2]]   # the khilāf Jāmī names on the row's pages
        for vp2, l in near:
            for sm in re.finditer(r"[^.؛]*" + KHILAF.pattern + r"[^.؛]*[.؛]?", l):
                s = sm.group(0).strip()
                if 25 <= len(s) <= 320 and s not in [x["ar"] for x in kh]: kh.append({"ar": s, "page": vp2})
        head = F.fold(" ".join(ws[:6]))
        role = next((re_ for kw, re_ in ROLE if re.search(kw, " " + head + " ")), None)
        if not role:   # an example row of the shelf (D…): the role of the toc section the place falls in
            sec = None
            for h in H:
                if (int(h["page"].split(":")[0]), int(h["page"].split(":")[1])) <= (int(vp.split(":")[0]), int(vp.split(":")[1])): sec = h
            if sec: role = next((re_ for kw, re_ in ROLE if re.search(kw, " " + F.fold(sec["ar"]) + " ")), None); r["section"] = sec["ar"]
        r.update({"located": True, "score": round(b[2], 2), "page": vp, "rule": rule, "examples": ex, "reasons": reasons[:3], "khilaf": kh[:3], "role": role})
        for k, x in enumerate(ex):
            if role: probes.append({"id": r["id"] + "#" + str(k + 1), "s": x["s"], "re": role})
        rows.append(r)
    hand = json.load(open(HAND, encoding="utf-8"))["probes"] if os.path.exists(HAND) else []
    if "--no-prove" not in sys.argv:
        json.dump({"probes": probes, "hand": hand}, open(CACHE + ".in", "w", encoding="utf-8"), ensure_ascii=False)
        subprocess.run(["node", os.path.join(HERE, "fawaid_prove.js"), CACHE + ".in", CACHE], check=True)
        os.remove(CACHE + ".in")
    res = json.load(open(CACHE, encoding="utf-8")) if os.path.exists(CACHE) else {"probes": {}, "hand": {}}
    for r in rows:
        if not r.get("located"): continue
        pr = [p for p in probes if p["id"].startswith(r["id"] + "#")]
        got = {p["id"]: res["probes"].get(p["id"]) for p in pr}
        hp = [h for h in hand if h["entry"] == r["id"]]; hgot = {h["id"]: res["hand"].get(h["id"]) for h in hp}
        r["probes"] = [{"id": k, "ok": bool(v and v["ok"]), "got": (v or {}).get("got", "")[:160]} for k, v in got.items()] + \
                      [{"id": k, "hand": True, "ok": bool(v and v["ok"]), "got": (v or {}).get("got", "")[:160]} for k, v in hgot.items()]
        if any(x["ok"] for x in r["probes"]): r["status"] = "applied"
        elif any(x.get("hand") and not x["ok"] for x in r["probes"]): r["status"] = "warn"
        elif r["kafiya_status"] in ("applied", "noted", "not-automatable"): r["status"] = r["kafiya_status"]; r["joined"] = True
        else: r["status"] = "open"
    # the khilāf Jāmī names, over the whole edition: a sentence that sets a school or a grammarian against another — NAMED, never resolved; each set
    # beside the Inṣāf mas'ala it shares the most words with (content/rules/insaf_masail.json — the app's khilāf links), when it shares enough
    SCH = re.compile(r"(عند سيبويه|عند الأخفش|عند الكوفيين|عند البصريين|عند الكسائي|عند الفراء|عند المبرد|خلافا للكوفيين|خلافا للبصريين|خلافا لسيبويه|خلافا للأخفش|وذهب الكوفيون|وقال الكوفيون|وذهب البصريون|وقال البصريون|ذهب الكوفيون|ذهب البصريون)")
    INS = json.load(open(os.path.join(ROOT, "content/rules/insaf_masail.json"), encoding="utf-8"))["masail"]
    STOPW = set(F.norm(w) for w in F.words("في من على الى إلى عن أن ان إن هو هي ما لا لم قد كان التي الذي ذلك هذا عند وهو وذهب ذهب الكوفيون البصريون الكوفيين البصريين وقال قال لأن انه أنه إنه به له"))
    def cw(t): return set(w for w in (F.norm(x) for x in F.words(t)) if len(w) > 2 and w not in STOPW)
    IMAP = json.load(open(os.path.join(HERE, "fawaid_khilaf_insaf.json"), encoding="utf-8"))["map"]   # by hand, OURS
    KH = []
    for pi, (run, vp, L) in enumerate(P):
        for l in L:
            for sm in re.finditer(r"[^.؛]*" + SCH.pattern + r"[^.؛]*[.؛]?", l):
                t = sm.group(0).strip()
                if not (25 <= len(t) <= 360) or any(k["ar"] == t for k in KH): continue
                sec = None
                for h in H:
                    if (int(h["page"].split(":")[0]), int(h["page"].split(":")[1])) <= (int(vp.split(":")[0]), int(vp.split(":")[1])): sec = h["ar"]
                k = {"ar": t, "page": vp, "section": sec, "names": sorted(set(re.findall(r"سيبويه|الأخفش|الكوفي\w*|البصري\w*|الكسائي|الفراء|المبرد", t)))}
                n = IMAP.get(vp)
                if n: k["insaf"] = {"n": n, "title": next(m["title_ar"] for m in INS if m["n"] == n)}
                KH.append(k)
    C = Counter(r["status"] for r in rows)
    doc = {"book": BOOK, "title": "الْفَوَائِدُ الضِّيَائِيَّةُ شَرْحُ كَافِيَةِ ابْنِ الْحَاجِبِ", "source": "research/sources/fawaid-diyaiyya-jami-src.txt",
           "edition": "Shamela 11370 (the Golden Shamela) — ed. Usāma Ṭāhā al-Rifāʿī, two volumes (study + edition); Shamela.org's EPUB of the BOK file (2022-04-05), which declares Creative Commons BY-NC-SA 3.0. The edition's own rights: to be checked by the owner.",
           "generated_by": "tools/ledger/fawaid_ledger.py", "tag": "f371", "review": "pending-scholarly-review",
           "counts": {"rows": len(rows), "located": sum(1 for r in rows if r.get("located")), **{k: C.get(k, 0) for k in ("applied", "noted", "not-automatable", "open", "warn")},
                      "hand_miss": [p["id"] for r in rows for p in r.get("probes", []) if p.get("hand") and not p["ok"]], "applied_by_jami_example": sum(1 for r in rows if r["status"] == "applied" and any(x["ok"] and not x.get("hand") for x in r.get("probes", []))),
                      "probes": len(probes), "probes_ok": sum(1 for v in res["probes"].values() if v and v["ok"]), "hand": len(hand),
                      "reasons": sum(len(r.get("reasons", [])) for r in rows), "khilaf": sum(len(r.get("khilaf", [])) for r in rows), "sections": len(H)},
           "khilaf": KH, "rows": rows}
    doc["counts"]["khilaf_named"] = len(KH); doc["counts"]["khilaf_insaf"] = sum(1 for k in KH if k.get("insaf"))
    # between the books: where al-Jāmī and another book of the shelf differ (by hand, OURS) — both sides must stand verbatim at their page
    KB = json.load(open(os.path.join(HERE, "fawaid_khilaf_books.json"), encoding="utf-8"))["rows"]
    def _page_has(path, pg, s):
        cur, buf = None, {}
        for l in open(os.path.join(ROOT, path), encoding="utf-8"):
            m = re.match(r"^=== p\. \d+ \((\d+:\d+)\)", l)
            if m: cur = m.group(1); continue
            if cur: buf[cur] = buf.get(cur, "") + l
        return s in buf.get(pg, "")
    for k in KB:
        assert _page_has("research/sources/fawaid-diyaiyya-jami-src.txt", k["jami"]["page"], k["jami"]["ar"]), k["id"]
        assert _page_has(k["other"]["file"], k["other"]["page"], k["other"]["ar"]), k["id"]
    doc["khilaf_books"] = KB; doc["counts"]["khilaf_books"] = len(KB)
    # the Molla Câmî sheet (content/catechism/jami.json, the 80 Ottoman questions) joined to Jāmī's page: each question's Arabic quotes found in the
    # text — «exact» = the quote's letters in a row, «near» = locate() ≥ 0.85 within 3 × its length; the page kept is the first one at or after the
    # previous question's, within −10 … +40 pages of it (the sheet follows the book; a hit further off is another place and is not kept), and the ledger rows on that page or the next carry the question's number
    CAT = json.load(open(os.path.join(ROOT, "content/catechism/jami.json"), encoding="utf-8"))["items"]
    pkey = lambda vp: tuple(int(x) for x in vp.split(":"))
    def contig(ws):
        ws = [F.norm(w) for w in ws if w not in ("و", "ف")]
        if len(ws) < 3: return []
        return [p for p in pos.get(ws[0], []) if T[p:p + len(ws)] == ws]
    MC, prev = [], (1, 163)
    for it in CAT:
        qs = []
        for a in it.get("ar", []):
            ws = F.words(a); hits = [(p, "exact") for p in contig(ws)]
            if not hits:
                r = F.locate(ws, T, pos)
                if r and r[2] >= 0.85 and r[1] - r[0] <= 3 * len(ws): hits = [(r[0], "near")]
            pgs = sorted({(P[M[p][0]][1], how) for p, how in hits}, key=lambda x: pkey(x[0]))
            if pgs: qs.append({"ar": a, "pages": [x[0] for x in pgs], "how": pgs[0][1]})
        allp = sorted({pg for q in qs for pg in q["pages"]}, key=pkey)
        near = [pg for pg in allp if pkey(pg)[0] == prev[0] and -10 <= pkey(pg)[1] - prev[1] <= 40]   # the sheet follows the book: a far page is another place
        after = [pg for pg in near if pkey(pg) >= prev]
        page = (after or sorted(near, key=lambda pg: abs(pkey(pg)[1] - prev[1])) or [None])[0]
        if page and pkey(page) > prev: prev = pkey(page)
        MC.append({"n": it["n"], "q_tr": it["q"]["tr"], "page": page, "quotes": qs})
    for r in rows:
        if r.get("page"):
            near = [m["n"] for m in MC if m["page"] and 0 <= (pkey(m["page"])[1] - pkey(r["page"])[1]) <= 1 and pkey(m["page"])[0] == pkey(r["page"])[0]]
            if near: r["molla_cami"] = near
    doc["molla_cami"] = MC
    doc["counts"]["molla_cami_joined"] = sum(1 for m in MC if m["page"]); doc["counts"]["molla_cami_rows"] = sum(1 for r in rows if r.get("molla_cami"))
    json.dump(doc, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    # «Neden?» — Jāmī's reasons, as PROPOSALS beside the reason chain (never overwriting it): by the Kāfiya row's notes
    il = [{"id": r["id"] + "/r" + str(k + 1), "kafiya": r["kafiya"], "notes": [c["note"] for c in r["carried_by"] if "note" in c], "ar": x["ar"], "page": x["page"],
           "book": BOOK, "status": "proposed"} for r in rows for k, x in enumerate(r.get("reasons", []))]
    json.dump({"about": "v371-F — al-Jāmī's reasons («لأن …») for the Kāfiya's rulings the shelf holds, cut verbatim with the page: PROPOSALS for the «Neden?» chain, shown beside it, never in its place. The madrasa's book of ʿilal: where the chain's reason is thinner, the teacher may choose this one. Review: pending-scholarly-review.",
               "review": "pending-scholarly-review", "rows": il}, open(ILAL, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    # ML — Jāmī's examples with the role the ruling names, in the typed-corpus format (content/eval/typed_sentences.jsonl), marked by source
    with open(ML, "w", encoding="utf-8") as f:
        for r in rows:
            for k, x in enumerate(r.get("examples", [])):
                ok = next((p["ok"] for p in r.get("probes", []) if p["id"] == r["id"] + "#" + str(k + 1)), None)
                f.write(json.dumps({"id": "fawaid:" + r["kafiya"] + "#" + str(k), "text": x["s"], "vowelled": False,
                                    "source": {"book": BOOK, "ledger": "coverage_fawaid.json", "entry": r["id"], "file": "research/sources/fawaid-diyaiyya-jami-src.txt", "page": x["page"]},
                                    "verse": False, "expect": {"role": {"any": r["role"]}} if r.get("role") else {"role": {"any": "معرب|مبني|مرفوع|منصوب|مجرور|مجزوم"}},
                                    "ruling": r["rule"][:300], "engine_ok": ok, "by": "fawaid", "review": "pending-scholarly-review"}, ensure_ascii=False) + "\n")
    md(doc, H)
    print(OUT, json.dumps(doc["counts"], ensure_ascii=False))
def md(doc, H):
    c = doc["counts"]; R = doc["rows"]
    O = ["# Book coverage — al-Jāmī, al-Fawāʾid al-Ḍiyāʾiyya, joined to the Kāfiya on the shelf (v371-F, 2026-12-10)", "",
         "Source: `research/sources/fawaid-diyaiyya-jami-src.txt` — " + doc["edition"], "",
         f"**{c['rows']} rows** (the rule rows of `coverage_kafiya.json`); **located in Jāmī: {c['located']}**. Status: applied {c['applied']} (by Jāmī's own example "
         f"through the engine: {c['applied_by_jami_example']}) · noted {c['noted']} · not automatable {c['not-automatable']} · open {c['open']} · ⚠ {c['warn']}. Probes: {c['probes_ok']} of {c['probes']} "
         f"of Jāmī's printed (unvowelled) examples named by the engine. Reasons cut: {c['reasons']}; khilāf sentences: {c['khilaf']}; the toc: {c['sections']} sections.", "",
         "## Located rows", ""]
    for r in R:
        if r.get("located"): O.append(f"- `{r['kafiya']}` p. {r['page']} [{r['status']}] «{r['kafiya_ar'][:60]}» → Jāmī: «{r['rule'][:120]}»")
    O += ["", "## Not located (the shelf's line in other words than Jāmī's matn)", "", ", ".join(r["kafiya"] for r in R if not r.get("located")), "",
          "## The khilāf Jāmī names (for the hoca — named, never resolved here)", ""]
    for r in R:
        for k in r.get("khilaf", []): O.append(f"- `{r['kafiya']}` p. {k['page']}: «{k['ar'][:220]}»")
    O += ["", f"## The khilāf Jāmī names over the whole book ({len(doc['khilaf'])}; beside the Inṣāf mas'ala on the same question, by hand — named, not resolved)", ""]
    for k in doc["khilaf"]: O.append(f"- p. {k['page']} [{k['section']}] {'/'.join(k['names'])}: «{k['ar'][:200]}»" + (f" — Inṣāf {k['insaf']['n']} «{k['insaf']['title']}»" if k.get("insaf") else ""))
    O += ["", f"## The Molla Câmî sheet joined to Jāmī's pages ({doc['counts']['molla_cami_joined']} of {len(doc['molla_cami'])} questions placed by their Arabic quotes; {doc['counts']['molla_cami_rows']} ledger rows carry a question)", ""]
    for m in doc["molla_cami"]: O.append(f"- S{m['n']} p. {m['page'] or '—'}: {m['q_tr']}")
    O += ["", f"## Between the books: where al-Jāmī and another book of the shelf differ ({len(doc.get('khilaf_books', []))}; named, not resolved — for the hoca)", ""]
    for k in doc.get("khilaf_books", []): O.append(f"- {k['id']} {k['question']}: al-Jāmī p. {k['jami']['page']} «{k['jami']['ar']}» — {k['other']['book']} p. {k['other']['page']} «{k['other']['ar']}». {k['how']}")
    O += ["", "## The toc", ""] + [f"{h['n']}. {h['ar']} — p. {h['page']}" for h in H]
    open(MD, "w", encoding="utf-8").write("\n".join(O) + "\n")
if __name__ == "__main__": main()
