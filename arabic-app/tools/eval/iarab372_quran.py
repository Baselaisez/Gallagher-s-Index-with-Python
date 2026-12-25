#!/usr/bin/env python3
"""tools/eval/iarab372_quran.py <book> <dir of cached pages pN.html> <index.html of the book> [--out F.jsonl] [--trace]
v372-DATA: a CLASSICAL iʿrāb book of the Qurʾān → word-level labels on the verses of the role corpus, by RULE.

  book = khalawayh   Ibn Khālawayh (d. 370 H), «إعراب ثلاثين سورة من القرآن الكريم», Dār al-Kutub al-Miṣriyya 1360 / 1941 (Shamela 13237)
         makki       Makkī b. Abī Ṭālib (d. 437 H), «مشكل إعراب القرآن», ed. Ḥātim al-Ḍāmin, al-Risāla, 2nd ed. 1405 (Shamela 5538)
         tibyan      al-ʿUkbarī (d. 616 H), «التبيان في إعراب القرآن», ed. ʿAlī M. al-Bijāwī, ʿĪsā al-Bābī al-Ḥalabī (Shamela 22928)
         nahhas      al-Naḥḥās (d. 338 H), «إعراب القرآن», notes by ʿAbd al-Munʿim Khalīl Ibrāhīm, DKI 1421 (Shamela 23587)
         durr        al-Samīn al-Ḥalabī (d. 756 H), «الدر المصون», ed. Aḥmad al-Kharrāṭ, Dār al-Qalam (Shamela 9057) — the PILOT (tafsīr register)

Every label is ONE statement of the author about ONE word of a verse: the verbatim phrase, the running Shamela page and the printed page
are kept with it. A word the book does not speak of carries no label. A statement that offers two analyses, another reading (qirāʾa)
than the base text's, or a hedge is kept as `alt` — it is not a training label. Where the book states the case («رفع», «بالنصب»), it is
checked against the verse's own vowels (the role corpus' text): a statement of another case than the word shows is a statement about
ANOTHER READING and is dropped (`case-clash`).
Writes one JSON line per label to --out (scratch): {book, shamela, page, ppage, sura, aya, i, w, cls, role?, case?, alt?, phrase, how: "rule"}.
The base text is the role corpus' verse (content/eval/roles_*.jsonl); nothing is written to the repository here — tools/eval/iarab372_build.py does.
Downloaded pages are data: run with `python3 -I`."""
import sys, re, json, os, pathlib, collections, html
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import iarab372_common as C
H, letters, same_word = C.H, C.letters, C.same_word
BOOKS = {'khalawayh': 13237, 'makki': 5538, 'tibyan': 22928, 'nahhas': 23587, 'durr': 9057}
SURA_ALIASES = {'ام القران': 1, 'الحمد': 1, 'الفاتحه': 1, 'سبح': 87, 'الاعلي': 87, 'الم نشرح': 94, 'الشرح': 94, 'الانشراح': 94, 'القيمه': 98, 'لم يكن': 98, 'البينه': 98, 'لايلاف': 106, 'قريش': 106, 'الفتح': 110, 'النصر': 110,
                'تبت': 111, 'المسد': 111, 'الصمد': 112, 'الاخلاص': 112, 'قل هو الله احد': 112, 'التين': 95, 'القدر': 97, 'انا انزلناه': 97, 'الشمس': 91, 'الشمس وضحاها': 91, 'براءه': 9, 'التوبه': 9, 'بني اسرائيل': 17, 'الاسراء': 17,
                'الملائكه': 35, 'فاطر': 35, 'المؤمن': 40, 'غافر': 40, 'حم السجده': 41, 'فصلت': 41, 'السجده': 32, 'حم عسق': 42, 'الشوري': 42, 'محمد': 47, 'القتال': 47, 'اقتربت': 54, 'القمر': 54, 'ن': 68, 'القلم': 68, 'سال سائل': 70, 'المعارج': 70,
                'الانسان': 76, 'هل اتي': 76, 'الدهر': 76, 'عم': 78, 'النبا': 78, 'عم يتساءلون': 78, 'كورت': 81, 'التكوير': 81, 'انفطرت': 82, 'الانفطار': 82, 'انشقت': 84, 'الانشقاق': 84, 'ارايت': 107, 'الماعون': 107, 'الدين': 107, 'الملك': 67, 'تبارك': 67,
                'الجاثيه': 45, 'الشريعه': 45, 'الطلاق': 65, 'النساء القصري': 65, 'التحريم': 66, 'المطففين': 83, 'ويل للمطففين': 83, 'الزلزله': 99, 'اذا زلزلت': 99, 'الهمزه': 104, 'ص': 38, 'ق': 50, 'يس': 36, 'طه': 20, 'الم السجده': 32, 'المومنون': 23, 'المومنين': 23, 'الحواريين': 61, 'الصف': 61, 'الممتحنه': 60, 'الامتحان': 60, 'النمل': 27, 'سبا': 34, 'الزمر': 39, 'الغرف': 39, 'حم المومن': 40, 'الطول': 40, 'الزخرف': 43, 'الدخان': 44, 'الاحقاف': 46, 'الذاريات': 51, 'الطور': 52, 'النجم': 53, 'الرحمن': 55, 'الواقعه': 56, 'الحديد': 57, 'المجادله': 58, 'الحشر': 59, 'الجمعه': 62, 'المنافقون': 63, 'المنافقين': 63, 'التغابن': 64, 'الحاقه': 69, 'نوح': 71, 'الجن': 72, 'المزمل': 73, 'المدثر': 74, 'القيامه': 75, 'المرسلات': 77, 'النازعات': 79, 'عبس': 80, 'البروج': 85, 'الطارق': 86, 'الغاشيه': 88, 'الفجر': 89, 'البلد': 90, 'الليل': 92, 'الضحي': 93, 'العلق': 96, 'العاديات': 100, 'القارعه': 101, 'التكاثر': 102, 'العصر': 103, 'الفيل': 105, 'الكوثر': 108, 'الكافرون': 109, 'الكافرين': 109, 'الفلق': 113, 'الناس': 114}
PREF = ('', 'و', 'ف', 'ب', 'ل', 'ك', 'ال', 'وال', 'فال', 'بال', 'لل', 'ول', 'فل', 'وب', 'فب', 'ا', 'ولل', 'كال', 'وك', 'س', 'وس', 'فس', 'لا', 'ت')

def sura_of_title(t, names):
    b = re.sub(r'\s+', ' ', re.sub('[^ء-ي ]', ' ', H(t))).strip()
    b = re.sub(r'^(?:ومن|من|شرح|تفسير|مشكل|اعراب|ما في)\s+', '', b); b = re.sub(r'^(?:شرح |تفسير |مشكل |اعراب )+', '', b)
    m = re.search(r'سوره (.+)$', b)
    nm = (m.group(1) if m else b)
    nm = re.sub(r'\s+(?:ومعانيها|واعرابها.*|وشرح.*)$', '', nm).strip()
    for n, x in names.items():
        if H(x).replace('سوره ', '').strip() == nm: return n
    if nm in SURA_ALIASES: return SURA_ALIASES[nm]
    for k in sorted(SURA_ALIASES, key=len, reverse=True):
        if nm.startswith(k + ' ') or nm.endswith(' ' + k): return SURA_ALIASES[k]
    return None

def toc_suras(index, book, names):
    s = open(index, encoding='utf-8').read(); out = []
    for p, t in re.findall(r'<a href="https://shamela.ws/book/%d/(\d+)[^"]*"[^>]*>(.*?)</a>' % book, s, re.S):
        t = html.unescape(re.sub(r'<[^>]+>', '', t)).strip(); m = re.match(r'^\[?([٠-٩]+)\]?\s', t)
        n = int(m.group(1).translate(C.AD)) if m and 'سورة' in t else sura_of_title(t, names)
        out.append((int(p), n, t))
    return out

class Sura:
    """the words of one sūra in order, and a pointer"""
    def __init__(self, n, V):
        self.n = n; self.W = []
        a = 1
        while (n, a) in V or a < 300 and any((n, b) in V for b in range(a, a + 4)):
            if (n, a) in V:
                for i, w in enumerate(V[(n, a)]['w']): self.W.append((a, i, w, letters(w)))
            a += 1
        self.ptr = 0
    def find(self, hw, start=None, ahead=8, back=0):
        """the first place from the pointer where the head's words stand; → index or -1"""
        s0 = self.ptr if start is None else start
        for s in range(max(0, s0 - back), min(len(self.W), s0 + ahead)):
            if s + len(hw) <= len(self.W) and all(same_word(self.W[s + q][3], hw[q]) for q in range(len(hw))): return s
        if len(hw) == 1:                                           # the head without the word's prefix: «الطارق» for والطارق
            for s in range(max(0, s0 - back), min(len(self.W), s0 + ahead)):
                x = self.W[s][3]
                if x.endswith(hw[0]) and x[:len(x) - len(hw[0])] in PREF and len(hw[0]) >= 3: return s
        return -1

def emit(out, st, book, page, ppage, S, idx, claim, how='rule'):
    a, i, w, _ = S.W[idx]; prev = S.W[idx - 1][2] if idx > 0 and S.W[idx - 1][0] == a else None
    sj = claim.get('subj') or ''
    if sj and len(letters(sj)) <= 3:                              # «مَنْ» is not the verse's «مِنْ»: where both write the first vowel, it must be the same
        v1 = re.match('^[وف]?[َُِ]?[ء-ي]([َُِ])', re.sub('[ۖ-ۭ]', '', sj) if letters(sj) == letters(w) else re.sub('^[وف][َُِ]?', '', re.sub('[ۖ-ۭ]', '', sj)))
        v2 = re.match('^[ء-ي]([َُِ])', re.sub('^[وف][َُِ]?', '', re.sub('[ۖ-ۭ]', '', w)) if letters(sj) != letters(w) else re.sub('[ۖ-ۭ]', '', w))
        if v1 and v2 and v1.group(1) != v2.group(1): st['gate: the named word is vowelled otherwise than the verse\'s word'] += 1; return
    if sj and (letters(sj) == letters(w) or letters(w)[1:] == letters(sj)) and C.shown_case(sj) and C.shown_case(w) and C.shown_case(sj) != C.shown_case(w):
        st['gate: the book writes the word in another case than the verse (another reading, another word)'] += 1; return
    cl, why = C.gate(claim, w, prev)
    if cl is None: st['gate: ' + why] += 1; return
    r = {'book': book, 'shamela': BOOKS[book], 'page': page, 'ppage': ppage, 'sura': S.n, 'aya': a, 'i': i, 'w': w, 'cls': cl['cls']}
    for k in ('role', 'case', 'alt'):
        if cl.get(k): r[k] = cl[k]
    r['phrase'] = cl['phrase']; r['how'] = how; out.append(r); st['labels'] += 1; st['alt' if cl.get('alt') else 'clean'] += 1

def sub_target(sub, hw):
    """which word of the head a quoted / named part is: equal, or the word without its prefix letters"""
    sl = letters(sub)
    if not sl: return -1
    for q, x in enumerate(hw):
        if same_word(x, sl): return q
    for q, x in enumerate(hw):
        if len(sl) >= 2 and x.endswith(sl) and x[:len(x) - len(sl)] in PREF: return q
    return -1

# ── Ibn Khālawayh: «• "كلمة": statement», a word's parts as «كلمة» inside the statement ──────────────────────────────────────────────
def parse_khalawayh(D, index, V, tier, names, trace=False):
    out = []; st = collections.Counter(); toc = [(p, 110 if 'الفتح' in t else n) for p, n, t in toc_suras(index, 13237, names) if n]      # his «سورة الفتح» is «إذا جاء نصر الله والفتح»
    pages = sorted(int(m.group(1)) for f in os.listdir(D) for m in [re.match(r'p(\d+)\.html$', f)] if m)
    S = None; cur = None; entries = []
    def start(n):
        nonlocal S
        S = Sura(n, V)
    for p in pages:
        for q, n in toc:
            if q == p and (S is None or S.n != n): start(n)
        ppage, paras = C.load_page(os.path.join(D, 'p%d.html' % p))
        for para in paras:
            flat = ''.join(x for k, x in para if k in ('t', 'c5', 'c4')); hb = H(flat)
            m = re.match(r'^\s*\[?\s*(?:ومن |من )?سوره ([ء-ي ]{2,30}?)(?: ومعانيها| واعرابها.*)?\s*\]?\s*$', hb.strip())
            if m and len(flat) < 60:
                n = sura_of_title('سوره ' + m.group(1), names); n = 110 if n == 48 else n
                if n and (S is None or S.n != n): start(n); st['sūra headings in the text'] += 1
            for k, x in para:
                if k == 'c1':
                    cur = {'head': x.strip(' "«»:'), 'page': p, 'ppage': ppage, 'toks': [], 'sura': S.n if S else None}; entries.append(cur)
                elif cur is not None:
                    cur['toks'].append((k, x))
    # entries → labels
    suras = {}
    for e in entries:
        if e['sura'] is None: continue
        S = suras.setdefault(e['sura'], Sura(e['sura'], V))
        hw = C.lw(e['head'])
        if not hw: continue
        st['entries'] += 1
        at = S.find(hw)
        if at < 0 and len(hw) >= 2: at = S.find(hw, ahead=30)      # a stretch the book passes over: a distinctive head is looked for further on
        if at < 0 and S.ptr >= len(S.W) - 2:                       # the sūra is read to its end: a sūra the table of contents does not name begins
            for n2 in (e['sura'] + 1, e['sura'] + 2):
                if n2 > 114 or n2 in suras: continue
                S2 = Sura(n2, V); a2 = S2.find(hw, start=0, ahead=3)
                if a2 >= 0:
                    suras[n2] = S2; st['sūras found by their first words'] += 1; old = e['sura']
                    for e2 in entries[entries.index(e):]:
                        if e2['sura'] == old: e2['sura'] = n2
                        else: break
                    S = S2; at = a2; break
        if at < 0:
            st['head not aligned'] += 1
            if trace: print('UNALIGNED', e['sura'], e['page'], e['head'], '| ptr at', [x[2] for x in S.W[S.ptr:S.ptr + 6]])
            continue
        S.ptr = at + len(hw)
        # the statement: the author's text up to the next entry; quoted parts «…» split it
        segs = [['', '']]
        for k, x in e['toks']:
            if k == 'c2' and len(x.split()) <= 2 and len(segs[-1][1].strip()) < 400: segs.append([x.strip(' «»"():'), ''])
            elif k in ('t', 'c5'): segs[-1][1] += x
            elif k == 'c2': segs[-1][1] += ' «' + x + '» '
        whole = ' '.join(s[1] for s in segs)[:600]
        done = set()
        def take(q, text, whole_s):
            if q in done: return
            cl = C.read_claim(text, whole=whole_s)
            if cl: emit(out, st, 'khalawayh', e['page'], e['ppage'], S, at + q, cl); done.add(q)
        lead = segs[0][1].strip(' :،.')
        if len(hw) == 1:
            if len(lead) > 2: take(0, lead, head_whole(lead))
            for nm, text in segs[1:]:
                if sub_target(nm, hw) == 0 and letters(nm) != '' : take(0, text, head_whole(text))
        else:
            # «مالك جر نعت لله»: the statement begins with the word it is about
            lw_ = lead.split()
            if lw_:
                q = sub_target(lw_[0], hw)
                if q >= 0: take(q, ' '.join(lw_[1:]), head_whole(' '.join(lw_[1:])))
            for nm, text in segs[1:]:
                q = sub_target(nm, hw)
                if q >= 0: take(q, text, head_whole(text))
    st['pages'] = len(pages)
    return out, st
# ── the prose books (Makkī, al-ʿUkbarī, al-Naḥḥās, al-Samīn): «قوله تعالى (…)» opens a passage on some words of a verse; the statements
#    name the verse's words — quoted or bare — and state their office in the next words ────────────────────────────────────────────────
QAWL = re.compile(r'(?:قوله|وقوله|فقوله|قال|وقال|قول الله)\s*(?:تعالي|عز وجل|سبحانه|جل وعز|جل ذكره|تبارك وتعالي|عز اسمه|جل ثناؤه)?\s*[:،]?\s*$')
def parse_prose(book, D, index, V, tier, names, trace=False, pages_only=None):
    out = []; st = collections.Counter(); shamela = BOOKS[book]
    toc = {}
    for p, n, t in toc_suras(index, shamela, names):
        if n and n not in toc.values(): toc.setdefault(p, []).append(n)
    pages = sorted(int(m.group(1)) for f in os.listdir(D) for m in [re.match(r'p(\d+)\.html$', f)] if m)
    if pages_only: pages = [p for p in pages if p in pages_only]
    S = None; entry = None; entries = []
    def close():
        nonlocal entry
        if entry and entry['text'].strip(): entries.append(entry)
        entry = None
    for p in pages:
        ppage, paras = C.load_page(os.path.join(D, 'p%d.html' % p))
        due = list(toc.get(p, []))
        if due and not any('سور' in H(''.join(x for k, x in para)) and len(''.join(x for k, x in para)) < 90 for para in paras):
            close(); S = Sura(due[-1], V); due = []; st['sūras opened at a page top'] += 1
        for para in paras:
            flat = ''.join(x for k, x in para)
            if due and len(flat) < 90 and 'سور' in H(flat):
                close(); S = Sura(due.pop(0), V); st['sūra headings in the text'] += 1; continue
            if S is None: continue
            acc = ''
            for k, x in para:
                if k in ('e', 'c4', 'n'): continue
                if k in ('c1', 'c2', 'c3'):
                    q = re.sub(r'\[[^\]]*\]|\([٠-٩]+\)', ' ', x).strip(' "«»(){}:'); hw = C.lw(q)
                    if not hw: continue
                    is_head = bool(QAWL.search(H(acc)[-40:])) or (not acc.strip() and len(hw) >= 2)
                    if is_head:
                        at = S.find(hw, ahead=700 if len(hw) >= 3 else 250 if len(hw) == 2 else 60, back=30 if len(hw) >= 2 else 6)
                        if at < 0 and len(hw) > 4: at = S.find(hw[:4], ahead=700, back=30)      # a long quotation with a word the edition writes otherwise
                        if at >= 0:
                            close(); S.ptr = at; a0 = S.W[at][0]
                            entry = {'page': p, 'ppage': ppage, 'sura': S.n, 'ayas': sorted({S.W[at + j][0] for j in range(min(len(hw), len(S.W) - at))}), 'text': '', 'S': S}
                            st['heads aligned'] += 1; acc += ' «' + q + '» '
                            if len(hw) == 1: entry['text'] += ' «' + q + '» '
                            continue
                        st['heads not aligned'] += 1
                        if trace and st['heads not aligned'] % 9 == 0: print('UNALIGNED', S.n, p, q[:50], '| ptr', [w[2] for w in S.W[S.ptr:S.ptr + 4]])
                    piece = (' ﴿' + q + '﴾ ') if (len(hw) > 3) else (' «' + q + '» ')
                    acc += piece
                    if entry is not None: entry['text'] += piece
                else:
                    acc += x
                    if entry is not None: entry['text'] += x
            if entry is not None: entry['text'] += '\n'
    close()
    for e in entries:
        S = e['S']; idx = [j for j, w in enumerate(S.W) if w[0] in e['ayas']]
        if not idx: continue
        base_l = [S.W[j][3] for j in idx]; st['passages'] += 1
        for i, cl, a in C.extract_claims(e['text'][:6000], base_l):
            st['statements read'] += 1
            emit(out, st, book, e['page'], e['ppage'], S, idx[i], cl)
    st['pages'] = len(pages)
    return out, st
def parse_makki(*a, **k): return parse_prose('makki', *a, **k)
def parse_tibyan(*a, **k): return parse_prose('tibyan', *a, **k)
HARAKA = re.compile('[ً-ْٰ]')
def vowelled(tok):
    """a token the edition prints with its vowels (the verse's own words inside al-Naḥḥās's running text)"""
    b = letters(tok); h = len(HARAKA.findall(tok))
    return len(b) >= 1 and h >= max(1, (len(b) + 1) // 3) and (h >= 2 or len(b) <= 2)
def parse_nahhas(D, index, V, tier, names, trace=False, pages_only=None):
    """al-Naḥḥās (the DKI edition): the editor's locator «[[سورة البقرة (٢) : آية ٤]]» names the verse (a locus only), the verse is printed,
    then the author's text runs with the verse's words inline, VOWELLED, each followed by what he says of it («الصَّلاةَ منصوبة بيقيمون»).
    A single vowelled word of the verse is the subject of the statement that follows it; a run of several is a quotation."""
    out = []; st = collections.Counter(); pages = sorted(int(m.group(1)) for f in os.listdir(D) for m in [re.match(r'p(\d+)\.html$', f)] if m)
    if pages_only: pages = [p for p in pages if p in pages_only]
    S = {}; loc = None; entries = []; cur = None
    for p in pages:
        ppage, paras = C.load_page(os.path.join(D, 'p%d.html' % p))
        for para in paras:
            flat = ''.join(x for k, x in para); hb = H(flat).translate(C.AD)
            m = re.search(r'سوره [ء-ي ]+?\(?\s*(\d+)\s*\)?\s*:\s*(?:ايه|الايات)\s*(\d+)(?:\s*(?:الي|-)\s*(\d+))?', hb)
            if m and flat.strip().startswith('[['):
                s_, a0, a1 = int(m.group(1)), int(m.group(2)), int(m.group(3) or m.group(2))
                ayas = [a for a in range(a0, a1 + 1) if (s_, a) in V]
                loc = (s_, ayas) if ayas and s_ in tier else None; cur = None; st['locators'] += 1
                if loc: cur = {'page': p, 'ppage': ppage, 'sura': s_, 'ayas': ayas, 'text': ''}; entries.append(cur)
                continue
            if cur is None: continue
            base = [w for a in cur['ayas'] for w in V[(cur['sura'], a)]['l']]
            text = ''.join(x if k in ('t', 'c5') else (' «' + x.strip(' «»"()') + '» ' if (k in ('c1', 'c2') and len(x.split()) <= 2 and not re.match(r'^[«(]?\s*[٠-٩]+', x)) else ' ') for k, x in para if k not in ('e', 'c4', 'n'))
            toks = text.split(); marks = [vowelled(t) and any(C.same_word(letters(t), b) for b in base) for t in toks]
            if sum(marks) >= max(4, 0.8 * len(toks)): continue        # the verse itself, printed before the commentary
            o = []; i = 0
            while i < len(toks):
                if marks[i]:
                    j = i
                    while j < len(toks) and marks[j]: j += 1
                    run = toks[i:j]; o.append('«' + ' '.join(run) + '»' if len(run) <= 2 else '﴿' + ' '.join(run) + '﴾'); i = j
                else: o.append(toks[i]); i += 1
            cur['text'] += ' '.join(o) + '\n'
    for e in entries:
        Sx = S.setdefault(e['sura'], Sura(e['sura'], V)); idx = [j for j, w in enumerate(Sx.W) if w[0] in e['ayas']]
        if not idx or not e['text'].strip(): continue
        base_l = [Sx.W[j][3] for j in idx]; st['passages'] += 1
        for i, cl, a in C.extract_claims(e['text'][:8000], base_l):
            st['statements read'] += 1; emit(out, st, 'nahhas', e['page'], e['ppage'], Sx, idx[i], cl)
    st['pages'] = len(pages)
    return out, st
def parse_durr(*a, **k): return parse_prose('durr', *a, **k)

def head_whole(text):
    """what is searched for a hedge: the statement's first two sentences (later sentences are lexicon and readings of other things)"""
    return ' '.join(re.split(r'[.؛]', text)[:2])[:300]

if __name__ == '__main__':
    book, D, index = sys.argv[1], sys.argv[2], sys.argv[3]
    arg = lambda k: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else None
    V, tier, names = C.quran()
    fn = {'khalawayh': parse_khalawayh}.get(book) or globals().get('parse_' + book)
    out, st = fn(D, index, V, tier, names, '--trace' in sys.argv)
    for r in out: r['split'] = tier[r['sura']]
    if arg('--out'): open(arg('--out'), 'w', encoding='utf-8').write(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in out))
    print(book, json.dumps(dict(sorted(st.items())), ensure_ascii=False))
    print('by role', dict(collections.Counter((r.get('role') or r['cls']) for r in out if not r.get('alt')).most_common()))
    print('by split (clean)', dict(collections.Counter(r['split'] for r in out if not r.get('alt'))), 'suras', len({r['sura'] for r in out}))
