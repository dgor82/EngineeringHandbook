---
name: cm-project-update-local-repos
description: Preview EngineeringHandbook guidance updates across local consuming repositories and prepare one Bash command for the maintainer to sync them.
---

# Update local consuming repositories

Run `python3 .agents/skills/cm-project-update-local-repos/preflight.py` from EngineeringHandbook. It reads one backtick-quoted checkout path per bullet from `~/.config/daniels_engineering_handbook/consuming_repos.md`. Pass explicit checkout paths for a narrower scope or a list supplied by the maintainer. Use Python 3.9+ and a committed handbook revision.

Review the applicable checkout instructions and the generated patches against the rules below. Check each branch and identify local commits and upstream destinations. Include repositories without remotes for local commits. Resolve missing upstreams in repositories with remotes before including them. Report the scope, branches, changes, skipped sections and blockers together. Resolve ambiguous destinations with the maintainer or exclude them by regenerating the batch for the remaining paths.

When ready, give the maintainer the command printed by the helper to run from EngineeringHandbook, preserving the `${TMPDIR%/}` expression when present. Running [sync-guidance.sh](../../../src/sync-guidance.sh) approves the preview. The script checks each checkout, applies its patch and commits. For tracked branches it first pulls fast-forward only and pushes after verifying the commit. Every sync push uses `--no-verify` to skip local pre-push hooks. Successful batches are deleted. Failed batches remain for inspection. Leave execution to the maintainer.

After execution, verify each commit and working tree, plus the upstream for each push. Report outstanding work. Inspect failed checkouts for staged edits or unpushed commits before preparing another batch.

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
