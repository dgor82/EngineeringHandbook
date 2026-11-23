# Fixtures and test data

- Test setup hierarchy: Declare mocks and SUT as class fields; wire default mock behavior and construct the SUT in the constructor so each test instance starts with a ready-to-use default world. Individual tests override only the mock setups specific to their scenario (Moq uses last-wins for matching setups). This sits between two extremes — per-test-case setup (verbose, duplicated) and DI container resolution (reserved for integration tests or when registration graphs are complex). Use constructor-level defaults for component-unit tests where the SUT has a small number of mockable dependencies.
- When sharing expensive DI setup, separate these lifetimes:
    - Assembly-level root for shared stateless registrations.
    - Class fixture for resources shared by the group.
    - Per-test child scope for stateful dependencies. Dispose it after each test.
    - Account for the runner’s parallelism. xUnit normally groups each test class into its own collection and constructs a fresh instance for each test.
- If tests share seeded data, roll back or remove test rows and invalidate affected caches in teardown, including after assertion failures.

- Initialize mock fields inline (new Mock<T>() at declaration).

- Mock/stub distinction: **mocks** set up expectations and verify behaviour (via Moq); **stubs** are the `.Object` instances used by the code under test.

- Use `NullLogger<T>` instead of `Mock<ILogger<T>>` when not verifying log calls.
- Construct domain values with the same named factories or initial values that production code uses.

Build an endpoint fake from a sanitised response to the exact production request shape. Validate the outgoing request and serve its matching response. Look for an existing faithful fake when a device or service is difficult to simulate. Recordings make repeated runs cheap. Keep a live contract check for drift and schedule it from the last successful verification, accounting for cost and side effects even through an intermediate service.
