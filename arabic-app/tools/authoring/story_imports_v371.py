#!/usr/bin/env python3
"""story_imports_v371.py — v371-I (2026-12-10): the 29 story spans imported VERBATIM from Ibn Saʿd's «الطبقات الكبرى» (Shamela 1686) and
al-Dhahabī's «سير أعلام النبلاء» (Shamela 10906, ط الرسالة), written as research/sources/<slug>-src.txt (+ -witness.txt from the
Dār al-Ḥadīth print, Shamela 22669). Run with python3 -I:
  python3 -I tools/authoring/story_imports_v371.py <siyar-cache.txt> <dh-cache.txt> <out dir> [<built.json>]
<siyar-cache.txt> / <dh-cache.txt> are the cached Shamela pages of 10906 (pp. 4638–4654, 5503–5550) and 22669 (pp. 3293–3299, 3929–3957)
turned into text by tools/authoring/shamela_src.py; the Ṭabaqāt spans are cut from research/sources/tabaqat-ibn-sad-src.txt. A Ṭabaqāt span is
one khabar WHOLE (its isnād line(s) to the next khabar or tarjama); a Siyar span is a run of whole lines of the cache. Nothing is changed in a line."""
import re, sys, json, os
SIY, DH, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
BUILT = sys.argv[4] if len(sys.argv) > 4 else None
TAB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "research", "sources", "tabaqat-ibn-sad-src.txt")
SPECS = [
 {
 "slug": "tabaqat-ghulam-muallam",
 "book": "tabaqat",
 "line": 9628
 },
 {
 "slug": "tabaqat-umar-wa-jariya-hazila",
 "book": "tabaqat",
 "line": 10778
 },
 {
 "slug": "tabaqat-taam-umar",
 "book": "tabaqat",
 "line": 10808
 },
 {
 "slug": "tabaqat-umar-wa-al-fitam",
 "book": "tabaqat",
 "line": 10970,
 "head": 10969
 },
 {
 "slug": "tabaqat-umar-wa-mutammim",
 "book": "tabaqat",
 "line": 11616
 },
 {
 "slug": "tabaqat-umm-sulaym-wa-abu-talha",
 "book": "tabaqat",
 "line": 18072
 },
 {
 "slug": "tabaqat-said-wa-abd-al-malik",
 "book": "tabaqat",
 "line": 18532
 },
 {
 "slug": "tabaqat-said-wa-al-sakran",
 "book": "tabaqat",
 "line": 18616,
 "head": 18615
 },
 {
 "slug": "tabaqat-said-yuzawwiju-ibnatahu",
 "book": "tabaqat",
 "line": 18619
 },
 {
 "slug": "tabaqat-dar-al-taam",
 "book": "tabaqat",
 "line": 21180
 },
 {
 "slug": "tabaqat-jawhar-fatima",
 "book": "tabaqat",
 "line": 21303
 },
 {
 "slug": "tabaqat-ata-yunsitu",
 "book": "tabaqat",
 "line": 24690
 },
 {
 "slug": "tabaqat-shurayh-wa-faras-umar",
 "book": "tabaqat",
 "line": 27433
 },
 {
 "slug": "tabaqat-shurayh-yaqdi-ala-ibnih",
 "book": "tabaqat",
 "line": 27450
 },
 {
 "slug": "tabaqat-uways-ala-shatt-al-furat",
 "book": "tabaqat",
 "line": 27840
 },
 {
 "slug": "tabaqat-abu-ghadira-al-dabbi",
 "book": "tabaqat",
 "line": 27846
 },
 {
 "slug": "tabaqat-ibrahim-al-taymi-fi-al-sijn",
 "book": "tabaqat",
 "line": 29368
 },
 {
 "slug": "siyar-abu-hanifa-yatruku-al-kalam",
 "book": "siyar",
 "lines": [
 155,
 169
 ],
 "entry_ar": "الإمام أبي حنيفة النعمان بن ثابت (رقم ١٦٣)"
 },
 {
 "slug": "siyar-kisa-abi-hanifa",
 "book": "siyar",
 "lines": [
 194,
 204
 ],
 "entry_ar": "الإمام أبي حنيفة النعمان بن ثابت (رقم ١٦٣)"
 },
 {
 "slug": "siyar-abu-hanifa-wa-al-mansur",
 "book": "siyar",
 "lines": [
 237,
 252
 ],
 "entry_ar": "الإمام أبي حنيفة النعمان بن ثابت (رقم ١٦٣)"
 },
 {
 "slug": "siyar-hammad-wa-al-wadai",
 "book": "siyar",
 "lines": [
 275,
 278
 ],
 "entry_ar": "الإمام أبي حنيفة النعمان بن ثابت (رقم ١٦٣)"
 },
 {
 "slug": "siyar-ibn-al-mubarak-inda-hammad-ibn-zayd",
 "book": "siyar",
 "lines": [
 386,
 400
 ],
 "entry_ar": "عبد الله بن المبارك (رقم ١١٢)"
 },
 {
 "slug": "siyar-ibn-al-mubarak-wa-al-sufiyya",
 "book": "siyar",
 "lines": [
 435,
 440
 ],
 "entry_ar": "عبد الله بن المبارك (رقم ١١٢)"
 },
 {
 "slug": "siyar-sabat-alaf-dirham",
 "book": "siyar",
 "lines": [
 456,
 461
 ],
 "entry_ar": "عبد الله بن المبارك (رقم ١١٢)"
 },
 {
 "slug": "siyar-ibn-al-mubarak-fi-al-kuttab",
 "book": "siyar",
 "lines": [
 604,
 610
 ],
 "entry_ar": "عبد الله بن المبارك (رقم ١١٢)"
 },
 {
 "slug": "siyar-mafawiz-al-isnad",
 "book": "siyar",
 "lines": [
 727,
 734
 ],
 "entry_ar": "عبد الله بن المبارك (رقم ١١٢)"
 },
 {
 "slug": "siyar-al-mubariz-bi-tarasus",
 "book": "siyar",
 "lines": [
 859,
 870
 ],
 "entry_ar": "عبد الله بن المبارك (رقم ١١٢)"
 },
 {
 "slug": "siyar-ya-abid-al-haramayn",
 "book": "siyar",
 "lines": [
 926,
 942
 ],
 "entry_ar": "عبد الله بن المبارك (رقم ١١٢)"
 },
 {
 "slug": "siyar-ibn-al-mubarak-inda-malik",
 "book": "siyar",
 "lines": [
 1088,
 1090
 ],
 "entry_ar": "عبد الله بن المبارك (رقم ١١٢)"
 }
 ]
HDR = re.compile(r'^=== p\. (\d+) \(([^)]*)\) \[([^\]]*)\] ===')
START = re.compile(r'^((قال: )?(أخبرنا|حدثنا|أخبرني|حدثني)|\[?[٠-٩]+ - )')
def load(f): return open(f, encoding="utf-8").read().split("\n")
TL, SL, DL = load(TAB), load(SIY), load(DH)
def page_at(L, i):
    for j in range(i, -1, -1):
        m = HDR.match(L[j])
        if m: return m.group(1), m.group(2), m.group(3)
def walk(L, a, b):
    """lines a..b (1-based, inclusive) of matn, grouped per Shamela page; hashiya skipped; returns [(page, vp, [lines], first_of_page, last_of_page)]"""
    blocks = []; inh = False; cur = None
    p = page_at(L, a - 1)
    cur = [p[0], p[1], []]
    for i in range(a - 1, b):
        l = L[i]; m = HDR.match(l)
        if m:
            if cur[2]: blocks.append(cur)
            cur = [m.group(1), m.group(2), []]; inh = False; continue
        if l.startswith('--- hashiya'): inh = True; continue
        if inh or not l.strip(): continue
        cur[2].append(l)
    if cur[2]: blocks.append(cur)
    return blocks
def unit_end(L, a):
    """Ṭabaqāt: the khabar starting at line a runs until the next line that starts a khabar or a tarjama"""
    i = a; last = a; inh = False
    while i < len(L):
        l = L[i]
        if HDR.match(l): inh = False; i += 1; continue
        if l.startswith('--- hashiya'): inh = True; i += 1; continue
        if inh or not l.strip(): i += 1; continue
        if START.match(l): break
        last = i + 1; i += 1
    return last
HAR = re.compile('[ً-ْٰـ]')
def key(s):
    s = HAR.sub('', s); s = re.sub('[أإآٱ]', 'ا', s).replace('ى', 'ي').replace('ة', 'ه')
    return re.sub(r'[^ء-ي]', '', s)
def words(blocks): return sum(len(x.split()) for b in blocks for x in b[2])
def witness(blocks):
    """the same passage in the Dār al-Ḥadīth print: exact substring from the span's first words to its last words"""
    lines = [x for b in blocks for x in b[2]]
    ws = " ".join(lines).split()
    k1 = key(" ".join(ws[-5:]))
    # DH as one stream with page marks
    stream = []; pg = None
    for l in DL:
        m = HDR.match(l)
        if m: pg = (m.group(1), m.group(2)); continue
        if l.startswith('--- hashiya'): pg = ("H",); continue
        if pg is None or pg[0] == "H" or not l.strip() or l.startswith('#'): continue
        stream.append((pg, l))
    # map key positions
    kchars = []; owner = []
    for si, (pg, l) in enumerate(stream):
        for ci, ch in enumerate(l):
            k = key(ch)
            if k: kchars.append(k); owner.append((si, ci))
    K = "".join(kchars)
    missing = []
    for li, l in enumerate(lines):          # the first span line this print also has
        a = K.find(key(" ".join(l.split()[:6])))
        if a >= 0: break
        missing.append(l)
    if a < 0: return None
    witness.missing = missing
    b = K.find(k1, a)
    if b < 0: return None
    b = b + len(k1) - 1
    (sa, ca), (sb, cb) = owner[a], owner[b]
    out = []
    for si in range(sa, sb + 1):
        pg, l = stream[si]
        s = l[(ca if si == sa else 0):(cb + 1 if si == sb else len(l))]
        # extend to the end of the word / closing punctuation on the last line
        if si == sb:
            rest = l[cb + 1:]; m = re.match(r'[^\s]*', rest); s += m.group(0)
        out.append((pg, s, si == sa and ca > 0, si == sb and cb + 1 + len(m.group(0)) < len(l) if si == sb else False))
    return out
manifest = []
for sp in SPECS:
    slug = sp["slug"]
    if sp["book"] == "tabaqat":
        a = sp.get("head", sp["line"]); b = unit_end(TL, sp["line"])
        blocks = walk(TL, a, b)
        vp0, vp1 = blocks[0][1], blocks[-1][1]
        head = [f"# {slug} — the exact passage of Ibn Saʿd (ت ٢٣٠ هـ)، «الطبقات الكبرى»، ط دار الكتب العلمية، بيروت ١٩٩٠، تحقيق محمد عبد القادر عطا — Shamela book 1686",
                f"#   (https://shamela.ws/book/1686), section «{page_at(TL, a-1)[2]}», vol:page {vp0}" + ("" if vp0 == vp1 else f"–{vp1}") + ".",
                "# Copied كما هو (as it is), letter for letter, from research/sources/tabaqat-ibn-sad-src.txt (lines %d–%d): the matn only — Shamela's page" % (a, b),
                "#   headers and the editor's ḥāshiya (footnotes) are left out; one khabar WHOLE, with its isnād, nothing joined, cut or corrected; the e-text is",
                "#   unvowelled and no vowel is added. Imported 2026-12-10 (v371-I) — NOT yet analysed (no iʿrāb, vowelling or glossary); for later authoring.",
                "# Rights: the classical text is public domain; the edition's apparatus (notes, headings added by the editor) is not copied.", ""]
        body = []
        for pg, vp, ls in blocks:
            body.append(f"--- span: Shamela pp. {pg}-{pg} ({vp}-{vp}) ---"); body += ls; body.append("")
        src = "\n".join(head + body)
        wit = None
    else:
        a, b = sp["lines"]
        blocks = walk(SL, a, b)
        vp0, vp1 = blocks[0][1], blocks[-1][1]
        sec = page_at(SL, a-1)[2]
        head = [f"# سير أعلام النبلاء — ترجمة {sp['entry_ar']}، مقطع واحد متصل",
                f"# Source text for the v371-I import «{slug}». Fetched from al-Maktaba al-Shamela (shamela.ws), book 10906 (pages cached 2026-11-19, re-read 2026-12-10):",
                "#   «سير أعلام النبلاء» ط الرسالة — شمس الدين أبو عبد الله محمد بن أحمد بن عثمان بن قَايْماز الذهبي (ت ٧٤٨ هـ)؛",
                f"#   the edition as Shamela names it: «ط الرسالة» (the Muʾassasat al-Risāla edition), volume {vp0.split(':')[0]}, printed page(s) {vp0.split(':')[1]}" + ("" if vp0 == vp1 else f"–{vp1.split(':')[1]}") + f"; entry «{sec}».",
                "# ONE contiguous span, copied كما هو (as it is): the edition's own (partial) vowelling, its spelling and punctuation, untouched — its footnote",
                "#   marks «(١)» included. The editor's footnotes themselves are NOT copied (the apparatus is the edition's, not public domain). Nothing is",
                "#   normalised, joined, abridged or corrected; al-Dhahabī's own remarks inside the span stand as he wrote them.",
                "# Each block below is ONE Shamela page; a line «[…]» marks where a block stops before the end of the page's text or starts after its beginning.",
                "# Imported 2026-12-10 (v371-I) — NOT yet analysed (no iʿrāb, vowelling or glossary); for later authoring.", ""]
        body = []
        for bi, (pg, vp, ls) in enumerate(blocks):
            v, p = vp.split(":")
            body.append(f"# https://shamela.ws/book/10906/{pg} — سير أعلام النبلاء ط الرسالة, {v}/{p}")
            # does the block start at the page's first matn line / end at its last?
            pl = walk(SL, [i for i, l in enumerate(SL) if l.startswith(f"=== p. {pg} ")][0] + 1, len(SL))[0][2]
            if ls[0] != pl[0]: body.append("[…]")
            body += ls
            if ls[-1] != pl[-1]: body.append("[…]")
            body.append("")
        src = "\n".join(head + body)
        wo = witness(blocks)
        wit = None
        if wo:
            wh = [f"# THE WITNESS for the v371-I import «{slug}» — the same span in «سير أعلام النبلاء» as Shamela names it «ط الحديث» (Dār al-Ḥadīth, Cairo),",
                  "#   book 22669 (https://shamela.ws/book/22669), pages fetched 2026-12-10. Copied exactly as its page gives it (almost unvowelled; spelling",
                  "#   and typos untouched), from the span's first words to its last; «[…]» marks text of the same paragraph left out before or after.",
                  "# The Risāla text in the -src.txt file is the import; this file is only for checking a reading."]
            for l in witness.missing:
                wh.append("# NOT in this print at this place: the span's opening line «%s»." % l)
            wh.append("")
            wb = []; lastpg = None
            for pg, s, cutl, cutr in wo:
                if pg != lastpg:
                    wb.append(f"# https://shamela.ws/book/22669/{pg[0]} — سير أعلام النبلاء ط الحديث, {pg[1].replace(':', '/')}"); lastpg = pg
                wb.append(("[…] " if cutl else "") + s + (" […]" if cutr else ""))
            wit = "\n".join(wh + wb) + "\n"
    open(f"{OUT}/{slug}-src.txt", "w", encoding="utf-8").write(src.rstrip("\n") + "\n")
    if wit: open(f"{OUT}/{slug}-witness.txt", "w", encoding="utf-8").write(wit)
    manifest.append({"slug": slug, "vp": [vp0, vp1], "shamela_pages": sorted({int(b[0]) for b in blocks}), "words": words(blocks),
                     "lines": [a, b], "witness": bool(wit), "text": " ".join(x for bl in blocks for x in bl[2])})
if BUILT: json.dump(manifest, open(BUILT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for m in manifest: print(m["slug"], m["vp"], m["words"], "W" if m["witness"] else "")
