#!/usr/bin/env python3
"""The smoke suite in parallel shards, then its speed checks alone (v371-T, 2026-12-10).

    python3 tools/smoke_shards.py              # 4 shards in parallel (no speed checks), then the speed pass, serial
    python3 tools/smoke_shards.py --no-speed   # the shards only
    python3 tools/smoke_shards.py --speed-only # the speed pass only
    python3 tools/smoke_shards.py --cuts-from LOG [--blocks N] [--write]   # propose (or write) balanced cuts from a SMOKE_TIMES=1 log (serial, or the --logs folder)
    python3 tools/smoke_shards.py --learn DIR  # a finished run's own seconds and memory peaks per block into the config

(v377-SUI) There are more blocks than processes: SMOKE_WORKERS / --workers (4) run at once, the longest first, and the next starts where one
ends; together they stay under SMOKE_MEM MB (6000). CLAUDE.md «v377-SUI».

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


def tree_mb(pids):
    """{pid: MB} of whole process trees, by Pss (a page two processes share is counted once, half in each); None where /proc has none."""
    kids = {}
    try:
        for d in os.listdir('/proc'):
            if d.isdigit():
                try: kids.setdefault(int(open('/proc/%s/stat' % d).read().rsplit(')', 1)[1].split()[1]), []).append(int(d))
                except (OSError, IndexError): pass
    except OSError: return {}
    out = {}
    for p in pids:
        kb, todo = 0, [p]
        while todo:
            q = todo.pop(); todo += kids.get(q, [])
            try: kb += int(re.search(r'^Pss:\s+(\d+)', open('/proc/%d/smaps_rollup' % q).read(), re.M)[1])
            except (OSError, TypeError): pass
        out[p] = kb // 1024
    return out


def ended(lbl, log, p, sec, mb):
    """One line on stdout as a process ends, and whether it died before its first check because its page did not open (the only case that is started again)."""
    rows, summ = parse(log); txt = open(log, encoding='utf8', errors='replace').read(); closed = not summ and not rows and 'page.goto: Timeout' in txt
    bad = sum(1 for _, v, _ in rows if v == 'FAIL')
    print('· %s %s after %.0f s: %d checks, %d FAIL%s%s' % (lbl, 'ended' if summ else 'DIED (exit %s)' % p.returncode, sec, len(rows), bad, ', peak %d MB' % mb if mb else '',
          ' — its page did not open; it is started once more, alone' if closed and not lbl.endswith('again') else ''), flush=True)
    return closed


def learn(d):
    """A finished run's own seconds and peaks per block (logs/blocks.json) into the config: the order and the memory plan of the next run."""
    b = json.load(open(os.path.join(d, 'blocks.json'), encoding='utf8')); cfg = json.load(open(CFG, encoding='utf8'))
    if len(b['secs']) != len(cfg['cuts']) + 1: sys.exit('the run had %d blocks, the config has %d' % (len(b['secs']), len(cfg['cuts']) + 1))
    cfg['secs'], cfg['mb'] = b['secs'], b['mb']; json.dump(cfg, open(CFG, 'w', encoding='utf8'), ensure_ascii=False, indent=1); print('written', CFG, b)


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
        cfg['cuts'] = cuts; cfg['secs'] = [round(x / 1000) for x in b]; cfg.pop('mb', None); json.dump(cfg, open(CFG, 'w', encoding='utf8'), ensure_ascii=False, indent=1); print('written', CFG)


def main():
    a = sys.argv[1:]
    if '--cuts-from' in a:
        cfg = json.load(open(CFG, encoding='utf8'))
        return cuts_from(a[a.index('--cuts-from') + 1], int(a[a.index('--blocks') + 1]) if '--blocks' in a else len(cfg['cuts']) + 1, '--write' in a)
    if '--learn' in a: return learn(a[a.index('--learn') + 1])
    if not os.environ.get('SMOKE_READER'):   # (v380-SIZE) the page on disk is built first when it is not this tree's; its processes need not ask again
        sys.path.insert(0, HERE); import page_data; page_data.ensure(); os.environ['QISSA_PAGE_OK'] = '1'
    cfg = json.load(open(CFG, encoding='utf8'))
    n = len(cfg['cuts']) + 1
    # (v377-SUI) more blocks than processes: W run at once, the longest first (cfg «secs»), the next one starts where one ends — a block that is
    # slower than expected no longer keeps three idle cores waiting. SMOKE_WORKERS / --workers N changes W (default 4, one a core).
    W = int(a[a.index('--workers') + 1] if '--workers' in a else os.environ.get('SMOKE_WORKERS') or 4)
    # Memory (two gates died of it on 2026-12-23): a block starts only when the blocks under way, each at its known peak (cfg «mb», or what it holds
    # now if that is more), leave room for its own under SMOKE_MEM MB (default 6000) — else it waits, and the longest block that does fit goes first.
    M = int(os.environ.get('SMOKE_MEM') or 6000); mbs = cfg.get('mb') or []; known = lambda i: mbs[i - 1] if i <= len(mbs) else 1500
    logs = a[a.index('--logs') + 1] if '--logs' in a else tempfile.mkdtemp(prefix='smoke-shards-')
    os.makedirs(logs, exist_ok=True)
    tmproot = tempfile.mkdtemp(prefix='qs371-', dir='/tmp' if os.path.isdir('/tmp') else None)   # short: chrome refuses a long socket path
    procs, walls, rc, notes, took, together = [], {}, 0, [], {}, 0
    split = {'QISSA_SPLIT_CACHE': os.path.join(tmproot, 'split')}   # (v377-SUI) the reader is split once for all processes (tools/pubsplit.py)
    try:
        t0 = time.time(); took, done_at, peak, now, together, seen, waited = {}, {}, {}, {}, 0, 0, 0; again = []
        if '--speed-only' not in a:
            secs = cfg.get('secs') or []; todo = sorted(range(1, n + 1), key=lambda i: -(secs[i - 1] if i <= len(secs) else 0)); live = []
            while todo or live:
                while todo and len(live) < W:
                    held = sum(max(known(x[0]), now.get(x[0], 0)) for x in live); i = next((i for i in todo if not live or held + known(i) <= M), None)
                    if i is None: waited += 0.2; break
                    todo.remove(i); tmp = os.path.join(tmproot, 's%d' % i); os.makedirs(tmp); log = os.path.join(logs, 'shard%d.log' % i)
                    live.append((i, log, tmp, time.time(), run([], {'SMOKE_SHARD': '%d/%d' % (i, n), 'SMOKE_SPEED': 'skip', **split}, log, tmp)))
                time.sleep(0.2)
                if time.time() - seen > 3:
                    seen = time.time(); mb = tree_mb([x[4].pid for x in live]); now = {x[0]: mb.get(x[4].pid, 0) for x in live}; together = max(together, sum(now.values()))
                    for i, v in now.items(): peak[i] = max(peak.get(i, 0), v)
                for x in [x for x in live if x[4].poll() is not None]:
                    live.remove(x); i, log, tmp, t1, p = x; took[i] = time.time() - t1; done_at[i] = time.time() - t0; lbl = 'shard %d/%d' % (i, n)
                    shutil.rmtree(tmp, ignore_errors=True)
                    if ended(lbl, log, p, took[i], peak.get(i, 0)): again.append((i, log))   # nothing ran in it, nothing is lost: its place is made up for below
                    else: procs.append((lbl, log, p))
            for i, log in again:   # after the others, one at a time, once; the first log stays beside it as shardN.first.log
                lbl = 'shard %d/%d' % (i, n); os.replace(log, log[:-4] + '.first.log'); tmp = os.path.join(tmproot, 'a%d' % i); os.makedirs(tmp); t1 = time.time()
                p = run([], {'SMOKE_SHARD': '%d/%d' % (i, n), 'SMOKE_SPEED': 'skip', **split}, log, tmp)
                while p.poll() is None: time.sleep(1); peak[i] = max(peak.get(i, 0), tree_mb([p.pid]).get(p.pid, 0))
                took[i] = time.time() - t1; done_at[i] = time.time() - t0; ended(lbl + ' again', log, p, took[i], peak[i]); procs.append((lbl, log, p)); notes.append('%s was started twice: the first time its page did not open' % lbl)
            walls['shards'] = time.time() - t0
            json.dump({'secs': [round(took[i]) for i in sorted(took)], 'mb': [peak.get(i, 0) for i in sorted(took)], 'together': together, 'waited': round(waited)}, open(os.path.join(logs, 'blocks.json'), 'w'))
        if '--no-speed' not in a:
            t1 = time.time(); tmp = os.path.join(tmproot, 'speed'); os.makedirs(tmp)
            log = os.path.join(logs, 'speed.log'); p = run([], {'SMOKE_SPEED': 'only', **split}, log, tmp); p.wait()
            if ended('speed pass', log, p, time.time() - t1, 0):
                os.replace(log, log[:-4] + '.first.log'); p = run([], {'SMOKE_SPEED': 'only', **split}, log, tmp); p.wait()
                ended('speed pass again', log, p, time.time() - t1, 0); notes.append('the speed pass was started twice: the first time its page did not open')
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
    for e in notes: print('NOTE', e); merged.write('NOTE ' + e + '\n')
    for e in errs: print('ERROR', e); merged.write('ERROR ' + e + '\n')
    w = ', '.join('%s %.0f s' % kv for kv in walls.items())
    if took: print('blocks (s, ended at): ' + ', '.join('%d %.0f @%.0f' % (i, took[i], done_at[i]) for i in sorted(took)))
    if took and together: print('peak MB: ' + ', '.join('%d %d' % (i, peak.get(i, 0)) for i in sorted(took)) + ' · all together %d (limit %d; a place stood empty %.0f s for it)' % (together, M, waited))
    summary = 'smoke_shards: %d checks — %d pass, %d fail%s · %s · logs %s' % (npass + nfail, npass, nfail, ' · %d ERRORS' % len(errs) if errs else '', w, logs)
    print(summary); merged.write(summary + '\n'); merged.close()
    return 1 if (nfail or errs) else 0


if __name__ == '__main__':
    sys.exit(main())
