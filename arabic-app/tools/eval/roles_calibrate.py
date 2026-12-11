#!/usr/bin/env python3
"""tools/eval/roles_calibrate.py seat|cal <rows.jsonl …> [--apply] [--out FILE] — v369-T: the two small tables of the block «v369-roles».

Input: the per-word rows that `node tools/eval_roles.js --split train --keys --rows OUT.jsonl` writes (TRAIN sūras only — the script
refuses a rows file that holds a dev or retired verse unless --allow-dev is given for the dev side; a row of the retired tier — the
17 sūras that were LOCKED until 2026-12-11, v371-R — is always refused: the tables are calibrated on TRAIN only).

  seat  →  Nahw369.SEAT: for a built word whose line names no office — «kind of word | what stands before | what stands after» → the offices
           the iʿrāb book gives a word in that seat, with their shares («mubtada:91,khabar:6»). Cells of ≥ 12 words; a back-off «kind | before».
  cal   →  Yaqin369.CAL: the certainty table — «typed with vowels or bare | the office the line names | the vowelling engine's rule | the kind
           of built word | the ending written or not (bare: the vowelling half's tier) | what stands before» (and three back-offs) →
           tier;alternatives (a verb counts as right only when its class, tense / voice and — imperfect — its mood are the book's). certain = the line's office is the book's in ≥ 98.5 % of ≥ 80 words of the cell (≥ 99.5 % for «a verb» / «a particle» of a sentence
           typed bare — thresholds chosen on the DEV sūras: looser ones fell under 98 % there); likely ≥ 80 % (≥ 12 words);
           open below. The alternatives are the book's other offices in the cell (≥ 5 %), with their shares.
With --apply the table is written into prototype/reader.html (the line `static SEAT = {…};` / `CAL: {…},` of the block); else to --out or stdout.
Re-run both after any change of the vowelling engine or of Murib (the cells are what the page prints): seat first, rebuild nothing, then cal.
"""
import sys, json, re, collections, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
what = sys.argv[1]; files = [a for a in sys.argv[2:] if not a.startswith('--') and a != (sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else None)]
SPLIT = json.loads((ROOT / 'content/eval/roles_split.json').read_text(encoding='utf-8'))
OKS = {'train'} | ({'dev'} if '--allow-dev' in sys.argv else set())
SAME = {'khabarKana': 'khabar', 'khabarInna': 'khabar'}
PCB = 0.995
MINN, MINC, PC, PL = 12, int((sys.argv[sys.argv.index('--minc') + 1]) if '--minc' in sys.argv else 80), float((sys.argv[sys.argv.index('--pc') + 1]) if '--pc' in sys.argv else 0.985), 0.80
rows = []
for f in files:
    for l in open(f, encoding='utf-8'):
        o = json.loads(l); su = o['id'].split(':')[1]
        if SPLIT['suras'][su]['split'] not in OKS: sys.exit('refused: %s holds a verse of the %s split' % (f, SPLIT['suras'][su]['split']))
        for w in o.get('w', []):
            if w.get('yk') or w.get('sk'): w['mode'] = o['mode']; rows.append(w)
print('rows with a cell:', len(rows), file=sys.stderr)

def write(name, table, pat, fmt):
    js = json.dumps(table, ensure_ascii=False, separators=(',', ':'), sort_keys=True)
    if '--apply' in sys.argv:
        p = ROOT / 'prototype/reader.html'; L = p.read_text(encoding='utf-8').split('\n'); hit = [i for i, l in enumerate(L) if l.startswith(pat) and len(l) < 400000]
        assert len(hit) == 1, (pat, len(hit)); L[hit[0]] = fmt % js; p.write_text('\n'.join(L), encoding='utf-8'); print('applied', name, len(table), 'cells', len(js), 'bytes → reader.html line', hit[0] + 1, file=sys.stderr)
    elif '--out' in sys.argv: open(sys.argv[sys.argv.index('--out') + 1], 'w', encoding='utf-8').write(js); print(name, len(table), 'cells', len(js), 'bytes', file=sys.stderr)
    else: print(js)

if what == 'seat':
    C = collections.defaultdict(collections.Counter)
    for w in rows:
        if w.get('gc') != 'noun' or not w.get('sk') or w.get('a') or w.get('v') == 'right': continue   # a built word the line gave no office (and the gold has one)
        full = w['sk']; C[full][w['g']] += 1; C['|'.join(full.split('|')[:2])][w['g']] += 1
    T = {}
    for k, c in C.items():
        n = sum(c.values())
        if n < MINN: continue
        T[k] = ','.join('%s:%d' % (r, round(100 * x / n)) for r, x in c.most_common(4) if x / n >= 0.06)
    write('SEAT', T, '  static SEAT = ', '  static SEAT = %s;')
elif what == 'cal':
    def levels(yk): q = yk.split('|'); return [yk, '|'.join(q[:5]), '|'.join(q[:3]), '|'.join(q[:2])]
    N = collections.Counter(); R = collections.Counter(); G = collections.defaultdict(collections.Counter)
    for w in rows:
        if not w.get('yk'): continue
        if w['gc'] == 'noun': ok = w['v'] in ('right', 'bookalt'); gold = w['g']
        else: ok = w['gc'] == w['ac'] and w.get('sub', 1) != 0 and w.get('mood', 1) == 1; gold = w['gc']   # a verb's card also states its tense / voice and (imperfect) its mood: «certain» must hold for what the card says
        for k in levels(w['yk']): N[k] += 1; R[k] += ok; G[k][gold] += 1
    def cell(k):
        n = N[k]; p = R[k] / n; a = k.split('|')[1]; app = re.sub(r'[?+]', '', a)
        t = 'c' if n >= MINC and p >= (PCB if k[0] == 'b' and app in ('verb', 'particle') else PC) else 'l' if p >= PL else 'o'   # typed bare, «a verb» / «a particle» is the reading most often wrong about a noun: its cell must hold 99.5 %
        alts = [(r, x) for r, x in G[k].most_common(5) if r != app and SAME.get(r, r) != SAME.get(app, app) and x / n >= 0.05][:3]
        return t + (';' + ','.join('%s:%d' % (r, round(100 * x / n)) for r, x in alts) if alts and t != 'c' else '')
    T = {}
    for k in sorted(N, key=lambda k: k.count('|')):          # parents first; a child is kept only when it says something else than the cell it would fall back to
        if N[k] < MINN: continue
        c = cell(k); q = k.split('|'); par = None
        for m in ([5, 3, 2] if len(q) == 6 else [3, 2] if len(q) == 5 else [2] if len(q) == 3 else []):
            pk = '|'.join(q[:m])
            if pk in T: par = T[pk]; break
        alt = lambda x: set(a.split(':')[0] for a in x.split(';')[1].split(',')) if ';' in x else set()
        if par is None or par.split(';')[0] != c.split(';')[0] or (c.split(';')[0] != 'c' and len(q) <= 3) or (c.split(';')[0] != 'c' and alt(c) != alt(par)): T[k] = c   # (a child that offers other readings than its parent is kept too)
    write('CAL', T, '  CAL: ', '  CAL: %s,')
    cert = [k for k, v in T.items() if v.startswith('c')]; print('cells', len(T), 'certain cells', len(cert), file=sys.stderr)
else: sys.exit('seat | cal')
