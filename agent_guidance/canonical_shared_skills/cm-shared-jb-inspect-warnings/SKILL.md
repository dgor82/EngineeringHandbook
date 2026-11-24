---
name: cm-shared-jb-inspect-warnings
description: >
  Run and interpret solution-wide JetBrains ReSharper inspections (jb inspectcode) at WARNING severity. Use to verify an implementation, diagnose and resolve inspection warnings, or review and report findings. Covers code fixes, narrowly scoped suppressions and SARIF reporting; follow the requested task and repository verification workflow.
---

# JetBrains Inspect-Code Warnings

From the consuming repository root, open `.agents/project-specific-shared-skill-refs/cm-shared-jb-inspect-warnings/INDEX.md` if present. Follow the entries relevant to the task, resolving their links from the index directory. Bundled references below are relative to this skill.

Use ReSharper's solution-wide inspections via the `jb` CLI when implementing, fixing or reviewing code. Account for every WARNING-or-higher inspection, including warning classes the C# compiler misses. Follow the repository's verification gates.

## How to run the inspection

After a successful build, substitute the path to the solution containing the affected projects and choose a fresh SARIF path in a temporary directory. Delegate the inspection to the `inspection-runner` subagent. Pass the exact command, the repository root as the working directory, the confirmed build prerequisite and the SARIF path.

```bash
jb inspectcode "<path-to-solution>" --no-build --format=Sarif --severity=WARNING --output="<temporary-directory>/inspectcode.sarif"
```

Notes:
- `--no-build` assumes the solution already builds. If the run reports a build/restore error, say so and stop — there is nothing to inspect until it builds.
- The run can take a few minutes on a cold cache. Let it finish.

## Resolve and verify

When the task includes implementation or warning remediation:

1. Read the SARIF output and inspect the code and surrounding contracts for each warning.
2. Resolve warnings in code by default. Preserve intended behavior, including indirect framework use such as serialization or reflection. Use suppression only under the rules below.
3. Run focused checks for affected behavior, build the affected targets, and rerun the inspection after remediation to verify the result. Follow any stricter repository gates.
4. Report what was fixed or suppressed, the verification result and any remaining warnings with reasons. Keep SARIF output outside the repository.

## Review and report

For an inspection-only request, report findings and recommendations without editing code. When reporting remaining warnings after implementation, use the same fields.

Read the resulting SARIF and produce a structured report — one entry per warning:

- **File**: path
- **Location**: line number (and symbol if shown)
- **Inspection**: the ReSharper inspection name / id (e.g. `UnusedMember.Global`)
- **Message**: the warning text
- **Recommendation**: a short proposed correction:
  - **Resolve (default):** one phrase on how — e.g. "remove the unused private field", "add the missing `await`", "make the member `static`".
  - **Suppress (exceptional only):** only when the warning is a genuine false positive or fights an established, justified pattern. State the scope (`// ReSharper disable once <Id>` on the line, or a file-scoped `// ReSharper disable <Id>`) and one phrase on why it is warranted. Suppression is the exception, not the default.

Group warnings by file. If a warning recurs many times with the same fix, list it once and note the count plus the affected locations rather than repeating the full entry.

If the run produces zero warnings, say so explicitly.

## Scope of suppression — hard rule

Any suppression you apply or recommend must be **case-by-case** (single line) or at most **file-scoped**, subject to stricter repository rules. Use it only for a verified false positive or an established, justified pattern; explain the actual reason.

**Never** apply or recommend a project-wide or solution-wide suppression (e.g. editing `.DotSettings`, `.editorconfig`, or `Directory.Build.props` to silence an inspection globally). If a warning genuinely seems to call for a broader suppression, flag it for the user to decide — do not propose implementing it.
