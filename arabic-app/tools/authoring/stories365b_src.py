#!/usr/bin/env python3
"""stories365b_src.py <book> <pages> [cache dir] — the house-format source file of a Shamela book, for the page ranges read (v365-S2,
tag `stories365b`). Run with `python3 -I` (the cached html is downloaded data).

  books: iqd   → research/sources/al-iqd-al-farid-src.txt   «العقد الفريد» لابن عبد ربه (ت ٣٢٨ هـ)، دار الكتب العلمية، بيروت، ط ١، ١٤٠٤ هـ (Shamela 23789)
         kamil → research/sources/al-kamil-al-mubarrad-src.txt «الكامل في اللغة والأدب» للمبرد (ت ٢٨٥ هـ)، تحقيق محمد أبو الفضل إبراهيم،
                 دار الفكر العربي، القاهرة، ط ٣، ١٤١٧ هـ / ١٩٩٧ م (Shamela 8505)
  pages: «219-220,230-231» (Shamela page numbers)

The file holds ONLY the pages named (and any already in it: pages are merged, never dropped — another agent may build other ranges of the
same file and the orchestrator unions them). The text is Shamela's, unchanged, except that HTML is stripped and runs of spaces folded
(the converter of tools/authoring/tabaqat_src.py). Each page:
    === p. <shamela page> (<vol>:<printed page>) [<the heading Shamela shows for the page>] ===
    <the matn's paragraphs>
    --- hashiya ---
    <the editor's notes, if the page has any>
"""
import sys, re, html, os, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
SCR = "/tmp/claude-0/-home-user-Gallagher-s-Index-with-Python/612c64cf-e6b9-547d-9c53-f32b7b6377b6/scratchpad/newsrc/dl/"
BOOKS = {
 "iqd": ("al-iqd-al-farid-src.txt", "23789",
         "# «العقد الفريد» لابن عبد ربه الأندلسي (أبو عمر أحمد بن محمد، ت ٣٢٨ هـ)، دار الكتب العلمية، بيروت، الطبعة الأولى ١٤٠٤ هـ، ٨ أجزاء، «ترقيم الكتاب موافق للمطبوع» — Shamela book 23789 (https://shamela.ws/book/23789)."),
 "kamil": ("al-kamil-al-mubarrad-src.txt", "8505",
         "# «الكامل في اللغة والأدب» لمحمد بن يزيد المبرد، أبي العباس (ت ٢٨٥ هـ)، تحقيق محمد أبو الفضل إبراهيم، دار الفكر العربي، القاهرة، الطبعة الثالثة ١٤١٧ هـ / ١٩٩٧ م، ٤ أجزاء، «ترقيم الكتاب موافق للمطبوع وهو مذيل بالحواشي» — Shamela book 8505 (https://shamela.ws/book/8505)."),
}
HDR = re.compile(r"=== p\. (\d+) \(")
def clean(x):
    x = re.sub(r'<a href="#p\d+" class="btn_tag[^>]*>.*?</a>', '', x, flags=re.S)
    x = re.sub(r'<br\s*/?>', '\n', x); x = re.sub(r'<[^>]+>', '', x); x = html.unescape(x).replace('\xa0', ' ')
    return '\n'.join(re.sub(r'[ \t]+', ' ', l).strip() for l in x.split('\n')).strip()
def page_block(D, p):
    s = open(os.path.join(D, 'p%d.html' % p), encoding='utf-8').read()
    m = re.search(r'<div class="nass[^"]*" data-page-id="(\d+)" data-page-num="([^"]*)">(.*?)</div>\s*<div id="appended_pages">', s, re.S)
    if not m: return None
    t = re.search(r'<title>(.*?)</title>', s, re.S); title = html.unescape(t.group(1)) if t else ''
    parts = [x.strip() for x in title.split(' - ')]
    v = re.match(r'ج\s*(\S+)', parts[0]) if parts else None
    vol = v.group(1) if v else '1'
    head = parts[-2] if len(parts) >= 4 else ''
    body = m.group(3).split('<hr>', 1)
    matn = [clean(x) for x in re.findall(r'<p(?: [^>]*)?>(.*?)</p>', body[0], re.S)]
    ham = [clean(x) for x in re.findall(r'<p[^>]*>(.*?)</p>', body[1], re.S)] if len(body) > 1 else []
    out = ['=== p. %d (%s:%s) [%s] ===' % (p, vol, m.group(2), head)] + [x for x in matn if x]
    if any(ham): out += ['--- hashiya ---'] + [x for x in ham if x]
    return '\n'.join(out)
def ranges(spec):
    out = []
    for r in spec.split(','):
        a, _, b = r.partition('-'); out += list(range(int(a), int(b or a) + 1))
    return out
if __name__ == "__main__":
    book, spec = sys.argv[1], sys.argv[2]
    name, sid, head = BOOKS[book]
    D = sys.argv[3] if len(sys.argv) > 3 else SCR + sid
    OUT = ROOT / "research/sources" / name
    have = {}
    if OUT.exists():
        for blk in re.split(r"\n(?==== p\. )", OUT.read_text(encoding="utf-8")):
            m = HDR.match(blk)
            if m: have[int(m.group(1))] = blk.rstrip("\n")
    for p in ranges(spec):
        b = page_block(D, p)
        assert b, ("page missing or unparsed", p)
        have[p] = b
    pages = sorted(have)
    spans, a = [], pages[0]
    for x, y in zip(pages, pages[1:] + [None]):
        if y != x + 1: spans.append("%d" % a if a == x else "%d-%d" % (a, x)); a = y
    txt = [head,
           "# Only the Shamela pages read for the stories are here: %s. As Shamela gives them (the e-text's own scattered shaddas and vowels kept); matn first, then «--- hashiya ---»." % ", ".join(spans),
           "# Header: === p. <shamela page> (<vol>:<printed page>) [<heading>] ===. Built by tools/authoring/stories365b_src.py (python3 -I); pages are merged, never dropped.", ""]
    OUT.write_text("\n".join(txt) + "\n" + "\n\n".join(have[p] for p in pages) + "\n", encoding="utf-8")
    print(OUT.name, "pages", ", ".join(spans), "bytes", OUT.stat().st_size)
