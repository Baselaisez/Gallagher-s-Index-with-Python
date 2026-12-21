#!/usr/bin/env python3
"""tools/eval/iarab372_hadith.py <book> <dir of cached pages pN.html> <index.html of the book> [--units OUT.jsonl] [--out LABELS.jsonl] [--only train,dev] [--trace]
v372-DATA: a CLASSICAL book of ḥadīth iʿrāb → UNITS (one ḥadīth with what the author says of it) and, by RULE, word-level labels.

  book = ukbari     al-ʿUkbarī (d. 616 H), «إعراب ما يشكل من ألفاظ الحديث النبوي», ed. ʿAbd al-Ḥamīd Hindāwī, Cairo 1420 / 1999 (Shamela 7001)
         uqud       al-Suyūṭī (d. 911 H), «عقود الزبرجد على مسند الإمام أحمد», ed. Salmān al-Quḍāh, Dār al-Jīl 1414 / 1994 (Shamela 14299)
         udda       Ibn Farḥūn (d. 769 H), «العدة في إعراب العمدة», Dār al-Imām al-Bukhārī, Doha (Shamela 150600) — every ḥadīth of ʿUmdat al-Aḥkām
         shawahid   Ibn Mālik (d. 672 H), «شواهد التوضيح والتصحيح لمشكلات الجامع الصحيح», ed. Ṭāhā Muḥsin, Ibn Taymiyya 1405 (Shamela 98123)

A UNIT is one ḥadīth as the book numbers / introduces it: its tier comes from content/eval/hadith372_split.json (drawn from the tables of
contents before any page was parsed — tools/eval/hadith372_split.py); `--only` keeps the LOCKED units out of everything this script prints
or writes unless the builder asks for them (tools/eval/hadith372_build.py writes the locked file and prints counts only).
The author's text only: footnotes are cut by the page reader, the editor's inserted headings (they are the entries of the Shamela table
of contents) and his square brackets are dropped.
The base text of a label is the ḥadīth AS THE BOOK QUOTES IT (the quoted fragment the statement speaks of).
A rule label = a word of a quoted fragment + the author's statement that begins right after the word is named («وموسى خبره», «"المرأة"
مفعول مس», «ومتواريا حال من …»). A statement with a hedge, a second analysis or another narration's wording is `alt` (no training label).
Downloaded pages are data: run with `python3 -I`."""
import sys, re, json, os, pathlib, collections, html
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import iarab372_common as C
import hadith372_split as SP
H, letters = C.H, C.letters
C.EXACT[0] = True
ROOT = C.ROOT
BOOKS = {'ukbari': 7001, 'uqud': 14299, 'shawahid': 98123, 'udda': 150600}
SALAT = re.compile(r'صل[يى] الله عليه (?:و ?اله )?وسلم|عليه (?:الصلاه و)?السلام|رضي الله عنه(?:ما|م|ا)?|رحمه الله|عز وجل|تعالي|سبحانه')

def toc_titles(index, book):
    s = open(index, encoding='utf-8').read()
    return [(int(p), html.unescape(re.sub(r'<[^>]+>', '', t)).strip()) for p, t in re.findall(r'<a href="https://shamela.ws/book/%d/(\d+)[^"]*"[^>]*>(.*?)</a>' % book, s, re.S)]

def pages_of(D):
    return sorted(int(m.group(1)) for f in os.listdir(D) for m in [re.match(r'p(\d+)\.html$', f)] if m)

def para_text(para, drop=('e', 'c4')):
    return ''.join(x for k, x in para if k not in drop)

# ── units ───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
def units_ukbari(D, index, split):
    """al-ʿUkbarī: «(N)» numbers each ḥadīth; «[N] name» opens a Companion's musnad; the editor's headings are the table of contents' entries"""
    heads = {letters(t)[:40] for p, t in toc_titles(index, 7001) if letters(t)}
    units = []; cur = None; musnad = None; st = collections.Counter()
    for p in pages_of(D):
        ppage, paras = C.load_page(os.path.join(D, 'p%d.html' % p))
        for para in paras:
            flat = ''.join(x for k, x in para); fl = letters(flat)
            m = re.match(r'^\s*\[?\s*\[\s*[٠-٩]+\s*\]\s*(.+)$', flat.strip())
            if m and len(flat) < 90:                                   # «[١١] جابر بن عبد الله الأنصاري»: a musnad opens
                musnad = SP.key(m.group(1)); st['musnad headings'] += 1; continue
            if re.match(r'^\s*\[?\s*م?سند\s', C.bare(flat)) and len(flat) < 90:
                musnad = SP.key(re.sub(r'[()\[\]]', ' ', C.bare(flat))); st['musnad headings'] += 1; continue
            if fl[:40] in heads and len(fl) < 160: st['editor headings dropped'] += 1; continue
            # a numbered ḥadīth begins inside the paragraph: «(١٣١) وفي حديث …»
            pos = 0; segs = []; i = 0
            while i < len(para):
                k, x = para[i]
                if k == 'n':
                    segs.append((int(re.sub(r'\D', '', x.translate(C.AD))), i))
                i += 1
            if not segs:
                if cur is not None: cur['paras'].append(para)
                continue
            if segs[0][1] > 0 and cur is not None: cur['paras'].append(para[:segs[0][1]])
            for j, (n, i0) in enumerate(segs):
                i1 = segs[j + 1][1] if j + 1 < len(segs) else len(para)
                cur = {'book': 'ukbari', 'n': n, 'musnad': musnad, 'page': p, 'ppage': ppage, 'paras': [para[i0 + 1:i1]]}; units.append(cur)
    mus = split['musnads']
    for u in units:
        u['id'] = 'ukbari:%d' % u['n']
        if u['musnad']: u['split'], u['how'] = SP.tier_of_key(u['musnad'], mus)
        else: u['split'], u['how'] = SP.hash_tier('ukbari|%d' % u['n']), 'no musnad heading: the hash rule'
    return units, st

def units_uqud(D, index, split):
    """ʿUqūd al-Zabarjad: «N - حديث "…"» opens each ḥadīth; its tier is the tier of the musnad whose page range holds its first page"""
    units = []; cur = None; st = collections.Counter(); mus = split['musnads']
    def tier(p):
        best = None
        for m in mus:
            if m['from'] <= p and (best is None or m['from'] >= best['from']): best = m
        return (best['split'], best['key']) if best else (None, None)
    for p in pages_of(D):
        ppage, paras = C.load_page(os.path.join(D, 'p%d.html' % p))
        for para in paras:
            flat = ''.join(x for k, x in para if k not in ('e', 'c4', 'n')); 
            m = re.match(r'^\s*([٠-٩]+)\s*-\s*:?\s*(?:حديث|قوله|وحديث)?', flat)
            if m and re.match(r'^\s*[٠-٩]+\s*-', flat) and len(flat) > 12:
                t, key = tier(p)
                if t is None: cur = None; st['before the first musnad'] += 1; continue
                cur = {'book': 'uqud', 'n': int(m.group(1).translate(C.AD)), 'musnad': key, 'page': p, 'ppage': ppage, 'paras': [para], 'split': t, 'how': 'the musnad\'s page range'}; units.append(cur); continue
            if re.match(r'^\s*\[?\s*مسند\s', C.bare(flat)) and len(flat) < 90: st['musnad headings'] += 1; cur = None; continue
            if cur is not None: cur['paras'].append(para)
    seen = collections.Counter()
    for u in units:
        seen[u['n']] += 1; u['id'] = 'uqud:%d' % u['n'] + ('' if seen[u['n']] == 1 else '#%d' % seen[u['n']])
    return units, st

def units_shawahid(D, index, split):
    """Shawāhid al-Tawḍīḥ: a mabḥath opens with its ḥadīths («ومنها قول …») and goes on with «قلت: …». The k-th opening is mabḥath k."""
    units = []; cur = None; st = collections.Counter(); intro = False
    for p in pages_of(D):
        ppage, paras = C.load_page(os.path.join(D, 'p%d.html' % p))
        for para in paras:
            flat = C.H(''.join(x for k, x in para if k not in ('e', 'c4', 'n'))).strip()
            opens = bool(re.match(r'^(?:و|ف)?منها\s', flat))
            if opens and not intro:
                cur = {'book': 'shawahid', 'n': len(units) + 1, 'musnad': None, 'page': p, 'ppage': ppage, 'paras': []}; units.append(cur); intro = True
            elif not opens and re.match(r'^قلت\s*:', flat): intro = False
            if cur is not None: cur['paras'].append(para)
    mab = {m['n']: m for m in split['mabahith']}
    st['openings'] = len(units)
    if len(units) != len(mab):                                     # the openings do not count to 71: fall back on the page ranges of the table of contents
        st['tier by page range (openings != 71)'] = 1
        for u in units:
            c = [m for m in mab.values() if m['from'] <= u['page'] <= m['to']] or [min(mab.values(), key=lambda m: abs(m['from'] - u['page']))]
            u['n'] = c[-1]['n']
    seen = collections.Counter()
    for u in units:
        seen[u['n']] += 1; u['id'] = 'shawahid:%d' % u['n'] + ('' if seen[u['n']] == 1 else '#%d' % seen[u['n']]); u['split'] = mab[u['n']]['split']; u['how'] = 'the mabḥath\'s draw'
    return units, st

def units_udda(D, index, split):
    """al-ʿUdda: a paragraph «الحديث الأول / الثاني …» opens each ḥadīth of the ʿUmda; the k-th heading of the book is dealt by hash_tier("udda|k")"""
    units = []; cur = None; st = collections.Counter()
    for p in pages_of(D):
        ppage, paras = C.load_page(os.path.join(D, 'p%d.html' % p))
        for para in paras:
            flat = C.bare(''.join(x for k, x in para if k not in ('e', 'c4', 'n'))).strip(' :.[]')
            if re.match(r'^الحديث ال[ء-ي]+(?: (?:عشر|والعشرون|والثلاثون|والاربعون|والأربعون|والخمسون|والستون|والسبعون|والثمانون|والتسعون|بعد المائة|والمائة))*$', flat) and len(flat) < 45:
                k = len({u['n'] for u in units}) + 1; cur = {'book': 'udda', 'n': k, 'musnad': None, 'page': p, 'ppage': ppage, 'paras': [], 'id': 'udda:%d' % k, 'split': SP.hash_tier('udda|%d' % k), 'how': 'the hash rule'}; units.append(cur); continue
            if cur is not None:
                if para and para[0][0] == 'c4' and re.match(r'^\s*\[\s*[٠-٩]+\s*\]\s*$', para[0][1]):      # «[٢]: عن أبي هريرة …»: the ḥadīth itself
                    if 'matn' in cur:      # a second ḥadīth before the next heading the reader recognises (the edition leaves some headings bare): its own unit, in the SAME tier — the draw is not touched
                        j = cur.get('sub', 1) + 1; cur = {'book': 'udda', 'n': cur['n'], 'sub': j, 'musnad': None, 'page': p, 'ppage': ppage, 'paras': [], 'id': 'udda:%d.%d' % (cur['n'], j), 'split': cur['split'], 'how': cur['how']}; units.append(cur)
                    cur['matn'] = re.sub(r'^\s*(?:قوله\s*:?)?\s*', '', re.sub(r'\s+', ' ', ''.join(x for k, x in para[1:] if k not in ('e', 'c4', 'n')).replace('"', ' ')).strip(' :.')); cur['umda'] = int(re.sub(r'\D', '', para[0][1].translate(C.AD)))
                    continue
                cur['paras'].append(para)
    return units, st

PROPHET = re.compile(r'(?:رسول الله|النبي|صلي الله عليه وسلم|عليه السلام|عليه الصلاه والسلام)[^«»]{0,45}$')
EXAMPLE = re.compile(r'(?:نحو|مثل|كقولك|كقولهم|كقول الشاعر|تقول|يقال|تقديره|التقدير|اي|والاصل|اصله|الاصل|معناه|والمعني|المعني|كما تقول|قولك|قولهم|ومثله|ونظيره)\s*[:،]?\s*$')
INTRO = re.compile(r'(?:قوله|قولها|قولهم|قول [ء-ي]+|حديث[ء-ي]*|روايه[ء-ي]*|لفظ[ء-ي]*|الحديث|يقول|قال|فقال|قالت|قلت)\s*(?:في [ء-ي ]{0,30})?[:،]?\s*$')
SAID = re.compile(r'(?:قال|وقال|قلت|انتهي|ذكر|وذكر|قاله|اجاب|واجاب|زاد|وزاد)\s+(?:[ء-ي]+\s+){0,6}[:،]?\s*$')
def unit_view(u):
    """a unit as text — the author's text only. The ḥadīth wording he comments on is put in «…» (the unit's opening line; a quotation
    brought in by «قوله», «حديث», «رواية»); a verse he cites in ﴿…﴾; a word he names — «كلمة» or (كلمة) — in «…»; a long quotation of a
    scholar's words is plain text (the statements are inside it)."""
    out = []
    for pi, para in enumerate(u['paras']):
        s = ''
        for k, x in para:
            if k in ('e', 'c4', 'n'): continue
            if k in ('c1', 'c2', 'c3'):
                q = re.sub(r'\[[^\]]*\]', ' ', x).strip(' "«»(){}'); q = re.sub(r'\s+', ' ', q); nw = len(q.split()); before = C.H(s)[-60:]
                if not q: s += ' '
                elif k == 'c3' or re.match(r'^\{.*\}$', x.strip()): s += ' ﴿' + q + '﴾ '      # a verse the author cites: not ḥadīth text
                elif nw >= 3 and EXAMPLE.search(before): s += ' ' + q + ' '      # «نحو: …», «تقديره: …», «كقولك: …»: an example or a restored wording, not the ḥadīth
                elif nw <= 2 or (nw <= 40 and INTRO.search(before) and not SAID.search(before)) or (pi == 0 and nw >= 3 and '«' not in s) or (nw <= 150 and PROPHET.search(C.H(s)[-90:])): s += ' «' + q + '» '
                elif nw <= 6 and not SAID.search(before): s += ' «' + q + '» '
                else: s += ' ' + re.sub(r'\(([^()]{1,30})\)', r' «\1» ', q) + ' '      # a scholar's words: plain text, the words he names in «…»
            else: s += re.sub(r'\(([^()٠-٩]{1,30})\)', r' «\1» ', x)
        s = re.sub(r'\s+', ' ', s.replace('"', ' ')).strip()
        if pi == 0 and u['book'] in ('uqud', 'udda'):               # «٥٤ - حديث …»: the opening line IS the ḥadīth, quoted or not
            m = re.match(r'^\s*[٠-٩]+\s*-\s*:?\s*(?:و?حديث)?\s*:?\s*(.*)$', s); body = (m.group(1) if m else s).strip(' .:')
            if body and '«' not in body: s = (s[:m.start(1)] if m else '') + '«' + body + '»'
        if pi == 0 and u['book'] == 'ukbari' and '«' not in s:      # «وفي حديثه قوله: …» with no quotation marks in the edition
            m = re.match(r'^(.*?(?:قال|قوله|حديثه|يقول)\s*:)\s*(.{12,})$', s)
            if m: s = m.group(1) + ' «' + m.group(2).strip(' .') + '»'
        if s: out.append(s)
    return '\n'.join(out)

# ── fragments and rule labels ───────────────────────────────────────────────────────────────────────────────────────────────────
HONOR = re.compile(r'-?\s*(?:صل[َّ]*[ىي][ٰ]* الل[َّٰ]*هُ? عل[َ]*ي[ْ]*ه[ِ]* و[َ]*سل[َّ]*م[َ]*|رض[ِ]*ي[َ]* الل[َّٰ]*هُ? عن[ْ]*ه(?:[ُ]*م[َ]*ا|[ُ]*م|[َ]*ا)?[ُ]*|عليه السلام|عز وجل)\s*-?')
def clean_frag(q):
    """a quoted fragment → its words (the prayers after a name are not typed text) and, per word, whether a stop follows it"""
    q = HONOR.sub(' ', q); ws = []; bounds = []
    for tok in re.sub(r'[^ء-يً-ْٰ .،؛:؟!]', ' ', q).split():
        w = re.sub(r'[.،؛:؟!]', '', tok)
        if letters(w): ws.append(w); bounds.append(bool(re.search(r'[.،؛:؟!]$', tok)))
        elif ws and re.search(r'[.،؛:؟!]', tok): bounds[-1] = True
    return ws, bounds
def fragments(text):
    """the ḥadīth as the book quotes it: quotes of three words or more that are not a verse, not a line of verse («…» with a hemistich
    break); a quote that stands inside an earlier one is that one. → [(start offset, [words])]"""
    out = []
    for m in re.finditer(r'«([^«»]*)»', text):
        q = m.group(1)
        if '...' in q or '…' in q or '*' in q: continue
        ws, bd = clean_frag(q)
        if len(ws) < 3: continue
        L = [letters(w) for w in ws]; dup = False
        for _, w0, _b in out:
            L0 = [letters(w) for w in w0]
            if any(L0[i:i + len(L)] == L for i in range(len(L0) - len(L) + 1)): dup = True; break
        if not dup: out.append((m.start(), ws, bd))
    return out
def rule_labels(u, text=None):
    """→ [label] for one unit, by rule: the fragment before the statement that holds the named word once"""
    text = text if text is not None else unit_view(u); F = fragments(text); out = []
    if u.get('matn'):                                               # al-ʿUdda: the ḥadīth is printed whole before the commentary — the only base text
        ws, bd = clean_frag(u['matn']); F = [(-10 ** 6, ws, bd)] if len(ws) >= 3 else []
    if not F: return out, F
    if u.get('matn'):
        ws = F[0][1]; L = [letters(w) for w in ws]; span = (0, len(L))
        for para in text.split('\n'):
            pos = 0; segs = []
            for m in re.finditer(r'«([^«»]*)»', para):
                q = [letters(w) for w in clean_frag(m.group(1))[0]]
                if len(q) >= 2:
                    at = next((i for i in range(len(L) - len(q) + 1) if L[i:i + len(q)] == q), -1)
                    if at >= 0: segs.append((span, para[pos:m.start()])); span = (at, at + len(q)); pos = m.start()
            segs.append((span, para[pos:]))
            for (a0, a1), seg in segs:
                found = [(i + a0, cl, a) for i, cl, a in C.extract_claims(seg, L[a0:a1])]
                if (a0, a1) != (0, len(L)): found += [x for x in C.extract_claims(seg, L) if not any(x[2] == y[2] for y in found)]      # a word outside the quotation: it must stand once in the whole ḥadīth
                for i, cl, a in found:
                    if any(o['i'] == i for o in out): continue
                    if L.count(L[i]) > 1 and (a > 260 or (a0, a1) == (0, len(L))): continue      # a word the ḥadīth holds twice: only right after the quotation that singles it out
                    g, why = C.gate(cl, ws[i], ws[i - 1] if i else None)
                    if g is None: continue
                    o = {'unit': u['id'], 'frag': 0, 'i': i, 'w': ws[i], 'cls': g['cls'], 'phrase': g['phrase'], 'how': 'rule', 'page': u['page'], 'ppage': u['ppage']}
                    for k in ('role', 'case', 'alt'):
                        if g.get(k): o[k] = g[k]
                    out.append(o)
        return out, F
    sents = [(m.start(), m.group(0)) for m in re.finditer(r'[^\n]+', text)]
    for off, para in sents:
        prior = [(fi, f) for fi, f in enumerate(F) if f[0] <= off + len(para)]
        if not prior: continue
        for fi, (fo, ws, _bd) in reversed(prior):
            L = [letters(w) for w in ws]
            # the statement text: the paragraph with the fragment itself blanked (a word is not «named» inside its own quotation)
            t = para
            for i, cl, a in C.extract_claims(t, L):
                if fo <= off + a < fo + len('«' + ' '.join(ws) + '»') + 4: continue
                far = (off + a) - (fo + len(' '.join(ws)))
                if far > 900 or (far > 300 and (L[i] in C.PARTW or L[i] in C.FUNC or len(L[i]) <= 2)): continue      # a statement far below the quotation: it may speak of another wording
                if any(o['frag'] == fi and o['i'] == i for o in out): continue
                g, why = C.gate(cl, ws[i], ws[i - 1] if i else None)
                if g is None: continue
                o = {'unit': u['id'], 'frag': fi, 'i': i, 'w': ws[i], 'cls': g['cls'], 'phrase': g['phrase'], 'how': 'rule', 'page': u['page'], 'ppage': u['ppage']}
                for k in ('role', 'case', 'alt'):
                    if g.get(k): o[k] = g[k]
                out.append(o)
    # a word labelled in two fragments by one statement: keep the nearest fragment before the statement only
    seen = {}; keep = []
    for o in out:
        key = (o['phrase'], C.letters(o['w']))
        if key in seen: continue
        seen[key] = 1; keep.append(o)
    return keep, F

if __name__ == '__main__':
    book, D, index = sys.argv[1], sys.argv[2], sys.argv[3]
    arg = lambda k: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else None
    only = set((arg('--only') or 'train,dev').split(','))
    split = json.loads((ROOT / 'content/eval/hadith372_split.json').read_text(encoding='utf-8'))
    units, st = globals()['units_' + book](D, index, split)
    print(book, 'units', len(units), dict(collections.Counter(u['split'] for u in units)), dict(st))
    print('tier by', dict(collections.Counter(u['how'].split(':')[0][:28] for u in units)))
    if arg('--out'):
        n = collections.Counter(); rows = []
        for u in units:
            if u['split'] not in only: continue
            labs, F = rule_labels(u); n['units'] += 1; n['fragments'] += len(F); n['units with a label'] += bool(labs)
            for o in labs: o['split'] = u['split']; o['frag_text'] = ' '.join(F[o['frag']][1]); rows.append(o); n['labels'] += 1; n['alt' if o.get('alt') else 'clean'] += 1
        open(arg('--out'), 'w', encoding='utf-8').write(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in rows))
        print('rule labels', dict(n)); print('by role (clean)', dict(collections.Counter((r.get('role') or r['cls']) for r in rows if not r.get('alt')).most_common()))
    if arg('--units'):
        with open(arg('--units'), 'w', encoding='utf-8') as f:
            for u in units:
                if u['split'] in only: f.write(json.dumps({'id': u['id'], 'book': u['book'], 'n': u['n'], 'musnad': u.get('musnad'), 'page': u['page'], 'ppage': u['ppage'], 'split': u['split'], 'text': unit_view(u)}, ensure_ascii=False) + '\n')
