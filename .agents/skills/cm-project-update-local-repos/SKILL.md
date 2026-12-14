---
name: cm-project-update-local-repos
description: Sync installed EngineeringHandbook shared skills and runners across all listed local consuming repositories.
---

# Update local consuming repositories

Read the maintainer’s checkout list at `~/.config/daniels_engineering_handbook/consuming_repos.md`. Visit every listed checkout, read its applicable `AGENTS.md` files and inspect its Git status before editing.

Update only shared skills and runners that already exist in the consuming checkout. A skill is installed if its destination directory contains a `SKILL.md`. A runner is installed if its destination TOML file exists. Skip any skill or runner with no installed copy, even if it appears in the repository guidance. Respect any narrower scope the user requests.

| Canonical source in EngineeringHandbook | Destination in each consumer |
|---|---|
| `agent_guidance/canonical_shared_skills/<skill-name>/` | `.agents/skills/<skill-name>/` |
| `agent_guidance/canonical_shared_agents/<runner-name>.toml` | `.codex/agents/<runner-name>.toml` |

Compare each installed copy with the handbook and apply the missing canonical changes. Within an installed skill, add, rename or remove bundled files as required by the canonical change. Keep runner TOML copies verbatim. Leave project-owned skills and `.agents/project-specific-shared-skill-refs/` alone.

Preserve existing staged and working-tree changes. If an overlapping edit prevents a clean update, report the affected path and continue with the other updates. Leave the applied changes unstaged.

Verify each updated copy against the canonical files or the requested diff and inspect the resulting Git changes. Report the outcome for every listed checkout, including any missing checkout, unresolved overlap or write restriction.
