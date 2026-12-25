#!/usr/bin/env python3
"""tools/eval/iarab372_build.py --labels L1.jsonl [L2.jsonl …] [--owner-irab CSV] [--write]
v372-DATA: the labels the parsers read from the CLASSICAL iʿrāb books of the Qurʾān (tools/eval/iarab372_quran.py — one line per
statement) → the corpus, one verse per line, split by SŪRA as content/eval/roles_split.json says (nothing goes to a locked set):

    content/eval/iarab372_quran_train.jsonl · iarab372_quran_dev.jsonl · iarab372_quran_retired.jsonl
    { id: "iq:<sūra>:<āya>", sura, aya, split, n, text: "<the verse — the role corpus' text>",
      words: [ { i, w, cls?, role?, case?, agree?: n, src: [ { book, shamela, page, ppage, cls, role?, case?, alt?, phrase, how } ] } ] }
  and  research/ft-model/iarab372-quran-agreement.json  (where two books speak of one word: agreement, every disagreement listed).

A word's LABEL (cls / role / case) is set only where the books' clean statements agree: one clean statement, or several that name the
same office. Where two books name different offices the word carries NO label — both statements stay in `src` and the word is listed
for the teacher. A statement marked `alt` (two analyses, another reading, a hedge) is kept in `src` and never makes a label.
An unlabelled word is simply absent from `words`: partial labels, never a guess.
The CLASS gate: a statement is dropped where its class (noun / verb / particle) differs from the class the role corpus in use gives
the word — a noun's office said of a verb is a clause's office, and a mismatch mostly means a statement set on the wrong word. Only the
class is compared; no label comes from that book.
The RETIRED sūras are the Qurʾān part of the locked VOWELLING set (roles_split.json → vowel_locked): their file is a development set
for ROLES only; it is no source of the model (tools/ml/ft_data.py leaves it out).
The owner's own iʿrāb passages (research/owner-sentences): his TEST passages wall this corpus BY MACHINE — a statement read from the
page of one of his TEST passages (or the page before / after) is dropped, with every statement of that book on the same verse, and a
verse that shares five consecutive words with a TEST passage is dropped whole. Counts only are printed.
Rights: the authors died 338–756 H — their statements are public domain; the editors' notes are not read (the page reader cuts them)."""
import sys, json, pathlib, collections, hashlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import iarab372_common as C
ROOT = C.ROOT
def main():
    a = sys.argv[1:]; files = []; i = a.index('--labels') + 1
    while i < len(a) and not a[i].startswith('--'): files.append(a[i]); i += 1
    csvp = a[a.index('--owner-irab') + 1] if '--owner-irab' in a else C.owner_irab_path()
    V, tier, names = C.quran(); T5, TP, TR5, on = C.owner_irab(csvp); st = collections.Counter()
    rows = [json.loads(l) for f in files for l in open(f, encoding='utf-8') if l.strip()]
    st['statements read'] = len(rows)
    # the owner's TEST wall
    near = {(b, p + d) for b, p in TP for d in (-1, 0, 1)}
    hit_verse = {(r['shamela'], r['sura'], r['aya']) for r in rows if (r['shamela'], r['page']) in near}
    keep = []
    for r in rows:
        if (r['shamela'], r['page']) in near or (r['shamela'], r['sura'], r['aya']) in hit_verse: st['dropped: the owner\'s TEST passage is on this page / verse of this book'] += 1; continue
        keep.append(r)
    # the CLASS gate: where the role corpus in use (Shamela 86) calls the word a verb or a particle and the classical statement gives it a
    # noun's office (or the reverse), the statement speaks of a clause or stands on the wrong word — dropped. Only the CLASS is compared;
    # no label is taken from that book, and a word it does not label is not gated.
    keep2 = []
    for r in keep:
        g = V[(r['sura'], r['aya'])]['g86'][r['i']]
        if g.get('cls') and g['cls'] != r['cls'] and not ('--no-class-gate' in a): st['dropped by the class gate (noun / verb / particle differs from the role corpus)'] += 1; continue
        keep2.append(r)
    keep = keep2
    by = collections.defaultdict(list)
    for r in keep: by[(r['sura'], r['aya'], r['i'])].append(r)
    verses = collections.defaultdict(dict); dis = []; pair = collections.Counter(); agree86 = collections.Counter()
    for (s, ay, i), L in sorted(by.items()):
        clean = [r for r in L if not r.get('alt')]; labs = {(r.get('role') or r['cls']) for r in clean}
        w = {'i': i, 'w': V[(s, ay)]['w'][i], 'src': [{k: r[k] for k in ('book', 'shamela', 'page', 'ppage', 'cls', 'role', 'case', 'alt', 'phrase', 'how') if r.get(k) is not None} for r in L]}
        books = sorted({r['book'] for r in clean})
        if len(books) >= 2:
            for x in range(len(books)):
                for y in range(x + 1, len(books)):
                    lx = {(r.get('role') or r['cls']) for r in clean if r['book'] == books[x]}; ly = {(r.get('role') or r['cls']) for r in clean if r['book'] == books[y]}
                    pair[(books[x], books[y], 'agree' if lx & ly else 'disagree')] += 1
        if len(labs) == 1:
            r0 = clean[0]; w['cls'] = r0['cls']
            if r0.get('role'): w['role'] = r0['role']
            cs = {r.get('case') for r in clean if r.get('case')}
            if len(cs) == 1: w['case'] = cs.pop()
            if len(books) > 1: w['agree'] = len(books)
            st['words labelled'] += 1
            g = V[(s, ay)]['g86'][i]
            if g.get('cls'):
                mine = w.get('role') or w['cls']; theirs = g.get('role') if g['cls'] == 'noun' else g['cls']
                agree86['agree' if (mine == theirs or mine in (g.get('alt') or [])) else 'disagree'] += 1
        elif len(labs) > 1:
            st['words two books label differently (no label)'] += 1
            dis.append({'sura': s, 'aya': ay, 'i': i, 'w': w['w'], 'verse': ' '.join(V[(s, ay)]['w']), 'split': tier[s], 'statements': [{'book': r['book'], 'page': r['page'], 'label': r.get('role') or r['cls'], 'phrase': r['phrase']} for r in clean]})
        else: st['words with only hedged statements (no label)'] += 1
        verses[(s, ay)][i] = w
    out = {'train': [], 'dev': [], 'retired': []}
    for (s, ay), W in sorted(verses.items()):
        if C.grams5(V[(s, ay)]['w']) & T5: st['verses dropped: five words shared with one of the owner\'s TEST passages'] += 1; continue
        if not any('cls' in w for w in W.values()) and False: continue
        out[tier[s]].append({'id': 'iq:%d:%d' % (s, ay), 'sura': s, 'aya': ay, 'split': tier[s], 'n': len(V[(s, ay)]['w']), 'text': ' '.join(V[(s, ay)]['w']), 'words': [W[i] for i in sorted(W)]})
    rep = {'_': 'v372-DATA — where two classical iʿrāb books state the office of the same Qurʾān word (clean statements only): pairs that agree / disagree, and every disagreement, for the teacher. tools/eval/iarab372_build.py',
           'pairs': [{'books': [k[0], k[1]], 'verdict': k[2], 'words': v} for k, v in sorted(pair.items())],
           'with the role corpus (Shamela 86), words both label': dict(agree86), 'counts': dict(st), 'disagreements': dis}
    roles = {k: dict(collections.Counter((w.get('role') or w.get('cls')) for r in v for w in r['words'] if w.get('cls')).most_common()) for k, v in out.items()}
    print(json.dumps(dict(st), ensure_ascii=False)); print('owner iʿrāb passages:', dict(on))
    for k, v in out.items(): print(k, 'verses', len(v), 'labelled words', sum(1 for r in v for w in r['words'] if w.get('cls')), roles[k])
    print('pairs', {' / '.join(k): v for k, v in sorted(pair.items())}); print('with Shamela 86:', dict(agree86))
    if '--write' in a:
        for k, v in out.items(): (ROOT / 'content/eval' / ('iarab372_quran_%s.jsonl' % k)).write_text(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in v), encoding='utf-8')
        (ROOT / 'research/ft-model/iarab372-quran-agreement.json').write_text(json.dumps(rep, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
if __name__ == '__main__': main()
