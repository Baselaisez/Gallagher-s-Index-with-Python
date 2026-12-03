#!/usr/bin/env python3
"""tools/eval/roles_split.py <toc.html of Shamela book 86> — v369-T: the split BY SŪRA of the role-labelled corpus (train / dev / locked).

Built ONCE from the book's own table of contents (sūra → first Shamela page) by a seeded draw, before any page of the book was parsed and
before any engine was run on it: the sūras are put in three tiers by their length in the book's pages (long > 40, middle 8–40, short < 8),
each tier is shuffled with random.Random(369) and dealt in that order — locked until the tier's locked share reaches 15 % of the tier's
pages, then dev until 15 %, the rest train. Whole sūras only. The LOCKED sūras are never read by anyone: only aggregate numbers are printed
from them. Writes content/eval/roles_split.json (sūra numbers and page ranges — loci only, no text of the book). Run with `python3 -I`."""
import sys, re, html, json, random, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
toc = re.findall(r'<a href="https://shamela.ws/book/86/(\d+)[^"]*"[^>]*>(.*?)</a>', s, re.S)
AD = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')
rows = []
for p, t in toc:
    t = html.unescape(re.sub(r'<[^>]+>', '', t)).strip(); m = re.match(r'\[([٠-٩]+)\]\s*(سورة .+)$', t)
    if m: rows.append([int(m.group(1).translate(AD)), m.group(2).strip(), int(p)])
rows.sort(); assert [r[0] for r in rows] == list(range(1, 115)), [r[0] for r in rows][:5]
LAST = int(sys.argv[2]) if len(sys.argv) > 2 else 2716
for i, r in enumerate(rows): r.append((rows[i + 1][2] - 1) if i + 1 < len(rows) else LAST); r.append(max(1, r[3] - r[2] + 1))
tiers = {'long': [r for r in rows if r[4] > 40], 'middle': [r for r in rows if 8 <= r[4] <= 40], 'short': [r for r in rows if r[4] < 8]}
rng = random.Random(369); out = {'train': [], 'dev': [], 'locked': []}
for name in ('long', 'middle', 'short'):
    T = tiers[name][:]; rng.shuffle(T); tot = sum(r[4] for r in T); acc = {'locked': 0, 'dev': 0}
    for r in T:
        k = 'locked' if acc['locked'] < 0.15 * tot else 'dev' if acc['dev'] < 0.15 * tot else 'train'
        if k != 'train': acc[k] += r[4]
        out[k].append(r)
doc = {'_': 'v369-T — the role corpus\' split by sūra (seed 369, tiers by length, 15 % locked / 15 % dev / 70 % train of each tier\'s pages). '
            'Source of the role gold: «إعراب القرآن الكريم», Dār al-Ṣaḥāba li-l-Turāth, Ṭanṭā 2006 (Shamela book 86) — loci only, the book\'s text is not in the repository. '
            'LOCKED sūras are never read; nothing is fitted to them. The same split binds the vowelling half (case endings, Qurʾān verses).',
       'seed': 369, 'book': {'shamela': 86, 'pages': LAST},
       'split': {k: sorted(r[0] for r in v) for k, v in out.items()},
       'pages': {k: sum(r[4] for r in v) for k, v in out.items()},
       'suras': {str(r[0]): {'name': r[1], 'from': r[2], 'to': r[3], 'split': k} for k, v in out.items() for r in v}}
(ROOT / 'content/eval/roles_split.json').write_text(json.dumps(doc, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print({k: (len(v), doc['pages'][k]) for k, v in out.items()}); print({k: doc['split'][k] for k in out})
