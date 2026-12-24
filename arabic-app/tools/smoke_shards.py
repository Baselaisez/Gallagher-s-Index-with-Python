#!/usr/bin/env python3
"""The smoke suite in parallel shards, then its speed checks alone (v371-T, 2026-12-10).

    python3 tools/smoke_shards.py              # 4 shards in parallel (no speed checks), then the speed pass, serial
    python3 tools/smoke_shards.py --no-speed   # the shards only
    python3 tools/smoke_shards.py --speed-only # the speed pass only
    python3 tools/smoke_shards.py --cuts-from LOG [--blocks N] [--write]   # propose (or write) balanced cuts from a SMOKE_TIMES=1 log (serial, or the --logs folder)
    python3 tools/smoke_shards.py --learn DIR  # a finished run's own seconds and memory peaks per block into the config
  on GitHub (v491-SPD, .github/workflows/qissa-ci.yml):
    python3 tools/smoke_shards.py --plan                  # the matrix: `ci_jobs` machines for the blocks and one for the speed pass, as JSON
    python3 tools/smoke_shards.py --job K --logs DIR      # what machine K runs (a block after a block, or the speed pass); no merge
    python3 tools/smoke_shards.py --merge DIR             # the logs of all machines (any folders under DIR) → one verdict per check
    python3 tools/smoke_shards.py --compare A B           # two runs check by check: a --logs folder, a serial log, a GitHub job log
    python3 tools/smoke_shards.py --selftest              # the merge, the plan and the comparison on made-up logs; a second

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


FLAGS = {'--no-speed': 0, '--speed-only': 0, '--write': 0, '--plan': 0, '--selftest': 0, '--cuts-from': 1, '--blocks': 1, '--learn': 1, '--workers': 1, '--logs': 1, '--job': 1, '--merge': 1, '--compare': 2}


def parse(log):
    """[(ordinal, 'PASS'|'FAIL', line)] from a log with ORD371 lines; plus the SHARD371 summary line."""
    out, last, summ = [], None, None
    if not os.path.exists(log): return out, summ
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


def tenths(samples, sec):
    """[(second, MB)] of one block → the most it held in each tenth of its run (a tenth without a sample takes the one before)."""
    out = [0] * 10
    for t, v in samples: k = min(9, int(10 * t / max(sec, .001))); out[k] = max(out[k], v)
    for k in range(1, 10): out[k] = out[k] or out[k - 1]
    return out


def fits(cfg, live, i, M):
    """May block i start beside the blocks under way without all of them ever standing above M MB together? live = [(block, seconds it has run, MB it holds now)].
    (v491-SPD) A block's memory grows as it goes and is given back when it ends, so what counts is every later moment, not the sum of the peaks: each block follows
    its own curve of the last measured run (cfg «curve», ten parts of its seconds), and one that holds more than its curve says is taken to stay that much
    above it. Without a curve its peak (cfg «mb», unknown 1,500) counts from its first second to its last."""
    secs, mbs, curves = cfg.get('secs') or [], cfg.get('mb') or [], cfg.get('curve') or []
    def parts(b, ran, now):
        sec = secs[b - 1] if b <= len(secs) else 600; c = curves[b - 1] if b <= len(curves) else [mbs[b - 1] if b <= len(mbs) else 1500] * 10
        at = lambda t: c[min(9, int(10 * t / max(sec, 1)))]; over = max(0, now - at(ran)) if ran else 0
        return lambda u: at(ran + u) + over if ran + u < max(sec, ran + 1) else 0
    P = [parts(*x) for x in live] + [parts(i, 0, 0)]; end = max([secs[b - 1] if b <= len(secs) else 600 for b, _, _ in live] + [secs[i - 1] if i <= len(secs) else 600])
    return not live or all(sum(p(u) for p in P) <= M for u in range(0, int(end) + 1, 10))


def free_mb():
    try: return int(re.search(r'^MemAvailable:\s+(\d+)', open('/proc/meminfo').read(), re.M)[1]) // 1024
    except (OSError, TypeError): return 0


def learn(d):
    """A finished run's own seconds and peaks per block (logs/blocks.json) into the config: the order and the memory plan of the next run."""
    b = json.load(open(os.path.join(d, 'blocks.json'), encoding='utf8')); cfg = json.load(open(CFG, encoding='utf8'))
    if len(b['secs']) != len(cfg['cuts']) + 1: sys.exit('the run had %d blocks, the config has %d' % (len(b['secs']), len(cfg['cuts']) + 1))
    cfg['secs'], cfg['mb'] = b['secs'], b['mb']; cfg.pop('curve', None); cfg.update({'curve': b['curve']} if b.get('curve') else {}); json.dump(cfg, open(CFG, 'w', encoding='utf8'), ensure_ascii=False, indent=1); print('written', CFG, b)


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
    a = sys.argv[1:]; i = 0
    while i < len(a):   # (v491-SPD) an argument it does not know used to start the whole suite
        if a[i] not in FLAGS: sys.exit('smoke_shards.py: «%s» is no argument of it.\n%s' % (a[i], __doc__.split('\n\n')[1]))
        i += 1 + FLAGS[a[i]]
    if i > len(a): sys.exit('smoke_shards.py: a value is missing behind «%s»' % a[-1])
    if '--selftest' in a: return selftest()
    if '--compare' in a: k = a.index('--compare'); return compare(a[k + 1], a[k + 2])
    if '--plan' in a: print(json.dumps(plan(json.load(open(CFG, encoding='utf8'))), ensure_ascii=False)); return 0
    if '--merge' in a: return merge_dir(json.load(open(CFG, encoding='utf8')), a[a.index('--merge') + 1])
    if '--cuts-from' in a:
        cfg = json.load(open(CFG, encoding='utf8'))
        return cuts_from(a[a.index('--cuts-from') + 1], int(a[a.index('--blocks') + 1]) if '--blocks' in a else len(cfg['cuts']) + 1, '--write' in a)
    if '--learn' in a: return learn(a[a.index('--learn') + 1])
    if not os.environ.get('SMOKE_READER'):   # (v380-SIZE) the page on disk is built first when it is not this tree's; its processes need not ask again
        sys.path.insert(0, HERE); import page_data; page_data.ensure(); os.environ['QISSA_PAGE_OK'] = '1'
    cfg = json.load(open(CFG, encoding='utf8'))
    if '--job' in a: return job(cfg, int(a[a.index('--job') + 1]), a[a.index('--logs') + 1] if '--logs' in a else tempfile.mkdtemp(prefix='smoke-shards-'))
    n = len(cfg['cuts']) + 1
    # (v377-SUI) more blocks than processes: W run at once, the longest first (cfg «secs»), the next one starts where one ends — a block that is
    # slower than expected no longer keeps three idle cores waiting. SMOKE_WORKERS / --workers N changes W (default 4, one a core).
    W = int(a[a.index('--workers') + 1] if '--workers' in a else os.environ.get('SMOKE_WORKERS') or 4)
    # Memory (two gates died of it on 2026-12-23): a block starts only when it and the blocks under way will stay under M MB together to their ends (fits),
    # else it waits, and the longest block that does fit goes first. M is SMOKE_MEM; unset, 6,000, or what the machine has free now less 5,000 for everybody
    # else when that is more, 9,000 at most. (v491-SPD: the runs before held 7,872 MB under a limit of «6,000», because an unknown block counted as 1,500.)
    M = int(os.environ.get('SMOKE_MEM') or max(6000, min(9000, free_mb() - 5000)))
    logs = a[a.index('--logs') + 1] if '--logs' in a else tempfile.mkdtemp(prefix='smoke-shards-')
    os.makedirs(logs, exist_ok=True)
    tmproot = tempfile.mkdtemp(prefix='qs371-', dir='/tmp' if os.path.isdir('/tmp') else None)   # short: chrome refuses a long socket path
    procs, walls, rc, notes, took, together = [], {}, 0, [], {}, 0
    split = {'QISSA_SPLIT_CACHE': os.path.join(tmproot, 'split')}   # (v377-SUI) the reader is split once for all processes (tools/pubsplit.py)
    try:
        t0 = time.time(); took, done_at, peak, now, together, seen, waited, held = {}, {}, {}, {}, 0, 0, 0, {}; again = []
        if '--speed-only' not in a:
            secs = cfg.get('secs') or []; todo = sorted(range(1, n + 1), key=lambda i: -(secs[i - 1] if i <= len(secs) else 0)); live = []
            while todo or live:
                while todo and len(live) < W:
                    i = next((i for i in todo if fits(cfg, [(x[0], time.time() - x[3], now.get(x[0], 0)) for x in live], i, M)), None)
                    if i is None: waited += 0.2; break
                    todo.remove(i); tmp = os.path.join(tmproot, 's%d' % i); os.makedirs(tmp); log = os.path.join(logs, 'shard%d.log' % i)
                    live.append((i, log, tmp, time.time(), run([], {'SMOKE_SHARD': '%d/%d' % (i, n), 'SMOKE_SPEED': 'skip', **split}, log, tmp)))
                time.sleep(0.2)
                if time.time() - seen > 3:
                    seen = time.time(); mb = tree_mb([x[4].pid for x in live]); now = {x[0]: mb.get(x[4].pid, 0) for x in live}; together = max(together, sum(now.values()))
                    for i, v in now.items(): peak[i] = max(peak.get(i, 0), v)
                    for x in live: held.setdefault(x[0], []).append((time.time() - x[3], now[x[0]]))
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
            json.dump({'secs': [round(took[i]) for i in sorted(took)], 'mb': [peak.get(i, 0) for i in sorted(took)], 'curve': [tenths(held.get(i, []), took[i]) for i in sorted(took)], 'together': together, 'waited': round(waited)}, open(os.path.join(logs, 'blocks.json'), 'w'))
        if '--no-speed' not in a:
            t1 = time.time(); tmp = os.path.join(tmproot, 'speed'); os.makedirs(tmp)
            log = os.path.join(logs, 'speed.log'); p = run([], {'SMOKE_SPEED': 'only', **split}, log, tmp); p.wait()
            if ended('speed pass', log, p, time.time() - t1, 0):
                os.replace(log, log[:-4] + '.first.log'); p = run([], {'SMOKE_SPEED': 'only', **split}, log, tmp); p.wait()
                ended('speed pass again', log, p, time.time() - t1, 0); notes.append('the speed pass was started twice: the first time its page did not open')
            procs.append(('speed pass', log, p)); walls['speed pass'] = time.time() - t1
    finally:
        shutil.rmtree(tmproot, ignore_errors=True)
    foot = []
    if took: foot.append('blocks (s, ended at): ' + ', '.join('%d %.0f @%.0f' % (i, took[i], done_at[i]) for i in sorted(took)))
    if took and together: foot.append('peak MB: ' + ', '.join('%d %d' % (i, peak.get(i, 0)) for i in sorted(took)) + ' · all together %d (limit %d; a place stood empty %.0f s for it)' % (together, M, waited))
    return merge(cfg, [(lbl, log, 'exit %s' % p.returncode) for lbl, log, p in procs], logs, notes, '--no-speed' not in a and '--speed-only' not in a, ', '.join('%s %.0f s' % kv for kv in walls.items()), foot)


def merge(cfg, procs, logs, notes, full, walls, foot=()):
    """One line per check from the processes' logs, in the suite's order; 1 when a check failed, ran nowhere or ran twice. procs = [(label, log, how it ended)]."""
    n = len(cfg['cuts']) + 1; res, sizes, errs = {}, set(), []
    for lbl, log, how in procs:
        rows, summ = parse(log)
        if not summ:
            errs.append('%s did not finish (%s) — see %s' % (lbl, how, log)); continue
        m = re.search(r'ran (\d+) of (\d+) checks; block (\d+) reached', summ)
        sizes.add(int(m.group(2)))
        if lbl.startswith('shard') and int(m.group(3)) != n:
            errs.append('%s reached block %s of %d: a cut in tools/smoke_shards.json names no check (renamed?)' % (lbl, m.group(3), n))
        if int(m.group(1)) != len(rows): errs.append('%s ran %s checks but printed %d results' % (lbl, m.group(1), len(rows)))
        for o, v, ln in rows: res.setdefault(o, []).append((lbl, v, ln))
    if len(sizes) > 1: errs.append('the processes disagree on the suite size: %s' % sorted(sizes))
    N = max(sizes) if sizes else 0
    if full and not N: errs.append('no process finished: nothing was tested')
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
    for l in foot: print(l)
    summary = 'smoke_shards: %d checks — %d pass, %d fail%s · %s · logs %s' % (npass + nfail, npass, nfail, ' · %d ERRORS' % len(errs) if errs else '', walls, logs)
    print(summary); merged.write(summary + '\n'); merged.close()
    return 1 if (nfail or errs) else 0


# ---- (v491-SPD) one machine a block, on GitHub. The number of machines stands in ONE place: `ci_jobs` in tools/smoke_shards.json (the speed pass has one
# more, for itself). The repository is public, so minutes cost nothing and every block has its own; were it private again
# (2,000 free minutes a month, a serial run is about 55, and every machine spends one before its first check), set it to 3, or to 1: everything on one
# machine, the speed pass last.
def plan(cfg):
    """[{job, name, blocks, speed}]: the blocks on `ci_jobs` machines, the longest first and each onto the machine with the least to do; then the speed pass."""
    n = len(cfg['cuts']) + 1; secs = cfg.get('ci_secs') or cfg.get('secs') or []; t = lambda i: secs[i - 1] if i <= len(secs) else 0
    jobs = [[] for _ in range(max(1, min(n, int(cfg.get('ci_jobs') or n))))]
    for i in sorted(range(1, n + 1), key=lambda i: (-t(i), i)): min(jobs, key=lambda b: (sum(map(t, b)), len(b))).append(i)
    jobs = sorted(sorted(b) for b in jobs); one = len(jobs) == 1
    out = [{'job': k, 'blocks': b, 'speed': one, 'name': 'block%s %s of %d' % ('s' if len(b) > 1 else '', ', '.join(map(str, b)), n) + (' and the speed pass' if one else '')} for k, b in enumerate(jobs, 1)]
    return out if one else out + [{'job': len(out) + 1, 'blocks': [], 'speed': True, 'name': 'the speed pass'}]


def job(cfg, k, logs):
    """One machine's part of the plan, one process after another; each log and its seconds stay in LOGS for --merge. 1 when a check failed or a process died."""
    n = len(cfg['cuts']) + 1; me = next((x for x in plan(cfg) if x['job'] == k), None)
    if not me: sys.exit('the plan has no machine %d' % k)
    os.makedirs(logs, exist_ok=True); tmproot = tempfile.mkdtemp(prefix='qs371-', dir='/tmp' if os.path.isdir('/tmp') else None); bad = 0
    print('· this machine runs ' + me['name'], flush=True)
    try:
        for name, env, lbl in [('shard%d' % i, {'SMOKE_SHARD': '%d/%d' % (i, n), 'SMOKE_SPEED': 'skip'}, 'shard %d/%d' % (i, n)) for i in me['blocks']] + ([('speed', {'SMOKE_SPEED': 'only'}, 'speed pass')] if me['speed'] else []):
            log = os.path.join(logs, name + '.log'); t0 = time.time()
            for again in ('', ' again'):   # a page that did not open is asked for once more, as in the local runner; no other death is
                tmp = os.path.join(tmproot, name + again.strip()); os.makedirs(tmp); mb = 0; t1 = time.time(); at = []
                p = run([], {**env, 'QISSA_SPLIT_CACHE': os.path.join(tmproot, 'split')}, log, tmp)
                while p.poll() is None:
                    time.sleep(1)
                    if name != 'speed' and time.time() - t1 > 3 * len(at): at.append((time.time() - t1, tree_mb([p.pid]).get(p.pid, 0))); mb = max(mb, at[-1][1])   # nothing runs beside a timing
                shutil.rmtree(tmp, ignore_errors=True)
                if not ended(lbl + again, log, p, time.time() - t1, mb) or again: break
                os.replace(log, log[:-4] + '.first.log')
            json.dump({'label': lbl, 'secs': round(time.time() - t0), 'mb': mb, 'curve': tenths(at, time.time() - t1), 'exit': p.returncode, 'again': bool(again)}, open(os.path.join(logs, name + '.json'), 'w'))
            for ln in open(log, encoding='utf8', errors='replace'):
                if ln.startswith('FAIL '): print(ln.rstrip('\n'), flush=True)
            bad += p.returncode != 0 or not parse(log)[1]
    finally: shutil.rmtree(tmproot, ignore_errors=True)
    return 1 if bad else 0


def merge_dir(cfg, d):
    """--merge DIR: every shard<i>.log and speed.log under DIR. A block without a log, or with two, fails the run: its checks ran nowhere, or twice."""
    n = len(cfg['cuts']) + 1; found = {}
    for r, _, fs in sorted(os.walk(d)):
        for f in fs:
            m = re.match(r'(shard(\d+)|speed)\.log$', f)
            if m: found.setdefault(int(m.group(2) or 0), []).append(os.path.join(r, f))
    procs, notes, secs, mbs, foot = [], [], [0] * n, [0] * n, []; curve = [0] * n
    for i in list(range(1, n + 1)) + [0] + sorted(k for k in found if k > n):
        lbl = 'shard %d/%d' % (i, n) if i else 'speed pass'
        for log in found.get(i) or [None]:
            if not log: procs.append((lbl, 'no log', 'its machine left none')); continue
            j = json.load(open(log[:-4] + '.json')) if os.path.exists(log[:-4] + '.json') else {}
            procs.append((lbl, log, 'exit %s' % j.get('exit', 'unknown')))
            if j.get('again'): notes.append('%s was started twice: the first time its page did not open' % lbl)
            if j and 0 < i <= n: secs[i - 1], mbs[i - 1], curve[i - 1] = j['secs'], j['mb'], j['curve']
            if j: foot.append('%s %d s%s' % (lbl, j['secs'], ', peak %d MB' % j['mb'] if j['mb'] else ''))
    if all(secs): json.dump({'secs': secs, 'mb': mbs, 'curve': curve}, open(os.path.join(d, 'blocks.json'), 'w'))
    return merge(cfg, procs, d, notes, True, 'one machine a part, the longest %d s' % max([0] + [int(re.search(r' (\d+) s', x)[1]) for x in foot]), [' · '.join(foot)] if foot else [])


def verdicts(src):
    """[(name, 'PASS'|'FAIL', line)] of one run, in its order: a --logs folder (its merged.log), a serial run's log, or a GitHub job log (each line after its time)."""
    if os.path.isdir(src): src = os.path.join(src, 'merged.log')
    out = []
    for ln in open(src, encoding='utf-8-sig', errors='replace'):
        ln = re.sub(r'^\d{4}-\d\d-\d\dT[\d:.]+Z ', '', ln.rstrip('\n'))
        if ln.startswith(('PASS ', 'FAIL ')): out.append((ln[5:], ln[:4], ln))
    return out


def compare(a, b):
    """Two runs of one commit, check by check. A FAIL line carries its reason behind the name, so a name is looked up by the passing side's, else by its first 60 letters."""
    A, B = verdicts(a), verdicts(b); out = []
    def pair(X, Y):
        left = {}
        for x in X: left.setdefault(x[0], []).append(x)
        got, rest = [], []
        for y in Y:
            q = left.get(y[0]); (got.append((q.pop(0), y)) if q else rest.append(y))
        over = [x for q in left.values() for x in q]
        for y in rest:
            c = [x for x in over if (y[1] == 'FAIL' and y[0].startswith(x[0])) or (x[1] == 'FAIL' and x[0].startswith(y[0])) or (x[1] == y[1] == 'FAIL' and x[0][:60] == y[0][:60])]
            if c: over.remove(c[0]); got.append((c[0], y))
            else: got.append((None, y))
        return got + [(x, None) for x in over]
    P = pair(A, B)
    for x, y in P:
        if not x: out.append('ONLY IN B  ' + y[2][:200])
        elif not y: out.append('ONLY IN A  ' + x[2][:200])
        elif x[1] != y[1]: out.append('DIFFERS    A %s, B %s: %s' % (x[1], y[1], (x if x[1] == 'FAIL' else y)[2][:300]))
    for l in out: print(l)
    print('smoke_shards --compare: A %d checks (%d fail), B %d (%d fail); %d with the same verdict, %d not' % (len(A), sum(v == 'FAIL' for _, v, _ in A), len(B), sum(v == 'FAIL' for _, v, _ in B), len(P) - len(out), len(out)))
    return 1 if out or not A else 0


def selftest():
    """Made-up logs of a suite of eight checks in three blocks, one of them a speed check, one that every process runs."""
    import contextlib, io
    cfg = {'cuts': ['c3', 'c5'], 'speed': ['c4'], 'every': ['c8'], 'secs': [5, 9, 1], 'ci_jobs': 3}; parts = {'shard1': [1, 2, 8], 'shard2': [3, 8], 'shard3': [5, 6, 7, 8], 'speed': [4, 8]}
    def go(change=None, fail=()):
        d = tempfile.mkdtemp(prefix='shards-selftest-')
        try:
            P = {k: list(v) for k, v in parts.items()}; extra = change(P) if change else None
            for i, (k, v) in enumerate(P.items()):
                os.makedirs(os.path.join(d, 'm%d' % i)); body = ''.join('%s c%d%s\nORD371 %d\n' % (('FAIL', x, ' — why', x) if (k, x) in fail else ('PASS', x, '', x)) for x in v)
                open(os.path.join(d, 'm%d' % i, k + '.log'), 'w').write(body + ('' if extra == ('cut', k) else 'SHARD371 x ran %d of %d checks; block %d reached\n' % (len(v), 9 if extra == ('size', k) else 8, 2 if extra == ('name', k) else 3)))
                if extra == ('two', k): os.makedirs(os.path.join(d, 'again')); shutil.copy(os.path.join(d, 'm%d' % i, k + '.log'), os.path.join(d, 'again'))
            o = io.StringIO()
            with contextlib.redirect_stdout(o): r = merge_dir(cfg, d); same = compare(d, d); serial = os.path.join(d, 'serial.txt'); open(serial, 'w').write(''.join('2026-12-24T19:00:0%d.1234567Z PASS c%d\n' % (x, x) for x in range(1, 9))); r2 = compare(serial, d)
            return r, r2, o.getvalue()
        finally: shutil.rmtree(d, ignore_errors=True)
    T = [('all well', None, (), 0, 0, '8 checks — 8 pass, 0 fail ·'), ('a check failed', None, {('shard2', 3)}, 1, 1, 'DIFFERS    A PASS, B FAIL: FAIL c3'), ('the check of every process failed in one', None, {('shard3', 8)}, 1, 1, '[shard 3/3]'),
         ('a machine left no log', lambda P: P.pop('shard2') and None, (), 1, 1, 'check 3 ran in no process'), ('the speed pass is missing', lambda P: P.pop('speed') and None, (), 1, 1, 'speed pass did not finish'),
         ('a block ran on two machines', lambda P: ('two', 'shard1'), (), 1, 0, 'check 1 ran in shard 1/3, shard 1/3'), ('a check ran in two blocks', lambda P: P['shard1'].append(5), (), 1, 0, 'check 5 ran in shard 1/3, shard 3/3'),
         ('a process died', lambda P: ('cut', 'shard3'), (), 1, 1, 'shard 3/3 did not finish'), ('two sizes of the suite', lambda P: ('size', 'speed'), (), 1, 0, 'disagree on the suite size'), ('a cut names no check', lambda P: ('name', 'shard1'), (), 1, 0, 'names no check')]
    bad = 0
    for name, ch, fl, want, want2, says in T:
        r, r2, o = go(ch, fl); ok = r == want and r2 == want2 and says in o; bad += not ok
        print(('PASS ' if ok else 'FAIL ') + 'smoke_shards: ' + name + ('' if ok else ' — merge %s compare %s\n%s' % (r, r2, o)))
    m = {'secs': [100, 100, 100], 'mb': [3000, 3000, 3000], 'curve': [[500] * 5 + [1000] * 4 + [3000]] * 3}; flat = {'secs': m['secs'], 'mb': m['mb']}
    for name, got in (('an empty machine takes any block', fits(m, [], 1, 100)), ('two that peak together do not start together', not fits(m, [(1, 1, 500)], 2, 5000)), ('a later start keeps their peaks apart', fits(m, [(1, 20, 500)], 2, 5000)),
                      ('without curves the peaks are summed', not fits(flat, [(1, 20, 500)], 2, 5000) and fits(flat, [(1, 20, 500)], 2, 6000)), ('a block above its curve is counted as it is', not fits(m, [(1, 20, 2600)], 2, 5000)),
                      ('the tenths of a run', tenths([(1, 5), (34, 9), (99, 7)], 100) == [5, 5, 5, 9, 9, 9, 9, 9, 9, 7])): bad += not got; print(('PASS ' if got else 'FAIL ') + 'smoke_shards: ' + name)
    for k, want in ((3, [[1], [2], [3], []]), (2, [[1, 3], [2], []]), (1, [[1, 2, 3]]), (99, [[1], [2], [3], []])):
        got = plan({**cfg, 'ci_jobs': k}); ok = [x['blocks'] for x in got] == want and [x['speed'] for x in got].count(True) == 1 and got[-1]['speed']; bad += not ok; print(('PASS ' if ok else 'FAIL ') + 'smoke_shards: the plan for %d machines' % k + ('' if ok else ' — %s' % got))
    c = json.load(open(CFG, encoding='utf8')); ok = sorted(b for x in plan(c) for b in x['blocks']) == list(range(1, len(c['cuts']) + 2)); bad += not ok; print(('PASS ' if ok else 'FAIL ') + 'smoke_shards: the plan of this tree holds every block once')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
