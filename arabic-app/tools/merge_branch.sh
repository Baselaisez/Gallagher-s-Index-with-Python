#!/usr/bin/env bash
# merge_branch.sh BRANCH [--theirs] [--no-rebuild] [--no-commit] — merge an agent's branch into the current branch, the Qissa way.
# (v372-OPS) the merge steps every orchestrator repeated by hand (a copy lived in a scratch folder and was lost with it):
#   1. git merge --no-ff --no-commit BRANCH, with merge.renormalize for this one merge (v380-SIZE): git stores prototype/reader.html without
#      its data, and a branch from before v380 still holds the whole page; so both sides and the base are compared in the stored form.
#      A branch with a file above GitHub's limit in one of its commits is refused: python3 tools/slim_branch.py BRANCH, then again.
#      So is a branch with the whole page that has more than one merge base with HEAD: renormalize does not reach the page then.
#   2. conflicts resolved by kind:
#        CLAUDE.md, *.md under research/, *.jsonl   APPEND-APPEND: both sides kept (ours first, then theirs — `git merge-file --union`);
#                                                   a conflict marker left behind fails the merge
#        GENERATED files                            taken from ONE side (ours; --theirs takes the branch's), then REBUILT:
#                                                   content/page_data.lock.json, content/catalog.json, content/models/*,
#                                                   content/rules/masdar_tendencies.json,
#                                                   content/user-uploads/deeds-are-by-intentions/reader.html
#        anything else                              (prototype/reader.html too: what git stores of it is hand-written code, v380-SIZE)
#                                                   left in conflict: the script stops, names the files, the merge stays open
#                                                   (resolve, `git add`, then run it again with --continue, or `git merge --abort`)
#   3. rebuild: python3 tools/build_prototype.py (+ the hadith reader, as tools/release.py does) — a generated file is never
#      hand-merged, it is regenerated from the merged sources
#   4. when either side touched a model or a fitted table (content/models/*, content/rules/masdar_tendencies.json, the corpus the
#      models are fitted on), the REFIT CHAIN of tools/release.py is printed — run it, then tools/release.py --check
#   5. git commit (the merge), unless --no-commit. Trailer lines: MERGE_TRAILER (default none).
# Nothing is pushed. Run `bash tools/local_gate.sh --quick` after it.
set -euo pipefail
APP="$(cd "$(dirname "$0")/.." && pwd)"; TOP="$(git -C "$APP" rev-parse --show-toplevel)"; cd "$TOP"
PRE=${APP#"$TOP"/}   # arabic-app
BR=""; SIDE=ours; REBUILD=1; COMMIT=1; CONT=0
for a in "$@"; do case "$a" in
  --theirs) SIDE=theirs;; --ours) SIDE=ours;; --no-rebuild) REBUILD=0;; --no-commit) COMMIT=0;; --continue) CONT=1;;
  -h|--help) sed -n 2,23p "$APP/tools/merge_branch.sh"; exit 0;; -*) echo "unknown option $a"; exit 2;; *) BR="$a";; esac; done
GEN_RE="^$PRE/(content/page_data\.lock\.json|content/catalog\.json|content/models/[^/]+|content/rules/masdar_tendencies\.json|content/user-uploads/deeds-are-by-intentions/reader\.html)$"
UNION_RE="(^|/)CLAUDE\.md$|^$PRE/research/.*\.md$|\.jsonl$"
MODEL_RE="^$PRE/(content/models/|content/rules/masdar_tendencies\.json|content/samples/|content/user-uploads/|content/rules/|qissa_core/ml_engine/|tools/ml/|tools/gen_irab_model\.js)"

if [ "$CONT" = 0 ]; then
  [ -n "$BR" ] || { echo "usage: $0 BRANCH [--theirs] [--no-rebuild] [--no-commit]"; exit 2; }
  git rev-parse --verify -q "$BR^{commit}" >/dev/null || { echo "no such branch or revision: $BR"; exit 2; }
  [ -z "$(git status --porcelain --untracked-files=no)" ] || { echo "the working tree has uncommitted changes — commit or stash them first"; exit 2; }
  BASE=$(git merge-base HEAD "$BR"); echo "== merging $BR ($(git rev-parse --short "$BR")) into $(git rev-parse --abbrev-ref HEAD) ($(git rev-parse --short HEAD)); base $(git rev-parse --short "$BASE")"
  git merge-base --is-ancestor "$BR" HEAD && { echo "nothing to merge: $BR is in HEAD already"; exit 0; }
  ( cd "$APP" && python3 tools/page_data.py setup >/dev/null )
  if ! out=$(cd "$APP" && python3 tools/page_data.py sizes --range "HEAD..$BR"); then echo "$out"; echo "== $BR cannot be pushed as it is. Run: python3 tools/slim_branch.py $BR   and merge it then"; exit 2; fi
  # (v380-SIZE) more than one merge base: git merges the bases first, takes the attributes of that older tree for the whole merge, and the page filter
  # is never asked. A branch whose page is still whole would then leave conflict marks inside the 100 MB of data.
  if [ "$(git merge-base --all HEAD "$BR" | wc -l)" -gt 1 ] && [ "$(git show "$BR:$PRE/prototype/reader.html" 2>/dev/null | grep -c 'reader\.html: data not filled in' || true)" = 0 ]; then
    echo "== $BR and HEAD have more than one merge base, and $BR still holds the whole page: git cannot compare it in the stored form."
    echo "   Run: python3 tools/slim_branch.py $BR   and merge it then"; exit 2; fi
  out=$(git -c merge.renormalize=true merge --no-ff --no-commit "$BR" 2>&1) || true
  git rev-parse -q --verify MERGE_HEAD >/dev/null || { echo "== git did not start the merge:"; echo "$out"; exit 1; }
else
  git rev-parse -q --verify MERGE_HEAD >/dev/null || { echo "--continue: no merge in progress"; exit 2; }
  BR=$(git rev-parse MERGE_HEAD); BASE=$(git merge-base HEAD MERGE_HEAD)
fi
git rev-parse -q --verify MERGE_HEAD >/dev/null || { echo "nothing to merge (already up to date?)"; git merge --abort 2>/dev/null || true; exit 0; }

left=()
while IFS= read -r f; do
  [ -n "$f" ] || continue
  if [[ "$f" =~ $GEN_RE ]]; then
    if git cat-file -e ":2:$f" 2>/dev/null && [ "$SIDE" = ours ]; then git checkout --ours -- "$f"
    elif git cat-file -e ":3:$f" 2>/dev/null; then git checkout --theirs -- "$f"
    else git checkout --ours -- "$f"; fi
    git add -- "$f"; echo "   generated, taken from $SIDE (rebuilt below): $f"
  elif [[ "$f" =~ $UNION_RE ]]; then
    tmp=$(mktemp -d); git show ":1:$f" > "$tmp/base" 2>/dev/null || : > "$tmp/base"
    git show ":2:$f" > "$tmp/ours" 2>/dev/null || : > "$tmp/ours"; git show ":3:$f" > "$tmp/theirs" 2>/dev/null || : > "$tmp/theirs"
    git merge-file --union -p "$tmp/ours" "$tmp/base" "$tmp/theirs" > "$f" || true; rm -rf "$tmp"
    if grep -qE '^(<<<<<<<|>>>>>>>) ' "$f"; then left+=("$f (markers left after the union)"); else git add -- "$f"; echo "   append-append, both sides kept: $f"; fi
  else
    left+=("$f")
  fi
done < <(git diff --name-only --diff-filter=U)

if [ ${#left[@]} -gt 0 ]; then
  echo "== CONFLICTS the script does not resolve (the merge is left open):"; printf '   %s\n' "${left[@]}"
  echo "   resolve them, git add, then: bash $PRE/tools/merge_branch.sh --continue   (or: git merge --abort)"; exit 1
fi

# any conflict marker in the files the union kept is a failure, whatever produced it
if git diff --cached --name-only | grep -E "$UNION_RE" | xargs -r grep -lE '^(<<<<<<<|>>>>>>>) ' 2>/dev/null | grep -q .; then
  echo "== conflict markers in a merged text file:"; git diff --cached --name-only | grep -E "$UNION_RE" | xargs -r grep -lE '^(<<<<<<<|>>>>>>>) '; exit 1
fi

if [ "$REBUILD" = 1 ]; then
  echo "== rebuilding the generated files from the merged sources"
  ( cd "$APP" && python3 tools/build_prototype.py >/dev/null && echo "   prototype/reader.html + its lock + content/catalog.json rebuilt"
    H=content/user-uploads/deeds-are-by-intentions
    if git ls-files --error-unmatch "$H/reader.html" >/dev/null 2>&1; then
      cp prototype/reader.html "$H/reader.html"
      python3 tools/build_prototype.py --package "$H" --html "$H/reader.html" >/dev/null && echo "   $H/reader.html rebuilt"; fi )
  git add -- "$PRE/prototype/reader.html" "$PRE/content/page_data.lock.json" "$PRE/content/catalog.json" "$PRE/content/user-uploads/deeds-are-by-intentions/reader.html" 2>/dev/null || true
fi

if { git diff --name-only "$BASE" HEAD; git diff --name-only "$BASE" "$BR"; } | grep -E "$MODEL_RE" >/dev/null; then   # not grep -q: it ends early, git then dies of a closed pipe, and pipefail read that as «no»
  echo "== a model, a fitted table or the corpus they are fitted on moved on a side of this merge. Run the refit chain"
  echo "   (tools/release.py REFIT), from $PRE/, then python3 tools/release.py --check:"
  ( cd "$APP" && python3 -c "import importlib.util as u; s=u.spec_from_file_location('r','tools/release.py'); m=u.module_from_spec(s); s.loader.exec_module(m); print('   ' + m.REFIT)" )
fi

if [ "$COMMIT" = 1 ]; then
  msg="Merge branch '$(git name-rev --name-only "$BR" 2>/dev/null || echo "$BR")' into $(git rev-parse --abbrev-ref HEAD)"
  if [ -n "${MERGE_TRAILER:-}" ]; then git commit -q --no-verify -m "$msg" -m "$MERGE_TRAILER"; else git commit -q --no-verify -m "$msg"; fi
  echo "== merged: $(git log --oneline -1)"
else
  echo "== merge staged, not committed (--no-commit)"
fi
echo "   next: bash $PRE/tools/local_gate.sh --quick"
