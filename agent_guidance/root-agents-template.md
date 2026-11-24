## Skill ownership

- `cm-shared-*` skills are used across internal CheckMade repositories. The copies under `.agents/skills/` come from `agent_guidance/canonical_shared_skills/` in the separate `CheckMadeLtd/EngineeringHandbook` repository, which may be unavailable locally. Shared guidance must apply across all repositories that use the skill.
- `cm-project-*` skills are maintained in this repository for its own workflows and conventions. For project-specific guidance that extends a shared skill, use `.agents/project-specific-shared-skill-refs/<skill-name>/INDEX.md` and the local references it links to.

Flag proposed changes to a shared skill and agree the scope with the user before editing the local copy. Coordinate approved changes with the canonical skill in `EngineeringHandbook`.

## Generic Agent Instructions

- Settle factual questions from the available evidence and make routine implementation decisions independently. Involve the owner when the remaining choices materially affect what people receive, the risk they bear, or the cost of owning the result.
- When the user repeats a requirement or points out a missed outcome, reopen the relevant files or recheck the actual result before replying. Inspect the specific discrepancy they raised.
- For a batch review or conversion, establish how to identify unfinished items. If completing an item leaves it unchanged, record completion against a bounded input list. Verify the results and stop to investigate if repeated passes make no progress.
- Before reporting completion, check the promised result where its recipient will encounter it. Say what you verified and identify any consequential uncertainty.
- For a handoff, use the existing task record when available. Capture the agreed outcome, decisions, evidence, outstanding work (including cleanup), and the first action to take. Name who will collect any pending job result.
