---
name: cm-shared-test-perf
description: >
  Profile slow .NET tests, identify repeated costs and verify that optimisations preserve behavioural coverage. Use on explicit invocation for a focused test performance investigation.
---

# Test performance

Read the consuming repository's test selection and verification instructions. Open `.agents/project-specific-shared-skill-refs/cm-shared-test-perf/INDEX.md` if present. Apply the [test-code skill](../cm-shared-test-code/SKILL.md), including its project-specific guidance. Keep an assessment read-only when requested.

## Establish a baseline

- Identify the delay the user experiences, such as feedback on a focused edit or completion of a CI job. Record the revision, command, selection, configuration, environment and parallelism needed to reproduce it.
- Capture wall time, case identities, outcomes and skips. Separate restore, build, discovery and host startup from execution where they affect the result. Compare cold starts and warm runs separately. Summed case durations can exceed elapsed time when tests overlap.
- Start with existing results. Use a focused run or a profiler to distinguish competing explanations. Repeat comparable runs when variability could change the conclusion. Account for side effects and cost before repeating live checks.

## Find the cost that matters

Trace the slow path through helpers, fixture lifetimes and external operations. Count how often work runs, including theory rows, retries and multiple actions in one case. Check which work delays completion when tests run concurrently. Test one explanation at a time.

- For repeated launches or service calls, apply [test boundaries](../cm-shared-test-code/references/boundaries.md#execution-cost-and-test-boundaries). Identify what each real dependency proves before moving cases.
- For expensive setup or tests forced to run in sequence, inspect [fixtures](../cm-shared-test-code/references/fixtures.md). Check for shared mutable state, locks and resource contention before increasing parallelism. Keep per-case state isolated.
- For waits and polling, use [async timing](../cm-shared-test-code/references/async-faults.md). Preserve the completion condition that makes the assertion meaningful.
- For repeated scenarios, check [test compression](../cm-shared-test-code/references/compression.md) and [journeys](../cm-shared-test-code/references/journeys.md). Distinguish duplicated assertions from distinct behaviours that share costly setup.

## Verify the improvement

When implementing a change, preserve the observable outcomes, failure paths and isolation that matter. For a boundary change, identify a plausible regression that could now slip through. Apply [counterfactual validation](../cm-shared-test-code/references/counterfactuals.md) to a representative risk. In an isolated copy, introduce the fault and compare the original and revised checks. If the original misses it, record that gap. If only the revised suite misses it, restore the lost protection before accepting the optimisation. Restore the fault-free code and confirm the checks pass. In a read-only assessment, describe the experiment and any missing evidence.

Rerun the baseline workload under comparable conditions. Reconcile changed cases, filters, skips and retries. If fixture lifetimes or scheduling changed, check the affected cases both alone and together. Follow the project's final verification requirements.

Report the measured cause, before and after wall times, variation that affects the conclusion, and evidence for retained coverage. Report savings from running fewer tests separately. Identify any unverified behaviour or remaining trade-off.
