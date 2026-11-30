#!/usr/bin/env python3
"""suwar_src.py [cache dir] [out file] — build research/sources/suwar-min-hayat-al-sahaba-src.txt (v365-S1, tag stories365a) from the
cached Shamela pages of book 30089 (p1.html … pN.html, one per Shamela page, fetched one at a time and never altered). Run with `python3 -I`
(the cached html is downloaded data).

ʿAbd al-Raḥmān Raʾfat al-Bāshā (d. 1986), «صور من حياة الصحابة», Dār al-Adab al-Islāmī (Shamela book 30089). The owner, 2026-11-30, in his
words: «Copyright is not problem he has bestowed the rights to the ummah.»
The e-text is FULLY VOWELLED (the edition's vowels): they are kept exactly as given. The text is Shamela's, unchanged, except that HTML is
stripped and runs of spaces are folded; the footnote markers «(١)» stay in the matn as the e-text has them; the ligature ﷺ stays as given.
Each page, in the house format:
    === p. <shamela page> (<vol>:<printed page>) [<the companion's chapter heading>] ===
    <the matn's paragraphs>
    --- hashiya ---
    <the notes (word glosses), if the page has any — NEVER authored>
Pages not yet in the cache are listed on stdout, so the file can be rebuilt when the download is complete.
"""
import sys, re, html, os, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
D = sys.argv[1] if len(sys.argv) > 1 else "/tmp/claude-0/-home-user-Gallagher-s-Index-with-Python/612c64cf-e6b9-547d-9c53-f32b7b6377b6/scratchpad/newsrc/dl/30089"
OUT = sys.argv[2] if len(sys.argv) > 2 else str(ROOT / "research/sources/suwar-min-hayat-al-sahaba-src.txt")
def clean(x):
    x = re.sub(r'<a href="#p\d+" class="btn_tag[^>]*>.*?</a>', '', x, flags=re.S)
    x = re.sub(r'<br\s*/?>', '\n', x); x = re.sub(r'<[^>]+>', '', x); x = html.unescape(x).replace('\xa0', ' ')
    return '\n'.join(re.sub(r'[ \t]+', ' ', l).strip() for l in x.split('\n')).strip()
have = sorted(int(m.group(1)) for f in os.listdir(D) for m in [re.match(r'p(\d+)\.html$', f)] if m)
LAST = have[-1] if have else 0
out = ['# «صور من حياة الصحابة» لعبد الرحمن رأفت الباشا (ت ١٤٠٦ هـ / ١٩٨٦ م) — Shamela book 30089 (https://shamela.ws/book/30089).',
       '# The owner (2026-11-30): «Copyright is not problem he has bestowed the rights to the ummah.»',
       '# Shamela pages 1-%d as Shamela gives them (the e-text\'s own full vowelling kept); matn first, then «--- hashiya ---» (never authored).' % LAST,
       '# Header: === p. <shamela page> (<vol>:<printed page>) [<heading>] ===. Built by tools/authoring/suwar_src.py (python3 -I).', '']
miss, bad = [], []
for p in range(1, LAST + 1):
    f = os.path.join(D, 'p%d.html' % p)
    if not os.path.exists(f): miss.append(p); continue
    s = open(f, encoding='utf-8').read()
    m = re.search(r'<div class="nass[^"]*" data-page-id="(\d+)" data-page-num="(\d+)">(.*?)</div>\s*<div id="appended_pages">', s, re.S)
    if not m: bad.append(p); continue
    t = re.search(r'<title>(.*?)</title>', s, re.S); title = html.unescape(t.group(1)) if t else ''
    v = re.search(r'ج\s*(\d+)\s*-\s*ص', title); vol = v.group(1) if v else '1'
    parts = [x.strip() for x in title.split(' - ')]; head = parts[-2] if len(parts) >= 4 else ''
    hs = re.split(r'<hr[^>]*>', m.group(3), maxsplit=1)
    matn = [clean(x) for x in re.findall(r'<p(?: [^>]*)?>(.*?)</p>', hs[0], re.S)]
    ham = [clean(x) for x in re.findall(r'<p[^>]*>(.*?)</p>', hs[1], re.S)] if len(hs) > 1 else []
    out.append('=== p. %d (%s:%s) [%s] ===' % (p, vol, m.group(2), head))
    out += [x for x in matn if x]
    if any(ham): out.append('--- hashiya ---'); out += [x for x in ham if x]
    out.append('')
open(OUT, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(os.path.basename(OUT), 'pages', len(have), 'last', LAST, 'missing', miss[:10], 'unparsed', bad[:10], 'bytes', os.path.getsize(OUT))
