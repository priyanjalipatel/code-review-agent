#!/usr/bin/env bash
# Builds a small throwaway repository and checks blood-review against `git diff`.
# Usage: tests/compare_with_git.sh path/to/blood-review
set -euo pipefail
bin=$(realpath "$1")
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cd "$work"
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null
export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@example.com GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@example.com
fails=0
check() { if [ "$2" = "$3" ]; then echo "ok    $1"; else echo "FAIL  $1"; diff <(echo "$2") <(echo "$3") || true; fails=1; fi; }
# Rewrites `git diff` output as blood-review prints it.
expected() {
  paste <(git diff --no-renames --name-status "$1") <(git diff --no-renames --numstat "$1") |
    awk -F'\t' '{ if ($3 == "-") print $1 "  " $2 "  (binary)"; else print $1 "  " $2 "  +" $3 " -" $4 }'
}
# Removes harmless header differences: git's tab after names with spaces, the function name after
# `@@`, and the index line our library prints when only the file mode changed.
normal() { sed -E 's/^((---|\+\+\+) .*)\t$/\1/; s/^(@@ [^@]+ @@).*/\1/; /^index ([0-9a-f]+)\.\.\1$/d; /^$/d'; }
files() { sed '/^$/,$d'; }

git init -q -b main .
mkdir src; seq 1 60 > src/long.txt; echo old > gone.txt; printf 'no newline' > tail.txt
printf 'a\0b' > logo.bin; echo x > run.sh; echo same > "with space.txt"; ln -s gone.txt link
git add .; git commit -qm start
git switch -qc feature
sed -i '5s/.*/changed/; 50d' src/long.txt; git rm -q gone.txt; printf 'no newline\nmore' > tail.txt
printf 'a\0c' > logo.bin; chmod +x run.sh; echo new > "with space.txt"; ln -sfn tail.txt link
echo 'print("नमस्ते")' > src/new.py; : > empty.txt
git add .; git commit -qm work
git switch -q main; echo later > only-on-main.txt; git add .; git commit -qm later; git switch -q feature

check "loose objects: files and counts" "$(expected main...HEAD)" "$("$bin" | files)"
check "patch text and line numbers" "$(git diff --no-renames main...HEAD | normal)" "$("$bin" --patch | sed -n '/^diff --git/,$p' | normal)"
git gc -q
check "packed objects: files and counts" "$(expected main...HEAD)" "$("$bin" | files)"
check "from a subfolder" "$(expected main...HEAD)" "$(cd src && "$bin" | files)"
check "no changes" "No committed changes to review." "$("$bin" --head main)"
set +e
check "unknown branch" "blood-review: no branch or commit named 'nope'|1" "$("$bin" --base nope 2>&1)|$?"
out=$(cd / && "$bin" 2>&1); check "outside a repository" "blood-review: '.' is not in a Git repository|1" "$out|$?"
"$bin" --wrong >/dev/null 2>&1; check "wrong option exits 2" 2 $?
exit $fails
