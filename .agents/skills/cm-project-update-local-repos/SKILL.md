---
name: cm-project-update-local-repos
description: Guide the maintainer through syncing EngineeringHandbook root guidance, all shared skills and runners across local consuming repositories in one terminal session.
---

# Update local consuming repositories

Read `~/.config/daniels_engineering_handbook/consuming_repos.md`. Respect any narrower scope the user requests. Inspect each checkout's applicable instructions, branch, upstream, working tree and index. Compare guidance read-only using the rules below. Summarise proposed changes per checkout. Report missing and unchanged checkouts separately.

## One terminal session

Work through affected checkouts one at a time. The maintainer runs the Git commands. You apply and verify the guidance edits between pull and review. Give each step separately, substituting actual shell-quoted absolute paths, branch names and file lists. Wait for the maintainer to signal completion and inspect local state yourself after each step.

1. **Confirm the branch.** Give `git -C <repo> status --short --branch` and `git -C <repo> branch -vv`. Ask the maintainer to confirm the intended branch and upstream before giving the pull command. After a branch switch, repeat the check and comparison.
2. **Pull.** Give `git -C <repo> pull --no-rebase --ff-only`. Verify success and the confirmed branch. Re-read applicable instructions and recompute the changes against the pulled files. Skip the remaining steps if already current.
3. **Apply and review.** Make the edits below and verify each copy against the handbook. Summarise the diff and flag unresolved paths. Give `git -C <repo> status --short`, then `git -C <repo> add -- <changed-files>` and `git -C <repo> diff --cached -- <changed-files>` for review. List individual added, modified and deleted files, including both sides of renames.
4. **Commit and push.** Check that the staged diff contains exactly the reviewed update. After approval, give `git -C <repo> commit -m '<specific summary>' -- <changed-files> && git -C <repo> push <remote> HEAD:refs/heads/<confirmed-upstream-branch>`. Verify the commit, push result and final status before moving on.

Preserve existing work. Pause for a decision on a detached HEAD, missing or unexpected upstream, unrelated unpushed commits, staged changes or overlapping edits. Explain what would be included in a push. On failure, resolve the issue with the maintainer or defer that checkout. Never reset, stash, force-push or silently choose a branch. Finish with the outcome for each checkout and any outstanding work.

## Root AGENTS.md

Search the entire root `AGENTS.md` of each checkout for `## Universal Guidance from EngineeringHandbook Template`. Skip and report missing files or sections. The section ends at the next level-one or level-two heading or the end of the file. Preserve the heading and all content outside the section.

Compare the entire section body with `agent_guidance/root-agents-template.md`, nesting template headings one level deeper (`##` becomes `###`). If the body matches an older revision in the template’s Git history, replace it in full with the current nested template. Report any unrecognised version and leave it in place.

## Shared skills and runners

| Canonical source in EngineeringHandbook | Destination in each consumer |
|---|---|
| `agent_guidance/canonical_shared_skills/<skill-name>/` | `.agents/skills/<skill-name>/` |
| `agent_guidance/canonical_shared_agents/<runner-name>.toml` | `.codex/agents/<runner-name>.toml` |

Sync all canonical skills and runners to each checkout. Match each skill’s complete directory to the handbook, including file additions, renames and deletions. Copy runner TOML files verbatim.

Preserve project-owned skills, runners and `.agents/project-specific-shared-skill-refs/`. Report name collisions and conflicting local edits and leave the affected paths untouched.
