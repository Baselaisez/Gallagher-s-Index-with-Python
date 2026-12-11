#!/usr/bin/env python3
"""tools/eval/roles_dedupe.py — v369-T: mark the verses of the role corpus that the app already holds.

A verse quoted in a story, in a grammar book's examples (the ledgers under content/rules), in a source file under research/sources or in
the DEV test set (content/eval/typed_sentences.jsonl) is not «a sentence in no story»: it gets `"inapp": true` in roles_{train,dev}.jsonl
and roles_retired369.jsonl (the locked set of v369-T, retired 2026-12-11 — v371-R), and tools/eval_roles.js leaves it out of the tests.
The FRESH locked set (content/eval/locked_roles371.jsonl) is NOT touched by this script: its builder (tools/eval/roles371_build.py)
made the same comparison once, by machine, before the file was written. The comparison is on the letters' skeleton
(marks stripped, hamza seats and alif folded away, ى = ي, ة = ه), so the edition's rasm («السَّماواتِ», «الرَّحْمنِ») meets the app's spelling.
Prints counts only."""
import re, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
def sk(x):
    x = re.sub('[ً-ْٰـۖ-ۭٓ-ٕ]', '', x)
    x = re.sub('[أإآٱءؤئ]', 'ا', x).replace('ى', 'ي').replace('ة', 'ه')
    return re.sub('[^ء-ي]', '', x).replace('ا', '')
hay = []
for base, pats in ((ROOT / 'content', ('samples/**/*.json', 'rules/**/*.json', 'eval/typed_sentences.jsonl')), (ROOT / 'research' / 'sources', ('*.txt', '*.json'))):
    for pat in pats:
        for f in base.glob(pat):
            try: hay.append(sk(f.read_text(encoding='utf-8', errors='replace')))
            except Exception: pass
HAY = '\u0001'.join(hay); print('app text skeleton:', len(HAY), 'letters in', len(hay), 'files')
for name in ('roles_train.jsonl', 'roles_dev.jsonl', 'roles_retired369.jsonl'):
    p = ROOT / 'content/eval' / name; rows = [json.loads(l) for l in p.read_text(encoding='utf-8').split('\n') if l]; n = 0
    for r in rows:
        s = sk(r['text']); r.pop('inapp', None)
        if len(s) >= 10 and s in HAY: r['inapp'] = True; n += 1
    p.write_text(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in rows), encoding='utf-8')
    t = [r for r in rows if 4 <= r['n'] <= 25]
    print(name, 'verses', len(rows), 'in the app', n, '· of 4–25 words', len(t), 'in the app', sum(1 for r in t if r.get('inapp')), '→ test verses', sum(1 for r in t if not r.get('inapp')))
