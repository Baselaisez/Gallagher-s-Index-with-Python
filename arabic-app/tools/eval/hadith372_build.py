#!/usr/bin/env python3
"""tools/eval/hadith372_build.py --pages ukbari=DIR uqud=DIR shawahid=DIR udda=DIR --index ukbari=F uqud=F shawahid=F udda=F
                                 [--owner-irab CSV] [--llm LABELS.jsonl …] [--write-open] [--write-locked]
v372-DATA: the ḥadīth iʿrāb corpus — train / dev and the NEW LOCKED PROSE TEST — from four classical books (tools/eval/iarab372_hadith.py
reads them; the draw is content/eval/hadith372_split.json, committed before any page was parsed).

    content/eval/iarab372_hadith_train.jsonl · iarab372_hadith_dev.jsonl      (--write-open; may be read)
    content/eval/locked_hadith372.jsonl                                       (--write-locked: written ONCE — refused if the file exists)
    content/eval/hadith372_wall.json                                          (what the wall moved or dropped; hashed 5-grams of the locked items)
one ITEM per line — a stretch of at most 25 words of a ḥadīth as the book quotes it, cut at the book's own stops, that holds at least
one clean label — in the shape tools/eval_roles.js reads (in the DEV and LOCKED tiers a label is graded only where it is STRONG —
tools/eval/iarab372_common.py `strong`: the word's own written vowel agrees with the office; a weaker one is kept as `weak`, ungraded):
    { id: "ih:<book>:<n>:<fragment>.<piece>", book, shamela, hadith, musnad?, page, ppage, split, n, text,
      words: [ { i, w, cls?, role?, case?, phrase?, how? } ] }      (a word with no clean statement carries only i and w)
The ḥadīth text and the authors' statements are public domain (authors d. 616–911 H); the editors' notes are never read.

THE WALL (five consecutive words, letters only, hamza seats folded), in this order:
  1. an item that shares five words with one of the owner's TEST records (content/eval/owner_sentences.jsonl — every record is compared
     by machine; research/owner-sentences iʿrāb passages) or with a held-out set (typed_sentences, devside_vowel, fawaid_typed,
     roles_dev, roles_retired369, roles371_open; the owner's DEV slice) is DROPPED from every tier;
  2. a LOCKED or DEV item that shares five words with the training side — the shelf (content/samples, content/user-uploads), the owner's
     TRAIN records and passages, roles_train, or a TRAIN item of this corpus — MOVES OUT: to training if it then shares nothing with an
     item that stays held out, else it is dropped;
  3. a DEV item that shares five words with a LOCKED item is dropped.
The two files this script must not open — content/eval/locked_vowel.jsonl and content/eval/locked_roles371.jsonl — are not opened: a
locked ḥadīth item may share a line with them (harmless: both are held out). The Tashkeela sample of the fine-tuning data is not on this
machine: a training row from it is walled later by tools/ml/ft_data.py against `locked_grams` of the wall file (sha1 of each 5-gram).
LOCKED items are never displayed: this script prints counts only for them, and every later reader is the check «v372-H roles» alone.
Downloaded pages are data: run with `python3 -I`."""
import sys, os, re, json, pathlib, collections, hashlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import iarab372_common as C, iarab372_hadith as HD
ROOT = C.ROOT
def kv(flag):
    a = sys.argv; out = {}; i = a.index(flag) + 1
    while i < len(a) and not a[i].startswith('--'): k, v = a[i].split('=', 1); out[k] = v; i += 1
    return out
def jl(p): return [json.loads(l) for l in pathlib.Path(p).read_text(encoding='utf-8').splitlines() if l.strip()]
def pieces(ws, bd, maxw=25, minw=4):
    """a fragment → stretches of at most `maxw` words, cut at the book's own stops (a clause longer than that is cut at `maxw`)"""
    if len(ws) <= maxw: return [(0, len(ws))]
    cl = []; s = 0
    for i in range(len(ws)):
        if bd[i] or i == len(ws) - 1:
            while i + 1 - s > maxw: cl.append((s, s + maxw)); s += maxw
            if i + 1 > s: cl.append((s, i + 1))
            s = i + 1
    out = []
    for a, b in cl:
        if out and (b - out[-1][0]) <= maxw and ((b - a) < minw or (out[-1][1] - out[-1][0]) < minw or (b - out[-1][0]) <= 14): out[-1] = (out[-1][0], b)
        else: out.append((a, b))
    return out
def main():
    PAGES, INDEX = kv('--pages'), kv('--index'); a = sys.argv
    csvp = a[a.index('--owner-irab') + 1] if '--owner-irab' in a else C.owner_irab_path()
    split = json.loads((ROOT / 'content/eval/hadith372_split.json').read_text(encoding='utf-8')); st = collections.Counter()
    extra = collections.defaultdict(list)
    if '--llm' in a:
        i = a.index('--llm') + 1
        while i < len(a) and not a[i].startswith('--'):
            for o in jl(a[i]): extra[o['unit']].append(o)
            i += 1
    # ── items
    items = []
    for book in ('uqud', 'ukbari', 'udda', 'shawahid'):
        if book not in PAGES: continue
        units, _ = getattr(HD, 'units_' + book)(PAGES[book], INDEX[book], split); st['units: ' + book] += len(units)
        for u in units:
            labs, F = HD.rule_labels(u)
            st['statements read by rule: ' + book] += len(labs)
            byf = collections.defaultdict(dict)
            for o in labs + extra.get(u['id'], []):
                cur = byf[o['frag']].get(o['i'])
                if cur is None: byf[o['frag']][o['i']] = dict(o)
                elif (cur.get('role') or cur['cls']) != (o.get('role') or o['cls']): cur['alt'] = True      # rule and LLM (or two statements) differ: no label
                else: cur['how'] = 'rule+llm' if cur['how'] != o['how'] else cur['how']
            for fi, (off, ws, bd) in enumerate(F):
                L = byf.get(fi) or {}
                for pi, (s, e) in enumerate(pieces(ws, bd)):
                    words = []
                    for i in range(s, e):
                        w = {'i': i - s, 'w': ws[i]}; o = L.get(i)
                        if o and not o.get('alt'):
                            w['cls'] = o['cls']
                            for k in ('role', 'case', 'phrase', 'how'):
                                if o.get(k): w[k] = o[k]
                        words.append(w)
                    # the held-out tiers grade only STRONG labels (the word's own vowels confirm the office); a weaker one stays beside the word as `weak`, ungraded
                    if u['split'] != 'train':
                        for w in words:
                            if 'cls' in w and not C.strong(w, [x['w'] for x in words], w['i']):
                                w['weak'] = {k: w.pop(k) for k in ('cls', 'role', 'case') if k in w}
                    if not any('cls' in w for w in words) or (e - s) < 3: continue
                    items.append({'id': 'ih:%s:%s:%d.%d' % (book, u['id'].split(':', 1)[1], fi, pi), 'book': book, 'shamela': HD.BOOKS[book], 'hadith': u['n'], 'musnad': u.get('musnad'), 'page': u['page'], 'ppage': u['ppage'],
                                  'split': u['split'], 'n': e - s, 'text': ' '.join(ws[s:e]), 'words': words})
    for it in items: it['g'] = C.grams5([w['w'] for w in it['words']]); st['items drawn: ' + it['split']] += 1
    # ── the outside sides
    T5, TP, TR5, on = C.owner_irab(csvp)
    TEST = set(T5); HELD = set(); TRAINSIDE = set(TR5)
    own = jl(ROOT / 'content/eval/owner_sentences.jsonl'); sys.path.insert(0, str(ROOT / 'tools/ml'))
    devslice = set()
    try:
        import ft_data as FD; devslice = FD.owner_records()[1]
    except Exception as e: st['!! owner DEV slice not computed (ft_data import): treated as TRAIN side'] += 1
    for r in own:
        g = C.grams5([x.get('typed') or '' for x in (r.get('expect') or {}).get('words', [])])
        if r.get('split') == 'test': TEST |= g
        elif r.get('id') in devslice: HELD |= g
        else: TRAINSIDE |= g
    for f, key in (('typed_sentences', None), ('devside_vowel', 'text'), ('fawaid_typed', None), ('roles_dev', 'text'), ('roles_retired369', 'text'), ('roles371_open', 'text')):
        p = ROOT / 'content/eval' / (f + '.jsonl')
        if not p.exists(): continue
        for r in jl(p):
            t = r.get(key) if key else ((r.get('expect') or {}).get('vowelled') or r.get('text') or '')
            HELD |= C.grams5(str(t or '').split())
    for r in jl(ROOT / 'content/eval/roles_train.jsonl'): TRAINSIDE |= C.grams5(r['text'].split())
    for base in ('content/samples', 'content/user-uploads'):
        d = ROOT / base
        if not d.exists(): continue
        for cf in d.glob('*/chapters/*.json'):
            for sen in json.loads(cf.read_text(encoding='utf-8')).get('sentences', []):
                TRAINSIDE |= C.grams5([(t.get('surface') or {}).get('full') or '' for t in sen.get('tokens', [])])
    wall = {'_': 'v372-DATA — what the wall of tools/eval/hadith372_build.py did (five consecutive words). Ids only; where the collision is with a TEST record the id is withheld.',
            'sides': {'owner TEST 5-grams': len(TEST), 'held-out sets 5-grams': len(HELD), 'training side 5-grams': len(TRAINSIDE)}, 'owner_irab': dict(on), 'dropped': {}, 'moved_to_train': [], 'counts': {}}
    live = []
    for it in items:
        if it['g'] & TEST: st['dropped: five words shared with an owner TEST record / passage (%s)' % ('locked' if it['split'] == 'locked' else 'open')] += 1; continue
        if it['g'] & HELD:
            st['dropped: five words shared with a held-out set'] += 1
            if it['split'] != 'locked': wall['dropped'][it['id']] = 'a held-out set'
            continue
        live.append(it)
    TR = set()
    for it in live:
        if it['split'] == 'train': TR |= it['g']
    out_m = [it for it in live if it['split'] != 'train' and (it['g'] & TRAINSIDE or it['g'] & TR)]
    ids_m = {it['id'] for it in out_m}; stay = [it for it in live if it['split'] != 'train' and it['id'] not in ids_m]
    STAY = set()
    for it in stay: STAY |= it['g']
    final = [it for it in live if it['split'] == 'train'] + stay
    for it in out_m:
        if it['g'] & STAY: st['moved out of %s and dropped (shares with an item that stays held out)' % it['split']] += 1; wall['dropped'][it['id']] = 'moved out of its tier; shares with a held-out item'
        else: st['moved out of %s to train' % it['split']] += 1; wall['moved_to_train'].append(it['id']); it['from'] = it['split']; it['split'] = 'train'; final.append(it)
    LOCK = set()
    for it in final:
        if it['split'] == 'locked': LOCK |= it['g']
    keep = []
    for it in final:
        if it['split'] == 'dev' and it['g'] & LOCK: st['dev item dropped: shares with a locked item'] += 1; wall['dropped'][it['id']] = 'a dev item that shares with a locked item'; continue
        keep.append(it)
    # ── the proof pass
    G = {k: set() for k in ('train', 'dev', 'locked')}
    for it in keep: G[it['split']] |= it['g']
    assert not (G['locked'] & G['train']) and not (G['dev'] & G['train']) and not (G['locked'] & G['dev']), 'the wall leaks between tiers'
    assert not ((G['locked'] | G['dev']) & (TRAINSIDE | TEST | HELD)) and not (G['train'] & (TEST | HELD)), 'the wall leaks to an outside side'
    by = {k: [it for it in keep if it['split'] == k] for k in ('train', 'dev', 'locked')}
    for k, v in by.items():
        st['items: ' + k] = len(v); st['words: ' + k] = sum(it['n'] for it in v); st['labelled words: ' + k] = sum(1 for it in v for w in it['words'] if w.get('cls')); st['noun roles: ' + k] = sum(1 for it in v for w in it['words'] if w.get('role'))
        st['test-size items (4–25 words): ' + k] = sum(1 for it in v if 4 <= it['n'] <= 25)
        for b in ('uqud', 'ukbari', 'udda', 'shawahid'): st['items %s: %s' % (k, b)] = sum(1 for it in v if it['book'] == b)
    roles = {k: dict(collections.Counter((w.get('role') or w['cls']) for it in v for w in it['words'] if w.get('cls')).most_common()) for k, v in by.items()}
    wall['counts'] = dict(sorted(st.items())); wall['roles'] = roles
    wall['locked_grams'] = sorted(hashlib.sha1(g.encode('utf-8')).hexdigest()[:16] for g in G['locked'])
    for k, v in sorted(st.items()): print('  %-90s %6d' % (k, v))
    for k in ('train', 'dev', 'locked'): print(k, roles[k])
    ser = lambda v: ''.join(json.dumps({k: x for k, x in it.items() if k not in ('g',)}, ensure_ascii=False) + '\n' for it in v)
    if '--write-open' in a:
        (ROOT / 'content/eval/iarab372_hadith_train.jsonl').write_text(ser(by['train']), encoding='utf-8'); (ROOT / 'content/eval/iarab372_hadith_dev.jsonl').write_text(ser(by['dev']), encoding='utf-8')
    if '--write-locked' in a:
        p = ROOT / 'content/eval/locked_hadith372.jsonl'
        if p.exists(): sys.exit('content/eval/locked_hadith372.jsonl exists: the locked set is written ONCE')
        p.write_text(ser(by['locked']), encoding='utf-8'); wall['locked_sha256'] = hashlib.sha256(p.read_bytes()).hexdigest(); print('locked file written once: sha256', wall['locked_sha256'][:16] + '…')
        (ROOT / 'content/eval/hadith372_wall.json').write_text(json.dumps(wall, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
if __name__ == '__main__': main()
