#!/usr/bin/env python3
"""Which checks of the smoke suite can a change reach? (v377-SUI) — for a worker's SHORT gate; it never replaces the whole suite before a release.

    python3 tools/smoke_affected.py [BASE]        # the working tree against BASE (default HEAD); prints the checks and a SMOKE_ONLY for them
    python3 tools/smoke_affected.py --record LOGS # write tools/smoke_touch/map.json from a run made with SMOKE_TOUCH=LOGS (below)
    python3 tools/smoke_affected.py --selftest

It answers from a RECORD, not from a guess: tools/smoke_touch/ notes, check by check, every file the suite's process and its python and node
children open or list. It says «unknown: run all» (exit 3) whenever the record cannot settle it, and that is most of the time for this project's
usual change: the built page (prototype/reader.html) and whatever the build reads stand under every check, and which of the page's engines a check
leans on cannot be read off a run — a later check gets from a memo what an earlier one computed. Named with the rest, always: a check that is not
in the record, whose own text changed since, or that ran a tool which changed since. A changed check drives the page the checks after it share, so
its whole block is named. The locked checks are never named.

The record: SMOKE_TOUCH=DIR NODE_OPTIONS="--require $PWD/tools/smoke_touch/touch.js" python3 tools/smoke_shards.py --logs DIR/logs, on a clean tree.
"""
import hashlib, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__)); APP = os.path.dirname(HERE)
MAP = os.path.join(HERE, 'smoke_touch', 'map.json'); SUITE = 'tools/smoke_test.js'; CFG = 'tools/smoke_shards.json'
LOCKED = ('v369-vowel', 'v371-R roles', 'v372-H roles')
ALL = ('prototype/reader.html', 'tools/shelf377.js', 'tools/smoke_shards.py', CFG, 'tools/smoke_touch/touch.js', 'tools/smoke_touch/sitecustomize.py')
H = lambda t: hashlib.sha256(t.encode()).hexdigest()[:12]


def checks(src):
    """([(name, text)], everything outside the checks) of the suite's source; a check ends at the first line «});» of its own indent."""
    L = src.split('\n'); out, rest, i = [], [], 0
    while i < len(L):
        m = re.match(r"""(\s*)await check\((['"`])((?:\\.|(?!\2).)*)\2""", L[i])
        if not m: rest.append(L[i]); i += 1; continue
        j = i
        if not re.search(r'\}\);\s*(?:/[/*].*)?$', L[i]) or not re.match(r'\s*await check\(|\s*(//.*|/\*.*)?$', L[i + 1] if i + 1 < len(L) else ''):
            while j < len(L) and not re.match(re.escape(m[1]) + r'\}\);?\s*(?:/[/*].*)?$', L[j]): j += 1
        if j >= len(L): raise SystemExit('unknown: run all — a check in %s has no end the tool can see: %s' % (SUITE, m[3][:60]))
        name = re.sub(r'\\(u\{([0-9a-fA-F]+)\}|u([0-9a-fA-F]{4})|n|.)', lambda k: chr(int(k[2] or k[3], 16)) if k[2] or k[3] else '\n' if k[1] == 'n' else k[1], m[3])
        out.append((name, '\n'.join(L[i:j + 1]))); i = j + 1
    return out, '\n'.join(l for l in rest if l.strip() and not re.match(r'\s*//', l))


def norm(p):   # a compiled module stands for its source
    m = re.match(r'(.*)__pycache__/([^./]+)\.[^/]*pyc$', p); return m[1] + m[2] + '.py' if m else p


def git(*a): return subprocess.run(['git', *a], cwd=APP, capture_output=True, text=True, check=True).stdout


def record(d):
    sets, files = {}, {}
    for f in sorted(os.listdir(d)):
        if not f.endswith('.jsonl'): continue
        for ln in open(os.path.join(d, f), encoding='utf8'):
            r = json.loads(ln); sets.setdefault(r['name'], set()).update(map(norm, r['files']))
    src = open(os.path.join(APP, SUITE), encoding='utf8').read(); C, rest = checks(src); names = [n for n, _ in C]
    for n in [n for n in names if '${' in n]:   # one check in the source, several lines in the log (a loop over the books)
        for q in [q for q in sets if re.match('.*?'.join(map(re.escape, re.split(r'\$\{[^}]*\}', n))) + '$', q, re.S)]: sets.setdefault(n, set()).update(sets.pop(q))
    miss = [n for n in names if n not in sets and not n.startswith(LOCKED)]
    if miss: sys.exit('the run is not whole: %d checks have no line — %s' % (len(miss), miss[0][:80]))
    b = subprocess.run([sys.executable, 'tools/build_prototype.py'], cwd=APP, capture_output=True, text=True, env=dict(os.environ, SMOKE_TOUCH_KIDS=os.path.join(d, 'build.kids'), PYTHONPATH=os.path.join(HERE, 'smoke_touch')))
    if b.returncode: sys.exit('the build failed: ' + b.stderr[-300:])
    build = sorted({norm(os.path.relpath(p.rstrip('/'), APP)) + ('/' if p.endswith('/') else '') for p in open(os.path.join(d, 'build.kids')).read().split('\n') if p.startswith(APP + '/')} - {'prototype/reader.html', 'prototype/'})
    for k, n in enumerate(names):
        for f in sets.get(n, ()): files.setdefault(f, []).append(k)
    tools = {f: H(open(os.path.join(APP, f), encoding='utf8').read()) for f in set(files) | set(build) if re.search(r'\.(py|js)$', f) and f != SUITE and os.path.isfile(os.path.join(APP, f)) and 'sources/' not in f}
    uniq = {}; F = {f: uniq.setdefault(json.dumps(v), len(uniq)) for f, v in sorted(files.items())}
    json.dump({'commit': git('rev-parse', '--short', 'HEAD').strip(), 'names': names, 'text': [H(t) for _, t in C], 'rest': H(rest), 'build': build, 'tools': tools, 'sets': [json.loads(x) for x in uniq], 'files': F},
              open(MAP, 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':'))
    print('recorded %d checks, %d paths, %d the build reads → %s (%d KB)' % (len(names), len(F), len(build), MAP, os.path.getsize(MAP) // 1024))


def answer(M, changed, suite, cuts, now):
    """→ (None, why) = unknown, or (names in the suite's order, {name: why}). changed: {path: 'A' | 'M' | 'D'}; now(path) → text or None."""
    C, rest = checks(suite); names = [n for n, _ in C]; old = dict(zip(M['names'], M['text'])); why = {}
    if len(set(names)) != len(names): return None, 'two checks have one name'
    if H(rest) != M['rest']: return None, 'the suite\'s code outside its checks changed since the record (%s): a helper every check may use' % M['commit']
    add = lambda n, w: why.setdefault(n, w) if n in pos and not n.startswith(LOCKED) else None
    pos = {n: k for k, n in enumerate(names)}
    at = lambda f: [M['names'][k] for k in M['sets'][M['files'][f]]] if f in M['files'] else []
    for p in sorted(changed):
        if p == SUITE: continue
        if p in ALL: return None, p + ' stands under every check'
        if p in M['build'] or any(p.startswith(b) for b in M['build'] if b.endswith('/') and b.count('/') > 1) and changed[p] != 'M': return None, 'the build reads %s: the page changes with it' % p
        if p.startswith('tools/smoke_touch/'): continue
        hit = at(p)
        if changed[p] != 'M':   # new or gone: also whoever lists its folder, and nobody may probe for it unseen
            hit = hit + at(os.path.dirname(p) + '/')
            if not hit:
                base = os.path.basename(p)
                for t in [SUITE] + sorted(M['tools']):
                    if base in ((suite if t == SUITE else now(t)) or ''): return None, '%s is new or gone, and %s names it' % (p, t)
        if len(set(hit)) == len(M['names']): return None, p + ' was read before every check'
        for n in hit: add(n, 'reads ' + p)
    for t, h in M['tools'].items():   # a tool that moved since the record may read other files today
        x = now(t)
        if x is None or H(x) != h:
            if t in M['build']: return None, 'the build\'s %s changed since the record' % t
            for n in at(t): add(n, 'runs %s, changed since the record' % t)
    starts = [0] + [next((k for k, n in enumerate(names) if n.startswith(c)), None) for c in cuts] + [len(names)]
    if None in starts: return None, 'a cut in %s names no check' % CFG
    for k, (n, t) in enumerate(C):
        if old.get(n) != H(t) and not n.startswith(LOCKED):
            add(n, 'its own text changed since the record'); e = min(s for s in starts if s > k)
            for m in names[k + 1:e]: add(m, 'shares the page after «%s»' % n[:50])
    for n in M['names']:
        if n not in pos: return None, 'the check «%s» is gone or renamed' % n[:60]
    return sorted(why, key=pos.get), why


def only(sel, names):
    out = []
    for n in sel:
        n = n.split('${')[0]; L = 14
        while L < len(n) and sum(1 for x in names if x.startswith(n[:L])) > 1: L += 1
        out.append(re.sub(r"[.*+?^${}()|\[\]\\/]", r'\\\g<0>', n[:L]).replace("'", '.'))
    return '^(' + '|'.join(out) + ')'


def selftest():
    S = "x();\n  await check('a one', async () => {\n    f();\n  });\n  await check('b it\\'s', async () => { g(); });\n  await check('c', async () => {\n    h();\n  });\n  await check('v369-vowel', async () => {\n    q();\n  });\n"
    C, rest = checks(S); assert [n for n, _ in C] == ['a one', "b it's", 'c', 'v369-vowel'] and rest == 'x();', (C, rest)
    M = {'commit': 'z', 'names': [n for n, _ in C], 'text': [H(t) for _, t in C], 'rest': H(rest), 'build': ['content/s.json', 'tools/build_prototype.py', 'content/samples/'], 'tools': {'tools/t.py': H('T')},
         'sets': [[0], [1, 2], [0, 1, 2, 3]], 'files': {'research/r.txt': 0, 'tools/t.py': 1, 'content/eval/': 1, 'x.md': 2}}
    now = lambda p: 'T'; A = lambda ch, s=S, n=now, cuts=['c']: answer(M, ch, s, cuts, n)[0]
    assert A({}) == [] and A({'research/r.txt': 'M'}) == ['a one'] and A({'research/none.txt': 'M'}) == []
    assert A({'prototype/reader.html': 'M'}) is None and A({'content/s.json': 'M'}) is None and A({'content/samples/n/s.json': 'A'}) is None and A({'x.md': 'M'}) is None
    assert A({'content/eval/new.jsonl': 'A'}) == ["b it's", 'c'] and A({'one': 'A'}) is None and A({'zzz.q': 'A'}) == []
    assert A({}, n=lambda p: 'U') == ["b it's", 'c']                                    # a tool changed since the record
    assert A({SUITE: 'M'}, S.replace('f();', 'f(1);')) == ['a one', "b it's"] and A({SUITE: 'M'}, S.replace('x();', 'y();')) is None   # its block, up to the cut
    assert A({SUITE: 'M'}, S.replace('q();', 'q(1);')) == [] and A({SUITE: 'M'}, S.replace("'c'", "'d'")) is None
    assert re.match(only(["b it's"], M['names']), "b it's"); print('selftest: 15 answers as they must be')


def main():
    a = sys.argv[1:]
    if '--selftest' in a: return selftest()
    if '--record' in a: return record(a[a.index('--record') + 1])
    try: M = json.load(open(MAP, encoding='utf8'))
    except OSError: print('unknown: run all — no record (%s)' % MAP); return 3
    base = a[0] if a else 'HEAD'; ch = {}; top = git('rev-parse', '--show-prefix').strip()
    for ln in git('diff', '--name-status', '--no-renames', '--relative', base).split('\n') + ['A\t' + p for p in git('ls-files', '-o', '--exclude-standard').split('\n') if p]:
        if '\t' in ln: ch[ln.split('\t')[-1]] = ln[0]
    rd = lambda p: open(os.path.join(APP, p), encoding='utf8').read() if os.path.isfile(os.path.join(APP, p)) else None
    # the record may be older than BASE: what moved between them counts too
    for ln in git('diff', '--name-status', '--no-renames', '--relative', M['commit']).split('\n'):
        if '\t' in ln: ch.setdefault(ln.split('\t')[-1], ln[0])
    suite = rd(SUITE); sel, why = answer(M, ch, suite, json.loads(rd(CFG))['cuts'], rd)
    if sel is None: print('unknown: run all — ' + why); return 3
    print('%d changed files, record %s: %d of %d checks can be reached' % (len(ch), M['commit'], len(sel), len(M['names'])))
    for n in sel: print('  %s   ← %s' % (n[:90], why[n]))
    if sel: print("SMOKE_ONLY='%s'" % only(sel, M['names']))
    print('This is a short gate. Before a release the whole suite runs.')
    return 0


if __name__ == '__main__': sys.exit(main())
