#!/usr/bin/env python3
"""shamela_src_v373.py <book id> <cache dir> <out file> <header line> [--marked] — build a research/sources file from cached Shamela pages
(p1.html … pN.html of https://shamela.ws/book/<id>/<n>, fetched one at a time and never altered). Run with `python3 -I`. (v373-SRC)

The text is Shamela's, unchanged except that HTML is stripped and runs of spaces are folded. Each page, in the house format (sira_src.py's):
    === p. <shamela page> (<printed page, «vol/page» where the book has volumes>) [<section heading>] ===
    <the page's paragraphs>
    --- hashiya ---
    <the editor's notes, if the page has any — another man's work>
With --marked (a commentary that sets its matn in coloured «(…)» spans, as Shamela's «c2»): after the paragraphs, the page's marked spans
in order under «--- matn (marked) ---», one per line, so a proof can read the matn alone.
"""
import sys, re, html, os

BOOK, D, OUT, HEAD = sys.argv[1:5]
MARKED = "--marked" in sys.argv[5:]


def clean(x):
    x = re.sub(r'<a href="#p\d+" class="btn_tag[^>]*>.*?</a>', '', x, flags=re.S)
    x = re.sub(r'<br\s*/?>', '\n', x); x = re.sub(r'<[^>]+>', '', x); x = html.unescape(x).replace('\xa0', ' ')
    return '\n'.join(re.sub(r'[ \t]+', ' ', l).strip() for l in x.split('\n')).strip()


pages = sorted(int(m.group(1)) for f in os.listdir(D) for m in [re.match(r'p(\d+)\.html$', f)] if m)
LAST = pages[-1] if pages else 0
FIRST = pages[0] if pages else 1          # a cache may hold a contiguous part of the book (its first page is the file's first)
out = ['# ' + HEAD, '# Shamela book %s, https://shamela.ws/book/%s/%d to /%d as Shamela gives them; the page text first, then «--- hashiya ---» '
       '(the editor\'s notes).' % (BOOK, BOOK, FIRST, LAST) + (' «--- matn (marked) ---» lists the commentary\'s marked matn spans of the page.' if MARKED else ''),
       '# Header: === p. <shamela page> (<printed page>) [<section>] ===. Built by tools/authoring/shamela_src_v373.py (v373-SRC).', '']
miss = []
for p in range(FIRST, LAST + 1):
    f = os.path.join(D, 'p%d.html' % p)
    if not os.path.exists(f): miss.append(p); continue
    s = open(f, encoding='utf-8').read()
    m = re.search(r'<div class="nass[^"]*"[^>]*>(.*?)</div>', s, re.S)
    if not m: miss.append(p); continue
    t = re.search(r'<title>(.*?)</title>', s, re.S); title = html.unescape(t.group(1)) if t else ''
    jj = re.search(r'ج\s*(\d+)', title.split(' - ')[0]); pp = re.search(r'ص\s*(\d+)', title.split(' - ')[0])
    printed = ((jj.group(1) + '/') if jj else '') + (pp.group(1) if pp else '?')
    parts_t = [x.strip() for x in title.split(' - ')]
    sec = parts_t[-2] if len(parts_t) >= 3 and 'المكتبة الشاملة' in parts_t[-1] else ''
    body = m.group(1); parts = body.split('<hr>', 1)
    paras = re.findall(r'<p(?: [^>]*)?>(.*?)</p>', parts[0], re.S)
    matn = [clean(x) for x in paras]
    ham = [clean(x) for x in re.findall(r'<p class="hamesh">(.*?)</p>', parts[1], re.S)] if len(parts) > 1 else []
    out.append('=== p. %d (%s)%s ===' % (p, printed, (' [' + sec + ']') if sec else ''))
    out += [x for x in matn if x]
    if any(ham): out.append('--- hashiya ---'); out += [x for x in ham if x]
    if MARKED:
        mk = [clean(x) for x in re.findall(r'<span class="c2">(.*?)</span>', parts[0], re.S)]
        if any(mk): out.append('--- matn (marked) ---'); out += [x for x in mk if x]
    out.append('')
open(OUT, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(os.path.basename(OUT), 'pages', LAST, 'missing', miss[:10], len(miss), 'bytes', os.path.getsize(OUT))
