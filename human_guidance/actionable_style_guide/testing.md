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
    - [Test Code](#test-code)
    - [DI Container/Fixtures](#di-containerfixtures)
    - [Regression and Timing Checks](#regression-and-timing-checks)
    - [Running and Reviewing Tests](#running-and-reviewing-tests)

## Introduction

Test the observable behaviour that callers and users rely on. Use the smallest boundary that can expose the failure. Exercise real dependencies when the result depends on their behaviour or on how the system is wired. See the [testing deep dive](../background_and_deep_dives/engineering_concepts/testing_tradeoffs.md) for rationale and examples.

## Test Types Taxonomy

### 1. Unit Tests

Keep unit tests fast and independent of the database, network and other external systems. Test through the existing public API. If testing is difficult, check whether the proposed design change would improve production code on its own merits.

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

Run a small set of core flows through the composed application without the GUI, with real dependencies and representative configuration. Assert the end result. Use the application entry point when checking startup or wiring. Where release verification calls for a production check, follow the project's procedure for test data and side effects.

### 4. Acceptance Tests

Use use-case tests, system-integration tests and manual click-throughs as needed to establish that the product meets user requirements. Use the established test stack for automated acceptance tests. [Use-case, GUI and smoke test examples](../background_and_deep_dives/engineering_concepts/testing_tradeoffs.md#use-case-gui-and-smoke-tests)

- Use GUI tests for behaviour that requires the interface. Seed the app and fake service, launch once for each independent user task, and check what the person sees as the task progresses. Exercise server variations through the API. Clean up both sides even after a failure and keep launch shortcuts and fakes in test or debug builds.
- Build endpoint fakes from sanitised responses to the exact production request shapes. Validate outgoing requests and serve the matching response. Keep live contract checks for drift. Measure their cadence from the last successful verification and account for cost and side effects.
- For a release smoke test, exercise the happy path for each core activity, including the changed behaviour, through the release entry point. Use release-like configuration, storage and service behaviour, with synthetic inputs at realistic volume and arrival rates. Check the result the user sought.

## Test Implementation Guide

### Focus on Potential Failures

- Exercise changed behaviour, including affected failure paths. Check invalid inputs, broken assumptions, dependency outages, timeouts, retries and resource limits where they matter. Verify that errors give the caller enough information to act.
- Name a plausible production mistake each test would catch. Strengthen weak tests that provide the sole check of a requirement. Remove redundant cases once the suite can still detect the relevant failure.
- Judge coverage by the behaviours the assertions distinguish. Follow the project's prescribed checks and choose cases by risk. See [coverage trade-offs](../background_and_deep_dives/engineering_concepts/testing_tradeoffs.md#why-no-test-coverage-tools).
- Choose test-first or test-after development as appropriate. For a bug fix, establish the regression before editing production code.

### Test Code

- Use the project's established test stack across test types. For CheckMade .NET tests, use C# and xUnit, with Moq where a test needs a mock.
- Name a unit test for the rule it establishes and an integration test for the specific scenario and outcome. Every test needs an assertion or verification that proves its name, whether the assertion is written inline or in a helper. Perform the action that triggers the behaviour and await asynchronous assertions. [Examples of what assertions establish](../background_and_deep_dives/engineering_concepts/testing_tradeoffs.md#what-assertions-establish)
- Derive expected values from the contract or source data. Assert exact values where the facts are fixed. For genuinely variable output, check the format and evaluate the required meaning against explicit criteria. For an absence or zero result, establish that the operation ran and could have produced the effect.
- Check the state that matters when domain equality compares only identity. Keep the action and expected result visible when extracting repeated setup or assertion mechanics.
- Keep shared test state in fields and initialise mock fields at declaration. Group related cases with nested classes where helpful. Put fields, constructors, helpers and cleanup before test methods. Use xUnit theories for cases that share an assertion and vary only in data. Combine assertions about different properties of the same outcome when they share setup.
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
- If a test claims to protect a specific mechanism, run it with that mechanism temporarily disabled and confirm it fails before restoring the code. In an inspection-only review, check the existing evidence. Review memory-ordering guarantees in code and run checks in each configuration that changes the behaviour.

### Running and Reviewing Tests

- Review the changed behaviour and its failure paths, including requirements with no corresponding tests in the diff. Check that each new case can detect a relevant defect and adds distinct evidence.
- During implementation, choose focused runs using existing failure evidence. Build in the configuration under test before reserving a device. For delivery, run the full project check and retain its log and exit status. Account for skips, retries and incomplete phases.
- Start with the first crash or timeout. Use fresh output, process activity and resource contention to investigate a stall. Measure the operation responsible for a slow run or timeout.
