#!/usr/bin/env python3
"""story_imports_hayat_v371.py — v371-H (2026-12-10): story spans imported VERBATIM from Muḥammad Yūsuf al-Kāndhlawī's «حياة الصحابة»
(Shamela book 8528; the edition as Shamela names it: ed. Bashshār ʿAwwād Maʿrūf, Muʾassasat al-Risāla, Beirut, 1st ed. 1420/1999, 5 vols,
«ترقيم الكتاب موافق للمطبوع»). Run with python3 -I (the cache is downloaded data, parsed as text only):
  python3 -I tools/authoring/story_imports_hayat_v371.py <cache dir> [<out root>]
<cache dir> holds the Shamela pages p1.html … p1779.html of book 8528, fetched one at a time with pauses and never altered.
<out root> defaults to the app folder (arabic-app/). Writes, from the cache alone:
  research/sources/hayat-<slug>-src.txt         one per story: ONE contiguous run of whole paragraphs of the book, copied كما هو
  research/sources/hayat-al-sahaba-toc.json     the book's headings (Shamela's table of contents) with Shamela page and vol:printed page
  research/story-imports-hayat-2026-12-10.json  the manifest (titles, vol/page, words, level proposed, people, Qurʾān / ḥadīth, the
                                                classical source each narration names, overlaps, rights)
A paragraph is Shamela's <p> with its HTML stripped and runs of spaces folded (the converter of tools/authoring/tabaqat_src.py); nothing
else is changed in a line. A span is given as (Shamela page, paragraph index) to (Shamela page, paragraph index), both inclusive, indices
counted over the page's non-empty paragraphs from 0."""
import re, html, os, sys, json
D = sys.argv[1]
ROOT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
SRC = os.path.join(ROOT, "research", "sources")
BOOK = 8528
SPECS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "story_imports_hayat_v371.json"), encoding="utf-8"))


def clean(x):
    x = re.sub(r'<a href="#p\d+" class="btn_tag[^>]*>.*?</a>', '', x, flags=re.S)
    x = re.sub(r'<br\s*/?>', '\n', x); x = re.sub(r'<[^>]+>', '', x); x = html.unescape(x).replace('\xa0', ' ')
    return '\n'.join(re.sub(r'[ \t]+', ' ', l).strip() for l in x.split('\n')).strip()


def page(p):
    """(vol, printed page, Shamela's section title, [paragraphs], [(toc page, heading, depth)])"""
    s = open(os.path.join(D, 'p%d.html' % p), encoding='utf-8').read()
    m = re.search(r'<div class="nass[^"]*" data-page-id="(\d+)" data-page-num="(\d+)">(.*?)</div>\s*<div id="appended_pages">', s, re.S)
    if not m: raise SystemExit('page %d: no text div' % p)
    t = re.search(r'<title>(.*?)</title>', s, re.S); title = html.unescape(t.group(1)) if t else ''
    v = re.search(r'ج\s*(\d+)', title); vol = v.group(1) if v else '?'
    parts = [x.strip() for x in title.split(' - ')]
    sec = parts[-2] if len(parts) >= 3 else ''
    paras = [x for x in (clean(y) for y in re.findall(r'<p(?: [^>]*)?>(.*?)</p>', m.group(3), re.S)) if x]
    toc = []; a = s[s.find('<aside'):s.find('</aside>')]; d = 0
    for n in re.finditer(r'<ul>|</ul>|href="https://shamela\.ws/book/%d/(\d+)"[^>]*>([^<]*)</a>' % BOOK, a):
        if n.group(0) == '<ul>': d += 1
        elif n.group(0) == '</ul>': d -= 1
        else: toc.append((int(n.group(1)), html.unescape(n.group(2)).strip(), d))
    return vol, m.group(2), sec, paras, toc


pages = sorted(int(m.group(1)) for f in os.listdir(D) for m in [re.match(r'p(\d+)\.html$', f)] if m)
if not pages: raise SystemExit('empty cache')
missing = [p for p in range(1, pages[-1] + 1) if p not in set(pages)]
P = {p: page(p) for p in pages}

# ---- the table of contents: every heading any page's side-menu shows, placed by its Shamela page
seen = {}
for p in pages:
    for tp, h, d in P[p][4]:
        k = (tp, h)
        if k not in seen or d < seen[k]: seen[k] = d
toc = []
for (tp, h), d in sorted(seen.items(), key=lambda kv: (kv[0][0], kv[1])):
    vol, pn = (P[tp][0], P[tp][1]) if tp in P else ('?', '?')
    toc.append({"heading": h, "shamela_page": tp, "vol": int(vol) if vol.isdigit() else None,
                "page": int(pn) if pn.isdigit() and pn != '0' else None, "depth_in_shamela_menu": d})
# ---- the book's own bāb headings, as its text gives them («الباب الأول» … «الباب الحادي عشر»), and «باب الجهاد», which the text gives
#      without its number but Shamela's menu has as a heading of its own
babs = []
for p in pages:
    ps = P[p][3]
    for k, x in enumerate(ps):
        m = re.match(r'^\[?(الباب (?:ال\S+)(?: عشر)?)\]?(?: (باب .*?))?\]?$', x)
        if m:
            title = m.group(2) or (re.sub(r'^\[|\]$', '', ps[k + 1]) if k + 1 < len(ps) else '')
            babs.append({"bab": m.group(1), "title": title, "shamela_page": p, "para": k,
                         "vol": int(P[p][0]), "page": int(P[p][1]) or None, "source": "the text"})
for e in toc:
    if re.fullmatch(r'باب \S+', e["heading"]) and not any(b["title"].startswith(e["heading"]) for b in babs):
        babs.append({"bab": "[الباب السادس — by its place; the text gives no number]", "title": e["heading"], "shamela_page": e["shamela_page"], "para": 0,
                     "vol": e["vol"], "page": e["page"], "source": "Shamela's menu"})
babs.sort(key=lambda b: (b["shamela_page"], b["para"]))
def bab_at(p, k):
    bs = [b for b in babs if (b["shamela_page"], b["para"]) <= (p, k)]
    return ("%s — %s" % (bs[-1]["bab"], bs[-1]["title"])) if bs else None
def para_of(e):
    ps = P[e["shamela_page"]][3] if e["shamela_page"] in P else []
    for k, x in enumerate(ps):
        if x.strip('[]() ').startswith(e["heading"][:20]): return k
    return 0
for e in toc: e["in_bab"] = bab_at(e["shamela_page"], para_of(e))
json.dump({"book": "«حياة الصحابة» — محمد يوسف بن محمد إلياس الكاندهلوي (ت ١٣٨٤ هـ / 1965)",
           "shamela_book": BOOK, "url": "https://shamela.ws/book/%d" % BOOK,
           "edition": "as Shamela names it: حققه وضبط نصه وعلق عليه الدكتور بشار عوّاد معروف — مؤسسة الرسالة للطباعة والنشر والتوزيع، بيروت، الطبعة الأولى ١٤٢٠ هـ / ١٩٩٩ م — عدد الأجزاء ٥ — [ترقيم الكتاب موافق للمطبوع]",
           "shamela_pages": [pages[0], pages[-1]], "missing_pages": missing,
           "note": ("Built from the side-menu (فصول الكتاب) of every cached page of the Shamela reading view, by tools/authoring/story_imports_hayat_v371.py. "
                    "Shamela's tree is shallow and uneven: after «الباب الرابع باب الهجرة» every later heading, the later bābs included, stands at "
                    "the same depth under it, so the book's bābs are listed apart («babs», from the text's own bāb headings); «in_bab» is the bāb a heading "
                    "falls in. «vol»/«page» are the "
                    "printed volume and page of the heading's Shamela page (page null = the page carries no printed number). Shamela's menu has no "
                    "heading after vol. 4 p. 5 (its later pages all fall under «نكاحه صلى الله عليه وسلم بحفصة …»), so for vol. 4 only the bāb "
                    "headings of the text place a passage. The Shamela e-text stops at vol. 4 p. 205 (Shamela page 1779), inside bāb 12: the rest "
                    "of the printed book (the end of vol. 4 and vol. 5) is not in this e-text."),
           "babs": babs, "count": len(toc), "headings": toc},
          open(os.path.join(SRC, "hayat-al-sahaba-toc.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ---- the spans
AR = re.compile('[ً-ْٰـ]')
def words(ls): return sum(len(x.split()) for x in ls)
def heading_at(p, k):
    """the last Shamela menu heading at or before (p, k), placed by its paragraph on its page"""
    hs = [e for e in toc if (e["shamela_page"], para_of(e)) <= (p, k)]
    return hs[-1] if hs else None
def line_before(p, k):
    """the paragraph just before the span, when it is a short heading line of the book (not a narration)"""
    q = P[p][3][k - 1] if k > 0 else (P[p - 1][3][-1] if p - 1 in P and P[p - 1][3] else '')
    return q if len(q.split()) <= 25 and q.strip() != 'انتهى.' and not re.search(r'(أخرج|كذا في|رواه|قال)', q) else None
built = []
for sp in SPECS["stories"]:
    slug = sp["slug"]; (p0, k0), (p1, k1) = sp["from"], sp["to"]
    blocks = []
    for p in range(p0, p1 + 1):
        vol, pn, sec, paras, _ = P[p]
        a = k0 if p == p0 else 0; b = k1 if p == p1 else len(paras) - 1
        blocks.append((p, vol, pn, paras[a:b + 1], a > 0, b < len(paras) - 1))
    lines = [x for bl in blocks for x in bl[3]]
    vp0 = "%s:%s" % (blocks[0][1], blocks[0][2]); vp1 = "%s:%s" % (blocks[-1][1], blocks[-1][2])
    vps = vp0 if vp0 == vp1 else "%s–%s" % (vp0, blocks[-1][2])
    h = heading_at(p0, k0); bab = bab_at(p0, k0); hb = line_before(p0, k0)
    head = ["# حياة الصحابة — مقطع واحد متصل: «%s»" % sp["title"]["ar_plain"],
            "# Source text for the v371-H import «hayat-%s». Fetched from al-Maktaba al-Shamela (shamela.ws), book %d (pages cached 2026-12-10):" % (slug, BOOK),
            "#   «حياة الصحابة» — محمد يوسف بن محمد إلياس بن محمد إسماعيل الكاندهلوي (ت ١٣٨٤ هـ / 1965)؛",
            "#   the edition as Shamela names it: حققه وضبط نصه وعلق عليه د. بشار عوّاد معروف، مؤسسة الرسالة، بيروت، ط ١، ١٤٢٠ هـ / ١٩٩٩ م (٥ أجزاء،",
            "#   «ترقيم الكتاب موافق للمطبوع»); volume %s, printed page(s) %s; the book's bāb «%s»;" % (
                blocks[0][1], vps.split(":", 1)[1] if vp0 == vp1 else "%s–%s" % (blocks[0][2], blocks[-1][2]), bab or ""),
            "#   the heading line just before the span: «%s» (not part of the span)." % (hb or "— none; see Shamela's menu: " + (h["heading"] if h else "")),
            "# ONE contiguous span of whole paragraphs, copied كما هو (as it is): the e-text's own partial vowelling, spelling, punctuation and its inline",
            "#   verse references «(السورة: ن)» untouched; the narration's own source line («أخرجه …»، «كذا في …»، «قال الهيثمي …») is the compiler's and",
            "#   stands. Nothing is normalised, joined, abridged or corrected. The Shamela e-text carries no footnotes: nothing of the editor's notes is copied.",
            "# Each block below is ONE Shamela page; a line «[…]» marks where a block stops before the end of the page's text or starts after its beginning.",
            "# Imported 2026-12-10 (v371-H) — NOT yet analysed (no iʿrāb, vowelling or glossary); for later authoring.", ""]
    body = []
    for p, vol, pn, ls, cutl, cutr in blocks:
        body.append("# https://shamela.ws/book/%d/%d — حياة الصحابة، %s/%s" % (BOOK, p, vol, pn))
        if cutl: body.append("[…]")
        body += ls
        if cutr: body.append("[…]")
        body.append("")
    open(os.path.join(SRC, "hayat-%s-src.txt" % slug), "w", encoding="utf-8").write("\n".join(head + body).rstrip("\n") + "\n")
    # every quoted source line must be a substring of the span (copied exactly)
    text = " ".join(lines)
    for q in sp.get("sources_named", []):
        if q not in text: raise SystemExit("%s: source quote not in span: %s" % (slug, q))
    for q in sp.get("quran_hadith", []):
        if q.get("text") and q["text"] not in text: raise SystemExit("%s: quoted text not in span: %s" % (slug, q["text"]))
    rec = {k: v for k, v in sp.items() if k not in ("from", "to")}
    rec["title"] = {k: v for k, v in sp["title"].items() if k != "ar_plain"}
    rec.update({"slug": "hayat-" + slug, "source_file": "research/sources/hayat-%s-src.txt" % slug, "vol_page": vps,
                "shamela_pages": [bl[0] for bl in blocks], "span": "Shamela p. %d ¶%d – p. %d ¶%d" % (p0, k0, p1, k1),
                "heading_before_span": hb, "shamela_menu_heading": h["heading"] if h else None, "bab": bab, "words": words(lines)})
    built.append(rec)
    print(rec["slug"], vps, rec["words"], rec.get("level_proposed"))
man = {k: v for k, v in SPECS.items() if k != "stories"}
man["count"] = len(built); man["stories"] = built
json.dump(man, open(os.path.join(ROOT, "research", "story-imports-hayat-2026-12-10.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(built), "spans;", len(toc), "headings;", len(pages), "pages; missing", missing[:10])
