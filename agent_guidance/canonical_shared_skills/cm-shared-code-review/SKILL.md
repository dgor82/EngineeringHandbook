---
name: cm-shared-code-review
description: >
  Review a C#/.NET change and its tests against the intended outcome and project conventions. Use for a code review, PR review or focused inspection of existing code.
---

# Code review

Define the review scope as a diff, file list or set of symbols. Supply the absolute path to the requirements file governing this change and any agreed amendments. For work requested directly in conversation, pass the original request and relevant clarifications. A review can proceed without a requirements file.

Spawn one `code-reviewer` subagent. Give it the scope, the available intent and evidence, the consuming repository root and the absolute path to the bundled [review procedure](references/review-procedure.md). Direct it to read and follow that procedure.

Wait for the reviewer’s result. Present the findings for a review request, or triage them and own remediation when review is part of implementation. Report any scope the reviewer could not check.
