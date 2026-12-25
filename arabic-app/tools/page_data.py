#!/usr/bin/env python3
"""page_data.py — the reader page is whole on disk; git stores only its hand-written code (v380-SIZE).

prototype/reader.html carries four generated blocks (CATALOG, COVERS369, SCENES377, DATA) of about 96 MB, and GitHub refuses a file above
104,857,600 bytes in any commit of a push. So git keeps the page WITHOUT those blocks (about 8 MB; the filter «qissa-page» in .gitattributes),
content/page_data.lock.json says which blocks belong to it (size + sha256 of each), and tools/build_prototype.py puts them in.

    python3 tools/build_prototype.py          the one rule: run it after a clone, a branch switch, a stash or a checkout of the page
    python3 tools/page_data.py ensure         the same, only when the page on disk is not the one the lock names (the release tools and the suite do it;
                                              the tools started by hand that write files do it through tools/page_ready.js)
    python3 tools/page_data.py sizes          what git stores, against GitHub's limit: every tracked file, every commit not yet pushed; exit 1 above it
    python3 tools/page_data.py sizes --range A..B     the same for the commits of a range
    python3 tools/page_data.py whole REV OUT  the whole page of a revision (the speed A/B base of the suite)
    python3 tools/page_data.py clean          the git filter: page on stdin, stored form on stdout
    python3 tools/page_data.py setup          switch the filter on in this clone (build_prototype.py does it)

Standard library only; it works on bytes. CLAUDE.md «v380-SIZE».
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGE = os.path.join(ROOT, "prototype", "reader.html")
LOCK = os.path.join(ROOT, "content", "page_data.lock.json")
BLOCKS = ("CATALOG", "COVERS369", "SCENES377", "DATA")
LATER = ("COVERS369", "SCENES377")      # a page older than such a block does not name it at all
STUB_MARK = b"reader.html: data not filled in"
# What stands in the DATA block of the stored page: one line the reader sees (the app does not start without its data), then the error for the tools.
STUB = '''
if (typeof document !== "undefined" && document.body) document.body.insertAdjacentHTML("afterbegin", '<p style="position:fixed;top:0;left:0;right:0;z-index:2147483647;margin:0;padding:16px;background:#fff;color:#000;font:16px sans-serif">This page has no stories yet. / Bu sayfada henüz hikâye yok. Run: <code>python3 tools/build_prototype.py</code></p>');
throw new Error("'''.encode() + STUB_MARK + b' - run: python3 tools/build_prototype.py");\n'
HARD = 104857600                        # GitHub's own limit for one file in any commit of a push
FILE_MAX = 50000000                     # a tracked file above this fails the gate (GitHub warns from 50 MB)
WARN = 95000000
FILTER = {"clean": "python3 arabic-app/tools/page_data.py clean", "smudge": "cat", "required": "true"}


def git(*a, inp=None, ok=False, cwd=ROOT):
    r = subprocess.run(["git", *a], cwd=cwd, input=inp, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if r.returncode and not ok:
        sys.exit("page_data: git %s: %s" % (" ".join(a[:3]), r.stderr.decode(errors="replace").strip()))
    return r.stdout if r.returncode == 0 else None


# ---------------------------------------------------------------- the four blocks
def spans(b):
    """{block: (start, end)} of what stands between the two marks. A missing or doubled mark is an error, never passed through."""
    out = {}
    for n in BLOCKS:
        s, e = b"// __%s_START__" % n.encode(), b"// __%s_END__" % n.encode()
        ns, ne = b.count(s), b.count(e)
        if n in LATER and ns == ne == 0 and n.encode() not in b:
            continue
        i, j = b.find(s), b.find(e)
        if ns != 1 or ne != 1 or j < i:
            raise ValueError("reader.html: the marks of %s are not one pair (%d start, %d end) - put them back, then run python3 tools/build_prototype.py" % (n, ns, ne))
        out[n] = (i + len(s), j)
    order = [out[n] for n in BLOCKS if n in out]
    if order != sorted(order) or any(a[1] > z[0] for a, z in zip(order, order[1:])):
        raise ValueError("reader.html: the generated blocks are out of order")
    return out


def swap(b, blocks):
    """The page with these blocks between its marks."""
    sp, out, at = spans(b), [], 0
    for n in BLOCKS:
        if n in sp:
            out += [b[at:sp[n][0]], blocks[n]]
            at = sp[n][1]
    return b"".join(out + [b[at:]])


def blocks_of(b):
    return {n: b[i:j] for n, (i, j) in spans(b).items()}


def clean(b):
    """The stored form. A block leaves as many newlines as it had (each of the first three is one line, so two), so line N of the stored page is line N on
    disk up to DATA: git blame and git diff name the lines an editor shows. DATA is the last block, only its end mark and </script> follow; its stub is
    the same text whatever the data are, so that two branches with other tables do not conflict in empty lines."""
    return swap(b, {n: STUB if n == "DATA" else b"\n" * max(2, x.count(b"\n")) for n, x in blocks_of(b).items()})


def is_stub(b):
    return STUB_MARK in b


# ---------------------------------------------------------------- the lock
def row(x):
    return {"bytes": len(x), "sha256": hashlib.sha256(x).hexdigest()}


def read_lock(raw=None):
    if raw is None:
        if not os.path.exists(LOCK):
            return None
        raw = open(LOCK, "rb").read()
    try:
        return json.loads(raw)
    except ValueError:
        return {"blocks": None}         # conflict marks: agrees with nothing, the build writes it anew


def same(b, lock):
    """Does the page hold exactly the blocks the lock names?"""
    want = (lock or {}).get("blocks")
    sp = spans(b)
    return bool(want) and set(want) == set(sp) and all(j - i == want[n]["bytes"] for n, (i, j) in sp.items()) \
        and all(hashlib.sha256(b[i:j]).hexdigest() == want[n]["sha256"] for n, (i, j) in sp.items())


def write_lock(b, stories):
    """b = the built page; stories = (id, the story as it stands in the page, bytes) in the page's order. One line per block, constant, story."""
    v, sp, consts, st = memoryview(b), spans(b), {}, {}
    at, end = sp["DATA"]
    while at < end:
        z = b.find(b"\n", at, end)
        z = end if z < 0 else z
        m = re.match(rb"const (\w+) = ", b[at:at + 80])
        if m:
            consts[m[1].decode()] = row(v[at:z])
            if m[1] == b"STORIES":
                k = at + m.end() + 1
                for i, x in stories:
                    if b[k:k + len(x)] != x or b[k + len(x):k + len(x) + 1] not in (b",", b"]"):
                        sys.exit("page_data: story %s does not stand in the page as the build made it" % i)
                    st[i] = row(x)
                    k += len(x) + 1
                if b[k - 1:z] != b"];":
                    sys.exit("page_data: the page's STORIES line is not the stories the build made")
        at = z + 1
    sec = {"blocks": {n: row(v[i:j]) for n, (i, j) in sp.items()}, "constants": consts, "stories": st}
    text = '{\n "note": "generated by tools/build_prototype.py: which data belong to prototype/reader.html; git stores the page without them (tools/page_data.py)",\n'
    text += ",\n".join(' "%s": {\n%s\n }' % (k, ",\n".join("  %s: %s" % (json.dumps(i, ensure_ascii=False), json.dumps(w)) for i, w in d.items())) for k, d in sec.items()) + "\n}\n"
    write_over(LOCK, text.encode())


def write_over(path, b):
    """A temporary file beside it, then os.replace: a build that is stopped leaves the old file whole."""
    tmp = "%s.tmp%d" % (path, os.getpid())
    try:
        with open(tmp, "wb") as f:
            f.write(b)
        if os.path.exists(path):
            shutil.copymode(path, tmp)
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)


# ---------------------------------------------------------------- the filter, the page on disk
def setup():
    """The filter in this clone's git config. Written only when a value differs; silent outside git and in a tree without the attribute."""
    try:
        top = git("rev-parse", "--show-toplevel", ok=True)
    except OSError:
        return False
    top = top.decode().strip() if top else ""
    ga, app = os.path.join(top, ".gitattributes"), os.path.join(top, "arabic-app")
    if not top or not os.path.isdir(app) or not os.path.samefile(app, ROOT):
        return False
    if not os.path.exists(ga) or "filter=qissa-page" not in open(ga, encoding="utf-8").read():
        return False
    for k, v in FILTER.items():
        now = git("config", "--get", "filter.qissa-page." + k, ok=True)
        if now is None or now.decode().strip() != v:
            git("config", "filter.qissa-page." + k, v)
    return True


def refresh(b):
    """The page was built and its hand-written code is what the index holds: tell the index its new size on disk. Without it `git status` calls the page
    modified after every first build of a checkout, although git diff finds nothing. A page with edited code is left alone."""
    try:
        held = git("ls-files", "-s", "--", PAGE, ok=True)
        now = git("hash-object", "--no-filters", "--stdin", inp=clean(b), ok=True)
        if held and now and held.split()[1] == now.strip():
            git("update-index", "--", PAGE, ok=True)
    except (OSError, ValueError, IndexError):
        pass


def ensure(quiet=False):
    """The page on disk = this tree's code + the blocks the lock names. Otherwise it is built here. Loud when content and lock disagree."""
    try:
        import fcntl
        hold = open(os.path.abspath(__file__), "rb")
        fcntl.flock(hold, fcntl.LOCK_EX)    # two callers: the second waits, then finds the page right
    except ImportError:
        hold = None
    try:
        raw = open(LOCK, "rb").read() if os.path.exists(LOCK) else None
        lock = read_lock(raw) if raw else None
        b = open(PAGE, "rb").read()
        try:
            if lock is None and not is_stub(b) or lock is not None and same(b, lock):
                return False
        except ValueError as e:
            sys.exit("page_data: %s" % e)
        del b
        if not quiet:
            print("page_data: prototype/reader.html is not the page of this tree - building it (python3 tools/build_prototype.py)", file=sys.stderr, flush=True)
        r = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "build_prototype.py")], stdout=sys.stderr)
        if r.returncode:
            sys.exit("page_data: the build failed")
        if lock is not None and not same(open(PAGE, "rb").read(), lock):
            write_over(LOCK, raw)           # the committed lock stands, so the next caller stops here too
            sys.exit("page_data: content and content/page_data.lock.json disagree - run python3 tools/build_prototype.py and commit the page and the lock")
        return True
    finally:
        if hold:
            hold.close()


def whole(rev, out, force=False):
    """The whole page of REV into OUT, by the shortest way that is certain."""
    pre = git("rev-parse", "--show-prefix").decode().strip()
    b = git("show", "%s:%sprototype/reader.html" % (rev, pre))
    if not is_stub(b):
        open(out, "wb").write(b)
        return "stored whole"
    raw = git("show", "%s:%scontent/page_data.lock.json" % (rev, pre))
    theirs = read_lock(raw)
    if not force and theirs == read_lock():
        ensure()
        b = swap(b, blocks_of(open(PAGE, "rb").read()))
        how = "this tree's data in its code"
    else:
        with tempfile.TemporaryDirectory(prefix="qissa-page-") as td:
            p1 = subprocess.Popen(["git", "archive", "--format=tar", rev, "prototype", "tools/*.py", "qissa_core",   # the page folder, every tool and the package: the build of a revision may import any of them (v491 gloss_here, v492 hoca492, kunye492)
                                   "content", ":(exclude)content/eval", ":(exclude)content/drills"], cwd=ROOT, stdout=subprocess.PIPE)
            p2 = subprocess.run(["tar", "-x", "-C", td], stdin=p1.stdout)
            p1.stdout.close()
            if p1.wait() or p2.returncode:
                sys.exit("page_data: git archive %s failed" % rev)
            r = subprocess.run([sys.executable, os.path.join(td, "tools", "build_prototype.py")], cwd=td, stdout=sys.stderr, env=dict(os.environ, GIT_CEILING_DIRECTORIES=os.path.dirname(td)))
            if r.returncode:
                sys.exit("page_data: the build of %s failed" % rev)
            b = open(os.path.join(td, "prototype", "reader.html"), "rb").read()
        how = "built from its own content"
    if not same(b, theirs):
        sys.exit("page_data: the page made for %s does not hold the data its lock names" % rev)
    open(out, "wb").write(b)
    return how


# ---------------------------------------------------------------- the size check
def sizes(rng=None):
    mb = lambda n: "%.1f MB" % (n / 1e6)
    bad = []
    if rng is None:
        rows = [ln.split(b"\t", 1) for ln in git("ls-files", "-s", "-z", "--full-name", ":/").split(b"\0") if ln]
        oid = {p.decode(errors="replace"): h.split()[1] for h, p in rows if not h.startswith(b"160000")}
        got = git("cat-file", "--batch-check=%(objectname) %(objectsize)", inp=b"\n".join(sorted(set(oid.values()))) + b"\n").decode().split("\n")
        size = {ln.split()[0]: int(ln.split()[1]) for ln in got if ln and not ln.endswith("missing")}
        top = sorted(((size.get(o.decode(), 0), p) for p, o in oid.items()), reverse=True)
        print("what git stores now, the largest files (a file above %s fails here; GitHub refuses one above %s):" % (mb(FILE_MAX), mb(HARD)))
        for n, p in top[:3]:
            print("   %11s bytes  %s   (%s left)" % (format(n, ","), p, mb(FILE_MAX - n)))
        bad += ["%s is stored with %s bytes; the most this gate takes is %s%s" % (p, format(n, ","), format(FILE_MAX, ","),
                " - the page was added without its filter: python3 tools/build_prototype.py, then git add it again" if p.endswith("prototype/reader.html") else "") for n, p in top if n > FILE_MAX]
        if os.path.exists(PAGE):
            print("   prototype/reader.html on disk, whole: %s bytes (not stored, so no limit of GitHub's applies)" % format(os.path.getsize(PAGE), ","))
        args = ["HEAD", "--not", "--remotes"]
    else:
        args = [rng]
    n = int(git("rev-list", "--count", *args) or 0)
    objs = {}
    for ln in git("rev-list", "--objects", *args).split(b"\n"):
        o = ln.split(b" ", 1)
        if len(o) == 2 and o[1]:
            objs[o[0]] = o[1].decode(errors="replace")
    big = []
    if objs:
        for ln in git("cat-file", "--batch-check=%(objecttype) %(objectname) %(objectsize)", inp=b"\n".join(objs) + b"\n").decode().split("\n"):
            x = ln.split()
            if len(x) == 3 and x[0] == "blob":
                big.append((int(x[2]), x[1]))
    big.sort(reverse=True)
    what = "commits of %s" % rng if rng else "commits not yet pushed"
    print("%d %s: the largest file in them has %s bytes, %s %s GitHub's limit" % (n, what, format(big[0][0], ","), mb(abs(HARD - big[0][0])), "ABOVE" if big[0][0] > HARD else "below") if big else "%d %s, no file in them" % (n, what))
    where = lambda o: (git("log", "--format=%h %s", "--find-object=" + o, "--reverse", *args).decode().split("\n")[0] or "?")[:90]
    for size_, o in [x for x in big if x[0] > HARD][:12]:
        bad.append("%s has %s bytes in commit «%s» - GitHub refuses the whole push. For a branch that waits: python3 tools/slim_branch.py BRANCH" % (objs[o.encode()], format(size_, ","), where(o)))
    near = [x for x in big if WARN < x[0] <= HARD]
    if near:
        print("   warning: %d of their files have more than %s, the largest: %s in commit «%s»" % (len(near), mb(WARN), objs[near[0][1].encode()], where(near[0][1])))
    for x in bad:
        print("TOO LARGE: " + x)
    return 1 if bad else 0


def main(a):
    c = a[0] if a else ""
    if c == "clean":
        b = sys.stdin.buffer.read()
        try:
            sys.stdout.buffer.write(clean(b))
        except ValueError as e:
            sys.exit("page_data: %s" % e)
    elif c == "setup":
        print("page_data: the filter is " + ("on" if setup() else "not used here"))
    elif c == "ensure":
        ensure()
    elif c == "whole" and len(a) >= 3:
        print("page_data: %s -> %s (%s)" % (a[1], a[2], whole(a[1], a[2], "--archive" in a)), file=sys.stderr)
    elif c == "sizes":
        return sizes(a[a.index("--range") + 1] if "--range" in a else None)
    else:
        print(__doc__)
        return 0 if c in ("-h", "--help") else 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
