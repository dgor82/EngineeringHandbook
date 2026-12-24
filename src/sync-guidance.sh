#!/bin/bash
# Consume a private batch prepared by cm-project-update-local-repos.
set -u
if [[ $# != 1 || ! -O $1 || ! -f $1/plan.tsv ]]; then
    echo "Usage: $0 <batch-directory-from-preflight>" >&2
    exit 2
fi
batch=$(cd "$1" && pwd -P) || exit 1

fail() { echo "$*" >&2; exit 1; }

check_checkout() {
    [[ $(git rev-parse --show-toplevel) == "$repo" &&
       $(git symbolic-ref --short HEAD) == "$branch" ]] ||
        fail "Checkout or branch changed. Repeat preflight."
    if [[ $remote == - ]]; then
        [[ -z $(git remote) && -z $(git for-each-ref --format='%(upstream)' "refs/heads/$branch") ]] ||
            fail "Remote or upstream added. Repeat preflight."
    else
        [[ $(git config --get "branch.$branch.remote") == "$remote" &&
           $(git config --get "branch.$branch.merge") == "$target" ]] ||
            fail "Upstream changed. Repeat preflight."
        url=$(git remote get-url --all "$remote")
        [[ $(printf %s "$url" | shasum -a 256 | cut -d" " -f1) == "$url_hash" &&
           $(git remote get-url --push --all "$remote") == "$url" ]] ||
            fail "Remote changed. Repeat preflight."
    fi
    for marker in MERGE_HEAD REVERT_HEAD CHERRY_PICK_HEAD rebase-apply rebase-merge sequencer; do
        [[ ! -e $(git rev-parse --git-path "$marker") ]] || fail "Git operation in progress."
    done
    status=$(git status --porcelain --untracked-files=all)
    [[ -z $status ]] || fail "Working tree or index changed."
}

# Isolate each checkout so an error ends only its own update.
sync_checkout() (
    set -e
    cd "$repo"
    check_checkout
    [[ $(git rev-parse HEAD) == "$head" ]] || fail "HEAD changed. Repeat preflight."
    [[ $(git hash-object "$patch") == "$digest" ]] || fail "Patch changed."
    base=$head
    if [[ $remote != - ]]; then
        git pull --no-rebase --ff-only
        check_checkout
        base=$(git rev-parse HEAD)
        [[ $base == "$(git rev-parse '@{u}')" ]] || fail "Local commits would be pushed."
        git diff --quiet "$head" "$base" -- AGENTS.md .agents .codex ||
            fail "Guidance changed during pull. Repeat preflight."
    fi

    git apply --index "$patch"
    git diff --cached --check
    git diff --cached --binary --full-index --no-ext-diff --src-prefix=a/ --dst-prefix=b/ |
        cmp - "$patch" || fail "Staged changes differ from preview."
    tree=$(git write-tree)
    git commit -m "Sync shared guidance from EngineeringHandbook"
    commit=$(git rev-parse HEAD)
    check_checkout
    [[ $(git rev-parse HEAD^) == "$base" && $(git rev-parse 'HEAD^{tree}') == "$tree" ]] ||
        fail "Unexpected commit contents or parent."
    if [[ $remote != - ]]; then
        git -c push.followTags=false push --no-verify "$remote" "$commit:$target"
        [[ $(git rev-parse '@{u}') == "$commit" ]] || fail "Check the remote after push."
        echo "Pushed $commit"
    else
        echo "Committed locally $commit"
    fi
)

failed=0
while IFS=$'\t' read -r id repo branch head remote target url_hash digest <&3; do
    [[ $id =~ ^[0-9]+$ ]] || fail "Invalid patch number."
    patch="$batch/$id.patch"
    destination="$remote/${target#refs/heads/}"
    [[ $remote != - ]] || destination="local commit"
    printf '\n%s  %s -> %s\n' "$repo" "$branch" "$destination"
    sync_checkout
    if [[ $? != 0 ]]; then
        echo "FAILED $repo — inspect git status and log before retrying." >&2
        failed=1
    fi
done 3< "$batch/plan.tsv" || exit 1
if [[ $failed == 0 && ${batch##*/} == handbook-* ]]; then
    while IFS=$'\t' read -r id rest; do
        [[ $id =~ ^[0-9]+$ ]] || fail "Invalid patch number."
        rm -f -- "$batch/$id.patch" || exit 1
    done < "$batch/plan.tsv"
    rm -- "$batch/plan.tsv" && rmdir "$batch" || exit 1
fi
exit "$failed"
