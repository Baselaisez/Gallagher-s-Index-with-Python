#!/usr/bin/env python3
"""tools/eval/iarab372_card.py [--notes NOTES.json] — v372-DATA: writes research/ft-model/data-v372.md, the dataset card of the classical
iʿrāb corpora, from the built files (content/eval/iarab372_*.jsonl, hadith372_wall.json, research/ft-model/iarab372-quran-agreement.json,
tools/ml/ft_split.json). The LOCKED ḥadīth file is not opened: its figures are the builder's counts in hadith372_wall.json.
NOTES.json (scratch) carries what cannot be computed here: the hand check, the pilot, the LLM state, the editions."""
import sys, json, pathlib, collections
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import iarab372_common as C
ROOT = C.ROOT
RARE = ['maah', 'mustathna', 'lah', 'tawkid', 'munada', 'tamyiz', 'hal']
def jl(p): return [json.loads(l) for l in p.read_text(encoding='utf-8').splitlines() if l.strip()] if p.exists() else []
def main():
    notes = json.loads(pathlib.Path(sys.argv[sys.argv.index('--notes') + 1]).read_text(encoding='utf-8')) if '--notes' in sys.argv else {}
    E = ROOT / 'content/eval'; L = []; W = L.append
    q = {k: jl(E / ('iarab372_quran_%s.jsonl' % k)) for k in ('train', 'dev', 'retired')}; h = {k: jl(E / ('iarab372_hadith_%s.jsonl' % k)) for k in ('train', 'dev')}
    wall = json.loads((E / 'hadith372_wall.json').read_text(encoding='utf-8')) if (E / 'hadith372_wall.json').exists() else {'counts': {}, 'roles': {}}
    agr = json.loads((ROOT / 'research/ft-model/iarab372-quran-agreement.json').read_text(encoding='utf-8')) if (ROOT / 'research/ft-model/iarab372-quran-agreement.json').exists() else {}
    man = json.loads((ROOT / 'tools/ml/ft_split.json').read_text(encoding='utf-8'))
    lab = lambda rows: [w for r in rows for w in r['words'] if w.get('cls')]
    rc = lambda rows: collections.Counter((w.get('role') or w['cls']) for w in lab(rows))
    W('# data-v372 — the classical iʿrāb corpora (v372-DATA)\n')
    W(notes.get('intro', '')); W('')
    W('## Sources\n'); W('| book | author (d.) | Shamela | edition | pages read | statements read by rule |'); W('|---|---|---|---|---|---|')
    for s in notes.get('sources', []): W('| %s | %s | %s | %s | %s | %s |' % (s['book'], s['author'], s['shamela'], s['edition'], s['pages'], s['statements']))
    W(''); W(notes.get('rights', '')); W('')
    W('## Sizes\n'); W('| corpus | split | rows | words | labelled words | noun offices |'); W('|---|---|---|---|---|---|')
    for k in ('train', 'dev', 'retired'): W('| Qurʾān (iarab372_quran) | %s | %d verses | %d | %d | %d |' % (k, len(q[k]), sum(r['n'] for r in q[k]), len(lab(q[k])), sum(1 for w in lab(q[k]) if w.get('role'))))
    for k in ('train', 'dev'): W('| ḥadīth (iarab372_hadith) | %s | %d items | %d | %d | %d |' % (k, len(h[k]), sum(r['n'] for r in h[k]), len(lab(h[k])), sum(1 for w in lab(h[k]) if w.get('role'))))
    c = wall['counts']; W('| ḥadīth — **LOCKED test** (locked_hadith372) | locked | %d items (%d of 4–25 words) | %d | %d | %d |' % (c.get('items: locked', 0), c.get('test-size items (4–25 words): locked', 0), c.get('words: locked', 0), c.get('labelled words: locked', 0), c.get('noun roles: locked', 0)))
    W(''); W('Per source book (labelled words; the Qurʾān by the books that state the label, a word two books label counted for each):\n')
    by = collections.Counter()
    for k in q:
        for w in lab(q[k]):
            for b in {s['book'] for s in w['src'] if not s.get('alt')}: by[(b, k)] += 1
    for k in h:
        for r in h[k]: by[(r['book'], k)] += sum(1 for w in r['words'] if w.get('cls'))
    books = sorted({b for b, _ in by}); W('| book | train | dev | retired / locked |'); W('|---|---|---|---|')
    for b in books: W('| %s | %d | %d | %s |' % (b, by[(b, 'train')], by[(b, 'dev')], by[(b, 'retired')] if (b, 'retired') in by else ('%d items locked' % c.get('items locked: ' + b, 0) if ('items locked: ' + b) in c else '—')))
    W(''); W('## Labels\n'); roles = C.ROLES[:23] + ['verb', 'particle']
    W('| label | Qurʾān train | Qurʾān dev | Qurʾān retired | ḥadīth train | ḥadīth dev | ḥadīth locked |'); W('|---|---|---|---|---|---|---|')
    R = {('q', k): rc(q[k]) for k in q}; R.update({('h', k): rc(h[k]) for k in h}); lk = wall.get('roles', {}).get('locked', {})
    for r in roles:
        if not any(R[x][r] for x in R) and not lk.get(r): continue
        W('| %s | %d | %d | %d | %d | %d | %d |' % (r, R[('q', 'train')][r], R[('q', 'dev')][r], R[('q', 'retired')][r], R[('h', 'train')][r], R[('h', 'dev')][r], lk.get(r, 0)))
    W(''); W('## The rare offices in the model\'s TRAINING data — before → after\n')
    tr = man.get('train_roles', {}); bs = man.get('files', {}).get('train', {}).get('by_source', {})
    W(notes.get('rare_note', '')); W(''); W('| office | before (v371 sources) | + iarab-quran | + iarab-hadith | after |'); W('|---|---|---|---|---|')
    before = notes.get('before_roles', {})
    for r in RARE: a, b = R[('q', 'train')][r], R[('h', 'train')][r]; W('| %s | %s | %d | %d | %s |' % (r, before.get(r, '?'), a, b, (before.get(r, 0) + a + b) if r in before else '?'))
    W(''); W('## Where two books speak of the same Qurʾān word\n')
    if agr:
        W('| books | agree | disagree |'); W('|---|---|---|'); P = collections.defaultdict(dict)
        for x in agr['pairs']: P[' / '.join(x['books'])][x['verdict']] = x['words']
        for k, v in sorted(P.items()): W('| %s | %d | %d |' % (k, v.get('agree', 0), v.get('disagree', 0)))
        a86 = agr.get('with the role corpus (Shamela 86), words both label', {}); W(''); W('With the role corpus already in use (Shamela 86, a 2006 work): the classical label equals its label (or one it offers) on **%d of %d** words both label (%.1f %%).' % (a86.get('agree', 0), a86.get('agree', 0) + a86.get('disagree', 0), 100.0 * a86.get('agree', 0) / max(1, a86.get('agree', 0) + a86.get('disagree', 0))))
        W(''); W('### The disagreements between the classical books — for the teacher (%d words; none of them carries a label)\n' % len(agr['disagreements']))
        for d in agr['disagreements'][:400]: W('- **%d:%d** «%s» in «%s» — %s' % (d['sura'], d['aya'], d['w'], d['verse'][:90], ' · '.join('%s (p. %s): %s — «%s»' % (s['book'], s['page'], s['label'], s['phrase'][:70]) for s in d['statements'])))
    W(''); 
    for sec in ('wall', 'handcheck', 'llm', 'pilot', 'limits'):
        if notes.get(sec): W(notes[sec]); W('')
    (ROOT / 'research/ft-model/data-v372.md').write_text('\n'.join(L) + '\n', encoding='utf-8'); print('card written', len(L), 'lines')
if __name__ == '__main__': main()
