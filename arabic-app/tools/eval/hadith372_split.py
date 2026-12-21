#!/usr/bin/env python3
"""tools/eval/hadith372_split.py <index of Shamela 14299> <index of Shamela 98123> [last page of 14299] — v372-DATA: the draw of the ḥadīth
iʿrāb corpus (train / dev / LOCKED), made from the books' tables of contents alone, BEFORE any page of the three books was parsed, and
committed before their content was read.

The three books (classical authors; the ḥadīth text and the authors' statements are public domain — the editors' notes are never taken):
  · al-Suyūṭī (d. 911 H), «عقود الزبرجد على مسند الإمام أحمد», ed. Salmān al-Quḍāh, Dār al-Jīl, Beirut 1414 / 1994, 3 vols = Shamela 14299
  · al-ʿUkbarī (d. 616 H), «إعراب ما يشكل من ألفاظ الحديث النبوي», ed. ʿAbd al-Ḥamīd Hindāwī, Muʾassasat al-Mukhtār, Cairo 1420 / 1999 = Shamela 7001
  · Ibn Mālik (d. 672 H), «شواهد التوضيح والتصحيح لمشكلات الجامع الصحيح», ed. Ṭāhā Muḥsin, Maktabat Ibn Taymiyya 1405 = Shamela 98123

THE UNIT is the ḥadīth; the draw is made on the GROUP the books' own lists give, so that one ḥadīth cannot fall on two sides:
  · ʿUqūd al-Zabarjad and al-ʿUkbarī's book are both arranged by MUSNAD (the Companion who narrates), and al-Suyūṭī copies al-ʿUkbarī's
    remarks into his own book. A draw ḥadīth by ḥadīth in each book would put the same ḥadīth — and its variant wordings through the same
    Companion — on two sides. So the draw is by Companion: every ḥadīth of a musnad goes with its musnad, in both books.
    The musnads of Shamela 14299's table of contents are put in three tiers by their length in pages (long > 20, middle 4–20, short < 4);
    each tier is shuffled with random.Random(372) and dealt in that order — LOCKED until the tier's locked share reaches 15 % of the tier's
    pages, then DEV until 15 %, the rest TRAIN (the method of tools/eval/roles_split.py). A ḥadīth of 14299 takes the tier of the musnad
    whose page range holds its first page.
  · A ḥadīth of 7001 takes the tier of the musnad of the same Companion (`key` below: the name's letters, hamza seats folded, without
    «مسند», the prayer and the nisba words; equal keys, or one key's words the beginning of the other's, two words at least). A Companion
    the draw does not list is dealt by the fixed rule `hash_tier("musnad|" + key)`.
  · Ibn Mālik's book is arranged by grammatical question (71 mabāḥith, each with its ḥadīths from al-Bukhārī): the 71 are shuffled with the
    same generator after the musnads and dealt 15 % LOCKED / 15 % DEV / 70 % TRAIN by count.
  · (added before any page of it was fetched) Ibn Farḥūn (d. 769 H), «العدة في إعراب العمدة», Dār al-Imām al-Bukhārī, Doha = Shamela 150600 —
    the word-by-word iʿrāb of the ḥadīths of ʿUmdat al-Aḥkām. Its table of contents names only the sixteen kutub, so there is no list to
    shuffle: the k-th ḥadīth heading of the book («الحديث الأول», «الحديث الثاني» …, counted through the whole book) is dealt by the fixed
    rule `hash_tier("udda|" + str(k))` — 15 % locked / 15 % dev / 70 % train by sha1, decided here, before its content is read.
What a draw by group cannot prevent — one ḥadīth quoted under two Companions, or in Ibn Mālik's book and in a musnad — is settled after
parsing by the WALL of tools/eval/hadith372_build.py (five consecutive words; the held-out item moves out), never by re-drawing.
LOCKED ḥadīths are never read by anyone: the builder writes them once and prints only counts.
Writes content/eval/hadith372_split.json (names of musnads, numbers, page ranges — the tables of contents; no text of a ḥadīth). Run with `python3 -I`."""
import sys, re, html, json, random, hashlib, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
SEED = 372
AD = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')
MARKS = re.compile('[ً-ْٰـ]')
DROP = {'رضي', 'الله', 'عنه', 'عنها', 'عنهما', 'عنهم', 'صلي', 'عليه', 'وسلم', 'مسند', 'ومن', 'حديث'}
def key(name):
    """the Companion's name as a key: letters only, hamza seats folded, without «مسند», the prayers and anything in brackets"""
    t = MARKS.sub('', re.sub(r'\(.*?\)', ' ', name)); t = re.sub('[أإآٱ]', 'ا', t).replace('ى', 'ي').replace('ة', 'ه')
    w = [x for x in re.sub('[^ء-ي ]', ' ', t).split() if x not in DROP]
    return ' '.join(w)
def hash_tier(s):
    """the fixed rule for a group the draw does not list: 15 % locked / 15 % dev / 70 % train by sha1"""
    v = int(hashlib.sha1(('v372-H|' + s).encode('utf-8')).hexdigest()[:8], 16) / 0xffffffff
    return 'locked' if v < 0.15 else 'dev' if v < 0.30 else 'train'
def tier_of_key(k, musnads):
    """the tier of a Companion's key against the drawn musnads (equal, or a two-word beginning), else the hash rule; → (tier, how)"""
    kw = k.split()
    for m in musnads:
        if m['key'] == k: return m['split'], 'same name'
    best = None
    for m in musnads:
        mw = m['key'].split(); n = min(len(mw), len(kw))
        if n >= 2 and mw[:n] == kw[:n] and (best is None or n > best[0]): best = (n, m)
    if best: return best[1]['split'], 'the name begins as «%s»' % best[1]['key']
    return hash_tier('musnad|' + k), 'not in the draw: the hash rule'
def toc(path, book):
    s = open(path, encoding='utf-8').read()
    return [(int(p), html.unescape(re.sub(r'<[^>]+>', '', t)).strip()) for p, t in re.findall(r'<a href="https://shamela.ws/book/%d/(\d+)[^"]*"[^>]*>(.*?)</a>' % book, s, re.S)]
if __name__ == '__main__':
    T1 = toc(sys.argv[1], 14299); T2 = toc(sys.argv[2], 98123); LAST = int(sys.argv[3]) if len(sys.argv) > 3 else 1222
    rows = []
    for p, t in T1:
        if not (t.startswith('مسند ') or t.startswith('أحاديث مرسلة')) or t.endswith('.'): continue      # «مسند إلى صاحبه مبالغة.» is a sentence of the text, not a musnad
        rows.append({'name': t, 'key': key(t), 'from': p})
    rows.sort(key=lambda r: r['from'])                             # a page belongs to the musnad that begins last before it
    for i, r in enumerate(rows): r['to'] = max(r['from'], (rows[i + 1]['from'] - 1) if i + 1 < len(rows) else LAST); r['pages'] = r['to'] - r['from'] + 1
    rng = random.Random(SEED); pages = {'train': 0, 'dev': 0, 'locked': 0}
    for name, T in (('long', [r for r in rows if r['pages'] > 20]), ('middle', [r for r in rows if 4 <= r['pages'] <= 20]), ('short', [r for r in rows if r['pages'] < 4])):
        T = T[:]; rng.shuffle(T); tot = sum(r['pages'] for r in T); acc = {'locked': 0, 'dev': 0}
        for r in T:
            k = 'locked' if acc['locked'] < 0.15 * tot else 'dev' if acc['dev'] < 0.15 * tot else 'train'
            if k != 'train': acc[k] += r['pages']
            r['split'] = k; r['tier'] = name; pages[k] += r['pages']
    mab = []
    for p, t in T2:
        m = re.match(r'^([٠-٩]+)\s*-\s*', t)
        if m: mab.append({'n': int(m.group(1).translate(AD)), 'from': p})
    mab.sort(key=lambda r: r['n']); assert [m['n'] for m in mab] == list(range(1, len(mab) + 1)) and len(mab) == 71, len(mab)
    src_from = [p for p, t in T2 if t.strip() == 'المصادر'][0]
    for i, m in enumerate(mab): m['to'] = (mab[i + 1]['from'] - 1) if i + 1 < len(mab) else src_from - 1
    order = mab[:]; rng.shuffle(order); nl = round(0.15 * len(order))
    for i, m in enumerate(order): m['split'] = 'locked' if i < nl else 'dev' if i < 2 * nl else 'train'
    cnt = lambda L, k: sum(1 for x in L if x['split'] == k)
    doc = {'_': 'v372-DATA — the ḥadīth iʿrāb corpus\' draw (seed 372), made from the tables of contents of Shamela 14299 (ʿUqūd al-Zabarjad, al-Suyūṭī) and 98123 '
                '(Shawāhid al-Tawḍīḥ, Ibn Mālik) before any page was parsed. By Companion (musnad) for 14299 and for al-ʿUkbarī\'s book (Shamela 7001), tiers by '
                'length, 15 % locked / 15 % dev / 70 % train of each tier\'s pages; by mabḥath for 98123. A Companion not listed: hash_tier("musnad|" + key). '
                'LOCKED ḥadīths are never read; nothing is fitted to them. See tools/eval/hadith372_split.py.',
           'seed': SEED, 'books': {'uqud': {'shamela': 14299, 'last_page': LAST}, 'ukbari': {'shamela': 7001}, 'shawahid': {'shamela': 98123},
                     'udda': {'shamela': 150600, 'rule': 'the k-th ḥadīth heading of the book: hash_tier("udda|" + str(k))'}},
           'pages': pages, 'counts': {'musnads': {k: cnt(rows, k) for k in ('train', 'dev', 'locked')}, 'mabahith': {k: cnt(mab, k) for k in ('train', 'dev', 'locked')}},
           'musnads': rows, 'mabahith': mab}
    (ROOT / 'content/eval/hadith372_split.json').write_text(json.dumps(doc, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(doc['pages'], doc['counts'])
