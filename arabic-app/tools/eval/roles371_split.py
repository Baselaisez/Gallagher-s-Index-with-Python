#!/usr/bin/env python3
"""tools/eval/roles371_split.py <index.html of Shamela book 9779> — v371-R: the draw of the FRESH locked role set (locked / open), by bayt.

The text: al-Būṣīrī's «الْبُرْدَة» (d. 696 H; in no story of the shelf, no Qurʾān verse, no ḥadīth — so in no sūra of roles_split.json and in no
Tashkeela book of corpus_split.json). The role gold: a word-by-word iʿrāb of every bayt in a BOOK — «البردة شرحا وإعرابا وبلاغة لطلاب المعاهد
والجامعات», Muḥammad Yaḥyā Ḥulw, Dār al-Bayrūtī, Damascus, 3rd ed. 1426 / 2005 (Shamela book 9779) — loci only: the book's own wording is
not put in the repository (as with Shamela 86).

Built ONCE from the book's table of contents alone (bayt number → its first Shamela page), before any page of the book was fetched or parsed
and before any engine or model was run on a single bayt:
  · the bayts whose words were DISPLAYED while the sources were being surveyed (the first lines of the table of contents) are «seen» and go
    to the OPEN tier by rule — they are named in SEEN below, fixed before the draw;
  · the other bayts are shuffled with random.Random(371) and dealt in that order: LOCKED until the locked tier holds 75 % of them, the rest OPEN.
OPEN bayts are a development set (the parser was written and hand-checked on them; they may be read). LOCKED bayts are never read by anyone:
tools/eval/roles371_build.py writes them without printing a word, and only sums are printed from them.
Writes content/eval/roles371_split.json (bayt numbers and pages — loci only, no text of the poem or of the book). Run with `python3 -I`."""
import sys, re, html, json, random, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
SEED, SHARE, BOOK = 371, 0.75, 9779
SEEN = list(range(1, 12))          # bayts 1–11: their words were printed from the table of contents during the survey of sources (2026-12-11)
s = open(sys.argv[1], encoding='utf-8').read()
toc = re.findall(r'<a href="https://shamela.ws/book/%d/(\d+)[^"]*"[^>]*>(.*?)</a>' % BOOK, s, re.S)
AD = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')
rows = {}; loose = []; UNNUM = []
for p, t in toc:
    t = html.unescape(re.sub(r'<[^>]+>', '', t)).strip(); m = re.match(r'([٠-٩]+)\s*-\s*\S', t)
    if m: rows.setdefault(int(m.group(1).translate(AD)), int(p))
    else: loose.append(int(p))
# one entry of the table of contents lost its number (bayt 141): an un-numbered entry whose page lies between bayt n−1 and bayt n+1 is bayt n
for n in range(2, max(rows)):
    if n not in rows and n - 1 in rows and n + 1 in rows:
        c = [p for p in loose if rows[n - 1] <= p <= rows[n + 1]]; assert len(c) == 1, (n, c); rows[n] = c[0]; UNNUM.append(n)
nums = sorted(rows); assert nums == list(range(1, len(nums) + 1)) and len(nums) >= 150, (len(nums), nums[:5])
pool = [n for n in nums if n not in SEEN]; rng = random.Random(SEED); rng.shuffle(pool)
k = round(SHARE * len(pool)); locked = sorted(pool[:k]); opn = sorted(pool[k:] + SEEN)
doc = {'_': 'v371-R — the fresh locked role set\'s draw by bayt (seed 371; the bayts displayed during the survey are OPEN by rule, 75 % of the others LOCKED). '
            'Text: al-Būṣīrī\'s Burda. Source of the role gold: «البردة شرحا وإعرابا وبلاغة لطلاب المعاهد والجامعات», Muḥammad Yaḥyā Ḥulw, Dār al-Bayrūtī, Damascus 1426/2005 '
            '(Shamela book 9779) — loci only, the book\'s text is not in the repository. LOCKED bayts are never read; nothing is fitted to them.',
       'seed': SEED, 'book': {'shamela': BOOK, 'bayts': len(nums)}, 'seen': SEEN, 'unnumbered': UNNUM,
       'split': {'locked': locked, 'open': opn},
       'bayts': {str(n): {'page': rows[n], 'split': 'locked' if n in set(locked) else 'open'} for n in nums}}
(ROOT / 'content/eval/roles371_split.json').write_text(json.dumps(doc, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print({'bayts': len(nums), 'locked': len(locked), 'open': len(opn), 'seen': len(SEEN)})
