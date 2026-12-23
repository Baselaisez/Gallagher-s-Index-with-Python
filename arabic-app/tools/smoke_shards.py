#!/usr/bin/env python3
"""The smoke suite in parallel shards, then its speed checks alone (v371-T, 2026-12-10).

    python3 tools/smoke_shards.py              # 4 shards in parallel (no speed checks), then the speed pass, serial
    python3 tools/smoke_shards.py --no-speed   # the shards only
    python3 tools/smoke_shards.py --speed-only # the speed pass only
    python3 tools/smoke_shards.py --cuts-from LOG [--write]   # propose (or write) balanced cuts from a SMOKE_TIMES=1 serial log

Each shard is `node tools/smoke_test.js` with SMOKE_SHARD=i/n and SMOKE_SPEED=skip: its own browser, its own TMPDIR, the i-th
contiguous block of checks (tools/smoke_shards.json names the first check of blocks 2..n). The checks in `every` run in every
process (the main page's «no JS errors on page»): merged, they pass only if they pass everywhere. The speed checks (`speed`:
a check that times the page) run after the shards in one process, alone — four browsers on four cores make a timing meaningless.

The merge prints one PASS / FAIL line per check in the suite's own order (the serial run's lines), and fails when a check ran
in no process or in two, when the processes disagree on the suite's size, or when a cut was not found (a renamed check: fix the
cut). Exit 0 only when every check passed. The logs stay in --logs DIR (default: a fresh folder in $TMPDIR, printed).

Why the cuts are where they are: a check may lean on what an earlier check left on the main page (the deck, a setting, an open
story). A block starts on a fresh page, so a cut is placed only where the block's first check stands on its own — proven by a
run of the shards against one serial run, check for check (CLAUDE.md, «v371-T — the suite in shards»).
"""
import json, os, re, subprocess, sys, tempfile, time, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.dirname(HERE)
CFG = os.path.join(HERE, 'smoke_shards.json')


def parse(log):
    """[(ordinal, 'PASS'|'FAIL', line)] from a log with ORD371 lines; plus the SHARD371 summary line."""
    out, last, summ = [], None, None
    for ln in open(log, encoding='utf8', errors='replace'):
        ln = ln.rstrip('\n')
        if ln.startswith('PASS ') or ln.startswith('FAIL '):
            last = ln
        elif ln.startswith('ORD371 ') and last is not None:
            out.append((int(ln.split()[1]), last[:4], last)); last = None
        elif ln.startswith('SHARD371 '):
            summ = ln
    return out, summ


def run(args, env_extra, log, tmp):
    env = dict(os.environ, TMPDIR=tmp, **env_extra)
    return subprocess.Popen(['node', os.path.join(HERE, 'smoke_test.js')] + args, cwd=APP, env=env,
                            stdout=open(log, 'w'), stderr=subprocess.STDOUT)


def cuts_from(log, n, write):
    """Balanced cuts from a serial SMOKE_TIMES log: equal time of the non-speed checks per block."""
    cfg = json.load(open(CFG, encoding='utf8'))
    names, times, last = [], [], None
    if os.path.isdir(log):   # (v377-SUI) the --logs folder of a sharded SMOKE_TIMES=1 run: its lines put back in the suite's order
        rows = {}
        for f in sorted(os.listdir(log)):
            if not re.match(r'(shard\d+|speed)\.log$', f): continue
            ln0 = o = None
            for ln in open(os.path.join(log, f), encoding='utf8', errors='replace'):
                if ln.startswith(('PASS ', 'FAIL ')): ln0 = ln
                elif ln.startswith('ORD371 '): o = int(ln.split()[1])
                elif ln.startswith('TIME ') and ln0: rows[o] = [ln0, ln]; ln0 = None
        lines = [x for o in sorted(rows) for x in rows[o]]
    else: lines = open(log, encoding='utf8', errors='replace')
    for ln in lines:
        if ln.startswith('PASS ') or ln.startswith('FAIL '):
            if last is not None: times.append(0)
            last = ln[5:].rstrip('\n'); names.append(last.split(' — ')[0] if ln.startswith('FAIL ') else last)
        elif ln.startswith('TIME ') and last is not None:
            times.append(int(ln.split()[1])); last = None
    if last is not None: times.append(0)
    speed = [any(nm.startswith(p) for p in cfg['speed']) for nm in names]
    tot = sum(t for t, s in zip(times, speed) if not s)
    cuts, acc, k = [], 0, 1
    for i, (nm, t, s) in enumerate(zip(names, times, speed)):
        if k < n and acc >= tot * k / n and not s:
            pre = nm[:90]
            if sum(1 for x in names if x.startswith(pre)) != 1: pre = nm
            cuts.append(pre); k += 1
        if not s: acc += t
    print(json.dumps(cuts, ensure_ascii=False, indent=1))
    print('blocks (s):', end=' ')
    acc, k, b = 0, 0, []
    for nm, t, s in zip(names, times, speed):
        if k < len(cuts) and nm.startswith(cuts[k]): b.append(acc); acc = 0; k += 1
        if not s: acc += t
    b.append(acc); print([round(x / 1000) for x in b], 'speed pass', round(sum(t for t, s in zip(times, speed) if s) / 1000))
    if write:
        cfg['cuts'] = cuts; cfg['secs'] = [round(x / 1000) for x in b]; json.dump(cfg, open(CFG, 'w', encoding='utf8'), ensure_ascii=False, indent=1); print('written', CFG)


def main():
    a = sys.argv[1:]
    if '--cuts-from' in a:
        cfg = json.load(open(CFG, encoding='utf8'))
        return cuts_from(a[a.index('--cuts-from') + 1], int(a[a.index('--blocks') + 1]) if '--blocks' in a else len(cfg['cuts']) + 1, '--write' in a)
    cfg = json.load(open(CFG, encoding='utf8'))
    n = len(cfg['cuts']) + 1
    # (v377-SUI) more blocks than processes: W run at once, the longest first (cfg «secs»), the next one starts where one ends — a block that is
    # slower than expected no longer keeps three idle cores waiting. SMOKE_WORKERS / --workers N changes W (default 4, one a core).
    W = int(a[a.index('--workers') + 1] if '--workers' in a else os.environ.get('SMOKE_WORKERS') or 4)
    logs = a[a.index('--logs') + 1] if '--logs' in a else tempfile.mkdtemp(prefix='smoke-shards-')
    os.makedirs(logs, exist_ok=True)
    tmproot = tempfile.mkdtemp(prefix='qs371-', dir='/tmp' if os.path.isdir('/tmp') else None)   # short: chrome refuses a long socket path
    procs, walls, rc = [], {}, 0
    split = {'QISSA_SPLIT_CACHE': os.path.join(tmproot, 'split')}   # (v377-SUI) the reader is split once for all processes (tools/pubsplit.py)
    try:
        t0 = time.time(); took, done_at = {}, {}
        if '--speed-only' not in a:
            secs = cfg.get('secs') or []; todo = sorted(range(1, n + 1), key=lambda i: -(secs[i - 1] if i <= len(secs) else 0)); live = []
            while todo or live:
                while todo and len(live) < W:
                    i = todo.pop(0); tmp = os.path.join(tmproot, 's%d' % i); os.makedirs(tmp); log = os.path.join(logs, 'shard%d.log' % i)
                    live.append((i, log, tmp, time.time(), run([], {'SMOKE_SHARD': '%d/%d' % (i, n), 'SMOKE_SPEED': 'skip', **split}, log, tmp)))
                time.sleep(0.2)
                for x in [x for x in live if x[4].poll() is not None]:
                    live.remove(x); i, log, tmp, t1, p = x; took[i] = time.time() - t1; done_at[i] = time.time() - t0
                    procs.append(('shard %d/%d' % (i, n), log, p)); shutil.rmtree(tmp, ignore_errors=True)
            walls['shards'] = time.time() - t0
        if '--no-speed' not in a:
            t1 = time.time(); tmp = os.path.join(tmproot, 'speed'); os.makedirs(tmp)
            log = os.path.join(logs, 'speed.log'); p = run([], {'SMOKE_SPEED': 'only', **split}, log, tmp); p.wait()
            procs.append(('speed pass', log, p)); walls['speed pass'] = time.time() - t1
    finally:
        shutil.rmtree(tmproot, ignore_errors=True)
    res, sizes, errs = {}, set(), []
    for lbl, log, p in procs:
        rows, summ = parse(log)
        if not summ:
            errs.append('%s did not finish (exit %s) — see %s' % (lbl, p.returncode, log)); continue
        m = re.search(r'ran (\d+) of (\d+) checks; block (\d+) reached', summ)
        sizes.add(int(m.group(2)))
        if lbl.startswith('shard') and int(m.group(3)) != n:
            errs.append('%s reached block %s of %d: a cut in tools/smoke_shards.json names no check (renamed?)' % (lbl, m.group(3), n))
        if int(m.group(1)) != len(rows): errs.append('%s ran %s checks but printed %d results' % (lbl, m.group(1), len(rows)))
        for o, v, ln in rows: res.setdefault(o, []).append((lbl, v, ln))
    if len(sizes) > 1: errs.append('the processes disagree on the suite size: %s' % sorted(sizes))
    N = max(sizes) if sizes else 0
    full = '--no-speed' not in a and '--speed-only' not in a
    npass = nfail = 0
    merged = open(os.path.join(logs, 'merged.log'), 'w', encoding='utf8')
    for o in range(1, N + 1):
        rs = res.get(o, [])
        if not rs:
            if full: errs.append('check %d ran in no process' % o)
            continue
        every = len(rs) > 1
        if every and not any(ln.split(' — ')[0][5:].startswith(tuple(cfg['every'])) for _, _, ln in rs):
            errs.append('check %d ran in %s' % (o, ', '.join(l for l, _, _ in rs)))
        bad = [(l, ln) for l, v, ln in rs if v == 'FAIL']
        line = (bad[0][1] + ('  [' + ', '.join(l for l, _ in bad) + ']' if every else '')) if bad else rs[0][2]
        if bad: nfail += 1
        else: npass += 1
        print(line); merged.write(line + '\n')
    for e in errs: print('ERROR', e); merged.write('ERROR ' + e + '\n')
    w = ', '.join('%s %.0f s' % kv for kv in walls.items())
    if took: print('blocks (s, ended at): ' + ', '.join('%d %.0f @%.0f' % (i, took[i], done_at[i]) for i in sorted(took)))
    summary = 'smoke_shards: %d checks — %d pass, %d fail%s · %s · logs %s' % (npass + nfail, npass, nfail, ' · %d ERRORS' % len(errs) if errs else '', w, logs)
    print(summary); merged.write(summary + '\n'); merged.close()
    return 1 if (nfail or errs) else 0


if __name__ == '__main__':
    sys.exit(main())
