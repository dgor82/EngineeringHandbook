---
name: cm-shared-test-code
description: >
  Design, write, refactor and review .NET tests. Use when reproducing a bug, adding regression coverage, choosing a test boundary or assessing what the assertions prove.
---

# Test code

From the consuming repository root, open `.agents/project-specific-shared-skill-refs/cm-shared-test-code/INDEX.md` if present. Follow the entries relevant to the task, resolving their links from the index directory. Bundled references below are relative to this skill.

Start with the public contract and neighbouring tests. What plausible mistake would the new test catch? Could it still pass if the action never happened? Exercise the action and derive its expected outcome independently of the implementation. For an absence such as zero charges, establish that billing ran and had an opportunity to charge.

Choose the smallest boundary that can demonstrate the changed behaviour and its relevant failure paths. Include a real dependency when the result relies on its contract or wiring. When adding or reviewing cases, trace expensive work hidden in helpers and fixtures. Consider how often it runs across cases and within each scenario.

For a bug fix, reproduce the observed result and establish the failing regression test before changing the implementation. When writing C# tests, also apply the [C# conventions](../cm-shared-csharp/SKILL.md).

Use the project's test framework. The examples use xUnit and Moq. Read the guidance for each decision as it arises.

- Reproducing a defect, writing a failing test first or investigating a false pass → [Reproduction and regression](references/regressions.md).
- Choosing a test level or dependency, finding missing coverage, reviewing repeated setup or reducing execution cost → [Test boundaries and coverage](references/boundaries.md).
- Choosing examples, enumerating combinations or generating inputs and sequences → [Examples and properties](references/properties.md).
- Setting up mocks, shared fixtures, per-test scopes, seeded data or domain values → [Fixtures and test data](references/fixtures.md).
- Organising a test class, grouping cases or extracting shared helpers → [Test structure](references/structure.md).
- Naming a unit or integration test → [Test names](references/naming.md).
- Checking a named outcome, comparing objects or asserting an asynchronous exception → [Assertions and equivalence](references/assertions.md).
- Designing a GUI journey or smoke test → [Journeys and smoke tests](references/journeys.md).
- Observing asynchronous effects or simulating a pending task, fault or delay → [Async faults and timing](references/async-faults.md).
- Adding overlapping cases, merging tests or assessing the value of a suite → [Test compression](references/compression.md).
- Claiming a test guards a specific mechanism, including locking, observer serialisation and build-dependent behaviour → [Counterfactual validation](references/counterfactuals.md).

Check that the assertions distinguish the named behaviour and that each case contributes coverage. Where a test claims to protect a specific mechanism, apply the counterfactual check.
