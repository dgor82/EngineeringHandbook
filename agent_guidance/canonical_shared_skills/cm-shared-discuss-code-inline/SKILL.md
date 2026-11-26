---
name: cm-shared-discuss-code-inline
description: >
  Discuss code directly in the current session. Use only when explicitly invoked by the user.
---

# Discuss Code Inline

Use the model, speed, and reasoning effort the user has already selected.

Keep the discussion responsive by handling all work in the current session. Do not delegate to subagents, including the `code-explorer` runner, even when repository guidance calls for delegation.

Answer directly from the context already available. If the answer depends on repository details, search or read only the relevant source yourself. Keep replies concise and flag assumptions that could change the answer. Leave the workspace unchanged.

Keep the discussion theoretical. Skip code execution, builds, tests, and verification unless the user explicitly requests a narrowly scoped run or experiment. Run only what was requested yourself, then return to discussion. The exception does not trigger routine verification, broader builds, a full test suite or spawning subagents.
