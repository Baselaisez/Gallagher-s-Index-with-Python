#!/usr/bin/env python3
"""iqd_src.py [cache dir] [out file] [ranges] — build research/sources/al-iqd-al-farid-src.txt from the cached Shamela pages of book 23789,
«العقد الفريد» لابن عبد ربه الأندلسي (ت ٣٢٨ هـ)، ط دار الكتب العلمية، بيروت ١٤٠٤ هـ (v365-S1, tag stories365a).

Run with `python3 -I` (the cached html is downloaded data). `ranges` = Shamela pages to take, e.g. "380-400,1200-1210" (default: every
cached page). The text is Shamela's, unchanged, except that HTML is stripped and runs of spaces are folded (the converter of
tools/authoring/tabaqat_src.py). The e-text carries SOME vowels of the edition (Qurʾān, verse, a few words): they are kept as given.
Each page:
    === p. <shamela page> (<vol>:<printed page>) [<the page's heading in Shamela>] ===
    <the matn's paragraphs>
    --- hashiya ---
    <the editor's notes, if the page has any>
Another agent may build other ranges of the same book into the same file name; the pages are disjoint blocks in Shamela order, so two
builds are united by taking every «=== p. N» block of both (one per N) in page order.
"""
import sys, re, html, os, pathlib
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
D = sys.argv[1] if len(sys.argv) > 1 else "/tmp/claude-0/-home-user-Gallagher-s-Index-with-Python/612c64cf-e6b9-547d-9c53-f32b7b6377b6/scratchpad/newsrc/dl/23789"
OUT = sys.argv[2] if len(sys.argv) > 2 else str(ROOT / "research/sources/al-iqd-al-farid-src.txt")
RANGES = sys.argv[3] if len(sys.argv) > 3 else ""
def clean(x):
    x = re.sub(r'<a href="#p\d+" class="btn_tag[^>]*>.*?</a>', '', x, flags=re.S)
    x = re.sub(r'<br\s*/?>', '\n', x); x = re.sub(r'<[^>]+>', '', x); x = html.unescape(x).replace('\xa0', ' ')
    return '\n'.join(re.sub(r'[ \t]+', ' ', l).strip() for l in x.split('\n')).strip()
have = sorted(int(m.group(1)) for f in os.listdir(D) for m in [re.match(r'p(\d+)\.html$', f)] if m)
want = set()
for r in filter(None, RANGES.split(",")):
    a, _, b = r.partition("-"); want.update(range(int(a), int(b or a) + 1))
take = [p for p in have if not want or p in want]
out = ['# «العقد الفريد» لأبي عمر أحمد بن محمد بن عبد ربه الأندلسي (ت ٣٢٨ هـ)، ط دار الكتب العلمية، بيروت ١٤٠٤ هـ، ٨ أجزاء — Shamela book 23789 (https://shamela.ws/book/23789).',
       '# Shamela pages %s as Shamela gives them (the edition\'s few vowels kept); matn first, then «--- hashiya ---».' % (RANGES or "1-%d" % (have[-1] if have else 0)),
       '# Header: === p. <shamela page> (<vol>:<printed page>) [<heading>] ===. Built by tools/authoring/iqd_src.py (python3 -I).', '']
bad, miss = [], sorted(want - set(have))
for p in take:
    s = open(os.path.join(D, 'p%d.html' % p), encoding='utf-8').read()
    m = re.search(r'<div class="nass[^"]*" data-page-id="(\d+)" data-page-num="(\d+)">(.*?)</div>\s*<div id="appended_pages">', s, re.S)
    if not m: bad.append(p); continue
    t = re.search(r'<title>(.*?)</title>', s, re.S); title = html.unescape(t.group(1)) if t else ''
    v = re.search(r'ج\s*(\d+)\s*-\s*ص', title); vol = v.group(1) if v else '0'
    parts = [x.strip() for x in title.split(' - ')]; head = parts[-2] if len(parts) >= 4 else ''
    body = m.group(3); hs = re.split(r'<hr[^>]*>', body, maxsplit=1)
    matn = [clean(x) for x in re.findall(r'<p(?: [^>]*)?>(.*?)</p>', hs[0], re.S)]
    ham = [clean(x) for x in re.findall(r'<p[^>]*>(.*?)</p>', hs[1], re.S)] if len(hs) > 1 else []
    out.append('=== p. %d (%s:%s) [%s] ===' % (p, vol, m.group(2), head))
    out += [x for x in matn if x]
    if any(ham): out.append('--- hashiya ---'); out += [x for x in ham if x]
    out.append('')
open(OUT, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(os.path.basename(OUT), 'pages', len(take), 'missing', miss[:10], 'unparsed', bad[:10], 'bytes', os.path.getsize(OUT))
