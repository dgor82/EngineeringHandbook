## Guidance ownership

- Use `AGENTS.md` for conventions and non-obvious constraints that apply whenever an agent works in its scope. Make clear when each instruction applies. State each rule once at the narrowest scope that covers everyone who needs it. Add nested instructions only where a subtree has distinct requirements.
- Put task-specific workflows and verification steps in skills, command usage in `--help`. Link to authoritative project documentation when an agent needs design or domain details.
- Write for someone without conversation context, avoiding conversational scar tissue. Avoid lists of current consumers and details already evident from the implementation. Before finalising, ask whether you would have included each addition if the current implementation had existed from the outset, and what the reader would do differently without it.
- When writing or editing guidance, mark illustrative cases with “for example” and signal non-exhaustive lists with “such as” or “e.g.”

## Skill ownership

- `cm-shared-*` skills are shared across my projects. The copies under `.agents/skills/` come from `agent_guidance/canonical_shared_skills/` in the separate `EngineeringHandbook` repository, which may be unavailable locally. Shared guidance must apply across all repositories that use the skill.
- `cm-project-*` skills are maintained in this repository for its own workflows and conventions. For project-specific guidance that extends a shared skill, use `.agents/project-specific-shared-skill-refs/<skill-name>/INDEX.md` and the local references it links to.

Flag proposed changes to a shared skill and agree the scope with the user before editing the local copy. Coordinate approved changes with the canonical skill in `EngineeringHandbook`.

## Shared agents

When delegating to a shared runner, select the named custom agent defined in `.codex/agents/` so its model, reasoning effort and instructions apply. Do not launch a generic subagent with the same name as that would skip the preset.

- Delegate scoped, read-only codebase research to `code-explorer`. Give it the repository root and a concrete question.
- When delegating a test run, use `test-runner`. Provide the exact command, working directory, prerequisites and any expected log path.
- Follow the code review and inspection skills when using `code-reviewer` and `inspection-runner`, respectively.

The parent agent owns remediation and final verification.

## Generic Agent Instructions

- Settle factual questions from the available evidence and make routine implementation decisions independently. Involve the owner when the remaining choices materially affect what people receive, the risk they bear, or the cost of owning the result.
- When the user repeats a requirement or points out a missed outcome, reopen the relevant files or recheck the actual result before replying. Inspect the specific discrepancy they raised.
- For a batch review or conversion, establish how to identify unfinished items. If completing an item leaves it unchanged, record completion against a bounded input list. Verify the results and stop to investigate if repeated passes make no progress.
- Before reporting completion, check the promised result where its recipient will encounter it. Say what you verified and identify any consequential uncertainty.
- For a handoff, use the existing task record when available. Capture the agreed outcome, decisions, evidence, outstanding work (including cleanup), and the first action to take. Name who will collect any pending job result. Keep execution notes, verification logs and review history out of requirements files.

## Implementation

- Work from the agreed requirements file or the user's request. Check assumptions against the current system and trace affected consumers. Choose and revise your own implementation sequence. Resolve material conflicts with the owner before changing the agreed outcome.
- When implementing a requirements file, create cohesive, independently buildable commits at natural review boundaries. Choose messages that describe the actual changes and preserve unrelated work. Respect any limits on commits in the request or file.
- Derive tests independently from the required behaviour. Enumerate meaningful combinations for small finite rules. Consider property-based tests for large input spaces, interacting conditions and operation sequences.
- Prefer fast, focused unit tests during iteration. Run targeted integration tests when a real boundary matters and repeat expensive checks only when the risk or evidence changes. For substantial changes, run the full suite only for final checks. Follow the project's verification gates.
- Check every material requirement against the delivered behaviour. Report evidence and remaining gaps. Treat delivered requirements files as historical records (i.e. don't try keeping old ones updated) and keep current contracts in maintained documentation (principally that's the code itself plus Wikis for selected documentation for projects that have a dedicated Wiki).
