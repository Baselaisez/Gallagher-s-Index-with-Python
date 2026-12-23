#!/usr/bin/env python3
"""slim_branch.py BRANCH... — bring branches that wait under GitHub's file limit (v380-SIZE).

    python3 tools/slim_branch.py tmp/a tmp/b      in ONE call when one of them holds commits of the other: they keep their common history
    python3 tools/slim_branch.py --as-new tmp/a   the same into a new branch tmp/a-slim; tmp/a is not touched
    bash tools/merge_branch.sh tmp/a              then, one after the other

Before v380 every commit held the whole page (prototype/reader.html, above 104 MB by now). This rewrites the commits of the branches that are NOT
yet in HEAD: in each of them the page is replaced by the form git stores today (tools/page_data.py clean: the hand-written code; the data come from
content/ in the build). Nothing else changes: author, dates, message, parents, every other file. A signature is dropped (it would no longer hold).
It works on git objects only: no checkout, no build. The old head stays under refs/original-380/<branch>. Nobody goes on working on the old heads.
A branch that is checked out in a worktree is refused, so that nobody's tree changes under his hands.
"""
import sys

import page_data as pd

PATH = ("arabic-app", "prototype", "reader.html")
OLD = "refs/original-380/"


def git(*a, inp=None):
    return pd.git(*a, inp=inp)


def one(*a, inp=None):
    return git(*a, inp=inp).decode().strip()


class Slim:
    def __init__(self):
        self.blob, self.tree_, self.most = {}, {}, 0

    def page(self, oid):
        if oid not in self.blob:
            b = git("cat-file", "blob", oid)
            try:
                c = pd.clean(b)
                if pd.clean(c) != c:
                    raise ValueError("the cleaned page is not stable")
            except ValueError as e:
                sys.exit("slim_branch: page %s: %s - no branch was moved" % (oid[:9], e))
            self.most = max(self.most, len(c))
            self.blob[oid] = oid if c == b else one("hash-object", "-w", "--no-filters", "--stdin", inp=c)
        return self.blob[oid]

    def tree(self, oid, path=PATH):
        """The same tree with the page in its stored form; a tree without the page is itself."""
        if (oid, path) not in self.tree_:
            rows, hit = [], False
            for r in git("ls-tree", "--full-tree", "-z", oid).split(b"\0"):
                if r:
                    meta, name = r.split(b"\t", 1)
                    mode, kind, o = meta.split()
                    if name == path[0].encode() and kind == (b"tree" if path[1:] else b"blob"):
                        n = (self.tree(o.decode(), path[1:]) if path[1:] else self.page(o.decode())).encode()
                        hit, o = hit or n != o, n
                    rows.append(b"%s %s %s\t%s" % (mode, kind, o, name))
            self.tree_[oid, path] = one("mktree", "-z", inp=b"\0".join(rows) + b"\0") if hit else oid
        return self.tree_[oid, path]

    def commit(self, c, new):
        """c rewritten: its tree cleaned, its parents mapped. The headers go over byte for byte."""
        raw = git("cat-file", "commit", c)
        head, msg = raw.split(b"\n\n", 1)
        out, skip = [], False
        for ln in head.split(b"\n"):
            if skip and ln.startswith(b" "):
                continue
            skip = ln.startswith(b"gpgsig")
            if ln.startswith(b"tree "):
                ln = b"tree " + self.tree(ln[5:].decode()).encode()
            elif ln.startswith(b"parent "):
                p = ln[7:].decode()
                ln = b"parent " + new.get(p, p).encode()
            if not skip:
                out.append(ln)
        n = b"\n".join(out) + b"\n\n" + msg
        return c if n == raw else one("hash-object", "-t", "commit", "-w", "--stdin", inp=n)


def main(a):
    fresh = "--as-new" in a
    brs = [x for x in a if not x.startswith("-")]
    if not brs or [x for x in a if x.startswith("-") and x != "--as-new"]:
        print(__doc__)
        return 2
    if b"filter=qissa-page" not in (pd.git("show", "HEAD:.gitattributes", ok=True) or b""):
        sys.exit("slim_branch: HEAD is not a tree of v380-SIZE - stand on the integration branch")
    heads = {b: one("rev-parse", "--verify", "refs/heads/" + b) for b in brs}
    at, out = {}, None
    for ln in one("worktree", "list", "--porcelain").split("\n"):
        out = ln[9:] if ln.startswith("worktree ") else out
        if ln.startswith("branch refs/heads/"):
            at[ln[18:]] = out
    for b in brs:
        if b in at and not fresh:
            sys.exit("slim_branch: %s is checked out in %s. When its author has stopped: git -C %s switch --detach - or use --as-new" % (b, at[b], at[b]))
        name = "refs/heads/%s-slim" % b if fresh else OLD + b
        old = pd.git("rev-parse", "--verify", "-q", name, ok=True)
        if old and old.decode().strip() != heads[b]:
            sys.exit("slim_branch: %s exists already (%s) - look at it, then delete it: git update-ref -d %s" % (name, old.decode()[:9], name))
    s, new = Slim(), {}
    todo = one("rev-list", "--reverse", "--topo-order", *heads.values(), "^HEAD").split()
    for k, c in enumerate(todo, 1):
        new[c] = s.commit(c, new)
        if k % 10 == 0 or k == len(todo):
            print("slim_branch: %d of %d commits" % (k, len(todo)), file=sys.stderr, flush=True)
    for b, h in heads.items():
        n = new.get(h, h)
        # the proof, for every commit: beside the page nothing moved
        for c in one("rev-list", h, "^HEAD").split():
            d = [x for x in one("diff-tree", "-r", "--name-only", "--no-renames", c, new[c]).split("\n") if x]
            if d not in ([], ["/".join(PATH)]):
                sys.exit("slim_branch: %s: more than the page changed: %s - no branch was moved" % (c[:9], d[:5]))
        if n == h:
            print("%s: nothing to do" % b)
        elif fresh:
            git("update-ref", "-m", "slim_branch: %s" % b, "refs/heads/%s-slim" % b, n)
            print("%s-slim = %s (%s stays at %s)" % (b, n[:9], b, h[:9]))
        else:
            git("update-ref", OLD + b, h)
            git("update-ref", "-m", "slim_branch", "refs/heads/" + b, n, h)
            print("%s = %s (it was %s: %s%s)" % (b, n[:9], h[:9], OLD, b))
    print("slim_branch: %d commits read, the largest page now %s bytes" % (len(todo), format(s.most, ",")))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
