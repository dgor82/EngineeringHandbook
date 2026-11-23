---
name: cm-shared-code-review
description: >
  Review a requested C#/.NET change, including its tests, against the project's design, coding and testing conventions. Use for a code review, PR review or focused inspection of existing code.
---

# Code review

Define the review scope as a diff, file list or set of symbols. Spawn one `code-reviewer` subagent and give it the scope, the consuming repository root and the absolute path to the bundled [review procedure](references/review-procedure.md). Direct it to read and follow that procedure.

Wait for the reviewer’s result. Present the findings for a review request, or triage them and own remediation when review is part of implementation. Report any scope the reviewer could not check.
