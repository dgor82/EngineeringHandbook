# Test boundaries and coverage

- Functional-Unit (pure functions, no mocking)
- Component-Unit (mock DB/external only, classic school)
- Use-Case (mock external boundaries)
- Targeted-Integration (real DB or real API, not both)
- System-Integration (real everything except UI).
- Additional types:
  - Verification/Exploration-Unit (verify assumptions or learn 3rd-party APIs)
  - Acceptance Tests (use-case tests, system integration tests and manual click-throughs as needed).

Default to unit tests for business rules and use cases. Use an integration test when the relevant behavior belongs to the real dependency, such as a database constraint or a query. For database behavior, use the production database engine in an isolated instance, for example through Testcontainers.

Prioritise edge cases, error conditions, boundary values, broken assumptions, invalid inputs and graceful degradation. Judge coverage by the behaviours the assertions distinguish. No test-coverage tools.

- Test through a stable production entry point at the layer under test. Preserve encapsulation. Avoid exposing internals, widening visibility or introducing interfaces solely for tests. A refactor should improve production code on its own merits. For example, a host can read the process environment once and pass explicit inputs to the application.
- Thin adapter classes wrapping external libraries, such as device sensor APIs or push notification SDKs, are not worth unit-testing. Extract conditional logic into pure, testable services instead.
- Keep tests in the established test stack. Exercise real dependencies when their behavior is what the integration test verifies.

For an integration check, name the property the user or owner depends on and measure it at the nearest boundary that can establish it. For example, parse the exported file and inspect its contents. Exercise the production composition root to check dependency wiring. Use the installed entry point with representative arguments and environment when the contract includes packaging or startup.

## Execution cost and test boundaries

When a helper repeats expensive work, ask which failure would escape detection if that step were omitted. Keep representative checks for each distinct failure that depends on the step. Exercise the remaining variations at the least expensive boundary that still demonstrates the behaviour. Preserve isolation between cases and the transitions within a stateful scenario.

For example, a CLI can parse arguments, compose services and write real files in-process. A fresh application instance can reopen persisted data. Launch a separate process to check behaviour such as environment discovery, isolation across restarts or the exit status a calling script receives. A successful launch alone cannot establish that a failure status reaches the caller.

When changing a boundary for speed, compare timings for equivalent work and check that the revised tests still detect the failures the original boundary guarded. Use [counterfactual validation](counterfactuals.md) where the evidence is uncertain.
