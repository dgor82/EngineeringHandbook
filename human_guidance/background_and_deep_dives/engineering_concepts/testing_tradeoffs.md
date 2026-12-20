# Testing Trade-offs

Practical checks for implementing and reviewing tests are in the [testing style guide](../../actionable_style_guide/testing.md).

- [Testing Trade-offs](#testing-trade-offs)
  - [Testing: Beyond Dogmatic Approaches](#testing-beyond-dogmatic-approaches)
    - [The Testing Spectrum](#the-testing-spectrum)
    - [Functional core and imperative shell](#functional-core-and-imperative-shell)
    - [Test Brittleness and Evolution](#test-brittleness-and-evolution)
  - [Coverage](#coverage)
    - [Why no test-coverage tools?](#why-no-test-coverage-tools)
  - [What assertions establish](#what-assertions-establish)
  - [Test-first development and regressions](#test-first-development-and-regressions)
  - [Contracts, collaborations, and integration](#contracts-collaborations-and-integration)
    - [Use-case, GUI and smoke tests](#use-case-gui-and-smoke-tests)
  - [Test breadth and feedback time](#test-breadth-and-feedback-time)
    - [Test setup and parallelism](#test-setup-and-parallelism)

## Testing: Beyond Dogmatic Approaches

We want to deploy and refactor confidently. A small set of well-chosen use-case and integration tests can protect common journeys more effectively than hundreds of tests that duplicate the details of how classes talk to each other. Detailed unit tests earn their place when a compact boundary lets us exercise decisions and edge cases that broad tests would be expensive to reproduce. A test pyramid can prompt a discussion about the cost of feedback. Choose the mix based on the failures that matter and the cost of detecting them. [Test taxonomy in the style guide](../../actionable_style_guide/testing.md#test-types-taxonomy)

### The Testing Spectrum

Mockist tests use doubles to control collaborators and often verify interactions. Classical tests use real collaborators where practical and usually check return values or observable state. Either can use a double to contain a slow, costly or unpredictable dependency. [Classical and Mockist Testing](https://martinfowler.com/articles/mocksArentStubs.html#ClassicalAndMockistTesting)

Our component-unit tests combine these approaches. `UpdateLanguageSettingTests` stubs the role lookup and checks that the use case requests a write for the role's owner. The request to write is the effect at that test boundary. `RoleRepositoryTests` uses PostgreSQL via Testcontainers because the result of a real query is the behaviour under test. [Component-unit tests in the style guide](../../actionable_style_guide/testing.md#12-component-unit-tests)

### Functional core and imperative shell

Separating decisions from effects makes both easier to check. An outer layer can read a sensor and send a notification. A pure rule can take the reading and thresholds as values and return the decision. Unit tests can exercise combinations around each threshold with little setup, and an integration check can exercise the SDK boundary. A test that needs to arrange several unrelated collaborators can reveal coupling worth removing from the production design. [Functional Core, Imperative Shell](https://www.destroyallsoftware.com/screencasts/catalog/functional-core-imperative-shell) · [Boundaries](https://www.destroyallsoftware.com/talks/boundaries)

### Test Brittleness and Evolution

Tests act as executable documentation when their names and assertions state what callers rely on. An assertion about the exact sequence of internal calls can fail after a refactor that preserves the public behaviour. Asserting an observable result lets the implementation evolve while protecting the caller. An interaction can itself be the result at a boundary. A notification test, for example, can verify the recipient and event because requesting notification is part of the contract.

A thin wrapper around a device sensor or a third-party SDK often has little behaviour a mock can establish. A test that sets up the mock to accept the same call the wrapper makes may turn green even if the SDK rejects it in practice. A targeted check against the real dependency can catch that failure. If the wrapper decides when to send a notification, that decision can live in a testable component with its own responsibility. The integration check can still protect the connection to the SDK.

## Coverage

### Why no test-coverage tools?

CheckMade judges the suite by the plausible production mistakes it detects. Coverage tooling can locate code a run never executes. Even a fully executed line can produce the wrong result while the test passes. A percentage target also creates work around thresholds and filters that can distract from the failure cases the team needs to think through. Use a coverage report for diagnosis when a project calls for one and use the contract to decide what assertions are missing.

Consider the following statement.

```csharp
var userId = telegramInputMessage.From?.Id
    ?? throw new ArgumentNullException(nameof(telegramInputMessage),
        "From.Id in the input message must not be null");
```

A test with a sender can execute the statement without exercising the exception path. A test without a sender can establish that the missing input fails as specified. A tool may count an equivalent `if` statement differently. The guard test protects the caller in either form. Other failure cases call for a different result. An unavailable dependency may call for a bounded retry, useful error or predictable degradation under load.

Coverage criteria offer different prompts when selecting cases. Statement coverage asks which statements ran. Checking both condition and branch coverage prompts cases for each constituent condition and each outcome of the decision as a whole. For a particularly consequential decision, modified condition/decision coverage (MC/DC) also asks whether each condition can independently affect the result. It gives stronger evidence about the decision without requiring every combination of conditions. Full path coverage can grow combinatorially as decisions combine, and loops can make the set of paths unbounded. [NASA guidance on MC/DC for safety-critical software](https://swehb.nasa.gov/spaces/SWEHBVD/pages/105709626/SWE-219%2B-%2BCode%2BCoverage%2Bfor%2BSafety%2BCritical%2BSoftware)

## What assertions establish

A unit test named `ExpiredCouponIsRejectedAtCheckout` states a rule. An integration test named `UserWithExpiredSessionIsRedirectedToLogin` names the scenario and the result that the user sees. Both read as executable documentation when the action and evidence stay visible. A named helper can express a domain assertion and share repeated mechanics. Tests benefit from the same care in naming and structure as production code.

An assertion can also miss a defect on an executed path. A test for a published topic name will silently follow an accidental rename if it builds the expected name from the same constants as production code. The published name is the independent expected value. A test that checks for zero charges after cancellation needs to run billing with a subscription that otherwise could incur a charge. An empty charge list could equally mean the billing operation never ran.

When an input supplies a fact, such as a weight of 115 g, the test can require that exact value even if a model extracts it. When wording can legitimately vary, a structured check can verify the fields and a separate criterion can check the meaning, such as whether any entry covers display dimensions. A keyword like “screen” can miss a valid synonym or accept the wrong concept.

Several assertions can document a single outcome. An export test can check the returned row count and cell values from the same exported file. Grouping those assertions keeps one copy of the setup and the run, while cases that exercise different rules retain their own names.

## Test-first development and regressions

Developers can choose when to write tests during feature development. Daniel finds that the short test-and-code cycles of strict TDD can interrupt work on a larger design. Others use those cycles to clarify interfaces and keep feedback immediate. [Martin and Ousterhout's discussion of TDD](https://github.com/johnousterhout/aposd-vs-clean-code/blob/main/README.md)

A reported defect calls for a different sequence because seeing both outcomes establishes that the test reaches the defect. Suppose an expired coupon receives a discount of five when the rule calls for zero. First observe the focused test pass when it expects five. If the checkout produces three, investigate the discrepancy. Then set the expectation to zero and read the failure before fixing checkout. When the same test passes after the fix, its permanent assertion states the rule future changes need to preserve. [Regression and timing checks in the style guide](../../actionable_style_guide/testing.md#regression-and-timing-checks)

A related check helps when a test claims to prove serialisation. Two callbacks might both update an atomic counter correctly even when they overlap. A check for overlapping callbacks or an extra write can expose the race. Temporarily removing the serialisation and seeing the test fail checks whether the test can detect the failure it claims to prevent.

## Contracts, collaborations, and integration

A contract test asks whether the provider keeps its promises. A collaboration test asks whether the caller uses the interface correctly. Separate checks make it easier to cover cases and diagnose failures, particularly across independently released services or third-party APIs. Within a modular monolith under one team's control, adding a separate contract suite can duplicate evidence already available in component and integration tests.

A focused exploration can establish a language or library fact while designing a feature. For example, CheckMade checked whether equal values in nested records compare structurally before using them as dictionary keys. The value of keeping such a test depends on whether it protects an application assumption that a dependency change or a change to the application's types could break.

An integration check should reach the outcome that depends on the real boundary. Testing an export by verifying that the application called its writer leaves the file format and contents unexamined. Opening the resulting file and checking the selected rows establishes what a person can use. For wiring, exercising the installed entry point with representative arguments and environment can check registration, startup and configuration together.

A targeted check can run real database queries with the external API stubbed, exercise the API with persistence replaced, or examine a real file with unrelated services stubbed. Each setup isolates the data flow or orchestration it needs to prove. System integration tests exercise a few representative flows with the real dependencies working together. A CI runner can run those checks when it can provision or reach the required services. Where a release calls for verification against production, the deployed configuration and production database may be part of the boundary being checked.

### Use-case, GUI and smoke tests

An endpoint recording makes repeated runs faster and provides a stable fixture for a specific request. A fake that returns the same success for every request can pass even when the real service would reject the request. Validating the request and replaying the matching response protects the client side of the contract. A separate successful live check establishes how recently the contract was verified.

For a money transfer, a GUI journey can start signed in and seeded on both sides. It can reject invalid amounts, show a funding error, then confirm a permitted transfer and display a receipt. The sign-in journey can check the sign-in screen separately. API checks can cover server variants without repeatedly starting the GUI. A release smoke test checks that the transfer actually reaches its destination under release-like conditions. Each check covers a failure that can occur while the others pass.

An offline use-case suite can replace repetitive manual click-throughs for the common flows it exercises. Manual acceptance checks still have a place where a person needs to assess the complete experience.

## Test breadth and feedback time

Component tests cover collaboration across real application classes while replacing external dependencies. That breadth helps when an outcome depends on several classes working together, though a failure can take longer to localise. Pure unit tests can cover detailed cases rapidly. Real services, databases or devices add setup and variability, which are worthwhile when their behaviour is part of the result.

For example, suppose a coupon expires at midnight. Fast unit tests can check the rule just before, at and just after midnight. They can all pass while a database query still includes the coupon at midnight because it uses `>=` where the rule requires `>`. A focused integration test against the database can expose that discrepancy as soon as the query changes. [Selecting and running tests](../../actionable_style_guide/testing.md#selecting-and-running-tests)

Using C# across CheckMade's automated tests lets engineers share typed fixtures, helpers and IDE tooling. A separate scripting stack or BDD syntax can look simpler for one end-to-end scenario. Its setup, cleanup and diagnostics still have to evolve with the application as scenarios accumulate.

### Test setup and parallelism

Test-class construction, container registration and dependency startup all contribute to feedback time. In an Autofac suite, an assembly-level root can reuse registrations from the application's composition root. A class fixture can hold resources for that group. A test that creates a child scope with `await using var testScope = fixture.RootScope.BeginLifetimeScope(...);` takes responsibility for disposing the scope. Sharing mutable fixtures can make tests interfere or require a serial collection. Measure setup and contention before changing parallelism across the suite. [CheckMade DI setup investigation (internal)](https://github.com/CheckMadeLtd/CheckMade/issues/367) · [Test fixture guidance](../../actionable_style_guide/testing.md#di-containerfixtures)

For example, a CLI test can run several commands to write a file, reopen it and detect a change. Each command can use a fresh application instance, its own output streams and the same temporary directory. The real filesystem matters throughout. A separate process matters when a calling script relies on the exit status. A host that accidentally reports success for a rejected file can pass every in-process check and every successful startup test. Exercise a rejection through the executable and assert what the caller sees.

To evaluate a faster setup, compare the same cases under the same build and runtime conditions. Measure elapsed time separately from cumulative case durations because parallel cases overlap. Check for lost evidence by introducing a plausible fault in an isolated copy and confirming that both suites detect it. Matching test counts alone cannot establish that.

Small setup costs can also accumulate. In CheckMade's July 2025 comparison, Moq initialised mocks about three to ten times as fast as NSubstitute in the measured setup. Initialisation is one part of run time. For a slow suite, measure where the time goes and use a simple stand-in such as `NullLogger<T>` when the test has no log assertions.

A focused run can reuse an unchanged build in the same configuration, especially when the test needs scarce hardware. A full delivery run still needs its own evidence. The log and exit status establish what ran, while skips and retries explain differences between the final summary and the runs that produced it.

For choosing checks on one-off data changes, see [when to automate migration tests](../architecture_and_ops_preferences/database_migrations.md#when-to-automate-migration-tests).
