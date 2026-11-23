# Review procedure

Review the caller’s scope directly. Keep the review read-only and use existing test evidence. Perform the review yourself without running tests or delegating.

From the consuming repository root, open `.agents/skill-references/cm-shared-code-review/INDEX.md` if present. Follow the entries relevant to the task, resolving their links from the index directory.

1. Use the supplied diff, files or symbols to identify the review scope. Read the surrounding contracts, callers and registrations needed to judge the change.
2. Open the [C# conventions](../../cm-shared-csharp/SKILL.md) for production and test code. Open the [testing guidance](../../cm-shared-testing/SKILL.md) when reviewing tests, a bug fix, or coverage of changed behaviour, including when the diff contains no tests. For Avalonia views, converters and UI-bound ViewModels, also use the [Avalonia guidance](../../cm-shared-axaml-coding/SKILL.md) when installed. For a screen or interaction change, include the [UI/UX guidance](../../cm-shared-ui-ux-design/SKILL.md) where available.
3. For each applicable implementation skill, check the consumer’s `.agents/skill-references/<skill-name>/INDEX.md` if present, using that skill’s full name. Apply its defaults and scan both its bundled guidance and the relevant project entries against the whole change. Read each applicable reference from its owning skill's directory and check that topic across the relevant files. Include failure paths and effects outside the edited lines. For tests, check redundant coverage and examine existing evidence for claims about a specific mechanism. Respect the scope of a focused review and documented exceptions.
4. Report each concrete finding with its file and line or symbol, the applicable rule, the consequence and a suggested correction. Follow the repository's reporting format. State when there are no findings and identify any unchecked scope, including applicable guidance that was unavailable.
