# Style-Guide: Guide to Testing

- [Style-Guide: Guide to Testing](#style-guide-guide-to-testing)
  - [Introduction](#introduction)
  - [Test Types Taxonomy](#test-types-taxonomy)
    - [1. Unit Tests](#1-unit-tests)
      - [1.1 Functional-Unit Tests](#11-functional-unit-tests)
      - [1.2 Component-Unit Tests](#12-component-unit-tests)
      - [1.3 Contract-Unit Tests](#13-contract-unit-tests)
      - [1.4 Verification/Exploration-Unit Tests](#14-verificationexploration-unit-tests)
    - [2. Use-Case Tests](#2-use-case-tests)
    - [3. Integration Tests](#3-integration-tests)
      - [3.1 Targeted-Integration Tests](#31-targeted-integration-tests)
      - [3.2 System-Integration Tests](#32-system-integration-tests)
    - [4. Acceptance Tests](#4-acceptance-tests)
  - [Test Implementation Guide](#test-implementation-guide)
    - [Focus on Potential Failures](#focus-on-potential-failures)
    - [Examples and Properties](#examples-and-properties)
    - [Test Code](#test-code)
    - [DI Container/Fixtures](#di-containerfixtures)
    - [Regression and Timing Checks](#regression-and-timing-checks)
  - [Selecting and Running Tests](#selecting-and-running-tests)

## Introduction

Test the observable behaviour that callers and users rely on. Use the smallest boundary that can expose the failure. Exercise real dependencies when the result depends on their behaviour or on how the system is wired. See the [testing deep dive](../background_and_deep_dives/engineering_concepts/testing_tradeoffs.md) for rationale and examples.

## Test Types Taxonomy

### 1. Unit Tests

Keep unit tests fast and independent of the database, network and other external systems. Use a stable production entry point at the layer under test. Preserve encapsulation. If testing is difficult, check whether the proposed design change would improve production code on its own merits. For example, separating environment discovery from application execution makes the host's responsibilities explicit.

#### 1.1 Functional-Unit Tests

Exercise pure logic directly. Use these tests for business rules, complex decisions and edge cases. If a thin adapter gains conditional logic, put that logic in a component with a clear responsibility. Exercise the adapter at the integration boundary. [Functional core and imperative shell](../background_and_deep_dives/engineering_concepts/testing_tradeoffs.md#functional-core-and-imperative-shell)

#### 1.2 Component-Unit Tests

Exercise the public behaviour of a group of application classes using real internal collaborators. Substitute databases and external services. Assert the response or resulting state and verify calls when the call itself is a required effect, such as dispatching a notification. [Classical and mockist trade-offs](../background_and_deep_dives/engineering_concepts/testing_tradeoffs.md#the-testing-spectrum)

#### 1.3 Contract-Unit Tests

Assert independently maintained interface promises where consumers depend on them. Use a targeted integration check for assumptions that require a live provider.

#### 1.4 Verification/Exploration-Unit Tests

Use focused experiments to verify unfamiliar language or library behaviour. Retain a check in the suite when it protects an application assumption that could plausibly break.

### 2. Use-Case Tests

Exercise common user journeys through the application with external boundaries substituted. Run the whole sequence and assert its observable outcomes.

### 3. Integration Tests

Name the property the user or owner depends on and check it at the boundary where it is observable. Use the actual dependency for the contract under test. For database behaviour, use the production database engine in an isolated instance.

#### 3.1 Targeted-Integration Tests

Exercise a specific integration point with the relevant real dependency, such as a database, file system or external API. Substitute unrelated external dependencies. [Choosing which integration boundary to exercise](../background_and_deep_dives/engineering_concepts/testing_tradeoffs.md#contracts-collaborations-and-integration)

#### 3.2 System-Integration Tests

Run a small set of core flows through the composed application without the GUI, with real dependencies and representative configuration. Assert the end result. Exercise the production composition root to check wiring. Launch the application when the behaviour depends on the host, for example to verify the exit status a script receives. Where release verification calls for a production check, follow the project's procedure for test data and side effects.

### 4. Acceptance Tests

Use use-case tests, system-integration tests and manual click-throughs as needed to establish that the product meets user requirements. Use the established test stack for automated acceptance tests. [Use-case, GUI and smoke test examples](../background_and_deep_dives/engineering_concepts/testing_tradeoffs.md#use-case-gui-and-smoke-tests)

- Use GUI tests for behaviour that requires the interface. Seed the app and fake service, launch once for each independent user task, and check what the person sees as the task progresses. Exercise server variations through the API. Clean up both sides even after a failure and keep launch shortcuts and fakes in test or debug builds.
- Build endpoint fakes from sanitised responses to the exact production request shapes. Validate outgoing requests and serve the matching response. Pair the fake with a contract test that detects drift in the real service.
- For a release smoke test, exercise the happy path for each core activity, including the changed behaviour, through the release entry point. Use release-like configuration, storage and service behaviour, with synthetic inputs at realistic volume and arrival rates. Check the result the user sought.

## Test Implementation Guide

### Focus on Potential Failures

- Exercise changed behaviour, including affected failure paths. Check invalid inputs, broken assumptions, dependency outages, timeouts, retries and resource limits where they matter. Verify that errors give the caller enough information to act.
- Count expensive operations hidden in fixtures and helpers, including repeated steps within one scenario. Ask which failure each operation can expose. Keep representative checks at that boundary and exercise the other cases more cheaply. [Test setup and parallelism](../background_and_deep_dives/engineering_concepts/testing_tradeoffs.md#test-setup-and-parallelism)
- Name a plausible production mistake each test would catch. Strengthen weak tests that provide the sole check of a requirement. Before merging or removing cases, check that the projects and filters used for release still cover that failure.
- Judge coverage by the behaviours the assertions distinguish. When reviewing a change, look for affected behaviour and failure paths even if the diff contains no tests. See [coverage trade-offs](../background_and_deep_dives/engineering_concepts/testing_tradeoffs.md#why-no-test-coverage-tools).
- Choose when to write tests during feature development. When writing a test first, see it fail for the intended reason and pass after implementation. For a bug fix, establish the regression before editing production code.

### Examples and Properties

Derive expected results from the business rule independently of the implementation. For a small decision table, enumerate the meaningful combinations in a theory. For example, cover both used and unused vouchers before, at and after expiry. A used voucher at expiry establishes which rejection takes priority.

Consider property-based testing when the inputs or operation sequences are too numerous to enumerate and a rule holds across them. For example, generate additions, selections, edits and removals. After each operation, any selection must refer to an existing item. Always clearing the selection would satisfy that rule, so also check that editing an unrelated item preserves the selection.

Check that generated cases actually exercise the conditions, including awkward boundaries. Shrink a failure to a small reproducible example and retain enough information to replay it. Generated cases can expose a counterexample without proving the rule for every input. Use a controlled concurrency test when the guarantee depends on overlapping operations.

### Test Code

- Use the project's established test stack across test types, typically C# and xUnit, with Moq where a test needs a mock.
- Name a unit test for the rule it establishes and an integration test for the specific scenario and outcome. Every test needs an assertion or verification that proves its name, whether the assertion is written inline or in a helper. Perform the action that triggers the behaviour and await asynchronous assertions. [Examples of what assertions establish](../background_and_deep_dives/engineering_concepts/testing_tradeoffs.md#what-assertions-establish)
- Derive expected values from the contract or source data. Assert exact values where the facts are fixed. For genuinely variable output, check the format and evaluate the required meaning against explicit criteria. For an absence or zero result, establish that the operation ran and could have produced the effect.
- Check the state that matters when domain equality compares only identity. If a rejected operation must leave state unchanged, assert that state explicitly. An operation can mutate state before throwing. Keep the action and expected result visible when extracting repeated setup or assertion mechanics.
- Keep shared test state in fields and initialise mock fields at declaration. Group related cases with nested classes where helpful. Put fields, constructors, helpers and cleanup before test methods. Use xUnit theories for cases that share an assertion and vary only in data. Combine assertions about different properties of the same outcome when they share setup.
- Check for cases inherited by several concrete test classes. Keep cases that exercise distinct contracts or configurations. A sequence of steps deserves its own test when it can reveal a failure that each step in isolation would miss.
- Use `var` and `using static` where they improve readability. Use literals for clear one-off values and name values whose purpose needs explaining. Create domain values with production factories or named initial values.
- Use clear names and structure to express what a test does. Apply the [comment guidance](engineering_practices.md#comments) for non-obvious intent, a design decision or an external source of truth.

### DI Container/Fixtures

- For component tests with a small dependency graph, construct the subject in the test class constructor and set up default behaviour there. Override the arrangements that matter in the individual case. In test names and variables, call the Moq setup and verification object a mock and the `.Object` supplied to production code a stub. Use `NullLogger<T>` when log calls are outside the test's contract.
- For Autofac tests that need container resolution, build the shared stateless registrations in an assembly-level root scope. Resolve class-wide resources in a fixture. Create and dispose a child scope per test for stateful dependencies and test-specific mocks, using `await using` for asynchronous disposal. [Test setup, isolation and parallelism trade-offs](../background_and_deep_dives/engineering_concepts/testing_tradeoffs.md#test-setup-and-parallelism)
- Match cleanup to the resource's lifetime and make it run after a failed assertion. For a shared seeded database, roll back or remove test writes and invalidate affected caches in teardown.
- Account for the runner's collection settings. With the default xUnit setup, tests in one class run serially and separate classes can run in parallel. Each case gets a fresh test-class instance. Use shared collections when tests need coordinated access to a resource. [xUnit fixtures](https://xunit.net/docs/shared-context) · [xUnit parallelism](https://xunit.net/docs/running-tests-in-parallel)

### Regression and Timing Checks

- Confirm the affected version, configuration, preconditions and expected behaviour. Reproduce the failure with synthetic inputs at the relevant shape, volume and arrival rate. Where inspection of private records is authorised, inspect them read-only where they live.
- First assert the observed wrong result and see the focused test pass. Change its expectation to the required result and read the failure before editing production code. Fix the common cause, rerun the same test and keep it under a name that states the intended rule. Check other affected inputs. For a scaling fault, verify beyond the reported load against the actual limit. [Test-first development and a worked regression example](../background_and_deep_dives/engineering_concepts/testing_tradeoffs.md#test-first-development-and-regressions)
- Demonstrate a false pass before strengthening an assertion, then verify that the stronger assertion detects it. If an existing test fails after a change, establish why its expected result should change before editing the test.
- Control time and scheduling where possible. Use gates to coordinate concurrent work. To exercise a late asynchronous fault, return a pending task from a `TaskCompletionSource` and fault it after the code under test has returned its task. For real completion, wait for a positive signal with a generous upper bound.
- Subscribe before triggering an event you could miss. To check that an effect never occurred, observe until the operation has finished. Record transient effects when the final state could hide them.
- If a test claims to protect a specific mechanism, run it with that mechanism temporarily disabled and confirm it fails before restoring the code. In an inspection-only review, check the existing evidence. Review memory-ordering guarantees in code and run checks in each configuration that changes the behaviour.

## Selecting and Running Tests

- Start with what could regress and what existing results already establish. Prefer fast, focused unit tests during iteration. Use a targeted integration test as soon as a result depends on a real service, database or application wiring. Check affected consumers of a shared contract even if their code is unchanged. [Test breadth and feedback time](../background_and_deep_dives/engineering_concepts/testing_tradeoffs.md#test-breadth-and-feedback-time)
- Build in the configuration under test before reserving a device. For live contract checks, consider the last successful verification, cost and side effects.
- Follow the project's verification requirements. For substantial changes, run the prescribed full suite once on the final candidate. If a fix invalidates that result, use focused checks while fixing it and repeat final verification on the revised candidate.
- Confirm that the intended cases ran, particularly when using filters. Retain the tested revision, log and exit status for delivery. Account for skips, retries and incomplete phases.
- Investigate the first crash or timeout even if a retry passes. Use fresh output, process activity and resource contention to investigate a stall. Measure the operation responsible for a slow run or timeout.
